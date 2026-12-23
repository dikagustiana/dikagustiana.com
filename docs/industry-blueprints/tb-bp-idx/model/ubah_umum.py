"""Ubah sel isian di Excel dan isian mesin secara sama, hitung ulang keduanya, lalu bandingkan (dipakai uji_ubah*.py).
Kasus: {nama: [(id, indeks, bulan ke- atau None untuk isian tetap, nilai)]}. Nilai teks 'YYYY-MM' berarti tanggal."""
import csv, json, os, shutil, subprocess, openpyxl
from datetime import date
F = '/home/claude'


def jalan(paket, dasar, xlsx, peta, bulan, kasus, awalan='u'):
    P = json.load(open(peta)); base = list(csv.DictReader(open(dasar + '/isian.csv'))); lulus = 0
    for n, (nama, ub) in enumerate(kasus.items()):
        d = f'{awalan}{n}'; shutil.rmtree(d, ignore_errors=True); shutil.copytree(dasar, d)
        wb = openpyxl.load_workbook(xlsx); rows = [dict(r) for r in base]
        for i, x, m, v in ub:
            sh, r, _ = P[i + '|' + x]; c = wb[sh].cell(r, 4 if m is None else 4 + m)
            lanjut = m and m < len(bulan) and str(wb[sh].cell(r, 5 + m).value).startswith('=')
            c.value = date(int(v[:4]), int(v[5:]), 1) if isinstance(v, str) else v
            if m is None:
                rows = [q for q in rows if not (q['id'] == i and q['indeks'] == x)] + [dict(id=i, indeks=x, periode='*', nilai=str(v))]
            else:
                bl = bulan[m - 1:] if lanjut else [bulan[m - 1]]
                rows = [q for q in rows if not (q['id'] == i and q['indeks'] == x and q['periode'] in bl)] + [dict(id=i, indeks=x, periode=b, nilai=str(v)) for b in bl]
        with open(d + '/isian.csv', 'w', newline='') as h: w = csv.DictWriter(h, ['id', 'indeks', 'periode', 'nilai']); w.writeheader(); w.writerows(rows)
        wb.save(d + '.xlsx')
        subprocess.run(['python3', '-I', F + '/mesin/hitung.py', paket, d, 'k' + d], check=True, capture_output=True)
        q = subprocess.run(['python3', '/mnt/skills/public/xlsx/scripts/recalc.py', d + '.xlsx', '180'], capture_output=True, text=True).stdout
        print('==', nama, json.loads(q)['status'])
        out = subprocess.run(['python3', 'banding.py', d + '.xlsx', peta, 'k' + d + '/hasil.csv'], capture_output=True, text=True).stdout.splitlines()
        print('\n'.join(out[:8]))
        a = out[0].split(); lulus += a[2] == a[4]
        for z in (d, 'k' + d): shutil.rmtree(z, ignore_errors=True)
        os.remove(d + '.xlsx')
    print(f'UBAH ASUMSI: {lulus} kasus cocok penuh dari {len(kasus)}')
    return lulus == len(kasus)
