"""Pemeriksaan revisi 11 PRD-10 (jenis tb). Hanya membaca keluaran mesin yang sudah ada; mesin tidak dijalankan.
(a) semua sel lama sama sebelum dan sesudah revisi; (b) akun TB baru dihitung dari komponen menurut KEBIJAKAN bagian O.2;
(c) jalur kedua BIAYA_DISERAP; (d) hubungan kontrol TB; (e) mutasi terpasang tepat satu kali. Tidak boleh dipakai penyusun kunci."""
import csv, glob
from decimal import Decimal as D
K = 'PRD-10'
DIR = f'/home/claude/backtest/{K}/'
LAMA, BARU = f'/tmp/dasar11/{K}/', f'/tmp/s7/f/{K}/'
BATAS = D('0.000001')
gagal = 0

def baca(p):
    return {tuple(r[k] for k in r if k != 'nilai'): r['nilai'] for r in csv.DictReader(open(p, encoding='utf-8'))}

def beda(x, y):
    try:
        return abs(D(x) - D(y)) > BATAS
    except ArithmeticError:
        return x != y

def lapor(nama, ok, rinci=''):
    global gagal
    gagal += not ok
    print('COCOK' if ok else 'GAGAL', nama, rinci)

# (a)
IZIN = {'hasil.csv': {'L2.E3.BIAYA_KONVERSI', 'L2.E4.BIAYA_KONVERSI', 'L2.E3.BAYAR_HAK_BAHAN', 'L2.E3.PAKAI_HAK_BAHAN',
                      'L2.E3.HANGUS_HAK_BAHAN', 'L2.E3.SALDO_HAK_BAHAN'},
        'tb_akhir.csv': {'BIAYA_DISERAP', 'K3_HAK_BAHAN', 'K3_BEBAN_HAK_BAHAN'}}
for f, izin in IZIN.items():
    a, b = baca(LAMA + f), baca(BARU + f)
    salah = [k for k in a if k not in b or beda(a[k], b[k])]
    lapor(f'(a) {f}: {len(a) - len(salah)} dari {len(a)} sel lama sama', not salah, salah[:5])
    baru = {k[0] for k in b if k not in a}
    lapor(f'(a) {f}: baris baru sesuai daftar', baru == izin, sorted(baru ^ izin))

h, tb = baca(BARU + 'hasil.csv'), baca(BARU + 'tb_akhir.csv')
bulan = sorted({k[1] for k in tb})
def jml(i, t):
    v = [D(n) for (id_, _, p), n in h.items() if id_ == i and p == t]
    assert v, (i, t)
    return sum(v)
def satu(i, x, t):
    v = [D(n) for (id_, ix, p), n in h.items() if id_ == i and p == t and x in ix.replace('=', '|').split('|')]
    assert len(v) == 1, (i, x, t, len(v))
    return v[0]
jenis = {r['kunci']: r['jenis'] for r in csv.DictReader(open(DIR + 'AKUN-TB.csv', encoding='utf-8'))}
assert {k[0] for k in tb} <= set(jenis), {k[0] for k in tb} - set(jenis)

kum = kum2 = laba = idle = D(0)
for t in bulan:
    # (b) menurut kalimat O.2
    kum -= sum(jml(i, t) for i in ('L2.E3.UPAH_PRODUK', 'L2.E3.ENERGI', 'L2.E3.OVH_PRODUK', 'L2.E4.UPAH_H', 'L2.E4.OVH_H'))
    n = D(tb['BIAYA_DISERAP', t])
    lapor(f'(b) BIAYA_DISERAP {t}', abs(kum - n) <= BATAS, f'{kum:.3f}')
    # (c) seluruh biaya SDM LANGSUNG + energi + seluruh pool kedua engine, dikurangi beban kapasitas menganggur
    kum2 -= satu('L1.9.BIAYA_SDM', 'LANGSUNG', t) + jml('L2.E3.ENERGI', t) + sum(
        jml(f'L2.{e}.POOL_NILAI', t) + jml(f'L2.{e}.POOL_GERAK_TOTAL', t) - jml(f'L2.{e}.IDLE', t) for e in ('E3', 'E4'))
    lapor(f'(c) jalur kedua {t}', abs(kum2 - n) <= BATAS, f'{kum2:.3f}')
    for ak in ('K3_HAK_BAHAN', 'K3_BEBAN_HAK_BAHAN'):
        lapor(f'(b) {ak} nol {t}', D(tb[ak, t]) == 0)
    # (d)
    laba += jml('L1.15.LABA_BERSIH', t)
    idle += jml('L2.E3.IDLE', t) + jml('L2.E4.IDLE', t)
    ner = sum(D(v) for (a, p), v in tb.items() if p == t and jenis[a] in ('aset', 'liabilitas', 'ekuitas'))
    lr = sum(D(v) for (a, p), v in tb.items() if p == t and jenis[a] in ('pendapatan', 'beban'))
    lapor(f'(d) akun neraca nol {t}', abs(ner) <= BATAS, f'{ner:.6f}')
    lapor(f'(d) IDLE = menganggur E3 + E4 {t}', abs(idle - D(tb['IDLE', t])) <= BATAS)
    lapor(f'(d) akun laba rugi + laba bersih kumulatif = IDLE {t}', abs(lr + laba - D(tb['IDLE', t])) <= BATAS, f'{lr + laba:.3f}')

# (e)
rumus = {}
for f in glob.glob(DIR + 'paket/registry-*.csv'):
    for r in csv.DictReader(open(f, encoding='utf-8')):
        rumus[r['id']] = r['rumus']
M = list(csv.DictReader(open(DIR + 'tertutup/MUTASI.csv', encoding='utf-8')))
buruk = [r['nama'] for r in M if not r['lama'] or rumus[r['id']].count(r['lama']) != 1 or r['lama'] == r['baru']]
lapor(f'(e) mutasi terpasang tepat satu kali: {len(M) - len(buruk)} dari {len(M)}', not buruk, buruk)
print('SEMUA COCOK' if not gagal else f'{gagal} GAGAL')
raise SystemExit(bool(gagal))
