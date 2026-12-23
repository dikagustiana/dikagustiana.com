"""Tiap angka rinci (berdesimal koma atau bertitik ribuan) di KEBIJAKAN.md dicari di hitungan tangan, isian, atau saldo awal."""
import csv, re, sys
sys.path.insert(0, '/home/claude/backtest/OPS-68/tertutup')
import hitung_tangan as h
D = '/home/claude/backtest/OPS-68/'
nil = [abs(float(x)) for d in h.hitung().values() for x in d.values()]
for f, k in (('isian', 'nilai'), ('saldo_awal', 'nilai')):
    for r in csv.DictReader(open(D + f'masukan/{f}.csv', encoding='utf-8')):
        try: nil.append(abs(float(r[k])))
        except ValueError: pass
t = open(D + 'KEBIJAKAN.md', encoding='utf-8').read(); tak = {}
for m in re.finditer(r'(?<![\w.,-])\d{1,3}(?:\.\d{3})*(?:,\d+)?(?![\w])', t):
    s = m[0].rstrip('.'); 
    if ',' not in s and '.' not in s: continue
    x = float(s.replace('.', '').replace(',', '.')); des = len(s.split(',')[1]) if ',' in s else 0
    if not any(abs(y / sk - x) <= 0.51 * 10 ** -des for y in nil for sk in (1, 1e6)): tak.setdefault(s, t[max(0, m.start() - 45):m.end() + 15].replace('\n', ' '))
print(len(tak), 'angka tidak ditemukan langsung:'); [print(' ', k, '|', v) for k, v in tak.items()]
