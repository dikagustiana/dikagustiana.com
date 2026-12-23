"""Uji ubah asumsi workbook PRD-20 (dua engine) 3 bulan. Butuh p20x.xlsx dan p20x.json (lihat uji_prd20.sh).
Kasus 1 sampai 3 mengubah aliran antar-engine (volume transfer papan lewat cutting list unit mebel, harga transfer lewat biaya papan dan faktor
skenario harga/bahan, porsi internal dan porsi biaya bersama); sisanya menyentuh lapis khusus, engine, dan lapis umum."""
import sys, ubah_umum
K, E2, E3 = 'L3.PRD20.', 'L2.E2.', 'L2.E3.'
PAPAN, MKN, TDR, LMR = 'p=papan kayu kering', 'p=mebel ruang makan', 'p=mebel ruang tidur', 'p=lemari dan rak'
LUAR, EKS = 'c=penjualan kayu olahan ke pihak luar', 'c=ekspor per kontainer'
KASUS = {
 'antar-engine, volume transfer: kayu bersih ruang tidur 0,16 m3, faktor sisa ruang makan 1,7, selisih kayu 4%, hari stok papan mebel 20, porsi bersama 45/55':
  [(K+'M3_BERSIH', TDR, None, .16), (K+'FAKTOR_SISA', MKN, None, 1.7), (K+'SELISIH_KAYU', '', None, .04), (K+'HARI_STOK_E2', 'm=papan kayu kering', None, 20),
   (K+'PORSI_BERSAMA_E3', '', None, .45), (K+'PORSI_BERSAMA_E2', '', None, .55)],
 'antar-engine, harga transfer: PO kayu bulat Feb 2,6 jt, rendemen gergaji 46%, susut kiln 6%, boiler 1,5 GJ, skenario harga +5% dan bahan +3%':
  [(K+'HARGA_PO_E3', 'm=kayu bulat', 2, 2600000), (K+'REND_GERGAJI', PAPAN, None, .46), (K+'SUSUT_KILN', PAPAN, None, .06), (K+'BAKAR_BOILER', PAPAN, None, 1.5),
   ('L1.17.SKEN_HARGA', '', None, .05), ('L1.17.SKEN_BAHAN', '', None, .03)],
 'antar-engine: porsi internal 80% (sebagian transfer tidak dieliminasi), porsi bersama tidak habis (35/55), kirim papan ke luar 70 rb per m3, DSO papan luar 40 hari':
  [(K+'PORSI_INTERNAL_E3', '', None, .8), (K+'PORSI_BERSAMA_E2', '', None, .55), ('L1.8.KIRIM_UNIT', LUAR, None, 70000), ('L1.14.DSO', LUAR, 1, 40)],
 'mebel: kontrak ruang makan 200 USD, kurs Mar 16.800, ulang finishing ruang tidur 12%, cat lemari 1,4 L, borong rakit 55 rb, reject finishing ruang makan 4%, KW lemari 60%, NRV KW ruang tidur 1,8 jt':
  [(K+'HARGA_KONTRAK_USD', MKN, None, 200), ('L1.1.KURS', '', 3, 16800), (K+'FINISH_ULANG', TDR, None, .12), (K+'CAT_UNIT', LMR, None, 1.4),
   (K+'TARIF_BORONG_RAKIT', '', None, 55000), (K+'REJECT_FINISH', MKN, None, .04), (K+'GRADE_KW_E2', LMR, None, .6), (K+'NRV_KW_E2', TDR, None, 1800000)],
 'kapasitas: jam mesin komponen ruang tidur 1,2, utilisasi normal mebel 90% dan kayu 90%, biaya shift komponen 50 jt, jam gergaji 0,28, jam kiln 2,8':
  [(K+'JAM_MESIN_KOMP', TDR, None, 1.2), (K+'KAP_NORMAL_E2', '', None, .9), (K+'KAP_NORMAL_E3', '', None, .9), (E2+'BIAYA_SHIFT_DASAR', 's=komponen', None, 50000000),
   (K+'JAM_GERGAJI', PAPAN, None, .28), (K+'JAM_KILN_M3', PAPAN, None, 2.8)],
 'volume dan SDM: papan ke luar Feb 250 m3, ekspor ruang tidur Mar 300, volume +8%, operator langsung Jan 140, upah harian 25 rb per jam, jam komponen ruang makan 2,6, harga boiler 240 rb':
  [(E3+'VOL_JUAL', PAPAN + '|' + LUAR, 2, 250), (E2+'VOL_JUAL', TDR + '|' + EKS, 3, 300), ('L1.17.SKEN_VOL', '', None, .08), ('L1.9.HC_DASAR', 'k=LANGSUNG', 1, 140),
   ('L1.9.TARIF_JAM_HARIAN', '', None, 25000), (K+'JAM_KOMPONEN', MKN, None, 2.6), (K+'HARGA_ENERGI_E3', 'j=panas boiler', None, 240000)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/PRD-20/paket', '/home/claude/backtest/PRD-20/masukan', 'p20x.xlsx', 'p20x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='p20u') else 1)
