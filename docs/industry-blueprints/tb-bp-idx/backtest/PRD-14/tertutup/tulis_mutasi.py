"""Menulis tertutup/MUTASI.csv PRD-14: hanya mutasi yang mengubah angka pada masukan yang ada."""
import csv
M = [
 ('bagian mengikuti kegiatan tidak masuk overhead per produk', 'L2.E3.OVH_PRODUK', ' + L2.E3.OVH_GERAK[p]', ''),
 ('tarif listrik memakai jam orang', 'L2.E3.POOL_LISTRIK_GERAK', 'L2.E3.JAM_MESIN_P[p]', 'L2.E3.JAM_ORANG_P[p]'),
 ('energi per unit keluar tahap', 'L2.E3.ENERGI', 'L2.E3.INPUT_STASIUN[p,s] * L2.E3.ENERGI_UNIT', 'L2.E3.OUTPUT_STASIUN[p,s] * L2.E3.ENERGI_UNIT'),
 ('biaya produksi tanpa kredit produk ikutan', 'L2.E3.BIAYA_PROD', ' - L2.E3.KREDIT_IKUTAN[p]', ''),
 ('harga bahan tanpa refraksi', 'L2.E3.HARGA_BAHAN', ' / (L1.0.SATU - L2.E3.REFAKSI_PCT[m])', ''),
 ('upah langsung dibagi menurut jam mesin', 'L2.E3.UPAH_PRODUK', 'L2.E3.JAM_ORANG_P[p] / JUMLAH_p(L2.E3.JAM_ORANG_P[p])', 'L2.E3.JAM_MESIN_P[p] / JUMLAH_p(L2.E3.JAM_MESIN_P[p])'),
 ('beban pokok produk ikutan tidak masuk beban pokok', 'L2.E3.IF_HPP', ' + JUMLAH_b(L2.E3.HPP_IKUTAN[b])', ''),
 ('nilai realisasi neto tanpa biaya olah', 'L2.E3.NRV_IKUTAN', ' * (L1.0.SATU - L2.E3.BIAYA_IKUTAN_PCT[b])', ''),
 ('target stok produk ikutan memakai bulan berjalan', 'L2.E3.STOK_IKUTAN_TARGET', 'BERIKUT(L2.E3.VOL_IKUTAN[b])', 'L2.E3.VOL_IKUTAN[b]'),
 ('unit masuk tahap tanpa rendemen hilir', 'L2.E3.INPUT_RANTAI', 'L2.E3.VOL_PROD[p] / PRODUK_HILIR_s(L2.E3.REND_EF[p,s])', 'L2.E3.VOL_PROD[p] / L2.E3.REND_EF[p,s]'),
 ('penjualan produk ikutan tidak masuk pendapatan dan PPN', 'L2.E3.IF_PDPT_SAMPINGAN', 'JUMLAH_b(L2.E3.PDPT_IKUTAN[b])', 'L1.0.NOL * JUMLAH_b(L2.E3.PDPT_IKUTAN[b])'),
 ('faktor serap tanpa batas satu', 'L2.E3.FAKTOR_SERAP', 'MIN(L1.0.SATU, L2.E3.UTIL_PENENTU / L2.E3.KAP_NORMAL)', 'L2.E3.UTIL_PENENTU / L2.E3.KAP_NORMAL'),
 ('borongan memakai unit masuk tahap', 'L2.E3.UPAH_VARIABEL', 'JUMLAH_s(JUMLAH_p(L2.E3.OUTPUT_STASIUN[p,s: L2.E3.BASIS_UPAH=BORONG]) * L2.E3.TARIF_BORONG[s])', 'JUMLAH_s(JUMLAH_p(L2.E3.INPUT_STASIUN[p,s: L2.E3.BASIS_UPAH=BORONG]) * L2.E3.TARIF_BORONG[s])'),
 ('tarif borongan per produk diabaikan', 'L2.E3.UPAH_VARIABEL', ' + JUMLAH_s(JUMLAH_p(L2.E3.OUTPUT_STASIUN[p,s: L2.E3.BASIS_UPAH=BORONG] * L2.E3.TARIF_BORONG_SELISIH[p,s]))', ''),
 ('upah harian dan borongan tanpa indeks upah', 'L2.E3.UPAH_VARIABEL', ' * L1.1.IDX_UPAH', ''),
 ('biaya shift tanpa indeks upah', 'L2.E3.BIAYA_SHIFT', ' * L1.1.IDX_UPAH', ''),
 ('shift tambahan tanpa pembulatan ke atas', 'L2.E3.SHIFT_AKTIF', 'BULAT_ATAS(L2.E3.KURANG_JAM[s] / L2.E3.JAM_PER_SHIFT[s])', 'L2.E3.KURANG_JAM[s] / L2.E3.JAM_PER_SHIFT[s]'),
 ('biaya shift tidak diteruskan ke upah lapis umum', 'L2.E3.IF_UPAH_VARIABEL', ' + JUMLAH_s(L2.E3.BIAYA_SHIFT[s])', ''),
 ('produk mengalir di tahap yang tidak dilaluinya', 'L2.E3.INPUT_STASIUN', 'JIKA(L2.E3.LEWAT[p,s], L2.E3.INPUT_RANTAI[p,s], L1.0.NOL)', 'L2.E3.INPUT_RANTAI[p,s]'),
 ('resep per unit masuk memakai volume produksi', 'L2.E3.PAKAI_STD', 'L2.E3.INPUT_UNIT[p] * L2.E3.RESEP_MASUK[p,m]', 'L2.E3.VOL_PROD[p] * L2.E3.RESEP_MASUK[p,m]'),
 ('faktor klinker tanpa aditif', 'L3.PRD14.FAKTOR_KLINKER', ' - L3.PRD14.PORSI_ADITIF[p]', ''),
 ('klinker beli per ton tanpa porsi beli', 'L3.PRD14.KLINKER_BELI_TON', ' * L3.PRD14.PORSI_KLINKER_BELI[p]', ''),
 ('batubara per ton klinker, bukan per ton umpan', 'L3.PRD14.BATUBARA_UMPAN', ' * L3.PRD14.REND_KLINKER_FISIK[p]', ''),
 ('kantong per ton tanpa kantong pecah', 'L3.PRD14.KANTONG_RESEP', ' * (L1.0.SATU + L3.PRD14.PECAH_PCT[p])', ''),
 ('rendemen cetak tanpa porsi reject dijual', 'L3.PRD14.REND_CETAK', ' - L3.PRD14.KOEF_REJECT[p]', ''),
 ('jam autoklaf tanpa jam per siklus', 'L3.PRD14.JAM_AUTOKLAF', ' * L3.PRD14.JAM_SIKLUS', ''),
 ('biaya konversi diserap tanpa energi proses', 'L2.E3.BIAYA_KONVERSI', ' + L2.E3.ENERGI[p]', ''),
]
w = csv.writer(open('/home/claude/backtest/PRD-14/tertutup/MUTASI.csv', 'w', newline='', encoding='utf-8'), lineterminator='\n')
w.writerow(['nama', 'id', 'lama', 'baru']); w.writerows(M)
print(len(M), 'mutasi')
