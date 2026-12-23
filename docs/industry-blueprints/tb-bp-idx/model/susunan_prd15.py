"""Susunan workbook PRD-15 (pabrik keramik rekaan, DUA ENGINE): lini ubin (engine E3, konversi rendemen) dan lini sanitasi
(engine E2, produksi diskret) dalam satu workbook: sheet per engine, satu set tiga laporan.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py, engine di susunan_e2.py dan susunan_e3.py (dipakai apa adanya),
penggabung multi-engine di susunan_multi.py (lihat MULTI-ENGINE.md). Skenario: data REKAAN tiga bulan `backtest/PRD-15/masukan`
(skenario_prd15/tulis_masukan.py). Paket ini TIDAK punya kunci hitung tangan; buktinya Excel lawan mesin dan uji ubah asumsi
(uji_prd15.sh, uji_ubah_prd15.py). Baris CEK lapis khusus yang membandingkan dengan data AKTUAL (stok fisik, kuantitas, gas tagihan,
overhead buku besar, faktur) dan baris peta FSLI tidak ditampilkan.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_e2 as E2M, susunan_e3 as E3M, susunan_multi as MM
from susunan_umum import B, C, R, T
from datetime import date

ENTITAS = 'PABRIK KERAMIK REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K, E2, E3 = 'L3.PRD15.', 'L2.E2.', 'L2.E3.'
S3, S2 = 'Ubin', 'Sanitasi'                      # nama lini: sheet 'Asumsi Ubin', 'Produksi Sanitasi', dan seterusnya
A3, A2 = 'Asumsi ' + S3, 'Asumsi ' + S2

CEK_L3 = ['CEK_PERS_JADI_E3', 'CEK_PINDAH_E3', 'CEK_PERS_JADI_E2', 'CEK_PINDAH_E2']
NAMA_CEK = {'CEK_PERS_JADI': 'Cek mutasi barang jadi', 'CEK_PINDAH': 'Cek komponen biaya = biaya selesai + perubahan BDP'}
BARIS = {C + 'P15_' + x: R(f'BULAT(ABS({K}{x}))', f"{NAMA_CEK[x[:-3]]} ({'ubin' if x.endswith('E3') else 'sanitasi'}, lapis khusus)", tipe='CEK') for x in CEK_L3}
SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 # lini ubin (E3)
 (A3, 'PENJUALAN', None, [K+'HARGA_DASAR_SERI', K+'PREMIUM_SERI', K+'HARGA_SERI', K+'TRADE_E3', K+'RETUR_E3', E3+'PORSI_INTERNAL']),
 (A3, 'KAPASITAS DAN JAM', E3+'HENTI_PCT', [K+'HENTI_PRESS', K+'HENTI_KILN', E3+'KAP_JAM', K+'KETUKAN_JAM', K+'KEPING_KETUKAN', K+'M2_KEPING', K+'KAP_PRESS',
                                            K+'KAP_KILN', K+'KAP_NORMAL_E3']),
 (A3, 'KAPASITAS DAN JAM', E3+'JAM_MESIN_UNIT', [K+'JAM_GILING', K+'JAM_PRESS', K+'JAM_KILN', K+'JAM_ORANG_E3', E3+'ORANG_PER_LINI', E3+'HC_HARIAN']),
 (A3, 'RENDEMEN DAN PRODUK IKUTAN', '^', [K+'SUSUT_BODY', K+'REJECT_MENTAH', K+'PORSI_DAUR_MENTAH', K+'SUSUT_BAKAR', K+'PORSI_GRADE_B', K+'PORSI_AFAL',
                                         K+'REGRIND_RATE', K+'SAMPEL_UJI', K+'HARGA_GRADE_B', K+'HARGA_AFAL', K+'BIAYA_IKUT_E3']),
 (A3, 'PEMAKAIAN BAHAN DAN ENERGI', '^', [K+'KG_BODY_M2', K+'PORSI_BODY', K+'GLASIR_M2', K+'TINTA_M2', K+'KEMASAN_M2']),
 (A3, 'PEMAKAIAN BAHAN DAN ENERGI', E3+'ENERGI_UNIT', [K+'GAS_SPRAY', K+'LISTRIK_GILING', K+'GAS_KILN']),
 (A3, 'HARGA BAHAN DAN ENERGI', '^', [K+'HARGA_PO_E3', K+'ONGKOS_E3', K+'POTONGAN_E3', K+'PORSI_POTONG_E3', K+'SUSUT_TERIMA_E3']),
 (A3, 'HARGA BAHAN DAN ENERGI', E3+'HARGA_ENERGI', [K+'HARGA_ENERGI_E3']),
 (A3, 'STOK', '^', [K+'HARI_STOK_E3']),
 (A3, 'SDM', None, [K+'PORSI_BERSAMA_E3']),
 ('Produksi ' + S3, 'RENCANA PRODUKSI', E3+'STOK_JADI_UNIT', [K+'REND_BODY', K+'REND_PRESS', K+'REND_BAKAR', K+'REND_SORTIR', K+'REWORK_E3']),
 ('Produksi ' + S3, 'PEMAKAIAN BAHAN', '^', [K+'RESEP_BODY_E3']),
 ('Produksi ' + S3, 'MUTASI BAHAN', '^', [K+'HARGA_LANDED_E3']),
 ('Produksi ' + S3, 'KAPASITAS', E3+'UTIL_PENENTU', [K+'KILN_LOAD']),
 ('Produksi ' + S3, 'KAPASITAS', E3+'JAM_ORANG_P', [E3+'HC_STASIUN']),
 ('Produksi ' + S3, 'OVERHEAD PABRIK', None, [K+'OVH_TETAP_E3']),
 # lini sanitasi (E2)
 (A2, 'PENJUALAN', None, [K+'TRADE_E2', K+'RETUR_E2', K+'GRADE_B_E2', K+'NRV_B_E2']),
 (A2, 'KAPASITAS DAN JAM', E2+'HENTI_PCT', [K+'HENTI_KILN_E2', E2+'KAP_JAM', K+'TUANG_CETAKAN_HARI', K+'CETAKAN_AKTIF', K+'KAP_CAST', K+'KAP_KILN_E2', K+'KAP_NORMAL_E2']),
 (A2, 'KAPASITAS DAN JAM', E2+'JAM_MESIN_UNIT', [K+'JAM_KILN_E2', K+'JAM_ORANG_E2', K+'TUANG_REJECT', K+'RETAK_KERING', K+'REJECT_GLASIR_E2', K+'REJECT_BAKAR_E2',
                                                 K+'REJECT_SORTIR_E2', E2+'ORANG_PER_LINI', E2+'HC_HARIAN']),
 (A2, 'RESEP', '^', [K+'BERAT_SLIP', K+'PORSI_SLIP', K+'UMUR_TUANG', K+'GLASIR_UNIT', K+'KEMASAN_UNIT_E2', K+'DAUR_SLIP']),
 (A2, 'RESEP', None, [E2+'ENERGI_UNIT', K+'GAS_SAN', K+'LISTRIK_SLIP']),
 (A2, 'HARGA BAHAN DAN ENERGI', '^', [K+'HARGA_PO_E2', K+'ONGKOS_E2', K+'POTONGAN_E2', K+'PORSI_POTONG_E2', K+'SUSUT_TERIMA_E2']),
 (A2, 'HARGA BAHAN DAN ENERGI', E2+'HARGA_ENERGI', [K+'HARGA_ENERGI_E2']),
 (A2, 'STOK', '^', [K+'HARI_STOK_E2']),
 (A2, 'SDM', None, [K+'PORSI_BERSAMA_E2']),
 ('Produksi ' + S2, 'PEMAKAIAN BAHAN', '^', [K+'RESEP_SLIP', K+'RESEP_CETAKAN']),
 ('Produksi ' + S2, 'MUTASI BAHAN', '^', [K+'HARGA_LANDED_E2']),
 ('Produksi ' + S2, 'KAPASITAS', E2+'UTIL_PENENTU', [K+'KILN_LOAD_E2']),
 ('Produksi ' + S2, 'KAPASITAS', E2+'JAM_ORANG_P', [E2+'HC_STASIUN']),
 ('Produksi ' + S2, 'OVERHEAD PABRIK', None, [K+'OVH_TETAP_E2']),
 # cek
 ('Cek', 'BATAS OPERASI', None, ['L1.9.CEK_HC']),
 ('Cek', MM.BLOK_CEK, None, [K + x for x in CEK_L3]),
 ('Cek', 'HITUNGAN', None, [C + 'P15_' + x for x in CEK_L3]),
]
UE3 = [K+'VOL_E3', K+'HARGA_JUAL_E3', K+'BAHAN_UNIT_E3', K+'ENERGI_RP_E3', K+'UPAH_UNIT_E3', K+'OVH_UNIT_E3', B(K+'BIAYA_UNIT_E3', **T), B(K+'MARGIN_UNIT_E3', tebal=1),
       K+'UNIT_CASH_E3', K+'REND_KUM_E3', K+'UTIL_PENENTU_E3']
UE2 = [K+'VOL_E2', K+'HARGA_JUAL_E2', K+'BAHAN_UNIT_E2', K+'ENERGI_RP_E2', K+'UPAH_UNIT_E2', K+'OVH_UNIT_E2', B(K+'BIAYA_UNIT_E2', **T), B(K+'MARGIN_UNIT_E2', tebal=1),
       K+'UNIT_CASH_E2', K+'REND_KUM_E2', K+'UTIL_PENENTU_E2']
SISIP_BLOK = [('Unit Economics', '^', ('PER METER PERSEGI, LINI UBIN', UE3)), ('Unit Economics', 'PER METER PERSEGI, LINI UBIN', ('PER BUAH, LINI SANITASI', UE2))]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
BULANAN = {K+'HARGA_PO_E3', K+'HARGA_PO_E2'}
_ue = [K + x + e for e in ('_E3', '_E2') for x in 'HARGA_JUAL BAHAN_UNIT ENERGI_RP UPAH_UNIT OVH_UNIT BIAYA_UNIT MARGIN_UNIT UNIT_CASH'.split()]
TOTAL = {i: 'rumus' for i in _ue}
TOTAL.update({K + x: '' for x in 'REND_KUM_E3 REND_KUM_E2 UTIL_PENENTU_E3 UTIL_PENENTU_E2 REND_BODY REND_PRESS REND_BAKAR REND_SORTIR REWORK_E3 RESEP_BODY_E3 '
                                 'RESEP_SLIP RESEP_CETAKAN HARGA_LANDED_E3 HARGA_LANDED_E2 KILN_LOAD KILN_LOAD_E2 OVH_TETAP_E3 OVH_TETAP_E2 HARGA_SERI KAP_PRESS KAP_CAST'.split()})
TOTAL.update({K+'VOL_E3': 'jumlah', K+'VOL_E2': 'jumlah'})
TOTAL.update({E3+'HC_HARIAN': '', E2+'HC_HARIAN': '', E3+'HC_STASIUN': '', E2+'HC_STASIUN': ''})
FORMAT = {K+'JAM_GILING': '0.0000', K+'JAM_PRESS': '0.0000', K+'JAM_KILN': '0.0000', K+'JAM_KILN_E2': '0.0000', K+'JAM_ORANG_E3': '0.0000', K+'JAM_ORANG_E2': '0.0000',
          K+'TINTA_M2': '0.000', K+'KEMASAN_M2': '0.0000', K+'M2_KEPING': '0.00', K+'HARGA_LANDED_E3': '#,##0.00', K+'HARGA_LANDED_E2': '#,##0.00',
          K+'RESEP_BODY_E3': '0.000', K+'RESEP_SLIP': '0.000', K+'RESEP_CETAKAN': '0.00000', K+'KAP_PRESS': '#,##0.0', K+'KAP_CAST': '#,##0.0',
          E3+'ORANG_PER_LINI': '0', E2+'ORANG_PER_LINI': '0', E3+'HC_HARIAN': '0', E2+'HC_HARIAN': '0', E3+'HC_STASIUN': '0', E2+'HC_STASIUN': '0'}
LABEL = {K+'HARGA_LANDED_E3': 'Harga landed per satuan diterima', K+'HARGA_LANDED_E2': 'Harga landed per satuan diterima',
         E3+'PORSI_INTERNAL': 'Porsi penjualan ke lini sanitasi'}
CATATAN = [
 'Data REKAAN. Paket ini TIDAK punya kunci hitung tangan; angka dibuktikan sama dengan mesin hitung sel demi sel dan lolos uji ubah asumsi.',
 'Dua engine dalam satu entitas: lini ubin (konversi rendemen, satuan meter persegi setara) dan lini sanitasi (produksi diskret, satuan buah). '
 'Satu set laba rugi, neraca, dan arus kas.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Biaya SDM pabrik dan penyusutan pabrik lapis umum dibagi ke dua lini menurut porsi biaya bersama (jumlahnya 100%, cek di sheet Cek).',
 'Lini ubin menjual ubin keramik ke lini sanitasi lewat kanal transfer internal (porsi internal 100%); lini sanitasi memakainya sebagai bahan '
 'paket kloset dan ubin proyek. Penjualan ini dieliminasi dari pendapatan, beban pokok, piutang, utang bahan, dan PPN.',
 'Harga daftar ubin = harga dasar x (1 + premi seri), sama untuk semua kanal; program dagang per kanal mengurangi harga.',
 'Harga bahan landed: (harga PO + ongkos angkut - potongan x porsi potongan); lini sanitasi dibagi lagi dengan (1 - susut terima), '
 'lini ubin memakai susut terima sebagai refaksi di engine.',
 'Kapasitas press = ketukan per jam x keping per ketukan x m2 per keping; kapasitas tuang = tuang per cetakan per hari x cetakan aktif / jam lini.',
 'Grade kedua dan afal dari sortir ubin dinilai pada nilai realisasi neto dan mengurangi biaya produk ubin; reject sanitasi sebagian dijual sebagai produk KW.',
 'Shift tambahan terbuka bila jam mesin melebihi jam shift dasar, sampai sebanyak shift cadangan. Biayanya melompat per shift.',
 'Overhead tetap dibebankan ke produk sampai utilisasi normal; sisanya beban kapasitas menganggur.',
 'Target stok bulan terakhir memakai volume bulan itu sendiri.',
 'Isian teks (basis upah tahap, kelompok bahan, basis pakai ubin paket = per unit baik) dibaca saat workbook dibangun dan tidak tampil sebagai sel.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_khusus = dict(BARIS=BARIS, SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(MM.gabung(U, [(E3M, S3), (E2M, S2)], _khusus))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    U.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket PRD-15 fase 6, mesin hitung berdimensi')
