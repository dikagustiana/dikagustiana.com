"""Uji ubah asumsi workbook PRD-16 3 bulan (data REKAAN). Butuh p16x.xlsx dan p16x.json (lihat uji_prd16.sh)."""
import sys, ubah_umum
K = 'L3.PRD16.'
BT, LB, FB = 'p=baja batang dan profil', 'p=lembaran slitting', 'p=baja struktur fabrikasi'
PROY = 'c=proyek dan kontraktor'
KASUS = {
 'harga acuan batang Mar 14 jt, premi proyek lembaran 400 rb, grade utama batang 90%, potongan pendek batang 25%':
     [(K+'HARGA_ACUAN', BT, 3, 14000000), (K+'PREMI_HARGA', LB + '|' + PROY, None, 400000), (K+'PORSI_GRADE_A', BT, None, .9), (K+'DISKON_PENDEK', BT, None, .25)],
 'scale loss 3%, rendemen mill 91%, scrap mill 6%, tunda furnace Feb 15%':
     [(K+'SCALE_LOSS', BT, None, .03), (K+'REND_MILL', BT, None, .91), (K+'KOEF_SCRAP_MILL', BT, None, .06), (K+'TUNDA_PCT', BT, 2, .15)],
 'jam mill 1,4 per ton (shift tambahan juga di Januari), henti mill 15%, kapasitas normal 90%':
     [(K+'JAM_MILL', BT, None, 1.4), (K+'HENTI_MILL', '', None, .15), (K+'KAP_NORMAL_L3', '', None, .9)],
 'nilai kontrak 40 M, progres Maret 5% (posisi kembali ke liabilitas kontrak)':
     [(K+'NILAI_KONTRAK', '', None, 40000000000), (K+'PCT_SELESAI', '', 3, .05)],
 'harga billet Feb 9,5 jt, potongan lot coil 2%, harga gas 180 rb, listrik 1.600/kWh, harga plat 11,5 jt':
     [(K+'HARGA_BILLET', '', 2, 9500000), (K+'POTONGAN_LOT', 'm=hot rolled coil', None, .02), (K+'HARGA_GAS', '', None, 180000), (K+'HARGA_LISTRIK', '', None, 1600),
      (K+'HARGA_PLAT', '', None, 11500000)],
 'fabrikasi: rendemen 88%, pekerjaan ulang 6%, kawat 0,03 t/t, jam las 11, listrik 220 kWh, scrap 8%':
     [(K+'REND_FAB', FB, None, .88), (K+'ULANG_FAB', FB, None, .06), (K+'KAWAT_TON', FB, None, .03), (K+'JAM_LAS', FB, None, 11), (K+'LISTRIK_FAB', FB, None, 220),
      (K+'KOEF_SCRAP_FAB', FB, None, .08)],
 'stok jadi batang 20 hari, stok billet Mar 40 hari, susut opname lembaran 0,5%, harga scrap Mar 6 jt, olah scrap 12%':
     [(K+'HARI_STOK_JADI', BT, None, 20), (K+'HARI_STOK_BAHAN', 'm=billet', 3, 40), (K+'SUSUT_OPNAME', LB, None, .005), (K+'HARGA_IKUTAN_L3', 'b=scrap mill dan afal', 3, 6000000),
      (K+'BIAYA_OLAH_IKUTAN', 'b=scrap mill dan afal', None, .12)],
 'jam orang fabrikasi 18, resep coil 1,02, kemasan batang 0,006 t/t, harga kemasan 16 jt, rendemen slitting 95%, scrap slitting 4%, henti slitting 10%':
     [(K+'JAM_ORANG_TAHAP', FB + '|s=fabrikasi struktur', None, 18), (K+'RESEP_COIL', LB, None, 1.02), (K+'KEMASAN_TON', BT, None, .006), (K+'HARGA_KEMASAN', '', None, 16000000),
      (K+'REND_SLIT', LB, None, .95), (K+'KOEF_SCRAP_SLIT', LB, None, .04), (K+'HENTI_SLIT', '', None, .1)],
 'volume +10%, harga -5%, tarif pemeliharaan mesin per jam mesin 50 rb': [('L1.17.SKEN_VOL', '', None, .1), ('L1.17.SKEN_HARGA', '', None, -.05),
                                                                         ('L2.E3.POOL_PEML_MESIN_TARIF', '', None, 50000)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/PRD-16/paket', '/home/claude/backtest/PRD-16/masukan', 'p16x.xlsx', 'p16x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='p16v') else 1)
