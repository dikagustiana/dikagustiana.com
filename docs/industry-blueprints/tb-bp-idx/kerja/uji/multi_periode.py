"""Uji multi-periode skalar (penasihat P7): periode 0 dari AWAL=0, periode t memakai nilai periode t-1.
Pakai: python3 -I multi.py <paket> [n_periode] [mode_sama: F|T|A] [id tambahan untuk dicetak ...]"""
import sys, csv, glob, random, re, math
sys.path.insert(0, '/home/claude/alat'); import evaluasi as E
TAB = []
def _idx(s):
    TAB.append(s); return len(TAB) - 1
def ganti(t):
    for fn, nm in (('SEBELUM_YTD(', 'PY'), ('AWAL(', 'P'), ('BERIKUT(', 'B')):
        while fn in t:
            i = t.index(fn); j = E._span(t, i, len(fn))
            t = t[:i] + f"{nm}({_idx(t[i+len(fn):j])})" + t[j+1:]
    while True:
        m = re.search(r'(?<![A-Z_])YTD\(', t)
        if not m: break
        i = m.start(); j = E._span(t, i, 4)
        t = t[:i] + f"Y({_idx(t[i+4:j])})" + t[j+1:]
    return t
def komp(rm):
    t = ganti(rm)
    t = t.replace('MIN(L1.0.NOL,', '(')
    t = re.sub(r'(L[123](?:\.[A-Z0-9_]+)+)\[([^\]]*)\]', lambda m: f"S('{m.group(1)}','{E._M(m.group(2))}')" if '=' in m.group(2) else m.group(1), t)
    t = re.sub(r'\[[^\]]*\]', '', t)
    t = re.sub(r"(?<!S\(')\b(L[123](?:\.[A-Z0-9_]+)+)\b(?!')", lambda m: f"V('{m.group(1)}')", t)
    t = re.sub(r'\b(JUMLAH|MAKS|PRODUK_HILIR|PERTAMA)_[a-z]\b', 'ID', t)
    t = re.sub(r'\bARGMAKS_[a-z]\b', 'NOLF', t)
    t = re.sub(r'\bSUSUN_[a-z]\b', 'JML', t)
    for e in E.ENUM: t = re.sub(r"(?<!')\b" + e + r"\b(?!')", repr(e), t)
    t = re.sub(r"(?<!')\b[a-z]\b(?!')", 'None', t)
    return t
KODE = {}
class Per:
    def __init__(s, rows, seed, t, prev, mode='F', tetap=None, paksa=None):
        s.rows, s.seed, s.t, s.prev, s.mode = rows, seed, t, prev, mode
        s.memo = {}; s.stack = set(); s.rnd = {}; s.ymemo = {}; s.tetap = tetap or {}; s.paksa = paksa or {}
    def R(s, key, perperiode=True):
        k = (s.seed, s.t if perperiode else -1, key)
        return random.Random(repr(k)).uniform(1, 2)
    def S(s, i, sel): return s.V(i)
    def ex(s, n):
        key = ('x', n)
        if key in s.memo: return s.memo[key]
        if n not in KODE: KODE[n] = komp(TAB[n])
        v = s.ev(KODE[n]); s.memo[key] = v; return v
    def P(s, n): return s.prev.ex(n) if s.prev else 0.0
    def Y(s, n): return s.ex(n) + (s.prev.Y(n) if s.prev else 0.0)
    def PY(s, n): return s.prev.Y(n) if s.prev else 0.0
    def SAMA(s, a, b):
        if s.mode == 'F': return a == b
        if s.mode == 'T': return True
        f=lambda x: round(x,9) if isinstance(x,float) else repr(x)
        return random.Random(repr((s.seed, f(a), f(b)))).random() < 0.5
    def ev(s, kode):
        g = {'V': s.V, 'R': s.R, 'S': s.S, 'P': s.P, 'Y': s.Y, 'PY': s.PY, 'B': lambda n: 0.0, 'ID': lambda x: x, 'NOLF': lambda x: 0.0, 'JML': lambda *a: sum(a),
             'JUMLAH': lambda *a: sum(x for x in a if isinstance(x, (int, float))), 'MIN': min, 'MAKS': max,
             'JIKA': lambda c, a, b=0.0: a if c else b, 'SAMA': s.SAMA,
             'BULAN_KE': lambda x: s.R('bulan'), 'BULAN_PERTAMA': lambda x: False, 'KOSONG': lambda x: False,
             'HITUNG_KOSONG': lambda x: 0.0, 'BARIS_BP': lambda x: s.R('bp'), 'MIN_BATAS': lambda a, b: min(a, b), 'BULAT_ATAS': lambda x: float(-(-x // 1)),
             'NILAI_KINI': lambda a, r, n: a * n, 'GARIS_LURUS': lambda a, n, t=0: a / n,
             'INDEKS_KUMULATIF': lambda x: 1 + x, 'HARI_DALAM_BULAN': lambda x: 30.0,
             'PILIH_BASIS': lambda *a: a[1] if len(a) > 1 else 1.0, 'None': None, '__builtins__': {}}
        try:
            v = eval(kode, g)
            if isinstance(v, bool): v = float(v)
            if not isinstance(v, (int, float)): v = s.R('x:' + kode)
        except ZeroDivisionError:
            v = s.R('z:' + kode)
        except Exception as e:
            v = float('nan')
        return v
    def V(s, i):
        if i in E.KONST: return E.KONST[i]
        if i in s.paksa: return s.paksa[i]
        if i in s.memo: return s.memo[i]
        r = s.rows.get(i)
        if r is None or r['tipe'] in ('ASUMSI', 'AKTUAL', 'DIMENSI') or not r['rumus'].strip() or i in s.stack:
            v = s.tetap[i] if i in s.tetap else s.R('in:' + i)
        else:
            s.stack.add(i)
            if ('r', i) not in KODE: KODE[('r', i)] = komp(r['rumus'])
            v = s.ev(KODE[('r', i)])
            s.stack.discard(i)
        s.memo[i] = v
        return v
def muat(d):
    rows = []
    for f in sorted(glob.glob(d + '/registry-*.csv')): rows += list(csv.DictReader(open(f, encoding='utf-8')))
    isi = {}
    for r in rows:
        if r.get('masuk_ke'): isi.setdefault(re.sub(r'\[[^\]]*\]', '', r['masuk_ke']), []).append(r['id'])
    out = {}
    for r in rows:
        if r['tipe'] == 'ASUMSI' and len(isi.get(r['id'], [])) == 1: r = dict(r, tipe='RUMUS', rumus=isi[r['id']][0])
        out[r['id']] = r
    return out
def jalan(d, n=3, mode='F', seed=0, tetap=None, paksa=None):
    rows = muat(d); prev = None; ps = []
    for t in range(n):
        p = Per(rows, seed, t, prev, mode, tetap, paksa); ps.append(p); prev = p
    return ps
if __name__ == '__main__':
    d = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 3; mode = sys.argv[3] if len(sys.argv) > 3 else 'F'
    for seed in range(3):
        ps = jalan(d, n, mode, seed)
        print(d.split('/')[-1], mode, seed, ['%.4g' % p.V('L1.15.CEK_NERACA') for p in ps], 'aset', '%.4g' % ps[-1].V('L1.15.TOTAL_ASET'))
        for x in sys.argv[4:]: print('   ', x, ['%.5g' % p.V(x) for p in ps])
