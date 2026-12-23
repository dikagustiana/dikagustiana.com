"""Uji ubah asumsi workbook PRD-18 3 bulan. Butuh p18x.xlsx dan p18x.json (lihat uji_prd18.sh). Sebagian besar kasus menyentuh input lapis khusus."""
import sys, ubah_umum
K, E = 'L3.PRD18.', 'L2.E2.'
AIR, SOL, IND, KIM = 'p=cat dekoratif air', 'p=cat dekoratif solvent', 'p=cat industri dan coating', 'p=kimia formulasi'
DSP, LET, BLD, ISI = 's=dispersi dan penggilingan', 's=let-down dan tinting', 's=blending kimia', 's=uji dan pengisian'
KASUS = {
 'harga bahan: PO titanium dioksida Feb 50 rb, susut terima pigmen 2%, angkut resin 600, potongan lot kemasan 3%':
  [(K+'HARGA_PO', 'm=titanium dioksida', 2, 50000), (K+'SUSUT_TERIMA', 'm=pigmen dan ekstender', None, .02), (K+'ONGKOS_ANGKUT', 'm=resin dan binder', None, 600),
   (K+'POTONGAN_LOT', 'm=kaleng dan kemasan', None, .03)],
 'resep: TiO2 cat air 550 kg per batch, batch solvent 1.600 L, kelebihan bahan aktif 5%, tinter industri 0,012, kemasan cat air 0,4, selisih pelarut 3%':
  [(K+'TAKARAN_BATCH', AIR + '|m=titanium dioksida', None, 550), (K+'LITER_BATCH', SOL, None, 1600), (K+'KELEBIHAN_AKTIF', KIM, None, .05),
   (K+'TINTER_L', IND, None, .012), (K+'KEMASAN_L', AIR, None, .4), (K+'SELISIH_PAKAI_STD', 'm=pelarut dan air', None, .03)],
 'giling: jam giling industri 10 per batch, giling ulang cat air 10%, setup dispersi 45 kali, henti lain dispersi 8%, shift cadangan 2, biaya shift 45 jt':
  [(K+'JAM_GILING_BATCH', IND, None, 10), (K+'ULANG_GILING_PCT', AIR, None, .1), (K+'SETUP_KALI', DSP, None, 45), (K+'HENTI_LAIN_PCT', DSP, None, .08),
   (E+'SHIFT_CADANGAN', DSP, None, 2), (E+'BIAYA_SHIFT_DASAR', DSP, None, 45e6)],
 'penjualan: potongan ritel 15%, retur cat air daring 5%, afal solvent terjual 50%, harga afal cat air 12 rb, reject let-down industri 4%, hapus kimia 3%, volume -10%':
  [(K+'DISKON_KANAL', 'c=ritel modern', None, .15), (K+'RETUR_KANAL', AIR + '|c=daring', None, .05), (K+'AFAL_JUAL_PCT', SOL, None, .5), (K+'NRV_AFAL', AIR, None, 12000),
   (K+'REJECT_STASIUN', IND + '|' + LET, None, .04), (K+'HAPUS_PCT', KIM, None, .03), ('L1.17.SKEN_VOL', '', None, -.1)],
 'overhead dan energi: utilisasi normal 90%, porsi variabel listrik 60%, tarif listrik 40 rb per jam mesin, uap 450/kg, listrik dispersi industri 0,45, jam mesin blending 0,004':
  [(K+'UTIL_NORMAL', '', None, .9), (K+'POOL_VAR_L3', 'g=listrik pabrik', None, .6), (E+'POOL_LISTRIK_TARIF', '', None, 40000), (K+'HARGA_ENERGI_L3', 'j=uap', None, 450),
   (K+'ENERGI_STD', IND + '|' + DSP + '|j=listrik', None, .45), (K+'JAM_MESIN_LAIN', KIM + '|' + BLD, None, .004)],
 'upah dan stok: borongan pengisian 220, jam orang let-down cat air 0,003, operator let-down 4, hari stok cat air 25, hari stok TiO2 40, hari proses industri 4, rework solvent 2%, upah +5%':
  [(K+'TARIF_BORONG_L3', ISI, None, 220), (K+'JAM_ORANG_STD', AIR + '|' + LET, None, .003), (K+'ORANG_LINI', LET, None, 4), (K+'HARI_FG', AIR, None, 25),
   (K+'HARI_STOK', 'm=titanium dioksida', None, 40), (K+'HARI_BDP', IND, None, 4), (K+'REWORK_L3', SOL, None, .02), ('L1.17.SKEN_UPAH', '', None, .05)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/PRD-18/paket', '/home/claude/backtest/PRD-18/masukan', 'p18x.xlsx', 'p18x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='p18u') else 1)
