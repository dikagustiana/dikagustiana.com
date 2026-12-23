"""Susunan workbook, bagian ENGINE E5 (penjualan kapasitas per satuan waktu): untuk paket yang memakai E5 sebagai satu-satunya engine.

Isi: sheet Penjualan dan Operasi, isian engine di sheet Asumsi, baris engine untuk rangka tiga laporan, dan cek engine.
Tidak menyebut lapis khusus. Blok yang belum disusun: sewa garis lurus, insentif kontrak, properti
investasi, seluruh blok konsesi, konten tayang, varians terhadap GL, harga bahan valas. Cek rekonsiliasi (REKON) membandingkan
baris laporan dengan ekspor engine di registry, sehingga pembangkit berhenti dan menyebut barisnya bila paket menghidupkan
blok yang belum disusun.
"""
from susunan_umum import A, C, B, R, SW
E = 'L2.E5.'

# ---------- baris engine untuk rangka tiga laporan (susunan_umum.rangka)
PENDAPATAN = [('PDPT', 'JUMLAH_c(L2.E5.PDPT_NETO[t,c])', 'Pendapatan kapasitas', 't'), ('LAYANAN', 'JUMLAH_c(L2.E5.PDPT_LAYANAN[q,c])', 'Pendapatan layanan tambahan', 'q')]
BEBAN_POKOK = [('HPP', 'L2.E5.HPP_T[t]', 'Beban pokok kapasitas', 't'), ('HPP_LAYANAN', 'L2.E5.HPP_Q[q]', 'Beban pokok layanan tambahan', 'q'),
               ('IDLE', 'L2.E5.IDLE', 'Kapasitas menganggur', '')]
PERSEDIAAN = [('N_BAHAN', 'JUMLAH_m(L2.E5.SALDO_BAHAN[m])', 'Persediaan bahan habis pakai')]
BEBAN_JUAL_LAIN = [('JUAL_KHUSUS', 'JUMLAH_c(L2.E5.BEBAN_JUAL_LAIN[c])', 'Beban penjualan khusus')]
# pos engine di luar rangka dasar; penggabungnya ada di susunan paket (kode menjadi id L1.90.<kode>, liabilitas L1.90.N_<kode>)
ASET_LANCAR_LAIN = [('N_ASET_KONTRAK', 'JUMLAH_c(L2.E5.ASET_KONTRAK[c])', 'Pendapatan masih harus ditagih')]
LIAB_LAIN = [('MUKA_PLG', 'JUMLAH_c(L2.E5.SALDO_MUKA[c])', 'Pendapatan diterima di muka'), ('DEPOSIT', 'JUMLAH_c(L2.E5.SALDO_DEPOSIT[c])', 'Uang jaminan pelanggan'),
             ('PUNGUT', 'JUMLAH_c(L2.E5.SALDO_PUNGUT[c])', 'Utang pungutan atas nama pihak ketiga')]      # pungutan: nol dan tidak tampil bila PUNGUT_PCT kosong
PL_LAIN = [('PDPT_DEPOSIT', 'JUMLAH_c(L2.E5.PDPT_DEPOSIT[c])', 'Uang jaminan pelanggan hangus')]

BARIS = {
 # batas operasi
 C+'KAP': R('BULAT(MAKS(JUMLAH_c(L2.E5.TAGIH[t,c]) - L2.E5.KAP_BULAN[t], L1.0.NOL))', 'Unit-waktu ditagih di atas kapasitas', 't', tipe='CEK', satuan='unit-waktu'),
 C+'TOLAK': R('BULAT(JUMLAH_c(L2.E5.DITOLAK[t,c]))', 'Permintaan ditolak karena penuh', 't', tipe='CEK', satuan='unit-waktu'),
 C+'MUKA': R('BULAT(MAKS(L2.E5.DIAKUI_MUKA[c] - L2.E5.PDPT_NETO_KANAL[c], L1.0.NOL))', 'Pembayaran di muka diperhitungkan di atas pendapatan', 'c', tipe='CEK'),
 C+'JAM_ORANG': R('BULAT(MAKS(JUMLAH_t(L2.E5.JAM_ORANG_T[t]) - L2.E5.JAM_ORANG_TERSEDIA, L1.0.NOL))', 'Jam orang di atas yang tersedia', tipe='CEK', satuan='jam'),
 # hitungan
 C+'BAHAN': R('BULAT(ABS(L2.E5.SALDO_BAHAN[m] - L2.E5.STOK_UNIT[m] * L2.E5.HARGA_RATA[m]))', 'Cek persediaan bahan', 'm', tipe='CEK'),
 C+'OVH': R('BULAT(ABS(JUMLAH_g(L2.E5.POOL_NILAI[g]) + L2.E5.POOL_GERAK_TOTAL - JUMLAH_t(L2.E5.OVH_T[t]) - L2.E5.IDLE))', 'Cek alokasi overhead', tipe='CEK'),
 C+'UPAH': R('BULAT(ABS(JUMLAH_t(L2.E5.UPAH_T[t]) - L1.9.BIAYA_SDM[k=LANGSUNG]))', 'Cek upah langsung', tipe='CEK'),
 C+'TERJUAL': R('BULAT(ABS(JUMLAH_c(L2.E5.PERMINTAAN_BP[t,c]) - JUMLAH_c(L2.E5.TERJUAL[t,c]) - JUMLAH_c(L2.E5.DITOLAK[t,c])))', 'Cek permintaan = terjual + ditolak', 't', tipe='CEK', satuan='unit-waktu'),
 C+'REKON_PDPT': R('BULAT(ABS(L1.15.PENDAPATAN - JUMLAH_c(L2.E5.IF_PDPT_NETO[c])))', 'Cek pendapatan laporan = ekspor engine', tipe='CEK'),
 C+'REKON_HPP': R('BULAT(ABS(L1.15.HPP - L2.E5.IF_HPP))', 'Cek beban pokok laporan = ekspor engine', tipe='CEK'),
 C+'REKON_ASET': R('BULAT(ABS(L1.90.N_ASET_KONTRAK - L2.E5.IF_ASET_OPS_LAIN))', 'Cek aset operasi lain = ekspor engine', tipe='CEK'),
 C+'REKON_LIAB': R('BULAT(ABS(L1.90.N_MUKA_PLG + L1.90.N_DEPOSIT + L1.90.N_PUNGUT - L2.E5.IF_LIAB_OPS_LAIN))', 'Cek liabilitas operasi lain = ekspor engine', tipe='CEK'),
 C+'REKON_LAIN': R('BULAT(ABS(L1.90.PDPT_DEPOSIT - L2.E5.IF_PL_LAIN))', 'Cek laba rugi lain = ekspor engine', tipe='CEK'),
}
POOL_DASAR = 'LISTRIK AIR PEML_ALAT PEML_BANG KEBERSIHAN MUTU ASURANSI'.split()
POOL_GERAK = ['LISTRIK', 'AIR', 'PEML_ALAT']                      # pool bertarif (tambal_gerak.py)
TARIF_POOL = [E + 'POOL_' + x + '_TARIF' for x in POOL_GERAK]

BLOK = {
 'Asumsi': [
  ('KAPASITAS', [E+'UNIT_FISIK', E+'UNIT_TUTUP', E+'HARI_TUTUP', E+'PUTARAN', E+'LUAS_UNIT', E+'OKUPANSI_NORMAL']),
  ('PERMINTAAN DAN TARIF', [E+'PERMINTAAN', E+'MIN_TAGIH', E+'TARIF', E+'DISKON_PCT', E+'KLAIM_PCT']),
  ('LAYANAN TAMBAHAN', [E+'INTENSITAS', E+'TARIF_LAYANAN']),
  ('PEMBAYARAN DI MUKA, UANG JAMINAN, DAN PENAGIHAN', [E+'TERIMA_MUKA', E+'MASA_MUKA', E+'DEPOSIT_TERIMA', E+'DEPOSIT_KEMBALI', E+'DEPOSIT_POTONG', E+'PUNGUT_PCT', E+'HARI_BELUM_TAGIH', E+'BEBAN_JUAL_LAIN']),
  ('JAM ORANG DAN JAM ALAT', [E+'JAM_ORANG_UNIT', E+'JAM_ALAT_UNIT', E+'JAM_ORANG_HARI', E+'HC_HARIAN']),
  ('BAHAN DAN ENERGI', [E+'RESEP_UNIT', E+'RESEP_LAYANAN', E+'HARGA_LOKAL', E+'DIO_BAHAN', E+'ENERGI_UNIT', E+'ENERGI_UNIT_Q', E+'HARGA_ENERGI']),
  ('OVERHEAD OPERASI, BAGIAN DASAR PER BULAN', [E + 'POOL_' + x + '_DASAR' for x in POOL_DASAR] + [E+'POOL_VAR_PCT']),
  ('OVERHEAD OPERASI MENGIKUTI KEGIATAN', TARIF_POOL),
 ],
 'Penjualan': [
  ('KALENDER DAN INDEKS', ['L1.1.HARI_KAL', 'L1.1.HARI_KERJA', 'L1.1.IDX_INFL', 'L1.1.IDX_UPAH']),
  ('KAPASITAS', [E+'UNIT_TERSEDIA', E+'HARI_JUAL', B(E+'KAP_BULAN', tebal=1), E+'LUAS_T']),
  ('PERMINTAAN DAN OKUPANSI', [E+'PERMINTAAN_BP', B(E+'TERJUAL', tebal=1), E+'DITOLAK', E+'VOL_OUTPUT_T', E+'OKUPANSI', E+'OKUPANSI_TOTAL', E+'TOLAK_PCT', B(E+'TAGIH', tebal=1)]),
  ('PENDAPATAN KAPASITAS', [E+'PDPT_KOTOR', E+'DISKON', E+'KLAIM', B(E+'PDPT_NETO', tebal=1), E+'TARIF_NETO', E+'REVPAR']),
  ('LAYANAN TAMBAHAN', [E+'VOL_LAYANAN', E+'VOL_LAYANAN_Q', B(E+'PDPT_LAYANAN', tebal=1)]),
  ('PENDAPATAN PER KANAL', [B(E+'PDPT_NETO_KANAL', tebal=1)]),
  ('PEMBAYARAN DI MUKA, UANG JAMINAN, DAN ASET KONTRAK', [E+'DIAKUI_MUKA', B(E+'SALDO_MUKA', tebal=1), B(E+'SALDO_DEPOSIT', tebal=1), B(E+'ASET_KONTRAK', tebal=1)]),
  ('PUNGUTAN ATAS NAMA PIHAK KETIGA', [E+'PUNGUT', E+'SETOR_PUNGUT', B(E+'SALDO_PUNGUT', tebal=1)]),
 ],
 'Operasi': [
  ('JAM ORANG DAN JAM ALAT', [E+'JAM_ORANG_T', E+'JAM_MESIN_T', E+'HC_BUTUH', E+'JAM_ORANG_TERSEDIA']),
  ('PEMAKAIAN BAHAN', [E+'PAKAI_UNIT', E+'PAKAI_LAYANAN', E+'PAKAI_M']),
  ('MUTASI BAHAN', [E+'HARGA_BAHAN', E+'STOK_TARGET', E+'BELI_UNIT', E+'STOK_UNIT', E+'BELI_RP', E+'HARGA_RATA', E+'PAKAI_RP', B(E+'SALDO_BAHAN', tebal=1)]),
  ('UPAH LANGSUNG DAN ENERGI', [E+'UPAH_VARIABEL', E+'UPAH_T', E+'ENERGI_T', E+'ENERGI_Q']),
  ('OVERHEAD OPERASI', [E+'POOL_NILAI'] + [E + 'POOL_' + x + '_GERAK' for x in POOL_GERAK] + [B(E+'POOL_GERAK_TOTAL', tebal=1), E+'POOL_TUNAI', E+'POOL_VAR', E+'POOL_TETAP', E+'FAKTOR_SERAP',
                         E+'TETAP_DISERAP', E+'IDLE', E+'ALOKASI', E+'OVH_GERAK', B(E+'OVH_T', tebal=1)]),
  ('BEBAN POKOK', [E+'BIAYA_BAHAN_T', E+'BIAYA_BAHAN_Q', B(E+'HPP_T', tebal=1), B(E+'HPP_Q', tebal=1)]),
 ],
}
SISIP = [
 ('Asumsi', 'SDM', 'L1.9.TARIF_JAM_HARIAN', [E+'TARIF_BORONG', E+'TARIF_BORONG_Q']),
 ('Asumsi', 'SALDO AWAL', 'AWAL:L1.14.CKPN_SALDO', SW(E+'STOK_UNIT', E+'SALDO_BAHAN', E+'ASET_KONTRAK')),
 ('Asumsi', 'SALDO AWAL', 'AWAL:L1.12.AKRUAL', SW(E+'SALDO_MUKA', E+'SALDO_DEPOSIT', E+'SALDO_PUNGUT')),
 ('Unit Economics', 'BIAYA VARIABEL DAN TITIK IMPAS', '^', [E+'OVH_VAR_T', E+'HPP_VAR_T', E+'HPP_VAR_Q']),
 ('Cek', 'BATAS OPERASI', '^', [C + x for x in 'KAP TOLAK MUKA JAM_ORANG'.split()]),
 ('Cek', 'HITUNGAN', '^', [C + x for x in 'BAHAN OVH UPAH TERJUAL REKON_PDPT REKON_HPP REKON_ASET REKON_LIAB REKON_LAIN'.split()]),
]
SISIP_BLOK = [
 ('Unit Economics', '^', ('PER UNIT-WAKTU TERJUAL', [E+'BIAYA_TERJUAL', B(E+'MARGIN_T', tebal=1), E+'MARGIN_PCT', E+'BIAYA_TERSEDIA'])),
]
URUT_SHEET = ['Asumsi', 'Penjualan', 'Operasi', 'SDM dan Beban', 'Aset dan Utang', 'MK dan Pajak', 'Laba Rugi', 'Neraca', 'Arus Kas', 'Unit Economics', 'Cek']
URUT_BLOK = {'Asumsi': ['SKENARIO', 'KALENDER DAN INDEKS', 'KAPASITAS', 'PERMINTAAN DAN TARIF', 'LAYANAN TAMBAHAN', 'PEMBAYARAN DI MUKA, UANG JAMINAN, DAN PENAGIHAN', 'JAM ORANG DAN JAM ALAT',
                        'BAHAN DAN ENERGI', 'OVERHEAD OPERASI, BAGIAN DASAR PER BULAN', 'OVERHEAD OPERASI MENGIKUTI KEGIATAN', 'SDM', 'BEBAN JUAL DAN UMUM', 'ASET TETAP DAN SEWA', 'PENDANAAN',
                        'MODAL KERJA', 'PAJAK', 'SALDO AWAL']}

SATUKAN = {E+'PORSI_BERSAMA': 1}                                  # paket satu engine: seluruh biaya bersama milik engine ini
LEBUR = {E+'TARIF_BP', E+'TARIF_LAYANAN_BP', E+'DRIVER_T', E+'UPAH_VAR_T', E+'PDPT_DEPOSIT', E+'VARIANS'} | {E + 'POOL_' + x for x in POOL_GERAK}
HIDUP = set(TARIF_POOL)
BULANAN = {E+'PERMINTAAN', E+'UNIT_TUTUP', E+'HARI_TUTUP', E+'TERIMA_MUKA', E+'DEPOSIT_TERIMA', E+'DEPOSIT_KEMBALI', E+'DEPOSIT_POTONG', E+'BEBAN_JUAL_LAIN', E+'HARGA_LOKAL'}
JUDUL = {'Penjualan': 'KAPASITAS, PENJUALAN, DAN PENAGIHAN', 'Operasi': 'OPERASI DAN BEBAN POKOK'}
FORMAT = {E+'HARGA_RATA': '#,##0.00', E+'PUTARAN': '0.00', E+'JAM_ORANG_HARI': '0', E+'HC_HARIAN': '0', E+'MASA_MUKA': '0', E+'STOK_UNIT': '#,##0.00', E+'STOK_TARGET': '#,##0.00',
          E+'BELI_UNIT': '#,##0.00', E+'PAKAI_UNIT': '#,##0.00', E+'PAKAI_LAYANAN': '#,##0.00', E+'PAKAI_M': '#,##0.00', E+'LUAS_UNIT': '#,##0.00', E+'HC_BUTUH': '#,##0.0',
          E+'JAM_ORANG_UNIT': '0.0000', E+'JAM_ALAT_UNIT': '0.0000'}
_jumlah = 'KAP_BULAN PERMINTAAN PERMINTAAN_BP TERJUAL DITOLAK TAGIH VOL_OUTPUT_T VOL_LAYANAN VOL_LAYANAN_Q PAKAI_UNIT PAKAI_LAYANAN PAKAI_M BELI_UNIT'.split()
_rumus = 'OKUPANSI OKUPANSI_TOTAL TOLAK_PCT TARIF_NETO REVPAR BIAYA_TERJUAL BIAYA_TERSEDIA MARGIN_T MARGIN_PCT'.split()
TOTAL = dict({E + x: 'jumlah' for x in _jumlah}, **{E + x: 'rumus' for x in _rumus})
TOTAL.update({E+'UNIT_TERSEDIA': '', E+'LUAS_T': '', E+'HC_BUTUH': '', E+'STOK_UNIT': 'akhir', E+'STOK_TARGET': '', E+'HARGA_BAHAN': '', E+'UNIT_TUTUP': '', E+'HARI_TUTUP': '',
              C+'KAP': 'jumlah', C+'TOLAK': 'jumlah', C+'TERJUAL': 'jumlah'})
LABEL = {
 E+'POOL_LISTRIK_TARIF': 'Listrik dan energi fasilitas per jam alat', E+'POOL_AIR_TARIF': 'Air dan utilitas fasilitas per unit-waktu terjual', E+'POOL_PEML_ALAT_TARIF': 'Pemeliharaan peralatan per jam alat',
 E+'POOL_NILAI': 'Nilai pool, bagian dasar', E+'POOL_GERAK_TOTAL': 'Jumlah overhead mengikuti kegiatan', E+'OVH_GERAK': 'Overhead mengikuti kegiatan per tipe',
 E+'POOL_LISTRIK_GERAK': 'Listrik dan energi fasilitas, mengikuti jam alat', E+'POOL_AIR_GERAK': 'Air dan utilitas fasilitas, mengikuti unit-waktu terjual', E+'POOL_PEML_ALAT_GERAK': 'Pemeliharaan peralatan, mengikuti jam alat',
 E+'HARGA_LOKAL': 'Harga beli bahan', E+'DIAKUI_MUKA': 'Pembayaran di muka diperhitungkan', E+'VOL_OUTPUT_T': 'Unit-waktu terjual per tipe', E+'JAM_MESIN_T': 'Jam alat per tipe',
 'AWAL:'+E+'STOK_UNIT': 'Stok bahan',
}


# ---------- blok PILIHAN: konsesi jasa (hak konsesi, aset keuangan konsesi, campuran), bagi hasil, liabilitas dan provisi konsesi,
# kompensasi, denda, dan biaya layanan pembayaran (bagian BLOK_* engine yang menyebut dimensi o dan BIAYA_PEMBAYARAN). Paket lain tidak berubah.
# Pakai di susunan paket:
#   rangka = U.rangka(E5.PENDAPATAN + E5.PENDAPATAN_KONSESI, E5.BEBAN_POKOK + E5.BEBAN_POKOK_KONSESI, E5.PERSEDIAAN, E5.BEBAN_JUAL_LAIN)
#   n, sisip, blok, lain = perluas(rangka_baris, E5.ASET_LANCAR_LAIN + E5.ASET_LANCAR_KONSESI, E5.LIAB_LAIN + E5.LIAB_KONSESI, E5.PL_LAIN + E5.PL_KONSESI)
#   E5.konsesi_luas(rangka_baris, n, sisip)        # hak dan aset keuangan konsesi di aset tidak lancar, akresi dan bunga dikapitalisasi, penambahan hak
#   U.gabung(U, rangka, E5, luas, E5.KONSESI, KHUSUS)
# Blok konten tayang, properti investasi, sewa garis lurus, dan insentif kontrak tetap belum disusun: REKON di bawah menyebutnya bila hidup.
PENDAPATAN_KONSESI = [('PDPT_KONSTR', 'L2.E5.PDPT_KONSTRUKSI[o]', 'Pendapatan konstruksi konsesi', 'o'), ('PDPT_KOMP', 'L2.E5.KLAIM_KOMPENSASI[o]', 'Pendapatan kompensasi dan subsidi', 'o')]
BEBAN_POKOK_KONSESI = [('BEBAN_KONSTR', 'L2.E5.BIAYA_KONSTRUKSI[o]', 'Beban konstruksi konsesi', 'o'), ('AMORT_HAK', 'L2.E5.AMORT_HAK[o]', 'Amortisasi hak konsesi', 'o'),
                       ('BAGI_HASIL', 'L2.E5.BAGI_HASIL[o]', 'Bagi hasil kepada pemberi konsesi', 'o'), ('PEML_PERIODIK', 'L2.E5.TAMBAH_PROVISI[o]', 'Pemeliharaan periodik (provisi)', 'o'),
                       ('BIAYA_BAYAR', 'L2.E5.BIAYA_PEMBAYARAN[c]', 'Biaya layanan pembayaran', 'c')]
ASET_LANCAR_KONSESI = [('N_PIUT_KOMP', 'JUMLAH_o(L2.E5.SALDO_PIUT_KOMP[o])', 'Piutang kompensasi pemberi konsesi')]
LIAB_KONSESI = [('UTANG_KONTRAKTOR', 'JUMLAH_o(L2.E5.UTANG_KONTRAKTOR[o])', 'Utang kontraktor konsesi'), ('UTANG_BAGI', 'JUMLAH_o(L2.E5.SALDO_UTANG_BAGI[o])', 'Utang bagi hasil kepada pemberi konsesi'),
                ('LIAB_KONS', 'JUMLAH_o(L2.E5.SALDO_LIAB_KONS[o])', 'Liabilitas konsesi kepada pemberi konsesi'), ('PROVISI_KONS', 'JUMLAH_o(L2.E5.SALDO_PROVISI[o])', 'Provisi pemeliharaan besar')]
PL_KONSESI = [('BUNGA_EFEKTIF', 'JUMLAH_o(L2.E5.BUNGA_EFEKTIF[o])', 'Bunga efektif aset keuangan konsesi'), ('DENDA', 'L1.0.NOL - JUMLAH_o(L2.E5.BEBAN_DENDA[o])', 'Denda pelayanan')]


def konsesi_luas(b, n, sisip):
    """Tambahan ke hasil `perluas` untuk blok konsesi. b = baris `rangka`; n dan sisip dari `perluas` diubah di tempat.
    Hak konsesi dan aset keuangan konsesi masuk aset tidak lancar (aset keuangan tetap berarus kas operasi, sama dengan ekspor engine);
    akresi liabilitas dan provisi menambah, bunga dikapitalisasi mengurangi beban keuangan; penambahan hak menjadi arus kas investasi."""
    n[A+'N_HAK'] = R('JUMLAH_o(L2.E5.SALDO_HAK[o])', 'Hak pengusahaan konsesi')
    n[A+'N_PIUT_KONS'] = R('JUMLAH_o(L2.E5.SALDO_PIUT_KONS[o])', 'Aset keuangan konsesi')
    n[A+'N_TAKLANCAR'] = dict(n[A+'N_TAKLANCAR'], rumus=n[A+'N_TAKLANCAR']['rumus'] + ' + L1.90.N_HAK + L1.90.N_PIUT_KONS')
    n[A+'K_PIUT_KONS'] = R('AWAL(L1.90.N_PIUT_KONS) - L1.90.N_PIUT_KONS', 'Aset keuangan konsesi')
    n['L1.15.AK_OPERASI'] = dict(n['L1.15.AK_OPERASI'], rumus=n['L1.15.AK_OPERASI']['rumus'] + ' + L1.90.K_PIUT_KONS')
    n[A+'AKRESI_LIAB'] = R('JUMLAH_o(L2.E5.AKRESI_LIAB[o])', 'Akresi liabilitas konsesi')
    n[A+'AKRESI_PROVISI'] = R('JUMLAH_o(L2.E5.AKRESI_PROVISI[o])', 'Akresi provisi pemeliharaan besar')
    n[A+'BUNGA_KAP'] = R('L1.0.NOL - JUMLAH_o(L2.E5.BUNGA_KAPITAL[o])', 'Dikurangi: bunga dikapitalisasi ke hak konsesi')
    n['L1.15.KEUANGAN'] = dict(n['L1.15.KEUANGAN'], rumus=n['L1.15.KEUANGAN']['rumus'] + ' + L1.90.AKRESI_LIAB + L1.90.AKRESI_PROVISI + L1.90.BUNGA_KAP')
    n[A+'K_HAK'] = R('L1.0.NOL - JUMLAH_o(L2.E5.TAMBAH_HAK[o])', 'Penambahan hak konsesi')
    n['L1.15.AK_INVESTASI'] = dict(rumus=b['L1.15.AK_INVESTASI']['rumus'] + ' + L1.90.K_HAK')
    sisip += [('Neraca', 'ASET', A+'N_ROU', [A+'N_HAK', A+'N_PIUT_KONS']),
              ('Laba Rugi', 'KEUANGAN', A+'BUNGA_SEWA', [A+'AKRESI_LIAB', A+'AKRESI_PROVISI', A+'BUNGA_KAP']),
              ('Arus Kas', 'OPERASI', A+'K_N_PIUT_KOMP', [A+'K_PIUT_KONS']),
              ('Arus Kas', 'INVESTASI', A+'K_LEPAS', [A+'K_HAK'])]


_ko = lambda x: f'JUMLAH_o(L2.E5.{x}[o])'
KONSESI = dict(
 BARIS={
  C+'REKON_ASET': R('BULAT(ABS(L1.90.N_ASET_KONTRAK + L1.90.N_PIUT_KOMP + L1.90.N_PIUT_KONS - L2.E5.IF_ASET_OPS_LAIN))', 'Cek aset operasi lain = ekspor engine', tipe='CEK'),
  C+'REKON_LIAB': R('BULAT(ABS(L1.90.N_MUKA_PLG + L1.90.N_DEPOSIT + L1.90.N_PUNGUT + L1.90.N_UTANG_KONTRAKTOR + L1.90.N_UTANG_BAGI + L1.90.N_LIAB_KONS + L1.90.N_PROVISI_KONS'
                    ' - L2.E5.IF_LIAB_OPS_LAIN))', 'Cek liabilitas operasi lain = ekspor engine', tipe='CEK'),
  C+'REKON_LAIN': R('BULAT(ABS(L1.90.PDPT_DEPOSIT + L1.90.BUNGA_EFEKTIF + L1.90.DENDA - L2.E5.IF_PL_LAIN))', 'Cek laba rugi lain = ekspor engine', tipe='CEK'),
  C+'REKON_KEUANGAN': R('BULAT(ABS(L1.90.AKRESI_LIAB + L1.90.AKRESI_PROVISI - L2.E5.IF_BEBAN_KEUANGAN) + ABS(L1.90.BUNGA_KAP + L2.E5.IF_BUNGA_DIKAPITALISASI))',
                        'Cek beban keuangan dan bunga dikapitalisasi = ekspor engine', tipe='CEK'),
  C+'REKON_HAK': R('BULAT(ABS(L1.90.N_HAK - L2.E5.IF_ASET_TETAP_LAIN) + ABS(L1.90.K_HAK + L2.E5.IF_CAPEX_LAIN))', 'Cek hak konsesi dan penambahannya = ekspor engine', tipe='CEK'),
  C+'REKON_AMORT': R('BULAT(ABS(L1.15.PENY_TOTAL - JUMLAH_a(L1.11.PENY[a]) - JUMLAH_l(L1.12.PENY_ROU[l]) - ' + _ko('AMORT_HAK') + '))', 'Cek amortisasi hak dalam penyusutan', tipe='CEK'),
  C+'KONSESI_KANAL': R('BULAT(ABS(JUMLAH_c(L2.E5.PDPT_KONSTRUKSI_C[c]) - ' + _ko('PDPT_KONSTRUKSI') + ') + ABS(JUMLAH_c(L2.E5.PDPT_KOMP_C[c]) - ' + _ko('KLAIM_KOMPENSASI') + '))',
                       'Porsi kanal konstruksi dan kompensasi tidak utuh', tipe='CEK'),
  C+'KONSESI_KOMISI': R('BULAT(JUMLAH_c(MIN(L1.8.KOMISI[c], L2.E5.PDPT_KONSTRUKSI_C[c] + L2.E5.PDPT_KOMP_C[c])))', 'Komisi kanal atas pendapatan konstruksi atau kompensasi', tipe='CEK'),
  C+'KONSESI_MODE': R('BULAT(ABS(JUMLAH_o(L2.E5.SALDO_PIUT_KONS[o: L2.E5.MODE_KONSESI=ASET_TAKBERWUJUD])) + ABS(JUMLAH_o(L2.E5.SALDO_HAK[o: L2.E5.MODE_KONSESI=ASET_KEUANGAN])))',
                      'Saldo tidak sesuai model akuntansi konsesi', tipe='CEK'),
  C+'KONSESI_NEGATIF': R('BULAT(ABS(MIN(L1.0.NOL, L2.E5.SALDO_HAK[o])) + ABS(MIN(L1.0.NOL, L2.E5.SALDO_PROVISI[o])))', 'Hak atau provisi konsesi negatif', 'o', tipe='CEK'),
  C+'KONSESI_AKHIR': R('BULAT(ABS((L2.E5.SALDO_HAK[o] + L2.E5.SALDO_PIUT_KONS[o] + L2.E5.SALDO_LIAB_KONS[o]) * L2.E5.AKHIR_MASA[o]))', 'Saldo konsesi belum habis di akhir masa', 'o', tipe='CEK'),
  C+'KONSESI_BUNGA_KAP': R('BULAT(MAKS(' + _ko('BUNGA_KAPITAL') + ' - JUMLAH_f(L1.12.BUNGA[f]), L1.0.NOL))', 'Bunga dikapitalisasi di atas bunga pinjaman', tipe='CEK'),
 },
 BLOK={
  'Asumsi': [('KONSESI', [E+'MODE_KONSESI', E+'PORSI_DIJAMIN', E+'BIAYA_KONSTRUKSI', E+'MARGIN_KONSTRUKSI', E+'PORSI_KANAL_KONSTR', E+'HARI_BAYAR_KONTRAKTOR', E+'TARIF_KAPITAL',
                          E+'KEWAJIBAN_KONSESI', E+'PORSI_LALIN', E+'SISA_LALIN', E+'SISA_BULAN', E+'PORSI_GARIS_LURUS', E+'TARIF_EFEKTIF', E+'TERIMA_KETERSEDIAAN', E+'PCT_BAGI',
                          E+'TARIF_AKRESI_LIAB', E+'BAYAR_KONSESI', E+'ESTIMASI_PEML', E+'SIKLUS_BULAN', E+'DISKONTO_PROVISI', E+'PAKAI_PROVISI', E+'KLAIM_KOMPENSASI',
                          E+'PORSI_KANAL_KOMP', E+'TERIMA_KOMPENSASI', E+'HARI_PELANGGARAN', E+'DENDA_HARI', E+'PCT_BIAYA_BAYAR'])],
  'Konsesi': [
   ('KONSTRUKSI', [B(E+'PDPT_KONSTRUKSI', tebal=1), E+'PDPT_KONSTRUKSI_C', B(E+'UTANG_KONTRAKTOR', tebal=1), E+'BUNGA_KAPITAL', E+'TAMBAH_HAK', E+'TAMBAH_PIUT']),
   ('HAK KONSESI', [E+'LALIN_PERIODE', E+'AMORT_HAK', B(E+'SALDO_HAK', tebal=1)]),
   ('ASET KEUANGAN KONSESI', [E+'BUNGA_EFEKTIF', B(E+'SALDO_PIUT_KONS', tebal=1)]),
   ('BAGI HASIL DAN LIABILITAS KONSESI', [E+'BAGI_HASIL', E+'SETOR_BAGI', B(E+'SALDO_UTANG_BAGI', tebal=1), E+'AKRESI_LIAB', B(E+'SALDO_LIAB_KONS', tebal=1)]),
   ('PROVISI PEMELIHARAAN BESAR', [E+'TAMBAH_PROVISI', E+'AKRESI_PROVISI', B(E+'SALDO_PROVISI', tebal=1)]),
   ('KOMPENSASI, DENDA, DAN BIAYA PEMBAYARAN', [E+'PDPT_KOMP_C', B(E+'SALDO_PIUT_KOMP', tebal=1), E+'BEBAN_DENDA', E+'BIAYA_PEMBAYARAN']),
  ],
 },
 SISIP=[
  ('Asumsi', 'SALDO AWAL', 'AWAL:'+E+'ASET_KONTRAK', SW(E+'SALDO_PIUT_KONS', E+'SALDO_PIUT_KOMP', E+'SALDO_HAK')),
  ('Asumsi', 'SALDO AWAL', 'AWAL:'+E+'SALDO_PUNGUT', SW(E+'UTANG_KONTRAKTOR', E+'SALDO_UTANG_BAGI', E+'SALDO_LIAB_KONS', E+'SALDO_PROVISI')),
  ('Cek', 'BATAS OPERASI', None, [C + x for x in 'KONSESI_KANAL KONSESI_KOMISI KONSESI_MODE KONSESI_NEGATIF KONSESI_AKHIR KONSESI_BUNGA_KAP'.split()]),
  ('Cek', 'HITUNGAN', None, [C+'REKON_KEUANGAN', C+'REKON_HAK', C+'REKON_AMORT']),
 ],
 URUT_SHEET=['Asumsi', 'Penjualan', 'Operasi', 'Konsesi', 'SDM dan Beban', 'Aset dan Utang', 'MK dan Pajak', 'Laba Rugi', 'Neraca', 'Arus Kas', 'Unit Economics', 'Cek'],
 URUT_BLOK={'Asumsi': URUT_BLOK['Asumsi'][:URUT_BLOK['Asumsi'].index('SDM')] + ['KONSESI'] + URUT_BLOK['Asumsi'][URUT_BLOK['Asumsi'].index('SDM'):]},
 JUDUL={'Konsesi': 'KONSESI JASA'},
 LEBUR={E+'AKHIR_MASA', E+'BLOK_HPP', E+'BLOK_HPP_VAR', E+'BLOK_OVH_TUNAI', E+'BLOK_ASET_OPS', E+'BLOK_LIAB_OPS', E+'BLOK_PL_LAIN', E+'BLOK_BEBAN_KEU', E+'BLOK_ASET_TETAP',
        E+'BLOK_CAPEX', E+'BLOK_PENY', E+'BLOK_BUNGA_KAP', E+'BLOK_PPN_MASUKAN'},
 BULANAN={E+'BIAYA_KONSTRUKSI', E+'KEWAJIBAN_KONSESI', E+'SISA_LALIN', E+'SISA_BULAN', E+'TERIMA_KETERSEDIAAN', E+'BAYAR_KONSESI', E+'PAKAI_PROVISI', E+'KLAIM_KOMPENSASI',
          E+'TERIMA_KOMPENSASI', E+'HARI_PELANGGARAN'},
 FORMAT={E+'SISA_BULAN': '0', E+'SIKLUS_BULAN': '0', E+'HARI_PELANGGARAN': '0', E+'HARI_BAYAR_KONTRAKTOR': '0', E+'LALIN_PERIODE': '#,##0'},
 TOTAL={E+'SISA_LALIN': '', E+'SISA_BULAN': '', E+'LALIN_PERIODE': 'jumlah', C+'KONSESI_NEGATIF': 'jumlah', C+'KONSESI_AKHIR': 'jumlah'},
 LABEL={E+'PDPT_KONSTRUKSI_C': 'Pendapatan konstruksi per kanal', E+'PDPT_KOMP_C': 'Pendapatan kompensasi per kanal', E+'LALIN_PERIODE': 'Lalu lintas periode milik konsesi',
        'AWAL:'+E+'UTANG_KONTRAKTOR': 'Utang kontraktor konsesi'},
)

# ---------- blok sewa garis lurus, insentif kontrak, dan properti investasi (pilihan; paket yang mengisi TARIF_SELISIH, INSENTIF_BAYAR, atau
# CAPEX_PROPERTI dan saldo properti, misal pusat belanja dan perkantoran sewa). Paket lain tidak berubah. Pakai di susunan paket: rangka dengan
# PENDAPATAN + PENDAPATAN_SEWA, perluas(..., ASET_LANCAR_LAIN + ASET_LANCAR_SEWA, ...), lalu baris dan sisip dari properti(baris rangka + perluas)
# ikut lapis perluasan, dan U.gabung(U, rangka, E5, luas, E5.SEWA, KHUSUS). Isian engine yang diisi lapis khusus tidak tampil di sini.
PENDAPATAN_SEWA = [('INSENTIF', 'L1.0.NOL - JUMLAH_c(L2.E5.INSENTIF_AMORT[c])', 'Amortisasi insentif sewa', '')]
ASET_LANCAR_SEWA = [('N_SEWA_GL', 'JUMLAH_c(L2.E5.SALDO_SEWA_GL[c])', 'Aset sewa garis lurus'), ('N_INSENTIF', 'JUMLAH_c(L2.E5.SALDO_INSENTIF[c])', 'Insentif sewa ditangguhkan')]


def properti(b):
    """Dari baris rangka yang sudah diperluas `b`: properti investasi engine di aset tidak lancar dan perolehannya di arus kas investasi.
    Mengembalikan (baris, sisip) untuk lapis perluasan."""
    n = {A+'N_PROPERTI': R('L2.E5.SALDO_PROPERTI', 'Properti investasi'), A+'K_PROPERTI': R('L1.0.NOL - L2.E5.CAPEX_PROPERTI', 'Perolehan properti investasi'),
         A+'N_TAKLANCAR': dict(b[A+'N_TAKLANCAR'], rumus=b[A+'N_TAKLANCAR']['rumus'] + ' + ' + A+'N_PROPERTI'),
         'L1.15.AK_INVESTASI': dict(b['L1.15.AK_INVESTASI'], rumus=b['L1.15.AK_INVESTASI']['rumus'] + ' + ' + A+'K_PROPERTI')}
    return n, [('Neraca', 'ASET', A+'N_ADP', [A+'N_PROPERTI']), ('Arus Kas', 'INVESTASI', A+'K_CAPEX', [A+'K_PROPERTI'])]


SEWA = dict(
 BARIS={
  C+'REKON_ASET': R('BULAT(ABS(L1.90.N_ASET_KONTRAK + L1.90.N_SEWA_GL + L1.90.N_INSENTIF - L2.E5.IF_ASET_OPS_LAIN))', 'Cek aset operasi lain = ekspor engine', tipe='CEK'),
  C+'REKON_PROPERTI': R('BULAT(ABS(L1.90.N_PROPERTI - L2.E5.IF_ASET_TETAP_LAIN))', 'Cek properti investasi = ekspor engine', tipe='CEK'),
  C+'REKON_CAPEX_PROPERTI': R('BULAT(ABS(L1.90.K_PROPERTI + L2.E5.IF_CAPEX_LAIN))', 'Cek perolehan properti investasi = ekspor engine', tipe='CEK'),
 },
 SISIP=[
  ('Asumsi', 'PERMINTAAN DAN TARIF', E+'TARIF', [E+'TARIF_SELISIH']),
  ('Asumsi', 'PEMBAYARAN DI MUKA, UANG JAMINAN, DAN PENAGIHAN', None, [E+'INSENTIF_BAYAR', E+'MASA_INSENTIF', E+'CAPEX_PROPERTI']),
  ('Asumsi', 'SALDO AWAL', 'AWAL:'+E+'ASET_KONTRAK', SW(E+'SALDO_SEWA_GL', E+'SALDO_INSENTIF', E+'SALDO_PROPERTI')),
  ('Cek', 'HITUNGAN', None, [C+'REKON_PROPERTI', C+'REKON_CAPEX_PROPERTI']),
 ],
 SISIP_BLOK=[('Penjualan', 'PEMBAYARAN DI MUKA, UANG JAMINAN, DAN ASET KONTRAK', ('SEWA GARIS LURUS, INSENTIF, DAN PROPERTI INVESTASI', [
  E+'SELISIH_SEWA', B(E+'SALDO_SEWA_GL', tebal=1), E+'INSENTIF_AMORT', B(E+'SALDO_INSENTIF', tebal=1), B(E+'SALDO_PROPERTI', tebal=1)]))],
 BULANAN={E+'INSENTIF_BAYAR', E+'CAPEX_PROPERTI'},
 LABEL={E+'SELISIH_SEWA': 'Sewa diakui di atas (di bawah) tagihan', E+'INSENTIF_AMORT': 'Amortisasi insentif sewa', 'AWAL:'+E+'SALDO_SEWA_GL': 'Aset sewa garis lurus',
        'AWAL:'+E+'SALDO_INSENTIF': 'Insentif sewa ditangguhkan', 'AWAL:'+E+'SALDO_PROPERTI': 'Properti investasi'},
)

# ---------- KONSESI dan SEWA dipakai bersama (temuan OPS-76). Ekspor engine memuat keduanya: IF_ASET_TETAP_LAIN = SALDO_PROPERTI + hak,
# IF_CAPEX_LAIN = CAPEX_PROPERTI + penambahan hak. REKON_HAK (hak saja) dan REKON_PROPERTI/REKON_CAPEX_PROPERTI (properti saja) masing-masing
# menyala sebesar bagian blok lain. Bila dua blok dipakai: REKON_HAK diganti satu cek gabungan, dua cek properti dibuang.
# Multi-engine: susunan_multi.spek(E5, 'KONSESI', 'SEWA') memakainya otomatis. Paket satu engine: `KS, SK = E5.konsesi_sewa()` lalu
# U.gabung(U, rangka, E5, luas, KS, SK, KHUSUS) sebagai pengganti E5.KONSESI dan E5.SEWA (rangka memakai konsesi_luas dan properti).
# Paket yang memakai satu blok saja tidak berubah.
REKON_PROPERTI = [C+'REKON_PROPERTI', C+'REKON_CAPEX_PROPERTI']


def konsesi_sewa(konsesi=None, sewa=None):
    """Salinan (KONSESI, SEWA) untuk paket yang memakai kedua blok: cek hak dan properti digabung, lihat komentar di atas."""
    konsesi, sewa = konsesi or KONSESI, sewa or SEWA
    rh = R('BULAT(ABS(L1.90.N_HAK + L1.90.N_PROPERTI - L2.E5.IF_ASET_TETAP_LAIN) + ABS(L1.90.K_HAK + L1.90.K_PROPERTI + L2.E5.IF_CAPEX_LAIN))',
           'Cek hak konsesi dan properti investasi beserta penambahannya = ekspor engine', tipe='CEK')
    k = dict(konsesi, BARIS={i: (rh if i == C+'REKON_HAK' else d) for i, d in konsesi['BARIS'].items()})
    sisip = [(sh, jd, ses, [q for q in ids if q not in REKON_PROPERTI]) for sh, jd, ses, ids in sewa['SISIP']]
    s = dict(sewa, BARIS={i: d for i, d in sewa['BARIS'].items() if i not in REKON_PROPERTI}, SISIP=[x for x in sisip if x[3]])
    return k, s

# ---------- blok PILIHAN: pustaka konten (program, film, judul lisensi): kapitalisasi biaya langsung konten, amortisasi menurut pola tayang,
# penurunan nilai ke nilai terpulihkan (baris engine berdimensi w: KAP_KONTEN, TAYANG, SISA_TAYANG, NILAI_PULIH). Disusun untuk OPS-69. Paket lain
# tidak berubah. Saldo konten masuk aset operasi lain engine (IF_ASET_OPS_LAIN, aset lancar), amortisasi dan penurunan nilai ke beban pokok.
# Pakai di paket satu engine: rangka dengan BEBAN_POKOK + BEBAN_POKOK_KONTEN, perluas(..., ASET_LANCAR_LAIN + ASET_LANCAR_KONTEN, ...), lalu
# U.gabung(U, rangka, E5, luas, E5.KONTEN, KHUSUS); bila KONSESI juga dipakai, susunan paket menulis URUT_BLOK Asumsi sendiri (KONSESI dan KONTEN).
# Di paket multi-engine: MM.spek(E5, 'KONTEN') (boleh bersama 'KONSESI'). REKON_ASET di bawah menggantikan versi dasar dan versi KONSESI: bagian
# konsesi dibaca dari baris engine, supaya berlaku dengan atau tanpa blok konsesi.
BEBAN_POKOK_KONTEN = [('AMORT_KONTEN', 'L2.E5.AMORT_KONTEN[w]', 'Amortisasi konten', 'w'), ('TURUN_KONTEN', 'L2.E5.PENURUNAN_KONTEN[w]', 'Penurunan nilai konten', 'w')]
ASET_LANCAR_KONTEN = [('N_KONTEN', 'JUMLAH_w(L2.E5.SALDO_KONTEN[w])', 'Aset program dan konten')]
KONTEN = dict(
 BARIS={
  C+'REKON_ASET': R('BULAT(ABS(L1.90.N_ASET_KONTRAK + L1.90.N_KONTEN + JUMLAH_c(L2.E5.SALDO_INSENTIF[c] + L2.E5.SALDO_SEWA_GL[c])'
                    ' + JUMLAH_o(L2.E5.SALDO_PIUT_KONS[o] + L2.E5.SALDO_PIUT_KOMP[o]) - L2.E5.IF_ASET_OPS_LAIN))', 'Cek aset operasi lain = ekspor engine', tipe='CEK'),
  C+'KONTEN_NEGATIF': R('BULAT(ABS(MIN(L1.0.NOL, L2.E5.SALDO_KONTEN[w])))', 'Nilai tercatat konten negatif', 'w', tipe='CEK'),
  C+'KONTEN_TAYANG': R('BULAT(MAKS(L2.E5.TAYANG[w] - L2.E5.SISA_TAYANG[w], L1.0.NOL))', 'Penayangan bulan ini di atas sisa penayangan', 'w', tipe='CEK', satuan='satuan tayang'),
 },
 BLOK={'Asumsi': [('PUSTAKA KONTEN', [E+'KAP_KONTEN', E+'TAYANG', E+'SISA_TAYANG', E+'NILAI_PULIH'])]},
 SISIP=[
  ('Asumsi', 'SALDO AWAL', 'AWAL:'+E+'ASET_KONTRAK', SW(E+'SALDO_KONTEN')),
  ('Cek', 'BATAS OPERASI', None, [C+'KONTEN_NEGATIF', C+'KONTEN_TAYANG']),
 ],
 SISIP_BLOK=[('Operasi', 'OVERHEAD OPERASI', ('PUSTAKA KONTEN', [E+'AMORT_KONTEN', E+'PENURUNAN_KONTEN', B(E+'SALDO_KONTEN', tebal=1)]))],
 URUT_BLOK={'Asumsi': URUT_BLOK['Asumsi'][:URUT_BLOK['Asumsi'].index('SDM')] + ['PUSTAKA KONTEN'] + URUT_BLOK['Asumsi'][URUT_BLOK['Asumsi'].index('SDM'):]},
 BULANAN={E+'KAP_KONTEN', E+'TAYANG', E+'SISA_TAYANG', E+'NILAI_PULIH'},
 FORMAT={E+'TAYANG': '#,##0', E+'SISA_TAYANG': '#,##0'},
 TOTAL={E+'SISA_TAYANG': '', E+'NILAI_PULIH': '', E+'TAYANG': 'jumlah', C+'KONTEN_NEGATIF': 'jumlah', C+'KONTEN_TAYANG': 'jumlah'},
 LABEL={E+'KAP_KONTEN': 'Biaya langsung konten dikapitalisasi', 'AWAL:'+E+'SALDO_KONTEN': 'Pustaka konten'},
)
