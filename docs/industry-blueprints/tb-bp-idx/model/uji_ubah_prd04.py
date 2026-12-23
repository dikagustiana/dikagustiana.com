"""Uji ubah asumsi workbook PRD-04 (dua engine) 3 bulan. Butuh p04x.xlsx dan p04x.json (lihat uji_prd04.sh).
Kasus 1 dan 2 mengubah aliran antar-engine (penjualan internal yang dieliminasi, porsi biaya bersama); sisanya menyentuh lapis khusus dan engine."""
import sys, ubah_umum
K, E2, E3 = 'L3.PRD04.', 'L2.E2.', 'L2.E3.'
SP, UHT = 'p=susu pasteurisasi dan yoghurt', 'p=susu UHT dan kental'
TEH, SARI = 'p=teh dan minuman siap minum', 'p=sari buah'
KASUS = {
 'antar-engine: penjualan susu ke lini minuman 40% kanal horeka, porsi biaya bersama susu 60% dan minuman 40%':
  [(E3+'PORSI_INTERNAL', 'c=horeka dan institusi', None, .4), (K+'PORSI_BERSAMA_E3', '', None, .6), (K+'PORSI_BERSAMA_E2', '', None, .4)],
 'antar-engine: porsi biaya bersama tidak habis (susu 55%, minuman 35%), penjualan internal 10%, kanal ritel bersama kirim 300 per liter':
  [(K+'PORSI_BERSAMA_E2', '', None, .35), (E3+'PORSI_INTERNAL', 'c=horeka dan institusi', None, .1), ('L1.8.KIRIM_UNIT', 'c=ritel modern', None, 300)],
 'susu segar dan rendemen: harga padatan Feb 65 rb, lemak 4%, krim UHT 5%, harga krim Feb 30 rb, susut panas UHT 2%, potongan mutu 200':
  [(K+'HARGA_PADATAN', '', 2, 65000), (K+'LEMAK', '', None, .04), (K+'KRIM_PCT', UHT, None, .05), (K+'HARGA_KRIM', '', 2, 30000), (K+'LOSS_PANAS', UHT, None, .02),
   (K+'POTONGAN_MUTU', '', None, 200)],
 'kapasitas susu: jam panas UHT 0,0045, utilisasi normal 85%, henti pengisian 10%, borongan kemas 160, biaya shift 30 jt':
  [(K+'JAM_PANAS', UHT, None, .0045), (K+'KAP_NORMAL_E3', '', None, .85), (K+'HENTI_ISI_E3', '', None, .1), (E3+'TARIF_BORONG', 's=pengemasan', None, 160),
   (E3+'BIAYA_SHIFT_DASAR', 's=perlakuan panas', None, 30000000)],
 'minuman: harga PO gula Feb 15 rb, susut terima kemasan 2%, loss isi teh 1,5%, gula teh 0,08, kemasan sari 3, potongan dagang ritel 10%, retur sari ritel 2%':
  [(K+'HARGA_PO_E2', 'm=gula dan pemanis', 2, 15000), (K+'SUSUT_TERIMA_E2', 'm=kemasan primer minuman', None, .02), (K+'LOSS_ISI_E2', TEH, None, .015), (K+'GULA_E2', TEH, None, .08), (K+'KEMASAN_E2', SARI, None, 3),
   (K+'TRADE_E2', 'c=ritel modern', None, .1), (K+'RETUR_E2', SARI + '|c=ritel modern', None, .02)],
 'volume dan SDM: volume +10%, upah +5%, operator langsung 36, jam orang teh di pengisian 0,001, hari stok gula 30, hari stok susu segar 3':
  [('L1.17.SKEN_VOL', '', None, .1), ('L1.17.SKEN_UPAH', '', None, .05), ('L1.9.HC_DASAR', 'k=LANGSUNG', 1, 36),
   (K+'JAM_ORANG_E2', TEH + '|s=pengisian minuman', None, .001), (K+'HARI_STOK_E2', 'm=gula dan pemanis', None, 30), (K+'HARI_STOK_E3', 'm=susu segar', None, 3)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/PRD-04/paket', '/home/claude/backtest/PRD-04/masukan', 'p04x.xlsx', 'p04x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='p04u') else 1)
