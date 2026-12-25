// @vitest-environment node
import { describe, expect, it } from 'vitest';
import { assets, digest, industryPreview, privatePath } from '../../scripts/industry/preview';
import { parseEssays } from '../../scripts/industry/english';
import { validInput } from '../../scripts/industry/engine';
import { standalone } from '../../scripts/industry/data';

describe('Industry local modes', () => {
  it('requires explicit activation and ignores private inputs when off', () => {
    const plugin = industryPreview({ INDUSTRY_PREVIEW: 'true', INDUSTRY_HTML_PATH: 'missing' });
    expect(plugin.configureServer).toBeUndefined();
    expect(plugin.generateBundle).toBeUndefined();
  });
  it('rejects public, mixed and invalid configurations', () => {
    for (const flag of ['CI', 'VERCEL', 'INDUSTRY_DATA_LOCAL']) {
      expect(() => industryPreview({ INDUSTRY_PREVIEW: '1', [flag]: '1' })).toThrow(/single Industry/);
    }
    expect(() => privatePath('relative')).toThrow();
    expect(() => privatePath(process.cwd())).toThrow();
  });
  it('requires explicit verified inputs for the integrated local mode', () => {
    const env = {
      INDUSTRY_INTEGRATED: '1',
      INDUSTRY_ENGLISH_PATH: 'english',
      INDUSTRY_NICKEL_MANIFEST: 'manifest',
    };
    for (const flag of ['CI', 'VERCEL', 'INDUSTRY_PREVIEW', 'INDUSTRY_DATA_LOCAL']) {
      expect(() => industryPreview({ ...env, [flag]: '1' })).toThrow(/Industry/);
    }
    expect(() => industryPreview({ ...env, INDUSTRY_NICKEL_MANIFEST: '' })).toThrow(/manifest/);
  });
  it('uses one content-addressed classic script at the original position', () => {
    const js = '\nconst demo = true;\n';
    const files = assets({ html: '<body>', js, after: '</body>' });
    const key = 'industry/app-' + digest(js).slice(0, 12) + '.js';
    expect(files.size).toBe(2);
    expect(files.get(key)).toBe(js);
    expect(files.get('industry/index.html')).toBe('<body><script src="/' + key + '"></script></body>');
  });
  it('extracts only the outline title and subtitle, preserving editorial codes', () => {
    const outline = Array.from(
      { length: 49 },
      (_, i) => '## P' + (2 * i + 1) + '. Example\r\n\r\n_A subtitle._\r\n\r\nPrivate note',
    ).join('\r\n');
    expect(parseEssays(outline)[2]).toEqual({ code: 'P5', title: 'Example', subtitle: 'A subtitle.' });
    expect(() => parseEssays(outline.replace('P5.', 'P1.'))).toThrow();
  });
  it('only reads source years and distinguishes missing observations from zero', () => {
    const years = Array.from({ length: 9 }, (_, i) => 2027 + i);
    const row = Object.fromEntries(years.map((y, i) => [y, i ? 0 : null]));
    const metrics = Object.fromEntries(
      ['pendapatan', 'ebitda', 'laba_bersih', 'kas', 'pinjaman', 'ekuitas'].map((k) => [k, row]),
    );
    const d = {
      kode: 'OPS-38',
      satuan: 'Rp nominal',
      status: 'USULAN, data REKAAN',
      tahun: years,
      skenario: { Base: metrics, Bear: metrics, Bull: metrics },
      laba_rugi: metrics,
      neraca: metrics,
      arus_kas: metrics,
    };
    expect(standalone(d, d.kode).summary.Base.kas.slice(0, 2)).toEqual([null, 0]);
    expect(() => standalone(d, 'OPS-37')).toThrow();
    expect(() => standalone({ ...d, satuan: 'USD' }, d.kode)).toThrow();
    expect(() => standalone({ ...d, tahun: years.slice(1) }, d.kode)).toThrow();
  });
});

describe('Local DI-Lab calculation requests', () => {
  const drivers = { 'OPS-38': ['voyages'], nickel: ['price'] };
  const base = { code: 'OPS-38', scenario: 'Base', choice: 0, change: 5 };
  it('accepts configured models and bounded changes', () => {
    expect(validInput(base, drivers)).toBe(true);
    expect(validInput({ ...base, code: 'F SK-80', change: -20 }, drivers)).toBe(true);
  });
  it('rejects unknown models, invalid inputs and out-of-range changes', () => {
    for (const override of [
      { code: 'OPS-99' },
      { code: '../OPS-38' },
      { code: 'nickel' },
      { scenario: 'other' },
      { choice: -1 },
      { choice: 1 },
      { change: 21 },
      { change: '1' },
      { change: NaN },
    ]) {
      expect(validInput({ ...base, ...override }, drivers)).toBe(false);
    }
  });
});

describe('Industry publication', () => {
  it('loads only the reviewed release on Vercel and supports rollback', () => {
    const live = industryPreview({ VERCEL: '1' });
    expect(live.generateBundle).toBeDefined();
    expect(industryPreview({ VERCEL: '1', INDUSTRY_PUBLISHED: '0' }).generateBundle).toBeUndefined();
    expect(() => industryPreview({ VERCEL: '1', INDUSTRY_DATA_LOCAL: '1' })).toThrow();
  });
});
