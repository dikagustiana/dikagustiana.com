"""Susunan workbook PRD-06 (peternakan ayam terpadu rekaan: layer petelur, pullet pengganti, broiler mandiri dan kemitraan):
lapis khusus dan skenario, di atas lapis umum dan engine E4.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e4.py
(dipakai apa adanya). Skenario: data REKAAN tiga bulan `backtest/PRD-06/masukan` (skenario_prd06/tulis_masukan.py).
Paket ini TIDAK punya kunci hitung tangan; buktinya workbook lawan mesin dan uji ubah asumsi (uji_prd06.sh, uji_ubah_prd06.py).
Pos memo lapis khusus yang galat di mesin (pembagi nol: FCR telur, FCR hidup, indeks performa, biaya per kg keluaran) tidak ditampilkan.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e4 as E4
from susunan_umum import A, B, R, T
from datetime import date

ENTITAS = 'PETERNAKAN AYAM TERPADU REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.PRD06.'
E = 'L2.E4.'

SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'POPULASI, PERTUMBUHAN, DAN HASIL', '^', [K+'EKOR_DITERIMA', K+'MATI_TIBA', K+'BOBOT_DOC_G', K+'BOBOT_DOC', K+'UMUR_MASUK_HARI', K+'HARGA_DOC',
                                                     K+'MORT_BULANAN', K+'CULL_BULANAN', K+'PORSI_PANEN_AFKIR']),
 ('Asumsi', 'POPULASI, PERTUMBUHAN, DAN HASIL', E+'UMUR_MASUK', [K+'ADG_G', K+'ADG_KG', K+'FASE_PRODUKSI', K+'HDP', K+'HDP_STD', K+'BERAT_TELUR_G', K+'BERAT_TELUR',
                                                               K+'UMUR_AFKIR_HARI', K+'PORSI_KAPITAL_FASE']),
 ('Asumsi', 'KANDANG DAN JAM ORANG', '^', [K+'KANDANG_FLOK', K+'JML_KANDANG', K+'KAP_KANDANG', K+'HARI_KOSONG_KDG', K+'LUAS_KANDANG_FLOK', K+'JAM_ORANG_EKOR_HARI_L3']),
 ('Asumsi', 'PAKAN, OBAT, DAN BAHAN', '^', [K+'PAKAN_G_EKOR_HARI', K+'OVK_EKOR_HARI', K+'KONS_BAHAN', K+'DOSIS_VAKSIN_MASUK']),
 ('Asumsi', 'PENJUALAN DAN PERSEDIAAN HASIL', '^', [K+'HARGA_GRADE', K+'BAURAN_GRADE', K+'BAURAN_PANEN_PRODUK', K+'UMUR_STOK_HARI', K+'SUSUT_STOK_PCT']),
 ('Asumsi', 'NILAI WAJAR DAN KEMITRAAN', '^', [K+'TARIF_PLASMA_KG', K+'HARI_BAYAR_PLASMA']),
 ('Asumsi', 'SDM', E+'TARIF_UPAH_EKOR', [K+'UPAH_EKOR_HARI_TARIF']),
 ('Cek', 'BATAS OPERASI', None, [K+'CEK_HDP_STD']),
]
SISIP_BLOK = [
 ('Unit Economics', '^', ('PER FLOK', [K+'BOBOT_PANEN', K+'DEPLESI_KOHORT', K+'KG_PER_EKOR', K+'SELISIH_HDP', K+'BIAYA_EKOR_HIDUP', K+'NILAI_AFKIR_EKOR',
                                      K+'UPAH_PER_EKOR_HARI', K+'OVH_PER_EKOR_HARI', K+'UTIL_KANDANG'])),
 ('Unit Economics', 'PER FLOK', ('PER PRODUK DAN RINGKASAN', [K+'HARGA_RATA_KG', K+'BIAYA_KG_PRODUK', B(K+'MARGIN_KG', tebal=1), K+'PENDAPATAN_TELUR_AYAM', K+'HPP_TOTAL',
                                                             K+'BEBAN_SUSUT_TELUR', K+'BEBAN_KEMITRAAN', K+'ASET_BIOLOGIS', K+'PERSEDIAAN_PAKAN_OVK', K+'PERSEDIAAN_TELUR'])),
]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = set()
SARING = {}
HIDUP = {K+'KANDANG_FLOK', K+'EKOR_DITERIMA', K+'UPAH_EKOR_HARI_TARIF'}
BULANAN = {K+'KANDANG_FLOK', K+'EKOR_DITERIMA', K+'HARGA_DOC', K+'PORSI_PANEN_AFKIR', K+'PORSI_KAPITAL_FASE', K+'FASE_PRODUKSI', K+'HDP', K+'HDP_STD',
           K+'PAKAN_G_EKOR_HARI', K+'HARGA_GRADE'}
_rumus = 'BOBOT_PANEN DEPLESI_KOHORT KG_PER_EKOR BIAYA_EKOR_HIDUP NILAI_AFKIR_EKOR UPAH_PER_EKOR_HARI OVH_PER_EKOR_HARI UTIL_KANDANG HARGA_RATA_KG BIAYA_KG_PRODUK ' \
         'MARGIN_KG BOBOT_DOC ADG_KG KONS_BAHAN BERAT_TELUR'.split()
TOTAL = {K + x: '' for x in _rumus}
TOTAL.update({K + x: 'akhir' for x in 'ASET_BIOLOGIS PERSEDIAAN_PAKAN_OVK PERSEDIAAN_TELUR'.split()})
TOTAL.update({K + x: 'jumlah' for x in 'EKOR_DITERIMA SELISIH_HDP PENDAPATAN_TELUR_AYAM HPP_TOTAL BEBAN_SUSUT_TELUR BEBAN_KEMITRAAN'.split()})
TOTAL.update({K+'CEK_HDP_STD': ''})
FORMAT = {K+'BOBOT_PANEN': '#,##0.000', K+'BOBOT_DOC': '0.000', K+'ADG_KG': '0.000', K+'BERAT_TELUR': '0.000', K+'KONS_BAHAN': '0.0000', K+'OVK_EKOR_HARI': '0.0000',
          K+'JAM_ORANG_EKOR_HARI_L3': '0.0000', K+'KG_PER_EKOR': '#,##0.00', K+'BIAYA_EKOR_HIDUP': '#,##0', K+'NILAI_AFKIR_EKOR': '#,##0', K+'UPAH_PER_EKOR_HARI': '#,##0.00',
          K+'OVH_PER_EKOR_HARI': '#,##0.00', K+'HARGA_RATA_KG': '#,##0', K+'BIAYA_KG_PRODUK': '#,##0', K+'MARGIN_KG': '#,##0', K+'SELISIH_HDP': '#,##0',
          K+'DOSIS_VAKSIN_MASUK': '0.00', K+'CEK_HDP_STD': '0.000'}
LABEL = {K+'KANDANG_FLOK': 'Kandang tempat flok (teks, per bulan; kosong = kandang plasma)'}
CATATAN = [
 'Data REKAAN. Paket ini tidak punya kunci hitung tangan; angka dibuktikan sama dengan mesin hitung dan lolos uji ubah asumsi.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Empat flok: layer berjalan (berproduksi, diafkir bertahap), layer pengganti (pullet, mulai bertelur Februari, pindah ke kandang layer Maret), broiler mandiri, dan broiler kemitraan.',
 'Kandang tempat flok diisi nama kandang persis seperti di daftar kandang, per bulan. Flok kemitraan dipelihara di kandang plasma, jadi kandangnya kosong dan tidak ikut utilisasi.',
 'Bulan dengan ekor masuk: umur dan bobot seluruh flok memakai angka ekor masuk, tidak dirata-ratakan dengan populasi lama.',
 'Biaya flok layer pengganti dikapitalisasi menurut fase; layer berjalan tidak mengkapitalisasi biaya dan aset biologisnya diamortisasi sampai umur afkir.',
 'Broiler mandiri separuhnya diukur pada nilai wajar dikurangi biaya menjual; keuntungan atau kerugian nilai wajar disajikan di pendapatan lain.',
 'Telur dan ayam hidup dibebaskan PPN: porsi penjualan kena PPN dan porsi PPN masukan dapat dikreditkan diisi nol. PPN keluaran tetap timbul atas penjualan ekor culling (rumus lapis umum).',
 'Listrik dan air serta sanitasi kandang punya bagian yang mengikuti ekor-hari. Bagian dasar overhead tetap jumlah per bulan; sanitasi Februari tanpa bagian mengikuti ekor-hari.',
 'FCR telur, FCR hidup, indeks performa, dan biaya per kg keluaran per flok tidak ditampilkan: pembaginya nol pada flok tanpa telur, tanpa pertambahan bobot, atau tanpa keluaran.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_rangka = dict(zip(('BARIS', 'BLOK'), UT.lengkapi(*U.rangka(E4.PENDAPATAN, E4.BEBAN_POKOK, E4.PERSEDIAAN, E4.BEBAN_JUAL_LAIN), E4.KEUANGAN_LAIN, E4.ASET_LANCAR_LAIN, E4.LIAB_LAIN,
                                                  pl_lain=E4.PL_LAIN)))
_khusus = dict(SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, LEBUR=LEBUR, SARING=SARING, HIDUP=HIDUP, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(U.gabung(U, _rangka, UT, E4, _khusus))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    U.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket PRD-06 fase 6, mesin hitung berdimensi')
