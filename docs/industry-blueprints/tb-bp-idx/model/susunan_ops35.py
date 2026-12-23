"""Susunan workbook OPS-35 (distributor barang teknik industri rekaan: barang impor dijual lewat penawaran ke pabrik, proyek, dan stockist):
lapis khusus dan skenario, di atas lapis umum dan engine E1.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e1.py
(blok pembelian valuta asing dan bea masuk dipakai di sini).
Skenario: data REKAAN tiga bulan `backtest/OPS-35/masukan` (skenario_ops35/tulis_masukan.py). Paket ini TIDAK punya kunci hitung tangan.
Baris AKTUAL lapis khusus (stok opname, unit faktur, PO pemasok, biaya impor dibayar) dan baris CEK yang merujuknya tidak ditampilkan: semua bulan berstatus BP.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e1 as E1
from susunan_umum import A, B, R, T
from datetime import date

ENTITAS = 'DISTRIBUTOR BARANG TEKNIK REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.OPS35.'
E = 'L2.E1.'

# uang muka kepada pemasok diisi lewat lapis khusus; dijadikan baris rumus supaya saldo pembukanya terbaca dari SALDO AWAL (pola OPS-31)
BARIS = {E+'UM_PRINSIPAL': dict(tipe='RUMUS', rumus='L3.OPS35.UANG_MUKA_PEMASOK[r]')}

SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'PENJUALAN', '^', [K+'UNIT_RFQ', K+'HIT_RATE', K+'MARKUP_TARGET', K+'DISKON_PO', K+'PEMENUHAN_STOK', K+'PORSI_TAHAN_KREDIT']),
 ('Asumsi', 'PENGIRIMAN', '^', [K+'DROP_RUTE', K+'PORSI_ARMADA_SENDIRI', K+'KM_RUTE', K+'BBM_KM', K+'JAM_TRIP', K+'TOL_PER_TRIP']),
 ('Asumsi', 'PEMBELIAN DAN STOK', '^', [K+'HARGA_USD_PEMASOK', K+'KURS_PENAWARAN', K+'BEA_PUNGUTAN_PCT', K+'FREIGHT_UNIT', K+'PPJK_UNIT',
                                        K+'LEAD_TIME_PRINSIPAL', K+'SIKLUS_PESAN_SKU', K+'HARI_PENGAMAN_DASAR', K+'HARI_STOK_TAMBAH', K+'SELISIH_OPNAME_PCT',
                                        K+'RUSAK_TERIMA_PCT', K+'KURANG_TERIMA_PCT', K+'PORSI_UMUR_LAMA', K+'NRV_POTONGAN', K+'PORSI_STOK_DIBIAYAI', K+'BUNGA_MODAL_KERJA']),
 ('Asumsi', 'PRINSIPAL', '^', [K+'RABAT_PRINSIPAL_PCT', K+'UANG_MUKA_PEMASOK']),
 ('Penjualan', 'VOLUME', '^', [K+'VOLUME_RFQ', K+'PEMENUHAN_GABUNG']),
 ('Penjualan', 'VOLUME', None, [K+'VOL_TEREALISASI', K+'FILL_RATE']),
 ('Penjualan', 'PENDAPATAN', '^', [K+'LANDED_ASUMSI', K+'HARGA_JUAL_PENAWARAN']),
 ('Penjualan', 'PENDAPATAN', None, [B(K+'PENDAPATAN_NETO', tebal=1), K+'RETUR_RP', K+'PENJUALAN_TERTAHAN']),
 ('Penjualan', 'PENGIRIMAN', None, [K+'BIAYA_KIRIM_TOTAL', K+'DROP_SIZE', K+'UTIL_MUATAN', K+'KIRIM_PER_DROP', K+'KIRIM_PER_UNIT', K+'JAM_AWAK_UNIT']),
 ('Operasi', 'RENCANA PEMBELIAN DAN STOK UNIT', '^', [K+'PENGAMAN_TOTAL', K+'SELISIH_TERIMA']),
 ('Operasi', 'RENCANA PEMBELIAN DAN STOK UNIT', None, [K+'USULAN_BELI', K+'TITIK_PESAN_SKU', K+'LAJU_JUAL_HARI', K+'HARI_STOK']),
 ('Operasi', 'NILAI PEMBELIAN DAN PENGURANGNYA', None, [K+'LANDED_AKTUAL', K+'SELISIH_KURS_LANDED', K+'LABA_RUGI_KURS', K+'BIAYA_IMPOR_ALOKASI',
                                                        K+'NILAI_MASUK', K+'KOMITMEN_PO']),
 ('Operasi', 'PERSEDIAAN BARANG DAGANG', None, [K+'PERSEDIAAN_RP', K+'HPP_BARANG_TOTAL', K+'NILAI_SUSUT', K+'NILAI_STOK_LAMA', K+'NILAI_USANG_BERSIH']),
 ('Operasi', 'KLAIM DAN PIUTANG PRINSIPAL', None, [K+'UANG_MUKA_TOTAL']),
 ('MK dan Pajak', 'PIUTANG', None, [K+'PIUTANG_USAHA', K+'SIKLUS_KAS']),
]
SISIP_BLOK = [
 ('Unit Economics', '^', ('PER UNIT', [K+'RABAT_PER_UNIT', K+'HARGA_BELI_NETO', K+'SUPPLIER_INCOME_UNIT_P', K+'SUSUT_RUSAK_UNIT'])),
 ('Unit Economics', 'PER UNIT', ('MARGIN (ANALISIS)', [B(K+'GROSS_MARGIN_RP', tebal=1), B(K+'MARGIN_PER_ORDER', tebal=1)])),
]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = set()
SARING = {}
BULANAN = {K + x for x in 'UNIT_RFQ HARI_STOK_TAMBAH UANG_MUKA_PEMASOK'.split()}
TOTAL = {i: '' for i in [K + x for x in 'HIT_RATE MARKUP_TARGET DISKON_PO PEMENUHAN_STOK PORSI_TAHAN_KREDIT HARI_STOK_TAMBAH PEMENUHAN_GABUNG FILL_RATE LANDED_ASUMSI '
                                         'HARGA_JUAL_PENAWARAN DROP_SIZE UTIL_MUATAN KIRIM_PER_DROP KIRIM_PER_UNIT JAM_AWAK_UNIT PENGAMAN_TOTAL SELISIH_TERIMA '
                                         'TITIK_PESAN_SKU LAJU_JUAL_HARI HARI_STOK LANDED_AKTUAL SELISIH_KURS_LANDED SIKLUS_KAS RABAT_PER_UNIT HARGA_BELI_NETO '
                                         'SUPPLIER_INCOME_UNIT_P SUSUT_RUSAK_UNIT'.split()]}
TOTAL.update({i: 'akhir' for i in [K + x for x in 'UANG_MUKA_PEMASOK KOMITMEN_PO PERSEDIAAN_RP NILAI_STOK_LAMA NILAI_USANG_BERSIH UANG_MUKA_TOTAL PIUTANG_USAHA'.split()]})
FORMAT = {K+'HARI_STOK': '0.0', K+'LAJU_JUAL_HARI': '#,##0.00', K+'VOLUME_RFQ': '#,##0.00', K+'VOL_TEREALISASI': '#,##0.00', K+'USULAN_BELI': '#,##0.00',
          K+'TITIK_PESAN_SKU': '#,##0.00', K+'RABAT_PER_UNIT': '#,##0.00', K+'HARGA_BELI_NETO': '#,##0.00', K+'SUSUT_RUSAK_UNIT': '#,##0.00',
          K+'SUPPLIER_INCOME_UNIT_P': '#,##0.00', K+'LANDED_ASUMSI': '#,##0.00', K+'HARGA_JUAL_PENAWARAN': '#,##0.00', K+'LANDED_AKTUAL': '#,##0.00',
          K+'SELISIH_KURS_LANDED': '#,##0.00', K+'HARGA_USD_PEMASOK': '#,##0.00', K+'BBM_KM': '0.00', K+'JAM_AWAK_UNIT': '0.0000', K+'DROP_SIZE': '#,##0.0',
          K+'KIRIM_PER_DROP': '#,##0.00', K+'KIRIM_PER_UNIT': '#,##0.00', K+'SIKLUS_KAS': '0.0'}
LABEL = {K+'LABA_RUGI_KURS': 'Selisih kurs atas pembelian (analisis; sudah termasuk harga beli)', K+'UANG_MUKA_PEMASOK': 'Uang muka atau LC kepada pemasok, saldo akhir bulan',
         E+'UM_PRINSIPAL': 'Uang muka kepada pemasok, saldo'}
CATATAN = [
 'Data REKAAN. Paket ini TIDAK punya kunci hitung tangan; buktinya Excel lawan mesin hitung dan uji ubah asumsi.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Volume pesan = unit RFQ x hit rate. Volume jual = volume pesan x pemenuhan dari stok x (1 - porsi pesanan ditahan karena kredit).',
 'Harga jual = landed cost penawaran x (1 + markup kanal). Landed cost penawaran = harga USD x kurs penawaran x (1 + bea) + freight + PPJK.',
 'Harga beli memakai kurs aktual bulan itu. Selisih kurs terhadap kurs penawaran ikut masuk nilai persediaan dan beban pokok, tidak dicatat sebagai laba rugi kurs.',
 'Persediaan dinilai rata-rata tertimbang bulanan. Rabat pemasok, klaim saat terima, dan kompensasi harga mengurangi nilai persediaan.',
 'Sebagian stok bearing dan valve dibiayai pinjaman modal kerja; bunganya dari saldo awal bulan dan masuk beban keuangan.',
 'Jam awak per trip diubah menjadi jam orang per unit aktivitas muat dan kirim, dan dibayar dengan tarif jam harian.',
 'Biaya gudang dibebankan ke beban pokok bulan itu. Listrik, air, dan pemeliharaan alat punya bagian yang mengikuti jam alat. Maret RFQ turun, sehingga sebagian biaya tetap menjadi kapasitas menganggur.',
 'Stok opname, unit faktur, PO pemasok, dan biaya impor dibayar adalah baris aktual: kosong di bulan rencana, sehingga cek pembandingnya tidak ditampilkan.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_rangka = dict(zip(('BARIS', 'BLOK'), UT.lengkapi(*U.rangka(E1.PENDAPATAN, E1.BEBAN_POKOK, E1.PERSEDIAAN, E1.BEBAN_JUAL_LAIN), E1.KEUANGAN_LAIN, E1.ASET_LANCAR_LAIN, E1.LIAB_LAIN)))
_khusus = dict(BARIS=BARIS, SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, LEBUR=LEBUR, SARING=SARING, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(U.gabung(U, _rangka, UT, E1, _khusus))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    U.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket OPS-35 fase 6, mesin hitung berdimensi')
