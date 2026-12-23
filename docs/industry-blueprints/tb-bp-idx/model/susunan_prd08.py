"""Susunan workbook PRD-08 (tambak dan pabrik pembekuan hasil perairan rekaan, DUA ENGINE): tambak (engine E4, kohort biologis) dan
pabrik pembekuan (engine E3, konversi rendemen) dalam satu workbook: sheet per engine, satu set tiga laporan.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e4.py dan
susunan_e3.py (dipakai apa adanya), penggabung multi-engine di susunan_multi.py (lihat MULTI-ENGINE.md). Skenario: data REKAAN tiga bulan
`backtest/PRD-08/masukan` (skenario_prd08/tulis_masukan.py). Paket ini TIDAK punya kunci hitung tangan; buktinya Excel lawan mesin dan
uji ubah asumsi (uji_prd08.sh, uji_ubah_prd08.py).
Baris penjualan internal di daftar rangka E4 (INTERNAL, HPP_INTERNAL: L1.0.NOL - L2.E4.IF_PDPT_INTERNAL) dibuang dari spek E4, karena
gabung sudah menambah eliminasi gabungan L2.IF.PDPT_INTERNAL; tanpa itu penjualan internal tereliminasi dua kali.
Tidak ditampilkan: cek lapis khusus yang membandingkan dengan data AKTUAL (CEK_KOHORT_TUTUP, CEK_TERIMA, CEK_BIAYA_TAHAP); pos memo yang
galat bagi nol di mesin (BIAYA_BENUR_EKOR, BIAYA_KG_BIOMASSA, BIAYA_MORTALITAS_KG, BIAYA_KG_PANEN); BEBAN_KERUGIAN_BIO (mencampur huruf p dua
engine dalam satu baris lapis khusus; suku E3 bernilai nol di mesin, MESIN.md §3.1).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e3 as E3M, susunan_e4 as E4M, susunan_multi as MM
from susunan_umum import B, C, R, T
from datetime import date

ENTITAS = 'TAMBAK DAN PABRIK PEMBEKUAN REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K, E3, E4 = 'L3.PRD08.', 'L2.E3.', 'L2.E4.'
S4, S3 = 'Tambak', 'Pabrik'                      # nama lini: sheet 'Asumsi Tambak', 'Produksi Pabrik', dan seterusnya
A4, A3 = 'Asumsi ' + S4, 'Asumsi ' + S3

CEK_L3 = ['CEK_PORSI_BERSAMA', 'CEK_TRANSFER_UDANG', 'CEK_TRANSFER_IKAN', 'CEK_TRANSFER_RP', 'CEK_MASSA_LOT']
NAMA_CEK = {'CEK_PORSI_BERSAMA': 'Cek porsi biaya bersama tambak + pabrik = 100%', 'CEK_TRANSFER_UDANG': 'Cek kg udang transfer tambak = kg diterima pabrik',
            'CEK_TRANSFER_IKAN': 'Cek kg ikan transfer tambak = kg diterima pabrik', 'CEK_TRANSFER_RP': 'Cek nilai transfer tambak = pembelian bahan sendiri pabrik',
            'CEK_MASSA_LOT': 'Cek kg bahan segar = produk + ikutan + susut'}
SATUAN_CEK = {'CEK_PORSI_BERSAMA': '%', 'CEK_TRANSFER_UDANG': 'kg', 'CEK_TRANSFER_IKAN': 'kg', 'CEK_MASSA_LOT': 'kg'}
BARIS = {C + 'P08_' + x: R(f'BULAT(ABS({K}{x}))', f'{NAMA_CEK[x]} (lapis khusus)', tipe='CEK', **({'satuan': SATUAN_CEK[x]} if x in SATUAN_CEK else {}))
         for x in CEK_L3}
SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 # tambak (E4)
 (A4, 'POPULASI, PERTUMBUHAN, DAN HASIL', '^', [K+'LUAS_KOLAM', K+'KEPADATAN', K+'TEBAR', K+'ABW_BENUR_G', K+'BOBOT_BENUR', K+'UMUR_PL', K+'HARGA_BENUR',
                                               K+'BENUR_DITOLAK_PCT', K+'MORT_BULANAN', K+'CULL_PANEN_DINI', K+'PORSI_PANEN_KOLAM', K+'PORSI_KAPITAL_KOLAM']),
 (A4, 'KANDANG DAN JAM ORANG', '^', [K+'KOLAM_KOHORT', K+'JML_KOLAM', K+'KAP_EKOR_KOLAM', K+'KOSONG_KOLAM', K+'ORANG_PER_KOLAM', K+'JAM_ORANG_KOLAM']),
 (A4, 'PAKAN, OBAT, DAN BAHAN', '^', [K+'FCR_RENCANA', K+'ADG_G', K+'ADG_KG', K+'KONS_PAKAN', K+'OBAT_EKOR_HARI', K+'PERSIAPAN_M2', K+'DOSIS_PERSIAPAN',
                                     K+'HARGA_PAKAN', K+'HARGA_KAPUR', K+'HARGA_OBAT', K+'DIO_BAHAN_TAMBAK']),
 (A4, 'PENJUALAN DAN PERSEDIAAN HASIL', '^', [K+'BAURAN_PANEN_PRODUK', K+'PORSI_KANAL_PANEN', K+'PORSI_INTERNAL_PABRIK_SENDIRI', K+'HARGA_PASAR_SEGAR',
                                             K+'HARGA_TRANSFER_UDANG', K+'HARGA_TRANSFER_IKAN', K+'DIO_HASIL_SEGAR', K+'SUSUT_HASIL_SEGAR']),
 (A4, 'OVERHEAD PETERNAKAN, BAGIAN DASAR PER BULAN', '^', [K+'UNIT_AERATOR', K+'DAYA_AERATOR', K+'JAM_AERATOR', K+'TARIF_LISTRIK_TAMBAK', K+'LISTRIK_AERATOR']),
 (A4, 'SDM', None, [K+'PORSI_BERSAMA_E4']),
 # pabrik (E3)
 (A3, 'PENJUALAN', '^', [K+'VOL_JUAL_BEKU', K+'HARGA_JUAL_BEKU', K+'POTONGAN_MUTU']),
 (A3, 'KAPASITAS DAN JAM', '^', [K+'LINI_TAHAP', K+'SHIFT_TAHAP', K+'JAM_SHIFT_TAHAP', K+'HENTI_TAHAP', K+'KAP_JAM_TAHAP', K+'JAM_MESIN_KG', K+'ORANG_PER_LINI_TAHAP',
                                 K+'JAM_ORANG_KG', K+'BASIS_UPAH_TAHAP', K+'TARIF_BORONG_TAHAP']),
 (A3, 'RENDEMEN DAN PRODUK IKUTAN', '^', [K+'REND_TAHAP', K+'KOEF_IKUTAN_TAHAP', K+'HARGA_IKUTAN_L3', K+'BIAYA_JUAL_IKUTAN', K+'DIO_IKUTAN_L3']),
 (A3, 'PEMAKAIAN BAHAN DAN ENERGI', '^', [K+'PORSI_BAHAN_MASUK', K+'GLAZING_PCT', K+'GLAZING_PER_KG', K+'KARTON_PER_KG', K+'ENERGI_KG']),
 (A3, 'HARGA BAHAN DAN ENERGI', '^', [K+'HARGA_PEMASOK_UDANG', K+'HARGA_PEMASOK_IKAN', K+'REJECT_PEMASOK_PCT', K+'HARGA_BAHAN_SENDIRI_UDANG', K+'HARGA_BAHAN_SENDIRI_IKAN',
                                      K+'HARGA_KARTON', K+'HARGA_ES', K+'HARGA_ENERGI_L3']),
 (A3, 'STOK', '^', [K+'DIO_BAHAN_PABRIK', K+'HARI_BDP', K+'DIO_JADI_L3', K+'SUSUT_COLD']),
 (A3, 'SDM', None, [K+'PORSI_BERSAMA_E3']),
 ('Produksi ' + S3, 'MUTASI BAHAN', None, [K+'TERIMA_KG_SEGAR', K+'PERS_BAHAN_SEGAR']),
 # cek
 ('Cek', MM.BLOK_CEK, None, [K + x for x in CEK_L3]),
 ('Cek', 'HITUNGAN', None, [C + 'P08_' + x for x in CEK_L3]),
]
UE4 = [K+'BIAYA_BENUR', K+'FCR_BULAN', K+'SR_KOHORT', K+'BIOMASSA_KG', K+'PROYEKSI_PANEN_KG', K+'UKURAN_PANEN', B(K+'ASET_BIOLOGIS', tebal=1)]
UE3 = [K+'HARGA_BERSIH_KG', K+'BAHAN_SEGAR_KG', K+'KEMASAN_GLAZING_KG', K+'ENERGI_KG_PRODUK', K+'UPAH_KG', K+'KREDIT_IKUTAN_KG', B(K+'BIAYA_KG', **T),
       B(K+'MARGIN_KG', tebal=1), K+'RENDEMEN_KUM', K+'BAURAN_UKURAN', K+'HARI_STOK', K+'MODAL_KERJA_PERS']
RING3 = [K+'BEBAN_BAHAN_BAKU', K+'BEBAN_UPAH_LANGSUNG', K+'BEBAN_OVERHEAD', K+'PDPT_BYPRODUCT', K+'PERS_BDP', K+'PERS_JADI']
SISIP_BLOK = [('Unit Economics', '^', ('PER KOHORT KOLAM', UE4)), ('Unit Economics', 'PER KOHORT KOLAM', ('PER KG PRODUK BEKU', UE3)),
              ('Unit Economics', 'PER KG PRODUK BEKU', ('RINGKASAN PABRIK', RING3))]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
BULANAN = {K + x for x in 'LUAS_KOLAM FCR_RENCANA ADG_G MORT_BULANAN CULL_PANEN_DINI PORSI_PANEN_KOLAM KOSONG_KOLAM HARGA_PAKAN HARGA_PASAR_SEGAR PORSI_KANAL_PANEN '
                              'PORSI_BAHAN_MASUK HARGA_PEMASOK_UDANG VOL_JUAL_BEKU'.split()}
_tanpa = 'TEBAR BOBOT_BENUR ADG_KG KONS_PAKAN DOSIS_PERSIAPAN HARGA_TRANSFER_UDANG HARGA_TRANSFER_IKAN PORSI_INTERNAL_PABRIK_SENDIRI LISTRIK_AERATOR GLAZING_PER_KG ' \
         'HARGA_BAHAN_SENDIRI_UDANG HARGA_BAHAN_SENDIRI_IKAN FCR_BULAN SR_KOHORT BIOMASSA_KG PROYEKSI_PANEN_KG UKURAN_PANEN ASET_BIOLOGIS ' \
         'HARGA_BERSIH_KG BAHAN_SEGAR_KG KEMASAN_GLAZING_KG ENERGI_KG_PRODUK UPAH_KG KREDIT_IKUTAN_KG BIAYA_KG MARGIN_KG RENDEMEN_KUM BAURAN_UKURAN HARI_STOK ' \
         'MODAL_KERJA_PERS PERS_BDP PERS_JADI PERS_BAHAN_SEGAR'.split()
TOTAL = {K + x: '' for x in _tanpa}
TOTAL.update({K+'TEBAR': 'jumlah', K+'TERIMA_KG_SEGAR': 'jumlah', K+'LISTRIK_AERATOR': 'jumlah', K+'ASET_BIOLOGIS': 'akhir', K+'PERS_BDP': 'akhir', K+'PERS_JADI': 'akhir',
              K+'PERS_BAHAN_SEGAR': 'akhir', K+'BIOMASSA_KG': 'akhir'})
FORMAT = {K+'OBAT_EKOR_HARI': '0.0000000', K+'JAM_ORANG_KOLAM': '0.0000000', K+'BOBOT_BENUR': '0.000000', K+'DOSIS_PERSIAPAN': '0.000000', K+'KONS_PAKAN': '0.000000',
          K+'ADG_KG': '0.00000', K+'ADG_G': '0.00', K+'ABW_BENUR_G': '0.000', K+'FCR_RENCANA': '0.00', K+'FCR_BULAN': '0.00', K+'PERSIAPAN_M2': '0.00',
          K+'JAM_MESIN_KG': '0.0000', K+'JAM_ORANG_KG': '0.000', K+'ENERGI_KG': '0.000', K+'GLAZING_PER_KG': '0.0000', K+'KARTON_PER_KG': '0.00',
          K+'DAYA_AERATOR': '0.00', K+'UKURAN_PANEN': '#,##0.0', K+'HARGA_TRANSFER_UDANG': '#,##0.00', K+'HARGA_TRANSFER_IKAN': '#,##0.00',
          K+'HARGA_BAHAN_SENDIRI_UDANG': '#,##0.00', K+'HARGA_BAHAN_SENDIRI_IKAN': '#,##0.00', K+'HARI_STOK': '#,##0.0'}
LABEL = {K+'PORSI_INTERNAL_PABRIK_SENDIRI': 'Porsi kanal pabrik sendiri yang dieliminasi', K+'KOLAM_KOHORT': 'Kelas kolam tempat kohort (teks)'}
CATATAN = [
 'Data REKAAN. Paket ini TIDAK punya kunci hitung tangan; angka dibuktikan sama dengan mesin hitung sel demi sel dan lolos uji ubah asumsi.',
 'Dua engine dalam satu entitas: tambak (kohort biologis: udang intensif, udang tradisional, ikan) dan pabrik pembekuan (konversi rendemen). Satu set laba rugi, neraca, dan arus kas.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Satuan hasil tambak dan produk pabrik kg. Tebar = luas kolam ditebar x kepadatan; luas diisi hanya di bulan tebar.',
 'Hasil panen yang diolah pabrik sendiri ditransfer pada harga pokok tambak (harga transfer = biaya per kg hasil panen). Penjualan internal ini dieliminasi dari pendapatan, beban pokok, utang bahan, dan PPN.',
 'Porsi kanal pabrik sendiri diisi sama dengan kebutuhan bahan tambak sendiri pabrik dibagi volume jual hasil segar; cek transfer kg di sheet Cek.',
 'Biaya SDM pabrik dan penyusutan pabrik lapis umum dibagi ke tambak dan pabrik menurut porsi biaya bersama (jumlahnya 100%, cek di sheet Cek).',
 'Seluruh biaya kohort dikapitalisasi ke aset biologis (biaya akumulasi) dan pindah ke persediaan hasil saat panen. Kematian dan culling langsung menjadi beban pokok.',
 'Shift tambahan pembekuan terbuka bila jam mesin melebihi jam shift dasar. Overhead tetap dibebankan sampai utilisasi normal; sisanya beban kapasitas menganggur.',
 'Target stok bulan terakhir memakai volume bulan itu sendiri.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_s4 = MM.spek(E4M)
for _k in ('pendapatan', 'beban_pokok'):                     # eliminasi internal satu kali saja (ELIM gabungan), lihat kepala berkas
    _s4[_k] = [x for x in _s4[_k] if 'IF_PDPT_INTERNAL' not in x[1]]
_khusus = dict(BARIS=BARIS, SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(MM.gabung(U, [(E4M, S4, _s4), (E3M, S3, MM.spek(E3M))], _khusus, UT=UT))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    MM.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])  # cek 'tetap' ikut Jumlah cek (Fase 7 paket 7)
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket PRD-08 fase 6, mesin hitung berdimensi')
