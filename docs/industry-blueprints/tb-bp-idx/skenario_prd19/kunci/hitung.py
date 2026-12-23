# Hitung tangan KUNCI PRD-19 (penyusun kunci), langsung dari KEBIJAKAN.md PRD-19 dan masukan/ yang sudah ditetapkan.
# Tidak membaca registry, mesin, paket/, tertutup/, atau keluaran mesin. Presisi penuh (Fraction); pembulatan hanya saat menulis.
# Lapis umum disesuaikan dari pola skenario_prd01/hitung.py (dibaca ulang per butir K-nn PRD-19, terutama yang bertanda †);
# bagian B-E (penjualan bauran mutu, rute produk, rendemen, afal, bahan, energi, shift, pool) ditulis baru.
import csv, math
from fractions import Fraction as F

OUT = '/home/claude/backtest/PRD-19'
MAS = OUT + '/masukan'

def rd(path): return list(csv.DictReader(open(path, encoding='utf-8')))

# ------------------------------------------------------------------ baca masukan (apa adanya)
PER = rd(MAS + '/periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ANG = rd(MAS + '/anggota.csv')
def members(d): return [r['anggota'] for r in ANG if r['dimensi'] == d]
ATTR = {(r['dimensi'], r['anggota']): dict(kv.split('=', 1) for kv in r['atribut'].split(';') if kv) for r in ANG}
P, C, S, M, B, G = members('p'), members('c'), members('s'), members('m'), members('b'), members('g')
K, A, FAS = members('k'), members('a'), members('f')
DEPT = members('d')[0]
SEWA = members('l')[0]

ISI = {}
for r in rd(MAS + '/isian.csv'):
    idx = tuple(sorted(kv.split('=', 1)[0] + '=' + kv.split('=', 1)[1] for kv in r['indeks'].split('|'))) if r['indeks'] else ()
    ISI[(r['id'], idx, r['periode'])] = r['nilai']
USED = set()
def raw(id_, t='*', **ix):
    idx = tuple(sorted(f'{k}={v}' for k, v in ix.items()))
    for per in (t, '*'):
        if (id_, idx, per) in ISI:
            USED.add((id_, idx, per)); return ISI[(id_, idx, per)]
    return None
def v(id_, t='*', **ix):
    x = raw(id_, t, **ix)
    return F(x) if x not in (None, '') else F(0)
def txt(id_, t='*', **ix):
    x = raw(id_, t, **ix); return x if x is not None else ''

SA = {}
for r in rd(MAS + '/saldo_awal.csv'):
    SA[(r['id'], r['indeks'])] = F(r['nilai'])
def sa(id_, **ix):
    idx = '|'.join(f'{k}={v_}' for k, v_ in ix.items())
    return SA.get((id_, idx), F(0))
TB0 = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}

# ------------------------------------------------------------------ util
def ti(t): return T.index(t)
def nxt_t(i): return T[i + 1] if i < len(T) - 1 else T[i]   # K-03
def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())
def fmt(x, d=2):
    s = f"{float(F(x)):,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def mi(ym):
    y, m = ym.split('-'); return int(y) * 12 + int(m) - 1

# ------------------------------------------------------------------ K-05, K-07, K-08
LIBUR = {t: v('L1.1.HARI_LIBUR', t) for t in T}
HK = {t: DAYS[t] - LIBUR[t] for t in T}
IINF, IUPAH = {}, {}
a_, b_ = F(1), F(1)
for t in T:
    a_ *= 1 + v('L1.1.INFLASI', t); b_ *= 1 + v('L1.1.NAIK_UPAH', t); IINF[t] = a_; IUPAH[t] = b_
SK = {k: {t: 1 + v('L1.17.SKEN_' + k, t) for t in T} for k in ('VOL', 'HARGA', 'BAHAN', 'ENERGI', 'UPAH')}  # semua kosong -> 1

# ------------------------------------------------------------------ B. penjualan (K-10..K-16)
def hdaftar(p, c):   # K-10, harga daftar tanpa skenario (pos rinci L3.PRD19.HARGA_DAFTAR)
    hd = v('L3.PRD19.HARGA_DASAR', p=p, c=c)
    return hd * (1 - (1 - v('L3.PRD19.PORSI_GRADE_A', p=p)) * v('L3.PRD19.DISKON_GRADE_B', p=p))
HDAFTAR = {(p, c): hdaftar(p, c) for p in P for c in C}
VOL = {(p, c): [v('L2.E3.VOL_JUAL', t, p=p, c=c) * SK['VOL'][t] for t in T] for p in P for c in C}

# ------------------------------------------------------------------ C. rute, rendemen, kapasitas
LEWAT = {(p, s): txt('L2.E3.TIDAK_LEWAT', p=p, s=s).upper() != 'YA' for p in P for s in S}
S_PULP, S_MESIN, S_REW, S_CONV = S
def rend_stock(p): return (1 - v('L3.PRD19.KADAR_AIR', p=p)) * (1 - v('L3.PRD19.SAMPAH_PCT', p=p))
def kap_mesin(p): return v('L3.PRD19.KECEPATAN', p=p) * v('L3.PRD19.LEBAR', p=p) * v('L3.PRD19.GSM', p=p) * v('L3.PRD19.FAKTOR_KAP', p=p)
def jam_mesin_kertas(p):
    k = kap_mesin(p); return 1 / k if k != 0 else F(0)
REND_STOCK = {p: rend_stock(p) for p in P}
JMK = {p: jam_mesin_kertas(p) for p in P}
REND_IN = {}
for p in P:
    REND_IN[(p, S_PULP)] = REND_STOCK[p]
    REND_IN[(p, S_MESIN)] = v('L3.PRD19.REND_MESIN', p=p)
    REND_IN[(p, S_REW)] = v('L3.PRD19.REND_REWIND', p=p)
    REND_IN[(p, S_CONV)] = v('L3.PRD19.REND_CONV', p=p)
def rend(p, s):     # K-17/K-21: tahap tidak dilalui = 1; tahap dilalui yang tidak diisi = 1
    if not LEWAT[(p, s)]: return F(1)
    r = REND_IN[(p, s)]
    return r if r != 0 else F(1)
REND = {(p, s): rend(p, s) for p in P for s in S}
JM = {}
for p in P:
    JM[(p, S_PULP)] = v('L3.PRD19.JAM_PULP', p=p)
    JM[(p, S_MESIN)] = JMK[p]
    JM[(p, S_REW)] = v('L3.PRD19.JAM_REWIND', p=p)
    JM[(p, S_CONV)] = v('L3.PRD19.JAM_CONV', p=p)
JO = {(p, s): v('L3.PRD19.JAM_ORANG_TAHAP', p=p, s=s) for p in P for s in S}
HENTI = {S_PULP: v('L3.PRD19.HENTI_PULP'), S_MESIN: v('L3.PRD19.HENTI_MESIN'), S_REW: v('L3.PRD19.HENTI_REWIND'),
         S_CONV: v('L3.PRD19.HENTI_CONV')}
LINI = {s: v('L2.E3.LINI', s=s) for s in S}
SHIFT = {s: v('L2.E3.SHIFT', s=s) for s in S}
JAMSHIFT = {s: v('L2.E3.JAM_SHIFT', s=s) for s in S}
SHIFT_CAD = {s: v('L2.E3.SHIFT_CADANGAN', s=s) for s in S}
BIAYA_SHIFT_DASAR = {s: v('L2.E3.BIAYA_SHIFT_DASAR', s=s) for s in S}
BASIS = {s: txt('L2.E3.BASIS_UPAH', s=s) or ATTR[('s', s)].get('L2.E3.BASIS_UPAH', '') for s in S}
KAPN = v('L3.PRD19.KAP_NORMAL_L3')
TARIF_JAM = v('L1.9.TARIF_JAM_HARIAN')
TRIM = {(p, S_REW): v('L3.PRD19.TRIM_REWIND', p=p) for p in P}
TRIM.update({(p, S_CONV): v('L3.PRD19.TRIM_CONV', p=p) for p in P})
BIK = B[0]
DIOJ = {p: v('L3.PRD19.HARI_STOK_JADI', p=p) for p in P}
HAPUS_PCT = {p: v('L3.PRD19.SUSUT_OPNAME', p=p) for p in P}

# ------------------------------------------------------------------ rencana barang jadi (K-23) + alur massa (K-21) + afal (K-23a)
jual = {p: [sum(VOL[(p, c)][i] for c in C) for i in range(len(T))] for p in P}
PR = {t: {} for t in T}
for p in P:
    awal = sa('L2.E3.STOK_JADI_UNIT', p=p)
    for i, t in enumerate(T):
        nxt = jual[p][i + 1] if i < len(T) - 1 else jual[p][i]
        target = nxt * DIOJ[p] / DAYS[t]
        hapus = awal * HAPUS_PCT[p]
        prod = max(F(0), jual[p][i] + target + hapus - awal)
        akhir = awal + prod - jual[p][i] - hapus
        chain, uin, uout = {}, {}, {}
        for j, s in enumerate(S):
            hil = F(1)
            for s2 in S[j:]: hil *= REND[(p, s2)]
            chain[s] = prod / hil
            uin[s] = chain[s] if LEWAT[(p, s)] else F(0)
            uout[s] = uin[s] * REND[(p, s)] if LEWAT[(p, s)] else F(0)
        inprod = chain[S[0]]
        afal = {s: uin[s] * TRIM.get((p, s), F(0)) for s in S}
        susut = {s: uin[s] - uout[s] - afal[s] for s in S}
        PR[t][p] = dict(awal=awal, jual=jual[p][i], target=target, hapus=hapus, prod=prod, akhir=akhir, nxt=nxt,
                        chain=chain, uin=uin, uout=uout, inprod=inprod, afal=afal, afal_tot=sum(afal.values()), susut=susut)
        awal = akhir

# ------------------------------------------------------------------ jam, utilisasi, shift tambahan (K-20, K-22, K-22a, K-31)
CAP = {t: {} for t in T}
for t in T:
    hk = HK[t]
    jps = {s: hk * JAMSHIFT[s] * LINI[s] * (1 - HENTI[s]) for s in S}
    avail = {s: SHIFT[s] * jps[s] for s in S}
    jm_s = {s: sum(PR[t][p]['uin'][s] * JM[(p, s)] for p in P) for s in S}
    jo_s = {s: sum(PR[t][p]['uin'][s] * JO[(p, s)] for p in P) for s in S}
    util = {s: (jm_s[s] / avail[s]) if avail[s] != 0 else F(0) for s in S}
    umax = max(util.values())
    pen = max(S, key=lambda s: util[s])
    fs = min(F(1), umax / KAPN)
    kurang = {s: max(F(0), jm_s[s] - avail[s]) for s in S}
    shift_buka = {s: (min(int(SHIFT_CAD[s]), math.ceil(kurang[s] / jps[s])) if SHIFT_CAD[s] and jps[s] else 0) for s in S}
    biaya_shift = {s: shift_buka[s] * BIAYA_SHIFT_DASAR[s] * IUPAH[t] * SK['UPAH'][t] for s in S}
    efektif = {s: avail[s] + shift_buka[s] * jps[s] for s in S}
    jm_p = {p: sum(PR[t][p]['uin'][s] * JM[(p, s)] for s in S) for p in P}
    jo_p = {p: sum(PR[t][p]['uin'][s] * JO[(p, s)] for s in S) for p in P}
    CAP[t] = dict(hk=hk, jps=jps, avail=avail, jm_s=jm_s, jo_s=jo_s, util=util, umax=umax, pen=pen, fs=fs, kurang=kurang,
                  shift=shift_buka, biaya_shift=biaya_shift, efektif=efektif, jm_p=jm_p, jo_p=jo_p,
                  jm_tot=sum(jm_p.values()), jo_tot=sum(jo_p.values()))

# ------------------------------------------------------------------ afal: persediaan dan penjualan (K-23a, K-23b, K-15)
OLAH = v('L3.PRD19.BIAYA_OLAH_IKUTAN', b=BIK)
DIO_IK = v('L2.E3.DIO_IKUTAN', b=BIK)
IK = {}
su, sv = sa('L2.E3.STOK_IKUTAN_UNIT', b=BIK), sa('L2.E3.SALDO_IKUTAN', b=BIK)
for i, t in enumerate(T):
    harga = v('L3.PRD19.HARGA_IKUTAN_L3', t, b=BIK) * SK['HARGA'][t]
    nrv = harga * (1 - OLAH)
    per_p = {p: PR[t][p]['afal_tot'] for p in P}
    bentuk = sum(per_p.values())
    bentuk_n = sum(PR[nxt_t(i)][p]['afal_tot'] for p in P)
    masuk = bentuk * nrv
    target = bentuk_n * DIO_IK / DAYS[t]
    ju = max(F(0), su + bentuk - target)
    avg = (sv + masuk) / (su + bentuk) if su + bentuk != 0 else F(0)
    hpp = ju * avg
    pdpt = ju * harga
    olah = pdpt * OLAH
    IK[t] = dict(su=su, sv=sv, harga=harga, nrv=nrv, per_p=per_p, bentuk=bentuk, bentuk_n=bentuk_n, masuk=masuk, target=target,
                 ju=ju, avg=avg, hpp=hpp, pdpt=pdpt, olah=olah, eu=su + bentuk - ju, ev=sv + masuk - hpp)
    su, sv = IK[t]['eu'], IK[t]['ev']
KREDIT = {t: {p: PR[t][p]['afal_tot'] * IK[t]['nrv'] for p in P} for t in T}

# ------------------------------------------------------------------ D. bahan (K-24..K-27)
M_OCC, M_PULP, M_KIMIA, M_BBM, M_ROLL, M_LEM = M
def resep_kertas(p):
    kgu = v('L3.PRD19.KG_PER_UNIT')
    if kgu == 0: return F(0)
    kgpcs = v('L3.PRD19.M2_PCS', p=p) * v('L3.PRD19.GSM_LAPIS', p=p) * v('L3.PRD19.TAKE_UP', p=p) / 1000
    return kgpcs * v('L3.PRD19.PCS_PER_UNIT', p=p) / kgu
def bbm_ton(p):
    pemb = v('L3.PRD19.RASIO_UAP') * (1 - v('L3.PRD19.SUSUT_UAP'))
    return v('L3.PRD19.UAP_TON', p=p) / pemb if pemb != 0 else F(0)
RESEP_KERTAS = {p: resep_kertas(p) for p in P}
BBM_TON = {p: bbm_ton(p) for p in P}
BROKE = {p: v('L3.PRD19.BROKE_PCT', p=p) for p in P}
RESEP_MASUK = {(p, m): F(0) for p in P for m in M}
RESEP_KELUAR = {(p, m): F(0) for p in P for m in M}
for p in P:
    RESEP_MASUK[(p, M_OCC)] = v('L3.PRD19.RESEP_OCC', p=p)
    RESEP_MASUK[(p, M_ROLL)] = RESEP_KERTAS[p]
    RESEP_KELUAR[(p, M_PULP)] = v('L3.PRD19.PULP_TON', p=p)
    RESEP_KELUAR[(p, M_KIMIA)] = v('L3.PRD19.KIMIA_TON', p=p)
    RESEP_KELUAR[(p, M_BBM)] = BBM_TON[p]
    RESEP_KELUAR[(p, M_LEM)] = v('L3.PRD19.LEM_TON', p=p)
HL_ID = {M_OCC: 'L3.PRD19.HARGA_OCC', M_PULP: 'L3.PRD19.HARGA_PULP', M_KIMIA: 'L3.PRD19.HARGA_KIMIA', M_BBM: 'L3.PRD19.HARGA_BBM',
         M_ROLL: 'L3.PRD19.HARGA_ROLL', M_LEM: 'L3.PRD19.HARGA_LEM'}
LOT = {m: v('L3.PRD19.POTONGAN_LOT', m=m) for m in M}
def harga_bahan(m, t):
    if 1 - LOT[m] == 0: return F(0)
    return v(HL_ID[m], t) / (1 - LOT[m]) * SK['BAHAN'][t]
def pakai_qty(t, p, m):
    r = PR[t][p]
    return r['inprod'] * RESEP_MASUK[(p, m)] * (1 - BROKE[p]) + r['prod'] * RESEP_KELUAR[(p, m)]
USE = {t: {(p, m): pakai_qty(t, p, m) for p in P for m in M} for t in T}
BH = {t: {} for t in T}
for m in M:
    sq, sv = sa('L2.E3.STOK_UNIT', m=m), sa('L2.E3.SALDO_BAHAN', m=m)
    for i, t in enumerate(T):
        use = sum(USE[t][(p, m)] for p in P)
        use_n = sum(USE[nxt_t(i)][(p, m)] for p in P)
        dio = v('L3.PRD19.HARI_STOK_BAHAN', t, m=m)
        target = use_n * dio / DAYS[t]
        beli = max(F(0), use + target - sq)
        h = harga_bahan(m, t)
        beli_rp = beli * h
        avg = (sv + beli_rp) / (sq + beli) if sq + beli != 0 else F(0)
        use_rp = use * avg
        BH[t][m] = dict(sq=sq, sv=sv, use=use, use_n=use_n, dio=dio, target=target, beli=beli, h=h, beli_rp=beli_rp,
                        avg=avg, use_rp=use_rp, eq=sq + beli - use, ev=sv + beli_rp - use_rp)
        sq, sv = BH[t][m]['eq'], BH[t][m]['ev']

# energi (K-28)
EN_UNIT = {}
for p in P:
    EN_UNIT[(p, S_PULP)] = v('L3.PRD19.LISTRIK_PULP', p=p)
    EN_UNIT[(p, S_MESIN)] = v('L3.PRD19.LISTRIK_MESIN', p=p)
    EN_UNIT[(p, S_REW)] = v('L3.PRD19.LISTRIK_REWIND', p=p)
    EN_UNIT[(p, S_CONV)] = v('L3.PRD19.LISTRIK_CONV', p=p)
HLISTRIK = v('L3.PRD19.HARGA_LISTRIK')

# ------------------------------------------------------------------ aset tetap, sewa, prepaid (K-60..K-65)
AS = {}
for x in A:
    AS[x] = dict(tuj=txt('L1.11.TUJUAN', a=x) or ATTR[('a', x)].get('L1.11.TUJUAN'), umur=v('L1.11.UMUR', a=x),
                 sisa=v('L1.11.NILAI_SISA', a=x), tgl=txt('L1.11.TGL', a=x) or None,
                 h0=sa('L1.11.HARGA', a=x), ak0=sa('L1.11.AKUM', a=x), adp0=sa('L1.11.ADP', a=x),
                 siap=txt('L1.11.BULAN_SIAP', a=x) or None, lepas=txt('L1.11.BULAN_LEPAS', a=x) or None)
FA = {t: {} for t in T}
for x in A:
    d0 = AS[x]
    harga, akum, adp = d0['h0'], d0['ak0'], d0['adp0']
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=v('L1.11.CAPEX', t, a=x), peny=F(0),
                 lepas_h=F(0), lepas_ak=F(0), hasil=v('L1.11.HASIL_JUAL', t, a=x), laba=F(0), pindah=F(0))
        adp += d['capex']
        if d0['siap'] == t:
            d['pindah'] = adp; harga += adp; adp = F(0)
        if d0['lepas'] == t:
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum)
            harga, akum = F(0), F(0)
        else:
            start = d0['tgl'] or d0['siap']
            if harga > 0 and start and mi(t) >= mi(start) and mi(t) < mi(start) + int(d0['umur']):
                d['peny'] = (harga - d0['sisa']) / d0['umur']
                akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=d0['tuj'])
        FA[t][x] = d
SEWA_TUJ = txt('L1.12.TUJUAN_SEWA', l=SEWA) or ATTR[('l', SEWA)].get('L1.12.TUJUAN_SEWA')
SEWA_MULAI = txt('L1.12.MULAI_SEWA', l=SEWA)
SEWA_MASA = int(v('L1.12.MASA_SEWA', l=SEWA))
SEWA_DISK = v('L1.12.DISKONTO', l=SEWA)
LS = {}
liab, rou = sa('L1.12.LIAB_SEWA', l=SEWA), sa('L1.12.ROU', l=SEWA)
r_ = SEWA_DISK / 12
for t in T:
    bayar_t = v('L1.12.BAYAR_SEWA', t, l=SEWA)
    d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0), pv=F(0))
    if mi(t) >= mi(SEWA_MULAI) and mi(t) < mi(SEWA_MULAI) + SEWA_MASA:
        pv = bayar_t * (1 - (1 + r_) ** (-SEWA_MASA)) / r_ * (1 + r_)
        d['pv'] = pv
        if t == SEWA_MULAI:
            d['tambah'] = pv; liab += pv; rou += pv
        else:
            d['bunga'] = liab * r_; liab += d['bunga']
        d['bayar'] = bayar_t; liab -= d['bayar']
        d['peny'] = pv / SEWA_MASA; rou -= d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
    LS[t] = d
PP = {}
PRE0 = sa('L1.12.PREPAID_SALDO')
MASA_MANFAAT = int(v('L1.12.MASA_MANFAAT'))
SISA_AWAL = v('L1.12.SISA_MASA_AWAL')
pre, sisa0 = PRE0, PRE0
PREPAID_BAYAR = {t: v('L1.12.PREPAID_BAYAR', t) for t in T}
for i, t in enumerate(T):
    cic0 = PRE0 / (SISA_AWAL if SISA_AWAL else MASA_MANFAAT)
    am0 = min(cic0, sisa0)
    sisa0 -= am0
    amort = am0
    for tb, val in PREPAID_BAYAR.items():
        if val and mi(t) >= mi(tb) and mi(t) < mi(tb) + MASA_MANFAAT:
            amort += val / MASA_MANFAAT
    bayar = PREPAID_BAYAR[t]
    PP[t] = dict(awal=pre, bayar=bayar, amort=amort, am0=am0, akhir=pre + bayar - amort)
    pre = PP[t]['akhir']

# ------------------------------------------------------------------ SDM (K-50..K-58)
HC = {k: v('L1.9.HC_DASAR', k=k) + v('L1.9.HC_KHUSUS', k=k) for k in K}
GP = {k: v('L1.9.GAJI_POKOK', k=k) for k in K}
TJ = {k: v('L1.9.TUNJANGAN', k=k) for k in K}
LEMBUR = {k: v('L1.9.LEMBUR_PCT', k=k) for k in K}
FTHR = {k: v('L1.9.FAKTOR_THR', k=k) for k in K}
FBON = {k: v('L1.9.FAKTOR_BONUS', k=k) for k in K}
BULAN_THR, BULAN_BONUS = int(v('L1.9.BULAN_THR')), int(v('L1.9.BULAN_BONUS'))
BPJS_PROG = ['KES', 'JHT', 'JKK', 'JKM', 'JP']
TARIF_BPJS = {g: v('L1.9.TARIF_' + g) for g in BPJS_PROG}
BATAS_BPJS = {g: v('L1.9.BATAS_' + g) for g in BPJS_PROG}   # nol = tanpa batas (K-04)
HBG, HBB, HAKR = v('L1.9.HARI_BAYAR_GAJI'), v('L1.9.HARI_BAYAR_BPJS'), v('L1.12.HARI_AKRUAL')
SD = {t: {} for t in T}
thr_b = {k: sa('L1.9.UTANG_THR', k=k) for k in K}; bon_b = {k: sa('L1.9.UTANG_BONUS', k=k) for k in K}
for i, t in enumerate(T):
    nmon = int(t[-2:])
    for k in K:
        dasar = (GP[k] + TJ[k]) * IUPAH[t] * SK['UPAH'][t]
        gaji = HC[k] * dasar * (1 + LEMBUR[k])
        harian = borong = shiftb = F(0)
        if k == 'LANGSUNG':   # K-52†
            harian = sum(CAP[t]['jo_s'][s] for s in S if BASIS[s] == 'JAM') * TARIF_JAM * IUPAH[t] * SK['UPAH'][t]
            borong = F(0)     # tidak ada tahap BORONG; tarif borongan kosong
            shiftb = sum(CAP[t]['biaya_shift'].values())
        upah_hb = harian + borong + shiftb
        thr = HC[k] * dasar * FTHR[k] / 12
        bon = HC[k] * dasar * FBON[k] / 12
        bp = {g: HC[k] * (min(dasar, BATAS_BPJS[g]) if BATAS_BPJS[g] else dasar) * TARIF_BPJS[g] for g in BPJS_PROG}
        bpjs = sum(bp.values())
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
                        bp=bp, bpjs=bpjs, tot=tot, ug=ug, ub=ub, thr_aw=thr_aw, thr_bayar=thr_bayar, thr_ak=thr_b[k],
                        bon_ak=bon_b[k], bon_bayar=bon_bayar)

# ------------------------------------------------------------------ E. biaya produksi (K-28..K-35)
POOL_DASAR_ID = {'listrik pabrik': 'L2.E3.POOL_LISTRIK_DASAR', 'air dan utilitas': 'L2.E3.POOL_AIR_DASAR',
                 'pemeliharaan mesin': 'L2.E3.POOL_PEML_MESIN_DASAR', 'pemeliharaan bangunan': 'L2.E3.POOL_PEML_BANG_DASAR',
                 'rumah tangga pabrik': 'L2.E3.POOL_RT_PABRIK_DASAR', 'mutu dan sanitasi': 'L2.E3.POOL_MUTU_DASAR',
                 'asuransi pabrik': 'L2.E3.POOL_ASURANSI_PABRIK_DASAR'}
POOL_TARIF_ID = {'listrik pabrik': 'L2.E3.POOL_LISTRIK_TARIF', 'air dan utilitas': 'L2.E3.POOL_AIR_TARIF',
                 'pemeliharaan mesin': 'L2.E3.POOL_PEML_MESIN_TARIF'}
POOL_DASAR = {g: v(i_) for g, i_ in POOL_DASAR_ID.items()}
POOL_TARIF = {g: v(i_) for g, i_ in POOL_TARIF_ID.items()}
POOL_VAR = {g: v('L2.E3.POOL_VAR_PCT', g=g) for g in G}
PORSI_BERSAMA = v('L2.E3.PORSI_BERSAMA')
LUAS = {p: v('L2.E3.LUAS_PRODUK', p=p) for p in P}
HARI_WIP = {p: v('L2.E3.HARI_WIP', p=p) for p in P}
BASIS_POOL = {'SDM tidak langsung': 'jo', 'staf pabrik': 'jo', 'penyusutan pabrik': 'jm', 'listrik pabrik': 'jm',
              'air dan utilitas': 'jm', 'pemeliharaan mesin': 'jm', 'pemeliharaan bangunan': 'luas',
              'rumah tangga pabrik': 'jo', 'mutu dan sanitasi': 'prod', 'asuransi pabrik': 'jm'}
CO = {t: {} for t in T}
wip_b = {p: sa('L2.E3.SALDO_WIP', p=p) for p in P}
fgv_b = {p: sa('L2.E3.SALDO_JADI', p=p) for p in P}
for t in T:
    I = IINF[t]; cap = CAP[t]
    en = {}
    for p in P:
        d = {s: PR[t][p]['uin'][s] * EN_UNIT[(p, s)] * HLISTRIK * I * SK['ENERGI'][t] for s in S}
        en[p] = dict(rinci=d, tot=sum(d.values()))
    peny_pabrik = sum(FA[t][x]['peny'] for x in A if AS[x]['tuj'] == 'PABRIK') + (LS[t]['peny'] if SEWA_TUJ == 'PABRIK' else 0)
    pool = {'SDM tidak langsung': SD[t]['TIDAK_LANGSUNG']['tot'] * PORSI_BERSAMA,
            'staf pabrik': SD[t]['STAF_PABRIK']['tot'] * PORSI_BERSAMA, 'penyusutan pabrik': peny_pabrik * PORSI_BERSAMA}
    for g, val in POOL_DASAR.items():
        pool[g] = val * I * (SK['ENERGI'][t] if g == 'listrik pabrik' else 1)
    gerak = {g: POOL_TARIF[g] * cap['jm_tot'] * I * (SK['ENERGI'][t] if g == 'listrik pabrik' else 1) for g in POOL_TARIF}
    gerak_tot = sum(gerak.values())
    ovh_gerak = {p: gerak_tot * cap['jm_p'][p] / cap['jm_tot'] for p in P}
    basis = {}
    for g in G:
        bk = BASIS_POOL[g]
        basis[g] = cap['jo_p'] if bk == 'jo' else cap['jm_p'] if bk == 'jm' else \
            ({p: LUAS[p] for p in P} if bk == 'luas' else {p: PR[t][p]['prod'] for p in P})
    var = {g: pool[g] * POOL_VAR[g] for g in G}
    tet = {g: pool[g] - var[g] for g in G}
    serap = {g: tet[g] * cap['fs'] for g in G}
    idle = sum(tet[g] - serap[g] for g in G)
    for g in G:      # K-31: basis nol -> seluruhnya menganggur (tidak terjadi)
        if sum(basis[g].values()) == 0: idle += var[g] + serap[g]
    alok = {p: {g: ((var[g] + serap[g]) * basis[g][p] / sum(basis[g].values())) if sum(basis[g].values()) else F(0) for g in G}
            for p in P}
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
        r = PR[t][p]
        cpp = (fgv_b[p] + sel) / (r['awal'] + r['prod']) if r['awal'] + r['prod'] != 0 else F(0)
        hpp = r['jual'] * cpp; afk = r['hapus'] * cpp
        fg1 = fgv_b[p] + sel - hpp - afk
        CO[t][p] = dict(bahan=bahan, bahan_m=bahan_m, upah=upah[p], en=en[p], ovh=ovh, ovh_alok=ovh_alok, ovh_gerak=ovh_gerak[p],
                        alok=alok[p], kredit=KREDIT[t][p], biaya=biaya, wip0=wip_b[p], wip1=wip1,
                        sel=sel, fg0=fgv_b[p], cpp=cpp, hpp=hpp, afk=afk, fg1=fg1)
        wip_b[p] = wip1; fgv_b[p] = fg1
    CO[t]['_'] = dict(pool=pool, gerak=gerak, gerak_tot=gerak_tot, var=var, tet=tet, serap=serap, idle=idle, basis=basis,
                      peny_pabrik=peny_pabrik)

# ------------------------------------------------------------------ lapis umum: masukan
GA_ID = ['SEWA_KANTOR', 'UTIL_KANTOR', 'KOMUNIKASI', 'ATK', 'PERJALANAN', 'PROFESIONAL', 'IZIN', 'ASURANSI', 'TI',
         'PEML_KANTOR', 'REPRESENTASI', 'SUMBANGAN', 'BANK', 'LAIN_UMUM']
GA = {g: v(f'L1.10.{g}_DASAR', d=DEPT) for g in GA_ID}
KIRIM = {c: v('L1.8.KIRIM_UNIT', c=c) for c in C}
KOMISI = {c: v('L1.8.KOMISI_PCT', c=c) for c in C}
CKPN_PCT = {c: v('L1.14.CKPN_PCT', c=c) for c in C}
DSO = {c: v('L1.14.DSO', c=c) for c in C}
PKENA = {c: v('L1.13.PORSI_KENA_PPN', c=c) for c in C}
DPO_B, DPO_L = v('L1.14.DPO_BAHAN'), v('L1.14.DPO_LAIN')
TPPN, PMASUK, TPPH = v('L1.13.TARIF_PPN'), v('L1.13.PORSI_PPN_MASUKAN'), v('L1.13.TARIF_PPH')
RUGI_FISKAL = v('L1.13.RUGI_FISKAL_AWAL')
BUNGA = {f: v('L1.12.BUNGA_PCT', f=f) for f in FAS}
JENIS = {f: txt('L1.12.JENIS', f=f) or ATTR[('f', f)].get('L1.12.JENIS') for f in FAS}
F_KI = [f for f in FAS if JENIS[f] == 'BERJANGKA'][0]
F_RK = [f for f in FAS if JENIS[f] == 'REVOLVER'][0]
PLAFON, KAS_MIN = v('L1.12.PLAFON', f=F_RK), v('L1.12.KAS_MIN')

# saldo pembuka
O = dict(kas=sa('L1.15.KAS'), piut={c: sa('L1.14.PIUTANG', c=c) for c in C}, ckpn={c: sa('L1.14.CKPN_SALDO', c=c) for c in C},
         prepaid=PRE0, akrual=sa('L1.12.AKRUAL'), provisi=sa('L1.12.PROVISI'), ub=sa('L1.14.UTANG_BAHAN'), ul=sa('L1.14.UTANG_LAIN'),
         gaji={k: sa('L1.9.UTANG_GAJI', k=k) for k in K}, bpjs={k: sa('L1.9.UTANG_BPJS', k=k) for k in K},
         thr={k: sa('L1.9.UTANG_THR', k=k) for k in K}, bonus={k: sa('L1.9.UTANG_BONUS', k=k) for k in K},
         imb=sa('L1.9.LIAB_IMBALAN'), ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'), ptg=sa('L1.13.PAJAK_TANGGUHAN_SALDO'),
         modal=sa('L1.13.MODAL'), sl=sa('L1.13.SALDO_LABA'), oci=sa('L1.13.AKUM_OCI'),
         ki=sa('L1.12.PINJAMAN', f=F_KI), rk=sa('L1.12.PINJAMAN', f=F_RK),
         bahan=sum(sa('L2.E3.SALDO_BAHAN', m=m) for m in M), wip=sum(sa('L2.E3.SALDO_WIP', p=p) for p in P),
         fg=sum(sa('L2.E3.SALDO_JADI', p=p) for p in P), ik=sa('L2.E3.SALDO_IKUTAN', b=BIK),
         um_pel=sum(sa('L1.14.UM_PELANGGAN', c=c) for c in C), um_pem=sa('L1.14.UM_PEMASOK'))
def bs_open():
    pers = O['bahan'] + O['wip'] + O['fg'] + O['ik']
    mka = sum(O['piut'].values()) - sum(O['ckpn'].values()) + pers + O['um_pem'] + O['prepaid']
    mkl = (O['ub'] + O['ul'] + O['um_pel'] + O['akrual'] + sum(O['thr'].values()) + sum(O['gaji'].values()) + sum(O['bpjs'].values())
           + sum(O['bonus'].values()) + O['imb'] + O['pph'] + O['ppn'] + O['provisi'])
    fa = sum(AS[x]['h0'] - AS[x]['ak0'] + AS[x]['adp0'] for x in A)
    aset = O['kas'] + mka + fa + LS[T[0]]['rou_awal'] + O['ptg']
    liab = mkl + O['ki'] + O['rk'] + LS[T[0]]['liab_awal']
    ek = O['modal'] + O['sl'] + O['oci']
    return dict(mka=mka, mkl=mkl, aset=aset, liab=liab, ek=ek, pers=pers, fa=fa)
OPEN = bs_open()

# ------------------------------------------------------------------ penjualan, beban, pajak, kas
R = {}
st = dict(kas=O['kas'], piut=dict(O['piut']), ckpn=dict(O['ckpn']), akr=O['akrual'], ub=O['ub'], ul=O['ul'], imb=O['imb'],
          ppn=O['ppn'], pph=O['pph'], ptg=O['ptg'], ki=O['ki'], rk=O['rk'], sl=O['sl'], oci=O['oci'], modal=O['modal'],
          prov=O['provisi'], ug=dict(O['gaji']), ubp=dict(O['bpjs']), lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0),
          um_pel=O['um_pel'], um_pem=O['um_pem'])
prev = dict(mka=OPEN['mka'], mkl=OPEN['mkl'])

for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]
    rev = {}
    for p in P:
        for c in C:
            vol = VOL[(p, c)][i]; h = HDAFTAR[(p, c)] * SK['HARGA'][t]; kot = vol * h
            pot = kot * v('L2.E3.DISKON_PCT', p=p, c=c); kl = kot * v('L2.E3.KLAIM_PCT', p=p, c=c)
            ret = v('L2.E3.RETUR_PCT', p=p, c=c) * (kot - pot)
            rev[(p, c)] = dict(v=vol, h=h, kot=kot, pot=pot, kl=kl, ret=ret, neto=kot - pot - kl - ret)
    neto_c = {c: sum(rev[(p, c)]['neto'] for p in P) for c in C}
    pd_ik = IK[t]['pdpt']
    pend = sum(neto_c.values()) + pd_ik
    hpp_p = sum(CO[t][p]['hpp'] for p in P); afk = sum(CO[t][p]['afk'] for p in P); idle = CO[t]['_']['idle']
    hpp_ik = IK[t]['hpp']
    hpp = hpp_p + idle + afk + hpp_ik
    vol_c = {c: sum(VOL[(p, c)][i] for p in P) for c in C}
    kirim = sum(vol_c[c] * KIRIM[c] for c in C)
    komisi = sum(neto_c[c] * KOMISI[c] for c in C)
    promosi = v('L1.8.PROMOSI_DASAR', t) * I
    listing = sum(v('L1.8.LISTING', t, c=c) for c in C)
    olah_ik = IK[t]['olah']
    piut = {c: neto_c[c] * (1 + PKENA[c] * TPPN) * DSO[c] / D for c in C}
    ckpn = {c: piut[c] * CKPN_PCT[c] for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = sum(FA[t][x]['peny'] for x in A if AS[x]['tuj'] == 'JUAL') + (LS[t]['peny'] if SEWA_TUJ == 'JUAL' else 0)
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + olah_ik
    ga = {g: GA[g] * I for g in GA_ID}
    ga_tot = sum(ga.values())
    peny_umum = sum(FA[t][x]['peny'] for x in A if AS[x]['tuj'] == 'UMUM') + (LS[t]['peny'] if SEWA_TUJ == 'UMUM' else 0)
    imbal = v('L1.9.IMBALAN_KERJA', t)
    jasa_man = v('L1.18.BIAYA_BERSAMA', t) * v('L1.18.PORSI_ENTITAS', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + imbal + PP[t]['amort'] + jasa_man
    laba_lepas = sum(FA[t][x]['laba'] for x in A)
    lain_in = v('L1.15.LAIN_LAIN', t)
    prov_beban = v('L1.12.PROVISI_BEBAN', t)
    lain = laba_lepas + lain_in - prov_beban
    ebit = pend - hpp - bj - bu + lain
    peny_fa = sum(FA[t][x]['peny'] for x in A)
    peny_tot = peny_fa + LS[t]['peny']
    bunga_ki = st['ki'] * BUNGA[F_KI] / 12
    bunga_rk = st['rk'] * BUNGA[F_RK] / 12
    pdpt_bunga = v('L1.15.PDPT_BUNGA', t)
    keu = bunga_ki + bunga_rk + LS[t]['bunga'] - pdpt_bunga
    lsp = ebit - keu
    kor = v('L1.13.KOREKSI', t)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += kor
    pkp = st['lsp_ytd'] + st['kor_ytd'] - RUGI_FISKAL
    pph_ytd = max(F(0), pkp) * TPPH
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    ptg = v('L1.13.PAJAK_TANGGUHAN_SALDO', t)
    b_ptg = st['ptg'] - ptg
    lb = lsp - pph - b_ptg
    oci = -v('L1.9.UKUR_ULANG', t)
    # PPN (K-80..K-82†)
    ppn_k = sum(neto_c[c] * PKENA[c] for c in C) * TPPN + pd_ik * TPPN
    beli_b = sum(BH[t][m]['beli_rp'] for m in M)
    pool_tunai = sum(CO[t]['_']['pool'][g] for g in POOL_DASAR) + CO[t]['_']['gerak_tot']
    energi = sum(CO[t][p]['en']['tot'] for p in P)
    dasar_lain = ga_tot + pool_tunai + energi + kirim + promosi + listing + olah_ik
    capex = sum(FA[t][x]['capex'] for x in A)
    ppn_m = (beli_b + dasar_lain + capex) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph25 = v('L1.13.PPH25', t); pph29 = v('L1.13.BAYAR_PPH29', t)
    pph_akhir = st['pph'] + pph - pph25 - pph29
    # modal kerja (K-90..K-96†)
    ub = beli_b * (1 + TPPN * PMASUK) * DPO_B / D
    ul = dasar_lain * (1 + TPPN * PMASUK) * DPO_L / D
    akr = (ga_tot + pool_tunai + energi) * HAKR / D
    pesangon = v('L1.9.BAYAR_PESANGON', t)
    imb = st['imb'] + imbal - pesangon - oci
    prov = st['prov'] + prov_beban - v('L1.12.PROVISI_PAKAI', t)
    um_pel = sum(v('L1.14.UM_PELANGGAN', t, c=c) for c in C); um_pem = v('L1.14.UM_PEMASOK', t)
    pers_b = sum(BH[t][m]['ev'] for m in M); pers_w = sum(CO[t][p]['wip1'] for p in P); pers_j = sum(CO[t][p]['fg1'] for p in P)
    pers_i = IK[t]['ev']
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    mka = sum(piut.values()) - sum(ckpn.values()) + pers_b + pers_w + pers_j + pers_i + um_pem + PP[t]['akhir']
    mkl = ub + ul + um_pel + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + prov
    # arus kas (K-103†)
    op = lb + peny_tot + b_ptg - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl']) + oci
    hasil = sum(FA[t][x]['hasil'] for x in A)
    inv = hasil - capex
    cair = v('L1.12.CAIR', t, f=F_KI); angs = v('L1.12.ANGSURAN', t, f=F_KI)
    setmod = v('L1.13.SETOR_MODAL', t); div = v('L1.13.DIVIDEN', t)
    fin0 = cair - angs - LS[t]['pokok'] + setmod - div
    kas_pre = st['kas'] + op + inv + fin0
    if kas_pre < KAS_MIN:
        rv = min(KAS_MIN - kas_pre, PLAFON - st['rk'])
    else:
        rv = -min(kas_pre - KAS_MIN, st['rk'])
    fin = fin0 + rv
    kas = kas_pre + rv
    # kas metode langsung (pemeriksaan independen)
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['upah_hb'] - (SD[t][k]['ug'] - st['ug'][k]) +
                  SD[t][k]['bpjs'] - (SD[t][k]['ub'] - st['ubp'][k]) + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    masuk = (sum(neto_c[c] * (1 + PKENA[c] * TPPN) for c in C) - (sum(piut.values()) - sum(st['piut'].values()))
             + pd_ik * (1 + TPPN) + hasil + pdpt_bunga + lain_in + (um_pel - st['um_pel']) + max(F(0), rv) + cair + setmod)
    keluar = (beli_b * (1 + TPPN * PMASUK) - (ub - st['ub']) + dasar_lain * (1 + TPPN * PMASUK) - (ul - st['ul']) - (akr - st['akr'])
              + komisi + sdm_kas + pesangon + PP[t]['bayar'] + capex * (1 + TPPN * PMASUK) + LS[t]['bayar'] + jasa_man
              + bunga_ki + bunga_rk + angs + setor + pph25 + pph29 + div + max(F(0), -rv) + (um_pem - st['um_pem'])
              + v('L1.12.PROVISI_PAKAI', t))
    kas_langsung = st['kas'] + masuk - keluar
    # neraca (K-102†)
    fa_h = sum(FA[t][x]['h'] for x in A); fa_ak = sum(FA[t][x]['ak'] for x in A); adp = sum(FA[t][x]['adp'] for x in A)
    ki = st['ki'] + cair - angs; rk = st['rk'] + rv
    sl = st['sl'] + lb - div
    akum_oci = st['oci'] + oci
    modal = st['modal'] + setmod
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + ptg
    liab = mkl + ki + rk + LS[t]['liab']
    ek = modal + sl + akum_oci
    R[t] = dict(rev=rev, neto_c=neto_c, pd_ik=pd_ik, pend=pend, hpp_p=hpp_p, idle=idle, afk=afk, hpp_ik=hpp_ik, hpp=hpp,
                vol_c=vol_c, kirim=kirim, komisi=komisi, promosi=promosi, listing=listing, olah_ik=olah_ik, piut=piut,
                ckpn=ckpn, ckpn0=sum(st['ckpn'].values()), piut0=sum(st['piut'].values()), bck=bck, peny_jual=peny_jual,
                bj=bj, ga=ga, ga_tot=ga_tot, peny_umum=peny_umum, imbal=imbal, jasa_man=jasa_man, bu=bu, laba_lepas=laba_lepas,
                lain_in=lain_in, prov_beban=prov_beban, lain=lain, ebit=ebit, peny_fa=peny_fa, peny_tot=peny_tot,
                ebitda=ebit + peny_tot, bunga_ki=bunga_ki, bunga_rk=bunga_rk, pdpt_bunga=pdpt_bunga, keu=keu, lsp=lsp, kor=kor,
                pkp=pkp, pph_ytd=pph_ytd, pph=pph, ptg=ptg, b_ptg=b_ptg, lb=lb, oci=oci, ppn_k=ppn_k, beli_b=beli_b,
                pool_tunai=pool_tunai, energi=energi, dasar_lain=dasar_lain, capex=capex, ppn_m=ppn_m, setor=setor,
                ppn_awal=st['ppn'], ppn_akhir=ppn_akhir, pph_awal=st['pph'], pph25=pph25, pph29=pph29, pph_akhir=pph_akhir,
                ub=ub, ul=ul, akr=akr, pesangon=pesangon, imb=imb, imb0=st['imb'], prov=prov, um_pel=um_pel, um_pem=um_pem,
                pers_b=pers_b, pers_w=pers_w, pers_j=pers_j, pers_i=pers_i, thr=thr, bon=bon, ug=ug, ubp=ubp, mka=mka, mkl=mkl,
                mka0=prev['mka'], mkl0=prev['mkl'], op=op, hasil=hasil, inv=inv, cair=cair, angs=angs, setmod=setmod, div=div,
                fin0=fin0, kas_pre=kas_pre, rv=rv, fin=fin, kas0=st['kas'], kas=kas, kas_langsung=kas_langsung,
                fa_h=fa_h, fa_ak=fa_ak, adp=adp, ki=ki, rk=rk, ki0=st['ki'], rk0=st['rk'], sl=sl, sl0=st['sl'],
                akum_oci=akum_oci, modal=modal, aset=aset, liab=liab, ek=ek, rou=LS[t]['rou'], liab_sewa=LS[t]['liab'],
                prepaid=PP[t]['akhir'], sdm_kas=sdm_kas)
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, ptg=ptg, ki=ki, rk=rk,
              sl=sl, oci=akum_oci, modal=modal, prov=prov, um_pel=um_pel, um_pem=um_pem,
              ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K})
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
    out.append(('2026-12', 'tb_awal berjumlah nol', sum(TB0.values())))
    out.append(('2026-12', 'neraca pembuka: aset - liab - ekuitas', OPEN['aset'] - OPEN['liab'] - OPEN['ek']))
    out.append(('2026-12', 'tb_awal kas', TB0['KAS'] - O['kas']))
    out.append(('2026-12', 'tb_awal persediaan bahan', TB0['PERS_BAHAN'] - O['bahan']))
    out.append(('2026-12', 'tb_awal WIP', TB0['PERS_WIP'] - O['wip']))
    out.append(('2026-12', 'tb_awal barang jadi', TB0['PERS_JADI'] - O['fg']))
    out.append(('2026-12', 'tb_awal afal', TB0['PERS_IKUTAN'] - O['ik']))
    out.append(('2026-12', 'tb_awal piutang', TB0['PIUTANG'] - sum(O['piut'].values())))
    out.append(('2026-12', 'tb_awal ckpn', TB0['CKPN'] + sum(O['ckpn'].values())))
    out.append(('2026-12', 'tb_awal aset tetap', TB0['ASET_TETAP'] - sum(AS[x]['h0'] for x in A)))
    out.append(('2026-12', 'tb_awal akum', TB0['AKUM'] + sum(AS[x]['ak0'] for x in A)))
    out.append(('2026-12', 'tb_awal utang bank', TB0['UTANG_BANK'] + O['ki'] + O['rk']))
    out.append(('2026-12', 'tb_awal THR', TB0['UTANG_THR'] + sum(O['thr'].values())))
    out.append(('2026-12', 'tb_awal gaji', TB0['UTANG_GAJI'] + sum(O['gaji'].values())))
    out.append(('2026-12', 'tb_awal BPJS', TB0['UTANG_BPJS'] + sum(O['bpjs'].values())))
    out.append(('2026-12', 'tb_awal PPN', TB0['UTANG_PPN'] + O['ppn']))
    out.append(('2026-12', 'tb_awal saldo laba', TB0['SALDO_LABA'] + O['sl']))
    out.append(('2026-12', 'tb_awal modal', TB0['MODAL'] + O['modal']))
    for t in T:
        x = R[t]
        out.append((t, 'aset - liab - ekuitas', x['aset'] - x['liab'] - x['ek']))
        out.append((t, 'kas tidak langsung - kas langsung', x['kas'] - x['kas_langsung']))
        out.append((t, 'kas awal + arus kas bersih - kas akhir', x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']))
        for p in P:
            for s in S:
                r = PR[t][p]
                out.append((t, f'neraca massa {p}/{s}', r['uin'][s] - r['uout'][s] - r['afal'][s] - r['susut'][s]))
                assert r['susut'][s] >= 0, (t, p, s)
            out.append((t, f'keluar tahap terakhir dilalui = produksi {p}',
                        [r['uout'][s] for s in S if LEWAT[(p, s)]][-1] - r['prod']))
            out.append((t, f'mutasi barang jadi ton {p}', r['awal'] + r['prod'] - r['jual'] - r['hapus'] - r['akhir']))
        for m in M:
            h = BH[t][m]
            out.append((t, f'mutasi bahan {m}', h['sv'] + h['beli_rp'] - h['use_rp'] - h['ev']))
            out.append((t, f'pemakaian per produk = pemakaian bahan {m}', sum(CO[t][p]['bahan_m'][m] for p in P) - h['use_rp']))
        out.append((t, 'kredit afal - nilai masuk persediaan afal', sum(KREDIT[t].values()) - IK[t]['masuk']))
        c_ = CO[t]['_']
        out.append((t, 'pool dasar - (alokasi + menganggur)',
                    sum(c_['pool'].values()) - sum(CO[t][p]['ovh_alok'] for p in P) - c_['idle']))
        out.append((t, 'gerak - alokasi gerak', c_['gerak_tot'] - sum(CO[t][p]['ovh_gerak'] for p in P)))
        out.append((t, 'SDM langsung - upah produk', SD[t]['LANGSUNG']['tot'] - sum(CO[t][p]['upah'] for p in P)))
        out.append((t, 'mutasi WIP+FG', sum(CO[t][p]['wip0'] + CO[t][p]['fg0'] + CO[t][p]['biaya'] - CO[t][p]['hpp'] - CO[t][p]['afk']
                                            - CO[t][p]['wip1'] - CO[t][p]['fg1'] for p in P)))
        out.append((t, 'saldo PPN', x['ppn_awal'] + x['ppn_k'] - x['ppn_m'] - x['setor'] - x['ppn_akhir']))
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
        print('==', t, 'IINF', float(IINF[t]), 'IUPAH', float(IUPAH[t]))
        print(' prod', {p: round(float(PR[t][p]['prod']), 4) for p in P},
              'uin', {p: [round(float(PR[t][p]['uin'][s]), 3) for s in S] for p in P})
        print(' util', {s: round(float(cap['util'][s]), 4) for s in S}, 'pen', cap['pen'], 'fs', round(float(cap['fs']), 6),
              'shift', cap['shift'], 'biaya_shift', {s: float(vv) for s, vv in cap['biaya_shift'].items() if vv})
        for p in P:
            c = CO[t][p]
            print('  ', p, 'bahan', rnd(c['bahan']), 'upah', rnd(c['upah']), 'en', rnd(c['en']['tot']), 'ovh', rnd(c['ovh']),
                  'kredit', rnd(c['kredit']), 'biaya', rnd(c['biaya']), 'cpp', round(float(c['cpp']), 2))
        k = IK[t]
        print('  afal bentuk', round(float(k['bentuk']), 4), 'jual', round(float(k['ju']), 4), 'avg', round(float(k['avg']), 2))
        for m in M:
            h = BH[t][m]
            print('  ', m, 'pakai', round(float(h['use']), 3), 'beli', round(float(h['beli']), 3), 'h', round(float(h['h']), 2),
                  'avg', round(float(h['avg']), 2))
        print(' pend', rnd(x['pend']), 'hpp', rnd(x['hpp']), 'idle', rnd(x['idle']), 'bj', rnd(x['bj']), 'bu', rnd(x['bu']),
              'lain', rnd(x['lain']), 'ebit', rnd(x['ebit']), 'lsp', rnd(x['lsp']), 'pph', rnd(x['pph']), 'lb', rnd(x['lb']))
        print(' kas', rnd(x['kas']), 'op', rnd(x['op']), 'inv', rnd(x['inv']), 'fin', rnd(x['fin']), 'rv', rnd(x['rv']),
              'rk', rnd(x['rk']), 'ppn', rnd(x['ppn_akhir']), 'pph_akhir', rnd(x['pph_akhir']), 'aset', rnd(x['aset']))
    bad = [(t, n, float(vv)) for t, n, vv in periksa() if vv != 0]
    print('periksa: selisih tidak nol =', bad)
    unused = [k for k in ISI if k not in USED]
    print('baris isian tidak terpakai:', unused)
