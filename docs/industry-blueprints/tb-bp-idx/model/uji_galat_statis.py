"""Uji pembangkit: baris bergalat statis (bagi nol) tidak dibuang diam-diam (paket kerja kelima, kerja/SISA-CELAH.md butir 6).
Salinan paket PRD-17 di folder sementara dengan penjaga L3.PRD17.PENY_CETAKAN_UNIT dicabut (keadaan sebelum paket kelima): kantong tanpa
rongga cetakan membagi nol. Harapan: baris kantong tampil, ketiga sel bulannya galat di Excel (#N/A) dan GALAT di mesin; Jumlah cek = 1
(satu baris bergalat); sel lain cocok penuh dengan mesin. Pembanding: paket asli (berpenjaga) tanpa galat dan Jumlah cek 0.
Pakai (dari folder model): python3 uji_galat_statis.py"""
import csv, json, os, shutil, subprocess, sys, tempfile
import openpyxl
F = '/home/claude'; P = F + '/backtest/PRD-17'; R = '/mnt/skills/public/xlsx/scripts/recalc.py'
LAMA = 'L3.PRD17.NILAI_CETAKAN_MODEL[p] / (L3.PRD17.UMUR_SHOT[p] * L3.PRD17.CAVITY_AKTIF[p])'
GAGAL = []


def cek(nama, ok, info=''):
    if not ok: GAGAL.append(nama)
    print(('LULUS ' if ok else 'GAGAL ') + nama + ('' if ok else f'  {info}'))


def bangun(paket, d):
    subprocess.run(['python3', '-I', F + '/mesin/hitung.py', paket, P + '/masukan', d + '/m'], check=True, capture_output=True)
    o = subprocess.run(['python3', 'bangun_excel.py', F + '/mesin', paket, P + '/masukan', 'susunan_prd17.py', d + '/x.xlsx', d + '/x.json'],
                       check=True, capture_output=True, text=True).stdout
    rc = json.loads(subprocess.run(['python3', R, d + '/x.xlsx', '180'], check=True, capture_output=True, text=True).stdout)
    wb = openpyxl.load_workbook(d + '/x.xlsx', data_only=True); peta = json.load(open(d + '/x.json'))
    H = {}
    for r in csv.DictReader(open(d + '/m/hasil.csv', encoding='utf-8')): H.setdefault(r['id'] + '|' + r['indeks'], []).append((r['periode'], r['nilai']))
    beda = []
    for k, (sh, r, j) in peta.items():
        for t, (p, v) in enumerate(sorted(H.get(k, []))):
            c = wb[sh].cell(r, 4 if j == 'tetap' else 5 + t).value
            if hasattr(c, 'year'): c = f'{c.year}-{c.month:02d}'      # sama dengan banding.py
            try: s = abs(float(c or 0) - float(v or 0)) <= max(1e-6, 1e-9 * abs(float(v or 0)))
            except (TypeError, ValueError): s = str(c) == str(v)
            if not s: beda.append((k, p, c, v))
    ws = wb['Cek']; jc = [ws.cell(r, 4).value for r in range(1, ws.max_row + 1) if ws.cell(r, 1).value == 'Jumlah cek']
    return o, rc, beda, jc


d0, d1 = tempfile.mkdtemp(prefix='galat0_'), tempfile.mkdtemp(prefix='galat1_')
o, rc, beda, jc = bangun(P + '/paket', d0)
cek('paket asli: tanpa bagi nol statis', 'bagi nol statis' not in o, o)
cek('paket asli: 0 galat rumus', rc['total_errors'] == 0, rc)
cek('paket asli: cocok penuh dengan mesin', not beda, beda[:3])
cek('paket asli: Jumlah cek 0', jc == [0], jc)
p = d1 + '/paket'; shutil.copytree(P + '/paket', p); f = p + '/registry-L3-PRD-17.csv'
rd = csv.DictReader(open(f, encoding='utf-8')); kol = rd.fieldnames; rows = list(rd); n = 0
for r in rows:
    if r['id'] == 'L3.PRD17.PENY_CETAKAN_UNIT': r['rumus'] = LAMA; n += 1
with open(f, 'w', newline='', encoding='utf-8') as h: w = csv.DictWriter(h, kol); w.writeheader(); w.writerows(rows)
cek('penjaga dicabut di salinan', n == 1)
o, rc, beda, jc = bangun(p, d1)
cek('tanpa penjaga: pembangkit melaporkan bagi nol statis', 'bagi nol statis' in o and 'baris bergalat statis di Jumlah cek: 1' in o, o)
lok = rc.get('error_summary', {}).get('#N/A', {}).get('locations', [])
cek('tanpa penjaga: tepat satu sel galat di Excel (baris tetap kantong)', rc['total_errors'] == 1 and len(lok) == 1, rc)
cek('tanpa penjaga: yang beda dari mesin hanya sel kantong, Excel galat dan mesin GALAT',
    len(beda) == 3 and all(k == 'L3.PRD17.PENY_CETAKAN_UNIT|p=kantong film cetak' and str(c).startswith('#') and v == 'GALAT' for k, _, c, v in beda), beda[:5])
cek('tanpa penjaga: Jumlah cek = 1 (baris bergalat dihitung)', jc == [1], jc)
shutil.rmtree(d0); shutil.rmtree(d1)
print(f'UJI GALAT STATIS: {len(GAGAL)} gagal')
sys.exit(1 if GAGAL else 0)
