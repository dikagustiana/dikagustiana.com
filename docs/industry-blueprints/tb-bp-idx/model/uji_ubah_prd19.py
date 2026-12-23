"""Uji ubah asumsi workbook PRD-19 3 bulan (data REKAAN). Butuh p19x.xlsx dan p19x.json (lihat uji_prd19.sh)."""
import sys, ubah_umum
K = 'L3.PRD19.'
KK, KG = 'p=kertas kemasan', 'p=karton gelombang'
KONV, PENG = 'c=pabrik karton dan konverter', 'c=pabrik pengguna kemasan'
KASUS = {
 'harga dasar kertas ke konverter 8,9 jt, grade utama kertas 85%, potongan grade kedua karton 25%':
     [(K+'HARGA_DASAR', KK + '|' + KONV, None, 8900000), (K+'PORSI_GRADE_A', KK, None, .85), (K+'DISKON_GRADE_B', KG, None, .25)],
 'kadar air OCC 14%, sampah 11%, rendemen mesin 94%, broke 5%, harga OCC Feb 3,4 jt, potongan lot 4%':
     [(K+'KADAR_AIR', KK, None, .14), (K+'SAMPAH_PCT', KK, None, .11), (K+'REND_MESIN', KK, None, .94), (K+'BROKE_PCT', KK, None, .05),
      (K+'HARGA_OCC', '', 2, 3400000), (K+'POTONGAN_LOT', 'm=kertas bekas OCC', None, .04)],
 'mesin kertas lebih lambat 150 m/menit, henti mesin 18%, kapasitas normal 90% (menganggur lebih besar)':
     [(K+'KECEPATAN', KK, None, 150), (K+'HENTI_MESIN', '', None, .18), (K+'KAP_NORMAL_L3', '', None, .9)],
 'uap 2,6 t/t, rasio uap 5, susut uap 12%, harga bahan bakar 1,5 jt, listrik mesin 420 kWh, tarif listrik 1.600':
     [(K+'UAP_TON', KK, None, 2.6), (K+'RASIO_UAP', '', None, 5), (K+'SUSUT_UAP', '', None, .12), (K+'HARGA_BBM', '', None, 1500000),
      (K+'LISTRIK_MESIN', KK, None, 420), (K+'HARGA_LISTRIK', '', None, 1600)],
 'converting: gramatur lapis 600, take-up 1,25, rendemen 90%, trim 7%, jam 1,05 (shift tambahan juga Feb), lem 0,05, harga roll 8,2 jt':
     [(K+'GSM_LAPIS', KG, None, 600), (K+'TAKE_UP', KG, None, 1.25), (K+'REND_CONV', KG, None, .9), (K+'TRIM_CONV', KG, None, .07),
      (K+'JAM_CONV', KG, None, 1.05), (K+'LEM_TON', KG, None, .05), (K+'HARGA_ROLL', '', None, 8200000)],
 'stok kertas 20 hari, stok OCC Mar 35 hari, susut opname karton 1%, harga afal Mar 2,8 jt, olah afal 15%, trim rewinding 3%':
     [(K+'HARI_STOK_JADI', KK, None, 20), (K+'HARI_STOK_BAHAN', 'm=kertas bekas OCC', 3, 35), (K+'SUSUT_OPNAME', KG, None, .01),
      (K+'HARGA_IKUTAN_L3', 'b=afal kertas dan trim', 3, 2800000), (K+'BIAYA_OLAH_IKUTAN', 'b=afal kertas dan trim', None, .15), (K+'TRIM_REWIND', KK, None, .03)],
 'jam orang mesin kertas 0,7, jam rewinding 0,2, pulp 0,08 t/t, kimia 0,04 t/t, harga kimia 9 jt, henti pulping 10%':
     [(K+'JAM_ORANG_TAHAP', KK + '|s=mesin kertas', None, .7), (K+'JAM_REWIND', KK, None, .2), (K+'PULP_TON', KK, None, .08), (K+'KIMIA_TON', KK, None, .04),
      (K+'HARGA_KIMIA', '', None, 9000000), (K+'HENTI_PULP', '', None, .1)],
 'volume +10%, harga -5%, tarif pemeliharaan mesin per jam mesin 80 rb': [('L1.17.SKEN_VOL', '', None, .1), ('L1.17.SKEN_HARGA', '', None, -.05),
                                                                         ('L2.E3.POOL_PEML_MESIN_TARIF', '', None, 80000)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/PRD-19/paket', '/home/claude/backtest/PRD-19/masukan', 'p19x.xlsx', 'p19x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='p19v') else 1)
