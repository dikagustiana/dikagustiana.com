"""Alat baca penulis: cetak baris registry + nilai mesin (/tmp/s7/f/PRD-77) untuk pola id. Mesin tidak dijalankan."""
import csv, sys, re
P = '/home/claude/backtest/PRD-77/paket/'
OUT = '/tmp/s7/f/PRD-77'
reg = {}
for f in ['registry-L1.csv', 'registry-L2-E3.csv', 'registry-L2-E5.csv', 'registry-L2-IF.csv', 'registry-L3-PRD-77.csv']:
    for r in csv.DictReader(open(P + f, encoding='utf-8')): reg[r['id']] = r
H = {}
for r in csv.DictReader(open(OUT + '/hasil.csv', encoding='utf-8')):
    H.setdefault(r['id'], {}).setdefault(r['indeks'], {})[r['periode']] = r['nilai']
def f(s):
    try:
        x = float(s); return f'{x:,.6g}' if abs(x) < 1000 else f'{x:,.0f}'
    except: return s
hanya_hidup = '-h' in sys.argv
pola = [a for a in sys.argv[1:] if a != '-h']
for i, r in reg.items():
    if not any(re.fullmatch(p, i) for p in pola): continue
    h = H.get(i, {})
    hidup = any(abs(float(v)) > 1e-9 for d in h.values() for v in d.values() if re.fullmatch(r'-?[0-9.]+(E[-+]?[0-9]+)?', v))
    if hanya_hidup and not hidup: continue
    print(f"{i} [{r['tipe']}/{r['arus_saldo']}] dim={r['dimensi']} masuk={r['masuk_ke']} :: {r['label_id']}")
    if r['rumus']: print('   =', r['rumus'])
    for ix, d in list(h.items())[:8]:
        print('   ', ix or '-', '|', ' / '.join(f(d.get(t, '')) for t in ('2027-01', '2027-02', '2027-03')))
