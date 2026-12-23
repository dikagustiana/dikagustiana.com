"""Susunan workbook OPS-53 (jasa manajemen fasilitas terpadu rekaan): lapis khusus dan skenario, di atas lapis umum dan engine E8.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e8.py
(dipakai apa adanya). Skenario: `backtest/OPS-53/masukan`, data rekaan TANPA kunci hitung tangan; bukti workbook adalah Excel
lawan mesin dan uji ubah asumsi. Pembanding aktual lapis khusus (jam orang per lokasi, tugas pemeliharaan selesai, order tambahan
selesai, kartu stok material) tidak ditampilkan karena semua bulan berstatus BP. Cek margin lokasi terhadap laba kotor juga tidak
ditampilkan: selisihnya memang tidak nol (tenaga menganggur, kapasitas menganggur, amortisasi, penagihan ulang dinas).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e8 as E8
from susunan_umum import A, B, R, T
from datetime import date

ENTITAS = 'JASA MANAJEMEN FASILITAS TERPADU REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.OPS53.'
E = 'L2.E8.'

SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'PERMINTAAN, TARIF, DAN POTONGAN', '^', [K+'LUAS_DILAYANI', K+'ORDER_TAMBAHAN', K+'ORDER_TAK_TAGIH', K+'BIAYA_DASAR_UNIT', K+'MARKUP_KONTRAK',
                                                    K+'JAM_POS_KOSONG', K+'POTONGAN_PER_JAM']),
 ('Asumsi', 'TENAGA LANGSUNG PER PERAN', None, [K+'JAM_LEMBUR_LOKASI']),
 ('Asumsi', 'JAM ORANG PER UNIT', '^', [K+'JAM_OPERASI_LOKASI', K+'PRODUKTIVITAS_M2', K+'JAM_TEKNISI_ORDER']),
 ('Asumsi', 'PERALATAN', None, [K+'JAM_ALAT_LINGKUP', K+'ASET_DILAYANI', K+'TUGAS_PER_ASET']),
 ('Asumsi', 'BAHAN HABIS PAKAI', '^', [K+'MATERIAL_UNIT']),
 ('Asumsi', 'PERJALANAN DINAS, SUBKONTRAKTOR, DAN BIAYA LAIN', '^', [K+'BIAYA_SUBKON_UNIT']),
 ('Penjualan', 'VOLUME', '^', [K+'VOL_LAYANAN']),
 ('Penjualan', 'PENDAPATAN', '^', [K+'HARGA_UNIT', K+'NILAI_KONTRAK', K+'POTONGAN_KPI_RP', K+'POTONGAN_KPI_PCT']),
 ('Operasi', 'JAM DIBUTUHKAN DAN UTILISASI', '^', [K+'JAM_UNIT_LOKASI']),
 ('Operasi', 'JAM DIBUTUHKAN DAN UTILISASI', None, [K+'JAM_RENCANA_LOKASI']),
 ('Operasi', 'PERALATAN', None, [K+'TUGAS_TERJADWAL']),
 ('Operasi', 'PEMAKAIAN DAN MUTASI BAHAN', None, [K+'MATERIAL_PER_M2']),
 ('Operasi', 'POOL BIAYA LAYANAN', None, [K+'PENY_LOKASI']),
]
SISIP_BLOK = [
 ('Unit Economics', 'PER UNIT DITAGIH', ('PER LOKASI', [K+'PDPT_LOKASI', K+'BIAYA_ORANG_LOKASI', K+'BIAYA_LOKASI', B(K+'MARGIN_LOKASI', tebal=1)])),
 ('Unit Economics', 'PER LOKASI', ('PEKERJAAN TAMBAHAN', [K+'MARGIN_TAMBAHAN', K+'BIAYA_TAK_TAGIH'])),
 ('Unit Economics', 'PEKERJAAN TAMBAHAN', ('RINGKASAN JASA MANAJEMEN FASILITAS', [K+'PDPT_KONTRAK', K+'PDPT_TAMBAHAN', K+'BEBAN_TIM_LOKASI', K+'BEBAN_MATERIAL',
                                                                          K+'BEBAN_SUBKON', K+'BEBAN_PENY_PERALATAN', K+'PERS_MATERIAL', K+'PIUTANG_FM'])),
]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026', 'PER UNIT DITAGIH': 'PER SATUAN LINGKUP DITAGIH (m2 ATAU ORDER), PER LINGKUP'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = set()
SARING = {}
BULANAN = {K+'LUAS_DILAYANI', K+'ORDER_TAMBAHAN', K+'ORDER_TAK_TAGIH', K+'JAM_POS_KOSONG', K+'JAM_LEMBUR_LOKASI'}
_tarif = 'BIAYA_DASAR_UNIT MARKUP_KONTRAK POTONGAN_PER_JAM JAM_OPERASI_LOKASI PRODUKTIVITAS_M2 JAM_TEKNISI_ORDER JAM_ALAT_LINGKUP ASET_DILAYANI TUGAS_PER_ASET ' \
         'MATERIAL_UNIT BIAYA_SUBKON_UNIT HARGA_UNIT POTONGAN_KPI_PCT JAM_UNIT_LOKASI TUGAS_TERJADWAL'.split()
TOTAL = {K + x: '' for x in _tarif}
TOTAL.update({K + x: 'rumus' for x in 'MATERIAL_PER_M2 MARGIN_TAMBAHAN'.split()})
TOTAL.update({K + x: 'jumlah' for x in 'LUAS_DILAYANI ORDER_TAMBAHAN ORDER_TAK_TAGIH JAM_POS_KOSONG JAM_LEMBUR_LOKASI VOL_LAYANAN NILAI_KONTRAK POTONGAN_KPI_RP '
                                           'JAM_RENCANA_LOKASI PENY_LOKASI PDPT_LOKASI BIAYA_ORANG_LOKASI BIAYA_LOKASI MARGIN_LOKASI BIAYA_TAK_TAGIH PDPT_KONTRAK '
                                           'PDPT_TAMBAHAN BEBAN_TIM_LOKASI BEBAN_MATERIAL BEBAN_SUBKON BEBAN_PENY_PERALATAN'.split()})
TOTAL.update({K + x: 'akhir' for x in 'PERS_MATERIAL PIUTANG_FM'.split()})
_d4 = '0.0000'
FORMAT = {K+'LUAS_DILAYANI': '#,##0', K+'ORDER_TAMBAHAN': '#,##0', K+'ORDER_TAK_TAGIH': '#,##0', K+'VOL_LAYANAN': '#,##0', K+'ASET_DILAYANI': '#,##0',
          K+'TUGAS_PER_ASET': '0.0', K+'TUGAS_TERJADWAL': '#,##0', K+'JAM_OPERASI_LOKASI': '0.0', K+'PRODUKTIVITAS_M2': '#,##0', K+'JAM_TEKNISI_ORDER': '0.0',
          K+'JAM_POS_KOSONG': '#,##0', K+'JAM_LEMBUR_LOKASI': '#,##0', K+'JAM_UNIT_LOKASI': _d4, K+'JAM_ALAT_LINGKUP': _d4, K+'MATERIAL_UNIT': _d4,
          K+'JAM_RENCANA_LOKASI': '#,##0.0', K+'BIAYA_DASAR_UNIT': '#,##0', K+'HARGA_UNIT': '#,##0', K+'BIAYA_SUBKON_UNIT': '#,##0', K+'POTONGAN_PER_JAM': '#,##0',
          K+'MATERIAL_PER_M2': '#,##0.00', K+'MARGIN_TAMBAHAN': '#,##0'}
LABEL = {K+'ORDER_TAMBAHAN': 'Order pekerjaan tambahan masuk', K+'VOL_LAYANAN': 'Volume layanan (m2 kontrak atau order tambahan)',
         K+'JAM_LEMBUR_LOKASI': 'Jam lembur tim lokasi'}
CATATAN = [
 'Data rekaan. Paket ini TIDAK punya kunci hitung tangan; buktinya Excel lawan mesin hitung dan uji ubah asumsi. Status usulan.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Satuan jual dua macam: m2 area dilayani per bulan untuk lingkup kontrak, dan order untuk pekerjaan tambahan. Volume = luas dilayani ditambah order tambahan.',
 'Tarif per satuan = biaya dasar per satuan dikali (1 + markup kontrak). Nilai kontrak bulanan = luas dilayani dikali tarif.',
 'Jam orang per m2 = jam operasi lokasi per hari dikali hari kerja dibagi produktivitas m2 per orang per shift; pekerjaan tambahan memakai jam per order.',
 'Potongan KPI = jam pos kosong dikali potongan per jam, lalu dinyatakan sebagai persen dari pendapatan sesudah diskon dan dibukukan di baris potongan SLA engine.',
 'Semua pasangan lingkup x lokasi diberi pendapatan: persen potongan KPI membagi dengan pendapatan, sehingga pasangan tanpa pendapatan akan membuat laporan galat.',
 'Upah langsung dibebankan ke lingkup sebesar porsi kapasitas orang terserap; sisanya beban tenaga menganggur. Margin per lokasi membagi biaya lingkup menurut volume.',
 'Jumlah margin lokasi tidak sama dengan laba kotor: selisihnya tenaga menganggur, kapasitas menganggur, dan amortisasi, dikurangi penagihan ulang biaya perjalanan.',
 'Kepatuhan pemeliharaan terencana dan pembanding aktual (jam orang per lokasi, tugas selesai, order selesai, kartu stok material, buku besar) tidak ditampilkan karena semua bulan berstatus BP.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_rangka = dict(zip(('BARIS', 'BLOK'), UT.lengkapi(*U.rangka(E8.PENDAPATAN, E8.BEBAN_POKOK, E8.PERSEDIAAN, E8.BEBAN_JUAL_LAIN), **E8.TAMBAH)))
_khusus = dict(SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, LEBUR=LEBUR, SARING=SARING, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(U.gabung(U, _rangka, UT, E8, _khusus))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    U.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket OPS-53, mesin hitung berdimensi')
