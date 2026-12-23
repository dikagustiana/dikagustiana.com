"""Uji ubah asumsi workbook OPS-56 3 bulan (data REKAAN, tanpa kunci). Butuh o56x.xlsx dan o56x.json (lihat uji_ops56.sh).
Enam dari tujuh kasus seluruhnya input lapis khusus OPS-56; kasus ke-7 engine dan skenario."""
import sys, ubah_umum
K, E = 'L3.OPS56.', 'L2.E5.'
ZR, ZK = 't=zona ritel', 't=zona kantor'
AN, LN, KT = 'c=penyewa anchor', 'c=penyewa lini', 'c=penyewa kantor'
RA, RL, KK = ZR + '|' + AN, ZR + '|' + LN, ZK + '|' + KT
KASUS = {
 'kapasitas dan permintaan: NLA ritel 21.000 m2, renovasi Feb 1.500 m2, lini diminta Feb 13.000 (melebihi luas), kantor diminta Mar 7.500':
  [(K+'NLA', ZR, None, 21000), (K+'M2_TIDAK_DISEWA', ZR, 2, 1500), (K+'M2_DIMINTA', RL, 2, 13000), (K+'M2_DIMINTA', KK, 3, 7500)],
 'perjanjian: lini baru Jan 1.000 m2, kantor terlambat 30 hari, kantor habis Feb 1.500, lini diperpanjang Mar 300, anchor kosong 120 hari':
  [(K+'M2_BARU', RL, 1, 1000), (K+'HARI_TERLAMBAT', KT, None, 30), (K+'M2_HABIS', KK, 2, 1500), (K+'M2_DIPERPANJANG', RL, 3, 300), (K+'HARI_KOSONG', AN, None, 120)],
 'tarif dan bebas sewa: lama lini 310 rb, baru kantor 170 rb, porsi baru anchor Mar 50%, masa lini 24, bebas kantor 6, bebas berjalan lini Feb 15%, diskon kantor Jan 5%, acuan lini 300 rb':
  [(K+'TARIF_LAMA', RL, None, 310000), (K+'TARIF_BARU', KK, None, 170000), (K+'PORSI_BARU', RA, 3, .5), (K+'MASA_SEWA', LN, None, 24), (K+'BULAN_BEBAS', KT, None, 6),
   (K+'PORSI_BEBAS_BERJALAN', RL, 2, .15), (K+'DISKON_SEWA', KK, 1, .05), (K+'TARIF_ACUAN', RL, None, 300000)],
 'deposit, di muka, insentif, komisi, properti: fit-out anchor 1,5 jt/m2, deposit lini 6 bulan, potongan kantor 20%, di muka lini 40%, anchor 12 bulan, komisi kantor 8%, perolehan properti Feb 1 M':
  [(K+'FITOUT_PER_M2', AN, None, 1500000), (K+'DEPOSIT_BULAN', LN, None, 6), (K+'POTONG_PCT', KT, None, .2), (K+'PORSI_MUKA', LN, None, .4), (K+'BULAN_MUKA', AN, None, 12),
   (K+'KOMISI_PCT', KT, None, .08), (K+'PEROLEHAN_PROPERTI', '', 2, 1000000000)],
 'layanan tambahan: SC ritel 90%, SC lini 80 rb, listrik kantor 30 kWh, pemulihan anchor 1.800, omzet lini 4 jt, bagi hasil anchor 8%, porsi bagi hasil 80%, kendaraan ritel 5, parkir kantor 6 rb, atrium Feb 28 hari @ 15 jt':
  [(K+'PORSI_SC', ZR, None, .9), (K+'TARIF_SC', LN, None, 80000), (K+'PEMAKAIAN_LISTRIK', ZK, None, 30), (K+'TARIF_PEMULIHAN', AN, None, 1800), (K+'OMZET_M2', LN, None, 4000000),
   (K+'PERSEN_OMZET', AN, None, .08), (K+'PORSI_TOR', '', None, .8), (K+'KENDARAAN_M2', ZR, None, 5), (K+'TARIF_PARKIR', KT, None, 6000), (K+'ATRIUM_TERJUAL', '', 2, 28),
   (K+'TARIF_ATRIUM', LN, None, 15000000)],
 'biaya gedung: listrik bersama 1,1 M, air 150 jt, M&E 300 jt, bangunan 220 jt, kebersihan dan keamanan 700 jt, asuransi 110 jt, air ritel 0,5 m3, listrik pemasok 1.600, air 15 rb, bahan kantor 0,06, harga bahan Mar 170 rb':
  [(K+'LISTRIK_GEDUNG', '', None, 1100000000), (K+'AIR_GEDUNG', '', None, 150000000), (K+'PERAWATAN_ME', '', None, 300000000), (K+'PERAWATAN_BANGUNAN', '', None, 220000000),
   (K+'KEBERSIHAN_KEAMANAN', '', None, 700000000), (K+'ASURANSI_GEDUNG', '', None, 110000000), (K+'PEMAKAIAN_AIR', ZR, None, .5), (K+'HARGA_PEMASOK_LISTRIK', '', None, 1600),
   (K+'HARGA_AIR', '', None, 15000), (K+'PERAWATAN_PER_M2', ZK, None, .06), (K+'HARGA_PERAWATAN', '', 3, 170000)],
 'engine dan skenario: okupansi normal 80%, listrik per jam alat 200 rb, jam orang ritel 0,1, juru parkir 400, harga -5%, volume +5%, energi +10%':
  [(E+'OKUPANSI_NORMAL', '', None, .8), (E+'POOL_LISTRIK_TARIF', '', None, 200000), (E+'JAM_ORANG_UNIT', ZR, None, .1), (E+'TARIF_BORONG_Q', 'q=parkir', None, 400),
   ('L1.17.SKEN_HARGA', '', None, -.05), ('L1.17.SKEN_VOL', '', None, .05), ('L1.17.SKEN_ENERGI', '', None, .1)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/OPS-56/paket', '/home/claude/backtest/OPS-56/masukan', 'o56x.xlsx', 'o56x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='o56u') else 1)
