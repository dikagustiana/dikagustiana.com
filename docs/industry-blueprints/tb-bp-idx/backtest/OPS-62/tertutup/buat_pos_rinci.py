"""Menulis POS-RINCI.csv dari tabel O.1; dimensi, satuan, label diambil dari registry paket (tidak diketik ulang)."""
import csv, re
D = '/home/claude/backtest/OPS-62/'
t = open(D + 'tertutup/bagian_OP.md', encoding='utf-8').read()
IDS = re.findall(r'^\| (L[23]\.\S+) \|', t[:t.index('### O.2')], re.M)
reg = {}
for f in ['registry-L2-E5.csv', 'registry-L2-E6.csv', 'registry-L3-OPS-62.csv']:
    for r in csv.DictReader(open(D + 'paket/' + f, encoding='utf-8')): reg[r['id']] = r
H = {r['id'] for r in csv.DictReader(open('/tmp/s7/f/OPS-62/hasil.csv', encoding='utf-8'))}
with open(D + 'POS-RINCI.csv', 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh); w.writerow(['id', 'dimensi', 'satuan', 'label_id'])
    for i in IDS:
        r = reg[i]; assert r['tipe'] == 'RUMUS', i; assert i in H, i
        w.writerow([i, r['dimensi'] or '-', r['satuan'], r['label_id']])
print(len(IDS), 'pos', len(set(IDS)))
