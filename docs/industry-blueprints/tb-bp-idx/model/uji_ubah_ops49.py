"""Uji ubah asumsi workbook OPS-49 (rumah sakit, dua engine E5+E8) 3 bulan. Butuh o49x.xlsx dan o49x.json (lihat uji_ops49.sh).
Kasus 1 dan 2 mengubah aliran antar-engine (porsi biaya bersama, penjamin bersama di lapis umum, penjualan antar-engine yang
dieliminasi); kasus 3 sampai 5 menyentuh lapis khusus; kasus 6 lapis umum dan engine."""
import sys, ubah_umum
K, E5, E8 = 'L3.OPS49.', 'L2.E5.', 'L2.E8.'
STD, MNG, ICU = 't=kamar kelas standar', 't=kamar kelas menengah', 't=ruang intensif'
BPJS, ASR, PRS, UMM = 'c=pasien BPJS', 'c=asuransi swasta', 'c=perusahaan', 'c=pasien umum'
RJ, OPR, RAD = 'p=kunjungan rawat jalan', 'p=tindakan operasi', 'p=pemeriksaan radiologi'
KASUS = {
 'antar-engine: porsi biaya bersama rawat inap 60% layanan 40%, DSO perusahaan 60 hari, CKPN asuransi 2%, fee TPA asuransi 3%':
  [(K+'PORSI_BERSAMA_E5', '', None, .6), (K+'PORSI_BERSAMA_E8', '', None, .4), ('L1.14.DSO', PRS, 1, 60), ('L1.14.CKPN_PCT', ASR, None, .02),
   ('L1.8.KOMISI_PCT', ASR, None, .03)],
 'antar-engine: penjualan antar-engine dieliminasi (layanan ke rawat inap 10% kanal perusahaan, rawat inap ke layanan 5% pasien umum), porsi bersama tidak habis (45% + 50%)':
  [(E8+'PORSI_INTERNAL', PRS, None, .1), (E5+'PORSI_INTERNAL', UMM, None, .05), (K+'PORSI_BERSAMA_E8', '', None, .5)],
 'rawat inap: admisi standar BPJS Feb 400, lama rawat menengah 4 hari, paket BPJS standar 1,3 jt, klaim ditolak intensif BPJS 5%, tempat tidur tutup Feb 0, BOR normal 80%':
  [(K+'ADMISI', STD + '|' + BPJS, 2, 400), (K+'ALOS', MNG, None, 4), (K+'TARIF_PAKET_KASUS', STD + '|' + BPJS, None, 1300000), (K+'KLAIM_DITOLAK', ICU + '|' + BPJS, None, .05),
   (K+'TT_TUTUP', MNG, 2, 0), (K+'BOR_NORMAL', '', None, .8)],
 'biaya rawat inap: jam perawat intensif 12, BMHP intensif 12, harga makanan Feb 34 rb, gas medis intensif 6, jasa visite 70%, kebersihan 70 jt':
  [(K+'JAM_PERAWAT_HARI', ICU, None, 12), (K+'BMHP_HARI', ICU + '|m=BMHP bangsal', None, 12), (K+'HARGA_BMHP_BANGSAL', 'm=makanan pasien', 2, 34000),
   (K+'ENERGI_HARI', ICU + '|j=gas medis', None, 6), (K+'RASIO_JASA_VISITE', 'q=visite dokter rawat inap', None, .7), (K+'POOL_BERSIH_RS', '', None, 70000000)],
 'layanan: operasi BPJS Mar 150 tanpa ditolak, tarif operasi asuransi 14 jt, jasa medis rawat jalan 40%, jam dokter operasi 2,4, alat radiologi Feb 3 unit, belum klaim BPJS 30 hari':
  [(K+'PERMINTAAN_LAYANAN', OPR + '|' + BPJS, 3, 150), (K+'DITOLAK_LAYANAN', OPR + '|' + BPJS, 3, 0), (K+'TARIF_LAYANAN_RS', OPR + '|' + ASR, None, 14000000),
   (K+'RASIO_JASA_MEDIS', RJ, None, .4), (K+'JAM_PER_LAYANAN', OPR + '|r=dokter spesialis', None, 2.4), (K+'UNIT_ALAT_RS', 's=alat radiologi', 2, 3),
   (K+'HARI_BELUM_KLAIM', BPJS, None, 30)],
 'volume dan SDM: volume +10%, upah +5%, orang langsung 160, porsi perawat layanan 30%, utilitas per jam alat Feb 20 rb, harga obat Feb 85 rb':
  [('L1.17.SKEN_VOL', '', None, .1), ('L1.17.SKEN_UPAH', '', None, .05), ('L1.9.HC_DASAR', 'k=LANGSUNG', 1, 160), (K+'PORSI_PERAN', 'r=perawat poli dan penunjang', None, .3),
   (E8+'POOL_UTIL_OPS_TARIF', '', 2, 20000), (K+'HARGA_OBAT_BMHP', 'm=obat farmasi', 2, 85000)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/OPS-49/paket', '/home/claude/backtest/OPS-49/masukan', 'o49x.xlsx', 'o49x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='o49u') else 1)
