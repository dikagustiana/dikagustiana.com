"""Uji ubah asumsi workbook PRD-72 (pengembang properti, dua engine E11+E5) 3 bulan. Butuh p72x.xlsx dan p72x.json (lihat uji_prd72.sh).
Kasus 1 dan 2 mengubah aliran antar-engine (porsi biaya bersama, kelas penjualan bersama di lapis umum, penjualan antar-engine yang
dieliminasi di kedua arah); kasus 3 sampai 5 menyentuh lapis khusus (penjualan unit, proyek dan pengakuan pendapatan, sewa);
kasus 6 lapis umum, skenario, dan engine."""
import sys, ubah_umum
K, E5, E11 = 'L3.PRD72.', 'L2.E5.', 'L2.E11.'
R1, R2, R3 = 'r=kluster rumah tapak tahap awal', 'r=kluster rumah tapak tahap lanjutan', 'r=kawasan apartemen dan ruko'
Y1, Y2, Y3, Y4 = 'y=rumah tapak subsidi', 'y=rumah tapak komersial', 'y=unit apartemen', 'y=ruko'
CT, CA, CR, CK = 'c=penjualan rumah tapak', 'c=penjualan apartemen dan ruko', 'c=sewa ritel', 'c=sewa perkantoran'
TR, TK = 't=ruang sewa ritel', 't=ruang sewa perkantoran'
KASUS = {
 'antar-engine: porsi biaya bersama properti 50% (sewa 50%), DSO apartemen dan ruko 45 hari, CKPN sewa ritel 2%, komisi agen sewa ritel 3%':
  [(K+'PORSI_E11', '', None, .5), ('L1.14.DSO', CA, 1, 45), ('L1.14.CKPN_PCT', CR, None, .02), ('L1.8.KOMISI_PCT', CR, None, .03)],
 'antar-engine: penjualan properti ke engine sewa 15% kelas apartemen dan ruko, sewa ke engine properti 5% kelas sewa ritel (galeri pemasaran)':
  [(K+'PORSI_INTERNAL_E11', CA, None, .15), (E5+'PORSI_INTERNAL', CR, None, .05)],
 'penjualan unit: pesanan komersial tahap awal Feb 10, jadwal serah subsidi Mar 20, KPR komersial 70%, hangus komersial 50%, batal apartemen Jan 3, tanda jadi ruko 40 jt':
  [(K+'PESAN_TIPE', R1 + '|' + Y2, 2, 10), (K+'SERAH_JADWAL', R1 + '|' + Y1, 3, 20), (K+'KPR_PORSI', Y2, None, .7), (K+'PORSI_HANGUS', Y2, None, .5),
   (K+'BATAL_TIPE', R3 + '|' + Y3, 1, 3), (K+'TANDA_JADI_L3', R3 + '|' + Y4, None, 40000000)],
 'proyek: apartemen diakui saat serah (bukan sepanjang waktu), progres bangunan apartemen Feb 5%, lokasi normal 130 rb m2, harga lahan 1,1 jt, retensi tahap lanjutan 10%, NRV komersial 400 jt':
  [(K+'SEPANJANG_L3', R3, None, 0), (K+'PROGRES_BANGUN', R3, 2, .05), (K+'LUAS_LOKASI_NORMAL', '', None, 130000), (K+'HARGA_LAHAN_M2', R2, None, 1100000),
   (K+'RETENSI_KONTRAKTOR', R2, None, .1), (K+'NRV_PER_UNIT', Y2, None, 400000000)],
 'sewa: luas terisi ritel Feb 12.500, tarif kantor 175 rb, okupansi normal 85%, perolehan properti Mar 5 M, sewa garis lurus 500, fit-out Feb 2 M':
  [(K+'LUAS_TERISI', TR + '|' + CR, 2, 12500), (K+'TARIF_SEWA_M2', TK + '|' + CK, None, 175000), (K+'OKUPANSI_NORMAL_SEWA', '', None, .85),
   (K+'PEROLEHAN_PROPERTI_SEWA', '', 3, 5000000000), (E5+'TARIF_SELISIH', TK + '|' + CK, None, 500), (E5+'INSENTIF_BAYAR', CR, 2, 2000000000)],
 'lapis umum dan skenario: volume +10%, harga +5%, bunga kredit 12%, orang langsung 100, PPN rumah tapak 80%, iuran komersial 400 rb':
  [('L1.17.SKEN_VOL', '', None, .1), ('L1.17.SKEN_HARGA', '', None, .05), ('L1.12.BUNGA_PCT', 'f=kredit investasi', None, .12), ('L1.9.HC_DASAR', 'k=LANGSUNG', 1, 100),
   ('L1.13.PORSI_KENA_PPN', CT, None, .8), (K+'IURAN_PER_UNIT', Y2, None, 400000)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/PRD-72/paket', '/home/claude/backtest/PRD-72/masukan', 'p72x.xlsx', 'p72x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='p72u') else 1)
