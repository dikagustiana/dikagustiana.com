"""Uji ubah asumsi workbook OPS-42 (dua engine) 3 bulan. Butuh o42x.xlsx dan o42x.json (lihat uji_ops42.sh).
Kasus 1 dan 2 mengubah aliran antar-engine (volume depot -> trip armada lewat isi per trip, susut angkut, kapasitas isi, alokasi pemasok;
porsi biaya bersama, termasuk yang tidak habis); kasus 3 sampai 6 menyentuh lapis khusus dan engine; kasus 7 modal kerja dan skenario."""
import sys, ubah_umum
K, E6, E1 = 'L3.OPS42.', 'L2.E6.', 'L2.E1.'
BBM, LPG, CUR = 'p=BBM industri', 'p=LPG tabung', 'p=gas curah'
IND, AGN = 'c=pelanggan industri', 'c=agen dan pangkalan'
TKI, GAS, TAB = 'v=truk tangki BBM', 'v=truk dan skid gas', 'v=tabung beredar'
UT, PD = 'r=pemasok utama', 'r=pemasok pendukung'
KASUS = {
 'antar-engine: isi per trip tangki industri 9.000 liter, susut angkut BBM 0,3%, LPG agen Feb 360 rb kg, porsi bersama depot 30% dan armada 70%':
  [(K+'ISI_PER_TRIP', TKI + '|' + IND, None, 9000), (K+'SUSUT_ANGKUT_PCT', BBM, None, .003), (K+'VOLUME_DIBUTUHKAN', LPG + '|' + AGN, 2, 360000),
   (K+'PORSI_BERSAMA_DEPOT', '', None, .3), (K+'PORSI_BERSAMA_ARMADA', '', None, .7)],
 'antar-engine: kapasitas isi truk gas 3.500 kg (mengikat isi industri), alokasi LPG Mar 450 rb kg, trip per hari truk gas 1,8, porsi bersama tidak habis (depot 45%, armada 50%)':
  [(K+'KAP_ISI', GAS, None, 3500), (K+'ALOKASI_PEMASOK', LPG, 3, 450000), (K+'TRIP_PER_HARI', GAS, None, 1.8),
   (K+'PORSI_BERSAMA_DEPOT', '', None, .45), (K+'PORSI_BERSAMA_ARMADA', '', None, .5)],
 'depot: harga beli BBM Feb 13.600, harga jual LPG agen Mar 12.700, susut terima LPG 0,3%, susut tangki gas curah 0,2%, hari pengaman BBM 3, kapasitas tangki 800 rb, utilisasi normal depot 85%':
  [(K+'HARGA_BELI', BBM, 2, 13600), (K+'HARGA_JUAL', LPG + '|' + AGN, 3, 12700), (K+'SUSUT_TERIMA_PCT', LPG, None, .003), (K+'SUSUT_TANGKI_PCT', CUR, None, .002),
   (K+'HARI_PENGAMAN', BBM, None, 3), (K+'KAP_TANGKI', '', None, 800000), (K+'UTIL_NORMAL_DEPOT', '', None, .85)],
 'pemasok: porsi gas curah 70/30, klaim ditolak pemasok utama 50%, hari tagih pendukung 60, uang muka tebusan utama Feb 3 M, rabat beli 0,5%, lead time LPG 3 hari, listrik depot 30 jt':
  [(K+'PORSI_PEMASOK', CUR + '|' + UT, None, .7), (K+'PORSI_PEMASOK', CUR + '|' + PD, None, .3), (K+'KLAIM_DITOLAK_PCT', UT, None, .5), (K+'HARI_TAGIH_KLAIM', PD, None, 60),
   (K+'UANG_MUKA_TEBUSAN', UT, 2, 3000000000), (E1+'RABAT_BELI_PCT', UT, None, .005), (K+'LEAD_TIME_TEBUS', LPG, None, 3), (K+'LISTRIK_DEPOT', '', None, 30000000)],
 'armada truk: 2 truk tangki masuk Feb, hari servis tangki Mar 3, jarak trip gas agen 55 km, kosong balik tangki 40%, solar Feb 13.500, konsumsi tangki 0,33, premi asuransi tangki 20 jt, uang jalan tangki industri 300 rb':
  [(K+'UNIT_MASUK', TKI, 2, 2), (K+'HARI_SERVIS', TKI, 3, 3), (K+'KM_TRIP', GAS + '|' + AGN, None, 55), (K+'KOSONG_BALIK', TKI, None, .4), (K+'HARGA_SOLAR', '', 2, 13500),
   (K+'KONSUMSI_SOLAR', TKI, None, .33), (K+'PREMI_ASURANSI', TKI, None, 20000000), (K+'UJ_TRIP', TKI + '|' + IND, None, 300000)],
 'tabung: 500 tabung masuk Feb, 80 keluar Mar, tabung keluar industri Mar 3.000, kembali agen Feb 450, servis tabung 4.000, harga tabung baru 1,5 jt, premi asuransi tabung 40 rb, utilisasi normal armada 85%':
  [(K+'UNIT_MASUK', TAB, 2, 500), (K+'UNIT_KELUAR', TAB, 3, 80), (K+'TABUNG_KELUAR', IND, 3, 3000), (K+'TABUNG_KEMBALI', AGN, 2, 450), (E6+'SERVIS_BULAN_UNIT', TAB, None, 4000),
   (E6+'HARGA_UNIT', TAB, None, 1500000), (K+'PREMI_ASURANSI', TAB, None, 40000), (K+'UTIL_NORMAL_ARMADA', '', None, .85)],
 'modal kerja dan skenario: DSO industri 35, hari utang bahan 10, uang muka agen Feb 300 jt, harga jual +2%, upah +5%, bahan +1%':
  [('L1.14.DSO', IND, 1, 35), ('L1.14.DPO_BAHAN', '', 1, 10), ('L1.14.UM_PELANGGAN', AGN, 2, 300000000), ('L1.17.SKEN_HARGA', '', None, .02),
   ('L1.17.SKEN_UPAH', '', None, .05), ('L1.17.SKEN_BAHAN', '', None, .01)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/OPS-42/paket', '/home/claude/backtest/OPS-42/masukan', 'o42x.xlsx', 'o42x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='o42u') else 1)
