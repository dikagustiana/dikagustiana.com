"""Uji ubah asumsi workbook OPS-53 3 bulan. Butuh o53x.xlsx dan o53x.json (lihat uji_ops53.sh)."""
import sys, ubah_umum
K, E = 'L3.OPS53.', 'L2.E8.'
KB, KM, ME, TM, PC, TB = 'p=kebersihan', 'p=keamanan', 'p=mekanikal elektrikal', 'p=taman', 'p=pest control', 'p=pekerjaan tambahan'
GK, PB, KK = 'c=lokasi gedung perkantoran', 'c=lokasi pabrik', 'c=lokasi kawasan komersial'
RB, RK, RT, RP = 'r=petugas kebersihan', 'r=petugas keamanan', 'r=teknisi mekanikal elektrikal', 'r=petugas taman dan pest control'
MP, GS, KD = 's=mesin poles dan peralatan kebersihan', 's=genset portabel dan peralatan teknik', 's=kendaraan operasional lokasi'
BK, MS = 'm=bahan kimia kebersihan', 'm=material dan suku cadang'
KASUS = {
 'volume: luas kebersihan perkantoran Feb 45.000, keamanan pabrik 70.000, taman komersial Mar 6.000, order tambahan komersial Mar 40, order tanpa tagihan perkantoran Feb 4':
  [(K+'LUAS_DILAYANI', KB + '|' + GK, 2, 45000), (K+'LUAS_DILAYANI', KM + '|' + PB, 1, 70000), (K+'LUAS_DILAYANI', TM + '|' + KK, 3, 6000),
   (K+'ORDER_TAMBAHAN', TB + '|' + KK, 3, 40), (K+'ORDER_TAK_TAGIH', TB + '|' + GK, 2, 4)],
 'tarif: biaya dasar kebersihan pabrik 9.000, pest control komersial 1.000, markup mekanikal komersial 40%, markup tambahan perkantoran 50%, skenario harga +3%':
  [(K+'BIAYA_DASAR_UNIT', KB + '|' + PB, None, 9000), (K+'BIAYA_DASAR_UNIT', PC + '|' + KK, None, 1000), (K+'MARKUP_KONTRAK', ME + '|' + KK, None, .4),
   (K+'MARKUP_KONTRAK', TB + '|' + GK, None, .5), ('L1.17.SKEN_HARGA', '', None, .03)],
 'jam: produktivitas kebersihan 1.100 m2, taman 1.800 m2, jam operasi keamanan 20, jam teknisi per order 8, lembur teknisi Mar 400 jam':
  [(K+'PRODUKTIVITAS_M2', KB + '|' + RB, None, 1100), (K+'PRODUKTIVITAS_M2', TM + '|' + RP, None, 1800), (K+'JAM_OPERASI_LOKASI', KM, None, 20),
   (K+'JAM_TEKNISI_ORDER', TB + '|' + RT, None, 8), (K+'JAM_LEMBUR_LOKASI', RT, 3, 400)],
 'potongan KPI: pos kosong keamanan pabrik Jan 48 jam, kebersihan komersial Feb 10 jam, potongan per jam kebersihan komersial 150 rb, keamanan perkantoran 250 rb':
  [(K+'JAM_POS_KOSONG', KM + '|' + PB, 1, 48), (K+'JAM_POS_KOSONG', KB + '|' + KK, 2, 10), (K+'POTONGAN_PER_JAM', KB + '|' + KK, None, 150000),
   (K+'POTONGAN_PER_JAM', KM + '|' + GK, None, 250000)],
 'material, alat, subkon: bahan kimia kebersihan 0,015/m2, suku cadang tambahan 2/order, subkon pest control 500/m2, mesin poles 0,006 jam/m2, genset tambahan 4 jam/order, harga suku cadang Feb 160 rb':
  [(K+'MATERIAL_UNIT', KB + '|' + BK, None, .015), (K+'MATERIAL_UNIT', TB + '|' + MS, None, 2), (K+'BIAYA_SUBKON_UNIT', PC, None, 500),
   (K+'JAM_ALAT_LINGKUP', KB + '|' + MP, None, .006), (K+'JAM_ALAT_LINGKUP', TB + '|' + GS, None, 4), (E+'HARGA_LOKAL', MS, 2, 160000)],
 'pemeliharaan terencana dan umum: aset mekanikal pabrik 250, tugas per aset 2, orang langsung 155, kapasitas normal 85%, uang muka komersial Feb 200 jt, upah +5%':
  [(K+'ASET_DILAYANI', ME + '|' + PB, None, 250), (K+'TUGAS_PER_ASET', ME, None, 2), ('L1.9.HC_DASAR', 'k=LANGSUNG', 1, 155), (E+'KAP_NORMAL', '', None, .85),
   (E+'UM_KONTRAK_TERIMA', KK, 2, 2e8), ('L1.17.SKEN_UPAH', '', None, .05)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/OPS-53/paket', '/home/claude/backtest/OPS-53/masukan', 'o53x.xlsx', 'o53x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='o53u') else 1)
