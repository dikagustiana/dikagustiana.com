"""Susunan workbook OPS-69 (penyiaran dan TV berbayar terpadu rekaan, DUA ENGINE): stasiun siaran (engine E5, kapasitas per satuan waktu:
detik slot iklan dan paket lisensi dan hak siar, dengan blok konsesi untuk hak frekuensi, royalti, dan bagi hasil serta blok pustaka konten)
dan platform TV berbayar dan streaming (engine E10, pelanggan berlangganan) dalam satu workbook: sheet per engine, satu set tiga laporan.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e5.py (blok PILIHAN
KONSESI dan KONTEN) dan susunan_e10.py (disusun pertama kali untuk paket ini), dipakai apa adanya; penggabung multi-engine di susunan_multi.py.
Skenario: data REKAAN tiga bulan `backtest/OPS-69/masukan` (skenario_ops69/tulis_masukan.py). Paket ini TIDAK punya kunci hitung tangan, dan
engine E10 belum pernah diuji dengan kunci hitung tangan; buktinya Excel lawan mesin dan uji ubah asumsi (uji_ops69.sh, uji_ubah_ops69.py).
Baris AKTUAL lapis khusus dan CEK yang merujuknya tidak ditampilkan (semua bulan BP).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e5 as E5M, susunan_e10 as E10M, susunan_multi as MM
from susunan_umum import A, B, C, R, T
from datetime import date

ENTITAS = 'PENYIARAN DAN TV BERBAYAR TERPADU REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K, E5, E10 = 'L3.OPS69.', 'L2.E5.', 'L2.E10.'
S5, S10 = 'Stasiun', 'Platform'                     # sheet 'Asumsi Stasiun', 'Operasi Platform', dan seterusnya
A5, A10 = 'Asumsi ' + S5, 'Asumsi ' + S10

CEK_L3 = ['CEK_PORSI_BERSAMA', 'CEK_KEPEMILIKAN_KANAL']
NAMA_CEK = {'CEK_PORSI_BERSAMA': 'Cek porsi biaya bersama stasiun + platform utuh (lapis khusus)',
            'CEK_KEPEMILIKAN_KANAL': 'Cek kanal milik engine lain kosong (lapis khusus)'}
BARIS = {C + 'O69_' + x: R(f'BULAT(ABS({K}{x}))', NAMA_CEK[x], tipe='CEK') for x in CEK_L3}
SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 # stasiun siaran (E5)
 (A5, 'KAPASITAS', '^', [K+'DETIK_IKLAN_TERSEDIA', K+'PAKET_LISENSI_TERSEDIA', K+'UNIT_TUTUP_E5', K+'HARI_TUTUP_E5', K+'PUTARAN_IKLAN', K+'PUTARAN_LISENSI', K+'LUAS_UNIT_E5',
                         K+'OKUPANSI_NORMAL_E5']),
 (A5, 'PERMINTAAN DAN TARIF', '^', [K+'DETIK_DIPESAN', K+'PAKET_DIPESAN', K+'TARIF_DETIK', K+'TARIF_PAKET', K+'MIN_TAGIH_E5', K+'DISKON_PCT_E5', K+'KLAIM_PCT_E5']),
 (A5, 'PERMINTAAN DAN TARIF', None, [E5+'PORSI_INTERNAL']),
 (A5, 'PEMBAYARAN DI MUKA, UANG JAMINAN, DAN PENAGIHAN', '^', [K+'TERIMA_MUKA_E5', K+'MASA_MUKA_E5', K+'DEPOSIT_TERIMA_E5', K+'DEPOSIT_KEMBALI_E5', K+'DEPOSIT_POTONG_E5',
                                                              K+'HARI_BELUM_TAGIH_E5']),
 (A5, 'OVERHEAD OPERASI, BAGIAN DASAR PER BULAN', '^', [K + f'POOL_{x}_DASAR_E5' for x in 'LISTRIK AIR PEML_ALAT PEML_BANG KEBERSIHAN MUTU ASURANSI'.split()] + [K+'POOL_VAR_PCT_E5']),
 (A5, 'KONSESI', '^', [K+'MODE_KONSESI_E5', K+'KEWAJIBAN_KONSESI_E5', K+'BAYAR_KONSESI_E5', K+'TARIF_AKRESI_LIAB_E5', K+'SISA_MASA_HAK', K+'SISA_BULAN_E5',
                       K+'PORSI_GARIS_LURUS_FREKUENSI', K+'PORSI_LALIN_FREKUENSI', K+'PORSI_LALIN_MUSIK', K+'PORSI_LALIN_BAGI_HASIL', K+'PCT_BAGI_E5']),
 (A5, 'PUSTAKA KONTEN', '^', [K+'KAP_KONTEN_E5', K+'TAYANG_E5', K+'SISA_TAYANG_E5', K+'NILAI_PULIH_E5']),
 # platform TV berbayar dan streaming (E10)
 (A10, 'PELANGGAN, HARGA PAKET, DAN SLA', '^', [K+'PEL_BARU_E10', K+'CHURN_PCT_E10', K+'PORSI_AKTIF_BARU_E10', K+'ARPU_E10', K+'DISKON_PCT_E10']),
 (A10, 'PERANGKAT BUNDEL DAN AKTIVASI', '^', [K+'PERANGKAT_BARU_E10', K+'PORSI_DIJUAL_E10', K+'BAYAR_PERANGKAT_E10', K+'SSP_PERANGKAT_E10', K+'SSP_BERULANG_E10',
                                            K+'KOMITMEN_KONTRAK_E10', K+'UMUR_PELANGGAN_E10', K+'BIAYA_AKTIVASI_E10']),
 (A10, 'PRABAYAR, PENAGIHAN, DAN PUNGUTAN', '^', [K+'PORSI_PRABAYAR_E10', K+'HARI_MUKA_E10', K+'PORSI_KEDALUWARSA_E10', K+'HARI_BELUM_TAGIH_E10']),
 (A10, 'PENGADAAN PERANGKAT', '^', [K+'HARGA_LOKAL_E10', K+'HARGA_USD_E10', K+'DIO_PERANGKAT_E10', K+'HARGA_PASANG_E10', K+'UMUR_PERANGKAT_E10']),
 (A10, 'KOMISI', '^', [K+'KOMISI_UNIT_E10']),
 (A10, 'BIAYA PER PEMAKAIAN, DUKUNGAN, DAN PASOKAN', '^', [K+'TRANSPONDER_DISEWA', K+'PORSI_TRANSPONDER', K+'PAKAI_TRANSPONDER', K+'HARGA_BIAYA_E10']),
 (A10, 'POOL BIAYA PLATFORM, BAGIAN DASAR PER BULAN', '^', [K + f'POOL_{x}_DASAR_E10' for x in 'PUSAT_DATA KEAMANAN PEML_PLATFORM ASURANSI'.split()] +
                                                         [K+'POOL_VAR_PCT_E10', K+'KAP_NORMAL_E10', K+'JAM_ORANG_PLAN_E10', K+'JAM_MESIN_PLAN_E10', K+'LUAS_PLAN_E10']),
 # lapis umum: kurs (harga dekoder dalam USD)
 ('Asumsi', 'KALENDER DAN INDEKS', None, ['L1.1.KURS']),
 # biaya bersama lapis umum dibagi ke dua engine
 ('Asumsi', 'SDM', None, [K+'PORSI_BERSAMA_E5', K+'PORSI_BERSAMA_E10']),
 # cek
 ('Cek', MM.BLOK_CEK, None, [K + x for x in CEK_L3]),
 ('Cek', 'HITUNGAN', None, [C + 'O69_' + x for x in CEK_L3]),
]
KPI = [K+'PDPT_NETO_TOTAL', K+'HPP_TOTAL', B(K+'LABA_KOTOR', tebal=1), K+'DI_LUAR_HPP', K+'SELL_THROUGH', K+'TAYANG_SESUAI_ORDER', K+'CHURN_RATE', K+'BIAYA_AKUISISI_PEL',
       K+'BIAYA_KONTEN_BARU', K+'POLA_AMORT', K+'JAM_SIAR', K+'BIAYA_TRANSMISI_JAM']
FM = [K+'F_PDPT_IKLAN', K+'F_POTONGAN_AGENSI', K+'F_PDPT_LANGGANAN', K+'F_PDPT_LISENSI', K+'F_AMORT_KONTEN', K+'F_TURUN_KONTEN', K+'F_ROYALTI', K+'F_TRANSMISI',
      K+'F_FREKUENSI', K+'F_PENYUSUTAN']
FS = [K+'F_PIUTANG_AGENSI', K+'F_PIUTANG_PELANGGAN', K+'F_PIUTANG_LISENSI', K+'F_MUKA_IKLAN', K+'F_MUKA_LANGGANAN', K+'F_MUKA_LISENSI', K+'F_KONTEN_PROSES', K+'F_KONTEN_SIAP',
      K+'F_UM_HAK_SIAR', K+'F_UTANG_HAK_SIAR', K+'F_UTANG_ROYALTI', K+'F_PROVISI_DENDA', K+'F_UTANG_PAJAK']
JM = 'POS LAPORAN MENURUT LAPIS KHUSUS (MEMO)'
SISIP_BLOK = [('Unit Economics', '^', (JM, FM + FS)), ('Unit Economics', JM, ('INDIKATOR PENYIARAN DAN LANGGANAN (LAPIS KHUSUS)', KPI))]
KOSONG_SEL = {K+'NILAI_PULIH_E5', K+'SISA_TAYANG_E5'}      # kosong berarti tanpa uji penurunan nilai / tanpa pola tayang, bukan nol: ISBLANK per sel
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
BULANAN = {K + x for x in ('DETIK_DIPESAN PAKET_DIPESAN TARIF_DETIK HARI_TUTUP_E5 UNIT_TUTUP_E5 TERIMA_MUKA_E5 DEPOSIT_TERIMA_E5 DEPOSIT_KEMBALI_E5 DEPOSIT_POTONG_E5 '
                                'KEWAJIBAN_KONSESI_E5 BAYAR_KONSESI_E5 SISA_MASA_HAK KAP_KONTEN_E5 TAYANG_E5 SISA_TAYANG_E5 NILAI_PULIH_E5 PEL_BARU_E10 CHURN_PCT_E10 ARPU_E10 '
                                'DISKON_PCT_E10 HARGA_USD_E10 JAM_MESIN_PLAN_E10 JAM_SIAR').split()} | {'L1.8.PROMOSI_DASAR', E10+'VOL_DISTRIBUSI', E10+'MENIT_HENTI'}
TOTAL = {K + x: '' for x in ('DETIK_IKLAN_TERSEDIA PAKET_LISENSI_TERSEDIA UNIT_TUTUP_E5 HARI_TUTUP_E5 PUTARAN_IKLAN PUTARAN_LISENSI LUAS_UNIT_E5 TARIF_DETIK TARIF_PAKET MIN_TAGIH_E5 '
                             'MASA_MUKA_E5 HARI_BELUM_TAGIH_E5 SISA_MASA_HAK SISA_BULAN_E5 SISA_TAYANG_E5 NILAI_PULIH_E5 ARPU_E10 PERANGKAT_BARU_E10 BAYAR_PERANGKAT_E10 '
                             'SSP_PERANGKAT_E10 SSP_BERULANG_E10 KOMITMEN_KONTRAK_E10 UMUR_PELANGGAN_E10 BIAYA_AKTIVASI_E10 HARI_MUKA_E10 HARI_BELUM_TAGIH_E10 HARGA_LOKAL_E10 '
                             'HARGA_USD_E10 DIO_PERANGKAT_E10 HARGA_PASANG_E10 UMUR_PERANGKAT_E10 KOMISI_UNIT_E10 TRANSPONDER_DISEWA PAKAI_TRANSPONDER HARGA_BIAYA_E10 '
                             'JAM_ORANG_PLAN_E10 LUAS_PLAN_E10 SELL_THROUGH TAYANG_SESUAI_ORDER CHURN_RATE BIAYA_AKUISISI_PEL POLA_AMORT BIAYA_TRANSMISI_JAM').split()}
TOTAL.update({K + x: 'jumlah' for x in 'DETIK_DIPESAN PAKET_DIPESAN TAYANG_E5 PEL_BARU_E10 JAM_MESIN_PLAN_E10 JAM_SIAR'.split()})
TOTAL.update({i if isinstance(i, str) else i[0]: 'jumlah' for i in FM}); TOTAL.update({i: 'akhir' for i in FS})
FORMAT = {K+'PUTARAN_LISENSI': '0.0000', K+'LUAS_UNIT_E5': '0.00', K+'PAKAI_TRANSPONDER': '0.000000', K+'SISA_MASA_HAK': '0', K+'JAM_SIAR': '#,##0'}
LABEL = {A+'E5_PDPT': 'Pendapatan iklan dan lisensi, stasiun', A+'E5_HPP': 'Beban pokok siaran per unit jual, stasiun', A+'E5_AMORT_HAK': 'Amortisasi hak frekuensi, stasiun',
         A+'E5_BAGI_HASIL': 'Royalti musik dan bagi hasil pemilik hak, stasiun', A+'E10_PDPT': 'Pendapatan TV berbayar dan streaming, platform',
         A+'E10_PASOKAN': 'Biaya pasokan lisensi dari stasiun, platform', E5+'SALDO_HAK': 'Saldo hak frekuensi', E5+'AMORT_HAK': 'Amortisasi hak frekuensi'}
CATATAN = [
 'Data REKAAN. Paket ini TIDAK punya kunci hitung tangan; angka dibuktikan sama dengan mesin hitung sel demi sel dan lolos uji ubah asumsi.',
 'Engine platform (E10, pelanggan berlangganan) belum pernah diuji dengan kunci hitung tangan; susunannya disusun pertama kali untuk paket ini.',
 'Dua engine dalam satu entitas: stasiun siaran (detik iklan dan paket lisensi per waktu) dan platform TV berbayar dan streaming (pelanggan). Satu set laba rugi, neraca, dan arus kas.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Penjualan antar-engine: 25% paket lisensi ditagih stasiun dipasok ke platform streaming; dicatat platform sebagai biaya pasokan dan dieliminasi sekali dari pendapatan dan beban pokok.',
 'Biaya SDM langsung, SDM tidak langsung, staf, dan penyusutan aset siaran lapis umum dibagi ke stasiun dan platform menurut porsi biaya bersama (jumlahnya 100%, cek di sheet Cek).',
 'Hak frekuensi diamortisasi garis lurus atas sisa masa izin; royalti musik dan bagi hasil pemilik hak = persentase pendapatan stasiun; konten diamortisasi menurut pola tayang.',
 'Overhead tetap dibebankan sampai utilisasi normal; sisanya beban kapasitas menganggur (stasiun Februari, platform Maret).',
 'Target stok bulan terakhir memakai pemakaian bulan itu sendiri.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_khusus = dict(BARIS=BARIS, SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(MM.gabung(U, [(E5M, S5, MM.spek(E5M, 'KONSESI', 'KONTEN')), (E10M, S10, MM.spek(E10M))], _khusus, UT=UT))
JUDUL['Konsesi ' + S5] = 'HAK FREKUENSI, ROYALTI, DAN BAGI HASIL (BLOK KONSESI) - ' + S5.upper()


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    MM.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket OPS-69, mesin hitung berdimensi')
