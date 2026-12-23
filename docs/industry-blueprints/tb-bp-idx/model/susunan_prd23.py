"""Susunan workbook PRD-23 (pabrik kabel listrik, panel listrik, dan lampu rekaan: kabel instalasi dan kabel daya berharga terikat
tembaga, panel listrik per pesanan, lampu dan perlengkapan): lapis khusus dan skenario, di atas lapis umum dan engine E2.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py, engine di susunan_e2.py (dipakai apa adanya).
Skenario: data rekaan tiga bulan `backtest/PRD-23/masukan` (skenario_prd23/tulis_masukan.py). Paket ini TIDAK punya kunci
hitung tangan; buktinya Excel lawan mesin dan uji ubah asumsi (uji_prd23.sh, uji_ubah_prd23.py).
Baris CEK lapis khusus yang membandingkan dengan data AKTUAL tidak ditampilkan: di bulan BP isian aktualnya kosong.
CEK_JAM_ESTIMASI (jam teknisi lawan estimasi, dua-duanya isian tetap) ditampilkan di Asumsi di bawah JAM_ESTIMASI, bukan di lembar Cek:
baris itu tetap (kolom D) sehingga tidak ikut jumlah cek bulanan.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_e2 as E2
from susunan_umum import A, B, R, T
from datetime import date

ENTITAS = 'PABRIK KABEL, PANEL, DAN LAMPU REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.PRD23.'
E = 'L2.E2.'

SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'PENJUALAN', '^', [K+'HARGA_ACUAN_TEMBAGA', K+'HARGA_KONVERSI', K+'DISKON_KANAL', K+'RETUR_KANAL']),
 ('Asumsi', 'PENJUALAN', None, [K+'AFAL_JUAL_PCT', K+'NRV_AFAL']),
 ('Asumsi', 'KAPASITAS DAN JAM', '^', [K + x for x in 'LINI_L3 SHIFT_L3 JAM_SHIFT_L3 KAP_JAM_L3 SETUP_JAM SETUP_KALI HENTI_LAIN_PCT UTIL_NORMAL ORANG_LINI'.split()]),
 ('Asumsi', 'KAPASITAS DAN JAM', E+'BIAYA_SHIFT_DASAR', [E+'HC_HARIAN']),
 ('Asumsi', 'KAPASITAS DAN JAM', None, [K + x for x in 'JAM_TEKNISI JAM_PERBAIKAN JAM_ESTIMASI CEK_JAM_ESTIMASI JAM_ORANG_LAIN JAM_MESIN_STD REJECT_STASIUN REWORK_L3'.split()]),
 ('Asumsi', 'RESEP', '^', [K + x for x in 'KG_TEMBAGA_M KG_COMPOUND_M QTY_KOMPONEN KOMPONEN_TAMBAHAN PELAT_UNIT CAT_UNIT KOMPONEN_LAMPU PANJANG_DRUM SELISIH_PAKAI_STD'.split()]),
 ('Asumsi', 'RESEP', None, [K+'ENERGI_STD']),
 ('Asumsi', 'HARGA BAHAN DAN ENERGI', '^', [K + x for x in 'HARGA_PO ONGKOS_ANGKUT POTONGAN_LOT SUSUT_TERIMA HARGA_ENERGI_L3'.split()]),
 ('Asumsi', 'STOK', '^', [K+'HARI_STOK', K+'HARI_BDP', K+'HARI_FG']),
 ('Asumsi', 'OVERHEAD PABRIK, BAGIAN DASAR PER BULAN', None, [K+'POOL_VAR_L3']),
 ('Asumsi', 'SDM', 'L1.9.TARIF_JAM_HARIAN', [K+'TARIF_BORONG_L3']),
 ('Penjualan', 'PENDAPATAN', '^', [K+'HARGA_JUAL_TEMBAGA']),
 ('Produksi', 'MUTASI BAHAN', '^', [K+'HARGA_LANDED']),
 ('Produksi', 'KAPASITAS', '^', [K+'HENTI_TOTAL', K+'JAM_ORANG_PANEL', K+'JAM_ORANG_LAIN_EF']),
 ('Produksi', 'KAPASITAS', E+'JAM_ORANG_P', [E+'KAP_BULAN', E+'HC_STASIUN', E+'JAM_ORANG_TERSEDIA', E+'JAM_ORANG_EFEKTIF']),
 ('Cek', 'BATAS OPERASI', None, ['L1.9.CEK_HC', E+'CEK_JAM_ORANG']),   # jam orang termasuk operator shift cadangan yang dibuka (BP-SKEMA §15)
]
SISIP_BLOK = [  # (sheet, sesudah blok, blok baru)
 ('Produksi', 'PEMAKAIAN BAHAN', ('RESEP DARI BOM DAN KEMASAN', [K+'RESEP_KOMPONEN', K+'DRUM_PER_UNIT'])),
 ('Unit Economics', '^', ('PER UNIT', [K+'VOL_UNIT', K+'HARGA_NETO_U', K+'BAHAN_U', K+'UPAH_U', K+'ENERGI_U', K+'OVH_U', B(K+'BIAYA_U', **T), B(K+'MARGIN_U', tebal=1),
                                      K+'WIP_U', K+'PENY_UNIT', K+'CASH_COST_U', K+'KONVERSI_UNIT', K+'BIAYA_BOX'])),
 ('Unit Economics', 'PER UNIT', ('TEMBAGA', [K+'NILAI_TEMBAGA_M', K+'PREMI_KONVERSI', K+'SELISIH_WAKTU_CU', K+'YIELD_TEMBAGA', K+'HARGA_LOT_TERPAKAI'])),
 ('Unit Economics', 'TEMBAGA', ('RINGKASAN PABRIK', [K+'PDPT_KABEL', K+'PDPT_PANEL', K+'MARGIN_PANEL', K+'UTIL_STASIUN', K+'UTIL_EKSTRUDER', K+'BIAYA_MENGANGGUR',
                                                    K+'PERSEDIAAN_TOTAL', K+'VAR_PAKAI_RP'])),
]
URUT_BLOK = {'Asumsi': ['SKENARIO', 'PENJUALAN', 'KALENDER DAN INDEKS', 'KAPASITAS DAN JAM', 'RESEP', 'HARGA BAHAN DAN ENERGI', 'STOK',
                        'OVERHEAD PABRIK, BAGIAN DASAR PER BULAN', 'OVERHEAD PABRIK MENGIKUTI JAM MESIN', 'SDM', 'BEBAN JUAL DAN UMUM', 'ASET TETAP DAN SEWA',
                        'PENDANAAN', 'MODAL KERJA', 'PAJAK', 'SALDO AWAL']}
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = {E+'MARGIN_UNIT'}                     # hanya dirujuk MARGIN_PANEL; sama dengan MARGIN_U panel
SARING = {E+'SHIFT_CADANGAN': [('stranding dan ekstrusi',)], E+'BIAYA_SHIFT_DASAR': [('stranding dan ekstrusi',)], 'L1.11.CAPEX': [('lini ekstrusi baru',)],
          'L1.12.CAIR': [('kredit investasi',)], 'L1.12.ANGSURAN': [('kredit investasi',)]}
BULANAN = {K+'HARGA_PO', K+'HARGA_ACUAN_TEMBAGA'}
_rumus = 'HARGA_NETO_U BAHAN_U UPAH_U ENERGI_U OVH_U BIAYA_U MARGIN_U WIP_U PENY_UNIT CASH_COST_U KONVERSI_UNIT BIAYA_BOX NILAI_TEMBAGA_M PREMI_KONVERSI ' \
         'SELISIH_WAKTU_CU YIELD_TEMBAGA HARGA_LOT_TERPAKAI MARGIN_PANEL UTIL_STASIUN UTIL_EKSTRUDER HENTI_TOTAL JAM_ORANG_PANEL JAM_ORANG_LAIN_EF ' \
         'RESEP_KOMPONEN DRUM_PER_UNIT HARGA_LANDED HARGA_JUAL_TEMBAGA CEK_JAM_ESTIMASI'.split()
TOTAL = {K + x: '' for x in _rumus}
TOTAL.update({K+'VOL_UNIT': 'jumlah', K+'PERSEDIAAN_TOTAL': 'akhir', E+'KAP_BULAN': 'jumlah', E+'HC_STASIUN': '', E+'HC_HARIAN': ''})
FORMAT = {K+'KG_TEMBAGA_M': '0.0000', K+'KG_COMPOUND_M': '0.0000', K+'JAM_MESIN_STD': '0.000000', K+'JAM_ORANG_LAIN': '0.0000', K+'JAM_ORANG_LAIN_EF': '0.0000',
          K+'JAM_ORANG_PANEL': '0.00', K+'DRUM_PER_UNIT': '0.00000', K+'CAT_UNIT': '0.00', K+'ENERGI_STD': '0.0000', K+'HARGA_LANDED': '#,##0.00',
          K+'HENTI_TOTAL': '0.0%', K+'UTIL_STASIUN': '0.0%', K+'UTIL_EKSTRUDER': '0.0%', K+'YIELD_TEMBAGA': '0.00%', E+'HC_STASIUN': '0',
          K+'BIAYA_U': '#,##0.00', K+'MARGIN_U': '#,##0.00', K+'HARGA_NETO_U': '#,##0.00', K+'PENY_UNIT': '#,##0.00', K+'NILAI_TEMBAGA_M': '#,##0.00',
          K+'PREMI_KONVERSI': '#,##0.00', K+'SELISIH_WAKTU_CU': '#,##0.00', K+'HARGA_LOT_TERPAKAI': '#,##0.00', K+'HARGA_JUAL_TEMBAGA': '#,##0.00'}
LABEL = {K+'HARGA_LANDED': 'Harga landed per satuan diterima', K+'HARGA_JUAL_TEMBAGA': 'Harga jual daftar terikat tembaga', E+'HC_HARIAN': 'Pekerja harian',
         K+'PANJANG_DRUM': 'Panjang kabel per drum (panel dan lampu: unit per kemasan)'}
CATATAN = [
 'Data rekaan. Paket ini TIDAK punya kunci hitung tangan. Buktinya: workbook sama dengan mesin hitung sel demi sel dan uji ubah asumsi.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Satuan kabel meter; satuan panel dan lampu unit.',
 'Harga jual = premi konversi + tembaga per meter x harga acuan tembaga bulan itu. Panel dan lampu tanpa tembaga di resep: harga = nilai kontrak atau daftar harga.',
 'Harga jual sama untuk semua kanal; perbedaan kanal lewat potongan dan retur.',
 'Komponen panel = BOM + komponen tambahan di luar BOM. Drum dan kemasan per unit = 1 / panjang per drum (panel: satu peti per unit; lampu: unit per karton).',
 'Cat dipakai per unit keluar stasiun fabrikasi box (panel) dan perakitan lampu (lampu), dua titik pakai proses.',
 'Jam orang perakitan panel = jam teknisi + jam perbaikan setelah FAT. Stasiun lain memakai jam orang per unit dari studi waktu.',
 'Waktu henti termasuk jam setup per penggantian. Shift tambahan stranding dan ekstrusi terbuka bila jam lini melebihi shift dasar; biayanya melompat per shift.',
 'Rute produk: kabel lewat drawing, ekstrusi, dan uji; panel lewat fabrikasi box dan FAT; lampu hanya perakitan lampu (penanda "Tidak melewati stasiun" di Asumsi). Upah borongan hanya di perakitan lampu, per unit lampu keluar.',
 'Listrik, air, dan pemeliharaan mesin pabrik punya bagian yang mengikuti jam mesin. Bagian dasar overhead tetap jumlah per bulan.',
 'Overhead tetap dibebankan ke produk sampai utilisasi normal; sisanya beban kapasitas menganggur.',
 'Target stok bulan terakhir memakai volume bulan itu sendiri.',
 'Cek pembanding aktual lapis khusus (susut terima, pemakaian, kekurangan komponen, tembaga, meter, pesanan panel, hasil baik, pendapatan GL, overhead GL) tidak ditampilkan: bulan BP tanpa data aktual.',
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
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket PRD-23 fase 6, mesin hitung berdimensi')
