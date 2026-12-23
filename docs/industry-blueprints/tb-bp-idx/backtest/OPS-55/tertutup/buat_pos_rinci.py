"""POS-RINCI.csv disusun dari tabel O.1 bagian_OP.md; dimensi, satuan, dan label diambil dari registry."""
import csv, re
D = '/home/claude/backtest/OPS-55/'
reg = {r['id']: r for f in ('L2-E5', 'L3-OPS-55') for r in csv.DictReader(open(D + f'paket/registry-{f}.csv', encoding='utf-8'))}
ids = re.findall(r'(?m)^\| (L[23]\.\S+) \|', open(D + 'tertutup/bagian_OP.md', encoding='utf-8').read())
assert len(ids) == len(set(ids))
w = csv.writer(open(D + 'POS-RINCI.csv', 'w', newline='', encoding='utf-8'), lineterminator='\n')
w.writerow(['id', 'dimensi', 'satuan', 'label_id'])
for i in ids: w.writerow([i, reg[i]['dimensi'] or '-', reg[i]['satuan'], reg[i]['label_id']])
print(len(ids))
