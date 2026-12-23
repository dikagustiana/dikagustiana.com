"""Uji ubah asumsi workbook OPS-68 (dua engine: E8 fee kreatif, E12 media pihak ketiga) 3 bulan. Butuh o68x.xlsx dan o68x.json (uji_ops68.sh).
Kasus 1 dan 2 mengubah aliran antar-engine (penjualan internal fee proyek ke lini media yang dieliminasi, porsi biaya bersama, kanal bersama
lapis umum); kasus 3 sampai 6 menyentuh lapis khusus kedua engine; kasus 7 skenario volume dan SDM."""
import sys, ubah_umum
K, E8, E12 = 'L3.OPS68.', 'L2.E8.', 'L2.E12.'
TV, DIG, OOH, CET = 'c=media televisi', 'c=media digital dan performa', 'c=media luar ruang', 'c=media cetak dan radio'
RET, PRY = 'c=retainer kreatif', 'c=fee proyek kampanye'
PR, PK = 'p=retainer kreatif bulanan', 'p=proyek kampanye dan produksi konten'
STR, KRE, MAN = 'r=perencana strategi dan media', 'r=kreator dan desainer', 'r=manajer akun'
KASUS = {
 'antar-engine: fee proyek untuk media luar ruang sendiri 10%, porsi biaya bersama kreatif 70% dan media 30%':
  [(E8+'PORSI_INTERNAL', PRY, None, .1), (K+'PORSI_BERSAMA_E8', '', None, .7), (K+'PORSI_BERSAMA_E12', '', None, .3)],
 'antar-engine: porsi bersama tidak habis (kreatif 70%, media 20%), tanpa penjualan internal, kanal bersama: DSO televisi 60, CKPN proyek 2%, komisi perantara proyek 3%':
  [(K+'PORSI_BERSAMA_E8', '', None, .7), (K+'PORSI_BERSAMA_E12', '', None, .2), (E8+'PORSI_INTERNAL', PRY, None, 0), ('L1.14.DSO', TV, 1, 60),
   ('L1.14.CKPN_PCT', PRY, None, .02), ('L1.8.KOMISI_PCT', PRY, None, .03)],
 'media agen: komisi televisi 9%, rebate digital 2%, fee kinerja 1.500, kurang tayang cetak 3%, kredit digital 80%, utang pemasok televisi 45 hari, titip cetak 10 hari, harga televisi Feb 18 jt':
  [(K+'TAKE_RATE_E12', TV, None, .09), (K+'INSENTIF_PCT_E12', DIG, None, .02), (K+'LAYANAN_UNIT_E12', DIG, None, 1500), (K+'REFUND_PCT_E12', CET, None, .03),
   (K+'PORSI_KREDIT_E12', DIG, None, .8), (K+'HARI_UTANG_PEMASOK_E12', TV, None, 45), (K+'HARI_TITIP_E12', CET, None, 10), (K+'HARGA_E12', TV, 2, 18000000)],
 'media luar ruang prinsipal: harga beli 40 jt, kuota 95, hangus 5%, hari stok 15, deposit 40%, uang muka 30 hari, utang biaya 20 hari, volume Mar 120, jam layanan 8':
  [(K+'HARGA_BELI_E12', OOH, None, 40000000), (K+'KUOTA_MAKS_E12', OOH, None, 95), (K+'HANGUS_PCT_E12', OOH, None, .05), (K+'HARI_STOK_BLOK_E12', OOH, None, 15),
   (K+'PORSI_DEPOSIT_E12', OOH, None, .4), (K+'HARI_MUKA_E12', OOH, None, 30), (K+'HARI_UTANG_BIAYA_E12', OOH, None, 20), (K+'VOL_JUAL_E12', OOH, 3, 120),
   (K+'JAM_LAYANAN_UNIT_E12', OOH, None, 8)],
 'kreatif: jam kreator per kampanye 260, revisi 10%, kampanye Feb 9, tarif retainer 85 jt, diskon retainer 8%, potongan KPI 4%, produksi pihak ketiga 75 jt, belum ditagih 30 hari, uang muka Mar 1,2 M':
  [(K+'JAM_UNIT_E8', PK + '|' + KRE, None, 260), (K+'ULANG_PCT_E8', PK, None, .1), (K+'PERMINTAAN_E8', PK + '|' + PRY, 2, 9), (K+'HARGA_E8', PR + '|' + RET, 1, 85000000),
   (K+'DISKON_PCT_E8', PR + '|' + RET, None, .08), (K+'POTONGAN_SLA_PCT_E8', PK + '|' + PRY, None, .04), (K+'SUBKON_UNIT_E8', PK, None, 75000000),
   (K+'HARI_BELUM_TAGIH_E8', PRY, None, 30), (K+'UM_KONTRAK_TERIMA_E8', PRY, 3, 1200000000)],
 'kapasitas dan pool kreatif: porsi kreator 45%, absen kreator 2 hari, lembur 300, utilisasi normal 90%, lisensi perangkat lunak 60 jt, variabel upah tidak langsung 40%, jam pitch Mar 800':
  [(K+'PORSI_PERAN_E8', KRE, None, .45), (K+'HARI_ABSEN_E8', KRE, None, 2), (K+'JAM_LEMBUR_E8', KRE, None, 300), (K+'KAP_NORMAL_E8', '', None, .9),
   (K+'POOL_LISENSI_DASAR_E8', '', None, 60000000), (K+'POOL_VAR_PCT_E8', 'g=upah tidak langsung', None, .4), (K+'JAM_PITCH', '', 3, 800)],
 'volume dan SDM: volume +10%, upah +5%, orang langsung 85':
  [('L1.17.SKEN_VOL', '', None, .1), ('L1.17.SKEN_UPAH', '', None, .05), ('L1.9.HC_DASAR', 'k=LANGSUNG', 1, 85)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/OPS-68/paket', '/home/claude/backtest/OPS-68/masukan', 'o68x.xlsx', 'o68x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='o68u') else 1)
