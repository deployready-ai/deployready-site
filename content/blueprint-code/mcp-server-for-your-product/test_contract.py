import pytest
from mcp import Client
from invoicing_mcp.server import mcp

@pytest.fixture
def anyio_backend():
    return "asyncio"

@pytest.fixture
async def client():
    async with Client(mcp) as c:
        yield c

@pytest.mark.anyio
async def test_tool_contract(client):
    tools = {t.name: t for t in (await client.list_tools()).tools}
    assert sorted(tools) == ["list_overdue_invoices", "prepare_invoice", "search_customers", "send_invoice"]
    assert tools["send_invoice"].annotations.destructive_hint is True
    assert tools["search_customers"].annotations.read_only_hint is True

@pytest.mark.anyio
async def test_bad_arguments_return_a_fixable_error(client):
    r = await client.call_tool("search_customers", {"query": "a"})
    assert r.is_error
    assert "at least 2 characters" in r.content[0].text
