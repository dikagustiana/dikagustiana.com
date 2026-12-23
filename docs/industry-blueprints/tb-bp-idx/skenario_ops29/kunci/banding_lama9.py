# Banding kunci baru dengan salinan kunci lama (lama9) buatan penyusun. Pakai: python3 -I banding_lama9.py 27
import csv, sys
k = sys.argv[1]
B = f'/home/claude/backtest/OPS-{k}/'; L = f'/home/claude/skenario_ops{k}/kunci/lama9/'
for f, n in (('kunci.csv', 2), ('kunci_rinci.csv', 3)):
    a = [r for r in csv.reader(open(L + f, encoding='utf-8'))][1:]; b = [r for r in csv.reader(open(B + f, encoding='utf-8'))][1:]
    assert [r[:n] for r in a] == [r[:n] for r in b], 'susunan baris berubah'
    o = {}
    for x, y in zip(a, b):
        if x[n] != y[n]: o.setdefault('|'.join(x[:n - 1]), {})[y[n - 1]] = (x[n], y[n])
    print('##', f, len(b), 'baris; pos berubah', len(o), '; sel berubah', sum(map(len, o.values())))
    for p, d in o.items():
        print(p, ' ; '.join(f"{t[-2:]}: " + (f"{int(v[1]) - int(v[0]):+d}" if n == 2 else f"{v[0]} jadi {v[1]}") for t, v in d.items()))
