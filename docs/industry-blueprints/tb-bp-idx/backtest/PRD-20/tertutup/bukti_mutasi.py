"""Bukti bahwa tiap mutasi di MUTASI.csv mengubah angka pada masukan yang ada. Tiap mutasi dipetakan ke satu saklar di
hitung_tangan.py yang mengubah kebijakan yang sama; hitung tangan diulang dan dibandingkan dengan hitung dasar (yang cocok
dengan keluaran mesin lama /tmp/p20 di semua 1254 sel yang dibandingkan). Mesin tidak dijalankan.
Kolom 'laporan' menyebut pos laporan (atau pos lapis umum yang langsung menjadi pos laporan) yang ikut berubah;
'HANYA RINCI' berarti hanya pos rinci yang berubah pada hitung tangan ini."""
import csv, sys
sys.path.insert(0, '/home/claude/backtest/PRD-20/tertutup')
import hitung_tangan as h
sys.path.insert(0, '/home/claude/mesin')
import rumus
D = '/home/claude/backtest/PRD-20/'
reg = {}
for f in ['registry-L1.csv', 'registry-L2-E2.csv', 'registry-L2-E3.csv', 'registry-L2-IF.csv', 'registry-L3-PRD-20.csv']:
    for r in csv.DictReader(open(D + 'paket/' + f, encoding='utf-8')): reg[r['id']] = r['rumus']
SAKLAR = {
    'faktor serap kayu tanpa batas atas 1': 'faktor serap kayu tanpa batas 1',
    'susut terima kayu mengalikan harga': 'susut terima kayu mengalikan harga',
    'potongan lot kayu tanpa porsi lot': 'potongan lot kayu tanpa porsi',
    'energi kayu dari m3 keluar tahap': 'energi kayu dari unit keluar',
    'sebetan dinilai pada harga jual penuh': 'sebetan dinilai pada harga jual penuh',
    'kredit sebetan tidak mengurangi biaya produksi': 'kredit sebetan tidak mengurangi',
    'beban pokok sebetan tidak masuk beban pokok kayu': 'beban pokok sebetan tidak masuk',
    'barang dalam proses kayu dibagi hari kerja': 'barang dalam proses kayu dibagi hari kerja',
    'borongan gergaji dari m3 masuk': 'borongan gergaji dari unit masuk',
    'tarif pool listrik kayu tanpa indeks inflasi': 'tarif listrik kayu tanpa indeks inflasi',
    'energi mebel dari unit masuk stasiun': 'energi mebel dari unit masuk',
    'shift tambahan mebel tanpa pembulatan ke atas': 'shift tanpa pembulatan',
    'biaya shift mebel tanpa indeks upah': 'biaya shift tanpa indeks upah',
    'biaya shift mebel dibagi menurut jam orang': 'shift mebel dibagi menurut jam orang',
    'sisa upah mebel tanpa mengurangi biaya shift': 'sisa upah mebel tanpa mengurangi shift',
    'reject daur ulang tidak mengurangi bahan mebel': 'daur reject tidak mengurangi bahan',
    'produk KW dari reject komponen saja': 'produk KW dari reject komponen saja',
    'penjualan KW mengurangi biaya produksi mebel': 'produk KW mengurangi biaya produksi',
    'kayu kotor tanpa faktor sisa': 'faktor sisa diabaikan',
    'ulang finishing tidak menambah cat': 'ulang finishing tidak menambah cat',
    'volume transfer memakai pemakaian papan mebel': 'transfer memakai pemakaian papan',
    'penjualan internal tidak dieliminasi dari beban pokok': 'penjualan internal tidak dieliminasi dari beban pokok',
    'energi mebel tidak ikut biaya konversi yang diserap': 'energi mebel tidak ikut biaya konversi',
    'kredit sebetan mengurangi biaya konversi yang diserap': 'kredit sebetan mengurangi biaya konversi',
}
LAP = {'L1.15.PENDAPATAN': 'pendapatan', 'L1.15.HPP': 'beban pokok', 'L1.14.UTANG_BAHAN': 'utang usaha (MK_LIAB)',
       'L1.14.PIUTANG': 'piutang (MK_ASET)', 'L2.IF.SALDO_PERSEDIAAN': 'persediaan (MK_ASET)', 'L1.13.PPN_KELUARAN': 'PPN keluaran',
       'L2.IF.OVH_TUNAI': 'akrual dan PPN masukan', 'L2.IF.UPAH_VARIABEL': 'upah harian (TB)'}
RINCI = {r['id'] for r in csv.DictReader(open(D + 'POS-RINCI.csv', encoding='utf-8'))}
dasar = h.hitung()


def beda(R, ids):
    out = {}
    for k, v in R.items():
        if k[0] in ids:
            b = dasar.get(k, [0, 0, 0])
            for t in range(3):
                if abs(v[t] - b[t]) > max(0.5, 1e-9 * abs(b[t])): out.setdefault(k[0], set()).add(h.P[t])
    return out


semua = True
for r in csv.DictReader(open(D + 'tertutup/MUTASI.csv', encoding='utf-8')):
    ru = reg[r['id']]
    assert r['lama'] in ru, r['nama']
    rumus.parse(ru.replace(r['lama'], r['baru'], 1))
    R = h.hitung(frozenset([SAKLAR[r['nama']]]))
    lap = beda(R, set(LAP)); rin = beda(R, RINCI)
    ok = bool(lap or rin); semua &= ok
    ket = ', '.join(sorted(LAP[i] for i in lap)) if lap else 'HANYA RINCI'
    print(f"{'BERUBAH' if ok else 'TIDAK BERUBAH':<14} rinci {len(rin):>2} id | laporan: {ket} | {r['nama']}")
print('semua mutasi mengubah angka' if semua else 'ADA MUTASI YANG TIDAK MENGUBAH ANGKA')
