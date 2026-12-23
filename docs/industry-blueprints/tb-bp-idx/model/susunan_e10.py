"""Susunan workbook, bagian ENGINE E10 (pelanggan berlangganan, platform, dan perangkat): untuk paket yang memakai E10 sebagai satu-satunya
engine, dan lewat susunan_multi.spek(E10) untuk paket multi-engine.

Isi: sheet Penjualan (pelanggan, harga dan pemakaian berjenjang, pendapatan berulang, lisensi dan pemeliharaan, perangkat bundel dan aktivasi,
prabayar dan belum ditagih, pungutan regulator, metrik pendapatan berulang, komisi) dan Operasi (kapasitas jaringan, perangkat: persediaan bundel
dan perangkat dipasang, tenaga teknologi dan perangkat lunak, biaya per pemakaian, dukungan dan pasokan, pool biaya platform, garansi dan kontrak
merugi, beban pokok), isian engine di sheet Asumsi, baris engine untuk rangka tiga laporan, dan cek engine. Tidak menyebut lapis khusus.
Disusun pertama kali untuk paket OPS-69 (E5+E10); belum ada paket percontohan satu engine dan belum ada kunci hitung tangan untuk engine ini.
Blok yang belum disusun: semua pembanding aktual (pelanggan dan pendapatan menurut sistem billing, saldo diterima di muka, persediaan, amortisasi,
dan aset komisi menurut buku besar, susut menurut meter, beban pokok menurut buku besar dan kartu biaya) beserta varians terhadap GL; segmen
penentu (teks). Cek rekonsiliasi (REKON) membandingkan baris laporan dengan ekspor engine di registry, sehingga blok yang belum disusun tetapi
dihidupkan paket kelihatan di sheet Cek; baris yang belum ditempatkan menghentikan pembangkit dan disebut barisnya.
Pakai di paket satu engine (pola susunan_e8):
  rangka = UT.lengkapi(*U.rangka(E10.PENDAPATAN, E10.BEBAN_POKOK, E10.PERSEDIAAN, E10.BEBAN_JUAL_LAIN), **E10.TAMBAH); U.gabung(U, rangka, UT, E10, KHUSUS)
Pakai di paket multi-engine: MM.gabung(U, [..., (E10, 'Nama', MM.spek(E10))], KHUSUS, UT=UT) (baris INTERNAL/HPP_INTERNAL dibuang otomatis).
"""
from susunan_umum import A, C, B, R, SW
E = 'L2.E10.'

# ---------- baris engine untuk rangka tiga laporan (susunan_umum.rangka dan susunan_umum_tambah.lengkapi)
PENDAPATAN = [('PDPT', 'JUMLAH_c(L2.E10.PDPT_NETO[o,c])', 'Pendapatan langganan dan layanan', 'o'),
              ('INTERNAL', 'L1.0.NOL - L2.E10.IF_PDPT_INTERNAL', 'Penjualan ke engine lain', '')]
BEBAN_POKOK = [('HPP', 'L2.E10.HPP_O[o]', 'Beban pokok layanan per plan', 'o'), ('HPP_PERANGKAT', 'L2.E10.HPP_PERANGKAT[v]', 'Beban pokok perangkat bundel', 'v'),
               ('PENY_PERANGKAT', 'L2.E10.PENY_PERANGKAT[v]', 'Penyusutan perangkat di lokasi pelanggan', 'v'),
               ('AMORT_PL', 'L2.E10.AMORT_PL', 'Amortisasi perangkat lunak', ''), ('PASOKAN', 'L2.E10.BIAYA_PASOKAN', 'Biaya pasokan', ''),
               ('IDLE', 'L2.E10.IDLE', 'Kapasitas menganggur', ''), ('RUGI_KONTRAK', 'L2.E10.BEBAN_RUGI_KONTRAK', 'Provisi kontrak merugi', ''),
               ('VARIANS', 'L2.E10.VARIANS', 'Varians beban pokok terhadap GL', ''),
               ('HPP_INTERNAL', 'L1.0.NOL - L2.E10.IF_PDPT_INTERNAL', 'Penjualan ke engine lain', '')]
PERSEDIAAN = [('N_PERANGKAT', 'JUMLAH_v(L2.E10.SALDO_PERANGKAT[v])', 'Persediaan perangkat bundel')]
BEBAN_JUAL_LAIN = [('AMORT_KOMISI', 'JUMLAH_o(JUMLAH_c(L2.E10.AMORT_KOMISI[o,c]))', 'Amortisasi biaya memperoleh kontrak'),
                   ('KOMISI_PERP', 'JUMLAH_o(JUMLAH_c(L2.E10.KOMISI_PERP[o,c]))', 'Komisi perpanjangan')]
ASET_LANCAR_LAIN = [('ASET_BELUM_TAGIH', 'JUMLAH_o(JUMLAH_c(L2.E10.ASET_BELUM_TAGIH[o,c]))', 'Aset kontrak, pemakaian belum ditagih'),
                    ('ASET_BUNDEL', 'JUMLAH_o(JUMLAH_c(L2.E10.ASET_BUNDEL[o,c]))', 'Aset kontrak, perangkat bundel'),
                    ('ASET_KOMISI', 'JUMLAH_o(JUMLAH_c(L2.E10.ASET_KOMISI[o,c]))', 'Aset biaya memperoleh kontrak')]
LIAB_LAIN = [('MUKA_LANGGANAN', 'JUMLAH_o(JUMLAH_c(L2.E10.SALDO_MUKA[o,c]))', 'Liabilitas kontrak, langganan diterima di muka'),
             ('AKTIVASI', 'JUMLAH_o(JUMLAH_c(L2.E10.SALDO_AKTIVASI[o,c]))', 'Liabilitas kontrak, aktivasi ditangguhkan'),
             ('PUNGUTAN', 'L2.E10.SALDO_PUNGUTAN', 'Utang pungutan regulator'), ('GARANSI', 'L2.E10.SALDO_GARANSI', 'Provisi garansi'),
             ('RUGI_KONTRAK', 'L2.E10.PROVISI_RUGI', 'Provisi kontrak merugi')]
PL_LAIN = [('RD', 'L1.0.NOL - L2.E10.RD_TOTAL', 'Beban penelitian dan pengembangan')]
ASET_TETAP_LAIN = [('PL_DEV', 'L2.E10.ASET_PL_DEV', 'Perangkat lunak dalam pengembangan'), ('PL_SIAP', 'L2.E10.ASET_PL_SIAP', 'Perangkat lunak siap pakai'),
                   ('PERANGKAT_PASANG', 'JUMLAH_v(L2.E10.ASET_PERANGKAT[v])', 'Perangkat di lokasi pelanggan')]
INVESTASI_LAIN = [('KAPITAL_PL', 'L1.0.NOL - L2.E10.KAPITAL_TOTAL', 'Pengembangan perangkat lunak dikapitalisasi'),
                  ('PERANGKAT_PASANG', 'L1.0.NOL - JUMLAH_v(L2.E10.CAPEX_PERANGKAT[v])', 'Pengadaan perangkat di lokasi pelanggan')]
TAMBAH = dict(aset_lancar_lain=ASET_LANCAR_LAIN, liab_lain=LIAB_LAIN, pl_lain=PL_LAIN, aset_tetap_lain=ASET_TETAP_LAIN, investasi_lain=INVESTASI_LAIN)

BARIS = {
 # batas operasi
 C+'KAP_JARINGAN': R('BULAT(MAKS(L2.E10.BEBAN_JARINGAN[w] - L2.E10.KAP_JARINGAN[w], L1.0.NOL))', 'Beban jaringan di atas kapasitas segmen', 'w', tipe='CEK', satuan='satuan kapasitas'),
 C+'KAPITAL': R('BULAT(MAKS(L2.E10.KAPITAL_TOTAL + L2.E10.RD_TOTAL - L2.E10.DASAR_SDM, L1.0.NOL))', 'Kapitalisasi dan beban pengembangan di atas biaya SDM', tipe='CEK'),
 C+'PL_NEGATIF': R('BULAT(ABS(MIN(L1.0.NOL, L2.E10.ASET_PL_DEV)) + ABS(MIN(L1.0.NOL, L2.E10.ASET_PL_SIAP)))', 'Nilai tercatat perangkat lunak negatif', tipe='CEK'),
 # hitungan
 C+'PERANGKAT': R('BULAT(ABS(L2.E10.SALDO_PERANGKAT[v] - L2.E10.STOK_UNIT[v] * L2.E10.HARGA_RATA[v]))', 'Cek persediaan perangkat', 'v', tipe='CEK'),
 C+'OVH': R('BULAT(ABS(JUMLAH_g(L2.E10.POOL_NILAI[g]) + L2.E10.POOL_GERAK_TOTAL - JUMLAH_o(L2.E10.OVH_PLAN[o]) - L2.E10.IDLE))', 'Cek alokasi pool biaya platform', tipe='CEK'),
 C+'UPAH': R('BULAT(ABS(L2.E10.POOL_SDM_OPS + L2.E10.KAPITAL_TOTAL + L2.E10.RD_TOTAL - L1.9.BIAYA_SDM[k=LANGSUNG]))', 'Cek biaya SDM teknologi habis terbagi', tipe='CEK'),
 C+'REKON_PDPT': R('BULAT(ABS(L1.15.PENDAPATAN - JUMLAH_c(L2.E10.IF_PDPT_NETO[c]) - L2.E10.IF_PDPT_SAMPINGAN + L2.E10.IF_PDPT_INTERNAL))', 'Cek pendapatan laporan = ekspor engine', tipe='CEK'),
 C+'REKON_HPP': R('BULAT(ABS(L1.15.HPP - L2.E10.IF_HPP + L2.E10.IF_PDPT_INTERNAL))', 'Cek beban pokok laporan = ekspor engine', tipe='CEK'),
 C+'REKON_SEDIA': R('BULAT(ABS(L1.90.N_PERANGKAT - L2.E10.IF_SALDO_PERSEDIAAN))', 'Cek persediaan laporan = ekspor engine', tipe='CEK'),
 C+'REKON_ASET': R('BULAT(ABS(L1.90.N_ASET_BELUM_TAGIH + L1.90.N_ASET_BUNDEL + L1.90.N_ASET_KOMISI - L2.E10.IF_ASET_OPS_LAIN))', 'Cek aset operasi lain = ekspor engine', tipe='CEK'),
 C+'REKON_LIAB': R('BULAT(ABS(L1.90.N_MUKA_LANGGANAN + L1.90.N_AKTIVASI + L1.90.N_PUNGUTAN + L1.90.N_GARANSI + L1.90.N_RUGI_KONTRAK - L2.E10.IF_LIAB_OPS_LAIN))',
                   'Cek liabilitas operasi lain = ekspor engine', tipe='CEK'),
 C+'REKON_LAIN': R('BULAT(ABS(L1.90.RD - L2.E10.IF_PL_LAIN))', 'Cek laba rugi lain = ekspor engine', tipe='CEK'),
 C+'REKON_JUAL': R('BULAT(ABS(L1.90.AMORT_KOMISI + L1.90.KOMISI_PERP - L2.E10.IF_BEBAN_JUAL_ENGINE))', 'Cek beban penjualan engine = ekspor engine', tipe='CEK'),
 C+'REKON_ASET_TETAP': R('BULAT(ABS(L1.90.N_PL_DEV + L1.90.N_PL_SIAP + L1.90.N_PERANGKAT_PASANG - L2.E10.IF_ASET_TETAP_LAIN))', 'Cek aset tetap kelolaan = ekspor engine', tipe='CEK'),
 C+'REKON_INVESTASI': R('BULAT(ABS(L1.90.K_KAPITAL_PL + L1.90.K_PERANGKAT_PASANG + L2.E10.IF_CAPEX_LAIN - L2.E10.IF_PELEPASAN_LAIN))', 'Cek arus kas investasi engine = ekspor engine',
                        tipe='CEK'),
 C+'REKON_PENY': R('BULAT(ABS(L2.E10.AMORT_PL + JUMLAH_v(L2.E10.PENY_PERANGKAT[v]) - L2.E10.IF_PENY_LAIN))', 'Cek amortisasi dan penyusutan engine = ekspor engine', tipe='CEK'),
}
POOL_DASAR = ['PUSAT_DATA', 'KEAMANAN', 'PEML_PLATFORM', 'ASURANSI']
POOL_GERAK = ['PUSAT_DATA', 'PEML_PLATFORM']                     # pusat data per jam server; pemeliharaan platform per pelanggan ditagih
TARIF_POOL = [E + 'POOL_' + x + '_TARIF' for x in POOL_GERAK]

BLOK = {
 'Asumsi': [
  ('PELANGGAN, HARGA PAKET, DAN SLA', [E+'PEL_BARU', E+'CHURN_PCT', E+'PORSI_AKTIF_BARU', E+'ARPU', E+'DISKON_PCT', E+'MENIT_HENTI', E+'MENIT_TARGET', E+'TARIF_KREDIT',
                                       E+'PORSI_INTERNAL']),
  ('PEMAKAIAN BERJENJANG DAN KOMPENSASI', [E+'VOL_PEL', E+'BATAS_BAWAH', E+'BATAS_ATAS', E+'TARIF_JENJANG', E+'KOMPENSASI_UNIT']),
  ('LISENSI DAN PEMELIHARAAN', [E+'LIS_BARU', E+'HARGA_LISENSI', E+'PORSI_PEMELIHARAAN']),
  ('PERANGKAT BUNDEL DAN AKTIVASI', [E+'PERANGKAT_BARU', E+'PORSI_DIJUAL', E+'BAYAR_PERANGKAT', E+'SSP_PERANGKAT', E+'SSP_BERULANG', E+'KOMITMEN_KONTRAK', E+'UMUR_PELANGGAN',
                                     E+'BIAYA_AKTIVASI']),
  ('PRABAYAR, PENAGIHAN, DAN PUNGUTAN', [E+'PORSI_PRABAYAR', E+'HARI_MUKA', E+'PORSI_KEDALUWARSA', E+'HARI_BELUM_TAGIH', E+'PUNGUTAN_PCT', E+'HARI_BAYAR_PUNGUTAN']),
  ('PENGADAAN PERANGKAT', [E+'HARGA_LOKAL', E+'HARGA_USD', E+'DIO_PERANGKAT', E+'HARGA_PASANG', E+'UMUR_PERANGKAT']),
  ('KAPASITAS JARINGAN', [E+'MUATAN_PEL', E+'PORSI_SEGMEN', E+'KAP_JARINGAN']),
  ('TENAGA TEKNOLOGI DAN PERANGKAT LUNAK', [E+'JAM_OPERASI', E+'JAM_FASE', E+'JAM_PRODUKTIF', E+'PORSI_KAPITAL', E+'PORSI_RILIS', E+'UMUR_MANFAAT']),
  ('KOMISI', [E+'KOMISI_UNIT', E+'PORSI_PERPANJANG', E+'KOMISI_PERP_UNIT']),
  ('BIAYA PER PEMAKAIAN, DUKUNGAN, DAN PASOKAN', [E+'PAKAI_BIAYA', E+'HARGA_BIAYA', E+'TIKET_PER_PEL', E+'BIAYA_TIKET', E+'VOL_DISTRIBUSI', E+'BIAYA_PASOKAN_UNIT']),
  ('GARANSI DAN KONTRAK MERUGI', [E+'GARANSI_PCT', E+'PORSI_SELESAI_GARANSI', E+'BEBAN_RUGI_KONTRAK', E+'PAKAI_RUGI_KONTRAK']),
  ('POOL BIAYA PLATFORM, BAGIAN DASAR PER BULAN', [E + 'POOL_' + x + '_DASAR' for x in POOL_DASAR] + [E+'POOL_VAR_PCT', E+'KAP_NORMAL', E+'JAM_ORANG_PLAN', E+'JAM_MESIN_PLAN',
                                                                                         E+'LUAS_PLAN']),
  ('POOL BIAYA PLATFORM MENGIKUTI KEGIATAN', TARIF_POOL),
 ],
 'Penjualan': [
  ('KALENDER DAN INDEKS', ['L1.1.HARI_KAL', 'L1.1.HARI_KERJA', 'L1.1.IDX_INFL', 'L1.1.IDX_UPAH']),
  ('PELANGGAN', [E+'PEL_BARU_BP', E+'BERHENTI', B(E+'PEL_AKHIR', tebal=1), E+'PEL_TAGIH', B(E+'PEL_TAGIH_O', tebal=1)]),
  ('HARGA DAN PEMAKAIAN', [E+'ARPU_BP', E+'TARIF_PAKAI', E+'VOL_TERTAGIH']),
  ('PENDAPATAN BERULANG', [E+'PDPT_TETAP', E+'PDPT_PAKAI', E+'PDPT_KOMPENSASI', E+'DISKON', E+'KREDIT_SLA', E+'REALISASI_BUNDEL', B(E+'PDPT_BERULANG', tebal=1)]),
  ('LISENSI DAN PEMELIHARAAN', [E+'LIS_BARU_BP', E+'HARGA_LISENSI_BP', E+'LIS_TERPASANG', E+'PDPT_LISENSI', E+'PDPT_PEMELIHARAAN']),
  ('PERANGKAT BUNDEL DAN AKTIVASI', [E+'ALOK_PERANGKAT', E+'UNIT_BUNDEL', E+'PDPT_PERANGKAT', E+'TAGIH_PERANGKAT', B(E+'ASET_BUNDEL', tebal=1), E+'TAGIH_AKTIVASI', E+'PDPT_AKTIVASI',
                                     B(E+'SALDO_AKTIVASI', tebal=1)]),
  ('PENDAPATAN', [E+'KEDALUWARSA', B(E+'PDPT_KOTOR', tebal=1), B(E+'PDPT_NETO', tebal=1)]),
  ('PRABAYAR, BELUM DITAGIH, DAN TAGIHAN', [E+'DIAKUI_MUKA', E+'SALDO_TARGET_MUKA', E+'TERIMA_MUKA', B(E+'SALDO_MUKA', tebal=1), E+'PDPT_PASCA', B(E+'ASET_BELUM_TAGIH', tebal=1),
                                            B(E+'TAGIH', tebal=1)]),
  ('PUNGUTAN REGULATOR', [E+'PUNGUTAN', B(E+'SALDO_PUNGUTAN', tebal=1)]),
  ('KOMISI', [E+'KOMISI_KAPITAL', E+'AMORT_KOMISI', B(E+'ASET_KOMISI', tebal=1), E+'KOMISI_PERP']),
  ('METRIK PENDAPATAN BERULANG', [E+'ARR_AWAL', E+'ARR_CHURN', E+'ARR_EKSPANSI', B(E+'ARR', tebal=1), E+'NRR']),
 ],
 'Operasi': [
  ('KAPASITAS JARINGAN', [E+'BEBAN_JARINGAN', E+'UTIL_JARINGAN', B(E+'UTIL_PENENTU', tebal=1)]),
  ('PERANGKAT BUNDEL', [E+'KEBUTUHAN_UNIT', E+'UNIT_JUAL', E+'HARGA_PERANGKAT', E+'STOK_TARGET', E+'BELI_UNIT', B(E+'STOK_UNIT', tebal=1), B(E+'BELI_RP', tebal=1), E+'HARGA_RATA',
                        E+'HPP_PERANGKAT', B(E+'SALDO_PERANGKAT', tebal=1)]),
  ('PERANGKAT DI LOKASI PELANGGAN', [E+'UNIT_PASANG', E+'CAPEX_PERANGKAT', E+'PENY_PERANGKAT', B(E+'ASET_PERANGKAT', tebal=1)]),
  ('TENAGA TEKNOLOGI DAN PERANGKAT LUNAK', [E+'DASAR_SDM', E+'BIAYA_JAM', E+'KAPITAL', E+'BEBAN_RD', E+'KAPITAL_TOTAL', E+'KAPITAL_PENGURANG', E+'RD_TOTAL', E+'RILIS', E+'AMORT_PL', B(E+'ASET_PL_DEV', tebal=1),
                                            B(E+'ASET_PL_SIAP', tebal=1)]),
  ('BIAYA PER PEMAKAIAN, DUKUNGAN, DAN PASOKAN', [E+'BIAYA_PAKAI', E+'BIAYA_PAKAI_O', E+'BIAYA_DUKUNGAN', E+'BIAYA_PASOKAN', E+'VOL_TERTAGIH_TOTAL', E+'SUSUT_JARINGAN', E+'SUSUT_PCT']),
  ('POOL BIAYA PLATFORM', [E+'POOL_NILAI'] + [E + 'POOL_' + x + '_GERAK' for x in POOL_GERAK] + [B(E+'POOL_GERAK_TOTAL', tebal=1), E+'POOL_TUNAI', E+'POOL_VAR', E+'POOL_TETAP',
                           E+'FAKTOR_SERAP', E+'TETAP_DISERAP', E+'IDLE', E+'DRIVER_PLAN', E+'ALOKASI', E+'OVH_GERAK', B(E+'OVH_PLAN', tebal=1)]),
  ('GARANSI DAN KONTRAK MERUGI', [E+'BEBAN_GARANSI_PLAN', E+'PAKAI_GARANSI', B(E+'SALDO_GARANSI', tebal=1), B(E+'PROVISI_RUGI', tebal=1)]),
  ('BEBAN POKOK', [E+'PUNGUTAN_O', B(E+'HPP_O', tebal=1), E+'VARIANS']),
 ],
}
SISIP = [
 ('Asumsi', 'SALDO AWAL', 'AWAL:L1.14.CKPN_SALDO', SW(E+'PEL_AKHIR', E+'ARPU_BP', E+'LIS_TERPASANG', E+'ASET_BELUM_TAGIH', E+'ASET_BUNDEL', E+'ASET_KOMISI', E+'STOK_UNIT',
                                                      E+'SALDO_PERANGKAT', E+'ASET_PERANGKAT', E+'ASET_PL_DEV', E+'ASET_PL_SIAP')),
 ('Asumsi', 'SALDO AWAL', 'AWAL:L1.12.AKRUAL', SW(E+'SALDO_MUKA', E+'SALDO_AKTIVASI', E+'SALDO_PUNGUTAN', E+'SALDO_GARANSI', E+'PROVISI_RUGI')),
 ('Unit Economics', 'BIAYA VARIABEL DAN TITIK IMPAS', '^', [E+'OVH_VAR_PLAN', E+'HPP_VAR_O']),
 ('Cek', 'BATAS OPERASI', '^', [C + x for x in 'KAP_JARINGAN KAPITAL PL_NEGATIF'.split()]),
 ('Cek', 'HITUNGAN', '^', [C + x for x in 'PERANGKAT OVH UPAH REKON_PDPT REKON_HPP REKON_SEDIA REKON_ASET REKON_LIAB REKON_LAIN REKON_JUAL REKON_ASET_TETAP REKON_INVESTASI '
                                          'REKON_PENY'.split()]),
]
SISIP_BLOK = [
 ('Unit Economics', '^', ('PER PELANGGAN DITAGIH', [B(E+'MARGIN_PEL', tebal=1)])),
]
URUT_SHEET = ['Asumsi', 'Penjualan', 'Operasi', 'SDM dan Beban', 'Aset dan Utang', 'MK dan Pajak', 'Laba Rugi', 'Neraca', 'Arus Kas', 'Unit Economics', 'Cek']
URUT_BLOK = {'Asumsi': ['SKENARIO', 'KALENDER DAN INDEKS', 'PELANGGAN, HARGA PAKET, DAN SLA', 'PEMAKAIAN BERJENJANG DAN KOMPENSASI', 'LISENSI DAN PEMELIHARAAN',
                        'PERANGKAT BUNDEL DAN AKTIVASI', 'PRABAYAR, PENAGIHAN, DAN PUNGUTAN', 'PENGADAAN PERANGKAT', 'KAPASITAS JARINGAN', 'TENAGA TEKNOLOGI DAN PERANGKAT LUNAK',
                        'KOMISI', 'BIAYA PER PEMAKAIAN, DUKUNGAN, DAN PASOKAN', 'GARANSI DAN KONTRAK MERUGI', 'POOL BIAYA PLATFORM, BAGIAN DASAR PER BULAN',
                        'POOL BIAYA PLATFORM MENGIKUTI KEGIATAN', 'SDM', 'BEBAN JUAL DAN UMUM', 'ASET TETAP DAN SEWA', 'PENDANAAN', 'MODAL KERJA', 'PAJAK', 'SALDO AWAL']}

SATUKAN = {E+'PORSI_BERSAMA': 1}                                  # paket satu engine: seluruh biaya bersama milik engine ini
LEBUR = {E + 'POOL_' + x for x in POOL_GERAK}                     # POOL_PUSAT_DATA, POOL_PEML_PLATFORM = bagian dasar + bagian mengikuti kegiatan
HIDUP = set(TARIF_POOL)
BULANAN = {E+'PEL_BARU', E+'CHURN_PCT', E+'MENIT_HENTI', E+'LIS_BARU', E+'HARGA_LOKAL', E+'HARGA_USD', E+'JAM_FASE', E+'JAM_OPERASI', E+'PORSI_RILIS', E+'VOL_DISTRIBUSI',
           E+'BEBAN_RUGI_KONTRAK', E+'PAKAI_RUGI_KONTRAK', E+'KAP_JARINGAN', E+'JAM_MESIN_PLAN', E+'JAM_ORANG_PLAN', E+'DISKON_PCT'} | set(TARIF_POOL)
JUDUL = {'Penjualan': 'PELANGGAN, LANGGANAN, DAN PENDAPATAN', 'Operasi': 'PLATFORM, PERANGKAT, DAN BEBAN POKOK'}
_d1, _d2 = '#,##0.0', '#,##0.00'
FORMAT = {E+'PEL_BARU_BP': _d1, E+'BERHENTI': _d1, E+'PEL_AKHIR': _d1, E+'PEL_TAGIH': _d1, E+'PEL_TAGIH_O': _d1, E+'CHURN_PCT': '0.00%', E+'PORSI_AKTIF_BARU': '0.00%',
          E+'VOL_TERTAGIH': _d1, E+'VOL_TERTAGIH_TOTAL': _d1, E+'SUSUT_JARINGAN': _d1, E+'LIS_BARU_BP': _d1, E+'LIS_TERPASANG': _d1, E+'UNIT_BUNDEL': _d1,
          E+'KEBUTUHAN_UNIT': _d1, E+'UNIT_JUAL': _d1, E+'UNIT_PASANG': _d1, E+'STOK_TARGET': _d2, E+'BELI_UNIT': _d2, E+'STOK_UNIT': _d2, E+'HARGA_RATA': _d2,
          E+'HARGA_PERANGKAT': _d2, E+'BEBAN_JARINGAN': _d1, E+'FAKTOR_SERAP': '0.0000', E+'DRIVER_PLAN': _d1, E+'BIAYA_JAM': '#,##0', E+'MARGIN_PEL': '#,##0',
          E+'ALOK_PERANGKAT': '#,##0', E+'TARIF_PAKAI': '#,##0', E+'ARPU_BP': '#,##0', E+'PERANGKAT_BARU': _d2, E+'MUATAN_PEL': '0.0000', E+'PAKAI_BIAYA': '0.000000',
          E+'TIKET_PER_PEL': '0.000', E+'UMUR_PELANGGAN': '0', E+'UMUR_PERANGKAT': '0', E+'UMUR_MANFAAT': '0'}
_jumlah = 'PEL_BARU_BP BERHENTI LIS_BARU_BP UNIT_BUNDEL KEBUTUHAN_UNIT UNIT_JUAL UNIT_PASANG BELI_UNIT ARR_CHURN ARR_EKSPANSI'.split()
_rumus = 'UTIL_JARINGAN SUSUT_PCT'.split()
_kosong = 'PEL_TAGIH PEL_TAGIH_O ARPU_BP TARIF_PAKAI HARGA_LISENSI_BP ALOK_PERANGKAT HARGA_PERANGKAT HARGA_RATA STOK_TARGET UTIL_PENENTU FAKTOR_SERAP BIAYA_JAM DRIVER_PLAN ' \
          'SALDO_TARGET_MUKA ARR_AWAL NRR MARGIN_PEL BEBAN_JARINGAN'.split()
TOTAL = dict({E + x: 'jumlah' for x in _jumlah}, **{E + x: 'rumus' for x in _rumus}, **{E + x: '' for x in _kosong})
TOTAL.update({E+'PEL_AKHIR': 'akhir', E+'LIS_TERPASANG': 'akhir', E+'STOK_UNIT': 'akhir', E+'ARR': 'akhir', C+'KAP_JARINGAN': 'jumlah'})
LABEL = {
 E+'POOL_PUSAT_DATA_TARIF': 'Pusat data dan distribusi per jam server', E+'POOL_PEML_PLATFORM_TARIF': 'Pemeliharaan platform per pelanggan ditagih',
 E+'POOL_NILAI': 'Nilai pool, bagian dasar', E+'POOL_GERAK_TOTAL': 'Jumlah pool mengikuti kegiatan', E+'OVH_GERAK': 'Pool mengikuti kegiatan per plan',
 E+'POOL_PUSAT_DATA_GERAK': 'Pusat data, mengikuti jam server', E+'POOL_PEML_PLATFORM_GERAK': 'Pemeliharaan platform, mengikuti pelanggan ditagih',
 E+'DRIVER_PLAN': 'Basis alokasi per plan', E+'HARGA_LOKAL': 'Harga beli perangkat', E+'PEL_TAGIH_O': 'Pelanggan ditagih per plan',
 'AWAL:'+E+'PEL_AKHIR': 'Pelanggan aktif', 'AWAL:'+E+'ARPU_BP': 'Harga paket bulan lalu (dasar ARR)', 'AWAL:'+E+'LIS_TERPASANG': 'Lisensi terpasang',
 'AWAL:'+E+'STOK_UNIT': 'Stok perangkat bundel', 'AWAL:'+E+'ASET_BELUM_TAGIH': 'Aset kontrak, pemakaian belum ditagih', 'AWAL:'+E+'ASET_BUNDEL': 'Aset kontrak, perangkat bundel',
 'AWAL:'+E+'ASET_KOMISI': 'Aset biaya memperoleh kontrak', 'AWAL:'+E+'ASET_PERANGKAT': 'Perangkat di lokasi pelanggan', 'AWAL:'+E+'SALDO_MUKA': 'Langganan diterima di muka',
 'AWAL:'+E+'SALDO_AKTIVASI': 'Aktivasi ditangguhkan', 'AWAL:'+E+'SALDO_PUNGUTAN': 'Utang pungutan regulator', 'AWAL:'+E+'SALDO_GARANSI': 'Provisi garansi', 'AWAL:'+E+'PROVISI_RUGI': 'Provisi kontrak merugi',
}
