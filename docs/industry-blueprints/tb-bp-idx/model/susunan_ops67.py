"""Susunan workbook OPS-67 (agen dan biro perjalanan rekaan): lapis khusus dan skenario, di atas lapis umum dan engine E12.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e12.py.
Skenario: back test tiga bulan `backtest/OPS-67/masukan`, yang punya kunci hitung tangan.
Pembanding aktual lapis khusus (unit terbit, unit disetel) dan cek yang merujuk pembanding aktual tidak ditampilkan karena semua
bulan berstatus BP.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e12 as E12
from susunan_umum import A, B, R, T
from datetime import date

ENTITAS = 'AGEN DAN BIRO PERJALANAN REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.OPS67.'
E = 'L2.E12.'

# isian lapis khusus ditempatkan tepat sesudah baris engine yang diisinya (baris engine itu sendiri tidak tampil)
_isi = {
 'KANAL DAN PERAN': [('PERAN', 'PERAN_KANAL'), ('PELANGGAN_KONTRAK', 'PELANGGAN_KONTRAK_KANAL')],
 'VOLUME, NILAI TRANSAKSI, DAN PENDAPATAN': [('VOL_JUAL', 'VOL_PESANAN'), ('HARGA', 'HARGA_JUAL_UNIT'), ('TAKE_RATE', 'TAKE_RATE_KONTRAK'), ('INSENTIF_PCT', 'INSENTIF_VOLUME_PCT'),
                                             ('LAYANAN_UNIT', 'BIAYA_LAYANAN_UNIT'), ('REFUND_PCT', 'TINGKAT_BATAL'), ('PORSI_KOMISI_BALIK', 'PORSI_KOMISI_DIBALIK')],
 'PROMO, POIN, DAN INSENTIF MITRA': [('PROMO_PCT', 'PROMO_PENGGUNA_PCT'), ('POIN_PCT', 'POIN_TERBIT_PCT'), ('TEBUS_POIN_PCT', 'TEBUS_POIN_L3'), ('HANGUS_POIN_PCT', 'HANGUS_POIN_L3'),
                                     ('INSENTIF_MITRA_PCT', 'INSENTIF_MITRA_L3')],
 'DANA PELANGGAN DAN KEWAJIBAN KEPADA PEMASOK': [('PORSI_KREDIT', 'PORSI_KREDIT_KORPORAT'), ('HARI_REFUND', 'HARI_REFUND_PEMASOK'), ('HARI_TITIP', 'HARI_TITIP_L3'),
                                                 ('HARI_UTANG_PEMASOK', 'HARI_UTANG_PEMASOK_L3'), ('PORSI_PENAMPUNG', 'PORSI_PENAMPUNG_L3'), ('DOMPET_PCT', 'DOMPET_PCT_L3'),
                                                 ('HARI_DOMPET', 'HARI_DOMPET_L3'), ('PUNGUTAN_PCT', 'PUNGUTAN_TIKET_PCT'), ('HARI_SETOR_PUNGUTAN', 'HARI_SETOR_PUNGUTAN_L3'),
                                                 ('HARI_MUKA', 'HARI_MUKA_BAYAR'), ('PORSI_JAMAAH', 'PORSI_JAMAAH_L3')],
 'BLOK KUOTA DAN DEPOSIT': [('KUOTA_MAKS', 'KUOTA_BLOK'), ('HARGA_BELI', 'HARGA_BELI_NET'), ('HANGUS_PCT', 'HANGUS_BLOK_PCT'), ('HARI_STOK_BLOK', 'HARI_STOK_BLOK_L3'),
                            ('PORSI_DEPOSIT', 'PORSI_DEPOSIT_BLOK')],
 'BIAYA LANGSUNG': [('BIAYA_UNIT', 'BIAYA_TUR_KOMPONEN'), ('PIHAK3_UNIT', 'PIHAK3_PER_UNIT'), ('KARTU_PCT', 'BIAYA_KARTU_PCT'), ('KOMP_PCT', 'KOMP_KELUHAN_PCT'),
                    ('SELISIH_PCT', 'SELISIH_TARIF_L3'), ('FRAUD_PCT', 'FRAUD_PCT_L3'), ('HARI_KASBON', 'HARI_KASBON_L3'), ('HARI_UTANG_BIAYA', 'HARI_UTANG_BIAYA_L3')],
 'LAYANAN STAF': [('JAM_LAYANAN_UNIT', 'JAM_LAYANAN_PENAWARAN'), ('HC_HARIAN', 'PEMANDU_HARIAN')],
}
SISIP = [('Asumsi', jd, E + e, [K + k]) for jd, ps in _isi.items() for e, k in ps]  # (sheet, blok, sesudah baris, baris lapis khusus)
SISIP += [
 ('Penjualan', 'VOLUME DAN NILAI TRANSAKSI BRUTO', E+'GTV', [K+'NILAI_BRUTO_PESANAN']),
 ('Unit Economics', 'PER UNIT TERJUAL, PER KANAL', None, [K+'MARGIN_PER_UNIT_L3', K+'TAKE_NETO_L3']),
]
SISIP_BLOK = [
 ('Unit Economics', 'PER UNIT TERJUAL, PER KANAL', ('PER PESERTA DAN TITIK IMPAS', [K+'BIAYA_TUR_PER_UNIT', K+'TITIK_IMPAS_UNIT'])),
 ('Unit Economics', 'PER PESERTA DAN TITIK IMPAS', ('RINGKASAN AGEN PERJALANAN', [
   K+'KOMISI_INSENTIF_TOTAL', K+'PAKET_TOTAL', K+'LAYANAN_TOTAL', K+'PENGURANG_KOMISI_BATAL', B(K+'PDPT_NETO_TOTAL', tebal=1), K+'REFUND_PERAN_AGEN',
   K+'BIAYA_TUR_TOTAL', K+'BIAYA_PIHAK3_TOTAL', K+'BIAYA_PEMBAYARAN_TOTAL', K+'BLOK_HANGUS_TOTAL', K+'KOMPENSASI_TOTAL', K+'SELISIH_TARIF_TOTAL', B(K+'BIAYA_LANGSUNG_TOTAL', tebal=1),
   K+'DANA_PELANGGAN_KAS', K+'UTANG_PEMASOK_TOTAL', K+'DEPOSIT_TOTAL', K+'UM_PEMANDU_TOTAL', K+'PIUT_REFUND_TOTAL', K+'PIUTANG_KORPORAT', K+'DANA_JAMAAH_TOTAL',
   K+'PUNGUTAN_TOTAL', K+'UM_DILEPAS'])),
]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = set()
SARING = {}
BULANAN = {K+'VOL_PESANAN', K+'HARGA_JUAL_UNIT', K+'PROMO_PENGGUNA_PCT'}
TOTAL = {i: '' for i in [K + x for x in 'HARGA_JUAL_UNIT PROMO_PENGGUNA_PCT'.split()]}
TOTAL.update({K + x: 'rumus' for x in 'MARGIN_PER_UNIT_L3 TAKE_NETO_L3 BIAYA_TUR_PER_UNIT TITIK_IMPAS_UNIT'.split()})
TOTAL.update({K + x: 'akhir' for x in 'UM_DILEPAS DANA_PELANGGAN_KAS UTANG_PEMASOK_TOTAL DEPOSIT_TOTAL UM_PEMANDU_TOTAL PIUT_REFUND_TOTAL DANA_JAMAAH_TOTAL PUNGUTAN_TOTAL'.split()})
TOTAL.update({K+'VOL_PESANAN': 'jumlah'})
FORMAT = {K+'MARGIN_PER_UNIT_L3': '#,##0', K+'BIAYA_TUR_PER_UNIT': '#,##0', K+'TITIK_IMPAS_UNIT': '#,##0.0', K+'JAM_LAYANAN_PENAWARAN': '0.00'}
LABEL = {K+'VOL_PESANAN': 'Unit pesanan terkonfirmasi', K+'HARGA_JUAL_UNIT': 'Nilai transaksi per unit', K+'PROMO_PENGGUNA_PCT': 'Promo kepada pengguna akhir',
         K+'UM_DILEPAS': 'Uang muka pelanggan belum berangkat'}
CATATAN = [
 'Data rekaan. Angka sama dengan back test OPS-67 yang punya kunci hitung tangan.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Peran per kanal (agen atau prinsipal) menentukan pengakuan pendapatan: agen mengakui komisi, insentif, dan biaya layanan; prinsipal mengakui penjualan paket bruto dan menanggung blok kuota dan biaya tur.',
 'Peran per kanal dan pelanggan menurut kontrak (isian teks) dibaca saat workbook dibangun dan tidak tampil sebagai sel isian; mengubahnya perlu membangun ulang workbook.',
 'Promo, poin terbit, dan insentif mitra kepada pelanggan menurut kontrak mengurangi pendapatan sampai pendapatan kanal nol; kelebihannya beban penjualan.',
 'Dana pelanggan kanal agen ditampung sebagai dana titipan dan disetor ke pemasok sesudah dipotong komisi; sebagian lewat rekening penampung yang disajikan sebagai kas dibatasi, bukan kas.',
 'Kenaikan kas dibatasi mengurangi arus kas operasi. Dana titipan, dana jamaah, pungutan, dompet, dan uang muka pelanggan ada di liabilitas operasi lain.',
 'Persediaan blok kuota dinilai rata-rata tertimbang bulanan; blok hangus dibebankan ke beban pokok bulan itu.',
 'Pool sistem reservasi punya bagian per unit terjual dan pool pusat layanan per jam layanan; bagian ini dibebankan langsung ke kanal tanpa faktor serap.',
 'Target stok blok dan uang muka pelanggan bulan terakhir memakai volume bulan itu sendiri.',
 'Pembanding aktual (sistem reservasi, rekening koran, konfirmasi pemasok, nota komisi, buku besar, unit terbit dan disetel) tidak ditampilkan karena semua bulan berstatus BP.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_rangka = dict(zip(('BARIS', 'BLOK'), UT.lengkapi(*U.rangka(E12.PENDAPATAN, E12.BEBAN_POKOK, E12.PERSEDIAAN, E12.BEBAN_JUAL_LAIN), **E12.TAMBAH)))
_khusus = dict(SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, LEBUR=LEBUR, SARING=SARING, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(U.gabung(U, _rangka, UT, E12, _khusus))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    U.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket OPS-67, mesin hitung berdimensi')
