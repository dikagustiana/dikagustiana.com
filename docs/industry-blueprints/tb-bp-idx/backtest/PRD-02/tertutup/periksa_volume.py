"""Pemeriksaan sendiri penulis kebijakan PRD-02 (bukan kunci): rencana volume, rantai massa, jam mesin,
utilisasi, shift tambahan, dan faktor serap dihitung dari masukan/ menurut KEBIJAKAN bagian C. Mesin tidak dijalankan."""
import csv
from collections import defaultdict
D = '/home/claude/backtest/PRD-02/masukan/'
BLN = ['2027-01', '2027-02', '2027-03']
isi = defaultdict(dict)
for r in csv.DictReader(open(D + 'isian.csv', encoding='utf-8')):
    k = (r['id'], r['indeks'])
    if r['periode'] == '*':
        for b in BLN: isi[k].setdefault(b, r['nilai'])
    else: isi[k][r['periode']] = r['nilai']
def v(i, idx='', b=BLN[0]):
    x = isi.get((i, idx), {}).get(b, '')
    try: return float(x)
    except ValueError: return 0.0
sa = {(r['id'], r['indeks']): float(r['nilai']) for r in csv.DictReader(open(D + 'saldo_awal.csv', encoding='utf-8'))}
hk = {r['periode']: int(r['hari_kalender']) for r in csv.DictReader(open(D + 'periode.csv', encoding='utf-8'))}
P = ['daging olahan beku', 'ikan olahan beku', 'siap saji beku']
C = ['ritel modern', 'horeka dan institusi', 'distributor beku', 'daring']
S = ['thawing', 'penggilingan', 'pembentukan', 'pemasakan', 'pembekuan', 'pengemasan']
jual = {b: {p: sum(v('L2.E3.VOL_JUAL', f'p={p}|c={c}', b) for c in C) for p in P} for b in BLN}
stok = {p: sa[('L2.E3.STOK_JADI_UNIT', f'p={p}')] for p in P}
import math
for i, b in enumerate(BLN):
    nb = BLN[min(i + 1, 2)]; hari = hk[b]; kerja = hari - v('L1.1.HARI_LIBUR', '', b)
    prod = {}
    for p in P:
        tgt = jual[nb][p] * v('L3.PRD02.HARI_STOK_JADI', f'p={p}', b) / hari
        hapus = stok[p] * v('L3.PRD02.KEDALUWARSA', f'p={p}', b)
        prod[p] = max(0, jual[b][p] + tgt + hapus - stok[p]); stok[p] += prod[p] - jual[b][p] - hapus
    def rend(p, s):
        return {'thawing': 1 - v('L3.PRD02.DRIP', f'p={p}'), 'penggilingan': v('L3.PRD02.REND_GILING', f'p={p}'),
                'pembentukan': v('L3.PRD02.REND_BENTUK', f'p={p}'), 'pemasakan': 1 - v('L3.PRD02.LOSS_MASAK', f'p={p}'),
                'pembekuan': v('L3.PRD02.REND_BEKU', f'p={p}'), 'pengemasan': 1 - v('L3.PRD02.REJECT_KEMAS', f'p={p}')}[s]
    masuk = {}
    for p in P:
        x = prod[p]
        for s in reversed(S): x = x / rend(p, s); masuk[p, s] = x
    def jm(p, s):
        if s == 'penggilingan': return v('L3.PRD02.JAM_GILING', f'p={p}')
        if s == 'pembekuan': return v('L3.PRD02.JAM_BEKU', f'p={p}')
        return v('L2.E3.JAM_MESIN_UNIT', f'p={p}|s={s}')
    util = {}; print(b, 'produksi', {p: round(prod[p], 1) for p in P}, 'stok akhir', {p: round(stok[p], 1) for p in P})
    for s in S:
        jam = sum(masuk[p, s] * jm(p, s) for p in P)
        per = kerja * v('L2.E3.JAM_SHIFT', f's={s}') * v('L2.E3.LINI', f's={s}') * (1 - v('L3.PRD02.HENTI_TAHAP', f's={s}'))
        ters = per * v('L2.E3.SHIFT', f's={s}'); util[s] = jam / ters
        cad = v('L2.E3.SHIFT_CADANGAN', f's={s}')
        buka = min(cad, math.ceil(max(0, jam - ters) / per)) if cad else 0
        print(f'   {s:<13} jam {jam:9.2f} tersedia {ters:8.2f} util {util[s]:.4f} kurang {max(0, jam - ters):8.2f} '
              f'per shift {per:7.2f} rasio {max(0, jam - ters) / per:.3f} buka {buka}')
    up = max(util.values()); print('   util penentu', round(up, 4), max(util, key=util.get), 'faktor serap', round(min(1, up / v('L3.PRD02.KAP_NORMAL_L3')), 4))
