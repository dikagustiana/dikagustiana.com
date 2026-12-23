# Hitung tangan KUNCI PRD-20 (penyusun kunci), langsung dari KEBIJAKAN.md PRD-20 dan masukan/ apa adanya.
# Tidak membaca registry, paket, mesin, atau tertutup/. Presisi penuh (Fraction); pembulatan hanya saat menulis.
# Skenario (SKEN_*) kosong di masukan: faktor (1 + skenario) = 1 dan tidak ditulis di rumus.
import csv, math
from fractions import Fraction as F

OUT = '/home/claude/backtest/PRD-20'
MAS = OUT + '/masukan'

# ------------------------------------------------------------------ pembaca masukan
def rd(name):
    with open(f'{MAS}/{name}', encoding='utf-8') as f:
        return list(csv.DictReader(f))

PER = rd('periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}

def pidx(s):
    if not s: return frozenset()
    return frozenset(tuple(x.split('=', 1)) for x in s.split('|'))

ISI = {}
for r in rd('isian.csv'):
    ISI[(r['id'], pidx(r['indeks']), r['periode'])] = r['nilai']

def num(v):
    try: return F(v)
    except (ValueError, ZeroDivisionError): return v

def g(id_, t=None, **ix):
    """nilai isian (Fraction atau teks); kosong = 0 (K-04)."""
    k = frozenset(ix.items())
    if t is not None and (id_, k, t) in ISI: return num(ISI[(id_, k, t)])
    if (id_, k, '*') in ISI: return num(ISI[(id_, k, '*')])
    return F(0)

def has(id_, t=None, **ix):
    k = frozenset(ix.items())
    return (id_, k, t) in ISI or (id_, k, '*') in ISI

SA = {}
for r in rd('saldo_awal.csv'):
    SA[(r['id'], pidx(r['indeks']))] = F(r['nilai'])
def sa(id_, **ix): return SA.get((id_, frozenset(ix.items())), F(0))

TB0 = {r['akun']: F(r['nilai']) for r in rd('tb_awal.csv')}

ANG = rd('anggota.csv')
def mem(dim, lk): return [r['anggota'] for r in ANG if r['dimensi'] == dim and r['lingkup'] == lk]

C = mem('c', 'L1')
C3 = mem('c', 'E3'); C2 = mem('c', 'E2')
P3 = mem('p', 'E3'); P2 = mem('p', 'E2')
S3 = mem('s', 'E3'); S2 = mem('s', 'E2')
M3 = mem('m', 'E3'); M2 = mem('m', 'E2')
G = mem('g', 'E3'); assert G == mem('g', 'E2')
B3 = mem('b', 'E3')
K = mem('k', 'L1'); A = mem('a', 'L1'); FAS = mem('f', 'L1'); DEPT = mem('d', 'L1')[0]; SEWA = mem('l', 'L1')[0]
PAPAN = P3[0]; SEB = B3[0]
LUAR, TRF = C3
EKS, LOK, PRY = C2
GERG, KILN = S3
KOMP, RAKIT, FIN, KEMAS = S2

def ti(t): return T.index(t)
def nxt(t): i = ti(t); return T[i + 1] if i < len(T) - 1 else t   # K-03
def mi(ym): y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
def rnd(x):
    x = F(x)
    return int(math.floor(x + F(1, 2))) if x >= 0 else -int(math.floor(-x + F(1, 2)))
def fmt(x, d=2):
    s = f"{float(F(x)):,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')

# ------------------------------------------------------------------ kalender dan indeks (K-05, K-07)
HK = {t: DAYS[t] - g('L1.1.HARI_LIBUR', t) for t in T}
IINF, IUPAH = {}, {}
a_, b_ = F(1), F(1)
for t in T:
    a_ *= 1 + g('L1.1.INFLASI', t); b_ *= 1 + g('L1.1.NAIK_UPAH', t)
    IINF[t], IUPAH[t] = a_, b_

# ================================================================== E2: volume, harga, pendapatan (K-110..K-116)
VOL2 = {t: {(p, c): g('L2.E2.VOL_JUAL', t, p=p, c=c) for p in P2 for c in C2} for t in T}
def harga2(t, p, c):
    if c == EKS: return g('L3.PRD20.HARGA_KONTRAK_USD', t, p=p) * g('L1.1.KURS', t)   # K-110
    return g('L2.E2.HARGA', t, p=p, c=c)
REV2 = {t: {} for t in T}
for t in T:
    for p in P2:
        for c in C2:
            v = VOL2[t][(p, c)]; h = harga2(t, p, c); kot = v * h
            pot = kot * g('L3.PRD20.TRADE_E2', t, c=c)
            kl = kot * g('L2.E2.KLAIM_PCT', t, p=p, c=c)
            ret = (kot - pot) * g('L3.PRD20.RETUR_E2', t, p=p, c=c)
            REV2[t][(p, c)] = dict(v=v, h=h, kot=kot, pot=pot, kl=kl, ret=ret, neto=kot - pot - kl - ret)

# ================================================================== E2: rencana produksi, alur stasiun (K-121a, K-123)
JUAL2 = {t: {p: sum(VOL2[t][(p, c)] for c in C2) for p in P2} for t in T}
REJ = {p: {KOMP: g('L3.PRD20.REJECT_KOMPONEN', p=p), RAKIT: g('L3.PRD20.REJECT_RAKIT', p=p),
           FIN: g('L3.PRD20.REJECT_FINISH', p=p), KEMAS: F(0)} for p in P2}
PR2 = {t: {} for t in T}
for p in P2:
    aw = sa('L2.E2.STOK_JADI_UNIT', p=p)
    for t in T:
        tgt = JUAL2[nxt(t)][p] * g('L2.E2.DIO_JADI', t, p=p) / DAYS[t]
        prod = max(F(0), JUAL2[t][p] + tgt - aw)
        ak = aw + prod - JUAL2[t][p]
        uin, uout = {}, {}
        for k_, s in enumerate(S2):
            fh = F(1)
            for s2 in S2[k_:]: fh *= 1 - REJ[p][s2]
            uin[s] = prod / fh; uout[s] = uin[s] * (1 - REJ[p][s])
        PR2[t][p] = dict(aw=aw, jual=JUAL2[t][p], tgt=tgt, prod=prod, ak=ak, uin=uin, uout=uout,
                         inp=uin[KOMP], reject=uin[KOMP] - prod)
        aw = ak

# jam, utilisasi, shift E2 (K-120, K-122, K-122a)
def jm2(p, s): return g('L3.PRD20.JAM_MESIN_KOMP', p=p) if s == KOMP else g('L2.E2.JAM_MESIN_UNIT', p=p, s=s)
def jo2(p, s):
    if s == KOMP: return g('L3.PRD20.JAM_KOMPONEN', p=p)
    if s == RAKIT: return g('L3.PRD20.JAM_RAKIT', p=p)
    if s == FIN: return g('L3.PRD20.JAM_FINISH_DASAR', p=p) * (1 + g('L3.PRD20.FINISH_ULANG', p=p))
    return g('L3.PRD20.JAM_KEMAS_E2', p=p)
BASIS2 = {s: g('L2.E2.BASIS_UPAH', s=s) if s != RAKIT else g('L3.PRD20.BASIS_UPAH_RAKIT') for s in S2}
TARIF_BOR2 = {s: (g('L3.PRD20.TARIF_BORONG_RAKIT') if s == RAKIT else g('L2.E2.TARIF_BORONG', s=s)) for s in S2}
TJAM = g('L1.9.TARIF_JAM_HARIAN')
CAP2 = {}
for t in T:
    hk = HK[t]
    avail = {s: hk * g('L2.E2.SHIFT', s=s) * g('L2.E2.JAM_SHIFT', s=s) * g('L2.E2.LINI', s=s) * (1 - g('L2.E2.HENTI_PCT', s=s)) for s in S2}
    jmps = {(p, s): PR2[t][p]['uin'][s] * jm2(p, s) for p in P2 for s in S2}
    jops = {(p, s): PR2[t][p]['uin'][s] * jo2(p, s) for p in P2 for s in S2}
    jm_s = {s: sum(jmps[(p, s)] for p in P2) for s in S2}
    util = {s: (jm_s[s] / avail[s] if avail[s] else F(0)) for s in S2}
    umax = max(util.values())
    fs = min(F(1), umax / g('L3.PRD20.KAP_NORMAL_E2'))
    shift = {}
    for s in S2:
        jps = hk * g('L2.E2.JAM_SHIFT', s=s) * g('L2.E2.LINI', s=s) * (1 - g('L2.E2.HENTI_PCT', s=s))
        cad = g('L2.E2.SHIFT_CADANGAN', s=s)
        kur = max(F(0), jm_s[s] - avail[s])
        n = min(cad, math.ceil(kur / jps)) if (cad and jps) else 0
        shift[s] = dict(jps=jps, kur=kur, n=F(n), biaya=n * g('L2.E2.BIAYA_SHIFT_DASAR', s=s) * IUPAH[t])
    jm_p = {p: sum(jmps[(p, s)] for s in S2) for p in P2}
    jo_p = {p: sum(jops[(p, s)] for s in S2) for p in P2}
    # upah harian dan borongan E2 per produk (K-133 butir 1)
    uv = {}
    for p in P2:
        x = F(0)
        for s in S2:
            if BASIS2[s] == 'JAM': x += jops[(p, s)] * TJAM
            elif BASIS2[s] == 'BORONG': x += PR2[t][p]['uout'][s] * TARIF_BOR2[s]
        uv[p] = x * IUPAH[t]
    # biaya shift ke produk (K-133 butir 2)
    shp = {p: sum((shift[s]['biaya'] * jmps[(p, s)] / jm_s[s]) if jm_s[s] else F(0) for s in S2) for p in P2}
    CAP2[t] = dict(avail=avail, jmps=jmps, jops=jops, jm_s=jm_s, util=util, umax=umax, fs=fs, shift=shift,
                   jm_p=jm_p, jo_p=jo_p, uv=uv, uv_tot=sum(uv.values()), shp=shp,
                   shift_tot=sum(shift[s]['biaya'] for s in S2))

# ================================================================== E2: bahan (K-124..K-127) satuan
def resep2(p, m):
    if m == 'papan kayu kering': return g('L3.PRD20.M3_BERSIH', p=p) * g('L3.PRD20.FAKTOR_SISA', p=p)
    if m == 'hardware dan fitting': return g('L3.PRD20.HARDWARE_UNIT', p=p)
    if m == 'lem': return g('L3.PRD20.LEM_UNIT', p=p)
    if m == 'cat dan bahan finishing': return g('L3.PRD20.CAT_UNIT', p=p) * (1 + g('L3.PRD20.FINISH_ULANG', p=p))
    if m == 'amplas dan thinner': return g('L3.PRD20.AMPLAS_UNIT', p=p)
    if m == 'kemasan dan karton mebel': return g('L3.PRD20.KEMASAN_MEBEL', p=p)
    raise KeyError(m)
SEL2 = {m: (g('L3.PRD20.SELISIH_KAYU') if m == 'papan kayu kering' else F(0)) for m in M2}
KEL2 = {m: g('L3.PRD20.KELOMPOK_BAHAN_E2', m=m) for m in M2}
USE2 = {t: {(p, m): PR2[t][p]['inp'] * resep2(p, m) * (1 - g('L3.PRD20.DAUR_REJECT_E2', p=p)) * (1 + SEL2[m])
            for p in P2 for m in M2} for t in T}
QB2 = {t: {} for t in T}
for m in M2:
    sq = sa('L2.E2.STOK_UNIT', m=m)
    for t in T:
        use = sum(USE2[t][(p, m)] for p in P2)
        usen = sum(USE2[nxt(t)][(p, m)] for p in P2)
        tgt = usen * g('L3.PRD20.HARI_STOK_E2', m=m) / DAYS[t]
        beli = max(F(0), use + tgt - sq)
        QB2[t][m] = dict(sq=sq, use=use, usen=usen, tgt=tgt, beli=beli, eq=sq + beli - use)
        sq = sq + beli - use
def landed2(t, m):
    if KEL2[m] != 'BELI': return F(0)
    l = (g('L3.PRD20.HARGA_PO_E2', t, m=m) + g('L3.PRD20.ONGKOS_E2', t, m=m)
         - g('L3.PRD20.POTONGAN_E2', t, m=m) * g('L3.PRD20.PORSI_POTONG_E2', t, m=m))
    su = 1 - g('L3.PRD20.SUSUT_TERIMA_E2', t, m=m)
    return l / su if su else F(0)

# ================================================================== E3: volume, rencana (K-10, K-23, K-142)
TRVOL = {t: QB2[t]['papan kayu kering']['beli'] for t in T}         # K-142
VOL3 = {t: {LUAR: g('L2.E3.VOL_JUAL', t, p=PAPAN, c=LUAR), TRF: TRVOL[t]} for t in T}
JUAL3 = {t: VOL3[t][LUAR] + VOL3[t][TRF] for t in T}
REND = {GERG: g('L3.PRD20.REND_GERGAJI', p=PAPAN), KILN: 1 - g('L3.PRD20.SUSUT_KILN', p=PAPAN)}
SEBPCT = g('L3.PRD20.SEBETAN_PCT', p=PAPAN)
PR3 = {}
aw = sa('L2.E3.STOK_JADI_UNIT', p=PAPAN)
for t in T:
    tgt = JUAL3[nxt(t)] * g('L2.E3.DIO_JADI', p=PAPAN) / DAYS[t]
    prod = max(F(0), JUAL3[t] + tgt - aw)
    ak = aw + prod - JUAL3[t]
    min_kiln = prod / REND[KILN]
    min_g = min_kiln / REND[GERG]
    uin = {GERG: min_g, KILN: min_kiln}
    uout = {GERG: min_g * REND[GERG], KILN: prod}
    PR3[t] = dict(aw=aw, jual=JUAL3[t], tgt=tgt, prod=prod, ak=ak, uin=uin, uout=uout, inp=min_g,
                  seb=min_g * SEBPCT)
    aw = ak

JM3 = {GERG: g('L3.PRD20.JAM_GERGAJI', p=PAPAN), KILN: g('L3.PRD20.JAM_KILN_M3', p=PAPAN)}
JO3 = {s: g('L3.PRD20.JAM_ORANG_E3', p=PAPAN, s=s) for s in S3}
BASIS3 = {s: g('L2.E3.BASIS_UPAH', s=s) for s in S3}
CAP3 = {}
for t in T:
    hk = HK[t]
    avail = {s: hk * g('L2.E3.SHIFT', s=s) * g('L2.E3.JAM_SHIFT', s=s) * g('L2.E3.LINI', s=s) * (1 - g('L2.E3.HENTI_PCT', s=s)) for s in S3}
    jm_s = {s: PR3[t]['uin'][s] * JM3[s] for s in S3}
    jo_s = {s: PR3[t]['uin'][s] * JO3[s] for s in S3}
    util = {s: (jm_s[s] / avail[s] if avail[s] else F(0)) for s in S3}
    umax = max(util.values())
    fs = min(F(1), umax / g('L3.PRD20.KAP_NORMAL_E3'))
    shift = {}
    for s in S3:
        jps = hk * g('L2.E3.JAM_SHIFT', s=s) * g('L2.E3.LINI', s=s) * (1 - g('L2.E3.HENTI_PCT', s=s))
        cad = g('L2.E3.SHIFT_CADANGAN', s=s)
        kur = max(F(0), jm_s[s] - avail[s])
        n = min(cad, math.ceil(kur / jps)) if (cad and jps) else 0
        shift[s] = dict(jps=jps, kur=kur, n=F(n), biaya=n * g('L2.E3.BIAYA_SHIFT_DASAR', s=s) * IUPAH[t])
    uv = F(0)
    for s in S3:
        if BASIS3[s] == 'JAM': uv += jo_s[s] * TJAM
        elif BASIS3[s] == 'BORONG': uv += PR3[t]['uout'][s] * g('L2.E3.TARIF_BORONG', s=s)
    uv *= IUPAH[t]
    CAP3[t] = dict(avail=avail, jm_s=jm_s, jo_s=jo_s, util=util, umax=umax, fs=fs, shift=shift,
                   jm=sum(jm_s.values()), jo=sum(jo_s.values()), uv=uv,
                   shift_tot=sum(shift[s]['biaya'] for s in S3))

# E3 bahan satuan (K-24, K-26)
USE3 = {t: {m: PR3[t]['inp'] * g('L2.E3.RESEP_MASUK', p=PAPAN, m=m) * (1 + g('L2.E3.SELISIH_PAKAI', m=m)) for m in M3} for t in T}
def landed3(t, m):
    return (g('L3.PRD20.HARGA_PO_E3', t, m=m) + g('L3.PRD20.ONGKOS_E3', t, m=m)
            - g('L3.PRD20.POTONGAN_E3', t, m=m) * g('L3.PRD20.PORSI_POTONG_E3', t, m=m))
def harga3(t, m):
    su = 1 - g('L3.PRD20.SUSUT_TERIMA_E3', t, m=m)
    return landed3(t, m) / su if su else F(0)
BH3 = {t: {} for t in T}
for m in M3:
    sq, sv = sa('L2.E3.STOK_UNIT', m=m), sa('L2.E3.SALDO_BAHAN', m=m)
    for t in T:
        use = USE3[t][m]; usen = USE3[nxt(t)][m]
        tgt = usen * g('L3.PRD20.HARI_STOK_E3', m=m) / DAYS[t]
        beli = max(F(0), use + tgt - sq)
        h = harga3(t, m); beli_rp = beli * h
        avg = (sv + beli_rp) / (sq + beli) if (sq + beli) else F(0)
        use_rp = use * avg
        BH3[t][m] = dict(sq=sq, sv=sv, use=use, usen=usen, tgt=tgt, beli=beli, landed=landed3(t, m), h=h,
                         beli_rp=beli_rp, avg=avg, use_rp=use_rp, eq=sq + beli - use, ev=sv + beli_rp - use_rp)
        sq, sv = sq + beli - use, sv + beli_rp - use_rp

# sebetan (K-15, K-23a, K-23b)
HSEB = g('L3.PRD20.HARGA_SEBETAN'); BSEB = g('L3.PRD20.BIAYA_SEBETAN')
NRVSEB = HSEB * (1 - BSEB)
SB = {}
sq, sv = sa('L2.E3.STOK_IKUTAN_UNIT', b=SEB), sa('L2.E3.SALDO_IKUTAN', b=SEB)
for t in T:
    terb = PR3[t]['seb']; masuk = terb * NRVSEB
    tgt = PR3[nxt(t)]['seb'] * g('L2.E3.DIO_IKUTAN', b=SEB) / DAYS[t]
    jual = max(F(0), sq + terb - tgt)
    avg = (sv + masuk) / (sq + terb) if (sq + terb) else F(0)
    hpp = jual * avg
    pdpt = jual * HSEB
    SB[t] = dict(sq=sq, sv=sv, terb=terb, masuk=masuk, tgt=tgt, jual=jual, avg=avg, hpp=hpp, pdpt=pdpt,
                 beban=pdpt * BSEB, eq=sq + terb - jual, ev=sv + masuk - hpp)
    sq, sv = SB[t]['eq'], SB[t]['ev']

# ================================================================== aset tetap, sewa, prepaid (K-60..K-65)
AS = {}
for a in A:
    AS[a] = dict(tuj=g('L1.11.TUJUAN', a=a), umur=g('L1.11.UMUR', a=a), sisa=g('L1.11.NILAI_SISA', a=a),
                 tgl=(g('L1.11.TGL', a=a) if has('L1.11.TGL', a=a) else None),
                 siap=(g('L1.11.BULAN_SIAP', a=a) if has('L1.11.BULAN_SIAP', a=a) else None),
                 lepas=(g('L1.11.BULAN_LEPAS', a=a) if has('L1.11.BULAN_LEPAS', a=a) else None),
                 h0=sa('L1.11.HARGA', a=a), ak0=sa('L1.11.AKUM', a=a), adp0=sa('L1.11.ADP', a=a))
FA = {t: {} for t in T}
for a in A:
    d0 = AS[a]; harga, akum, adp = d0['h0'], d0['ak0'], d0['adp0']
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, capex=g('L1.11.CAPEX', t, a=a) if has('L1.11.CAPEX', t, a=a) and ('L1.11.CAPEX', frozenset({('a', a)}), t) in ISI else F(0),
                 peny=F(0), hasil=F(0), laba=F(0), pindah=F(0), lepas_h=F(0), lepas_ak=F(0))
        adp += d['capex']
        if d0['siap'] == t:
            d['pindah'] = adp; harga += adp; adp = F(0)
        if d0['lepas'] == t:
            d['hasil'] = g('L1.11.HASIL_JUAL', t, a=a)
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum)
            harga, akum = F(0), F(0)
        else:
            start = d0['tgl'] or d0['siap']
            if harga > 0 and start and mi(start) <= mi(t) < mi(start) + d0['umur']:
                d['peny'] = (harga - d0['sisa']) / d0['umur']; akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=d0['tuj'])
        FA[t][a] = d

SW_MULAI = g('L1.12.MULAI_SEWA', l=SEWA); SW_MASA = g('L1.12.MASA_SEWA', l=SEWA); SW_DISK = g('L1.12.DISKONTO', l=SEWA)
SW_TUJ = g('L1.12.TUJUAN_SEWA', l=SEWA)
r_ = SW_DISK / 12
bayar_sewa = {t: g('L1.12.BAYAR_SEWA', t, l=SEWA) if ('L1.12.BAYAR_SEWA', frozenset({('l', SEWA)}), t) in ISI else F(0) for t in T}
SW_BAYAR = bayar_sewa[SW_MULAI]
PV = SW_BAYAR * (1 - (1 + r_) ** (-int(SW_MASA))) / r_ * (1 + r_)
LS = {}
liab, rou = sa('L1.12.LIAB_SEWA', l=SEWA), sa('L1.12.ROU', l=SEWA)
for t in T:
    d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0))
    if mi(SW_MULAI) <= mi(t) < mi(SW_MULAI) + SW_MASA:
        if t == SW_MULAI:
            d['tambah'] = PV; liab += PV; rou += PV
        else:
            d['bunga'] = liab * r_; liab += d['bunga']
        d['bayar'] = bayar_sewa[t]; liab -= d['bayar']
        d['peny'] = PV / SW_MASA; rou -= d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
    LS[t] = d

PP = {}
pre0 = sa('L1.12.PREPAID_SALDO'); MM = g('L1.12.MASA_MANFAAT')
pre = pre0; sisa0 = pre0
for t in T:
    am0 = min(sisa0, pre0 / MM) if MM else F(0); sisa0 -= am0
    amort = am0
    for t2 in T:
        v = g('L1.12.PREPAID_BAYAR', t2) if ('L1.12.PREPAID_BAYAR', frozenset(), t2) in ISI else F(0)
        if v and mi(t2) <= mi(t) < mi(t2) + MM: amort += v / MM
    bayar = g('L1.12.PREPAID_BAYAR', t) if ('L1.12.PREPAID_BAYAR', frozenset(), t) in ISI else F(0)
    PP[t] = dict(awal=pre, bayar=bayar, amort=amort, akhir=pre + bayar - amort)
    pre = PP[t]['akhir']

PENY_PABRIK = {t: sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == 'PABRIK') + (LS[t]['peny'] if SW_TUJ == 'PABRIK' else 0) for t in T}

# ================================================================== SDM (K-50..K-58)
BPJS_PROG = [('kes', 'L1.9.TARIF_KES', 'L1.9.BATAS_KES'), ('jht', 'L1.9.TARIF_JHT', 'L1.9.BATAS_JHT'),
             ('jkk', 'L1.9.TARIF_JKK', 'L1.9.BATAS_JKK'), ('jkm', 'L1.9.TARIF_JKM', 'L1.9.BATAS_JKM'),
             ('jp', 'L1.9.TARIF_JP', 'L1.9.BATAS_JP')]
SD = {t: {} for t in T}
thr_b = {k: sa('L1.9.UTANG_THR', k=k) for k in K}; bon_b = {k: sa('L1.9.UTANG_BONUS', k=k) for k in K}
for t in T:
    nmon = int(t[-2:])
    for k in K:
        hc = g('L1.9.HC_DASAR', t, k=k) + g('L1.9.HC_KHUSUS', t, k=k)
        dasar = (g('L1.9.GAJI_POKOK', t, k=k) + g('L1.9.TUNJANGAN', t, k=k)) * IUPAH[t]
        gaji = hc * dasar * (1 + g('L1.9.LEMBUR_PCT', t, k=k))
        harian = F(0); hp = {}
        if k == 'LANGSUNG':
            hp = dict(e3=CAP3[t]['uv'], sh3=CAP3[t]['shift_tot'], e2=CAP2[t]['uv_tot'], sh2=CAP2[t]['shift_tot'])
            harian = sum(hp.values())
        thr = hc * dasar * g('L1.9.FAKTOR_THR', t, k=k) / 12
        bon = hc * dasar * g('L1.9.FAKTOR_BONUS', t, k=k) / 12
        bp = {}
        for nm, tid, bid in BPJS_PROG:
            bt = g(bid, t)
            bp[nm] = hc * (min(dasar, bt) if bt else dasar) * g(tid, t)
        bpjs = sum(bp.values())
        thr_aw = thr_b[k]; thr_bayar = thr_aw + thr if nmon == int(g('L1.9.BULAN_THR', t)) else F(0)
        thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]; bon_bayar = bon_aw + bon if nmon == int(g('L1.9.BULAN_BONUS', t)) else F(0)
        bon_b[k] = bon_aw + bon - bon_bayar
        tot = gaji + harian + thr + bon + bpjs
        ug = (gaji + harian) * g('L1.9.HARI_BAYAR_GAJI', t) / DAYS[t]
        ub = bpjs * g('L1.9.HARI_BAYAR_BPJS', t) / DAYS[t]
        SD[t][k] = dict(hc=hc, dasar=dasar, gaji=gaji, harian=harian, hp=hp, thr=thr, bon=bon, bp=bp, bpjs=bpjs, tot=tot,
                        ug=ug, ub=ub, thr_aw=thr_aw, thr_bayar=thr_bayar, thr_ak=thr_b[k], bon_ak=bon_b[k], bon_bayar=bon_bayar)

PB3 = g('L3.PRD20.PORSI_BERSAMA_E3'); PB2 = g('L3.PRD20.PORSI_BERSAMA_E2')

# ================================================================== pool (K-29, K-29a, K-30..K-32; K-129..K-132)
POOLKEY = {'listrik pabrik': 'LISTRIK', 'air dan utilitas': 'AIR', 'pemeliharaan mesin': 'PEML_MESIN',
           'pemeliharaan bangunan': 'PEML_BANG', 'rumah tangga pabrik': 'RT_PABRIK', 'mutu dan laboratorium': 'MUTU',
           'asuransi pabrik': 'ASURANSI_PABRIK'}
TUNAI = list(POOLKEY)
KEGIATAN = ['listrik pabrik', 'air dan utilitas', 'pemeliharaan mesin']
def pools(t, E, pb):
    I = IINF[t]
    pool = {'SDM tidak langsung': SD[t]['TIDAK_LANGSUNG']['tot'] * pb, 'staf pabrik': SD[t]['STAF_PABRIK']['tot'] * pb,
            'penyusutan pabrik': PENY_PABRIK[t] * pb}
    for gg in TUNAI: pool[gg] = g(f'L2.{E}.POOL_{POOLKEY[gg]}_DASAR', t) * I
    var = {gg: pool[gg] * g(f'L2.{E}.POOL_VAR_PCT', t, g=gg) for gg in G}
    tet = {gg: pool[gg] - var[gg] for gg in G}
    return pool, var, tet
def basis_of(gg, jo, jm, luas, vol):
    if gg in ('SDM tidak langsung', 'staf pabrik', 'rumah tangga pabrik'): return jo
    if gg == 'pemeliharaan bangunan': return luas
    if gg == 'mutu dan laboratorium': return vol
    return jm

# ================================================================== biaya produksi E3 (K-28, K-33..K-37)
EN3_UNIT = {(GERG, 'listrik'): g('L2.E3.ENERGI_UNIT', p=PAPAN, s=GERG, j='listrik'),
            (KILN, 'listrik'): g('L2.E3.ENERGI_UNIT', p=PAPAN, s=KILN, j='listrik'),
            (KILN, 'panas boiler'): g('L3.PRD20.BAKAR_BOILER', p=PAPAN)}
CO3 = {}
wip3, fg3 = sa('L2.E3.SALDO_WIP', p=PAPAN), sa('L2.E3.SALDO_JADI', p=PAPAN)
for t in T:
    I = IINF[t]; cap = CAP3[t]
    en = {k_: PR3[t]['uin'][k_[0]] * v * g('L3.PRD20.HARGA_ENERGI_E3', t, j=k_[1]) * I for k_, v in EN3_UNIT.items()}
    energi = sum(en.values())
    pool, var, tet = pools(t, 'E3', PB3)
    keg = {gg: g(f'L2.E3.POOL_{POOLKEY[gg]}_TARIF', t) * cap['jm'] * I for gg in KEGIATAN}
    serap = {gg: tet[gg] * cap['fs'] for gg in G}
    idle = sum(tet[gg] - serap[gg] for gg in G)
    # satu produk: semua basis jatuh ke papan (basis tidak nol)
    bas = {gg: basis_of(gg, cap['jo'], cap['jm'], g('L2.E3.LUAS_PRODUK', p=PAPAN), PR3[t]['prod']) for gg in G}
    assert all(bas[gg] for gg in G)
    alok = {gg: var[gg] + serap[gg] for gg in G}
    ovh = sum(alok.values()) + sum(keg.values())
    bahan = sum(BH3[t][m]['use_rp'] for m in M3)
    upah = SD[t]['LANGSUNG']['tot'] * PB3
    kredit = SB[t]['masuk']
    biaya = bahan + upah + energi + ovh - kredit
    wip1 = biaya * g('L2.E3.HARI_WIP', p=PAPAN) / DAYS[t]
    sel = biaya + wip3 - wip1
    cpp = (fg3 + sel) / (PR3[t]['aw'] + PR3[t]['prod'])
    hpp = PR3[t]['jual'] * cpp
    fg1 = fg3 + sel - hpp
    CO3[t] = dict(en=en, energi=energi, pool=pool, var=var, tet=tet, keg=keg, serap=serap, idle=idle, alok=alok, ovh=ovh,
                  bahan=bahan, upah=upah, kredit=kredit, biaya=biaya, wip0=wip3, wip1=wip1, sel=sel, fg0=fg3, cpp=cpp,
                  hpp=hpp, hpp_luar=VOL3[t][LUAR] * cpp, hpp_trf=VOL3[t][TRF] * cpp, fg1=fg1,
                  tunai=sum(pool[gg] for gg in TUNAI) + sum(keg.values()) + energi)
    CO3[t]['if_hpp'] = hpp + idle + SB[t]['hpp']
    wip3, fg3 = wip1, fg1

# pendapatan E3 (K-10..K-16)
REV3 = {}
for t in T:
    d = {}
    for c in C3:
        v = VOL3[t][c]
        h = g('L2.E3.HARGA', t, p=PAPAN, c=c) if c == LUAR else CO3[t]['cpp']
        kot = v * h
        pot = kot * g('L3.PRD20.TRADE_E3', t, c=c)
        kl = kot * g('L2.E3.KLAIM_PCT', t, p=PAPAN, c=c)
        ret = (kot - pot) * g('L3.PRD20.RETUR_E3', t, p=PAPAN, c=c)
        pint = g('L3.PRD20.PORSI_INTERNAL_E3') if c == TRF else F(0)
        neto = kot - pot - kl - ret
        d[c] = dict(v=v, h=h, kot=kot, pot=pot, kl=kl, ret=ret, neto=neto, pint=pint, dasar=neto * (1 - pint))
    REV3[t] = d

# ================================================================== E2: harga, bahan Rp, biaya produksi (K-125..K-137)
BH2 = {t: {} for t in T}
for m in M2:
    sv = sa('L2.E2.SALDO_BAHAN', m=m)
    for t in T:
        q = QB2[t][m]
        h = CO3[t]['cpp'] if KEL2[m] == 'INTERNAL' else landed2(t, m)
        beli_rp = q['beli'] * h
        avg = (sv + beli_rp) / (q['sq'] + q['beli']) if (q['sq'] + q['beli']) else F(0)
        use_rp = q['use'] * avg
        BH2[t][m] = dict(q, sv=sv, landed=landed2(t, m), h=h, beli_rp=beli_rp, avg=avg, use_rp=use_rp, ev=sv + beli_rp - use_rp)
        sv = sv + beli_rp - use_rp

EN2_UNIT = {(KOMP, 'listrik'): lambda p: g('L3.PRD20.LISTRIK_E2', p=p),
            (FIN, 'udara tekan'): lambda p: g('L2.E2.ENERGI_UNIT', p=p, s=FIN, j='udara tekan')}
CO2 = {t: {} for t in T}
wip2 = {p: sa('L2.E2.SALDO_WIP', p=p) for p in P2}
fg2 = {p: sa('L2.E2.SALDO_JADI', p=p) for p in P2}
for t in T:
    I = IINF[t]; cap = CAP2[t]
    en = {p: sum(PR2[t][p]['uout'][s] * f_(p) * g('L3.PRD20.HARGA_ENERGI_E2', t, j=j) for (s, j), f_ in EN2_UNIT.items()) * I for p in P2}
    pool, var, tet = pools(t, 'E2', PB2)
    jm_tot = sum(cap['jm_p'].values())
    keg = {gg: g(f'L2.E2.POOL_{POOLKEY[gg]}_TARIF', t) * jm_tot * I for gg in KEGIATAN}
    serap = {gg: tet[gg] * cap['fs'] for gg in G}
    idle = sum(tet[gg] - serap[gg] for gg in G)
    luas = {p: g('L2.E2.LUAS_PRODUK', p=p) for p in P2}
    vol = {p: PR2[t][p]['prod'] for p in P2}
    bas = {gg: basis_of(gg, cap['jo_p'], cap['jm_p'], luas, vol) for gg in G}
    for gg in G:
        if sum(bas[gg].values()) == 0: idle += var[gg] + serap[gg]
    alok = {p: {gg: ((var[gg] + serap[gg]) * bas[gg][p] / sum(bas[gg].values()) if sum(bas[gg].values()) else F(0)) for gg in G} for p in P2}
    kegp = {p: (sum(keg.values()) * cap['jm_p'][p] / jm_tot if jm_tot else F(0)) for p in P2}
    L2tot = SD[t]['LANGSUNG']['tot'] * PB2
    sisa = L2tot - (cap['uv_tot'] + cap['shift_tot'])
    jo_tot = sum(cap['jo_p'].values())
    upah = {p: dict(b1=cap['uv'][p], b2=cap['shp'][p], b3=sisa * cap['jo_p'][p] / jo_tot) for p in P2}
    for p in P2: upah[p]['tot'] = upah[p]['b1'] + upah[p]['b2'] + upah[p]['b3']
    for p in P2:
        bahan = sum(USE2[t][(p, m)] * BH2[t][m]['avg'] for m in M2)
        ovh = sum(alok[p].values()) + kegp[p]
        biaya = bahan + upah[p]['tot'] + en[p] + ovh
        wip1 = biaya * g('L2.E2.HARI_WIP', p=p) / DAYS[t]
        sel = biaya + wip2[p] - wip1
        r = PR2[t][p]
        cpp = (fg2[p] + sel) / (r['aw'] + r['prod'])
        hpp = r['jual'] * cpp
        fg1 = fg2[p] + sel - hpp
        CO2[t][p] = dict(bahan=bahan, upah=upah[p], en=en[p], alok=alok[p], kegp=kegp[p], ovh=ovh, biaya=biaya, wip0=wip2[p],
                         wip1=wip1, sel=sel, fg0=fg2[p], cpp=cpp, hpp=hpp, fg1=fg1)
        wip2[p], fg2[p] = wip1, fg1
    KW = {p: PR2[t][p]['reject'] * g('L3.PRD20.GRADE_KW_E2', p=p) * g('L3.PRD20.NRV_KW_E2', p=p) for p in P2}
    CO2[t]['_'] = dict(pool=pool, var=var, tet=tet, keg=keg, serap=serap, idle=idle, bas=bas, L2tot=L2tot, sisa=sisa,
                       jo_tot=jo_tot, jm_tot=jm_tot, kw=KW, energi=sum(en.values()),
                       tunai=sum(pool[gg] for gg in TUNAI) + sum(keg.values()) + sum(en.values()),
                       hpp=sum(CO2[t][p]['hpp'] for p in P2))
    CO2[t]['_']['if_hpp'] = CO2[t]['_']['hpp'] + idle

# ================================================================== lapis umum: laporan per bulan
NETO_C = {t: {c: (REV3[t][c]['neto'] if c in C3 else sum(REV2[t][(p, c)]['neto'] for p in P2)) for c in C} for t in T}
DASAR_C = {t: {c: (REV3[t][c]['dasar'] if c in C3 else sum(REV2[t][(p, c)]['neto'] for p in P2)) for c in C} for t in T}
UNIT_C = {t: {c: (VOL3[t][c] if c in C3 else sum(VOL2[t][(p, c)] for p in P2)) for c in C} for t in T}
TPPN = g('L1.13.TARIF_PPN'); PMASUK = g('L1.13.PORSI_PPN_MASUKAN'); TPPH = g('L1.13.TARIF_PPH')
GA_IDS = ['L1.10.SEWA_KANTOR_DASAR', 'L1.10.PROFESIONAL_DASAR', 'L1.10.ATK_DASAR']
def gt(id_, t, **ix):
    return g(id_, t, **ix) if (id_, frozenset(ix.items()), t) in ISI or (id_, frozenset(ix.items()), '*') in ISI else F(0)

R = {}
st = dict(kas=sa('L1.15.KAS'), piut={c: sa('L1.14.PIUTANG', c=c) for c in C}, ckpn={c: sa('L1.14.CKPN_SALDO', c=c) for c in C},
          akr=sa('L1.12.AKRUAL'), ub=sa('L1.14.UTANG_BAHAN'), ul=sa('L1.14.UTANG_LAIN'), imb=sa('L1.9.LIAB_IMBALAN'),
          ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'),
          pinj={f_: sa('L1.12.PINJAMAN', f=f_) for f_ in FAS}, modal=sa('L1.13.MODAL'), sl=sa('L1.13.SALDO_LABA'),
          ug={k: sa('L1.9.UTANG_GAJI', k=k) for k in K}, ubp={k: sa('L1.9.UTANG_BPJS', k=k) for k in K},
          lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0))
FBERJ = [f_ for f_ in FAS if g('L1.12.JENIS', f=f_) == 'BERJANGKA'][0]
FREV = [f_ for f_ in FAS if g('L1.12.JENIS', f=f_) == 'REVOLVER'][0]

def pers_open():
    return (sum(sa('L2.E3.SALDO_BAHAN', m=m) for m in M3) + sa('L2.E3.SALDO_WIP', p=PAPAN) + sa('L2.E3.SALDO_JADI', p=PAPAN)
            + sa('L2.E3.SALDO_IKUTAN', b=SEB) + sum(sa('L2.E2.SALDO_BAHAN', m=m) for m in M2)
            + sum(sa('L2.E2.SALDO_WIP', p=p) + sa('L2.E2.SALDO_JADI', p=p) for p in P2))
MKA0 = sum(st['piut'].values()) - sum(st['ckpn'].values()) + pers_open() + pre0
MKL0 = (st['ub'] + st['ul'] + st['akr'] + sum(sa('L1.9.UTANG_THR', k=k) for k in K) + sum(st['ug'].values())
        + sum(st['ubp'].values()) + sum(sa('L1.9.UTANG_BONUS', k=k) for k in K) + st['imb'] + st['pph'] + st['ppn']
        + sa('L1.12.PROVISI'))
FA0 = sum(AS[a]['h0'] - AS[a]['ak0'] + AS[a]['adp0'] for a in A)
ASET0 = st['kas'] + MKA0 + FA0 + sa('L1.12.ROU', l=SEWA)
LIAB0 = MKL0 + sum(st['pinj'].values()) + sa('L1.12.LIAB_SEWA', l=SEWA)
OPEN_CHECK = ASET0 - LIAB0 - st['modal'] - st['sl'] - sa('L1.13.AKUM_OCI')
prev = dict(mka=MKA0, mkl=MKL0)

for t in T:
    D = DAYS[t]; I = IINF[t]
    neto_c, dasar_c, unit_c = NETO_C[t], DASAR_C[t], UNIT_C[t]
    seb = SB[t]['pdpt']; kw = sum(CO2[t]['_']['kw'].values())
    internal = REV3[t][TRF]['neto'] * REV3[t][TRF]['pint']
    pend = sum(neto_c.values()) + seb + kw - internal
    hpp3 = CO3[t]['if_hpp']; hpp2 = CO2[t]['_']['if_hpp']
    hpp = hpp3 + hpp2 - internal
    # beban penjualan
    kirim = sum(unit_c[c] * gt('L1.8.KIRIM_UNIT', t, c=c) for c in C)
    komisi = sum(neto_c[c] * gt('L1.8.KOMISI_PCT', t, c=c) for c in C)
    promosi = g('L1.8.PROMOSI_DASAR', t) * I
    listing = sum(gt('L1.8.LISTING', t, c=c) for c in C)
    piut = {c: dasar_c[c] * (1 + gt('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN) * gt('L1.14.DSO', t, c=c) / D for c in C}
    ckpn = {c: piut[c] * gt('L1.14.CKPN_PCT', t, c=c) for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == 'JUAL') + (LS[t]['peny'] if SW_TUJ == 'JUAL' else 0)
    jual_eng = SB[t]['beban']
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + jual_eng
    # beban umum
    ga = {id_: gt(id_, t, d=DEPT) * I for id_ in GA_IDS}
    ga_tot = sum(ga.values())
    peny_umum = sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == 'UMUM') + (LS[t]['peny'] if SW_TUJ == 'UMUM' else 0)
    imbal = gt('L1.9.IMBALAN_KERJA', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + imbal + PP[t]['amort']
    # lain-lain
    laba_lepas = sum(FA[t][a]['laba'] for a in A)
    lainl = gt('L1.15.LAIN_LAIN', t)
    lain = laba_lepas + lainl
    ebit = pend - hpp - bj - bu + lain
    peny_reg = sum(FA[t][a]['peny'] for a in A)
    peny_tot = peny_reg + LS[t]['peny']
    bunga = {f_: st['pinj'][f_] * g('L1.12.BUNGA_PCT', t, f=f_) / 12 for f_ in FAS}
    pbunga = gt('L1.15.PDPT_BUNGA', t)
    keu = sum(bunga.values()) + LS[t]['bunga'] - pbunga
    lsp = ebit - keu
    st['lsp_ytd'] += lsp; st['kor_ytd'] += gt('L1.13.KOREKSI', t)
    pkp = st['lsp_ytd'] + st['kor_ytd'] - g('L1.13.RUGI_FISKAL_AWAL', t)
    pph_ytd = max(F(0), pkp) * TPPH
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    lb = lsp - pph
    # PPN
    ppn_k = (sum(dasar_c[c] * gt('L1.13.PORSI_KENA_PPN', t, c=c) for c in C) + seb + kw) * TPPN
    beli3 = sum(BH3[t][m]['beli_rp'] for m in M3); beli2 = sum(BH2[t][m]['beli_rp'] for m in M2)
    beli_b = beli3 + beli2 - internal
    tunai = CO3[t]['tunai'] + CO2[t]['_']['tunai']
    dasar_lain = ga_tot + tunai + kirim + promosi + listing + jual_eng
    capex = sum(FA[t][a]['capex'] for a in A)
    ppn_m = (beli_b + dasar_lain + capex) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph25 = gt('L1.13.PPH25', t); pph29 = gt('L1.13.BAYAR_PPH29', t)
    pph_akhir = st['pph'] + pph - pph25 - pph29
    # modal kerja
    ub = beli_b * (1 + TPPN * PMASUK) * g('L1.14.DPO_BAHAN', t) / D
    ul = dasar_lain * (1 + TPPN * PMASUK) * g('L1.14.DPO_LAIN', t) / D
    akr = (ga_tot + tunai) * g('L1.12.HARI_AKRUAL', t) / D
    pesangon = gt('L1.9.BAYAR_PESANGON', t)
    imb = st['imb'] + imbal - pesangon + gt('L1.9.UKUR_ULANG', t)
    pers_b3 = sum(BH3[t][m]['ev'] for m in M3); pers_b2 = sum(BH2[t][m]['ev'] for m in M2)
    pers_w = CO3[t]['wip1'] + sum(CO2[t][p]['wip1'] for p in P2)
    pers_j = CO3[t]['fg1'] + sum(CO2[t][p]['fg1'] for p in P2)
    pers_i = SB[t]['ev']
    pers = pers_b3 + pers_b2 + pers_w + pers_j + pers_i
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    mka = sum(piut.values()) - sum(ckpn.values()) + pers + PP[t]['akhir']
    mkl = ub + ul + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir
    # arus kas
    op = lb + peny_tot - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl'])
    hasil = sum(FA[t][a]['hasil'] for a in A)
    inv = hasil - capex
    cair = gt('L1.12.CAIR', t, f=FBERJ); angs = gt('L1.12.ANGSURAN', t, f=FBERJ)
    div = gt('L1.13.DIVIDEN', t); setm = gt('L1.13.SETOR_MODAL', t)
    fin0 = cair - angs - LS[t]['pokok'] + setm - div
    kas_pre = st['kas'] + op + inv + fin0
    kmin = g('L1.12.KAS_MIN', t); plaf = g('L1.12.PLAFON', t, f=FREV)
    rk0 = st['pinj'][FREV]
    rv = min(kmin - kas_pre, plaf - rk0) if kas_pre < kmin else -min(kas_pre - kmin, rk0)
    fin = fin0 + rv
    kas = kas_pre + rv
    # kas metode langsung (cek independen)
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['harian'] - (SD[t][k]['ug'] - st['ug'][k]) + SD[t][k]['bpjs']
                  - (SD[t][k]['ub'] - st['ubp'][k]) + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    masuk = (sum(dasar_c[c] * (1 + gt('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN) for c in C) - (sum(piut.values()) - sum(st['piut'].values()))
             + (seb + kw) * (1 + TPPN) + hasil + pbunga + lainl + max(F(0), rv) + cair + setm)
    keluar = (beli_b * (1 + TPPN * PMASUK) - (ub - st['ub']) + dasar_lain * (1 + TPPN * PMASUK) - (ul - st['ul']) - (akr - st['akr'])
              + komisi + sdm_kas + pesangon + PP[t]['bayar'] + capex * (1 + TPPN * PMASUK) + LS[t]['bayar']
              + sum(bunga.values()) + angs + setor + pph25 + pph29 + div + max(F(0), -rv))
    kas_langsung = st['kas'] + masuk - keluar
    fa_h = sum(FA[t][a]['h'] for a in A); fa_ak = sum(FA[t][a]['ak'] for a in A); adp = sum(FA[t][a]['adp'] for a in A)
    pinj = {FBERJ: st['pinj'][FBERJ] + cair - angs, FREV: rk0 + rv}
    sl = st['sl'] + lb - div
    modal = st['modal'] + setm
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou']
    liab = mkl + sum(pinj.values()) + LS[t]['liab']
    ek = modal + sl
    R[t] = dict(neto_c=neto_c, dasar_c=dasar_c, unit_c=unit_c, seb=seb, kw=kw, internal=internal, pend=pend, hpp3=hpp3, hpp2=hpp2,
                hpp=hpp, kirim=kirim, komisi=komisi, promosi=promosi, listing=listing, piut=piut, ckpn=ckpn, bck=bck,
                peny_jual=peny_jual, jual_eng=jual_eng, bj=bj, ga=ga, ga_tot=ga_tot, peny_umum=peny_umum, imbal=imbal, bu=bu,
                laba_lepas=laba_lepas, lainl=lainl, lain=lain, ebit=ebit, peny_reg=peny_reg, peny_tot=peny_tot,
                ebitda=ebit + peny_tot, bunga=bunga, pbunga=pbunga, keu=keu, lsp=lsp, pkp=pkp, pph_ytd=pph_ytd, pph=pph, lb=lb,
                ppn_k=ppn_k, beli3=beli3, beli2=beli2, beli_b=beli_b, tunai=tunai, dasar_lain=dasar_lain, capex=capex,
                ppn_m=ppn_m, setor=setor, ppn_awal=st['ppn'], ppn_akhir=ppn_akhir, pph25=pph25, pph_awal=st['pph'],
                pph_akhir=pph_akhir, ub=ub, ul=ul, akr=akr, imb=imb, pesangon=pesangon, pers_b3=pers_b3, pers_b2=pers_b2,
                pers_w=pers_w, pers_j=pers_j, pers_i=pers_i, pers=pers, thr=thr, bon=bon, ug=ug, ubp=ubp, mka=mka, mkl=mkl,
                mka0=prev['mka'], mkl0=prev['mkl'], op=op, hasil=hasil, inv=inv, angs=angs, div=div, fin0=fin0,
                kas_pre=kas_pre, rv=rv, fin=fin, kas0=st['kas'], kas=kas, kas_langsung=kas_langsung, fa_h=fa_h,
                fa_ak=fa_ak, adp=adp, pinj=pinj, pinj0=dict(st['pinj']), sl=sl, sl0=st['sl'], modal=modal, aset=aset,
                liab=liab, ek=ek, rou=LS[t]['rou'], liab_sewa=LS[t]['liab'], prepaid=PP[t]['akhir'])
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, pinj=pinj, sl=sl,
              modal=modal, ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K})
    prev = dict(mka=mka, mkl=mkl)

# ================================================================== pemeriksaan sendiri
CHECK = []
for t in T:
    x = R[t]
    c3 = CO3[t]; c2 = CO2[t]['_']
    alloc3 = c3['ovh'] + c3['idle'] - (sum(c3['pool'].values()) + sum(c3['keg'].values()))
    alloc2 = (sum(CO2[t][p]['ovh'] for p in P2) + c2['idle']) - (sum(c2['pool'].values()) + sum(c2['keg'].values()))
    upah_utuh = sum(CO2[t][p]['upah']['tot'] for p in P2) + c3['upah'] - SD[t]['LANGSUNG']['tot']
    trf_q = VOL3[t][TRF] - QB2[t]['papan kayu kering']['beli']
    trf_v = x['internal'] - BH2[t]['papan kayu kering']['beli_rp']
    fgm3 = c3['fg0'] + c3['sel'] - c3['hpp'] - c3['fg1']
    CHECK.append(dict(t=t, ale=x['aset'] - x['liab'] - x['ek'], kas_langsung=x['kas'] - x['kas_langsung'],
                      kas=x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas'], alloc3=alloc3, alloc2=alloc2,
                      upah=upah_utuh, trf_q=trf_q, trf_v=trf_v, fgm3=fgm3))

if __name__ == '__main__':
    print('cek neraca pembuka', float(OPEN_CHECK))
    for t in T:
        print(t, 'transfer', float(TRVOL[t]), 'prodE3', float(PR3[t]['prod']), 'util3', {s: round(float(v), 4) for s, v in CAP3[t]['util'].items()},
              'fs3', float(CAP3[t]['fs']), 'util2', {s: round(float(v), 4) for s, v in CAP2[t]['util'].items()},
              'shift2', {s: float(CAP2[t]['shift'][s]['n']) for s in S2}, 'shift3', {s: float(CAP3[t]['shift'][s]['n']) for s in S3})
        print('   cpp3', float(CO3[t]['cpp']), 'idle3', float(CO3[t]['idle']), 'pend', float(R[t]['pend']), 'lb', float(R[t]['lb']), 'kas', float(R[t]['kas']), 'rv', float(R[t]['rv']))
    for c in CHECK: print({k: (round(float(v), 6) if k != 't' else v) for k, v in c.items()})
