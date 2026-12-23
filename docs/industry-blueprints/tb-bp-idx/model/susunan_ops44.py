"""Susunan workbook OPS-44 (kontraktor jasa pertambangan rekaan, DUA ENGINE): kontrak dengan pemilik tambang (engine E7, proyek dan kontrak:
pendapatan menurut persentase penyelesaian, termin, uang muka, retensi, mobilisasi) dan armada alat sendiri (engine E6, armada dan trip, satuan
layanan jam operasi; tanpa pendapatan sendiri) dalam satu workbook: sheet per engine, satu set tiga laporan.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e6.py dan susunan_e7.py
(dipakai apa adanya), penggabung multi-engine di susunan_multi.py (MULTI-ENGINE.md). Skenario: data REKAAN tiga bulan `backtest/OPS-44/masukan`
(skenario_ops44/tulis_masukan.py). Paket ini TIDAK punya kunci hitung tangan; buktinya Excel lawan mesin dan uji ubah asumsi (uji_ops44.sh,
uji_ubah_ops44.py). Baris AKTUAL lapis khusus dan CEK yang merujuknya tidak ditampilkan (semua bulan BP). MOBIL_SISA (memo biaya mobilisasi
belum diamortisasi) tidak ditampilkan: rumusnya menambah biaya mobilisasi kontrak setiap bulan (CATATAN-PAKET, celah).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e6 as E6M, susunan_e7 as E7M, susunan_multi as MM
from susunan_umum import A, B, C, R, T
from datetime import date

ENTITAS = 'KONTRAKTOR JASA PERTAMBANGAN REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K, E6, E7 = 'L3.OPS44.', 'L2.E6.', 'L2.E7.'
S7, S6 = 'Tambang', 'Armada'                    # nama engine: sheet 'Asumsi Tambang', 'Kontrak Tambang', 'Operasi Armada', dan seterusnya
A7, A6 = 'Asumsi ' + S7, 'Asumsi ' + S6

CEK_L3 = ['CEK_E6_TANPA_PENDAPATAN']
BARIS = {C + 'O44_E6_TANPA_PDPT': R(f'BULAT(ABS({K}CEK_E6_TANPA_PENDAPATAN))', 'Cek armada tanpa pendapatan sendiri (lapis khusus)', tipe='CEK')}
SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 # kontrak (E7)
 (A7, 'KONTRAK DAN ANGGARAN', '^', [K+'VOL_KONTRAK', K+'TARIF_DASAR', K+'INDEKS_SOLAR', K+'PORSI_BBM_TARIF', K+'RAP_BIAYA_E7', K+'RAP_SEWA_ALAT', K+'RAP_OVH_LAP',
                                    K+'BULAN_TTD', K+'BULAN_SERAH_AKHIR']),
 (A7, 'PROGRES DAN PERUBAHAN PEKERJAAN', '^', [K+'PORSI_VOL_BULAN', K+'VOL_KLAIM', K+'VO_SAH', K+'BIAYA_MOBILISASI', K+'BIAYA_DEMOB']),
 (A7, 'TERMIN, UANG MUKA, RETENSI, DAN PEMELIHARAAN', '^', [K+'PORSI_TERMIN', K+'PORSI_RETENSI']),
 (A7, 'SUMBER DAYA, SUBKON, DAN SEWA ALAT', None, [K+'PORSI_SUBKON_ALAT', K+'TARIF_SEWA_PER_SATUAN']),
 (A7, 'TENAGA KERJA LAPANGAN', None, [K+'PORSI_BERSAMA_E7']),
 ('Kontrak ' + S7, 'ANGGARAN BIAYA (RAP) DAN NILAI KONTRAK', '^', [K+'ESKALASI_BBM', K+'TARIF_EFEKTIF', K+'NILAI_TARIF']),
 ('Kontrak ' + S7, 'ESTIMASI BIAYA DAN PENDAPATAN', '^', [K+'BIAYA_ARMADA_E7']),
 ('Biaya Proyek ' + S7, 'BIAYA KONTRAK', '^', [K+'BEBAN_MOBIL']),
 # armada (E6)
 (A6, 'ARMADA DAN HARI SIAP', '^', [K+'UNIT_MASUK', K+'UNIT_KELUAR', K+'HARI_BREAKDOWN', K+'HARI_LIBUR_KERJA', K+'JAM_HARI', K+'UT_FLEET', K+'OPERATOR_UNIT',
                                    K+'PORSI_BERSAMA_E6']),
 (A6, 'LAYANAN DAN TARIF', '^', [K+'VOL_BCM', K+'PRODUKTIVITAS']),
 (A6, 'INPUT OPERASI', '^', [K+'LITER_JAM', K+'HARGA_SOLAR', K+'BAN_JAM', K+'HARGA_BAN', K+'OLI_JAM', K+'HARGA_OLI']),
 (A6, 'SERVIS, KERUSAKAN, DAN KLAIM', '^', [K+'BIAYA_WO', K+'JAM_ANTAR_SERVIS', K+'BIAYA_BREAKDOWN', K+'PORSI_KLAIM_RUSAK']),
 ('Penjualan ' + S6, 'ARMADA', None, [K+'PA', K+'JAM_OP_HARI']),
 ('Penjualan ' + S6, 'VOLUME LAYANAN', '^', [K+'JAM_OP_PLAN', K+'AKTIVITAS_JAM', K+'TOT_BCM']),
 ('Operasi ' + S6, 'SERVIS, KERUSAKAN, DAN KLAIM', '^', [K+'SERVIS_JAM']),
 ('Operasi ' + S6, 'BEBAN POKOK', None, [K+'BEBAN_BBM_TOTAL', K+'BEBAN_RAWAT_TOTAL']),
 # cek
 ('Cek', 'BATAS OPERASI', None, ['L1.9.CEK_HC']),
 ('Cek', MM.BLOK_CEK, None, [K + x for x in CEK_L3]),
 ('Cek', 'HITUNGAN', None, [C + 'O44_E6_TANPA_PDPT']),
]
UE = [K+'BBM_BCM', K+'PERAWATAN_BCM', K+'OPERATOR_BCM', K+'MILIK_BCM', K+'BIAYA_BCM', B(K+'MARGIN_BCM', tebal=1)]
MEMO = [K+'PDPT_MOBIL', K+'SEWA_ALAT_TOTAL', K+'ASET_RETENSI']
SISIP_BLOK = [('Unit Economics', '^', ('PER SATUAN VOLUME KERJA (LAPIS KHUSUS)', UE)),
              ('Unit Economics', 'PER SATUAN VOLUME KERJA (LAPIS KHUSUS)', ('MEMO KONTRAK (LAPIS KHUSUS)', MEMO))]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
TANGGAL = {K+'BULAN_TTD', K+'BULAN_SERAH_AKHIR'}
BULANAN = {K+'INDEKS_SOLAR', K+'PORSI_VOL_BULAN', K+'VOL_KLAIM', K+'PORSI_TERMIN', K+'UNIT_MASUK', K+'UNIT_KELUAR', K+'HARI_BREAKDOWN', K+'VOL_BCM', K+'HARGA_SOLAR',
           K+'BIAYA_BREAKDOWN', K+'BIAYA_DEMOB'}
TOTAL = {K + x: '' for x in 'TARIF_DASAR INDEKS_SOLAR PORSI_BBM_TARIF RAP_BIAYA_E7 RAP_SEWA_ALAT ESKALASI_BBM TARIF_EFEKTIF NILAI_TARIF BIAYA_MOBILISASI JAM_HARI UT_FLEET '
                               'OPERATOR_UNIT PRODUKTIVITAS LITER_JAM HARGA_SOLAR BAN_JAM HARGA_BAN OLI_JAM HARGA_OLI BIAYA_WO JAM_ANTAR_SERVIS PA JAM_OP_HARI AKTIVITAS_JAM '
                               'SERVIS_JAM BBM_BCM PERAWATAN_BCM OPERATOR_BCM MILIK_BCM BIAYA_BCM MARGIN_BCM ASET_RETENSI'.split()}
TOTAL.update({K + x: 'jumlah' for x in 'VOL_BCM JAM_OP_PLAN TOT_BCM BIAYA_ARMADA_E7 BEBAN_MOBIL BEBAN_BBM_TOTAL BEBAN_RAWAT_TOTAL PDPT_MOBIL SEWA_ALAT_TOTAL'.split()})
FORMAT = {K+'PORSI_BBM_TARIF': '0.0%', K+'INDEKS_SOLAR': '0.000', K+'UT_FLEET': '0.0%', K+'PA': '0.0%', K+'OPERATOR_UNIT': '0.0', K+'JAM_HARI': '0.0',
          K+'JAM_OP_HARI': '0.00', K+'PRODUKTIVITAS': '#,##0.0', K+'JAM_OP_PLAN': '#,##0.0', K+'AKTIVITAS_JAM': '0.00', K+'LITER_JAM': '0.0', K+'BAN_JAM': '0.0000',
          K+'OLI_JAM': '0.00', K+'VOL_BCM': '#,##0', K+'TOT_BCM': '#,##0', K+'VOL_KONTRAK': '#,##0', K+'VOL_KLAIM': '#,##0', K+'HARI_BREAKDOWN': '0.0',
          K+'ESKALASI_BBM': '#,##0.00', K+'TARIF_EFEKTIF': '#,##0.00', K+'SERVIS_JAM': '#,##0', K+'BBM_BCM': '#,##0.0', K+'PERAWATAN_BCM': '#,##0.0',
          K+'OPERATOR_BCM': '#,##0.0', K+'MILIK_BCM': '#,##0.0', K+'BIAYA_BCM': '#,##0.0', K+'MARGIN_BCM': '#,##0.0',
          E6+'UNIT_TERSEDIA': '#,##0', E6+'UNIT_AKHIR': '#,##0'}
LABEL = {E6+'VOL_BP': 'Jam operasi', E6+'VOL_LAYANAN': 'Jam operasi rencana', E6+'LAYANAN_HARI': 'Jam operasi per unit-hari siap',
         E6+'JARAK_LAYANAN': 'Aktivitas per jam operasi', E7+'BIAYA_ENGINE_LAIN': 'Biaya armada sendiri dibebankan ke kontrak (memo progres)',
         K+'TOT_BCM': 'Volume pekerjaan total (dijumlah per kelas alat)',
         # pos laporan engine dipakai untuk jasa pertambangan: label disesuaikan (kode tetap)
         A+'E7_PDPT': 'Pendapatan jasa pertambangan, kontrak', A+'E7_HPP': 'Biaya kontrak (sewa alat, mobilisasi, overhead lapangan), kontrak',
         A+'E6_HPP': 'Beban pokok armada alat sendiri, armada', A+'E7_IDLE': 'Kapasitas lapangan menganggur, kontrak',
         A+'N_E7_MATERIAL': 'Persediaan perlengkapan lapangan, kontrak'}
CATATAN = [
 'Data REKAAN. Paket ini TIDAK punya kunci hitung tangan; angka dibuktikan sama dengan mesin hitung sel demi sel dan lolos uji ubah asumsi.',
 'Dua engine dalam satu entitas: kontrak dengan pemilik tambang (persentase penyelesaian) dan armada alat sendiri. Satu set laba rugi, neraca, dan arus kas.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Pendapatan hanya di engine kontrak: nilai kontrak = volume kontrak x tarif efektif (tarif dasar + eskalasi solar menurut indeks). Armada tidak punya tarif dan pendapatan.',
 'Volume kerja armada per jenis pekerjaan = volume kontrak dikerjakan alat sendiri bulan itu (tanpa porsi alat sewa) ditambah pekerjaan tambah. Satuan layanan armada = jam operasi.',
 'Beban pokok armada dibagi ke kontrak menurut nilai terpasang RAP; hanya masuk biaya kumulatif dan EAC kontrak, bebannya tetap di armada.',
 'Mobilisasi kontrak diamortisasi menurut nilai terpasang dibagi anggaran; demobilisasi dibebankan di bulan serah terima akhir.',
 'Biaya SDM langsung, SDM tidak langsung, staf, dan penyusutan bertujuan pabrik di lapis umum dibagi ke armada dan kontrak menurut porsi biaya bersama (jumlahnya 100%, cek di sheet Cek).',
 'Kelompok input armada (solar BBM; ban dan pelumas PERAWATAN) dan basis upah item kontrak diisi di masukan (isian teks), bukan di lembar ini.',
 'Volume pekerjaan total menjumlah volume per kelas alat: volume pengupasan yang sama dihitung oleh excavator, dump truck, dan alat bantu (lihat CATATAN-PAKET).',
 'Overhead tetap dibebankan sampai utilisasi normal; sisanya beban kapasitas menganggur (Februari, kedua engine).',
 'Target stok bulan terakhir memakai pemakaian bulan itu sendiri.',
 'Volume survei bersama, catatan fuelman, dan margin penutupan adalah baris aktual: kosong di bulan rencana, sehingga cek pembandingnya tidak ditampilkan.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_khusus = dict(BARIS=BARIS, SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, TANGGAL=TANGGAL, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(MM.gabung(U, [(E7M, S7, MM.spek(E7M)), (E6M, S6, MM.spek(E6M))], _khusus, UT=UT))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    MM.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket OPS-44, mesin hitung berdimensi')
