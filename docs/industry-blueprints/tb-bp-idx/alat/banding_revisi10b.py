"""Banding keluaran mesin sebelum dan sesudah revisi registry 10 tahap 2 (BP-SKEMA §19, kerja/REVISI-10b.md).
Pakai: python3 -I banding_revisi10b.py <folder garis dasar sesudah tahap 1> <folder sesudah> <folder paket> [--rinci]
Paket di luar LAPORAN: nol sel lama berubah (selain pembulatan di bawah satu per sejuta); TB hanya boleh berubah di TB_SAJA.
Sel baru hanya dari baris BARU; di luar LAPORAN sel baru bernilai Rp harus nol kecuali baris perantara (memo) yang disebut di PERANTARA.
Semua paket: CEK_NERACA nol, jumlah akun neraca TB nol, tanpa GALAT baru. Akun laba rugi + laba kumulatif dibandingkan dengan akun reklasifikasi."""
import csv, os, re, sys
from collections import defaultdict
from decimal import Decimal as D

A, B, P = sys.argv[1:4]; RINCI = '--rinci' in sys.argv
LAPORAN = {'PRD-13', 'OPS-27', 'OPS-28', 'OPS-29', 'OPS-36', 'OPS-37', 'OPS-38', 'OPS-39', 'OPS-41', 'OPS-42', 'OPS-62', 'OPS-79', 'PRD-47'}
TB_SAJA = {'PRD-60'}
BARU = re.compile(r'^(L3\.PRD13\.(HARGA_BELI_BASAH|CEK_KADAR_AIR_JUAL)|L2\.E7\.(KAPITAL_SDM_TL|KAPITAL_STAF|KONTRAK_BERLAKU)|L2\.E6\.(PORSI_LEPAS|BRUTO_LEPAS|BRUTO_BARU|CAPEX_SUSUT))$')
PERANTARA = {'L2.E7.KONTRAK_BERLAKU', 'L2.E6.BRUTO_BARU', 'L2.E6.CAPEX_SUSUT'}
REKLAS = ('IDLE', 'K8_BENCH', 'K14_BEBAN_RD')
EPS = D('0.000001')


def muat(f, kol):
    with open(f, encoding='utf-8') as fh: return {tuple(r[k] for k in kol): r['nilai'] for r in csv.DictReader(fh)}
def d(v):
    try: return D(v)
    except Exception: return D(0)
def beda_nyata(v, w):
    if v == w: return False
    try: return abs(D(v or 0) - D(w or 0)) > EPS
    except Exception: return True
def jt(v): return f'{float(v) / 1e6:,.3f}'


gagal = bulat = 0
for k in sorted(os.listdir(P)):
    salah = []
    a, b = (muat(os.path.join(x, k, 'hasil.csv'), ('id', 'indeks', 'periode')) for x in (A, B))
    ta, tb = (muat(os.path.join(x, k, 'tb_akhir.csv'), ('akun', 'periode')) for x in (A, B))
    T = sorted({c[2] for c in b})
    beda = [c for c in a if c in b and beda_nyata(a[c], b[c])]; bulat += sum(a[c] != b[c] for c in a if c in b) - len(beda)
    hilang = [c for c in a if c not in b]; baru = [c for c in b if c not in a]
    tbeda = [c for c in ta if c in tb and beda_nyata(ta[c], tb[c])]; tbaru = [c for c in tb if c not in ta]; thilang = [c for c in ta if c not in tb]
    if hilang or thilang: salah.append(('hilang', hilang[:3], thilang[:3]))
    if any(not BARU.match(c[0]) for c in baru): salah.append(('baru', [c for c in baru if not BARU.match(c[0])][:3]))
    if any(c[0] != 'KAPITALISASI_BIAYA' for c in tbaru): salah.append(('akun baru', tbaru[:3]))
    if [c for c in b if b[c] == 'GALAT' and a.get(c) != 'GALAT']: salah.append('GALAT baru')
    if k not in LAPORAN:
        if beda: salah.append(('berubah', beda[:4]))
        if k not in TB_SAJA and (tbeda or any(d(tb[c]) for c in tbaru)): salah.append(('TB berubah', tbeda[:3]))
        nn = {c[0] for c in baru if d(b[c]) and c[0] not in PERANTARA}
        if k not in TB_SAJA and nn: salah.append(('sel baru tidak nol', nn))
    elif not beda: salah.append('diharapkan berubah, ternyata tetap')
    cek = [d(b[('L1.15.CEK_NERACA', '', t)]) for t in T]
    if any(abs(x) > EPS for x in cek): salah.append(('CEK_NERACA', cek))
    with open(os.path.join(P, k, 'akun-tb-usulan.csv'), encoding='utf-8') as fh: J = {r['kunci']: r['jenis'] for r in csv.DictReader(fh)}
    ner = [sum(d(v) for (x, t), v in tb.items() if t == tt and J.get(x) in ('aset', 'liabilitas', 'ekuitas')) for tt in T]
    if any(abs(x) > EPS for x in ner): salah.append(('TB neraca', [jt(x) for x in ner]))
    ceklama = {c for c in a if '.CEK_' in c[0] and abs(d(a[c])) > EPS}
    cekbaru = {c for c in b if '.CEK_' in c[0] and abs(d(b[c])) > EPS} - ceklama
    if cekbaru: salah.append(('cek menjadi tidak nol', sorted(cekbaru)[:3]))
    gagal += bool(salah)
    if salah or k in LAPORAN | TB_SAJA or baru:
        print(k, 'GAGAL' if salah else 'ok', f'beda={len(beda)} baru={len(baru)} | TB beda={len(tbeda)} baru={len(tbaru)}', salah or '')
    if RINCI and k in LAPORAN | TB_SAJA:
        kum = D(0); sisa = []
        for tt in T:
            kum += d(b[('L1.15.LABA_BERSIH', '', tt)])
            sisa.append(sum(d(v) for (x, t), v in tb.items() if t == tt and J.get(x) in ('beban', 'pendapatan')) + kum - sum(d(tb.get((x, tt), 0)) for x in REKLAS))
        print('   sisa TB laba rugi sesudah akun reklasifikasi:', ' / '.join(jt(x) for x in sisa), '| reklasifikasi', ' / '.join(jt(sum(d(tb.get((x, tt), 0)) for x in REKLAS)) for tt in T))
        S = defaultdict(lambda: [D(0)] * len(T))
        for c in set(a) | set(b):
            if c[0].startswith(('L1.13.', 'L1.14.', 'L1.15.')) or c[0] in ('L1.12.PINJAMAN', 'L1.12.AKRUAL', 'L1.12.BUNGA', 'L1.9.UPAH_HARIAN', 'L1.9.UTANG_GAJI'):
                S[c[0]] = [x + (d(b.get(c)) - d(a.get(c)) if t == c[2] else 0) for x, t in zip(S[c[0]], T)]
        for i in sorted(S):
            if any(abs(x) > EPS for x in S[i]): print(f'   {i:34s}', ' / '.join(jt(x) for x in S[i]))
        for x in sorted({c[0] for c in set(ta) | set(tb)}):
            v = [d(tb.get((x, t))) - d(ta.get((x, t))) for t in T]
            if any(abs(z) > EPS for z in v): print(f'   TB {x:31s}', ' / '.join(jt(z) for z in v))
print('paket gagal', gagal, 'dari', len(os.listdir(P)), '| sel beda pembulatan saja', bulat)
sys.exit(1 if gagal else 0)
