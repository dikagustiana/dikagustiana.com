import csv, sys
from collections import defaultdict
d = defaultdict(dict)
for r in csv.DictReader(open(sys.argv[1] + '/hasil.csv')): d[(r['id'], r['indeks'])][r['periode']] = r['nilai']
def f(v):
    try: x = float(v)
    except: return v
    return f'{x:,.0f}' if abs(x) >= 100 else f'{x:.4f}'
ids = sys.argv[2:]
for (i, x), v in sorted(d.items()):
    if any(i == q or (q.endswith('*') and i.startswith(q[:-1])) for q in ids):
        print(i, x, ' | '.join(f(v.get(p, '')) for p in ('2027-01', '2027-02', '2027-03')))
