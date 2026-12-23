"""Uji ubah asumsi workbook OPS-38 3 bulan (data REKAAN, tanpa kunci hitung tangan). Butuh o38x.xlsx dan o38x.json (lihat uji_ops38.sh)."""
import sys, ubah_umum
K, E = 'L3.OPS38.', 'L2.E6.'
TT, KK, KU = 'v=tug dan tongkang', 'v=kapal kontainer', 'v=kapal kargo umum'
KA, SB, VS = 'c=kontrak angkut per ton', 'c=sewa berjangka per hari', 'c=voyage spot'
KASUS = {
 'armada dan hari siap: beli tug dan tongkang Feb 2, off-hire kontainer 36 jam, docking kargo umum Mar 7 hari, awak kargo umum 20, kapasitas tongkang 7.600 t':
  [(K+'PEMBELIAN_KAPAL', TT, 2, 2), (K+'JAM_OFF_HIRE', KK, None, 36), (K+'HARI_DOCKING', KU, 3, 7), (K+'AWAK_PER_KAPAL', KU, None, 20), (K+'KAP_TON', TT, None, 7600)],
 'tarif, demurrage, dan susut: tarif ton tongkang kontrak 100 rb, sewa kontainer Feb 280 jt per hari, laytime kargo spot 120 jam, demurrage tongkang 80 jt, susut 1%, rasio klaim 1, harga +5%':
  [(K+'TARIF_TON', TT+'|'+KA, None, 100000), (K+'TARIF_SEWA_HARI', KK+'|'+SB, 2, 280e6), (K+'JAM_IZIN', KU+'|'+VS, None, 120), (K+'TARIF_DEM_HARI', TT+'|'+KA, None, 80e6),
   (K+'SUSUT_PCT', TT+'|'+KA, None, .01), (K+'PORSI_TANGGUNG', KU+'|'+VS, None, 1), ('L1.17.SKEN_HARGA', '', None, .05)],
 'waktu voyage: mil kontainer kontrak 1.500, kecepatan tongkang 120 mil per hari, ballast kargo umum 40%, jam muat tongkang 40, jam tunggu kargo kontrak 36, jam tunda tongkang spot 12, voyage kargo kontrak Jan 4':
  [(K+'MIL_VOYAGE', KK+'|'+KA, None, 1500), (K+'MIL_PER_HARI', TT, None, 120), (K+'BALLAST_PCT', KU, None, .4), (K+'JAM_MUAT', TT+'|'+KA, None, 40),
   (K+'JAM_TUNGGU', KU+'|'+KA, None, 36), (K+'JAM_TUNDA', TT+'|'+VS, None, 12), (K+'VOL_VOYAGE', KU+'|'+KA, 1, 4)],
 'bunker dan input: harga bunker Feb 14 jt per ton, bunker kontainer 16 t per hari, ROB bunker 15 hari dan pelumas 30 hari, selisih pakai bunker 5%, energi +10%':
  [(K+'HARGA_BUNKER', '', 2, 14e6), (K+'BBM_PER_HARI', KK, None, 16), (K+'HARI_ROB', 'm=bunker', None, 15), (K+'HARI_ROB', 'm=pelumas', None, 30),
   (E+'SELISIH_PAKAI', 'm=bunker', None, .05), ('L1.17.SKEN_ENERGI', '', None, .1)],
 'docking dan perawatan: docking tongkang Feb 6 M, interval kargo umum 24 bulan, perawatan kontainer 400 jt, premi tongkang 600 jt, pelabuhan kontainer kontrak 220 jt, sisa umur docking kontainer 15':
  [(K+'ANGGARAN_DOCKING', TT, 2, 6e9), (K+'INTERVAL_DOCK', KU, None, 24), (K+'SERVIS_BULAN_KAPAL', KK, None, 400e6), (K+'PREMI_KAPAL', TT, None, 600e6),
   (K+'PELABUHAN_VOYAGE', KK+'|'+KA, None, 220e6), (E+'DOCKING_SISA_UMUR', KK, None, 15)],
 'kapasitas menganggur dan pool: voyage tongkang kontrak Feb 12, kapasitas normal 85%, bengkel Jan 180 rb per unit-hari siap, porsi variabel pemeliharaan 50%, upah +5%':
  [(K+'VOL_VOYAGE', TT+'|'+KA, 2, 12), (E+'KAP_NORMAL', '', None, .85), (E+'POOL_BENGKEL_TARIF', '', 1, 180000), (E+'POOL_VAR_PCT', 'g=pemeliharaan pool', None, .5),
   ('L1.17.SKEN_UPAH', '', None, .05)],
 'unit kelolaan: harga beli tongkang 36 M, umur 200 bulan, sisa umur kelolaan 90, hasil lepas 26 M':
  [(E+'HARGA_UNIT', TT, None, 36e9), (E+'UMUR_UNIT', TT, None, 200), (E+'UNIT_SISA_UMUR', TT, None, 90), (E+'HASIL_LEPAS_UNIT', TT, None, 26e9)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/OPS-38/paket', '/home/claude/backtest/OPS-38/masukan', 'o38x.xlsx', 'o38x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='o38u') else 1)
