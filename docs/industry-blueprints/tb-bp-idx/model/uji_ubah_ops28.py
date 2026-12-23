"""Uji ubah asumsi workbook OPS-28 3 bulan (data REKAAN, tanpa kunci). Butuh o28x.xlsx dan o28x.json (lihat uji_ops28.sh).
Sebagian besar kasus menyentuh input lapis khusus OPS-28."""
import sys, ubah_umum
K, E = 'L3.OPS28.', 'L2.E1.'
CL, MN, LB, PM = 'p=barang cepat laku', 'p=barang menengah', 'p=barang lambat', 'p=barang promo'
TT, MT, GR = 'c=toko tradisional', 'c=modern trade', 'c=grosir dan sub-distributor'
UT, PD = 'r=prinsipal utama', 'r=prinsipal pendukung'
KASUS = {
 'kunjungan toko tradisional Feb 6.500, outlet belanja modern trade Mar 100, unit per kunjungan cepat laku grosir 35, tidak terkirim promo toko 8%':
  [(K+'OUTLET_DIKUNJUNGI', TT, 2, 6500), (K+'OUTLET_BELANJA', MT, 3, 100), (K+'KARTON_PER_CALL', CL+'|'+GR, None, 35), (K+'TIDAK_TERKIRIM_PCT', PM+'|'+TT, None, .08)],
 'salesman toko tradisional 8, modern trade 3, promo outlet barang promo modern trade 8%, promo cepat laku toko 2%':
  [(K+'JUMLAH_SALESMAN', TT, None, 8), (K+'JUMLAH_SALESMAN', MT, None, 3), (K+'PROMO_OUTLET', PM+'|'+MT, None, .08), (K+'PROMO_OUTLET', CL+'|'+TT, None, .02)],
 'harga beli cepat laku Mar 19.500, harga daftar lambat modern trade 135 rb mulai Jan, diskon menengah toko 4%, hapus kedaluwarsa promo 3%':
  [(K+'HARGA_BELI_PRINSIPAL', CL, 3, 19500), (K+'HARGA_DAFTAR', LB+'|'+MT, 1, 135000), (K+'DISKON_PELANGGAN', MN+'|'+TT, None, .04), (K+'HAPUS_KADALUWARSA', PM, None, .03)],
 'berat promo 12 kg, armada toko 2 ton, 5 drop per rute grosir, armada sendiri modern trade 50%, jarak toko 70 km, BBM grosir 0,25, jam trip modern trade 8, tol grosir 60 rb':
  [(K+'BERAT_UNIT', PM, None, 12), (K+'KAP_KG_ARMADA', TT, None, 2000), (K+'DROP_RUTE', GR, None, 5), (K+'PORSI_ARMADA_SENDIRI', MT, None, .5),
   (K+'KM_RUTE', TT, None, 70), (K+'BBM_KM', GR, None, .25), (K+'JAM_TRIP', MT, None, 8), (K+'TOL_PER_TRIP', GR, None, 60000)],
 'retur rusak cepat laku toko 3%, retur kelebihan stok promo modern trade nol, layak jual menengah 30%, klaim rusak cepat laku nol, capai target utama 80%, tarif rabat pendukung 3%, insentif promo nol, klaim ditolak pendukung 25%, hari tagih utama 60':
  [(K+'RETUR_ALASAN_2', CL+'|'+TT, None, .03), (K+'RETUR_ALASAN_3', PM+'|'+MT, None, 0), (K+'LAYAK_JUAL_PCT', MN, None, .3), (K+'KLAIM_RUSAK_DITERIMA', CL, None, 0),
   (K+'CAPAI_TARGET', UT, None, .8), (K+'TARIF_RABAT_TARGET', PD, None, .03), (K+'INSENTIF_TARGET_UNIT', PM, None, 0), (K+'KLAIM_DITOLAK_PCT', PD, None, .25),
   (K+'HARI_TAGIH', UT, None, 60)],
 'stok tambahan promo Feb 10 hari, waktu tunggu lambat 21, siklus pesan menengah 10, pengaman dasar lambat 12, rusak terima menengah 2%, kurang terima cepat laku 1%, umur lama lambat 40%, potongan NRV promo 70%, selisih opname cepat laku 1%':
  [(K+'HARI_STOK_TAMBAH', PM, 2, 10), (K+'LEAD_TIME_PRINSIPAL', LB, None, 21), (K+'SIKLUS_PESAN_SKU', MN, None, 10), (K+'HARI_PENGAMAN_DASAR', LB, None, 12),
   (K+'RUSAK_TERIMA_PCT', MN, None, .02), (K+'KURANG_TERIMA_PCT', CL, None, .01), (K+'PORSI_UMUR_LAMA', LB, None, .4), (K+'NRV_POTONGAN', PM, None, .7),
   (K+'SELISIH_OPNAME_PCT', CL, None, .01)],
 'ukuran drop toko 6 unit, tarif angkut grosir 3.500, tarif air 3 rb per jam alat, kapasitas normal 95%':
  [(E+'UKURAN_DROP', TT, None, 6), (E+'TARIF_ANGKUT', GR, None, 3500), (E+'POOL_AIR_TARIF', '', None, 3000), (E+'KAP_NORMAL', '', None, .95)],
 'volume +10%, harga -5%, harga beli +4%, upah +3%':
  [('L1.17.SKEN_VOL', '', None, .1), ('L1.17.SKEN_HARGA', '', None, -.05), ('L1.17.SKEN_BAHAN', '', None, .04), ('L1.17.SKEN_UPAH', '', None, .03)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/OPS-28/paket', '/home/claude/backtest/OPS-28/masukan', 'o28x.xlsx', 'o28x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='o28u') else 1)
