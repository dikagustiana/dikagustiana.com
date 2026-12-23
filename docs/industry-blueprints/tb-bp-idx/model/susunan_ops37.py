"""Susunan workbook OPS-37 (angkutan barang truk rekaan): lapis khusus dan skenario, di atas lapis umum dan engine E6.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e6.py.
Skenario: masukan REKAAN tiga bulan `backtest/OPS-37/masukan` (skenario_ops37/tulis_masukan.py). Paket ini TIDAK punya kunci hitung tangan.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e6 as E6
from susunan_umum import A, B, R, T
from datetime import date

ENTITAS = 'ANGKUTAN BARANG TRUK REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.OPS37.'
E = 'L2.E6.'

SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'ARMADA DAN HARI SIAP', '^', [K+'PEMBELIAN_TRUK', K+'PELEPASAN_TRUK', K+'HARI_SERVIS', K+'HARI_LIBUR_OPERASI', K+'TRIP_PER_HARI', K+'KAP_TONASE', K+'SOPIR_PER_TRUK']),
 ('Asumsi', 'LAYANAN DAN TARIF', '^', [K+'VOL_TRIP', K+'TONASE_TRIP', K+'TARIF_TRIP_KONTRAK', K+'TARIF_TON', K+'SURCHARGE_TRIP', K+'PORSI_VENDOR', K+'SUSUT_PCT',
                                       K+'PORSI_TANGGUNG', K+'ORDER_BALIK_PCT']),
 ('Asumsi', 'JARAK DAN BIAYA PERJALANAN', '^', [K+'JARAK_TRIP', K+'PORSI_JARAK_BALIK', K+'JAM_JALAN_TRIP', K+'JAM_HENTI_TRIP', K+'UJ_TRIP', K+'HARI_KASBON_SOPIR',
                                                K+'TARIF_VENDOR_TRIP']),
 ('Asumsi', 'INPUT OPERASI', '^', [K+'KONSUMSI_BBM', K+'HARGA_SOLAR', K+'JUMLAH_BAN', K+'UMUR_BAN_KM', K+'HARGA_BAN']),
 ('Asumsi', 'SERVIS, KERUSAKAN, DAN KLAIM', '^', [K+'BIAYA_SERVIS_EVENT', K+'KM_INTERVAL_SERVIS', K+'DARURAT_JALAN', K+'KLAIM_ASURANSI_PCT', K+'HARI_KLAIM_ASURANSI']),
 ('Asumsi', 'UPAH AWAK', '^', [K+'PREMI_SOPIR_TRIP']),
 ('Penjualan', 'VOLUME LAYANAN', None, [K+'TRIP_PER_TRUK', K+'TON_BONGKAR', K+'LF']),
 ('Penjualan', 'PENDAPATAN', '^', [K+'HARGA_TRIP', K+'KLAIM_SUSUT_PCT']),
 ('Penjualan', 'PENDAPATAN', None, [K+'SHARE_SURCHARGE', K+'MARGIN_VENDOR_TRIP', K+'PIUTANG_POD']),
 ('Operasi', 'JARAK TEMPUH DAN BIAYA PERJALANAN', '^', [K+'KOSONG_BALIK', K+'JAM_AWAK_TRIP', K+'KECEPATAN']),
 ('Operasi', 'JARAK TEMPUH DAN BIAYA PERJALANAN', E+'JARAK_TOTAL', [K+'KAKI_KOSONG']),
 ('Operasi', 'PEMAKAIAN INPUT OPERASI', '^', [K+'BAN_PER_KM']),
 ('Operasi', 'SERVIS, KERUSAKAN, DAN KLAIM', '^', [K+'SERVIS_KM']),
 ('Operasi', 'UPAH AWAK', None, [K+'UPAH_TRIP']),
 ('Aset dan Utang', 'ASET TETAP', 'L1.11.AKUM', ['L1.11.NILAI_BUKU']),
]
SISIP_BLOK = [
 ('Unit Economics', 'PER UNIT-HARI SIAP', ('PER TRIP DAN PER KM', [K+'BBM_TRIP', K+'BAN_KM', K+'PENY_KM', K+'MT_KM', K+'PDPT_PER_KM', K+'BIAYA_TRIP', B(K+'MARGIN_TRIP', tebal=1)])),
]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = set()
SARING = {}
KOSONG_SEL = {K+'TARIF_TRIP_KONTRAK'}                         # kosong berarti tarif per ton, bukan tarif kontrak nol
BULANAN = {K+'PEMBELIAN_TRUK', K+'PELEPASAN_TRUK', K+'HARI_SERVIS', K+'VOL_TRIP', K+'SURCHARGE_TRIP', K+'HARGA_SOLAR', K+'DARURAT_JALAN'}
TOTAL = {i: '' for i in [K + x for x in 'HARGA_TRIP KLAIM_SUSUT_PCT TON_BONGKAR LF KOSONG_BALIK KAKI_KOSONG JAM_AWAK_TRIP KECEPATAN BAN_PER_KM SERVIS_KM UPAH_TRIP '
                                         'SHARE_SURCHARGE MARGIN_VENDOR_TRIP BBM_TRIP BAN_KM PENY_KM MT_KM PDPT_PER_KM BIAYA_TRIP MARGIN_TRIP TRIP_PER_TRUK'.split()]}
TOTAL.update({K+'PIUTANG_POD': 'akhir', K+'PEMBELIAN_TRUK': 'jumlah', K+'PELEPASAN_TRUK': 'jumlah', K+'VOL_TRIP': 'jumlah', K+'DARURAT_JALAN': 'jumlah'})
FORMAT = {K+'SOPIR_PER_TRUK': '0.00', K+'TRIP_PER_HARI': '0.00', K+'KONSUMSI_BBM': '0.0000', K+'BAN_PER_KM': '0.000000', K+'TONASE_TRIP': '0.0', K+'TON_BONGKAR': '0.00',
          K+'JAM_JALAN_TRIP': '0.0', K+'JAM_HENTI_TRIP': '0.0', K+'JAM_AWAK_TRIP': '0.0', K+'KECEPATAN': '0.0', K+'TRIP_PER_TRUK': '0.0', K+'VOL_TRIP': '#,##0',
          K+'HARGA_TRIP': '#,##0', K+'UPAH_TRIP': '#,##0', K+'BBM_TRIP': '#,##0', K+'BAN_KM': '#,##0.0', K+'PENY_KM': '#,##0.0', K+'MT_KM': '#,##0.0',
          K+'PDPT_PER_KM': '#,##0', K+'BIAYA_TRIP': '#,##0', K+'MARGIN_TRIP': '#,##0', K+'MARGIN_VENDOR_TRIP': '#,##0', K+'SERVIS_KM': '#,##0.0',
          K+'PORSI_TANGGUNG': '0.00'}
LABEL = {K+'HARGA_SOLAR': 'Harga solar per liter', K+'DARURAT_JALAN': 'Biaya darurat di jalan', K+'PELEPASAN_TRUK': 'Truk keluar armada', K+'VOL_TRIP': 'Trip terjual'}
CATATAN = [
 'Data rekaan tanpa kunci hitung tangan. Buktinya: workbook ini sama dengan mesin hitung sel demi sel, dan uji ubah asumsi.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Satuan layanan adalah trip bermuatan. Truk tersedia bulan itu = truk akhir bulan lalu; truk baru mulai jalan bulan berikutnya.',
 'Tarif per trip kontrak dipakai bila diisi; bila sel kosong, tarif per ton dikali muatan efektif (tonase per trip, dibatasi kapasitas muat truk).',
 'Trip vendor ikut pendapatan, tetapi tidak memakai jarak, BBM, uang jalan, dan jam awak armada sendiri; biayanya tarif vendor per trip.',
 'Jarak kosong = porsi jarak balik x (1 - porsi balik yang dapat muatan). Km total = km bermuatan / (1 - porsi jarak kosong).',
 'Kelompok input (BBM untuk solar, PERAWATAN untuk ban dan pelumas) diisi di daftar anggota, bukan di lembar ini.',
 'Persediaan input dinilai rata-rata tertimbang bulanan. Pemakaian per kelas mengikuti km total kelas.',
 'Jam awak per trip dibayar dengan tarif jam harian (uang makan dan lembur) di atas gaji sopir tetap; lihat CATATAN-PAKET.',
 'Unit kelolaan engine: truk baru yang dibeli lewat engine dan truk engkel kelolaan dari tahun lalu. Pelepasan truk lama hanya mengurangi jumlah unit.',
 'Pool pemeliharaan bengkel dan utilitas punya bagian per unit-hari siap yang dibebankan langsung ke kelas. Hanya bagian dasar yang dipisah variabel-tetap dan terkena faktor serap.',
 'Pembanding aktual (register unit, voucher BBM, pelacak, faktur, buku kasbon, GL) tidak ditampilkan karena semua bulan berstatus BP.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_rangka = dict(zip(('BARIS', 'BLOK'), UT.lengkapi(*U.rangka(E6.PENDAPATAN, E6.BEBAN_POKOK, E6.PERSEDIAAN, E6.BEBAN_JUAL_LAIN), **E6.TAMBAH)))
_khusus = dict(SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, LEBUR=LEBUR, SARING=SARING, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(U.gabung(U, _rangka, UT, E6, _khusus))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    U.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket OPS-37, mesin hitung berdimensi')
