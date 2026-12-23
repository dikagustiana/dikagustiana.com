# Membandingkan kunci sekarang dengan salinan lama10 (kunci pendahulu). Pakai: banding_lama.py <KODE> <folder skrip>
import csv, sys
kode, d = sys.argv[1:3]
for f, n in (('kunci.csv', 1), ('kunci_rinci.csv', 2)):
    g = lambda p: {tuple(r[:-1]): r[-1] for r in list(csv.reader(open(p, encoding='utf-8')))[1:]}
    a, b = g(f'{d}/lama10/{f}'), g(f'/home/claude/backtest/{kode}/{f}')
    print('##', f, len(a), '->', len(b), '| hilang', sorted(set(a) - set(b)))
    out = {}
    for k in b:
        if k not in a or a[k] != b[k]:
            out.setdefault(k[:-1], {})[k[-1]] = ('baru ' + b[k]) if k not in a else f'{float(b[k]) - float(a[k]):+,.6f}'.rstrip('0').rstrip('.')
    for k, v in out.items(): print(' | '.join(k), v)
