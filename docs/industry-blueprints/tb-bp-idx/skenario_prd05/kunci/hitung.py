# Hitung tangan KUNCI PRD-05 (penyusun kunci), langsung dari KEBIJAKAN.md PRD-05 dan masukan/ yang sudah ditetapkan.
# Tidak membaca registry, mesin, paket, atau berkas penyusun workbook. Presisi penuh (Fraction); pembulatan hanya saat menulis.
# Lapis umum disesuaikan dari skenario_prd01/hitung.py (cocok penuh di PRD-01) dengan butir bertanda † dibaca ulang;
# bagian B-E (engine E3 dengan lapis khusus PRD-05) ditulis baru.
import csv, math
from fractions import Fraction as F

OUT = '/home/claude/backtest/PRD-05'
MAS = OUT + '/masukan'

def rd(path): return list(csv.DictReader(open(path, encoding='utf-8')))

# ------------------------------------------------------------------ baca masukan (apa adanya)
PER = rd(MAS + '/periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ANG = rd(MAS + '/anggota.csv')
def members(d): return [r['anggota'] for r in ANG if r['dimensi'] == d]
P, C, S, M, B, J, G, K = (members(x) for x in 'pcsmbjgk')
A, FAS, LSEWA = members('a'), members('f'), members('l')
DEPT = members('d')[0]
SEWA = LSEWA[0]

def num(v):
    try: return F(v)
    except (ValueError, ZeroDivisionError): return v

ISI = {}
for r in rd(MAS + '/isian.csv'):
    ISI[(r['id'], r['indeks'], r['periode'])] = num(r['nilai'])
def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())
def g(id_, t=None, **kw):
    """nilai input bulan t (atau '*'), kosong = 0 (K-04)."""
    idx = ix(**kw)
    if t is not None and (id_, idx, t) in ISI: return ISI[(id_, idx, t)]
    if (id_, idx, '*') in ISI: return ISI[(id_, idx, '*')]
    return F(0)
def ada(id_, **kw):
    idx = ix(**kw)
    return any(k[0] == id_ and k[1] == idx for k in ISI)
USED = set()   # id input yang dipakai (untuk pemeriksaan)
_g = g
def g(id_, t=None, **kw):
    USED.add(id_); return _g(id_, t, **kw)

SAW = {}
for r in rd(MAS + '/saldo_awal.csv'):
    SAW[(r['id'], r['indeks'])] = F(r['nilai'])
def sa(id_, **kw): return SAW.get((id_, ix(**kw)), F(0))
TB0 = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}

# ------------------------------------------------------------------ util
def ti(t): return T.index(t)
def nxt_t(i): return T[i + 1] if i < len(T) - 1 else T[i]   # K-03
def mi(ym):
    y, m = str(ym).split('-'); return int(y) * 12 + int(m) - 1
def fmt(x, d=2):
    x = F(x); s = f"{float(x):,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())

# ------------------------------------------------------------------ skenario (K-08): semua kosong, tetap dipasang
SKV = {t: 1 + g('L1.17.SKEN_VOL', t) for t in T}
SKH = {t: 1 + g('L1.17.SKEN_HARGA', t) for t in T}
SKB = {t: 1 + g('L1.17.SKEN_BAHAN', t) for t in T}
SKE = {t: 1 + g('L1.17.SKEN_ENERGI', t) for t in T}
SKU = {t: 1 + g('L1.17.SKEN_UPAH', t) for t in T}

# ------------------------------------------------------------------ kalender dan indeks (K-05, K-07)
LIBUR = {t: g('L1.1.HARI_LIBUR', t) for t in T}
HK = {t: DAYS[t] - LIBUR[t] for t in T}
IINF, IUPAH = {}, {}
a_, b_ = F(1), F(1)
for t in T:
    a_ *= 1 + g('L1.1.INFLASI', t); b_ *= 1 + g('L1.1.NAIK_UPAH', t); IINF[t] = a_; IUPAH[t] = b_

# ------------------------------------------------------------------ parameter engine
GIL, CAM, PEL, KEM = S          # urutan hulu ke hilir (P(a))
DEBU = B[0]
JAGUNG, BUNGKIL, PREMIX, KARUNG = M
FORMULA = [JAGUNG, BUNGKIL, PREMIX]

def rend(p):                     # K-21
    return {GIL: 1 - g('L3.PRD05.LOSS_GILING', p=p) - g('L3.PRD05.KOEF_DEBU', p=p),
            CAM: g('L3.PRD05.REND_CAMPUR', p=p) if ada('L3.PRD05.REND_CAMPUR', p=p) else F(1),
            PEL: 1 - g('L3.PRD05.SHRINK', p=p),
            KEM: (1 - g('L3.PRD05.REJECT_KARUNG', p=p)) / (1 + g('L3.PRD05.OVERWEIGHT', p=p))
                 if (1 + g('L3.PRD05.OVERWEIGHT', p=p)) != 0 else F(0)}
REND = {p: rend(p) for p in P}
for p in P:
    for s in S:
        if REND[p][s] == 0: REND[p][s] = F(1)   # rendemen tak diisi dianggap 1 (tidak terjadi)
REND_KEMAS = {p: REND[p][KEM] for p in P}
KOEF_DEBU = {p: g('L3.PRD05.KOEF_DEBU', p=p) for p in P}

def jm_unit(p, s):               # K-22: jam mesin per ton masuk
    return g('L3.PRD05.JAM_GILING', p=p) if s == GIL else g('L2.E3.JAM_MESIN_UNIT', p=p, s=s)
def jo_unit(p, s): return g('L3.PRD05.JAM_ORANG_TAHAP', p=p, s=s)
BASIS = {s: g('L2.E3.BASIS_UPAH', s=s) for s in S}

# ------------------------------------------------------------------ rencana barang jadi (K-23) dan alur massa (K-21)
VOL = {(p, c, t): g('L2.E3.VOL_JUAL', t, p=p, c=c) * SKV[t] for p in P for c in C for t in T}
jual = {(p, t): sum(VOL[(p, c, t)] for c in C) for p in P for t in T}
PR = {t: {} for t in T}
for p in P:
    awal = sa('L2.E3.STOK_JADI_UNIT', p=p)
    hari = g('L3.PRD05.HARI_STOK_JADI', p=p)
    hapus_pct = g('L2.E3.PENGHAPUSAN_PCT', p=p)
    for i, t in enumerate(T):
        nxt = jual[(p, nxt_t(i))]
        target = nxt * hari / DAYS[t]
        hapus = awal * hapus_pct
        prod = max(F(0), jual[(p, t)] + target + hapus - awal)
        akhir = awal + prod - jual[(p, t)] - hapus
        uin, uout = {}, {}
        x = prod
        for s in reversed(S):
            uout[s] = x; uin[s] = x / REND[p][s]; x = uin[s]
        debu = uin[GIL] * KOEF_DEBU[p]
        susut = {s: uin[s] - uout[s] - (debu if s == GIL else 0) for s in S}
        PR[t][p] = dict(awal=awal, jual=jual[(p, t)], nxt=nxt, target=target, hapus=hapus, prod=prod, akhir=akhir,
                        uin=uin, uout=uout, debu=debu, susut=susut)
        awal = akhir

# ------------------------------------------------------------------ kapasitas, jam, utilisasi, shift tambahan (K-20, K-22, K-22a, K-31)
KAPN = g('L3.PRD05.KAP_NORMAL_L3')
CAP = {}
for t in T:
    hk = HK[t]
    jps = {s: hk * g('L2.E3.JAM_SHIFT', s=s) * g('L2.E3.LINI', s=s) * (1 - g('L3.PRD05.HENTI_TAHAP', s=s)) for s in S}
    avail = {s: g('L2.E3.SHIFT', s=s) * jps[s] for s in S}
    jm_s = {s: sum(PR[t][p]['uin'][s] * jm_unit(p, s) for p in P) for s in S}
    jo_s = {s: sum(PR[t][p]['uin'][s] * jo_unit(p, s) for p in P) for s in S}
    util = {s: (jm_s[s] / avail[s]) if avail[s] else F(0) for s in S}
    umax = max(util.values())
    fs = min(F(1), umax / KAPN)
    kurang = {s: max(F(0), jm_s[s] - avail[s]) for s in S}
    shift = {s: (min(int(g('L2.E3.SHIFT_CADANGAN', s=s)), math.ceil(kurang[s] / jps[s])) if jps[s] else 0) for s in S}
    biaya_shift = {s: shift[s] * g('L2.E3.BIAYA_SHIFT_DASAR', s=s) * IUPAH[t] * SKU[t] for s in S}
    jm_p = {p: sum(PR[t][p]['uin'][s] * jm_unit(p, s) for s in S) for p in P}
    jo_p = {p: sum(PR[t][p]['uin'][s] * jo_unit(p, s) for s in S) for p in P}
    CAP[t] = dict(hk=hk, jps=jps, avail=avail, jm_s=jm_s, jo_s=jo_s, util=util, umax=umax, fs=fs, kurang=kurang,
                  shift=shift, biaya_shift=biaya_shift, jm_p=jm_p, jo_p=jo_p,
                  jm_tot=sum(jm_p.values()), jo_tot=sum(jo_p.values()))
    CAP[t]['penentu'] = max(S, key=lambda s: util[s])

# ------------------------------------------------------------------ produk ikutan (K-23a, K-23b, K-15)
IK = {}
OLAH = g('L2.E3.BIAYA_IKUTAN_PCT', b=DEBU)
DIOI = g('L2.E3.DIO_IKUTAN', b=DEBU)
su, sv = sa('L2.E3.STOK_IKUTAN_UNIT', b=DEBU), sa('L2.E3.SALDO_IKUTAN', b=DEBU)
for i, t in enumerate(T):
    harga = g('L3.PRD05.HARGA_DEBU', t, b=DEBU) * SKH[t]
    nrv = harga * (1 - OLAH)
    per_p = {p: PR[t][p]['debu'] for p in P}
    bentuk = sum(per_p.values())
    bentuk_n = sum(PR[nxt_t(i)][p]['debu'] for p in P)
    masuk = bentuk * nrv
    target = bentuk_n * DIOI / DAYS[t]
    ju = max(F(0), su + bentuk - target)
    avg = (sv + masuk) / (su + bentuk) if (su + bentuk) else F(0)
    hpp = ju * avg
    pdpt = ju * harga
    olah = pdpt * OLAH
    IK[t] = dict(su=su, sv=sv, harga=harga, nrv=nrv, per_p=per_p, bentuk=bentuk, bentuk_n=bentuk_n, masuk=masuk, target=target,
                 ju=ju, avg=avg, hpp=hpp, pdpt=pdpt, olah=olah, eu=su + bentuk - ju, ev=sv + masuk - hpp)
    su, sv = IK[t]['eu'], IK[t]['ev']
KREDIT = {t: {p: PR[t][p]['debu'] * IK[t]['nrv'] for p in P} for t in T}

# ------------------------------------------------------------------ bahan (K-24..K-27)
def pakai_qty(t, p, m):
    r = PR[t][p]
    if m in FORMULA: q = r['uin'][GIL] * g('L3.PRD05.PORSI_FORMULA', p=p, m=m) * (1 - g('L3.PRD05.FINES', p=p))
    else: q = r['prod'] * g('L3.PRD05.KARUNG_TON', p=p)
    return q * (1 + g('L3.PRD05.SELISIH_DOSING', m=m))
USE = {t: {(p, m): pakai_qty(t, p, m) for p in P for m in M} for t in T}
def jagung_all_in(t):
    return g('L3.PRD05.HARGA_JAGUNG', t) - g('L3.PRD05.REFAKSI_RP', t) + g('L3.PRD05.BBM_DRYER', t) * g('L3.PRD05.HARGA_BBM_DRYER', t)
def harga_bahan(m, t):           # K-25
    if m == JAGUNG:
        ka = g('L3.PRD05.KA_BAHAN', t)
        return jagung_all_in(t) / (1 - ka) * SKB[t] if (1 - ka) != 0 else F(0)
    hid = {BUNGKIL: 'L3.PRD05.HARGA_BUNGKIL', PREMIX: 'L3.PRD05.HARGA_PREMIX', KARUNG: 'L3.PRD05.HARGA_KARUNG'}[m]
    return g(hid, t) * SKB[t]
BH = {t: {} for t in T}
for m in M:
    sq, sv = sa('L2.E3.STOK_UNIT', m=m), sa('L2.E3.SALDO_BAHAN', m=m)
    hari = g('L3.PRD05.HARI_STOK_BAHAN', m=m)
    for i, t in enumerate(T):
        use = sum(USE[t][(p, m)] for p in P)
        use_n = sum(USE[nxt_t(i)][(p, m)] for p in P)
        target = use_n * hari / DAYS[t]
        beli = max(F(0), use + target - sq)
        h = harga_bahan(m, t)
        beli_rp = beli * h
        avg = (sv + beli_rp) / (sq + beli) if (sq + beli) else F(0)
        use_rp = use * avg
        BH[t][m] = dict(sq=sq, sv=sv, use=use, use_n=use_n, target=target, beli=beli, h=h, beli_rp=beli_rp,
                        avg=avg, use_rp=use_rp, eq=sq + beli - use, ev=sv + beli_rp - use_rp)
        sq, sv = BH[t][m]['eq'], BH[t][m]['ev']

# ------------------------------------------------------------------ aset tetap, sewa, prepaid (K-60..K-65)
AS = {}
for a in A:
    AS[a] = dict(tuj=g('L1.11.TUJUAN', a=a), umur=int(g('L1.11.UMUR', a=a)), sisa=g('L1.11.NILAI_SISA', a=a),
                 tgl=g('L1.11.TGL', a=a) or None, h0=sa('L1.11.HARGA', a=a), ak0=sa('L1.11.AKUM', a=a),
                 adp0=sa('L1.11.ADP', a=a), siap=g('L1.11.BULAN_SIAP', a=a) or None, lepas=g('L1.11.BULAN_LEPAS', a=a) or None)
    # register (K-60) = saldo pembuka neraca
    assert g('L1.11.HARGA_AWAL', a=a) == AS[a]['h0'] and g('L1.11.AKUM_AWAL', a=a) == AS[a]['ak0'], a
FA = {t: {} for t in T}
for a in A:
    d0 = AS[a]; harga, akum, adp = d0['h0'], d0['ak0'], d0['adp0']
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=g('L1.11.CAPEX', t, a=a) if ('L1.11.CAPEX', ix(a=a), t) in ISI else F(0),
                 peny=F(0), lepas_h=F(0), lepas_ak=F(0), hasil=F(0), laba=F(0), pindah=F(0))
        if ('L1.11.HASIL_JUAL', ix(a=a), t) in ISI: d['hasil'] = g('L1.11.HASIL_JUAL', t, a=a)
        adp += d['capex']
        if d0['siap'] == t:
            d['pindah'] = adp; harga += adp; adp = F(0)
        if d0['lepas'] == t:
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum)
            harga, akum = F(0), F(0)
        else:
            start = d0['tgl'] or d0['siap']
            if harga > 0 and start and mi(start) <= mi(t) < mi(start) + d0['umur']:
                d['peny'] = (harga - d0['sisa']) / d0['umur']; akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=d0['tuj'])
        FA[t][a] = d

SEWA_MULAI = g('L1.12.MULAI_SEWA', l=SEWA); SEWA_MASA = int(g('L1.12.MASA_SEWA', l=SEWA))
SEWA_DISK = g('L1.12.DISKONTO', l=SEWA); SEWA_TUJ = g('L1.12.TUJUAN_SEWA', l=SEWA)
r_ = SEWA_DISK / 12
LS = {}
liab, rou = sa('L1.12.LIAB_SEWA', l=SEWA), sa('L1.12.ROU', l=SEWA)
for t in T:
    bayar = g('L1.12.BAYAR_SEWA', t, l=SEWA) if ('L1.12.BAYAR_SEWA', ix(l=SEWA), t) in ISI else F(0)
    pv = bayar * (1 - (1 + r_) ** (-SEWA_MASA)) / r_ * (1 + r_)        # anuitas di muka, dihitung ulang tiap bulan (K-64†)
    d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0), pv=pv)
    if mi(SEWA_MULAI) <= mi(t) < mi(SEWA_MULAI) + SEWA_MASA:
        if t == SEWA_MULAI:
            d['tambah'] = pv; liab += pv; rou += pv
        else:
            d['bunga'] = liab * r_; liab += d['bunga']
        d['bayar'] = bayar; liab -= bayar
        d['peny'] = pv / SEWA_MASA; rou -= d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
    LS[t] = d

MASA_MANFAAT = int(g('L1.12.MASA_MANFAAT'))
SISA_MASA_AWAL = g('L1.12.SISA_MASA_AWAL')
PRE0 = sa('L1.12.PREPAID_SALDO')
cic_awal = PRE0 / (SISA_MASA_AWAL if SISA_MASA_AWAL else MASA_MANFAAT)
PREPAID_BAYAR = {t: g('L1.12.PREPAID_BAYAR', t) for t in T if ('L1.12.PREPAID_BAYAR', '', t) in ISI}
PP = {}
pre, sisa_awal = PRE0, PRE0
for t in T:
    am_awal = min(cic_awal, sisa_awal); sisa_awal -= am_awal       # K-65†
    am_baru = sum(v / MASA_MANFAAT for tb, v in PREPAID_BAYAR.items() if mi(tb) <= mi(t) < mi(tb) + MASA_MANFAAT)
    bayar = PREPAID_BAYAR.get(t, F(0))
    PP[t] = dict(awal=pre, bayar=bayar, am_awal=am_awal, am_baru=am_baru, amort=am_awal + am_baru,
                 akhir=pre + bayar - am_awal - am_baru, sisa_awal=sisa_awal)
    pre = PP[t]['akhir']

# ------------------------------------------------------------------ SDM (K-50..K-58)
BULAN_THR, BULAN_BONUS = int(g('L1.9.BULAN_THR')), int(g('L1.9.BULAN_BONUS'))
TARIF_JAM = g('L1.9.TARIF_JAM_HARIAN')
BPJS_T = {pr: g('L1.9.TARIF_' + pr) for pr in ('KES', 'JHT', 'JKK', 'JKM', 'JP')}
BPJS_B = {pr: g('L1.9.BATAS_' + pr) for pr in ('KES', 'JHT', 'JKK', 'JKM', 'JP')}
HBG, HBB, HAKR = g('L1.9.HARI_BAYAR_GAJI'), g('L1.9.HARI_BAYAR_BPJS'), g('L1.12.HARI_AKRUAL')
SD = {t: {} for t in T}
thr_b = {k: sa('L1.9.UTANG_THR', k=k) for k in K}; bon_b = {k: sa('L1.9.UTANG_BONUS', k=k) for k in K}
for t in T:
    nmon = int(t[-2:])
    for k in K:
        hc = g('L1.9.HC_DASAR', k=k) + g('L1.9.HC_KHUSUS', k=k)
        dasar = (g('L1.9.GAJI_POKOK', k=k) + g('L1.9.TUNJANGAN', k=k)) * IUPAH[t] * SKU[t]
        gaji = hc * dasar * (1 + g('L1.9.LEMBUR_PCT', k=k))
        harian = borong = shiftb = F(0)
        if k == 'LANGSUNG':   # K-52†
            harian = sum(CAP[t]['jo_s'][s] for s in S if BASIS[s] == 'JAM') * TARIF_JAM * IUPAH[t] * SKU[t]
            borong = sum(sum(PR[t][p]['uout'][s] for p in P) * g('L2.E3.TARIF_BORONG', s=s) for s in S if BASIS[s] == 'BORONG') * IUPAH[t] * SKU[t]
            shiftb = sum(CAP[t]['biaya_shift'].values())
        upah_hb = harian + borong + shiftb
        thr = hc * dasar * g('L1.9.FAKTOR_THR', k=k) / 12
        bon = hc * dasar * g('L1.9.FAKTOR_BONUS', k=k) / 12
        prog = {pr: hc * (min(dasar, BPJS_B[pr]) if BPJS_B[pr] else dasar) * BPJS_T[pr] for pr in BPJS_T}
        bpjs = sum(prog.values())
        thr_aw = thr_b[k]; thr_bayar = thr_aw + thr if nmon == BULAN_THR else F(0); thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]; bon_bayar = bon_aw + bon if nmon == BULAN_BONUS else F(0); bon_b[k] = bon_aw + bon - bon_bayar
        tot = gaji + upah_hb + thr + bon + bpjs
        ug = (gaji + upah_hb) * HBG / DAYS[t]
        ub = bpjs * HBB / DAYS[t]
        SD[t][k] = dict(hc=hc, dasar=dasar, gaji=gaji, harian=harian, borong=borong, shiftb=shiftb, upah_hb=upah_hb, thr=thr, bon=bon,
                        prog=prog, bpjs=bpjs, tot=tot, ug=ug, ub=ub, thr_aw=thr_aw, thr_bayar=thr_bayar, thr_ak=thr_b[k],
                        bon_ak=bon_b[k], bon_bayar=bon_bayar)

# ------------------------------------------------------------------ biaya produksi (K-28..K-35)
EN_UNIT = {}
for p in P:
    EN_UNIT[(p, GIL, 'listrik')] = g('L3.PRD05.LISTRIK_GILING', p=p)
    EN_UNIT[(p, PEL, 'listrik')] = g('L3.PRD05.LISTRIK_PELET', p=p)
    EN_UNIT[(p, PEL, 'uap')] = g('L3.PRD05.UAP_TON', p=p)
HENERGI = {j: g('L3.PRD05.HARGA_ENERGI_L3', j=j) for j in J}
POOL_ID = {'listrik pabrik': 'L2.E3.POOL_LISTRIK_DASAR', 'air dan utilitas': 'L2.E3.POOL_AIR_DASAR',
           'pemeliharaan mesin': 'L2.E3.POOL_PEML_MESIN_DASAR', 'pemeliharaan bangunan': 'L2.E3.POOL_PEML_BANG_DASAR',
           'rumah tangga pabrik': 'L2.E3.POOL_RT_PABRIK_DASAR', 'mutu dan sanitasi': 'L2.E3.POOL_MUTU_DASAR',
           'asuransi pabrik': 'L2.E3.POOL_ASURANSI_PABRIK_DASAR'}
POOL_TARIF_ID = {'listrik pabrik': 'L2.E3.POOL_LISTRIK_TARIF', 'air dan utilitas': 'L2.E3.POOL_AIR_TARIF',
                 'pemeliharaan mesin': 'L2.E3.POOL_PEML_MESIN_TARIF'}
PORSI_BERSAMA = g('L2.E3.PORSI_BERSAMA')
POOL_VAR = {gg: g('L2.E3.POOL_VAR_PCT', g=gg) for gg in G}
LUAS = {p: g('L2.E3.LUAS_PRODUK', p=p) for p in P}
HARI_WIP = {p: g('L2.E3.HARI_WIP', p=p) for p in P}
CO = {t: {} for t in T}
wip_b = {p: sa('L2.E3.SALDO_WIP', p=p) for p in P}
fgv_b = {p: sa('L2.E3.SALDO_JADI', p=p) for p in P}
for t in T:
    I = IINF[t]; cap = CAP[t]
    en = {}
    for p in P:
        d = {(s, j): PR[t][p]['uin'][s] * q * HENERGI[j] * I * SKE[t] for (pp, s, j), q in EN_UNIT.items() if pp == p}
        en[p] = dict(rinci=d, tot=sum(d.values()))
    peny_pabrik = sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == 'PABRIK') + (LS[t]['peny'] if SEWA_TUJ == 'PABRIK' else 0)
    pool = {'SDM tidak langsung': SD[t]['TIDAK_LANGSUNG']['tot'] * PORSI_BERSAMA,
            'staf pabrik': SD[t]['STAF_PABRIK']['tot'] * PORSI_BERSAMA, 'penyusutan pabrik': peny_pabrik * PORSI_BERSAMA}
    for gg, id_ in POOL_ID.items():
        pool[gg] = g(id_) * I * (SKE[t] if gg == 'listrik pabrik' else 1)
    gerak = {gg: g(POOL_TARIF_ID[gg]) * cap['jm_tot'] * I * (SKE[t] if gg == 'listrik pabrik' else 1) for gg in POOL_TARIF_ID}
    gerak_tot = sum(gerak.values())
    ovh_gerak = {p: gerak_tot * cap['jm_p'][p] / cap['jm_tot'] for p in P}
    basis = {}
    for gg in G:
        if gg in ('SDM tidak langsung', 'staf pabrik', 'rumah tangga pabrik'): basis[gg] = cap['jo_p']
        elif gg == 'pemeliharaan bangunan': basis[gg] = LUAS
        elif gg == 'mutu dan sanitasi': basis[gg] = {p: PR[t][p]['prod'] for p in P}
        else: basis[gg] = cap['jm_p']
    var = {gg: pool[gg] * POOL_VAR[gg] for gg in G}
    tet = {gg: pool[gg] - var[gg] for gg in G}
    serap = {gg: tet[gg] * cap['fs'] for gg in G}
    idle = sum(tet[gg] - serap[gg] for gg in G)
    alok = {p: {gg: (var[gg] + serap[gg]) * basis[gg][p] / sum(basis[gg].values()) for gg in G} for p in P}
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
        den = r['awal'] + r['prod']
        cpp = (fgv_b[p] + sel) / den if den else F(0)
        hpp = r['jual'] * cpp; afk = r['hapus'] * cpp
        fg1 = fgv_b[p] + sel - hpp - afk
        CO[t][p] = dict(bahan=bahan, bahan_m=bahan_m, upah=upah[p], en=en[p], ovh=ovh, ovh_alok=ovh_alok, ovh_gerak=ovh_gerak[p],
                        alok=alok[p], kredit=KREDIT[t][p], biaya=biaya, wip0=wip_b[p], wip1=wip1, sel=sel, fg0=fgv_b[p],
                        cpp=cpp, hpp=hpp, afk=afk, fg1=fg1)
        wip_b[p] = wip1; fgv_b[p] = fg1
    CO[t]['_'] = dict(pool=pool, gerak=gerak, gerak_tot=gerak_tot, var=var, tet=tet, serap=serap, idle=idle, basis=basis,
                      peny_pabrik=peny_pabrik)

# ------------------------------------------------------------------ lapis umum: penjualan, beban, pajak, kas
TPPN, PMASUK = g('L1.13.TARIF_PPN'), g('L1.13.PORSI_PPN_MASUKAN')
PKENA = {c: g('L1.13.PORSI_KENA_PPN', c=c) for c in C}
TPPH, RUGI0 = g('L1.13.TARIF_PPH'), g('L1.13.RUGI_FISKAL_AWAL')
GA_ID = ['L1.10.SEWA_KANTOR_DASAR', 'L1.10.UTIL_KANTOR_DASAR', 'L1.10.KOMUNIKASI_DASAR', 'L1.10.ATK_DASAR', 'L1.10.PERJALANAN_DASAR',
         'L1.10.PROFESIONAL_DASAR', 'L1.10.IZIN_DASAR', 'L1.10.ASURANSI_DASAR', 'L1.10.TI_DASAR', 'L1.10.PEML_KANTOR_DASAR',
         'L1.10.REPRESENTASI_DASAR', 'L1.10.SUMBANGAN_DASAR', 'L1.10.BANK_DASAR', 'L1.10.LAIN_UMUM_DASAR']
FJ = {f: g('L1.12.JENIS', f=f) for f in FAS}
KI = [f for f in FAS if FJ[f] == 'BERJANGKA'][0]; RK = [f for f in FAS if FJ[f] == 'REVOLVER'][0]
BUNGA = {f: g('L1.12.BUNGA_PCT', f=f) for f in FAS}
PLAFON, KAS_MIN = g('L1.12.PLAFON', f=RK), g('L1.12.KAS_MIN')
PAJAK_TG0 = sa('L1.13.PAJAK_TANGGUHAN_SALDO')

O = dict(kas=sa('L1.15.KAS'), piut={c: sa('L1.14.PIUTANG', c=c) for c in C}, ckpn={c: sa('L1.14.CKPN_SALDO', c=c) for c in C},
         bahan={m: sa('L2.E3.SALDO_BAHAN', m=m) for m in M}, wip={p: sa('L2.E3.SALDO_WIP', p=p) for p in P},
         fg={p: sa('L2.E3.SALDO_JADI', p=p) for p in P}, ikv=sa('L2.E3.SALDO_IKUTAN', b=DEBU),
         prepaid=PRE0, akrual=sa('L1.12.AKRUAL'), provisi=sa('L1.12.PROVISI'), ub=sa('L1.14.UTANG_BAHAN'), ul=sa('L1.14.UTANG_LAIN'),
         thr={k: sa('L1.9.UTANG_THR', k=k) for k in K}, gaji={k: sa('L1.9.UTANG_GAJI', k=k) for k in K},
         bpjs={k: sa('L1.9.UTANG_BPJS', k=k) for k in K}, bonus={k: sa('L1.9.UTANG_BONUS', k=k) for k in K},
         imb=sa('L1.9.LIAB_IMBALAN'), ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'),
         pinj={f: sa('L1.12.PINJAMAN', f=f) for f in FAS}, modal=sa('L1.13.MODAL'), sl=sa('L1.13.SALDO_LABA'), oci=sa('L1.13.AKUM_OCI'))
def bs_open():
    pers = sum(O['bahan'].values()) + sum(O['wip'].values()) + sum(O['fg'].values()) + O['ikv']
    mka = sum(O['piut'].values()) - sum(O['ckpn'].values()) + pers + O['prepaid']
    mkl = (O['ub'] + O['ul'] + O['akrual'] + sum(O['thr'].values()) + sum(O['gaji'].values()) + sum(O['bpjs'].values())
           + sum(O['bonus'].values()) + O['imb'] + O['pph'] + O['ppn'] + O['provisi'])
    fa = sum(AS[a]['h0'] - AS[a]['ak0'] + AS[a]['adp0'] for a in A)
    aset = O['kas'] + mka + fa + sa('L1.12.ROU', l=SEWA) + PAJAK_TG0
    liab = mkl + sum(O['pinj'].values()) + sa('L1.12.LIAB_SEWA', l=SEWA)
    return dict(mka=mka, mkl=mkl, aset=aset, liab=liab, pers=pers, fa=fa, ek=O['modal'] + O['sl'] + O['oci'])
OPEN = bs_open()

R = {}
st = dict(kas=O['kas'], piut=dict(O['piut']), ckpn=dict(O['ckpn']), akr=O['akrual'], ub=O['ub'], ul=O['ul'], imb=O['imb'],
          ppn=O['ppn'], pph=O['pph'], ki=O['pinj'][KI], rk=O['pinj'][RK], modal=O['modal'], ug=dict(O['gaji']), ubp=dict(O['bpjs']),
          sl=O['sl'], oci=O['oci'], prov=O['provisi'], ptg=PAJAK_TG0, lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0))
prev = dict(mka=OPEN['mka'], mkl=OPEN['mkl'])

for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]
    # pendapatan (K-10..K-16)
    rev = {}
    for p in P:
        for c in C:
            v = VOL[(p, c, t)]; h = g('L2.E3.HARGA', t, p=p, c=c) * SKH[t]
            kot = v * h
            pot = kot * g('L2.E3.DISKON_PCT', t, p=p, c=c); kl = kot * g('L2.E3.KLAIM_PCT', t, p=p, c=c)
            ret = g('L2.E3.RETUR_PCT', t, p=p, c=c) * (kot - pot)
            rev[(p, c)] = dict(v=v, h=h, kot=kot, pot=pot, kl=kl, ret=ret, neto=kot - pot - kl - ret)
    neto_c = {c: sum(rev[(p, c)]['neto'] for p in P) for c in C}
    pd_ik = IK[t]['pdpt']
    pend = sum(neto_c.values()) + pd_ik
    # beban pokok (K-37)
    hpp_p = sum(CO[t][p]['hpp'] for p in P); afk = sum(CO[t][p]['afk'] for p in P); idle = CO[t]['_']['idle']
    hpp_ik = IK[t]['hpp']
    hpp = hpp_p + idle + afk + hpp_ik
    # beban penjualan (K-40..K-44†)
    vol_c = {c: sum(VOL[(p, c, t)] for p in P) for c in C}
    kirim = sum(vol_c[c] * g('L1.8.KIRIM_UNIT', t, c=c) for c in C)
    komisi = sum(neto_c[c] * g('L1.8.KOMISI_PCT', t, c=c) for c in C)
    promosi = g('L1.8.PROMOSI_DASAR', t) * I
    listing = sum(g('L1.8.LISTING', t, c=c) for c in C)
    olah_ik = IK[t]['olah']
    piut = {c: neto_c[c] * (1 + PKENA[c] * TPPN) * g('L1.14.DSO', t, c=c) / D for c in C}
    ckpn = {c: piut[c] * g('L1.14.CKPN_PCT', t, c=c) for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == 'JUAL') + (LS[t]['peny'] if SEWA_TUJ == 'JUAL' else 0)
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + olah_ik
    # beban umum (K-45†)
    ga = {id_: g(id_, t, d=DEPT) * I for id_ in GA_ID}
    ga_tot = sum(ga.values())
    peny_umum = sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == 'UMUM') + (LS[t]['peny'] if SEWA_TUJ == 'UMUM' else 0)
    imbal = g('L1.9.IMBALAN_KERJA', t)
    alok_bersama = g('L1.18.BIAYA_BERSAMA', t) * g('L1.18.PORSI_ENTITAS', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + imbal + PP[t]['amort'] + alok_bersama
    # lain-lain, keuangan (K-100)
    laba_lepas = sum(FA[t][a]['laba'] for a in A)
    prov_beban = g('L1.12.PROVISI_BEBAN', t)
    lain_in = g('L1.15.LAIN_LAIN', t)
    lain = laba_lepas + lain_in - prov_beban
    ebit = pend - hpp - bj - bu + lain
    peny_tot = sum(FA[t][a]['peny'] for a in A) + LS[t]['peny']
    bunga_ki = st['ki'] * BUNGA[KI] / 12
    bunga_rk = st['rk'] * BUNGA[RK] / 12
    pdpt_bunga = g('L1.15.PDPT_BUNGA', t)
    keu = bunga_ki + bunga_rk + LS[t]['bunga'] - pdpt_bunga
    lsp = ebit - keu
    # PPh (K-83), pajak tangguhan (K-85†)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += g('L1.13.KOREKSI', t)
    pkp = st['lsp_ytd'] + st['kor_ytd'] - RUGI0
    pph_ytd = max(F(0), pkp) * TPPH
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    ptg = g('L1.13.PAJAK_TANGGUHAN_SALDO', t) if ('L1.13.PAJAK_TANGGUHAN_SALDO', '', t) in ISI or ('L1.13.PAJAK_TANGGUHAN_SALDO', '', '*') in ISI else st['ptg']
    b_tg = st['ptg'] - ptg
    lb = lsp - pph - b_tg
    ukur = g('L1.9.UKUR_ULANG', t)
    oci = -ukur
    # PPN (K-80†..K-82†)
    ppn_k = sum(neto_c[c] * PKENA[c] for c in C) * TPPN + pd_ik * TPPN
    beli_b = sum(BH[t][m]['beli_rp'] for m in M)
    pool_tunai = sum(CO[t]['_']['pool'][gg] for gg in POOL_ID) + CO[t]['_']['gerak_tot']
    energi = sum(CO[t][p]['en']['tot'] for p in P)
    dasar_lain = ga_tot + pool_tunai + energi + kirim + promosi + listing + olah_ik
    capex = sum(FA[t][a]['capex'] for a in A)
    ppn_m = (beli_b + dasar_lain + capex) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph25 = g('L1.13.PPH25', t); pph29 = g('L1.13.BAYAR_PPH29', t)
    pph_akhir = st['pph'] + pph - pph25 - pph29
    # modal kerja (K-90†..K-96†)
    ub = beli_b * (1 + TPPN * PMASUK) * g('L1.14.DPO_BAHAN', t) / D
    ul = dasar_lain * (1 + TPPN * PMASUK) * g('L1.14.DPO_LAIN', t) / D
    akr = (ga_tot + pool_tunai + energi) * HAKR / D
    pesangon = g('L1.9.BAYAR_PESANGON', t)
    imb = st['imb'] + imbal - pesangon + ukur
    prov = st['prov'] + prov_beban - g('L1.12.PROVISI_PAKAI', t)
    pers_b = sum(BH[t][m]['ev'] for m in M); pers_w = sum(CO[t][p]['wip1'] for p in P); pers_j = sum(CO[t][p]['fg1'] for p in P)
    pers_i = IK[t]['ev']
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    mka = sum(piut.values()) - sum(ckpn.values()) + pers_b + pers_w + pers_j + pers_i + PP[t]['akhir']
    mkl = ub + ul + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + prov
    # arus kas (K-103†)
    op = lb + peny_tot + b_tg - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl']) - ukur
    hasil = sum(FA[t][a]['hasil'] for a in A)
    inv = hasil - capex
    cair = g('L1.12.CAIR', t, f=KI); angs = g('L1.12.ANGSURAN', t, f=KI)
    setor_modal = g('L1.13.SETOR_MODAL', t); dividen = g('L1.13.DIVIDEN', t)
    fin0 = cair - angs - LS[t]['pokok'] + setor_modal - dividen
    kas_pre = st['kas'] + op + inv + fin0
    if kas_pre < KAS_MIN: rv = min(KAS_MIN - kas_pre, PLAFON - st['rk'])
    else: rv = -min(kas_pre - KAS_MIN, st['rk'])
    fin = fin0 + rv
    kas = kas_pre + rv
    # kas metode langsung (pemeriksaan independen)
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['upah_hb'] - (SD[t][k]['ug'] - st['ug'][k]) + SD[t][k]['bpjs'] - (SD[t][k]['ub'] - st['ubp'][k])
                  + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    masuk = (sum(neto_c[c] * (1 + PKENA[c] * TPPN) for c in C) - (sum(piut.values()) - sum(st['piut'].values()))
             + pd_ik * (1 + TPPN) + hasil + pdpt_bunga + lain_in + max(F(0), rv) + cair + setor_modal)
    keluar = (beli_b * (1 + TPPN * PMASUK) - (ub - st['ub']) + dasar_lain * (1 + TPPN * PMASUK) - (ul - st['ul']) - (akr - st['akr'])
              + komisi + alok_bersama + sdm_kas + pesangon + PP[t]['bayar'] + capex * (1 + TPPN * PMASUK) + LS[t]['bayar']
              + bunga_ki + bunga_rk + angs + setor + pph25 + pph29 + dividen + max(F(0), -rv) + g('L1.12.PROVISI_PAKAI', t))
    kas_langsung = st['kas'] + masuk - keluar
    # neraca (K-102†)
    fa_h = sum(FA[t][a]['h'] for a in A); fa_ak = sum(FA[t][a]['ak'] for a in A); adp = sum(FA[t][a]['adp'] for a in A)
    ki = st['ki'] + cair - angs; rk = st['rk'] + rv
    sl = st['sl'] + lb - dividen
    akum_oci = st['oci'] + oci
    modal = st['modal'] + setor_modal
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + ptg
    liab = mkl + ki + rk + LS[t]['liab']
    ek = modal + sl + akum_oci
    R[t] = dict(rev=rev, neto_c=neto_c, pd_ik=pd_ik, pend=pend, hpp_p=hpp_p, idle=idle, afk=afk, hpp_ik=hpp_ik, hpp=hpp,
                vol_c=vol_c, kirim=kirim, komisi=komisi, promosi=promosi, listing=listing, olah_ik=olah_ik, piut=piut,
                ckpn=ckpn, ckpn0=sum(st['ckpn'].values()), piut0=sum(st['piut'].values()), bck=bck, peny_jual=peny_jual,
                bj=bj, ga=ga, ga_tot=ga_tot, peny_umum=peny_umum, imbal=imbal, bu=bu, laba_lepas=laba_lepas, lain_in=lain_in,
                prov_beban=prov_beban, lain=lain, ebit=ebit, peny_tot=peny_tot, ebitda=ebit + peny_tot, bunga_ki=bunga_ki,
                bunga_rk=bunga_rk, pdpt_bunga=pdpt_bunga, keu=keu, lsp=lsp, pkp=pkp, pph_ytd=pph_ytd, pph=pph, b_tg=b_tg, ptg=ptg,
                lb=lb, oci=oci, lk=lb + oci, ppn_k=ppn_k, beli_b=beli_b, pool_tunai=pool_tunai, energi=energi,
                dasar_lain=dasar_lain, capex=capex, ppn_m=ppn_m, setor=setor, ppn_awal=st['ppn'], ppn_akhir=ppn_akhir,
                pph_awal=st['pph'], pph25=pph25, pph29=pph29, pph_akhir=pph_akhir, ub=ub, ul=ul, akr=akr, imb=imb, prov=prov,
                pesangon=pesangon, pers_b=pers_b, pers_w=pers_w, pers_j=pers_j, pers_i=pers_i, thr=thr, bon=bon, ug=ug, ubp=ubp,
                mka=mka, mkl=mkl, mka0=prev['mka'], mkl0=prev['mkl'], op=op, hasil=hasil, inv=inv, cair=cair, angs=angs,
                dividen=dividen, setor_modal=setor_modal, fin0=fin0, kas_pre=kas_pre, rv=rv, fin=fin, kas0=st['kas'], kas=kas,
                kas_langsung=kas_langsung, fa_h=fa_h, fa_ak=fa_ak, adp=adp, ki=ki, rk=rk, sl=sl, sl0=st['sl'], modal=modal,
                akum_oci=akum_oci, aset=aset, liab=liab, ek=ek, rou=LS[t]['rou'], liab_sewa=LS[t]['liab'], prepaid=PP[t]['akhir'],
                ki0=st['ki'], rk0=st['rk'], sdm_kas=sdm_kas, imb0=st['imb'], alok_bersama=alok_bersama)
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, ki=ki, rk=rk, sl=sl,
              oci=akum_oci, modal=modal, prov=prov, ptg=ptg, ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K})
    prev = dict(mka=mka, mkl=mkl)

# ------------------------------------------------------------------ pemeriksaan sendiri
def periksa():
    out = []
    out.append(('awal', 'jumlah tb_awal', sum(TB0.values())))
    out.append(('awal', 'aset - liab - ekuitas pembuka', OPEN['aset'] - OPEN['liab'] - OPEN['ek']))
    for t in T:
        x = R[t]
        out.append((t, 'aset - liab - ekuitas', x['aset'] - x['liab'] - x['ek']))
        out.append((t, 'kas tidak langsung - kas langsung', x['kas'] - x['kas_langsung']))
        out.append((t, 'kas awal + arus kas bersih - kas akhir', x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']))
        for p in P:
            r = PR[t][p]
            out.append((t, f'mutasi barang jadi unit {p}', r['awal'] + r['prod'] - r['jual'] - r['hapus'] - r['akhir']))
            c = CO[t][p]
            out.append((t, f'mutasi barang jadi Rp {p}', c['fg0'] + c['sel'] - c['hpp'] - c['afk'] - c['fg1']))
            out.append((t, f'mutasi WIP {p}', c['wip0'] + c['biaya'] - c['sel'] - c['wip1']))
            for s in S:
                assert r['susut'][s] >= 0, (t, p, s)
        for m in M:
            h = BH[t][m]
            out.append((t, f'mutasi bahan Rp {m}', h['sv'] + h['beli_rp'] - h['use_rp'] - h['ev']))
            out.append((t, f'pemakaian bahan per produk {m}', h['use_rp'] - sum(CO[t][p]['bahan_m'][m] for p in P)))
        k = IK[t]
        out.append((t, 'mutasi ikutan Rp', k['sv'] + k['masuk'] - k['hpp'] - k['ev']))
        out.append((t, 'kredit ikutan - nilai masuk persediaan ikutan', sum(KREDIT[t].values()) - k['masuk']))
        c_ = CO[t]['_']
        out.append((t, 'pool dasar - (alokasi + menganggur)', sum(c_['pool'].values()) - sum(CO[t][p]['ovh_alok'] for p in P) - c_['idle']))
        out.append((t, 'gerak - alokasi gerak', c_['gerak_tot'] - sum(CO[t][p]['ovh_gerak'] for p in P)))
        out.append((t, 'SDM langsung - upah produk', SD[t]['LANGSUNG']['tot'] - sum(CO[t][p]['upah'] for p in P)))
        out.append((t, 'saldo laba: awal + laba - dividen - akhir', x['sl0'] + x['lb'] - x['dividen'] - x['sl']))
    return out

# ------------------------------------------------------------------ Revisi 11: biaya konversi diserap (KEBIJAKAN bagian O, K-34)
KONV, DISERAP, LRK = {}, {}, {}      # per bulan: biaya konversi per produk; saldo kumulatif BIAYA_DISERAP; akun laba rugi lengkap kumulatif
_ser, _lr, _lbk = F(0), {}, F(0)
for t in T:
    x = R[t]; c_ = CO[t]['_']
    # K-33 upah langsung + K-28 energi proses + K-32/K-29a overhead (alokasi pool + bagian mengikuti kegiatan)
    KONV[t] = {p: dict(upah=CO[t][p]['upah'], energi=CO[t][p]['en']['tot'], alok=CO[t][p]['ovh_alok'], gerak=CO[t][p]['ovh_gerak']) for p in P}
    konv = sum(sum(d.values()) for d in KONV[t].values())
    # pemeriksaan silang dari sisi sifat biaya
    silang = SD[t]['LANGSUNG']['tot'] + sum(c_['pool'].values()) + c_['gerak_tot'] + x['energi'] - c_['idle']
    assert konv == silang, (t, konv, silang)
    _ser -= konv; DISERAP[t] = _ser
    # akun laba rugi lengkap menurut sifat, untuk hubungan kontrol TB (2); yang tidak ditulis di kunci.csv tetap dihitung di sini
    bulan = {'PENJUALAN': -sum(r_['kot'] for r_ in x['rev'].values()), 'POTONGAN': sum(r_['pot'] for r_ in x['rev'].values()),
             'KLAIM': sum(r_['kl'] for r_ in x['rev'].values()), 'RETUR': sum(r_['ret'] for r_ in x['rev'].values()),
             'PDPT_SAMPINGAN': -x['pd_ik'], 'HPP': x['hpp_p'], 'IDLE': x['idle'], 'AFKIR': x['afk'], 'HPP_IKUTAN': x['hpp_ik'],
             'ENERGI': x['energi'], 'OVH_* (tujuh pool tunai)': x['pool_tunai'],
             'GAJI_POKOK': sum(SD[t][k]['gaji'] for k in K), 'UPAH_HARIAN': sum(SD[t][k]['upah_hb'] for k in K),
             'THR': sum(SD[t][k]['thr'] for k in K), 'BONUS': sum(SD[t][k]['bon'] for k in K), 'BPJS_*': sum(SD[t][k]['bpjs'] for k in K),
             'IMBALAN': x['imbal'], 'PENY': sum(FA[t][a_]['peny'] for a_ in A), 'PENY_ROU': LS[t]['peny'],
             'KIRIM': x['kirim'], 'KOMISI': x['komisi'], 'PROMOSI': x['promosi'], 'LISTING': x['listing'], 'CKPN_BEBAN': x['bck'],
             'JUAL_KHUSUS': x['olah_ik'], 'GA_*': x['ga_tot'], 'AMORT_PREPAID': PP[t]['amort'], 'JASA_MANAJEMEN': x['alok_bersama'],
             'LABA_JUAL_ASET': -x['laba_lepas'], 'LAIN_LAIN': -(x['lain_in']), 'PROVISI_BEBAN': x['prov_beban'], 'PDPT_BUNGA': -(x['pdpt_bunga']),
             'BUNGA_BANK': x['bunga_ki'] + x['bunga_rk'], 'BUNGA_SEWA': LS[t]['bunga'], 'PAJAK_KINI': x['pph'], 'PAJAK_TANGGUHAN': x['b_tg'],
             'BIAYA_DISERAP': -konv}
    for k_, v_ in bulan.items(): _lr[k_] = _lr.get(k_, F(0)) + v_
    LRK[t] = dict(_lr); _lbk += x['lb']
    assert sum(LRK[t].values()) == -_lbk + LRK[t]['IDLE'], (t, float(sum(LRK[t].values()) + _lbk - LRK[t]['IDLE']))
    LRK[t]['_lb_kum'] = _lbk

if __name__ == '__main__':
    for t in T:
        x = R[t]; cap = CAP[t]
        print('==', t, 'hk', cap['hk'])
        print(' prod', {p: round(float(PR[t][p]['prod']), 3) for p in P})
        print(' uin', {p: [round(float(PR[t][p]['uin'][s]), 3) for s in S] for p in P})
        print(' util', {s: round(float(cap['util'][s]), 4) for s in S}, 'fs', round(float(cap['fs']), 6), 'shift', cap['shift'])
        for p in P:
            c = CO[t][p]
            print('  ', p, 'bahan', rnd(c['bahan']), 'upah', rnd(c['upah']), 'en', rnd(c['en']['tot']), 'ovh', rnd(c['ovh']),
                  'kredit', rnd(c['kredit']), 'cpp', rnd(c['cpp']))
        k = IK[t]; print('  ikutan bentuk', round(float(k['bentuk']), 3), 'jual', round(float(k['ju']), 3), 'akhir', round(float(k['eu']), 3))
        for m in M:
            h = BH[t][m]
            print('  ', m, 'pakai', round(float(h['use']), 2), 'beli', round(float(h['beli']), 2), 'harga', round(float(h['h']), 2),
                  'avg', round(float(h['avg']), 2))
        print(' pend', rnd(x['pend']), 'hpp', rnd(x['hpp']), 'idle', rnd(x['idle']), 'bj', rnd(x['bj']), 'bu', rnd(x['bu']),
              'ebit', rnd(x['ebit']), 'lb', rnd(x['lb']))
        print(' kas', rnd(x['kas']), 'op', rnd(x['op']), 'rv', rnd(x['rv']), 'rk', rnd(x['rk']), 'ppn', rnd(x['ppn_akhir']),
              'pph', rnd(x['pph_akhir']))
    bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
    print('periksa: selisih tidak nol =', bad)
