import csv, sys
d = sys.argv[1]; ids = sys.argv[2:]
h = {}
for r in csv.DictReader(open(d + '/hasil.csv')): h[(r['id'], r['indeks'], r['periode'])] = r['nilai']
T = ['2027-01', '2027-02', '2027-03']
def f(v):
    try:
        x = float(v); return f"{x:,.0f}" if abs(x) >= 100 else f"{x:,.4f}"
    except: return v
for i in ids:
    for x in sorted({k[1] for k in h if k[0] == i}):
        print(i, x, [f(h.get((i, x, t))) for t in T])
