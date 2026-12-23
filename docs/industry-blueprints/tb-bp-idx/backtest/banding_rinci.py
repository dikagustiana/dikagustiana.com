"""Bandingkan kunci_rinci.csv (hitung tangan pos rincian engine) dengan keluaran/hasil.csv mesin.
Pakai: python3 -I banding_rinci.py <folder paket back test>
Kunci: (id, indeks, periode). Urutan bagian indeks tidak dipersoalkan. Lulus bila selisih <= 1e-6 relatif atau <= 0,5 mutlak
untuk baris rupiah, dan <= 1e-6 relatif atau 1e-6 mutlak untuk baris lain. Keluaran: banding_rinci.csv."""
import csv, os, sys
D = sys.argv[1]
norm = lambda x: '|'.join(sorted(p.strip() for p in x.split('|') if p.strip()))
hasil = {}
for r in csv.DictReader(open(os.path.join(D, 'keluaran', 'hasil.csv'), encoding='utf-8')):
    hasil[(r['id'], norm(r['indeks']), r['periode'])] = r['nilai']
rp = {r['id'] for r in csv.DictReader(open(os.path.join(D, 'POS-RINCI.csv'), encoding='utf-8')) if r['satuan'] == 'Rp'}
baris, gagal, per = [], 0, {}
for r in csv.DictReader(open(os.path.join(D, 'kunci_rinci.csv'), encoding='utf-8')):
    k = (r['id'], norm(r['indeks']), r['periode']); m = hasil.get(k)
    try: a = float(r['nilai'])
    except ValueError: a = None
    if m is None: st, sel = 'TIDAK ADA DI MODEL', ''
    elif a is None: st, sel = 'KUNCI BUKAN ANGKA', ''
    else:
        b = float(m or 0); sel = b - a
        tol = max(0.5 if r['id'] in rp else 1e-6, 1e-6 * abs(a))
        st = 'OK' if abs(sel) <= tol else 'SELISIH'
    gagal += st != 'OK'; per.setdefault(r['id'], [0, 0])[st != 'OK'] += 1
    baris.append(dict(id=r['id'], indeks=r['indeks'], periode=r['periode'], kunci=r['nilai'], model=m if m is not None else '', selisih=sel, status=st))
w = csv.DictWriter(open(os.path.join(D, 'banding_rinci.csv'), 'w', newline='', encoding='utf-8'), fieldnames=list(baris[0])); w.writeheader(); w.writerows(baris)
for i, (ok, tak) in per.items():
    if tak: print(f'{i:<32} cocok {ok:>3}  tidak {tak:>3}')
for x in [b for b in baris if b['status'] != 'OK'][:25]: print('  ', x['id'], x['indeks'], x['periode'], 'kunci', x['kunci'], 'model', x['model'], x['status'])
print(f'RINCI: {len(baris) - gagal} cocok, {gagal} tidak cocok dari {len(baris)} sel')
sys.exit(1 if gagal else 0)
