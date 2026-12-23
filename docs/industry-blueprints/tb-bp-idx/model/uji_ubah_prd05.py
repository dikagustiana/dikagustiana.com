"""Uji ubah asumsi workbook PRD-05 3 bulan (data REKAAN). Butuh p05x.xlsx dan p05x.json (lihat uji_prd05.sh)."""
import sys, ubah_umum
U, R, A = 'pakan unggas', 'pakan ruminansia', 'pakan akuakultur'
K = 'L3.PRD05.'
KASUS = {
 'harga jagung Feb 5,8 jt, susut air 6% sejak Jan, bahan bakar pengering 2.200': [(K+'HARGA_JAGUNG', '', 2, 5800000), (K+'KA_BAHAN', '', 1, .06),
                                                                                   (K+'HARGA_BBM_DRYER', '', None, 2200)],
 'formula: bungkil unggas 0,42, premix akuakultur 0,08, selisih dosing premix 2%': [(K+'PORSI_FORMULA', 'p=' + U + '|m=bungkil dan sumber protein', None, .42),
                                                                                    (K+'PORSI_FORMULA', 'p=' + A + '|m=premix dan aditif', None, .08),
                                                                                    (K+'SELISIH_DOSING', 'm=premix dan aditif', None, .02)],
 'laju pelet 2,6 t/jam, jam pelet unggas 1/2,6, henti pelet 15%': [(K+'LAJU_PELET', '', None, 2.6), ('L2.E3.JAM_MESIN_UNIT', 'p=' + U + '|s=pelet dan pendinginan', None, 1 / 2.6),
                                                                   (K+'HENTI_TAHAP', 's=pelet dan pendinginan', None, .15)],
 'shrink akuakultur 4%, fines unggas 8%, reject karung ruminansia 1%, overweight unggas 1%': [(K+'SHRINK', 'p=' + A, None, .04), (K+'FINES', 'p=' + U, None, .08),
                                                                                              (K+'REJECT_KARUNG', 'p=' + R, None, .01), (K+'OVERWEIGHT', 'p=' + U, None, .01)],
 'uap akuakultur 120 kg/t, harga uap 500, listrik giling unggas 15 kWh/t': [(K+'UAP_TON', 'p=' + A, None, 120), (K+'HARGA_ENERGI_L3', 'j=uap', None, 500),
                                                                             (K+'LISTRIK_GILING', 'p=' + U, None, 15)],
 'stok jagung 45 hari, stok jadi akuakultur 20 hari, karung akuakultur 40/t, harga karung 5.000': [(K+'HARI_STOK_BAHAN', 'm=jagung dan bahan kasar', None, 45),
                                                                                                   (K+'HARI_STOK_JADI', 'p=' + A, None, 20), (K+'KARUNG_TON', 'p=' + A, None, 40),
                                                                                                   (K+'HARGA_KARUNG', '', None, 5000)],
 'harga debu Mar 2,5 jt, debu ruminansia 2%, utilisasi normal 92%': [(K+'HARGA_DEBU', 'b=debu dan sisa giling', 3, 2500000), (K+'KOEF_DEBU', 'p=' + R, None, .02),
                                                                     (K+'KAP_NORMAL_L3', '', None, .92)],
 'volume +15%, harga bahan +5%, tarif pemeliharaan mesin per jam 25 rb': [('L1.17.SKEN_VOL', '', None, .15), ('L1.17.SKEN_BAHAN', '', None, .05),
                                                                           ('L2.E3.POOL_PEML_MESIN_TARIF', '', None, 25000)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/PRD-05/paket', '/home/claude/backtest/PRD-05/masukan', 'p05x.xlsx', 'p05x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='p05v') else 1)
