"""Susunan workbook PRD-10 (kebun dan pabrik pengolahan hasil perkebunan rekaan, DUA ENGINE): kebun karet, tebu, dan kakao (engine E4,
kohort biologis) dan pabrik karet remah, gula kristal, dan biji kakao kering (engine E3, konversi rendemen) dalam satu workbook: sheet per
engine, satu set tiga laporan.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e4.py dan
susunan_e3.py (dipakai apa adanya), penggabung multi-engine di susunan_multi.py (lihat MULTI-ENGINE.md; eliminasi penjualan antar-engine
sudah ditangani gabung sekali saja). Skenario: data REKAAN tiga bulan `backtest/PRD-10/masukan` (skenario_prd10/tulis_masukan.py).
Paket ini TIDAK punya kunci hitung tangan; buktinya Excel lawan mesin dan uji ubah asumsi (uji_prd10.sh, uji_ubah_prd10.py).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e3 as E3M, susunan_e4 as E4M, susunan_multi as MM
from susunan_umum import B, C, R, T
from datetime import date

ENTITAS = 'KEBUN DAN PABRIK PENGOLAHAN REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K, E3, E4 = 'L3.PRD10.', 'L2.E3.', 'L2.E4.'
S4, S3 = 'Kebun', 'Pabrik'                       # nama lini: sheet 'Asumsi Kebun', 'Produksi Pabrik', dan seterusnya
A4, A3 = 'Asumsi ' + S4, 'Asumsi ' + S3

CEK_L3 = ['CEK_PORSI_BERSAMA', 'CEK_TRANSFER_KARET', 'CEK_TRANSFER_TEBU', 'CEK_TRANSFER_KAKAO', 'CEK_TRANSFER_RP', 'CEK_KARET', 'CEK_GULA', 'CEK_KAKAO']
NAMA_CEK = {'CEK_PORSI_BERSAMA': 'Cek porsi biaya bersama kebun + pabrik = 100%', 'CEK_TRANSFER_KARET': 'Cek kg karet transfer kebun = kg diterima pabrik',
            'CEK_TRANSFER_TEBU': 'Cek kg tebu transfer kebun = kg diterima pabrik', 'CEK_TRANSFER_KAKAO': 'Cek kg kakao transfer kebun = kg diterima pabrik',
            'CEK_TRANSFER_RP': 'Cek nilai transfer kebun = pembelian bahan sendiri pabrik', 'CEK_KARET': 'Cek kg karet masuk = karet remah + susut olah',
            'CEK_GULA': 'Cek gula produksi = gula pabrik + gula petani', 'CEK_KAKAO': 'Cek kg biji basah x rendemen = biji kering'}
SATUAN_CEK = {'CEK_PORSI_BERSAMA': '%', 'CEK_TRANSFER_RP': 'Rp'}
BARIS = {C + 'P10_' + x: R(f'BULAT(ABS({K}{x}))', f'{NAMA_CEK[x]} (lapis khusus)', tipe='CEK', satuan=SATUAN_CEK.get(x, 'kg')) for x in CEK_L3}
SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 # kebun (E4)
 (A4, 'POPULASI, PERTUMBUHAN, DAN HASIL', '^', [K+'LUAS_BLOK', K+'KEPADATAN', K+'LUAS_TANAM', K+'POPULASI_MASUK', K+'UMUR_TANAM', K+'BIBIT_HARGA', K+'MORT_POPULASI',
                                               K+'PORSI_KAPITAL_BLOK', K+'PORSI_PRODUKTIF_BLOK', K+'UMUR_EKONOMIS', K+'TARGET_HASIL', K+'BERAT_PER_HASIL',
                                               K+'PERTUMBUHAN_TEBU', K+'PORSI_TEBANG']),
 (A4, 'KANDANG DAN JAM ORANG', '^', [K+'HAMPARAN_BLOK', K+'JML_PLOT', K+'POPULASI_PLOT', K+'PEKERJA_PLOT', K+'HK_HA_TAHUN', K+'JAM_PER_HK', K+'JAM_ORANG_POPULASI',
                                    K+'BORONG_RAWAT', K+'PREMI_KG', K+'KG_RATA', K+'TARIF_UPAH_POPULASI']),
 (A4, 'PAKAN, OBAT, DAN BAHAN', '^', [K+'DOSIS_TAHUN', K+'KONS_BAHAN', K+'HARGA_PUPUK', K+'HARGA_PESTISIDA', K+'DIO_BAHAN_KEBUN']),
 (A4, 'PENJUALAN DAN PERSEDIAAN HASIL', '^', [K+'BAURAN_HASIL_KEBUN', K+'BAURAN_TEBANG', K+'PORSI_KANAL_KEBUN', K+'PORSI_INTERNAL_PABRIK_SENDIRI', K+'HARGA_JUAL_LUAR',
                                             K+'HARGA_TRANSFER_KARET', K+'HARGA_TRANSFER_TEBU', K+'HARGA_TRANSFER_KAKAO', K+'DIO_HASIL_KEBUN']),
 (A4, 'SDM', None, [K+'PORSI_BERSAMA_E4']),
 # pabrik (E3)
 (A3, 'PENJUALAN', '^', [K+'VOL_JUAL_OLAHAN', K+'HARGA_OLAHAN', K+'POTONGAN_MUTU']),
 (A3, 'KAPASITAS DAN JAM', '^', [K+'LINI_TAHAP', K+'SHIFT_TAHAP', K+'JAM_SHIFT_TAHAP', K+'HENTI_TAHAP', K+'KAP_JAM_TAHAP', K+'JAM_MESIN_KG', K+'ORANG_LINI']),
 (A3, 'RENDEMEN DAN PRODUK IKUTAN', '^', [K+'REND_TAHAP', K+'KOEF_IKUTAN_TAHAP', K+'HARGA_IKUTAN_L3', K+'BIAYA_JUAL_IKUTAN', K+'DIO_IKUTAN_L3']),
 (A3, 'PEMAKAIAN BAHAN DAN ENERGI', '^', [K+'PORSI_BAHAN_MASUK', K+'KEMASAN_KG', K+'PENOLONG_KG', K+'ENERGI_KG']),
 (A3, 'HARGA BAHAN DAN ENERGI', '^', [K+'HARGA_BAHAN_SENDIRI_KARET', K+'HARGA_BAHAN_SENDIRI_TEBU', K+'HARGA_BAHAN_SENDIRI_KAKAO', K+'HARGA_BASAH_KARET', K+'KKK_PCT',
                                      K+'HARGA_KERING_KARET', K+'HARGA_BASAH_KAKAO', K+'PORSI_PETANI', K+'HARGA_GULA_REF', K+'REND_GULA', K+'HARGA_TEBU_RAKYAT',
                                      K+'HARGA_JASA_TEBANG', K+'HARGA_PENOLONG', K+'HARGA_KEMASAN', K+'HARGA_ENERGI_L3']),
 (A3, 'STOK', '^', [K+'DIO_BAHAN_PABRIK', K+'DIO_JADI_L3', K+'SUSUT_GUDANG']),
 (A3, 'SDM', None, [K+'PORSI_BERSAMA_E3']),
 ('Produksi ' + S3, 'MUTASI BAHAN', None, [K+'PERS_BAHAN_PETANI', K+'UTANG_PETANI', K+'UTANG_TEBU_RAKYAT']),
 ('Produksi ' + S3, 'RENCANA PRODUKSI', None, [K+'GULA_PETANI', K+'GULA_PABRIK']),
 # cek
 ('Cek', MM.BLOK_CEK, None, [K + x for x in CEK_L3]),
 ('Cek', 'HITUNGAN', None, [C + 'P10_' + x for x in CEK_L3]),
]
UE4 = [K+'UPKEEP_HA', K+'HASIL_KG_HA', K+'BEBAN_KEBUN', B(K+'KEBUN_SALDO', tebal=1)]
UE3 = [K+'BAHAN_KG', K+'BIAYA_OLAH_KG', K+'KREDIT_SAMPING_KG', B(K+'BIAYA_KG', **T), B(K+'MARGIN_KG', tebal=1), K+'RENDEMEN_KUM', K+'HARI_STOK', K+'MODAL_KERJA_PERS',
       K+'UTIL_PABRIK', K+'DA_KG']
RING = [K+'BEBAN_SADAP_PANEN', K+'BEBAN_OLAH_ENERGI', K+'PDPT_SAMPING', K+'PERS_JADI']
SISIP_BLOK = [('Unit Economics', '^', ('PER BLOK KEBUN', UE4)), ('Unit Economics', 'PER BLOK KEBUN', ('PER KG PRODUK OLAHAN', UE3)),
              ('Unit Economics', 'PER KG PRODUK OLAHAN', ('RINGKASAN KEBUN DAN PABRIK', RING))]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
BULANAN = {K + x for x in 'LUAS_BLOK LUAS_TANAM TARGET_HASIL PERTUMBUHAN_TEBU PORSI_TEBANG HARGA_PUPUK PORSI_KANAL_KEBUN HARGA_JUAL_LUAR VOL_JUAL_OLAHAN '
                              'PORSI_BAHAN_MASUK HARGA_BASAH_KARET HARGA_BASAH_KAKAO HARGA_GULA_REF'.split()}
_tanpa = 'POPULASI_MASUK JAM_ORANG_POPULASI KONS_BAHAN KG_RATA TARIF_UPAH_POPULASI PORSI_INTERNAL_PABRIK_SENDIRI HARGA_TRANSFER_KARET HARGA_TRANSFER_TEBU ' \
         'HARGA_TRANSFER_KAKAO HARGA_BAHAN_SENDIRI_KARET HARGA_BAHAN_SENDIRI_TEBU HARGA_BAHAN_SENDIRI_KAKAO HARGA_KERING_KARET REND_GULA HARGA_TEBU_RAKYAT ' \
         'UPKEEP_HA HASIL_KG_HA KEBUN_SALDO BAHAN_KG BIAYA_OLAH_KG KREDIT_SAMPING_KG BIAYA_KG MARGIN_KG RENDEMEN_KUM HARI_STOK MODAL_KERJA_PERS UTIL_PABRIK DA_KG ' \
         'PERS_JADI PERS_BAHAN_PETANI UTANG_PETANI UTANG_TEBU_RAKYAT'.split()
TOTAL = {K + x: '' for x in _tanpa}
TOTAL.update({K+'POPULASI_MASUK': 'jumlah', K+'KEBUN_SALDO': 'akhir', K+'PERS_JADI': 'akhir', K+'PERS_BAHAN_PETANI': 'akhir', K+'UTANG_PETANI': 'akhir',
              K+'UTANG_TEBU_RAKYAT': 'akhir', K+'GULA_PETANI': 'jumlah', K+'GULA_PABRIK': 'jumlah'})
FORMAT = {K+'JAM_ORANG_POPULASI': '0.0000000', K+'KONS_BAHAN': '0.0000000', K+'TARGET_HASIL': '0.0000', K+'KG_RATA': '#,##0.0000', K+'TARIF_UPAH_POPULASI': '#,##0.0000',
          K+'BORONG_RAWAT': '#,##0.00', K+'JAM_MESIN_KG': '0.0000000', K+'ENERGI_KG': '0.0000', K+'KEMASAN_KG': '0.0000', K+'PENOLONG_KG': '0.000',
          K+'REND_GULA': '0.0000', K+'HARGA_TRANSFER_KARET': '#,##0.00', K+'HARGA_TRANSFER_TEBU': '#,##0.00', K+'HARGA_TRANSFER_KAKAO': '#,##0.00',
          K+'HARGA_BAHAN_SENDIRI_KARET': '#,##0.00', K+'HARGA_BAHAN_SENDIRI_TEBU': '#,##0.00', K+'HARGA_BAHAN_SENDIRI_KAKAO': '#,##0.00',
          K+'HARGA_TEBU_RAKYAT': '#,##0.00', K+'HARI_STOK': '#,##0.0', K+'HASIL_KG_HA': '#,##0.0', K+'PORSI_BAHAN_MASUK': '0.000', K+'PORSI_KANAL_KEBUN': '0.000000'}
LABEL = {K+'PORSI_INTERNAL_PABRIK_SENDIRI': 'Porsi kanal pabrik sendiri yang dieliminasi', K+'HAMPARAN_BLOK': 'Hamparan tempat kohort (teks)'}
CATATAN = [
 'Data REKAAN. Paket ini TIDAK punya kunci hitung tangan; angka dibuktikan sama dengan mesin hitung sel demi sel dan lolos uji ubah asumsi.',
 'Dua engine dalam satu entitas: kebun (kohort biologis: karet belum menghasilkan dan menghasilkan, tebu tanaman pertama dan keprasan, kakao menghasilkan) '
 'dan pabrik pengolahan (konversi rendemen: karet remah, gula kristal, biji kakao kering). Satu set laba rugi, neraca, dan arus kas.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Populasi karet dan kakao dalam pokok, tebu dalam hektare. Populasi masuk = luas ditanam x kepadatan.',
 'Hasil kebun yang diolah pabrik sendiri ditransfer pada harga pokok kebun (harga transfer = biaya per kg hasil). Penjualan internal ini dieliminasi '
 'dari pendapatan, beban pokok, utang bahan, dan PPN.',
 'Porsi bahan kebun sendiri di pabrik diisi dari pasokan kebun; porsi kanal pabrik sendiri = pembelian bahan sendiri pabrik dibagi volume jual hasil kebun; cek transfer di sheet Cek.',
 'Biaya SDM dan penyusutan pabrik lapis umum dibagi ke kebun dan pabrik menurut porsi biaya bersama (jumlahnya 100%, cek di sheet Cek).',
 'Biaya blok belum menghasilkan dan petak tebu dikapitalisasi ke aset biologis; blok menghasilkan diamortisasi sepanjang sisa umur ekonomis.',
 'Harga tebu rakyat = porsi bagi hasil petani x rendemen gula x harga gula acuan; harga karet petani per kg kering = harga basah / kadar karet kering.',
 'Tahap pabrik yang tidak dilalui suatu produk diisi rendemen 1 tanpa jam mesin, jam orang, dan energi.',
 'Overhead tetap dibebankan sampai utilisasi normal; sisanya beban kapasitas menganggur.',
 'Target stok bulan terakhir memakai volume bulan itu sendiri.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_khusus = dict(BARIS=BARIS, SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(MM.gabung(U, [(E4M, S4, MM.spek(E4M)), (E3M, S3, MM.spek(E3M))], _khusus, UT=UT))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    MM.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket PRD-10 fase 6, mesin hitung berdimensi')
