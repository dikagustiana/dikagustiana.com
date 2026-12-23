"""Pemeriksaan revisi 10 OPS-74. Semua pos laporan, akun TB, dan pos rinci yang BERUBAH dihitung dari kalimat KEBIJAKAN + masukan/;
angka yang tidak disentuh revisi diambil dari keluaran SEBELUM revisi (/tmp/dasar10), lalu hasilnya dibandingkan dengan keluaran
SESUDAH revisi (/tmp/s7/f). Yang tidak dihitung ulang harus sama persis di kedua keluaran. Mesin tidak dijalankan.
Angka engine (pendapatan, tagihan, uang muka, kapitalisasi, bahan) berasal dari hitung_engine.py."""
import csv, sys
sys.path.insert(0, '/home/claude/backtest/OPS-74/tertutup')
import hitung_engine as E
D = '/home/claude/backtest/OPS-74/'; LAMA = '/tmp/dasar10/OPS-74/'; BARU = '/tmp/s7/f/OPS-74/'
P = E.P; T = range(3); R = E.R; v = E.v; s0 = E.s0
def baca(d):
    h = {}
    for r in csv.DictReader(open(d + 'hasil.csv', encoding='utf-8')): h[r['id'], r['indeks'], r['periode']] = r['nilai']
    return h
A = baca(LAMA); B = baca(BARU)
def f(x):
    try: return float(x)
    except (TypeError, ValueError): return 0.0
def a(i, t, ix=''): return f(A.get((i, ix, P[t])))            # satu sel sebelum revisi
def aj(i, t): return sum(f(n) for (id_, _, p), n in A.items() if id_ == i and p == P[t])  # jumlah semua indeks
def rj(i, t): return sum(x[t] for (id_, _), x in R.items() if id_ == i)
def rk(i, c, t): return sum(x[t] for (id_, ix), x in R.items() if id_ == i and ('c=' + c) in ix.split('|'))
K = {}                                                         # hasil hitung: id -> [Jan, Feb, Mar]
def put(i, t, x): K.setdefault(i, [0.0] * 3)[t] = x
tar, tpph = v('L1.13.TARIF_PPN'), v('L1.13.TARIF_PPH')
mk0 = (s0('L1.14.UTANG_BAHAN') + s0('L1.14.UTANG_LAIN') + s0('L1.12.AKRUAL') + s0('L1.12.PROVISI') + s0('L1.9.LIAB_IMBALAN')
       + s0('L1.13.UTANG_PPH') + s0('L1.13.SALDO_PPN')
       + sum(x for (i, _), x in E.S.items() if i in ('L1.9.UTANG_THR', 'L1.9.UTANG_GAJI', 'L1.9.UTANG_BPJS', 'L1.9.UTANG_BONUS',
             'L2.E10.SALDO_MUKA', 'L2.E10.SALDO_AKTIVASI', 'L2.E10.SALDO_PUNGUTAN', 'L2.E10.SALDO_GARANSI', 'L2.E10.PROVISI_RUGI', 'L2.E8.PDPT_MUKA')))
kas, ppn, ph, sl = s0('L1.15.KAS'), s0('L1.13.SALDO_PPN'), s0('L1.13.UTANG_PPH'), s0('L1.13.SALDO_LABA')
modal, oci = s0('L1.13.MODAL'), s0('L1.13.AKUM_OCI')
lsp_k = kor_k = 0.0; ytd0 = 0.0; mkl0 = mk0
# modal kerja aset pembuka = aset pembuka TB di modal kerja
tb0 = {r['akun']: float(r['nilai']) for r in csv.DictReader(open(D + 'masukan/tb_awal.csv', encoding='utf-8'))}
assert abs(sum(tb0.values())) < 1e-6, 'TB pembuka tidak seimbang'
mka0 = sum(tb0[k] for k in ('PIUTANG', 'CKPN', 'K14_ASET_BUNDEL', 'K14_ASET_BELUM_TAGIH', 'K14_ASET_KOMISI', 'K14_PERS_PERANGKAT', 'K8_ASET_KONTRAK', 'K8_PERS_HABIS', 'K8_UM_DINAS', 'PREPAID'))
TB = {}
def tb(k, t, x): TB.setdefault(k, [0.0] * 3)[t] = x
ulang_k = kap_k = bhn_k = pph_k = 0.0; tbppn = tb0['UTANG_PPN']; tbph = tb0['UTANG_PPH']
for t in T:
    # K-242 pendapatan
    ul = rj('L2.E8.PDPT_TAGIH_DINAS', t); pdt = rj('L2.E8.PDPT_NETO', t) + rj('L2.E10.PDPT_NETO', t) + ul - rj('L2.E8.IF_PDPT_INTERNAL', t)
    put('L1.15.PENDAPATAN', t, pdt)
    lk = pdt - a('L1.15.HPP', t); put('L1.15.LABA_KOTOR', t, lk)
    eb = lk - a('L1.15.BEBAN_JUAL', t) - a('L1.15.BEBAN_UMUM', t) + a('L1.15.LAIN', t); put('L1.15.EBIT', t, eb)
    put('L1.15.EBITDA', t, eb + a('L1.15.PENY_TOTAL', t))
    ls = eb - a('L1.15.KEUANGAN', t); put('L1.15.LSP', t, ls)
    # K-83, K-84
    lsp_k += ls; kor_k += v('L1.13.KOREKSI', '', t); ytd = max(0, lsp_k + kor_k - v('L1.13.RUGI_FISKAL_AWAL')) * tpph
    pph = ytd - ytd0; ytd0 = ytd; put('L1.13.PPH_YTD', t, ytd); put('L1.13.PPH', t, pph)
    ph += pph - v('L1.13.PPH25', '', t) - v('L1.13.BAYAR_PPH29', '', t); put('L1.13.UTANG_PPH', t, ph)
    lb = ls - pph - a('L1.13.PAJAK_TANGGUHAN', t); put('L1.15.LABA_BERSIH', t, lb); put('L1.15.LABA_KOMPREHENSIF', t, lb + a('L1.13.OCI', t))
    div = v('L1.13.DIVIDEN', '', t); sl += lb - div; put('L1.13.SALDO_LABA', t, sl); oci += a('L1.13.OCI', t)
    # K-80, K-82
    dasar = 0.0
    for c in E.KN:
        d = rk('L2.E10.TAGIH', c, t) + rk('L2.E10.TERIMA_MUKA', c, t) + rk('L2.E8.IF_DASAR_PPN', c, t)
        dasar += d * v('L1.13.PORSI_KENA_PPN', 'c=' + c, t)
    pk = (dasar + ul) * tar; st = max(0, ppn); ppn += pk - a('L1.13.PPN_MASUKAN', t) - st
    put('L1.13.PPN_KELUARAN', t, pk); put('L1.13.SETOR_PPN', t, st); put('L1.13.SALDO_PPN', t, ppn)
    # K-96 pos demi pos
    mkl = (sum(a(i, t) for i in ('L1.14.UTANG_BAHAN', 'L1.14.UTANG_LAIN', 'L1.12.AKRUAL', 'L1.12.PROVISI', 'L1.9.LIAB_IMBALAN', 'L2.E10.IF_LIAB_OPS_LAIN'))
           + sum(aj(i, t) for i in ('L1.9.UTANG_THR', 'L1.9.UTANG_GAJI', 'L1.9.UTANG_BPJS', 'L1.9.UTANG_BONUS', 'L1.14.UM_PELANGGAN')) + ph + ppn + rj('L2.E8.PDPT_MUKA', t))
    put('L1.15.MK_LIAB', t, mkl)
    # K-103
    mka = a('L1.15.MK_ASET', t)
    op = lb + a('L1.15.PENY_TOTAL', t) + a('L1.13.PAJAK_TANGGUHAN', t) - aj('L1.11.LABA_JUAL', t) - (mka - mka0) + (mkl - mkl0) + a('L1.13.OCI_UKUR_ULANG', t)
    put('L1.15.AK_OPERASI', t, op); ak = op + a('L1.15.AK_INVESTASI', t) + a('L1.15.AK_PENDANAAN', t); put('L1.15.ARUS_KAS_BERSIH', t, ak)
    kas += ak; put('L1.15.KAS', t, kas); mka0, mkl0 = mka, mkl
    put('L1.15.TOTAL_ASET', t, kas + a('L1.15.TOTAL_ASET', t) - a('L1.15.KAS', t))
    put('L1.15.TOTAL_LIAB', t, mkl + a('L1.15.TOTAL_LIAB', t) - a('L1.15.MK_LIAB', t))
    put('L1.15.EKUITAS', t, modal + sl + oci)
    assert abs(K['L1.15.TOTAL_ASET'][t] - K['L1.15.TOTAL_LIAB'][t] - K['L1.15.EKUITAS'][t]) < 0.01, ('neraca', t)
    # TB (O.2)
    ulang_k += ul; kap_k += rj('L2.E10.KAPITAL_TOTAL', t) + rj('L2.E8.KAPITAL_PENGEMBANGAN', t); bhn_k += rj('L2.E8.BIAYA_BAHAN', t); pph_k += pph
    tbppn += st - pk; tbph -= pph - v('L1.13.BAYAR_PPH29', '', t)
    for k, x in (('KAS', kas), ('SALDO_LABA', -sl), ('PAJAK_KINI', pph_k), ('K8_PDPT_ULANG', -ulang_k), ('KAPITALISASI_BIAYA', -kap_k), ('K8_HPP', bhn_k), ('UTANG_PPN', tbppn), ('UTANG_PPH', tbph)): tb(k, t, x)

def sama(x, y): return abs(x - y) <= max(0.01, 1e-9 * abs(y))
# pos laporan
pl = [r['id'] for r in csv.DictReader(open(D + 'POS-LAPORAN.csv', encoding='utf-8'))]
n = ok = hit = 0
for i in pl:
    for t in T:
        n += 1; y = f(B.get((i, '', P[t]))); x = K[i][t] if i in K else a(i, t); hit += i in K; g = sama(x, y); ok += g
        if not g: print('BEDA laporan', i, P[t], x, y)
ubah = sorted({i for i in pl for t in T if not sama(a(i, t), f(B.get((i, '', P[t]))))})
print(f'POS-LAPORAN: {ok} dari {n} sel cocok; {hit} sel dihitung dari kebijakan, sisanya sama sebelum dan sesudah revisi; pos berubah: {len(ubah)}; berubah tetapi tidak dihitung: {[i for i in ubah if i not in K]}')
# akun TB
def tbb(d): return {(r['akun'], r['periode']): float(r['nilai']) for r in csv.DictReader(open(d + 'tb_akhir.csv', encoding='utf-8'))}
ta, tn = tbb(LAMA), tbb(BARU); n = ok = 0
sah = {r['kunci']: r for r in csv.DictReader(open(D + 'AKUN-TB.csv', encoding='utf-8'))}
assert not [k for k, _ in tn if k not in sah] and 'K8_UTANG_GAJI' not in sah
for (k, p), y in tn.items():
    x = TB[k][P.index(p)] if k in TB else ta.get((k, p), float('nan')); n += 1; g = sama(x, y); ok += g
    if not g: print('BEDA TB', k, p, x, y)
print(f'TB: {ok} dari {n} sel cocok; {3 * len(TB)} sel dihitung; akun hilang: {sorted({k for k, _ in ta} - {k for k, _ in tn})}; akun baru: {sorted({k for k, _ in tn} - {k for k, _ in ta})}')
# hubungan jumlah akun laba rugi TB dengan laba (O.2); golongan akun dari AKUN-TB.csv
gol = {k: r[[c for c in r if r[c] in ('aset', 'liabilitas', 'ekuitas', 'pendapatan', 'beban')][0]] if any(r[c] in ('aset', 'liabilitas', 'ekuitas', 'pendapatan', 'beban') for c in r) else '?' for k, r in sah.items()}
neraca = ('aset', 'liabilitas', 'ekuitas'); lab = 0.0
print('golongan lain:', sorted({g for g in gol.values() if g not in neraca + ('pendapatan', 'beban')}))
for t in T:
    lab += K['L1.15.LABA_BERSIH'][t]; j = sum(x for (k, p), x in tn.items() if p == P[t] and gol[k] not in neraca)
    print(f'{P[t]} jumlah akun laba rugi + laba kumulatif - IDLE - K8_BENCH - K14_BEBAN_RD =', round(j + lab - sum(tn.get((k, P[t]), 0) for k in ('IDLE', 'K8_BENCH', 'K14_BEBAN_RD')), 2))
# pos rinci
pr = [r['id'] for r in csv.DictReader(open(D + 'POS-RINCI.csv', encoding='utf-8'))]; n = ok = luar = 0
for (i, ix, p), y in B.items():
    if i not in pr: continue
    x = R[i, ix][P.index(p)] if (i, ix) in R else 0.0; luar += (i, ix) not in R; n += 1; g = sama(x, f(y)); ok += g
    if not g: print('BEDA rinci', i, ix, p, x, y)
print(f'POS-RINCI: {len(pr)} pos, {ok} dari {n} sel cocok; {luar} sel di antaranya anggota yang tidak dihitung hitung_engine (kanal engine lain), dianggap nol')
