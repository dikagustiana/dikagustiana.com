"""Pemeriksaan revisi 11 PRD-59 (penulis kebijakan). Mesin hitung tidak dijalankan; rumus registry tidak dibaca.
(a) Semua sel lama sama antara keluaran sebelum (/tmp/dasar11) dan sesudah revisi (/tmp/s7/f), kecuali sel yang didaftar di sini.
(b) Semua pos laporan x 3 bulan: yang berubah dihitung dari KEBIJAKAN + masukan (angka engine dari hitung_tangan.py), yang tidak berubah
    dibanding dengan keluaran sebelum revisi, yang sudah cocok dengan kunci tangan.
(c) Akun TB: akun yang berubah atau baru dihitung dari kalimat bagian O.2; akun lain dibanding dengan keluaran sebelum revisi.
(d) Hubungan kontrol TB di O.2. Pemakaian: python3 -I periksa_rev11.py"""
import csv, runpy, sys
from collections import defaultdict
D = '/home/claude/backtest/PRD-59/'; LAMA = '/tmp/dasar11/PRD-59/'; BARU = '/tmp/s7/f/PRD-59/'
T = ['2027-01', '2027-02', '2027-03']
rd = lambda p: list(csv.DictReader(open(p, encoding='utf-8')))
def f(x):
    try: return float(x)
    except ValueError: return x
A = {(r['id'], r['indeks'], r['periode']): f(r['nilai']) for r in rd(LAMA + 'hasil.csv')}
B = {(r['id'], r['indeks'], r['periode']): f(r['nilai']) for r in rd(BARU + 'hasil.csv')}
TA = {(r['akun'], r['periode']): f(r['nilai']) for r in rd(LAMA + 'tb_akhir.csv')}
TB = {(r['akun'], r['periode']): f(r['nilai']) for r in rd(BARU + 'tb_akhir.csv')}
def sama(x, y):
    if isinstance(x, str) or isinstance(y, str) or x is None or y is None: return x == y
    return abs(x - y) <= 1e-6 * max(1, abs(y))
salah = 0
def lapor(*a):
    global salah
    salah += 1; print('BEDA', *a)

sys.argv = ['hitung_tangan.py', BARU.rstrip('/')]
R = runpy.run_path(D + 'tertutup/hitung_tangan.py')['R']
h = lambda i, t, ix='': R[(i, ix, t)]
hs = lambda i, t: sum(v for (j, ix, u), v in R.items() if j == i and u == t)
l = lambda i, t: A[(i, '', T[t])]                    # pos lapis umum yang tidak berubah
sa = {(r['id'], r['indeks']): float(r['nilai']) for r in rd(D + 'masukan/saldo_awal.csv')}
isi = defaultdict(dict)
for r in rd(D + 'masukan/isian.csv'): isi[(r['id'], r['indeks'])][r['periode']] = r['nilai']
def v(i, t):
    d = isi[(i, '')]; x = d.get(T[t], d.get('*', ''))
    return float(x) if x not in ('', None) else 0.0

# ---- pos lapis umum yang berubah, K-100 sampai K-103, K-83, K-84, K-96, K-72
P = {}
ytd = kor = 0.0; pph_lalu = 0.0; upph = sa.get(('L1.13.UTANG_PPH', ''), 0.0); sl = sa[('L1.13.SALDO_LABA', '')]; lb_kum = 0.0
aset_awal = sa[('L2.E3.SALDO_ASET_LAIN', '')]; LBK = {}
kas_lalu = sa[('L1.15.KAS', '')]
for t in range(3):
    p = {}
    p['L1.15.HPP'] = h('L2.E3.IF_HPP', t) + h('L2.E4.IF_HPP', t) - h('L2.IF.PDPT_INTERNAL', t)
    p['L1.15.LABA_KOTOR'] = l('L1.15.PENDAPATAN', t) - p['L1.15.HPP']
    p['L1.15.EBIT'] = p['L1.15.LABA_KOTOR'] - l('L1.15.BEBAN_JUAL', t) - l('L1.15.BEBAN_UMUM', t) + l('L1.15.LAIN', t)
    p['L1.15.PENY_TOTAL'] = sum(x for (i, ix, u), x in A.items() if u == T[t] and i in ('L1.11.PENY', 'L1.12.PENY_ROU')) + h('L2.E3.DEPLESI_ASET_LAIN', t)
    p['L1.15.EBITDA'] = p['L1.15.EBIT'] + p['L1.15.PENY_TOTAL']
    p['L1.15.LSP'] = p['L1.15.EBIT'] - l('L1.15.KEUANGAN', t)
    ytd += p['L1.15.LSP']; kor += v('L1.13.KOREKSI', t)
    p['L1.13.PPH_YTD'] = max(0.0, ytd + kor - v('L1.13.RUGI_FISKAL_AWAL', t)) * v('L1.13.TARIF_PPH', t)
    p['L1.13.PPH'] = p['L1.13.PPH_YTD'] - pph_lalu; pph_lalu = p['L1.13.PPH_YTD']
    upph += p['L1.13.PPH'] - v('L1.13.PPH25', t) - v('L1.13.BAYAR_PPH29', t); p['L1.13.UTANG_PPH'] = upph
    lb = p['L1.15.LSP'] - p['L1.13.PPH'] - l('L1.13.PAJAK_TANGGUHAN', t)
    p['L1.15.LABA_BERSIH'] = lb; p['L1.15.LABA_KOMPREHENSIF'] = lb + l('L1.13.OCI', t)
    sl += lb - v('L1.13.DIVIDEN', t); p['L1.13.SALDO_LABA'] = sl; lb_kum += lb; LBK[t] = lb_kum
    p['L1.15.EKUITAS'] = l('L1.13.MODAL', t) + sl + l('L1.13.AKUM_OCI', t)
    p['L1.15.MK_LIAB'] = l('L1.15.MK_LIAB', t) - l('L1.13.UTANG_PPH', t) + upph             # hanya utang PPh yang berubah
    p['L1.15.TOTAL_LIAB'] = l('L1.15.TOTAL_LIAB', t) - l('L1.15.MK_LIAB', t) + p['L1.15.MK_LIAB']
    p['L1.15.TOTAL_ASET'] = l('L1.15.TOTAL_ASET', t) - A[('L2.E3.SALDO_ASET_LAIN', '', T[t])] + h('L2.E3.SALDO_ASET_LAIN', t)
    if not sama(p['L1.15.TOTAL_ASET'], p['L1.15.TOTAL_LIAB'] + p['L1.15.EKUITAS']): lapor('neraca', T[t])
    for i, x in p.items(): P[(i, t)] = x

n = c = 0; berubah = set()
for r in rd(D + 'POS-LAPORAN.csv'):
    for t in range(3):
        k = (r['id'], '', T[t]); x = P.get((r['id'], t), A[k]); n += 1
        if sama(x, B[k]): c += 1
        else: lapor('pos laporan', k, x, B[k])
        if not sama(A[k], B[k]): berubah.add(r['id'])
        if not sama(A[k], B[k]) and (r['id'], t) not in P: lapor('berubah tanpa hitungan', k)
print('pos laporan cocok', c, 'dari', n, '| pos yang angkanya berubah:', len(berubah), '(semua dihitung ulang)')

n = c = 0
rin = {r['id'] for r in rd(D + 'POS-RINCI.csv')}
for (i, ix, t), x in R.items():
    if i not in rin: continue
    n += 1
    if sama(x, B[(i, ix, T[t])]): c += 1
    else: lapor('pos rinci', i, ix, T[t], x, B[(i, ix, T[t])])
kurang = [k for k in B if k[0] in rin and (k[0], k[1], T.index(k[2])) not in R]
print('pos rinci cocok', c, 'dari', n, '| id tanpa hitungan:', sorted(rin - {k[0] for k in R}), '| sel tanpa hitungan:', len(kurang))

# ---- (a) sel lama
BOLEH = {i for i, _ in P} | {'L2.E3.DEPLESI_ASET_LAIN', 'L2.E3.SALDO_ASET_LAIN', 'L2.E3.IF_ASET_TETAP_LAIN', 'L2.E3.IF_HPP', 'L2.E3.IF_PENY_LAIN',
  'L2.IF.ASET_TETAP_LAIN', 'L2.IF.HPP', 'L2.IF.PENY_LAIN', 'L3.PRD59.SISA_UMUR_JALAN', 'L3.PRD59.PENY_JALAN',
  # memo: titik impas lapis umum dan penjumlah ulang jalan hutan
  'L1.7.BEP_RP', 'L1.7.BIAYA_TETAP', 'L1.7.DOL', 'L1.7.MOS', 'L3.PRD59.CEK_ASET_JALAN', 'L3.PRD59.FSLI_19', 'L3.PRD59.FSLI_20', 'L3.PRD59.JALAN_M3'}
nl = 0
for k, x in A.items():
    nl += 1
    if k not in B: lapor('sel lama hilang', k)
    elif not sama(x, B[k]) and k[0] not in BOLEH: lapor('sel lama berubah di luar daftar', k, x, B[k])
print('sel lama hasil.csv diperiksa', nl, '| id baru:', sorted({k[0] for k in B if k not in A}))

# ---- (c) akun TB
kum = lambda fn, t: sum(fn(u) for u in range(t + 1))
TBH = {}
for t in range(3):
    TBH['BIAYA_DISERAP', t] = -kum(lambda u: sum(h('L2.E3.UPAH_PRODUK', u, ix) + h('L2.E3.ENERGI', u, ix) + h('L2.E3.OVH_PRODUK', u, ix)
                                                 for ix in ('p=bibit siap tanam', 'p=chip kayu')) + hs('L2.E4.UPAH_H', u) + hs('L2.E4.OVH_H', u), t)
    TBH['K3_DEPLESI', t] = kum(lambda u: h('L3.PRD59.PENY_JALAN', u), t)
    TBH['K3_ASET_ENGINE', t] = h('L2.E3.SALDO_ASET_LAIN', t)
    TBH['K3_HAK_BAHAN', t] = TBH['K3_BEBAN_HAK_BAHAN', t] = 0.0
    TBH['PAJAK_KINI', t] = kum(lambda u: P['L1.13.PPH', u], t)
    TBH['UTANG_PPH', t] = -(P['L1.13.UTANG_PPH', t] + kum(lambda u: v('L1.13.PPH25', u), t))
    TBH['SALDO_LABA', t] = -P['L1.13.SALDO_LABA', t]
    TBH['IDLE', t] = kum(lambda u: h('L2.E3.IDLE', u) + h('L2.E4.IDLE', u), t)
    TBH['HPP', t] = kum(lambda u: hs('L2.E3.HPP', u) + hs('L2.E4.HPP', u), t)
n = c = 0
for (a, u), y in TB.items():
    x = TBH.get((a, T.index(u)), TA.get((a, u))); n += 1
    if sama(x, y): c += 1
    else: lapor('akun', a, u, x, y)
print('akun TB cocok', c, 'dari', n, '| dihitung dari komponen:', sorted({a for a, _ in TBH}))

# ---- (d) hubungan kontrol
jen = {r['kunci']: r['jenis'] for r in rd(D + 'AKUN-TB.csv')}
lr = {a for a, j in jen.items() if j in ('pendapatan', 'beban')}
for t in range(3):
    s_lr = sum(y for (a, u), y in TB.items() if u == T[t] and a in lr)
    s_nr = sum(y for (a, u), y in TB.items() if u == T[t] and a not in lr)
    if abs(s_nr) > 1: lapor('jumlah akun neraca', T[t], s_nr)
    if abs(s_lr + LBK[t] - TBH['IDLE', t]) > 1: lapor('kontrol laba rugi', T[t], s_lr + LBK[t], TBH['IDLE', t])
    print(T[t], 'jumlah akun neraca', round(s_nr, 2), '| akun laba rugi + laba kumulatif', round(s_lr + LBK[t]), '| IDLE', round(TBH['IDLE', t]))
print('jumlah beda', salah)
