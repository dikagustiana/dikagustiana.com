"""Uji ubah asumsi workbook OPS-31 3 bulan. Butuh o31x.xlsx dan o31x.json (lihat uji_ops31.sh)."""
import sys, ubah_umum
K, E = 'L3.OPS31.', 'L2.E1.'
KASUS = {
 'permintaan online atasan Feb 2500, harga daftar toko bawahan 260 rb, alokasi tepat toko atasan 80%':
  [(K+'PERMINTAAN_PCS', 'p=atasan|c=online', 2, 2500), (K+'HARGA_DAFTAR', 'p=bawahan|c=toko', 1, 260000), (K+'ALOKASI_TEPAT_PCT', 'p=atasan|c=toko', None, .8)],
 'retur online atasan 15%, retur toko atasan nol, layak jual kembali bawahan 30%, klaim rusak atasan nol':
  [(K+'RETUR_ONLINE_PCT', 'p=atasan|c=online', None, .15), (K+'RETUR_ONLINE_PCT', 'p=atasan|c=toko', None, 0), (K+'LAYAK_RETUR_ONLINE', 'p=bawahan', None, .3), (E+'KLAIM_RUSAK_PCT', 'p=atasan', None, 0)],
 'rabat vendor utama 6%, klaim ditolak maklon 25%, kompensasi harga atasan Mar 2000, insentif bawahan nol, hari tagih klaim maklon 10':
  [(E+'RABAT_BELI_PCT', 'r=vendor utama', None, .06), (E+'TOLAK_PCT', 'r=maklon', None, .25), (E+'PP_UNIT', 'p=atasan', 3, 2000), (E+'INSENTIF_UNIT', 'p=bawahan', None, 0), (E+'HARI_TAGIH_KLAIM', 'r=maklon', None, 10)],
 'tarif air 4 rb per jam alat, tarif listrik nol, dasar listrik 20 jt, porsi variabel listrik 30%':
  [(E+'POOL_AIR_TARIF', '', None, 4000), (E+'POOL_LISTRIK_TARIF', '', None, 0), (E+'POOL_LISTRIK_DASAR', '', None, 20e6), (E+'POOL_VAR_PCT', 'g=listrik', None, .3)],
 'hari stok tambahan atasan Feb 12 dan bawahan 6, waktu tunggu atasan 15, pengaman dasar bawahan 1, kurang terima atasan 3%':
  [(K+'HARI_STOK_TAMBAH', 'p=atasan', 2, 12), (K+'HARI_STOK_TAMBAH', 'p=bawahan', 1, 6), (K+'LEAD_TIME_PRINSIPAL', 'p=atasan', None, 15), (K+'HARI_PENGAMAN_DASAR', 'p=bawahan', None, 1),
   (K+'KURANG_TERIMA_PCT', 'p=atasan', None, .03)],
 'gaji pokok operator 4,6 jt, tarif jam harian 21 rb, tarif borong terima 450, SPG per counter 2, upah +4%':
  [('L1.9.GAJI_POKOK', 'k=LANGSUNG', None, 4.6e6), ('L1.9.TARIF_JAM_HARIAN', '', None, 21000), (E+'TARIF_BORONG', 's=terima', None, 450), (K+'SPG_PER_COUNTER', 'c=konsinyasi', None, 2), ('L1.17.SKEN_UPAH', '', None, .04)],
 'volume +20%, harga -8%, harga beli +6%, energi +15%':
  [('L1.17.SKEN_VOL', '', None, .2), ('L1.17.SKEN_HARGA', '', None, -.08), ('L1.17.SKEN_BAHAN', '', None, .06), ('L1.17.SKEN_ENERGI', '', None, .15)],
 'margin department store 32%, komisi marketplace 11%, subsidi ongkir 7 rb, armada sendiri konsinyasi 20%, markdown online bawahan 20%':
  [(K+'MARGIN_DS_PCT', 'c=konsinyasi', None, .32), (K+'KOMISI_MARKETPLACE', 'c=online', None, .11), (K+'ONGKIR_SUBSIDI_UNIT', 'c=online', None, 7000), (E+'PORSI_SENDIRI', 'c=konsinyasi', None, .2),
   (K+'MARKDOWN_RATE', 'p=bawahan|c=online', None, .2)],
 'saldo akhir bulan: uang muka vendor utama Jan 110 jt, uang muka pelanggan toko Feb 15 jt, pajak tangguhan Jan 4 jt, stok dibiayai atasan 20%, bunga stok 15%':
  [(K+'UANG_MUKA_VENDOR', 'r=vendor utama', 1, 110e6), ('L1.14.UM_PELANGGAN', 'c=toko', 2, 15e6), ('L1.13.PAJAK_TANGGUHAN_SALDO', '', 1, 4e6), (E+'PORSI_DIBIAYAI', 'p=atasan', None, .2), (E+'BUNGA_STOK_PCT', '', None, .15)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/OPS-31/paket', '/home/claude/backtest/OPS-31/masukan', 'o31x.xlsx', 'o31x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='o31u') else 1)
