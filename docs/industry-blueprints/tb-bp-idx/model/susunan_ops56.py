"""Susunan workbook OPS-56 (pusat belanja dan perkantoran sewa rekaan: zona ritel dan zona kantor; penyewa anchor, lini, kantor):
lapis khusus dan skenario, di atas lapis umum dan engine E5.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py, engine di susunan_e5.py (dipakai dengan blok pilihan SEWA:
sewa garis lurus, insentif sewa, properti investasi). Perluasan rangka tiga laporan memakai `perluas` dari susunan_ops40.py.
Skenario: data REKAAN tiga bulan `backtest/OPS-56/masukan` (skenario_ops56/tulis_masukan.py).
Paket ini TIDAK punya kunci hitung tangan. Baris AKTUAL lapis khusus dan baris CEK yang merujuknya tidak ditampilkan: semua bulan berstatus BP.
REVERSION tidak ditampilkan: pembaginya tanpa penjaga, sehingga pasangan zona x penyewa yang tidak ada bernilai galat di mesin.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_e5 as E5
from susunan_umum import A, B, C, T
from susunan_ops40 import perluas
from datetime import date

ENTITAS = 'PUSAT BELANJA DAN PERKANTORAN REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.OPS56.'
E = 'L2.E5.'

SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'KAPASITAS', '^', [K+'NLA', K+'M2_TIDAK_DISEWA']),
 ('Asumsi', 'PERMINTAAN DAN TARIF', '^', [K+'M2_DIMINTA', K+'M2_BARU', K+'HARI_TERLAMBAT', K+'M2_HABIS', K+'M2_DIPERPANJANG', K+'HARI_KOSONG', K+'TARIF_ACUAN',
                                          K+'TARIF_LAMA', K+'TARIF_BARU', K+'PORSI_BARU', K+'MASA_SEWA', K+'BULAN_BEBAS', K+'PORSI_BEBAS_BERJALAN', K+'DISKON_SEWA']),
 ('Asumsi', 'LAYANAN TAMBAHAN', '^', [K+'PORSI_SC', K+'TARIF_SC', K+'PEMAKAIAN_LISTRIK', K+'TARIF_PEMULIHAN', K+'OMZET_M2', K+'PERSEN_OMZET', K+'PORSI_TOR',
                                      K+'KENDARAAN_M2', K+'TARIF_PARKIR', K+'ATRIUM_TERJUAL', K+'TARIF_ATRIUM']),
 ('Asumsi', 'PEMBAYARAN DI MUKA, UANG JAMINAN, DAN PENAGIHAN', '^', [K+'FITOUT_PER_M2', K+'DEPOSIT_BULAN', K+'POTONG_PCT', K+'PORSI_MUKA', K+'BULAN_MUKA', K+'KOMISI_PCT',
                                                                     K+'PEROLEHAN_PROPERTI']),
 ('Asumsi', 'BAHAN DAN ENERGI', '^', [K+'PEMAKAIAN_AIR', K+'HARGA_PEMASOK_LISTRIK', K+'HARGA_AIR', K+'PERAWATAN_PER_M2', K+'HARGA_PERAWATAN']),
 ('Asumsi', 'OVERHEAD OPERASI, BAGIAN DASAR PER BULAN', '^', [K+'LISTRIK_GEDUNG', K+'AIR_GEDUNG', K+'PERAWATAN_ME', K+'PERAWATAN_BANGUNAN', K+'KEBERSIHAN_KEAMANAN',
                                                             K+'ASURANSI_GEDUNG']),
 ('Penjualan', 'KAPASITAS', None, [K+'PUTARAN_BULAN']),
 ('Penjualan', 'PERMINTAAN DAN OKUPANSI', '^', [K+'M2_TUNDA', K+'M2_KOSONG', B(K+'M2_PERMINTAAN', tebal=1)]),
 ('Penjualan', 'PERMINTAAN DAN OKUPANSI', None, [K+'M2_DITOLAK', K+'OKUPANSI_MODEL', K+'RETENSI']),
 ('Penjualan', 'PENDAPATAN KAPASITAS', '^', [K+'TARIF_BERLAKU', B(K+'SEWA_EFEKTIF', tebal=1), K+'TARIF_TAGIH', K+'TARIF_SELISIH_SEWA', K+'CEK_ACUAN']),
 ('Penjualan', 'LAYANAN TAMBAHAN', '^', [K+'TOR_TARIF', K+'ATRIUM_INTENSITAS', K+'ATRIUM_OKUPANSI']),
 ('Penjualan', 'PEMBAYARAN DI MUKA, UANG JAMINAN, DAN ASET KONTRAK', '^', [K+'MUKA_SEWA', K+'INSENTIF_BARU', K+'MASA_INSENTIF_SEWA', K+'DEPOSIT_MASUK', K+'DEPOSIT_KELUAR',
                                                                          K+'DEPOSIT_DIKEMBALIKAN', K+'DEPOSIT_DIPOTONG', K+'KOMISI_AGEN']),
 ('Operasi', 'UPAH LANGSUNG DAN ENERGI', '^', [K+'PEMAKAIAN_LISTRIK_BIAYA']),
 ('Cek', 'BATAS OPERASI', None, [K+'CEK_NILAI']),
]
SISIP_BLOK = [
 ('Penjualan', 'PENDAPATAN PER KANAL', ('PENDAPATAN MENURUT POS', [K + 'F_' + x for x in 'SEWA SC UTILITAS TOR PARKIR'.split()])),
 ('Penjualan', 'PUNGUTAN ATAS NAMA PIHAK KETIGA', ('SALDO MENURUT POS', [K+'NILAI_PROPERTI', K+'F_PROPERTI', K+'F_JAMINAN', K+'F_MUKA', K+'F_PIUTANG'])),
 ('Operasi', 'BEBAN POKOK', ('BEBAN OPERASI GEDUNG', [B(K+'BIAYA_OPS_GEDUNG', tebal=1), K+'F_BEBAN_GEDUNG', K+'PENYUSUTAN_PROPERTI'])),
 ('Unit Economics', 'PER UNIT-WAKTU TERJUAL', ('PER M2 DAN PROPERTI', [K+'PDPT_M2_TERISI', K+'PDPT_PENDUKUNG_M2', K+'OPX_M2', K+'RASIO_PEMULIHAN', B(K+'NOI_BULAN', tebal=1),
                                                                   K+'NOI_M2', K+'IMPLIED_CAP'])),
]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026', 'PER UNIT-WAKTU TERJUAL': 'PER M2-BULAN TERJUAL'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = {K+'TOR_PER_M2'}            # berdimensi t,c; hanya zona ritel yang dipakai TOR_TARIF
HIDUP = set()
SARING = {}
BULANAN = {'L1.8.PROMOSI_DASAR', K+'M2_TIDAK_DISEWA', K+'M2_DIMINTA', K+'M2_BARU', K+'M2_HABIS', K+'M2_DIPERPANJANG', K+'PORSI_BARU', K+'PORSI_BEBAS_BERJALAN',
           K+'DISKON_SEWA', K+'ATRIUM_TERJUAL', K+'HARGA_PERAWATAN', K+'PEROLEHAN_PROPERTI'}
_m2 = 'M2_DIMINTA M2_BARU M2_HABIS M2_DIPERPANJANG M2_TUNDA M2_KOSONG M2_PERMINTAAN M2_DITOLAK'.split()
TOTAL = dict({K + x: 'jumlah' for x in _m2}, **{K + x: '' for x in 'M2_TIDAK_DISEWA NLA PUTARAN_BULAN OKUPANSI_MODEL RETENSI NILAI_PROPERTI F_PROPERTI F_JAMINAN F_MUKA F_PIUTANG'.split()})
TOTAL.update({K+'NILAI_PROPERTI': 'akhir', K+'F_PROPERTI': 'akhir', K+'F_JAMINAN': 'akhir', K+'F_MUKA': 'akhir', K+'F_PIUTANG': 'akhir'})
FORMAT = {K+'PUTARAN_BULAN': '0.0000', K+'PEMAKAIAN_AIR': '0.00', K+'PERAWATAN_PER_M2': '0.00', K+'KENDARAAN_M2': '0.00', K+'ATRIUM_INTENSITAS': '0.000000',
          K+'PEMAKAIAN_LISTRIK': '#,##0.0', K+'PEMAKAIAN_LISTRIK_BIAYA': '#,##0.0', K+'MASA_SEWA': '0', K+'BULAN_BEBAS': '0', K+'BULAN_MUKA': '0', K+'DEPOSIT_BULAN': '0',
          K+'MASA_INSENTIF_SEWA': '0', K+'IMPLIED_CAP': '0.00%', K+'RASIO_PEMULIHAN': '0.0%', E+'JAM_ORANG_UNIT': '0.00', E+'JAM_ALAT_UNIT': '0.00', E+'LUAS_UNIT': '0',
          E+'ENERGI_UNIT': '0.00'}
LABEL = {
 E+'KAP_BULAN': 'Luas tersedia per bulan (m2-bulan)', E+'PERMINTAAN_BP': 'Luas diminta setelah skenario', E+'TERJUAL': 'Luas terisi (m2-bulan)',
 E+'TAGIH': 'Luas ditagih (m2-bulan)', E+'DITOLAK': 'Luas ditolak karena penuh', E+'VOL_OUTPUT_T': 'Luas terisi per zona', E+'UNIT_TERSEDIA': 'Luas tersedia untuk disewa',
 E+'LUAS_T': 'Luas tersedia per zona', E+'PDPT_KOTOR': 'Pendapatan sewa kotor (garis lurus)', E+'PDPT_NETO': 'Pendapatan sewa bersih', E+'TARIF_NETO': 'Sewa bersih per m2 terisi',
 E+'REVPAR': 'Pendapatan sewa per m2 tersedia', E+'PDPT_NETO_KANAL': 'Pendapatan bersih per kategori penyewa', E+'BIAYA_TERJUAL': 'Biaya per m2-bulan terisi',
 E+'BIAYA_TERSEDIA': 'Biaya per m2-bulan tersedia', E+'MARGIN_T': 'Laba kotor per m2-bulan terisi',
 E+'POOL_AIR_TARIF': 'Air dan utilitas fasilitas per m2-bulan terisi', E+'POOL_AIR_GERAK': 'Air dan utilitas fasilitas, mengikuti m2-bulan terisi',
 E+'POOL_LISTRIK_TARIF': 'Listrik area bersama per jam alat', E+'POOL_LISTRIK_GERAK': 'Listrik area bersama, mengikuti jam alat',
 E+'SALDO_DEPOSIT': 'Uang jaminan penyewa', E+'SALDO_MUKA': 'Sewa diterima di muka', E+'ASET_KONTRAK': 'Sewa kantor belum ditagih',
 A+'PDPT': 'Pendapatan sewa', A+'LAYANAN': 'Service charge, utilitas, bagi hasil omzet, parkir, area promosi', A+'HPP': 'Beban pokok sewa',
 A+'JUAL_KHUSUS': 'Komisi agen sewa', A+'N_DEPOSIT': 'Uang jaminan penyewa', A+'K_DEPOSIT': 'Uang jaminan penyewa', A+'N_MUKA_PLG': 'Sewa diterima di muka',
 A+'K_MUKA_PLG': 'Sewa diterima di muka', A+'PDPT_DEPOSIT': 'Uang jaminan dipotong', A+'N_ASET_KONTRAK': 'Sewa kantor belum ditagih',
 A+'K_N_ASET_KONTRAK': 'Sewa kantor belum ditagih', A+'K_N_SEWA_GL': 'Aset sewa garis lurus', A+'K_N_INSENTIF': 'Insentif sewa ditangguhkan',
 C+'KAP': 'Luas ditagih di atas kapasitas', C+'TOLAK': 'Luas ditolak karena penuh',
}
CATATAN = [
 'Data REKAAN. Paket ini TIDAK punya kunci hitung tangan; buktinya Excel lawan mesin hitung dan uji ubah asumsi.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Satuan jual: m2-bulan per zona dan kategori penyewa (putaran = 1 / hari jual). Luas diminta dikurangi luas tertunda serah terima dan luas kosong antarpenyewa.',
 'Permintaan di atas luas tersedia zona dipenuhi pro rata antarkategori; sisanya ditolak (peringatan batas operasi).',
 'Sewa diakui garis lurus: tarif campuran lama dan baru x (masa - bulan bebas) / masa. Tarif ditagih = tarif campuran x (1 - porsi luas dalam masa bebas bulan ini).',
 'Selisih diakui dan ditagih menambah (mengurangi) aset sewa garis lurus. Kontribusi fit-out dibayar ditangguhkan dan diamortisasi selama masa sewa sebagai pengurang pendapatan.',
 'Deposit tiga bulan sewa diterima atas luas perjanjian baru dan perpanjangan; deposit unit yang diserahkan kembali dikembalikan setelah potongan kerusakan (menjadi pendapatan lain).',
 'Komisi agen sewa = persen komisi x masa sewa x nilai sewa luas baru, dibebankan saat perjanjian (beban penjualan khusus); komisi kanal lapis umum kosong.',
 'Service charge, pemulihan listrik, parkir, dan area promosi mengikuti luas terisi. Bagi hasil omzet = maks(0, omzet x persen - sewa efektif) atas porsi luas ritel.',
 'Biaya listrik penyewa memakai kWh yang sama dengan pemulihan, dengan tarif pemasok. Listrik dan perawatan M&E punya bagian yang mengikuti jam alat; air mengikuti m2-bulan terisi.',
 'Properti investasi (tanah dan bangunan) pada harga perolehan di engine; sarana gedung yang disusutkan ada di register aset tetap.',
 'Februari: satu blok ritel direnovasi dan satu penyewa kantor besar keluar; okupansi 76% di bawah okupansi normal 90%, sebagian biaya tetap menjadi kapasitas menganggur.',
 'Baris aktual (daftar unit, okupansi akhir, batas zona, meter, tagihan pemasok, tunggakan) kosong di bulan rencana, sehingga cek pembandingnya tidak ditampilkan.',
 'Cek sewa efektif terhadap tarif acuan adalah memo (dasar target tarif rata-rata), tidak harus nol. Baris cek batas operasi adalah peringatan dan tidak masuk jumlah cek.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_rangka = dict(zip(('BARIS', 'BLOK'), U.rangka(E5.PENDAPATAN + E5.PENDAPATAN_SEWA, E5.BEBAN_POKOK, E5.PERSEDIAAN, E5.BEBAN_JUAL_LAIN)))
_n, _sisip, _blok, _lain = perluas(_rangka['BARIS'], E5.ASET_LANCAR_LAIN + E5.ASET_LANCAR_SEWA, E5.LIAB_LAIN, E5.PL_LAIN)
_np, _sp = E5.properti(dict(_rangka['BARIS'], **_n))
_luas = dict(_lain, BARIS=dict(_n, **_np), SISIP=_sisip + _sp, SISIP_BLOK=_blok)
_khusus = dict(SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, LEBUR=LEBUR, HIDUP=HIDUP, SARING=SARING, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(U.gabung(U, _rangka, E5, _luas, E5.SEWA, _khusus))
LEBUR.discard('L1.15.KEUANGAN')                     # ditampilkan sebagai subtotal di Laba Rugi
BUKA_RUMUS.discard('L1.13.AKUM_OCI')                # saldo pembukanya isian, seperti modal dan saldo laba


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    U.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket OPS-56 fase 6, mesin hitung berdimensi')
