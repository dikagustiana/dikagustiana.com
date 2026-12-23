"""POS-RINCI.csv dari daftar id di tabel O.1 KEBIJAKAN; label, satuan, dimensi dari registry."""
import csv, re
D = '/home/claude/backtest/OPS-42/'
reg = {r['id']: r for f in ('L1', 'L2-E1', 'L2-E6', 'L2-IF', 'L3-OPS-42') for r in csv.DictReader(open(D + f'paket/registry-{f}.csv', encoding='utf-8'))}
t = open(D + 'KEBIJAKAN.md', encoding='utf-8').read(); o = t[t.index('### O.1'):t.index('### O.2')]
ids = re.findall(r'^\| (L[23]\.\S+) \|', o, re.M)
w = csv.writer(open(D + 'POS-RINCI.csv', 'w', newline='', encoding='utf-8'), lineterminator='\n'); w.writerow(['id', 'dimensi', 'satuan', 'label_id'])
for i in ids: w.writerow([i, reg[i]['dimensi'] or '-', reg[i]['satuan'], reg[i]['label_id']])
print(len(ids))
