"""Uji ubah asumsi workbook OPS-70 (dua engine: E1 ritel sendiri, E12 marketplace dan iklan) 3 bulan. Butuh o70x.xlsx dan o70x.json (uji_ops70.sh).
Kasus 1 dan 2 mengubah aliran antar-engine (penjualan iklan internal yang dieliminasi, porsi biaya bersama, kanal bersama lapis umum);
kasus 3 sampai 6 menyentuh lapis khusus kedua engine; kasus 7 skenario volume dan SDM."""
import sys, ubah_umum
K, E1, E12 = 'L3.OPS70.', 'L2.E1.', 'L2.E12.'
SITUS, LIVE = 'c=penjualan langsung situs dan aplikasi', 'c=penjualan langsung siaran langsung dan homeshop'
MPK, MPE, IKL = 'c=marketplace barang konsumen', 'c=marketplace elektronik dan rumah tangga', 'c=iklan penjual'
FM, EL, FS = 'p=barang konsumen cepat laku', 'p=elektronik dan rumah tangga', 'p=fashion dan perlengkapan'
KASUS = {
 'antar-engine: iklan dibeli ritel sendiri 30%, porsi biaya bersama ritel 50% dan marketplace 50%':
  [(E12+'PORSI_INTERNAL', IKL, None, .3), (K+'PORSI_BERSAMA_E1', '', None, .5), (K+'PORSI_BERSAMA_E12', '', None, .5)],
 'antar-engine: porsi bersama tidak habis (ritel 60%, marketplace 30%), tanpa penjualan internal, kanal bersama: DSO marketplace elektronik 7, CKPN iklan 2%, komisi iklan 5%':
  [(K+'PORSI_BERSAMA_E12', '', None, .3), (E12+'PORSI_INTERNAL', IKL, None, 0), ('L1.14.DSO', MPE, 1, 7), ('L1.14.CKPN_PCT', IKL, None, .02),
   ('L1.8.KOMISI_PCT', IKL, None, .05)],
 'marketplace: take rate barang konsumen 10%, promo Feb 3%, insentif mitra elektronik 1%, porsi kredit elektronik 60%, hari titip 10, penampung elektronik 50%':
  [(K+'TAKE_RATE_E12', MPK, None, .1), (K+'PROMO_PCT_E12', MPK, 2, .03), (K+'INSENTIF_MITRA_PCT_E12', MPE, None, .01), (K+'PORSI_KREDIT_E12', MPE, None, .6),
   (K+'HARI_TITIP_E12', MPK, None, 10), (K+'PORSI_PENAMPUNG_E12', MPE, None, .5)],
 'iklan dan layanan: harga iklan Feb 30 rb, hari saldo iklan 30, refund iklan 3%, biaya server 6.000, jam layanan elektronik 0,05, tarif pusat layanan Feb 30 rb':
  [(K+'HARGA_E12', IKL, 2, 30000), (K+'HARI_MUKA_E12', IKL, None, 30), (K+'REFUND_PCT_E12', IKL, None, .03), (E12+'BIAYA_UNIT', IKL + '|m=server dan penayangan iklan', None, 6000),
   (K+'JAM_LAYANAN_UNIT_E12', MPE, None, .05), (E12+'POOL_PUSAT_LAYANAN_TARIF', '', 2, 30000)],
 'gudang ritel: kapasitas ambil dan kemas 30 per jam, henti 15%, utilisasi normal 90%, borongan terima 400, ruang 800, listrik dasar 80 jt':
  [(K+'KAP_JAM_E1', 's=ambil dan kemas', None, 30), (K+'HENTI_PCT_E1', 's=ambil dan kemas', None, .15), (K+'KAP_NORMAL_E1', '', None, .9),
   (K+'TARIF_BORONG_E1', 's=terima', None, 400), (K+'KAP_RUANG_E1', '', None, 800), (K+'POOL_LISTRIK_DASAR_E1', '', None, 80000000)],
 'pengadaan dan kirim ritel: harga USD elektronik 45, bea 10%, lead time fashion 20, rabat pemasok utama 3%, van sendiri siaran langsung 60%, ongkir situs 12 rb, harga fashion Feb 170 rb':
  [(K+'HARGA_USD_E1', EL, None, 45), (K+'BEA_PCT_E1', EL, None, .1), (K+'LEAD_TIME_E1', FS, None, 20), (K+'RABAT_BELI_PCT_E1', 'r=pemasok utama', None, .03),
   (K+'PORSI_SENDIRI_E1', LIVE, None, .6), (K+'TARIF_ANGKUT_E1', SITUS, None, 12000), (K+'HARGA_E1', FS + '|' + SITUS, 2, 170000)],
 'volume dan SDM: volume +10%, upah +5%, operator langsung 80, pesanan marketplace barang konsumen Mar 300 rb':
  [('L1.17.SKEN_VOL', '', None, .1), ('L1.17.SKEN_UPAH', '', None, .05), ('L1.9.HC_DASAR', 'k=LANGSUNG', 1, 80), (K+'VOL_JUAL_E12', MPK, 3, 300000)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/OPS-70/paket', '/home/claude/backtest/OPS-70/masukan', 'o70x.xlsx', 'o70x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='o70u') else 1)
