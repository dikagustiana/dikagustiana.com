"""Banding keluaran mesin sebelum dan sesudah revisi registry 10 tahap 1 (BP-SKEMA §18, kerja/REVISI-10.md).
Pakai: python3 -I banding_revisi10.py <folder garis dasar> <folder sesudah> <folder paket> [--rinci]
Paket di luar daftar KENA wajib nol sel berubah; sel baru hanya boleh dari baris atau akun baru dan harus bernilai nol.
Semua paket: CEK_NERACA nol (sisa pembulatan paling besar satu per sejuta rupiah), jumlah akun neraca di TB nol, tanpa GALAT baru.
Jumlah akun laba rugi + laba bersih kumulatif dilaporkan, tidak diuji: masih memuat akun reklasifikasi yang menunggu keputusan."""
import csv, os, re, sys
from collections import defaultdict
from decimal import Decimal as D

A, B, P = sys.argv[1:4]; RINCI = '--rinci' in sys.argv
KENA = {'OPS-49', 'OPS-50', 'OPS-52', 'OPS-53', 'OPS-54', 'OPS-63', 'OPS-68', 'OPS-74', 'OPS-67', 'OPS-70', 'OPS-73', 'PRD-60'}
BARU = re.compile(r'^(L2\.E8\.(KAPITAL_SDM_TL|KAPITAL_STAF|SISA_MASA_PENGEMBANGAN|PENGEMBANGAN_AWAL_(LEPAS|SISA))|L2\.E10\.KAPITAL_PENGURANG|L2\.E12\.PPN_PIUTANG)$')
HAPUS = {'L2.E8.UTANG_GAJI', 'L2.E8.HARI_UTANG_GAJI', 'L3.OPS63.HARI_GAJI_E8', 'L3.OPS68.HARI_UTANG_GAJI_E8', 'L3.OPS74.HARI_UTANG_GAJI_E8'}
EPS = D('0.000001')


def muat(f, kol):
    with open(f, encoding='utf-8') as fh: return {tuple(r[k] for k in kol): r['nilai'] for r in csv.DictReader(fh)}
def d(v): return D(v) if v not in ('', 'GALAT', None) else D(0)
def jt(v): return f'{float(v) / 1e6:,.3f}'


gagal = 0
for k in sorted(os.listdir(A)):
    salah = []
    a, b = (muat(os.path.join(x, k, 'hasil.csv'), ('id', 'indeks', 'periode')) for x in (A, B))
    ta, tb = (muat(os.path.join(x, k, 'tb_akhir.csv'), ('akun', 'periode')) for x in (A, B))
    T = sorted({c[2] for c in b})
    beda = [c for c in a if c in b and a[c] != b[c]]
    hilang = [c for c in a if c not in b]; baru = [c for c in b if c not in a]
    tbeda = [c for c in ta if c in tb and ta[c] != tb[c]]
    thilang = [c for c in ta if c not in tb]; tbaru = [c for c in tb if c not in ta]
    if any(c[0] not in HAPUS for c in hilang): salah.append(('hilang', [c for c in hilang if c[0] not in HAPUS][:3]))
    if any(not BARU.match(c[0]) for c in baru): salah.append(('baru', [c for c in baru if not BARU.match(c[0])][:3]))
    if [c for c in b if b[c] == 'GALAT' and a.get(c) != 'GALAT']: salah.append('GALAT baru')
    if k not in KENA:
        if beda or hilang or tbeda or thilang: salah.append(('berubah', beda[:3], hilang[:3], tbeda[:3], thilang[:3]))
        if any(d(b[c]) for c in baru) or any(d(tb[c]) for c in tbaru): salah.append('sel baru tidak nol')
    cek = [d(b[('L1.15.CEK_NERACA', '', t)]) for t in T]
    if any(abs(x) > EPS for x in cek): salah.append(('CEK_NERACA', cek))
    with open(os.path.join(P, k, 'akun-tb-usulan.csv'), encoding='utf-8') as fh: J = {r['kunci']: r['jenis'] for r in csv.DictReader(fh)}
    ner = [sum(d(v) for (x, t), v in tb.items() if t == tt and J.get(x) in ('aset', 'liabilitas', 'ekuitas')) for tt in T]
    asing = {x for x, _ in tb if x not in J}
    if any(abs(x) > EPS for x in ner): salah.append(('TB neraca', [jt(x) for x in ner]))
    if asing: salah.append(('akun di luar daftar', asing))
    gagal += bool(salah)
    if salah or k in KENA or baru or RINCI:
        print(k, 'GAGAL' if salah else 'ok', f'beda={len(beda)} hilang={len(hilang)} baru={len(baru)} | TB beda={len(tbeda)} hilang={len(thilang)} baru={len(tbaru)}', salah or '')
    if RINCI and k in KENA:
        lb = kum = D(0); lr = []
        for tt in T:
            kum += d(b[('L1.15.LABA_BERSIH', '', tt)])
            lr.append(sum(d(v) for (x, t), v in tb.items() if t == tt and J.get(x) in ('beban', 'pendapatan')) + kum)
        print('   akun laba rugi + laba kumulatif:', ' / '.join(jt(x) for x in lr))
        S = defaultdict(lambda: [D(0)] * len(T)); 
        for c in set(a) | set(b):
            if c[0].startswith(('L1.13.', 'L1.14.', 'L1.15.')) or c[0] in ('L1.12.PINJAMAN', 'L1.12.BUNGA') or c[0] in HAPUS or c[0].startswith('L2.E8.PDPT_TAGIH') or (c[0].startswith('L3.OPS52') and c[0].endswith(('KAS', 'BPJS'))):
                S[c[0]] = [x + (d(b.get(c)) - d(a.get(c)) if t == c[2] else 0) for x, t in zip(S[c[0]], T)]
        for i in sorted(S):
            if any(abs(x) > EPS for x in S[i]): print(f'   {i:34s}', ' / '.join(jt(x) for x in S[i]))
        for x in sorted({c[0] for c in set(ta) | set(tb)}):
            v = [d(tb.get((x, t))) - d(ta.get((x, t))) for t in T]
            if any(abs(z) > EPS for z in v): print(f'   TB {x:31s}', ' / '.join(jt(z) for z in v), '| akhir', ' / '.join(jt(d(tb.get((x, t)))) for t in T))
print('paket gagal', gagal, 'dari', len(os.listdir(A)))
sys.exit(1 if gagal else 0)
