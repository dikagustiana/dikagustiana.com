"""Uji ubah asumsi workbook OPS-64 3 bulan. Butuh o64x.xlsx dan o64x.json (lihat uji_ops64.sh)."""
import sys, ubah_umum
K, E = 'L3.OPS64.', 'L2.E9.'
AO, AJ, AS, VB = 'b=entitas anak operasi', 'b=entitas anak jasa', 'b=asosiasi', 'b=ventura bersama'
LR, OC, OB = 'b=saham tercatat nilai wajar laba rugi', 'b=saham tercatat nilai wajar OCI', 'b=obligasi tercatat nilai wajar'
MK, IV = 'q=pinjaman modal kerja ke entitas anak', 'q=pinjaman investasi ke entitas anak'
JM, JP = 'c=jasa manajemen ke entitas anak', 'c=jasa pendukung ke pihak berelasi lain'
KASUS = {
 'kepemilikan dan lembar: lembar beredar asosiasi 6 jt, anggaran asosiasi Jan 900 jt, lembar dilepas ventura Mar 200 rb pada 1.900, NW laba rugi Jan 500 rb':
  [(K+'LEMBAR_BEREDAR', AS, 1, 6e6), (K+'ANGGARAN_INVESTASI', AS, 1, 9e8), (E+'LEMBAR_JUAL', VB, 3, 200000), (E+'HARGA_JUAL', VB, 3, 1900), (E+'LEMBAR_JUAL', LR, 1, 500000)],
 'pembelian: harga beli asosiasi Jan 2.500, anggaran dan harga beli asosiasi Mar 300 jt pada 3.100, anggaran OCI Mar 100 jt tanpa harga beli, biaya transaksi NW laba rugi 0,5%, harga beli anak operasi Feb 2.500':
  [(E+'HARGA_BELI', AS, 1, 2500), (K+'ANGGARAN_INVESTASI', AS, 3, 3e8), (E+'HARGA_BELI', AS, 3, 3100), (K+'ANGGARAN_INVESTASI', OC, 3, 1e8), (K+'BIAYA_TRANS_PCT', LR, None, .005),
   (E+'HARGA_BELI', AO, 2, 2500)],
 'dividen: rasio bayar anak operasi Mar 50%, OCI Feb 20%, hari ke kas asosiasi 40 dan anak jasa 20, laba NW laba rugi Feb 52 M':
  [(K+'PAYOUT_INVESTEE', AO, 3, .5), (K+'PAYOUT_INVESTEE', OC, 2, .2), (E+'HARI_KAS_DIV', AS, None, 40), (E+'HARI_KAS_DIV', AJ, None, 20), (E+'LABA_INVESTEE', LR, 2, 52e9)],
 'bagian laba dan penurunan nilai: laba asosiasi Mar rugi 500 jt, ventura Jan 300 jt, terpulihkan asosiasi Feb 8 M (sebelumnya kosong), anak operasi Feb 15 M':
  [(E+'LABA_INVESTEE', AS, 3, -5e8), (E+'LABA_INVESTEE', VB, 1, 3e8), (K+'TERPULIHKAN', AS, 2, 8e9), (K+'TERPULIHKAN', AO, 2, 15e9)],
 'terpulihkan diisi nol (bukan kosong): asosiasi Mar nol, seluruh nilai diturunkan; anak operasi Mar 16 M':
  [(K+'TERPULIHKAN', AS, 3, 0), (K+'TERPULIHKAN', AO, 3, 1.6e10)],
 'nilai wajar dan bunga surat: harga pasar NW laba rugi Feb 4.900, obligasi Mar 990, kupon 9%, harga jual OCI Mar 3.000, porsi bursa OCI 50%':
  [(E+'HARGA_AKHIR', LR, 2, 4900), (E+'HARGA_AKHIR', OB, 3, 990), (E+'KUPON_PCT', OB, None, .09), (E+'HARGA_JUAL', OC, 3, 3000), (E+'PORSI_BURSA', OC, None, .5)],
 'pinjaman anak dan titipan: cair modal kerja Mar 500 jt, lunas investasi Feb 250 jt, acuan modal kerja 7%, margin investasi 5%, CKPN investasi 3%, titipan terima Mar 120 jt, kembali Feb 200 jt':
  [(E+'CAIR', MK, 3, 5e8), (E+'LUNAS', IV, 2, 2.5e8), (K+'ACUAN_BUNGA', MK, None, .07), (K+'MARGIN_BUNGA', IV, None, .05), (E+'CKPN_PCT', IV, None, .03),
   (E+'TITIPAN_TERIMA', '', 3, 1.2e8), (E+'TITIPAN_KEMBALI', '', 2, 2e8)],
 'biaya pendukung, jasa, pajak final, posisi usaha: pendukung 40 jt, dasar jasa pendukung Feb 4 M, persen jasa manajemen 3%, posisi usaha Mar 50%, PPh final bunga 15% dan saham 0,2%, skenario harga +5%':
  [(E+'BIAYA_PENDUKUNG_DASAR', '', 1, 4e7), (K+'DASAR_FEE', JP, 2, 4e9), (K+'PERSEN_FEE', JM, None, .03), (E+'POSISI_USAHA', '', 3, .5), (E+'TARIF_FINAL_BUNGA', '', None, .15),
   (E+'TARIF_FINAL_SAHAM', '', None, .002), ('L1.17.SKEN_HARGA', '', None, .05)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/OPS-64/paket', '/home/claude/backtest/OPS-64/masukan', 'o64x.xlsx', 'o64x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='o64u') else 1)
