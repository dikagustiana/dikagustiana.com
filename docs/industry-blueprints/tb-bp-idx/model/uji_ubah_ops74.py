"""Uji ubah asumsi workbook OPS-74 (dua engine: langganan perangkat lunak E10 + implementasi E8) 3 bulan. Butuh o74x.xlsx dan o74x.json
(lihat uji_ops74.sh). Kasus 1 dan 2 mengubah aliran antar-engine (penjualan implementasi internal dan biaya pasokan, penjualan internal engine
langganan, porsi biaya bersama); kasus 3-5 menyentuh lapis khusus (langganan: pelanggan, jenjang, prabayar, bundel; lisensi, pengembangan,
kapasitas; implementasi: permintaan, jam, kapitalisasi); kasus 6 tarif pool engine langsung dan lapis umum/skenario."""
import sys, ubah_umum
K, E8, E10 = 'L3.OPS74.', 'L2.E8.', 'L2.E10.'
CE, CU, CL, CI, CD = ('c=langganan perusahaan', 'c=langganan usaha kecil dan menengah', 'c=lisensi perpetual', 'c=implementasi dan kustomisasi',
                      'c=dukungan berbayar berbasis jam')
ENT, UKM, PERP = 'o=paket langganan perusahaan', 'o=paket langganan usaha kecil dan menengah', 'o=paket lisensi perpetual dengan pemeliharaan'
GW, KU, KB = 'v=perangkat gerbang pelanggan', 'w=kluster server utama', 'w=kluster penyewa bersama'
IMP, DUK, KI = 'p=implementasi dan kustomisasi', 'p=dukungan berbayar berbasis jam', 'r=konsultan implementasi'
bln = lambda i, x, vs: [(i, x, m + 1, v) for m, v in enumerate(vs)]     # isian bulanan: tiap bulan diubah
KASUS = {
 'antar-engine: porsi implementasi internal 30%, orientasi dicatat langganan 12 paket per bulan x 55 jt (tidak sama dengan penjualan internal), '
 'langganan menjual 5% kanal perusahaan ke tim implementasi':
  [(K+'PORSI_INTERNAL_E8', CI, None, .3), *bln(K+'VOL_DISTRIBUSI_E10', '', (12, 12, 12)), (K+'BIAYA_PASOKAN_UNIT_E10', '', None, 55000000),
   (K+'PORSI_INTERNAL_E10', CE, None, .05)],
 'antar-engine: porsi bersama langganan 60% implementasi 35% (tidak utuh, cek lapis khusus dan cek biaya bersama menyala), porsi peran konsultan 22%':
  [(K+'PORSI_BERSAMA_E10', '', None, .6), (K+'PORSI_BERSAMA_E8', '', None, .35), (K+'PORSI_PERAN_E8', KI, None, .22)],
 'langganan: pelanggan baru perusahaan Feb 20, churn usaha kecil 5%, ARPU usaha kecil 500 rb, batas jenjang dasar 800, tarif jenjang tambahan 20, '
 'prabayar perusahaan 60%, komisi perusahaan 30 jt, gerbang 450 USD, porsi gerbang dijual 50%':
  [(K+'PEL_BARU_E10', ENT + '|' + CE, 2, 20), *bln(K+'CHURN_PCT_E10', UKM, (.05, .05, .05)), *bln(K+'ARPU_E10', UKM + '|' + CU, (500000, 500000, 500000)),
   (K+'BATAS_ATAS_E10', UKM + '|t=jenjang dasar', None, 800), (K+'BATAS_BAWAH_E10', UKM + '|t=jenjang tambahan', None, 800),
   (K+'TARIF_JENJANG_E10', UKM + '|t=jenjang tambahan', None, 20), (K+'PORSI_PRABAYAR_E10', ENT, None, .6), (K+'KOMISI_UNIT_E10', ENT + '|' + CE, None, 30000000),
   *bln(K+'HARGA_USD_E10', GW, (450, 450, 450)), (K+'PORSI_DIJUAL_E10', GW, None, .5)],
 'langganan: lisensi baru Feb 6, harga lisensi 500 jt, pemeliharaan 22%, jam pengembangan Mar 3.000, rilis Feb 30%, umur perangkat lunak 48, '
 'kapasitas kluster bersama Feb 9.000 (di bawah beban), henti Mar 200 menit, kontrak merugi Jan 60 jt':
  [(K+'LIS_BARU_E10', PERP + '|' + CL, 2, 6), (K+'HARGA_LISENSI_E10', PERP + '|' + CL, None, 500000000), (K+'PORSI_PEMELIHARAAN_E10', PERP, None, .22),
   (K+'JAM_FASE_E10', 'h=pengembangan', 3, 3000), (K+'PORSI_RILIS_E10', '', 2, .3), (K+'UMUR_MANFAAT_E10', '', None, 48),
   (K+'KAP_JARINGAN_E10', KB, 2, 9000), (K+'MENIT_HENTI_E10', ENT, 3, 200), (K+'BEBAN_RUGI_KONTRAK_E10', '', 1, 60000000)],
 'implementasi: permintaan Feb 50 paket, tolak Jan 3, tarif dukungan 500 rb, jam konsultan per paket 90, kapitalisasi Jan 15%, uang muka Feb 300 jt, '
 'subkontraktor 5 jt, utilisasi normal 90%, lisensi alat bantu 170 USD':
  [(K+'PERMINTAAN_E8', IMP + '|' + CI, 2, 50), (K+'TOLAK_UNIT_E8', IMP + '|' + CI, 1, 3), (K+'HARGA_E8', DUK + '|' + CD, None, 500000),
   (K+'JAM_UNIT_E8', IMP + '|' + KI, None, 90), (K+'PORSI_KAPITAL_E8', '', 1, .15), (K+'UM_KONTRAK_TERIMA_E8', CI, 2, 300000000),
   (K+'SUBKON_UNIT_E8', IMP, None, 5000000), (K+'KAP_NORMAL_E8', '', None, .9), *bln(K+'HARGA_USD_E8', 'm=lisensi alat bantu proyek', (170, 170, 170))],
 'tarif pool engine langsung dan lapis umum: pusat data 3.000 per jam server, kendaraan 2.500 per jam orang, volume +10%, harga +5%, upah +5%, '
 'orang langsung 120, DSO kanal perusahaan 45, kurs 17.000':
  [*bln(E10+'POOL_PUSAT_DATA_TARIF', '', (3000, 3000, 3000)), *bln(E8+'POOL_KENDARAAN_TARIF', '', (2500, 2500, 2500)), ('L1.17.SKEN_VOL', '', None, .1), ('L1.17.SKEN_HARGA', '', None, .05),
   ('L1.17.SKEN_UPAH', '', None, .05), ('L1.9.HC_DASAR', 'k=LANGSUNG', 1, 120), *bln('L1.14.DSO', CE, (45, 45, 45)), ('L1.1.KURS', '', None, 17000)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/OPS-74/paket', '/home/claude/backtest/OPS-74/masukan', 'o74x.xlsx', 'o74x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='o74u') else 1)
