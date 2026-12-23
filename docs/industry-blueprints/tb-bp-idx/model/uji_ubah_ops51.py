"""Uji ubah asumsi workbook OPS-51 3 bulan (data REKAAN, tanpa kunci). Butuh o51x.xlsx dan o51x.json (lihat uji_ops51.sh).
Sebagian besar kasus menyentuh input lapis khusus OPS-51."""
import sys, ubah_umum
K, E = 'L3.OPS51.', 'L2.E5.'
KK, TT = 't=kursi kelas', 't=tempat tidur asrama'
RG, BS = 'c=siswa reguler', 'c=siswa beasiswa'
KASUS = {
 'kapasitas: 23 rombel x 32 kursi, rombel tambahan Mar 2, 55 kamar asrama x 5 tempat tidur':
  [(K+'ROMBEL_AKTIF', '', None, 23), (K+'KURSI_PER_ROMBEL', '', None, 32), (K+'ROMBEL_TAMBAHAN', '', 3, 2), (K+'KAMAR_ASRAMA', '', None, 55), (K+'BED_PER_KAMAR', '', None, 5)],
 'siswa: siswa awal reguler Feb 700 (melebihi kursi), lulus reguler Mar 10%, keluar beasiswa 1%, pendaftar reguler Jan 120, layak reguler 50%, konversi beasiswa 80%, volume +5%':
  [(K+'SISWA_AWAL', RG, 2, 700), (K+'LULUS_PCT', RG, 3, .1), (K+'KELUAR_PCT', BS, None, .01), (K+'PENDAFTAR', RG, 1, 120), (K+'PORSI_LAYAK', RG, None, .5),
   (K+'KONVERSI', BS, None, .8), ('L1.17.SKEN_VOL', '', None, .05)],
 'tarif dan uang pangkal: SPP reguler 1,65 jt, uang pangkal reguler 15 jt, masa studi 6 tahun, potongan beasiswa 75%, asrama reguler 2,6 jt, penghuni beasiswa Feb 45':
  [(K+'TARIF_SPP', RG, None, 1650000), (K+'UANG_PANGKAL', RG, None, 15000000), (K+'TAHUN_STUDI', '', None, 6), (K+'POTONGAN_PCT', BS, None, .75),
   (K+'TARIF_ASRAMA', RG, None, 2600000), (K+'PENGHUNI_ASRAMA', BS, 2, 45)],
 'guru: 180 jam pelajaran per rombel, jam lebih Feb 20, honor 75 rb per jam, pelatih 130 rb per peserta, upah +10%':
  [(K+'JAM_PELAJARAN_ROMBEL', '', None, 180), (K+'JAM_LEBIH', '', 2, 20), (K+'HONOR_JAM', '', None, 75000), (K+'PELATIH_PER_PESERTA', '', None, 130000),
   ('L1.17.SKEN_UPAH', '', None, .1)],
 'kegiatan dan bahan: ekstra 0,6, katering 0,8, buku Mar 0,1, katering beasiswa 350 rb, 20 porsi @ 15 rb dari Feb, 2 satuan per paket @ 700 rb, buku reguler 1,3 jt':
  [(K+'PARTISIPASI_EKSTRA', '', None, .6), (K+'PARTISIPASI_KATERING', '', None, .8), (K+'PEMBELIAN_BUKU', '', 3, .1), (K+'TARIF_KATERING', BS, None, 350000),
   (K+'BAHAN_PER_PORSI', '', None, 20), (K+'HARGA_BAHAN_KATERING', '', 2, 15000), (K+'BUKU_PER_PAKET', '', None, 2), (K+'HARGA_BUKU', '', None, 700000),
   (K+'TARIF_BUKU', RG, None, 1300000)],
 'engine dan skenario: tarif air 9.000, tarif listrik nol, okupansi normal 95%, jam pengasuh 4 per tempat tidur, harga -5%, bahan +8%':
  [(E+'POOL_AIR_TARIF', '', None, 9000), (E+'POOL_LISTRIK_TARIF', '', None, 0), (E+'OKUPANSI_NORMAL', '', None, .95), (E+'JAM_ORANG_UNIT', TT, None, 4),
   ('L1.17.SKEN_HARGA', '', None, -.05), ('L1.17.SKEN_BAHAN', '', None, .08)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/OPS-51/paket', '/home/claude/backtest/OPS-51/masukan', 'o51x.xlsx', 'o51x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='o51u') else 1)
