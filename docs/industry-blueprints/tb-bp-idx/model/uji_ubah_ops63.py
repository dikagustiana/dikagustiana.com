"""Uji ubah asumsi workbook OPS-63 (jasa TI rekaan, dua engine E8 + E7) 3 bulan. Butuh o63x.xlsx dan o63x.json (lihat uji_ops63.sh).
Kasus 1 dan 2 mengubah aliran antar-engine (penjualan internal jam konsultan ke proyek, penjualan proyek ke konsultan, porsi biaya
bersama, kanal bersama di lapis umum); kasus 3 sampai 5 menyentuh lapis khusus; kasus 6 lapis umum dan skenario."""
import sys, ubah_umum
K, E7, E8 = 'L3.OPS63.', 'L2.E7.', 'L2.E8.'
TM, HWL, PRY, LYN = 'c=jam orang (T&M)', 'c=perangkat dan lisensi pihak ketiga', 'c=proyek harga tetap dan milestone', 'c=layanan terkelola berlangganan'
JAM, HW, LIS = 'p=jam konsultasi dan implementasi', 'p=perangkat keras pihak ketiga', 'p=lisensi pihak ketiga'
PROY, LAYN = 'r=proyek harga tetap per milestone', 'r=layanan terkelola berlangganan'
BGN, OPS = 'i=pembangunan dan integrasi', 'i=operasi dan dukungan'
KASUS = {
 'antar-engine: penjualan internal jam konsultan 15%, porsi subkon pembangunan Feb 50%, porsi bersama konsultan 60% implementasi 40%, DSO proyek 60 hari':
  [(K+'PORSI_INTERNAL_E8', TM, None, .15), (K+'PORSI_SUBKON_E7', PROY + '|' + BGN, 2, .5), (K+'PORSI_BERSAMA_E8', '', None, .6),
   (K+'PORSI_BERSAMA_E7', '', None, .4), ('L1.14.DSO', PRY, 1, 60)],
 'antar-engine: proyek menjual 5% kanal proyek ke konsultan (dieliminasi), porsi bersama tidak utuh (65% + 30%), tarif jam 450 rb, CKPN layanan 2%':
  [(K+'PORSI_INTERNAL_E7', PRY, None, .05), (K+'PORSI_BERSAMA_E7', '', None, .3), (K+'TARIF_JAM_E8', '', None, 450000), ('L1.14.CKPN_PCT', LYN, None, .02)],
 'konsultan: permintaan jam Feb 9.000, prinsipal perangkat 50% dan lisensi 100%, harga jual perangkat 85 jt, diskon jam 8%, belum ditagih jam 20 hari, kapitalisasi 25%, junior 50% jam':
  [(K+'PERMINTAAN_E8', JAM + '|' + TM, 2, 9000), (K+'PRINSIPAL_HW', '', None, .5), (K+'PRINSIPAL_LIS', '', None, 1), (K+'HARGA_JUAL_HW', '', None, 85000000),
   (K+'DISKON_E8', JAM + '|' + TM, None, .08), (K+'HARI_WIP_E8', TM, None, 20), (K+'PORSI_KAPITAL_E8', '', None, .25), (K+'JAM_UNIT_E8', JAM + '|r=konsultan junior', None, .5)],
 'proyek: nilai kontrak proyek 11 M (kontrak merugi), overrun 30%, kurva pembangunan Feb 15%, uang muka layanan 30%, termin proyek Mar 20%, garansi 2%':
  [(K+'HARGA_KONTRAK_E7', PROY, None, 11000000000), (K+'OVERRUN_E7', PROY, None, .3), (K+'KURVA_E7', PROY + '|' + BGN, 2, .15), (K+'UM_E7', LAYN, None, .3),
   (K+'TERMIN_E7', PROY, 3, .2), (K+'GARANSI_E7', PROY, None, .02)],
 'sumber daya proyek: 4 lingkungan (di atas kapasitas), utilisasi normal 95%, harga lisensi cloud Mar 1,7 jt, ruang tim 60 jt, jam lingkungan pembangunan 8, koefisien lisensi operasi 0,8':
  [(K+'UNIT_SD_E7', 's=lingkungan pengembangan dan uji proyek', None, 4), (K+'KAP_NORMAL_E7', '', None, .95), (K+'HARGA_LOKAL_E7', 'm=lisensi dan layanan cloud proyek', 3, 1700000),
   (K+'KANTOR_E7', '', None, 60000000), (K+'JAM_SD_E7', 'i=pembangunan dan integrasi|s=lingkungan pengembangan dan uji proyek', None, 8),
   (K+'KOEF_E7', OPS + '|m=lisensi dan layanan cloud proyek', None, .8)],
 'lapis umum dan skenario: volume +10%, upah +5%, orang langsung 140, porsi peran junior 35%, DSO jam orang 60 hari, utilitas per jam alat Feb 4 rb':
  [('L1.17.SKEN_VOL', '', None, .1), ('L1.17.SKEN_UPAH', '', None, .05), ('L1.9.HC_DASAR', 'k=LANGSUNG', 1, 140), (K+'PORSI_PERAN_E8', 'r=konsultan junior', None, .35),
   ('L1.14.DSO', TM, 1, 60), (E8+'POOL_UTIL_OPS_TARIF', '', 2, 4000)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/OPS-63/paket', '/home/claude/backtest/OPS-63/masukan', 'o63x.xlsx', 'o63x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='o63u') else 1)
