# Hitung tangan KUNCI PRD-14 (penyusun kunci), langsung dari KEBIJAKAN.md PRD-14 dan masukan/ yang sudah ditetapkan.
# Tidak membaca registry, mesin, paket, atau tertutup/. Presisi penuh (Fraction); pembulatan hanya saat menulis kunci.
# Lapis umum disesuaikan dari skenario_prd01/hitung.py (butir bertanda dagger dibaca ulang);
# bagian B-E (rute, rendemen, kiln, bahan, energi, shift, pool) ditulis baru dari KEBIJAKAN PRD-14.
import csv, math
from fractions import Fraction as F

OUT = '/home/claude/backtest/PRD-14'
MAS = OUT + '/masukan'

def rd(path): return list(csv.DictReader(open(path, encoding='utf-8')))

# ------------------------------------------------------------------ baca masukan apa adanya
PER = rd(MAS + '/periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ANG = rd(MAS + '/anggota.csv')
def mem(d): return [r['anggota'] for r in ANG if r['dimensi'] == d]
P, C, S, M, B, J, G, K, A, FAS = (mem(x) for x in 'pcsmbjgkaf')
DEPT = mem('d')[0]; SEWA = mem('l')[0]
ATTR = {(r['dimensi'], r['anggota']): dict(kv.split('=', 1) for kv in r['atribut'].split(';') if kv) for r in ANG}

ISI = {}
for r in rd(MAS + '/isian.csv'):
    ISI.setdefault((r['id'], r['indeks']), {})[r['periode']] = r['nilai']
def num(v):
    try: return F(v)
    except (ValueError, ZeroDivisionError): return v
def ix(*pairs): return '|'.join(f'{d}={v}' for d, v in pairs)
def g(id_, t=None, idx=''):
    """nilai isian; kosong = 0 (K-04). t=None mengambil nilai '*' atau satu-satunya nilai."""
    d = ISI.get((id_, idx))
    if not d: return F(0)
    if t is not None and t in d: return num(d[t])
    if '*' in d: return num(d['*'])
    return F(0)
def gs(id_, idx=''):
    d = ISI.get((id_, idx)); return d.get('*') if d else None

SA = {}
for r in rd(MAS + '/saldo_awal.csv'): SA[(r['id'], r['indeks'])] = F(r['nilai'])
def sa(id_, idx=''): return SA.get((id_, idx), F(0))
TB0 = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}

SEMEN = ['semen kantong', 'semen curah']
BATA, MORTAR = 'bata ringan AAC', 'mortar instan'
S_RAW, S_KILN, S_FIN, S_PACK, S_CETAK, S_AUTO, S_MIX = S
IKB = B[0]
M_KAPUR, M_KLINKER, M_GYP, M_ADT, M_PASIR, M_SEMEN, M_KANTONG = M
BASIS = {s: gs('L2.E3.BASIS_UPAH', ix(('s', s))) for s in S}
for s in S: assert BASIS[s] == ATTR[('s', s)]['L2.E3.BASIS_UPAH']

def ti(t): return T.index(t)
def nxt_t(i): return T[i + 1] if i < len(T) - 1 else T[i]   # K-03
def mi(ym):
    y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())

# ------------------------------------------------------------------ indeks (K-07), skenario (K-08 kosong)
IINF, IUPAH = {}, {}
a_, b_ = F(1), F(1)
for t in T:
    a_ *= 1 + g('L1.1.INFLASI', t); b_ *= 1 + g('L1.1.NAIK_UPAH', t); IINF[t] = a_; IUPAH[t] = b_
SK = {k: {t: g('L1.17.' + k, t) for t in T} for k in ('SKEN_VOL', 'SKEN_HARGA', 'SKEN_BAHAN', 'SKEN_ENERGI', 'SKEN_UPAH')}
HK = {t: DAYS[t] - g('L1.1.HARI_LIBUR', t) for t in T}

# ------------------------------------------------------------------ penjualan (K-10..K-14)
def vol(p, c, t): return g('L2.E3.VOL_JUAL', t, ix(('p', p), ('c', c))) * (1 + SK['SKEN_VOL'][t])
JUAL = {t: {p: sum(vol(p, c, t) for c in C) for p in P} for t in T}

# ------------------------------------------------------------------ rendemen (K-21)
def lewat(p, s): return gs('L2.E3.TIDAK_LEWAT', ix(('p', p), ('s', s))) != 'YA'
def fk(p, t): return 1 - g('L3.PRD14.PORSI_GYPSUM', t, ix(('p', p))) - g('L3.PRD14.PORSI_ADITIF', t, ix(('p', p)))
def pkb(p, t): return g('L3.PRD14.PORSI_KLINKER_BELI', t, ix(('p', p)))
def rend_kiln(p, t):
    den = fk(p, t) * (1 - pkb(p, t))
    return g('L3.PRD14.REND_KLINKER_FISIK', t, ix(('p', p))) / den if den != 0 else F(0)
def rend(p, s, t):
    if not lewat(p, s): return F(1)
    q = ix(('p', p))
    if s == S_RAW: return 1 - g('L3.PRD14.LOSS_RAW', t, q)
    if s == S_KILN: return rend_kiln(p, t)
    if s == S_FIN: return g('L3.PRD14.LOSS_FINISH', t, q)          # dipakai langsung sebagai rendemen
    if s == S_PACK: return g('L3.PRD14.REND_PACK', t, q)
    if s == S_CETAK: return 1 - g('L3.PRD14.REJECT_AAC', t, q) - g('L3.PRD14.KOEF_REJECT', t, q)
    if s == S_AUTO: return g('L2.E3.REND_PCT', t, ix(('p', p), ('s', s)))
    if s == S_MIX: return g('L3.PRD14.LOSS_MORTAR', t, q)          # dipakai langsung sebagai rendemen
REND = {t: {p: {s: rend(p, s, t) for s in S} for p in P} for t in T}

# ------------------------------------------------------------------ rencana barang jadi (K-23) + alur massa (K-21)
PR = {t: {} for t in T}
for p in P:
    awal = sa('L2.E3.STOK_JADI_UNIT', ix(('p', p)))
    for i, t in enumerate(T):
        q = ix(('p', p))
        nxt = JUAL[nxt_t(i)][p]
        target = nxt * g('L3.PRD14.HARI_STOK_JADI', t, q) / DAYS[t]
        hapus = awal * g('L3.PRD14.SUSUT_OPNAME', t, q)
        prod = max(F(0), JUAL[t][p] + target + hapus - awal)
        akhir = awal + prod - JUAL[t][p] - hapus
        uin, uout = {}, {}
        for k_, s in enumerate(S):
            if lewat(p, s):
                hp = F(1)
                for s2 in S[k_:]: hp *= REND[t][p][s2]
                uin[s] = prod / hp
            else:
                uin[s] = F(0)
            uout[s] = uin[s] * REND[t][p][s]
        first = next(s for s in S if lewat(p, s))
        PR[t][p] = dict(awal=awal, jual=JUAL[t][p], target=target, hapus=hapus, prod=prod, akhir=akhir, nxt=nxt,
                        uin=uin, uout=uout, input=uin[first], first=first)
        awal = akhir

# ------------------------------------------------------------------ jam, utilisasi, shift tambahan (K-20, K-22, K-22a, K-31)
def jm_unit(p, s, t):
    if not lewat(p, s): return F(0)
    q = ix(('p', p))
    if s == S_RAW: return g('L3.PRD14.JAM_RAW', t, q)
    if s == S_KILN: return g('L3.PRD14.JAM_KILN', t, q)
    if s == S_FIN: return g('L3.PRD14.JAM_FINISH', t, q)
    if s == S_CETAK: return g('L3.PRD14.JAM_CETAK', t, q)
    if s == S_AUTO: return g('L3.PRD14.SIKLUS_UNIT', t, q) * g('L3.PRD14.JAM_SIKLUS', t)
    return g('L2.E3.JAM_MESIN_UNIT', t, ix(('p', p), ('s', s)))
def jo_unit(p, s, t):
    return g('L3.PRD14.JAM_ORANG_TAHAP', t, ix(('p', p), ('s', s))) if lewat(p, s) else F(0)
HENTI_L3 = {S_RAW: 'L3.PRD14.HENTI_RAW', S_KILN: 'L3.PRD14.HENTI_KILN', S_FIN: 'L3.PRD14.HENTI_FINISH'}
def henti(s, t): return g(HENTI_L3[s], t) if s in HENTI_L3 else g('L2.E3.HENTI_PCT', t, ix(('s', s)))
KAPN = g('L3.PRD14.KAP_NORMAL_L3')

CAP = {}
for t in T:
    hk = HK[t]
    jps = {s: hk * g('L2.E3.JAM_SHIFT', t, ix(('s', s))) * g('L2.E3.LINI', t, ix(('s', s))) * (1 - henti(s, t)) for s in S}
    avail = {s: g('L2.E3.SHIFT', t, ix(('s', s))) * jps[s] for s in S}
    JMU = {(p, s): jm_unit(p, s, t) for p in P for s in S}
    JOU = {(p, s): jo_unit(p, s, t) for p in P for s in S}
    jm_s = {s: sum(PR[t][p]['uin'][s] * JMU[(p, s)] for p in P) for s in S}
    jo_s = {s: sum(PR[t][p]['uin'][s] * JOU[(p, s)] for p in P) for s in S}
    util = {s: (jm_s[s] / avail[s] if avail[s] != 0 else F(0)) for s in S}
    umax = max(util.values())
    fs = min(F(1), umax / KAPN)
    kurang = {s: max(F(0), jm_s[s] - avail[s]) for s in S}
    cad = {s: int(g('L2.E3.SHIFT_CADANGAN', t, ix(('s', s)))) for s in S}
    shift_buka = {s: (min(cad[s], math.ceil(kurang[s] / jps[s])) if cad[s] and jps[s] != 0 else 0) for s in S}
    biaya_shift = {s: shift_buka[s] * g('L2.E3.BIAYA_SHIFT_DASAR', t, ix(('s', s))) * IUPAH[t] * (1 + SK['SKEN_UPAH'][t]) for s in S}
    jm_p = {p: sum(PR[t][p]['uin'][s] * JMU[(p, s)] for s in S) for p in P}
    jo_p = {p: sum(PR[t][p]['uin'][s] * JOU[(p, s)] for s in S) for p in P}
    CAP[t] = dict(hk=hk, jps=jps, avail=avail, JMU=JMU, JOU=JOU, jm_s=jm_s, jo_s=jo_s, util=util, umax=umax, fs=fs,
                  kurang=kurang, shift=shift_buka, biaya_shift=biaya_shift, jm_p=jm_p, jo_p=jo_p,
                  penentu=max(S, key=lambda s: util[s]), jm_tot=sum(jm_p.values()), jo_tot=sum(jo_p.values()))

# ------------------------------------------------------------------ produk ikutan (K-23a, K-23b, K-15)
def koef_ik(p, t): return g('L3.PRD14.KOEF_REJECT', t, ix(('p', p)))
def bentuk_p(t, p): return PR[t][p]['uin'][S_CETAK] * koef_ik(p, t)
IK = {}
su, sv = sa('L2.E3.STOK_IKUTAN_UNIT', ix(('b', IKB))), sa('L2.E3.SALDO_IKUTAN', ix(('b', IKB)))
for i, t in enumerate(T):
    qb = ix(('b', IKB))
    harga = g('L3.PRD14.HARGA_IKUTAN_L3', t, qb) * (1 + SK['SKEN_HARGA'][t])
    olah_pct = g('L3.PRD14.BIAYA_OLAH_IKUTAN', t, qb)
    nrv = harga * (1 - olah_pct)
    per_p = {p: bentuk_p(t, p) for p in P}
    bentuk = sum(per_p.values())
    bentuk_n = sum(bentuk_p(nxt_t(i), p) for p in P)
    masuk = bentuk * nrv
    target = bentuk_n * g('L2.E3.DIO_IKUTAN', t, qb) / DAYS[t]
    ju = max(F(0), su + bentuk - target)
    avg = (sv + masuk) / (su + bentuk) if su + bentuk != 0 else F(0)
    hpp = ju * avg
    pdpt = ju * harga
    olah = pdpt * olah_pct
    IK[t] = dict(su=su, sv=sv, harga=harga, olah_pct=olah_pct, nrv=nrv, per_p=per_p, bentuk=bentuk, bentuk_n=bentuk_n,
                 masuk=masuk, target=target, ju=ju, avg=avg, hpp=hpp, pdpt=pdpt, olah=olah, eu=su + bentuk - ju, ev=sv + masuk - hpp)
    su, sv = IK[t]['eu'], IK[t]['ev']
KREDIT = {t: {p: IK[t]['per_p'][p] * IK[t]['nrv'] for p in P} for t in T}

# ------------------------------------------------------------------ bahan (K-24..K-27)
def klinker_beli_ton(p, t): return fk(p, t) * pkb(p, t) if p in SEMEN else F(0)
def kantong_resep(p, t):
    isi = g('L3.PRD14.ISI_SAK', t, ix(('p', p)))
    return (1 / isi) * (1 + g('L3.PRD14.PECAH_PCT', t, ix(('p', p)))) if isi != 0 else F(0)
def pakai_qty(t, p, m):
    r = PR[t][p]; q = ix(('p', p)); inp = r['input']; prod = r['prod']
    if m == M_KAPUR: return inp * g('L3.PRD14.RESEP_RAW', t, q)
    if m == M_SEMEN: return inp * g('L3.PRD14.SEMEN_M3', t, q)
    if m == M_PASIR: return inp * g('L3.PRD14.PASIR_M3', t, q)
    if m == M_GYP: return prod * g('L3.PRD14.PORSI_GYPSUM', t, q) if p in SEMEN else F(0)
    if m == M_ADT: return prod * g('L3.PRD14.PORSI_ADITIF', t, q) if p in SEMEN else F(0)
    if m == M_KLINKER: return prod * klinker_beli_ton(p, t)
    if m == M_KANTONG: return prod * kantong_resep(p, t)
HARGA_ID = {M_KAPUR: 'L3.PRD14.BIAYA_QUARRY', M_KLINKER: 'L3.PRD14.HARGA_KLINKER_BELI', M_GYP: 'L3.PRD14.HARGA_GYPSUM',
            M_ADT: 'L3.PRD14.HARGA_ADITIF', M_PASIR: 'L3.PRD14.HARGA_PASIR', M_SEMEN: 'L3.PRD14.HARGA_SEMEN_BATA',
            M_KANTONG: 'L3.PRD14.HARGA_KANTONG'}
def harga_bahan(m, t):
    ref = g('L3.PRD14.REFAKSI_BAHAN', t, ix(('m', m)))
    if 1 - ref == 0: return F(0)
    return g(HARGA_ID[m], t) / (1 - ref) * (1 + SK['SKEN_BAHAN'][t])
USE = {t: {(p, m): pakai_qty(t, p, m) for p in P for m in M} for t in T}
BH = {t: {} for t in T}
for m in M:
    sq, sv = sa('L2.E3.STOK_UNIT', ix(('m', m))), sa('L2.E3.SALDO_BAHAN', ix(('m', m)))
    for i, t in enumerate(T):
        use = sum(USE[t][(p, m)] for p in P)
        use_n = sum(USE[nxt_t(i)][(p, m)] for p in P)
        target = use_n * g('L3.PRD14.HARI_STOK_BAHAN', t, ix(('m', m))) / DAYS[t]
        beli = max(F(0), use + target - sq)
        h = harga_bahan(m, t)
        beli_rp = beli * h
        avg = (sv + beli_rp) / (sq + beli) if sq + beli != 0 else F(0)
        use_rp = use * avg
        BH[t][m] = dict(sq=sq, sv=sv, use=use, use_n=use_n, target=target, beli=beli, h=h, beli_rp=beli_rp,
                        avg=avg, use_rp=use_rp, eq=sq + beli - use, ev=sv + beli_rp - use_rp)
        sq, sv = BH[t][m]['eq'], BH[t][m]['ev']

# ------------------------------------------------------------------ energi (K-28)
HARGA_EN = {'batubara': 'L3.PRD14.HARGA_BATUBARA', 'listrik': 'L3.PRD14.HARGA_LISTRIK', 'bahan bakar boiler': 'L3.PRD14.HARGA_BBM_BOILER'}
def batubara_umpan(p, t):
    nk = g('L3.PRD14.NILAI_KALOR', t)
    if nk == 0: return F(0)
    q = ix(('p', p))
    return g('L3.PRD14.PANAS_SPESIFIK', t, q) / nk * g('L3.PRD14.REND_KLINKER_FISIK', t, q)
def en_unit(p, s, j, t):
    if not lewat(p, s): return F(0)
    q = ix(('p', p))
    if j == 'batubara': return batubara_umpan(p, t) if s == S_KILN else F(0)
    if j == 'listrik':
        if s == S_RAW: return g('L3.PRD14.LISTRIK_RAW', t, q)
        if s == S_FIN: return g('L3.PRD14.LISTRIK_FINISH', t, q)
        return g('L2.E3.ENERGI_UNIT', t, ix(('p', p), ('s', s), ('j', j)))
    if j == 'bahan bakar boiler': return g('L3.PRD14.BOILER_M3', t, q) if s == S_AUTO else F(0)
EN = {t: {} for t in T}
for t in T:
    for p in P:
        d = {}
        for s in S:
            for j in J:
                u = en_unit(p, s, j, t)
                if u: d[(s, j)] = dict(q=PR[t][p]['uin'][s] * u, unit=u,
                                       rp=PR[t][p]['uin'][s] * u * g(HARGA_EN[j], t) * IINF[t] * (1 + SK['SKEN_ENERGI'][t]))
        EN[t][p] = dict(rinci=d, tot=sum(v['rp'] for v in d.values()))

# ------------------------------------------------------------------ aset tetap, sewa, prepaid (K-60..K-65)
AS = {}
for a in A:
    q = ix(('a', a))
    AS[a] = dict(tuj=gs('L1.11.TUJUAN', q), umur=int(g('L1.11.UMUR', None, q)), sisa=g('L1.11.NILAI_SISA', None, q),
                 tgl=gs('L1.11.TGL', q), h0=g('L1.11.HARGA_AWAL', None, q), ak0=g('L1.11.AKUM_AWAL', None, q),
                 siap=gs('L1.11.BULAN_SIAP', q), lepas=gs('L1.11.BULAN_LEPAS', q))
    assert AS[a]['tuj'] == ATTR[('a', a)]['L1.11.TUJUAN']
    assert AS[a]['h0'] == sa('L1.11.HARGA', q) and AS[a]['ak0'] == sa('L1.11.AKUM', q)
FA = {t: {} for t in T}
for a in A:
    x = AS[a]; q = ix(('a', a))
    harga, akum, adp = x['h0'], x['ak0'], sa('L1.11.ADP', q)
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=g('L1.11.CAPEX', t, q) if t in ISI.get(('L1.11.CAPEX', q), {}) else F(0),
                 peny=F(0), lepas_h=F(0), lepas_ak=F(0), hasil=F(0), laba=F(0), pindah=F(0))
        if t in ISI.get(('L1.11.HASIL_JUAL', q), {}): d['hasil'] = g('L1.11.HASIL_JUAL', t, q)
        adp += d['capex']
        if x['siap'] == t:
            d['pindah'] = adp; harga += adp; adp = F(0)
        if x['lepas'] == t:
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum)
            harga, akum = F(0), F(0)
        else:
            start = x['tgl'] if x['tgl'] else x['siap']
            if harga > 0 and start and mi(t) >= mi(start) and mi(t) < mi(start) + x['umur']:
                d['peny'] = (harga - x['sisa']) / x['umur']
                akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=x['tuj'])
        FA[t][a] = d
ql = ix(('l', SEWA))
SEWA_TUJ = gs('L1.12.TUJUAN_SEWA', ql); SEWA_MULAI = gs('L1.12.MULAI_SEWA', ql)
SEWA_MASA = int(g('L1.12.MASA_SEWA', None, ql)); SEWA_DISK = g('L1.12.DISKONTO', None, ql)
r_ = SEWA_DISK / 12
LS = {}
liab, rou = sa('L1.12.LIAB_SEWA', ql), sa('L1.12.ROU', ql)
for t in T:
    bayar_isi = g('L1.12.BAYAR_SEWA', t, ql) if t in ISI.get(('L1.12.BAYAR_SEWA', ql), {}) else F(0)
    PV = bayar_isi * (1 - (1 + r_) ** (-SEWA_MASA)) / r_ * (1 + r_)
    d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0), pv=PV)
    if mi(t) >= mi(SEWA_MULAI) and mi(t) < mi(SEWA_MULAI) + SEWA_MASA:
        if t == SEWA_MULAI:
            d['tambah'] = PV; liab += PV; rou += PV
        else:
            d['bunga'] = liab * r_; liab += d['bunga']
        d['bayar'] = bayar_isi; liab -= d['bayar']
        d['peny'] = PV / SEWA_MASA; rou -= d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
    LS[t] = d
PP = {}
pre0 = sa('L1.12.PREPAID_SALDO'); pre = pre0; sisa_awal = pre0
MASA = int(g('L1.12.MASA_MANFAAT')); SISA_MASA = g('L1.12.SISA_MASA_AWAL')
for t in T:
    cic = pre0 / (SISA_MASA if SISA_MASA else MASA)
    am_awal = min(cic, sisa_awal); sisa_awal -= am_awal
    amort = am_awal
    for tb, v in ISI.get(('L1.12.PREPAID_BAYAR', ''), {}).items():
        if mi(t) >= mi(tb) and mi(t) < mi(tb) + MASA: amort += F(v) / MASA
    bayar = g('L1.12.PREPAID_BAYAR', t) if t in ISI.get(('L1.12.PREPAID_BAYAR', ''), {}) else F(0)
    PP[t] = dict(awal=pre, bayar=bayar, amort=amort, am_awal=am_awal, akhir=pre + bayar - amort)
    pre = PP[t]['akhir']

# ------------------------------------------------------------------ SDM (K-50..K-58)
SD = {t: {} for t in T}
thr_b = {k: sa('L1.9.UTANG_THR', ix(('k', k))) for k in K}; bon_b = {k: sa('L1.9.UTANG_BONUS', ix(('k', k))) for k in K}
UPAHVAR = {}
for t in T:
    cap = CAP[t]; up = IUPAH[t] * (1 + SK['SKEN_UPAH'][t])
    harian = sum(cap['jo_s'][s] for s in S if BASIS[s] == 'JAM') * g('L1.9.TARIF_JAM_HARIAN', t) * up
    bor_rinci = {}
    for s in S:
        if BASIS[s] != 'BORONG': continue
        for p in P:
            tp = g('L2.E3.TARIF_BORONG_PRODUK', t, ix(('p', p), ('s', s)))
            tarif = tp if tp else g('L2.E3.TARIF_BORONG', t, ix(('s', s)))
            bor_rinci[(p, s)] = dict(u=PR[t][p]['uout'][s], tarif=tarif, rp=PR[t][p]['uout'][s] * tarif * up)
    borong = sum(v['rp'] for v in bor_rinci.values())
    UPAHVAR[t] = dict(harian=harian, borong=borong, bor_rinci=bor_rinci, tot=harian + borong)
    nmon = int(t[-2:])
    for k in K:
        qk = ix(('k', k))
        hc = g('L1.9.HC_DASAR', t, qk) + g('L1.9.HC_KHUSUS', t, qk)
        dasar = (g('L1.9.GAJI_POKOK', t, qk) + g('L1.9.TUNJANGAN', t, qk)) * up
        gaji = hc * dasar * (1 + g('L1.9.LEMBUR_PCT', t, qk))
        hv = bv = shb = F(0)
        if k == 'LANGSUNG':
            hv, bv = UPAHVAR[t]['harian'], UPAHVAR[t]['borong']; shb = sum(cap['biaya_shift'].values())
        upah_hb = hv + bv + shb
        thr = hc * dasar * g('L1.9.FAKTOR_THR', t, qk) / 12
        bon = hc * dasar * g('L1.9.FAKTOR_BONUS', t, qk) / 12
        def bp(tar, bat):
            bt = g(bat, t); return hc * (min(dasar, bt) if bt else dasar) * g(tar, t)
        kes = bp('L1.9.TARIF_KES', 'L1.9.BATAS_KES'); jht = bp('L1.9.TARIF_JHT', 'L1.9.BATAS_JHT')
        jkk = bp('L1.9.TARIF_JKK', 'L1.9.BATAS_JKK'); jkm = bp('L1.9.TARIF_JKM', 'L1.9.BATAS_JKM'); jp = bp('L1.9.TARIF_JP', 'L1.9.BATAS_JP')
        bpjs = kes + jht + jkk + jkm + jp
        thr_aw = thr_b[k]; thr_bayar = thr_aw + thr if nmon == int(g('L1.9.BULAN_THR', t)) else F(0)
        thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]; bon_bayar = bon_aw + bon if nmon == int(g('L1.9.BULAN_BONUS', t)) else F(0)
        bon_b[k] = bon_aw + bon - bon_bayar
        tot = gaji + upah_hb + thr + bon + bpjs
        ug = (gaji + upah_hb) * g('L1.9.HARI_BAYAR_GAJI', t) / DAYS[t]
        ub = bpjs * g('L1.9.HARI_BAYAR_BPJS', t) / DAYS[t]
        SD[t][k] = dict(hc=hc, dasar=dasar, gaji=gaji, harian=hv, borong=bv, shiftb=shb, upah_hb=upah_hb, thr=thr, bon=bon,
                        kes=kes, jht=jht, jkk=jkk, jkm=jkm, jp=jp, bpjs=bpjs, tot=tot, ug=ug, ub=ub, thr_aw=thr_aw,
                        thr_bayar=thr_bayar, thr_ak=thr_b[k], bon_ak=bon_b[k], bon_bayar=bon_bayar)

# ------------------------------------------------------------------ biaya produksi (K-29..K-35)
POOL_DASAR_ID = {'listrik pabrik': 'L2.E3.POOL_LISTRIK_DASAR', 'air dan utilitas': 'L2.E3.POOL_AIR_DASAR',
                 'pemeliharaan mesin': 'L2.E3.POOL_PEML_MESIN_DASAR', 'pemeliharaan bangunan': 'L2.E3.POOL_PEML_BANG_DASAR',
                 'rumah tangga pabrik': 'L2.E3.POOL_RT_PABRIK_DASAR', 'mutu dan sanitasi': 'L2.E3.POOL_MUTU_DASAR',
                 'asuransi pabrik': 'L2.E3.POOL_ASURANSI_PABRIK_DASAR'}
POOL_TARIF_ID = {'listrik pabrik': 'L2.E3.POOL_LISTRIK_TARIF', 'air dan utilitas': 'L2.E3.POOL_AIR_TARIF',
                 'pemeliharaan mesin': 'L2.E3.POOL_PEML_MESIN_TARIF'}
G_GERAK = list(POOL_TARIF_ID)
CO = {t: {} for t in T}
wip_b = {p: sa('L2.E3.SALDO_WIP', ix(('p', p))) for p in P}
fgv_b = {p: sa('L2.E3.SALDO_JADI', ix(('p', p))) for p in P}
for t in T:
    I = IINF[t]; cap = CAP[t]; pb = g('L2.E3.PORSI_BERSAMA', t)
    sken_en = 1 + SK['SKEN_ENERGI'][t]
    peny_pabrik = sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == 'PABRIK') + (LS[t]['peny'] if SEWA_TUJ == 'PABRIK' else 0)
    pool = {'SDM tidak langsung': SD[t]['TIDAK_LANGSUNG']['tot'] * pb, 'staf pabrik': SD[t]['STAF_PABRIK']['tot'] * pb,
            'penyusutan pabrik': peny_pabrik * pb}
    for g_, id_ in POOL_DASAR_ID.items():
        pool[g_] = g(id_, t) * I * (sken_en if g_ == 'listrik pabrik' else 1)
    gerak = {g_: g(POOL_TARIF_ID[g_], t) * cap['jm_tot'] * I * (sken_en if g_ == 'listrik pabrik' else 1) for g_ in G_GERAK}
    gerak_tot = sum(gerak.values())
    ovh_gerak = {p: gerak_tot * cap['jm_p'][p] / cap['jm_tot'] for p in P}
    basis = {}
    for g_ in G:
        if g_ in ('SDM tidak langsung', 'staf pabrik', 'rumah tangga pabrik'): basis[g_] = cap['jo_p']
        elif g_ == 'pemeliharaan bangunan': basis[g_] = {p: g('L2.E3.LUAS_PRODUK', t, ix(('p', p))) for p in P}
        elif g_ == 'mutu dan sanitasi': basis[g_] = {p: PR[t][p]['prod'] for p in P}
        else: basis[g_] = cap['jm_p']
    var = {g_: pool[g_] * g('L2.E3.POOL_VAR_PCT', t, ix(('g', g_))) for g_ in G}
    tet = {g_: pool[g_] - var[g_] for g_ in G}
    serap = {g_: tet[g_] * cap['fs'] for g_ in G}
    idle = sum(tet[g_] - serap[g_] for g_ in G)
    for g_ in G: assert sum(basis[g_].values()) != 0
    alok = {p: {g_: (var[g_] + serap[g_]) * basis[g_][p] / sum(basis[g_].values()) for g_ in G} for p in P}
    Lg = SD[t]['LANGSUNG']
    upah = {p: Lg['tot'] * pb * cap['jo_p'][p] / cap['jo_tot'] for p in P}
    for p in P:
        bahan_m = {m: USE[t][(p, m)] * BH[t][m]['avg'] for m in M}
        bahan = sum(bahan_m.values())
        ovh_alok = sum(alok[p].values())
        ovh = ovh_alok + ovh_gerak[p]
        biaya = bahan + upah[p] + EN[t][p]['tot'] + ovh - KREDIT[t][p]
        wip1 = biaya * g('L2.E3.HARI_WIP', t, ix(('p', p))) / DAYS[t]
        sel = biaya + wip_b[p] - wip1
        rr = PR[t][p]
        cpp = (fgv_b[p] + sel) / (rr['awal'] + rr['prod']) if rr['awal'] + rr['prod'] != 0 else F(0)
        hpp = rr['jual'] * cpp; afk = rr['hapus'] * cpp
        fg1 = fgv_b[p] + sel - hpp - afk
        CO[t][p] = dict(bahan=bahan, bahan_m=bahan_m, upah=upah[p], en=EN[t][p]['tot'], ovh=ovh, ovh_alok=ovh_alok,
                        ovh_gerak=ovh_gerak[p], alok=alok[p], kredit=KREDIT[t][p], biaya=biaya, wip0=wip_b[p], wip1=wip1,
                        sel=sel, fg0=fgv_b[p], cpp=cpp, hpp=hpp, afk=afk, fg1=fg1)
        wip_b[p] = wip1; fgv_b[p] = fg1
    CO[t]['_'] = dict(pool=pool, gerak=gerak, gerak_tot=gerak_tot, var=var, tet=tet, serap=serap, idle=idle, basis=basis,
                      peny_pabrik=peny_pabrik)

# ------------------------------------------------------------------ penjualan, beban, pajak, kas
GA_ID = ['L1.10.SEWA_KANTOR_DASAR', 'L1.10.UTIL_KANTOR_DASAR', 'L1.10.KOMUNIKASI_DASAR', 'L1.10.ATK_DASAR',
         'L1.10.PERJALANAN_DASAR', 'L1.10.PROFESIONAL_DASAR', 'L1.10.IZIN_DASAR', 'L1.10.ASURANSI_DASAR', 'L1.10.TI_DASAR',
         'L1.10.PEML_KANTOR_DASAR', 'L1.10.REPRESENTASI_DASAR', 'L1.10.SUMBANGAN_DASAR', 'L1.10.BANK_DASAR', 'L1.10.LAIN_UMUM_DASAR']
GA_AKUN = {id_: 'GA_' + id_.split('.')[2].replace('_DASAR', '') for id_ in GA_ID}
TPPN = g('L1.13.TARIF_PPN'); PMASUK = g('L1.13.PORSI_PPN_MASUKAN'); TPPH = g('L1.13.TARIF_PPH')
KI, RK = FAS
for f_ in FAS: assert gs('L1.12.JENIS', ix(('f', f_))) == ATTR[('f', f_)]['L1.12.JENIS']
assert gs('L1.12.JENIS', ix(('f', KI))) == 'BERJANGKA' and gs('L1.12.JENIS', ix(('f', RK))) == 'REVOLVER'

O = dict(kas=sa('L1.15.KAS'), piut={c: sa('L1.14.PIUTANG', ix(('c', c))) for c in C},
         ckpn={c: sa('L1.14.CKPN_SALDO', ix(('c', c))) for c in C},
         bahan=sum(sa('L2.E3.SALDO_BAHAN', ix(('m', m))) for m in M), wip=sum(sa('L2.E3.SALDO_WIP', ix(('p', p))) for p in P),
         fg=sum(sa('L2.E3.SALDO_JADI', ix(('p', p))) for p in P), ikv=sa('L2.E3.SALDO_IKUTAN', ix(('b', IKB))),
         prepaid=pre0, akrual=sa('L1.12.AKRUAL'), provisi=sa('L1.12.PROVISI'), ub=sa('L1.14.UTANG_BAHAN'), ul=sa('L1.14.UTANG_LAIN'),
         gaji={k: sa('L1.9.UTANG_GAJI', ix(('k', k))) for k in K}, bpjs={k: sa('L1.9.UTANG_BPJS', ix(('k', k))) for k in K},
         thr={k: sa('L1.9.UTANG_THR', ix(('k', k))) for k in K}, bonus={k: sa('L1.9.UTANG_BONUS', ix(('k', k))) for k in K},
         imbalan=sa('L1.9.LIAB_IMBALAN'), ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'), dt=sa('L1.13.PAJAK_TANGGUHAN_SALDO'),
         modal=sa('L1.13.MODAL'), sl=sa('L1.13.SALDO_LABA'), oci=sa('L1.13.AKUM_OCI'),
         ki=sa('L1.12.PINJAMAN', ix(('f', KI))), rk=sa('L1.12.PINJAMAN', ix(('f', RK))),
         fa=sum(AS[a]['h0'] - AS[a]['ak0'] for a in A), adp=sum(sa('L1.11.ADP', ix(('a', a))) for a in A),
         rou=sa('L1.12.ROU', ql), liab_sewa=sa('L1.12.LIAB_SEWA', ql))
O['mka'] = sum(O['piut'].values()) - sum(O['ckpn'].values()) + O['bahan'] + O['wip'] + O['fg'] + O['ikv'] + O['prepaid']
O['mkl'] = (O['ub'] + O['ul'] + O['akrual'] + sum(O['thr'].values()) + sum(O['gaji'].values()) + sum(O['bpjs'].values())
            + sum(O['bonus'].values()) + O['imbalan'] + O['pph'] + O['ppn'] + O['provisi'])
O['aset'] = O['kas'] + O['mka'] + O['fa'] + O['adp'] + O['rou'] + O['dt']
O['liab'] = O['mkl'] + O['ki'] + O['rk'] + O['liab_sewa']
O['ek'] = O['modal'] + O['sl'] + O['oci']

R = {}
st = dict(kas=O['kas'], piut=dict(O['piut']), ckpn=dict(O['ckpn']), akr=O['akrual'], ub=O['ub'], ul=O['ul'], imb=O['imbalan'],
          ppn=O['ppn'], pph=O['pph'], ki=O['ki'], rk=O['rk'], modal=O['modal'], sl=O['sl'], dt=O['dt'], prov=O['provisi'],
          ug=dict(O['gaji']), ubp=dict(O['bpjs']), lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0))
prev = dict(mka=O['mka'], mkl=O['mkl'])
for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]
    rev = {}
    for p in P:
        for c in C:
            q = ix(('p', p), ('c', c))
            v = vol(p, c, t); h = g('L2.E3.HARGA', t, q) * (1 + SK['SKEN_HARGA'][t]); kot = v * h
            pot = kot * g('L2.E3.DISKON_PCT', t, q); kl = kot * g('L2.E3.KLAIM_PCT', t, q); ret = g('L2.E3.RETUR_PCT', t, q) * (kot - pot)
            rev[(p, c)] = dict(v=v, h=h, kot=kot, pot=pot, kl=kl, ret=ret, neto=kot - pot - kl - ret)
    neto_c = {c: sum(rev[(p, c)]['neto'] for p in P) for c in C}
    pd_ik = IK[t]['pdpt']
    pend = sum(neto_c.values()) + pd_ik
    hpp_p = sum(CO[t][p]['hpp'] for p in P); afk = sum(CO[t][p]['afk'] for p in P); idle = CO[t]['_']['idle']
    hpp_ik = IK[t]['hpp']
    hpp = hpp_p + idle + afk + hpp_ik
    vol_c = {c: sum(rev[(p, c)]['v'] for p in P) for c in C}
    kirim = sum(vol_c[c] * g('L1.8.KIRIM_UNIT', t, ix(('c', c))) for c in C)
    komisi = sum(neto_c[c] * g('L1.8.KOMISI_PCT', t, ix(('c', c))) for c in C)
    promosi = g('L1.8.PROMOSI_DASAR', t) * I
    listing = sum(g('L1.8.LISTING', t, ix(('c', c))) for c in C)
    olah_ik = IK[t]['olah']
    pk = {c: g('L1.13.PORSI_KENA_PPN', t, ix(('c', c))) for c in C}
    piut = {c: neto_c[c] * (1 + pk[c] * TPPN) * g('L1.14.DSO', t, ix(('c', c))) / D for c in C}
    ckpn = {c: piut[c] * g('L1.14.CKPN_PCT', t, ix(('c', c))) for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == 'JUAL') + (LS[t]['peny'] if SEWA_TUJ == 'JUAL' else 0)
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + olah_ik
    ga = {id_: g(id_, t, ix(('d', DEPT))) * I for id_ in GA_ID}
    ga_tot = sum(ga.values())
    peny_umum = sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == 'UMUM') + (LS[t]['peny'] if SEWA_TUJ == 'UMUM' else 0)
    imbal = g('L1.9.IMBALAN_KERJA', t); pesangon = g('L1.9.BAYAR_PESANGON', t) if t in ISI.get(('L1.9.BAYAR_PESANGON', ''), {}) else F(0)
    ukur = g('L1.9.UKUR_ULANG', t) if t in ISI.get(('L1.9.UKUR_ULANG', ''), {}) else F(0)
    jasa = g('L1.18.BIAYA_BERSAMA', t) * g('L1.18.PORSI_ENTITAS', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + imbal + PP[t]['amort'] + jasa
    laba_lepas = sum(FA[t][a]['laba'] for a in A)
    lain_in = g('L1.15.LAIN_LAIN', t) if t in ISI.get(('L1.15.LAIN_LAIN', ''), {}) else F(0)
    prov_beban = g('L1.12.PROVISI_BEBAN', t)
    lain = laba_lepas + lain_in - prov_beban
    ebit = pend - hpp - bj - bu + lain
    peny_tot = sum(FA[t][a]['peny'] for a in A) + LS[t]['peny']
    bunga_ki = st['ki'] * g('L1.12.BUNGA_PCT', t, ix(('f', KI))) / 12
    bunga_rk = st['rk'] * g('L1.12.BUNGA_PCT', t, ix(('f', RK))) / 12
    pdpt_bunga = g('L1.15.PDPT_BUNGA', t) if t in ISI.get(('L1.15.PDPT_BUNGA', ''), {}) else F(0)
    keu = bunga_ki + bunga_rk + LS[t]['bunga'] - pdpt_bunga
    lsp = ebit - keu
    kor = g('L1.13.KOREKSI', t) if t in ISI.get(('L1.13.KOREKSI', ''), {}) else F(0)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += kor
    pkp = st['lsp_ytd'] + st['kor_ytd'] - g('L1.13.RUGI_FISKAL_AWAL', t)
    pph_ytd = max(F(0), pkp) * TPPH
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    dt_akhir = g('L1.13.PAJAK_TANGGUHAN_SALDO', t) if ('L1.13.PAJAK_TANGGUHAN_SALDO', '') in ISI else st['dt']
    pt = st['dt'] - dt_akhir
    lb = lsp - pph - pt
    oci = -ukur
    # PPN (K-80..K-82)
    ppn_k = sum(neto_c[c] * pk[c] for c in C) * TPPN + pd_ik * TPPN
    beli_b = sum(BH[t][m]['beli_rp'] for m in M)
    pool_tunai = sum(CO[t]['_']['pool'][g_] for g_ in POOL_DASAR_ID) + CO[t]['_']['gerak_tot']
    energi = sum(EN[t][p]['tot'] for p in P)
    dasar_lain = ga_tot + pool_tunai + energi + kirim + promosi + listing + olah_ik
    capex = sum(FA[t][a]['capex'] for a in A)
    ppn_m = (beli_b + dasar_lain + capex) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph25 = g('L1.13.PPH25', t) if t in ISI.get(('L1.13.PPH25', ''), {}) else F(0)
    pph29 = g('L1.13.BAYAR_PPH29', t) if t in ISI.get(('L1.13.BAYAR_PPH29', ''), {}) else F(0)
    pph_akhir = st['pph'] + pph - pph25 - pph29
    # modal kerja (K-90..K-96)
    ub = beli_b * (1 + TPPN * PMASUK) * g('L1.14.DPO_BAHAN', t) / D
    ul = dasar_lain * (1 + TPPN * PMASUK) * g('L1.14.DPO_LAIN', t) / D
    akr = (ga_tot + pool_tunai + energi) * g('L1.12.HARI_AKRUAL', t) / D
    imb = st['imb'] + imbal - pesangon + ukur
    prov = st['prov'] + prov_beban - g('L1.12.PROVISI_PAKAI', t)
    pers_b = sum(BH[t][m]['ev'] for m in M); pers_w = sum(CO[t][p]['wip1'] for p in P); pers_j = sum(CO[t][p]['fg1'] for p in P)
    pers_i = IK[t]['ev']
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    um_pel = sum(g('L1.14.UM_PELANGGAN', t, ix(('c', c))) for c in C); um_pem = g('L1.14.UM_PEMASOK', t)
    mka = sum(piut.values()) - sum(ckpn.values()) + pers_b + pers_w + pers_j + pers_i + um_pem + PP[t]['akhir']
    mkl = ub + ul + um_pel + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + prov
    # arus kas (K-103)
    op = lb + peny_tot + pt - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl']) - ukur
    hasil = sum(FA[t][a]['hasil'] for a in A)
    inv = hasil - capex
    cair = sum(g('L1.12.CAIR', t, ix(('f', f_))) for f_ in FAS)
    angs = g('L1.12.ANGSURAN', t, ix(('f', KI))) if t in ISI.get(('L1.12.ANGSURAN', ix(('f', KI))), {}) else F(0)
    setor_modal = g('L1.13.SETOR_MODAL', t)
    dividen = g('L1.13.DIVIDEN', t) if t in ISI.get(('L1.13.DIVIDEN', ''), {}) else F(0)
    fin0 = cair - angs - LS[t]['pokok'] + setor_modal - dividen
    kas_pre = st['kas'] + op + inv + fin0
    KAS_MIN = g('L1.12.KAS_MIN', t); PLAFON = g('L1.12.PLAFON', t, ix(('f', RK)))
    if kas_pre < KAS_MIN: rv = min(KAS_MIN - kas_pre, PLAFON - st['rk'])
    else: rv = -min(kas_pre - KAS_MIN, st['rk'])
    fin = fin0 + rv
    kas = kas_pre + rv
    # kas metode langsung (pemeriksaan independen)
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['upah_hb'] - (SD[t][k]['ug'] - st['ug'][k]) +
                  SD[t][k]['bpjs'] - (SD[t][k]['ub'] - st['ubp'][k]) + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    masuk = (sum(neto_c[c] * (1 + pk[c] * TPPN) for c in C) - (sum(piut.values()) - sum(st['piut'].values()))
             + pd_ik * (1 + TPPN) + hasil + pdpt_bunga + lain_in + max(F(0), rv))
    keluar = (beli_b * (1 + TPPN * PMASUK) - (ub - st['ub']) + dasar_lain * (1 + TPPN * PMASUK) - (ul - st['ul']) - (akr - st['akr'])
              + komisi + sdm_kas + pesangon + PP[t]['bayar'] + capex * (1 + TPPN * PMASUK) + LS[t]['bayar'] + jasa
              + bunga_ki + bunga_rk + angs + setor + pph25 + pph29 + dividen + max(F(0), -rv))
    kas_langsung = st['kas'] + masuk - keluar
    fa_h = sum(FA[t][a]['h'] for a in A); fa_ak = sum(FA[t][a]['ak'] for a in A); adp = sum(FA[t][a]['adp'] for a in A)
    ki = st['ki'] + g('L1.12.CAIR', t, ix(('f', KI))) - angs; rk = st['rk'] + rv
    sl = st['sl'] + lb - dividen
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + dt_akhir
    liab = mkl + ki + rk + LS[t]['liab']
    ek = st['modal'] + setor_modal + sl + O['oci']
    R[t] = dict(rev=rev, neto_c=neto_c, pd_ik=pd_ik, pend=pend, hpp_p=hpp_p, idle=idle, afk=afk, hpp_ik=hpp_ik, hpp=hpp,
                vol_c=vol_c, kirim=kirim, komisi=komisi, promosi=promosi, listing=listing, olah_ik=olah_ik, piut=piut,
                ckpn=ckpn, ckpn0=sum(st['ckpn'].values()), piut0=sum(st['piut'].values()), bck=bck, peny_jual=peny_jual,
                bj=bj, ga=ga, ga_tot=ga_tot, peny_umum=peny_umum, imbal=imbal, pesangon=pesangon, jasa=jasa, bu=bu,
                laba_lepas=laba_lepas, lain_in=lain_in, prov_beban=prov_beban, lain=lain, ebit=ebit,
                peny_tot=peny_tot, ebitda=ebit + peny_tot, bunga_ki=bunga_ki, bunga_rk=bunga_rk, pdpt_bunga=pdpt_bunga,
                keu=keu, lsp=lsp, kor=kor, pkp=pkp, pph_ytd=pph_ytd, pph=pph, pt=pt, dt=dt_akhir, lb=lb, oci=oci,
                ppn_k=ppn_k, beli_b=beli_b, pool_tunai=pool_tunai, energi=energi,
                dasar_lain=dasar_lain, capex=capex, ppn_m=ppn_m, setor=setor, ppn_awal=st['ppn'], ppn_akhir=ppn_akhir,
                pph25=pph25, pph29=pph29, pph_awal=st['pph'], pph_akhir=pph_akhir, ub=ub, ul=ul, akr=akr, imb=imb, prov=prov,
                pers_b=pers_b, pers_w=pers_w, pers_j=pers_j, pers_i=pers_i, thr=thr, bon=bon, ug=ug, ubp=ubp, mka=mka, mkl=mkl,
                mka0=prev['mka'], mkl0=prev['mkl'], op=op, hasil=hasil, inv=inv, cair=cair, angs=angs, dividen=dividen,
                fin0=fin0, kas_pre=kas_pre, rv=rv, fin=fin, kas0=st['kas'], kas=kas, kas_langsung=kas_langsung,
                fa_h=fa_h, fa_ak=fa_ak, adp=adp, ki=ki, rk=rk, sl=sl, sl0=st['sl'], aset=aset, liab=liab, ek=ek,
                rou=LS[t]['rou'], liab_sewa=LS[t]['liab'], prepaid=PP[t]['akhir'], ki0=st['ki'], rk0=st['rk'],
                sdm_kas=sdm_kas, imb0=st['imb'], KAS_MIN=KAS_MIN, PLAFON=PLAFON, setor_modal=setor_modal)
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, ki=ki, rk=rk, sl=sl,
              dt=dt_akhir, prov=prov, modal=st['modal'] + setor_modal,
              ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K})
    prev = dict(mka=mka, mkl=mkl)

# ------------------------------------------------------------------ pemeriksaan sendiri
# Revisi 11: biaya konversi yang diserap ke produk (K-34; bagian O, akun BIAYA_DISERAP), arus sebulan tanpa tanda
DISERAP = {}
for t in T:
    d = dict(upah=sum(CO[t][p]['upah'] for p in P), energi=sum(CO[t][p]['en'] for p in P), ovh_alok=sum(CO[t][p]['ovh_alok'] for p in P),
             ovh_gerak=sum(CO[t][p]['ovh_gerak'] for p in P))
    d['tot'] = sum(d.values())
    DISERAP[t] = d

def periksa():
    out = [('pembuka', 'aset - liab - ekuitas', O['aset'] - O['liab'] - O['ek']), ('pembuka', 'tb_awal jumlah', sum(TB0.values()))]
    for t in T:
        x = R[t]
        out.append((t, 'aset - liab - ekuitas', x['aset'] - x['liab'] - x['ek']))
        out.append((t, 'kas tidak langsung - kas langsung', x['kas'] - x['kas_langsung']))
        out.append((t, 'kas awal + arus kas bersih - kas akhir', x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']))
        for p in P:
            rr = PR[t][p]
            out.append((t, f'unit keluar tahap terakhir = produksi {p}', [rr['uout'][s] for s in S if lewat(p, s)][-1] - rr['prod']))
            seq = [s for s in S if lewat(p, s)]
            for s1, s2 in zip(seq, seq[1:]):
                out.append((t, f'alur massa {p} {s1}->{s2}', rr['uout'][s1] - rr['uin'][s2]))
            out.append((t, f'mutasi barang jadi unit {p}', rr['awal'] + rr['prod'] - rr['jual'] - rr['hapus'] - rr['akhir']))
            c = CO[t][p]
            out.append((t, f'mutasi barang jadi Rp {p}', c['fg0'] + c['sel'] - c['hpp'] - c['afk'] - c['fg1']))
        for m in M:
            h = BH[t][m]
            out.append((t, f'mutasi bahan {m}', h['sv'] + h['beli_rp'] - h['use_rp'] - h['ev']))
            out.append((t, f'biaya bahan per produk = pemakaian Rp {m}', sum(CO[t][p]['bahan_m'][m] for p in P) - h['use_rp']))
        out.append((t, 'kredit ikutan - nilai masuk persediaan ikutan', sum(KREDIT[t].values()) - IK[t]['masuk']))
        c_ = CO[t]['_']
        out.append((t, 'pool dasar - (alokasi + menganggur)', sum(c_['pool'].values()) - sum(CO[t][p]['ovh_alok'] for p in P) - c_['idle']))
        out.append((t, 'gerak - alokasi gerak', c_['gerak_tot'] - sum(CO[t][p]['ovh_gerak'] for p in P)))
        out.append((t, 'SDM langsung - upah produk', SD[t]['LANGSUNG']['tot'] - sum(CO[t][p]['upah'] for p in P)))
        x = R[t]
        out.append((t, 'saldo PPN mutasi', x['ppn_awal'] + x['ppn_k'] - x['ppn_m'] - x['setor'] - x['ppn_akhir']))
    # revisi 11: kontrol akun BIAYA_DISERAP dari arah kedua, dan hubungannya dengan beban pokok serta persediaan (bagian O)
    kum = F(0)
    for t in T:
        c_ = CO[t]['_']; x = R[t]
        out.append((t, 'biaya diserap - (SDM langsung + energi + sepuluh pool - menganggur)', DISERAP[t]['tot']
                    - (SD[t]['LANGSUNG']['tot'] * g('L2.E3.PORSI_BERSAMA', t) + x['energi'] + sum(c_['pool'].values()) + c_['gerak_tot'] - c_['idle'])))
        kum += x['hpp_p'] + x['afk'] + x['hpp_ik'] - sum(CO[t][p]['bahan'] for p in P) - DISERAP[t]['tot']
        naik = (x['pers_w'] + x['pers_j'] + x['pers_i']) - sum(TB0.get(a_, F(0)) for a_ in ('PERS_WIP', 'PERS_JADI', 'PERS_IKUTAN'))
        out.append((t, 'HPP + AFKIR + HPP_IKUTAN - (bahan + biaya diserap - kenaikan WIP, jadi, ikutan)', kum + naik))
    return out

if __name__ == '__main__':
    for t in T:
        x = R[t]; cap = CAP[t]
        print('==', t, 'hk', cap['hk'])
        print(' prod', {p: round(float(PR[t][p]['prod']), 3) for p in P})
        print(' uin', {p: [round(float(PR[t][p]['uin'][s]), 1) for s in S] for p in P})
        print(' rend', {p: [round(float(REND[t][p][s]), 5) for s in S] for p in P})
        print(' util', {s: round(float(cap['util'][s]), 4) for s in S}, 'penentu', cap['penentu'], 'fs', round(float(cap['fs']), 6))
        print(' shift', cap['shift'], 'kurang', {s: round(float(v), 2) for s, v in cap['kurang'].items() if v})
        for p in P:
            c = CO[t][p]
            print('  ', p, 'bahan', rnd(c['bahan']), 'upah', rnd(c['upah']), 'en', rnd(c['en']), 'ovh', rnd(c['ovh']),
                  'kredit', rnd(c['kredit']), 'cpp', round(float(c['cpp']), 2))
        k = IK[t]
        print('   ikutan bentuk', round(float(k['bentuk']), 3), 'jual', round(float(k['ju']), 3), 'akhir', round(float(k['eu']), 3))
        for m in M:
            h = BH[t][m]
            print('  ', m, 'pakai', round(float(h['use']), 2), 'beli', round(float(h['beli']), 2), 'avg', round(float(h['avg']), 2))
        print(' pend', rnd(x['pend']), 'hpp', rnd(x['hpp']), 'idle', rnd(x['idle']), 'bj', rnd(x['bj']), 'bu', rnd(x['bu']),
              'ebit', rnd(x['ebit']), 'lb', rnd(x['lb']))
        print(' kas', rnd(x['kas']), 'op', rnd(x['op']), 'rv', rnd(x['rv']), 'rk', rnd(x['rk']), 'ppn', rnd(x['ppn_akhir']),
              'pph', rnd(x['pph_akhir']))
    bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
    print('periksa: selisih tidak nol =', bad)
