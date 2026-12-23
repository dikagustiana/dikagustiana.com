"""Pemeriksaan revisi 10 OPS-69: tidak ada angka lama yang berubah. Mesin tidak dijalankan; hanya membaca keluaran sebelum revisi
(/tmp/dasar10/OPS-69), sesudah revisi (/tmp/s7/f/OPS-69), registry, masukan, KEBIJAKAN.md, dan MUTASI.csv. Berhenti (assert) bila ada yang meleset.
Pemakaian: python3 periksa_rev10.py"""
import csv, os, sys
from fractions import Fraction as F
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/claude/mesin')
import rumus
K = 'OPS-69'; D = f'/home/claude/backtest/{K}/'; LAMA = f'/tmp/dasar10/{K}/'; BARU = f'/tmp/s7/f/{K}/'
BLN = ['2027-01', '2027-02', '2027-03']; BARIS = 'L2.E10.KAPITAL_PENGURANG'; AKUN = 'KAPITALISASI_BIAYA'
def baca(p): return list(csv.DictReader(open(p, encoding='utf-8')))
def muat(d):
    h = {}
    for r in baca(d + 'hasil.csv'): h[(r['id'], r['indeks'], r['periode'])] = r['nilai']
    for r in baca(d + 'tb_akhir.csv'): h[('AKUN:' + r['akun'], '', r['periode'])] = r['nilai']
    return h
A, B = muat(LAMA), muat(BARU)
# 1. semua sel lama masih ada dan sama persis (teks angkanya, jadi tanpa toleransi)
hilang = [k for k in A if k not in B]; beda = [k for k in A if k in B and A[k] != B[k]]
assert not hilang and not beda, (hilang[:5], beda[:5])
# 2. sel baru hanya satu baris dan satu akun, tiga bulan, semuanya nol
baru = sorted(k for k in B if k not in A)
assert baru == sorted([(BARIS, '', p) for p in BLN] + [('AKUN:' + AKUN, '', p) for p in BLN]), baru
assert all(F(B[k]) == 0 for k in baru), [(k, B[k]) for k in baru]
def cacah(ids): return sum(1 for k in A if k[0] in ids)
lap = {r['id'] for r in baca(D + 'POS-LAPORAN.csv')}; rinci = {r['id'] for r in baca(D + 'POS-RINCI.csv')}
assert all(any(k[0] == i for k in B) for i in rinci), 'pos rinci tidak dihitung mesin'
print(f"sel lama sama: {len(A)} dari {len(A)} (pos laporan {cacah(lap)}, akun TB {sum(k[0].startswith('AKUN:') for k in A)}, pos rinci {cacah(rinci)}); sel baru bernilai nol: {len(baru)}")
# 3. menurut kebijakan (K-229b) kapitalisasi nol karena jam fase dan porsi kapitalisasi kosong di masukan
isi = [r for r in baca(D + 'masukan/isian.csv') if r['id'] in ('L2.E10.JAM_FASE', 'L2.E10.PORSI_KAPITAL') and r['nilai'].strip() not in ('', '0')]
assert not isi, isi
print('jam fase dan porsi kapitalisasi di masukan: kosong, jadi pengurang dan akun ' + AKUN + ' nol menurut K-229b')
# 4. akun baru ada di AKUN-TB.csv dan di KEBIJAKAN.md; tiap akun lain di AKUN-TB tidak diperiksa di sini
t = open(D + 'KEBIJAKAN.md', encoding='utf-8').read()
assert AKUN in {r[list(r)[0]] for r in baca(D + 'AKUN-TB.csv')} and AKUN in t
# 5. mutasi: potongan lama muncul tepat sekali di rumus sekarang, hasilnya terbaca parser, dan tidak ada yang menyentuh rumus yang direvisi
reg = {}
for f in sorted(os.listdir(D + 'paket')):
    if f.startswith('registry-'):
        for r in baca(D + 'paket/' + f): reg[r['id']] = r['rumus']
mut = baca(D + 'tertutup/MUTASI.csv')
for r in mut:
    ru = reg[r['id']]; assert ru.count(r['lama']) == 1, r
    br = ru.replace(r['lama'], r['baru']); assert br != ru; rumus.parse(br)
sentuh = [r['nama'] for r in mut if r['id'] in (BARIS, 'L2.E10.POOL_SDM_OPS')]
print(f"mutasi: {len(mut)} dari {len(mut)} terpasang tepat sekali; yang menyentuh rumus yang direvisi: {sentuh or 'tidak ada'}")
print('SEMUA PEMERIKSAAN LULUS')
