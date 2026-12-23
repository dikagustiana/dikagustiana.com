"""Uji ubah asumsi workbook OPS-36 3 bulan (data REKAAN, tanpa kunci). Butuh o36x.xlsx dan o36x.json (lihat uji_ops36.sh).
Sebagian besar kasus menyentuh input lapis khusus OPS-36."""
import sys, ubah_umum
K, E = 'L3.OPS36.', 'L2.E1.'
LP, SV, KO, JR = 'p=laptop dan desktop', 'p=server dan penyimpanan', 'p=komponen', 'p=perangkat jaringan'
RS, SB, SI = 'c=reseller', 'c=proyek special bid', 'c=system integrator'
PR, PJ = 'r=prinsipal perangkat', 'r=prinsipal jaringan'
KASUS = {
 'harga daftar laptop reseller Feb 9,4 jt, diskon server SI 5%, pemenuhan komponen 90%, tahan kredit reseller 8%, RMA jaringan reseller 3%, layak RMA laptop 30%, garansi server 1%':
  [(K+'HARGA_DAFTAR', LP+'|'+RS, 2, 9400000), (K+'DISKON_PELANGGAN', SV+'|'+SI, None, .05), (K+'PEMENUHAN_STOK', KO, None, .9),
   (K+'PORSI_TAHAN_KREDIT', RS, None, .08), (K+'RMA_PCT', JR+'|'+RS, None, .03), (K+'LAYAK_RMA_PCT', LP, None, .3), (K+'GARANSI_PCT_SERVIS', SV, None, .01)],
 'harga USD laptop Mar 480, server 7.300 USD mulai Jan, kurs acuan 16.300, bea komponen 10%, angkut impor server 1,5 jt, kurs Feb 16.800':
  [(K+'HARGA_USD_PO', LP, 3, 480), (K+'HARGA_USD_PO', SV, 1, 7300), (K+'KURS_ACUAN_PO', '', None, 16300), (K+'BEA_IMPOR_PCT', KO, None, .1),
   (K+'ANGKUT_IMPOR_UNIT', SV, None, 1500000), ('L1.1.KURS', '', 2, 16800)],
 'waktu tunggu server 60, siklus laptop 21, pengaman jaringan 20, stok tambahan jaringan Feb 14, rusak terima komponen 1%, kurang terima laptop 0,5%, opname komponen 1%, umur lama server 30%, NRV komponen 50%':
  [(K+'LEAD_TIME_PRINSIPAL', SV, None, 60), (K+'SIKLUS_PESAN_SKU', LP, None, 21), (K+'HARI_PENGAMAN_DASAR', JR, None, 20), (K+'HARI_STOK_TAMBAH', JR, 2, 14),
   (K+'RUSAK_TERIMA_PCT', KO, None, .01), (K+'KURANG_TERIMA_PCT', LP, None, .005), (K+'SELISIH_OPNAME_PCT', KO, None, .01), (K+'PORSI_UMUR_LAMA', SV, None, .3),
   (K+'NRV_POTONGAN', KO, None, .5)],
 'target sell-in perangkat 5.000, tarif rebate jaringan 4%, MDF server 1 jt, backend bid laptop 150 rb, price protection laptop Feb 500 rb porsi 100%, klaim rusak laptop 50%, tolak jaringan 10%, hari tagih perangkat 75':
  [(K+'TARGET_SELLIN', PR, None, 5000), (K+'TARIF_REBATE_TARGET', PJ, None, .04), (K+'MDF_UNIT', SV, None, 1000000), (K+'BACKEND_BID_UNIT', LP, None, 150000),
   (K+'SELISIH_HARGA_PRINSIPAL', LP, 2, 500000), (K+'PORSI_BERHAK_PP', LP, None, 1), (K+'KLAIM_RUSAK_DITERIMA', LP, None, .5),
   (K+'KLAIM_DITOLAK_PCT', PJ, None, .1), (K+'HARI_TAGIH', PR, None, 75)],
 'drop per rute reseller 5, armada sendiri SI 50%, km rute special bid 120, BBM reseller 0,15, tol SI 100 rb, jam trip reseller 10':
  [(K+'DROP_RUTE', RS, None, 5), (K+'PORSI_ARMADA_SENDIRI', SI, None, .5), (K+'KM_RUTE', SB, None, 120), (K+'BBM_KM', RS, None, .15),
   (K+'TOL_PER_TRIP', SI, None, 100000), (K+'JAM_TRIP', RS, None, 10)],
 'tarif listrik 40 rb per jam alat, kapasitas normal 95%, kapasitas ambil dan kemas 50 unit per jam, porsi dibiayai laptop 80%':
  [(E+'POOL_LISTRIK_TARIF', '', None, 40000), (E+'KAP_NORMAL', '', None, .95), (E+'KAP_JAM', 's=ambil dan kemas', None, 50), (E+'PORSI_DIBIAYAI', LP, None, .8)],
 'volume +10%, harga -3%, harga beli +4%, upah +3%':
  [('L1.17.SKEN_VOL', '', None, .1), ('L1.17.SKEN_HARGA', '', None, -.03), ('L1.17.SKEN_BAHAN', '', None, .04), ('L1.17.SKEN_UPAH', '', None, .03)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/OPS-36/paket', '/home/claude/backtest/OPS-36/masukan', 'o36x.xlsx', 'o36x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='o36u') else 1)
