/**
 * Industry Blueprints copy, as the approved mockup words it
 * (docs/prd/industry-blueprints/mockup/). Indonesian, as the owner wrote it.
 */
export const BP_COPY = {
  title: 'Industry Blueprints',
  lede: 'Cetak biru per sub-industri. Masing-masing menunjukkan bagaimana nilai tercipta di setiap tahap operasi, business plan yang driver-nya bisa ditelusuri ke langkah tempat angka itu diukur, dan kontribusi per produk dan per pelanggan.',
  illustrative: 'Semua angka ilustratif, bukan data perusahaan mana pun.',
  all: 'Semua',
  /** "56 sub-industri. …" */
  summary: (n: number) => `${n} sub-industri. Business plan dan Kontribusi menyusul per sub-industri; contoh lengkap: Unggas dan telur (PRD-06).`,
  groupCount: (n: number) => `${n} sub-industri`,
  stages: (n: number) => `${n} tahap`,
  process: 'Process ✓',
  planReady: 'Business plan ✓',
  planSoon: 'Business plan segera',
  kontribusiReady: 'Kontribusi ✓',
  kontribusiSoon: 'Kontribusi segera',
  notYetLinked: 'belum terbit',
  crossIndustry: 'Cross-industry',
  soon: 'segera',
  crossIndustryText:
    'Template umum yang dipakai di semua sub-industri: budget, three-statement, arus kas mingguan dan bulanan, headcount, capex, jadwal utang, sensitivitas, laporan manajemen, DCF dan comparables.',
  noIndex: 'Daftar blueprint belum dibangun dari Flowchart Factory.',
  // Landing card 06 (§1)
  cardTitle: 'Industry Blueprints',
  cardLine: 'Cetak biru per sub-industri: bagaimana nilai tercipta, rencana bisnisnya, dan kontribusi per produk.',
  // Detail
  tabs: { process: 'Value creation process', plan: 'Business plan', kontribusi: 'Kontribusi' },
  tabsLabel: 'Bagian blueprint',
  noCompanies: 'Perusahaan di Finance in Action: belum ada model di sub-industri ini. Angka di halaman ini ilustratif, bukan data perusahaan mana pun.',
  overlays: { pairs: 'Pasangan tersembunyi', tree: 'Pohon driver', fsli: 'Peta FSLI' },
  cycleMap: 'Peta siklus',
  /** "… (P2P, INV, R2C, FA)." from the map's grey boxes; the map's own note, if any, follows. */
  cycleNote: (externals: string[]) =>
    externals.length
      ? `Klik satu tahap untuk membuka flowchart-nya. Kotak abu adalah siklus lain (${externals.join(', ')}).`
      : 'Klik satu tahap untuk membuka flowchart-nya.',
  rows: { data: 'Data lahir', fsli: 'FSLI', ue: 'Rumus UE' },
  pairLead: 'Pasangan tersembunyi di tahap ini.',
  noPair: 'Belum ada pasangan di tahap ini. Tahap tetap ada sebagai jalur dokumen.',
  feedsLead: 'Driver business plan yang lahir di tahap ini:',
  toPlan: (label: string) => `${label} → Business plan`,
  treeTitle: 'Pohon driver',
  treeHint: 'Kotak kuning lahir di tahap yang sedang dibuka. Klik daun untuk membuka sel-nya di Business plan.',
  fsliTitle: 'Peta FSLI',
  fsliHint: 'Baris kuning dibentuk oleh tahap yang sedang dibuka. Klik langkah untuk membukanya.',
  fsliHead: ['Pos laporan keuangan', 'LK', 'Langkah sumber', 'Driver / rumus', 'Variabel modul UE'],
  reconTitle: 'Rekonsiliasi model UE ke laporan keuangan',
  reconHead: ['Cek', 'Hitungan dari driver', 'Dilaporkan', 'Kapan'],
  noProcess: 'Flowchart sub-industri ini belum dibangun dari Flowchart Factory.',
  stageFallback: 'Flowchart tahap ini tidak bisa digambar; langkahnya:',
  notPublished: 'Blueprint ini belum terbit.',
  backToIndex: 'Kembali ke Industry Blueprints',
  notFound: 'Tidak ada blueprint dengan kode ini.',
  planSoonBody: 'Business plan sub-industri ini segera.',
  kontribusiSoonBody: 'Kontribusi sub-industri ini segera.',
  // Business plan (§6), as the mockup words it
  plan: {
    title: 'Business plan',
    kpisLabel: 'Ringkasan business plan',
    workbook: 'Business plan workbook',
    legendLabel: 'Arti warna sel',
    legendFormula: 'rumus',
    legendFormulaSample: '9,841.0',
    legendAssumption: 'asumsi, ketik untuk ubah',
    legendAssumptionSample: '88.0',
    reset: 'Reset asumsi',
    fullScreen: 'Full screen',
    exitFullScreen: 'Keluar full screen',
    download: 'Download .xlsx',
    downloading: 'Menyiapkan workbook…',
    downloadFailed: 'Workbook tidak bisa dibuat di browser ini.',
    sheetsLabel: 'Sheet',
    gridLabel: 'Sheet model. Pakai tombol panah untuk pindah, ketik untuk mengubah sel hijau.',
    /** The footer under the grid; `plan` is the first long-range column, 2028E. */
    footer: (plan: string) =>
      `Klik sel untuk melihat rumus atau dasarnya. Sel yang dipakai rumus di sheet yang sama diberi garis putus-putus; rujukan ke sheet lain muncul sebagai tombol. Sel hijau ada di sheet Assumptions: ketik angka baru, Enter untuk simpan, Esc untuk batal. Garis navy menandai awal rencana jangka panjang (${plan}).`,
    onlyGreen: 'Hanya sel hijau yang bisa diubah.',
    assumptionsElsewhere: 'Asumsi ada di sheet Assumptions.',
    badEntry: 'Masukkan angka, misalnya 2.15 atau (5).',
    recalculated: 'Dihitung ulang.',
    resetDone: (n: number) => `Reset ${n} asumsi.`,
    atDefault: 'Asumsi sudah di nilai default.',
    editLabel: 'Ubah sel',
    kindFormula: 'Rumus.',
    kindAssumption: 'Asumsi.',
    kindEdited: 'Asumsi, sudah diubah.',
    /** "Laba bersih, Q1 27E = 1,234.5." */
    formulaMeta: (where: string, shown: string, outlined: boolean) => `${where} = ${shown}.${outlined ? ' Sel yang dipakai di sheet ini diberi garis.' : ''}`,
    assumptionMeta: (def: string | null, basis: string) => `${def !== null ? `Default ${def}. ` : ''}${basis} Ketik angka baru untuk mengubah.`,
    textMeta: 'Tidak tersedia untuk periode ini.',
    headerMeta: 'Header periode.',
    labelMeta: 'Label baris.',
    unitMeta: 'Satuan.',
    emptyMeta: 'Kosong untuk periode ini.',
    /** "Diukur di PR-E2.1 · Mencatat sak pakan yang diberikan dan sisanya →" */
    measuredAt: (ref: string, action: string) => `Diukur di ${ref} · ${action.replace(/\.$/, '')} →`,
    jumpLabel: (sheet: string, addr: string) => `Buka ${sheet} ${addr}`,
    noAddress: (typed: string) => `${typed} bukan sel di model ini.`,
    /** The kind of a cell in words, for assistive technology. */
    cellKind: { f: 'rumus', as: 'asumsi', asEdited: 'asumsi, sudah diubah', t: 'teks', h: 'header periode', none: 'kosong' },
    precedent: 'dipakai rumus sel terpilih',
  },
} as const;
