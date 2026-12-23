"""Susunan workbook OPS-41 (sewa kendaraan penumpang rekaan): lapis khusus dan skenario, di atas lapis umum dan engine E6.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e6.py.
Skenario: back test tiga bulan `backtest/OPS-41/masukan`, yang punya kunci hitung tangan.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e6 as E6
from susunan_umum import A, B, R, T
from datetime import date

ENTITAS = 'SEWA KENDARAAN PENUMPANG REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.OPS41.'
E = 'L2.E6.'

SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'ARMADA DAN HARI SIAP', '^', [K+'PEMBELIAN_UNIT', K+'UMUR_LEPAS', K+'KM_LEPAS', K+'KM_ODO_BULAN', K+'CADANGAN_PCT', K+'HARI_SERVIS', K+'HARI_LIBUR_OPERASI', K+'SOPIR_PER_UNIT',
                                          K+'KURSI_UNIT']),
 ('Asumsi', 'LAYANAN DAN TARIF', '^', [K+'PORSI_UNIT', K+'DURASI_KONTRAK', K+'HARI_JEDA', K+'TARIF_BULAN', K+'TARIF_HARI']),
 ('Asumsi', 'JARAK DAN BIAYA PERJALANAN', '^', [K+'KM_PER_HARI', K+'PORSI_BBM_DITANGGUNG', K+'PENUMPANG_RATA', K+'UJ_HARI']),
 ('Asumsi', 'INPUT OPERASI', '^', [K+'LITER_PER_KM', K+'HARGA_BBM']),
 ('Asumsi', 'SERVIS, KERUSAKAN, DAN KLAIM', '^', [K+'SERVIS_UNIT_BULAN', K+'KERUSAKAN', K+'KLAIM_PULIH_L3', K+'HARI_KLAIM_L3']),
 ('Asumsi', 'ASET ARMADA KELOLAAN ENGINE', '^', [K+'HARGA_BELI_UNIT', K+'UMUR_EKONOMIS', K+'HARGA_JUAL_LEPAS']),
 ('Asumsi', 'POOL BIAYA ARMADA, BAGIAN DASAR PER BULAN', '^', [K+'PREMI_UNIT']),
 ('Penjualan', 'ARMADA', E+'UNIT_TERSEDIA', [K+'UMUR_EFEKTIF', K+'PELEPASAN_UNIT']),
 ('Penjualan', 'VOLUME LAYANAN', '^', [K+'UNIT_JUAL', K+'UNIT_TERSEWA', K+'UTIL_KONTRAK', K+'VOL_HARI_SEWA']),
 ('Penjualan', 'PENDAPATAN', '^', [K+'HARGA_HARI']),
 ('Penjualan', 'UTILISASI ARMADA', None, [K+'UTIL_SEWA', K+'HARI_CADANGAN', K+'HARI_MENGANGGUR_NETO']),
 ('Operasi', 'JARAK TEMPUH DAN BIAYA PERJALANAN', '^', [K+'KM_DITANGGUNG']),
 ('Operasi', 'JARAK TEMPUH DAN BIAYA PERJALANAN', E+'MUATAN_EFEKTIF', [K+'OKUPANSI']),
 ('Operasi', 'SERVIS, KERUSAKAN, DAN KLAIM', None, [K+'PREMI_BULAN', K+'SERVIS_ASURANSI_BULAN']),
 ('Operasi', 'BEBAN POKOK', None, [K+'BIAYA_OPERASI_KM', K+'PENY_UNIT']),
 ('Aset dan Utang', 'ASET TETAP', 'L1.11.AKUM', ['L1.11.NILAI_BUKU']),
]
SISIP_BLOK = [
 ('Unit Economics', 'PER UNIT-HARI SIAP', ('ARMADA SEWA', [K+'BIAYA_UNIT_HARI', B(K+'MARGIN_UNIT_HARI', tebal=1), K+'NILAI_BUKU_ARMADA', K+'LABA_LEPAS_ARMADA'])),
]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = set()
SARING = {}
BULANAN = {K+'PEMBELIAN_UNIT', K+'HARGA_BBM', K+'KERUSAKAN'}
TOTAL = {i: '' for i in [K + x for x in 'UMUR_EFEKTIF UNIT_JUAL UNIT_TERSEWA UTIL_KONTRAK HARGA_HARI KM_DITANGGUNG OKUPANSI PREMI_BULAN SERVIS_ASURANSI_BULAN BIAYA_OPERASI_KM PENY_UNIT '
                                         'UTIL_SEWA BIAYA_UNIT_HARI MARGIN_UNIT_HARI HARGA_BBM'.split()]}
TOTAL.update({K+'NILAI_BUKU_ARMADA': 'akhir', K+'PELEPASAN_UNIT': 'jumlah', K+'VOL_HARI_SEWA': 'jumlah', K+'HARI_CADANGAN': 'jumlah', K+'HARI_MENGANGGUR_NETO': 'jumlah'})
FORMAT = {K+'PELEPASAN_UNIT': '#,##0.00', K+'UMUR_EFEKTIF': '0.0', K+'UNIT_JUAL': '#,##0.00', K+'UNIT_TERSEWA': '#,##0.00', K+'VOL_HARI_SEWA': '#,##0.0', K+'HARI_CADANGAN': '#,##0.0',
          K+'HARI_MENGANGGUR_NETO': '#,##0.0', K+'SOPIR_PER_UNIT': '0.00', K+'LITER_PER_KM': '0.0000', K+'DURASI_KONTRAK': '0.00', K+'KM_DITANGGUNG': '#,##0.0',
          K+'BIAYA_OPERASI_KM': '#,##0', K+'HARGA_HARI': '#,##0', K+'PENUMPANG_RATA': '0.0'}
LABEL = {K+'HARGA_BBM': 'Harga bahan bakar per liter', K+'KERUSAKAN': 'Biaya perbaikan kerusakan', K+'PELEPASAN_UNIT': 'Unit keluar armada'}
CATATAN = [
 'Data rekaan. Angka sama dengan back test OPS-41 yang punya kunci hitung tangan.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Satuan layanan adalah hari sewa: satu unit tersewa satu hari. Unit, hari sewa, dan km boleh pecahan.',
 'Unit tersedia bulan itu = unit akhir bulan lalu. Unit keluar armada = unit tersedia dibagi umur sampai dilepas; ia hanya mengurangi jumlah unit, tanpa nilai buku atau hasil jual.',
 'Volume hari sewa memakai hari kalender; hari siap per unit memakai hari kerja ditambah hari libur yang tetap disewakan, dikurangi hari servis.',
 'Tarif harian dipakai bila diisi; bila kosong, tarif bulanan dibagi hari kalender.',
 'Kelompok input (BBM untuk bahan bakar, PERAWATAN untuk ban dan pelumas) diisi di daftar anggota, bukan di lembar ini.',
 'Persediaan input dinilai rata-rata tertimbang bulanan. Pemakaian per kelas mengikuti km total kelas.',
 'Perawatan besar dan unit baru dicatat sebagai aset kelolaan engine; amortisasi dan penyusutannya langsung ke beban pokok kelas, tidak lewat pool.',
 'Pool pemeliharaan bengkel dan utilitas punya bagian per unit-hari siap yang dibebankan langsung ke kelas. Hanya bagian dasar yang dipisah variabel-tetap dan terkena faktor serap.',
 'Uang muka pelanggan, uang muka pemasok, dan pajak tangguhan diisi sebagai saldo akhir bulan.',
 'Pembanding aktual (register unit, sistem rental, GL) tidak ditampilkan karena semua bulan berstatus BP.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_rangka = dict(zip(('BARIS', 'BLOK'), UT.lengkapi(*U.rangka(E6.PENDAPATAN, E6.BEBAN_POKOK, E6.PERSEDIAAN, E6.BEBAN_JUAL_LAIN), **E6.TAMBAH)))
_khusus = dict(SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, LEBUR=LEBUR, SARING=SARING, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(U.gabung(U, _rangka, UT, E6, _khusus))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    U.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket OPS-41, mesin hitung berdimensi')
