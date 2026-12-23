"""Susunan workbook OPS-50 (laboratorium pengujian dan kalibrasi rekaan): lapis khusus dan skenario, di atas lapis umum dan engine E8.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e8.py
(dipakai apa adanya). Skenario: `backtest/OPS-50/masukan`, data rekaan TANPA kunci hitung tangan; bukti workbook adalah Excel
lawan mesin dan uji ubah asumsi. Pembanding aktual lapis khusus (rekap order LHU, kartu stok reagen, absensi, register LHU)
tidak ditampilkan karena semua bulan berstatus BP.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e8 as E8
from susunan_umum import A, B, R, T
from datetime import date

ENTITAS = 'LABORATORIUM PENGUJIAN DAN KALIBRASI REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.OPS50.'
E = 'L2.E8.'

SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'PERMINTAAN, TARIF, DAN POTONGAN', '^', [K+'SAMPEL_MASUK', K+'PARAM_PER_SAMPEL', K+'TOLAK_SAMPEL_PCT', K+'ORDER_TOLAK', K+'HARGA_PARAMETER', K+'DISKON_KONTRAK']),
 ('Asumsi', 'JAM ORANG PER UNIT', '^', [K+'SAMPEL_PER_ORDER', K+'JAM_SAMPLING_ORDER', K+'JAM_PREP_SAMPEL', K+'JAM_RUN_ANALIS', K+'JAM_VERIF_PARAM', K+'SAMPEL_BATCH',
                                      K+'SAMPEL_QC_BATCH', K+'ULANG_BATCH', K+'ULANG_HASIL']),
 ('Asumsi', 'PERALATAN', None, [K+'JAM_RUN_PARAM', K+'JAM_KALIBRASI', K+'JAM_HENTI']),
 ('Asumsi', 'BAHAN HABIS PAKAI', '^', [K+'REAGEN_PER_SAMPEL', K+'STANDAR_PER_PARAM', K+'INJEKSI_PER_PARAM', K+'GAS_PER_INJEKSI', K+'KOLOM_PER_INJEKSI',
                                     K+'KEDALUWARSA_REAGEN']),
 ('Asumsi', 'PERJALANAN DINAS, SUBKONTRAKTOR, DAN BIAYA LAIN', '^', [K+'KM_PER_ORDER', K+'BIAYA_KM']),
 ('Penjualan', 'VOLUME', '^', [K+'SAMPEL_UJI', K+'VOL_UJI', K+'NILAI_TOLAK']),
 ('Operasi', 'JAM DIBUTUHKAN DAN UTILISASI', '^', [K+'JAM_SAMPLING_PARAM', K+'JAM_ANALIS_PARAM', K+'PORSI_QC', K+'ULANG_TOTAL']),
 ('Operasi', 'JAM DIBUTUHKAN DAN UTILISASI', E+'UTIL_TAGIH', [K+'UTIL_ANALIS', K+'JAM_ULANG_QC']),
 ('Operasi', 'PERALATAN', '^', [K+'HENTI_PCT', K+'JAM_INSTRUMEN_TERSEDIA']),
 ('Operasi', 'PERALATAN', None, [K+'UTIL_INSTRUMEN']),
 ('Operasi', 'PEMAKAIAN DAN MUTASI BAHAN', '^', [K+'REAGEN_PER_PARAM', K+'GAS_PER_PARAM', K+'KOLOM_PER_PARAM']),
 ('Operasi', 'PEMAKAIAN DAN MUTASI BAHAN', None, [K+'UMUR_STOK_REAGEN', K+'BIAYA_INJEKSI']),
 ('Operasi', 'PERJALANAN DINAS, SUBKONTRAKTOR, DAN BIAYA LAIN', '^', [K+'KM_PER_PARAM']),
 ('Operasi', 'PERJALANAN DINAS, SUBKONTRAKTOR, DAN BIAYA LAIN', None, [K+'BIAYA_SAMPLING_SAMPEL']),
 ('Operasi', 'UPAH LANGSUNG', None, [K+'BIAYA_JAM_LANGSUNG']),
 ('Operasi', 'POOL BIAYA LAYANAN', None, [K+'PENY_JAM_RUN', K+'PENY_SAMPEL']),
]
SISIP_BLOK = [
 ('Unit Economics', 'PER UNIT DITAGIH', ('PER SAMPEL', [K+'PDPT_SAMPEL', K+'UPAH_SAMPEL', K+'REAGEN_SAMPEL', K+'BIAYA_SAMPEL', B(K+'MARGIN_SAMPEL', tebal=1),
                                                     K+'MARGIN_PARAMETER', K+'RASIO_BIAYA_KARYAWAN'])),
 ('Unit Economics', 'PER SAMPEL', ('RINGKASAN JASA PENGUJIAN', [K+'PDPT_JASA_UJI', K+'BEBAN_ANALIS', K+'BEBAN_REAGEN', K+'BEBAN_PENY_INSTRUMEN', K+'BEBAN_SAMPLING',
                                                             K+'PERS_REAGEN', K+'PIUTANG_UJI', K+'PDPT_MUKA_UJI'])),
]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026', 'PER UNIT DITAGIH': 'PER PARAMETER DITAGIH, PER LINI JASA'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = set()
SARING = {}
BULANAN = {K+'SAMPEL_MASUK', K+'ORDER_TOLAK', K+'JAM_HENTI'}
_tarif = 'PARAM_PER_SAMPEL TOLAK_SAMPEL_PCT HARGA_PARAMETER DISKON_KONTRAK SAMPEL_PER_ORDER KM_PER_ORDER JAM_SAMPLING_ORDER BIAYA_KM SAMPEL_BATCH ' \
         'SAMPEL_QC_BATCH ULANG_BATCH ULANG_HASIL JAM_VERIF_PARAM JAM_PREP_SAMPEL JAM_RUN_ANALIS JAM_RUN_PARAM REAGEN_PER_SAMPEL STANDAR_PER_PARAM ' \
         'INJEKSI_PER_PARAM GAS_PER_INJEKSI KOLOM_PER_INJEKSI KEDALUWARSA_REAGEN KM_PER_PARAM JAM_SAMPLING_PARAM PORSI_QC ULANG_TOTAL JAM_ANALIS_PARAM ' \
         'HENTI_PCT REAGEN_PER_PARAM GAS_PER_PARAM KOLOM_PER_PARAM UMUR_STOK_REAGEN'.split()
TOTAL = {K + x: '' for x in _tarif}
TOTAL.update({K + x: 'rumus' for x in 'UTIL_ANALIS UTIL_INSTRUMEN BIAYA_INJEKSI BIAYA_SAMPLING_SAMPEL BIAYA_JAM_LANGSUNG PENY_JAM_RUN PENY_SAMPEL PDPT_SAMPEL UPAH_SAMPEL '
                                          'REAGEN_SAMPEL BIAYA_SAMPEL MARGIN_SAMPEL MARGIN_PARAMETER RASIO_BIAYA_KARYAWAN'.split()})
TOTAL.update({K + x: 'jumlah' for x in 'SAMPEL_MASUK ORDER_TOLAK SAMPEL_UJI VOL_UJI NILAI_TOLAK JAM_ULANG_QC JAM_INSTRUMEN_TERSEDIA JAM_KALIBRASI JAM_HENTI '
                                           'PDPT_JASA_UJI BEBAN_ANALIS BEBAN_REAGEN BEBAN_PENY_INSTRUMEN BEBAN_SAMPLING'.split()})
TOTAL.update({K + x: 'akhir' for x in 'PERS_REAGEN PIUTANG_UJI PDPT_MUKA_UJI'.split()})
_d1, _d4 = '#,##0.0', '0.0000'
FORMAT = {K+'SAMPEL_UJI': _d1, K+'VOL_UJI': _d1, K+'ORDER_TOLAK': '#,##0', K+'PARAM_PER_SAMPEL': '0.0', K+'SAMPEL_PER_ORDER': '0.0', K+'KM_PER_ORDER': '0.0',
          K+'JAM_SAMPLING_ORDER': '0.00', K+'JAM_PREP_SAMPEL': '0.00', K+'JAM_RUN_ANALIS': '0.00', K+'JAM_VERIF_PARAM': '0.00', K+'SAMPEL_BATCH': '0',
          K+'SAMPEL_QC_BATCH': '0', K+'JAM_RUN_PARAM': '0.00', K+'JAM_KALIBRASI': '0.0', K+'JAM_HENTI': '0.0', K+'REAGEN_PER_SAMPEL': '0.00',
          K+'STANDAR_PER_PARAM': '0.000', K+'INJEKSI_PER_PARAM': '0.00', K+'GAS_PER_INJEKSI': _d4, K+'KOLOM_PER_INJEKSI': _d4, K+'KM_PER_PARAM': _d4,
          K+'JAM_SAMPLING_PARAM': _d4, K+'JAM_ANALIS_PARAM': _d4, K+'REAGEN_PER_PARAM': _d4, K+'GAS_PER_PARAM': _d4, K+'KOLOM_PER_PARAM': '0.00000',
          K+'JAM_INSTRUMEN_TERSEDIA': _d1, K+'JAM_ULANG_QC': _d1, K+'UMUR_STOK_REAGEN': '0', K+'BIAYA_INJEKSI': '#,##0', K+'BIAYA_SAMPLING_SAMPEL': '#,##0',
          K+'BIAYA_JAM_LANGSUNG': '#,##0', K+'PENY_JAM_RUN': '#,##0', K+'PENY_SAMPEL': '#,##0', K+'PDPT_SAMPEL': '#,##0', K+'UPAH_SAMPEL': '#,##0',
          K+'REAGEN_SAMPEL': '#,##0', K+'BIAYA_SAMPEL': '#,##0', K+'MARGIN_SAMPEL': '#,##0', K+'MARGIN_PARAMETER': '#,##0'}
LABEL = {K+'SAMPEL_MASUK': 'Sampel dikirim pelanggan', K+'ORDER_TOLAK': 'Parameter ditolak karena kapasitas'}
CATATAN = [
 'Data rekaan. Paket ini TIDAK punya kunci hitung tangan; buktinya Excel lawan mesin hitung dan uji ubah asumsi. Status usulan.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Satuan jual adalah parameter uji. Volume = sampel dikirim dikurangi sampel ditolak, dikali parameter per sampel; parameter ditolak karena antrean penuh dikurangkan di engine.',
 'Jam tertagih per parameter: analis dari jam preparasi per sampel dibagi parameter per sampel ditambah jam run; petugas sampling dari jam per order; penyelia dari jam verifikasi.',
 'Porsi QC = sampel QC per batch dibagi sampel per batch. Pekerjaan ulang = ulang batch ditambah ulang hasil; keduanya menambah jam dan bahan tanpa tagihan.',
 'Waktu henti instrumen = jam kalibrasi dan jam henti per bulan dibagi jam operasi seluruh unit di hari kerja bulan itu.',
 'Bahan per parameter: reagen dari pemakaian per sampel; gas dan kolom dari injeksi per parameter. Kedaluwarsa reagen mengisi selisih pemakaian engine.',
 'Biaya sampling = jarak per parameter kali biaya per km, mengikuti indeks inflasi; sebagian ditagih ulang ke pelanggan.',
 'Biaya bahan per injeksi bernilai galat di mesin (Excel menulis 0) untuk lini tanpa injeksi (mikrobiologi dan kalibrasi): pos memo, tidak masuk laporan.',
 'Upah langsung dibebankan ke lini jasa sebesar porsi kapasitas orang terserap; sisanya beban tenaga menganggur.',
 'Pembanding aktual (rekap order LHU, kartu stok reagen, register LHU, absensi, buku besar) tidak ditampilkan karena semua bulan berstatus BP.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_rangka = dict(zip(('BARIS', 'BLOK'), UT.lengkapi(*U.rangka(E8.PENDAPATAN, E8.BEBAN_POKOK, E8.PERSEDIAAN, E8.BEBAN_JUAL_LAIN), **E8.TAMBAH)))
_khusus = dict(SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, LEBUR=LEBUR, SARING=SARING, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(U.gabung(U, _rangka, UT, E8, _khusus))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    U.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket OPS-50, mesin hitung berdimensi')
