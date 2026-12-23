"""Uji ubah asumsi workbook OPS-46 3 bulan. Butuh o46x.xlsx dan o46x.json (lihat uji_ops46.sh)."""
import sys, ubah_umum
K, E = 'L3.OPS46.', 'L2.E7.'
G, S, M, D = 'r=gedung dan perumahan', 'r=sipil jalan dan jembatan', 'r=MEP dan interior', 'r=design and build'
KASUS = {
 'progres dan pendapatan: kurva S pondasi gedung Feb 12%, arsitektur design and build Mar 20%, kenaikan biaya sisa gedung 10% dan MEP 30%, anggaran overhead MEP 900 jt, skenario volume +5%':
  [(K+'KURVA_S_RENCANA', G + '|i=pondasi dan struktur', 2, .12), (K+'KURVA_S_RENCANA', D + '|i=arsitektur dan finishing', 3, .2), (K+'OVERRUN_SISA_L3', G, None, .1),
   (K+'OVERRUN_SISA_L3', M, None, .3), (K+'RAP_OVH_L3', M, None, 900e6), ('L1.17.SKEN_VOL', '', None, .05)],
 'nilai kontrak dan VO: markup gedung 15%, potongan MEP 5%, kontrak langsung design and build 23 M, VO arsitektur gedung Mar 100, harga VO MEP 180 rb, VO sah gedung Feb 80%, skenario harga +3%':
  [(K+'MARKUP_PENAWARAN', G, None, .15), (K+'POTONGAN_NEGOSIASI', M, None, .05), (E+'NILAI_KONTRAK_LANGSUNG', D, None, 23e9), (K+'VOL_VO_L3', G + '|i=arsitektur dan finishing', 3, 100),
   (K+'HARGA_VO_BARU', M + '|i=mekanikal dan elektrikal', None, 180000), (K+'VO_SAH_PCT_L3', G, 2, .8), ('L1.17.SKEN_HARGA', '', None, .03)],
 'biaya proyek: harga baja Feb 15,5 rb, waste semen 5%, hari stok baja 10, subkon arsitektur gedung 60%, opname subkon pondasi sipil 900 rb, sewa alat angkat 70%, tunda gedung Mar 3 minggu, mobilisasi design and build Mar 120 jt, bahan +5%':
  [(K+'HARGA_BELI_MATERIAL', 'm=baja tulangan', 2, 15500), (K+'WASTE_PCT', 'm=semen dan beton siap pakai', None, .05), (K+'HARI_STOK_LAPANGAN', 'm=baja tulangan', None, 10),
   (K+'PORSI_SUBKON_L3', G + '|i=arsitektur dan finishing', None, .6), (K+'HARGA_OPNAME_SUBKON', S + '|i=pondasi dan struktur', None, 900000), (K+'PORSI_ALAT_SEWA', 's=alat angkat', None, .7),
   (K+'MINGGU_TUNDA', G, 3, 3), (E+'MOBIL_DEMOB', D, 3, 120e6), ('L1.17.SKEN_BAHAN', '', None, .05)],
 'tagihan dan retensi: termin gedung Mar 10%, termin MEP Feb 15%, retensi sipil 10%, serah terima akhir sipil Feb 2027, pemeliharaan MEP 2%, cacat sipil Mar 5, biaya per cacat 3 jt':
  [(K+'SKEMA_TERMIN', G, 3, .1), (K+'SKEMA_TERMIN', M, 2, .15), (K+'RETENSI_PCT_KONTRAK', S, None, .1), (K+'BULAN_SERAH_TERIMA_AKHIR', S, None, '2027-02'),
   (K+'GARANSI_PCT_L3', M, None, .02), (K+'CACAT_PHO', S, 3, 5), (K+'BIAYA_PER_CACAT', S, None, 3e6)],
 'uang muka: porsi uang muka design and build 20% dan gedung 15%, kontrak design and build ditandatangani Mar 2027, kontrak MEP Feb 2027':
  [(K+'UANG_MUKA_PCT', D, None, .2), (K+'UANG_MUKA_PCT', G, None, .15), (K+'BULAN_TANDA_KONTRAK', D, None, '2027-03'), (K+'BULAN_TANDA_KONTRAK', M, None, '2027-02')],
 'tarif pool: listrik dan BBM lapangan 20 rb per jam, pemeliharaan alat Mar 10 rb, uji mutu Feb 0,003, dasar keselamatan 40 jt, porsi variabel utilitas 50%, kapasitas normal 70%, luas MEP Feb 2.000, energi +10%':
  [(E+'POOL_UTIL_LAP_TARIF', '', 1, 20000), (E+'POOL_PEML_ALAT_TARIF', '', 3, 10000), (E+'POOL_UJI_MUTU_TARIF', '', 2, .003), (E+'POOL_KESELAMATAN_DASAR', '', None, 40e6),
   (E+'POOL_VAR_PCT', 'g=utilitas lapangan', None, .5), (E+'KAP_NORMAL', '', None, .7), (E+'LUAS_LOKASI', M, 2, 2000), ('L1.17.SKEN_ENERGI', '', None, .1)],
 'upah: gaji pokok langsung 4,2 jt, tarif jam harian 28 rb, borongan arsitektur 100 rb, hari orang pondasi 1,0, jam per orang per hari 7, karyawan langsung Feb 70, upah +5%':
  [('L1.9.GAJI_POKOK', 'k=LANGSUNG', None, 4.2e6), ('L1.9.TARIF_JAM_HARIAN', '', None, 28000), (K+'TARIF_BORONG_ITEM', 'i=arsitektur dan finishing', None, 100000),
   (K+'HARI_ORANG_UNIT', 'i=pondasi dan struktur', None, 1.0), (E+'JAM_HARI_ORANG', '', None, 7), ('L1.9.HC_DASAR', 'k=LANGSUNG', 2, 70), ('L1.17.SKEN_UPAH', '', None, .05)],
 'tender, sumber daya, dan material usang: penawaran swasta Feb 30 M, win rate pemerintah 30%, jaminan swasta 1%, usang kayu 10%, unit alat gali 3, henti alat angkat 20%':
  [(K+'NILAI_DITAWAR_L3', 'c=pemilik swasta', 2, 30e9), (K+'WIN_RATE_L3', 'c=pemilik pemerintah', None, .3), (E+'TARIF_AWAL', 'c=pemilik swasta', None, .01),
   (E+'USANG_BAHAN_PCT', 'm=kayu dan bekisting', None, .1), (E+'UNIT_SD', 's=alat gali dan angkut', None, 3), (E+'HENTI_PCT', 's=alat angkat', None, .2)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/OPS-46/paket', '/home/claude/backtest/OPS-46/masukan', 'o46x.xlsx', 'o46x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='o46u') else 1)
