"""Menulis tertutup/MUTASI.csv PRD-45: hanya mutasi yang mengubah angka pada masukan yang ada."""
import csv
M = [
 ('bagian mengikuti kegiatan tidak masuk overhead per produk', 'L2.E3.OVH_PRODUK', ' + L2.E3.OVH_GERAK[p]', ''),
 ('tarif listrik memakai jam orang', 'L2.E3.POOL_LISTRIK_GERAK', 'L2.E3.JAM_MESIN_P[p]', 'L2.E3.JAM_ORANG_P[p]'),
 ('energi per unit keluar tahap', 'L2.E3.ENERGI', 'L2.E3.INPUT_STASIUN[p,s] * L2.E3.ENERGI_UNIT', 'L2.E3.OUTPUT_STASIUN[p,s] * L2.E3.ENERGI_UNIT'),
 ('biaya produksi tanpa kredit produk ikutan', 'L2.E3.BIAYA_PROD', ' - L2.E3.KREDIT_IKUTAN[p]', ''),
 ('upah langsung dibagi menurut jam mesin', 'L2.E3.UPAH_PRODUK', 'L2.E3.JAM_ORANG_P[p] / JUMLAH_p(L2.E3.JAM_ORANG_P[p])', 'L2.E3.JAM_MESIN_P[p] / JUMLAH_p(L2.E3.JAM_MESIN_P[p])'),
 ('beban pokok produk ikutan tidak masuk beban pokok', 'L2.E3.IF_HPP', ' + JUMLAH_b(L2.E3.HPP_IKUTAN[b])', ''),
 ('target stok produk ikutan memakai bulan berjalan', 'L2.E3.STOK_IKUTAN_TARGET', 'BERIKUT(L2.E3.VOL_IKUTAN[b])', 'L2.E3.VOL_IKUTAN[b]'),
 ('unit masuk tahap tanpa rendemen hilir', 'L2.E3.INPUT_RANTAI', 'L2.E3.VOL_PROD[p] / PRODUK_HILIR_s(L2.E3.REND_EF[p,s])', 'L2.E3.VOL_PROD[p] / L2.E3.REND_EF[p,s]'),
 ('faktor serap tanpa batas satu', 'L2.E3.FAKTOR_SERAP', 'MIN(L1.0.SATU, L2.E3.UTIL_PENENTU / L2.E3.KAP_NORMAL)', 'L2.E3.UTIL_PENENTU / L2.E3.KAP_NORMAL'),
 ('upah harian dan borongan tanpa indeks upah', 'L2.E3.UPAH_VARIABEL', ' * L1.1.IDX_UPAH', ''),
 ('target stok barang jadi memakai bulan berjalan', 'L2.E3.STOK_JADI_TARGET', 'BERIKUT(L2.E3.VOL_JUAL_P[p])', 'L2.E3.VOL_JUAL_P[p]'),
 ('shift tambahan tanpa pembulatan ke atas', 'L2.E3.SHIFT_AKTIF', 'BULAT_ATAS(L2.E3.KURANG_JAM[s] / L2.E3.JAM_PER_SHIFT[s])', 'L2.E3.KURANG_JAM[s] / L2.E3.JAM_PER_SHIFT[s]'),
 ('biaya shift tidak diteruskan ke upah lapis umum', 'L2.E3.IF_UPAH_VARIABEL', ' + JUMLAH_s(L2.E3.BIAYA_SHIFT[s])', ''),
 ('utilisasi memakai jam termasuk shift tambahan', 'L2.E3.UTILISASI', 'L2.E3.JAM_MESIN[s] / L2.E3.JAM_TERSEDIA[s]', 'L2.E3.JAM_MESIN[s] / L2.E3.JAM_EFEKTIF[s]'),
 ('royalti tidak masuk beban pokok', 'L2.E3.IF_HPP', ' + L2.E3.BEBAN_ROYALTI', ''),
 ('deplesi tidak mengurangi saldo properti tambang', 'L2.E3.SALDO_ASET_LAIN', ' - L2.E3.DEPLESI_ASET_LAIN', ''),
 ('provisi reklamasi tanpa akresi', 'L2.E3.SALDO_PROVISI_LAIN', ' + L2.E3.AKRESI_LAIN', ''),
 ('akresi tidak masuk beban keuangan', 'L2.E3.IF_BEBAN_KEUANGAN', 'L2.E3.AKRESI_LAIN', 'L1.0.NOL'),
 ('deplesi tidak masuk penyusutan total', 'L2.E3.IF_PENY_LAIN', 'L2.E3.DEPLESI_ASET_LAIN', 'L1.0.NOL'),
 ('pengeluaran properti tambang tanpa PPN masukan', 'L2.E3.IF_DASAR_PPN_MASUKAN', 'L2.E3.IF_CAPEX_LAIN', 'L1.0.NOL'),
 ('tarif deplesi tanpa pengeluaran bulan berjalan', 'L3.PRD45.TARIF_DEPLESI', ' + L2.E3.CAPEX_ASET_LAIN', ''),
 ('deplesi atas ton masuk penggalian', 'L3.PRD45.DEPLESI_BULAN', 'L2.E3.OUTPUT_STASIUN[p,s=penggalian dan grade control]', 'L2.E3.INPUT_STASIUN[p,s=penggalian dan grade control]'),
 ('beban reklamasi per ton tanpa pengurang saldo provisi', 'L3.PRD45.TUTUP_TON', ' - AWAL(L2.E3.SALDO_PROVISI_LAIN)', ''),
 ('harga daftar tanpa penyesuaian kanal', 'L3.PRD45.HARGA_DAFTAR', ' * (L1.0.SATU + L3.PRD45.PREMI_KANAL[p,c])', ''),
 ('biaya pengupasan tanpa eskalasi BBM', 'L3.PRD45.OB_TON', ' * (L1.0.SATU + L3.PRD45.ESKALASI_BBM)', ''),
 ('biaya konversi diserap tanpa energi proses', 'L2.E3.BIAYA_KONVERSI', ' + L2.E3.ENERGI[p]', ''),
]
w = csv.writer(open('/home/claude/backtest/PRD-45/tertutup/MUTASI.csv', 'w', newline='', encoding='utf-8'), lineterminator='\n')
w.writerow(['nama', 'id', 'lama', 'baru']); w.writerows(M)
print(len(M), 'mutasi')
