"""Susunan workbook OPS-33 (restoran rekaan dengan dapur sentral dan gudang bahan, TIGA ENGINE): dapur dan menu (engine E2, BOM: persiapan
dapur sentral, masak dapur outlet, rakit dan kemas), kursi dan meja (engine E5, kapasitas per satuan waktu: cover dine-in), dan gudang bahan
(engine E1, persediaan: daging dan ayam beku, sayur dan buah segar, bahan kering dan bumbu) dalam satu workbook: sheet per engine, satu set tiga
laporan.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e2.py, susunan_e5.py,
dan susunan_e1.py (dipakai apa adanya); penggabung multi-engine di susunan_multi.py (lihat MULTI-ENGINE.md). Skenario: data REKAAN tiga bulan
`backtest/OPS-33/masukan` (skenario_ops33/tulis_masukan.py). Paket ini TIDAK punya kunci hitung tangan; aliran gudang ke dapur (kiriman,
harga transfer, eliminasi, laba) dihitung tangan di backtest/uji_ops33.py. Bukti workbook: Excel lawan mesin dan uji ubah asumsi
(uji_ops33.sh, uji_ubah_ops33.py). Baris AKTUAL lapis khusus dan CEK yang merujuknya tidak ditampilkan (semua bulan BP).
Peta bahan dapur -> produk gudang (L3.OPS33.PRODUK_ASAL) adalah teks anggota; rumus kiriman dan harga transfer dibentuk menurut peta saat
workbook dibangun (seperti atribut anggota lain), jadi mengubah peta butuh bangun ulang workbook. Harga transfer mengikuti biaya gudang secara
hidup di Excel.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e1 as E1M, susunan_e2 as E2M, susunan_e5 as E5M, susunan_multi as MM
from susunan_umum import B, C, R, T
from datetime import date

ENTITAS = 'RESTORAN REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K, E1, E2, E5 = 'L3.OPS33.', 'L2.E1.', 'L2.E2.', 'L2.E5.'
S2, S5, S1 = 'Dapur', 'Ruang Makan', 'Gudang'       # sheet 'Asumsi Dapur', 'Operasi Ruang Makan', 'Penjualan Gudang', dan seterusnya
A2, A5, A1 = 'Asumsi ' + S2, 'Asumsi ' + S5, 'Asumsi ' + S1

CEK_L3 = ['CEK_TRANSFER_RP', 'CEK_BAHAN_KELUAR_MASUK']
NAMA_CEK = {'CEK_TRANSFER_RP': 'Cek penjualan gudang ke dapur = pembelian bahan internal dapur (lapis khusus)',
            'CEK_BAHAN_KELUAR_MASUK': 'Cek kuantitas keluar gudang = beli bahan internal dapur (lapis khusus)'}
BARIS = {C + 'O33_' + x: R(f'BULAT(ABS({K}{x}))', NAMA_CEK[x], tipe='CEK') for x in CEK_L3}
SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 # dapur dan menu (E2)
 (A2, 'PENJUALAN', '^', [K+'HARGA_MENU', K+'DISKON_PROMO_PCT', K+'VOID_PCT', K+'PORSI_PER_COVER', K+'TRANSAKSI_TAKE_AWAY', K+'PORSI_TX_TA',
                         K+'TRANSAKSI_DELIVERY', K+'PORSI_TX_DLV', K+'KOMISI_PLATFORM_PCT']),
 (A2, 'KAPASITAS DAN JAM', '^', [K+'KAP_PREP_JAM', K+'LINI_STASIUN', K+'JAM_SHIFT_DAPUR', K+'SHIFT_DAPUR', K+'HENTI_STASIUN', K+'KRU_PER_LINI',
                                 K+'JAM_KRU_PORSI', K+'LOSS_PREP_PCT', K+'UTIL_NORMAL_DAPUR']),
 (A2, 'RESEP', '^', [K+'GRAMASI', K+'OVERPORSI_PCT']),
 (A2, 'HARGA BAHAN DAN ENERGI', '^', [K+'HARGA_TRANSFER', K+'HARGA_ENERGI_DAPUR', K+'ENERGI_PORSI']),
 (A2, 'OVERHEAD PABRIK, BAGIAN DASAR PER BULAN', '^', [K+'PEML_ALAT_DAPUR', K+'MUTU_HIGIENE', K+'AIR_DAPUR']),
 ('Penjualan ' + S2, 'VOLUME', '^', [K+'VOL_DINE_IN', K+'VOL_TAKE_AWAY', K+'VOL_DELIVERY']),
 ('Penjualan ' + S2, 'PENDAPATAN', None, [K+'KOMISI_PLATFORM']),
 # kursi dan meja (E5)
 (A5, 'KAPASITAS', '^', [K+'KURSI', K+'KURSI_TUTUP', K+'HARI_TUTUP_OUTLET', K+'JAM_BUKA', K+'JAM_DUDUK', K+'OKUPANSI_NORMAL_KURSI']),
 (A5, 'PERMINTAAN DAN TARIF', '^', [K+'TRANSAKSI_DINE_IN', K+'COVER_PER_TX', K+'BIAYA_LAYANAN_COVER']),
 (A5, 'BAHAN DAN ENERGI', '^', [K+'PAKAI_PERLENGKAPAN', K+'HARGA_PERLENGKAPAN']),
 (A5, 'OVERHEAD OPERASI, BAGIAN DASAR PER BULAN', '^', [K+'LISTRIK_RUANG_MAKAN', K+'AIR_RUANG_MAKAN', K+'PEML_RUANG_MAKAN', K+'KEBERSIHAN_RUANG']),
 ('Penjualan ' + S5, 'PERMINTAAN DAN OKUPANSI', '^', [K+'PERMINTAAN_COVER', K+'PUTARAN_KURSI']),
 # gudang bahan (E1)
 (A1, 'PENJUALAN', '^', [K+'PEMENUHAN_DAPUR', K+'PORSI_TRANSFER_DAPUR', K+'HARGA_JUAL_TRANSFER']),
 (A1, 'PEMBELIAN DAN STOK', '^', [K+'HARGA_BELI_KG', K+'TOLAK_TERIMA_PCT', K+'LEAD_TIME_BAHAN', K+'SIKLUS_PESAN_BAHAN', K+'HARI_PAR_LEVEL', K+'WASTE_PCT',
                                  K+'HAPUS_UMUR_PCT']),
 (A1, 'PRINSIPAL', '^', [K+'PORSI_PEMASOK']),
 (A1, 'KAPASITAS GUDANG DAN TOKO', None, [K+'UTIL_NORMAL_GUDANG']),
 (A1, 'BIAYA GUDANG, BAGIAN DASAR PER BULAN', '^', [K+'LISTRIK_RUANG_DINGIN', K+'PEML_PENDINGIN', K+'KEAMANAN_GUDANG', K+'MUTU_OPNAME', K+'ASURANSI_STOK']),
 ('Penjualan ' + S1, 'VOLUME', '^', [K+'KIRIM_KE_DAPUR']),
 # biaya bersama lapis umum dibagi ke tiga engine
 ('Asumsi', 'SDM', None, [K+'PORSI_BERSAMA_DAPUR', K+'PORSI_BERSAMA_RUANG_MAKAN', K+'PORSI_BERSAMA_GUDANG']),
 # cek
 ('Cek', MM.BLOK_CEK, None, [K + x for x in CEK_L3]),
 ('Cek', 'HITUNGAN', None, [C + 'O33_' + x for x in CEK_L3]),
]
JM = 'INDIKATOR RESTORAN (LAPIS KHUSUS)'
KPI = [K+'TRANSAKSI_TOTAL', K+'PENDAPATAN_USAHA', K+'AVG_CHEQUE', K+'FOOD_COST_AKTUAL', K+'FOOD_COST_PCT_AKTUAL', K+'FOOD_COST_PER_TX', K+'BIAYA_RESEP_PORSI',
       K+'FOOD_COST_TEORETIS', K+'SELISIH_FOOD_COST', K+'PRIME_COST_PCT', K+'BEBAN_KRU', K+'LABOUR_PER_TX', K+'REVPASH', K+'OKUPANSI_KURSI', K+'TAMU_PERGI']
SISIP_BLOK = [('Unit Economics', '^', (JM, KPI))]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
BULANAN = {K + x for x in 'TRANSAKSI_DINE_IN TRANSAKSI_TAKE_AWAY TRANSAKSI_DELIVERY HARGA_BELI_KG KURSI_TUTUP HARI_TUTUP_OUTLET'.split()} | {E2 + 'HARGA_LOKAL'}
TOTAL = {K + x: '' for x in ('HARGA_MENU PORSI_PER_COVER PORSI_TX_TA PORSI_TX_DLV KAP_PREP_JAM LINI_STASIUN JAM_SHIFT_DAPUR SHIFT_DAPUR KRU_PER_LINI JAM_KRU_PORSI '
                             'GRAMASI HARGA_TRANSFER HARGA_ENERGI_DAPUR ENERGI_PORSI KURSI KURSI_TUTUP HARI_TUTUP_OUTLET JAM_BUKA JAM_DUDUK COVER_PER_TX '
                             'BIAYA_LAYANAN_COVER PAKAI_PERLENGKAPAN HARGA_PERLENGKAPAN PUTARAN_KURSI HARGA_JUAL_TRANSFER HARGA_BELI_KG LEAD_TIME_BAHAN '
                             'SIKLUS_PESAN_BAHAN HARI_PAR_LEVEL AVG_CHEQUE BIAYA_RESEP_PORSI FOOD_COST_PER_TX LABOUR_PER_TX REVPASH').split()}
TOTAL.update({K + x: 'jumlah' for x in 'TRANSAKSI_DINE_IN TRANSAKSI_TAKE_AWAY TRANSAKSI_DELIVERY VOL_DINE_IN VOL_TAKE_AWAY VOL_DELIVERY KOMISI_PLATFORM PERMINTAAN_COVER '
                                         'KIRIM_KE_DAPUR TRANSAKSI_TOTAL PENDAPATAN_USAHA FOOD_COST_AKTUAL FOOD_COST_TEORETIS SELISIH_FOOD_COST TAMU_PERGI'.split()})
FORMAT = {K+'PORSI_PER_COVER': '0.00', K+'PORSI_TX_TA': '0.00', K+'PORSI_TX_DLV': '0.00', K+'GRAMASI': '0.000', K+'JAM_KRU_PORSI': '0.000',
          K+'ENERGI_PORSI': '0.000', K+'COVER_PER_TX': '0.0', K+'JAM_DUDUK': '0.00', K+'PUTARAN_KURSI': '0.00', K+'PAKAI_PERLENGKAPAN': '0.00',
          K+'KIRIM_KE_DAPUR': '#,##0.00', K+'HARGA_TRANSFER': '#,##0.00', K+'HARGA_JUAL_TRANSFER': '#,##0.00', K+'VOL_DINE_IN': '#,##0.0',
          K+'VOL_TAKE_AWAY': '#,##0.0', K+'VOL_DELIVERY': '#,##0.0', K+'FOOD_COST_PCT_AKTUAL': '0.0%', K+'PRIME_COST_PCT': '0.0%', K+'OKUPANSI_KURSI': '0.0%'}
LABEL = {K+'HARGA_TRANSFER': 'Harga transfer bahan dari gudang = biaya per unit produk asalnya (peta bahan dapur ke produk gudang)'}
CATATAN = [
 'Data REKAAN. Paket ini TIDAK punya kunci hitung tangan; angka dibuktikan sama dengan mesin hitung sel demi sel dan lolos uji ubah asumsi. Aliran gudang ke dapur (kiriman, harga transfer, eliminasi, selisih laba) dihitung tangan di uji back test terpisah.',
 'Tiga engine dalam satu entitas: dapur dan menu (BOM), kursi dan meja (kapasitas cover dine-in), dan gudang bahan (persediaan). Satu set laba rugi, neraca, dan arus kas.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Gudang tidak menjual ke luar: satu-satunya kanal gudang adalah dapur outlet (transfer internal). Kiriman gudang per produk = pembelian bahan dapur yang produk asalnya produk itu.',
 'Peta bahan dapur ke produk gudang: protein dari daging dan ayam beku, sayur dan buah dari sayur dan buah segar, bahan kering dan bumbu dari bahan kering dan bumbu. Susu dan minuman dasar serta kemasan dibeli langsung dari luar.',
 'Harga transfer = biaya rata-rata gudang, sehingga tidak ada laba antar-engine; penjualan gudang ke dapur dieliminasi sekali dari pendapatan dan beban pokok.',
 'Mengubah peta bahan ke produk gudang butuh bangun ulang workbook (rumus kiriman dan harga transfer dibentuk menurut peta); mengubah harga beli gudang langsung mengubah harga transfer.',
 'Volume dine-in menu = cover terlayani di ruang makan x porsi per cover; take-away dan delivery = transaksi x porsi per transaksi. Komisi aplikasi delivery masuk beban penjualan dapur.',
 'Biaya SDM dan penyusutan bertujuan pabrik di lapis umum dibagi ke dapur, ruang makan, dan gudang menurut porsi biaya bersama (jumlahnya 100%, cek di sheet Cek).',
 'Overhead tetap dibebankan sampai utilisasi normal; sisanya beban kapasitas menganggur.',
 'Target stok bulan terakhir memakai volume bulan itu sendiri.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_khusus = dict(BARIS=BARIS, SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(MM.gabung(U, [(E2M, S2, MM.spek(E2M, 'JUAL_KHUSUS')), (E5M, S5, MM.spek(E5M)), (E1M, S1, MM.spek(E1M))], _khusus, UT=UT))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    MM.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket OPS-33, mesin hitung berdimensi')
