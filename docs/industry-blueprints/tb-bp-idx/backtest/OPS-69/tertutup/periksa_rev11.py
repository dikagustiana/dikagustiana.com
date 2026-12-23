"""Pemeriksaan revisi 11 OPS-69 (jenis: kalimat). Mesin tidak dijalankan: hanya membaca keluaran sebelum revisi (/tmp/dasar11/OPS-69),
sesudah revisi (/tmp/s7/f/OPS-69), registry, masukan, KEBIJAKAN.md, dan MUTASI.csv. Berhenti (assert) bila ada yang meleset.
Pemakaian: python3 periksa_rev11.py"""
import csv, os, sys
from fractions import Fraction as F
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/claude/mesin')
import rumus
K = 'OPS-69'; D = f'/home/claude/backtest/{K}/'; LAMA = f'/tmp/dasar11/{K}/'; BARU = f'/tmp/s7/f/{K}/'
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
# (b) akun baru dan utang kontraktor menurut K-24, K-25c, dan O.3; semua bahannya kosong di masukan
REKLAS = ['IDLE']
assert baru == {('AKUN:' + a, '', p) for a in ('HPP', 'KAPITALISASI_BUNGA') for p in BLN}, sorted(baru)[:5]
assert not terisi({'L2.E5.RESEP_UNIT', 'L2.E5.RESEP_LAYANAN', 'L2.E5.TARIF_KAPITAL', 'L2.E5.BIAYA_KONSTRUKSI', 'L2.E5.HARI_BAYAR_KONTRAKTOR'})
saldo = {(r['id'], r['indeks']): F(r['nilai'] or '0') for r in baca(D + 'masukan/saldo_awal.csv')}
assert not any(x for (i, _), x in saldo.items() if i == 'L2.E5.UTANG_KONTRAKTOR')
def jumlah(ids, p): return sum((F(x) for k, x in B.items() if k[0] in ids and k[2] == p), F(0))
hpp = bunga = utang = F(0)
for p in BLN:
    # HPP = pemakaian x harga rata-rata, kumulatif; harga rata-rata dibaca per bahan, pemakaian per tipe atau lini x bahan
    for k, x in B.items():
        if k[0] in ('L2.E5.PAKAI_UNIT', 'L2.E5.PAKAI_LAYANAN') and k[2] == p:
            m = [q for q in k[1].split('|') if q.startswith('m=')][0]
            hpp += F(x) * v('L2.E5.HARGA_RATA', m, p)
    bunga -= jumlah({'L2.E5.BUNGA_KAPITAL'}, p)
    tagihan = F(0)  # biaya konstruksi kosong
    utang = min(utang + tagihan, tagihan * 0 / HARI[p])
    assert hpp == F(B[('AKUN:HPP', '', p)]) == 0 and bunga == F(B[('AKUN:KAPITALISASI_BUNGA', '', p)]) == 0, p
    assert utang == jumlah({'L2.E5.UTANG_KONTRAKTOR'}, p) == 0, p
assert any(k[0] == 'L2.E5.PAKAI_UNIT' for k in B) and any(k[0] == 'L2.E5.UTANG_KONTRAKTOR' for k in B)
t = open(D + 'KEBIJAKAN.md', encoding='utf-8').read()
assert '| `HPP` |' in t and '| `KAPITALISASI_BUNGA` |' in t
print('(b) HPP, KAPITALISASI_BUNGA, dan utang kontraktor: 9 dari 9 cocok, semuanya nol karena isian bahan, tingkat kapitalisasi, dan biaya konstruksi kosong')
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
sentuh = [r['nama'] for r in mut if r['id'] in ('L2.E5.UTANG_KONTRAKTOR', 'L2.E5.BIAYA_BAHAN_T', 'L2.E5.BIAYA_BAHAN_Q', 'L2.E5.BUNGA_KAPITAL')]
print('    mutasi atas rumus yang direvisi:', sentuh or 'tidak ada (nilainya nol, jadi merusaknya tidak mengubah angka)')
print('SEMUA PEMERIKSAAN LULUS')
