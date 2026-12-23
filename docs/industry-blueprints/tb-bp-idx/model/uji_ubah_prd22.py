"""Uji ubah asumsi workbook PRD-22 3 bulan. Butuh p22x.xlsx dan p22x.json (lihat uji_prd22.sh). Sebagian besar kasus menyentuh input lapis khusus."""
import sys, ubah_umum
K, E = 'L3.PRD22.', 'L2.E2.'
KOM, BAN, VUL = 'p=komponen logam', 'p=ban baru', 'p=ban vulkanisir'
KASUS = {
 'harga bahan: PO karet Feb 38 rb, potongan lot karet 3%, susut terima baja 1%, angkut kain 900, porsi diteruskan ban baru 100%, premi konversi vulkanisir 600 rb':
  [(K+'HARGA_PO', 'm=karet dan polimer', 2, 38000), (K+'POTONGAN_LOT', 'm=karet dan polimer', None, .03), (K+'SUSUT_TERIMA', 'm=baja coil', None, .01),
   (K+'ONGKOS_ANGKUT', 'm=kain ban dan bead', None, 900), (K+'PASS_THROUGH', BAN, None, 1), (K+'HARGA_KONVERSI', VUL, None, 600000)],
 'curing: lini 12, jam mesin vulkanisir 1,7 jam, setup 60 kali, henti lain 8%, shift cadangan 2, biaya shift 80 jt':
  [(K+'LINI_L3', 's=curing', None, 12), (K+'JAM_MESIN_STD', VUL + '|s=curing', None, 1.7), (K+'SETUP_KALI', 's=curing', None, 60), (K+'HENTI_LAIN_PCT', 's=curing', None, .08),
   (E+'SHIFT_CADANGAN', 's=curing', None, 2), (E+'BIAYA_SHIFT_DASAR', 's=curing', None, 8e7)],
 'resep: BOM karet ban baru 6 kg, baja komponen 1 kg, cat 0,02 l, subkon 0,5 per pcs, kemasan komponen 0,05, rework ban 15%, selisih karet 3%':
  [(K+'KOEFISIEN_BOM', BAN + '|m=karet dan polimer', None, 6), (K+'KOEFISIEN_BOM', KOM + '|m=baja coil', None, 1), (K+'PELAPIS_PCS', KOM, None, .02), (K+'SUBKON_PCS', KOM, None, .5),
   (K+'KEMASAN_PCS', KOM, None, .05), (K+'REWORK_L3', BAN, None, .15), (K+'SELISIH_PAKAI_STD', 'm=karet dan polimer', None, .03)],
 'penjualan dan mutu: potongan aftermarket 10%, retur ban daring 6%, afal komponen terjual 50% pada 4.000, reject curing ban 3%, reject stamping 4%, volume +8%':
  [(K+'DISKON_KANAL', 'c=aftermarket dan distributor', None, .1), (K+'RETUR_KANAL', BAN + '|c=daring', None, .06), (K+'AFAL_JUAL_PCT', KOM, None, .5), (K+'NRV_AFAL', KOM, None, 4000),
   (K+'REJECT_STASIUN', BAN + '|s=curing', None, .03), (K+'REJECT_STASIUN', KOM + '|s=stamping dan machining', None, .04), ('L1.17.SKEN_VOL', '', None, .08)],
 'overhead dan energi: utilisasi normal 95%, porsi variabel listrik 70%, tarif listrik 30 rb per jam mesin, uap 400 rb per ton, uap vulkanisir 0,2 ton':
  [(K+'UTIL_NORMAL', '', None, .95), (K+'POOL_VAR_L3', 'g=listrik pabrik', None, .7), (E+'POOL_LISTRIK_TARIF', '', None, 30000), (K+'HARGA_ENERGI_L3', 'j=uap', None, 400000),
   (K+'ENERGI_STD', VUL + '|s=curing|j=uap', None, .2)],
 'upah dan stok: borongan inspeksi 600, jam orang stamping 0,04, hari stok ban baru 15, hari stok karet 35, hari proses vulkanisir 4, upah +5%':
  [(K+'TARIF_BORONG_L3', 's=inspeksi dan kemas', None, 600), (K+'JAM_ORANG_STD', KOM + '|s=stamping dan machining', None, .04), (K+'HARI_FG', BAN, None, 15),
   (K+'HARI_STOK', 'm=karet dan polimer', None, 35), (K+'HARI_BDP', VUL, None, 4), ('L1.17.SKEN_UPAH', '', None, .05)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/PRD-22/paket', '/home/claude/backtest/PRD-22/masukan', 'p22x.xlsx', 'p22x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='p22u') else 1)
