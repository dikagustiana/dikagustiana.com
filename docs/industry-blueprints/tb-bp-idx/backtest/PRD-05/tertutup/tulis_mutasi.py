"""Menulis tertutup/MUTASI.csv PRD-05: hanya mutasi yang mengubah angka pada masukan yang ada."""
import csv
M = [
 ('bagian mengikuti kegiatan tidak masuk overhead per produk', 'L2.E3.OVH_PRODUK', ' + L2.E3.OVH_GERAK[p]', ''),
 ('tarif listrik memakai jam orang', 'L2.E3.POOL_LISTRIK_GERAK', 'L2.E3.JAM_MESIN_P[p]', 'L2.E3.JAM_ORANG_P[p]'),
 ('bagian mengikuti kegiatan ikut nilai pool', 'L2.E3.POOL_NILAI', 'L2.E3.POOL_PEML_MESIN_POKOK', 'L2.E3.POOL_PEML_MESIN'),
 ('energi per unit keluar tahap', 'L2.E3.ENERGI', 'L2.E3.INPUT_STASIUN[p,s] * L2.E3.ENERGI_UNIT', 'L2.E3.OUTPUT_STASIUN[p,s] * L2.E3.ENERGI_UNIT'),
 ('biaya produksi tanpa kredit produk ikutan', 'L2.E3.BIAYA_PROD', ' - L2.E3.KREDIT_IKUTAN[p]', ''),
 ('harga bahan tanpa susut kadar air', 'L2.E3.HARGA_BAHAN', ' / (L1.0.SATU - L2.E3.REFAKSI_PCT[m])', ''),
 ('upah langsung dibagi menurut jam mesin', 'L2.E3.UPAH_PRODUK', 'L2.E3.JAM_ORANG_P[p] / JUMLAH_p(L2.E3.JAM_ORANG_P[p])', 'L2.E3.JAM_MESIN_P[p] / JUMLAH_p(L2.E3.JAM_MESIN_P[p])'),
 ('beban pokok produk ikutan tidak masuk beban pokok', 'L2.E3.IF_HPP', ' + JUMLAH_b(L2.E3.HPP_IKUTAN[b])', ''),
 ('nilai realisasi neto tanpa biaya olah', 'L2.E3.NRV_IKUTAN', ' * (L1.0.SATU - L2.E3.BIAYA_IKUTAN_PCT[b])', ''),
 ('target stok produk ikutan memakai bulan berjalan', 'L2.E3.STOK_IKUTAN_TARGET', 'BERIKUT(L2.E3.VOL_IKUTAN[b])', 'L2.E3.VOL_IKUTAN[b]'),
 ('fines tidak mengurangi bahan baru', 'L2.E3.PAKAI_STD', ' * (L1.0.SATU - L2.E3.REWORK_PCT[p])', ''),
 ('unit masuk tahap tanpa rendemen hilir', 'L2.E3.INPUT_RANTAI', 'L2.E3.VOL_PROD[p] / PRODUK_HILIR_s(L2.E3.REND_EF[p,s])', 'L2.E3.VOL_PROD[p] / L2.E3.REND_EF[p,s]'),
 ('penjualan produk ikutan tidak masuk pendapatan dan PPN', 'L2.E3.IF_PDPT_SAMPINGAN', 'JUMLAH_b(L2.E3.PDPT_IKUTAN[b])', 'L1.0.NOL * JUMLAH_b(L2.E3.PDPT_IKUTAN[b])'),
 ('faktor serap tanpa batas satu', 'L2.E3.FAKTOR_SERAP', 'MIN(L1.0.SATU, L2.E3.UTIL_PENENTU / L2.E3.KAP_NORMAL)', 'L2.E3.UTIL_PENENTU / L2.E3.KAP_NORMAL'),
 ('borongan memakai ton masuk tahap', 'L2.E3.UPAH_VARIABEL', 'JUMLAH_p(L2.E3.OUTPUT_STASIUN[p,s: L2.E3.BASIS_UPAH=BORONG]) * L2.E3.TARIF_BORONG[s]', 'JUMLAH_p(L2.E3.INPUT_STASIUN[p,s: L2.E3.BASIS_UPAH=BORONG]) * L2.E3.TARIF_BORONG[s]'),
 ('upah harian dan borongan tanpa indeks upah', 'L2.E3.UPAH_VARIABEL', ' * L1.1.IDX_UPAH', ''),
 ('selisih dosing tidak menambah pemakaian', 'L2.E3.PAKAI', ' * (L1.0.SATU + L2.E3.SELISIH_PAKAI[m])', ''),
 ('target stok barang jadi memakai bulan berjalan', 'L2.E3.STOK_JADI_TARGET', 'BERIKUT(L2.E3.VOL_JUAL_P[p])', 'L2.E3.VOL_JUAL_P[p]'),
 ('target stok bahan memakai bulan berjalan', 'L2.E3.STOK_TARGET', 'BERIKUT(L2.E3.PAKAI_M[m])', 'L2.E3.PAKAI_M[m]'),
 ('harga jagung tanpa biaya pengering', 'L3.PRD05.HARGA_JAGUNG_ALL_IN', ' + L3.PRD05.BBM_DRYER * L3.PRD05.HARGA_BBM_DRYER', ''),
 ('potongan refaksi menambah harga jagung', 'L3.PRD05.HARGA_JAGUNG_ALL_IN', ' - L3.PRD05.REFAKSI_RP', ' + L3.PRD05.REFAKSI_RP'),
 ('rendemen giling tanpa porsi debu', 'L3.PRD05.REND_GILING', ' - L3.PRD05.KOEF_DEBU[p]', ''),
 ('rendemen kemas tanpa kelebihan berat', 'L3.PRD05.REND_KEMAS', ' / (L1.0.SATU + L3.PRD05.OVERWEIGHT[p])', ''),
 ('rendemen pelet memakai fines bukan shrink', 'L3.PRD05.REND_PELET', 'L3.PRD05.SHRINK[p]', 'L3.PRD05.FINES[p]'),
 ('biaya konversi diserap tanpa energi proses', 'L2.E3.BIAYA_KONVERSI', ' + L2.E3.ENERGI[p]', ''),
]
w = csv.writer(open('/home/claude/backtest/PRD-05/tertutup/MUTASI.csv', 'w', newline='', encoding='utf-8'), lineterminator='\n')
w.writerow(['nama', 'id', 'lama', 'baru']); w.writerows(M)
print(len(M), 'mutasi')
