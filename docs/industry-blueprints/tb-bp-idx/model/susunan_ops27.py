"""Susunan workbook OPS-27 (distributor barang dagang rekaan ke toko, proyek, dan grosir): lapis khusus dan skenario, di atas lapis umum dan engine E1.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e1.py (dipakai apa adanya).
Skenario: data REKAAN tiga bulan `backtest/OPS-27/masukan` (skenario_ops27/tulis_masukan.py). Paket ini TIDAK punya kunci hitung tangan.
Baris AKTUAL lapis khusus (stok opname, unit faktur, rabat diterima) dan baris CEK yang merujuknya tidak ditampilkan: semua bulan berstatus BP.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e1 as E1
from susunan_umum import A, B, R, T
from datetime import date

ENTITAS = 'DISTRIBUSI BARANG DAGANG REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.OPS27.'
E = 'L2.E1.'

BARIS = {}
SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'PENJUALAN', '^', [K+'PESANAN_BULAN', K+'PEMENUHAN_STOK', K+'PORSI_TAHAN_KREDIT', K+'HARGA_DAFTAR', K+'DISKON_PELANGGAN']),
 ('Asumsi', 'PENJUALAN', E+'RETUR_PCT', [K+'RETUR_ALASAN_1', K+'RETUR_ALASAN_2', K+'RETUR_ALASAN_3', K+'LAYAK_JUAL_PCT']),
 ('Asumsi', 'PENGIRIMAN', '^', [K+'BERAT_UNIT', K+'KAP_KG_ARMADA', K+'DROP_RUTE', K+'PORSI_ARMADA_SENDIRI', K+'KM_RUTE', K+'BBM_KM', K+'JAM_TRIP',
                                K+'TOL_PER_TRIP', K+'TARIF_KG_ANGKUT']),
 ('Asumsi', 'PEMBELIAN DAN STOK', '^', [K+'LEAD_TIME_PRINSIPAL', K+'SIKLUS_PESAN_SKU', K+'HARI_PENGAMAN_DASAR', K+'HARI_STOK_TAMBAH', K+'SELISIH_OPNAME_PCT',
                                        K+'RUSAK_TERIMA_PCT', K+'KURANG_TERIMA_PCT', K+'PORSI_UMUR_LAMA', K+'NRV_POTONGAN']),
 ('Asumsi', 'PRINSIPAL', '^', [K+'CAPAI_TARGET', K+'TARIF_RABAT_TARGET', K+'INSENTIF_TARGET_UNIT', K+'KLAIM_RUSAK_DITERIMA', K+'KLAIM_DITOLAK_PCT', K+'HARI_TAGIH']),
 ('Penjualan', 'VOLUME', '^', [K+'PEMENUHAN_GABUNG', K+'RETUR_TOTAL']),
 ('Penjualan', 'VOLUME', None, [K+'FILL_RATE', K+'VOL_TEREALISASI']),
 ('Penjualan', 'PENDAPATAN', None, [K+'RETUR_RP', B(K+'PENDAPATAN_NETO', tebal=1), K+'PORSI_KANAL', K+'NILAI_PER_PESANAN', K+'PENJUALAN_TERTAHAN']),
 ('Penjualan', 'PENGIRIMAN', '^', [K+'BERAT_RATA', K+'MUAT_UNIT', K+'UNIT_PER_PESANAN', K+'JAM_AWAK_UNIT', K+'TARIF_ANGKUT_UNIT']),
 ('Penjualan', 'PENGIRIMAN', None, [K+'DROP_SIZE', K+'UTIL_MUATAN', K+'KIRIM_PER_DROP', K+'KIRIM_PER_UNIT', K+'BIAYA_KIRIM_TOTAL']),
 ('Operasi', 'RENCANA PEMBELIAN DAN STOK UNIT', '^', [K+'PENGAMAN_TOTAL', K+'SELISIH_TERIMA']),
 ('Operasi', 'RENCANA PEMBELIAN DAN STOK UNIT', None, [K+'USULAN_BELI', K+'TITIK_PESAN_SKU', K+'UNIT_KLAIM', K+'LAJU_JUAL_HARI', K+'HARI_STOK']),
 ('Operasi', 'NILAI PEMBELIAN DAN PENGURANGNYA', None, [K+'NILAI_MASUK', K+'KOMITMEN_PO']),
 ('Operasi', 'PERSEDIAAN BARANG DAGANG', None, [K+'HPP_BARANG_TOTAL', K+'PERSEDIAAN_RP', K+'NILAI_STOK_LAMA', K+'NILAI_USANG_BERSIH', K+'NILAI_SUSUT', K+'KERUGIAN_RUSAK']),
 ('Operasi', 'KLAIM DAN PIUTANG PRINSIPAL', '^', [K+'RABAT_PCT']),
 ('Operasi', 'KLAIM DAN PIUTANG PRINSIPAL', None, [K+'NILAI_KLAIM', K+'RABAT_HILANG', K+'KLAIM_TERBUKA', K+'PIUTANG_RABAT']),
]
SISIP_BLOK = [
 ('Unit Economics', '^', ('PER UNIT', [K+'HARGA_NETO_UNIT', B(K+'MARGIN_KOTOR_UNIT', tebal=1), K+'GUDANG_UNIT', K+'SUSUT_RUSAK_UNIT', K+'BIAYA_LAYAN_ALL',
                                       B(K+'KONTRIBUSI_LAYAN', tebal=1), K+'RABAT_PER_UNIT', K+'HARGA_BELI_NETO', K+'SUPPLIER_INCOME_UNIT', K+'NILAI_BERSIH_TARGET'])),
 ('Unit Economics', 'PER UNIT', ('MODAL KERJA DAN PIUTANG', [K+'SIKLUS_KAS', K+'PIUTANG_USAHA'])),
]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = set()
SARING = {}
BULANAN = {K+'HARGA_DAFTAR', K+'PESANAN_BULAN', K+'HARI_STOK_TAMBAH'}
TOTAL = {i: '' for i in [K + x for x in 'HARGA_DAFTAR HARI_STOK_TAMBAH PENGAMAN_TOTAL TITIK_PESAN_SKU LAJU_JUAL_HARI HARI_STOK SIKLUS_KAS NILAI_PER_PESANAN '
                                         'HARGA_NETO_UNIT MARGIN_KOTOR_UNIT GUDANG_UNIT SUSUT_RUSAK_UNIT BIAYA_LAYAN_ALL KONTRIBUSI_LAYAN RABAT_PER_UNIT HARGA_BELI_NETO '
                                         'SUPPLIER_INCOME_UNIT NILAI_BERSIH_TARGET'.split()]}
TOTAL.update({i: 'akhir' for i in [K + x for x in 'PERSEDIAAN_RP NILAI_STOK_LAMA NILAI_USANG_BERSIH KLAIM_TERBUKA PIUTANG_RABAT PIUTANG_USAHA KOMITMEN_PO'.split()]})
TOTAL[K+'PESANAN_BULAN'] = 'jumlah'
FORMAT = {K+'HARI_STOK': '0.0', K+'LAJU_JUAL_HARI': '#,##0.00', K+'SIKLUS_KAS': '0.0', K+'BERAT_UNIT': '0.0', K+'BERAT_RATA': '0.00', K+'BBM_KM': '0.00',
          K+'JAM_AWAK_UNIT': '0.0000', K+'MUAT_UNIT': '#,##0.0', K+'UNIT_PER_PESANAN': '#,##0.00', K+'DROP_SIZE': '#,##0.00', K+'RABAT_PER_UNIT': '#,##0.00',
          K+'HARGA_BELI_NETO': '#,##0.00', K+'KIRIM_PER_UNIT': '#,##0.00', K+'GUDANG_UNIT': '#,##0.00', K+'SUSUT_RUSAK_UNIT': '#,##0.00'}
LABEL = {K+'TOL_PER_TRIP': 'Tol, parkir, dan retribusi per trip', K+'NILAI_SUSUT': 'Nilai susut, rusak, dan penghapusan'}
CATATAN = [
 'Data REKAAN. Paket ini TIDAK punya kunci hitung tangan; buktinya Excel lawan mesin hitung dan uji ubah asumsi.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Volume jual adalah unit dipesan kali pemenuhan dari stok kali porsi pesanan yang tidak tertahan kredit.',
 'Retur dihitung dari tiga alasan (salah kirim, rusak, kelebihan stok pelanggan). Rabat prinsipal = pencapaian target kali tarif rabat.',
 'Kapasitas muat kendaraan dihitung dari kapasitas kilogram dibagi berat rata-rata unit terkirim. Jam awak per unit masuk jam orang aktivitas muat dan kirim.',
 'Persediaan dinilai rata-rata tertimbang bulanan. Rabat, klaim saat terima, dan kompensasi penurunan harga mengurangi nilai persediaan.',
 'Biaya gudang dan layan seluruhnya dibebankan ke beban pokok bulan itu. Listrik, air, dan pemeliharaan alat punya bagian yang mengikuti jam alat.',
 'Maret: kegiatan gudang turun di bawah kapasitas normal, sehingga sebagian biaya tetap gudang menjadi kapasitas menganggur.',
 'Stok opname, unit faktur, dan rabat diterima adalah baris aktual: kosong di bulan rencana, sehingga cek pembandingnya tidak ditampilkan.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_rangka = dict(zip(('BARIS', 'BLOK'), UT.lengkapi(*U.rangka(E1.PENDAPATAN, E1.BEBAN_POKOK, E1.PERSEDIAAN, E1.BEBAN_JUAL_LAIN), E1.KEUANGAN_LAIN, E1.ASET_LANCAR_LAIN, E1.LIAB_LAIN)))
_khusus = dict(BARIS=BARIS, SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, LEBUR=LEBUR, SARING=SARING, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(U.gabung(U, _rangka, UT, E1, _khusus))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    U.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket OPS-27 fase 6, mesin hitung berdimensi')
