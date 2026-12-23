"""Menulis POS-RINCI.csv OPS-33 dari tabel O.1 di bagian_FP.md; dimensi, satuan, dan label disalin dari registry paket."""
import csv, re
D = '/home/claude/backtest/OPS-33/'
ID = re.findall(r'^\| (L[23]\.[A-Z0-9_.]+) \|', open(D + 'tertutup/bagian_FP.md', encoding='utf-8').read(), re.M)
reg = {r['id']: r for f in ('L2-E1', 'L2-E2', 'L2-E5', 'L3-OPS-33') for r in csv.DictReader(open(D + f'paket/registry-{f}.csv', encoding='utf-8'))}
ada = {r['id'] for r in csv.DictReader(open('/tmp/s7/f/OPS-33/hasil.csv', encoding='utf-8'))}
w = csv.writer(open(D + 'POS-RINCI.csv', 'w', newline='', encoding='utf-8')); w.writerow(['id', 'dimensi', 'satuan', 'label_id'])
for i in ID:
    r = reg[i]; assert r['tipe'] == 'RUMUS' and i in ada, i; w.writerow([i, r['dimensi'] or '-', r['satuan'], r['label_id']])
assert len(set(ID)) == len(ID); print(len(ID), 'pos')
