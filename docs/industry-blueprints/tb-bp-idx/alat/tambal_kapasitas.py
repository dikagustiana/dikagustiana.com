"""Blok ambang kapasitas untuk E2 dan E3: shift tambahan (idempoten; tanpa angka bisnis; netral bila tidak diisi).

Jam mesin tersedia tetap berarti kapasitas shift dasar. Bila jam mesin yang dibutuhkan melewatinya dan stasiun punya
shift cadangan, mesin membuka shift tambahan sebanyak yang perlu (dibulatkan ke atas, paling banyak sebesar cadangan).
Tiap shift yang dibuka menambah biaya tetap shift penuh: biaya berjenjang, bukan biaya per unit.
  - biaya shift keluar lewat ekspor upah (kas dan utang gaji di lapis umum, kelompok LANGSUNG);
  - E2: biaya shift ditelusuri ke produk menurut jam mesin di stasiun yang membuka shift, tidak ikut bagian variabel;
  - E3: seluruh SDM langsung sudah dibagi menurut jam orang; bagian variabel per produk tetap tanpa biaya shift;
  - CEK_KAP membandingkan kebutuhan dengan jam sesudah semua shift cadangan dibuka.
Utilisasi dan faktor serap overhead tetap diukur terhadap shift dasar (kapasitas normal tidak ikut naik).
Pakai: python3 -I tambal_kapasitas.py <folder bp>. Dijalankan sesudah tambal_engine.py yang terakhir."""
import csv, os, sys

BP = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/kerja/bp'
BARU = [  # (kode, bagian, label_id, label_en, satuan, tipe, arus_saldo, rumus, dimensi, sifat, langkah, fsli, catatan, engine)
 ('SHIFT_CADANGAN', 2, 'Shift cadangan yang dapat dibuka', 'Reserve shifts available', 'shift', 'ASUMSI', 'KUANTITAS', '', 's', '', 'PRD PR-A', '',
  'Kosong berarti tidak ada shift yang bisa ditambah dan blok ini netral', 'E2 E3'),
 ('BIAYA_SHIFT_DASAR', 2, 'Biaya per shift tambahan per bulan', 'Cost per extra shift per month', 'Rp/shift', 'ASUMSI', 'TARIF', '', 's', 'SEMI', 'PAY P-C', '',
  'Upah regu dan pengawas untuk shift penuh pada tingkat upah awal; diindeks upah', 'E2 E3'),
 ('JAM_PER_SHIFT', 2, 'Jam mesin per shift', 'Machine hours per shift', 'jam', 'RUMUS', 'KUANTITAS',
  'L1.1.HARI_KERJA * {E}.JAM_SHIFT[s] * {E}.LINI[s] * (L1.0.SATU - {E}.HENTI_PCT[s])', 's', '', '', '', '', 'E2 E3'),
 ('KURANG_JAM', 2, 'Kekurangan jam mesin pada shift dasar', 'Machine hour shortfall on base shifts', 'jam', 'RUMUS', 'KUANTITAS',
  'MAKS(L1.0.NOL, {E}.JAM_MESIN[s] - {E}.JAM_TERSEDIA[s])', 's', '', '', '', 'Positif berarti shift dasar tidak cukup', 'E2 E3'),
 ('SHIFT_AKTIF', 2, 'Shift tambahan yang dibuka', 'Extra shifts opened', 'shift', 'RUMUS', 'KUANTITAS',
  'JIKA({E}.SHIFT_CADANGAN[s], JIKA({E}.JAM_PER_SHIFT[s], MIN({E}.SHIFT_CADANGAN[s], BULAT_ATAS({E}.KURANG_JAM[s] / {E}.JAM_PER_SHIFT[s])), L1.0.NOL), L1.0.NOL)',
  's', '', '', '', 'Status kapasitas: bilangan bulat, paling banyak sebesar cadangan', 'E2 E3'),
 ('JAM_EFEKTIF', 2, 'Jam mesin tersedia termasuk shift tambahan', 'Available machine hours including extra shifts', 'jam', 'RUMUS', 'KUANTITAS',
  '{E}.JAM_TERSEDIA[s] + {E}.SHIFT_AKTIF[s] * {E}.JAM_PER_SHIFT[s]', 's', '', '', '', '', 'E2 E3'),
 ('BIAYA_SHIFT', 2, 'Biaya shift tambahan', 'Extra shift cost', 'Rp', 'RUMUS', 'SUBTOTAL',
  '{E}.SHIFT_AKTIF[s] * {E}.BIAYA_SHIFT_DASAR[s] * L1.1.IDX_UPAH * (L1.0.SATU + L1.17.SKEN_UPAH)', 's', 'SEMI', '', 'Gaji dan upah – upah harian',
  'Biaya berjenjang: melompat saat shift dibuka, tidak naik per unit; dibayar lewat ekspor upah', 'E2 E3'),
 ('SHIFT_PRODUK', 6, 'Biaya shift tambahan per produk', 'Extra shift cost by product', 'Rp', 'RUMUS', 'SUBTOTAL',
  'JUMLAH_s(JIKA({E}.JAM_MESIN[s], {E}.BIAYA_SHIFT[s] * {E}.INPUT_STASIUN[p,s] * {E}.JAM_MESIN_UNIT[p,s] / {E}.JAM_MESIN[s], L1.0.NOL))', 'p', '', '', 'Analisis',
  'Ditelusuri menurut jam mesin produk di stasiun yang membuka shift; jumlah per produk sama dengan biaya shift', 'E2'),
]
GANTI = [  # (kode, engine, teks lama, teks baru)
 ('CEK_KAP', 'E2 E3', '{E}.JAM_TERSEDIA[s] - {E}.JAM_MESIN[s]', '{E}.JAM_EFEKTIF[s] - {E}.JAM_MESIN[s]'),
 ('IF_UPAH_VARIABEL', 'E2 E3', '{E}.UPAH_VARIABEL', '{E}.UPAH_VARIABEL + JUMLAH_s({E}.BIAYA_SHIFT[s])'),
 ('UPAH_PRODUK', 'E2', '{E}.UPAH_VAR_PRODUK[p] + ((', '{E}.UPAH_VAR_PRODUK[p] + {E}.SHIFT_PRODUK[p] + (('),
 ('UPAH_VAR_PRODUK', 'E3', '{E}.IF_UPAH_VARIABEL * ', '({E}.IF_UPAH_VARIABEL - JUMLAH_s({E}.BIAYA_SHIFT[s])) * '),
]
CATATAN = {'CEK_KAP': 'Negatif berarti target melebihi kapasitas sesudah semua shift cadangan dibuka',
           'IF_UPAH_VARIABEL': 'Upah harian, borongan, dan biaya shift tambahan'}


def tambal(e):
    E = f'L2.{e}'; f = os.path.join(BP, f'registry-L2-{e}.csv')
    rd = csv.DictReader(open(f, encoding='utf-8')); kol = rd.fieldnames; rows = list(rd)
    baru = {}
    for kode, bag, lid, len_, sat, tipe, ars, rumus, dim, sifat, langkah, fsli, cat, eng in BARU:
        if e not in eng.split(): continue
        r = {k: '' for k in kol}
        r.update(id=f'{E}.{kode}', lapis='2', bagian=str(bag), label_id=lid, label_en=len_, satuan=sat, tipe=tipe, arus_saldo=ars,
                 rumus=rumus.replace('{E}', E), dimensi=dim, sifat=sifat, langkah=langkah, fsli=fsli, catatan=cat)
        baru[r['id']] = r
    rows = [r for r in rows if r['id'] not in baru]          # idempoten: versi lama dibuang, lalu disisipkan lagi
    byid = {r['id']: r for r in rows}
    for kode, eng, lama, ganti in GANTI:
        if e not in eng.split(): continue
        r = byid[f'{E}.{kode}']; lama, ganti = lama.replace('{E}', E), ganti.replace('{E}', E)
        if ganti in r['rumus']: continue
        if r['rumus'].count(lama) != 1: raise SystemExit(f'{r["id"]}: teks yang hendak diganti tidak ditemukan tepat sekali: {lama}')
        r['rumus'] = r['rumus'].replace(lama, ganti)
    for kode, cat in CATATAN.items():
        if f'{E}.{kode}' in byid: byid[f'{E}.{kode}']['catatan'] = cat
    out = []
    for r in rows:
        out.append(r)
        if r['id'] == f'{E}.CEK_KAP': out += [x for x in baru.values() if x['bagian'] == '2']
        if r['id'] == f'{E}.UPAH_VAR_PRODUK': out += [x for x in baru.values() if x['bagian'] == '6']
    assert len(out) == len(rows) + len(baru), (e, len(out), len(rows), len(baru))
    with open(f, 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=kol); w.writeheader(); w.writerows(out)
    print(e, 'baris baru', len(baru))


for e in ('E2', 'E3'): tambal(e)
