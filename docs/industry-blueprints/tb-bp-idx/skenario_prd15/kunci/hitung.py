# Hitung tangan KUNCI PRD-15 (penyusun kunci), langsung dari KEBIJAKAN.md PRD-15 dan masukan/ yang sudah ada.
# Tidak membaca registry, mesin, paket/, tertutup/, atau keluaran mesin. Presisi penuh (Fraction).
import csv, math
from fractions import Fraction as F

OUT = '/home/claude/backtest/PRD-15'
MAS = OUT + '/masukan'
T = ['2027-01', '2027-02', '2027-03']

# ------------------------------------------------------------------ baca masukan
def parse_idx(s):
    if not s: return ()
    return tuple(sorted(tuple(x.split('=', 1)) for x in s.split('|')))

ISI = {}
for r in csv.DictReader(open(MAS + '/isian.csv', encoding='utf-8')):
    ISI.setdefault((r['id'], parse_idx(r['indeks'])), {})[r['periode']] = r['nilai']
SAW = {}
for r in csv.DictReader(open(MAS + '/saldo_awal.csv', encoding='utf-8')):
    SAW[(r['id'], parse_idx(r['indeks']))] = F(r['nilai'])
TB0 = {r['akun']: F(r['nilai']) for r in csv.DictReader(open(MAS + '/tb_awal.csv', encoding='utf-8'))}
PER = {r['periode']: r for r in csv.DictReader(open(MAS + '/periode.csv', encoding='utf-8'))}
ANG = list(csv.DictReader(open(MAS + '/anggota.csv', encoding='utf-8')))
DAYS = {t: int(PER[t]['hari_kalender']) for t in T}

USED = set()
def raw(id_, t='*', **kw):
    key = (id_, tuple(sorted(kw.items())))
    d = ISI.get(key)
    if d is None: return None
    USED.add(key)
    if t in d: return d[t]
    return d.get('*')
def v(id_, t='*', **kw):
    x = raw(id_, t, **kw)
    return F(0) if x in (None, '') else F(x)
def txt(id_, t='*', **kw):
    x = raw(id_, t, **kw); return x or ''
def sa(id_, **kw): return SAW.get((id_, tuple(sorted(kw.items()))), F(0))

def anggota(dim, lingkup): return [r['anggota'] for r in ANG if r['dimensi'] == dim and r['lingkup'] == lingkup]
def atr(dim, lingkup, nama):
    for r in ANG:
        if r['dimensi'] == dim and r['lingkup'] == lingkup and r['anggota'] == nama:
            return dict(x.split('=', 1) for x in r['atribut'].split(';') if x)
    return {}

def ti(t): return T.index(t)
def nxt(t): return T[ti(t) + 1] if ti(t) < 2 else t   # K-03
def mi(ym): y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())

# ------------------------------------------------------------------ dimensi
C = anggota('c', 'L1')
P3 = anggota('p', 'E3'); C3 = anggota('c', 'E3'); S3 = anggota('s', 'E3'); M3 = anggota('m', 'E3')
J3 = anggota('j', 'E3'); B3 = anggota('b', 'E3'); G3 = anggota('g', 'E3')
P2 = anggota('p', 'E2'); C2 = anggota('c', 'E2'); S2 = anggota('s', 'E2'); M2 = anggota('m', 'E2')
J2 = anggota('j', 'E2'); G2 = anggota('g', 'E2')
K = anggota('k', 'L1'); A = anggota('a', 'L1'); SEWA = anggota('l', 'L1')[0]; FAS = anggota('f', 'L1')
DEPT = anggota('d', 'L1')[0]
TRANSFER = 'transfer ke lini sanitasi'

# ------------------------------------------------------------------ kalender, indeks, skenario (K-05, K-07, K-08)
HK = {t: DAYS[t] - v('L1.1.HARI_LIBUR', t) for t in T}
IINF, IUPAH = {}, {}
a_, b_ = F(1), F(1)
for t in T:
    a_ *= 1 + v('L1.1.INFLASI', t); b_ *= 1 + v('L1.1.NAIK_UPAH', t); IINF[t] = a_; IUPAH[t] = b_
SK = {t: dict(vol=v('L1.17.SKEN_VOL', t), harga=v('L1.17.SKEN_HARGA', t), bahan=v('L1.17.SKEN_BAHAN', t),
              energi=v('L1.17.SKEN_ENERGI', t), upah=v('L1.17.SKEN_UPAH', t)) for t in T}
TARIF_JAM = v('L1.9.TARIF_JAM_HARIAN')
PB3 = v('L3.PRD15.PORSI_BERSAMA_E3'); PB2 = v('L3.PRD15.PORSI_BERSAMA_E2')

# ================================================================== ENGINE E3
# K-10..K-14 pendapatan
HSERI = {p: v('L3.PRD15.HARGA_DASAR_SERI', p=p) * (1 + v('L3.PRD15.PREMIUM_SERI', p=p)) for p in P3}
REV3 = {t: {} for t in T}
for t in T:
    for p in P3:
        for c in C3:
            vol = v('L2.E3.VOL_JUAL', t, p=p, c=c) * (1 + SK[t]['vol'])
            h = HSERI[p] * (1 + SK[t]['harga'])
            kot = vol * h
            pot = kot * v('L3.PRD15.TRADE_E3', t, c=c)
            kl = kot * v('L2.E3.KLAIM_PCT', t, p=p, c=c)
            ret = (kot - pot) * v('L3.PRD15.RETUR_E3', t, p=p, c=c)
            REV3[t][(p, c)] = dict(vol=vol, h=h, kot=kot, pot=pot, kl=kl, ret=ret, neto=kot - pot - kl - ret)
NETO3 = {t: {c: sum(REV3[t][(p, c)]['neto'] for p in P3) for c in C3} for t in T}
PINT3 = {c: v('L2.E3.PORSI_INTERNAL', c=c) for c in C3}
INTERNAL3 = {t: sum(NETO3[t][c] * PINT3[c] for c in C3) for t in T}
JUAL3 = {t: {p: sum(REV3[t][(p, c)]['vol'] for c in C3) for p in P3} for t in T}

# K-21 rendemen
def rend3(p, s):
    if s == 'giling dan spray dryer': return 1 - v('L3.PRD15.SUSUT_BODY', p=p)
    if s == 'press': return 1 - v('L3.PRD15.REJECT_MENTAH', p=p)
    if s == 'kiln': return 1 - v('L3.PRD15.SUSUT_BAKAR', p=p)
    if s == 'sortir':
        return 1 - v('L3.PRD15.PORSI_GRADE_B', p=p) - v('L3.PRD15.PORSI_AFAL', p=p) - v('L3.PRD15.REGRIND_RATE', p=p) - v('L3.PRD15.SAMPEL_UJI', p=p)
    x = raw('L2.E3.REND_PCT', p=p, s=s)
    return F(1) if x in (None, '') else F(x)
REND3 = {(p, s): rend3(p, s) for p in P3 for s in S3}
def hilir3(p, s):
    r = F(1)
    for s2 in S3[S3.index(s):]: r *= REND3[(p, s2)]
    return r
HIL3 = {(p, s): hilir3(p, s) for p in P3 for s in S3}

def jm3(p, s):
    m = {'giling dan spray dryer': 'L3.PRD15.JAM_GILING', 'press': 'L3.PRD15.JAM_PRESS', 'kiln': 'L3.PRD15.JAM_KILN'}
    return v(m[s], p=p) if s in m else v('L2.E3.JAM_MESIN_UNIT', p=p, s=s)
JM3 = {(p, s): jm3(p, s) for p in P3 for s in S3}
JO3 = {(p, s): v('L3.PRD15.JAM_ORANG_E3', p=p, s=s) for p in P3 for s in S3}
def henti3(s):
    if s == 'press': return v('L3.PRD15.HENTI_PRESS')
    if s == 'kiln': return v('L3.PRD15.HENTI_KILN')
    return v('L2.E3.HENTI_PCT', s=s)
HENTI3 = {s: henti3(s) for s in S3}
BASIS3 = {s: txt('L2.E3.BASIS_UPAH', s=s) for s in S3}

# K-23 rencana barang jadi
PR3 = {t: {} for t in T}
for p in P3:
    aw = sa('L2.E3.STOK_JADI_UNIT', p=p)
    for t in T:
        dio = v('L2.E3.DIO_JADI', t, p=p)
        target = JUAL3[nxt(t)][p] * dio / DAYS[t]
        prod = max(F(0), JUAL3[t][p] + target - aw)
        ak = aw + prod - JUAL3[t][p]
        masuk = {s: prod / HIL3[(p, s)] for s in S3}
        keluar = {s: masuk[s] * REND3[(p, s)] for s in S3}
        PR3[t][p] = dict(awal=aw, jual=JUAL3[t][p], target=target, prod=prod, akhir=ak, masuk=masuk, keluar=keluar,
                         inp=masuk[S3[0]])
        aw = ak

# K-20, K-22, K-22a, K-31
CAP3 = {}
for t in T:
    hk = HK[t]
    avail = {s: hk * v('L2.E3.SHIFT', s=s) * v('L2.E3.JAM_SHIFT', s=s) * v('L2.E3.LINI', s=s) * (1 - HENTI3[s]) for s in S3}
    jm_s = {s: sum(PR3[t][p]['masuk'][s] * JM3[(p, s)] for p in P3) for s in S3}
    jo_s = {s: sum(PR3[t][p]['masuk'][s] * JO3[(p, s)] for p in P3) for s in S3}
    util = {s: (jm_s[s] / avail[s] if avail[s] else F(0)) for s in S3}
    umax = max(util.values())
    fs = min(F(1), umax / v('L3.PRD15.KAP_NORMAL_E3'))
    jm_p = {p: sum(PR3[t][p]['masuk'][s] * JM3[(p, s)] for s in S3) for p in P3}
    jo_p = {p: sum(PR3[t][p]['masuk'][s] * JO3[(p, s)] for s in S3) for p in P3}
    shift = {}
    for s in S3:
        cad = v('L2.E3.SHIFT_CADANGAN', s=s)
        jps = hk * v('L2.E3.JAM_SHIFT', s=s) * v('L2.E3.LINI', s=s) * (1 - HENTI3[s])
        kurang = max(F(0), jm_s[s] - avail[s])
        buka = F(min(cad, math.ceil(kurang / jps))) if (cad and jps) else F(0)
        biaya = buka * v('L2.E3.BIAYA_SHIFT_DASAR', s=s) * IUPAH[t] * (1 + SK[t]['upah'])
        shift[s] = dict(cad=cad, jps=jps, kurang=kurang, buka=buka, biaya=biaya)
    CAP3[t] = dict(hk=hk, avail=avail, jm_s=jm_s, jo_s=jo_s, util=util, umax=umax, fs=fs, jm_p=jm_p, jo_p=jo_p,
                   shift=shift, shift_tot=sum(shift[s]['biaya'] for s in S3),
                   jm_tot=sum(jm_p.values()), jo_tot=sum(jo_p.values()))

# K-33 butir 1: upah harian dan borongan E3 (tanpa shift)
UV3 = {}
for t in T:
    tot = F(0); rinci = {}
    for p in P3:
        x = F(0)
        for s in S3:
            if BASIS3[s] == 'JAM': x += PR3[t][p]['masuk'][s] * JO3[(p, s)] * TARIF_JAM
            elif BASIS3[s] == 'BORONG': x += PR3[t][p]['keluar'][s] * v('L2.E3.TARIF_BORONG', s=s)
        x *= IUPAH[t] * (1 + SK[t]['upah'])
        rinci[p] = x; tot += x
    UV3[t] = dict(p=rinci, tot=tot)

# K-23a, K-23b, K-15 ikutan
KOEF_B = {'ubin grade kedua': 'L3.PRD15.PORSI_GRADE_B', 'afal dan pecahan': 'L3.PRD15.PORSI_AFAL'}
HARGA_B = {'ubin grade kedua': 'L3.PRD15.HARGA_GRADE_B', 'afal dan pecahan': 'L3.PRD15.HARGA_AFAL'}
VB = {t: {} for t in T}
for t in T:
    for b in B3:
        per_p = {p: PR3[t][p]['masuk']['sortir'] * v(KOEF_B[b], p=p) for p in P3}
        hj = v(HARGA_B[b], t) * (1 + SK[t]['harga'])
        pct = v('L3.PRD15.BIAYA_IKUT_E3', t, b=b)
        nrv = hj * (1 - pct)
        VB[t][b] = dict(per_p=per_p, vol=sum(per_p.values()), hj=hj, pct=pct, nrv=nrv)
KREDIT3 = {t: {p: sum(VB[t][b]['per_p'][p] * VB[t][b]['nrv'] for b in B3) for p in P3} for t in T}
IK = {t: {} for t in T}
for b in B3:
    sq, sv = sa('L2.E3.STOK_IKUTAN_UNIT', b=b), sa('L2.E3.SALDO_IKUTAN', b=b)
    for t in T:
        x = VB[t][b]
        target = VB[nxt(t)][b]['vol'] * v('L2.E3.DIO_IKUTAN', t, b=b) / DAYS[t]
        jual = max(F(0), sq + x['vol'] - target)
        masuk_rp = x['vol'] * x['nrv']
        den = sq + x['vol']
        avg = (sv + masuk_rp) / den if den else F(0)
        hpp = jual * avg
        pdpt = jual * x['hj']
        olah = pdpt * x['pct']
        IK[t][b] = dict(sq=sq, sv=sv, terbentuk=x['vol'], target=target, jual=jual, masuk_rp=masuk_rp, avg=avg, hpp=hpp,
                        pdpt=pdpt, olah=olah, eq=sq + x['vol'] - jual, ev=sv + masuk_rp - hpp)
        sq, sv = sq + x['vol'] - jual, sv + masuk_rp - hpp

# K-24..K-27 bahan E3
KEL3 = {m: atr('m', 'E3', m).get('L3.PRD15.KELOMPOK_BAHAN_E3', '') or txt('L3.PRD15.KELOMPOK_BAHAN_E3', m=m) for m in M3}
REWORK3 = {p: v('L3.PRD15.REJECT_MENTAH', p=p) * v('L3.PRD15.PORSI_DAUR_MENTAH', p=p) + v('L3.PRD15.REGRIND_RATE', p=p) for p in P3}
RESEP_MASUK3 = {(p, m): (v('L3.PRD15.PORSI_BODY', p=p, m=m) * v('L3.PRD15.KG_BODY_M2', p=p) if KEL3[m] == 'BODY' else F(0))
                for p in P3 for m in M3}
RK_ID = {'glasir': 'L3.PRD15.GLASIR_M2', 'tinta digital': 'L3.PRD15.TINTA_M2', 'kemasan dan karton ubin': 'L3.PRD15.KEMASAN_M2'}
RESEP_KELUAR3 = {(p, m): (v(RK_ID[m], p=p) if m in RK_ID else F(0)) for p in P3 for m in M3}
def pakai3(t, p, m):
    r = PR3[t][p]
    std = r['inp'] * RESEP_MASUK3[(p, m)] * (1 - REWORK3[p]) + r['prod'] * RESEP_KELUAR3[(p, m)]
    return std * (1 + v('L2.E3.SELISIH_PAKAI', t, m=m))
USE3 = {t: {(p, m): pakai3(t, p, m) for p in P3 for m in M3} for t in T}
LANDED3 = {t: {m: v('L3.PRD15.HARGA_PO_E3', t, m=m) + v('L3.PRD15.ONGKOS_E3', t, m=m)
               - v('L3.PRD15.POTONGAN_E3', t, m=m) * v('L3.PRD15.PORSI_POTONG_E3', t, m=m) for m in M3} for t in T}
HB3 = {t: {m: (LANDED3[t][m] / (1 - v('L3.PRD15.SUSUT_TERIMA_E3', t, m=m)) * (1 + SK[t]['bahan'])
               if (1 - v('L3.PRD15.SUSUT_TERIMA_E3', t, m=m)) else F(0)) for m in M3} for t in T}
BH3 = {t: {} for t in T}
for m in M3:
    sq, sv = sa('L2.E3.STOK_UNIT', m=m), sa('L2.E3.SALDO_BAHAN', m=m)
    for t in T:
        use = sum(USE3[t][(p, m)] for p in P3); use_n = sum(USE3[nxt(t)][(p, m)] for p in P3)
        target = use_n * v('L3.PRD15.HARI_STOK_E3', t, m=m) / DAYS[t]
        beli = max(F(0), use + target - sq)
        beli_rp = beli * HB3[t][m]
        den = sq + beli
        avg = (sv + beli_rp) / den if den else F(0)
        BH3[t][m] = dict(sq=sq, sv=sv, use=use, use_n=use_n, target=target, beli=beli, h=HB3[t][m], beli_rp=beli_rp,
                         avg=avg, use_rp=use * avg, eq=sq + beli - use, ev=sv + beli_rp - use * avg)
        sq, sv = BH3[t][m]['eq'], BH3[t][m]['ev']

# K-28 energi E3
def eu3(p, s, j):
    if s == 'giling dan spray dryer' and j == 'gas': return v('L3.PRD15.GAS_SPRAY', p=p)
    if s == 'giling dan spray dryer' and j == 'listrik': return v('L3.PRD15.LISTRIK_GILING', p=p)
    if s == 'kiln' and j == 'gas': return v('L3.PRD15.GAS_KILN', p=p)
    return v('L2.E3.ENERGI_UNIT', p=p, s=s, j=j)
EN3 = {t: {} for t in T}
for t in T:
    for p in P3:
        rinci = {(s, j): PR3[t][p]['masuk'][s] * eu3(p, s, j) * v('L3.PRD15.HARGA_ENERGI_E3', t, j=j) * IINF[t] * (1 + SK[t]['energi'])
                 for s in S3 for j in J3}
        EN3[t][p] = dict(rinci=rinci, tot=sum(rinci.values()))

# ================================================================== ENGINE E2
REV2 = {t: {} for t in T}
for t in T:
    for p in P2:
        for c in C2:
            vol = v('L2.E2.VOL_JUAL', t, p=p, c=c) * (1 + SK[t]['vol'])
            h = v('L2.E2.HARGA', t, p=p, c=c) * (1 + SK[t]['harga'])
            kot = vol * h
            pot = kot * v('L3.PRD15.TRADE_E2', t, c=c)
            kl = kot * v('L2.E2.KLAIM_PCT', t, p=p, c=c)
            ret = (kot - pot) * v('L3.PRD15.RETUR_E2', t, p=p, c=c)
            REV2[t][(p, c)] = dict(vol=vol, h=h, kot=kot, pot=pot, kl=kl, ret=ret, neto=kot - pot - kl - ret)
NETO2 = {t: {c: sum(REV2[t][(p, c)]['neto'] for p in P2) for c in C2} for t in T}
PINT2 = {c: v('L2.E2.PORSI_INTERNAL', c=c) for c in C2}
INTERNAL2 = {t: sum(NETO2[t][c] * PINT2[c] for c in C2) for t in T}
JUAL2 = {t: {p: sum(REV2[t][(p, c)]['vol'] for c in C2) for p in P2} for t in T}

REJ_ID = {'slip casting': 'L3.PRD15.TUANG_REJECT', 'pengeringan dan rapikan': 'L3.PRD15.RETAK_KERING',
          'glasir sanitasi': 'L3.PRD15.REJECT_GLASIR_E2', 'pembakaran sanitasi': 'L3.PRD15.REJECT_BAKAR_E2',
          'sortir sanitasi': 'L3.PRD15.REJECT_SORTIR_E2'}
REJ2 = {(p, s): v(REJ_ID[s], p=p) for p in P2 for s in S2}
def hilir2(p, s):
    r = F(1)
    for s2 in S2[S2.index(s):]: r *= 1 - REJ2[(p, s2)]
    return r
HIL2 = {(p, s): hilir2(p, s) for p in P2 for s in S2}
JM2 = {(p, s): (v('L3.PRD15.JAM_KILN_E2', p=p) if s == 'pembakaran sanitasi' else v('L2.E2.JAM_MESIN_UNIT', p=p, s=s))
       for p in P2 for s in S2}
JO2 = {(p, s): v('L3.PRD15.JAM_ORANG_E2', p=p, s=s) for p in P2 for s in S2}
HENTI2 = {s: (v('L3.PRD15.HENTI_KILN_E2') if s == 'pembakaran sanitasi' else v('L2.E2.HENTI_PCT', s=s)) for s in S2}
BASIS2 = {s: txt('L2.E2.BASIS_UPAH', s=s) for s in S2}

PR2 = {t: {} for t in T}
for p in P2:
    aw = sa('L2.E2.STOK_JADI_UNIT', p=p)
    for t in T:
        target = JUAL2[nxt(t)][p] * v('L2.E2.DIO_JADI', t, p=p) / DAYS[t]
        prod = max(F(0), JUAL2[t][p] + target - aw)
        ak = aw + prod - JUAL2[t][p]
        masuk = {s: prod / HIL2[(p, s)] for s in S2}
        keluar = {s: masuk[s] * (1 - REJ2[(p, s)]) for s in S2}
        PR2[t][p] = dict(awal=aw, jual=JUAL2[t][p], target=target, prod=prod, akhir=ak, masuk=masuk, keluar=keluar,
                         inp=masuk[S2[0]], reject=masuk[S2[0]] - prod)
        aw = ak

CAP2 = {}
for t in T:
    hk = HK[t]
    avail = {s: hk * v('L2.E2.SHIFT', s=s) * v('L2.E2.JAM_SHIFT', s=s) * v('L2.E2.LINI', s=s) * (1 - HENTI2[s]) for s in S2}
    jm_ps = {(p, s): PR2[t][p]['masuk'][s] * JM2[(p, s)] for p in P2 for s in S2}
    jm_s = {s: sum(jm_ps[(p, s)] for p in P2) for s in S2}
    util = {s: (jm_s[s] / avail[s] if avail[s] else F(0)) for s in S2}
    umax = max(util.values())
    fs = min(F(1), umax / v('L3.PRD15.KAP_NORMAL_E2'))
    jm_p = {p: sum(jm_ps[(p, s)] for s in S2) for p in P2}
    jo_p = {p: sum(PR2[t][p]['masuk'][s] * JO2[(p, s)] for s in S2) for p in P2}
    shift = {}
    for s in S2:
        cad = v('L2.E2.SHIFT_CADANGAN', s=s)
        jps = hk * v('L2.E2.JAM_SHIFT', s=s) * v('L2.E2.LINI', s=s) * (1 - HENTI2[s])
        kurang = max(F(0), jm_s[s] - avail[s])
        buka = F(min(cad, math.ceil(kurang / jps))) if (cad and jps) else F(0)
        biaya = buka * v('L2.E2.BIAYA_SHIFT_DASAR', s=s) * IUPAH[t] * (1 + SK[t]['upah'])
        shift[s] = dict(cad=cad, jps=jps, kurang=kurang, buka=buka, biaya=biaya)
    shift_p = {p: sum((shift[s]['biaya'] * jm_ps[(p, s)] / jm_s[s] if jm_s[s] else F(0)) for s in S2) for p in P2}
    CAP2[t] = dict(hk=hk, avail=avail, jm_ps=jm_ps, jm_s=jm_s, util=util, umax=umax, fs=fs, jm_p=jm_p, jo_p=jo_p,
                   shift=shift, shift_tot=sum(shift[s]['biaya'] for s in S2), shift_p=shift_p,
                   jm_tot=sum(jm_p.values()), jo_tot=sum(jo_p.values()))

UV2 = {}
for t in T:
    rinci = {}
    for p in P2:
        x = F(0)
        for s in S2:
            if BASIS2[s] == 'JAM': x += PR2[t][p]['masuk'][s] * JO2[(p, s)] * TARIF_JAM
            elif BASIS2[s] == 'BORONG': x += PR2[t][p]['keluar'][s] * v('L2.E2.TARIF_BORONG', s=s)
        rinci[p] = x * IUPAH[t] * (1 + SK[t]['upah'])
    UV2[t] = dict(p=rinci, tot=sum(rinci.values()))

KW2 = {t: {p: PR2[t][p]['reject'] * v('L3.PRD15.GRADE_B_E2', t, p=p) * v('L3.PRD15.NRV_B_E2', t, p=p) for p in P2} for t in T}

# bahan E2 (K-124..K-127)
KEL2 = {m: atr('m', 'E2', m).get('L3.PRD15.KELOMPOK_BAHAN_E2', '') or txt('L3.PRD15.KELOMPOK_BAHAN_E2', m=m) for m in M2}
BASISPAKAI2 = {m: txt('L2.E2.BASIS_PAKAI', m=m) for m in M2}
CETAKAN2 = {p: (1 / v('L3.PRD15.UMUR_TUANG', p=p) if v('L3.PRD15.UMUR_TUANG', p=p) else F(0)) for p in P2}
def resep2(p, m):
    if KEL2[m] == 'SLIP': return v('L3.PRD15.BERAT_SLIP', p=p) * v('L3.PRD15.PORSI_SLIP', p=p, m=m)
    if KEL2[m] == 'CETAKAN': return CETAKAN2[p]
    if m == 'glasir sanitasi': return v('L3.PRD15.GLASIR_UNIT', p=p)
    if KEL2[m] == 'KEMASAN': return v('L3.PRD15.KEMASAN_UNIT_E2', p=p)
    return v('L2.E2.RESEP', p=p, m=m)
RESEP2 = {(p, m): resep2(p, m) for p in P2 for m in M2}
DAUR2 = {p: v('L3.PRD15.DAUR_SLIP', p=p) for p in P2}
def pakai2(t, p, m):
    r = PR2[t][p]
    if BASISPAKAI2[m] == 'BAGUS': std = r['prod'] * RESEP2[(p, m)]
    else: std = r['inp'] * RESEP2[(p, m)] * (1 - DAUR2[p])
    return std * (1 + v('L2.E2.SELISIH_PAKAI', t, m=m))
USE2 = {t: {(p, m): pakai2(t, p, m) for p in P2 for m in M2} for t in T}
def landed2(t, m):
    sus = v('L3.PRD15.SUSUT_TERIMA_E2', t, m=m)
    x = v('L3.PRD15.HARGA_PO_E2', t, m=m) + v('L3.PRD15.ONGKOS_E2', t, m=m) - v('L3.PRD15.POTONGAN_E2', t, m=m) * v('L3.PRD15.PORSI_POTONG_E2', t, m=m)
    return x / (1 - sus) if (1 - sus) else F(0)
LANDED2 = {t: {m: landed2(t, m) for m in M2} for t in T}
HB2 = {t: {m: LANDED2[t][m] * (1 + SK[t]['bahan']) for m in M2} for t in T}
BH2 = {t: {} for t in T}
for m in M2:
    sq, sv = sa('L2.E2.STOK_UNIT', m=m), sa('L2.E2.SALDO_BAHAN', m=m)
    for t in T:
        use = sum(USE2[t][(p, m)] for p in P2); use_n = sum(USE2[nxt(t)][(p, m)] for p in P2)
        target = use_n * v('L3.PRD15.HARI_STOK_E2', t, m=m) / DAYS[t]
        beli = max(F(0), use + target - sq)
        beli_rp = beli * HB2[t][m]
        den = sq + beli
        avg = (sv + beli_rp) / den if den else F(0)
        BH2[t][m] = dict(sq=sq, sv=sv, use=use, use_n=use_n, target=target, beli=beli, h=HB2[t][m], beli_rp=beli_rp,
                         avg=avg, use_rp=use * avg, eq=sq + beli - use, ev=sv + beli_rp - use * avg)
        sq, sv = BH2[t][m]['eq'], BH2[t][m]['ev']

def eu2(p, s, j):
    if s == 'slip casting' and j == 'listrik': return v('L3.PRD15.LISTRIK_SLIP', p=p)
    if s == 'pembakaran sanitasi' and j == 'gas': return v('L3.PRD15.GAS_SAN', p=p)
    return v('L2.E2.ENERGI_UNIT', p=p, s=s, j=j)
EN2 = {t: {} for t in T}
for t in T:
    for p in P2:
        rinci = {(s, j): PR2[t][p]['keluar'][s] * eu2(p, s, j) * v('L3.PRD15.HARGA_ENERGI_E2', t, j=j) * IINF[t] * (1 + SK[t]['energi'])
                 for s in S2 for j in J2}
        EN2[t][p] = dict(rinci=rinci, tot=sum(rinci.values()))

# ================================================================== LAPIS UMUM: aset tetap, sewa, prepaid
FA = {t: {} for t in T}
for a in A:
    tuj = atr('a', 'L1', a).get('L1.11.TUJUAN') or txt('L1.11.TUJUAN', a=a)
    umur = v('L1.11.UMUR', a=a); sisa = v('L1.11.NILAI_SISA', a=a); tgl = txt('L1.11.TGL', a=a)
    siap = txt('L1.11.BULAN_SIAP', a=a); lepas = txt('L1.11.BULAN_LEPAS', a=a)
    harga, akum, adp = sa('L1.11.HARGA', a=a), sa('L1.11.AKUM', a=a), sa('L1.11.ADP', a=a)
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=v('L1.11.CAPEX', t, a=a), peny=F(0),
                 lepas_h=F(0), lepas_ak=F(0), hasil=F(0), laba=F(0), pindah=F(0))
        adp += d['capex']
        if siap == t:
            d['pindah'] = adp; harga += adp; adp = F(0)
        if lepas == t:
            d['hasil'] = v('L1.11.HASIL_JUAL', t, a=a)
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum)
            harga, akum = F(0), F(0)
        else:
            start = tgl if tgl else siap
            if harga > 0 and start and mi(t) >= mi(start) and mi(t) < mi(start) + umur:
                d['peny'] = (harga - sisa) / umur
                akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=tuj)
        FA[t][a] = d

S_MULAI = txt('L1.12.MULAI_SEWA', l=SEWA); S_MASA = int(v('L1.12.MASA_SEWA', l=SEWA)); S_DISK = v('L1.12.DISKONTO', l=SEWA)
S_TUJ = atr('l', 'L1', SEWA).get('L1.12.TUJUAN_SEWA') or txt('L1.12.TUJUAN_SEWA', l=SEWA)
S_BAYAR0 = v('L1.12.BAYAR_SEWA', S_MULAI, l=SEWA)
r_ = S_DISK / 12
PV = S_BAYAR0 * (1 - (1 + r_) ** (-S_MASA)) / r_ * (1 + r_)
LS = {}
liab, rou = sa('L1.12.LIAB_SEWA', l=SEWA), sa('L1.12.ROU', l=SEWA)
for t in T:
    d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0))
    if mi(t) >= mi(S_MULAI) and mi(t) < mi(S_MULAI) + S_MASA:
        if t == S_MULAI:
            d['tambah'] = PV; liab += PV; rou += PV
        else:
            d['bunga'] = liab * r_; liab += d['bunga']
        d['bayar'] = v('L1.12.BAYAR_SEWA', t, l=SEWA); liab -= d['bayar']
        d['peny'] = PV / S_MASA; rou -= d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
    LS[t] = d

PP = {}
pre0 = sa('L1.12.PREPAID_SALDO'); pre = pre0
sisa_awal = pre0
MASA = v('L1.12.MASA_MANFAAT'); SISA_MASA = v('L1.12.SISA_MASA_AWAL')
cic_awal = pre0 / (SISA_MASA if SISA_MASA else MASA) if (SISA_MASA or MASA) else F(0)
for t in T:
    a0 = min(cic_awal, sisa_awal); sisa_awal -= a0
    amort = a0
    for tb in T:
        bay = v('L1.12.PREPAID_BAYAR', tb)
        if bay and mi(t) >= mi(tb) and mi(t) < mi(tb) + MASA:
            amort += bay / MASA
    bayar = v('L1.12.PREPAID_BAYAR', t)
    PP[t] = dict(awal=pre, bayar=bayar, amort=amort, amort_awal=a0, akhir=pre + bayar - amort)
    pre = PP[t]['akhir']

PENY_TUJ = {t: {u: sum(FA[t][a]['peny'] for a in A if FA[t][a]['tuj'] == u) + (LS[t]['peny'] if S_TUJ == u else 0)
                for u in ['PABRIK', 'JUAL', 'UMUM']} for t in T}

# ================================================================== SDM (K-50..K-58)
BPJS_PROG = [('kes', 'L1.9.TARIF_KES', 'L1.9.BATAS_KES'), ('jht', 'L1.9.TARIF_JHT', 'L1.9.BATAS_JHT'),
             ('jkk', 'L1.9.TARIF_JKK', 'L1.9.BATAS_JKK'), ('jkm', 'L1.9.TARIF_JKM', 'L1.9.BATAS_JKM'),
             ('jp', 'L1.9.TARIF_JP', 'L1.9.BATAS_JP')]
SD = {t: {} for t in T}
thr_b = {k: sa('L1.9.UTANG_THR', k=k) for k in K}; bon_b = {k: sa('L1.9.UTANG_BONUS', k=k) for k in K}
for t in T:
    nmon = int(t[-2:])
    for k in K:
        hc = v('L1.9.HC_DASAR', t, k=k) + v('L1.9.HC_KHUSUS', t, k=k)
        dasar = (v('L1.9.GAJI_POKOK', t, k=k) + v('L1.9.TUNJANGAN', t, k=k)) * IUPAH[t] * (1 + SK[t]['upah'])
        gaji = hc * dasar * (1 + v('L1.9.LEMBUR_PCT', t, k=k))
        harian = (UV3[t]['tot'] + CAP3[t]['shift_tot'] + UV2[t]['tot'] + CAP2[t]['shift_tot']) if k == 'LANGSUNG' else F(0)
        thr = hc * dasar * v('L1.9.FAKTOR_THR', t, k=k) / 12
        bon = hc * dasar * v('L1.9.FAKTOR_BONUS', t, k=k) / 12
        bp = {}
        for nm, tid, bid in BPJS_PROG:
            bt = v(bid, t)
            bp[nm] = hc * (min(dasar, bt) if bt else dasar) * v(tid, t)
        bpjs = sum(bp.values())
        thr_aw = thr_b[k]; thr_bayar = thr_aw + thr if nmon == int(v('L1.9.BULAN_THR', t)) else F(0)
        thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]; bon_bayar = bon_aw + bon if nmon == int(v('L1.9.BULAN_BONUS', t)) else F(0)
        bon_b[k] = bon_aw + bon - bon_bayar
        tot = gaji + harian + thr + bon + bpjs
        ug = (gaji + harian) * v('L1.9.HARI_BAYAR_GAJI', t) / DAYS[t]
        ub = bpjs * v('L1.9.HARI_BAYAR_BPJS', t) / DAYS[t]
        SD[t][k] = dict(hc=hc, dasar=dasar, gaji=gaji, harian=harian, thr=thr, bon=bon, bp=bp, bpjs=bpjs, tot=tot,
                        ug=ug, ub=ub, thr_aw=thr_aw, thr_bayar=thr_bayar, thr_ak=thr_b[k], bon_ak=bon_b[k], bon_bayar=bon_bayar)

# ================================================================== overhead, upah langsung, biaya produk
POOL_ID = {'listrik pabrik': 'LISTRIK', 'air dan utilitas': 'AIR', 'pemeliharaan mesin': 'PEML_MESIN',
           'pemeliharaan bangunan': 'PEML_BANG', 'rumah tangga pabrik': 'RT_PABRIK', 'mutu dan laboratorium': 'MUTU',
           'asuransi pabrik': 'ASURANSI_PABRIK'}
TARIF_POOL = ['listrik pabrik', 'air dan utilitas', 'pemeliharaan mesin']
JO_POOL = ('SDM tidak langsung', 'staf pabrik', 'rumah tangga pabrik')

def engine_cost(E, t, P, G, PB, CAP, PR, USE, BH, M, EN, kredit, wip_b, fgv_b, hari_wip, upah_fn):
    I = IINF[t]
    pool = {'SDM tidak langsung': SD[t]['TIDAK_LANGSUNG']['tot'] * PB, 'staf pabrik': SD[t]['STAF_PABRIK']['tot'] * PB,
            'penyusutan pabrik': PENY_TUJ[t]['PABRIK'] * PB}
    for g, sid in POOL_ID.items():
        x = v(f'L2.{E}.POOL_{sid}_DASAR', t) * I
        if g == 'listrik pabrik': x *= 1 + SK[t]['energi']
        pool[g] = x
    keg = {}
    for g in TARIF_POOL:
        x = v(f'L2.{E}.POOL_{POOL_ID[g]}_TARIF', t) * CAP[t]['jm_tot'] * I
        if g == 'listrik pabrik': x *= 1 + SK[t]['energi']
        keg[g] = x
    basis = {}
    for g in G:
        if g in JO_POOL: basis[g] = CAP[t]['jo_p']
        elif g == 'pemeliharaan bangunan': basis[g] = {p: v(f'L2.{E}.LUAS_PRODUK', t, p=p) for p in P}
        elif g == 'mutu dan laboratorium': basis[g] = {p: PR[t][p]['prod'] for p in P}
        else: basis[g] = CAP[t]['jm_p']
    var = {g: pool[g] * v(f'L2.{E}.POOL_VAR_PCT', t, g=g) for g in G}
    tet = {g: pool[g] - var[g] for g in G}
    serap = {g: tet[g] * CAP[t]['fs'] for g in G}
    idle = sum(tet[g] - serap[g] for g in G)
    alok = {p: {} for p in P}
    for g in G:
        sb = sum(basis[g].values())
        if sb:
            for p in P: alok[p][g] = (var[g] + serap[g]) * basis[g][p] / sb
        else:
            idle += var[g] + serap[g]
            for p in P: alok[p][g] = F(0)
    kegp = {p: (sum(keg.values()) * CAP[t]['jm_p'][p] / CAP[t]['jm_tot'] if CAP[t]['jm_tot'] else F(0)) for p in P}
    upah = upah_fn(t)
    res = {}
    for p in P:
        bahan = sum(USE[t][(p, m)] * BH[t][m]['avg'] for m in M)
        ovh = sum(alok[p].values()) + kegp[p]
        kr = kredit[t][p] if kredit else F(0)
        biaya = bahan + upah[p] + EN[t][p]['tot'] + ovh - kr
        wip1 = biaya * v(f'L2.{E}.HARI_WIP', t, p=p) / DAYS[t]
        sel = biaya + wip_b[p] - wip1
        r = PR[t][p]
        den = r['awal'] + r['prod']
        cpp = (fgv_b[p] + sel) / den if den else F(0)
        hpp = r['jual'] * cpp
        fg1 = fgv_b[p] + sel - hpp
        res[p] = dict(bahan=bahan, upah=upah[p], en=EN[t][p]['tot'], ovh=ovh, kegp=kegp[p], alok=alok[p], kredit=kr,
                      biaya=biaya, wip0=wip_b[p], wip1=wip1, sel=sel, fg0=fgv_b[p], cpp=cpp, hpp=hpp, fg1=fg1)
        wip_b[p] = wip1; fgv_b[p] = fg1
    tunai = sum(pool[g] for g in POOL_ID) + sum(keg.values()) + sum(EN[t][p]['tot'] for p in P)
    res['_'] = dict(pool=pool, keg=keg, basis=basis, var=var, tet=tet, serap=serap, idle=idle, tunai=tunai,
                    kontrol=sum(res[p]['ovh'] for p in P) + idle - sum(pool.values()) - sum(keg.values()))
    return res

def upah3(t):
    L = SD[t]['LANGSUNG']['tot'] * PB3
    return {p: L * CAP3[t]['jo_p'][p] / CAP3[t]['jo_tot'] for p in P3}
UP2 = {}
def upah2(t):
    L = SD[t]['LANGSUNG']['tot'] * PB2
    sisa = L - (UV2[t]['tot'] + CAP2[t]['shift_tot'])
    d = {}
    for p in P2:
        b3 = sisa * CAP2[t]['jo_p'][p] / CAP2[t]['jo_tot']
        d[p] = UV2[t]['p'][p] + CAP2[t]['shift_p'][p] + b3
    UP2[t] = dict(L=L, sisa=sisa, b3={p: sisa * CAP2[t]['jo_p'][p] / CAP2[t]['jo_tot'] for p in P2})
    return d

CO3, CO2 = {}, {}
w3 = {p: sa('L2.E3.SALDO_WIP', p=p) for p in P3}; f3 = {p: sa('L2.E3.SALDO_JADI', p=p) for p in P3}
w2 = {p: sa('L2.E2.SALDO_WIP', p=p) for p in P2}; f2 = {p: sa('L2.E2.SALDO_JADI', p=p) for p in P2}
for t in T:
    CO3[t] = engine_cost('E3', t, P3, G3, PB3, CAP3, PR3, USE3, BH3, M3, EN3, KREDIT3, w3, f3, None, upah3)
    CO2[t] = engine_cost('E2', t, P2, G2, PB2, CAP2, PR2, USE2, BH2, M2, EN2, None, w2, f2, None, upah2)

BP3 = {t: sum(CO3[t][p]['hpp'] for p in P3) + CO3[t]['_']['idle'] + sum(IK[t][b]['hpp'] for b in B3) for t in T}
BP2 = {t: sum(CO2[t][p]['hpp'] for p in P2) + CO2[t]['_']['idle'] for t in T}

# ================================================================== laporan lapis umum
GA_ID = ['SEWA_KANTOR', 'UTIL_KANTOR', 'KOMUNIKASI', 'ATK', 'PERJALANAN', 'PROFESIONAL', 'IZIN', 'ASURANSI', 'TI',
         'PEML_KANTOR', 'REPRESENTASI', 'SUMBANGAN', 'BANK', 'LAIN_UMUM']
TPPN = v('L1.13.TARIF_PPN'); PMASUK = v('L1.13.PORSI_PPN_MASUKAN')
R = {}
st = dict(kas=sa('L1.15.KAS'), piut={c: sa('L1.14.PIUTANG', c=c) for c in C}, ckpn={c: sa('L1.14.CKPN_SALDO', c=c) for c in C},
          akr=sa('L1.12.AKRUAL'), ub=sa('L1.14.UTANG_BAHAN'), ul=sa('L1.14.UTANG_LAIN'), imb=sa('L1.9.LIAB_IMBALAN'),
          ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'), prov=sa('L1.12.PROVISI'),
          pinj={f: sa('L1.12.PINJAMAN', f=f) for f in FAS}, modal=sa('L1.13.MODAL'), sl=sa('L1.13.SALDO_LABA'),
          oci=sa('L1.13.AKUM_OCI'), ptg=sa('L1.13.PAJAK_TANGGUHAN_SALDO'),
          ug={k: sa('L1.9.UTANG_GAJI', k=k) for k in K}, ubp={k: sa('L1.9.UTANG_BPJS', k=k) for k in K},
          lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0))
JENIS = {f: (atr('f', 'L1', f).get('L1.12.JENIS') or txt('L1.12.JENIS', f=f)) for f in FAS}
KI = [f for f in FAS if JENIS[f] == 'BERJANGKA']; RV = [f for f in FAS if JENIS[f] == 'REVOLVER'][0]

def open_bs():
    piut = sum(st['piut'].values()); ck = sum(st['ckpn'].values())
    pers = (sum(sa('L2.E3.SALDO_BAHAN', m=m) for m in M3) + sum(sa('L2.E2.SALDO_BAHAN', m=m) for m in M2)
            + sum(sa('L2.E3.SALDO_WIP', p=p) + sa('L2.E3.SALDO_JADI', p=p) for p in P3)
            + sum(sa('L2.E2.SALDO_WIP', p=p) + sa('L2.E2.SALDO_JADI', p=p) for p in P2)
            + sum(sa('L2.E3.SALDO_IKUTAN', b=b) for b in B3))
    mka = piut - ck + pers + sa('L1.12.PREPAID_SALDO') + sa('L1.14.UM_PEMASOK')
    mkl = (st['ub'] + st['ul'] + st['akr'] + sum(thr0.values()) + sum(st['ug'].values()) + sum(st['ubp'].values())
           + sum(sa('L1.9.UTANG_BONUS', k=k) for k in K) + st['imb'] + st['pph'] + st['ppn'] + st['prov'])
    fa = sum(sa('L1.11.HARGA', a=a) - sa('L1.11.AKUM', a=a) + sa('L1.11.ADP', a=a) for a in A)
    aset = st['kas'] + mka + fa + sa('L1.12.ROU', l=SEWA) + st['ptg']
    liab = mkl + sum(st['pinj'].values()) + sa('L1.12.LIAB_SEWA', l=SEWA)
    return dict(mka=mka, mkl=mkl, aset=aset, liab=liab, pers=pers, ek=st['modal'] + st['sl'] + st['oci'])
thr0 = {k: sa('L1.9.UTANG_THR', k=k) for k in K}
OPEN = open_bs()
prev = dict(mka=OPEN['mka'], mkl=OPEN['mkl'])

for t in T:
    D = DAYS[t]; I = IINF[t]
    # pendapatan (K-142)
    neto_c = {c: NETO3[t].get(c, F(0)) + NETO2[t].get(c, F(0)) for c in C}
    dasar_c = {c: NETO3[t].get(c, F(0)) * (1 - PINT3.get(c, F(0))) + NETO2[t].get(c, F(0)) * (1 - PINT2.get(c, F(0))) for c in C}
    pdpt_ik = sum(IK[t][b]['pdpt'] for b in B3); pdpt_kw = sum(KW2[t].values())
    internal = INTERNAL3[t] + INTERNAL2[t]
    pend = sum(neto_c.values()) + pdpt_ik + pdpt_kw - internal
    hpp = BP3[t] + BP2[t] - internal
    # beban penjualan (K-40..K-44)
    unit_c = {c: sum(REV3[t][(p, c)]['vol'] for p in P3 if c in C3) + sum(REV2[t][(p, c)]['vol'] for p in P2 if c in C2) for c in C}
    kirim = sum(unit_c[c] * v('L1.8.KIRIM_UNIT', t, c=c) for c in C)
    komisi = sum(neto_c[c] * v('L1.8.KOMISI_PCT', t, c=c) for c in C)
    promosi = v('L1.8.PROMOSI_DASAR', t) * I
    listing = sum(v('L1.8.LISTING', t, c=c) for c in C)
    olah = sum(IK[t][b]['olah'] for b in B3)
    piut = {c: dasar_c[c] * (1 + v('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN) * v('L1.14.DSO', t, c=c) / D for c in C}
    ckpn = {c: piut[c] * v('L1.14.CKPN_PCT', t, c=c) for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + PENY_TUJ[t]['JUAL'] + bck + olah
    # beban umum (K-45)
    ga = {g: v(f'L1.10.{g}_DASAR', t, d=DEPT) * I for g in GA_ID}
    ga_tot = sum(ga.values())
    imbal = v('L1.9.IMBALAN_KERJA', t)
    alok_ent = v('L1.18.BIAYA_BERSAMA', t) * v('L1.18.PORSI_ENTITAS', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + PENY_TUJ[t]['UMUM'] + imbal + PP[t]['amort'] + alok_ent
    # lain-lain
    laba_lepas = sum(FA[t][a]['laba'] for a in A)
    prov_beban = v('L1.12.PROVISI_BEBAN', t)
    lain = laba_lepas + v('L1.15.LAIN_LAIN', t) - prov_beban
    ebit = pend - hpp - bj - bu + lain
    peny_tot = sum(FA[t][a]['peny'] for a in A) + LS[t]['peny']
    bunga = {f: st['pinj'][f] * v('L1.12.BUNGA_PCT', t, f=f) / 12 for f in FAS}
    pdpt_bunga = v('L1.15.PDPT_BUNGA', t)
    keu = sum(bunga.values()) + LS[t]['bunga'] - pdpt_bunga
    lsp = ebit - keu
    # PPh (K-83..K-87)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += v('L1.13.KOREKSI', t)
    pkp = st['lsp_ytd'] + st['kor_ytd'] - v('L1.13.RUGI_FISKAL_AWAL', t)
    pph_ytd = max(F(0), pkp) * v('L1.13.TARIF_PPH', t)
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    ptg_akhir = v('L1.13.PAJAK_TANGGUHAN_SALDO', t) if raw('L1.13.PAJAK_TANGGUHAN_SALDO', t) not in (None, '') else st['ptg']
    b_tangguhan = st['ptg'] - ptg_akhir
    lb = lsp - pph - b_tangguhan
    # PPN (K-80..K-82)
    ppn_k = (sum(dasar_c[c] * v('L1.13.PORSI_KENA_PPN', t, c=c) for c in C) + pdpt_ik + pdpt_kw) * TPPN
    beli3 = sum(BH3[t][m]['beli_rp'] for m in M3); beli2 = sum(BH2[t][m]['beli_rp'] for m in M2)
    beli_bersih = beli3 + beli2 - internal
    tunai3 = CO3[t]['_']['tunai']; tunai2 = CO2[t]['_']['tunai']
    dasar_lain = ga_tot + tunai3 + tunai2 + kirim + promosi + listing + olah
    capex = sum(FA[t][a]['capex'] for a in A)
    ppn_m = (beli_bersih + dasar_lain + capex) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph25 = v('L1.13.PPH25', t); pph29 = v('L1.13.BAYAR_PPH29', t)
    pph_akhir = st['pph'] + pph - pph25 - pph29
    # modal kerja (K-90..K-96)
    ub = beli_bersih * (1 + TPPN * PMASUK) * v('L1.14.DPO_BAHAN', t) / D
    ul = dasar_lain * (1 + TPPN * PMASUK) * v('L1.14.DPO_LAIN', t) / D
    akr = (ga_tot + tunai3 + tunai2) * v('L1.12.HARI_AKRUAL', t) / D
    pesangon = v('L1.9.BAYAR_PESANGON', t); ukur = v('L1.9.UKUR_ULANG', t)
    imb = st['imb'] + imbal - pesangon + ukur
    prov = st['prov'] + prov_beban - v('L1.12.PROVISI_PAKAI', t)
    pers_b = sum(BH3[t][m]['ev'] for m in M3) + sum(BH2[t][m]['ev'] for m in M2)
    pers_w = sum(CO3[t][p]['wip1'] for p in P3) + sum(CO2[t][p]['wip1'] for p in P2)
    pers_j = sum(CO3[t][p]['fg1'] for p in P3) + sum(CO2[t][p]['fg1'] for p in P2)
    pers_i = sum(IK[t][b]['ev'] for b in B3)
    um_pemasok = v('L1.14.UM_PEMASOK', t); um_pel = sum(v('L1.14.UM_PELANGGAN', t, c=c) for c in C)
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    mka = sum(piut.values()) - sum(ckpn.values()) + pers_b + pers_w + pers_j + pers_i + PP[t]['akhir'] + um_pemasok
    mkl = ub + ul + um_pel + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + prov
    # arus kas (K-103)
    op = lb + peny_tot + b_tangguhan - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl']) - ukur
    hasil = sum(FA[t][a]['hasil'] for a in A)
    inv = hasil - capex
    cair = sum(v('L1.12.CAIR', t, f=f) for f in KI); angs = sum(v('L1.12.ANGSURAN', t, f=f) for f in KI)
    div = v('L1.13.DIVIDEN', t); setor_modal = v('L1.13.SETOR_MODAL', t)
    fin0 = cair - angs - LS[t]['pokok'] + setor_modal - div
    kas_pre = st['kas'] + op + inv + fin0
    kmin = v('L1.12.KAS_MIN', t); plafon = v('L1.12.PLAFON', t, f=RV)
    if kas_pre < kmin: rv = min(kmin - kas_pre, plafon - st['pinj'][RV])
    else: rv = -min(kas_pre - kmin, st['pinj'][RV])
    fin = fin0 + rv; kas = kas_pre + rv
    # kas metode langsung (pemeriksaan independen)
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['harian'] - (SD[t][k]['ug'] - st['ug'][k]) + SD[t][k]['bpjs']
                  - (SD[t][k]['ub'] - st['ubp'][k]) + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    masuk = (sum(dasar_c[c] * (1 + v('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN) for c in C) - (sum(piut.values()) - sum(st['piut'].values()))
             + (pdpt_ik + pdpt_kw) * (1 + TPPN) + hasil + pdpt_bunga + v('L1.15.LAIN_LAIN', t) + max(F(0), rv) + cair + setor_modal)
    keluar = (beli_bersih * (1 + TPPN * PMASUK) - (ub - st['ub']) + dasar_lain * (1 + TPPN * PMASUK) - (ul - st['ul']) - (akr - st['akr'])
              + komisi + sdm_kas + pesangon + PP[t]['bayar'] + capex * (1 + TPPN * PMASUK) + LS[t]['bayar']
              + sum(bunga.values()) + angs + setor + pph25 + pph29 + div + max(F(0), -rv) + alok_ent)
    kas_langsung = st['kas'] + masuk - keluar
    # neraca (K-102)
    fa_h = sum(FA[t][a]['h'] for a in A); fa_ak = sum(FA[t][a]['ak'] for a in A); adp = sum(FA[t][a]['adp'] for a in A)
    pinj = dict(st['pinj'])
    for f in KI: pinj[f] = st['pinj'][f] + v('L1.12.CAIR', t, f=f) - v('L1.12.ANGSURAN', t, f=f)
    pinj[RV] = st['pinj'][RV] + rv
    sl = st['sl'] + lb - div
    oci = -ukur
    akum_oci = st['oci'] + oci
    modal = st['modal'] + setor_modal
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + ptg_akhir
    liab = mkl + sum(pinj.values()) + LS[t]['liab']
    ek = modal + sl + akum_oci
    R[t] = dict(neto_c=neto_c, dasar_c=dasar_c, pdpt_ik=pdpt_ik, pdpt_kw=pdpt_kw, internal=internal, pend=pend, hpp=hpp,
                unit_c=unit_c, kirim=kirim, komisi=komisi, promosi=promosi, listing=listing, olah=olah, piut=piut, ckpn=ckpn,
                bck=bck, bj=bj, ga=ga, ga_tot=ga_tot, imbal=imbal, bu=bu, laba_lepas=laba_lepas, lain=lain, ebit=ebit,
                peny_tot=peny_tot, ebitda=ebit + peny_tot, bunga=bunga, pdpt_bunga=pdpt_bunga, keu=keu, lsp=lsp, pkp=pkp,
                pph_ytd=pph_ytd, pph=pph, b_tangguhan=b_tangguhan, lb=lb, ppn_k=ppn_k, beli3=beli3, beli2=beli2,
                beli_bersih=beli_bersih, tunai3=tunai3, tunai2=tunai2, dasar_lain=dasar_lain, capex=capex, ppn_m=ppn_m,
                setor=setor, ppn_awal=st['ppn'], ppn_akhir=ppn_akhir, pph_awal=st['pph'], pph25=pph25, pph29=pph29,
                pph_akhir=pph_akhir, ub=ub, ul=ul, akr=akr, imb=imb, prov=prov, pers_b=pers_b, pers_w=pers_w, pers_j=pers_j,
                pers_i=pers_i, thr=thr, bon=bon, ug=ug, ubp=ubp, mka=mka, mkl=mkl, mka0=prev['mka'], mkl0=prev['mkl'],
                op=op, hasil=hasil, inv=inv, fin0=fin0, kas_pre=kas_pre, rv=rv, fin=fin, kas0=st['kas'], kas=kas,
                kas_langsung=kas_langsung, fa_h=fa_h, fa_ak=fa_ak, adp=adp, pinj=pinj, pinj0=dict(st['pinj']), sl=sl,
                sl0=st['sl'], oci=oci, akum_oci=akum_oci, modal=modal, aset=aset, liab=liab, ek=ek, rou=LS[t]['rou'],
                liab_sewa=LS[t]['liab'], prepaid=PP[t]['akhir'], ptg=ptg_akhir, angs=angs, div=div, kmin=kmin)
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, prov=prov,
              pinj=pinj, sl=sl, oci=akum_oci, modal=modal, ptg=ptg_akhir,
              ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K})
    prev = dict(mka=mka, mkl=mkl)

# ================================================================== pemeriksaan
# ------------------------------------------------------------------ revisi 11: akun TB BIAYA_DISERAP (O.2, K-34, K-134)
def biaya_diserap(t):
    """biaya konversi semua produk bulan itu per engine: {engine: (upah langsung, energi proses, overhead)}; tanpa bahan, kredit ikutan, WIP"""
    return {e: tuple(sum((F(x_) for x_ in kol), F(0)) for kol in ([CO[t][p]['upah'] for p in P_], [EN[t][p]['tot'] for p in P_], [CO[t][p]['ovh'] for p in P_]))
            for e, CO, EN, P_ in (('E3', CO3, EN3, P3), ('E2', CO2, EN2, P2))}
def biaya_diserap_uji(t):
    """jalan kedua (butir Pemeriksaan O.2): SDM tiga kelompok pabrik + penyusutan PABRIK + overhead tunai K-66 (termasuk energi) - menganggur"""
    return (sum(SD[t][k]['tot'] for k in ('LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK')) + PENY_TUJ[t]['PABRIK']
            + CO3[t]['_']['tunai'] + CO2[t]['_']['tunai'] - CO3[t]['_']['idle'] - CO2[t]['_']['idle'])

CHECK = []
for t in T:
    x = R[t]
    mut_bahan = sum(BH3[t][m]['sv'] + BH3[t][m]['beli_rp'] - BH3[t][m]['use_rp'] - BH3[t][m]['ev'] for m in M3)
    CHECK.append(dict(t=t, bs=x['aset'] - x['liab'] - x['ek'], kas_langsung=x['kas'] - x['kas_langsung'],
                      kas=x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas'],
                      alok3=CO3[t]['_']['kontrol'], alok2=CO2[t]['_']['kontrol'], mut_bahan=mut_bahan,
                      upah2=sum(CO2[t][p]['upah'] for p in P2) - SD[t]['LANGSUNG']['tot'] * PB2,
                      upah3=sum(CO3[t][p]['upah'] for p in P3) - SD[t]['LANGSUNG']['tot'] * PB3))
OPEN_CHECK = dict(tb=sum(TB0.values()), bs=OPEN['aset'] - OPEN['liab'] - OPEN['ek'])

if __name__ == '__main__':
    print('pembuka: jumlah TB', OPEN_CHECK['tb'], '; aset-liab-ekuitas', float(OPEN_CHECK['bs']))
    for c in CHECK: print({k: (float(v_) if not isinstance(v_, str) else v_) for k, v_ in c.items()})
    for t in T:
        print(t, 'util E3', {s: round(float(x), 4) for s, x in CAP3[t]['util'].items()}, 'fs', float(CAP3[t]['fs']),
              'shift', {s: float(CAP3[t]['shift'][s]['buka']) for s in S3})
        print(t, 'util E2', {s: round(float(x), 4) for s, x in CAP2[t]['util'].items()}, 'fs', float(CAP2[t]['fs']),
              'shift', {s: float(CAP2[t]['shift'][s]['buka']) for s in S2})
        print(t, 'internal', float(INTERNAL3[t]), 'beli ubin E2', float(BH2[t]['ubin lantai paket proyek']['beli_rp']))
        print(t, 'pend', float(R[t]['pend']), 'hpp', float(R[t]['hpp']), 'lb', float(R[t]['lb']), 'kas', float(R[t]['kas']), 'rv', float(R[t]['rv']))
    unused = [k for k in ISI if k not in USED]
    print('isian tak terpakai:', unused)
