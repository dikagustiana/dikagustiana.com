"""Registry TB/BP -> workbook Excel berformula hidup.
Pakai: python3 bangun_excel.py <mesin> <paket> <masukan> <susunan.py> <keluar.xlsx> <peta.json>"""
import sys, json, re, runpy
from datetime import date
from decimal import Decimal
sys.path.insert(0, sys.argv[1])
import hitung as H
from rumus import parse
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment
from openpyxl.formatting.rule import CellIsRule
from openpyxl.utils import get_column_letter as L

PK, M = H.Paket(sys.argv[2]), H.Masukan.dari_folder(sys.argv[3])
S = runpy.run_path(sys.argv[4])
N = len(M.periode); C0 = 5; CT = C0 + N; CK = CT + 1
ANG = {}
MULTI = len(PK.engines) > 1          # paket multi-engine: anggota dibaca per lingkup seperti mesin (MULTI-ENGINE.md); paket satu engine tidak berubah
for (x, lk), v in M.anggota.items():
    # paket satu engine: anggota dibaca per huruf dimensi; dua lingkup yang memakai huruf sama dengan anggota berbeda hanya boleh di paket multi-engine
    if x in ANG and ANG[x] != [a for a, _ in v] and not MULTI: sys.exit(f'Dimensi {x} dipakai lebih dari satu lingkup dengan anggota berbeda; pembangkit ini baru untuk paket satu engine')
    ANG[x] = [a for a, _ in v]
KANON = {(x, H.norm(a)): a for x, v in ANG.items() for a in v}
ROWS, AST, DIMS = PK.rows, dict(PK.ast), dict(PK.dims)
for r in ROWS.values(): r['satuan'] = r['satuan'].replace('²', '2').replace('³', '3')
for i, d in S['BARIS'].items():          # baris tambahan atau pengganti rumus
    ROWS[i] = dict(ROWS.get(i, {}), **{k: v for k, v in d.items() if k != 'rumus'})
    ROWS[i].setdefault('tipe', 'RUMUS'); ROWS[i].setdefault('satuan', 'Rp'); ROWS[i].setdefault('arus_saldo', 'ARUS')
    if 'rumus' in d: AST[i] = parse(d['rumus'])
    if 'dimensi' in d: DIMS[i] = [x for x in d['dimensi'].split(',') if x]
    DIMS.setdefault(i, [])
KONST = {k: v for k, v in H.KONST.items() if isinstance(v, Decimal)}
# ---------- lingkup anggota (multi-engine). Paket satu engine: ang/angi/kanon sama dengan ANG dan KANON lama.
from collections import Counter
from rumus import jelajah
MS, LKH = (H.Mesin(PK, M) if MULTI else None), {}
def lkh(i, x):
    """Lingkup tempat huruf x pada baris i dibaca. Baris registry yang rumusnya tidak diganti: aturan mesin (MESIN.md §3.1);
    baris susunan dan baris yang rumusnya diganti: lingkup terbanyak di antara rujukannya yang membiarkan x bebas."""
    if (i, x) not in LKH:
        LKH[(i, x)] = 'L1'                                                   # penjaga rekursi
        if i in PK.rows and 'rumus' not in S['BARIS'].get(i, {}): lk = PK.lingkup_huruf(i, x)
        else:
            cnt = Counter(lkh(n[1], x) for n in (jelajah(AST[i]) if i in AST else ()) if n[0] == 'ref' and n[1] in DIMS and x in DIMS[n[1]]
                          and not (n[2] and dict(n[2].item).get(x) is not None))
            lk = cnt.most_common(1)[0][0] if cnt else PK.lingkup_huruf(i, x) if i in PK.rows else 'L1'
        LKH[(i, x)] = lk
    return LKH[(i, x)]
def lk_arg(rid, x, arg):
    """Lingkup anggota JUMLAH_x dan sejenisnya. Baris registry: lingkup baris (seperti mesin). Baris susunan: dari rujukan di argumennya,
    supaya satu baris susunan boleh menjumlah dua engine (misal L1.15.HPP = JUMLAH_p(E2) + JUMLAH_p(E3))."""
    if rid in PK.rows and 'rumus' not in S['BARIS'].get(rid, {}): return lkh(rid, x)
    cnt = Counter(lkh(n[1], x) for n in jelajah(arg) if n[0] == 'ref' and n[1] in DIMS and x in DIMS[n[1]] and not (n[2] and dict(n[2].item).get(x) is not None))
    return cnt.most_common(1)[0][0] if cnt else lkh(rid, x)
def ang(lk, x): return MS.anggota(lk, x) if MULTI else ANG.get(x, [])
def angi(i, x): return ang(lkh(i, x), x) if MULTI else ANG.get(x, [])
def kanon(i, x, m): return MS.kanon(lkh(i, x), x, m) if MULTI else KANON.get((x, H.norm(m)))
def letak(mem, m): return [H.norm(a) for a in mem].index(H.norm(m)) if MULTI else mem.index(m)
def lingk(i, idx):
    d = dict(zip(DIMS[i], idx))
    if MULTI: d['§'] = i                                                     # baris yang sedang diturunkan: lingkup huruf JUMLAH_x mengikutinya
    return d
SUSUN = {lk: (i, [a[1] for a in args]) for (lk, x), (i, args) in PK.susun.items() if x == 'g'}     # per engine: baris nilai pool dan baris sumbernya
POOL = {r: (i, ang(lk, 'g')[k]) for lk, (i, sus) in SUSUN.items() for k, r in enumerate(sus)}       # baris sumber pool -> sel nilai pool
EKSPOR = re.compile(r'L2\.E\d+\.IF_')                                                                # ekspor engine: dilebur ke pemakainya
NUM = lambda v: ('num', Decimal(v)); NOL, SATU = NUM(0), NUM(1)
isn = lambda n, v=None: n[0] == 'num' and (v is None or n[1] == v)

def isian(i, idx):
    k = frozenset((x, H.norm(a)) for x, a in zip(DIMS[i], idx))
    out = [M.isian.get((i, k, p[0]), M.isian.get((i, k, '*'))) for p in M.periode]
    if all(v is None for v in out) and len(idx) == 1:
        for (hx, hl), lst in M.anggota.items():
            if hx == DIMS[i][0] and (not MULTI or hl in (lkh(i, hx), 'L3', 'L1')):
                for a, at in lst:
                    if a == idx[0] and i in at: out = [at[i]] * N
    return out, (i, k, '*') in M.isian
awal = lambda i, idx: M.saldo_awal.get((i, frozenset((x, H.norm(a)) for x, a in zip(DIMS[i], idx))))
INP = {}
def inp(i, idx):
    if (i, idx) not in INP: INP[(i, idx)] = isian(i, idx)
    return INP[(i, idx)]

# ---------- sederhanakan
def add(a, b, op='+'):
    if isn(a) and isn(b): return NUM(a[1] + b[1] if op == '+' else a[1] - b[1])
    if isn(b, 0): return a
    if isn(a, 0): return b if op == '+' else ('neg', b)
    return ('bin', op, a, b)
GALAT = ('galat',)                        # bagi nol statis: tampil sebagai galat (#N/A) dan ikut 'Jumlah cek', seperti GALAT mesin (tidak dibuang diam-diam)
def mul(a, b, op='*'):
    if op == '/' and isn(b, 0): NOLBAGI.append(a); return GALAT
    if isn(a, 0): return NOL
    if op == '*':
        if isn(b, 0): return NOL
        if isn(a, 1): return b
        if isn(b, 1): return a
        if isn(a) and isn(b): return NUM(a[1] * b[1])
    else:
        if isn(b, 1): return a
        if isn(a) and isn(b): return NUM(a[1] / b[1])
    return ('bin', op, a, b)
def ytd(q):
    """YTD linear: untuk rujukan langsung ('ref'); untuk jumlah, selisih, dan negasi disebar ke tiap suku (ekspor engine yang dilebur,
    misal L2.IF.KOREKSI_FISKAL dari E11 di PRD-72). Bentuk lain tidak didukung dan menghentikan pembangkit."""
    if isn(q): return q
    if q[0] == 'ref': return ('ytd',) + q[1:3]
    if q[0] == 'sum': return ('sum', [ytd(z) for z in q[1]])
    if q[0] == 'bin' and q[1] in ('+', '-'): return ('bin', q[1], ytd(q[2]), ytd(q[3]))
    if q[0] == 'neg': return ('neg', ytd(q[1]))
    sys.exit(f'YTD atas bentuk {q[0]} belum didukung')
def jml(xs):
    xs = [x for x in xs if not isn(x, 0)]
    return NOL if not xs else xs[0] if len(xs) == 1 else ('sum', xs)

HIDUP = set(); IR = {}; NOLBAGI = []
TEKS_HIDUP = set(S.get('TEKS_HIDUP', ()))   # isian teks yang tampil di Asumsi bila terisi dan dirujuk hidup oleh rumus (mis. penanda rute YA)
def teks_hidup(i, idx): return i in TEKS_HIDUP and any(isinstance(x, str) and x.strip() for x in inp(i, idx)[0])
def hidup_input(i, idx):
    if i in TEKS_HIDUP: return teks_hidup(i, idx)
    if i in S['HIDUP']: return not S['SARING'].get(i) or idx in S['SARING'][i]
    v, _ = inp(i, idx)
    return any(isinstance(x, Decimal) and x != 0 for x in v)
def pengisi(i, idx):
    env = dict(zip(DIMS[i], idx)); best = None
    for f, sel in PK.masuk.get(i, ()):
        if ROWS[f]['tipe'] == 'DIMENSI': continue
        sk, ok = 0, True
        if sel:
            for x, m in sel.item:
                if m is not None:
                    ok &= H.norm(env[x]) == H.norm(m); sk += 2
            if ok and sel.saring:
                a, v = sel.saring
                ok = H.sama(teks(a, tuple(env[x] for x in DIMS[a])), v); sk += 1
        if ok and (best is None or sk > best[0]): best = (sk, f, tuple(env[x] for x in DIMS[f]))
    return best and best[1:]
def teks(i, idx):
    f = pengisi(i, idx) if ROWS[i]['tipe'] in ('ASUMSI', 'AKTUAL') else None
    if f: i, idx = f
    if ROWS[i]['tipe'] == 'RUMUS':
        q = low(AST[i], lingk(i, idx), 0); return q[1] if q[0] == 'txt' else None
    return inp(i, idx)[0][0]
def sel(i, idx, sh):
    """IR untuk satu sel."""
    if i in KONST: return NUM(KONST[i])
    if i in POOL: i, idx = POOL[i][0], (POOL[i][1],)
    if i in S['SATUKAN']: return NUM(S['SATUKAN'][i])
    r = ROWS[i]
    if r['tipe'] in ('ASUMSI', 'AKTUAL'):
        f = pengisi(i, idx)
        if f: return sel(f[0], f[1], sh)
        v = teks(i, idx)
        if isinstance(v, str) : return ('ref', i, idx, sh) if teks_hidup(i, idx) else ('txt', v)
        if i in S['TANGGAL']: return ('ref', i, idx, 0) if v is not None else ('kosong',)
        if not hidup_input(i, idx): return NOL
        return ('ref', i, idx, sh)
    if r['satuan'] == 'teks' or (i in S['LEBUR'] or i.startswith('L2.IF.') or EKSPOR.match(i)):
        return low(AST[i], lingk(i, idx), sh)
    if (i, idx) in HIDUP or (sh == -1 and (awal(i, idx) or i in S['BUKA_TETAP'])): return ('ref', i, idx, sh)
    return NOL
def rujuk(n, env, sh):
    i, s = n[1], n[2]; e = dict(env)
    for x, m in (s.item if s else ()):
        if m is not None:
            m = kanon(i, x, m)
            if m is None or (x in env and (H.norm(env[x]) != H.norm(m) if MULTI else env[x] != m)): return NOL
            e[x] = m
    if s and s.saring:
        a, v = s.saring; ia = tuple(e[x] for x in DIMS[a]); tuju = e.get(v) if H.huruf_tunggal(v) else v
        if MULTI and any(kanon(i, x, e[x]) is None for x in DIMS[i]): return NOL
        dyn = teks_bulanan(a, ia)
        if dyn:                                   # teks isian yang berubah antarbulan: saringan dihitung per bulan di Excel
            if not any(H.sama(w, tuju) for w in dyn[1]): return NOL
            q = sel(i, tuple(kanon(i, x, e[x]) if MULTI else e[x] for x in DIMS[i]), sh)
            return NOL if isn(q, 0) else ('tpl', 'IF({0}={1},{2},0)', [('ref',) + dyn[0] + (sh,), ('txt', tuju), q], 9)
        av = teks(a, ia)
        if not H.sama(av, tuju): return NOL
    if MULTI:                                     # anggota yang tidak terdaftar di lingkup baris tujuan: sel tidak ada, nol (seperti mesin)
        idx = tuple(kanon(i, x, e[x]) for x in DIMS[i])
        return NOL if None in idx else sel(i, idx, sh)
    return sel(i, tuple(e[x] for x in DIMS[i]), sh)
def teks_bulanan(i, idx):
    """Isian teks yang nilainya berbeda antarbulan: ((id, indeks), nilai per bulan); selain itu None."""
    f = pengisi(i, idx) if ROWS[i]['tipe'] in ('ASUMSI', 'AKTUAL') else None
    if f: i, idx = f
    if ROWS[i]['tipe'] not in ('ASUMSI', 'AKTUAL'): return None
    v = inp(i, idx)[0]
    return ((i, idx), v) if all(isinstance(w, str) for w in v) and len(set(map(H.norm, v))) > 1 else None
def low(n, env, sh):
    k = n[0]
    if k == 'ref': return rujuk(n, env, sh)
    if k == 'enum': return ('txt', n[1])
    if k == 'huruf': return ('txt', env[n[1]])
    if k == 'angka': return NUM(n[1])
    if k == 'neg': return add(NOL, low(n[1], env, sh), '-')
    if k == 'bin':
        a = low(n[2], env, sh)
        if n[1] in '*/' and isn(a, 0): return NOL
        b = low(n[3], env, sh)
        return add(a, b, n[1]) if n[1] in '+-' else mul(a, b, n[1])
    f, x, a = n[1], n[2], n[3]; lo = lambda q: low(q, env, sh)
    if x:
        if f == 'SUSUN':
            if not MULTI: return low(AST[a[ANG[x].index(env[x])][1]], env, sh)
            j = a[letak(angi(env['§'], x), env[x])][1]; return low(AST[j], dict(env, **{'§': j}), sh)
        mem = ang(lk_arg(env['§'], x, a[0]), x) if MULTI else ANG.get(x, [])          # dimensi tanpa anggota di skenario ini: jumlahnya nol
        if not mem: return NOL
        if f == 'PERTAMA': mem = mem[:1]
        if f == 'PRODUK_HILIR': mem = mem[letak(mem, env[x]):]
        v = [low(a[0], dict(env, **{x: m}), sh) for m in mem]
        if f == 'JUMLAH': return jml(v)
        if f == 'PERTAMA': return v[0]
        if f == 'PRODUK_HILIR':
            o = SATU
            for q in v: o = mul(o, q)
            return o
        if f == 'MAKS': return ('fn', 'MAX', [q for q in v if not isn(q, 0)] or [NOL])
        raise NotImplementedError(f)
    if f == 'AWAL': assert sh == 0, env; return low(a[0], env, -1)
    if f == 'SEBELUM_YTD': return low(a[0], env, -1)
    if f == 'BERIKUT': return low(a[0], env, 1)
    if f == 'PEMBUKA':
        z = low(a[0], env, -1); return ('buka',) + z[1:3] if z[0] == 'ref' else z
    if f in ('MIN', 'MAKS'):
        v = [lo(q) for q in a]
        if all(isn(q) for q in v): return NUM((min if f == 'MIN' else max)(q[1] for q in v))
        return ('fn', 'MIN' if f == 'MIN' else 'MAX', v)
    if f == 'MIN_BATAS':
        u, b = lo(a[0]), lo(a[1])
        return u if isn(b, 0) or isn(u, 0) else ('fn', 'MIN', [u, b])
    if f == 'KOSONG':
        q = lo(a[0])
        # isian yang kosongnya berbeda arti dengan nol (susunan KOSONG_SEL): diuji per sel di Excel, sel kosong ditulis kosong
        if q[0] == 'ref' and q[1] in S.get('KOSONG_SEL', ()): return ('tpl', 'ISBLANK({0})', [q], 0)
        return ('bool', q[0] == 'kosong' or isn(q, 0))
    if f == 'ABS': q = lo(a[0]); return q if isn(q) else ('fn', 'ABS', [q])
    if f == 'BULAT': q = lo(a[0]); return q if isn(q) else ('fn', 'ROUND', [q, NOL])
    if f == 'BULAT_ATAS':
        q = lo(a[0])
        return NUM(q[1].to_integral_value(rounding='ROUND_CEILING')) if isn(q) else ('fn', 'ROUNDUP', [q, NOL])
    if f == 'BULAN_KE': return ('tpl', 'MONTH({h})', [], 9)
    if f == 'HARI_DALAM_BULAN': return ('tpl', 'DAY(EOMONTH({h},0))', [], 9)
    if f == 'YTD':
        q = lo(a[0]); 
        return ytd(q)
    if f == 'SAMA':
        u, b = lo(a[0]), lo(a[1])
        if 'kosong' in (u[0], b[0]): return ('bool', False)
        if any(z[0] == 'ref' and z[1] in TEKS_HIDUP for z in (u, b)): return ('tpl', '{0}={1}', [u, b], 0)   # dibandingkan hidup di Excel
        if u[0] == 'txt' or b[0] == 'txt': return ('bool', u[0] == b[0] and H.norm(u[1]) == H.norm(b[1]))
        if isn(u) and isn(b): return ('bool', u[1] == b[1])
        return ('tpl', '{0}={1}', [u, b], 0)
    if f == 'JIKA':
        c = lo(a[0])
        if c[0] == 'num': c = ('bool', c[1] != 0)
        if c[0] == 'bool': return lo(a[1]) if c[1] else (lo(a[2]) if len(a) > 2 else NOL)
        if not (c[0] == 'tpl' and ('=' in c[1] or 'BULAN' in c[1] or c[1].startswith('ISBLANK'))): c = ('tpl', '{0}<>0', [c], 0)
        u, b = lo(a[1]), lo(a[2]) if len(a) > 2 else NOL
        return u if u == b else ('tpl', 'IF({0},{1},{2})', [c, u, b], 9)
    if f == 'GARIS_LURUS':
        if a[2][0] == 'ref' and a[2][1] == 'L1.1.PERIODE':
            j, m = lo(a[0]), lo(a[1])
            return NOL if isn(j, 0) else ('kohort', j[1], j[2], m)
        j, m, g = lo(a[0]), lo(a[1]), lo(a[2])
        if g[0] == 'kosong' or isn(j, 0) or isn(m, 0): return NOL
        return ('tpl', 'IF(AND({h}>={2},{h}<EDATE({2},{1})),{0}/{1},0)', [j, m, g], 9)
    if f == 'NILAI_KINI':
        u, r, m = map(lo, a)
        return NOL if isn(u, 0) else ('tpl', 'PV({0},{1},-{2},0,1)', [r, m, u], 9)
    if f == 'BULAN_PERTAMA': return ('tpl', '{h}=$' + L(C0) + '$4', [], 0)      # kolom bulan pertama
    if f == 'PILIH_BASIS':
        lk = a[0][1].split('.')[1]; sus = SUSUN[lk][1]
        b = ROWS[sus[letak(ang(lk, 'g') if MULTI else ANG['g'], env['g'])]]['basis_alokasi']
        return lo(a[1 + ['JAM_ORANG', 'JAM_MESIN', 'VOL_OUTPUT', 'LUAS'].index(b)])
    raise NotImplementedError(f)

def semua(i):
    o = [()]
    for x in DIMS[i]: o = [a + (m,) for a in o for m in angi(i, x)]
    return o
H.KONST.setdefault('L1.1.PERIODE', None); ROWS['L1.1.PERIODE'] = dict(tipe='TGL', satuan='')
_sel = sel
def sel(i, idx, sh): return ('tpl', '{h}', [], 9) if i == 'L1.1.PERIODE' else _sel(i, idx, sh)

PASANG = [(sh, jd, i, o) for sh, bl in S['SHEET'] for jd, ids in bl for i, o in [(q, {}) if isinstance(q, str) else q for q in ids]]
TAMPIL = {i for _, _, i, _ in PASANG if not i.startswith('AWAL:')}
from rumus import jelajah
RUMUS, antre = [], [i for i in TAMPIL if ROWS[i]['tipe'] in ('RUMUS', 'CEK')]
while antre:                                # semua baris yang terjangkau, supaya yang belum ditempatkan ketahuan
    i = antre.pop()
    if i in RUMUS or i not in AST: continue
    RUMUS.append(i)
    for n in jelajah(AST[i]):
        if n[0] == 'ref':
            antre += [n[1]] + [f for f, _ in PK.masuk.get(n[1], ()) if ROWS[f]['tipe'] == 'RUMUS']
RUMUS = [i for i in RUMUS if not (i.startswith('L2.IF.') or EKSPOR.match(i) or i in S['LEBUR'] or ROWS[i]['satuan'] == 'teks')]
while True:
    n0 = len(HIDUP); NOLBAGI.clear()
    for i in RUMUS:
        for idx in semua(i):
            q = low(AST[i], lingk(i, idx), 0); IR[(i, idx)] = q
            if not isn(q, 0) or awal(i, idx): HIDUP.add((i, idx))      # saldo yang bulanannya nol tetapi berpembuka: tetap tampil, supaya pelunasannya kelihatan
    if len(HIDUP) == n0: break
if NOLBAGI: print('bagi nol statis (tampil sebagai galat dan masuk Jumlah cek):', len(NOLBAGI), NOLBAGI[:3])
def ada_galat(q): return q[0] == 'galat' or any(ada_galat(z) for z in anak(q))

# ---------- baris tetap (tidak berubah per bulan)
BULANAN = S['BULANAN']
def tetap_input(i, idx): return i in S['TANGGAL'] or i not in BULANAN
def anak(q):
    if q[0] in ('sum',): return q[1]
    if q[0] == 'bin': return q[2:]
    if q[0] == 'neg': return [q[1]]
    if q[0] in ('fn', 'tpl'): return q[2]
    return []
TETAP = {}
def tetap(i, idx):
    if (i, idx) in TETAP: return TETAP[(i, idx)]
    if ROWS[i]['tipe'] in ('ASUMSI', 'AKTUAL'): r = tetap_input(i, idx)
    else:
        TETAP[(i, idx)] = False
        def t(q):
            if q[0] == 'ref': return q[3] == 0 and tetap(q[1], q[2])
            if q[0] in ('ytd', 'kohort', 'buka'): return False
            if q[0] == 'tpl' and '{h}' in q[1]: return False
            return all(t(z) for z in anak(q))
        r = t(IR[(i, idx)]) and not awal(i, idx)      # saldo berpembuka selalu per bulan, supaya kolom awalnya memuat saldo pembuka
    TETAP[(i, idx)] = r
    return r

# ---------- tata letak: satu sel registry = satu baris
LET, ISI = {}, {}                          # (id, idx) -> (sheet, baris)
for sh, bl in S['SHEET']:
    r, isi = 6, []
    for jd, ids in bl:
        blok = []
        for q in ids:
            i, o = (q, {}) if isinstance(q, str) else q
            if i.startswith('AWAL:'):
                j = i[5:]
                cells = [(i, x) for x in semua(j) if awal(j, x)]
            elif ROWS[i]['tipe'] in ('RUMUS', 'CEK'): cells = [(i, x) for x in semua(i) if (i, x) in HIDUP]
            else: cells = [(i, x) for x in semua(i) if (i in S['TANGGAL'] and not pengisi(i, x) and teks(i, x) is not None) or (i not in S['TANGGAL'] and not pengisi(i, x) and hidup_input(i, x) and (not S['SARING'].get(i) or x in S['SARING'][i]))]
            blok += [(c, o) for c in cells]
        if not blok: continue
        if jd: isi.append((r, 'judul', jd)); r += 1
        for c, o in blok:
            LET[c] = (sh, r); isi.append((r, 'baris', c, o)); r += 1 + o.get('spasi', 0)
        r += 1
    ISI[sh] = isi
def kumpul(q, s):
    if q[0] in ('ref', 'ytd', 'kohort', 'buka'): s.add((q[1], q[2]))
    for z in anak(q): kumpul(z, s)
perlu = set()
for c in HIDUP:
    if c[0] in TAMPIL: kumpul(IR[c], perlu)
perlu -= set(LET)
if perlu: sys.exit('Belum ditempatkan di sheet:\n' + '\n'.join(sorted(map(str, perlu))))

# ---------- cetak rumus
def kutip(s): return f"'{s}'" if ' ' in s else s
def alamat(i, idx, kol, sh, kunci=False):
    s, r = LET[(i, idx)]
    a = f'$D${r}' if kunci else f'{L(kol)}{r}'
    return (a if s == sh else f'{kutip(s)}!{a}'), (s, r)
def cetak(q, kol, sh, p=0):
    k = q[0]; c = lambda z, pp=0: cetak(z, kol, sh, pp)
    if k == 'num':
        t = format(q[1].normalize(), 'f'); return t
    if k == 'txt': return '"' + q[1].replace('"', '""') + '"'
    if k == 'galat': return 'NA()'
    if k == 'ref':
        if tetap(q[1], q[2]): return alamat(q[1], q[2], 4, sh, True)[0]
        kk = min(kol + q[3], C0 + N - 1) if q[3] > 0 else kol + q[3]
        return alamat(q[1], q[2], kk, sh)[0]
    if k == 'buka': return alamat(q[1], q[2], 4, sh, True)[0]
    if k == 'ytd':
        s, r = LET[(q[1], q[2])]; pre = '' if s == sh else kutip(s) + '!'
        return f'SUM({pre}${L(C0)}{r}:{L(kol)}{r})'
    if k == 'kohort':
        s, r = LET[(q[1], q[2])]; pre = '' if s == sh else kutip(s) + '!'
        m = c(q[3], 2)
        return f'SUMIFS({pre}${L(C0)}{r}:{L(kol)}{r},{pre}${L(C0)}$4:{L(kol)}$4,">"&EDATE({L(kol)}$4,-{m}))/{m}'
    if k == 'sum':
        return jumlah([('+', z) for z in q[1]], kol, sh, p)
    if k == 'neg':
        t = '-' + c(q[1], 2); return f'({t})' if p > 0 else t
    if k == 'bin':
        if q[1] in '+-': return jumlah(datar(q), kol, sh, p)
        if q[1] == '*': t = c(q[2], 2) + '*' + c(q[3], 2)
        else:
            t = c(q[2], 2) + '/' + c(q[3], 3)
            b = q[3]
            jaga = not (isn(b) or (b[0] == 'ref' and (tetap(b[1], b[2]) or b[1] == 'L1.1.HARI_KAL'))) and not tetap_ir(b)
            if jaga: return f'IF({c(b)}=0,0,{t})'
        return f'({t})' if p > 2 else t
    if k == 'fn':
        ar = q[2]
        if q[1] == 'MAX' and len(ar) > 2:
            return 'MAX(' + ','.join(rentang(ar, kol, sh)) + ')'
        # saldo bulan lalu di kolom D bisa kosong (saldo pembuka nol); MIN/MAX mengabaikan sel kosong, jadi dipaksa angka dengan N()
        bk = lambda z: z[0] == 'ref' and z[3] == -1 and kol == C0 and not tetap(z[1], z[2])
        return f'{q[1]}(' + ','.join(f'N({c(z)})' if bk(z) else c(z) for z in ar) + ')'
    if k == 'tpl':
        neg = '-{2}' in q[1] or '/{1}' in q[1]
        ar = [c(z, 2 if neg and not (j == 0 and 'PV' in q[1]) else 0) for j, z in enumerate(q[2])]
        t = q[1].replace('{h}', f'{L(kol)}$4')
        for j, v in enumerate(ar): t = t.replace('{%d}' % j, v)
        return t
    raise NotImplementedError(q)
def tetap_ir(q):
    if q[0] == 'ref': return q[3] == 0 and tetap(q[1], q[2])
    if q[0] in ('ytd', 'kohort', 'buka'): return False
    if q[0] == 'tpl' and '{h}' in q[1]: return False
    return all(tetap_ir(z) for z in anak(q))
def datar(q, s='+'):
    if q[0] == 'bin' and q[1] in '+-':
        t = q[1] if s == '+' else ('-' if q[1] == '+' else '+')
        return datar(q[2], s) + datar(q[3], t)
    if q[0] == 'neg': return datar(q[1], '-' if s == '+' else '+')
    if q[0] == 'sum': return [y for z in q[1] for y in datar(z, s)]
    return [(s, q)]
def posisi(q, kol):
    if q[0] != 'ref' or tetap(q[1], q[2]): return None
    s, r = LET[(q[1], q[2])]; return s, r, (min(kol + q[3], C0 + N - 1) if q[3] > 0 else kol + q[3])
def rentang(ar, kol, sh):
    out, i = [], 0
    while i < len(ar):
        a = posisi(ar[i], kol); j = i
        while a and j + 1 < len(ar) and posisi(ar[j + 1], kol) == (a[0], a[1] + j + 1 - i, a[2]): j += 1
        t = cetak(ar[i], kol, sh)
        if j > i: t += f':{L(a[2])}{a[1] + j - i}'
        out.append(t); i = j + 1
    return out
def jumlah(su, kol, sh, p):
    su = [y for s, q in su for y in datar(q, s)]
    t, i = '', 0
    su.sort(key=lambda z: z[0] == '-') if su[0][0] == '-' else None
    while i < len(su):
        s, q = su[i]; a = posisi(q, kol); j = i
        while a and j + 1 < len(su) and su[j + 1][0] == s and posisi(su[j + 1][1], kol) == (a[0], a[1] + j + 1 - i, a[2]): j += 1
        if j > i: x = f'SUM({cetak(q, kol, sh)}:{L(a[2])}{a[1] + j - i})'
        else: x = cetak(q, kol, sh, 1)
        t += (s if t or s == '-' else '') + x; i = j + 1
    return f'({t})' if p > 0 and len(su) > 1 and not re.fullmatch(r'SUM\([^()]*\)', t) else t

# ---------- tulis
F = 'Arial'
BIASA, TEBAL, BIRU = Font(name=F, size=10), Font(name=F, size=10, bold=True), Font(name=F, size=10, color='0000FF')
KECIL = Font(name=F, size=8, color='808080')
KUNING, ABU = PatternFill('solid', fgColor='FFF2CC'), PatternFill('solid', fgColor='D9D9D9')
TIPIS, GANDA = Side(style='thin'), Side(style='double')
RPF, PCT, DES, TG = '#,##0;(#,##0);"-"', '0.0%;(0.0%);"-"', '#,##0.0000;(#,##0.0000);"-"', 'mmm-yy'
def fmt(i, r):
    if i in S['TANGGAL']: return TG
    s = r['satuan']
    if s == '%': return S['FORMAT'].get(i, PCT)
    if i in S['FORMAT']: return S['FORMAT'][i]
    if s in ('indeks', 'x'): return '0.0000;(0.0000);"-"'
    if '/' in s and not s.startswith('Rp'): return DES
    return RPF
tgl = lambda p: date(int(p[:4]), int(p[5:7]), 1)
def isi_nilai(v):
    if isinstance(v, str): return v
    f = float(v); return int(f) if f == int(f) else f
wb = Workbook(); wb.remove(wb.active); PETA = {}
for sh, _ in S['SHEET']:
    ws = wb.create_sheet(sh)
    ws['A1'], ws['A2'], ws['A3'] = S['ENTITAS'], S['JUDUL'][sh], S['PERIODE_TEKS']
    for a in ('A1', 'A2', 'A3'): ws[a].font = TEBAL
    kep = ['Uraian', 'Rincian', 'Satuan', S['KOLD'].get(sh, 'Tetap / Awal')] + [tgl(p[0]) for p in M.periode] + [S['TOTAL_TEKS'], 'Kode']
    for j, v in enumerate(kep, 1):
        c = ws.cell(4, j, v); c.font, c.fill = TEBAL, ABU; c.border = Border(bottom=TIPIS)
        c.alignment = Alignment(horizontal='left' if j < 4 or j == CK else 'right')
        if isinstance(v, date): c.number_format = TG
    for it in ISI[sh]:
        if it[1] == 'judul': ws.cell(it[0], 1, it[2]).font = TEBAL; continue
        r, _, (i, idx), o = it
        if i.startswith('AWAL:'):
            j0 = i[5:]; rr = ROWS[j0]; ws.cell(r, 1, o.get('label') or S['LABEL'].get('AWAL:' + j0) or S['LABEL'].get(j0) or S['RAPI'](rr['label_id']))
            ws.cell(r, 2, ', '.join(S['NAMA'].get(m, m) for m in idx)); ws.cell(r, 3, rr['satuan'])
            c = ws.cell(r, 4, isi_nilai(awal(j0, idx))); c.font, c.fill, c.number_format = BIRU, KUNING, RPF
            ws.cell(r, CK, j0).font = KECIL
            for j in (1, 2, 3): ws.cell(r, j).font = BIASA
            continue
        rr = ROWS[i]; nf = fmt(i, rr); fon = TEBAL if o.get('tebal') else BIASA
        ws.cell(r, 1, o.get('label') or S['LABEL'].get(i) or S['RAPI'](rr['label_id'])); ws.cell(r, 2, ', '.join(S['NAMA'].get(m, m) for m in idx)); ws.cell(r, 3, rr['satuan'])
        ws.cell(r, CK, i).font = KECIL
        tulis = {}
        if rr['tipe'] in ('ASUMSI', 'AKTUAL'):
            v, bintang = inp(i, idx)
            if i in S['TANGGAL']: tulis[4] = (date((int(v[0]) - 0) // 12, int(v[0]) % 12 + 1, 1) if not isinstance(v[0], str) else tgl(v[0]), True)
            elif tetap_input(i, idx):
                assert len({x for x in v}) == 1, (i, idx, v); tulis[4] = (isi_nilai(v[0] or 0), True)
            elif bintang and len({x for x in v}) == 1:
                tulis[C0] = (isi_nilai(v[0]), True)
                for t in range(1, N): tulis[C0 + t] = (f'={L(C0 + t - 1)}{r}', True)
            else:
                for t in range(N): tulis[C0 + t] = (None if v[t] is None and i in S.get('KOSONG_SEL', ()) else isi_nilai(v[t] or 0), True)
            if C0 in tulis and awal(i, idx):     # isian per bulan yang berupa saldo: kolom D memuat saldo pembukanya
                tulis[4] = ('=' + alamat('AWAL:' + i, idx, 4, sh)[0], False) if ('AWAL:' + i, idx) in LET else (isi_nilai(awal(i, idx)), True)
        elif tetap(i, idx): tulis[4] = ('=' + cetak(IR[(i, idx)], 4, sh), False)
        else:
            for t in range(N): tulis[C0 + t] = ('=' + cetak(IR[(i, idx)], C0 + t, sh), False)
            if i in S['BUKA_RUMUS']: tulis[4] = ('=' + cetak(IR[(i, idx)], 4, sh), False)
            elif i in S['BUKA_TETAP']: tulis[4] = (S['BUKA_TETAP'][i] if not isinstance(S['BUKA_TETAP'][i], str) else '=' + alamat('AWAL:' + S['BUKA_TETAP'][i], idx, 4, sh)[0], False)
            elif awal(i, idx): tulis[4] = ('=' + alamat('AWAL:' + i, idx, 4, sh)[0], False)
        if any(k >= C0 for k in tulis) and N > 1:
            a, b = L(C0), L(C0 + N - 1); cara = S['TOTAL'].get(i)
            if cara is None:
                # baris CEK di sheet Cek apa pun satuannya (kg, m3, ekor, pohon, %, ...) dijumlah, supaya ikut 'Jumlah cek' (temuan OPS-78);
                # cek pembanding di sheet lain (misal CEK_ACUAN OPS-56, selisih tarif yang memang bukan nol) tidak diberi Total
                cara = 'akhir' if rr['arus_saldo'] == 'SALDO' else 'jumlah' if rr['satuan'] in ('Rp', 'unit', 'jam', 'satuan', 'hari', 'orang') or (rr['tipe'] == 'CEK' and sh == 'Cek') else ''
            if cara == 'jumlah': tulis[CT] = (f'=SUM({a}{r}:{b}{r})', False)
            elif cara == 'akhir': tulis[CT] = (f'={b}{r}', False)
            elif cara == 'awal': tulis[CT] = (f'={a}{r}', False)
            elif cara == 'rumus': tulis[CT] = ('=' + cetak(IR[(i, idx)], CT, sh), False)
        for j in (1, 2, 3): ws.cell(r, j).font = fon
        for j, (v, masuk) in tulis.items():
            c = ws.cell(r, j, v); c.number_format = nf; c.font = fon
            if masuk:
                c.fill = KUNING
                if not str(v).startswith('='): c.font = BIRU
        if o.get('garis'):
            for j in range(4 if kep[3] else 5, CT + 1): ws.cell(r, j).border = Border(top=TIPIS, bottom=GANDA if o['garis'] == 2 else None)
        if rr['tipe'] == 'CEK':
            ws.conditional_formatting.add(f'D{r}:{L(CT)}{r}', CellIsRule(operator='notEqual', formula=['0'], font=Font(color='FF0000', bold=True)))
        PETA[f"{i}|{'|'.join(f'{x}={m}' for x, m in zip(DIMS[i], idx))}"] = [sh, r, 'tetap' if tetap(i, idx) else 'bulan']
    ws.freeze_panes = 'E5'; ws.sheet_view.showGridLines = False; ws.sheet_view.zoomScale = 85
    ak = [x for x in ISI[sh] if x[1] == 'baris']
    ws.column_dimensions['A'].width = min(46, max([len(str(ws.cell(x[0], 1).value)) for x in ak]) + 3)
    ws.column_dimensions['B'].width = max([12] + [len(str(ws.cell(x[0], 2).value or '')) + 2 for x in ak])
    ws.column_dimensions['C'].width = 11; ws.column_dimensions['D'].width = 15 if kep[3] else 3
    for j in range(C0, CT): ws.column_dimensions[L(j)].width = 14
    ws.column_dimensions[L(CT)].width = 16; ws.column_dimensions[L(CK)].width = 26
    ws.page_setup.orientation = 'landscape'; ws.page_setup.paperSize = 9; ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True; ws.print_title_rows = '1:4'; ws.print_title_cols = 'A:C'
    ws.print_area = f'A1:{L(CT)}{ws.max_row}'
if 'Asumsi' in wb.sheetnames:
    c = wb['Asumsi']['D1']; c.value, c.fill, c.font = 'Isian', KUNING, BIRU; c.alignment = Alignment(horizontal='right')
S['SELESAI'](wb, PETA, dict(BIASA=BIASA, TEBAL=TEBAL, BIRU=BIRU, KUNING=KUNING, ABU=ABU, KECIL=KECIL, N=N, CT=CT, C0=C0, LET=LET, ROWS=ROWS, RPF=RPF, PCT=PCT, TIPIS=TIPIS, GANDA=GANDA))
# sel bergalat statis (bagi nol): dihitung di 'Jumlah cek' sebagai jumlah sel galat, supaya tidak hilang diam-diam
SEL_GALAT = sorted(LET[c] for c in LET if c in IR and ada_galat(IR[c]))
if SEL_GALAT:
    jc = [r for r in range(1, wb['Cek'].max_row + 1) if wb['Cek'].cell(r, 1).value == 'Jumlah cek'] if 'Cek' in wb.sheetnames else []
    if len(jc) != 1: sys.exit(f'ada {len(SEL_GALAT)} baris bergalat statis tetapi baris Jumlah cek tidak ditemukan')
    c = wb['Cek'].cell(jc[0], 4)
    c.value += ''.join(f"+SUMPRODUCT(--ISERROR({'' if s_ == 'Cek' else kutip(s_) + '!'}D{r_}:{L(CT - 1)}{r_}))" for s_, r_ in SEL_GALAT)
    print('baris bergalat statis di Jumlah cek:', len(SEL_GALAT))
wb.save(sys.argv[5]); json.dump(PETA, open(sys.argv[6], 'w'))
print(len(LET), 'baris', sum(1 for w in wb for x in w.iter_rows() for c in x if isinstance(c.value, str) and c.value.startswith('=')), 'rumus')
