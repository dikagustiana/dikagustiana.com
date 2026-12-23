"""Uji ubah asumsi workbook OPS-73 (dua engine: marketplace transaksi E12 + langganan dan iklan E10) 3 bulan. Butuh o73x.xlsx dan o73x.json
(lihat uji_ops73.sh). Kasus 1 dan 2 mengubah aliran antar-engine (komisi voucher internal dan biaya pasokan, porsi biaya bersama);
kasus 3-5 menyentuh lapis khusus (marketplace: pesanan, take rate, dana titipan; langganan: pelanggan, iklan berjenjang, prabayar,
perangkat lunak; biaya pemakaian dan kapasitas); kasus 6 engine langsung; kasus 7 lapis umum dan skenario."""
import sys, ubah_umum
K, E12, E10 = 'L3.OPS73.', 'L2.E12.', 'L2.E10.'
KT, LK, IK = 'c=komisi transaksi platform', 'c=langganan konsumen', 'c=iklan tayang'
BUL, THN, GRT = 'o=langganan konsumen bulanan', 'o=langganan konsumen tahunan prabayar', 'o=pengguna gratis dengan iklan'
HOST, KOMP = 'y=hosting dan cloud', 'w=kapasitas komputasi dan penyimpanan'
bln = lambda i, x, vs: [(i, x, m + 1, v) for m, v in enumerate(vs)]     # isian bulanan: tiap bulan diubah
KASUS = {
 'antar-engine: porsi komisi internal 6%, voucher 90.000 per bulan x komisi 2.500 (biaya pasokan tidak sama dengan penjualan internal)':
  [(E12+'PORSI_INTERNAL', KT, None, .06), *bln(E10+'VOL_DISTRIBUSI', '', (90000, 90000, 90000)), (E10+'BIAYA_PASOKAN_UNIT', '', None, 2500)],
 'antar-engine: porsi bersama marketplace 60% langganan 35% (tidak utuh, cek lapis khusus dan cek biaya bersama menyala), voucher Feb 50.000':
  [(K+'PORSI_BERSAMA_E12', '', None, .6), (K+'PORSI_BERSAMA_E10', '', None, .35), (E10+'VOL_DISTRIBUSI', '', 2, 50000)],
 'marketplace: pesanan Feb 1.000.000, nilai pesanan Mar 150 rb, take rate 5%, refund 4%, voucher pembeli Mar 2%, subsidi mitra 0,8%, dompet 25%, titip 7 hari, penampung 80%, jam layanan 0,02':
  [(K+'VOL_JUAL_E12', KT, 2, 1000000), (K+'HARGA_E12', KT, 3, 150000), (K+'TAKE_RATE_E12', KT, None, .05), (K+'REFUND_PCT_E12', KT, None, .04),
   (K+'PROMO_PCT_E12', KT, 3, .02), (K+'INSENTIF_MITRA_PCT_E12', KT, None, .008), (K+'DOMPET_PCT_E12', KT, None, .25), (K+'HARI_TITIP_E12', KT, None, 7),
   (K+'PORSI_PENAMPUNG_E12', KT, None, .8), (K+'JAM_LAYANAN_UNIT_E12', KT, None, .02)],
 'langganan: pelanggan bulanan baru Feb 30.000, churn tahunan 2%, ARPU bulanan Mar 45 rb, tayang Jan 220, tarif jenjang volume 9, hari muka tahunan 200, kapitalisasi 90%, rilis Feb 30%, umur PL 24, henti Mar 100 menit':
  [(K+'PEL_BARU_E10', BUL + '|' + LK, 2, 30000), (K+'CHURN_PCT_E10', THN, 1, .02), (K+'CHURN_PCT_E10', THN, 2, .02), (K+'CHURN_PCT_E10', THN, 3, .02),
   (K+'ARPU_E10', BUL + '|' + LK, 3, 45000), (K+'VOL_PEL_E10', GRT + '|' + IK, 1, 220), (K+'TARIF_JENJANG_E10', GRT + '|t=jenjang tayang volume', None, 9),
   (K+'HARI_MUKA_E10', THN, None, 200), (K+'PORSI_KAPITAL_E10', 'h=pengembangan', None, .9), (K+'PORSI_RILIS_E10', '', 2, .3), (K+'UMUR_MANFAAT_E10', '', None, 24),
   (K+'MENIT_HENTI_E10', BUL, 3, 100)],
 'langganan biaya: hosting 180 per GB, pemakaian gratis 3 GB, kapasitas Feb 1.000.000 (di bawah beban), normal 85%, pusat data dasar 1,1 M, jam server gratis Mar 25.000, tiket bulanan 0,05':
  [(K+'HARGA_BIAYA_E10', HOST, None, 180), (K+'PAKAI_BIAYA_E10', GRT + '|' + HOST, None, 3), (K+'KAP_JARINGAN_E10', KOMP, 2, 1000000), (K+'KAP_NORMAL_E10', '', None, .85),
   (K+'POOL_PUSAT_DATA_DASAR_E10', '', None, 1100000000), (K+'JAM_MESIN_PLAN_E10', GRT, 3, 25000), (K+'TIKET_PER_PEL_E10', BUL, None, .05)],
 'engine langsung: tarif sistem per pesanan 500, normal layanan 75%, tenaga harian 10, poin 0,4%, komisi afiliasi tahunan 40 rb, kontrak merugi Jan 50 jt, tarif pusat data 15 rb':
  [*bln(E12+'POOL_SISTEM_TARIF', '', (500, 500, 500)), (E12+'KAP_NORMAL', '', None, .75), (E12+'HC_HARIAN', '', None, 10), (E12+'POIN_PCT', KT, None, .004),
   (E10+'KOMISI_UNIT', THN + '|' + LK, None, 40000), (E10+'BEBAN_RUGI_KONTRAK', '', 1, 50000000), *bln(E10+'POOL_PUSAT_DATA_TARIF', '', (15000, 15000, 15000))],
 'lapis umum dan skenario: volume +10%, harga +5%, upah +5%, tenaga langsung Jan 220, DSO iklan 60, CKPN komisi 2%, komisi penjual iklan 5%':
  [('L1.17.SKEN_VOL', '', None, .1), ('L1.17.SKEN_HARGA', '', None, .05), ('L1.17.SKEN_UPAH', '', None, .05), ('L1.9.HC_DASAR', 'k=LANGSUNG', 1, 220),
   *bln('L1.14.DSO', IK, (60, 60, 60)), ('L1.14.CKPN_PCT', KT, None, .02), ('L1.8.KOMISI_PCT', IK, None, .05)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/OPS-73/paket', '/home/claude/backtest/OPS-73/masukan', 'o73x.xlsx', 'o73x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='o73u') else 1)
