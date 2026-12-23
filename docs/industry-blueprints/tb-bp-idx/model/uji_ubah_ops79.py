"""Uji ubah asumsi workbook OPS-79 (dua engine: penjualan kapasitas E5 + operasi armada E6) 3 bulan. Butuh o79x.xlsx dan o79x.json (lihat uji_ops79.sh).
Kasus 1 dan 2 mengubah aliran antar-engine (porsi biaya bersama, jadwal armada lawan kapasitas-km terpasang); kasus 3-5 menyentuh lapis khusus
(kompensasi layanan publik dan provisi kondisi pengembalian, tiket dan kanal, armada dan bahan bakar USD); kasus 6 lapis umum dan skenario."""
import sys, ubah_umum
K, E5, E6 = 'L3.OPS79.', 'L2.E5.', 'L2.E6.'
TP, TB = 't=kapasitas penumpang', 't=kapasitas barang dan kendaraan'
PB, BK, PS = 'c=penumpang berjadwal', 'c=barang kendaraan dan pos', 'c=layanan publik bersubsidi'
VP, VB = 'v=armada penumpang', 'v=armada barang dan kendaraan'
QT = 'q=pendapatan tambahan penumpang'
KASUS = {
 'antar-engine: porsi bersama penjualan 40% armada 60%, jadwal kapal penumpang berjadwal Jan 300 perjalanan muatan 210, roro Feb 270 perjalanan':
  [(K+'PORSI_BERSAMA_E5', '', 1, .4), (K+'PORSI_BERSAMA_E6', '', 1, .6), (K+'JADWAL_PERJALANAN', VP + '|' + PB, 1, 300),
   (K+'MUATAN_PER_PERJALANAN', VP + '|' + PB, 1, 210), (K+'JADWAL_PERJALANAN', VB + '|' + BK, 2, 270)],
 'antar-engine: porsi bersama tidak utuh di Maret (armada 60%), kapasitas tempat penumpang Feb 1.000 (jadwal armada melebihi kapasitas-km), jarak roro 75 km':
  [(K+'PORSI_BERSAMA_E6', '', 3, .6), (K+'KAP_TEMPAT_TERPASANG', TP, 2, 1000), (K+'JARAK_PERJALANAN', VB + '|' + BK, None, 75),
   (K+'KAP_TEMPAT_ARMADA', VB, None, 60)],
 'PSO dan provisi: tarif kompensasi 18 jt, kompensasi diterima Mar 1 M, estimasi kondisi pengembalian 9 M, jam sampai kembali 20.000, pekerjaan Feb 100 jt, kompensasi penumpang Mar 6 x 5 jt':
  [(K+'TARIF_KOMPENSASI', '', None, 18000000), (K+'KOMPENSASI_DITERIMA', '', 3, 1000000000), (K+'ESTIMASI_KONDISI_KEMBALI', '', None, 9000000000),
   (K+'JAM_SAMPAI_KEMBALI', '', None, 20000), (K+'PEKERJAAN_KEMBALI_BAYAR', '', 2, 100000000), (K+'KEJADIAN_KOMPENSASI_PENUMPANG', '', 3, 6),
   (K+'NILAI_KOMPENSASI_PENUMPANG', '', None, 5000000), (K+'DISKONTO_KEMBALI', '', None, .09)],
 'tiket dan kanal: yield berjadwal 1.650, potongan 6%, tiket di muka 70% masa 3, refund 5%, pungutan 7%, komisi 5%, tambahan per km 0,006, utilisasi normal 70%, permintaan roro Mar 1,3 jt':
  [(K+'YIELD_KELAS', TP + '|' + PB, 1, 1650), (K+'POTONGAN_KELAS_PCT', TP + '|' + PB, None, .06), (K+'PORSI_TIKET_DIMUKA', PB, None, .7),
   (K+'MASA_JUAL_KE_BERANGKAT', PB, None, 3), (K+'REFUND_PCT', PB, None, .05), (K+'PUNGUTAN_PENUMPANG_PCT', PB, None, .07), (K+'KOMISI_PCT', PB, None, .05),
   (K+'INTENSITAS_NONTARIF', QT + '|' + TP, None, .006), (K+'UTIL_NORMAL', '', None, .7), (K+'PERMINTAAN_KAPASITAS_KM', TB + '|' + BK, 3, 1300000)],
 'armada: bahan bakar Feb USD 0,90, kurs Mar 16.800, konsumsi kapal penumpang 5,5, kapal penumpang baru Mar 1 unit 24 M, utilisasi normal 95%, awak penumpang 20, docking penumpang Feb 1,5 M, prasarana roro 3 jt':
  [(K+'HARGA_BAHAN_BAKAR_USD', '', 2, .9), ('L1.1.KURS', '', 3, 16800), (K+'KONSUMSI_BAHAN_BAKAR', VP, None, 5.5), (K+'UNIT_BARU', VP, 3, 1),
   (K+'HARGA_UNIT_BARU', VP, None, 24000000000), (K+'UMUR_UNIT_BARU', VP, None, 200), (K+'KAP_NORMAL_ARMADA', '', None, .95), (K+'AWAK_PER_UNIT', VP, None, 20),
   (K+'PERAWATAN_BERAT_BAYAR', VP, 2, 1500000000), (K+'JASA_PRASARANA_PERJALANAN', VB + '|' + BK, None, 3000000)],
 'lapis umum dan skenario: volume +10%, harga +3%, upah +5%, SDM langsung 280, uang muka pemasok Feb 2 M, DSO berjadwal 14, sewa kapal Mar 400 jt':
  [('L1.17.SKEN_VOL', '', None, .1), ('L1.17.SKEN_HARGA', '', None, .03), ('L1.17.SKEN_UPAH', '', None, .05), ('L1.9.HC_DASAR', 'k=LANGSUNG', 1, 280),
   ('L1.14.UM_PEMASOK', '', 2, 2000000000), ('L1.14.DSO', PB, 1, 14), ('L1.12.BAYAR_SEWA', 'l=kapal roro sewa', 3, 400000000)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/OPS-79/paket', '/home/claude/backtest/OPS-79/masukan', 'o79x.xlsx', 'o79x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='o79u') else 1)
