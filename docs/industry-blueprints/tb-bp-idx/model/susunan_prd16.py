"""Susunan workbook PRD-16 (pabrik baja batang, lembaran slitting, dan baja struktur fabrikasi rekaan): lapis khusus dan skenario,
di atas lapis umum dan engine E3.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py (aset dan liabilitas kontrak),
engine di susunan_e3.py, termasuk blok kontrak menurut progres (E3.KONTRAK).
Skenario: data REKAAN tiga bulan `backtest/PRD-16/masukan` (skenario_prd16/tulis_masukan.py). Paket ini TIDAK punya kunci
hitung tangan; buktinya workbook lawan mesin dan uji ubah asumsi (uji_prd16.sh, uji_ubah_prd16.py).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e3 as E3
from susunan_umum import A, B, R, T
from datetime import date

ENTITAS = 'PABRIK BAJA DAN FABRIKASI REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.PRD16.'
E = 'L2.E3.'

SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'PENJUALAN', E+'HARGA', [K+'HARGA_ACUAN', K+'PREMI_HARGA', K+'PORSI_PENDEK', K+'DISKON_PENDEK', K+'PORSI_GRADE_A', K+'DISKON_GRADE_B']),
 ('Asumsi', 'PENJUALAN', E+'PCT_SELESAI', [K+'NILAI_KONTRAK', K+'PCT_SELESAI']),
 ('Asumsi', 'KAPASITAS DAN JAM', E+'HENTI_PCT', [K+'HENTI_FURNACE', K+'HENTI_MILL', K+'HENTI_SLIT', K+'HENTI_FAB', K+'KAP_NORMAL_L3']),
 ('Asumsi', 'KAPASITAS DAN JAM', E+'JAM_MESIN_UNIT', [K+'JAM_FURNACE', K+'JAM_MILL', K+'JAM_SLIT', K+'JAM_LAS', K+'JAM_ORANG_TAHAP', E+'ORANG_PER_LINI', E+'HC_HARIAN']),
 ('Asumsi', 'RENDEMEN DAN PRODUK IKUTAN', '^', [K+'SCALE_LOSS', K+'REND_MILL', K+'KOEF_SCRAP_MILL', K+'REND_SLIT', K+'KOEF_SCRAP_SLIT', K+'REND_FAB', K+'KOEF_SCRAP_FAB',
                                              K+'HARGA_IKUTAN_L3', K+'BIAYA_OLAH_IKUTAN']),
 ('Asumsi', 'PEMAKAIAN BAHAN DAN ENERGI', '^', [K+'RESEP_BILLET', K+'RESEP_COIL', K+'RESEP_PLAT', K+'KAWAT_TON', K+'KEMASAN_TON', K+'ULANG_FAB']),
 ('Asumsi', 'PEMAKAIAN BAHAN DAN ENERGI', E+'ENERGI_UNIT', [K+'GAS_TON', K+'TUNDA_PCT', K+'LISTRIK_MILL', K+'LISTRIK_SLIT', K+'LISTRIK_FAB']),
 ('Asumsi', 'HARGA BAHAN DAN ENERGI', '^', [K+'HARGA_BILLET', K+'HARGA_COIL', K+'HARGA_PLAT', K+'HARGA_KAWAT', K+'HARGA_KEMASAN', K+'POTONGAN_LOT']),
 ('Asumsi', 'HARGA BAHAN DAN ENERGI', E+'HARGA_ENERGI', [K+'HARGA_GAS', K+'HARGA_LISTRIK']),
 ('Asumsi', 'STOK', '^', [K+'HARI_STOK_BAHAN', K+'HARI_STOK_JADI', K+'SUSUT_OPNAME']),
 ('Penjualan', 'VOLUME', '^', [K+'HARGA_DAFTAR']),
 ('Produksi', 'RENCANA PRODUKSI', E+'STOK_JADI_UNIT', [K+'REND_FURNACE']),
 ('Produksi', 'UPAH LANGSUNG DAN ENERGI', E+'UPAH_PRODUK', [K+'GAS_EFEKTIF']),
]
SISIP_BLOK = [
 ('Unit Economics', '^', ('PER TON BARANG JADI', [K+'HARGA_JUAL', K+'BAHAN_UNIT', K+'UPAH_UNIT', K+'ENERGI_UNIT_RP', K+'OVH_UNIT', K+'KREDIT_AFAL_TON', B(K+'BIAYA_UNIT', **T),
                                                 B(K+'MARGIN_UNIT', tebal=1), K+'SPREAD_COIL', K+'MARGIN_PESANAN', K+'REND_KUM'])),
]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = {K+'UTIL_PENENTU', K+'ASET_KONTRAK', K+'LIAB_KONTRAK', K+'VOL_JUAL_TOT', K+'KAP_TERPAKAI', K+'VARIANS_TOTAL'} | {K + 'FSLI_' + x for x in '1 2 3 4 5 6 7 8 IKT'.split()}
SARING = {}
BULANAN = {K+'HARGA_ACUAN', K+'HARGA_BILLET', K+'PCT_SELESAI', K+'HARGA_IKUTAN_L3', K+'TUNDA_PCT', K+'HARI_STOK_BAHAN'}
TOTAL = {i: 'rumus' for i in [K + x for x in 'HARGA_JUAL BAHAN_UNIT UPAH_UNIT ENERGI_UNIT_RP OVH_UNIT KREDIT_AFAL_TON BIAYA_UNIT MARGIN_UNIT SPREAD_COIL MARGIN_PESANAN'.split()]}
TOTAL.update({K+'REND_KUM': '', K+'REND_FURNACE': '', K+'HARGA_DAFTAR': '', K+'GAS_EFEKTIF': ''})
FORMAT = {K+'JAM_FURNACE': '0.00', K+'JAM_MILL': '0.00', K+'JAM_SLIT': '0.00', K+'JAM_LAS': '0.00', K+'JAM_ORANG_TAHAP': '0.00', E+'ORANG_PER_LINI': '0', E+'HC_HARIAN': '0',
          K+'RESEP_BILLET': '0.00', K+'RESEP_COIL': '0.00', K+'RESEP_PLAT': '0.00', K+'KAWAT_TON': '0.0000', K+'KEMASAN_TON': '0.0000', K+'GAS_TON': '0.00', K+'GAS_EFEKTIF': '0.0000',
          K+'LISTRIK_MILL': '#,##0', K+'LISTRIK_SLIT': '#,##0', K+'LISTRIK_FAB': '#,##0', E+'KAP_JAM': '0.00'}
LABEL = {K+'HARGA_KEMASAN': 'Harga kemasan dan pengikat per ton'}
CATATAN = [
 'Data REKAAN. Paket ini tidak punya kunci hitung tangan; angka dibuktikan sama dengan mesin hitung dan lolos uji ubah asumsi.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Satuan produk ton. Tiga produk dengan jalur berbeda: baja batang dari billet (furnace lalu rolling mill), lembaran dari coil (slitting),'
 ' baja struktur dari plat dan profil (fabrikasi).',
 'Tahap yang tidak dilalui suatu produk diisi rendemen 1, jam mesin dan energinya kosong.',
 'Harga jual daftar = (harga acuan + premi kanal) dikurangi potongan potongan-pendek dan potongan grade kedua.',
 'Scrap mill, sisa slitting, dan sisa potong fabrikasi dinilai pada nilai realisasi neto saat terbentuk dan mengurangi biaya produk utama.',
 'Kanal proyek: pendapatan diakui menurut progres kontrak (persen selesai bulan itu x nilai kontrak). Selisihnya terhadap tagihan bulan itu'
 ' menggeser aset atau liabilitas kontrak. Biaya pesanan tetap mengikuti pengiriman.',
 'Seluruh biaya SDM langsung dibagi ke produk menurut jam orang.',
 'Shift tambahan rolling mill terbuka bila jam mesin melebihi jam shift dasar, sampai sebanyak shift cadangan. Biayanya melompat per shift.',
 'Listrik, air, dan pemeliharaan mesin pabrik punya bagian yang mengikuti jam mesin. Bagian dasar overhead tetap jumlah per bulan.',
 'Target stok bulan terakhir memakai volume bulan itu sendiri.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_beban_jual = E3.BEBAN_JUAL_LAIN
_rangka = dict(zip(('BARIS', 'BLOK'), UT.lengkapi(*U.rangka(E3.PENDAPATAN_KONTRAK, E3.BEBAN_POKOK, E3.PERSEDIAAN, _beban_jual), (),
                                                 E3.ASET_LANCAR_LAIN, E3.LIAB_LAIN)))
_khusus = dict(SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, LEBUR=LEBUR, SARING=SARING, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(U.gabung(U, _rangka, UT, E3, E3.KONTRAK, _khusus))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    U.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket PRD-16 fase 6, mesin hitung berdimensi')
