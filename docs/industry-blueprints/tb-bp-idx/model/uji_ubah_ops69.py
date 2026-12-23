"""Uji ubah asumsi workbook OPS-69 (dua engine: stasiun siaran E5 + platform TV berbayar dan streaming E10) 3 bulan. Butuh o69x.xlsx dan o69x.json
(lihat uji_ops69.sh). Kasus 1 dan 2 mengubah aliran antar-engine (penjualan lisensi internal dan biaya pasokan, porsi biaya bersama, transponder);
kasus 3-5 menyentuh lapis khusus (stasiun: iklan, konsesi, konten; platform: pelanggan, bundel, prabayar); kasus 6-7 engine E10 langsung dan
lapis umum/skenario."""
import sys, ubah_umum
K, E5, E10 = 'L3.OPS69.', 'L2.E5.', 'L2.E10.'
DS, PL = 't=detik slot iklan', 't=paket lisensi dan hak siar'
AG, ML, TV, ST = 'c=agensi iklan dan sponsor', 'c=mitra lisensi dan distributor hak', 'c=langganan TV berbayar', 'c=langganan layanan streaming'
PTV, PST = 'o=paket TV berbayar', 'o=paket layanan streaming'
DK, HF, JS, JL = 'v=perangkat penerima dan dekoder', 'o=hak penggunaan frekuensi siaran', 'w=judul produksi sendiri', 'w=judul lisensi pihak ketiga'
bln = lambda i, x, vs: [(i, x, m + 1, v) for m, v in enumerate(vs)]     # isian bulanan: tiap bulan diubah
KASUS = {
 'antar-engine: porsi lisensi internal 40%, paket dipesan Feb 22 (di atas minimum), biaya pasokan 8 paket per bulan x 95 jt (tidak sama dengan penjualan internal)':
  [(E5+'PORSI_INTERNAL', ML, None, .4), (K+'PAKET_DIPESAN', '', 2, 22), *bln(E10+'VOL_DISTRIBUSI', '', (8, 8, 8)), (E10+'BIAYA_PASOKAN_UNIT', '', None, 95000000)],
 'antar-engine: porsi bersama stasiun 70% platform 25% (tidak utuh, cek lapis khusus dan cek biaya bersama menyala), transponder disewa 12 dengan porsi TV 70% streaming 30%':
  [(K+'PORSI_BERSAMA_E5', '', None, .7), (K+'PORSI_BERSAMA_E10', '', None, .25),
   (K+'TRANSPONDER_DISEWA', '', None, 12), (K+'PORSI_TRANSPONDER', PTV, None, .7), (K+'PORSI_TRANSPONDER', PST, None, .3)],
 'stasiun: detik dipesan Mar 300.000 (melebihi kapasitas), detik tersedia 8.500, tarif paket 100 jt, diskon agensi 18%, okupansi normal 75%, hari tutup Feb 3':
  [(K+'DETIK_DIPESAN', '', 3, 300000), (K+'DETIK_IKLAN_TERSEDIA', '', None, 8500), (K+'TARIF_PAKET', '', None, 100000000), (K+'DISKON_PCT_E5', DS + '|' + AG, None, .18),
   (K+'OKUPANSI_NORMAL_E5', '', None, .75), (K+'HARI_TUTUP_E5', DS, 2, 3)],
 'stasiun: sisa masa hak 60 bulan, kewajiban frekuensi Feb 1,5 M, bagi hasil 5%, konten lisensi Feb 2 M, sisa tayang judul sendiri Mar 100, nilai pulih Feb 13 M':
  [*bln(K+'SISA_MASA_HAK', '', (60, 59, 58)), (K+'KEWAJIBAN_KONSESI_E5', HF, 2, 1500000000), (K+'PCT_BAGI_E5', 'o=bagi hasil pemilik hak lisensi', None, .05),
   (K+'KAP_KONTEN_E5', JL, 2, 2000000000), (K+'SISA_TAYANG_E5', JS, 3, 100), (K+'NILAI_PULIH_E5', JL, 2, 13000000000)],
 'platform: pelanggan baru streaming Feb 15.000, churn TV 3%, ARPU streaming 55 rb, porsi dekoder dijual 70%, prabayar TV 50%, kedaluwarsa 3%, komisi TV 150 rb, dekoder 40 USD':
  [(K+'PEL_BARU_E10', PST + '|' + ST, 2, 15000), *bln(K+'CHURN_PCT_E10', PTV, (.03, .03, .03)), *bln(K+'ARPU_E10', PST + '|' + ST, (55000, 55000, 55000)), (K+'PORSI_DIJUAL_E10', DK, None, .7),
   (K+'PORSI_PRABAYAR_E10', PTV, None, .5), (K+'PORSI_KEDALUWARSA_E10', PTV, None, .03), (K+'KOMISI_UNIT_E10', PTV + '|' + TV, None, 150000), *bln(K+'HARGA_USD_E10', DK, (40, 40, 40))],
 'engine E10 langsung: kapasitas platform Feb 380.000 (di bawah beban), umur perangkat lunak 24 bulan, pungutan TV 1%, garansi 4%, kontrak merugi Jan 80 jt, henti streaming Mar 120 menit, PPV 0,4 film':
  [(E10+'KAP_JARINGAN', 'w=platform siaran dan streaming', 2, 380000), (E10+'UMUR_MANFAAT', '', None, 24), (E10+'PUNGUTAN_PCT', TV, None, .01),
   (E10+'GARANSI_PCT', PTV, None, .04), (E10+'BEBAN_RUGI_KONTRAK', '', 1, 80000000), (E10+'MENIT_HENTI', PST, 3, 120), (E10+'VOL_PEL', PTV + '|' + TV, None, .4)],
 'lapis umum dan skenario: volume +10%, harga +5%, upah +5%, operator langsung 120, DSO agensi 75, kurs 17.000':
  [('L1.17.SKEN_VOL', '', None, .1), ('L1.17.SKEN_HARGA', '', None, .05), ('L1.17.SKEN_UPAH', '', None, .05), ('L1.9.HC_DASAR', 'k=LANGSUNG', 1, 120),
   *bln('L1.14.DSO', AG, (75, 75, 75)), ('L1.1.KURS', '', None, 17000)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/OPS-69/paket', '/home/claude/backtest/OPS-69/masukan', 'o69x.xlsx', 'o69x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='o69u') else 1)
