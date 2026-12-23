"""Uji ubah asumsi workbook OPS-50 3 bulan. Butuh o50x.xlsx dan o50x.json (lihat uji_ops50.sh)."""
import sys, ubah_umum
K, E = 'L3.OPS50.', 'L2.E8.'
AIR, PGN, MKR, KAL, KLN = 'p=uji air dan lingkungan', 'p=uji pangan dan pakan', 'p=uji mikrobiologi', 'p=kalibrasi alat', 'p=pemeriksaan klinik rujukan'
KORP, ORD, INS, KMT = 'c=kontrak korporasi', 'c=pelanggan per order', 'c=instansi pemerintah', 'c=klinik mitra'
GC, LC, AAS, ICP = 's=kromatograf gas', 's=kromatograf cair', 's=spektrometer serapan atom', 's=spektrometer plasma'
RG, KF = 'm=reagen kimia', 'm=kolom dan filter'
KASUS = {
 'sampel: air korporasi Feb 260, parameter pangan 7, tolak sampel mikrobiologi 6%, tolak klinik per order Mar 60, tolak air instansi Mar 0':
  [(K+'SAMPEL_MASUK', AIR + '|' + KORP, 2, 260), (K+'PARAM_PER_SAMPEL', PGN, None, 7), (K+'TOLAK_SAMPEL_PCT', MKR, None, .06),
   (K+'ORDER_TOLAK', KLN + '|' + ORD, 3, 60), (K+'ORDER_TOLAK', AIR + '|' + INS, 3, 0)],
 'harga: kalibrasi korporasi 340 rb, mikrobiologi per order 210 rb, diskon klinik mitra 20%, diskon air instansi 8%, skenario harga +5%':
  [(K+'HARGA_PARAMETER', KAL + '|' + KORP, None, 340000), (K+'HARGA_PARAMETER', MKR + '|' + ORD, None, 210000), (K+'DISKON_KONTRAK', KLN + '|' + KMT, None, .2),
   (K+'DISKON_KONTRAK', AIR + '|' + INS, None, .08), ('L1.17.SKEN_HARGA', '', None, .05)],
 'jam: preparasi air 1,5, run analis klinik 0,08, verifikasi kalibrasi 0,15, QC pangan 3 per batch, batch mikrobiologi 20, ulang hasil mikrobiologi 4%, ulang batch air 3%':
  [(K+'JAM_PREP_SAMPEL', AIR, None, 1.5), (K+'JAM_RUN_ANALIS', KLN, None, .08), (K+'JAM_VERIF_PARAM', KAL, None, .15), (K+'SAMPEL_QC_BATCH', PGN, None, 3),
   (K+'SAMPEL_BATCH', MKR, None, 20), (K+'ULANG_HASIL', MKR, None, .04), (K+'ULANG_BATCH', AIR, None, .03)],
 'sampling: sampel per order air 5, jarak kalibrasi 70 km, jam sampling pangan 4, biaya per km air 5.500, dinas air ditagih 60%':
  [(K+'SAMPEL_PER_ORDER', AIR, None, 5), (K+'KM_PER_ORDER', KAL, None, 70), (K+'JAM_SAMPLING_ORDER', PGN, None, 4), (K+'BIAYA_KM', AIR, None, 5500),
   (E+'TAGIH_DINAS_PCT', AIR, None, .6)],
 'instrumen: run air di kromatograf gas 0,12, kalibrasi kromatograf cair 30 jam, henti spektrometer serapan atom Feb 40 jam, spektrometer plasma 2 unit, tarif utilitas Jan 5.000':
  [(K+'JAM_RUN_PARAM', AIR + '|' + GC, None, .12), (K+'JAM_KALIBRASI', LC, None, 30), (K+'JAM_HENTI', AAS, 2, 40), (E+'UNIT_ALAT', ICP, None, 2),
   (E+'POOL_UTIL_OPS_TARIF', '', 1, 5000)],
 'bahan: reagen pangan 1,8 per sampel, standar kalibrasi 0,4, injeksi air 1,5, gas pangan 0,025, kolom klinik 0,001, kedaluwarsa reagen 8%, harga kolom Feb 3,8 jt, bahan +10%':
  [(K+'REAGEN_PER_SAMPEL', PGN, None, 1.8), (K+'STANDAR_PER_PARAM', KAL, None, .4), (K+'INJEKSI_PER_PARAM', AIR, None, 1.5), (K+'GAS_PER_INJEKSI', PGN, None, .025),
   (K+'KOLOM_PER_INJEKSI', KLN, None, .001), (K+'KEDALUWARSA_REAGEN', RG, None, .08), (E+'HARGA_LOKAL', KF, 2, 3800000), ('L1.17.SKEN_BAHAN', '', None, .1)],
 'engine dan umum: orang langsung 44, kapasitas normal 90%, porsi dikapitalisasi Feb 30%, uang muka instansi Mar 100 jt, lembur analis 200 jam, upah +4%':
  [('L1.9.HC_DASAR', 'k=LANGSUNG', 1, 44), (E+'KAP_NORMAL', '', None, .9), (E+'PORSI_KAPITAL', '', 2, .3), (E+'UM_KONTRAK_TERIMA', INS, 3, 1e8),
   (E+'JAM_LEMBUR', 'r=analis laboratorium', None, 200), ('L1.17.SKEN_UPAH', '', None, .04)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/OPS-50/paket', '/home/claude/backtest/OPS-50/masukan', 'o50x.xlsx', 'o50x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='o50u') else 1)
