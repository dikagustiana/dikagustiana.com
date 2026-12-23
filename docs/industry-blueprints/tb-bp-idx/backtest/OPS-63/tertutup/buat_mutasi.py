"""Menulis MUTASI.csv. Tiap 'lama' diperiksa sebagai potongan persis kolom rumus baris id itu."""
import csv, glob
D = '/home/claude/backtest/OPS-63/'
reg = {r['id']: r for f in glob.glob(D + 'paket/registry-*.csv') for r in csv.DictReader(open(f, encoding='utf-8'))}
E, S, X = 'L2.E8.', 'L2.E7.', 'L3.OPS63.'; SDM = 'L1.9.BIAYA_SDM[k=LANGSUNG]'
M = [
 ('perangkat keras diakui bruto juga untuk porsi agen', X + 'HARGA_EFEKTIF_HW', ' - (L1.0.SATU - L3.OPS63.PRINSIPAL_HW) * L3.OPS63.HARGA_BELI_HW', ''),
 ('lisensi porsi agen ikut dibeli lewat persediaan', X + 'RESEP_LIS', X + 'PRINSIPAL_LIS', 'L1.0.SATU'),
 ('jam yang ditolak tetap ditagih', E + 'VOL_JUAL', ' - L2.E8.TOLAK_UNIT[p,c]', ''),
 ('jam tanpa tagihan tidak ikut dikerjakan', E + 'VOL_KERJA_P', ' + L2.E8.VOL_BOCOR_P[p]', ''),
 ('potongan SLA dihitung sebelum diskon', E + 'POTONGAN_SLA', '(L2.E8.PDPT_KOTOR[p,c] - L2.E8.DISKON[p,c])', 'L2.E8.PDPT_KOTOR[p,c]'),
 ('dasar tagihan lupa mengurangkan pendapatan dari uang muka', E + 'TAGIHAN', ' - L2.E8.DIAKUI_DARI_MUKA[c]', ''),
 ('penjualan internal tetap menjadi dasar piutang', E + 'IF_DASAR_PIUTANG', ' * (L1.0.SATU - L2.E8.PORSI_INTERNAL[c])', ''),
 ('jam menunggu klien tidak memakan kapasitas', E + 'JAM_NONTAGIH', ' + L2.E8.JAM_TUNGGU[r]', ''),
 ('pengerjaan ulang tidak menambah pemakaian perangkat', E + 'PAKAI', ' * (L1.0.SATU + L2.E8.ULANG_PCT[p])', ''),
 ('biaya perjalanan tanpa indeks inflasi', E + 'BIAYA_DINAS', ' * L1.1.IDX_INFL', ''),
 ('upah langsung konsultan tanpa porsi biaya bersama', E + 'TERSERAP_UPAH', f'({SDM} * L2.E8.PORSI_BERSAMA)', SDM),
 ('faktor serap konsultan tanpa batas atas 1', E + 'FAKTOR_SERAP', 'MIN(L1.0.SATU, L2.E8.UTIL_PENENTU / L2.E8.KAP_NORMAL)', 'L2.E8.UTIL_PENENTU / L2.E8.KAP_NORMAL'),
 ('kapitalisasi pengembangan tanpa gaji staf', E + 'KAPITAL_PENGEMBANGAN', ' + L2.E8.KAPITAL_STAF', ''),
 ('amortisasi pengembangan tidak masuk beban pokok', E + 'IF_HPP', ' + L2.E8.AMORT_PENGEMBANGAN', ''),
 ('kapitalisasi SDM tidak langsung tanpa porsi biaya bersama', E + 'KAPITAL_SDM_TL', ' * L2.E8.PORSI_BERSAMA', ''),
 ('saldo pembuka pengembangan diamortisasi walau sisa masa kosong', E + 'PENGEMBANGAN_AWAL_LEPAS', 'L2.E8.SISA_MASA_PENGEMBANGAN, L1.0.NOL)', 'L2.E8.SISA_MASA_PENGEMBANGAN, AWAL(L2.E8.SALDO_PENGEMBANGAN) / L2.E8.MASA_AMORT_PENGEMBANGAN)'),
 ('utang gaji langsung dicatat lagi di liabilitas engine', E + 'IF_LIAB_OPS_LAIN', 'JUMLAH_c(L2.E8.PDPT_MUKA[c])', 'JUMLAH_c(L2.E8.PDPT_MUKA[c]) + L1.9.UTANG_GAJI[k=LANGSUNG]'),
 ('uang muka konsultasi tidak masuk dasar PPN', E + 'IF_DASAR_PPN', ' + L2.E8.UM_KONTRAK_TERIMA[c]', ''),
 ('perjalanan untuk pekerjaan tanpa tagihan ikut ditagih ulang', E + 'PDPT_TAGIH_DINAS', ' * JIKA(L2.E8.VOL_KERJA_P[p], L2.E8.VOL_JUAL_P[p] / L2.E8.VOL_KERJA_P[p], L1.0.NOL)', ''),
 ('barang terjual dinilai harga beli bulan itu', E + 'BIAYA_BAHAN', 'L2.E8.HARGA_RATA[m]', 'L2.E8.HARGA_BAHAN[m]'),
 ('nilai kontrak langsung diabaikan dan memakai anggaran', S + 'NILAI_KONTRAK_AWAL', ', L2.E7.NILAI_KONTRAK_LANGSUNG[r])', ', L2.E7.NILAI_RAB[r])'),
 ('penjualan internal tidak dieliminasi dari beban pokok', 'L1.15.HPP', ' - L2.IF.PDPT_INTERNAL', ''),
 ('utang usaha tanpa pengurangan pembelian internal', 'L1.14.UTANG_BAHAN', ' - L2.IF.PDPT_INTERNAL', ''),
 ('PPN masukan atas pembelian internal ikut dikreditkan', 'L1.13.PPN_MASUKAN', ' - L2.IF.PDPT_INTERNAL', ''),
 ('VO belum tertulis dianggap sah seluruhnya', S + 'NILAI_VO_SAH', ' * L2.E7.VO_SAH_PCT[r]', ''),
 ('VO dinilai harga kontrak bukan harga VO yang diisi', S + 'HARGA_VO_EFEKTIF', 'L2.E7.HARGA_KONTRAK[r,i], L2.E7.HARGA_VO[r,i])', 'L2.E7.HARGA_KONTRAK[r,i], L2.E7.HARGA_KONTRAK[r,i])'),
 ('jam orang proyek tidak dikurangi porsi subkon', S + 'JAM_ORANG', ' * (L1.0.SATU - L2.E7.PORSI_SUBKON[r,i])', ''),
 ('utilisasi lingkungan proyek memuat jam yang disewa', S + 'JAM_SENDIRI', ' * (L1.0.SATU - L2.E7.PORSI_SEWA[s])', ''),
 ('sisa overhead proyek tidak dikurangi progres', S + 'SISA_OVH', ' * (L1.0.SATU - L2.E7.PROGRES_KUM[r])', ''),
 ('overhead keterlambatan tidak masuk biaya kontrak', S + 'BIAYA_KONTRAK', ' + L2.E7.OVH_TUNDA[r]', ''),
 ('upah langsung proyek tanpa porsi biaya bersama', S + 'UPAH_PROYEK', f'({SDM} * L2.E7.PORSI_BERSAMA)', SDM),
 ('dasar PPN proyek tanpa uang muka diterima', S + 'IF_DASAR_PPN', 'L2.E7.UM_DITERIMA[r: L2.E7.PEMILIK=c] + ', ''),
 ('bagian mengikuti kegiatan tidak masuk overhead proyek', S + 'OVH_PROYEK', ' + L2.E7.OVH_GERAK[r]', ''),
 # revisi 11
 ('tenaga langsung masuk beban menganggur walau ada jam orang', S + 'SDM_TANPA_JAM', 'L1.9.BIAYA_SDM[k=LANGSUNG] * L2.E7.PORSI_BERSAMA, L1.0.NOL)', 'L1.9.BIAYA_SDM[k=LANGSUNG] * L2.E7.PORSI_BERSAMA, L1.9.BIAYA_SDM[k=LANGSUNG] * L2.E7.PORSI_BERSAMA)'),
]
w = csv.writer(open(D + 'tertutup/MUTASI.csv', 'w', encoding='utf-8', newline=''), lineterminator='\n'); w.writerow(['nama', 'id', 'lama', 'baru'])
for m in M: assert reg[m[1]]['rumus'].count(m[2]) == 1, (m, reg[m[1]]['rumus']); w.writerow(m)
print(len(M), 'mutasi')
