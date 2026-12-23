"""Menulis MUTASI.csv. Nama mutasi sekaligus bendera yang dipakai bukti_mutasi.py untuk meniru mutasi di hitung_tangan.py."""
import csv
D = '/home/claude/backtest/OPS-75/'
E, X = 'L2.E5.', 'L3.OPS75.'
# revisi 11: rumus utang kontraktor memuat faktor PPN dua kali, jadi mutasinya mengganti rumus utuh
PPN = '(L1.0.SATU + L1.13.TARIF_PPN * L1.13.PORSI_PPN_MASUKAN)'
UK = f'MIN(AWAL(L2.E5.UTANG_KONTRAKTOR[o]) + L2.E5.BIAYA_KONSTRUKSI[o] * {PPN}, L2.E5.BIAYA_KONSTRUKSI[o] * {PPN} * L2.E5.HARI_BAYAR_KONTRAKTOR / L1.1.HARI_KAL)'
M = [
 (X + 'TARIF_BERLAKU', 'JIKA(KOSONG(L3.OPS75.TARIF_USUL[t,c]), L3.OPS75.TARIF_LAMA[t,c], L3.OPS75.TARIF_USUL[t,c])', 'L3.OPS75.TARIF_LAMA[t,c]', 'tarif usulan diabaikan'),
 (E + 'UNIT_TERSEDIA', ' - L2.E5.UNIT_TUTUP[t]', '', 'lajur tutup tidak mengurangi kapasitas'),
 (E + 'TAGIH', 'MAKS(L2.E5.TERJUAL[t,c], L2.E5.MIN_TAGIH[t,c])', 'L2.E5.TERJUAL[t,c]', 'minimum tagihan kontrak diabaikan'),
 (E + 'KLAIM', ' - L2.E5.DISKON[t,c]', '', 'transaksi tak terbayar dihitung sebelum potongan'),
 (E + 'VOL_LAYANAN', 'L2.E5.TERJUAL[t,c]', 'L2.E5.TAGIH[t,c]', 'omzet penyewa dari ruang ditagih'),
 (E + 'IF_DASAR_PIUTANG', ' - L2.E5.DIAKUI_MUKA[c]', '', 'dasar tagihan tidak dikurangi penerimaan di muka yang diperhitungkan'),
 (E + 'ASET_KONTRAK', 'JUMLAH_t(L2.E5.PDPT_NETO[t,c])', 'L2.E5.PDPT_NETO_KANAL[c]', 'aset kontrak termasuk bagi hasil omzet'),
 (E + 'OVH_T', ' + L2.E5.OVH_GERAK[t]', '', 'bagian mengikuti kegiatan tidak masuk overhead per tipe'),
 (E + 'FAKTOR_SERAP', 'L2.E5.OKUPANSI_TOTAL / L2.E5.OKUPANSI_NORMAL', 'L2.E5.OKUPANSI_TOTAL', 'faktor serap tanpa utilisasi normal'),
 (E + 'PDPT_KONSTRUKSI', ' * (L1.0.SATU + L2.E5.MARGIN_KONSTRUKSI[o])', '', 'pendapatan konstruksi tanpa margin'),
 (E + 'UTANG_KONTRAKTOR', UK, UK.replace(' * ' + PPN, ''), 'utang kontraktor tanpa PPN'),
 (E + 'UTANG_KONTRAKTOR', UK, UK[UK.index('), ') + 3:-1], 'utang kontraktor tanpa batas tagihan'),
 (E + 'UTANG_KONTRAKTOR', 'AWAL(L2.E5.UTANG_KONTRAKTOR[o]) + ', '', 'batas utang kontraktor tanpa saldo bulan lalu'),
 (E + 'BUNGA_KAPITAL', ' / L1.0.BULAN_PER_TAHUN', '', 'bunga dikapitalisasi setahun penuh dalam sebulan'),
 (E + 'TAMBAH_HAK', ' * (L1.0.SATU - L2.E5.PORSI_DIJAMIN[o])', '', 'bagian dijamin ikut menjadi hak konsesi'),
 (E + 'LALIN_PERIODE', 'JUMLAH_t(JUMLAH_c(L2.E5.TERJUAL[t,c]))', '(JUMLAH_t(JUMLAH_c(L2.E5.TERJUAL[t,c])) - JUMLAH_c(L2.E5.TERJUAL[t=ruang komersial,c]))', 'lalu lintas konsesi tanpa ruang komersial'),
 (E + 'AMORT_HAK', '(AWAL(L2.E5.SALDO_HAK[o]) + L2.E5.TAMBAH_HAK[o])', 'AWAL(L2.E5.SALDO_HAK[o])', 'amortisasi tanpa penambahan hak bulan itu'),
 (E + 'BUNGA_EFEKTIF', 'AWAL(L2.E5.SALDO_PIUT_KONS[o])', '(AWAL(L2.E5.SALDO_PIUT_KONS[o]) + L2.E5.TAMBAH_PIUT[o])', 'bunga efektif atas saldo sesudah penambahan'),
 (E + 'BAGI_HASIL', 'L2.E5.PDPT_NETO_KANAL[c]', 'L2.E5.IF_PDPT_NETO[c]', 'bagi hasil termasuk pendapatan konstruksi dan kompensasi'),
 (E + 'SETOR_BAGI', 'AWAL(L2.E5.SALDO_UTANG_BAGI[o])', 'L2.E5.BAGI_HASIL[o]', 'bagi hasil disetor bulan itu juga'),
 (E + 'AKRESI_LIAB', 'AWAL(L2.E5.SALDO_LIAB_KONS[o])', '(AWAL(L2.E5.SALDO_LIAB_KONS[o]) + L2.E5.KEWAJIBAN_KONSESI[o])', 'akresi termasuk kewajiban baru'),
 (E + 'BLOK_BEBAN_KEU', ' + L2.E5.AKRESI_PROVISI[o]', '', 'akresi provisi tidak masuk beban keuangan'),
 (E + 'BLOK_PL_LAIN', ' - JUMLAH_o(L2.E5.BEBAN_DENDA[o])', '', 'denda pelayanan tidak mengurangi laba lain'),
 (E + 'BIAYA_PEMBAYARAN', 'L2.E5.PDPT_NETO[t,c]', 'L2.E5.PDPT_KOTOR[t,c]', 'biaya layanan pembayaran atas pendapatan kotor'),
 (E + 'BLOK_OVH_TUNAI', 'JUMLAH_c(L2.E5.BIAYA_PEMBAYARAN[c])', 'L1.0.NOL', 'biaya layanan pembayaran tidak masuk biaya operasi tunai'),
 (E + 'BLOK_PPN_MASUKAN', ' + L2.E5.PAKAI_PROVISI[o]', '', 'PPN masukan tanpa pekerjaan pemeliharaan besar'),
]
reg = {r['id']: r['rumus'] for f in ('L2-E5', 'L3-OPS-75') for r in csv.DictReader(open(D + f'paket/registry-{f}.csv', encoding='utf-8'))}
for i, l, b, n in M: assert reg[i].count(l) == 1, (i, l, reg[i])
M = [(n, i, l, b, n) for i, l, b, n in M]
if __name__ == '__main__':
    w = csv.writer(open(D + 'tertutup/MUTASI.csv', 'w', newline='', encoding='utf-8'), lineterminator='\n')
    w.writerow(['nama', 'id', 'lama', 'baru']); [w.writerow(m[:4]) for m in M]; print(len(M))
