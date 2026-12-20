"""MCP server for an invoicing product (Python, MCP SDK v2). Thin layer over the product's existing API."""
import logging
import os
from typing import Annotated, Literal

import httpx
from pydantic import AnyHttpUrl, BaseModel, Field

from mcp.server import MCPServer
from mcp.server.auth.middleware.auth_context import get_access_token
from mcp.server.auth.settings import AuthSettings
from mcp.server.mcpserver.exceptions import ToolError
from mcp.server.transport_security import TransportSecuritySettings
from mcp.types import ToolAnnotations

from .auth import JwtVerifier, exchange_for_api_token  # your code: JWKS check + RFC 8693 token exchange

log = logging.getLogger("invoicing.mcp")
API = os.environ["INVOICING_API_URL"]           # the same API your web app uses
RESOURCE = "https://mcp.invoicing.example/mcp"  # this server's canonical URL (token audience)

mcp = MCPServer(
    "invoicing",
    instructions=(
        "Tools for the Invoicing product. Find customers with search_customers before using a "
        "customer_id. Sending an invoice is a two-step action: prepare_invoice, then send_invoice "
        "with the confirmation_token, only after the user has approved the preview."
    ),
    token_verifier=JwtVerifier(issuer="https://auth.invoicing.example", audience=RESOURCE),
    auth=AuthSettings(
        issuer_url=AnyHttpUrl("https://auth.invoicing.example"),
        resource_server_url=AnyHttpUrl(RESOURCE),
        required_scopes=["invoices:read"],
        validate_token_resource=True,   # reject tokens minted for another server
    ),
)


# ---------- Output models: these become each tool's outputSchema ----------

class Customer(BaseModel):
    customer_id: str = Field(description="Stable ID, e.g. cus_8f2k. Use this in other tools.")
    name: str
    email: str
    currency: str = Field(description="ISO 4217 code, e.g. USD.")

class CustomerList(BaseModel):
    customers: list[Customer]
    next_cursor: str | None = Field(description="Pass back to get the next page; null when done.")

class Invoice(BaseModel):
    invoice_id: str
    customer_id: str
    status: Literal["draft", "open", "paid", "void", "overdue"]
    total: str = Field(description="Decimal string in the invoice currency, e.g. '1250.00'.")
    currency: str
    due_date: str = Field(description="ISO 8601 date.")

class InvoicePreview(BaseModel):
    invoice: Invoice
    summary: str = Field(description="One line to show the user before they approve.")
    confirmation_token: str = Field(description="Pass to send_invoice after the user approves.")
    expires_in_seconds: int


# ---------- One place that turns API failures into errors the model can act on ----------

async def call_api(method: str, path: str, headers: dict | None = None, **kwargs) -> dict:
    token = get_access_token()           # the user's token, already validated
    if token is None:
        raise ToolError("Not signed in. Ask the user to connect their Invoicing account.")
    api_token = await exchange_for_api_token(token)   # never forward the MCP token itself
    try:
        async with httpx.AsyncClient(base_url=API, timeout=8.0) as http:
            r = await http.request(method, path, headers={"Authorization": f"Bearer {api_token}", **(headers or {})}, **kwargs)
    except httpx.TimeoutException:
        raise ToolError("The Invoicing API timed out. Wait a few seconds and try once more.")
    if r.status_code < 400:
        return r.json()
    detail = r.json().get("message", "") if r.headers.get("content-type", "").startswith("application/json") else ""
    log.warning("api_error", extra={"path": path, "status": r.status_code})
    if r.status_code == 404:
        raise ToolError(f"Not found: {detail or path}. Check the ID, or search for it first.")
    if r.status_code == 403:
        raise ToolError("The user's role does not allow this action. Tell the user; do not retry.")
    if r.status_code in (400, 409, 422):
        raise ToolError(f"The request was rejected: {detail}. Fix the arguments and try again.")
    if r.status_code == 429:
        raise ToolError(f"Rate limited. Retry after {r.headers.get('Retry-After', '30')} seconds.")
    raise ToolError("The Invoicing service had an internal error. Try again later; do not retry now.")


# ---------- Tools: task-level, typed, described for a new colleague ----------

@mcp.tool(title="Search customers", annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
async def search_customers(
    query: Annotated[str, Field(min_length=2, max_length=100, description="Name, email or company. Partial matches work.")],
    limit: Annotated[int, Field(ge=1, le=25, description="Results per page.")] = 10,
    cursor: Annotated[str | None, Field(description="next_cursor from a previous call.")] = None,
) -> CustomerList:
    """Find customers by name, email or company. Use this to get a customer_id before any other
    customer or invoice tool. Do not use it to list every customer; narrow the query instead."""
    data = await call_api("GET", "/v1/customers", params={"q": query, "limit": limit, "cursor": cursor})
    return CustomerList(customers=[Customer(**c) for c in data["items"]], next_cursor=data.get("next_cursor"))


@mcp.tool(title="List overdue invoices", annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
async def list_overdue_invoices(
    customer_id: Annotated[str | None, Field(pattern=r"^cus_[a-z0-9]+$", description="Limit to one customer.")] = None,
    min_days_overdue: Annotated[int, Field(ge=1, le=365)] = 1,
) -> list[Invoice]:
    """List open invoices past their due date, oldest first, at most 50. Use for questions like
    'who owes us money?' or 'what is overdue for Acme?'."""
    data = await call_api("GET", "/v1/invoices", params={
        "status": "overdue", "customer": customer_id, "min_days": min_days_overdue, "limit": 50})
    return [Invoice(**i) for i in data["items"]]


class LineItem(BaseModel):
    description: Annotated[str, Field(min_length=1, max_length=200)]
    quantity: Annotated[int, Field(ge=1, le=10_000)]
    unit_price: Annotated[str, Field(pattern=r"^\d+(\.\d{1,2})?$", description="Decimal string, e.g. '49.00'.")]


@mcp.tool(title="Prepare an invoice", annotations=ToolAnnotations(read_only_hint=False, destructive_hint=False, idempotent_hint=True))
async def prepare_invoice(
    customer_id: Annotated[str, Field(pattern=r"^cus_[a-z0-9]+$")],
    line_items: Annotated[list[LineItem], Field(min_length=1, max_length=50)],
    due_in_days: Annotated[int, Field(ge=0, le=120)] = 30,
) -> InvoicePreview:
    """Create a DRAFT invoice and return a preview plus a confirmation_token. Nothing is sent.
    Show the summary to the user and call send_invoice only after they approve it."""
    data = await call_api("POST", "/v1/invoices/drafts", json={
        "customer": customer_id, "items": [li.model_dump() for li in line_items], "due_in_days": due_in_days})
    return InvoicePreview(**data)


@mcp.tool(title="Send an invoice", annotations=ToolAnnotations(read_only_hint=False, destructive_hint=True, idempotent_hint=True))
async def send_invoice(
    invoice_id: Annotated[str, Field(pattern=r"^inv_[a-z0-9]+$")],
    confirmation_token: Annotated[str, Field(description="From prepare_invoice. Proves the user saw the preview.")],
) -> Invoice:
    """Email a prepared invoice to the customer. This cannot be undone. Only call it after the
    user has explicitly approved the preview from prepare_invoice."""
    token = get_access_token()
    if token is None or "invoices:send" not in token.scopes:
        raise ToolError("Sending invoices needs the invoices:send permission. Ask the user to reconnect with it.")
    data = await call_api("POST", f"/v1/invoices/{invoice_id}/send",
                          json={"confirmation_token": confirmation_token},
                          headers={"Idempotency-Key": f"send:{invoice_id}"})
    return Invoice(**data)


if __name__ == "__main__":
    mcp.run(
        transport="streamable-http", host="0.0.0.0", port=8080,
        transport_security=TransportSecuritySettings(allowed_hosts=["mcp.invoicing.example"],
                                                     allowed_origins=["https://mcp.invoicing.example"]),
    )
