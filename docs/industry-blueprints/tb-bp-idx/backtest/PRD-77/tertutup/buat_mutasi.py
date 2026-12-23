"""Tulis tertutup/MUTASI.csv PRD-77 dan periksa: (1) 'lama' potongan persis kolom rumus baris id di registry paket (baca saja);
(2) rumus hasil mutasi terbaca parser mesin (hanya parser, mesin hitung tidak dijalankan)."""
import csv, sys
sys.path.insert(0, '/home/claude/mesin')
import rumus
P = '/home/claude/backtest/PRD-77/'
O = 'o=perjanjian jual beli tenaga listrik'
MUT = [
    ('tarif kapasitas tanpa porsi dijamin', 'L3.PRD77.TARIF_KAPASITAS_EFEKTIF', f' * (L1.0.SATU - L3.PRD77.PORSI_JAMINAN[{O}])', ''),
    ('indeks energi tanpa indeks bahan bakar', 'L3.PRD77.IDX_ENERGI', 'INDEKS_KUMULATIF(L3.PRD77.ESKALASI_BAHAN_BAKAR)', 'INDEKS_KUMULATIF(L3.PRD77.ESKALASI_TARIF)'),
    ('ditagih tanpa minimum', 'L2.E5.TAGIH', 'MAKS(L2.E5.TERJUAL[t,c], L2.E5.MIN_TAGIH[t,c])', 'L2.E5.TERJUAL[t,c]'),
    ('penerimaan dijamin atas permintaan', 'L3.PRD77.PENERIMAAN_KAPASITAS_DIJAMIN', 'JUMLAH_c(L2.E5.TAGIH[t=kapasitas kontrak tersedia,c])', 'JUMLAH_c(L2.E5.PERMINTAAN[t=kapasitas kontrak tersedia,c])'),
    ('aset keuangan tanpa margin', 'L2.E5.TAMBAH_PIUT', 'L2.E5.PDPT_KONSTRUKSI[o] * L2.E5.PORSI_DIJAMIN[o]', 'L2.E5.BIAYA_KONSTRUKSI[o] * L2.E5.PORSI_DIJAMIN[o]'),
    ('hak tanpa bunga kapital', 'L2.E5.TAMBAH_HAK', ' + L2.E5.BUNGA_KAPITAL[o]', ''),
    ('bunga kapital tarif tahunan', 'L2.E5.BUNGA_KAPITAL', 'L2.E5.TARIF_KAPITAL[o] / L1.0.BULAN_PER_TAHUN', 'L2.E5.TARIF_KAPITAL[o]'),
    ('amortisasi tanpa penambahan bulan itu', 'L2.E5.AMORT_HAK', '(AWAL(L2.E5.SALDO_HAK[o]) + L2.E5.TAMBAH_HAK[o])', '(AWAL(L2.E5.SALDO_HAK[o]))'),
    ('lalu lintas hanya kWh', 'L2.E5.LALIN_PERIODE', 'JUMLAH_t(JUMLAH_c(L2.E5.TERJUAL[t,c]))', 'JUMLAH_c(L2.E5.TERJUAL[t=energi neto terkirim,c])'),
    ('utang kontraktor tanpa PPN', 'L2.E5.UTANG_KONTRAKTOR', ' * (L1.0.SATU + L1.13.TARIF_PPN * L1.13.PORSI_PPN_MASUKAN) * L2.E5.HARI_BAYAR_KONTRAKTOR', ' * L2.E5.HARI_BAYAR_KONTRAKTOR'),
    ('pendapatan tanpa konstruksi', 'L2.E5.IF_PDPT_NETO', ' + L2.E5.PDPT_KONSTRUKSI_C[c]', ''),
    ('henti tanpa henti paksa', 'L3.PRD77.HENTI_TOTAL_PCT', ' + L3.PRD77.HENTI_PAKSA_PCT[s]', ''),
    ('rendemen tanpa pemakaian sendiri', 'L3.PRD77.REND_NETO', 'L1.0.SATU - L3.PRD77.PEMAKAIAN_SENDIRI_PCT[p,s]', 'L1.0.SATU'),
    ('potongan mutu menaikkan harga', 'L3.PRD77.HARGA_BAHAN_EFEKTIF', '(L1.0.SATU - L3.PRD77.POTONGAN_MUTU_PCT[m])', '(L1.0.SATU + L3.PRD77.POTONGAN_MUTU_PCT[m])'),
    ('ambil-atau-bayar atas pemakaian', 'L3.PRD77.TOP_BAHAN_BAKAR', 'L2.E3.BELI_UNIT[m=bahan bakar utama]', 'L2.E3.PAKAI_M[m=bahan bakar utama]'),
    ('deplesi tanpa penghapusan komponen', 'L3.PRD77.DEPLESI_KOMPONEN', ' + L3.PRD77.PENGHAPUSAN_KOMPONEN', ''),
    ('provisi bongkar atas estimasi penuh', 'L3.PRD77.PROVISI_BONGKAR_BULAN', 'L3.PRD77.ESTIMASI_BONGKAR_NK - AWAL(L2.E3.SALDO_PROVISI_LAIN)', 'L3.PRD77.ESTIMASI_BONGKAR_NK'),
    ('akresi bongkar tahunan', 'L3.PRD77.AKRESI_BONGKAR_BULAN', ' / L1.0.BULAN_PER_TAHUN', ''),
    ('pool pemeliharaan mesin memuat bagian bertarif', 'L2.E3.POOL_NILAI', 'L2.E3.POOL_PEML_MESIN_POKOK,', 'L2.E3.POOL_PEML_MESIN,'),
    ('upah langsung pembangkit tanpa porsi bersama', 'L2.E3.UPAH_PRODUK', '(L1.9.BIAYA_SDM[k=LANGSUNG] * L2.E3.PORSI_BERSAMA)', '(L1.9.BIAYA_SDM[k=LANGSUNG])'),
    # revisi 11
    ('batas utang kontraktor tanpa saldo awal', 'L2.E5.UTANG_KONTRAKTOR', 'AWAL(L2.E5.UTANG_KONTRAKTOR[o]) + ', ''),
    ('sisa umur komponen tidak termasuk bulan berjalan', 'L3.PRD77.DEPLESI_KOMPONEN', '/ L3.PRD77.SISA_UMUR_KOMPONEN', '/ (L3.PRD77.SISA_UMUR_KOMPONEN - L1.0.SATU)'),
    ('biaya konversi pembangkit tanpa energi proses', 'L2.E3.BIAYA_KONVERSI', ' + L2.E3.ENERGI[p]', ''),
    ('bahan baca meter menurut satuan ditagih', 'L2.E5.BIAYA_BAHAN_T', 'L2.E5.PAKAI_UNIT[t,m]', 'JUMLAH_c(L2.E5.TAGIH[t,c]) * L2.E5.RESEP_UNIT[t,m]'),
]
reg = {}
for f in ['registry-L1.csv', 'registry-L2-E3.csv', 'registry-L2-E5.csv', 'registry-L2-IF.csv', 'registry-L3-PRD-77.csv']:
    for r in csv.DictReader(open(P + 'paket/' + f, encoding='utf-8')): reg[r['id']] = r['rumus']
w = csv.writer(open(P + 'tertutup/MUTASI.csv', 'w', newline='', encoding='utf-8'))
w.writerow(['nama', 'id', 'lama', 'baru'])
for nama, i, lama, baru in MUT:
    ru = reg[i]
    assert ru.count(lama) == 1, (nama, ru.count(lama))
    rumus.parse(ru.replace(lama, baru, 1))
    w.writerow([nama, i, lama, baru])
print(len(MUT), 'mutasi ditulis; semua lama ada tepat sekali dan rumus hasil terbaca parser')
