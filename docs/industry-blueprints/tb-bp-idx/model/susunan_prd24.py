"""Susunan workbook PRD-24 (pabrik alat kesehatan sekali pakai rekaan: sarung tangan, masker medis, kasa dan perban, produk steril;
satuan box): lapis khusus dan skenario, di atas lapis umum dan engine E2.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py, engine di susunan_e2.py (dipakai apa adanya).
Skenario: data rekaan tiga bulan `backtest/PRD-24/masukan` (skenario_prd24/tulis_masukan.py). Paket ini TIDAK punya kunci
hitung tangan; buktinya Excel lawan mesin dan uji ubah asumsi (uji_prd24.sh, uji_ubah_prd24.py).
Baris CEK lapis khusus yang membandingkan dengan data AKTUAL tidak ditampilkan: di bulan BP isian aktualnya kosong.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_e2 as E2
from susunan_umum import A, B, R, T
from datetime import date

ENTITAS = 'PABRIK ALAT KESEHATAN SEKALI PAKAI REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.PRD24.'
E = 'L2.E2.'

SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'PENJUALAN', '^', [K+'PERMINTAAN', K+'TAHAN_IZIN_PCT', K+'HARGA_BOX', K+'DISKON_KANAL', K+'RETUR_KANAL']),
 ('Asumsi', 'PENJUALAN', None, [K+'AFAL_JUAL_PCT', K+'NRV_AFAL']),
 ('Asumsi', 'KAPASITAS DAN JAM', '^', [K + x for x in 'LINI_L3 SHIFT_L3 JAM_SHIFT_L3 KAP_JAM_L3 SETUP_JAM SETUP_KALI HENTI_LAIN_PCT UTIL_NORMAL ORANG_LINI'.split()]),
 ('Asumsi', 'KAPASITAS DAN JAM', E+'BIAYA_SHIFT_DASAR', [E+'HC_HARIAN']),
 ('Asumsi', 'KAPASITAS DAN JAM', None, [K + x for x in 'JAM_MESIN_STD JAM_ORANG_STD REJECT_STASIUN'.split()]),
 ('Asumsi', 'RESEP', '^', [K + x for x in 'KOEF_BAHAN BOX_PER_PALET PALET_PER_SIKLUS KEMASAN_PRIMER_BOX KARTON_BOX SELISIH_PAKAI_STD'.split()]),
 ('Asumsi', 'RESEP', None, [K+'ENERGI_STD']),
 ('Asumsi', 'HARGA BAHAN DAN ENERGI', '^', [K + x for x in 'HARGA_PO ONGKOS_ANGKUT POTONGAN_LOT SUSUT_TERIMA HARGA_ENERGI_L3'.split()]),
 ('Asumsi', 'STOK', '^', [K+'HARI_STOK', K+'HARI_PROSES', K+'HARI_KARANTINA', K+'HARI_FG', K+'HAPUS_PCT']),
 ('Asumsi', 'OVERHEAD PABRIK, BAGIAN DASAR PER BULAN', None, [K+'POOL_VAR_L3']),
 ('Asumsi', 'SDM', 'L1.9.TARIF_JAM_HARIAN', [K+'TARIF_BORONG_L3']),
 ('Penjualan', 'VOLUME', '^', [K+'VOL_JUAL_TERSEDIA']),
 ('Penjualan', 'VOLUME', None, [K+'BAURAN_KANAL']),
 ('Produksi', 'RENCANA PRODUKSI', '^', [K+'HARI_BDP_TOTAL']),
 ('Produksi', 'MUTASI BAHAN', '^', [K+'HARGA_LANDED']),
 ('Produksi', 'KAPASITAS', '^', [K+'HENTI_TOTAL']),
 ('Produksi', 'KAPASITAS', E+'JAM_ORANG_P', [E+'KAP_BULAN', E+'HC_STASIUN']),
 ('Cek', 'BATAS OPERASI', None, ['L1.9.CEK_HC']),
]
SISIP_BLOK = [  # (sheet, sesudah blok, blok baru)
 ('Produksi', 'PEMAKAIAN BAHAN', ('RESEP DARI FORMULA DAN STERILISASI', [K+'RESEP_FORMULA', K+'SIKLUS_PER_BOX'])),
 ('Unit Economics', '^', ('PER BOX', [K+'HARGA_NETO_U', K+'BAHAN_U', K+'UPAH_U', K+'ENERGI_U', K+'OVH_U', B(K+'BIAYA_U', **T), B(K+'MARGIN_U', tebal=1), K+'WIP_U',
                                     K+'PENY_UNIT', K+'CASH_COST_U', K+'KONVERSI_BOX', K+'STERIL_U', K+'COPQ_U'])),
 ('Unit Economics', 'PER BOX', ('MUTU DAN LINI', [K+'VOL_BOX', K+'OUTPUT_JAM_LINI', K+'OUTPUT_JAM_MASKER', K+'UTIL_LINI', K+'UTIL_STASIUN', K+'RUGI_ABNORMAL'])),
 ('Unit Economics', 'MUTU DAN LINI', ('RINGKASAN PABRIK', [K+'BIAYA_MENGANGGUR', K+'PERSEDIAAN_TOTAL', K+'VAR_PAKAI_RP'])),
]
URUT_BLOK = {'Asumsi': ['SKENARIO', 'PENJUALAN', 'KALENDER DAN INDEKS', 'KAPASITAS DAN JAM', 'RESEP', 'HARGA BAHAN DAN ENERGI', 'STOK',
                        'OVERHEAD PABRIK, BAGIAN DASAR PER BULAN', 'OVERHEAD PABRIK MENGIKUTI JAM MESIN', 'SDM', 'BEBAN JUAL DAN UMUM', 'ASET TETAP DAN SEWA',
                        'PENDANAAN', 'MODAL KERJA', 'PAJAK', 'SALDO AWAL']}
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = set()
SARING = {E+'SHIFT_CADANGAN': [('lini celup',)], E+'BIAYA_SHIFT_DASAR': [('lini celup',)], 'L1.11.CAPEX': [('ruang aerasi steril baru',)],
          'L1.12.CAIR': [('kredit investasi',)], 'L1.12.ANGSURAN': [('kredit investasi',)]}
BULANAN = {K+'HARGA_PO', K+'PERMINTAAN', K+'TAHAN_IZIN_PCT', K+'HARGA_BOX'}
_rumus = 'HARGA_NETO_U BAHAN_U UPAH_U ENERGI_U OVH_U BIAYA_U MARGIN_U WIP_U PENY_UNIT CASH_COST_U KONVERSI_BOX STERIL_U COPQ_U OUTPUT_JAM_LINI ' \
         'OUTPUT_JAM_MASKER UTIL_LINI UTIL_STASIUN HENTI_TOTAL RESEP_FORMULA SIKLUS_PER_BOX HARGA_LANDED BAURAN_KANAL HARI_BDP_TOTAL'.split()
TOTAL = {K + x: '' for x in _rumus}
TOTAL.update({K+'VOL_BOX': 'jumlah', K+'VOL_JUAL_TERSEDIA': 'jumlah', K+'PERSEDIAAN_TOTAL': 'akhir', E+'KAP_BULAN': 'jumlah', E+'HC_STASIUN': '', E+'HC_HARIAN': ''})
FORMAT = {K+'JAM_MESIN_STD': '0.00000', K+'JAM_ORANG_STD': '0.000', K+'KOEF_BAHAN': '0.000', K+'RESEP_FORMULA': '0.000', K+'BOX_PER_PALET': '#,##0',
          K+'SIKLUS_PER_BOX': '0.0000000', K+'KEMASAN_PRIMER_BOX': '0.00', K+'KARTON_BOX': '0.00', K+'ENERGI_STD': '0.000', K+'HARGA_LANDED': '#,##0.00',
          K+'VOL_JUAL_TERSEDIA': '#,##0', K+'BAURAN_KANAL': '0.0%', K+'OUTPUT_JAM_LINI': '#,##0.00', K+'OUTPUT_JAM_MASKER': '#,##0.00', K+'HARI_BDP_TOTAL': '0',
          E+'HC_STASIUN': '0', K+'BIAYA_U': '#,##0.00', K+'MARGIN_U': '#,##0.00', K+'HARGA_NETO_U': '#,##0.00', K+'COPQ_U': '#,##0.00',
          K+'STERIL_U': '#,##0.00', K+'KONVERSI_BOX': '#,##0.00', K+'PENY_UNIT': '#,##0.00'}
LABEL = {K+'HARGA_LANDED': 'Harga landed per satuan diterima', K+'HARGA_BOX': 'Harga jual per box', E+'HC_HARIAN': 'Pekerja harian dan borongan',
         K+'VOL_JUAL_TERSEDIA': 'Volume jual setelah SKU tertahan izin'}
CATATAN = [
 'Data rekaan. Paket ini TIDAK punya kunci hitung tangan. Buktinya: workbook sama dengan mesin hitung sel demi sel dan uji ubah asumsi.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Satuan produk adalah box. Volume jual = permintaan x (1 - porsi SKU tertahan izin edar); yang tertahan dihitung penjualan hilang.',
 'Lateks atau nitril, bahan kimia compound, non-woven, dan kain kasa berkelompok FORMULA: resep dari koefisien bahan, dipakai per unit masuk.',
 'Jasa sterilisasi EO (jasa luar) diisi sebagai bahan: tarif per siklus sebagai harga, siklus per box = 1 / (box per palet x palet per siklus).',
 'Box per palet hanya diisi untuk produk steril; produk lain kosong sehingga siklus per box nol.',
 'Kemasan primer dan box dan karton per box baik. Hari barang dalam proses = hari proses + hari karantina (rilis lot dan aerasi steril).',
 'Rute produk: stasiun yang tidak dilewati ditandai YA di "Tidak melewati stasiun" (Asumsi); produk itu tidak masuk stasiun tersebut.',
 'Waktu henti termasuk jam setup per penggantian, dibagi jam kerja kotor. Shift tambahan lini celup terbuka bila jam mesin melebihi shift dasar.',
 'Listrik, air, dan pemeliharaan mesin pabrik punya bagian yang mengikuti jam mesin. Bagian dasar overhead tetap jumlah per bulan.',
 'Overhead tetap dibebankan ke produk sampai utilisasi normal; sisanya beban kapasitas menganggur.',
 'Penghapusan barang jadi (kedaluwarsa dan rusak) = porsi penghapusan x volume, dinilai biaya per unit, masuk beban pokok sebagai rugi abnormal.',
 'Target stok bulan terakhir memakai volume bulan itu sendiri.',
 'Cek pembanding aktual lapis khusus (susut terima, pemakaian, jam lini, rilis gudang, batch, mutasi barang jadi, hasil fisik, pendapatan GL, overhead GL) tidak ditampilkan: bulan BP tanpa data aktual.',
 'Kelompok bahan, basis upah, dan basis pemakaian bahan tidak bisa diubah dari Asumsi.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_rangka = dict(zip(('BARIS', 'BLOK'), U.rangka(E2.PENDAPATAN, E2.BEBAN_POKOK, E2.PERSEDIAAN)))
_khusus = dict(SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, URUT_BLOK=URUT_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, LEBUR=LEBUR, SARING=SARING, BULANAN=BULANAN, FORMAT=FORMAT,
               TOTAL=TOTAL, LABEL=LABEL)
globals().update(U.gabung(U, _rangka, E2, _khusus))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    U.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket PRD-24 fase 6, mesin hitung berdimensi')
