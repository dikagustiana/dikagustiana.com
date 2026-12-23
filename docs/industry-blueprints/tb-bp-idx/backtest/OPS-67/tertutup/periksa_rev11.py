"""Pemeriksaan revisi 11 OPS-67 (jenis: kalimat). Mesin tidak dijalankan: hanya membaca keluaran sebelum revisi (/tmp/dasar11/OPS-67),
sesudah revisi (/tmp/s7/f/OPS-67), registry, masukan, KEBIJAKAN.md, dan MUTASI.csv. Berhenti (assert) bila ada yang meleset.
Pemakaian: python3 periksa_rev11.py"""
import csv, os, sys
from fractions import Fraction as F
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/claude/mesin')
import rumus
K = 'OPS-67'; D = f'/home/claude/backtest/{K}/'; LAMA = f'/tmp/dasar11/{K}/'; BARU = f'/tmp/s7/f/{K}/'
BLN = ['2027-01', '2027-02', '2027-03']; HARI = {'2027-01': 31, '2027-02': 28, '2027-03': 31}; BATAS = F(1, 10**6)
def baca(p): return list(csv.DictReader(open(p, encoding='utf-8')))
def angka(x):
    try: return F(x)
    except ValueError: return None
def muat(d):
    h = {}
    for r in baca(d + 'hasil.csv'): h[(r['id'], r['indeks'], r['periode'])] = r['nilai']
    for r in baca(d + 'tb_akhir.csv'): h[('AKUN:' + r['akun'], '', r['periode'])] = r['nilai']
    return h
def sama(a, b):
    x, y = angka(a), angka(b)
    return a == b if x is None or y is None else abs(x - y) <= BATAS
A, B = muat(LAMA), muat(BARU)
def v(i, idx, p): return F(B[(i, idx, p)])
# (a) sel lama tetap; sel baru hanya yang didaftar
beda = [k for k in A if k not in B or not sama(A[k], B[k])]
assert not beda, beda[:5]
baru = {k for k in B if k not in A}
def cacah(ids): return sum(k[0] in ids for k in A)
lap = {r['id'] for r in baca(D + 'POS-LAPORAN.csv')}; rinci = {r['id'] for r in baca(D + 'POS-RINCI.csv')}
assert rinci <= {k[0] for k in B}, 'pos rinci tidak dihitung mesin'
print(f"(a) sel lama sama: {len(A)} dari {len(A)} (pos laporan {cacah(lap)}, akun TB {sum(k[0].startswith('AKUN:') for k in A)}, pos rinci {cacah(rinci)})")
isian = baca(D + 'masukan/isian.csv')
def isi(i, idx, p):  # isian per bulan mengalahkan isian semua bulan; kosong = nol
    c = {r['periode']: r['nilai'] for r in isian if r['id'] == i and r['indeks'] == idx}
    return F(c.get(p, c.get('*', '0')) or '0')
def terisi(ids): return [r for r in isian if r['id'] in ids and r['nilai'].strip() not in ('', '0')]
# (b) uang muka dihitung dari kalimat K-26: NTB kanal PRINSIPAL x (1 - porsi kredit), bulan berikut, x hari muka / hari kalender bulan itu
REKLAS = ['IDLE']
KANAL = sorted({k[1] for k in B if k[0] == 'L2.E12.UM_PELANGGAN'})
PERAN = {r['indeks']: r['nilai'] for r in isian if r['id'] in ('L2.E12.PERAN', 'L3.OPS67.PERAN_KANAL')}
def porsi(c, p): return isi('L2.E12.PORSI_KREDIT', c, p) or isi('L3.OPS67.PORSI_KREDIT_KORPORAT', c, p)
def hari_muka(c, p): return isi('L3.OPS67.HARI_MUKA_BAYAR', c, p)
def dasar(c, p): return v('L2.E12.GTV', c, p) * (1 - porsi(c, p)) if PERAN[c] == 'PRINSIPAL' else F(0)
assert baru == {('L2.E12.GTV_P_TUNAI', c, p) for c in KANAL for p in BLN}, sorted(baru)[:5]
assert set(PERAN) == set(KANAL), PERAN
n = 0; ubah = []
for i, p in enumerate(BLN):
    b = BLN[min(i + 1, 2)]; jml = F(0)
    for c in KANAL:
        um = dasar(c, b) * hari_muka(c, p) / HARI[p]; jml += um
        assert abs(dasar(c, p) - v('L2.E12.GTV_P_TUNAI', c, p)) <= BATAS, (c, p)
        assert abs(um - v('L2.E12.UM_PELANGGAN', c, p)) <= BATAS, (c, p, float(um))
        n += 2; ubah.append(dasar(c, p) * hari_muka(c, p) / HARI[p] - um)
    assert abs(-jml - F(B[('AKUN:K16_UM_PELANGGAN', '', p)])) <= BATAS, p
    n += 1
print(f'(b) dasar uang muka, uang muka per kanal, dan akun K16_UM_PELANGGAN: {n} dari {n} cocok; porsi kredit kanal PRINSIPAL:',
      {c: float(porsi(c, BLN[0])) for c in KANAL if PERAN[c] == 'PRINSIPAL'} or 'tidak ada kanal PRINSIPAL')
# (c) kontrol TB
jenis = {r['kunci']: r['jenis'] for r in baca(D + 'AKUN-TB.csv')}
tb = {(k[0][5:], k[2]): F(x) for k, x in B.items() if k[0].startswith('AKUN:')}
assert {a for a, _ in tb} <= set(jenis), {a for a, _ in tb} - set(jenis)
kum = F(0)
for p in BLN:
    kum += v('L1.15.LABA_BERSIH', '', p)
    ner = sum(x for (a, q), x in tb.items() if q == p and jenis[a] in ('aset', 'liabilitas', 'ekuitas'))
    lr = sum(x for (a, q), x in tb.items() if q == p and jenis[a] in ('pendapatan', 'beban'))
    ulang = sum(tb.get((a, p), F(0)) for a in REKLAS)
    assert abs(ner) <= BATAS, (p, float(ner))
    assert abs(lr - ulang + kum) <= BATAS, (p, float(lr), float(ulang), float(kum))
    print(f'(c) {p}: jumlah akun neraca nol; akun laba rugi + laba kumulatif = {float(ulang) / 1e6:.3f} jt = jumlah {", ".join(REKLAS)}')
# (d) mutasi: potongan lama tepat sekali di rumus sekarang dan hasilnya terbaca parser
reg = {}
for f in sorted(os.listdir(D + 'paket')):
    if f.startswith('registry-'):
        for r in baca(D + 'paket/' + f): reg[r['id']] = r['rumus']
mut = baca(D + 'tertutup/MUTASI.csv')
for r in mut:
    ru = reg[r['id']]; assert ru.count(r['lama']) == 1, r
    br = ru.replace(r['lama'], r['baru']); assert br != ru; rumus.parse(br)
print(f'(d) mutasi: {len(mut)} dari {len(mut)} terpasang tepat sekali')
# mutasi uang muka (baris 13) mengubah angka: uang muka dari dasar bulan itu lawan dasar bulan berikut
assert any(r['id'] == 'L2.E12.UM_PELANGGAN' for r in mut) and any(abs(x) > 1 for x in ubah)
print('    mutasi uang muka "bulan itu bukan bulan berikut": selisih terbesar', round(float(max(ubah, key=abs)) / 1e6, 3), 'jt')
print('SEMUA PEMERIKSAAN LULUS')
