"""Uji ubah asumsi workbook PRD-57 3 bulan (data REKAAN). Butuh p57x.xlsx dan p57x.json (lihat uji_prd57.sh)."""
import sys, ubah_umum
K = 'L3.PRD57.'
OIL, GAS = 'p=minyak mentah', 'p=gas bumi'
CRUDE, PIPA, LNG = 'c=pembeli minyak mentah', 'c=pembeli gas pipa', 'c=kargo LNG'
ANGKAT, FAS = 's=angkat sumur dan pemisahan', 's=pengolahan fasilitas dan titik serah'
KASUS = {
 'harga minyak Feb 60 USD, premi LNG 12%, DMO gas 40%, harga domestik minyak 55 USD, eskalasi gas 1%':
     [(K+'HARGA_REF_USD', OIL, 2, 60), (K+'PREMI_KANAL', GAS + '|' + LNG, None, .12), (K+'DMO_PCT', GAS, None, .4), (K+'HARGA_DOMESTIK_USD', OIL, None, 55),
      (K+'ESK_HARGA', GAS, None, .01)],
 'bagi hasil: gross split 60%, bagian ekuitas 25%, biaya pulih Mar 70 M (kena batas 50%), tahap pertama 20%, komponen GS minyak 10%':
     [(K+'BOBOT_GS', '', None, .6), (K+'BAGIAN_KONTR_EKUITAS', '', None, .25), (K+'BIAYA_PULIH_RP', '', 3, 70000000000), (K+'BATAS_PULIH_PCT', '', None, .5),
      (K+'FTP_PCT', '', None, .2), (K+'KOMPONEN_GS', OIL, None, .1)],
 'lifting: minyak Jan overlifting 15%, porsi gas pipa 50% dan LNG 50%, DCQ 8.000, gas susulan Mar 20.000, kedaluwarsa Mar 5.000':
     [(K+'DEV_LIFT', CRUDE, 1, .15), (K+'SHARE_KANAL', GAS + '|' + PIPA, None, .5), (K+'SHARE_KANAL', GAS + '|' + LNG, None, .5), (K+'DCQ_HARIAN', '', None, 8000),
      (K+'PULIH_TOP_VOL', '', 3, 20000), (K+'LAPSE_TOP_VOL', '', 3, 5000)],
 'lapangan: laju minyak 3.500, penurunan gas 3%/bulan, tambahan laju minyak Mar 800, hak partisipasi 50%, cadangan dikembangkan minyak Mar 6 jt boe':
     [(K+'LAJU_AWAL', OIL, None, 3500), (K+'TURUN_BULANAN', GAS, None, -.03), (K+'TAMBAH_LAJU', OIL, 3, 800), (K+'HAK_PARTISIPASI', '', None, .5),
      (K+'CAD_DEV_AWAL', OIL, 3, 6000000)],
 'aset migas: nilai terpulihkan Mar 1.450 M (penurunan nilai), sumur kering Mar 5 M, sumur sukses Feb 20 M, fasilitas 10 M, perawatan dikapitalisasi 70%':
     [(K+'NILAI_PULIH', '', 3, 1450000000000), (K+'HAPUS_SUMUR', '', 3, 5000000000), (K+'PINDAH_AID', '', 2, 20000000000), (K+'CAPEX_FASILITAS', '', 1, 10000000000), (K+'CAPEX_FASILITAS', '', 2, 10000000000), (K+'CAPEX_FASILITAS', '', 3, 10000000000),
      (K+'KAPITAL_PCT', '', None, .7)],
 'pembongkaran: estimasi 500 M, faktor nilai kini 40%, akresi 0,8%, realisasi Feb 3 M, porsi dana 60%':
     [(K+'ESTIMASI_BONGKAR', '', None, 500000000000), (K+'FAKTOR_NK', '', None, .4), (K+'TARIF_AKRESI', '', None, .008), (K+'REALISASI_BONGKAR', '', 2, 3000000000),
      (K+'PORSI_DANA', '', None, .6)],
 'fasilitas dan biaya angkat: jam angkat minyak 0,02, henti fasilitas Feb 30%, kapasitas normal 95%, jasa gas 0,25, tarif jasa 110 rb, gas bakar 120 rb':
     [(K+'JAM_FAS_UNIT', OIL + '|' + ANGKAT, None, .02), (K+'HENTI_FAS', FAS, 2, .3), (K+'KAP_NORMAL_FAS', '', None, .95), (K+'RESEP_JASA', GAS, None, .25),
      (K+'TARIF_JASA', '', None, 110000), (K+'HARGA_GAS_BAKAR', '', None, 120000)],
 'mitra dan royalti: cash call 50%, hari tagih mitra 45, ECL 5%, royalti minyak 8%, rezim non-bagi-hasil gas 50%, hari bayar royalti 45':
     [(K+'CASH_CALL_PCT', '', None, .5), (K+'HARI_TAGIH_MITRA', '', None, 45), (K+'ECL_PCT', '', None, .05), (K+'TARIF_ROYALTI', OIL, None, .08),
      (K+'REZIM_NON_BH', GAS, None, .5), (K+'HARI_BAYAR_ROY', '', None, 45)],
 'volume +10%, harga -10%, tarif pemeliharaan fasilitas per jam 900 rb': [('L1.17.SKEN_VOL', '', None, .1), ('L1.17.SKEN_HARGA', '', None, -.1),
                                                                         ('L2.E3.POOL_PEML_MESIN_TARIF', '', None, 900000)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/PRD-57/paket', '/home/claude/backtest/PRD-57/masukan', 'p57x.xlsx', 'p57x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='p57v') else 1)
