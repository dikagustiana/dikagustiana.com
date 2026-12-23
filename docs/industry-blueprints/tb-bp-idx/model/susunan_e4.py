"""Susunan workbook, bagian ENGINE E4 (kohort biologis): untuk paket yang memakai E4 sebagai satu-satunya engine.

Isi: sheet Penjualan, Ternak, dan Operasi, isian engine di sheet Asumsi, baris engine untuk rangka tiga laporan, dan cek engine.
Tidak menyebut lapis khusus. Blok yang belum disusun: kanal transfer internal antar-engine, harga bahan valuta asing,
varians biaya kohort dan pembanding aktual (GL, kartu biaya, rekap performa). Cek rekonsiliasi (REKON) membandingkan baris
laporan dengan ekspor engine di registry, sehingga pembangkit berhenti atau cek menyala bila paket menghidupkan blok itu.
"""
from susunan_umum import A, C, B, R, SW
E = 'L2.E4.'

# ---------- baris engine untuk rangka tiga laporan (susunan_umum.rangka dan susunan_umum_tambah.lengkapi)
PENDAPATAN = [('PDPT', 'JUMLAH_c(L2.E4.PDPT_NETO[p,c])', 'Penjualan', 'p'), ('AFKIR', 'JUMLAH_h(L2.E4.PDPT_AFKIR[h])', 'Penjualan ekor culling', ''),
              ('INTERNAL', 'L1.0.NOL - L2.E4.IF_PDPT_INTERNAL', 'Penjualan ke engine lain', '')]
BEBAN_POKOK = [('HPP', 'L2.E4.HPP[p]', 'Beban pokok penjualan', 'p'), ('KEMATIAN', 'JUMLAH_h(L2.E4.KEMATIAN_RP[h])', 'Beban kematian dan culling ternak', ''),
               ('SUSUT', 'JUMLAH_p(L2.E4.SUSUT_RP[p])', 'Susut persediaan hasil', ''), ('IDLE', 'L2.E4.IDLE', 'Kapasitas menganggur', ''),
               ('VARIANS', 'L2.E4.VARIANS', 'Varians biaya kohort', ''), ('HPP_INTERNAL', 'L1.0.NOL - L2.E4.IF_PDPT_INTERNAL', 'Penjualan ke engine lain', '')]
PERSEDIAAN = [('N_BAHAN', 'JUMLAH_m(L2.E4.SALDO_BAHAN[m])', 'Persediaan pakan, obat, dan bahan'), ('N_HASIL', 'JUMLAH_p(L2.E4.SALDO_HASIL[p])', 'Persediaan hasil')]
BEBAN_JUAL_LAIN = [('JUAL_KHUSUS', 'JUMLAH_c(L2.E4.BEBAN_JUAL_LAIN[c])', 'Beban penjualan khusus')]
KEUANGAN_LAIN = []
ASET_LANCAR_LAIN = [('BIO_BIAYA', 'JUMLAH_h(L2.E4.BIO_BIAYA[h])', 'Aset biologis, biaya akumulasi'), ('BIO_NW', 'JUMLAH_h(L2.E4.ADJ_NW[h])', 'Penyesuaian nilai wajar aset biologis')]
LIAB_LAIN = [('PLASMA', 'L2.E4.UTANG_PLASMA', 'Utang kemitraan plasma')]
PL_LAIN = [('NW', 'JUMLAH_h(L2.E4.UBAH_NW[h])', 'Keuntungan (kerugian) nilai wajar aset biologis')]

BARIS = {
 # batas operasi
 C+'KAP': R('BULAT(MAKS(L2.E4.EKOR_HARI_S[s] - L2.E4.KAP_EKOR_HARI[s], L1.0.NOL))', 'Ekor-hari di atas kapasitas kandang', 's', tipe='CEK', satuan='ekor-hari'),
 # hitungan
 C+'BAHAN': R('BULAT(ABS(L2.E4.SALDO_BAHAN[m] - L2.E4.STOK_UNIT[m] * L2.E4.HARGA_RATA[m]))', 'Cek persediaan bahan', 'm', tipe='CEK'),
 C+'HASIL': R('BULAT(ABS(L2.E4.SALDO_HASIL[p] - L2.E4.STOK_KG[p] * L2.E4.HPP_KG[p]))', 'Cek persediaan hasil', 'p', tipe='CEK'),
 C+'POP': R('BULAT(ABS(L2.E4.POP[h] - AWAL(L2.E4.POP[h]) - L2.E4.MASUK[h] + L2.E4.MATI[h] + L2.E4.CULL[h] + L2.E4.PANEN[h]))', 'Cek mutasi populasi', 'h', tipe='CEK', satuan='ekor'),
 C+'OVH': R('BULAT(ABS(JUMLAH_g(L2.E4.POOL_NILAI[g]) + L2.E4.POOL_GERAK_TOTAL - JUMLAH_h(L2.E4.OVH_H[h]) - L2.E4.IDLE))', 'Cek alokasi overhead', tipe='CEK'),
 C+'UPAH': R('BULAT(ABS(JUMLAH_h(L2.E4.UPAH_H[h]) - L1.9.BIAYA_SDM[k=LANGSUNG]))', 'Cek upah langsung', tipe='CEK'),
 C+'BAURAN': R('BULAT(ABS(JUMLAH_h(L2.E4.BIAYA_HASIL[h] + L2.E4.BIAYA_PANEN_T[h]) - JUMLAH_p(L2.E4.BIAYA_MASUK_P[p])))', 'Cek bauran menutup seluruh biaya', tipe='CEK'),
 C+'REKON_PDPT': R('BULAT(ABS(L1.15.PENDAPATAN - JUMLAH_c(L2.E4.IF_PDPT_NETO[c]) - L2.E4.IF_PDPT_SAMPINGAN + L2.E4.IF_PDPT_INTERNAL))', 'Cek pendapatan laporan = ekspor engine', tipe='CEK'),
 C+'REKON_HPP': R('BULAT(ABS(L1.15.HPP - L2.E4.IF_HPP + L2.E4.IF_PDPT_INTERNAL))', 'Cek beban pokok laporan = ekspor engine', tipe='CEK'),
 C+'REKON_SEDIA': R('BULAT(ABS(L1.90.N_BAHAN + L1.90.N_HASIL - L2.E4.IF_SALDO_PERSEDIAAN))', 'Cek persediaan laporan = ekspor engine', tipe='CEK'),
 C+'REKON_ASET': R('BULAT(ABS(L1.90.N_BIO_BIAYA + L1.90.N_BIO_NW - L2.E4.IF_ASET_OPS_LAIN))', 'Cek aset biologis = ekspor engine', tipe='CEK'),
 C+'REKON_LIAB': R('BULAT(ABS(L1.90.N_PLASMA - L2.E4.IF_LIAB_OPS_LAIN))', 'Cek liabilitas operasi lain = ekspor engine', tipe='CEK'),
 C+'REKON_LAIN': R('BULAT(ABS(L1.90.NW - L2.E4.IF_PL_LAIN))', 'Cek laba rugi lain = ekspor engine', tipe='CEK'),
}
POOL_DASAR = 'LISTRIK PEML_KDG SANITASI RT_FARM LAB_KESEHATAN ASURANSI_TERNAK'.split()
POOL_GERAK = ['LISTRIK', 'SANITASI']                              # pool bertarif per ekor-hari (tambal_gerak.py)
TARIF_POOL = [E + 'POOL_' + x + '_TARIF' for x in POOL_GERAK]

BLOK = {
 'Asumsi': [
  ('PENJUALAN DAN PERSEDIAAN HASIL', [E+'PORSI_KANAL', E+'HARGA', E+'DISKON_PCT', E+'KLAIM_PCT', E+'RETUR_PCT', E+'BEBAN_JUAL_LAIN', E+'DIO_STOK', E+'SUSUT_PCT', E+'SUSUT_PROSES',
                                      E+'BAURAN_HASIL', E+'BAURAN_PANEN', E+'PORSI_AFKIR_JUAL', E+'HARGA_AFKIR']),
  ('POPULASI, PERTUMBUHAN, DAN HASIL', [E+'MASUK', E+'MATI_TIBA_PCT', E+'MORT_PCT', E+'CULL_PCT', E+'PORSI_PANEN', E+'PORSI_BULAN', E+'UMUR_MASUK', E+'BOBOT_MASUK', E+'ADG',
                                        E+'PORSI_PRODUKTIF', E+'HASIL_EKOR_HARI', E+'BERAT_HASIL', E+'UMUR_AFKIR', E+'PORSI_KAPITAL', E+'HARGA_MASUK']),
  ('KANDANG DAN JAM ORANG', [E+'KANDANG_H', E+'JML_KANDANG', E+'KAP_EKOR', E+'HARI_KOSONG', E+'LUAS_H', E+'KAP_NORMAL', E+'ORANG_PER_KANDANG', E+'JAM_ORANG_HARI', E+'JAM_ORANG_EKOR_HARI',
                             E+'HC_HARIAN']),
  ('PAKAN, OBAT, DAN BAHAN', [E+'KONS_EKOR_HARI', E+'DOSIS_MASUK', E+'SELISIH_PAKAI', E+'TANDA_PAKAN', E+'HARGA_LOKAL', E+'DIO_BAHAN']),
  ('NILAI WAJAR DAN KEMITRAAN', [E+'HARGA_WAJAR', E+'BIAYA_JUAL_NW', E+'PORSI_NW', E+'TARIF_PLASMA', E+'HARI_BAYAR_PLASMA']),
  ('OVERHEAD PETERNAKAN, BAGIAN DASAR PER BULAN', [E + 'POOL_' + x + '_DASAR' for x in POOL_DASAR] + [E+'POOL_VAR_PCT']),
  ('OVERHEAD PETERNAKAN MENGIKUTI EKOR-HARI', TARIF_POOL),
 ],
 'Penjualan': [
  ('KALENDER DAN INDEKS', ['L1.1.HARI_KAL', 'L1.1.HARI_KERJA', 'L1.1.IDX_INFL', 'L1.1.IDX_UPAH']),
  ('PERSEDIAAN HASIL DALAM KG', [E+'PROD_KG_P', E+'STOK_TARGET_P', E+'SUSUT_KG', B(E+'JUAL_P', tebal=1), B(E+'STOK_KG', tebal=1)]),
  ('VOLUME', [E+'VOL_JUAL_BP']),
  ('PENDAPATAN', [E+'HARGA_BP', E+'PDPT_KOTOR', E+'DISKON', E+'KLAIM', E+'RETUR', B(E+'PDPT_NETO', tebal=1), E+'HARGA_NETO']),
  ('PENJUALAN EKOR CULLING', [E+'PDPT_AFKIR']),
 ],
 'Ternak': [
  ('POPULASI', [E+'MASUK_BERSIH', E+'TERSEDIA', E+'MATI', E+'CULL', E+'SISA_HIDUP', E+'PANEN', B(E+'POP', tebal=1), E+'MASUK_KUM', E+'KELUAR_KUM', E+'DEPLESI_KUM']),
  ('EKOR-HARI', [B(E+'EKOR_HARI', tebal=1), E+'EKOR_HARI_PROD']),
  ('UMUR DAN BOBOT', [E+'UMUR', E+'BOBOT', E+'KG_HIDUP', E+'KG_MASUK', E+'PANEN_KG', E+'PERTAMBAHAN_KG']),
  ('HASIL BERULANG DAN KELUARAN', [E+'HASIL_UNIT', E+'HASIL_KG', E+'HASIL_KG_KUM', B(E+'KG_OUT', tebal=1)]),
  ('KAPASITAS KANDANG', [E+'KAP_EKOR_HARI', E+'EKOR_HARI_S', E+'UTILISASI', B(E+'UTIL_RATA', tebal=1)]),
  ('JAM ORANG', [E+'HC_KANDANG', E+'JAM_ORANG_H', E+'JAM_ORANG_S', E+'JAM_ORANG_TERSEDIA', B(E+'JAM_KURANG', tebal=1)]),
 ],
 'Operasi': [
  ('PEMAKAIAN BAHAN', [E+'PAKAI_STD', E+'PAKAI', E+'PAKAI_M']),
  ('MUTASI BAHAN', [E+'HARGA_BAHAN', E+'STOK_TARGET', E+'BELI_UNIT', E+'STOK_UNIT', E+'BELI_RP', E+'HARGA_RATA', E+'PAKAI_RP', B(E+'SALDO_BAHAN', tebal=1), E+'BIAYA_BAHAN']),
  ('UPAH LANGSUNG', [E+'UPAH_VARIABEL', E+'UPAH_H']),
  ('OVERHEAD PETERNAKAN', [E+'POOL_NILAI'] + [E + 'POOL_' + x + '_GERAK' for x in POOL_GERAK] + [B(E+'POOL_GERAK_TOTAL', tebal=1), E+'POOL_TUNAI', E+'POOL_VAR', E+'POOL_TETAP', E+'FAKTOR_SERAP',
                            E+'TETAP_DISERAP', E+'IDLE', E+'DRIVER_KOHORT', E+'ALOKASI', E+'OVH_GERAK', B(E+'OVH_H', tebal=1)]),
  ('BIAYA KOHORT', [E+'BELI_MASUK', E+'PAKAI_RP_H', E+'BIAYA_KONVERSI', B(E+'BIAYA_KOTOR', tebal=1), E+'VARIANS_H', E+'BIAYA_PERIODE', E+'KAPITAL', E+'BIAYA_LANGSUNG']),
  ('ASET BIOLOGIS, BIAYA AKUMULASI', [E+'BIAYA_SUMBER', E+'BIAYA_EKOR', E+'KEMATIAN_RP', E+'PANEN_RP', E+'SISA_HARI_PRODUKSI', E+'AMORT_PCT', E+'AMORT', B(E+'BIO_BIAYA', tebal=1)]),
  ('ASET BIOLOGIS, NILAI WAJAR', [E+'NW_UKUR', E+'ADJ_TARGET', E+'RASIO_PANEN', E+'ADJ_LEPAS', E+'UBAH_NW', B(E+'ADJ_NW', tebal=1), B(E+'BIO_TOTAL', tebal=1), E+'NW', E+'BIO_BELUM', E+'BIO_HASIL']),
  ('KEMITRAAN PLASMA', [E+'BIAYA_PLASMA', B(E+'UTANG_PLASMA', tebal=1)]),
  ('PERSEDIAAN HASIL', [E+'BIAYA_HASIL', E+'BIAYA_PANEN_T', E+'PROD_KG', E+'BIAYA_MASUK', E+'BIAYA_MASUK_P', E+'HPP_KG', B(E+'HPP', tebal=1), E+'SUSUT_RP', B(E+'SALDO_HASIL', tebal=1)]),
  ('KONVERSI PAKAN', [E+'PAKAI_PAKAN', E+'FCR']),
 ],
}
SISIP = [
 ('Asumsi', 'SDM', 'L1.9.TARIF_JAM_HARIAN', [E+'TARIF_UPAH_EKOR']),
 ('Asumsi', 'SALDO AWAL', 'AWAL:L1.14.CKPN_SALDO', SW(E+'STOK_UNIT', E+'SALDO_BAHAN', E+'STOK_KG', E+'SALDO_HASIL', E+'POP', E+'MASUK_KUM', E+'KELUAR_KUM', E+'UMUR', E+'BOBOT', E+'KG_HIDUP',
                                                     E+'HASIL_KG_KUM', E+'BIO_BIAYA', E+'ADJ_NW')),
 ('Asumsi', 'SALDO AWAL', 'AWAL:L1.12.AKRUAL', SW(E+'UTANG_PLASMA')),
 ('Unit Economics', 'BIAYA VARIABEL DAN TITIK IMPAS', '^', [E+'OVH_VAR_H', E+'HPP_VAR_RASIO', E+'HPP_VAR']),
 ('Cek', 'BATAS OPERASI', '^', [C+'KAP']),
 ('Cek', 'HITUNGAN', '^', [C + x for x in 'BAHAN HASIL POP OVH UPAH BAURAN REKON_PDPT REKON_HPP REKON_SEDIA REKON_ASET REKON_LIAB REKON_LAIN'.split()]),
]
URUT_SHEET = ['Asumsi', 'Penjualan', 'Ternak', 'Operasi', 'SDM dan Beban', 'Aset dan Utang', 'MK dan Pajak', 'Laba Rugi', 'Neraca', 'Arus Kas', 'Unit Economics', 'Cek']
URUT_BLOK = {'Asumsi': ['SKENARIO', 'KALENDER DAN INDEKS', 'POPULASI, PERTUMBUHAN, DAN HASIL', 'KANDANG DAN JAM ORANG', 'PAKAN, OBAT, DAN BAHAN', 'PENJUALAN DAN PERSEDIAAN HASIL',
                        'NILAI WAJAR DAN KEMITRAAN', 'OVERHEAD PETERNAKAN, BAGIAN DASAR PER BULAN', 'OVERHEAD PETERNAKAN MENGIKUTI EKOR-HARI', 'SDM', 'BEBAN JUAL DAN UMUM',
                        'ASET TETAP DAN SEWA', 'PENDANAAN', 'MODAL KERJA', 'PAJAK', 'SALDO AWAL']}

SATUKAN = {E+'PORSI_BERSAMA': 1}                                  # paket satu engine: seluruh biaya bersama milik engine ini
LEBUR = {E + 'POOL_' + x for x in POOL_GERAK}
HIDUP = set(TARIF_POOL)
BULANAN = {E+'HARGA_LOKAL', E+'BEBAN_JUAL_LAIN', E+'PORSI_BULAN', E+'KAP_NORMAL', E+'HARGA_AFKIR', E+'HARGA_WAJAR', E+'TARIF_PLASMA'} | set(TARIF_POOL)
JUDUL = {'Penjualan': 'PERSEDIAAN HASIL DAN PENJUALAN', 'Ternak': 'POPULASI, PERTUMBUHAN, DAN KANDANG', 'Operasi': 'PAKAN, OVERHEAD, ASET BIOLOGIS, DAN BEBAN POKOK'}
FORMAT = {E+'HARGA_RATA': '#,##0.00', E+'HPP_KG': '#,##0.00', E+'BIAYA_EKOR': '#,##0', E+'UMUR': '#,##0', E+'BOBOT': '#,##0.00', E+'MASUK_BERSIH': '#,##0.00', E+'TERSEDIA': '#,##0.00',
          E+'MATI': '#,##0.00', E+'CULL': '#,##0.00', E+'SISA_HIDUP': '#,##0.00', E+'PANEN': '#,##0.00', E+'POP': '#,##0.00', E+'KELUAR_KUM': '#,##0.00', E+'MASUK_KUM': '#,##0.00',
          E+'JAM_ORANG_EKOR_HARI': '0.0000', E+'FCR': '0.00', E+'SISA_HARI_PRODUKSI': '#,##0', E+'HARGA_NETO': '#,##0.00', E+'HARGA_BAHAN': '#,##0.00', E+'HC_KANDANG': '0.0'}
_jumlah = 'MASUK MASUK_BERSIH MATI CULL PANEN EKOR_HARI EKOR_HARI_PROD KG_MASUK PANEN_KG PERTAMBAHAN_KG HASIL_UNIT HASIL_KG KG_OUT KAP_EKOR_HARI EKOR_HARI_S JAM_ORANG_H JAM_ORANG_S JAM_ORANG_TERSEDIA ' \
          'JAM_KURANG PAKAI_STD PAKAI PAKAI_M BELI_UNIT PROD_KG PROD_KG_P SUSUT_KG JUAL_P VOL_JUAL_BP PAKAI_PAKAN'.split()
_akhir = 'POP MASUK_KUM KELUAR_KUM DEPLESI_KUM UMUR BOBOT KG_HIDUP HASIL_KG_KUM STOK_UNIT STOK_KG'.split()
_kosong = 'TERSEDIA SISA_HIDUP UTILISASI UTIL_RATA HC_KANDANG STOK_TARGET STOK_TARGET_P HARGA_BAHAN HARGA_RATA HPP_KG BIAYA_EKOR SISA_HARI_PRODUKSI AMORT_PCT RASIO_PANEN FAKTOR_SERAP ' \
          'HARGA_BP HARGA_NETO DRIVER_KOHORT FCR HPP_VAR_RASIO HARGA_LOKAL HARGA_AFKIR HARGA_WAJAR TARIF_PLASMA PORSI_BULAN NW_UKUR ADJ_TARGET NW BIO_TOTAL BIO_BELUM BIO_HASIL'.split()
TOTAL = dict({E + x: 'jumlah' for x in _jumlah}, **{E + x: 'akhir' for x in _akhir}, **{E + x: '' for x in _kosong})
TOTAL.update({C+'KAP': 'jumlah'})
LABEL = {
 E+'POOL_LISTRIK_TARIF': 'Listrik dan air kandang per ekor-hari', E+'POOL_SANITASI_TARIF': 'Sanitasi, biosekuriti, dan limbah per ekor-hari',
 E+'POOL_NILAI': 'Nilai pool, bagian dasar', E+'POOL_GERAK_TOTAL': 'Jumlah overhead mengikuti ekor-hari', E+'OVH_GERAK': 'Overhead mengikuti ekor-hari per kohort',
 E+'POOL_LISTRIK_GERAK': 'Listrik dan air kandang, mengikuti ekor-hari', E+'POOL_SANITASI_GERAK': 'Sanitasi, biosekuriti, dan limbah, mengikuti ekor-hari',
 E+'HARGA_LOKAL': 'Harga beli bahan', E+'DRIVER_KOHORT': 'Basis alokasi per kohort',
 'AWAL:'+E+'STOK_UNIT': 'Stok bahan', 'AWAL:'+E+'STOK_KG': 'Stok hasil (kg)', 'AWAL:'+E+'POP': 'Populasi', 'AWAL:'+E+'UMUR': 'Umur kohort', 'AWAL:'+E+'BOBOT': 'Bobot rata-rata per ekor',
 'AWAL:'+E+'KG_HIDUP': 'Bobot hidup populasi', 'AWAL:'+E+'MASUK_KUM': 'Ekor masuk kumulatif',
}
