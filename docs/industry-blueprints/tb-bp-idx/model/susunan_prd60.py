"""Susunan workbook PRD-60 (industri dirgantara dan pertahanan rekaan: kontrak produksi serial, kontrak sistem pertahanan, kontrak purna jual
dan perawatan, pendapatan diakui sepanjang waktu): lapis khusus dan skenario, di atas lapis umum dan engine E7.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e7.py
(dengan blok pilihan biaya pengembangan TAMBAH_KEMBANG dan KEMBANG). Skenario: data rekaan tiga bulan `backtest/PRD-60/masukan`,
TANPA kunci hitung tangan; buktinya Excel lawan mesin dan uji ubah asumsi.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e7 as E7, susunan_multi as MM
from susunan_umum import A, B, R, T, SW
from datetime import date

ENTITAS = 'INDUSTRI DIRGANTARA DAN PERTAHANAN REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.PRD60.'
E = 'L2.E7.'

SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'KALENDER DAN INDEKS', None, ['L1.1.KURS']),
 ('Asumsi', 'KONTRAK DAN ANGGARAN', '^', [K+'BULAN_TTD', K+'BULAN_SERAH', K+'HARGA_NOMINAL', K+'HARI_TERLAMBAT', K+'TARIF_DENDA_HARI', K+'BATAS_DENDA', K+'VOL_ITEM',
                                          K+'KOEF_BAHAN', K+'HARGA_ANGGARAN_BAHAN', K+'JAM_ANGGARAN_UNIT', K+'ALAT_ANGGARAN_UNIT', K+'OVERHEAD_ANGGARAN']),
 ('Asumsi', 'PROGRES DAN PERUBAHAN PEKERJAAN', '^', [K+'KURVA_PENYELESAIAN', K+'OVERRUN_KONTRAK']),
 ('Asumsi', 'TERMIN, UANG MUKA, RETENSI, DAN PEMELIHARAAN', '^', [K+'TERMIN_KONTRAK', K+'UM_KONTRAK', K+'RETENSI_KONTRAK', K+'GARANSI_KONTRAK', K+'BIAYA_PERBAIKAN_GARANSI']),
 ('Asumsi', 'MATERIAL', '^', [K+'HARGA_LOKAL_M', K+'HARGA_USD_M', K+'KURS_CATAT', K+'SELISIH_PAKAI_M', K+'DIO_BAHAN_M', K+'USANG_BAHAN_M']),
 ('Asumsi', 'SUMBER DAYA, SUBKON, DAN SEWA ALAT', '^', [K+'UNIT_ALAT', K+'SHIFT_ALAT', K+'JAM_SHIFT_ALAT', K+'HENTI_ALAT', K+'JAM_ALAT_ITEM', K+'PORSI_SEWA_ALAT',
                                                        K+'TARIF_SEWA_ALAT', K+'PORSI_SUBKON_RI', K+'HARGA_SUBKON_RI']),
 ('Asumsi', 'TENAGA KERJA LAPANGAN', '^', [K+'JAM_ORANG_HARI', K+'JAM_ORANG_ITEM']),
 ('Asumsi', 'POOL BIAYA LAPANGAN, BAGIAN DASAR PER BULAN', '^', [K + x for x in 'KANTOR_LAP UTIL_LAP PEML_ALAT KESELAMATAN ASURANSI_PROGRAM PENGAMANAN UJI_MUTU '
                                                                              'KAP_NORMAL_PABRIK PORSI_KAPITAL_PENG MASA_AMORT_PENG'.split()]),
 ('Kontrak', 'ANGGARAN BIAYA (RAP) DAN NILAI KONTRAK', '^', [K+'DENDA_ESTIMASI', B(K+'HARGA_KONTRAK_NETO', tebal=1)]),
]
SISIP_BLOK = [
 ('Unit Economics', 'PER PROYEK', ('MEMO KONTRAK', [K+'PDPT_KONTRAK_MEMO', K+'MARGIN_KONTRAK_MEMO', K+'MARGIN_MRO_MEMO', K+'POC_MEMO', K+'EAC_MEMO', K+'COGS_MEMO',
                                                    K+'BAHAN_KONTRAK_MEMO', K+'SUBKON_MEMO', K+'REKAYASA_MEMO', K+'JAM_ORANG_MEMO', K+'TARIF_JAM_MEMO', K+'WC_KONTRAK_MEMO',
                                                    K+'KURS_BEDA_MEMO'])),
 ('Unit Economics', 'MEMO KONTRAK', ('PETA POS LAPORAN', [K + f'FSLI_{n}' for n in range(1, 22)])),
]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = set()
SARING = {}
TANGGAL = {K+'BULAN_TTD', K+'BULAN_SERAH'}
BULANAN = {'L1.1.KURS', K+'HARI_TERLAMBAT', K+'TERMIN_KONTRAK', K+'BIAYA_PERBAIKAN_GARANSI', K+'KURVA_PENYELESAIAN', K+'HARGA_LOKAL_M', K+'HARGA_USD_M'}
_tarif = 'TARIF_JAM_MEMO POC_MEMO EAC_MEMO WC_KONTRAK_MEMO FSLI_3 FSLI_4 FSLI_5 FSLI_6 FSLI_8 FSLI_9 FSLI_10 FSLI_13 FSLI_14 FSLI_15 FSLI_20 DENDA_ESTIMASI ' \
         'HARGA_KONTRAK_NETO'.split()
TOTAL = {K + x: '' for x in _tarif}
TOTAL.update({K + x: 'jumlah' for x in 'HARI_TERLAMBAT BIAYA_PERBAIKAN_GARANSI'.split()})
FORMAT = {K+'KOEF_BAHAN': '0.0000', K+'VOL_ITEM': '#,##0.00', K+'JAM_ALAT_ITEM': '0.00', K+'JAM_ORANG_ITEM': '0.00', K+'HARI_TERLAMBAT': '0', K+'TARIF_DENDA_HARI': '0.00%',
          K+'MASA_AMORT_PENG': '0', K+'POC_MEMO': '0.0%', K+'JAM_ORANG_MEMO': '#,##0.0', K+'HARGA_USD_M': '#,##0', 'L1.1.KURS': '#,##0', K+'KURS_CATAT': '#,##0'}
LABEL = {}
CATATAN = [
 'Data rekaan. Paket ini TIDAK punya kunci hitung tangan: buktinya workbook sama dengan mesin hitung sel demi sel, dan uji ubah asumsi.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Kelompok pelanggan per kontrak (pemerintah atau komersial dan ekspor) dan basis upah per item diisi di daftar anggota dan isian teks, bukan di lembar ini.',
 'Harga kontrak neto = harga nominal dikurangi estimasi denda keterlambatan (imbalan variabel); menjadi nilai kontrak awal engine. '
 'Perubahan estimasi hari terlambat mengoreksi pendapatan kumulatif.',
 'Pendapatan diakui menurut persentase penyelesaian: biaya kontrak kumulatif dibagi estimasi biaya sampai selesai, paling tinggi 1.',
 'Elektronik dan avionik dibeli dalam USD dan dikonversi dengan kurs bulan itu. Selisih terhadap kurs catat hanya memo.',
 'Sebagian biaya SDM tidak langsung dan staf dikapitalisasi sebagai aset pengembangan produk dan diamortisasi garis lurus di luar beban pokok.',
 'Pendapatan pihak berelasi tidak dipisah: porsi internal engine berarti penjualan antar-engine yang dieliminasi, bukan penjualan ke pihak berelasi.',
 'Pembanding aktual (buku besar, hitung fisik) tidak ditampilkan karena semua bulan berstatus BP.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_rangka = dict(zip(('BARIS', 'BLOK'), UT.lengkapi(*U.rangka(E7.PENDAPATAN, E7.BEBAN_POKOK, E7.PERSEDIAAN, E7.BEBAN_JUAL_LAIN), **E7.TAMBAH_KEMBANG)))
_rangka['BARIS'][A+'PDPT'] = dict(_rangka['BARIS'][A+'PDPT'], label_id='Pendapatan kontrak')
_khusus = dict(SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, LEBUR=LEBUR, SARING=SARING, TANGGAL=TANGGAL, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL,
               LABEL=LABEL)
globals().update(U.gabung(U, _rangka, UT, E7, E7.KEMBANG, _khusus))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    MM.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])  # cek 'tetap' ikut Jumlah cek (Fase 7 paket 7)
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket PRD-60, mesin hitung berdimensi')
