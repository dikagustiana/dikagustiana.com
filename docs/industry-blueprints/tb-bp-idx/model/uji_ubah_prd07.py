"""Uji ubah asumsi workbook PRD-07 3 bulan. Butuh p07x.xlsx dan p07x.json (lihat uji_prd07.sh)."""
import sys, ubah_umum
K, E = 'L3.PRD07.', 'L2.E4.'
SAPI, PERAH, KAMBING = 'h=kelompok penggemukan sapi', 'h=kelompok induk perah', 'h=kelompok kambing dan domba'
KASUS = {
 'ekor masuk: sapi Feb 150, induk perah Mar 10, mati saat tiba 3%, bobot kirim 410 kg, susut perjalanan 3%, harga bakalan 52 rb/kg':
  [(K+'EKOR_MASUK', SAPI, 2, 150), (K+'EKOR_MASUK', PERAH, 3, 10), (E+'MATI_TIBA_PCT', SAPI, None, .03), (K+'BOBOT_KIRIM', SAPI, None, 410),
   (K+'SUSUT_PERJALANAN', SAPI, None, .03), (K+'HARGA_BAKALAN_KG', SAPI, None, 52000)],
 'kematian dan culling: mortalitas sapi 1%, induk 0,5%, kambing 2,5%; culling kambing 3%, culling sapi nol':
  [(K+'MORT_BULANAN', SAPI, None, .01), (K+'MORT_BULANAN', PERAH, None, .005), (K+'MORT_BULANAN', KAMBING, None, .025), (K+'CULL_SAKIT', KAMBING, None, .03), (K+'CULL_SAKIT', SAPI, None, 0)],
 'pakan: bahan kering sapi 9,5 kg, konsentrat sapi 45%, harga konsentrat Feb 5.400, selisih pakai hijauan 8%, bahan +5%':
  [(K+'BK_EKOR_HARI', SAPI, None, 9.5), (K+'PORSI_RANSUM', SAPI + '|m=konsentrat', None, .45), (E+'HARGA_LOKAL', 'm=konsentrat', 2, 5400), (E+'SELISIH_PAKAI', 'm=hijauan', None, .08),
   ('L1.17.SKEN_BAHAN', '', None, .05)],
 'harga jual dan panen: ternak hidup ke pedagang 58 rb, susu mutu baik ke koperasi 9.900/liter, porsi jual sapi Mar 35%, kambing Feb 20%, karkas 55%, harga -4%':
  [(K+'HARGA_KG_TERNAK', 'p=ternak hidup jual|c=pedagang ternak dan jagal', None, 58000), (K+'HARGA_LITER_MUTU', 'p=susu segar mutu baik|c=pengolah susu dan koperasi', None, 9900),
   (K+'PORSI_JUAL', SAPI, 3, .35), (K+'PORSI_JUAL', KAMBING, 2, .2), (K+'PERSEN_KARKAS', '', None, .55), ('L1.17.SKEN_HARGA', '', None, -.04)],
 'tarif pool per ekor-hari: listrik 450, sanitasi Feb 150, dasar listrik 25 jt, energi +10%':
  [(E+'POOL_LISTRIK_TARIF', '', 1, 450), (E+'POOL_SANITASI_TARIF', '', 2, 150), (E+'POOL_LISTRIK_DASAR', '', None, 25e6), ('L1.17.SKEN_ENERGI', '', None, .1)],
 'upah: gaji pokok anak kandang 3,8 jt, tarif jam harian 20 rb, jam orang induk perah 0,4 per ekor-hari, borongan pen penggemukan 500, upah +5%':
  [('L1.9.GAJI_POKOK', 'k=LANGSUNG', None, 3.8e6), ('L1.9.TARIF_JAM_HARIAN', '', None, 20000), (K+'JAM_ORANG_EKOR_HARI_L3', PERAH, None, .4),
   (K+'UPAH_EKOR_HARI_TARIF', 's=pen penggemukan', None, 500), ('L1.17.SKEN_UPAH', '', None, .05)],
 'hasil dan pertumbuhan: susu induk 20 liter, laktasi induk 80%, ADG sapi 1,35 kg, volume +10%':
  [(K+'LITER_EKOR_LAKTASI', PERAH, None, 20), (K+'PORSI_LAKTASI', PERAH, None, .8), (K+'ADG_KG', SAPI, None, 1.35), ('L1.17.SKEN_VOL', '', None, .1)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/PRD-07/paket', '/home/claude/backtest/PRD-07/masukan', 'p07x.xlsx', 'p07x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='p07u') else 1)
