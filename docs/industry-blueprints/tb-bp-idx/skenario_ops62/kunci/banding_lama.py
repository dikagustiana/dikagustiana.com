# Bandingkan kunci baru dengan salinan lama10. Pakai: banding_lama.py <KODE>
import csv, sys
from fractions import Fraction as F
K = sys.argv[1]; k = K.lower().replace('-', ''); B = f'/home/claude/backtest/{K}/'; L = f'/home/claude/skenario_{k}/kunci/lama10/'
for f, n in (('kunci.csv', 2), ('kunci_rinci.csv', 3)):
    a, b = ({tuple(r[:n]): F(r[n]) for r in list(csv.reader(open(p + f, encoding='utf-8')))[1:]} for p in (L, B))
    print(f, len(a), len(b), 'hilang', sorted(set(a) - set(b)))
    for q in b:
        if q not in a: print('  BARU', *q, float(b[q]))
        elif a[q] != b[q]: print('  ', *q, 'lama', float(a[q]), 'baru', float(b[q]), 'selisih', float(b[q] - a[q]))
