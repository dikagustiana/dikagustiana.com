"""Menulis ../POS-RINCI.csv: daftar id dari tabel O.1 bagian_OP.md, dimensi, satuan, dan label dari registry paket."""
import csv, re, glob
D = '/home/claude/backtest/OPS-63/'
reg = {r['id']: r for f in glob.glob(D + 'paket/registry-*.csv') for r in csv.DictReader(open(f, encoding='utf-8'))}
ids = re.findall(r'^\| (L[23]\.\S+) \|', open(D + 'tertutup/bagian_OP.md', encoding='utf-8').read(), re.M)
w = csv.writer(open(D + 'POS-RINCI.csv', 'w', encoding='utf-8', newline=''), lineterminator='\n'); w.writerow(['id', 'dimensi', 'satuan', 'label_id'])
for i in ids: r = reg[i]; w.writerow([i, r['dimensi'] or '-', r['satuan'], r['label_id']])
print(len(ids), 'pos rinci,', len(set(ids)), 'unik')
