"""Menulis POS-RINCI.csv OPS-44 dari tabel O.1; dimensi, satuan, dan label disalin dari registry paket."""
import csv, re
D = '/home/claude/backtest/OPS-44/'
t = open(D + 'KEBIJAKAN.md', encoding='utf-8').read(); t = t[t.index('### O.1'):t.index('### O.2')]
ID = re.findall(r'(?m)^\| (L[23]\.[A-Za-z0-9_.]+) \|', t); assert len(ID) == len(set(ID))
reg = {}
for f in ['registry-L2-E6.csv', 'registry-L2-E7.csv', 'registry-L3-OPS-44.csv']:
    for r in csv.DictReader(open(D + 'paket/' + f, encoding='utf-8')): reg[r['id']] = r
w = csv.writer(open(D + 'POS-RINCI.csv', 'w', newline='', encoding='utf-8')); w.writerow(['id', 'dimensi', 'satuan', 'label_id'])
for i in ID:
    r = reg[i]; assert r['tipe'] == 'RUMUS', i
    w.writerow([i, r['dimensi'] or '-', r['satuan'], r['label_id']])
print(len(ID), 'pos')
