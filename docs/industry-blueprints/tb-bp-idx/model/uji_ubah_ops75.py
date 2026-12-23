"""Uji ubah asumsi workbook OPS-75 3 bulan (data REKAAN, tanpa kunci). Butuh o75x.xlsx dan o75x.json (lihat uji_ops75.sh).
Sebagian besar kasus menyentuh input lapis khusus OPS-75, termasuk blok konsesi engine yang pertama kali disusun untuk paket ini."""
import sys, ubah_umum
K, E = 'L3.OPS75.', 'L2.E5.'
LJ, TM, RK = 't=kapasitas lajur jalan atau rel', 't=kapasitas terminal dan landasan', 't=ruang komersial'
TN, UE, MK, PS = 'c=pengguna tunai', 'c=pengguna uang elektronik', 'c=maskapai dan operator kereta', 'c=penyewa komersial'
TOL, REL, BDR = 'o=konsesi jalan tol', 'o=konsesi jalur rel', 'o=konsesi bandara'
MT, EN = 'm=material pemeliharaan jalan dan rel', 'j=listrik dan bahan bakar operasi'
KASUS = {
 'kapasitas dan permintaan: 140 lajur-km (Jan sebagian ditolak), 700 penumpang per unit terminal, e-money Feb 1,6 jt, penumpang Mar 300 rb (melebihi kapasitas), minimum sewa Jan 320 rb, utilisasi normal 85%':
  [(K+'LAJUR_KM', '', None, 140), (K+'PUTARAN_HARI', TM, None, 700), (K+'LALIN_DIMINTA', LJ+'|'+UE, 2, 1600000), (K+'LALIN_DIMINTA', TM+'|'+MK, 3, 300000),
   (K+'MIN_TAGIH_KONTRAK', RK+'|'+PS, 1, 320000), (K+'UTIL_NORMAL', '', None, .85)],
 'tarif: tarif lama tunai 13.000, usulan e-money Mar 13.500, usulan tunai sudah berlaku Feb 12.800, diskon maskapai 5%, kebocoran e-money 1%, omzet 35 rb per m2-hari, bagi hasil omzet 8%':
  [(K+'TARIF_LAMA', LJ+'|'+TN, None, 13000), (K+'TARIF_USUL', LJ+'|'+UE, 3, 13500), (K+'TARIF_USUL', LJ+'|'+TN, 2, 12800), (K+'DISKON_LANGGANAN', TM+'|'+MK, None, .05),
   (K+'KEBOCORAN_PCT', LJ+'|'+UE, None, .01), (K+'OMZET_PER_RUANG', '', None, 35000), (K+'PERSEN_OMZET', '', None, .08)],
 'konstruksi dan aset keuangan: sertifikat rel Feb 12 M, bandara Jan 20 M, margin bandara 6%, porsi dijamin bandara 60%, kapitalisasi 11%, utang kontraktor 60 hari, suku efektif rel 10%, ketersediaan Mar 8 M':
  [(K+'BIAYA_SERTIFIKAT', REL, 2, 12e9), (K+'BIAYA_SERTIFIKAT', BDR, 1, 20e9), (K+'MARGIN_KONSTR', BDR, None, .06), (K+'PORSI_JAMINAN', BDR, None, .6),
   (K+'TARIF_BUNGA_KAPITAL', BDR, None, .11), (K+'HARI_UTANG_KONTRAKTOR', '', None, 60), (K+'SUKU_EFEKTIF', REL, None, .1), (K+'PEMBAYARAN_KETERSEDIAAN', REL, 3, 8e9)],
 'amortisasi, bagi hasil, liabilitas: sisa lalu lintas tol Feb 900 jt, porsi lalu lintas tol 70% dan bandara 25%, bagi hasil bandara 7%, kewajiban tetap Feb 15 M, akresi 10%, bayar tetap Mar 5 M':
  [(K+'SISA_LALIN_PROYEKSI', TOL, 2, 900000000), (K+'PORSI_LALIN_KONSESI', TOL, None, .7), (K+'PORSI_LALIN_KONSESI', BDR, None, .25), (K+'PERSEN_BAGI_HASIL', BDR, None, .07),
   (K+'KEWAJIBAN_TETAP', BDR, 2, 15e9), (K+'TARIF_AKRESI', BDR, None, .1), (K+'BAYAR_TETAP', BDR, 3, 5e9)],
 'provisi, kompensasi, denda: estimasi tol 75 M mulai Jan, siklus 48 bulan, diskonto bandara 10%, pekerjaan besar Feb 9 M, klaim rel Feb 2,5 M, kompensasi diterima Mar 6 M, 5 hari langgar Feb, denda 40 jt, biaya penerbit 1,5%':
  [(K+'ESTIMASI_BESAR', TOL, 1, 75e9), (K+'SIKLUS_PEML', TOL, None, 48), (K+'DISKONTO_PEML', BDR, None, .1), (K+'PEKERJAAN_BESAR', TOL, 2, 9e9), (K+'KLAIM_KOMP', REL, 2, 2.5e9),
   (K+'TERIMA_KOMP', REL, 3, 6e9), (K+'HARI_LANGGAR', TOL, 2, 5), (K+'DENDA_PER_HARI', TOL, None, 40000000), (K+'PERSEN_BIAYA_PENERBIT', UE, None, .015)],
 'operasi dan komersial: 0,005 jam orang per transaksi, 0,003 jam alat per penumpang, material 0,015 per transaksi, harga material Feb 16 rb, energi terminal 2, harga energi 1.700, pemeliharaan jalan 1,1 M, asuransi 500 jt, sewa di muka Jan 3 M masa 4, jaminan kembali Feb 300 jt, 15 hari belum bernota':
  [(K+'JAM_ORANG_UNIT', LJ, None, .005), (K+'JAM_ALAT_UNIT', TM, None, .003), (K+'PAKAI_MATERIAL', LJ+'|'+MT, None, .015), (K+'HARGA_MATERIAL', MT, 2, 16000),
   (K+'ENERGI_PER_UNIT', TM+'|'+EN, None, 2), (K+'HARGA_ENERGI_OPS', EN, None, 1700), (K+'PEML_JALAN_REL', '', None, 1.1e9), (K+'ASURANSI_ASET', '', None, 5e8),
   (K+'TERIMA_MUKA_KANAL', PS, 1, 3e9), (K+'MASA_MUKA_KANAL', PS, None, 4), (K+'JAMINAN_KEMBALI', PS, 2, 3e8), (K+'HARI_TAGIH_KOMERSIAL', MK, None, 15)],
 'engine dan skenario: tarif listrik per jam alat 150 rb, 20 lajur-km tutup Feb, komisi e-money 0,3%, volume -10%, harga +5%':
  [(E+'POOL_LISTRIK_TARIF', '', None, 150000), (E+'UNIT_TUTUP', LJ, 2, 20), ('L1.8.KOMISI_PCT', UE, None, .003), ('L1.17.SKEN_VOL', '', None, -.1), ('L1.17.SKEN_HARGA', '', None, .05)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/OPS-75/paket', '/home/claude/backtest/OPS-75/masukan', 'o75x.xlsx', 'o75x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='o75u') else 1)
