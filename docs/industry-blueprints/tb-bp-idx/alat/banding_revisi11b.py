"""Banding keluaran mesin sebelum dan sesudah revisi registry 11 tahap b (BP-SKEMA §21, kerja/REVISI-11b.md).
Pakai: python3 -I banding_revisi11b.py <folder sesudah tahap a> <folder sesudah tahap b> <folder paket> [--rinci]
Semua paket: tidak ada sel lama di hasil.csv yang hilang atau berbeda (nilai angka, bukan tulisannya, dengan batas satu per sejuta rupiah; sel yang
berbeda di bawah batas itu dihitung dan dicetak terpisah untuk baris L1 dan engine); sel baru hanya dari baris BARU; akun neraca TB tetap dan berjumlah nol;
CEK_NERACA dan CEK_TB nol; sisa TB laba rugi (akun laba rugi + laba bersih kumulatif) sama dengan jumlah akun reklasifikasi.
Akun reklasifikasi: IDLE, K8_BENCH, K14_BEBAN_RD, overhead proyek tidak terserap E11, dan bagian biaya bersama E9 (baris BEBAN_BERSAMA)."""
import csv, os, sys
from decimal import Decimal as D

A, B, P = sys.argv[1:4]; RINCI = '--rinci' in sys.argv
BARU = {f'L2.E{n}.BIAYA_KONVERSI' for n in (2, 3, 4)} | {'L2.E2.KAPITAL_SDM_TL', 'L2.E2.KAPITAL_STAF', 'L2.E11.BUNGA_KAP_PENGURANG',
        'L2.E11.OVH_KAP_PENGURANG', 'L2.E11.OVH_TAK_SERAP'}
AKUN_BARU = {'BIAYA_DISERAP', 'KAPITALISASI_BUNGA', 'KAPITALISASI_BIAYA'}
AKUN_ISI = AKUN_BARU | {'HPP'}                         # akun laba rugi yang boleh berubah
REKLAS = {'IDLE', 'K8_BENCH', 'K14_BEBAN_RD'}
REKLAS_BARIS = {'L2.E11.IDLE', 'L2.E9.BEBAN_BERSAMA'}  # berbagi atau punya akun khusus; dibaca dari baris engine
EPS = D('0.000001')


def d(v):
    try: return D(v)
    except Exception: return D(0)
def muat(f, kol):
    with open(f, encoding='utf-8') as fh: return {tuple(r[k] for k in kol): r['nilai'] for r in csv.DictReader(fh)}
def jt(v): return f'{float(v) / 1e6:,.3f}'


gagal = berubah = kecil1 = kecil2 = 0; maks = D(0)
for k in sorted(os.listdir(P)):
    salah = []
    a, b = (muat(os.path.join(x, k, 'hasil.csv'), ('id', 'indeks', 'periode')) for x in (A, B))
    ta, tb = (muat(os.path.join(x, k, 'tb_akhir.csv'), ('akun', 'periode')) for x in (A, B))
    T = sorted({c[2] for c in b})
    if [c for c in a if c not in b]: salah.append('sel hilang')
    if {c[0] for c in b if c not in a} - BARU: salah.append(('sel baru', {c[0] for c in b if c not in a} - BARU))
    for c in a:
        if c not in b or a[c] == b[c]: continue
        try: x = abs(D(a[c] or 0) - D(b[c] or 0))
        except Exception: x = D(1)
        if x > EPS: salah.append(('berubah', c, a[c], b[c]))
        elif x: kecil1 += c[0].startswith('L1.'); kecil2 += not c[0].startswith('L1.'); maks = max(maks, x)
    with open(os.path.join(P, k, 'akun-tb-usulan.csv'), encoding='utf-8') as fh: J = {r['kunci']: r['jenis'] for r in csv.DictReader(fh)}
    if [c for c in ta if c not in tb]: salah.append('akun hilang')
    if {c[0] for c in tb if c not in ta} - AKUN_ISI: salah.append('akun baru tak dikenal')
    ubah = sorted({c[0] for c in tb if abs(d(tb[c]) - d(ta.get(c, 0))) > EPS})
    if set(ubah) - AKUN_ISI: salah.append(('akun berubah di luar daftar', set(ubah) - AKUN_ISI))
    berubah += bool(ubah)
    for i in ('L1.15.CEK_NERACA', 'L1.16.CEK_TB'):
        if any(abs(d(v)) > EPS for c, v in b.items() if c[0] == i): salah.append(i)
    if any(abs(sum(d(v) for (x, t), v in tb.items() if t == tt and J.get(x) in ('aset', 'liabilitas', 'ekuitas'))) > EPS for tt in T): salah.append('TB neraca')
    def sisa(tbx, h):
        kum = D(0); o = []
        for tt in T:
            kum += d(h[('L1.15.LABA_BERSIH', '', tt)])
            o.append(sum(d(v) for (x, t), v in tbx.items() if t == tt and J.get(x) in ('beban', 'pendapatan')) + kum)
        return o
    rk = {x: [d(tb.get((x, tt), 0)) for tt in T] for x in REKLAS}
    for i in REKLAS_BARIS:
        kum = D(0); rk[i] = []
        for tt in T:
            kum += sum(d(v) for c, v in b.items() if c[0] == i and c[2] == tt); rk[i].append(kum)
    sa, sb = sisa(ta, a), sisa(tb, b)
    if any(abs(sb[n] - sum(v[n] for v in rk.values())) > EPS for n in range(len(T))): salah.append(('sisa tidak sama dengan reklasifikasi', [jt(x) for x in sb]))
    gagal += bool(salah)
    if salah: print(k, 'GAGAL', salah[:4])
    if RINCI:
        isi = {x: ' / '.join(map(jt, v)) for x, v in rk.items() if any(abs(y) > EPS for y in v)}
        print(k, '| sisa sebelum', ' / '.join(map(jt, sa)), '| sesudah', ' / '.join(map(jt, sb)), '| reklasifikasi', isi or 'tidak ada',
              '| akun berubah', {x: ' / '.join(jt(d(tb.get((x, t), 0)) - d(ta.get((x, t), 0))) for t in T) for x in ubah})
print('paket gagal', gagal, 'dari', len(os.listdir(P)), '| paket yang TB-nya berubah', berubah, '| sel beda pembulatan: L1', kecil1, 'engine', kecil2, 'terbesar', maks)
sys.exit(1 if gagal else 0)
