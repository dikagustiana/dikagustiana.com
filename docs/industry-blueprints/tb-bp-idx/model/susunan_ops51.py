"""Susunan workbook OPS-51 (sekolah berasrama rekaan: kursi kelas dan tempat tidur asrama; siswa reguler dan siswa beasiswa): lapis khusus dan skenario,
di atas lapis umum dan engine E5.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py, engine di susunan_e5.py (dipakai apa adanya). Perluasan rangka
tiga laporan memakai `perluas` dari susunan_ops40.py, sama dengan paket E5 lain. Skenario: data REKAAN tiga bulan `backtest/OPS-51/masukan`
(skenario_ops51/tulis_masukan.py).
Paket ini TIDAK punya kunci hitung tangan. Baris AKTUAL lapis khusus dan baris CEK yang merujuknya tidak ditampilkan: semua bulan berstatus BP.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_e5 as E5
from susunan_umum import A, B, C, T
from susunan_ops40 import perluas
from datetime import date

ENTITAS = 'SEKOLAH BERASRAMA REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.OPS51.'
E = 'L2.E5.'

SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'KAPASITAS', '^', [K+'ROMBEL_AKTIF', K+'ROMBEL_TAMBAHAN', K+'KURSI_PER_ROMBEL', K+'KAMAR_ASRAMA', K+'BED_PER_KAMAR']),
 ('Asumsi', 'PERMINTAAN DAN TARIF', '^', [K+'SISWA_AWAL', K+'LULUS_PCT', K+'KELUAR_PCT', K+'PENDAFTAR', K+'PORSI_LAYAK', K+'KONVERSI', K+'PENGHUNI_ASRAMA',
                                          K+'TARIF_SPP', K+'UANG_PANGKAL', K+'TAHUN_STUDI', K+'POTONGAN_PCT', K+'TARIF_ASRAMA']),
 ('Asumsi', 'LAYANAN TAMBAHAN', '^', [K+'PARTISIPASI_EKSTRA', K+'PARTISIPASI_KATERING', K+'PEMBELIAN_BUKU', K+'TARIF_EKSTRA', K+'TARIF_KATERING', K+'TARIF_BUKU']),
 ('Asumsi', 'JAM ORANG DAN JAM ALAT', '^', [K+'JAM_PELAJARAN_ROMBEL']),
 ('Asumsi', 'BAHAN DAN ENERGI', '^', [K+'BAHAN_PER_PORSI', K+'HARGA_BAHAN_KATERING', K+'BUKU_PER_PAKET', K+'HARGA_BUKU']),
 ('Asumsi', 'SDM', E+'TARIF_BORONG_Q', [K+'JAM_LEBIH', K+'HONOR_JAM', K+'PELATIH_PER_PESERTA']),
 ('Penjualan', 'KAPASITAS', '^', [K+'KURSI_FISIK', K+'BED_ASRAMA', K+'PUTARAN_BULAN']),
 ('Penjualan', 'PERMINTAAN DAN OKUPANSI', '^', [K+'SISWA_BISA_LANJUT', K+'SISWA_LANJUT', K+'RETENSI', K+'SISWA_BARU', B(K+'SISWA_DIMINTA', tebal=1)]),
 ('Penjualan', 'PENDAPATAN KAPASITAS', '^', [K+'UP_BULAN', K+'TARIF_EFEKTIF']),
 ('Penjualan', 'PENDAPATAN KAPASITAS', None, [K+'SPP_BRUTO', K+'SPP_EFEKTIF']),
 ('Penjualan', 'PEMBAYARAN DI MUKA, UANG JAMINAN, DAN ASET KONTRAK', '^', [K+'UANG_PANGKAL_TERIMA', K+'MASA_PANGKAL']),
 ('Operasi', 'JAM ORANG DAN JAM ALAT', '^', [K+'JAM_GURU_BUTUH', K+'JAM_ORANG_SISWA', K+'HONOR_PER_KURSI', K+'GURU_FTE', K+'SISWA_PER_GURU']),
]
SISIP_BLOK = [
 ('Penjualan', 'PENDAPATAN PER KANAL', ('PENDAPATAN MENURUT POS', [K + 'F_' + x for x in 'SPP PANGKAL KEGIATAN'.split()])),
 ('Penjualan', 'PEMBAYARAN DI MUKA, UANG JAMINAN, DAN ASET KONTRAK', ('SALDO MENURUT POS', [K + 'F_' + x for x in 'MUKA_PANGKAL PIUTANG_SPP GEDUNG'.split()])),
 ('Operasi', 'BEBAN POKOK', ('BEBAN POKOK MENURUT POS', [K + 'F_' + x for x in 'GURU BEBAN_KEGIATAN'.split()])),
 ('Unit Economics', 'PER UNIT-WAKTU TERJUAL', ('PER KURSI DAN PER SISWA', [K+'PDPT_PER_KURSI', K+'BIAYA_PER_KURSI', B(K+'MARGIN_KURSI_TAHUN', tebal=1), K+'BIAYA_GURU_KURSI',
                                                                          K+'PENYUSUTAN_KURSI', K+'PDPT_PER_SISWA', K+'MARGIN_KEGIATAN'])),
]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = {K + x for x in 'DITOLAK_KAPASITAS RASIO_TOLAK OKUPANSI_KURSI OKUPANSI_ASRAMA'.split()} | {'L1.11.NILAI_BUKU'}   # nilai buku per aset dilebur ke F_GEDUNG
HIDUP = {K+'LULUS_PCT'}                            # nol di skenario (tidak ada kelulusan Jan-Mar) tetapi tetap isian hidup
SARING = {}
BULANAN = {K+'ROMBEL_TAMBAHAN', K+'SISWA_AWAL', K+'LULUS_PCT', K+'PENDAFTAR', K+'PENGHUNI_ASRAMA', K+'JAM_LEBIH', K+'PEMBELIAN_BUKU', K+'HARGA_BAHAN_KATERING'}
_ue = 'PDPT_PER_KURSI BIAYA_PER_KURSI MARGIN_KURSI_TAHUN BIAYA_GURU_KURSI PENYUSUTAN_KURSI PDPT_PER_SISWA MARGIN_KEGIATAN'.split()
TOTAL = dict({K + x: 'rumus' for x in _ue + ['RETENSI', 'SPP_EFEKTIF', 'SISWA_PER_GURU']},
             **{K + x: 'jumlah' for x in 'PENDAFTAR SISWA_BARU UANG_PANGKAL_TERIMA SPP_BRUTO JAM_GURU_BUTUH'.split()})
TOTAL.update({K + x: '' for x in 'ROMBEL_TAMBAHAN SISWA_AWAL PENGHUNI_ASRAMA KURSI_FISIK BED_ASRAMA PUTARAN_BULAN SISWA_BISA_LANJUT SISWA_LANJUT SISWA_DIMINTA '
                                 'UP_BULAN TARIF_EFEKTIF MASA_PANGKAL JAM_ORANG_SISWA HONOR_PER_KURSI GURU_FTE'.split()})
FORMAT = {K+'PUTARAN_BULAN': '0.0000', K+'JAM_ORANG_SISWA': '0.00', K+'HONOR_PER_KURSI': '#,##0.00', K+'SISWA_BISA_LANJUT': '#,##0.00', K+'SISWA_LANJUT': '#,##0.00',
          K+'SISWA_BARU': '#,##0.00', K+'SISWA_DIMINTA': '#,##0.00', K+'RETENSI': '0.00%', K+'KELUAR_PCT': '0.0%', K+'LULUS_PCT': '0%', K+'PORSI_LAYAK': '0%', K+'KONVERSI': '0%',
          K+'PARTISIPASI_EKSTRA': '0.00', K+'PARTISIPASI_KATERING': '0.00', K+'PEMBELIAN_BUKU': '0.00', K+'SISWA_PER_GURU': '0.00', K+'UP_BULAN': '#,##0.00',
          K+'TARIF_EFEKTIF': '#,##0.00', K+'SPP_EFEKTIF': '#,##0.00', E+'JAM_ORANG_UNIT': '0.00', E+'JAM_ALAT_UNIT': '0.00', E+'LUAS_UNIT': '#,##0'}
LABEL = {
 E+'KAP_BULAN': 'Kapasitas per bulan (kursi-bulan, tempat tidur-bulan)', E+'PERMINTAAN_BP': 'Siswa dan penghuni diminta setelah skenario', E+'TERJUAL': 'Siswa aktif dan penghuni asrama',
 E+'TAGIH': 'Kursi-bulan dan tempat tidur-bulan ditagih', E+'DITOLAK': 'Calon siswa atau penghuni ditolak karena penuh', E+'VOL_OUTPUT_T': 'Siswa aktif dan penghuni per tipe',
 E+'UNIT_TERSEDIA': 'Kursi dan tempat tidur tersedia', E+'PDPT_KOTOR': 'Pendapatan kotor SPP, uang pangkal, dan asrama', E+'PDPT_NETO': 'Pendapatan bersih SPP, uang pangkal, dan asrama',
 E+'TARIF_NETO': 'Tarif bersih per kursi-bulan atau tempat tidur-bulan terjual', E+'REVPAR': 'Pendapatan per kursi atau tempat tidur tersedia', E+'PDPT_NETO_KANAL': 'Pendapatan bersih per golongan siswa',
 E+'BIAYA_TERJUAL': 'Biaya per kursi-bulan atau tempat tidur-bulan terjual', E+'BIAYA_TERSEDIA': 'Biaya per kursi-bulan atau tempat tidur-bulan tersedia',
 E+'MARGIN_T': 'Laba kotor per kursi-bulan atau tempat tidur-bulan terjual', E+'DIAKUI_MUKA': 'Uang pangkal diperhitungkan', E+'SALDO_MUKA': 'Uang pangkal diterima di muka',
 A+'PDPT': 'Pendapatan SPP, uang pangkal, dan asrama', A+'LAYANAN': 'Pendapatan ekstrakurikuler, katering, buku dan seragam', A+'HPP': 'Beban pokok kelas dan asrama',
 C+'KAP': 'Kursi atau tempat tidur ditagih di atas kapasitas', C+'TOLAK': 'Calon siswa atau penghuni ditolak karena penuh',
}
CATATAN = [
 'Data REKAAN. Paket ini TIDAK punya kunci hitung tangan; buktinya Excel lawan mesin hitung dan uji ubah asumsi.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Satuan jual: kursi-bulan untuk kelas, tempat tidur-bulan untuk asrama (putaran = 1 / hari jual). Permintaan di atas kursi dipenuhi pro rata antargolongan; sisanya ditolak.',
 'Siswa diminta = siswa awal x (1 - lulus) x (1 - keluar) + pendaftar x porsi layak x konversi. Siswa awal Februari dan Maret diisi sama dengan siswa aktif bulan sebelumnya.',
 'Tarif efektif kursi = SPP + uang pangkal dibagi bulan masa studi; potongan berlaku atas tarif efektif. Uang pangkal siswa baru masuk pendapatan diterima di muka dan diperhitungkan rata selama masa studi.',
 'Honor jam lebih guru dibayar per kursi terjual (upah borongan); gaji guru dan pengasuh asrama bulanan lewat SDM langsung, dibagi ke tipe menurut jam orang.',
 'Katering dan ekstrakurikuler mengikuti siswa aktif. Bahan katering dan buku dan seragam lewat persediaan; pelatih ekstrakurikuler dibayar per peserta.',
 'Jasa pendidikan bukan objek PPN: porsi kena PPN dan porsi PPN masukan dikreditkan nol.',
 'Januari: kursi penuh, sebagian calon siswa ditolak. Februari: satu rombel tambahan dibuka. Maret: masa ujian, penghuni asrama turun di bawah okupansi normal sehingga sebagian biaya tetap menjadi kapasitas menganggur.',
 'Baris aktual (kuota daya tampung, sistem akademik, rekonsiliasi virtual account, umur piutang SPP, presensi guru) kosong di bulan rencana, sehingga cek pembandingnya tidak ditampilkan.',
 'Baris cek batas operasi (ditolak, di atas kapasitas, jam orang) adalah peringatan dan tidak masuk jumlah cek.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_rangka = dict(zip(('BARIS', 'BLOK'), U.rangka(E5.PENDAPATAN, E5.BEBAN_POKOK, E5.PERSEDIAAN, E5.BEBAN_JUAL_LAIN)))
_n, _sisip, _blok, _lain = perluas(_rangka['BARIS'], E5.ASET_LANCAR_LAIN, E5.LIAB_LAIN, E5.PL_LAIN)
_luas = dict(_lain, BARIS=_n, SISIP=_sisip, SISIP_BLOK=_blok)
_khusus = dict(SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, LEBUR=LEBUR, HIDUP=HIDUP, SARING=SARING, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(U.gabung(U, _rangka, E5, _luas, _khusus))
LEBUR.discard('L1.15.KEUANGAN')                     # ditampilkan sebagai subtotal di Laba Rugi
BUKA_RUMUS.discard('L1.13.AKUM_OCI')                # saldo pembukanya isian, seperti modal dan saldo laba


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    U.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket OPS-51 fase 6, mesin hitung berdimensi')
