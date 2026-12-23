"""Pembaca nilai pembanding untuk hitung_e10.py, hitung_e12.py, dan bukti_mutasi.py.
Sejak revisi 10 sumbernya keluaran mesin sesudah revisi (/tmp/s7/f/OPS-73/hasil.csv); dulu workbook model/o73x.xlsx, yang masih versi sebelum revisi.
Hanya membaca; mesin hitung tidak dijalankan. W('L2.E10.IDLE') -> [Jan, Feb, Mar]; W('L2.E10.PEL_TAGIH', 'o=..|c=..')."""
import csv
_H = {}
for _r in csv.DictReader(open('/tmp/s7/f/OPS-73/hasil.csv', encoding='utf-8')):
    try: _H.setdefault(_r['id'] + '|' + _r['indeks'], {})[_r['periode']] = float(_r['nilai'] or 0)
    except ValueError: pass
def W(i, idx=''):
    d = _H.get(i + '|' + idx)
    if d is None:
        if not ada(i): raise KeyError(f'{i}|{idx} tidak ada di keluaran mesin')
        return [0, 0, 0]
    return [d.get(p, 0) for p in ('2027-01', '2027-02', '2027-03')]
def ada(i): return [x for x in _H if x.startswith(i + '|')]
