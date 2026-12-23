"""Susunan workbook PRD-13 (usaha produksi dan pengolahan benih rekaan dengan penangkar kontrak): lapis khusus dan skenario, di atas lapis umum dan engine E1.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e1.py
(blok biaya proses dikapitalisasi dan susut penanganan ditambahkan di sana untuk paket ini).
Skenario: data REKAAN tiga bulan `backtest/PRD-13/masukan` (skenario_prd13/tulis_masukan.py). Paket ini TIDAK punya kunci hitung tangan.
Baris AKTUAL lapis khusus (stok opname, terima cabang, dalam perjalanan, kg retur aktual) dan baris CEK yang merujuknya tidak ditampilkan: semua bulan berstatus BP.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e1 as E1
from susunan_umum import A, B, R, T
from datetime import date

ENTITAS = 'USAHA BENIH REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.PRD13.'
E = 'L2.E1.'

# uang muka penangkar mengisi sel engine yang bersaldo pembuka: dijadikan rumus supaya kolom awalnya memuat saldo 31 Des (pola OPS-31)
BARIS = {E+'UM_PRINSIPAL': dict(tipe='RUMUS', rumus='L3.PRD13.UANG_MUKA_PENANGKAR[r]')}
SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'PENJUALAN', '^', [K+'PERMINTAAN_KG', K+'HARGA_DAFTAR', K+'DISKON_PELANGGAN', K+'TINGKAT_RETUR', K+'DAYA_KECAMBAH_RETUR']),
 ('Asumsi', 'PEMBELIAN DAN STOK', '^', [K+'LUAS_KONTRAK', K+'YIELD_RENCANA', K+'LUAS_LOLOS', K+'HARGA_KONTRAK_KG', K+'HARGA_HARIAN_KG', K+'KADAR_AIR_TERIMA',
                                        K+'KADAR_AIR_STANDAR', K+'KADAR_AIR_AWAL', K+'KADAR_AIR_AKHIR', K+'RENDEMEN_SORTASI', K+'ENERGI_KG', K+'PERLAKUAN_KG',
                                        K+'KEMASAN_KG', K+'ANGKUT_PINDAH_KG', K+'RUSAK_TERIMA_PCT', K+'KURANG_TERIMA_PCT', K+'LEAD_TIME_PRINSIPAL', K+'SIKLUS_PESAN_SKU',
                                        K+'HARI_PENGAMAN_DASAR', K+'HARI_STOK_TAMBAH', K+'SELISIH_OPNAME_PCT', K+'HAPUS_KADALUWARSA', K+'PORSI_LEWAT_UMUR',
                                        K+'DAYA_KECAMBAH_PCT', K+'DAYA_MINIMUM_PCT', K+'NRV_POTONGAN', K+'KG_KIRIM_CABANG']),
 ('Asumsi', 'PRINSIPAL', '^', [K+'UANG_MUKA_KONTRAK', K+'BENIH_SUMBER_KG', K+'HARGA_BENIH_SUMBER']),
 ('Penjualan', 'PENDAPATAN', None, [K+'RETUR_RP', K+'PORSI_KANAL']),
 ('Operasi', 'RENCANA PEMBELIAN DAN STOK UNIT', '^', [K+'PENGAMAN_TOTAL', K+'SELISIH_TERIMA', K+'SUSUT_KERING', K+'RENDEMEN_PROSES', K+'SUSUT_PROSES_HITUNG']),
 ('Operasi', 'RENCANA PEMBELIAN DAN STOK UNIT', None, [K+'USULAN_BELI', K+'TITIK_PESAN_SKU', K+'LAJU_JUAL_HARI', K+'HARI_STOK']),
 ('Operasi', 'NILAI PEMBELIAN DAN PENGURANGNYA', '^', [K+'TARGET_PRODUKSI', K+'LOLOS_SERT', K+'KG_CALON_BENIH', K+'PORSI_KONTRAK', K+'FAKTOR_KERING',
                                                      K+'HARGA_BELI_BASAH', K+'HARGA_BELI_KERING', K+'BIAYA_PROSES_KG', K+'KEMASAN_ANGKUT_KG', K+'BIAYA_MASUK_KG']),
 ('Operasi', 'NILAI PEMBELIAN DAN PENGURANGNYA', None, [K+'NILAI_MASUK', K+'BIAYA_PROSES_RP', K+'UANG_MUKA_PENANGKAR']),
 ('Operasi', 'PERSEDIAAN BARANG DAGANG', None, [K+'PORSI_GAGAL_UJI', K+'PORSI_BERISIKO', K+'NILAI_STOK_BERISIKO', K+'NILAI_SUSUT', K+'NILAI_USANG_BERSIH']),
 ('Cek', 'BATAS OPERASI', None, [K+'CEK_KADAR_AIR_JUAL']),
]
SISIP_BLOK = [
 ('Unit Economics', '^', ('PER KG', [K+'HARGA_NETO_UNIT', B(K+'MARGIN_KOTOR_UNIT', tebal=1), K+'SUSUT_RUSAK_UNIT', K+'KERUGIAN_RETUR_KG', K+'RABAT_PER_UNIT',
                                     K+'HARGA_BELI_NETO', K+'BIAYA_LANDED_CABANG'])),
 ('Unit Economics', 'PER KG', ('MODAL KERJA', [K+'SIKLUS_KAS', K+'UTANG_PEMASOK'])),
]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = set()
SARING = {}
BULANAN = {K + x for x in 'PERMINTAAN_KG HARGA_DAFTAR LUAS_KONTRAK LUAS_LOLOS HARGA_HARIAN_KG UANG_MUKA_KONTRAK BENIH_SUMBER_KG HARI_STOK_TAMBAH KG_KIRIM_CABANG'.split()}
TOTAL = {i: '' for i in [K + x for x in 'HARGA_DAFTAR HARGA_HARIAN_KG LUAS_KONTRAK LUAS_LOLOS HARI_STOK_TAMBAH PENGAMAN_TOTAL SELISIH_TERIMA SUSUT_KERING RENDEMEN_PROSES '
                                         'SUSUT_PROSES_HITUNG TITIK_PESAN_SKU LAJU_JUAL_HARI HARI_STOK LOLOS_SERT PORSI_KONTRAK FAKTOR_KERING HARGA_BELI_BASAH HARGA_BELI_KERING CEK_KADAR_AIR_JUAL '
                                         'BIAYA_PROSES_KG KEMASAN_ANGKUT_KG BIAYA_MASUK_KG PORSI_GAGAL_UJI PORSI_BERISIKO PORSI_KANAL HARGA_NETO_UNIT MARGIN_KOTOR_UNIT '
                                         'SUSUT_RUSAK_UNIT KERUGIAN_RETUR_KG RABAT_PER_UNIT HARGA_BELI_NETO BIAYA_LANDED_CABANG SIKLUS_KAS'.split()]}
TOTAL.update({i: 'akhir' for i in [K + x for x in 'UANG_MUKA_KONTRAK UANG_MUKA_PENANGKAR UTANG_PEMASOK NILAI_STOK_BERISIKO NILAI_USANG_BERSIH'.split()]})
TOTAL.update({i: 'jumlah' for i in [K + x for x in 'TARGET_PRODUKSI KG_CALON_BENIH USULAN_BELI'.split()]})
FORMAT = {K+'HARI_STOK': '0.0', K+'LAJU_JUAL_HARI': '#,##0.00', K+'SIKLUS_KAS': '0.0', K+'LUAS_KONTRAK': '#,##0.0', K+'LUAS_LOLOS': '#,##0.0',
          K+'RABAT_PER_UNIT': '#,##0.00', K+'HARGA_BELI_NETO': '#,##0.00', K+'SUSUT_RUSAK_UNIT': '#,##0.00', K+'KERUGIAN_RETUR_KG': '#,##0.00',
          K+'HARGA_BELI_BASAH': '#,##0.00', K+'HARGA_BELI_KERING': '#,##0.00', K+'MARGIN_KOTOR_UNIT': '#,##0.00', K+'HARGA_NETO_UNIT': '#,##0.00', K+'BIAYA_LANDED_CABANG': '#,##0.00',
          K+'TARGET_PRODUKSI': '#,##0', K+'KG_CALON_BENIH': '#,##0', K+'USULAN_BELI': '#,##0', K+'TITIK_PESAN_SKU': '#,##0'}
LABEL = {K+'NILAI_SUSUT': 'Nilai susut, rusak, dan penghapusan', E+'HARGA_LOKAL': 'Harga beli per kg', E+'UM_PRINSIPAL': 'Uang muka kepada penangkar, saldo akhir bulan',
         'AWAL:'+E+'UM_PRINSIPAL': 'Uang muka kepada penangkar dan pemasok', 'AWAL:'+E+'STOK_UNIT': 'Stok barang (kg)'}
CATATAN = [
 'Data REKAAN. Paket ini TIDAK punya kunci hitung tangan; buktinya Excel lawan mesin hitung dan uji ubah asumsi.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus. Satuan barang adalah kg.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Kg calon benih kontrak = luas tanam kontrak x hasil rencana x (luas lolos sertifikasi / luas kontrak). Porsi kontrak = kg calon benih / kg dibeli, paling tinggi 100%.',
 'Harga beli per kg basah = porsi kontrak x harga kontrak + sisanya x harga harian. Harga per kg setara kering hanya tampilan: susut kadar air sudah mengurangi kg lewat rendemen proses.',
 'Susut pengeringan dan sortasi mengurangi kg layak; nilainya tetap di biaya persediaan. Energi pengeringan dan perlakuan benih dikapitalisasi lewat biaya proses.',
 'Kemasan dan ongkos pindah antar-gudang dikapitalisasi sebagai biaya masuk per kg.',
 'Uang muka penangkar = uang muka kontrak + nilai benih sumber yang diserahkan (saldo akhir bulan).',
 'Porsi stok berisiko = porsi lewat umur + porsi gagal uji daya kecambah; dikali potongan NRV menjadi penyisihan.',
 'Persediaan dinilai rata-rata tertimbang bulanan. Biaya gudang dan pengolahan dibebankan ke beban pokok bulan itu; listrik, air, dan pemeliharaan alat punya bagian yang mengikuti jam alat.',
 'Februari puncak musim tanam (mesin pengering baru siap, sewa gudang cabang mulai). Maret permintaan benih turun, sehingga sebagian biaya tetap menjadi kapasitas menganggur.',
 'Stok opname, terima cabang, kg dalam perjalanan, dan kg retur aktual adalah baris aktual: kosong di bulan rencana, sehingga cek pembandingnya tidak ditampilkan.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_rangka = dict(zip(('BARIS', 'BLOK'), UT.lengkapi(*U.rangka(E1.PENDAPATAN, E1.BEBAN_POKOK, E1.PERSEDIAAN, E1.BEBAN_JUAL_LAIN), E1.KEUANGAN_LAIN, E1.ASET_LANCAR_LAIN, E1.LIAB_LAIN)))
_khusus = dict(BARIS=BARIS, SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, LEBUR=LEBUR, SARING=SARING, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(U.gabung(U, _rangka, UT, E1, _khusus))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    U.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket PRD-13 fase 6, mesin hitung berdimensi')
