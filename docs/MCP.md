# dikagustiana.com as an MCP server

**Endpoint:** `https://www.dikagustiana.com/api/mcp` (Streamable HTTP, stateless, JSON responses)
**Access:** public, read-only, published content only. No login.

## What it serves

| Tool | Returns |
|---|---|
| `list_sections` | Sections and their parts, the Finance tracks and modules, published-essay counts |
| `search_essays(query, section?, limit?)` | Published essays whose title, snippet or body match; slug, URL, snippet |
| `list_recent_essays(section?, limit?)` | Newest published essays |
| `get_essay(slug)` | Full body as Markdown, deck, key takeaways, references, canonical URL |
| `list_company_models` | Approved Finance in Action packages (`fia.model_packages`) |
| `get_company_model(ticker, parts?)` | One package: meta plus `unitEconomics`, `peerBand` by default; `periods`, `sheets`, `driverTree` on request |

## What it never serves

- Drafts: every read uses the publishable key with no session, so RLS answers as `anon`
  (`essays_select_anon_published`), and every essay query also filters `published=eq.true`.
- Reference annotations (VERIFIED / UNVERIFIED / UNAVAILABLE / MISNUMBERED): stripped with the
  same rules as the public essay pages (`src/lib/editorial/referenceAnnotations.ts`).
- A model's `workpaper`: admin-only on the site, so it is not a selectable part.
- The book library (R2): other authors' works.
- Anything written: there is no write tool.

## Files

- `api/mcp.ts`: the Vercel Function (GET/POST/DELETE/OPTIONS). A plain browser GET returns a description.
- `api/_lib/server.ts`: tool definitions.
- `api/_lib/site.ts`: PostgREST reads, canonical URLs via `src/lib/essayUrl.ts`.
- `api/_lib/markdown.ts`: essay HTML to Markdown (TipTap math kept as `$…$`, tables as GFM).
- `tests/unit/mcpServer.test.ts`: end to end over the MCP wire format against a stubbed PostgREST.
- `vercel.json`: the SPA rewrite now skips `/api/`.

Imports inside `api/` carry `.js` extensions because the function runs as native ESM on Vercel.

## Configuration

None new. The function reads `VITE_SUPABASE_URL` and `VITE_SUPABASE_PUBLISHABLE_KEY`, which the
Vercel project already has for the build. Vercel environment variables also reach functions at runtime.

## Connect

- Claude (web/desktop): add a custom connector with the URL above.
- Claude Code: `claude mcp add --transport http dikagustiana https://www.dikagustiana.com/api/mcp`
- Check by hand: `npx @modelcontextprotocol/inspector` and point it at the URL.
