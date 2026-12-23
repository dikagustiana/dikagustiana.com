"""Susunan workbook PRD-04 (pabrik minuman rekaan, DUA ENGINE): lini susu (engine E3, konversi rendemen) dan lini minuman nonsusu
(engine E2, produksi diskret) dalam satu workbook: sheet per engine, satu set tiga laporan.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py, engine di susunan_e2.py dan susunan_e3.py (dipakai apa adanya),
penggabung multi-engine di susunan_multi.py (lihat MULTI-ENGINE.md). Skenario: data REKAAN tiga bulan `backtest/PRD-04/masukan`
(skenario_prd04/tulis_masukan.py). Paket ini TIDAK punya kunci hitung tangan; buktinya Excel lawan mesin dan uji ubah asumsi
(uji_prd04.sh, uji_ubah_prd04.py). Baris CEK lapis khusus yang membandingkan dengan data AKTUAL tidak ditampilkan.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_e2 as E2M, susunan_e3 as E3M, susunan_multi as MM
from susunan_umum import B, C, R, T
from datetime import date

ENTITAS = 'PABRIK MINUMAN REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K, E2, E3 = 'L3.PRD04.', 'L2.E2.', 'L2.E3.'
S3, S2 = 'Susu', 'Minuman'                       # nama lini: sheet 'Asumsi Susu', 'Produksi Minuman', dan seterusnya
A3, A2 = 'Asumsi ' + S3, 'Asumsi ' + S2

CEK_L3 = ['CEK_PERS_JADI_E3', 'CEK_PINDAH_E3', 'CEK_ALOKASI_E3', 'CEK_PERS_JADI_E2', 'CEK_PINDAH_E2', 'CEK_ALOKASI_E2']
NAMA_CEK = {'CEK_PERS_JADI': 'Cek mutasi barang jadi', 'CEK_PINDAH': 'Cek komponen biaya = biaya selesai + perubahan BDP', 'CEK_ALOKASI': 'Cek overhead terbebankan + menganggur = pool'}
BARIS = {C + 'P04_' + x: R(f'BULAT(ABS({K}{x}))', f"{NAMA_CEK[x[:-3]]} ({'susu' if x.endswith('E3') else 'minuman'}, lapis khusus)", tipe='CEK') for x in CEK_L3}
SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 # lini susu (E3)
 (A3, 'PENJUALAN', None, [K+'TRADE_E3', K+'RETUR_E3', E3+'PORSI_INTERNAL']),
 (A3, 'KAPASITAS DAN JAM', E3+'HENTI_PCT', [K+'HENTI_ISI_E3', E3+'KAP_JAM', K+'KAP_ISI_E3', K+'KAP_NORMAL_E3']),
 (A3, 'KAPASITAS DAN JAM', E3+'JAM_MESIN_UNIT', [K+'JAM_PANAS', K+'JAM_ISI_E3', K+'JAM_ORANG_E3', E3+'ORANG_PER_LINI', E3+'HC_HARIAN']),
 (A3, 'RENDEMEN DAN PRODUK IKUTAN', '^', [K+'KRIM_PCT', K+'SUSUT_STD', K+'LOSS_PANAS', K+'LOSS_ISI_E3', K+'FLUSH_CIP_E3', K+'BATCH_GAGAL_E3', K+'HARGA_KRIM', K+'BIAYA_KRIM_PCT']),
 (A3, 'PEMAKAIAN BAHAN DAN ENERGI', '^', [K+'KULTUR_E3', K+'PERISA_E3', K+'KEMASAN_E3', K+'KARTON_E3', K+'SELISIH_PAKAI_E3']),
 (A3, 'PEMAKAIAN BAHAN DAN ENERGI', E3+'ENERGI_UNIT', [K+'UAP_E3', K+'LISTRIK_E3', K+'PENDINGIN_E3']),
 (A3, 'HARGA BAHAN DAN ENERGI', '^', [K+'LEMAK', K+'SNF', K+'BJ_SUSU', K+'HARGA_PADATAN', K+'POTONGAN_MUTU', K+'SUSUT_TERIMA_E3']),
 (A3, 'HARGA BAHAN DAN ENERGI', E3+'HARGA_ENERGI', [K+'HARGA_ENERGI_E3']),
 (A3, 'STOK', '^', [K+'HARI_STOK_E3', K+'HARI_INKUBASI_E3', K+'KEDALUWARSA_E3', K+'UMUR_SIMPAN_E3']),
 (A3, 'SDM', None, [K+'PORSI_BERSAMA_E3']),
 ('Produksi ' + S3, 'RENCANA PRODUKSI', E3+'STOK_JADI_UNIT', [K+'REND_STD', K+'REND_PANAS', K+'REND_ISI_E3', K+'REND_KEMAS_E3']),
 ('Produksi ' + S3, 'MUTASI BAHAN', '^', [K+'PADATAN_LITER', K+'HARGA_SUSU_LITER']),
 ('Produksi ' + S3, 'KAPASITAS', E3+'JAM_ORANG_P', [E3+'HC_STASIUN']),
 ('Produksi ' + S2, 'MUTASI BAHAN', '^', [K+'HARGA_LANDED_E2']),
 ('Produksi ' + S2, 'RENCANA PRODUKSI', E2+'STOK_JADI_UNIT', [K+'REJECT_ISI_E2']),
 ('Produksi ' + S2, 'KAPASITAS', E2+'JAM_ORANG_P', [E2+'HC_STASIUN']),
 # lini minuman nonsusu (E2)
 (A2, 'PENJUALAN', None, [K+'TRADE_E2', K+'RETUR_E2']),
 (A2, 'KAPASITAS DAN JAM', E2+'HENTI_PCT', [K+'HENTI_ISI_E2', E2+'KAP_JAM', K+'KAP_NORMAL_E2']),
 (A2, 'KAPASITAS DAN JAM', E2+'JAM_MESIN_UNIT', [K+'JAM_ISI_E2', K+'JAM_ORANG_E2', K+'REJECT_CAMPUR_E2', K+'LOSS_ISI_E2', K+'FLUSH_CIP_E2', K+'BATCH_GAGAL_E2', E2+'ORANG_PER_LINI', E2+'HC_HARIAN']),
 (A2, 'RESEP', '^', [K+'GULA_E2', K+'KONSENTRAT_E2', K+'AIR_E2', K+'KEMASAN_E2', K+'KARTON_E2', K+'BRIX_LEBIH_E2', K+'SETEL_ULANG_E2']),
 (A2, 'RESEP', None, [K+'LISTRIK_E2', K+'UAP_E2']),
 (A2, 'HARGA BAHAN DAN ENERGI', '^', [K+'HARGA_PO_E2', K+'ONGKOS_E2', K+'POTONGAN_E2', K+'PORSI_POTONG_E2', K+'SUSUT_TERIMA_E2']),
 (A2, 'HARGA BAHAN DAN ENERGI', E2+'HARGA_ENERGI', [K+'HARGA_ENERGI_E2']),
 (A2, 'STOK', '^', [K+'HARI_STOK_E2', K+'KEDALUWARSA_E2']),
 (A2, 'SDM', None, [K+'PORSI_BERSAMA_E2']),
 # cek
 ('Cek', 'BATAS OPERASI', None, [K+'CEK_UMUR_E3', 'L1.9.CEK_HC']),
 ('Cek', MM.BLOK_CEK, None, [K + x for x in CEK_L3]),
 ('Cek', 'HITUNGAN', None, [C + 'P04_' + x for x in CEK_L3]),
]
UE3 = [K+'HARGA_JUAL_E3', K+'BAHAN_UNIT_E3', K+'KEMAS_UNIT_E3', K+'ENERGI_RP_E3', K+'UPAH_UNIT_E3', K+'OVH_UNIT_E3', K+'KREDIT_UNIT_E3', B(K+'BIAYA_UNIT_E3', **T),
       B(K+'MARGIN_UNIT_E3', tebal=1), K+'REND_KUM_E3']
UE2 = [K+'HARGA_JUAL_E2', K+'BAHAN_UNIT_E2', K+'KEMAS_UNIT_E2', K+'ENERGI_RP_E2', K+'UPAH_UNIT_E2', K+'OVH_UNIT_E2', B(K+'BIAYA_UNIT_E2', **T), B(K+'MARGIN_UNIT_E2', tebal=1),
       K+'REND_KUM_E2']
SISIP_BLOK = [('Unit Economics', '^', ('PER LITER, LINI SUSU', UE3)), ('Unit Economics', 'PER LITER, LINI SUSU', ('PER LITER, LINI MINUMAN', UE2))]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
BULANAN = {K+'HARGA_PO_E2', E3+'HARGA_LOKAL', K+'HARGA_PADATAN', K+'HARGA_KRIM'}
_ue = [K + x + e for e in ('_E3', '_E2') for x in 'HARGA_JUAL BAHAN_UNIT KEMAS_UNIT ENERGI_RP UPAH_UNIT OVH_UNIT KREDIT_UNIT BIAYA_UNIT MARGIN_UNIT'.split()]
TOTAL = {i: 'rumus' for i in _ue if i != K+'KREDIT_UNIT_E2'}
TOTAL.update({K + x: '' for x in 'REND_KUM_E3 REND_KUM_E2 REND_STD REND_PANAS REND_ISI_E3 REND_KEMAS_E3 PADATAN_LITER HARGA_SUSU_LITER CEK_UMUR_E3'.split()})
TOTAL.update({K+'HARGA_LANDED_E2': '', K+'REJECT_ISI_E2': ''})
TOTAL.update({E3+'HC_HARIAN': '', E2+'HC_HARIAN': '', E3+'HC_STASIUN': '', E2+'HC_STASIUN': ''})
FORMAT = {K+'JAM_PANAS': '0.0000', K+'JAM_ISI_E3': '0.0000', K+'JAM_ISI_E2': '0.0000', K+'JAM_ORANG_E3': '0.0000', K+'JAM_ORANG_E2': '0.0000', K+'KARTON_E3': '0.0000',
          K+'KARTON_E2': '0.0000', K+'KULTUR_E3': '0.000', K+'KONSENTRAT_E2': '0.0000', K+'BJ_SUSU': '0.00', K+'PADATAN_LITER': '0.0000', K+'HARGA_SUSU_LITER': '#,##0.00',
 K+'HARGA_LANDED_E2': '#,##0.00', E3+'ORANG_PER_LINI': '0', E2+'ORANG_PER_LINI': '0', E3+'HC_HARIAN': '0', E2+'HC_HARIAN': '0', E3+'HC_STASIUN': '0', E2+'HC_STASIUN': '0', K+'UMUR_SIMPAN_E3': '#,##0'}
LABEL = {K+'HARGA_LANDED_E2': 'Harga landed per satuan diterima', K+'HARGA_SUSU_LITER': 'Harga susu segar per liter', E3+'PORSI_INTERNAL': 'Porsi penjualan ke lini minuman'}
CATATAN = [
 'Data REKAAN. Paket ini TIDAK punya kunci hitung tangan; angka dibuktikan sama dengan mesin hitung sel demi sel dan lolos uji ubah asumsi.',
 'Dua engine dalam satu entitas: lini susu (konversi rendemen) dan lini minuman nonsusu (produksi diskret). Satu set laba rugi, neraca, dan arus kas.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Satuan produk liter. Kemasan dan karton per liter menurut ukuran kemasan.',
 'Biaya SDM pabrik dan penyusutan pabrik lapis umum dibagi ke dua lini menurut porsi biaya bersama (jumlahnya 100%, cek di sheet Cek).',
 'Sebagian penjualan lini susu di kanal horeka dan institusi adalah susu UHT untuk lini minuman. Penjualan ini dieliminasi dari pendapatan, beban pokok, piutang, utang bahan, dan PPN.',
 'Harga susu segar = harga per kg padatan x kg padatan per liter (lemak + bahan kering tanpa lemak) x berat jenis, dikurangi potongan mutu.',
 'Harga bahan lini minuman = harga landed: (harga PO + ongkos angkut - potongan x porsi potongan) / (1 - susut terima).',
 'Krim terpisah saat standardisasi dinilai pada nilai realisasi neto dan mengurangi biaya produk susu.',
 'Shift tambahan terbuka bila jam mesin melebihi jam shift dasar, sampai sebanyak shift cadangan. Biayanya melompat per shift.',
 'Overhead tetap dibebankan ke produk sampai utilisasi normal; sisanya beban kapasitas menganggur.',
 'Target stok bulan terakhir memakai volume bulan itu sendiri.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_khusus = dict(BARIS=BARIS, SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(MM.gabung(U, [(E3M, S3), (E2M, S2)], _khusus))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    U.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket PRD-04 fase 6, mesin hitung berdimensi')
