"""Susunan workbook PRD-02 (pabrik makanan beku olahan rekaan): lapis khusus dan skenario, di atas lapis umum dan engine E3.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py, engine di susunan_e3.py (dipakai apa adanya).
Skenario: data REKAAN tiga bulan `backtest/PRD-02/masukan` (skenario_prd02/tulis_masukan.py). Paket ini TIDAK punya kunci
hitung tangan; buktinya workbook lawan mesin dan uji ubah asumsi (uji_prd02.sh, uji_ubah_prd02.py).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_e3 as E3
from susunan_umum import A, B, R, T
from datetime import date

ENTITAS = 'PABRIK MAKANAN BEKU OLAHAN REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.PRD02.'
E = 'L2.E3.'

SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'KAPASITAS DAN JAM', E+'HENTI_PCT', [K+'HENTI_TAHAP', K+'KAP_NORMAL_L3']),
 ('Asumsi', 'KAPASITAS DAN JAM', E+'JAM_MESIN_UNIT', [K+'JAM_GILING', K+'JAM_BEKU', K+'JAM_ORANG_TAHAP', E+'ORANG_PER_LINI', E+'HC_HARIAN']),
 ('Asumsi', 'RENDEMEN DAN PRODUK IKUTAN', '^', [K+'DRIP', K+'REND_GILING', K+'KOEF_TRIMMING', K+'REND_BENTUK', K+'LOSS_MASAK', K+'REND_BEKU', K+'REJECT_KEMAS',
                                              K+'KOEF_TURUN_KELAS', K+'HARGA_IKUTAN_L3', K+'BIAYA_OLAH_IKUTAN']),
 ('Asumsi', 'PEMAKAIAN BAHAN DAN ENERGI', '^', [K+'RESEP_PROTEIN', K+'PORSI_PENGISI', K+'MINYAK_KG', K+'BERAT_PAK', K+'KEMASAN_PAK', K+'KARTON_PAK',
                                              K+'REWORK_BENTUK', K+'SELISIH_TAKARAN']),
 ('Asumsi', 'PEMAKAIAN BAHAN DAN ENERGI', E+'ENERGI_UNIT', [K+'GAS_KG', K+'LISTRIK_BEKU']),
 ('Asumsi', 'HARGA BAHAN DAN ENERGI', '^', [K+'HARGA_PROTEIN', K+'GLAZING']),
 ('Asumsi', 'HARGA BAHAN DAN ENERGI', E+'HARGA_ENERGI', [K+'HARGA_ENERGI_L3']),
 ('Asumsi', 'STOK', '^', [K+'HARI_STOK_JADI', K+'KEDALUWARSA', K+'UMUR_SIMPAN']),
 ('Produksi', 'RENCANA PRODUKSI', E+'STOK_JADI_UNIT', [K+'REND_THAWING', K+'REND_MASAK', K+'REND_KEMAS']),
 ('Produksi', 'PEMAKAIAN BAHAN', '^', [K+'KEMASAN_KG', K+'KARTON_KG']),
 ('Cek', 'BATAS OPERASI', None, [K+'CEK_UMUR']),
]
SISIP_BLOK = [
 ('Unit Economics', '^', ('PER PAK BARANG JADI', [K+'HARGA_JUAL', K+'BAHAN_UNIT', K+'KEMAS_UNIT', K+'DAYA_ENERGI', K+'ENERGI_UNIT_RP', K+'UPAH_UNIT', K+'OVH_UNIT',
                                                  B(K+'BIAYA_UNIT', **T), B(K+'MARGIN_UNIT', tebal=1), K+'AFKIR_UNIT', K+'REND_KUM'])),
]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = {K+'HARGA_PROTEIN_BERSIH', K+'UTIL_PENENTU', K+'REND_PROTEIN_KUM', K+'PORSI_PROTEIN_FORMULA'} | {K + 'FSLI_' + x for x in '1 2 3 4 5 6 7 8 HPP IKT IDLE'.split()}
SARING = {}
BULANAN = {K+'HARGA_IKUTAN_L3', K+'HARGA_PROTEIN'}
TOTAL = {i: 'rumus' for i in [K + x for x in 'HARGA_JUAL BAHAN_UNIT KEMAS_UNIT DAYA_ENERGI ENERGI_UNIT_RP UPAH_UNIT OVH_UNIT BIAYA_UNIT MARGIN_UNIT AFKIR_UNIT'.split()]}
TOTAL.update({K+'REND_KUM': '', K+'REND_THAWING': '', K+'REND_MASAK': '', K+'REND_KEMAS': '', K+'KEMASAN_KG': '', K+'KARTON_KG': '', K+'CEK_UMUR': ''})
FORMAT = {K+'JAM_GILING': '0.0000', K+'JAM_BEKU': '0.0000', K+'KARTON_PAK': '0.0000', K+'KEMASAN_KG': '0.0000', K+'KARTON_KG': '0.0000', E+'ORANG_PER_LINI': '0', E+'HC_HARIAN': '0',
          K+'BERAT_PAK': '#,##0', K+'UMUR_SIMPAN': '#,##0'}
LABEL = {K+'HARGA_PROTEIN': 'Harga protein per kg netto (dengan glazing)', K+'GLAZING': 'Glazing bahan protein beku'}
CATATAN = [
 'Data REKAAN. Paket ini tidak punya kunci hitung tangan; angka dibuktikan sama dengan mesin hitung dan lolos uji ubah asumsi.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Satuan produk kg; unit economics per pak memakai berat standar per pak.',
 'Alir tahap: thawing, penggilingan, pembentukan, pemasakan, pembekuan, pengemasan. Rendemen thawing dari drip loss, pemasakan dari susut masak, kemas dari reject kemas.',
 'Harga protein bersih = harga per kg netto dibagi (1 - glazing).',
 'Kemasan primer dan karton per kg dihitung dari kebutuhan per pak dan berat standar per pak.',
 'Produk ikutan (trimming, produk turun kelas) dinilai pada nilai realisasi neto saat terbentuk dan mengurangi biaya produk utama.',
 'Seluruh biaya SDM langsung dibagi ke produk menurut jam orang.',
 'Shift tambahan terbuka bila jam mesin melebihi jam shift dasar, sampai sebanyak shift cadangan. Biayanya melompat per shift.',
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
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket PRD-02 fase 6, mesin hitung berdimensi')
