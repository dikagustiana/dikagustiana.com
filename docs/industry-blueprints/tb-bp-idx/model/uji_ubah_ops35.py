"""Uji ubah asumsi workbook OPS-35 3 bulan (data REKAAN, tanpa kunci). Butuh o35x.xlsx dan o35x.json (lihat uji_ops35.sh).
Sebagian besar kasus menyentuh input lapis khusus OPS-35."""
import sys, ubah_umum
K, E = 'L3.OPS35.', 'L2.E1.'
BR, VL, KM, SF = 'p=bearing dan perkakas', 'p=valve dan kabel', 'p=bahan kimia', 'p=alat safety dan suku cadang'
PB, PY, ST = 'c=pabrik', 'c=proyek', 'c=stockist dan reseller'
IM, LK = 'r=pemasok impor', 'r=pemasok lokal'
KASUS = {
 'RFQ valve proyek Feb 3.000, RFQ kimia pabrik Mar 45.000, hit rate proyek 30%, markup pabrik 35%, diskon PO bearing stockist 5%, tahan kredit proyek 15%, pemenuhan valve 85%':
  [(K+'UNIT_RFQ', VL+'|'+PY, 2, 3000), (K+'UNIT_RFQ', KM+'|'+PB, 3, 45000), (K+'HIT_RATE', PY, None, .3), (K+'MARKUP_TARGET', PB, None, .35),
   (K+'DISKON_PO', BR+'|'+ST, None, .05), (K+'PORSI_TAHAN_KREDIT', PY, None, .15), (K+'PEMENUHAN_STOK', VL, None, .85)],
 'harga USD bearing 13, kurs penawaran 16.500, bea valve 10%, freight kimia 3 rb, PPJK safety 2,5 rb, kurs aktual Feb 17.000':
  [(K+'HARGA_USD_PEMASOK', BR, None, 13), (K+'KURS_PENAWARAN', '', None, 16500), (K+'BEA_PUNGUTAN_PCT', VL, None, .1), (K+'FREIGHT_UNIT', KM, None, 3000),
   (K+'PPJK_UNIT', SF, None, 2500), ('L1.1.KURS', '', 2, 17000)],
 'waktu tunggu valve 50, siklus kimia 21, pengaman bearing 14, stok tambahan valve Feb 5, rusak terima kimia 1%, kurang terima safety 0,5%, opname bearing 0,5%, umur lama safety 20%, NRV kimia 50%':
  [(K+'LEAD_TIME_PRINSIPAL', VL, None, 50), (K+'SIKLUS_PESAN_SKU', KM, None, 21), (K+'HARI_PENGAMAN_DASAR', BR, None, 14), (K+'HARI_STOK_TAMBAH', VL, 2, 5),
   (K+'RUSAK_TERIMA_PCT', KM, None, .01), (K+'KURANG_TERIMA_PCT', SF, None, .005), (K+'SELISIH_OPNAME_PCT', BR, None, .005),
   (K+'PORSI_UMUR_LAMA', SF, None, .2), (K+'NRV_POTONGAN', KM, None, .5)],
 'drop per rute pabrik 4, armada sendiri proyek 80%, km stockist 70, BBM pabrik 0,15, jam trip proyek 14, tol pabrik 120 rb':
  [(K+'DROP_RUTE', PB, None, 4), (K+'PORSI_ARMADA_SENDIRI', PY, None, .8), (K+'KM_RUTE', ST, None, 70), (K+'BBM_KM', PB, None, .15),
   (K+'JAM_TRIP', PY, None, 14), (K+'TOL_PER_TRIP', PB, None, 120000)],
 'rabat impor 3%, uang muka impor Feb 2 M, uang muka lokal Mar 0, stok dibiayai valve 70%, bunga modal kerja 12%':
  [(K+'RABAT_PRINSIPAL_PCT', IM, None, .03), (K+'UANG_MUKA_PEMASOK', IM, 2, 2000000000), (K+'UANG_MUKA_PEMASOK', LK, 3, 0),
   (K+'PORSI_STOK_DIBIAYAI', VL, None, .7), (K+'BUNGA_MODAL_KERJA', '', None, .12)],
 'tarif listrik 20 rb per jam alat, kapasitas normal 95%, retur safety stockist 3%, komisi proyek 3%, tolak klaim lokal 10%':
  [(E+'POOL_LISTRIK_TARIF', '', None, 20000), (E+'KAP_NORMAL', '', None, .95), (E+'RETUR_PCT', SF+'|'+ST, None, .03), (E+'KOMISI_SALURAN_PCT', PY, None, .03),
   (E+'TOLAK_PCT', LK, None, .1)],
 'volume +10%, harga -5%, harga beli +4%, upah +3%':
  [('L1.17.SKEN_VOL', '', None, .1), ('L1.17.SKEN_HARGA', '', None, -.05), ('L1.17.SKEN_BAHAN', '', None, .04), ('L1.17.SKEN_UPAH', '', None, .03)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/OPS-35/paket', '/home/claude/backtest/OPS-35/masukan', 'o35x.xlsx', 'o35x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='o35u') else 1)
