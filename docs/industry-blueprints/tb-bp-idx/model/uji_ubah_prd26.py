"""Uji ubah asumsi workbook PRD-26 3 bulan. Butuh p26x.xlsx dan p26x.json (lihat uji_prd26.sh). Sebagian besar kasus menyentuh input lapis khusus."""
import sys, ubah_umum
K, E = 'L3.PRD26.', 'L2.E2.'
KMS, LBL, BKU = 'p=kemasan karton lipat', 'p=label dan stiker', 'p=cetak komersial dan buku'
KASUS = {
 'job dan plate: up kemasan 8, pcs per job label 30 rb, plate per job buku 10, plate ulang kemasan 1, tinta per lembar label 0,002':
  [(K+'UP', KMS, None, 8), (K+'PCS_PER_JOB', LBL, None, 30000), (K+'PLATE_PER_JOB', BKU, None, 10), (K+'PLATE_ULANG', KMS, None, 1),
   (K+'TINTA_LEMBAR', LBL, None, .002)],
 'mesin cetak: lembar per jam kemasan 4.500, make-ready buku 4 jam, setup cetak 12 kali, shift cadangan cetak 2, biaya shift 45 jt':
  [(K+'LEMBAR_PER_JAM', KMS, None, 4500), (K+'JAM_MR_JOB', BKU, None, 4), (K+'SETUP_KALI', 's=cetak', None, 12), (E+'SHIFT_CADANGAN', 's=cetak', None, 2),
   (E+'BIAYA_SHIFT_DASAR', 's=cetak', None, 45e6)],
 'waste: make-ready label 8%, rusak jalan kemasan 4%, cetak ulang buku 3%, waste finishing kemasan 5%, rework buku 0%':
  [(K+'WASTE_MAKE_READY', LBL, None, .08), (K+'WASTE_JALAN', KMS, None, .04), (K+'CETAK_ULANG_PCT', BKU, None, .03),
   (K+'REJECT_LAIN', KMS + '|s=finishing', None, .05), (K+'REWORK_L3', BKU, None, 0)],
 'harga dan penjualan: harga kemasan 1.250, revisi ditagih buku 4, tarif revisi kemasan 500 rb, potongan penerbit 20%, retur buku penerbit 5%, harga kertas Feb 3.200':
  [(K+'HARGA_PCS', KMS, None, 1250), (K+'REVISI_DITAGIH', BKU, None, 4), (K+'TARIF_REVISI', KMS, None, 500000), (K+'DISKON_KANAL', 'c=penerbit dan agen', None, .2),
   (K+'RETUR_KANAL', BKU + '|c=penerbit dan agen', None, .05), (K+'HARGA_BAHAN_L3', 'm=kertas dan karton', 2, 3200)],
 'finishing dan afal: film kemasan 0,08, lem buku 0,02, subkon buku 0,5, karton label 1/2000, afal kemasan terjual 50% pada 60':
  [(K+'FILM_PCS', KMS, None, .08), (K+'LEM_PCS', BKU, None, .02), (K+'SUBKON_PCS', BKU, None, .5), (K+'KARTON_PCS', LBL, None, .0005),
   (K+'AFAL_JUAL_PCT', KMS, None, .5), (K+'NRV_AFAL', KMS, None, 60)],
 'overhead, upah, stok: utilisasi normal 95%, porsi variabel listrik 70%, borongan finishing 6, jam orang uji buku 0,005, hari stok kertas 30, hari jadi buku 25, volume +10%':
  [(K+'UTIL_NORMAL', '', None, .95), (K+'POOL_VAR_L3', 'g=listrik pabrik', None, .7), (K+'TARIF_BORONG_L3', 's=finishing', None, 6),
   (K+'JAM_ORANG_STD', BKU + '|s=uji dan kemas', None, .005), (K+'HARI_STOK', 'm=kertas dan karton', None, 30), (K+'HARI_FG', BKU, None, 25), ('L1.17.SKEN_VOL', '', None, .1)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/PRD-26/paket', '/home/claude/backtest/PRD-26/masukan', 'p26x.xlsx', 'p26x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='p26u') else 1)
