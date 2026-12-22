/**
 * scripts/assert-no-synthetic.mjs over a dist/ written by the test: a world
 * build (VITE_WORLD_KAWASAN=true) carries the viewer's SYNTHETIC labels
 * through the company board and passes, but still fails on a fixture's own
 * values or a preview page chunk, as a live build does; a build with no flag
 * still fails on the bare marker.
 *
 * Each case runs the script in a fresh directory that holds only dist/ and
 * the real fixtures (symlinked), with every VITE_* variable cleared, so no
 * .env file or shell setting decides the outcome.
 */
import { afterEach, describe, expect, it } from 'vitest';
import { spawnSync } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';

const ROOT = path.resolve(__dirname, '../..');
const SCRIPT = path.join(ROOT, 'scripts/assert-no-synthetic.mjs');
const FIXTURES = path.join(ROOT, 'src/data/finance-in-action/fixtures');
const XCOA = JSON.parse(fs.readFileSync(path.join(FIXTURES, 'XCOA.SYNTHETIC.json'), 'utf8')) as { meta: { version: string } };

const dirs: string[] = [];
afterEach(() => {
  for (const d of dirs.splice(0)) fs.rmSync(d, { recursive: true, force: true });
});

function run(assets: Record<string, string>, env: Record<string, string>) {
  const cwd = fs.mkdtempSync(path.join(os.tmpdir(), 'no-synthetic-'));
  dirs.push(cwd);
  fs.mkdirSync(path.join(cwd, 'dist/assets'), { recursive: true });
  for (const [name, text] of Object.entries(assets)) fs.writeFileSync(path.join(cwd, 'dist/assets', name), text);
  fs.mkdirSync(path.join(cwd, 'src/data/finance-in-action'), { recursive: true });
  fs.symlinkSync(FIXTURES, path.join(cwd, 'src/data/finance-in-action/fixtures'));
  const clean = Object.fromEntries(Object.entries(process.env).filter(([k]) => !k.startsWith('VITE_') && k !== 'VERCEL_ENV'));
  const r = spawnSync(process.execPath, [SCRIPT], { cwd, env: { ...clean, ...env }, encoding: 'utf8' });
  return { code: r.status, out: `${r.stdout}${r.stderr}` };
}

/** What the world's board chunk holds: the viewer's labels, no fixture. */
const BOARD = 'const syntheticBadge="SYNTHETIC";const note="SYNTHETIC package: a mock, never ships."';

describe('assert-no-synthetic', () => {
  it('a world build with only the viewer’s SYNTHETIC labels passes, without VITE_FIA_LIVE', () => {
    const r = run({ 'Board-abc.js': BOARD }, { VITE_WORLD_KAWASAN: 'true' });
    expect(r.out).toContain('world (VITE_WORLD_KAWASAN=true) build; none of');
    expect(r.code).toBe(0);
  });

  it('a world build that carries a fixture’s own value fails', () => {
    const r = run({ 'Board-abc.js': `${BOARD};const v="${XCOA.meta.version}"` }, { VITE_WORLD_KAWASAN: 'true' });
    expect(r.out).toContain('carries XCOA.SYNTHETIC.json: version');
    expect(r.code).toBe(1);
  });

  it('a world build that emits a preview page chunk fails', () => {
    const r = run({ 'Board-abc.js': BOARD, 'FiaIndexPage-abc.js': 'export default 1' }, { VITE_WORLD_KAWASAN: 'true' });
    expect(r.out).toContain('is a preview page chunk');
    expect(r.code).toBe(1);
  });

  it('with no flag the bare marker still fails the build', () => {
    const r = run({ 'Board-abc.js': BOARD }, {});
    expect(r.out).toContain('"SYNTHETIC" found in a build without the preview flag');
    expect(r.code).toBe(1);
  });
});
