"""Uji ubah asumsi workbook OPS-34 3 bulan (data REKAAN, tanpa kunci). Butuh o34x.xlsx dan o34x.json (lihat uji_ops34.sh).
Sebagian besar kasus menyentuh input lapis khusus OPS-34."""
import sys, ubah_umum
K, E = 'L3.OPS34.', 'L2.E1.'
BR, BK, PT = 'p=baru', 'p=bekas', 'p=part'
TN, LS, KR = 'c=tunai', 'c=leasing', 'c=korporasi'
UT, PD = 'r=ATPM utama', 'r=ATPM pendukung'
SV, GR, RF = 'v=servis', 'v=garansi', 'v=refund'
KASUS = {
 'SPK baru leasing Feb 60, konversi baru tunai 70%, SPK part korporasi Mar 3.000, harga baru korporasi 225 jt, diskon bekas tunai 3%, harga baru tunai Feb 240 jt':
  [(K+'SPK_TERBUKA', BR+'|'+LS, 2, 60), (K+'KONVERSI_SPK', BR+'|'+TN, None, .7), (K+'SPK_TERBUKA', PT+'|'+KR, 3, 3000),
   (K+'HARGA_DAFTAR', BR+'|'+KR, 1, 225000000), (K+'DISKON_PELANGGAN', BK+'|'+TN, None, .03), (K+'HARGA_DAFTAR', BR+'|'+TN, 2, 240000000)],
 'harga perolehan baru Feb 218 jt, appraisal bekas 135 jt, jam PDI baru 5, rekondisi bekas 7 jt, BBN aktual baru 25,5 jt, BBN dalam OTR bekas 2,5 jt, rusak terima part 1%':
  [(K+'HARGA_PEROLEHAN', BR, 2, 218000000), (K+'HARGA_PEROLEHAN', BK, 1, 135000000), (K+'JAM_PDI', BR, None, 5), (K+'REKONDISI_UNIT', BK, None, 7000000),
   (K+'BBN_AKTUAL_UNIT', BR, None, 25500000), (K+'BBN_DALAM_OTR_UNIT', BK, None, 2500000), (K+'RUSAK_TERIMA_PCT', PT, None, .01)],
 'waktu tunggu baru 21, siklus part 14, pengaman bekas 20, stok tambahan baru Feb 10 hari, umur lama bekas 30%, NRV part 50%, opname part 1%, wholesale baru 60%, bunga wholesale 12%':
  [(K+'LEAD_TIME_PRINSIPAL', BR, None, 21), (K+'SIKLUS_PESAN_SKU', PT, None, 14), (K+'HARI_PENGAMAN_DASAR', BK, None, 20), (K+'HARI_STOK_TAMBAH', BR, 2, 10),
   (K+'PORSI_UMUR_LAMA', BK, None, .3), (K+'NRV_POTONGAN', PT, None, .5), (K+'SELISIH_OPNAME_PCT', PT, None, .01), (K+'PORSI_WHOLESALE', BR, None, .6),
   (K+'BUNGA_WHOLESALE', '', None, .12)],
 'capai target utama 80%, tarif rabat pendukung 2%, insentif baru 4 jt, hari tagih utama 60':
  [(K+'CAPAI_TARGET', UT, None, .8), (K+'TARIF_RABAT_TARGET', PD, None, .02), (K+'INSENTIF_TARGET_UNIT', BR, None, 4000000), (K+'HARI_TAGIH', UT, None, 60)],
 'unit masuk servis Mar 30, jam per garansi 3, kapasitas servis 1.750, jam hadir mekanik 160, tarif servis 200 rb, tarif garansi 170 rb, refund leasing 3%, nilai pembiayaan 190 jt, unit refund Feb 2':
  [(K+'UNIT_ENTRY_HARI', SV, 3, 30), (K+'JAM_PER_ENTRY', GR, None, 3), (K+'KAPASITAS_JASA', SV, None, 1750), (K+'JAM_HADIR_MEKANIK_BULAN', '', None, 160),
   (K+'TARIF_SERVIS', '', None, 200000), (K+'TARIF_GARANSI_ATPM', '', None, 170000), (K+'REFUND_LEASING_PCT', '', None, .03),
   (K+'NILAI_PEMBIAYAAN_UNIT', '', None, 190000000), (K+'UNIT_ENTRY_HARI', RF, 2, 2)],
 'tarif listrik 3 rb per jam alat, kapasitas normal 95%, pemenuhan baru leasing 85%, garansi bekas 3%, bahan bengkel servis 40 rb':
  [(E+'POOL_LISTRIK_TARIF', '', None, 3000), (E+'KAP_NORMAL', '', None, .95), (E+'PEMENUHAN', BR+'|'+LS, None, .85), (E+'GARANSI_PCT', BK, None, .03),
   (E+'BIAYA_JASA_UNIT', SV, None, 40000)],
 'volume +10%, harga -5%, harga beli +4%, upah +3%':
  [('L1.17.SKEN_VOL', '', None, .1), ('L1.17.SKEN_HARGA', '', None, -.05), ('L1.17.SKEN_BAHAN', '', None, .04), ('L1.17.SKEN_UPAH', '', None, .03)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/OPS-34/paket', '/home/claude/backtest/OPS-34/masukan', 'o34x.xlsx', 'o34x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='o34u') else 1)
