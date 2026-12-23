"""Susunan workbook PRD-05 (pabrik pakan ternak rekaan): lapis khusus dan skenario, di atas lapis umum dan engine E3.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py, engine di susunan_e3.py (dipakai apa adanya).
Skenario: data REKAAN tiga bulan `backtest/PRD-05/masukan` (skenario_prd05/tulis_masukan.py). Paket ini TIDAK punya kunci
hitung tangan; buktinya workbook lawan mesin dan uji ubah asumsi (uji_prd05.sh, uji_ubah_prd05.py).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_e3 as E3
from susunan_umum import A, B, R, T
from datetime import date

ENTITAS = 'PABRIK PAKAN TERNAK REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.PRD05.'
E = 'L2.E3.'

SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'KAPASITAS DAN JAM', E+'HENTI_PCT', [K+'HENTI_TAHAP', K+'KAP_NORMAL_L3']),
 ('Asumsi', 'KAPASITAS DAN JAM', E+'SHIFT', [E+'KAP_JAM', K+'LAJU_PELET']),
 ('Asumsi', 'KAPASITAS DAN JAM', E+'JAM_MESIN_UNIT', [K+'JAM_GILING', K+'JAM_ORANG_TAHAP', E+'ORANG_PER_LINI', E+'HC_HARIAN']),
 ('Asumsi', 'RENDEMEN DAN PRODUK IKUTAN', '^', [K+'LOSS_GILING', K+'KOEF_DEBU', K+'REND_CAMPUR', K+'SHRINK', K+'REJECT_KARUNG', K+'OVERWEIGHT', K+'HARGA_DEBU']),
 ('Asumsi', 'PEMAKAIAN BAHAN DAN ENERGI', '^', [K+'PORSI_FORMULA', K+'KARUNG_TON', K+'FINES', K+'SELISIH_DOSING']),
 ('Asumsi', 'PEMAKAIAN BAHAN DAN ENERGI', E+'ENERGI_UNIT', [K+'LISTRIK_GILING', K+'LISTRIK_PELET', K+'UAP_TON']),
 ('Asumsi', 'HARGA BAHAN DAN ENERGI', '^', [K+'HARGA_JAGUNG', K+'REFAKSI_RP', K+'BBM_DRYER', K+'HARGA_BBM_DRYER', K+'KA_BAHAN', K+'HARGA_BUNGKIL', K+'HARGA_PREMIX', K+'HARGA_KARUNG']),
 ('Asumsi', 'HARGA BAHAN DAN ENERGI', E+'HARGA_ENERGI', [K+'HARGA_ENERGI_L3']),
 ('Asumsi', 'STOK', '^', [K+'HARI_STOK_BAHAN', K+'HARI_STOK_JADI']),
 ('Produksi', 'KAPASITAS', E+'JAM_TERSEDIA', [E+'KAP_BULAN', E+'KAP_BULAN_EFEKTIF']),
 ('Produksi', 'RENCANA PRODUKSI', E+'STOK_JADI_UNIT', [K+'REND_GILING', K+'REND_PELET', K+'REND_KEMAS']),
 ('Produksi', 'MUTASI BAHAN', '^', [K+'HARGA_JAGUNG_ALL_IN', K+'BIAYA_FORMULA', K+'SPREAD_RENCANA']),
 ('Cek', 'BATAS OPERASI', None, [E+'CEK_KAP_UNIT']),
]
SISIP_BLOK = [
 ('Unit Economics', '^', ('PER TON BARANG JADI', [K+'HARGA_JUAL', K+'BAHAN_UNIT', K+'KEMAS_UNIT', K+'ENERGI_UNIT_RP', K+'UPAH_UNIT', K+'OVH_UNIT',
                                                  B(K+'BIAYA_UNIT', **T), B(K+'MARGIN_UNIT', tebal=1), K+'REND_KUM'])),
]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = {K+'HARGA_KERING', K+'UTIL_PENENTU'} | {K + 'FSLI_' + x for x in '1 2 3 4 5 6 7 IKT IDLE'.split()}
SARING = {}
BULANAN = {K+'HARGA_JAGUNG', K+'REFAKSI_RP', K+'BBM_DRYER', K+'KA_BAHAN', K+'HARGA_DEBU'}
TOTAL = {i: 'rumus' for i in [K + x for x in 'HARGA_JUAL BAHAN_UNIT KEMAS_UNIT ENERGI_UNIT_RP UPAH_UNIT OVH_UNIT BIAYA_UNIT MARGIN_UNIT'.split()]}
TOTAL.update({K+'REND_KUM': '', K+'REND_GILING': '', K+'REND_PELET': '', K+'REND_KEMAS': '', K+'HARGA_JAGUNG_ALL_IN': '', K+'BIAYA_FORMULA': '', K+'SPREAD_RENCANA': '',
              E+'KAP_BULAN': 'jumlah', E+'KAP_BULAN_EFEKTIF': 'jumlah'})
FORMAT = {K+'JAM_GILING': '0.0000', K+'PORSI_FORMULA': '0.0000', K+'KARUNG_TON': '0.00', E+'ORANG_PER_LINI': '0', E+'HC_HARIAN': '0', E+'KAP_JAM': '0.0', K+'LAJU_PELET': '0.0'}
LABEL = {K+'HARGA_JAGUNG': 'Harga jagung basah per ton', K+'PORSI_FORMULA': 'Porsi bahan per ton campuran formula', K+'BBM_DRYER': 'Bahan bakar pengering per ton basah',
         E+'KAP_JAM': 'Kapasitas tahap per jam per lini (ton masuk)'}
CATATAN = [
 'Data REKAAN. Paket ini tidak punya kunci hitung tangan; angka dibuktikan sama dengan mesin hitung dan lolos uji ubah asumsi.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Satuan produk dan bahan curah ton; karung per lembar. Harga jual dan biaya per ton.',
 'Alir tahap: penggilingan, pencampuran, pelet dan pendinginan, pengemasan. Rendemen giling dari loss dan debu, pelet dari shrink, kemas dari reject karung dan kelebihan berat.',
 'Harga jagung masuk persediaan = harga basah - refaksi + bahan bakar pengering, lalu dibagi (1 - susut kadar air). Biaya pengering ikut nilai persediaan bahan.',
 'Formula per ton campuran dipakai untuk bahan yang masuk penggilingan; fines yang kembali ke pellet mill mengurangi bahan baru.',
 'Debu dan sisa giling dinilai pada nilai realisasi neto saat terbentuk dan mengurangi biaya produk utama.',
 'Seluruh biaya SDM langsung dibagi ke produk menurut jam orang.',
 'Kapasitas tahap pelet dari laju pellet mill; jam mesin pelet per ton = 1 / laju. Shift cadangan pelet hanya terbuka bila jam mesin melebihi jam shift dasar.',
 'Listrik, air, dan pemeliharaan mesin pabrik punya bagian yang mengikuti jam mesin. Bagian dasar overhead tetap jumlah per bulan.',
 'Target stok bulan terakhir memakai volume bulan itu sendiri.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_beban_jual = E3.BEBAN_JUAL_LAIN
_rangka = dict(zip(('BARIS', 'BLOK'), U.rangka(E3.PENDAPATAN, E3.BEBAN_POKOK, E3.PERSEDIAAN, _beban_jual)))
_khusus = dict(SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, LEBUR=LEBUR, SARING=SARING, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(U.gabung(U, _rangka, E3, _khusus))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    U.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket PRD-05 fase 6, mesin hitung berdimensi')
