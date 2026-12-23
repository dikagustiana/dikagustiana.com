"""Uji ubah asumsi workbook OPS-40 3 bulan. Butuh o40x.xlsx dan o40x.json (lihat uji_ops40.sh)."""
import sys, ubah_umum
E, K = 'L2.E5.', 'L3.OPS40.'
DK, DS, BK, BS, AD = ('t=posisi palet dingin|c=pelanggan kontrak', 't=posisi palet dingin|c=pelanggan spot', 't=posisi palet beku|c=pelanggan kontrak', 't=posisi palet beku|c=pelanggan spot',
                      't=area dedicated|c=pelanggan dedicated')
KASUS = {
 'permintaan melebihi kapasitas: volume +30%, palet beku spot Jan 15 rb': [('L1.17.SKEN_VOL', '', None, .3), (K+'PALET_DIMINTA', BS, 1, 15000)],
 'tarif: dingin spot 12,5 rb, sewa area 210 rb, blasting kontrak 500, harga -5%': [(K+'TARIF_PALET_HARI', DS, None, 12500), (K+'SEWA_AREA_BULAN', AD, None, 210000),
                                                                                  (K+'TARIF_BLASTING', 'c=pelanggan kontrak', None, 500), ('L1.17.SKEN_HARGA', '', None, -.05)],
 'minimum charge: beku kontrak 14,5 rb, dingin kontrak 17 rb, posisi sewa tetap 350': [(K+'MINIMUM_CHARGE', BK, None, 14500), (K+'MINIMUM_CHARGE', DK, None, 17000), (K+'POSISI_SEWA_TETAP', AD, None, 350)],
 'posisi tutup: dingin Jan 100, beku Mar 150, hari tutup beku Feb 3': [(K+'POSISI_TUTUP', 't=posisi palet dingin', 1, 100), (K+'POSISI_TUTUP', 't=posisi palet beku', 3, 150),
                                                                      (E+'HARI_TUTUP', 't=posisi palet beku', 2, 3)],
 'tarif pool: air 250, listrik nol, pemeliharaan alat 3 rb, dasar listrik 30 jt, energi +10%': [(E+'POOL_AIR_TARIF', '', None, 250), (E+'POOL_LISTRIK_TARIF', '', None, 0), (E+'POOL_PEML_ALAT_TARIF', '', None, 3000),
                                                                                               (E+'POOL_LISTRIK_DASAR', '', None, 30e6), ('L1.17.SKEN_ENERGI', '', None, .1)],
 'pembayaran di muka: kontrak Feb 80 jt, masa dedicated 2 bulan, jaminan hangus Feb 4 jt, belum bernota 6 hari': [(E+'TERIMA_MUKA', 'c=pelanggan kontrak', 2, 80e6), (E+'MASA_MUKA', 'c=pelanggan dedicated', None, 2),
                                                                                                                  (E+'DEPOSIT_POTONG', 'c=pelanggan spot', 2, 4e6), (E+'HARI_BELUM_TAGIH', 'c=pelanggan kontrak', None, 6)],
 'upah: +6%, tarif jam harian 30 rb, borongan beku 1.200, borongan blasting 55, jam orang per palet dingin 0,7': [('L1.17.SKEN_UPAH', '', None, .06), ('L1.9.TARIF_JAM_HARIAN', '', None, 30000), (E+'TARIF_BORONG', 't=posisi palet beku', None, 1200),
                                                                                                                 (E+'TARIF_BORONG_Q', 'q=blasting', None, 55), (K+'JAM_ORANG_PALET', 't=posisi palet dingin', None, .7)],
 'gabungan: lama simpan beku 12 hari, porsi blast beku 40%, okupansi normal 95%, klaim suhu beku spot 2%, harga refrigeran Mar 170 rb, volume +15%':
     [(K+'LAMA_SIMPAN', 't=posisi palet beku', None, 12), (K+'PORSI_BLAST', 't=posisi palet beku', None, .4), (E+'OKUPANSI_NORMAL', '', None, .95), (K+'KLAIM_SUHU_PCT', BS, None, .02),
      (E+'HARGA_LOKAL', 'm=refrigeran', 3, 170000), ('L1.17.SKEN_VOL', '', None, .15)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/OPS-40/paket', '/home/claude/backtest/OPS-40/masukan', 'o40x.xlsx', 'o40x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='o40u') else 1)
