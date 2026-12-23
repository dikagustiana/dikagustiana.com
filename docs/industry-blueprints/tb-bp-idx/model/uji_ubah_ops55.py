"""Uji ubah asumsi workbook OPS-55 3 bulan (data REKAAN, tanpa kunci). Butuh o55x.xlsx dan o55x.json (lihat uji_ops55.sh).
Sebagian besar kasus menyentuh input lapis khusus OPS-55."""
import sys, ubah_umum
K, E = 'L3.OPS55.', 'L2.E5.'
KP, SV = 't=kuota pengunjung', 't=slot venue'
LK, ON, AG = 'c=kanal loket', 'c=kanal online', 'c=kanal agen'
KASUS = {
 'kapasitas: kuota 1.000 orang per hari, 4 slot venue, tutup kuota Feb 6 hari, venue Mar 2 hari, 2 putaran venue per hari':
  [(K+'KAP_HARIAN', '', None, 1000), (K+'SLOT_HARIAN', '', None, 4), (K+'HARI_TUTUP_OPS', KP, 2, 6), (K+'HARI_TUTUP_OPS', SV, 3, 2), (K+'PUTARAN_HARI', SV, None, 2)],
 'permintaan dan harga: online Feb 15.000 orang, agen Mar 20.000 (melebihi kuota), slot agen Jan 90, tiket loket 110 rb, premi musim Feb 10%, diskon agen 15%, venue online 9 jt':
  [(K+'PENGUNJUNG_DIMINTA', ON, 2, 15000), (K+'PENGUNJUNG_DIMINTA', AG, 3, 20000), (K+'SLOT_DIMINTA', AG, 1, 90), (K+'HARGA_TIKET', LK, None, 110000),
   (K+'PREMI_MUSIM', ON, 2, .1), (K+'DISKON_PAKET', AG, None, .15), (K+'TARIF_VENUE', ON, None, 9000000)],
 'henti wahana dan tiket di muka: henti Feb 80 jam, kompensasi loket 80%, jam operasi 12, di muka online 70% masa 1 bulan, agen 4 bulan, hangus online 6%':
  [(K+'JAM_HENTI_WAHANA', '', 2, 80), (K+'KOMPENSASI_PCT', LK, None, .8), (K+'JAM_OPERASI_WAHANA', '', None, 12), (K+'PORSI_MUKA', ON, None, .7),
   (K+'MASA_TIKET_MUKA', ON, None, 1), (K+'MASA_TIKET_MUKA', AG, None, 4), (K+'NOSHOW_PCT', ON, None, .06)],
 'belanja dan bahan: 1,3 transaksi F&B, merchandise 0,2, wahana 0,6, check F&B agen 50 rb, merchandise loket 150 rb, resep F&B 0,4, harga F&B Mar 45 rb, kimia 0,03 kg @ 40 rb':
  [(K+'BELANJA_FNB', '', None, 1.3), (K+'BELANJA_MERCH', '', None, .2), (K+'BELANJA_WAHANA', '', None, .6), (K+'CHECK_FNB', AG, None, 50000),
   (K+'CHECK_MERCH', LK, None, 150000), (K+'RESEP_FNB', '', None, .4), (K+'HARGA_FNB', '', 3, 45000), (K+'KIMIA_PENGUNJUNG', '', None, .03), (K+'HARGA_KIMIA', '', None, 40000)],
 'SDM dan biaya tetap: 0,3 jam staf per pengunjung, 16 jam per slot, harian lepas Jan 40, listrik tetap 150 jt, air 60 jt, perawatan wahana 120 jt, asuransi 50 jt':
  [(K+'JAM_ORANG_PENGUNJUNG', '', None, .3), (K+'JAM_ORANG_SLOT', '', None, 16), (K+'HARIAN_LEPAS', '', 1, 40), (K+'LISTRIK_TETAP', '', None, 150000000),
   (K+'AIR_TETAP', '', None, 60000000), (K+'PERAWATAN_WAHANA', '', None, 120000000), (K+'ASURANSI_WAHANA', '', None, 50000000)],
 'kemampuan wahana: 6 siklus per jam (cek kemampuan wahana menyala), kapasitas wahana 100 orang per jam, harga merchandise 60 rb, resep merchandise 1,1':
  [(K+'SIKLUS_JAM', '', None, 6), (K+'KAP_WAHANA_JAM', '', None, 100), (K+'HARGA_MERCH', '', None, 60000), (K+'RESEP_MERCH', '', None, 1.1)],
 'engine dan skenario: pajak hiburan 12%, komisi agen 12%, tarif listrik per jam alat 25 rb, okupansi normal 80%, harga -5%, volume +10%, energi +10%':
  [(E+'PUNGUT_PCT', LK, None, .12), (E+'PUNGUT_PCT', ON, None, .12), (E+'PUNGUT_PCT', AG, None, .12), ('L1.8.KOMISI_PCT', AG, None, .12),
   (E+'POOL_LISTRIK_TARIF', '', None, 25000), (E+'OKUPANSI_NORMAL', '', None, .8), ('L1.17.SKEN_HARGA', '', None, -.05), ('L1.17.SKEN_VOL', '', None, .1),
   ('L1.17.SKEN_ENERGI', '', None, .1)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/OPS-55/paket', '/home/claude/backtest/OPS-55/masukan', 'o55x.xlsx', 'o55x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='o55u') else 1)
