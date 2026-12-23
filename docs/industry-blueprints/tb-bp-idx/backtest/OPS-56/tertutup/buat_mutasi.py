"""Menulis MUTASI.csv. Nama mutasi sekaligus bendera yang dipakai bukti_mutasi.py untuk meniru mutasi di hitung_tangan.py."""
import csv
D = '/home/claude/backtest/OPS-56/'
E, X = 'L2.E5.', 'L3.OPS56.'
M = [
 (X + 'SEWA_EFEKTIF', '(L3.OPS56.MASA_SEWA[c] - L3.OPS56.BULAN_BEBAS[c])', 'L3.OPS56.MASA_SEWA[c]', 'sewa diakui tanpa meratakan bulan bebas'),
 (X + 'TARIF_BERLAKU', 'L3.OPS56.TARIF_BARU[t,c] * ', 'L3.OPS56.TARIF_LAMA[t,c] * ', 'luas baru memakai tarif lama'),
 (X + 'TARIF_TAGIH', ' * (L1.0.SATU - L3.OPS56.PORSI_BEBAS_BERJALAN[t,c])', '', 'tarif tagih tanpa bebas sewa berjalan'),
 (X + 'M2_PERMINTAAN', ' - L3.OPS56.M2_TUNDA[t,c]', '', 'luas tertunda tidak dikurangkan'),
 (X + 'M2_PERMINTAAN', ' - L3.OPS56.M2_KOSONG[t,c]', '', 'luas kosong tidak dikurangkan'),
 (E + 'TERJUAL', None, '', 'disewa tidak dibatasi kapasitas'),
 (X + 'TOR_PER_M2', ' - L3.OPS56.SEWA_EFEKTIF[t,c]', '', 'bagi hasil omzet tanpa dikurangi sewa'),
 (X + 'DEPOSIT_MASUK', 'L3.OPS56.SEWA_EFEKTIF[t,c]', 'L3.OPS56.TARIF_ACUAN[t,c]', 'jaminan baru dari tarif acuan'),
 (X + 'DEPOSIT_KELUAR', ' - L3.OPS56.M2_DIPERPANJANG[t,c]', '', 'jaminan perpanjangan ikut dikembalikan'),
 (X + 'MUKA_SEWA', 'L2.E5.PDPT_KOTOR[t,c]', 'L2.E5.PDPT_NETO[t,c]', 'sewa di muka dihitung sesudah potongan'),
 (X + 'KOMISI_AGEN', 'L3.OPS56.MASA_SEWA[c] * ', '', 'komisi agen atas satu bulan sewa'),
 (E + 'PDPT_NETO_KANAL', ' - L2.E5.INSENTIF_AMORT[c]', '', 'amortisasi insentif tidak mengurangi pendapatan'),
 (E + 'IF_DASAR_PIUTANG', ' - L2.E5.SELISIH_SEWA[c]', '', 'dasar tagihan memuat selisih sewa garis lurus'),
 (E + 'IF_DASAR_PPN', ' + L2.E5.TERIMA_MUKA[c]', '', 'PPN tidak terutang saat sewa di muka diterima'),
 (E + 'IF_ASET_OPS_LAIN', ' + JUMLAH_c(L2.E5.SALDO_INSENTIF[c])', '', 'insentif sewa tidak masuk aset modal kerja'),
 (E + 'IF_DASAR_PPN_MASUKAN', 'L2.E5.CAPEX_PROPERTI', 'L1.0.NOL', 'perolehan properti tanpa PPN masukan'),
 (E + 'IF_PL_LAIN', 'JUMLAH_c(L2.E5.PDPT_DEPOSIT[c])', 'L1.0.NOL', 'jaminan dipotong tidak masuk pendapatan lain'),
 (E + 'ASET_KONTRAK', 'JUMLAH_t(L2.E5.PDPT_NETO[t,c])', 'L2.E5.PDPT_NETO_KANAL[c]', 'aset kontrak termasuk layanan'),
 (E + 'UPAH_VARIABEL', ' + JUMLAH_q(L2.E5.VOL_LAYANAN_Q[q] * L2.E5.TARIF_BORONG_Q[q])', '', 'upah juru parkir terlupa'),
 (E + 'UPAH_VARIABEL', 'L2.E5.JAM_ORANG_T[t: L2.E5.BASIS_UPAH=JAM]', 'L2.E5.JAM_ORANG_T[t]', 'upah harian untuk semua tipe'),
 (E + 'STOK_TARGET', 'BERIKUT(L2.E5.PAKAI_M[m])', 'L2.E5.PAKAI_M[m]', 'target stok bahan memakai bulan berjalan'),
 (E + 'ENERGI_T', ' * L1.1.IDX_INFL', '', 'energi langsung tanpa indeks inflasi'),
 (E + 'POOL_AIR_GERAK', 'L2.E5.VOL_OUTPUT_T[t]', 'L2.E5.JAM_MESIN_T[t]', 'tarif air memakai jam alat'),
 (E + 'FAKTOR_SERAP', 'L2.E5.OKUPANSI_TOTAL / L2.E5.OKUPANSI_NORMAL', 'L2.E5.OKUPANSI_TOTAL', 'faktor serap tanpa okupansi normal'),
 (E + 'IF_HPP', ' + L2.E5.IDLE', '', 'beban kapasitas menganggur tidak masuk beban pokok'),
 (E + 'BIAYA_BAHAN_T', 'L2.E5.HARGA_RATA[m]', 'L2.E5.HARGA_BAHAN[m]', 'biaya bahan zona dinilai harga beli bulan itu'),      # revisi 11: akun HPP
]
reg = {r['id']: r['rumus'] for f in ('L2-E5', 'L3-OPS-56') for r in csv.DictReader(open(D + f'paket/registry-{f}.csv', encoding='utf-8'))}
def lama_(i, l):
    if l is None: l = reg[i][reg[i].index(' * MIN('):]      # TERJUAL: seluruh faktor pembatas
    assert l in reg[i], (i, l, reg[i]); return l
M = [(n, i, lama_(i, l), b, n) for i, l, b, n in M]
if __name__ == '__main__':
    w = csv.writer(open(D + 'tertutup/MUTASI.csv', 'w', newline='', encoding='utf-8'), lineterminator='\n')
    w.writerow(['nama', 'id', 'lama', 'baru']); [w.writerow(m[:4]) for m in M]; print(len(M))
