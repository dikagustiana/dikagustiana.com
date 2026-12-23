"""Bukti penulis: tiap mutasi ditiru lewat bendera hitung_tangan.py, dibanding hitungan dasar. Mesin hitung tidak dijalankan."""
import hitung_tangan as h
from buat_mutasi import M
D = h.D; PL = {r['id'] for r in h.rd(D + 'POS-LAPORAN.csv')}; PR = {r['id']: r['satuan'] for r in h.rd(D + 'POS-RINCI.csv')}
src = open(h.__file__, encoding='utf-8').read()
R0, T0 = h.hitung()
for n, i, a, b, f in M:
    assert f"'{f}' in M" in src or f"'{f}' not in M" in src, f
    R, T = h.hitung({f}); l = r = 0
    for (k, ix), d in R0.items():
        for t, x in d.items():
            y = R[(k, ix)][t]; dd = abs(float(y - x))
            if k in PL and dd > 1: l += 1
            if k in PR and dd > (1 if PR[k] == 'Rp' else max(1e-6, 1e-6 * abs(float(x)))): r += 1
    ak = sum(1 for k in T0 if abs(float(T[k] - T0[k])) > 1)
    print(f"| {n} | {l} | {ak} | {r} |" + ('' if l + ak + r else '  LOLOS'))
