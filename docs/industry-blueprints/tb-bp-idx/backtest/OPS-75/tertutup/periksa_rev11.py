"""Pemeriksaan revisi 11 OPS-75. Mesin tidak dijalankan; hanya membaca keluaran sebelum (/tmp/dasar11) dan sesudah (/tmp/s7/f) revisi.
(a) sel yang berubah hanya yang didaftar; (b) nilai sesudahnya cocok dengan hitung_tangan.py; (c) hubungan kontrol TB di bagian O.2."""
import csv, sys
sys.path.insert(0, '/home/claude/backtest/OPS-75/tertutup')
import hitung_tangan as h
K = 'OPS-75'; D = f'/home/claude/backtest/{K}/'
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
R = h.hitung(); TB = h.tb(R)
ub = sorted(k for k in H0.keys() & H1.keys() if beda(H0[k], H1[k]))
cek(f'hasil.csv: tidak ada sel hilang atau baru ({len(H0)} lama, {len(H1)} baru)', H0.keys() == H1.keys())
cek(f'hasil.csv: {len(ub)} sel berubah, semuanya Maret', all(k[2] == '2027-03' for k in ub))
tangan = {(i, '|'.join(sorted(ix.split('|'))), t): x for (i, ix), d in R.items() for t, x in d.items()}
for k in ub:
    kk = (k[0], '|'.join(sorted(k[1].split('|'))), k[2]); x = tangan.get(kk)
    print('   ', k, H0[k][:18], 'menjadi', H1[k][:18], '| tangan', 'tidak dihitung' if x is None else ('cocok' if h.sama(H1[k], x) else 'BEDA'))
cek('sel berubah yang dihitung tangan cocok', all(h.sama(H1[k], tangan[(k[0], '|'.join(sorted(k[1].split('|'))), k[2])]) for k in ub if (k[0], '|'.join(sorted(k[1].split('|'))), k[2]) in tangan))
ut = sorted(k for k in T1 if k not in T0 or beda(T0[k], T1[k]))
cek('tb_akhir.csv: akun yang berubah atau baru = ' + ', '.join(sorted({a for a, _ in ut})),
    {a for a, _ in ut} == {'HPP', 'KAPITALISASI_BUNGA', 'K17_UTANG_KONTRAKTOR', 'UTANG_BANK'} and not T0.keys() - T1.keys())
cek(f'{len(ut)} sel TB itu cocok dengan hitung tangan', all(h.sama(T1[k], TB[k]) for k in ut))
J = {r['id'] if 'id' in r else list(r.values())[0]: list(r.values())[3] for r in csv.DictReader(open(D + 'AKUN-TB.csv', encoding='utf-8'))}
laba = 0
for t in h.T:
    laba += f(H1[('L1.15.LABA_BERSIH', '', t)])
    lr = sum(f(x) for (a, p), x in T1.items() if p == t and J[a] in ('pendapatan', 'beban')); ner = sum(f(x) for (a, p), x in T1.items() if p == t and J[a] in ('aset', 'liabilitas', 'ekuitas'))
    cek(f'{t}: akun neraca {ner:.3f}; akun laba rugi + laba kumulatif = {lr + laba:.3f} = IDLE {f(T1[("IDLE", t)]):.3f}', abs(ner) < 1 and abs(lr + laba - f(T1[('IDLE', t)])) < 1)
print('PERIKSA', 'GAGAL' if gagal else 'LULUS')
