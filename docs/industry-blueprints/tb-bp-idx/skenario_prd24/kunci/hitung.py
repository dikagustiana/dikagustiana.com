# Hitung tangan KUNCI PRD-24 (penyusun kunci), langsung dari KEBIJAKAN.md PRD-24 dan masukan/*.csv.
# Tidak membaca registry, mesin, paket, atau tertutup. Presisi penuh (Fraction); pembulatan hanya saat menulis.
import csv, math
from fractions import Fraction as F

OUT = '/home/claude/backtest/PRD-24'
MAS = OUT + '/masukan'

# ------------------------------------------------------------------ baca masukan
PER = [r for r in csv.DictReader(open(MAS + '/periode.csv', encoding='utf-8'))]
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}

ANG = {}
ATR = {}
for r in csv.DictReader(open(MAS + '/anggota.csv', encoding='utf-8')):
    ANG.setdefault(r['dimensi'], []).append(r['anggota'])
    if r['atribut']:
        for kv in r['atribut'].split(';'):
            k_, v_ = kv.split('=', 1)
            ATR[(r['anggota'], k_)] = v_
P, C, S, M, J, G = ANG['p'], ANG['c'], ANG['s'], ANG['m'], ANG['j'], ANG['g']
K, A, L_, FAS = ANG['k'], ANG['a'], ANG['l'], ANG['f']
SEWA = L_[0]

def pidx(s):
    if not s: return frozenset()
    return frozenset(tuple(x.split('=', 1)) for x in s.split('|'))

ISI = {}
for r in csv.DictReader(open(MAS + '/isian.csv', encoding='utf-8')):
    ISI.setdefault(r['id'], {}).setdefault(pidx(r['indeks']), {})[r['periode']] = r['nilai']

def raw(id_, t='*', **ix):
    d = ISI.get(id_, {}).get(frozenset(ix.items()))
    if d is None: return None
    if t in d: return d[t]
    return d.get('*')
def v(id_, t='*', **ix):
    x = raw(id_, t, **ix)
    if x is None or x == '': return F(0)
    return F(x)
def txt(id_, t='*', **ix):
    x = raw(id_, t, **ix); return x or ''

SA = {}
for r in csv.DictReader(open(MAS + '/saldo_awal.csv', encoding='utf-8')):
    SA[(r['id'], pidx(r['indeks']))] = F(r['nilai'])
def sa(id_, **ix): return SA.get((id_, frozenset(ix.items())), F(0))
TB0 = {r['akun']: F(r['nilai']) for r in csv.DictReader(open(MAS + '/tb_awal.csv', encoding='utf-8'))}

# ------------------------------------------------------------------ util
def rnd(x):
    x = F(x)
    return int(math.floor(x + F(1, 2))) if x >= 0 else -int(math.floor(-x + F(1, 2)))
def fmt(x, d=2):
    s = f"{float(F(x)):,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def mi(ym):
    y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
def nxt(i): return T[i + 1] if i + 1 < len(T) else T[i]     # K-03

# ------------------------------------------------------------------ kalender, indeks (K-05, K-07, K-08)
HK = {t: DAYS[t] - v('L1.1.HARI_LIBUR', t) for t in T}
IINF, IUPAH = {}, {}
a_, b_ = F(1), F(1)
for t in T:
    a_ *= 1 + v('L1.1.INFLASI', t); b_ *= 1 + v('L1.1.NAIK_UPAH', t)
    IINF[t], IUPAH[t] = a_, b_
SKV = {t: v('L1.17.SKEN_VOL', t) for t in T}; SKH = {t: v('L1.17.SKEN_HARGA', t) for t in T}
SKB = {t: v('L1.17.SKEN_BAHAN', t) for t in T}; SKE = {t: v('L1.17.SKEN_ENERGI', t) for t in T}
SKU = {t: v('L1.17.SKEN_UPAH', t) for t in T}

# ------------------------------------------------------------------ penjualan (K-10..K-16)
VOLJ = {t: {(p, c): v('L3.PRD24.PERMINTAAN', t, p=p, c=c) * (1 - v('L3.PRD24.TAHAN_IZIN_PCT', t, p=p)) * (1 + SKV[t])
            for p in P for c in C} for t in T}
JUAL = {t: {p: sum(VOLJ[t][(p, c)] for c in C) for p in P} for t in T}
REV = {}
for t in T:
    REV[t] = {}
    for p in P:
        for c in C:
            h = v('L3.PRD24.HARGA_BOX', t, p=p, c=c) * (1 + SKH[t])
            kot = VOLJ[t][(p, c)] * h
            pot = kot * v('L3.PRD24.DISKON_KANAL', t, c=c)
            kl = kot * v('L2.E2.KLAIM_PCT', t, p=p, c=c)
            ret = v('L3.PRD24.RETUR_KANAL', t, p=p, c=c) * (kot - pot)
            REV[t][(p, c)] = dict(vol=VOLJ[t][(p, c)], h=h, kot=kot, pot=pot, kl=kl, ret=ret, neto=kot - pot - kl - ret)

# ------------------------------------------------------------------ rute dan rencana barang jadi (K-21, K-21a, K-23)
LEWAT = {(p, s): txt('L2.E2.TIDAK_LEWAT', '*', p=p, s=s) != 'YA' for p in P for s in S}
REJ = {(p, s): v('L3.PRD24.REJECT_STASIUN', '*', p=p, s=s) for p in P for s in S}
def fhilir(p, s):
    f_ = F(1)
    for s2 in S[S.index(s):]:
        if LEWAT[(p, s2)]: f_ *= 1 - REJ[(p, s2)]
    return f_
PR = {t: {} for t in T}
for p in P:
    awal = sa('L2.E2.STOK_JADI_UNIT', p=p)
    for i, t in enumerate(T):
        tn = nxt(i)
        target = JUAL[tn][p] * v('L3.PRD24.HARI_FG', t, p=p) / DAYS[t]
        hapus = awal * v('L3.PRD24.HAPUS_PCT', t, p=p)
        prod = max(F(0), JUAL[t][p] + target + hapus - awal)
        akhir = awal + prod - JUAL[t][p] - hapus
        uin = {s: (prod / fhilir(p, s) if LEWAT[(p, s)] else F(0)) for s in S}
        uout = {s: uin[s] * (1 - REJ[(p, s)]) if LEWAT[(p, s)] else F(0) for s in S}
        inp = prod / fhilir(p, S[0])
        PR[t][p] = dict(awal=awal, jual=JUAL[t][p], nextjual=JUAL[tn][p], target=target, hapus=hapus, prod=prod,
                        akhir=akhir, uin=uin, uout=uout, inp=inp, reject=inp - prod)
        awal = akhir

# ------------------------------------------------------------------ kapasitas (K-20, K-22, K-22a, K-31)
JMU = {(p, s): v('L3.PRD24.JAM_MESIN_STD', '*', p=p, s=s) for p in P for s in S}
JOU = {(p, s): v('L3.PRD24.JAM_ORANG_STD', '*', p=p, s=s) for p in P for s in S}
CAP = {}
for t in T:
    kotor, henti, avail, satu, jm_s, util, shift, bshift = {}, {}, {}, {}, {}, {}, {}, {}
    for s in S:
        lini, sh, js = v('L3.PRD24.LINI_L3', t, s=s), v('L3.PRD24.SHIFT_L3', t, s=s), v('L3.PRD24.JAM_SHIFT_L3', t, s=s)
        kotor[s] = HK[t] * sh * js * lini
        setup = (v('L3.PRD24.SETUP_JAM', t, s=s) * v('L3.PRD24.SETUP_KALI', t, s=s) / kotor[s]) if kotor[s] else F(0)
        henti[s] = v('L3.PRD24.HENTI_LAIN_PCT', t, s=s) + setup
        avail[s] = kotor[s] * (1 - henti[s])
        satu[s] = HK[t] * js * lini * (1 - henti[s])
        jm_s[s] = sum(PR[t][p]['uin'][s] * JMU[(p, s)] for p in P)
        util[s] = jm_s[s] / avail[s] if avail[s] else F(0)
        cad = v('L2.E2.SHIFT_CADANGAN', t, s=s)
        kurang = max(F(0), jm_s[s] - avail[s])
        if cad and satu[s]:
            shift[s] = min(int(cad), math.ceil(kurang / satu[s]))
        else:
            shift[s] = 0
        bshift[s] = shift[s] * v('L2.E2.BIAYA_SHIFT_DASAR', t, s=s) * IUPAH[t] * (1 + SKU[t])
    umax = max(util.values())
    fs = min(F(1), umax / v('L3.PRD24.UTIL_NORMAL', t))
    jm_p = {p: sum(PR[t][p]['uin'][s] * JMU[(p, s)] for s in S) for p in P}
    jo_p = {p: sum(PR[t][p]['uin'][s] * JOU[(p, s)] for s in S) for p in P}
    CAP[t] = dict(kotor=kotor, henti=henti, avail=avail, satu=satu, jm_s=jm_s, util=util, umax=umax, fs=fs,
                  shift=shift, bshift=bshift, jm_p=jm_p, jo_p=jo_p)

# ------------------------------------------------------------------ bahan (K-24..K-27)
KEL = {m: txt('L3.PRD24.KELOMPOK_BAHAN', '*', m=m) or ATR.get((m, 'L3.PRD24.KELOMPOK_BAHAN'), '') for m in M}
def resep(t, p, m):
    if KEL[m] == 'FORMULA': return v('L3.PRD24.KOEF_BAHAN', t, p=p, m=m)
    if m == 'jasa sterilisasi EO':
        d = v('L3.PRD24.BOX_PER_PALET', t, p=p) * v('L3.PRD24.PALET_PER_SIKLUS', t)
        return 1 / d if d else F(0)
    if m == 'kemasan primer': return v('L3.PRD24.KEMASAN_PRIMER_BOX', t, p=p)
    if m == 'box dan karton': return v('L3.PRD24.KARTON_BOX', t, p=p)
    return F(0)
def basis_pakai(m):
    b = txt('L2.E2.BASIS_PAKAI', '*', m=m)
    return b if b in ('MASUK', 'BAGUS', 'PROSES') else 'MASUK'
RES = {t: {(p, m): resep(t, p, m) for p in P for m in M} for t in T}
USE = {}
for t in T:
    USE[t] = {}
    for p in P:
        for m in M:
            b = basis_pakai(m)
            q = PR[t][p]['prod'] if b == 'BAGUS' else PR[t][p]['inp'] * (1 - v('L2.E2.REWORK_PCT', t, p=p))
            USE[t][(p, m)] = q * RES[t][(p, m)] * (1 + v('L3.PRD24.SELISIH_PAKAI_STD', t, m=m))
def landed(t, m):
    sus = v('L3.PRD24.SUSUT_TERIMA', t, m=m)
    if sus == 1: return F(0)
    return (v('L3.PRD24.HARGA_PO', t, m=m) * (1 - v('L3.PRD24.POTONGAN_LOT', t, m=m)) + v('L3.PRD24.ONGKOS_ANGKUT', t, m=m)) / (1 - sus)
BH = {t: {} for t in T}
for m in M:
    sq, sv = sa('L2.E2.STOK_UNIT', m=m), sa('L2.E2.SALDO_BAHAN', m=m)
    for i, t in enumerate(T):
        use = sum(USE[t][(p, m)] for p in P)
        use_n = sum(USE[nxt(i)][(p, m)] for p in P)
        target = use_n * v('L3.PRD24.HARI_STOK', t, m=m) / DAYS[t]
        beli = max(F(0), use + target - sq)
        h = (landed(t, m) + v('L2.E2.HARGA_USD', t, m=m) * v('L1.1.KURS', t)) * (1 + SKB[t])
        beli_rp = beli * h
        avg = (sv + beli_rp) / (sq + beli) if (sq + beli) else F(0)
        use_rp = use * avg
        BH[t][m] = dict(sq=sq, sv=sv, use=use, use_n=use_n, target=target, beli=beli, h=h, beli_rp=beli_rp,
                        avg=avg, use_rp=use_rp, eq=sq + beli - use, ev=sv + beli_rp - use_rp)
        sq, sv = sq + beli - use, sv + beli_rp - use_rp

# ------------------------------------------------------------------ aset tetap (K-60..K-63), sewa (K-64), prepaid (K-65)
FA = {t: {} for t in T}
for a in A:
    tuj = txt('L1.11.TUJUAN', '*', a=a) or ATR.get((a, 'L1.11.TUJUAN'))
    umur = v('L1.11.UMUR', '*', a=a); sisa = v('L1.11.NILAI_SISA', '*', a=a); tgl = txt('L1.11.TGL', '*', a=a)
    siap = txt('L1.11.BULAN_SIAP', '*', a=a); lepas = txt('L1.11.BULAN_LEPAS', '*', a=a)
    harga, akum, adp = sa('L1.11.HARGA', a=a), sa('L1.11.AKUM', a=a), sa('L1.11.ADP', a=a)
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=v('L1.11.CAPEX', t, a=a), peny=F(0),
                 lepas_h=F(0), lepas_ak=F(0), hasil=F(0), laba=F(0), pindah=F(0), tuj=tuj)
        adp += d['capex']
        if siap == t:
            d['pindah'] = adp; harga += adp; adp = F(0)
        if lepas == t:
            d['hasil'] = v('L1.11.HASIL_JUAL', t, a=a)
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum)
            harga, akum = F(0), F(0)
        elif lepas and mi(t) > mi(lepas):
            pass
        else:
            start = tgl if tgl else siap
            if harga > 0 and start and mi(start) <= mi(t) < mi(start) + int(umur):
                d['peny'] = (harga - sisa) / umur
                akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp)
        FA[t][a] = d

LS = {}
mulai = txt('L1.12.MULAI_SEWA', '*', l=SEWA); masa = int(v('L1.12.MASA_SEWA', '*', l=SEWA))
rs = v('L1.12.DISKONTO', '*', l=SEWA) / 12
bayar0 = v('L1.12.BAYAR_SEWA', mulai, l=SEWA)
PV = bayar0 * (1 - (1 + rs) ** (-masa)) / rs * (1 + rs)
liab, rou = sa('L1.12.LIAB_SEWA', l=SEWA), sa('L1.12.ROU', l=SEWA)
for t in T:
    d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0))
    if mi(mulai) <= mi(t) < mi(mulai) + masa:
        if t == mulai:
            d['tambah'] = PV; liab += PV; rou += PV
        else:
            d['bunga'] = liab * rs; liab += d['bunga']
        d['bayar'] = v('L1.12.BAYAR_SEWA', t, l=SEWA); liab -= d['bayar']
        d['peny'] = PV / masa; rou -= d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
    LS[t] = d
TUJ_SEWA = txt('L1.12.TUJUAN_SEWA', '*', l=SEWA) or ATR.get((SEWA, 'L1.12.TUJUAN_SEWA'))

PP = {}
pre0 = sa('L1.12.PREPAID_SALDO')
pre = pre0
sisa_awal = pre0
for t in T:
    mm = v('L1.12.MASA_MANFAAT', t); sm = v('L1.12.SISA_MASA_AWAL', t)
    cic0 = (pre0 / (sm if sm else mm)) if (sm or mm) else F(0)
    cic0 = min(cic0, sisa_awal); sisa_awal -= cic0
    amort = cic0
    for t2 in T:
        b = v('L1.12.PREPAID_BAYAR', t2)
        mm2 = v('L1.12.MASA_MANFAAT', t2)
        if b and mm2 and mi(t2) <= mi(t) < mi(t2) + int(mm2):
            amort += b / mm2
    bayar = v('L1.12.PREPAID_BAYAR', t)
    PP[t] = dict(awal=pre, bayar=bayar, amort=amort, amort0=cic0, akhir=pre + bayar - amort)
    pre = PP[t]['akhir']

# ------------------------------------------------------------------ upah variabel engine (K-33 bagian 1)
BASIS = {s: txt('L3.PRD24.BASIS_UPAH_L3', '*', s=s) or ATR.get((s, 'L3.PRD24.BASIS_UPAH_L3')) for s in S}
UV = {}
for t in T:
    f_ = IUPAH[t] * (1 + SKU[t]); tj = v('L1.9.TARIF_JAM_HARIAN', t)
    per = {}
    for p in P:
        jam = sum(PR[t][p]['uin'][s] * JOU[(p, s)] for s in S if BASIS[s] == 'JAM')
        bor = F(0)
        for s in S:
            if BASIS[s] == 'BORONG':
                tk = v('L2.E2.TARIF_BORONG_PRODUK', t, p=p, s=s) or v('L3.PRD24.TARIF_BORONG_L3', t, s=s)
                bor += PR[t][p]['uout'][s] * tk
        per[p] = dict(jam=jam, harian=jam * tj * f_, borong=bor * f_, tot=(jam * tj + bor) * f_)
    shp = {p: F(0) for p in P}
    for s in S:
        if CAP[t]['bshift'][s] and CAP[t]['jm_s'][s]:
            for p in P:
                shp[p] += CAP[t]['bshift'][s] * PR[t][p]['uin'][s] * JMU[(p, s)] / CAP[t]['jm_s'][s]
    tot = sum(per[p]['tot'] for p in P)
    shift_tot = sum(CAP[t]['bshift'].values())
    UV[t] = dict(per=per, tot=tot, shp=shp, shift_tot=shift_tot, ke_l1=tot + shift_tot,
                 harian=sum(per[p]['harian'] for p in P), borong=sum(per[p]['borong'] for p in P))

# ------------------------------------------------------------------ SDM (K-50..K-58)
SD = {t: {} for t in T}
thr_b = {k: sa('L1.9.UTANG_THR', k=k) for k in K}; bon_b = {k: sa('L1.9.UTANG_BONUS', k=k) for k in K}
PROG = ['KES', 'JHT', 'JKK', 'JKM', 'JP']
for t in T:
    nmon = int(t[-2:])
    for k in K:
        hc = v('L1.9.HC_DASAR', t, k=k) + v('L1.9.HC_KHUSUS', t, k=k)
        dasar = (v('L1.9.GAJI_POKOK', t, k=k) + v('L1.9.TUNJANGAN', t, k=k)) * IUPAH[t] * (1 + SKU[t])
        gaji = hc * dasar * (1 + v('L1.9.LEMBUR_PCT', t, k=k))
        harian = UV[t]['ke_l1'] if k == 'LANGSUNG' else F(0)
        thr = hc * dasar * v('L1.9.FAKTOR_THR', t, k=k) / 12
        bon = hc * dasar * v('L1.9.FAKTOR_BONUS', t, k=k) / 12
        bp = {}
        for g_ in PROG:
            bt = v('L1.9.BATAS_' + g_, t)
            bp[g_] = hc * (min(dasar, bt) if bt else dasar) * v('L1.9.TARIF_' + g_, t)
        bpjs = sum(bp.values())
        thr_aw = thr_b[k]
        thr_bayar = thr_aw + thr if nmon == int(v('L1.9.BULAN_THR', t)) else F(0)
        thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]
        bon_bayar = bon_aw + bon if nmon == int(v('L1.9.BULAN_BONUS', t)) else F(0)
        bon_b[k] = bon_aw + bon - bon_bayar
        tot = gaji + harian + thr + bon + bpjs
        ug = (gaji + harian) * v('L1.9.HARI_BAYAR_GAJI', t) / DAYS[t]
        ub = bpjs * v('L1.9.HARI_BAYAR_BPJS', t) / DAYS[t]
        SD[t][k] = dict(hc=hc, dasar=dasar, gaji=gaji, harian=harian, thr=thr, bon=bon, bp=bp, bpjs=bpjs, tot=tot,
                        ug=ug, ub=ub, thr_aw=thr_aw, thr_bayar=thr_bayar, thr_ak=thr_b[k], bon_aw=bon_aw,
                        bon_bayar=bon_bayar, bon_ak=bon_b[k])

# ------------------------------------------------------------------ biaya produk (K-28..K-35)
POOL_ID = {'listrik pabrik': 'LISTRIK', 'air dan utilitas': 'AIR', 'pemeliharaan mesin': 'PEML_MESIN',
           'pemeliharaan bangunan': 'PEML_BANG', 'rumah tangga pabrik': 'RT_PABRIK', 'mutu dan sanitasi': 'MUTU',
           'asuransi pabrik': 'ASURANSI_PABRIK'}
GERAK = ['listrik pabrik', 'air dan utilitas', 'pemeliharaan mesin']
PB = v('L2.E2.PORSI_BERSAMA')
CO = {t: {} for t in T}
wip_b = {p: sa('L2.E2.SALDO_WIP', p=p) for p in P}
fgv_b = {p: sa('L2.E2.SALDO_JADI', p=p) for p in P}
for t in T:
    I = IINF[t]; cap = CAP[t]
    en = {}
    for p in P:
        d = {}
        for s in S:
            for j in J:
                d[(s, j)] = PR[t][p]['uout'][s] * v('L3.PRD24.ENERGI_STD', t, p=p, s=s, j=j) * v('L3.PRD24.HARGA_ENERGI_L3', t, j=j) * I * (1 + SKE[t])
        en[p] = dict(rinci=d, tot=sum(d.values()))
    peny_pabrik_fa = sum(FA[t][a]['peny'] for a in A if FA[t][a]['tuj'] == 'PABRIK')
    peny_pabrik_rou = LS[t]['peny'] if TUJ_SEWA == 'PABRIK' else F(0)
    pool = {'SDM tidak langsung': SD[t]['TIDAK_LANGSUNG']['tot'] * PB, 'staf pabrik': SD[t]['STAF_PABRIK']['tot'] * PB,
            'penyusutan pabrik': (peny_pabrik_fa + peny_pabrik_rou) * PB}
    for g_, nm in POOL_ID.items():
        pool[g_] = v(f'L2.E2.POOL_{nm}_DASAR', t) * I * ((1 + SKE[t]) if g_ == 'listrik pabrik' else 1)
    jm_tot = sum(cap['jm_p'].values())
    gerak = {g_: v(f'L2.E2.POOL_{POOL_ID[g_]}_TARIF', t) * jm_tot * I * ((1 + SKE[t]) if g_ == 'listrik pabrik' else 1) for g_ in GERAK}
    basis = {}
    for g_ in G:
        if g_ in ('SDM tidak langsung', 'staf pabrik', 'rumah tangga pabrik'): basis[g_] = cap['jo_p']
        elif g_ == 'pemeliharaan bangunan': basis[g_] = {p: v('L2.E2.LUAS_PRODUK', t, p=p) for p in P}
        elif g_ == 'mutu dan sanitasi': basis[g_] = {p: PR[t][p]['prod'] for p in P}
        else: basis[g_] = cap['jm_p']
    var = {g_: pool[g_] * v('L3.PRD24.POOL_VAR_L3', t, g=g_) for g_ in G}
    tet = {g_: pool[g_] - var[g_] for g_ in G}
    serap = {g_: tet[g_] * cap['fs'] for g_ in G}
    idle = sum(tet[g_] - serap[g_] for g_ in G)
    alok = {p: {} for p in P}
    for g_ in G:
        sb = sum(basis[g_].values())
        for p in P:
            alok[p][g_] = (var[g_] + serap[g_]) * basis[g_][p] / sb if sb else F(0)
        if not sb: idle += var[g_] + serap[g_]
    ovg = {p: (sum(gerak.values()) * cap['jm_p'][p] / jm_tot if jm_tot else F(0)) for p in P}
    # upah langsung (K-33)
    Ltot = SD[t]['LANGSUNG']['tot'] * PB
    sisa = Ltot - UV[t]['ke_l1']
    jo_tot = sum(cap['jo_p'].values())
    upah = {}
    for p in P:
        b1 = UV[t]['per'][p]['tot']; b2 = UV[t]['shp'][p]; b3 = sisa * cap['jo_p'][p] / jo_tot
        upah[p] = dict(b1=b1, b2=b2, b3=b3, tot=b1 + b2 + b3)
    for p in P:
        bahan = sum(USE[t][(p, m)] * BH[t][m]['avg'] for m in M)
        ovh_alok = sum(alok[p].values())
        ovh = ovh_alok + ovg[p]
        biaya = bahan + upah[p]['tot'] + en[p]['tot'] + ovh
        hwip = v('L3.PRD24.HARI_PROSES', t, p=p) + v('L3.PRD24.HARI_KARANTINA', t, p=p)
        wip1 = biaya * hwip / DAYS[t]
        sel = biaya + wip_b[p] - wip1
        r_ = PR[t][p]
        den = r_['awal'] + r_['prod']
        cpp = (fgv_b[p] + sel) / den if den else F(0)
        hpp = r_['jual'] * cpp; afk = r_['hapus'] * cpp
        fg1 = fgv_b[p] + sel - hpp - afk
        CO[t][p] = dict(bahan=bahan, upah=upah[p], en=en[p], ovh_alok=ovh_alok, ovg=ovg[p], ovh=ovh, alok=alok[p],
                        biaya=biaya, hwip=hwip, wip0=wip_b[p], wip1=wip1, sel=sel, fg0=fgv_b[p], cpp=cpp, hpp=hpp,
                        afk=afk, fg1=fg1)
        wip_b[p] = wip1; fgv_b[p] = fg1
    pool_tunai = sum(pool[g_] for g_ in POOL_ID) + sum(gerak.values())
    CO[t]['_'] = dict(pool=pool, gerak=gerak, var=var, tet=tet, serap=serap, idle=idle, basis=basis, Ltot=Ltot,
                      sisa=sisa, jo_tot=jo_tot, jm_tot=jm_tot, peny_pabrik_fa=peny_pabrik_fa,
                      peny_pabrik_rou=peny_pabrik_rou, pool_tunai=pool_tunai)

# ------------------------------------------------------------------ lapis umum: laporan
TPPN = v('L1.13.TARIF_PPN'); PMASUK = v('L1.13.PORSI_PPN_MASUKAN'); TPPH = v('L1.13.TARIF_PPH')
GA_ID = ['SEWA_KANTOR', 'UTIL_KANTOR', 'KOMUNIKASI', 'ATK', 'PERJALANAN', 'PROFESIONAL', 'IZIN', 'ASURANSI', 'TI',
         'PEML_KANTOR', 'REPRESENTASI', 'SUMBANGAN', 'BANK', 'LAIN_UMUM']
GA_AKUN = {'SEWA_KANTOR': 'GA_SEWA_KANTOR', 'UTIL_KANTOR': 'GA_UTIL_KANTOR', 'KOMUNIKASI': 'GA_KOMUNIKASI', 'ATK': 'GA_ATK',
           'PERJALANAN': 'GA_PERJALANAN', 'PROFESIONAL': 'GA_PROFESIONAL', 'IZIN': 'GA_IZIN', 'ASURANSI': 'GA_ASURANSI',
           'TI': 'GA_TI', 'PEML_KANTOR': 'GA_PEML_KANTOR', 'REPRESENTASI': 'GA_REPRESENTASI', 'SUMBANGAN': 'GA_SUMBANGAN',
           'BANK': 'GA_BANK', 'LAIN_UMUM': 'GA_LAIN_UMUM'}
DEPT = ANG['d']
KI, RK = [f for f in FAS if ATR.get((f, 'L1.12.JENIS')) == 'BERJANGKA' or txt('L1.12.JENIS', '*', f=f) == 'BERJANGKA'][0], \
         [f for f in FAS if ATR.get((f, 'L1.12.JENIS')) == 'REVOLVER' or txt('L1.12.JENIS', '*', f=f) == 'REVOLVER'][0]

O = dict(kas=sa('L1.15.KAS'), piut={c: sa('L1.14.PIUTANG', c=c) for c in C}, ckpn={c: sa('L1.14.CKPN_SALDO', c=c) for c in C},
         akr=sa('L1.12.AKRUAL'), ub=sa('L1.14.UTANG_BAHAN'), ul=sa('L1.14.UTANG_LAIN'), imb=sa('L1.9.LIAB_IMBALAN'),
         ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'), ki=sa('L1.12.PINJAMAN', f=KI), rk=sa('L1.12.PINJAMAN', f=RK),
         modal=sa('L1.13.MODAL'), sl=sa('L1.13.SALDO_LABA'), oci=sa('L1.13.AKUM_OCI'), prov=sa('L1.12.PROVISI'),
         ptg=sa('L1.13.PAJAK_TANGGUHAN_SALDO'), prepaid=sa('L1.12.PREPAID_SALDO'),
         ug={k: sa('L1.9.UTANG_GAJI', k=k) for k in K}, ubp={k: sa('L1.9.UTANG_BPJS', k=k) for k in K},
         thr={k: sa('L1.9.UTANG_THR', k=k) for k in K}, bon={k: sa('L1.9.UTANG_BONUS', k=k) for k in K},
         bahan={m: sa('L2.E2.SALDO_BAHAN', m=m) for m in M}, wip={p: sa('L2.E2.SALDO_WIP', p=p) for p in P},
         fg={p: sa('L2.E2.SALDO_JADI', p=p) for p in P},
         fa_h=sum(sa('L1.11.HARGA', a=a) for a in A), fa_ak=sum(sa('L1.11.AKUM', a=a) for a in A),
         adp=sum(sa('L1.11.ADP', a=a) for a in A), rou=sa('L1.12.ROU', l=SEWA), liab_sewa=sa('L1.12.LIAB_SEWA', l=SEWA),
         um_pel={c: sa('L1.14.UM_PELANGGAN', c=c) for c in C}, um_pem=sa('L1.14.UM_PEMASOK'))
O['mka'] = (sum(O['piut'].values()) - sum(O['ckpn'].values()) + sum(O['bahan'].values()) + sum(O['wip'].values())
            + sum(O['fg'].values()) + O['um_pem'] + O['prepaid'])
O['mkl'] = (O['ub'] + O['ul'] + sum(O['um_pel'].values()) + O['akr'] + sum(O['thr'].values()) + sum(O['ug'].values())
            + sum(O['ubp'].values()) + sum(O['bon'].values()) + O['imb'] + O['pph'] + O['ppn'] + O['prov'])
O['aset'] = O['kas'] + O['mka'] + O['fa_h'] - O['fa_ak'] + O['adp'] + O['rou'] + O['ptg']
O['liab'] = O['mkl'] + O['ki'] + O['rk'] + O['liab_sewa']
O['ek'] = O['modal'] + O['sl'] + O['oci']

R = {}
st = dict(kas=O['kas'], piut=dict(O['piut']), ckpn=dict(O['ckpn']), akr=O['akr'], ub=O['ub'], ul=O['ul'], imb=O['imb'],
          ppn=O['ppn'], pph=O['pph'], ki=O['ki'], rk=O['rk'], sl=O['sl'], ptg=O['ptg'], prov=O['prov'],
          ug=dict(O['ug']), ubp=dict(O['ubp']), lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0), mka=O['mka'], mkl=O['mkl'])
for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]
    rev = REV[t]
    neto_c = {c: sum(rev[(p, c)]['neto'] for p in P) for c in C}
    afal = {p: PR[t][p]['reject'] * v('L3.PRD24.AFAL_JUAL_PCT', t, p=p) * v('L3.PRD24.NRV_AFAL', t, p=p) for p in P}
    pend = sum(neto_c.values()) + sum(afal.values())
    hpp_p = sum(CO[t][p]['hpp'] for p in P); afk = sum(CO[t][p]['afk'] for p in P); idle = CO[t]['_']['idle']
    hpp = hpp_p + idle + afk
    vol_c = {c: sum(VOLJ[t][(p, c)] for p in P) for c in C}
    kirim = sum(vol_c[c] * v('L1.8.KIRIM_UNIT', t, c=c) for c in C)
    komisi = sum(neto_c[c] * v('L1.8.KOMISI_PCT', t, c=c) for c in C)
    promosi = v('L1.8.PROMOSI_DASAR', t) * I
    listing = sum(v('L1.8.LISTING', t, c=c) for c in C)
    piut = {c: neto_c[c] * (1 + v('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN) * v('L1.14.DSO', t, c=c) / D for c in C}
    ckpn = {c: piut[c] * v('L1.14.CKPN_PCT', t, c=c) for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = sum(FA[t][a]['peny'] for a in A if FA[t][a]['tuj'] == 'JUAL') + (LS[t]['peny'] if TUJ_SEWA == 'JUAL' else 0)
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck
    ga = {g_: sum(v(f'L1.10.{g_}_DASAR', t, d=d) for d in DEPT) * I for g_ in GA_ID}
    ga_tot = sum(ga.values())
    bersama = v('L1.18.BIAYA_BERSAMA', t) * v('L1.18.PORSI_ENTITAS', t)
    peny_umum = sum(FA[t][a]['peny'] for a in A if FA[t][a]['tuj'] == 'UMUM') + (LS[t]['peny'] if TUJ_SEWA == 'UMUM' else 0)
    imbal = v('L1.9.IMBALAN_KERJA', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + imbal + PP[t]['amort'] + bersama
    laba_lepas = sum(FA[t][a]['laba'] for a in A)
    prov_beban = v('L1.12.PROVISI_BEBAN', t)
    lain_in = v('L1.15.LAIN_LAIN', t)
    lain = laba_lepas + lain_in - prov_beban
    ebit = pend - hpp - bj - bu + lain
    peny_fa = sum(FA[t][a]['peny'] for a in A)
    peny_tot = peny_fa + LS[t]['peny']
    bunga_ki = st['ki'] * v('L1.12.BUNGA_PCT', t, f=KI) / 12
    bunga_rk = st['rk'] * v('L1.12.BUNGA_PCT', t, f=RK) / 12
    pdpt_bunga = v('L1.15.PDPT_BUNGA', t)
    keu = bunga_ki + bunga_rk + LS[t]['bunga'] - pdpt_bunga
    lsp = ebit - keu
    # PPh (K-83)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += v('L1.13.KOREKSI', t)
    pkp = st['lsp_ytd'] + st['kor_ytd'] - v('L1.13.RUGI_FISKAL_AWAL', t)
    pph_ytd = max(F(0), pkp) * TPPH
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    ptg_raw = raw('L1.13.PAJAK_TANGGUHAN_SALDO', t)
    ptg = F(ptg_raw) if ptg_raw not in (None, '') else F(0)
    pt_beban = st['ptg'] - ptg
    lb = lsp - pph - pt_beban
    oci = v('L1.9.UKUR_ULANG', t) * -1
    # PPN (K-80..K-82)
    ppn_k = (sum(neto_c[c] * v('L1.13.PORSI_KENA_PPN', t, c=c) for c in C) + sum(afal.values())) * TPPN
    beli_b = sum(BH[t][m]['beli_rp'] for m in M)
    pool_tunai = CO[t]['_']['pool_tunai']
    energi = sum(CO[t][p]['en']['tot'] for p in P)
    dasar_lain = ga_tot + pool_tunai + energi + kirim + promosi + listing
    capex = sum(FA[t][a]['capex'] for a in A)
    ppn_m = (beli_b + dasar_lain + capex) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph25 = v('L1.13.PPH25', t); pph29 = v('L1.13.BAYAR_PPH29', t)
    pph_akhir = st['pph'] + pph - pph25 - pph29
    # modal kerja
    ub = beli_b * (1 + TPPN * PMASUK) * v('L1.14.DPO_BAHAN', t) / D
    ul = dasar_lain * (1 + TPPN * PMASUK) * v('L1.14.DPO_LAIN', t) / D
    akr = (ga_tot + pool_tunai + energi) * v('L1.12.HARI_AKRUAL', t) / D
    pesangon = v('L1.9.BAYAR_PESANGON', t)
    imb = st['imb'] + imbal - pesangon + v('L1.9.UKUR_ULANG', t)
    prov = st['prov'] + prov_beban - v('L1.12.PROVISI_PAKAI', t)
    um_pel = sum(v('L1.14.UM_PELANGGAN', t, c=c) for c in C); um_pem = v('L1.14.UM_PEMASOK', t)
    pers_b = sum(BH[t][m]['ev'] for m in M); pers_w = sum(CO[t][p]['wip1'] for p in P); pers_j = sum(CO[t][p]['fg1'] for p in P)
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    mka = sum(piut.values()) - sum(ckpn.values()) + pers_b + pers_w + pers_j + um_pem + PP[t]['akhir']
    mkl = ub + ul + um_pel + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + prov
    # arus kas (K-103)
    op = lb + peny_tot + pt_beban - laba_lepas - (mka - st['mka']) + (mkl - st['mkl']) - v('L1.9.UKUR_ULANG', t)
    hasil = sum(FA[t][a]['hasil'] for a in A)
    inv = hasil - capex
    cair = v('L1.12.CAIR', t, f=KI); angs = v('L1.12.ANGSURAN', t, f=KI)
    setmod = v('L1.13.SETOR_MODAL', t); div = v('L1.13.DIVIDEN', t)
    fin0 = cair - angs - LS[t]['pokok'] + setmod - div
    kas_pre = st['kas'] + op + inv + fin0
    kmin = v('L1.12.KAS_MIN', t); plafon = v('L1.12.PLAFON', t, f=RK)
    if kas_pre < kmin:
        rv = min(kmin - kas_pre, plafon - st['rk'])
    else:
        rv = -min(kas_pre - kmin, st['rk'])
    fin = fin0 + rv
    kas = kas_pre + rv
    # kas metode langsung (pemeriksaan independen)
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['harian'] - (SD[t][k]['ug'] - st['ug'][k]) + SD[t][k]['bpjs']
                  - (SD[t][k]['ub'] - st['ubp'][k]) + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    masuk = (sum(neto_c[c] * (1 + v('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN) for c in C) - (sum(piut.values()) - sum(st['piut'].values()))
             + sum(afal.values()) * (1 + TPPN) + hasil + pdpt_bunga + lain_in + cair + setmod + max(F(0), rv))
    keluar = (beli_b * (1 + TPPN * PMASUK) - (ub - st['ub']) + dasar_lain * (1 + TPPN * PMASUK) - (ul - st['ul']) - (akr - st['akr'])
              + komisi + bersama + sdm_kas + pesangon + PP[t]['bayar'] + capex * (1 + TPPN * PMASUK) + LS[t]['bayar']
              + bunga_ki + bunga_rk + angs + setor + pph25 + pph29 + div + max(F(0), -rv))
    kas_langsung = st['kas'] + masuk - keluar
    fa_h = sum(FA[t][a]['h'] for a in A); fa_ak = sum(FA[t][a]['ak'] for a in A); adp = sum(FA[t][a]['adp'] for a in A)
    ki = st['ki'] + cair - angs; rk = st['rk'] + rv
    sl = st['sl'] + lb - div
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + ptg
    liab = mkl + ki + rk + LS[t]['liab']
    ek = O['modal'] + setmod + sl + O['oci'] + oci
    R[t] = dict(rev=rev, neto_c=neto_c, afal=afal, pend=pend, hpp_p=hpp_p, idle=idle, afk=afk, hpp=hpp, vol_c=vol_c,
                kirim=kirim, komisi=komisi, promosi=promosi, listing=listing, piut=piut, ckpn=ckpn, bck=bck,
                peny_jual=peny_jual, bj=bj, ga=ga, ga_tot=ga_tot, bersama=bersama, peny_umum=peny_umum, imbal=imbal,
                bu=bu, laba_lepas=laba_lepas, lain_in=lain_in, prov_beban=prov_beban, lain=lain, ebit=ebit,
                peny_fa=peny_fa, peny_tot=peny_tot, ebitda=ebit + peny_tot, bunga_ki=bunga_ki, bunga_rk=bunga_rk,
                pdpt_bunga=pdpt_bunga, keu=keu, lsp=lsp, pkp=pkp, pph_ytd=pph_ytd, pph=pph, pt_beban=pt_beban, ptg=ptg,
                lb=lb, oci=oci, ppn_k=ppn_k, beli_b=beli_b, pool_tunai=pool_tunai, energi=energi, dasar_lain=dasar_lain,
                capex=capex, ppn_m=ppn_m, setor=setor, ppn_awal=st['ppn'], ppn_akhir=ppn_akhir, pph_awal=st['pph'],
                pph25=pph25, pph29=pph29, pph_akhir=pph_akhir, ub=ub, ul=ul, akr=akr, pesangon=pesangon, imb=imb,
                prov=prov, um_pel=um_pel, um_pem=um_pem, pers_b=pers_b, pers_w=pers_w, pers_j=pers_j, thr=thr, bon=bon,
                ug=ug, ubp=ubp, mka=mka, mkl=mkl, mka0=st['mka'], mkl0=st['mkl'], op=op, hasil=hasil, inv=inv,
                cair=cair, angs=angs, setmod=setmod, div=div, fin0=fin0, kas_pre=kas_pre, kmin=kmin, rv=rv, fin=fin,
                kas0=st['kas'], kas=kas, kas_langsung=kas_langsung, fa_h=fa_h, fa_ak=fa_ak, adp=adp, ki0=st['ki'],
                rk0=st['rk'], ki=ki, rk=rk, sl0=st['sl'], sl=sl, aset=aset, liab=liab, ek=ek, rou=LS[t]['rou'],
                liab_sewa=LS[t]['liab'], prepaid=PP[t]['akhir'], sdm_kas=sdm_kas)
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, ki=ki, rk=rk,
              sl=sl, ptg=ptg, prov=prov, ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K},
              mka=mka, mkl=mkl)

# ------------------------------------------------------------------ pemeriksaan sendiri
CHECK = []
for t in T:
    x = R[t]
    alok_ok = sum(sum(CO[t][p]['alok'].values()) + CO[t][p]['ovg'] for p in P) + x['idle'] - \
        (sum(CO[t]['_']['pool'].values()) + sum(CO[t]['_']['gerak'].values()))
    upah_ok = sum(CO[t][p]['upah']['tot'] for p in P) - CO[t]['_']['Ltot']
    CHECK.append(dict(t=t, neraca=x['aset'] - x['liab'] - x['ek'], kas_langsung=x['kas'] - x['kas_langsung'],
                      kas_mutasi=x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas'], alokasi=alok_ok, upah=upah_ok))
OPEN_CHECK = O['aset'] - O['liab'] - O['ek']

if __name__ == '__main__':
    print('neraca pembuka selisih', OPEN_CHECK, '; tb_awal jumlah', sum(TB0.values()))
    for c in CHECK: print({k: (float(v_) if not isinstance(v_, str) else v_) for k, v_ in c.items()})
    for t in T:
        x = R[t]
        print(t, 'pend', fmt(x['pend']), 'hpp', fmt(x['hpp']), 'lb', fmt(x['lb']), 'kas', fmt(x['kas']), 'rv', fmt(x['rv']),
              'util', float(CAP[t]['umax']), 'fs', float(CAP[t]['fs']), 'shift', CAP[t]['shift'])
