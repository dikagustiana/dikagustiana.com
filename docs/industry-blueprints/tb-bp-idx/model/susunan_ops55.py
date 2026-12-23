"""Susunan workbook OPS-55 (taman rekreasi rekaan: kuota pengunjung harian dan slot venue acara; kanal loket, online, agen):
lapis khusus dan skenario, di atas lapis umum dan engine E5.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py, engine di susunan_e5.py (dipakai apa adanya).
Perluasan rangka tiga laporan memakai `perluas` dari susunan_ops40.py, sama dengan paket E5 lain.
Skenario: data REKAAN tiga bulan `backtest/OPS-55/masukan` (skenario_ops55/tulis_masukan.py).
Paket ini TIDAK punya kunci hitung tangan. Baris AKTUAL lapis khusus dan baris CEK yang merujuknya tidak ditampilkan: semua bulan berstatus BP.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_e5 as E5
from susunan_umum import A, B, C, T
from susunan_ops40 import perluas
from datetime import date

ENTITAS = 'TAMAN REKREASI REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.OPS55.'
E = 'L2.E5.'

SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'KAPASITAS', '^', [K+'KAP_HARIAN', K+'SLOT_HARIAN', K+'HARI_TUTUP_OPS', K+'PUTARAN_HARI', K+'KAP_WAHANA_JAM', K+'SIKLUS_JAM', K+'PENUMPANG_SIKLUS',
                               K+'JAM_OPERASI_WAHANA']),
 ('Asumsi', 'PERMINTAAN DAN TARIF', '^', [K+'PENGUNJUNG_DIMINTA', K+'SLOT_DIMINTA', K+'HARGA_TIKET', K+'PREMI_MUSIM', K+'DISKON_PAKET', K+'TARIF_VENUE',
                                          K+'JAM_HENTI_WAHANA', K+'KOMPENSASI_PCT']),
 ('Asumsi', 'LAYANAN TAMBAHAN', '^', [K+'BELANJA_FNB', K+'BELANJA_MERCH', K+'BELANJA_WAHANA', K+'CHECK_FNB', K+'CHECK_MERCH', K+'TARIF_WAHANA_TAMBAHAN']),
 ('Asumsi', 'PEMBAYARAN DI MUKA, UANG JAMINAN, DAN PENAGIHAN', '^', [K+'PORSI_MUKA', K+'MASA_TIKET_MUKA', K+'NOSHOW_PCT']),
 ('Asumsi', 'JAM ORANG DAN JAM ALAT', '^', [K+'JAM_ORANG_PENGUNJUNG', K+'JAM_ORANG_SLOT', K+'HARIAN_LEPAS']),
 ('Asumsi', 'BAHAN DAN ENERGI', '^', [K+'RESEP_FNB', K+'RESEP_MERCH', K+'KIMIA_PENGUNJUNG', K+'HARGA_FNB', K+'HARGA_MERCH', K+'HARGA_KIMIA']),
 ('Asumsi', 'OVERHEAD OPERASI, BAGIAN DASAR PER BULAN', '^', [K+'LISTRIK_TETAP', K+'AIR_TETAP', K+'PERAWATAN_WAHANA', K+'ASURANSI_WAHANA']),
 ('Penjualan', 'KAPASITAS', None, [K+'THROUGHPUT_WAHANA']),
 ('Penjualan', 'PERMINTAAN DAN OKUPANSI', None, [K+'PENGUNJUNG_HARI']),
 ('Penjualan', 'PENDAPATAN KAPASITAS', '^', [K+'HARGA_EFEKTIF', K+'RASIO_HENTI', K+'KLAIM_HENTI']),
 ('Penjualan', 'PENDAPATAN KAPASITAS', None, [K+'TIKET_NETO']),
 ('Penjualan', 'PEMBAYARAN DI MUKA, UANG JAMINAN, DAN ASET KONTRAK', '^', [K+'MUKA_TERIMA', K+'TIKET_HANGUS_TERIMA', K+'TIKET_HANGUS', K+'AKUI_TIKET_ONLINE']),
 ('Operasi', 'BEBAN POKOK', None, [K+'FOOD_COST_PCT', K+'UTILITAS_PEML']),
 ('Cek', 'BATAS OPERASI', None, [K+'CEK_KAP_WAHANA']),
]
SISIP_BLOK = [
 ('Penjualan', 'PENDAPATAN PER KANAL', ('PENDAPATAN MENURUT POS', [K + 'F_' + x for x in 'TIKET BELANJA VENUE'.split()])),
 ('Penjualan', 'PUNGUTAN ATAS NAMA PIHAK KETIGA', ('SALDO MENURUT POS', [K+'F_MUKA', K+'F_PERSEDIAAN'])),
 ('Operasi', 'BEBAN POKOK', ('BEBAN POKOK DAN BEBAN JUAL MENURUT POS', [K + 'F_' + x for x in 'HPP_FNB BIAYA_TETAP KOMISI'.split()])),
 ('Unit Economics', 'PER UNIT-WAKTU TERJUAL', ('PER PENGUNJUNG DAN PER HARI BUKA', [K+'PDPT_PER_PENGUNJUNG', K+'MARGIN_BELANJA', K+'MARGIN_PENGUNJUNG', K+'STAF_PER_PENGUNJUNG',
                                                       K+'UTILITAS_HARI', K+'PENYUSUTAN_HARI', K+'BIAYA_TETAP_HARI', B(K+'NOI_HARI', tebal=1), K+'PENGUNJUNG_IMPAS',
                                                       K+'MARGIN_VENUE'])),
]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = {K + x for x in 'KOMISI_AGEN PENGUNJUNG_DITOLAK SLOT_DITOLAK RASIO_TOLAK OKUPANSI_HARIAN OKUPANSI_VENUE'.split()}
HIDUP = set()
SARING = {}
BULANAN = {'L1.8.PROMOSI_DASAR', K+'PENGUNJUNG_DIMINTA', K+'SLOT_DIMINTA', K+'HARI_TUTUP_OPS', K+'PREMI_MUSIM', K+'JAM_HENTI_WAHANA', K+'HARGA_FNB', K+'HARIAN_LEPAS'}
_ue = 'PDPT_PER_PENGUNJUNG MARGIN_BELANJA MARGIN_PENGUNJUNG STAF_PER_PENGUNJUNG UTILITAS_HARI PENYUSUTAN_HARI BIAYA_TETAP_HARI NOI_HARI PENGUNJUNG_IMPAS'.split()
TOTAL = dict({K + x: 'rumus' for x in _ue + ['FOOD_COST_PCT', 'PENGUNJUNG_HARI', 'TIKET_NETO', 'RASIO_HENTI']},
             **{K + x: 'jumlah' for x in 'PENGUNJUNG_DIMINTA SLOT_DIMINTA HARI_TUTUP_OPS JAM_HENTI_WAHANA MUKA_TERIMA TIKET_HANGUS TIKET_HANGUS_TERIMA AKUI_TIKET_ONLINE UTILITAS_PEML MARGIN_VENUE'.split()})
TOTAL.update({K+'THROUGHPUT_WAHANA': '', K+'HARGA_EFEKTIF': '', K+'KLAIM_HENTI': '', K+'HARIAN_LEPAS': '', K+'CEK_KAP_WAHANA': ''})
FORMAT = {K+'RASIO_HENTI': '0.00%', K+'KLAIM_HENTI': '0.00%', K+'FOOD_COST_PCT': '0.00%', K+'PUTARAN_HARI': '0.00', K+'JAM_ORANG_PENGUNJUNG': '0.00',
          K+'BELANJA_FNB': '0.00', K+'BELANJA_MERCH': '0.00', K+'BELANJA_WAHANA': '0.00', K+'RESEP_FNB': '0.00', K+'RESEP_MERCH': '0.00', K+'KIMIA_PENGUNJUNG': '0.000',
          K+'STAF_PER_PENGUNJUNG': '0.0000', K+'PENGUNJUNG_HARI': '#,##0.0', K+'PENGUNJUNG_IMPAS': '#,##0.0', K+'MASA_TIKET_MUKA': '0',
          E+'JAM_ALAT_UNIT': '0.00', E+'LUAS_UNIT': '#,##0', E+'ENERGI_UNIT': '0.00'}
LABEL = {
 E+'KAP_BULAN': 'Kapasitas per bulan (pengunjung, slot)', E+'PERMINTAAN_BP': 'Pengunjung atau slot diminta setelah skenario', E+'TERJUAL': 'Pengunjung atau slot terjual',
 E+'TAGIH': 'Pengunjung atau slot ditagih', E+'DITOLAK': 'Pengunjung atau slot ditolak karena penuh', E+'VOL_OUTPUT_T': 'Pengunjung atau slot terjual per tipe',
 E+'UNIT_TERSEDIA': 'Kuota harian atau slot per hari', E+'PDPT_KOTOR': 'Pendapatan kotor tiket dan sewa venue', E+'PDPT_NETO': 'Pendapatan bersih tiket dan sewa venue',
 E+'TARIF_NETO': 'Tarif bersih per pengunjung atau slot', E+'REVPAR': 'Pendapatan per kuota atau slot tersedia', E+'PDPT_NETO_KANAL': 'Pendapatan bersih per kanal',
 E+'BIAYA_TERJUAL': 'Biaya per pengunjung atau slot terjual', E+'BIAYA_TERSEDIA': 'Biaya per kuota atau slot tersedia', E+'MARGIN_T': 'Laba kotor per pengunjung atau slot terjual',
 E+'POOL_AIR_TARIF': 'Air dan utilitas fasilitas per pengunjung atau slot terjual', E+'POOL_AIR_GERAK': 'Air dan utilitas fasilitas, mengikuti pengunjung atau slot terjual',
 E+'PUNGUT': 'Pajak hiburan ditagih', E+'SETOR_PUNGUT': 'Pajak hiburan disetor', E+'SALDO_PUNGUT': 'Utang pajak hiburan',
 E+'SALDO_DEPOSIT': 'Saldo tiket online yang akan hangus',
 A+'PDPT': 'Pendapatan tiket dan sewa venue', A+'LAYANAN': 'Makanan dan minuman, merchandise, wahana berbayar', A+'HPP': 'Beban pokok tiket dan venue',
 A+'N_PUNGUT': 'Utang pajak hiburan', A+'K_PUNGUT': 'Utang pajak hiburan', A+'PDPT_DEPOSIT': 'Tiket online hangus', A+'N_DEPOSIT': 'Saldo tiket online yang akan hangus',
 C+'KAP': 'Pengunjung atau slot ditagih di atas kapasitas', C+'TOLAK': 'Pengunjung atau slot ditolak karena penuh',
}
CATATAN = [
 'Data REKAAN. Paket ini TIDAK punya kunci hitung tangan; buktinya Excel lawan mesin hitung dan uji ubah asumsi.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Satuan jual: pengunjung-hari untuk kuota pengunjung, slot untuk venue acara. Permintaan di atas kuota dipenuhi pro rata antarkanal; sisanya ditolak.',
 'Harga tiket efektif = harga dasar x (1 + premi musim). Kompensasi henti wahana menjadi klaim atas pendapatan tiket: porsi kompensasi x jam henti / jam operasi.',
 'Belanja makanan dan minuman, merchandise, dan wahana berbayar mengikuti pengunjung terjual. Komisi agen dibukukan sekali sebagai beban penjualan (komisi kanal).',
 'Uang muka tiket online dan venue = porsi di muka x pendapatan kotor kanal, diakui rata selama masanya mulai bulan diterima; tidak menambah pendapatan, mengurangi dasar tagihan.',
 'Tiket online hangus = porsi tidak dipakai x pendapatan kotor tiket kanal; diterima dan dihanguskan di bulan yang sama, menjadi pendapatan lain.',
 'Pajak hiburan 10% ditagih atas tiket dan sewa venue setelah diskon dan disetor bulan berikutnya. Jasa hiburan bukan objek PPN: porsi kena PPN dan PPN masukan nol.',
 'Januari: libur sekolah, kuota penuh, sebagian permintaan ditolak. Februari: tutup 3 hari untuk pemeliharaan kolam dan musim sepi; sebagian biaya tetap menjadi kapasitas menganggur.',
 'Baris aktual (pemindaian gerbang, opname stok outlet) kosong di bulan rencana, sehingga cek pembandingnya tidak ditampilkan.',
 'Baris cek batas operasi (ditolak, di atas kapasitas, jam orang, kemampuan wahana) adalah peringatan dan tidak masuk jumlah cek.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_rangka = dict(zip(('BARIS', 'BLOK'), U.rangka(E5.PENDAPATAN, E5.BEBAN_POKOK, E5.PERSEDIAAN, E5.BEBAN_JUAL_LAIN)))
_n, _sisip, _blok, _lain = perluas(_rangka['BARIS'], E5.ASET_LANCAR_LAIN, E5.LIAB_LAIN, E5.PL_LAIN)
_luas = dict(_lain, BARIS=_n, SISIP=_sisip, SISIP_BLOK=_blok)
_khusus = dict(SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, LEBUR=LEBUR, HIDUP=HIDUP, SARING=SARING, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(U.gabung(U, _rangka, E5, _luas, _khusus))
LEBUR.discard('L1.15.KEUANGAN')                     # ditampilkan sebagai subtotal di Laba Rugi
BUKA_RUMUS.discard('L1.13.AKUM_OCI')                # saldo pembukanya isian, seperti modal dan saldo laba


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    U.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket OPS-55 fase 6, mesin hitung berdimensi')
