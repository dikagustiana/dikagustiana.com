"""Susunan workbook, bagian ENGINE E8 (jasa berbasis orang dan penugasan): untuk paket yang memakai E8 sebagai satu-satunya engine.

Isi: sheet Penjualan (tenaga dan jam tersedia, volume, pendapatan, aset dan liabilitas kontrak) dan Operasi (jam dibutuhkan dan
utilisasi, peralatan, bahan habis pakai, biaya langsung, aset pengembangan, upah langsung, pool biaya layanan, beban pokok),
isian engine di sheet Asumsi, baris engine untuk rangka tiga laporan, dan cek engine. Tidak menyebut lapis khusus.
Blok yang belum disusun: penjualan ke engine lain (porsi internal), harga bahan valuta asing, varians biaya layanan dan semua
pembanding aktual (rekap tagihan, absensi, buku besar, kartu biaya). Cek rekonsiliasi (REKON) membandingkan baris laporan
dengan ekspor engine di registry, sehingga blok yang belum disusun tetapi dihidupkan paket kelihatan di sheet Cek; baris yang
belum ditempatkan menghentikan pembangkit dan disebut barisnya.
"""
from susunan_umum import A, C, B, R, SW
E = 'L2.E8.'

# ---------- baris engine untuk rangka tiga laporan (susunan_umum.rangka dan susunan_umum_tambah.lengkapi)
PENDAPATAN = [('PDPT', 'JUMLAH_c(L2.E8.PDPT_NETO[p,c])', 'Pendapatan jasa', 'p'), ('TAGIH_DINAS', 'JUMLAH_p(L2.E8.PDPT_TAGIH_DINAS[p])', 'Penagihan ulang biaya perjalanan', ''),
              ('INTERNAL', 'L1.0.NOL - L2.E8.IF_PDPT_INTERNAL', 'Penjualan ke engine lain', '')]
BEBAN_POKOK = [('HPP', 'L2.E8.HPP[p]', 'Beban pokok jasa', 'p'), ('IDLE', 'L2.E8.IDLE', 'Kapasitas menganggur', ''), ('BENCH', 'L2.E8.BENCH', 'Beban tenaga menganggur', ''),
               ('AMORT_KEMBANG', 'L2.E8.AMORT_PENGEMBANGAN', 'Amortisasi aset pengembangan', ''), ('VARIANS', 'L2.E8.VARIANS', 'Varians biaya layanan', ''),
               ('HPP_INTERNAL', 'L1.0.NOL - L2.E8.IF_PDPT_INTERNAL', 'Penjualan ke engine lain', '')]
PERSEDIAAN = [('N_BAHAN', 'JUMLAH_m(L2.E8.SALDO_BAHAN[m])', 'Persediaan bahan habis pakai')]
BEBAN_JUAL_LAIN = [('JUAL_KHUSUS', 'JUMLAH_c(L2.E8.BEBAN_JUAL_LAIN[c])', 'Beban penjualan khusus')]
ASET_LANCAR_LAIN = [('ASET_KONTRAK', 'JUMLAH_c(L2.E8.ASET_BELUM_TAGIH[c])', 'Aset kontrak, pekerjaan belum ditagih'), ('UM_DINAS', 'L2.E8.UM_DINAS', 'Uang muka dinas')]
LIAB_LAIN = [('PDPT_MUKA', 'JUMLAH_c(L2.E8.PDPT_MUKA[c])', 'Liabilitas kontrak, pendapatan diterima di muka')]
ASET_TETAP_LAIN = [('PENGEMBANGAN', 'L2.E8.SALDO_PENGEMBANGAN', 'Aset pengembangan')]
INVESTASI_LAIN = [('PENGEMBANGAN', 'L1.0.NOL - L2.E8.KAPITAL_PENGEMBANGAN', 'Biaya pengembangan dikapitalisasi')]
TAMBAH = dict(aset_lancar_lain=ASET_LANCAR_LAIN, liab_lain=LIAB_LAIN, aset_tetap_lain=ASET_TETAP_LAIN, investasi_lain=INVESTASI_LAIN)

BARIS = {
 # batas operasi
 C+'JAM': R('BULAT(MAKS(L2.E8.JAM_DIBUTUHKAN[r] - L2.E8.JAM_KAPASITAS[r], L1.0.NOL))', 'Jam orang dibutuhkan di atas kapasitas', 'r', tipe='CEK', satuan='jam'),
 C+'JAM_ALAT': R('BULAT(MAKS(L2.E8.JAM_ALAT[s] - L2.E8.JAM_ALAT_TERSEDIA[s], L1.0.NOL))', 'Jam alat dibutuhkan di atas tersedia', 's', tipe='CEK', satuan='jam'),
 C+'HC_PERAN': R('BULAT(ABS(JUMLAH_r(L2.E8.HC_PERAN[r]) - L1.9.HC[k=LANGSUNG]))', 'Orang langsung tidak habis terbagi ke peran', tipe='CEK', satuan='orang'),
 # hitungan
 C+'BAHAN': R('BULAT(ABS(L2.E8.SALDO_BAHAN[m] - L2.E8.STOK_UNIT[m] * L2.E8.HARGA_RATA[m]))', 'Cek persediaan bahan', 'm', tipe='CEK'),
 C+'JAM_LINI': R('BULAT(ABS(JUMLAH_p(L2.E8.JAM_ORANG_P[p]) - JUMLAH_r(L2.E8.JAM_DIBUTUHKAN[r])))', 'Cek jam orang lini = jam dibutuhkan peran', tipe='CEK', satuan='jam'),
 C+'OVH': R('BULAT(ABS(JUMLAH_g(L2.E8.POOL_NILAI[g]) + L2.E8.POOL_GERAK_TOTAL - JUMLAH_p(L2.E8.OVH_PRODUK[p]) - L2.E8.IDLE))', 'Cek alokasi pool biaya layanan', tipe='CEK'),
 C+'UPAH': R('BULAT(ABS(JUMLAH_p(L2.E8.UPAH_PRODUK[p]) + L2.E8.BENCH - L1.9.BIAYA_SDM[k=LANGSUNG]))', 'Cek upah langsung dan tenaga menganggur', tipe='CEK'),
 C+'REKON_PDPT': R('BULAT(ABS(L1.15.PENDAPATAN - JUMLAH_c(L2.E8.IF_PDPT_NETO[c]) - L2.E8.IF_PDPT_SAMPINGAN + L2.E8.IF_PDPT_INTERNAL))', 'Cek pendapatan laporan = ekspor engine', tipe='CEK'),
 C+'REKON_HPP': R('BULAT(ABS(L1.15.HPP - L2.E8.IF_HPP + L2.E8.IF_PDPT_INTERNAL))', 'Cek beban pokok laporan = ekspor engine', tipe='CEK'),
 C+'REKON_SEDIA': R('BULAT(ABS(L1.90.N_BAHAN - L2.E8.IF_SALDO_PERSEDIAAN))', 'Cek persediaan laporan = ekspor engine', tipe='CEK'),
 C+'REKON_ASET': R('BULAT(ABS(L1.90.N_ASET_KONTRAK + L1.90.N_UM_DINAS - L2.E8.IF_ASET_OPS_LAIN))', 'Cek aset operasi lain = ekspor engine', tipe='CEK'),
 C+'REKON_LIAB': R('BULAT(ABS(L1.90.N_PDPT_MUKA - L2.E8.IF_LIAB_OPS_LAIN))', 'Cek liabilitas operasi lain = ekspor engine', tipe='CEK'),
 C+'REKON_LAIN': R('BULAT(ABS(L2.E8.IF_PL_LAIN))', 'Cek laba rugi lain engine kosong', tipe='CEK'),
 C+'REKON_ASET_TETAP': R('BULAT(ABS(L1.90.N_PENGEMBANGAN - L2.E8.IF_ASET_TETAP_LAIN))', 'Cek aset pengembangan = ekspor engine', tipe='CEK'),
 C+'REKON_INVESTASI': R('BULAT(ABS(L1.90.K_PENGEMBANGAN + L2.E8.IF_CAPEX_LAIN - L2.E8.IF_PELEPASAN_LAIN))', 'Cek arus kas investasi engine = ekspor engine', tipe='CEK'),
}
POOL_DASAR = ['PEML_ALAT', 'KENDARAAN', 'LISENSI', 'UTIL_OPS', 'ASURANSI_OPS', 'PELATIHAN', 'PEML_FASILITAS']
POOL_GERAK = ['PEML_ALAT', 'KENDARAAN', 'UTIL_OPS']               # pool bertarif per jam alat atau jam orang
TARIF_POOL = [E + 'POOL_' + x + '_TARIF' for x in POOL_GERAK]

BLOK = {
 'Asumsi': [
  ('TENAGA LANGSUNG PER PERAN', [E+'PORSI_PERAN', E+'HC_HARIAN_R', E+'JAM_SHIFT', E+'HARI_ABSEN', E+'JAM_LEMBUR']),
  ('PERALATAN', [E+'UNIT_ALAT', E+'JAM_OPERASI_ALAT', E+'HENTI_ALAT_PCT', E+'JAM_ALAT_UNIT']),
  ('PERMINTAAN, TARIF, DAN POTONGAN', [E+'PERMINTAAN', E+'TOLAK_UNIT', E+'VOL_TAK_TAGIH', E+'HARGA', E+'DISKON_PCT', E+'POTONGAN_SLA_PCT', E+'TAGIH_DINAS_PCT', E+'PORSI_INTERNAL',
                                       E+'BEBAN_JUAL_LAIN']),
  ('KONTRAK DAN PENAGIHAN', [E+'HARI_BELUM_TAGIH', E+'UM_KONTRAK_TERIMA']),
  ('JAM ORANG PER UNIT', [E+'JAM_UNIT', E+'ULANG_PCT', E+'QC_PCT', E+'TUNGGU_PCT']),
  ('BAHAN HABIS PAKAI', [E+'RESEP', E+'SELISIH_PAKAI', E+'HARGA_LOKAL', E+'HARGA_USD', E+'DIO_BAHAN']),
  ('PERJALANAN DINAS, SUBKONTRAKTOR, DAN BIAYA LAIN', [E+'DINAS_UNIT', E+'TARIF_DINAS', E+'HARI_UM_DINAS', E+'SUBKON_UNIT', E+'BIAYA_LAIN']),
  ('ASET PENGEMBANGAN', [E+'PORSI_KAPITAL', E+'MASA_AMORT_PENGEMBANGAN', E+'SISA_MASA_PENGEMBANGAN']),
  ('POOL BIAYA LAYANAN, BAGIAN DASAR PER BULAN', [E + 'POOL_' + x + '_DASAR' for x in POOL_DASAR] + [E+'POOL_VAR_PCT', E+'KAP_NORMAL', E+'LUAS_JASA']),
  ('POOL BIAYA LAYANAN MENGIKUTI KEGIATAN', TARIF_POOL),
 ],
 'Penjualan': [
  ('KALENDER DAN INDEKS', ['L1.1.HARI_KAL', 'L1.1.HARI_KERJA', 'L1.1.IDX_INFL', 'L1.1.IDX_UPAH']),
  ('TENAGA DAN JAM TERSEDIA', [E+'HC_PERAN', E+'JAM_TERSEDIA', B(E+'JAM_KAPASITAS', tebal=1), E+'JAM_HARIAN']),
  ('VOLUME', [E+'VOL_JUAL', B(E+'VOL_JUAL_BP', tebal=1), E+'VOL_JUAL_P', E+'VOL_BOCOR_P', B(E+'VOL_KERJA_P', tebal=1)]),
  ('PENDAPATAN', [E+'HARGA_BP', E+'PDPT_KOTOR', E+'DISKON', E+'POTONGAN_SLA', B(E+'PDPT_NETO', tebal=1), E+'PDPT_TAGIH_DINAS']),
  ('ASET DAN LIABILITAS KONTRAK', [B(E+'ASET_BELUM_TAGIH', tebal=1), E+'DIAKUI_DARI_MUKA', B(E+'PDPT_MUKA', tebal=1), B(E+'TAGIHAN', tebal=1)]),
 ],
 'Operasi': [
  ('JAM DIBUTUHKAN DAN UTILISASI', [E+'JAM_TERTAGIH', E+'JAM_BOCOR', E+'JAM_ULANG', E+'JAM_QC', E+'JAM_TUNGGU', E+'JAM_NONTAGIH', B(E+'JAM_DIBUTUHKAN', tebal=1), E+'JAM_BENCH',
                                    E+'UTIL_TAGIH', E+'UTIL_TOTAL', B(E+'UTIL_PENENTU', tebal=1), E+'HC_BUTUH_R', E+'JAM_ORANG_P', B(E+'TERSERAP_PCT', tebal=1)]),
  ('PERALATAN', [E+'JAM_ALAT_TERSEDIA', E+'JAM_ALAT', E+'JAM_ALAT_P', E+'UTIL_ALAT']),
  ('PEMAKAIAN DAN MUTASI BAHAN', [E+'PAKAI', B(E+'PAKAI_M', tebal=1), E+'HARGA_BAHAN', E+'STOK_TARGET', E+'BELI_UNIT', B(E+'STOK_UNIT', tebal=1), B(E+'BELI_RP', tebal=1), E+'HARGA_RATA',
                                  E+'PAKAI_RP', B(E+'SALDO_BAHAN', tebal=1), E+'BIAYA_BAHAN']),
  ('PERJALANAN DINAS, SUBKONTRAKTOR, DAN BIAYA LAIN', [E+'BIAYA_DINAS', B(E+'UM_DINAS', tebal=1), E+'BIAYA_SUBKON']),
  ('ASET PENGEMBANGAN', [E+'KAPITAL_SDM_TL', E+'KAPITAL_STAF', E+'KAPITAL_PENGEMBANGAN', E+'PENGEMBANGAN_AWAL_LEPAS', E+'PENGEMBANGAN_AWAL_SISA', E+'AMORT_PENGEMBANGAN', B(E+'SALDO_PENGEMBANGAN', tebal=1)]),
  ('UPAH LANGSUNG', [E+'UPAH_VARIABEL', E+'TERSERAP_UPAH', E+'BENCH', E+'UPAH_PRODUK']),
  ('POOL BIAYA LAYANAN', [E+'POOL_NILAI'] + [E + 'POOL_' + x + '_GERAK' for x in POOL_GERAK] + [B(E+'POOL_GERAK_TOTAL', tebal=1), E+'POOL_TUNAI', E+'POOL_VAR', E+'POOL_TETAP',
                          E+'FAKTOR_SERAP', E+'TETAP_DISERAP', E+'IDLE', E+'DRIVER_PRODUK', E+'ALOKASI', E+'OVH_GERAK', B(E+'OVH_PRODUK', tebal=1)]),
  ('BEBAN POKOK', [E+'BIAYA_LAYANAN', B(E+'HPP', tebal=1), E+'VARIANS']),
 ],
}
SISIP = [
 ('Asumsi', 'SALDO AWAL', 'AWAL:L1.14.CKPN_SALDO', SW(E+'ASET_BELUM_TAGIH', E+'STOK_UNIT', E+'SALDO_BAHAN', E+'UM_DINAS', E+'SALDO_PENGEMBANGAN')),
 ('Asumsi', 'SALDO AWAL', 'AWAL:L1.12.AKRUAL', SW(E+'PDPT_MUKA')),
 ('Unit Economics', 'BIAYA VARIABEL DAN TITIK IMPAS', '^', [E+'UPAH_VAR_PRODUK', E+'OVH_VAR_PRODUK', E+'HPP_VAR']),
 ('Cek', 'BATAS OPERASI', '^', [C + x for x in 'JAM JAM_ALAT HC_PERAN'.split()]),
 ('Cek', 'HITUNGAN', '^', [C + x for x in 'BAHAN JAM_LINI OVH UPAH REKON_PDPT REKON_HPP REKON_SEDIA REKON_ASET REKON_LIAB REKON_LAIN REKON_ASET_TETAP REKON_INVESTASI'.split()]),
]
SISIP_BLOK = [
 ('Unit Economics', '^', ('PER UNIT DITAGIH', [E+'HARGA_NETO', E+'BIAYA_UNIT', E+'UPAH_UNIT', B(E+'MARGIN_UNIT', tebal=1), E+'MARGIN_PCT', E+'MARKUP_TENAGA', E+'RASIO_BIAYA_SDM'])),
]
URUT_SHEET = ['Asumsi', 'Penjualan', 'Operasi', 'SDM dan Beban', 'Aset dan Utang', 'MK dan Pajak', 'Laba Rugi', 'Neraca', 'Arus Kas', 'Unit Economics', 'Cek']
URUT_BLOK = {'Asumsi': ['SKENARIO', 'KALENDER DAN INDEKS', 'TENAGA LANGSUNG PER PERAN', 'PERALATAN', 'PERMINTAAN, TARIF, DAN POTONGAN', 'KONTRAK DAN PENAGIHAN', 'JAM ORANG PER UNIT',
                        'BAHAN HABIS PAKAI', 'PERJALANAN DINAS, SUBKONTRAKTOR, DAN BIAYA LAIN', 'ASET PENGEMBANGAN', 'POOL BIAYA LAYANAN, BAGIAN DASAR PER BULAN',
                        'POOL BIAYA LAYANAN MENGIKUTI KEGIATAN', 'SDM', 'BEBAN JUAL DAN UMUM', 'ASET TETAP DAN SEWA', 'PENDANAAN', 'MODAL KERJA', 'PAJAK', 'SALDO AWAL']}

SATUKAN = {E+'PORSI_BERSAMA': 1}                                  # paket satu engine: seluruh biaya bersama milik engine ini
LEBUR = {E + 'POOL_' + x for x in POOL_GERAK}
HIDUP = set(TARIF_POOL)
BULANAN = {E+'VOL_TAK_TAGIH', E+'BEBAN_JUAL_LAIN', E+'UM_KONTRAK_TERIMA', E+'HARGA_LOKAL', E+'BIAYA_LAIN', E+'PORSI_KAPITAL', E+'PERMINTAAN', E+'TOLAK_UNIT'} | set(TARIF_POOL)
JUDUL = {'Penjualan': 'TENAGA, VOLUME, DAN PENDAPATAN JASA', 'Operasi': 'JAM, BIAYA LAYANAN, DAN BEBAN POKOK'}
_d2 = '#,##0.00'
FORMAT = {E+'HC_PERAN': '#,##0.0', E+'HC_BUTUH_R': '#,##0.0', E+'JAM_TERSEDIA': '#,##0.0', E+'JAM_KAPASITAS': '#,##0.0', E+'JAM_HARIAN': '#,##0.0', E+'VOL_JUAL': '#,##0.0',
          E+'VOL_JUAL_BP': '#,##0.0', E+'VOL_JUAL_P': '#,##0.0', E+'VOL_BOCOR_P': '#,##0.0', E+'VOL_KERJA_P': '#,##0.0', E+'JAM_TERTAGIH': '#,##0.0', E+'JAM_BOCOR': '#,##0.0',
          E+'JAM_ULANG': '#,##0.0', E+'JAM_QC': '#,##0.0', E+'JAM_TUNGGU': '#,##0.0', E+'JAM_NONTAGIH': '#,##0.0', E+'JAM_DIBUTUHKAN': '#,##0.0', E+'JAM_BENCH': '#,##0.0',
          E+'JAM_ORANG_P': '#,##0.0', E+'JAM_ALAT_TERSEDIA': '#,##0.0', E+'JAM_ALAT': '#,##0.0', E+'JAM_ALAT_P': '#,##0.0', E+'PAKAI': _d2, E+'PAKAI_M': _d2, E+'STOK_TARGET': _d2,
          E+'BELI_UNIT': _d2, E+'STOK_UNIT': _d2, E+'HARGA_RATA': _d2, E+'HARGA_BAHAN': _d2, E+'FAKTOR_SERAP': '0.0000', E+'DRIVER_PRODUK': '#,##0.0', E+'HARGA_NETO': '#,##0',
          E+'BIAYA_UNIT': '#,##0', E+'UPAH_UNIT': '#,##0', E+'MARGIN_UNIT': '#,##0', E+'JAM_SHIFT': '0.0', E+'HC_HARIAN_R': '0.0', E+'MASA_AMORT_PENGEMBANGAN': '0', E+'SISA_MASA_PENGEMBANGAN': '0'}
_jumlah = 'HC_HARIAN_R JAM_TERSEDIA JAM_KAPASITAS JAM_HARIAN VOL_JUAL VOL_JUAL_BP VOL_JUAL_P VOL_BOCOR_P VOL_KERJA_P JAM_TERTAGIH JAM_BOCOR JAM_ULANG JAM_QC JAM_TUNGGU JAM_NONTAGIH ' \
          'JAM_DIBUTUHKAN JAM_BENCH JAM_ORANG_P JAM_ALAT_TERSEDIA JAM_ALAT JAM_ALAT_P PAKAI PAKAI_M BELI_UNIT'.split()
_rumus = 'UTIL_TAGIH UTIL_TOTAL UTIL_ALAT TERSERAP_PCT HARGA_NETO BIAYA_UNIT UPAH_UNIT MARGIN_UNIT MARGIN_PCT MARKUP_TENAGA RASIO_BIAYA_SDM'.split()
_kosong = 'HC_PERAN HC_BUTUH_R UTIL_PENENTU HARGA_BP HARGA_BAHAN HARGA_RATA STOK_TARGET FAKTOR_SERAP DRIVER_PRODUK HARGA_LOKAL PORSI_KAPITAL'.split()
TOTAL = dict({E + x: 'jumlah' for x in _jumlah}, **{E + x: 'rumus' for x in _rumus}, **{E + x: '' for x in _kosong})
TOTAL.update({E+'STOK_UNIT': 'akhir', E+'PENGEMBANGAN_AWAL_LEPAS': 'jumlah', E+'PENGEMBANGAN_AWAL_SISA': 'akhir', C+'JAM': 'jumlah', C+'JAM_ALAT': 'jumlah', C+'HC_PERAN': ''})
LABEL = {
 E+'POOL_PEML_ALAT_TARIF': 'Pemeliharaan dan kalibrasi peralatan per jam alat', E+'POOL_KENDARAAN_TARIF': 'Kendaraan operasional per jam orang',
 E+'POOL_UTIL_OPS_TARIF': 'Utilitas operasi per jam alat', E+'POOL_NILAI': 'Nilai pool, bagian dasar', E+'POOL_GERAK_TOTAL': 'Jumlah pool mengikuti kegiatan',
 E+'OVH_GERAK': 'Pool mengikuti kegiatan per lini jasa', E+'POOL_PEML_ALAT_GERAK': 'Pemeliharaan dan kalibrasi peralatan, mengikuti jam alat',
 E+'POOL_KENDARAAN_GERAK': 'Kendaraan operasional, mengikuti jam orang', E+'POOL_UTIL_OPS_GERAK': 'Utilitas operasi, mengikuti jam alat',
 E+'HARGA_LOKAL': 'Harga beli bahan', E+'DRIVER_PRODUK': 'Basis alokasi per lini jasa',
 E+'UM_KONTRAK_TERIMA': 'Uang muka kontrak diterima', E+'PORSI_KAPITAL': 'Porsi biaya SDM tidak langsung dan staf dikapitalisasi',
 'AWAL:'+E+'STOK_UNIT': 'Stok bahan habis pakai', 'AWAL:'+E+'ASET_BELUM_TAGIH': 'Aset kontrak, pekerjaan belum ditagih', 'AWAL:'+E+'PDPT_MUKA': 'Liabilitas kontrak',
 'AWAL:'+E+'SALDO_PENGEMBANGAN': 'Aset pengembangan',
}
