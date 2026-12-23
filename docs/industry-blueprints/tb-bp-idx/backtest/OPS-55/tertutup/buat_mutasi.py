"""Menulis MUTASI.csv. Nama mutasi sekaligus bendera yang dipakai bukti_mutasi.py untuk meniru mutasi di hitung_tangan.py."""
import csv
D = '/home/claude/backtest/OPS-55/'
E, X = 'L2.E5.', 'L3.OPS55.'
M = [
 (X + 'HARGA_EFEKTIF', ' * (L1.0.SATU + L3.OPS55.PREMI_MUSIM[c])', '', 'harga tiket tanpa premi musim'),
 (E + 'KAP_BULAN', 'L2.E5.HARI_JUAL[t]', 'L1.1.HARI_KAL', 'kapasitas memakai hari kalender tanpa hari tutup'),
 (E + 'TERJUAL', None, '', 'terjual tidak dibatasi kapasitas'),
 (X + 'RASIO_HENTI', '/ (L3.OPS55.JAM_OPERASI_WAHANA * L2.E5.HARI_JUAL[t=kuota pengunjung])', '/ (L3.OPS55.JAM_OPERASI_WAHANA * L1.1.HARI_KAL)', 'jam henti dibagi hari kalender'),
 (X + 'KLAIM_HENTI', 'L3.OPS55.KOMPENSASI_PCT[c] * ', '', 'seluruh tiket dikompensasi selama henti'),
 (E + 'KLAIM', ' - L2.E5.DISKON[t,c]', '', 'kompensasi dihitung sebelum diskon'),
 (X + 'MUKA_TERIMA', 'L2.E5.PDPT_KOTOR[t,c]', 'L2.E5.PDPT_KOTOR[t=kuota pengunjung,c]', 'uang muka hanya dari tiket'),
 (X + 'TIKET_HANGUS', 'L2.E5.PDPT_KOTOR[t=kuota pengunjung,c]', 'L2.E5.PDPT_KOTOR[t,c]', 'tiket hangus termasuk venue'),
 (E + 'PUNGUT', ' - L2.E5.DISKON[t,c]', '', 'pungutan dari pendapatan kotor sebelum diskon'),
 (E + 'SETOR_PUNGUT', 'AWAL(L2.E5.SALDO_PUNGUT[c])', 'L2.E5.PUNGUT[c]', 'pungutan disetor bulan itu juga'),
 (E + 'IF_LIAB_OPS_LAIN', ' + JUMLAH_c(L2.E5.SALDO_PUNGUT[c])', '', 'utang pungutan tidak masuk liabilitas modal kerja'),
 (E + 'IF_DASAR_PIUTANG', ' - L2.E5.DIAKUI_MUKA[c]', '', 'dasar tagihan tidak dikurangi pembayaran di muka yang diperhitungkan'),
 (E + 'ASET_KONTRAK', 'JUMLAH_t(L2.E5.PDPT_NETO[t,c])', 'L2.E5.PDPT_NETO_KANAL[c]', 'aset kontrak termasuk layanan'),
 (E + 'IF_PL_LAIN', 'JUMLAH_c(L2.E5.PDPT_DEPOSIT[c])', 'L1.0.NOL', 'tiket hangus tidak masuk pendapatan lain'),
 (E + 'UPAH_VARIABEL', 'L2.E5.JAM_ORANG_T[t: L2.E5.BASIS_UPAH=JAM]', 'L2.E5.JAM_ORANG_T[t]', 'upah harian untuk semua tipe'),
 (E + 'UPAH_VARIABEL', ' * L1.1.IDX_UPAH', '', 'upah harian tanpa indeks upah'),
 (E + 'UPAH_T', 'L2.E5.JAM_ORANG_T[t] / JUMLAH_t(L2.E5.JAM_ORANG_T[t])', 'L2.E5.JAM_MESIN_T[t] / JUMLAH_t(L2.E5.JAM_MESIN_T[t])', 'upah langsung dibagi menurut jam alat'),
 (E + 'STOK_TARGET', 'BERIKUT(L2.E5.PAKAI_M[m])', 'L2.E5.PAKAI_M[m]', 'target stok bahan memakai bulan berjalan'),
 (E + 'ENERGI_T', ' * L1.1.IDX_INFL', '', 'energi langsung tanpa indeks inflasi'),
 (E + 'POOL_AIR_GERAK', 'L2.E5.VOL_OUTPUT_T[t]', 'L2.E5.JAM_MESIN_T[t]', 'tarif air memakai jam alat'),
 (E + 'POOL_NILAI', 'L2.E5.POOL_LISTRIK_POKOK', 'L2.E5.POOL_LISTRIK', 'bagian listrik mengikuti kegiatan ikut nilai pool'),
 (E + 'OVH_T', ' + L2.E5.OVH_GERAK[t]', '', 'bagian mengikuti kegiatan tidak masuk overhead per tipe'),
 (E + 'FAKTOR_SERAP', 'L2.E5.OKUPANSI_TOTAL / L2.E5.OKUPANSI_NORMAL', 'L2.E5.OKUPANSI_TOTAL', 'faktor serap tanpa okupansi normal'),
 (E + 'IF_HPP', ' + L2.E5.IDLE', '', 'beban kapasitas menganggur tidak masuk beban pokok'),
 (E + 'BIAYA_BAHAN_T', 'L2.E5.PAKAI_UNIT[t,m]', 'L1.0.NOL', 'bahan kimia kolam tidak menjadi beban'),
 (E + 'BIAYA_BAHAN_Q', 'L2.E5.HARGA_RATA[m]', 'L2.E5.HARGA_BAHAN[m]', 'bahan belanja pengunjung dinilai harga beli'),
]
reg = {r['id']: r['rumus'] for f in ('L2-E5', 'L3-OPS-55') for r in csv.DictReader(open(D + f'paket/registry-{f}.csv', encoding='utf-8'))}
def lama_(i, l):
    if l is None: l = reg[i][reg[i].index(' * MIN('):]      # TERJUAL: seluruh faktor pembatas
    assert l in reg[i], (i, l, reg[i]); return l
M = [(n, i, lama_(i, l), b, n) for i, l, b, n in M]
if __name__ == '__main__':
    w = csv.writer(open(D + 'tertutup/MUTASI.csv', 'w', newline='', encoding='utf-8'), lineterminator='\n')
    w.writerow(['nama', 'id', 'lama', 'baru']); [w.writerow(m[:4]) for m in M]; print(len(M))
