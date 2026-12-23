"""Susunan workbook, bagian ENGINE E11 (penjualan unit properti: tanah, pembangunan, penjualan, serah terima): untuk paket yang
memakai E11. Pertama disusun untuk paket multi-engine PRD-72 (E5+E11); E11 tidak punya paket satu engine dan TIDAK pernah diuji
dengan kunci hitung tangan.

Isi: sheet Penjualan (unit dipesan, PPJB, batal, serah, uang muka pembeli dan akresi, pendapatan saat serah dan sepanjang waktu,
KPR dan dana ditahan, posisi kontrak, pembatalan, komisi, garansi, PPh final) dan Proyek (tanah cadangan, tanah dalam
pengembangan, kontraktor, bunga dikapitalisasi, overhead proyek yang dikapitalisasi, biaya proyek dan persediaan real estat,
beban pokok dan penurunan nilai), isian engine di sheet Asumsi, baris engine untuk rangka tiga laporan (susunan_umum.rangka dan
susunan_umum_tambah.lengkapi), dan cek engine. Tidak menyebut lapis khusus.
Pool overhead proyek berbasis luas lokasi dan dikapitalisasi ke persediaan real estat; registry E11 tidak punya blok tarif pool
mengikuti kegiatan, jadi tidak ada blok itu di sini.
Bunga dikapitalisasi masuk laba sebelum pajak lewat L2.IF.BUNGA_DIKAPITALISASI di lengkapi; barisnya tampil sebagai info (BARIS_INFO,
dipasang paket lewat spek 'baris_info').
Blok yang belum disusun: semua pembanding aktual (register berita acara, kartu biaya, rekening koran uang muka dan KPR). Cek
rekonsiliasi (REKON) membandingkan baris laporan dengan ekspor engine di registry.
"""
from susunan_umum import A, C, B, R, SW
E = 'L2.E11.'
_ry = lambda x: f'JUMLAH_r(JUMLAH_y(L2.E11.{x}[r,y]))'
_r = lambda x: f'JUMLAH_r(L2.E11.{x}[r])'

# ---------- baris engine untuk rangka tiga laporan (susunan_umum.rangka dan susunan_umum_tambah.lengkapi)
PENDAPATAN = [('PDPT', 'JUMLAH_r(L2.E11.PDPT_PROPERTI[r,y])', 'Pendapatan penjualan properti', 'y'),
              ('IURAN', _ry('PDPT_IURAN'), 'Pendapatan iuran pengelolaan lingkungan', ''),
              ('INTERNAL', 'L1.0.NOL - L2.E11.IF_PDPT_INTERNAL', 'Penjualan ke engine lain', '')]
BEBAN_POKOK = [('HPP', 'JUMLAH_r(L2.E11.HPP_PROPERTI[r,y])', 'Beban pokok penjualan properti', 'y'), ('GARANSI', _ry('BEBAN_GARANSI'), 'Beban garansi bangunan', ''),
               ('NRV', _ry('BEBAN_NRV_R'), 'Penurunan nilai persediaan real estat', ''), ('IDLE', 'L2.E11.IDLE', 'Overhead proyek tidak terserap', ''),
               ('KAWASAN', _r('BEBAN_KAWASAN'), 'Pengelolaan kawasan belum diserahkan', ''),
               ('HPP_INTERNAL', 'L1.0.NOL - L2.E11.IF_PDPT_INTERNAL', 'Penjualan ke engine lain', '')]
PERSEDIAAN = [('N_TANAH_CADANGAN', _r('BANK_RP'), 'Persediaan tanah cadangan'), ('N_TANAH_KEMBANG', _r('KEMBANG_RP'), 'Persediaan tanah dalam pengembangan'),
              ('N_REAL_ESTAT', _r('RE_RP'), 'Persediaan real estat'), ('N_CAD_NRV', 'L1.0.NOL - ' + _ry('CAD_NRV'), 'Cadangan penurunan nilai real estat')]
BEBAN_JUAL_LAIN = [('AMORT_KOMISI', _ry('AMORT_KOMISI'), 'Amortisasi komisi pemasaran unit')]
ASET_LANCAR_LAIN = [('UM_LAHAN', _r('UM_LAHAN'), 'Uang muka pembelian tanah'), ('UM_KONTR', _r('UM_KONTR'), 'Uang muka kepada kontraktor'),
                    ('ASET_KONTRAK_UNIT', _ry('ASET_KONTRAK'), 'Aset kontrak penjualan unit'), ('ASET_KOMISI', _ry('ASET_KOMISI'), 'Aset biaya memperoleh kontrak'),
                    ('KPR_TAHAN', _ry('KPR_TAHAN_SALDO'), 'Dana KPR ditahan bank penyalur')]
LIAB_LAIN = [('LIAB_KONTRAK_UNIT', _ry('LIAB_KONTRAK'), 'Liabilitas kontrak, uang muka pembeli'), ('UTANG_REFUND', _ry('UTANG_REFUND'), 'Utang pengembalian uang pembeli'),
             ('UTANG_KONTRAKTOR', _r('UTANG_KONTRAKTOR'), 'Utang kontraktor'), ('UTANG_RETENSI', _r('UTANG_RETENSI'), 'Utang retensi kontraktor'),
             ('PROVISI_GARANSI', _r('PROVISI_GARANSI'), 'Provisi garansi bangunan'), ('TAKSIRAN_BIAYA', _r('TAKSIRAN_BIAYA'), 'Taksiran biaya penyelesaian unit diserahkan')]
PL_LAIN = [('PDPT_HANGUS', _ry('PDPT_HANGUS'), 'Uang hangus dan akresi atas pembatalan')]
KEUANGAN_LAIN = [('AKRESI_UM', _ry('AKRESI'), 'Komponen pendanaan atas uang muka pembeli')]
TAMBAH = dict(aset_lancar_lain=ASET_LANCAR_LAIN, liab_lain=LIAB_LAIN, pl_lain=PL_LAIN, keuangan_lain=KEUANGAN_LAIN)
# baris tampilan (tidak dijumlah laporan): bunga dikapitalisasi sudah mengurangi beban keuangan lewat lengkapi (L2.IF.BUNGA_DIKAPITALISASI)
BARIS_INFO = [('BUNGA_KAP', 'L1.0.NOL - L2.E11.BUNGA_KAP_TOTAL', 'Bunga dikapitalisasi ke persediaan (info)')]

_bm = lambda x: f'BULAT(ABS(MIN(L1.0.NOL, {x})))'
BARIS = {
 # batas operasi (peringatan; cek memo registry dibulatkan)
 C+'UNIT_RENCANA': R(_bm('JUMLAH_r(JUMLAH_y(L2.E11.CEK_UNIT_RENCANA[r,y]))'), 'Unit terjual kumulatif di atas rencana tapak', tipe='CEK', satuan='unit'),
 C+'BANK_TANAH': R(_bm('JUMLAH_r(L2.E11.CEK_BANK_TANAH[r])'), 'Tanah cadangan dipindah melebihi saldo', tipe='CEK', satuan='m²'),
 C+'KEMBANG': R(_bm('JUMLAH_r(L2.E11.CEK_KEMBANG[r])'), 'Tanah ke real estat melebihi tanah dalam pengembangan', tipe='CEK', satuan='m²'),
 C+'TAKSIRAN': R(_bm('JUMLAH_r(L2.E11.CEK_TAKSIRAN_BIAYA[r])'), 'Taksiran biaya penyelesaian di atas sisa biaya proyek', tipe='CEK'),
 C+'KAP_BUNGA': R(_bm('L2.E11.CEK_KAP_BUNGA'), 'Bunga dikapitalisasi di atas bunga pinjaman', tipe='CEK'),
 C+'KOMISI_L1': R('BULAT(ABS(JUMLAH_c(L2.E11.CEK_KOMISI_L1[c])))', 'Komisi lapis umum di kelas penjualan unit (ganda dengan komisi dikapitalisasi)', tipe='CEK'),
 # hitungan
 C+'OVH': R('BULAT(ABS(L2.E11.CEK_ALOKASI))', 'Cek pool overhead proyek = dikapitalisasi + tidak terserap', tipe='CEK'),
 C+'REKON_PDPT': R('BULAT(ABS(L1.15.PENDAPATAN - JUMLAH_c(L2.E11.IF_PDPT_NETO[c]) - L2.E11.IF_PDPT_SAMPINGAN + L2.E11.IF_PDPT_INTERNAL))', 'Cek pendapatan laporan = ekspor engine', tipe='CEK'),
 C+'REKON_HPP': R('BULAT(ABS(L1.15.HPP - L2.E11.IF_HPP + L2.E11.IF_PDPT_INTERNAL))', 'Cek beban pokok laporan = ekspor engine', tipe='CEK'),
 C+'REKON_SEDIA': R('BULAT(ABS(L1.90.N_TANAH_CADANGAN + L1.90.N_TANAH_KEMBANG + L1.90.N_REAL_ESTAT + L1.90.N_CAD_NRV - L2.E11.IF_SALDO_PERSEDIAAN))',
                    'Cek persediaan laporan = ekspor engine', tipe='CEK'),
 C+'REKON_ASET': R('BULAT(ABS(L1.90.N_UM_LAHAN + L1.90.N_UM_KONTR + L1.90.N_ASET_KONTRAK_UNIT + L1.90.N_ASET_KOMISI + L1.90.N_KPR_TAHAN - L2.E11.IF_ASET_OPS_LAIN))',
                   'Cek aset operasi lain = ekspor engine', tipe='CEK'),
 C+'REKON_LIAB': R('BULAT(ABS(L1.90.N_LIAB_KONTRAK_UNIT + L1.90.N_UTANG_REFUND + L1.90.N_UTANG_KONTRAKTOR + L1.90.N_UTANG_RETENSI + L1.90.N_PROVISI_GARANSI'
                   ' + L1.90.N_TAKSIRAN_BIAYA - L2.E11.IF_LIAB_OPS_LAIN))', 'Cek liabilitas operasi lain = ekspor engine', tipe='CEK'),
 C+'REKON_LAIN': R('BULAT(ABS(L1.90.PDPT_HANGUS - L2.E11.IF_PL_LAIN))', 'Cek laba rugi lain = ekspor engine', tipe='CEK'),
 C+'REKON_KEUANGAN': R('BULAT(ABS(L1.90.AKRESI_UM - L2.E11.IF_BEBAN_KEUANGAN))', 'Cek beban keuangan = ekspor engine', tipe='CEK'),
 C+'REKON_JUAL': R('BULAT(ABS(L1.90.AMORT_KOMISI - L2.E11.IF_BEBAN_JUAL_ENGINE))', 'Cek beban penjualan engine = ekspor engine', tipe='CEK'),
}
POOL_DASAR = ['PERIZINAN', 'KEAMANAN', 'ASURANSI', 'PEML_LOKASI']

BLOK = {
 'Asumsi': [
  ('RENCANA TAPAK DAN TIPE UNIT', [E+'KANAL_Y', E+'UNIT_RENCANA', E+'LUAS_JUAL', E+'LUAS_TANAH_UNIT']),
  ('PENJUALAN, SERAH TERIMA, DAN PEMBANGUNAN UNIT', [E+'PESAN_UNIT', E+'PPJB_UNIT', E+'BATAL_UNIT', E+'SERAH_RENCANA', E+'MULAI_UNIT', E+'SELESAI_UNIT']),
  ('HARGA, UANG MUKA, DAN KPR', [E+'HARGA_UNIT', E+'TANDA_JADI', E+'DP_AWAL', E+'ANGSURAN', E+'KPR_PCT', E+'TAHAN_PCT', E+'LEPAS_TAHAN_PCT', E+'HANGUS_PCT', E+'BAYAR_REFUND_PCT',
                                 E+'TARIF_DISKONTO', E+'PORSI_UM_PANJANG', E+'SEPANJANG', E+'TARIF_FINAL', E+'PORSI_INTERNAL']),
  ('TANAH', [E+'TANAH_BELI_M2', E+'HARGA_TANAH_M2', E+'BPHTB_PCT', E+'IZIN_TANAH', E+'BAYAR_UM_LAHAN', E+'KE_KEMBANG_M2']),
  ('KONTRAKTOR DAN ESTIMASI BIAYA', [E+'NILAI_KONTRAK_B', E+'PROGRES_B', E+'NILAI_KONTRAK_P', E+'PROGRES_P', E+'RETENSI_PCT', E+'LEPAS_RETENSI_PCT', E+'BAYAR_UM_KONTR',
                                     E+'POTONG_PCT', E+'HARI_BAYAR_KONTR', E+'SISA_BIAYA', E+'AKTIF_PCT']),
  ('KOMISI, GARANSI, NILAI REALISASI, DAN KAWASAN', [E+'KOMISI_PCT_E', E+'GARANSI_UNIT', E+'PAKAI_GARANSI_PCT', E+'NRV_UNIT', E+'IURAN_UNIT', E+'BEBAN_KAWASAN']),
  ('OVERHEAD PROYEK, BAGIAN DASAR PER BULAN', [E + 'POOL_' + x + '_DASAR' for x in POOL_DASAR] + [E+'POOL_VAR_PCT', E+'JAM_ORANG_R', E+'JAM_MESIN_R', E+'LUAS_LOKASI',
                                                                                             E+'KAP_NORMAL_M2']),
 ],
 'Penjualan': [
  ('KALENDER DAN INDEKS', ['L1.1.HARI_KAL', 'L1.1.HARI_KERJA', 'L1.1.IDX_INFL', 'L1.1.IDX_UPAH']),
  ('UNIT TERJUAL DAN SERAH TERIMA', [E+'PESAN_EF', E+'S0_TERJUAL', E+'S0_PPJB', E+'JADI_SIAP', B(E+'SERAH_UNIT', tebal=1), E+'STOK_TERJUAL', E+'STOK_PPJB', E+'STOK_BANGUN',
                                     E+'STOK_SELESAI', E+'UNIT_JADI_BLM', E+'KUM_JUAL', E+'KUM_SERAH', E+'R_SERAH', E+'R_BATAL']),
  ('UANG MUKA PEMBELI DAN KOMPONEN PENDANAAN', [E+'PEN_UM', E+'UM_LEPAS_SERAH', E+'UM_LEPAS_BATAL', B(E+'UM_KUM', tebal=1), E+'AKRESI', E+'AKRESI_LEPAS_SERAH',
                                               E+'AKRESI_LEPAS_BATAL', E+'AKRESI_KUM']),
  ('PENDAPATAN', [E+'HARGA_BP', E+'KUM_TAGIH_K', E+'PCT_SELESAI', E+'PDPT_NOM_TITIK', E+'KUM_PDPT_WAKTU', E+'PDPT_WAKTU', E+'PDPT_NOMINAL', B(E+'PDPT_PROPERTI', tebal=1),
                  E+'PDPT_IURAN']),
  ('KPR, PENAGIHAN, DAN POSISI KONTRAK', [E+'KPR_GROSS', E+'KPR_TAHAN_BARU', E+'KPR_CAIR', E+'PELEPASAN_TAHAN', B(E+'KPR_TAHAN_SALDO', tebal=1), E+'TAGIHAN_SISA', E+'KAS_DITERIMA',
                                          E+'NETO_FLOW', E+'NETO_KONTRAK', B(E+'ASET_KONTRAK', tebal=1), B(E+'LIAB_KONTRAK', tebal=1)]),
  ('PEMBATALAN', [E+'REFUND', B(E+'UTANG_REFUND', tebal=1), E+'PDPT_HANGUS']),
  ('KOMISI DAN GARANSI', [E+'KOMISI_TIMBUL', E+'AMORT_KOMISI', B(E+'ASET_KOMISI', tebal=1), E+'BEBAN_GARANSI', B(E+'PROVISI_GARANSI', tebal=1)]),
  ('PPH FINAL', [E+'PPH_FINAL_R', E+'PPH_FINAL_BATAL', E+'PPH_FINAL_SETOR_R', E+'KOREKSI_R']),
 ],
 'Proyek': [
  ('TANAH CADANGAN DAN TANAH DALAM PENGEMBANGAN', [E+'NILAI_TANAH', E+'BPHTB', E+'NILAI_PEROLEHAN', E+'UM_PAKAI', B(E+'UM_LAHAN', tebal=1), E+'BANK_M2', E+'BANK_RATA',
                                                  E+'KE_KEMBANG_RP', B(E+'BANK_RP', tebal=1), E+'KE_RE_M2', E+'KEMBANG_M2', E+'KE_RE_RP', B(E+'KEMBANG_RP', tebal=1)]),
  ('KONTRAKTOR', [E+'TAGIHAN_B', E+'TAGIHAN_P', E+'RETENSI_TAHAN', B(E+'UTANG_RETENSI', tebal=1), E+'POTONG_UM_KONTR', B(E+'UM_KONTR', tebal=1), B(E+'UTANG_KONTRAKTOR', tebal=1)]),
  ('BUNGA DIKAPITALISASI', [E+'PCT_TERJUAL', E+'DASAR_BUNGA', E+'TARIF_BUNGA_EF', E+'BUNGA_POTENSI', B(E+'BUNGA_KAP_TOTAL', tebal=1), E+'BUNGA_KAP_PENGURANG', E+'BUNGA_KAP_R']),
  ('OVERHEAD PROYEK', [E+'VOL_OUTPUT_R', E+'POOL_SDM_L', E+'POOL_SDM_TL', E+'POOL_STAF', E+'POOL_PENY'] + [E + 'POOL_' + x for x in POOL_DASAR] +
                      [B(E+'POOL_NILAI', tebal=1), E+'POOL_TUNAI', E+'POOL_VAR', E+'POOL_TETAP', E+'FAKTOR_SERAP', E+'TETAP_DISERAP', E+'OVH_TAK_SERAP', E+'DRIVER_R', E+'ALOKASI',
                       B(E+'OVH_KAPITAL', tebal=1), E+'OVH_KAP_PENGURANG', B(E+'IDLE', tebal=1)]),
  ('BIAYA PROYEK DAN PERSEDIAAN REAL ESTAT', [E+'BIAYA_TERJADI', E+'KUM_BIAYA', E+'EST_BIAYA', E+'NILAI_JUAL_REL', E+'BIAYA_ALOKASI', E+'BIAYA_M2', E+'BIAYA_UNIT', E+'RE_M2',
                                              E+'RE_NETO', B(E+'RE_RP', tebal=1), B(E+'TAKSIRAN_BIAYA', tebal=1)]),
  ('BEBAN POKOK DAN PENURUNAN NILAI', [E+'HPP_TITIK', E+'KUM_HPP_WAKTU', B(E+'HPP_PROPERTI', tebal=1), E+'CAD_TARGET', E+'BEBAN_NRV_R', B(E+'CAD_NRV', tebal=1)]),
 ],
}
_awal_kuantitas = ['STOK_TERJUAL', 'STOK_PPJB', 'STOK_BANGUN', 'STOK_SELESAI', 'KUM_JUAL', 'KUM_SERAH', 'BANK_M2', 'KEMBANG_M2', 'RE_M2']
_awal_memo = ['UM_KUM', 'AKRESI_KUM', 'KUM_TAGIH_K', 'KUM_PDPT_WAKTU', 'KUM_HPP_WAKTU', 'TAGIHAN_SISA', 'NETO_KONTRAK', 'RE_NETO', 'KUM_BIAYA']
SISIP = [
 ('Asumsi', 'SALDO AWAL', 'AWAL:L1.14.CKPN_SALDO', SW(*[E + x for x in 'BANK_RP KEMBANG_RP RE_RP CAD_NRV UM_LAHAN UM_KONTR ASET_KONTRAK ASET_KOMISI KPR_TAHAN_SALDO'.split()])),
 ('Asumsi', 'SALDO AWAL', 'AWAL:L1.12.AKRUAL', SW(*[E + x for x in 'LIAB_KONTRAK UTANG_REFUND UTANG_KONTRAKTOR UTANG_RETENSI PROVISI_GARANSI TAKSIRAN_BIAYA'.split()])),
 ('Asumsi', 'SALDO AWAL', None, SW(*[E + x for x in _awal_kuantitas + _awal_memo])),
 ('Cek', 'BATAS OPERASI', '^', [C + x for x in 'UNIT_RENCANA BANK_TANAH KEMBANG TAKSIRAN KAP_BUNGA KOMISI_L1'.split()]),
 ('Cek', 'HITUNGAN', '^', [C + x for x in 'OVH REKON_PDPT REKON_HPP REKON_SEDIA REKON_ASET REKON_LIAB REKON_LAIN REKON_KEUANGAN REKON_JUAL'.split()]),
]
CEK_MEMO = [E + x for x in 'CEK_UNIT_RENCANA CEK_BANK_TANAH CEK_KEMBANG CEK_TAKSIRAN_BIAYA CEK_KAP_BUNGA CEK_KOMISI_L1 CEK_ALOKASI'.split()]
SISIP_BLOK = [('Cek', 'BATAS OPERASI', ('CEK ENGINE PROPERTI TANPA PEMBULATAN', CEK_MEMO))]    # cek memo registry apa adanya; versi bulat di atas
URUT_SHEET = ['Asumsi', 'Penjualan', 'Proyek', 'SDM dan Beban', 'Aset dan Utang', 'MK dan Pajak', 'Laba Rugi', 'Neraca', 'Arus Kas', 'Unit Economics', 'Cek']
URUT_BLOK = {'Asumsi': ['SKENARIO', 'KALENDER DAN INDEKS', 'RENCANA TAPAK DAN TIPE UNIT', 'PENJUALAN, SERAH TERIMA, DAN PEMBANGUNAN UNIT', 'HARGA, UANG MUKA, DAN KPR', 'TANAH',
                        'KONTRAKTOR DAN ESTIMASI BIAYA', 'KOMISI, GARANSI, NILAI REALISASI, DAN KAWASAN', 'OVERHEAD PROYEK, BAGIAN DASAR PER BULAN', 'SDM',
                        'BEBAN JUAL DAN UMUM', 'ASET TETAP DAN SEWA', 'PENDANAAN', 'MODAL KERJA', 'PAJAK', 'SALDO AWAL']}

SATUKAN = {E+'PORSI_BERSAMA': 1}                                  # paket satu engine: seluruh biaya bersama milik engine ini
BULANAN = {E+'PESAN_UNIT', E+'PPJB_UNIT', E+'BATAL_UNIT', E+'SERAH_RENCANA', E+'MULAI_UNIT', E+'SELESAI_UNIT', E+'TANAH_BELI_M2', E+'IZIN_TANAH', E+'BAYAR_UM_LAHAN',
           E+'KE_KEMBANG_M2', E+'PROGRES_B', E+'PROGRES_P', E+'BAYAR_UM_KONTR', E+'SISA_BIAYA', E+'AKTIF_PCT', E+'BEBAN_KAWASAN', E+'JAM_ORANG_R', E+'JAM_MESIN_R',
           E+'LUAS_LOKASI', E+'HARGA_UNIT'}
JUDUL = {'Penjualan': 'PENJUALAN UNIT, UANG MUKA, DAN SERAH TERIMA', 'Proyek': 'TANAH, PEMBANGUNAN, DAN PERSEDIAAN REAL ESTAT'}
_m2, _d4 = '#,##0', '0.0000'
FORMAT = {E+'BANK_M2': _m2, E+'KEMBANG_M2': _m2, E+'RE_M2': _m2, E+'KE_RE_M2': _m2, E+'R_SERAH': _d4, E+'R_BATAL': _d4, E+'PCT_SELESAI': _d4, E+'PCT_TERJUAL': _d4,
          E+'FAKTOR_SERAP': _d4, E+'TARIF_BUNGA_EF': '0.000000', E+'DRIVER_R': '#,##0'}
_akhir = _awal_kuantitas + ['UNIT_JADI_BLM', 'UM_KUM', 'AKRESI_KUM', 'KUM_TAGIH_K', 'KUM_PDPT_WAKTU', 'KUM_HPP_WAKTU', 'NETO_KONTRAK', 'RE_NETO', 'KUM_BIAYA', 'EST_BIAYA', 'CAD_TARGET']
_kosong = ['S0_TERJUAL', 'S0_PPJB', 'JADI_SIAP', 'NILAI_JUAL_REL', 'BIAYA_ALOKASI', 'DASAR_BUNGA', 'DRIVER_R', 'FAKTOR_SERAP']
TOTAL = dict({E + x: 'akhir' for x in _akhir}, **{E + x: '' for x in _kosong})
TOTAL.update({E+'KE_RE_M2': 'jumlah', C+'UNIT_RENCANA': 'jumlah', C+'BANK_TANAH': 'jumlah', C+'KEMBANG': 'jumlah', C+'TAKSIRAN': 'jumlah', C+'KAP_BUNGA': 'jumlah',
              C+'KOMISI_L1': 'jumlah'})
LABEL = {
 E+'PESAN_EF': 'Unit dipesan (setelah skenario volume)', E+'S0_TERJUAL': 'Unit terjual belum serah, sebelum serah', E+'S0_PPJB': 'Unit PPJB belum serah, sebelum serah',
 E+'NETO_KONTRAK': 'Posisi kontrak neto (aset +, liabilitas -)', E+'RE_NETO': 'Posisi neto persediaan real estat', E+'POOL_NILAI': 'Nilai pool overhead proyek',
 E+'DRIVER_R': 'Basis alokasi pool per proyek', E+'ALOKASI': 'Pool dialokasikan ke proyek',
 'AWAL:'+E+'BANK_RP': 'Persediaan tanah cadangan', 'AWAL:'+E+'KEMBANG_RP': 'Persediaan tanah dalam pengembangan', 'AWAL:'+E+'RE_RP': 'Persediaan real estat',
 'AWAL:'+E+'CAD_NRV': 'Cadangan penurunan nilai real estat', 'AWAL:'+E+'UM_LAHAN': 'Uang muka pembelian tanah', 'AWAL:'+E+'UM_KONTR': 'Uang muka kepada kontraktor',
 'AWAL:'+E+'ASET_KONTRAK': 'Aset kontrak penjualan unit', 'AWAL:'+E+'ASET_KOMISI': 'Aset biaya memperoleh kontrak', 'AWAL:'+E+'KPR_TAHAN_SALDO': 'Dana KPR ditahan bank',
 'AWAL:'+E+'LIAB_KONTRAK': 'Liabilitas kontrak penjualan unit', 'AWAL:'+E+'UTANG_REFUND': 'Utang pengembalian uang pembeli', 'AWAL:'+E+'UTANG_KONTRAKTOR': 'Utang kontraktor',
 'AWAL:'+E+'UTANG_RETENSI': 'Utang retensi kontraktor', 'AWAL:'+E+'PROVISI_GARANSI': 'Provisi garansi bangunan', 'AWAL:'+E+'TAKSIRAN_BIAYA': 'Taksiran biaya penyelesaian',
}
