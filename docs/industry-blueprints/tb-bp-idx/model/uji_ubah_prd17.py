"""Uji ubah asumsi workbook PRD-17 3 bulan. Butuh p17x.xlsx dan p17x.json (lihat uji_prd17.sh). Sebagian besar kasus menyentuh input lapis khusus."""
import sys, ubah_umum
K, E = 'L3.PRD17.', 'L2.E2.'
EMB, BTL, KTG = 'p=ember dan tutup', 'p=botol dan jeriken', 'p=kantong film cetak'
KASUS = {
 'harga resin: PO Feb 21 rb, susut terima 1%, angkut 400, porsi diteruskan botol 100%, premi konversi ember 5.800':
  [(K+'HARGA_PO', 'm=resin', 2, 21000), (K+'SUSUT_TERIMA', 'm=resin', None, .01), (K+'ONGKOS_ANGKUT', 'm=resin', None, 400), (K+'PASS_THROUGH', BTL, None, 1),
   (K+'HARGA_KONVERSI', EMB, None, 5800)],
 'molding: cavity ember 1, siklus botol 0,006 jam, setup 30 kali, shift cadangan molding 2, biaya shift 50 jt':
  [(K+'CAVITY_AKTIF', EMB, None, 1), (K+'WAKTU_SIKLUS', BTL, None, .006), (K+'SETUP_KALI', 's=molding', None, 30), (E+'SHIFT_CADANGAN', 's=molding', None, 2),
   (E+'BIAYA_SHIFT_DASAR', 's=molding', None, 5e7)],
 'resep: berat ember 380 g, resin ember 96% dan masterbatch 4%, regrind kantong 6%, tinta 0,0005, film laminasi 0,15 m2, selisih resin 2%':
  [(K+'GRAM_PCS', EMB, None, 380), (K+'PORSI_CAMPURAN', EMB + '|m=resin', None, .96), (K+'PORSI_CAMPURAN', EMB + '|m=masterbatch', None, .04), (K+'REGRIND_PCT', KTG, None, .06),
   (K+'TINTA_PCS', KTG, None, .0005), (K+'FILM_LAMINASI_PCS', KTG, None, .15), (K+'SELISIH_PAKAI_STD', 'm=resin', None, .02)],
 'penjualan: potongan ritel 12%, retur kantong ritel 4%, afal ember terjual 60% pada 2.000, reject ekstrusi 5%, volume +10%':
  [(K+'DISKON_KANAL', 'c=ritel modern', None, .12), (K+'RETUR_KANAL', KTG + '|c=ritel modern', None, .04), (K+'AFAL_JUAL_PCT', EMB, None, .6), (K+'NRV_AFAL', EMB, None, 2000),
   (K+'REJECT_STASIUN', KTG + '|s=ekstrusi film', None, .05), ('L1.17.SKEN_VOL', '', None, .1)],
 'overhead dan energi: utilisasi normal 95%, porsi variabel listrik 70%, tarif listrik 40 rb per jam mesin, listrik 1.600/kWh, listrik ember di molding 0,4':
  [(K+'UTIL_NORMAL', '', None, .95), (K+'POOL_VAR_L3', 'g=listrik pabrik', None, .7), (E+'POOL_LISTRIK_TARIF', '', None, 40000), (K+'HARGA_ENERGI_L3', 'j=listrik', None, 1600),
   (K+'ENERGI_STD', EMB + '|s=molding|j=listrik', None, .4)],
 'upah dan stok: borongan kemas 18, borongan potong 24, jam orang potong kantong 0,0012, hari stok kantong 20, hari stok resin 25, hari proses ember 2, upah +5%':
  [(K+'TARIF_BORONG_L3', 's=uji dan kemas', None, 18), (K+'TARIF_BORONG_L3', 's=potong dan kantong', None, 24), (K+'JAM_ORANG_STD', KTG + '|s=potong dan kantong', None, .0012), (K+'HARI_FG', KTG, None, 20), (K+'HARI_STOK', 'm=resin', None, 25),
   (K+'HARI_BDP', EMB, None, 2), ('L1.17.SKEN_UPAH', '', None, .05)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/PRD-17/paket', '/home/claude/backtest/PRD-17/masukan', 'p17x.xlsx', 'p17x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='p17u') else 1)
