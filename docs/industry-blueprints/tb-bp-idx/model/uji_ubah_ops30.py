"""Uji ubah asumsi workbook OPS-30 3 bulan (data REKAAN, tanpa kunci). Butuh o30x.xlsx dan o30x.json (lihat uji_ops30.sh).
Sebagian besar kasus menyentuh input lapis khusus OPS-30."""
import sys, ubah_umum
K, E = 'L3.OPS30.', 'L2.E1.'
KR, SG, DG, LN = 'p=barang kering', 'p=barang segar', 'p=barang berpendingin', 'p=barang dagang lain'
MM, SW, GS = 'c=minimarket', 'c=swalayan', 'c=gerai segar'
UT, PD = 'r=pemasok utama', 'r=pemasok pendukung'
KASUS = {
 'minimarket Mar 9 toko, struk swalayan Feb 600, unit per struk segar di gerai segar 3, hari buka gerai segar Jan 30':
  [(K+'JUMLAH_TOKO', MM, 3, 9), (K+'STRUK_HARI', SW, 2, 600), (K+'UNIT_PER_STRUK', SG+'|'+GS, None, 3), (K+'HARI_BUKA', GS, 1, 30)],
 'fill rate DC segar 90%, rak kosong minimarket 8%, planogram swalayan 90%, harga kering swalayan 17 rb, diskon anggota berpendingin swalayan 5%, promo rak kering minimarket 6%':
  [(K+'FILL_DC', SG, None, .9), (K+'RAK_KOSONG_PCT', MM, None, .08), (K+'KOMPLIANSI_PLANOGRAM', SW, None, .9), (K+'HARGA_DAFTAR', KR+'|'+SW, 1, 17000),
   (K+'DISKON_PELANGGAN', DG+'|'+SW, None, .05), (K+'PROMO_RAK', KR+'|'+MM, None, .06)],
 'harga segar per kg Feb 42 rb, berat berpendingin 0,5 kg, trimming segar 15%, kedaluwarsa segar 6%, selisih opname kering 1%, rusak terima lain 2%, waktu tunggu kering 14, stok tambahan kering Feb 6 hari':
  [(K+'HARGA_PER_KG', SG, 2, 42000), (K+'KG_PER_UNIT', DG, None, .5), (K+'TRIMMING_PCT', SG, None, .15), (K+'HAPUS_KADALUWARSA', SG, None, .06),
   (K+'SELISIH_OPNAME_PCT', KR, None, .01), (K+'RUSAK_TERIMA_PCT', LN, None, .02), (K+'LEAD_TIME_PRINSIPAL', KR, None, 14), (K+'HARI_STOK_TAMBAH', KR, 2, 6)],
 'karyawan swalayan 32, listrik minimarket 15 jt per toko, listrik DC 40 jt, selisih kas gerai segar 2 jt, luas jual swalayan 1.500, ruang rak kering 0,006':
  [(K+'KARYAWAN_TOKO', SW, None, 32), (K+'LISTRIK_TOKO', MM, None, 15000000), (K+'LISTRIK_DC', '', None, 40000000), (K+'SELISIH_KAS', GS, 1, 2000000),
   (K+'LUAS_JUAL_TOKO', SW, None, 1500), (K+'LUAS_RAK_UNIT', KR, None, .006)],
 'drop per rute minimarket 3, jarak swalayan 60 km, BBM gerai segar 0,2, jam trip minimarket 8, tol swalayan 30 rb, capai target utama 80%, tarif rabat pendukung 3%, insentif kering nol':
  [(K+'DROP_RUTE', MM, None, 3), (K+'KM_RUTE', SW, None, 60), (K+'BBM_KM', GS, None, .2), (K+'JAM_TRIP', MM, None, 8), (K+'TOL_PER_TRIP', SW, None, 30000),
   (K+'CAPAI_TARGET', UT, None, .8), (K+'TARIF_RABAT_TARGET', PD, None, .03), (K+'INSENTIF_TARGET_UNIT', KR, None, 0)],
 'tarif listrik 4 rb per jam alat, kapasitas normal 95%, ukuran drop minimarket 1.200, armada sendiri gerai segar 30%':
  [(E+'POOL_LISTRIK_TARIF', '', None, 4000), (E+'KAP_NORMAL', '', None, .95), (E+'UKURAN_DROP', MM, None, 1200), (E+'PORSI_SENDIRI', GS, None, .3)],
 'volume +10%, harga -5%, harga beli +4%, upah +3%':
  [('L1.17.SKEN_VOL', '', None, .1), ('L1.17.SKEN_HARGA', '', None, -.05), ('L1.17.SKEN_BAHAN', '', None, .04), ('L1.17.SKEN_UPAH', '', None, .03)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/OPS-30/paket', '/home/claude/backtest/OPS-30/masukan', 'o30x.xlsx', 'o30x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='o30u') else 1)
