"""Pemeriksaan sendiri penulis kebijakan OPS-46. Hanya membaca berkas dan parser rumus; mesin hitung tidak dijalankan."""
import csv, re, sys
sys.path.insert(0, '/home/claude/mesin')
import rumus
D = '/home/claude/backtest/OPS-46/'
t = open(D + 'KEBIJAKAN.md', encoding='utf-8').read()
di = {r['id']: r for r in csv.DictReader(open(D + 'DAFTAR-INPUT.csv', encoding='utf-8'))}
ps = {r['id'] for r in csv.DictReader(open(D + 'POS-SALDO.csv', encoding='utf-8'))}
pr = [r for r in csv.DictReader(open(D + 'POS-RINCI.csv', encoding='utf-8'))]
pl = {r['id'] for r in csv.DictReader(open(D + 'POS-LAPORAN.csv', encoding='utf-8'))}
reg = {}
for f in ['paket/registry-L1.csv', 'paket/registry-L2-E7.csv', 'paket/registry-L2-IF.csv', 'paket/registry-L3-OPS-46.csv']:
    for r in csv.DictReader(open(D + f, encoding='utf-8')): reg[r['id']] = r
pola = r'L[123]\.[A-Za-z0-9_.]*[A-Za-z0-9_]'
ids_input = set(); ids_saldo = set()
for ln in t.splitlines():
    if ln.startswith('Input'): ids_input |= set(re.findall(pola, ln))
    if ln.startswith('Saldo awal'): ids_saldo |= set(re.findall(pola, ln))
print('id di baris Input:', len(ids_input), '| tidak ada di DAFTAR-INPUT:', sorted(i for i in ids_input if i not in di))
print('id di baris Saldo awal:', len(ids_saldo), '| tidak ada di POS-SALDO:', sorted(i for i in ids_saldo if i not in ps))
semua = set(re.findall(pola, t))
print('id disebut tetapi bukan di DAFTAR-INPUT/POS-SALDO/POS-RINCI:', sorted(i for i in semua if i not in di and i not in ps and i not in {r['id'] for r in pr}))
print('id disebut tetapi tidak ada di registry:', sorted(i for i in semua if i not in reg))
eng = [i for i in di if i.startswith(('L2.', 'L3.'))]
print('input engine+L3:', len(eng), '| belum disebut:', [i for i in eng if i not in semua])
print('disebut tetapi bukan di baris Input:', [i for i in eng if i in semua and i not in ids_input])
print('input L1 tidak disebut (info):', [i for i in di if i.startswith('L1.') and i not in semua])
print('sisa penanda:', re.findall(r'SESUAIKAN|DITULIS DI SINI', t))
print('fungsi rumus di dokumen:', re.findall(r'JUMLAH_|MAKS\(|MIN\(|SUSUN_|PILIH_BASIS|AWAL\(|BERIKUT\(|JIKA\(|GARIS_LURUS|KOSONG\(', t))
# rujukan K-nn yang tidak punya definisi
defs = set(re.findall(r'\*\*(K-\d+[a-z]?)†? ', t)); ruj = set(re.findall(r'K-\d+[a-z]?', t))
print('K dirujuk tanpa definisi:', sorted(ruj - defs), '| jumlah K:', len(defs))
# POS-RINCI
for r in pr:
    q = reg[r['id']]
    assert q['tipe'] == 'RUMUS', r
    assert (q['dimensi'] or '-') == r['dimensi'] and q['satuan'] == r['satuan'] and q['label_id'] == r['label_id'], (r, q['dimensi'], q['satuan'], q['label_id'])
print('POS-RINCI:', len(pr), 'baris, semua RUMUS dan cocok registry; yang juga pos laporan:', [r['id'] for r in pr if r['id'] in pl])
# MUTASI
mut = list(csv.DictReader(open(D + 'tertutup/MUTASI.csv', encoding='utf-8')))
for r in mut:
    assert list(r.keys()) == ['nama', 'id', 'lama', 'baru'], r
    ru = reg[r['id']]['rumus']
    assert r['lama'] and r['lama'] in ru, r
    baru = ru.replace(r['lama'], r['baru'], 1)
    assert baru != ru
    rumus.parse(ru); rumus.parse(baru)
print('MUTASI:', len(mut), 'baris; semua lama ada di rumus dan rumus hasil mutasi terbaca parser')
print('baris KEBIJAKAN:', t.count('\n'))
# tambahan OPS-46
for kata in ['[SESUAIKAN]', 'L2.IF.', '.IF_', 'JUMLAH_', 'SUSUN', 'PILIH_BASIS']:
    assert kata not in t, kata
psr = [r for r in csv.DictReader(open(D + 'POS-SALDO.csv', encoding='utf-8')) if r['id'].startswith(('L2.', 'L3.'))]
print('saldo engine di POS-SALDO:', len(psr), '| belum disebut:', [r['id'] for r in psr if r['id'] not in semua])
dag = re.findall(r'\*\*(K-\d+[a-z]?)†', t); print('bertanda dagger:', len(dag))
pj = [len(l) for l in t.splitlines()]; print('baris terpanjang:', max(pj))
