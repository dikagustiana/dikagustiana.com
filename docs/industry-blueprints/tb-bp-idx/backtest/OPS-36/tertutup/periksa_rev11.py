"""Revisi 11, paket OPS-36 (jenis kalimat). Hanya membaca berkas; mesin hitung tidak dijalankan.
(a) semua sel lama sama sebelum dan sesudah revisi (batas 1e-6) kecuali memo yang didaftar; (b) kalimat kebijakan yang berubah
dihitung dari komponennya dan dicocokkan; (c) hubungan kontrol TB; (d) mutasi terpasang; (e) rakitan. Galat = kode keluar 1."""
import csv, os, subprocess, sys, tempfile
from fractions import Fraction as F
K = 'OPS-36'; D = f'/home/claude/backtest/{K}/'
A, B = f'/tmp/dasar11/{K}/', f'/tmp/s7/f/{K}/'
BOLEH = {'L3.OPS36.KEBOCORAN_UNIT'}   # memo di luar POS-LAPORAN dan POS-RINCI yang rumusnya diperbaiki
PER = ('2027-01', '2027-02', '2027-03')
gagal = 0


def baca(p): return list(csv.DictReader(open(p, encoding='utf-8')))


def peta(p, kunci):
    d = {}
    for r in baca(p):
        k = tuple(r[x] for x in kunci); assert k not in d, k
        d[k] = r['nilai']
    return d


def angka(x):
    try: return F(x)
    except ValueError: return None


def cek(nama, ok, n):
    global gagal
    gagal += n - ok
    print(f'{nama}: {ok} dari {n} cocok')


# (a) sel lama
for f, kunci in (('hasil.csv', ('id', 'indeks', 'periode')), ('tb_akhir.csv', ('akun', 'periode'))):
    a, b = peta(A + f, kunci), peta(B + f, kunci)
    beda = []
    for k in a.keys() | b.keys():
        x, y = a.get(k), b.get(k)
        if x == y: continue
        fx, fy = (angka(x) if x is not None else None), (angka(y) if y is not None else None)
        if fx is None or fy is None or abs(fx - fy) > F(1, 10**6): beda.append(k)
    lain = [k for k in beda if k[0] not in BOLEH]
    gagal += len(lain)
    print(f'(a) {f}: {len(a)} sel sebelum, {len(b)} sesudah, {len(beda)} beda ({len(beda) - len(lain)} memo terdaftar); di luar daftar: {lain[:5]}')
nilai = {r['id'] for f in ('POS-LAPORAN.csv', 'POS-RINCI.csv') for r in baca(D + f)}
assert not BOLEH & nilai, 'memo yang berubah ternyata pos yang dinilai'

H = {}
for r in baca(B + 'hasil.csv'): H.setdefault(r['id'], {})[(r['indeks'], r['periode'])] = r['nilai']


def h(i, ix, t):
    x = H[i][(ix, t)]
    return F(x) if x != '' else F(0)


def cocok(a, b): return abs(a - b) <= max(F(1, 10**6), abs(b) / 10**12)


PRODUK = sorted({ix for ix, _ in H['L2.E1.KLAIM_TERIMA_RP']})
SEL = [(p, t) for p in PRODUK for t in PER]
# (b) K-27
cek('(b) biaya proses sendiri kosong', sum(h('L2.E1.BIAYA_PROSES_UNIT', p, t) == 0 for p, t in SEL), len(SEL))
cek('(b) K-27 klaim saat terima = unit diklaim x (harga beli di luar biaya proses sendiri)',
    sum(cocok(h('L2.E1.UNIT_KLAIM_TERIMA', p, t) * (h('L2.E1.HARGA_BELI', p, t) - h('L2.E1.BIAYA_PROSES_UNIT', p, t)), h('L2.E1.KLAIM_TERIMA_RP', p, t)) for p, t in SEL), len(SEL))
# (b) O.3 kebocoran per unit, dengan perubahan saldo penyisihan
AWAL_PENY = {r['indeks']: F(r['nilai']) for r in baca(D + 'masukan/saldo_awal.csv') if r['id'] == 'L2.E1.PENYISIHAN_SALDO'}
PRIN = sorted({ix for ix, _ in H['L2.E1.KLAIM_DITOLAK']}); ok = 0
for p, t in SEL:
    n = PER.index(t); lalu = h('L2.E1.PENYISIHAN_SALDO', p, PER[n - 1]) if n else AWAL_PENY[p]
    tolak = sum(h('L2.E1.KLAIM_DITOLAK', r, t) * h('L2.E1.PORSI_PRINSIPAL', f'{p}|{r}', t) for r in PRIN)
    x = sum(h('L2.E1.' + i, p, t) for i in ('SUSUT_RP', 'RUSAK_RETUR', 'AFKIR', 'BEBAN_GARANSI')) + h('L2.E1.PENYISIHAN_SALDO', p, t) - lalu + tolak
    j = h('L2.E1.VOL_JUAL_P', p, t)
    ok += cocok(x / j if j else F(0), h('L3.OPS36.KEBOCORAN_UNIT', p, t))
cek('(b) O.3 kebocoran per unit', ok, len(SEL))
# (c) kontrol TB
J = {r['kunci']: r['jenis'] for r in baca(D + 'AKUN-TB.csv')}
TB = {(r['akun'], r['periode']): F(r['nilai']) for r in baca(B + 'tb_akhir.csv')}
kum = F(0); ok = 0
for t in PER:
    kum += h('L1.15.LABA_BERSIH', '', t)
    ner = sum(v for (a, q), v in TB.items() if q == t and J[a] in ('aset', 'liabilitas', 'ekuitas'))
    lr = sum(v for (a, q), v in TB.items() if q == t and J[a] in ('pendapatan', 'beban'))
    ok += cocok(ner, F(0)) + cocok(lr, -kum + TB[('IDLE', t)])
    print(f'    {t}: akun neraca {float(ner):.6f}; akun laba rugi {float(lr):.3f} = -laba kumulatif {float(-kum):.3f} + IDLE {float(TB[("IDLE", t)]):.3f}')
cek('(c) kontrol TB', ok, 6)
# (d) mutasi
REG = {r['id']: r['rumus'] for f in ('registry-L1.csv', 'registry-L2-E1.csv', 'registry-L2-IF.csv', f'registry-L3-{K}.csv') for r in baca(D + 'paket/' + f)}
M = baca(D + 'tertutup/MUTASI.csv')
cek('(d) mutasi: potongan lama ada tepat satu kali', sum(REG[m['id']].count(m['lama']) == 1 and m['lama'] != m['baru'] for m in M), len(M))
for m in M:
    if REG[m['id']].count(m['lama']) != 1: print('    ', REG[m['id']].count(m['lama']), 'kali:', m['nama'])
# (e) rakitan
pr = D + 'tertutup/bangun_kebijakan.py'
if os.path.exists(pr):
    with tempfile.TemporaryDirectory() as d:
        subprocess.run([sys.executable, '-I', pr, d + '/k.md'], check=True, stdout=subprocess.DEVNULL)
        cek('(e) rakitan sama dengan KEBIJAKAN.md', int(open(d + '/k.md', 'rb').read() == open(D + 'KEBIJAKAN.md', 'rb').read()), 1)
print('HASIL:', 'semua cocok' if not gagal else f'{gagal} masalah')
raise SystemExit(bool(gagal))
