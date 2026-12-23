"""Susunan workbook PRD-61 (pabrik perakitan kendaraan bermotor rekaan dari kit terurai impor, dengan suku cadang purna jual):
lapis khusus dan skenario, di atas lapis umum dan engine E2.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e2.py
(dengan blok opsional E2.OPSI: garansi dan recall, rabat dan retur terutang, PPnBM, cadangan usang, harga USD).
Skenario: data rekaan tiga bulan `backtest/PRD-61/masukan` (skenario_prd61/tulis_masukan.py). Paket ini TIDAK punya kunci
hitung tangan; buktinya Excel lawan mesin dan uji ubah asumsi (uji_prd61.sh, uji_ubah_prd61.py).
Baris CEK lapis khusus yang membandingkan dengan data AKTUAL tidak ditampilkan: di bulan BP isian aktualnya kosong.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e2 as E2
from susunan_umum import A, B, R, T
from datetime import date

ENTITAS = 'PABRIK PERAKITAN KENDARAAN REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.PRD61.'
E = 'L2.E2.'
k = lambda s: [K + x for x in s.split()]

SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'PENJUALAN', '^', k('VOL_JUAL_PC HARGA_DAFTAR INSENTIF_DEALER HARI_INSENTIF RETUR_DEALER PPNBM_TARIF_PRODUK HARI_SETOR_PPNBM_PRODUK '
                               'GARANSI_PER_UNIT PELUANG_RECALL BIAYA_RECALL_UNIT GARANSI_PAKAI_PRODUK')),
 ('Asumsi', 'KALENDER DAN INDEKS', None, ['L1.1.KURS', K+'KURS_CATAT']),
 ('Asumsi', 'KAPASITAS DAN JAM', '^', k('LINI_PUSAT SHIFT_PUSAT JAM_SHIFT_PUSAT KAP_JAM_PUSAT HENTI_PUSAT ORANG_PUSAT KAP_NORMAL_PABRIK JAM_MESIN_UNIT_PS JAM_ORANG_UNIT_PS REJECT_PS')),
 ('Asumsi', 'RESEP', '^', k('RESEP_UNIT_LOKAL RESEP_UNIT_KIT RESEP_UNIT_CAT RESEP_SUKU_CADANG SELISIH_PAKAI_M REWORK_PRODUK ENERGI_PS')),
 ('Asumsi', 'HARGA BAHAN DAN ENERGI', '^', k('HARGA_KOMPONEN HARGA_CAT HARGA_SUKU_CADANG_BELI HARGA_PABEAN_KIT TARIF_BEA_KIT HARGA_LISTRIK')),
 ('Asumsi', 'STOK', '^', k('DIO_BAHAN_M HARI_WIP_PRODUK DIO_JADI_PRODUK AFKIR_PRODUK USANG_BAHAN USANG_JADI')),
 ('Asumsi', 'OVERHEAD PABRIK, BAGIAN DASAR PER BULAN', '^', k('LISTRIK_POOL PEML_MESIN_POOL PEML_BANGUNAN_POOL MUTU_POOL ASURANSI_POOL')),
 ('Penjualan', 'GARANSI DAN RECALL', '^', [K+'GARANSI_RECALL_UNIT']),
 ('Produksi', 'MUTASI BAHAN', '^', [K+'HARGA_KIT_DARAT']),
 ('Produksi', 'KAPASITAS', E+'JAM_ORANG_P', [E+'KAP_BULAN', E+'HC_STASIUN']),
 ('Cek', 'BATAS OPERASI', None, ['L1.9.CEK_HC']),
 ('Produksi', 'BIAYA PRODUKSI DAN BARANG JADI', E+'HPP_UNIT', [E+'MARGIN_UNIT']),
 ('Aset dan Utang', 'ASET TETAP', 'L1.11.AKUM', ['L1.11.NILAI_BUKU']),
]
SISIP_BLOK = [  # (sheet, sesudah blok, blok baru)
 ('Unit Economics', '^', ('PER UNIT RAKITAN', [K+'HARGA_NETO_MEMO', K+'BAHAN_UNIT', K+'BEA_UNIT', B(K+'BIAYA_UNIT_MEMO', **T), B(K+'MARGIN_UNIT_MEMO', tebal=1),
                                              K+'JAM_ORANG_UNIT_MEMO', K+'PERKAKAS_PENY_UNIT', K+'MIX_UNIT', K+'UTIL_MEMO'])),
 ('Unit Economics', 'PER UNIT RAKITAN', ('PER SUKU CADANG', [B(K+'BIAYA_SUKU_CADANG', **T), B(K+'MARGIN_SUKU_CADANG', tebal=1)])),
 ('Unit Economics', 'PER SUKU CADANG', ('KIT IMPOR, BEA, DAN KURS', [K+'BEA_MODEL', K+'KURS_BEDA_MEMO'])),
 ('Unit Economics', 'KIT IMPOR, BEA, DAN KURS', ('PETA POS LAPORAN LAPIS KHUSUS', [K + 'FSLI_%d' % n for n in range(1, 22)])),
]
URUT_BLOK = {'Asumsi': ['SKENARIO', 'PENJUALAN', 'KALENDER DAN INDEKS', 'KAPASITAS DAN JAM', 'RESEP', 'HARGA BAHAN DAN ENERGI', 'STOK',
                        'OVERHEAD PABRIK, BAGIAN DASAR PER BULAN', 'OVERHEAD PABRIK MENGIKUTI JAM MESIN', 'SDM', 'BEBAN JUAL DAN UMUM', 'ASET TETAP DAN SEWA',
                        'PENDANAAN', 'MODAL KERJA', 'PAJAK', 'SALDO AWAL']}
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
SARING = {E+'SHIFT_CADANGAN': [('rakit dan uji akhir',)], E+'BIAYA_SHIFT_DASAR': [('rakit dan uji akhir',)], 'L1.11.CAPEX': [('perkakas dan cetakan model baru',)],
          'L1.12.CAIR': [('kredit investasi',)], 'L1.12.ANGSURAN': [('kredit investasi',)]}
BULANAN = {K+'VOL_JUAL_PC', K+'HARGA_DAFTAR', K+'INSENTIF_DEALER', K+'HARGA_KOMPONEN', 'L1.1.KURS'}
_rumus = 'HARGA_NETO_MEMO BAHAN_UNIT BEA_UNIT BIAYA_UNIT_MEMO MARGIN_UNIT_MEMO JAM_ORANG_UNIT_MEMO PERKAKAS_PENY_UNIT MIX_UNIT UTIL_MEMO BIAYA_SUKU_CADANG ' \
         'MARGIN_SUKU_CADANG HARGA_KIT_DARAT GARANSI_RECALL_UNIT'.split()
TOTAL = {K + x: '' for x in _rumus}
TOTAL.update({K + 'FSLI_%d' % n: 'akhir' for n in (4, 5, 6, 7, 9, 10, 11, 12, 13, 20, 21)})
TOTAL.update({E+'KAP_BULAN': 'jumlah', E+'HC_STASIUN': '', 'L1.1.KURS': '', K+'KURS_CATAT': ''})
FORMAT = {K+'KAP_JAM_PUSAT': '0.000', K+'JAM_MESIN_UNIT_PS': '0.00', K+'JAM_ORANG_UNIT_PS': '0.0', K+'HARGA_KIT_DARAT': '#,##0.00', K+'HARGA_PABEAN_KIT': '#,##0',
          K+'JAM_ORANG_UNIT_MEMO': '0.00', E+'HC_STASIUN': '0', 'L1.1.KURS': '#,##0', K+'KURS_CATAT': '#,##0', K+'MIX_UNIT': '0.00%', K+'PELUANG_RECALL': '0.0%'}
LABEL = {K+'VOL_JUAL_PC': 'Unit diserahkan', K+'HARGA_DAFTAR': 'Harga daftar per unit', 'L1.1.KURS': 'Kurs Rp per USD', K+'HARGA_KIT_DARAT': 'Harga kit termasuk bea (USD)',
         K+'FSLI_8': 'PPN impor kit bulan ini (memo)', E+'KAP_BULAN': 'Kapasitas unit per bulan'}
CATATAN = [
 'Data rekaan. Paket ini TIDAK punya kunci hitung tangan. Buktinya: workbook sama dengan mesin hitung sel demi sel dan uji ubah asumsi.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Unit rakitan dirakit dari satu kit terurai impor, satu set komponen lokal, dan cat. Suku cadang purna jual dibeli jadi dan dijual kembali tanpa melewati pusat kerja.',
 'Harga kit = nilai pabean USD x (1 + tarif bea masuk), dikonversi dengan kurs bulan itu. Selisih terhadap kurs catat hanya memo.',
 'PPnBM unit rakitan dipungut dari pembeli dan disetor: piutang dan utang PPnBM, bukan pendapatan atau beban.',
 'Garansi dan recall satu provisi: garansi per unit + peluang recall x biaya recall per unit, dibebankan saat unit terjual.',
 'Insentif dealer dan retur terutang dicatat sebagai liabilitas; piutang bruto atas rabat dan retur ikut aset lancar menurut engine.',
 'Cadangan usang = porsi usang x saldo bahan dan barang jadi; perubahannya masuk beban pokok.',
 'Shift tambahan lini rakit terbuka bila jam mesin melebihi shift dasar. Overhead tetap dibebankan sampai utilisasi normal; sisanya beban kapasitas menganggur.',
 'Listrik, air, dan pemeliharaan mesin pabrik punya bagian yang mengikuti jam mesin.',
 'Porsi penjualan ke pihak berelasi dibiarkan kosong: engine membacanya sebagai penjualan antar-engine yang dieliminasi (lihat CATATAN-PAKET.md).',
 'Ongkos kirim hanya untuk kanal armada: tarif per unit lapis umum mencampur unit kendaraan dan suku cadang (lihat CATATAN-PAKET.md).',
 'Porsi biaya bersama pabrik tidak tampil: paket satu engine memakai seluruhnya.',
 'Cek pembanding aktual lapis khusus (unit kirim, pendapatan GL, stok fisik, klaim garansi, bea dokumen, nilai terpulihkan perkakas, kurs GL) tidak ditampilkan: bulan BP tanpa data aktual.',
 'Peta pos perkakas (aset dalam penyelesaian, nilai buku, amortisasi, penurunan nilai) memakai seluruh register aset, jadi batas atas.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_rangka = dict(zip(('BARIS', 'BLOK'), UT.lengkapi(*U.rangka(E2.PENDAPATAN, E2.BEBAN_POKOK + E2.BEBAN_POKOK_OPSI, E2.PERSEDIAAN + E2.PERSEDIAAN_OPSI), (),
                                                  E2.ASET_LANCAR_LAIN, E2.LIAB_LAIN)))
_khusus = dict(SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, URUT_BLOK=URUT_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, SARING=SARING, BULANAN=BULANAN, FORMAT=FORMAT,
               TOTAL=TOTAL, LABEL=LABEL)
globals().update(U.gabung(U, _rangka, UT, E2, E2.OPSI, _khusus))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    U.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket PRD-61 fase 6, mesin hitung berdimensi')
