"""Susunan workbook OPS-31 (perdagangan busana multikanal rekaan): lapis khusus dan skenario, di atas lapis umum dan engine E1.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e1.py.
Skenario: back test tiga bulan `backtest/OPS-31/masukan`, yang punya kunci hitung tangan.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e1 as E1
from susunan_umum import A, B, R, T
from datetime import date

ENTITAS = 'PERDAGANGAN BUSANA MULTIKANAL REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.OPS31.'
E = 'L2.E1.'

# uang muka kepada prinsipal diisi lewat lapis khusus; dijadikan baris rumus supaya saldo pembukanya terbaca dari SALDO AWAL
BARIS = {E+'UM_PRINSIPAL': dict(tipe='RUMUS', rumus='L3.OPS31.UANG_MUKA_VENDOR[r]')}

SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'PENJUALAN', '^', [K+'PERMINTAAN_PCS', K+'ALOKASI_TEPAT_PCT', K+'HARGA_DAFTAR', K+'MARKDOWN_RATE', K+'MARGIN_DS_PCT']),
 ('Asumsi', 'PENJUALAN', E+'RETUR_PCT', [K+'RETUR_ONLINE_PCT', K+'LAYAK_RETUR_ONLINE', K+'KOMISI_MARKETPLACE', K+'ONGKIR_SUBSIDI_UNIT', K+'JUMLAH_COUNTER', K+'SPG_PER_COUNTER']),
 ('Asumsi', 'PEMBELIAN DAN STOK', '^', [K+'LEAD_TIME_PRINSIPAL', K+'SIKLUS_PESAN_SKU', K+'HARI_PENGAMAN_DASAR', K+'HARI_STOK_TAMBAH', K+'SELISIH_OPNAME_PCT', K+'RUSAK_TERIMA_PCT', K+'KURANG_TERIMA_PCT',
                                        K+'HARGA_BELI_VENDOR', K+'ONGKOS_KIRIM_MASUK', K+'PORSI_TRANSFER', K+'ONGKOS_TRANSFER', K+'NRV_POTONGAN']),
 ('Asumsi', 'PRINSIPAL', E+'HARI_TAGIH_KLAIM', [K+'UANG_MUKA_VENDOR']),
 ('Penjualan', 'VOLUME', '^', [K+'POTONGAN_GABUNGAN']),
 ('Penjualan', 'BIAYA SALURAN', None, [K+'BEBAN_SALURAN_LAIN', K+'HC_SPG_TOTAL']),
 ('Operasi', 'RENCANA PEMBELIAN DAN STOK UNIT', '^', [K+'PENGAMAN_TOTAL', K+'SELISIH_TERIMA']),
 ('Operasi', 'RENCANA PEMBELIAN DAN STOK UNIT', None, [K+'LAJU_JUAL_HARI', K+'HARI_STOK', K+'SELL_THROUGH']),
 ('Operasi', 'NILAI PEMBELIAN DAN PENGURANGNYA', '^', [K+'BIAYA_TRANSFER_UNIT']),
]
SISIP_BLOK = [
 ('Unit Economics', '^', ('PER PCS', [K+'HARGA_NETO_UNIT', K+'HPP_PER_PCS', B(K+'MARGIN_KOTOR_UNIT', tebal=1), K+'MARGIN_REALISASI_MUSIM', K+'SUSUT_RUSAK_UNIT', K+'BIAYA_SALURAN_PCS', K+'PORSI_KANAL'])),
]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = set()
SARING = {}
BULANAN = {K+'PERMINTAAN_PCS', K+'HARGA_DAFTAR', K+'HARI_STOK_TAMBAH', K+'HARGA_BELI_VENDOR', K+'UANG_MUKA_VENDOR'}
TOTAL = {i: '' for i in [K + x for x in 'HARGA_NETO_UNIT HPP_PER_PCS MARGIN_KOTOR_UNIT MARGIN_REALISASI_MUSIM SUSUT_RUSAK_UNIT BIAYA_SALURAN_PCS PORSI_KANAL LAJU_JUAL_HARI HARI_STOK SELL_THROUGH '
                                         'HARGA_DAFTAR HARGA_BELI_VENDOR HARI_STOK_TAMBAH UANG_MUKA_VENDOR PENGAMAN_TOTAL HC_SPG_TOTAL'.split()]}
FORMAT = {K+'SPG_PER_COUNTER': '0.0', K+'HC_SPG_TOTAL': '0.0', K+'HARI_STOK': '0.0', K+'LAJU_JUAL_HARI': '#,##0.00', K+'HPP_PER_PCS': '#,##0.00'}
LABEL = {K+'UANG_MUKA_VENDOR': 'Uang muka pembelian kepada vendor, saldo akhir bulan', E+'UM_PRINSIPAL': 'Uang muka kepada prinsipal, saldo'}
CATATAN = [
 'Data rekaan. Angka sama dengan back test OPS-31 yang punya kunci hitung tangan.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Volume jual adalah permintaan kali porsi alokasi ukuran yang tepat, sebelum retur.',
 'Potongan penjualan adalah markdown ditambah margin department store pada kanal konsinyasi.',
 'Persediaan dinilai rata-rata tertimbang bulanan. Rabat, klaim saat terima, dan kompensasi penurunan harga mengurangi nilai persediaan.',
 'Biaya gudang dan layan seluruhnya dibebankan ke beban pokok bulan itu, tidak masuk persediaan.',
 'Listrik dan pemeliharaan alat gudang punya bagian yang mengikuti jam alat. Bagian dasar biaya gudang tetap jumlah per bulan.',
 'Target stok bulan terakhir memakai unit terjual bulan itu sendiri.',
 'Uang muka pelanggan, uang muka pemasok, uang muka kepada vendor, dan pajak tangguhan diisi sebagai saldo akhir bulan.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_rangka = dict(zip(('BARIS', 'BLOK'), UT.lengkapi(*U.rangka(E1.PENDAPATAN, E1.BEBAN_POKOK, E1.PERSEDIAAN, E1.BEBAN_JUAL_LAIN), E1.KEUANGAN_LAIN, E1.ASET_LANCAR_LAIN, E1.LIAB_LAIN)))
_khusus = dict(BARIS=BARIS, SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, LEBUR=LEBUR, SARING=SARING, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(U.gabung(U, _rangka, UT, E1, _khusus))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    U.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket OPS-31 fase 6, mesin hitung berdimensi')
