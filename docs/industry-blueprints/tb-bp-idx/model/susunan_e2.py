"""Susunan workbook, bagian ENGINE E2 (produksi diskret): berlaku untuk semua paket yang memakai E2 sebagai satu-satunya engine.

Isi: sheet Penjualan dan Produksi, isian engine di sheet Asumsi, baris engine untuk rangka tiga laporan, dan cek engine.
Tidak menyebut lapis khusus. Lapis khusus menyisipkan barisnya sendiri lewat SISIP dan SISIP_BLOK (lihat susunan_umum.py).
"""
from susunan_umum import A, C, B, R, SW
E = 'L2.E2.'

# ---------- baris engine untuk rangka tiga laporan (susunan_umum.rangka)
PENDAPATAN = [('PDPT', 'JUMLAH_c(L2.E2.PDPT_NETO[p,c])', 'Penjualan', 'p'), ('KW', 'JUMLAH_p(L2.E2.PDPT_GRADE2[p])', 'Penjualan produk KW', '')]
BEBAN_POKOK = [('HPP', 'L2.E2.HPP[p]', 'Beban pokok', 'p'), ('AFKIR', 'JUMLAH_p(L2.E2.AFKIR[p])', 'Penghapusan barang jadi', ''), ('IDLE', 'L2.E2.IDLE', 'Kapasitas menganggur', '')]
PERSEDIAAN = [('N_BAHAN', 'JUMLAH_m(L2.E2.SALDO_BAHAN[m])', 'Persediaan bahan'), ('N_WIP', 'JUMLAH_p(L2.E2.SALDO_WIP[p])', 'Barang dalam proses'), ('N_JADI', 'JUMLAH_p(L2.E2.SALDO_JADI[p])', 'Barang jadi')]

BARIS = {
 C+'BAHAN': R('BULAT(ABS(L2.E2.SALDO_BAHAN[m] - L2.E2.STOK_UNIT[m] * L2.E2.HARGA_RATA[m]))', 'Cek persediaan bahan', 'm', tipe='CEK'),
 C+'JADI': R('BULAT(ABS(L2.E2.SALDO_JADI[p] - L2.E2.STOK_JADI_UNIT[p] * L2.E2.HPP_UNIT[p]))', 'Cek barang jadi', 'p', tipe='CEK'),
 C+'OVH': R('BULAT(ABS(JUMLAH_g(L2.E2.POOL_NILAI[g]) + L2.E2.POOL_GERAK_TOTAL - JUMLAH_p(L2.E2.OVH_PRODUK[p]) - L2.E2.IDLE))', 'Cek alokasi overhead', tipe='CEK'),
 C+'UPAH': R('BULAT(ABS(JUMLAH_p(L2.E2.UPAH_PRODUK[p]) - L1.9.BIAYA_SDM[k=LANGSUNG]))', 'Cek upah langsung', tipe='CEK'),
 C+'JAM': R('BULAT(MAKS(L2.E2.JAM_MESIN[s] - L2.E2.JAM_EFEKTIF[s], L1.0.NOL))', 'Jam mesin di atas kapasitas', 's', tipe='CEK', satuan='jam'),
}
POOL_DASAR = 'LISTRIK AIR PEML_MESIN PEML_BANG RT_PABRIK MUTU ASURANSI_PABRIK'.split()
POOL_GERAK = ['LISTRIK', 'AIR', 'PEML_MESIN']                     # pool bertarif (tambal_gerak.py)
TARIF_POOL = [E + 'POOL_' + x + '_TARIF' for x in POOL_GERAK]

BLOK = {
 'Asumsi': [
  ('PENJUALAN', [E+'VOL_JUAL', E+'HARGA', E+'KLAIM_PCT', E+'GRADE2_PCT', E+'NRV_GRADE2']),
  ('KAPASITAS DAN JAM', [E+'LINI', E+'SHIFT', E+'SHIFT_CADANGAN', E+'BIAYA_SHIFT_DASAR', E+'JAM_SHIFT', E+'HENTI_PCT', E+'KAP_NORMAL', E+'JAM_MESIN_UNIT', E+'JAM_ORANG_UNIT', E+'LUAS_PRODUK', E+'TIDAK_LEWAT']),
  ('RESEP', [E+'RESEP', E+'SELISIH_PAKAI']),
  ('HARGA BAHAN DAN ENERGI', [E+'HARGA_LOKAL', E+'HARGA_ENERGI']),
  ('STOK', [E+'DIO_BAHAN', E+'HARI_WIP', E+'DIO_JADI']),
  ('OVERHEAD PABRIK, BAGIAN DASAR PER BULAN', [E + 'POOL_' + x + '_DASAR' for x in POOL_DASAR] + [E+'POOL_VAR_PCT']),
  ('OVERHEAD PABRIK MENGIKUTI JAM MESIN', TARIF_POOL),
 ],
 'Penjualan': [
  ('KALENDER DAN INDEKS', ['L1.1.HARI_KAL', 'L1.1.HARI_KERJA', 'L1.1.IDX_INFL', 'L1.1.IDX_UPAH']),
  ('VOLUME', [E+'VOL_JUAL_BP', E+'VOL_JUAL_P']),
  ('PENDAPATAN', [E+'PDPT_KOTOR', E+'DISKON', E+'KLAIM', E+'RETUR', B(E+'PDPT_NETO', tebal=1)]),
  ('PRODUK KW', [E+'PDPT_GRADE2']),
 ],
 'Produksi': [
  ('RENCANA PRODUKSI', [E+'STOK_JADI_TARGET', E+'UNIT_HAPUS', B(E+'VOL_PROD', tebal=1), E+'STOK_JADI_UNIT', E+'INPUT_STASIUN', E+'OUTPUT_STASIUN']),
  ('KAPASITAS', [E+'JAM_TERSEDIA', E+'JAM_MESIN', E+'UTILISASI', E+'UTIL_PENENTU', E+'KURANG_JAM', E+'JAM_PER_SHIFT', B(E+'SHIFT_AKTIF', tebal=1), E+'JAM_EFEKTIF', E+'BIAYA_SHIFT', E+'JAM_MESIN_P', E+'JAM_ORANG', E+'JAM_ORANG_P']),
  ('PEMAKAIAN BAHAN', [E+'PAKAI_STD', E+'PAKAI', E+'PAKAI_M']),
  ('MUTASI BAHAN', [E+'STOK_TARGET', E+'BELI_UNIT', E+'STOK_UNIT', E+'BELI_RP', E+'HARGA_RATA', E+'PAKAI_RP', B(E+'SALDO_BAHAN', tebal=1)]),
  ('UPAH LANGSUNG DAN ENERGI', [E+'UPAH_VARIABEL', E+'UPAH_VAR_PRODUK', E+'SHIFT_PRODUK', E+'UPAH_PRODUK', E+'ENERGI']),
  ('OVERHEAD PABRIK', [E+'POOL_NILAI'] + [E + 'POOL_' + x + '_GERAK' for x in POOL_GERAK] + [B(E+'POOL_GERAK_TOTAL', tebal=1), E+'POOL_TUNAI', E+'POOL_VAR', E+'POOL_TETAP', E+'FAKTOR_SERAP',
                        E+'TETAP_DISERAP', E+'IDLE', E+'ALOKASI', E+'OVH_GERAK', B(E+'OVH_PRODUK', tebal=1)]),
  ('BIAYA PRODUKSI DAN BARANG JADI', [E+'BIAYA_BAHAN', E+'BIAYA_KONVERSI', B(E+'BIAYA_PROD', tebal=1), E+'SALDO_WIP', E+'BIAYA_SELESAI', E+'HPP_UNIT', B(E+'HPP', tebal=1), E+'AFKIR', B(E+'SALDO_JADI', tebal=1)]),
 ],
}
SISIP = [
 ('Asumsi', 'SDM', 'L1.9.TARIF_JAM_HARIAN', [E+'TARIF_BORONG', E+'TARIF_BORONG_PRODUK']),   # tarif per produk (tambal_sisa.py): tampil hanya bila diisi
 ('Asumsi', 'SALDO AWAL', 'AWAL:L1.14.CKPN_SALDO', SW(E+'STOK_UNIT', E+'SALDO_BAHAN', E+'SALDO_WIP', E+'STOK_JADI_UNIT', E+'SALDO_JADI')),
 ('Unit Economics', 'BIAYA VARIABEL DAN TITIK IMPAS', '^', [E+'OVH_VAR_PRODUK', E+'HPP_VAR']),
 ('Cek', 'BATAS OPERASI', '^', [C+'JAM']),
 ('Cek', 'HITUNGAN', '^', [C + x for x in 'BAHAN JADI OVH UPAH'.split()]),
]
URUT_SHEET = ['Asumsi', 'Penjualan', 'Produksi', 'SDM dan Beban', 'Aset dan Utang', 'MK dan Pajak', 'Laba Rugi', 'Neraca', 'Arus Kas', 'Unit Economics', 'Cek']
URUT_BLOK = {'Asumsi': ['SKENARIO', 'PENJUALAN', 'KALENDER DAN INDEKS', 'KAPASITAS DAN JAM', 'RESEP', 'HARGA BAHAN DAN ENERGI', 'STOK', 'OVERHEAD PABRIK, BAGIAN DASAR PER BULAN',
                        'OVERHEAD PABRIK MENGIKUTI JAM MESIN', 'SDM', 'BEBAN JUAL DAN UMUM', 'ASET TETAP DAN SEWA', 'PENDANAAN', 'MODAL KERJA', 'PAJAK', 'SALDO AWAL']}

SATUKAN = {E+'PORSI_BERSAMA': 1}                                  # paket satu engine: seluruh biaya bersama milik engine ini
LEBUR = {E+'TARIF_BORONG_SELISIH', E+'HARGA_NETO', E+'DRIVER_PRODUK', E+'HARGA_BP', E+'INPUT_UNIT', E+'INPUT_RANTAI', E+'LEWAT', E+'HARGA_BAHAN'} | {E + 'POOL_' + x for x in POOL_GERAK}
TEKS_HIDUP = {E+'TIDAK_LEWAT'}                                   # penanda rute (tambal_rute.py): tampil dan hidup bila diisi YA
HIDUP = {E+'SHIFT_CADANGAN', E+'BIAYA_SHIFT_DASAR'} | set(TARIF_POOL)
BULANAN = {E+'VOL_JUAL', E+'HARGA', E+'HARGA_LOKAL', E+'HARGA_ENERGI'}
JUDUL = {'Penjualan': 'PENJUALAN', 'Produksi': 'PRODUKSI DAN HPP'}
FORMAT = {E+'JAM_MESIN_UNIT': '0.0000', E+'JAM_ORANG_UNIT': '0.0000', E+'HARGA_RATA': '#,##0.00', E+'HPP_UNIT': '#,##0.00', E+'JAM_SHIFT': '0', E+'SHIFT_CADANGAN': '0', E+'SHIFT': '0',
          E+'LINI': '0', E+'SHIFT_AKTIF': '0;(0);"-"'}
TOTAL = {E+'UTIL_PENENTU': '', E+'SHIFT_AKTIF': 'jumlah', E+'JAM_PER_SHIFT': '', E+'STOK_UNIT': 'akhir', E+'STOK_JADI_UNIT': 'akhir', E+'STOK_TARGET': '', E+'STOK_JADI_TARGET': ''}
LABEL = {
 E+'TARIF_BORONG_PRODUK': 'Tarif borongan per produk di stasiun',
 E+'TIDAK_LEWAT': 'Tidak melewati stasiun (YA)',
 E+'POOL_LISTRIK_TARIF': 'Listrik pabrik per jam mesin', E+'POOL_AIR_TARIF': 'Air dan utilitas pabrik per jam mesin', E+'POOL_PEML_MESIN_TARIF': 'Pemeliharaan mesin per jam mesin',
 E+'POOL_NILAI': 'Nilai pool, bagian dasar', E+'POOL_GERAK_TOTAL': 'Jumlah overhead mengikuti jam mesin', E+'OVH_GERAK': 'Overhead mengikuti jam mesin per produk',
 E+'POOL_LISTRIK_GERAK': 'Listrik pabrik, mengikuti jam mesin', E+'POOL_AIR_GERAK': 'Air dan utilitas pabrik, mengikuti jam mesin', E+'POOL_PEML_MESIN_GERAK': 'Pemeliharaan mesin, mengikuti jam mesin',
 E+'SHIFT_CADANGAN': 'Shift cadangan', E+'BIAYA_SHIFT_DASAR': 'Biaya per shift tambahan', E+'JAM_EFEKTIF': 'Jam tersedia termasuk shift tambahan', E+'KURANG_JAM': 'Kekurangan jam shift dasar',
 E+'JAM_TERSEDIA': 'Jam mesin tersedia shift dasar', E+'UTILISASI': 'Utilisasi shift dasar', E+'GRADE2_PCT': 'Porsi reject jadi KW', E+'NRV_GRADE2': 'Harga produk KW',
 E+'HARGA_LOKAL': 'Harga beli bahan', 'AWAL:'+E+'STOK_UNIT': 'Stok bahan', 'AWAL:'+E+'STOK_JADI_UNIT': 'Stok barang jadi',
}

# ---------- blok opsional E2 (sejak PRD-61): garansi dan recall, rabat dan retur terutang, PPnBM, cadangan persediaan usang, harga bahan USD.
# Dipakai hanya oleh paket yang menghidupkannya; paket E2 lain tidak berubah. Pakai bersama susunan_umum_tambah.lengkapi:
#   rangka = UT.lengkapi(*U.rangka(E2.PENDAPATAN, E2.BEBAN_POKOK + E2.BEBAN_POKOK_OPSI, E2.PERSEDIAAN + E2.PERSEDIAAN_OPSI), (), E2.ASET_LANCAR_LAIN, E2.LIAB_LAIN)
#   U.gabung(U, rangka, UT, E2, E2.OPSI, KHUSUS)
# Blok yang belum disusun: cukai dan pita, PPN hasil tembakau, cadangan NRV, royalti, pengembangan, penjualan ke engine lain (porsi internal), varians GL.
# Cek REKON membandingkan laporan dengan ekspor engine, sehingga blok yang belum disusun tetapi dihidupkan paket kelihatan di sheet Cek.
BEBAN_POKOK_OPSI = [('GARANSI', 'JUMLAH_p(L2.E2.BEBAN_GARANSI[p])', 'Garansi dan recall', ''),
                    ('HAK_KEMBALI', 'JUMLAH_p(L2.E2.BEBAN_HAK_KEMBALI[p])', 'Penyesuaian hak pengembalian barang', ''),
                    ('USANG', 'L2.E2.BEBAN_USANG', 'Penurunan nilai persediaan usang', '')]
PERSEDIAAN_OPSI = [('N_USANG', 'L1.0.NOL - JUMLAH_m(L2.E2.CAD_USANG_BAHAN[m]) - JUMLAH_p(L2.E2.CAD_USANG_JADI[p])', 'Cadangan persediaan usang')]
ASET_LANCAR_LAIN = [('PIUTANG_BRUTO', 'JUMLAH_p(L2.E2.PIUTANG_BRUTO[p])', 'Piutang bruto atas rabat dan retur terutang'),
                    ('ASET_HAK', 'JUMLAH_p(L2.E2.ASET_HAK[p])', 'Aset hak pengembalian barang'),
                    ('PIUTANG_PPNBM', 'JUMLAH_p(L2.E2.PIUTANG_PPNBM[p])', 'Piutang PPnBM dari pembeli')]
LIAB_LAIN = [('GARANSI', 'JUMLAH_p(L2.E2.SALDO_GARANSI[p])', 'Provisi garansi dan recall'),
             ('LIAB_DISKON', 'JUMLAH_p(L2.E2.LIAB_DISKON[p])', 'Liabilitas insentif dan rabat terutang'),
             ('LIAB_RETUR', 'JUMLAH_p(L2.E2.LIAB_RETUR[p])', 'Liabilitas retur terutang'),
             ('UTANG_PPNBM', 'JUMLAH_p(L2.E2.UTANG_PPNBM[p])', 'Utang PPnBM')]
OPSI = dict(
 BARIS={
  C+'REKON_PDPT': R('BULAT(ABS(L1.15.PENDAPATAN - JUMLAH_c(L2.E2.IF_PDPT_NETO[c]) - L2.E2.IF_PDPT_SAMPINGAN + L2.E2.IF_PDPT_INTERNAL))', 'Cek pendapatan laporan = ekspor engine', tipe='CEK'),
  C+'REKON_HPP': R('BULAT(ABS(L1.15.HPP - L2.E2.IF_HPP + L2.E2.IF_PDPT_INTERNAL))', 'Cek beban pokok laporan = ekspor engine', tipe='CEK'),
  C+'REKON_SEDIA': R('BULAT(ABS(L1.90.N_BAHAN + L1.90.N_WIP + L1.90.N_JADI + L1.90.N_USANG - L2.E2.IF_SALDO_PERSEDIAAN))', 'Cek persediaan laporan = ekspor engine', tipe='CEK'),
  C+'REKON_ASET': R('BULAT(ABS(L1.90.N_PIUTANG_BRUTO + L1.90.N_ASET_HAK + L1.90.N_PIUTANG_PPNBM - L2.E2.IF_ASET_OPS_LAIN))', 'Cek aset operasi lain = ekspor engine', tipe='CEK'),
  C+'REKON_LIAB': R('BULAT(ABS(L1.90.N_GARANSI + L1.90.N_LIAB_DISKON + L1.90.N_LIAB_RETUR + L1.90.N_UTANG_PPNBM - L2.E2.IF_LIAB_OPS_LAIN))', 'Cek liabilitas operasi lain = ekspor engine', tipe='CEK'),
  C+'GARANSI': R('BULAT(ABS(L2.E2.SALDO_GARANSI[p] - AWAL(L2.E2.SALDO_GARANSI[p]) - L2.E2.BEBAN_GARANSI[p] + L2.E2.GARANSI_PAKAI[p]))', 'Cek mutasi provisi garansi', 'p', tipe='CEK'),
 },
 SISIP=[
  ('Asumsi', 'PENJUALAN', None, [E+'DISKON_PCT', E+'RETUR_PCT', E+'HARI_LIAB_DISKON', E+'HARI_LIAB_RETUR', E+'HAK_KEMBALI_PCT', E+'PPNBM_TARIF', E+'HARI_SETOR_PPNBM',
                                 E+'GARANSI_PCT', E+'GARANSI_UNIT', E+'GARANSI_PAKAI_PCT']),
  ('Asumsi', 'RESEP', E+'RESEP', [E+'REWORK_PCT']),
  ('Asumsi', 'KAPASITAS DAN JAM', E+'JAM_ORANG_UNIT', [E+'REJECT_PCT', E+'ORANG_PER_LINI', E+'HC_HARIAN', E+'BASIS_UPAH']),
  ('Asumsi', 'HARGA BAHAN DAN ENERGI', E+'HARGA_LOKAL', [E+'HARGA_USD']),
  ('Asumsi', 'STOK', None, [E+'PENGHAPUSAN_PCT', E+'USANG_BAHAN_PCT', E+'USANG_JADI_PCT']),
  ('Asumsi', 'SALDO AWAL', 'AWAL:'+E+'SALDO_JADI', SW(E+'CAD_USANG_BAHAN', E+'CAD_USANG_JADI', E+'PIUTANG_BRUTO', E+'ASET_HAK', E+'PIUTANG_PPNBM')),
  ('Asumsi', 'SALDO AWAL', 'AWAL:L1.12.AKRUAL', SW(E+'SALDO_GARANSI', E+'LIAB_DISKON', E+'LIAB_RETUR', E+'UTANG_PPNBM')),
  ('Cek', 'HITUNGAN', None, [C + x for x in 'GARANSI REKON_PDPT REKON_HPP REKON_SEDIA REKON_ASET REKON_LIAB'.split()]),
 ],
 SISIP_BLOK=[
  ('Penjualan', 'PRODUK KW', ('RABAT DAN RETUR TERUTANG', [E+'LIAB_DISKON', E+'LIAB_RETUR', B(E+'PIUTANG_BRUTO', tebal=1), E+'UNIT_RETUR', B(E+'ASET_HAK', tebal=1), E+'BEBAN_HAK_KEMBALI'])),
  ('Penjualan', 'RABAT DAN RETUR TERUTANG', ('PPNBM', [E+'PPNBM_PUNGUT', B(E+'UTANG_PPNBM', tebal=1), B(E+'PIUTANG_PPNBM', tebal=1)])),
  ('Penjualan', 'PPNBM', ('GARANSI DAN RECALL', [E+'BEBAN_GARANSI', E+'GARANSI_PAKAI', B(E+'SALDO_GARANSI', tebal=1)])),
  ('Produksi', 'BIAYA PRODUKSI DAN BARANG JADI', ('CADANGAN PERSEDIAAN USANG', [E+'CAD_USANG_BAHAN', E+'CAD_USANG_JADI', B(E+'BEBAN_USANG', tebal=1)])),
 ],
 BULANAN={E+'HARGA_USD'},
 TOTAL={E+'UNIT_RETUR': 'jumlah'},
 LABEL={E+'BEBAN_GARANSI': 'Beban garansi dan recall', E+'SALDO_GARANSI': 'Provisi garansi dan recall', E+'HARGA_USD': 'Harga beli USD', 'AWAL:'+E+'SALDO_GARANSI': 'Provisi garansi'},
)

# ---------- blok opsional E2 (sejak PRD-66): cukai dan pita, pajak rokok, jaminan penundaan, PPN hasil tembakau, cadangan NRV.
# Dipakai bersama blok opsional di atas; paket E2 lain tidak berubah:
#   rangka = UT.lengkapi(*U.rangka(E2.PENDAPATAN, E2.BEBAN_POKOK + E2.BEBAN_POKOK_OPSI + E2.BEBAN_POKOK_CUKAI, E2.PERSEDIAAN + E2.PERSEDIAAN_OPSI + E2.PERSEDIAAN_CUKAI),
#                        E2.KEUANGAN_CUKAI, E2.ASET_LANCAR_LAIN, E2.LIAB_LAIN + E2.LIAB_CUKAI)
#   U.gabung(U, rangka, UT, E2, E2.OPSI, E2.CUKAI, KHUSUS)       # CUKAI sesudah OPSI: cek REKON persediaan dan liabilitas diganti versi bercukai
BEBAN_POKOK_CUKAI = [('CUKAI', 'JUMLAH_p(L2.E2.BEBAN_CUKAI_JUAL[p] + L2.E2.BEBAN_CUKAI_KELUAR[p] + L2.E2.BEBAN_CUKAI_HAPUS[p])', 'Cukai dan pajak rokok', ''),
                     ('NRV', 'JUMLAH_p(L2.E2.BEBAN_NRV[p])', 'Penurunan nilai persediaan ke NRV', '')]
PERSEDIAAN_CUKAI = [('N_CUKAI_JADI', 'JUMLAH_p(L2.E2.CUKAI_JADI_SALDO[p])', 'Barang jadi, cukai melekat'), ('N_PITA', 'JUMLAH_p(L2.E2.PITA_SALDO[p])', 'Persediaan pita cukai'),
                    ('N_CAD_NRV', 'L1.0.NOL - JUMLAH_p(L2.E2.CAD_NRV[p])', 'Penyisihan penurunan nilai persediaan')]
KEUANGAN_CUKAI = [('JAMINAN_CUKAI', 'L2.E2.BEBAN_JAMINAN_CUKAI', 'Beban jaminan penundaan cukai')]
LIAB_CUKAI = [('UTANG_CUKAI', 'JUMLAH_p(L2.E2.UTANG_CUKAI[p])', 'Utang cukai'), ('UTANG_PAJAK_ROKOK', 'JUMLAH_p(L2.E2.UTANG_PAJAK_ROKOK[p])', 'Utang pajak rokok')]
CUKAI = dict(
 BARIS={
  C+'REKON_SEDIA': R('BULAT(ABS(L1.90.N_BAHAN + L1.90.N_WIP + L1.90.N_JADI + L1.90.N_USANG + L1.90.N_CUKAI_JADI + L1.90.N_PITA + L1.90.N_CAD_NRV - L2.E2.IF_SALDO_PERSEDIAAN))',
                     'Cek persediaan laporan = ekspor engine', tipe='CEK'),
  C+'REKON_LIAB': R('BULAT(ABS(L1.90.N_GARANSI + L1.90.N_LIAB_DISKON + L1.90.N_LIAB_RETUR + L1.90.N_UTANG_PPNBM + L1.90.N_UTANG_CUKAI + L1.90.N_UTANG_PAJAK_ROKOK - L2.E2.IF_LIAB_OPS_LAIN))',
                    'Cek liabilitas operasi lain = ekspor engine', tipe='CEK'),
  C+'REKON_KEUANGAN': R('BULAT(ABS(L1.90.JAMINAN_CUKAI - L2.E2.IF_BEBAN_KEUANGAN))', 'Cek beban keuangan engine = ekspor engine', tipe='CEK'),
  C+'PITA': R('BULAT(ABS(L2.E2.PITA_SALDO[p] - L2.E2.PITA_STOK_UNIT[p] * L2.E2.PITA_RATA[p]))', 'Cek persediaan pita', 'p', tipe='CEK'),
  C+'CUKAI_JADI': R('BULAT(ABS(L2.E2.CUKAI_JADI_SALDO[p] - L2.E2.STOK_JADI_UNIT[p] * L2.E2.RATA_JADI_PUNGUT[p]))', 'Cek cukai melekat barang jadi', 'p', tipe='CEK'),
  C+'CAD_NRV': R('BULAT(ABS(L2.E2.CAD_NRV[p] - L2.E2.CAD_TARGET[p]))', 'Cek cadangan NRV = target', 'p', tipe='CEK'),
 },
 BLOK={'Asumsi': [('CUKAI, PAJAK ROKOK, DAN PPN HASIL TEMBAKAU', [E+'PUNGUT_TARIF', E+'PUNGUT_PAJAK_PCT', E+'PUNGUT_PORSI_KELUAR', E+'PUNGUT_RUSAK_PCT', E+'PUNGUT_DIO_PITA',
                                                                E+'PUNGUT_TUNDA_PCT', E+'PUNGUT_HARI_TUNDA', E+'PUNGUT_JAMINAN_PCT', E+'PUNGUT_REFUND_PCT', E+'PPN_HT_HJE',
                                                                E+'PPN_HT_TARIF', E+'CAD_NRV_UNIT'])]},
 SISIP=[
  ('Asumsi', 'SALDO AWAL', 'AWAL:'+E+'SALDO_JADI', SW(E+'CUKAI_JADI_SALDO', E+'PITA_STOK_UNIT', E+'PITA_SALDO', E+'CAD_NRV')),
  ('Asumsi', 'SALDO AWAL', 'AWAL:L1.12.AKRUAL', SW(E+'UTANG_CUKAI', E+'UTANG_PAJAK_ROKOK')),
  ('Cek', 'HITUNGAN', None, [C+'PITA', C+'CUKAI_JADI', C+'CAD_NRV', C+'REKON_KEUANGAN']),
 ],
 SISIP_BLOK=[
  ('Penjualan', 'PRODUK KW', ('DASAR PPN HASIL TEMBAKAU', [E+'PPN_HT_SELISIH'])),
  ('Produksi', 'BIAYA PRODUKSI DAN BARANG JADI', ('PITA CUKAI', [E+'PUNGUT_NILAI_UNIT', E+'PITA_PAKAI_UNIT', E+'PITA_TARGET_UNIT', E+'PITA_TEBUS_UNIT', E+'PITA_STOK_UNIT',
                                                                E+'PITA_TEBUS_RP', E+'PITA_RATA', E+'PITA_PAKAI_RP', B(E+'PITA_SALDO', tebal=1)])),
  ('Produksi', 'PITA CUKAI', ('CUKAI MELEKAT, BEBAN CUKAI, DAN NRV', [E+'RATA_JADI_PUNGUT', E+'BEBAN_CUKAI_JUAL', E+'BEBAN_CUKAI_KELUAR', E+'BEBAN_CUKAI_HAPUS',
                                                                      B(E+'CUKAI_JADI_SALDO', tebal=1), E+'CAD_TARGET', E+'BEBAN_NRV', B(E+'CAD_NRV', tebal=1)])),
  ('Produksi', 'CUKAI MELEKAT, BEBAN CUKAI, DAN NRV', ('UTANG CUKAI DAN JAMINAN', [E+'PUNGUT_ALIRAN_CUKAI', B(E+'UTANG_CUKAI', tebal=1), B(E+'UTANG_PAJAK_ROKOK', tebal=1),
                                                                                  E+'BEBAN_JAMINAN_CUKAI'])),
 ],
 FORMAT={E+'PITA_RATA': '#,##0.00', E+'RATA_JADI_PUNGUT': '#,##0.00', E+'PUNGUT_NILAI_UNIT': '#,##0.00'},
 TOTAL={E+'PUNGUT_NILAI_UNIT': '', E+'PITA_TARGET_UNIT': '', E+'PITA_STOK_UNIT': 'akhir', E+'PITA_RATA': '', E+'RATA_JADI_PUNGUT': '', E+'CAD_TARGET': 'akhir'},
 LABEL={E+'PUNGUT_NILAI_UNIT': 'Nilai pita per unit (cukai dan pajak rokok)', 'AWAL:'+E+'PITA_STOK_UNIT': 'Stok pita (keping)', E+'PPN_HT_SELISIH': 'Penyesuaian dasar PPN ke harga jual eceran'},
)

# ---------- blok opsional E2 (sejak PRD-71): royalti lisensi dan kapitalisasi biaya pengembangan produk.
# Dipakai bersama blok opsional OPSI; paket E2 lain tidak berubah:
#   rangka = UT.lengkapi(*U.rangka(E2.PENDAPATAN, E2.BEBAN_POKOK + E2.BEBAN_POKOK_OPSI + E2.BEBAN_POKOK_LISENSI, E2.PERSEDIAAN + E2.PERSEDIAAN_OPSI), (),
#                        E2.ASET_LANCAR_LAIN, E2.LIAB_LAIN + E2.LIAB_LISENSI, **E2.TAMBAH_LISENSI)
#   U.gabung(U, rangka, UT, E2, E2.OPSI, E2.LISENSI, KHUSUS)     # LISENSI sesudah OPSI: cek REKON liabilitas diganti versi beroyalti
# Belum untuk paket yang juga memakai CUKAI (REKON_LIAB keduanya saling timpa). Amortisasi pengembangan ikut beban pokok, sesuai ekspor IF_HPP engine;
# penambahannya kembali di arus kas operasi lewat L1.15.PENY_TOTAL registry (IF_PENY_LAIN).
BEBAN_POKOK_LISENSI = [('ROYALTI', 'JUMLAH_p(L2.E2.BEBAN_ROYALTI[p])', 'Royalti lisensi', ''),
                       ('AMORT_KEMBANG', 'L2.E2.AMORT_PENGEMBANGAN', 'Amortisasi aset pengembangan produk', '')]
LIAB_LISENSI = [('UTANG_ROYALTI', 'JUMLAH_p(L2.E2.SALDO_UTANG_ROYALTI[p])', 'Utang royalti')]
TAMBAH_LISENSI = dict(aset_tetap_lain=[('PENGEMBANGAN', 'L2.E2.SALDO_PENGEMBANGAN', 'Aset pengembangan produk')],
                      investasi_lain=[('PENGEMBANGAN', 'L1.0.NOL - L2.E2.KAPITAL_PENGEMBANGAN', 'Biaya pengembangan dikapitalisasi')])
LISENSI = dict(
 BARIS={
  C+'REKON_LIAB': R('BULAT(ABS(L1.90.N_GARANSI + L1.90.N_LIAB_DISKON + L1.90.N_LIAB_RETUR + L1.90.N_UTANG_PPNBM + L1.90.N_UTANG_ROYALTI - L2.E2.IF_LIAB_OPS_LAIN))',
                    'Cek liabilitas operasi lain = ekspor engine', tipe='CEK'),
  C+'REKON_ASET_TETAP': R('BULAT(ABS(L1.90.N_PENGEMBANGAN - L2.E2.IF_ASET_TETAP_LAIN))', 'Cek aset pengembangan = ekspor engine', tipe='CEK'),
  C+'REKON_INVESTASI': R('BULAT(ABS(L1.90.K_PENGEMBANGAN + L2.E2.IF_CAPEX_LAIN - L2.E2.IF_PELEPASAN_LAIN))', 'Cek arus kas investasi engine = ekspor engine', tipe='CEK'),
  C+'PENGEMBANGAN': R('BULAT(ABS(L2.E2.SALDO_PENGEMBANGAN - AWAL(L2.E2.SALDO_PENGEMBANGAN) - L2.E2.KAPITAL_PENGEMBANGAN + L2.E2.AMORT_PENGEMBANGAN))',
                      'Cek mutasi aset pengembangan', tipe='CEK'),
 },
 SISIP=[
  ('Asumsi', 'PENJUALAN', None, [E+'ROYALTI_PCT', E+'ROYALTI_MIN', E+'HARI_BAYAR_ROYALTI']),
  ('Asumsi', 'SDM', None, [E+'PORSI_KAPITAL', E+'MASA_AMORT_PENGEMBANGAN', E+'SISA_MASA_PENGEMBANGAN_AWAL']),
  ('Asumsi', 'SALDO AWAL', 'AWAL:L1.11.AKUM', SW(E+'SALDO_PENGEMBANGAN')),
  ('Asumsi', 'SALDO AWAL', 'AWAL:L1.12.AKRUAL', SW(E+'SALDO_UTANG_ROYALTI')),
  ('Cek', 'HITUNGAN', None, [C+'REKON_ASET_TETAP', C+'REKON_INVESTASI', C+'PENGEMBANGAN']),
 ],
 SISIP_BLOK=[
  ('Produksi', 'BIAYA PRODUKSI DAN BARANG JADI', ('ROYALTI DAN ASET PENGEMBANGAN', [E+'BEBAN_ROYALTI', B(E+'SALDO_UTANG_ROYALTI', tebal=1), E+'KAPITAL_SDM_TL', E+'KAPITAL_STAF', E+'KAPITAL_PENGEMBANGAN',
                                                                                    E+'AMORT_PENGEMBANGAN_AWAL', E+'SISA_PENGEMBANGAN_AWAL', E+'AMORT_PENGEMBANGAN',
                                                                                    B(E+'SALDO_PENGEMBANGAN', tebal=1)])),
 ],
 LEBUR={E+'MASA_PENGEMBANGAN_AWAL_EF'},
 FORMAT={E+'MASA_AMORT_PENGEMBANGAN': '0', E+'SISA_MASA_PENGEMBANGAN_AWAL': '0'},
 LABEL={E+'BEBAN_ROYALTI': 'Beban royalti lisensi', E+'SALDO_UTANG_ROYALTI': 'Utang royalti', E+'AMORT_PENGEMBANGAN_AWAL': 'Amortisasi saldo awal pengembangan',
        E+'SISA_PENGEMBANGAN_AWAL': 'Sisa saldo awal pengembangan', 'AWAL:'+E+'SALDO_PENGEMBANGAN': 'Aset pengembangan produk', 'AWAL:'+E+'SALDO_UTANG_ROYALTI': 'Utang royalti',
        E+'PORSI_KAPITAL': 'Porsi SDM tidak langsung dan staf pabrik dikapitalisasi'},
)

# ---------- beban penjualan khusus per kanal (pilihan, sejak PRD-47; paket yang mengisi BEBAN_JUAL_LAIN lewat lapis khusus, misal biaya kirim plant).
# Paket lain tidak berubah. Paket satu engine: rangka dengan E2.BEBAN_JUAL_KHUSUS sebagai beban_jual_lain; multi-engine: spek(E2, 'JUAL_KHUSUS').
BEBAN_JUAL_KHUSUS = [('JUAL_KHUSUS', 'JUMLAH_c(L2.E2.BEBAN_JUAL_LAIN[c])', 'Beban penjualan khusus')]
