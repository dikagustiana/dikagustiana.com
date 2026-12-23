"""Uji ubah asumsi workbook PRD-23 3 bulan. Butuh p23x.xlsx dan p23x.json (lihat uji_prd23.sh). Sebagian besar kasus menyentuh input lapis khusus."""
import sys, ubah_umum
K, E = 'L3.PRD23.', 'L2.E2.'
KI, KD, PNL, LMP = 'p=kabel instalasi', 'p=kabel daya', 'p=panel listrik', 'p=lampu dan perlengkapan'
KASUS = {
 'harga terikat tembaga: acuan Feb 165 rb (berlanjut ke Mar), premi kabel daya 35 rb, nilai panel 55 jt, potongan distributor 6%, retur lampu daring 6%':
  [(K+'HARGA_ACUAN_TEMBAGA', '', 2, 165000), (K+'HARGA_KONVERSI', KD, None, 35000), (K+'HARGA_KONVERSI', PNL, None, 55000000),
   (K+'DISKON_KANAL', 'c=distributor listrik', None, .06), (K+'RETUR_KANAL', LMP + '|c=daring', None, .06)],
 'resep dan BOM: tembaga kabel instalasi 0,024 kg/m, compound kabel daya 0,5 kg/m, komponen tambahan panel 10, pelat 200 kg, cat lampu 0,03 kg, drum kabel daya 400 m':
  [(K+'KG_TEMBAGA_M', KI, None, .024), (K+'KG_COMPOUND_M', KD, None, .5), (K+'KOMPONEN_TAMBAHAN', PNL, None, 10), (K+'PELAT_UNIT', PNL, None, 200),
   (K+'CAT_UNIT', LMP, None, .03), (K+'PANJANG_DRUM', KD, None, 400)],
 'harga bahan: PO rod Mar 160 rb, angkut rod 900, susut terima compound 1%, potongan lot komponen panel 3%, selisih pakai tembaga 1%, harga bahan skenario +3%':
  [(K+'HARGA_PO', 'm=rod tembaga', 3, 160000), (K+'ONGKOS_ANGKUT', 'm=rod tembaga', None, 900), (K+'SUSUT_TERIMA', 'm=compound insulasi dan selubung', None, .01),
   (K+'POTONGAN_LOT', 'm=komponen panel', None, .03), (K+'SELISIH_PAKAI_STD', 'm=rod tembaga', None, .01), ('L1.17.SKEN_BAHAN', '', None, .03)],
 'kapasitas: jam mesin kabel daya di ekstrusi 1/38, setup ekstrusi 60 kali, henti lain 10%, shift cadangan 2 dengan biaya 110 jt, utilisasi normal 90%':
  [(K+'JAM_MESIN_STD', KD + '|s=stranding dan ekstrusi', None, 1 / 38), (K+'SETUP_KALI', 's=stranding dan ekstrusi', None, 60),
   (K+'HENTI_LAIN_PCT', 's=stranding dan ekstrusi', None, .10), (E+'SHIFT_CADANGAN', 's=stranding dan ekstrusi', None, 2),
   (E+'BIAYA_SHIFT_DASAR', 's=stranding dan ekstrusi', None, 110000000), (K+'UTIL_NORMAL', '', None, .9)],
 'panel dan reject: jam teknisi 70, perbaikan 8, estimasi 66, reject ekstrusi kabel instalasi 3%, rework panel 50%, afal kabel daya 70% pada 60 rb':
  [(K+'JAM_TEKNISI', PNL, None, 70), (K+'JAM_PERBAIKAN', PNL, None, 8), (K+'JAM_ESTIMASI', PNL, None, 66),
   (K+'REJECT_STASIUN', KI + '|s=stranding dan ekstrusi', None, .03), (K+'REWORK_L3', PNL, None, .5), (K+'AFAL_JUAL_PCT', KD, None, .7), (K+'NRV_AFAL', KD, None, 60000)],
 'energi, upah, stok: listrik 1.600, gas annealing kabel daya 0,03, borongan perakitan lampu 1.200, jam orang lampu 0,2, porsi variabel pemeliharaan 60%, hari stok rod 15, hari jadi kabel daya 14, upah +5%':
  [(K+'HARGA_ENERGI_L3', 'j=listrik', None, 1600), (K+'ENERGI_STD', KD + '|s=drawing dan annealing|j=gas', None, .03), (K+'TARIF_BORONG_L3', 's=perakitan lampu', None, 1200),
   (K+'JAM_ORANG_LAIN', LMP + '|s=perakitan lampu', None, .2), (K+'POOL_VAR_L3', 'g=pemeliharaan mesin', None, .6), (K+'HARI_STOK', 'm=rod tembaga', None, 15),
   (K+'HARI_FG', KD, None, 14), ('L1.17.SKEN_UPAH', '', None, .05)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/PRD-23/paket', '/home/claude/backtest/PRD-23/masukan', 'p23x.xlsx', 'p23x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='p23u') else 1)
