"""Uji ubah asumsi workbook OPS-33 (tiga engine: dapur dan menu E2 + kursi dan meja E5 + gudang bahan E1) 3 bulan. Butuh o33x.xlsx dan o33x.json
(lihat uji_ops33.sh). Kasus 1-3 mengubah aliran antar-engine (harga transfer lewat biaya gudang; kiriman gudang lewat resep, stok dapur, dan
kebijakan stok gudang; cover ruang makan ke volume dine-in menu); kasus 4 porsi biaya bersama tiga engine; kasus 5-6 lapis khusus dapur dan gudang
(termasuk pemenuhan gudang di bawah penuh sehingga cek transfer menyala); kasus 7 lapis umum dan skenario."""
import sys, ubah_umum
K, E1, E2, E5 = 'L3.OPS33.', 'L2.E1.', 'L2.E2.', 'L2.E5.'
DAG, SAY, KER = 'p=daging dan ayam beku', 'p=sayur dan buah segar', 'p=bahan kering dan bumbu'
MKN, MIN, CAM = 'p=menu makanan utama', 'p=menu minuman', 'p=camilan dan dessert'
PRO, SBU = 'm=protein', 'm=sayur dan buah'
DIN, DLV = 'c=dine-in', 'c=delivery online'
UTM, TRS = 't=area duduk utama', 't=teras dan area luar'
bln = lambda i, x, vs: [(i, x, m + 1, v) for m, v in enumerate(vs)]     # isian bulanan: tiap bulan diubah
KASUS = {
 'antar-engine harga transfer: harga beli daging 93.500 / 93.500 / 96.800 (naik 10%), sayur Feb 24.000, tolak terima daging 2%':
  [*bln(K+'HARGA_BELI_KG', DAG, (93500, 93500, 96800)), (K+'HARGA_BELI_KG', SAY, 2, 24000), (K+'TOLAK_TERIMA_PCT', DAG, None, .02)],
 'antar-engine kiriman: gramasi protein makanan 0,18 kg, overporsi protein 5%, waste daging 2%, par level daging 4 hari, siklus pesan sayur 3 hari':
  [(K+'GRAMASI', MKN + '|' + PRO, None, .18), (K+'OVERPORSI_PCT', PRO, None, .05), (K+'WASTE_PCT', DAG, None, .02), (K+'HARI_PAR_LEVEL', DAG, None, 4),
   (K+'SIKLUS_PESAN_BAHAN', SAY, None, 3)],
 'antar-engine cover: transaksi dine-in utama Feb 4.200, cover per transaksi teras 2,5, porsi makanan per cover 1,0, kursi teras tutup Feb 20, jam duduk utama 2':
  [(K+'TRANSAKSI_DINE_IN', UTM, 2, 4200), (K+'COVER_PER_TX', TRS, None, 2.5), (K+'PORSI_PER_COVER', MKN, None, 1), (K+'KURSI_TUTUP', TRS, 2, 20),
   (K+'JAM_DUDUK', UTM, None, 2)],
 'antar-engine porsi bersama: dapur 55%, ruang makan 30%, gudang 10% (tidak utuh, cek biaya bersama menyala), utilisasi normal dapur 70%':
  [(K+'PORSI_BERSAMA_DAPUR', '', None, .55), (K+'PORSI_BERSAMA_RUANG_MAKAN', '', None, .3), (K+'PORSI_BERSAMA_GUDANG', '', None, .1),
   (K+'UTIL_NORMAL_DAPUR', '', None, .7)],
 'dapur: harga makanan delivery 52.000, diskon delivery makanan 15%, komisi aplikasi 22%, susut persiapan makanan 8%, gas 21.000, transaksi delivery Mar 3.800':
  [(K+'HARGA_MENU', MKN + '|' + DLV, None, 52000), (K+'DISKON_PROMO_PCT', MKN + '|' + DLV, None, .15), (K+'KOMISI_PLATFORM_PCT', '', None, .22),
   (K+'LOSS_PREP_PCT', MKN, None, .08), (K+'HARGA_ENERGI_DAPUR', 'j=gas dapur', None, 21000), (K+'TRANSAKSI_DELIVERY', '', 3, 3800)],
 'gudang: pemenuhan dapur daging 95% (cek transfer dan cek keluar-masuk menyala), lead time bahan kering 7 hari, listrik ruang dingin 7,5 jt, utilisasi normal gudang 40%':
  [(K+'PEMENUHAN_DAPUR', DAG, None, .95), (K+'LEAD_TIME_BAHAN', KER, None, 7), (K+'LISTRIK_RUANG_DINGIN', '', None, 7500000), (K+'UTIL_NORMAL_GUDANG', '', None, .4)],
 'lapis umum dan skenario: volume +10%, harga +5%, bahan +5%, kru langsung 62, DSO delivery 10 hari':
  [('L1.17.SKEN_VOL', '', None, .1), ('L1.17.SKEN_HARGA', '', None, .05), ('L1.17.SKEN_BAHAN', '', None, .05), ('L1.9.HC_DASAR', 'k=LANGSUNG', 1, 62),
   *bln('L1.14.DSO', DLV, (10, 10, 10))],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/OPS-33/paket', '/home/claude/backtest/OPS-33/masukan', 'o33x.xlsx', 'o33x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='o33u') else 1)
