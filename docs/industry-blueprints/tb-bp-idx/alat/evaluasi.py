"""Evaluator kasar rumus registry dengan angka acak (dimensi diciutkan ke skalar).
Dipakai validator untuk mendeteksi CEK identitas: CEK yang nol untuk semua isian acak."""
import random, re, math

ID_RE = re.compile(r'\bL[123](?:\.[A-Z0-9_]+)+')
BEBAS = ('AWAL(', 'BERIKUT(', 'SEBELUM_YTD(')
ENUM = ['AKTUAL','BP','LANGSUNG','TIDAK_LANGSUNG','STAF_PABRIK','JUAL','UMUM','PABRIK','JAM','BORONG','BULANAN',
        'REVOLVER','BERJANGKA','DEBIT','KREDIT',
        'BAGUS','PROSES','MASUK','YA']  # Fase 6 A-01: basis pakai bahan dan penanda stasiun proses
KONST = {'L1.0.NOL': 0.0, 'L1.0.SATU': 1.0, 'L1.0.BULAN_PER_TAHUN': 12.0, 'L1.0.GRAM_PER_KG': 1000.0}

_M = lambda x: re.sub(r'[^A-Za-z0-9]', '_', x)

def _span(t, i, n):
    d = 0
    for j in range(i + n - 1, len(t)):
        if t[j] == '(': d += 1
        elif t[j] == ')':
            d -= 1
            if d == 0: return j
    return len(t) - 1

def _ganti_bebas(t):
    k = 0
    for fn in BEBAS:
        while fn in t:
            i = t.index(fn); j = _span(t, i, len(fn))
            t = t[:i] + f"R('{_M(t[i:j+1])}')" + t[j + 1:]; k += 1
    return t

def _kompilasi(rm):
    t = _ganti_bebas(rm)
    t = t.replace('MIN(L1.0.NOL,', '(')
    t = re.sub(r'(L[123](?:\.[A-Z0-9_]+)+)\[([^\]]*)\]', lambda m: f"S('{m.group(1)}','{_M(m.group(2))}')" if '=' in m.group(2) else m.group(1), t)
    t = re.sub(r'\[[^\]]*\]', '', t)
    t = re.sub(r"(?<!S\(')\b(L[123](?:\.[A-Z0-9_]+)+)\b(?!')", lambda m: f"V('{m.group(1)}')", t)
    t = re.sub(r'\b(JUMLAH|MAKS|PRODUK_HILIR|PERTAMA)_[a-z]\b', 'ID', t)
    t = re.sub(r'\bARGMAKS_[a-z]\b', 'NOLF', t)
    t = re.sub(r'\bSUSUN_[a-z]\b', 'JML', t)
    for e in ENUM: t = re.sub(r"(?<!')\b" + e + r"\b(?!')", repr(e), t)
    t = re.sub(r"(?<!')\b[a-z]\b(?!')", 'None', t)
    return t

class Evaluator:
    def __init__(self, rows):
        isi = {}
        for r in rows:
            if r.get('masuk_ke'): isi.setdefault(re.sub(r'\[[^\]]*\]', '', r['masuk_ke']), []).append(r['id'])
        self.rows = {}
        for r in rows:
            if r['tipe'] == 'ASUMSI' and len(isi.get(r['id'], [])) == 1:
                r = dict(r, tipe='RUMUS', rumus=isi[r['id']][0])  # sel berpengisi tunggal dinilai sama dengan pengisinya
            self.rows[r['id']] = r
        self.kode = {}
    def nilai(self, i, seed):
        self.seed = seed; self.memo = {}; self.stack = set(); self.rnd = {}
        return self.V(i)
    def S(self, i, sel):
        r = self.rows.get(i)
        if r is None or r['tipe'] in ('ASUMSI', 'AKTUAL', 'DIMENSI'): return self.R('in:' + i + '|' + sel)
        return self.V(i) * self.R('sel:' + i + '|' + sel)
    def R(self, key):
        if key not in self.rnd:
            self.rnd[key] = random.Random(hash((self.seed, key)) & 0xffffffff).uniform(1, 2)
        return self.rnd[key]
    def V(self, i):
        if i in KONST: return KONST[i]
        if i in self.memo: return self.memo[i]
        r = self.rows.get(i)
        if r is None or r['tipe'] in ('ASUMSI', 'AKTUAL', 'DIMENSI') or not r['rumus'].strip() or i in self.stack:
            v = self.R('in:' + i)
        else:
            self.stack.add(i)
            if i not in self.kode: self.kode[i] = _kompilasi(r['rumus'])
            g = {'V': self.V, 'R': self.R, 'S': self.S, 'ID': lambda x: x, 'NOLF': lambda x: 0.0, 'JML': lambda *a: sum(a),
                 'JUMLAH': lambda *a: sum(x for x in a if isinstance(x, (int, float))), 'MIN': min, 'MAKS': max,
                 'JIKA': lambda c, a, b=0.0: a if c else b, 'SAMA': lambda a, b: a == b,
                 'BULAN_KE': lambda x: self.R('bulan'), 'BULAN_PERTAMA': lambda x: False, 'KOSONG': lambda x: False,
                 'HITUNG_KOSONG': lambda x: 0.0, 'BARIS_BP': lambda x: self.R('bp'), 'MIN_BATAS': lambda a, b: min(a, b), 'BULAT_ATAS': lambda x: float(-(-x // 1)),
                 'NILAI_KINI': lambda a, r, n: a * n, 'GARIS_LURUS': lambda a, n, t=0: a / n,
                 'INDEKS_KUMULATIF': lambda x: 1 + x, 'HARI_DALAM_BULAN': lambda x: 30.0, 'YTD': lambda x: x,
                 'PILIH_BASIS': lambda *a: a[1] if len(a) > 1 else 1.0, 'None': None, '__builtins__': {}}
            try:
                v = eval(self.kode[i], g)
                if isinstance(v, bool): v = float(v)
                if not isinstance(v, (int, float)): v = self.R('x:' + i)
            except ZeroDivisionError:
                v = self.R('z:' + i)  # pembagi bernilai nol pada isian acak: bukan kesalahan baca
            except Exception:
                v = float('nan')
            self.stack.discard(i)
        self.memo[i] = v
        return v

def status(rows, i, coba=4):
    """'ID' bila selalu nol, 'NAN' bila tidak bisa dinilai, 'OK' bila bukan identitas."""
    r = next(x for x in rows if x['id'] == i)
    if 'HITUNG_KOSONG(' in r['rumus']: return 'OK'
    ev = Evaluator(rows); h = []
    for s in range(coba):
        v = ev.nilai(i, s)
        if not isinstance(v, (int, float)) or math.isnan(v): return 'NAN'
        h.append(abs(v))
    return 'ID' if all(x < 1e-9 for x in h) else 'OK'

def identitas(rows, i, coba=3):
    r = next(x for x in rows if x['id'] == i)
    if 'HITUNG_KOSONG(' in r['rumus']: return False
    ev = Evaluator(rows); hasil = []
    for s in range(coba):
        v = ev.nilai(i, s)
        if not isinstance(v, (int, float)) or math.isnan(v): return False
        hasil.append(abs(v))
    return all(x < 1e-9 for x in hasil)
