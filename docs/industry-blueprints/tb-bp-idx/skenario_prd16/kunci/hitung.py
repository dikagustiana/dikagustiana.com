# Hitung tangan KUNCI PRD-16 (penyusun kunci), langsung dari KEBIJAKAN.md PRD-16 dan masukan/ yang sudah ditetapkan.
# Tidak membaca registry, mesin, paket, tertutup, atau keluaran mesin. Presisi penuh (Fraction); pembulatan hanya saat menulis.
# Lapis umum disesuaikan dari pola skenario_prd01/hitung.py (dibaca ulang butir per butir, terutama yang bertanda †);
# bagian B-E (harga acuan, rute, rendemen, scrap tiga tahap, shift, kontrak progres) ditulis baru.
import csv, math
from fractions import Fraction as F

OUT = '/home/claude/backtest/PRD-16'
MAS = OUT + '/masukan'

def rd(path): return list(csv.DictReader(open(path, encoding='utf-8')))

# ------------------------------------------------------------------ baca masukan
PER = rd(MAS + '/periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ANG = rd(MAS + '/anggota.csv')
def mem(d): return [r['anggota'] for r in ANG if r['dimensi'] == d]
P, C, S, M, B, J, G = mem('p'), mem('c'), mem('s'), mem('m'), mem('b'), mem('j'), mem('g')
K, A, FAS = mem('k'), mem('a'), mem('f')
DEPT = mem('d')[0]; SEWA = mem('l')[0]
S_FUR, S_MILL, S_SLIT, S_FAB = S          # urutan dari hulu (bagian P)
P_BAT, P_LEM, P_STR = P
C_DIS, C_PRO = C
M_BIL, M_COIL, M_PLAT, M_KAWAT, M_KEM = M
B0 = B[0]
J_GAS, J_LIS = J

ISI = {}
for r in rd(MAS + '/isian.csv'):
    ISI.setdefault((r['id'], r['indeks']), {})[r['periode']] = r['nilai']
def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())
def raw(id_, idx='', t=None):
    d = ISI.get((id_, idx))
    if not d: return None
    if t is not None and t in d: return d[t]
    if '*' in d: return d['*']
    return None
def v(id_, idx='', t=None):
    x = raw(id_, idx, t)
    if x is None or x == '': return F(0)
    return F(x)
def s_(id_, idx='', t=None):
    x = raw(id_, idx, t); return x if x is not None else ''
SA = {}
for r in rd(MAS + '/saldo_awal.csv'): SA[(r['id'], r['indeks'])] = F(r['nilai'])
def sa(id_, idx=''): return SA.get((id_, idx), F(0))
TB0 = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}

# ------------------------------------------------------------------ util
def ti(t): return T.index(t)
def nxt_t(i): return T[i + 1] if i < len(T) - 1 else T[i]     # K-03
def fmt(x, d=2):
    s = f"{float(F(x)):,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())
def mi(ym):
    y, m = ym.split('-'); return int(y) * 12 + int(m) - 1

# ------------------------------------------------------------------ kalender, indeks, skenario (K-05, K-07, K-08)
HK = {t: DAYS[t] - v('L1.1.HARI_LIBUR', '', t) for t in T}
IINF, IUPAH = {}, {}
a_, b_ = F(1), F(1)
for t in T:
    a_ *= 1 + v('L1.1.INFLASI', '', t); b_ *= 1 + v('L1.1.NAIK_UPAH', '', t); IINF[t] = a_; IUPAH[t] = b_
SK = {t: dict(vol=v('L1.17.SKEN_VOL', '', t), harga=v('L1.17.SKEN_HARGA', '', t), bahan=v('L1.17.SKEN_BAHAN', '', t),
              energi=v('L1.17.SKEN_ENERGI', '', t), upah=v('L1.17.SKEN_UPAH', '', t)) for t in T}

# ------------------------------------------------------------------ parameter engine dari lapis khusus
LEWAT = {(p, s): s_('L2.E3.TIDAK_LEWAT', ix(p=p, s=s)).upper() != 'YA' for p in P for s in S}
def rend(p, s):                         # K-20a, K-21
    if not LEWAT[(p, s)]: return F(1)
    if s == S_FUR:
        x = raw('L3.PRD16.SCALE_LOSS', ix(p=p)); return F(1) - F(x) if x not in (None, '') else F(1)
    idm = {S_MILL: 'L3.PRD16.REND_MILL', S_SLIT: 'L3.PRD16.REND_SLIT', S_FAB: 'L3.PRD16.REND_FAB'}[s]
    x = v(idm, ix(p=p)); return x if x != 0 else F(1)
JMU_ID = {S_FUR: 'L3.PRD16.JAM_FURNACE', S_MILL: 'L3.PRD16.JAM_MILL', S_SLIT: 'L3.PRD16.JAM_SLIT', S_FAB: 'L3.PRD16.JAM_LAS'}
def jmu(p, s): return v(JMU_ID[s], ix(p=p)) if LEWAT[(p, s)] else F(0)
def jou(p, s): return v('L3.PRD16.JAM_ORANG_TAHAP', ix(p=p, s=s)) if LEWAT[(p, s)] else F(0)
HENTI = {S_FUR: v('L3.PRD16.HENTI_FURNACE'), S_MILL: v('L3.PRD16.HENTI_MILL'), S_SLIT: v('L3.PRD16.HENTI_SLIT'), S_FAB: v('L3.PRD16.HENTI_FAB')}
KOEF_ID = {S_MILL: 'L3.PRD16.KOEF_SCRAP_MILL', S_SLIT: 'L3.PRD16.KOEF_SCRAP_SLIT', S_FAB: 'L3.PRD16.KOEF_SCRAP_FAB'}
def koef(p, s): return v(KOEF_ID[s], ix(p=p)) if (s in KOEF_ID and LEWAT[(p, s)]) else F(0)
LINI = {s: v('L2.E3.LINI', ix(s=s)) for s in S}
SHIFT = {s: v('L2.E3.SHIFT', ix(s=s)) for s in S}
JAMSHIFT = {s: v('L2.E3.JAM_SHIFT', ix(s=s)) for s in S}
BASIS = {s: s_('L2.E3.BASIS_UPAH', ix(s=s)) for s in S}
SHIFT_CAD = {s: v('L2.E3.SHIFT_CADANGAN', ix(s=s)) for s in S}
BIAYA_SHIFT_DASAR = {s: v('L2.E3.BIAYA_SHIFT_DASAR', ix(s=s)) for s in S}
TARIF_BORONG = {s: v('L2.E3.TARIF_BORONG', ix(s=s)) for s in S}
TARIF_JAM = v('L1.9.TARIF_JAM_HARIAN')
KAPN = v('L3.PRD16.KAP_NORMAL_L3')

def hdaftar(p, c, t):                  # K-10a
    acuan = v('L3.PRD16.HARGA_ACUAN', ix(p=p), t); premi = v('L3.PRD16.PREMI_HARGA', ix(p=p, c=c))
    fak = 1 - v('L3.PRD16.PORSI_PENDEK', ix(p=p)) * v('L3.PRD16.DISKON_PENDEK', ix(p=p)) \
            - (1 - v('L3.PRD16.PORSI_GRADE_A', ix(p=p))) * v('L3.PRD16.DISKON_GRADE_B', ix(p=p))
    return (acuan + premi) * fak

NILAI_KONTRAK = {C_PRO: v('L3.PRD16.NILAI_KONTRAK')}
PCT_SELESAI = {t: {C_PRO: v('L3.PRD16.PCT_SELESAI', '', t)} for t in T}

# ------------------------------------------------------------------ rencana barang jadi (K-23) + alur massa (K-21)
VOL = {(p, c): [v('L2.E3.VOL_JUAL', ix(p=p, c=c), t) * (1 + SK[t]['vol']) for t in T] for p in P for c in C}
jual = {p: [sum(VOL[(p, c)][i] for c in C) for i in range(len(T))] for p in P}
PR = {t: {} for t in T}
for p in P:
    awal = sa('L2.E3.STOK_JADI_UNIT', ix(p=p))
    dioj = v('L3.PRD16.HARI_STOK_JADI', ix(p=p)); hps = v('L3.PRD16.SUSUT_OPNAME', ix(p=p))
    for i, t in enumerate(T):
        nxt = jual[p][i + 1] if i < len(T) - 1 else jual[p][i]
        target = nxt * dioj / DAYS[t]
        hapus = awal * hps
        prod = max(F(0), jual[p][i] + target + hapus - awal)
        akhir = awal + prod - jual[p][i] - hapus
        uin, uout = {}, {}
        x = prod
        for s in reversed(S):
            if LEWAT[(p, s)]:
                uout[s] = x; uin[s] = x / rend(p, s); x = uin[s]
            else:
                uout[s] = F(0); uin[s] = F(0)
        pertama = next(s for s in S if LEWAT[(p, s)])
        ik = {s: uin[s] * koef(p, s) for s in S}
        susut = {s: uin[s] - uout[s] - ik[s] for s in S}
        PR[t][p] = dict(awal=awal, jual=jual[p][i], target=target, hapus=hapus, prod=prod, akhir=akhir, nxt=nxt, dioj=dioj, hps=hps,
                        uin=uin, uout=uout, ik=ik, ik_tot=sum(ik.values()), susut=susut, pertama=pertama, input=uin[pertama])
        awal = akhir

# ------------------------------------------------------------------ jam, utilisasi, shift tambahan (K-20, K-22, K-22a, K-31)
CAP = {}
for t in T:
    hk = HK[t]
    jps = {s: hk * JAMSHIFT[s] * LINI[s] * (1 - HENTI[s]) for s in S}
    avail = {s: SHIFT[s] * jps[s] for s in S}
    jm_s = {s: sum(PR[t][p]['uin'][s] * jmu(p, s) for p in P) for s in S}
    jo_s = {s: sum(PR[t][p]['uin'][s] * jou(p, s) for p in P) for s in S}
    util = {s: (jm_s[s] / avail[s] if avail[s] else F(0)) for s in S}
    umax = max(util.values())
    fs = min(F(1), umax / KAPN)
    kurang = {s: max(F(0), jm_s[s] - avail[s]) for s in S}
    shift_buka = {s: (min(int(SHIFT_CAD[s]), math.ceil(kurang[s] / jps[s])) if (SHIFT_CAD[s] and jps[s]) else 0) for s in S}
    biaya_shift = {s: shift_buka[s] * BIAYA_SHIFT_DASAR[s] * IUPAH[t] * (1 + SK[t]['upah']) for s in S}
    efektif = {s: avail[s] + shift_buka[s] * jps[s] for s in S}
    jm_p = {p: sum(PR[t][p]['uin'][s] * jmu(p, s) for s in S) for p in P}
    jo_p = {p: sum(PR[t][p]['uin'][s] * jou(p, s) for s in S) for p in P}
    CAP[t] = dict(hk=hk, jps=jps, avail=avail, jm_s=jm_s, jo_s=jo_s, util=util, umax=umax, fs=fs, kurang=kurang,
                  shift=shift_buka, biaya_shift=biaya_shift, efektif=efektif, jm_p=jm_p, jo_p=jo_p,
                  jm_tot=sum(jm_p.values()), jo_tot=sum(jo_p.values()))

# ------------------------------------------------------------------ produk ikutan (K-23a, K-23b, K-15)
IK = {t: {} for t in T}
for b in B:
    su, sv = sa('L2.E3.STOK_IKUTAN_UNIT', ix(b=b)), sa('L2.E3.SALDO_IKUTAN', ix(b=b))
    olah_pct = v('L3.PRD16.BIAYA_OLAH_IKUTAN', ix(b=b)); dio = v('L2.E3.DIO_IKUTAN', ix(b=b))
    for i, t in enumerate(T):
        harga = v('L3.PRD16.HARGA_IKUTAN_L3', ix(b=b), t) * (1 + SK[t]['harga'])
        nrv = harga * (1 - olah_pct)
        per_p = {p: PR[t][p]['ik_tot'] for p in P}
        bentuk = sum(per_p.values())
        bentuk_n = sum(PR[nxt_t(i)][p]['ik_tot'] for p in P)
        masuk = bentuk * nrv
        target = bentuk_n * dio / DAYS[t]
        ju = max(F(0), su + bentuk - target)
        avg = (sv + masuk) / (su + bentuk) if (su + bentuk) else F(0)
        hpp = ju * avg
        pdpt = ju * harga
        olah = pdpt * olah_pct
        IK[t][b] = dict(su=su, sv=sv, harga=harga, nrv=nrv, olah_pct=olah_pct, dio=dio, per_p=per_p, bentuk=bentuk, bentuk_n=bentuk_n,
                        masuk=masuk, target=target, ju=ju, avg=avg, hpp=hpp, pdpt=pdpt, olah=olah, eu=su + bentuk - ju, ev=sv + masuk - hpp)
        su, sv = su + bentuk - ju, sv + masuk - hpp
KREDIT = {t: {p: PR[t][p]['ik_tot'] * IK[t][B0]['nrv'] for p in P} for t in T}

# ------------------------------------------------------------------ bahan (K-24..K-27)
RESEP_MASUK_ID = {M_BIL: 'L3.PRD16.RESEP_BILLET', M_COIL: 'L3.PRD16.RESEP_COIL', M_PLAT: 'L3.PRD16.RESEP_PLAT'}
RESEP_KELUAR_ID = {M_KAWAT: 'L3.PRD16.KAWAT_TON', M_KEM: 'L3.PRD16.KEMASAN_TON'}
def pakai_qty(t, p, m):
    r = PR[t][p]
    if m in RESEP_MASUK_ID:
        return r['input'] * v(RESEP_MASUK_ID[m], ix(p=p)) * (1 - v('L3.PRD16.ULANG_FAB', ix(p=p)))
    return r['prod'] * v(RESEP_KELUAR_ID[m], ix(p=p))
HARGA_ID = {M_BIL: 'L3.PRD16.HARGA_BILLET', M_COIL: 'L3.PRD16.HARGA_COIL', M_PLAT: 'L3.PRD16.HARGA_PLAT',
            M_KAWAT: 'L3.PRD16.HARGA_KAWAT', M_KEM: 'L3.PRD16.HARGA_KEMASAN'}
def harga_bahan(m, t):                 # K-25
    lot = v('L3.PRD16.POTONGAN_LOT', ix(m=m))
    if 1 - lot == 0: return F(0)
    return v(HARGA_ID[m], '', t) / (1 - lot) * (1 + SK[t]['bahan'])
USE = {t: {(p, m): pakai_qty(t, p, m) for p in P for m in M} for t in T}
BH = {t: {} for t in T}
for m in M:
    sq, sv = sa('L2.E3.STOK_UNIT', ix(m=m)), sa('L2.E3.SALDO_BAHAN', ix(m=m))
    for i, t in enumerate(T):
        dio = v('L3.PRD16.HARI_STOK_BAHAN', ix(m=m), t)
        use = sum(USE[t][(p, m)] for p in P)
        use_n = sum(USE[nxt_t(i)][(p, m)] for p in P)
        target = use_n * dio / DAYS[t]
        beli = max(F(0), use + target - sq)
        h = harga_bahan(m, t)
        beli_rp = beli * h
        avg = (sv + beli_rp) / (sq + beli) if (sq + beli) else F(0)
        use_rp = use * avg
        BH[t][m] = dict(sq=sq, sv=sv, dio=dio, use=use, use_n=use_n, target=target, beli=beli, h=h, beli_rp=beli_rp,
                        avg=avg, use_rp=use_rp, eq=sq + beli - use, ev=sv + beli_rp - use_rp)
        sq, sv = sq + beli - use, sv + beli_rp - use_rp

# ------------------------------------------------------------------ aset tetap, sewa, prepaid (K-60..K-65)
AS = {}
for a in A:
    AS[a] = dict(tuj=s_('L1.11.TUJUAN', ix(a=a)), umur=int(v('L1.11.UMUR', ix(a=a))), sisa=v('L1.11.NILAI_SISA', ix(a=a)),
                 tgl=s_('L1.11.TGL', ix(a=a)) or None, h0=sa('L1.11.HARGA', ix(a=a)), ak0=sa('L1.11.AKUM', ix(a=a)),
                 adp0=sa('L1.11.ADP', ix(a=a)), siap=s_('L1.11.BULAN_SIAP', ix(a=a)) or None, lepas=s_('L1.11.BULAN_LEPAS', ix(a=a)) or None)
FA = {t: {} for t in T}
for a in A:
    d0 = AS[a]
    harga, akum, adp = d0['h0'], d0['ak0'], d0['adp0']
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=v('L1.11.CAPEX', ix(a=a), t) if raw('L1.11.CAPEX', ix(a=a), t) else F(0),
                 peny=F(0), lepas_h=F(0), lepas_ak=F(0), hasil=F(0), laba=F(0), pindah=F(0))
        adp += d['capex']
        if d0['siap'] == t:
            d['pindah'] = adp; harga += adp; adp = F(0)
        if d0['lepas'] == t:
            d['hasil'] = v('L1.11.HASIL_JUAL', ix(a=a), t)
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum)
            harga, akum = F(0), F(0)
        else:
            start = d0['tgl'] if d0['tgl'] else d0['siap']
            if harga > 0 and start and mi(t) >= mi(start) and mi(t) < mi(start) + d0['umur']:
                d['peny'] = (harga - d0['sisa']) / d0['umur']
                akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=d0['tuj'])
        FA[t][a] = d
SEWA_TUJ = s_('L1.12.TUJUAN_SEWA', ix(l=SEWA)); SEWA_MULAI = s_('L1.12.MULAI_SEWA', ix(l=SEWA))
SEWA_MASA = int(v('L1.12.MASA_SEWA', ix(l=SEWA))); SEWA_DISK = v('L1.12.DISKONTO', ix(l=SEWA))
LS = {}
liab, rou = sa('L1.12.LIAB_SEWA', ix(l=SEWA)), sa('L1.12.ROU', ix(l=SEWA))
r_s = SEWA_DISK / 12
for t in T:
    bayar = v('L1.12.BAYAR_SEWA', ix(l=SEWA), t) if raw('L1.12.BAYAR_SEWA', ix(l=SEWA), t) else F(0)
    d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0), pv=F(0))
    if mi(t) >= mi(SEWA_MULAI) and mi(t) < mi(SEWA_MULAI) + SEWA_MASA:
        pv = bayar * (1 - (1 + r_s) ** (-SEWA_MASA)) / r_s * (1 + r_s)
        d['pv'] = pv
        if t == SEWA_MULAI:
            d['tambah'] = pv; liab += pv; rou += pv
        else:
            d['bunga'] = liab * r_s; liab += d['bunga']
        d['bayar'] = bayar; liab -= bayar
        d['peny'] = pv / SEWA_MASA; rou -= d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
    LS[t] = d
PP = {}
pre0 = sa('L1.12.PREPAID_SALDO'); MASA_MANFAAT = v('L1.12.MASA_MANFAAT'); SISA_MASA_AWAL = v('L1.12.SISA_MASA_AWAL')
cic0 = pre0 / (SISA_MASA_AWAL if SISA_MASA_AWAL else MASA_MANFAAT)
sisa0 = pre0; pre = pre0
for t in T:
    am0 = min(cic0, sisa0); sisa0 -= am0
    amort = am0
    for tb in T:
        vb = v('L1.12.PREPAID_BAYAR', '', tb) if raw('L1.12.PREPAID_BAYAR', '', tb) else F(0)
        if vb and mi(t) >= mi(tb) and mi(t) < mi(tb) + int(MASA_MANFAAT):
            amort += vb / MASA_MANFAAT
    bayar = v('L1.12.PREPAID_BAYAR', '', t) if raw('L1.12.PREPAID_BAYAR', '', t) else F(0)
    PP[t] = dict(awal=pre, bayar=bayar, amort=amort, am0=am0, akhir=pre + bayar - amort)
    pre = PP[t]['akhir']

# ------------------------------------------------------------------ SDM (K-50..K-58)
BULAN_THR = int(v('L1.9.BULAN_THR')); BULAN_BONUS = int(v('L1.9.BULAN_BONUS'))
TKES, BKES = v('L1.9.TARIF_KES'), v('L1.9.BATAS_KES')
TJHT, BJHT = v('L1.9.TARIF_JHT'), v('L1.9.BATAS_JHT')
TJKK, BJKK = v('L1.9.TARIF_JKK'), v('L1.9.BATAS_JKK')
TJKM, BJKM = v('L1.9.TARIF_JKM'), v('L1.9.BATAS_JKM')
TJP, BJP = v('L1.9.TARIF_JP'), v('L1.9.BATAS_JP')
def capd(x, batas): return min(x, batas) if batas else x     # batas kosong = tanpa batas (K-04)
HBG, HBB, HAKR = v('L1.9.HARI_BAYAR_GAJI'), v('L1.9.HARI_BAYAR_BPJS'), v('L1.12.HARI_AKRUAL')
SD = {t: {} for t in T}
thr_b = {k: sa('L1.9.UTANG_THR', ix(k=k)) for k in K}; bon_b = {k: sa('L1.9.UTANG_BONUS', ix(k=k)) for k in K}
for i, t in enumerate(T):
    nmon = int(t[-2:]); U = IUPAH[t] * (1 + SK[t]['upah'])
    for k in K:
        hc = v('L1.9.HC_DASAR', ix(k=k)) + v('L1.9.HC_KHUSUS', ix(k=k))
        dasar = (v('L1.9.GAJI_POKOK', ix(k=k)) + v('L1.9.TUNJANGAN', ix(k=k))) * U
        gaji = hc * dasar * (1 + v('L1.9.LEMBUR_PCT', ix(k=k)))
        harian = borong = shiftb = F(0)
        if k == 'LANGSUNG':   # K-52
            harian = sum(CAP[t]['jo_s'][s] for s in S if BASIS[s] == 'JAM') * TARIF_JAM * U
            borong = sum(sum(PR[t][p]['uout'][s] for p in P) * TARIF_BORONG[s] for s in S if BASIS[s] == 'BORONG') * U
            shiftb = sum(CAP[t]['biaya_shift'].values())
        upah_var = harian + borong
        upah_hb = upah_var + shiftb
        thr = hc * dasar * v('L1.9.FAKTOR_THR', ix(k=k)) / 12
        bon = hc * dasar * v('L1.9.FAKTOR_BONUS', ix(k=k)) / 12
        kes = hc * capd(dasar, BKES) * TKES; jht = hc * capd(dasar, BJHT) * TJHT; jkk = hc * capd(dasar, BJKK) * TJKK
        jkm = hc * capd(dasar, BJKM) * TJKM; jp = hc * capd(dasar, BJP) * TJP
        bpjs = kes + jht + jkk + jkm + jp
        thr_aw = thr_b[k]; thr_bayar = thr_aw + thr if nmon == BULAN_THR else F(0); thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]; bon_bayar = bon_aw + bon if nmon == BULAN_BONUS else F(0); bon_b[k] = bon_aw + bon - bon_bayar
        tot = gaji + upah_hb + thr + bon + bpjs
        ug = (gaji + upah_hb) * HBG / DAYS[t]
        ub = bpjs * HBB / DAYS[t]
        SD[t][k] = dict(hc=hc, dasar=dasar, gaji=gaji, harian=harian, borong=borong, shiftb=shiftb, upah_var=upah_var, upah_hb=upah_hb,
                        thr=thr, bon=bon, kes=kes, jht=jht, jkk=jkk, jkm=jkm, jp=jp, bpjs=bpjs, tot=tot, ug=ug, ub=ub, thr_aw=thr_aw,
                        thr_bayar=thr_bayar, thr_ak=thr_b[k], bon_ak=bon_b[k], bon_bayar=bon_bayar)

# ------------------------------------------------------------------ biaya produksi (K-28..K-35)
GAS_EF = {t: {p: (v('L3.PRD16.GAS_TON', ix(p=p)) * (1 + v('L3.PRD16.TUNDA_PCT', ix(p=p), t)) if LEWAT[(p, S_FUR)] else F(0)) for p in P} for t in T}
LIS_ID = {S_MILL: 'L3.PRD16.LISTRIK_MILL', S_SLIT: 'L3.PRD16.LISTRIK_SLIT', S_FAB: 'L3.PRD16.LISTRIK_FAB'}
HGAS, HLIS = v('L3.PRD16.HARGA_GAS'), v('L3.PRD16.HARGA_LISTRIK')
POOL_DASAR_ID = {'listrik pabrik': 'L2.E3.POOL_LISTRIK_DASAR', 'air dan utilitas': 'L2.E3.POOL_AIR_DASAR',
                 'pemeliharaan mesin': 'L2.E3.POOL_PEML_MESIN_DASAR', 'pemeliharaan bangunan': 'L2.E3.POOL_PEML_BANG_DASAR',
                 'rumah tangga pabrik': 'L2.E3.POOL_RT_PABRIK_DASAR', 'mutu dan sanitasi': 'L2.E3.POOL_MUTU_DASAR',
                 'asuransi pabrik': 'L2.E3.POOL_ASURANSI_PABRIK_DASAR'}
POOL_TARIF_ID = {'listrik pabrik': 'L2.E3.POOL_LISTRIK_TARIF', 'air dan utilitas': 'L2.E3.POOL_AIR_TARIF',
                 'pemeliharaan mesin': 'L2.E3.POOL_PEML_MESIN_TARIF'}
POOL_DASAR = {g: v(i) for g, i in POOL_DASAR_ID.items()}
POOL_TARIF = {g: v(i) for g, i in POOL_TARIF_ID.items()}
POOL_VAR = {g: v('L2.E3.POOL_VAR_PCT', ix(g=g)) for g in G}
PORSI_BERSAMA = v('L2.E3.PORSI_BERSAMA')
LUAS = {p: v('L2.E3.LUAS_PRODUK', ix(p=p)) for p in P}
HARI_WIP = {p: v('L2.E3.HARI_WIP', ix(p=p)) for p in P}
CO = {t: {} for t in T}
wip_b = {p: sa('L2.E3.SALDO_WIP', ix(p=p)) for p in P}
fgv_b = {p: sa('L2.E3.SALDO_JADI', ix(p=p)) for p in P}
for t in T:
    I = IINF[t]; cap = CAP[t]; E = 1 + SK[t]['energi']
    en = {}
    for p in P:
        d = {}
        u = PR[t][p]['uin']
        if LEWAT[(p, S_FUR)] and GAS_EF[t][p]:
            d[(S_FUR, J_GAS)] = u[S_FUR] * GAS_EF[t][p] * HGAS * I * E
        for s, idl in LIS_ID.items():
            q = v(idl, ix(p=p))
            if LEWAT[(p, s)] and q:
                d[(s, J_LIS)] = u[s] * q * HLIS * I * E
        en[p] = dict(rinci=d, tot=sum(d.values()))
    peny_pabrik = sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == 'PABRIK') + (LS[t]['peny'] if SEWA_TUJ == 'PABRIK' else 0)
    pool = {'SDM tidak langsung': SD[t]['TIDAK_LANGSUNG']['tot'] * PORSI_BERSAMA, 'staf pabrik': SD[t]['STAF_PABRIK']['tot'] * PORSI_BERSAMA,
            'penyusutan pabrik': peny_pabrik * PORSI_BERSAMA}
    for g, x in POOL_DASAR.items():
        pool[g] = x * I * (E if g == 'listrik pabrik' else 1)
    gerak = {g: POOL_TARIF[g] * cap['jm_tot'] * I * (E if g == 'listrik pabrik' else 1) for g in POOL_TARIF}
    gerak_tot = sum(gerak.values())
    ovh_gerak = {p: gerak_tot * cap['jm_p'][p] / cap['jm_tot'] for p in P}
    basis = {}
    for g in G:
        if g in ('SDM tidak langsung', 'staf pabrik', 'rumah tangga pabrik'): basis[g] = cap['jo_p']
        elif g == 'pemeliharaan bangunan': basis[g] = dict(LUAS)
        elif g == 'mutu dan sanitasi': basis[g] = {p: PR[t][p]['prod'] for p in P}
        else: basis[g] = cap['jm_p']
    var = {g: pool[g] * POOL_VAR[g] for g in G}
    tet = {g: pool[g] - var[g] for g in G}
    serap = {g: tet[g] * cap['fs'] for g in G}
    idle = sum(tet[g] - serap[g] for g in G)
    alok = {p: {g: (var[g] + serap[g]) * basis[g][p] / sum(basis[g].values()) for g in G} for p in P}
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

# ------------------------------------------------------------------ lapis umum: parameter
GA_IDS = ['L1.10.SEWA_KANTOR_DASAR', 'L1.10.UTIL_KANTOR_DASAR', 'L1.10.KOMUNIKASI_DASAR', 'L1.10.ATK_DASAR', 'L1.10.PERJALANAN_DASAR',
          'L1.10.PROFESIONAL_DASAR', 'L1.10.IZIN_DASAR', 'L1.10.ASURANSI_DASAR', 'L1.10.TI_DASAR', 'L1.10.PEML_KANTOR_DASAR',
          'L1.10.REPRESENTASI_DASAR', 'L1.10.SUMBANGAN_DASAR', 'L1.10.BANK_DASAR', 'L1.10.LAIN_UMUM_DASAR']
GA_AKUN = {'L1.10.SEWA_KANTOR_DASAR': 'GA_SEWA_KANTOR', 'L1.10.UTIL_KANTOR_DASAR': 'GA_UTIL_KANTOR', 'L1.10.KOMUNIKASI_DASAR': 'GA_KOMUNIKASI',
           'L1.10.ATK_DASAR': 'GA_ATK', 'L1.10.PERJALANAN_DASAR': 'GA_PERJALANAN', 'L1.10.PROFESIONAL_DASAR': 'GA_PROFESIONAL',
           'L1.10.IZIN_DASAR': 'GA_IZIN', 'L1.10.ASURANSI_DASAR': 'GA_ASURANSI', 'L1.10.TI_DASAR': 'GA_TI',
           'L1.10.PEML_KANTOR_DASAR': 'GA_PEML_KANTOR', 'L1.10.REPRESENTASI_DASAR': 'GA_REPRESENTASI',
           'L1.10.SUMBANGAN_DASAR': 'GA_SUMBANGAN', 'L1.10.BANK_DASAR': 'GA_BANK', 'L1.10.LAIN_UMUM_DASAR': 'GA_LAIN_UMUM'}
GA = {i: v(i, ix(d=DEPT)) for i in GA_IDS if v(i, ix(d=DEPT))}
KIRIM = {c: v('L1.8.KIRIM_UNIT', ix(c=c)) for c in C}
KOMISI = {c: v('L1.8.KOMISI_PCT', ix(c=c)) for c in C}
CKPN_PCT = {c: v('L1.14.CKPN_PCT', ix(c=c)) for c in C}
DSO = {c: v('L1.14.DSO', ix(c=c)) for c in C}
PKENA = {c: v('L1.13.PORSI_KENA_PPN', ix(c=c)) for c in C}
DPO_B, DPO_L = v('L1.14.DPO_BAHAN'), v('L1.14.DPO_LAIN')
TPPN, PMASUK, TPPH = v('L1.13.TARIF_PPN'), v('L1.13.PORSI_PPN_MASUKAN'), v('L1.13.TARIF_PPH')
RUGI_FISKAL = v('L1.13.RUGI_FISKAL_AWAL')
BUNGA = {f: v('L1.12.BUNGA_PCT', ix(f=f)) for f in FAS}
JENIS = {f: s_('L1.12.JENIS', ix(f=f)) for f in FAS}
F_KI = [f for f in FAS if JENIS[f] == 'BERJANGKA'][0]; F_RK = [f for f in FAS if JENIS[f] == 'REVOLVER'][0]
PLAFON = v('L1.12.PLAFON', ix(f=F_RK)); KAS_MIN = v('L1.12.KAS_MIN')
def per(id_, idx, t): return v(id_, idx, t) if raw(id_, idx, t) not in (None, '') else F(0)

# ------------------------------------------------------------------ neraca pembuka
O = dict(kas=sa('L1.15.KAS'), piut={c: sa('L1.14.PIUTANG', ix(c=c)) for c in C}, ckpn={c: sa('L1.14.CKPN_SALDO', ix(c=c)) for c in C},
         bahan=sum(sa('L2.E3.SALDO_BAHAN', ix(m=m)) for m in M), wip=sum(sa('L2.E3.SALDO_WIP', ix(p=p)) for p in P),
         fg=sum(sa('L2.E3.SALDO_JADI', ix(p=p)) for p in P), ikv=sum(sa('L2.E3.SALDO_IKUTAN', ix(b=b)) for b in B),
         ak_kontrak={c: sa('L2.E3.SALDO_ASET_KONTRAK', ix(c=c)) for c in C}, lb_kontrak={c: sa('L2.E3.SALDO_LIAB_KONTRAK', ix(c=c)) for c in C},
         prepaid=sa('L1.12.PREPAID_SALDO'), akrual=sa('L1.12.AKRUAL'), provisi=sa('L1.12.PROVISI'),
         ub=sa('L1.14.UTANG_BAHAN'), ul=sa('L1.14.UTANG_LAIN'),
         thr={k: sa('L1.9.UTANG_THR', ix(k=k)) for k in K}, gaji={k: sa('L1.9.UTANG_GAJI', ix(k=k)) for k in K},
         bpjs={k: sa('L1.9.UTANG_BPJS', ix(k=k)) for k in K}, bonus={k: sa('L1.9.UTANG_BONUS', ix(k=k)) for k in K},
         imbalan=sa('L1.9.LIAB_IMBALAN'), ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'), ptg=sa('L1.13.PAJAK_TANGGUHAN_SALDO'),
         pinj={f: sa('L1.12.PINJAMAN', ix(f=f)) for f in FAS}, modal=sa('L1.13.MODAL'), saldo_laba=sa('L1.13.SALDO_LABA'),
         oci=sa('L1.13.AKUM_OCI'),
         fa_h=sum(AS[a]['h0'] for a in A), fa_ak=sum(AS[a]['ak0'] for a in A), adp=sum(AS[a]['adp0'] for a in A),
         rou=sa('L1.12.ROU', ix(l=SEWA)), lsewa=sa('L1.12.LIAB_SEWA', ix(l=SEWA)))
O['pers'] = O['bahan'] + O['wip'] + O['fg'] + O['ikv']
O['mka'] = sum(O['piut'].values()) - sum(O['ckpn'].values()) + O['pers'] + sum(O['ak_kontrak'].values()) + O['prepaid']
O['mkl'] = (O['ub'] + O['ul'] + O['akrual'] + sum(O['thr'].values()) + sum(O['gaji'].values()) + sum(O['bpjs'].values())
            + sum(O['bonus'].values()) + O['imbalan'] + O['pph'] + O['ppn'] + O['provisi'] + sum(O['lb_kontrak'].values()))
O['aset'] = O['kas'] + O['mka'] + O['fa_h'] - O['fa_ak'] + O['adp'] + O['rou'] + O['ptg']
O['liab'] = O['mkl'] + sum(O['pinj'].values()) + O['lsewa']
O['ek'] = O['modal'] + O['saldo_laba'] + O['oci']

# ------------------------------------------------------------------ penjualan, kontrak, beban, pajak, kas
R = {}
st = dict(kas=O['kas'], piut=dict(O['piut']), ckpn=dict(O['ckpn']), akr=O['akrual'], ub=O['ub'], ul=O['ul'], imb=O['imbalan'],
          ppn=O['ppn'], pph=O['pph'], ptg=O['ptg'], ki=O['pinj'][F_KI], rk=O['pinj'][F_RK], sl=O['saldo_laba'],
          ug={k: O['gaji'][k] for k in K}, ubp={k: O['bpjs'][k] for k in K},
          akon=dict(O['ak_kontrak']), lkon=dict(O['lb_kontrak']), lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0))
prev = dict(mka=O['mka'], mkl=O['mkl'])
HD = {t: {(p, c): hdaftar(p, c, t) for p in P for c in C} for t in T}

for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]; H = 1 + SK[t]['harga']
    rev = {}
    for p in P:
        for c in C:
            vol = VOL[(p, c)][i]; h = HD[t][(p, c)]
            kot = vol * h * H
            pot = kot * v('L2.E3.DISKON_PCT', ix(p=p, c=c)); kl = kot * v('L2.E3.KLAIM_PCT', ix(p=p, c=c))
            ret = v('L2.E3.RETUR_PCT', ix(p=p, c=c)) * (kot - pot)
            rev[(p, c)] = dict(v=vol, h=h, kot=kot, pot=pot, kl=kl, ret=ret, neto=kot - pot - kl - ret)
    neto_c = {c: sum(rev[(p, c)]['neto'] for p in P) for c in C}
    # K-15a kontrak progres
    kon = {}
    for c in C:
        nk = NILAI_KONTRAK.get(c, F(0))
        if nk:
            termin = neto_c[c]
            prog = PCT_SELESAI[t].get(c, F(0)) * nk - termin
            pos = st['akon'][c] - st['lkon'][c] + prog
        else:
            termin = prog = F(0); pos = st['akon'][c] - st['lkon'][c]
        kon[c] = dict(nk=nk, pct=PCT_SELESAI[t].get(c, F(0)), termin=termin, prog=prog, pos=pos, ak0=st['akon'][c], lb0=st['lkon'][c],
                      ak=max(F(0), pos), lb=max(F(0), -pos))
    prog_tot = sum(kon[c]['prog'] for c in C)
    pd_ik = sum(IK[t][b]['pdpt'] for b in B)
    pend = sum(neto_c.values()) + prog_tot + pd_ik
    # beban pokok (K-37)
    hpp_p = sum(CO[t][p]['hpp'] for p in P); afk = sum(CO[t][p]['afk'] for p in P); idle = CO[t]['_']['idle']
    hpp_ik = sum(IK[t][b]['hpp'] for b in B)
    hpp = hpp_p + idle + afk + hpp_ik
    # beban penjualan (K-40..K-44)
    vol_c = {c: sum(VOL[(p, c)][i] for p in P) for c in C}
    kirim = sum(vol_c[c] * KIRIM[c] for c in C)
    komisi = sum((neto_c[c] + kon[c]['prog']) * KOMISI[c] for c in C)
    promosi = v('L1.8.PROMOSI_DASAR') * I
    listing = sum(per('L1.8.LISTING', ix(c=c), t) for c in C)
    olah_ik = sum(IK[t][b]['olah'] for b in B)
    piut = {c: neto_c[c] * (1 + PKENA[c] * TPPN) * DSO[c] / D for c in C}
    ckpn = {c: piut[c] * CKPN_PCT[c] for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == 'JUAL') + (LS[t]['peny'] if SEWA_TUJ == 'JUAL' else 0)
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + olah_ik
    # beban umum (K-45)
    ga = {k_: x * I for k_, x in GA.items()}
    ga_tot = sum(ga.values())
    peny_umum = sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == 'UMUM') + (LS[t]['peny'] if SEWA_TUJ == 'UMUM' else 0)
    imbal = per('L1.9.IMBALAN_KERJA', '', t)
    bbersama = per('L1.18.BIAYA_BERSAMA', '', t) * per('L1.18.PORSI_ENTITAS', '', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + imbal + PP[t]['amort'] + bbersama
    # lain-lain, keuangan
    laba_lepas = sum(FA[t][a]['laba'] for a in A)
    lain_in = per('L1.15.LAIN_LAIN', '', t)
    prov_beban = per('L1.12.PROVISI_BEBAN', '', t)
    lain = laba_lepas + lain_in - prov_beban
    ebit = pend - hpp - bj - bu + lain
    peny_tot = sum(FA[t][a]['peny'] for a in A) + LS[t]['peny']
    bunga_ki = st['ki'] * BUNGA[F_KI] / 12
    bunga_rk = st['rk'] * BUNGA[F_RK] / 12
    pdpt_bunga = per('L1.15.PDPT_BUNGA', '', t)
    keu = bunga_ki + bunga_rk + LS[t]['bunga'] - pdpt_bunga
    lsp = ebit - keu
    # PPh (K-83..K-85)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += per('L1.13.KOREKSI', '', t)
    pkp = st['lsp_ytd'] + st['kor_ytd'] - RUGI_FISKAL
    pph_ytd = max(F(0), pkp) * TPPH
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    ptg = per('L1.13.PAJAK_TANGGUHAN_SALDO', '', t)
    b_ptg = st['ptg'] - ptg
    lb = lsp - pph - b_ptg
    # PPN (K-80..K-82)
    ppn_k = (sum(neto_c[c] * PKENA[c] for c in C) + pd_ik) * TPPN
    beli_b = sum(BH[t][m]['beli_rp'] for m in M)
    pool_tunai = sum(CO[t]['_']['pool'][g] for g in POOL_DASAR) + CO[t]['_']['gerak_tot']
    energi = sum(CO[t][p]['en']['tot'] for p in P)
    dasar_lain = ga_tot + pool_tunai + energi + kirim + promosi + listing + olah_ik
    capex = sum(FA[t][a]['capex'] for a in A)
    ppn_m = (beli_b + dasar_lain + capex) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph25 = per('L1.13.PPH25', '', t); pph29 = per('L1.13.BAYAR_PPH29', '', t)
    pph_akhir = st['pph'] + pph - pph25 - pph29
    # modal kerja (K-90..K-96)
    ub = beli_b * (1 + TPPN * PMASUK) * DPO_B / D
    ul = dasar_lain * (1 + TPPN * PMASUK) * DPO_L / D
    akr = (ga_tot + pool_tunai + energi) * HAKR / D
    pesangon = per('L1.9.BAYAR_PESANGON', '', t); ukur = per('L1.9.UKUR_ULANG', '', t)
    imb = st['imb'] + imbal - pesangon + ukur
    pers_b = sum(BH[t][m]['ev'] for m in M); pers_w = sum(CO[t][p]['wip1'] for p in P); pers_j = sum(CO[t][p]['fg1'] for p in P)
    pers_i = sum(IK[t][b]['ev'] for b in B)
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    ak_kon = sum(kon[c]['ak'] for c in C); lb_kon = sum(kon[c]['lb'] for c in C)
    mka = sum(piut.values()) - sum(ckpn.values()) + pers_b + pers_w + pers_j + pers_i + ak_kon + PP[t]['akhir']
    mkl = ub + ul + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + O['provisi'] + lb_kon
    # arus kas (K-103)
    op = lb + peny_tot + b_ptg - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl']) - ukur
    hasil = sum(FA[t][a]['hasil'] for a in A)
    inv = hasil - capex
    cair = per('L1.12.CAIR', ix(f=F_KI), t); angs = per('L1.12.ANGSURAN', ix(f=F_KI), t)
    setmod = per('L1.13.SETOR_MODAL', '', t); div = per('L1.13.DIVIDEN', '', t)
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
             + pd_ik * (1 + TPPN) + hasil + pdpt_bunga + lain_in + max(F(0), rv) + cair + setmod)
    keluar = (beli_b * (1 + TPPN * PMASUK) - (ub - st['ub']) + dasar_lain * (1 + TPPN * PMASUK) - (ul - st['ul']) - (akr - st['akr'])
              + komisi + sdm_kas + pesangon + PP[t]['bayar'] + capex * (1 + TPPN * PMASUK) + LS[t]['bayar'] + bbersama
              + bunga_ki + bunga_rk + angs + setor + pph25 + pph29 + div + max(F(0), -rv))
    kas_langsung = st['kas'] + masuk - keluar
    # neraca (K-102)
    fa_h = sum(FA[t][a]['h'] for a in A); fa_ak = sum(FA[t][a]['ak'] for a in A); adp = sum(FA[t][a]['adp'] for a in A)
    ki = st['ki'] + cair - angs; rk = st['rk'] + rv
    sl = st['sl'] + lb - div
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + ptg
    liab = mkl + ki + rk + LS[t]['liab']
    ek = O['modal'] + setmod + sl + O['oci']
    R[t] = dict(rev=rev, neto_c=neto_c, kon=kon, prog_tot=prog_tot, pd_ik=pd_ik, pend=pend, hpp_p=hpp_p, idle=idle, afk=afk, hpp_ik=hpp_ik,
                hpp=hpp, vol_c=vol_c, kirim=kirim, komisi=komisi, promosi=promosi, listing=listing, olah_ik=olah_ik, piut=piut,
                ckpn=ckpn, ckpn0=sum(st['ckpn'].values()), piut0=sum(st['piut'].values()), bck=bck, peny_jual=peny_jual,
                bj=bj, ga=ga, ga_tot=ga_tot, peny_umum=peny_umum, imbal=imbal, bu=bu, laba_lepas=laba_lepas, lain_in=lain_in, lain=lain,
                ebit=ebit, peny_tot=peny_tot, ebitda=ebit + peny_tot, bunga_ki=bunga_ki, bunga_rk=bunga_rk, pdpt_bunga=pdpt_bunga,
                keu=keu, lsp=lsp, pkp=pkp, pph_ytd=pph_ytd, pph=pph, b_ptg=b_ptg, ptg=ptg, lb=lb, ppn_k=ppn_k, beli_b=beli_b,
                pool_tunai=pool_tunai, energi=energi, dasar_lain=dasar_lain, capex=capex, ppn_m=ppn_m, setor=setor,
                ppn_awal=st['ppn'], ppn_akhir=ppn_akhir, pph_awal=st['pph'], pph_akhir=pph_akhir, pph25=pph25, pph29=pph29,
                ub=ub, ul=ul, akr=akr, imb=imb, imb0=st['imb'], pesangon=pesangon, pers_b=pers_b, pers_w=pers_w, pers_j=pers_j,
                pers_i=pers_i, thr=thr, bon=bon, ug=ug, ubp=ubp, ak_kon=ak_kon, lb_kon=lb_kon, mka=mka, mkl=mkl,
                mka0=prev['mka'], mkl0=prev['mkl'], op=op, hasil=hasil, inv=inv, angs=angs, div=div, fin0=fin0, kas_pre=kas_pre,
                rv=rv, fin=fin, kas0=st['kas'], kas=kas, kas_langsung=kas_langsung, masuk=masuk, keluar=keluar, fa_h=fa_h,
                fa_ak=fa_ak, adp=adp, ki=ki, rk=rk, ki0=st['ki'], rk0=st['rk'], sl=sl, sl0=st['sl'], aset=aset, liab=liab, ek=ek,
                rou=LS[t]['rou'], liab_sewa=LS[t]['liab'], prepaid=PP[t]['akhir'], sdm_kas=sdm_kas)
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, ptg=ptg, ki=ki, rk=rk, sl=sl,
              ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K},
              akon={c: kon[c]['ak'] for c in C}, lkon={c: kon[c]['lb'] for c in C})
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
    out = [('pembuka', 'tb_awal berjumlah nol', sum(TB0.values())),
           ('pembuka', 'aset - liab - ekuitas pembuka', O['aset'] - O['liab'] - O['ek'])]
    for t in T:
        x = R[t]
        out.append((t, 'aset - liab - ekuitas', x['aset'] - x['liab'] - x['ek']))
        out.append((t, 'kas tidak langsung - kas langsung', x['kas'] - x['kas_langsung']))
        out.append((t, 'kas awal + arus kas bersih - kas akhir', x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']))
        for p in P:
            r_ = PR[t][p]
            for s in S:
                out.append((t, f'neraca massa {p}/{s}', r_['uin'][s] - r_['uout'][s] - r_['ik'][s] - r_['susut'][s]))
                assert r_['susut'][s] >= 0, (t, p, s)
            out.append((t, f'mutasi barang jadi ton {p}', r_['awal'] + r_['prod'] - r_['jual'] - r_['hapus'] - r_['akhir']))
            c = CO[t][p]
            out.append((t, f'mutasi barang jadi Rp {p}', c['fg0'] + c['sel'] - c['hpp'] - c['afk'] - c['fg1']))
        for m in M:
            h = BH[t][m]
            out.append((t, f'mutasi bahan Rp {m}', h['sv'] + h['beli_rp'] - h['use_rp'] - h['ev']))
            out.append((t, f'pemakaian bahan Rp per produk {m}', h['use_rp'] - sum(USE[t][(p, m)] * h['avg'] for p in P)))
        for b in B:
            k_ = IK[t][b]
            out.append((t, f'mutasi ikutan Rp {b}', k_['sv'] + k_['masuk'] - k_['hpp'] - k_['ev']))
        out.append((t, 'kredit ikutan - nilai masuk persediaan ikutan', sum(KREDIT[t].values()) - sum(IK[t][b]['masuk'] for b in B)))
        c_ = CO[t]['_']
        out.append((t, 'pool dasar - (alokasi + menganggur)', sum(c_['pool'].values()) - sum(CO[t][p]['ovh_alok'] for p in P) - c_['idle']))
        out.append((t, 'gerak - alokasi gerak', c_['gerak_tot'] - sum(CO[t][p]['ovh_gerak'] for p in P)))
        out.append((t, 'SDM langsung - upah produk', SD[t]['LANGSUNG']['tot'] - sum(CO[t][p]['upah'] for p in P)))
        kpro = x['kon'][C_PRO]
        out.append((t, 'neto kanal kontrak + progres - pct x nilai kontrak', x['neto_c'][C_PRO] + kpro['prog'] - kpro['pct'] * kpro['nk']))
        out.append((t, 'aset dan liabilitas kontrak tidak bersamaan', min(kpro['ak'], kpro['lb'])))
        if t != T[0]:
            out.append((t, 'mutasi saldo kontrak', (kpro['ak'] - kpro['lb']) - (kpro['ak0'] - kpro['lb0']) - kpro['prog']))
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
        print(' prod', {p: round(float(PR[t][p]['prod']), 3) for p in P})
        print(' util', {s: round(float(cap['util'][s]), 4) for s in S}, 'fs', round(float(cap['fs']), 5), 'shift', cap['shift'])
        for p in P:
            c = CO[t][p]
            print('  ', p, 'bahan', rnd(c['bahan']), 'upah', rnd(c['upah']), 'en', rnd(c['en']['tot']), 'ovh', rnd(c['ovh']),
                  'kredit', rnd(c['kredit']), 'cpp', rnd(c['cpp']))
        print(' pend', rnd(x['pend']), 'progres', rnd(x['prog_tot']), 'hpp', rnd(x['hpp']), 'idle', rnd(x['idle']), 'bj', rnd(x['bj']),
              'bu', rnd(x['bu']), 'ebit', rnd(x['ebit']), 'lb', rnd(x['lb']))
        print(' kas', rnd(x['kas']), 'op', rnd(x['op']), 'rv', rnd(x['rv']), 'rk', rnd(x['rk']), 'ppn', rnd(x['ppn_akhir']),
              'pph', rnd(x['pph_akhir']), 'liab kontrak', rnd(x['lb_kon']), 'aset kontrak', rnd(x['ak_kon']))
    print('pembuka aset', O['aset'], 'liab', O['liab'], 'ek', O['ek'])
    bad = [(t, n, float(v_)) for t, n, v_ in periksa() if v_ != 0]
    print('periksa: selisih tidak nol =', bad)
