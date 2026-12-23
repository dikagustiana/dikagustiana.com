"""Uji ubah asumsi workbook PRD-08 (dua engine: tambak E4, pabrik pembekuan E3) 3 bulan. Butuh p08x.xlsx dan p08x.json (lihat uji_prd08.sh).
Kasus 1 dan 2 mengubah aliran antar-engine (volume transfer dan porsi biaya bersama; harga transfer lewat biaya tambak dan skenario harga);
kasus 3-6 menyentuh lapis khusus tambak dan pabrik, engine, dan lapis umum."""
import sys, ubah_umum
K, E3, E4 = 'L3.PRD08.', 'L2.E3.', 'L2.E4.'
INT, TRAD, IKAN = 'h=kohort kolam udang intensif', 'h=kohort kolam udang tradisional', 'h=kohort kolam ikan'
HB, HK, KUP = 'p=udang beku headless ukuran besar', 'p=udang beku headless ukuran kecil', 'p=udang beku kupas'
UDG_PAB, UDG_PAS = 'p=udang panen segar|c=pabrik pengolahan sendiri', 'p=udang panen segar|c=pasar segar dan pengepul'
CUCI, BEKU = 's=cuci dan potong kepala atau kupas', 's=pembekuan'
KASUS = {
 'antar-engine: transfer udang Januari 60% (sisa ke pasar), pabrik ambil 45% bahan udang dari tambak, porsi biaya bersama tambak 35% dan pabrik 65%':
  [(K+'PORSI_KANAL_PANEN', UDG_PAB, 1, .6), (K+'PORSI_KANAL_PANEN', UDG_PAS, 1, .4), (K+'PORSI_BAHAN_MASUK', HB + '|m=udang segar tambak sendiri', 1, .45),
   (K+'PORSI_BAHAN_MASUK', HB + '|m=udang segar pemasok', 1, .55), (K+'PORSI_BERSAMA_E4', '', None, .35), (K+'PORSI_BERSAMA_E3', '', None, .65)],
 'antar-engine: harga transfer naik lewat biaya tambak (pakan Jan 17 rb, FCR intensif Jan 1,6, harga benur intensif 60), skenario harga +5%, bahan +3%, porsi bersama tidak habis (tambak 20%)':
  [(K+'HARGA_PAKAN', '', 1, 17000), (K+'FCR_RENCANA', INT, 1, 1.6), (K+'HARGA_BENUR', INT, None, 60), ('L1.17.SKEN_HARGA', '', None, .05),
   ('L1.17.SKEN_BAHAN', '', None, .03), (K+'PORSI_BERSAMA_E4', '', None, .2)],
 'kohort tambak: luas tebar intensif Feb 36.000 m2, kepadatan 100, mortalitas tradisional Feb 10%, panen ikan Jan 50%, ADG ikan Jan 2,5 g, kolam intensif kosong Jan 15 hari, benur ditolak 5%':
  [(K+'LUAS_KOLAM', INT, 2, 36000), (K+'KEPADATAN', INT, None, 100), (K+'MORT_BULANAN', TRAD, 2, .1), (K+'PORSI_PANEN_KOLAM', IKAN, 1, .5),
   (K+'ADG_G', IKAN, 1, 2.5), (K+'KOSONG_KOLAM', 's=kolam udang intensif', 1, 15), (K+'BENUR_DITOLAK_PCT', INT, None, .05)],
 'overhead dan SDM tambak: aerator 60 unit, tarif listrik 1.600, jam orang ikan 0,0004, teknisi intensif 2 per kolam, utilisasi normal 75%, harga pasar udang Feb 80 rb, susut hasil segar 5%':
  [(K+'UNIT_AERATOR', '', None, 60), (K+'TARIF_LISTRIK_TAMBAK', '', None, 1600), (K+'JAM_ORANG_KOLAM', IKAN, None, .0004), (K+'ORANG_PER_KOLAM', 's=kolam udang intensif', None, 2),
   (E4+'KAP_NORMAL', '', 1, .75), (K+'HARGA_PASAR_SEGAR', 'p=udang panen segar', 2, 80000), (K+'SUSUT_HASIL_SEGAR', 'p=udang panen segar', None, .05)],
 'rendemen dan bahan pabrik: rendemen potong kepala besar 62%, kepala 36%, harga udang pemasok Feb 85 rb, reject pemasok 4%, glazing kupas 20%, harga kepala 5.000, karton 0,12 per kg':
  [(K+'REND_TAHAP', HB + '|' + CUCI, None, .62), (K+'KOEF_IKUTAN_TAHAP', HB + '|b=kepala dan kulit udang|' + CUCI, None, .36), (K+'HARGA_PEMASOK_UDANG', '', 2, 85000),
   (K+'REJECT_PEMASOK_PCT', 'm=udang segar pemasok', None, .04), (K+'GLAZING_PCT', KUP, None, .2), (K+'HARGA_IKUTAN_L3', 'b=kepala dan kulit udang', None, 5000),
   (K+'KARTON_PER_KG', HB, None, .12)],
 'kapasitas dan penjualan pabrik: jam mesin beku besar 0,005, henti pembekuan 10%, borongan potong kepala 1.000, jual besar ekspor Mar 40 t, harga kecil ekspor 150 rb, stok jadi besar 25 hari, kirim ekspor 2.000, operator langsung 150':
  [(K+'JAM_MESIN_KG', HB + '|' + BEKU, None, .005), (K+'HENTI_TAHAP', BEKU, None, .1), (K+'TARIF_BORONG_TAHAP', CUCI, None, 1000),
   (K+'VOL_JUAL_BEKU', HB + '|c=pembeli ekspor', 3, 40000), (K+'HARGA_JUAL_BEKU', HK + '|c=pembeli ekspor', None, 150000), (K+'DIO_JADI_L3', HB, None, 25),
   ('L1.8.KIRIM_UNIT', 'c=pembeli ekspor', None, 2000), ('L1.9.HC_DASAR', 'k=LANGSUNG', 1, 150)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/PRD-08/paket', '/home/claude/backtest/PRD-08/masukan', 'p08x.xlsx', 'p08x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='p08u') else 1)
