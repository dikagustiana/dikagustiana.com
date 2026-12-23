"""Susunan workbook PRD-72 (pengembang properti rekaan, DUA ENGINE): penjualan unit properti (engine E11: rumah tapak, apartemen,
ruko) dan sewa ruang ritel dan perkantoran (engine E5, blok SEWA: properti investasi, sewa garis lurus, insentif) dalam satu
workbook: sheet per engine, satu set tiga laporan.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e11.py dan
susunan_e5.py (dipakai apa adanya), penggabung multi-engine di susunan_multi.py (MULTI-ENGINE.md). Skenario: data REKAAN tiga bulan
`backtest/PRD-72/masukan` (skenario_prd72/tulis_masukan.py). Paket ini TIDAK punya kunci hitung tangan, dan engine E11 tidak pernah
diuji dengan kunci hitung tangan; buktinya Excel lawan mesin dan uji ubah asumsi (uji_prd72.sh, uji_ubah_prd72.py). Baris AKTUAL
lapis khusus dan engine serta CEK yang merujuknya tidak ditampilkan.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e5 as E5M, susunan_e11 as E11M, susunan_multi as MM
from susunan_umum import B, C, R, T
from datetime import date

ENTITAS = 'PENGEMBANG PROPERTI REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K, E5, E11 = 'L3.PRD72.', 'L2.E5.', 'L2.E11.'
S11, S5 = 'Properti', 'Sewa'                     # sheet 'Asumsi Properti', 'Proyek Properti', 'Operasi Sewa', dan seterusnya
A11, A5 = 'Asumsi ' + S11, 'Asumsi ' + S5

SPEK11 = dict(MM.spek(E11M), baris_info=E11M.BARIS_INFO)
SPEK5 = MM.spek(E5M, 'SEWA')

SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 # penjualan unit (E11)
 (A11, 'RENCANA TAPAK DAN TIPE UNIT', '^', [K+'KELAS_TIPE', K+'UNIT_PER_TIPE', K+'LUAS_BANGUNAN_TIPE', K+'LUAS_TANAH_TIPE']),
 (A11, 'PENJUALAN, SERAH TERIMA, DAN PEMBANGUNAN UNIT', '^', [K+'PESAN_TIPE', K+'PPJB_TIPE', K+'BATAL_TIPE', K+'SERAH_JADWAL', K+'MULAI_BANGUN', K+'SELESAI_BANGUN']),
 (A11, 'HARGA, UANG MUKA, DAN KPR', '^', [K+'HARGA_M2', K+'HARGA_UNIT_L3', K+'TANDA_JADI_L3', K+'DP_PPJB', K+'CICILAN_DP', K+'KPR_PORSI', K+'TAHAN_BANK_PORSI',
                                          K+'LEPAS_TAHAN_L3', K+'PORSI_HANGUS', K+'BAYAR_REFUND_L3', K+'TARIF_DISKONTO_L3', K+'PORSI_UM_JAUH', K+'SEPANJANG_L3',
                                          K+'TARIF_FINAL_L3', K+'PORSI_INTERNAL_E11']),
 (A11, 'TANAH', '^', [K+'LUAS_LAHAN_BELI', K+'HARGA_LAHAN_M2', K+'TARIF_BPHTB', K+'BIAYA_IZIN', K+'BAYAR_UM_LAHAN_L3', K+'LAHAN_KE_KEMBANG']),
 (A11, 'KONTRAKTOR DAN ESTIMASI BIAYA', '^', [K+'NILAI_KONTRAK_BANGUN', K+'PROGRES_BANGUN', K+'NILAI_KONTRAK_INFRA', K+'PROGRES_INFRA', K+'RETENSI_KONTRAKTOR',
                                              K+'LEPAS_RETENSI_L3', K+'UM_KONTRAKTOR_BAYAR', K+'POTONG_UM_KONTRAKTOR', K+'HARI_BAYAR_KONTRAKTOR', K+'SISA_BIAYA_L3',
                                              K+'AKTIF_BANGUN']),
 (A11, 'KOMISI, GARANSI, NILAI REALISASI, DAN KAWASAN', '^', [K+'KOMISI_PCT_L3', K+'GARANSI_PER_UNIT', K+'PAKAI_GARANSI_L3', K+'NRV_PER_UNIT', K+'IURAN_PER_UNIT',
                                                              K+'BEBAN_KAWASAN_L3']),
 (A11, 'OVERHEAD PROYEK, BAGIAN DASAR PER BULAN', '^', [K+'BIAYA_PERIZINAN_DASAR', K+'BIAYA_KEAMANAN_DASAR', K+'BIAYA_ASURANSI_CAR_DASAR', K+'BIAYA_PEML_LOKASI_DASAR',
                                                        K+'JAM_TIM_PROYEK', K+'JAM_ALAT_PROYEK', K+'LUAS_LOKASI_AKTIF', K+'LUAS_LOKASI_NORMAL']),
 # sewa (E5)
 (A5, 'KAPASITAS', '^', [K+'LUAS_SEWA', K+'LUAS_TUTUP_SEWA', K+'HARI_TUTUP_SEWA', K+'PUTARAN_SEWA', K+'LUAS_PER_UNIT_SEWA', K+'OKUPANSI_NORMAL_SEWA']),
 (A5, 'PERMINTAAN DAN TARIF', '^', [K+'LUAS_TERISI', K+'PERMINTAAN_SEWA', K+'TARIF_SEWA_M2', K+'TARIF_SEWA_HARI', K+'DISKON_SEWA']),
 (A5, 'PERMINTAAN DAN TARIF', None, [E5+'PORSI_INTERNAL']),
 (A5, 'LAYANAN TAMBAHAN', '^', [K+'INTENSITAS_SC', K+'TARIF_SC']),
 (A5, 'PEMBAYARAN DI MUKA, UANG JAMINAN, DAN PENAGIHAN', '^', [K+'SEWA_DITERIMA_MUKA', K+'MASA_SEWA_MUKA', K+'DEPOSIT_SEWA_TERIMA', K+'DEPOSIT_SEWA_KEMBALI',
                                                               K+'DEPOSIT_SEWA_POTONG', K+'PEROLEHAN_PROPERTI_SEWA']),
 (A5, 'OVERHEAD OPERASI, BAGIAN DASAR PER BULAN', '^', [K+'LISTRIK_SEWA_DASAR', K+'AIR_SEWA_DASAR', K+'PEML_ALAT_SEWA_DASAR', K+'PEML_BANGUNAN_SEWA_DASAR',
                                                        K+'KEBERSIHAN_SEWA_DASAR', K+'MUTU_SEWA_DASAR', K+'ASURANSI_SEWA_DASAR']),
 # biaya bersama lapis umum dibagi ke dua engine
 ('Asumsi', 'SDM', None, [K+'PORSI_E11', K+'PORSI_E5']),
]
RINGKAS = [K+'V_PDPT_PROPERTI', K+'V_HPP_PROPERTI', K+'V_PENDAPATAN_SEWA', K+'V_BEBAN_OPS_SEWA', K+'V_NOI_SEWA', B(K+'V_LABA_KOTOR', tebal=1), K+'V_MARGIN_PROYEK',
           K+'MARGIN_RENCANA', K+'V_HARGA_M2', K+'V_LUAS_JUAL', K+'V_TINGKAT_JUAL', K+'V_PCT_SELESAI', K+'V_KOMISI_UNIT', K+'V_GARANSI_UNIT', K+'V_PPH_FINAL',
           K+'V_PENDANAAN', K+'V_IURAN_HANGUS', K+'V_MODAL_KERJA']
SALDO = [K+'V_UM_LAHAN', K+'V_PERS_LAHAN', K+'V_PERS_BANGUN', K+'V_ASET_KOMISI', K+'V_ASET_KONTRAK', K+'V_LIAB_KONTRAK', K+'V_UTANG_REFUND', K+'V_UTANG_RETENSI',
         K+'V_PIUTANG_PEMBELI', K+'V_DEPOSIT_SEWA', K+'V_PROP_INV', K+'V_PROVISI_GARANSI', K+'V_PAJAK_FINAL_MUKA', K+'V_BEBAN_GARANSI', K+'V_AMORT_KOMISI', K+'V_HANGUS',
         K+'V_IURAN']
SISIP_BLOK = [('Unit Economics', '^', ('RINGKASAN PENGEMBANG', RINGKAS)), ('Unit Economics', 'RINGKASAN PENGEMBANG', ('POSISI PROYEK DAN SEWA', SALDO))]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
# Blok konsesi E5 tidak dipakai, tetapi ekspor E5 IF_ASET_TETAP_LAIN, IF_CAPEX_LAIN, dan IF_BUNGA_DIKAPITALISASI (dirujuk lengkapi dan blok
# SEWA) menjumlah baris berdimensi o; mesin memberi o satu anggota hantu bernilai 0 (sama dengan OPS-49). Workbook menulisnya 0.
LEBUR = {E5+'BLOK_ASET_TETAP', E5+'BLOK_BUNGA_KAP', E5+'BLOK_CAPEX'}
BARIS = {x: dict(rumus='L1.0.NOL') for x in LEBUR}
HIDUP = {E5+'PORSI_INTERNAL'}                    # kosong di skenario (engine sewa tidak menjual ke engine properti); tetap tampil sebagai isian
BULANAN = {K+'HARGA_M2', K+'SISA_BIAYA_L3', K+'LUAS_TERISI', K+'PEROLEHAN_PROPERTI_SEWA', K+'LUAS_TUTUP_SEWA', K+'HARI_TUTUP_SEWA', K+'AKTIF_BANGUN',
           K+'LAHAN_KE_KEMBANG', K+'LUAS_LAHAN_BELI', K+'BIAYA_IZIN', K+'BAYAR_UM_LAHAN_L3', K+'UM_KONTRAKTOR_BAYAR', K+'PROGRES_BANGUN', K+'PROGRES_INFRA',
           K+'BEBAN_KAWASAN_L3', K+'JAM_TIM_PROYEK', K+'JAM_ALAT_PROYEK', K+'LUAS_LOKASI_AKTIF', K+'PESAN_TIPE', K+'PPJB_TIPE', K+'BATAL_TIPE', K+'SERAH_JADWAL',
           K+'MULAI_BANGUN', K+'SELESAI_BANGUN', K+'SEWA_DITERIMA_MUKA', K+'DEPOSIT_SEWA_TERIMA', K+'DEPOSIT_SEWA_KEMBALI', K+'DEPOSIT_SEWA_POTONG'}
_tetap = ('UNIT_PER_TIPE LUAS_BANGUNAN_TIPE LUAS_TANAH_TIPE HARGA_M2 HARGA_UNIT_L3 TANDA_JADI_L3 DP_PPJB CICILAN_DP KPR_PORSI TAHAN_BANK_PORSI PORSI_HANGUS '
          'PORSI_UM_JAUH SEPANJANG_L3 TARIF_FINAL_L3 PORSI_INTERNAL_E11 HARGA_LAHAN_M2 NILAI_KONTRAK_BANGUN NILAI_KONTRAK_INFRA RETENSI_KONTRAKTOR POTONG_UM_KONTRAKTOR '
          'HARI_BAYAR_KONTRAKTOR AKTIF_BANGUN KOMISI_PCT_L3 GARANSI_PER_UNIT NRV_PER_UNIT IURAN_PER_UNIT LUAS_SEWA LUAS_TUTUP_SEWA PUTARAN_SEWA LUAS_PER_UNIT_SEWA '
          'TARIF_SEWA_M2 TARIF_SEWA_HARI DISKON_SEWA INTENSITAS_SC TARIF_SC MASA_SEWA_MUKA LUAS_TERISI PROGRES_BANGUN PROGRES_INFRA SISA_BIAYA_L3').split()
TOTAL = {K + x: '' for x in _tetap}
TOTAL.update({K + x: 'rumus' for x in 'V_MARGIN_PROYEK MARGIN_RENCANA V_HARGA_M2 V_KOMISI_UNIT V_GARANSI_UNIT'.split()})
TOTAL.update({K + x: 'akhir' for x in 'V_LUAS_JUAL V_TINGKAT_JUAL V_PCT_SELESAI V_MODAL_KERJA'.split() + [x[len(K):] for x in SALDO[:13]]})
TOTAL.update({K + x: 'jumlah' for x in 'LUAS_LAHAN_BELI LAHAN_KE_KEMBANG PESAN_TIPE PPJB_TIPE BATAL_TIPE SERAH_JADWAL MULAI_BANGUN SELESAI_BANGUN PERMINTAAN_SEWA JAM_TIM_PROYEK JAM_ALAT_PROYEK'.split()})
_d4 = '0.0000'
FORMAT = {K+'LUAS_LAHAN_BELI': '#,##0', K+'LAHAN_KE_KEMBANG': '#,##0', K+'LUAS_LOKASI_AKTIF': '#,##0', K+'LUAS_LOKASI_NORMAL': '#,##0', K+'LUAS_SEWA': '#,##0',
          K+'LUAS_TUTUP_SEWA': '#,##0', K+'LUAS_TERISI': '#,##0', K+'PERMINTAAN_SEWA': '#,##0', K+'INTENSITAS_SC': _d4, K+'TARIF_SEWA_HARI': '#,##0.00',
          K+'V_TINGKAT_JUAL': _d4, K+'V_PCT_SELESAI': _d4, K+'V_LUAS_JUAL': '#,##0', K+'V_HARGA_M2': '#,##0', K+'JAM_TIM_PROYEK': '#,##0', K+'JAM_ALAT_PROYEK': '#,##0'}
LABEL = {E11+'PORSI_INTERNAL': 'Porsi penjualan ke engine sewa', E5+'PORSI_INTERNAL': 'Porsi penjualan ke engine properti',
         E5+'KAP_BULAN': 'Kapasitas m2-hari per bulan', E5+'TERJUAL': 'm2-hari tersewa', E5+'PDPT_NETO': 'Pendapatan sewa bersih'}
CATATAN = [
 'Data REKAAN. Paket ini TIDAK punya kunci hitung tangan; engine penjualan unit (E11) juga belum pernah diuji dengan kunci hitung tangan. Angka dibuktikan sama dengan mesin hitung sel demi sel dan lolos uji ubah asumsi. Status usulan.',
 'Dua engine dalam satu entitas: penjualan unit properti (rumah tapak, apartemen, ruko) dan sewa ruang ritel dan perkantoran. Satu set laba rugi, neraca, dan arus kas.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Rumah tapak diakui saat serah terima; apartemen dan ruko diakui sepanjang waktu menurut persentase tagihan kontraktor terhadap nilai kontrak.',
 'Biaya proyek (tanah, kontraktor, overhead proyek, bunga) dikapitalisasi ke persediaan dan dibebankan per unit menurut nilai jual relatif. Overhead proyek tidak terserap (Februari, lokasi aktif di bawah normal) langsung menjadi beban pokok.',
 'Biaya SDM langsung, SDM tidak langsung, staf, dan penyusutan aset proyek dan gedung dibagi 65% properti dan 35% sewa (cek di sheet Cek).',
 '5% penjualan kelas apartemen dan ruko adalah lantai ruko untuk engine sewa; penjualan ini dieliminasi dari pendapatan dan beban pokok (lihat CATATAN-PAKET.md untuk celahnya).',
 'Komisi pemasaran unit dikapitalisasi dan diamortisasi saat serah atau batal; komisi lapis umum hanya untuk agen sewa ritel.',
 'Pasangan proyek-tipe tanpa unit diisi satu unit berharga nol supaya pembagi biaya per luas tidak nol (jalan sementara, CATATAN-PAKET.md).',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_khusus = dict(BARIS=BARIS, LEBUR=LEBUR, SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, HIDUP=HIDUP, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(MM.gabung(U, [(E11M, S11, SPEK11), (E5M, S5, SPEK5)], _khusus, UT=UT))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    MM.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket PRD-72, mesin hitung berdimensi')
