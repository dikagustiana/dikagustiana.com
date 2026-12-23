"""Uji ubah asumsi workbook PRD-47 (dua engine: plant E2 dan kontrak pasang E7) 3 bulan. Butuh p47x.xlsx dan p47x.json (lihat uji_prd47.sh).
Kasus 1 dan 2 mengubah aliran antar-engine (volume pasok elemen ke kontrak sendiri, porsi eliminasi, harga elemen di kontrak, porsi biaya bersama);
kasus 3 sampai 5 menyentuh lapis khusus plant dan kontrak; kasus 6 skenario volume dan upah (pasok dibagi ulang (1 + skenario volume))."""
import sys, ubah_umum
K, E2, E7 = 'L3.PRD47.', 'L2.E2.', 'L2.E7.'
KG, KI = 'r=kontrak precast gedung', 'r=kontrak precast infrastruktur'
ES, EP, SG = 'i=ereksi struktur', 'i=ereksi pelat dan dinding', 'i=sambungan dan grouting'
RMR, RMT, PS, PP = 'p=beton siap pakai mutu rendah', 'p=beton siap pakai mutu tinggi', 'p=precast struktur', 'p=precast pelat dan dinding'
CR, CP = 'c=penjualan ready mix', 'c=penjualan precast putus'
KASUS = {
 'antar-engine: pasang struktur infrastruktur Maret 12%, pelat gedung Februari 12%, porsi biaya bersama plant 60% dan kontrak 40%':
  [(K+'PORSI_PASANG_BULAN', KI + '|' + ES, 3, .12), (K+'PORSI_PASANG_BULAN', KG + '|' + EP, 2, .12), (K+'PORSI_BERSAMA_E2', '', None, .6), (K+'PORSI_BERSAMA_E7', '', None, .4)],
 'antar-engine: eliminasi pasokan hanya 50%, porsi bersama tidak habis (plant 65%, kontrak 30%), harga elemen struktur di kontrak Februari 5,5 jt':
  [(K+'PORSI_INTERNAL_PASOK', '', None, .5), (K+'PORSI_BERSAMA_E2', '', None, .65), (E7+'HARGA_LOKAL', 'm=elemen struktur', 2, 5500000)],
 'plant: permintaan mutu tinggi Feb 3.000, tolak mutu rendah 3%, harga precast struktur putus 7,2 jt, diskon mutu rendah 5%, kirim ready mix 110 rb, besi struktur 200 kg, semen Feb 1,4 jt':
  [(K+'M3_DIMINTA', RMT + '|' + CR, 2, 3000), (K+'TOLAK_PCT', RMR + '|' + CR, None, .03), (K+'HARGA_MUTU', PS + '|' + CP, None, 7200000), (K+'DISKON_MUTU', RMR + '|' + CR, None, .05),
   (K+'KIRIM_PER_M3', CR, None, 110000), (K+'MIX_DESIGN', PS + '|m=besi tulangan', None, 200), (K+'HARGA_BELI', 'm=semen', 2, 1400000)],
 'kapasitas plant: pencetakan 1 shift, jam cetak struktur 1,1, henti curing 10%, utilisasi normal 90%, biaya shift 60 jt, beton kembali mutu tinggi 3%, reject cetak pelat 5%':
  [(K+'SHIFT_HARI', 's=pencetakan precast', None, 1), (K+'JAM_MESIN_UNIT', PS + '|s=pencetakan precast', None, 1.1), (K+'HENTI_STASIUN', 's=curing dan finishing', None, .1),
   (E2+'KAP_NORMAL', '', None, .9), (E2+'BIAYA_SHIFT_DASAR', 's=pencetakan precast', None, 60000000), (K+'KEMBALI_PCT', RMT, None, .03), (K+'REJECT_CETAK', PP, None, .05)],
 'kontrak: volume struktur infrastruktur 1.000, markup infrastruktur 18%, overhead gedung 1,6 M, termin gedung Feb 15%, retensi infrastruktur 10%, serah gedung Feb, subkon struktur 50%, harga subkon pelat 600 rb, grout 8.000':
  [(K+'VOL_PASANG', KI + '|' + ES, None, 1000), (K+'MARKUP_KONTRAK', KI, None, .18), (K+'RAP_OVH_PASANG', KG, None, 1600000000), (K+'PORSI_TERMIN', KG, 2, .15),
   (K+'PORSI_RETENSI', KI, None, .1), (K+'BULAN_SERAH', KG, None, '2027-02'), (K+'PORSI_SUBKON_PASANG', KI + '|' + ES, None, .5), (K+'HARGA_SUBKON_PASANG', KI + '|' + EP, None, 600000),
   (K+'HARGA_GROUT', '', None, 8000)],
 'volume dan SDM: volume +10%, upah +5%, operator langsung 50, hari stok yard struktur 30, hari stok semen 10, precast pelat putus Maret 500':
  [('L1.17.SKEN_VOL', '', None, .1), ('L1.17.SKEN_UPAH', '', None, .05), ('L1.9.HC_DASAR', 'k=LANGSUNG', 1, 50), (K+'DIO_YARD', PS, None, 30), (K+'HARI_STOK_BAHAN', 'm=semen', None, 10),
   (K+'UNIT_PUTUS', PP, 3, 500)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/PRD-47/paket', '/home/claude/backtest/PRD-47/masukan', 'p47x.xlsx', 'p47x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='p47u') else 1)
