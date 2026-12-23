"""Menulis ../POS-RINCI.csv: urutan sama dengan tabel O.1 KEBIJAKAN; dimensi, satuan, label dari registry."""
import csv, re
D = '/home/claude/backtest/OPS-37/'
reg = {}
for f in ('L1', 'L2-E6', 'L2-IF', 'L3-OPS-37'):
    for r in csv.DictReader(open(D + f'paket/registry-{f}.csv', encoding='utf-8')): reg[r['id']] = r
mesin = {r['id'] for r in csv.DictReader(open('/tmp/s7/f/OPS-37/hasil.csv', encoding='utf-8'))}
ids = re.findall(r'^\| (L[23]\.\S+) \|', open(D + 'tertutup/bagian_OP.md', encoding='utf-8').read(), re.M)
with open(D + 'POS-RINCI.csv', 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh, lineterminator='\n'); w.writerow(['id', 'dimensi', 'satuan', 'label_id'])
    for i in ids:
        assert i in mesin, i
        w.writerow([i, reg[i]['dimensi'] or '-', reg[i]['satuan'], reg[i]['label_id']])
print(len(ids), 'pos rinci')
