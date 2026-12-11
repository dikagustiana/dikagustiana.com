/**
 * The MCP server for dikagustiana.com: public, read-only, published content only.
 * Tools are thin wrappers over SiteReader; every answer is JSON text plus a
 * link back to the page on the site.
 */
import { McpServer } from '@modelcontextprotocol/sdk/server/mcp.js';
import { z } from 'zod';
import { MODEL_PARTS, SiteReadError, SiteReader, type ModelPart } from './site.js';

export const SERVER_INFO = { name: 'dikagustiana.com', version: '1.0.0' } as const;

const INSTRUCTIONS = [
  "Read-only access to Dika Gustiana's public writing at dikagustiana.com:",
  'essays on finance, accounting, green transition, Foundations of Knowing and The Next Big Thing,',
  'plus the approved company models in Finance in Action (IDX issuers).',
  'Start with list_sections or search_essays, then get_essay for the full text.',
  'Only published content is visible. Cite the essay URL when quoting.',
].join(' ');

type ToolResult = { content: { type: 'text'; text: string }[]; isError?: boolean };

function json(value: unknown): ToolResult {
  return { content: [{ type: 'text', text: JSON.stringify(value, null, 2) }] };
}

function fail(message: string): ToolResult {
  return { content: [{ type: 'text', text: message }], isError: true };
}

async function guard(run: () => Promise<ToolResult>): Promise<ToolResult> {
  try {
    return await run();
  } catch (error) {
    if (error instanceof SiteReadError) return fail(error.message);
    console.error('[mcp] tool failed', error);
    return fail('The site could not answer this request. Try again shortly.');
  }
}

const sectionArg = z
  .string()
  .optional()
  .describe(
    "Section slug to filter by: 'finance', 'accounting', 'green-transition', 'critical-thinking' (Foundations of Knowing) or 'next-big-thing'.",
  );

export function buildServer(reader: SiteReader): McpServer {
  const server = new McpServer(SERVER_INFO, { instructions: INSTRUCTIONS });

  server.registerTool(
    'list_sections',
    {
      title: 'List sections',
      description:
        'The structure of dikagustiana.com: its sections with their parts, the Finance curriculum (tracks and modules), and how many published essays each holds.',
      inputSchema: {},
      annotations: { readOnlyHint: true, openWorldHint: false },
    },
    () => guard(async () => json(await reader.structure())),
  );

  server.registerTool(
    'search_essays',
    {
      title: 'Search essays',
      description: 'Find published essays whose title, summary or body contains the query. Returns slugs to pass to get_essay.',
      inputSchema: {
        query: z.string().min(2).max(200).describe('Words to look for, e.g. "cost of capital" or "PSAK 338".'),
        section: sectionArg,
        limit: z.number().int().min(1).max(25).optional().describe('Maximum results, default 10.'),
      },
      annotations: { readOnlyHint: true, openWorldHint: false },
    },
    ({ query, section, limit }) =>
      guard(async () => {
        const results = await reader.searchEssays(query, { section, limit });
        return json({ query, count: results.length, results });
      }),
  );

  server.registerTool(
    'list_recent_essays',
    {
      title: 'Recent essays',
      description: 'The most recently published essays, newest first, optionally within one section.',
      inputSchema: {
        section: sectionArg,
        limit: z.number().int().min(1).max(50).optional().describe('How many, default 10.'),
      },
      annotations: { readOnlyHint: true, openWorldHint: false },
    },
    ({ section, limit }) => guard(async () => json(await reader.recentEssays({ section, limit }))),
  );

  server.registerTool(
    'get_essay',
    {
      title: 'Read an essay',
      description:
        'The full text of one published essay as Markdown, with its deck, key takeaways, references and canonical URL.',
      inputSchema: {
        slug: z.string().min(1).max(200).describe('The essay slug, from search_essays or list_recent_essays.'),
      },
      annotations: { readOnlyHint: true, openWorldHint: false },
    },
    ({ slug }) =>
      guard(async () => {
        const essay = await reader.essay(slug.trim());
        if (!essay) return fail(`No published essay has the slug "${slug}".`);
        return json(essay);
      }),
  );

  server.registerTool(
    'list_company_models',
    {
      title: 'List company models',
      description:
        'The approved Finance in Action company models (IDX-listed issuers): ticker, name, sub-industry, version and latest quarter.',
      inputSchema: {},
      annotations: { readOnlyHint: true, openWorldHint: false },
    },
    () => guard(async () => json(await reader.models())),
  );

  server.registerTool(
    'get_company_model',
    {
      title: 'Read a company model',
      description:
        'One approved company model by ticker. Returns meta plus the parts asked for: unitEconomics and peerBand by default; periods, sheets (full statements, large) and driverTree on request.',
      inputSchema: {
        ticker: z.string().min(2).max(10).describe('IDX ticker, e.g. "PTBA".'),
        parts: z
          .array(z.enum(MODEL_PARTS))
          .optional()
          .describe('Parts to include. Default: ["unitEconomics", "peerBand"].'),
      },
      annotations: { readOnlyHint: true, openWorldHint: false },
    },
    ({ ticker, parts }) =>
      guard(async () => {
        const wanted: ModelPart[] = parts?.length ? parts : ['unitEconomics', 'peerBand'];
        const model = await reader.model(ticker, wanted);
        if (!model) return fail(`No approved model for ticker "${ticker}". Call list_company_models for the list.`);
        return json(model);
      }),
  );

  return server;
}
