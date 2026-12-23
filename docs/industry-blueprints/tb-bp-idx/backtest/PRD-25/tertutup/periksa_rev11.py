"""Pemeriksaan revisi 11 (akun TB) paket PRD-25. Hanya membaca keluaran mesin dan berkas paket; mesin tidak dijalankan.
(a) sel lama sama sebelum dan sesudah revisi; (b) akun TB baru dihitung dari komponen menurut kalimat KEBIJAKAN;
(c) hubungan kontrol TB; (d) mutasi masih terpasang tepat satu kali."""
import csv
from decimal import Decimal as X, getcontext
getcontext().prec = 40
KODE = 'PRD-25'
D = f'/home/claude/backtest/{KODE}/'
LAMA, BARU = f'/tmp/dasar11/{KODE}/', f'/tmp/s7/f/{KODE}/'
BLN = ['2027-01', '2027-02', '2027-03']
BATAS = X('0.000001')
AKUN_BARU = {'BIAYA_DISERAP', 'KAPITALISASI_BIAYA'}
ID_BARU = {'L2.E2.BIAYA_KONVERSI', 'L2.E2.KAPITAL_SDM_TL', 'L2.E2.KAPITAL_STAF'}
galat = 0; n = 0

def baca(f, k): return {tuple(r[c] for c in k): r['nilai'] for r in csv.DictReader(open(f, encoding='utf-8'))}
def angka(s):
    try: return X(s)
    except Exception: return None
def cocok(nama, a, b, batas=BATAS):
    global galat, n
    n += 1
    if abs(a - b) > batas: galat += 1; print('BEDA', nama, a, b)

# (a)
for f, k in [('hasil.csv', ('id', 'indeks', 'periode')), ('tb_akhir.csv', ('akun', 'periode'))]:
    a, b = baca(LAMA + f, k), baca(BARU + f, k)
    hilang = set(a) - set(b); baru = {x[0] for x in set(b) - set(a)}
    beda = []
    for x in set(a) & set(b):
        p, q = angka(a[x]), angka(b[x])
        if (p is None or q is None) and a[x] != b[x] or p is not None and q is not None and abs(p - q) > BATAS: beda.append(x)
    boleh = AKUN_BARU if f.startswith('tb') else ID_BARU
    print(f, '| sel lama', len(a), '| hilang', len(hilang), '| beda', len(beda), '| id baru', sorted(baru))
    if hilang or beda or baru - boleh: galat += 1; print('GALAT (a)', sorted(hilang)[:5], beda[:5], baru - boleh)

H = baca(BARU + 'hasil.csv', ('id', 'indeks', 'periode'))
TB = {x: X(v or 0) for x, v in baca(BARU + 'tb_akhir.csv', ('akun', 'periode')).items()}
jenis = {r['kunci']: r['jenis'] for r in csv.DictReader(open(D + 'AKUN-TB.csv', encoding='utf-8'))}
awal = {(r['id'], r['indeks']): X(r['nilai']) for r in csv.DictReader(open(D + 'masukan/saldo_awal.csv', encoding='utf-8'))}
def jml(id_, b, indeks=None):
    v = [X(q or 0) for (i, d, p), q in H.items() if i == id_ and p == b and (indeks is None or d in indeks)]
    assert v, (id_, b, indeks)
    return sum(v, X(0))
kum = lambda f, k: sum((f(b) for b in BLN[:k + 1]), X(0))
OVH = ['OVH_LISTRIK', 'OVH_AIR', 'OVH_PEML_MESIN', 'OVH_PEML_BANG', 'OVH_RT_PABRIK', 'OVH_MUTU', 'OVH_ASURANSI_PABRIK']
SDM = ['GAJI_POKOK', 'UPAH_HARIAN', 'THR', 'BONUS', 'BPJS_KES', 'BPJS_JHT', 'BPJS_JKK', 'BPJS_JKM', 'BPJS_JP']
KAS = X('0.01')
tanpa_jenis = sorted({a for a, _ in TB} - set(jenis))
print('akun TB tanpa jenis di AKUN-TB.csv:', tanpa_jenis); galat += bool(tanpa_jenis)
for k, b in enumerate(BLN):
    # (b) definisi bagian O
    serap = kum(lambda q: jml('L2.E2.UPAH_PRODUK', q) + jml('L2.E2.ENERGI', q) + jml('L2.E2.OVH_PRODUK', q), k)
    cocok(f'BIAYA_DISERAP {b}', -serap, TB['BIAYA_DISERAP', b])
    cocok(f'KAPITALISASI_BIAYA {b}', X(0), TB['KAPITALISASI_BIAYA', b])
    cocok(f'HPP {b}', kum(lambda q: jml('L2.E2.HPP', q), k), TB['HPP', b])
    cocok(f'AFKIR {b}', kum(lambda q: jml('L2.E2.AFKIR', q), k), TB['AFKIR', b])
    cocok(f'IDLE {b}', kum(lambda q: jml('L2.E2.IDLE', q), k), TB['IDLE', b])
    cocok(f'ENERGI {b}', kum(lambda q: jml('L2.E2.ENERGI', q), k), TB['ENERGI', b])
    cocok(f'akun SDM {b}', kum(lambda q: jml('L1.9.BIAYA_SDM', q), k), sum(TB[a, b] for a in SDM))
    # (c) hubungan kontrol
    ner = sum(v for (a, p), v in TB.items() if p == b and jenis[a] in ('aset', 'liabilitas', 'ekuitas'))
    lr = sum(v for (a, p), v in TB.items() if p == b and jenis[a] in ('beban', 'pendapatan'))
    laba = kum(lambda q: jml('L1.15.LABA_BERSIH', q), k)
    cocok(f'jumlah akun neraca {b}', ner, X(0), KAS)
    cocok(f'jumlah akun laba rugi {b}', lr, -laba + TB['IDLE', b], KAS)
    pabrik = kum(lambda q: jml('L1.9.BIAYA_SDM', q, ['k=LANGSUNG', 'k=TIDAK_LANGSUNG', 'k=STAF_PABRIK'])
                 + jml('L1.11.PENY_TUJUAN', q, ['u=PABRIK']) + jml('L1.12.PENY_ROU_TUJUAN', q, ['u=PABRIK']), k)
    cocok(f'diserap dari akun menurut sifat {b}', pabrik + sum(TB[a, b] for a in OVH) + TB['ENERGI', b] - TB['IDLE', b], -TB['BIAYA_DISERAP', b], KAS)
    naik = sum(jml(i, b) - sum(v for (x, _), v in awal.items() if x == i) for i in ('L2.E2.SALDO_WIP', 'L2.E2.SALDO_JADI'))
    cocok(f'HPP + AFKIR dari bahan dan diserap {b}', kum(lambda q: jml('L2.E2.BIAYA_BAHAN', q), k) - TB['BIAYA_DISERAP', b] - naik, TB['HPP', b] + TB['AFKIR', b], KAS)
    print(b, 'BIAYA_DISERAP', round(TB['BIAYA_DISERAP', b]), '| sisa laba rugi', round(lr + laba), '= IDLE', round(TB['IDLE', b]))
# (d)
import glob
reg = {r['id']: r['rumus'] for f in glob.glob(D + 'paket/registry-*.csv') for r in csv.DictReader(open(f, encoding='utf-8'))}
mut = list(csv.DictReader(open(D + 'tertutup/MUTASI.csv', encoding='utf-8')))
buruk = [(r['nama'], reg.get(r['id'], '').count(r['lama'])) for r in mut if reg.get(r['id'], '').count(r['lama']) != 1]
print('mutasi', len(mut), '| tidak terpasang tepat satu kali:', buruk); galat += len(buruk)
rin = [r['id'] for r in csv.DictReader(open(D + 'POS-RINCI.csv', encoding='utf-8'))]
mati = [i for i in rin if i not in {x[0] for x in H}]
print('pos rinci', len(rin), '| mati:', mati); galat += len(mati)
print('pemeriksaan (b) dan (c):', n, '| galat seluruhnya:', galat)
