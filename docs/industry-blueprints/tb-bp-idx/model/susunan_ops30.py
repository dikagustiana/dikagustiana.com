"""Susunan workbook OPS-30 (jaringan toko ritel swalayan rekaan dengan pusat distribusi sendiri): lapis khusus dan skenario, di atas lapis umum dan engine E1.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e1.py (dipakai apa adanya).
Skenario: data REKAAN tiga bulan `backtest/OPS-30/masukan` (skenario_ops30/tulis_masukan.py). Paket ini TIDAK punya kunci hitung tangan.
Baris AKTUAL lapis khusus (stok opname, tutup kasir, setoran bank) dan baris CEK yang merujuknya tidak ditampilkan: semua bulan berstatus BP.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e1 as E1
from susunan_umum import A, B, R, T
from datetime import date

ENTITAS = 'JARINGAN TOKO RITEL REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.OPS30.'
E = 'L2.E1.'

BARIS = {}
SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'PENJUALAN', '^', [K+'JUMLAH_TOKO', K+'STRUK_HARI', K+'HARI_BUKA', K+'UNIT_PER_STRUK', K+'FILL_DC', K+'RAK_KOSONG_PCT', K+'KOMPLIANSI_PLANOGRAM',
                               K+'HARGA_DAFTAR', K+'DISKON_PELANGGAN', K+'PROMO_RAK']),
 ('Asumsi', 'PENJUALAN', None, [K+'SELISIH_KAS', K+'PORSI_TUNAI']),
 ('Asumsi', 'PENGIRIMAN', '^', [K+'DROP_RUTE', K+'KM_RUTE', K+'BBM_KM', K+'JAM_TRIP', K+'TOL_PER_TRIP']),
 ('Asumsi', 'KAPASITAS GUDANG DAN TOKO', '^', [K+'LUAS_JUAL_TOKO', K+'LUAS_RAK_UNIT', K+'KARYAWAN_TOKO', K+'LISTRIK_TOKO', K+'LISTRIK_DC']),
 ('Asumsi', 'PEMBELIAN DAN STOK', '^', [K+'LEAD_TIME_PRINSIPAL', K+'SIKLUS_PESAN_SKU', K+'HARI_PENGAMAN_DASAR', K+'HARI_STOK_TAMBAH', K+'SELISIH_OPNAME_PCT',
                                        K+'HAPUS_KADALUWARSA', K+'RUSAK_TERIMA_PCT', K+'KURANG_TERIMA_PCT', K+'HARGA_PER_KG', K+'KG_PER_UNIT', K+'TRIMMING_PCT']),
 ('Asumsi', 'PRINSIPAL', '^', [K+'CAPAI_TARGET', K+'TARIF_RABAT_TARGET', K+'INSENTIF_TARGET_UNIT']),
 ('Penjualan', 'VOLUME', '^', [K+'TRAFFIC', K+'PESANAN_DARI_STRUK', K+'PEMENUHAN_TOKO']),
 ('Penjualan', 'PENDAPATAN', None, [B(K+'PENDAPATAN_NETO', tebal=1), K+'PORSI_KANAL', K+'NILAI_PER_STRUK', K+'PENJUALAN_HILANG']),
 ('Penjualan', 'PENGIRIMAN', '^', [K+'JAM_AWAK_UNIT']),
 ('Penjualan', 'PENGIRIMAN', None, [K+'DROP_SIZE', K+'UTIL_MUATAN', K+'KIRIM_PER_DROP', K+'KIRIM_PER_UNIT', K+'BIAYA_KIRIM_TOTAL']),
 ('Operasi', 'RENCANA PEMBELIAN DAN STOK UNIT', '^', [K+'PENGAMAN_TOTAL', K+'SELISIH_TERIMA', K+'YIELD_REPACK']),
 ('Operasi', 'RENCANA PEMBELIAN DAN STOK UNIT', None, [K+'USULAN_BELI', K+'TITIK_PESAN_SKU', K+'LAJU_JUAL_HARI', K+'HARI_STOK']),
 ('Operasi', 'KEGIATAN DAN KAPASITAS', '^', [K+'RUANG_JUAL_TOTAL']),
 ('Operasi', 'NILAI PEMBELIAN DAN PENGURANGNYA', '^', [K+'HARGA_BELI_KG']),
 ('Operasi', 'NILAI PEMBELIAN DAN PENGURANGNYA', None, [K+'NILAI_MASUK', K+'KOMITMEN_PO']),
 ('Operasi', 'PERSEDIAAN BARANG DAGANG', None, [K+'HPP_TOTAL', K+'NILAI_SUSUT']),
 ('Operasi', 'KLAIM DAN PIUTANG PRINSIPAL', '^', [K+'RABAT_PCT']),
 ('Operasi', 'KLAIM DAN PIUTANG PRINSIPAL', None, [K+'NILAI_KLAIM', K+'PIUTANG_RABAT', K+'PENDAPATAN_PEMASOK_RP']),
 ('Operasi', 'BIAYA GUDANG', '^', [K+'LISTRIK_TOKO_TOTAL']),
 ('SDM dan Beban', 'SDM', '^', [K+'HC_TOKO_TOTAL']),
]
SISIP_BLOK = [
 ('Unit Economics', '^', ('PER UNIT', [K+'HARGA_NETO_UNIT', K+'FRONT_MARGIN', B(K+'MARGIN_KOTOR_UNIT', tebal=1), K+'SUSUT_RUSAK_UNIT', K+'RABAT_PER_UNIT',
                                       K+'HARGA_BELI_NETO', K+'SUPPLIER_INCOME_UNIT'])),
 ('Unit Economics', 'PER UNIT', ('PER TOKO', [K+'PENJUALAN_PER_TOKO', K+'BIAYA_TOKO', K+'BIAYA_PER_TOKO', K+'BIAYA_DC_PER_TOKO', B(K+'KONTRIBUSI_TOKO', tebal=1)])),
 ('Unit Economics', 'PER TOKO', ('MARGIN DAN MODAL KERJA', [K+'GROSS_MARGIN_PCT', K+'BACK_MARGIN', K+'SIKLUS_KAS', K+'UTANG_PEMASOK', K+'BEBAN_SEWA_TOKO'])),
]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = set()
SARING = {}
BULANAN = {K + x for x in 'JUMLAH_TOKO STRUK_HARI HARI_BUKA HARGA_DAFTAR HARGA_PER_KG HARI_STOK_TAMBAH SELISIH_KAS'.split()}
TOTAL = {i: '' for i in [K + x for x in 'JUMLAH_TOKO STRUK_HARI HARI_BUKA HARGA_DAFTAR HARGA_PER_KG HARI_STOK_TAMBAH PENGAMAN_TOTAL SELISIH_TERIMA YIELD_REPACK '
                                         'TITIK_PESAN_SKU LAJU_JUAL_HARI HARI_STOK RUANG_JUAL_TOTAL HARGA_BELI_KG RABAT_PCT PEMENUHAN_TOKO PORSI_KANAL NILAI_PER_STRUK '
                                         'JAM_AWAK_UNIT DROP_SIZE UTIL_MUATAN KIRIM_PER_DROP KIRIM_PER_UNIT HC_TOKO_TOTAL HARGA_NETO_UNIT FRONT_MARGIN MARGIN_KOTOR_UNIT '
                                         'SUSUT_RUSAK_UNIT RABAT_PER_UNIT HARGA_BELI_NETO SUPPLIER_INCOME_UNIT BIAYA_PER_TOKO BIAYA_DC_PER_TOKO KONTRIBUSI_TOKO '
                                         'GROSS_MARGIN_PCT BACK_MARGIN SIKLUS_KAS'.split()]}
TOTAL.update({i: 'akhir' for i in [K + x for x in 'KOMITMEN_PO PIUTANG_RABAT UTANG_PEMASOK'.split()]})
FORMAT = {K+'HARI_STOK': '0.0', K+'LAJU_JUAL_HARI': '#,##0.00', K+'SIKLUS_KAS': '0.0', K+'KG_PER_UNIT': '0.00', K+'BBM_KM': '0.00', K+'UNIT_PER_STRUK': '0.00',
          K+'JAM_AWAK_UNIT': '0.00000', K+'LUAS_RAK_UNIT': '0.0000', K+'DROP_SIZE': '#,##0.00', K+'RABAT_PER_UNIT': '#,##0.00', K+'HARGA_BELI_NETO': '#,##0.00',
          K+'KIRIM_PER_UNIT': '#,##0.00', K+'SUSUT_RUSAK_UNIT': '#,##0.00', K+'SUPPLIER_INCOME_UNIT': '#,##0.00', K+'FRONT_MARGIN': '#,##0.00',
          K+'HARGA_BELI_KG': '#,##0.00', K+'NILAI_PER_STRUK': '#,##0', K+'HC_TOKO_TOTAL': '0'}
LABEL = {K+'TOL_PER_TRIP': 'Tol, parkir, dan retribusi per trip', K+'NILAI_SUSUT': 'Nilai susut, rusak, dan penghapusan'}
CATATAN = [
 'Data REKAAN. Paket ini TIDAK punya kunci hitung tangan; buktinya Excel lawan mesin hitung dan uji ubah asumsi.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Permintaan = jumlah toko x struk per hari x hari buka x unit per struk. Volume jual = permintaan x pemenuhan toko.',
 'Pemenuhan toko = fill rate pusat distribusi x ketersediaan rak x kepatuhan planogram.',
 'Harga beli per unit = harga per kg x berat per unit. Susut trimming dan repack mengurangi unit layak; nilainya tetap di biaya persediaan.',
 'Gaji karyawan toko dihitung di SDM kelompok penjualan. Listrik toko dan pusat distribusi masuk biaya gudang dan toko. Selisih kas kasir masuk beban penjualan khusus.',
 'Persediaan dinilai rata-rata tertimbang bulanan. Rabat, klaim saat terima, dan kompensasi penurunan harga mengurangi nilai persediaan.',
 'Biaya gudang dan toko seluruhnya dibebankan ke beban pokok bulan itu. Listrik, air, dan pemeliharaan alat punya bagian yang mengikuti jam alat.',
 'Februari satu minimarket baru buka (perlengkapan toko baru dan sewa toko baru). Maret struk turun, sehingga sebagian biaya tetap menjadi kapasitas menganggur.',
 'Stok opname, tutup kasir, dan setoran bank adalah baris aktual: kosong di bulan rencana, sehingga cek pembandingnya tidak ditampilkan.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_rangka = dict(zip(('BARIS', 'BLOK'), UT.lengkapi(*U.rangka(E1.PENDAPATAN, E1.BEBAN_POKOK, E1.PERSEDIAAN, E1.BEBAN_JUAL_LAIN), E1.KEUANGAN_LAIN, E1.ASET_LANCAR_LAIN, E1.LIAB_LAIN)))
_khusus = dict(BARIS=BARIS, SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, LEBUR=LEBUR, SARING=SARING, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(U.gabung(U, _rangka, UT, E1, _khusus))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    U.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket OPS-30 fase 6, mesin hitung berdimensi')
