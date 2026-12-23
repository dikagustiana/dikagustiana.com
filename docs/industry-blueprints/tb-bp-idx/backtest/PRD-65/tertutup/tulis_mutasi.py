"""Menulis tertutup/MUTASI.csv PRD-65: hanya mutasi yang mengubah angka pada masukan yang ada."""
import csv
M = [
 ('bagian mengikuti kegiatan tidak masuk overhead per produk', 'L2.E3.OVH_PRODUK', ' + L2.E3.OVH_GERAK[p]', ''),
 ('tarif listrik memakai jam orang', 'L2.E3.POOL_LISTRIK_GERAK', 'L2.E3.JAM_MESIN_P[p]', 'L2.E3.JAM_ORANG_P[p]'),
 ('energi per unit keluar tahap', 'L2.E3.ENERGI', 'L2.E3.INPUT_STASIUN[p,s] * L2.E3.ENERGI_UNIT', 'L2.E3.OUTPUT_STASIUN[p,s] * L2.E3.ENERGI_UNIT'),
 ('biaya produksi tanpa kredit produk ikutan', 'L2.E3.BIAYA_PROD', ' - L2.E3.KREDIT_IKUTAN[p]', ''),
 ('harga bahan tanpa bea dan angkut', 'L2.E3.HARGA_BAHAN', ' / (L1.0.SATU - L2.E3.REFAKSI_PCT[m])', ''),
 ('harga impor tanpa kurs', 'L2.E3.HARGA_BAHAN', 'L2.E3.HARGA_USD[m] * L1.1.KURS', 'L2.E3.HARGA_USD[m]'),
 ('upah langsung dibagi menurut jam mesin', 'L2.E3.UPAH_PRODUK', 'L2.E3.JAM_ORANG_P[p] / JUMLAH_p(L2.E3.JAM_ORANG_P[p])', 'L2.E3.JAM_MESIN_P[p] / JUMLAH_p(L2.E3.JAM_MESIN_P[p])'),
 ('cukai lunas saat keluar tidak masuk beban pokok', 'L2.E3.IF_HPP', ' + L2.E3.BEBAN_CUKAI_KELUAR[p] + L2.E3.BEBAN_CUKAI_HAPUS[p])', ' + L2.E3.BEBAN_CUKAI_HAPUS[p])'),
 ('faktor serap tanpa batas satu', 'L2.E3.FAKTOR_SERAP', 'MIN(L1.0.SATU, L2.E3.UTIL_PENENTU / L2.E3.KAP_NORMAL)', 'L2.E3.UTIL_PENENTU / L2.E3.KAP_NORMAL'),
 ('target stok barang jadi memakai bulan berjalan', 'L2.E3.STOK_JADI_TARGET', 'BERIKUT(L2.E3.VOL_JUAL_P[p])', 'L2.E3.VOL_JUAL_P[p]'),
 ('target stok bahan memakai bulan berjalan', 'L2.E3.STOK_TARGET', 'BERIKUT(L2.E3.PAKAI_M[m])', 'L2.E3.PAKAI_M[m]'),
 ('pita terpakai tanpa pita rusak', 'L2.E3.PITA_PAKAI_UNIT', ' * (L1.0.SATU + L2.E3.PUNGUT_RUSAK_PCT[p])', ''),
 ('target stok pita memakai bulan berjalan', 'L2.E3.PITA_TARGET_UNIT', 'BERIKUT(L2.E3.PITA_PAKAI_UNIT[p])', 'L2.E3.PITA_PAKAI_UNIT[p]'),
 ('cukai barang musnah tanpa refund', 'L2.E3.BEBAN_CUKAI_HAPUS', ' * (L1.0.SATU - L2.E3.PUNGUT_REFUND_PCT[p])', ''),
 ('utang cukai tanpa porsi ditunda', 'L2.E3.UTANG_CUKAI', ' * L2.E3.PUNGUT_TUNDA_PCT[p]', ''),
 ('biaya jaminan cukai tahunan tidak dibagi dua belas', 'L2.E3.BEBAN_JAMINAN_CUKAI', ' / L1.0.BULAN_PER_TAHUN', ''),
 ('cadangan NRV tanpa cukai melekat', 'L2.E3.CAD_TARGET', ' + L2.E3.RATA_JADI_PUNGUT[p]', ''),
 ('penyusutan kemasan memakai kemasan kembali', 'L2.E3.KEM_PENY', 'L2.E3.KEM_KELUAR[q] * L2.E3.KEM_HARGA[q]', 'L2.E3.KEM_KEMBALI[q] * L2.E3.KEM_HARGA[q]'),
 ('kemasan hilang dihitung dari kemasan keluar', 'L2.E3.KEM_HILANG', 'AWAL(L2.E3.KEM_PASAR[q])', 'L2.E3.KEM_KELUAR[q]'),
 ('jaminan tidak berkurang oleh kemasan hilang', 'L2.E3.SALDO_JAMINAN', ' - L2.E3.KEM_HILANG[q]) * L2.E3.KEM_JAMINAN_UNIT[q]', ') * L2.E3.KEM_JAMINAN_UNIT[q]'),
 ('jaminan hangus tidak menjadi pendapatan', 'L2.E3.IF_PL_LAIN', 'JUMLAH_q(L2.E3.JAMINAN_HANGUS[q])', 'L1.0.NOL * JUMLAH_q(L2.E3.JAMINAN_HANGUS[q])'),
 ('upah harian tanpa indeks upah', 'L2.E3.UPAH_VARIABEL', ' * L1.1.IDX_UPAH', ''),
 ('retur dari pendapatan kotor sebelum potongan', 'L2.E3.RETUR', '(L2.E3.PDPT_KOTOR[p,c] - L2.E3.DISKON[p,c]) * ', 'L2.E3.PDPT_KOTOR[p,c] * '),
 ('tarif cukai per liter tanpa isi liter', 'L3.PRD65.CUKAI_BOTOL', 'L3.PRD65.TARIF_LITER[p] * L3.PRD65.ISI_LITER[p]', 'L3.PRD65.TARIF_LITER[p]'),
 ('rendemen pematangan tanpa susut penguapan', 'L3.PRD65.REND_PEMATANGAN', ' - L3.PRD65.SUSUT_PENGUAPAN[p]', ''),
 ('hari barang dalam proses tanpa hari siap botol', 'L3.PRD65.HARI_BDP_TOTAL', ' + L3.PRD65.HARI_SIAP_BOTOL[p]', ''),
 ('porsi buah tanpa dikurangi porsi malt', 'L3.PRD65.KOMPOSISI_BUAH', ' - L3.PRD65.KOMPOSISI_MALT[p]', ''),
 ('kemasan keluar mengikuti produksi', 'L3.PRD65.KEMASAN_KELUAR', 'L2.E3.VOL_JUAL_P[p]', 'L2.E3.VOL_PROD[p]'),
 ('biaya konversi diserap tanpa energi proses', 'L2.E3.BIAYA_KONVERSI', ' + L2.E3.ENERGI[p]', ''),
]
w = csv.writer(open('/home/claude/backtest/PRD-65/tertutup/MUTASI.csv', 'w', newline='', encoding='utf-8'), lineterminator='\n')
w.writerow(['nama', 'id', 'lama', 'baru']); w.writerows(M)
print(len(M), 'mutasi')
