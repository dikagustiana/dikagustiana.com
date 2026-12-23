"""Susunan workbook PRD-12 (pabrik pengolahan hasil tani rekaan): lapis khusus dan skenario, di atas lapis umum dan engine E3.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py, engine di susunan_e3.py (dipakai apa adanya).
Skenario: data REKAAN tiga bulan `backtest/PRD-12/masukan` (skenario_prd12/tulis_masukan.py). Paket ini TIDAK punya kunci
hitung tangan; buktinya workbook lawan mesin dan uji ubah asumsi (uji_prd12.sh, uji_ubah_prd12.py).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_e3 as E3
from susunan_umum import A, B, R, T
from datetime import date

ENTITAS = 'PABRIK PENGOLAHAN HASIL TANI REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.PRD12.'
E = 'L2.E3.'

SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'KAPASITAS DAN JAM', E+'HENTI_PCT', [K+'HENTI_TAHAP', K+'KAP_NORMAL_L3']),
 ('Asumsi', 'KAPASITAS DAN JAM', E+'JAM_MESIN_UNIT', [K+'JAM_PERSIAPAN', K+'JAM_EKSTRAKSI', K+'JAM_KERING', K+'JAM_KEMAS', K+'JAM_ORANG_TAHAP',
                                                     E+'KAP_JAM', E+'ORANG_PER_LINI', E+'HC_HARIAN']),
 ('Asumsi', 'RENDEMEN DAN PRODUK IKUTAN', '^', [K+'REND_PERSIAPAN', K+'KOEF_KULIT', K+'KADAR_UTAMA', K+'SISA_AMPAS', K+'KOEF_AMPAS', K+'KOEF_BUNGKIL',
                                              K+'SUSUT_AIR', K+'PORSI_GRADE_UTAMA', K+'KOEF_GRADE_BAWAH', K+'HARGA_IKUTAN_L3', K+'BIAYA_OLAH_IKUTAN']),
 ('Asumsi', 'PEMAKAIAN BAHAN DAN ENERGI', '^', [K+'RESEP_BAHAN', K+'ISI_SAK', K+'SAK_RUSAK']),
 ('Asumsi', 'PEMAKAIAN BAHAN DAN ENERGI', E+'ENERGI_UNIT', [K+'AIR_PROSES_KG', K+'LISTRIK_PROSES', K+'BBM_KERING']),
 ('Asumsi', 'HARGA BAHAN DAN ENERGI', '^', [K+'HARGA_BAHAN_L3', K+'RAFAKSI', K+'HARGA_KEMASAN']),
 ('Asumsi', 'HARGA BAHAN DAN ENERGI', E+'HARGA_ENERGI', [K+'HARGA_ENERGI_L3']),
 ('Asumsi', 'STOK', '^', [K+'HARI_STOK_JADI', K+'SUSUT_OPNAME']),
 ('Produksi', 'RENCANA PRODUKSI', E+'STOK_JADI_UNIT', [K+'LOSS_EKSTRAKSI', K+'REND_EKSTRAKSI', K+'REND_KERING']),
 ('Produksi', 'PEMAKAIAN BAHAN', '^', [K+'KEMASAN_KG']),
 ('Produksi', 'BIAYA PRODUKSI DAN BARANG JADI', E+'SALDO_JADI', [K+'MODAL_KERJA']),
]
SISIP_BLOK = [
 ('Unit Economics', '^', ('PER KG BARANG JADI', [K+'HARGA_JUAL', K+'BAHAN_UNIT', K+'UPAH_KEMAS_KG', K+'ENERGI_KG', K+'KREDIT_SAMPING_KG', K+'BIAYA_KERING',
                                                 B(K+'BIAYA_UNIT', **T), B(K+'MARGIN_UNIT', tebal=1), K+'REND_KUM'])),
]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = {K+'HARGA_BERSIH', K+'BIAYA_GRADE'} | {K + 'FSLI_' + x for x in '1 2 3 4 5 6 7 PDPT OVH'.split()}
SARING = {}
BULANAN = {K+'HARGA_IKUTAN_L3', K+'HARGA_BAHAN_L3'}
TOTAL = {i: 'rumus' for i in [K + x for x in 'HARGA_JUAL BAHAN_UNIT UPAH_KEMAS_KG ENERGI_KG KREDIT_SAMPING_KG BIAYA_KERING BIAYA_UNIT MARGIN_UNIT'.split()]}
TOTAL.update({K+'REND_KUM': '', K+'LOSS_EKSTRAKSI': '', K+'REND_EKSTRAKSI': '', K+'REND_KERING': '', K+'KEMASAN_KG': '', K+'MODAL_KERJA': 'akhir'})
FORMAT = {K+'JAM_PERSIAPAN': '0.0000', K+'JAM_EKSTRAKSI': '0.0000', K+'JAM_KERING': '0.0000', K+'JAM_KEMAS': '0.0000', K+'JAM_ORANG_TAHAP': '0.0000',
          K+'KEMASAN_KG': '0.0000', K+'AIR_PROSES_KG': '0.0000', K+'LISTRIK_PROSES': '0.0000', K+'BBM_KERING': '0.0000', K+'RESEP_BAHAN': '0.0000',
          E+'ORANG_PER_LINI': '0', E+'HC_HARIAN': '0', E+'KAP_JAM': '#,##0', K+'ISI_SAK': '#,##0'}
LABEL = {E+'KAP_JAM': 'Kapasitas input per jam per lini (pembanding)'}
CATATAN = [
 'Data REKAAN. Paket ini tidak punya kunci hitung tangan; angka dibuktikan sama dengan mesin hitung dan lolos uji ubah asumsi.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Satuan produk kg. Kemasan dihitung per sak (minyak per jeriken) dari isi bersih per sak dan sak rusak.',
 'Alir tahap: persiapan bahan, ekstraksi atau pengepresan, pengeringan, sortasi dan kemas.',
 'Rendemen ekstraksi = kadar zat utama x (1 - loss ekstraksi); loss ekstraksi = zat utama tersisa di ampas x porsi ampas / kadar.',
 'Rendemen pengeringan = 1 - susut air. Rendemen sortasi = porsi grade utama.',
 'Satu harga bahan segar per kg bayar untuk semua produk; harga bersih naik sebesar pembagi sisa berat sesudah rafaksi.',
 'Produk ikutan (ampas dan onggok, bungkil, kulit dan kotoran, grade bawah) dinilai pada nilai realisasi neto saat terbentuk dan mengurangi biaya produk utama.',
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
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket PRD-12 fase 6, mesin hitung berdimensi')
