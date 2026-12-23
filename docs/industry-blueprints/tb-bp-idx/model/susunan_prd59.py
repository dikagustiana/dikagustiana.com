"""Susunan workbook PRD-59 (hutan tanaman industri dengan pembibitan dan pabrik chip rekaan, DUA ENGINE): kebun (engine E4, kohort
biologis: blok tanam muda, menengah, siap tebang) dan pembibitan serta pabrik chip (engine E3, konversi rendemen) dalam satu workbook:
sheet per engine, satu set tiga laporan.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e4.py dan
susunan_e3.py (dipakai apa adanya, E3 dengan blok pilihan ASET_LAIN untuk pungutan hasil hutan dan jalan hutan), penggabung multi-engine
di susunan_multi.py (lihat MULTI-ENGINE.md). Skenario: data REKAAN tiga bulan `backtest/PRD-59/masukan` (skenario_prd59/tulis_masukan.py).
Paket ini TIDAK punya kunci hitung tangan; buktinya Excel lawan mesin dan uji ubah asumsi (uji_prd59.sh, uji_ubah_prd59.py).
Tidak ditampilkan: cek lapis khusus yang membandingkan dengan data AKTUAL; baris FSLI lapis khusus (FSLI_15 sampai FSLI_17 dan
CEK_PDPT_GL mencampur huruf p dua engine dalam satu baris; suku E3 bernilai nol di mesin, MESIN.md §3.1).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e3 as E3M, susunan_e4 as E4M, susunan_multi as MM
from susunan_umum import B, C, R, T, SW
from datetime import date

ENTITAS = 'HUTAN TANAMAN DAN PABRIK CHIP REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K, E3, E4 = 'L3.PRD59.', 'L2.E3.', 'L2.E4.'
S4, S3 = 'Kebun', 'Pabrik'                       # nama lini: sheet 'Asumsi Kebun', 'Produksi Pabrik', dan seterusnya
A4, A3 = 'Asumsi ' + S4, 'Asumsi ' + S3

CEK_L3 = ['CEK_PORSI_BERSAMA', 'CEK_TRANSFER_BIBIT', 'CEK_TRANSFER_RP_BIBIT', 'CEK_TRANSFER_KAYU', 'CEK_TRANSFER_RP_KAYU', 'CEK_LUAS_IZIN']
NAMA_CEK = {'CEK_PORSI_BERSAMA': 'Cek porsi biaya bersama kebun + pabrik = 100%', 'CEK_TRANSFER_BIBIT': 'Cek bibit dijual pembibitan = pohon ditanam kebun',
            'CEK_TRANSFER_RP_BIBIT': 'Cek nilai bibit transfer = pembelian bibit kebun', 'CEK_TRANSFER_KAYU': 'Cek kayu ke pabrik chip = kayu dibeli pabrik chip',
            'CEK_TRANSFER_RP_KAYU': 'Cek nilai kayu transfer = pembelian kayu pabrik chip', 'CEK_LUAS_IZIN': 'Cek luas blok tidak melebihi luas izin'}
SATUAN_CEK = {'CEK_PORSI_BERSAMA': '%', 'CEK_TRANSFER_BIBIT': 'pohon', 'CEK_TRANSFER_KAYU': 'm3', 'CEK_LUAS_IZIN': 'ha'}
BARIS = {C + 'P59_' + x: R(f'BULAT(ABS({K}{x}))', f'{NAMA_CEK[x]} (lapis khusus)', tipe='CEK', **({'satuan': SATUAN_CEK[x]} if x in SATUAN_CEK else {}))
         for x in CEK_L3}
SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 # kebun (E4)
 (A4, 'POPULASI, PERTUMBUHAN, DAN HASIL', '^', [K+'LUAS_BLOK', K+'LUAS_IZIN', K+'POKOK_HA', K+'LUAS_TANAM', K+'SULAM_PCT', K+'TANAM_POHON', K+'UMUR_TANAM', K+'BOBOT_AWAL',
                                               K+'HARGA_BIBIT', K+'AFKIR_BIBIT_PCT', K+'MORT_POHON', K+'PENJARANGAN', K+'PORSI_PANEN_BLOK', K+'PORSI_BULAN_BLOK',
                                               K+'PORSI_KAPITAL_BLOK', K+'UMUR_DAUR', K+'RIAP_POHON']),
 (A4, 'KANDANG DAN JAM ORANG', '^', [K+'HAMPARAN_BLOK', K+'JML_HAMPARAN', K+'POHON_HAMPARAN', K+'PEKERJA_HAMPARAN', K+'JAM_ORANG_HAMPARAN', K+'HK_HA_TAHUN', K+'JAM_PER_HK',
                                     K+'JAM_ORANG_POHON', K+'KAP_NORMAL_E4']),
 (A4, 'PAKAN, OBAT, DAN BAHAN', '^', [K+'DOSIS_TAHUN', K+'KONS_BAHAN', K+'DOSIS_TANAM', K+'HARGA_PUPUK', K+'HARGA_HERBISIDA', K+'DIO_BAHAN_KEBUN']),
 (A4, 'PENJUALAN DAN PERSEDIAAN HASIL', '^', [K+'PORSI_KANAL_KAYU', K+'HARGA_LOG_LUAR', K+'POTONGAN_MUTU_LOG', K+'RETUR_LOG', K+'HARGA_TRANSFER_KAYU', K+'PORSI_INTERNAL_KAYU',
                                             K+'DIO_KAYU', K+'SUSUT_KAYU', K+'SUSUT_TEBANG', K+'BAURAN_TEBANG', K+'PORSI_JUAL_JARANG', K+'HARGA_JARANG']),
 (A4, 'NILAI WAJAR DAN KEMITRAAN', '^', [K+'HARGA_WAJAR', K+'BIAYA_JUAL_NW', K+'PORSI_NW', K+'KLAIM_ASURANSI_PCT']),
 (A4, 'OVERHEAD PETERNAKAN, BAGIAN DASAR PER BULAN', '^', [K+'LINDUNG_HUTAN', K+'UKUR_PLOT', K+'ASURANSI_TANAMAN', K+'KAMP_LOGISTIK']),
 (A4, 'SDM', None, [K+'TARIF_BORONG', K+'PORSI_BERSAMA_E4']),
 # pembibitan dan pabrik chip (E3)
 (A3, 'PENJUALAN', '^', [K+'VOL_BIBIT', K+'HARGA_BIBIT_E3', K+'PORSI_INTERNAL_BIBIT', K+'VOL_CHIP', K+'HARGA_CHIP', K+'POTONGAN_MUTU_CHIP', K+'RETUR_CHIP']),
 (A3, 'KAPASITAS DAN JAM', '^', [K+'LINI_TAHAP', K+'SHIFT_TAHAP', K+'JAM_SHIFT_TAHAP', K+'HENTI_TAHAP', K+'KAP_JAM_TAHAP', K+'ORANG_TAHAP', K+'JAM_MESIN_UNIT_L3',
                                 K+'JAM_ORANG_UNIT_L3', K+'KAP_NORMAL_E3']),
 (A3, 'RENDEMEN DAN PRODUK IKUTAN', '^', [K+'REND_BIBIT', K+'REND_CHIP', K+'KOEF_KULIT', K+'HARGA_KULIT']),
 (A3, 'PEMAKAIAN BAHAN DAN ENERGI', '^', [K+'RESEP_MEDIA', K+'RESEP_LOG', K+'RESEP_ANGKUT', K+'RESEP_PENOLONG', K+'LISTRIK_UNIT']),
 (A3, 'HARGA BAHAN DAN ENERGI', '^', [K+'HARGA_MEDIA', K+'HARGA_KAYU_E3', K+'HARGA_ANGKUT', K+'HARGA_PENOLONG', K+'HARGA_ENERGI_CHIP']),
 (A3, 'STOK', '^', [K+'DIO_KAYU_PABRIK', K+'DIO_PRODUK_E3', K+'AFKIR_BIBIT_NURSERY', K+'HARI_WIP_E3']),
 (A3, 'OVERHEAD PABRIK, BAGIAN DASAR PER BULAN', '^', [K+'LISTRIK_PABRIK', K+'PEML_ALAT_CHIP', K+'IURAN_IZIN', K+'KEAMANAN_PABRIK', K+'POOL_RT_TOTAL', K+'MUTU_UKUR',
                                                       K+'ASURANSI_PABRIK']),
 (A3, 'SDM', None, [K+'PORSI_BERSAMA_E3']),
 (A3, 'SALDO AWAL', 'AWAL:'+E3+'SALDO_JADI', SW(E3+'HPP_UNIT')),             # biaya per bibit Desember: harga bibit Januari
 ('Produksi ' + S3, 'ROYALTI, ASET KELOLAAN ENGINE, DAN PROVISI', '^', [K+'TARIF_PUNGUTAN', K+'PUNGUTAN_BULAN', K+'HARI_BAYAR_PUNGUTAN']),
 ('Produksi ' + S3, 'ROYALTI, ASET KELOLAAN ENGINE, DAN PROVISI', E3+'SALDO_UTANG_ROYALTI', [K+'JALAN_CAPEX', K+'SISA_UMUR_JALAN', K+'PENY_JALAN']),
 # cek
 ('Cek', MM.BLOK_CEK, None, [K + x for x in CEK_L3]),
 ('Cek', 'HITUNGAN', None, [C + 'P59_' + x for x in CEK_L3]),
]
UE4 = [K+'VOL_PANEN', K+'VOL_TERJUAL', K+'VOL_HA_TEBANG', K+'MAI_HA', K+'PERSEN_HIDUP', K+'LIMBAH_PCT', K+'HARGA_LOG_RATA', K+'POTONGAN_RATA', K+'BIAYA_M3',
       B(K+'MARGIN_M3', tebal=1), K+'NW_PANEN_M3', K+'TANAM_HA', K+'PEMELIHARAAN_M3', K+'TEBANG_M3', K+'PUNGUTAN_M3', K+'IURAN_M3', K+'JALAN_M3', K+'UBAH_NW_MEMO',
       K+'FSLI_6']
UE3 = [K+'RENDEMEN_CHIP']
SISIP_BLOK = [('Unit Economics', '^', ('PER M3 KAYU DAN PER HEKTARE', UE4)), ('Unit Economics', 'PER M3 KAYU DAN PER HEKTARE', ('PABRIK CHIP', UE3))]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
BULANAN = {E4+'HARI_KOSONG'} | {K + x for x in 'LUAS_BLOK LUAS_TANAM MORT_POHON PENJARANGAN PORSI_PANEN_BLOK HARGA_PUPUK HARGA_LOG_LUAR PORSI_KANAL_KAYU VOL_CHIP HARGA_CHIP JALAN_CAPEX SISA_UMUR_JALAN'.split()}
_tanpa = 'TANAM_POHON HARGA_BIBIT KONS_BAHAN JAM_ORANG_POHON HARGA_TRANSFER_KAYU PORSI_INTERNAL_KAYU BAURAN_TEBANG VOL_BIBIT HARGA_BIBIT_E3 PORSI_INTERNAL_BIBIT ' \
         'HARGA_KAYU_E3 RESEP_ANGKUT VOL_HA_TEBANG MAI_HA PERSEN_HIDUP LIMBAH_PCT HARGA_LOG_RATA POTONGAN_RATA BIAYA_M3 MARGIN_M3 NW_PANEN_M3 TANAM_HA ' \
         'PEMELIHARAAN_M3 TEBANG_M3 PUNGUTAN_M3 IURAN_M3 JALAN_M3 RENDEMEN_CHIP'.split()
TOTAL = {K + x: '' for x in _tanpa}
TOTAL.update({K+'TANAM_POHON': 'jumlah', K+'VOL_BIBIT': 'jumlah', K+'LUAS_BLOK': 'akhir', K+'LUAS_TANAM': 'jumlah', K+'VOL_CHIP': 'jumlah', K+'JALAN_CAPEX': 'jumlah',
              K+'VOL_PANEN': 'jumlah', K+'VOL_TERJUAL': 'jumlah', K+'PUNGUTAN_BULAN': 'jumlah', K+'PENY_JALAN': 'jumlah', K+'UBAH_NW_MEMO': 'jumlah', K+'FSLI_6': 'jumlah'})
FORMAT = {K+'RIAP_POHON': '0.000000', K+'BOBOT_AWAL': '0.0000', K+'KONS_BAHAN': '0.0000000', K+'JAM_ORANG_POHON': '0.0000000', K+'DOSIS_TAHUN': '0.000',
          K+'DOSIS_TANAM': '0.000', K+'JAM_MESIN_UNIT_L3': '0.0000', K+'JAM_ORANG_UNIT_L3': '0.0000', K+'HARGA_TRANSFER_KAYU': '#,##0.00', K+'HARGA_KAYU_E3': '#,##0.00',
          K+'HARGA_BIBIT': '#,##0.00', K+'HARGA_BIBIT_E3': '#,##0.00', K+'MAI_HA': '#,##0.0', K+'VOL_HA_TEBANG': '#,##0.0', K+'TANAM_HA': '#,##0'}
LABEL = {K+'PORSI_INTERNAL_KAYU': 'Porsi kanal pabrik chip sendiri yang dieliminasi', K+'PORSI_INTERNAL_BIBIT': 'Porsi kanal kebun sendiri yang dieliminasi',
         K+'HAMPARAN_BLOK': 'Hamparan tempat blok bekerja (teks)', K+'FSLI_6': 'Klaim asuransi atas kerugian tanaman (memo)',
         'AWAL:'+E3+'HPP_UNIT': 'Biaya per unit barang jadi'}
CATATAN = [
 'Data REKAAN. Paket ini TIDAK punya kunci hitung tangan; angka dibuktikan sama dengan mesin hitung sel demi sel dan lolos uji ubah asumsi.',
 'Dua engine dalam satu entitas: kebun hutan tanaman (kohort biologis: blok tanam muda, menengah, siap tebang) serta pembibitan dan pabrik chip (konversi rendemen). Satu set laba rugi, neraca, dan arus kas.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Satuan kebun: pohon (populasi) dan m3 (volume tegakan dan kayu bulat). Satuan pabrik: bibit dan ton kering chip.',
 'Bibit dari pembibitan dijual ke kebun sendiri pada biaya per bibit bulan lalu; volumenya sama dengan pohon ditanam. Penjualan internal ini dieliminasi.',
 'Kayu bulat hasil tebang ditransfer ke pabrik chip pada harga pokok kebun (termasuk penyesuaian nilai wajar saat tebang). Penjualan internal ini dieliminasi dari pendapatan, beban pokok, utang bahan, dan PPN.',
 'Porsi kanal pabrik chip sendiri diisi sama dengan pembelian kayu pabrik chip dibagi volume jual kayu bulat; cek transfer di sheet Cek.',
 'Aset biologis blok menengah dan siap tebang diukur pada nilai wajar (harga kayu berdiri dikurangi biaya tebang dan angkut); blok muda pada biaya akumulasi.',
 'Pungutan hasil hutan dihitung dari volume tebang kebun dan dibebankan di pabrik (blok royalti). Jalan hutan adalah aset tetap kelolaan engine yang didepresiasi selama sisa umurnya.',
 'Biaya SDM pabrik dan penyusutan pabrik lapis umum dibagi ke kebun dan pabrik menurut porsi biaya bersama (jumlahnya 100%, cek di sheet Cek).',
 'Tahap yang tidak dilalui produk diberi rendemen 1 (bibit di pengolahan log, chip di pembibitan).',
 'Shift tambahan pengolahan log terbuka bila jam mesin melebihi jam shift dasar. Overhead tetap dibebankan sampai utilisasi normal; sisanya beban kapasitas menganggur.',
 'Target stok bulan terakhir memakai volume bulan itu sendiri.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_khusus = dict(BARIS=BARIS, SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(MM.gabung(U, [(E4M, S4, MM.spek(E4M)), (E3M, S3, MM.spek(E3M, 'ASET_LAIN'))], _khusus, UT=UT))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    MM.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket PRD-59 fase 6, mesin hitung berdimensi')
