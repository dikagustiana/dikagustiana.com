"""Susunan workbook PRD-18 (pabrik cat dan kimia formulasi rekaan: cat dekoratif air dan solvent, cat industri, kimia formulasi):
lapis khusus dan skenario, di atas lapis umum dan engine E2.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py, engine di susunan_e2.py (dipakai apa adanya).
Skenario: data rekaan tiga bulan `backtest/PRD-18/masukan` (skenario_prd18/tulis_masukan.py). Paket ini TIDAK punya kunci
hitung tangan; buktinya Excel lawan mesin dan uji ubah asumsi (uji_prd18.sh, uji_ubah_prd18.py).
Baris CEK lapis khusus semuanya membandingkan dengan data AKTUAL dan tidak ditampilkan: di bulan BP isian aktualnya kosong.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_e2 as E2
from susunan_umum import A, B, R, T
from datetime import date

ENTITAS = 'PABRIK CAT DAN KIMIA FORMULASI REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.PRD18.'
E = 'L2.E2.'

SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'PENJUALAN', '^', [K+'DISKON_KANAL', K+'RETUR_KANAL']),
 ('Asumsi', 'PENJUALAN', None, [K+'AFAL_JUAL_PCT', K+'NRV_AFAL']),
 ('Asumsi', 'KAPASITAS DAN JAM', '^', [K + x for x in 'LINI_L3 SHIFT_L3 JAM_SHIFT_L3 KAP_JAM_L3 SETUP_JAM SETUP_KALI HENTI_LAIN_PCT UTIL_NORMAL ORANG_LINI'.split()]),
 ('Asumsi', 'KAPASITAS DAN JAM', E+'BIAYA_SHIFT_DASAR', [E+'HC_HARIAN']),
 ('Asumsi', 'KAPASITAS DAN JAM', None, [K + x for x in 'JAM_GILING_BATCH ULANG_GILING_PCT JAM_MESIN_LAIN JAM_ORANG_STD REJECT_STASIUN REWORK_L3'.split()]),
 ('Asumsi', 'RESEP', '^', [K + x for x in 'LITER_BATCH TAKARAN_BATCH KELEBIHAN_AKTIF TINTER_L KEMASAN_L SELISIH_PAKAI_STD'.split()]),
 ('Asumsi', 'HARGA BAHAN DAN ENERGI', '^', [K + x for x in 'HARGA_PO ONGKOS_ANGKUT POTONGAN_LOT SUSUT_TERIMA ENERGI_STD HARGA_ENERGI_L3'.split()]),
 ('Asumsi', 'STOK', '^', [K+'HARI_STOK', K+'HARI_BDP', K+'HARI_FG', K+'HAPUS_PCT']),
 ('Asumsi', 'OVERHEAD PABRIK, BAGIAN DASAR PER BULAN', None, [K+'POOL_VAR_L3']),
 ('Asumsi', 'SDM', 'L1.9.TARIF_JAM_HARIAN', [K+'TARIF_BORONG_L3']),
 ('Produksi', 'MUTASI BAHAN', '^', [K+'HARGA_LANDED']),
 ('Produksi', 'KAPASITAS', '^', [K+'HENTI_TOTAL', K+'JAM_MESIN_GILING', K+'JAM_MESIN_LAIN_EF']),
 ('Produksi', 'KAPASITAS', E+'JAM_ORANG_P', [E+'KAP_BULAN', E+'HC_STASIUN']),
 ('Cek', 'BATAS OPERASI', None, ['L1.9.CEK_HC']),
]
SISIP_BLOK = [  # (sheet, sesudah blok, blok baru)
 ('Produksi', 'PEMAKAIAN BAHAN', ('RESEP DARI KARTU FORMULA', [K+'RESEP_FORMULA', K+'RESEP_AKTIF'])),
 ('Unit Economics', '^', ('PER LITER', [K+'HARGA_NETO_U', K+'BAHAN_U', K+'UPAH_U', K+'ENERGI_U', K+'OVH_U', B(K+'BIAYA_U', **T), B(K+'MARGIN_U', tebal=1), K+'WIP_U',
                                       K+'PENY_UNIT', K+'CASH_COST_U'])),
 ('Unit Economics', 'PER LITER', ('RINCIAN BAHAN DAN MESIN PER LITER', [K+'PIGMEN_L', K+'TINTER_U', K+'KEMASAN_U', K+'SPREAD_KG', K+'JAM_MESIN_L', K+'OVH_JAM_MESIN',
                                                                         K+'UTIL_STASIUN'])),
 ('Unit Economics', 'RINCIAN BAHAN DAN MESIN PER LITER', ('VOLUME DAN RINGKASAN PABRIK', [K+'VOL_LITER', K+'BAURAN_UKURAN', K+'BIAYA_MENGANGGUR', K+'PERSEDIAAN_TOTAL',
                                                                                         K+'VAR_PAKAI_RP'])),
]
URUT_BLOK = {'Asumsi': ['SKENARIO', 'PENJUALAN', 'KALENDER DAN INDEKS', 'KAPASITAS DAN JAM', 'RESEP', 'HARGA BAHAN DAN ENERGI', 'STOK',
                        'OVERHEAD PABRIK, BAGIAN DASAR PER BULAN', 'OVERHEAD PABRIK MENGIKUTI JAM MESIN', 'SDM', 'BEBAN JUAL DAN UMUM', 'ASET TETAP DAN SEWA',
                        'PENDANAAN', 'MODAL KERJA', 'PAJAK', 'SALDO AWAL']}
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = set()
SARING = {E+'SHIFT_CADANGAN': [('dispersi dan penggilingan',)], E+'BIAYA_SHIFT_DASAR': [('dispersi dan penggilingan',)], 'L1.11.CAPEX': [('mesin giling baru',)],
          'L1.12.CAIR': [('kredit investasi',)], 'L1.12.ANGSURAN': [('kredit investasi',)]}
BULANAN = {K+'HARGA_PO'}
_rumus = 'HARGA_NETO_U BAHAN_U UPAH_U ENERGI_U OVH_U BIAYA_U MARGIN_U WIP_U PENY_UNIT CASH_COST_U PIGMEN_L TINTER_U KEMASAN_U SPREAD_KG JAM_MESIN_L ' \
         'OVH_JAM_MESIN UTIL_STASIUN BAURAN_UKURAN HENTI_TOTAL JAM_MESIN_GILING JAM_MESIN_LAIN_EF RESEP_FORMULA RESEP_AKTIF HARGA_LANDED'.split()
TOTAL = {K + x: '' for x in _rumus}
TOTAL.update({K+'VOL_LITER': 'jumlah', K+'PERSEDIAAN_TOTAL': 'akhir', E+'KAP_BULAN': 'jumlah', E+'HC_STASIUN': '', E+'HC_HARIAN': ''})
FORMAT = {K+'JAM_MESIN_GILING': '0.000000', K+'JAM_MESIN_LAIN_EF': '0.000000', K+'JAM_MESIN_LAIN': '0.000000', K+'JAM_ORANG_STD': '0.0000', K+'JAM_MESIN_L': '0.000000',
          K+'TINTER_L': '0.0000', K+'KEMASAN_L': '0.000', K+'RESEP_FORMULA': '0.0000', K+'RESEP_AKTIF': '0.0000', K+'ENERGI_STD': '0.000',
          K+'JAM_GILING_BATCH': '0.0', K+'HARGA_LANDED': '#,##0.00', K+'OVH_JAM_MESIN': '#,##0', E+'HC_STASIUN': '0', K+'BAURAN_UKURAN': '0.0%',
          K+'UTIL_STASIUN': '0.0%', K+'BIAYA_U': '#,##0.00', K+'MARGIN_U': '#,##0.00', K+'HARGA_NETO_U': '#,##0.00'}
LABEL = {K+'HARGA_LANDED': 'Harga landed per satuan diterima', E+'HC_HARIAN': 'Pekerja harian dan borongan'}
CATATAN = [
 'Data rekaan. Paket ini TIDAK punya kunci hitung tangan. Buktinya: workbook sama dengan mesin hitung sel demi sel dan uji ubah asumsi.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Satuan produk adalah liter. Harga jual daftar diisi per produk dan kanal; potongan sama untuk semua produk di satu kanal.',
 'Bahan formula per liter = kilogram per batch dibagi liter per batch. Bahan aktif kimia ditambah kelebihan dosis terhadap spesifikasi.',
 'Bahan formula dan bahan aktif dipakai per liter masuk penimbangan; tinter per liter keluar let-down dan tinting; kemasan per liter hasil baik.',
 'Harga bahan adalah harga landed: harga pesanan, potongan lot, ongkos angkut, dan susut terima.',
 'Jam mesin dispersi dan penggilingan dari jam giling per batch ditambah giling ulang, dibagi liter per batch. Stasiun lain memakai jam mesin per liter dari log mesin.',
 'Waktu henti setiap stasiun termasuk jam setup (cuci dan ganti warna) per penggantian.',
 'Shift tambahan dispersi terbuka bila jam mesin melebihi jam shift dasar, sampai sebanyak shift cadangan. Biayanya melompat per shift.',
 'Listrik, air, dan pemeliharaan mesin pabrik punya bagian yang mengikuti jam mesin. Bagian dasar overhead tetap jumlah per bulan.',
 'Overhead tetap dibebankan ke produk sampai utilisasi normal; sisanya beban kapasitas menganggur.',
 'Target stok bulan terakhir memakai volume bulan itu sendiri.',
 'Cek pembanding aktual lapis khusus (susut terima, pemakaian, mutasi barang jadi, keseimbangan fisik, pendapatan GL, overhead GL) tidak ditampilkan: bulan BP tanpa data aktual.',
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
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket PRD-18 fase 6, mesin hitung berdimensi')
