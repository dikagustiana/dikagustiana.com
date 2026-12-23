"""Uji ubah asumsi workbook PRD-15 (dua engine) 3 bulan. Butuh p15x.xlsx dan p15x.json (lihat uji_prd15.sh).
Kasus 1 dan 2 mengubah aliran antar-engine (penjualan ubin ke lini sanitasi yang dieliminasi, porsi biaya bersama, kanal bersama);
sisanya menyentuh lapis khusus dan engine."""
import sys, ubah_umum
K, E2, E3 = 'L3.PRD15.', 'L2.E2.', 'L2.E3.'
KRM, GRN = 'p=ubin keramik', 'p=ubin granit porselen'
KLS, PKT = 'p=kloset', 'p=paket kloset dan ubin proyek'
INT, TB = 'c=transfer ke lini sanitasi', 'c=toko bangunan dan distributor'
KASUS = {
 'antar-engine: transfer ubin 2.000 m2 Feb dengan program dagang 10% (harga beli ubin lini sanitasi 55.800), ubin per paket 4 m2, porsi bersama ubin 70% dan sanitasi 30%':
  [(E3+'VOL_JUAL', KRM + '|' + INT, 2, 2000), (K+'TRADE_E3', INT, None, .1), (K+'HARGA_PO_E2', 'm=ubin lantai paket proyek', 1, 55800),
   (E2+'RESEP', PKT + '|m=ubin lantai paket proyek', None, 4), (K+'PORSI_BERSAMA_E3', '', None, .7), (K+'PORSI_BERSAMA_E2', '', None, .3)],
 'antar-engine: porsi bersama tidak habis (ubin 60%, sanitasi 30%), paket proyek Feb 600 buah, kanal toko bangunan bersama kirim 2.200 per unit dan DSO 50 hari':
  [(K+'PORSI_BERSAMA_E2', '', None, .3), (E2+'VOL_JUAL', PKT + '|c=proyek dan pengembang', 2, 600), ('L1.8.KIRIM_UNIT', TB, None, 2200), ('L1.14.DSO', TB, 1, 50)],
 'ubin body dan kiln: body granit 24 kg/m2, susut bakar keramik 3%, grade kedua keramik 8%, harga grade kedua 35 rb, gas kiln granit 1,8, harga gas ubin 5.000, harga PO feldspar Feb 1.100':
  [(K+'KG_BODY_M2', GRN, None, 24), (K+'SUSUT_BAKAR', KRM, None, .03), (K+'PORSI_GRADE_B', KRM, None, .08), (K+'HARGA_GRADE_B', '', None, 35000),
   (K+'GAS_KILN', GRN, None, 1.8), (K+'HARGA_ENERGI_E3', 'j=gas', None, 5000), (K+'HARGA_PO_E3', 'm=feldspar', 2, 1100)],
 'kapasitas ubin: ketukan press 520 per jam, jam press keramik 0,0062, utilisasi normal 90%, biaya shift press 60 jt, henti kiln 8%, premi granit 25%':
  [(K+'KETUKAN_JAM', '', None, 520), (K+'JAM_PRESS', KRM, None, .0062), (K+'KAP_NORMAL_E3', '', None, .9), (E3+'BIAYA_SHIFT_DASAR', 's=press', None, 60000000),
   (K+'HENTI_KILN', '', None, .08), (K+'PREMIUM_SERI', GRN, None, .25)],
 'sanitasi: umur cetakan kloset 70 tuang, reject bakar kloset 9%, grade kedua kloset 50%, cetakan aktif 240, harga PO slip Feb 1.000, susut terima slip 4%, program dagang toko 12%':
  [(K+'UMUR_TUANG', KLS, None, 70), (K+'REJECT_BAKAR_E2', KLS, None, .09), (K+'GRADE_B_E2', KLS, None, .5), (K+'CETAKAN_AKTIF', '', None, 240),
   (K+'HARGA_PO_E2', 'm=slip tanah liat dan kaolin', 2, 1000), (K+'SUSUT_TERIMA_E2', 'm=slip tanah liat dan kaolin', None, .04), (K+'TRADE_E2', TB, None, .12)],
 'volume dan SDM: volume +10%, upah +5%, operator langsung 75, jam orang tuang kloset 0,035, hari stok tanah liat 35, borongan sortir ubin 520':
  [('L1.17.SKEN_VOL', '', None, .1), ('L1.17.SKEN_UPAH', '', None, .05), ('L1.9.HC_DASAR', 'k=LANGSUNG', 1, 75),
   (K+'JAM_ORANG_E2', KLS + '|s=slip casting', None, .035), (K+'HARI_STOK_E3', 'm=tanah liat', None, 35), (E3+'TARIF_BORONG', 's=sortir', None, 520)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/PRD-15/paket', '/home/claude/backtest/PRD-15/masukan', 'p15x.xlsx', 'p15x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='p15u') else 1)
