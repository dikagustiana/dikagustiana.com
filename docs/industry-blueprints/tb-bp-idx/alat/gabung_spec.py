"""Gabung spec lama (spec56.json dari Flowchart Factory) dengan spec paket baru IDX-IC.
Pakai: python3 -I gabung_spec.py <spec56.json> <folder spec baru> <list56.json> <PETA-IDX-IC.csv> <spec-induk.json> <list-induk.json>
Engine paket baru diambil dari kolom engine PETA-IDX-IC (baris BARU)."""
import csv, glob, json, os, sys
S56, DIR, L56, PETA, OUT_S, OUT_L = sys.argv[1:7]
spec = json.load(open(S56, encoding='utf-8'))
lst = json.load(open(L56, encoding='utf-8'))
eng = {}
for r in csv.DictReader(open(PETA, encoding='utf-8')):
    if r['status'] == 'BARU': eng[r['paket']] = r['engine']
lama = {'-'.join(k.split('-')[:2]) for k in spec}
for p in sorted(glob.glob(os.path.join(DIR, '*.json'))):
    d = json.load(open(p, encoding='utf-8'))
    key = d['file_code']; kode = '-'.join(key.split('-')[:2])
    if kode in lama: sys.exit(f'kode {kode} bentrok dengan spec lama')
    if kode not in eng: sys.exit(f'{kode} tidak ada di PETA-IDX-IC sebagai BARU')
    spec[key] = d
    lst.append(dict(file=key, engine=eng[kode], status='baru'))
hilang = sorted(set(eng) - {'-'.join(k.split('-')[:2]) for k in spec})
for obj, out in ((spec, OUT_S), (lst, OUT_L)):
    json.dump(obj, open(out + '.tmp', 'w', encoding='utf-8'), ensure_ascii=False, indent=1); os.replace(out + '.tmp', out)
print(len(spec), 'spec;', len(lst), 'paket;', 'spec belum ada:', hilang)
