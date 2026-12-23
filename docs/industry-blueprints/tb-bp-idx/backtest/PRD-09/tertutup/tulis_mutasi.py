"""Menulis tertutup/MUTASI.csv PRD-09 (format PRD-01: nama,id,lama,baru)."""
import csv
M = [
 ('upah harian dan borongan kebun tanpa indeks upah', 'L2.E4.UPAH_VARIABEL', ' * L1.1.IDX_UPAH', ''),
 ('tarif borongan kebun tanpa premi janjang', 'L3.PRD09.TARIF_UPAH_POKOK', 'L3.PRD09.BORONG_RAWAT[s] + L3.PRD09.PREMI_JANJANG[s] * L3.PRD09.JANJANG_RATA[s]', 'L3.PRD09.BORONG_RAWAT[s]'),
 ('jam orang tersedia hamparan memakai hari kalender', 'L2.E4.JAM_ORANG_TERSEDIA', 'L1.1.HARI_KERJA', 'L1.1.HARI_KAL'),
 ('umur blok di bulan tanam tidak diulang dari umur tanam', 'L2.E4.UMUR', 'L2.E4.UMUR_MASUK[h] + L1.1.HARI_KAL * L2.E4.PORSI_BULAN[h]', 'AWAL(L2.E4.UMUR[h]) + L1.1.HARI_KAL'),
 ('sisa hari produksi tanpa hari kalender bulan itu', 'L2.E4.SISA_HARI_PRODUKSI', 'L2.E4.UMUR_AFKIR[h] - L2.E4.UMUR[h] + L1.1.HARI_KAL', 'L2.E4.UMUR_AFKIR[h] - L2.E4.UMUR[h]'),
 ('biaya per pokok dibagi pokok akhir', 'L2.E4.BIAYA_EKOR', 'L2.E4.BIAYA_SUMBER[h] / (AWAL(L2.E4.POP[h]) + L2.E4.MASUK[h])', 'L2.E4.BIAYA_SUMBER[h] / L2.E4.POP[h]'),
 ('bagian sanitasi mengikuti kegiatan tanpa indeks inflasi', 'L2.E4.POOL_SANITASI_GERAK', ' * L1.1.IDX_INFL', ''),
 ('bagian sanitasi mengikuti kegiatan ikut nilai pool', 'L2.E4.POOL_NILAI', 'L2.E4.POOL_SANITASI_POKOK,', 'L2.E4.POOL_SANITASI,'),
 ('target stok TBS memakai produksi bulan berikut', 'L2.E4.STOK_TARGET_P', 'L2.E4.PROD_KG_P[p] * L2.E4.DIO_STOK[p]', 'BERIKUT(L2.E4.PROD_KG_P[p]) * L2.E4.DIO_STOK[p]'),
 ('TBS jadi tanpa susut pengolahan', 'L2.E4.PROD_KG', ' * (L1.0.SATU - L2.E4.SUSUT_PROSES[p])', ''),
 ('jam orang per pokok-hari dibagi hari kerja', 'L3.PRD09.JAM_ORANG_POKOK', '/ L1.1.HARI_KAL', '/ L1.1.HARI_KERJA'),
 ('upah langsung blok tanpa porsi biaya bersama', 'L2.E4.UPAH_H', '(L1.9.BIAYA_SDM[k=LANGSUNG] * L2.E4.PORSI_BERSAMA)', 'L1.9.BIAYA_SDM[k=LANGSUNG]'),
 ('harga TBS kebun sendiri tanpa faktor refaksi', 'L3.PRD09.HARGA_TBS_SENDIRI', ' * (L1.0.SATU - L2.E3.REFAKSI_PCT[m=TBS kebun sendiri])', ''),
 ('harga TBS plasma tanpa potongan', 'L3.PRD09.HARGA_EFEKTIF_PLASMA', ' * (L1.0.SATU - L3.PRD09.POTONGAN_PLASMA)', ''),
 ('rendemen tahap tanpa kehilangan minyak', 'L3.PRD09.REND_TAHAP', ' - L3.PRD09.LOSS_TAHAP[s]', ''),
 ('borongan klarifikasi dari kg masuk tahap', 'L2.E3.UPAH_VARIABEL', 'JUMLAH_p(L2.E3.OUTPUT_STASIUN[p,s: L2.E3.BASIS_UPAH=BORONG]) * L2.E3.TARIF_BORONG[s]', 'JUMLAH_p(L2.E3.INPUT_STASIUN[p,s: L2.E3.BASIS_UPAH=BORONG]) * L2.E3.TARIF_BORONG[s]'),
 ('NRV produk ikutan tanpa biaya olah dan jual', 'L2.E3.NRV_IKUTAN', ' * (L1.0.SATU - L2.E3.BIAYA_IKUTAN_PCT[b])', ''),
 ('target stok produk ikutan memakai bulan berjalan', 'L2.E3.STOK_IKUTAN_TARGET', 'BERIKUT(L2.E3.VOL_IKUTAN[b])', 'L2.E3.VOL_IKUTAN[b]'),
 ('faktor serap PKS tanpa batas atas 1', 'L2.E3.FAKTOR_SERAP', 'MIN(L1.0.SATU, L2.E3.UTIL_PENENTU / L2.E3.KAP_NORMAL)', 'L2.E3.UTIL_PENENTU / L2.E3.KAP_NORMAL'),
 ('target stok CPO memakai penjualan bulan berjalan', 'L2.E3.STOK_JADI_TARGET', 'BERIKUT(L2.E3.VOL_JUAL_P[p])', 'L2.E3.VOL_JUAL_P[p]'),
 ('penjualan internal tidak dieliminasi dari beban pokok', 'L1.15.HPP', ' - L2.IF.PDPT_INTERNAL', ''),
 ('pembelian internal tidak dieliminasi dari utang usaha', 'L1.14.UTANG_BAHAN', '(L2.IF.BELI - L2.IF.PDPT_INTERNAL)', 'L2.IF.BELI'),
 ('biaya konversi budidaya tanpa overhead', 'L2.E4.BIAYA_KONVERSI', ' + L2.E4.OVH_H[h]', ''),
 ('biaya konversi pabrik tanpa energi', 'L2.E3.BIAYA_KONVERSI', ' + L2.E3.ENERGI[p]', ''),
]
w = csv.writer(open('/home/claude/backtest/PRD-09/tertutup/MUTASI.csv', 'w', newline='', encoding='utf-8'))
w.writerow(['nama', 'id', 'lama', 'baru']); w.writerows(M)
print(len(M))
