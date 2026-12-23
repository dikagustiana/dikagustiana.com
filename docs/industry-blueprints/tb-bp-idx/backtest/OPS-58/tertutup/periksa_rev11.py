"""Pemeriksaan revisi 11 OPS-58 (jenis tb). Mesin tidak dijalankan; hanya membaca keluaran sebelum (/tmp/dasar11) dan sesudah revisi (/tmp/s7/f),
masukan, registry, KEBIJAKAN.md, dan MUTASI.csv. Berhenti (assert) bila ada yang meleset. Pemakaian: python3 periksa_rev11.py"""
import csv, os, sys
from fractions import Fraction as F
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/claude/mesin')
import rumus
K = 'OPS-58'; D = f'/home/claude/backtest/{K}/'; LAMA = f'/tmp/dasar11/{K}/'; BARU = f'/tmp/s7/f/{K}/'
def baca(p): return list(csv.DictReader(open(p, encoding='utf-8')))
PER = baca(D + 'masukan/periode.csv'); T = [r['periode'] for r in PER]; HARI = {r['periode']: int(r['hari_kalender']) for r in PER}
def angka(x):
    try: return F(x)
    except (ValueError, ZeroDivisionError): return x
def kunci(ix): return '|'.join(sorted(y for y in ix.split('|') if y))
def muat(d):
    h = {}
    for r in baca(d + 'hasil.csv'): h[(r['id'], kunci(r['indeks']), r['periode'])] = angka(r['nilai'])
    for r in baca(d + 'tb_akhir.csv'): h[('AKUN:' + r['akun'], '', r['periode'])] = angka(r['nilai'])
    return h
A, H = muat(LAMA), muat(BARU)
def beda(a, b): return abs(a - b) > F(1, 10**6) if isinstance(a, F) and isinstance(b, F) else a != b

# (a) semua sel lama sama; sel baru hanya akun HPP dan KAPITALISASI_BUNGA
assert not [k for k in A if k not in H or beda(A[k], H[k])]
baru = sorted(k for k in H if k not in A)
assert baru == sorted((f'AKUN:{a}', '', t) for a in ('HPP', 'KAPITALISASI_BUNGA') for t in T), baru
print(f"(a) sel lama sama: {len(A)} dari {len(A)} (akun TB {sum(k[0].startswith('AKUN:') for k in A)}); sel baru {len(baru)}: HPP dan KAPITALISASI_BUNGA")

# (b) akun HPP menurut kalimat K-24, K-26, K-27: hanya volume terjual dan volume layanan yang diambil dari mesin
ISI = {}
for r in baca(D + 'masukan/isian.csv'): ISI.setdefault((r['id'], kunci(r['indeks'])), {})[r['periode']] = r['nilai']
def v(i, ix, t):
    d = ISI.get((i, kunci(ix)), {}); x = d.get(t, d.get('*', '')); return F(x) if x else F(0)
SA = {(r['id'], kunci(r['indeks'])): F(r['nilai']) for r in baca(D + 'masukan/saldo_awal.csv')}
ANG = {}
for r in baca(D + 'masukan/anggota.csv'):
    if r['lingkup'] == 'E5': ANG.setdefault(r['dimensi'], []).append(r['anggota'])
def jual(i, dim, a, t): return sum(x for (j, ix, p), x in H.items() if j == i and p == t and f'{dim}={a}' in ix.split('|'))
def resep(x, m, t): return v('L3.OPS58.PAKAI_BAHAN_HARI_RIG', f't={x}|m={m}', t)
def resep_q(q, m, t): return v('L3.OPS58.PAKAI_BAHAN_LAYANAN', f'q={q}|m={m}', t)
def dio(m, t): return v('L3.OPS58.HARI_STOK_BAHAN', f'm={m}', t)
def harga(m, t): return v('L3.OPS58.HARGA_BAHAN_RP', f'm={m}', t) + v('L3.OPS58.HARGA_BAHAN_USD', f'm={m}', t) * v('L1.1.KURS', '', t)
kum = F(0); stok = {m: SA.get(('L2.E5.STOK_UNIT', f'm={m}'), F(0)) for m in ANG['m']}; saldo = {m: SA.get(('L2.E5.SALDO_BAHAN', f'm={m}'), F(0)) for m in ANG['m']}
awal = sum(saldo.values()); kbeli = F(0); n = 0
pakai = {(m, t): sum(jual('L2.E5.TERJUAL', 't', x, t) * resep(x, m, t) for x in ANG['t']) + sum(jual('L2.E5.VOL_LAYANAN', 'q', q, t) * resep_q(q, m, t) for q in ANG['q']) for m in ANG['m'] for t in T}
for i, t in enumerate(T):
    lanjut = T[min(i + 1, len(T) - 1)]
    for m in ANG['m']:
        beli = max(F(0), pakai[(m, t)] + pakai[(m, lanjut)] * dio(m, t) / HARI[t] - stok[m]); rp = beli * harga(m, t)
        rata = (saldo[m] + rp) / (stok[m] + beli) if stok[m] + beli else F(0); biaya = pakai[(m, t)] * rata
        stok[m] += beli - pakai[(m, t)]; saldo[m] += rp - biaya; kum += biaya; kbeli += rp
    assert not beda(kum, H[('AKUN:HPP', '', t)]), (t, float(kum), float(H[('AKUN:HPP', '', t)])); n += 1
    assert not beda(kum, awal + kbeli - sum(x for (j, ix, p), x in H.items() if j == 'L2.E5.SALDO_BAHAN' and p == t)); n += 1      # beli - kenaikan saldo
    assert H[('AKUN:KAPITALISASI_BUNGA', '', t)] == 0; n += 1
    print(f'(b) {t} HPP {float(kum) / 1e6:,.3f} juta = mesin')
kosong = [r['id'] for r in baca(D + 'masukan/isian.csv') if r['id'].split('.')[-1] in ('BIAYA_KONSTRUKSI', 'TARIF_KAPITAL') and r['nilai'].strip() not in ('', '0')]
assert not kosong; print(f'(b) {n} dari {n} pemeriksaan akun cocok; biaya konstruksi dan tingkat kapitalisasi kosong di masukan')

# (c) hubungan kontrol TB
JENIS = {r['kunci']: r['jenis'] for r in baca(D + 'AKUN-TB.csv')}
laba = F(0)
for t in T:
    laba += H[('L1.15.LABA_BERSIH', '', t)]
    tb = {k[0][5:]: x for k, x in H.items() if k[0].startswith('AKUN:') and k[2] == t}
    ner = sum(x for a, x in tb.items() if JENIS[a] in ('aset', 'liabilitas', 'ekuitas')); lr = sum(x for a, x in tb.items() if JENIS[a] in ('beban', 'pendapatan'))
    assert not [a for a in tb if JENIS[a] not in ('aset', 'liabilitas', 'ekuitas', 'beban', 'pendapatan') and tb[a]]
    assert not beda(ner, F(0)) and not beda(lr + laba, tb['IDLE']), (t, float(ner), float(lr + laba), float(tb['IDLE']))
    print(f"(c) {t} akun neraca {float(ner):.6f}; akun laba rugi + laba kumulatif = {float(lr + laba) / 1e6:,.3f} juta = saldo IDLE")

# (d) dokumen dan mutasi
t_ = open(D + 'KEBIJAKAN.md', encoding='utf-8').read()
assert 'KAPITALISASI_BUNGA' in t_ and 'yang lebih kecil antara (a) saldo akhir bulan lalu + biaya konstruksi' in t_
assert not [x for x in ('tidak punya akun laba rugi', 'tidak muncul di TB', 'tanpa akun beban lawan', 'tidak sama dengan laba') if x in t_]
reg = {}
for f in os.listdir(D + 'paket'):
    if f.startswith('registry-'):
        for r in baca(D + 'paket/' + f): reg[r['id']] = r['rumus']
mut = baca(D + 'tertutup/MUTASI.csv')
for r in mut:
    ru = reg[r['id']]; assert ru.count(r['lama']) == 1, r
    rumus.parse(ru.replace(r['lama'], r['baru']))
print(f'(d) mutasi: {len(mut)} dari {len(mut)} terpasang tepat sekali'); print('SEMUA PEMERIKSAAN LULUS')
