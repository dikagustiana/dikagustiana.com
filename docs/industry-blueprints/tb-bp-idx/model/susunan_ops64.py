"""Susunan workbook OPS-64 (induk usaha dengan penyertaan, investasi nilai wajar, pinjaman kepada entitas anak, dan jasa manajemen
rekaan): lapis khusus dan skenario, di atas lapis umum dan engine E9.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e9.py.
Skenario: back test tiga bulan `backtest/OPS-64/masukan`, yang punya kunci hitung tangan.
Pembanding aktual lapis khusus (laporan investee, harga bursa, GL, rekening koran, konfirmasi, nota bunga) tidak ditampilkan karena
semua bulan berstatus BP. Cek batas alokasi dan hasil diminta tidak ditampilkan karena isiannya kosong di skenario ini.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e9 as E9
from susunan_umum import A, B, R, T
from datetime import date

ENTITAS = 'INDUK USAHA DAN INVESTASI REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.OPS64.'
E = 'L2.E9.'

SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'INVESTEE: KEPEMILIKAN, AKUISISI, DAN PELEPASAN', '^', [K+'LEMBAR_BEREDAR', K+'ANGGARAN_INVESTASI', K+'BIAYA_TRANS_PCT']),
 ('Asumsi', 'INVESTEE: HASIL DAN NILAI', E+'LABA_INVESTEE', [K+'PAYOUT_INVESTEE']),
 ('Asumsi', 'INVESTEE: HASIL DAN NILAI', None, [K+'TERPULIHKAN']),
 ('Asumsi', 'PINJAMAN KEPADA ENTITAS ANAK DAN TITIPAN KAS', E+'LUNAS', [K+'ACUAN_BUNGA', K+'MARGIN_BUNGA']),
 ('Asumsi', 'JASA MANAJEMEN DAN BIAYA PENDUKUNG', '^', [K+'DASAR_FEE', K+'PERSEN_FEE']),
 ('Investee', 'LEMBAR DAN KEPEMILIKAN', '^', [K+'LEMBAR_BELI_MODEL']),
 ('Investee', 'LEMBAR DAN KEPEMILIKAN', None, [K+'PERSEN_DIMILIKI']),
 ('Investee', 'AKUISISI', '^', [K+'TRANS_MODEL']),
 ('Investee', 'DIVIDEN', '^', [K+'DPS_MODEL']),
 ('Investee', 'PENURUNAN NILAI DAN NILAI TERCATAT', E+'NILAI_SEBELUM_PNY', [K+'PENURUNAN_MODEL']),
 ('Hasil Investasi', 'PINJAMAN KEPADA ENTITAS ANAK', '^', [K+'SUKU_MODEL']),
]
SISIP_BLOK = [
 ('Unit Economics', '^', ('HASIL INVESTASI', [K+'HASIL_DIVIDEN', K+'HASIL_TOTAL', K+'HASIL_PORTOFOLIO', K+'RASIO_UTANG_PORTOFOLIO', K+'RASIO_BAYAR_DIVIDEN'])),
 ('Unit Economics', 'HASIL INVESTASI', ('RINGKASAN INVESTASI', [K+'JASA_MANAJEMEN', K+'BUNGA_ANAK_TOTAL', K+'BUNGA_SURAT_DEPOSITO', K+'BAGIAN_LABA_TOTAL', K+'NW_LR_TOTAL',
                                                              K+'LABA_LEPAS_TOTAL', B(K+'PDPT_INVESTASI_USAHA', tebal=1), K+'PENURUNAN_TOTAL', K+'BIAYA_TRANSAKSI_TOTAL',
                                                              K+'BEBAN_POKOK_INVESTASI', B(K+'LABA_KOTOR_INVESTASI', tebal=1), K+'KAS_AKUISISI', K+'NILAI_PENYERTAAN',
                                                              K+'NILAI_INV_NW', K+'POKOK_PINJAMAN_NETO', K+'PIUTANG_DIVIDEN_TOTAL', K+'PIUTANG_BERELASI', K+'UTANG_BERELASI',
                                                              K+'UTANG_INDUK', K+'AKUM_OCI_NW'])),
]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = set()
SARING = {}
BULANAN = {K+'LEMBAR_BEREDAR', K+'ANGGARAN_INVESTASI', K+'PAYOUT_INVESTEE', K+'TERPULIHKAN', K+'DASAR_FEE'}
TOTAL = {i: '' for i in [K + x for x in 'LEMBAR_BEREDAR PERSEN_DIMILIKI SUKU_MODEL HASIL_DIVIDEN HASIL_TOTAL DPS_MODEL'.split()]}
TOTAL.update({K + x: 'rumus' for x in 'HASIL_PORTOFOLIO RASIO_UTANG_PORTOFOLIO RASIO_BAYAR_DIVIDEN'.split()})
TOTAL.update({K + x: 'akhir' for x in 'NILAI_PENYERTAAN NILAI_INV_NW POKOK_PINJAMAN_NETO PIUTANG_DIVIDEN_TOTAL PIUTANG_BERELASI UTANG_BERELASI UTANG_INDUK AKUM_OCI_NW'.split()})
TOTAL.update({K+'LEMBAR_BELI_MODEL': 'jumlah', K+'TERPULIHKAN': ''})
FORMAT = {K+'PERSEN_DIMILIKI': '0.00%', K+'DPS_MODEL': '#,##0.00', K+'LEMBAR_BEREDAR': '#,##0', K+'LEMBAR_BELI_MODEL': '#,##0', K+'HASIL_DIVIDEN': '0.00%', K+'HASIL_TOTAL': '0.00%',
          K+'HASIL_PORTOFOLIO': '0.00%', K+'BIAYA_TRANS_PCT': '0.00%'}
LABEL = {K+'TERPULIHKAN': 'Jumlah terpulihkan (kosong: tanpa uji penurunan nilai)', K+'LEMBAR_BELI_MODEL': 'Lembar dibeli', K+'TRANS_MODEL': 'Biaya transaksi akuisisi',
         K+'DPS_MODEL': 'Dividen per lembar', K+'PENURUNAN_MODEL': 'Penurunan nilai', K+'SUKU_MODEL': 'Suku bunga efektif tahunan', K+'PERSEN_DIMILIKI': 'Persentase kepemilikan'}
KOSONG_SEL = E9.KOSONG_SEL | {K+'TERPULIHKAN'}                   # kosong berarti tanpa uji penurunan nilai, bukan terpulihkan nol
CATATAN = [
 'Data rekaan. Angka sama dengan back test OPS-64 yang punya kunci hitung tangan.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Metode pengukuran tiap investee (BIAYA, EKUITAS, NW_LR, NW_OCI) diisi di daftar anggota, bukan di lembar ini, dan tetap selama horizon.',
 'Harga beli dan jumlah terpulihkan: sel kosong berbeda arti dengan nol. Harga beli kosong berarti tanpa pembelian lembar; jumlah terpulihkan kosong berarti tanpa uji penurunan nilai.',
 'Lembar dibeli = anggaran investasi dibagi harga beli. Biaya transaksi dihitung dari anggaran; dikapitalisasi kecuali untuk investasi nilai wajar melalui laba rugi.',
 'Pelepasan memakai biaya rata-rata atas nilai tercatat awal bulan. Dividen dihitung atas lembar awal bulan; bagian laba atas persentase kepemilikan akhir bulan.',
 'Dividen investee EKUITAS mengurangi nilai tercatat; dividen investee lain menjadi pendapatan. Kas dividen semua metode masuk arus kas operasi.',
 'Pendapatan investasi neto dibagi menurut porsi usaha pokok: sebagian di atas laba usaha, sisanya sesudah beban keuangan.',
 'Saldo investasi (penyertaan, nilai wajar, pinjaman anak neto, piutang dividen) di aset tidak lancar. Titipan kas entitas anak di liabilitas modal kerja.',
 'PPh final disetor sebesar bebannya, sehingga saldo PPh final tetap sebesar saldo pembuka.',
 'Uang muka pelanggan, uang muka pemasok, dan pajak tangguhan diisi sebagai saldo akhir bulan.',
 'Pembanding aktual (register penyertaan dan efek, laporan investee, harga bursa, konfirmasi, nota bunga) tidak ditampilkan karena semua bulan berstatus BP.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_rangka = dict(zip(('BARIS', 'BLOK'), UT.lengkapi(*U.rangka(E9.PENDAPATAN, E9.BEBAN_POKOK, E9.PERSEDIAAN), **E9.TAMBAH)))
_khusus = dict(SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, LEBUR=LEBUR, SARING=SARING, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(U.gabung(U, _rangka, UT, E9, _khusus))
BUKA_RUMUS = BUKA_RUMUS | E9.BUKA_RUMUS                          # saldo tanpa isian pembuka: kolom saldo awal dihitung dari komponennya


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    U.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket OPS-64, mesin hitung berdimensi')
