"""Uji ubah asumsi workbook PRD-10 (dua engine: kebun E4, pabrik pengolahan E3) 3 bulan. Butuh p10x.xlsx dan p10x.json (lihat uji_prd10.sh).
Kasus 1 dan 2 mengubah aliran antar-engine (volume transfer, porsi bahan sendiri, porsi biaya bersama tidak habis; harga transfer lewat biaya
kebun dan skenario harga); kasus 3-6 menyentuh lapis khusus kebun dan pabrik, engine, dan lapis umum."""
import sys, ubah_umum
K, E3, E4 = 'L3.PRD10.', 'L2.E3.', 'L2.E4.'
KBM, KTM, KEP, KAK = 'h=blok karet belum menghasilkan', 'h=blok karet menghasilkan', 'h=petak tebu keprasan', 'h=blok kakao menghasilkan'
SIR, GULA = 'p=karet remah', 'p=gula kristal'
GT, KR = 's=penggilingan tebu dan ekstraksi nira', 's=pemurnian dan kristalisasi gula'
KASUS = {
 'antar-engine: transfer karet Januari 80% (sisa ke pembeli luar), pabrik gula Februari ambil 50% tebu dari kebun, porsi biaya bersama kebun 55% dan pabrik 40%':
  [(K+'PORSI_KANAL_KEBUN', 'p=karet kering kebun|c=pabrik pengolahan sendiri', 1, .8), (K+'PORSI_KANAL_KEBUN', 'p=karet kering kebun|c=pembeli luar', 1, .2),
   (K+'PORSI_BAHAN_MASUK', GULA + '|m=tebu kebun sendiri', 2, .5), (K+'PORSI_BAHAN_MASUK', GULA + '|m=tebu rakyat', 2, .5),
   (K+'PORSI_BAHAN_MASUK', GULA + '|m=jasa tebang dan angkut tebu', 2, .5), (K+'PORSI_BERSAMA_E4', '', None, .55), (K+'PORSI_BERSAMA_E3', '', None, .4)],
 'antar-engine: harga transfer naik lewat biaya kebun (pupuk Jan 11.000, dosis pupuk karet menghasilkan 1,5), skenario harga +5%, bahan +3%, refaksi karet petani 4%':
  [(K+'HARGA_PUPUK', '', 1, 11000), (K+'DOSIS_TAHUN', KTM + '|m=pupuk', None, 1.5), ('L1.17.SKEN_HARGA', '', None, .05), ('L1.17.SKEN_BAHAN', '', None, .03),
   (E3+'REFAKSI_PCT', 'm=karet petani', None, .04)],
 'kohort kebun: sisip karet Feb 30 ha, kepadatan karet menghasilkan 480, sadap Feb 0,011, tebang keprasan Mar 25%, pertumbuhan tebu Jan 130, mortalitas kakao 0,2%, umur ekonomis karet 8.000 hari':
  [(K+'LUAS_TANAM', KBM, 2, 30), (K+'KEPADATAN', KTM, None, 480), (K+'TARGET_HASIL', KTM, 2, .011), (K+'PORSI_TEBANG', KEP, 3, .25),
   (K+'PERTUMBUHAN_TEBU', KEP, 1, 130), (K+'MORT_POPULASI', KAK, None, .002), (K+'UMUR_EKONOMIS', KTM, None, 8000)],
 'SDM dan upah kebun: HK karet 130 per ha, premi sadap 1.000, borongan tebu 2.500, penyadap 1 per hanca, utilisasi normal kebun 99%, harga karet luar Feb 22 rb, stok karet kebun 5 hari':
  [(K+'HK_HA_TAHUN', KTM, None, 130), (K+'PREMI_KG', 's=hamparan karet', None, 1000), (K+'BORONG_RAWAT', 's=hamparan tebu', None, 2500),
   (K+'PEKERJA_PLOT', 's=hamparan karet', None, 1), (E4+'KAP_NORMAL', '', 1, .99), (K+'HARGA_JUAL_LUAR', 'p=karet kering kebun', 2, 22000),
   (K+'DIO_HASIL_KEBUN', 'p=karet kering kebun', None, 5)],
 'rendemen dan bahan pabrik: rendemen kristalisasi 11%, tetes 8%, karet basah Feb 11 rb, KKK 50%, bagi hasil petani 70%, gula acuan Mar 13,5 rb, harga tetes 2.000, penolong gula 0,03':
  [(K+'REND_TAHAP', GULA + '|' + KR, None, .11), (K+'KOEF_IKUTAN_TAHAP', GULA + '|b=tetes tebu|' + KR, None, .08), (K+'HARGA_BASAH_KARET', '', 2, 11000),
   (K+'KKK_PCT', '', None, .5), (K+'PORSI_PETANI', '', None, .7), (K+'HARGA_GULA_REF', '', 3, 13500), (K+'HARGA_IKUTAN_L3', 'b=tetes tebu', None, 2000),
   (K+'PENOLONG_KG', GULA, None, .03)],
 'kapasitas dan penjualan pabrik: jam mesin giling tebu 0,00006, henti giling 15%, jual gula Mar 800 t, harga karet remah ekspor 30 rb, stok jadi karet 20 hari, kirim ekspor 500, operator langsung 850':
  [(K+'JAM_MESIN_KG', GULA + '|' + GT, None, .00006), (K+'HENTI_TAHAP', GT, None, .15), (K+'VOL_JUAL_OLAHAN', GULA + '|c=pembeli domestik', 3, 800000),
   (K+'HARGA_OLAHAN', SIR + '|c=pembeli ekspor', None, 30000), (K+'DIO_JADI_L3', SIR, None, 20), ('L1.8.KIRIM_UNIT', 'c=pembeli ekspor', None, 500),
   ('L1.9.HC_DASAR', 'k=LANGSUNG', 1, 850)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/PRD-10/paket', '/home/claude/backtest/PRD-10/masukan', 'p10x.xlsx', 'p10x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='p10u') else 1)
