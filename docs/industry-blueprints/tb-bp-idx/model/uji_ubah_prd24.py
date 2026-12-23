"""Uji ubah asumsi workbook PRD-24 3 bulan. Butuh p24x.xlsx dan p24x.json (lihat uji_prd24.sh). Sebagian besar kasus menyentuh input lapis khusus."""
import sys, ubah_umum
K, E = 'L3.PRD24.', 'L2.E2.'
SRT, MSK, KSA, STL = 'p=sarung tangan', 'p=masker medis', 'p=kasa dan perban', 'p=produk steril'
KASUS = {
 'permintaan dan izin: permintaan sarung tangan distributor Feb 40 rb, SKU steril tertahan Jan 50%, masker tertahan 10%, harga box steril RS 55 rb, potongan ritel 12%, retur masker ritel 3%':
  [(K+'PERMINTAAN', SRT + '|c=distributor alat kesehatan', 2, 40000), (K+'TAHAN_IZIN_PCT', STL, 1, .5), (K+'TAHAN_IZIN_PCT', MSK, 1, .1),
   (K+'HARGA_BOX', STL + '|c=rumah sakit dan klinik', 1, 55000), (K+'DISKON_KANAL', 'c=ritel dan apotek', None, .12), (K+'RETUR_KANAL', MSK + '|c=ritel dan apotek', None, .03)],
 'sterilisasi dan kemasan: box steril per palet 48, palet per siklus 16, tarif siklus EO 18 jt, kemasan primer kasa 12, karton steril 1,5, koefisien kasa steril 0,18 kg':
  [(K+'BOX_PER_PALET', STL, None, 48), (K+'PALET_PER_SIKLUS', '', None, 16), (K+'HARGA_PO', 'm=jasa sterilisasi EO', 1, 18000000),
   (K+'KEMASAN_PRIMER_BOX', KSA, None, 12), (K+'KARTON_BOX', STL, None, 1.5), (K+'KOEF_BAHAN', STL + '|m=kain kasa dan kapas', None, .18)],
 'lini celup: lini 3, kapasitas 140 box per jam, setup 12 kali 3 jam, henti lain 9%, jam mesin sarung tangan 0,01, reject celup 6%':
  [(K+'LINI_L3', 's=lini celup', None, 3), (K+'KAP_JAM_L3', 's=lini celup', None, 140), (K+'SETUP_KALI', 's=lini celup', None, 12), (K+'SETUP_JAM', 's=lini celup', None, 3),
   (K+'HENTI_LAIN_PCT', 's=lini celup', None, .09), (K+'JAM_MESIN_STD', SRT + '|s=lini celup', None, .01), (K+'REJECT_STASIUN', SRT + '|s=lini celup', None, .06)],
 'harga bahan: PO nitril Mar 39 rb, potongan lot nitril 2%, susut terima non-woven 1%, angkut kasa 700, hari stok nitril 35, bahan +5%':
  [(K+'HARGA_PO', 'm=lateks atau nitril', 3, 39000), (K+'POTONGAN_LOT', 'm=lateks atau nitril', None, .02), (K+'SUSUT_TERIMA', 'm=non-woven dan komponen masker', None, .01),
   (K+'ONGKOS_ANGKUT', 'm=kain kasa dan kapas', None, 700), (K+'HARI_STOK', 'm=lateks atau nitril', None, 35), ('L1.17.SKEN_BAHAN', '', None, .05)],
 'stok dan mutu: karantina steril 14 hari, hari proses sarung tangan 3, hari jadi masker 30, hapus steril 2%, grade B sarung tangan 40% pada 12 rb, selisih pakai kasa 3%':
  [(K+'HARI_KARANTINA', STL, None, 14), (K+'HARI_PROSES', SRT, None, 3), (K+'HARI_FG', MSK, None, 30), (K+'HAPUS_PCT', STL, None, .02),
   (K+'AFAL_JUAL_PCT', SRT, None, .4), (K+'NRV_AFAL', SRT, None, 12000), (K+'SELISIH_PAKAI_STD', 'm=kain kasa dan kapas', None, .03)],
 'upah, energi, overhead: borongan kemas 450, jam orang kasa 0,06, gas celup 0,55, harga gas 8 rb, utilisasi normal 80%, porsi variabel listrik 60%, shift cadangan celup 2, upah +4%':
  [(K+'TARIF_BORONG_L3', 's=inspeksi dan kemas', None, 450), (K+'JAM_ORANG_STD', KSA + '|s=potong dan lipat kasa', None, .06), (K+'ENERGI_STD', SRT + '|s=lini celup|j=gas', None, .55),
   (K+'HARGA_ENERGI_L3', 'j=gas', None, 8000), (K+'UTIL_NORMAL', '', None, .8), (K+'POOL_VAR_L3', 'g=listrik pabrik', None, .6), (E+'SHIFT_CADANGAN', 's=lini celup', None, 2),
   ('L1.17.SKEN_UPAH', '', None, .04)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/PRD-24/paket', '/home/claude/backtest/PRD-24/masukan', 'p24x.xlsx', 'p24x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='p24u') else 1)
