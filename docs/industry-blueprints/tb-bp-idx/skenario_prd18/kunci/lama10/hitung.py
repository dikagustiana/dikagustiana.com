# Hitung tangan KUNCI PRD-18 (penyusun kunci), langsung dari KEBIJAKAN.md PRD-18 dan masukan/ apa adanya.
# Tidak membaca registry, mesin, paket, atau keluaran mesin. Presisi penuh (Fraction); pembulatan hanya saat menulis.
# Lapis umum disesuaikan dari skenario_prd03/hitung.py (butir bertanda † dibaca ulang); bagian B-E ditulis baru.
import csv, math
from fractions import Fraction as F

OUT = '/home/claude/backtest/PRD-18'
MAS = OUT + '/masukan'

def rd(path): return list(csv.DictReader(open(path, encoding='utf-8')))

# ------------------------------------------------------------------ baca masukan
PER = rd(MAS + '/periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ANG = rd(MAS + '/anggota.csv')
def mem(d): return [r['anggota'] for r in ANG if r['dimensi'] == d]
P, C, S, M, J, G, K = mem('p'), mem('c'), mem('s'), mem('m'), mem('j'), mem('g'), mem('k')
A, FAS, L_ = mem('a'), mem('f'), mem('l')
SEWA = L_[0]
DEPT = mem('d')[0]

ISI = {}
for r in rd(MAS + '/isian.csv'):
    ISI[(r['id'], r['indeks'], r['periode'])] = r['nilai']

def ix(**kw):
    return '|'.join(f'{k}={v}' for k, v in kw.items())

def raw(id_, t='*', **kw):
    idx = ix(**kw)
    if (id_, idx, t) in ISI: return ISI[(id_, idx, t)]
    if (id_, idx, '*') in ISI: return ISI[(id_, idx, '*')]
    return None

def num(id_, t='*', **kw):
    v = raw(id_, t, **kw)
    return F(v) if v not in (None, '') else F(0)

def txt(id_, t='*', **kw):
    v = raw(id_, t, **kw)
    return v if v is not None else ''

def has(id_, t='*', **kw):
    return raw(id_, t, **kw) not in (None, '')

SA = {}
for r in rd(MAS + '/saldo_awal.csv'):
    SA[(r['id'], r['indeks'])] = F(r['nilai'])
def sa(id_, **kw): return SA.get((id_, ix(**kw)), F(0))
TB0 = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}

# ------------------------------------------------------------------ util
def mi(ym):
    y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
def nxt(i): return T[i + 1] if i < len(T) - 1 else T[i]   # K-03
def rnd(x):
    x = F(x)
    return int(math.floor(x + F(1, 2))) if x >= 0 else -int(math.floor(-x + F(1, 2)))
def sdiv(a, b): return F(a) / b if b != 0 else F(0)

# ------------------------------------------------------------------ indeks (K-07) dan skenario (K-08)
IINF, IUPAH = {}, {}
a_, b_ = F(1), F(1)
for t in T:
    a_ *= 1 + num('L1.1.INFLASI', t); b_ *= 1 + num('L1.1.NAIK_UPAH', t)
    IINF[t], IUPAH[t] = a_, b_
SK = {k: {t: num('L1.17.' + k, t) for t in T} for k in ['SKEN_VOL', 'SKEN_HARGA', 'SKEN_BAHAN', 'SKEN_ENERGI', 'SKEN_UPAH']}
HK = {t: DAYS[t] - num('L1.1.HARI_LIBUR', t) for t in T}   # K-05

# ------------------------------------------------------------------ B. penjualan (K-10..K-16)
VOL = {t: {(p, c): num('L2.E2.VOL_JUAL', t, p=p, c=c) * (1 + SK['SKEN_VOL'][t]) for p in P for c in C} for t in T}
JUAL = {t: {p: sum(VOL[t][(p, c)] for c in C) for p in P} for t in T}
REV = {t: {} for t in T}
for t in T:
    for p in P:
        for c in C:
            v = VOL[t][(p, c)]
            h = num('L2.E2.HARGA', t, p=p, c=c) * (1 + SK['SKEN_HARGA'][t])
            kot = v * h
            pot = kot * num('L3.PRD18.DISKON_KANAL', t, c=c)
            kl = kot * num('L2.E2.KLAIM_PCT', t, p=p, c=c)
            ret = (kot - pot) * num('L3.PRD18.RETUR_KANAL', t, p=p, c=c)
            REV[t][(p, c)] = dict(v=v, h=h, kot=kot, pot=pot, kl=kl, ret=ret, neto=kot - pot - kl - ret)

# ------------------------------------------------------------------ C. kapasitas, rute, rencana (K-20..K-23)
def lewat(p, s): return txt('L2.E2.TIDAK_LEWAT', p=p, s=s) != 'YA'
GRUP = {s: txt('L3.PRD18.GRUP_STASIUN', s=s) for s in S}
BASIS = {s: txt('L3.PRD18.BASIS_UPAH_L3', s=s) for s in S}
SDISP = 'dispersi dan penggilingan'

def rej(p, s, t): return num('L3.PRD18.REJECT_STASIUN', t, p=p, s=s) if lewat(p, s) else F(0)

PR = {t: {} for t in T}
for p in P:
    awal = sa('L2.E2.STOK_JADI_UNIT', p=p)
    for i, t in enumerate(T):
        target = JUAL[nxt(i)][p] * num('L3.PRD18.HARI_FG', t, p=p) / DAYS[t]
        hapus = awal * num('L3.PRD18.HAPUS_PCT', t, p=p)
        prod = max(F(0), JUAL[t][p] + target + hapus - awal)
        akhir = awal + prod - JUAL[t][p] - hapus
        uin, uout = {}, {}
        for k_, s in enumerate(S):
            if not lewat(p, s):
                uin[s] = uout[s] = F(0); continue
            den = F(1)
            for s2 in S[k_:]:
                if lewat(p, s2): den *= 1 - rej(p, s2, t)
            uin[s] = prod / den
            uout[s] = uin[s] * (1 - rej(p, s, t))
        den = F(1)
        for s in S:
            if lewat(p, s): den *= 1 - rej(p, s, t)
        inp = prod / den
        PR[t][p] = dict(awal=awal, jual=JUAL[t][p], target=target, hapus=hapus, prod=prod, akhir=akhir,
                        uin=uin, uout=uout, inp=inp, reject=inp - prod)
        awal = akhir

CAP = {t: {} for t in T}
for t in T:
    hk = HK[t]
    gross, henti, avail, jps = {}, {}, {}, {}
    for s in S:
        lini, sh, js = num('L3.PRD18.LINI_L3', t, s=s), num('L3.PRD18.SHIFT_L3', t, s=s), num('L3.PRD18.JAM_SHIFT_L3', t, s=s)
        gross[s] = hk * sh * js * lini
        lain = num('L3.PRD18.HENTI_LAIN_PCT', t, s=s)
        setup = num('L3.PRD18.SETUP_JAM', t, s=s) * num('L3.PRD18.SETUP_KALI', t, s=s)
        henti[s] = lain + setup / gross[s] if gross[s] != 0 else lain
        avail[s] = gross[s] * (1 - henti[s])
        jps[s] = hk * js * lini * (1 - henti[s])
    jm_u, jo_u = {}, {}
    for p in P:
        for s in S:
            if s == SDISP:
                lb = num('L3.PRD18.LITER_BATCH', t, p=p)
                jm_u[(p, s)] = sdiv(num('L3.PRD18.JAM_GILING_BATCH', t, p=p) * (1 + num('L3.PRD18.ULANG_GILING_PCT', t, p=p)), lb)
            elif GRUP[s] == 'LAIN':
                jm_u[(p, s)] = num('L3.PRD18.JAM_MESIN_LAIN', t, p=p, s=s)
            else:
                jm_u[(p, s)] = F(0)
            jo_u[(p, s)] = num('L3.PRD18.JAM_ORANG_STD', t, p=p, s=s)
    jm_ps = {(p, s): PR[t][p]['uin'][s] * jm_u[(p, s)] for p in P for s in S}
    jo_ps = {(p, s): PR[t][p]['uin'][s] * jo_u[(p, s)] for p in P for s in S}
    jm_s = {s: sum(jm_ps[(p, s)] for p in P) for s in S}
    jo_s = {s: sum(jo_ps[(p, s)] for p in P) for s in S}
    jm_p = {p: sum(jm_ps[(p, s)] for s in S) for p in P}
    jo_p = {p: sum(jo_ps[(p, s)] for s in S) for p in P}
    util = {s: sdiv(jm_s[s], avail[s]) for s in S}
    umax = max(util.values())
    kapn = num('L3.PRD18.UTIL_NORMAL', t)
    fs = min(F(1), umax / kapn)
    # K-22a shift tambahan
    shift, biaya_shift, kurang = {}, {}, {}
    for s in S:
        cad = num('L2.E2.SHIFT_CADANGAN', t, s=s)
        kurang[s] = max(F(0), jm_s[s] - avail[s])
        if cad == 0 or jps[s] == 0:
            shift[s] = F(0)
        else:
            shift[s] = min(cad, F(math.ceil(kurang[s] / jps[s])))
        biaya_shift[s] = shift[s] * num('L2.E2.BIAYA_SHIFT_DASAR', t, s=s) * IUPAH[t] * (1 + SK['SKEN_UPAH'][t])
    CAP[t] = dict(hk=hk, gross=gross, henti=henti, avail=avail, jps=jps, jm_u=jm_u, jo_u=jo_u, jm_ps=jm_ps, jo_ps=jo_ps,
                  jm_s=jm_s, jo_s=jo_s, jm_p=jm_p, jo_p=jo_p, util=util, umax=umax, kapn=kapn, fs=fs, shift=shift,
                  biaya_shift=biaya_shift, kurang=kurang)

# ------------------------------------------------------------------ D. bahan (K-24..K-27)
KEL = {m: txt('L3.PRD18.KELOMPOK_BAHAN', m=m) for m in M}
BPAKAI = {m: txt('L2.E2.BASIS_PAKAI', m=m) for m in M}
SPROSES = [s for s in S if txt('L2.E2.STASIUN_PROSES', s=s) == 'YA']

def resep(t, p, m):
    k = KEL[m]
    lb = num('L3.PRD18.LITER_BATCH', t, p=p)
    if k == 'FORMULA': return sdiv(num('L3.PRD18.TAKARAN_BATCH', t, p=p, m=m), lb)
    if k == 'AKTIF': return sdiv(num('L3.PRD18.TAKARAN_BATCH', t, p=p, m=m) * (1 + num('L3.PRD18.KELEBIHAN_AKTIF', t, p=p)), lb)
    if k == 'TINTER': return num('L3.PRD18.TINTER_L', t, p=p)
    if k == 'KEMASAN': return num('L3.PRD18.KEMASAN_L', t, p=p)
    return F(0)

USE = {t: {} for t in T}
for t in T:
    for p in P:
        r = PR[t][p]
        for m in M:
            rs = resep(t, p, m)
            bp = BPAKAI[m]
            if bp == 'PROSES':
                std = sum(r['uout'][s] for s in SPROSES) * rs
            elif bp == 'BAGUS':
                std = r['prod'] * rs
            else:
                std = r['inp'] * rs * (1 - num('L3.PRD18.REWORK_L3', t, p=p))
            USE[t][(p, m)] = dict(resep=rs, std=std, plan=std * (1 + num('L3.PRD18.SELISIH_PAKAI_STD', t, m=m)))

def landed(t, m):
    po = num('L3.PRD18.HARGA_PO', t, m=m); lot = num('L3.PRD18.POTONGAN_LOT', t, m=m)
    ang = num('L3.PRD18.ONGKOS_ANGKUT', t, m=m); sus = num('L3.PRD18.SUSUT_TERIMA', t, m=m)
    if sus == 1: return F(0)
    return (po * (1 - lot) + ang) / (1 - sus)

BH = {t: {} for t in T}
for m in M:
    sq, sv = sa('L2.E2.STOK_UNIT', m=m), sa('L2.E2.SALDO_BAHAN', m=m)
    for i, t in enumerate(T):
        use = sum(USE[t][(p, m)]['plan'] for p in P)
        use_n = sum(USE[nxt(i)][(p, m)]['plan'] for p in P)
        target = use_n * num('L3.PRD18.HARI_STOK', t, m=m) / DAYS[t]
        beli = max(F(0), use + target - sq)
        hl = landed(t, m)
        h = (hl + num('L2.E2.HARGA_USD', t, m=m) * num('L1.1.KURS', t)) * (1 + SK['SKEN_BAHAN'][t])
        beli_rp = beli * h
        avg = sdiv(sv + beli_rp, sq + beli)
        use_rp = use * avg
        BH[t][m] = dict(sq=sq, sv=sv, use=use, use_n=use_n, target=target, beli=beli, hl=hl, h=h, beli_rp=beli_rp,
                        avg=avg, use_rp=use_rp, eq=sq + beli - use, ev=sv + beli_rp - use_rp)
        sq, sv = sq + beli - use, sv + beli_rp - use_rp

# ------------------------------------------------------------------ I-J. aset tetap, sewa, prepaid (K-60..K-65)
AS = {}
for a in A:
    AS[a] = dict(tuj=txt('L1.11.TUJUAN', a=a), umur=int(num('L1.11.UMUR', a=a)), sisa=num('L1.11.NILAI_SISA', a=a),
                 tgl=txt('L1.11.TGL', a=a) or None, siap=txt('L1.11.BULAN_SIAP', a=a) or None,
                 lepas=txt('L1.11.BULAN_LEPAS', a=a) or None,
                 h0=sa('L1.11.HARGA', a=a), ak0=sa('L1.11.AKUM', a=a), adp0=sa('L1.11.ADP', a=a))
    # register (K-60) harus sama dengan saldo pembuka neraca
    if has('L1.11.HARGA_AWAL', a=a):
        assert num('L1.11.HARGA_AWAL', a=a) == AS[a]['h0'] and num('L1.11.AKUM_AWAL', a=a) == AS[a]['ak0'], a
FA = {t: {} for t in T}
for a in A:
    d0 = AS[a]
    harga, akum, adp = d0['h0'], d0['ak0'], d0['adp0']
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=num('L1.11.CAPEX', t, a=a),
                 peny=F(0), lepas_h=F(0), lepas_ak=F(0), hasil=F(0), laba=F(0), pindah=F(0))
        adp += d['capex']
        if d0['siap'] == t:
            d['pindah'] = adp; harga += adp; adp = F(0)
        if d0['lepas'] == t:
            d['hasil'] = num('L1.11.HASIL_JUAL', t, a=a)
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum)
            harga, akum = F(0), F(0)
        else:
            start = d0['tgl'] if d0['tgl'] else d0['siap']
            if harga > 0 and start and mi(start) <= mi(t) < mi(start) + d0['umur']:
                d['peny'] = (harga - d0['sisa']) / d0['umur']
                akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=d0['tuj'])
        FA[t][a] = d

# sewa (K-64), anuitas di muka
LS = {}
SEWA_TUJ = txt('L1.12.TUJUAN_SEWA', l=SEWA)
SEWA_MULAI = txt('L1.12.MULAI_SEWA', l=SEWA)
SEWA_MASA = int(num('L1.12.MASA_SEWA', l=SEWA))
SEWA_DISK = num('L1.12.DISKONTO', l=SEWA)
rr = SEWA_DISK / 12
BAYAR0 = num('L1.12.BAYAR_SEWA', SEWA_MULAI, l=SEWA)
PV = BAYAR0 * (1 - (1 + rr) ** (-SEWA_MASA)) / rr * (1 + rr)
liab, rou = sa('L1.12.LIAB_SEWA', l=SEWA), sa('L1.12.ROU', l=SEWA)
for t in T:
    d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0))
    if mi(SEWA_MULAI) <= mi(t) < mi(SEWA_MULAI) + SEWA_MASA:
        if t == SEWA_MULAI:
            d['tambah'] = PV; liab += PV; rou += PV
        else:
            d['bunga'] = liab * rr; liab += d['bunga']
        d['bayar'] = num('L1.12.BAYAR_SEWA', t, l=SEWA); liab -= d['bayar']
        d['peny'] = PV / SEWA_MASA; rou -= d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
    LS[t] = d

# prepaid (K-65)
PP = {}
PRE0 = sa('L1.12.PREPAID_SALDO')
MASA_MANFAAT = int(num('L1.12.MASA_MANFAAT'))
sisa_awal = num('L1.12.SISA_MASA_AWAL')
cic0 = PRE0 / (sisa_awal if sisa_awal else MASA_MANFAAT)
pre, sisa_pre = PRE0, PRE0
for i, t in enumerate(T):
    a0 = min(cic0, sisa_pre); sisa_pre -= a0
    amort = a0
    for tb in T:
        v = num('L1.12.PREPAID_BAYAR', tb)
        if v and mi(tb) <= mi(t) < mi(tb) + MASA_MANFAAT:
            amort += v / MASA_MANFAAT
    bayar = num('L1.12.PREPAID_BAYAR', t)
    PP[t] = dict(awal=pre, bayar=bayar, amort=amort, amort_awal=a0, akhir=pre + bayar - amort)
    pre = PP[t]['akhir']

def peny_tuj(t, tuj):
    return sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == tuj) + (LS[t]['peny'] if SEWA_TUJ == tuj else 0)

# ------------------------------------------------------------------ H. SDM (K-50..K-58)
TARIF_JAM = num('L1.9.TARIF_JAM_HARIAN')
UV = {t: {} for t in T}   # upah variabel per produk (K-33, K-52)
for t in T:
    fac = IUPAH[t] * (1 + SK['SKEN_UPAH'][t])
    for p in P:
        har = sum(CAP[t]['jo_ps'][(p, s)] for s in S if BASIS[s] == 'JAM') * TARIF_JAM * fac
        bor = sum(PR[t][p]['uout'][s] * (num('L2.E2.TARIF_BORONG_PRODUK', t, p=p) if has('L2.E2.TARIF_BORONG_PRODUK', t, p=p)
                                         else num('L3.PRD18.TARIF_BORONG_L3', t, s=s))
                  for s in S if BASIS[s] == 'BORONG') * fac
        UV[t][p] = dict(har=har, bor=bor, tot=har + bor)

SD = {t: {} for t in T}
thr_b = {k: sa('L1.9.UTANG_THR', k=k) for k in K}; bon_b = {k: sa('L1.9.UTANG_BONUS', k=k) for k in K}
BULAN_THR, BULAN_BONUS = int(num('L1.9.BULAN_THR')), int(num('L1.9.BULAN_BONUS'))
def batas(id_): return num(id_) if has(id_) else None
for t in T:
    nmon = int(t[-2:])
    D = DAYS[t]
    for k in K:
        hc = num('L1.9.HC_DASAR', t, k=k) + num('L1.9.HC_KHUSUS', t, k=k)
        dasar = (num('L1.9.GAJI_POKOK', t, k=k) + num('L1.9.TUNJANGAN', t, k=k)) * IUPAH[t] * (1 + SK['SKEN_UPAH'][t])
        gaji = hc * dasar * (1 + num('L1.9.LEMBUR_PCT', t, k=k))
        uvar = shift = F(0)
        if k == 'LANGSUNG':
            uvar = sum(UV[t][p]['tot'] for p in P)
            shift = sum(CAP[t]['biaya_shift'].values())
        harian = uvar + shift
        thr = hc * dasar * num('L1.9.FAKTOR_THR', t, k=k) / 12
        bon = hc * dasar * num('L1.9.FAKTOR_BONUS', t, k=k) / 12
        prog = {}
        for nm, tid, bid in [('kes', 'L1.9.TARIF_KES', 'L1.9.BATAS_KES'), ('jht', 'L1.9.TARIF_JHT', 'L1.9.BATAS_JHT'),
                             ('jkk', 'L1.9.TARIF_JKK', 'L1.9.BATAS_JKK'), ('jkm', 'L1.9.TARIF_JKM', 'L1.9.BATAS_JKM'),
                             ('jp', 'L1.9.TARIF_JP', 'L1.9.BATAS_JP')]:
            bt = batas(bid)
            prog[nm] = hc * (min(dasar, bt) if bt is not None else dasar) * num(tid)
        bpjs = sum(prog.values())
        thr_aw = thr_b[k]
        thr_bayar = thr_aw + thr if nmon == BULAN_THR else F(0)
        thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]
        bon_bayar = bon_aw + bon if nmon == BULAN_BONUS else F(0)
        bon_b[k] = bon_aw + bon - bon_bayar
        tot = gaji + harian + thr + bon + bpjs
        ug = (gaji + harian) * num('L1.9.HARI_BAYAR_GAJI') / D
        ub = bpjs * num('L1.9.HARI_BAYAR_BPJS') / D
        SD[t][k] = dict(hc=hc, dasar=dasar, gaji=gaji, uvar=uvar, shift=shift, harian=harian, thr=thr, bon=bon, bpjs=bpjs,
                        tot=tot, ug=ug, ub=ub, thr_aw=thr_aw, thr_bayar=thr_bayar, thr_ak=thr_b[k], bon_ak=bon_b[k],
                        bon_bayar=bon_bayar, **prog)

# ------------------------------------------------------------------ E. biaya produksi (K-28..K-37)
POOL_ID = {'listrik pabrik': 'L2.E2.POOL_LISTRIK_DASAR', 'air dan utilitas': 'L2.E2.POOL_AIR_DASAR',
           'pemeliharaan mesin': 'L2.E2.POOL_PEML_MESIN_DASAR', 'pemeliharaan bangunan': 'L2.E2.POOL_PEML_BANG_DASAR',
           'rumah tangga pabrik': 'L2.E2.POOL_RT_PABRIK_DASAR', 'mutu dan sanitasi': 'L2.E2.POOL_MUTU_DASAR',
           'asuransi pabrik': 'L2.E2.POOL_ASURANSI_PABRIK_DASAR'}
TARIF_ID = {'listrik pabrik': 'L2.E2.POOL_LISTRIK_TARIF', 'air dan utilitas': 'L2.E2.POOL_AIR_TARIF',
            'pemeliharaan mesin': 'L2.E2.POOL_PEML_MESIN_TARIF'}
TUNAI = list(POOL_ID)
assert G[:3] == ['SDM tidak langsung', 'staf pabrik', 'penyusutan pabrik'] and G[3:] == TUNAI

CO = {t: {} for t in T}
wip_b = {p: sa('L2.E2.SALDO_WIP', p=p) for p in P}
fgv_b = {p: sa('L2.E2.SALDO_JADI', p=p) for p in P}
for t in T:
    I = IINF[t]; cap = CAP[t]; pb = num('L2.E2.PORSI_BERSAMA', t)
    eskn = 1 + SK['SKEN_ENERGI'][t]
    # energi (K-28)
    en = {}
    for p in P:
        tot = F(0); rinci = {}
        for s in S:
            for j in J:
                v = PR[t][p]['uout'][s] * num('L3.PRD18.ENERGI_STD', t, p=p, s=s, j=j) * num('L3.PRD18.HARGA_ENERGI_L3', t, j=j) * I * eskn
                if v: rinci[(s, j)] = v
                tot += v
        en[p] = dict(tot=tot, rinci=rinci)
    # pool (K-29)
    peny_pabrik = peny_tuj(t, 'PABRIK')
    pool = {'SDM tidak langsung': SD[t]['TIDAK_LANGSUNG']['tot'] * pb, 'staf pabrik': SD[t]['STAF_PABRIK']['tot'] * pb,
            'penyusutan pabrik': peny_pabrik * pb}
    for g in TUNAI:
        pool[g] = num(POOL_ID[g], t) * I * (eskn if g == 'listrik pabrik' else 1)
    basis = {}
    for g in G:
        if g in ('SDM tidak langsung', 'staf pabrik', 'rumah tangga pabrik'): basis[g] = cap['jo_p']
        elif g == 'pemeliharaan bangunan': basis[g] = {p: num('L2.E2.LUAS_PRODUK', t, p=p) for p in P}
        elif g == 'mutu dan sanitasi': basis[g] = {p: PR[t][p]['prod'] for p in P}
        else: basis[g] = cap['jm_p']
    var = {g: pool[g] * num('L3.PRD18.POOL_VAR_L3', t, g=g) for g in G}
    tet = {g: pool[g] - var[g] for g in G}
    serap = {g: tet[g] * cap['fs'] for g in G}
    idle_kap = sum(tet[g] - serap[g] for g in G)
    idle_nobasis = sum(var[g] + serap[g] for g in G if sum(basis[g].values()) == 0)
    idle = idle_kap + idle_nobasis
    alok = {p: {g: sdiv((var[g] + serap[g]) * basis[g][p], sum(basis[g].values())) for g in G} for p in P}
    # K-29a bagian mengikuti kegiatan
    jm_tot = sum(cap['jm_p'].values())
    gerak = {g: num(TARIF_ID[g], t) * jm_tot * I * (eskn if g == 'listrik pabrik' else 1) for g in TARIF_ID}
    gerak_tot = sum(gerak.values())
    ovh_gerak = {p: sdiv(gerak_tot * cap['jm_p'][p], jm_tot) for p in P}
    # K-33 upah langsung
    Ld = SD[t]['LANGSUNG']
    langsung = Ld['tot'] * pb
    shift_p = {p: sum(sdiv(cap['biaya_shift'][s] * cap['jm_ps'][(p, s)], cap['jm_s'][s]) for s in S) for p in P}
    sisa_L = langsung - (sum(UV[t][p]['tot'] for p in P) + sum(cap['biaya_shift'].values()))
    jo_tot = sum(cap['jo_p'].values())
    upah = {}
    for p in P:
        bul = sisa_L * cap['jo_p'][p] / jo_tot
        upah[p] = dict(var=UV[t][p]['tot'], har=UV[t][p]['har'], bor=UV[t][p]['bor'], shift=shift_p[p], bul=bul,
                       tot=UV[t][p]['tot'] + shift_p[p] + bul)
    for p in P:
        bahan_m = {m: USE[t][(p, m)]['plan'] * BH[t][m]['avg'] for m in M}
        bahan = sum(bahan_m.values())
        ovh_pool = sum(alok[p].values())
        ovh = ovh_pool + ovh_gerak[p]
        biaya = bahan + upah[p]['tot'] + en[p]['tot'] + ovh
        wip1 = biaya * num('L3.PRD18.HARI_BDP', t, p=p) / DAYS[t]
        varians = F(0)   # K-36, bulan BP
        sel = biaya + wip_b[p] - wip1 - varians
        r_ = PR[t][p]
        cpp = sdiv(fgv_b[p] + sel, r_['awal'] + r_['prod'])
        hpp = r_['jual'] * cpp; afk = r_['hapus'] * cpp
        fg1 = fgv_b[p] + sel - hpp - afk
        CO[t][p] = dict(bahan=bahan, bahan_m=bahan_m, upah=upah[p], en=en[p], ovh=ovh, ovh_pool=ovh_pool, ovh_gerak=ovh_gerak[p],
                        alok=alok[p], biaya=biaya, wip0=wip_b[p], wip1=wip1, sel=sel, fg0=fgv_b[p], cpp=cpp, hpp=hpp,
                        afk=afk, fg1=fg1)
        wip_b[p] = wip1; fgv_b[p] = fg1
    CO[t]['_'] = dict(pool=pool, var=var, tet=tet, serap=serap, idle=idle, idle_kap=idle_kap, idle_nobasis=idle_nobasis,
                      basis=basis, gerak=gerak, gerak_tot=gerak_tot, jm_tot=jm_tot, langsung=langsung, sisa_L=sisa_L,
                      jo_tot=jo_tot, peny_pabrik=peny_pabrik, shift_p=shift_p)

# ------------------------------------------------------------------ lapis umum: laporan (K-40..K-103)
TPPN, PMASUK = num('L1.13.TARIF_PPN'), num('L1.13.PORSI_PPN_MASUKAN')
TPPH = num('L1.13.TARIF_PPH')
GA_ID = ['L1.10.SEWA_KANTOR_DASAR', 'L1.10.UTIL_KANTOR_DASAR', 'L1.10.KOMUNIKASI_DASAR', 'L1.10.ATK_DASAR',
         'L1.10.PERJALANAN_DASAR', 'L1.10.PROFESIONAL_DASAR', 'L1.10.IZIN_DASAR', 'L1.10.ASURANSI_DASAR', 'L1.10.TI_DASAR',
         'L1.10.PEML_KANTOR_DASAR', 'L1.10.REPRESENTASI_DASAR', 'L1.10.SUMBANGAN_DASAR', 'L1.10.BANK_DASAR',
         'L1.10.LAIN_UMUM_DASAR']
KI = [f for f in FAS if txt('L1.12.JENIS', f=f) == 'BERJANGKA']
RK = [f for f in FAS if txt('L1.12.JENIS', f=f) == 'REVOLVER'][0]
def per_t(id_, t, **kw):   # nilai yang diisi per bulan (bukan '*') atau '*'
    return num(id_, t, **kw)

O = dict(kas=sa('L1.15.KAS'), modal=sa('L1.13.MODAL'), sl=sa('L1.13.SALDO_LABA'), ppn=sa('L1.13.SALDO_PPN'),
         pph=sa('L1.13.UTANG_PPH'), pt=sa('L1.13.PAJAK_TANGGUHAN_SALDO'), oci=sa('L1.13.AKUM_OCI'))

def bs_open():
    piut = sum(sa('L1.14.PIUTANG', c=c) for c in C); ck = sum(sa('L1.14.CKPN_SALDO', c=c) for c in C)
    pers = sum(sa('L2.E2.SALDO_BAHAN', m=m) for m in M) + sum(sa('L2.E2.SALDO_WIP', p=p) + sa('L2.E2.SALDO_JADI', p=p) for p in P)
    mka = piut - ck + pers + PRE0 + sa('L1.14.UM_PEMASOK')
    mkl = (sa('L1.14.UTANG_BAHAN') + sa('L1.14.UTANG_LAIN') + sum(sa('L1.14.UM_PELANGGAN', c=c) for c in C) + sa('L1.12.AKRUAL')
           + sum(sa('L1.9.UTANG_THR', k=k) + sa('L1.9.UTANG_GAJI', k=k) + sa('L1.9.UTANG_BPJS', k=k) + sa('L1.9.UTANG_BONUS', k=k) for k in K)
           + sa('L1.9.LIAB_IMBALAN') + O['pph'] + O['ppn'] + sa('L1.12.PROVISI'))
    fa = sum(AS[a]['h0'] - AS[a]['ak0'] + AS[a]['adp0'] for a in A)
    aset = O['kas'] + mka + fa + sa('L1.12.ROU', l=SEWA) + O['pt']
    liab = mkl + sum(sa('L1.12.PINJAMAN', f=f) for f in FAS) + sa('L1.12.LIAB_SEWA', l=SEWA)
    ek = O['modal'] + O['sl'] + O['oci']
    return dict(mka=mka, mkl=mkl, aset=aset, liab=liab, ek=ek)
OPEN = bs_open()

R = {}
st = dict(kas=O['kas'], piut={c: sa('L1.14.PIUTANG', c=c) for c in C}, ckpn={c: sa('L1.14.CKPN_SALDO', c=c) for c in C},
          akr=sa('L1.12.AKRUAL'), ub=sa('L1.14.UTANG_BAHAN'), ul=sa('L1.14.UTANG_LAIN'), imb=sa('L1.9.LIAB_IMBALAN'),
          prov=sa('L1.12.PROVISI'), ppn=O['ppn'], pph=O['pph'], pt=O['pt'],
          pinj={f: sa('L1.12.PINJAMAN', f=f) for f in FAS}, modal=O['modal'], sl=O['sl'], oci=O['oci'],
          ug={k: sa('L1.9.UTANG_GAJI', k=k) for k in K}, ubp={k: sa('L1.9.UTANG_BPJS', k=k) for k in K},
          thr={k: sa('L1.9.UTANG_THR', k=k) for k in K}, bon={k: sa('L1.9.UTANG_BONUS', k=k) for k in K},
          lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0))
prev = dict(mka=OPEN['mka'], mkl=OPEN['mkl'])

for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]; x = {}
    # pendapatan (K-14..K-16)
    rev = REV[t]
    neto_c = {c: sum(rev[(p, c)]['neto'] for p in P) for c in C}
    kw = {p: PR[t][p]['reject'] * num('L3.PRD18.AFAL_JUAL_PCT', t, p=p) * num('L3.PRD18.NRV_AFAL', t, p=p) for p in P}
    pend = sum(neto_c.values()) + sum(kw.values())
    # beban pokok (K-37)
    hpp_p = sum(CO[t][p]['hpp'] for p in P); afk = sum(CO[t][p]['afk'] for p in P); idle = CO[t]['_']['idle']
    hpp = hpp_p + idle + afk
    # beban penjualan (K-40..K-44)
    vol_c = {c: sum(VOL[t][(p, c)] for p in P) for c in C}
    kirim = sum(vol_c[c] * num('L1.8.KIRIM_UNIT', t, c=c) for c in C)
    komisi = sum(neto_c[c] * num('L1.8.KOMISI_PCT', t, c=c) for c in C)
    promosi = num('L1.8.PROMOSI_DASAR', t) * I
    listing = sum(num('L1.8.LISTING', t, c=c) for c in C)
    piut = {c: neto_c[c] * (1 + num('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN) * num('L1.14.DSO', t, c=c) / D for c in C}
    ckpn = {c: piut[c] * num('L1.14.CKPN_PCT', t, c=c) for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = peny_tuj(t, 'JUAL')
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck
    # beban umum (K-45)
    ga = {g: num(g, t, d=DEPT) * I for g in GA_ID}
    ga_tot = sum(ga.values())
    peny_umum = peny_tuj(t, 'UMUM')
    imbal = num('L1.9.IMBALAN_KERJA', t)
    alok_bersama = num('L1.18.BIAYA_BERSAMA', t) * num('L1.18.PORSI_ENTITAS', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + imbal + PP[t]['amort'] + alok_bersama
    # lain-lain (K-63, K-67, K-100)
    laba_lepas = sum(FA[t][a]['laba'] for a in A)
    lain_in = num('L1.15.LAIN_LAIN', t)
    prov_b = num('L1.12.PROVISI_BEBAN', t)
    lain = laba_lepas + lain_in - prov_b
    ebit = pend - hpp - bj - bu + lain
    peny_tot = sum(FA[t][a]['peny'] for a in A) + LS[t]['peny']
    bunga = {f: st['pinj'][f] * num('L1.12.BUNGA_PCT', t, f=f) / 12 for f in FAS}
    pdpt_bunga = num('L1.15.PDPT_BUNGA', t)
    keu = sum(bunga.values()) + LS[t]['bunga'] - pdpt_bunga
    lsp = ebit - keu
    # PPh (K-83..K-87)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += num('L1.13.KOREKSI', t)
    pkp = st['lsp_ytd'] + st['kor_ytd'] - num('L1.13.RUGI_FISKAL_AWAL', t)
    pph_ytd = max(F(0), pkp) * TPPH
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    pt_akhir = num('L1.13.PAJAK_TANGGUHAN_SALDO', t)
    b_pt = st['pt'] - pt_akhir
    lb = lsp - pph - b_pt
    ukur = num('L1.9.UKUR_ULANG', t)
    oci = -ukur
    # PPN (K-80..K-82)
    ppn_k = sum(neto_c[c] * num('L1.13.PORSI_KENA_PPN', t, c=c) for c in C) * TPPN + sum(kw.values()) * TPPN
    beli_b = sum(BH[t][m]['beli_rp'] for m in M)
    pool_tunai = sum(CO[t]['_']['pool'][g] for g in TUNAI) + CO[t]['_']['gerak_tot']
    energi = sum(CO[t][p]['en']['tot'] for p in P)
    dasar_lain = ga_tot + pool_tunai + energi + kirim + promosi + listing
    capex = sum(FA[t][a]['capex'] for a in A)
    ppn_m = (beli_b + dasar_lain + capex) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    # PPh utang (K-84)
    pph25, pph29 = num('L1.13.PPH25', t), num('L1.13.BAYAR_PPH29', t)
    pph_akhir = st['pph'] + pph - pph25 - pph29
    # modal kerja (K-90..K-96)
    ub = beli_b * (1 + TPPN * PMASUK) * num('L1.14.DPO_BAHAN', t) / D
    ul = dasar_lain * (1 + TPPN * PMASUK) * num('L1.14.DPO_LAIN', t) / D
    akr = (ga_tot + pool_tunai + energi) * num('L1.12.HARI_AKRUAL', t) / D
    pesangon = num('L1.9.BAYAR_PESANGON', t)
    imb = st['imb'] + imbal - pesangon + ukur
    prov = st['prov'] + prov_b - num('L1.12.PROVISI_PAKAI', t)
    pers_b = sum(BH[t][m]['ev'] for m in M); pers_w = sum(CO[t][p]['wip1'] for p in P); pers_j = sum(CO[t][p]['fg1'] for p in P)
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    ump = sum(num('L1.14.UM_PELANGGAN', t, c=c) for c in C); umpk = num('L1.14.UM_PEMASOK', t)
    mka = sum(piut.values()) - sum(ckpn.values()) + pers_b + pers_w + pers_j + umpk + PP[t]['akhir']
    mkl = ub + ul + ump + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + prov
    # arus kas (K-103)
    op = lb + peny_tot + b_pt - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl']) - ukur
    hasil = sum(FA[t][a]['hasil'] for a in A)
    inv = hasil - capex
    cair = sum(per_t('L1.12.CAIR', t, f=f) for f in KI); angs = sum(per_t('L1.12.ANGSURAN', t, f=f) for f in KI)
    setmod = num('L1.13.SETOR_MODAL', t); div = num('L1.13.DIVIDEN', t)
    fin0 = cair - angs - LS[t]['pokok'] + setmod - div
    kas_pre = st['kas'] + op + inv + fin0
    kmin = num('L1.12.KAS_MIN', t); plafon = num('L1.12.PLAFON', t, f=RK)
    if kas_pre < kmin:
        rv = min(kmin - kas_pre, plafon - st['pinj'][RK])
    else:
        rv = -min(kas_pre - kmin, st['pinj'][RK])
    fin = fin0 + rv
    kas = kas_pre + rv
    pinj = {f: st['pinj'][f] + per_t('L1.12.CAIR', t, f=f) - per_t('L1.12.ANGSURAN', t, f=f) for f in KI}
    pinj[RK] = st['pinj'][RK] + rv
    # kas metode langsung (pemeriksaan independen)
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['harian'] - (SD[t][k]['ug'] - st['ug'][k]) + SD[t][k]['bpjs']
                  - (SD[t][k]['ub'] - st['ubp'][k]) + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    masuk = (sum(neto_c[c] * (1 + num('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN) for c in C) - (sum(piut.values()) - sum(st['piut'].values()))
             + sum(kw.values()) * (1 + TPPN) + hasil + pdpt_bunga + lain_in + cair + setmod + max(F(0), rv))
    keluar = (beli_b * (1 + TPPN * PMASUK) - (ub - st['ub']) + dasar_lain * (1 + TPPN * PMASUK) - (ul - st['ul']) - (akr - st['akr'])
              + komisi + alok_bersama + sdm_kas + pesangon + PP[t]['bayar'] + capex * (1 + TPPN * PMASUK) + LS[t]['bayar']
              + sum(bunga.values()) + angs + setor + pph25 + pph29 + div + num('L1.12.PROVISI_PAKAI', t) + max(F(0), -rv))
    kas_langsung = st['kas'] + masuk - keluar
    # neraca (K-102)
    fa_h = sum(FA[t][a]['h'] for a in A); fa_ak = sum(FA[t][a]['ak'] for a in A); adp = sum(FA[t][a]['adp'] for a in A)
    sl = st['sl'] + lb - div
    akum_oci = st['oci'] + oci
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + pt_akhir
    liab = mkl + sum(pinj.values()) + LS[t]['liab']
    ek = st['modal'] + setmod + sl + akum_oci
    x = dict(rev=rev, neto_c=neto_c, kw=kw, pend=pend, hpp_p=hpp_p, idle=idle, afk=afk, hpp=hpp, vol_c=vol_c, kirim=kirim,
             komisi=komisi, promosi=promosi, listing=listing, piut=piut, ckpn=ckpn, bck=bck, peny_jual=peny_jual, bj=bj,
             ga=ga, ga_tot=ga_tot, peny_umum=peny_umum, imbal=imbal, bu=bu, laba_lepas=laba_lepas, lain_in=lain_in,
             prov_b=prov_b, lain=lain, ebit=ebit, peny_tot=peny_tot, ebitda=ebit + peny_tot, bunga=bunga,
             pdpt_bunga=pdpt_bunga, keu=keu, lsp=lsp, pkp=pkp, pph_ytd=pph_ytd, pph=pph, b_pt=b_pt, pt=pt_akhir, lb=lb,
             oci=oci, akum_oci=akum_oci, ppn_k=ppn_k, beli_b=beli_b, pool_tunai=pool_tunai, energi=energi,
             dasar_lain=dasar_lain, capex=capex, ppn_m=ppn_m, setor=setor, ppn_awal=st['ppn'], ppn_akhir=ppn_akhir,
             pph_awal=st['pph'], pph25=pph25, pph29=pph29, pph_akhir=pph_akhir, ub=ub, ul=ul, akr=akr, pesangon=pesangon,
             imb=imb, prov=prov, pers_b=pers_b, pers_w=pers_w, pers_j=pers_j, thr=thr, bon=bon, ug=ug, ubp=ubp, ump=ump,
             umpk=umpk, mka=mka, mkl=mkl, mka0=prev['mka'], mkl0=prev['mkl'], op=op, hasil=hasil, inv=inv, cair=cair,
             angs=angs, setmod=setmod, div=div, fin0=fin0, kas_pre=kas_pre, kmin=kmin, rv=rv, fin=fin, kas0=st['kas'],
             kas=kas, kas_langsung=kas_langsung, masuk=masuk, keluar=keluar, fa_h=fa_h, fa_ak=fa_ak, adp=adp, pinj=pinj,
             pinj0=dict(st['pinj']), sl=sl, sl0=st['sl'], aset=aset, liab=liab, ek=ek, rou=LS[t]['rou'],
             liab_sewa=LS[t]['liab'], prepaid=PP[t]['akhir'], sdm_kas=sdm_kas, alok_bersama=alok_bersama,
             modal=st['modal'] + setmod)
    R[t] = x
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, prov=prov, ppn=ppn_akhir, pph=pph_akhir,
              pt=pt_akhir, pinj=pinj, sl=sl, oci=akum_oci, modal=st['modal'] + setmod,
              ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K})
    prev = dict(mka=mka, mkl=mkl)

# ------------------------------------------------------------------ pemeriksaan sendiri
def periksa():
    out = []
    out.append(('pembuka', 'tb_awal jumlah nol', sum(TB0.values())))
    out.append(('pembuka', 'aset - liab - ekuitas', OPEN['aset'] - OPEN['liab'] - OPEN['ek']))
    for t in T:
        x = R[t]; c_ = CO[t]['_']
        out.append((t, 'aset - liab - ekuitas', x['aset'] - x['liab'] - x['ek']))
        out.append((t, 'kas awal + arus bersih - kas akhir', x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']))
        out.append((t, 'kas tidak langsung - kas langsung', x['kas'] - x['kas_langsung']))
        # mutasi saldo engine
        for m in M:
            b = BH[t][m]; out.append((t, f'mutasi bahan {m}', b['sv'] + b['beli_rp'] - b['use_rp'] - b['ev']))
        for p in P:
            c = CO[t][p]
            out.append((t, f'mutasi WIP {p}', c['wip0'] + c['biaya'] - c['sel'] - c['wip1']))
            out.append((t, f'mutasi FG Rp {p}', c['fg0'] + c['sel'] - c['hpp'] - c['afk'] - c['fg1']))
            r = PR[t][p]; out.append((t, f'mutasi FG liter {p}', r['awal'] + r['prod'] - r['jual'] - r['hapus'] - r['akhir']))
        # pool habis teralokasi + idle
        tot_pool = sum(c_['pool'].values()) + c_['gerak_tot']
        alok = sum(CO[t][p]['ovh'] for p in P)
        out.append((t, 'pool = alokasi + idle', tot_pool - alok - c_['idle']))
        # upah langsung utuh
        out.append((t, 'upah langsung utuh', c_['langsung'] - sum(CO[t][p]['upah']['tot'] for p in P)))
        # liter keluar stasiun terakhir = produksi bagus
        for p in P:
            last = [s for s in S if (txt('L2.E2.TIDAK_LEWAT', p=p, s=s) != 'YA')][-1]
            out.append((t, f'keluar akhir = bagus {p}', PR[t][p]['uout'][last] - PR[t][p]['prod']))
    return out

if __name__ == '__main__':
    bad = [(a, b, float(v)) for a, b, v in periksa() if v != 0]
    print('pemeriksaan:', len(periksa()), 'butir; tidak nol:', bad)
    for t in T:
        x = R[t]; cap = CAP[t]
        print(t, 'pend', float(x['pend']), 'hpp', float(x['hpp']), 'lb', float(x['lb']), 'kas', float(x['kas']), 'rv', float(x['rv']))
        print('   util', {s: round(float(v), 4) for s, v in cap['util'].items()}, 'fs', float(cap['fs']), 'shift', {s: float(v) for s, v in cap['shift'].items() if v})
        print('   kurang', {s: float(v) for s, v in cap['kurang'].items() if v}, 'idle', float(CO[t]['_']['idle']), 'ppn', float(x['ppn_akhir']), 'pph', float(x['pph_akhir']))
