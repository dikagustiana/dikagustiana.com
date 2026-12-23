"""Uji ubah asumsi workbook PRD-11 3 bulan (data REKAAN). Butuh p11x.xlsx dan p11x.json (lihat uji_prd11.sh)."""
import sys, ubah_umum
K = 'L3.PRD11.'
BR, TP = 'p=beras sosoh kemasan', 'p=tepung terigu kemasan'
KASUS = {
 'refraksi gabah Mar 10%, harga gabah Feb 8.000, harga gandum 5.800': [(K+'REFRAKSI_GABAH', '', 3, .1), (K+'HARGA_GABAH', '', 2, 8000), (K+'HARGA_GANDUM', '', None, 5800)],
 'susut kering beras Jan 6%, rendemen roller tepung 72%, beras kepala 80%': [(K+'SUSUT_KERING', BR, 1, .06), (K+'REND_GILING', TP, None, .72), (K+'PORSI_KEPALA', BR, None, .8)],
 'sekam 22%, dedak 10%, bran dan pollard 23%, beras patah 18%': [(K+'KOEF_SEKAM', BR, None, .22), (K+'KOEF_DEDAK', BR, None, .1), (K+'KOEF_BRAN', TP, None, .23),
                                                                (K+'KOEF_PATAH', BR, None, .18)],
 'jam pengering beras Mar +26%, tanpa shift cadangan, utilisasi normal 90%': [(K+'JAM_KERING', BR, 3, .0012), ('L2.E3.SHIFT_CADANGAN', 's=pembersihan dan pengeringan', None, 0),
                                                                             (K+'KAP_NORMAL_L3', '', None, .9)],
 'isi sak beras 10 kg, sak rusak tepung 3%, harga sak 2.500, kelebihan isi beras 1%': [(K+'ISI_SAK', BR, None, 10), (K+'SAK_RUSAK', TP, None, .03),
                                                                                       (K+'HARGA_KARUNG', '', None, 2500), (K+'SELISIH_ISI', BR, None, .01)],
 'harga beras patah Mar 7.000, olah dedak 15%, stok jadi tepung 15 hari, susut opname beras 1%': [(K+'HARGA_IKUTAN_L3', 'b=beras patah', 3, 7000),
      (K+'BIAYA_OLAH_IKUTAN', 'b=dedak', None, .15), (K+'HARI_STOK_JADI', TP, None, 15), (K+'SUSUT_OPNAME', BR, None, .01)],
 'BBM pengering 0,06, listrik 1.700/kWh, listrik roller tepung 0,07, henti pengeringan 15%, jam orang sortasi beras 0,003':
     [(K+'BBM_KERING', BR, None, .06), (K+'HARGA_ENERGI_L3', 'j=listrik', None, 1700), (K+'LISTRIK_GILING', TP, None, .07),
      (K+'HENTI_TAHAP', 's=pembersihan dan pengeringan', None, .15), (K+'JAM_ORANG_TAHAP', BR + '|s=sortasi dan grading', None, .003)],
 'volume +15%, harga -3%, tarif pemeliharaan mesin per jam mesin 40 rb': [('L1.17.SKEN_VOL', '', None, .15), ('L1.17.SKEN_HARGA', '', None, -.03),
                                                                         ('L2.E3.POOL_PEML_MESIN_TARIF', '', None, 40000)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/PRD-11/paket', '/home/claude/backtest/PRD-11/masukan', 'p11x.xlsx', 'p11x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='p11v') else 1)
