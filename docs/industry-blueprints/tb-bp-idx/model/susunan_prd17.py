"""Susunan workbook PRD-17 (pabrik kemasan plastik rekaan: cetak injeksi, cetak tiup, kantong film cetak): lapis khusus dan
skenario, di atas lapis umum dan engine E2.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py, engine di susunan_e2.py (dipakai apa adanya).
Skenario: data rekaan tiga bulan `backtest/PRD-17/masukan` (skenario_prd17/tulis_masukan.py). Paket ini TIDAK punya kunci
hitung tangan; buktinya Excel lawan mesin dan uji ubah asumsi (uji_prd17.sh, uji_ubah_prd17.py).
Baris CEK lapis khusus yang membandingkan dengan data AKTUAL tidak ditampilkan: di bulan BP isian aktualnya kosong.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_e2 as E2
from susunan_umum import A, B, R, T
from datetime import date

ENTITAS = 'PABRIK KEMASAN PLASTIK REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.PRD17.'
E = 'L2.E2.'

SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'PENJUALAN', '^', [K+'HARGA_KONVERSI', K+'PASS_THROUGH', K+'DISKON_KANAL', K+'RETUR_KANAL']),
 ('Asumsi', 'PENJUALAN', None, [K+'AFAL_JUAL_PCT', K+'NRV_AFAL']),
 ('Asumsi', 'KAPASITAS DAN JAM', '^', [K + x for x in 'LINI_L3 SHIFT_L3 JAM_SHIFT_L3 KAP_JAM_L3 SETUP_JAM SETUP_KALI HENTI_LAIN_PCT UTIL_NORMAL ORANG_LINI'.split()]),
 ('Asumsi', 'KAPASITAS DAN JAM', E+'BIAYA_SHIFT_DASAR', [E+'HC_HARIAN']),
 ('Asumsi', 'KAPASITAS DAN JAM', None, [K + x for x in 'CAVITY_AKTIF WAKTU_SIKLUS JAM_MESIN_LAIN JAM_ORANG_STD REJECT_STASIUN'.split()]),
 ('Asumsi', 'RESEP', '^', [K + x for x in 'GRAM_PCS PORSI_CAMPURAN REGRIND_PCT TINTA_PCS PEREKAT_PCS FILM_LAMINASI_PCS SELISIH_PAKAI_STD'.split()]),
 ('Asumsi', 'RESEP', None, [K + x for x in 'TEBAL_FILM DENSITAS_RESIN LUAS_FILM_PCS ENERGI_STD'.split()]),
 ('Asumsi', 'HARGA BAHAN DAN ENERGI', '^', [K + x for x in 'HARGA_PO ONGKOS_ANGKUT POTONGAN_LOT SUSUT_TERIMA HARGA_ENERGI_L3'.split()]),
 ('Asumsi', 'STOK', '^', [K+'HARI_STOK', K+'HARI_BDP', K+'HARI_FG']),
 ('Asumsi', 'OVERHEAD PABRIK, BAGIAN DASAR PER BULAN', None, [K+'POOL_VAR_L3']),
 ('Asumsi', 'SDM', 'L1.9.TARIF_JAM_HARIAN', [K+'TARIF_BORONG_L3']),
 ('Penjualan', 'VOLUME', '^', [K+'HARGA_JUAL_RESIN']),
 ('Produksi', 'MUTASI BAHAN', '^', [K+'HARGA_LANDED']),
 ('Produksi', 'KAPASITAS', '^', [K+'HENTI_TOTAL', K+'JAM_MESIN_MOLDING', K+'JAM_MESIN_LAIN_EF']),
 ('Produksi', 'KAPASITAS', E+'JAM_ORANG_P', [E+'KAP_BULAN', E+'HC_STASIUN']),
 ('Cek', 'BATAS OPERASI', None, ['L1.9.CEK_HC']),
 ('Cek', 'HITUNGAN', None, [K+'CEK_BERAT_FILM']),
]
SISIP_BLOK = [  # (sheet, sesudah blok, blok baru)
 ('Asumsi', 'STOK', ('CETAKAN', [K+'UMUR_SHOT', K+'PORSI_CETAKAN'])),
 ('Produksi', 'PEMAKAIAN BAHAN', ('RESEP DARI BOM', [K+'RESEP_CAMPURAN', K+'BERAT_FILM_PCS'])),
 ('Unit Economics', '^', ('PER PCS', [K+'HARGA_NETO_U', K+'BAHAN_U', K+'UPAH_U', K+'ENERGI_U', K+'OVH_U', B(K+'BIAYA_U', **T), B(K+'MARGIN_U', tebal=1), K+'WIP_U',
                                     K+'PENY_UNIT', K+'CASH_COST_U', K+'PENY_CETAKAN_UNIT'])),
 ('Unit Economics', 'PER PCS', ('PER KG DAN JAM MESIN', [K+'VOL_KG', K+'HARGA_KG_SETARA', K+'BAHAN_KG', K+'PENOLONG_KG', K+'BIAYA_ROLL_KG', K+'OVH_JAM_MESIN', K+'UTIL_MOLDING'])),
 ('Unit Economics', 'PER KG DAN JAM MESIN', ('RINGKASAN PABRIK', [K+'BIAYA_MENGANGGUR', K+'PERSEDIAAN_TOTAL', K+'VAR_PAKAI_RP', K+'NILAI_CETAKAN_MODEL'])),
]
URUT_BLOK = {'Asumsi': ['SKENARIO', 'PENJUALAN', 'KALENDER DAN INDEKS', 'KAPASITAS DAN JAM', 'RESEP', 'HARGA BAHAN DAN ENERGI', 'STOK', 'CETAKAN',
                        'OVERHEAD PABRIK, BAGIAN DASAR PER BULAN', 'OVERHEAD PABRIK MENGIKUTI JAM MESIN', 'SDM', 'BEBAN JUAL DAN UMUM', 'ASET TETAP DAN SEWA',
                        'PENDANAAN', 'MODAL KERJA', 'PAJAK', 'SALDO AWAL']}
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = set()
SARING = {E+'SHIFT_CADANGAN': [('molding',)], E+'BIAYA_SHIFT_DASAR': [('molding',)], 'L1.11.CAPEX': [('mesin ekstrusi baru',)],
          'L1.12.CAIR': [('kredit investasi',)], 'L1.12.ANGSURAN': [('kredit investasi',)]}
BULANAN = {K+'HARGA_PO'}
_rumus = 'HARGA_NETO_U BAHAN_U UPAH_U ENERGI_U OVH_U BIAYA_U MARGIN_U WIP_U PENY_UNIT CASH_COST_U PENY_CETAKAN_UNIT HARGA_KG_SETARA BAHAN_KG PENOLONG_KG BIAYA_ROLL_KG ' \
         'OVH_JAM_MESIN UTIL_MOLDING HENTI_TOTAL JAM_MESIN_MOLDING JAM_MESIN_LAIN_EF RESEP_CAMPURAN BERAT_FILM_PCS HARGA_LANDED HARGA_JUAL_RESIN'.split()
TOTAL = {K + x: '' for x in _rumus}
TOTAL.update({K+'VOL_KG': 'jumlah', K+'PERSEDIAAN_TOTAL': 'akhir', K+'NILAI_CETAKAN_MODEL': '', E+'KAP_BULAN': 'jumlah', E+'HC_STASIUN': '', E+'HC_HARIAN': ''})
FORMAT = {K+'WAKTU_SIKLUS': '0.0000', K+'JAM_MESIN_MOLDING': '0.000000', K+'JAM_MESIN_LAIN_EF': '0.000000', K+'JAM_MESIN_LAIN': '0.000000', K+'JAM_ORANG_STD': '0.0000',
          K+'TINTA_PCS': '0.00000', K+'PEREKAT_PCS': '0.00000', K+'FILM_LAMINASI_PCS': '0.000', K+'RESEP_CAMPURAN': '0.000000', K+'ENERGI_STD': '0.0000',
          K+'GRAM_PCS': '#,##0.0', K+'BERAT_FILM_PCS': '#,##0.0', K+'DENSITAS_RESIN': '0.00', K+'LUAS_FILM_PCS': '0.00', K+'HARGA_LANDED': '#,##0.00',
          K+'HARGA_JUAL_RESIN': '#,##0.00', K+'PENY_CETAKAN_UNIT': '#,##0.00', K+'CEK_BERAT_FILM': '#,##0.00', K+'OVH_JAM_MESIN': '#,##0', E+'HC_STASIUN': '0',
          K+'BIAYA_U': '#,##0.00', K+'MARGIN_U': '#,##0.00', K+'HARGA_NETO_U': '#,##0.00'}
LABEL = {K+'HARGA_LANDED': 'Harga landed per satuan diterima', K+'HARGA_JUAL_RESIN': 'Harga jual daftar terikat resin', E+'HC_HARIAN': 'Pekerja harian dan borongan',
         K+'CEK_BERAT_FILM': 'Cek berat BOM kantong vs ketebalan film'}
CATATAN = [
 'Data rekaan. Paket ini TIDAK punya kunci hitung tangan. Buktinya: workbook sama dengan mesin hitung sel demi sel dan uji ubah asumsi.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Harga jual daftar = premi konversi + porsi diteruskan x harga resin x resin per pcs. Harga resin adalah harga landed (PO, potongan lot, angkut, susut terima).',
 'Resin dan masterbatch per pcs dari berat BOM dan porsi campuran; regrind mengurangi bahan baru. Tinta, perekat, dan film laminasi dipakai per pcs keluar stasiun cetak dan laminasi.',
 'Jam mesin molding dari waktu siklus dibagi cavity aktif. Stasiun lain memakai jam mesin per unit dari log mesin.',
 'Waktu henti molding, ekstrusi, cetak, dan potong termasuk jam setup per penggantian.',
 'Rute: ember dan botol tidak lewat ekstrusi film, cetak dan laminasi, potong dan kantong; kantong tidak lewat molding (penanda Tidak melewati stasiun). Kantong tanpa waktu siklus dan cavity.',
 'Upah borongan di potong dan kantong dan di uji dan kemas, per pcs keluar stasiun.',
 'Shift tambahan molding terbuka bila jam mesin melebihi jam shift dasar, sampai sebanyak shift cadangan. Biayanya melompat per shift.',
 'Listrik, air, dan pemeliharaan mesin pabrik punya bagian yang mengikuti jam mesin. Bagian dasar overhead tetap jumlah per bulan.',
 'Overhead tetap dibebankan ke produk sampai utilisasi normal; sisanya beban kapasitas menganggur.',
 'Target stok bulan terakhir memakai volume bulan itu sendiri.',
 'Cek pembanding aktual lapis khusus (pemakaian, berat, cetakan, pendapatan GL, overhead GL, kWh) tidak ditampilkan: bulan BP tanpa data aktual.',
 'Kelompok bahan, golongan stasiun, basis upah, basis pemakaian bahan, dan kelompok aset tidak bisa diubah dari Asumsi.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_rangka = dict(zip(('BARIS', 'BLOK'), U.rangka(E2.PENDAPATAN, E2.BEBAN_POKOK, E2.PERSEDIAAN)))
_khusus = dict(SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, URUT_BLOK=URUT_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, LEBUR=LEBUR, SARING=SARING, BULANAN=BULANAN, FORMAT=FORMAT,
               TOTAL=TOTAL, LABEL=LABEL)
globals().update(U.gabung(U, _rangka, E2, _khusus))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    U.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket PRD-17 fase 6, mesin hitung berdimensi')
