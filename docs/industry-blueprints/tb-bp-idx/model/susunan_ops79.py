"""Susunan workbook OPS-79 (operator angkutan penyeberangan penumpang dan kendaraan rekaan, DUA ENGINE): penjualan kapasitas (engine E5,
kapasitas per satuan waktu: kapasitas penumpang dan kapasitas barang dan kendaraan dalam kapasitas-km, dengan blok konsesi untuk kompensasi
layanan publik, provisi kondisi pengembalian armada sewa, dan kompensasi penumpang) dan operasi armada (engine E6, armada dan perjalanan)
dalam satu workbook: sheet per engine, satu set tiga laporan.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e5.py (blok PILIHAN
KONSESI) dan susunan_e6.py, keduanya dipakai apa adanya; penggabung multi-engine di susunan_multi.py (MULTI-ENGINE.md).
Skenario: data REKAAN tiga bulan `backtest/OPS-79/masukan` (skenario_ops79/tulis_masukan.py). Paket ini TIDAK punya kunci hitung tangan;
buktinya Excel lawan mesin dan uji ubah asumsi (uji_ops79.sh, uji_ubah_ops79.py).
Baris AKTUAL lapis khusus dan CEK yang merujuknya tidak ditampilkan (semua bulan BP); poin beredar dan liabilitas loyalitas juga tidak,
karena rumus registry berangkat dari POIN_AWAL yang bertipe AKTUAL (CATATAN-PAKET, celah baru).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e5 as E5M, susunan_e6 as E6M, susunan_multi as MM
from susunan_umum import A, B, C, R, T, SW
from datetime import date

ENTITAS = 'ANGKUTAN PENYEBERANGAN PENUMPANG DAN KENDARAAN REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K, E5, E6 = 'L3.OPS79.', 'L2.E5.', 'L2.E6.'
S5, S6 = 'Kapasitas', 'Armada'                      # sheet 'Asumsi Kapasitas', 'Operasi Armada', dan seterusnya
A5, A6 = 'Asumsi ' + S5, 'Asumsi ' + S6

CEK_L3 = ['CEK_PORSI_BERSAMA', 'CEK_PORSI_UM', 'CEK_JADWAL_KAPASITAS']
NAMA_CEK = {'CEK_PORSI_BERSAMA': 'Cek porsi biaya bersama penjualan + armada utuh (lapis khusus)',
            'CEK_PORSI_UM': 'Cek porsi uang muka pembelian, deposit sewa, dan dana perawatan utuh (lapis khusus)',
            'CEK_JADWAL_KAPASITAS': 'Cek jadwal armada tidak melebihi kapasitas-km terpasang (lapis khusus)'}
BARIS = {C + 'O79_' + x: R(f'BULAT(ABS({K}{x}))', NAMA_CEK[x], tipe='CEK') for x in CEK_L3}
SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 # penjualan kapasitas (E5)
 (A5, 'KAPASITAS', '^', [K+'KAP_TEMPAT_TERPASANG', K+'TEMPAT_TUTUP_PERAWATAN', K+'HARI_TUTUP_PERAWATAN', K+'KM_PER_TEMPAT_HARI', K+'UTIL_NORMAL']),
 (A5, 'PERMINTAAN DAN TARIF', '^', [K+'PERMINTAAN_KAPASITAS_KM', K+'JARAK_RATA_PENUMPANG', K+'YIELD_KELAS', K+'POTONGAN_KELAS_PCT']),
 (A5, 'LAYANAN TAMBAHAN', '^', [K+'INTENSITAS_NONTARIF', K+'TARIF_NONTARIF']),
 (A5, 'PEMBAYARAN DI MUKA, UANG JAMINAN, DAN PENAGIHAN', '^', [K+'PORSI_TIKET_DIMUKA', K+'REFUND_PCT', K+'MASA_JUAL_KE_BERANGKAT', K+'PUNGUTAN_PENUMPANG_PCT',
                                                              K+'KOMISI_PCT', K+'BIAYA_BAYAR_PCT']),
 (A5, 'JAM ORANG DAN JAM ALAT', '^', [K+'PORSI_BERSAMA_E5']),
 (A5, 'BAHAN DAN ENERGI', '^', [K+'PAKAI_MAKANAN_TAMBAHAN', K+'HARGA_MAKANAN', K+'STOK_MAKANAN']),
 (A5, 'KONSESI', '^', [K+'UNIT_LAYANAN_PUBLIK', K+'TARIF_KOMPENSASI', K+'PORSI_KANAL_KOMPENSASI', K+'KOMPENSASI_DITERIMA', K+'KEJADIAN_KOMPENSASI_PENUMPANG',
                       K+'NILAI_KOMPENSASI_PENUMPANG', K+'ESTIMASI_KONDISI_KEMBALI', K+'DEPOSIT_DIKLAIM_DIHARAPKAN', K+'JAM_OPERASI_BULAN', K+'JAM_SAMPAI_KEMBALI',
                       K+'DISKONTO_KEMBALI', K+'PEKERJAAN_KEMBALI_BAYAR']),
 ('Penjualan ' + S5, 'PEMBAYARAN DI MUKA, UANG JAMINAN, DAN ASET KONTRAK', '^', [K+'TIKET_DIMUKA_NETO']),
 ('Konsesi ' + S5, 'PROVISI PEMELIHARAAN BESAR', '^', [K+'PENYISIHAN_KEMBALI', K+'SIKLUS_SATU_BULAN']),
 ('Konsesi ' + S5, 'KOMPENSASI, DENDA, DAN BIAYA PEMBAYARAN', '^', [K+'KLAIM_KOMPENSASI_PSO']),
 # operasi armada (E6)
 (A6, 'ARMADA DAN HARI SIAP', '^', [K+'UNIT_BARU', K+'WAKTU_SIAP_ARMADA', K+'HARI_LIBUR_ARMADA', K+'PERJALANAN_PER_HARI_SIAP', K+'KAP_TEMPAT_ARMADA', K+'AWAK_PER_UNIT',
                                   K+'PORSI_BERSAMA_E6']),
 (A6, 'LAYANAN DAN TARIF', '^', [K+'JADWAL_PERJALANAN']),
 (A6, 'JARAK DAN BIAYA PERJALANAN', '^', [K+'JARAK_PERJALANAN', K+'POSISI_KOSONG_PCT', K+'MUATAN_PER_PERJALANAN', K+'JASA_PRASARANA_PERJALANAN',
                                         K+'TUNJANGAN_AWAK_PERJALANAN']),
 (A6, 'INPUT OPERASI', '^', [K+'KELOMPOK_INPUT_ARMADA', K+'KONSUMSI_BAHAN_BAKAR', K+'KONSUMSI_KOMPONEN', K+'HARGA_BAHAN_BAKAR_USD', 'L1.1.KURS', K+'HARGA_KOMPONEN',
                            K+'STOK_INPUT_ARMADA']),
 (A6, 'SERVIS, KERUSAKAN, DAN KLAIM', '^', [K+'SERVIS_PER_KM', K+'SERVIS_BULANAN']),
 (A6, 'ASET ARMADA KELOLAAN ENGINE', '^', [K+'PERAWATAN_BERAT_BAYAR', K+'INTERVAL_PERAWATAN_BERAT', K+'SISA_UMUR_DOCKING', K+'HARGA_UNIT_BARU', K+'UMUR_UNIT_BARU']),
 (A6, 'UPAH AWAK', '^', [K+'PREMI_AWAK_PERJALANAN']),
 (A6, 'POOL BIAYA ARMADA, BAGIAN DASAR PER BULAN', '^', [K+'ASURANSI_ARMADA', K+'IZIN_KELAIKAN', K+'SISTEM_OPERASI', K+'HANGAR_BENGKEL', K+'KAP_NORMAL_ARMADA']),
 # lapis umum: porsi uang muka pemasok (tampilan)
 ('Asumsi', 'MODAL KERJA', 'L1.14.UM_PEMASOK', [K+'PORSI_UM_PEMBELIAN', K+'PORSI_DEPOSIT_SEWA', K+'PORSI_DEPOSIT_PERAWATAN']),
 # lapis umum: kapal roro sewa sejak Juli 2026 (aset hak guna dan liabilitas sewa punya saldo pembuka)
 ('Asumsi', 'SALDO AWAL', 'AWAL:L1.11.AKUM', SW('L1.12.ROU')),
 ('Asumsi', 'SALDO AWAL', 'AWAL:L1.12.PINJAMAN', SW('L1.12.LIAB_SEWA')),
 # cek
 ('Cek', MM.BLOK_CEK, None, [K + x for x in CEK_L3]),
 ('Cek', 'HITUNGAN', None, [C + 'O79_' + x for x in CEK_L3]),
]
JUAL = [K+'KOMISI_AGEN', K+'BIAYA_PEMBAYARAN', B(K+'BEBAN_PENJUALAN_KANAL', tebal=1)]
MEMO_IN = [K+'POIN_DIBERIKAN', K+'POIN_DITUKAR', K+'POIN_KEDALUWARSA', K+'NILAI_WAJAR_POIN', K+'PORSI_DITERIMA_DARI_PENGANGKUT', K+'PORSI_DIANGKUT_UNTUK_PENGANGKUT']
UE = [K+'PERJALANAN', K+'PENUMPANG_MODEL', K+'FAKTOR_MUAT', K+'UTILISASI_ARMADA', K+'PDPT_TOTAL', K+'HPP_TOTAL', K+'PDPT_PER_PERJALANAN', K+'HPP_PER_PERJALANAN',
      K+'BAHAN_BAKAR_PER_PERJALANAN', K+'PRASARANA_PER_PERJALANAN', K+'AWAK_PER_PERJALANAN', K+'PERAWATAN_PER_PERJALANAN', K+'KEPEMILIKAN_PER_PERJALANAN',
      B(K+'LABA_KOTOR_PER_PERJALANAN', tebal=1), K+'PENJUALAN_PER_PERJALANAN', K+'PDPT_TAMBAHAN_PER_PENUMPANG', K+'DI_BAWAH_LABA_KOTOR', K+'BUNGA_ARMADA', K+'KURS_LINDUNG']
FM = [K+'F_PENUMPANG', K+'F_BARANG', K+'F_KEDALUWARSA', K+'F_KOMPENSASI', K+'F_TAMBAHAN', K+'F_LOYALITAS', K+'F_BIAYA_REFUND', K+'F_BAHAN_BAKAR', K+'F_PRASARANA',
      K+'F_AWAK', K+'F_PERAWATAN', K+'F_PENYUSUTAN_PERAWATAN', K+'F_PENYUSUTAN', K+'F_PENYISIHAN_KEMBALI', K+'F_KOMPENSASI_PENUMPANG', K+'F_KOMISI', K+'F_BIAYA_BAYAR',
      K+'F_BUNGA', K+'F_KURS', K+'F_ANTARPENGANGKUT']
FS = [K+'F_UANG_MUKA_TIKET', K+'F_PUNGUTAN', K+'F_PIUT_SUBSIDI', K+'F_ROU', K+'F_LIAB_SEWA', K+'F_KOMPONEN_BERAT', K+'F_PROVISI_KEMBALI', K+'F_DEPOSIT_PERAWATAN',
      K+'F_UM_PEMBELIAN', K+'F_DEPOSIT_SEWA', K+'F_PINJAMAN']
JM = 'POS LAPORAN MENURUT LAPIS KHUSUS (MEMO)'
SISIP_BLOK = [('Penjualan ' + S5, 'PENDAPATAN PER KANAL', ('BEBAN PENJUALAN KANAL (LAPIS KHUSUS)', JUAL)),
              ('Unit Economics', '^', (JM, FM + FS)), ('Unit Economics', JM, ('PER PERJALANAN (LAPIS KHUSUS)', UE)),
              ('Unit Economics', 'PER PERJALANAN (LAPIS KHUSUS)', ('ISIAN MEMO LOYALITAS DAN ANTARPENGANGKUT (LAPIS KHUSUS)', MEMO_IN))]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
BULANAN = {K + x for x in ('KAP_TEMPAT_TERPASANG TEMPAT_TUTUP_PERAWATAN HARI_TUTUP_PERAWATAN PERMINTAAN_KAPASITAS_KM HARGA_MAKANAN KOMPENSASI_DITERIMA '
                           'KEJADIAN_KOMPENSASI_PENUMPANG JAM_OPERASI_BULAN PEKERJAAN_KEMBALI_BAYAR PORSI_UM_PEMBELIAN PORSI_DEPOSIT_SEWA PORSI_DEPOSIT_PERAWATAN '
                           'POIN_DIBERIKAN POIN_DITUKAR POIN_KEDALUWARSA JADWAL_PERJALANAN MUATAN_PER_PERJALANAN WAKTU_SIAP_ARMADA HARGA_BAHAN_BAKAR_USD '
                           'PERAWATAN_BERAT_BAYAR UNIT_BARU UNIT_LAYANAN_PUBLIK PORSI_BERSAMA_E5 PORSI_BERSAMA_E6 YIELD_KELAS').split()} | {'L1.1.KURS', 'L1.8.PROMOSI_DASAR'}
TOTAL = {K + x: '' for x in ('KAP_TEMPAT_TERPASANG TEMPAT_TUTUP_PERAWATAN HARI_TUTUP_PERAWATAN KM_PER_TEMPAT_HARI JARAK_RATA_PENUMPANG YIELD_KELAS MASA_JUAL_KE_BERANGKAT '
                             'TARIF_NONTARIF HARGA_MAKANAN STOK_MAKANAN TARIF_KOMPENSASI NILAI_KOMPENSASI_PENUMPANG ESTIMASI_KONDISI_KEMBALI DEPOSIT_DIKLAIM_DIHARAPKAN '
                             'JAM_SAMPAI_KEMBALI SIKLUS_SATU_BULAN WAKTU_SIAP_ARMADA HARI_LIBUR_ARMADA PERJALANAN_PER_HARI_SIAP KAP_TEMPAT_ARMADA AWAK_PER_UNIT '
                             'JARAK_PERJALANAN MUATAN_PER_PERJALANAN JASA_PRASARANA_PERJALANAN TUNJANGAN_AWAK_PERJALANAN HARGA_BAHAN_BAKAR_USD HARGA_KOMPONEN '
                             'STOK_INPUT_ARMADA SERVIS_PER_KM SERVIS_BULANAN INTERVAL_PERAWATAN_BERAT SISA_UMUR_DOCKING HARGA_UNIT_BARU UMUR_UNIT_BARU '
                             'PREMI_AWAK_PERJALANAN ASURANSI_ARMADA NILAI_WAJAR_POIN').split()}
TOTAL.update({K + x: 'jumlah' for x in ('PERMINTAAN_KAPASITAS_KM KOMPENSASI_DITERIMA KEJADIAN_KOMPENSASI_PENUMPANG JAM_OPERASI_BULAN PEKERJAAN_KEMBALI_BAYAR '
                                        'TIKET_DIMUKA_NETO PENYISIHAN_KEMBALI KLAIM_KOMPENSASI_PSO UNIT_LAYANAN_PUBLIK JADWAL_PERJALANAN PERAWATAN_BERAT_BAYAR UNIT_BARU '
                                        'KOMISI_AGEN BIAYA_PEMBAYARAN BEBAN_PENJUALAN_KANAL POIN_DIBERIKAN POIN_DITUKAR POIN_KEDALUWARSA IZIN_KELAIKAN SISTEM_OPERASI '
                                        'HANGAR_BENGKEL PERJALANAN PENUMPANG_MODEL PDPT_TOTAL HPP_TOTAL DI_BAWAH_LABA_KOTOR BUNGA_ARMADA KURS_LINDUNG').split()})
TOTAL.update({K + x: '' for x in ('FAKTOR_MUAT UTILISASI_ARMADA PDPT_PER_PERJALANAN HPP_PER_PERJALANAN BAHAN_BAKAR_PER_PERJALANAN PRASARANA_PER_PERJALANAN '
                                  'AWAK_PER_PERJALANAN PERAWATAN_PER_PERJALANAN KEPEMILIKAN_PER_PERJALANAN LABA_KOTOR_PER_PERJALANAN PENJUALAN_PER_PERJALANAN '
                                  'PDPT_TAMBAHAN_PER_PENUMPANG').split()})
TOTAL.update({i: 'jumlah' for i in FM}); TOTAL.update({i: 'akhir' for i in FS})
FORMAT = {K+'INTENSITAS_NONTARIF': '0.0000', K+'PAKAI_MAKANAN_TAMBAHAN': '0.00', K+'KONSUMSI_BAHAN_BAKAR': '0.00', K+'KONSUMSI_KOMPONEN': '0.000',
          K+'HARGA_BAHAN_BAKAR_USD': '0.00', 'L1.1.KURS': '#,##0', K+'PERMINTAAN_KAPASITAS_KM': '#,##0', K+'PENUMPANG_MODEL': '#,##0', K+'PERJALANAN': '#,##0',
          K+'FAKTOR_MUAT': '0.0%', K+'UTILISASI_ARMADA': '0.0%', K+'PORSI_UM_PEMBELIAN': '0%', K+'PORSI_DEPOSIT_SEWA': '0%', K+'PORSI_DEPOSIT_PERAWATAN': '0%',
          K+'POIN_DIBERIKAN': '#,##0', K+'POIN_DITUKAR': '#,##0', K+'POIN_KEDALUWARSA': '#,##0'}
LABEL = {E5+'TAMBAH_PROVISI': 'Penyisihan kondisi pengembalian armada sewa', E5+'AKRESI_PROVISI': 'Akresi provisi kondisi pengembalian',
         E5+'SALDO_PROVISI': 'Provisi kondisi pengembalian armada sewa', 'AWAL:'+E5+'SALDO_PROVISI': 'Provisi kondisi pengembalian armada sewa',
         E5+'BEBAN_DENDA': 'Kompensasi penumpang (keterlambatan dan pembatalan)', E5+'PDPT_KOMP_C': 'Pendapatan kompensasi layanan publik per kanal',
         E5+'SALDO_PIUT_KOMP': 'Piutang subsidi pemerintah', 'AWAL:'+E5+'SALDO_PIUT_KOMP': 'Piutang subsidi pemerintah', 'L1.1.KURS': 'Kurs Rp per USD',
         # pos laporan blok konsesi engine dipakai untuk PSO, kondisi pengembalian, dan kompensasi penumpang: label disesuaikan (kode tetap)
         A+'E5_PEML_PERIODIK': 'Penyisihan kondisi pengembalian armada sewa, kapasitas', A+'E5_AKRESI_PROVISI': 'Akresi provisi kondisi pengembalian, kapasitas',
         A+'N_E5_PROVISI_KONS': 'Provisi kondisi pengembalian armada sewa, kapasitas', A+'K_E5_PROVISI_KONS': 'Provisi kondisi pengembalian armada sewa, kapasitas',
         A+'E5_DENDA': 'Kompensasi penumpang, kapasitas', A+'E5_PDPT_KOMP': 'Pendapatan kompensasi layanan publik, kapasitas',
         A+'N_E5_N_PIUT_KOMP': 'Piutang subsidi pemerintah, kapasitas', A+'K_E5_N_PIUT_KOMP': 'Piutang subsidi pemerintah, kapasitas',
         A+'E5_PDPT': 'Pendapatan tiket dan angkutan kendaraan, kapasitas', A+'E5_LAYANAN': 'Pendapatan nontarif penumpang, kapasitas',
         A+'E5_HPP': 'Beban pokok penjualan dan layanan penumpang, kapasitas', A+'E6_HPP': 'Beban pokok operasi armada, armada',
         A+'E5_JUAL_KHUSUS': 'Komisi agen dan biaya pembayaran, kapasitas'}
CATATAN = [
 'Data REKAAN. Paket ini TIDAK punya kunci hitung tangan; angka dibuktikan sama dengan mesin hitung sel demi sel dan lolos uji ubah asumsi.',
 'Dua engine dalam satu entitas: penjualan kapasitas (tempat penumpang dan ruang kendaraan x km) dan operasi armada (kapal penumpang dan kapal roro, perjalanan). Satu set laba rugi, neraca, dan arus kas.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Pendapatan semua kanal milik penjualan kapasitas. Armada tidak punya pendapatan; jadwal perjalanan armada dibatasi kapasitas-km terpasang (cek di sheet Cek).',
 'Biaya SDM langsung, SDM tidak langsung, staf, dan penyusutan aset tujuan pabrik (termasuk aset hak guna kapal roro sewa) dibagi ke penjualan dan armada menurut porsi biaya bersama (jumlahnya 100%, cek di sheet Cek).',
 'Kompensasi layanan publik = unit layanan perintis x tarif kompensasi; piutang subsidi berkurang saat kompensasi dicairkan.',
 'Provisi kondisi pengembalian kapal sewa memakai blok provisi engine: penyisihan bulan ini = (estimasi - bagian yang diklaim dari dana perawatan lessor) x jam operasi / jam sampai pengembalian.',
 'Kompensasi penumpang atas keterlambatan dan pembatalan dicatat di pendapatan (beban) lain-lain sebagai denda pelayanan.',
 'Harga bahan bakar dalam USD dikali kurs bulanan.',
 'Overhead tetap dibebankan sampai utilisasi normal; sisanya beban kapasitas menganggur (penjualan dan armada, Februari).',
 'Target stok bulan terakhir memakai pemakaian bulan itu sendiri.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_khusus = dict(BARIS=BARIS, SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(MM.gabung(U, [(E5M, S5, MM.spek(E5M, 'KONSESI')), (E6M, S6, MM.spek(E6M))], _khusus, UT=UT))
JUDUL['Konsesi ' + S5] = 'KOMPENSASI LAYANAN PUBLIK, PROVISI PENGEMBALIAN, DAN KOMPENSASI PENUMPANG (BLOK KONSESI) - ' + S5.upper()


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    MM.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket OPS-79, mesin hitung berdimensi')
