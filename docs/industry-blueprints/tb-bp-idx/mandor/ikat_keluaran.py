"""Mandor: uji ikatan pada satu folder keluaran mesin semua paket. Pakai: python3 -I ikat_keluaran.py <folder>
Neraca (aset = liabilitas + ekuitas), kas (kas akhir = kas bulan lalu + arus kas bersih), CEK_NERACA dan CEK_TB nol, galat bukan peringatan."""
import csv, os, sys
R = sys.argv[1]
def f(v):
    try: return float(v)
    except (ValueError, TypeError): return None
ks = sorted(os.listdir(R)); bad = []; ncek = 0; gal = {}
for K in ks:
    rows = list(csv.DictReader(open(f'{R}/{K}/hasil.csv', encoding='utf-8')))
    H = {(x['id'], x['periode']): f(x['nilai']) for x in rows if x['indeks'] == '' and f(x['nilai']) is not None}
    per = sorted({p for (i, p) in H if i == 'L1.15.TOTAL_ASET'}); g = lambda i, p: H.get(('L1.15.' + i, p), 0.0); prev = None
    for p in per:
        if abs(g('TOTAL_ASET', p) - g('TOTAL_LIAB', p) - g('EKUITAS', p)) > 1e-3: bad.append((K, p, 'neraca'))
        if prev is not None and abs(g('KAS', p) - g('KAS', prev) - g('ARUS_KAS_BERSIH', p)) > 1e-3: bad.append((K, p, 'kas'))
        prev = p
    for x in rows:
        if x['id'] in ('L1.15.CEK_NERACA', 'L1.16.CEK_TB'):
            ncek += 1
            if abs(f(x['nilai']) or 0) > 1e-3: bad.append((K, x['periode'], x['id']))
    for x in csv.DictReader(open(f'{R}/{K}/galat.csv', encoding='utf-8')):
        v = list(x.values())
        if 'peringatan' not in ' '.join(str(a) for a in v).lower(): gal.setdefault((K, v[1] if len(v) > 1 else ''), 0); gal[(K, v[1] if len(v) > 1 else '')] += 1
print(f'paket {len(ks)} | ikatan gagal: {bad or "tidak ada"} | baris cek neraca dan TB {ncek} | galat bukan peringatan: {dict(gal) or "tidak ada"}')
