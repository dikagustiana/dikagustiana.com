import csv, sys
from collections import defaultdict
d = defaultdict(dict)
for r in csv.DictReader(open('/home/claude/backtest/OPS-53/keluaran/hasil.csv')):
    d[(r['id'], r['indeks'])][r['periode']] = r['nilai']
def f(v):
    try: x = float(v); return f'{x:,.3f}' if abs(x) < 10 else f'{x:,.0f}'
    except: return v
for k in sys.argv[1:]:
    for (i, ix), v in d.items():
        if i == k or (k.endswith('*') and i.startswith(k[:-1])):
            print(i, ix, [f(v.get(t, '')) for t in ('2027-01', '2027-02', '2027-03')])
