"""Bukti bahwa tiap mutasi di MUTASI.csv mengubah angka pada masukan yang ada. Tiap mutasi dipetakan ke satu saklar di
hitung_tangan.py yang mengubah kebijakan yang sama; hitung tangan diulang dan dibandingkan dengan hitung dasar (yang cocok
dengan keluaran mesin /tmp/p15 di semua sel yang dibandingkan). Mesin tidak dijalankan.
Kolom 'laporan' menyebut pos laporan atau akun TB yang ikut berubah; 'RINCI saja' berarti hanya pos rinci yang berubah."""
import csv, sys
sys.path.insert(0, '/home/claude/backtest/PRD-15/tertutup')
import hitung_tangan as h
sys.path.insert(0, '/home/claude/mesin')
import rumus
D = '/home/claude/backtest/PRD-15/'
reg = {}
for f in ['registry-L1.csv', 'registry-L2-E2.csv', 'registry-L2-E3.csv', 'registry-L2-IF.csv', 'registry-L3-PRD-15.csv']:
    for r in csv.DictReader(open(D + 'paket/' + f, encoding='utf-8')): reg[r['id']] = r['rumus']
SAKLAR = {
    'faktor serap ubin tanpa batas atas 1': 'faktor serap tanpa batas 1',
    'upah langsung ubin dibagi menurut jam mesin': 'upah langsung ubin menurut jam mesin',
    'susut terima bahan ubin mengalikan harga': 'susut terima ubin mengalikan harga',
    'energi ubin dari m2 keluar tahap': 'energi ubin dari unit keluar',
    'energi sanitasi dari unit masuk stasiun': 'energi sanitasi dari unit masuk',
    'ikutan ubin dinilai pada harga jual penuh': 'ikutan dinilai pada harga jual penuh',
    'kredit ikutan tidak mengurangi biaya produksi ubin': 'kredit ikutan tidak mengurangi',
    'beban pokok ikutan tidak masuk beban pokok ubin': 'beban pokok ikutan tidak masuk',
    'ikutan ubin dari m2 keluar sortir': 'ikutan dari unit keluar sortir',
    'sampel uji tidak mengurangi rendemen sortir': 'sampel uji tidak mengurangi rendemen sortir',
    'daur ulang body tanpa regrind sortir': 'daur ulang ubin tanpa regrind',
    'harga ubin tanpa premi seri': 'premi seri tidak dipakai',
    'tarif pool listrik ubin tanpa indeks inflasi': 'tarif pool listrik tanpa indeks inflasi',
    'utilisasi ubin memakai jam shift tambahan': 'utilisasi memakai jam shift tambahan',
    'biaya shift sanitasi tanpa indeks upah': 'biaya shift tanpa indeks upah',
    'biaya shift sanitasi dibagi menurut jam orang': 'shift sanitasi dibagi menurut jam orang',
    'sisa upah sanitasi tanpa mengurangi biaya shift': 'sisa upah sanitasi tanpa mengurangi shift',
    'potongan lot bahan sanitasi tanpa porsi lot': 'potongan lot tanpa porsi',
    'ubin lantai paket dihitung dari unit dituang': 'ubin lantai dari unit dituang',
    'produk KW dikurangi porsi daur ulang slip': 'KW dikurangi daur ulang slip',
    'barang dalam proses sanitasi dibagi hari kerja': 'barang dalam proses dibagi hari kerja',
    'penjualan internal tidak dieliminasi dari beban pokok': 'penjualan internal tidak dieliminasi dari beban pokok',
    'pembelian bersih tanpa pengurangan penjualan internal': 'pembelian bersih tanpa internal',
    'energi proses ubin tidak ikut biaya konversi diserap': 'energi E3 tidak diserap',
    'overhead sanitasi tidak ikut biaya konversi diserap': 'overhead E2 tidak diserap',
}
LAP = {'L1.15.PENDAPATAN': 'pendapatan', 'L1.15.HPP': 'beban pokok', 'L1.14.UTANG_BAHAN': 'utang usaha (MK_LIAB)',
       'L1.14.PIUTANG': 'piutang (MK_ASET)', 'L1.15.PERSEDIAAN_ENGINE': 'persediaan (MK_ASET)', 'L1.9.BIAYA_SDM': 'beban SDM (TB)',
       'L1.15.PDPT_SAMPINGAN_TB': 'akun PDPT_SAMPINGAN'}
RINCI = {r['id'] for r in csv.DictReader(open(D + 'POS-RINCI.csv', encoding='utf-8'))}
dasar = h.hitung()
def beda(R, ids):
    out = {}
    for k, v in R.items():
        if k[0] in ids:
            b = dasar.get(k, [0, 0, 0])
            for t in range(3):
                if abs(v[t] - b[t]) > max(0.01, 1e-9 * abs(b[t])): out.setdefault(k[0], set()).add(t)
    return out
gagal = 0
for r in csv.DictReader(open(D + 'tertutup/MUTASI.csv', encoding='utf-8')):
    n = reg[r['id']].count(r['lama']); rumus.parse(reg[r['id']].replace(r['lama'], r['baru'], 1))
    R = h.hitung(frozenset([SAKLAR[r['nama']]]))
    lp = beda(R, LAP); ri = beda(R, RINCI)
    ok = n == 1 and bool(lp or ri); gagal += not ok
    bl = lambda d: sorted({h.P[t][5:] for s in d.values() for t in s})
    jalur = ', '.join(LAP[i] for i in lp) if lp else 'RINCI saja'
    print(f"{'OK ' if ok else 'CEK'} n={n} bulan={bl(lp) or bl(ri)} rinci={len(ri)}  {r['nama']}  -> {jalur}")
print('gagal:', gagal)
