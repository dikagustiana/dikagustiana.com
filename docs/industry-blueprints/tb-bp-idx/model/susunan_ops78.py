"""Susunan workbook OPS-78 (utilitas gas dan air terpadu rekaan, DUA ENGINE): instalasi pengolahan, transmisi, dan terminal (engine E3,
konversi rendemen, dengan blok ASET_LAIN untuk retribusi air baku, aset jaringan kelolaan engine, dan provisi pembongkaran) dan jaringan ritel
gas dan air (engine E10, pelanggan berlangganan) dalam satu workbook: sheet per engine, satu set tiga laporan.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e3.py (blok PILIHAN
ASET_LAIN) dan susunan_e10.py (disusun OPS-69), dipakai apa adanya; penggabung multi-engine di susunan_multi.py.
Skenario: data REKAAN tiga bulan `backtest/OPS-78/masukan` (skenario_ops78/tulis_masukan.py). Paket ini TIDAK punya kunci hitung tangan, dan
engine E10 belum pernah diuji dengan kunci hitung tangan; buktinya Excel lawan mesin dan uji ubah asumsi (uji_ops78.sh, uji_ubah_ops78.py).
Baris AKTUAL lapis khusus dan CEK yang merujuknya tidak ditampilkan (semua bulan BP).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e3 as E3M, susunan_e10 as E10M, susunan_multi as MM
from susunan_umum import A, B, C, R, T
from datetime import date

ENTITAS = 'UTILITAS GAS DAN AIR TERPADU REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K, E3, E10 = 'L3.OPS78.', 'L2.E3.', 'L2.E10.'
S3, S10 = 'Instalasi', 'Ritel'                      # sheet 'Asumsi Instalasi', 'Operasi Ritel', dan seterusnya
A3, A10 = 'Asumsi ' + S3, 'Asumsi ' + S10

CEK_L3 = ['CEK_PORSI_BERSAMA', 'CEK_KEPEMILIKAN_KANAL', 'CEK_VOL_ENGINE']
NAMA_CEK = {'CEK_PORSI_BERSAMA': 'Cek porsi biaya bersama instalasi + ritel utuh (lapis khusus)',
            'CEK_KEPEMILIKAN_KANAL': 'Cek kanal milik engine lain kosong (lapis khusus)',
            'CEK_VOL_ENGINE': 'Cek pasok instalasi = volume masuk jaringan ritel (lapis khusus)'}
SATUAN_CEK = {'CEK_VOL_ENGINE': 'm3'}
BARIS = {C + 'O78_' + x: R(f'BULAT(ABS({K}{x}))', NAMA_CEK[x], tipe='CEK', **({'satuan': SATUAN_CEK[x]} if x in SATUAN_CEK else {})) for x in CEK_L3}
SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 # instalasi pengolahan, transmisi, terminal (E3)
 (A3, 'PENJUALAN', '^', [K+'PASOK_RITEL_GAS', K+'PASOK_RITEL_AIR', K+'HARGA_TRANSFER_GAS', K+'HARGA_TRANSFER_AIR', K+'PORSI_INTERNAL_RITEL', K+'VOL_TRANSMISI',
                         K+'TARIF_TRANSMISI', K+'VOL_TERMINAL', K+'TARIF_TERMINAL', K+'DISKON_PCT_E3', K+'KLAIM_PCT_E3', K+'RETUR_PCT_E3']),
 (A3, 'KAPASITAS DAN JAM', '^', [K+'LINI_E3', K+'SHIFT_E3', K+'JAM_SHIFT_E3', K+'HENTI_PCT_E3', K+'KAP_JAM_E3', K+'KAP_NORMAL_E3', K+'JAM_MESIN_UNIT_E3',
                                 K+'ORANG_PER_LINI_E3', K+'HC_HARIAN_E3', K+'JAM_ORANG_UNIT_E3', K+'LUAS_PRODUK_E3', K+'BASIS_UPAH_E3', K+'TARIF_BORONG_E3']),
 (A3, 'RENDEMEN DAN PRODUK IKUTAN', '^', [K+'REND_PCT_E3']),
 (A3, 'PEMAKAIAN BAHAN DAN ENERGI', '^', [K+'RESEP_MASUK_E3', K+'RESEP_KELUAR_E3', K+'REWORK_PCT_E3', K+'SELISIH_PAKAI_E3', K+'ENERGI_UNIT_E3']),
 (A3, 'HARGA BAHAN DAN ENERGI', '^', [K+'HARGA_LOKAL_E3', K+'HARGA_USD_E3', K+'REFAKSI_PCT_E3', K+'HARGA_ENERGI_E3', K+'VOL_MIN_KONTRAK', K+'PORSI_TEBUS']),
 (A3, 'STOK', '^', [K+'DIO_BAHAN_E3', K+'HARI_WIP_E3', K+'DIO_JADI_E3', K+'PENGHAPUSAN_PCT_E3', K+'CAD_NRV_UNIT_E3']),
 (A3, 'OVERHEAD PABRIK, BAGIAN DASAR PER BULAN', '^', [K + f'POOL_{x}_DASAR_E3' for x in 'LISTRIK AIR PEML_MESIN PEML_BANG RT_PABRIK MUTU ASURANSI_PABRIK'.split()] +
                                                     [K+'POOL_VAR_PCT_E3']),
 ('Produksi ' + S3, 'ROYALTI, ASET KELOLAAN ENGINE, DAN PROVISI', '^', [K+'TARIF_RETRIBUSI', K+'RETRIBUSI_AIR', K+'HARI_BAYAR_ROYALTI_E3', K+'CAPEX_ASET_LAIN_E3',
                                                                       K+'DEPLESI_ASET_LAIN_E3', K+'BEBAN_PROVISI_E3', K+'AKRESI_LAIN_E3', K+'REALISASI_PROVISI_E3']),
 # jaringan ritel gas dan air (E10)
 (A10, 'PELANGGAN, HARGA PAKET, DAN SLA', '^', [K+'PEL_BARU_E10', K+'CHURN_PCT_E10', K+'PORSI_AKTIF_BARU_E10', K+'ARPU_E10', K+'DISKON_PCT_E10']),
 (A10, 'PEMAKAIAN BERJENJANG DAN KOMPENSASI', '^', [K+'VOL_PEL_E10', K+'BATAS_BAWAH_E10', K+'BATAS_ATAS_E10', K+'TARIF_JENJANG_E10', K+'KOMPENSASI_UNIT_E10']),
 (A10, 'PERANGKAT BUNDEL DAN AKTIVASI', '^', [K+'PERANGKAT_BARU_E10', K+'PORSI_DIJUAL_E10', K+'UMUR_PELANGGAN_E10', K+'BIAYA_AKTIVASI_E10']),
 (A10, 'PRABAYAR, PENAGIHAN, DAN PUNGUTAN', '^', [K+'PORSI_PRABAYAR_E10', K+'HARI_MUKA_E10', K+'PORSI_KEDALUWARSA_E10', K+'HARI_BELUM_TAGIH_E10']),
 (A10, 'PENGADAAN PERANGKAT', '^', [K+'HARGA_LOKAL_E10', K+'HARGA_USD_E10', K+'DIO_PERANGKAT_E10', K+'HARGA_PASANG_E10', K+'UMUR_PERANGKAT_E10']),
 (A10, 'KAPASITAS JARINGAN', '^', [K+'MUATAN_PEL_E10', K+'PORSI_SEGMEN_E10', K+'KAP_JARINGAN_E10']),
 (A10, 'BIAYA PER PEMAKAIAN, DUKUNGAN, DAN PASOKAN', '^', [K+'PAKAI_BIAYA_E10', K+'HARGA_BIAYA_E10', K+'VOL_DISTRIBUSI_E10', K+'BIAYA_PASOKAN_RITEL']),
 (A10, 'POOL BIAYA PLATFORM, BAGIAN DASAR PER BULAN', '^', [K + f'POOL_{x}_DASAR_E10' for x in 'PUSAT_DATA KEAMANAN PEML_PLATFORM ASURANSI'.split()] +
                                                         [K+'POOL_VAR_PCT_E10', K+'KAP_NORMAL_E10', K+'JAM_ORANG_PLAN_E10', K+'JAM_MESIN_PLAN_E10', K+'LUAS_PLAN_E10']),
 # lapis umum: kurs (harga gas pemasok dan meter dalam USD)
 ('Asumsi', 'KALENDER DAN INDEKS', None, ['L1.1.KURS']),
 # nilai buku aset tetap lapis umum (dipakai pos memo F_ASET_JARINGAN)
 ('Aset dan Utang', 'ASET TETAP', 'L1.11.AKUM', ['L1.11.NILAI_BUKU']),
 # biaya bersama lapis umum dibagi ke dua engine
 ('Asumsi', 'SDM', None, [K+'PORSI_BERSAMA_E3', K+'PORSI_BERSAMA_E10']),
 # cek
 ('Cek', MM.BLOK_CEK, None, [K + x for x in CEK_L3]),
 ('Cek', 'HITUNGAN', None, [C + 'O78_' + x for x in CEK_L3]),
]
KPI = [K+'VOL_TERJUAL', K+'VOL_PER_PEL', K+'TARIF_RATA', K+'ABONEMEN_UNIT', K+'PORSI_BLOK_ATAS', K+'BIAYA_UNIT', B(K+'LABA_KOTOR_UNIT', tebal=1), K+'PEML_UNIT',
       K+'PENY_UNIT', K+'RETRIBUSI_UNIT', K+'BIAYA_SAMBUNG_UNIT', K+'HARI_TAGIH', K+'KEHILANGAN_PCT', K+'REND_TOTAL', K+'BIAYA_OLAH_UNIT', K+'UTIL_INSTALASI',
       K+'PDPT_TRANSMISI_UNIT', K+'UTIL_TRANSMISI', K+'BIAYA_TRANSMISI_UNIT']
TOP = [K+'KURANG_TOP', K+'KURANG_TOP_RP', K+'TOP_UNIT', K+'ASET_TOP', K+'BEBAN_TOP', K+'SAMBUNG_TAK_TERTAGIH']
FM = [K+'F_PDPT_GAS', K+'F_PDPT_AIR', K+'F_PDPT_SAMBUNG', K+'F_TRANSMISI', K+'F_TERMINAL', K+'F_BEBAN_PASOKAN', K+'F_KIMIA_ENERGI', K+'F_PEML_JARINGAN',
      K+'F_PENY_JARINGAN', K+'F_BIAYA_TRANSMISI', K+'F_KOMPENSASI', K+'F_CKPN']
FS = [K+'F_KAS_PELANGGAN', K+'F_PIUTANG', K+'F_BELUM_TAGIH', K+'F_PERS', K+'F_ASET_JARINGAN', K+'F_ADP', K+'F_MUKA_SAMBUNG', K+'F_JAMINAN', K+'F_PROVISI']
JM = 'POS LAPORAN MENURUT LAPIS KHUSUS (MEMO)'
JT = 'AMBIL-ATAU-BAYAR DAN SAMBUNG BARU (MEMO, BELUM DIBUKUKAN)'
SISIP_BLOK = [('Unit Economics', '^', (JM, FM + FS)), ('Unit Economics', JM, (JT, TOP)),
              ('Unit Economics', JT, ('INDIKATOR GAS DAN AIR (LAPIS KHUSUS)', KPI))]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
BULANAN = {K + x for x in ('PASOK_RITEL_GAS PASOK_RITEL_AIR VOL_TRANSMISI VOL_TERMINAL CAPEX_ASET_LAIN_E3 BEBAN_PROVISI_E3 REALISASI_PROVISI_E3 PEL_BARU_E10 ARPU_E10 '
                                'VOL_PEL_E10 HARGA_LOKAL_E10 KAP_JARINGAN_E10 VOL_DISTRIBUSI_E10').split()} | {'L1.8.PROMOSI_DASAR', E10+'MENIT_HENTI'}
TOTAL = {K + x: '' for x in ('HARGA_TRANSFER_GAS HARGA_TRANSFER_AIR PORSI_INTERNAL_RITEL TARIF_TRANSMISI TARIF_TERMINAL LINI_E3 SHIFT_E3 JAM_SHIFT_E3 KAP_JAM_E3 '
                             'ORANG_PER_LINI_E3 HC_HARIAN_E3 LUAS_PRODUK_E3 HARGA_LOKAL_E3 HARGA_USD_E3 DIO_BAHAN_E3 HARI_WIP_E3 DIO_JADI_E3 CAD_NRV_UNIT_E3 '
                             'TARIF_RETRIBUSI HARI_BAYAR_ROYALTI_E3 VOL_MIN_KONTRAK ARPU_E10 VOL_PEL_E10 BATAS_BAWAH_E10 BATAS_ATAS_E10 TARIF_JENJANG_E10 '
                             'KOMPENSASI_UNIT_E10 PERANGKAT_BARU_E10 UMUR_PELANGGAN_E10 BIAYA_AKTIVASI_E10 HARI_MUKA_E10 HARI_BELUM_TAGIH_E10 HARGA_LOKAL_E10 '
                             'HARGA_USD_E10 DIO_PERANGKAT_E10 HARGA_PASANG_E10 UMUR_PERANGKAT_E10 MUATAN_PEL_E10 KAP_JARINGAN_E10 PAKAI_BIAYA_E10 HARGA_BIAYA_E10 '
                             'BIAYA_PASOKAN_RITEL JAM_ORANG_PLAN_E10 JAM_MESIN_PLAN_E10 LUAS_PLAN_E10 VOL_PER_PEL TARIF_RATA ABONEMEN_UNIT PORSI_BLOK_ATAS '
                             'BIAYA_UNIT LABA_KOTOR_UNIT PEML_UNIT PENY_UNIT RETRIBUSI_UNIT BIAYA_SAMBUNG_UNIT HARI_TAGIH KEHILANGAN_PCT REND_TOTAL '
                             'BIAYA_OLAH_UNIT UTIL_INSTALASI PDPT_TRANSMISI_UNIT UTIL_TRANSMISI BIAYA_TRANSMISI_UNIT TOP_UNIT').split()}
TOTAL.update({K + x: 'jumlah' for x in 'PASOK_RITEL_GAS PASOK_RITEL_AIR VOL_TRANSMISI VOL_TERMINAL PEL_BARU_E10 VOL_DISTRIBUSI_E10 VOL_TERJUAL KURANG_TOP'.split()})
TOTAL.update({i: 'jumlah' for i in FM + [K+'KURANG_TOP_RP', K+'BEBAN_TOP', K+'SAMBUNG_TAK_TERTAGIH']}); TOTAL.update({i: 'akhir' for i in FS + [K+'ASET_TOP']})
FORMAT = {K+'JAM_MESIN_UNIT_E3': '0.000000', K+'JAM_ORANG_UNIT_E3': '0.000000', K+'RESEP_MASUK_E3': '0.0000', K+'RESEP_KELUAR_E3': '0.0000', K+'ENERGI_UNIT_E3': '0.0000',
          K+'REND_PCT_E3': '0.0%', K+'HARGA_USD_E3': '0.000', K+'HARGA_TRANSFER_GAS': '#,##0.00', K+'HARGA_TRANSFER_AIR': '#,##0.00', K+'BIAYA_PASOKAN_RITEL': '#,##0.00',
          K+'VOL_PEL_E10': '#,##0.0', K+'VOL_PER_PEL': '#,##0.0', K+'HARI_TAGIH': '#,##0.0', K+'TOP_UNIT': '#,##0.00'}
LABEL = {A+'E3_PDPT': 'Pendapatan gas dan air olahan, transmisi, dan terminal, instalasi', A+'E3_HPP': 'Beban pokok olah, transmisi, dan terminal, instalasi',
         A+'E10_PDPT': 'Pendapatan penjualan gas dan air ritel', A+'E10_PASOKAN': 'Biaya pasokan gas dan air dari instalasi, ritel',
         E3+'BEBAN_ROYALTI': 'Retribusi air baku', E3+'SALDO_UTANG_ROYALTI': 'Utang retribusi air baku', E3+'SALDO_ASET_LAIN': 'Pipa intake dan katup transmisi kelolaan engine',
         E3+'SALDO_PROVISI_LAIN': 'Provisi pembongkaran pipa'}
CATATAN = [
 'Data REKAAN. Paket ini TIDAK punya kunci hitung tangan; angka dibuktikan sama dengan mesin hitung sel demi sel dan lolos uji ubah asumsi.',
 'Engine jaringan ritel (E10, pelanggan berlangganan) belum pernah diuji dengan kunci hitung tangan.',
 'Dua engine dalam satu entitas: instalasi pengolahan, transmisi, dan terminal (konversi rendemen) dan jaringan ritel gas dan air (pelanggan). Satu set laba rugi, neraca, dan arus kas.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Penjualan antar-engine: gas dan air olahan dipasok instalasi ke jaringan ritel pada harga pokok per m3 (kanal distribusi ritel sendiri, porsi internal 100%); jaringan ritel mencatatnya sebagai biaya pasokan; dieliminasi sekali dari pendapatan dan beban pokok.',
 'Biaya SDM langsung, SDM tidak langsung, staf, dan penyusutan instalasi lapis umum dibagi ke instalasi dan ritel menurut porsi biaya bersama (jumlahnya 100%, cek di sheet Cek).',
 'Retribusi air baku = air baku dipakai x tarif retribusi, masuk beban pokok lewat baris royalti engine instalasi. Kehilangan jaringan tidak dibukukan sebagai beban baru; ia menaikkan biaya pasokan per m3 terjual.',
 'Tahap yang tidak dilalui suatu produk diisi rendemen 100% (kosong dibaca nol oleh mesin). Overhead tetap dibebankan sampai utilisasi normal; sisanya beban kapasitas menganggur (instalasi Februari, ritel Maret).',
 'Ambil-atau-bayar gas pemasok dan sambung baru tidak tertagih hanya memo; belum dibukukan.',
 'Target stok bulan terakhir memakai pemakaian bulan itu sendiri.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_khusus = dict(BARIS=BARIS, SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(MM.gabung(U, [(E3M, S3, MM.spek(E3M, 'ASET_LAIN')), (E10M, S10, MM.spek(E10M))], _khusus, UT=UT))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    MM.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket OPS-78, mesin hitung berdimensi')
