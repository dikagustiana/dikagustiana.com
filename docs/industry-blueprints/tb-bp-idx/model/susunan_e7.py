"""Susunan workbook, bagian ENGINE E7 (proyek dan kontrak): untuk paket yang memakai E7 sebagai satu-satunya engine.

Isi: sheet Kontrak (anggaran, nilai kontrak dan perubahan pekerjaan, progres, estimasi biaya, pendapatan menurut persentase
penyelesaian, termin, uang muka, retensi, aset dan liabilitas kontrak, pemeliharaan dan kerugian kontrak, tender) dan Biaya
Proyek (material, sumber daya, subkon dan sewa alat, upah, pool biaya lapangan, biaya kontrak), isian engine di sheet Asumsi,
baris engine untuk rangka tiga laporan, dan cek engine. Tidak menyebut lapis khusus.
Blok yang belum disusun: penjualan ke engine lain (porsi internal), biaya dari engine lain, varians biaya terhadap GL dan semua
pembanding aktual (GL, kartu biaya). Kapitalisasi dan amortisasi biaya pengembangan: blok pilihan TAMBAH_KEMBANG dan KEMBANG.
Harga material USD sudah di isian engine; kurs L1.1.KURS ditempatkan paket yang memakainya.
Cek rekonsiliasi (REKON) membandingkan baris laporan dengan ekspor engine di registry, sehingga blok yang belum disusun tetapi
dihidupkan paket kelihatan di sheet Cek; baris yang belum ditempatkan menghentikan pembangkit dan disebut barisnya.
"""
from susunan_umum import A, C, B, R, SW
E = 'L2.E7.'

# ---------- baris engine untuk rangka tiga laporan (susunan_umum.rangka dan susunan_umum_tambah.lengkapi)
PENDAPATAN = [('PDPT', 'L2.E7.PDPT_POC[r]', 'Pendapatan jasa konstruksi', 'r')]
BEBAN_POKOK = [('HPP', 'L2.E7.BIAYA_KONTRAK[r]', 'Biaya kontrak', 'r'), ('PEML', 'JUMLAH_r(L2.E7.BEBAN_PEML[r])', 'Beban pemeliharaan', ''),
               ('RUGI_KONTRAK', 'JUMLAH_r(L2.E7.BEBAN_RUGI[r])', 'Beban kerugian kontrak', ''), ('IDLE', 'L2.E7.IDLE', 'Kapasitas lapangan menganggur', ''),
               ('USANG', 'L2.E7.BEBAN_USANG', 'Penurunan nilai material usang', ''), ('VARIANS', 'L2.E7.VARIANS_BIAYA', 'Varians biaya langsung terhadap GL', '')]
PERSEDIAAN = [('N_MATERIAL', 'JUMLAH_m(L2.E7.SALDO_MATERIAL[m])', 'Persediaan material proyek'),
              ('N_USANG', 'L1.0.NOL - JUMLAH_m(L2.E7.CAD_USANG_BAHAN[m])', 'Cadangan material usang')]
BEBAN_JUAL_LAIN = [('TENDER', 'JUMLAH_c(L2.E7.BEBAN_JUAL_LAIN[c])', 'Beban tender dan jaminan')]
ASET_LANCAR_LAIN = [('ASET_KONTRAK', 'JUMLAH_r(L2.E7.ASET_KONTRAK[r])', 'Aset kontrak'), ('RETENSI', 'JUMLAH_r(L2.E7.RETENSI_SALDO[r])', 'Piutang retensi')]
LIAB_LAIN = [('LIAB_KONTRAK', 'JUMLAH_r(L2.E7.LIAB_KONTRAK[r])', 'Liabilitas kontrak'), ('UM_KONTRAK', 'JUMLAH_r(L2.E7.UM_SALDO[r])', 'Uang muka kontrak'),
             ('PROVISI_PEML', 'JUMLAH_r(L2.E7.PROVISI_PEML[r])', 'Provisi pemeliharaan'), ('RUGI_KONTRAK', 'JUMLAH_r(L2.E7.RUGI_KONTRAK_SALDO[r])', 'Provisi kerugian kontrak')]
TAMBAH = dict(aset_lancar_lain=ASET_LANCAR_LAIN, liab_lain=LIAB_LAIN)
# blok pilihan kapitalisasi dan amortisasi biaya pengembangan (dipakai paket yang mengisi PORSI_KAPITAL; paket lain tidak berubah):
# rangka memakai TAMBAH_KEMBANG menggantikan TAMBAH, dan KEMBANG ikut gabung sesudah modul ini.
PL_LAIN_KEMBANG = [('AMORT_KEMBANG', 'L1.0.NOL - L2.E7.AMORT_PENGEMBANGAN', 'Amortisasi aset pengembangan produk')]
ASET_TETAP_KEMBANG = [('PENGEMBANGAN', 'L2.E7.SALDO_PENGEMBANGAN', 'Aset pengembangan produk')]
INVESTASI_KEMBANG = [('PENGEMBANGAN', 'L1.0.NOL - L2.E7.KAPITAL_PENGEMBANGAN', 'Biaya pengembangan dikapitalisasi')]
TAMBAH_KEMBANG = dict(TAMBAH, pl_lain=PL_LAIN_KEMBANG, aset_tetap_lain=ASET_TETAP_KEMBANG, investasi_lain=INVESTASI_KEMBANG)
KEMBANG = dict(
 BARIS={C+'REKON_LAIN': R('BULAT(ABS(L1.90.AMORT_KEMBANG - L2.E7.IF_PL_LAIN))', 'Cek laba rugi lain = ekspor engine', tipe='CEK'),
        C+'REKON_ASET_TETAP': R('BULAT(ABS(L1.90.N_PENGEMBANGAN - L2.E7.IF_ASET_TETAP_LAIN))', 'Cek aset pengembangan = ekspor engine', tipe='CEK'),
        C+'REKON_INVESTASI': R('BULAT(ABS(L1.90.K_PENGEMBANGAN + L2.E7.IF_CAPEX_LAIN - L2.E7.IF_PELEPASAN_LAIN))', 'Cek arus kas investasi engine = ekspor engine', tipe='CEK')},
 SISIP_BLOK=[('Biaya Proyek', 'POOL BIAYA LAPANGAN', ('ASET PENGEMBANGAN', [E+'KAPITAL_SDM_TL', E+'KAPITAL_STAF', E+'KAPITAL_PENGEMBANGAN', E+'AMORT_PENGEMBANGAN', B(E+'SALDO_PENGEMBANGAN', tebal=1)]))],
 SISIP=[('Cek', 'HITUNGAN', C+'REKON_ASET_TETAP', [C+'REKON_INVESTASI']), ('Asumsi', 'SALDO AWAL', None, SW(E+'SALDO_PENGEMBANGAN'))],
 URUT_BLOK={},
 FORMAT={E+'MASA_AMORT_PENGEMBANGAN': '0'},
 LABEL={E+'PORSI_KAPITAL': 'Porsi biaya SDM tidak langsung dan staf dikapitalisasi', 'AWAL:'+E+'SALDO_PENGEMBANGAN': 'Aset pengembangan produk'},
)

BARIS = {
 # batas operasi (memo: tidak membatasi hitungan)
 C+'KAP': R('BULAT(MAKS(L2.E7.JAM_SENDIRI[s] - L2.E7.JAM_TERSEDIA[s], L1.0.NOL))', 'Jam sumber daya sendiri di atas kapasitas', 's', tipe='CEK', satuan='jam'),
 C+'JAM_ORANG': R('BULAT(MAKS(L2.E7.JAM_ORANG_TOTAL - (L1.9.HC[k=LANGSUNG] + L2.E7.HC_HARIAN) * L2.E7.JAM_HARI_ORANG * L1.1.HARI_KERJA, L1.0.NOL))',
                  'Jam orang di atas yang tersedia', tipe='CEK', satuan='jam'),
 C+'TERMIN': R('BULAT(MAKS(L2.E7.TERMIN_KUM[r] - L2.E7.NILAI_EFEKTIF[r], L1.0.NOL))', 'Termin kumulatif di atas nilai kontrak', 'r', tipe='CEK'),
 C+'KURVA_S': R('JUMLAH_i(MAKS(L2.E7.VOL_RAP[r,i] * L2.E7.KURVA_S_KUM[r,i] - L2.E7.VOL_RAP[r,i], L1.0.NOL))', 'Volume kurva S kumulatif di atas volume RAP, semua item', 'r',
                tipe='CEK', satuan='satuan item'),
 # hitungan
 C+'BAHAN': R('BULAT(ABS(L2.E7.SALDO_MATERIAL[m] - L2.E7.STOK_UNIT[m] * L2.E7.HARGA_RATA[m]))', 'Cek persediaan material', 'm', tipe='CEK'),
 C+'PAKAI': R('BULAT(ABS(JUMLAH_m(L2.E7.PAKAI_RP[m]) - JUMLAH_r(L2.E7.BIAYA_BAHAN_R[r])))', 'Cek material terpasang = biaya material proyek', tipe='CEK'),
 C+'HARGA_KONTRAK': R('BULAT(ABS(JUMLAH_i(L2.E7.VOL_RAP[r,i] * L2.E7.HARGA_KONTRAK[r,i]) - L2.E7.NILAI_KONTRAK_AWAL[r]))', 'Cek harga kontrak per item = nilai kontrak awal', 'r',
                      tipe='CEK'),
 C+'KONTRAK_NETO': R('BULAT(ABS(L2.E7.ASET_KONTRAK[r] - L2.E7.LIAB_KONTRAK[r] - L2.E7.NETO_KONTRAK[r]))', 'Cek aset dikurangi liabilitas kontrak = posisi neto', 'r', tipe='CEK'),
 C+'OVH': R('BULAT(ABS(JUMLAH_g(L2.E7.POOL_NILAI[g]) + L2.E7.POOL_GERAK_TOTAL - JUMLAH_r(L2.E7.OVH_PROYEK[r]) - (L2.E7.IDLE - L2.E7.SDM_TANPA_JAM)))', 'Cek alokasi pool biaya lapangan', tipe='CEK'),
 C+'UPAH': R('BULAT(ABS(JUMLAH_r(L2.E7.UPAH_PROYEK[r]) + L2.E7.SDM_TANPA_JAM - L1.9.BIAYA_SDM[k=LANGSUNG]))', 'Cek upah langsung', tipe='CEK'),
 C+'UPAH_ITEM': R('BULAT(ABS(JUMLAH_r(JUMLAH_i(L2.E7.UPAH_ITEM[r,i])) - JUMLAH_r(L2.E7.UPAH_PROYEK[r])))', 'Cek upah per item = upah per proyek', tipe='CEK'),
 C+'BIAYA_ITEM': R('BULAT(ABS(JUMLAH_r(JUMLAH_i(L2.E7.BIAYA_ITEM[r,i])) + JUMLAH_r(L2.E7.OVH_PROYEK[r] + L2.E7.OVH_TUNDA[r] + L2.E7.MOBIL_DEMOB[r]) - JUMLAH_r(L2.E7.BIAYA_KONTRAK[r])))',
                   'Cek biaya per item dan overhead = biaya kontrak', tipe='CEK'),
 C+'REKON_PDPT': R('BULAT(ABS(L1.15.PENDAPATAN - JUMLAH_c(L2.E7.IF_PDPT_NETO[c]) + L2.E7.IF_PDPT_INTERNAL))', 'Cek pendapatan laporan = ekspor engine', tipe='CEK'),
 C+'REKON_HPP': R('BULAT(ABS(L1.15.HPP - L2.E7.IF_HPP))', 'Cek beban pokok laporan = ekspor engine', tipe='CEK'),
 C+'REKON_SEDIA': R('BULAT(ABS(L1.90.N_MATERIAL + L1.90.N_USANG - L2.E7.IF_SALDO_PERSEDIAAN))', 'Cek persediaan laporan = ekspor engine', tipe='CEK'),
 C+'REKON_JUAL': R('BULAT(ABS(L1.90.TENDER - L2.E7.IF_BEBAN_JUAL_ENGINE))', 'Cek beban penjualan khusus = ekspor engine', tipe='CEK'),
 C+'REKON_ASET': R('BULAT(ABS(L1.90.N_ASET_KONTRAK + L1.90.N_RETENSI - L2.E7.IF_ASET_OPS_LAIN))', 'Cek aset operasi lain = ekspor engine', tipe='CEK'),
 C+'REKON_LIAB': R('BULAT(ABS(L1.90.N_LIAB_KONTRAK + L1.90.N_UM_KONTRAK + L1.90.N_PROVISI_PEML + L1.90.N_RUGI_KONTRAK - L2.E7.IF_LIAB_OPS_LAIN))',
                   'Cek liabilitas operasi lain = ekspor engine', tipe='CEK'),
 C+'REKON_LAIN': R('BULAT(ABS(L2.E7.IF_PL_LAIN))', 'Cek laba rugi lain engine kosong', tipe='CEK'),
 C+'REKON_ASET_TETAP': R('BULAT(ABS(L2.E7.IF_ASET_TETAP_LAIN) + ABS(L2.E7.IF_CAPEX_LAIN) + ABS(L2.E7.IF_PENY_LAIN))', 'Cek aset kelolaan engine kosong', tipe='CEK'),
}
POOL_DASAR = ['KANTOR_LAP', 'UTIL_LAP', 'PEML_ALAT', 'KESELAMATAN', 'ASURANSI_CAR', 'PENGAMANAN', 'UJI_MUTU']
POOL_GERAK = ['UTIL_LAP', 'PEML_ALAT', 'UJI_MUTU']                      # pool yang punya bagian bertarif per kegiatan
TARIF_POOL = [E + 'POOL_' + x + '_TARIF' for x in POOL_GERAK]

BLOK = {
 'Asumsi': [
  ('KONTRAK DAN ANGGARAN', [E+'VOL_RAP', E+'KOEF', E+'HARGA_RAP_BAHAN', E+'RAP_UPAH_UNIT', E+'RAP_ALAT_UNIT', E+'RAP_OVH', E+'MARKUP', E+'DISKON_NEGO', E+'NILAI_KONTRAK_LANGSUNG',
                            E+'BULAN_KONTRAK', E+'BULAN_FHO']),
  ('PROGRES DAN PERUBAHAN PEKERJAAN', [E+'KURVA_S_BULAN', E+'VOL_VO', E+'HARGA_VO', E+'VO_SAH_PCT', E+'OVERRUN_SISA', E+'OVH_TUNDA', E+'MOBIL_DEMOB', E+'BIAYA_ENGINE_LAIN']),
  ('TERMIN, UANG MUKA, RETENSI, DAN PEMELIHARAAN', [E+'TERMIN_PCT', E+'UM_PCT', E+'RETENSI_PCT', E+'GARANSI_PCT', E+'BIAYA_PERBAIKAN']),
  ('TENDER', [E+'NILAI_DITAWAR', E+'NILAI_DILEWATI', E+'WIN_RATE', E+'TARIF_TELAAH', E+'TARIF_AWAL', E+'PORSI_INTERNAL']),
  ('MATERIAL', [E+'SELISIH_PAKAI', E+'HARGA_LOKAL', E+'HARGA_USD', E+'DIO_BAHAN', E+'USANG_BAHAN_PCT']),
  ('SUMBER DAYA, SUBKON, DAN SEWA ALAT', [E+'UNIT_SD', E+'SHIFT', E+'JAM_SHIFT', E+'HENTI_PCT', E+'JAM_SD_UNIT', E+'PORSI_SEWA', E+'TARIF_SEWA', E+'PORSI_SUBKON', E+'HARGA_SUBKON']),
  ('TENAGA KERJA LAPANGAN', [E+'JAM_HARI_ORANG', E+'JAM_ORANG_UNIT', E+'HC_HARIAN', E+'TARIF_BORONG']),
  ('POOL BIAYA LAPANGAN, BAGIAN DASAR PER BULAN', [E + 'POOL_' + x + '_DASAR' for x in POOL_DASAR] + [E+'POOL_VAR_PCT', E+'KAP_NORMAL', E+'LUAS_LOKASI', E+'PORSI_KAPITAL',
                                                                                                    E+'MASA_AMORT_PENGEMBANGAN']),
  ('POOL BIAYA LAPANGAN MENGIKUTI KEGIATAN', TARIF_POOL),
 ],
 'Kontrak': [
  ('KALENDER DAN INDEKS', ['L1.1.HARI_KAL', 'L1.1.HARI_KERJA', 'L1.1.IDX_INFL', 'L1.1.IDX_UPAH']),
  ('ANGGARAN BIAYA (RAP) DAN NILAI KONTRAK', [E+'RAP_BAHAN_UNIT', E+'BIAYA_SATUAN_RAP', E+'RAP_LANGSUNG', B(E+'RAP_TOTAL', tebal=1), E+'NILAI_RAB', E+'KONTRAK_BERLAKU', B(E+'NILAI_KONTRAK_AWAL', tebal=1),
                                              E+'MARGIN_RENCANA', E+'HARGA_KONTRAK']),
  ('PERUBAHAN PEKERJAAN (VO)', [E+'HARGA_VO_EFEKTIF', E+'NILAI_VO', E+'NILAI_VO_SAH', E+'VO_SAH_KUM', B(E+'NILAI_EFEKTIF', tebal=1), E+'KONTRAK_BARU', E+'BUKU_PESANAN']),
  ('PROGRES FISIK', [E+'KURVA_S_KUM', E+'VOL_TERPASANG', E+'VOL_VO_KUM', E+'EV_BULAN', E+'EV_KUM', E+'BAC_KUM', B(E+'PROGRES_KUM', tebal=1)]),
  ('ESTIMASI BIAYA DAN PENDAPATAN', [E+'BIAYA_KUM', E+'SISA_LANGSUNG', E+'SISA_OVH', B(E+'EAC', tebal=1), E+'POC_KUM', E+'PDPT_KUM', B(E+'PDPT_POC', tebal=1)]),
  ('TERMIN, UANG MUKA, DAN RETENSI', [E+'TERMIN_BRUTO', E+'TERMIN_KUM', E+'UM_DITERIMA', E+'POTONG_UM', B(E+'UM_SALDO', tebal=1), E+'RETENSI_DITAHAN', E+'RETENSI_CAIR',
                                      B(E+'RETENSI_SALDO', tebal=1), E+'TAGIH_NETO', B(E+'TAGIH_PIUTANG', tebal=1)]),
  ('ASET DAN LIABILITAS KONTRAK', [E+'NETO_KONTRAK', B(E+'ASET_KONTRAK', tebal=1), B(E+'LIAB_KONTRAK', tebal=1)]),
  ('PEMELIHARAAN DAN KERUGIAN KONTRAK', [E+'BEBAN_PEML', B(E+'PROVISI_PEML', tebal=1), E+'RUGI_TARGET', E+'BEBAN_RUGI', B(E+'RUGI_KONTRAK_SALDO', tebal=1)]),
  ('TENDER', [E+'NILAI_MENANG', B(E+'BEBAN_JUAL_LAIN', tebal=1)]),
 ],
 'Biaya Proyek': [
  ('PEMAKAIAN MATERIAL', [E+'PAKAI_STD', E+'PAKAI', B(E+'PAKAI_M', tebal=1)]),
  ('MUTASI MATERIAL', [E+'HARGA_BAHAN', E+'VARIANS_HARGA', E+'STOK_TARGET', E+'BELI_UNIT', E+'STOK_UNIT', B(E+'BELI_RP', tebal=1), E+'HARGA_RATA', E+'PAKAI_RP',
                       B(E+'SALDO_MATERIAL', tebal=1), E+'CAD_USANG_BAHAN', E+'BEBAN_USANG']),
  ('BIAYA MATERIAL PER PROYEK', [E+'BIAYA_BAHAN', B(E+'BIAYA_BAHAN_R', tebal=1)]),
  ('SUMBER DAYA, SUBKON, DAN SEWA ALAT', [E+'JAM_TERSEDIA', E+'JAM_SD_RS', E+'JAM_SD', E+'JAM_MESIN_R', E+'JAM_SENDIRI', E+'UTILISASI', B(E+'UTIL_PENENTU', tebal=1), E+'BIAYA_SUBKON',
                                         E+'BIAYA_SEWA_I', B(E+'BIAYA_SUBKON_SEWA', tebal=1)]),
  ('TENAGA KERJA DAN UPAH', [E+'JAM_ORANG', E+'JAM_ORANG_R', E+'JAM_ORANG_I', B(E+'JAM_ORANG_TOTAL', tebal=1), E+'VOL_SENDIRI', E+'HC_LAPANGAN', E+'UPAH_VARIABEL', E+'UPAH_ITEM',
                             B(E+'UPAH_PROYEK', tebal=1)]),
  ('POOL BIAYA LAPANGAN', [E+'POOL_NILAI'] + [E + 'POOL_' + x + '_GERAK' for x in POOL_GERAK] + [B(E+'POOL_GERAK_TOTAL', tebal=1), E+'POOL_TUNAI', E+'POOL_VAR', E+'POOL_TETAP',
                           E+'FAKTOR_SERAP', E+'TETAP_DISERAP', E+'SDM_TANPA_JAM', E+'IDLE', E+'ALOKASI', E+'OVH_GERAK', B(E+'OVH_PROYEK', tebal=1)]),
  ('BIAYA KONTRAK', [E+'BIAYA_ITEM', B(E+'BIAYA_KONTRAK', tebal=1)]),
 ],
}
SISIP = [
 ('Asumsi', 'SALDO AWAL', 'AWAL:L1.14.CKPN_SALDO', SW(E+'STOK_UNIT', E+'SALDO_MATERIAL', E+'CAD_USANG_BAHAN', E+'NETO_KONTRAK', E+'ASET_KONTRAK', E+'RETENSI_SALDO')),
 ('Asumsi', 'SALDO AWAL', 'AWAL:L1.12.AKRUAL', SW(E+'LIAB_KONTRAK', E+'UM_SALDO', E+'PROVISI_PEML', E+'RUGI_KONTRAK_SALDO')),
 ('Asumsi', 'SALDO AWAL', None, SW(E+'VO_SAH_KUM', E+'BUKU_PESANAN', E+'KURVA_S_KUM', E+'VOL_VO_KUM', E+'EV_KUM', E+'BIAYA_KUM', E+'PDPT_KUM', E+'TERMIN_KUM')),
 ('Unit Economics', 'BIAYA VARIABEL DAN TITIK IMPAS', '^', [E+'UPAH_VAR_PROYEK', E+'OVH_VAR_PROYEK']),
 ('Cek', 'BATAS OPERASI', '^', [C + x for x in 'KAP JAM_ORANG TERMIN KURVA_S'.split()]),
 ('Cek', 'HITUNGAN', '^', [C + x for x in 'BAHAN PAKAI HARGA_KONTRAK KONTRAK_NETO OVH UPAH UPAH_ITEM BIAYA_ITEM REKON_PDPT REKON_HPP REKON_SEDIA REKON_JUAL REKON_ASET REKON_LIAB '
                                          'REKON_LAIN REKON_ASET_TETAP'.split()]),
]
SISIP_BLOK = [
 ('Unit Economics', '^', ('PER PROYEK', [B(E+'MARGIN_PROYEK', tebal=1)])),
]
URUT_SHEET = ['Asumsi', 'Kontrak', 'Biaya Proyek', 'SDM dan Beban', 'Aset dan Utang', 'MK dan Pajak', 'Laba Rugi', 'Neraca', 'Arus Kas', 'Unit Economics', 'Cek']
URUT_BLOK = {'Asumsi': ['SKENARIO', 'KALENDER DAN INDEKS', 'KONTRAK DAN ANGGARAN', 'PROGRES DAN PERUBAHAN PEKERJAAN', 'TERMIN, UANG MUKA, RETENSI, DAN PEMELIHARAAN', 'TENDER',
                        'MATERIAL', 'SUMBER DAYA, SUBKON, DAN SEWA ALAT', 'TENAGA KERJA LAPANGAN', 'POOL BIAYA LAPANGAN, BAGIAN DASAR PER BULAN',
                        'POOL BIAYA LAPANGAN MENGIKUTI KEGIATAN', 'SDM', 'BEBAN JUAL DAN UMUM', 'ASET TETAP DAN SEWA', 'PENDANAAN', 'MODAL KERJA', 'PAJAK', 'SALDO AWAL']}

SATUKAN = {E+'PORSI_BERSAMA': 1}                                  # paket satu engine: seluruh biaya bersama milik engine ini
LEBUR = {E+'DRIVER_PROYEK', E+'VARIANS_BIAYA'} | {E + 'POOL_' + x for x in POOL_GERAK}
TANGGAL = {E+'BULAN_KONTRAK', E+'BULAN_FHO'}
HIDUP = set(TARIF_POOL)
BULANAN = {E+'KURVA_S_BULAN', E+'VOL_VO', E+'VO_SAH_PCT', E+'OVH_TUNDA', E+'MOBIL_DEMOB', E+'BIAYA_ENGINE_LAIN', E+'TERMIN_PCT', E+'BIAYA_PERBAIKAN', E+'NILAI_DITAWAR',
           E+'NILAI_DILEWATI', E+'HARGA_LOKAL', E+'LUAS_LOKASI', E+'HC_HARIAN'} | set(TARIF_POOL)
JUDUL = {'Kontrak': 'KONTRAK, PROGRES, PENDAPATAN, DAN TERMIN', 'Biaya Proyek': 'MATERIAL, SUMBER DAYA, UPAH, DAN BIAYA KONTRAK'}
FORMAT = {E+'KOEF': '0.0000', E+'HARGA_RATA': '#,##0.00', E+'HARGA_BAHAN': '#,##0.00', E+'VARIANS_HARGA': '#,##0.00', E+'RAP_BAHAN_UNIT': '#,##0', E+'BIAYA_SATUAN_RAP': '#,##0',
          E+'HARGA_KONTRAK': '#,##0', E+'HARGA_VO_EFEKTIF': '#,##0', E+'VOL_RAP': '#,##0.00', E+'VOL_TERPASANG': '#,##0.00', E+'VOL_VO_KUM': '#,##0.00', E+'VOL_VO': '#,##0.00',
          E+'VOL_SENDIRI': '#,##0.00', E+'PAKAI_STD': '#,##0.00', E+'PAKAI': '#,##0.00', E+'PAKAI_M': '#,##0.00', E+'STOK_TARGET': '#,##0.00', E+'BELI_UNIT': '#,##0.00',
          E+'STOK_UNIT': '#,##0.00', E+'JAM_SD_UNIT': '0.0000', E+'JAM_ORANG_UNIT': '0.0000', E+'JAM_TERSEDIA': '#,##0.0', E+'JAM_SD_RS': '#,##0.0', E+'JAM_SD': '#,##0.0',
          E+'JAM_MESIN_R': '#,##0.0', E+'JAM_SENDIRI': '#,##0.0', E+'JAM_ORANG': '#,##0.0', E+'JAM_ORANG_R': '#,##0.0', E+'JAM_ORANG_I': '#,##0.0', E+'JAM_ORANG_TOTAL': '#,##0.0',
          E+'HC_LAPANGAN': '#,##0.0', E+'FAKTOR_SERAP': '0.0000', E+'JAM_SHIFT': '0.0', E+'SHIFT': '0', E+'UNIT_SD': '#,##0.0', E+'JAM_HARI_ORANG': '0.0', E+'POOL_UJI_MUTU_TARIF': '0.0000',
          C+'KURVA_S': '#,##0.00'}
_jumlah = 'VOL_TERPASANG PAKAI_STD PAKAI PAKAI_M BELI_UNIT JAM_TERSEDIA JAM_SD_RS JAM_SD JAM_MESIN_R JAM_SENDIRI JAM_ORANG JAM_ORANG_R JAM_ORANG_I JAM_ORANG_TOTAL VOL_SENDIRI ' \
          'NILAI_VO NILAI_VO_SAH KONTRAK_BARU EV_BULAN TERMIN_BRUTO TAGIH_NETO TAGIH_PIUTANG NILAI_MENANG MARGIN_PROYEK'.split()
_akhir = 'VO_SAH_KUM NILAI_EFEKTIF BUKU_PESANAN VOL_VO_KUM EV_KUM BAC_KUM BIAYA_KUM SISA_LANGSUNG SISA_OVH EAC PDPT_KUM TERMIN_KUM NETO_KONTRAK RUGI_TARGET STOK_UNIT'.split()
_kosong = 'RAP_BAHAN_UNIT BIAYA_SATUAN_RAP HARGA_KONTRAK HARGA_VO_EFEKTIF HARGA_BAHAN VARIANS_HARGA HARGA_RATA STOK_TARGET HC_LAPANGAN FAKTOR_SERAP HARGA_LOKAL RAP_LANGSUNG RAP_TOTAL ' \
          'NILAI_RAB NILAI_KONTRAK_AWAL KONTRAK_BERLAKU'.split()
TOTAL = dict({E + x: 'jumlah' for x in _jumlah}, **{E + x: 'akhir' for x in _akhir}, **{E + x: '' for x in _kosong})
TOTAL.update({C+'KAP': 'jumlah', C+'JAM_ORANG': 'jumlah', C+'TERMIN': 'akhir', C+'KURVA_S': 'akhir'})
LABEL = {
 E+'POOL_UTIL_LAP_TARIF': 'Listrik, air, dan BBM lapangan per jam sumber daya', E+'POOL_PEML_ALAT_TARIF': 'Pemeliharaan alat per jam sumber daya',
 E+'POOL_UJI_MUTU_TARIF': 'Uji mutu per rupiah nilai terpasang', E+'POOL_NILAI': 'Nilai pool, bagian dasar', E+'POOL_GERAK_TOTAL': 'Jumlah pool mengikuti kegiatan',
 E+'OVH_GERAK': 'Pool mengikuti kegiatan per proyek', E+'POOL_UTIL_LAP_GERAK': 'Listrik, air, dan BBM lapangan, mengikuti jam sumber daya',
 E+'POOL_PEML_ALAT_GERAK': 'Pemeliharaan alat, mengikuti jam sumber daya', E+'POOL_UJI_MUTU_GERAK': 'Uji mutu, mengikuti nilai terpasang',
 E+'HARGA_LOKAL': 'Harga beli material', E+'BAC_KUM': 'Anggaran biaya langsung termasuk VO', E+'TAGIH_NETO': 'Termin neto ditagih', E+'TAGIH_PIUTANG': 'Dasar piutang usaha',
 E+'NETO_KONTRAK': 'Posisi neto kontrak (pendapatan dikurangi termin)', E+'CAD_USANG_BAHAN': 'Cadangan material usang, saldo', E+'BEBAN_USANG': 'Beban penurunan nilai material usang',
 'AWAL:'+E+'STOK_UNIT': 'Stok material', 'AWAL:'+E+'NETO_KONTRAK': 'Posisi neto kontrak', 'AWAL:'+E+'KURVA_S_KUM': 'Porsi kurva S kumulatif',
 'AWAL:'+E+'VOL_VO_KUM': 'Volume VO kumulatif', 'AWAL:'+E+'CAD_USANG_BAHAN': 'Cadangan material usang',
}
