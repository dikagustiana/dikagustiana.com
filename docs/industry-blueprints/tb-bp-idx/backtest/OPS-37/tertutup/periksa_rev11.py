"""Pemeriksaan revisi 11 OPS-37 dari keluaran mandor; mesin hitung tidak dijalankan.
(a) hanya sel yang diduga ikut piutang klaim yang berubah; (b) K-27 dihitung dari masukan; (c) kontrol TB di O.2."""
import csv
from fractions import Fraction as F
D = '/home/claude/backtest/OPS-37/'; L = '/tmp/dasar11/OPS-37/'; S = '/tmp/s7/f/OPS-37/'
def baca(p, k): return {tuple(r[x] for x in k): r['nilai'] for r in csv.DictReader(open(p, encoding='utf-8'))}
BOLEH = set("""L1.12.KAS_SEBELUM_REVOLVER L1.12.REVOLVER L1.12.PINJAMAN L1.12.BUNGA L1.13.PPH_YTD L1.13.PPH L1.13.UTANG_PPH L1.13.SALDO_LABA
L1.15.MK_ASET L1.15.MK_LIAB L1.15.TOTAL_ASET L1.15.TOTAL_LIAB L1.15.EKUITAS L1.15.KAS L1.15.AK_OPERASI L1.15.AK_PENDANAAN L1.15.ARUS_KAS_BERSIH
L1.15.KEUANGAN L1.15.LSP L1.15.LABA_BERSIH L1.15.LABA_KOMPREHENSIF L2.E6.PIUTANG_KLAIM L2.E6.IF_ASET_OPS_LAIN L2.IF.ASET_OPS_LAIN
ARM_PIUTANG_KLAIM KAS UTANG_BANK UTANG_PPH SALDO_LABA BUNGA_BANK PAJAK_KINI""".split())
for f, k in (('hasil.csv', ('id', 'indeks', 'periode')), ('tb_akhir.csv', ('akun', 'periode'))):
    a, b = baca(L + f, k), baca(S + f, k); ubah = set(); sel = 0
    for q in a:
        try: x = abs(float(a[q]) - float(b[q])) > 1e-6
        except ValueError: x = a[q] != b[q]
        if x: ubah.add(q[0]); sel += 1
    print(f, len(a), 'sel lama;', sel, 'berubah di', len(ubah), 'pos; di luar daftar:', sorted(ubah - BOLEH), '| baru:', sorted({q[0] for q in set(b) - set(a)}))
H = baca(S + 'hasil.csv', ('id', 'indeks', 'periode')); TB = baca(S + 'tb_akhir.csv', ('akun', 'periode'))
PER = [(r['periode'], int(r['hari_kalender'])) for r in csv.DictReader(open(D + 'masukan/periode.csv', encoding='utf-8'))]
ISI = [r for r in csv.DictReader(open(D + 'masukan/isian.csv', encoding='utf-8'))]
def isi(i, t):
    o = {}
    for r in ISI:
        if r['id'] == i and r['periode'] in ('*', t): o[r['indeks']] = F(r['nilai'])
    return o
def klaim(t):
    p = isi('L3.OPS37.KLAIM_ASURANSI_PCT', t); return sum(x * p.get(v, 0) for v, x in isi('L3.OPS37.DARURAT_JALAN', t).items())
lalu = None
for t, h in PER:
    hk = isi('L3.OPS37.HARI_KLAIM_ASURANSI', t)['']
    s = klaim(t) * min(1, hk / h); cek = F(0)
    if lalu:
        s += klaim(lalu[0]) * min(1, max(0, hk - h) / lalu[1]); cek = min(0, F(h + lalu[1]) - hk)
    ok = abs(float(s) - float(H[('L2.E6.PIUTANG_KLAIM', '', t)])) < 1e-3 and abs(float(s) - float(TB[('ARM_PIUTANG_KLAIM', t)])) < 1e-3 and float(cek) == float(H[('L2.E6.CEK_HARI_KLAIM', '', t)])
    print(t, 'piutang klaim', round(float(s)), 'cek hari', cek, 'COCOK' if ok else 'BEDA'); lalu = (t, h)
JENIS = {r['kunci']: r['jenis'] for r in csv.DictReader(open(D + 'AKUN-TB.csv', encoding='utf-8'))} 
LR = {a for a in JENIS if JENIS[a] not in ('aset', 'liabilitas', 'ekuitas')}
kum = 0.0
for t, _ in PER:
    kum += float(H[('L1.15.LABA_BERSIH', '', t)])
    ner = sum(float(x) for (a, p), x in TB.items() if p == t and a not in LR); lr = sum(float(x) for (a, p), x in TB.items() if p == t and a in LR)
    idle = float(TB[('IDLE', t)])
    print(t, 'jumlah neraca', round(ner, 2), '| laba rugi tanpa IDLE + laba kumulatif', round(lr - idle + kum, 2), '| IDLE', round(idle))
