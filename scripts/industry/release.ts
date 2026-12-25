import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { transformSync } from 'esbuild';
import { demoAssets, digest, privatePath } from './preview';
import { dataAssets } from './data';

// Explicit release scopes. A different input revision needs separate review.
const root = privatePath(process.env.INDUSTRY_PROJECT_ROOT);
const out = resolve('data/industry');
const registryHash = '195469b5443d7c70ed56a891e9515cd8c25c558e27da9131ebaf01ff26d9d1c2';
const nickelFile = join(root, 'nikel-release', 'manifest-lokal.json');
const { files, source } = dataAssets(join(root, 'data'), registryHash, nickelFile);
const registry = JSON.parse(readFileSync(join(root, 'data', 'registry.json'), 'utf8'));
const nickel = JSON.parse(readFileSync(nickelFile, 'utf8'));
const entries = [];
function emit(file: string, body: string, metadata: Record<string, unknown> = {}) {
  const path = join(out, file);
  mkdirSync(dirname(path), { recursive: true });
  writeFileSync(path, body);
  entries.push({ file, sha256: digest(body), bytes: Buffer.byteLength(body), ...metadata });
}
const models = new Map<string, { id: string; status: string }>();
for (const [id, item] of Object.entries(registry.entries) as [
  string,
  { hash: string; status: string },
][]) {
  models.set(item.hash, { id, status: item.status });
}
for (const item of nickel.entries)
  models.set(item.sha256, { id: item.group_id + ' ' + item.structure, status: item.status });
let reader = source;
for (const [file, body] of files) {
  if (!file.endsWith('.json')) continue;
  const original = file.split('/')[1].slice(0, -5);
  const model = models.get(original);
  if (!model || !reader.includes(original)) throw new Error('Unrecognised release entry');
  const hash = digest(body);
  reader = reader.replaceAll(original, hash);
  emit('industry-data/' + hash + '.json', body, {
    ...model,
    periods: model.id.startsWith('nickel-') ? 'M/Q/Y' : 'Y',
    source_sha256: original,
  });
}
if (entries.length !== 88) throw new Error('Incomplete release');
const page = demoAssets(
  {
    INDUSTRY_HTML_PATH: join(
      root,
      'T3-Pasang-Mockup',
      'referensi',
      'Industry-Blueprints-Grup-2027-2035-v2.html',
    ),
    INDUSTRY_ENGLISH_PATH: join(root, 'english.json'),
    INDUSTRY_ESSAYS_PATH: join(root, 'essays.md'),
  },
  reader,
);
const [script, raw] = [...page].find(([file]) => file.endsWith('.js'))!;
const js = transformSync(raw.replace('DI-Lab · Local review', 'DI-Lab · Financial statements'), {
  minifyWhitespace: true,
  legalComments: 'inline',
  charset: 'utf8',
  target: 'es2022',
}).code;
const name = 'industry/app-' + digest(js).slice(0, 12) + '.js';
emit(name, js);
const html = page
  .get('industry/index.html')!
  .replace(script, name)
  .replace(
    '<meta name="robots" content="noindex,nofollow">',
    '<meta name="description" content="Explore 80 industries, fictional company accounts and the economics of Indonesian industrialisation.">',
  );
emit('industry/index.html', html);
const manifest = {
  channel: 'published',
  publication_approved: true,
  release_id: 'industry-' + digest(JSON.stringify(entries)).slice(0, 16),
  model_commit: registry.commit,
  nickel_commit: nickel.source_commit,
  nickel_release: nickel.release_id,
  schema_version: nickel.schema_version,
  adapter_version: 1,
  registry_version: registryHash,
  capabilities: { live_recalculation: false, csv: true },
  entries,
};
writeFileSync(join(out, 'release.json'), JSON.stringify(manifest, null, 2) + '\n');
console.log(manifest.release_id, entries.length);
