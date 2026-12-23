"""Susunan workbook OPS-39 (freight forwarder rekaan dengan gudang konsolidasi, DUA ENGINE): operasi freight (engine E6, armada dan trip)
dan gudang konsolidasi serta jasa pendukung (engine E1, mode jasa tanpa kepemilikan barang) dalam satu workbook: sheet per engine,
satu set tiga laporan.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e6.py dan
susunan_e1.py (dipakai apa adanya), penggabung multi-engine di susunan_multi.py (lihat MULTI-ENGINE.md). Skenario: data REKAAN tiga bulan
`backtest/OPS-39/masukan` (skenario_ops39/tulis_masukan.py). Paket ini TIDAK punya kunci hitung tangan; buktinya Excel lawan mesin dan uji
ubah asumsi (uji_ops39.sh, uji_ubah_ops39.py). Baris AKTUAL lapis khusus dan CEK yang merujuknya tidak ditampilkan (semua bulan BP);
baris FSLI lapis khusus yang mencampur dua engine dalam satu baris tidak ditampilkan (CATATAN-PAKET, celah).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e1 as E1M, susunan_e6 as E6M, susunan_multi as MM
from susunan_umum import B, C, R, T
from datetime import date

ENTITAS = 'FREIGHT FORWARDER REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K, E6, E1 = 'L3.OPS39.', 'L2.E6.', 'L2.E1.'
S6, S1 = 'Freight', 'Gudang'                    # nama lini: sheet 'Asumsi Freight', 'Operasi Gudang', dan seterusnya
A6, A1 = 'Asumsi ' + S6, 'Asumsi ' + S1

BARIS = {C+'O39_KARGO': R(f'BULAT(ABS({K}CEK_KARGO_BUKAN_MILIK))', 'Cek kargo pelanggan tidak menjadi pendapatan atau persediaan (gudang, lapis khusus)', tipe='CEK')}
SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 # operasi freight (E6)
 (A6, 'ARMADA DAN HARI SIAP', E6+'KAP_MUATAN', [K+'KAP_RUANG']),
 (A6, 'LAYANAN DAN TARIF', '^', [K+'VOL_SHIPMENT', K+'BERAT_AKTUAL', K+'VOLUME_M3', K+'FAKTOR_VOLUMETRIK', K+'PORSI_CARRIER', K+'TARIF_JUAL_KG', K+'TARIF_BELI_KG',
                                 K+'BIAYA_TAMBAHAN']),
 (A6, 'LAYANAN DAN TARIF', None, [K+'PORSI_BELUM_TAGIH']),
 (A6, 'UPAH AWAK', None, [K+'PORSI_BERSAMA_FREIGHT']),
 ('Penjualan ' + S6, 'VOLUME LAYANAN', '^', [K+'CW_SHIPMENT']),
 ('Penjualan ' + S6, 'PENDAPATAN', '^', [K+'HARGA_SHIPMENT']),
 ('Operasi ' + S6, 'JARAK TEMPUH DAN BIAYA PERJALANAN', E6+'MUATAN_EFEKTIF', [K+'LOAD_FACTOR', K+'BUY_SHIPMENT']),
 ('Operasi ' + S6, 'BEBAN POKOK', None, [K+'AKRUAL_CARRIER']),
 # gudang konsolidasi dan jasa pendukung (E1)
 (A1, 'PENJUALAN', '^', [K+'PEMENUHAN_KONSOL', K+'PORSI_KEPABEANAN', K+'PORSI_AGEN', K+'TARIF_JASA', K+'BIAYA_JASA']),
 (A1, 'KAPASITAS GUDANG DAN TOKO', '^', [K+'LINI_GUDANG', K+'SHIFT_GUDANG', K+'JAM_SHIFT_GUDANG', K+'KAP_JAM_GUDANG', K+'ORANG_PER_TITIK', K+'BOBOT_MASUK_GUDANG',
                                         K+'BOBOT_KELUAR_GUDANG', K+'JAM_HANDLING', K+'UTIL_NORMAL_GUDANG']),
 (A1, 'BIAYA GUDANG, BAGIAN DASAR PER BULAN', '^', [K+'LISTRIK_GUDANG', K+'PEML_GUDANG', K+'KEAMANAN_GUDANG', K+'ASURANSI_GUDANG']),
 (A1, 'SDM', None, [K+'PORSI_BERSAMA_GUDANG_KONSOL']),
 ('Penjualan ' + S1, 'VOLUME', '^', [K+'M3_KONSOL']),
 ('Penjualan ' + S1, 'JASA PENDUKUNG', '^', [K+'VOL_KEPABEANAN', K+'VOL_AGEN', K+'VOL_HANDLING']),
 # talangan bea dan pajak atas nama pelanggan (lapis umum, modal kerja)
 ('Asumsi', 'MODAL KERJA', None, [K+'TALANGAN_BULAN', K+'HARI_TAGIH_TALANGAN']),
 ('Asumsi', 'SALDO AWAL', 'AWAL:L1.14.CKPN_SALDO', ['AWAL:L1.14.PIUTANG_TALANGAN']),
 ('MK dan Pajak', 'PIUTANG', None, [B('L1.14.PIUTANG_TALANGAN', tebal=1)]),
 # cek
 ('Cek', 'BATAS OPERASI', None, ['L1.9.CEK_HC']),
 ('Cek', MM.BLOK_CEK, None, [K+'CEK_KARGO_BUKAN_MILIK']),
 ('Cek', 'HITUNGAN', None, [C+'O39_KARGO']),
]
SISIP_BLOK = [('Unit Economics', '^', ('PER SHIPMENT, FREIGHT', [K+'GP_SHIPMENT', K+'GP_PER_KG', B(K+'GP_PENAWARAN', tebal=1)]))]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
BULANAN = {K+'VOL_SHIPMENT', K+'TARIF_BELI_KG', K+'TALANGAN_BULAN', E6+'HARI_OFF'}
TOTAL = {K + x: '' for x in 'KAP_RUANG BERAT_AKTUAL VOLUME_M3 FAKTOR_VOLUMETRIK PORSI_CARRIER TARIF_JUAL_KG TARIF_BELI_KG BIAYA_TAMBAHAN CW_SHIPMENT HARGA_SHIPMENT '
                               'LOAD_FACTOR BUY_SHIPMENT GP_SHIPMENT GP_PER_KG PEMENUHAN_KONSOL TARIF_JASA BIAYA_JASA LINI_GUDANG SHIFT_GUDANG JAM_SHIFT_GUDANG '
                               'KAP_JAM_GUDANG ORANG_PER_TITIK BOBOT_MASUK_GUDANG BOBOT_KELUAR_GUDANG JAM_HANDLING HARI_TAGIH_TALANGAN'.split()}
TOTAL.update({K+'VOL_SHIPMENT': 'jumlah', K+'M3_KONSOL': 'jumlah', K+'VOL_KEPABEANAN': 'jumlah', K+'VOL_AGEN': 'jumlah', K+'VOL_HANDLING': 'jumlah'})
FORMAT = {K+'VOLUME_M3': '0.0', K+'CW_SHIPMENT': '#,##0.0', K+'LOAD_FACTOR': '0.0%', K+'M3_KONSOL': '#,##0.0', K+'VOL_KEPABEANAN': '#,##0.0', K+'VOL_AGEN': '#,##0.0',
          K+'VOL_HANDLING': '#,##0.0', K+'JAM_HANDLING': '0.00', K+'KAP_JAM_GUDANG': '0.0', K+'GP_PER_KG': '#,##0.00', K+'GP_SHIPMENT': '#,##0'}
LABEL = {K+'PORSI_BELUM_TAGIH': 'Porsi biaya carrier ditutup tanpa tagihan (memo akrual)', K+'AKRUAL_CARRIER': 'Akrual biaya carrier menurut model (memo)'}
CATATAN = [
 'Data REKAAN. Paket ini TIDAK punya kunci hitung tangan; angka dibuktikan sama dengan mesin hitung sel demi sel dan lolos uji ubah asumsi.',
 'Dua engine dalam satu entitas: operasi freight (armada dan trip) dan gudang konsolidasi serta jasa pendukung (mode jasa, kargo milik pelanggan). Satu set laba rugi, neraca, dan arus kas.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Satuan layanan freight adalah shipment. Chargeable weight = maksimum berat aktual dan volume x faktor volumetrik; sell rate dan buy rate per kg chargeable.',
 'Pendapatan freight dicatat bruto; beban carrier masuk beban pokok. Semua moda diangkut carrier kecuali sebagian pickup dan trucking lokal yang memakai armada pickup sendiri.',
 'Volume LCL (shipment x m3) masuk gudang konsolidasi. Volume jasa kepabeanan dan agen tujuan dihitung dari shipment freight; jasa handling dari m3 keluar gudang.',
 'Gudang konsolidasi tidak memiliki kargo: harga beli, harga jual, dan saldo persediaan kosong; yang dipakai hanya kapasitas, jam handling, dan biaya gudang.',
 'Biaya SDM dan penyusutan bertujuan pabrik di lapis umum dibagi ke freight dan gudang menurut porsi biaya bersama (jumlahnya 100%, cek di sheet Cek).',
 'Bea dan pajak impor dibayar atas nama pelanggan (talangan) bukan pendapatan dan bukan beban; saldonya piutang talangan di neraca.',
 'Overhead tetap dibebankan sampai utilisasi normal; sisanya beban kapasitas menganggur (Februari, kedua engine).',
 'Target stok bulan terakhir memakai volume bulan itu sendiri.',
 'Biaya, saldo, dan volume aktual (GL, sistem operasi per shipment, tanda terima gudang) adalah baris aktual: kosong di bulan rencana, sehingga cek pembandingnya tidak ditampilkan.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_khusus = dict(BARIS=BARIS, SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(MM.gabung(U, [(E6M, S6, MM.spek(E6M)), (E1M, S1, MM.spek(E1M))], _khusus, UT=UT))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    U.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket OPS-39, mesin hitung berdimensi')
