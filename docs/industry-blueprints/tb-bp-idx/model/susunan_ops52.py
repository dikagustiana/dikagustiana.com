"""Susunan workbook OPS-52 (penyedia tenaga alih daya rekaan): lapis khusus dan skenario, di atas lapis umum dan engine E8.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e8.py
(dipakai apa adanya). Skenario: `backtest/OPS-52/masukan`, data rekaan TANPA kunci hitung tangan; bukti workbook adalah Excel
lawan mesin dan uji ubah asumsi. Pembanding aktual lapis khusus (daftar gaji per klien, daftar akrual THR) tidak ditampilkan
karena semua bulan berstatus BP.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e8 as E8
from susunan_umum import A, B, R, T
from datetime import date

ENTITAS = 'PENYEDIA TENAGA ALIH DAYA REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.OPS52.'
E = 'L2.E8.'

SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'TENAGA LANGSUNG PER PERAN', None, [K+'JAM_LEMBUR_DIBAYAR', K+'JAM_LEMBUR_TERTAGIH']),
 ('Asumsi', 'PERMINTAAN, TARIF, DAN POTONGAN', '^', [K+'POS_KONTRAK', K+'POSISI_KOSONG_HARI', K+'BIAYA_ORANG', K+'MARKUP_FEE', K+'ESKALASI_TARIF', K+'POTONGAN_SLA_PCT']),
 ('Asumsi', 'JAM ORANG PER UNIT', '^', [K+'JAM_PER_SHIFT', K+'SHIFT_PER_BULAN', K+'PORSI_PENGGANTI']),
 ('Asumsi', 'PERALATAN', None, [K+'JAM_ALAT_PENEMPATAN']),
 ('Asumsi', 'BAHAN HABIS PAKAI', '^', [K+'SET_SERAGAM_ORANG']),
 ('Asumsi', 'PERJALANAN DINAS, SUBKONTRAKTOR, DAN BIAYA LAIN', '^', [K+'KANDIDAT_DIPROSES', K+'BIAYA_PER_KANDIDAT', K+'KELUAR_ORANG', K+'PENAMBAHAN_ORANG']),
 ('Penjualan', 'TENAGA DAN JAM TERSEDIA', '^', [K+'HC_PENGGANTI']),
 ('Penjualan', 'VOLUME', '^', [K+'FILL_RATE', K+'ORANG_BULAN']),
 ('Penjualan', 'PENDAPATAN', '^', [K+'IDX_TARIF', K+'HARGA_KONTRAK']),
 ('Operasi', 'JAM DIBUTUHKAN DAN UTILISASI', '^', [K+'JAM_ORANG_BULAN', K+'JAM_TETAP_UNIT', K+'JAM_GANTI_UNIT']),
 ('Operasi', 'JAM DIBUTUHKAN DAN UTILISASI', E+'UTIL_TAGIH', [K+'RASIO_JAM_TAGIH', K+'JAM_LEMBUR_TAK_TAGIH']),
 ('Operasi', 'PEMAKAIAN DAN MUTASI BAHAN', '^', [K+'SERAGAM_UNIT']),
 ('Operasi', 'PERJALANAN DINAS, SUBKONTRAKTOR, DAN BIAYA LAIN', '^', [K+'DITERIMA_ORANG', K+'TURNOVER', K+'BIAYA_REKRUT_ORANG', K+'BIAYA_REKRUT']),
 ('Cek', 'BATAS OPERASI', None, [K+'CEK_LEMBUR']),
]
SISIP_BLOK = [
 ('Unit Economics', 'PER UNIT DITAGIH', ('PER ORANG-BULAN', [K+'BILLING_RATE', K+'POTONGAN_ORANG_BULAN', K+'UPAH_ORANG_BULAN', K+'AKRUAL_THR_ORANG', K+'BIAYA_ORANG_BULAN',
                                                          B(K+'MARGIN_ORANG_BULAN', tebal=1), K+'MARKUP_AKTUAL', K+'CEK_FEE', K+'SELISIH_HARI_KAS'])),
 ('Unit Economics', 'PER ORANG-BULAN', ('RINGKASAN JASA ALIH DAYA', [K+'PDPT_ALIH_DAYA', K+'BEBAN_GAJI_BPJS', K+'BEBAN_THR', K+'BEBAN_SERAGAM', K+'PIUTANG_ALIH_DAYA',
                                                                     K+'LIAB_IMBALAN_PENDEK', K+'UTANG_GAJI_BPJS'])),
]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026', 'PER UNIT DITAGIH': 'PER ORANG-BULAN DITAGIH, PER LINI PENEMPATAN'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = set()
SARING = {}
BULANAN = {K+'POS_KONTRAK', K+'POSISI_KOSONG_HARI', K+'ESKALASI_TARIF', K+'POTONGAN_SLA_PCT', K+'SHIFT_PER_BULAN', K+'KANDIDAT_DIPROSES', K+'KELUAR_ORANG',
           K+'PENAMBAHAN_ORANG', K+'JAM_LEMBUR_DIBAYAR', K+'JAM_LEMBUR_TERTAGIH'}
_tarif = 'BIAYA_ORANG MARKUP_FEE POTONGAN_SLA_PCT JAM_PER_SHIFT SHIFT_PER_BULAN PORSI_PENGGANTI JAM_ALAT_PENEMPATAN SET_SERAGAM_ORANG BIAYA_PER_KANDIDAT ' \
         'ESKALASI_TARIF IDX_TARIF HARGA_KONTRAK FILL_RATE JAM_ORANG_BULAN JAM_TETAP_UNIT JAM_GANTI_UNIT SERAGAM_UNIT HC_PENGGANTI'.split()
TOTAL = {K + x: '' for x in _tarif}
TOTAL.update({K + x: 'rumus' for x in 'RASIO_JAM_TAGIH TURNOVER BIAYA_REKRUT_ORANG BILLING_RATE POTONGAN_ORANG_BULAN UPAH_ORANG_BULAN AKRUAL_THR_ORANG BIAYA_ORANG_BULAN '
                                          'MARGIN_ORANG_BULAN MARKUP_AKTUAL CEK_FEE SELISIH_HARI_KAS'.split()})
TOTAL.update({K + x: 'jumlah' for x in 'POS_KONTRAK POSISI_KOSONG_HARI ORANG_BULAN KANDIDAT_DIPROSES KELUAR_ORANG PENAMBAHAN_ORANG DITERIMA_ORANG BIAYA_REKRUT '
                                           'JAM_LEMBUR_DIBAYAR JAM_LEMBUR_TERTAGIH JAM_LEMBUR_TAK_TAGIH CEK_LEMBUR PDPT_ALIH_DAYA BEBAN_GAJI_BPJS BEBAN_THR BEBAN_SERAGAM'.split()})
TOTAL.update({K + x: 'akhir' for x in 'PIUTANG_ALIH_DAYA LIAB_IMBALAN_PENDEK UTANG_GAJI_BPJS'.split()})
_d1, _d4 = '#,##0.0', '0.0000'
FORMAT = {K+'POS_KONTRAK': '#,##0', K+'POSISI_KOSONG_HARI': '#,##0', K+'ORANG_BULAN': _d1, K+'FILL_RATE': _d4, K+'IDX_TARIF': _d4, K+'HARGA_KONTRAK': '#,##0',
          K+'JAM_PER_SHIFT': '0.0', K+'SHIFT_PER_BULAN': '0.0', K+'JAM_ORANG_BULAN': _d1, K+'JAM_TETAP_UNIT': '#,##0.00', K+'JAM_GANTI_UNIT': '#,##0.00',
          K+'HC_PENGGANTI': '#,##0.00', K+'JAM_ALAT_PENEMPATAN': '0.0', K+'SET_SERAGAM_ORANG': '0.0', K+'SERAGAM_UNIT': _d4, K+'KANDIDAT_DIPROSES': '#,##0',
          K+'KELUAR_ORANG': '#,##0', K+'PENAMBAHAN_ORANG': '#,##0', K+'DITERIMA_ORANG': '#,##0', K+'BIAYA_REKRUT_ORANG': '#,##0', K+'JAM_LEMBUR_DIBAYAR': '#,##0',
          K+'JAM_LEMBUR_TERTAGIH': '#,##0', K+'JAM_LEMBUR_TAK_TAGIH': '#,##0', K+'CEK_LEMBUR': '#,##0', K+'BILLING_RATE': '#,##0', K+'POTONGAN_ORANG_BULAN': '#,##0',
          K+'UPAH_ORANG_BULAN': '#,##0', K+'AKRUAL_THR_ORANG': '#,##0', K+'BIAYA_ORANG_BULAN': '#,##0', K+'MARGIN_ORANG_BULAN': '#,##0', K+'SELISIH_HARI_KAS': '0.0'}
LABEL = {K+'POS_KONTRAK': 'Posisi kontrak (orang)', K+'CEK_FEE': 'Selisih markup kontrak terhadap markup aktual (pembanding, bukan cek nol)'}
CATATAN = [
 'Data rekaan. Paket ini TIDAK punya kunci hitung tangan; buktinya Excel lawan mesin hitung dan uji ubah asumsi. Status usulan.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Satuan jual adalah orang-bulan ditempatkan: posisi kontrak dikali tingkat terisi (1 dikurangi orang-hari kosong dibagi posisi kali hari kalender).',
 'Setiap lini x klien harus punya posisi kontrak: tingkat terisi membagi dengan posisi tanpa penjaga, sehingga sel kosong membuat laporan galat.',
 'Tarif per orang-bulan = biaya per orang kontrak x (1 + markup) x indeks eskalasi klien. Eskalasi diisi pada bulan berlakunya.',
 'Jam per orang-bulan = jam per shift x shift per bulan; porsi pengganti diisi tenaga harian yang jumlahnya dihitung dari jam yang dibutuhkan.',
 'Rekrutmen (kandidat x biaya per kandidat) masuk biaya langsung lain; seragam orang baru masuk resep bahan per orang-bulan.',
 'Lembur dibayar menambah kapasitas tenaga tetap; lembur tertagih belum menambah pendapatan di registry (lihat CATATAN-PAKET).',
 'Upah langsung dibebankan ke lini sebesar porsi kapasitas orang terserap; sisanya beban tenaga menganggur. Faktor serap pool selalu 1 karena tenaga pengganti selalu terpakai penuh.',
 'Selisih markup kontrak terhadap markup aktual adalah pembanding, bukan cek yang harus nol: markup aktual dihitung atas upah terserap per lini.',
 'Pembanding aktual (daftar gaji per klien, daftar akrual THR, absensi, buku besar) tidak ditampilkan karena semua bulan berstatus BP.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

BARIS = {K+'IDX_TARIF': dict(rumus='AWAL(L3.OPS52.IDX_TARIF[c]) * (L1.0.SATU + L3.OPS52.ESKALASI_TARIF[c])')}   # INDEKS_KUMULATIF, pola L1.1.IDX_INFL
BUKA_TETAP = {K+'IDX_TARIF': 1}

_rangka = dict(zip(('BARIS', 'BLOK'), UT.lengkapi(*U.rangka(E8.PENDAPATAN, E8.BEBAN_POKOK, E8.PERSEDIAAN, E8.BEBAN_JUAL_LAIN), **E8.TAMBAH)))
_khusus = dict(BARIS=BARIS, BUKA_TETAP=BUKA_TETAP, SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, LEBUR=LEBUR, SARING=SARING, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(U.gabung(U, _rangka, UT, E8, _khusus))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    U.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket OPS-52, mesin hitung berdimensi')
