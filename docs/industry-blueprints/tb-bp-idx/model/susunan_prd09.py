"""Susunan workbook PRD-09 (kebun kelapa sawit dan pabrik kelapa sawit rekaan, DUA ENGINE): kebun (engine E4, kohort biologis: blok
tanaman) dan PKS (engine E3, konversi rendemen: TBS menjadi CPO, inti, cangkang, tandan kosong) dalam satu workbook: sheet per engine,
satu set tiga laporan.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e4.py dan
susunan_e3.py (dipakai apa adanya), penggabung multi-engine di susunan_multi.py (lihat MULTI-ENGINE.md; eliminasi penjualan antar-engine
sekali saja oleh gabung). Skenario: data REKAAN tiga bulan `backtest/PRD-09/masukan` (skenario_prd09/tulis_masukan.py). Paket ini TIDAK
punya kunci hitung tangan; buktinya Excel lawan mesin dan uji ubah asumsi (uji_prd09.sh, uji_ubah_prd09.py).
Tidak ditampilkan: cek lapis khusus yang membandingkan dengan data AKTUAL (CEK_CPO_SOUNDING, CEK_TBS_PKS, CEK_TBM_TM); pos memo yang galat
bagi nol di mesin (BIAYA_BIBIT_POKOK di bulan tanpa tanam, HASIL_KG_HA blok TBM).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e3 as E3M, susunan_e4 as E4M, susunan_multi as MM
from susunan_umum import B, C, R, T
from datetime import date

ENTITAS = 'KEBUN DAN PABRIK KELAPA SAWIT REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.PRD09.'
S4, S3 = 'Kebun', 'PKS'                          # nama lini: sheet 'Asumsi Kebun', 'Produksi PKS', dan seterusnya
A4, A3 = 'Asumsi ' + S4, 'Asumsi ' + S3

CEK_L3 = ['CEK_PORSI_BERSAMA', 'CEK_TRANSFER_TBS', 'CEK_TRANSFER_RP']
NAMA_CEK = {'CEK_PORSI_BERSAMA': 'Cek porsi biaya bersama kebun + PKS = 100%', 'CEK_TRANSFER_TBS': 'Cek kg TBS transfer kebun = kg TBS kebun sendiri dibeli PKS',
            'CEK_TRANSFER_RP': 'Cek nilai transfer kebun = pembelian TBS kebun sendiri PKS'}
SATUAN_CEK = {'CEK_PORSI_BERSAMA': '%', 'CEK_TRANSFER_TBS': 'kg'}
BARIS = {C + 'P09_' + x: R(f'BULAT(ABS({K}{x}))', f'{NAMA_CEK[x]} (lapis khusus)', tipe='CEK', **({'satuan': SATUAN_CEK[x]} if x in SATUAN_CEK else {}))
         for x in CEK_L3}
SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 # kebun (E4)
 (A4, 'POPULASI, PERTUMBUHAN, DAN HASIL', '^', [K+'LUAS_BLOK', K+'POKOK_HA', K+'LUAS_TANAM', K+'TANAM_POKOK', K+'UMUR_TANAM', K+'HARGA_BIBIT', K+'AFKIR_BIBIT_PCT',
                                               K+'MORT_POKOK', K+'PORSI_KAPITAL_BLOK', K+'PORSI_TM', K+'LUAS_TBM', K+'LUAS_TM', K+'UMUR_EKONOMIS',
                                               K+'JANJANG_POKOK_HARI', K+'BJR']),
 (A4, 'KANDANG DAN JAM ORANG', '^', [K+'HAMPARAN_BLOK', K+'JML_ANCAK', K+'POKOK_ANCAK', K+'PEMANEN_ANCAK', K+'HK_HA_TAHUN', K+'JAM_PER_HK', K+'JAM_ORANG_POKOK',
                                     K+'BORONG_RAWAT', K+'PREMI_JANJANG', K+'JANJANG_RATA', K+'TARIF_UPAH_POKOK']),
 (A4, 'PAKAN, OBAT, DAN BAHAN', '^', [K+'DOSIS_TAHUN', K+'KONS_BAHAN', K+'HARGA_PUPUK', K+'HARGA_HERBISIDA', K+'DIO_BAHAN_KEBUN']),
 (A4, 'PENJUALAN DAN PERSEDIAAN HASIL', '^', [K+'BAURAN_TBS', K+'PORSI_KANAL_TBS', K+'PORSI_INTERNAL_PKS_SENDIRI', K+'HARGA_TBS_LUAR', K+'HARGA_TRANSFER_TBS',
                                             K+'DIO_TBS_KEBUN']),
 (A4, 'SDM', None, [K+'PORSI_BERSAMA_E4']),
 # PKS (E3)
 (A3, 'PENJUALAN', '^', [K+'VOL_JUAL_CPO', K+'HARGA_CPO', K+'POTONGAN_FFA']),
 (A3, 'KAPASITAS DAN JAM', '^', [K+'LINI_TAHAP', K+'SHIFT_TAHAP', K+'JAM_SHIFT_TAHAP', K+'HENTI_TAHAP', K+'KAP_JAM_TAHAP', K+'JAM_MESIN_KG', K+'ORANG_LINI']),
 (A3, 'RENDEMEN DAN PRODUK IKUTAN', '^', [K+'KOEF_IKUTAN_TAHAP', K+'LOSS_TAHAP', K+'REND_TAHAP', K+'HARGA_IKUTAN_L3', K+'BIAYA_JUAL_IKUTAN', K+'DIO_IKUTAN_L3']),
 (A3, 'PEMAKAIAN BAHAN DAN ENERGI', '^', [K+'PORSI_BAHAN_MASUK', K+'ENERGI_KG']),
 (A3, 'HARGA BAHAN DAN ENERGI', '^', [K+'HARGA_TBS_SENDIRI', K+'HARGA_TBS_PLASMA', K+'POTONGAN_PLASMA', K+'HARGA_EFEKTIF_PLASMA', K+'HARGA_TBS_PIHAK3',
                                      K+'POTONGAN_PIHAK3', K+'HARGA_EFEKTIF_PIHAK3', K+'HARGA_ANGKUT', K+'HARGA_KIMIA_PKS', K+'HARGA_ENERGI_L3']),
 (A3, 'STOK', '^', [K+'DIO_BAHAN_PKS', K+'DIO_JADI_L3', K+'SUSUT_TANGKI']),
 (A3, 'SDM', None, [K+'PORSI_BERSAMA_E3']),
 # cek
 ('Cek', MM.BLOK_CEK, None, [K + x for x in CEK_L3]),
 ('Cek', 'HITUNGAN', None, [C + 'P09_' + x for x in CEK_L3]),
]
UE4 = [K+'BIAYA_TBM_HA', K+'UPKEEP_HA', B(K+'TBM_SALDO', tebal=1), B(K+'TM_SALDO', tebal=1), K+'TM_AMORT', K+'BEBAN_PEMELIHARAAN', K+'BEBAN_PANEN_ANGKUT',
       B(K+'BIAYA_TBS_SENDIRI_KG', tebal=1)]
UE3 = [K+'OER', K+'KER', K+'UTIL_PKS', K+'BIAYA_TBS_CPO', K+'BIAYA_OLAH_KG', K+'KREDIT_PK_KG', B(K+'BIAYA_CPO_KG', **T), B(K+'MARGIN_CPO', tebal=1),
       K+'DA_CPO_KG', K+'HARI_STOK']
RING3 = [K+'BEBAN_OLAH', K+'PERS_TBS', K+'PERS_JADI', K+'UTANG_TBS', B(K+'PENDAPATAN_USAHA', tebal=1)]
SISIP_BLOK = [('Unit Economics', '^', ('PER BLOK TANAMAN', UE4)), ('Unit Economics', 'PER BLOK TANAMAN', ('PER KG CPO', UE3)),
              ('Unit Economics', 'PER KG CPO', ('RINGKASAN KEBUN DAN PKS', RING3))]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
BULANAN = {K + x for x in 'LUAS_BLOK LUAS_TANAM JANJANG_POKOK_HARI HARGA_PUPUK HARGA_TBS_LUAR PORSI_KANAL_TBS VOL_JUAL_CPO HARGA_CPO PORSI_BAHAN_MASUK '
                              'HARGA_TBS_PLASMA HARGA_TBS_PIHAK3'.split()}
_tanpa = 'TANAM_POKOK JAM_ORANG_POKOK BIAYA_TBM_HA LUAS_TBM LUAS_TM KONS_BAHAN UPKEEP_HA JANJANG_RATA TARIF_UPAH_POKOK HARGA_TRANSFER_TBS HARGA_TBS_SENDIRI ' \
         'HARGA_EFEKTIF_PLASMA HARGA_EFEKTIF_PIHAK3 REND_TAHAP OER KER UTIL_PKS BIAYA_OLAH_KG MARGIN_CPO KREDIT_PK_KG BIAYA_CPO_KG BIAYA_TBS_CPO ' \
         'BIAYA_TBS_SENDIRI_KG DA_CPO_KG HARI_STOK PORSI_INTERNAL_PKS_SENDIRI'.split()
TOTAL = {K + x: '' for x in _tanpa}
TOTAL.update({K+'TANAM_POKOK': 'jumlah', K+'TBM_SALDO': 'akhir', K+'TM_SALDO': 'akhir', K+'PERS_TBS': 'akhir', K+'PERS_JADI': 'akhir', K+'UTANG_TBS': 'akhir',
              K+'LUAS_BLOK': 'akhir', K+'LUAS_TANAM': 'jumlah'})
FORMAT = {K+'JAM_ORANG_POKOK': '0.0000000', K+'KONS_BAHAN': '0.0000000', K+'JANJANG_POKOK_HARI': '0.000', K+'JANJANG_RATA': '0.0000', K+'BJR': '0.0',
          K+'DOSIS_TAHUN': '0.00', K+'PEMANEN_ANCAK': '0.00', K+'BORONG_RAWAT': '0.00', K+'TARIF_UPAH_POKOK': '0.000', K+'JAM_MESIN_KG': '0.0000000',
          K+'ENERGI_KG': '0.0000', K+'PORSI_BAHAN_MASUK': '0.0000', K+'HARGA_TRANSFER_TBS': '#,##0.00', K+'HARGA_TBS_SENDIRI': '#,##0.00',
          K+'DIO_TBS_KEBUN': '0.0', K+'DIO_BAHAN_PKS': '0.0', K+'HARI_STOK': '#,##0.0', K+'BIAYA_TBS_SENDIRI_KG': '#,##0.00'}
LABEL = {K+'PORSI_INTERNAL_PKS_SENDIRI': 'Porsi kanal PKS sendiri yang dieliminasi', K+'HAMPARAN_BLOK': 'Hamparan tempat blok (teks)'}
CATATAN = [
 'Data REKAAN. Paket ini TIDAK punya kunci hitung tangan; angka dibuktikan sama dengan mesin hitung sel demi sel dan lolos uji ubah asumsi.',
 'Dua engine dalam satu entitas: kebun kelapa sawit (kohort biologis: blok tanaman belum menghasilkan, menghasilkan muda, prima, tua) dan pabrik kelapa sawit (konversi rendemen TBS menjadi CPO). Satu set laba rugi, neraca, dan arus kas.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Satuan pokok untuk populasi tanaman, janjang untuk hasil, kg untuk TBS dan CPO. Pokok ditanam = luas tanam x pokok per hektare.',
 'Biaya blok tanaman belum menghasilkan dikapitalisasi; biaya blok tanaman menghasilkan langsung menjadi biaya TBS, ditambah amortisasi tanaman menghasilkan atas sisa umur ekonomis.',
 'TBS kebun yang diolah PKS sendiri ditransfer pada harga pokok kebun (harga transfer = biaya per kg TBS). Penjualan internal ini dieliminasi dari pendapatan, beban pokok, utang bahan, dan PPN.',
 'Porsi kanal PKS sendiri diisi sama dengan pembelian TBS kebun sendiri PKS dibagi volume jual TBS kebun; cek transfer kg dan rupiah di sheet Cek.',
 'Biaya SDM, staf, dan penyusutan tujuan pabrik di lapis umum dibagi ke kebun dan PKS menurut porsi biaya bersama (jumlahnya 100%, cek di sheet Cek).',
 'Overhead tetap PKS dibebankan sampai utilisasi normal; sisanya beban kapasitas menganggur (Februari, musim trek).',
 'Target stok bulan terakhir memakai volume bulan itu sendiri.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_khusus = dict(BARIS=BARIS, SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(MM.gabung(U, [(E4M, S4, MM.spek(E4M)), (E3M, S3, MM.spek(E3M))], _khusus, UT=UT))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    MM.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket PRD-09 fase 6, mesin hitung berdimensi')
