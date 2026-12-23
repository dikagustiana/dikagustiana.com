"""Susunan workbook PRD-11 (penggilingan padi dan gandum rekaan): lapis khusus dan skenario, di atas lapis umum dan engine E3.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py, engine di susunan_e3.py (dipakai apa adanya).
Skenario: data REKAAN tiga bulan `backtest/PRD-11/masukan` (skenario_prd11/tulis_masukan.py). Paket ini TIDAK punya kunci
hitung tangan; buktinya workbook lawan mesin dan uji ubah asumsi (uji_prd11.sh, uji_ubah_prd11.py).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_e3 as E3
from susunan_umum import A, B, R, T
from datetime import date

ENTITAS = 'PENGGILINGAN PADI DAN GANDUM REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.PRD11.'
E = 'L2.E3.'

SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'KAPASITAS DAN JAM', E+'HENTI_PCT', [K+'HENTI_TAHAP', K+'KAP_NORMAL_L3']),
 ('Asumsi', 'KAPASITAS DAN JAM', E+'JAM_MESIN_UNIT', [K+'JAM_KERING', K+'JAM_PECAH', K+'JAM_GILING', K+'JAM_SORTASI', K+'JAM_ORANG_TAHAP', E+'ORANG_PER_LINI', E+'HC_HARIAN']),
 ('Asumsi', 'RENDEMEN DAN PRODUK IKUTAN', '^', [K+'SUSUT_KERING', K+'REND_PECAH', K+'KOEF_SEKAM', K+'REND_GILING', K+'KOEF_MENIR', K+'KOEF_DEDAK', K+'KOEF_BRAN',
                                              K+'PORSI_KEPALA', K+'KOEF_PATAH', K+'REJECT_KEMAS', K+'SELISIH_ISI', K+'HARGA_IKUTAN_L3', K+'BIAYA_OLAH_IKUTAN']),
 ('Asumsi', 'PEMAKAIAN BAHAN DAN ENERGI', '^', [K+'RESEP_GABAH', K+'RESEP_GANDUM', K+'ISI_SAK', K+'SAK_RUSAK']),
 ('Asumsi', 'PEMAKAIAN BAHAN DAN ENERGI', E+'ENERGI_UNIT', [K+'BBM_KERING', K+'LISTRIK_GILING']),
 ('Asumsi', 'HARGA BAHAN DAN ENERGI', '^', [K+'HARGA_GABAH', K+'HARGA_GANDUM', K+'HARGA_KARUNG', K+'REFRAKSI_GABAH', K+'REFRAKSI_GANDUM']),
 ('Asumsi', 'HARGA BAHAN DAN ENERGI', E+'HARGA_ENERGI', [K+'HARGA_ENERGI_L3']),
 ('Asumsi', 'STOK', '^', [K+'HARI_STOK_JADI', K+'SUSUT_OPNAME']),
 ('Produksi', 'RENCANA PRODUKSI', E+'STOK_JADI_UNIT', [K+'REND_KERING', K+'REND_KEMAS']),
 ('Produksi', 'PEMAKAIAN BAHAN', '^', [K+'KEMASAN_KG']),
 ('Produksi', 'MUTASI BAHAN', E+'HARGA_BAHAN', [K+'HARGA_BERSIH_GABAH', K+'HARGA_BERSIH_GANDUM']),
]
SISIP_BLOK = [
 ('Unit Economics', '^', ('PER KG BARANG JADI', [K+'HARGA_JUAL', K+'BAHAN_UNIT', K+'UPAH_UNIT', K+'KREDIT_UNIT', B(K+'BIAYA_UNIT', **T), B(K+'MARGIN_UNIT', tebal=1),
                                                K+'BIAYA_GKG', K+'SPREAD_GILING', K+'BIAYA_BERAS', K+'MODAL_KERJA', K+'REND_KUM'])),
]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = {K+'UTIL_PENENTU'} | {K + 'FSLI_' + x for x in '1 2 3 4 5 6 7 8 PDPT OVH'.split()}
SARING = {}
BULANAN = {K+'HARGA_IKUTAN_L3', K+'HARGA_GABAH', K+'REFRAKSI_GABAH', K+'SUSUT_KERING', K+'JAM_KERING', E+'DIO_BAHAN'}
TOTAL = {i: 'rumus' for i in [K + x for x in 'HARGA_JUAL BAHAN_UNIT UPAH_UNIT KREDIT_UNIT BIAYA_UNIT MARGIN_UNIT BIAYA_GKG SPREAD_GILING BIAYA_BERAS'.split()]}
TOTAL.update({K+'REND_KUM': '', K+'REND_KERING': '', K+'REND_KEMAS': '', K+'KEMASAN_KG': '', K+'HARGA_BERSIH_GABAH': '', K+'HARGA_BERSIH_GANDUM': '', K+'MODAL_KERJA': ''})
FORMAT = {K+'JAM_KERING': '0.00000', K+'JAM_PECAH': '0.00000', K+'JAM_GILING': '0.00000', K+'JAM_SORTASI': '0.00000', K+'JAM_ORANG_TAHAP': '0.0000',
          K+'KEMASAN_KG': '0.0000', K+'BBM_KERING': '0.000', K+'LISTRIK_GILING': '0.000', E+'ORANG_PER_LINI': '0', E+'HC_HARIAN': '0', K+'ISI_SAK': '#,##0',
          K+'RESEP_GABAH': '0.00', K+'RESEP_GANDUM': '0.00', E+'KAP_JAM': '#,##0'}
LABEL = {K+'HARGA_KARUNG': 'Harga kemasan per sak', K+'BIAYA_GKG': 'Biaya per kg keluar tahap pengeringan'}
CATATAN = [
 'Data REKAAN. Paket ini tidak punya kunci hitung tangan; angka dibuktikan sama dengan mesin hitung dan lolos uji ubah asumsi.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Satuan produk kg. Dua produk berbagi lini: beras sosoh dari gabah, tepung terigu dari gandum.',
 'Alir tahap: pembersihan dan pengeringan, pecah kulit atau tempering, penyosohan atau penggilingan roller, sortasi dan grading, pengemasan.',
 'Harga bahan bersih = harga per kg bayar dibagi (1 - refraksi mutu).',
 'Kemasan per kg dihitung dari isi bersih per sak dan sak rusak. Rendemen kemas memperhitungkan reject dan kelebihan isi.',
 'Produk ikutan (sekam, dedak, menir, beras patah, bran dan pollard) dinilai pada nilai realisasi neto saat terbentuk dan mengurangi biaya produk utama.',
 'Seluruh biaya SDM langsung dibagi ke produk menurut jam orang.',
 'Shift tambahan terbuka bila jam mesin melebihi jam shift dasar, sampai sebanyak shift cadangan. Biayanya melompat per shift.',
 'Listrik, air, dan pemeliharaan mesin pabrik punya bagian yang mengikuti jam mesin. Bagian dasar overhead tetap jumlah per bulan.',
 'PPN keluaran per kanal memakai porsi tepung dalam pendapatan kanal itu (beras dibebaskan PPN).',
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
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket PRD-11 fase 6, mesin hitung berdimensi')
