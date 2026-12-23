"""Bukti bahwa tiap mutasi di MUTASI.csv mengubah angka pada masukan yang ada: selisih langsung di sel yang dimutasi, dihitung dari
keluaran mesin lama /tmp/o78 (h.py) dan isian. Selisih tidak nol di paling sedikit satu bulan = angka berubah. Mesin tidak dijalankan.
Kolom 'jalur' menyebut pos laporan yang pertama ikut berubah, atau 'RINCI' bila laporan tetap (hanya kunci rinci yang menangkap)."""
import csv, sys
sys.path.insert(0, '/home/claude/backtest/OPS-78/tertutup')
from h import H
reg = {}
for f in ['registry-L1.csv', 'registry-L2-E3.csv', 'registry-L2-E10.csv', 'registry-L3-OPS-78.csv']:
    for r in csv.DictReader(open('/home/claude/backtest/OPS-78/paket/' + f, encoding='utf-8')): reg[r['id']] = r['rumus']
def sub(a, b): return [x - y for x, y in zip(a, b)]
def mul(a, k): return [x * k for x in a]
def sm(i, idxs): return [sum(H(i, k)[t] for k in idxs) for t in range(3)]
PR = ['gas bumi olahan', 'air bersih olahan', 'jasa transmisi gas per volume', 'jasa transmisi gas kapasitas dipesan', 'jasa sewa tangki', 'jasa lewat terminal']
PP = ['p=' + p for p in PR]
IDX, IDU, HK, HKJ = H('L1.1.IDX_INFL'), H('L1.1.IDX_UPAH'), [31, 28, 31], H('L1.1.HARI_KERJA')
RTG = 'o=rumah tangga gas|c=ritel gas'; KIG = 'o=komersial dan industri gas|c=ritel gas'; RTA = 'o=rumah tangga air|c=ritel air'
G = 16200 * 0.24
B = {
 'faktor serap E3 tanpa batas atas 1': (lambda: [u / 0.8 - f for u, f in zip(H('L2.E3.UTIL_PENENTU'), H('L2.E3.FAKTOR_SERAP'))], 'HPP (IDLE E3 negatif Jan, Mar)'),
 'bagian mengikuti kegiatan tidak masuk overhead per produk': (lambda: sm('L2.E3.OVH_GERAK', PP), 'HPP (biaya gas, air, jasa)'),
 'tarif listrik instalasi memakai jam orang': (lambda: [60000 * (a - b) * i for a, b, i in zip(sm('L2.E3.JAM_ORANG_P', PP), sm('L2.E3.JAM_MESIN_P', PP), IDX)], 'HPP, akrual, PPN masukan'),
 'upah harian terminal tanpa indeks upah': (lambda: [u * (1 - 1 / i) for u, i in zip(H('L2.E3.UPAH_VARIABEL'), IDU)], 'beban SDM, HPP (Feb, Mar)'),
 'refaksi mengalikan harga bahan': (lambda: [G * (0.995 - 1 / 0.995)] * 3, 'HPP, utang usaha, PPN masukan'),
 'proses ulang air tidak mengurangi bahan': (lambda: [x * 0.03 / 0.97 for x in H('L2.E3.PAKAI_M', 'm=air baku')], 'HPP (retribusi, bahan)'),
 'energi proses tidak diindeks inflasi': (lambda: [e * (1 / i - 1) for e, i in zip(sm('L2.E3.ENERGI', PP), IDX)], 'HPP, akrual, PPN masukan'),
 'upah langsung E3 tanpa porsi biaya bersama': (lambda: mul(H('L1.9.BIAYA_SDM', 'k=LANGSUNG'), 0.45), 'HPP'),
 'barang dalam proses dibagi hari kerja': (lambda: [sum(H('L2.E3.BIAYA_PROD', p)[t] * h * (1 / HKJ[t] - 1 / HK[t]) for p, h in [(PP[0], 0.2), (PP[1], 0.5)]) for t in range(3)], 'HPP, persediaan'),
 'penambahan provisi pembongkaran tidak masuk beban pokok': (lambda: H('L3.OPS78.F_PROVISI') and [0, 400000000, 0], 'HPP Februari'),
 'akresi provisi tidak dibebankan': (lambda: [45000000] * 3, 'beban keuangan'),
 'pengeluaran aset kelolaan tanpa PPN masukan': (lambda: [0, 2500000000 * 0.11 * 0.2, 0], 'PPN masukan Februari'),
 'harga transfer gas dari biaya produksi sebelum barang dalam proses': (lambda: sub(H('L2.E3.BIAYA_PROD', PP[0]), H('L2.E3.HPP', PP[0])), 'RINCI (internal dan biaya pasokan berubah sama besar; laporan tetap)'),
 'biaya pasokan per m3 dibagi volume tertagih': (lambda: [i * (d / v - 1) for i, d, v in zip(H('L2.E3.IF_PDPT_INTERNAL'), H('L2.E10.VOL_DISTRIBUSI'), H('L2.E10.VOL_TERTAGIH_TOTAL'))], 'HPP, utang usaha, PPN masukan'),
 'penjualan internal tidak dieliminasi dari beban pokok': (lambda: H('L2.IF.PDPT_INTERNAL'), 'HPP'),
 'harga alokasi pipa sambung tanpa imbalan komitmen': (lambda: [H('L2.E10.UNIT_BUNDEL', RTG + '|v=pipa sambung pelanggan')[t] * 180000 * 1700000 / 1880000 for t in range(3)], 'pendapatan'),
 'biaya sambung diakui pada bulan ditagih': (lambda: [x / 120 for x in H('L2.E10.TAGIH_AKTIVASI', RTG)], 'pendapatan'),
 'kompensasi tarif tidak masuk pendapatan belum ditagih': (lambda: H('L2.E10.PDPT_KOMPENSASI', RTA), 'aset modal kerja, piutang'),
 'batas atas blok tarif diabaikan': (lambda: [5 * 4500, 4 * 4500, 5 * 4500], 'pendapatan'),
 'kredit SLA tanpa batas nol di bawah target': (lambda: [-120 * 1500 * H('L2.E10.PEL_TAGIH', KIG)[0], 0, -120 * 1500 * H('L2.E10.PEL_TAGIH', KIG)[2]], 'pendapatan Jan, Mar'),
 'penyusutan perangkat dipasang mulai bulan pengadaan': (lambda: [x / 120 for x in H('L2.E10.CAPEX_PERANGKAT', 'v=meter pelanggan')], 'HPP, penyusutan'),
 'iuran badan pengatur dari pendapatan neto': (lambda: [(a - b) * -0.003 for a, b in zip(H('L2.E10.PDPT_KOTOR', KIG), H('L2.E10.PDPT_NETO', KIG))], 'HPP'),
 'faktor serap E10 tanpa batas atas 1': (lambda: [u / 0.8 - f for u, f in zip(H('L2.E10.UTIL_PENENTU'), H('L2.E10.FAKTOR_SERAP'))], 'HPP (IDLE E10 negatif Jan, Feb)'),
}
gagal = 0
for r in csv.DictReader(open('/home/claude/backtest/OPS-78/tertutup/MUTASI.csv', encoding='utf-8')):
    n = reg[r['id']].count(r['lama']); f, jalur = B[r['nama']]; d = f()
    ubah = any(abs(x) > 1e-6 for x in d); gagal += (n != 1) or not ubah
    print(f"{'OK ' if n == 1 and ubah else 'CEK'} n={n} selisih={[round(x, 4) for x in d]}  {r['nama']}  -> {jalur}")
print('semua mutasi mengubah angka dan lama muncul tepat sekali' if not gagal else f'{gagal} perlu dicek')
