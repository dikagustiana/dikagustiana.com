"""Uji ubah asumsi workbook OPS-37 3 bulan. Butuh o37x.xlsx dan o37x.json (lihat uji_ops37.sh)."""
import sys, ubah_umum
K, E = 'L3.OPS37.', 'L2.E6.'
EK, TR, KT, TG = 'v=truk engkel', 'v=truk tronton', 'v=trailer kontainer', 'v=truk tangki'
KD, OS, MB = 'c=kontrak dedicated', 'c=order spot', 'c=muatan balik'
KASUS = {
 'armada dan kapasitas: beli tronton Jan 6, trip trailer per hari 1,1, servis tronton Jan 4 hari, libur jalan engkel 4, kapasitas muat engkel 4 t, trip spot tronton Feb 140':
  [(K+'PEMBELIAN_TRUK', TR, 1, 6), (K+'TRIP_PER_HARI', KT, None, 1.1), (K+'HARI_SERVIS', TR, 1, 4), (K+'HARI_LIBUR_OPERASI', EK, None, 4),
   (K+'KAP_TONASE', EK, None, 4), (K+'VOL_TRIP', TR + '|' + OS, 2, 140)],
 'tarif dan vendor: kontrak tronton 10 jt per trip, tarif ton spot engkel 400 rb, surcharge spot tronton Mar 500 rb, porsi vendor tronton 30%, tarif vendor engkel 1,4 jt, skenario harga +5%':
  [(K+'TARIF_TRIP_KONTRAK', TR + '|' + KD, None, 10e6), (K+'TARIF_TON', EK + '|' + OS, None, 400000), (K+'SURCHARGE_TRIP', TR + '|' + OS, 3, 500000),
   (K+'PORSI_VENDOR', TR + '|' + OS, None, .3), (K+'TARIF_VENDOR_TRIP', EK + '|' + OS, None, 1.4e6), ('L1.17.SKEN_HARGA', '', None, .05)],
 'jarak dan solar: km kontrak tangki 180, balik bermuatan engkel 30%, porsi jarak balik trailer 45%, solar tronton 0,32 l/km, harga solar Feb 13,5 rb, selisih pakai solar 5%':
  [(K+'JARAK_TRIP', TG + '|' + KD, None, 180), (K+'ORDER_BALIK_PCT', EK, None, .3), (K+'PORSI_JARAK_BALIK', KT, None, .45), (K+'KONSUMSI_BBM', TR, None, .32),
   (K+'HARGA_SOLAR', '', 2, 13500), (E+'SELISIH_PAKAI', 'm=solar', None, .05)],
 'ban, servis, darurat: ban trailer 18, umur ban tronton 60 rb km, harga ban 3,5 jt, servis engkel 3 jt per kejadian, interval servis tangki 10 rb km, darurat engkel Feb 12 jt, klaim tronton 80%, hari klaim 60':
  [(K+'JUMLAH_BAN', KT, None, 18), (K+'UMUR_BAN_KM', TR, None, 60000), (K+'HARGA_BAN', '', None, 3.5e6), (K+'BIAYA_SERVIS_EVENT', EK, None, 3e6),
   (K+'KM_INTERVAL_SERVIS', TG, None, 10000), (K+'DARURAT_JALAN', EK, 2, 12e6), (K+'KLAIM_ASURANSI_PCT', TR, None, .8), (K+'HARI_KLAIM_ASURANSI', '', None, 60)],
 'awak dan uang jalan: sopir per trailer 1,5, jam jalan kontrak tronton 9, jam henti kontrak trailer 4, premi kontrak tronton 350 rb, uang jalan kontrak engkel 170 rb, hari kasbon 6, tarif jam 15 rb':
  [(K+'SOPIR_PER_TRUK', KT, None, 1.5), (K+'JAM_JALAN_TRIP', TR + '|' + KD, None, 9), (K+'JAM_HENTI_TRIP', KT + '|' + KD, None, 4),
   (K+'PREMI_SOPIR_TRIP', TR + '|' + KD, None, 350000), (K+'UJ_TRIP', EK + '|' + KD, None, 170000), (K+'HARI_KASBON_SOPIR', '', None, 6),
   ('L1.9.TARIF_JAM_HARIAN', '', None, 15000)],
 'susut dan muatan: susut kontrak tangki 0,5%, rasio klaim spot tronton 2, tonase spot trailer 23 t, tonase balik engkel 6 t (di atas kapasitas)':
  [(K+'SUSUT_PCT', TG + '|' + KD, None, .005), (K+'PORSI_TANGGUNG', TR + '|' + OS, None, 2), (K+'TONASE_TRIP', KT + '|' + OS, None, 23),
   (K+'TONASE_TRIP', EK + '|' + MB, None, 6)],
 'pool dan kapasitas normal: bengkel 8 rb per unit-hari siap, utilitas Mar 4 rb, porsi variabel pemeliharaan 60%, kapasitas normal 90%, energi +10%':
  [(E+'POOL_BENGKEL_TARIF', '', 1, 8000), (E+'POOL_UTILITAS_TARIF', '', 3, 4000), (E+'POOL_VAR_PCT', 'g=pemeliharaan pool', None, .6), (E+'KAP_NORMAL', '', None, .9),
   ('L1.17.SKEN_ENERGI', '', None, .1)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/OPS-37/paket', '/home/claude/backtest/OPS-37/masukan', 'o37x.xlsx', 'o37x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='o37u') else 1)
