"""Menulis MUTASI.csv. Nama mutasi sekaligus bendera yang dipakai bukti_mutasi.py untuk meniru mutasi di hitung_tangan.py."""
import csv
D = '/home/claude/backtest/OPS-58/'
E, X = 'L2.E5.', 'L3.OPS58.'
M = [
 (E + 'UNIT_TERSEDIA', ' - L2.E5.UNIT_TUTUP[t]', '', 'rig dalam perawatan besar tetap dijual'),
 (E + 'KAP_BULAN', 'L2.E5.HARI_JUAL[t]', 'L1.1.HARI_KAL', 'kapasitas tanpa mengurangi hari henti inspeksi'),
 (E + 'TERJUAL', None, '', 'terjual tidak dibatasi kapasitas'),
 (X + 'POTONGAN_HENTI_PCT', 'L3.OPS58.NPT_KONTRAKTOR[t]', 'L1.0.NOL', 'potongan henti tidak dipakai'),
 (E + 'KLAIM', ' - L2.E5.DISKON[t,c]', '', 'sengketa dihitung sebelum potongan henti'),
 (X + 'TARIF_LAYANAN_NETO', ' * (L1.0.SATU - L3.OPS58.LAYANAN_DITOLAK_PCT[q])', '', 'layanan ditolak tidak mengurangi tarif'),
 (E + 'VOL_LAYANAN', 'L2.E5.TERJUAL[t,c]', 'L2.E5.PERMINTAAN_BP[t,c]', 'layanan dihitung dari hari rig diminta'),
 (X + 'MOBILISASI_DITERIMA', 'L3.OPS58.PORSI_MOBILISASI_MUKA[c] * ', '', 'seluruh tagihan diterima di muka'),
 (E + 'IF_DASAR_PIUTANG', ' - L2.E5.DIAKUI_MUKA[c]', '', 'dasar tagihan tidak dikurangi mobilisasi yang diperhitungkan'),
 (E + 'IF_DASAR_PPN', ' + L2.E5.TERIMA_MUKA[c]', '', 'mobilisasi diterima di muka tidak kena PPN'),
 (E + 'ASET_KONTRAK', 'JUMLAH_t(L2.E5.PDPT_NETO[t,c])', 'L2.E5.PDPT_NETO_KANAL[c]', 'aset kontrak termasuk layanan'),
 (E + 'HARGA_BAHAN', ' * L1.1.KURS', '', 'harga dolar tidak dikali kurs'),
 (E + 'STOK_TARGET', 'BERIKUT(L2.E5.PAKAI_M[m])', 'L2.E5.PAKAI_M[m]', 'target stok bahan memakai bulan berjalan'),
 (E + 'PAKAI_RP', 'L2.E5.HARGA_RATA[m]', 'L2.E5.HARGA_BAHAN[m]', 'pemakaian dinilai harga beli bulan itu'),
 (E + 'UPAH_VARIABEL', 'L2.E5.JAM_ORANG_T[t: L2.E5.BASIS_UPAH=JAM]', 'L2.E5.JAM_ORANG_T[t]', 'upah harian untuk semua kelas'),
 (E + 'UPAH_T', 'L2.E5.JAM_ORANG_T[t] / JUMLAH_t(L2.E5.JAM_ORANG_T[t])', 'L2.E5.JAM_MESIN_T[t] / JUMLAH_t(L2.E5.JAM_MESIN_T[t])', 'upah langsung dibagi menurut jam alat'),
 (E + 'POOL_AIR_GERAK', 'L2.E5.VOL_OUTPUT_T[t]', 'L2.E5.JAM_MESIN_T[t]', 'tarif air memakai jam alat'),
 (E + 'POOL_NILAI', 'L2.E5.POOL_LISTRIK_POKOK', 'L2.E5.POOL_LISTRIK', 'bagian listrik mengikuti kegiatan ikut nilai pool'),
 (E + 'POOL_TUNAI', ' + L2.E5.POOL_PEML_BANG', '', 'biaya mobilisasi tidak masuk biaya operasi tunai'),
 (E + 'FAKTOR_SERAP', 'L2.E5.OKUPANSI_TOTAL / L2.E5.OKUPANSI_NORMAL', 'L2.E5.OKUPANSI_TOTAL', 'faktor serap tanpa utilisasi normal'),
 (E + 'IDLE', None, '', 'pool tanpa basis tidak dibebankan'),
 (E + 'OVH_T', ' + L2.E5.OVH_GERAK[t]', '', 'bagian mengikuti kegiatan tidak masuk overhead per kelas'),
 (E + 'IF_HPP', ' + L2.E5.IDLE', '', 'beban kapasitas menganggur tidak masuk beban pokok'),
 (E + 'BIAYA_BAHAN_Q', 'L2.E5.HARGA_RATA[m]', 'L1.0.NOL', 'biaya bahan sub-kontrak tidak dibebankan'),      # revisi 11: akun HPP
]
POTONG = {E + 'TERJUAL': ' * MIN(', E + 'IDLE': ' + JUMLAH_g(JIKA('}      # seluruh ekor rumus mulai potongan ini
reg = {r['id']: r['rumus'] for f in ('L2-E5', 'L3-OPS-58') for r in csv.DictReader(open(D + f'paket/registry-{f}.csv', encoding='utf-8'))}
def lama_(i, l):
    if l is None: l = reg[i][reg[i].index(POTONG[i]):]
    assert l in reg[i], (i, l, reg[i]); return l
M = [(n, i, lama_(i, l), b, n) for i, l, b, n in M]
if __name__ == '__main__':
    w = csv.writer(open(D + 'tertutup/MUTASI.csv', 'w', newline='', encoding='utf-8'), lineterminator='\n')
    w.writerow(['nama', 'id', 'lama', 'baru']); [w.writerow(m[:4]) for m in M]; print(len(M))
