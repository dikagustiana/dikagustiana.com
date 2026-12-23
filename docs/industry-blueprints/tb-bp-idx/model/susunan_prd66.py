"""Susunan workbook PRD-66 (pabrik rokok rekaan: kretek mesin, kretek lintingan tangan, rokok putih mesin; satuan pak):
lapis khusus dan skenario, di atas lapis umum dan engine E2.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e2.py
(termasuk blok opsional cukai, pita, jaminan, PPN hasil tembakau, dan NRV yang disusun untuk paket ini).
Skenario: data rekaan tiga bulan `backtest/PRD-66/masukan` (skenario_prd66/tulis_masukan.py). Paket ini TIDAK punya kunci
hitung tangan; buktinya Excel lawan mesin dan uji ubah asumsi (uji_prd66.sh, uji_ubah_prd66.py).
Baris CEK lapis khusus yang membandingkan dengan data AKTUAL tidak ditampilkan: di bulan BP isian aktualnya kosong.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e2 as E2
from susunan_umum import A, B, R, T
from datetime import date

ENTITAS = 'PABRIK ROKOK REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.PRD66.'
E = 'L2.E2.'
k = lambda s: [K + x for x in s.split()]

SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'PENJUALAN', '^', k('VOL_PAK HARGA_PAK DISKON_KANAL RETUR_PAK')),
 ('Asumsi', 'KAPASITAS DAN JAM', '^', k('LINI_ST SHIFT_ST JAM_SHIFT_ST HENTI_ST KAP_JAM_RACIK KAP_JAM_KEMAS BATANG_PER_JAM ISI_PAK_STD ORANG_STASIUN KAP_NORMAL_PABRIK')),
 ('Asumsi', 'KAPASITAS DAN JAM', None, k('JAM_MESIN_PAK JAM_ORANG_PAK')),
 ('Asumsi', 'RESEP', '^', k('ISI_PAK GRAM_BATANG PORSI_CENGKEH SAUS_PAK KERTAS_PAK KEMASAN_PAK SUSUT_RACIK REJECT_LINTING REJECT_KEMAS SELISIH_GRAM SUSUT_SIMPAN_DAUN SUSUT_SIMPAN_CENGKEH')),
 ('Asumsi', 'RESEP', None, k('ENERGI_PAK')),
 ('Asumsi', 'HARGA BAHAN DAN ENERGI', '^', k('HARGA_DAUN HARGA_CENGKEH HARGA_SAUS HARGA_KERTAS HARGA_KEMASAN HARGA_LISTRIK')),
 ('Asumsi', 'STOK', '^', k('HARI_SIMPAN_DAUN HARI_MATANG HARI_CENGKEH HARI_SAUS HARI_KERTAS HARI_KEMASAN HARI_BDP HARI_JADI AFKIR_PCT')),
 ('Asumsi', 'OVERHEAD PABRIK, BAGIAN DASAR PER BULAN', '^', k('LISTRIK_PABRIK PEML_MESIN MUTU_PABRIK')),
 ('Asumsi', 'SDM', 'L1.9.TARIF_JAM_HARIAN', k('TARIF_SATUAN_BORONG BATANG_PER_SATUAN')),
 ('Asumsi', 'CUKAI, PAJAK ROKOK, DAN PPN HASIL TEMBAKAU', '^', k('TARIF_BATANG PAJAK_ROKOK_PCT PORSI_LUNAS_KELUAR PITA_RUSAK HARI_PITA TUNDA_PCT HARI_TUNDA JAMINAN_PCT REFUND_PCT HJE_BATANG TARIF_PPN_HT NRV_PAK')),
 ('Produksi', 'KAPASITAS', '^', k('KAP_JAM_LINTING')),
 ('Produksi', 'KAPASITAS', E+'JAM_ORANG_P', [E+'KAP_BULAN', E+'HC_STASIUN']),
 ('Produksi', 'UPAH LANGSUNG DAN ENERGI', '^', k('TARIF_PAK_BORONG TARIF_BORONG_LINTING UPAH_SATUAN_MODEL')),
 ('Produksi', 'PITA CUKAI', '^', k('CUKAI_PAK')),
 ('Penjualan', 'DASAR PPN HASIL TEMBAKAU', '^', k('HJE_PAK')),
 ('Cek', 'BATAS OPERASI', None, ['L1.9.CEK_HC']),
]
SISIP_BLOK = [  # (sheet, sesudah blok, blok baru)
 ('Produksi', 'PEMAKAIAN BAHAN', ('RESEP RACIKAN DAN SELISIH BAHAN', k('RESEP_DAUN RESEP_CENGKEH YIELD_RACIK SELISIH_DAUN SELISIH_CENGKEH DIO_DAUN PORSI_MATANG_DAUN'))),
 ('Unit Economics', '^', ('PER PAK', [K+'HARGA_NETO_PAK', K+'RACIKAN_PAK', K+'KEMAS_PAK_BIAYA', K+'KONVERSI_PAK', B(K+'BIAYA_PAK', **T), B(K+'MARGIN_PAK', tebal=1), K+'PPN_HT_PAK'])),
 ('Unit Economics', 'PER PAK', ('PETA POS LAPORAN', k('FSLI_1 FSLI_2 FSLI_3 FSLI_16 FSLI_4 JAMINAN_MEMO FSLI_14 FSLI_6 FSLI_5 FSLI_7 FSLI_8 FSLI_9 FSLI_10 FSLI_15 FSLI_18 FSLI_11 FSLI_12 FSLI_13 FSLI_17'))),
]
URUT_BLOK = {'Asumsi': ['SKENARIO', 'PENJUALAN', 'KALENDER DAN INDEKS', 'KAPASITAS DAN JAM', 'RESEP', 'HARGA BAHAN DAN ENERGI', 'STOK', 'CUKAI, PAJAK ROKOK, DAN PPN HASIL TEMBAKAU',
                        'OVERHEAD PABRIK, BAGIAN DASAR PER BULAN', 'OVERHEAD PABRIK MENGIKUTI JAM MESIN', 'SDM', 'BEBAN JUAL DAN UMUM', 'ASET TETAP DAN SEWA',
                        'PENDANAAN', 'MODAL KERJA', 'PAJAK', 'SALDO AWAL']}
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = set()
SARING = {E+'SHIFT_CADANGAN': [('kemas dan pita',)], E+'BIAYA_SHIFT_DASAR': [('kemas dan pita',)], 'L1.11.CAPEX': [('mesin kemas tambahan',)],
          'L1.12.CAIR': [('kredit investasi',)], 'L1.12.ANGSURAN': [('kredit investasi',)]}
BULANAN = {K+'VOL_PAK', K+'HARGA_PAK', K+'HARGA_DAUN'}
_rumus = ('HARGA_NETO_PAK RACIKAN_PAK KEMAS_PAK_BIAYA KONVERSI_PAK BIAYA_PAK MARGIN_PAK PPN_HT_PAK KAP_JAM_LINTING TARIF_PAK_BORONG TARIF_BORONG_LINTING UPAH_SATUAN_MODEL '
          'CUKAI_PAK HJE_PAK RESEP_DAUN RESEP_CENGKEH YIELD_RACIK SELISIH_DAUN SELISIH_CENGKEH DIO_DAUN PORSI_MATANG_DAUN').split()
TOTAL = {K + x: '' for x in _rumus}
TOTAL.update({K + 'FSLI_' + str(n): 'akhir' for n in (5, 6, 7, 8, 9, 10, 11, 12, 14, 15, 18)})
TOTAL.update({E+'KAP_BULAN': 'jumlah', E+'HC_STASIUN': '', E+'HC_HARIAN': ''})
FORMAT = {K+'JAM_MESIN_PAK': '0.000000', K+'JAM_ORANG_PAK': '0.0000', K+'GRAM_BATANG': '0.00', K+'SAUS_PAK': '0.0000', K+'KERTAS_PAK': '0', K+'KEMASAN_PAK': '0.00',
          K+'RESEP_DAUN': '0.00000', K+'RESEP_CENGKEH': '0.00000', K+'ENERGI_PAK': '0.000', K+'ISI_PAK': '0', K+'ISI_PAK_STD': '0',
          K+'HARGA_NETO_PAK': '#,##0.00', K+'RACIKAN_PAK': '#,##0.00', K+'KEMAS_PAK_BIAYA': '#,##0.00', K+'KONVERSI_PAK': '#,##0.00', K+'BIAYA_PAK': '#,##0.00',
          K+'MARGIN_PAK': '#,##0.00', K+'PPN_HT_PAK': '#,##0.00', K+'TARIF_PAK_BORONG': '#,##0.00', K+'TARIF_BORONG_LINTING': '#,##0.00', K+'KAP_JAM_LINTING': '#,##0',
          K+'DIO_DAUN': '0', E+'HC_STASIUN': '0'}
LABEL = {K+'HARGA_PAK': 'Harga transaksi per pak', K+'VOL_PAK': 'Penjualan pak per saluran', E+'HC_HARIAN': 'Pelinting borongan'}
CATATAN = [
 'Data rekaan. Paket ini TIDAK punya kunci hitung tangan. Buktinya: workbook sama dengan mesin hitung sel demi sel dan uji ubah asumsi.',
 'Tarif cukai, pajak rokok, PPN hasil tembakau, dan harga jual eceran adalah angka rekaan, bukan aturan berlaku.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Satuan produk adalah pak. Resep daun dan cengkeh dari gram per batang, batang per pak, dan porsi cengkeh; dipakai per unit masuk stasiun racik.',
 'Kertas dan filter dipakai per pak keluar stasiun linting; kemasan per pak baik.',
 'Pita cukai ditebus ke persediaan pita, menempel ke barang jadi saat dipakai, dan menjadi beban pokok saat pak terjual. Sebagian rokok putih dilunasi saat keluar pabrik (tanpa pita).',
 'Utang cukai dan pajak rokok = pungutan bulan itu x porsi ditunda x hari tunda / hari kalender; biaya jaminan masuk beban keuangan.',
 'PPN hasil tembakau memakai dasar harga jual eceran x tarif efektif; penyesuaian dasar PPN ada di sheet Penjualan.',
 'Cadangan NRV = stok barang jadi x selisih (biaya per pak termasuk cukai melekat - NRV per pak), bila positif.',
 'Upah borongan linting memakai satu tarif per stasiun, dibobot output; jumlahnya sama dengan setoran x tarif produk, tetapi pembagian ke produk ikut output linting (lihat CATATAN-PAKET.md).',
 'Overhead tetap dibebankan ke produk sampai utilisasi normal; sisanya beban kapasitas menganggur. Shift kemas tambahan terbuka bila jam mesin melebihi shift dasar.',
 'Target stok bulan terakhir memakai volume bulan itu sendiri.',
 'Cek pembanding aktual lapis khusus (pita terpakai, cukai timbul dan dibayar, utang cukai, berat daun, upah borongan, pita ditebus, PPN hasil tembakau, cadangan) tidak ditampilkan: bulan BP tanpa data aktual.',
 'Basis upah, basis pakai, dan stasiun proses tidak bisa diubah dari Asumsi.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_rangka = dict(zip(('BARIS', 'BLOK'), UT.lengkapi(*U.rangka(E2.PENDAPATAN, E2.BEBAN_POKOK + E2.BEBAN_POKOK_OPSI + E2.BEBAN_POKOK_CUKAI,
                                                         E2.PERSEDIAAN + E2.PERSEDIAAN_OPSI + E2.PERSEDIAAN_CUKAI),
                                                 E2.KEUANGAN_CUKAI, E2.ASET_LANCAR_LAIN, E2.LIAB_LAIN + E2.LIAB_CUKAI)))
_khusus = dict(SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, URUT_BLOK=URUT_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, LEBUR=LEBUR, SARING=SARING, BULANAN=BULANAN, FORMAT=FORMAT,
               TOTAL=TOTAL, LABEL=LABEL)
globals().update(U.gabung(U, _rangka, UT, E2, E2.OPSI, E2.CUKAI, _khusus))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    U.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket PRD-66 fase 6, mesin hitung berdimensi')
