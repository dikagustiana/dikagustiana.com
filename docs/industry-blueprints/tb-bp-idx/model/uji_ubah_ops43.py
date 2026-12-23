"""Uji ubah asumsi workbook OPS-43 3 bulan (data REKAAN, tanpa kunci). Butuh o43x.xlsx dan o43x.json (lihat uji_ops43.sh).
Sebagian besar kasus menyentuh input lapis khusus OPS-43."""
import sys, ubah_umum
K, E = 'L3.OPS43.', 'L2.E5.'
DM, AL, LP = 't=dermaga tambat', 't=alat bongkar muat', 't=lapangan penumpukan'
KT, SP = 'c=pemilik barang kontrak', 'c=pemilik barang spot'
KASUS = {
 'kapasitas: dermaga 200 m, alat 16 jam per hari, jam turun alat Feb 80, jam henti alat Mar 60, porsi henti pelanggan 60%, luas per alat 300':
  [(K+'KAPASITAS_FISIK', DM, None, 200), (K+'JAM_OPERASI_HARI', AL, None, 16), (K+'JAM_TURUN_ALAT', AL, 2, 80), (K+'JAM_HENTI_ALAT', AL, 3, 60),
   (K+'PORSI_HENTI_PELANGGAN', AL, None, .6), (K+'LUAS_PER_UNIT', AL, None, 300)],
 'permintaan: jam alat spot Jan 900 (melebihi kapasitas), lapangan kontrak Mar 250 rb, dermaga spot Feb 90 rb, volume +10%':
  [(K+'JAM_DIMINTA', AL + '|' + SP, 1, 900), (K+'JAM_DIMINTA', LP + '|' + KT, 3, 250000), (K+'JAM_DIMINTA', DM + '|' + SP, 2, 90000), ('L1.17.SKEN_VOL', '', None, .1)],
 'tarif tambat dan tumpuk: tambat spot 150, GT per meter 80, etmal 12 jam, tumpuk dasar kontrak 1.700, tumpuk lanjut spot 4.000, hari bebas spot 4, porsi lanjut kontrak 50%, dwell 10 hari':
  [(K+'TARIF_TAMBAT', SP, None, 150), (K+'GT_PER_METER', DM, None, 80), (K+'JAM_ETMAL', '', None, 12), (K+'TARIF_TUMPUK_DASAR', LP + '|' + KT, None, 1700),
   (K+'TARIF_TUMPUK_LANJUT', LP + '|' + SP, None, 4000), (K+'HARI_BEBAS', SP, None, 4), (K+'PORSI_HARI_LANJUT', KT, None, .5), (K+'DWELL_RATA', '', None, 10)],
 'layanan: produktivitas 100 ton per jam, 25 ton per truk, bongkar muat kontrak 16 rb, gerbang spot 70 rb, jasa kapal kontrak 3,2 jt, 150 m per kapal, 36 jam tambat, kepadatan 2,5':
  [(K+'PRODUKTIVITAS_ALAT', '', None, 100), (K+'TON_PER_TRUK', '', None, 25), (K+'TARIF_BONGKAR_MUAT', KT, None, 16000), (K+'TARIF_GERBANG', SP, None, 70000),
   (K+'TARIF_JASA_KAPAL', KT, None, 3200000), (K+'METER_PER_KAPAL', '', None, 150), (K+'JAM_TAMBAT_KUNJUNGAN', '', None, 36), (K+'KEPADATAN_TUMPUK', '', None, 2.5)],
 'biaya: TKBM 7 rb per ton, solar 24 liter per jam, harga solar 14 rb, suku cadang 0,8 per jam, harga suku cadang 300 rb, air 30 ton per kunjungan, regu 5 orang, mekanik 0,5 jam':
  [(K+'TARIF_TKBM', '', None, 7000), (K+'SOLAR_PER_JAM', '', None, 24), (K+'HARGA_SOLAR', '', None, 14000), (K+'SUKU_CADANG_PER_JAM', '', None, .8),
   (K+'HARGA_SUKU_CADANG', '', None, 300000), (K+'AIR_PER_KUNJUNGAN', '', None, 30), (K+'ORANG_PER_REGU', '', None, 5), (K+'JAM_MEKANIK_PER_JAM', '', None, .5)],
 'komersial: diskon nota lapangan kontrak 8%, dermaga kontrak nol, klaim susut lapangan spot 1%, belum bernota kontrak 7 hari, di muka kontrak Feb 200 jt':
  [(K+'DISKON_NOTA', LP + '|' + KT, None, .08), (K+'DISKON_NOTA', DM + '|' + KT, None, 0), (K+'KLAIM_SUSUT_PCT', LP + '|' + SP, None, .01),
   (K+'HARI_BELUM_NOTA', KT, None, 7), (E+'TERIMA_MUKA', KT, 2, 200e6)],
 'engine dan skenario: tarif air 5, tarif listrik nol, pemeliharaan alat 60 rb per jam alat, okupansi normal 90%, harga -5%, energi +10%, upah +5%':
  [(E+'POOL_AIR_TARIF', '', None, 5), (E+'POOL_LISTRIK_TARIF', '', None, 0), (E+'POOL_PEML_ALAT_TARIF', '', None, 60000), (E+'OKUPANSI_NORMAL', '', None, .9),
   ('L1.17.SKEN_HARGA', '', None, -.05), ('L1.17.SKEN_ENERGI', '', None, .1), ('L1.17.SKEN_UPAH', '', None, .05)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/OPS-43/paket', '/home/claude/backtest/OPS-43/masukan', 'o43x.xlsx', 'o43x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='o43u') else 1)
