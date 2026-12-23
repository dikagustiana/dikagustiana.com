"""Susunan workbook PRD-21 (pabrik garmen dan kain rekaan: garmen FOB atasan dan bawahan, jasa jahit CMT, kain jadi rajut dan celup):
lapis khusus dan skenario, di atas lapis umum dan engine E2.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py, engine di susunan_e2.py (dipakai apa adanya).
Skenario: data rekaan tiga bulan `backtest/PRD-21/masukan` (skenario_prd21/tulis_masukan.py). Paket ini TIDAK punya kunci
hitung tangan; buktinya Excel lawan mesin dan uji ubah asumsi (uji_prd21.sh, uji_ubah_prd21.py).
Baris CEK lapis khusus semuanya membandingkan dengan data AKTUAL dan tidak ditampilkan: di bulan BP isian aktualnya kosong.
TARGET_JAM (dan EFISIENSI_TARGET) tidak ditampilkan: kain jadi tanpa SAM membuat bagi nol di baris memo itu.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_e2 as E2
from susunan_umum import A, B, R, T
from datetime import date

ENTITAS = 'PABRIK GARMEN DAN KAIN REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.PRD21.'
E = 'L2.E2.'

SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'PENJUALAN', '^', [K+'HARGA_FOB_CMT', K+'DISKON_KANAL', K+'RETUR_KANAL']),
 ('Asumsi', 'PENJUALAN', None, [K+'JATAH_KAIN', K+'KONSUMSI_CMT', K+'HARGA_KAIN_PEMBELI', K+'AFAL_JUAL_PCT', K+'NRV_AFAL']),
 ('Asumsi', 'KAPASITAS DAN JAM', '^', [K + x for x in 'LINI_L3 SHIFT_L3 JAM_SHIFT_L3 KAP_JAM_L3 SETUP_JAM SETUP_KALI HENTI_LAIN_PCT UTIL_NORMAL ORANG_LINI'.split()]),
 ('Asumsi', 'KAPASITAS DAN JAM', E+'BIAYA_SHIFT_DASAR', [E+'HC_HARIAN']),
 ('Asumsi', 'KAPASITAS DAN JAM', None, [K + x for x in 'SAM_JAM EFISIENSI_LINI JAM_ORANG_LAIN JAM_MESIN_STD REJECT_STASIUN REWORK_L3'.split()]),
 ('Asumsi', 'RESEP', '^', [K + x for x in 'METER_PCS_STD MARKER_EFF AKSESORI_PCS PCS_PER_KARTON KIMIA_UNIT ULANG_CELUP_PCT BENANG_METER SELISIH_PAKAI_STD'.split()]),
 ('Asumsi', 'RESEP', None, [K+'ENERGI_STD']),
 ('Asumsi', 'HARGA BAHAN DAN ENERGI', '^', [K + x for x in 'HARGA_PO ONGKOS_ANGKUT POTONGAN_LOT SUSUT_TERIMA HARGA_ENERGI_L3'.split()]),
 ('Asumsi', 'STOK', '^', [K+'HARI_STOK', K+'HARI_BDP', K+'HARI_FG']),
 ('Asumsi', 'OVERHEAD PABRIK, BAGIAN DASAR PER BULAN', None, [K+'POOL_VAR_L3']),
 ('Asumsi', 'SDM', 'L1.9.TARIF_JAM_HARIAN', [K+'TARIF_BORONG_L3']),
 ('Penjualan', 'PENDAPATAN', '^', [K+'KLAIM_CMT']),
 ('Produksi', 'MUTASI BAHAN', '^', [K+'HARGA_LANDED']),
 ('Produksi', 'KAPASITAS', '^', [K+'HENTI_TOTAL', K+'JAM_ORANG_JAHIT', K+'JAM_ORANG_LAIN_EF']),
 ('Produksi', 'KAPASITAS', E+'JAM_ORANG_P', [E+'KAP_BULAN', E+'HC_STASIUN', E+'JAM_ORANG_TERSEDIA', E+'JAM_ORANG_EFEKTIF']),
 ('Cek', 'BATAS OPERASI', None, [E+'CEK_JAM_ORANG', 'L1.9.CEK_HC']),
]
SISIP_BLOK = [  # (sheet, sesudah blok, blok baru)
 ('Produksi', 'PEMAKAIAN BAHAN', ('RESEP DARI POLA DAN KARTU BOM', [K+'KONSUMSI_KAIN', K+'KARTON_PER_PCS', K+'RESEP_KIMIA'])),
 ('Unit Economics', '^', ('PER UNIT', [K+'VOL_PCS', K+'BAURAN_STYLE', K+'HARGA_NETO_U', K+'BAHAN_U', K+'KAIN_U', K+'AKSESORI_U', K+'WASH_U', K+'UPAH_U', K+'ENERGI_U',
                                      K+'OVH_U', B(K+'BIAYA_U', **T), B(K+'MARGIN_U', tebal=1), K+'WIP_U', K+'PENY_UNIT', K+'CASH_COST_U', K+'BIAYA_KAIN_M'])),
 ('Unit Economics', 'PER UNIT', ('RINGKASAN PABRIK', [K+'UTIL_STASIUN', K+'BIAYA_MENGANGGUR', K+'PERSEDIAAN_TOTAL', K+'VAR_PAKAI_RP'])),
]
URUT_BLOK = {'Asumsi': ['SKENARIO', 'PENJUALAN', 'KALENDER DAN INDEKS', 'KAPASITAS DAN JAM', 'RESEP', 'HARGA BAHAN DAN ENERGI', 'STOK',
                        'OVERHEAD PABRIK, BAGIAN DASAR PER BULAN', 'OVERHEAD PABRIK MENGIKUTI JAM MESIN', 'SDM', 'BEBAN JUAL DAN UMUM', 'ASET TETAP DAN SEWA',
                        'PENDANAAN', 'MODAL KERJA', 'PAJAK', 'SALDO AWAL']}
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = set()
SARING = {E+'SHIFT_CADANGAN': [('jahit',)], E+'BIAYA_SHIFT_DASAR': [('jahit',)], 'L1.11.CAPEX': [('mesin stenter baru',)],
          'L1.12.CAIR': [('kredit investasi',)], 'L1.12.ANGSURAN': [('kredit investasi',)]}
BULANAN = {K+'HARGA_PO'}
_rumus = 'HARGA_NETO_U BAHAN_U KAIN_U AKSESORI_U WASH_U UPAH_U ENERGI_U OVH_U BIAYA_U MARGIN_U WIP_U PENY_UNIT CASH_COST_U BIAYA_KAIN_M BAURAN_STYLE UTIL_STASIUN ' \
         'HENTI_TOTAL JAM_ORANG_JAHIT JAM_ORANG_LAIN_EF KONSUMSI_KAIN KARTON_PER_PCS RESEP_KIMIA HARGA_LANDED KLAIM_CMT'.split()
TOTAL = {K + x: '' for x in _rumus}
TOTAL.update({K+'VOL_PCS': 'jumlah', K+'PERSEDIAAN_TOTAL': 'akhir', E+'KAP_BULAN': 'jumlah', E+'HC_STASIUN': '', E+'HC_HARIAN': '', E+'JAM_ORANG_TERSEDIA': 'jumlah', E+'JAM_ORANG_EFEKTIF': 'jumlah', E+'CEK_JAM_ORANG': 'jumlah'})
FORMAT = {K+'SAM_JAM': '0.000', K+'JAM_MESIN_STD': '0.000000', K+'JAM_ORANG_LAIN': '0.000', K+'JAM_ORANG_JAHIT': '0.0000', K+'JAM_ORANG_LAIN_EF': '0.000',
          K+'KONSUMSI_KAIN': '0.0000', K+'KARTON_PER_PCS': '0.00000', K+'RESEP_KIMIA': '0.00000', K+'KIMIA_UNIT': '0.000', K+'BENANG_METER': '0.000',
          K+'METER_PCS_STD': '0.00', K+'ENERGI_STD': '0.000', K+'HARGA_LANDED': '#,##0.00', K+'KLAIM_CMT': '0.00%', K+'BAURAN_STYLE': '0.0%', K+'UTIL_STASIUN': '0.0%',
          K+'JATAH_KAIN': '0.00', K+'KONSUMSI_CMT': '0.00', E+'HC_STASIUN': '0',
          K+'BIAYA_U': '#,##0.00', K+'MARGIN_U': '#,##0.00', K+'HARGA_NETO_U': '#,##0.00', K+'BIAYA_KAIN_M': '#,##0.00', K+'PENY_UNIT': '#,##0.00'}
LABEL = {K+'HARGA_LANDED': 'Harga landed per satuan diterima', K+'HARGA_FOB_CMT': 'Harga FOB atau ongkos jahit CMT', E+'HC_HARIAN': 'Pekerja harian dan borongan',
         K+'KLAIM_CMT': 'Klaim kelebihan kain CMT (% ongkos jahit)'}
CATATAN = [
 'Data rekaan. Paket ini TIDAK punya kunci hitung tangan. Buktinya: workbook sama dengan mesin hitung sel demi sel dan uji ubah asumsi.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Satuan garmen pcs, satuan kain jadi meter. Garmen CMT memakai kain titipan pembeli: kain tidak masuk persediaan; harga adalah ongkos jahit.',
 'Harga FOB atau ongkos jahit hanya diisi untuk pasangan produk dan kanal yang dilayani; klaim CMT nol bila harga kosong.',
 'Klaim CMT = kelebihan konsumsi kain di atas jatah x harga kain pembeli / ongkos jahit, menjadi porsi klaim pelanggan.',
 'Kain per pcs = pola bersih / efisiensi marker. Karton per pcs = 1 / pcs per karton. Zat warna termasuk celup ulang.',
 'Jam orang jahit = SAM / efisiensi lini. Stasiun lain memakai jam orang per unit dari studi waktu.',
 'Rute: Tidak melewati stasiun (YA) di Asumsi. Garmen tidak lewat rajut dan celup, CMT tidak lewat potong, kain jadi tidak lewat potong, jahit, dan washing. Efisiensi marker dan lini kosong untuk produk tanpa proses itu.',
 'Zat warna dan kimia dipakai per unit keluar stasiun titik pakai proses yang dilewati: washing dan finishing untuk garmen, celup kain untuk kain jadi.',
 'Waktu henti termasuk jam setup per penggantian. Shift tambahan jahit terbuka bila jam lini melebihi shift dasar; biayanya melompat per shift.',
 'Jam orang tersedia termasuk operator shift tambahan yang dibuka. Maret jahit di atas shift dasar (jam orang melebihi shift dasar), tertutup shift cadangan.',
 'Listrik, air, dan pemeliharaan mesin pabrik punya bagian yang mengikuti jam mesin. Bagian dasar overhead tetap jumlah per bulan.',
 'Overhead tetap dibebankan ke produk sampai utilisasi normal; sisanya beban kapasitas menganggur.',
 'Target stok bulan terakhir memakai volume bulan itu sendiri.',
 'Cek pembanding aktual lapis khusus (susut terima, pemakaian, kain per pcs, lot potong, finishing, titipan, hasil baik, pendapatan GL, overhead GL) tidak ditampilkan: bulan BP tanpa data aktual.',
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
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket PRD-21 fase 6, mesin hitung berdimensi')
