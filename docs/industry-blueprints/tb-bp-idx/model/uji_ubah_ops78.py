"""Uji ubah asumsi workbook OPS-78 (dua engine: instalasi pengolahan, transmisi, dan terminal E3 + jaringan ritel gas dan air E10) 3 bulan.
Butuh o78x.xlsx dan o78x.json (lihat uji_ops78.sh). Kasus 1 dan 2 mengubah aliran antar-engine (pasok internal dan harga transfer, biaya pasokan,
porsi biaya bersama); kasus 3-5 menyentuh lapis khusus (instalasi: rendemen, transmisi, retribusi, aset kelolaan, ambil-atau-bayar; ritel:
pelanggan, tarif blok, kompensasi, sambungan, prabayar, kapasitas jaringan); kasus 6-7 engine E10 langsung dan lapis umum/skenario."""
import sys, ubah_umum
K, E3, E10 = 'L3.OPS78.', 'L2.E3.', 'L2.E10.'
GP, AB, KIM = 'm=gas dari pemasok', 'm=air baku', 'm=bahan kimia olah'
AIR, TV = 'p=air bersih olahan', 'p=jasa transmisi gas per volume'
OLAH = 's=pengolahan'
RG, RA = 'c=ritel gas', 'c=ritel air'
RTG, KIG, RTA, NIA = 'o=rumah tangga gas', 'o=komersial dan industri gas', 'o=rumah tangga air', 'o=niaga dan industri air'
MTR, PIPA = 'v=meter pelanggan', 'v=pipa sambung pelanggan'
bln = lambda i, x, vs: [(i, x, m + 1, v) for m, v in enumerate(vs)]     # isian bulanan: tiap bulan diubah
KASUS = {
 'antar-engine: pasok gas ke ritel Feb 3,1 juta m3 tanpa mengubah volume masuk jaringan (cek volume engine menyala), harga gas pemasok 0,27 USD (harga transfer dan biaya pasokan ritel ikut)':
  [(K+'PASOK_RITEL_GAS', '', 2, 3100000), (K+'HARGA_USD_E3', GP, None, .27)],
 'antar-engine: porsi bersama instalasi 65% ritel 30% (tidak utuh, cek lapis khusus dan cek biaya bersama menyala), volume masuk jaringan Mar 6,9 juta m3, harga +5%':
  [(K+'PORSI_BERSAMA_E3', '', None, .65), (K+'PORSI_BERSAMA_E10', '', None, .3), (K+'VOL_DISTRIBUSI_E10', '', 3, 6900000), ('L1.17.SKEN_HARGA', '', None, .05)],
 'instalasi: rendemen olah air 94%, koagulan 0,04 kg/m3, transmisi pihak ketiga Feb 9,5 juta m3, tarif transmisi 480, retribusi 150, listrik dasar 500 jt, utilisasi normal 85%':
  [(K+'REND_PCT_E3', AIR + '|' + OLAH, None, .94), (K+'RESEP_MASUK_E3', AIR + '|' + KIM, None, .04), (K+'VOL_TRANSMISI', TV, 2, 9500000),
   (K+'TARIF_TRANSMISI', TV, None, 480), (K+'TARIF_RETRIBUSI', '', None, 150), (K+'POOL_LISTRIK_DASAR_E3', '', None, 500000000), (K+'KAP_NORMAL_E3', '', None, .85)],
 'instalasi: aset kelolaan Jan 1 M, deplesi 200 jt, provisi Mar 250 jt, hari bayar retribusi 45, minimum gas 3,3 juta m3 tebus 50%, hari WIP air 1, harga kimia 11.000':
  [(K+'CAPEX_ASET_LAIN_E3', '', 1, 1000000000), (K+'DEPLESI_ASET_LAIN_E3', '', None, 200000000), (K+'BEBAN_PROVISI_E3', '', 3, 250000000),
   (K+'HARI_BAYAR_ROYALTI_E3', '', None, 45), (K+'VOL_MIN_KONTRAK', GP, None, 3300000), (K+'PORSI_TEBUS', GP, None, .5), (K+'HARI_WIP_E3', AIR, None, 1),
   (K+'HARGA_LOKAL_E3', KIM, None, 11000)],
 'ritel: pelanggan baru rumah tangga air Feb 3.000, churn industri gas 1%, tarif progresif rumah tangga gas 6.500, kompensasi air 600, pipa dijual 60%, prabayar air 40%, meter 48 USD, kapasitas jaringan air Mar 3 juta':
  [(K+'PEL_BARU_E10', RTA + '|' + RA, 2, 3000), (K+'CHURN_PCT_E10', KIG, None, .01), (K+'TARIF_JENJANG_E10', RTG + '|t=blok progresif', None, 6500),
   (K+'KOMPENSASI_UNIT_E10', RTA + '|' + RA, None, 600), (K+'PORSI_DIJUAL_E10', PIPA, None, .6), (K+'PORSI_PRABAYAR_E10', RTA, None, .4),
   (K+'HARGA_USD_E10', MTR, None, 48), (K+'KAP_JARINGAN_E10', 'w=jaringan air', 3, 3000000)],
 'engine E10 langsung: SSP pipa 2 jt, pipa industri gas ditagih 7 jt, umur sistem tagihan 36 bulan, pungutan gas 0,5%, garansi industri 3%, henti industri gas Mar 200 menit, tiket air 0,05':
  [(E10+'SSP_PERANGKAT', PIPA, None, 2000000), (E10+'BAYAR_PERANGKAT', KIG + '|' + PIPA, None, 7000000), (E10+'UMUR_MANFAAT', '', None, 36),
   (E10+'PUNGUTAN_PCT', RG, None, .005), (E10+'GARANSI_PCT', KIG, None, .03), (E10+'MENIT_HENTI', KIG, 3, 200), (E10+'TIKET_PER_PEL', RTA, None, .05)],
 'lapis umum dan skenario: volume +10%, upah +5%, operator langsung 260, DSO ritel gas 35, kurs 17.000, transmisi kena PPN separuh':
  [('L1.17.SKEN_VOL', '', None, .1), ('L1.17.SKEN_UPAH', '', None, .05), ('L1.9.HC_DASAR', 'k=LANGSUNG', 1, 260), *bln('L1.14.DSO', RG, (35, 35, 35)),
   ('L1.1.KURS', '', None, 17000), ('L1.13.PORSI_KENA_PPN', 'c=pengguna transmisi pihak ketiga', None, .5)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/OPS-78/paket', '/home/claude/backtest/OPS-78/masukan', 'o78x.xlsx', 'o78x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='o78u') else 1)
