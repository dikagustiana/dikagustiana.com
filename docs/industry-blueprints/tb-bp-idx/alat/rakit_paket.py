"""Rakit paket per sub-industri: L1 + engine yang dipakai + lapis 3 + antarmuka komposisi.
Pakai: python3 -I rakit_paket.py <folder bp> <list56.json> <kode, mis. PRD-03> <folder keluaran>"""
import csv, json, os, re, shutil, sys
BP, LIST, KODE, OUT = sys.argv[1:5]
L = {x['file'].split('-')[0] + '-' + x['file'].split('-')[1]: x for x in json.load(open(LIST, encoding='utf-8'))}
eng = sorted(set(re.findall(r'E\d+', L[KODE]['engine'])))
os.makedirs(OUT, exist_ok=True)
for f in os.listdir(OUT): os.remove(os.path.join(OUT, f))
for f in ['registry-L1.csv', 'BP-SKEMA.md', f'registry-L3-{KODE}.csv'] + [f'registry-L2-{e}.csv' for e in eng]:
    src = os.path.join(BP, f)
    if os.path.exists(src): shutil.copy(src, OUT)
    elif f.startswith('registry-L2-'): print('BELUM ADA engine', f)
import glob
akun = {}
for af in [os.path.join(BP, 'akun-tb-usulan.csv')] + sorted(glob.glob(os.path.join(BP, 'akun-tambahan-*.csv'))):
    for a in csv.DictReader(open(af, encoding='utf-8')): akun.setdefault(a['nama'], a)
# daftar akun paket: akun lapis 1 ditambah akun yang dirujuk akun_penampung baris registry paket ini (L1, engine, L3)
pakai = set()
for f in os.listdir(OUT):
    if f.startswith('registry-') and f.endswith('.csv'):
        for r in csv.DictReader(open(os.path.join(OUT, f), encoding='utf-8')):
            if r.get('akun_penampung'): pakai.add(r['akun_penampung'])
akun_paket = [a for a in akun.values() if a['lapis'] == '1' or 'TB:' + a['nama'] in pakai]
with open(os.path.join(OUT, 'akun-tb-usulan.csv'), 'w', newline='', encoding='utf-8') as fh:
    w = csv.DictWriter(fh, fieldnames=['kunci', 'nama', 'lapis', 'jenis']); w.writeheader(); w.writerows(akun_paket)
rows = [r for e in eng if os.path.exists(os.path.join(BP, f'registry-L2-{e}.csv'))
        for r in csv.DictReader(open(os.path.join(BP, f'registry-L2-{e}.csv'), encoding='utf-8'))]
kol = list(csv.DictReader(open(os.path.join(BP, 'registry-L1.csv'), encoding='utf-8')).fieldnames)
ekspor = {}
for r in rows:
    m = re.fullmatch(r'L2\.(E\d+)\.IF_([A-Z_]+)', r['id'])
    if m: ekspor.setdefault(m.group(2), []).append(r)
out = []
for k, rs in ekspor.items():
    d = rs[0]['dimensi']; idx = '' if d == '-' else '[' + d + ']'
    r = {c: '' for c in kol}
    r.update(id=f'L2.IF.{k}', lapis='2', bagian='0', label_id=rs[0]['label_id'].replace('Ekspor: ', 'Antarmuka: '),
             label_en=rs[0]['label_en'].replace('Export: ', 'Interface: '), satuan=rs[0]['satuan'], tipe='RUMUS',
             arus_saldo=rs[0]['arus_saldo'], rumus=' + '.join(x['id'] + idx for x in rs), dimensi=d, fsli=rs[0]['fsli'],
             catatan='Komposisi ekspor semua engine dalam paket')
    if 'jenis_link' in r: r['jenis_link'] = 'DEFINISI'
    out.append(r)
with open(os.path.join(OUT, 'registry-L2-IF.csv'), 'w', newline='', encoding='utf-8') as fh:
    w = csv.DictWriter(fh, fieldnames=kol); w.writeheader(); w.writerows(out)
print(KODE, 'engine', eng, 'antarmuka', len(out))
