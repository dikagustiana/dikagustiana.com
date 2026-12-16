// @vitest-environment node
/**
 * Industry Blueprints content build (scripts/blueprints/build.ts) on the
 * synthetic fixture in scripts/blueprints/__fixtures__/. Every output goes to
 * a temp dir; nothing is written into src/content/blueprints.
 */
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { deflateRawSync } from 'node:zlib';
import { afterEach, describe, expect, it, vi } from 'vitest';
import { buildAll, decodePage, extractBlueprint, parseXml, stripHtml } from '../../scripts/blueprints/build.ts';
import { findAll } from '../../scripts/blueprints/drawio.ts';
import type { Blueprint, BlueprintIndex } from '../../src/lib/blueprints/content.ts';

const FIXTURES = path.resolve(__dirname, '../../scripts/blueprints/__fixtures__');
const FIXTURE_FILE = 'PRD-01 Contoh sintetis.drawio';
const fixtureBytes = () => fs.readFileSync(path.join(FIXTURES, FIXTURE_FILE));

const tempDirs: string[] = [];
const tempDir = () => {
  const d = fs.mkdtempSync(path.join(os.tmpdir(), 'blueprints-'));
  tempDirs.push(d);
  return d;
};
afterEach(() => {
  vi.restoreAllMocks();
  while (tempDirs.length) fs.rmSync(tempDirs.pop()!, { recursive: true, force: true });
});

const extractFixture = (): Blueprint => {
  const { blueprint } = extractBlueprint(FIXTURE_FILE, fixtureBytes());
  expect(blueprint).not.toBeNull();
  return blueprint!;
};

describe('decoding', () => {
  it('returns plain mxGraphModel XML as it is', () => {
    const xml = '<mxGraphModel><root><mxCell id="0"/></root></mxGraphModel>';
    expect(decodePage(`  ${xml}\n`)).toBe(xml);
  });

  it('inflates deflate-raw + base64 + URI-encoded pages', () => {
    const xml = '<mxGraphModel><root><mxCell id="0"/><mxCell id="a" value="Sintetis ÷ × —" vertex="1" parent="0"/></root></mxGraphModel>';
    const packed = deflateRawSync(Buffer.from(encodeURIComponent(xml))).toString('base64');
    expect(decodePage(packed)).toBe(xml);
  });

  it('decodes the compressed stage page of the fixture', () => {
    const pages = findAll(parseXml(fixtureBytes().toString('utf8')), 'diagram');
    const e1 = pages.find((d) => d.attrs.name === 'PR-E1 Sintetis terima')!;
    expect(e1.children).toHaveLength(0);
    const xml = decodePage(e1.text);
    expect(xml.startsWith('<mxGraphModel')).toBe(true);
    expect(xml).toContain('id="e1-s1"');
  });

  it('rejects content that is neither XML nor a deflated page', () => {
    expect(() => decodePage('not a page!')).toThrow();
    expect(() => decodePage('AAAA')).toThrow();
  });

  it('tokenizes XML: entities, self-closing tags, comments, CDATA', () => {
    const doc = parseXml('<?xml version="1.0"?><a x="1 &lt; 2 &amp; &#x41;"><!-- c --><b y=\'q\'/><c><![CDATA[<raw>]]></c></a>');
    const a = doc.children[0];
    expect(a.name).toBe('a');
    expect(a.attrs.x).toBe('1 < 2 & A');
    expect(a.children.map((c) => c.name)).toEqual(['b', 'c']);
    expect(a.children[0].attrs.y).toBe('q');
    expect(a.children[1].text).toBe('<raw>');
  });

  it('strips HTML to plain text', () => {
    expect(stripHtml('<b>A</b><br>B&nbsp;&amp; C')).toBe('A\nB & C');
    expect(stripHtml('<div>Satu&nbsp;&nbsp; dua</div><div><br></div><p>tiga &lt;4&gt;</p>')).toBe('Satu dua\ntiga <4>');
  });
});

describe('extractBlueprint on the synthetic fixture', () => {
  it('reads code, names, group, stage count and source hash', () => {
    const bp = extractFixture();
    expect(bp).toMatchObject({ schema: 1, code: 'PRD-01', nameId: 'Contoh sintetis', nameEn: 'Synthetic sample', group: 'Produksi', stageCount: 2, origin: 'factory' });
    expect(bp.sourceSha256).toMatch(/^[0-9a-f]{64}$/);
  });

  it('reads the cycle map with geometry, kinds and edges', () => {
    const d = extractFixture().cycle!.diagram;
    expect([d.width, d.height]).toEqual([500, 120]);
    expect(d.vertices.map((v) => [v.id, v.kind, v.ref ?? null])).toEqual([
      ['c-e1', 'stage', 'E1'],
      ['c-e2', 'stage', 'E2'],
      ['c-r2c', 'external', null],
    ]);
    expect(d.vertices[1].geom).toEqual({ x: 200, y: 0, w: 120, h: 60 });
    expect(d.vertices[2].label).toBe('R2C\nSintetis tagih');
    expect(d.edges[0]).toEqual({ id: 'c-a1', points: [{ x: 120, y: 30 }, { x: 200, y: 30 }], arrow: true, dashed: false, source: 'c-e1', target: 'c-e2' });
    expect(d.edges[1]).toEqual({
      id: 'c-a2',
      points: [{ x: 260, y: 60 }, { x: 260, y: 120 }, { x: 450, y: 120 }, { x: 450, y: 60 }],
      arrow: true,
      dashed: true,
      label: 'Sintetis alokasi',
      source: 'c-e2',
      target: 'c-r2c',
    });
  });

  it('reads stage E1 (compressed page): lanes, goal, steps with their rows, decision edges', () => {
    const e1 = extractFixture().stages[0];
    expect({ id: e1.id, ref: e1.ref, name: e1.name, goal: e1.goal }).toEqual({ id: 'E1', ref: 'PR-E1', name: 'Sintetis terima', goal: 'Sintetis menerima barang dengan benar.' });
    expect(e1.lanes).toEqual([
      { label: 'Sintetis gudang', y: 40, h: 120 },
      { label: 'Sintetis admin', y: 160, h: 120 },
    ]);
    expect(e1.steps).toEqual([
      { ref: 'E1.1', n: '1', role: 'Sintetis gudang', action: 'Sintetis menimbang barang', document: 'Sintetis bukti timbang', dataBorn: 'kg sintetis', fsli: null, ueFormula: 'kg ÷ ekor sintetis', vertexId: 'e1-s1' },
      { ref: 'E1.2', n: '2', role: 'Sintetis admin', action: 'Sintetis mencatat terima', document: null, dataBorn: 'jumlah sintetis', fsli: 'Persediaan sintetis', ueFormula: null, vertexId: 'e1-s2' },
    ]);
    const d = e1.diagram!;
    expect([d.width, d.height]).toEqual([640, 440]);
    // Child of a swimlane: its geometry is made absolute, then shifted by the goal cell at y = -40.
    expect(d.vertices.find((v) => v.id === 'e1-s1')).toEqual({ id: 'e1-s1', kind: 'step', label: 'PR-E1.1\nSintetis menimbang barang', geom: { x: 60, y: 70, w: 140, h: 60 }, ref: 'E1.1' });
    expect(d.vertices.find((v) => v.id === 'e1-d1')?.kind).toBe('decision');
    expect(d.vertices.find((v) => v.id === 'e1-lane-a')?.kind).toBe('lane');
    expect(d.vertices.some((v) => v.id === 'e1-a4-l')).toBe(false);
    const edge = (id: string) => d.edges.find((e) => e.id === id)!;
    expect(edge('e1-a1').points).toEqual([{ x: 180, y: 130 }, { x: 280, y: 190 }]);
    expect(edge('e1-a2').points).toEqual([{ x: 400, y: 220 }, { x: 460, y: 220 }]);
    expect(edge('e1-a3')).toMatchObject({ label: 'Tidak', points: [{ x: 510, y: 180 }, { x: 510, y: 100 }, { x: 200, y: 100 }], source: 'e1-d1', target: 'e1-s1' });
    expect(edge('e1-a4')).toEqual({ id: 'e1-a4', points: [{ x: 560, y: 220 }, { x: 640, y: 220 }], arrow: true, dashed: false, label: 'Ya', source: 'e1-d1' });
  });

  it('reads stage E2 (plain page): a band lane labelled by a text cell, rows with a colon label', () => {
    const e2 = extractFixture().stages[1];
    expect({ id: e2.id, name: e2.name, goal: e2.goal }).toEqual({ id: 'E2', name: 'Sintetis olah', goal: null });
    expect(e2.lanes).toEqual([{ label: 'Sintetis operator', y: 0, h: 100 }]);
    expect(e2.steps).toEqual([
      { ref: 'E2.1', n: '1', role: 'Sintetis operator', action: 'Sintetis mengolah\nbahan', document: null, dataBorn: 'liter sintetis', fsli: null, ueFormula: 'liter × harga sintetis', vertexId: 'e2-s1' },
    ]);
    expect(e2.diagram!.vertices.find((v) => v.id === 'e2-band')?.kind).toBe('lane');
  });

  it('reads the hidden pair', () => {
    expect(extractFixture().hiddenPairs).toEqual([
      { id: 'PRD-01-01', stage: 'E2', type: 'sintetis lawan aktual', a: 'Sintetis standar', b: 'Sintetis aktual', lossRule: 'Rugi bila B lebih besar dari A.' },
    ]);
  });

  it('reads the driver tree: root, children, formula, unit, steps, FSLI, note', () => {
    const t = extractFixture().driverTree!;
    const node = (id: string) => t.nodes.find((n) => n.vertexId === id)!;
    expect(t.nodes.filter((n) => n.root).map((n) => n.vertexId)).toEqual(['u-root']);
    expect(node('u-root')).toEqual({ vertexId: 'u-root', title: 'Contoh sintetis (Synthetic sample)', formula: 'harga − biaya sintetis', unit: 'Rp/kg', steps: [], fsli: 'laba kotor sintetis', root: true });
    expect(node('u-n1')).toMatchObject({ title: 'Harga sintetis', formula: 'Σ harga × porsi', unit: 'Rp/kg', steps: ['E2.1', 'R2C'], fsli: null });
    expect(node('u-n2').steps).toEqual(['E1.1']);
    expect(node('u-n3')).toMatchObject({ title: 'Volume sintetis', formula: null, unit: 'kg', steps: ['E1.2'], fsli: 'persediaan sintetis' });
    expect(t.note).toBe('Catatan pohon sintetis');
    expect(t.diagram.vertices.filter((v) => v.kind === 'node')).toHaveLength(4);
    // Orthogonal edge between vertically overlapping boxes: one straight horizontal segment.
    expect(t.diagram.edges.find((e) => e.id === 'u-a2')!.points).toEqual([{ x: 280, y: 135 }, { x: 200, y: 135 }]);
  });

  it('reads the FSLI rows and the reconciliation check', () => {
    expect(extractFixture().fsli).toEqual({
      rows: [
        { fsli: 'Persediaan sintetis', statement: 'BS', steps: ['E1.2', 'E2.1'], driver: 'kg × harga sintetis', ueVariable: 'volume sintetis' },
        { fsli: 'Pendapatan sintetis', statement: 'P&L', steps: ['R2C'], driver: 'Σ harga × kg', ueVariable: '—' },
      ],
      checks: [{ check: 'Persediaan sintetis', fromDrivers: 'kg × harga', reported: 'saldo LK', when: 'akhir bulan' }],
    });
  });

  it('writes null for the missing K page and says so in the report', () => {
    const { blueprint, report } = extractBlueprint(FIXTURE_FILE, fixtureBytes());
    expect(blueprint!.contribution).toBeNull();
    expect(report.missingPages).toEqual(['K Kontribusi (contribution)']);
    expect(report.unparsed).toEqual([{ page: 'PR-E2 Sintetis olah', id: 'e2-loose', text: 'stage page: not a step, lane, row cell, goal or title: Catatan sintetis lepas' }]);
  });
});

describe('K page heuristics (inline synthetic page)', () => {
  const cell = (id: string, value: string, x: number, y: number, w: number, h: number) =>
    `<mxCell id="${id}" value="${value}" style="whiteSpace=wrap;html=1;" vertex="1" parent="1"><mxGeometry x="${x}" y="${y}" width="${w}" height="${h}" as="geometry"/></mxCell>`;
  const kPage = [
    cell('k-h1', 'Pelanggan', 0, 0, 80, 30),
    cell('k-h2', 'Pendapatan', 80, 0, 80, 30),
    cell('k-h3', 'Kontribusi', 160, 0, 80, 30),
    cell('k-1a', 'Sintetis A', 0, 30, 80, 30),
    cell('k-1b', '100.0', 80, 30, 80, 30),
    cell('k-1c', '40.0', 160, 30, 80, 30),
    cell('k-2a', 'Sintetis B', 0, 60, 80, 30),
    cell('k-2b', '80.0', 80, 60, 80, 30),
    cell('k-2c', '−5.0', 160, 60, 80, 30),
    cell('k-r1a', 'Σ kontribusi', 0, 200, 160, 30),
    cell('k-r1b', '35.0', 160, 200, 80, 30),
    cell('k-r2a', 'Biaya idle', 0, 230, 160, 30),
    cell('k-r2b', '−5.0', 160, 230, 80, 30),
    cell('k-r3a', 'Laba operasi', 0, 260, 160, 30),
    cell('k-r3b', '30.0', 160, 260, 80, 30),
    cell('k-act', '&lt;b&gt;Yang bisa dikerjakan&lt;/b&gt;&lt;br&gt;• Sintetis naikkan harga&lt;br&gt;• Sintetis potong rute', 300, 200, 250, 90),
    cell('k-wf', '&lt;b&gt;Waterfall pelanggan terburuk&lt;/b&gt;&lt;br&gt;Pendapatan 80.0&lt;br&gt;Kontribusi −5.0', 300, 320, 250, 90),
  ].join('');
  const file = `<mxfile><diagram id="k" name="K Kontribusi per pelanggan"><mxGraphModel><root><mxCell id="0"/><mxCell id="1" parent="0"/>${kPage}</root></mxGraphModel></diagram></mxfile>`;

  it('reads units, actions, reconciliation and waterfall; reports the other pages missing', () => {
    const { blueprint, report } = extractBlueprint('OPS-40 Uji sintetis.drawio', Buffer.from(file));
    expect(blueprint).toMatchObject({ code: 'OPS-40', group: 'Logistik', nameId: 'Uji sintetis', nameEn: '', stageCount: 0, stages: [], cycle: null, hiddenPairs: null, driverTree: null, fsli: null });
    expect(blueprint!.contribution).toEqual({
      unitLabel: 'pelanggan',
      units: { header: ['Pelanggan', 'Pendapatan', 'Kontribusi'], rows: [['Sintetis A', '100.0', '40.0'], ['Sintetis B', '80.0', '−5.0']] },
      actions: ['Sintetis naikkan harga', 'Sintetis potong rute'],
      reconciliation: [
        { label: 'Σ kontribusi', value: '35.0' },
        { label: 'Biaya idle', value: '−5.0' },
        { label: 'Laba operasi', value: '30.0' },
      ],
      waterfall: { title: 'Waterfall pelanggan terburuk', lines: [{ label: 'Pendapatan', value: '80.0' }, { label: 'Kontribusi', value: '−5.0' }] },
    });
    expect(report.missingPages).toHaveLength(5);
    expect(report.unparsed).toEqual([]);
    expect(report.notes.some((n) => n.includes('nameId from the file name'))).toBe(true);
  });
});

describe('buildAll', () => {
  it('skips BMG and kasus files unread, writes the blueprint, index and report', () => {
    const out = tempDir();
    const read = vi.spyOn(fs, 'readFileSync');
    const res = buildAll(FIXTURES, out);
    const readPaths = read.mock.calls.map((c) => String(c[0]));
    expect(readPaths.map((p) => path.basename(p))).toContain(FIXTURE_FILE);
    expect(readPaths.some((p) => /bmg|kasus/i.test(path.basename(p)))).toBe(false);
    expect(fs.readdirSync(out).sort()).toEqual(['PRD-01.json', '_build-report.md', 'index.json']);
    expect(res.written).toEqual(['PRD-01.json', '_build-report.md', 'index.json']);
    expect(res.reports.filter((r) => r.status === 'skipped').map((r) => [r.file, r.reason])).toEqual([
      ['BMG-skip.drawio', 'client-derived (name contains BMG or kasus); not read'],
      ['PRD-02 kasus.drawio', 'client-derived (name contains BMG or kasus); not read'],
    ]);
    const md = fs.readFileSync(path.join(out, '_build-report.md'), 'utf8');
    expect(md).toContain('- `BMG-skip.drawio`: client-derived');
    expect(md).toContain('- `PRD-02 kasus.drawio`: client-derived');
    expect(md).toContain('- Missing pages: K Kontribusi (contribution)');
    expect(md).toContain('Catatan sintetis lepas');
    expect(md).toContain('| PRD-01 | Contoh sintetis | 2 | 3 | 1 | 4 | 2 | 1 | 0 | 1 | 1 |');

    const bp = JSON.parse(fs.readFileSync(path.join(out, 'PRD-01.json'), 'utf8')) as Blueprint;
    expect(bp.contribution).toBeNull();
    const index = JSON.parse(fs.readFileSync(path.join(out, 'index.json'), 'utf8')) as BlueprintIndex;
    expect(index).toEqual({
      schema: 1,
      origin: 'factory',
      entries: [
        { code: 'PRD-01', nameId: 'Contoh sintetis', nameEn: 'Synthetic sample', group: 'Produksi', stageCount: 2, root: 'Contoh sintetis (Synthetic sample)', drivers: ['Harga sintetis', 'Biaya sintetis', 'Volume sintetis'] },
      ],
    });
  });

  it('is deterministic: two builds are byte-identical', () => {
    const a = tempDir();
    const b = tempDir();
    buildAll(FIXTURES, a);
    buildAll(FIXTURES, b);
    const files = fs.readdirSync(a).sort();
    expect(fs.readdirSync(b).sort()).toEqual(files);
    for (const f of files) expect(fs.readFileSync(path.join(b, f)).equals(fs.readFileSync(path.join(a, f)))).toBe(true);
    for (const f of files.filter((x) => x.endsWith('.json'))) expect(fs.readFileSync(path.join(a, f), 'utf8').endsWith('}\n')).toBe(true);
  });
});
