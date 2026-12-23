"""Pemeriksaan revisi 11 PRD-72 (jenis tb). Mesin tidak dijalankan; hanya membaca keluaran sebelum (/tmp/dasar11) dan sesudah (/tmp/s7/f).
(a) semua sel lama tetap; (b) akun baru dihitung dari komponen menurut kalimat O.1; (c) hubungan kontrol TB."""
import csv
K = 'PRD-72'; D = f'/home/claude/backtest/{K}/'; P = ['2027-01', '2027-02', '2027-03']
def baca(p, k): return {tuple(r[x] for x in k): r['nilai'] for r in csv.DictReader(open(p, encoding='utf-8'))}
def f(x):
    try: return float(x)
    except ValueError: return x
def beda(a, b):
    a, b = f(a), f(b)
    return a != b if isinstance(a, str) or isinstance(b, str) else abs(a - b) > max(1e-6, 1e-12 * abs(b))
gagal = 0
def cek(nama, ok):
    global gagal
    gagal += not ok; print('LULUS' if ok else 'GAGAL', nama)
kh, kt = ('id', 'indeks', 'periode'), ('akun', 'periode')
H0, H1 = (baca(f'/tmp/{x}/{K}/hasil.csv', kh) for x in ('dasar11', 's7/f'))
T0, T1 = (baca(f'/tmp/{x}/{K}/tb_akhir.csv', kt) for x in ('dasar11', 's7/f'))
# (a)
cek(f'hasil.csv: {len(H0)} sel lama ada dan sama', not H0.keys() - H1.keys() and not [k for k in H0 if beda(H0[k], H1[k])])
print('      baris baru:', sorted({i for i, _, _ in H1.keys() - H0.keys()}))
cek(f'tb_akhir.csv: {len(T0)} sel lama ada dan sama', not T0.keys() - T1.keys() and not [k for k in T0 if beda(T0[k], T1[k])])
baru = {a for a, _ in T1.keys() - T0.keys()}
cek('akun TB baru: ' + ', '.join(sorted(baru)), baru == {'HPP', 'KAPITALISASI_BIAYA', 'KAPITALISASI_BUNGA'})
# (b) komponen: pemakaian satuan x harga rata-rata; delapan pool dan tidak terserap; bunga per proyek
def h(i, p, **ix): return f(H1[(i, '|'.join(f'{k}={x}' for k, x in ix.items()), p)])
def jml(i, p): return sum(f(x) for (a, _, t), x in H1.items() if a == i and t == p)
def kum(fn, p): return sum(fn(q) for q in P if q <= p)
B = 'bahan pemeliharaan gedung'
def bahan(p): return sum(f(x) * h('L2.E5.HARGA_RATA', p, m=B) for (a, ix, t), x in H1.items() if a == 'L2.E5.PAKAI_UNIT' and t == p)
TAK = lambda p: h('L2.E11.IDLE', p)
isi = {
    'HPP': bahan, 'KAPITALISASI_BIAYA': lambda p: -jml('L2.E11.OVH_KAPITAL', p), 'KAPITALISASI_BUNGA': lambda p: -jml('L2.E11.BUNGA_KAP_R', p),
    'BUNGA_BANK': lambda p: jml('L1.12.BUNGA', p), 'IDLE': lambda p: h('L2.E5.IDLE', p),
    'K15_HPP_OVH_IDLE': lambda p: jml('L2.E11.POOL_NILAI', p) - jml('L2.E11.OVH_KAPITAL', p),
    'K15_OVH_PERIZINAN': lambda p: h('L2.E11.POOL_NILAI', p, g='perizinan dan legalitas'), 'K15_OVH_KEAMANAN': lambda p: h('L2.E11.POOL_NILAI', p, g='keamanan dan kebersihan lokasi'),
    'K15_OVH_ASURANSI': lambda p: h('L2.E11.POOL_NILAI', p, g='asuransi pekerjaan konstruksi'),
    'K15_OVH_PEML_LOKASI': lambda p: h('L2.E11.POOL_NILAI', p, g='pemeliharaan lokasi dan fasilitas sementara')}
for a, fn in isi.items():
    x = [kum(fn, p) for p in P]; m = [f(T1[(a, p)]) for p in P]
    cek(f'{a}: ' + ' / '.join(f'{y / 1e6:,.3f}' for y in x) + ' juta', all(abs(u - v) < 0.5 for u, v in zip(x, m)))
cek('overhead tidak terserap: kedua hitungan K-139 butir 5 sama', all(abs(h('L2.E11.IDLE', p) - h('L2.E11.OVH_TAK_SERAP', p)) < 1e-3 for p in P))
# (c)
J = {r['kunci']: r['jenis'] for r in csv.DictReader(open(D + 'AKUN-TB.csv', encoding='utf-8'))}
laba = 0
for t in P:
    laba += f(H1[('L1.15.LABA_BERSIH', '', t)])
    lr = sum(f(x) for (a, p), x in T1.items() if p == t and J[a] in ('pendapatan', 'beban')); ner = sum(f(x) for (a, p), x in T1.items() if p == t and J[a] in ('aset', 'liabilitas', 'ekuitas'))
    s = f(T1[('IDLE', t)]) + f(T1[('K15_HPP_OVH_IDLE', t)])
    cek(f'{t}: akun neraca {ner:.3f}; laba rugi + laba kumulatif {lr + laba:.3f} = IDLE + K15_HPP_OVH_IDLE {s:.3f}', abs(ner) < 1 and abs(lr + laba - s) < 1)
print('PERIKSA', 'GAGAL' if gagal else 'LULUS')
