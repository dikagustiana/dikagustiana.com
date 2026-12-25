import { homedir } from 'node:os';
import { join, resolve } from 'node:path';
import { createServer } from 'vite';

// Local development only. All private inputs stay outside the website checkout.
const root = resolve(process.env.INDUSTRY_PROJECT_ROOT || join(homedir(), 'Industry-Project'));
const source = (...parts) => join(root, ...parts);
Object.assign(process.env, {
  INDUSTRY_INTEGRATED: '1',
  INDUSTRY_HTML_PATH: source(
    'T3-Pasang-Mockup',
    'referensi',
    'Industry-Blueprints-Grup-2027-2035-v2.html',
  ),
  INDUSTRY_ENGLISH_PATH: source('english.json'),
  INDUSTRY_ESSAYS_PATH: source('essays.md'),
  INDUSTRY_NICKEL_MANIFEST: source('nikel-release', 'manifest-lokal.json'),
  INDUSTRY_DATA_DIR: source('data'),
  INDUSTRY_REGISTRY_SHA256: '195469b5443d7c70ed56a891e9515cd8c25c558e27da9131ebaf01ff26d9d1c2',
  INDUSTRY_ENGINE_PYTHON: source(
    'venv',
    ...(process.platform === 'win32' ? ['Scripts', 'python.exe'] : ['bin', 'python']),
  ),
  INDUSTRY_HORIZON_ROOT: source('horizon-src', 'docs', 'templat-tb', 'horizon-2035'),
  INDUSTRY_NICKEL_ROOT: source('nikel-source', 'docs', 'templat-tb', 'grup-nikel'),
  VITE_SUPABASE_URL: 'http://127.0.0.1:54321',
  VITE_SUPABASE_PUBLISHABLE_KEY: 'test-anon-key',
  VITE_SUPABASE_PROJECT_ID: 'test',
});
const server = await createServer({ server: { host: '127.0.0.1', port: 5195, strictPort: true } });
await server.listen();
server.printUrls();
