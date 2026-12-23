# Hitung tangan KUNCI PRD-12 (penyusun kunci), langsung dari KEBIJAKAN.md PRD-12 dan masukan/ apa adanya.
# Tidak membaca registry, mesin, atau paket. Presisi penuh (Fraction); pembulatan hanya saat menulis kunci.
# Lapis umum disesuaikan dari skenario_prd01/hitung.py (butir bertanda † dibaca ulang); bagian B-E ditulis baru.
import csv, math
from fractions import Fraction as F

OUT = '/home/claude/backtest/PRD-12'
MAS = OUT + '/masukan'

def rd(path): return list(csv.DictReader(open(path, encoding='utf-8')))

# ------------------------------------------------------------------ baca masukan
PER = rd(MAS + '/periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ANG = rd(MAS + '/anggota.csv')
def mem(d): return [r['anggota'] for r in ANG if r['dimensi'] == d]
def attr(d, a):
    out = {}
    for r in ANG:
        if r['dimensi'] == d and r['anggota'] == a and r['atribut']:
            for kv in r['atribut'].split(';'):
                k, v = kv.split('=', 1); out[k] = v
    return out
P, C, S, M, B, J, G, K = mem('p'), mem('c'), mem('s'), mem('m'), mem('b'), mem('j'), mem('g'), mem('k')
A, FAS = mem('a'), mem('f')
DEPT = mem('d')[0]; SEWA = mem('l')[0]
BASIS = {s: attr('s', s)['L2.E3.BASIS_UPAH'] for s in S}
TUJUAN = {a: attr('a', a)['L1.11.TUJUAN'] for a in A}
JENIS_F = {f: attr('f', f)['L1.12.JENIS'] for f in FAS}
KI = [f for f in FAS if JENIS_F[f] == 'BERJANGKA'][0]
RK = [f for f in FAS if JENIS_F[f] == 'REVOLVER'][0]

ISI = {}
for r in rd(MAS + '/isian.csv'):
    ISI.setdefault(r['id'], {})[(r['indeks'], r['periode'])] = r['nilai']
def raw(id_, idx='', t='*'):
    d = ISI.get(id_, {})
    if (idx, t) in d: return d[(idx, t)]
    if (idx, '*') in d: return d[(idx, '*')]
    return None
def g(id_, idx='', t='*'):
    v = raw(id_, idx, t)
    return F(0) if v in (None, '') else F(v)
def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())
USED = set()   # id isian yang dirujuk hitungan
def gg(id_, idx='', t='*'):
    USED.add(id_); return g(id_, idx, t)
def gr(id_, idx='', t='*'):
    USED.add(id_); return raw(id_, idx, t)

SA = {}
for r in rd(MAS + '/saldo_awal.csv'): SA[(r['id'], r['indeks'])] = F(r['nilai'])
def sa(id_, idx=''): return SA.get((id_, idx), F(0))
TB0 = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}

# ------------------------------------------------------------------ util
def ti(t): return T.index(t)
def nxt_t(i): return T[i + 1] if i < len(T) - 1 else T[i]   # K-03
def mi(ym):
    y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
def fmt(x, d=2):
    x = F(x)
    s = f"{float(x):,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())

# ------------------------------------------------------------------ kalender dan indeks (K-05, K-07, K-08)
LIBUR = {t: gg('L1.1.HARI_LIBUR', '', t) for t in T}
HK = {t: DAYS[t] - LIBUR[t] for t in T}
IINF, IUPAH = {}, {}
a_, b_ = F(1), F(1)
for t in T:
    a_ *= 1 + gg('L1.1.INFLASI', '', t); b_ *= 1 + gg('L1.1.NAIK_UPAH', '', t); IINF[t] = a_; IUPAH[t] = b_
SKV = {t: 1 + gg('L1.17.SKEN_VOL', '', t) for t in T}
SKH = {t: 1 + gg('L1.17.SKEN_HARGA', '', t) for t in T}
SKB = {t: 1 + gg('L1.17.SKEN_BAHAN', '', t) for t in T}
SKE = {t: 1 + gg('L1.17.SKEN_ENERGI', '', t) for t in T}
SKU = {t: 1 + gg('L1.17.SKEN_UPAH', '', t) for t in T}

# ------------------------------------------------------------------ rute dan rendemen (K-21)
LEWAT = {(p, s): (gr('L2.E3.TIDAK_LEWAT', ix(p=p, s=s)) or '').strip().upper() != 'YA' for p in P for s in S}
S_PERS, S_EKS, S_KER, S_KEM = S   # urutan dari hulu (bagian P)
REND = {}
LOSS = {}
for p in P:
    rp = raw('L3.PRD12.REND_PERSIAPAN', ix(p=p)); USED.add('L3.PRD12.REND_PERSIAPAN')
    kadar = gg('L3.PRD12.KADAR_UTAMA', ix(p=p)); sisa = gg('L3.PRD12.SISA_AMPAS', ix(p=p)); kamp = gg('L3.PRD12.KOEF_AMPAS', ix(p=p))
    loss = sisa * kamp / kadar if kadar else F(0)
    LOSS[p] = loss
    susut = raw('L3.PRD12.SUSUT_AIR', ix(p=p)); USED.add('L3.PRD12.SUSUT_AIR')
    grade = raw('L3.PRD12.PORSI_GRADE_UTAMA', ix(p=p)); USED.add('L3.PRD12.PORSI_GRADE_UTAMA')
    r = {S_PERS: F(rp) if rp not in (None, '') else F(1),
         S_EKS: kadar * (1 - loss),
         S_KER: 1 - F(susut) if susut not in (None, '') else F(1),
         S_KEM: F(grade) if grade not in (None, '') else F(1)}
    REND[p] = {s: (r[s] if LEWAT[(p, s)] else F(1)) for s in S}
# produk ikutan: jenis -> (tahap, id koefisien)
IK_DEF = {'kulit dan kotoran': (S_PERS, 'L3.PRD12.KOEF_KULIT'), 'ampas dan onggok': (S_EKS, 'L3.PRD12.KOEF_AMPAS'),
          'bungkil': (S_EKS, 'L3.PRD12.KOEF_BUNGKIL'), 'grade bawah': (S_KEM, 'L3.PRD12.KOEF_GRADE_BAWAH')}
TAHAP_IK = {b: IK_DEF[b][0] for b in B}
KOEF = {(p, b): gg(IK_DEF[b][1], ix(p=p)) for p in P for b in B}

# ------------------------------------------------------------------ rencana barang jadi (K-10, K-23) + alur massa (K-21)
VOL = {(p, c): [gg('L2.E3.VOL_JUAL', ix(p=p, c=c), t) * SKV[t] for t in T] for p in P for c in C}
jual = {p: [sum(VOL[(p, c)][i] for c in C) for i in range(len(T))] for p in P}
DIOJ = {p: gg('L3.PRD12.HARI_STOK_JADI', ix(p=p)) for p in P}
HAPUS_PCT = {p: gg('L3.PRD12.SUSUT_OPNAME', ix(p=p)) for p in P}
FGU0 = {p: sa('L2.E3.STOK_JADI_UNIT', ix(p=p)) for p in P}
PR = {t: {} for t in T}
for p in P:
    awal = FGU0[p]
    for i, t in enumerate(T):
        nxt = jual[p][i + 1] if i < len(T) - 1 else jual[p][i]
        target = nxt * DIOJ[p] / DAYS[t]
        hapus = awal * HAPUS_PCT[p]
        prod = max(F(0), jual[p][i] + target + hapus - awal)
        akhir = awal + prod - jual[p][i] - hapus
        uin, uout, chain = {}, {}, {}
        x = prod
        for s in reversed(S):
            chain[s] = x / REND[p][s]
            uin[s] = chain[s] if LEWAT[(p, s)] else F(0)
            uout[s] = uin[s] * REND[p][s]
            x = chain[s]
        ik = {b: uin[TAHAP_IK[b]] * KOEF[(p, b)] for b in B}
        susut = {s: uin[s] - uout[s] - sum(ik[b] for b in B if TAHAP_IK[b] == s) for s in S}
        PR[t][p] = dict(awal=awal, jual=jual[p][i], target=target, hapus=hapus, prod=prod, akhir=akhir, nxt=nxt,
                        uin=uin, uout=uout, chain=chain, ik=ik, susut=susut, input=chain[S[0]])
        awal = akhir

# ------------------------------------------------------------------ jam, utilisasi, shift tambahan (K-20, K-22, K-22a, K-31)
LINI = {s: gg('L2.E3.LINI', ix(s=s)) for s in S}
SHIFT = {s: gg('L2.E3.SHIFT', ix(s=s)) for s in S}
JAMSHIFT = {s: gg('L2.E3.JAM_SHIFT', ix(s=s)) for s in S}
HENTI = {s: gg('L3.PRD12.HENTI_TAHAP', ix(s=s)) for s in S}
SHIFT_CAD = {s: gg('L2.E3.SHIFT_CADANGAN', ix(s=s)) for s in S}
BIAYA_SHIFT_DASAR = {s: gg('L2.E3.BIAYA_SHIFT_DASAR', ix(s=s)) for s in S}
JM_ID = {S_PERS: 'L3.PRD12.JAM_PERSIAPAN', S_EKS: 'L3.PRD12.JAM_EKSTRAKSI', S_KER: 'L3.PRD12.JAM_KERING', S_KEM: 'L3.PRD12.JAM_KEMAS'}
JM = {(p, s): gg(JM_ID[s], ix(p=p)) for p in P for s in S}
JO = {(p, s): gg('L3.PRD12.JAM_ORANG_TAHAP', ix(p=p, s=s)) for p in P for s in S}
KAPN = gg('L3.PRD12.KAP_NORMAL_L3')
TARIF_BORONG = {s: gg('L2.E3.TARIF_BORONG', ix(s=s)) for s in S}
TARIF_JAM = gg('L1.9.TARIF_JAM_HARIAN')
CAP = {}
for t in T:
    hk = HK[t]
    jps = {s: hk * JAMSHIFT[s] * LINI[s] * (1 - HENTI[s]) for s in S}
    avail = {s: SHIFT[s] * jps[s] for s in S}
    jm_s = {s: sum(PR[t][p]['uin'][s] * JM[(p, s)] for p in P) for s in S}
    jo_s = {s: sum(PR[t][p]['uin'][s] * JO[(p, s)] for p in P) for s in S}
    util = {s: (jm_s[s] / avail[s] if avail[s] else F(0)) for s in S}
    umax = max(util.values())
    fs = min(F(1), umax / KAPN)
    kurang = {s: max(F(0), jm_s[s] - avail[s]) for s in S}
    shift_buka = {s: (min(int(SHIFT_CAD[s]), math.ceil(kurang[s] / jps[s])) if SHIFT_CAD[s] and jps[s] else 0) for s in S}
    biaya_shift = {s: shift_buka[s] * BIAYA_SHIFT_DASAR[s] * IUPAH[t] * SKU[t] for s in S}
    efektif = {s: avail[s] + shift_buka[s] * jps[s] for s in S}
    jm_p = {p: sum(PR[t][p]['uin'][s] * JM[(p, s)] for s in S) for p in P}
    jo_p = {p: sum(PR[t][p]['uin'][s] * JO[(p, s)] for s in S) for p in P}
    CAP[t] = dict(hk=hk, jps=jps, avail=avail, jm_s=jm_s, jo_s=jo_s, util=util, umax=umax, fs=fs, kurang=kurang,
                  shift=shift_buka, biaya_shift=biaya_shift, efektif=efektif, jm_p=jm_p, jo_p=jo_p,
                  jm_tot=sum(jm_p.values()), jo_tot=sum(jo_p.values()))

# ------------------------------------------------------------------ produk ikutan (K-23a, K-23b, K-15)
H_IK = {b: [gg('L3.PRD12.HARGA_IKUTAN_L3', ix(b=b), t) for t in T] for b in B}
OLAH = {b: gg('L3.PRD12.BIAYA_OLAH_IKUTAN', ix(b=b)) for b in B}
DIO_IK = {b: gg('L2.E3.DIO_IKUTAN', ix(b=b)) for b in B}
IK = {t: {} for t in T}
for b in B:
    su, sv = sa('L2.E3.STOK_IKUTAN_UNIT', ix(b=b)), sa('L2.E3.SALDO_IKUTAN', ix(b=b))
    for i, t in enumerate(T):
        harga = H_IK[b][i] * SKH[t]
        nrv = harga * (1 - OLAH[b])
        per_p = {p: PR[t][p]['ik'][b] for p in P}
        bentuk = sum(per_p.values())
        bentuk_n = sum(PR[nxt_t(i)][p]['ik'][b] for p in P)
        masuk = bentuk * nrv
        target = bentuk_n * DIO_IK[b] / DAYS[t]
        ju = max(F(0), su + bentuk - target)
        avg = (sv + masuk) / (su + bentuk) if (su + bentuk) else F(0)
        hpp = ju * avg
        pdpt = ju * harga
        olah = pdpt * OLAH[b]
        IK[t][b] = dict(su=su, sv=sv, harga=harga, nrv=nrv, per_p=per_p, bentuk=bentuk, bentuk_n=bentuk_n, masuk=masuk,
                        target=target, ju=ju, avg=avg, hpp=hpp, pdpt=pdpt, olah=olah, eu=su + bentuk - ju, ev=sv + masuk - hpp)
        su, sv = su + bentuk - ju, sv + masuk - hpp
KREDIT = {t: {p: sum(PR[t][p]['ik'][b] * IK[t][b]['nrv'] for b in B) for p in P} for t in T}

# ------------------------------------------------------------------ bahan (K-24..K-27)
MB, MK = 'bahan segar', 'kemasan'
RESEP = {p: gg('L3.PRD12.RESEP_BAHAN', ix(p=p)) for p in P}
ISI_SAK = {p: gg('L3.PRD12.ISI_SAK', ix(p=p)) for p in P}
SAK_RUSAK = {p: gg('L3.PRD12.SAK_RUSAK', ix(p=p)) for p in P}
KEM_KG = {p: ((1 + SAK_RUSAK[p]) / ISI_SAK[p] if ISI_SAK[p] else F(0)) for p in P}
REWORK = {p: gg('L2.E3.REWORK_PCT', ix(p=p)) for p in P}
SELISIH = {m: gg('L2.E3.SELISIH_PAKAI', ix(m=m)) for m in M}
RAFAKSI = gg('L3.PRD12.RAFAKSI')
DIOB = {m: gg('L2.E3.DIO_BAHAN', ix(m=m)) for m in M}
def harga_bahan(m, t):
    if m == MB: hr, rf = gg('L3.PRD12.HARGA_BAHAN_L3', '', t), RAFAKSI
    else: hr, rf = gg('L3.PRD12.HARGA_KEMASAN', '', t), F(0)
    usd = gg('L2.E3.HARGA_USD', ix(m=m), t) * gg('L1.1.KURS', '', t)
    if rf == 1: return F(0)
    return (hr + usd) / (1 - rf) * SKB[t]
def pakai_qty(t, p, m):
    r = PR[t][p]
    if m == MB: q = r['input'] * RESEP[p] * (1 - REWORK[p])
    else: q = r['prod'] * KEM_KG[p]
    return q * (1 + SELISIH[m])
USE = {t: {(p, m): pakai_qty(t, p, m) for p in P for m in M} for t in T}
BH = {t: {} for t in T}
for m in M:
    sq, sv = sa('L2.E3.STOK_UNIT', ix(m=m)), sa('L2.E3.SALDO_BAHAN', ix(m=m))
    for i, t in enumerate(T):
        use = sum(USE[t][(p, m)] for p in P)
        use_n = sum(USE[nxt_t(i)][(p, m)] for p in P)
        target = use_n * DIOB[m] / DAYS[t]
        beli = max(F(0), use + target - sq)
        h = harga_bahan(m, t)
        beli_rp = beli * h
        avg = (sv + beli_rp) / (sq + beli) if (sq + beli) else F(0)
        use_rp = use * avg
        BH[t][m] = dict(sq=sq, sv=sv, use=use, use_n=use_n, target=target, beli=beli, h=h, beli_rp=beli_rp,
                        avg=avg, use_rp=use_rp, eq=sq + beli - use, ev=sv + beli_rp - use_rp)
        sq, sv = sq + beli - use, sv + beli_rp - use_rp

# ------------------------------------------------------------------ energi (K-28): (p, s, j) -> pemakaian per kg masuk tahap
EN_UNIT = {}
for p in P:
    for (id_, s, j) in [('L3.PRD12.AIR_PROSES_KG', S_PERS, 'air proses'), ('L3.PRD12.LISTRIK_PROSES', S_EKS, 'listrik'),
                        ('L3.PRD12.BBM_KERING', S_KER, 'bahan bakar pengering')]:
        v = gg(id_, ix(p=p))
        if v: EN_UNIT[(p, s, j)] = v
    for s in S:
        for j in J:
            v = gg('L2.E3.ENERGI_UNIT', ix(p=p, s=s, j=j))
            if v: EN_UNIT[(p, s, j)] = EN_UNIT.get((p, s, j), 0) + v
HENERGI = {j: gg('L3.PRD12.HARGA_ENERGI_L3', ix(j=j)) for j in J}
HARI_WIP = {p: gg('L2.E3.HARI_WIP', ix(p=p)) for p in P}
LUAS = {p: gg('L2.E3.LUAS_PRODUK', ix(p=p)) for p in P}

POOL_ID = {'listrik pabrik': 'L2.E3.POOL_LISTRIK_DASAR', 'air dan utilitas': 'L2.E3.POOL_AIR_DASAR',
           'pemeliharaan mesin': 'L2.E3.POOL_PEML_MESIN_DASAR', 'pemeliharaan bangunan': 'L2.E3.POOL_PEML_BANG_DASAR',
           'rumah tangga pabrik': 'L2.E3.POOL_RT_PABRIK_DASAR', 'mutu dan sanitasi': 'L2.E3.POOL_MUTU_DASAR',
           'asuransi pabrik': 'L2.E3.POOL_ASURANSI_PABRIK_DASAR'}
POOL_DASAR = {gp: gg(i_) for gp, i_ in POOL_ID.items()}
POOL_TARIF_ID = {'listrik pabrik': 'L2.E3.POOL_LISTRIK_TARIF', 'air dan utilitas': 'L2.E3.POOL_AIR_TARIF',
                 'pemeliharaan mesin': 'L2.E3.POOL_PEML_MESIN_TARIF'}
POOL_TARIF = {gp: gg(i_) for gp, i_ in POOL_TARIF_ID.items()}
POOL_VAR = {gp: gg('L2.E3.POOL_VAR_PCT', ix(g=gp)) for gp in G}
PORSI_BERSAMA = gg('L2.E3.PORSI_BERSAMA')

# ------------------------------------------------------------------ aset tetap, sewa, prepaid (K-60..K-65)
AS = {}
for a in A:
    AS[a] = dict(tuj=TUJUAN[a], umur=int(gg('L1.11.UMUR', ix(a=a))), sisa=gg('L1.11.NILAI_SISA', ix(a=a)),
                 tgl=gr('L1.11.TGL', ix(a=a)), h0=sa('L1.11.HARGA', ix(a=a)), ak0=sa('L1.11.AKUM', ix(a=a)),
                 adp0=sa('L1.11.ADP', ix(a=a)), siap=gr('L1.11.BULAN_SIAP', ix(a=a)), lepas=gr('L1.11.BULAN_LEPAS', ix(a=a)))
    USED.update(['L1.11.HARGA_AWAL', 'L1.11.AKUM_AWAL'])
    assert g('L1.11.HARGA_AWAL', ix(a=a)) == AS[a]['h0'] and g('L1.11.AKUM_AWAL', ix(a=a)) == AS[a]['ak0'], a
FA = {t: {} for t in T}
for a in A:
    d0 = AS[a]; harga, akum, adp = d0['h0'], d0['ak0'], d0['adp0']
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=gg('L1.11.CAPEX', ix(a=a), t), peny=F(0),
                 lepas_h=F(0), lepas_ak=F(0), hasil=gg('L1.11.HASIL_JUAL', ix(a=a), t), laba=F(0), pindah=F(0))
        adp += d['capex']
        if d0['siap'] == t:
            d['pindah'] = adp; harga += adp; adp = F(0)
        if d0['lepas'] == t:
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum)
            harga, akum = F(0), F(0)
        else:
            start = d0['tgl'] or d0['siap']
            if harga > 0 and start and mi(t) >= mi(start) and mi(t) < mi(start) + d0['umur']:
                d['peny'] = (harga - d0['sisa']) / d0['umur']
                akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=d0['tuj'])
        FA[t][a] = d
SEWA_TUJ = attr('l', SEWA).get('L1.12.TUJUAN_SEWA') or gr('L1.12.TUJUAN_SEWA', ix(l=SEWA))
SEWA_MULAI = gr('L1.12.MULAI_SEWA', ix(l=SEWA)); SEWA_MASA = int(gg('L1.12.MASA_SEWA', ix(l=SEWA)))
SEWA_DISK = gg('L1.12.DISKONTO', ix(l=SEWA))
SEWA_BAYAR = {t: gg('L1.12.BAYAR_SEWA', ix(l=SEWA), t) for t in T}
rr = SEWA_DISK / 12
B0 = SEWA_BAYAR[SEWA_MULAI]
PV = B0 * (1 - (1 + rr) ** (-SEWA_MASA)) / rr * (1 + rr)
LS = {}
liab, rou = sa('L1.12.LIAB_SEWA', ix(l=SEWA)), sa('L1.12.ROU', ix(l=SEWA))
for t in T:
    d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0))
    if mi(t) >= mi(SEWA_MULAI) and mi(t) < mi(SEWA_MULAI) + SEWA_MASA:
        if t == SEWA_MULAI:
            d['tambah'] = PV; liab += PV; rou += PV
        else:
            d['bunga'] = liab * rr; liab += d['bunga']
        d['bayar'] = SEWA_BAYAR[t]; liab -= d['bayar']
        d['peny'] = PV / SEWA_MASA; rou -= d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
    LS[t] = d
PP = {}
PRE0 = sa('L1.12.PREPAID_SALDO')
MASA_MANFAAT = int(gg('L1.12.MASA_MANFAAT'))
_sisa = gr('L1.12.SISA_MASA_AWAL')
SISA_MASA_AWAL = int(F(_sisa)) if _sisa not in (None, '') else MASA_MANFAAT
pre = PRE0; sisa_awal = PRE0
for i, t in enumerate(T):
    amort_awal = min(sisa_awal, PRE0 / SISA_MASA_AWAL) if i < SISA_MASA_AWAL else F(0)
    sisa_awal -= amort_awal
    amort = amort_awal
    for tb in T:
        v = gg('L1.12.PREPAID_BAYAR', '', tb) if raw('L1.12.PREPAID_BAYAR', '', tb) and ('', tb) in ISI.get('L1.12.PREPAID_BAYAR', {}) else F(0)
        if v and mi(t) >= mi(tb) and mi(t) < mi(tb) + MASA_MANFAAT:
            amort += v / MASA_MANFAAT
    bayar = gg('L1.12.PREPAID_BAYAR', '', t) if ('', t) in ISI.get('L1.12.PREPAID_BAYAR', {}) else F(0)
    PP[t] = dict(awal=pre, bayar=bayar, amort=amort, amort_awal=amort_awal, akhir=pre + bayar - amort)
    pre = PP[t]['akhir']

# ------------------------------------------------------------------ SDM (K-50..K-58)
HC = {k: gg('L1.9.HC_DASAR', ix(k=k)) + gg('L1.9.HC_KHUSUS', ix(k=k)) for k in K}
GP = {k: gg('L1.9.GAJI_POKOK', ix(k=k)) for k in K}
TJ = {k: gg('L1.9.TUNJANGAN', ix(k=k)) for k in K}
LEMBUR = {k: gg('L1.9.LEMBUR_PCT', ix(k=k)) for k in K}
FTHR = {k: gg('L1.9.FAKTOR_THR', ix(k=k)) for k in K}
FBON = {k: gg('L1.9.FAKTOR_BONUS', ix(k=k)) for k in K}
BULAN_THR = int(gg('L1.9.BULAN_THR')); BULAN_BONUS = int(gg('L1.9.BULAN_BONUS'))
PROG = {nm: (gg(f'L1.9.TARIF_{nm}'), gg(f'L1.9.BATAS_{nm}')) for nm in ('KES', 'JHT', 'JKK', 'JKM', 'JP')}
HBG, HBB, HAKR = gg('L1.9.HARI_BAYAR_GAJI'), gg('L1.9.HARI_BAYAR_BPJS'), gg('L1.12.HARI_AKRUAL')
SD = {t: {} for t in T}
thr_b = {k: sa('L1.9.UTANG_THR', ix(k=k)) for k in K}; bon_b = {k: sa('L1.9.UTANG_BONUS', ix(k=k)) for k in K}
for i, t in enumerate(T):
    nmon = int(t[-2:])
    for k in K:
        dasar = (GP[k] + TJ[k]) * IUPAH[t] * SKU[t]
        gaji = HC[k] * dasar * (1 + LEMBUR[k])
        harian = borong = shiftb = F(0)
        if k == 'LANGSUNG':   # K-52
            harian = sum(CAP[t]['jo_s'][s] for s in S if BASIS[s] == 'JAM') * TARIF_JAM * IUPAH[t] * SKU[t]
            borong = sum(sum(PR[t][p]['uout'][s] * (TARIF_BORONG[s] + (gg('L2.E3.TARIF_BORONG_PRODUK', ix(p=p, s=s)) - TARIF_BORONG[s]
                                                                        if gg('L2.E3.TARIF_BORONG_PRODUK', ix(p=p, s=s)) else 0)) for p in P)
                         for s in S if BASIS[s] == 'BORONG') * IUPAH[t] * SKU[t]
            shiftb = sum(CAP[t]['biaya_shift'].values())
        upah_hb = harian + borong + shiftb
        thr = HC[k] * dasar * FTHR[k] / 12
        bon = HC[k] * dasar * FBON[k] / 12
        prog = {nm: HC[k] * (min(dasar, bt) if bt else dasar) * tr for nm, (tr, bt) in PROG.items()}
        bpjs = sum(prog.values())
        thr_aw = thr_b[k]
        thr_bayar = thr_aw + thr if nmon == BULAN_THR else F(0)
        thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]
        bon_bayar = bon_aw + bon if nmon == BULAN_BONUS else F(0)
        bon_b[k] = bon_aw + bon - bon_bayar
        tot = gaji + upah_hb + thr + bon + bpjs
        ug = (gaji + upah_hb) * HBG / DAYS[t]
        ub = bpjs * HBB / DAYS[t]
        SD[t][k] = dict(dasar=dasar, gaji=gaji, harian=harian, borong=borong, shiftb=shiftb, upah_hb=upah_hb, thr=thr, bon=bon,
                        prog=prog, bpjs=bpjs, tot=tot, ug=ug, ub=ub, thr_aw=thr_aw,
                        thr_bayar=thr_bayar, thr_ak=thr_b[k], bon_ak=bon_b[k], bon_bayar=bon_bayar)

# ------------------------------------------------------------------ biaya produksi (K-28..K-35)
CO = {t: {} for t in T}
wip_b = {p: sa('L2.E3.SALDO_WIP', ix(p=p)) for p in P}
fgv_b = {p: sa('L2.E3.SALDO_JADI', ix(p=p)) for p in P}
for t in T:
    I = IINF[t]; cap = CAP[t]
    en = {}
    for p in P:
        d = {}
        for (pp, s, j), q in EN_UNIT.items():
            if pp == p and LEWAT[(p, s)]:
                d[(s, j)] = PR[t][p]['uin'][s] * q * HENERGI[j] * I * SKE[t]
        en[p] = dict(rinci=d, tot=sum(d.values()))
    peny_pabrik = (sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == 'PABRIK') + (LS[t]['peny'] if SEWA_TUJ == 'PABRIK' else 0)) * PORSI_BERSAMA
    pool = {'SDM tidak langsung': SD[t]['TIDAK_LANGSUNG']['tot'] * PORSI_BERSAMA, 'staf pabrik': SD[t]['STAF_PABRIK']['tot'] * PORSI_BERSAMA,
            'penyusutan pabrik': peny_pabrik}
    for gp, v in POOL_DASAR.items():
        pool[gp] = v * I * (SKE[t] if gp == 'listrik pabrik' else 1)
    gerak = {gp: POOL_TARIF[gp] * cap['jm_tot'] * I * (SKE[t] if gp == 'listrik pabrik' else 1) for gp in POOL_TARIF}
    gerak_tot = sum(gerak.values())
    ovh_gerak = {p: (gerak_tot * cap['jm_p'][p] / cap['jm_tot'] if cap['jm_tot'] else F(0)) for p in P}
    basis = {}
    for gp in G:
        if gp in ('SDM tidak langsung', 'staf pabrik', 'rumah tangga pabrik'): basis[gp] = cap['jo_p']
        elif gp == 'pemeliharaan bangunan': basis[gp] = dict(LUAS)
        elif gp == 'mutu dan sanitasi': basis[gp] = {p: PR[t][p]['prod'] for p in P}
        else: basis[gp] = cap['jm_p']
    var = {gp: pool[gp] * POOL_VAR[gp] for gp in G}
    tet = {gp: pool[gp] - var[gp] for gp in G}
    serap = {gp: tet[gp] * cap['fs'] for gp in G}
    idle = sum(tet[gp] - serap[gp] for gp in G)
    alok = {p: {} for p in P}
    for gp in G:
        sb = sum(basis[gp].values())
        for p in P:
            alok[p][gp] = (var[gp] + serap[gp]) * basis[gp][p] / sb if sb else F(0)
        if not sb: idle += var[gp] + serap[gp]
    Lg = SD[t]['LANGSUNG']
    upah = {p: Lg['tot'] * PORSI_BERSAMA * cap['jo_p'][p] / cap['jo_tot'] for p in P}
    for p in P:
        bahan_m = {m: USE[t][(p, m)] * BH[t][m]['avg'] for m in M}
        bahan = sum(bahan_m.values())
        ovh_alok = sum(alok[p].values())
        ovh = ovh_alok + ovh_gerak[p]
        biaya = bahan + upah[p] + en[p]['tot'] + ovh - KREDIT[t][p]
        wip1 = biaya * HARI_WIP[p] / DAYS[t]
        sel = biaya + wip_b[p] - wip1
        r_ = PR[t][p]
        cpp = (fgv_b[p] + sel) / (r_['awal'] + r_['prod']) if (r_['awal'] + r_['prod']) else F(0)
        hpp = r_['jual'] * cpp; afk = r_['hapus'] * cpp
        fg1 = fgv_b[p] + sel - hpp - afk
        CO[t][p] = dict(bahan=bahan, bahan_m=bahan_m, upah=upah[p], en=en[p], ovh=ovh, ovh_alok=ovh_alok, ovh_gerak=ovh_gerak[p],
                        alok=alok[p], kredit=KREDIT[t][p], biaya=biaya, wip0=wip_b[p], wip1=wip1,
                        sel=sel, fg0=fgv_b[p], cpp=cpp, hpp=hpp, afk=afk, fg1=fg1)
        wip_b[p] = wip1; fgv_b[p] = fg1
    CO[t]['_'] = dict(pool=pool, gerak=gerak, gerak_tot=gerak_tot, var=var, tet=tet, serap=serap, idle=idle, basis=basis,
                      peny_pabrik=peny_pabrik)

# ------------------------------------------------------------------ lapis umum: masukan
HARGA = {(p, c): gg('L2.E3.HARGA', ix(p=p, c=c)) for p in P for c in C}
DISKON = {(p, c): gg('L2.E3.DISKON_PCT', ix(p=p, c=c)) for p in P for c in C}
KLAIM = {(p, c): gg('L2.E3.KLAIM_PCT', ix(p=p, c=c)) for p in P for c in C}
RETUR = {(p, c): gg('L2.E3.RETUR_PCT', ix(p=p, c=c)) for p in P for c in C}
KIRIM = {c: gg('L1.8.KIRIM_UNIT', ix(c=c)) for c in C}
KOMISI = {c: gg('L1.8.KOMISI_PCT', ix(c=c)) for c in C}
CKPN_PCT = {c: gg('L1.14.CKPN_PCT', ix(c=c)) for c in C}
DSO = {c: gg('L1.14.DSO', ix(c=c)) for c in C}
PKENA = {c: gg('L1.13.PORSI_KENA_PPN', ix(c=c)) for c in C}
DPO_B, DPO_L = gg('L1.14.DPO_BAHAN'), gg('L1.14.DPO_LAIN')
GA_IDS = ['L1.10.SEWA_KANTOR_DASAR', 'L1.10.UTIL_KANTOR_DASAR', 'L1.10.KOMUNIKASI_DASAR', 'L1.10.ATK_DASAR', 'L1.10.PERJALANAN_DASAR',
          'L1.10.PROFESIONAL_DASAR', 'L1.10.IZIN_DASAR', 'L1.10.ASURANSI_DASAR', 'L1.10.TI_DASAR', 'L1.10.PEML_KANTOR_DASAR',
          'L1.10.REPRESENTASI_DASAR', 'L1.10.SUMBANGAN_DASAR', 'L1.10.BANK_DASAR', 'L1.10.LAIN_UMUM_DASAR']
BUNGA = {f: gg('L1.12.BUNGA_PCT', ix(f=f)) for f in FAS}
PLAFON = gg('L1.12.PLAFON', ix(f=RK)); KAS_MIN = gg('L1.12.KAS_MIN')
TPPN, PMASUK, TPPH = gg('L1.13.TARIF_PPN'), gg('L1.13.PORSI_PPN_MASUKAN'), gg('L1.13.TARIF_PPH')
RUGI_FISKAL = gg('L1.13.RUGI_FISKAL_AWAL')

O = dict(kas=sa('L1.15.KAS'), piutang={c: sa('L1.14.PIUTANG', ix(c=c)) for c in C}, ckpn={c: sa('L1.14.CKPN_SALDO', ix(c=c)) for c in C},
         bahan={m: sa('L2.E3.SALDO_BAHAN', ix(m=m)) for m in M}, wip={p: sa('L2.E3.SALDO_WIP', ix(p=p)) for p in P},
         fg={p: sa('L2.E3.SALDO_JADI', ix(p=p)) for p in P}, ikv={b: sa('L2.E3.SALDO_IKUTAN', ix(b=b)) for b in B},
         pinjaman={f: sa('L1.12.PINJAMAN', ix(f=f)) for f in FAS}, prepaid=PRE0, akrual=sa('L1.12.AKRUAL'),
         provisi=sa('L1.12.PROVISI'), utang_bahan=sa('L1.14.UTANG_BAHAN'), utang_lain=sa('L1.14.UTANG_LAIN'),
         gaji={k: sa('L1.9.UTANG_GAJI', ix(k=k)) for k in K}, bpjs={k: sa('L1.9.UTANG_BPJS', ix(k=k)) for k in K},
         thr={k: sa('L1.9.UTANG_THR', ix(k=k)) for k in K}, bonus={k: sa('L1.9.UTANG_BONUS', ix(k=k)) for k in K},
         imbalan=sa('L1.9.LIAB_IMBALAN'), ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'), dt=sa('L1.13.PAJAK_TANGGUHAN_SALDO'),
         modal=sa('L1.13.MODAL'), saldo_laba=sa('L1.13.SALDO_LABA'), oci=sa('L1.13.AKUM_OCI'),
         um_pel={c: sa('L1.14.UM_PELANGGAN', ix(c=c)) for c in C}, um_pem=sa('L1.14.UM_PEMASOK'))

def bs_open():
    piut = sum(O['piutang'].values()); ck = sum(O['ckpn'].values())
    pers = sum(O['bahan'].values()) + sum(O['wip'].values()) + sum(O['fg'].values()) + sum(O['ikv'].values())
    mka = piut - ck + pers + O['prepaid'] + O['um_pem']
    mkl = (O['utang_bahan'] + O['utang_lain'] + sum(O['um_pel'].values()) + O['akrual'] + sum(O['thr'].values()) + sum(O['gaji'].values())
           + sum(O['bpjs'].values()) + sum(O['bonus'].values()) + O['imbalan'] + O['pph'] + O['ppn'] + O['provisi'])
    fa = sum(AS[a]['h0'] - AS[a]['ak0'] + AS[a]['adp0'] for a in A)
    aset = O['kas'] + mka + fa + sa('L1.12.ROU', ix(l=SEWA)) + O['dt']
    liab = mkl + sum(O['pinjaman'].values()) + sa('L1.12.LIAB_SEWA', ix(l=SEWA))
    return dict(mka=mka, mkl=mkl, aset=aset, liab=liab, pers=pers, fa=fa, ek=O['modal'] + O['saldo_laba'] + O['oci'])
OPEN = bs_open()

# ------------------------------------------------------------------ penjualan, beban, pajak, kas
R = {}
st = dict(kas=O['kas'], piut=dict(O['piutang']), ckpn=dict(O['ckpn']), akr=O['akrual'], ub=O['utang_bahan'], ul=O['utang_lain'],
          imb=O['imbalan'], ppn=O['ppn'], pph=O['pph'], ki=O['pinjaman'][KI], rk=O['pinjaman'][RK], modal=O['modal'],
          ug=dict(O['gaji']), ubp=dict(O['bpjs']), lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0), sl=O['saldo_laba'],
          oci=O['oci'], prov=O['provisi'], dt=O['dt'])
prev = dict(mka=OPEN['mka'], mkl=OPEN['mkl'])

for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]
    rev = {}
    for p in P:
        for c in C:
            v = VOL[(p, c)][i]; h = HARGA[(p, c)] * SKH[t]; kot = v * h
            pot = kot * DISKON[(p, c)]; kl = kot * KLAIM[(p, c)]; ret = RETUR[(p, c)] * (kot - pot)
            rev[(p, c)] = dict(v=v, h=h, kot=kot, pot=pot, kl=kl, ret=ret, neto=kot - pot - kl - ret)
    neto_c = {c: sum(rev[(p, c)]['neto'] for p in P) for c in C}
    pd_ik = sum(IK[t][b]['pdpt'] for b in B)
    pend = sum(neto_c.values()) + pd_ik
    hpp_p = sum(CO[t][p]['hpp'] for p in P); afk = sum(CO[t][p]['afk'] for p in P); idle = CO[t]['_']['idle']
    hpp_ik = sum(IK[t][b]['hpp'] for b in B)
    hpp = hpp_p + idle + afk + hpp_ik
    vol_c = {c: sum(VOL[(p, c)][i] for p in P) for c in C}
    kirim = sum(vol_c[c] * KIRIM[c] for c in C)
    komisi = sum(neto_c[c] * KOMISI[c] for c in C)
    promosi = gg('L1.8.PROMOSI_DASAR', '', t) * I
    listing = sum(gg('L1.8.LISTING', ix(c=c), t) for c in C)
    olah_ik = sum(IK[t][b]['olah'] for b in B)
    piut = {c: neto_c[c] * (1 + PKENA[c] * TPPN) * DSO[c] / D for c in C}
    ckpn = {c: piut[c] * CKPN_PCT[c] for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == 'JUAL') + (LS[t]['peny'] if SEWA_TUJ == 'JUAL' else 0)
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + olah_ik
    ga = {k_: gg(k_, ix(d=DEPT), t) * I for k_ in GA_IDS}
    ga_tot = sum(ga.values())
    peny_umum = sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == 'UMUM') + (LS[t]['peny'] if SEWA_TUJ == 'UMUM' else 0)
    imbal = gg('L1.9.IMBALAN_KERJA', '', t)
    bersama = gg('L1.18.BIAYA_BERSAMA', '', t) * gg('L1.18.PORSI_ENTITAS', '', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + imbal + PP[t]['amort'] + bersama
    laba_lepas = sum(FA[t][a]['laba'] for a in A)
    lain_in = gg('L1.15.LAIN_LAIN', '', t)
    prov_beban = gg('L1.12.PROVISI_BEBAN', '', t)
    lain = laba_lepas + lain_in - prov_beban
    ebit = pend - hpp - bj - bu + lain
    peny_tot = sum(FA[t][a]['peny'] for a in A) + LS[t]['peny']
    bunga_ki = st['ki'] * BUNGA[KI] / 12
    bunga_rk = st['rk'] * BUNGA[RK] / 12
    pdpt_bunga = gg('L1.15.PDPT_BUNGA', '', t)
    keu = bunga_ki + bunga_rk + LS[t]['bunga'] - pdpt_bunga
    lsp = ebit - keu
    koreksi = gg('L1.13.KOREKSI', '', t)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += koreksi
    pkp = st['lsp_ytd'] + st['kor_ytd'] - RUGI_FISKAL
    pph_ytd = max(F(0), pkp) * TPPH
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    dt = gg('L1.13.PAJAK_TANGGUHAN_SALDO', '', t)
    dt_beban = st['dt'] - dt
    lb = lsp - pph - dt_beban
    ukur = gg('L1.9.UKUR_ULANG', '', t)
    oci = -ukur
    # PPN
    ppn_k = sum(neto_c[c] * PKENA[c] for c in C) * TPPN + pd_ik * TPPN
    beli_b = sum(BH[t][m]['beli_rp'] for m in M)
    pool_tunai = sum(CO[t]['_']['pool'][gp] for gp in POOL_DASAR) + CO[t]['_']['gerak_tot']
    energi = sum(CO[t][p]['en']['tot'] for p in P)
    dasar_lain = ga_tot + pool_tunai + energi + kirim + promosi + listing + olah_ik
    capex = sum(FA[t][a]['capex'] for a in A)
    ppn_m = (beli_b + dasar_lain + capex) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph25 = gg('L1.13.PPH25', '', t); pph29 = gg('L1.13.BAYAR_PPH29', '', t)
    pph_akhir = st['pph'] + pph - pph25 - pph29
    # modal kerja
    ub = beli_b * (1 + TPPN * PMASUK) * DPO_B / D
    ul = dasar_lain * (1 + TPPN * PMASUK) * DPO_L / D
    akr = (ga_tot + pool_tunai + energi) * HAKR / D
    pesangon = gg('L1.9.BAYAR_PESANGON', '', t)
    imb = st['imb'] + imbal - pesangon + ukur
    prov = st['prov'] + prov_beban - gg('L1.12.PROVISI_PAKAI', '', t)
    um_pel = sum(gg('L1.14.UM_PELANGGAN', ix(c=c), t) for c in C); um_pem = gg('L1.14.UM_PEMASOK', '', t)
    pers_b = sum(BH[t][m]['ev'] for m in M); pers_w = sum(CO[t][p]['wip1'] for p in P); pers_j = sum(CO[t][p]['fg1'] for p in P)
    pers_i = sum(IK[t][b]['ev'] for b in B)
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    mka = sum(piut.values()) - sum(ckpn.values()) + pers_b + pers_w + pers_j + pers_i + PP[t]['akhir'] + um_pem
    mkl = ub + ul + um_pel + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + prov
    # arus kas (K-103)
    op = lb + peny_tot + dt_beban - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl']) - ukur
    hasil = sum(FA[t][a]['hasil'] for a in A)
    inv = hasil - capex
    cair = gg('L1.12.CAIR', ix(f=KI), t); angs = gg('L1.12.ANGSURAN', ix(f=KI), t)
    setor_modal = gg('L1.13.SETOR_MODAL', '', t); div = gg('L1.13.DIVIDEN', '', t)
    fin0 = cair - angs - LS[t]['pokok'] + setor_modal - div
    kas_pre = st['kas'] + op + inv + fin0
    if kas_pre < KAS_MIN:
        rv = min(KAS_MIN - kas_pre, PLAFON - st['rk'])
    else:
        rv = -min(kas_pre - KAS_MIN, st['rk'])
    fin = fin0 + rv
    kas = kas_pre + rv
    # kas metode langsung (pemeriksaan)
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['upah_hb'] - (SD[t][k]['ug'] - st['ug'][k]) +
                  SD[t][k]['bpjs'] - (SD[t][k]['ub'] - st['ubp'][k]) + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    masuk = (sum(neto_c[c] * (1 + PKENA[c] * TPPN) for c in C) - (sum(piut.values()) - sum(st['piut'].values()))
             + pd_ik * (1 + TPPN) + hasil + pdpt_bunga + lain_in + max(F(0), rv) + cair + setor_modal)
    keluar = (beli_b * (1 + TPPN * PMASUK) - (ub - st['ub']) + dasar_lain * (1 + TPPN * PMASUK) - (ul - st['ul']) - (akr - st['akr'])
              + komisi + sdm_kas + pesangon + PP[t]['bayar'] + capex * (1 + TPPN * PMASUK) + LS[t]['bayar'] + bersama
              + bunga_ki + bunga_rk + angs + setor + pph25 + pph29 + div + max(F(0), -rv))
    kas_langsung = st['kas'] + masuk - keluar
    # neraca
    fa_h = sum(FA[t][a]['h'] for a in A); fa_ak = sum(FA[t][a]['ak'] for a in A); adp = sum(FA[t][a]['adp'] for a in A)
    ki = st['ki'] + cair - angs; rk = st['rk'] + rv
    sl = st['sl'] + lb - div
    akum_oci = st['oci'] + oci
    modal = st['modal'] + setor_modal
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + dt
    liab = mkl + ki + rk + LS[t]['liab']
    ek = modal + sl + akum_oci
    R[t] = dict(rev=rev, neto_c=neto_c, pd_ik=pd_ik, pend=pend, hpp_p=hpp_p, idle=idle, afk=afk, hpp_ik=hpp_ik, hpp=hpp,
                vol_c=vol_c, kirim=kirim, komisi=komisi, promosi=promosi, listing=listing, olah_ik=olah_ik, piut=piut,
                ckpn=ckpn, ckpn0=sum(st['ckpn'].values()), piut0=sum(st['piut'].values()), bck=bck, peny_jual=peny_jual,
                bj=bj, ga=ga, ga_tot=ga_tot, peny_umum=peny_umum, imbal=imbal, bersama=bersama, bu=bu, laba_lepas=laba_lepas,
                lain_in=lain_in, prov_beban=prov_beban, lain=lain, ebit=ebit,
                peny_tot=peny_tot, ebitda=ebit + peny_tot, bunga_ki=bunga_ki, bunga_rk=bunga_rk, pdpt_bunga=pdpt_bunga, keu=keu,
                lsp=lsp, koreksi=koreksi, pkp=pkp, pph_ytd=pph_ytd, pph=pph, dt=dt, dt_beban=dt_beban, lb=lb, ukur=ukur, oci=oci,
                ppn_k=ppn_k, beli_b=beli_b, pool_tunai=pool_tunai, energi=energi,
                dasar_lain=dasar_lain, capex=capex, ppn_m=ppn_m, setor=setor, ppn_awal=st['ppn'], ppn_akhir=ppn_akhir,
                pph25=pph25, pph29=pph29, pph_awal=st['pph'], pph_akhir=pph_akhir, ub=ub, ul=ul, akr=akr, pesangon=pesangon, imb=imb,
                prov=prov, um_pel=um_pel, um_pem=um_pem, pers_b=pers_b, pers_w=pers_w,
                pers_j=pers_j, pers_i=pers_i, thr=thr, bon=bon, ug=ug, ubp=ubp, mka=mka, mkl=mkl, mka0=prev['mka'],
                mkl0=prev['mkl'], op=op, hasil=hasil, inv=inv, cair=cair, angs=angs, setor_modal=setor_modal, div=div,
                fin0=fin0, kas_pre=kas_pre, rv=rv, fin=fin, kas0=st['kas'],
                kas=kas, kas_langsung=kas_langsung, masuk=masuk, keluar=keluar, fa_h=fa_h, fa_ak=fa_ak, adp=adp, ki=ki,
                rk=rk, sl=sl, sl0=st['sl'], akum_oci=akum_oci, modal=modal, aset=aset, liab=liab, ek=ek, rou=LS[t]['rou'],
                liab_sewa=LS[t]['liab'], prepaid=PP[t]['akhir'], ki0=st['ki'], rk0=st['rk'], sdm_kas=sdm_kas, imb0=st['imb'])
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, ki=ki, rk=rk, sl=sl,
              ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K}, oci=akum_oci, prov=prov, dt=dt, modal=modal)
    prev = dict(mka=mka, mkl=mkl)

# ------------------------------------------------------------------ pemeriksaan sendiri
# Revisi 11: biaya konversi yang diserap ke produk (K-34; bagian O, akun BIAYA_DISERAP), arus sebulan tanpa tanda
DISERAP = {}
for t in T:
    d = dict(upah=sum(CO[t][p]['upah'] for p in P), energi=sum(CO[t][p]['en']['tot'] for p in P), ovh_alok=sum(CO[t][p]['ovh_alok'] for p in P),
             ovh_gerak=sum(CO[t][p]['ovh_gerak'] for p in P))
    d['tot'] = sum(d.values())
    DISERAP[t] = d

def periksa():
    out = []
    out.append(('awal', 'tb_awal jumlah', sum(TB0.values())))
    out.append(('awal', 'aset - liab - ekuitas pembuka', OPEN['aset'] - OPEN['liab'] - OPEN['ek']))
    for t in T:
        x = R[t]
        out.append((t, 'aset - liab - ekuitas', x['aset'] - x['liab'] - x['ek']))
        out.append((t, 'kas tidak langsung - kas langsung', x['kas'] - x['kas_langsung']))
        out.append((t, 'kas awal + arus kas bersih - kas akhir', x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']))
        for p in P:
            r_ = PR[t][p]
            out.append((t, f'keluar tahap terakhir - produksi {p}', r_['uout'][S[-1]] - r_['prod']))
            out.append((t, f'mutasi kg barang jadi {p}', r_['awal'] + r_['prod'] - r_['jual'] - r_['hapus'] - r_['akhir']))
            for s in S:
                ik = sum(r_['ik'][b] for b in B if TAHAP_IK[b] == s)
                out.append((t, f'neraca massa {p}/{s}', r_['uin'][s] - r_['uout'][s] - ik - r_['susut'][s]))
                out.append((t, f'susut negatif {p}/{s}', min(F(0), r_['susut'][s])))
        out.append((t, 'kredit ikutan - nilai masuk persediaan ikutan', sum(KREDIT[t].values()) - sum(IK[t][b]['masuk'] for b in B)))
        for b in B:
            k = IK[t][b]
            out.append((t, f'mutasi ikutan {b} Rp', k['sv'] + k['masuk'] - k['hpp'] - k['ev']))
            out.append((t, f'saldo ikutan {b} = kg x rata-rata', k['ev'] - k['eu'] * k['avg']))
        for m in M:
            h = BH[t][m]
            out.append((t, f'saldo bahan {m} = kg x rata-rata', h['ev'] - h['eq'] * h['avg']))
        for p in P:
            c = CO[t][p]
            out.append((t, f'saldo jadi {p} = kg x biaya per kg', c['fg1'] - PR[t][p]['akhir'] * c['cpp']))
        c_ = CO[t]['_']
        out.append((t, 'pool dasar - (alokasi + menganggur)', sum(c_['pool'].values()) - sum(CO[t][p]['ovh_alok'] for p in P) - c_['idle']))
        out.append((t, 'gerak - alokasi gerak', c_['gerak_tot'] - sum(CO[t][p]['ovh_gerak'] for p in P)))
        out.append((t, 'SDM langsung - upah produk', SD[t]['LANGSUNG']['tot'] - sum(CO[t][p]['upah'] for p in P)))
        x = R[t]
        out.append((t, 'saldo laba', x['sl0'] + x['lb'] - x['div'] - x['sl']))
    # revisi 11: kontrol akun BIAYA_DISERAP dari arah kedua, dan hubungannya dengan beban pokok serta persediaan (bagian O)
    kum = F(0)
    for t in T:
        c_ = CO[t]['_']; x = R[t]
        out.append((t, 'biaya diserap - (SDM langsung + energi + sepuluh pool - menganggur)', DISERAP[t]['tot']
                    - (SD[t]['LANGSUNG']['tot'] * PORSI_BERSAMA + x['energi'] + sum(c_['pool'].values()) + c_['gerak_tot'] - c_['idle'])))
        kum += x['hpp_p'] + x['afk'] + x['hpp_ik'] - sum(CO[t][p]['bahan'] for p in P) - DISERAP[t]['tot']
        naik = (x['pers_w'] + x['pers_j'] + x['pers_i']) - sum(TB0.get(a_, F(0)) for a_ in ('PERS_WIP', 'PERS_JADI', 'PERS_IKUTAN'))
        out.append((t, 'HPP + AFKIR + HPP_IKUTAN - (bahan + biaya diserap - kenaikan WIP, jadi, ikutan)', kum + naik))
    return out

if __name__ == '__main__':
    for t in T:
        x = R[t]; cap = CAP[t]
        print('==', t)
        print(' prod', {p: round(float(PR[t][p]['prod'])) for p in P})
        print(' util', {s: round(float(cap['util'][s]), 4) for s in S}, 'fs', round(float(cap['fs']), 4), 'shift', cap['shift'],
              'kurang', {s: round(float(v), 2) for s, v in cap['kurang'].items()})
        print(' cpp', {p: round(float(CO[t][p]['cpp'])) for p in P})
        for b in B:
            k = IK[t][b]
            print('  ', b, 'bentuk', round(float(k['bentuk'])), 'jual', round(float(k['ju'])), 'avg', round(float(k['avg']), 2), 'akhir', round(float(k['eu'])))
        for m in M:
            h = BH[t][m]
            print('  ', m, 'pakai', round(float(h['use'])), 'beli', round(float(h['beli'])), 'avg', round(float(h['avg']), 2), 'akhir', round(float(h['eq'])))
        print(' pend', rnd(x['pend']), 'hpp', rnd(x['hpp']), 'idle', rnd(x['idle']), 'bj', rnd(x['bj']), 'bu', rnd(x['bu']),
              'ebit', rnd(x['ebit']), 'lb', rnd(x['lb']))
        print(' kas', rnd(x['kas']), 'op', rnd(x['op']), 'rv', rnd(x['rv']), 'rk', rnd(x['rk']), 'ppn', rnd(x['ppn_akhir']), 'pph', rnd(x['pph_akhir']))
    bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
    print('periksa:', len(periksa()), 'butir; tidak nol =', bad)
    unused = sorted(set(ISI) - USED)
    print('id isian tidak dirujuk hitungan:', unused)
