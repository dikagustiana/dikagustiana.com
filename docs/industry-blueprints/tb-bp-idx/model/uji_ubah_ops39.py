"""Uji ubah asumsi workbook OPS-39 (dua engine) 3 bulan. Butuh o39x.xlsx dan o39x.json (lihat uji_ops39.sh).
Kasus 1 dan 2 mengubah aliran antar-engine (volume LCL yang masuk gudang, volume jasa dari shipment freight, porsi biaya bersama);
kasus 3 sampai 6 menyentuh lapis khusus dan engine; kasus 7 modal kerja dan skenario."""
import sys, ubah_umum
K, E6, E1 = 'L3.OPS39.', 'L2.E6.', 'L2.E1.'
FCL, LCL, UDR, DRT, PU = 'v=laut FCL', 'v=laut LCL konsolidasi', 'v=udara', 'v=darat dan domestik', 'v=pickup dan trucking lokal'
KT, SP = 'c=pelanggan kontrak', 'c=pelanggan spot'
TERIMA, STUFF, KG = 's=terima dan cek', 's=stuffing dan muat', 'p=kargo konsolidasi'
KASUS = {
 'antar-engine: LCL kontrak Feb 130 shipment, m3 per shipment LCL spot 4,5, pemenuhan gudang spot 100%, porsi bersama freight 35% dan gudang 65%':
  [(K+'VOL_SHIPMENT', LCL + '|' + KT, 2, 130), (K+'VOLUME_M3', LCL + '|' + SP, None, 4.5), (K+'PEMENUHAN_KONSOL', SP, None, 1),
   (K+'PORSI_BERSAMA_FREIGHT', '', None, .35), (K+'PORSI_BERSAMA_GUDANG_KONSOL', '', None, .65)],
 'antar-engine: porsi kepabeanan 70%, porsi agen 20%, porsi bersama tidak habis (freight 40%, gudang 50%), FCL kontrak Mar 80 shipment':
  [(K+'PORSI_KEPABEANAN', '', None, .7), (K+'PORSI_AGEN', '', None, .2), (K+'PORSI_BERSAMA_FREIGHT', '', None, .4), (K+'PORSI_BERSAMA_GUDANG_KONSOL', '', None, .5),
   (K+'VOL_SHIPMENT', FCL + '|' + KT, 3, 80)],
 'chargeable weight dan tarif: kapasitas ruang udara 250 kg (mengikat), faktor volumetrik darat 333, berat darat kontrak 3,5 t, sell udara spot 55 rb, buy FCL kontrak Feb 1.850, surcharge FCL spot 800 rb':
  [(K+'KAP_RUANG', UDR, None, 250), (K+'FAKTOR_VOLUMETRIK', DRT, None, 333), (K+'BERAT_AKTUAL', DRT + '|' + KT, None, 3500), (K+'TARIF_JUAL_KG', UDR + '|' + SP, None, 55000),
   (K+'TARIF_BELI_KG', FCL + '|' + KT, 2, 1850), (K+'BIAYA_TAMBAHAN', FCL + '|' + SP, None, 800000)],
 'armada pickup: porsi carrier kontrak 20%, trip per hari 1,1, hari off Feb 3, harga solar Mar 14 rb, kapasitas normal freight 90%, tarif bengkel 20 rb':
  [(K+'PORSI_CARRIER', PU + '|' + KT, None, .2), (E6+'LAYANAN_HARI', PU, None, 1.1), (E6+'HARI_OFF', PU, 2, 3), (E6+'HARGA_LOKAL', 'm=solar', 3, 14000),
   (E6+'KAP_NORMAL', '', None, .9), (E6+'POOL_BENGKEL_TARIF', '', 1, 20000)],
 'gudang: kapasitas terima 2,2 m3 per jam, jam handling stuffing 0,6, utilisasi normal 90%, listrik gudang 20 jt, borongan stuffing 12 rb, kargo menunggu 6 hari, porsi variabel listrik 70%':
  [(K+'KAP_JAM_GUDANG', TERIMA, None, 2.2), (K+'JAM_HANDLING', KG + '|' + STUFF, None, .6), (K+'UTIL_NORMAL_GUDANG', '', None, .9), (K+'LISTRIK_GUDANG', '', None, 20000000),
   (E1+'TARIF_BORONG', STUFF, None, 12000), (E1+'SIKLUS_PESAN', KG, None, 6), (E1+'POOL_VAR_PCT', 'g=listrik', None, .7)],
 'jasa pendukung: tarif kepabeanan 1,8 jt, biaya agen 800 rb, tarif handling 200 rb per m3, porsi carrier pickup spot 80%, demurrage FCL spot 2 hari':
  [(K+'TARIF_JASA', 'v=jasa kepabeanan dan dokumen', None, 1800000), (K+'BIAYA_JASA', 'v=jasa agen tujuan', None, 800000), (K+'TARIF_JASA', 'v=jasa handling konsolidasi', None, 200000),
   (K+'PORSI_CARRIER', PU + '|' + SP, None, .8), (E6+'JAM_LEWAT', FCL + '|' + SP, None, 2)],
 'talangan dan modal kerja: talangan Feb 1,5 M, hari tagih talangan 25, DSO kontrak 60, hari utang lain 20, volume +10%, upah +5%':
  [(K+'TALANGAN_BULAN', '', 2, 1500000000), (K+'HARI_TAGIH_TALANGAN', '', None, 25), ('L1.14.DSO', KT, 1, 60), ('L1.14.DPO_LAIN', '', 1, 20),
   ('L1.17.SKEN_VOL', '', None, .1), ('L1.17.SKEN_UPAH', '', None, .05)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/OPS-39/paket', '/home/claude/backtest/OPS-39/masukan', 'o39x.xlsx', 'o39x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='o39u') else 1)
