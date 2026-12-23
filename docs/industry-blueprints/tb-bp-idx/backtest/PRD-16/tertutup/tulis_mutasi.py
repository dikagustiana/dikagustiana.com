"""Menulis tertutup/MUTASI.csv PRD-16: hanya mutasi yang mengubah angka pada masukan yang ada."""
import csv
M = [
 # kontrak menurut progres
 ('pendapatan progres tanpa dikurangi penagihan', 'L2.E3.PDPT_PROGRES', ' - L2.E3.TERMIN_BULAN[c]', ''),
 ('penagihan kontrak hanya baja struktur', 'L2.E3.TERMIN_BULAN', 'JUMLAH_p(L2.E3.PDPT_NETO[p,c])', 'L2.E3.PDPT_NETO[p=baja struktur fabrikasi,c]'),
 ('aset kontrak mengabaikan liabilitas kontrak awal', 'L2.E3.SALDO_ASET_KONTRAK', ' - AWAL(L2.E3.SALDO_LIAB_KONTRAK[c])', ''),
 ('pendapatan progres tidak masuk pendapatan bersih', 'L2.E3.IF_PDPT_NETO', ' + L2.E3.PDPT_PROGRES[c]', ''),
 ('pendapatan progres masuk dasar piutang dan PPN', 'L2.E3.IF_DASAR_PIUTANG', '(JUMLAH_p(L2.E3.PDPT_NETO[p,c]))', '(JUMLAH_p(L2.E3.PDPT_NETO[p,c]) + L2.E3.PDPT_PROGRES[c])'),
 ('liabilitas kontrak tidak masuk liabilitas modal kerja', 'L2.E3.IF_LIAB_OPS_LAIN', ' + JUMLAH_c(L2.E3.SALDO_LIAB_KONTRAK[c])', ''),
 # rute
 ('produk masuk tahap yang tidak dilalui', 'L2.E3.INPUT_STASIUN', 'JIKA(L2.E3.LEWAT[p,s], L2.E3.INPUT_RANTAI[p,s], L1.0.NOL)', 'L2.E3.INPUT_RANTAI[p,s]'),
 # shift tambahan
 ('shift tambahan tanpa pembulatan ke atas', 'L2.E3.SHIFT_AKTIF', 'BULAT_ATAS(L2.E3.KURANG_JAM[s] / L2.E3.JAM_PER_SHIFT[s])', 'L2.E3.KURANG_JAM[s] / L2.E3.JAM_PER_SHIFT[s]'),
 ('biaya shift tanpa indeks upah', 'L2.E3.BIAYA_SHIFT', ' * L1.1.IDX_UPAH', ''),
 ('biaya shift tidak dibawa ke upah harian', 'L2.E3.IF_UPAH_VARIABEL', ' + JUMLAH_s(L2.E3.BIAYA_SHIFT[s])', ''),
 # upah
 ('borongan memakai ton masuk tahap', 'L2.E3.UPAH_VARIABEL', 'JUMLAH_p(L2.E3.OUTPUT_STASIUN[p,s: L2.E3.BASIS_UPAH=BORONG]) * L2.E3.TARIF_BORONG[s]', 'JUMLAH_p(L2.E3.INPUT_STASIUN[p,s: L2.E3.BASIS_UPAH=BORONG]) * L2.E3.TARIF_BORONG[s]'),
 ('upah harian memakai jam mesin', 'L2.E3.UPAH_VARIABEL', 'JUMLAH_s(L2.E3.JAM_ORANG[s: L2.E3.BASIS_UPAH=JAM])', 'JUMLAH_s(L2.E3.JAM_MESIN[s: L2.E3.BASIS_UPAH=JAM])'),
 ('upah langsung dibagi menurut jam mesin', 'L2.E3.UPAH_PRODUK', 'L2.E3.JAM_ORANG_P[p] / JUMLAH_p(L2.E3.JAM_ORANG_P[p])', 'L2.E3.JAM_MESIN_P[p] / JUMLAH_p(L2.E3.JAM_MESIN_P[p])'),
 # lapis khusus
 ('gas furnace tanpa tambahan billet tertahan', 'L3.PRD16.GAS_EFEKTIF', ' * (L1.0.SATU + L3.PRD16.TUNDA_PCT[p])', ''),
 ('harga daftar tanpa potongan grade kedua', 'L3.PRD16.HARGA_DAFTAR', ' - (L1.0.SATU - L3.PRD16.PORSI_GRADE_A[p]) * L3.PRD16.DISKON_GRADE_B[p]', ''),
 ('harga daftar tanpa premi kanal', 'L3.PRD16.HARGA_DAFTAR', 'L3.PRD16.HARGA_ACUAN[p] + L3.PRD16.PREMI_HARGA[p,c]', 'L3.PRD16.HARGA_ACUAN[p]'),
 ('potongan pendek tanpa porsi', 'L3.PRD16.HARGA_DAFTAR', 'L3.PRD16.PORSI_PENDEK[p] * L3.PRD16.DISKON_PENDEK[p]', 'L3.PRD16.DISKON_PENDEK[p]'),
 ('scale loss menambah rendemen furnace', 'L3.PRD16.REND_FURNACE', 'L1.0.SATU - L3.PRD16.SCALE_LOSS[p]', 'L1.0.SATU + L3.PRD16.SCALE_LOSS[p]'),
 # engine umum
 ('harga bahan tanpa potongan lot', 'L2.E3.HARGA_BAHAN', ' / (L1.0.SATU - L2.E3.REFAKSI_PCT[m])', ''),
 ('pekerjaan ulang tidak mengurangi bahan', 'L2.E3.PAKAI_STD', ' * (L1.0.SATU - L2.E3.REWORK_PCT[p])', ''),
 ('biaya produksi tanpa kredit produk ikutan', 'L2.E3.BIAYA_PROD', ' - L2.E3.KREDIT_IKUTAN[p]', ''),
 ('faktor serap tanpa batas satu', 'L2.E3.FAKTOR_SERAP', 'MIN(L1.0.SATU, L2.E3.UTIL_PENENTU / L2.E3.KAP_NORMAL)', 'L2.E3.UTIL_PENENTU / L2.E3.KAP_NORMAL'),
 ('energi per unit keluar tahap', 'L2.E3.ENERGI', 'L2.E3.INPUT_STASIUN[p,s] * L2.E3.ENERGI_UNIT', 'L2.E3.OUTPUT_STASIUN[p,s] * L2.E3.ENERGI_UNIT'),
 ('bagian mengikuti kegiatan tidak masuk overhead per produk', 'L2.E3.OVH_PRODUK', ' + L2.E3.OVH_GERAK[p]', ''),
 ('target stok bahan memakai bulan berjalan', 'L2.E3.STOK_TARGET', 'BERIKUT(L2.E3.PAKAI_M[m])', 'L2.E3.PAKAI_M[m]'),
 ('susut opname dari volume jual', 'L2.E3.UNIT_HAPUS', 'AWAL(L2.E3.STOK_JADI_UNIT[p])', 'L2.E3.VOL_JUAL_P[p]'),
 ('biaya konversi diserap tanpa energi proses', 'L2.E3.BIAYA_KONVERSI', ' + L2.E3.ENERGI[p]', ''),
]
w = csv.writer(open('/home/claude/backtest/PRD-16/tertutup/MUTASI.csv', 'w', newline='', encoding='utf-8'), lineterminator='\n')
w.writerow(['nama', 'id', 'lama', 'baru']); w.writerows(M)
print(len(M), 'mutasi')
