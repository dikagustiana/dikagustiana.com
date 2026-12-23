"""Uji ubah asumsi workbook PRD-59 (dua engine: kebun E4, pembibitan dan pabrik chip E3) 3 bulan. Butuh p59x.xlsx dan p59x.json (lihat uji_prd59.sh).
Kasus 1 dan 2 mengubah aliran antar-engine (porsi kayu ke pabrik chip sendiri, porsi biaya bersama, volume dan biaya bibit transfer);
kasus 3-6 menyentuh lapis khusus kebun dan pabrik, engine, pungutan dan jalan hutan, dan lapis umum."""
import sys, ubah_umum
K, E3, E4 = 'L3.PRD59.', 'L2.E3.', 'L2.E4.'
MUDA, MENENGAH, SIAP = 'h=blok tanam muda', 'h=blok tanam menengah', 'h=blok tanam siap tebang'
KAYU = 'p=kayu bulat hasil tebang'
HT, HB = 's=hamparan tanam dan pemeliharaan', 's=hamparan tebang'
KASUS = {
 'antar-engine: kayu Januari 60% ke pabrik chip sendiri (sisa ke pembeli log), porsi biaya bersama kebun 70% dan pabrik 30%':
  [(K+'PORSI_KANAL_KAYU', KAYU + '|c=pabrik chip sendiri', 1, .6), (K+'PORSI_KANAL_KAYU', KAYU + '|c=pembeli log pihak ketiga', 1, .4),
   (K+'PORSI_BERSAMA_E4', '', None, .7), (K+'PORSI_BERSAMA_E3', '', None, .3)],
 'antar-engine: tanam Februari 80 ha, sulam 10%, harga media 500 (biaya bibit dan harga bibit Maret naik), afkir bibit 5%, skenario harga +5%, porsi bersama tidak habis (pabrik 10%)':
  [(K+'LUAS_TANAM', MUDA, 2, 80), (K+'SULAM_PCT', MUDA, None, .1), (K+'HARGA_MEDIA', '', None, 500), (K+'AFKIR_BIBIT_NURSERY', 'p=bibit siap tanam', None, .05),
   ('L1.17.SKEN_HARGA', '', None, .05), (K+'PORSI_BERSAMA_E3', '', None, .1)],
 'nilai wajar dan tebang: harga kayu berdiri siap tebang 450 rb, biaya jual menengah 35%, porsi nilai wajar menengah 80%, riap siap tebang 0,00008, tebang Februari 4%, kematian menengah Februari 1%, kapitalisasi siap tebang 80%':
  [(K+'HARGA_WAJAR', SIAP, None, 450000), (K+'BIAYA_JUAL_NW', MENENGAH, None, .35), (K+'PORSI_NW', MENENGAH, None, .8), (K+'RIAP_POHON', SIAP, None, .00008),
   (K+'PORSI_PANEN_BLOK', SIAP, 2, .04), (K+'MORT_POHON', MENENGAH, 2, .01), (K+'PORSI_KAPITAL_BLOK', SIAP, None, .8)],
 'operasi kebun: HK menengah 25 per ha, pekerja hamparan tanam 18, borongan tebang 16, pupuk menengah 0,15 kg, harga pupuk Februari 7.000, perlindungan hutan 150 jt, utilisasi normal 95%':
  [(K+'HK_HA_TAHUN', MENENGAH, None, 25), (K+'PEKERJA_HAMPARAN', HT, None, 18), (K+'TARIF_BORONG', HB, None, 16), (K+'DOSIS_TAHUN', MENENGAH + '|m=pupuk', None, .15),
   (K+'HARGA_PUPUK', '', 2, 7000), (K+'LINDUNG_HUTAN', '', None, 150000000), (K+'KAP_NORMAL_E4', '', None, .95)],
 'pabrik chip: volume Maret 5.200 t, rendemen chip 85%, kulit 10%, harga chip Februari 1,5 jt, jam mesin 0,075, utilisasi normal 90%, listrik 50 per ton':
  [(K+'VOL_CHIP', '', 3, 5200), (K+'REND_CHIP', '', None, .85), (K+'KOEF_KULIT', '', None, .1), (K+'HARGA_CHIP', '', 2, 1500000),
   (K+'JAM_MESIN_UNIT_L3', 'p=chip kayu|s=pengolahan log menjadi chip', None, .075), (K+'KAP_NORMAL_E3', '', None, .9), (K+'LISTRIK_UNIT', '', None, 50)],
 'pungutan, jalan, dan lapis umum: tarif pungutan 15.000, setor 45 hari, jalan Februari 600 jt, sisa umur 60 bulan, volume +10%, upah +5%, kirim chip 80.000':
  [(K+'TARIF_PUNGUTAN', '', None, 15000), (K+'HARI_BAYAR_PUNGUTAN', '', None, 45), (K+'JALAN_CAPEX', '', 2, 600000000), (K+'SISA_UMUR_JALAN', '', 1, 60), (K+'SISA_UMUR_JALAN', '', 2, 59), (K+'SISA_UMUR_JALAN', '', 3, 58),
   ('L1.17.SKEN_VOL', '', None, .1), ('L1.17.SKEN_UPAH', '', None, .05), ('L1.8.KIRIM_UNIT', 'c=pabrik pulp dan pembeli chip', None, 80000)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/PRD-59/paket', '/home/claude/backtest/PRD-59/masukan', 'p59x.xlsx', 'p59x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='p59u') else 1)
