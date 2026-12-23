"""Uji ubah asumsi workbook PRD-06 3 bulan (data REKAAN). Butuh p06x.xlsx dan p06x.json (lihat uji_prd06.sh)."""
import sys, ubah_umum
K, E = 'L3.PRD06.', 'L2.E4.'
LB, LP, BM, BK = 'h=flok layer berjalan', 'h=flok layer pengganti', 'h=flok broiler mandiri', 'h=flok broiler kemitraan'
KASUS = {
 'chick-in: broiler mandiri Feb 20.000 ekor, pullet tambahan Mar 800, mati tiba kemitraan 1%, harga DOC mandiri Feb 7.500, bobot DOC 40 g':
  [(K+'EKOR_DITERIMA', BM, 2, 20000), (K+'EKOR_DITERIMA', LP, 3, 800), (K+'MATI_TIBA', BK, None, .01), (K+'HARGA_DOC', BM, 2, 7500), (K+'BOBOT_DOC_G', BM, None, 40)],
 'produksi telur: HDP layer Feb 78% di bawah standar, berat telur 60 g, fase produksi pengganti Mar 60%, HDP pengganti Mar 65%, retak layer 10%, besar 36%':
  [(K+'HDP', LB, 2, .78), (K+'BERAT_TELUR_G', LB, None, 60), (K+'FASE_PRODUKSI', LP, 3, .6), (K+'HDP', LP, 3, .65),
   (K+'BAURAN_GRADE', LB + '|p=telur retak dan reject', None, .1), (K+'BAURAN_GRADE', LB + '|p=telur grade besar', None, .36)],
 'pakan dan OVK: pakan layer 120 g, pakan broiler mandiri 90 g, obat broiler 0,1, vaksin chick-in kemitraan 3 dosis, harga pakan broiler Feb 8.600, bahan +4%':
  [(K+'PAKAN_G_EKOR_HARI', LB + '|m=pakan layer', 1, 120), (K+'PAKAN_G_EKOR_HARI', BM + '|m=pakan broiler', 1, 90), (K+'OVK_EKOR_HARI', BM + '|m=obat dan vitamin', None, .1),
   (K+'DOSIS_VAKSIN_MASUK', BK + '|m=vaksin', None, 3), (E+'HARGA_LOKAL', 'm=pakan broiler', 2, 8600), ('L1.17.SKEN_BAHAN', '', None, .04)],
 'kandang: tiga kandang broiler, kapasitas kandang layer 3.500, hari kosong broiler 5, borongan kandang layer 10/ekor-hari, utilisasi normal 80%':
  [(K+'JML_KANDANG', 's=kandang broiler', None, 3), (K+'KAP_KANDANG', 's=kandang layer', None, 3500), (K+'HARI_KOSONG_KDG', 's=kandang broiler', None, 5),
   (K+'UPAH_EKOR_HARI_TARIF', 's=kandang layer', None, 10), (E+'KAP_NORMAL', '', 1, .8)],
 'panen dan harga: afkir layer Feb 10%, panen mandiri Mar 50%, telur besar ritel Mar 32.000, umur stok telur sedang 6 hari, susut telur besar 2%, harga -5%':
  [(K+'PORSI_PANEN_AFKIR', LB, 2, .1), (K+'PORSI_PANEN_AFKIR', BM, 3, .5), (K+'HARGA_GRADE', 'p=telur grade besar|c=ritel modern', 3, 32000),
   (K+'UMUR_STOK_HARI', 'p=telur grade sedang', None, 6), (K+'SUSUT_STOK_PCT', 'p=telur grade besar', None, .02), ('L1.17.SKEN_HARGA', '', None, -.05)],
 'kemitraan dan kapitalisasi: tarif plasma 2.200/kg, bayar 21 hari, kapitalisasi pengganti Feb 70%, umur afkir layer 700 hari, mortalitas kemitraan 5%':
  [(K+'TARIF_PLASMA_KG', BK, None, 2200), (K+'HARI_BAYAR_PLASMA', '', None, 21), (K+'PORSI_KAPITAL_FASE', LP, 2, .7), (K+'UMUR_AFKIR_HARI', LB, None, 700),
   (K+'MORT_BULANAN', BK, None, .05)],
 'SDM dan pertumbuhan: jam orang layer 0,0015, luas kandang broiler 2.500 m2, ADG broiler mandiri 62 g, culling layer 1,5%, tarif jam harian 18 rb, upah +5%, energi +10%':
  [(K+'JAM_ORANG_EKOR_HARI_L3', LB, None, .0015), (K+'LUAS_KANDANG_FLOK', BM, None, 2500), (K+'ADG_G', BM, None, 62), (K+'CULL_BULANAN', LB, None, .015),
   ('L1.9.TARIF_JAM_HARIAN', '', None, 18000), ('L1.17.SKEN_UPAH', '', None, .05), ('L1.17.SKEN_ENERGI', '', None, .1)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/PRD-06/paket', '/home/claude/backtest/PRD-06/masukan', 'p06x.xlsx', 'p06x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='p06u') else 1)
