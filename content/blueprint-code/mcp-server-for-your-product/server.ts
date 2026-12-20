// MCP server for an invoicing product (TypeScript, MCP SDK v2). Thin layer over the product's existing API.
import { McpServer, createMcpHandler, type AuthInfo } from '@modelcontextprotocol/server';
import { toNodeHandler } from '@modelcontextprotocol/node';
import {
  createMcpExpressApp, requireBearerAuth, mcpAuthMetadataRouter, getOAuthProtectedResourceMetadataUrl,
} from '@modelcontextprotocol/express';
import * as z from 'zod/v4';
import { verifier, oauthMetadata, exchangeForApiToken } from './auth.js'; // your JWKS check + RFC 8693 exchange

const API = process.env.INVOICING_API_URL!;
const RESOURCE = new URL('https://mcp.invoicing.example/mcp');

// One place that turns API failures into tool errors the model can act on.
class ToolFailure extends Error {}

async function callApi(auth: AuthInfo | undefined, method: string, path: string, body?: unknown, headers: Record<string, string> = {}) {
  if (!auth) throw new ToolFailure('Not signed in. Ask the user to connect their Invoicing account.');
  const apiToken = await exchangeForApiToken(auth.token); // never forward the MCP token itself
  let res: Response;
  try {
    res = await fetch(new URL(path, API), {
      method, signal: AbortSignal.timeout(8000),
      headers: { Authorization: `Bearer ${apiToken}`, 'Content-Type': 'application/json', ...headers },
      body: body === undefined ? undefined : JSON.stringify(body),
    });
  } catch {
    throw new ToolFailure('The Invoicing API timed out. Wait a few seconds and try once more.');
  }
  if (res.ok) return res.json();
  const detail = ((await res.json().catch(() => ({}))) as { message?: string }).message ?? '';
  switch (res.status) {
    case 404: throw new ToolFailure(`Not found: ${detail || path}. Check the ID, or search for it first.`);
    case 403: throw new ToolFailure("The user's role does not allow this action. Tell the user; do not retry.");
    case 400: case 409: case 422: throw new ToolFailure(`The request was rejected: ${detail}. Fix the arguments and try again.`);
    case 429: throw new ToolFailure(`Rate limited. Retry after ${res.headers.get('Retry-After') ?? '30'} seconds.`);
    default: throw new ToolFailure('The Invoicing service had an internal error. Try again later; do not retry now.');
  }
}

const Customer = z.object({
  customer_id: z.string().describe('Stable ID, e.g. cus_8f2k. Use this in other tools.'),
  name: z.string(), email: z.string(), currency: z.string().describe('ISO 4217 code, e.g. USD.'),
});

function buildServer(auth: AuthInfo | undefined) {
  const server = new McpServer({ name: 'invoicing', version: '1.4.0' });

  server.registerTool('search_customers', {
    title: 'Search customers',
    description: 'Find customers by name, email or company. Use this to get a customer_id before any other ' +
      'customer or invoice tool. Do not use it to list every customer; narrow the query instead.',
    inputSchema: z.object({
      query: z.string().min(2).max(100).describe('Name, email or company. Partial matches work.'),
      limit: z.number().int().min(1).max(25).default(10).describe('Results per page.'),
      cursor: z.string().optional().describe('next_cursor from a previous call.'),
    }),
    outputSchema: z.object({ customers: z.array(Customer), next_cursor: z.string().nullable() }),
    annotations: { readOnlyHint: true, openWorldHint: false },
  }, async ({ query, limit, cursor }) => {
    const qs = new URLSearchParams({ q: query, limit: String(limit), ...(cursor ? { cursor } : {}) });
    const data = await callApi(auth, 'GET', `/v1/customers?${qs}`);
    const out = { customers: data.items, next_cursor: data.next_cursor ?? null };
    return { content: [{ type: 'text', text: JSON.stringify(out) }], structuredContent: out };
  });

  server.registerTool('send_invoice', {
    title: 'Send an invoice',
    description: 'Email a prepared invoice to the customer. This cannot be undone. Only call it after the ' +
      'user has explicitly approved the preview from prepare_invoice.',
    inputSchema: z.object({
      invoice_id: z.string().regex(/^inv_[a-z0-9]+$/),
      confirmation_token: z.string().describe('From prepare_invoice. Proves the user saw the preview.'),
    }),
    annotations: { readOnlyHint: false, destructiveHint: true, idempotentHint: true },
  }, async ({ invoice_id, confirmation_token }) => {
    if (!auth?.scopes.includes('invoices:send')) {
      return { isError: true, content: [{ type: 'text', text:
        'Sending invoices needs the invoices:send permission. Ask the user to reconnect with it.' }] };
    }
    const inv = await callApi(auth, 'POST', `/v1/invoices/${invoice_id}/send`,
      { confirmation_token }, { 'Idempotency-Key': `send:${invoice_id}` });
    return { content: [{ type: 'text', text: `Sent invoice ${inv.invoice_id} (${inv.total} ${inv.currency}).` }] };
  });

  // ...list_overdue_invoices and prepare_invoice follow the same pattern.
  return server;
}

// A new server per request: the 2026-07-28 protocol is stateless, so any replica can serve any call.
const handler = createMcpHandler(({ authInfo }) => buildServer(authInfo));

const app = createMcpExpressApp({ host: '0.0.0.0', allowedHosts: ['mcp.invoicing.example'] });
app.use(mcpAuthMetadataRouter({ oauthMetadata, resourceServerUrl: RESOURCE })); // RFC 9728 discovery
const auth = requireBearerAuth({
  verifier, requiredScopes: ['invoices:read'],
  resourceMetadataUrl: getOAuthProtectedResourceMetadataUrl(RESOURCE),
  expectedResource: RESOURCE,                     // reject tokens minted for another server
});
const node = toNodeHandler(handler);
app.all('/mcp', auth, (req, res) => void node(req, res, req.body));
app.listen(8080);
