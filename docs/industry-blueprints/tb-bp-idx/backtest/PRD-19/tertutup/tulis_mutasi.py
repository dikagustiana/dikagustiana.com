"""Menulis tertutup/MUTASI.csv PRD-19: hanya mutasi yang mengubah angka pada masukan yang ada."""
import csv
M = [
 ('bagian mengikuti kegiatan tidak masuk overhead per produk', 'L2.E3.OVH_PRODUK', ' + L2.E3.OVH_GERAK[p]', ''),
 ('bagian mengikuti kegiatan ikut nilai pool', 'L2.E3.POOL_NILAI', 'L2.E3.POOL_PEML_MESIN_POKOK', 'L2.E3.POOL_PEML_MESIN'),
 ('biaya produksi tanpa kredit afal', 'L2.E3.BIAYA_PROD', ' - L2.E3.KREDIT_IKUTAN[p]', ''),
 ('harga bahan tanpa potongan lot', 'L2.E3.HARGA_BAHAN', ' / (L1.0.SATU - L2.E3.REFAKSI_PCT[m])', ''),
 ('upah langsung dibagi menurut jam mesin', 'L2.E3.UPAH_PRODUK', 'L2.E3.JAM_ORANG_P[p] / JUMLAH_p(L2.E3.JAM_ORANG_P[p])', 'L2.E3.JAM_MESIN_P[p] / JUMLAH_p(L2.E3.JAM_MESIN_P[p])'),
 ('beban pokok afal tidak masuk beban pokok', 'L2.E3.IF_HPP', ' + JUMLAH_b(L2.E3.HPP_IKUTAN[b])', ''),
 ('nilai realisasi neto afal tanpa biaya olah', 'L2.E3.NRV_IKUTAN', ' * (L1.0.SATU - L2.E3.BIAYA_IKUTAN_PCT[b])', ''),
 ('target stok afal memakai bulan berjalan', 'L2.E3.STOK_IKUTAN_TARGET', 'BERIKUT(L2.E3.VOL_IKUTAN[b])', 'L2.E3.VOL_IKUTAN[b]'),
 ('ton masuk tahap tanpa rendemen hilir', 'L2.E3.INPUT_RANTAI', 'L2.E3.VOL_PROD[p] / PRODUK_HILIR_s(L2.E3.REND_EF[p,s])', 'L2.E3.VOL_PROD[p] / L2.E3.REND_EF[p,s]'),
 ('penjualan afal tidak masuk pendapatan dan PPN', 'L2.E3.IF_PDPT_SAMPINGAN', 'JUMLAH_b(L2.E3.PDPT_IKUTAN[b])', 'L1.0.NOL * JUMLAH_b(L2.E3.PDPT_IKUTAN[b])'),
 ('faktor serap tanpa batas satu', 'L2.E3.FAKTOR_SERAP', 'MIN(L1.0.SATU, L2.E3.UTIL_PENENTU / L2.E3.KAP_NORMAL)', 'L2.E3.UTIL_PENENTU / L2.E3.KAP_NORMAL'),
 ('upah harian tanpa indeks upah', 'L2.E3.UPAH_VARIABEL', ' * L1.1.IDX_UPAH', ''),
 ('target stok bahan memakai bulan berjalan', 'L2.E3.STOK_TARGET', 'BERIKUT(L2.E3.PAKAI_M[m])', 'L2.E3.PAKAI_M[m]'),
 ('shift tambahan tanpa pembulatan ke atas', 'L2.E3.SHIFT_AKTIF', 'BULAT_ATAS(L2.E3.KURANG_JAM[s] / L2.E3.JAM_PER_SHIFT[s])', 'L2.E3.KURANG_JAM[s] / L2.E3.JAM_PER_SHIFT[s]'),
 ('biaya shift tidak diteruskan ke upah lapis umum', 'L2.E3.IF_UPAH_VARIABEL', ' + JUMLAH_s(L2.E3.BIAYA_SHIFT[s])', ''),
 ('utilisasi memakai jam termasuk shift tambahan', 'L2.E3.UTILISASI', 'L2.E3.JAM_MESIN[s] / L2.E3.JAM_TERSEDIA[s]', 'L2.E3.JAM_MESIN[s] / L2.E3.JAM_EFEKTIF[s]'),
 ('broke tidak mengurangi pemakaian bahan', 'L2.E3.PAKAI_STD', ' * (L1.0.SATU - L2.E3.REWORK_PCT[p])', ''),
 ('input produksi nol bila tahap pertama tidak dilalui', 'L2.E3.INPUT_UNIT', 'PERTAMA_s(L2.E3.INPUT_RANTAI[p,s])', 'PERTAMA_s(L2.E3.INPUT_STASIUN[p,s])'),
 ('tahap tidak dilalui tetap menerima ton masuk', 'L2.E3.INPUT_STASIUN', 'JIKA(L2.E3.LEWAT[p,s], L2.E3.INPUT_RANTAI[p,s], L1.0.NOL)', 'L2.E3.INPUT_RANTAI[p,s]'),
 ('rendemen stock tanpa kadar sampah', 'L3.PRD19.REND_STOCK', ' * (L1.0.SATU - L3.PRD19.SAMPAH_PCT[p])', ''),
 ('kapasitas mesin kertas tanpa faktor konversi', 'L3.PRD19.TON_JAM', ' * L3.PRD19.FAKTOR_KAP[p]', ''),
 ('bahan bakar boiler tanpa susut uap', 'L3.PRD19.BBM_TON', 'L3.PRD19.UAP_TON[p] / (L3.PRD19.RASIO_UAP * (L1.0.SATU - L3.PRD19.SUSUT_UAP))', 'L3.PRD19.UAP_TON[p] / L3.PRD19.RASIO_UAP'),
 ('kertas per pcs tanpa take-up', 'L3.PRD19.KG_KERTAS_PCS', ' * L3.PRD19.TAKE_UP[p]', ''),
 ('harga daftar tanpa bauran mutu', 'L3.PRD19.HARGA_DAFTAR', ' * (L1.0.SATU - (L1.0.SATU - L3.PRD19.PORSI_GRADE_A[p]) * L3.PRD19.DISKON_GRADE_B[p])', ''),
 ('biaya konversi diserap tanpa energi proses', 'L2.E3.BIAYA_KONVERSI', ' + L2.E3.ENERGI[p]', ''),
]
w = csv.writer(open('/home/claude/backtest/PRD-19/tertutup/MUTASI.csv', 'w', newline='', encoding='utf-8'), lineterminator='\n')
w.writerow(['nama', 'id', 'lama', 'baru']); w.writerows(M)
print(len(M), 'mutasi')
