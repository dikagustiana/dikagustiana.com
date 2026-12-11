/**
 * Read-only access to the site's public content, for the MCP endpoint (api/mcp.ts).
 *
 * Everything here goes through PostgREST with the site's publishable key and
 * no session, so the database answers as `anon`: RLS serves published essays
 * only (`essays_select_anon_published`) and approved model packages only
 * (`fia.model_packages`). The explicit `published=eq.true` filters repeat that
 * rule on purpose, as src/lib/publication.ts does; nothing here can widen it.
 *
 * Nothing is written. The fetch is injectable so tests run without a network.
 */
import { essayUrl, essayUrlInputFromRow } from '../../src/lib/essayUrl.js';
import { normaliseReference, type EssayPresentation } from '../../src/lib/presentation.js';
import { citedIndexes, publicReferences } from '../../src/lib/editorial/referenceAnnotations.js';
import { htmlToMarkdown } from './markdown.js';

export const SITE_ORIGIN = 'https://www.dikagustiana.com';
const FALLBACK_SUPABASE_URL = 'https://asypkbkiebjvvpimewfp.supabase.co';

/** Display names for section slugs whose label differs from the slug. */
const SECTION_LABEL: Record<string, string> = {
  'critical-thinking': 'Foundations of Knowing',
  'critical-thinking-research': 'Foundations of Knowing',
  'next-big-thing': 'The Next Big Thing',
  'green-transition': 'Green Transition',
  finance: 'Finance',
  accounting: 'Accounting',
};

export type Fetch = typeof fetch;

export interface SiteConfig {
  supabaseUrl: string;
  key: string;
  fetch?: Fetch;
}

export class SiteReadError extends Error {}

/** The site's own settings, as the SPA and the prerender read them. */
export function configFromEnv(env: Record<string, string | undefined> = process.env): SiteConfig {
  const raw = env.VITE_SUPABASE_URL ?? env.SUPABASE_URL ?? '';
  // The dev relay is never the target here, same as scripts/prerender.mjs.
  const supabaseUrl = raw.includes('supabase.co') ? raw : FALLBACK_SUPABASE_URL;
  const key = env.VITE_SUPABASE_PUBLISHABLE_KEY ?? env.SUPABASE_ANON_KEY ?? '';
  if (!key) throw new SiteReadError('The site key is not configured on this deployment.');
  return { supabaseUrl: supabaseUrl.replace(/\/$/, ''), key };
}

const ESSAY_LIST_SELECT = [
  'slug',
  'title',
  'snippet',
  'section',
  'phase',
  'finance_section',
  'fsli_slug',
  'topic',
  'date',
  'read_time',
  'updated_at',
  'finance_modules!essays_module_id_fkey(slug,title,track_slug)',
].join(',');

const ESSAY_FULL_SELECT = [ESSAY_LIST_SELECT, 'author', 'content', 'presentation', 'learning_outcomes', 'prerequisites'].join(',');

interface EssayRow {
  slug: string;
  title: string;
  snippet: string | null;
  section: string | null;
  phase: string | null;
  finance_section: string | null;
  fsli_slug: string | null;
  topic: string | null;
  date: string | null;
  read_time: string | null;
  updated_at: string;
  finance_modules: { slug: string | null; title: string | null; track_slug: string | null } | null;
  author?: string | null;
  content?: string | null;
  presentation?: EssayPresentation | null;
  learning_outcomes?: string[] | null;
  prerequisites?: string[] | null;
}

export interface EssaySummary {
  slug: string;
  title: string;
  section: string;
  placement: string | null;
  date: string | null;
  readTime: string | null;
  snippet: string | null;
  url: string;
}

export interface Essay extends EssaySummary {
  author: string | null;
  deck: string | null;
  keyTakeaways: string[];
  learningOutcomes: string[];
  prerequisites: string[];
  bodyMarkdown: string;
  references: { label: string; url?: string }[];
  updatedAt: string;
}

export interface ModelSummary {
  ticker: string;
  name: string;
  subIndustry: string;
  version: string;
  latestQuarter: string | null;
  depth: string | null;
  status: string | null;
  url: string;
}

/** The fields of a package's meta this module reads (src/lib/finance-in-action/contract/types.ts PackageMeta). */
interface PackageMetaLite {
  ticker: string;
  name: string;
  subIndustry: string;
  version: string;
  asOf?: { latestQuarter?: string };
  depth?: string;
  status?: string;
}

/** The parts of a model package a reader may ask for. The workpaper is admin-only and never served. */
export const MODEL_PARTS = ['meta', 'periods', 'sheets', 'driverTree', 'unitEconomics', 'peerBand'] as const;
export type ModelPart = (typeof MODEL_PARTS)[number];

/** Quote a value for a PostgREST filter, so commas and parentheses in user text stay text. */
function quote(value: string): string {
  return `"${value.replace(/\\/g, '\\\\').replace(/"/g, '\\"')}"`;
}

/** `*` is PostgREST's wildcard in like patterns; a literal % or _ is escaped. */
function likePattern(q: string): string {
  return `*${q.replace(/[%_]/g, (c) => `\\${c}`).replace(/\*/g, ' ')}*`;
}

export function sectionLabel(slug: string | null | undefined): string {
  if (!slug) return 'Unplaced';
  return SECTION_LABEL[slug] ?? slug.replace(/-/g, ' ').replace(/\b\w/g, (c) => c.toUpperCase());
}

function absolute(path: string): string {
  return `${SITE_ORIGIN}${path}`;
}

function toSummary(row: EssayRow): EssaySummary {
  const mod = row.finance_modules;
  const placement = mod?.title ?? row.phase ?? row.fsli_slug ?? row.topic ?? null;
  return {
    slug: row.slug,
    title: row.title,
    section: sectionLabel(row.section),
    placement,
    date: row.date,
    readTime: row.read_time,
    snippet: row.snippet,
    url: absolute(essayUrl(essayUrlInputFromRow(row)) ?? `/essays/${row.slug}`),
  };
}

export class SiteReader {
  private readonly base: string;
  private readonly key: string;
  private readonly fetchImpl: Fetch;

  constructor(config: SiteConfig) {
    this.base = `${config.supabaseUrl}/rest/v1`;
    this.key = config.key;
    this.fetchImpl = config.fetch ?? fetch;
  }

  private async get<T>(path: string, schema?: string): Promise<T> {
    const headers: Record<string, string> = { apikey: this.key, Accept: 'application/json' };
    if (schema) headers['Accept-Profile'] = schema;
    const res = await this.fetchImpl(`${this.base}/${path}`, { headers });
    if (!res.ok) {
      // The body may carry PostgREST's detail; it is logged by the caller, not shown.
      throw new SiteReadError(`The site's database answered HTTP ${res.status}.`);
    }
    return (await res.json()) as T;
  }

  /** Sections, Finance tracks with their modules, and how many published essays each holds. */
  async structure() {
    const [sections, tracks, modules, published] = await Promise.all([
      this.get<{ slug: string; name: string; manifesto: string | null; is_active: boolean | null }[]>(
        'sections?select=slug,name,manifesto,is_active&order=sort_order.asc.nullslast',
      ),
      this.get<{ slug: string; title: string; description: string | null }[]>(
        'finance_sections?select=slug,title,description&order=sort_order.asc',
      ),
      this.get<{ id: string; slug: string; title: string; track_slug: string; thesis: string | null }[]>(
        'finance_modules?select=id,slug,title,track_slug,thesis&order=sort_order.asc',
      ),
      this.get<{ section: string | null; phase: string | null; module_id: string | null }[]>(
        'essays?published=eq.true&select=section,phase,module_id',
      ),
    ]);

    const bySection = new Map<string, number>();
    const byPhase = new Map<string, Map<string, number>>();
    const byModule = new Map<string, number>();
    for (const e of published) {
      const s = e.section ?? 'unplaced';
      bySection.set(s, (bySection.get(s) ?? 0) + 1);
      if (e.phase) {
        const m = byPhase.get(s) ?? new Map<string, number>();
        m.set(e.phase, (m.get(e.phase) ?? 0) + 1);
        byPhase.set(s, m);
      }
      if (e.module_id) byModule.set(e.module_id, (byModule.get(e.module_id) ?? 0) + 1);
    }

    return {
      sections: sections
        .filter((s) => s.is_active !== false)
        .map((s) => ({
          slug: s.slug,
          name: s.name,
          manifesto: s.manifesto,
          publishedEssays: bySection.get(s.slug) ?? 0,
          parts: Object.fromEntries(byPhase.get(s.slug) ?? []),
        })),
      financeTracks: tracks.map((t) => ({
        slug: t.slug,
        title: t.title,
        description: t.description,
        modules: modules
          .filter((m) => m.track_slug === t.slug)
          .map((m) => ({ slug: m.slug, title: m.title, thesis: m.thesis, publishedEssays: byModule.get(m.id) ?? 0 })),
      })),
      totalPublishedEssays: published.length,
    };
  }

  async searchEssays(query: string, opts: { section?: string; limit?: number } = {}): Promise<EssaySummary[]> {
    const limit = Math.min(Math.max(opts.limit ?? 10, 1), 25);
    const p = quote(likePattern(query.trim()));
    const params = [
      'published=eq.true',
      `select=${encodeURIComponent(ESSAY_LIST_SELECT)}`,
      `or=${encodeURIComponent(`(title.ilike.${p},snippet.ilike.${p},content.ilike.${p})`)}`,
      'order=date.desc.nullslast',
      `limit=${limit}`,
    ];
    if (opts.section) params.push(`section=eq.${encodeURIComponent(opts.section)}`);
    const rows = await this.get<EssayRow[]>(`essays?${params.join('&')}`);
    // Title hits first: they are what someone searching usually means.
    const q = query.trim().toLowerCase();
    return rows
      .map(toSummary)
      .sort((a, b) => Number(b.title.toLowerCase().includes(q)) - Number(a.title.toLowerCase().includes(q)));
  }

  async recentEssays(opts: { section?: string; limit?: number } = {}): Promise<EssaySummary[]> {
    const limit = Math.min(Math.max(opts.limit ?? 10, 1), 50);
    const params = [
      'published=eq.true',
      `select=${encodeURIComponent(ESSAY_LIST_SELECT)}`,
      'order=date.desc.nullslast,updated_at.desc',
      `limit=${limit}`,
    ];
    if (opts.section) params.push(`section=eq.${encodeURIComponent(opts.section)}`);
    return (await this.get<EssayRow[]>(`essays?${params.join('&')}`)).map(toSummary);
  }

  async essay(slug: string): Promise<Essay | null> {
    const rows = await this.get<EssayRow[]>(
      `essays?published=eq.true&slug=eq.${encodeURIComponent(slug)}&select=${encodeURIComponent(ESSAY_FULL_SELECT)}&limit=1`,
    );
    const row = rows[0];
    if (!row) return null;
    const html = row.content ?? '';
    const pres: EssayPresentation = row.presentation ?? {};
    const refs = (pres.references ?? []).map(normaliseReference);
    return {
      ...toSummary(row),
      author: row.author ?? null,
      deck: pres.deck ?? null,
      keyTakeaways: pres.key_takeaways ?? [],
      learningOutcomes: row.learning_outcomes ?? [],
      prerequisites: row.prerequisites ?? [],
      bodyMarkdown: htmlToMarkdown(html),
      references: publicReferences(refs, citedIndexes(html)),
      updatedAt: row.updated_at,
    };
  }

  /** The approved company models (Finance in Action), newest package per ticker. */
  async models(): Promise<ModelSummary[]> {
    const rows = await this.get<{ meta: PackageMetaLite | null }[]>('model_packages?select=meta:package->meta', 'fia');
    return rows
      .map((r) => r.meta)
      .filter((m): m is PackageMetaLite => !!m && typeof m.ticker === 'string')
      .map((m) => ({
        ticker: m.ticker,
        name: m.name,
        subIndustry: m.subIndustry,
        version: m.version,
        latestQuarter: m.asOf?.latestQuarter ?? null,
        depth: m.depth ?? null,
        status: m.status ?? null,
        url: absolute(`/finance/finance-in-action/${String(m.ticker).toLowerCase()}`),
      }))
      .sort((a, b) => a.ticker.localeCompare(b.ticker));
  }

  async model(ticker: string, parts: ModelPart[]): Promise<Record<string, unknown> | null> {
    const wanted = [...new Set<ModelPart>(['meta', ...parts])];
    const select = wanted.map((p) => `${p}:package->${p}`).join(',');
    const t = ticker.trim().toUpperCase();
    const rows = await this.get<Record<string, unknown>[]>(
      `model_packages?select=${encodeURIComponent(select)}&${encodeURIComponent('package->meta->>ticker')}=eq.${encodeURIComponent(t)}&limit=1`,
      'fia',
    );
    const row = rows[0];
    if (!row) return null;
    return { ...row, url: absolute(`/finance/finance-in-action/${t.toLowerCase()}`) };
  }
}
