"""Susunan workbook OPS-48 (hotel rekaan: kamar hotel dan ruang pertemuan; kanal langsung, OTA, korporat): lapis khusus dan skenario,
di atas lapis umum dan engine E5.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py, engine di susunan_e5.py (blok pungutan pihak ketiga
ditambahkan di sana untuk paket ini). Perluasan rangka tiga laporan memakai `perluas` dari susunan_ops40.py, sama dengan paket E5
lain. Skenario: data REKAAN tiga bulan `backtest/OPS-48/masukan` (skenario_ops48/tulis_masukan.py).
Paket ini TIDAK punya kunci hitung tangan. Baris AKTUAL lapis khusus dan baris CEK yang merujuknya tidak ditampilkan: semua bulan berstatus BP.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_e5 as E5
from susunan_umum import A, B, C, T
from susunan_ops40 import perluas
from datetime import date

ENTITAS = 'HOTEL REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.OPS48.'
E = 'L2.E5.'

SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'KAPASITAS', '^', [K+'KAMAR_FISIK', K+'HARI_OOO', K+'PUTARAN_JUAL']),
 ('Asumsi', 'PERMINTAAN DAN TARIF', '^', [K+'MALAM_DIMINTA', K+'TARIF_BAR', K+'DISKON_POSTING']),
 ('Asumsi', 'LAYANAN TAMBAHAN', '^', [K+'COVER_PER_KAMAR', K+'AVERAGE_CHECK', K+'PAX_PER_SESI', K+'HARGA_PER_PAX', K+'MINIBAR_PER_KAMAR', K+'TARIF_MINIBAR']),
 ('Asumsi', 'PEMBAYARAN DI MUKA, UANG JAMINAN, DAN PENAGIHAN', '^', [K+'NOSHOW_PCT', K+'NOSHOW_TAGIH_PCT', K+'PORSI_JAMINAN', K+'PORSI_MUKA', K+'MASA_UANG_MUKA',
                                                                   K+'TARIF_PB1', K+'TARIF_SC']),
 ('Asumsi', 'JAM ORANG DAN JAM ALAT', '^', [K+'KAMAR_PER_ATTENDANT', K+'JAM_SHIFT']),
 ('Asumsi', 'BAHAN DAN ENERGI', '^', [K+'AMENITI_KAMAR', K+'HARGA_AMENITI', K+'RESEP_COVER', K+'RESEP_PAX', K+'HARGA_BAHAN_FNB', K+'SUKU_CADANG_KAMAR',
                                     K+'HARGA_SUKU_CADANG', K+'LISTRIK_KAMAR', K+'AIR_KAMAR', K+'GAS_KAMAR', K+'HARGA_LISTRIK', K+'HARGA_AIR', K+'HARGA_GAS']),
 ('Penjualan', 'KAPASITAS', '^', [K+'KAMAR_TUTUP', K+'RASIO_OOO']),
 ('Penjualan', 'PENDAPATAN KAPASITAS', None, [K+'MIX_KANAL']),
 ('Penjualan', 'PEMBAYARAN DI MUKA, UANG JAMINAN, DAN ASET KONTRAK', '^', [K+'MUKA_TERIMA', K+'JAMINAN_TERIMA', K+'NOSHOW_TAGIH', K+'JAMINAN_KEMBALI']),
 ('Penjualan', 'PUNGUTAN ATAS NAMA PIHAK KETIGA', '^', [K+'PUNGUT_TOTAL']),
 ('Operasi', 'JAM ORANG DAN JAM ALAT', '^', [K+'JAM_ORANG_KAMAR']),
 ('Operasi', 'PEMAKAIAN BAHAN', None, [K+'BAHAN_TEORITIS']),
]
SISIP_BLOK = [
 ('Penjualan', 'PENDAPATAN PER KANAL', ('PENDAPATAN MENURUT POS', [K + 'F_' + x for x in 'KAMAR FNB LAIN'.split()])),
 ('Penjualan', 'PUNGUTAN ATAS NAMA PIHAK KETIGA', ('SALDO MENURUT POS', [K + 'F_' + x for x in 'UANG_MUKA CITY_LEDGER PUNGUT'.split()])),
 ('Operasi', 'BEBAN POKOK', ('BEBAN POKOK MENURUT POS', [K + 'F_' + x for x in 'FNB_BEBAN AMENITI_KOMISI ENERGI_PEML'.split()])),
 ('Unit Economics', 'PER UNIT-WAKTU TERJUAL', ('PER KAMAR', [K+'ADR_BERSIH', K+'CPOR', K+'FOOD_COST_PCT', K+'MARGIN_FNB_KAMAR', K+'ENERGI_KAMAR_TERSEDIA',
                                                          K+'BIAYA_OPS_KAMAR', B(K+'LABA_OPS_KAMAR', tebal=1), K+'BIAYA_TETAP_KAMAR'])),
]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = {K + x for x in 'KOMISI_KANAL MALAM_DITOLAK MALAM_TERJUAL RASIO_TOLAK OKUPANSI_KAMAR REVPAR_KAMAR UTILISASI_RUANG KAMAR_SIAP_RUSAK'.split()}
HIDUP = set()
SARING = {}
BULANAN = {K+'MALAM_DIMINTA', K+'HARI_OOO', K+'HARGA_AMENITI', K+'HARGA_BAHAN_FNB'}
_ue = 'ADR_BERSIH CPOR FOOD_COST_PCT MARGIN_FNB_KAMAR ENERGI_KAMAR_TERSEDIA BIAYA_OPS_KAMAR LABA_OPS_KAMAR BIAYA_TETAP_KAMAR'.split()
TOTAL = dict({K + x: 'rumus' for x in _ue + ['RASIO_OOO', 'MIX_KANAL']}, **{K + x: 'jumlah' for x in 'MALAM_DIMINTA HARI_OOO BAHAN_TEORITIS'.split()})
TOTAL.update({K+'KAMAR_TUTUP': '', K+'PUNGUT_TOTAL': '', K+'JAM_ORANG_KAMAR': ''})
FORMAT = {K+'JAM_ORANG_KAMAR': '0.0000', K+'KAMAR_TUTUP': '#,##0.00', K+'RASIO_OOO': '0.00%', K+'PUTARAN_JUAL': '0.00', K+'AMENITI_KAMAR': '0.00',
          K+'MINIBAR_PER_KAMAR': '0.00', K+'COVER_PER_KAMAR': '0.00', K+'RESEP_COVER': '0.00', K+'RESEP_PAX': '0.00', K+'SUKU_CADANG_KAMAR': '0.00',
          K+'AIR_KAMAR': '0.00', K+'GAS_KAMAR': '0.00', K+'PAX_PER_SESI': '0', K+'LISTRIK_KAMAR': '0.0', K+'BAHAN_TEORITIS': '#,##0.0', K+'MASA_UANG_MUKA': '0',
          K+'KAMAR_PER_ATTENDANT': '0', K+'JAM_SHIFT': '0', E+'JAM_ALAT_UNIT': '0.00', E+'LUAS_UNIT': '#,##0'}
LABEL = {
 E+'KAP_BULAN': 'Kapasitas per bulan (kamar-malam, sesi)', E+'PERMINTAAN_BP': 'Malam atau sesi diminta setelah skenario', E+'TERJUAL': 'Malam atau sesi terjual',
 E+'TAGIH': 'Malam atau sesi ditagih', E+'DITOLAK': 'Malam atau sesi ditolak karena penuh', E+'VOL_OUTPUT_T': 'Malam atau sesi terjual per tipe',
 E+'UNIT_TERSEDIA': 'Kamar atau ruang siap jual', E+'PDPT_KOTOR': 'Pendapatan kotor kamar dan sewa ruang', E+'PDPT_NETO': 'Pendapatan bersih kamar dan sewa ruang',
 E+'TARIF_NETO': 'Tarif bersih per malam atau sesi terjual', E+'REVPAR': 'Pendapatan per kamar atau ruang tersedia', E+'PDPT_NETO_KANAL': 'Pendapatan bersih per kanal',
 E+'BIAYA_TERJUAL': 'Biaya per malam atau sesi terjual', E+'BIAYA_TERSEDIA': 'Biaya per malam atau sesi tersedia', E+'MARGIN_T': 'Laba kotor per malam atau sesi terjual',
 E+'POOL_AIR_TARIF': 'Air dan utilitas fasilitas per malam atau sesi terjual', E+'POOL_AIR_GERAK': 'Air dan utilitas fasilitas, mengikuti malam atau sesi terjual',
 E+'PUNGUT': 'Pajak daerah dan service charge ditagih', E+'SETOR_PUNGUT': 'Pajak daerah dan service charge disetor', E+'SALDO_PUNGUT': 'Utang pajak daerah dan service charge',
 A+'PDPT': 'Pendapatan kamar dan sewa ruang pertemuan', A+'LAYANAN': 'Restoran, banquet, minibar dan laundry', A+'HPP': 'Beban pokok kamar dan ruang pertemuan',
 A+'N_PUNGUT': 'Utang pajak daerah dan service charge', A+'K_PUNGUT': 'Utang pajak daerah dan service charge',
 C+'KAP': 'Malam atau sesi ditagih di atas kapasitas', C+'TOLAK': 'Malam atau sesi ditolak karena penuh',
}
CATATAN = [
 'Data REKAAN. Paket ini TIDAK punya kunci hitung tangan; buktinya Excel lawan mesin hitung dan uji ubah asumsi.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Satuan jual: kamar-malam untuk kamar hotel, sesi untuk ruang pertemuan. Permintaan di atas kapasitas dipenuhi pro rata antarkanal; sisanya ditolak.',
 'Kamar tidak siap jual = hari out of order dibagi hari kalender. Restoran, minibar dan laundry mengikuti kamar terjual; banquet mengikuti sesi terjual.',
 'Komisi OTA dibukukan sekali sebagai beban penjualan (komisi kanal). Pajak daerah dan service charge ditagih atas kamar dan sewa ruang setelah diskon dan disetor bulan berikutnya.',
 'Uang muka tamu = porsi di muka x pendapatan kotor kanal, diakui rata selama masanya mulai bulan diterima; tidak menambah pendapatan, mengurangi dasar tagihan.',
 'Deposit jaminan diterima, lalu dikembalikan atau diterapkan ke folio kecuali no-show yang ditagih, yang menjadi pendapatan lain.',
 'Jasa hotel bukan objek PPN: porsi kena PPN dan porsi PPN masukan dikreditkan nol.',
 'Februari: renovasi satu lantai dan musim sepi, okupansi di bawah normal, sebagian biaya tetap operasi menjadi kapasitas menganggur. Maret: kamar penuh, sebagian permintaan ditolak.',
 'Baris aktual (status kamar front office dan housekeeping, night audit, opname dapur) kosong di bulan rencana, sehingga cek pembandingnya tidak ditampilkan.',
 'Baris cek batas operasi (ditolak, di atas kapasitas, jam orang) adalah peringatan dan tidak masuk jumlah cek.',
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
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket OPS-48 fase 6, mesin hitung berdimensi')
