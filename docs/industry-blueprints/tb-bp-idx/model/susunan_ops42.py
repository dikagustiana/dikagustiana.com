"""Susunan workbook OPS-42 (distributor BBM industri dan gas rekaan dengan depot dan armada sendiri, DUA ENGINE): depot BBM dan gas
(engine E1, perdagangan dan persediaan) dan armada truk serta tabung beredar (engine E6, armada dan trip, tanpa pendapatan sendiri) dalam
satu workbook: sheet per engine, satu set tiga laporan.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e1.py dan
susunan_e6.py (dipakai apa adanya), penggabung multi-engine di susunan_multi.py (lihat MULTI-ENGINE.md). Skenario: data REKAAN tiga bulan
`backtest/OPS-42/masukan` (skenario_ops42/tulis_masukan.py). Paket ini TIDAK punya kunci hitung tangan; buktinya Excel lawan mesin dan uji
ubah asumsi (uji_ops42.sh, uji_ubah_ops42.py). Baris AKTUAL lapis khusus dan CEK yang merujuknya tidak ditampilkan (semua bulan BP).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e1 as E1M, susunan_e6 as E6M, susunan_multi as MM
from susunan_umum import B, C, R, T
from datetime import date

ENTITAS = 'DISTRIBUTOR BBM DAN GAS REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K, E1, E6 = 'L3.OPS42.', 'L2.E1.', 'L2.E6.'
S1, S6 = 'Depot', 'Armada'                      # nama lini: sheet 'Asumsi Depot', 'Operasi Armada', dan seterusnya
A1, A6 = 'Asumsi ' + S1, 'Asumsi ' + S6

BARIS = {
 # uang muka tebusan diisi lewat lapis khusus; dijadikan baris rumus supaya saldo pembukanya terbaca dari SALDO AWAL (pola OPS-31)
 E1+'UM_PRINSIPAL': dict(tipe='RUMUS', rumus=K+'UANG_MUKA_TEBUSAN[r]'),
 C+'O42_VOL_BBM': R(f'BULAT(ABS({K}CEK_VOLUME_E1_E6_BBM))', 'Cek liter BBM keluar depot = liter diangkut truk tangki (lapis khusus)', tipe='CEK', satuan='unit'),
 C+'O42_VOL_GAS': R(f'BULAT(ABS({K}CEK_VOLUME_E1_E6_GAS))', 'Cek kg gas keluar depot = kg diangkut truk gas (lapis khusus)', tipe='CEK', satuan='unit'),
}
SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 # depot BBM dan gas (E1)
 (A1, 'PENJUALAN', '^', [K+'VOLUME_DIBUTUHKAN', K+'ALOKASI_PEMASOK', K+'HARGA_JUAL']),
 (A1, 'KAPASITAS GUDANG DAN TOKO', '^', [K+'KAP_TANGKI', K+'RUANG_PER_UNIT', K+'UTIL_NORMAL_DEPOT']),
 (A1, 'PEMBELIAN DAN STOK', '^', [K+'HARGA_BELI', K+'LEAD_TIME_TEBUS', K+'SIKLUS_TEBUS', K+'HARI_PENGAMAN', K+'SUSUT_TERIMA_PCT', K+'SUSUT_TANGKI_PCT',
                                   K+'SUSUT_ANGKUT_PCT']),
 (A1, 'PRINSIPAL', '^', [K+'PORSI_PEMASOK', K+'KLAIM_DITOLAK_PCT', K+'HARI_TAGIH_KLAIM', K+'UANG_MUKA_TEBUSAN']),
 (A1, 'BIAYA GUDANG, BAGIAN DASAR PER BULAN', '^', [K+'LISTRIK_DEPOT', K+'PEML_POMPA', K+'PEML_TANGKI', K+'KEAMANAN_DEPOT', K+'TERA_DIPPING', K+'ASURANSI_DEPOT']),
 (A1, 'SDM', None, [K+'PORSI_BERSAMA_DEPOT']),
 ('Penjualan ' + S1, 'VOLUME', '^', [K+'PEMENUHAN_ALOKASI']),
 ('Operasi ' + S1, 'RENCANA PEMBELIAN DAN STOK UNIT', '^', [K+'SUSUT_PCT_GABUNG']),
 ('Operasi ' + S1, 'RENCANA PEMBELIAN DAN STOK UNIT', None, [K+'SUSUT_PER_UNIT', K+'PENYESUAIAN_HARGA_HARI']),
 # armada truk dan tabung beredar (E6)
 (A6, 'ARMADA DAN HARI SIAP', '^', [K+'UNIT_MASUK', K+'UNIT_KELUAR', K+'HARI_SERVIS', K+'HARI_LIBUR_OPERASI', K+'TRIP_PER_HARI', K+'KAP_ISI', K+'AWAK_PER_UNIT']),
 (A6, 'ARMADA DAN HARI SIAP', None, [K+'TABUNG_KELUAR', K+'TABUNG_KEMBALI']),
 (A6, 'JARAK DAN BIAYA PERJALANAN', '^', [K+'ISI_PER_TRIP', K+'KM_TRIP', K+'KOSONG_BALIK', K+'UJ_TRIP']),
 (A6, 'INPUT OPERASI', '^', [K+'KELOMPOK_INPUT', K+'KONSUMSI_SOLAR', K+'BAN_PER_KM', K+'HARGA_SOLAR', K+'HARGA_BAN']),
 (A6, 'SERVIS, KERUSAKAN, DAN KLAIM', '^', [K+'SERVIS_KM']),
 (A6, 'UPAH AWAK', '^', [K+'PREMI_TRIP']),
 (A6, 'UPAH AWAK', None, [K+'PORSI_BERSAMA_ARMADA']),
 (A6, 'POOL BIAYA ARMADA, BAGIAN DASAR PER BULAN', '^', [K+'PREMI_ASURANSI', K+'IZIN_KIR', K+'BENGKEL_POOL', K+'TELEMATIKA', K+'UTILITAS_POOL', K+'UTIL_NORMAL_ARMADA']),
 ('Penjualan ' + S6, 'VOLUME LAYANAN', '^', [K+'TRIP_BBM', K+'TRIP_GAS']),
 ('Penjualan ' + S6, 'ARMADA', None, [K+'TABUNG_DI_PELANGGAN', K+'PUTARAN_TABUNG']),
 ('Operasi ' + S6, 'JARAK TEMPUH DAN BIAYA PERJALANAN', E6+'MUATAN_EFEKTIF', [K+'VOLUME_PER_TRIP']),
 ('Operasi ' + S6, 'BEBAN POKOK', None, [K+'BIAYA_ANGKUTAN']),
 # lapis umum
 ('MK dan Pajak', 'PIUTANG', None, [K+'HARI_PIUTANG']),
 ('Aset dan Utang', 'ASET TETAP', 'L1.11.AKUM', ['L1.11.NILAI_BUKU']),
 ('Asumsi', 'SALDO AWAL', 'AWAL:L1.14.CKPN_SALDO', ['AWAL:' + K + 'TABUNG_DI_PELANGGAN']),
 # cek
 ('Cek', 'BATAS OPERASI', None, ['L1.9.CEK_HC']),
 ('Cek', MM.BLOK_CEK, None, [K+'CEK_VOLUME_E1_E6_BBM', K+'CEK_VOLUME_E1_E6_GAS']),
 ('Cek', 'HITUNGAN', None, [C+'O42_VOL_BBM', C+'O42_VOL_GAS']),
]
SISIP_BLOK = [
 ('Unit Economics', '^', ('PER LITER ATAU KG, DEPOT DAN ANGKUTAN', [K+'SPREAD', K+'ANGKUT_PER_UNIT', B(K+'MARGIN_UNIT_NET', tebal=1)])),
 ('Unit Economics', 'PER LITER ATAU KG, DEPOT DAN ANGKUTAN', ('POS LAPORAN LAPIS KHUSUS (MEMO)', [K+'PENDAPATAN_BBM_GAS', K+'HPP_PEMBELIAN', K+'NILAI_SUSUT', K+'PERSEDIAAN_ENERGI', K+'PIUTANG_KLAIM',
                                                              K+'ASET_TABUNG_TRUK', B(K+'MODAL_TERTANAM', tebal=1)])),
]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
BULANAN = {K + x for x in 'VOLUME_DIBUTUHKAN ALOKASI_PEMASOK HARGA_BELI HARGA_JUAL UANG_MUKA_TEBUSAN UNIT_MASUK UNIT_KELUAR HARI_SERVIS HARGA_SOLAR '
                          'TABUNG_KELUAR TABUNG_KEMBALI'.split()} | {E6+'POOL_UTILITAS_TARIF', E6+'DARURAT'}
TOTAL = {K + x: '' for x in 'ALOKASI_PEMASOK HARGA_BELI HARGA_JUAL UANG_MUKA_TEBUSAN KAP_TANGKI RUANG_PER_UNIT HARI_SERVIS HARI_LIBUR_OPERASI TRIP_PER_HARI KAP_ISI '
                               'AWAK_PER_UNIT ISI_PER_TRIP KM_TRIP KOSONG_BALIK UJ_TRIP KONSUMSI_SOLAR BAN_PER_KM HARGA_SOLAR HARGA_BAN SERVIS_KM PREMI_TRIP '
                               'PREMI_ASURANSI PEMENUHAN_ALOKASI SUSUT_PCT_GABUNG SUSUT_PER_UNIT PENYESUAIAN_HARGA_HARI VOLUME_PER_TRIP TABUNG_DI_PELANGGAN '
                               'PUTARAN_TABUNG HARI_PIUTANG SPREAD ANGKUT_PER_UNIT MARGIN_UNIT_NET PERSEDIAAN_ENERGI PIUTANG_KLAIM ASET_TABUNG_TRUK '
                               'MODAL_TERTANAM'.split()}
TOTAL.update({K+'VOLUME_DIBUTUHKAN': 'jumlah', K+'UNIT_MASUK': 'jumlah', K+'UNIT_KELUAR': 'jumlah', K+'TABUNG_KELUAR': 'jumlah', K+'TABUNG_KEMBALI': 'jumlah',
              K+'TRIP_BBM': 'jumlah', K+'TRIP_GAS': 'jumlah'})
FORMAT = {K+'SUSUT_TERIMA_PCT': '0.00%', K+'SUSUT_TANGKI_PCT': '0.00%', K+'SUSUT_ANGKUT_PCT': '0.00%', K+'SUSUT_PCT_GABUNG': '0.000%', K+'SUSUT_PER_UNIT': '0.000%',
          K+'KONSUMSI_SOLAR': '0.00', K+'BAN_PER_KM': '0.00000', K+'TRIP_BBM': '#,##0.0', K+'TRIP_GAS': '#,##0.0', K+'VOLUME_PER_TRIP': '0.0%',
          K+'PENYESUAIAN_HARGA_HARI': '0.0', K+'HARI_PIUTANG': '0.0', K+'PUTARAN_TABUNG': '0.00', K+'SPREAD': '#,##0.00', K+'ANGKUT_PER_UNIT': '#,##0.00',
          K+'MARGIN_UNIT_NET': '#,##0.00', K+'TRIP_PER_HARI': '0.0', K+'HARI_SERVIS': '0.0'}
LABEL = {E1+'UM_PRINSIPAL': 'Uang muka tebusan kepada pemasok, saldo'}
CATATAN = [
 'Data REKAAN. Paket ini TIDAK punya kunci hitung tangan; angka dibuktikan sama dengan mesin hitung sel demi sel dan lolos uji ubah asumsi.',
 'Dua engine dalam satu entitas: depot BBM dan gas (pembelian, tangki timbun, pengisian, penjualan) dan armada (truk tangki, truk dan skid gas, tabung beredar). Satu set laba rugi, neraca, dan arus kas.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Satuan produk: liter untuk BBM industri, kg untuk LPG tabung dan gas curah. Harga jual dan harga beli tanpa PPN.',
 'Volume jual = volume dipesan x pemenuhan; pemenuhan dibatasi alokasi pemasok per produk (LPG Maret).',
 'Susut terima mengurangi unit diterima dan diklaim ke pemasok; susut tangki dan susut angkut (persen dari volume jual) masuk beban susut persediaan.',
 'Trip armada = volume jual per segmen dibagi (1 - susut angkut) dan isi per trip. Armada tidak punya pendapatan sendiri; biayanya masuk beban pokok sebagai biaya angkutan.',
 'Tabung beredar dicatat sebagai kelas armada untuk register, servis, dan asuransi; hari servisnya diisi sama dengan hari kerja supaya tidak punya hari siap jalan.',
 'Biaya SDM dan penyusutan bertujuan pabrik di lapis umum dibagi ke depot dan armada menurut porsi biaya bersama (jumlahnya 100%, cek di sheet Cek).',
 'Overhead tetap dibebankan sampai utilisasi normal; sisanya beban kapasitas menganggur (Februari, kedua engine).',
 'Target stok bulan terakhir memakai volume bulan itu sendiri.',
 'Stok dipping, liter DO, tabung di gudang dan bengkel, dan deposit tabung menurut GL adalah baris aktual: kosong di bulan rencana, sehingga cek pembandingnya tidak ditampilkan.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_khusus = dict(BARIS=BARIS, SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(MM.gabung(U, [(E1M, S1, MM.spek(E1M)), (E6M, S6, MM.spek(E6M))], _khusus, UT=UT))
# blok PER UNIT-HARI SIAP engine armada dibuang: tabung beredar tidak punya hari siap jalan, sehingga HPP_HARI dan MARGIN_HARI tabung galat
# bagi nol di mesin sedangkan Excel menulis 0 (celah yang sudah dikenal); biaya per trip tetap tampil di blok PER LAYANAN.
SHEET = [(sh, [(jd, ids) for jd, ids in bl if not (sh == 'Unit Economics' and jd == 'PER UNIT-HARI SIAP')]) for sh, bl in SHEET]


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    MM.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket OPS-42, mesin hitung berdimensi')
