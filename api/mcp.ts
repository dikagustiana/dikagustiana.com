/**
 * https://www.dikagustiana.com/api/mcp — the site as an MCP server.
 *
 * Streamable HTTP, stateless: every request builds a fresh server and
 * transport, which suits a serverless function (no sessions to keep between
 * invocations). Public and read-only; see api/_lib/site.ts for what it reads.
 */
import { WebStandardStreamableHTTPServerTransport } from '@modelcontextprotocol/sdk/server/webStandardStreamableHttp.js';
import { buildServer } from './_lib/server.js';
import { SiteReader, configFromEnv } from './_lib/site.js';

const CORS: Record<string, string> = {
  'Access-Control-Allow-Origin': '*',
  'Access-Control-Allow-Methods': 'GET, POST, DELETE, OPTIONS',
  'Access-Control-Allow-Headers': 'Content-Type, Accept, Authorization, Mcp-Session-Id, Mcp-Protocol-Version, Last-Event-ID',
  'Access-Control-Expose-Headers': 'Mcp-Session-Id, Mcp-Protocol-Version',
};

function withCors(res: Response): Response {
  const headers = new Headers(res.headers);
  for (const [k, v] of Object.entries(CORS)) headers.set(k, v);
  return new Response(res.body, { status: res.status, statusText: res.statusText, headers });
}

export async function handle(request: Request, reader?: SiteReader): Promise<Response> {
  if (request.method === 'OPTIONS') return new Response(null, { status: 204, headers: CORS });

  // A browser visit gets a pointer instead of a protocol error.
  if (request.method === 'GET' && !(request.headers.get('accept') ?? '').includes('text/event-stream')) {
    return withCors(
      Response.json({
        name: 'dikagustiana.com MCP server',
        transport: 'streamable-http',
        endpoint: 'https://www.dikagustiana.com/api/mcp',
        access: 'public, read-only, published content only',
        tools: ['list_sections', 'search_essays', 'list_recent_essays', 'get_essay', 'list_company_models', 'get_company_model'],
      }),
    );
  }

  let siteReader = reader;
  if (!siteReader) {
    try {
      siteReader = new SiteReader(configFromEnv());
    } catch (error) {
      console.error('[mcp] configuration', error);
      return withCors(Response.json({ error: 'Server is not configured.' }, { status: 500 }));
    }
  }

  const server = buildServer(siteReader);
  const transport = new WebStandardStreamableHTTPServerTransport({
    sessionIdGenerator: undefined,
    enableJsonResponse: true,
  });
  await server.connect(transport);
  try {
    return withCors(await transport.handleRequest(request));
  } finally {
    // Stateless: nothing outlives the request.
    void transport.close();
    void server.close();
  }
}

export const GET = (request: Request) => handle(request);
export const POST = (request: Request) => handle(request);
export const DELETE = (request: Request) => handle(request);
export const OPTIONS = (request: Request) => handle(request);
