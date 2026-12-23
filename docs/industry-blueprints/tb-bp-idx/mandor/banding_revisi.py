"""Mandor: bandingkan keluaran mesin SESUDAH revisi registry dengan garis dasar kerja 9 (/tmp/dasar10/<KODE>/).
Pakai: python3 -I banding_revisi.py [--rinci KODE] [--dasar FOLDER] [--keluar FOLDER]   (mesin dijalankan ke /tmp/rev10/<KODE>; backtest/<KODE>/keluaran tidak ditulis)
Per paket: jumlah sel yang dinilai kunci (pos laporan tanpa indeks, akun TB, pos rinci) yang berubah, dan jumlah seluruh sel yang berubah.
Paket yang tidak disebut dalam rencana revisi harus 0 dan 0."""
import csv, os, re, subprocess, sys
A = '/home/claude'; B = f'{A}/backtest'
arg = lambda n, d: sys.argv[sys.argv.index(n) + 1] if n in sys.argv else d
D0 = arg('--dasar', '/tmp/dasar10'); D1 = arg('--keluar', '/tmp/rev10')
norm = lambda x: '|'.join(sorted(p for p in x.split('|') if p))
def baca(o):
    H = {}
    for x in csv.DictReader(open(o + '/hasil.csv', encoding='utf-8')): H[(x['id'], norm(x['indeks']), x['periode'])] = x['nilai']
    for x in csv.DictReader(open(o + '/tb_akhir.csv', encoding='utf-8')): H[('AKUN:' + x['akun'], '', x['periode'])] = x['nilai']
    return H
def beda(a, b):
    try: return abs(float(a) - float(b)) > 1e-6 * max(1.0, abs(float(a)))
    except (ValueError, TypeError): return (a or '') != (b or '')
rinci = sys.argv[sys.argv.index('--rinci') + 1] if '--rinci' in sys.argv else None
ks = [rinci] if rinci else sorted(d for d in os.listdir(B) if re.match(r'(OPS|PRD)-\d+$', d))
ubah = []; gagal = []
for K in ks:
    r = subprocess.run(['python3', '-I', f'{A}/mesin/hitung.py', f'{B}/{K}/paket', f'{B}/{K}/masukan', f'{D1}/{K}'], capture_output=True, text=True)
    if r.returncode: gagal.append(K); continue
    H0, H1 = baca(f'{D0}/{K}'), baca(f'{D1}/{K}')
    PL = {x['id'] for x in csv.DictReader(open(f'{B}/{K}/POS-LAPORAN.csv', encoding='utf-8'))}
    PR = {x['id'] for x in csv.DictReader(open(f'{B}/{K}/POS-RINCI.csv', encoding='utf-8'))} if os.path.exists(f'{B}/{K}/POS-RINCI.csv') else set()
    dn = lambda k: (k[0] in PL and k[1] == '') or k[0].startswith('AKUN:') or k[0] in PR
    semua = [k for k in set(H0) | set(H1) if beda(H0.get(k), H1.get(k))]
    nil = [k for k in semua if dn(k)]
    if semua:
        ids = sorted({k[0] for k in nil}); ubah.append((K, len(nil), len(semua), ids))
        if rinci:
            for k in sorted(nil)[:60]: print('  ', k[0], k[1][:20], k[2][-2:], (H0.get(k) or '-')[:18], '->', (H1.get(k) or '-')[:18])
print(f'{len(ks)} paket dijalankan; mesin gagal: {gagal or "tidak ada"}; paket berubah: {len(ubah)}; tidak berubah: {len(ks) - len(ubah) - len(gagal)}')
for K, n, m, ids in ubah: print(f'  {K}: sel dinilai berubah {n}, seluruh sel berubah {m} | {", ".join(i.replace("L1.15.", "").replace("AKUN:", "A:") for i in ids[:14])}{" ..." if len(ids) > 14 else ""}')
