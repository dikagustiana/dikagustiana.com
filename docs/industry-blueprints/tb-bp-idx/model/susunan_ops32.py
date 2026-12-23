"""Susunan workbook OPS-32 (jaringan toko elektronik dan gadget rekaan, penjualan tunai dan cicilan, jasa servis): lapis khusus dan skenario, di atas lapis umum dan engine E1.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e1.py
(blok jasa pendukung dan garansi ditambahkan ke sana untuk paket ini; kosong di paket E1 lain).
Skenario: data REKAAN tiga bulan `backtest/OPS-32/masukan` (skenario_ops32/tulis_masukan.py). Paket ini TIDAK punya kunci hitung tangan.
Baris AKTUAL lapis khusus (stok opname, rabat diterima, tagihan pembiayaan menurut buku, HPP nomor seri) dan baris CEK yang merujuknya
tidak ditampilkan: semua bulan berstatus BP.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e1 as E1
from susunan_umum import A, B, R, T
from datetime import date

ENTITAS = 'JARINGAN TOKO ELEKTRONIK REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.OPS32.'
E = 'L2.E1.'

BARIS = {}
SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'PENJUALAN', '^', [K+'JUMLAH_TOKO', K+'UNIT_PER_TOKO_MODEL', K+'HARGA_DAFTAR', K+'DISKON_PELANGGAN']),
 ('Asumsi', 'PENJUALAN', None, [K+'MDR_PCT', K+'SUBSIDI_CICILAN_UNIT', K+'UANG_MUKA_PCT', K+'ATTACH_RATE', K+'TARIF_PAKET', K+'JAM_TEKNISI', K+'JAM_TEKNISI_BULAN',
                                K+'SUKU_CADANG_UNIT', K+'UNIT_SERVIS_GARANSI', K+'KIRIM_SERVIS_UNIT']),
 ('Asumsi', 'PEMBELIAN DAN STOK', '^', [K+'LEAD_TIME_PRINSIPAL', K+'SIKLUS_PESAN_SKU', K+'HARI_PENGAMAN_DASAR', K+'HARI_STOK_TAMBAH', K+'RUSAK_TERIMA_PCT', K+'KURANG_TERIMA_PCT',
                                        K+'SELISIH_OPNAME_PCT', K+'PORSI_UMUR_LAMA', K+'PENURUNAN_HARGA_UNIT']),
 ('Asumsi', 'PRINSIPAL', '^', [K+'CAPAI_TARGET', K+'TARIF_RABAT_TARGET', K+'INSENTIF_TARGET_UNIT', K+'PP_DITERIMA_UNIT', K+'HARI_TAGIH']),
 ('Penjualan', 'VOLUME', '^', [K+'UNIT_PESAN_MODEL']),
 ('Penjualan', 'VOLUME', None, [K+'VOL_TEREALISASI', K+'VOLUME_PER_TOKO']),
 ('Penjualan', 'PENDAPATAN', None, [B(K+'PENDAPATAN_NETO', tebal=1), K+'PORSI_KANAL']),
 ('Penjualan', 'BIAYA SALURAN', None, [K+'SUBSIDI_CICILAN', B(K+'BEBAN_BAYAR', tebal=1), K+'TAGIHAN_LEASING']),
 ('Penjualan', 'JASA PENDUKUNG', '^', [K+'VOL_PAKET', K+'BIAYA_PAKET']),
 ('Penjualan', 'JASA PENDUKUNG', None, [B(K+'PENDAPATAN_JASA', tebal=1), K+'BIAYA_TEKNISI_JASA', K+'MARGIN_PAKET']),
 ('Penjualan', 'GARANSI DAN SERVIS', '^', [K+'GARANSI_DARI_SERVIS']),
 ('Operasi', 'RENCANA PEMBELIAN DAN STOK UNIT', '^', [K+'PENGAMAN_TOTAL', K+'SELISIH_TERIMA']),
 ('Operasi', 'RENCANA PEMBELIAN DAN STOK UNIT', None, [K+'USULAN_BELI', K+'TITIK_PESAN_SKU', K+'LAJU_JUAL_HARI', K+'HARI_STOK']),
 ('Operasi', 'NILAI PEMBELIAN DAN PENGURANGNYA', None, [K+'NILAI_MASUK', K+'KOMITMEN_PO']),
 ('Operasi', 'PERSEDIAAN BARANG DAGANG', '^', [K+'PP_KUM_UNIT', K+'NRV_MODEL_LAMA']),
 ('Operasi', 'PERSEDIAAN BARANG DAGANG', None, [K+'HPP_BARANG_TOTAL', K+'NILAI_SUSUT', B(K+'PERSEDIAAN_RP', tebal=1), K+'NILAI_STOK_LAMA', K+'EKSPOSUR_MODEL_LAMA',
                                               K+'PENYISIHAN_NILAI']),
 ('Operasi', 'KLAIM DAN PIUTANG PRINSIPAL', '^', [K+'RABAT_PCT']),
 ('Operasi', 'KLAIM DAN PIUTANG PRINSIPAL', None, [K+'NILAI_KLAIM', K+'PIUTANG_RABAT', K+'PENDAPATAN_PRINSIPAL_RP']),
 ('SDM dan Beban', 'SDM', '^', [K+'HC_TEKNISI']),
]
SISIP_BLOK = [
 ('Unit Economics', '^', ('PER UNIT', [K+'HARGA_NETO_UNIT', B(K+'MARGIN_KOTOR_UNIT', tebal=1), K+'SUSUT_RUSAK_UNIT', K+'RABAT_PER_UNIT', K+'HARGA_BELI_NETO',
                                       K+'SUPPLIER_INCOME_UNIT', K+'BIAYA_GARANSI_UNIT', B(K+'MARGIN_TRANSAKSI', tebal=1)])),
 ('Unit Economics', 'PER UNIT', ('PER KANAL DAN PIUTANG', [K+'BIAYA_BAYAR_UNIT', K+'PIUTANG_USAHA'])),
]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = set()
SARING = {}
BULANAN = {K + x for x in 'JUMLAH_TOKO UNIT_PER_TOKO_MODEL HARGA_DAFTAR HARI_STOK_TAMBAH PENURUNAN_HARGA_UNIT PP_DITERIMA_UNIT UNIT_SERVIS_GARANSI'.split()}
TOTAL = {i: '' for i in [K + x for x in 'JUMLAH_TOKO UNIT_PER_TOKO_MODEL HARGA_DAFTAR HARI_STOK_TAMBAH PENURUNAN_HARGA_UNIT PP_DITERIMA_UNIT VOLUME_PER_TOKO '
                                         'PENGAMAN_TOTAL SELISIH_TERIMA TITIK_PESAN_SKU LAJU_JUAL_HARI HARI_STOK NRV_MODEL_LAMA RABAT_PCT PORSI_KANAL BIAYA_PAKET '
                                         'GARANSI_DARI_SERVIS HC_TEKNISI HARGA_NETO_UNIT MARGIN_KOTOR_UNIT SUSUT_RUSAK_UNIT RABAT_PER_UNIT HARGA_BELI_NETO '
                                         'SUPPLIER_INCOME_UNIT BIAYA_GARANSI_UNIT MARGIN_TRANSAKSI BIAYA_BAYAR_UNIT'.split()]}
TOTAL.update({i: 'akhir' for i in [K + x for x in 'KOMITMEN_PO PERSEDIAAN_RP NILAI_STOK_LAMA EKSPOSUR_MODEL_LAMA PENYISIHAN_NILAI PIUTANG_RABAT PIUTANG_USAHA'.split()]})
FORMAT = {K+'HARI_STOK': '0.0', K+'LAJU_JUAL_HARI': '#,##0.00', K+'VOLUME_PER_TOKO': '#,##0.0', K+'HC_TEKNISI': '0.00', K+'JAM_TEKNISI': '0.0',
          K+'RABAT_PER_UNIT': '#,##0.00', K+'HARGA_BELI_NETO': '#,##0.00', K+'SUSUT_RUSAK_UNIT': '#,##0.00', K+'SUPPLIER_INCOME_UNIT': '#,##0.00',
          K+'BIAYA_GARANSI_UNIT': '#,##0.00', K+'MARGIN_TRANSAKSI': '#,##0.00', K+'BIAYA_BAYAR_UNIT': '#,##0.00', K+'HARGA_NETO_UNIT': '#,##0.00',
          K+'MARGIN_KOTOR_UNIT': '#,##0.00', K+'GARANSI_DARI_SERVIS': '0.000%', K+'NRV_MODEL_LAMA': '0.00%'}
LABEL = {K+'TAGIHAN_LEASING': 'Tagihan ke pembiayaan dan bank (analisis, bukan saldo neraca)', K+'HC_TEKNISI': 'Teknisi (masuk karyawan bulanan tambahan kelompok JUAL)'}
CATATAN = [
 'Data REKAAN. Paket ini TIDAK punya kunci hitung tangan; buktinya Excel lawan mesin hitung dan uji ubah asumsi.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Permintaan = unit terjual per toko per model dan kanal x jumlah toko. Volume jual = permintaan x pemenuhan stok.',
 'Kanal adalah cara bayar: tunai dan kartu, cicilan lewat perusahaan pembiayaan, dan cicilan kartu bank. MDR masuk biaya saluran; subsidi cicilan masuk beban penjualan khusus.',
 'Jasa (servis berbayar, garansi tambahan, pemasangan) = attach rate x unit terjual. Beban pokok jasa hanya suku cadang; gaji teknisi masuk SDM kelompok penjualan.',
 'Beban garansi pabrik = unit masuk servis x ongkos kirim ke service center.',
 'Persediaan dinilai rata-rata tertimbang bulanan. Rabat, klaim saat terima, dan price protection mengurangi nilai persediaan.',
 'Penyisihan = saldo persediaan x porsi stok melewati batas umur x (penurunan harga - price protection bulan itu) / harga beli.',
 'Biaya gudang seluruhnya dibebankan ke beban pokok bulan itu. Listrik, air, dan pemeliharaan alat punya bagian yang mengikuti jam alat.',
 'Februari toko kesembilan buka (perlengkapan toko baru dan sewa toko baru). Maret permintaan turun, sehingga sebagian biaya tetap gudang menjadi kapasitas menganggur.',
 'Tagihan ke pembiayaan dan bank adalah analisis arus bulan itu; saldo piutang di neraca dihitung dari hari tagih (DSO).',
 'Stok opname, rabat diterima, tagihan menurut buku pembantu, dan HPP nomor seri adalah baris aktual: kosong di bulan rencana, sehingga cek pembandingnya tidak ditampilkan.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_rangka = dict(zip(('BARIS', 'BLOK'), UT.lengkapi(*U.rangka(E1.PENDAPATAN, E1.BEBAN_POKOK, E1.PERSEDIAAN, E1.BEBAN_JUAL_LAIN), E1.KEUANGAN_LAIN, E1.ASET_LANCAR_LAIN, E1.LIAB_LAIN)))
_khusus = dict(BARIS=BARIS, SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, LEBUR=LEBUR, SARING=SARING, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(U.gabung(U, _rangka, UT, E1, _khusus))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    U.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket OPS-32 fase 6, mesin hitung berdimensi')
