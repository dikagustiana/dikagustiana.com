import { engine } from './engine';
import { dataAssets } from './data';
import { english } from './english';
import { createHash } from 'node:crypto';
import { readFileSync, realpathSync, statSync } from 'node:fs';
import path from 'node:path';
import type { Plugin, Connect } from 'vite';

export function digest(source: string | Buffer) {
  return createHash('sha256').update(source).digest('hex');
}

export function privatePath(file = '') {
  if (path.isAbsolute(file)) {
    try {
      const input = realpathSync(file);
      const rel = path.relative(realpathSync(process.cwd()), input);
      if (path.isAbsolute(rel) || rel.startsWith('..' + path.sep)) return input;
    } catch {
      /* keep private paths out of logs */
    }
  }
  throw new Error('Industry requires a private absolute path outside the checkout.');
}

export function original(file: string) {
  const src = privatePath(file);
  if (path.basename(src) !== 'Industry-Blueprints-Grup-2027-2035-v2.html' || !statSync(src).isFile())
    throw new Error('Invalid Industry reference.');
  const bytes = readFileSync(src);
  if (digest(bytes) !== 'f39d8014ed5db311e464694577337c255c1163d45432f80acffca70216c2af10')
    throw new Error('Unexpected Industry reference checksum.');
  const [before, body, after] = bytes.toString().split(/<\/?script>/);
  const js = body.replace("site='https://dikagustiana.com'", 'site=window.location.origin');
  const html = before
    .replace('class="brand" href="https://dikagustiana.com/"', 'class="brand" href="/"')
    .replace('</head>', '<meta name="robots" content="noindex,nofollow"></head>');
  return { html, js, after };
}

export function assets(doc: ReturnType<typeof original>, folder = 'industry') {
  const name = folder + '/app-' + digest(doc.js).slice(0, 12) + '.js';
  return new Map([
    [folder + '/index.html', doc.html + '<script src="/' + name + '"></script>' + doc.after],
    [name, doc.js],
  ]);
}

function serve(files: Map<string, string>): Connect.NextHandleFunction {
  return (req, res, next) => {
    const key = req.url?.split('?')[0].slice(1) ?? '';
    if ((key === 'industry' || key === 'industry/') && files.has('industry/index.html')) {
      res
        .writeHead(302, { Location: '/industry/index.html#industry', 'Cache-Control': 'no-store' })
        .end();
      return;
    }
    if (!/^industry(?:-data)?\//.test(key)) return next();
    res.setHeader('Cache-Control', 'no-store');
    if (!['GET', 'HEAD'].includes(req.method ?? '')) {
      res.setHeader('Allow', 'GET, HEAD');
      res.writeHead(405).end();
      return;
    }
    const source = files.get(key);
    if (!source) {
      res.writeHead(404).end();
      return;
    }
    res.setHeader(
      'Content-Type',
      (key.endsWith('.html')
        ? 'text/html'
        : key.endsWith('.json')
          ? 'application/json'
          : 'text/javascript') + '; charset=utf-8',
    );
    res.setHeader('Content-Length', Buffer.byteLength(source));
    res.end(req.method === 'HEAD' ? undefined : source);
  };
}

export function industryPreview(env = process.env): Plugin {
  const demo = env.INDUSTRY_PREVIEW === '1';
  const data = env.INDUSTRY_DATA_LOCAL === '1';
  const integrated = env.INDUSTRY_INTEGRATED === '1';
  const published =
    env.INDUSTRY_PUBLISHED === '1' || (env.VERCEL === '1' && env.INDUSTRY_PUBLISHED !== '0');
  if (published && (demo || data || integrated)) throw new Error('Use a single Industry mode.');
  const enabled = demo || data || integrated || published;
  if (integrated && (demo || data || !env.INDUSTRY_ENGLISH_PATH || !env.INDUSTRY_NICKEL_MANIFEST))
    throw new Error('Integrated Industry requires English and a verified manifest in its own mode.');
  if (!published && enabled && (env.VERCEL || env.CI || (demo && data)))
    throw new Error('Use a single Industry mode on a local machine only.');
  const entry = data ? '/industry-data/index.html' : '/industry/index.html#industry';
  const plugin: Plugin = {
    name: 'industry',
    config: () => ({
      define: {
        __INDUSTRY_PREVIEW__: JSON.stringify(enabled),
        __INDUSTRY_ENTRY__: JSON.stringify(enabled ? entry : ''),
      },
    }),
  };
  if (!enabled) return plugin;
  if (published) {
    const files = publishedAssets();
    return {
      ...plugin,
      configureServer(server) {
        server.middlewares.use(serve(files));
      },
      generateBundle() {
        for (const [fileName, source] of files) this.emitFile({ type: 'asset', fileName, source });
      },
    };
  }

  const reports =
    data || integrated
      ? dataAssets(
          privatePath(env.INDUSTRY_DATA_DIR),
          env.INDUSTRY_REGISTRY_SHA256 ?? '',
          env.INDUSTRY_NICKEL_MANIFEST ? privatePath(env.INDUSTRY_NICKEL_MANIFEST) : undefined,
        )
      : undefined;
  const files =
    data && reports ? reports.files : demoAssets(env, integrated ? reports?.source : undefined);
  if (integrated && reports) {
    for (const [name, body] of reports.files) {
      if (name.endsWith('.json')) files.set(name, body);
    }
  }
  return {
    ...plugin,
    configurePreviewServer(server) {
      localOnly(server.config.preview.host);
    },
    configureServer(server) {
      localOnly(server.config.server.host);
      if (integrated && reports && env.INDUSTRY_ENGINE_PYTHON) {
        const worker = engine(
          privatePath(env.INDUSTRY_ENGINE_PYTHON),
          privatePath(env.INDUSTRY_HORIZON_ROOT),
          privatePath(env.INDUSTRY_NICKEL_ROOT),
        );
        server.middlewares.use(worker.middleware);
        const local = demoAssets(
          env,
          'industryPanel.drivers=' + JSON.stringify(worker.drivers) + ';' + reports.source,
        );
        for (const [name, body] of files) if (name.endsWith('.json')) local.set(name, body);
        server.middlewares.use(serve(local));
      } else server.middlewares.use(serve(files));
    },
    generateBundle() {
      for (const [fileName, source] of files) this.emitFile({ type: 'asset', fileName, source });
    },
  };
}
function localOnly(host?: boolean | string) {
  if (!['127.0.0.1', 'localhost', '::1'].includes(String(host)))
    throw new Error('Industry requires --host 127.0.0.1');
}

export function demoAssets(env: NodeJS.ProcessEnv, reader?: string) {
  const doc = original(env.INDUSTRY_HTML_PATH ?? '');
  if (!env.INDUSTRY_ENGLISH_PATH) return assets(doc);
  const page = english(
    doc,
    privatePath(env.INDUSTRY_ENGLISH_PATH),
    privatePath(env.INDUSTRY_ESSAYS_PATH),
  );
  if (reader) {
    const panel = readFileSync('scripts/industry/panel.js', 'utf8');
    const css = readFileSync('scripts/industry/reader.html', 'utf8')
      .split('<style>')[1]
      .split('</style>')[0];
    page.js =
      page.js
        .replaceAll("'Model PT'", "'Interactive illustrations'")
        .replace("['Proses','Business plan','Kontribusi']", "['DI-Lab', 'Illustration']")
        .replace("m?'ok':''", "m||x==='DI-Lab'?'ok':''")
        .replaceAll('href="#${d.href}"', 'href="#report/${d.id}"')
        .replace(
          "cta('Buka Business Plan','grup/0/plan'",
          "cta('Buka Business Plan','report/grup/0/plan'",
        )
        .replace(
          "if(integrated){if(!['kasus'",
          "if(kind==='report'){main.replaceChildren();return} if(integrated){if(!['kasus'",
        ) +
      '\n;{const industryPanel=(' +
      panel +
      ')(' +
      JSON.stringify(css) +
      ', library);' +
      reader +
      '}';
  }
  return assets(page);
}

function publishedAssets() {
  const dir = 'data/industry/';
  const manifest = JSON.parse(readFileSync(dir + 'release.json', 'utf8'));
  if (
    manifest.channel !== 'published' ||
    manifest.publication_approved !== true ||
    manifest.entries.length !== 90
  )
    throw new Error('Expected an approved Industry release.');
  const files = new Map<string, string>();
  for (const entry of manifest.entries) {
    if (
      !/^(industry\/(index\.html|app-[0-9a-f]{12}\.js)|industry-data\/[0-9a-f]{64}\.json)$/.test(
        entry.file,
      )
    )
      throw new Error('Unexpected Industry asset');
    const body = readFileSync(dir + entry.file, 'utf8');
    if (digest(body) !== entry.sha256 || files.has(entry.file))
      throw new Error('Invalid Industry asset');
    files.set(entry.file, body);
  }
  files.set('industry/release.json', JSON.stringify(manifest));
  return files;
}
