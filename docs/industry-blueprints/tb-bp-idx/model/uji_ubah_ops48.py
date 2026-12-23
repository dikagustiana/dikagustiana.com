"""Uji ubah asumsi workbook OPS-48 3 bulan (data REKAAN, tanpa kunci). Butuh o48x.xlsx dan o48x.json (lihat uji_ops48.sh).
Sebagian besar kasus menyentuh input lapis khusus OPS-48."""
import sys, ubah_umum
K, E = 'L3.OPS48.', 'L2.E5.'
KM, RP = 't=kamar hotel', 't=ruang pertemuan'
LG, OTA, KP = 'c=kanal langsung', 'c=kanal OTA', 'c=kanal korporat'
KASUS = {
 'kapasitas: 110 kamar, 3 ruang pertemuan, 3 sesi per hari, out of order Feb 200 kamar-hari':
  [(K+'KAMAR_FISIK', KM, None, 110), (K+'KAMAR_FISIK', RP, None, 3), (K+'PUTARAN_JUAL', RP, None, 3), (K+'HARI_OOO', KM, 2, 200)],
 'permintaan dan tarif: OTA Jan 2.000 malam (melebihi kapasitas), ruang korporat Mar 300 sesi, BAR langsung 900 rb, ruang korporat 3,2 jt, diskon korporat 5%, volume +10%':
  [(K+'MALAM_DIMINTA', KM + '|' + OTA, 1, 2000), (K+'MALAM_DIMINTA', RP + '|' + KP, 3, 300), (K+'TARIF_BAR', KM + '|' + LG, None, 900000),
   (K+'TARIF_BAR', RP + '|' + KP, None, 3200000), (K+'DISKON_POSTING', KM + '|' + KP, None, .05), ('L1.17.SKEN_VOL', '', None, .1)],
 'layanan: 1 cover per kamar, average check OTA 140 rb, 30 pax per sesi, banquet korporat 160 rb, minibar 0,5 per kamar, minibar langsung 70 rb':
  [(K+'COVER_PER_KAMAR', '', None, 1), (K+'AVERAGE_CHECK', OTA, None, 140000), (K+'PAX_PER_SESI', '', None, 30), (K+'HARGA_PER_PAX', KP, None, 160000),
   (K+'MINIBAR_PER_KAMAR', '', None, .5), (K+'TARIF_MINIBAR', LG, None, 70000)],
 'penagihan: no-show OTA 8%, no-show korporat ditagih 60%, jaminan langsung 30%, di muka korporat 20%, masa uang muka langsung 4 bulan, PB1 11%, service charge 7%':
  [(K+'NOSHOW_PCT', OTA, None, .08), (K+'NOSHOW_TAGIH_PCT', KP, None, .6), (K+'PORSI_JAMINAN', LG, None, .3), (K+'PORSI_MUKA', KP, None, .2),
   (K+'MASA_UANG_MUKA', LG, None, 4), (K+'TARIF_PB1', '', None, .11), (K+'TARIF_SC', '', None, .07)],
 'housekeeping dan bahan: 12 kamar per attendant, shift 7 jam, amenities 1,2 per kamar, harga amenities Feb 40 rb, resep cover 0,6, harga bahan F&B Mar 90 rb, suku cadang 0,05 @ 200 rb':
  [(K+'KAMAR_PER_ATTENDANT', KM, None, 12), (K+'JAM_SHIFT', '', None, 7), (K+'AMENITI_KAMAR', '', None, 1.2), (K+'HARGA_AMENITI', '', 2, 40000),
   (K+'RESEP_COVER', '', None, .6), (K+'HARGA_BAHAN_FNB', '', 3, 90000), (K+'SUKU_CADANG_KAMAR', '', None, .05), (K+'HARGA_SUKU_CADANG', '', None, 200000)],
 'energi: listrik 30 kWh, air 0,8 m3, gas 0,5 kg per kamar, tarif listrik 1.600, air 15 rb, gas 20 rb, resep pax 0,8':
  [(K+'LISTRIK_KAMAR', '', None, 30), (K+'AIR_KAMAR', '', None, .8), (K+'GAS_KAMAR', '', None, .5), (K+'HARGA_LISTRIK', '', None, 1600),
   (K+'HARGA_AIR', '', None, 15000), (K+'HARGA_GAS', '', None, 20000), (K+'RESEP_PAX', '', None, .8)],
 'engine dan skenario: tarif air 2.000, tarif listrik nol, pemeliharaan 800 per jam alat, okupansi normal 85%, komisi OTA 18%, harga -5%, energi +10%':
  [(E+'POOL_AIR_TARIF', '', None, 2000), (E+'POOL_LISTRIK_TARIF', '', None, 0), (E+'POOL_PEML_ALAT_TARIF', '', None, 800), (E+'OKUPANSI_NORMAL', '', None, .85),
   ('L1.8.KOMISI_PCT', OTA, None, .18), ('L1.17.SKEN_HARGA', '', None, -.05), ('L1.17.SKEN_ENERGI', '', None, .1)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/OPS-48/paket', '/home/claude/backtest/OPS-48/masukan', 'o48x.xlsx', 'o48x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='o48u') else 1)
