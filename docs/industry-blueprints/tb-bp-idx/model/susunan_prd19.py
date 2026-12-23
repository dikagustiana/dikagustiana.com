"""Susunan workbook PRD-19 (pabrik kertas kemasan dari kertas bekas dengan unit converting karton gelombang rekaan): lapis khusus dan
skenario, di atas lapis umum dan engine E3.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py, engine di susunan_e3.py (dipakai apa adanya).
Skenario: data REKAAN tiga bulan `backtest/PRD-19/masukan` (skenario_prd19/tulis_masukan.py). Paket ini TIDAK punya kunci
hitung tangan; buktinya workbook lawan mesin dan uji ubah asumsi (uji_prd19.sh, uji_ubah_prd19.py).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_e3 as E3
from susunan_umum import A, B, R, T
from datetime import date

ENTITAS = 'PABRIK KERTAS KEMASAN DAN KARTON REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.PRD19.'
E = 'L2.E3.'

SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'PENJUALAN', E+'HARGA', [K+'HARGA_DASAR', K+'PORSI_GRADE_A', K+'DISKON_GRADE_B']),
 ('Asumsi', 'KAPASITAS DAN JAM', E+'HENTI_PCT', [K+'HENTI_PULP', K+'HENTI_MESIN', K+'HENTI_REWIND', K+'HENTI_CONV', K+'KAP_NORMAL_L3']),
 ('Asumsi', 'KAPASITAS DAN JAM', E+'JAM_MESIN_UNIT', [K+'JAM_PULP', K+'KECEPATAN', K+'LEBAR', K+'GSM', K+'FAKTOR_KAP', K+'JAM_REWIND', K+'JAM_CONV',
                                                     K+'JAM_ORANG_TAHAP', E+'ORANG_PER_LINI', E+'HC_HARIAN']),
 ('Asumsi', 'RENDEMEN DAN PRODUK IKUTAN', '^', [K+'KADAR_AIR', K+'SAMPAH_PCT', K+'REND_MESIN', K+'REND_REWIND', K+'TRIM_REWIND', K+'REND_CONV', K+'TRIM_CONV',
                                              K+'HARGA_IKUTAN_L3', K+'BIAYA_OLAH_IKUTAN']),
 ('Asumsi', 'PEMAKAIAN BAHAN DAN ENERGI', '^', [K+'RESEP_OCC', K+'BROKE_PCT', K+'PULP_TON', K+'KIMIA_TON', K+'UAP_TON', K+'RASIO_UAP', K+'SUSUT_UAP',
                                              K+'M2_PCS', K+'GSM_LAPIS', K+'TAKE_UP', K+'PCS_PER_UNIT', K+'KG_PER_UNIT', K+'LEM_TON']),
 ('Asumsi', 'PEMAKAIAN BAHAN DAN ENERGI', E+'ENERGI_UNIT', [K+'LISTRIK_PULP', K+'LISTRIK_MESIN', K+'LISTRIK_REWIND', K+'LISTRIK_CONV']),
 ('Asumsi', 'HARGA BAHAN DAN ENERGI', '^', [K+'HARGA_OCC', K+'HARGA_PULP', K+'HARGA_KIMIA', K+'HARGA_BBM', K+'HARGA_ROLL', K+'HARGA_LEM', K+'POTONGAN_LOT']),
 ('Asumsi', 'HARGA BAHAN DAN ENERGI', E+'HARGA_ENERGI', [K+'HARGA_LISTRIK']),
 ('Asumsi', 'STOK', '^', [K+'HARI_STOK_BAHAN', K+'HARI_STOK_JADI', K+'SUSUT_OPNAME']),
 ('Penjualan', 'VOLUME', '^', [K+'HARGA_DAFTAR']),
 ('Produksi', 'RENCANA PRODUKSI', E+'STOK_JADI_UNIT', [K+'REND_STOCK']),
 ('Produksi', 'KAPASITAS', '^', [K+'TON_JAM', K+'JAM_MESIN_KERTAS']),
 ('Produksi', 'PEMAKAIAN BAHAN', '^', [K+'KG_KERTAS_PCS', K+'RESEP_KERTAS', K+'BBM_TON']),
 ('Produksi', 'UPAH LANGSUNG DAN ENERGI', E+'ENERGI', [K+'HARGA_UAP']),
]
SISIP_BLOK = [
 ('Unit Economics', '^', ('PER TON BARANG JADI', [K+'HARGA_JUAL', K+'BAHAN_UNIT', K+'UPAH_UNIT', K+'ENERGI_UNIT_RP', K+'OVH_UNIT', K+'KREDIT_AFAL_TON', B(K+'BIAYA_UNIT', **T),
                                                 B(K+'MARGIN_UNIT', tebal=1), K+'ENERGI_TON', K+'REND_KUM'])),
]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = {K+'UTIL_PENENTU', K+'VOL_JUAL_TOT', K+'KAP_TERPAKAI', K+'VARIANS_TOTAL'} | {K + 'FSLI_' + x for x in '1 2 3 4 5 6 7 8 IKT'.split()}
SARING = {}
BULANAN = {K+'HARGA_OCC', K+'HARI_STOK_BAHAN', K+'HARGA_IKUTAN_L3'}
TOTAL = {i: 'rumus' for i in [K + x for x in 'HARGA_JUAL BAHAN_UNIT UPAH_UNIT ENERGI_UNIT_RP OVH_UNIT KREDIT_AFAL_TON BIAYA_UNIT MARGIN_UNIT ENERGI_TON'.split()]}
TOTAL.update({K+'REND_KUM': '', K+'REND_STOCK': '', K+'HARGA_DAFTAR': '', K+'TON_JAM': '', K+'JAM_MESIN_KERTAS': '', K+'KG_KERTAS_PCS': '', K+'RESEP_KERTAS': '',
              K+'BBM_TON': '', K+'HARGA_UAP': ''})
FORMAT = {K+'JAM_PULP': '0.000', K+'JAM_REWIND': '0.000', K+'JAM_CONV': '0.000', K+'JAM_ORANG_TAHAP': '0.00', E+'ORANG_PER_LINI': '0', E+'HC_HARIAN': '0',
          K+'FAKTOR_KAP': '0.00000', K+'TON_JAM': '#,##0.00', K+'JAM_MESIN_KERTAS': '0.00000', K+'RESEP_OCC': '0.00', K+'PULP_TON': '0.000', K+'KIMIA_TON': '0.000',
          K+'UAP_TON': '0.00', K+'RASIO_UAP': '0.00', K+'TAKE_UP': '0.00', K+'M2_PCS': '0.00', K+'LEM_TON': '0.000', K+'KG_KERTAS_PCS': '0.000',
          K+'RESEP_KERTAS': '0.0000', K+'BBM_TON': '0.0000', K+'LISTRIK_PULP': '#,##0', K+'LISTRIK_MESIN': '#,##0', K+'LISTRIK_REWIND': '#,##0',
          K+'LISTRIK_CONV': '#,##0', E+'KAP_JAM': '#,##0.00'}
LABEL = {K+'HARGA_LEM': 'Harga lem, tinta, dan kemasan per ton'}
CATATAN = [
 'Data REKAAN. Paket ini tidak punya kunci hitung tangan; angka dibuktikan sama dengan mesin hitung dan lolos uji ubah asumsi.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Satuan produk ton. Dua jalur: kertas kemasan dari kertas bekas (pulping, mesin kertas, rewinding),'
 ' karton gelombang dari kertas roll (converting).',
 'Tahap yang tidak dilalui suatu produk ditandai YA di "Tidak melalui tahap"; rendemen, jam mesin, dan energinya dibiarkan kosong.',
 'Karton gelombang tidak melalui pulping, mesin kertas, dan rewinding; kertas kemasan tidak melalui converting.',
 'Rendemen stock = (1 - kadar air) x (1 - kadar sampah). Kapasitas mesin kertas = kecepatan x lebar x gramatur x faktor konversi.',
 'Bahan bakar boiler per ton kertas = uap per ton dibagi (rasio uap per ton bahan bakar x (1 - susut distribusi uap)).',
 'Kertas roll per ton masuk converting = luas per pcs x gramatur lapis x take-up / 1.000 x pcs per ton / kg per ton.',
 'Harga jual daftar = harga dasar kanal x (1 - porsi grade kedua x potongan grade kedua).',
 'Afal kertas dan trim dinilai pada nilai realisasi neto saat terbentuk dan mengurangi biaya produk utama.',
 'Seluruh biaya SDM langsung dibagi ke produk menurut jam orang.',
 'Shift tambahan converting terbuka bila jam mesin melebihi jam shift dasar, sampai sebanyak shift cadangan. Biayanya melompat per shift.',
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
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket PRD-19 fase 6, mesin hitung berdimensi')
