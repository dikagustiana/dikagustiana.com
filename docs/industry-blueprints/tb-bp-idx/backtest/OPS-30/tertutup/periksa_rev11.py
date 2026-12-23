"""Revisi 11, paket OPS-30 (jenis kalimat): membuktikan sel keluaran mesin sama sebelum dan sesudah revisi (kecuali yang didaftar),
memeriksa kalimat K-27 dan hubungan kontrol TB, dan memeriksa mutasi terpasang.
Hanya membaca berkas; mesin hitung tidak dijalankan. Keluar dengan galat bila ada yang tidak cocok."""
import csv
from fractions import Fraction as F
K = 'OPS-30'; D = f'/home/claude/backtest/{K}/'
A, B = f'/tmp/dasar11/{K}/', f'/tmp/s7/f/{K}/'
BOLEH_BEDA = ('L3.OPS30.PENJUALAN_HILANG',)   # id memo yang memang berubah nilainya
BATAS = F(1, 10**6)
gagal = 0


def baca(p, kunci):
    d = {}
    for r in csv.DictReader(open(p, encoding='utf-8')):
        k = tuple(r[x] for x in kunci); assert k not in d, k
        d[k] = r['nilai']
    return d


def lapor(nama, n, salah):
    global gagal
    gagal += len(salah)
    print(f'{nama}: {n - len(salah)} dari {n} cocok', salah[:3])


def sama(x, y):
    if x == y: return True
    try: return abs(F(x) - F(y)) <= BATAS
    except (TypeError, ValueError): return False


# (a) semua sel lama tetap
for f, kunci in (('hasil.csv', ('id', 'indeks', 'periode')), ('tb_akhir.csv', ('akun', 'periode'))):
    a, b = baca(A + f, kunci), baca(B + f, kunci)
    beda = [k for k in sorted(a.keys() | b.keys()) if not sama(a.get(k), b.get(k))]
    lapor(f'{f} sebelum lawan sesudah, di luar yang didaftar', len(a.keys() | b.keys()), [k for k in beda if k[0] not in BOLEH_BEDA])
    print('  berubah menurut daftar:', len([k for k in beda if k[0] in BOLEH_BEDA]), 'sel')
H, TB = baca(B + 'hasil.csv', ('id', 'indeks', 'periode')), baca(B + 'tb_akhir.csv', ('akun', 'periode'))
PER = sorted({q for _, q in TB})


def h(i, ix, t): return F(H.get((i, ix, t)) or 0)


# biaya proses sendiri per unit kosong atau nol
isi = [r for r in csv.DictReader(open(D + 'masukan/isian.csv', encoding='utf-8')) if r['id'] == 'L2.E1.BIAYA_PROSES_UNIT' and F(r['nilai'] or 0)]
lapor('biaya proses per unit nol di masukan', 1, isi)
# K-27: klaim saat terima = unit diklaim x (harga perolehan - biaya proses sendiri)
sel = [k for k in H if k[0] == 'L2.E1.KLAIM_TERIMA_RP']; assert sel
lapor('K-27 klaim saat terima', len(sel), [k for k in sel if abs(h('L2.E1.UNIT_KLAIM_TERIMA', k[1], k[2]) * (h('L2.E1.HARGA_BELI', k[1], k[2]) - h('L2.E1.BIAYA_PROSES_UNIT', k[1], k[2])) - F(H[k])) > BATAS])
if BOLEH_BEDA:   # O.3: penjualan hilang lapis khusus = jumlah atas produk, sekali saja
    i = BOLEH_BEDA[0]
    lapor('O.3 penjualan hilang', len(PER), [t for t in PER if abs(sum(F(x) for (j, _, q), x in H.items() if j == 'L2.E1.PDPT_HILANG' and q == t) - h(i, '', t)) > BATAS])
# O.2: hubungan kontrol TB
JENIS = {r['kunci']: r['jenis'] for r in csv.DictReader(open(D + 'AKUN-TB.csv', encoding='utf-8'))}
tak = sorted({a for a, _ in TB} - JENIS.keys()); lapor('akun TB dikenal', len({a for a, _ in TB}), tak)
NERACA = ('aset', 'liabilitas', 'ekuitas'); print('jenis akun:', sorted(set(JENIS.values())))
kum = F(0)
for t in PER:
    ner = sum(F(x) for (a, q), x in TB.items() if q == t and JENIS[a] in NERACA)
    lr = sum(F(x) for (a, q), x in TB.items() if q == t and JENIS[a] not in NERACA)
    kum += h('L1.15.LABA_BERSIH', '', t); idle = F(TB[('IDLE', t)])
    print(f'{t}: akun neraca {float(ner):.6f}; akun laba rugi {float(lr):.3f}; laba kumulatif {float(kum):.3f}; IDLE {float(idle):.3f}')
    lapor('  kontrol TB', 2, [n for n, v in (('neraca', ner), ('laba rugi', lr + kum - idle)) if abs(v) > F(1, 1000)])
# mutasi terpasang tepat satu kali
REG = {}
for f in ('registry-L1.csv', 'registry-L2-E1.csv', 'registry-L2-IF.csv', f'registry-L3-{K}.csv'):
    for r in csv.DictReader(open(D + 'paket/' + f, encoding='utf-8')): REG[r['id']] = r['rumus']
M = list(csv.DictReader(open(D + 'tertutup/MUTASI.csv', encoding='utf-8')))
lapor('mutasi terpasang tepat satu kali', len(M), [m['nama'] for m in M if REG[m['id']].count(m['lama']) != 1 or m['lama'] == m['baru']])
mati = [r['id'] for r in csv.DictReader(open(D + 'POS-RINCI.csv', encoding='utf-8')) if not any(k[0] == r['id'] for k in H)]
lapor('pos rinci hidup', sum(1 for _ in open(D + 'POS-RINCI.csv', encoding='utf-8')) - 1, mati)
print('HASIL:', 'semua cocok' if not gagal else f'{gagal} masalah')
raise SystemExit(bool(gagal))
