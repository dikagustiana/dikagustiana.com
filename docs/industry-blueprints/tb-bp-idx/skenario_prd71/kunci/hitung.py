# Hitung tangan KUNCI PRD-71 (penyusun kunci), langsung dari KEBIJAKAN.md PRD-71 dan masukan/ apa adanya.
# Tidak membaca registry/mesin/paket. Presisi penuh (Fraction); pembulatan hanya saat menulis.
import csv
from fractions import Fraction as F

OUT = '/home/claude/backtest/PRD-71'
MAS = OUT + '/masukan'

# ------------------------------------------------------------------ baca masukan
def rd(path): return list(csv.DictReader(open(path, encoding='utf-8')))
PER = rd(MAS + '/periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ANG = rd(MAS + '/anggota.csv')
def members(d): return [r['anggota'] for r in ANG if r['dimensi'] == d]
P, C, S, M, J, G, K = (members(x) for x in 'pcsmjgk')
A, L_, FAS = members('a'), members('l'), members('f')
ATR = {}
for r in ANG:
    for kv in filter(None, r['atribut'].split(';')):
        k_, v_ = kv.split('='); ATR[(r['dimensi'], r['anggota'], k_)] = v_
SEWA = L_[0]
PS, PL, PM = P  # obat produksi sendiri, obat lisensi prinsipal, jasa produksi maklon
MAPI, MEKS, MKMS = M

IS = {}
for r in rd(MAS + '/isian.csv'):
    IS.setdefault((r['id'], r['indeks']), {})[r['periode']] = r['nilai']
def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())
def raw(id_, t='*', idx=''):
    d = IS.get((id_, idx))
    if not d: return None
    if t in d: return d[t]
    return d.get('*')
def v(id_, t='*', idx=''):
    x = raw(id_, t, idx)
    if x is None or x == '': return F(0)
    return F(x)
def txt(id_, t='*', idx=''):
    return raw(id_, t, idx)

SA = {}
for r in rd(MAS + '/saldo_awal.csv'): SA[(r['id'], r['indeks'])] = F(r['nilai'])
def sa(id_, idx=''): return SA.get((id_, idx), F(0))
TB0 = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}

# ------------------------------------------------------------------ util
def mi(ym): y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
def nxt(i): return i + 1 if i < len(T) - 1 else i     # K-03
def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())

# ------------------------------------------------------------------ indeks dan skenario (K-07, K-08)
IINF, IUPAH, KURS = {}, {}, {}
a, b = F(1), F(1)
for t in T:
    a *= 1 + v('L1.1.INFLASI', t); b *= 1 + v('L1.1.NAIK_UPAH', t)
    IINF[t], IUPAH[t] = a, b
    KURS[t] = v('L1.1.KURS', t)
SKV, SKH, SKB, SKE, SKU = (v('L1.17.' + s) for s in ('SKEN_VOL', 'SKEN_HARGA', 'SKEN_BAHAN', 'SKEN_ENERGI', 'SKEN_UPAH'))
HK = {t: DAYS[t] - v('L1.1.HARI_LIBUR', t) for t in T}
TPPN, PMASUK, TPPH = v('L1.13.TARIF_PPN'), v('L1.13.PORSI_PPN_MASUKAN'), v('L1.13.TARIF_PPH')

# ------------------------------------------------------------------ penjualan per produk x kanal (K-10..K-16a)
REV = {t: {} for t in T}
for t in T:
    for p in P:
        for c in C:
            i_ = ix(p=p, c=c)
            vol = v('L3.PRD71.VOL_JUAL_PC', t, i_) * (1 + SKV)
            hrg = v('L3.PRD71.HARGA_SALURAN', t, i_) * (1 + SKH)
            kot = vol * hrg
            rab = kot * v('L3.PRD71.RABAT_SALURAN', t, i_)
            kl = kot * v('L2.E2.KLAIM_PCT', t, i_)
            rp = v('L3.PRD71.RETUR_SALURAN', t, i_)
            ret = rp * (kot - rab)
            REV[t][(p, c)] = dict(vol=vol, hrg=hrg, kot=kot, rab=rab, kl=kl, ret=ret, neto=kot - rab - kl - ret,
                                  uret=vol * rp, rp=rp)
JUAL = {t: {p: sum(REV[t][(p, c)]['vol'] for c in C) for p in P} for t in T}

# ------------------------------------------------------------------ rencana barang jadi dan alur unit (K-21a, K-23)
PR = {t: {} for t in T}
for p in P:
    awal = sa('L2.E2.STOK_JADI_UNIT', ix(p=p))
    dio = v('L3.PRD71.DIO_JADI_PRODUK', '*', ix(p=p)); kd = v('L3.PRD71.KEDALUWARSA_PRODUK', '*', ix(p=p))
    rej = {s: v('L3.PRD71.REJECT_PS', '*', ix(p=p, s=s)) for s in S}
    for i, t in enumerate(T):
        jl = JUAL[t][p]; jn = JUAL[T[nxt(i)]][p]
        target = jn * dio / DAYS[t]
        hapus = awal * kd
        prod = max(F(0), jl + target + hapus - awal)
        akhir = awal + prod - jl - hapus
        fh, uin, uout = {}, {}, {}
        for k_, s in enumerate(S):
            f_ = F(1)
            for s2 in S[k_:]: f_ *= 1 - rej[s2]
            fh[s] = f_; uin[s] = prod / f_; uout[s] = uin[s] * (1 - rej[s])
        PR[t][p] = dict(awal=awal, jual=jl, jn=jn, target=target, hapus=hapus, prod=prod, akhir=akhir, fh=fh,
                        uin=uin, uout=uout, inp=uin[S[0]], rej=rej, dio=dio, kd=kd)
        awal = akhir

# ------------------------------------------------------------------ jam, utilisasi, faktor serap (K-20, K-22, K-31)
KAPN = v('L3.PRD71.KAP_NORMAL_PABRIK')
CAP = {}
for t in T:
    avail = {s: HK[t] * v('L3.PRD71.SHIFT_TAHAP', t, ix(s=s)) * v('L3.PRD71.JAM_SHIFT_TAHAP', t, ix(s=s)) *
             v('L3.PRD71.LINI_TAHAP', t, ix(s=s)) * (1 - v('L3.PRD71.HENTI_TAHAP', t, ix(s=s))) for s in S}
    JMU = {(p, s): v('L3.PRD71.JAM_MESIN_UNIT_PS', t, ix(p=p, s=s)) for p in P for s in S}
    JOU = {(p, s): v('L3.PRD71.JAM_ORANG_UNIT_PS', t, ix(p=p, s=s)) for p in P for s in S}
    jm_s = {s: sum(PR[t][p]['uin'][s] * JMU[(p, s)] for p in P) for s in S}
    util = {s: (jm_s[s] / avail[s] if avail[s] else F(0)) for s in S}
    umax = max(util.values())
    fs = min(F(1), umax / KAPN)
    jm_p = {p: sum(PR[t][p]['uin'][s] * JMU[(p, s)] for s in S) for p in P}
    jo_p = {p: sum(PR[t][p]['uin'][s] * JOU[(p, s)] for s in S) for p in P}
    CAP[t] = dict(avail=avail, jm_s=jm_s, util=util, umax=umax, fs=fs, jm_p=jm_p, jo_p=jo_p,
                  jm_tot=sum(jm_p.values()), jo_tot=sum(jo_p.values()))

# ------------------------------------------------------------------ bahan (K-24..K-27a)
RESEP = {(PS, MAPI): v('L3.PRD71.RESEP_SENDIRI_API'), (PS, MEKS): v('L3.PRD71.RESEP_SENDIRI_EKS'),
         (PS, MKMS): v('L3.PRD71.RESEP_SENDIRI_KMS'), (PL, MAPI): v('L3.PRD71.RESEP_LISENSI_API'),
         (PL, MEKS): v('L3.PRD71.RESEP_LISENSI_EKS'), (PL, MKMS): v('L3.PRD71.RESEP_LISENSI_KMS'),
         (PM, MKMS): v('L3.PRD71.RESEP_MAKLON_KMS')}
REWORK = {p: v('L3.PRD71.REWORK_PRODUK', '*', ix(p=p)) for p in P}
SEL = {m: v('L3.PRD71.SELISIH_PAKAI_M', '*', ix(m=m)) for m in M}
USD_API = v('L3.PRD71.HARGA_PABEAN_API') * (1 + v('L3.PRD71.TARIF_BEA_API'))
def harga_bahan(m, t):
    rp = {MEKS: v('L3.PRD71.HARGA_EKSIPIEN', t), MKMS: v('L3.PRD71.HARGA_KEMASAN', t)}.get(m, F(0))
    usd = USD_API if m == MAPI else F(0)
    return (rp + usd * KURS[t]) * (1 + SKB), rp, usd
USE = {t: {(p, m): PR[t][p]['inp'] * (1 - REWORK[p]) * RESEP.get((p, m), F(0)) * (1 + SEL[m]) for p in P for m in M} for t in T}
BH = {t: {} for t in T}
for m in M:
    sq, sv = sa('L2.E2.STOK_UNIT', ix(m=m)), sa('L2.E2.SALDO_BAHAN', ix(m=m))
    cad0 = sa('L2.E2.CAD_USANG_BAHAN', ix(m=m))
    dio = v('L3.PRD71.DIO_BAHAN_M', '*', ix(m=m)); us = v('L3.PRD71.USANG_BAHAN', '*', ix(m=m))
    for i, t in enumerate(T):
        use = sum(USE[t][(p, m)] for p in P)
        use_n = sum(USE[T[nxt(i)]][(p, m)] for p in P)
        target = use_n * dio / DAYS[t]
        beli = max(F(0), use + target - sq)
        h, hrp, husd = harga_bahan(m, t)
        beli_rp = beli * h
        avg = (sv + beli_rp) / (sq + beli) if (sq + beli) else F(0)
        use_rp = use * avg
        eq, ev = sq + beli - use, sv + beli_rp - use_rp
        cad = ev * us
        BH[t][m] = dict(sq=sq, sv=sv, use=use, use_n=use_n, target=target, beli=beli, h=h, hrp=hrp, husd=husd,
                        beli_rp=beli_rp, avg=avg, use_rp=use_rp, eq=eq, ev=ev, cad0=cad0, cad=cad, bcad=cad - cad0, dio=dio, us=us)
        sq, sv, cad0 = eq, ev, cad

# ------------------------------------------------------------------ aset tetap, sewa, prepaid (K-60..K-65)
AS = {}
for a_ in A:
    i_ = ix(a=a_)
    AS[a_] = dict(tuj=txt('L1.11.TUJUAN', '*', i_), umur=v('L1.11.UMUR', '*', i_), sisa=v('L1.11.NILAI_SISA', '*', i_),
                  tgl=txt('L1.11.TGL', '*', i_), siap=txt('L1.11.BULAN_SIAP', '*', i_), lepas=txt('L1.11.BULAN_LEPAS', '*', i_),
                  h0=sa('L1.11.HARGA', i_), ak0=sa('L1.11.AKUM', i_), adp0=sa('L1.11.ADP', i_))
FA = {t: {} for t in T}
for a_ in A:
    d0 = AS[a_]; harga, akum, adp = d0['h0'], d0['ak0'], d0['adp0']
    for t in T:
        i_ = ix(a=a_)
        d = dict(capex=v('L1.11.CAPEX', t, i_),
                 peny=F(0), hasil=F(0), laba=F(0), pindah=F(0), lepas_h=F(0), lepas_ak=F(0))
        adp += d['capex']
        if d0['siap'] == t:
            d['pindah'] = adp; harga += adp; adp = F(0)
        if d0['lepas'] == t:
            d['hasil'] = v('L1.11.HASIL_JUAL', t, i_)
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum); harga = akum = F(0)
        else:
            start = d0['tgl'] if d0['tgl'] else d0['siap']
            if harga > 0 and start and mi(start) <= mi(t) < mi(start) + int(d0['umur']):
                d['peny'] = (harga - d0['sisa']) / d0['umur']; akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=d0['tuj'])
        FA[t][a_] = d

def isian_per(id_, idx=''):
    return IS.get((id_, idx), {})
sw = ix(l=SEWA)
SEWA_MULAI = txt('L1.12.MULAI_SEWA', '*', sw); SEWA_MASA = int(v('L1.12.MASA_SEWA', '*', sw))
SEWA_R = v('L1.12.DISKONTO', '*', sw) / 12; SEWA_TUJ = txt('L1.12.TUJUAN_SEWA', '*', sw)
SEWA_BAYAR = v('L1.12.BAYAR_SEWA', SEWA_MULAI, sw)
PV = SEWA_BAYAR * (1 - (1 + SEWA_R) ** (-SEWA_MASA)) / SEWA_R * (1 + SEWA_R)
LS = {}
liab, rou = sa('L1.12.LIAB_SEWA', sw), sa('L1.12.ROU', sw)
for t in T:
    d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0))
    if mi(SEWA_MULAI) <= mi(t) < mi(SEWA_MULAI) + SEWA_MASA:
        if t == SEWA_MULAI:
            d['tambah'] = PV; liab += PV; rou += PV
        else:
            d['bunga'] = liab * SEWA_R; liab += d['bunga']
        d['bayar'] = v('L1.12.BAYAR_SEWA', t, sw); liab -= d['bayar']
        d['peny'] = PV / SEWA_MASA; rou -= d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
    LS[t] = d

MASA_MANFAAT = int(v('L1.12.MASA_MANFAAT'))
SISA_PRE = v('L1.12.SISA_MASA_AWAL')
PP = {}
pre0 = sa('L1.12.PREPAID_SALDO'); pre = pre0; sisa_awal = pre0
cic0 = pre0 / (SISA_PRE if SISA_PRE else MASA_MANFAAT)
for t in T:
    a0 = min(cic0, sisa_awal); sisa_awal -= a0
    amort = a0
    for tb, val in isian_per('L1.12.PREPAID_BAYAR').items():
        if mi(tb) <= mi(t) < mi(tb) + MASA_MANFAAT: amort += F(val) / MASA_MANFAAT
    bayar = v('L1.12.PREPAID_BAYAR', t) if t in isian_per('L1.12.PREPAID_BAYAR') else F(0)
    PP[t] = dict(awal=pre, bayar=bayar, amort=amort, amort0=a0, akhir=pre + bayar - amort)
    pre = PP[t]['akhir']

# ------------------------------------------------------------------ SDM (K-50..K-58)
SD = {t: {} for t in T}
thr_b = {k: sa('L1.9.UTANG_THR', ix(k=k)) for k in K}; bon_b = {k: sa('L1.9.UTANG_BONUS', ix(k=k)) for k in K}
BUL_THR, BUL_BON = int(v('L1.9.BULAN_THR')), int(v('L1.9.BULAN_BONUS'))
PROG = ['KES', 'JHT', 'JKK', 'JKM', 'JP']
for t in T:
    nmon = int(t[-2:])
    for k in K:
        i_ = ix(k=k)
        hc = v('L1.9.HC_DASAR', t, i_) + v('L1.9.HC_KHUSUS', t, i_)
        dasar = (v('L1.9.GAJI_POKOK', t, i_) + v('L1.9.TUNJANGAN', t, i_)) * IUPAH[t] * (1 + SKU)
        gaji = hc * dasar * (1 + v('L1.9.LEMBUR_PCT', t, i_))
        harian = F(0)   # K-52: basis upah kosong, tanpa shift tambahan
        thr = hc * dasar * v('L1.9.FAKTOR_THR', t, i_) / 12
        bon = hc * dasar * v('L1.9.FAKTOR_BONUS', t, i_) / 12
        bp = {}
        for g_ in PROG:
            bt = v('L1.9.BATAS_' + g_, t)
            bp[g_] = hc * (min(dasar, bt) if bt else dasar) * v('L1.9.TARIF_' + g_, t)
        bpjs = sum(bp.values())
        thr_aw = thr_b[k]; thr_bayar = thr_aw + thr if nmon == BUL_THR else F(0); thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]; bon_bayar = bon_aw + bon if nmon == BUL_BON else F(0); bon_b[k] = bon_aw + bon - bon_bayar
        tot = gaji + harian + thr + bon + bpjs
        ug = (gaji + harian) * v('L1.9.HARI_BAYAR_GAJI', t) / DAYS[t]
        ub = bpjs * v('L1.9.HARI_BAYAR_BPJS', t) / DAYS[t]
        SD[t][k] = dict(hc=hc, dasar=dasar, gaji=gaji, harian=harian, thr=thr, bon=bon, bp=bp, bpjs=bpjs, tot=tot, ug=ug, ub=ub,
                        thr_aw=thr_aw, thr_bayar=thr_bayar, thr_ak=thr_b[k], bon_aw=bon_aw, bon_bayar=bon_bayar, bon_ak=bon_b[k])

# ------------------------------------------------------------------ pengembangan (K-29b)
PBERSAMA = v('L3.PRD71.PORSI_BERSAMA_PABRIK')
PKAP = v('L3.PRD71.PORSI_KAPITAL_PENG')
MASA_AM = int(v('L3.PRD71.MASA_AMORT_PENG'))
SISA_PENG = v('L2.E2.SISA_MASA_PENGEMBANGAN_AWAL')
PENG0 = sa('L2.E2.SALDO_PENGEMBANGAN')
cic_peng = PENG0 / (SISA_PENG if SISA_PENG else MASA_AM) if (SISA_PENG or MASA_AM) else F(0)
PG = {}
sisa_peng, saldo_peng, kaps = PENG0, PENG0, []
for t in T:
    kap = (SD[t]['TIDAK_LANGSUNG']['tot'] + SD[t]['STAF_PABRIK']['tot']) * PBERSAMA * PKAP
    kaps.append((t, kap))
    am_new = sum(kj / MASA_AM for tj, kj in kaps if mi(tj) <= mi(t) < mi(tj) + MASA_AM)
    am_old = min(cic_peng, sisa_peng); sisa_peng -= am_old
    am = am_new + am_old
    PG[t] = dict(kap=kap, am_new=am_new, am_old=am_old, am=am, awal=saldo_peng, akhir=saldo_peng + kap - am, sisa_old=sisa_peng)
    saldo_peng = PG[t]['akhir']

# ------------------------------------------------------------------ biaya produksi (K-28..K-35a, K-13b, K-16a)
POOL_DASAR_ID = {G[3]: 'L3.PRD71.ENERGI_POOL', G[4]: 'L2.E2.POOL_AIR_DASAR', G[5]: 'L3.PRD71.PEML_MESIN_POOL',
                 G[6]: 'L2.E2.POOL_PEML_BANG_DASAR', G[7]: 'L2.E2.POOL_RT_PABRIK_DASAR', G[8]: 'L3.PRD71.MUTU_POOL',
                 G[9]: 'L3.PRD71.ASURANSI_POOL'}
POOL_TARIF_ID = {G[3]: 'L2.E2.POOL_LISTRIK_TARIF', G[4]: 'L2.E2.POOL_AIR_TARIF', G[5]: 'L2.E2.POOL_PEML_MESIN_TARIF'}
BASIS_KIND = ['JO', 'JO', 'JM', 'JM', 'JM', 'JM', 'LUAS', 'JO', 'VOL', 'JM']   # menurut urutan pool (K-29)
LUAS = {p: v('L2.E2.LUAS_PRODUK', '*', ix(p=p)) for p in P}
HE = {j: v('L3.PRD71.HARGA_ENERGI_J', '*', ix(j=j)) for j in J}

CO = {t: {} for t in T}
wip_b = {p: sa('L2.E2.SALDO_WIP', ix(p=p)) for p in P}
fgv_b = {p: sa('L2.E2.SALDO_JADI', ix(p=p)) for p in P}
cadj_b = {p: sa('L2.E2.CAD_USANG_JADI', ix(p=p)) for p in P}
hak_b = {p: sa('L2.E2.ASET_HAK', ix(p=p)) for p in P}
for t in T:
    I = IINF[t]; cap = CAP[t]
    en = {}
    for p in P:
        en[p] = sum(PR[t][p]['uout'][s] * v('L3.PRD71.ENERGI_PS', t, ix(p=p, s=s, j=j)) * HE[j] * I * (1 + SKE) for s in S for j in J)
    peny_pabrik_fa = sum(FA[t][a_]['peny'] for a_ in A if FA[t][a_]['tuj'] == 'PABRIK')
    peny_pabrik_rou = LS[t]['peny'] if SEWA_TUJ == 'PABRIK' else F(0)
    pool = {G[0]: SD[t]['TIDAK_LANGSUNG']['tot'] * PBERSAMA * (1 - PKAP),
            G[1]: SD[t]['STAF_PABRIK']['tot'] * PBERSAMA * (1 - PKAP),
            G[2]: (peny_pabrik_fa + peny_pabrik_rou) * PBERSAMA}
    for g_, id_ in POOL_DASAR_ID.items():
        pool[g_] = v(id_, t) * I * ((1 + SKE) if g_ == G[3] else 1)
    keg = {g_: (v(POOL_TARIF_ID[g_], t) * cap['jm_tot'] * I * ((1 + SKE) if g_ == G[3] else 1) if g_ in POOL_TARIF_ID else F(0)) for g_ in G}
    basis = {}
    for n, g_ in enumerate(G):
        kd = BASIS_KIND[n]
        basis[g_] = cap['jo_p'] if kd == 'JO' else cap['jm_p'] if kd == 'JM' else LUAS if kd == 'LUAS' else {p: PR[t][p]['prod'] for p in P}
    var = {g_: pool[g_] * v('L2.E2.POOL_VAR_PCT', t, ix(g=g_)) for g_ in G}
    tet = {g_: pool[g_] - var[g_] for g_ in G}
    serap = {g_: tet[g_] * cap['fs'] for g_ in G}
    idle = sum(tet[g_] - serap[g_] for g_ in G)
    alok = {p: {g_: (var[g_] + serap[g_]) * basis[g_][p] / sum(basis[g_].values()) for g_ in G} for p in P}
    kegp = {p: sum(keg.values()) * cap['jm_p'][p] / cap['jm_tot'] for p in P}
    Lt = SD[t]['LANGSUNG']['tot'] * PBERSAMA
    upah = {p: Lt * cap['jo_p'][p] / cap['jo_tot'] for p in P}
    for p in P:
        bahan_m = {m: USE[t][(p, m)] * BH[t][m]['avg'] for m in M}
        bahan = sum(bahan_m.values())
        ovh = sum(alok[p].values()) + kegp[p]
        biaya = bahan + upah[p] + en[p] + ovh
        hw = v('L3.PRD71.HARI_WIP_PRODUK', '*', ix(p=p))
        wip1 = biaya * hw / DAYS[t]
        sel = biaya + wip_b[p] - wip1
        r_ = PR[t][p]
        den = r_['awal'] + r_['prod']
        cpp = (fgv_b[p] + sel) / den if den else F(0)
        hpp = r_['jual'] * cpp; afk = r_['hapus'] * cpp
        fg1 = fgv_b[p] + sel - hpp - afk
        cadj = fg1 * v('L3.PRD71.USANG_JADI', '*', ix(p=p))
        # hak pengembalian (K-13b)
        uret = sum(REV[t][(p, c)]['uret'] for c in C)
        hari_ret = v('L3.PRD71.HARI_RETUR', '*', ix(p=p))
        hak = uret * cpp * v('L3.PRD71.HAK_KEMBALI', '*', ix(p=p)) * hari_ret / DAYS[t]
        CO[t][p] = dict(bahan=bahan, bahan_m=bahan_m, upah=upah[p], en=en[p], ovh=ovh, alok=alok[p], kegp=kegp[p], biaya=biaya,
                        wip0=wip_b[p], wip1=wip1, hw=hw, sel=sel, fg0=fgv_b[p], cpp=cpp, hpp=hpp, afk=afk, fg1=fg1,
                        cadj0=cadj_b[p], cadj=cadj, uret=uret, hak0=hak_b[p], hak=hak, bhak=hak_b[p] - hak)
        wip_b[p] = wip1; fgv_b[p] = fg1; cadj_b[p] = cadj; hak_b[p] = hak
    CO[t]['_'] = dict(pool=pool, keg=keg, var=var, tet=tet, serap=serap, idle=idle, basis=basis, Lt=Lt,
                      peny_pabrik_fa=peny_pabrik_fa, peny_pabrik_rou=peny_pabrik_rou,
                      busang=sum(BH[t][m]['bcad'] for m in M) + sum(CO[t][p]['cadj'] - CO[t][p]['cadj0'] for p in P))

# rabat/retur terutang, royalti (K-13a, K-16a)
RR = {t: {} for t in T}
for t in T:
    D = DAYS[t]
    for p in P:
        rab = sum(REV[t][(p, c)]['rab'] for c in C); ret = sum(REV[t][(p, c)]['ret'] for c in C)
        neto = sum(REV[t][(p, c)]['neto'] for c in C)
        ld = rab * v('L3.PRD71.HARI_RABAT', '*', ix(p=p)) / D
        lr = ret * v('L3.PRD71.HARI_RETUR', '*', ix(p=p)) / D
        if p == PL:
            roy = max(v('L3.PRD71.ROYALTI_MINIMUM', t), neto * v('L3.PRD71.ROYALTI_LISENSI', t))
            uroy = roy * v('L3.PRD71.HARI_BAYAR_ROYALTI_LS', t) / D
        else:
            roy = uroy = F(0)
        RR[t][p] = dict(rab=rab, ret=ret, neto=neto, ld=ld, lr=lr, pb=ld + lr, roy=roy, uroy=uroy)

# ------------------------------------------------------------------ lapis umum: laporan
GA_IDS = ['SEWA_KANTOR', 'UTIL_KANTOR', 'KOMUNIKASI', 'ATK', 'PERJALANAN', 'PROFESIONAL', 'IZIN', 'ASURANSI', 'TI',
          'PEML_KANTOR', 'REPRESENTASI', 'SUMBANGAN', 'BANK', 'LAIN_UMUM']
GA_AKUN = {'SEWA_KANTOR': 'GA_SEWA_KANTOR', 'UTIL_KANTOR': 'GA_UTIL_KANTOR', 'KOMUNIKASI': 'GA_KOMUNIKASI', 'ATK': 'GA_ATK',
           'PERJALANAN': 'GA_PERJALANAN', 'PROFESIONAL': 'GA_PROFESIONAL', 'IZIN': 'GA_IZIN', 'ASURANSI': 'GA_ASURANSI',
           'TI': 'GA_TI', 'PEML_KANTOR': 'GA_PEML_KANTOR', 'REPRESENTASI': 'GA_REPRESENTASI', 'SUMBANGAN': 'GA_SUMBANGAN',
           'BANK': 'GA_BANK', 'LAIN_UMUM': 'GA_LAIN_UMUM'}
DEPTS = members('d')
FKI = [f_ for f_ in FAS if ATR.get(('f', f_, 'L1.12.JENIS')) == 'BERJANGKA']
FRK = [f_ for f_ in FAS if ATR.get(('f', f_, 'L1.12.JENIS')) == 'REVOLVER'][0]
O = dict(kas=sa('L1.15.KAS'), piut={c: sa('L1.14.PIUTANG', ix(c=c)) for c in C}, ckpn={c: sa('L1.14.CKPN_SALDO', ix(c=c)) for c in C},
         akr=sa('L1.12.AKRUAL'), ub=sa('L1.14.UTANG_BAHAN'), ul=sa('L1.14.UTANG_LAIN'), imb=sa('L1.9.LIAB_IMBALAN'),
         ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'), prov=sa('L1.12.PROVISI'), ptg=sa('L1.13.PAJAK_TANGGUHAN_SALDO'),
         modal=sa('L1.13.MODAL'), sl=sa('L1.13.SALDO_LABA'), oci=sa('L1.13.AKUM_OCI'),
         pinj={f_: sa('L1.12.PINJAMAN', ix(f=f_)) for f_ in FAS})

def open_bs():
    pers = (sum(sa('L2.E2.SALDO_BAHAN', ix(m=m)) for m in M) + sum(sa('L2.E2.SALDO_WIP', ix(p=p)) + sa('L2.E2.SALDO_JADI', ix(p=p)) for p in P)
            - sum(sa('L2.E2.CAD_USANG_BAHAN', ix(m=m)) for m in M) - sum(sa('L2.E2.CAD_USANG_JADI', ix(p=p)) for p in P))
    aol = sum(sa('L2.E2.PIUTANG_BRUTO', ix(p=p)) + sa('L2.E2.ASET_HAK', ix(p=p)) for p in P)
    lol = sum(sa('L2.E2.SALDO_UTANG_ROYALTI', ix(p=p)) + sa('L2.E2.LIAB_DISKON', ix(p=p)) + sa('L2.E2.LIAB_RETUR', ix(p=p)) for p in P)
    mka = sum(O['piut'].values()) - sum(O['ckpn'].values()) + pers + aol + sa('L1.14.UM_PEMASOK') + sa('L1.12.PREPAID_SALDO')
    mkl = (O['ub'] + O['ul'] + sa('L1.14.UM_PELANGGAN') + O['akr'] + sum(sa('L1.9.UTANG_THR', ix(k=k)) + sa('L1.9.UTANG_GAJI', ix(k=k)) +
           sa('L1.9.UTANG_BPJS', ix(k=k)) + sa('L1.9.UTANG_BONUS', ix(k=k)) for k in K) + O['imb'] + O['pph'] + O['ppn'] + O['prov'] + lol)
    fa = sum(AS[a_]['h0'] - AS[a_]['ak0'] + AS[a_]['adp0'] for a_ in A)
    aset = O['kas'] + mka + fa + sa('L1.12.ROU', sw) + PENG0 + O['ptg']
    liab = mkl + sum(O['pinj'].values()) + sa('L1.12.LIAB_SEWA', sw)
    return dict(mka=mka, mkl=mkl, aset=aset, liab=liab, ek=O['modal'] + O['sl'] + O['oci'])
OPEN = open_bs()

R = {}
st = dict(kas=O['kas'], piut=dict(O['piut']), ckpn=dict(O['ckpn']), akr=O['akr'], ub=O['ub'], ul=O['ul'], imb=O['imb'], ppn=O['ppn'],
          pph=O['pph'], pinj=dict(O['pinj']), sl=O['sl'], oci=O['oci'], prov=O['prov'], ptg=O['ptg'],
          ug={k: sa('L1.9.UTANG_GAJI', ix(k=k)) for k in K}, ubp={k: sa('L1.9.UTANG_BPJS', ix(k=k)) for k in K},
          lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0), mka=OPEN['mka'], mkl=OPEN['mkl'])
RUGI0 = v('L1.13.RUGI_FISKAL_AWAL')
for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]
    rev = REV[t]
    neto_c = {c: sum(rev[(p, c)]['neto'] for p in P) for c in C}
    porsi_int = {c: F(0) for c in C}   # K-16: porsi internal kosong
    pend = sum(neto_c.values())
    kot = sum(r['kot'] for r in rev.values()); rab = sum(r['rab'] for r in rev.values()); ret = sum(r['ret'] for r in rev.values())
    # beban pokok (K-37)
    hpp_p = sum(CO[t][p]['hpp'] for p in P); afk = sum(CO[t][p]['afk'] for p in P); idle = CO[t]['_']['idle']
    roy = sum(RR[t][p]['roy'] for p in P); bhak = sum(CO[t][p]['bhak'] for p in P); busang = CO[t]['_']['busang']
    am_peng = PG[t]['am']
    hpp = hpp_p + idle + afk + am_peng + roy + bhak + busang
    # beban penjualan (K-40..K-44)
    vol_c = {c: sum(rev[(p, c)]['vol'] for p in P) for c in C}
    kirim = sum(vol_c[c] * v('L1.8.KIRIM_UNIT', t, ix(c=c)) for c in C)
    komisi = sum(neto_c[c] * v('L1.8.KOMISI_PCT', t, ix(c=c)) for c in C)
    promosi = v('L1.8.PROMOSI_DASAR', t) * I
    listing = sum(v('L1.8.LISTING', t, ix(c=c)) for c in C)
    pkena = {c: v('L1.13.PORSI_KENA_PPN', t, ix(c=c)) for c in C}
    piut = {c: neto_c[c] * (1 + pkena[c] * TPPN) * v('L1.14.DSO', t, ix(c=c)) / D for c in C}
    ckpn = {c: piut[c] * v('L1.14.CKPN_PCT', t, ix(c=c)) for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = sum(FA[t][a_]['peny'] for a_ in A if FA[t][a_]['tuj'] == 'JUAL') + (LS[t]['peny'] if SEWA_TUJ == 'JUAL' else 0)
    jual_khusus = F(0)
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + jual_khusus
    # beban umum (K-45)
    ga = {g_: sum(v(f'L1.10.{g_}_DASAR', t, ix(d=d_)) for d_ in DEPTS) * I for g_ in GA_IDS}
    ga_tot = sum(ga.values())
    peny_umum = sum(FA[t][a_]['peny'] for a_ in A if FA[t][a_]['tuj'] == 'UMUM') + (LS[t]['peny'] if SEWA_TUJ == 'UMUM' else 0)
    imbal = v('L1.9.IMBALAN_KERJA', t)
    alok_bersama = v('L1.18.BIAYA_BERSAMA', t) * v('L1.18.PORSI_ENTITAS', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + imbal + PP[t]['amort'] + alok_bersama
    # lain-lain
    laba_lepas = sum(FA[t][a_]['laba'] for a_ in A)
    prov_beban = v('L1.12.PROVISI_BEBAN', t)
    lain = laba_lepas + v('L1.15.LAIN_LAIN', t) - prov_beban
    ebit = pend - hpp - bj - bu + lain
    peny_fa = sum(FA[t][a_]['peny'] for a_ in A)
    peny_tot = peny_fa + LS[t]['peny'] + am_peng
    bunga_f = {f_: st['pinj'][f_] * v('L1.12.BUNGA_PCT', t, ix(f=f_)) / 12 for f_ in FAS}
    pdpt_bunga = v('L1.15.PDPT_BUNGA', t)
    keu = sum(bunga_f.values()) + LS[t]['bunga'] - pdpt_bunga
    lsp = ebit - keu
    # pajak (K-83..K-87)
    kor = v('L1.13.KOREKSI', t)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += kor
    pkp = st['lsp_ytd'] + st['kor_ytd'] - RUGI0
    pph_ytd = max(F(0), pkp) * TPPH
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    ptg = v('L1.13.PAJAK_TANGGUHAN_SALDO', t)
    b_ptg = st['ptg'] - ptg
    lb = lsp - pph - b_ptg
    oci_uk = -v('L1.9.UKUR_ULANG', t)
    oci = oci_uk
    # PPN (K-80..K-82)
    ppn_k = sum((neto_c[c] - porsi_int[c]) * pkena[c] for c in C) * TPPN
    beli_b = sum(BH[t][m]['beli_rp'] for m in M)
    pool = CO[t]['_']['pool']; keg = CO[t]['_']['keg']
    ovh_tunai_pool = sum(pool[g_] + keg[g_] for g_ in G[3:])
    energi = sum(CO[t][p]['en'] for p in P)
    ovh_tunai = ovh_tunai_pool + energi
    dasar_lain = ga_tot + ovh_tunai + kirim + promosi + listing + jual_khusus
    capex = sum(FA[t][a_]['capex'] for a_ in A)
    ppn_m = (beli_b + dasar_lain + capex) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph25 = v('L1.13.PPH25', t); pph29 = v('L1.13.BAYAR_PPH29', t)
    pph_akhir = st['pph'] + pph - pph25 - pph29
    # modal kerja (K-90..K-96)
    ub = beli_b * (1 + TPPN * PMASUK) * v('L1.14.DPO_BAHAN', t) / D
    ul = dasar_lain * (1 + TPPN * PMASUK) * v('L1.14.DPO_LAIN', t) / D
    akr = (ga_tot + ovh_tunai) * v('L1.12.HARI_AKRUAL', t) / D
    imb = st['imb'] + imbal - v('L1.9.BAYAR_PESANGON', t) + v('L1.9.UKUR_ULANG', t)
    prov = st['prov'] + prov_beban - v('L1.12.PROVISI_PAKAI', t)
    pers_b = sum(BH[t][m]['ev'] for m in M); pers_w = sum(CO[t][p]['wip1'] for p in P); pers_j = sum(CO[t][p]['fg1'] for p in P)
    cad_b = sum(BH[t][m]['cad'] for m in M); cad_j = sum(CO[t][p]['cadj'] for p in P)
    pers = pers_b + pers_w + pers_j - cad_b - cad_j
    pbruto = sum(RR[t][p]['pb'] for p in P); hak = sum(CO[t][p]['hak'] for p in P)
    ld = sum(RR[t][p]['ld'] for p in P); lr = sum(RR[t][p]['lr'] for p in P); uroy = sum(RR[t][p]['uroy'] for p in P)
    um_pem = v('L1.14.UM_PEMASOK', t); um_pel = sum(v('L1.14.UM_PELANGGAN', t, ix(c=c)) for c in C)
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    mka = sum(piut.values()) - sum(ckpn.values()) + pers + pbruto + hak + um_pem + PP[t]['akhir']
    mkl = ub + ul + um_pel + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + prov + uroy + ld + lr
    # arus kas (K-103)
    # pengukuran kembali menaikkan liabilitas imbalan (sudah di kenaikan mkl) tetapi bukan laba: penyesuaian nonkas = −pengukuran kembali
    op = lb + peny_tot + b_ptg - laba_lepas - (mka - st['mka']) + (mkl - st['mkl']) - v('L1.9.UKUR_ULANG', t)
    hasil = sum(FA[t][a_]['hasil'] for a_ in A)
    inv = hasil - capex - PG[t]['kap']
    cair = sum(v('L1.12.CAIR', t, ix(f=f_)) for f_ in FKI); angs = sum(v('L1.12.ANGSURAN', t, ix(f=f_)) for f_ in FKI)
    setmod = v('L1.13.SETOR_MODAL', t); div = v('L1.13.DIVIDEN', t)
    fin0 = cair - angs - LS[t]['pokok'] + setmod - div
    kas_pre = st['kas'] + op + inv + fin0
    KMIN = v('L1.12.KAS_MIN', t); PLAF = v('L1.12.PLAFON', t, ix(f=FRK))
    rk0 = st['pinj'][FRK]
    rv = min(KMIN - kas_pre, PLAF - rk0) if kas_pre < KMIN else -min(kas_pre - KMIN, rk0)
    fin = fin0 + rv; kas = kas_pre + rv
    pinj = dict(st['pinj'])
    for f_ in FKI:
        pinj[f_] = st['pinj'][f_] + v('L1.12.CAIR', t, ix(f=f_)) - v('L1.12.ANGSURAN', t, ix(f=f_))
    pinj[FRK] = rk0 + rv
    # kas metode langsung (pemeriksaan independen)
    sdm_kas = sum(SD[t][k]['gaji'] - (SD[t][k]['ug'] - st['ug'][k]) + SD[t][k]['bpjs'] - (SD[t][k]['ub'] - st['ubp'][k])
                  + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    masuk = (sum(neto_c[c] * (1 + pkena[c] * TPPN) for c in C) - (sum(piut.values()) - sum(st['piut'].values()))
             + hasil + pdpt_bunga + max(F(0), rv) + cair + setmod)
    roy_bayar = roy - (uroy - sum(RR[T[i-1]][p]['uroy'] for p in P) if i else uroy - sum(sa('L2.E2.SALDO_UTANG_ROYALTI', ix(p=p)) for p in P))
    keluar = (beli_b * (1 + TPPN * PMASUK) - (ub - st['ub']) + dasar_lain * (1 + TPPN * PMASUK) - (ul - st['ul']) - (akr - st['akr'])
              + komisi + sdm_kas + PP[t]['bayar'] + capex * (1 + TPPN * PMASUK) + LS[t]['bayar'] + sum(bunga_f.values())
              + angs + setor + pph25 + pph29 + div + max(F(0), -rv) + roy_bayar + alok_bersama)
    # rabat/retur terutang dan tagihan bruto saling hapus; kapitalisasi dibayar lewat SDM (sudah di sdm_kas)
    kas_langsung = st['kas'] + masuk - keluar
    # neraca (K-102)
    fa_h = sum(FA[t][a_]['h'] for a_ in A); fa_ak = sum(FA[t][a_]['ak'] for a_ in A); adp = sum(FA[t][a_]['adp'] for a_ in A)
    sl = st['sl'] + lb - div
    akum_oci = st['oci'] + oci
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + PG[t]['akhir'] + ptg
    liab = mkl + sum(pinj.values()) + LS[t]['liab']
    ek = O['modal'] + setmod + sl + akum_oci
    R[t] = dict(neto_c=neto_c, pend=pend, kot=kot, rab=rab, ret=ret, hpp_p=hpp_p, idle=idle, afk=afk, roy=roy, bhak=bhak,
                busang=busang, am_peng=am_peng, hpp=hpp, vol_c=vol_c, kirim=kirim, komisi=komisi, promosi=promosi, listing=listing,
                piut=piut, ckpn=ckpn, bck=bck, peny_jual=peny_jual, bj=bj, ga=ga, ga_tot=ga_tot, peny_umum=peny_umum, imbal=imbal,
                bu=bu, laba_lepas=laba_lepas, lain=lain, ebit=ebit, peny_fa=peny_fa, peny_tot=peny_tot, ebitda=ebit + peny_tot,
                bunga_f=bunga_f, pdpt_bunga=pdpt_bunga, keu=keu, lsp=lsp, kor=kor, pkp=pkp, pph_ytd=pph_ytd, pph=pph, b_ptg=b_ptg,
                lb=lb, oci=oci, ppn_k=ppn_k, beli_b=beli_b, ovh_tunai_pool=ovh_tunai_pool, energi=energi, ovh_tunai=ovh_tunai,
                dasar_lain=dasar_lain, capex=capex, ppn_m=ppn_m, setor=setor, ppn_awal=st['ppn'], ppn_akhir=ppn_akhir,
                pph_awal=st['pph'], pph25=pph25, pph_akhir=pph_akhir, ub=ub, ul=ul, akr=akr, imb=imb, prov=prov, pers_b=pers_b,
                pers_w=pers_w, pers_j=pers_j, cad_b=cad_b, cad_j=cad_j, pers=pers, pbruto=pbruto, hak=hak, ld=ld, lr=lr, uroy=uroy,
                thr=thr, bon=bon, ug=ug, ubp=ubp, mka=mka, mkl=mkl, mka0=st['mka'], mkl0=st['mkl'], op=op, hasil=hasil, inv=inv,
                cair=cair, angs=angs, div=div, fin0=fin0, kas_pre=kas_pre, rv=rv, fin=fin, kas0=st['kas'], kas=kas,
                kas_langsung=kas_langsung, fa_h=fa_h, fa_ak=fa_ak, adp=adp, pinj=pinj, sl=sl, sl0=st['sl'], akum_oci=akum_oci,
                aset=aset, liab=liab, ek=ek, rou=LS[t]['rou'], liab_sewa=LS[t]['liab'], prepaid=PP[t]['akhir'], ptg=ptg,
                peng=PG[t]['akhir'], kap=PG[t]['kap'], sdm_kas=sdm_kas, roy_bayar=roy_bayar, KMIN=KMIN, rk0=rk0)
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, pinj=pinj, sl=sl,
              oci=akum_oci, prov=prov, ptg=ptg, ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K}, mka=mka, mkl=mkl)

# ------------------------------------------------------------------ pemeriksaan
CHECK = []
for t in T:
    x = R[t]
    CHECK.append((t, x['aset'] - x['liab'] - x['ek'], x['kas'] - x['kas_langsung'], x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']))
OPEN_CHECK = (OPEN['aset'] - OPEN['liab'] - OPEN['ek'], sum(TB0.values()))

if __name__ == '__main__':
    print('neraca pembuka selisih', float(OPEN_CHECK[0]), 'tb_awal jumlah', float(OPEN_CHECK[1]))
    for c_ in CHECK: print(c_[0], [float(z) for z in c_[1:]])
    for t in T:
        x = R[t]
        print(t, 'util', {s: round(float(CAP[t]['util'][s]), 4) for s in S}, 'fs', float(CAP[t]['fs']))
        print('  pend', float(x['pend']), 'hpp', float(x['hpp']), 'lb', float(x['lb']), 'kas', float(x['kas']), 'rv', float(x['rv']))
