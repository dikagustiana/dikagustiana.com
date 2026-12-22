/**
 * PRD-06 Unggas dan telur: the business plan, ported exactly from the approved mockup's
 * buildWorkbook() (docs/prd/industry-blueprints/mockup/Detail.dc.html). Illustrative figures, no
 * company's data. Rp juta unless a row says otherwise.
 *
 * Every row, default, formula, step link and note below is the mockup's; the only change is form:
 * the mockup's closures over COLS / RN / CUR are the builder's helpers (src/lib/blueprints/plan).
 * tests/unit/blueprintPlanPRD06.test.ts pins the formulas and the figures the mockup shows.
 */
import { HDR } from '@/lib/blueprints/plan/build';
import type { CellSpec, Col, Helpers, PlanDefinition, RowDef, StepLink } from '@/lib/blueprints/plan/types';

/** Budget quarters C–F, in the order of the columns. */
const DQ: Record<string, number[]> = {
  pop: [100000, 100000, 100000, 100000],
  hdp: [87, 88, 89, 88],
  w: [61, 61, 61.5, 62],
  price: [25800, 26200, 26900, 27100],
  fcr: [2.16, 2.15, 2.14, 2.15],
  feed: [8200, 8200, 8250, 8300],
  doc: [1900, 1900, 1900, 1900],
  ovk: [350, 350, 350, 350],
  upah: [95, 95, 95, 95],
  afkir: [6000, 6000, 6000, 6000],
  hafk: [55000, 55000, 55000, 55000],
  ovh: [960, 960, 960, 960],
  capx: [0, 0, 0, 0],
  mcap: [100, 100, 100, 100],
};
/** Plan years H–K. */
const DY: Record<string, number[]> = {
  pop: [100000, 120000, 120000, 120000],
  hdp: [88.5, 88.5, 89, 89],
  w: [61.5, 61.5, 61.6, 61.6],
  price: [27000, 27500, 28000, 28500],
  fcr: [2.13, 2.12, 2.1, 2.1],
  feed: [8400, 8550, 8700, 8850],
  doc: [1950, 2000, 2050, 2100],
  ovk: [360, 370, 380, 390],
  upah: [98, 101, 104, 107],
  afkir: [24000, 29000, 29000, 29000],
  hafk: [56000, 57000, 58000, 59000],
  ovh: [3950, 4300, 4430, 4560],
  capx: [6000, 0, 0, 0],
  mcap: [400, 480, 480, 480],
};

/** An operating driver: a default per column, the full year summed or averaged from the quarters. */
const drv =
  (k: string, fyMode: 'sum' | 'avg', basis: string, link: StepLink) =>
  (c: Col, h: Helpers): CellSpec =>
    c.fy ? (fyMode === 'sum' ? h.sumQ(k) : h.avgQ(k)) : { as: c.q ? DQ[k][c.i] : DY[k][c.i - 5], basis, link };

/** A one-off assumption, in column C only. */
const one =
  (v: number, basis: string) =>
  (c: Col): CellSpec | null =>
    c.i === 0 ? { as: v, basis } : null;

/** A scenario adjustment in column C: Bear when the scenario cell is 1, Bull when 3, nothing for Base. */
const scf =
  (bear: string, bull: string) =>
  (c: Col, h: Helpers): CellSpec | null =>
    c.i === 0 ? { f: `IF(C${h.rn('scn')}=1,${bear},IF(C${h.rn('scn')}=3,${bull},0))` } : null;

const as: RowDef[] = [
  ...HDR('Unggas dan telur: asumsi'),
  { k: 's1', label: '1  Skenario', cls: 'sec' },
  { k: 'scn', label: 'Skenario aktif: 1 Bear, 2 Base, 3 Bull', fmt: 'int', cell: one(2, 'Ketik 1, 2 atau 3. Semua sheet ikut berubah.') },
  { k: 'adjP', label: 'Penyesuaian harga telur', unit: '%', fmt: 'pct', cell: scf('0-0.05', '0.05') },
  { k: 'adjH', label: 'Penyesuaian HDP', unit: 'poin', fmt: 'd1', cell: scf('0-2', '1') },
  { k: 'adjF', label: 'Penyesuaian FCR', unit: 'x', fmt: 'd2', cell: scf('0.05', '0-0.03') },
  { k: 'adjFe', label: 'Penyesuaian harga pakan', unit: '%', fmt: 'pct', cell: scf('0.05', '0-0.03') },
  { k: 'b1', cls: 'blank' },
  { k: 's2', label: '2  Operasi', cls: 'sec' },
  { k: 'pop', label: 'Populasi hidup rata-rata', unit: 'ekor', fmt: 'int', cell: drv('pop', 'avg', 'Populasi awal dikurangi deplesi kumulatif.', ['E2', '2']) },
  { k: 'hdp', label: 'HDP', unit: '%', fmt: 'd1', cell: drv('hdp', 'avg', 'Butir ÷ populasi hidup.', ['E3', '1']) },
  { k: 'w', label: 'Berat telur rata-rata', unit: 'g', fmt: 'd1', cell: drv('w', 'avg', 'Kg telur ÷ butir.', ['E3', '1']) },
  { k: 'price', label: 'Harga telur rata-rata per kg', unit: 'Rp', fmt: 'int', cell: drv('price', 'avg', 'Σ harga grade × porsi grade.', ['E4', '1']) },
  { k: 'fcr', label: 'FCR', unit: 'x', fmt: 'd2', cell: drv('fcr', 'avg', 'Kg pakan ÷ kg telur.', ['E2', '1']) },
  { k: 'feed', label: 'Harga pakan per kg', unit: 'Rp', fmt: 'int', cell: drv('feed', 'avg', 'Kg pakan dari lembar harian; harga dari pembelian.', ['E2', '1']) },
  { k: 'doc', label: 'DOC/pullet per kg telur', unit: 'Rp', fmt: 'int', cell: drv('doc', 'avg', 'Biaya pullet per ekor ÷ kg telur seumur flok.', ['E1', '2']) },
  { k: 'ovk', label: 'OVK per kg telur', unit: 'Rp', fmt: 'int', cell: drv('ovk', 'avg', 'OVK terpakai ÷ kg telur.', ['E2', '3']) },
  { k: 'upah', label: 'Upah dan overhead kandang per ekor-hari', unit: 'Rp', fmt: 'int', cell: drv('upah', 'avg', 'Upah dan listrik ÷ ekor-hari.', ['E6', '2']) },
  { k: 'afkir', label: 'Ayam afkir', unit: 'ekor', fmt: 'int', cell: drv('afkir', 'sum', 'Ekor afkir per periode.', ['E5', '1']) },
  { k: 'hafk', label: 'Harga afkir per ekor', unit: 'Rp', fmt: 'int', cell: drv('hafk', 'avg', 'Nilai afkir per ekor.', ['E5', '5']) },
  { k: 'ovh', label: 'Overhead tunai tak dialokasikan', unit: 'Rp jt', fmt: 'd1', cell: drv('ovh', 'sum', 'Dokter hewan, biosekuriti, kantor.', ['E6', '3']) },
  { k: 'b2', cls: 'blank' },
  { k: 's3', label: '3  Investasi', cls: 'sec' },
  { k: 'capx', label: 'Capex ekspansi (closed house 20,000 ekor)', unit: 'Rp jt', fmt: 'd1', cell: drv('capx', 'sum', 'Kandang baru dibangun 2028, terisi mulai 2029.', ['E6', '1']) },
  { k: 'mcap', label: 'Capex pemeliharaan', unit: 'Rp jt', fmt: 'd1', cell: drv('mcap', 'sum', 'Peralatan kandang dan instalasi.', ['E6', '3']) },
  { k: 'b3', cls: 'blank' },
  { k: 's4', label: '4  Keuangan', cls: 'sec' },
  { k: 'loan', label: 'Porsi pinjaman bank untuk ekspansi', unit: '%', fmt: 'int', cell: one(60, 'Sisanya dari ekuitas pemilik.') },
  { k: 'rate', label: 'Bunga pinjaman per tahun', unit: '%', fmt: 'd1', cell: one(10, 'Bunga dihitung dari saldo awal periode.') },
  { k: 'tenor', label: 'Tenor pinjaman', unit: 'tahun', fmt: 'int', cell: one(5, 'Cicilan pokok rata, mulai tahun setelah pencairan.') },
  { k: 'tax', label: 'Tarif pajak', unit: '%', fmt: 'int', cell: one(22, 'Tarif PPh badan.') },
  { k: 'nwc', label: 'Modal kerja, % pendapatan setahun', unit: '%', fmt: 'd1', cell: one(8, 'Piutang dan persediaan dikurangi utang dagang.') },
  { k: 'depOld', label: 'Penyusutan aset yang sudah ada per tahun', unit: 'Rp jt', fmt: 'd1', cell: one(1200, 'Dari daftar aset tetap.') },
  { k: 'lifeN', label: 'Umur kandang baru', unit: 'tahun', fmt: 'int', cell: one(15, 'Garis lurus.') },
  { k: 'lifeM', label: 'Umur capex pemeliharaan', unit: 'tahun', fmt: 'int', cell: one(5, 'Garis lurus.') },
  { k: 'wacc', label: 'WACC', unit: '%', fmt: 'd1', cell: one(12, 'Biaya modal rata-rata tertimbang.') },
  { k: 'g', label: 'Pertumbuhan terminal', unit: '%', fmt: 'd1', cell: one(3, 'Pertumbuhan arus kas setelah 2031.') },
];

const md: RowDef[] = [
  ...HDR('Unggas dan telur: model details'),
  { k: 's1', label: '1  Volume', cls: 'sec' },
  { k: 'pop', label: 'Populasi hidup rata-rata', unit: 'ekor', fmt: 'int', cell: (c, h) => (c.fy ? h.avgQ('pop') : { f: h.X('as', 'pop', c) }) },
  { k: 'hdp', label: 'HDP setelah skenario', unit: '%', fmt: 'd1', cell: (c, h) => (c.fy ? h.avgQ('hdp') : { f: `${h.X('as', 'hdp', c)}+${h.XA('as', 'adjH')}` }) },
  { k: 'w', label: 'Berat telur rata-rata', unit: 'g', fmt: 'd1', cell: (c, h) => (c.fy ? h.avgQ('w') : { f: h.X('as', 'w', c) }) },
  {
    k: 'ton', label: 'Produksi telur', unit: 'ton', fmt: 'd1', cls: 'bold',
    cell: (c, h) => (c.fy ? h.sumQ('ton') : { f: `${h.at('pop', c)}*${h.at('hdp', c)}/100*${h.at('w', c)}*${h.days(c)}/1000000` }),
  },
  { k: 'b1', cls: 'blank' },
  { k: 's2', label: '2  Pendapatan', cls: 'sec' },
  {
    k: 'price', label: 'Harga telur per kg setelah skenario', unit: 'Rp', fmt: 'int',
    cell: (c, h) => (c.fy ? { f: `${h.at('revE', c)}*1000/${h.at('ton', c)}` } : { f: `${h.X('as', 'price', c)}*(1+${h.XA('as', 'adjP')})` }),
  },
  { k: 'revE', label: 'Pendapatan telur', unit: 'Rp jt', fmt: 'd1', cell: (c, h) => (c.fy ? h.sumQ('revE') : { f: `${h.at('ton', c)}*${h.at('price', c)}/1000` }) },
  { k: 'revA', label: 'Pendapatan ayam afkir', unit: 'Rp jt', fmt: 'd1', cell: (c, h) => (c.fy ? h.sumQ('revA') : { f: `${h.X('as', 'afkir', c)}*${h.X('as', 'hafk', c)}/1000000` }) },
  { k: 'rev', label: 'Total pendapatan', unit: 'Rp jt', fmt: 'd1', cls: 'bold total', cell: (c, h) => ({ f: `${h.at('revE', c)}+${h.at('revA', c)}` }) },
  { k: 'b2', cls: 'blank' },
  { k: 's3', label: '3  Biaya produksi', cls: 'sec' },
  { k: 'fcr', label: 'FCR setelah skenario', unit: 'x', fmt: 'd2', cell: (c, h) => (c.fy ? h.avgQ('fcr') : { f: `${h.X('as', 'fcr', c)}+${h.XA('as', 'adjF')}` }) },
  {
    k: 'feedP', label: 'Harga pakan per kg setelah skenario', unit: 'Rp', fmt: 'int',
    cell: (c, h) => (c.fy ? h.avgQ('feedP') : { f: `${h.X('as', 'feed', c)}*(1+${h.XA('as', 'adjFe')})` }),
  },
  { k: 'feedC', label: 'Pakan', unit: 'Rp jt', fmt: 'd1', cell: (c, h) => (c.fy ? h.sumQ('feedC') : { f: `-${h.at('ton', c)}*${h.at('fcr', c)}*${h.at('feedP', c)}/1000` }) },
  { k: 'docC', label: 'DOC/pullet', unit: 'Rp jt', fmt: 'd1', cell: (c, h) => (c.fy ? h.sumQ('docC') : { f: `-${h.at('ton', c)}*${h.X('as', 'doc', c)}/1000` }) },
  { k: 'ovkC', label: 'OVK', unit: 'Rp jt', fmt: 'd1', cell: (c, h) => (c.fy ? h.sumQ('ovkC') : { f: `-${h.at('ton', c)}*${h.X('as', 'ovk', c)}/1000` }) },
  {
    k: 'upahC', label: 'Upah dan overhead kandang', unit: 'Rp jt', fmt: 'd1',
    cell: (c, h) => (c.fy ? h.sumQ('upahC') : { f: `-${h.at('pop', c)}*${h.days(c)}*${h.X('as', 'upah', c)}/1000000` }),
  },
  { k: 'gp', label: 'Laba kotor', unit: 'Rp jt', fmt: 'd1', cls: 'bold total', cell: (c, h) => ({ f: `SUM(${h.at('rev', c)},${h.at('feedC', c)}:${h.at('upahC', c)})` }) },
  { k: 'gm', label: '% margin', cls: 'ratio', fmt: 'pct', cell: (c, h) => ({ f: `${h.at('gp', c)}/${h.at('rev', c)}` }) },
  { k: 'b3', cls: 'blank' },
  { k: 's4', label: '4  Overhead, penyusutan, bunga dan pajak', cls: 'sec' },
  { k: 'ovhC', label: 'Overhead tunai', unit: 'Rp jt', fmt: 'd1', cell: (c, h) => (c.fy ? h.sumQ('ovhC') : { f: `-${h.X('as', 'ovh', c)}` }) },
  { k: 'ebitda', label: 'EBITDA', unit: 'Rp jt', fmt: 'd1', cls: 'bold', cell: (c, h) => ({ f: `${h.at('gp', c)}+${h.at('ovhC', c)}` }) },
  { k: 'emg', label: '% margin', cls: 'ratio', fmt: 'pct', cell: (c, h) => ({ f: `${h.at('ebitda', c)}/${h.at('rev', c)}` }) },
  { k: 'depC', label: 'Penyusutan', unit: 'Rp jt', fmt: 'd1', cell: (c, h) => ({ f: `-${h.X('inv', 'dep', c)}` }) },
  { k: 'ebit', label: 'Laba operasi (EBIT)', unit: 'Rp jt', fmt: 'd1', cls: 'bold', cell: (c, h) => ({ f: `${h.at('ebitda', c)}+${h.at('depC', c)}` }) },
  { k: 'intC', label: 'Bunga', unit: 'Rp jt', fmt: 'd1', cell: (c, h) => ({ f: `-${h.X('inv', 'int', c)}` }) },
  {
    // 2027 is taxed on its full year (the owner's decision, 22 December 2026): each budget quarter books
    // the tax on the year's profit to date less what the earlier quarters booked, so a loss in Q1 or Q2
    // shelters the later quarters' profit and 2027E's tax is MAX(0, the year's profit) × rate. The plan
    // years are whole years and are taxed on their own profit.
    k: 'taxC', label: 'Pajak', unit: 'Rp jt', fmt: 'd1',
    cell: (c, h) => {
      if (c.fy) return h.sumQ('taxC');
      const rate = `*${h.XA('as', 'tax')}/100`;
      if (!c.q || !c.prev?.q) return { f: `-MAX(0,${h.at('ebit', c)}+${h.at('intC', c)})${rate}` };
      const q1 = h.cols.find((x) => x.q)!.L;
      const toDate = (k: string) => `SUM(${q1}${h.rn(k)}:${c.L}${h.rn(k)})`;
      return { f: `-MAX(0,${toDate('ebit')}+${toDate('intC')})${rate}-SUM(${q1}${h.rn('taxC')}:${c.prev.L}${h.rn('taxC')})` };
    },
  },
  { k: 'np', label: 'Laba bersih', unit: 'Rp jt', fmt: 'd1', cls: 'bold total', cell: (c, h) => ({ f: `${h.at('ebit', c)}+${h.at('intC', c)}+${h.at('taxC', c)}` }) },
  { k: 'b4', cls: 'blank' },
  { k: 's5', label: '5  Arus kas bebas', cls: 'sec' },
  { k: 'nopat', label: 'EBIT × (1 − pajak)', unit: 'Rp jt', fmt: 'd1', cell: (c, h) => ({ f: `${h.at('ebit', c)}*(1-${h.XA('as', 'tax')}/100)` }) },
  { k: 'dep', label: 'Penyusutan', unit: 'Rp jt', fmt: 'd1', cell: (c, h) => ({ f: `-${h.at('depC', c)}` }) },
  { k: 'capxC', label: 'Capex', unit: 'Rp jt', fmt: 'd1', cell: (c, h) => ({ f: `-(${h.X('as', 'capx', c)}+${h.X('as', 'mcap', c)})` }) },
  {
    k: 'nwc', label: 'Modal kerja akhir periode', unit: 'Rp jt', fmt: 'd1',
    cell: (c, h) => (c.fy ? h.lastQ('nwc') : { f: `${h.at('rev', c)}*365/${h.days(c)}*${h.XA('as', 'nwc')}/100` }),
  },
  {
    k: 'dnwcC', label: 'Perubahan modal kerja', unit: 'Rp jt', fmt: 'd1',
    cell: (c, h) => (c.fy ? h.sumQ('dnwcC') : c.prev ? { f: `-(${h.at('nwc', c)}-${h.at('nwc', c.prev)})` } : { f: '0' }),
  },
  {
    k: 'fcf', label: 'Arus kas bebas', unit: 'Rp jt', fmt: 'd1', cls: 'bold total',
    cell: (c, h) => ({ f: `${h.at('nopat', c)}+${h.at('dep', c)}+${h.at('capxC', c)}+${h.at('dnwcC', c)}` }),
  },
];

const inv: RowDef[] = [
  ...HDR('Unggas dan telur: investasi dan pendanaan'),
  { k: 's1', label: '1  Capex dan penyusutan', cls: 'sec' },
  { k: 'capx', label: 'Capex ekspansi', unit: 'Rp jt', fmt: 'd1', cell: (c, h) => ({ f: h.X('as', 'capx', c) }) },
  { k: 'mcap', label: 'Capex pemeliharaan', unit: 'Rp jt', fmt: 'd1', cell: (c, h) => ({ f: h.X('as', 'mcap', c) }) },
  {
    k: 'capCum', label: 'Capex ekspansi kumulatif, awal periode', unit: 'Rp jt', fmt: 'd1',
    cell: (c, h) => (c.fy ? { f: `C${h.rn('capCum')}` } : c.prev ? { f: `${h.at('capCum', c.prev)}+${h.at('capx', c.prev)}` } : { f: '0' }),
  },
  {
    k: 'mcCum', label: 'Capex pemeliharaan kumulatif, awal periode', unit: 'Rp jt', fmt: 'd1',
    cell: (c, h) => (c.fy ? { f: `C${h.rn('mcCum')}` } : c.prev ? { f: `${h.at('mcCum', c.prev)}+${h.at('mcap', c.prev)}` } : { f: '0' }),
  },
  {
    k: 'dep', label: 'Penyusutan', unit: 'Rp jt', fmt: 'd1', cls: 'bold',
    cell: (c, h) =>
      c.fy
        ? h.sumQ('dep')
        : { f: `(${h.XA('as', 'depOld')}+${h.at('capCum', c)}/${h.XA('as', 'lifeN')}+(${h.at('mcCum', c)}+${h.at('mcap', c)})/${h.XA('as', 'lifeM')})*${h.days(c)}/365` },
  },
  { k: 'b1', cls: 'blank' },
  { k: 's2', label: '2  Pinjaman bank', cls: 'sec' },
  { k: 'open', label: 'Saldo awal', unit: 'Rp jt', fmt: 'd1', cell: (c, h) => (c.fy ? { f: `C${h.rn('open')}` } : c.prev ? { f: h.at('close', c.prev) } : { f: '0' }) },
  { k: 'draw', label: 'Pencairan', unit: 'Rp jt', fmt: 'd1', cell: (c, h) => (c.fy ? h.sumQ('draw') : { f: `${h.at('capx', c)}*${h.XA('as', 'loan')}/100` }) },
  {
    k: 'princ', label: 'Cicilan pokok', unit: 'Rp jt', fmt: 'd1',
    cell: (c, h) => (c.fy ? h.sumQ('princ') : { f: `MIN(${h.at('open', c)},${h.at('capCum', c)}*${h.XA('as', 'loan')}/100/${h.XA('as', 'tenor')}*${h.days(c)}/365)` }),
  },
  { k: 'int', label: 'Bunga', unit: 'Rp jt', fmt: 'd1', cell: (c, h) => (c.fy ? h.sumQ('int') : { f: `${h.at('open', c)}*${h.XA('as', 'rate')}/100*${h.days(c)}/365` }) },
  {
    k: 'close', label: 'Saldo akhir', unit: 'Rp jt', fmt: 'd1', cls: 'bold total',
    cell: (c, h) => (c.fy ? h.lastQ('close') : { f: `${h.at('open', c)}+${h.at('draw', c)}-${h.at('princ', c)}` }),
  },
  {
    k: 'dscr', label: 'DSCR', unit: 'x', fmt: 'x2', cls: 'ratio',
    cell: (c, h) => ({
      f: `IF(${h.at('princ', c)}+${h.at('int', c)}>0,(${h.X('md', 'ebitda', c)}+${h.X('md', 'taxC', c)})/(${h.at('princ', c)}+${h.at('int', c)}),"n.a.")`,
    }),
  },
  { k: 'b2', cls: 'blank' },
  { k: 's3', label: '3  Pendanaan ekspansi', cls: 'sec' },
  { k: 'debt', label: 'Dari pinjaman bank', unit: 'Rp jt', fmt: 'd1', cell: (c, h) => ({ f: h.at('draw', c) }) },
  { k: 'equity', label: 'Dari ekuitas pemilik', unit: 'Rp jt', fmt: 'd1', cell: (c, h) => ({ f: `${h.at('capx', c)}-${h.at('draw', c)}` }) },
];

const sum: RowDef[] = [
  ...HDR('Unggas dan telur: business plan'),
  { k: 's1', label: 'Driver operasi', cls: 'sec' },
  { k: 'ton', label: 'Produksi telur', unit: 'ton', fmt: 'd1', cell: (c, h) => ({ f: h.X('md', 'ton', c) }) },
  { k: 'price', label: 'Harga telur per kg', unit: 'Rp', fmt: 'int', cell: (c, h) => ({ f: h.X('md', 'price', c) }) },
  { k: 'hdp', label: 'HDP', unit: '%', fmt: 'd1', cell: (c, h) => ({ f: h.X('md', 'hdp', c) }) },
  { k: 'fcr', label: 'FCR', unit: 'x', fmt: 'd2', cell: (c, h) => ({ f: h.X('md', 'fcr', c) }) },
  { k: 'b1', cls: 'blank' },
  { k: 's2', label: 'Laba rugi', cls: 'sec' },
  { k: 'rev', label: 'Pendapatan', unit: 'Rp jt', fmt: 'd1', cls: 'bold', cell: (c, h) => ({ f: h.X('md', 'rev', c) }) },
  { k: 'revYoy', label: '% yoy', cls: 'ratio', fmt: 'pct', cell: (c, h) => (c.yr ? { f: `${h.at('rev', c)}/${h.at('rev', h.cols[c.i - 1])}-1` } : { t: 'n.a.' }) },
  { k: 'gp', label: 'Laba kotor', unit: 'Rp jt', fmt: 'd1', cell: (c, h) => ({ f: h.X('md', 'gp', c) }) },
  { k: 'gm', label: '% margin', cls: 'ratio', fmt: 'pct', cell: (c, h) => ({ f: `${h.at('gp', c)}/${h.at('rev', c)}` }) },
  { k: 'ebitda', label: 'EBITDA', unit: 'Rp jt', fmt: 'd1', cls: 'bold', cell: (c, h) => ({ f: h.X('md', 'ebitda', c) }) },
  { k: 'emg', label: '% margin', cls: 'ratio', fmt: 'pct', cell: (c, h) => ({ f: `${h.at('ebitda', c)}/${h.at('rev', c)}` }) },
  { k: 'ebit', label: 'Laba operasi (EBIT)', unit: 'Rp jt', fmt: 'd1', cell: (c, h) => ({ f: h.X('md', 'ebit', c) }) },
  { k: 'np', label: 'Laba bersih', unit: 'Rp jt', fmt: 'd1', cls: 'bold total', cell: (c, h) => ({ f: h.X('md', 'np', c) }) },
  { k: 'b2', cls: 'blank' },
  { k: 's3', label: 'Arus kas dan pendanaan', cls: 'sec' },
  { k: 'fcf', label: 'Arus kas bebas', unit: 'Rp jt', fmt: 'd1', cls: 'bold', cell: (c, h) => ({ f: h.X('md', 'fcf', c) }) },
  { k: 'capex', label: 'Capex', unit: 'Rp jt', fmt: 'd1', cell: (c, h) => ({ f: h.X('md', 'capxC', c) }) },
  { k: 'debt', label: 'Saldo pinjaman akhir', unit: 'Rp jt', fmt: 'd1', cell: (c, h) => ({ f: h.X('inv', 'close', c) }) },
  { k: 'dscr', label: 'DSCR', unit: 'x', fmt: 'x2', cls: 'ratio', cell: (c, h) => ({ f: h.X('inv', 'dscr', c) }) },
  { k: 'b3', cls: 'blank' },
  { k: 's4', label: 'Valuasi', cls: 'sec' },
  {
    k: 'pv', label: 'Nilai kini arus kas bebas, tahunan', unit: 'Rp jt', fmt: 'd1',
    cell: (c, h) => (c.fy || c.yr ? { f: `${h.at('fcf', c)}/(1+${h.XA('as', 'wacc')}/100)^${c.i - 3}` } : null),
  },
  {
    k: 'tv', label: 'Nilai terminal, didiskonto', unit: 'Rp jt', fmt: 'd1',
    cell: (c, h) =>
      c.i === 8
        ? { f: `${h.at('fcf', c)}*(1+${h.XA('as', 'g')}/100)/(${h.XA('as', 'wacc')}/100-${h.XA('as', 'g')}/100)/(1+${h.XA('as', 'wacc')}/100)^5` }
        : null,
  },
  {
    k: 'ev', label: 'Nilai usaha (DCF)', unit: 'Rp jt', fmt: 'd1', cls: 'bold total',
    cell: (c, h) => (c.i === 8 ? { f: `SUM(G${h.rn('pv')}:K${h.rn('pv')})+${h.at('tv', c)}` } : null),
  },
  { k: 'b4', cls: 'blank' },
  { k: 's5', label: 'Checks', cls: 'sec' },
  {
    k: 'chk1', label: 'Pendapatan − (telur + afkir)', unit: 'Rp jt', fmt: 'd1', cls: 'ratio',
    cell: (c, h) => ({ f: `${h.at('rev', c)}-(${h.X('md', 'revE', c)}+${h.X('md', 'revA', c)})` }),
  },
  {
    k: 'chk2', label: 'Saldo pinjaman − (awal + cair − pokok)', unit: 'Rp jt', fmt: 'd1', cls: 'ratio',
    cell: (c, h) => (c.fy ? null : { f: `${h.X('inv', 'close', c)}-(${h.X('inv', 'open', c)}+${h.X('inv', 'draw', c)}-${h.X('inv', 'princ', c)})` }),
  },
  {
    k: 'chk3', label: '2027E − Σ kuartal (laba bersih)', unit: 'Rp jt', fmt: 'd1', cls: 'ratio',
    cell: (c, h) => (c.fy ? { f: `${h.at('np', c)}-SUM(C${h.rn('np')}:F${h.rn('np')})` } : null),
  },
];

const plan: PlanDefinition = {
  code: 'PRD-06',
  columns: [
    { L: 'C', label: 'Q1 27E', tag: 'Budget', end: '31/03/27', days: 90 },
    { L: 'D', label: 'Q2 27E', tag: 'Budget', end: '30/06/27', days: 91 },
    { L: 'E', label: 'Q3 27E', tag: 'Budget', end: '30/09/27', days: 92 },
    { L: 'F', label: 'Q4 27E', tag: 'Budget', end: '31/12/27', days: 92 },
    { L: 'G', label: '2027E', tag: 'Budget', end: '31/12/27', days: 365, fy: true },
    { L: 'H', label: '2028E', tag: 'Plan', end: '31/12/28', days: 366, yr: true, first: true },
    { L: 'I', label: '2029E', tag: 'Plan', end: '31/12/29', days: 365, yr: true },
    { L: 'J', label: '2030E', tag: 'Plan', end: '31/12/30', days: 365, yr: true },
    { L: 'K', label: '2031E', tag: 'Plan', end: '31/12/31', days: 365, yr: true },
  ],
  sheets: [
    { id: 'sum', name: 'Summary', note: 'Output saja. Semua angka mengambil dari Model details dan Investasi; checks di bawah harus nol.', rows: sum },
    { id: 'md', name: 'Model details', note: 'Build: populasi × HDP × berat telur, harga, biaya per kg, lalu laba rugi dan arus kas. Semua driver datang dari Assumptions.', rows: md },
    { id: 'as', name: 'Assumptions', note: 'Semua sel hijau ada di sini. Driver operasi menunjuk langkah proses tempat angka itu diukur. Ubah skenario di baris 6.', rows: as },
    { id: 'inv', name: 'Investasi', note: 'Capex, penyusutan, jadwal pinjaman dan DSCR. Pencairan mengikuti capex ekspansi.', rows: inv },
  ],
  assumptionsSheet: 'as',
  scenario: { sheet: 'as', row: 'scn', labels: { 1: 'Bear', 2: 'Base', 3: 'Bull' } },
  start: { sheet: 'sum', row: 6, col: 2 },
  kpis: ({ n, rp, fmt }) => {
    const yoy = (a: number | null, b: number | null) =>
      a !== null && b !== null && b ? `${a >= b ? '+' : '−'}${fmt(Math.abs(a / b - 1), 'pct')} dari 2030` : '';
    const dscrs = ['H', 'I', 'J', 'K'].map((L) => n('inv', 'dscr', L)).filter((x): x is number => x !== null);
    const capexTot = ['G', 'H', 'I', 'J', 'K'].reduce((s, L) => s + (n('as', 'capx', L) ?? 0) + (n('as', 'mcap', L) ?? 0), 0);
    const scn = n('as', 'scn', 'C');
    const scnLabel = ({ 1: 'Bear', 2: 'Base', 3: 'Bull' } as Record<number, string>)[scn ?? 0] ?? '?';
    return [
      { label: 'Pendapatan 2031E', value: rp(n('sum', 'rev', 'K')), sub: yoy(n('sum', 'rev', 'K'), n('sum', 'rev', 'J')) },
      { label: 'Laba bersih 2031E', value: rp(n('sum', 'np', 'K')), sub: yoy(n('sum', 'np', 'K'), n('sum', 'np', 'J')) },
      { label: 'Margin EBITDA 2031E', value: fmt(n('sum', 'emg', 'K'), 'pct'), sub: `EBITDA ${rp(n('sum', 'ebitda', 'K'))}` },
      { label: 'Nilai usaha (DCF)', value: rp(n('sum', 'ev', 'K')), sub: `WACC ${fmt(n('as', 'wacc', 'C'), 'd1')}%, terminal ${fmt(n('as', 'g', 'C'), 'd1')}%` },
      { label: 'DSCR terendah', value: dscrs.length ? fmt(Math.min(...dscrs), 'x2') : '—', sub: 'selama cicilan 2029–2031' },
      { label: 'Total capex 2027–2031', value: rp(capexTot), sub: `skenario ${scnLabel}` },
    ];
  },
  feeds: { E1: ['doc'], E2: ['fcr', 'feed', 'pop', 'ovk'], E3: ['hdp', 'w'], E4: ['price'], E5: ['afkir', 'hafk'], E6: ['upah', 'ovh'] },
  treeLinks: { price: 'price', hdp: 'hdp', depl: 'pop', feed: 'feed', fcr: 'fcr', doc: 'doc', ovk: 'ovk', upah: 'upah', afk: 'hafk', kg: 'w' },
};

export default plan;
