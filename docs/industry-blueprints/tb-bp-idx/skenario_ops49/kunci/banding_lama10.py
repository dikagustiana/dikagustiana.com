# Bandingkan kunci baru dengan salinan lama10, baris demi baris.
import csv
for k in ('49', '51', '55'):
    b, l = f'/home/claude/backtest/OPS-{k}', f'/home/claude/skenario_ops{k}/kunci/lama10'
    for f, n in (('kunci.csv', 2), ('kunci_rinci.csv', 3)):
        a, c = ({tuple(r[:n]): r[n] for r in csv.reader(open(p + '/' + f, encoding='utf-8'))} for p in (l, b))
        beda = [(x, a.get(x), c.get(x)) for x in sorted(set(a) | set(c)) if a.get(x) != c.get(x)]
        print(k, f, 'lama', len(a), 'baru', len(c), 'sama', len(a) - sum(1 for z in beda if z[1] is not None))
        for z in beda: print('   ', z)
