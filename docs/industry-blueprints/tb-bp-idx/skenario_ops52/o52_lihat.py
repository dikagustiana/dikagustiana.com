"""Ringkas keluaran mesin untuk menyetel skenario OPS-52 (alat bantu, bukan bukti). Pakai: python3 -I o52_lihat.py <keluaran> [id,id,...]"""
import csv, sys
from collections import defaultdict
d = defaultdict(dict)
for r in csv.DictReader(open(sys.argv[1] + '/hasil.csv')):
    d[(r['id'], r['indeks'])][r['periode']] = r['nilai']
def f(v):
    try: x = float(v); return f'{x:,.3f}' if abs(x) < 100 else f'{x:,.0f}'
    except: return v
ids = sys.argv[2].split(',') if len(sys.argv) > 2 else ['L1.15.PENDAPATAN', 'L1.15.HPP', 'L2.E8.IDLE', 'L2.E8.BENCH', 'L1.15.LABA_BERSIH', 'L1.15.KAS', 'L2.E8.UTIL_PENENTU', 'L2.E8.FAKTOR_SERAP', 'L2.E8.TERSERAP_PCT', 'L2.E8.UTIL_TOTAL', 'L2.E8.UTIL_ALAT', 'L2.E8.CEK_JAM', 'L2.E8.CEK_KAP_ALAT', 'L1.15.CEK_NERACA']
for (i, ix), v in sorted(d.items()):
    if any(i == x or i.startswith(x + '*') for x in ids) or i in ids:
        print(i, ix, ' | '.join(f(v.get(t, '')) for t in sorted(v)))
