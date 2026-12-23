"""Susunan workbook, bagian ENGINE E9 (induk usaha dan investasi pada investee): untuk paket yang memakai E9 sebagai satu-satunya engine.

Isi: sheet Investee (lembar dan kepemilikan, akuisisi, pelepasan, dividen dan piutang dividen, bagian laba, nilai wajar, bunga
surat utang, penurunan nilai, nilai tercatat) dan Hasil Investasi (jasa manajemen dan beban pokok, pinjaman kepada entitas anak,
titipan kas, pendapatan investasi neto, PPh final dan koreksi fiskal, kapasitas pendanaan), isian engine di sheet Asumsi, baris
engine untuk rangka tiga laporan, dan cek engine. Tidak menyebut lapis khusus. Engine ini tidak punya pool overhead.
Blok yang belum disusun: penjualan ke engine lain (porsi internal) dan semua pembanding aktual (register penyertaan dan efek).
Cek rekonsiliasi (REKON) membandingkan baris laporan dengan ekspor engine di registry, sehingga blok yang belum disusun tetapi
dihidupkan paket kelihatan di sheet Cek; baris yang belum ditempatkan menghentikan pembangkit dan disebut barisnya.

Isian yang kosong berbeda arti dengan nol (harga beli: tanpa pembelian lembar) ditulis kosong di Excel dan diuji dengan ISBLANK:
paket menyebutnya di KOSONG_SEL. Saldo per investee dan saldo investasi tanpa saldo pembuka isian (NILAI_TOTAL, INVESTASI_TOTAL)
dihitung kolom saldo awalnya dengan rumus (BUKA_RUMUS), supaya rujukan bulan lalu di Januari benar.
"""
from susunan_umum import A, C, B, R, SW
E = 'L2.E9.'

# ---------- baris engine untuk rangka tiga laporan (susunan_umum.rangka dan susunan_umum_tambah.lengkapi)
PENDAPATAN = [('PDPT', 'L2.E9.PDPT_JASA[c]', 'Pendapatan jasa manajemen', 'c'), ('INTERNAL', 'L1.0.NOL - L2.E9.IF_PDPT_INTERNAL', 'Penjualan ke engine lain', '')]
BEBAN_POKOK = [('HPP', 'L2.E9.BEBAN_BERSAMA', 'Beban pokok: SDM dan penyusutan unit investasi', ''),
               ('HPP_INTERNAL', 'L1.0.NOL - L2.E9.IF_PDPT_INTERNAL', 'Penjualan ke engine lain', '')]
PERSEDIAAN = [('N_SEDIA', 'L2.E9.IF_SALDO_PERSEDIAAN', 'Persediaan')]
LIAB_LAIN = [('UTANG_BERELASI', 'L2.E9.TITIPAN_SALDO', 'Utang pihak berelasi, titipan kas entitas anak')]
INVESTASI_LAIN = [('INV_AKUIS', 'L1.0.NOL - JUMLAH_b(L2.E9.KAS_AKUIS[b])', 'Akuisisi investasi'), ('INV_LEPAS', 'JUMLAH_b(L2.E9.HASIL_LEPAS_TOTAL[b])', 'Hasil pelepasan investasi'),
                  ('PINJ_CAIR', 'L1.0.NOL - JUMLAH_q(L2.E9.CAIR[q])', 'Pencairan pinjaman kepada entitas anak'),
                  ('PINJ_LUNAS', 'JUMLAH_q(L2.E9.LUNAS[q])', 'Pelunasan pinjaman oleh entitas anak')]
KAS_OPERASI_LAIN = [('NONKAS_INV', 'L2.E9.KAS_TERIMA_OPS - L2.E9.PDPT_INV_TOTAL', 'Bagian nonkas pendapatan investasi neto')]
INVESTASI = dict(
 saldo=[('PENYERTAAN', 'JUMLAH_b(L2.E9.NILAI_PNY[b])', 'Penyertaan pada entitas anak, asosiasi, dan ventura bersama'),
        ('INV_NW', 'JUMLAH_b(L2.E9.NILAI_NW[b])', 'Investasi nilai wajar'),
        ('PINJ_ANAK', 'JUMLAH_q(L2.E9.POKOK[q]) - JUMLAH_q(L2.E9.CKPN_SALDO[q])', 'Pinjaman kepada entitas anak, neto'),
        ('PIUT_DIV', 'JUMLAH_b(L2.E9.PIUT_DIV[b])', 'Piutang dividen')],
 usaha=[('INV_USAHA', 'L2.E9.PDPT_INV_TOTAL * L2.E9.POSISI_USAHA', 'Pendapatan investasi neto, bagian usaha pokok')],
 lain=[('INV_LAIN', 'L2.E9.PDPT_INV_TOTAL * (L1.0.SATU - L2.E9.POSISI_USAHA)', 'Pendapatan investasi neto, bagian lain')],
 oci=[('OCI_INV', 'JUMLAH_b(L2.E9.OCI_NW[b])', 'Nilai wajar investasi melalui OCI')])
TAMBAH = dict(liab_lain=LIAB_LAIN, investasi_lain=INVESTASI_LAIN, kas_operasi_lain=KAS_OPERASI_LAIN, investasi=INVESTASI)

_saldo_inv = 'L1.90.N_PENYERTAAN + L1.90.N_INV_NW + L1.90.N_PINJ_ANAK + L1.90.N_PIUT_DIV'
BARIS = {
 # batas operasi
 C+'LEMBAR': R('BULAT(MAKS(L2.E9.LEMBAR_JUAL[b] - AWAL(L2.E9.LEMBAR_AKHIR[b]) - L2.E9.LEMBAR_BELI[b], L1.0.NOL))', 'Lembar dilepas di atas lembar dimiliki', 'b', tipe='CEK', satuan='lembar'),
 C+'POKOK_ANAK': R('BULAT(MAKS(L2.E9.LUNAS[q] - AWAL(L2.E9.POKOK[q]) - L2.E9.CAIR[q], L1.0.NOL))', 'Pelunasan di atas pokok pinjaman anak', 'q', tipe='CEK'),
 C+'TITIPAN': R('BULAT(MAKS(L2.E9.TITIPAN_KEMBALI - AWAL(L2.E9.TITIPAN_SALDO) - L2.E9.TITIPAN_TERIMA, L1.0.NOL))', 'Pengembalian titipan di atas saldo', tipe='CEK'),
 C+'KAP_DANA': R('BULAT(MAKS(L2.E9.KEBUTUHAN_DANA - L2.E9.KAP_DANA, L1.0.NOL))', 'Kebutuhan dana investasi di atas kapasitas pendanaan', tipe='CEK'),
 # hitungan
 C+'PARTISI_DIV': R('BULAT(ABS(L2.E9.DIVIDEN[b] - L2.E9.DIV_DEKL[b]))', 'Cek dividen masuk metode yang sah', 'b', tipe='CEK'),
 C+'MUTASI_INV': R(f'BULAT(ABS(({_saldo_inv}) - AWAL({_saldo_inv}) - (L2.E9.PDPT_INV_TOTAL - L2.E9.KAS_TERIMA_OPS) + L2.E9.ARUS_INVESTASI - JUMLAH_b(L2.E9.OCI_NW[b])))',
                   'Cek mutasi saldo investasi = nonkas, arus investasi, dan OCI', tipe='CEK'),
 C+'REKON_PDPT': R('BULAT(ABS(L1.15.PENDAPATAN - JUMLAH_c(L2.E9.IF_PDPT_NETO[c]) - L2.E9.IF_PDPT_SAMPINGAN + L2.E9.IF_PDPT_INTERNAL))', 'Cek pendapatan laporan = ekspor engine', tipe='CEK'),
 C+'REKON_HPP': R('BULAT(ABS(L1.15.HPP - L2.E9.IF_HPP + L2.E9.IF_PDPT_INTERNAL))', 'Cek beban pokok laporan = ekspor engine', tipe='CEK'),
 C+'REKON_LIAB': R('BULAT(ABS(L1.90.N_UTANG_BERELASI - L2.E9.IF_LIAB_OPS_LAIN))', 'Cek liabilitas operasi lain = ekspor engine', tipe='CEK'),
 C+'REKON_LAIN': R('BULAT(ABS(L2.E9.IF_PL_LAIN) + ABS(L2.E9.IF_ASET_OPS_LAIN) + ABS(L2.E9.IF_ASET_TETAP_LAIN) + ABS(L2.E9.IF_SALDO_PERSEDIAAN))',
                   'Cek pos engine yang tidak disusun kosong', tipe='CEK'),
 C+'REKON_INV_SALDO': R(f'BULAT(ABS({_saldo_inv} - L2.E9.IF_INVESTASI))', 'Cek saldo investasi laporan = ekspor engine', tipe='CEK'),
 C+'REKON_INV_PDPT': R('BULAT(ABS(L1.90.INV_USAHA - L2.E9.IF_PDPT_INVESTASI_USAHA) + ABS(L1.90.INV_LAIN - L2.E9.IF_PDPT_INVESTASI_LAIN))',
                       'Cek pendapatan investasi laporan = ekspor engine', tipe='CEK'),
 C+'REKON_INV_KAS': R('BULAT(ABS(L1.90.K_INV_AKUIS + L1.90.K_INV_LEPAS + L1.90.K_PINJ_CAIR + L1.90.K_PINJ_LUNAS - L2.E9.IF_ARUS_INVESTASI_NETO) + ABS(L1.90.K_NONKAS_INV + L2.E9.IF_NONKAS_INVESTASI))',
                      'Cek arus kas investasi dan nonkas = ekspor engine', tipe='CEK'),
 C+'REKON_OCI': R('BULAT(ABS(L1.90.OCI_INV - L2.E9.IF_OCI_INVESTASI))', 'Cek OCI investasi = ekspor engine', tipe='CEK'),
 C+'REKON_PPH_FINAL': R('BULAT(ABS(L1.13.PPH_FINAL - L2.E9.IF_PPH_FINAL_BEBAN))', 'Cek PPh final laporan = ekspor engine', tipe='CEK'),
}

BLOK = {
 'Asumsi': [
  ('INVESTEE: KEPEMILIKAN, AKUISISI, DAN PELEPASAN', [E+'METODE', E+'PERSEN', E+'LEMBAR_BELI', E+'HARGA_BELI', E+'TRANS', E+'LEMBAR_JUAL', E+'HARGA_JUAL', E+'PORSI_BURSA']),
  ('INVESTEE: HASIL DAN NILAI', [E+'LABA_INVESTEE', E+'DPS', E+'HARI_KAS_DIV', E+'HARGA_AKHIR', E+'KUPON_PCT', E+'PENURUNAN_NILAI']),
  ('PINJAMAN KEPADA ENTITAS ANAK DAN TITIPAN KAS', [E+'CAIR', E+'LUNAS', E+'SUKU_EFEKTIF', E+'CKPN_PCT', E+'TITIPAN_TERIMA', E+'TITIPAN_KEMBALI']),
  ('JASA MANAJEMEN DAN BIAYA PENDUKUNG', [E+'DASAR_JASA', E+'PERSEN_JASA', E+'PORSI_INTERNAL', E+'BIAYA_PENDUKUNG_DASAR']),
  ('PAJAK DAN PENYAJIAN HASIL INVESTASI', [E+'TARIF_FINAL_BUNGA', E+'TARIF_FINAL_SAHAM', E+'POSISI_USAHA']),
 ],
 'Investee': [
  ('KALENDER DAN INDEKS', ['L1.1.HARI_KAL', 'L1.1.HARI_KERJA', 'L1.1.IDX_INFL', 'L1.1.IDX_UPAH']),
  ('LEMBAR DAN KEPEMILIKAN', [B(E+'LEMBAR_AKHIR', tebal=1)]),
  ('AKUISISI', [E+'HARGA_AKUIS', E+'AKUIS_PNY', E+'AKUIS_NW', B(E+'KAS_AKUIS', tebal=1), E+'BEBAN_TRANS']),
  ('PELEPASAN', [E+'HASIL_LEPAS', B(E+'HASIL_LEPAS_TOTAL', tebal=1), E+'PORSI_LEPAS', E+'LEPAS_PNY', E+'LEPAS_NW', E+'LEPAS_PNY_G', E+'LEPAS_NW_G', B(E+'LABA_LEPAS', tebal=1),
                 E+'HASIL_BURSA']),
  ('DIVIDEN', [E+'DIVIDEN', E+'DIV_PDPT', E+'DIV_POTONG', E+'DIV_DEKL', B(E+'PIUT_DIV', tebal=1), E+'KAS_DIV']),
  ('BAGIAN LABA, NILAI WAJAR, DAN BUNGA SURAT UTANG', [E+'LABA_BAGIAN', B(E+'BAGIAN_LABA', tebal=1), E+'UBAH_NW', E+'UBAH_LR', E+'UBAH_OCI', B(E+'OCI_NW', tebal=1), E+'BUNGA_SURAT']),
  ('PENURUNAN NILAI DAN NILAI TERCATAT', [E+'NILAI_SEBELUM_PNY', E+'BEBAN_PENURUNAN', B(E+'NILAI_PNY', tebal=1), B(E+'NILAI_NW', tebal=1), B(E+'NILAI_TOTAL', tebal=1)]),
 ],
 'Hasil Investasi': [
  ('JASA MANAJEMEN DAN BEBAN POKOK', [B(E+'PDPT_JASA', tebal=1), E+'BEBAN_BERSAMA', E+'BEBAN_PENDUKUNG']),
  ('PINJAMAN KEPADA ENTITAS ANAK', [B(E+'POKOK', tebal=1), E+'BUNGA_ANAK', E+'CKPN_SALDO', E+'BEBAN_CKPN']),
  ('TITIPAN KAS ENTITAS ANAK', [B(E+'TITIPAN_SALDO', tebal=1)]),
  ('PENDAPATAN INVESTASI NETO DAN KAS', [B(E+'PDPT_INV_TOTAL', tebal=1), E+'KAS_TERIMA_OPS', E+'ARUS_INVESTASI', B(E+'INVESTASI_TOTAL', tebal=1)]),
  ('PPH FINAL DAN KOREKSI FISKAL', [E+'PPH_FINAL_HITUNG', E+'PPH_FINAL_KAS', E+'KOREKSI_TOTAL']),
  ('KAPASITAS PENDANAAN INVESTASI', [E+'KAP_PENERIMAAN', E+'KAP_DANA', E+'KEBUTUHAN_DANA']),
 ],
}
SISIP = [
 ('Asumsi', 'SALDO AWAL', 'AWAL:L1.14.CKPN_SALDO', SW(E+'LEMBAR_AKHIR', E+'NILAI_PNY', E+'NILAI_NW', E+'PIUT_DIV', E+'POKOK', E+'CKPN_SALDO')),
 ('Asumsi', 'SALDO AWAL', 'AWAL:L1.12.AKRUAL', SW(E+'TITIPAN_SALDO')),
 ('Cek', 'BATAS OPERASI', '^', [C + x for x in 'LEMBAR POKOK_ANAK TITIPAN KAP_DANA'.split()]),
 ('Cek', 'HITUNGAN', '^', [C + x for x in 'PARTISI_DIV MUTASI_INV REKON_PDPT REKON_HPP REKON_LIAB REKON_LAIN REKON_INV_SALDO REKON_INV_PDPT REKON_INV_KAS REKON_OCI '
                                         'REKON_PPH_FINAL'.split()]),
]
URUT_SHEET = ['Asumsi', 'Investee', 'Hasil Investasi', 'SDM dan Beban', 'Aset dan Utang', 'MK dan Pajak', 'Laba Rugi', 'Neraca', 'Arus Kas', 'Unit Economics', 'Cek']
URUT_BLOK = {'Asumsi': ['SKENARIO', 'KALENDER DAN INDEKS', 'INVESTEE: KEPEMILIKAN, AKUISISI, DAN PELEPASAN', 'INVESTEE: HASIL DAN NILAI', 'PINJAMAN KEPADA ENTITAS ANAK DAN TITIPAN KAS',
                        'JASA MANAJEMEN DAN BIAYA PENDUKUNG', 'PAJAK DAN PENYAJIAN HASIL INVESTASI', 'SDM', 'BEBAN JUAL DAN UMUM', 'ASET TETAP DAN SEWA', 'PENDANAAN', 'MODAL KERJA', 'PAJAK',
                        'SALDO AWAL']}

SATUKAN = {E+'PORSI_BERSAMA': 1}                                  # paket satu engine: seluruh biaya bersama milik engine ini
BULANAN = {E+'LEMBAR_JUAL', E+'HARGA_BELI', E+'HARGA_JUAL', E+'HARGA_AKHIR', E+'LABA_INVESTEE', E+'CAIR', E+'LUNAS', E+'TITIPAN_TERIMA', E+'TITIPAN_KEMBALI', E+'POSISI_USAHA',
           E+'BIAYA_PENDUKUNG_DASAR', E+'DASAR_JASA'}
KOSONG_SEL = {E+'HARGA_BELI'}                                     # kosong berarti tanpa pembelian lembar, bukan nol
BUKA_RUMUS = {E+'NILAI_TOTAL', E+'INVESTASI_TOTAL'}               # kolom saldo awal dihitung dari komponennya
JUDUL = {'Investee': 'INVESTEE: LEMBAR, AKUISISI, PELEPASAN, HASIL, DAN NILAI TERCATAT', 'Hasil Investasi': 'JASA MANAJEMEN, PINJAMAN ANAK, DAN PENDAPATAN INVESTASI NETO'}
_d4 = '0.0000'
FORMAT = {E+'PORSI_LEPAS': '0.00%', E+'HARGA_BELI': '#,##0.00', E+'HARGA_JUAL': '#,##0.00', E+'HARGA_AKHIR': '#,##0.00', E+'DPS': '#,##0.00', E+'LEMBAR_AKHIR': '#,##0',
          E+'LEMBAR_BELI': '#,##0', E+'LEMBAR_JUAL': '#,##0', E+'PERSEN': '0.00%'}
_kosong = 'PORSI_LEPAS HARGA_BELI HARGA_JUAL HARGA_AKHIR DPS PERSEN KAP_DANA'.split()
_akhir = 'LEMBAR_AKHIR NILAI_SEBELUM_PNY NILAI_TOTAL INVESTASI_TOTAL'.split()
TOTAL = dict({E + x: '' for x in _kosong}, **{E + x: 'akhir' for x in _akhir})
TOTAL.update({E+'LEMBAR_BELI': 'jumlah', E+'LEMBAR_JUAL': 'jumlah', C+'LEMBAR': 'jumlah'})
LABEL = {
 E+'BIAYA_PENDUKUNG_DASAR': 'Biaya jasa pendukung investasi, dasar', E+'NILAI_TOTAL': 'Nilai tercatat per investee', E+'INVESTASI_TOTAL': 'Saldo investasi',
 E+'PDPT_INV_TOTAL': 'Pendapatan investasi neto', E+'BEBAN_BERSAMA': 'Beban pokok: SDM dan penyusutan unit investasi', E+'TITIPAN_SALDO': 'Utang pihak berelasi, titipan kas',
 'AWAL:'+E+'LEMBAR_AKHIR': 'Lembar dimiliki', 'AWAL:'+E+'NILAI_PNY': 'Nilai tercatat penyertaan', 'AWAL:'+E+'NILAI_NW': 'Nilai tercatat investasi nilai wajar',
 'AWAL:'+E+'PIUT_DIV': 'Piutang dividen', 'AWAL:'+E+'POKOK': 'Pinjaman kepada entitas anak', 'AWAL:'+E+'CKPN_SALDO': 'Cadangan kerugian kredit pinjaman anak',
 'AWAL:'+E+'TITIPAN_SALDO': 'Titipan kas entitas anak',
}
