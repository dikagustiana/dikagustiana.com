"""Uji ubah asumsi workbook OPS-27 3 bulan (data REKAAN, tanpa kunci). Butuh o27x.xlsx dan o27x.json (lihat uji_ops27.sh).
Sebagian besar kasus menyentuh input lapis khusus OPS-27."""
import sys, ubah_umum
K, E = 'L3.OPS27.', 'L2.E1.'
CL, MN, LB, PR = 'p=barang cepat laku', 'p=barang menengah', 'p=barang lambat', 'p=barang proyek'
TK, PK, GR = 'c=toko dan pengecer', 'c=proyek dan kontraktor', 'c=grosir'
UT, PD = 'r=prinsipal utama', 'r=prinsipal pendukung'
KASUS = {
 'harga daftar cepat laku toko Feb 32 rb, diskon proyek di kanal proyek 8%, pesanan tertahan kredit proyek 15%, pemenuhan stok barang lambat 80%':
  [(K+'HARGA_DAFTAR', CL+'|'+TK, 2, 32000), (K+'DISKON_PELANGGAN', PR+'|'+PK, None, .08), (K+'PORSI_TAHAN_KREDIT', PK, None, .15), (K+'PEMENUHAN_STOK', LB, None, .8)],
 'berat barang proyek 55 kg, armada proyek 5 ton, 25 drop per rute toko, armada sendiri grosir 20%, jasa angkut grosir 500 per kg, jam trip toko 9':
  [(K+'BERAT_UNIT', PR, None, 55), (K+'KAP_KG_ARMADA', PK, None, 5000), (K+'DROP_RUTE', TK, None, 25), (K+'PORSI_ARMADA_SENDIRI', GR, None, .2),
   (K+'TARIF_KG_ANGKUT', GR, None, 500), (K+'JAM_TRIP', TK, None, 9)],
 'retur rusak cepat laku toko 3%, retur kelebihan stok barang lambat grosir nol, layak jual menengah 30%, klaim rusak cepat laku nol, klaim ditolak pendukung 25%, hari tagih utama 60':
  [(K+'RETUR_ALASAN_2', CL+'|'+TK, None, .03), (K+'RETUR_ALASAN_3', LB+'|'+GR, None, 0), (K+'LAYAK_JUAL_PCT', MN, None, .3), (K+'KLAIM_RUSAK_DITERIMA', CL, None, 0),
   (K+'KLAIM_DITOLAK_PCT', PD, None, .25), (K+'HARI_TAGIH', UT, None, 60)],
 'capai target utama 80%, tarif rabat pendukung 3%, insentif menengah nol, stok tambahan cepat laku Feb 10 hari, waktu tunggu proyek 30, rusak terima menengah 2%, umur lama lambat 40%, potongan NRV proyek 50%, selisih opname cepat laku 1%':
  [(K+'CAPAI_TARGET', UT, None, .8), (K+'TARIF_RABAT_TARGET', PD, None, .03), (K+'INSENTIF_TARGET_UNIT', MN, None, 0), (K+'HARI_STOK_TAMBAH', CL, 2, 10),
   (K+'LEAD_TIME_PRINSIPAL', PR, None, 30), (K+'RUSAK_TERIMA_PCT', MN, None, .02), (K+'PORSI_UMUR_LAMA', LB, None, .4), (K+'NRV_POTONGAN', PR, None, .5),
   (K+'SELISIH_OPNAME_PCT', CL, None, .01)],
 'pesanan toko Jan 3500, jarak rute proyek 120 km, BBM grosir 0,25 liter per km, tol per trip proyek 100 rb, pengaman dasar lambat 12 hari, siklus pesan menengah 10':
  [(K+'PESANAN_BULAN', TK, 1, 3500), (K+'KM_RUTE', PK, None, 120), (K+'BBM_KM', GR, None, .25), (K+'TOL_PER_TRIP', PK, None, 100000),
   (K+'HARI_PENGAMAN_DASAR', LB, None, 12), (K+'SIKLUS_PESAN_SKU', MN, None, 10)],
 'tarif air 3 rb per jam alat, tarif listrik nol, kapasitas normal 95%, pesanan cepat laku toko Mar 7.000':
  [(E+'POOL_AIR_TARIF', '', None, 3000), (E+'POOL_LISTRIK_TARIF', '', None, 0), (E+'KAP_NORMAL', '', None, .95), (E+'VOL_PESAN', CL+'|'+TK, 3, 7000)],
 'volume +10%, harga -5%, harga beli +4%, upah +3%':
  [('L1.17.SKEN_VOL', '', None, .1), ('L1.17.SKEN_HARGA', '', None, -.05), ('L1.17.SKEN_BAHAN', '', None, .04), ('L1.17.SKEN_UPAH', '', None, .03)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/OPS-27/paket', '/home/claude/backtest/OPS-27/masukan', 'o27x.xlsx', 'o27x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='o27u') else 1)
