"""Susunan workbook PRD-01 (pengolahan umbi rekaan): lapis khusus dan skenario, di atas lapis umum dan engine E3.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py, engine di susunan_e3.py.
Skenario: back test tiga bulan `backtest/PRD-01/masukan`, yang punya kunci hitung tangan.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_e3 as E3
from susunan_umum import A, B, R, T
from datetime import date

ENTITAS = 'PABRIK PENGOLAHAN UMBI REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.PRD01.'
E = 'L2.E3.'

SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'PENJUALAN', E+'HARGA', [K+'HARGA_GRADE_ATAS', K+'HARGA_GRADE_BAWAH', K+'PORSI_GRADE_ATAS']),
 ('Asumsi', 'KAPASITAS DAN JAM', E+'HENTI_PCT', [K+'HENTI_TAHAP', K+'KAP_NORMAL_L3']),
 ('Asumsi', 'KAPASITAS DAN JAM', E+'JAM_MESIN_UNIT', [K+'JAM_PERSIAPAN', K+'JAM_PROSES', K+'JAM_ORANG_TAHAP']),
 ('Asumsi', 'RENDEMEN DAN PRODUK IKUTAN', '^', [K+'REND_PERSIAPAN', K+'KADAR_ZAT', K+'LOSS_STANDAR', K+'SUSUT_KERING', K+'REND_KEMAS', K+'KOEF_LIMBAH', K+'KOEF_AMPAS', K+'HARGA_IKUTAN_L3', K+'BIAYA_OLAH_IKUTAN']),
 ('Asumsi', 'PEMAKAIAN BAHAN DAN ENERGI', '^', [K+'RESEP_UTAMA', K+'KEMASAN_KG', K+'PROSES_ULANG']),
 ('Asumsi', 'PEMAKAIAN BAHAN DAN ENERGI', E+'ENERGI_UNIT', [K+'LISTRIK_KG', K+'GAS_KG', K+'BIOMASSA_KG']),
 ('Asumsi', 'HARGA BAHAN DAN ENERGI', '^', [K+'HARGA_KIRIMAN', K+'REFAKSI']),
 ('Asumsi', 'HARGA BAHAN DAN ENERGI', E+'HARGA_ENERGI', [K+'HARGA_ENERGI_L3']),
 ('Penjualan', 'VOLUME', '^', [K+'HARGA_RATA_GRADE']),
 ('Produksi', 'RENCANA PRODUKSI', E+'STOK_JADI_UNIT', [K+'REND_TEORETIS', K+'REND_KERING']),
]
SISIP_BLOK = [
 ('Unit Economics', '^', ('PER KG BARANG JADI', [K+'HARGA_JUAL', K+'BAHAN_UNIT', K+'KEMAS_UNIT', K+'ENERGI_UNIT_RP', K+'UPAH_UNIT', K+'OVH_UNIT', K+'KREDIT_UNIT', B(K+'BIAYA_UNIT', **T), B(K+'MARGIN_UNIT', tebal=1), K+'REND_KUM'])),
]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = {K+'HARGA_BERSIH', K+'UTIL_PENENTU'} | {K + 'FSLI_' + x for x in '1 2 3 4 5 6 7 8 IKT'.split()}
SARING = {}
BULANAN = {K+'HARGA_GRADE_ATAS', K+'HARGA_GRADE_BAWAH', K+'HARGA_IKUTAN_L3', K+'HARGA_KIRIMAN'}
TOTAL = {i: 'rumus' for i in [K + x for x in 'HARGA_JUAL BAHAN_UNIT KEMAS_UNIT ENERGI_UNIT_RP UPAH_UNIT OVH_UNIT KREDIT_UNIT BIAYA_UNIT MARGIN_UNIT'.split()]}
TOTAL.update({K+'REND_KUM': '', K+'HARGA_RATA_GRADE': '', K+'REND_TEORETIS': '', K+'REND_KERING': ''})
FORMAT = {}
LABEL = {}
CATATAN = [
 'Data rekaan. Angka sama dengan back test PRD-01 yang punya kunci hitung tangan.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Rendemen proses utama dihitung dari kadar zat dan loss standar; rendemen pengeringan dari susut pengeringan.',
 'Produk ikutan dinilai pada nilai realisasi neto saat terbentuk dan mengurangi biaya produk utama.',
 'Seluruh biaya SDM langsung dibagi ke produk menurut jam orang.',
 'Shift tambahan terbuka bila jam mesin melebihi jam shift dasar, sampai sebanyak shift cadangan. Biayanya melompat per shift.',
 'Listrik dan pemeliharaan mesin pabrik punya bagian yang mengikuti jam mesin. Bagian dasar overhead tetap jumlah per bulan.',
 'Target stok bulan terakhir memakai volume bulan itu sendiri.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_beban_jual = E3.BEBAN_JUAL_LAIN
_rangka = dict(zip(('BARIS', 'BLOK'), U.rangka(E3.PENDAPATAN, E3.BEBAN_POKOK, E3.PERSEDIAAN, _beban_jual)))
_khusus = dict(SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, LEBUR=LEBUR, SARING=SARING, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(U.gabung(U, _rangka, E3, _khusus))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    U.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket PRD-01 fase 6, mesin hitung berdimensi')
