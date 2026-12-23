"""Susunan workbook OPS-34 (diler mobil rekaan: unit baru, unit bekas, suku cadang, dan bengkel): lapis khusus dan skenario, di atas lapis umum dan engine E1.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e1.py (dipakai apa adanya;
blok jasa pendukung dan garansi di sana dipakai untuk bengkel, refund leasing, dan garansi unit bekas).
Skenario: data REKAAN tiga bulan `backtest/OPS-34/masukan` (skenario_ops34/tulis_masukan.py). Paket ini TIDAK punya kunci hitung tangan.
Baris AKTUAL lapis khusus (stok opname, rabat diterima, jam ditagih) dan baris CEK yang merujuknya tidak ditampilkan: semua bulan berstatus BP.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e1 as E1
from susunan_umum import A, B, R, T
from datetime import date

ENTITAS = 'DILER MOBIL REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.OPS34.'
E = 'L2.E1.'

BARIS = {}
SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'PENJUALAN', '^', [K+'SPK_TERBUKA', K+'KONVERSI_SPK', K+'HARGA_DAFTAR', K+'DISKON_PELANGGAN']),
 ('Asumsi', 'PENJUALAN', None, [K+'UNIT_ENTRY_HARI', K+'JAM_PER_ENTRY', K+'KAPASITAS_JASA', K+'JAM_HADIR_MEKANIK_BULAN', K+'TARIF_SERVIS', K+'TARIF_GARANSI_ATPM',
                                K+'NILAI_PEMBIAYAAN_UNIT', K+'REFUND_LEASING_PCT']),
 ('Asumsi', 'PEMBELIAN DAN STOK', '^', [K+'LEAD_TIME_PRINSIPAL', K+'SIKLUS_PESAN_SKU', K+'HARI_PENGAMAN_DASAR', K+'HARI_STOK_TAMBAH', K+'SELISIH_OPNAME_PCT',
                                        K+'RUSAK_TERIMA_PCT', K+'KURANG_TERIMA_PCT', K+'HARGA_PEROLEHAN', K+'JAM_PDI', K+'TARIF_PDI_JAM', K+'REKONDISI_UNIT',
                                        K+'BBN_AKTUAL_UNIT', K+'BBN_DALAM_OTR_UNIT', K+'PORSI_UMUR_LAMA', K+'NRV_POTONGAN', K+'PORSI_WHOLESALE', K+'BUNGA_WHOLESALE']),
 ('Asumsi', 'PRINSIPAL', '^', [K+'CAPAI_TARGET', K+'TARIF_RABAT_TARGET', K+'INSENTIF_TARGET_UNIT', K+'HARI_TAGIH']),
 ('Penjualan', 'VOLUME', '^', [K+'VOLUME_FAKTUR']),
 ('Penjualan', 'VOLUME', None, [K+'VOL_TEREALISASI']),
 ('Penjualan', 'PENDAPATAN', None, [B(K+'PENDAPATAN_NETO', tebal=1), K+'PORSI_KANAL']),
 ('Penjualan', 'JASA PENDUKUNG', '^', [K+'TERJUAL_JASA', K+'UTIL_MEKANIK', K+'REFUND_PER_UNIT']),
 ('Penjualan', 'JASA PENDUKUNG', None, [K+'PENDAPATAN_JASA', K+'PENDAPATAN_REFUND', K+'BIAYA_MEKANIK_UNIT']),
 ('Operasi', 'RENCANA PEMBELIAN DAN STOK UNIT', '^', [K+'PENGAMAN_TOTAL', K+'SELISIH_TERIMA']),
 ('Operasi', 'RENCANA PEMBELIAN DAN STOK UNIT', None, [K+'USULAN_BELI', K+'TITIK_PESAN_SKU', K+'LAJU_JUAL_HARI', K+'HARI_STOK']),
 ('Operasi', 'NILAI PEMBELIAN DAN PENGURANGNYA', '^', [K+'SELISIH_BBN_UNIT', K+'BIAYA_MASUK_TOTAL']),
 ('Operasi', 'NILAI PEMBELIAN DAN PENGURANGNYA', None, [K+'NILAI_MASUK', K+'KOMITMEN_PO']),
 ('Operasi', 'PERSEDIAAN BARANG DAGANG', None, [K+'PERSEDIAAN_RP', K+'HPP_BARANG_TOTAL', K+'NILAI_SUSUT', K+'NILAI_STOK_LAMA', K+'NILAI_USANG_BERSIH']),
 ('Operasi', 'KLAIM DAN PIUTANG PRINSIPAL', '^', [K+'RABAT_PCT']),
 ('Operasi', 'KLAIM DAN PIUTANG PRINSIPAL', None, [K+'NILAI_KLAIM', K+'PIUTANG_RABAT', K+'PENDAPATAN_PRINSIPAL_RP']),
 ('Operasi', 'PEMBIAYAAN PERSEDIAAN', None, [K+'SALDO_WHOLESALE', K+'BEBAN_BUNGA_WHOLESALE', K+'BUNGA_STOK_UNIT']),
 ('SDM dan Beban', 'SDM', '^', [K+'HC_MEKANIK']),
 ('MK dan Pajak', 'PIUTANG', None, [K+'PIUTANG_USAHA']),
]
SISIP_BLOK = [
 ('Unit Economics', '^', ('PER UNIT', [K+'HARGA_NETO_UNIT', B(K+'MARGIN_KOTOR_UNIT', tebal=1), K+'SUSUT_RUSAK_UNIT', K+'RABAT_PER_UNIT', K+'HARGA_BELI_NETO',
                                       K+'SUPPLIER_INCOME_UNIT', K+'NILAI_BERSIH_TARGET', B(K+'MARGIN_UNIT_BARU', tebal=1)])),
 ('Unit Economics', 'PER UNIT', ('LABA PER LINI USAHA (ANALISIS)', [K+'LABA_BEKAS', K+'LABA_PART', K+'LABA_BENGKEL', B(K+'LABA_KOTOR_DILER', tebal=1)])),
]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = set()
SARING = {}
BULANAN = {K + x for x in 'SPK_TERBUKA HARGA_DAFTAR HARGA_PEROLEHAN HARI_STOK_TAMBAH UNIT_ENTRY_HARI'.split()}
TOTAL = {i: '' for i in [K + x for x in 'HARGA_DAFTAR HARGA_PEROLEHAN HARI_STOK_TAMBAH UNIT_ENTRY_HARI PENGAMAN_TOTAL SELISIH_TERIMA TITIK_PESAN_SKU LAJU_JUAL_HARI '
                                         'HARI_STOK RABAT_PCT PORSI_KANAL UTIL_MEKANIK REFUND_PER_UNIT BIAYA_MEKANIK_UNIT SELISIH_BBN_UNIT BIAYA_MASUK_TOTAL '
                                         'BUNGA_STOK_UNIT HC_MEKANIK HARGA_NETO_UNIT MARGIN_KOTOR_UNIT SUSUT_RUSAK_UNIT RABAT_PER_UNIT HARGA_BELI_NETO '
                                         'SUPPLIER_INCOME_UNIT NILAI_BERSIH_TARGET MARGIN_UNIT_BARU'.split()]}
TOTAL.update({i: 'akhir' for i in [K + x for x in 'KOMITMEN_PO PIUTANG_RABAT PERSEDIAAN_RP NILAI_STOK_LAMA NILAI_USANG_BERSIH SALDO_WHOLESALE PIUTANG_USAHA'.split()]})
FORMAT = {K+'HARI_STOK': '0.0', K+'LAJU_JUAL_HARI': '#,##0.00', K+'UNIT_ENTRY_HARI': '0.0', K+'JAM_PER_ENTRY': '0.0', K+'VOLUME_FAKTUR': '#,##0.00',
          K+'VOL_TEREALISASI': '#,##0.00', K+'TERJUAL_JASA': '#,##0.0', K+'USULAN_BELI': '#,##0.00', K+'TITIK_PESAN_SKU': '#,##0.00', K+'HC_MEKANIK': '0.0',
          K+'RABAT_PER_UNIT': '#,##0.00', K+'HARGA_BELI_NETO': '#,##0.00', K+'SUSUT_RUSAK_UNIT': '#,##0.00', K+'SUPPLIER_INCOME_UNIT': '#,##0.00',
          K+'BIAYA_MEKANIK_UNIT': '#,##0.00', K+'BUNGA_STOK_UNIT': '#,##0.00', K+'NILAI_BERSIH_TARGET': '#,##0.00', K+'MARGIN_UNIT_BARU': '#,##0.00'}
LABEL = {K+'REFUND_PER_UNIT': 'Refund leasing per unit', K+'HARGA_PEROLEHAN': 'Harga faktur prinsipal atau nilai appraisal unit bekas'}
CATATAN = [
 'Data REKAAN. Paket ini TIDAK punya kunci hitung tangan; buktinya Excel lawan mesin hitung dan uji ubah asumsi.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Volume pesan = SPK terbuka x konversi SPK ke faktur. Volume jual = volume pesan x pemenuhan (ketersediaan unit atau suku cadang).',
 'Harga beli = harga faktur prinsipal atau nilai appraisal + ongkos masuk + biaya masuk (PDI, rekondisi, selisih BBN aktual terhadap BBN dalam harga OTR).',
 'Unit baru dibiayai wholesale financing sebesar porsi saldo persediaan; bunganya dari saldo awal bulan dan masuk beban keuangan.',
 'Bengkel: jam terjual = unit masuk per hari x hari kalender x jam per unit. Mekanik dihitung sebagai karyawan bulanan kelompok penjualan dari jam hadir.',
 'Refund leasing dicatat sebagai jasa pendukung (volume = unit leasing per hari x hari, tarif = nilai pembiayaan x persen refund), jadi masuk pendapatan usaha.',
 'Persediaan dinilai rata-rata tertimbang bulanan. Rabat target, klaim saat terima, dan kompensasi harga mengurangi nilai persediaan.',
 'Biaya gudang dibebankan ke beban pokok bulan itu. Listrik, air, dan pemeliharaan alat punya bagian yang mengikuti jam alat. Maret SPK turun, sehingga sebagian biaya tetap menjadi kapasitas menganggur.',
 'Stok opname, rabat diterima, dan jam ditagih adalah baris aktual: kosong di bulan rencana, sehingga cek pembandingnya tidak ditampilkan.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_rangka = dict(zip(('BARIS', 'BLOK'), UT.lengkapi(*U.rangka(E1.PENDAPATAN, E1.BEBAN_POKOK, E1.PERSEDIAAN, E1.BEBAN_JUAL_LAIN), E1.KEUANGAN_LAIN, E1.ASET_LANCAR_LAIN, E1.LIAB_LAIN)))
_khusus = dict(BARIS=BARIS, SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, LEBUR=LEBUR, SARING=SARING, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(U.gabung(U, _rangka, UT, E1, _khusus))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    U.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket OPS-34 fase 6, mesin hitung berdimensi')
