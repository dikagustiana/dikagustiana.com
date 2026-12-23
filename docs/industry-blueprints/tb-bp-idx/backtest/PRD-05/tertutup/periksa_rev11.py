"""Pemeriksaan revisi 11 untuk PRD-05 (paket jenis tb). Hanya membaca keluaran mesin; mesin tidak dijalankan.
(a) semua sel lama sama; (b) akun TB dihitung menurut kalimat KEBIJAKAN bagian O; (c) hubungan kontrol; (d) mutasi terpasang.
Pakai: python3 -I periksa_rev11.py"""
import csv
from collections import defaultdict
K = 'PRD-05'; D = f'/home/claude/backtest/{K}/'
LAMA, BARU = f'/tmp/dasar11/{K}/', f'/tmp/s7/f/{K}/'
PER = ['2027-01', '2027-02', '2027-03']; BATAS = 1e-6
KECUALI = set()          # sel lama yang boleh berubah: tidak ada
BARIS_BARU = {'L2.E3.BIAYA_KONVERSI', 'L2.E3.BAYAR_HAK_BAHAN', 'L2.E3.PAKAI_HAK_BAHAN', 'L2.E3.HANGUS_HAK_BAHAN', 'L2.E3.SALDO_HAK_BAHAN'}
AKUN_BARU = {'BIAYA_DISERAP', 'K3_HAK_BAHAN', 'K3_BEBAN_HAK_BAHAN'}


def baca(f, kunci):
    d = {}
    for r in csv.DictReader(open(f, encoding='utf-8')):
        k = tuple(r[x] for x in kunci); assert k not in d, k
        d[k] = r['nilai']
    return d


def sama(a, b):
    if a == b: return True
    try: return abs(float(a) - float(b)) <= BATAS
    except ValueError: return False


gagal = 0
def lapor(nama, ok, n):
    global gagal
    gagal += n - ok
    print(f'{nama}: {ok} cocok dari {n}')


# (a)
for f, kunci, baru_boleh in [('hasil.csv', ('id', 'indeks', 'periode'), BARIS_BARU), ('tb_akhir.csv', ('akun', 'periode'), AKUN_BARU)]:
    a, b = baca(LAMA + f, kunci), baca(BARU + f, kunci)
    beda = [k for k in a if k not in KECUALI and (k not in b or not sama(a[k], b[k]))]
    lapor('(a) sel lama ' + f, len(a) - len(beda), len(a))
    if beda: print('   beda:', beda[:10])
    asing = {k[0] for k in b if k not in a}
    assert asing == baru_boleh, asing ^ baru_boleh
h = baca(BARU + 'hasil.csv', ('id', 'indeks', 'periode')); tb = baca(BARU + 'tb_akhir.csv', ('akun', 'periode'))
J = defaultdict(float)   # jumlah atas semua indeks
for (i, x, t), v in h.items():
    try: J[i, t] += float(v or 0)
    except ValueError: pass
def sdm(k, t): return float(h['L1.9.BIAYA_SDM', 'k=' + k, t])

# (b) kumulatif sejak Januari, menurut kalimat kebijakan
kum = defaultdict(float); n = ok = 0
for t in PER:
    konversi = J['L2.E3.UPAH_PRODUK', t] + J['L2.E3.ENERGI', t] + J['L2.E3.OVH_PRODUK', t]
    silang = sdm('LANGSUNG', t) + J['L2.E3.POOL_NILAI', t] + J['L2.E3.POOL_GERAK_TOTAL', t] + J['L2.E3.ENERGI', t] - J['L2.E3.IDLE', t]
    kum['BIAYA_DISERAP'] -= konversi; kum['silang'] -= silang
    kum['HPP'] += J['L2.E3.HPP', t]; kum['IDLE'] += J['L2.E3.IDLE', t]
    kum['laba'] += J['L1.15.LABA_BERSIH', t]
    for akun, nilai in [('BIAYA_DISERAP', kum['BIAYA_DISERAP']), ('BIAYA_DISERAP', kum['silang']), ('HPP', kum['HPP']), ('IDLE', kum['IDLE']),
                        ('K3_HAK_BAHAN', 0.0), ('K3_BEBAN_HAK_BAHAN', 0.0)]:
        n += 1; ok += abs(float(tb[akun, t]) - nilai) <= 1e-3
    print(f"   {t} BIAYA_DISERAP hitung {kum['BIAYA_DISERAP']:.2f} | TB {float(tb['BIAYA_DISERAP', t]):.2f}")
lapor('(b) akun TB menurut kebijakan', ok, n)

# (c)
jenis = {r['kunci']: r['jenis'] for r in csv.DictReader(open(D + 'AKUN-TB.csv', encoding='utf-8'))}
n = ok = 0; laba = idle = 0.0
for t in PER:
    laba += J['L1.15.LABA_BERSIH', t]
    akun = {a: float(v or 0) for (a, p), v in tb.items() if p == t}
    ner = sum(v for a, v in akun.items() if jenis[a] in ('aset', 'liabilitas', 'ekuitas'))
    lr = sum(v for a, v in akun.items() if jenis[a] in ('beban', 'pendapatan'))
    memo = sum(abs(v) for a, v in akun.items() if jenis[a] == 'memo')
    n += 3; ok += (abs(ner) <= 1e-3) + (abs(lr + laba - akun['IDLE']) <= 1e-3) + (memo == 0)
    print(f"   {t} jumlah neraca {ner:.4f} | laba rugi + laba kumulatif {lr + laba:.2f} | IDLE {akun['IDLE']:.2f}")
lapor('(c) hubungan kontrol', ok, n)

# (d)
reg = {}
for f in ['registry-L1.csv', 'registry-L2-E3.csv', 'registry-L2-IF.csv', f'registry-L3-{K}.csv']:
    for r in csv.DictReader(open(D + 'paket/' + f, encoding='utf-8')): reg[r['id']] = r['rumus']
mut = list(csv.DictReader(open(D + 'tertutup/MUTASI.csv', encoding='utf-8')))
buruk = [r['nama'] for r in mut if reg[r['id']].count(r['lama']) != 1 or r['lama'] == r['baru']]
lapor('(d) mutasi terpasang tepat satu kali', len(mut) - len(buruk), len(mut))
if buruk: print('   tidak cocok:', buruk)
rinci = [r['id'] for r in csv.DictReader(open(D + 'POS-RINCI.csv', encoding='utf-8'))]
hidup = {k[0] for k in h}
lapor('(d) id POS-RINCI hidup', sum(i in hidup for i in rinci), len(rinci))
print('GAGAL' if gagal else 'SEMUA COCOK')
