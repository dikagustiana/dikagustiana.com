"""Susunan workbook PRD-07 (peternakan ruminansia rekaan: penggemukan sapi, sapi perah, kambing dan domba): lapis khusus dan
skenario, di atas lapis umum dan engine E4.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e4.py.
Skenario: back test tiga bulan `backtest/PRD-07/masukan`, yang punya kunci hitung tangan.
Pos memo lapis khusus yang galat di mesin (biaya bakalan per kg masuk, konversi pakan bahan kering: pembagi nol) tidak ditampilkan.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e4 as E4
from susunan_umum import A, B, R, T
from datetime import date

ENTITAS = 'PETERNAKAN RUMINANSIA REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.PRD07.'
E = 'L2.E4.'

SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'POPULASI, PERTUMBUHAN, DAN HASIL', '^', [K+'EKOR_MASUK', K+'BOBOT_KIRIM', K+'SUSUT_PERJALANAN', K+'BOBOT_TIBA', K+'UMUR_MASUK_HARI', K+'HARGA_BAKALAN_KG',
                                                     K+'HARGA_BAKALAN_EKOR', K+'MORT_BULANAN', K+'CULL_SAKIT', K+'PORSI_JUAL']),
 ('Asumsi', 'POPULASI, PERTUMBUHAN, DAN HASIL', E+'UMUR_MASUK', [K+'ADG_KG', K+'PORSI_LAKTASI', K+'LITER_EKOR_LAKTASI', K+'BERAT_LITER', K+'UMUR_AFKIR_INDUK', K+'PORSI_KAPITAL_FASE']),
 ('Asumsi', 'KANDANG DAN JAM ORANG', '^', [K+'PEN_KELOMPOK', K+'JML_PEN', K+'KAP_PEN', K+'HARI_KOSONG_PEN', K+'LUAS_PEN_KELOMPOK', K+'JAM_ORANG_EKOR_HARI_L3']),
 ('Asumsi', 'PAKAN, OBAT, DAN BAHAN', '^', [K+'BK_EKOR_HARI', K+'PORSI_RANSUM', K+'FAKTOR_SEGAR', K+'OBAT_EKOR_HARI', K+'KONS_BAHAN', K+'DOSIS_KARANTINA']),
 ('Asumsi', 'PENJUALAN DAN PERSEDIAAN HASIL', '^', [K+'HARGA_KG_TERNAK', K+'HARGA_LITER_MUTU', K+'HARGA_JUAL']),
 ('Asumsi', 'PENJUALAN DAN PERSEDIAAN HASIL', E+'SUSUT_PCT', [K+'PERSEN_KARKAS', K+'SUSUT_POTONG', K+'BAURAN_MUTU', K+'BAURAN_JUAL']),
 ('Asumsi', 'SDM', E+'TARIF_UPAH_EKOR', [K+'UPAH_EKOR_HARI_TARIF']),
]
SISIP_BLOK = [
 ('Unit Economics', '^', ('PER KELOMPOK TERNAK', [K+'BOBOT_JUAL', K+'HARI_PELIHARA', K+'NILAI_JUAL_EKOR', K+'BIAYA_EKOR_HIDUP', B(K+'MARGIN_EKOR', tebal=1), K+'BIAYA_KG_JUAL', K+'BIAYA_KG_HIDUP',
                                                 K+'BIAYA_PAKAN_EKOR', K+'BIAYA_PAKAN_EKOR_HARI', K+'BIAYA_RANSUM_KG_BK', K+'UPAH_PER_EKOR_HARI', K+'OVH_PER_EKOR_HARI', K+'UPAH_OVH_EKOR',
                                                 K+'UTIL_PEN'])),
 ('Unit Economics', 'PER KELOMPOK TERNAK', ('SUSU DAN RINGKASAN', [K+'BIAYA_PER_LITER', K+'PENDAPATAN_TERNAK_SUSU', K+'HPP_TERNAK', K+'BEBAN_KEMATIAN', K+'ASET_BIOLOGIS',
                                                                  K+'PERSEDIAAN_PAKAN_OBAT', K+'PERSEDIAAN_SUSU'])),
]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = set()
SARING = {}
HIDUP = {K+'PEN_KELOMPOK', K+'EKOR_MASUK'}
BULANAN = {K+'PEN_KELOMPOK', K+'EKOR_MASUK', K+'PORSI_JUAL'}
_rumus = 'BOBOT_JUAL HARI_PELIHARA NILAI_JUAL_EKOR BIAYA_EKOR_HIDUP MARGIN_EKOR BIAYA_KG_JUAL BIAYA_KG_HIDUP BIAYA_PAKAN_EKOR BIAYA_PAKAN_EKOR_HARI BIAYA_RANSUM_KG_BK ' \
         'UPAH_PER_EKOR_HARI OVH_PER_EKOR_HARI UPAH_OVH_EKOR UTIL_PEN BIAYA_PER_LITER BOBOT_TIBA HARGA_BAKALAN_EKOR KONS_BAHAN HARGA_JUAL SUSUT_POTONG PORSI_JUAL'.split()
TOTAL = {K + x: '' for x in _rumus}
TOTAL.update({K + x: 'akhir' for x in 'ASET_BIOLOGIS PERSEDIAAN_PAKAN_OBAT PERSEDIAAN_SUSU'.split()})
TOTAL.update({K+'EKOR_MASUK': 'jumlah'})
FORMAT = {K+'HARI_PELIHARA': '#,##0', K+'BOBOT_JUAL': '#,##0.00', K+'BOBOT_TIBA': '#,##0.00', K+'BIAYA_PER_LITER': '#,##0.00', K+'BIAYA_KG_JUAL': '#,##0.00', K+'BIAYA_KG_HIDUP': '#,##0.00',
          K+'KONS_BAHAN': '0.0000', K+'BK_EKOR_HARI': '0.00', K+'OBAT_EKOR_HARI': '0.0000', K+'FAKTOR_SEGAR': '0.00', K+'BERAT_LITER': '0.000', K+'LITER_EKOR_LAKTASI': '0.0',
          K+'JAM_ORANG_EKOR_HARI_L3': '0.0000', K+'DOSIS_KARANTINA': '0.00', K+'HARGA_JUAL': '#,##0.00', K+'ADG_KG': '0.00'}
LABEL = {K+'PEN_KELOMPOK': 'Pen tempat kelompok (teks, per bulan)'}
CATATAN = [
 'Data rekaan. Angka sama dengan back test PRD-07 yang punya kunci hitung tangan.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Pen tempat kelompok diisi nama pen persis seperti di daftar pen, per bulan. Ekor-hari dan jam orang pen dijumlah dari kelompok yang ditempatkan di pen itu pada bulan itu.',
 'Bulan dengan ekor masuk: umur dan bobot seluruh kelompok memakai angka ekor masuk, tidak dirata-ratakan dengan populasi lama.',
 'Aset biologis diukur dengan biaya akumulasi; porsi bernilai wajar disesuaikan ke nilai wajar dikurangi biaya menjual. Keuntungan nilai wajar disajikan di pendapatan lain.',
 'Ternak dipanen pindah ke persediaan hasil pada biaya per ekor ditambah penyesuaian nilai wajar dan biaya kemitraan. Kematian dan culling langsung menjadi beban pokok.',
 'Listrik dan air serta sanitasi kandang punya bagian yang mengikuti ekor-hari. Bagian dasar overhead tetap jumlah per bulan.',
 'Pajak lebih bayar Februari bertanda negatif di liabilitas modal kerja (rumus lapis umum); kunci menyajikannya sebagai aset. Keputusan pemilik, lihat SELISIH.md.',
 'Biaya bakalan per kg masuk dan konversi pakan bahan kering tidak ditampilkan: pembaginya nol pada kelompok tanpa ekor masuk atau tanpa pertambahan bobot.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_rangka = dict(zip(('BARIS', 'BLOK'), UT.lengkapi(*U.rangka(E4.PENDAPATAN, E4.BEBAN_POKOK, E4.PERSEDIAAN, E4.BEBAN_JUAL_LAIN), E4.KEUANGAN_LAIN, E4.ASET_LANCAR_LAIN, E4.LIAB_LAIN,
                                                  pl_lain=E4.PL_LAIN)))
_khusus = dict(SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, LEBUR=LEBUR, SARING=SARING, HIDUP=HIDUP, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(U.gabung(U, _rangka, UT, E4, _khusus))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    U.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket PRD-07 fase 6, mesin hitung berdimensi')
