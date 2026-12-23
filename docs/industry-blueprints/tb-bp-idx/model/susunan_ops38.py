"""Susunan workbook OPS-38 (pelayaran barang rekaan): lapis khusus dan skenario, di atas lapis umum dan engine E6.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e6.py.
Skenario: masukan REKAAN tiga bulan `backtest/OPS-38/masukan` (skenario_ops38/tulis_masukan.py). Paket ini TIDAK punya kunci hitung tangan.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e6 as E6
from susunan_umum import A, B, R, T
from datetime import date

ENTITAS = 'PELAYARAN BARANG REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.OPS38.'
E = 'L2.E6.'

SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'ARMADA DAN HARI SIAP', '^', [K+'PEMBELIAN_KAPAL', K+'PELEPASAN_KAPAL', K+'HARI_LIBUR_OPERASI', K+'JAM_PER_HARI', K+'JAM_OFF_HIRE', K+'HARI_DOCKING', K+'KAP_TON',
                                          K+'AWAK_PER_KAPAL']),
 ('Asumsi', 'LAYANAN DAN TARIF', '^', [K+'VOL_VOYAGE', K+'TON_MUAT', K+'TARIF_TON', K+'TARIF_SEWA_HARI', K+'JAM_IZIN', K+'TARIF_DEM_HARI', K+'SUSUT_PCT', K+'PORSI_TANGGUNG']),
 ('Asumsi', 'JARAK DAN BIAYA PERJALANAN', '^', [K+'MIL_VOYAGE', K+'MIL_PER_HARI', K+'BALLAST_PCT', K+'JAM_NOR', K+'JAM_MUAT', K+'JAM_TUNGGU', K+'JAM_BONGKAR', K+'JAM_TUNDA',
                                                K+'PELABUHAN_VOYAGE']),
 ('Asumsi', 'INPUT OPERASI', '^', [K+'BBM_PER_HARI', K+'HARGA_BUNKER', K+'HARI_ROB']),
 ('Asumsi', 'SERVIS, KERUSAKAN, DAN KLAIM', '^', [K+'SERVIS_BULAN_KAPAL']),
 ('Asumsi', 'ASET ARMADA KELOLAAN ENGINE', '^', [K+'ANGGARAN_DOCKING', K+'INTERVAL_DOCK']),
 ('Asumsi', 'POOL BIAYA ARMADA, BAGIAN DASAR PER BULAN', '^', [K+'PREMI_KAPAL']),
 ('Penjualan', 'ARMADA', '^', [K+'HARI_TIDAK_SIAP']),
 ('Penjualan', 'VOLUME LAYANAN', None, [K+'HARI_LAYAR', K+'HARI_PELABUHAN', K+'HARI_TUNDA', K+'HARI_VOYAGE', K+'HARI_VOYAGE_RATA', K+'VOYAGE_PER_HARI', K+'TON_BONGKAR']),
 ('Penjualan', 'PENDAPATAN', '^', [K+'HARGA_VOYAGE', K+'LAYTIME_PAKAI', K+'JAM_LEWAT_LAYTIME', K+'TARIF_DEM_JAM', K+'KLAIM_SUSUT_PCT']),
 ('Penjualan', 'PENDAPATAN', None, [K+'PIUTANG_VOYAGE']),
 ('Penjualan', 'UTILISASI ARMADA', None, [K+'UTIL_KALENDER']),
 ('Operasi', 'PERAWATAN BESAR DIKAPITALISASI', None, [K+'DOCKING_DIKAPITALISASI']),
 ('Aset dan Utang', 'ASET TETAP', 'L1.11.AKUM', ['L1.11.NILAI_BUKU']),
]
SISIP_BLOK = [
 ('Unit Economics', 'PER UNIT-HARI SIAP', ('PER VOYAGE DAN PER HARI KAPAL', [K+'BBM_VOYAGE', K+'BIAYA_VOYAGE', K+'DEMURRAGE_VOYAGE', K+'TCE_HARI', K+'AWAK_HARI', K+'PENY_HARI',
                                                                         K+'BIAYA_KAPAL_HARI', B(K+'MARGIN_HARI_KAPAL', tebal=1)])),
]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = set()
SARING = {}
KOSONG_SEL = {K+'TARIF_SEWA_HARI'}                            # kosong berarti tarif per ton, bukan sewa harian nol
BULANAN = {K+'PEMBELIAN_KAPAL', K+'PELEPASAN_KAPAL', K+'HARI_LIBUR_OPERASI', K+'HARI_DOCKING', K+'VOL_VOYAGE', K+'TARIF_SEWA_HARI', K+'HARGA_BUNKER', K+'ANGGARAN_DOCKING'}
TOTAL = {i: '' for i in [K + x for x in 'HARI_TIDAK_SIAP HARI_LAYAR HARI_PELABUHAN HARI_TUNDA HARI_VOYAGE HARI_VOYAGE_RATA VOYAGE_PER_HARI TON_BONGKAR HARGA_VOYAGE LAYTIME_PAKAI '
                                         'JAM_LEWAT_LAYTIME TARIF_DEM_JAM KLAIM_SUSUT_PCT UTIL_KALENDER BBM_VOYAGE BIAYA_VOYAGE DEMURRAGE_VOYAGE TCE_HARI AWAK_HARI PENY_HARI '
                                         'BIAYA_KAPAL_HARI MARGIN_HARI_KAPAL'.split()]}
TOTAL.update({K+'PIUTANG_VOYAGE': 'akhir', K+'DOCKING_DIKAPITALISASI': 'akhir', K+'PEMBELIAN_KAPAL': 'jumlah', K+'PELEPASAN_KAPAL': 'jumlah', K+'VOL_VOYAGE': 'jumlah',
              K+'ANGGARAN_DOCKING': 'jumlah'})
FORMAT = {K+'AWAK_PER_KAPAL': '0.0', K+'BBM_PER_HARI': '0.00', K+'BALLAST_PCT': '0.00', K+'HARI_DOCKING': '0.00', K+'HARI_TIDAK_SIAP': '0.00', K+'HARI_LAYAR': '0.00',
          K+'HARI_PELABUHAN': '0.00', K+'HARI_TUNDA': '0.00', K+'HARI_VOYAGE': '0.00', K+'HARI_VOYAGE_RATA': '0.00', K+'VOYAGE_PER_HARI': '0.0000', K+'TON_BONGKAR': '#,##0.0',
          K+'VOL_VOYAGE': '#,##0.0', K+'LAYTIME_PAKAI': '0.0', K+'JAM_LEWAT_LAYTIME': '0.0', K+'TARIF_DEM_JAM': '#,##0', K+'HARGA_VOYAGE': '#,##0', K+'BBM_VOYAGE': '#,##0',
          K+'BIAYA_VOYAGE': '#,##0', K+'DEMURRAGE_VOYAGE': '#,##0', K+'TCE_HARI': '#,##0', K+'AWAK_HARI': '#,##0', K+'PENY_HARI': '#,##0', K+'BIAYA_KAPAL_HARI': '#,##0',
          K+'MARGIN_HARI_KAPAL': '#,##0'}
LABEL = {K+'HARGA_BUNKER': 'Harga bunker per ton', K+'PELEPASAN_KAPAL': 'Kapal keluar armada', K+'VOL_VOYAGE': 'Voyage terjual', K+'ANGGARAN_DOCKING': 'Pengeluaran docking'}
CATATAN = [
 'Data rekaan tanpa kunci hitung tangan. Buktinya: workbook ini sama dengan mesin hitung sel demi sel, dan uji ubah asumsi.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Satuan layanan adalah voyage. Kapal tersedia bulan itu = kapal akhir bulan lalu; kapal baru mulai berlayar bulan berikutnya.',
 'Kapal berlayar semua hari kalender: hari libur yang tetap berlayar diisi sama dengan hari libur kalender. Hari tidak siap = jam off-hire / jam per hari + hari docking.',
 'Hari voyage = hari layar bermuatan + hari pelabuhan (NOR, muat, tunggu, bongkar) + hari tunda. Kapasitas voyage = unit-hari siap / hari voyage rata-rata tertimbang.',
 'Tarif sewa per hari dipakai bila diisi (sewa berjangka, dikali hari voyage); bila sel kosong, tarif per ton dikali muatan efektif (tonase muat, dibatasi kapasitas kapal).',
 'Demurrage = jam di atas laytime yang diizinkan x tarif demurrage per jam. Sewa berjangka tidak diisi tarif demurrage.',
 'Bunker dihitung per hari layar termasuk porsi ballast. Jarak di engine berarti hari layar, bukan mil.',
 'Kelompok input (BBM untuk bunker, PERAWATAN untuk pelumas) diisi di daftar anggota, bukan di lembar ini.',
 'Persediaan input dinilai rata-rata tertimbang bulanan. Pemakaian per kelas mengikuti hari layar total kelas.',
 'Docking dikapitalisasi dan diamortisasi selama interval docking, langsung ke beban pokok kelas. Unit kelolaan engine: dua set tug dan tongkang lama dan satu set baru.',
 'Pool pemeliharaan bengkel dan utilitas punya bagian per unit-hari siap yang dibebankan langsung ke kelas. Hanya bagian dasar yang dipisah variabel-tetap dan terkena faktor serap.',
 'Pembanding aktual (register unit, voyage account, laporan noon, faktur, GL) tidak ditampilkan karena semua bulan berstatus BP.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_rangka = dict(zip(('BARIS', 'BLOK'), UT.lengkapi(*U.rangka(E6.PENDAPATAN, E6.BEBAN_POKOK, E6.PERSEDIAAN, E6.BEBAN_JUAL_LAIN), **E6.TAMBAH)))
_khusus = dict(SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, LEBUR=LEBUR, SARING=SARING, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(U.gabung(U, _rangka, UT, E6, _khusus))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    U.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket OPS-38, mesin hitung berdimensi')
