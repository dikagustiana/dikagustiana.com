"""Pemeriksaan revisi 11 PRD-03 (jenis tb). Hanya membaca; jalankan: python3 -I periksa_rev11.py
(a) semua sel lama sama; (b) akun baru dihitung dari komponen menurut K-110 sampai K-112."""
import csv, sys
from decimal import Decimal as D, getcontext
from pathlib import Path
getcontext().prec = 40
LAMA, BARU = Path('/tmp/dasar11/PRD-03'), Path('/tmp/s7/f/PRD-03')
PAKET = Path(__file__).resolve().parent.parent
BATAS = D('0.000001')
BULAN = ['2027-01', '2027-02', '2027-03']
gagal = 0

def lapor(nama, ok, ket=''):
    global gagal
    gagal += not ok
    print(('COCOK ' if ok else 'BEDA  ') + nama + (' | ' + ket if ket else ''))

def baca(p, kunci):
    with open(p, newline='', encoding='utf-8') as f:
        baris = list(csv.DictReader(f))
    d = {tuple(r[k] for k in kunci): r['nilai'] for r in baris}
    assert len(d) == len(baris), 'kunci ganda di %s' % p
    return d

def angka(s):
    try:
        return D(s)
    except Exception:
        return None

# (a) sel lama
SEL_BARU = {'hasil.csv': {'L2.E2.BIAYA_KONVERSI', 'L2.E2.KAPITAL_SDM_TL', 'L2.E2.KAPITAL_STAF'},
            'tb_akhir.csv': {'BIAYA_DISERAP', 'KAPITALISASI_BIAYA'}}
for nama, kunci in (('hasil.csv', ('id', 'indeks', 'periode')), ('tb_akhir.csv', ('akun', 'periode'))):
    a, b = baca(LAMA / nama, kunci), baca(BARU / nama, kunci)
    beda, maks = [], D(0)
    for k, v in a.items():
        if k not in b:
            beda.append(k); continue
        x, y = angka(v), angka(b[k])
        if x is None or y is None:
            if v != b[k]: beda.append(k)
        else:
            maks = max(maks, abs(x - y))
            if abs(x - y) > BATAS: beda.append(k)
    lapor('%s: %d sel lama sama' % (nama, len(a)), not beda, 'selisih terbesar %.1E %s' % (maks, beda[:5] or ''))
    tambah = {k[0] for k in b if k not in a}
    lapor('%s: sel tambahan hanya yang didaftar (%d sel)' % (nama, len(b) - len(a)), tambah == SEL_BARU[nama])

# (b) komponen
H, T = baca(BARU / 'hasil.csv', ('id', 'indeks', 'periode')), baca(BARU / 'tb_akhir.csv', ('akun', 'periode'))
def jml(id_, t, indeks=None):
    v = [D(x or 0) for (i, n, p), x in H.items() if i == id_ and p == t and (indeks is None or n == indeks)]
    assert v, 'tidak ada %s %s' % (id_, t)
    return sum(v)
def pool(id_, t):
    return {n: D(v or 0) for (i, n, p), v in H.items() if i == id_ and p == t}
def tb(ak, t): return D(T[(ak, t)])
def cocok(nama, x, y): lapor(nama, abs(x - y) <= BATAS, '%s lawan %s' % (format(x, ',.3f'), format(y, ',.3f')))

with open(PAKET / 'paket/akun-tb-usulan.csv', newline='', encoding='utf-8') as f:
    jenis = {r['kunci']: r['jenis'] for r in csv.DictReader(f)}
with open(PAKET / 'masukan/tb_awal.csv', newline='', encoding='utf-8') as f:
    awal = {r['akun']: D(r['nilai']) for r in csv.DictReader(f)}
cum = dict.fromkeys(('konv', 'sifat', 'idle', 'bahan', 'laba', 'energi', 'hpp', 'afkir', 'kapital'), D(0))
for t in BULAN:
    # K-111: upah langsung + energi + overhead teralokasi
    konv = jml('L2.E2.UPAH_PRODUK', t) + jml('L2.E2.ENERGI', t) + jml('L2.E2.OVH_PRODUK', t)
    # pembanding: isi pool harus habis menjadi overhead teralokasi dan beban menganggur (K-30 sampai K-32)
    var, tetap = pool('L2.E2.POOL_VAR', t), pool('L2.E2.POOL_TETAP', t)
    idle = jml('L2.E2.IDLE', t)
    # jalan kedua: biaya pabrik menurut sifat dikurangi yang menganggur
    sifat = (jml('L1.9.BIAYA_SDM', t, 'k=LANGSUNG') + jml('L1.9.BIAYA_SDM', t, 'k=TIDAK_LANGSUNG')
             + jml('L1.9.BIAYA_SDM', t, 'k=STAF_PABRIK') + jml('L1.11.PENY_TUJUAN', t, 'u=PABRIK')
             + jml('L1.12.PENY_ROU_TUJUAN', t, 'u=PABRIK') + jml('L2.E2.POOL_TUNAI', t)
             + jml('L2.E2.ENERGI', t) - idle)
    cocok(t + ' pool variabel + tetap = overhead teralokasi + menganggur',
          sum(var.values()) + sum(tetap.values()), jml('L2.E2.OVH_PRODUK', t) + idle)
    cum['konv'] += konv; cum['sifat'] += sifat; cum['idle'] += idle
    cum['bahan'] += jml('L2.E2.BIAYA_BAHAN', t); cum['laba'] += jml('L1.15.LABA_BERSIH', t)
    cum['energi'] += jml('L2.E2.ENERGI', t); cum['hpp'] += jml('L2.E2.HPP', t); cum['afkir'] += jml('L2.E2.AFKIR', t)
    cocok(t + ' BIAYA_DISERAP dari tiga komponen', -cum['konv'], tb('BIAYA_DISERAP', t))
    cocok(t + ' BIAYA_DISERAP dari biaya menurut sifat', -cum['sifat'], tb('BIAYA_DISERAP', t))
    cocok(t + ' biaya produksi - bahan = konversi', jml('L2.E2.BIAYA_PROD', t) - jml('L2.E2.BIAYA_BAHAN', t), konv)
    cocok(t + ' KAPITALISASI_BIAYA nol', D(0), tb('KAPITALISASI_BIAYA', t))
    for ak, k in (('IDLE', 'idle'), ('ENERGI', 'energi'), ('HPP', 'hpp'), ('AFKIR', 'afkir')):
        cocok(t + ' ' + ak + ' kumulatif', cum[k], tb(ak, t))
    # K-112
    akun = [a for a, p in T if p == t]
    ner = sum(tb(a, t) for a in akun if jenis[a] in ('aset', 'liabilitas', 'ekuitas'))
    lr = sum(tb(a, t) for a in akun if jenis[a] in ('beban', 'pendapatan'))
    lapor(t + ' setiap akun berjenis neraca atau laba rugi',
          all(jenis[a] in ('aset', 'liabilitas', 'ekuitas', 'beban', 'pendapatan') for a in akun))
    cocok(t + ' jumlah akun neraca nol', ner, D(0))
    cocok(t + ' akun laba rugi = -laba kumulatif + IDLE', lr, -cum['laba'] + tb('IDLE', t))
    cocok(t + ' mutasi WIP dan barang jadi',
          awal['PERS_WIP'] + awal['PERS_JADI'] + cum['bahan'] - tb('BIAYA_DISERAP', t) - tb('HPP', t) - tb('AFKIR', t),
          tb('PERS_WIP', t) + tb('PERS_JADI', t))
print('HASIL:', 'SEMUA COCOK' if not gagal else '%d BEDA' % gagal)
sys.exit(bool(gagal))
