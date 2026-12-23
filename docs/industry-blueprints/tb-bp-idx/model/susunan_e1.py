"""Susunan workbook, bagian ENGINE E1 (perdagangan dan distribusi): untuk paket yang memakai E1 sebagai satu-satunya engine.

Isi: sheet Penjualan dan Operasi, isian engine di sheet Asumsi, baris engine untuk rangka tiga laporan, dan cek engine.
Tidak menyebut lapis khusus. Jasa pendukung dan garansi disusun sejak OPS-32 (blok kosong tidak tampil). Pembelian valuta asing dan bea masuk (HARGA_USD, L1.1.KURS, BEA_PCT) disusun sejak OPS-35. Biaya proses dikapitalisasi dan susut penanganan disusun sejak PRD-13. Blok yang belum disusun: penjualan ke engine lain,
varians biaya gudang dan pembanding GL.
Rumus jumlah laporan tetap menyebut blok itu, sehingga pembangkit berhenti dan menyebut barisnya bila paket menghidupkannya.
"""
from susunan_umum import A, C, B, R, SW
E = 'L2.E1.'

# ---------- baris engine untuk rangka tiga laporan (susunan_umum.rangka dan susunan_umum_tambah.lengkapi)
PENDAPATAN = [('PDPT', 'JUMLAH_c(L2.E1.PDPT_NETO[p,c])', 'Penjualan', 'p'), ('JASA', 'JUMLAH_v(L2.E1.PDPT_JASA[v])', 'Pendapatan jasa pendukung', ''),
              ('INTERNAL', 'L1.0.NOL - L2.E1.IF_PDPT_INTERNAL', 'Penjualan ke engine lain', '')]
BEBAN_POKOK = [('HPP', 'L2.E1.HPP_BARANG[p]', 'Beban pokok barang terjual', 'p'), ('LAYAN', 'L2.E1.BIAYA_LAYAN[p]', 'Biaya gudang dan layan', 'p'),
               ('IDLE', 'L2.E1.IDLE', 'Kapasitas menganggur', ''), ('RUSAK', 'JUMLAH_p(L2.E1.RUSAK_RETUR[p])', 'Barang rusak dari retur', ''),
               ('SUSUT', 'JUMLAH_p(L2.E1.SUSUT_RP[p])', 'Susut dan selisih persediaan', ''), ('AFKIR', 'JUMLAH_p(L2.E1.AFKIR[p])', 'Penghapusan persediaan', ''),
               ('NRV', 'L2.E1.PENYISIHAN_BEBAN', 'Penurunan nilai persediaan', ''), ('TOLAK', 'JUMLAH_r(L2.E1.KLAIM_DITOLAK[r])', 'Klaim dan rabat ditolak prinsipal', ''),
               ('INSENTIF', 'L1.0.NOL - JUMLAH_p(L2.E1.INSENTIF_RP[p])', 'Insentif prinsipal', ''), ('KLAIM_RUSAK', 'L1.0.NOL - JUMLAH_p(L2.E1.KLAIM_BARANG[p])', 'Klaim barang rusak ke prinsipal', ''),
               ('HPP_JASA', 'JUMLAH_v(L2.E1.HPP_JASA[v])', 'Beban pokok jasa pendukung', ''), ('VARIANS', 'L2.E1.VARIANS_GUDANG', 'Varians biaya gudang', ''),
               ('HPP_INTERNAL', 'L1.0.NOL - L2.E1.IF_PDPT_INTERNAL', 'Penjualan ke engine lain', '')]
PERSEDIAAN = [('N_DAGANG', 'JUMLAH_p(L2.E1.SALDO_DAGANG[p])', 'Persediaan barang dagang'), ('N_NRV', 'L1.0.NOL - JUMLAH_p(L2.E1.PENYISIHAN_SALDO[p])', 'Penyisihan penurunan nilai persediaan')]
BEBAN_JUAL_LAIN = [('KIRIM_ARMADA', 'JUMLAH_c(L2.E1.BIAYA_KIRIM[c])', 'Pengiriman armada dan jasa angkut'), ('SALURAN', 'JUMLAH_c(L2.E1.BIAYA_SALURAN[c])', 'Biaya saluran'),
                   ('JUAL_KHUSUS', 'JUMLAH_c(L2.E1.BEBAN_JUAL_LAIN[c])', 'Beban penjualan khusus'), ('GARANSI', 'JUMLAH_p(L2.E1.BEBAN_GARANSI[p])', 'Garansi dan servis')]
KEUANGAN_LAIN = [('BUNGA_STOK', 'L2.E1.BUNGA_PEMBIAYAAN', 'Bunga pembiayaan persediaan')]
ASET_LANCAR_LAIN = [('PRINSIPAL', 'JUMLAH_r(L2.E1.PIUTANG_PRINSIPAL[r])', 'Piutang klaim dan rabat prinsipal'), ('UM_PRINSIPAL', 'JUMLAH_r(L2.E1.UM_PRINSIPAL[r])', 'Uang muka kepada prinsipal')]
LIAB_LAIN = [('PEMBIAYAAN', 'L2.E1.SALDO_PEMBIAYAAN', 'Utang pembiayaan persediaan')]

BARIS = {
 C+'DAGANG': R('BULAT(ABS(L2.E1.SALDO_DAGANG[p] - L2.E1.STOK_UNIT[p] * L2.E1.HPP_UNIT[p]))', 'Cek persediaan barang dagang', 'p', tipe='CEK'),
 C+'KLAIM': R('BULAT(ABS(JUMLAH_r(L2.E1.KLAIM_TERHITUNG[r]) - JUMLAH_p(L2.E1.KLAIM_PRINSIPAL_P[p])))', 'Cek klaim habis dibagi ke prinsipal', tipe='CEK'),
 C+'OVH': R('BULAT(ABS(JUMLAH_g(L2.E1.POOL_NILAI[g]) + L2.E1.POOL_GERAK_TOTAL - JUMLAH_p(L2.E1.OVH_PRODUK[p]) - L2.E1.IDLE))', 'Cek alokasi biaya gudang', tipe='CEK'),
 C+'UPAH': R('BULAT(ABS(JUMLAH_p(L2.E1.UPAH_PRODUK[p]) - L1.9.BIAYA_SDM[k=LANGSUNG]))', 'Cek upah layan langsung', tipe='CEK'),
 C+'JAM': R('BULAT(MAKS(L2.E1.JAM_MESIN[s] - L2.E1.JAM_TERSEDIA[s], L1.0.NOL))', 'Jam alat di atas kapasitas', 's', tipe='CEK', satuan='jam'),
 C+'JAM_ORANG': R('BULAT(MAKS(L2.E1.JAM_ORANG[s] - L2.E1.JAM_ORANG_TERSEDIA[s], L1.0.NOL))', 'Jam orang di atas yang tersedia', 's', tipe='CEK', satuan='jam'),
 C+'UNIT': R('BULAT(MAKS(JUMLAH_p(L2.E1.UNIT_AKTIVITAS[p,s]) - L2.E1.KAP_BULAN[s], L1.0.NOL))', 'Unit ditangani di atas kapasitas', 's', tipe='CEK', satuan='unit'),
 C+'RUANG': R('BULAT(MAKS(JUMLAH_p(L2.E1.RUANG_PAKAI[p]) - L2.E1.KAP_RUANG, L1.0.NOL))', 'Ruang simpan di atas kapasitas', tipe='CEK', satuan='ruang'),
}
POOL_DASAR = 'LISTRIK AIR PEML_ALAT PEML_BANG KEAMANAN MUTU ASURANSI_STOK'.split()
POOL_GERAK = ['LISTRIK', 'AIR', 'PEML_ALAT']                      # pool bertarif (tambal_gerak.py)
TARIF_POOL = [E + 'POOL_' + x + '_TARIF' for x in POOL_GERAK]

BLOK = {
 'Asumsi': [
  ('PENJUALAN', [E+'VOL_PESAN', E+'PEMENUHAN', E+'HARGA', E+'DISKON_PCT', E+'PROMO_PCT', E+'RETUR_PCT', E+'LAYAK_PCT', E+'KOMISI_SALURAN_PCT', E+'BEBAN_JUAL_LAIN',
                 E+'VOL_JASA', E+'TARIF_JASA', E+'BIAYA_JASA_UNIT', E+'GARANSI_PCT']),
  ('PENGIRIMAN', [E+'UKURAN_DROP', E+'PORSI_SENDIRI', E+'DROP_TRIP', E+'KAP_MUAT', E+'KM_TRIP', E+'LITER_KM', E+'HARGA_BBM', E+'PERAWATAN_KM', E+'TOL_TRIP', E+'TARIF_ANGKUT']),
  ('KAPASITAS GUDANG DAN TOKO', [E+'LINI', E+'SHIFT', E+'JAM_SHIFT', E+'HENTI_PCT', E+'KAP_JAM', E+'ORANG_PER_LINI', E+'HC_HARIAN', E+'BOBOT_MASUK', E+'BOBOT_KELUAR', E+'BOBOT_RETUR',
                                 E+'JAM_MESIN_UNIT', E+'JAM_ORANG_UNIT', E+'RUANG_UNIT', E+'KAP_RUANG', E+'KAP_NORMAL', E+'LUAS_PRODUK']),
  ('PEMBELIAN DAN STOK', [E+'LEAD_TIME', E+'SIKLUS_PESAN', E+'PENGAMAN', E+'SUSUT_PCT', E+'HAPUS_PCT', E+'SELISIH_TERIMA_PCT', E+'HARGA_LOKAL', E+'HARGA_USD', 'L1.1.KURS', E+'BEA_PCT',
                          E+'ONGKOS_MASUK', E+'BIAYA_MASUK_UNIT', E+'BIAYA_PROSES_UNIT', E+'SUSUT_PROSES_PCT', E+'USANG_PCT', E+'NRV_POTONG_PCT', E+'PORSI_DIBIAYAI', E+'BUNGA_STOK_PCT']),
  ('PRINSIPAL', [E+'PORSI_PRINSIPAL', E+'RABAT_BELI_PCT', E+'PP_UNIT', E+'INSENTIF_UNIT', E+'KLAIM_RUSAK_PCT', E+'TOLAK_PCT', E+'HARI_TAGIH_KLAIM', E+'UM_PRINSIPAL']),
  ('BIAYA GUDANG, BAGIAN DASAR PER BULAN', [E + 'POOL_' + x + '_DASAR' for x in POOL_DASAR] + [E+'POOL_VAR_PCT']),
  ('BIAYA GUDANG MENGIKUTI JAM ALAT', TARIF_POOL),
 ],
 'Penjualan': [
  ('KALENDER DAN INDEKS', ['L1.1.HARI_KAL', 'L1.1.HARI_KERJA', 'L1.1.IDX_INFL', 'L1.1.IDX_UPAH']),
  ('VOLUME', [E+'VOL_JUAL', E+'VOL_JUAL_BP', E+'VOL_JUAL_P', E+'UNIT_KANAL']),
  ('PENDAPATAN', [E+'PDPT_KOTOR', E+'DISKON', E+'PROMO', E+'RETUR', B(E+'PDPT_NETO', tebal=1)]),
  ('UNIT RETUR', [E+'UNIT_RETUR', E+'UNIT_RETUR_LAYAK', E+'UNIT_RETUR_RUSAK']),
  ('BIAYA SALURAN', [E+'BIAYA_SALURAN']),
  ('JASA PENDUKUNG', [E+'PDPT_JASA', E+'HPP_JASA']),
  ('GARANSI DAN SERVIS', [E+'BEBAN_GARANSI']),
  ('PENGIRIMAN', [E+'DROP', E+'TRIP', E+'KM', E+'BIAYA_BBM', E+'BIAYA_PERAWATAN', E+'BIAYA_TOL', E+'BIAYA_ANGKUT', B(E+'BIAYA_KIRIM', tebal=1)]),
 ],
 'Operasi': [
  ('RENCANA PEMBELIAN DAN STOK UNIT', [E+'STOK_TARGET', E+'UNIT_SUSUT', E+'UNIT_HAPUS', E+'KEBUTUHAN', E+'FAKTOR_TERIMA', B(E+'BELI_UNIT', tebal=1), E+'TERIMA_LAYAK', E+'UNIT_KLAIM_TERIMA',
                                       B(E+'STOK_UNIT', tebal=1)]),
  ('KEGIATAN DAN KAPASITAS', [E+'JAM_TERSEDIA', E+'KAP_BULAN', E+'UNIT_AKTIVITAS', E+'JAM_MESIN', E+'HC_AKTIVITAS', E+'JAM_ORANG_TERSEDIA', E+'JAM_ORANG', E+'UTILISASI', B(E+'UTIL_PENENTU', tebal=1),
                              E+'RUANG_PAKAI', E+'UTIL_RUANG', E+'JAM_MESIN_P', E+'JAM_ORANG_P']),
  ('NILAI PEMBELIAN DAN PENGURANGNYA', [E+'HARGA_BELI', B(E+'BELI_RP', tebal=1), E+'PROSES_KAP', E+'RABAT_BELI_RP', E+'KLAIM_TERIMA_RP', E+'PP_RP']),
  ('PERSEDIAAN BARANG DAGANG', [E+'HPP_UNIT', B(E+'HPP_BARANG', tebal=1), E+'RUSAK_RETUR', E+'SUSUT_RP', E+'AFKIR', B(E+'SALDO_DAGANG', tebal=1), E+'PENYISIHAN_SALDO', E+'PENYISIHAN_BEBAN']),
  ('KLAIM DAN PIUTANG PRINSIPAL', [E+'INSENTIF_RP', E+'KLAIM_BARANG', E+'KLAIM_PRINSIPAL_P', E+'KLAIM_TERHITUNG', E+'KLAIM_DITOLAK', B(E+'PIUTANG_PRINSIPAL', tebal=1)]),
  ('PEMBIAYAAN PERSEDIAAN', [E+'SALDO_PEMBIAYAAN', E+'BUNGA_PEMBIAYAAN']),
  ('UPAH LAYAN LANGSUNG', [E+'UPAH_VARIABEL', E+'UPAH_PRODUK']),
  ('BIAYA GUDANG', [E+'POOL_NILAI'] + [E + 'POOL_' + x + '_GERAK' for x in POOL_GERAK] + [B(E+'POOL_GERAK_TOTAL', tebal=1), E+'POOL_TUNAI', E+'POOL_VAR', E+'POOL_TETAP', E+'FAKTOR_SERAP',
                     E+'TETAP_DISERAP', E+'IDLE', E+'ALOKASI', E+'OVH_GERAK', B(E+'OVH_PRODUK', tebal=1), B(E+'BIAYA_LAYAN', tebal=1)]),
 ],
}
SISIP = [
 ('Asumsi', 'SDM', 'L1.9.TARIF_JAM_HARIAN', [E+'TARIF_BORONG']),
 ('Asumsi', 'SALDO AWAL', 'AWAL:L1.14.CKPN_SALDO', SW(E+'STOK_UNIT', E+'SALDO_DAGANG', E+'PENYISIHAN_SALDO', E+'PIUTANG_PRINSIPAL', E+'UM_PRINSIPAL')),
 ('Asumsi', 'SALDO AWAL', 'AWAL:L1.12.AKRUAL', SW(E+'SALDO_PEMBIAYAAN')),
 ('Unit Economics', 'BIAYA VARIABEL DAN TITIK IMPAS', '^', [E+'OVH_VAR_PRODUK', E+'HPP_VAR']),
 ('Cek', 'BATAS OPERASI', '^', [C + x for x in 'JAM JAM_ORANG UNIT RUANG'.split()]),
 ('Cek', 'HITUNGAN', '^', [C + x for x in 'DAGANG KLAIM OVH UPAH'.split()]),
]
URUT_SHEET = ['Asumsi', 'Penjualan', 'Operasi', 'SDM dan Beban', 'Aset dan Utang', 'MK dan Pajak', 'Laba Rugi', 'Neraca', 'Arus Kas', 'Unit Economics', 'Cek']
URUT_BLOK = {'Asumsi': ['SKENARIO', 'PENJUALAN', 'PENGIRIMAN', 'KALENDER DAN INDEKS', 'KAPASITAS GUDANG DAN TOKO', 'PEMBELIAN DAN STOK', 'PRINSIPAL', 'BIAYA GUDANG, BAGIAN DASAR PER BULAN',
                        'BIAYA GUDANG MENGIKUTI JAM ALAT', 'SDM', 'BEBAN JUAL DAN UMUM', 'ASET TETAP DAN SEWA', 'PENDANAAN', 'MODAL KERJA', 'PAJAK', 'SALDO AWAL']}

SATUKAN = {E+'PORSI_BERSAMA': 1}                                  # paket satu engine: seluruh biaya bersama milik engine ini
LEBUR = {E+'HARGA_NETO', E+'DRIVER_PRODUK', E+'HARGA_BP', E+'UPAH_VAR_PRODUK', E+'MARGIN_UNIT', E+'MARGIN_PCT', E+'PENENTU', E+'KIRIM_UNIT', E+'MUATAN_TRIP', E+'TITIK_PESAN',
         E+'PO_TERBUKA', E+'HARI_STOK', E+'BIAYA_LAYAN_UNIT', E+'KONTRIBUSI_UNIT', E+'PDPT_HILANG'} | {E + 'POOL_' + x for x in POOL_GERAK}
HIDUP = set(TARIF_POOL)
BULANAN = {E+'VOL_PESAN', E+'HARGA', E+'HARGA_LOKAL', E+'PP_UNIT', E+'UM_PRINSIPAL', E+'BEBAN_JUAL_LAIN', E+'HARGA_USD', 'L1.1.KURS'}
JUDUL = {'Penjualan': 'PENJUALAN DAN PENGIRIMAN', 'Operasi': 'PEMBELIAN, PERSEDIAAN, DAN BIAYA GUDANG'}
FORMAT = {E+'JAM_MESIN_UNIT': '0.0000', E+'JAM_ORANG_UNIT': '0.0000', E+'HPP_UNIT': '#,##0.00', E+'HARGA_BELI': '#,##0.00', E+'JAM_SHIFT': '0', E+'SHIFT': '0', E+'LINI': '0',
          E+'LITER_KM': '0.0000', E+'RUANG_UNIT': '0.0000', E+'TRIP': '#,##0.00', E+'DROP': '#,##0.00', E+'KM': '#,##0.00', E+'RUANG_PAKAI': '#,##0.00',
          E+'ORANG_PER_LINI': '0.0', E+'HC_AKTIVITAS': '0.0'}
TOTAL = {E+'UTIL_PENENTU': '', E+'UTIL_RUANG': '', E+'STOK_UNIT': 'akhir', E+'STOK_TARGET': '', E+'RUANG_PAKAI': '', E+'HC_AKTIVITAS': '', E+'JAM_TERSEDIA': 'jumlah', E+'KAP_BULAN': 'jumlah',
         E+'HARGA_LOKAL': '', E+'PP_UNIT': '', E+'UM_PRINSIPAL': 'akhir', E+'HARGA': '', E+'HARGA_USD': '', 'L1.1.KURS': ''}
LABEL = {
 E+'POOL_LISTRIK_TARIF': 'Listrik gudang dan toko per jam alat', E+'POOL_AIR_TARIF': 'Air dan utilitas gudang per jam alat', E+'POOL_PEML_ALAT_TARIF': 'Pemeliharaan alat angkut dan rak per jam alat',
 E+'POOL_NILAI': 'Nilai pool, bagian dasar', E+'POOL_GERAK_TOTAL': 'Jumlah biaya gudang mengikuti jam alat', E+'OVH_GERAK': 'Biaya gudang mengikuti jam alat per produk',
 E+'POOL_LISTRIK_GERAK': 'Listrik gudang dan toko, mengikuti jam alat', E+'POOL_AIR_GERAK': 'Air dan utilitas gudang, mengikuti jam alat', E+'POOL_PEML_ALAT_GERAK': 'Pemeliharaan alat angkut dan rak, mengikuti jam alat',
 E+'HARGA_LOKAL': 'Harga beli barang dagang', E+'UM_PRINSIPAL': 'Uang muka kepada prinsipal, saldo akhir bulan', E+'VOL_JUAL_BP': 'Volume penjualan',
 'AWAL:'+E+'STOK_UNIT': 'Stok barang dagang', 'AWAL:'+E+'UM_PRINSIPAL': 'Uang muka kepada prinsipal',
}
