"""Susunan workbook, bagian ENGINE E12 (agen perjalanan dan platform): untuk paket yang memakai E12 sebagai satu-satunya engine.

Isi: sheet Penjualan (volume dan nilai transaksi bruto, peran agen atau prinsipal, pendapatan, promo dan poin), Dana Pelanggan
(tagihan, dana titipan, penjualan kredit, kas dibatasi, dompet, pungutan, uang muka, dana jamaah), dan Operasi (blok kuota,
deposit, biaya langsung, layanan staf, pool biaya layanan, beban pokok), isian engine di sheet Asumsi, baris engine untuk rangka
tiga laporan, dan cek engine. Tidak menyebut lapis khusus.
Blok yang belum disusun: penjualan ke engine lain (porsi internal) dan semua pembanding aktual (laporan sistem reservasi,
rekening koran penampung dan operasional, konfirmasi pemasok, nota komisi, buku besar, unit terbit dan unit disetel).
Cek rekonsiliasi (REKON) membandingkan baris laporan dengan ekspor engine di registry, sehingga blok yang belum disusun tetapi
dihidupkan paket kelihatan di sheet Cek; baris yang belum ditempatkan menghentikan pembangkit dan disebut barisnya.
"""
from susunan_umum import A, C, B, R, SW
E = 'L2.E12.'

# ---------- baris engine untuk rangka tiga laporan (susunan_umum.rangka dan susunan_umum_tambah.lengkapi)
PENDAPATAN = [('PDPT', 'L2.E12.PDPT_NETO[c]', 'Pendapatan neto', 'c'), ('INTERNAL', 'L1.0.NOL - L2.E12.IF_PDPT_INTERNAL', 'Penjualan ke engine lain', '')]
BEBAN_POKOK = [('HPP', 'L2.E12.BIAYA_LANGSUNG[c]', 'Biaya langsung', 'c'), ('IDLE', 'L2.E12.IDLE', 'Kapasitas layanan menganggur', ''),
               ('HPP_INTERNAL', 'L1.0.NOL - L2.E12.IF_PDPT_INTERNAL', 'Penjualan ke engine lain', '')]
PERSEDIAAN = [('N_BLOK', 'JUMLAH_c(L2.E12.SALDO_BLOK[c])', 'Persediaan blok kuota')]
BEBAN_JUAL_LAIN = [('PROMO_LEBIH', 'JUMLAH_c(L2.E12.BEBAN_PROMO[c])', 'Promo dan insentif di atas pendapatan'),
                   ('JUAL_KHUSUS', 'JUMLAH_c(L2.E12.BEBAN_JUAL_LAIN[c])', 'Beban penjualan khusus')]
ASET_LANCAR_LAIN = [('DEPOSIT', 'JUMLAH_c(L2.E12.DEPOSIT[c])', 'Uang muka dan deposit ke pemasok'), ('PIUT_REFUND', 'JUMLAH_c(L2.E12.PIUT_REFUND[c])', 'Piutang refund dari pemasok'),
                    ('UM_PEMANDU', 'JUMLAH_c(L2.E12.UM_PEMANDU[c])', 'Uang muka operasional pemandu')]
LIAB_LAIN = [('DANA_TITIPAN', 'JUMLAH_c(L2.E12.DANA_TITIPAN[c])', 'Dana titipan pelanggan'), ('UTANG_PEMASOK', 'JUMLAH_c(L2.E12.UTANG_PEMASOK[c])', 'Utang pemasok dan merchant'),
             ('UTANG_BIAYA', 'JUMLAH_c(L2.E12.UTANG_BIAYA[c])', 'Utang pemasok blok dan biaya langsung'),
             ('UM_BERANGKAT', 'JUMLAH_c(L2.E12.UM_PELANGGAN[c])', 'Uang muka pelanggan atas keberangkatan'), ('DANA_JAMAAH', 'JUMLAH_c(L2.E12.DANA_JAMAAH[c])', 'Dana jamaah ibadah'),
             ('PUNGUTAN', 'JUMLAH_c(L2.E12.UTANG_PUNGUTAN[c])', 'Utang pungutan dan pajak tiket'), ('LIAB_POIN', 'JUMLAH_c(L2.E12.LIAB_POIN[c])', 'Liabilitas poin loyalitas'),
             ('DOMPET', 'JUMLAH_c(L2.E12.LIAB_DOMPET[c])', 'Saldo dompet pelanggan')]
KAS_DIBATASI = [('KAS_DIBATASI', 'JUMLAH_c(L2.E12.KAS_DIBATASI_E[c])', 'Kas dibatasi di rekening penampung')]
TAMBAH = dict(aset_lancar_lain=ASET_LANCAR_LAIN, liab_lain=LIAB_LAIN, kas_dibatasi=KAS_DIBATASI)

_liab = ' + '.join(A + 'N_' + k for k, _, _ in LIAB_LAIN)
BARIS = {
 # batas operasi
 C+'JAM': R('BULAT(MAKS(JUMLAH_c(L2.E12.JAM_PROSES[c]) - L2.E12.JAM_TERSEDIA, L1.0.NOL))', 'Jam layanan dibutuhkan di atas tersedia', tipe='CEK', satuan='jam'),
 C+'KUOTA': R('BULAT(MAKS(L2.E12.BELI_UNIT[c] - L2.E12.KUOTA_MAKS[c], L1.0.NOL))', 'Pembelian blok di atas kuota kontrak', 'c', tipe='CEK', satuan='unit'),
 # hitungan
 C+'BLOK': R('BULAT(ABS(L2.E12.SALDO_BLOK[c] - L2.E12.STOK_UNIT[c] * L2.E12.HARGA_RATA[c]))', 'Cek persediaan blok', 'c', tipe='CEK'),
 C+'TITIPAN': R('BULAT(ABS(L2.E12.KAS_DIBATASI_E[c] - L2.E12.PORSI_PENAMPUNG[c] * (L2.E12.DANA_TITIPAN[c] - L2.E12.PIUT_REFUND[c] + L2.E12.DANA_JAMAAH[c])))',
                'Cek kas dibatasi = dana titipan - piutang refund + dana jamaah', 'c', tipe='CEK'),
 C+'OVH': R('BULAT(ABS(JUMLAH_g(L2.E12.POOL_NILAI[g]) + L2.E12.POOL_GERAK_TOTAL - JUMLAH_c(L2.E12.OVH_KANAL[c]) - L2.E12.IDLE))', 'Cek alokasi pool biaya layanan', tipe='CEK'),
 C+'UPAH': R('BULAT(ABS(JUMLAH_c(L2.E12.UPAH_KANAL[c]) - L1.9.BIAYA_SDM[k=LANGSUNG]))', 'Cek upah layanan langsung', tipe='CEK'),
 C+'REKON_PDPT': R('BULAT(ABS(L1.15.PENDAPATAN - JUMLAH_c(L2.E12.IF_PDPT_NETO[c]) - L2.E12.IF_PDPT_SAMPINGAN + L2.E12.IF_PDPT_INTERNAL))', 'Cek pendapatan laporan = ekspor engine', tipe='CEK'),
 C+'REKON_HPP': R('BULAT(ABS(L1.15.HPP - L2.E12.IF_HPP + L2.E12.IF_PDPT_INTERNAL))', 'Cek beban pokok laporan = ekspor engine', tipe='CEK'),
 C+'REKON_SEDIA': R('BULAT(ABS(L1.90.N_BLOK - L2.E12.IF_SALDO_PERSEDIAAN))', 'Cek persediaan laporan = ekspor engine', tipe='CEK'),
 C+'REKON_ASET': R('BULAT(ABS(L1.90.N_DEPOSIT + L1.90.N_PIUT_REFUND + L1.90.N_UM_PEMANDU - L2.E12.IF_ASET_OPS_LAIN))', 'Cek aset operasi lain = ekspor engine', tipe='CEK'),
 C+'REKON_LIAB': R(f'BULAT(ABS({_liab} - L2.E12.IF_LIAB_OPS_LAIN))', 'Cek liabilitas operasi lain = ekspor engine', tipe='CEK'),
 C+'REKON_KAS_DIBATASI': R('BULAT(ABS(L1.90.N_KAS_DIBATASI - L2.E12.IF_KAS_DIBATASI))', 'Cek kas dibatasi = ekspor engine', tipe='CEK'),
 C+'REKON_JUAL': R('BULAT(ABS(L1.90.PROMO_LEBIH + L1.90.JUAL_KHUSUS - L2.E12.IF_BEBAN_JUAL_ENGINE))', 'Cek beban penjualan engine = ekspor engine', tipe='CEK'),
 C+'REKON_LAIN': R('BULAT(ABS(L2.E12.IF_PL_LAIN))', 'Cek laba rugi lain engine kosong', tipe='CEK'),
}
POOL_DASAR = ['SISTEM', 'PUSAT_LAYANAN', 'GATEWAY', 'PLATFORM', 'JAMINAN', 'RUANG']
POOL_GERAK = ['SISTEM', 'PUSAT_LAYANAN']                          # pool bertarif per unit terjual dan per jam layanan
TARIF_POOL = [E + 'POOL_' + x + '_TARIF' for x in POOL_GERAK]

BLOK = {
 'Asumsi': [
  ('KANAL DAN PERAN', [E+'PERAN', E+'PELANGGAN_KONTRAK', E+'PORSI_INTERNAL']),
  ('VOLUME, NILAI TRANSAKSI, DAN PENDAPATAN', [E+'VOL_JUAL', E+'HARGA', E+'TAKE_RATE', E+'INSENTIF_PCT', E+'LAYANAN_UNIT', E+'REFUND_PCT', E+'PORSI_KOMISI_BALIK', E+'BEBAN_JUAL_LAIN']),
  ('PROMO, POIN, DAN INSENTIF MITRA', [E+'PROMO_PCT', E+'POIN_PCT', E+'TEBUS_POIN_PCT', E+'HANGUS_POIN_PCT', E+'INSENTIF_MITRA_PCT']),
  ('DANA PELANGGAN DAN KEWAJIBAN KEPADA PEMASOK', [E+'PORSI_KREDIT', E+'HARI_REFUND', E+'HARI_TITIP', E+'HARI_UTANG_PEMASOK', E+'PORSI_PENAMPUNG', E+'DOMPET_PCT', E+'HARI_DOMPET',
                                                   E+'PUNGUTAN_PCT', E+'HARI_SETOR_PUNGUTAN', E+'HARI_MUKA', E+'SETORAN_JAMAAH', E+'PORSI_JAMAAH']),
  ('BLOK KUOTA DAN DEPOSIT', [E+'KUOTA_MAKS', E+'HARGA_BELI', E+'HANGUS_PCT', E+'HARI_STOK_BLOK', E+'PORSI_DEPOSIT', E+'DEPOSIT_BAYAR']),
  ('BIAYA LANGSUNG', [E+'BIAYA_UNIT', E+'PIHAK3_UNIT', E+'KARTU_PCT', E+'KOMP_PCT', E+'SELISIH_PCT', E+'FRAUD_PCT', E+'HARI_KASBON', E+'HARI_UTANG_BIAYA']),
  ('LAYANAN STAF', [E+'JAM_LAYANAN_UNIT', E+'JAM_KERJA_ORANG', E+'HC_HARIAN', E+'KAP_NORMAL', E+'JAM_SISTEM_UNIT', E+'LUAS_KANAL']),
  ('POOL BIAYA LAYANAN, BAGIAN DASAR PER BULAN', [E + 'POOL_' + x + '_DASAR' for x in POOL_DASAR] + [E+'POOL_VAR_PCT']),
  ('POOL BIAYA LAYANAN MENGIKUTI KEGIATAN', TARIF_POOL),
 ],
 'Penjualan': [
  ('KALENDER DAN INDEKS', ['L1.1.HARI_KAL', 'L1.1.HARI_KERJA', 'L1.1.IDX_INFL', 'L1.1.IDX_UPAH']),
  ('VOLUME DAN NILAI TRANSAKSI BRUTO', [B(E+'VOL_JUAL_BP', tebal=1), E+'HARGA_BP', B(E+'GTV', tebal=1), E+'VOL_A', E+'VOL_P', E+'GTV_A', E+'GTV_P']),
  ('PENDAPATAN', [E+'KOMISI', E+'INSENTIF', E+'LAYANAN', E+'PAKET', E+'PDPT_POIN', E+'REFUND_GTV', E+'REFUND_A', E+'REFUND_P', E+'KOMISI_BATAL', E+'REFUND_PRINS',
                  B(E+'PDPT_SEBELUM_PROMO', tebal=1), E+'PENGURANG_PROMO', B(E+'PDPT_NETO', tebal=1), E+'TAKE_NETO']),
  ('PROMO, POIN, DAN INSENTIF MITRA', [E+'PROMO_DASAR', E+'POIN_TERBIT', E+'PROMO_PENGGUNA', E+'INSENTIF_MITRA', E+'ELIGIBLE', E+'BEBAN_PROMO', E+'POIN_TEBUS', E+'POIN_HANGUS',
                                       B(E+'LIAB_POIN', tebal=1)]),
  ('MENURUT PERAN', [E+'GTV_PERAN', E+'PDPT_PERAN', E+'TAKE_NETO_PERAN']),
 ],
 'Dana Pelanggan': [
  ('TAGIHAN DAN PENERIMAAN', [E+'NILAI_TAGIH', E+'TAGIH_KREDIT', E+'PPN_PIUTANG', E+'PENERIMAAN', E+'KOMISI_NETO']),
  ('DANA TITIPAN', [E+'TERIMA_T', E+'KOMISI_T', E+'REFUND_BAYAR', B(E+'PIUT_REFUND', tebal=1), E+'REFUND_KONFIRM', E+'SETOR_T', B(E+'DANA_TITIPAN', tebal=1)]),
  ('PENJUALAN KREDIT', [E+'BARU_K', E+'SETOR_K', B(E+'UTANG_PEMASOK', tebal=1), E+'SETOR_TOTAL']),
  ('KAS DIBATASI', [E+'KAS_DIBATASI_E', B(E+'KAS_DIBATASI_TOTAL', tebal=1)]),
  ('DOMPET, PUNGUTAN, UANG MUKA, DAN DANA JAMAAH', [B(E+'LIAB_DOMPET', tebal=1), E+'PUNGUTAN', E+'SETOR_PUNGUTAN', B(E+'UTANG_PUNGUTAN', tebal=1), E+'GTV_P_TUNAI', B(E+'UM_PELANGGAN', tebal=1),
                                                    E+'JAMAAH_DIPAKAI', B(E+'DANA_JAMAAH', tebal=1)]),
 ],
 'Operasi': [
  ('BLOK KUOTA', [E+'UNIT_PAKAI', E+'UNIT_HANGUS', E+'STOK_TARGET', B(E+'BELI_UNIT', tebal=1), B(E+'STOK_UNIT', tebal=1), E+'HARGA_BELI_BP', B(E+'BELI_BLOK_RP', tebal=1), E+'HARGA_RATA',
                  E+'HPP_BLOK_RP', E+'HANGUS_RP', B(E+'SALDO_BLOK', tebal=1)]),
  ('DEPOSIT KEPADA PEMASOK', [E+'DEPOSIT_PAKAI', B(E+'DEPOSIT', tebal=1)]),
  ('BIAYA LANGSUNG', [E+'BIAYA_TUR', E+'BIAYA_PIHAK3', E+'BIAYA_PEMBAYARAN', E+'BIAYA_KOMPENSASI', E+'BIAYA_SELISIH', E+'KERUGIAN_FRAUD', B(E+'UM_PEMANDU', tebal=1),
                      B(E+'UTANG_BIAYA', tebal=1), E+'DASAR_BELI_E']),
  ('LAYANAN STAF', [E+'JAM_PROSES', B(E+'JAM_TERSEDIA', tebal=1), E+'HC_BUTUH_E', B(E+'UTIL_LAYANAN', tebal=1), E+'UPAH_VARIABEL', E+'UPAH_KANAL', E+'UPAH_VAR_KANAL']),
  ('POOL BIAYA LAYANAN', [E+'POOL_NILAI', E+'POOL_SISTEM_GERAK', E+'POOL_PUSAT_LAYANAN_GERAK', B(E+'POOL_GERAK_TOTAL', tebal=1), E+'POOL_SISTEM', E+'POOL_PUSAT_LAYANAN',
                          E+'POOL_TUNAI', E+'POOL_VAR', E+'POOL_TETAP', E+'FAKTOR_SERAP', E+'TETAP_DISERAP', E+'IDLE', E+'JAM_SISTEM', E+'DRIVER', E+'ALOKASI', E+'OVH_GERAK',
                          B(E+'OVH_KANAL', tebal=1), E+'OVH_VAR_KANAL']),
  ('BEBAN POKOK', [B(E+'BIAYA_LANGSUNG', tebal=1), E+'LABA_KOTOR_KANAL']),
 ],
}
SISIP = [
 ('Asumsi', 'SALDO AWAL', 'AWAL:L1.14.CKPN_SALDO', SW(E+'STOK_UNIT', E+'SALDO_BLOK', E+'DEPOSIT', E+'PIUT_REFUND', E+'UM_PEMANDU', E+'KAS_DIBATASI_E')),
 ('Asumsi', 'SALDO AWAL', 'AWAL:L1.12.AKRUAL', SW(E+'DANA_TITIPAN', E+'UTANG_PEMASOK', E+'UTANG_BIAYA', E+'UM_PELANGGAN', E+'DANA_JAMAAH', E+'UTANG_PUNGUTAN', E+'LIAB_POIN', E+'LIAB_DOMPET')),
 ('Cek', 'BATAS OPERASI', '^', [C + x for x in 'JAM KUOTA'.split()]),
 ('Cek', 'HITUNGAN', '^', [C + x for x in 'BLOK TITIPAN OVH UPAH REKON_PDPT REKON_HPP REKON_SEDIA REKON_ASET REKON_LIAB REKON_KAS_DIBATASI REKON_JUAL REKON_LAIN'.split()]),
]
SISIP_BLOK = [
 ('Unit Economics', '^', ('PER UNIT TERJUAL, PER KANAL', [E+'MARGIN_UNIT'])),
]
URUT_SHEET = ['Asumsi', 'Penjualan', 'Dana Pelanggan', 'Operasi', 'SDM dan Beban', 'Aset dan Utang', 'MK dan Pajak', 'Laba Rugi', 'Neraca', 'Arus Kas', 'Unit Economics', 'Cek']
URUT_BLOK = {'Asumsi': ['SKENARIO', 'KALENDER DAN INDEKS', 'KANAL DAN PERAN', 'VOLUME, NILAI TRANSAKSI, DAN PENDAPATAN', 'PROMO, POIN, DAN INSENTIF MITRA',
                        'DANA PELANGGAN DAN KEWAJIBAN KEPADA PEMASOK', 'BLOK KUOTA DAN DEPOSIT', 'BIAYA LANGSUNG', 'LAYANAN STAF', 'POOL BIAYA LAYANAN, BAGIAN DASAR PER BULAN',
                        'POOL BIAYA LAYANAN MENGIKUTI KEGIATAN', 'SDM', 'BEBAN JUAL DAN UMUM', 'ASET TETAP DAN SEWA', 'PENDANAAN', 'MODAL KERJA', 'PAJAK', 'SALDO AWAL']}

SATUKAN = {E+'PORSI_BERSAMA': 1}                                  # paket satu engine: seluruh biaya bersama milik engine ini
LEBUR = set()
HIDUP = set(TARIF_POOL)
BULANAN = {E+'VOL_JUAL', E+'HARGA', E+'BEBAN_JUAL_LAIN', E+'SETORAN_JAMAAH', E+'DEPOSIT_BAYAR', E+'PROMO_PCT'} | set(TARIF_POOL)
JUDUL = {'Penjualan': 'VOLUME, NILAI TRANSAKSI, DAN PENDAPATAN', 'Dana Pelanggan': 'DANA PELANGGAN, TAGIHAN, DAN KEWAJIBAN KEPADA PEMASOK',
         'Operasi': 'BLOK KUOTA, BIAYA LANGSUNG, POOL BIAYA LAYANAN, DAN BEBAN POKOK'}
_d2 = '#,##0.00'
FORMAT = {E+'VOL_JUAL_BP': '#,##0.0', E+'VOL_A': '#,##0.0', E+'VOL_P': '#,##0.0', E+'UNIT_PAKAI': _d2, E+'UNIT_HANGUS': _d2, E+'STOK_TARGET': _d2, E+'BELI_UNIT': _d2, E+'STOK_UNIT': _d2,
          E+'HARGA_RATA': _d2, E+'JAM_PROSES': '#,##0.0', E+'JAM_TERSEDIA': '#,##0.0', E+'HC_BUTUH_E': '#,##0.0', E+'JAM_SISTEM': '#,##0.0', E+'DRIVER': '#,##0.0',
          E+'FAKTOR_SERAP': '0.0000', E+'MARGIN_UNIT': '#,##0', E+'JAM_LAYANAN_UNIT': '0.00', E+'JAM_SISTEM_UNIT': '0.000', E+'JAM_KERJA_ORANG': '0.0'}
_jumlah = 'VOL_JUAL_BP VOL_A VOL_P UNIT_PAKAI UNIT_HANGUS BELI_UNIT JAM_PROSES JAM_TERSEDIA JAM_SISTEM'.split()
_rumus = 'TAKE_NETO TAKE_NETO_PERAN UTIL_LAYANAN MARGIN_UNIT'.split()
_kosong = 'HARGA_BP HARGA_RATA HARGA_BELI_BP STOK_TARGET HC_BUTUH_E FAKTOR_SERAP DRIVER VOL_JUAL HARGA PROMO_PCT'.split()
TOTAL = dict({E + x: 'jumlah' for x in _jumlah}, **{E + x: 'rumus' for x in _rumus}, **{E + x: '' for x in _kosong})
TOTAL.update({E+'STOK_UNIT': 'akhir', C+'JAM': 'jumlah', C+'KUOTA': 'jumlah', E+'POOL_PUSAT_LAYANAN_TARIF': ''})
LABEL = {
 E+'POOL_SISTEM_TARIF': 'Sistem reservasi dan distribusi per unit terjual', E+'POOL_PUSAT_LAYANAN_TARIF': 'Pusat layanan pelanggan per jam layanan',
 E+'POOL_NILAI': 'Nilai pool, bagian dasar', E+'POOL_GERAK_TOTAL': 'Jumlah pool mengikuti kegiatan', E+'OVH_GERAK': 'Pool mengikuti kegiatan per kanal',
 E+'POOL_SISTEM_GERAK': 'Sistem reservasi dan distribusi, mengikuti unit terjual', E+'POOL_PUSAT_LAYANAN_GERAK': 'Pusat layanan pelanggan, mengikuti jam layanan',
 E+'DRIVER': 'Basis alokasi per kanal', E+'UM_PELANGGAN': 'Uang muka pelanggan atas keberangkatan berikutnya',
 'AWAL:'+E+'STOK_UNIT': 'Stok blok kuota', 'AWAL:'+E+'SALDO_BLOK': 'Persediaan blok kuota', 'AWAL:'+E+'KAS_DIBATASI_E': 'Kas dibatasi di rekening penampung',
 'AWAL:'+E+'UM_PELANGGAN': 'Uang muka pelanggan atas keberangkatan',
}
