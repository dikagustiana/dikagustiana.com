"""Susunan workbook OPS-74 (perusahaan perangkat lunak rekaan, DUA ENGINE): langganan perangkat lunak, lisensi perpetual dan pemeliharaan
(engine E10, pelanggan berlangganan) dan jasa implementasi dan dukungan berbayar (engine E8, jam tenaga) dalam satu workbook: sheet per engine,
satu set tiga laporan.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e10.py (disusun di OPS-69)
dan susunan_e8.py, dipakai apa adanya; penggabung multi-engine di susunan_multi.py (MULTI-ENGINE.md; baris INTERNAL/HPP_INTERNAL E8 dibuang otomatis,
eliminasi sekali lewat ELIM_PDPT/ELIM_HPP). Skenario: data REKAAN tiga bulan `backtest/OPS-74/masukan` (skenario_ops74/tulis_masukan.py).
Paket ini TIDAK punya kunci hitung tangan, dan engine E10 belum pernah diuji dengan kunci hitung tangan; buktinya Excel lawan mesin dan uji ubah
asumsi (uji_ops74.sh, uji_ubah_ops74.py). Baris AKTUAL lapis khusus dan CEK yang merujuknya tidak ditampilkan (semua bulan BP).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e8 as E8M, susunan_e10 as E10M, susunan_multi as MM
from susunan_umum import A, B, C, R, T
from datetime import date

ENTITAS = 'PERUSAHAAN PERANGKAT LUNAK REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K, E8, E10 = 'L3.OPS74.', 'L2.E8.', 'L2.E10.'
S10, S8 = 'Langganan', 'Implementasi'                # sheet 'Asumsi Langganan', 'Operasi Implementasi', dan seterusnya
A10, A8 = 'Asumsi ' + S10, 'Asumsi ' + S8
k = lambda s: [K + x for x in s.split()]

CEK_L3 = ['CEK_PORSI_BERSAMA', 'CEK_KEPEMILIKAN_KANAL']
NAMA_CEK = {'CEK_PORSI_BERSAMA': 'Cek porsi biaya bersama langganan + implementasi utuh (lapis khusus)',
            'CEK_KEPEMILIKAN_KANAL': 'Cek kanal milik engine lain kosong (lapis khusus)'}
BARIS = {C + 'O74_' + x: R(f'BULAT(ABS({K}{x}))', NAMA_CEK[x], tipe='CEK') for x in CEK_L3}
SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 # langganan (E10)
 (A10, 'PELANGGAN, HARGA PAKET, DAN SLA', '^', k('PEL_BARU_E10 CHURN_PCT_E10 PORSI_AKTIF_BARU_E10 ARPU_E10 DISKON_PCT_E10 MENIT_HENTI_E10 MENIT_TARGET_E10 '
                                                 'TARIF_KREDIT_E10 PORSI_INTERNAL_E10')),
 (A10, 'PEMAKAIAN BERJENJANG DAN KOMPENSASI', '^', k('VOL_PEL_E10 BATAS_BAWAH_E10 BATAS_ATAS_E10 TARIF_JENJANG_E10 KOMPENSASI_UNIT_E10')),
 (A10, 'LISENSI DAN PEMELIHARAAN', '^', k('LIS_BARU_E10 HARGA_LISENSI_E10 PORSI_PEMELIHARAAN_E10')),
 (A10, 'PERANGKAT BUNDEL DAN AKTIVASI', '^', k('PERANGKAT_BARU_E10 PORSI_DIJUAL_E10 BAYAR_PERANGKAT_E10 SSP_PERANGKAT_E10 SSP_BERULANG_E10 KOMITMEN_KONTRAK_E10 '
                                               'UMUR_PELANGGAN_E10 BIAYA_AKTIVASI_E10')),
 (A10, 'PRABAYAR, PENAGIHAN, DAN PUNGUTAN', '^', k('PORSI_PRABAYAR_E10 HARI_MUKA_E10 PORSI_KEDALUWARSA_E10 HARI_BELUM_TAGIH_E10 PUNGUTAN_PCT_E10 '
                                                   'HARI_BAYAR_PUNGUTAN_E10')),
 (A10, 'PENGADAAN PERANGKAT', '^', k('HARGA_LOKAL_E10 HARGA_USD_E10 DIO_PERANGKAT_E10 HARGA_PASANG_E10 UMUR_PERANGKAT_E10')),
 (A10, 'KAPASITAS JARINGAN', '^', k('MUATAN_PEL_E10 PORSI_SEGMEN_E10 KAP_JARINGAN_E10')),
 (A10, 'TENAGA TEKNOLOGI DAN PERANGKAT LUNAK', '^', k('JAM_OPERASI_E10 JAM_FASE_E10 JAM_PRODUKTIF_E10 PORSI_KAPITAL_E10 PORSI_RILIS_E10 UMUR_MANFAAT_E10')),
 (A10, 'KOMISI', '^', k('KOMISI_UNIT_E10 PORSI_PERPANJANG_E10 KOMISI_PERP_UNIT_E10')),
 (A10, 'BIAYA PER PEMAKAIAN, DUKUNGAN, DAN PASOKAN', '^', k('PAKAI_BIAYA_E10 HARGA_BIAYA_E10 TIKET_PER_PEL_E10 BIAYA_TIKET_E10 VOL_DISTRIBUSI_E10 '
                                                            'BIAYA_PASOKAN_UNIT_E10')),
 (A10, 'GARANSI DAN KONTRAK MERUGI', '^', k('GARANSI_PCT_E10 PORSI_SELESAI_GARANSI_E10 BEBAN_RUGI_KONTRAK_E10 PAKAI_RUGI_KONTRAK_E10')),
 (A10, 'POOL BIAYA PLATFORM, BAGIAN DASAR PER BULAN', '^', [K + f'POOL_{x}_DASAR_E10' for x in 'PUSAT_DATA KEAMANAN PEML_PLATFORM ASURANSI'.split()] +
                                                         k('POOL_VAR_PCT_E10 KAP_NORMAL_E10 JAM_ORANG_PLAN_E10 JAM_MESIN_PLAN_E10 LUAS_PLAN_E10')),
 # implementasi (E8)
 (A8, 'TENAGA LANGSUNG PER PERAN', '^', k('PORSI_PERAN_E8 HC_HARIAN_R_E8 JAM_SHIFT_E8 HARI_ABSEN_E8 JAM_LEMBUR_E8')),
 (A8, 'PERALATAN', '^', k('UNIT_ALAT_E8 JAM_OPERASI_ALAT_E8 HENTI_ALAT_PCT_E8 JAM_ALAT_UNIT_E8')),
 (A8, 'PERMINTAAN, TARIF, DAN POTONGAN', '^', k('PERMINTAAN_E8 TOLAK_UNIT_E8 VOL_TAK_TAGIH_E8 HARGA_E8 DISKON_PCT_E8 POTONGAN_SLA_PCT_E8 TAGIH_DINAS_PCT_E8 '
                                                 'PORSI_INTERNAL_E8 BEBAN_JUAL_LAIN_E8')),
 (A8, 'KONTRAK DAN PENAGIHAN', '^', k('HARI_BELUM_TAGIH_E8 UM_KONTRAK_TERIMA_E8')),
 (A8, 'JAM ORANG PER UNIT', '^', k('JAM_UNIT_E8 ULANG_PCT_E8 QC_PCT_E8 TUNGGU_PCT_E8')),
 (A8, 'BAHAN HABIS PAKAI', '^', k('RESEP_E8 SELISIH_PAKAI_E8 HARGA_LOKAL_E8 HARGA_USD_E8 DIO_BAHAN_E8')),
 (A8, 'PERJALANAN DINAS, SUBKONTRAKTOR, DAN BIAYA LAIN', '^', k('DINAS_UNIT_E8 TARIF_DINAS_E8 HARI_UM_DINAS_E8 SUBKON_UNIT_E8 BIAYA_LAIN_E8')),
 (A8, 'ASET PENGEMBANGAN', '^', k('PORSI_KAPITAL_E8 MASA_AMORT_PENGEMBANGAN_E8')),
 (A8, 'POOL BIAYA LAYANAN, BAGIAN DASAR PER BULAN', '^', [K + f'POOL_{x}_DASAR_E8' for x in E8M.POOL_DASAR] + k('POOL_VAR_PCT_E8 KAP_NORMAL_E8 LUAS_JASA_E8')),
 # lapis umum: kurs (perangkat gerbang dan lisensi alat bantu dalam USD)
 ('Asumsi', 'KALENDER DAN INDEKS', None, ['L1.1.KURS']),
 # biaya bersama lapis umum dibagi ke dua engine
 ('Asumsi', 'SDM', None, k('PORSI_BERSAMA_E10 PORSI_BERSAMA_E8')),
 # cek
 ('Cek', MM.BLOK_CEK, None, [K + x for x in CEK_L3]),
 ('Cek', 'HITUNGAN', None, [C + 'O74_' + x for x in CEK_L3]),
]
KPI = k('PDPT_LANGGANAN_TOTAL PDPT_LISENSI_TOTAL PDPT_PEMELIHARAAN_TOTAL PDPT_IMPLEMENTASI_TOTAL KREDIT_SLA_TOTAL') + [B(K+'PDPT_NETO_TOTAL', tebal=1)] + \
      k('HPP_TOTAL MEMO_DI_LUAR_LABA_KOTOR LABA_KOTOR_PEL MARGIN_PEMELIHARAAN') + \
      k('ARR_TOTAL NRR_TOTAL ARR_HILANG NILAI_PERPANJANG UTILISASI_KONSULTAN RASIO_KAPITALISASI TAGIHAN_TOTAL TAGIHAN_TAHUNAN HARI_PIUTANG')
FM = k('BIAYA_HOSTING BIAYA_DUKUNGAN BIAYA_IMPLEMENTASI AMORT_PL_TOTAL RD_BEBAN BEBAN_KOMISI_TOTAL BEBAN_GARANSI_TOTAL')
FS = k('ASET_KONTRAK_TOTAL LIAB_KONTRAK_TOTAL PIUTANG_USAHA CADANGAN_KERUGIAN PL_DALAM_PENGEMBANGAN PL_SIAP_PAKAI ASET_KOMISI_TOTAL PROVISI_RUGI_TOTAL '
       'PROVISI_GARANSI_TOTAL')
JM = 'POS LAPORAN MENURUT LAPIS KHUSUS (MEMO)'
SISIP_BLOK = [('Unit Economics', '^', (JM, FM + FS)), ('Unit Economics', JM, ('INDIKATOR LANGGANAN DAN IMPLEMENTASI (LAPIS KHUSUS)', KPI))]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
HIDUP = {K+'PORSI_INTERNAL_E10', K+'HARGA_LOKAL_E8'}   # kosong di skenario (E10 tidak menjual ke engine lain; lisensi alat bantu dibeli dalam USD)
BULANAN = set(k('KAP_JARINGAN_E10 PEL_BARU_E10 CHURN_PCT_E10 ARPU_E10 DISKON_PCT_E10 LIS_BARU_E10 MENIT_HENTI_E10 HARGA_USD_E10 JAM_FASE_E10 JAM_OPERASI_E10 '
                'PORSI_RILIS_E10 HARGA_BIAYA_E10 VOL_DISTRIBUSI_E10 JAM_MESIN_PLAN_E10 BEBAN_RUGI_KONTRAK_E10 PAKAI_RUGI_KONTRAK_E10 PERMINTAAN_E8 TOLAK_UNIT_E8 '
                'VOL_TAK_TAGIH_E8 UM_KONTRAK_TERIMA_E8 BEBAN_JUAL_LAIN_E8 HARGA_USD_E8 BIAYA_LAIN_E8 PORSI_KAPITAL_E8')) | {'L1.8.PROMOSI_DASAR'}
_kosong = ('MUATAN_PEL_E10 PORSI_SEGMEN_E10 KAP_JARINGAN_E10 ARPU_E10 VOL_PEL_E10 BATAS_BAWAH_E10 BATAS_ATAS_E10 TARIF_JENJANG_E10 KOMPENSASI_UNIT_E10 HARGA_LISENSI_E10 '
           'MENIT_TARGET_E10 TARIF_KREDIT_E10 PERANGKAT_BARU_E10 BAYAR_PERANGKAT_E10 SSP_PERANGKAT_E10 SSP_BERULANG_E10 KOMITMEN_KONTRAK_E10 UMUR_PELANGGAN_E10 '
           'BIAYA_AKTIVASI_E10 HARI_MUKA_E10 HARI_BELUM_TAGIH_E10 HARI_BAYAR_PUNGUTAN_E10 HARGA_LOKAL_E10 HARGA_USD_E10 DIO_PERANGKAT_E10 HARGA_PASANG_E10 '
           'UMUR_PERANGKAT_E10 JAM_PRODUKTIF_E10 UMUR_MANFAAT_E10 KOMISI_UNIT_E10 KOMISI_PERP_UNIT_E10 PAKAI_BIAYA_E10 HARGA_BIAYA_E10 TIKET_PER_PEL_E10 '
           'BIAYA_TIKET_E10 BIAYA_PASOKAN_UNIT_E10 JAM_ORANG_PLAN_E10 LUAS_PLAN_E10 HC_HARIAN_R_E8 JAM_SHIFT_E8 HARI_ABSEN_E8 JAM_LEMBUR_E8 UNIT_ALAT_E8 '
           'JAM_OPERASI_ALAT_E8 JAM_ALAT_UNIT_E8 JAM_UNIT_E8 HARGA_E8 HARI_BELUM_TAGIH_E8 RESEP_E8 HARGA_LOKAL_E8 HARGA_USD_E8 DIO_BAHAN_E8 DINAS_UNIT_E8 '
           'TARIF_DINAS_E8 HARI_UM_DINAS_E8 SUBKON_UNIT_E8 LUAS_JASA_E8 MASA_AMORT_PENGEMBANGAN_E8 '
           'LABA_KOTOR_PEL MARGIN_PEMELIHARAAN NRR_TOTAL UTILISASI_KONSULTAN RASIO_KAPITALISASI HARI_PIUTANG')
TOTAL = {K + x: '' for x in _kosong.split()}
TOTAL.update({K + x: 'jumlah' for x in 'PEL_BARU_E10 LIS_BARU_E10 MENIT_HENTI_E10 JAM_FASE_E10 JAM_OPERASI_E10 VOL_DISTRIBUSI_E10 JAM_MESIN_PLAN_E10 '
                                       'PERMINTAAN_E8 TOLAK_UNIT_E8 VOL_TAK_TAGIH_E8'.split()})
TOTAL.update({i: 'jumlah' for i in FM + k('PDPT_LANGGANAN_TOTAL PDPT_LISENSI_TOTAL PDPT_PEMELIHARAAN_TOTAL PDPT_IMPLEMENTASI_TOTAL KREDIT_SLA_TOTAL PDPT_NETO_TOTAL '
                                          'HPP_TOTAL MEMO_DI_LUAR_LABA_KOTOR ARR_HILANG NILAI_PERPANJANG TAGIHAN_TOTAL TAGIHAN_TAHUNAN')})
TOTAL.update({i: 'akhir' for i in FS + [K+'ARR_TOTAL']})
FORMAT = {K+'MUATAN_PEL_E10': '0.00', K+'PAKAI_BIAYA_E10': '0.00', K+'TIKET_PER_PEL_E10': '0.00', K+'VOL_DISTRIBUSI_E10': '0.0', K+'JAM_UNIT_E8': '0.00',
          K+'JAM_ALAT_UNIT_E8': '0.00', K+'HARI_ABSEN_E8': '0.0', K+'UMUR_PELANGGAN_E10': '0', K+'UMUR_PERANGKAT_E10': '0', K+'UMUR_MANFAAT_E10': '0',
          K+'MASA_AMORT_PENGEMBANGAN_E8': '0', K+'LABA_KOTOR_PEL': '#,##0', K+'HARI_PIUTANG': '0.0'}
LABEL = {A+'E10_PDPT': 'Pendapatan langganan, lisensi, dan pemeliharaan, langganan', A+'E10_PASOKAN': 'Biaya orientasi dari tim implementasi, langganan',
         A+'E8_PDPT': 'Pendapatan jasa implementasi dan dukungan, implementasi', K+'VOL_DISTRIBUSI_E10': 'Paket orientasi dikerjakan tim implementasi (internal)',
         K+'BIAYA_PASOKAN_UNIT_E10': 'Harga transfer per paket orientasi'}
CATATAN = [
 'Data REKAAN. Paket ini TIDAK punya kunci hitung tangan; angka dibuktikan sama dengan mesin hitung sel demi sel dan lolos uji ubah asumsi. Status usulan.',
 'Engine langganan (E10) belum pernah diuji dengan kunci hitung tangan.',
 'Dua engine dalam satu entitas: langganan perangkat lunak, lisensi perpetual, dan pemeliharaan (pelanggan berlangganan) serta jasa implementasi dan dukungan berbayar (jam tenaga). Satu set laba rugi, neraca, dan arus kas.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Penjualan antar-engine: 20% paket implementasi adalah orientasi pelanggan langganan perusahaan yang dikerjakan tim implementasi; dicatat engine langganan sebagai biaya pasokan dan dieliminasi sekali dari pendapatan dan beban pokok.',
 'Biaya SDM langsung, SDM tidak langsung, staf, dan penyusutan aset teknologi lapis umum dibagi 55% langganan dan 45% implementasi (jumlahnya 100%, cek di sheet Cek).',
 'Porsi peran implementasi berjumlah 45% orang langsung (porsi engine implementasi); cek batas operasi "orang langsung tidak habis terbagi ke peran" menunjukkan sisanya, yaitu tenaga teknologi engine langganan.',
 'Biaya pengembangan modul baru dikapitalisasi; riset dan pemeliharaan produk menjadi beban penelitian dan pengembangan; rilis umum Maret.',
 'Overhead tetap dibebankan sampai utilisasi normal; sisanya beban kapasitas menganggur (implementasi Februari, platform Maret sesudah kluster baru siap).',
 'Target stok bulan terakhir memakai pemakaian bulan itu sendiri.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_khusus = dict(BARIS=BARIS, SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, HIDUP=HIDUP, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL,
               LABEL=LABEL)
globals().update(MM.gabung(U, [(E10M, S10, MM.spek(E10M)), (E8M, S8, MM.spek(E8M))], _khusus, UT=UT))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    MM.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket OPS-74, mesin hitung berdimensi')
