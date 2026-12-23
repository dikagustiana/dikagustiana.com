"""Pembaca keluaran mesin sesudah revisi 10, /tmp/s7/f/OPS-74/hasil.csv (dibuat mandor; mesin tidak dijalankan penulis).
H('L2.E8.IDLE') -> [Jan, Feb, Mar]; H('L2.E8.HPP', 'p=implementasi dan kustomisasi'). Hanya untuk memeriksa kalimat sendiri."""
import csv
_D = {}
for r in csv.DictReader(open('/tmp/s7/f/OPS-74/hasil.csv', encoding='utf-8')):
    _D.setdefault((r['id'], r['indeks']), {})[r['periode']] = r['nilai']
P = ['2027-01', '2027-02', '2027-03']
def H(i, idx=''):
    d = _D.get((i, idx))
    if d is None:
        c = [k[1] for k in _D if k[0] == i]
        if not c: raise KeyError(i)
        raise KeyError(f'{i}|{idx} tidak ada; indeks: {c[:12]}')
    out = []
    for p in P:
        v = d.get(p, d.get('', '0'))
        try: out.append(float(v))
        except ValueError: out.append(v)
    return out
def idx(i): return sorted({k[1] for k in _D if k[0] == i})
