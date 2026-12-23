"""Susunan workbook PRD-25 (pabrik produk perawatan diri dan rumah tangga rekaan: produk cair (sampo dan sabun cair), deterjen bubuk,
sabun batangan, maklon private label; satuan pcs): lapis khusus dan skenario, di atas lapis umum dan engine E2.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py, engine di susunan_e2.py (dipakai apa adanya).
Skenario: data rekaan tiga bulan `backtest/PRD-25/masukan` (skenario_prd25/tulis_masukan.py). Paket ini TIDAK punya kunci
hitung tangan; buktinya Excel lawan mesin dan uji ubah asumsi (uji_prd25.sh, uji_ubah_prd25.py).
Baris CEK lapis khusus yang membandingkan dengan data AKTUAL tidak ditampilkan: di bulan BP isian aktualnya kosong.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_e2 as E2
from susunan_umum import A, B, R, T
from datetime import date

ENTITAS = 'PABRIK PRODUK PERAWATAN DIRI DAN RUMAH TANGGA REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.PRD25.'
E = 'L2.E2.'

SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'PENJUALAN', '^', [K+'HARGA_DAFTAR', K+'DISKON_KANAL', K+'RETUR_KANAL']),
 ('Asumsi', 'PENJUALAN', None, [K+'AFAL_JUAL_PCT', K+'NRV_AFAL']),
 ('Asumsi', 'KAPASITAS DAN JAM', '^', [K + x for x in 'LINI_L3 SHIFT_L3 JAM_SHIFT_L3 KAP_JAM_L3 SETUP_JAM SETUP_KALI HENTI_LAIN_PCT UTIL_NORMAL ORANG_LINI'.split()]),
 ('Asumsi', 'KAPASITAS DAN JAM', E+'BIAYA_SHIFT_DASAR', [E+'HC_HARIAN']),
 ('Asumsi', 'KAPASITAS DAN JAM', None, [K + x for x in 'JAM_MESIN_STD JAM_ORANG_STD REJECT_STASIUN REWORK_L3'.split()]),
 ('Asumsi', 'RESEP', '^', [K + x for x in 'TAKARAN_ISI OVERFILL RENDEMEN_BULK NOODLE_PCS PEWANGI_PCS KEMASAN_PCS LABEL_PCS PCS_PER_KARTON SELISIH_PAKAI_STD BERAT_BATANG_STD'.split()]),
 ('Asumsi', 'RESEP', None, [K+'ENERGI_STD']),
 ('Asumsi', 'HARGA BAHAN DAN ENERGI', '^', [K + x for x in 'HARGA_PO ONGKOS_ANGKUT POTONGAN_LOT SUSUT_TERIMA HARGA_ENERGI_L3'.split()]),
 ('Asumsi', 'STOK', '^', [K+'HARI_STOK', K+'HARI_BDP', K+'HARI_FG', K+'HAPUS_PCT']),
 ('Asumsi', 'OVERHEAD PABRIK, BAGIAN DASAR PER BULAN', None, [K+'POOL_VAR_L3']),
 ('Asumsi', 'SDM', 'L1.9.TARIF_JAM_HARIAN', [K+'TARIF_BORONG_L3']),
 ('Produksi', 'MUTASI BAHAN', '^', [K+'HARGA_LANDED']),
 ('Produksi', 'KAPASITAS', '^', [K+'HENTI_TOTAL']),
 ('Produksi', 'KAPASITAS', E+'JAM_ORANG_P', [E+'KAP_BULAN', E+'HC_STASIUN']),
 ('Cek', 'BATAS OPERASI', None, ['L1.9.CEK_HC']),
]
SISIP_BLOK = [  # (sheet, sesudah blok, blok baru)
 ('Produksi', 'PEMAKAIAN BAHAN', ('RESEP DARI TAKARAN DAN KEMASAN', [K+'BULK_PER_PCS', K+'KARTON_PCS'])),
 ('Unit Economics', '^', ('PER PCS', [K+'HARGA_NETO_U', K+'BAHAN_U', K+'UPAH_U', K+'ENERGI_U', K+'OVH_U', B(K+'BIAYA_U', **T), B(K+'MARGIN_U', tebal=1), K+'WIP_U',
                                     K+'BULK_U', K+'KEMASAN_U', K+'KONVERSI_UNIT', K+'PENY_UNIT', K+'CASH_COST_U', K+'COPQ_U'])),
 ('Unit Economics', 'PER PCS', ('MUTU DAN LINI', [K+'VOL_PCS', K+'OUTPUT_JAM_LINI', K+'UTIL_STASIUN'])),
 ('Unit Economics', 'MUTU DAN LINI', ('RINGKASAN PABRIK', [K+'BIAYA_MENGANGGUR', K+'PERSEDIAAN_TOTAL', K+'VAR_PAKAI_RP'])),
]
URUT_BLOK = {'Asumsi': ['SKENARIO', 'PENJUALAN', 'KALENDER DAN INDEKS', 'KAPASITAS DAN JAM', 'RESEP', 'HARGA BAHAN DAN ENERGI', 'STOK',
                        'OVERHEAD PABRIK, BAGIAN DASAR PER BULAN', 'OVERHEAD PABRIK MENGIKUTI JAM MESIN', 'SDM', 'BEBAN JUAL DAN UMUM', 'ASET TETAP DAN SEWA',
                        'PENDANAAN', 'MODAL KERJA', 'PAJAK', 'SALDO AWAL']}
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = set()
SARING = {E+'SHIFT_CADANGAN': [('filling dan capping',)], E+'BIAYA_SHIFT_DASAR': [('filling dan capping',)], 'L1.11.CAPEX': [('mesin filling tambahan',)],
          'L1.12.CAIR': [('kredit investasi',)], 'L1.12.ANGSURAN': [('kredit investasi',)]}
BULANAN = {K+'HARGA_PO', K+'HARGA_DAFTAR'}
_rumus = 'HARGA_NETO_U BAHAN_U UPAH_U ENERGI_U OVH_U BIAYA_U MARGIN_U WIP_U BULK_U KEMASAN_U KONVERSI_UNIT PENY_UNIT CASH_COST_U COPQ_U OUTPUT_JAM_LINI ' \
         'UTIL_STASIUN HENTI_TOTAL BULK_PER_PCS KARTON_PCS HARGA_LANDED'.split()
TOTAL = {K + x: '' for x in _rumus}
TOTAL.update({K+'VOL_PCS': 'jumlah', K+'PERSEDIAAN_TOTAL': 'akhir', E+'KAP_BULAN': 'jumlah', E+'HC_STASIUN': '', E+'HC_HARIAN': ''})
FORMAT = {K+'JAM_MESIN_STD': '0.00000', K+'JAM_ORANG_STD': '0.0000', K+'TAKARAN_ISI': '0.000', K+'OVERFILL': '0.0%', K+'RENDEMEN_BULK': '0.0%',
          K+'NOODLE_PCS': '0.000', K+'PEWANGI_PCS': '0.0000', K+'KEMASAN_PCS': '0.00', K+'LABEL_PCS': '0.00', K+'PCS_PER_KARTON': '#,##0',
          K+'BERAT_BATANG_STD': '0.000', K+'BULK_PER_PCS': '0.0000', K+'KARTON_PCS': '0.00000', K+'ENERGI_STD': '0.0000', K+'HARGA_LANDED': '#,##0.00',
          K+'OUTPUT_JAM_LINI': '#,##0.00', E+'HC_STASIUN': '0', K+'BIAYA_U': '#,##0.00', K+'MARGIN_U': '#,##0.00', K+'HARGA_NETO_U': '#,##0.00',
          K+'COPQ_U': '#,##0.00', K+'KONVERSI_UNIT': '#,##0.00', K+'PENY_UNIT': '#,##0.00', K+'BULK_U': '#,##0.00', K+'KEMASAN_U': '#,##0.00'}
LABEL = {K+'HARGA_LANDED': 'Harga landed per satuan diterima', E+'HC_HARIAN': 'Pekerja harian dan borongan'}
CATATAN = [
 'Data rekaan. Paket ini TIDAK punya kunci hitung tangan. Buktinya: workbook sama dengan mesin hitung sel demi sel dan uji ubah asumsi.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Satuan produk adalah pcs. Volume jual diisi langsung di engine (tidak ada pengisi lapis khusus).',
 'Bahan bulk per pcs = takaran isi x (1 + overfill) / rendemen bulk, dipakai per unit masuk dikurangi porsi regrind dan rework. Sabun batangan: takaran dan rendemen kosong, bulk per pcs 0.',
 'Noodle sabun, pewangi dan aktif per pcs masuk. Kemasan primer, label, dan karton per pcs baik; karton per pcs = 1 / pcs per karton.',
 'Kemasan primer diisi dalam unit setara (harga PO 1.000 per unit setara) karena satu harga dipakai untuk botol, pouch, dan refill (lihat CATATAN-PAKET.md).',
 'Rute produk: stasiun yang tidak dilewati ditandai YA di "Tidak melewati stasiun" (sabun batangan: mixing dan filling; produk lain: plodding). Jam mesin, jam orang, energi, dan reject di sana kosong.',
 'Waktu henti termasuk jam setup per penggantian, dibagi jam kerja kotor. Shift tambahan filling terbuka bila jam mesin melebihi shift dasar.',
 'Listrik, air, dan pemeliharaan mesin pabrik punya bagian yang mengikuti jam mesin. Bagian dasar overhead tetap jumlah per bulan.',
 'Overhead tetap dibebankan ke produk sampai utilisasi normal; sisanya beban kapasitas menganggur.',
 'Penghapusan barang jadi = porsi penghapusan x volume, dinilai biaya per unit, masuk beban pokok.',
 'Target stok bulan terakhir memakai volume bulan itu sendiri.',
 'Cek pembanding aktual lapis khusus (susut terima, pemakaian, berat batangan, bulk, kemasan, mutasi barang jadi, hasil fisik, pendapatan GL, overhead GL) tidak ditampilkan: bulan BP tanpa data aktual.',
 'Basis upah dan basis pemakaian bahan tidak bisa diubah dari Asumsi.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_rangka = dict(zip(('BARIS', 'BLOK'), U.rangka(E2.PENDAPATAN, E2.BEBAN_POKOK, E2.PERSEDIAAN)))
_khusus = dict(SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, URUT_BLOK=URUT_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, LEBUR=LEBUR, SARING=SARING, BULANAN=BULANAN, FORMAT=FORMAT,
               TOTAL=TOTAL, LABEL=LABEL)
globals().update(U.gabung(U, _rangka, E2, _khusus))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    U.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket PRD-25 fase 6, mesin hitung berdimensi')
