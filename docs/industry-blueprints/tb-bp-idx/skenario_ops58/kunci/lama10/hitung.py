# Hitung tangan KUNCI OPS-58 (penyusun kunci), langsung dari KEBIJAKAN.md OPS-58 + masukan/ apa adanya.
# Presisi penuh (Fraction); pembulatan hanya saat menulis. Tidak membaca registry, mesin, atau keluarannya.
import csv
from fractions import Fraction as F
OUT = '/home/claude/backtest/OPS-58'
MAS = OUT + '/masukan'
def rd(p): return list(csv.DictReader(open(p, encoding='utf-8')))
T = [r['periode'] for r in rd(MAS + '/periode.csv')]
D = {r['periode']: int(r['hari_kalender']) for r in rd(MAS + '/periode.csv')}
ANG, ATR = {}, {}
for r in rd(MAS + '/anggota.csv'):
    ANG.setdefault(r['dimensi'], []).append(r['anggota']); ATR[(r['dimensi'], r['anggota'])] = r['atribut']
TP, C, Q, M, G, K, A, FAS = (ANG[d_] for d_ in 'tcqmgkaf')
OP, SG, PD = C; CR, SK, MO = Q; BBM, LUM, MB, SC, JS = M
DEPT, SEWA = ANG['d'][0], ANG['l'][0]; KI, RK = FAS
def ks(s): return frozenset(s.split('|')) if s else frozenset()
IS, DIPAKAI = {}, set()
for r in rd(MAS + '/isian.csv'):
    k_ = (r['id'], ks(r['indeks']), r['periode']); assert k_ not in IS; IS[k_] = r['nilai']
def raw(id_, t='*', idx=''):
    for p in (t, '*'):                                    # isian berperiode menimpa '*' (K-04)
        k_ = (id_, ks(idx), p)
        if k_ in IS: DIPAKAI.add(k_); return IS[k_]
    return None
def g(id_, t='*', idx=''):
    v = raw(id_, t, idx); return F(v) if v not in (None, '') else F(0)
SA, SA_PAKAI = {}, set()
for r in rd(MAS + '/saldo_awal.csv'): SA[(r['id'], r['indeks'])] = F(r['nilai'])
def s0(id_, idx=''):
    SA_PAKAI.add((id_, idx)); return SA.get((id_, idx), F(0))
TB0 = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}
def mi(ym): y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
def nx(i): return T[min(i + 1, len(T) - 1)]               # K-03
def rnd(x):
    x = F(x); return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())
X = 'L3.OPS58.'; E = 'L2.E5.'
S = lambda d_: sum(d_.values(), F(0))

# ---- indeks K-07, faktor skenario K-08
IINF, IUPAH = {}, {}; a, b = F(1), F(1)
for t in T: a *= 1 + g('L1.1.INFLASI', t); b *= 1 + g('L1.1.NAIK_UPAH', t); IINF[t] = a; IUPAH[t] = b
def sk(n, t): return 1 + g('L1.17.SKEN_' + n, t)

# ---- C. kapasitas dan volume (K-20..K-23a)
V = {}
for t in T:
    v = dict(milik={p: g(X + 'RIG_DIMILIKI', t, 't=' + p) for p in TP}, rawat={p: g(X + 'RIG_PERAWATAN_BESAR', t, 't=' + p) for p in TP},
             henti={p: g(X + 'HARI_HENTI_INSPEKSI', t, 't=' + p) for p in TP})
    v['sedia'] = {p: v['milik'][p] - v['rawat'][p] for p in TP}
    v['hjual'] = {p: D[t] - v['henti'][p] for p in TP}
    v['kap'] = {p: v['sedia'][p] * v['hjual'][p] * g(X + 'HARI_RIG_PER_HARI', t, 't=' + p) for p in TP}
    v['luas'] = {p: v['sedia'][p] * g(E + 'LUAS_UNIT', t, 't=' + p) for p in TP}
    v['minta'] = {(p, c): g(X + 'HARI_RIG_DIMINTA', t, f't={p}|c={c}') * sk('VOL', t) for p in TP for c in C}
    v['minta_t'] = {p: sum(v['minta'][(p, c)] for c in C) for p in TP}
    v['jual'] = {(p, c): v['minta'][(p, c)] if v['minta_t'][p] <= v['kap'][p] else v['minta'][(p, c)] * v['kap'][p] / v['minta_t'][p] for p in TP for c in C}
    v['tolak'] = {k_: v['minta'][k_] - v['jual'][k_] for k_ in v['jual']}
    v['jual_t'] = {p: sum(v['jual'][(p, c)] for c in C) for p in TP}
    v['hr'] = S(v['jual_t']); v['util'] = v['hr'] / S(v['kap'])
    v['int'] = {(q, p): g(X + 'LAYANAN_PER_HARI_RIG', t, f'q={q}|t={p}') for q in Q for p in TP}
    v['vol'] = {(q, c): sum(v['jual'][(p, c)] * v['int'][(q, p)] for p in TP) for q in Q for c in C}
    v['vol_q'] = {q: sum(v['vol'][(q, c)] for c in C) for q in Q}
    v['jo'] = {p: v['jual_t'][p] * g(X + 'JAM_ORANG_RIG', t, 't=' + p) for p in TP}
    v['ja'] = {p: v['jual_t'][p] * g(X + 'JAM_ALAT_RIG', t, 't=' + p) for p in TP}
    v['fs'] = min(F(1), v['util'] / g(X + 'UTIL_NORMAL', t))                      # K-31
    V[t] = v

# ---- B. pendapatan (K-10..K-19a)
P = {}
for t in T:
    v = V[t]; x = {}
    x['tarif'] = {(p, c): g(X + 'TARIF_HARIAN', t, f't={p}|c={c}') for p in TP for c in C}
    x['npt'] = {p: g(X + 'NPT_KONTRAKTOR', t, 't=' + p) for p in TP}
    x['skt'] = {(p, c): g(X + 'SENGKETA_PCT', t, f't={p}|c={c}') for p in TP for c in C}
    x['kot'] = {k_: v['jual'][k_] * x['tarif'][k_] * sk('HARGA', t) for k_ in v['jual']}
    x['pot'] = {(p, c): x['kot'][(p, c)] * x['npt'][p] if c == OP else F(0) for p in TP for c in C}
    x['kl'] = {k_: (x['kot'][k_] - x['pot'][k_]) * x['skt'][k_] for k_ in x['kot']}
    x['neto'] = {k_: x['kot'][k_] - x['pot'][k_] - x['kl'][k_] for k_ in x['kot']}
    x['tk'] = {(q, c): g(X + 'TARIF_LAYANAN_KONTRAK', t, f'q={q}|c={c}') for q in Q for c in C}
    x['dtl'] = {q: g(X + 'LAYANAN_DITOLAK_PCT', t, 'q=' + q) for q in Q}
    x['tn'] = {(q, c): x['tk'][(q, c)] * (1 - x['dtl'][q]) for q in Q for c in C}
    x['lay'] = {k_: v['vol'][k_] * x['tn'][k_] * sk('HARGA', t) for k_ in x['tn']}
    x['kap_c'] = {c: sum(x['neto'][(p, c)] for p in TP) for c in C}
    x['lay_c'] = {c: sum(x['lay'][(q, c)] for q in Q) for c in C}
    x['neto_c'] = {c: x['kap_c'][c] + x['lay_c'][c] for c in C}
    x['pend'] = S(x['neto_c'])
    x['terima'] = {c: g(X + 'PORSI_MOBILISASI_MUKA', t, 'c=' + c) * sum(x['kot'][(p, c)] for p in TP) for c in C}
    x['hbt'] = {c: g(X + 'HARI_BELUM_BERNOTA', t, 'c=' + c) for c in C}
    x['ak'] = {c: x['kap_c'][c] * x['hbt'][c] / D[t] for c in C}
    x['ditolak_rp'] = sum(v['vol'][(q, c)] * x['tk'][(q, c)] * x['dtl'][q] for q in Q for c in C)
    P[t] = x
muka = {c: s0(E + 'SALDO_MUKA', 'c=' + c) for c in C}
for i, t in enumerate(T):
    x = P[t]; x['muka0'] = dict(muka); x['akui'] = {}
    for c in C:
        x['akui'][c] = sum((P[u]['terima'][c] / g(X + 'MASA_MOBILISASI', u, 'c=' + c) for u in T[:i + 1]
                            if P[u]['terima'][c] and mi(t) < mi(u) + g(X + 'MASA_MOBILISASI', u, 'c=' + c)), F(0))
        muka[c] += x['terima'][c] - x['akui'][c]
    x['muka'] = dict(muka)

# ---- D. bahan (K-24..K-27)
def rtm(t, p, m): return g(X + 'PAKAI_BAHAN_HARI_RIG', t, f't={p}|m={m}')
def qm(t, q, m): return g(X + 'PAKAI_BAHAN_LAYANAN', t, f'q={q}|m={m}')
UT = {(t, p, m): V[t]['jual_t'][p] * rtm(t, p, m) for t in T for p in TP for m in M}
UQ = {(t, q, m): V[t]['vol_q'][q] * qm(t, q, m) for t in T for q in Q for m in M}
def pakai(t, m): return sum(UT[(t, p, m)] for p in TP) + sum(UQ[(t, q, m)] for q in Q)
BH = {t: {} for t in T}
for m in M:
    sq, sv = s0(E + 'STOK_UNIT', 'm=' + m), s0(E + 'SALDO_BAHAN', 'm=' + m)
    for i, t in enumerate(T):
        use, usen = pakai(t, m), pakai(nx(i), m); dio = g(X + 'HARI_STOK_BAHAN', t, 'm=' + m)
        target = usen * dio / D[t]; beli = max(F(0), use + target - sq)
        h = (g(X + 'HARGA_BAHAN_RP', t, 'm=' + m) + g(X + 'HARGA_BAHAN_USD', t, 'm=' + m) * g('L1.1.KURS', t)) * sk('BAHAN', t)
        brp = beli * h; avg = (sv + brp) / (sq + beli) if sq + beli else F(0); urp = use * avg
        BH[t][m] = dict(sq=sq, sv=sv, use=use, usen=usen, dio=dio, target=target, beli=beli, h=h, brp=brp, avg=avg, urp=urp, eq=sq + beli - use, ev=sv + brp - urp)
        sq, sv = BH[t][m]['eq'], BH[t][m]['ev']

# ---- H. SDM (K-50..K-58)
PRG = ['KES', 'JHT', 'JKK', 'JKM', 'JP']
SD = {t: {} for t in T}
thr = {k: s0('L1.9.UTANG_THR', 'k=' + k) for k in K}; bon = {k: s0('L1.9.UTANG_BONUS', 'k=' + k) for k in K}
assert all('BASIS_UPAH_CREW=BULANAN' in ATR[('t', p)] for p in TP)               # K-52: upah harian nol
for t in T:
    bln = int(t[-2:])
    for k in K:
        ix = 'k=' + k; hc = g('L1.9.HC_DASAR', t, ix) + g('L1.9.HC_KHUSUS', t, ix)
        dasar = (g('L1.9.GAJI_POKOK', t, ix) + g('L1.9.TUNJANGAN', t, ix)) * IUPAH[t] * sk('UPAH', t)
        gaji = hc * dasar * (1 + g('L1.9.LEMBUR_PCT', t, ix))
        th = hc * dasar * g('L1.9.FAKTOR_THR', t, ix) / 12; bo = hc * dasar * g('L1.9.FAKTOR_BONUS', t, ix) / 12
        bp = {}
        for n in PRG:
            bat = raw('L1.9.BATAS_' + n, t); bp[n] = hc * (min(dasar, F(bat)) if bat else dasar) * g('L1.9.TARIF_' + n, t)
        th0, bo0 = thr[k], bon[k]
        thb = th0 + th if bln == g('L1.9.BULAN_THR', t) else F(0); bob = bo0 + bo if bln == g('L1.9.BULAN_BONUS', t) else F(0)
        thr[k] += th - thb; bon[k] += bo - bob
        SD[t][k] = dict(hc=hc, dasar=dasar, gaji=gaji, thr=th, bon=bo, bp=bp, bpjs=S(bp), tot=gaji + th + bo + S(bp), th0=th0, thb=thb, tha=thr[k],
                        bo0=bo0, bob=bob, boa=bon[k], ug=gaji * g('L1.9.HARI_BAYAR_GAJI', t) / D[t], ub=S(bp) * g('L1.9.HARI_BAYAR_BPJS', t) / D[t])

# ---- I. aset tetap (K-60..K-63); J. sewa, biaya dibayar di muka
FA = {t: {} for t in T}; TUJ = {}
for a_ in A:
    ix = 'a=' + a_; TUJ[a_] = raw('L1.11.TUJUAN', '*', ix); umur = g('L1.11.UMUR', '*', ix); sisa = g('L1.11.NILAI_SISA', '*', ix)
    tgl, siap, lepas = (raw('L1.11.' + z, '*', ix) for z in ('TGL', 'BULAN_SIAP', 'BULAN_LEPAS'))
    h, ak, adp = (s0('L1.11.' + z, ix) for z in ('HARGA', 'AKUM', 'ADP'))
    assert h == g('L1.11.HARGA_AWAL', '*', ix) and ak == g('L1.11.AKUM_AWAL', '*', ix)
    for t in T:
        d_ = dict(h0=h, ak0=ak, adp0=adp, capex=g('L1.11.CAPEX', t, ix), hasil=g('L1.11.HASIL_JUAL', t, ix), peny=F(0), laba=F(0), pindah=F(0))
        adp += d_['capex']
        if siap == t: d_['pindah'] = adp; h += adp; adp = F(0)
        if lepas == t: d_['laba'] = d_['hasil'] - (h - ak); h = ak = F(0)
        else:
            m0 = tgl or siap
            if h and mi(m0) <= mi(t) < mi(m0) + umur: d_['peny'] = (h - sisa) / umur; ak += d_['peny']
        d_.update(h=h, ak=ak, adp=adp); FA[t][a_] = d_
ix = 'l=' + SEWA; MULAI = raw('L1.12.MULAI_SEWA', '*', ix); MASA = int(g('L1.12.MASA_SEWA', '*', ix)); RS = g('L1.12.DISKONTO', '*', ix) / 12
assert raw('L1.12.TUJUAN_SEWA', '*', ix) == 'PABRIK'
BYR = g('L1.12.BAYAR_SEWA', MULAI, ix); PV = sum(BYR / (1 + RS) ** j for j in range(MASA))
LS = {}; li, ro = s0('L1.12.LIAB_SEWA', ix), s0('L1.12.ROU', ix)
for t in T:
    d_ = dict(li0=li, tambah=PV if t == MULAI else F(0), bunga=li * RS, bayar=g('L1.12.BAYAR_SEWA', t, ix), peny=PV / MASA if mi(MULAI) <= mi(t) < mi(MULAI) + MASA else F(0))
    li += d_['tambah'] + d_['bunga'] - d_['bayar']; ro += d_['tambah'] - d_['peny']
    d_.update(li=li, ro=ro, pokok=d_['bayar'] - d_['bunga']); LS[t] = d_
PP = {}; pre0 = pre = s0('L1.12.PREPAID_SALDO'); mm = g('L1.12.MASA_MANFAAT')
for i, t in enumerate(T):
    am = (pre0 / mm if i < mm else F(0)) + sum((g('L1.12.PREPAID_BAYAR', u) / mm for u in T[:i + 1] if i - T.index(u) < mm), F(0))
    PP[t] = dict(awal=pre, bayar=g('L1.12.PREPAID_BAYAR', t), amort=am); pre += PP[t]['bayar'] - am; PP[t]['akhir'] = pre

# ---- E. pool dan beban pokok (K-29..K-38)
G1, G2, G3, G4, G5, G6, G7, G8, G9, G10 = G
BAS = {G1: 'jo', G2: 'jo', G3: 'ja', G4: 'ja', G5: 'jual_t', G6: 'ja', G7: 'luas', G8: 'luas', G9: 'jual_t', G10: 'ja'}
PID = {G4: E + 'POOL_LISTRIK_DASAR', G5: E + 'POOL_AIR_DASAR', G6: X + 'PEML_RIG_RUTIN', G7: X + 'BIAYA_MOBILISASI', G8: X + 'CAMP_KEAMANAN',
       G9: X + 'INSPEKSI_SERTIFIKASI', G10: X + 'ASURANSI_RIG'}
TID = {G4: E + 'POOL_LISTRIK_TARIF', G5: E + 'POOL_AIR_TARIF', G6: E + 'POOL_PEML_ALAT_TARIF'}
CO = {}
for t in T:
    v = V[t]; I = IINF[t]; o = {}; por = g(X + 'PORSI_BERSAMA_RIG', t)
    en = {g_: sk('ENERGI', t) if g_ == G4 else F(1) for g_ in G}
    pp = sum(FA[t][a_]['peny'] for a_ in A if TUJ[a_] == 'PABRIK') + LS[t]['peny']
    o['pool'] = {G1: SD[t]['TIDAK_LANGSUNG']['tot'] * por, G2: SD[t]['STAF_PABRIK']['tot'] * por, G3: pp * por,
                 **{g_: g(PID[g_], t) * I * en[g_] for g_ in PID}}
    o['gerak'] = {g_: g(TID[g_], t) * S(v[BAS[g_]]) * I * en[g_] for g_ in TID}
    o['var'] = {g_: o['pool'][g_] * g(E + 'POOL_VAR_PCT', t, 'g=' + g_) for g_ in G}
    o['tet'] = {g_: o['pool'][g_] - o['var'][g_] for g_ in G}
    o['srp'] = {g_: o['tet'][g_] * v['fs'] for g_ in G}
    o['nol'] = [g_ for g_ in G if S(v[BAS[g_]]) == 0]
    o['idle1'] = sum(o['tet'][g_] - o['srp'][g_] for g_ in G)                    # tetap tak terserap, sepuluh pool
    o['idle2'] = sum(o['var'][g_] + o['srp'][g_] for g_ in o['nol'])             # pool berbasis nol
    o['idle'] = o['idle1'] + o['idle2']
    o['alok'] = {(g_, p): (o['var'][g_] + o['srp'][g_]) * v[BAS[g_]][p] / S(v[BAS[g_]]) if g_ not in o['nol'] else F(0) for g_ in G for p in TP}
    o['gt'] = {p: sum(o['gerak'][g_] * v[BAS[g_]][p] / S(v[BAS[g_]]) for g_ in TID) for p in TP}
    o['al_t'] = {p: sum(o['alok'][(g_, p)] for g_ in G) for p in TP}
    o['ovh'] = {p: o['al_t'][p] + o['gt'][p] for p in TP}
    o['upah'] = {p: SD[t]['LANGSUNG']['tot'] * por * v['jo'][p] / S(v['jo']) for p in TP}
    o['bh_t'] = {(p, m): UT[(t, p, m)] * BH[t][m]['avg'] for p in TP for m in M}
    o['bt'] = {p: sum(o['bh_t'][(p, m)] for m in M) for p in TP}
    o['hpp_t'] = {p: o['bt'][p] + o['upah'][p] + o['ovh'][p] for p in TP}
    o['hpp_q'] = {q: sum(UQ[(t, q, m)] * BH[t][m]['avg'] for m in M) for q in Q}
    o['hpp'] = S(o['hpp_t']) + S(o['hpp_q']) + o['idle']
    o['tunai'] = sum(o['pool'][g_] for g_ in PID) + S(o['gerak'])                # K-38
    CO[t] = o

# ---- F..N. beban, pajak, modal kerja, kas, neraca
GAN = ['SEWA_KANTOR', 'UTIL_KANTOR', 'KOMUNIKASI', 'ATK', 'PERJALANAN', 'PROFESIONAL', 'IZIN', 'ASURANSI', 'TI', 'PEML_KANTOR', 'REPRESENTASI', 'SUMBANGAN', 'BANK', 'LAIN_UMUM']
R = {}
fx = {f: s0('L1.12.PINJAMAN', 'f=' + f) for f in FAS}
st = dict(kas=s0('L1.15.KAS'), piut=sum(s0('L1.14.PIUTANG', 'c=' + c) for c in C), ck=sum(s0('L1.14.CKPN_SALDO', 'c=' + c) for c in C),
          ak=sum(s0(E + 'ASET_KONTRAK', 'c=' + c) for c in C), akr=s0('L1.12.AKRUAL'), ub=s0('L1.14.UTANG_BAHAN'), ul=s0('L1.14.UTANG_LAIN'),
          imb=s0('L1.9.LIAB_IMBALAN'), ppn=s0('L1.13.SALDO_PPN'), pph=s0('L1.13.UTANG_PPH'), prov=s0('L1.12.PROVISI'), dta=s0('L1.13.PAJAK_TANGGUHAN_SALDO'),
          ki=fx[KI], rk=fx[RK], modal=s0('L1.13.MODAL'), sl=s0('L1.13.SALDO_LABA'), oci=s0('L1.13.AKUM_OCI'),
          ug=sum(s0('L1.9.UTANG_GAJI', 'k=' + k) for k in K), ubp=sum(s0('L1.9.UTANG_BPJS', 'k=' + k) for k in K),
          thr=sum(s0('L1.9.UTANG_THR', 'k=' + k) for k in K), bon=sum(s0('L1.9.UTANG_BONUS', 'k=' + k) for k in K),
          pers=sum(s0(E + 'SALDO_BAHAN', 'm=' + m) for m in M), muka=S(P[T[0]]['muka0']), pre=pre0,
          dep=sum(s0(E + 'SALDO_DEPOSIT', 'c=' + c) for c in C))
assert st['dep'] == 0
def f_mka(z): return z['piut'] - z['ck'] + z['pers'] + z['ak'] + z['pre']
def f_mkl(z): return z['ub'] + z['ul'] + z['akr'] + z['thr'] + z['ug'] + z['ubp'] + z['bon'] + z['imb'] + z['pph'] + z['ppn'] + z['prov'] + z['muka']
fa0 = sum(FA[T[0]][a_]['h0'] - FA[T[0]][a_]['ak0'] + FA[T[0]][a_]['adp0'] for a_ in A)
OPEN = dict(mka=f_mka(st), mkl=f_mkl(st), aset=st['kas'] + f_mka(st) + fa0 + st['dta'], liab=f_mkl(st) + st['ki'] + st['rk'], ek=st['modal'] + st['sl'] + st['oci'], fa=fa0, st=dict(st))
assert OPEN['aset'] == OPEN['liab'] + OPEN['ek'] and sum(TB0.values()) == 0
lsp_k = kor_k = ytd = F(0); st['mka'], st['mkl'] = OPEN['mka'], OPEN['mkl']
for t in T:
    x = P[t]; o = CO[t]; I = IINF[t]; d = D[t]; z = {}
    ppn = g('L1.13.TARIF_PPN', t); pm = g('L1.13.PORSI_PPN_MASUKAN', t)
    kena = {c: g('L1.13.PORSI_KENA_PPN', t, 'c=' + c) for c in C}
    assert all(g(n_, t, 'c=' + c) == 0 for n_ in ('L1.8.KIRIM_UNIT', 'L1.8.KOMISI_PCT') for c in C)      # K-40, K-41 nol
    z['promosi'] = g('L1.8.PROMOSI_DASAR', t) * I
    z['listing'] = sum(g('L1.8.LISTING', t, 'c=' + c) for c in C); z['khusus'] = sum(g(E + 'BEBAN_JUAL_LAIN', t, 'c=' + c) for c in C)
    z['dso'] = {c: g('L1.14.DSO', t, 'c=' + c) for c in C}; z['ckp'] = {c: g('L1.14.CKPN_PCT', t, 'c=' + c) for c in C}
    z['piut_c'] = {c: (x['neto_c'][c] - x['akui'][c]) * (1 + kena[c] * ppn) * z['dso'][c] / d for c in C}
    z['ck_c'] = {c: z['piut_c'][c] * z['ckp'][c] for c in C}
    z['piut'], z['ck'] = S(z['piut_c']), S(z['ck_c']); z['bck'] = z['ck'] - st['ck']
    pn = {u: sum(FA[t][a_]['peny'] for a_ in A if TUJ[a_] == u) for u in ('PABRIK', 'JUAL', 'UMUM')}; z['pn'] = pn
    z['bj'] = z['promosi'] + z['listing'] + SD[t]['JUAL']['tot'] + pn['JUAL'] + z['bck'] + z['khusus']
    z['ga'] = {n_: g(f'L1.10.{n_}_DASAR', t, 'd=' + DEPT) * I for n_ in GAN}; z['gat'] = S(z['ga'])
    z['imbal'] = g('L1.9.IMBALAN_KERJA', t); z['bersama'] = g('L1.18.BIAYA_BERSAMA', t) * g('L1.18.PORSI_ENTITAS', t)
    z['bu'] = z['gat'] + SD[t]['UMUM']['tot'] + pn['UMUM'] + z['imbal'] + PP[t]['amort'] + z['bersama']
    z['laba_lepas'] = sum(FA[t][a_]['laba'] for a_ in A); z['lain_in'] = g('L1.15.LAIN_LAIN', t); z['pvb'], z['pvp'] = g('L1.12.PROVISI_BEBAN', t), g('L1.12.PROVISI_PAKAI', t)
    z['lain'] = z['laba_lepas'] + z['lain_in'] - z['pvb']
    z['ebit'] = x['pend'] - o['hpp'] - z['bj'] - z['bu'] + z['lain']
    z['peny'] = S(pn) + LS[t]['peny']
    z['bki'], z['brk'] = st['ki'] * g('L1.12.BUNGA_PCT', t, 'f=' + KI) / 12, st['rk'] * g('L1.12.BUNGA_PCT', t, 'f=' + RK) / 12
    z['pbunga'] = g('L1.15.PDPT_BUNGA', t); z['keu'] = z['bki'] + z['brk'] + LS[t]['bunga'] - z['pbunga']
    z['lsp'] = z['ebit'] - z['keu']; lsp_k += z['lsp']; kor_k += g('L1.13.KOREKSI', t)
    z['pkp'] = lsp_k + kor_k - g('L1.13.RUGI_FISKAL_AWAL'); y = max(F(0), z['pkp']) * g('L1.13.TARIF_PPH', t); z['ytd'] = y; z['kini'] = y - ytd; ytd = y
    z['dta'] = g('L1.13.PAJAK_TANGGUHAN_SALDO', t); z['tgh'] = st['dta'] - z['dta']
    z['lb'] = z['lsp'] - z['kini'] - z['tgh']; z['ukur'] = g('L1.9.UKUR_ULANG', t); z['oci_a'] = -z['ukur']; z['lk'] = z['lb'] + z['oci_a']; z['oci'] = st['oci'] + z['oci_a']
    z['dk'] = {c: (x['neto_c'][c] - x['akui'][c] + x['terima'][c]) * kena[c] for c in C}; z['ppnk'] = S(z['dk']) * ppn
    z['beli'] = sum(BH[t][m]['brp'] for m in M); z['dl'] = z['gat'] + o['tunai'] + z['promosi'] + z['listing'] + z['khusus']
    z['capex'] = sum(FA[t][a_]['capex'] for a_ in A); z['ppnm'] = (z['beli'] + z['dl'] + z['capex']) * ppn * pm
    z['setor'] = max(F(0), st['ppn']); z['ppn'] = st['ppn'] + z['ppnk'] - z['ppnm'] - z['setor']
    z['p25'], z['p29'] = g('L1.13.PPH25', t), g('L1.13.BAYAR_PPH29', t); z['pph'] = st['pph'] + z['kini'] - z['p25'] - z['p29']
    br = 1 + ppn * pm; z['ub'] = z['beli'] * br * g('L1.14.DPO_BAHAN', t) / d; z['ul'] = z['dl'] * br * g('L1.14.DPO_LAIN', t) / d
    z['akr'] = (z['gat'] + o['tunai']) * g('L1.12.HARI_AKRUAL', t) / d; z['pes'] = g('L1.9.BAYAR_PESANGON', t); z['imb'] = st['imb'] + z['imbal'] - z['pes'] + z['ukur']
    z['prov'] = st['prov'] + z['pvb'] - z['pvp']; z['pers'] = sum(BH[t][m]['ev'] for m in M); z['ak'] = S(x['ak']); z['muka'] = S(x['muka']); z['pre'] = PP[t]['akhir']
    for n_, s_ in (('thr', 'tha'), ('bon', 'boa'), ('ug', 'ug'), ('ubp', 'ub')): z[n_] = sum(SD[t][k][s_] for k in K)
    z['mka'], z['mkl'] = f_mka(z), f_mkl(z)
    z['op'] = z['lb'] + z['peny'] + z['tgh'] - z['laba_lepas'] - (z['mka'] - st['mka']) + (z['mkl'] - st['mkl']) - z['ukur']
    z['hasil'] = sum(FA[t][a_]['hasil'] for a_ in A); z['inv'] = z['hasil'] - z['capex']
    z['cair'], z['ang'] = g('L1.12.CAIR', t, 'f=' + KI), g('L1.12.ANGSURAN', t, 'f=' + KI); z['div'] = g('L1.13.DIVIDEN', t); z['smodal'] = g('L1.13.SETOR_MODAL', t)
    z['fin0'] = z['cair'] - z['ang'] - LS[t]['pokok'] + z['smodal'] - z['div']
    z['kpre'] = st['kas'] + z['op'] + z['inv'] + z['fin0']; km, pl = g('L1.12.KAS_MIN', t), g('L1.12.PLAFON', t, 'f=' + RK)
    z['rv'] = min(km - z['kpre'], pl - st['rk']) if z['kpre'] < km else -min(z['kpre'] - km, st['rk'])
    z['fin'] = z['fin0'] + z['rv']; z['kas'] = z['kpre'] + z['rv']; z['neto'] = z['op'] + z['inv'] + z['fin']
    # kas metode langsung (hitungan silang terpisah)
    z['masuk'] = sum((x['neto_c'][c] - x['akui'][c] + x['terima'][c]) * (1 + kena[c] * ppn) for c in C) - (z['piut'] - st['piut']) - (z['ak'] - st['ak']) + z['hasil'] + z['pbunga'] + z['lain_in']
    z['sdm'] = sum(SD[t][k]['gaji'] + SD[t][k]['bpjs'] + SD[t][k]['thb'] + SD[t][k]['bob'] for k in K) - (z['ug'] - st['ug']) - (z['ubp'] - st['ubp'])
    z['keluar'] = ((z['beli'] + z['dl'] + z['capex']) * br - (z['ub'] - st['ub']) - (z['ul'] - st['ul']) - (z['akr'] - st['akr']) + z['bersama'] + z['sdm'] + z['pes'] + z['pvp']
                   + PP[t]['bayar'] + LS[t]['bayar'] + z['bki'] + z['brk'] + z['ang'] - z['cair'] + z['setor'] + z['p25'] + z['p29'] + z['div'] - z['smodal'])
    z['kas_l'] = st['kas'] + z['masuk'] - z['keluar'] + z['rv']
    z['ki'], z['rk'] = st['ki'] + z['cair'] - z['ang'], st['rk'] + z['rv']; z['modal'] = st['modal'] + z['smodal']; z['sl'] = st['sl'] + z['lb'] - z['div']
    for n_ in ('h', 'ak', 'adp'): z['fa_' + n_] = sum(FA[t][a_][n_] for a_ in A)
    z['aset'] = z['kas'] + z['mka'] + z['fa_h'] - z['fa_ak'] + z['fa_adp'] + LS[t]['ro'] + z['dta']
    z['liab'] = z['mkl'] + z['ki'] + z['rk'] + LS[t]['li']; z['ek'] = z['modal'] + z['sl'] + z['oci']
    z['st0'] = dict(st); st = {**st, **{n_: z[n_] for n_ in st if n_ in z}}; R[t] = z

def periksa():
    o_ = []
    for t in T:
        z, v, o, x = R[t], V[t], CO[t], P[t]
        def ck(n_, a_, b_): o_.append((t, n_, a_ - b_))
        ck('aset = liabilitas + ekuitas', z['aset'], z['liab'] + z['ek']); ck('kas akhir = kas awal + arus bersih', z['kas'], z['st0']['kas'] + z['neto'])
        ck('kas tidak langsung = kas langsung', z['kas'], z['kas_l'])
        ck('pool dasar = alokasi + menganggur', S(o['pool']), S(o['al_t']) + o['idle']); ck('gerak habis ke kelas', S(o['gerak']), S(o['gt']))
        ck('menganggur = p7 + p8 + (1-fs) x tetap 8 pool lain', o['idle'], o['pool'][G7] + o['pool'][G8] + (1 - v['fs']) * sum(o['tet'][g_] for g_ in G if g_ not in (G7, G8)))
        ck('SDM langsung = upah kelas', SD[t]['LANGSUNG']['tot'], S(o['upah'])); ck('bahan dipakai = bahan kelas + lini', sum(BH[t][m]['urp'] for m in M), S(o['bt']) + S(o['hpp_q']))
        ck('terjual + ditolak = diminta', S(v['jual']) + S(v['tolak']), S(v['minta']))
        ck('beban pokok = semua biaya operasi', o['hpp'], sum(BH[t][m]['urp'] for m in M) + sum(SD[t][k]['tot'] for k in ('LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK')) + z['pn']['PABRIK'] + LS[t]['peny'] + o['tunai'])
        for m in M: h = BH[t][m]; ck('mutasi ' + m, h['ev'], h['eq'] * h['avg'])
        for c in C: ck('mutasi muka ' + c, x['muka'][c], x['muka0'][c] + x['terima'][c] - x['akui'][c])
    return o_
if __name__ == '__main__':
    for t in T:
        z, v, o, x = R[t], V[t], CO[t], P[t]; q = lambda d_: {k_: float(round(w_, 3)) for k_, w_ in d_.items()}
        print('==', t, 'kap', q(v['kap']), 'util', v['util'], 'fs', float(v['fs']), 'vol', q(v['vol_q']))
        for n_ in ('kap_c', 'lay_c', 'terima', 'akui', 'muka', 'ak'): print('  ', n_, q(x[n_]))
        print('   hpp_t', q(o['hpp_t']), 'q', q(o['hpp_q']), 'idle', float(o['idle']), 'hpp', rnd(o['hpp']), 'pend', rnd(x['pend']))
        for n_ in 'bj bu lain ebit keu lsp ytd kini lb ppnk ppnm ppn pph op inv fin0 kpre rv rk kas kas_l aset liab ek'.split(): print('  ', n_, f'{rnd(z[n_]):,}')
    pr = periksa(); print(len(pr), 'periksa; gagal:', [(a_, b_, float(c_)) for a_, b_, c_ in pr if c_])
    print('isian tak terpakai:', sorted({(k_[0]) for k_ in set(IS) - DIPAKAI})); print('saldo tak terpakai:', set(SA) - SA_PAKAI)
    print('PV', float(PV), 'aset awal', OPEN['aset'], 'liab', OPEN['liab'])
