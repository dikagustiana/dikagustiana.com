# Hitung tangan KUNCI PRD-17 (penyusun kunci), langsung dari KEBIJAKAN.md PRD-17 dan masukan/ apa adanya.
# Tidak membaca registry, mesin, paket, atau tertutup. Presisi penuh (Fraction); pembulatan hanya saat menulis.
import csv, math
from fractions import Fraction as F

OUT = '/home/claude/backtest/PRD-17'
MAS = OUT + '/masukan'

# ------------------------------------------------------------------ baca masukan
def rd(path):
    with open(path, encoding='utf-8') as f:
        return list(csv.DictReader(f))

def norm_idx(s):
    if not s: return ()
    return tuple(sorted(tuple(x.split('=', 1)) for x in s.split('|')))

def tonum(v):
    try: return F(v)
    except (ValueError, ZeroDivisionError): return v

ANG = rd(MAS + '/anggota.csv')
PER = rd(MAS + '/periode.csv')
ISI = {}
for r in rd(MAS + '/isian.csv'):
    ISI[(r['id'], norm_idx(r['indeks']), r['periode'])] = tonum(r['nilai'])
SAW = {}
for r in rd(MAS + '/saldo_awal.csv'):
    SAW[(r['id'], norm_idx(r['indeks']))] = F(r['nilai'])
TBA = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}

T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}

def mem(d): return [r['anggota'] for r in ANG if r['dimensi'] == d]
def attr(d, a):
    for r in ANG:
        if r['dimensi'] == d and r['anggota'] == a:
            return dict(x.split('=', 1) for x in r['atribut'].split(';')) if r['atribut'] else {}
    return {}

P, C, S, M, J, G = mem('p'), mem('c'), mem('s'), mem('m'), mem('j'), mem('g')
K, A, LS_, FAS = mem('k'), mem('a'), mem('l'), mem('f')
DEPT = mem('d')

def V(id_, t='*', default=F(0), **idx):
    key = tuple(sorted(idx.items()))
    if t != '*' and (id_, key, t) in ISI: return ISI[(id_, key, t)]
    if (id_, key, '*') in ISI: return ISI[(id_, key, '*')]
    return default

def SA(id_, **idx): return SAW.get((id_, tuple(sorted(idx.items()))), F(0))

def ti(t): return T.index(t)
def mi(ym):
    y, m = str(ym).split('-'); return int(y) * 12 + int(m) - 1

# ------------------------------------------------------------------ util tampilan
def fmt(x, d=2):
    x = F(x); s = f"{float(x):,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def rnd(x):
    x = F(x)
    return int(math.floor(x + F(1, 2))) if x >= 0 else -int(math.floor(-x + F(1, 2)))

# ------------------------------------------------------------------ indeks (K-07), skenario (K-08)
IINF, IUPAH = {}, {}
a_, b_ = F(1), F(1)
for t in T:
    a_ *= 1 + V('L1.1.INFLASI', t); b_ *= 1 + V('L1.1.NAIK_UPAH', t)
    IINF[t], IUPAH[t] = a_, b_
SK = {t: dict(vol=V('L1.17.SKEN_VOL', t), harga=V('L1.17.SKEN_HARGA', t), bahan=V('L1.17.SKEN_BAHAN', t),
              energi=V('L1.17.SKEN_ENERGI', t), upah=V('L1.17.SKEN_UPAH', t)) for t in T}
HK = {t: DAYS[t] - V('L1.1.HARI_LIBUR', t) for t in T}

# ------------------------------------------------------------------ stasiun dan rute (K-21)
GRUP = {s: V('L3.PRD17.GRUP_STASIUN', s=s, default='') for s in S}
BASIS_UPAH = {s: V('L3.PRD17.BASIS_UPAH_L3', s=s, default='') for s in S}
def lewat(p, s): return V('L2.E2.TIDAK_LEWAT', p=p, s=s, default='') != 'YA'
REJ = {(p, s): V('L3.PRD17.REJECT_STASIUN', p=p, s=s) for p in P for s in S}

def faktor_hilir(p, s):
    f = F(1)
    for s2 in S[S.index(s):]:
        if lewat(p, s2): f *= 1 - REJ[(p, s2)]
    return f

# ------------------------------------------------------------------ harga landed (K-26) dan harga jual resin (K-10a)
def landed(m, t):
    sus = V('L3.PRD17.SUSUT_TERIMA', t, m=m)
    if sus == 1: return F(0)
    return (V('L3.PRD17.HARGA_PO', t, m=m) * (1 - V('L3.PRD17.POTONGAN_LOT', t, m=m)) + V('L3.PRD17.ONGKOS_ANGKUT', t, m=m)) / (1 - sus)
LANDED = {t: {m: landed(m, t) for m in M} for t in T}
HBAHAN = {t: {m: (LANDED[t][m] + V('L2.E2.HARGA_USD', t, m=m) * V('L1.1.KURS', t)) * (1 + SK[t]['bahan']) for m in M} for t in T}

KELB = {m: V('L3.PRD17.KELOMPOK_BAHAN', m=m, default='') for m in M}
def resep(p, m, t='*'):
    if KELB[m] == 'CAMPURAN':
        return V('L3.PRD17.GRAM_PCS', t, p=p) * V('L3.PRD17.PORSI_CAMPURAN', t, p=p, m=m) / 1000
    if m == 'tinta cetak': return V('L3.PRD17.TINTA_PCS', t, p=p)
    if m == 'perekat': return V('L3.PRD17.PEREKAT_PCS', t, p=p)
    if m == 'film laminasi': return V('L3.PRD17.FILM_LAMINASI_PCS', t, p=p)
    return F(0)
RESEP = {t: {(p, m): resep(p, m, t) for p in P for m in M} for t in T}
RESEP_CAMP = {t: {(p, m): (RESEP[t][(p, m)] if KELB[m] == 'CAMPURAN' else F(0)) for p in P for m in M} for t in T}

HJ = {t: {p: V('L3.PRD17.HARGA_KONVERSI', t, p=p) + V('L3.PRD17.PASS_THROUGH', t, p=p) * HBAHAN[t]['resin'] * RESEP[t][(p, 'resin')]
          for p in P} for t in T}

# ------------------------------------------------------------------ penjualan (K-10..K-14)
VOL = {t: {(p, c): V('L2.E2.VOL_JUAL', t, p=p, c=c) * (1 + SK[t]['vol']) for p in P for c in C} for t in T}
REV = {t: {} for t in T}
for t in T:
    for p in P:
        for c in C:
            v = VOL[t][(p, c)]; h = HJ[t][p] * (1 + SK[t]['harga'])
            kot = v * h
            pot = kot * V('L3.PRD17.DISKON_KANAL', t, c=c)
            kl = kot * V('L2.E2.KLAIM_PCT', t, p=p, c=c)
            ret = V('L3.PRD17.RETUR_KANAL', t, p=p, c=c) * (kot - pot)
            REV[t][(p, c)] = dict(v=v, h=h, kot=kot, pot=pot, kl=kl, ret=ret, neto=kot - pot - kl - ret)
JUAL = {t: {p: sum(VOL[t][(p, c)] for c in C) for p in P} for t in T}

# ------------------------------------------------------------------ rencana barang jadi (K-23) dan alur unit (K-21a)
PR = {t: {} for t in T}
for p in P:
    awal = SA('L2.E2.STOK_JADI_UNIT', p=p)
    for i, t in enumerate(T):
        nt = T[i + 1] if i < len(T) - 1 else t
        nxt = JUAL[nt][p]
        target = nxt * V('L3.PRD17.HARI_FG', t, p=p) / DAYS[t]
        hapus = awal * V('L2.E2.PENGHAPUSAN_PCT', t, p=p)
        prod = max(F(0), JUAL[t][p] + target + hapus - awal)
        akhir = awal + prod - JUAL[t][p] - hapus
        uin, uout = {}, {}
        for s in S:
            if lewat(p, s):
                uin[s] = prod / faktor_hilir(p, s); uout[s] = uin[s] * (1 - REJ[(p, s)])
            else:
                uin[s] = F(0); uout[s] = F(0)
        inp = prod / faktor_hilir(p, S[0])
        PR[t][p] = dict(awal=awal, jual=JUAL[t][p], nxt=nxt, target=target, hapus=hapus, prod=prod, akhir=akhir,
                        uin=uin, uout=uout, inp=inp, reject=inp - prod)
        awal = akhir

# ------------------------------------------------------------------ kapasitas, jam, utilisasi, shift (K-20, K-22, K-22a, K-31)
def jm_unit(p, s, t):
    if s == 'molding':
        cav = V('L3.PRD17.CAVITY_AKTIF', t, p=p)
        return V('L3.PRD17.WAKTU_SIKLUS', t, p=p) / cav if cav else F(0)
    if GRUP[s] == 'LAIN': return V('L3.PRD17.JAM_MESIN_LAIN', t, p=p, s=s)
    return F(0)
CAP = {t: {} for t in T}
for t in T:
    hk = HK[t]
    kotor, henti, avail, satu = {}, {}, {}, {}
    for s in S:
        kotor[s] = hk * V('L3.PRD17.SHIFT_L3', t, s=s) * V('L3.PRD17.JAM_SHIFT_L3', t, s=s) * V('L3.PRD17.LINI_L3', t, s=s)
        setup = V('L3.PRD17.SETUP_JAM', t, s=s) * V('L3.PRD17.SETUP_KALI', t, s=s) / kotor[s] if kotor[s] else F(0)
        henti[s] = V('L3.PRD17.HENTI_LAIN_PCT', t, s=s) + setup
        avail[s] = kotor[s] * (1 - henti[s])
        satu[s] = hk * V('L3.PRD17.JAM_SHIFT_L3', t, s=s) * V('L3.PRD17.LINI_L3', t, s=s) * (1 - henti[s])
    JMU = {(p, s): jm_unit(p, s, t) for p in P for s in S}
    JOU = {(p, s): V('L3.PRD17.JAM_ORANG_STD', t, p=p, s=s) for p in P for s in S}
    jm_ps = {(p, s): PR[t][p]['uin'][s] * JMU[(p, s)] for p in P for s in S}
    jo_ps = {(p, s): PR[t][p]['uin'][s] * JOU[(p, s)] for p in P for s in S}
    jm_s = {s: sum(jm_ps[(p, s)] for p in P) for s in S}
    jm_p = {p: sum(jm_ps[(p, s)] for s in S) for p in P}
    jo_p = {p: sum(jo_ps[(p, s)] for s in S) for p in P}
    util = {s: (jm_s[s] / avail[s] if avail[s] else F(0)) for s in S}
    umax = max(util.values())
    kapn = V('L3.PRD17.UTIL_NORMAL', t)
    fs = min(F(1), umax / kapn)
    shift, bshift, kurang = {}, {}, {}
    for s in S:
        cad = V('L2.E2.SHIFT_CADANGAN', t, s=s)
        kurang[s] = max(F(0), jm_s[s] - avail[s])
        if not cad or not satu[s]:
            shift[s] = 0
        else:
            shift[s] = min(int(cad), math.ceil(kurang[s] / satu[s]))
        bshift[s] = shift[s] * V('L2.E2.BIAYA_SHIFT_DASAR', t, s=s) * IUPAH[t] * (1 + SK[t]['upah'])
    CAP[t] = dict(hk=hk, kotor=kotor, henti=henti, avail=avail, satu=satu, JMU=JMU, JOU=JOU, jm_ps=jm_ps, jo_ps=jo_ps,
                  jm_s=jm_s, jm_p=jm_p, jo_p=jo_p, util=util, umax=umax, kapn=kapn, fs=fs, shift=shift, bshift=bshift,
                  kurang=kurang, jm_tot=sum(jm_p.values()), jo_tot=sum(jo_p.values()))

# ------------------------------------------------------------------ bahan (K-24..K-27)
BASISP = {m: V('L2.E2.BASIS_PAKAI', m=m, default='') for m in M}
TITIK = [s for s in S if V('L2.E2.STASIUN_PROSES', s=s, default='') == 'YA']
def pakai_qty(t, p, m):
    r = PR[t][p]; sel = 1 + V('L3.PRD17.SELISIH_PAKAI_STD', t, m=m)
    b = BASISP[m]
    if b == 'PROSES':
        base = sum(r['uout'][s] for s in TITIK) * RESEP[t][(p, m)]
    elif b == 'BAGUS':
        base = r['prod'] * RESEP[t][(p, m)]
    else:
        base = r['inp'] * RESEP[t][(p, m)] * (1 - V('L3.PRD17.REGRIND_PCT', t, p=p))
    return base * sel
USE = {t: {(p, m): pakai_qty(t, p, m) for p in P for m in M} for t in T}
BH = {t: {} for t in T}
for m in M:
    sq, sv = SA('L2.E2.STOK_UNIT', m=m), SA('L2.E2.SALDO_BAHAN', m=m)
    for i, t in enumerate(T):
        nt = T[i + 1] if i < len(T) - 1 else t
        use = sum(USE[t][(p, m)] for p in P)
        use_n = sum(USE[nt][(p, m)] for p in P)
        hs = V('L3.PRD17.HARI_STOK', t, m=m)
        target = use_n * hs / DAYS[t]
        beli = max(F(0), use + target - sq)
        h = HBAHAN[t][m]
        beli_rp = beli * h
        avg = (sv + beli_rp) / (sq + beli) if (sq + beli) else F(0)
        use_rp = use * avg
        BH[t][m] = dict(sq=sq, sv=sv, use=use, use_n=use_n, hs=hs, target=target, beli=beli, h=h, beli_rp=beli_rp,
                        avg=avg, use_rp=use_rp, eq=sq + beli - use, ev=sv + beli_rp - use_rp)
        sq, sv = sq + beli - use, sv + beli_rp - use_rp

# ------------------------------------------------------------------ aset tetap (K-60..K-63), sewa (K-64), prepaid (K-65)
TUJ = {a: attr('a', a).get('L1.11.TUJUAN') or V('L1.11.TUJUAN', a=a, default='') for a in A}
FA = {t: {} for t in T}
for a in A:
    umur = V('L1.11.UMUR', a=a); sisa = V('L1.11.NILAI_SISA', a=a)
    tgl = V('L1.11.TGL', a=a, default=''); siap = V('L1.11.BULAN_SIAP', a=a, default=''); lepas = V('L1.11.BULAN_LEPAS', a=a, default='')
    harga, akum, adp = SA('L1.11.HARGA', a=a), SA('L1.11.AKUM', a=a), SA('L1.11.ADP', a=a)
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=V('L1.11.CAPEX', t, a=a) if (('L1.11.CAPEX', (('a', a),), t) in ISI) else F(0),
                 peny=F(0), lepas_h=F(0), lepas_ak=F(0), hasil=F(0), laba=F(0), pindah=F(0))
        if ('L1.11.HASIL_JUAL', (('a', a),), t) in ISI: d['hasil'] = ISI[('L1.11.HASIL_JUAL', (('a', a),), t)]
        adp += d['capex']
        if siap and str(siap) == t:
            d['pindah'] = adp; harga += adp; adp = F(0)
        if lepas and str(lepas) == t:
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum)
            harga, akum = F(0), F(0)
        else:
            start = str(tgl) if tgl else (str(siap) if siap else None)
            if harga > 0 and start and mi(start) <= mi(t) < mi(start) + int(umur):
                d['peny'] = (harga - sisa) / umur
                akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=TUJ[a])
        FA[t][a] = d

SEWA = {}
for l in LS_:
    mulai = str(V('L1.12.MULAI_SEWA', l=l, default='')); masa = int(V('L1.12.MASA_SEWA', l=l)); disk = V('L1.12.DISKONTO', l=l)
    tuj_l = attr('l', l).get('L1.12.TUJUAN_SEWA') or V('L1.12.TUJUAN_SEWA', l=l, default='')
    r = disk / 12
    bayar_m = ISI.get(('L1.12.BAYAR_SEWA', (('l', l),), mulai), F(0))
    PV = bayar_m * (1 - (1 + r) ** (-masa)) / r * (1 + r) if r else bayar_m * masa
    liab, rou = SA('L1.12.LIAB_SEWA', l=l), SA('L1.12.ROU', l=l)
    SEWA[l] = {}
    for t in T:
        d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0), PV=PV, r=r, tuj=tuj_l)
        if mulai and mi(mulai) <= mi(t) < mi(mulai) + masa:
            if t == mulai:
                d['tambah'] = PV; liab += PV; rou += PV
            else:
                d['bunga'] = liab * r; liab += d['bunga']
            d['bayar'] = ISI.get(('L1.12.BAYAR_SEWA', (('l', l),), t), V('L1.12.BAYAR_SEWA', t, l=l)); liab -= d['bayar']
            d['peny'] = PV / masa; rou -= d['peny']
        d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
        SEWA[l][t] = d
LSX = {t: dict(peny=sum(SEWA[l][t]['peny'] for l in LS_), bunga=sum(SEWA[l][t]['bunga'] for l in LS_),
               bayar=sum(SEWA[l][t]['bayar'] for l in LS_), pokok=sum(SEWA[l][t]['pokok'] for l in LS_),
               liab=sum(SEWA[l][t]['liab'] for l in LS_), rou=sum(SEWA[l][t]['rou'] for l in LS_),
               peny_pabrik=sum(SEWA[l][t]['peny'] for l in LS_ if SEWA[l][t]['tuj'] == 'PABRIK'),
               peny_jual=sum(SEWA[l][t]['peny'] for l in LS_ if SEWA[l][t]['tuj'] == 'JUAL'),
               peny_umum=sum(SEWA[l][t]['peny'] for l in LS_ if SEWA[l][t]['tuj'] == 'UMUM')) for t in T}

PP = {}
pre0 = SA('L1.12.PREPAID_SALDO'); pre = pre0
masa_m = V('L1.12.MASA_MANFAAT'); sisa_aw = V('L1.12.SISA_MASA_AWAL')
cic_awal = pre0 / (sisa_aw if sisa_aw else masa_m) if (sisa_aw or masa_m) else F(0)
sisa_open = pre0
for i, t in enumerate(T):
    am_open = min(cic_awal, sisa_open); sisa_open -= am_open
    amort = am_open
    for t2 in T:
        k_ = ('L1.12.PREPAID_BAYAR', (), t2)
        if k_ in ISI and mi(t2) <= mi(t) < mi(t2) + int(V('L1.12.MASA_MANFAAT', t2)):
            amort += ISI[k_] / V('L1.12.MASA_MANFAAT', t2)
    bayar = ISI.get(('L1.12.PREPAID_BAYAR', (), t), F(0))
    PP[t] = dict(awal=pre, bayar=bayar, amort=amort, am_open=am_open, akhir=pre + bayar - amort)
    pre = PP[t]['akhir']

# ------------------------------------------------------------------ SDM (K-50..K-58)
def bt(id_, t):
    v = V(id_, t); return v if v else None
SD = {t: {} for t in T}
thr_b = {k: SA('L1.9.UTANG_THR', k=k) for k in K}; bon_b = {k: SA('L1.9.UTANG_BONUS', k=k) for k in K}
for t in T:
    nmon = int(t[-2:])
    for k in K:
        hc = V('L1.9.HC_DASAR', t, k=k) + V('L1.9.HC_KHUSUS', t, k=k)
        dasar = (V('L1.9.GAJI_POKOK', t, k=k) + V('L1.9.TUNJANGAN', t, k=k)) * IUPAH[t] * (1 + SK[t]['upah'])
        gaji = hc * dasar * (1 + V('L1.9.LEMBUR_PCT', t, k=k))
        upah_eng = F(0); shift = F(0)
        if k == 'LANGSUNG':
            upah_eng = None  # diisi setelah biaya produksi (K-33 butir 1)
        thr = hc * dasar * V('L1.9.FAKTOR_THR', t, k=k) / 12
        bon = hc * dasar * V('L1.9.FAKTOR_BONUS', t, k=k) / 12
        def prog(tar, bat):
            b = bt(bat, t); return hc * (min(dasar, b) if b else dasar) * V(tar, t)
        kes = prog('L1.9.TARIF_KES', 'L1.9.BATAS_KES'); jht = prog('L1.9.TARIF_JHT', 'L1.9.BATAS_JHT')
        jkk = prog('L1.9.TARIF_JKK', 'L1.9.BATAS_JKK'); jkm = prog('L1.9.TARIF_JKM', 'L1.9.BATAS_JKM')
        jp = prog('L1.9.TARIF_JP', 'L1.9.BATAS_JP')
        bpjs = kes + jht + jkk + jkm + jp
        thr_aw = thr_b[k]; thr_bayar = thr_aw + thr if nmon == int(V('L1.9.BULAN_THR', t)) else F(0)
        thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]; bon_bayar = bon_aw + bon if nmon == int(V('L1.9.BULAN_BONUS', t)) else F(0)
        bon_b[k] = bon_aw + bon - bon_bayar
        SD[t][k] = dict(hc=hc, dasar=dasar, gaji=gaji, thr=thr, bon=bon, kes=kes, jht=jht, jkk=jkk, jkm=jkm, jp=jp, bpjs=bpjs,
                        thr_aw=thr_aw, thr_bayar=thr_bayar, thr_ak=thr_b[k], bon_aw=bon_aw, bon_bayar=bon_bayar, bon_ak=bon_b[k],
                        harian=F(0))

# upah harian dan borongan engine (K-33 butir 1, K-52)
UV = {t: {} for t in T}
for t in T:
    for p in P:
        jam = sum(CAP[t]['jo_ps'][(p, s)] for s in S if BASIS_UPAH[s] == 'JAM') * V('L1.9.TARIF_JAM_HARIAN', t)
        bor = F(0)
        for s in S:
            if BASIS_UPAH[s] == 'BORONG':
                tk = V('L2.E2.TARIF_BORONG_PRODUK', t, p=p, s=s)
                tarif = tk if tk else V('L3.PRD17.TARIF_BORONG_L3', t, s=s)
                bor += PR[t][p]['uout'][s] * tarif
        UV[t][p] = (jam + bor) * IUPAH[t] * (1 + SK[t]['upah'])
for t in T:
    L = SD[t]['LANGSUNG']
    L['upah_eng'] = sum(UV[t].values())
    L['shift'] = sum(CAP[t]['bshift'].values())
    L['harian'] = L['upah_eng'] + L['shift']
    for k in K:
        d = SD[t][k]
        d['tot'] = d['gaji'] + d['harian'] + d['thr'] + d['bon'] + d['bpjs']
        d['ug'] = (d['gaji'] + d['harian']) * V('L1.9.HARI_BAYAR_GAJI', t) / DAYS[t]
        d['ub'] = d['bpjs'] * V('L1.9.HARI_BAYAR_BPJS', t) / DAYS[t]

# ------------------------------------------------------------------ biaya produksi (K-28..K-35)
POOL_ID = {'listrik pabrik': 'LISTRIK', 'air dan utilitas': 'AIR', 'pemeliharaan mesin': 'PEML_MESIN',
           'pemeliharaan bangunan': 'PEML_BANG', 'rumah tangga pabrik': 'RT_PABRIK', 'mutu dan sanitasi': 'MUTU',
           'asuransi pabrik': 'ASURANSI_PABRIK'}
CO = {t: {} for t in T}
wip_b = {p: SA('L2.E2.SALDO_WIP', p=p) for p in P}
fgv_b = {p: SA('L2.E2.SALDO_JADI', p=p) for p in P}
for t in T:
    I = IINF[t]; cap = CAP[t]; pb = V('L2.E2.PORSI_BERSAMA', t)
    # energi proses (K-28)
    en = {}
    for p in P:
        rinci = {}
        for s in S:
            for j in J:
                e = V('L3.PRD17.ENERGI_STD', t, p=p, s=s, j=j)
                if e:
                    hj = V('L3.PRD17.HARGA_ENERGI_L3', t, j=j)
                    rinci[(s, j)] = PR[t][p]['uout'][s] * e * hj * I * (1 + SK[t]['energi'])
        en[p] = dict(rinci=rinci, tot=sum(rinci.values()))
    # pool (K-29)
    peny_pabrik_fa = sum(FA[t][a]['peny'] for a in A if FA[t][a]['tuj'] == 'PABRIK')
    pool = {'SDM tidak langsung': SD[t]['TIDAK_LANGSUNG']['tot'] * pb, 'staf pabrik': SD[t]['STAF_PABRIK']['tot'] * pb,
            'penyusutan pabrik': (peny_pabrik_fa + LSX[t]['peny_pabrik']) * pb}
    for g, nm in POOL_ID.items():
        v = V('L2.E2.POOL_%s_DASAR' % nm, t) * I
        if g == 'listrik pabrik': v *= 1 + SK[t]['energi']
        pool[g] = v
    # bagian mengikuti kegiatan (K-29a)
    gerak = {}
    for g, nm in [('listrik pabrik', 'LISTRIK'), ('air dan utilitas', 'AIR'), ('pemeliharaan mesin', 'PEML_MESIN')]:
        v = V('L2.E2.POOL_%s_TARIF' % nm, t) * cap['jm_tot'] * I
        if g == 'listrik pabrik': v *= 1 + SK[t]['energi']
        gerak[g] = v
    gerak_p = {p: (sum(gerak.values()) * cap['jm_p'][p] / cap['jm_tot'] if cap['jm_tot'] else F(0)) for p in P}
    # basis (K-32)
    basis = {}
    for g in G:
        if g in ('SDM tidak langsung', 'staf pabrik', 'rumah tangga pabrik'): basis[g] = cap['jo_p']
        elif g == 'pemeliharaan bangunan': basis[g] = {p: V('L2.E2.LUAS_PRODUK', t, p=p) for p in P}
        elif g == 'mutu dan sanitasi': basis[g] = {p: PR[t][p]['prod'] for p in P}
        else: basis[g] = cap['jm_p']
    var = {g: pool[g] * V('L3.PRD17.POOL_VAR_L3', t, g=g) for g in G}
    tet = {g: pool[g] - var[g] for g in G}
    serap = {g: tet[g] * cap['fs'] for g in G}
    idle = sum(tet[g] - serap[g] for g in G)
    alok = {p: {} for p in P}
    for g in G:
        tb = sum(basis[g].values())
        if tb:
            for p in P: alok[p][g] = (var[g] + serap[g]) * basis[g][p] / tb
        else:
            idle += var[g] + serap[g]
            for p in P: alok[p][g] = F(0)
    # upah langsung (K-33)
    L = SD[t]['LANGSUNG']
    biaya_L = L['tot'] * pb
    sisa = biaya_L - (L['upah_eng'] + L['shift'])
    upah = {}
    for p in P:
        sh = F(0)
        for s in S:
            if cap['bshift'][s] and cap['jm_s'][s]:
                sh += cap['bshift'][s] * cap['jm_ps'][(p, s)] / cap['jm_s'][s]
        bul = sisa * cap['jo_p'][p] / cap['jo_tot']
        upah[p] = dict(var=UV[t][p], shift=sh, sisa=bul, tot=UV[t][p] + sh + bul)
    for p in P:
        bahan_r = {m: USE[t][(p, m)] * BH[t][m]['avg'] for m in M}
        bahan = sum(bahan_r.values())
        ovh_pool = sum(alok[p].values())
        ovh = ovh_pool + gerak_p[p]
        biaya = bahan + upah[p]['tot'] + en[p]['tot'] + ovh
        hw = V('L3.PRD17.HARI_BDP', t, p=p)
        wip1 = biaya * hw / DAYS[t]
        var_prod = F(0)
        sel = biaya + wip_b[p] - wip1 - var_prod
        r_ = PR[t][p]
        den = r_['awal'] + r_['prod']
        cpp = (fgv_b[p] + sel) / den if den else F(0)
        hpp = r_['jual'] * cpp; afk = r_['hapus'] * cpp
        fg1 = fgv_b[p] + sel - hpp - afk
        CO[t][p] = dict(bahan=bahan, bahan_r=bahan_r, upah=upah[p], en=en[p], ovh=ovh, ovh_pool=ovh_pool, gerak=gerak_p[p],
                        alok=alok[p], biaya=biaya, hw=hw, wip0=wip_b[p], wip1=wip1, sel=sel, fg0=fgv_b[p], cpp=cpp, hpp=hpp,
                        afk=afk, fg1=fg1)
        wip_b[p] = wip1; fgv_b[p] = fg1
    ovh_tunai = sum(pool[g] for g in POOL_ID) + sum(gerak.values())
    CO[t]['_'] = dict(pool=pool, gerak=gerak, var=var, tet=tet, serap=serap, idle=idle, basis=basis, biaya_L=biaya_L,
                      sisa=sisa, peny_pabrik_fa=peny_pabrik_fa, ovh_tunai=ovh_tunai, energi=sum(en[p]['tot'] for p in P))

# ------------------------------------------------------------------ penjualan, beban, pajak, kas (lapis umum)
TPPN = V('L1.13.TARIF_PPN'); PMASUK = V('L1.13.PORSI_PPN_MASUKAN'); TPPH = V('L1.13.TARIF_PPH')
GA_IDS = ['L1.10.SEWA_KANTOR_DASAR', 'L1.10.UTIL_KANTOR_DASAR', 'L1.10.KOMUNIKASI_DASAR', 'L1.10.ATK_DASAR',
          'L1.10.PERJALANAN_DASAR', 'L1.10.PROFESIONAL_DASAR', 'L1.10.IZIN_DASAR', 'L1.10.ASURANSI_DASAR', 'L1.10.TI_DASAR',
          'L1.10.PEML_KANTOR_DASAR', 'L1.10.REPRESENTASI_DASAR', 'L1.10.SUMBANGAN_DASAR', 'L1.10.BANK_DASAR', 'L1.10.LAIN_UMUM_DASAR']
REVF = [f for f in FAS if attr('f', f).get('L1.12.JENIS') == 'REVOLVER']
BERJ = [f for f in FAS if attr('f', f).get('L1.12.JENIS') == 'BERJANGKA']

O = dict(kas=SA('L1.15.KAS'), piut={c: SA('L1.14.PIUTANG', c=c) for c in C}, ckpn={c: SA('L1.14.CKPN_SALDO', c=c) for c in C},
         akr=SA('L1.12.AKRUAL'), ub=SA('L1.14.UTANG_BAHAN'), ul=SA('L1.14.UTANG_LAIN'), imb=SA('L1.9.LIAB_IMBALAN'),
         ppn=SA('L1.13.SALDO_PPN'), pph=SA('L1.13.UTANG_PPH'), prov=SA('L1.12.PROVISI'), tangg=SA('L1.13.PAJAK_TANGGUHAN_SALDO'),
         pinj={f: SA('L1.12.PINJAMAN', f=f) for f in FAS}, modal=SA('L1.13.MODAL'), sl=SA('L1.13.SALDO_LABA'),
         oci=SA('L1.13.AKUM_OCI'), prepaid=SA('L1.12.PREPAID_SALDO'),
         ug={k: SA('L1.9.UTANG_GAJI', k=k) for k in K}, ubp={k: SA('L1.9.UTANG_BPJS', k=k) for k in K},
         thr={k: SA('L1.9.UTANG_THR', k=k) for k in K}, bon={k: SA('L1.9.UTANG_BONUS', k=k) for k in K},
         bahan={m: SA('L2.E2.SALDO_BAHAN', m=m) for m in M}, wip={p: SA('L2.E2.SALDO_WIP', p=p) for p in P},
         fg={p: SA('L2.E2.SALDO_JADI', p=p) for p in P}, um_pel={c: SA('L1.14.UM_PELANGGAN', c=c) for c in C},
         um_pem=SA('L1.14.UM_PEMASOK'))
O['fa_h'] = sum(SA('L1.11.HARGA', a=a) for a in A); O['fa_ak'] = sum(SA('L1.11.AKUM', a=a) for a in A)
O['adp'] = sum(SA('L1.11.ADP', a=a) for a in A)
O['rou'] = sum(SA('L1.12.ROU', l=l) for l in LS_); O['liab_sewa'] = sum(SA('L1.12.LIAB_SEWA', l=l) for l in LS_)
O['mka'] = (sum(O['piut'].values()) - sum(O['ckpn'].values()) + sum(O['bahan'].values()) + sum(O['wip'].values()) +
            sum(O['fg'].values()) + O['um_pem'] + O['prepaid'])
O['mkl'] = (O['ub'] + O['ul'] + sum(O['um_pel'].values()) + O['akr'] + sum(O['thr'].values()) + sum(O['ug'].values()) +
            sum(O['ubp'].values()) + sum(O['bon'].values()) + O['imb'] + O['pph'] + O['ppn'] + O['prov'])
O['aset'] = O['kas'] + O['mka'] + (O['fa_h'] - O['fa_ak']) + O['adp'] + O['rou'] + O['tangg']
O['liab'] = O['mkl'] + sum(O['pinj'].values()) + O['liab_sewa']
O['ek'] = O['modal'] + O['sl'] + O['oci']

R = {}
st = dict(kas=O['kas'], piut=dict(O['piut']), ckpn=dict(O['ckpn']), akr=O['akr'], ub=O['ub'], ul=O['ul'], imb=O['imb'],
          ppn=O['ppn'], pph=O['pph'], pinj=dict(O['pinj']), sl=O['sl'], ug=dict(O['ug']), ubp=dict(O['ubp']),
          lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0), tangg=O['tangg'], mka=O['mka'], mkl=O['mkl'], prov=O['prov'], oci=O['oci'],
          modal=O['modal'])
for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]
    rev = REV[t]
    neto_c = {c: sum(rev[(p, c)]['neto'] for p in P) for c in C}
    kot_tot = sum(r['kot'] for r in rev.values()); pot_tot = sum(r['pot'] for r in rev.values())
    kl_tot = sum(r['kl'] for r in rev.values()); ret_tot = sum(r['ret'] for r in rev.values())
    kw = {p: PR[t][p]['reject'] * V('L3.PRD17.AFAL_JUAL_PCT', t, p=p) * V('L3.PRD17.NRV_AFAL', t, p=p) for p in P}
    pend = sum(neto_c.values()) + sum(kw.values())
    hpp_p = sum(CO[t][p]['hpp'] for p in P); afk = sum(CO[t][p]['afk'] for p in P); idle = CO[t]['_']['idle']
    hpp = hpp_p + idle + afk
    # beban penjualan
    vol_c = {c: sum(VOL[t][(p, c)] for p in P) for c in C}
    kirim = sum(vol_c[c] * V('L1.8.KIRIM_UNIT', t, c=c) for c in C)
    komisi = sum(neto_c[c] * V('L1.8.KOMISI_PCT', t, c=c) for c in C)
    promosi = V('L1.8.PROMOSI_DASAR', t) * I
    listing = sum(V('L1.8.LISTING', t, c=c) for c in C)
    jual_khusus = F(0)
    piut = {c: neto_c[c] * (1 + V('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN) * V('L1.14.DSO', t, c=c) / D for c in C}
    ckpn = {c: piut[c] * V('L1.14.CKPN_PCT', t, c=c) for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = sum(FA[t][a]['peny'] for a in A if FA[t][a]['tuj'] == 'JUAL') + LSX[t]['peny_jual']
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + jual_khusus
    # beban umum
    ga = {g: sum(V(g, t, d=d) for d in DEPT) * I for g in GA_IDS}
    ga_tot = sum(ga.values())
    peny_umum = sum(FA[t][a]['peny'] for a in A if FA[t][a]['tuj'] == 'UMUM') + LSX[t]['peny_umum']
    imbal = V('L1.9.IMBALAN_KERJA', t)
    alok_bersama = V('L1.18.BIAYA_BERSAMA', t) * V('L1.18.PORSI_ENTITAS', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + imbal + PP[t]['amort'] + alok_bersama
    # lain-lain
    laba_lepas = sum(FA[t][a]['laba'] for a in A)
    lain_in = V('L1.15.LAIN_LAIN', t); prov_beban = V('L1.12.PROVISI_BEBAN', t)
    lain = laba_lepas + lain_in - prov_beban
    ebit = pend - hpp - bj - bu + lain
    peny_fa = sum(FA[t][a]['peny'] for a in A)
    peny_tot = peny_fa + LSX[t]['peny']
    bunga = {f: st['pinj'][f] * V('L1.12.BUNGA_PCT', t, f=f) / 12 for f in FAS}
    pdpt_bunga = V('L1.15.PDPT_BUNGA', t)
    keu = sum(bunga.values()) + LSX[t]['bunga'] - pdpt_bunga
    lsp = ebit - keu
    st['lsp_ytd'] += lsp; st['kor_ytd'] += V('L1.13.KOREKSI', t)
    pkp = st['lsp_ytd'] + st['kor_ytd'] - V('L1.13.RUGI_FISKAL_AWAL', t)
    pph_ytd = max(F(0), pkp) * TPPH
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    tangg_ak = V('L1.13.PAJAK_TANGGUHAN_SALDO', t)
    b_tangg = st['tangg'] - tangg_ak
    lb = lsp - pph - b_tangg
    oci = -V('L1.9.UKUR_ULANG', t)
    # PPN
    ppn_k = (sum(neto_c[c] * V('L1.13.PORSI_KENA_PPN', t, c=c) for c in C) + sum(kw.values())) * TPPN
    beli_b = sum(BH[t][m]['beli_rp'] for m in M)
    ovh_tunai = CO[t]['_']['ovh_tunai']; energi = CO[t]['_']['energi']
    dasar_lain = ga_tot + ovh_tunai + energi + kirim + promosi + listing + jual_khusus
    capex = sum(FA[t][a]['capex'] for a in A)
    ppn_m = (beli_b + dasar_lain + capex) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph25 = V('L1.13.PPH25', t); pph29 = V('L1.13.BAYAR_PPH29', t)
    pph_akhir = st['pph'] + pph - pph25 - pph29
    # modal kerja
    ub = beli_b * (1 + TPPN * PMASUK) * V('L1.14.DPO_BAHAN', t) / D
    ul = dasar_lain * (1 + TPPN * PMASUK) * V('L1.14.DPO_LAIN', t) / D
    akr = (ga_tot + ovh_tunai + energi) * V('L1.12.HARI_AKRUAL', t) / D
    pesangon = V('L1.9.BAYAR_PESANGON', t)
    imb = st['imb'] + imbal - pesangon + V('L1.9.UKUR_ULANG', t)
    prov = st['prov'] + prov_beban - V('L1.12.PROVISI_PAKAI', t)
    pers_b = sum(BH[t][m]['ev'] for m in M); pers_w = sum(CO[t][p]['wip1'] for p in P); pers_j = sum(CO[t][p]['fg1'] for p in P)
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    um_pel = sum(V('L1.14.UM_PELANGGAN', t, c=c) for c in C); um_pem = V('L1.14.UM_PEMASOK', t)
    mka = sum(piut.values()) - sum(ckpn.values()) + pers_b + pers_w + pers_j + um_pem + PP[t]['akhir']
    mkl = ub + ul + um_pel + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + prov
    # arus kas (K-103)
    op = lb + peny_tot + b_tangg - laba_lepas - (mka - st['mka']) + (mkl - st['mkl']) - V('L1.9.UKUR_ULANG', t)
    hasil = sum(FA[t][a]['hasil'] for a in A)
    inv = hasil - capex
    cair = sum(V('L1.12.CAIR', t, f=f) for f in BERJ); angs = sum(V('L1.12.ANGSURAN', t, f=f) for f in BERJ)
    setor_modal = V('L1.13.SETOR_MODAL', t); div = V('L1.13.DIVIDEN', t)
    fin0 = cair - angs - LSX[t]['pokok'] + setor_modal - div
    kas_pre = st['kas'] + op + inv + fin0
    kas_min = V('L1.12.KAS_MIN', t)
    rv = F(0)
    for f in REVF:
        if kas_pre < kas_min:
            rv = min(kas_min - kas_pre, V('L1.12.PLAFON', t, f=f) - st['pinj'][f])
        else:
            rv = -min(kas_pre - kas_min, st['pinj'][f])
    fin = fin0 + rv
    kas = kas_pre + rv
    pinj = {}
    for f in FAS:
        if f in BERJ: pinj[f] = st['pinj'][f] + V('L1.12.CAIR', t, f=f) - V('L1.12.ANGSURAN', t, f=f)
        else: pinj[f] = st['pinj'][f] + rv
    # kas metode langsung (pemeriksaan independen)
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['harian'] - (SD[t][k]['ug'] - st['ug'][k]) + SD[t][k]['bpjs'] -
                  (SD[t][k]['ub'] - st['ubp'][k]) + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    masuk = (sum(neto_c[c] * (1 + V('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN) for c in C) - (sum(piut.values()) - sum(st['piut'].values()))
             + sum(kw.values()) * (1 + TPPN) + hasil + pdpt_bunga + lain_in + cair + setor_modal + max(F(0), rv))
    keluar = (beli_b * (1 + TPPN * PMASUK) - (ub - st['ub']) + dasar_lain * (1 + TPPN * PMASUK) - (ul - st['ul']) - (akr - st['akr'])
              + komisi + sdm_kas + pesangon + PP[t]['bayar'] + capex * (1 + TPPN * PMASUK) + LSX[t]['bayar'] + alok_bersama
              + sum(bunga.values()) + angs + setor + pph25 + pph29 + div + max(F(0), -rv))
    kas_langsung = st['kas'] + masuk - keluar
    # neraca
    fa_h = sum(FA[t][a]['h'] for a in A); fa_ak = sum(FA[t][a]['ak'] for a in A); adp = sum(FA[t][a]['adp'] for a in A)
    sl = st['sl'] + lb - div
    akum_oci = st['oci'] + oci
    modal = st['modal'] + setor_modal
    aset = kas + mka + (fa_h - fa_ak) + adp + LSX[t]['rou'] + tangg_ak
    liab = mkl + sum(pinj.values()) + LSX[t]['liab']
    ek = modal + sl + akum_oci
    R[t] = dict(neto_c=neto_c, kot_tot=kot_tot, pot_tot=pot_tot, kl_tot=kl_tot, ret_tot=ret_tot, kw=kw, pend=pend, hpp_p=hpp_p,
                idle=idle, afk=afk, hpp=hpp, vol_c=vol_c, kirim=kirim, komisi=komisi, promosi=promosi, listing=listing, piut=piut,
                ckpn=ckpn, bck=bck, peny_jual=peny_jual, bj=bj, ga=ga, ga_tot=ga_tot, peny_umum=peny_umum, imbal=imbal, bu=bu,
                laba_lepas=laba_lepas, lain_in=lain_in, lain=lain, ebit=ebit, peny_fa=peny_fa, peny_tot=peny_tot,
                ebitda=ebit + peny_tot, bunga=bunga, pdpt_bunga=pdpt_bunga, keu=keu, lsp=lsp, pkp=pkp, pph_ytd=pph_ytd, pph=pph,
                b_tangg=b_tangg, tangg=tangg_ak, lb=lb, oci=oci, akum_oci=akum_oci, ppn_k=ppn_k, beli_b=beli_b, ovh_tunai=ovh_tunai,
                energi=energi, dasar_lain=dasar_lain, capex=capex, ppn_m=ppn_m, setor=setor, ppn_awal=st['ppn'],
                ppn_akhir=ppn_akhir, pph_awal=st['pph'], pph25=pph25, pph29=pph29, pph_akhir=pph_akhir, ub=ub, ul=ul, akr=akr,
                pesangon=pesangon, imb=imb, prov=prov, pers_b=pers_b, pers_w=pers_w, pers_j=pers_j, thr=thr, bon=bon, ug=ug,
                ubp=ubp, um_pel=um_pel, um_pem=um_pem, mka=mka, mkl=mkl, mka0=st['mka'], mkl0=st['mkl'], op=op, hasil=hasil,
                inv=inv, cair=cair, angs=angs, div=div, setor_modal=setor_modal, fin0=fin0, kas_pre=kas_pre, kas_min=kas_min,
                rv=rv, fin=fin, kas0=st['kas'], kas=kas, kas_langsung=kas_langsung, masuk=masuk, keluar=keluar, fa_h=fa_h,
                fa_ak=fa_ak, adp=adp, pinj=pinj, pinj0=dict(st['pinj']), sl=sl, sl0=st['sl'], modal=modal, aset=aset, liab=liab,
                ek=ek, rou=LSX[t]['rou'], liab_sewa=LSX[t]['liab'], prepaid=PP[t]['akhir'], sdm_kas=sdm_kas, imb0=st['imb'],
                ckpn0=sum(st['ckpn'].values()))
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, pinj=pinj, sl=sl,
              ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K}, tangg=tangg_ak, mka=mka, mkl=mkl,
              prov=prov, oci=akum_oci, modal=modal)

# ------------------------------------------------------------------ pemeriksaan sendiri
CHECK = []
def cek_semua():
    out = []
    # neraca pembuka dan tb_awal
    out.append(('neraca pembuka A-L-E', O['aset'] - O['liab'] - O['ek']))
    out.append(('tb_awal jumlah', sum(TBA.values())))
    for t in T:
        x = R[t]
        out.append((t + ' A-L-E', x['aset'] - x['liab'] - x['ek']))
        out.append((t + ' kas tidak langsung - langsung', x['kas'] - x['kas_langsung']))
        out.append((t + ' kas awal+arus-kas akhir', x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']))
        c = CO[t]['_']
        alok_tot = sum(sum(CO[t][p]['alok'].values()) for p in P)
        out.append((t + ' pool habis (var+tetap = alokasi+idle)', sum(c['pool'].values()) - alok_tot - c['idle']))
        out.append((t + ' gerak habis', sum(c['gerak'].values()) - sum(CO[t][p]['gerak'] for p in P)))
        out.append((t + ' upah langsung habis', c['biaya_L'] - sum(CO[t][p]['upah']['tot'] for p in P)))
        for m in M:
            b = BH[t][m]
            out.append((t + ' mutasi bahan ' + m, b['ev'] - b['eq'] * b['avg']))
        for p in P:
            co = CO[t][p]
            out.append((t + ' mutasi FG ' + p, co['fg1'] - PR[t][p]['akhir'] * co['cpp']))
            out.append((t + ' unit keluar terakhir = produksi ' + p,
                        [PR[t][p]['uout'][s] for s in S if lewat(p, s)][-1] - PR[t][p]['prod']))
    return out
CHECK = cek_semua()
