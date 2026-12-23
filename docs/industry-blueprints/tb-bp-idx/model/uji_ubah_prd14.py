"""Uji ubah asumsi workbook PRD-14 3 bulan (data REKAAN). Butuh p14x.xlsx dan p14x.json (lihat uji_prd14.sh)."""
import sys, ubah_umum
K = 'L3.PRD14.'
SK, SC, AAC, MOR = 'p=semen kantong', 'p=semen curah', 'p=bata ringan AAC', 'p=mortar instan'
KASUS = {
 'harga batubara Mar 1,6 jt, nilai kalor Feb 4,6 jt kkal/t, panas spesifik semen kantong 820 rb kkal/t':
     [(K+'HARGA_BATUBARA', '', 3, 1600000), (K+'NILAI_KALOR', '', 2, 4600000), (K+'PANAS_SPESIFIK', SK, None, 820000)],
 'klinker beli semen kantong Jan 25%, harga klinker beli Mar 950 rb, aditif kantong 22%, gypsum curah 5%, rendemen klinker fisik curah 0,60':
     [(K+'PORSI_KLINKER_BELI', SK, 1, .25), (K+'HARGA_KLINKER_BELI', '', 3, 950000), (K+'PORSI_ADITIF', SK, None, .22), (K+'PORSI_GYPSUM', SC, None, .05),
      (K+'REND_KLINKER_FISIK', SC, None, .6)],
 'jam kiln semen kantong Feb 0,03, henti kiln 15%, utilisasi normal 90%': [(K+'JAM_KILN', SK, 2, .03), (K+'HENTI_KILN', '', None, .15), (K+'KAP_NORMAL_L3', '', None, .9)],
 'reject bata ringan 5%, reject terjual 6%, harga reject Mar 80 rb, olah reject 10%, siklus autoklaf 0,005 per m3':
     [(K+'REJECT_AAC', AAC, None, .05), (K+'KOEF_REJECT', AAC, None, .06), (K+'HARGA_IKUTAN_L3', 'b=reject bata ringan dan sisa produk', 3, 80000),
      (K+'BIAYA_OLAH_IKUTAN', 'b=reject bata ringan dan sisa produk', None, .1), (K+'SIKLUS_UNIT', AAC, None, .005)],
 'isi sak semen 40 kg, kantong pecah 3%, harga kantong 5.000, rendemen pengantongan 99%, susut opname mortar 1%':
     [(K+'ISI_SAK', SK, None, .04), (K+'PECAH_PCT', SK, None, .03), (K+'HARGA_KANTONG', '', None, 5000), (K+'REND_PACK', SK, None, .99),
      (K+'SUSUT_OPNAME', MOR, None, .01)],
 'biaya tambang 45 rb, refaksi batu kapur 8%, susut penggilingan bahan baku 4%, listrik penggilingan semen kantong 45 kWh, stok klinker beli 30 hari':
     [(K+'BIAYA_QUARRY', '', None, 45000), (K+'REFAKSI_BAHAN', 'm=batu kapur dan tanah liat', None, .08), (K+'LOSS_RAW', SK, None, .04),
      (K+'LISTRIK_FINISH', SK, None, 45), (K+'HARI_STOK_BAHAN', 'm=klinker beli', None, 30)],
 'semen per m3 bata ringan 0,09, pasir mortar 0,8, rendemen mortar 97%, bahan bakar boiler 11.000, jam orang pencetakan 0,35, stok jadi bata ringan 15 hari':
     [(K+'SEMEN_M3', AAC, None, .09), (K+'PASIR_M3', MOR, None, .8), (K+'LOSS_MORTAR', MOR, None, .97), (K+'HARGA_BBM_BOILER', '', None, 11000),
      (K+'JAM_ORANG_TAHAP', AAC + '|s=pencetakan bata ringan', None, .35), (K+'HARI_STOK_JADI', AAC, None, 15)],
 'volume +10%, harga -5%, tanpa shift cadangan pengantongan, tarif pemeliharaan mesin per jam mesin 200 rb':
     [('L1.17.SKEN_VOL', '', None, .1), ('L1.17.SKEN_HARGA', '', None, -.05), ('L2.E3.SHIFT_CADANGAN', 's=pengantongan atau curah', None, 0),
      ('L2.E3.POOL_PEML_MESIN_TARIF', '', None, 200000)],
 'tarif borongan per produk semen curah 900, tarif borongan pengantongan (kantong) 3.000':
     [('L2.E3.TARIF_BORONG_PRODUK', SC + '|s=pengantongan atau curah', None, 900), ('L2.E3.TARIF_BORONG', 's=pengantongan atau curah', None, 3000)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/PRD-14/paket', '/home/claude/backtest/PRD-14/masukan', 'p14x.xlsx', 'p14x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='p14v') else 1)
