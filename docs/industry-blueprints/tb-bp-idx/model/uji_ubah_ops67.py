"""Uji ubah asumsi workbook OPS-67 3 bulan. Butuh o67x.xlsx dan o67x.json (lihat uji_ops67.sh)."""
import sys, ubah_umum
K, E = 'L3.OPS67.', 'L2.E12.'
TK, HT, PT = 'c=tiket pesawat', 'c=hotel dan akomodasi darat', 'c=paket tur grup'
VS, IB, KR = 'c=visa dan dokumen perjalanan', 'c=perjalanan ibadah', 'c=korporat berkredit'
KASUS = {
 'volume dan harga per kanal: pesanan tiket Feb 5000 dan paket tur Mar 450, harga tiket Jan 1,7 jt, harga ibadah 32 jt, skenario volume +10% dan harga -5%':
  [(K+'VOL_PESANAN', TK, 2, 5000), (K+'VOL_PESANAN', PT, 3, 450), (K+'HARGA_JUAL_UNIT', TK, 1, 1.7e6), (K+'HARGA_JUAL_UNIT', IB, 1, 32e6),
   ('L1.17.SKEN_VOL', '', None, .1), ('L1.17.SKEN_HARGA', '', None, -.05)],
 'peran agen dan komisi: take rate hotel 15%, insentif volume tiket 1%, komisi dibalik korporat 100%, pembatalan tiket 8%, biaya layanan korporat 50 rb, beban jual khusus hotel Feb 12 jt':
  [(K+'TAKE_RATE_KONTRAK', HT, None, .15), (K+'INSENTIF_VOLUME_PCT', TK, None, .01), (K+'PORSI_KOMISI_DIBALIK', KR, None, 1), (K+'TINGKAT_BATAL', TK, None, .08),
   (K+'BIAYA_LAYANAN_UNIT', KR, None, 50000), (E+'BEBAN_JUAL_LAIN', HT, 2, 12e6)],
 'promo dan poin: promo tiket 3%, promo visa Mar 8%, poin terbit paket tur 1%, tebus poin tiket 30%, hangus poin paket tur 10%, insentif mitra hotel 3%':
  [(K+'PROMO_PENGGUNA_PCT', TK, 1, .03), (K+'PROMO_PENGGUNA_PCT', VS, 3, .08), (K+'POIN_TERBIT_PCT', PT, None, .01), (K+'TEBUS_POIN_L3', TK, None, .3),
   (K+'HANGUS_POIN_L3', PT, None, .1), (K+'INSENTIF_MITRA_L3', HT, None, .03)],
 'dana titipan dan dana pelanggan: hari titip hotel 10, hari refund tiket 30, utang pemasok korporat 20 hari, kredit korporat 50%, penampung korporat 50%, dompet tiket 15 hari, pungutan tiket 12% ditahan 20 hari, uang muka paket tur 30 hari, setoran jamaah Feb 1,2 M, porsi jamaah 60%':
  [(K+'HARI_TITIP_L3', HT, None, 10), (K+'HARI_REFUND_PEMASOK', TK, None, 30), (K+'HARI_UTANG_PEMASOK_L3', KR, None, 20), (K+'PORSI_KREDIT_KORPORAT', KR, None, .5),
   (K+'PORSI_PENAMPUNG_L3', KR, None, .5), (K+'HARI_DOMPET_L3', TK, None, 15), (K+'PUNGUTAN_TIKET_PCT', TK, None, .12), (K+'HARI_SETOR_PUNGUTAN_L3', TK, None, 20),
   (K+'HARI_MUKA_BAYAR', PT, None, 30), (E+'SETORAN_JAMAAH', IB, 2, 1.2e9), (K+'PORSI_JAMAAH_L3', IB, None, .6)],
 'blok kuota dan refund: hangus blok tiket 20%, hari stok paket tur 20, tarif net ibadah 13 jt, porsi deposit paket tur 50%, deposit Feb 300 jt, pembatalan paket tur 6%, kuota paket tur 400':
  [(K+'HANGUS_BLOK_PCT', TK, None, .2), (K+'HARI_STOK_BLOK_L3', PT, None, 20), (K+'HARGA_BELI_NET', IB, None, 13e6), (K+'PORSI_DEPOSIT_BLOK', PT, None, .5),
   (E+'DEPOSIT_BAYAR', PT, 2, 3e8), (K+'TINGKAT_BATAL', PT, None, .06), (K+'KUOTA_BLOK', PT, None, 400)],
 'biaya langsung: akomodasi paket tur 1,5 jt, pihak ketiga ibadah 3 jt, kartu korporat 1,5%, kompensasi hotel 0,5%, penipuan tiket 0,2%, kasbon paket tur 10 hari, utang biaya ibadah 30 hari, skenario harga beli +5%':
  [(K+'BIAYA_TUR_KOMPONEN', PT + '|m=akomodasi dan hotel', None, 1.5e6), (K+'PIHAK3_PER_UNIT', IB, None, 3e6), (K+'BIAYA_KARTU_PCT', KR, None, .015), (K+'KOMP_KELUHAN_PCT', HT, None, .005),
   (K+'FRAUD_PCT_L3', TK, None, .002), (K+'HARI_KASBON_L3', PT, None, 10), (K+'HARI_UTANG_BIAYA_L3', IB, None, 30), ('L1.17.SKEN_BAHAN', '', None, .05)],
 'tarif pool: sistem 4 rb per unit, pusat layanan Jan 10 rb per jam, dasar platform 30 jt, variabel sistem 60%, kapasitas normal 75%, jam sistem ibadah 0,3, luas paket tur 70, energi +10%':
  [(E+'POOL_SISTEM_TARIF', '', 1, 4000), (E+'POOL_PUSAT_LAYANAN_TARIF', '', 1, 10000), (E+'POOL_PLATFORM_DASAR', '', None, 30e6), (E+'POOL_VAR_PCT', 'g=sistem reservasi dan distribusi', None, .6),
   (E+'KAP_NORMAL', '', None, .75), (E+'JAM_SISTEM_UNIT', IB, None, .3), (E+'LUAS_KANAL', PT, None, 70), ('L1.17.SKEN_ENERGI', '', None, .1)],
 'upah: pemandu harian 8 orang, jam kerja 7,5, tarif jam harian 30 rb, gaji pokok langsung naik, jam layanan visa 1,5, upah +4%':
  [(K+'PEMANDU_HARIAN', '', None, 8), (E+'JAM_KERJA_ORANG', '', None, 7.5), ('L1.9.TARIF_JAM_HARIAN', '', None, 30000), ('L1.9.GAJI_POKOK', 'k=LANGSUNG', None, 6.5e6),
   (K+'JAM_LAYANAN_PENAWARAN', VS, None, 1.5), ('L1.17.SKEN_UPAH', '', None, .04)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/OPS-67/paket', '/home/claude/backtest/OPS-67/masukan', 'o67x.xlsx', 'o67x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='o67u') else 1)
