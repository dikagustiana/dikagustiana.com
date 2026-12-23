"""Susunan workbook OPS-54 (jasa inspeksi, survei, pengujian, dan sertifikasi rekaan): lapis khusus dan skenario, di atas lapis
umum dan engine E8.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e8.py.
Skenario: back test tiga bulan `backtest/OPS-54/masukan`, yang punya kunci hitung tangan.
Pembanding aktual lapis khusus (rekap HR, laporan terbit, uang muka dinas) tidak ditampilkan karena semua bulan berstatus BP.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e8 as E8
from susunan_umum import A, B, R, T
from datetime import date

ENTITAS = 'JASA INSPEKSI DAN PENGUJIAN REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.OPS54.'
E = 'L2.E8.'

SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'PERMINTAAN, TARIF, DAN POTONGAN', '^', [K+'PENUGASAN', K+'HARI_PER_PENUGASAN', K+'PENUGASAN_TOLAK', K+'TARIF_HARI', K+'JAM_TUNGGU_TAGIH', K+'TARIF_TUNGGU_JAM',
                                                    K+'POTONGAN_SLA_L3', K+'DINAS_TAGIH_PCT']),
 ('Asumsi', 'JAM ORANG PER UNIT', '^', [K+'JAM_LAPANGAN_HARI', K+'JAM_PENYUSUNAN', K+'JAM_REVIEW', K+'JAM_REVISI', K+'PORSI_PERJALANAN', K+'TUNGGU_TAK_TAGIH_PCT']),
 ('Asumsi', 'PERALATAN', None, [K+'HARI_ALAT']),
 ('Asumsi', 'BAHAN HABIS PAKAI', '^', [K+'BAHAN_HARI']),
 ('Asumsi', 'PERJALANAN DINAS, SUBKONTRAKTOR, DAN BIAYA LAIN', '^', [K+'DINAS_PER_HARI', K+'BIAYA_DINAS_HARI']),
 ('Penjualan', 'VOLUME', '^', [K+'VOL_HARI', K+'HARI_TOLAK', K+'NILAI_TOLAK']),
 ('Penjualan', 'PENDAPATAN', '^', [K+'HARGA_EFEKTIF']),
 ('Operasi', 'JAM DIBUTUHKAN DAN UTILISASI', '^', [K+'JAM_UNIT_INSPEKSI', K+'REVISI_PCT', K+'TUNGGU_TOTAL_PCT']),
 ('Operasi', 'JAM DIBUTUHKAN DAN UTILISASI', E+'UTIL_TAGIH', [K+'UTIL_INSPEKTUR']),
 ('Operasi', 'PERJALANAN DINAS, SUBKONTRAKTOR, DAN BIAYA LAIN', None, [K+'PERJALANAN_TAK_TAGIH']),
]
SISIP_BLOK = [
 ('Unit Economics', 'PER UNIT DITAGIH', ('PER HARI-INSPEKTUR DITAGIH', [K+'ALAT_PER_HARI', K+'BIAYA_HARI_TAGIH', B(K+'MARGIN_HARI', tebal=1), K+'RASIO_BIAYA_INSPEKTUR'])),
 ('Unit Economics', 'PER HARI-INSPEKTUR DITAGIH', ('RINGKASAN JASA INSPEKSI', [K+'PDPT_INSPEKSI', K+'BEBAN_INSPEKTUR', K+'BEBAN_DINAS', K+'BEBAN_ALAT_BAHAN', K+'PIUTANG_INSPEKSI',
                                                                         K+'SALDO_UM_DINAS'])),
]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026', 'PER UNIT DITAGIH': 'PER HARI-INSPEKTUR DITAGIH, PER LINI JASA'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = set()
SARING = {}
BULANAN = {K+'PENUGASAN', K+'PENUGASAN_TOLAK'}
TOTAL = {i: '' for i in [K + x for x in 'HARGA_EFEKTIF JAM_UNIT_INSPEKSI REVISI_PCT TUNGGU_TOTAL_PCT'.split()]}
TOTAL.update({K + x: 'rumus' for x in 'UTIL_INSPEKTUR ALAT_PER_HARI BIAYA_HARI_TAGIH MARGIN_HARI RASIO_BIAYA_INSPEKTUR'.split()})
TOTAL.update({K+'PIUTANG_INSPEKSI': 'akhir', K+'SALDO_UM_DINAS': 'akhir', K+'PENUGASAN': 'jumlah', K+'PENUGASAN_TOLAK': 'jumlah'})
FORMAT = {K+'JAM_UNIT_INSPEKSI': '0.0000', K+'HARI_PER_PENUGASAN': '0.0', K+'JAM_TUNGGU_TAGIH': '0.0', K+'JAM_LAPANGAN_HARI': '0.0', K+'JAM_PENYUSUNAN': '0.0', K+'JAM_REVIEW': '0.0',
          K+'JAM_REVISI': '0.0', K+'HARI_ALAT': '0.00', K+'BAHAN_HARI': '0.00', K+'DINAS_PER_HARI': '0.00', K+'VOL_HARI': '#,##0.0', K+'HARI_TOLAK': '#,##0.0',
          K+'ALAT_PER_HARI': '#,##0', K+'BIAYA_HARI_TAGIH': '#,##0', K+'MARGIN_HARI': '#,##0', K+'HARGA_EFEKTIF': '#,##0'}
LABEL = {K+'PENUGASAN': 'Penugasan diterima', K+'PENUGASAN_TOLAK': 'Penugasan ditolak'}
CATATAN = [
 'Data rekaan. Angka sama dengan back test OPS-54 yang punya kunci hitung tangan.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Satuan jual adalah hari-inspektur. Volume dihitung dari penugasan diterima dikurangi yang ditolak, dikali hari-inspektur per penugasan.',
 'Harga per hari-inspektur = tarif harian ditambah jam tunggu tertagih kali tarif tunggu. Potongan keterlambatan laporan dihitung sesudah diskon kontrak.',
 'Aset kontrak dihitung ulang dari hari pekerjaan belum ditagih. Pendapatan dilunasi dari uang muka kontrak lebih dulu; sisanya menjadi dasar tagihan, piutang, dan PPN keluaran.',
 'Penagihan ulang biaya perjalanan diterima tunai di bulan yang sama dan tidak menambah piutang.',
 'Upah langsung dibebankan ke lini jasa sebesar porsi kapasitas orang terserap; sisanya beban tenaga menganggur. Upah tidak terkena faktor serap overhead.',
 'Sebagian biaya SDM tidak langsung dan staf penyelia dikapitalisasi sebagai aset pengembangan dan diamortisasi garis lurus mulai bulan kapitalisasi. Saldo pembuka tidak diamortisasi selama sisa masanya kosong.',
 'Utang gaji tenaga jasa seluruhnya ada di utang gaji lapis umum; engine tidak membuat utang gaji sendiri.',
 'Pool pemeliharaan alat dan utilitas punya bagian per jam alat, kendaraan per jam orang; bagian ini dibebankan langsung ke lini jasa tanpa faktor serap.',
 'Uang muka pelanggan, uang muka pemasok, dan pajak tangguhan diisi sebagai saldo akhir bulan.',
 'Pembanding aktual (rekap tagihan, absensi, laporan terbit, uang muka dinas, buku besar) tidak ditampilkan karena semua bulan berstatus BP.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_rangka = dict(zip(('BARIS', 'BLOK'), UT.lengkapi(*U.rangka(E8.PENDAPATAN, E8.BEBAN_POKOK, E8.PERSEDIAAN, E8.BEBAN_JUAL_LAIN), **E8.TAMBAH)))
_khusus = dict(SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, LEBUR=LEBUR, SARING=SARING, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(U.gabung(U, _rangka, UT, E8, _khusus))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    U.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket OPS-54, mesin hitung berdimensi')
