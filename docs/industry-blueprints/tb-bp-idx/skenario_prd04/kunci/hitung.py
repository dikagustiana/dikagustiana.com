# Hitung tangan KUNCI PRD-04 (penyusun kunci), langsung dari KEBIJAKAN.md PRD-04 dan masukan/ apa adanya.
# Tidak membaca registry, mesin, paket, atau tertutup. Presisi penuh (Fraction); pembulatan hanya saat menulis.
import csv, math
from fractions import Fraction as F

OUT = '/home/claude/backtest/PRD-04'
MAS = OUT + '/masukan'

# ------------------------------------------------------------------ baca masukan
def rd(path): return list(csv.DictReader(open(path, encoding='utf-8')))
def key(idx): return frozenset(tuple(kv.split('=', 1)) for kv in idx.split('|')) if idx else frozenset()
def num(v):
    try: return F(v)
    except (ValueError, ZeroDivisionError): return v

PER = rd(MAS + '/periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ISI = {}
for r in rd(MAS + '/isian.csv'):
    ISI.setdefault(r['id'], {}).setdefault(key(r['indeks']), {})[r['periode']] = num(r['nilai'])
SA = {}
for r in rd(MAS + '/saldo_awal.csv'):
    SA[(r['id'], key(r['indeks']))] = F(r['nilai'])
TB0 = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}
ANG = rd(MAS + '/anggota.csv')
def members(d, lk): return [r['anggota'] for r in ANG if r['dimensi'] == d and r['lingkup'] == lk]

def g(id_, t=None, **kw):
    """nilai isian; kosong = 0 (K-04). kw: dimensi=anggota."""
    d = ISI.get(id_, {}).get(frozenset(kw.items()))
    if not d: return F(0)
    if t is not None and t in d: return d[t]
    if '*' in d: return d['*']
    return F(0)
def has(id_, t=None, **kw):
    d = ISI.get(id_, {}).get(frozenset(kw.items()))
    return bool(d) and ((t in d) or ('*' in d))
def sa(id_, **kw): return SA.get((id_, frozenset(kw.items())), F(0))

C = members('c', 'L1')
P3 = members('p', 'E3'); S3 = members('s', 'E3'); M3 = members('m', 'E3'); J3 = members('j', 'E3')
B3 = members('b', 'E3'); G = members('g', 'E3')
P2 = members('p', 'E2'); S2 = members('s', 'E2'); M2 = members('m', 'E2'); J2 = members('j', 'E2')
assert members('g', 'E2') == G
K = members('k', 'L1'); A = members('a', 'L1'); FAS = members('f', 'L1'); SEWA = members('l', 'L1')[0]
DEPT = members('d', 'L1')[0]
KRIM = B3[0]
ATTR = {(r['dimensi'], r['lingkup'], r['anggota']): r['atribut'] for r in ANG}
BASIS3 = {s: ATTR[('s', 'E3', s)].split('=')[1] for s in S3}
BASIS2 = {s: ATTR[('s', 'E2', s)].split('=')[1] for s in S2}
for s in S3: assert g('L2.E3.BASIS_UPAH', s=s) == BASIS3[s]
for s in S2: assert g('L2.E2.BASIS_UPAH', s=s) == BASIS2[s]
TUJ = {a: g('L1.11.TUJUAN', a=a) for a in A}

def ti(t): return T.index(t)
def nxt(t): return T[ti(t) + 1] if ti(t) < len(T) - 1 else t   # K-03
def mi(ym): y, m = str(ym).split('-'); return int(y) * 12 + int(m) - 1
def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())

# ------------------------------------------------------------------ A. konvensi
HK = {t: DAYS[t] - g('L1.1.HARI_LIBUR', t) for t in T}          # K-05
IINF, IUPAH = {}, {}
a_, b_ = F(1), F(1)
for t in T:
    a_ *= 1 + g('L1.1.INFLASI', t); b_ *= 1 + g('L1.1.NAIK_UPAH', t)
    IINF[t], IUPAH[t] = a_, b_                                    # K-07
SK = {k: {t: g('L1.17.SKEN_' + k, t) for t in T} for k in ['VOL', 'HARGA', 'BAHAN', 'ENERGI', 'UPAH']}   # K-08 (kosong)
TPPN = {t: g('L1.13.TARIF_PPN', t) for t in T}
PMASUK = {t: g('L1.13.PORSI_PPN_MASUKAN', t) for t in T}
PB3 = g('L3.PRD04.PORSI_BERSAMA_E3'); PB2 = g('L3.PRD04.PORSI_BERSAMA_E2')   # K-141
TARIF_JAM = g('L1.9.TARIF_JAM_HARIAN')

# ================================================================== E3: susu
# --- K-10..K-14 pendapatan
REV3 = {t: {} for t in T}
for t in T:
    for p in P3:
        for c in C:
            v = g('L2.E3.VOL_JUAL', t, p=p, c=c) * (1 + SK['VOL'][t])
            h = g('L2.E3.HARGA', t, p=p, c=c) * (1 + SK['HARGA'][t])
            kot = v * h
            pot = kot * g('L3.PRD04.TRADE_E3', t, c=c)
            kl = kot * g('L2.E3.KLAIM_PCT', t, p=p, c=c)
            ret = (kot - pot) * g('L3.PRD04.RETUR_E3', t, p=p, c=c)
            REV3[t][(p, c)] = dict(v=v, h=h, kot=kot, pot=pot, kl=kl, ret=ret, neto=kot - pot - kl - ret)
PINT3 = {c: g('L2.E3.PORSI_INTERNAL', c=c) for c in C}
PINT2 = {c: g('L2.E2.PORSI_INTERNAL', c=c) for c in C}

# --- K-21 rendemen
REND3 = {}
for p in P3:
    REND3[(p, S3[0])] = 1 - g('L3.PRD04.KRIM_PCT', p=p) - g('L3.PRD04.SUSUT_STD', p=p)
    REND3[(p, S3[1])] = 1 - g('L3.PRD04.LOSS_PANAS', p=p)
    REND3[(p, S3[2])] = 1 - g('L3.PRD04.LOSS_ISI_E3', p=p) - g('L3.PRD04.FLUSH_CIP_E3', p=p)
    REND3[(p, S3[3])] = 1 - g('L3.PRD04.BATCH_GAGAL_E3', p=p)
def jm3(p, s):
    if s == S3[1]: return g('L3.PRD04.JAM_PANAS', p=p)
    if s == S3[2]: return g('L3.PRD04.JAM_ISI_E3', p=p)
    return g('L2.E3.JAM_MESIN_UNIT', p=p, s=s)
def jo3(p, s): return g('L3.PRD04.JAM_ORANG_E3', p=p, s=s)
def henti3(s): return g('L3.PRD04.HENTI_ISI_E3') if s == S3[2] else g('L2.E3.HENTI_PCT', s=s)

# --- K-23 rencana barang jadi E3 + alur liter
jual3 = {t: {p: sum(REV3[t][(p, c)]['v'] for c in C) for p in P3} for t in T}
PR3 = {t: {} for t in T}
for p in P3:
    awal = sa('L2.E3.STOK_JADI_UNIT', p=p)
    for t in T:
        target = jual3[nxt(t)][p] * g('L2.E3.DIO_JADI', p=p) / DAYS[t]
        hapus = awal * g('L3.PRD04.KEDALUWARSA_E3', p=p)
        prod = max(F(0), jual3[t][p] + target + hapus - awal)
        akhir = awal + prod - jual3[t][p] - hapus
        uin, uout = {}, {}
        for k_, s in enumerate(S3):
            hk = F(1)
            for s2 in S3[k_:]: hk *= REND3[(p, s2)]
            uin[s] = prod / hk; uout[s] = uin[s] * REND3[(p, s)]
        PR3[t][p] = dict(awal=awal, jual=jual3[t][p], target=target, hapus=hapus, prod=prod, akhir=akhir,
                         uin=uin, uout=uout, inp=uin[S3[0]], krim=uin[S3[0]] * g('L3.PRD04.KRIM_PCT', p=p))
        awal = akhir

# --- K-20, K-22, K-22a kapasitas E3
CAP3 = {}
for t in T:
    avail = {s: HK[t] * g('L2.E3.SHIFT', s=s) * g('L2.E3.JAM_SHIFT', s=s) * g('L2.E3.LINI', s=s) * (1 - henti3(s)) for s in S3}
    jm_s = {s: sum(PR3[t][p]['uin'][s] * jm3(p, s) for p in P3) for s in S3}
    util = {s: (jm_s[s] / avail[s] if avail[s] else F(0)) for s in S3}
    umax = max(util.values())
    jm_p = {p: sum(PR3[t][p]['uin'][s] * jm3(p, s) for s in S3) for p in P3}
    jo_p = {p: sum(PR3[t][p]['uin'][s] * jo3(p, s) for s in S3) for p in P3}
    shift, biaya_shift, kurang, jps = {}, {}, {}, {}
    for s in S3:
        jps[s] = HK[t] * g('L2.E3.JAM_SHIFT', s=s) * g('L2.E3.LINI', s=s) * (1 - henti3(s))
        kurang[s] = max(F(0), jm_s[s] - avail[s])
        cad = g('L2.E3.SHIFT_CADANGAN', s=s)
        shift[s] = min(cad, math.ceil(kurang[s] / jps[s])) if (cad and jps[s]) else 0
        biaya_shift[s] = shift[s] * g('L2.E3.BIAYA_SHIFT_DASAR', s=s) * IUPAH[t] * (1 + SK['UPAH'][t])
    fs = min(F(1), umax / g('L3.PRD04.KAP_NORMAL_E3'))           # K-31
    CAP3[t] = dict(avail=avail, jm_s=jm_s, util=util, umax=umax, jm_p=jm_p, jo_p=jo_p, shift=shift,
                   biaya_shift=biaya_shift, kurang=kurang, jps=jps, fs=fs,
                   jm_tot=sum(jm_p.values()), jo_tot=sum(jo_p.values()))

# --- K-33 butir 1: upah harian dan borongan E3
UV3 = {}
for t in T:
    tot = F(0); per = {}
    for p in P3:
        v = F(0)
        for s in S3:
            if BASIS3[s] == 'JAM': v += PR3[t][p]['uin'][s] * jo3(p, s) * TARIF_JAM
            elif BASIS3[s] == 'BORONG': v += PR3[t][p]['uout'][s] * g('L2.E3.TARIF_BORONG', s=s)
        per[p] = v * IUPAH[t] * (1 + SK['UPAH'][t]); tot += per[p]
    UV3[t] = dict(per=per, tot=tot, shift=sum(CAP3[t]['biaya_shift'].values()))

# --- K-25 harga susu, K-24 pemakaian, K-26/27 pembelian dan rata-rata
SUSU = M3[0]
HSL = {t: g('L3.PRD04.HARGA_PADATAN', t) * (g('L3.PRD04.LEMAK') + g('L3.PRD04.SNF')) * g('L3.PRD04.BJ_SUSU')
          - g('L3.PRD04.POTONGAN_MUTU', t) for t in T}
def harga3(m, t):
    if m == SUSU:
        s_ = g('L3.PRD04.SUSUT_TERIMA_E3')
        return (HSL[t] / (1 - s_) if (1 - s_) else F(0)) * (1 + SK['BAHAN'][t])
    return g('L2.E3.HARGA_LOKAL', t, m=m) * (1 + SK['BAHAN'][t])
RES3 = {}   # (p, m) -> ('MASUK'|'KELUAR', koef)
for p in P3:
    RES3[(p, M3[0])] = ('MASUK', g('L2.E3.RESEP_MASUK', p=p, m=M3[0]))
    RES3[(p, M3[1])] = ('MASUK', g('L3.PRD04.KULTUR_E3', p=p))
    RES3[(p, M3[2])] = ('MASUK', g('L3.PRD04.PERISA_E3', p=p))
    RES3[(p, M3[3])] = ('KELUAR', g('L3.PRD04.KEMASAN_E3', p=p))
    RES3[(p, M3[4])] = ('KELUAR', g('L3.PRD04.KARTON_E3', p=p))
def use3(t, p, m):
    jalur, k_ = RES3[(p, m)]
    base = PR3[t][p]['inp'] * k_ if jalur == 'MASUK' else PR3[t][p]['prod'] * k_
    return base * (1 + g('L3.PRD04.SELISIH_PAKAI_E3', m=m))
USE3 = {t: {(p, m): use3(t, p, m) for p in P3 for m in M3} for t in T}
BH3 = {t: {} for t in T}
for m in M3:
    sq, sv = sa('L2.E3.STOK_UNIT', m=m), sa('L2.E3.SALDO_BAHAN', m=m)
    for t in T:
        use = sum(USE3[t][(p, m)] for p in P3)
        use_n = sum(USE3[nxt(t)][(p, m)] for p in P3)
        target = use_n * g('L3.PRD04.HARI_STOK_E3', m=m) / DAYS[t]
        beli = max(F(0), use + target - sq)
        h = harga3(m, t); beli_rp = beli * h
        avg = (sv + beli_rp) / (sq + beli) if (sq + beli) else F(0)
        use_rp = use * avg
        BH3[t][m] = dict(sq=sq, sv=sv, use=use, target=target, beli=beli, h=h, beli_rp=beli_rp, avg=avg, use_rp=use_rp,
                         eq=sq + beli - use, ev=sv + beli_rp - use_rp)
        sq, sv = sq + beli - use, sv + beli_rp - use_rp

# --- K-28 energi E3 (liter MASUK tahap)
def eu3(p, s, j):
    if s == S3[1]:
        return {'uap': g('L3.PRD04.UAP_E3', p=p), 'listrik': g('L3.PRD04.LISTRIK_E3', p=p),
                'pendingin': g('L3.PRD04.PENDINGIN_E3', p=p)}[j]
    return g('L2.E3.ENERGI_UNIT', p=p, s=s, j=j)
EN3 = {t: {p: sum(PR3[t][p]['uin'][s] * eu3(p, s, j) * g('L3.PRD04.HARGA_ENERGI_E3', j=j) for s in S3 for j in J3)
              * IINF[t] * (1 + SK['ENERGI'][t]) for p in P3} for t in T}

# --- K-23a/b krim
KR3 = {}
sq, sv = sa('L2.E3.STOK_IKUTAN_UNIT', b=KRIM), sa('L2.E3.SALDO_IKUTAN', b=KRIM)
BKRIM = g('L3.PRD04.BIAYA_KRIM_PCT')
for t in T:
    hk_ = g('L3.PRD04.HARGA_KRIM', t) * (1 + SK['HARGA'][t])
    nrv = hk_ * (1 - BKRIM)
    terbentuk = sum(PR3[t][p]['krim'] for p in P3)
    terbentuk_n = sum(PR3[nxt(t)][p]['krim'] for p in P3)
    target = terbentuk_n * g('L2.E3.DIO_IKUTAN', b=KRIM) / DAYS[t]
    jual = max(F(0), sq + terbentuk - target)
    masuk = terbentuk * nrv
    avg = (sv + masuk) / (sq + terbentuk) if (sq + terbentuk) else F(0)
    hpp = jual * avg
    kredit = {p: PR3[t][p]['krim'] * nrv for p in P3}
    pdpt = jual * hk_
    KR3[t] = dict(harga=hk_, nrv=nrv, terbentuk=terbentuk, target=target, jual=jual, masuk=masuk, avg=avg, hpp=hpp,
                  kredit=kredit, pdpt=pdpt, beban=pdpt * BKRIM, sq=sq, sv=sv, eq=sq + terbentuk - jual, ev=sv + masuk - hpp)
    sq, sv = KR3[t]['eq'], KR3[t]['ev']

# ================================================================== E2: minuman
REV2 = {t: {} for t in T}
for t in T:
    for p in P2:
        for c in C:
            v = g('L2.E2.VOL_JUAL', t, p=p, c=c) * (1 + SK['VOL'][t])
            h = g('L2.E2.HARGA', t, p=p, c=c) * (1 + SK['HARGA'][t])
            kot = v * h
            pot = kot * g('L3.PRD04.TRADE_E2', t, c=c)
            kl = kot * g('L2.E2.KLAIM_PCT', t, p=p, c=c)
            ret = (kot - pot) * g('L3.PRD04.RETUR_E2', t, p=p, c=c)
            REV2[t][(p, c)] = dict(v=v, h=h, kot=kot, pot=pot, kl=kl, ret=ret, neto=kot - pot - kl - ret)

# --- K-121, K-121a rute & reject
LEWAT = {(p, s): g('L2.E2.TIDAK_LEWAT', p=p, s=s) != 'YA' for p in P2 for s in S2}
REJ2 = {}
for p in P2:
    REJ2[(p, S2[0])] = g('L3.PRD04.REJECT_CAMPUR_E2', p=p)
    REJ2[(p, S2[1])] = g('L3.PRD04.LOSS_ISI_E2', p=p) + g('L3.PRD04.FLUSH_CIP_E2', p=p)
    REJ2[(p, S2[2])] = g('L3.PRD04.BATCH_GAGAL_E2', p=p)
def fh2(p, k_):
    f_ = F(1)
    for s in S2[k_:]:
        if LEWAT[(p, s)]: f_ *= 1 - REJ2[(p, s)]
    return f_
def jm2(p, s): return g('L3.PRD04.JAM_ISI_E2', p=p) if s == S2[1] else g('L2.E2.JAM_MESIN_UNIT', p=p, s=s)
def jo2(p, s): return g('L3.PRD04.JAM_ORANG_E2', p=p, s=s)
def henti2(s): return g('L3.PRD04.HENTI_ISI_E2') if s == S2[1] else g('L2.E2.HENTI_PCT', s=s)

jual2 = {t: {p: sum(REV2[t][(p, c)]['v'] for c in C) for p in P2} for t in T}
PR2 = {t: {} for t in T}
for p in P2:
    awal = sa('L2.E2.STOK_JADI_UNIT', p=p)
    for t in T:
        target = jual2[nxt(t)][p] * g('L2.E2.DIO_JADI', p=p) / DAYS[t]
        hapus = awal * g('L3.PRD04.KEDALUWARSA_E2', p=p)
        prod = max(F(0), jual2[t][p] + target + hapus - awal)
        akhir = awal + prod - jual2[t][p] - hapus
        uin, uout = {}, {}
        for k_, s in enumerate(S2):
            if LEWAT[(p, s)]:
                uin[s] = prod / fh2(p, k_); uout[s] = uin[s] * (1 - REJ2[(p, s)])
            else:
                uin[s] = F(0); uout[s] = F(0)
        PR2[t][p] = dict(awal=awal, jual=jual2[t][p], target=target, hapus=hapus, prod=prod, akhir=akhir,
                         uin=uin, uout=uout, inp=prod / fh2(p, 0))
        awal = akhir

CAP2 = {}
for t in T:
    avail = {s: HK[t] * g('L2.E2.SHIFT', s=s) * g('L2.E2.JAM_SHIFT', s=s) * g('L2.E2.LINI', s=s) * (1 - henti2(s)) for s in S2}
    jm_ps = {(p, s): PR2[t][p]['uin'][s] * jm2(p, s) for p in P2 for s in S2}
    jm_s = {s: sum(jm_ps[(p, s)] for p in P2) for s in S2}
    util = {s: (jm_s[s] / avail[s] if avail[s] else F(0)) for s in S2}
    umax = max(util.values())
    jm_p = {p: sum(jm_ps[(p, s)] for s in S2) for p in P2}
    jo_p = {p: sum(PR2[t][p]['uin'][s] * jo2(p, s) for s in S2) for p in P2}
    shift, biaya_shift, kurang, jps = {}, {}, {}, {}
    for s in S2:
        jps[s] = HK[t] * g('L2.E2.JAM_SHIFT', s=s) * g('L2.E2.LINI', s=s) * (1 - henti2(s))
        kurang[s] = max(F(0), jm_s[s] - avail[s])
        cad = g('L2.E2.SHIFT_CADANGAN', s=s)
        shift[s] = min(cad, math.ceil(kurang[s] / jps[s])) if (cad and jps[s]) else 0
        biaya_shift[s] = shift[s] * g('L2.E2.BIAYA_SHIFT_DASAR', s=s) * IUPAH[t] * (1 + SK['UPAH'][t])
    fs = min(F(1), umax / g('L3.PRD04.KAP_NORMAL_E2'))
    CAP2[t] = dict(avail=avail, jm_ps=jm_ps, jm_s=jm_s, util=util, umax=umax, jm_p=jm_p, jo_p=jo_p, shift=shift,
                   biaya_shift=biaya_shift, kurang=kurang, jps=jps, fs=fs,
                   jm_tot=sum(jm_p.values()), jo_tot=sum(jo_p.values()))

UV2 = {}
for t in T:
    per = {}
    for p in P2:
        v = F(0)
        for s in S2:
            if BASIS2[s] == 'JAM': v += PR2[t][p]['uin'][s] * jo2(p, s) * TARIF_JAM
            elif BASIS2[s] == 'BORONG': v += PR2[t][p]['uout'][s] * g('L2.E2.TARIF_BORONG', s=s)
        per[p] = v * IUPAH[t] * (1 + SK['UPAH'][t])
    cap = CAP2[t]
    shp = {p: sum((cap['biaya_shift'][s] * cap['jm_ps'][(p, s)] / cap['jm_s'][s]) if cap['jm_s'][s] else F(0)
                  for s in S2) for p in P2}
    UV2[t] = dict(per=per, tot=sum(per.values()), shift=sum(cap['biaya_shift'].values()), shp=shp)

# --- K-124..K-127 bahan E2
RESID = ['L3.PRD04.GULA_E2', 'L3.PRD04.KONSENTRAT_E2', 'L3.PRD04.AIR_E2', 'L3.PRD04.KEMASAN_E2', 'L3.PRD04.KARTON_E2']
def sel2(m):
    if m == M2[0]: return g('L3.PRD04.BRIX_LEBIH_E2')
    return g('L2.E2.SELISIH_PAKAI', m=m)
USE2 = {t: {(p, m): PR2[t][p]['inp'] * g(RESID[M2.index(m)], p=p) * (1 - g('L3.PRD04.SETEL_ULANG_E2', p=p)) * (1 + sel2(m))
            for p in P2 for m in M2} for t in T}
def landed2(m, t):
    s_ = g('L3.PRD04.SUSUT_TERIMA_E2', m=m)
    num_ = g('L3.PRD04.HARGA_PO_E2', t, m=m) + g('L3.PRD04.ONGKOS_E2', t, m=m) - g('L3.PRD04.POTONGAN_E2', t, m=m) * g('L3.PRD04.PORSI_POTONG_E2', t, m=m)
    return num_ / (1 - s_) if (1 - s_) else F(0)
LANDED = {t: {m: landed2(m, t) for m in M2} for t in T}
BH2 = {t: {} for t in T}
for m in M2:
    sq, sv = sa('L2.E2.STOK_UNIT', m=m), sa('L2.E2.SALDO_BAHAN', m=m)
    for t in T:
        use = sum(USE2[t][(p, m)] for p in P2)
        use_n = sum(USE2[nxt(t)][(p, m)] for p in P2)
        target = use_n * g('L3.PRD04.HARI_STOK_E2', m=m) / DAYS[t]
        beli = max(F(0), use + target - sq)
        h = LANDED[t][m] * (1 + SK['BAHAN'][t]); beli_rp = beli * h
        avg = (sv + beli_rp) / (sq + beli) if (sq + beli) else F(0)
        use_rp = use * avg
        BH2[t][m] = dict(sq=sq, sv=sv, use=use, target=target, beli=beli, h=h, beli_rp=beli_rp, avg=avg, use_rp=use_rp,
                         eq=sq + beli - use, ev=sv + beli_rp - use_rp)
        sq, sv = sq + beli - use, sv + beli_rp - use_rp

# --- K-128 energi E2 (liter KELUAR stasiun)
def eu2(p, s, j):
    if s == S2[1] and j == 'listrik': return g('L3.PRD04.LISTRIK_E2', p=p)
    if s == S2[0] and j == 'uap': return g('L3.PRD04.UAP_E2', p=p)
    return F(0)
EN2 = {t: {p: sum(PR2[t][p]['uout'][s] * eu2(p, s, j) * g('L3.PRD04.HARGA_ENERGI_E2', j=j) for s in S2 for j in J2)
              * IINF[t] * (1 + SK['ENERGI'][t]) for p in P2} for t in T}

# ================================================================== lapis umum: aset tetap, sewa, prepaid
FA = {t: {} for t in T}
for a in A:
    tuj = TUJ[a]; umur = g('L1.11.UMUR', a=a); sisa = g('L1.11.NILAI_SISA', a=a)
    tgl = g('L1.11.TGL', a=a) if has('L1.11.TGL', a=a) else None
    siap = g('L1.11.BULAN_SIAP', a=a) if has('L1.11.BULAN_SIAP', a=a) else None
    lepas = g('L1.11.BULAN_LEPAS', a=a) if has('L1.11.BULAN_LEPAS', a=a) else None
    harga, akum, adp = sa('L1.11.HARGA', a=a), sa('L1.11.AKUM', a=a), sa('L1.11.ADP', a=a)
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=g('L1.11.CAPEX', t, a=a), peny=F(0),
                 lepas_h=F(0), lepas_ak=F(0), hasil=F(0), laba=F(0), pindah=F(0))
        adp += d['capex']
        if siap == t:
            d['pindah'] = adp; harga += adp; adp = F(0)
        if lepas == t:
            d['hasil'] = g('L1.11.HASIL_JUAL', t, a=a)
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum)
            harga, akum = F(0), F(0)
        else:
            start = tgl if tgl else siap
            if harga > 0 and start and mi(start) <= mi(t) < mi(start) + umur:
                d['peny'] = (harga - sisa) / umur
                akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=tuj)
        FA[t][a] = d

SW_MULAI = g('L1.12.MULAI_SEWA', l=SEWA); SW_MASA = int(g('L1.12.MASA_SEWA', l=SEWA))
SW_R = g('L1.12.DISKONTO', l=SEWA) / 12; SW_TUJ = g('L1.12.TUJUAN_SEWA', l=SEWA)
LS = {}
liab, rou = sa('L1.12.LIAB_SEWA', l=SEWA), sa('L1.12.ROU', l=SEWA)
PV = F(0)
for t in T:
    d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0))
    if mi(SW_MULAI) <= mi(t) < mi(SW_MULAI) + SW_MASA:
        bayar = g('L1.12.BAYAR_SEWA', t, l=SEWA)
        if t == SW_MULAI:
            PV = bayar * (1 - (1 + SW_R) ** (-SW_MASA)) / SW_R * (1 + SW_R)
            d['tambah'] = PV; liab += PV; rou += PV
        else:
            d['bunga'] = liab * SW_R; liab += d['bunga']
        d['bayar'] = bayar; liab -= bayar
        d['peny'] = PV / SW_MASA; rou -= d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'], pv=PV)
    LS[t] = d

PP = {}
pre0 = sa('L1.12.PREPAID_SALDO'); pre = pre0; sisa_awal = pre0
for t in T:
    masa = g('L1.12.MASA_MANFAAT', t)
    am0 = min(sisa_awal, pre0 / masa) if masa else F(0)
    sisa_awal -= am0
    amort = am0
    for t2 in T:
        if mi(t2) <= mi(t) and g('L1.12.PREPAID_BAYAR', t2):
            m2 = g('L1.12.MASA_MANFAAT', t2)
            if mi(t) < mi(t2) + m2: amort += g('L1.12.PREPAID_BAYAR', t2) / m2
    bayar = g('L1.12.PREPAID_BAYAR', t)
    PP[t] = dict(awal=pre, bayar=bayar, amort=amort, am0=am0, akhir=pre + bayar - amort)
    pre = PP[t]['akhir']

PENY = {t: {u: sum(FA[t][a]['peny'] for a in A if TUJ[a] == u) + (LS[t]['peny'] if SW_TUJ == u else 0)
            for u in ['PABRIK', 'JUAL', 'UMUM']} for t in T}

# ================================================================== SDM (K-50..K-58)
SD = {t: {} for t in T}
thr_b = {k: sa('L1.9.UTANG_THR', k=k) for k in K}; bon_b = {k: sa('L1.9.UTANG_BONUS', k=k) for k in K}
def batas(id_): return g(id_) if g(id_) else None
for t in T:
    nmon = int(t[-2:])
    for k in K:
        hc = g('L1.9.HC_DASAR', t, k=k) + g('L1.9.HC_KHUSUS', t, k=k)
        dasar = (g('L1.9.GAJI_POKOK', t, k=k) + g('L1.9.TUNJANGAN', t, k=k)) * IUPAH[t] * (1 + SK['UPAH'][t])
        gaji = hc * dasar * (1 + g('L1.9.LEMBUR_PCT', t, k=k))
        harian = (UV3[t]['tot'] + UV3[t]['shift'] + UV2[t]['tot'] + UV2[t]['shift']) if k == 'LANGSUNG' else F(0)
        thr = hc * dasar * g('L1.9.FAKTOR_THR', t, k=k) / 12
        bon = hc * dasar * g('L1.9.FAKTOR_BONUS', t, k=k) / 12
        prog = {}
        for pr in ['KES', 'JHT', 'JKK', 'JKM', 'JP']:
            bt = batas('L1.9.BATAS_' + pr)
            prog[pr] = hc * (min(dasar, bt) if bt is not None else dasar) * g('L1.9.TARIF_' + pr, t)
        bpjs = sum(prog.values())
        thr_aw = thr_b[k]; thr_bayar = thr_aw + thr if nmon == int(g('L1.9.BULAN_THR', t)) else F(0)
        thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]; bon_bayar = bon_aw + bon if nmon == int(g('L1.9.BULAN_BONUS', t)) else F(0)
        bon_b[k] = bon_aw + bon - bon_bayar
        tot = gaji + harian + thr + bon + bpjs
        ug = (gaji + harian) * g('L1.9.HARI_BAYAR_GAJI', t) / DAYS[t]
        ub = bpjs * g('L1.9.HARI_BAYAR_BPJS', t) / DAYS[t]
        SD[t][k] = dict(hc=hc, dasar=dasar, gaji=gaji, harian=harian, thr=thr, bon=bon, prog=prog, bpjs=bpjs, tot=tot,
                        ug=ug, ub=ub, thr_aw=thr_aw, thr_bayar=thr_bayar, thr_ak=thr_b[k], bon_ak=bon_b[k], bon_bayar=bon_bayar)

# ================================================================== overhead & biaya produksi
POOLID = {'listrik pabrik': 'LISTRIK', 'air dan utilitas': 'AIR', 'pemeliharaan mesin': 'PEML_MESIN',
          'pemeliharaan bangunan': 'PEML_BANG', 'rumah tangga pabrik': 'RT_PABRIK', 'mutu dan sanitasi': 'MUTU',
          'asuransi pabrik': 'ASURANSI_PABRIK'}
TARIFPOOL = ['listrik pabrik', 'air dan utilitas', 'pemeliharaan mesin']

def overhead(E, t, P_, PB, cap, prodv):
    I = IINF[t]
    pool = {G[0]: SD[t]['TIDAK_LANGSUNG']['tot'] * PB, G[1]: SD[t]['STAF_PABRIK']['tot'] * PB, G[2]: PENY[t]['PABRIK'] * PB}
    gerak_g = {}
    for g_, nm in POOLID.items():
        v = g(f'L2.{E}.POOL_{nm}_DASAR', t) * I
        if g_ == 'listrik pabrik': v *= 1 + SK['ENERGI'][t]
        pool[g_] = v
        if g_ in TARIFPOOL:
            gv = g(f'L2.{E}.POOL_{nm}_TARIF', t) * cap['jm_tot'] * I
            if g_ == 'listrik pabrik': gv *= 1 + SK['ENERGI'][t]
            gerak_g[g_] = gv
    basis = {}
    for g_ in G:
        if g_ in (G[0], G[1], 'rumah tangga pabrik'): basis[g_] = cap['jo_p']
        elif g_ == 'pemeliharaan bangunan': basis[g_] = {p: g(f'L2.{E}.LUAS_PRODUK', t, p=p) for p in P_}
        elif g_ == 'mutu dan sanitasi': basis[g_] = {p: prodv[p] for p in P_}
        else: basis[g_] = cap['jm_p']
    var = {g_: pool[g_] * g(f'L2.{E}.POOL_VAR_PCT', t, g=g_) for g_ in G}
    tet = {g_: pool[g_] - var[g_] for g_ in G}
    serap = {g_: tet[g_] * cap['fs'] for g_ in G}
    idle = sum(tet[g_] - serap[g_] for g_ in G)
    alok = {p: {} for p in P_}
    for g_ in G:
        sb = sum(basis[g_].values())
        if sb:
            for p in P_: alok[p][g_] = (var[g_] + serap[g_]) * basis[g_][p] / sb
        else:
            idle += var[g_] + serap[g_]
            for p in P_: alok[p][g_] = F(0)
    gerak_tot = sum(gerak_g.values())
    gerak_p = {p: (gerak_tot * cap['jm_p'][p] / cap['jm_tot']) if cap['jm_tot'] else F(0) for p in P_}
    ovh = {p: sum(alok[p].values()) + gerak_p[p] for p in P_}
    tunai = sum(pool[g_] for g_ in POOLID) + gerak_tot
    return dict(pool=pool, gerak_g=gerak_g, gerak_tot=gerak_tot, gerak_p=gerak_p, basis=basis, var=var, tet=tet,
                serap=serap, idle=idle, alok=alok, ovh=ovh, tunai=tunai)

CO3, CO2 = {}, {}
wip3 = {p: sa('L2.E3.SALDO_WIP', p=p) for p in P3}; fg3 = {p: sa('L2.E3.SALDO_JADI', p=p) for p in P3}
wip2 = {p: sa('L2.E2.SALDO_WIP', p=p) for p in P2}; fg2 = {p: sa('L2.E2.SALDO_JADI', p=p) for p in P2}
for t in T:
    L = SD[t]['LANGSUNG']['tot']
    # ---- E3
    cap = CAP3[t]
    oh = overhead('E3', t, P3, PB3, cap, {p: PR3[t][p]['prod'] for p in P3})
    d = {'_': oh}
    for p in P3:
        bahan = sum(USE3[t][(p, m)] * BH3[t][m]['avg'] for m in M3)
        upah = L * PB3 * cap['jo_p'][p] / cap['jo_tot']
        biaya = bahan + upah + EN3[t][p] + oh['ovh'][p] - KR3[t]['kredit'][p]
        w1 = biaya * g('L3.PRD04.HARI_INKUBASI_E3', t, p=p) / DAYS[t]
        sel = biaya + wip3[p] - w1
        r = PR3[t][p]
        cpp = (fg3[p] + sel) / (r['awal'] + r['prod']) if (r['awal'] + r['prod']) else F(0)
        hpp = r['jual'] * cpp; afk = r['hapus'] * cpp
        f1 = fg3[p] + sel - hpp - afk
        d[p] = dict(bahan=bahan, upah=upah, en=EN3[t][p], ovh=oh['ovh'][p], kredit=KR3[t]['kredit'][p], biaya=biaya,
                    wip0=wip3[p], wip1=w1, sel=sel, fg0=fg3[p], cpp=cpp, hpp=hpp, afk=afk, fg1=f1)
        wip3[p] = w1; fg3[p] = f1
    d['hpp'] = sum(d[p]['hpp'] for p in P3); d['afk'] = sum(d[p]['afk'] for p in P3)
    d['if_hpp'] = d['hpp'] + oh['idle'] + d['afk'] + KR3[t]['hpp']
    d['tunai'] = oh['tunai'] + sum(EN3[t].values())
    CO3[t] = d
    # ---- E2
    cap = CAP2[t]
    oh = overhead('E2', t, P2, PB2, cap, {p: PR2[t][p]['prod'] for p in P2})
    d = {'_': oh}
    sisa = L * PB2 - (UV2[t]['tot'] + UV2[t]['shift'])
    for p in P2:
        bahan = sum(USE2[t][(p, m)] * BH2[t][m]['avg'] for m in M2)
        u3 = sisa * cap['jo_p'][p] / cap['jo_tot']
        upah = UV2[t]['per'][p] + UV2[t]['shp'][p] + u3
        biaya = bahan + upah + EN2[t][p] + oh['ovh'][p]
        w1 = biaya * g('L2.E2.HARI_WIP', t, p=p) / DAYS[t]
        sel = biaya + wip2[p] - w1
        r = PR2[t][p]
        cpp = (fg2[p] + sel) / (r['awal'] + r['prod']) if (r['awal'] + r['prod']) else F(0)
        hpp = r['jual'] * cpp; afk = r['hapus'] * cpp
        f1 = fg2[p] + sel - hpp - afk
        d[p] = dict(bahan=bahan, u1=UV2[t]['per'][p], u2=UV2[t]['shp'][p], u3=u3, upah=upah, en=EN2[t][p],
                    ovh=oh['ovh'][p], biaya=biaya, wip0=wip2[p], wip1=w1, sel=sel, fg0=fg2[p], cpp=cpp, hpp=hpp, afk=afk, fg1=f1)
        wip2[p] = w1; fg2[p] = f1
    d['sisa'] = sisa
    d['hpp'] = sum(d[p]['hpp'] for p in P2); d['afk'] = sum(d[p]['afk'] for p in P2)
    d['if_hpp'] = d['hpp'] + oh['idle'] + d['afk']
    d['tunai'] = oh['tunai'] + sum(EN2[t].values())
    CO2[t] = d

# ================================================================== lapis umum: laporan
GAID = {'L1.10.SEWA_KANTOR_DASAR': 'GA_SEWA_KANTOR', 'L1.10.UTIL_KANTOR_DASAR': 'GA_UTIL_KANTOR',
        'L1.10.KOMUNIKASI_DASAR': 'GA_KOMUNIKASI', 'L1.10.ATK_DASAR': 'GA_ATK', 'L1.10.PERJALANAN_DASAR': 'GA_PERJALANAN',
        'L1.10.PROFESIONAL_DASAR': 'GA_PROFESIONAL', 'L1.10.IZIN_DASAR': 'GA_IZIN', 'L1.10.ASURANSI_DASAR': 'GA_ASURANSI',
        'L1.10.TI_DASAR': 'GA_TI', 'L1.10.PEML_KANTOR_DASAR': 'GA_PEML_KANTOR', 'L1.10.REPRESENTASI_DASAR': 'GA_REPRESENTASI',
        'L1.10.SUMBANGAN_DASAR': 'GA_SUMBANGAN', 'L1.10.BANK_DASAR': 'GA_BANK', 'L1.10.LAIN_UMUM_DASAR': 'GA_LAIN_UMUM'}
KI, RK = FAS[0], FAS[1]
assert g('L1.12.JENIS', f=KI) == 'BERJANGKA' and g('L1.12.JENIS', f=RK) == 'REVOLVER'

def open_bs():
    piut = sum(sa('L1.14.PIUTANG', c=c) for c in C); ck = sum(sa('L1.14.CKPN_SALDO', c=c) for c in C)
    pers = (sum(sa('L2.E3.SALDO_BAHAN', m=m) for m in M3) + sum(sa('L2.E2.SALDO_BAHAN', m=m) for m in M2)
            + sum(sa('L2.E3.SALDO_WIP', p=p) + sa('L2.E3.SALDO_JADI', p=p) for p in P3)
            + sum(sa('L2.E2.SALDO_WIP', p=p) + sa('L2.E2.SALDO_JADI', p=p) for p in P2) + sa('L2.E3.SALDO_IKUTAN', b=KRIM))
    mka = piut - ck + pers + sa('L1.14.UM_PEMASOK') + sa('L1.12.PREPAID_SALDO')
    mkl = (sa('L1.14.UTANG_BAHAN') + sa('L1.14.UTANG_LAIN') + sum(sa('L1.14.UM_PELANGGAN', c=c) for c in C) + sa('L1.12.AKRUAL')
           + sum(sa('L1.9.UTANG_THR', k=k) + sa('L1.9.UTANG_GAJI', k=k) + sa('L1.9.UTANG_BPJS', k=k) + sa('L1.9.UTANG_BONUS', k=k) for k in K)
           + sa('L1.9.LIAB_IMBALAN') + sa('L1.13.UTANG_PPH') + sa('L1.13.SALDO_PPN') + sa('L1.12.PROVISI'))
    fa = sum(sa('L1.11.HARGA', a=a) - sa('L1.11.AKUM', a=a) + sa('L1.11.ADP', a=a) for a in A)
    aset = sa('L1.15.KAS') + mka + fa + sa('L1.12.ROU', l=SEWA) + sa('L1.13.PAJAK_TANGGUHAN_SALDO')
    liab = mkl + sum(sa('L1.12.PINJAMAN', f=f) for f in FAS) + sa('L1.12.LIAB_SEWA', l=SEWA)
    ek = sa('L1.13.MODAL') + sa('L1.13.SALDO_LABA') + sa('L1.13.AKUM_OCI')
    return dict(mka=mka, mkl=mkl, aset=aset, liab=liab, ek=ek, pers=pers)
OPEN = open_bs()

R = {}
st = dict(kas=sa('L1.15.KAS'), piut={c: sa('L1.14.PIUTANG', c=c) for c in C}, ckpn={c: sa('L1.14.CKPN_SALDO', c=c) for c in C},
          akr=sa('L1.12.AKRUAL'), ub=sa('L1.14.UTANG_BAHAN'), ul=sa('L1.14.UTANG_LAIN'), imb=sa('L1.9.LIAB_IMBALAN'),
          ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'), ki=sa('L1.12.PINJAMAN', f=KI), rk=sa('L1.12.PINJAMAN', f=RK),
          modal=sa('L1.13.MODAL'), sl=sa('L1.13.SALDO_LABA'), oci=sa('L1.13.AKUM_OCI'), prov=sa('L1.12.PROVISI'),
          ug={k: sa('L1.9.UTANG_GAJI', k=k) for k in K}, ubp={k: sa('L1.9.UTANG_BPJS', k=k) for k in K},
          lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0), ptg=sa('L1.13.PAJAK_TANGGUHAN_SALDO'))
prev = dict(mka=OPEN['mka'], mkl=OPEN['mkl'])

for t in T:
    D = DAYS[t]; I = IINF[t]; tp = TPPN[t]; pm = PMASUK[t]
    # pendapatan (K-14, K-114, K-140, K-142)
    neto3_c = {c: sum(REV3[t][(p, c)]['neto'] for p in P3) for c in C}
    neto2_c = {c: sum(REV2[t][(p, c)]['neto'] for p in P2) for c in C}
    neto_c = {c: neto3_c[c] + neto2_c[c] for c in C}
    dasar_c = {c: neto3_c[c] * (1 - PINT3[c]) + neto2_c[c] * (1 - PINT2[c]) for c in C}
    internal = sum(neto3_c[c] * PINT3[c] + neto2_c[c] * PINT2[c] for c in C)
    krim = KR3[t]['pdpt']
    pend = sum(neto_c.values()) + krim - internal
    hpp = CO3[t]['if_hpp'] + CO2[t]['if_hpp'] - internal
    # beban penjualan (K-40..K-44)
    vol_c = {c: sum(REV3[t][(p, c)]['v'] for p in P3) + sum(REV2[t][(p, c)]['v'] for p in P2) for c in C}
    kirim = sum(vol_c[c] * g('L1.8.KIRIM_UNIT', t, c=c) for c in C)
    komisi = sum(neto_c[c] * g('L1.8.KOMISI_PCT', t, c=c) for c in C)
    promosi = g('L1.8.PROMOSI_DASAR', t) * I
    listing = sum(g('L1.8.LISTING', t, c=c) for c in C)
    bjeng = KR3[t]['beban']
    piut = {c: dasar_c[c] * (1 + g('L1.13.PORSI_KENA_PPN', t, c=c) * tp) * g('L1.14.DSO', t, c=c) / D for c in C}
    ckpn = {c: piut[c] * g('L1.14.CKPN_PCT', t, c=c) for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + PENY[t]['JUAL'] + bck + bjeng
    # beban umum (K-45)
    ga = {id_: g(id_, t, d=DEPT) * I for id_ in GAID}
    ga_tot = sum(ga.values())
    alok_ent = g('L1.18.BIAYA_BERSAMA', t) * g('L1.18.PORSI_ENTITAS', t)
    imbal = g('L1.9.IMBALAN_KERJA', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + PENY[t]['UMUM'] + imbal + PP[t]['amort'] + alok_ent
    # lain-lain
    laba_lepas = sum(FA[t][a]['laba'] for a in A)
    prov_beban = g('L1.12.PROVISI_BEBAN', t)
    lain = laba_lepas + g('L1.15.LAIN_LAIN', t) - prov_beban
    ebit = pend - hpp - bj - bu + lain
    peny_tot = sum(FA[t][a]['peny'] for a in A) + LS[t]['peny']
    bunga_ki = st['ki'] * g('L1.12.BUNGA_PCT', t, f=KI) / 12
    bunga_rk = st['rk'] * g('L1.12.BUNGA_PCT', t, f=RK) / 12
    pdpt_bunga = g('L1.15.PDPT_BUNGA', t)
    keu = bunga_ki + bunga_rk + LS[t]['bunga'] - pdpt_bunga
    lsp = ebit - keu
    # PPh (K-83..K-85)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += g('L1.13.KOREKSI', t)
    pkp = st['lsp_ytd'] + st['kor_ytd'] - g('L1.13.RUGI_FISKAL_AWAL', t)
    pph_ytd = max(F(0), pkp) * g('L1.13.TARIF_PPH', t)
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    ptg_saldo = g('L1.13.PAJAK_TANGGUHAN_SALDO', t) if has('L1.13.PAJAK_TANGGUHAN_SALDO', t) else st['ptg']
    ptg = st['ptg'] - ptg_saldo
    lb = lsp - pph - ptg
    oci = -g('L1.9.UKUR_ULANG', t)
    # PPN (K-80..K-82)
    ppn_k = (sum(dasar_c[c] * g('L1.13.PORSI_KENA_PPN', t, c=c) for c in C) + krim) * tp
    beli3 = sum(BH3[t][m]['beli_rp'] for m in M3); beli2 = sum(BH2[t][m]['beli_rp'] for m in M2)
    beli_net = beli3 + beli2 - internal
    tunai_eng = CO3[t]['tunai'] + CO2[t]['tunai']
    dasar_lain = ga_tot + tunai_eng + kirim + promosi + listing + bjeng
    capex = sum(FA[t][a]['capex'] for a in A)
    ppn_m = (beli_net + dasar_lain + capex) * tp * pm
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph25 = g('L1.13.PPH25', t); pph29 = g('L1.13.BAYAR_PPH29', t)
    pph_akhir = st['pph'] + pph - pph25 - pph29
    # modal kerja (K-90..K-96)
    ub = beli_net * (1 + tp * pm) * g('L1.14.DPO_BAHAN', t) / D
    ul = dasar_lain * (1 + tp * pm) * g('L1.14.DPO_LAIN', t) / D
    akr = (ga_tot + tunai_eng) * g('L1.12.HARI_AKRUAL', t) / D
    pesangon = g('L1.9.BAYAR_PESANGON', t)
    imb = st['imb'] + imbal - pesangon + g('L1.9.UKUR_ULANG', t)
    prov = st['prov'] + prov_beban - g('L1.12.PROVISI_PAKAI', t)
    pb3 = sum(BH3[t][m]['ev'] for m in M3); pb2 = sum(BH2[t][m]['ev'] for m in M2)
    pw = sum(CO3[t][p]['wip1'] for p in P3) + sum(CO2[t][p]['wip1'] for p in P2)
    pj = sum(CO3[t][p]['fg1'] for p in P3) + sum(CO2[t][p]['fg1'] for p in P2)
    pk = KR3[t]['ev']
    pers = pb3 + pb2 + pw + pj + pk
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    um_pel = sum(g('L1.14.UM_PELANGGAN', t, c=c) for c in C); um_pem = g('L1.14.UM_PEMASOK', t)
    mka = sum(piut.values()) - sum(ckpn.values()) + pers + um_pem + PP[t]['akhir']
    mkl = ub + ul + um_pel + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + prov
    # arus kas (K-103)
    op = lb + peny_tot + ptg - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl']) - g('L1.9.UKUR_ULANG', t)
    hasil = sum(FA[t][a]['hasil'] for a in A)
    inv = hasil - capex
    cair = g('L1.12.CAIR', t, f=KI); angs = g('L1.12.ANGSURAN', t, f=KI)
    setmod = g('L1.13.SETOR_MODAL', t); div = g('L1.13.DIVIDEN', t)
    fin0 = cair - angs - LS[t]['pokok'] + setmod - div
    kas_pre = st['kas'] + op + inv + fin0
    kmin = g('L1.12.KAS_MIN', t); plafon = g('L1.12.PLAFON', t, f=RK)
    rv = min(kmin - kas_pre, plafon - st['rk']) if kas_pre < kmin else -min(kas_pre - kmin, st['rk'])
    fin = fin0 + rv
    kas = kas_pre + rv
    # kas metode langsung (pemeriksaan independen)
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['harian'] - (SD[t][k]['ug'] - st['ug'][k]) + SD[t][k]['bpjs']
                  - (SD[t][k]['ub'] - st['ubp'][k]) + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    masuk = (sum(dasar_c[c] * (1 + g('L1.13.PORSI_KENA_PPN', t, c=c) * tp) for c in C) - (sum(piut.values()) - sum(st['piut'].values()))
             + krim * (1 + tp) + hasil + pdpt_bunga + g('L1.15.LAIN_LAIN', t) + max(F(0), rv) + cair + setmod)
    keluar = (beli_net * (1 + tp * pm) - (ub - st['ub']) + dasar_lain * (1 + tp * pm) - (ul - st['ul']) - (akr - st['akr'])
              + komisi + sdm_kas + pesangon + PP[t]['bayar'] + capex * (1 + tp * pm) + LS[t]['bayar'] + alok_ent
              + bunga_ki + bunga_rk + angs + setor + pph25 + pph29 + div + max(F(0), -rv))
    kas_langsung = st['kas'] + masuk - keluar
    # neraca
    fa_h = sum(FA[t][a]['h'] for a in A); fa_ak = sum(FA[t][a]['ak'] for a in A); adp = sum(FA[t][a]['adp'] for a in A)
    ki = st['ki'] + cair - angs; rk = st['rk'] + rv
    sl = st['sl'] + lb - div
    akum_oci = st['oci'] + oci
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + ptg_saldo
    liab = mkl + ki + rk + LS[t]['liab']
    ek = st['modal'] + setmod + sl + akum_oci
    R[t] = dict(neto3_c=neto3_c, neto2_c=neto2_c, neto_c=neto_c, dasar_c=dasar_c, internal=internal, krim=krim, pend=pend,
                hpp=hpp, vol_c=vol_c, kirim=kirim, komisi=komisi, promosi=promosi, listing=listing, bjeng=bjeng, piut=piut,
                ckpn=ckpn, bck=bck, bj=bj, ga=ga, ga_tot=ga_tot, imbal=imbal, bu=bu, laba_lepas=laba_lepas, lain=lain,
                ebit=ebit, peny_tot=peny_tot, ebitda=ebit + peny_tot, bunga_ki=bunga_ki, bunga_rk=bunga_rk,
                pdpt_bunga=pdpt_bunga, keu=keu, lsp=lsp, pkp=pkp, pph_ytd=pph_ytd, pph=pph, ptg=ptg, ptg_saldo=ptg_saldo,
                lb=lb, oci=oci, ppn_k=ppn_k, beli3=beli3, beli2=beli2, beli_net=beli_net, tunai_eng=tunai_eng,
                dasar_lain=dasar_lain, capex=capex, ppn_m=ppn_m, setor=setor, ppn_awal=st['ppn'], ppn_akhir=ppn_akhir,
                pph_awal=st['pph'], pph25=pph25, pph29=pph29, pph_akhir=pph_akhir, ub=ub, ul=ul, akr=akr, imb=imb,
                pesangon=pesangon, prov=prov, pb3=pb3, pb2=pb2, pw=pw, pj=pj, pk=pk, pers=pers, thr=thr, bon=bon, ug=ug,
                ubp=ubp, mka=mka, mkl=mkl, mka0=prev['mka'], mkl0=prev['mkl'], op=op, hasil=hasil, inv=inv, fin0=fin0,
                kas_pre=kas_pre, rv=rv, fin=fin, kas0=st['kas'], kas=kas, kas_langsung=kas_langsung, fa_h=fa_h,
                fa_ak=fa_ak, adp=adp, ki=ki, rk=rk, ki0=st['ki'], rk0=st['rk'], sl=sl, sl0=st['sl'], akum_oci=akum_oci,
                aset=aset, liab=liab, ek=ek, rou=LS[t]['rou'], liab_sewa=LS[t]['liab'], prepaid=PP[t]['akhir'],
                angs=angs, div=div, kmin=kmin, ckpn0=sum(st['ckpn'].values()))
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, ki=ki, rk=rk,
              sl=sl, oci=akum_oci, prov=prov, ptg=ptg_saldo, modal=st['modal'] + setmod,
              ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K})
    prev = dict(mka=mka, mkl=mkl)

# ================================================================== pemeriksaan
# ------------------------------------------------------------------ revisi 11: akun TB BIAYA_DISERAP (O.2, K-34, K-134)
def biaya_diserap(t):
    """biaya konversi semua produk bulan itu per engine: {engine: (upah langsung, energi proses, overhead)}; tanpa bahan, kredit ikutan, WIP"""
    return {e: tuple(sum((F(x_) for x_ in kol), F(0)) for kol in ([CO[t][p]['upah'] for p in P_], [EN[t][p] for p in P_], [CO[t][p]['ovh'] for p in P_]))
            for e, CO, EN, P_ in (('E3', CO3, EN3, P3), ('E2', CO2, EN2, P2))}
def biaya_diserap_uji(t):
    """jalan kedua (butir Pemeriksaan O.2): SDM tiga kelompok pabrik + penyusutan PABRIK + overhead tunai K-66 (termasuk energi) - menganggur"""
    return (sum(SD[t][k]['tot'] for k in ('LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK')) + PENY[t]['PABRIK']
            + CO3[t]['tunai'] + CO2[t]['tunai'] - CO3[t]['_']['idle'] - CO2[t]['_']['idle'])

def periksa():
    out = []
    out.append(('-', 'tb_awal jumlah nol', sum(TB0.values())))
    out.append(('-', 'neraca pembuka seimbang', OPEN['aset'] - OPEN['liab'] - OPEN['ek']))
    for t in T:
        x = R[t]
        out.append((t, 'aset - liab - ekuitas', x['aset'] - x['liab'] - x['ek']))
        out.append((t, 'kas tak langsung - kas langsung', x['kas'] - x['kas_langsung']))
        out.append((t, 'kas awal + arus bersih - kas akhir', x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']))
        for E, CO, P_ in (('E3', CO3, P3), ('E2', CO2, P2)):
            oh = CO[t]['_']
            ctl = sum(oh['ovh'][p] for p in P_) + oh['idle'] - (sum(oh['pool'].values()) + oh['gerak_tot'])
            out.append((t, f'alokasi overhead {E} habis', ctl))
        out.append((t, 'upah E2 utuh', sum(CO2[t][p]['upah'] for p in P2) - SD[t]['LANGSUNG']['tot'] * PB2))
        out.append((t, 'upah E3 utuh', sum(CO3[t][p]['upah'] for p in P3) - SD[t]['LANGSUNG']['tot'] * PB3))
        for m in M3: out.append((t, f'mutasi bahan E3 {m}', BH3[t][m]['ev'] - (BH3[t][m]['sv'] + BH3[t][m]['beli_rp'] - BH3[t][m]['use_rp'])))
        out.append((t, 'mutasi krim', KR3[t]['ev'] - (KR3[t]['sv'] + KR3[t]['masuk'] - KR3[t]['hpp'])))
        for p in P3 + P2:
            r = PR3[t].get(p) or PR2[t][p]
            out.append((t, f'mutasi liter jadi {p}', r['akhir'] - (r['awal'] + r['prod'] - r['jual'] - r['hapus'])))
    return out
