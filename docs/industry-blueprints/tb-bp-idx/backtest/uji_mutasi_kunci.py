"""Uji mutasi kunci back test: tiap baris MUTASI.csv paket mengubah satu rumus di salinan paket, mesin dijalankan, lalu hasilnya
dibandingkan dengan kunci.csv (pos laporan dan akun TB) dan kunci_rinci.csv. Mutasi TERTANGKAP bila ada pos yang tidak cocok.
Pakai: python3 -I uji_mutasi_kunci.py <KODE>, mis. PRD-01"""
import csv, os, shutil, subprocess, sys, tempfile
KODE = sys.argv[1]; BT = '/home/claude/backtest/' + KODE; MESIN = '/home/claude/mesin/hitung.py'
MUT = [(r['nama'], r['id'], r['lama'], r['baru']) for r in csv.DictReader(open(BT + '/MUTASI.csv', encoding='utf-8'))]
NK = sum(1 for _ in open(BT + '/kunci.csv', encoding='utf-8')) - 1; NR = sum(1 for _ in open(BT + '/kunci_rinci.csv', encoding='utf-8')) - 1
RP = {r['id'] for r in csv.DictReader(open(BT + '/POS-RINCI.csv', encoding='utf-8')) if r['satuan'] == 'Rp'}
norm = lambda x: '|'.join(sorted(p for p in x.split('|') if p))


def banding(k):
    H, TB = {}, {}
    for r in csv.DictReader(open(k + '/hasil.csv', encoding='utf-8')): H[(r['id'], norm(r['indeks']), r['periode'])] = r['nilai']
    for r in csv.DictReader(open(k + '/tb_akhir.csv', encoding='utf-8')): TB[('AKUN:' + r['akun'], r['periode'])] = r['nilai']
    a = 0
    for r in csv.DictReader(open(BT + '/kunci.csv', encoding='utf-8')):
        m = TB.get((r['pos'], r['periode'])) if r['pos'].startswith('AKUN:') else H.get((r['pos'], '', r['periode']))
        try: a += abs(float(m) - float(r['nilai'])) > 1
        except (TypeError, ValueError): a += 1
    b = 0
    for r in csv.DictReader(open(BT + '/kunci_rinci.csv', encoding='utf-8')):
        m = H.get((r['id'], norm(r['indeks']), r['periode']))
        try: b += abs(float(m) - float(r['nilai'])) > max(0.5 if r['id'] in RP else 1e-6, 1e-6 * abs(float(r['nilai'])))
        except (TypeError, ValueError): b += 1
    return a, b


def jalan(paket):
    d = tempfile.mkdtemp(prefix='m01_')
    r = subprocess.run(['python3', '-I', MESIN, paket, BT + '/masukan', d], capture_output=True, text=True)
    out = banding(d) if r.returncode == 0 else None
    shutil.rmtree(d); return out


a, b = jalan(BT + '/paket'); print(f'KONTROL: {a} pos laporan dan {b} pos rinci tidak cocok')
tangkap = 0
for nama, i, lama, baru in MUT:
    d = tempfile.mkdtemp(prefix='p01_'); p = d + '/p'; shutil.copytree(BT + '/paket', p); kena = False
    for f in os.listdir(p):
        if not f.startswith('registry-'): continue
        rd = csv.DictReader(open(p + '/' + f, encoding='utf-8')); kol = rd.fieldnames; rows = list(rd)
        for r in rows:
            if r['id'] == i and lama in r['rumus']: r['rumus'] = r['rumus'].replace(lama, baru, 1); kena = True
        w = csv.DictWriter(open(p + '/' + f, 'w', newline='', encoding='utf-8'), kol); w.writeheader(); w.writerows(rows)
    if not kena: print('TIDAK TERPASANG                 ', nama); shutil.rmtree(d); continue
    h = jalan(p); shutil.rmtree(d)
    st = 'TERTANGKAP (mesin galat)' if h is None else 'TERTANGKAP' if h[0] or h[1] else 'LOLOS'
    tangkap += st != 'LOLOS'
    print(f'{st:<26} laporan {h[0] if h else "-":>3}/{NK}  rinci {h[1] if h else "-":>3}/{NR}  {nama}')
print(f'MUTASI {KODE}: {tangkap} tertangkap dari {len(MUT)}')
sys.exit(0 if a == 0 and b == 0 and tangkap == len(MUT) else 1)
