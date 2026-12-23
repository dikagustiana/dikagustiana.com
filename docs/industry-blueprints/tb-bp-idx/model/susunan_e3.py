"""Susunan workbook, bagian ENGINE E3 (konversi rendemen): untuk paket yang memakai E3 sebagai satu-satunya engine.

Isi: sheet Penjualan dan Produksi, isian engine di sheet Asumsi, baris engine untuk rangka tiga laporan, dan cek engine.
Tidak menyebut lapis khusus. Blok yang tidak dipakai paket (kontrak progres, royalti, cukai, kemasan beredar) belum disusun;
pembangkit akan berhenti dan menyebut barisnya bila paket menghidupkannya.
"""
from susunan_umum import A, C, B, R, SW
E = 'L2.E3.'

# ---------- baris engine untuk rangka tiga laporan (susunan_umum.rangka)
PENDAPATAN = [('PDPT', 'JUMLAH_c(L2.E3.PDPT_NETO[p,c])', 'Penjualan', 'p'), ('IKUTAN', 'JUMLAH_b(L2.E3.PDPT_IKUTAN[b])', 'Penjualan produk ikutan', '')]
BEBAN_POKOK = [('HPP', 'L2.E3.HPP[p]', 'Beban pokok', 'p'), ('HPP_IKUTAN', 'JUMLAH_b(L2.E3.HPP_IKUTAN[b])', 'Beban pokok produk ikutan', ''),
               ('AFKIR', 'JUMLAH_p(L2.E3.AFKIR[p])', 'Penghapusan barang jadi', ''), ('IDLE', 'L2.E3.IDLE', 'Kapasitas menganggur', '')]
PERSEDIAAN = [('N_BAHAN', 'JUMLAH_m(L2.E3.SALDO_BAHAN[m])', 'Persediaan bahan'), ('N_WIP', 'JUMLAH_p(L2.E3.SALDO_WIP[p])', 'Barang dalam proses'),
              ('N_JADI', 'JUMLAH_p(L2.E3.SALDO_JADI[p])', 'Barang jadi'), ('N_IKUTAN', 'JUMLAH_b(L2.E3.SALDO_IKUTAN[b])', 'Persediaan produk ikutan')]
BEBAN_JUAL_LAIN = [('OLAH_IKUTAN', 'JUMLAH_b(L2.E3.BEBAN_JUAL_IKUTAN[b])', 'Olah dan jual produk ikutan')]

BARIS = {
 C+'BAHAN': R('BULAT(ABS(L2.E3.SALDO_BAHAN[m] - L2.E3.STOK_UNIT[m] * L2.E3.HARGA_RATA[m]))', 'Cek persediaan bahan', 'm', tipe='CEK'),
 C+'JADI': R('BULAT(ABS(L2.E3.SALDO_JADI[p] - L2.E3.STOK_JADI_UNIT[p] * L2.E3.HPP_UNIT[p]))', 'Cek barang jadi', 'p', tipe='CEK'),
 C+'IKUTAN': R('BULAT(ABS(JUMLAH_p(L2.E3.KREDIT_IKUTAN[p]) - JUMLAH_b(L2.E3.NILAI_IKUTAN[b])))', 'Cek kredit produk ikutan', tipe='CEK'),
 C+'OVH': R('BULAT(ABS(JUMLAH_g(L2.E3.POOL_NILAI[g]) + L2.E3.POOL_GERAK_TOTAL - JUMLAH_p(L2.E3.OVH_PRODUK[p]) - L2.E3.IDLE))', 'Cek alokasi overhead', tipe='CEK'),
 C+'UPAH': R('BULAT(ABS(JUMLAH_p(L2.E3.UPAH_PRODUK[p]) - L1.9.BIAYA_SDM[k=LANGSUNG]))', 'Cek upah langsung', tipe='CEK'),
 C+'JAM': R('BULAT(MAKS(L2.E3.JAM_MESIN[s] - L2.E3.JAM_EFEKTIF[s], L1.0.NOL))', 'Jam mesin di atas kapasitas', 's', tipe='CEK', satuan='jam'),
}
POOL_DASAR = 'LISTRIK AIR PEML_MESIN PEML_BANG RT_PABRIK MUTU ASURANSI_PABRIK'.split()
POOL_GERAK = ['LISTRIK', 'AIR', 'PEML_MESIN']                     # pool bertarif (tambal_gerak.py)
TARIF_POOL = [E + 'POOL_' + x + '_TARIF' for x in POOL_GERAK]

BLOK = {
 'Asumsi': [
  ('PENJUALAN', [E+'VOL_JUAL', E+'HARGA', E+'DISKON_PCT', E+'KLAIM_PCT', E+'RETUR_PCT']),
  ('KAPASITAS DAN JAM', [E+'LINI', E+'SHIFT', E+'SHIFT_CADANGAN', E+'BIAYA_SHIFT_DASAR', E+'JAM_SHIFT', E+'HENTI_PCT', E+'KAP_NORMAL', E+'JAM_MESIN_UNIT', E+'JAM_ORANG_UNIT', E+'LUAS_PRODUK']),
  ('RENDEMEN DAN PRODUK IKUTAN', [E+'TIDAK_LEWAT', E+'REND_PCT', E+'KOEF_IKUTAN', E+'HARGA_IKUTAN', E+'BIAYA_IKUTAN_PCT', E+'DIO_IKUTAN']),
  ('PEMAKAIAN BAHAN DAN ENERGI', [E+'RESEP_MASUK', E+'RESEP_KELUAR', E+'REWORK_PCT', E+'SELISIH_PAKAI', E+'ENERGI_UNIT']),
  ('HARGA BAHAN DAN ENERGI', [E+'HARGA_LOKAL', E+'REFAKSI_PCT', E+'HARGA_ENERGI']),
  ('STOK', [E+'DIO_BAHAN', E+'HARI_WIP', E+'DIO_JADI', E+'PENGHAPUSAN_PCT']),
  ('OVERHEAD PABRIK, BAGIAN DASAR PER BULAN', [E + 'POOL_' + x + '_DASAR' for x in POOL_DASAR] + [E+'POOL_VAR_PCT']),
  ('OVERHEAD PABRIK MENGIKUTI JAM MESIN', TARIF_POOL),
 ],
 'Penjualan': [
  ('KALENDER DAN INDEKS', ['L1.1.HARI_KAL', 'L1.1.HARI_KERJA', 'L1.1.IDX_INFL', 'L1.1.IDX_UPAH']),
  ('VOLUME', [E+'VOL_JUAL_BP', E+'VOL_JUAL_P']),
  ('PENDAPATAN', [E+'PDPT_KOTOR', E+'DISKON', E+'KLAIM', E+'RETUR', B(E+'PDPT_NETO', tebal=1)]),
  ('PRODUK IKUTAN', [E+'VOL_JUAL_IKUTAN', E+'PDPT_IKUTAN', E+'BEBAN_JUAL_IKUTAN']),
 ],
 'Produksi': [
  ('RENCANA PRODUKSI', [E+'STOK_JADI_TARGET', E+'UNIT_HAPUS', B(E+'VOL_PROD', tebal=1), E+'STOK_JADI_UNIT', E+'INPUT_STASIUN', E+'OUTPUT_STASIUN']),
  ('KAPASITAS', [E+'JAM_TERSEDIA', E+'JAM_MESIN', E+'UTILISASI', E+'UTIL_PENENTU', E+'KURANG_JAM', E+'JAM_PER_SHIFT', B(E+'SHIFT_AKTIF', tebal=1), E+'JAM_EFEKTIF', E+'BIAYA_SHIFT', E+'JAM_MESIN_P', E+'JAM_ORANG', E+'JAM_ORANG_P']),
  ('PRODUK IKUTAN', [E+'IKUTAN_STASIUN', E+'VOL_IKUTAN', E+'NRV_IKUTAN', E+'NILAI_IKUTAN', E+'KREDIT_IKUTAN', E+'STOK_IKUTAN_TARGET', E+'STOK_IKUTAN_UNIT', E+'HARGA_RATA_IKUTAN', E+'HPP_IKUTAN', B(E+'SALDO_IKUTAN', tebal=1)]),
  ('PEMAKAIAN BAHAN', [E+'PAKAI_STD', E+'PAKAI', E+'PAKAI_M']),
  ('MUTASI BAHAN', [E+'HARGA_BAHAN', E+'STOK_TARGET', E+'BELI_UNIT', E+'STOK_UNIT', E+'BELI_RP', E+'HARGA_RATA', E+'PAKAI_RP', B(E+'SALDO_BAHAN', tebal=1)]),
  ('UPAH LANGSUNG DAN ENERGI', [E+'UPAH_VARIABEL', E+'UPAH_PRODUK', E+'ENERGI']),
  ('OVERHEAD PABRIK', [E+'POOL_NILAI'] + [E + 'POOL_' + x + '_GERAK' for x in POOL_GERAK] + [B(E+'POOL_GERAK_TOTAL', tebal=1), E+'POOL_TUNAI', E+'POOL_VAR', E+'POOL_TETAP', E+'FAKTOR_SERAP',
                        E+'TETAP_DISERAP', E+'IDLE', E+'ALOKASI', E+'OVH_GERAK', B(E+'OVH_PRODUK', tebal=1)]),
  ('BIAYA PRODUKSI DAN BARANG JADI', [E+'BIAYA_BAHAN', E+'BIAYA_KONVERSI', B(E+'BIAYA_PROD', tebal=1), E+'SALDO_WIP', E+'BIAYA_SELESAI', E+'HPP_UNIT', B(E+'HPP', tebal=1), E+'AFKIR', B(E+'SALDO_JADI', tebal=1)]),
 ],
}
SISIP = [
 ('Asumsi', 'SDM', 'L1.9.TARIF_JAM_HARIAN', [E+'TARIF_BORONG', E+'TARIF_BORONG_PRODUK']),   # tarif per produk (tambal_sisa.py): tampil hanya bila diisi
 ('Asumsi', 'SALDO AWAL', 'AWAL:L1.14.CKPN_SALDO', SW(E+'STOK_UNIT', E+'SALDO_BAHAN', E+'SALDO_WIP', E+'STOK_JADI_UNIT', E+'SALDO_JADI', E+'STOK_IKUTAN_UNIT', E+'SALDO_IKUTAN')),
 ('Unit Economics', 'BIAYA VARIABEL DAN TITIK IMPAS', '^', [E+'OVH_VAR_PRODUK', E+'HPP_VAR']),
 ('Cek', 'BATAS OPERASI', '^', [C+'JAM']),
 ('Cek', 'HITUNGAN', '^', [C + x for x in 'BAHAN JADI IKUTAN OVH UPAH'.split()]),
]
URUT_SHEET = ['Asumsi', 'Penjualan', 'Produksi', 'SDM dan Beban', 'Aset dan Utang', 'MK dan Pajak', 'Laba Rugi', 'Neraca', 'Arus Kas', 'Unit Economics', 'Cek']
URUT_BLOK = {'Asumsi': ['SKENARIO', 'PENJUALAN', 'KALENDER DAN INDEKS', 'KAPASITAS DAN JAM', 'RENDEMEN DAN PRODUK IKUTAN', 'PEMAKAIAN BAHAN DAN ENERGI', 'HARGA BAHAN DAN ENERGI', 'STOK',
                        'OVERHEAD PABRIK, BAGIAN DASAR PER BULAN', 'OVERHEAD PABRIK MENGIKUTI JAM MESIN', 'SDM', 'BEBAN JUAL DAN UMUM', 'ASET TETAP DAN SEWA', 'PENDANAAN', 'MODAL KERJA', 'PAJAK', 'SALDO AWAL']}

SATUKAN = {E+'PORSI_BERSAMA': 1}                                  # paket satu engine: seluruh biaya bersama milik engine ini
LEBUR = {E+'TARIF_BORONG_SELISIH', E+'HARGA_NETO', E+'DRIVER_PRODUK', E+'HARGA_BP', E+'INPUT_UNIT', E+'INPUT_RANTAI', E+'LEWAT', E+'REND_EF', E+'IKUTAN_UNIT', E+'SUSUT_PCT', E+'SUSUT_UNIT', E+'UPAH_VAR_PRODUK',
         E+'MARGIN_UNIT', E+'MARGIN_PCT', E+'PENENTU'} | {E + 'POOL_' + x for x in POOL_GERAK}
TEKS_HIDUP = {E+'TIDAK_LEWAT'}                                   # penanda rute (tambal_rute.py): tampil dan hidup bila diisi YA
HIDUP = {E+'SHIFT_CADANGAN', E+'BIAYA_SHIFT_DASAR'} | set(TARIF_POOL)
BULANAN = {E+'VOL_JUAL'}
JUDUL = {'Penjualan': 'PENJUALAN', 'Produksi': 'PRODUKSI DAN HPP'}
FORMAT = {E+'JAM_MESIN_UNIT': '0.0000', E+'JAM_ORANG_UNIT': '0.0000', E+'HARGA_RATA': '#,##0.00', E+'HPP_UNIT': '#,##0.00', E+'HARGA_RATA_IKUTAN': '#,##0.00', E+'JAM_SHIFT': '0',
          E+'SHIFT_CADANGAN': '0', E+'SHIFT': '0', E+'LINI': '0', E+'SHIFT_AKTIF': '0;(0);"-"', E+'RESEP_MASUK': '0.0000', E+'RESEP_KELUAR': '0.0000', E+'ENERGI_UNIT': '0.0000'}
TOTAL = {E+'UTIL_PENENTU': '', E+'SHIFT_AKTIF': 'jumlah', E+'JAM_PER_SHIFT': '', E+'STOK_UNIT': 'akhir', E+'STOK_JADI_UNIT': 'akhir', E+'STOK_IKUTAN_UNIT': 'akhir', E+'STOK_TARGET': '',
         E+'STOK_JADI_TARGET': '', E+'STOK_IKUTAN_TARGET': '', E+'NRV_IKUTAN': '', E+'HARGA_BAHAN': ''}
LABEL = {
 E+'TARIF_BORONG_PRODUK': 'Tarif borongan per produk di tahap',
 E+'TIDAK_LEWAT': 'Tidak melalui tahap (YA)',
 E+'POOL_LISTRIK_TARIF': 'Listrik pabrik per jam mesin', E+'POOL_AIR_TARIF': 'Air dan utilitas pabrik per jam mesin', E+'POOL_PEML_MESIN_TARIF': 'Pemeliharaan mesin per jam mesin',
 E+'POOL_NILAI': 'Nilai pool, bagian dasar', E+'POOL_GERAK_TOTAL': 'Jumlah overhead mengikuti jam mesin', E+'OVH_GERAK': 'Overhead mengikuti jam mesin per produk',
 E+'POOL_LISTRIK_GERAK': 'Listrik pabrik, mengikuti jam mesin', E+'POOL_AIR_GERAK': 'Air dan utilitas pabrik, mengikuti jam mesin', E+'POOL_PEML_MESIN_GERAK': 'Pemeliharaan mesin, mengikuti jam mesin',
 E+'SHIFT_CADANGAN': 'Shift cadangan', E+'BIAYA_SHIFT_DASAR': 'Biaya per shift tambahan', E+'JAM_EFEKTIF': 'Jam tersedia termasuk shift tambahan', E+'KURANG_JAM': 'Kekurangan jam shift dasar',
 E+'JAM_TERSEDIA': 'Jam mesin tersedia shift dasar', E+'UTILISASI': 'Utilisasi shift dasar', E+'HARGA_LOKAL': 'Harga beli bahan',
 'AWAL:'+E+'STOK_UNIT': 'Stok bahan', 'AWAL:'+E+'STOK_JADI_UNIT': 'Stok barang jadi', 'AWAL:'+E+'STOK_IKUTAN_UNIT': 'Stok produk ikutan',
}

# ---------- blok kontrak menurut progres (pilihan; paket yang mengisi NILAI_KONTRAK). Paket lain tidak berubah.
# Pakai di susunan paket: rangka dengan PENDAPATAN_KONTRAK, lalu UT.lengkapi(..., (), ASET_LANCAR_LAIN, LIAB_LAIN), dan
# U.gabung(U, rangka, susunan_umum_tambah, E3, E3.KONTRAK, KHUSUS). REKON_LIAB berhenti di nol hanya bila blok liabilitas
# engine lain (provisi, royalti, cukai, jaminan kemasan) kosong, jadi blok itu ketahuan bila dihidupkan.
PENDAPATAN_KONTRAK = PENDAPATAN + [('PROGRES', 'JUMLAH_c(L2.E3.PDPT_PROGRES[c])', 'Pendapatan kontrak menurut progres', '')]
ASET_LANCAR_LAIN = [('ASET_KONTRAK', 'JUMLAH_c(L2.E3.SALDO_ASET_KONTRAK[c])', 'Aset kontrak')]
LIAB_LAIN = [('LIAB_KONTRAK', 'JUMLAH_c(L2.E3.SALDO_LIAB_KONTRAK[c])', 'Liabilitas kontrak')]
KONTRAK = dict(
 BARIS={
  C+'REKON_PDPT': R('BULAT(ABS(L1.15.PENDAPATAN - JUMLAH_c(L2.E3.IF_PDPT_NETO[c]) - L2.E3.IF_PDPT_SAMPINGAN))', 'Cek pendapatan laporan = ekspor engine', tipe='CEK'),
  C+'REKON_ASET': R('BULAT(ABS(L1.90.N_ASET_KONTRAK + L2.E3.SALDO_HAK_BAHAN - L2.E3.IF_ASET_OPS_LAIN))', 'Cek aset operasi lain = ekspor engine', tipe='CEK'),
  C+'REKON_LIAB': R('BULAT(ABS(L1.90.N_LIAB_KONTRAK - L2.E3.IF_LIAB_OPS_LAIN))', 'Cek liabilitas operasi lain = ekspor engine', tipe='CEK'),
 },
 SISIP=[
  ('Asumsi', 'PENJUALAN', E+'RETUR_PCT', [E+'NILAI_KONTRAK', E+'PCT_SELESAI']),
  ('Asumsi', 'SALDO AWAL', 'AWAL:'+E+'SALDO_IKUTAN', SW(E+'SALDO_ASET_KONTRAK')),
  ('Asumsi', 'SALDO AWAL', 'AWAL:L1.12.AKRUAL', SW(E+'SALDO_LIAB_KONTRAK')),
  ('Cek', 'HITUNGAN', None, [C+'REKON_PDPT', C+'REKON_ASET', C+'REKON_LIAB']),
 ],
 SISIP_BLOK=[('Penjualan', 'PENDAPATAN', ('KONTRAK MENURUT PROGRES', [E+'TERMIN_BULAN', B(E+'PDPT_PROGRES', tebal=1), B(E+'SALDO_ASET_KONTRAK', tebal=1),
                                                                     B(E+'SALDO_LIAB_KONTRAK', tebal=1)]))],
 TOTAL={E+'SALDO_ASET_KONTRAK': 'akhir', E+'SALDO_LIAB_KONTRAK': 'akhir'},
 LABEL={E+'TERMIN_BULAN': 'Tagihan kanal kontrak bulan ini (penjualan kanal itu)', E+'PDPT_PROGRES': 'Pendapatan menurut progres di luar tagihan',
        'AWAL:'+E+'SALDO_ASET_KONTRAK': 'Aset kontrak', 'AWAL:'+E+'SALDO_LIAB_KONTRAK': 'Liabilitas kontrak'},
)

# ---------- blok royalti, aset tetap kelolaan engine (deplesi), dan provisi kelolaan engine (pilihan; paket yang mengisi BEBAN_ROYALTI,
# CAPEX/DEPLESI_ASET_LAIN, atau BEBAN_PROVISI, misal tambang). Paket lain tidak berubah.
# Pakai di susunan paket: rangka dengan BEBAN_POKOK + BEBAN_POKOK_ASET_LAIN, lalu UT.lengkapi(..., **TAMBAH_ASET_LAIN), dan
# U.gabung(U, rangka, susunan_umum_tambah, E3, E3.ASET_LAIN, KHUSUS). Baris isian engine yang diisi lapis khusus tidak tampil di sini;
# baris lapis khususnya ditempatkan susunan paket. REKON_LIAB_LAIN berhenti di nol hanya bila kontrak, cukai, dan jaminan kemasan kosong.
BEBAN_POKOK_ASET_LAIN = [('ROYALTI', 'L2.E3.BEBAN_ROYALTI', 'Royalti dan iuran atas penjualan', ''), ('DEPLESI', 'L2.E3.DEPLESI_ASET_LAIN', 'Deplesi dan amortisasi aset kelolaan engine', ''),
                         ('PROVISI_ENGINE', 'L2.E3.BEBAN_PROVISI', 'Penambahan provisi', '')]
TAMBAH_ASET_LAIN = dict(
 keuangan_lain=[('AKRESI', 'L2.E3.AKRESI_LAIN', 'Akresi provisi')],
 liab_lain=[('PROVISI_LAIN', 'L2.E3.SALDO_PROVISI_LAIN', 'Provisi kelolaan engine'), ('UTANG_ROYALTI', 'L2.E3.SALDO_UTANG_ROYALTI', 'Utang royalti dan iuran')],
 aset_tetap_lain=[('ASET_LAIN', 'L2.E3.SALDO_ASET_LAIN', 'Aset tetap kelolaan engine')],
 investasi_lain=[('ASET_LAIN', 'L1.0.NOL - L2.E3.CAPEX_ASET_LAIN', 'Pengeluaran aset tetap kelolaan engine')])
ASET_LAIN = dict(
 BARIS={
  C+'REKON_HPP': R('BULAT(ABS(L1.15.HPP - L2.E3.IF_HPP))', 'Cek beban pokok laporan = ekspor engine', tipe='CEK'),
  C+'REKON_ASET_LAIN': R('BULAT(ABS(L1.90.N_ASET_LAIN - L2.E3.IF_ASET_TETAP_LAIN))', 'Cek aset tetap kelolaan engine = ekspor engine', tipe='CEK'),
  C+'REKON_LIAB_LAIN': R('BULAT(ABS(L1.90.N_PROVISI_LAIN + L1.90.N_UTANG_ROYALTI - L2.E3.IF_LIAB_OPS_LAIN))', 'Cek liabilitas operasi lain = ekspor engine', tipe='CEK'),
 },
 SISIP=[
  ('Asumsi', 'SALDO AWAL', 'AWAL:'+E+'SALDO_IKUTAN', SW(E+'SALDO_ASET_LAIN')),
  ('Asumsi', 'SALDO AWAL', 'AWAL:L1.12.PROVISI', SW(E+'SALDO_PROVISI_LAIN', E+'SALDO_UTANG_ROYALTI')),
  ('Cek', 'HITUNGAN', None, [C+'REKON_HPP', C+'REKON_ASET_LAIN', C+'REKON_LIAB_LAIN']),
 ],
 SISIP_BLOK=[('Produksi', 'BIAYA PRODUKSI DAN BARANG JADI', ('ROYALTI, ASET KELOLAAN ENGINE, DAN PROVISI', [
  E+'BEBAN_ROYALTI', E+'HARI_BAYAR_ROYALTI', B(E+'SALDO_UTANG_ROYALTI', tebal=1), E+'CAPEX_ASET_LAIN', E+'DEPLESI_ASET_LAIN', B(E+'SALDO_ASET_LAIN', tebal=1),
  E+'BEBAN_PROVISI', E+'AKRESI_LAIN', E+'REALISASI_PROVISI', B(E+'SALDO_PROVISI_LAIN', tebal=1)]))],
 LABEL={'AWAL:'+E+'SALDO_ASET_LAIN': 'Aset tetap kelolaan engine', 'AWAL:'+E+'SALDO_PROVISI_LAIN': 'Provisi kelolaan engine',
        'AWAL:'+E+'SALDO_UTANG_ROYALTI': 'Utang royalti dan iuran'},
)

# ---------- blok cukai berpita dan penurunan nilai persediaan (pilihan; paket yang mengisi PUNGUT_TARIF atau CAD_NRV_UNIT, misal minuman
# beralkohol). Paket lain tidak berubah. Pakai di susunan paket: rangka dengan BEBAN_POKOK + BEBAN_POKOK_PUNGUT dan PERSEDIAAN + PERSEDIAAN_PUNGUT,
# lalu UT.lengkapi(..., **TAMBAH_PUNGUT) (gabungkan daftarnya bila blok lain juga dipakai), dan U.gabung(U, rangka, susunan_umum_tambah, E3, E3.PUNGUT, KHUSUS).
# Isian engine disisipkan ke blok Asumsi yang sudah ada (URUT_BLOK tidak berubah). Rekonsiliasi liabilitas operasi lain disusun paket,
# karena ekspor engine menjumlah cukai, kontrak, royalti, dan jaminan kemasan sekaligus.
BEBAN_POKOK_PUNGUT = [('CUKAI', 'JUMLAH_p(L2.E3.BEBAN_CUKAI_JUAL[p] + L2.E3.BEBAN_CUKAI_KELUAR[p])', 'Cukai dan pajak atas barang terjual', ''),
                      ('CUKAI_HAPUS', 'JUMLAH_p(L2.E3.BEBAN_CUKAI_HAPUS[p])', 'Cukai atas barang musnah', ''),
                      ('NRV', 'JUMLAH_p(L2.E3.BEBAN_NRV[p])', 'Penurunan (pemulihan) nilai persediaan', '')]
PERSEDIAAN_PUNGUT = [('N_PITA', 'JUMLAH_p(L2.E3.PITA_SALDO[p])', 'Persediaan pita cukai'), ('N_CUKAI_JADI', 'JUMLAH_p(L2.E3.CUKAI_JADI_SALDO[p])', 'Cukai melekat pada barang jadi'),
                     ('N_CAD_NRV', 'L1.0.NOL - JUMLAH_p(L2.E3.CAD_NRV[p])', 'Cadangan penurunan nilai persediaan')]
TAMBAH_PUNGUT = dict(keuangan_lain=[('JAMINAN_CUKAI', 'L2.E3.BEBAN_JAMINAN_CUKAI', 'Biaya jaminan penundaan cukai')],
                     liab_lain=[('UTANG_CUKAI', 'JUMLAH_p(L2.E3.UTANG_CUKAI[p] + L2.E3.UTANG_PAJAK_ROKOK[p])', 'Utang cukai dan pajak rokok')])
PUNGUT = dict(
 BARIS={
  C+'REKON_HPP_PUNGUT': R('BULAT(ABS(L1.15.HPP - L2.E3.IF_HPP))', 'Cek beban pokok laporan = ekspor engine', tipe='CEK'),
  C+'REKON_SEDIA': R('BULAT(ABS(L1.90.N_BAHAN + L1.90.N_WIP + L1.90.N_JADI + L1.90.N_IKUTAN + L1.90.N_PITA + L1.90.N_CUKAI_JADI + L1.90.N_CAD_NRV'
                     ' - L2.E3.IF_SALDO_PERSEDIAAN))', 'Cek persediaan laporan = ekspor engine', tipe='CEK'),
  C+'PITA': R('BULAT(ABS(L2.E3.PITA_SALDO[p] - L2.E3.PITA_STOK_UNIT[p] * L2.E3.PITA_RATA[p]))', 'Cek persediaan pita', 'p', tipe='CEK'),
  C+'CUKAI_JADI': R('BULAT(ABS(L2.E3.CUKAI_JADI_SALDO[p] - L2.E3.STOK_JADI_UNIT[p] * L2.E3.RATA_JADI_PUNGUT[p]))', 'Cek cukai melekat pada barang jadi', 'p', tipe='CEK'),
 },
 SISIP=[
  ('Asumsi', 'STOK', None, [E+'PUNGUT_TARIF', E+'PUNGUT_PAJAK_PCT', E+'PUNGUT_PORSI_KELUAR', E+'PUNGUT_RUSAK_PCT', E+'PUNGUT_DIO_PITA', E+'PUNGUT_TUNDA_PCT',
                            E+'PUNGUT_HARI_TUNDA', E+'PUNGUT_JAMINAN_PCT', E+'PUNGUT_REFUND_PCT', E+'CAD_NRV_UNIT']),
  ('Asumsi', 'SALDO AWAL', 'AWAL:'+E+'SALDO_IKUTAN', SW(E+'PITA_STOK_UNIT', E+'PITA_SALDO', E+'CUKAI_JADI_SALDO', E+'CAD_NRV')),
  ('Asumsi', 'SALDO AWAL', 'AWAL:L1.12.AKRUAL', SW(E+'UTANG_CUKAI', E+'UTANG_PAJAK_ROKOK')),
  ('Cek', 'HITUNGAN', None, [C+'PITA', C+'CUKAI_JADI', C+'REKON_HPP_PUNGUT', C+'REKON_SEDIA']),
 ],
 SISIP_BLOK=[('Produksi', 'BIAYA PRODUKSI DAN BARANG JADI', ('PENURUNAN NILAI PERSEDIAAN', [E+'CAD_TARGET', E+'BEBAN_NRV', B(E+'CAD_NRV', tebal=1)])),
             ('Produksi', 'BIAYA PRODUKSI DAN BARANG JADI', ('CUKAI DAN PITA', [
  E+'PUNGUT_NILAI_UNIT', E+'PITA_PAKAI_UNIT', E+'PITA_TARGET_UNIT', E+'PITA_TEBUS_UNIT', E+'PITA_STOK_UNIT', E+'PITA_TEBUS_RP', E+'PITA_RATA', E+'PITA_PAKAI_RP',
  B(E+'PITA_SALDO', tebal=1), E+'RATA_JADI_PUNGUT', E+'BEBAN_CUKAI_JUAL', E+'BEBAN_CUKAI_KELUAR', E+'BEBAN_CUKAI_HAPUS', B(E+'CUKAI_JADI_SALDO', tebal=1),
  E+'PUNGUT_ALIRAN_CUKAI', B(E+'UTANG_CUKAI', tebal=1), E+'UTANG_PAJAK_ROKOK', E+'BEBAN_JAMINAN_CUKAI']))],
 TOTAL={E+'PITA_STOK_UNIT': 'akhir', E+'PITA_TARGET_UNIT': '', E+'PITA_RATA': '', E+'RATA_JADI_PUNGUT': '', E+'PUNGUT_NILAI_UNIT': '', E+'CAD_TARGET': 'akhir'},
 FORMAT={E+'PITA_RATA': '#,##0.00', E+'RATA_JADI_PUNGUT': '#,##0.00'},
 LABEL={'AWAL:'+E+'PITA_STOK_UNIT': 'Stok pita cukai', 'AWAL:'+E+'PITA_SALDO': 'Persediaan pita cukai', 'AWAL:'+E+'CUKAI_JADI_SALDO': 'Cukai melekat pada barang jadi',
        'AWAL:'+E+'CAD_NRV': 'Cadangan penurunan nilai persediaan', 'AWAL:'+E+'UTANG_CUKAI': 'Utang cukai', 'AWAL:'+E+'UTANG_PAJAK_ROKOK': 'Utang pajak rokok'},
)

# ---------- blok kemasan beredar (pilihan; paket yang mengisi KEM_HARGA, misal botol, krat, dan keg yang kembali). Paket lain tidak berubah.
# Pakai di susunan paket: rangka dengan BEBAN_POKOK + BEBAN_POKOK_KEMASAN, lalu UT.lengkapi(..., **TAMBAH_KEMASAN) (gabungkan daftarnya bila blok
# lain juga dipakai), dan U.gabung(U, rangka, susunan_umum_tambah, E3, E3.KEMASAN, KHUSUS). Penyusutan dan penghapusan kemasan masuk
# L1.15.PENY_TOTAL lewat ekspor engine, jadi ditambahkan kembali di arus kas operasi; pembelian kemasan di arus kas investasi.
BEBAN_POKOK_KEMASAN = [('PENY_KEMASAN', 'JUMLAH_q(L2.E3.KEM_PENY[q])', 'Penyusutan kemasan beredar', ''),
                       ('HAPUS_KEMASAN', 'JUMLAH_q(L2.E3.KEM_HAPUS_RP[q])', 'Penghapusan kemasan hilang', '')]
TAMBAH_KEMASAN = dict(liab_lain=[('JAMINAN_KEMASAN', 'JUMLAH_q(L2.E3.SALDO_JAMINAN[q])', 'Jaminan kemasan dari distributor')],
                      aset_tetap_lain=[('KEMASAN', 'JUMLAH_q(L2.E3.SALDO_KEMASAN[q])', 'Kemasan beredar (neto)')],
                      investasi_lain=[('KEMASAN', 'L1.0.NOL - JUMLAH_q(L2.E3.KEM_BELI_RP[q])', 'Pembelian kemasan beredar')],
                      pl_lain=[('JAMINAN_HANGUS', 'JUMLAH_q(L2.E3.JAMINAN_HANGUS[q])', 'Jaminan kemasan hangus')])
KEMASAN = dict(
 BARIS={
  C+'REKON_ASET_KEMASAN': R('BULAT(ABS(L1.90.N_KEMASAN - L2.E3.IF_ASET_TETAP_LAIN))', 'Cek aset kemasan beredar = ekspor engine', tipe='CEK'),
  C+'KEMASAN': R('BULAT(ABS(L2.E3.SALDO_KEMASAN[q] - L2.E3.KEM_MILIK[q] * L2.E3.KEM_NBV_UNIT[q]))', 'Cek nilai kemasan beredar', 'q', tipe='CEK'),
  C+'JAMINAN': R('BULAT(ABS(L2.E3.SALDO_JAMINAN[q] - L2.E3.KEM_PASAR[q] * L2.E3.KEM_JAMINAN_UNIT[q]))', 'Cek jaminan kemasan', 'q', tipe='CEK'),
 },
 SISIP=[
  ('Asumsi', 'PENJUALAN', None, [E+'KEM_HARGA', E+'KEM_BELI', E+'KEM_KELUAR', E+'KEM_KEMBALI_PCT', E+'KEM_HILANG_PCT', E+'KEM_PUTARAN', E+'KEM_JAMINAN_UNIT']),
  ('Asumsi', 'SALDO AWAL', 'AWAL:'+E+'SALDO_IKUTAN', SW(E+'KEM_PASAR', E+'KEM_MILIK', E+'SALDO_KEMASAN')),
  ('Asumsi', 'SALDO AWAL', 'AWAL:L1.12.AKRUAL', SW(E+'SALDO_JAMINAN')),
  ('Cek', 'HITUNGAN', None, [C+'KEMASAN', C+'JAMINAN', C+'REKON_ASET_KEMASAN']),
 ],
 SISIP_BLOK=[('Penjualan', 'PENDAPATAN', ('KEMASAN BEREDAR', [E+'KEM_KEMBALI', E+'KEM_HILANG', B(E+'KEM_PASAR', tebal=1), B(E+'KEM_MILIK', tebal=1), E+'KEM_BELI_RP',
                                                           E+'KEM_PENY', E+'KEM_NBV_UNIT', E+'KEM_HAPUS_RP', B(E+'SALDO_KEMASAN', tebal=1), E+'JAMINAN_HANGUS',
                                                           B(E+'SALDO_JAMINAN', tebal=1)]))],
 TOTAL={E+'KEM_PASAR': 'akhir', E+'KEM_MILIK': 'akhir', E+'KEM_NBV_UNIT': ''},
 FORMAT={E+'KEM_NBV_UNIT': '#,##0.00'},
 LABEL={'AWAL:'+E+'KEM_PASAR': 'Kemasan beredar di pasar', 'AWAL:'+E+'KEM_MILIK': 'Kemasan beredar milik sendiri', 'AWAL:'+E+'SALDO_KEMASAN': 'Kemasan beredar (neto)',
        'AWAL:'+E+'SALDO_JAMINAN': 'Jaminan kemasan dari distributor'},
)

# ---------- beban penjualan khusus per kanal (pilihan; paket yang mengisi BEBAN_JUAL_LAIN lewat lapis khusus, misal distribusi dan pengantongan).
# Paket lain tidak berubah. Pakai di susunan paket: rangka dengan E3.BEBAN_JUAL_LAIN + E3.BEBAN_JUAL_KHUSUS sebagai beban_jual_lain.
BEBAN_JUAL_KHUSUS = [('JUAL_KHUSUS', 'JUMLAH_c(L2.E3.BEBAN_JUAL_LAIN[c])', 'Beban penjualan khusus')]

# ---------- hak ambil-atau-bayar bahan (pilihan, sejak PRD-80 revisi 11; paket yang mengisi BAYAR/PAKAI/HANGUS_HAK_BAHAN atau bersaldo awal hak bahan).
# Aset operasi: saldonya di aset lancar lain (ekspor IF_ASET_OPS_LAIN), pembayarannya arus kas operasi, pemakaian dan hangusnya di beban pokok.
# Paket lain tidak berubah. Pakai: rangka dengan BEBAN_POKOK + BEBAN_POKOK_HAK_BAHAN, UT.lengkapi(..., aset_lancar_lain=ASET_LANCAR_HAK_BAHAN), lalu
# U.gabung(U, rangka, UT, E3, E3.HAK_BAHAN, KHUSUS); multi-engine: spek(E3, 'HAK_BAHAN'). Boleh bersama KONTRAK: ekspor engine menjumlah
# aset kontrak dan hak bahan, jadi REKON_ASET dan REKON_HAK_BAHAN masing-masing membaca bagian blok lain dari baris engine. Hak bahan yang hidup tanpa
# blok ini kelihatan di Cek neraca.
BEBAN_POKOK_HAK_BAHAN = [('HAK_BAHAN', 'L2.E3.PAKAI_HAK_BAHAN + L2.E3.HANGUS_HAK_BAHAN', 'Hak ambil-atau-bayar bahan dipakai dan hangus', '')]
ASET_LANCAR_HAK_BAHAN = [('HAK_BAHAN', 'L2.E3.SALDO_HAK_BAHAN', 'Uang muka hak ambil-atau-bayar bahan')]
HAK_BAHAN = dict(
 BARIS={C+'REKON_HAK_BAHAN': R('BULAT(ABS(L1.90.N_HAK_BAHAN + JUMLAH_c(L2.E3.SALDO_ASET_KONTRAK[c]) - L2.E3.IF_ASET_OPS_LAIN))', 'Cek hak ambil-atau-bayar bahan = ekspor engine', tipe='CEK')},
 SISIP=[
  ('Asumsi', 'SALDO AWAL', 'AWAL:'+E+'SALDO_IKUTAN', SW(E+'SALDO_HAK_BAHAN')),
  ('Cek', 'HITUNGAN', None, [C+'REKON_HAK_BAHAN']),
 ],
 SISIP_BLOK=[('Produksi', 'BIAYA PRODUKSI DAN BARANG JADI', ('HAK AMBIL-ATAU-BAYAR BAHAN', [
  E+'BAYAR_HAK_BAHAN', E+'PAKAI_HAK_BAHAN', E+'HANGUS_HAK_BAHAN', B(E+'SALDO_HAK_BAHAN', tebal=1)]))],
 BULANAN={E+'BAYAR_HAK_BAHAN', E+'PAKAI_HAK_BAHAN', E+'HANGUS_HAK_BAHAN'},
 LABEL={'AWAL:'+E+'SALDO_HAK_BAHAN': 'Uang muka hak ambil-atau-bayar bahan'},
)
