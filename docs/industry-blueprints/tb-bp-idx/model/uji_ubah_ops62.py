"""Uji ubah asumsi workbook OPS-62 (dua engine: fasilitas olah E5 + armada angkut E6) 3 bulan. Butuh o62x.xlsx dan o62x.json (lihat uji_ops62.sh).
Kasus 1 dan 2 mengubah aliran antar-engine (ton ditagih fasilitas -> trip armada, porsi biaya bersama); kasus 3-5 menyentuh lapis khusus
(lahan urug dan provisi penutupan, tarif dan kapasitas fasilitas, armada); kasus 6 lapis umum dan skenario."""
import sys, ubah_umum
K, E5, E6 = 'L3.OPS62.', 'L2.E5.', 'L2.E6.'
TB, SR = 't=jalur penimbunan dan insinerasi', 't=jalur sortir dan daur ulang'
UM, BH, MP = 'c=jasa limbah umum', 'c=jasa limbah industri berbahaya', 'c=material pulihan dan energi'
TU, TK = 'v=truk angkut limbah umum', 'v=truk khusus limbah berbahaya'
KASUS = {
 'antar-engine: porsi angkut truk umum kanal umum 80%, muatan 7 ton per trip, ton diterima penimbunan kanal umum Feb 7.500 (di atas minimum tagih), porsi bersama fasilitas 60% armada 40%':
  [(K+'PORSI_ANGKUT', TU + '|' + UM, None, .8), (K+'MUATAN_TON_TRIP', TU + '|' + UM, None, 7), (K+'TON_DITERIMA', TB + '|' + UM, 2, 7500),
   (K+'PORSI_BERSAMA_E5', '', 1, .6), (K+'PORSI_BERSAMA_E6', '', 1, .4)],
 'antar-engine: porsi bersama tidak utuh di Maret (fasilitas 55%, armada 35%), truk umum mengangkut 80% material pulihan dengan muatan 12 ton, subkon angkut umum 30%':
  [(K+'PORSI_BERSAMA_E6', '', 3, .35), (K+'PORSI_ANGKUT', TU + '|' + MP, None, .8), (K+'MUATAN_TON_TRIP', TU + '|' + MP, None, 12),
   (K+'PORSI_SUBKON_ANGKUT', TU + '|' + UM, None, .3)],
 'lahan urug: kepadatan 0,8, porsi timbun 70%, residu sortir 40%, estimasi penutupan 50 M, diskonto 10%, pekerjaan penutupan Feb 200 jt, sanksi Mar 1 kejadian 90 jt':
  [(K+'KEPADATAN_URUG', '', None, .8), (K+'PORSI_TIMBUN', '', None, .7), (K+'RESIDU_SORTIR_PCT', '', None, .4), (K+'ESTIMASI_PENUTUPAN', '', None, 50000000000),
   (K+'DISKONTO_PENUTUPAN', '', None, .1), (K+'PEKERJAAN_PENUTUPAN', '', 2, 200000000), (K+'HARI_SANKSI', '', 3, 1), (K+'NILAI_SANKSI', '', None, 90000000)],
 'fasilitas: permintaan penimbunan kanal umum Mar 12.000 ton (melebihi kapasitas), hari henti sortir 5, tarif berbahaya 2,4 jt, utilisasi normal 80%, uang muka 30%, solar Feb 15 rb':
  [(K+'TON_DITERIMA', TB + '|' + UM, 3, 12000), (K+'HARI_JALUR_HENTI', SR, 1, 5), (K+'TARIF_TON', TB + '|' + BH, None, 2400000), (K+'UTIL_NORMAL', '', None, .8),
   (K+'PORSI_UANG_MUKA', BH, None, .3), (K+'HARGA_BAHAN_OLAH', 'm=solar alat berat', 2, 15000), (K+'PAKAI_BAHAN_TON', TB + '|m=bahan kimia pengolahan', None, 1.5)],
 'armada: BBM Feb 13,5 rb, liter per km truk khusus 0,45, satu truk khusus baru di Jan, km per trip umum 50, trip per unit-hari truk umum 1,8, utilisasi normal 85%, awak truk umum 3':
  [(K+'HARGA_BBM', '', 2, 13500), (K+'LITER_PER_KM', TK, None, .45), (K+'UNIT_BARU', TK, 1, 1), (K+'KM_PER_TRIP', TU + '|' + UM, None, 50),
   (K+'TRIP_PER_UNIT_HARI', TU, None, 1.8), (K+'KAP_NORMAL_ARMADA', '', None, .85), (K+'AWAK_PER_UNIT', TU, None, 3)],
 'lapis umum dan skenario: volume +10%, upah +5%, operator dan awak langsung 80, dana jaminan reklamasi Feb 2,5 M, DSO kanal umum 60':
  [('L1.17.SKEN_VOL', '', None, .1), ('L1.17.SKEN_UPAH', '', None, .05), ('L1.9.HC_DASAR', 'k=LANGSUNG', 1, 80),
   ('L1.12.KAS_DIBATASI_LAIN', '', 2, 2500000000), ('L1.14.DSO', UM, 1, 60)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/OPS-62/paket', '/home/claude/backtest/OPS-62/masukan', 'o62x.xlsx', 'o62x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='o62u') else 1)
