"""Susunan workbook PRD-22 (pabrik komponen otomotif rekaan: komponen logam, ban baru, ban vulkanisir): lapis khusus dan
skenario, di atas lapis umum dan engine E2.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py, engine di susunan_e2.py (dipakai apa adanya).
Skenario: data rekaan tiga bulan `backtest/PRD-22/masukan` (skenario_prd22/tulis_masukan.py). Paket ini TIDAK punya kunci
hitung tangan; buktinya Excel lawan mesin dan uji ubah asumsi (uji_prd22.sh, uji_ubah_prd22.py).
Baris CEK lapis khusus yang membandingkan dengan data AKTUAL tidak ditampilkan: di bulan BP isian aktualnya kosong.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_e2 as E2
from susunan_umum import A, B, R, T
from datetime import date

ENTITAS = 'PABRIK KOMPONEN OTOMOTIF REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.PRD22.'
E = 'L2.E2.'

SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'PENJUALAN', '^', [K+'HARGA_KONVERSI', K+'PASS_THROUGH', K+'DISKON_KANAL', K+'RETUR_KANAL']),
 ('Asumsi', 'PENJUALAN', None, [K+'AFAL_JUAL_PCT', K+'NRV_AFAL']),
 ('Asumsi', 'KAPASITAS DAN JAM', '^', [K + x for x in 'LINI_L3 SHIFT_L3 JAM_SHIFT_L3 KAP_JAM_L3 SETUP_JAM SETUP_KALI HENTI_LAIN_PCT UTIL_NORMAL ORANG_LINI'.split()]),
 ('Asumsi', 'KAPASITAS DAN JAM', E+'BIAYA_SHIFT_DASAR', [E+'HC_HARIAN']),
 ('Asumsi', 'KAPASITAS DAN JAM', None, [K + x for x in 'JAM_MESIN_STD JAM_ORANG_STD REJECT_STASIUN REWORK_L3'.split()]),
 ('Asumsi', 'RESEP', '^', [K + x for x in 'KOEFISIEN_BOM PELAPIS_PCS SUBKON_PCS KEMASAN_PCS SELISIH_PAKAI_STD'.split()]),
 ('Asumsi', 'RESEP', None, [K+'ENERGI_STD']),
 ('Asumsi', 'HARGA BAHAN DAN ENERGI', '^', [K + x for x in 'HARGA_PO ONGKOS_ANGKUT POTONGAN_LOT SUSUT_TERIMA HARGA_ENERGI_L3'.split()]),
 ('Asumsi', 'STOK', '^', [K+'HARI_STOK', K+'HARI_BDP', K+'HARI_FG']),
 ('Asumsi', 'OVERHEAD PABRIK, BAGIAN DASAR PER BULAN', None, [K+'POOL_VAR_L3']),
 ('Asumsi', 'SDM', 'L1.9.TARIF_JAM_HARIAN', [K+'TARIF_BORONG_L3']),
 ('Penjualan', 'VOLUME', '^', [K+'HARGA_JUAL_BAHAN']),
 ('Penjualan', 'VOLUME', None, [K+'BAURAN_KANAL']),
 ('Produksi', 'MUTASI BAHAN', '^', [K+'HARGA_LANDED']),
 ('Produksi', 'KAPASITAS', '^', [K+'HENTI_TOTAL']),
 ('Produksi', 'KAPASITAS', E+'JAM_ORANG_P', [E+'KAP_BULAN', E+'HC_STASIUN']),
 ('Cek', 'BATAS OPERASI', None, ['L1.9.CEK_HC']),
]
SISIP_BLOK = [  # (sheet, sesudah blok, blok baru)
 ('Produksi', 'PEMAKAIAN BAHAN', ('RESEP DARI BOM', [K+'RESEP_BOM'])),
 ('Unit Economics', '^', ('PER PCS', [K+'HARGA_NETO_U', K+'BAHAN_U', K+'UPAH_U', K+'ENERGI_U', K+'OVH_U', B(K+'BIAYA_U', **T), B(K+'MARGIN_U', tebal=1), K+'WIP_U',
                                     K+'PENY_UNIT', K+'CASH_COST_U', K+'COPQ_U'])),
 ('Unit Economics', 'PER PCS', ('MUTU DAN MESIN', [K+'VOL_PCS', K+'YIELD_BAHAN', K+'FPY', K+'OUTPUT_JAM_BUILDING', K+'UTIL_PRESS', K+'OVH_BAN_MATANG'])),
 ('Unit Economics', 'MUTU DAN MESIN', ('RINGKASAN PABRIK', [K+'BIAYA_MENGANGGUR', K+'PERSEDIAAN_TOTAL', K+'VAR_PAKAI_RP'])),
]
URUT_BLOK = {'Asumsi': ['SKENARIO', 'PENJUALAN', 'KALENDER DAN INDEKS', 'KAPASITAS DAN JAM', 'RESEP', 'HARGA BAHAN DAN ENERGI', 'STOK',
                        'OVERHEAD PABRIK, BAGIAN DASAR PER BULAN', 'OVERHEAD PABRIK MENGIKUTI JAM MESIN', 'SDM', 'BEBAN JUAL DAN UMUM', 'ASET TETAP DAN SEWA',
                        'PENDANAAN', 'MODAL KERJA', 'PAJAK', 'SALDO AWAL']}
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = set()
SARING = {E+'SHIFT_CADANGAN': [('curing',)], E+'BIAYA_SHIFT_DASAR': [('curing',)], 'L1.11.CAPEX': [('press curing baru',)],
          'L1.12.CAIR': [('kredit investasi',)], 'L1.12.ANGSURAN': [('kredit investasi',)]}
BULANAN = {K+'HARGA_PO'}
_rumus = 'HARGA_NETO_U BAHAN_U UPAH_U ENERGI_U OVH_U BIAYA_U MARGIN_U WIP_U PENY_UNIT CASH_COST_U COPQ_U YIELD_BAHAN FPY OUTPUT_JAM_BUILDING UTIL_PRESS ' \
         'OVH_BAN_MATANG HENTI_TOTAL RESEP_BOM HARGA_LANDED HARGA_JUAL_BAHAN BAURAN_KANAL'.split()
TOTAL = {K + x: '' for x in _rumus}
TOTAL.update({K+'VOL_PCS': 'jumlah', K+'PERSEDIAAN_TOTAL': 'akhir', E+'KAP_BULAN': 'jumlah', E+'HC_STASIUN': '', E+'HC_HARIAN': ''})
FORMAT = {K+'JAM_MESIN_STD': '0.000', K+'JAM_ORANG_STD': '0.000', K+'KOEFISIEN_BOM': '0.00', K+'PELAPIS_PCS': '0.000', K+'SUBKON_PCS': '0.00',
          K+'KEMASAN_PCS': '0.00', K+'RESEP_BOM': '0.00', K+'ENERGI_STD': '0.00', K+'HARGA_LANDED': '#,##0.00', K+'HARGA_JUAL_BAHAN': '#,##0.00',
          K+'OUTPUT_JAM_BUILDING': '#,##0.00', K+'OVH_BAN_MATANG': '#,##0', E+'HC_STASIUN': '0', K+'BIAYA_U': '#,##0.00', K+'MARGIN_U': '#,##0.00',
          K+'HARGA_NETO_U': '#,##0.00', K+'COPQ_U': '#,##0.00'}
LABEL = {K+'HARGA_LANDED': 'Harga landed per satuan diterima', K+'HARGA_JUAL_BAHAN': 'Harga jual daftar terikat harga bahan', E+'HC_HARIAN': 'Pekerja harian dan borongan'}
CATATAN = [
 'Data rekaan. Paket ini TIDAK punya kunci hitung tangan. Buktinya: workbook sama dengan mesin hitung sel demi sel dan uji ubah asumsi.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Harga jual daftar = premi konversi + porsi diteruskan x jumlah (resep x harga bahan), termasuk jasa subkon dan kemasan. Harga bahan adalah harga landed (PO, potongan lot, angkut, susut terima).',
 'Baja, karet, bahan kimia, kain dan bead dari koefisien BOM, dipakai per unit masuk dikurangi porsi rework. Cat dan pelapis per pcs keluar stasiun pelapisan. Jasa subkon dan kemasan per pcs baik.',
 'Jasa subkon diperlakukan sebagai bahan jasa pada BOM (lewat persediaan bahan, hari stok 0), sesuai catatan registry.',
 'Waktu henti termasuk jam setup per penggantian, dibagi jam kerja kotor.',
 'Rute produk lewat isian: stasiun yang tidak dilewati diisi kosong untuk jam mesin, jam orang, energi, dan reject (lihat CATATAN-PAKET.md).',
 'Shift tambahan curing terbuka bila jam mesin melebihi jam shift dasar, sampai sebanyak shift cadangan. Biayanya melompat per shift.',
 'Listrik, air, dan pemeliharaan mesin pabrik punya bagian yang mengikuti jam mesin. Bagian dasar overhead tetap jumlah per bulan.',
 'Overhead tetap dibebankan ke produk sampai utilisasi normal; sisanya beban kapasitas menganggur.',
 'Target stok bulan terakhir memakai volume bulan itu sendiri.',
 'Cek pembanding aktual lapis khusus (susut terima, pemakaian, opname, subkon, jam press, mutasi barang jadi, hasil fisik, pendapatan GL, overhead GL) tidak ditampilkan: bulan BP tanpa data aktual.',
 'Kelompok bahan, basis upah, basis pemakaian bahan, dan stasiun titik pakai tidak bisa diubah dari Asumsi.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_rangka = dict(zip(('BARIS', 'BLOK'), U.rangka(E2.PENDAPATAN, E2.BEBAN_POKOK, E2.PERSEDIAAN)))
_khusus = dict(SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, URUT_BLOK=URUT_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, LEBUR=LEBUR, SARING=SARING, BULANAN=BULANAN, FORMAT=FORMAT,
               TOTAL=TOTAL, LABEL=LABEL)
globals().update(U.gabung(U, _rangka, E2, _khusus))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    U.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket PRD-22 fase 6, mesin hitung berdimensi')
