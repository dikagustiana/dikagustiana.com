"""Susunan workbook PRD-65 (pabrik minuman beralkohol rekaan: bir, anggur, spirit; cukai berpita dan kemasan beredar): lapis khusus dan
skenario, di atas lapis umum dan engine E3.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e3.py, termasuk
blok cukai dan penurunan nilai persediaan (E3.PUNGUT) dan blok kemasan beredar (E3.KEMASAN).
Skenario: data REKAAN tiga bulan `backtest/PRD-65/masukan` (skenario_prd65/tulis_masukan.py). Paket ini TIDAK punya kunci hitung tangan;
buktinya workbook lawan mesin dan uji ubah asumsi (uji_prd65.sh, uji_ubah_prd65.py).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e3 as E3
from susunan_umum import A, B, C, R, T
from datetime import date

ENTITAS = 'PABRIK MINUMAN BERALKOHOL REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.PRD65.'
E = 'L2.E3.'

BARIS = {C+'REKON_LIAB_65': R('BULAT(ABS(L1.90.N_UTANG_CUKAI + L1.90.N_JAMINAN_KEMASAN - L2.E3.IF_LIAB_OPS_LAIN))', 'Cek liabilitas operasi lain = ekspor engine', tipe='CEK')}
SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'PENJUALAN', '^', [K+'VOL_BOTOL', K+'HARGA_BOTOL', K+'DISKON_KANAL', K+'RETUR_BOTOL']),
 ('Asumsi', 'PENJUALAN', None, [K+'HARGA_KEMASAN_BEREDAR', K+'BELI_KEMASAN', K+'KEMASAN_PER_BOTOL', K+'KEMBALI_PCT', K+'HILANG_PCT', K+'PUTARAN', K+'JAMINAN_UNIT']),
 ('Asumsi', 'KAPASITAS DAN JAM', '^', [K+'LINI_ST', K+'SHIFT_ST', K+'JAM_SHIFT_ST', K+'HENTI_ST', K+'KAP_JAM_ST', K+'KAP_NORMAL_PABRIK', K+'JAM_MESIN_BOTOL', K+'JAM_ORANG_BOTOL',
                                       K+'ORANG_STASIUN', E+'HC_HARIAN']),
 ('Asumsi', 'RENDEMEN DAN PRODUK IKUTAN', '^', [K+'REND_FERMENTASI', K+'SUSUT_PENGUAPAN', K+'REND_PEMATANGAN', K+'YIELD_BOTOL', K+'KOEF_AMPAS', K+'KOEF_CO2',
                                              K+'HARGA_AMPAS', K+'HARGA_CO2']),
 ('Asumsi', 'PEMAKAIAN BAHAN DAN ENERGI', '^', [K+'ISI_LITER', K+'YIELD_ALKOHOL', K+'KOMPOSISI_MOLASE', K+'KOMPOSISI_MALT', K+'KOMPOSISI_BUAH', K+'RESEP_MOLASE',
                                              K+'RESEP_MALT', K+'RESEP_BUAH', K+'RAGI_BOTOL', K+'TUTUP_LABEL', K+'SELISIH_BAHAN']),
 ('Asumsi', 'PEMAKAIAN BAHAN DAN ENERGI', None, [K+'ENERGI_BOTOL_UAP', K+'ENERGI_BOTOL_LISTRIK']),
 ('Asumsi', 'HARGA BAHAN DAN ENERGI', '^', [K+'HARGA_IMPOR', 'L1.1.KURS', K+'KURS_CATAT', K+'HARGA_BAHAN_LOKAL', K+'BEA_ANGKUT']),
 ('Asumsi', 'HARGA BAHAN DAN ENERGI', None, [K+'HARGA_UAP', K+'HARGA_LISTRIK']),
 ('Asumsi', 'STOK', '^', [K+'HARI_STOK_BAHAN', K+'HARI_PROSES', K+'HARI_MATANG', K+'HARI_SIAP_BOTOL', K+'HARI_BDP_TOTAL', K+'HARI_JADI', K+'AFKIR_PCT']),
 ('Asumsi', 'STOK', None, [K+'TARIF_LITER', K+'CUKAI_BOTOL', K+'PORSI_LUNAS_KELUAR', K+'PITA_RUSAK', K+'HARI_PITA', K+'TUNDA_PCT', K+'HARI_TUNDA', K+'JAMINAN_PCT',
                           K+'REFUND_PCT', K+'NRV_BOTOL']),
 ('Asumsi', 'OVERHEAD PABRIK, BAGIAN DASAR PER BULAN', '^', [K+'PEML_TANGKI', K+'MUTU_PABRIK', K+'PORSI_BERSAMA_PABRIK']),
 ('Penjualan', 'KEMASAN BEREDAR', '^', [K+'KEMASAN_KELUAR']),
 ('Cek', 'HITUNGAN', None, [C+'REKON_LIAB_65']),
]
SISIP_BLOK = [
 ('Unit Economics', '^', ('PER BOTOL', [K+'HARGA_NETO_BOTOL', K+'CAIRAN_BOTOL', K+'KEMASAN_BOTOL', K+'KONVERSI_BOTOL', B(K+'BIAYA_BOTOL', **T),
                                        B(K+'MARGIN_BOTOL', tebal=1), K+'PENY_KEMASAN_BOTOL', K+'PORSI_PROSES', K+'PORSI_MATANG'])),
]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = {K + 'FSLI_' + str(x) for x in range(1, 20)} | {K+'JAMINAN_MEMO'}
SARING = {}
BULANAN = {K+'HARGA_BOTOL', K+'HARGA_BAHAN_LOKAL', K+'HARGA_LISTRIK', K+'NRV_BOTOL', K+'BELI_KEMASAN', 'L1.1.KURS', K+'VOL_BOTOL'}
TOTAL = {i: 'rumus' for i in [K + x for x in 'HARGA_NETO_BOTOL CAIRAN_BOTOL KEMASAN_BOTOL KONVERSI_BOTOL BIAYA_BOTOL MARGIN_BOTOL PENY_KEMASAN_BOTOL'.split()]}
TOTAL.update({K+'PORSI_PROSES': '', K+'PORSI_MATANG': '', K+'KEMASAN_KELUAR': 'jumlah', 'L1.1.KURS': ''})
FORMAT = {K+'ISI_LITER': '0.00', K+'YIELD_ALKOHOL': '0.00', K+'RESEP_MOLASE': '0.0000', K+'RESEP_MALT': '0.0000', K+'RESEP_BUAH': '0.0000', K+'RAGI_BOTOL': '0.0000',
          K+'TUTUP_LABEL': '0.00', K+'JAM_MESIN_BOTOL': '0.000000', K+'JAM_ORANG_BOTOL': '0.0000', K+'ENERGI_BOTOL_UAP': '0.00', K+'ENERGI_BOTOL_LISTRIK': '0.00',
          K+'KEMASAN_PER_BOTOL': '0.0000', K+'HARGA_IMPOR': '0.00', K+'KAP_JAM_ST': '#,##0', 'L1.1.KURS': '#,##0', K+'KURS_CATAT': '#,##0', E+'HC_HARIAN': '0'}
LABEL = {'L1.1.KURS': 'Kurs Rp per USD'}
CATATAN = [
 'Data REKAAN. Paket ini tidak punya kunci hitung tangan; angka dibuktikan sama dengan mesin hitung dan lolos uji ubah asumsi.',
 'Tarif cukai per liter di sini angka ilustrasi rekaan, bukan tarif yang berlaku; nilainya perlu dikonfirmasi ke aturan berlaku.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Satuan produk botol. Tiga produk melalui tiga stasiun yang sama: fermentasi dan distilasi, pematangan, pembotolan dan pita.',
 'Kebutuhan bahan per botol = isi liter x porsi bahan / yield cairan per kg. Produk ikutan (ampas, karbon dioksida) dalam satuan setara botol.',
 'Cukai per botol = tarif per liter x isi liter. Bagian yang dilunasi saat keluar pabrik langsung menjadi beban pokok; sisanya lewat tebus pita,'
 ' melekat pada barang jadi, dan menjadi beban saat terjual. Sebagian cukai ditunda dengan jaminan bank.',
 'Botol, krat, dan keg beredar dicatat sebagai aset: disusutkan per putaran, yang hilang dihapus, dan jaminan distributor menjadi liabilitas.',
 'Cadangan penurunan nilai: stok barang jadi x selisih biaya (termasuk cukai melekat) di atas nilai bersih terealisasi.',
 'Seluruh biaya SDM langsung dibagi ke produk menurut jam orang.',
 'Listrik, air, dan pemeliharaan mesin pabrik punya bagian yang mengikuti jam mesin. Bagian dasar overhead tetap jumlah per bulan.',
 'Target stok bulan terakhir memakai volume bulan itu sendiri.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_tp, _tk = E3.TAMBAH_PUNGUT, E3.TAMBAH_KEMASAN
_rangka = dict(zip(('BARIS', 'BLOK'), UT.lengkapi(*U.rangka(E3.PENDAPATAN, E3.BEBAN_POKOK + E3.BEBAN_POKOK_PUNGUT + E3.BEBAN_POKOK_KEMASAN,
                                                            E3.PERSEDIAAN + E3.PERSEDIAAN_PUNGUT, E3.BEBAN_JUAL_LAIN),
                                                  _tp['keuangan_lain'], (), _tp['liab_lain'] + _tk['liab_lain'], pl_lain=_tk['pl_lain'],
                                                  aset_tetap_lain=_tk['aset_tetap_lain'], investasi_lain=_tk['investasi_lain'])))
_khusus = dict(BARIS=BARIS, SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, LEBUR=LEBUR, SARING=SARING, BULANAN=BULANAN, FORMAT=FORMAT,
               TOTAL=TOTAL, LABEL=LABEL)
globals().update(U.gabung(U, _rangka, UT, E3, E3.PUNGUT, E3.KEMASAN, _khusus))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    U.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket PRD-65 fase 6, mesin hitung berdimensi')
