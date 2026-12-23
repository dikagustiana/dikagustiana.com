"""Uji ubah asumsi workbook OPS-44 (dua engine: kontrak E7 dan armada E6) 3 bulan. Butuh o44x.xlsx dan o44x.json (lihat uji_ops44.sh).
Kasus 1 dan 2 mengubah aliran antar-engine (biaya armada yang masuk biaya kumulatif dan EAC kontrak, volume kerja armada dari kurva kontrak,
porsi biaya bersama termasuk yang tidak habis); kasus 3 sampai 5 menyentuh lapis khusus kontrak dan armada; kasus 6 skenario dan SDM."""
import sys, ubah_umum
K, E6, E7 = 'L3.OPS44.', 'L2.E6.', 'L2.E7.'
R1, R2, R3 = 'r=kontrak pengupasan dan penambangan', 'r=kontrak hauling', 'r=kontrak sewa alat'
OB, CG, HL = 'i=pengupasan overburden', 'i=coal getting', 'i=hauling batubara'
EX, DT, AB = 'v=excavator', 'v=dump truck', 'v=alat bantu'
KUP, KHL = 'c=pengupasan', 'c=hauling'
KASUS = {
 'antar-engine: harga solar Feb 15.500 (biaya armada naik, biaya kumulatif dan EAC kontrak ikut), dump truck rusak Feb 5 hari, porsi bersama armada 80% dan kontrak 20%':
  [(K+'HARGA_SOLAR', '', 2, 15500), (K+'HARI_BREAKDOWN', DT, 2, 5), (K+'PORSI_BERSAMA_E6', '', None, .8), (K+'PORSI_BERSAMA_E7', '', None, .2)],
 'antar-engine: hauling Mar 6% dan volume kerja dump truck hauling Mar 90.000, pengupasan kontrak utama Feb 4%, porsi bersama tidak habis (armada 80%, kontrak 10%)':
  [(K+'PORSI_VOL_BULAN', R2 + '|' + HL, 3, .06), (K+'VOL_BCM', DT + '|' + KHL, 3, 90000), (K+'PORSI_VOL_BULAN', R1 + '|' + OB, 2, .04),
   (K+'PORSI_BERSAMA_E6', '', None, .8), (K+'PORSI_BERSAMA_E7', '', None, .1)],
 'kontrak: tarif pengupasan 29.000, indeks solar Mar 1,12, porsi BBM hauling 40%, pekerjaan tambah Feb 60.000, sah 50%, retensi hauling 10%, termin utama Feb 5%':
  [(K+'TARIF_DASAR', R1 + '|' + OB, None, 29000), (K+'INDEKS_SOLAR', '', 3, 1.12), (K+'PORSI_BBM_TARIF', HL, None, .4), (K+'VOL_KLAIM', R1 + '|' + OB, 2, 60000),
   (K+'VO_SAH', R1, None, .5), (K+'PORSI_RETENSI', R2, None, .1), (K+'PORSI_TERMIN', R1, 2, .05)],
 'kontrak: mobilisasi hauling 2,4 M, demobilisasi sewa alat 500 jt, serah akhir sewa alat Feb, alat sewa 70% dengan tarif 26.000, overhead utama 9 M, RAP pengupasan 23.000':
  [(K+'BIAYA_MOBILISASI', R2, None, 2400000000), (K+'BIAYA_DEMOB', R3, 2, 500000000), (K+'BULAN_SERAH_AKHIR', R3, None, '2027-02'),
   (K+'PORSI_SUBKON_ALAT', R3 + '|' + OB, None, .7), (K+'TARIF_SEWA_PER_SATUAN', R3 + '|' + OB, None, 26000), (K+'RAP_OVH_LAP', R1, None, 9000000000),
   (K+'RAP_BIAYA_E7', R1 + '|' + OB, None, 23000)],
 'armada: dump truck masuk Jan, utilisasi dump truck 65%, operator excavator 3, solar dump truck 33 l/jam, ban 20 jt, WO excavator 50 jt, kerusakan excavator Mar 400 jt, klaim 80%, kapasitas normal 85%':
  [(K+'UNIT_MASUK', DT, 1, 4), (K+'UNIT_MASUK', DT, 2, 0), (K+'UT_FLEET', DT, None, .65), (K+'OPERATOR_UNIT', EX, None, 3), (K+'LITER_JAM', DT, None, 33),
   (K+'HARGA_BAN', '', None, 20000000), (K+'BIAYA_WO', EX, None, 50000000), (K+'BIAYA_BREAKDOWN', EX, 3, 400000000), (K+'PORSI_KLAIM_RUSAK', EX, None, .8),
   (E6+'KAP_NORMAL', '', None, .85)],
 'skenario dan SDM: volume +10%, upah +5%, operator langsung Jan 130, produktivitas excavator pengupasan 250, jam kalender alat bantu 18, hari libur bekerja dump truck 2':
  [('L1.17.SKEN_VOL', '', None, .1), ('L1.17.SKEN_UPAH', '', None, .05), ('L1.9.HC_DASAR', 'k=LANGSUNG', 1, 130), (K+'PRODUKTIVITAS', EX + '|' + KUP, None, 250),
   (K+'JAM_HARI', AB, None, 18), (K+'HARI_LIBUR_KERJA', DT, None, 2)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/OPS-44/paket', '/home/claude/backtest/OPS-44/masukan', 'o44x.xlsx', 'o44x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='o44u') else 1)
