"""Bukti bahwa tiap mutasi di MUTASI.csv mengubah angka pada masukan yang ada. Tiap mutasi dipetakan ke satu saklar di
hitung_tangan.py yang mengubah kebijakan yang sama; hitung tangan diulang dan dibandingkan dengan hitung dasar (yang cocok
dengan keluaran mesin lama /tmp/p04 di semua sel yang dibandingkan). Mesin tidak dijalankan.
Kolom 'laporan' menyebut pos laporan atau akun TB yang ikut berubah; 'RINCI' berarti hanya pos rinci yang berubah."""
import csv, sys
sys.path.insert(0, '/home/claude/backtest/PRD-04/tertutup')
import hitung_tangan as h
sys.path.insert(0, '/home/claude/mesin')
import rumus
D = '/home/claude/backtest/PRD-04/'
reg = {}
for f in ['registry-L1.csv', 'registry-L2-E2.csv', 'registry-L2-E3.csv', 'registry-L2-IF.csv', 'registry-L3-PRD-04.csv']:
    for r in csv.DictReader(open(D + 'paket/' + f, encoding='utf-8')): reg[r['id']] = r['rumus']
SAKLAR = {
    'faktor serap susu tanpa batas atas 1': 'faktor serap tanpa batas 1',
    'upah langsung susu tanpa porsi biaya bersama': 'upah langsung tanpa porsi bersama',
    'upah langsung susu dibagi menurut jam mesin': 'upah langsung E3 menurut jam mesin',
    'susut timbang susu mengalikan harga': 'susut terima susu mengalikan harga',
    'energi susu dari liter keluar tahap': 'energi E3 dari unit keluar',
    'energi minuman dari liter masuk stasiun': 'energi E2 dari unit masuk',
    'krim dinilai pada harga jual penuh': 'krim dinilai pada harga jual penuh',
    'kredit krim tidak mengurangi biaya produksi': 'kredit krim tidak mengurangi',
    'beban pokok krim tidak masuk beban pokok susu': 'beban pokok krim tidak masuk',
    'rendemen standardisasi tidak dikurangi krim': 'krim tidak mengurangi rendemen',
    'harga susu tanpa potongan mutu': 'potongan mutu diabaikan',
    'barang dalam proses susu dibagi hari kerja': 'barang dalam proses dibagi hari kerja',
    'biaya shift susu tidak dikirim ke lapis umum': 'shift E3 tidak dikirim ke lapis umum',
    'shift tambahan minuman tanpa pembulatan ke atas': 'shift tanpa pembulatan',
    'biaya shift minuman tanpa indeks upah': 'biaya shift tanpa indeks upah',
    'biaya shift minuman dibagi menurut jam orang': 'shift E2 dibagi menurut jam orang',
    'sisa upah minuman tanpa mengurangi biaya shift': 'sisa upah E2 tanpa mengurangi shift',
    'batch disetel ulang tidak mengurangi bahan minuman': 'setel ulang tidak mengurangi bahan',
    'potongan lot bahan minuman tanpa porsi lot': 'potongan lot tanpa porsi',
    'bagian mengikuti kegiatan minuman tidak masuk overhead produk': 'bagian mengikuti kegiatan tidak dibebankan ke produk',
    'air minum dalam kemasan dihitung masuk pencampuran sirup': 'AMDK masuk pencampuran',
    'penjualan internal tidak dieliminasi dari beban pokok': 'penjualan internal tidak dieliminasi dari beban pokok',
    'bagian internal susu tetap menjadi dasar piutang dan PPN': 'dasar piutang tanpa internal',
    'pembelian bersih tanpa pengurangan penjualan internal': 'pembelian bersih tanpa internal',
    'energi proses susu tidak ikut biaya konversi diserap': 'energi E3 tidak diserap',
    'overhead minuman tidak ikut biaya konversi diserap': 'overhead E2 tidak diserap',
}
LAP = {'L1.15.PENDAPATAN': 'pendapatan', 'L1.15.HPP': 'beban pokok', 'L1.14.UTANG_BAHAN': 'utang usaha (MK_LIAB)',
       'L1.14.PIUTANG': 'piutang (MK_ASET)', 'L1.15.PERSEDIAAN_ENGINE': 'persediaan (MK_ASET)', 'L1.9.BIAYA_SDM': 'beban SDM (TB)'}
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
    ok = n == 1 and (lp or ri); gagal += not ok
    bl = lambda d: sorted({h.P[t][5:] for s in d.values() for t in s})
    jalur = ', '.join(LAP[i] for i in lp) if lp else 'RINCI saja'
    print(f"{'OK ' if ok else 'CEK'} n={n} bulan={bl(lp) or bl(ri)} rinci={len(ri)}  {r['nama']}  -> {jalur}")
print('semua mutasi mengubah angka dan lama muncul tepat sekali' if not gagal else f'{gagal} perlu dicek')
