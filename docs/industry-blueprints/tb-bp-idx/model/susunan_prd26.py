"""Susunan workbook PRD-26 (percetakan rekaan: kemasan karton lipat, label dan stiker, cetak komersial dan buku; satuan pcs): lapis khusus
dan skenario, di atas lapis umum dan engine E2.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py, engine di susunan_e2.py (dipakai apa adanya).
Skenario: data rekaan tiga bulan `backtest/PRD-26/masukan` (skenario_prd26/tulis_masukan.py). Paket ini TIDAK punya kunci
hitung tangan; buktinya Excel lawan mesin dan uji ubah asumsi (uji_prd26.sh, uji_ubah_prd26.py).
Baris CEK lapis khusus yang membandingkan dengan data AKTUAL tidak ditampilkan: di bulan BP isian aktualnya kosong.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_e2 as E2
from susunan_umum import A, B, R, T
from datetime import date

ENTITAS = 'PERCETAKAN REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.PRD26.'
E = 'L2.E2.'

SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'PENJUALAN', '^', [K + x for x in 'HARGA_PCS REVISI_KALI REVISI_DITAGIH TARIF_REVISI DISKON_KANAL RETUR_KANAL'.split()]),
 ('Asumsi', 'PENJUALAN', None, [K+'AFAL_JUAL_PCT', K+'NRV_AFAL']),
 ('Asumsi', 'KAPASITAS DAN JAM', '^', [K + x for x in 'LINI_L3 SHIFT_L3 JAM_SHIFT_L3 KAP_JAM_L3 SETUP_JAM SETUP_KALI HENTI_LAIN_PCT UTIL_NORMAL ORANG_LINI'.split()]),
 ('Asumsi', 'KAPASITAS DAN JAM', E+'BIAYA_SHIFT_DASAR', [E+'HC_HARIAN']),
 ('Asumsi', 'KAPASITAS DAN JAM', None, [K + x for x in 'LEMBAR_PER_JAM JAM_MR_JOB JAM_MESIN_LAIN JAM_ORANG_STD'.split()]),
 ('Asumsi', 'RESEP', '^', [K + x for x in 'UP PCS_PER_JOB PLATE_PER_JOB PLATE_ULANG TINTA_LEMBAR FILM_PCS LEM_PCS SUBKON_PCS KARTON_PCS SELISIH_PAKAI_STD'.split()]),
 ('Asumsi', 'RESEP', None, [K+'ENERGI_STD']),
 ('Asumsi', 'HARGA BAHAN DAN ENERGI', '^', [K+'HARGA_BAHAN_L3', K+'HARGA_ENERGI_L3']),
 ('Asumsi', 'STOK', '^', [K+'HARI_STOK', K+'HARI_BDP', K+'HARI_FG']),
 ('Asumsi', 'OVERHEAD PABRIK, BAGIAN DASAR PER BULAN', None, [K+'POOL_VAR_L3']),
 ('Asumsi', 'SDM', 'L1.9.TARIF_JAM_HARIAN', [K+'TARIF_BORONG_L3']),
 ('Penjualan', 'VOLUME', '^', [K+'HARGA_JOB']),
 ('Produksi', 'KAPASITAS', '^', [K+'HENTI_TOTAL', K+'JAM_MESIN_CETAK', K+'JAM_MESIN_LAIN_EF']),
 ('Produksi', 'KAPASITAS', E+'JAM_ORANG_P', [E+'KAP_BULAN', E+'HC_STASIUN']),
 ('Cek', 'BATAS OPERASI', None, ['L1.9.CEK_HC', K+'CEK_REVISI']),
]
SISIP_BLOK = [  # (sheet, sesudah blok, blok baru)
 ('Asumsi', 'RESEP', ('WASTE DAN CETAK ULANG', [K + x for x in 'WASTE_MAKE_READY WASTE_JALAN CETAK_ULANG_PCT REJECT_LAIN REWORK_L3'.split()])),
 ('Produksi', 'PEMAKAIAN BAHAN', ('RESEP DAN WASTE DARI JOB', [K + x for x in 'KERTAS_PCS PLATE_PCS TINTA_PCS WASTE_CETAK REJECT_LAIN_EF'.split()])),
 ('Unit Economics', '^', ('PER PCS', [K+'HARGA_NETO_U', K+'BAHAN_U', K+'UPAH_U', K+'ENERGI_U', K+'OVH_U', B(K+'BIAYA_U', **T), B(K+'MARGIN_U', tebal=1), K+'WIP_U',
                                     K+'PENY_UNIT', K+'CASH_COST_U'])),
 ('Unit Economics', 'PER PCS', ('RINCIAN JOB DAN MESIN', [K + x for x in 'VOL_PCS HARGA_JOB_U KERTAS_U PLATE_TINTA_U FINISHING_U WASTE_TOTAL JAM_MESIN_PCS UTIL_CETAK UTIL_STASIUN'.split()])),
 ('Unit Economics', 'RINCIAN JOB DAN MESIN', ('RINGKASAN PABRIK', [K+'BIAYA_MENGANGGUR', K+'PERSEDIAAN_TOTAL', K+'VAR_PAKAI_RP'])),
]
URUT_BLOK = {'Asumsi': ['SKENARIO', 'PENJUALAN', 'KALENDER DAN INDEKS', 'KAPASITAS DAN JAM', 'RESEP', 'WASTE DAN CETAK ULANG', 'HARGA BAHAN DAN ENERGI', 'STOK',
                        'OVERHEAD PABRIK, BAGIAN DASAR PER BULAN', 'OVERHEAD PABRIK MENGIKUTI JAM MESIN', 'SDM', 'BEBAN JUAL DAN UMUM', 'ASET TETAP DAN SEWA',
                        'PENDANAAN', 'MODAL KERJA', 'PAJAK', 'SALDO AWAL']}
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = set()
SARING = {E+'SHIFT_CADANGAN': [('cetak',)], E+'BIAYA_SHIFT_DASAR': [('cetak',)], 'L1.11.CAPEX': [('mesin pons otomatis baru',)],
          'L1.12.CAIR': [('kredit investasi',)], 'L1.12.ANGSURAN': [('kredit investasi',)]}
BULANAN = {K+'HARGA_BAHAN_L3'}
_rumus = 'HARGA_NETO_U BAHAN_U UPAH_U ENERGI_U OVH_U BIAYA_U MARGIN_U WIP_U PENY_UNIT CASH_COST_U HARGA_JOB_U KERTAS_U PLATE_TINTA_U FINISHING_U ' \
         'WASTE_TOTAL JAM_MESIN_PCS UTIL_CETAK UTIL_STASIUN HENTI_TOTAL JAM_MESIN_CETAK JAM_MESIN_LAIN_EF KERTAS_PCS PLATE_PCS TINTA_PCS WASTE_CETAK ' \
         'REJECT_LAIN_EF HARGA_JOB'.split()
TOTAL = {K + x: '' for x in _rumus}
TOTAL.update({K+'VOL_PCS': 'jumlah', K+'PERSEDIAAN_TOTAL': 'akhir', K+'CEK_REVISI': '', E+'KAP_BULAN': 'jumlah', E+'HC_STASIUN': '', E+'HC_HARIAN': ''})
FORMAT = {K+'JAM_MESIN_LAIN': '0.000000', K+'JAM_MESIN_LAIN_EF': '0.000000', K+'JAM_MESIN_CETAK': '0.000000', K+'JAM_ORANG_STD': '0.000000',
          K+'JAM_MESIN_PCS': '0.000000', K+'TINTA_LEMBAR': '0.0000', K+'TINTA_PCS': '0.000000', K+'FILM_PCS': '0.000', K+'LEM_PCS': '0.0000',
          K+'SUBKON_PCS': '0.00', K+'KARTON_PCS': '0.00000', K+'KERTAS_PCS': '0.0000', K+'PLATE_PCS': '0.000000', K+'UP': '0.0', K+'PLATE_ULANG': '0.0',
          K+'JAM_MR_JOB': '0.0', K+'ENERGI_STD': '0.00000', K+'REVISI_DITAGIH': '0.0', K+'CEK_REVISI': '0.0', E+'HC_STASIUN': '0',
          K+'HARGA_JOB': '#,##0.00', K+'HARGA_JOB_U': '#,##0.00', K+'BIAYA_U': '#,##0.00', K+'MARGIN_U': '#,##0.00', K+'HARGA_NETO_U': '#,##0.00',
          K+'BAHAN_U': '#,##0.00', K+'UPAH_U': '#,##0.00', K+'ENERGI_U': '#,##0.00', K+'OVH_U': '#,##0.00', K+'WIP_U': '#,##0.00', K+'PENY_UNIT': '#,##0.00',
          K+'CASH_COST_U': '#,##0.00', K+'KERTAS_U': '#,##0.00', K+'PLATE_TINTA_U': '#,##0.00', K+'FINISHING_U': '#,##0.00'}
LABEL = {K+'HARGA_JOB': 'Harga jual daftar per pcs termasuk revisi ditagih', E+'HC_HARIAN': 'Pekerja harian dan borongan',
         K+'HARGA_BAHAN_L3': 'Harga beli bahan per satuan', K+'CEK_REVISI': 'Revisi belum ditagih per job (negatif: ditagih melebihi revisi)'}
CATATAN = [
 'Data rekaan. Paket ini TIDAK punya kunci hitung tangan. Buktinya: workbook sama dengan mesin hitung sel demi sel dan uji ubah asumsi.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Satuan produk adalah pcs hasil cetak. Kertas per pcs = 1 / up (pcs per lembar plano); buku memakai up 0,5 (dua lembar plano per pcs).',
 'Plate per pcs = (plate per job + plate ulang) / pcs per job. Tinta per pcs = tinta per lembar / up. Film, lem, jasa subkon, dan karton kemas diisi per pcs.',
 'Harga jual daftar = harga per pcs + revisi ditagih x tarif revisi / pcs per job, sama untuk semua kanal. Beda kanal lewat potongan dan retur.',
 'Jam mesin cetak = lembar per pcs / lembar per jam + jam make-ready per job / pcs per job. Stasiun lain memakai jam mesin per unit dari log mesin.',
 'Waste cetak = waste make-ready + lembar rusak jalan. Cetak ulang dicatat sebagai reject di uji dan kemas. Waste potong dan finishing dari catatan waste.',
 'Jasa subkon (jilid di luar) diisi sebagai bahan jasa tanpa hari stok, karena engine belum punya jalur jasa luar.',
 'Waktu henti termasuk jam setup per penggantian, dibagi jam kerja kotor. Shift tambahan cetak terbuka bila jam mesin melebihi shift dasar.',
 'Listrik, air, dan pemeliharaan mesin pabrik punya bagian yang mengikuti jam mesin. Bagian dasar overhead tetap jumlah per bulan.',
 'Overhead tetap dibebankan ke produk sampai utilisasi normal; sisanya beban kapasitas menganggur.',
 'Target stok bulan terakhir memakai volume bulan itu sendiri.',
 'Revisi belum ditagih ditampilkan di batas operasi, tidak ikut jumlah cek: nilai positif wajar (revisi ditanggung percetakan).',
 'Cek pembanding aktual lapis khusus (pemakaian, biaya job, kertas, jam mesin, mutasi barang jadi, hasil fisik, pendapatan GL, overhead GL) tidak ditampilkan: bulan BP tanpa data aktual.',
 'Golongan stasiun, basis upah, dan basis pemakaian bahan tidak bisa diubah dari Asumsi.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_rangka = dict(zip(('BARIS', 'BLOK'), U.rangka(E2.PENDAPATAN, E2.BEBAN_POKOK, E2.PERSEDIAAN)))
_khusus = dict(SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, URUT_BLOK=URUT_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, LEBUR=LEBUR, SARING=SARING, BULANAN=BULANAN, FORMAT=FORMAT,
               TOTAL=TOTAL, LABEL=LABEL)
globals().update(U.gabung(U, _rangka, E2, _khusus))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    U.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket PRD-26 fase 6, mesin hitung berdimensi')
