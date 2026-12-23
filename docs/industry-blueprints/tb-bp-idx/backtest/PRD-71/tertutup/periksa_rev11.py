"""Pemeriksaan revisi 11 penulis kebijakan PRD-71 (jenis tb). Hanya membaca keluaran mesin yang sudah ada; mesin tidak dijalankan.
(a) semua sel lama sama sebelum dan sesudah revisi; (b) akun TB yang baru dihitung dari kalimat kebijakan (O.2, K-34, K-29b);
(c) hubungan kontrol TB; (d) mutasi masih terpasang tepat satu kali."""
import csv
from decimal import Decimal, InvalidOperation, getcontext
getcontext().prec = 50
K = 'PRD-71'
D = '/home/claude/backtest/' + K + '/'
LAMA, BARU = '/tmp/dasar11/' + K + '/', '/tmp/s7/f/' + K + '/'
PORSI = 'L2.E2.PORSI_KAPITAL'          # id masukan porsi dikapitalisasi; None bila tidak ada kapitalisasi
HILANG = {'L3.PRD71.PORSI_INTERNAL_C'}        # baris yang sengaja dihapus (kosong di keluaran lama)
BARU_ID = {'L2.E2.BIAYA_KONVERSI', 'L2.E2.KAPITAL_SDM_TL', 'L2.E2.KAPITAL_STAF'}
BARU_AKUN = {'BIAYA_DISERAP', 'KAPITALISASI_BIAYA'}
BATAS = Decimal("0.000001")
gagal = 0
def lapor(nama, cocok, dari):
    global gagal
    gagal += cocok != dari
    print(f'{nama}: {cocok} cocok dari {dari}')
def baca(p, n):
    with open(p, encoding='utf-8') as f:
        return {tuple(r[:n]): r[n] for r in list(csv.reader(f))[1:]}
def sama(a, b):
    try: return abs(Decimal(a) - Decimal(b)) <= BATAS
    except InvalidOperation: return a == b

# (a)
for nama, n, boleh_hilang, boleh_baru in (('hasil.csv', 3, HILANG, BARU_ID), ('tb_akhir.csv', 2, set(), BARU_AKUN)):
    a, b = baca(LAMA + nama, n), baca(BARU + nama, n)
    hilang = [x for x in a if x not in b]
    assert {x[0] for x in hilang} == boleh_hilang and all(a[x] == '' for x in hilang), hilang[:3]
    assert {x[0] for x in b if x not in a} == boleh_baru
    lapor('(a) sel lama ' + nama, sum(sama(a[x], b[x]) for x in a if x in b), len(a) - len(hilang))

H, TB = baca(BARU + 'hasil.csv', 3), baca(BARU + 'tb_akhir.csv', 2)
PER = sorted({x[1] for x in TB})
def j(i, p, awalan=''):          # jumlah semua anggota satu baris di satu bulan
    v = [Decimal(z) for (a, d, q), z in H.items() if a == i and q == p and d.startswith(awalan) and z != '']
    assert v, (i, p, awalan)
    return sum(v)
def tb(a, p): return Decimal(TB[(a, p)])
jenis = {r['kunci']: r['jenis'] for r in csv.DictReader(open(D + 'AKUN-TB.csv', encoding='utf-8'))}

# (b) akun, kumulatif sejak Januari
kon = kap = laba = sifat = idle = Decimal(0)
ok = {'diserap': 0, 'kapital': 0, 'menurut sifat': 0, 'mutasi persediaan': 0, 'neraca': 0, 'laba rugi': 0}
sa = {}
for r in csv.DictReader(open(D + 'masukan/saldo_awal.csv', encoding='utf-8')):
    kol = list(r.values())
    if kol[0] in ('L2.E2.SALDO_WIP', 'L2.E2.SALDO_JADI'): sa[kol[0]] = sa.get(kol[0], Decimal(0)) + Decimal(kol[-1])
lalu = sa.get('L2.E2.SALDO_WIP', Decimal(0)) + sa.get('L2.E2.SALDO_JADI', Decimal(0))
for p in PER:
    konv = j('L2.E2.UPAH_PRODUK', p) + j('L2.E2.ENERGI', p) + j('L2.E2.OVH_PRODUK', p)
    kon += konv
    ok['diserap'] += sama(-kon, tb('BIAYA_DISERAP', p))
    bersama = j('L2.E2.PORSI_BERSAMA', p)
    tl = j('L1.9.BIAYA_SDM', p, 'k=TIDAK_LANGSUNG') + j('L1.9.BIAYA_SDM', p, 'k=STAF_PABRIK')
    kap_bulan = tl * bersama * (j(PORSI, p) if PORSI else Decimal(0))
    kap += kap_bulan
    ok['kapital'] += sama(-kap, tb('KAPITALISASI_BIAYA', p))
    # biaya pabrik menurut sifat dikurangi kapasitas menganggur
    idle_b = j('L2.E2.IDLE', p); idle += idle_b
    s = (j('L1.9.BIAYA_SDM', p, 'k=LANGSUNG') + tl) * bersama - kap_bulan + j('L1.11.PENY_TUJUAN', p, 'u=PABRIK') \
        + j('L1.12.PENY_ROU_TUJUAN', p, 'u=PABRIK') + j('L2.E2.POOL_TUNAI', p) + j('L2.E2.ENERGI', p)
    ok['menurut sifat'] += sama(s - idle_b, konv)
    # bahan + konversi = beban pokok + afkir + kenaikan persediaan dalam proses dan jadi
    kini = j('L2.E2.SALDO_WIP', p) + j('L2.E2.SALDO_JADI', p)
    ok['mutasi persediaan'] += sama(j('L2.E2.BIAYA_BAHAN', p) + konv, j('L2.E2.HPP', p) + j('L2.E2.AFKIR', p) + kini - lalu)
    lalu = kini
    # (c)
    laba += j('L1.15.LABA_BERSIH', p)
    ner = sum(Decimal(v) for (a, q), v in TB.items() if q == p and jenis[a] in ('aset', 'liabilitas', 'ekuitas'))
    lr = sum(Decimal(v) for (a, q), v in TB.items() if q == p and jenis[a] in ('beban', 'pendapatan'))
    ok['neraca'] += abs(ner) <= BATAS
    ok['laba rugi'] += abs(lr + laba - tb('IDLE', p)) <= BATAS and sama(tb('IDLE', p), idle)
    print(f"  {p}: BIAYA_DISERAP {-kon/1000000:.3f} | KAPITALISASI_BIAYA {-kap/1000000:.3f} | IDLE {idle/1000000:.3f} | akun LR + laba {(lr+laba)/1000000:.3f} (juta)")
for n, v in ok.items(): lapor('(b/c) ' + n, v, len(PER))

# (d)
reg = {}
for f in ('registry-L1.csv', 'registry-L2-E2.csv', 'registry-L2-IF.csv', 'registry-L3-' + K + '.csv'):
    for r in csv.DictReader(open(D + 'paket/' + f, encoding='utf-8')): reg[r['id']] = r['rumus']
mut = list(csv.DictReader(open(D + 'tertutup/MUTASI.csv', encoding='utf-8')))
for r in mut:
    n = reg[r['id']].count(r['lama'])
    if n != 1: print('  mutasi muncul', n, 'kali:', r['nama'])
lapor('(d) mutasi terpasang tepat satu kali', sum(reg[r['id']].count(r['lama']) == 1 for r in mut), len(mut))
print('GAGAL' if gagal else 'SEMUA COCOK')
