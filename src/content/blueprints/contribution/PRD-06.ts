/**
 * PRD-06 Unggas dan telur: Kontribusi figures, illustrative, exactly as the
 * approved mockup shows them (docs/prd/industry-blueprints/mockup/
 * DetailKontribusi.dc.html). Rp juta per month. Factory v3 has no per-product
 * data; these stand until a Factory contribution file with products replaces
 * them (README §7).
 */
import type { ProductContribution } from '@/lib/blueprints/contribution';

const contribution: ProductContribution = {
  code: 'PRD-06',
  unitLabel: 'kandang',
  unitHead: 'Kandang',
  unitView: 'Per kandang',
  matrixView: 'Matriks produk × kandang',
  note: 'Rp juta per bulan, rekaan · butiran unggas mengikuti Flowchart Factory: per kandang',
  products: [
    { product: 'Telur grade A', revenue: 4280.0, cost: 3560.0, contribution: 720.0 },
    {
      product: 'Telur grade B dan retak',
      revenue: 820.0,
      cost: 905.0,
      contribution: -85.0,
      cause: { text: 'Retak dan susut kandang ke gudang', pair: 'PRD-06-05', stage: 'E4' },
    },
    {
      product: 'Ayam afkir',
      revenue: 352.5,
      cost: 384.6,
      contribution: -32.1,
      cause: { text: 'Flok dipelihara melewati HDP ekonomis', pair: 'PRD-06-04', stage: 'E3' },
    },
    { product: 'Kotoran ayam (by-product)', matrixLabel: 'Kotoran ayam', revenue: 35.0, cost: 20.0, contribution: 15.0 },
  ],
  measureColumns: [
    { label: 'Kg hasil', decimals: 0, total: true },
    { label: 'FCR', decimals: 2, total: false },
  ],
  costColumns: ['Pakan', 'DOC, OVK, upah', 'Deplesi lebih', 'Susut telur'],
  units: [
    { unit: 'A · closed house blok 1', measures: [48000, 2.1], revenue: 1272.0, costs: [826.6, 225.0, 8.0, 4.0], contribution: 208.4 },
    { unit: 'B · closed house blok 2', measures: [45000, 2.15], revenue: 1192.5, costs: [793.4, 215.0, 9.0, 5.0], contribution: 170.1 },
    {
      unit: 'C · open house',
      measures: [29000, 2.65],
      revenue: 730.8,
      costs: [630.2, 178.0, 34.0, 18.0],
      contribution: -129.4,
      cause: { text: 'FCR 2.65 vs standar 2.15', pair: 'PRD-06-02', stage: 'E2' },
    },
    { unit: 'D · closed house blok 3', measures: [42000, 2.12], revenue: 1113.0, costs: [729.8, 205.0, 7.0, 4.0], contribution: 167.2 },
    { unit: 'E · flok muda produktif', measures: [44000, 2.1], revenue: 1179.2, costs: [757.7, 210.0, 6.0, 4.0], contribution: 201.5 },
  ],
  /*
   * The owner's decision (16 December 2026): Kandang B is its own row's arithmetic, 1,192.5 − 793.4 −
   * 215.0 − 9.0 − 5.0 = 170.1, and the Pakan total is the source's 3,737.6. Both are roundings of an
   * unrounded Pakan near 793.35, so the Pakan and contribution totals, and the matrix's column B
   * (170.2), each sit 0.1 from the rows shown. Σ 617.9 → 249.9 is kept as published.
   */
  unitTotals: { costs: [3737.6, null, null, null], contribution: 617.9 },
  rounding: { tolerance: 0.1, note: 'Angka dibulatkan; jumlah dapat berbeda 0.1 dari penjumlahan baris.' },
  matrixColumns: ['A', 'B', 'C', 'D', 'E'],
  matrix: [
    [221.4, 187.2, -87.3, 182.2, 216.5],
    [-12.0, -15.0, -33.0, -12.0, -13.0],
    [-4.0, -5.0, -12.1, -6.0, -5.0],
    [3.0, 3.0, 3.0, 3.0, 3.0],
  ],
  matrixNote: 'Bocor terbesar: telur grade A dari kandang C. Masalahnya di kandang, bukan di produk: produk yang sama untung di empat kandang lain.',
  waterfall: {
    title: 'Kandang C: dari pendapatan ke kontribusi',
    lines: [
      { label: 'Pendapatan panen', value: 730.8 },
      { label: 'Pakan aktual', value: -630.2 },
      { label: 'DOC, OVK, upah', value: -178.0 },
      { label: 'Deplesi lebih', value: -34.0 },
      { label: 'Susut panen ke gudang', value: -18.0 },
    ],
  },
  reconciliation: [
    { label: 'Biaya idle: hari kandang kosong', value: -48.0, pair: 'PRD-06-03', stage: 'E6' },
    { label: 'Overhead tak dialokasikan', value: -320.0 },
  ],
  operatingProfitLabel: 'Laba operasi',
  actions: [
    'Perbaiki ventilasi, brooding, dan setelan tempat pakan di kandang ber-FCR dan deplesi tinggi (PRD-06-01, -02).',
    'Serah terima hitung fisik telur per kandang ke ruang grading setiap hari (PRD-06-05).',
    'Afkir dini flok yang HDP-nya jauh di bawah kurva standar (PRD-06-04).',
    'Perketat jadwal chick-in setelah sanitasi supaya hari kosong turun (PRD-06-03).',
  ],
  liveNote:
    'Di versi live, Kontribusi dihitung dari tahun Business plan yang dipilih, sehingga laba operasinya sama dengan tab Business plan. Di mockup ini angkanya diambil apa adanya dari halaman K Flowchart Factory.',
};

export default contribution;
