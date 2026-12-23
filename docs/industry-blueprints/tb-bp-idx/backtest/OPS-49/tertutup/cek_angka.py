"""Tiap angka contoh di KEBIJAKAN.md (minimal empat angka penting, format Indonesia) dicari di hitung tangan, jumlah atas anggota, atau masukan."""
import csv, re, sys
sys.path.insert(0, '/home/claude/backtest/OPS-49/tertutup')
import hitung_tangan as h
R = h.hitung(); V = set(); D = h.D
nil = []
for d in R.values(): nil += [abs(float(x)) for x in d.values()]
J = {}
for (i, ix), d in R.items():
    for t, x in d.items(): J[(i, t)] = J.get((i, t), 0) + float(x)
nil += [abs(x) for x in J.values()]
for f in ('isian.csv', 'saldo_awal.csv'):
    for r in csv.DictReader(open(h.MAS + '/' + f, encoding='utf-8')):
        try: nil.append(abs(float(r['nilai'])))
        except ValueError: pass
t = open(D + 'KEBIJAKAN.md', encoding='utf-8').read()
for n, ln in enumerate(t.splitlines(), 1):
    for s in re.findall(r'(?<![\w.,-])\d[\d.]*(?:,\d+)?(?![\w])', ln):
        s = s.rstrip('.')
        if len(re.sub(r'\D', '', s).lstrip('0')) < 4 or re.fullmatch(r'20\d\d', s): continue
        x = float(s.replace('.', '').replace(',', '.')); de = len(s.split(',')[1]) if ',' in s else 0
        if not any(abs(y - x) <= 0.5001 * 10 ** -de for y in nil): print(n, s, '|', ln[:90])
