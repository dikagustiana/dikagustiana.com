"""Susunan workbook OPS-76 (operator telekomunikasi terpadu rekaan, DUA ENGINE): kapasitas grosir dan menara (engine E5, kapasitas per
satuan waktu: jalur sewa dan hak guna serta slot menara dan serat, dengan blok konsesi untuk hak frekuensi dan pungutan regulator grosir dan
blok sewa untuk sewa menara garis lurus, insentif penyewa, dan menara sebagai properti investasi) dan layanan pelanggan (engine E10, pelanggan
berlangganan: seluler prabayar dan pascabayar, fixed broadband, mitra interkoneksi dan roaming) dalam satu workbook: sheet per engine, satu set
tiga laporan.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e5.py (blok PILIHAN
KONSESI dan SEWA) dan susunan_e10.py, dipakai apa adanya; penggabung multi-engine di susunan_multi.py.
Skenario: data REKAAN tiga bulan `backtest/OPS-76/masukan` (skenario_ops76/tulis_masukan.py). Paket ini TIDAK punya kunci hitung tangan, dan
engine E10 belum pernah diuji dengan kunci hitung tangan; buktinya Excel lawan mesin dan uji ubah asumsi (uji_ops76.sh, uji_ubah_ops76.py).
Baris AKTUAL lapis khusus dan CEK yang merujuknya tidak ditampilkan (semua bulan BP).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e5 as E5M, susunan_e10 as E10M, susunan_multi as MM
from susunan_umum import A, B, C, R, T
from datetime import date

ENTITAS = 'OPERATOR TELEKOMUNIKASI TERPADU REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K, E5, E10 = 'L3.OPS76.', 'L2.E5.', 'L2.E10.'
S5, S10 = 'Grosir', 'Pelanggan'                      # sheet 'Asumsi Grosir', 'Operasi Pelanggan', dan seterusnya
A5, A10 = 'Asumsi ' + S5, 'Asumsi ' + S10

CEK_L3 = ['CEK_PORSI_BERSAMA', 'CEK_KEPEMILIKAN_KANAL']
NAMA_CEK = {'CEK_PORSI_BERSAMA': 'Cek porsi biaya bersama grosir + pelanggan utuh (lapis khusus)',
            'CEK_KEPEMILIKAN_KANAL': 'Cek kanal milik engine lain kosong (lapis khusus)'}
BARIS = {C + 'O76_' + x: R(f'BULAT(ABS({K}{x}))', NAMA_CEK[x], tipe='CEK') for x in CEK_L3}
SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 # kapasitas grosir dan menara (E5)
 (A5, 'KAPASITAS', '^', [K+'KAPASITAS_TERPASANG', K+'SITUS_MENARA', K+'SLOT_PER_SITUS', K+'SLOT_TOTAL', K+'UNIT_TUTUP_E5', K+'HARI_TUTUP_E5', K+'PUTARAN_BULAN',
                         K+'LUAS_UNIT_E5', K+'OKUPANSI_NORMAL_E5']),
 (A5, 'PERMINTAAN DAN TARIF', '^', [K+'KAPASITAS_DIPESAN', K+'PENYEWA_PER_SITUS', K+'PENYEWA_TOTAL', K+'TARIF_KAPASITAS', K+'TARIF_SEWA_MENARA', K+'MIN_TAGIH_E5',
                                    K+'DISKON_PCT_E5', K+'KLAIM_PCT_E5', K+'TARIF_SELISIH_E5']),
 (A5, 'PERMINTAAN DAN TARIF', None, [E5+'PORSI_INTERNAL']),
 (A5, 'PEMBAYARAN DI MUKA, UANG JAMINAN, DAN PENAGIHAN', '^', [K+'TERIMA_MUKA_E5', K+'MASA_MUKA_E5', K+'DEPOSIT_TERIMA_E5', K+'DEPOSIT_KEMBALI_E5', K+'DEPOSIT_POTONG_E5',
                                                              K+'PUNGUT_PCT_E5', K+'HARI_BELUM_TAGIH_E5', K+'INSENTIF_BAYAR_E5', K+'MASA_INSENTIF_E5', K+'CAPEX_PROPERTI_E5',
                                                              K+'BEBAN_JUAL_LAIN_E5']),
 (A5, 'JAM ORANG DAN JAM ALAT', '^', [K+'JAM_ORANG_UNIT_E5', K+'BASIS_UPAH_E5', K+'TARIF_BORONG_E5', K+'JAM_ALAT_UNIT_E5', K+'JAM_ORANG_HARI_E5', K+'HC_HARIAN_E5']),
 (A5, 'BAHAN DAN ENERGI', '^', [K+'RESEP_UNIT_E5', K+'HARGA_LOKAL_E5', K+'HARGA_USD_E5', K+'DIO_BAHAN_E5', K+'ENERGI_UNIT_E5', K+'HARGA_ENERGI_E5']),
 (A5, 'OVERHEAD OPERASI, BAGIAN DASAR PER BULAN', '^', [K + f'POOL_{x}_DASAR_E5' for x in 'LISTRIK AIR PEML_ALAT PEML_BANG KEBERSIHAN MUTU ASURANSI'.split()] + [K+'POOL_VAR_PCT_E5']),
 (A5, 'KONSESI', '^', [K+'MODE_KONSESI_E5', K+'KEWAJIBAN_KONSESI_E5', K+'BAYAR_KONSESI_E5', K+'TARIF_AKRESI_LIAB_E5', K+'SISA_MASA_HAK', K+'SISA_BULAN_E5',
                       K+'PORSI_GARIS_LURUS_FREKUENSI', K+'PORSI_LALIN_FREKUENSI', K+'PORSI_LALIN_PUNGUTAN', K+'PCT_BAGI_E5']),
 # layanan pelanggan (E10)
 (A10, 'PELANGGAN, HARGA PAKET, DAN SLA', '^', [K+'PEL_BARU_E10', K+'CHURN_PCT_E10', K+'PORSI_AKTIF_BARU_E10', K+'ARPU_E10', K+'DISKON_PCT_E10']),
 (A10, 'PEMAKAIAN BERJENJANG DAN KOMPENSASI', '^', [K+'VOL_PEL_E10', K+'BATAS_BAWAH_E10', K+'BATAS_ATAS_E10', K+'TARIF_JENJANG_E10']),
 (A10, 'PERANGKAT BUNDEL DAN AKTIVASI', '^', [K+'PERANGKAT_BARU_E10', K+'PORSI_DIJUAL_E10', K+'BAYAR_PERANGKAT_E10', K+'SSP_PERANGKAT_E10', K+'SSP_BERULANG_E10',
                                            K+'KOMITMEN_KONTRAK_E10', K+'UMUR_PELANGGAN_E10', K+'BIAYA_AKTIVASI_E10']),
 (A10, 'PRABAYAR, PENAGIHAN, DAN PUNGUTAN', '^', [K+'PORSI_PRABAYAR_E10', K+'HARI_MUKA_E10', K+'PORSI_KEDALUWARSA_E10', K+'HARI_BELUM_TAGIH_E10', K+'PUNGUTAN_PCT_E10',
                                                K+'HARI_BAYAR_PUNGUTAN_E10', K+'HARI_TEMPO_DISTRIBUTOR']),
 (A10, 'PENGADAAN PERANGKAT', '^', [K+'HARGA_LOKAL_E10', K+'HARGA_USD_E10', K+'DIO_PERANGKAT_E10', K+'HARGA_PASANG_E10', K+'UMUR_PERANGKAT_E10']),
 (A10, 'KAPASITAS JARINGAN', '^', [K+'MUATAN_PEL_E10', K+'PORSI_SEGMEN_E10', K+'KAP_JARINGAN_E10']),
 (A10, 'KOMISI', '^', [K+'KOMISI_UNIT_E10']),
 (A10, 'BIAYA PER PEMAKAIAN, DUKUNGAN, DAN PASOKAN', '^', [K+'MENIT_KELUAR_MITRA', K+'LEBAR_PITA', K+'PORSI_PITA', K+'PAKAI_FREKUENSI', K+'SITUS_DISEWA', K+'KWH_SITUS',
                                                         K+'PORSI_SITUS', K+'PAKAI_SEWA', K+'PAKAI_LISTRIK', K+'HARGA_BIAYA_E10']),
 (A10, 'POOL BIAYA PLATFORM, BAGIAN DASAR PER BULAN', '^', [K + f'POOL_{x}_DASAR_E10' for x in 'PUSAT_DATA KEAMANAN PEML_PLATFORM ASURANSI'.split()] +
                                                         [K+'POOL_VAR_PCT_E10', K+'KAP_NORMAL_E10', K+'JAM_ORANG_PLAN_E10', K+'JAM_MESIN_PLAN_E10', K+'LUAS_PLAN_E10']),
 # lapis umum: nilai buku aset (pos aset tetap jaringan lapis khusus) dan kurs
 ('Aset dan Utang', 'ASET TETAP', 'L1.11.AKUM', ['L1.11.NILAI_BUKU']),
 # lapis umum: kurs (perangkat genggam, modem, dan suku cadang dalam USD)
 ('Asumsi', 'KALENDER DAN INDEKS', None, ['L1.1.KURS']),
 # biaya bersama lapis umum dibagi ke dua engine
 ('Asumsi', 'SDM', None, [K+'PORSI_BERSAMA_E5', K+'PORSI_BERSAMA_E10']),
 # cek
 ('Cek', MM.BLOK_CEK, None, [K + x for x in CEK_L3]),
 ('Cek', 'HITUNGAN', None, [C + 'O76_' + x for x in CEK_L3]),
]
KPI = [K+'PDPT_NETO_TOTAL', K+'HPP_TOTAL', B(K+'LABA_KOTOR', tebal=1), K+'DI_LUAR_HPP', K+'PELANGGAN_AKTIF', K+'ARPU_RATA', K+'PAKAI_PER_PEL', K+'TARIF_PAKAI_RATA']
FM = [K+'F_PDPT_PRABAYAR', K+'F_PDPT_PASCA_FIX', K+'F_PDPT_INTERKONEKSI', K+'F_PDPT_KAPASITAS', K+'F_PDPT_MENARA', K+'F_PDPT_PERANGKAT', K+'F_KOMISI_DISTRIBUTOR',
      K+'F_BEBAN_FREKUENSI', K+'F_BEBAN_SEWA_SITUS', K+'F_BEBAN_INTERKONEKSI', K+'F_BEBAN_LISTRIK', K+'F_BEBAN_PERAWATAN', K+'F_PENYUSUTAN', K+'F_HPP_PERANGKAT',
      K+'F_AMORT_KOMISI', K+'F_PUNGUTAN']
FS = [K+'F_PIUTANG_PASCA', K+'F_PIUTANG_DISTRIBUTOR', K+'F_CKPN', K+'F_PIUTANG_IC', K+'F_ASET_KONTRAK', K+'F_ASET_KOMISI', K+'F_PERS_PERANGKAT', K+'F_ASET_SPEKTRUM',
      K+'F_ADP', K+'F_ASET_JARINGAN', K+'F_ROU', K+'F_MUKA_KONTRAK', K+'F_MUKA_PRABAYAR', K+'F_UTANG_IC', K+'F_UTANG_PUNGUTAN', K+'F_LIAB_SEWA', K+'F_PROVISI_BONGKAR']
JM = 'POS LAPORAN MENURUT LAPIS KHUSUS (MEMO)'
SISIP_BLOK = [('Unit Economics', '^', (JM, FM + FS)), ('Unit Economics', JM, ('INDIKATOR TELEKOMUNIKASI (LAPIS KHUSUS)', KPI))]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
BULANAN = {K + x for x in ('KAPASITAS_DIPESAN SITUS_MENARA PENYEWA_PER_SITUS HARI_TUTUP_E5 UNIT_TUTUP_E5 TERIMA_MUKA_E5 DEPOSIT_TERIMA_E5 DEPOSIT_KEMBALI_E5 '
                                'DEPOSIT_POTONG_E5 INSENTIF_BAYAR_E5 CAPEX_PROPERTI_E5 BEBAN_JUAL_LAIN_E5 HARGA_USD_E5 KEWAJIBAN_KONSESI_E5 BAYAR_KONSESI_E5 '
                                'SISA_MASA_HAK PEL_BARU_E10 CHURN_PCT_E10 ARPU_E10 VOL_PEL_E10 DISKON_PCT_E10 HARGA_USD_E10 KWH_SITUS KAP_JARINGAN_E10 '
                                'JAM_MESIN_PLAN_E10').split()} | {'L1.8.PROMOSI_DASAR', E10+'VOL_DISTRIBUSI', E10+'MENIT_HENTI'}
TOTAL = {K + x: '' for x in ('KAPASITAS_TERPASANG SITUS_MENARA SLOT_PER_SITUS SLOT_TOTAL UNIT_TUTUP_E5 HARI_TUTUP_E5 PUTARAN_BULAN LUAS_UNIT_E5 PENYEWA_PER_SITUS '
                             'TARIF_KAPASITAS TARIF_SEWA_MENARA MIN_TAGIH_E5 TARIF_SELISIH_E5 MASA_MUKA_E5 HARI_BELUM_TAGIH_E5 MASA_INSENTIF_E5 JAM_ORANG_UNIT_E5 '
                             'TARIF_BORONG_E5 JAM_ALAT_UNIT_E5 JAM_ORANG_HARI_E5 HC_HARIAN_E5 RESEP_UNIT_E5 HARGA_LOKAL_E5 HARGA_USD_E5 DIO_BAHAN_E5 ENERGI_UNIT_E5 '
                             'HARGA_ENERGI_E5 SISA_MASA_HAK SISA_BULAN_E5 ARPU_E10 VOL_PEL_E10 BATAS_BAWAH_E10 BATAS_ATAS_E10 TARIF_JENJANG_E10 PERANGKAT_BARU_E10 '
                             'BAYAR_PERANGKAT_E10 SSP_PERANGKAT_E10 SSP_BERULANG_E10 KOMITMEN_KONTRAK_E10 UMUR_PELANGGAN_E10 BIAYA_AKTIVASI_E10 HARI_MUKA_E10 '
                             'HARI_BELUM_TAGIH_E10 HARI_BAYAR_PUNGUTAN_E10 HARI_TEMPO_DISTRIBUTOR HARGA_LOKAL_E10 HARGA_USD_E10 DIO_PERANGKAT_E10 HARGA_PASANG_E10 '
                             'UMUR_PERANGKAT_E10 MUATAN_PEL_E10 KAP_JARINGAN_E10 KOMISI_UNIT_E10 MENIT_KELUAR_MITRA LEBAR_PITA PAKAI_FREKUENSI SITUS_DISEWA PAKAI_SEWA '
                             'PAKAI_LISTRIK HARGA_BIAYA_E10 JAM_ORANG_PLAN_E10 LUAS_PLAN_E10 PELANGGAN_AKTIF ARPU_RATA PAKAI_PER_PEL TARIF_PAKAI_RATA').split()}
TOTAL.update({K + x: 'jumlah' for x in 'KAPASITAS_DIPESAN PENYEWA_TOTAL PEL_BARU_E10 KWH_SITUS JAM_MESIN_PLAN_E10'.split()})
TOTAL.update({i if isinstance(i, str) else i[0]: 'jumlah' for i in FM}); TOTAL.update({i: 'akhir' for i in FS})
FORMAT = {K+'PUTARAN_BULAN': '0.0000', K+'PENYEWA_PER_SITUS': '0.00', K+'LUAS_UNIT_E5': '0.00', K+'PAKAI_FREKUENSI': '0.000000', K+'PAKAI_SEWA': '0.000000',
          K+'PAKAI_LISTRIK': '0.00', K+'SISA_MASA_HAK': '0', K+'PAKAI_PER_PEL': '#,##0.00'}
LABEL = {A+'E5_PDPT': 'Pendapatan jalur sewa dan sewa menara, grosir', A+'E5_HPP': 'Beban pokok per unit kapasitas, grosir',
         A+'E5_AMORT_HAK': 'Amortisasi hak frekuensi, grosir', A+'E5_BAGI_HASIL': 'Pungutan regulator atas pendapatan grosir',
         A+'E10_PDPT': 'Pendapatan seluler, fixed broadband, dan interkoneksi, pelanggan', A+'E10_PASOKAN': 'Biaya backhaul dari grosir, pelanggan',
         E5+'SALDO_HAK': 'Saldo hak frekuensi', E5+'AMORT_HAK': 'Amortisasi hak frekuensi'}
CATATAN = [
 'Data REKAAN. Paket ini TIDAK punya kunci hitung tangan; angka dibuktikan sama dengan mesin hitung sel demi sel dan lolos uji ubah asumsi.',
 'Engine pelanggan (E10) belum pernah diuji dengan kunci hitung tangan.',
 'Dua engine dalam satu entitas: grosir dan menara (jalur sewa dan slot menara per bulan) dan layanan pelanggan (seluler, fixed broadband, interkoneksi). Satu set laba rugi, neraca, dan arus kas.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Penjualan antar-engine: 30% jalur sewa ditagih kanal grosir dipakai jaringan ritel sendiri sebagai backhaul; dicatat engine pelanggan sebagai biaya pasokan dan dieliminasi sekali dari pendapatan dan beban pokok.',
 'Biaya SDM langsung, SDM tidak langsung, staf, dan penyusutan jaringan lapis umum dibagi ke grosir dan pelanggan menurut porsi biaya bersama (jumlahnya 100%, cek di sheet Cek).',
 'Pita frekuensi, situs disewa, dan listrik situs dibagi ke paket pelanggan menurut porsi lapis khusus; sisa pita dipakai layanan grosir.',
 'Hak frekuensi diamortisasi garis lurus atas sisa masa izin; pungutan regulator grosir = persentase pendapatan grosir; sewa menara diakui garis lurus; menara disewakan dicatat sebagai properti investasi.',
 'Overhead tetap dibebankan sampai utilisasi normal; sisanya beban kapasitas menganggur (grosir Februari, pelanggan Maret).',
 'Target stok bulan terakhir memakai pemakaian bulan itu sendiri.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_khusus = dict(BARIS=BARIS, SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(MM.gabung(U, [(E5M, S5, MM.spek(E5M, 'KONSESI', 'SEWA')), (E10M, S10, MM.spek(E10M))], _khusus, UT=UT))
JUDUL['Konsesi ' + S5] = 'HAK FREKUENSI DAN PUNGUTAN REGULATOR (BLOK KONSESI) - ' + S5.upper()
# Blok KONSESI dan SEWA dipakai bersama: cek hak dan properti digabung di susunan_multi.spek (susunan_e5.konsesi_sewa), bukan di sini.


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    MM.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket OPS-76, mesin hitung berdimensi')
