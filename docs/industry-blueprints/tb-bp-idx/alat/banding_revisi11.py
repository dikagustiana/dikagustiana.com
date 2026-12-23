"""Banding keluaran mesin sebelum dan sesudah revisi registry 11 tahap a (BP-SKEMA §20, kerja/REVISI-11.md).
Pakai: python3 -I banding_revisi11.py <folder garis dasar sesudah revisi 10> <folder sesudah> <folder paket> [--rinci]
Paket di luar LAPORAN: nol sel lama berubah (selain pembulatan di bawah satu per sejuta), kecuali baris memo yang disebut di MEMO.
Baris yang hilang hanya HAPUS dan harus kosong atau nol di garis dasar. Sel baru hanya dari baris BARU dan akun AKUN_BARU; di luar LAPORAN
sel baru harus nol kecuali yang disebut di MEMO. Semua paket: CEK_NERACA dan CEK_TB nol, jumlah akun neraca TB nol,
aset = liabilitas + ekuitas, kas akhir = kas bulan lalu + arus kas bersih, tanpa GALAT baru, tanpa cek baru yang tidak nol selain CEK_BARU_TIDAK_NOL."""
import csv, os, re, sys
from collections import defaultdict
from decimal import Decimal as D

A, B, P = sys.argv[1:4]; RINCI = '--rinci' in sys.argv
LAPORAN = {'OPS-32', 'OPS-37', 'OPS-38', 'OPS-39', 'OPS-42', 'OPS-44', 'OPS-62', 'OPS-68', 'OPS-70', 'OPS-75', 'OPS-79',
           'PRD-13', 'PRD-59', 'PRD-66', 'PRD-77', 'PRD-80'}
MEMO = {'OPS-30': {'L3.OPS30.PENJUALAN_HILANG'}, 'OPS-34': {'L3.OPS34.MARGIN_UNIT_BARU'}, 'OPS-36': {'L3.OPS36.KEBOCORAN_UNIT'},
        'OPS-51': {'L3.OPS51.F_GURU', 'L3.OPS51.BIAYA_GURU_KURSI'}, 'OPS-67': {'L2.E12.GTV_P_TUNAI'}}
BARU = re.compile(r'^(L2\.E12\.GTV_P_TUNAI|L2\.E6\.CEK_HARI_KLAIM|L2\.E3\.(BAYAR|PAKAI|HANGUS|SALDO)_HAK_BAHAN|L2\.E7\.SDM_TANPA_JAM|'
                  r'L3\.PRD80\.(CEK_HAK_BAHAN|INPUT_GABUNG)|L3\.OPS32\.PP_KUM_UNIT)$')
HAPUS = {'L3.PRD60.PORSI_INTERNAL_C', 'L3.PRD61.PORSI_INTERNAL_PC', 'L3.PRD71.PORSI_INTERNAL_C'}
AKUN_BARU = {'K3_HAK_BAHAN', 'K3_BEBAN_HAK_BAHAN'}
CEK_BARU_TIDAK_NOL = {('OPS-38', 'L2.E6.CEK_HARI_KLAIM'), ('OPS-44', 'L2.E6.CEK_HARI_KLAIM')}   # hari klaim lebih panjang daripada bulan ini dan bulan lalu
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
    if any(c[0] not in HAPUS or d(a[c]) for c in hilang) or thilang: salah.append(('hilang', hilang[:3], thilang[:3]))
    if any(not BARU.match(c[0]) for c in baru): salah.append(('baru', [c for c in baru if not BARU.match(c[0])][:3]))
    if any(c[0] not in AKUN_BARU for c in tbaru): salah.append(('akun baru', tbaru[:3]))
    if [c for c in b if b[c] == 'GALAT' and a.get(c) != 'GALAT']: salah.append('GALAT baru')
    if k not in LAPORAN:
        boleh = MEMO.get(k, set())
        luar = [c for c in beda if c[0] not in boleh]
        if luar: salah.append(('berubah', luar[:4]))
        if tbeda or any(d(tb[c]) for c in tbaru): salah.append(('TB berubah', tbeda[:3]))
        nn = {c[0] for c in baru if d(b[c]) and c[0] not in boleh}
        if nn: salah.append(('sel baru tidak nol', nn))
    elif not beda: salah.append('diharapkan berubah, ternyata tetap')
    n1 = lambda i, t: d(b[(i, '', t)])
    for i in ('L1.15.CEK_NERACA', 'L1.16.CEK_TB'):
        v = [(c, x) for c, x in b.items() if c[0] == i and abs(d(x)) > EPS]
        if v or not any(c[0] == i for c in b): salah.append((i, v[:3]))
    if any(abs(n1('L1.15.TOTAL_ASET', t) - n1('L1.15.TOTAL_LIAB', t) - n1('L1.15.EKUITAS', t)) > EPS for t in T): salah.append('aset tidak sama dengan liabilitas + ekuitas')
    with open(os.path.join(P, '..', '..', 'backtest', k, 'masukan', 'saldo_awal.csv'), encoding='utf-8') as fh:
        kas = sum(d(r['nilai']) for r in csv.DictReader(fh) if r['id'] == 'L1.15.KAS')
    for t in T:
        if abs(kas + n1('L1.15.ARUS_KAS_BERSIH', t) - n1('L1.15.KAS', t)) > EPS: salah.append(('kas tidak bergulir', t, jt(n1('L1.15.KAS', t) - kas - n1('L1.15.ARUS_KAS_BERSIH', t))))
        kas = n1('L1.15.KAS', t)
    with open(os.path.join(P, k, 'akun-tb-usulan.csv'), encoding='utf-8') as fh: J = {r['kunci']: r['jenis'] for r in csv.DictReader(fh)}
    ner = [sum(d(v) for (x, t), v in tb.items() if t == tt and J.get(x) in ('aset', 'liabilitas', 'ekuitas')) for tt in T]
    if any(abs(x) > EPS for x in ner): salah.append(('TB neraca', [jt(x) for x in ner]))
    ceklama = {c for c in a if '.CEK_' in c[0] and abs(d(a[c])) > EPS}
    cekbaru = {c for c in b if '.CEK_' in c[0] and abs(d(b[c])) > EPS and (k, c[0]) not in CEK_BARU_TIDAK_NOL} - ceklama
    if cekbaru: salah.append(('cek menjadi tidak nol', sorted(cekbaru)[:3]))
    gagal += bool(salah)
    if salah or k in LAPORAN or k in MEMO or hilang:
        print(k, 'GAGAL' if salah else 'ok', f'beda={len(beda)} baru={len(baru)} hilang={len(hilang)} | TB beda={len(tbeda)} baru={len(tbaru)}', salah or '')
    if RINCI and k in LAPORAN:
        kum = D(0); sisa = []
        for tt in T:
            kum += d(b[('L1.15.LABA_BERSIH', '', tt)])
            sisa.append(sum(d(v) for (x, t), v in tb.items() if t == tt and J.get(x) in ('beban', 'pendapatan')) + kum - sum(d(tb.get((x, tt), 0)) for x in REKLAS))
        print('   sisa TB laba rugi sesudah akun reklasifikasi:', ' / '.join(jt(x) for x in sisa))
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
