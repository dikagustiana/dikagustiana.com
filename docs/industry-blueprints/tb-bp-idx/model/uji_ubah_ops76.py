"""Uji ubah asumsi workbook OPS-76 (dua engine: kapasitas grosir dan menara E5 + layanan pelanggan E10) 3 bulan. Butuh o76x.xlsx dan o76x.json
(lihat uji_ops76.sh). Kasus 1 dan 2 mengubah aliran antar-engine (penjualan backhaul internal dan biaya pasokan; porsi biaya bersama, pita,
dan situs); kasus 3-5 menyentuh lapis khusus (grosir: kapasitas, menara, konsesi, sewa; pelanggan: pelanggan, pemakaian, bundel, prabayar,
kapasitas jaringan); kasus 6-7 engine langsung dan lapis umum/skenario."""
import sys, ubah_umum
K, E5, E10 = 'L3.OPS76.', 'L2.E5.', 'L2.E10.'
JS, SM = 't=jalur sewa dan hak guna', 't=slot menara dan serat'
CPR, CPS, CFB, CGR, CMN = ('c=penjualan prabayar lewat distributor', 'c=langganan pascabayar', 'c=layanan fixed broadband', 'c=grosir dan korporasi kapasitas',
                           'c=penyewa menara dan serat')
PRA, PAS, FBB = 'o=paket seluler prabayar', 'o=paket seluler pascabayar', 'o=paket fixed broadband'
HP, MD, HF, PR = 'v=perangkat genggam bundel', 'v=modem dan router pelanggan', 'o=hak penggunaan frekuensi', 'o=pungutan regulator pendapatan grosir'
bln = lambda i, x, vs: [(i, x, m + 1, v) for m, v in enumerate(vs)]     # isian bulanan: tiap bulan diubah
KASUS = {
 'antar-engine: porsi backhaul internal 45%, jalur dipesan Feb 300 (di atas minimum), biaya pasokan 100 unit per bulan x 9,5 jt (tidak sama dengan penjualan internal)':
  [(E5+'PORSI_INTERNAL', CGR, None, .45), (K+'KAPASITAS_DIPESAN', '', 2, 300), *bln(E10+'VOL_DISTRIBUSI', '', (100, 100, 100)), (E10+'BIAYA_PASOKAN_UNIT', '', None, 9500000)],
 'antar-engine: porsi bersama grosir 50% pelanggan 45% (tidak utuh, cek lapis khusus dan cek biaya bersama menyala), situs disewa 450 dengan porsi prabayar 50% fixed 30%, pita 70':
  [(K+'PORSI_BERSAMA_E5', '', None, .5), (K+'PORSI_BERSAMA_E10', '', None, .45),
   (K+'SITUS_DISEWA', '', None, 450), (K+'PORSI_SITUS', PRA, None, .5), (K+'PORSI_SITUS', FBB, None, .3), (K+'LEBAR_PITA', '', None, 70)],
 'grosir: tarif kapasitas 10 jt, jalur dipesan Mar 450 (melebihi kapasitas), penyewa per situs Jan 2, selisih sewa 500 rb, diskon menara 6%, okupansi normal 70%, slot tutup Mar 60':
  [(K+'TARIF_KAPASITAS', '', None, 10000000), (K+'KAPASITAS_DIPESAN', '', 3, 450), (K+'PENYEWA_PER_SITUS', '', 1, 2), (K+'TARIF_SELISIH_E5', SM + '|' + CMN, None, 500000),
   (K+'DISKON_PCT_E5', SM + '|' + CMN, None, .06), (K+'OKUPANSI_NORMAL_E5', '', None, .7), (K+'UNIT_TUTUP_E5', SM, 3, 60)],
 'grosir konsesi dan sewa: sisa masa hak 60 bulan, kewajiban frekuensi Feb 3 M, pungutan grosir 2%, menara baru Jan 1 M, insentif Mar 300 jt masa 12, IRU diterima Feb 600 jt':
  [*bln(K+'SISA_MASA_HAK', '', (60, 59, 58)), (K+'KEWAJIBAN_KONSESI_E5', HF, 2, 3000000000), (K+'PCT_BAGI_E5', PR, None, .02), (K+'CAPEX_PROPERTI_E5', '', 1, 1000000000),
   (K+'INSENTIF_BAYAR_E5', CMN, 3, 300000000), (K+'MASA_INSENTIF_E5', CMN, None, 12), (K+'TERIMA_MUKA_E5', CGR, 2, 600000000)],
 'pelanggan: prabayar baru Feb 20.000, churn pascabayar 3%, ARPU fixed 350 rb, data prabayar 15 GB, modem dijual 50%, prabayar fixed 50%, ponsel 230 USD, komisi pascabayar 300 rb, kapasitas akses tetap Feb 70.000':
  [(K+'PEL_BARU_E10', PRA + '|' + CPR, 2, 20000), (K+'CHURN_PCT_E10', PAS, 1, .03), (K+'ARPU_E10', FBB + '|' + CFB, 1, 350000), (K+'VOL_PEL_E10', PRA + '|' + CPR, 1, 15),
   (K+'PORSI_DIJUAL_E10', MD, None, .5), (K+'PORSI_PRABAYAR_E10', FBB, None, .5), *bln(K+'HARGA_USD_E10', HP, (230, 230, 230)), (K+'KOMISI_UNIT_E10', PAS + '|' + CPS, None, 300000),
   (K+'KAP_JARINGAN_E10', 'w=jaringan akses tetap', 2, 70000)],
 'engine langsung: umur perangkat lunak 24 bulan, garansi pascabayar 3%, kontrak merugi Jan 50 jt, henti fixed Mar 200 menit, menit keluar prabayar 30, tarif pusat data 10 rb, tarif listrik pool grosir 80 rb':
  [(E10+'UMUR_MANFAAT', '', None, 24), (E10+'GARANSI_PCT', PAS, None, .03), (E10+'BEBAN_RUGI_KONTRAK', '', 1, 50000000), (E10+'MENIT_HENTI', FBB, 3, 200),
   (E10+'PAKAI_BIAYA', PRA + '|y=interkoneksi menit keluar', None, 30), (E10+'POOL_PUSAT_DATA_TARIF', '', 1, 10000), (E5+'POOL_LISTRIK_TARIF', '', None, 80000)],
 'lapis umum dan skenario: volume +10%, harga +5%, bahan +5%, operator langsung 200, DSO penyewa menara 60, kurs 17.000':
  [('L1.17.SKEN_VOL', '', None, .1), ('L1.17.SKEN_HARGA', '', None, .05), ('L1.17.SKEN_BAHAN', '', None, .05), ('L1.9.HC_DASAR', 'k=LANGSUNG', 1, 200),
   *bln('L1.14.DSO', CMN, (60, 60, 60)), ('L1.1.KURS', '', None, 17000)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/OPS-76/paket', '/home/claude/backtest/OPS-76/masukan', 'o76x.xlsx', 'o76x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='o76u') else 1)
