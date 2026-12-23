"""Uji ubah asumsi workbook PRD-61 3 bulan. Butuh p61x.xlsx dan p61x.json (lihat uji_prd61.sh). Sebagian besar kasus menyentuh input lapis khusus."""
import sys, ubah_umum
K, E = 'L3.PRD61.', 'L2.E2.'
U, SC = 'p=unit rakitan', 'p=suku cadang purna jual'
UD, UA, SD = U + '|c=dealer resmi', U + '|c=penjualan armada', SC + '|c=dealer resmi'
KASUS = {
 'penjualan: unit dealer Feb 320, armada Mar 80, harga dealer Jan 205 jt, insentif armada 8%, retur suku cadang 3%, hari insentif unit 60':
  [(K+'VOL_JUAL_PC', UD, 2, 320), (K+'VOL_JUAL_PC', UA, 3, 80), (K+'HARGA_DAFTAR', UD, 1, 205000000), (K+'INSENTIF_DEALER', UA, 1, .08),
   (K+'RETUR_DEALER', SD, None, .03), (K+'HARI_INSENTIF', U, None, 60)],
 'kit impor dan kurs: nilai pabean 8.000 USD, bea masuk 15%, kurs Feb 16.900, kurs catat 16.000, kit per unit 1, hari stok kit 45':
  [(K+'HARGA_PABEAN_KIT', '', None, 8000), (K+'TARIF_BEA_KIT', '', None, .15), ('L1.1.KURS', '', 2, 16900), (K+'KURS_CATAT', '', None, 16000),
   (K+'DIO_BAHAN_M', 'm=kit terurai impor', None, 45)],
 'PPnBM dan garansi: tarif PPnBM 20%, hari setor 45, garansi per unit 2,2 jt, peluang recall 1%, biaya recall 12 jt, pakai provisi 5%':
  [(K+'PPNBM_TARIF_PRODUK', U, None, .2), (K+'HARI_SETOR_PPNBM_PRODUK', U, None, 45), (K+'GARANSI_PER_UNIT', U, None, 2200000), (K+'PELUANG_RECALL', U, None, .01),
   (K+'BIAYA_RECALL_UNIT', U, None, 12000000), (K+'GARANSI_PAKAI_PRODUK', U, None, .05)],
 'pusat kerja: jam mesin rakit 0,95, henti rakit 10%, operator rakit 30, reject cat 2%, jam orang press 7, utilisasi normal 80%, shift cadangan rakit 2':
  [(K+'JAM_MESIN_UNIT_PS', U + '|s=rakit dan uji akhir', None, .95), (K+'HENTI_PUSAT', 's=rakit dan uji akhir', None, .1), (K+'ORANG_PUSAT', 's=rakit dan uji akhir', None, 30),
   (K+'REJECT_PS', U + '|s=cat', None, .02), (K+'JAM_ORANG_UNIT_PS', U + '|s=press dan las', None, 7), (K+'KAP_NORMAL_PABRIK', '', None, .8),
   (E+'SHIFT_CADANGAN', 's=rakit dan uji akhir', None, 2)],
 'bahan dan stok: komponen lokal Mar 18 jt, cat 18 liter, suku cadang beli 380 rb, usang suku cadang jadi 6%, usang kit 2%, afkir suku cadang 1%, hari stok suku cadang 60':
  [(K+'HARGA_KOMPONEN', '', 3, 18000000), (K+'RESEP_UNIT_CAT', '', None, 18), (K+'HARGA_SUKU_CADANG_BELI', '', None, 380000), (K+'USANG_JADI', SC, None, .06),
   (K+'USANG_BAHAN', 'm=kit terurai impor', None, .02), (K+'AFKIR_PRODUK', SC, None, .01), (K+'DIO_JADI_PRODUK', SC, None, 60)],
 'overhead dan upah: listrik dasar 450 jt, mutu 400 jt, listrik per kWh 1.700, rework 3%, tarif listrik per jam mesin 200 rb, upah +5%, retur unit 40 hari':
  [(K+'LISTRIK_POOL', '', None, 450000000), (K+'MUTU_POOL', '', None, 400000000), (K+'HARGA_LISTRIK', 'j=listrik pabrik', None, 1700), (K+'REWORK_PRODUK', U, None, .03),
   (E+'POOL_LISTRIK_TARIF', '', None, 200000), ('L1.17.SKEN_UPAH', '', None, .05), (E+'HARI_LIAB_RETUR', U, None, 40)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/PRD-61/paket', '/home/claude/backtest/PRD-61/masukan', 'p61x.xlsx', 'p61x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='p61u') else 1)
