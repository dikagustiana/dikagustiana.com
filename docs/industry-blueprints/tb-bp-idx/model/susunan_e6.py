"""Susunan workbook, bagian ENGINE E6 (armada dan trip): untuk paket yang memakai E6 sebagai satu-satunya engine.

Isi: sheet Penjualan (armada, layanan, pendapatan) dan Operasi (jarak, input operasi, servis, aset kelolaan, upah awak,
pool biaya armada, beban pokok), isian engine di sheet Asumsi, baris engine untuk rangka tiga laporan, dan cek engine.
Tidak menyebut lapis khusus. Blok yang belum disusun: penjualan ke engine lain (porsi internal), harga input valuta asing,
pool berbasis luas, varians terhadap GL dan semua pembanding aktual (register unit, hari jalan aktual, pemakaian GL, aset GL).
Cek rekonsiliasi (REKON) membandingkan baris laporan dengan ekspor engine di registry, sehingga blok yang belum disusun tetapi
dihidupkan paket kelihatan di sheet Cek; baris yang belum ditempatkan menghentikan pembangkit dan disebut barisnya.
"""
from susunan_umum import A, C, B, R, SW
E = 'L2.E6.'

# ---------- baris engine untuk rangka tiga laporan (susunan_umum.rangka dan susunan_umum_tambah.lengkapi)
PENDAPATAN = [('PDPT', 'JUMLAH_c(L2.E6.PDPT_NETO[v,c])', 'Pendapatan sewa dan layanan', 'v')]
BEBAN_POKOK = [('HPP', 'L2.E6.HPP[v]', 'Beban pokok layanan', 'v'), ('IDLE', 'L2.E6.IDLE', 'Kapasitas armada menganggur', ''),
               ('VARIANS', 'L2.E6.VARIANS', 'Varians beban pokok terhadap GL', '')]
PERSEDIAAN = [('N_BAHAN', 'JUMLAH_m(L2.E6.SALDO_BAHAN[m])', 'Persediaan input operasi')]
BEBAN_JUAL_LAIN = [('JUAL_KHUSUS', 'JUMLAH_c(L2.E6.BEBAN_JUAL_LAIN[c])', 'Beban penjualan khusus')]
ASET_LANCAR_LAIN = [('KASBON', 'L2.E6.KASBON_SALDO', 'Uang muka operasional awak'), ('PIUTANG_KLAIM', 'L2.E6.PIUTANG_KLAIM', 'Piutang klaim kerusakan')]
PL_LAIN = [('KLAIM_PULIH', 'JUMLAH_v(L2.E6.KLAIM_PULIH[v])', 'Klaim kerusakan yang pulih'), ('LABA_LEPAS_UNIT', 'JUMLAH_v(L2.E6.LABA_LEPAS[v])', 'Laba (rugi) pelepasan unit kelolaan')]
ASET_TETAP_LAIN = [('DOCKING', 'JUMLAH_v(L2.E6.DOCKING_SALDO[v])', 'Perawatan besar dikapitalisasi'), ('UNIT_KELOLA', 'JUMLAH_v(L2.E6.ASET_UNIT_SALDO[v])', 'Unit armada kelolaan, nilai buku')]
INVESTASI_LAIN = [('DOCKING', 'L1.0.NOL - JUMLAH_v(L2.E6.DOCKING_BAYAR[v])', 'Pengeluaran perawatan besar'), ('BELI_UNIT', 'L1.0.NOL - JUMLAH_v(L2.E6.CAPEX_UNIT[v])', 'Pembelian unit armada'),
                  ('LEPAS_UNIT', 'JUMLAH_v(L2.E6.LEPAS_KELOLA[v] * L2.E6.HASIL_LEPAS_UNIT[v])', 'Hasil pelepasan unit armada')]
KAS_OPERASI_LAIN = [('LABA_LEPAS_UNIT', 'L1.0.NOL - L1.90.LABA_LEPAS_UNIT', 'Laba pelepasan unit armada')]
TAMBAH = dict(aset_lancar_lain=ASET_LANCAR_LAIN, pl_lain=PL_LAIN, aset_tetap_lain=ASET_TETAP_LAIN, investasi_lain=INVESTASI_LAIN, kas_operasi_lain=KAS_OPERASI_LAIN)

BARIS = {
 # memo sisa saldo pembuka: bulan pertama memakai saldo pembuka (pembangkit menerjemahkan BULAN_PERTAMA)
 # batas operasi
 C+'KAP': R('BULAT(MAKS(L2.E6.VOL_SENDIRI_V[v] - L2.E6.KAP_LAYANAN[v], L1.0.NOL))', 'Layanan armada sendiri di atas kapasitas', 'v', tipe='CEK', satuan='layanan'),
 C+'AWAK': R('BULAT(MAKS(JUMLAH_v(L2.E6.HC_V[v]) - L1.9.HC[k=LANGSUNG] - L2.E6.HC_HARIAN, L1.0.NOL))', 'Kebutuhan awak di atas orang tersedia', tipe='CEK', satuan='orang'),
 C+'LEPAS_KELOLA': R('BULAT(MAKS(L2.E6.LEPAS_KELOLA[v] - L2.E6.UNIT_LEPAS[v], L1.0.NOL))', 'Unit kelolaan dilepas di atas unit keluar armada', 'v', tipe='CEK', satuan='unit'),
 # hitungan
 C+'BAHAN': R('BULAT(ABS(L2.E6.SALDO_BAHAN[m] - L2.E6.STOK_UNIT[m] * L2.E6.HARGA_RATA[m]))', 'Cek persediaan input operasi', 'm', tipe='CEK'),
 C+'PAKAI': R('BULAT(ABS(JUMLAH_m(L2.E6.PAKAI_RP[m]) - JUMLAH_v(L2.E6.BEBAN_BBM[v] + L2.E6.BEBAN_BAHAN_AWAT[v] + L2.E6.BEBAN_INPUT_LAIN[v])))', 'Cek input dipakai = beban input per kelas', tipe='CEK'),
 C+'OVH': R('BULAT(ABS(JUMLAH_g(L2.E6.POOL_NILAI[g]) + L2.E6.POOL_GERAK_TOTAL - JUMLAH_v(L2.E6.OVH_ARMADA[v]) - L2.E6.IDLE))', 'Cek alokasi pool biaya armada', tipe='CEK'),
 C+'UPAH': R('BULAT(ABS(JUMLAH_v(L2.E6.UPAH_ARMADA[v]) - L1.9.BIAYA_SDM[k=LANGSUNG]))', 'Cek upah awak', tipe='CEK'),
 C+'REKON_PDPT': R('BULAT(ABS(L1.15.PENDAPATAN - JUMLAH_c(L2.E6.IF_PDPT_NETO[c])))', 'Cek pendapatan laporan = ekspor engine', tipe='CEK'),
 C+'REKON_HPP': R('BULAT(ABS(L1.15.HPP - L2.E6.IF_HPP))', 'Cek beban pokok laporan = ekspor engine', tipe='CEK'),
 C+'REKON_ASET': R('BULAT(ABS(L1.90.N_KASBON + L1.90.N_PIUTANG_KLAIM - L2.E6.IF_ASET_OPS_LAIN))', 'Cek aset operasi lain = ekspor engine', tipe='CEK'),
 C+'REKON_LIAB': R('BULAT(ABS(L2.E6.IF_LIAB_OPS_LAIN))', 'Cek liabilitas operasi lain engine kosong', tipe='CEK'),
 C+'REKON_LAIN': R('BULAT(ABS(L1.90.KLAIM_PULIH + L1.90.LABA_LEPAS_UNIT - L2.E6.IF_PL_LAIN))', 'Cek laba rugi lain = ekspor engine', tipe='CEK'),
 C+'REKON_ASET_TETAP': R('BULAT(ABS(L1.90.N_DOCKING + L1.90.N_UNIT_KELOLA - L2.E6.IF_ASET_TETAP_LAIN))', 'Cek aset tetap kelolaan = ekspor engine', tipe='CEK'),
 C+'REKON_INVESTASI': R('BULAT(ABS(L1.90.K_DOCKING + L1.90.K_BELI_UNIT + L1.90.K_LEPAS_UNIT + L2.E6.IF_CAPEX_LAIN - L2.E6.IF_PELEPASAN_LAIN))', 'Cek arus kas investasi engine = ekspor engine', tipe='CEK'),
 C+'REKON_PENY': R('BULAT(ABS(JUMLAH_v(L2.E6.DOCKING_AMORT[v] + L2.E6.PENY_UNIT[v]) - L2.E6.IF_PENY_LAIN))', 'Cek penyusutan aset kelolaan = ekspor engine', tipe='CEK'),
}
POOL_DASAR = ['IZIN', 'BENGKEL', 'TELEMATIKA', 'UTILITAS', 'RT']
POOL_GERAK = ['BENGKEL', 'UTILITAS']                             # pool bertarif per unit-hari siap
TARIF_POOL = [E + 'POOL_' + x + '_TARIF' for x in POOL_GERAK]

BLOK = {
 'Asumsi': [
  ('ARMADA DAN HARI SIAP', [E+'UNIT_BELI', E+'UNIT_LEPAS', E+'HARI_OFF', E+'HARI_LIBUR_JALAN', E+'LAYANAN_HARI', E+'KAP_MUATAN', E+'AWAK_UNIT', E+'HC_HARIAN']),
  ('LAYANAN DAN TARIF', [E+'VOL_LAYANAN', E+'SUBKON_PCT', E+'HARGA', E+'TAMBAHAN_UNIT', E+'JAM_LEWAT', E+'TARIF_JAM_LEWAT', E+'DISKON_PCT', E+'KLAIM_PCT', E+'PORSI_INTERNAL',
                         E+'BEBAN_JUAL_LAIN']),
  ('JARAK DAN BIAYA PERJALANAN', [E+'JARAK_LAYANAN', E+'KOSONG_PCT', E+'MUATAN_LAYANAN', E+'TARIF_TANGANI', E+'RUTE_LAYANAN', E+'UJ_LAYANAN', E+'HARI_KASBON', E+'TARIF_VENDOR']),
  ('INPUT OPERASI', [E+'STANDAR', E+'SELISIH_PAKAI', E+'HARGA_LOKAL', E+'HARGA_USD', E+'PORSI_ENERGI', E+'DIO_INPUT']),
  ('SERVIS, KERUSAKAN, DAN KLAIM', [E+'SERVIS_KM', E+'SERVIS_BULAN_UNIT', E+'DARURAT', E+'KLAIM_PULIH_PCT', E+'HARI_KLAIM']),
  ('ASET ARMADA KELOLAAN ENGINE', [E+'DOCKING_BAYAR', E+'INTERVAL_DOCKING', E+'DOCKING_SISA_UMUR', E+'HARGA_UNIT', E+'UMUR_UNIT', E+'UNIT_SISA_UMUR', E+'UNIT_LEPAS_KELOLA',
                                   E+'HASIL_LEPAS_UNIT']),
  ('UPAH AWAK', [E+'JAM_ORANG_LAYANAN', E+'PREMI_LAYANAN']),
  ('POOL BIAYA ARMADA, BAGIAN DASAR PER BULAN', [E+'PREMI_UNIT_TAHUN'] + [E + 'POOL_' + x + '_DASAR' for x in POOL_DASAR] + [E+'POOL_VAR_PCT', E+'KAP_NORMAL', E+'LUAS_ARMADA']),
  ('POOL BIAYA ARMADA MENGIKUTI UNIT-HARI SIAP', TARIF_POOL),
 ],
 'Penjualan': [
  ('KALENDER DAN INDEKS', ['L1.1.HARI_KAL', 'L1.1.HARI_KERJA', 'L1.1.IDX_INFL', 'L1.1.IDX_UPAH']),
  ('ARMADA', [E+'UNIT_TERSEDIA', B(E+'UNIT_AKHIR', tebal=1), E+'HARI_SIAP', B(E+'UNIT_HARI_SIAP', tebal=1), E+'KAP_LAYANAN', E+'HC_V', E+'HARI_ORANG']),
  ('VOLUME LAYANAN', [B(E+'VOL_BP', tebal=1), E+'VOL_SENDIRI', E+'VOL_SUBKON', E+'VOL_SENDIRI_V', E+'VOL_JUAL_V']),
  ('PENDAPATAN', [E+'HARGA_BP', E+'PDPT_KOTOR', E+'PDPT_TAMBAHAN', E+'PDPT_LEWAT', E+'DISKON', E+'KLAIM', B(E+'PDPT_NETO', tebal=1)]),
  ('UTILISASI ARMADA', [E+'HARI_JALAN', E+'UTILISASI', B(E+'UTIL_ARMADA', tebal=1), E+'HARI_MENGANGGUR', E+'HARI_OFF_TOTAL', E+'HARI_TUTUP']),
 ],
 'Operasi': [
  ('JARAK TEMPUH DAN BIAYA PERJALANAN', [E+'JARAK_MUAT', E+'JARAK_KOSONG', B(E+'JARAK_TOTAL', tebal=1), E+'MUATAN_EFEKTIF', E+'BEBAN_UJ', E+'BEBAN_RUTE', E+'BEBAN_TANGANI', E+'SEWA_VENDOR',
                                         E+'KASBON_SALDO']),
  ('PEMAKAIAN INPUT OPERASI', [E+'PAKAI_STD', E+'PAKAI', B(E+'PAKAI_M', tebal=1)]),
  ('MUTASI INPUT OPERASI', [E+'HARGA_INPUT', E+'STOK_TARGET', E+'BELI_UNIT', E+'STOK_UNIT', B(E+'BELI_RP', tebal=1), E+'HARGA_RATA', E+'PAKAI_RP', B(E+'SALDO_BAHAN', tebal=1)]),
  ('BEBAN INPUT PER KELAS', [E+'BIAYA_INPUT', E+'BEBAN_BBM', E+'BEBAN_BAHAN_AWAT', E+'BEBAN_INPUT_LAIN']),
  ('SERVIS, KERUSAKAN, DAN KLAIM', [E+'BEBAN_SERVIS', E+'KLAIM_PULIH', E+'PIUTANG_KLAIM']),
  ('PERAWATAN BESAR DIKAPITALISASI', [E+'DOCKING_BUKA_ASAL', E+'DOCKING_BUKA_AWAL', E+'DOCKING_AMORT_BUKA', E+'DOCKING_BUKA_AKHIR', E+'DOCKING_AMORT_BARU', B(E+'DOCKING_AMORT', tebal=1),
                                      B(E+'DOCKING_SALDO', tebal=1)]),
  ('UNIT ARMADA KELOLAAN ENGINE', [E+'CAPEX_UNIT', E+'LEPAS_KELOLA', E+'PORSI_LEPAS', E+'UNIT_KELOLA', E+'UNIT_LEPAS_LAMA', E+'BUKU_PER_UNIT', E+'BUKU_LEPAS', E+'LABA_LEPAS', E+'UNIT_BUKA_ASAL',
                                   E+'UNIT_BUKA_AWAL', E+'PENY_UNIT_BUKA', E+'UNIT_BUKA_AKHIR', E+'BRUTO_LEPAS', E+'BRUTO_BARU', E+'CAPEX_SUSUT', E+'PENY_UNIT_BARU', B(E+'PENY_UNIT', tebal=1), B(E+'ASET_UNIT_SALDO', tebal=1)]),
  ('UPAH AWAK', [E+'JAM_ORANG_HARIAN', E+'UPAH_VARIABEL', E+'UPAH_ARMADA', E+'UPAH_VAR_ARMADA']),
  ('POOL BIAYA ARMADA', [E+'POOL_NILAI'] + [E + 'POOL_' + x + '_GERAK' for x in POOL_GERAK] + [B(E+'POOL_GERAK_TOTAL', tebal=1), E+'POOL_TUNAI', E+'POOL_VAR', E+'POOL_TETAP',
                         E+'FAKTOR_SERAP', E+'TETAP_DISERAP', E+'IDLE', E+'ALOKASI', E+'OVH_GERAK', B(E+'OVH_ARMADA', tebal=1)]),
  ('BEBAN POKOK', [B(E+'HPP', tebal=1)]),
 ],
}
SISIP = [
 ('Asumsi', 'SALDO AWAL', 'AWAL:L1.14.CKPN_SALDO', SW(E+'UNIT_AKHIR', E+'STOK_UNIT', E+'SALDO_BAHAN', E+'KASBON_SALDO', E+'PIUTANG_KLAIM', E+'DOCKING_SALDO', E+'UNIT_KELOLA',
                                                      E+'ASET_UNIT_SALDO')),
 ('Unit Economics', 'BIAYA VARIABEL DAN TITIK IMPAS', '^', [E+'UPAH_VAR_ARMADA', E+'OVH_VAR_ARMADA', E+'HPP_VAR']),
 ('Cek', 'BATAS OPERASI', '^', [C + x for x in 'KAP AWAK LEPAS_KELOLA'.split()] + [E+'CEK_HARI_KLAIM']),
 ('Cek', 'HITUNGAN', '^', [C + x for x in 'BAHAN PAKAI OVH UPAH REKON_PDPT REKON_HPP REKON_ASET REKON_LIAB REKON_LAIN REKON_ASET_TETAP REKON_INVESTASI REKON_PENY'.split()]),
]
SISIP_BLOK = [
 ('Unit Economics', '^', ('PER UNIT-HARI SIAP', [E+'PDPT_HARI', E+'HPP_HARI', B(E+'MARGIN_HARI', tebal=1)])),
 ('Unit Economics', '^', ('PER LAYANAN', [E+'HARGA_NETO', E+'HPP_UNIT', B(E+'MARGIN_LAYANAN', tebal=1), E+'MARGIN_PCT'])),
]
URUT_SHEET = ['Asumsi', 'Penjualan', 'Operasi', 'SDM dan Beban', 'Aset dan Utang', 'MK dan Pajak', 'Laba Rugi', 'Neraca', 'Arus Kas', 'Unit Economics', 'Cek']
URUT_BLOK = {'Asumsi': ['SKENARIO', 'KALENDER DAN INDEKS', 'ARMADA DAN HARI SIAP', 'LAYANAN DAN TARIF', 'JARAK DAN BIAYA PERJALANAN', 'INPUT OPERASI', 'SERVIS, KERUSAKAN, DAN KLAIM',
                        'ASET ARMADA KELOLAAN ENGINE', 'UPAH AWAK', 'POOL BIAYA ARMADA, BAGIAN DASAR PER BULAN', 'POOL BIAYA ARMADA MENGIKUTI UNIT-HARI SIAP', 'SDM', 'BEBAN JUAL DAN UMUM',
                        'ASET TETAP DAN SEWA', 'PENDANAAN', 'MODAL KERJA', 'PAJAK', 'SALDO AWAL']}

SATUKAN = {E+'PORSI_BERSAMA': 1}                                  # paket satu engine: seluruh biaya bersama milik engine ini
LEBUR = {E+'DRIVER_ARMADA', E+'VARIANS'} | {E + 'POOL_' + x for x in POOL_GERAK}
HIDUP = set(TARIF_POOL)
BULANAN = {E+'BEBAN_JUAL_LAIN', E+'HARGA_LOKAL', E+'DARURAT', E+'DOCKING_BAYAR', E+'UNIT_BELI', E+'UNIT_LEPAS_KELOLA'} | set(TARIF_POOL)
JUDUL = {'Penjualan': 'ARMADA, LAYANAN, DAN PENDAPATAN', 'Operasi': 'BIAYA OPERASI ARMADA DAN BEBAN POKOK'}
FORMAT = {E+'UNIT_TERSEDIA': '#,##0.00', E+'UNIT_AKHIR': '#,##0.00', E+'UNIT_KELOLA': '#,##0.00', E+'LEPAS_KELOLA': '#,##0.00', E+'UNIT_LEPAS_LAMA': '#,##0.00', E+'HC_V': '#,##0.0',
          E+'VOL_BP': '#,##0.0', E+'VOL_SENDIRI': '#,##0.0', E+'VOL_SUBKON': '#,##0.0', E+'VOL_SENDIRI_V': '#,##0.0', E+'VOL_JUAL_V': '#,##0.0', E+'HARI_JALAN': '#,##0.0',
          E+'HARI_MENGANGGUR': '#,##0.0', E+'UNIT_HARI_SIAP': '#,##0.0', E+'KAP_LAYANAN': '#,##0.0', E+'HARI_ORANG': '#,##0.0', E+'HARI_OFF_TOTAL': '#,##0.0', E+'HARI_TUTUP': '#,##0.0',
          E+'HARGA_RATA': '#,##0.00', E+'HARGA_INPUT': '#,##0.00', E+'STANDAR': '0.0000', E+'STOK_UNIT': '#,##0.00', E+'STOK_TARGET': '#,##0.00', E+'BELI_UNIT': '#,##0.00',
          E+'PAKAI_STD': '#,##0.00', E+'PAKAI': '#,##0.00', E+'PAKAI_M': '#,##0.00', E+'JARAK_MUAT': '#,##0', E+'JARAK_TOTAL': '#,##0', E+'JARAK_KOSONG': '#,##0',
          E+'MUATAN_EFEKTIF': '0.0', E+'AWAK_UNIT': '0.00', E+'LAYANAN_HARI': '0.00', E+'HARI_SIAP': '0.0', E+'FAKTOR_SERAP': '0.0000', E+'JAM_LEWAT': '0.00',
          E+'JAM_ORANG_LAYANAN': '0.00', E+'JAM_ORANG_HARIAN': '#,##0.0', E+'BUKU_PER_UNIT': '#,##0', E+'HARGA_NETO': '#,##0', E+'HPP_UNIT': '#,##0', E+'MARGIN_LAYANAN': '#,##0',
          E+'PDPT_HARI': '#,##0', E+'HPP_HARI': '#,##0', E+'MARGIN_HARI': '#,##0'}
_jumlah = 'VOL_BP VOL_SENDIRI VOL_SUBKON VOL_SENDIRI_V VOL_JUAL_V HARI_JALAN HARI_MENGANGGUR UNIT_HARI_SIAP KAP_LAYANAN HARI_ORANG HARI_OFF_TOTAL HARI_TUTUP JARAK_MUAT JARAK_TOTAL JARAK_KOSONG ' \
          'PAKAI_STD PAKAI PAKAI_M BELI_UNIT LEPAS_KELOLA UNIT_LEPAS_LAMA JAM_ORANG_HARIAN'.split()
_rumus = 'UTILISASI UTIL_ARMADA HARGA_NETO HPP_UNIT MARGIN_LAYANAN MARGIN_PCT PDPT_HARI HPP_HARI MARGIN_HARI'.split()
_kosong = 'UNIT_TERSEDIA HC_V HARI_SIAP HARGA_BP MUATAN_EFEKTIF HARGA_INPUT HARGA_RATA STOK_TARGET FAKTOR_SERAP BUKU_PER_UNIT DOCKING_BUKA_ASAL DOCKING_BUKA_AWAL UNIT_BUKA_ASAL ' \
          'UNIT_BUKA_AWAL HARGA_LOKAL PORSI_LEPAS'.split()
TOTAL = dict({E + x: 'jumlah' for x in _jumlah}, **{E + x: 'rumus' for x in _rumus}, **{E + x: '' for x in _kosong})
TOTAL.update({E+'CEK_HARI_KLAIM': 'jumlah', E+'UNIT_AKHIR': 'akhir', E+'UNIT_KELOLA': 'akhir', E+'STOK_UNIT': 'akhir', E+'DOCKING_BUKA_AKHIR': 'akhir', E+'UNIT_BUKA_AKHIR': 'akhir', E+'BRUTO_LEPAS': 'jumlah', E+'BRUTO_BARU': 'akhir', E+'CAPEX_SUSUT': 'jumlah',
              C+'KAP': 'jumlah', C+'LEPAS_KELOLA': 'jumlah', C+'AWAK': ''})
LABEL = {
 E+'POOL_BENGKEL_TARIF': 'Pemeliharaan pool dan bengkel per unit-hari siap', E+'POOL_UTILITAS_TARIF': 'Utilitas pool per unit-hari siap',
 E+'POOL_NILAI': 'Nilai pool, bagian dasar', E+'POOL_GERAK_TOTAL': 'Jumlah pool mengikuti unit-hari siap', E+'OVH_GERAK': 'Pool mengikuti unit-hari siap per kelas',
 E+'POOL_BENGKEL_GERAK': 'Pemeliharaan pool dan bengkel, mengikuti unit-hari siap', E+'POOL_UTILITAS_GERAK': 'Utilitas pool, mengikuti unit-hari siap',
 E+'HARGA_LOKAL': 'Harga beli input operasi', E+'VOL_BP': 'Volume layanan', E+'KASBON_SALDO': 'Uang muka operasional awak, saldo',
 'AWAL:'+E+'UNIT_AKHIR': 'Unit armada', 'AWAL:'+E+'STOK_UNIT': 'Stok input operasi', 'AWAL:'+E+'UNIT_KELOLA': 'Unit kelolaan engine',
}
