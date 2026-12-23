"""Pemeriksaan revisi 10 OPS-73. Menghitung dari KEBIJAKAN + masukan semua pos yang berubah antara keluaran mesin sebelum revisi
(/tmp/dasar10/OPS-73) dan sesudahnya (/tmp/s7/f/OPS-73). Mesin tidak dijalankan.
Piutang ketiga kanal dan kapitalisasi dihitung penuh dari masukan. Pos hilir memakai komponen yang TIDAK berubah dari keluaran lama (dulu cocok
penuh dengan kunci tangan); skrip berhenti bila komponen yang dianggap tetap ternyata berubah.
Pemakaian: python3 -I periksa_rev10.py"""
import csv
from fractions import Fraction as F
KODE = 'OPS-73'
D = f'/home/claude/backtest/{KODE}/'; LAMA = f'/tmp/dasar10/{KODE}/'; BARU = f'/tmp/s7/f/{KODE}/'
BLN = ['2027-01', '2027-02', '2027-03']; HK = [31, 28, 31]; N = range(3)
def baca(p): return list(csv.DictReader(open(p, encoding='utf-8')))
def muat(d):
    h = {}
    for r in baca(d + 'hasil.csv'):
        try: h[(r['id'], r['indeks'], r['periode'])] = F(r['nilai'])
        except ValueError: h[(r['id'], r['indeks'], r['periode'])] = r['nilai'] or F(0)
    for r in baca(d + 'tb_akhir.csv'): h[('AKUN:' + r['akun'], '', r['periode'])] = F(r['nilai'])
    return h
A, B = muat(LAMA), muat(BARU)
I = {}
for r in baca(D + 'masukan/isian.csv'): I.setdefault((r['id'], r['indeks']), {})[r['periode']] = r['nilai']
def v(i, idx, t):
    d = I.get((i, idx), {}); x = d.get(BLN[t], d.get('*', '')); return F(x) if x else F(0)
SA = {(r['id'], r['indeks']): F(r['nilai']) for r in baca(D + 'masukan/saldo_awal.csv')}
TBA = {r['akun']: F(r['nilai']) for r in baca(D + 'masukan/tb_awal.csv')}
def awal(i): return sum(x for (a, _), x in SA.items() if a == i)
def tetap(i):
    """jumlah semua indeks baris i di keluaran lama; wajib sama di keluaran baru"""
    out = []
    for p in BLN:
        ks = [k for k in A if k[0] == i and k[2] == p]
        assert ks, i
        assert all(A[k] == B[k] for k in ks), ('komponen berubah', i)
        out.append(sum(A[k] for k in ks))
    return out
H = {}   # hasil hitung tangan: (id, indeks) -> [Jan, Feb, Mar]

# 1. Hitung tangan E10 dan E12 (hitung_e10.py, hitung_e12.py; seluruhnya dari masukan) memberi piutang dan kapitalisasi (K-20, K-90, K-229b)
import sys; sys.path.insert(0, D + 'tertutup'); sys.dont_write_bytecode = True
import hitung_e12 as T
KP = 'c=komisi transaksi platform'; piut, cad = {}, {}
tar = [v('L1.13.PORSI_KENA_PPN', KP, t) * v('L1.13.TARIF_PPN', '', t) for t in N]
dasar = [F(T.E['tagkred'][t]) + F(T.PPNK[t]) for t in N]                     # tagihan kredit sesudah eliminasi + PPN bagian kredit
H[('L2.E12.PPN_PIUTANG', KP)] = [F(x) for x in T.PPNK]
H[('L2.E12.IF_DASAR_PIUTANG', KP)] = H[('L2.IF.DASAR_PIUTANG', KP)] = [dasar[t] / (1 + tar[t]) for t in N]
sl_c = {'komisi transaksi platform': dasar}
for c in ('langganan konsumen', 'iklan tayang'):
    q = 'c=' + c
    sl_c[c] = [sum(F(T.R[p]['tagihan'][t]) for p in T.PL if p[1] == c) * (1 + v('L1.13.PORSI_KENA_PPN', q, t) * v('L1.13.TARIF_PPN', '', t)) for t in N]
KANAL = list(sl_c)
for c in KANAL:
    q = 'c=' + c
    piut[c] = [sl_c[c][t] * v('L1.14.DSO', q, t) / HK[t] for t in N]; cad[c] = [piut[c][t] * v('L1.14.CKPN_PCT', q, t) for t in N]
    H[('L1.14.PIUTANG', q)] = piut[c]; H[('L1.14.CKPN_SALDO', q)] = cad[c]
piutang = [sum(piut[c][t] for c in KANAL) for t in N]; cadangan = [sum(cad[c][t] for c in KANAL) for t in N]
kap = [F(x) for x in T.KAP]; H[('L2.E10.KAPITAL_PENGURANG', '')] = kap
H[('AKUN:KAPITALISASI_BIAYA', '')] = [-sum(kap[:t + 1]) for t in N]          # bagian O: kumulatif, kredit
# akun neraca pembuka yang masuk aset dan liabilitas modal kerja (K-95, K-96)
MK_ASET_AWAL = ['PIUTANG', 'CKPN', 'PREPAID', 'K16_PIUT_REFUND', 'K14_ASET_BELUM_TAGIH', 'K14_ASET_KOMISI']
MK_LIAB_AWAL = ['UTANG_LAIN', 'AKRUAL', 'UTANG_THR', 'UTANG_GAJI', 'UTANG_BPJS', 'LIAB_IMBALAN', 'UTANG_PPH', 'UTANG_PPN', 'PROVISI',
                'K16_DANA_TITIPAN', 'K16_UTANG_PEMASOK', 'K16_UTANG_PUNGUTAN', 'K16_LIAB_POIN', 'K16_LIAB_DOMPET', 'K14_LIAB_MUKA']

# 2. Hilir: K-44, K-83, K-84, K-95, K-96, K-100 sampai K-103
def ubah(x, a0): return [x[t] - (x[t - 1] if t else a0) for t in N]
def jalan(x, a0=F(0)):
    o = []
    for z in x: a0 += z; o.append(a0)
    return o
def j(*ids):
    xs = [tetap(i) for i in ids]; return [sum(x[t] for x in xs) for t in N]
bckpn = ubah(cadangan, awal('L1.14.CKPN_SALDO'))
bj0 = j('L1.8.KIRIM', 'L1.8.KOMISI', 'L1.8.PROMOSI', 'L1.8.LISTING', 'L1.8.SDM_JUAL', 'L1.8.PENY_JUAL', 'L2.IF.BEBAN_JUAL_ENGINE')
bj = [bj0[t] + bckpn[t] for t in N]
lk, bu, ll, pny, keu = (tetap('L1.15.' + x) for x in ('LABA_KOTOR', 'BEBAN_UMUM', 'LAIN', 'PENY_TOTAL', 'KEUANGAN'))
ebit = [lk[t] - bj[t] - bu[t] + ll[t] for t in N]; lsp = [ebit[t] - keu[t] for t in N]
kor = jalan([v('L1.13.KOREKSI', '', t) for t in N]); lspk = jalan(lsp); rugi = v('L1.13.RUGI_FISKAL_AWAL', '', 0)
ytd = [max(F(0), lspk[t] + kor[t] - rugi) * v('L1.13.TARIF_PPH', '', t) for t in N]; pph = ubah(ytd, 0)
upph = jalan([pph[t] - v('L1.13.PPH25', '', t) - v('L1.13.BAYAR_PPH29', '', t) for t in N], awal('L1.13.UTANG_PPH'))
tang = tetap('L1.13.PAJAK_TANGGUHAN'); lb = [lsp[t] - pph[t] - tang[t] - tetap('L1.13.PPH_FINAL')[t] for t in N]
oci = tetap('L1.13.OCI'); sl = jalan([lb[t] - v('L1.13.DIVIDEN', '', t) for t in N], awal('L1.13.SALDO_LABA'))
mka0 = j('L2.IF.SALDO_PERSEDIAAN', 'L2.IF.ASET_OPS_LAIN', 'L1.14.UM_PEMASOK', 'L1.12.PREPAID_SALDO')
mka = [piutang[t] - cadangan[t] + mka0[t] for t in N]
LB = ('L1.14.UTANG_BAHAN', 'L1.14.UTANG_LAIN', 'L1.14.UM_PELANGGAN', 'L1.12.AKRUAL', 'L1.9.UTANG_THR', 'L1.9.UTANG_GAJI', 'L1.9.UTANG_BPJS',
      'L1.9.UTANG_BONUS', 'L1.9.LIAB_IMBALAN', 'L1.13.SALDO_PPN', 'L1.12.PROVISI', 'L2.IF.LIAB_OPS_LAIN')
mkl0 = j(*LB); mkl = [mkl0[t] + upph[t] for t in N]
# neraca pembuka modal kerja dari tb_awal: semua akun yang masuk K-95 dan K-96
AST = MK_ASET_AWAL; mka_0 = sum(TBA.get(a, F(0)) for a in AST); mkl_0 = -sum(TBA.get(a, F(0)) for a in MK_LIAB_AWAL)
kd = tetap('L2.IF.KAS_DIBATASI'); kd_0 = TBA['K16_KAS_TITIPAN']
dka, dkl, dkd = ubah(mka, mka_0), ubah(mkl, mkl_0), ubah(kd, kd_0)
lepas, ukur = tetap('L1.11.LABA_JUAL'), tetap('L1.13.OCI_UKUR_ULANG')
aop = [lb[t] + pny[t] + tang[t] - lepas[t] - dka[t] - dkd[t] + dkl[t] + ukur[t] for t in N]
inv, pend0 = tetap('L1.15.AK_INVESTASI'), tetap('L1.15.AK_PENDANAAN_DASAR')
# revolver (K-71)
rev = 'f=rekening koran'; saldo = SA.get(('L1.12.PINJAMAN', rev), F(0)); kas = TBA['KAS']; KS, AP, KASL = [], [], []
for t in N:
    ks = kas + aop[t] + inv[t] + pend0[t]; kmin = v('L1.12.KAS_MIN', '', t)
    r = min(max(kmin - ks, F(0)), v('L1.12.PLAFON', rev, t) - saldo) if ks < kmin else -min(ks - kmin, saldo)
    saldo += r; KS.append(ks); AP.append(pend0[t] + r); kas = ks + r; KASL.append(kas)
aset0 = j('L1.11.NILAI_BUKU', 'L1.11.ADP', 'L1.12.ROU', 'L2.IF.ASET_TETAP_LAIN', 'L1.13.PAJAK_TANGGUHAN_SALDO', 'L2.IF.KAS_DIBATASI')
liab0 = j('L1.12.PINJAMAN', 'L1.12.LIAB_SEWA'); modal, aoci = tetap('L1.13.MODAL'), tetap('L1.13.AKUM_OCI')
bersih = [aop[t] + inv[t] + AP[t] for t in N]
ta = [KASL[t] + mka[t] + aset0[t] for t in N]; tl = [mkl[t] + liab0[t] for t in N]; ek = [modal[t] + sl[t] + aoci[t] for t in N]
for t in N: assert abs(ta[t] - tl[t] - ek[t]) < F(1, 100), ('neraca hitung tangan tidak seimbang', t, float(ta[t] - tl[t] - ek[t]))
kv = tetap('L1.7.BIAYA_VAR'); bt = [tetap('L1.15.HPP')[t] + bj[t] + bu[t] - kv[t] for t in N]; rk = tetap('L1.7.RASIO_KONTRIB')
kontrib = tetap('L1.7.KONTRIBUSI')
H[('L1.7.DOL', '')] = [kontrib[t] / ebit[t] for t in N]; H[('L1.7.MOS', '')] = [1 - bt[t] / rk[t] / tetap('L1.15.PENDAPATAN')[t] for t in N]
for i, x in {'L1.14.CKPN_BEBAN': bckpn, 'L1.8.TOTAL': bj, 'L1.15.BEBAN_JUAL': bj, 'L1.15.EBIT': ebit, 'L1.15.EBITDA': [ebit[t] + pny[t] for t in N],
             'L1.15.LSP': lsp, 'L1.13.PPH_YTD': ytd, 'L1.13.PPH': pph, 'L1.13.UTANG_PPH': upph, 'L1.15.LABA_BERSIH': lb,
             'L1.15.LABA_KOMPREHENSIF': [lb[t] + oci[t] for t in N], 'L1.13.SALDO_LABA': sl, 'L1.15.MK_ASET': mka, 'L1.15.MK_LIAB': mkl,
             'L1.15.AK_OPERASI': aop, 'L1.12.KAS_SEBELUM_REVOLVER': KS, 'L1.15.AK_PENDANAAN': AP, 'L1.15.ARUS_KAS_BERSIH': bersih, 'L1.15.KAS': KASL,
             'L1.15.TOTAL_ASET': ta, 'L1.15.TOTAL_LIAB': tl, 'L1.15.EKUITAS': ek, 'L1.7.BIAYA_TETAP': bt, 'L1.7.BEP_RP': [bt[t] / rk[t] for t in N],
             'AKUN:PIUTANG': piutang, 'AKUN:CKPN': [-x for x in cadangan], 'AKUN:CKPN_BEBAN': jalan(bckpn), 'AKUN:PAJAK_KINI': jalan(pph),
             # setoran PPh 25 dicatat di akun PPH25, jadi akun UTANG_PPH = saldo K-84 + PPh 25 kumulatif
             'AKUN:UTANG_PPH': [-(upph[t] + jalan([v('L1.13.PPH25', '', q) for q in N])[t]) for t in N], 'AKUN:KAS': KASL, 'AKUN:SALDO_LABA': [-x for x in sl]}.items(): H[(i, '')] = x
# ---------- pembandingan ----------
def cocok(a, b): return abs(a - b) <= F(1, 2)
KU = {(i, x, BLN[t]): H[(i, x)][t] for (i, x) in H for t in N}
berubah = {k for k in set(A) | set(B) if k not in A or k not in B or (A[k] != B[k] if isinstance(A[k], str) or isinstance(B[k], str) else not abs(A[k] - B[k]) <= F(1, 10**6))}
beda = [k for k in KU if k in B and not cocok(KU[k], B[k])]; tak_ada = [k for k in KU if k not in B]
belum = sorted(berubah - set(KU))
print('sel berubah:', len(berubah), '| dihitung tangan dan cocok:', sum(1 for k in berubah if k in KU and k not in beda), '| belum dihitung:', belum[:9])
print('seluruh sel hitung tangan:', len(KU), 'beda:', [(k, float(KU[k]), float(B[k])) for k in beda], 'tak ada di mesin:', tak_ada)
def lapor(nama, ids):
    ks = [k for k in B if k[0] in ids]; ok = tetap_ = 0
    for k in ks:
        if k in berubah: ok += k in KU and k not in beda
        else: tetap_ += 1
    print(f'{nama}: {ok + tetap_} dari {len(ks)} ({ok} berubah dan cocok hitung tangan, {tetap_} tidak berubah dari keluaran sebelum revisi)')
lapor('POS-LAPORAN', {r['id'] for r in baca(D + 'POS-LAPORAN.csv')}); lapor('akun TB', {k[0] for k in B if k[0].startswith('AKUN:')})
lapor('POS-RINCI', {r['id'] for r in baca(D + 'POS-RINCI.csv')})
# ---------- mutasi atas rumus yang diperbaiki: terpasang tepat sekali, terbaca parser, dan mengubah piutang ----------
sys.path.insert(0, '/home/claude/mesin'); import rumus
REG = {r['id']: r['rumus'] for r in baca(D + 'paket/registry-L1.csv') + baca(D + 'paket/registry-L2-E12.csv') + baca(D + 'paket/registry-L2-E10.csv')}
MUT = baca(D + 'tertutup/MUTASI.csv')
for r in MUT:
    ru = REG[r['id']]; assert ru.count(r['lama']) == 1, r; rumus.parse(ru.replace(r['lama'], r['baru']))
print('mutasi:', len(MUT), 'semua terpasang tepat sekali dan terbaca parser')
def tiru(nama):
    q = KP; o = []
    for t in N:
        s = v('L1.14.DSO', q, t) / HK[t]; kr = v('L2.E12.PORSI_KREDIT', q, t); pi = v('L2.E12.PORSI_INTERNAL', q, t)
        x = F(T.PPNK[t]); tk = dasar[t] - x                                 # tk sudah sesudah eliminasi
        o.append({'PPN piutang tanpa porsi kredit': (tk + x / kr) * s, 'PPN piutang dari nilai tagihan penuh': (tk + tk / (1 - pi) * tar[t]) * s,
                  'piutang tanpa PPN di dalam tagihan kredit': tk * s, 'dasar piutang tidak disetarakan ke sebelum PPN': (tk + x) * (1 + tar[t]) * s,
                  'dasar piutang E12 tanpa eliminasi penjualan internal': (tk / (1 - pi) + x) * s}[nama] - piut['komisi transaksi platform'][t])
    return o
for r in MUT:
    if r['id'] in ('L2.E12.PPN_PIUTANG', 'L2.E12.IF_DASAR_PIUTANG'):
        d = [round(float(x)) for x in tiru(r['nama'])]; assert all(d); print('  selisih piutang', d, r['nama'])
    if 'KAPITAL_PENGURANG' in r['id'] + r['lama']: print('  selisih pool biaya SDM operasi layanan', [round(float(x)) for x in kap], r['nama'])
