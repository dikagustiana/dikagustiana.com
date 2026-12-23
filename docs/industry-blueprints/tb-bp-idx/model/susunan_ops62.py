"""Susunan workbook OPS-62 (pengelolaan limbah terpadu rekaan, DUA ENGINE): fasilitas olah (engine E5, kapasitas per satuan waktu:
jalur penimbunan dan insinerasi, jalur sortir dan daur ulang) dan armada angkut (engine E6, armada dan trip) dalam satu workbook:
sheet per engine, satu set tiga laporan.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e5.py (dengan blok
PILIHAN konsesi: provisi penutupan lahan urug dan sanksi lingkungan) dan susunan_e6.py, keduanya dipakai apa adanya; penggabung multi-engine
di susunan_multi.py (MULTI-ENGINE.md). Skenario: data REKAAN tiga bulan `backtest/OPS-62/masukan` (skenario_ops62/tulis_masukan.py).
Paket ini TIDAK punya kunci hitung tangan; buktinya Excel lawan mesin dan uji ubah asumsi (uji_ops62.sh, uji_ubah_ops62.py).
Baris CEK lapis khusus yang membandingkan dengan data AKTUAL tidak ditampilkan (semua bulan BP).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e5 as E5M, susunan_e6 as E6M, susunan_multi as MM
from susunan_umum import A, B, C, R, T, SW
from datetime import date

ENTITAS = 'PENGELOLAAN LIMBAH TERPADU REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K, E5, E6 = 'L3.OPS62.', 'L2.E5.', 'L2.E6.'
S5, S6 = 'Fasilitas', 'Armada'                      # nama lini: sheet 'Asumsi Fasilitas', 'Operasi Armada', dan seterusnya
A5, A6 = 'Asumsi ' + S5, 'Asumsi ' + S6

CEK_L3 = ['CEK_E6_TANPA_PENDAPATAN', 'CEK_PORSI_BERSAMA']
NAMA_CEK = {'CEK_E6_TANPA_PENDAPATAN': 'Cek armada tanpa pendapatan (lapis khusus)', 'CEK_PORSI_BERSAMA': 'Cek porsi biaya bersama fasilitas + armada utuh (lapis khusus)'}
BARIS = {C + 'O62_' + x: R(f'BULAT(ABS({K}{x}))', NAMA_CEK[x], tipe='CEK') for x in CEK_L3}
# dana jaminan reklamasi = kas dibatasi lain lapis umum (L1.12.KAS_DIBATASI_LAIN): lengkapi hanya menambahkannya ke jumlah aset tanpa baris;
# di sini diberi baris neraca sendiri (aset tidak lancar) dan mutasinya di arus kas investasi, sama dengan registry L1.15.AK_INVESTASI (pola PRD-57)
BARIS[A+'N_KAS_JAMINAN'] = R('L1.12.KAS_DIBATASI_LAIN', 'Dana jaminan reklamasi (kas dibatasi)')
BARIS[A+'K_KAS_JAMINAN'] = R('AWAL(L1.12.KAS_DIBATASI_LAIN) - L1.12.KAS_DIBATASI_LAIN', 'Penempatan dana jaminan reklamasi')
SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 # fasilitas olah (E5)
 (A5, 'KAPASITAS', '^', [K+'UNIT_JALUR', K+'TON_PER_JALUR_HARI', K+'HARI_JALUR_HENTI', K+'UTIL_NORMAL']),
 (A5, 'PERMINTAAN DAN TARIF', '^', [K+'TON_DITERIMA', K+'TOLAK_PCT', K+'TARIF_TON', K+'POTONGAN_KHUSUS_PCT', K+'SENGKETA_PCT']),
 (A5, 'LAYANAN TAMBAHAN', '^', [K+'INTENSITAS_TAGIHAN', K+'TARIF_KOMPONEN']),
 (A5, 'PEMBAYARAN DI MUKA, UANG JAMINAN, DAN PENAGIHAN', '^', [K+'PORSI_UANG_MUKA', K+'MASA_UANG_MUKA', K+'HARI_BELUM_BERNOTA', K+'PUNGUT_TITIPAN']),
 (A5, 'JAM ORANG DAN JAM ALAT', '^', [K+'JAM_ORANG_JALUR', K+'BASIS_UPAH_FASILITAS', K+'JAM_ALAT_JALUR', K+'PORSI_BERSAMA_E5']),
 (A5, 'BAHAN DAN ENERGI', '^', [K+'PAKAI_BAHAN_TON', K+'HARGA_BAHAN_OLAH', K+'STOK_BAHAN_OLAH']),
 (A5, 'OVERHEAD OPERASI, BAGIAN DASAR PER BULAN', '^', [K+'LISTRIK_FASILITAS', K+'PEML_ALAT_FASILITAS', K+'PEML_AREA', K+'KOREKTIF_LINDI', K+'PEMANTAUAN_LINGKUNGAN',
                                                      K+'ASURANSI_FASILITAS']),
 (A5, 'KONSESI', '^', [K+'KAPASITAS_URUG_TOTAL', K+'KEPADATAN_URUG', K+'PORSI_TIMBUN', K+'RESIDU_SORTIR_PCT', K+'ESTIMASI_PENUTUPAN', K+'DISKONTO_PENUTUPAN',
                       K+'PEKERJAAN_PENUTUPAN', K+'HARI_SANKSI', K+'NILAI_SANKSI']),
 ('Penjualan ' + S5, 'PERMINTAAN DAN OKUPANSI', '^', [K+'PERMINTAAN_NETO']),
 ('Penjualan ' + S5, 'PEMBAYARAN DI MUKA, UANG JAMINAN, DAN ASET KONTRAK', '^', [K+'UANG_MUKA_TERIMA']),
 ('Konsesi ' + S5, 'PROVISI PEMELIHARAAN BESAR', '^', [K+'TON_TIMBUN', K+'M3_TERPAKAI_MODEL', K+'PENYISIHAN_BULAN', K+'SIKLUS_SATU_BULAN']),
 # armada angkut (E6)
 (A6, 'ARMADA DAN HARI SIAP', '^', [K+'UNIT_BARU', K+'TRIP_PER_UNIT_HARI', K+'HARI_SERVIS', K+'HARI_LIBUR_ANGKUT', K+'KAP_MUATAN_TON', K+'AWAK_PER_UNIT',
                                   K+'PORSI_BERSAMA_E6']),
 (A6, 'LAYANAN DAN TARIF', '^', [K+'PORSI_ANGKUT', K+'MUATAN_TON_TRIP', K+'PORSI_SUBKON_ANGKUT', K+'TARIF_VENDOR_TRIP']),
 (A6, 'JARAK DAN BIAYA PERJALANAN', '^', [K+'KM_PER_TRIP', K+'KOSONG_KM_PCT', K+'RETRIBUSI_TRIP', K+'UANG_JALAN_TRIP']),
 (A6, 'INPUT OPERASI', '^', [K+'LITER_PER_KM', K+'BAN_PER_KM', K+'KELOMPOK_INPUT_ARMADA', K+'HARGA_BBM', K+'HARGA_BAN', K+'STOK_INPUT_ARMADA']),
 (A6, 'SERVIS, KERUSAKAN, DAN KLAIM', '^', [K+'SERVIS_PER_KM', K+'SERVIS_BULANAN']),
 (A6, 'ASET ARMADA KELOLAAN ENGINE', '^', [K+'HARGA_UNIT_BARU', K+'UMUR_UNIT_BARU']),
 (A6, 'UPAH AWAK', '^', [K+'PREMI_LEMBUR_TRIP']),
 (A6, 'POOL BIAYA ARMADA, BAGIAN DASAR PER BULAN', '^', [K+'ASURANSI_ARMADA', K+'IZIN_UJI_ARMADA', K+'BENGKEL_ARMADA', K+'KAP_NORMAL_ARMADA']),
 ('Penjualan ' + S6, 'VOLUME LAYANAN', '^', [K+'TRIP_ANGKUT']),
 # lapis umum: dana jaminan reklamasi
 ('Asumsi', 'PENDANAAN', None, ['L1.12.KAS_DIBATASI_LAIN']),
 ('Asumsi', 'SALDO AWAL', 'AWAL:L1.12.PINJAMAN', SW('L1.12.KAS_DIBATASI_LAIN')),
 ('Neraca', 'ASET', A+'N_E6_UNIT_KELOLA', [A+'N_KAS_JAMINAN']),
 ('Arus Kas', 'INVESTASI', A+'K_E6_LEPAS_UNIT', [A+'K_KAS_JAMINAN']),
 # cek
 ('Cek', MM.BLOK_CEK, None, [K + x for x in CEK_L3]),
 ('Cek', 'HITUNGAN', None, [C + 'O62_' + x for x in CEK_L3]),
]
UE = [K+'TON_JASA', K+'TON_MATERIAL', K+'PDPT_PER_TON', K+'TARIF_JASA_PER_TON', K+'MATERIAL_PER_TON', K+'HPP_PER_TON', K+'OLAH_PER_TON', K+'ANGKUT_PER_TON', K+'BBM_PER_TON',
      K+'KRU_PER_TON', K+'LINGKUNGAN_PER_TON', K+'KAPASITAS_PER_TON', K+'PENYUSUTAN_PER_TON', B(K+'LABA_KOTOR_TON', tebal=1), K+'PRODUKTIVITAS_ASET']
FM = [K+'F_JASA', K+'F_MATERIAL', K+'F_OLAH', K+'F_BBM', K+'F_KRU', K+'F_PERBAIKAN', K+'F_PENYUSUTAN', K+'F_PEMANTAUAN', K+'F_PENYISIHAN', K+'F_DENDA', K+'F_AKRESI']
FS = [K+'F_PIUTANG', K+'F_UANG_MUKA', K+'F_PROVISI', K+'F_KAS_JAMINAN_MEMO']
JM = 'POS LAPORAN MENURUT LAPIS KHUSUS (MEMO)'
SISIP_BLOK = [('Unit Economics', '^', (JM, FM + FS)), ('Unit Economics', JM, ('PER TON JASA LIMBAH (LAPIS KHUSUS)', UE))]   # HARI_PIUTANG tidak ditampilkan: rumus registry salah urutan (CATATAN-PAKET)
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
BULANAN = {K+'PORSI_BERSAMA_E5', K+'PORSI_BERSAMA_E6', 'L1.12.KAS_DIBATASI_LAIN', 'L1.8.PROMOSI_DASAR', E6+'UNIT_LEPAS', E6+'UNIT_LEPAS_KELOLA', E6+'DARURAT', E6+'DOCKING_BAYAR', K+'TON_DITERIMA', K+'HARI_JALUR_HENTI', K+'HARGA_BAHAN_OLAH', K+'HARGA_BBM', K+'UNIT_BARU', K+'PEKERJAAN_PENUTUPAN', K+'HARI_SANKSI'}
TOTAL = {K+'TON_JASA': 'jumlah', K+'TON_MATERIAL': 'jumlah', K+'TON_DITERIMA': 'jumlah', K+'PERMINTAAN_NETO': 'jumlah', K+'TRIP_ANGKUT': 'jumlah', K+'TON_TIMBUN': 'jumlah', K+'M3_TERPAKAI_MODEL': 'jumlah',
         K+'PENYISIHAN_BULAN': 'jumlah', K+'SIKLUS_SATU_BULAN': '', K+'UANG_MUKA_TERIMA': 'jumlah'}
TOTAL.update({i if isinstance(i, str) else i[0]: '' for i in UE[2:]}); TOTAL.update({i: 'jumlah' for i in FM}); TOTAL.update({i: 'akhir' for i in FS})
FORMAT = {K+'INTENSITAS_TAGIHAN': '0.0000', K+'JAM_ORANG_JALUR': '0.000', K+'JAM_ALAT_JALUR': '0.000', K+'PAKAI_BAHAN_TON': '0.00', K+'LITER_PER_KM': '0.000',
          K+'BAN_PER_KM': '0.0000', K+'TRIP_ANGKUT': '#,##0.0', K+'TON_TIMBUN': '#,##0.0', K+'M3_TERPAKAI_MODEL': '#,##0.0', K+'KEPADATAN_URUG': '0.00',
          K+'AWAK_PER_UNIT': '0.0', K+'TRIP_PER_UNIT_HARI': '0.0',
          K+'TON_JASA': '#,##0', K+'TON_MATERIAL': '#,##0', K+'PRODUKTIVITAS_ASET': '0.00'}
LABEL = {E5+'TAMBAH_PROVISI': 'Penyisihan penutupan lahan urug', E5+'AKRESI_PROVISI': 'Akresi provisi penutupan', E5+'SALDO_PROVISI': 'Provisi penutupan dan pasca-penutupan',
         'AWAL:'+E5+'SALDO_PROVISI': 'Provisi penutupan dan pasca-penutupan', E5+'BEBAN_DENDA': 'Denda dan sanksi lingkungan',
         'L1.12.KAS_DIBATASI_LAIN': 'Dana jaminan reklamasi, saldo akhir bulan', 'AWAL:L1.12.KAS_DIBATASI_LAIN': 'Dana jaminan reklamasi',
         # pos laporan blok konsesi engine dipakai untuk kewajiban lingkungan: label disesuaikan (kode tetap)
         A+'E5_PEML_PERIODIK': 'Penyisihan penutupan lahan urug, fasilitas', A+'E5_AKRESI_PROVISI': 'Akresi provisi penutupan, fasilitas',
         A+'N_E5_PROVISI_KONS': 'Provisi penutupan dan pasca-penutupan, fasilitas', A+'K_E5_PROVISI_KONS': 'Provisi penutupan dan pasca-penutupan, fasilitas',
         A+'E5_DENDA': 'Denda dan sanksi lingkungan, fasilitas', A+'E5_PDPT': 'Pendapatan tonase dan material pulihan, fasilitas',
         A+'E5_LAYANAN': 'Retainer dan surcharge, fasilitas', A+'E5_HPP': 'Beban pokok olah per jalur, fasilitas', A+'E6_HPP': 'Beban pokok angkut, armada'}
CATATAN = [
 'Data REKAAN. Paket ini TIDAK punya kunci hitung tangan; angka dibuktikan sama dengan mesin hitung sel demi sel dan lolos uji ubah asumsi.',
 'Dua engine dalam satu entitas: fasilitas olah limbah (kapasitas ton per hari) dan armada angkut (trip). Satu set laba rugi, neraca, dan arus kas.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Pendapatan semua kanal milik fasilitas. Armada tidak punya pendapatan; trip angkut = porsi ton ditagih fasilitas / muatan per trip.',
 'Biaya SDM langsung, SDM tidak langsung, staf, dan penyusutan aset pabrik lapis umum dibagi ke fasilitas dan armada menurut porsi biaya bersama (jumlahnya 100%, cek di sheet Cek).',
 'Provisi penutupan dan pasca-penutupan lahan urug memakai blok provisi engine: penyisihan bulan ini = estimasi penutupan x volume sel terpakai / kapasitas izin.',
 'Sanksi lingkungan dicatat di pendapatan (beban) lain-lain sebagai denda.',
 'Overhead tetap dibebankan sampai utilisasi normal; sisanya beban kapasitas menganggur (fasilitas dan armada masing-masing).',
 'Target stok bulan terakhir memakai pemakaian bulan itu sendiri.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_khusus = dict(BARIS=BARIS, SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(MM.gabung(U, [(E5M, S5, MM.spek(E5M, 'KONSESI')), (E6M, S6, MM.spek(E6M))], _khusus, UT=UT))
# judul sheet blok konsesi disesuaikan paket (susunan_multi kini membawa judul baku blok pilihan 'KONSESI JASA - ...')
JUDUL['Konsesi ' + S5] = ( 'PROVISI PENUTUPAN DAN SANKSI LINGKUNGAN (BLOK KONSESI) - ' + S5.upper())
BARIS['L1.15.TOTAL_ASET'] = dict(BARIS['L1.15.TOTAL_ASET'], rumus=BARIS['L1.15.TOTAL_ASET']['rumus'].replace(' + L1.12.KAS_DIBATASI_LAIN', ''))
BARIS[A+'N_TAKLANCAR'] = dict(BARIS[A+'N_TAKLANCAR'], rumus=BARIS[A+'N_TAKLANCAR']['rumus'] + ' + ' + A + 'N_KAS_JAMINAN')
BARIS['L1.15.AK_INVESTASI'] = dict(BARIS['L1.15.AK_INVESTASI'], rumus=BARIS['L1.15.AK_INVESTASI']['rumus'] + ' + ' + A + 'K_KAS_JAMINAN')


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    U.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket OPS-62, mesin hitung berdimensi')
