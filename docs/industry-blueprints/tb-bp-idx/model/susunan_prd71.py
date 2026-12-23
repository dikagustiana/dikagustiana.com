"""Susunan workbook PRD-71 (pabrik farmasi rekaan: obat produksi sendiri, obat lisensi prinsipal beroyalti, dan jasa produksi maklon):
lapis khusus dan skenario, di atas lapis umum dan engine E2.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e2.py
(dengan blok opsional E2.OPSI: rabat dan retur terutang, hak pengembalian, cadangan usang, harga USD; dan E2.LISENSI: royalti dan
kapitalisasi biaya pengembangan). Skenario: data rekaan tiga bulan `backtest/PRD-71/masukan` (skenario_prd71/tulis_masukan.py).
Paket ini TIDAK punya kunci hitung tangan; buktinya Excel lawan mesin dan uji ubah asumsi (uji_prd71.sh, uji_ubah_prd71.py).
Baris CEK lapis khusus yang membandingkan dengan data AKTUAL tidak ditampilkan: di bulan BP isian aktualnya kosong.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e2 as E2
from susunan_umum import A, B, R, T
from datetime import date

ENTITAS = 'PABRIK FARMASI REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.PRD71.'
E = 'L2.E2.'
k = lambda s: [K + x for x in s.split()]

SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'PENJUALAN', '^', k('VOL_JUAL_PC HARGA_SALURAN RABAT_SALURAN HARI_RABAT RETUR_SALURAN HARI_RETUR HAK_KEMBALI '
                               'ROYALTI_LISENSI ROYALTI_MINIMUM HARI_BAYAR_ROYALTI_LS')),
 ('Asumsi', 'KALENDER DAN INDEKS', None, ['L1.1.KURS', K+'KURS_CATAT']),
 ('Asumsi', 'KAPASITAS DAN JAM', '^', k('LINI_TAHAP SHIFT_TAHAP JAM_SHIFT_TAHAP KAP_JAM_TAHAP HENTI_TAHAP ORANG_TAHAP KAP_NORMAL_PABRIK JAM_MESIN_UNIT_PS '
                                       'JAM_ORANG_UNIT_PS REJECT_PS')),
 ('Asumsi', 'RESEP', '^', k('RESEP_SENDIRI_API RESEP_SENDIRI_EKS RESEP_SENDIRI_KMS RESEP_LISENSI_API RESEP_LISENSI_EKS RESEP_LISENSI_KMS RESEP_MAKLON_KMS '
                           'SELISIH_PAKAI_M REWORK_PRODUK ENERGI_PS')),
 ('Asumsi', 'HARGA BAHAN DAN ENERGI', '^', k('HARGA_PABEAN_API TARIF_BEA_API HARGA_EKSIPIEN HARGA_KEMASAN HARGA_ENERGI_J')),
 ('Asumsi', 'STOK', '^', k('DIO_BAHAN_M HARI_WIP_PRODUK DIO_JADI_PRODUK HARI_RILIS_QA KEDALUWARSA_PRODUK USANG_BAHAN USANG_JADI')),
 ('Asumsi', 'OVERHEAD PABRIK, BAGIAN DASAR PER BULAN', '^', k('ENERGI_POOL PEML_MESIN_POOL MUTU_POOL ASURANSI_POOL')),
 ('Asumsi', 'SDM', None, k('PORSI_KAPITAL_PENG MASA_AMORT_PENG')),
 ('Produksi', 'MUTASI BAHAN', '^', [K+'HARGA_API_DARAT']),
 ('Produksi', 'KAPASITAS', E+'JAM_ORANG_P', [E+'KAP_BULAN', E+'HC_STASIUN']),
 ('Cek', 'BATAS OPERASI', None, ['L1.9.CEK_HC']),
 ('Produksi', 'BIAYA PRODUKSI DAN BARANG JADI', E+'HPP_UNIT', [E+'MARGIN_UNIT']),
 ('Aset dan Utang', 'ASET TETAP', 'L1.11.AKUM', ['L1.11.NILAI_BUKU']),
]
SISIP_BLOK = [  # (sheet, sesudah blok, blok baru)
 ('Unit Economics', '^', ('PER KOTAK OBAT PRODUKSI SENDIRI', [K+'HARGA_NETO_MEMO', K+'API_UNIT', K+'EKSIPIEN_UNIT', K+'KONVERSI_UNIT', B(K+'BIAYA_UNIT_MEMO', **T),
                                                             B(K+'MARGIN_UNIT_MEMO', tebal=1), K+'YIELD_UNIT'])),
 ('Unit Economics', 'PER KOTAK OBAT PRODUKSI SENDIRI', ('MAKLON, PEMASARAN, KURS, DAN RILIS QA', [K+'TARIF_MAKLON_MEMO', K+'PEMASARAN_MEMO', K+'KURS_BEDA_MEMO',
                                                                                                   K+'PORSI_KARANTINA'])),
 ('Unit Economics', 'MAKLON, PEMASARAN, KURS, DAN RILIS QA', ('PETA POS LAPORAN LAPIS KHUSUS', [K + 'FSLI_%d' % n for n in range(1, 21)])),
]
URUT_BLOK = {'Asumsi': ['SKENARIO', 'PENJUALAN', 'KALENDER DAN INDEKS', 'KAPASITAS DAN JAM', 'RESEP', 'HARGA BAHAN DAN ENERGI', 'STOK',
                        'OVERHEAD PABRIK, BAGIAN DASAR PER BULAN', 'OVERHEAD PABRIK MENGIKUTI JAM MESIN', 'SDM', 'BEBAN JUAL DAN UMUM', 'ASET TETAP DAN SEWA',
                        'PENDANAAN', 'MODAL KERJA', 'PAJAK', 'SALDO AWAL']}
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
SARING = {'L1.11.CAPEX': [('mesin kemas tambahan',)], 'L1.12.CAIR': [('kredit investasi',)], 'L1.12.ANGSURAN': [('kredit investasi',)]}
BULANAN = {K+'VOL_JUAL_PC', K+'HARGA_SALURAN', K+'RABAT_SALURAN', K+'HARGA_KEMASAN', 'L1.1.KURS'}
_rumus = 'HARGA_NETO_MEMO API_UNIT EKSIPIEN_UNIT KONVERSI_UNIT BIAYA_UNIT_MEMO MARGIN_UNIT_MEMO YIELD_UNIT TARIF_MAKLON_MEMO HARGA_API_DARAT PORSI_KARANTINA'.split()
TOTAL = {K + x: '' for x in _rumus}
TOTAL.update({K + 'FSLI_%d' % n: 'akhir' for n in (3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 17, 20)})
TOTAL.update({E+'KAP_BULAN': 'jumlah', E+'HC_STASIUN': '', 'L1.1.KURS': '', K+'KURS_CATAT': ''})
FORMAT = {K+'KAP_JAM_TAHAP': '#,##0', K+'JAM_MESIN_UNIT_PS': '0.0000', K+'JAM_ORANG_UNIT_PS': '0.0000', K+'HARGA_API_DARAT': '#,##0.00', K+'HARGA_PABEAN_API': '#,##0.00',
          K+'RESEP_SENDIRI_API': '0.0000', K+'RESEP_LISENSI_API': '0.0000', K+'RESEP_SENDIRI_EKS': '0.0000', K+'RESEP_LISENSI_EKS': '0.0000', K+'RESEP_MAKLON_KMS': '0.00',
          K+'ENERGI_PS': '0.00', K+'YIELD_UNIT': '0.00%', K+'PORSI_KARANTINA': '0.0%', E+'HC_STASIUN': '0', 'L1.1.KURS': '#,##0', K+'KURS_CATAT': '#,##0',
          K+'JAM_SHIFT_TAHAP': '0.0', K+'MASA_AMORT_PENG': '0'}
LABEL = {K+'VOL_JUAL_PC': 'Kotak terkirim', K+'HARGA_SALURAN': 'Harga daftar per kotak', 'L1.1.KURS': 'Kurs Rp per USD',
         K+'HARGA_API_DARAT': 'Harga bahan aktif termasuk bea (USD/kg)', E+'KAP_BULAN': 'Kapasitas kotak per bulan'}
CATATAN = [
 'Data rekaan. Paket ini TIDAK punya kunci hitung tangan. Buktinya: workbook sama dengan mesin hitung sel demi sel dan uji ubah asumsi.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Satuan produk kotak. Tiga produk: obat produksi sendiri, obat lisensi prinsipal (beroyalti), dan jasa produksi maklon (bahan aktif dan eksipien milik pemberi maklon).',
 'Tiga tahap: granulasi dan pencampuran, kompresi dan pengisian, kemas. Jam mesin per kotak sama untuk semua produk, sehingga kapasitas kotak per jam = 1 / jam mesin per kotak.',
 'Harga bahan aktif = nilai pabean USD x (1 + tarif bea masuk), dikonversi dengan kurs bulan itu. Selisih terhadap kurs catat hanya memo.',
 'Royalti obat lisensi = persen x pendapatan neto, paling sedikit royalti minimum bulanan; dibayar 45 hari kemudian.',
 'Sebagian biaya SDM tidak langsung dan staf pabrik dikapitalisasi sebagai aset pengembangan produk; amortisasinya ikut beban pokok menurut engine.',
 'Rabat dan retur terutang dicatat sebagai liabilitas; piutang bruto atas rabat dan retur ikut aset lancar menurut engine. Hak pengembalian kecil: retur kedaluwarsa dimusnahkan.',
 'Cadangan usang = porsi usang x saldo bahan dan barang jadi; perubahannya masuk beban pokok. Pemusnahan kedaluwarsa masuk penghapusan barang jadi.',
 'Overhead tetap dibebankan sampai utilisasi normal; sisanya beban kapasitas menganggur. Listrik, air, dan pemeliharaan mesin punya bagian yang mengikuti jam mesin.',
 'Porsi penjualan ke pihak berelasi dibiarkan kosong: engine membacanya sebagai penjualan antar-engine yang dieliminasi (lihat CATATAN-PAKET.md).',
 'Porsi biaya bersama pabrik tidak tampil: paket satu engine memakai seluruhnya.',
 'Cek pembanding aktual lapis khusus (unit gudang, rekap reject, stok fisik, pendapatan GL, nota retur, kurs GL, nilai terpulihkan, catatan karantina) tidak ditampilkan: bulan BP tanpa data aktual.',
 'Peta pos penurunan nilai pengembangan (FSLI_20) tanpa nilai terpulihkan aktual sama dengan seluruh nilai buku; hanya memo (lihat CATATAN-PAKET.md).',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_rangka = dict(zip(('BARIS', 'BLOK'), UT.lengkapi(*U.rangka(E2.PENDAPATAN, E2.BEBAN_POKOK + E2.BEBAN_POKOK_OPSI + E2.BEBAN_POKOK_LISENSI, E2.PERSEDIAAN + E2.PERSEDIAAN_OPSI),
                                                  (), E2.ASET_LANCAR_LAIN, E2.LIAB_LAIN + E2.LIAB_LISENSI, **E2.TAMBAH_LISENSI)))
_khusus = dict(SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, URUT_BLOK=URUT_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, SARING=SARING, BULANAN=BULANAN, FORMAT=FORMAT,
               TOTAL=TOTAL, LABEL=LABEL)
globals().update(U.gabung(U, _rangka, UT, E2, E2.OPSI, E2.LISENSI, _khusus))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    U.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket PRD-71 fase 6, mesin hitung berdimensi')
