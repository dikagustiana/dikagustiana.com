"""Bukti penulis: tiap mutasi di MUTASI.csv dihitung ulang dengan hitung_tangan.py (MUT=<nama>, kebijakan diubah setempat)
dan dibandingkan dengan hitung tangan tanpa mutasi. Mesin hitung tidak dijalankan. Menghitung pos laporan, akun TB, dan pos rinci
(POS-RINCI.csv) yang berubah lebih dari 1 rupiah (rinci bukan rupiah: relatif 1e-6)."""
import csv, os, subprocess, json
D = '/home/claude/backtest/PRD-77/'
KODE = r'''
import json, hitung_tangan as h
P = h.pos(); TB = h.akun()
pl = {r['id'] for r in h.rd(h.OUT + '/POS-LAPORAN.csv')}
ri = {r['id']: r['satuan'] for r in h.rd(h.OUT + '/POS-RINCI.csv')}
out = {}
for (i, ix, t), v in P.items():
    if (i in pl and not ix) or i in ri: out['|'.join([i, ix, t])] = [float(v), 'L' if i in pl and not ix else ri[i]]
for (a, t), v in TB.items(): out['AKUN:' + a + '|' + t] = [float(v), 'A']
print(json.dumps(out))
'''
def jalan(m):
    env = dict(os.environ, MUT=m)
    r = subprocess.run(['python3', '-c', KODE], cwd=D + 'tertutup', env=env, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return json.loads(r.stdout)
dasar = jalan('')
for m in csv.DictReader(open(D + 'tertutup/MUTASI.csv', encoding='utf-8')):
    x = jalan(m['nama'])
    n = {'L': 0, 'A': 0, 'R': 0}
    for k, (v, jenis) in dasar.items():
        w = x[k][0]
        if jenis in ('L', 'A') or jenis == 'Rp':
            ber = abs(w - v) > 1
        else:
            ber = abs(w - v) > max(1e-6, 1e-6 * abs(v))
        if ber: n['L' if jenis == 'L' else 'A' if jenis == 'A' else 'R'] += 1
    print(f"{m['nama']:<50} laporan {n['L']:>3}  akun {n['A']:>3}  rinci {n['R']:>3}")
