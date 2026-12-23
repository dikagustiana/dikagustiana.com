"""Uji ubah asumsi workbook OPS-32 3 bulan (data REKAAN, tanpa kunci). Butuh o32x.xlsx dan o32x.json (lihat uji_ops32.sh).
Sebagian besar kasus menyentuh input lapis khusus OPS-32."""
import sys, ubah_umum
K, E = 'L3.OPS32.', 'L2.E1.'
PS, TV, RT, KM = 'p=ponsel', 'p=televisi dan audio', 'p=peralatan rumah tangga', 'p=komputer dan aksesoris'
TN, PB, KB = 'c=tunai dan kartu', 'c=cicilan lewat pembiayaan', 'c=cicilan kartu bank'
UT, PD = 'r=distributor utama', 'r=distributor pendukung'
SV, GT, PA = 'v=servis berbayar', 'v=garansi tambahan', 'v=pemasangan dan aksesoris'
KASUS = {
 'toko Mar 10, ponsel tunai per toko Feb 100, harga televisi pembiayaan Jan 5,6 jt, diskon tunai rumah tangga 5%':
  [(K+'JUMLAH_TOKO', '', 3, 10), (K+'UNIT_PER_TOKO_MODEL', PS+'|'+TN, 2, 100), (K+'HARGA_DAFTAR', TV+'|'+PB, 1, 5600000), (K+'DISKON_PELANGGAN', RT+'|'+TN, None, .05)],
 'waktu tunggu ponsel 10, siklus rumah tangga 21, pengaman televisi 10, stok tambahan rumah tangga Feb 5, rusak terima televisi 2%, kurang terima komputer 1%, opname ponsel 1%, umur lama komputer 30%, penurunan harga ponsel Mar 400 rb':
  [(K+'LEAD_TIME_PRINSIPAL', PS, None, 10), (K+'SIKLUS_PESAN_SKU', RT, None, 21), (K+'HARI_PENGAMAN_DASAR', TV, None, 10), (K+'HARI_STOK_TAMBAH', RT, 2, 5),
   (K+'RUSAK_TERIMA_PCT', TV, None, .02), (K+'KURANG_TERIMA_PCT', KM, None, .01), (K+'SELISIH_OPNAME_PCT', PS, None, .01), (K+'PORSI_UMUR_LAMA', KM, None, .3),
   (K+'PENURUNAN_HARGA_UNIT', PS, 3, 400000)],
 'capai target utama 80%, tarif rabat pendukung 3%, insentif rumah tangga nol, price protection ponsel Feb 50 rb, televisi Mar 100 rb, hari tagih utama 60':
  [(K+'CAPAI_TARGET', UT, None, .8), (K+'TARIF_RABAT_TARGET', PD, None, .03), (K+'INSENTIF_TARGET_UNIT', RT, None, 0), (K+'PP_DITERIMA_UNIT', PS, 2, 50000),
   (K+'PP_DITERIMA_UNIT', TV, 3, 100000), (K+'HARI_TAGIH', UT, None, 60)],
 'attach garansi tambahan 25%, tarif servis 300 rb, jam pemasangan 1,5, jam teknisi per bulan 160, suku cadang garansi 80 rb, unit servis garansi televisi Feb 20, kirim servis ponsel 100 rb':
  [(K+'ATTACH_RATE', GT, None, .25), (K+'TARIF_PAKET', SV, None, 300000), (K+'JAM_TEKNISI', PA, None, 1.5), (K+'JAM_TEKNISI_BULAN', '', None, 160),
   (K+'SUKU_CADANG_UNIT', GT, None, 80000), (K+'UNIT_SERVIS_GARANSI', TV, 2, 20), (K+'KIRIM_SERVIS_UNIT', PS, None, 100000)],
 'MDR kartu bank 3,5%, MDR tunai dan kartu 1%, subsidi pembiayaan 250 rb, subsidi kartu bank nol, uang muka pembiayaan 30%':
  [(K+'MDR_PCT', KB, None, .035), (K+'MDR_PCT', TN, None, .01), (K+'SUBSIDI_CICILAN_UNIT', PB, None, 250000), (K+'SUBSIDI_CICILAN_UNIT', KB, None, 0),
   (K+'UANG_MUKA_PCT', PB, None, .3)],
 'tarif listrik 15 rb per jam alat, kapasitas normal 95%, kapasitas ambil dan kemas 9 unit per jam, harga beli komputer mulai Feb 6,3 jt':
  [(E+'POOL_LISTRIK_TARIF', '', None, 15000), (E+'KAP_NORMAL', '', None, .95), (E+'KAP_JAM', 's=ambil dan kemas', None, 9), (E+'HARGA_LOKAL', KM, 2, 6300000)],
 'volume +10%, harga -5%, harga beli +4%, upah +3%':
  [('L1.17.SKEN_VOL', '', None, .1), ('L1.17.SKEN_HARGA', '', None, -.05), ('L1.17.SKEN_BAHAN', '', None, .04), ('L1.17.SKEN_UPAH', '', None, .03)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/OPS-32/paket', '/home/claude/backtest/OPS-32/masukan', 'o32x.xlsx', 'o32x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='o32u') else 1)
