"""Uji ubah asumsi workbook PRD-13 3 bulan (data REKAAN, tanpa kunci). Butuh p13x.xlsx dan p13x.json (lihat uji_prd13.sh).
Sebagian besar kasus menyentuh input lapis khusus PRD-13.
Des 2026: kasus kedua memakai harga kontrak kedelai (komoditas tidak lagi berkontrak sesudah pengganjal dicabut)."""
import sys, ubah_umum
K, E = 'L3.PRD13.', 'L2.E1.'
BPJ, KH, KOM, KEM = 'p=benih padi dan jagung', 'p=benih kedelai dan hortikultura', 'p=komoditas kering asalan', 'p=produk kemasan eceran'
KIOS, DIST, PAB = 'c=kios tani', 'c=distributor cabang', 'c=pabrik pakan dan industri'
PEN, PET = 'r=penangkar kontrak', 'r=petani dan pengepul'
KASUS = {
 'permintaan padi-jagung kios Feb 40 rb kg, kedelai distributor Jan 12 rb, harga daftar komoditas Mar 8,2 rb, diskon kemasan kios 4%, retur padi-jagung distributor 4%, lolos uji retur kedelai 30%':
  [(K+'PERMINTAAN_KG', BPJ+'|'+KIOS, 2, 40000), (K+'PERMINTAAN_KG', KH+'|'+DIST, 1, 12000), (K+'HARGA_DAFTAR', KOM+'|'+PAB, 3, 8200),
   (K+'DISKON_PELANGGAN', KEM+'|'+KIOS, None, .04), (K+'TINGKAT_RETUR', BPJ+'|'+DIST, None, .04), (K+'DAYA_KECAMBAH_RETUR', KH, None, .3)],
 'luas kontrak padi-jagung Jan 20 ha, lolos Jan 14 ha, hasil kedelai 2.400 kg/ha, harga kontrak kedelai 13.500, harga harian padi-jagung Feb 7.600, kadar air terima komoditas 28%':
  [(K+'LUAS_KONTRAK', BPJ, 1, 20), (K+'LUAS_LOLOS', BPJ, 1, 14), (K+'YIELD_RENCANA', KH, None, 2400), (K+'HARGA_KONTRAK_KG', KH, None, 13500),
   (K+'HARGA_HARIAN_KG', BPJ, 2, 7600), (K+'KADAR_AIR_TERIMA', KOM, None, .28)],
 'kadar air awal padi-jagung 25%, akhir kedelai 9%, rendemen sortasi komoditas 92%, energi kedelai 400, perlakuan padi-jagung 600, kemasan eceran 2.200, angkut pindah komoditas 120':
  [(K+'KADAR_AIR_AWAL', BPJ, None, .25), (K+'KADAR_AIR_AKHIR', KH, None, .09), (K+'RENDEMEN_SORTASI', KOM, None, .92), (K+'ENERGI_KG', KH, None, 400),
   (K+'PERLAKUAN_KG', BPJ, None, 600), (K+'KEMASAN_KG', KEM, None, 2200), (K+'ANGKUT_PINDAH_KG', KOM, None, 120)],
 'uang muka kontrak penangkar Feb 400 jt, benih sumber Jan 3.000 kg, harga benih sumber 15 rb, uang muka petani 0 sejak Jan':
  [(K+'UANG_MUKA_KONTRAK', PEN, 2, 400000000), (K+'BENIH_SUMBER_KG', PEN, 1, 3000), (K+'HARGA_BENIH_SUMBER', PEN, None, 15000), (K+'UANG_MUKA_KONTRAK', PET, 1, 0)],
 'lewat umur kedelai 10%, daya kecambah padi-jagung 80%, minimum eceran 90%, NRV komoditas 40%, kedaluwarsa eceran 1%, selisih opname komoditas 1%, rusak terima padi-jagung 1%, kurang terima kedelai 1%':
  [(K+'PORSI_LEWAT_UMUR', KH, None, .1), (K+'DAYA_KECAMBAH_PCT', BPJ, None, .8), (K+'DAYA_MINIMUM_PCT', KEM, None, .9), (K+'NRV_POTONGAN', KOM, None, .4),
   (K+'HAPUS_KADALUWARSA', KEM, None, .01), (K+'SELISIH_OPNAME_PCT', KOM, None, .01), (K+'RUSAK_TERIMA_PCT', BPJ, None, .01), (K+'KURANG_TERIMA_PCT', KH, None, .01)],
 'waktu tunggu padi-jagung 14, siklus kedelai 10, pengaman komoditas 5, stok tambahan padi-jagung Mar 4 hari':
  [(K+'LEAD_TIME_PRINSIPAL', BPJ, None, 14), (K+'SIKLUS_PESAN_SKU', KH, None, 10), (K+'HARI_PENGAMAN_DASAR', KOM, None, 5), (K+'HARI_STOK_TAMBAH', BPJ, 3, 4)],
 'tarif listrik 4 rb per jam alat, kapasitas normal 95%, kapasitas kemas 650 kg per jam, volume +10%, harga beli +4%':
  [(E+'POOL_LISTRIK_TARIF', '', None, 4000), (E+'KAP_NORMAL', '', None, .95), (E+'KAP_JAM', 's=ambil dan kemas', None, 650),
   ('L1.17.SKEN_VOL', '', None, .1), ('L1.17.SKEN_BAHAN', '', None, .04)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/PRD-13/paket', '/home/claude/backtest/PRD-13/masukan', 'p13x.xlsx', 'p13x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='p13u') else 1)
