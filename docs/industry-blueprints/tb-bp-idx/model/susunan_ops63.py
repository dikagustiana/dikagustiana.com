"""Susunan workbook OPS-63 (perusahaan jasa TI rekaan, DUA ENGINE): jam tertagih konsultan dan penjualan kembali perangkat dan lisensi
(engine E8) dan proyek implementasi harga tetap dan layanan terkelola berlangganan (engine E7) dalam satu workbook: sheet per engine,
satu set tiga laporan.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e8.py dan
susunan_e7.py (dipakai apa adanya), penggabung multi-engine di susunan_multi.py (MULTI-ENGINE.md). Skenario: data REKAAN tiga bulan
`backtest/OPS-63/masukan` (skenario_ops63/tulis_masukan.py). Paket ini TIDAK punya kunci hitung tangan; buktinya Excel lawan mesin dan
uji ubah asumsi (uji_ops63.sh, uji_ubah_ops63.py). Baris AKTUAL lapis khusus dan CEK yang merujuknya tidak ditampilkan (semua bulan BP).
Kelas pemilik per kontrak (teks, PEMILIK_PROYEK dan PEMILIK_LAYANAN) diisi di masukan, tidak tampil di workbook.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e7 as E7M, susunan_e8 as E8M, susunan_multi as MM
from susunan_umum import A, B, C, R, T
from datetime import date

ENTITAS = 'PERUSAHAAN JASA TI REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K, E7, E8 = 'L3.OPS63.', 'L2.E7.', 'L2.E8.'
S8, S7 = 'Konsultan', 'Implementasi'             # sheet 'Asumsi Konsultan', 'Operasi Konsultan', 'Kontrak Implementasi', dan seterusnya
A8, A7 = 'Asumsi ' + S8, 'Asumsi ' + S7

CEK_L3 = ['CEK_PORSI_BERSAMA']
NAMA_CEK = {'CEK_PORSI_BERSAMA': 'Cek porsi biaya bersama konsultan + implementasi utuh (lapis khusus)'}
BARIS = {C + 'O63_' + x: R(f'BULAT(ABS({K}{x}))', NAMA_CEK[x], tipe='CEK') for x in CEK_L3}
# aliran antar-engine: penjualan internal jam konsultan (E8) = subkon internal proyek harga tetap (E7). Registry tidak punya baris yang
# menghubungkan keduanya (CATATAN-PAKET); peringatan ini menunjukkan selisihnya (nol di skenario dasar, harga subkon diisi dari mesin).
BARIS[C + 'O63_SUBKON_INTERNAL'] = R(f'BULAT(ABS(L2.E8.IF_PDPT_INTERNAL - JUMLAH_r(JUMLAH_i(L2.E7.BIAYA_SUBKON[r,i]))))',
                                     'Penjualan internal konsultan berbeda dari subkon proyek (peringatan)', tipe='CEK')
SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 # jam tertagih (E8)
 (A8, 'TENAGA LANGSUNG PER PERAN', '^', [K+'PORSI_PERAN_E8', K+'HC_HARIAN_E8', K+'JAM_HARI_E8', K+'HARI_ABSEN_E8', K+'JAM_LEMBUR_E8']),
 (A8, 'PERALATAN', '^', [K+'UNIT_ALAT_E8', K+'JAM_OPERASI_ALAT_E8', K+'HENTI_ALAT_E8', K+'JAM_ALAT_UNIT_E8']),
 (A8, 'PERMINTAAN, TARIF, DAN POTONGAN', '^', [K+'PERMINTAAN_E8', K+'TOLAK_UNIT_E8', K+'VOL_TAK_TAGIH_E8', K+'TARIF_JAM_E8', K+'HARGA_JUAL_HW', K+'HARGA_BELI_HW',
                                               K+'PRINSIPAL_HW', K+'HARGA_EFEKTIF_HW', K+'HARGA_JUAL_LIS', K+'HARGA_BELI_LIS', K+'PRINSIPAL_LIS', K+'HARGA_EFEKTIF_LIS',
                                               K+'DISKON_E8', K+'SLA_E8', K+'TAGIH_DINAS_E8', K+'PORSI_INTERNAL_E8']),
 (A8, 'KONTRAK DAN PENAGIHAN', '^', [K+'HARI_WIP_E8', K+'UM_KLIEN_E8']),
 (A8, 'JAM ORANG PER UNIT', '^', [K+'JAM_UNIT_E8', K+'ULANG_PCT_E8', K+'QC_PCT_E8', K+'TUNGGU_PCT_E8']),
 (A8, 'BAHAN HABIS PAKAI', '^', [K+'RESEP_HW', K+'RESEP_LIS', K+'SELISIH_PAKAI_E8', K+'DIO_BAHAN_E8']),
 (A8, 'PERJALANAN DINAS, SUBKONTRAKTOR, DAN BIAYA LAIN', '^', [K+'DINAS_UNIT_E8', K+'TARIF_DINAS_E8', K+'HARI_UM_DINAS_E8', K+'SUBKON_UNIT_E8']),
 (A8, 'ASET PENGEMBANGAN', '^', [K+'PORSI_KAPITAL_E8', K+'MASA_AMORT_E8']),
 (A8, 'POOL BIAYA LAYANAN, BAGIAN DASAR PER BULAN', '^', [K+'PEML_ALAT_E8', K+'KENDARAAN_E8', K+'LISENSI_E8', K+'UTIL_E8', K+'ASURANSI_E8', K+'PELATIHAN_E8',
                                                          K+'FASILITAS_E8', K+'KAP_NORMAL_E8']),
 # proyek (E7)
 (A7, 'KONTRAK DAN ANGGARAN', '^', [K+'BULAN_TTD_E7', K+'BULAN_SERAH_E7', K+'HARGA_KONTRAK_E7', K+'VOL_ITEM_E7', K+'KOEF_E7', K+'HARGA_ANGGARAN_E7', K+'UPAH_ANGGARAN_E7',
                                    K+'ALAT_ANGGARAN_E7', K+'OVH_ANGGARAN_E7']),
 (A7, 'PROGRES DAN PERUBAHAN PEKERJAAN', '^', [K+'KURVA_E7', K+'OVERRUN_E7']),
 (A7, 'TERMIN, UANG MUKA, RETENSI, DAN PEMELIHARAAN', '^', [K+'TERMIN_E7', K+'UM_E7', K+'RETENSI_E7', K+'GARANSI_E7', K+'BIAYA_PERBAIKAN_E7']),
 (A7, 'TENDER', None, [K+'PORSI_INTERNAL_E7']),
 (A7, 'MATERIAL', '^', [K+'HARGA_LOKAL_E7', K+'SELISIH_PAKAI_E7', K+'DIO_E7', K+'USANG_E7']),
 (A7, 'SUMBER DAYA, SUBKON, DAN SEWA ALAT', '^', [K+'UNIT_SD_E7', K+'SHIFT_E7', K+'JAM_SHIFT_E7', K+'HENTI_E7', K+'JAM_SD_E7', K+'PORSI_SUBKON_E7', K+'HARGA_SUBKON_E7']),
 (A7, 'TENAGA KERJA LAPANGAN', '^', [K+'JAM_HARI_E7', K+'JAM_ORANG_E7']),
 (A7, 'POOL BIAYA LAPANGAN, BAGIAN DASAR PER BULAN', '^', [K+'KANTOR_E7', K+'UTIL_E7', K+'PEML_E7', K+'KESELAMATAN_E7', K+'ASURANSI_E7', K+'PENGAMANAN_E7',
                                                          K+'UJI_MUTU_E7', K+'KAP_NORMAL_E7']),
 # biaya bersama lapis umum dibagi ke dua engine
 ('Asumsi', 'SDM', None, [K+'PORSI_BERSAMA_E8', K+'PORSI_BERSAMA_E7']),
 # cek
 ('Cek', 'BATAS OPERASI', None, [C + 'O63_SUBKON_INTERNAL']),
 ('Cek', MM.BLOK_CEK, None, [K + x for x in CEK_L3]),
 ('Cek', 'HITUNGAN', None, [C + 'O63_' + x for x in CEK_L3]),
]
RINGKAS = [K+'PDPT_TOTAL_MEMO', K+'PDPT_PROYEK_MEMO', K+'PDPT_LANGGANAN_MEMO', K+'PDPT_PERANGKAT_MEMO', K+'HPP_TOTAL_MEMO', B(K+'MARGIN_MEMO', tebal=1), K+'BIAYA_ORANG_MEMO',
           K+'BENCH_MEMO', K+'JAM_TERTAGIH_MEMO', K+'EAC_MEMO']
FSLI = [K + f'FSLI_{n}' for n in range(1, 17)]
JR, JF = 'RINGKASAN JASA TI (LAPIS KHUSUS, SEBELUM ELIMINASI ANTAR-ENGINE)', 'POS LAPORAN MENURUT LAPIS KHUSUS (MEMO)'
SISIP_BLOK = [('Unit Economics', '^', (JR, RINGKAS)), ('Unit Economics', JR, (JF, FSLI))]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
TANGGAL = {K+'BULAN_TTD_E7', K+'BULAN_SERAH_E7'}
HIDUP = {K+'PORSI_INTERNAL_E7'}                  # kosong di skenario (proyek tidak menjual ke konsultan), tetap tampil sebagai isian dan jalur eliminasi
BULANAN = {K+'PERMINTAAN_E8', K+'TOLAK_UNIT_E8', K+'VOL_TAK_TAGIH_E8', K+'UM_KLIEN_E8', K+'HARGA_BELI_HW', K+'KURVA_E7', K+'TERMIN_E7', K+'BIAYA_PERBAIKAN_E7',
           K+'HARGA_LOKAL_E7', K+'PORSI_SUBKON_E7', K+'HARGA_SUBKON_E7', E7+'PORSI_SEWA', E7+'VO_SAH_PCT', E7+'VOL_VO', 'L1.8.LISTING', 'L1.14.UM_PEMASOK'}
_tarif = ('PORSI_PERAN_E8 HC_HARIAN_E8 JAM_HARI_E8 HARI_ABSEN_E8 JAM_LEMBUR_E8 UNIT_ALAT_E8 JAM_OPERASI_ALAT_E8 HENTI_ALAT_E8 JAM_ALAT_UNIT_E8 '
          'TARIF_JAM_E8 HARGA_JUAL_HW HARGA_BELI_HW PRINSIPAL_HW HARGA_EFEKTIF_HW HARGA_JUAL_LIS HARGA_BELI_LIS PRINSIPAL_LIS HARGA_EFEKTIF_LIS DISKON_E8 SLA_E8 '
          'TAGIH_DINAS_E8 PORSI_INTERNAL_E8 HARI_WIP_E8 JAM_UNIT_E8 ULANG_PCT_E8 QC_PCT_E8 TUNGGU_PCT_E8 RESEP_HW RESEP_LIS SELISIH_PAKAI_E8 DIO_BAHAN_E8 '
          'DINAS_UNIT_E8 TARIF_DINAS_E8 HARI_UM_DINAS_E8 SUBKON_UNIT_E8 PORSI_KAPITAL_E8 MASA_AMORT_E8 KAP_NORMAL_E8 HARGA_KONTRAK_E7 VOL_ITEM_E7 KOEF_E7 '
          'HARGA_ANGGARAN_E7 UPAH_ANGGARAN_E7 ALAT_ANGGARAN_E7 OVH_ANGGARAN_E7 KURVA_E7 OVERRUN_E7 TERMIN_E7 UM_E7 RETENSI_E7 GARANSI_E7 PORSI_INTERNAL_E7 '
          'HARGA_LOKAL_E7 SELISIH_PAKAI_E7 DIO_E7 USANG_E7 UNIT_SD_E7 SHIFT_E7 JAM_SHIFT_E7 HENTI_E7 JAM_SD_E7 PORSI_SUBKON_E7 HARGA_SUBKON_E7 JAM_HARI_E7 '
          'JAM_ORANG_E7 KAP_NORMAL_E7 PORSI_BERSAMA_E8 PORSI_BERSAMA_E7').split()
TOTAL = {K + x: '' for x in _tarif}
TOTAL.update({K + x: 'jumlah' for x in 'PERMINTAAN_E8 TOLAK_UNIT_E8 VOL_TAK_TAGIH_E8 UM_KLIEN_E8 BIAYA_PERBAIKAN_E7'.split()})
TOTAL.update({K + x: 'jumlah' for x in 'PDPT_TOTAL_MEMO PDPT_PROYEK_MEMO PDPT_LANGGANAN_MEMO PDPT_PERANGKAT_MEMO HPP_TOTAL_MEMO MARGIN_MEMO BIAYA_ORANG_MEMO BENCH_MEMO '
                                        'JAM_TERTAGIH_MEMO'.split()})
TOTAL.update({K+'EAC_MEMO': 'akhir'})
TOTAL.update({K + f'FSLI_{n}': 'jumlah' for n in (1, 2, 3, 4, 5, 6, 7, 8, 15, 16)})
TOTAL.update({K + f'FSLI_{n}': 'akhir' for n in (9, 10, 11, 12, 13, 14)})
_d2, _d4 = '0.00', '0.0000'
FORMAT = {K+'JAM_ALAT_UNIT_E8': _d2, K+'JAM_UNIT_E8': _d2, K+'DINAS_UNIT_E8': _d2, K+'KOEF_E7': _d2, K+'JAM_SD_E7': '0.0', K+'HC_HARIAN_E8': '0.0',
          K+'JAM_HARI_E8': '0.0', K+'HARI_ABSEN_E8': '0.0', K+'JAM_OPERASI_ALAT_E8': '0.0', K+'UNIT_ALAT_E8': '0', K+'UNIT_SD_E7': '0', K+'SHIFT_E7': '0',
          K+'JAM_SHIFT_E7': '0', K+'JAM_HARI_E7': '0.0', K+'JAM_ORANG_E7': '0.0', K+'VOL_ITEM_E7': '#,##0', K+'MASA_AMORT_E8': '0', K+'HARI_WIP_E8': '0',
          K+'DIO_BAHAN_E8': '0', K+'DIO_E7': '0', K+'HARI_UM_DINAS_E8': '0', K+'PERMINTAAN_E8': '#,##0', K+'TOLAK_UNIT_E8': '#,##0',
          K+'VOL_TAK_TAGIH_E8': '#,##0', K+'JAM_TERTAGIH_MEMO': '#,##0.0', K+'HARGA_SUBKON_E7': '#,##0.00'}
LABEL = {E8+'PORSI_INTERNAL': 'Porsi penjualan ke engine proyek (dieliminasi)', E7+'PORSI_INTERNAL': 'Porsi penjualan ke engine konsultan (dieliminasi)',
         K+'HARGA_SUBKON_E7': 'Harga subkon per hari orang (pembangunan: jam konsultan internal, diisi dari penjualan internal)',
         E7+'PDPT_POC': 'Pendapatan kontrak menurut persentase penyelesaian', A+'E7_PDPT': 'Pendapatan proyek dan layanan terkelola, implementasi',
         A+'E8_PDPT': 'Pendapatan jasa konsultan dan penjualan kembali, konsultan', E7+'BIAYA_SUBKON': 'Biaya subkon (termasuk jam konsultan internal)',
         E7+'LUAS_LOKASI': 'Luas ruang tim per kontrak', E7+'JAM_SD_UNIT': 'Jam lingkungan pengembangan per hari orang',
         A+'N_E8_BAHAN': 'Persediaan perangkat dan lisensi untuk dijual kembali, konsultan', A+'K_E8_BAHAN': 'Persediaan perangkat dan lisensi, konsultan',
         K+'PDPT_TOTAL_MEMO': 'Pendapatan jasa, perangkat, proyek, dan langganan (sebelum eliminasi)', K+'HPP_TOTAL_MEMO': 'Beban pokok utama (sebelum eliminasi)'}
CATATAN = [
 'Data REKAAN. Paket ini TIDAK punya kunci hitung tangan; angka dibuktikan sama dengan mesin hitung sel demi sel dan lolos uji ubah asumsi. Status usulan.',
 'Dua engine dalam satu entitas: konsultan jam tertagih dan penjualan kembali perangkat dan lisensi (E8), serta proyek implementasi harga tetap dan layanan terkelola berlangganan (E7). Satu set laba rugi, neraca, dan arus kas.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Satuan item proyek: hari orang. Lisensi dan paket cloud proyek dihitung per pengguna atau paket.',
 'Sebagian jam konsultan (porsi internal kanal jam orang) dipakai proyek harga tetap sebagai subkon item pembangunan dan integrasi. Penjualan itu dieliminasi dari pendapatan, beban pokok, piutang, PPN, dan utang.',
 'Harga subkon per hari orang itu diisi sebesar penjualan internal konsultan dibagi volume subkon: registry belum punya baris yang menghubungkan keduanya (lihat CATATAN-PAKET dan peringatan di sheet Cek).',
 'Biaya SDM langsung, SDM tidak langsung, staf, dan penyusutan aset operasi dibagi 65% konsultan dan 35% implementasi (cek di sheet Cek).',
 'Perangkat keras dan lisensi: porsi prinsipal diakui bruto dan menimbulkan persediaan; porsi agen hanya mengakui selisih harga jual dan harga beli.',
 'Layanan terkelola: uang muka langganan diterima saat tanda tangan, dipotong dari termin bulanan; pendapatan menurut persentase penyelesaian biaya.',
 'Ringkasan dan pos laporan menurut lapis khusus di Unit Economics adalah memo dan belum mengeliminasi penjualan antar-engine.',
 'Februari sepi dan pendek: utilisasi konsultan dan lingkungan proyek di bawah normal, sebagian biaya tetap menjadi kapasitas menganggur.',
 'Baris cek batas operasi adalah peringatan dan tidak masuk jumlah cek. Orang langsung yang tidak terbagi ke peran konsultan adalah tim proyek.',
 'Target stok bulan terakhir memakai pemakaian bulan itu sendiri.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_khusus = dict(BARIS=BARIS, HIDUP=HIDUP, SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, TANGGAL=TANGGAL, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL,
               LABEL=LABEL)
globals().update(MM.gabung(U, [(E8M, S8, MM.spek(E8M)), (E7M, S7, MM.spek(E7M))], _khusus, UT=UT))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    MM.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket OPS-63, mesin hitung berdimensi')
