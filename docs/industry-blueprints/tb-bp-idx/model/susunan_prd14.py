"""Susunan workbook PRD-14 (pabrik semen terpadu rekaan dengan unit bata ringan dan mortar): lapis khusus dan skenario, di atas lapis umum dan engine E3.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py, engine di susunan_e3.py (dipakai apa adanya).
Skenario: data REKAAN tiga bulan `backtest/PRD-14/masukan` (skenario_prd14/tulis_masukan.py). Paket ini TIDAK punya kunci
hitung tangan; buktinya workbook lawan mesin dan uji ubah asumsi (uji_prd14.sh, uji_ubah_prd14.py).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_e3 as E3
from susunan_umum import A, B, R, T
from datetime import date

ENTITAS = 'PABRIK SEMEN TERPADU REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.PRD14.'
E = 'L2.E3.'

SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'KAPASITAS DAN JAM', E+'HENTI_PCT', [K+'HENTI_RAW', K+'HENTI_KILN', K+'HENTI_FINISH', K+'KAP_NORMAL_L3']),
 ('Asumsi', 'KAPASITAS DAN JAM', E+'JAM_MESIN_UNIT', [K+'JAM_RAW', K+'JAM_KILN', K+'JAM_FINISH', K+'JAM_CETAK', K+'SIKLUS_UNIT', K+'JAM_SIKLUS',
                                                     K+'JAM_ORANG_TAHAP', E+'ORANG_PER_LINI', E+'HC_HARIAN']),
 ('Asumsi', 'RENDEMEN DAN PRODUK IKUTAN', '^', [K+'LOSS_RAW', K+'REND_KLINKER_FISIK', K+'LOSS_FINISH', K+'REND_PACK', K+'REJECT_AAC', K+'KOEF_REJECT',
                                              K+'LOSS_MORTAR', K+'HARGA_IKUTAN_L3', K+'BIAYA_OLAH_IKUTAN']),
 ('Asumsi', 'PEMAKAIAN BAHAN DAN ENERGI', '^', [K+'RESEP_RAW', K+'PORSI_GYPSUM', K+'PORSI_ADITIF', K+'PORSI_KLINKER_BELI', K+'SEMEN_M3', K+'PASIR_M3',
                                              K+'ISI_SAK', K+'PECAH_PCT', K+'ISI_SAK_MORTAR']),
 ('Asumsi', 'PEMAKAIAN BAHAN DAN ENERGI', E+'ENERGI_UNIT', [K+'LISTRIK_RAW', K+'PANAS_SPESIFIK', K+'NILAI_KALOR', K+'LISTRIK_FINISH', K+'BOILER_M3']),
 ('Asumsi', 'HARGA BAHAN DAN ENERGI', '^', [K+'BIAYA_QUARRY', K+'HARGA_KLINKER_BELI', K+'HARGA_GYPSUM', K+'HARGA_ADITIF', K+'HARGA_PASIR', K+'HARGA_SEMEN_BATA',
                                          K+'HARGA_KANTONG', K+'REFAKSI_BAHAN']),
 ('Asumsi', 'HARGA BAHAN DAN ENERGI', E+'HARGA_ENERGI', [K+'HARGA_BATUBARA', K+'HARGA_LISTRIK', K+'HARGA_BBM_BOILER']),
 ('Asumsi', 'STOK', '^', [K+'HARI_STOK_BAHAN', K+'HARI_STOK_JADI', K+'SUSUT_OPNAME']),
 ('Produksi', 'RENCANA PRODUKSI', E+'STOK_JADI_UNIT', [K+'FAKTOR_KLINKER', K+'REND_RAW', K+'REND_KILN', K+'REND_CETAK', K+'JAM_AUTOKLAF']),
 ('Produksi', 'PEMAKAIAN BAHAN', '^', [K+'KLINKER_BELI_TON', K+'KANTONG_TON', K+'KANTONG_RESEP', K+'BATUBARA_KLINKER', K+'BATUBARA_UMPAN']),
]
SISIP_BLOK = [
 ('Unit Economics', '^', ('PER UNIT BARANG JADI (TON; BATA RINGAN M3)', [K+'HARGA_JUAL', B(K+'BIAYA_UNIT', **T), B(K+'MARGIN_UNIT', tebal=1), K+'RAW_PER_KLINKER',
                                                                         K+'BIAYA_KLINKER', K+'BIAYA_RAW_MEAL', K+'ADITIF_TON', K+'LISTRIK_TON', K+'KANTONG_RP',
                                                                         K+'DA_TON', K+'ENERGI_M3', K+'BIAYA_AAC', K+'BAURAN_KANTONG', K+'KILN_UTIL'])),
]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = {K + 'FSLI_' + x for x in '1 2 3 4 5 6 7 PDPT IKT'.split()}
SARING = {}
BULANAN = {K+'HARGA_IKUTAN_L3', K+'JAM_KILN', K+'PORSI_KLINKER_BELI', K+'NILAI_KALOR', K+'HARGA_KLINKER_BELI', K+'HARGA_BATUBARA'}
TOTAL = {i: 'rumus' for i in [K + x for x in 'HARGA_JUAL BIAYA_UNIT MARGIN_UNIT RAW_PER_KLINKER BIAYA_KLINKER BIAYA_RAW_MEAL ADITIF_TON LISTRIK_TON KANTONG_RP DA_TON ENERGI_M3 BIAYA_AAC BAURAN_KANTONG'.split()]}
TOTAL.update({K+x: '' for x in 'KILN_UTIL FAKTOR_KLINKER REND_RAW REND_KILN REND_CETAK JAM_AUTOKLAF KLINKER_BELI_TON KANTONG_TON KANTONG_RESEP BATUBARA_KLINKER BATUBARA_UMPAN'.split()})
FORMAT = {K+'JAM_RAW': '0.0000', K+'JAM_KILN': '0.0000', K+'JAM_FINISH': '0.0000', K+'JAM_CETAK': '0.0000', K+'SIKLUS_UNIT': '0.0000', K+'JAM_ORANG_TAHAP': '0.000',
          K+'JAM_AUTOKLAF': '0.0000', K+'KANTONG_TON': '#,##0.00', K+'KANTONG_RESEP': '#,##0.00', K+'BATUBARA_KLINKER': '0.0000', K+'BATUBARA_UMPAN': '0.0000',
          K+'ISI_SAK': '0.00', K+'ISI_SAK_MORTAR': '0.00', K+'RESEP_RAW': '0.00', K+'SEMEN_M3': '0.000', K+'PASIR_M3': '0.000', K+'FAKTOR_KLINKER': '0.000',
          K+'KLINKER_BELI_TON': '0.000', K+'PANAS_SPESIFIK': '#,##0', K+'NILAI_KALOR': '#,##0', K+'LISTRIK_RAW': '0.0', K+'LISTRIK_FINISH': '0.0', K+'BOILER_M3': '0.0',
          E+'ORANG_PER_LINI': '0', E+'HC_HARIAN': '0', E+'KAP_JAM': '#,##0.0', K+'JAM_SIKLUS': '0'}
LABEL = {K+'LOSS_FINISH': 'Rendemen penggilingan semen (baris registry berlabel susut)', K+'LOSS_MORTAR': 'Rendemen pencampuran mortar (baris registry berlabel susut)'}
CATATAN = [
 'Data REKAAN. Paket ini tidak punya kunci hitung tangan; angka dibuktikan sama dengan mesin hitung dan lolos uji ubah asumsi.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Satuan produk ton, kecuali bata ringan dalam m3. Empat produk: semen kantong, semen curah, bata ringan, mortar instan.',
 'Alir tahap semen: penggilingan bahan baku, pembakaran klinker, penggilingan semen, pengantongan atau curah. Bata ringan: pencetakan dan autoklaf. Mortar: pencampuran.',
 'Engine tidak punya rute per produk: tahap yang tidak dilalui diisi rendemen 1 dan jam mesin 0. Rendemen kosong dihitung nol, bukan penuh.',
 'Rendemen kiln menyerap faktor klinker dan porsi klinker beli, sehingga rantai tahap dihitung dalam ton semen.',
 'Batubara per ton umpan kiln = panas spesifik dibagi nilai kalor, dikali rendemen klinker fisik.',
 'Biaya tambang sendiri masuk sebagai harga beli batu kapur dan tanah liat.',
 'Reject bata ringan dinilai pada nilai realisasi neto saat terbentuk dan mengurangi biaya bata ringan.',
 'Seluruh biaya SDM langsung dibagi ke produk menurut jam orang.',
 'Shift tambahan terbuka bila jam mesin melebihi jam shift dasar, sampai sebanyak shift cadangan. Biayanya melompat per shift.',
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
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket PRD-14 fase 6, mesin hitung berdimensi')
