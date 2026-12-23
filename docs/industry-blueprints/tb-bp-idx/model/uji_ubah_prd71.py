"""Uji ubah asumsi workbook PRD-71 3 bulan. Butuh p71x.xlsx dan p71x.json (lihat uji_prd71.sh). Sebagian besar kasus menyentuh input lapis khusus."""
import sys, ubah_umum
K, E = 'L3.PRD71.', 'L2.E2.'
OWN, LIS, MKL = 'p=obat produksi sendiri', 'p=obat lisensi prinsipal', 'p=jasa produksi maklon'
DST, RS, APT, PMK = 'c=distributor', 'c=rumah sakit dan program jaminan', 'c=apotek dan klinik', 'c=pemberi maklon'
GRN, KMP, KMS = 's=granulasi dan pencampuran', 's=kompresi dan pengisian', 's=kemas'
KASUS = {
 'penjualan: obat sendiri distributor Feb 230 rb, lisensi RS Mar 45 rb, harga apotek lisensi Jan 95 rb, rabat RS 7%, retur distributor 2,5%, hari rabat 75':
  [(K+'VOL_JUAL_PC', OWN + '|' + DST, 2, 230000), (K+'VOL_JUAL_PC', LIS + '|' + RS, 3, 45000), (K+'HARGA_SALURAN', LIS + '|' + APT, 1, 95000),
   (K+'RABAT_SALURAN', OWN + '|' + RS, 1, .07), (K+'RETUR_SALURAN', LIS + '|' + DST, None, .025), (K+'HARI_RABAT', OWN, None, 75)],
 'royalti dan pengembangan: royalti 8%, minimum 700 jt (mengikat), hari bayar 60, porsi kapitalisasi 25%, masa amortisasi 36 bulan, sisa masa saldo awal 24':
  [(K+'ROYALTI_LISENSI', '', None, .08), (K+'ROYALTI_MINIMUM', '', None, 700000000), (K+'HARI_BAYAR_ROYALTI_LS', '', None, 60),
   (K+'PORSI_KAPITAL_PENG', '', None, .25), (K+'MASA_AMORT_PENG', '', None, 36), (E+'SISA_MASA_PENGEMBANGAN_AWAL', '', None, 24)],
 'bahan aktif impor dan kurs: nilai pabean 95 USD, bea 7,5%, kurs Feb 16.800, kurs catat 16.000, resep lisensi 0,0105 kg, hari stok bahan aktif 90':
  [(K+'HARGA_PABEAN_API', '', None, 95), (K+'TARIF_BEA_API', '', None, .075), ('L1.1.KURS', '', 2, 16800), (K+'KURS_CATAT', '', None, 16000),
   (K+'RESEP_LISENSI_API', '', None, .0105), (K+'DIO_BAHAN_M', 'm=bahan aktif impor', None, 90)],
 'tahap produksi: jam mesin kemas 0,0007, henti granulasi 20%, operator kemas 10, reject kompresi lisensi 3%, utilisasi normal 90%, shift cadangan kemas 1 berbiaya 150 jt':
  [(K+'JAM_MESIN_UNIT_PS', OWN + '|' + KMS, None, .0007), (K+'HENTI_TAHAP', GRN, None, .2), (K+'ORANG_TAHAP', KMS, None, 10),
   (K+'REJECT_PS', LIS + '|' + KMP, None, .03), (K+'KAP_NORMAL_PABRIK', '', None, .9), (E+'SHIFT_CADANGAN', KMS, None, 1), (E+'BIAYA_SHIFT_DASAR', KMS, None, 150000000)],
 'stok dan mutu: hari stok obat sendiri 50, rilis QA lisensi 20 hari, kedaluwarsa lisensi 1%, usang jadi sendiri 3%, usang kemasan 5%, hak kembali 60%, rework 2%':
  [(K+'DIO_JADI_PRODUK', OWN, None, 50), (K+'HARI_RILIS_QA', LIS, None, 20), (K+'KEDALUWARSA_PRODUK', LIS, None, .01), (K+'USANG_JADI', OWN, None, .03),
   (K+'USANG_BAHAN', 'm=kemasan primer dan sekunder', None, .05), (K+'HAK_KEMBALI', OWN, None, .6), (K+'REWORK_PRODUK', OWN, None, .02)],
 'overhead, energi, dan maklon: mutu dasar 800 jt, energi ruang bersih 500 jt, harga energi 1.900, energi granulasi 0,12, tarif maklon Mar 9.000, kemasan maklon 0,5, upah +5%':
  [(K+'MUTU_POOL', '', None, 800000000), (K+'ENERGI_POOL', '', None, 500000000), (K+'HARGA_ENERGI_J', 'j=listrik dan gas ruang bersih', None, 1900),
   (K+'ENERGI_PS', OWN + '|' + GRN + '|j=listrik dan gas ruang bersih', None, .12), (K+'HARGA_SALURAN', MKL + '|' + PMK, 3, 9000),
   (K+'RESEP_MAKLON_KMS', '', None, .5), ('L1.17.SKEN_UPAH', '', None, .05)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/PRD-71/paket', '/home/claude/backtest/PRD-71/masukan', 'p71x.xlsx', 'p71x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='p71u') else 1)
