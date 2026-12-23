"""Uji ubah asumsi workbook OPS-58 3 bulan (data REKAAN, tanpa kunci). Butuh o58x.xlsx dan o58x.json (lihat uji_ops58.sh).
Sebagian besar kasus menyentuh input lapis khusus OPS-58."""
import sys, ubah_umum
K, E = 'L3.OPS58.', 'L2.E5.'
RD, RL = 't=rig darat', 't=rig lepas pantai'
OP, SG, PD = 'c=tarif operasi', 'c=tarif siaga', 'c=tarif pindah dan mobilisasi'
KT, SK, MB = 'q=layanan tambahan crew dan katering', 'q=sub-kontrak dan sewa alat diteruskan', 'q=mobilisasi diamortisasi'
BBM, LUM, BOR, SC, JS = 'm=BBM', 'm=lumpur dan bahan kimia pengeboran', 'm=mata bor', 'm=suku cadang dan bahan perawatan', 'm=jasa sub-kontrak dan sewa alat'
KASUS = {
 'kapasitas: rig darat 5 unit, perawatan besar rig darat Mar 2 unit, henti inspeksi lepas pantai Jan 5 hari, hari rig per hari rig darat 0,9, utilisasi normal 90%':
  [(K+'RIG_DIMILIKI', RD, None, 5), (K+'RIG_PERAWATAN_BESAR', RD, 3, 2), (K+'HARI_HENTI_INSPEKSI', RL, 1, 5), (K+'HARI_RIG_PER_HARI', RD, None, .9),
   (K+'UTIL_NORMAL', '', None, .9)],
 'permintaan dan tarif: operasi darat Feb 90 hari, siaga lepas pantai Mar 10, tarif operasi lepas pantai 350 jt, siaga darat 90 jt, NPT lepas pantai 5%, sengketa darat operasi 3%, '
 'hari kontrak tersisa Jan 20 dan 100 (cek kecukupan kontrak menyala)':
  [(K+'HARI_RIG_DIMINTA', RD + '|' + OP, 2, 90), (K+'HARI_RIG_DIMINTA', RL + '|' + SG, 3, 10), (K+'TARIF_HARIAN', RL + '|' + OP, None, 350000000),
   (K+'TARIF_HARIAN', RD + '|' + SG, None, 90000000), (K+'NPT_KONTRAKTOR', RL, 1, .05), (K+'SENGKETA_PCT', RD + '|' + OP, None, .03),
   (K+'HARI_KONTRAK_SISA', RD, 1, 20), (K+'HARI_KONTRAK_SISA', RL, 1, 100)],
 'layanan dan mobilisasi: sub-kontrak lepas pantai 1 per hari rig, katering siaga 7 jt, mobilisasi diamortisasi operasi 5 jt, ditolak sub-kontrak 10%, '
 'mobilisasi di muka 100% masa 6 bulan, hari belum bernota operasi 20':
  [(K+'LAYANAN_PER_HARI_RIG', SK + '|' + RL, None, 1), (K+'TARIF_LAYANAN_KONTRAK', KT + '|' + SG, None, 7000000), (K+'TARIF_LAYANAN_KONTRAK', MB + '|' + OP, None, 5000000),
   (K+'LAYANAN_DITOLAK_PCT', SK, None, .1), (K+'PORSI_MOBILISASI_MUKA', PD, None, 1), (K+'MASA_MOBILISASI', PD, None, 6), (K+'HARI_BELUM_BERNOTA', OP, None, 20)],
 'bahan dan valas: BBM lepas pantai 4.000 liter per hari rig, mata bor darat 0,05, harga mata bor USD 14.000, kurs Feb 16.800, BBM Mar Rp15.000, stok lumpur 40 hari, '
 'jasa per satuan layanan 0,9, suku cadang Rp5 jt':
  [(K+'PAKAI_BAHAN_HARI_RIG', RL + '|' + BBM, None, 4000), (K+'PAKAI_BAHAN_HARI_RIG', RD + '|' + BOR, None, .05), (K+'HARGA_BAHAN_USD', BOR, None, 14000),
   ('L1.1.KURS', '', 2, 16800), (K+'HARGA_BAHAN_RP', BBM, 3, 15000), (K+'HARI_STOK_BAHAN', LUM, None, 40), (K+'PAKAI_BAHAN_LAYANAN', SK + '|' + JS, None, .9),
   (K+'HARGA_BAHAN_RP', SC, 1, 5000000)],
 'crew dan overhead: jam crew rig darat 200 per hari rig, jam operasi lepas pantai 24, perawatan rutin 600 jt, mobilisasi Feb 500 jt, kamp 450 jt, inspeksi 200 jt, asuransi 300 jt':
  [(K+'JAM_ORANG_RIG', RD, None, 200), (K+'JAM_ALAT_RIG', RL, None, 24), (K+'PEML_RIG_RUTIN', '', None, 600000000), (K+'BIAYA_MOBILISASI', '', 2, 500000000),
   (K+'CAMP_KEAMANAN', '', None, 450000000), (K+'INSPEKSI_SERTIFIKASI', '', None, 200000000), (K+'ASURANSI_RIG', '', None, 300000000)],
 'engine dan skenario: perawatan per jam rig 200 rb, air per hari rig 500 rb, listrik dasar 120 jt, harga +5%, bahan +10%, volume -10%':
  [(E+'POOL_PEML_ALAT_TARIF', '', None, 200000), (E+'POOL_AIR_TARIF', '', None, 500000), (E+'POOL_LISTRIK_DASAR', '', None, 120000000), ('L1.17.SKEN_HARGA', '', None, .05),
   ('L1.17.SKEN_BAHAN', '', None, .1), ('L1.17.SKEN_VOL', '', None, -.1)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/OPS-58/paket', '/home/claude/backtest/OPS-58/masukan', 'o58x.xlsx', 'o58x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='o58u') else 1)
