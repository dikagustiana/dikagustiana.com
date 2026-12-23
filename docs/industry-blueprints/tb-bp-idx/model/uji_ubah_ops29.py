"""Uji ubah asumsi workbook OPS-29 3 bulan (data REKAAN, tanpa kunci). Butuh o29x.xlsx dan o29x.json (lihat uji_ops29.sh).
Sebagian besar kasus menyentuh input lapis khusus OPS-29."""
import sys, ubah_umum
K, E = 'L3.OPS29.', 'L2.E1.'
OK, OB, AK, RD = 'p=obat keras', 'p=obat bebas', 'p=alat kesehatan', 'p=produk rantai dingin'
AP, RS, TO = 'c=apotek', 'c=rumah sakit dan klinik', 'c=toko obat dan e-katalog'
PO, PA = 'r=prinsipal obat', 'r=prinsipal alat kesehatan'
KASUS = {
 'pesanan obat keras apotek Feb 7.000, pesanan rantai dingin RS Mar 900, harga daftar alkes RS 200 rb, diskon obat bebas toko 8%, tertahan kredit RS 12%, pemenuhan rantai dingin 85%':
  [(K+'UNIT_PESAN', OK+'|'+AP, 2, 7000), (K+'UNIT_PESAN', RD+'|'+RS, 3, 900), (K+'HARGA_DAFTAR', AK+'|'+RS, 1, 200000),
   (K+'DISKON_PELANGGAN', OB+'|'+TO, None, .08), (K+'PORSI_TAHAN_KREDIT', RS, None, .12), (K+'PEMENUHAN_STOK', RD, None, .85)],
 'harga faktur obat keras Feb 53 rb, diskon on-faktur rantai dingin 6%, diskon on-faktur obat bebas 4%, angkut masuk rantai dingin 4.000, waktu tunggu alkes 30, siklus pesan obat bebas 10':
  [(K+'HARGA_FAKTUR', OK, 2, 53000), (K+'DISKON_ONFAKTUR', RD, None, .06), (K+'DISKON_ONFAKTUR', OB, None, .04), (K+'ANGKUT_MASUK_UNIT', RD, None, 4000),
   (K+'LEAD_TIME_PRINSIPAL', AK, None, 30), (K+'SIKLUS_PESAN_SKU', OB, None, 10)],
 'drop per rute apotek 20, armada sendiri toko 70%, jarak rute RS 100 km, BBM apotek 0,15, jam trip RS 8, tol toko 60 rb':
  [(K+'DROP_RUTE', AP, None, 20), (K+'PORSI_ARMADA_SENDIRI', TO, None, .7), (K+'KM_RUTE', RS, None, 100), (K+'BBM_KM', AP, None, .15),
   (K+'JAM_TRIP', RS, None, 8), (K+'TOL_PER_TRIP', TO, None, 60000)],
 'retur salah kirim obat keras apotek 1%, retur rusak rantai dingin RS 3%, retur kelebihan stok obat bebas toko 0, layak jual rantai dingin 0, klaim rusak alkes 80%':
  [(K+'RETUR_ALASAN_1', OK+'|'+AP, None, .01), (K+'RETUR_ALASAN_2', RD+'|'+RS, None, .03), (K+'RETUR_ALASAN_3', OB+'|'+TO, None, 0),
   (K+'LAYAK_JUAL_PCT', RD, None, 0), (K+'KLAIM_RUSAK_DITERIMA', AK, None, .8)],
 'capai target obat 80%, tarif rabat alkes 3%, insentif rantai dingin 3.500, hari tagih obat 90, stok tambahan obat keras Feb 10 hari, pengaman dasar alkes 12, rusak terima rantai dingin 2%, kurang terima obat bebas 1%':
  [(K+'CAPAI_TARGET', PO, None, .8), (K+'TARIF_RABAT_TARGET', PA, None, .03), (K+'INSENTIF_TARGET_UNIT', RD, None, 3500), (K+'HARI_TAGIH', PO, None, 90),
   (K+'HARI_STOK_TAMBAH', OK, 2, 10), (K+'HARI_PENGAMAN_DASAR', AK, None, 12), (K+'RUSAK_TERIMA_PCT', RD, None, .02), (K+'KURANG_TERIMA_PCT', OB, None, .01)],
 'kedaluwarsa rantai dingin 2%, kedaluwarsa obat keras 0,5%, umur lama obat bebas 15%, potongan NRV obat keras 70%, selisih opname rantai dingin 1%, listrik ruang pendingin 25 jt, pemeliharaan pendingin 10 jt':
  [(K+'HAPUS_KADALUWARSA', RD, None, .02), (K+'HAPUS_KADALUWARSA', OK, None, .005), (K+'PORSI_UMUR_LAMA', OB, None, .15), (K+'NRV_POTONGAN', OK, None, .7),
   (K+'SELISIH_OPNAME_PCT', RD, None, .01), (K+'LISTRIK_RANTAI_DINGIN', '', None, 25000000), (K+'PEMELIHARAAN_PENDINGIN', '', None, 10000000)],
 'tarif listrik 15 rb per jam alat, kapasitas normal 75%, kapasitas muat apotek 400, tarif angkut RS 2.500':
  [(E+'POOL_LISTRIK_TARIF', '', None, 15000), (E+'KAP_NORMAL', '', None, .75), (E+'KAP_MUAT', AP, None, 400), (E+'TARIF_ANGKUT', RS, None, 2500)],
 'volume +10%, harga -5%, harga beli +4%, upah +3%':
  [('L1.17.SKEN_VOL', '', None, .1), ('L1.17.SKEN_HARGA', '', None, -.05), ('L1.17.SKEN_BAHAN', '', None, .04), ('L1.17.SKEN_UPAH', '', None, .03)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/OPS-29/paket', '/home/claude/backtest/OPS-29/masukan', 'o29x.xlsx', 'o29x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='o29u') else 1)
