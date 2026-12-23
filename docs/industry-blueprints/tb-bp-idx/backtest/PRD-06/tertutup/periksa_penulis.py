"""Pemeriksaan sendiri penulis kebijakan PRD-06 (tidak menjalankan mesin hitung; hanya parser rumus).
Pakai: python3 -I periksa_penulis.py"""
import csv, os, re, sys
D = os.path.dirname(os.path.abspath(__file__)); B = os.path.dirname(D)
sys.path.insert(0, '/home/claude/mesin')
baca = lambda f: list(csv.DictReader(open(f, encoding='utf-8')))
keb = open(B + '/KEBIJAKAN.md', encoding='utf-8').read()
inp = {r['id']: r for r in baca(B + '/DAFTAR-INPUT.csv')}
reg = {}
for f in os.listdir(B + '/paket'):
    if f.startswith('registry-'):
        for r in baca(B + '/paket/' + f): reg[r['id']] = r
lain = {r['id'] for f in ('POS-RINCI.csv', 'POS-SALDO.csv', 'POS-LAPORAN.csv') for r in baca(B + '/' + f)}
salah = 0
ids = set(re.findall(r'L[123]\.[A-Z0-9]+\.[A-Z0-9_]+', keb))
for i in sorted(ids):
    if i not in inp and i not in lain: print('ID BUKAN ISIAN/POS:', i); salah += 1
    if i not in reg: print('ID TIDAK ADA DI REGISTRY:', i); salah += 1
for i, r in inp.items():
    if i.startswith(('L2.E4.', 'L3.PRD06.')) and i not in ids: print('INPUT TIDAK DISEBUT:', i, r['tipe']); salah += 1
for kata in ('SESUAIKAN', 'DITULIS DI SINI', 'JUMLAH_', 'AWAL(', 'BERIKUT(', 'MAKS(', 'JIKA(', 'PILIH_BASIS', 'SUSUN_'):
    if kata in keb: print('SISA KATA TERLARANG:', kata); salah += 1
# id non-isian (RUMUS) yang disebut: hanya boleh pos saldo/rinci/laporan
for i in sorted(ids):
    if i in reg and reg[i]['tipe'] in ('RUMUS', 'CEK') and i not in lain: print('ID RUMUS DISEBUT:', i); salah += 1
# rujukan K-nn ada definisinya
defs = set(re.findall(r'^\*\*(K-\d+[a-z]?)†? ', keb, re.M))
for k in sorted(set(re.findall(r'K-\d+[a-z]?', keb)) - defs): print('RUJUKAN TANPA DEFINISI:', k); salah += 1
# POS-RINCI
pr = baca(B + '/POS-RINCI.csv')
for r in pr:
    q = reg.get(r['id'])
    if not q or q['tipe'] != 'RUMUS': print('POS-RINCI bukan RUMUS:', r['id']); salah += 1; continue
    if q['dimensi'] != r['dimensi']: print('POS-RINCI dimensi beda:', r['id'], q['dimensi']); salah += 1
    if q['satuan'] != r['satuan']: print('POS-RINCI satuan beda:', r['id'], q['satuan']); salah += 1
# MUTASI
import rumus
mu = baca(D + '/MUTASI.csv')
for r in mu:
    q = reg.get(r['id'])
    if not q or r['lama'] not in q['rumus']: print('MUTASI lama tidak ada:', r['nama']); salah += 1; continue
    baru = q['rumus'].replace(r['lama'], r['baru'], 1)
    if baru == q['rumus']: print('MUTASI tanpa perubahan:', r['nama']); salah += 1
    try:
        rumus.parse(baru) if hasattr(rumus, 'parse') else rumus.urai(baru)
    except Exception as e:
        print('MUTASI tidak terbaca:', r['nama'], e); salah += 1
print(f'KEBIJAKAN {keb.count(chr(10))} baris, {len(defs)} kebijakan; POS-RINCI {len(pr)}; MUTASI {len(mu)}; id disebut {len(ids)}; salah {salah}')
sys.exit(1 if salah else 0)
