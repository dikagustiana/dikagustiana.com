"""Susunan workbook OPS-36 (distributor perangkat TI rekaan, barang impor dalam USD): lapis khusus dan skenario, di atas lapis umum dan engine E1.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e1.py.
Skenario: data REKAAN tiga bulan `backtest/OPS-36/masukan` (skenario_ops36/tulis_masukan.py). Paket ini TIDAK punya kunci hitung tangan.
Harga beli USD, bea masuk, dan angkut impor diisi lapis khusus (masuk_ke HARGA_USD, BEA_PCT, ONGKOS_MASUK); kurs bulanan L1.1.KURS ditampilkan lewat blok engine PEMBELIAN DAN STOK (disusun sejak OPS-35).
Baris AKTUAL lapis khusus (stok opname, rabat diterima, faktur prinsipal, sell-out per nomor seri, BPP kartu seri) dan baris CEK yang merujuknya
tidak ditampilkan: semua bulan berstatus BP.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e1 as E1
from susunan_umum import A, B, R, T
from datetime import date

ENTITAS = 'DISTRIBUTOR PERANGKAT TI REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.OPS36.'
E = 'L2.E1.'

BARIS = {}
SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'PENJUALAN', '^', [K+'HARGA_DAFTAR', K+'DISKON_PELANGGAN', K+'PEMENUHAN_STOK', K+'PORSI_TAHAN_KREDIT', K+'RMA_PCT', K+'LAYAK_RMA_PCT',
                               K+'GARANSI_PCT_SERVIS']),
 ('Asumsi', 'PENGIRIMAN', '^', [K+'DROP_RUTE', K+'PORSI_ARMADA_SENDIRI', K+'KM_RUTE', K+'BBM_KM', K+'TOL_PER_TRIP', K+'JAM_TRIP']),
 ('Asumsi', 'PEMBELIAN DAN STOK', '^', [K+'HARGA_USD_PO', K+'KURS_ACUAN_PO', K+'BEA_IMPOR_PCT', K+'ANGKUT_IMPOR_UNIT', K+'LEAD_TIME_PRINSIPAL', K+'SIKLUS_PESAN_SKU',
                                        K+'HARI_PENGAMAN_DASAR', K+'HARI_STOK_TAMBAH', K+'RUSAK_TERIMA_PCT', K+'KURANG_TERIMA_PCT', K+'SELISIH_OPNAME_PCT',
                                        K+'PORSI_UMUR_LAMA', K+'NRV_POTONGAN']),
 ('Asumsi', 'PRINSIPAL', '^', [K+'TARGET_SELLIN', K+'TARIF_REBATE_TARGET', K+'MDF_UNIT', K+'BACKEND_BID_UNIT', K+'SELISIH_HARGA_PRINSIPAL', K+'PORSI_BERHAK_PP',
                               K+'KLAIM_RUSAK_DITERIMA', K+'KLAIM_DITOLAK_PCT', K+'HARI_TAGIH']),
 ('Penjualan', 'VOLUME', '^', [K+'PEMENUHAN_GABUNG']),
 ('Penjualan', 'VOLUME', None, [K+'VOLUME_JUAL', K+'VOL_TEREALISASI', K+'FILL_RATE', K+'LAJU_JUAL_HARI']),
 ('Penjualan', 'PENDAPATAN', None, [B(K+'PENDAPATAN_NETO', tebal=1), K+'PORSI_KANAL', K+'PENJUALAN_TERTAHAN']),
 ('Penjualan', 'PENGIRIMAN', '^', [K+'DROP_SIZE', K+'UTIL_MUATAN', K+'JAM_AWAK_UNIT']),
 ('Penjualan', 'PENGIRIMAN', None, [K+'BIAYA_KIRIM_TOTAL', K+'KIRIM_PER_DROP', K+'KIRIM_PER_UNIT', B(K+'BEBAN_KIRIM_GARANSI', tebal=1)]),
 ('Operasi', 'RENCANA PEMBELIAN DAN STOK UNIT', '^', [K+'PENGAMAN_TOTAL', K+'SELISIH_TERIMA']),
 ('Operasi', 'RENCANA PEMBELIAN DAN STOK UNIT', None, [K+'USULAN_BELI', K+'UNIT_KLAIM', K+'TITIK_PESAN_SKU', K+'HARI_STOK']),
 ('Operasi', 'NILAI PEMBELIAN DAN PENGURANGNYA', '^', [K+'HARGA_BELI_PO_RP', K+'LANDED_PO', K+'SELISIH_KURS_BAYAR', K+'PP_PER_UNIT']),
 ('Operasi', 'NILAI PEMBELIAN DAN PENGURANGNYA', None, [K+'LANDED_UNIT', K+'NILAI_MASUK', K+'KOMITMEN_PO']),
 ('Operasi', 'PERSEDIAAN BARANG DAGANG', None, [K+'HPP_BARANG_TOTAL', K+'NILAI_SUSUT', K+'KERUGIAN_RUSAK', B(K+'PERSEDIAAN_RP', tebal=1), K+'NILAI_STOK_LAMA',
                                               K+'NILAI_USANG_BERSIH']),
 ('Operasi', 'KLAIM DAN PIUTANG PRINSIPAL', '^', [K+'PENCAPAIAN_TARGET', K+'REBATE_RATE', K+'INSENTIF_TOTAL']),
 ('Operasi', 'KLAIM DAN PIUTANG PRINSIPAL', None, [K+'NILAI_KLAIM', K+'RABAT_HILANG', K+'KLAIM_TERBUKA', B(K+'PIUTANG_RABAT', tebal=1)]),
 ('MK dan Pajak', 'PIUTANG', None, [K+'PIUTANG_USAHA']),
 ('MK dan Pajak', 'UTANG USAHA', None, [K+'UTANG_USAHA_PRINSIPAL']),
]
SISIP_BLOK = [
 ('Unit Economics', '^', ('PER UNIT', [K+'HARGA_NETO_UNIT', K+'BPP_BERSIH_UNIT', B(K+'MARGIN_KOTOR_UNIT', tebal=1), K+'SUSUT_RUSAK_UNIT', K+'KEBOCORAN_UNIT',
                                       K+'RABAT_PER_UNIT', K+'HARGA_BELI_NETO', K+'SUPPLIER_INCOME_UNIT', K+'NILAI_BERSIH_TARGET'])),
 ('Unit Economics', 'PER UNIT', ('MODAL KERJA', [K+'SIKLUS_KAS'])),
]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = set()
SARING = {}
BULANAN = {K + x for x in 'HARGA_DAFTAR HARGA_USD_PO HARI_STOK_TAMBAH SELISIH_HARGA_PRINSIPAL'.split()}
TOTAL = {i: '' for i in [K + x for x in 'HARGA_DAFTAR HARGA_USD_PO HARI_STOK_TAMBAH SELISIH_HARGA_PRINSIPAL PEMENUHAN_GABUNG FILL_RATE '
                                                         'LAJU_JUAL_HARI PORSI_KANAL DROP_SIZE UTIL_MUATAN JAM_AWAK_UNIT KIRIM_PER_DROP KIRIM_PER_UNIT '
                                                         'PENGAMAN_TOTAL SELISIH_TERIMA TITIK_PESAN_SKU HARI_STOK HARGA_BELI_PO_RP LANDED_PO SELISIH_KURS_BAYAR '
                                                         'PP_PER_UNIT LANDED_UNIT PENCAPAIAN_TARGET REBATE_RATE INSENTIF_TOTAL HARGA_NETO_UNIT BPP_BERSIH_UNIT '
                                                         'MARGIN_KOTOR_UNIT SUSUT_RUSAK_UNIT KEBOCORAN_UNIT RABAT_PER_UNIT HARGA_BELI_NETO SUPPLIER_INCOME_UNIT '
                                                         'NILAI_BERSIH_TARGET SIKLUS_KAS'.split()]}
TOTAL.update({i: 'akhir' for i in [K + x for x in 'KOMITMEN_PO PERSEDIAAN_RP NILAI_STOK_LAMA NILAI_USANG_BERSIH KLAIM_TERBUKA PIUTANG_RABAT PIUTANG_USAHA '
                                         'UTANG_USAHA_PRINSIPAL'.split()]})
FORMAT = {'L1.1.KURS': '#,##0', K+'HARI_STOK': '0.0', K+'LAJU_JUAL_HARI': '#,##0.00', K+'JAM_AWAK_UNIT': '0.0000', K+'DROP_SIZE': '#,##0.0',
          K+'USULAN_BELI': '#,##0.00', K+'TITIK_PESAN_SKU': '#,##0.00', K+'UNIT_KLAIM': '#,##0.00', K+'VOL_TEREALISASI': '#,##0.00', K+'VOLUME_JUAL': '#,##0.00',
          K+'HARGA_USD_PO': '#,##0.00', K+'RABAT_PER_UNIT': '#,##0.00', K+'HARGA_BELI_NETO': '#,##0.00', K+'SUSUT_RUSAK_UNIT': '#,##0.00',
          K+'SUPPLIER_INCOME_UNIT': '#,##0.00', K+'KEBOCORAN_UNIT': '#,##0.00', K+'HARGA_NETO_UNIT': '#,##0.00', K+'BPP_BERSIH_UNIT': '#,##0.00',
          K+'MARGIN_KOTOR_UNIT': '#,##0.00', K+'NILAI_BERSIH_TARGET': '#,##0.00', K+'KIRIM_PER_DROP': '#,##0.00', K+'KIRIM_PER_UNIT': '#,##0.00',
          K+'LANDED_PO': '#,##0.00', K+'LANDED_UNIT': '#,##0.00', K+'HARGA_BELI_PO_RP': '#,##0.00', K+'SELISIH_KURS_BAYAR': '#,##0.00',
          K+'SIKLUS_KAS': '0.0', K+'PENCAPAIAN_TARGET': '0.00%', K+'REBATE_RATE': '0.000%', K+'PEMENUHAN_GABUNG': '0.00%', K+'FILL_RATE': '0.00%'}
LABEL = {'L1.1.KURS': 'Kurs Rp per USD', K+'PENJUALAN_TERTAHAN': 'Penjualan tertunda karena pesanan ditahan (analisis)',
         K+'KLAIM_TERBUKA': 'Klaim terbuka per prinsipal (sama dengan piutang prinsipal)', K+'NILAI_BERSIH_TARGET': 'Nilai bersih mengejar target per unit (analisis)'}
CATATAN = [
 'Data REKAAN. Paket ini TIDAK punya kunci hitung tangan; buktinya Excel lawan mesin hitung dan uji ubah asumsi.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Volume jual = pesanan x pemenuhan dari stok x (1 - porsi pesanan ditahan kredit kanal itu).',
 'Harga beli = harga USD x kurs bulan itu x (1 + bea masuk) + angkut impor per unit. Kurs acuan PO hanya untuk selisih kurs per unit (analisis).',
 'Rebate pembelian = pencapaian target sell-in x tarif rebate; MDF dihitung per unit terjual di semua kanal, backend special bid hanya atas unit kanal proyek special bid.',
 'Persediaan dinilai rata-rata tertimbang bulanan. Rabat, klaim saat terima, dan price protection mengurangi nilai persediaan.',
 'Biaya gudang seluruhnya dibebankan ke beban pokok bulan itu. Listrik, air, dan pemeliharaan alat punya bagian yang mengikuti jam alat.',
 'Februari: harga laptop dari prinsipal turun (price protection atas stok), rupiah melemah, stok perangkat jaringan ditambah untuk target sell-in.',
 'Maret permintaan turun, sehingga sebagian biaya tetap gudang menjadi kapasitas menganggur.',
 'Stok opname, rabat diterima, faktur prinsipal, sell-out per nomor seri, dan BPP kartu seri adalah baris aktual: kosong di bulan rencana, sehingga cek pembandingnya tidak ditampilkan.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_rangka = dict(zip(('BARIS', 'BLOK'), UT.lengkapi(*U.rangka(E1.PENDAPATAN, E1.BEBAN_POKOK, E1.PERSEDIAAN, E1.BEBAN_JUAL_LAIN), E1.KEUANGAN_LAIN, E1.ASET_LANCAR_LAIN, E1.LIAB_LAIN)))
_khusus = dict(BARIS=BARIS, SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, LEBUR=LEBUR, SARING=SARING, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(U.gabung(U, _rangka, UT, E1, _khusus))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    U.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket OPS-36 fase 6, mesin hitung berdimensi')
