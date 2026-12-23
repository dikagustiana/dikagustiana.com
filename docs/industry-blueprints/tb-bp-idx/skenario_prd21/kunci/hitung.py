# Hitung tangan KUNCI PRD-21 (penyusun kunci), langsung dari KEBIJAKAN.md PRD-21 dan masukan/ yang sudah ditetapkan.
# Tidak membaca registry, paket, tertutup, mesin, atau rumus. Presisi penuh (Fraction); pembulatan hanya saat menulis.
import csv, math
from fractions import Fraction as F

OUT = '/home/claude/backtest/PRD-21'
MAS = OUT + '/masukan'

# ------------------------------------------------------------------ baca masukan
def rcsv(path):
    with open(path, encoding='utf-8') as f:
        return list(csv.DictReader(f))

def num(s):
    s = (s or '').strip()
    if s == '': return None
    try: return F(s)          # desimal panjang dipakai apa adanya (pecahan eksak dari teks)
    except ValueError: return s

PER = rcsv(MAS + '/periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}

ANG = rcsv(MAS + '/anggota.csv')
def mem(d): return [r['anggota'] for r in ANG if r['dimensi'] == d]
P, C, S, M, J, G, K = mem('p'), mem('c'), mem('s'), mem('m'), mem('j'), mem('g'), mem('k')
A, L_, FAS, DEPTS = mem('a'), mem('l'), mem('f'), mem('d')
ATTR = {}
for r in ANG:
    for kv in (r['atribut'] or '').split(';'):
        if '=' in kv:
            k_, v_ = kv.split('=', 1); ATTR[(r['dimensi'], r['anggota'], k_)] = v_

def pidx(s):
    if not s: return frozenset()
    return frozenset(tuple(x.split('=', 1)) for x in s.split('|'))

ISI = {}   # (id, idx) -> {periode: nilai}
for r in rcsv(MAS + '/isian.csv'):
    ISI.setdefault((r['id'], pidx(r['indeks'])), {})[r['periode']] = num(r['nilai'])

def V(id_, t=None, default=F(0), **idx):
    d = ISI.get((id_, frozenset(idx.items())))
    if d is None: return default
    if t is not None and t in d: return d[t] if d[t] is not None else default
    if '*' in d and d['*'] is not None: return d['*']
    return default

SA = {}
for r in rcsv(MAS + '/saldo_awal.csv'):
    SA[(r['id'], pidx(r['indeks']))] = num(r['nilai'])
def S0(id_, **idx): return SA.get((id_, frozenset(idx.items())), F(0)) or F(0)

TB0 = {r['akun']: num(r['nilai']) for r in rcsv(MAS + '/tb_awal.csv')}

def mi(ym):
    y, m = str(ym).split('-'); return int(y) * 12 + int(m) - 1
def ti(t): return T.index(t)
def nxt(t): i = ti(t); return T[i + 1] if i + 1 < len(T) else t   # K-03

# ------------------------------------------------------------------ util
def rnd(x):
    x = F(x)
    return int(math.floor(x + F(1, 2))) if x >= 0 else -int(math.floor(-x + F(1, 2)))
def rnd6(x):
    q = rnd(F(x) * 10**6); s = '-' if q < 0 else ''; q = abs(q)
    return f"{s}{q // 10**6}.{q % 10**6:06d}"
def fmt(x, d=2):
    s = f"{float(F(x)):,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')

# ------------------------------------------------------------------ skenario (K-08) dan indeks (K-07)
SK = {k: {t: V('L1.17.' + k, t) for t in T} for k in ['SKEN_VOL', 'SKEN_HARGA', 'SKEN_BAHAN', 'SKEN_ENERGI', 'SKEN_UPAH']}
IINF, IUPAH = {}, {}
a_, b_ = F(1), F(1)
for t in T:
    a_ *= 1 + V('L1.1.INFLASI', t); b_ *= 1 + V('L1.1.NAIK_UPAH', t)
    IINF[t], IUPAH[t] = a_, b_
HK = {t: DAYS[t] - V('L1.1.HARI_LIBUR', t) for t in T}   # K-05

TPPN = V('L1.13.TARIF_PPN'); PMASUK = V('L1.13.PORSI_PPN_MASUKAN'); TPPH = V('L1.13.TARIF_PPH')
KURS = {t: V('L1.1.KURS', t) for t in T}

# ------------------------------------------------------------------ B. penjualan (K-10..K-16)
REV = {t: {} for t in T}
for t in T:
    for p in P:
        for c in C:
            vol = V('L2.E2.VOL_JUAL', t, p=p, c=c) * (1 + SK['SKEN_VOL'][t])
            h = V('L3.PRD21.HARGA_FOB_CMT', t, p=p, c=c) * (1 + SK['SKEN_HARGA'][t])
            kot = vol * h
            pot = kot * V('L3.PRD21.DISKON_KANAL', t, c=c)
            lebih = max(F(0), V('L3.PRD21.KONSUMSI_CMT', t, p=p) - V('L3.PRD21.JATAH_KAIN', t, p=p))
            kpct = lebih * V('L3.PRD21.HARGA_KAIN_PEMBELI', t, p=p) / h if h != 0 else F(0)
            kl = kot * kpct
            ret = V('L3.PRD21.RETUR_KANAL', t, p=p, c=c) * (kot - pot)
            REV[t][(p, c)] = dict(vol=vol, h=h, kot=kot, pot=pot, kpct=kpct, kl=kl, ret=ret, neto=kot - pot - kl - ret)

def jual_p(t, p): return sum(REV[t][(p, c)]['vol'] for c in C)

# ------------------------------------------------------------------ C. rute, rencana produksi (K-21, K-21a, K-23)
LEWAT = {(p, s): V('L2.E2.TIDAK_LEWAT', p=p, s=s, default='') != 'YA' for p in P for s in S}
REJ = {(p, s): V('L3.PRD21.REJECT_STASIUN', p=p, s=s) for p in P for s in S}
def fh(p, s):
    r = F(1)
    for s2 in S[S.index(s):]:
        if LEWAT[(p, s2)]: r *= 1 - REJ[(p, s2)]
    return r

PR = {t: {} for t in T}
for p in P:
    awal = S0('L2.E2.STOK_JADI_UNIT', p=p)
    for t in T:
        jl = jual_p(t, p)
        target = jual_p(nxt(t), p) * V('L3.PRD21.HARI_FG', t, p=p) / DAYS[t]
        hapus = awal * V('L2.E2.PENGHAPUSAN_PCT', t, p=p)
        prod = max(F(0), jl + target + hapus - awal)
        akhir = awal + prod - jl - hapus
        uin = {s: (prod / fh(p, s) if LEWAT[(p, s)] else F(0)) for s in S}
        uout = {s: uin[s] * (1 - REJ[(p, s)]) if LEWAT[(p, s)] else F(0) for s in S}
        inp = prod / fh(p, S[0])
        PR[t][p] = dict(awal=awal, jual=jl, target=target, hapus=hapus, prod=prod, akhir=akhir, uin=uin, uout=uout,
                        inp=inp, reject=inp - prod)
        awal = akhir

# ------------------------------------------------------------------ kapasitas, jam, shift (K-20, K-22, K-22a)
GRUP = {s: V('L3.PRD21.GRUP_STASIUN', s=s, default=ATTR.get(('s', s, 'L3.PRD21.GRUP_STASIUN'), '')) for s in S}
BASIS_UPAH = {s: V('L3.PRD21.BASIS_UPAH_L3', s=s, default=ATTR.get(('s', s, 'L3.PRD21.BASIS_UPAH_L3'), '')) for s in S}
def jo_unit(p, s, t):
    if GRUP[s] == 'JAHIT':
        e = V('L3.PRD21.EFISIENSI_LINI', t, p=p)
        return V('L3.PRD21.SAM_JAM', t, p=p) / e if e != 0 else F(0)
    return V('L3.PRD21.JAM_ORANG_LAIN', t, p=p, s=s)

CAP = {}
for t in T:
    hk = HK[t]; d = {}
    kotor = {s: hk * V('L3.PRD21.SHIFT_L3', t, s=s) * V('L3.PRD21.JAM_SHIFT_L3', t, s=s) * V('L3.PRD21.LINI_L3', t, s=s) for s in S}
    henti = {s: V('L3.PRD21.HENTI_LAIN_PCT', t, s=s) +
                (V('L3.PRD21.SETUP_JAM', t, s=s) * V('L3.PRD21.SETUP_KALI', t, s=s) / kotor[s] if kotor[s] != 0 else F(0)) for s in S}
    avail = {s: kotor[s] * (1 - henti[s]) for s in S}
    jm = {(p, s): PR[t][p]['uin'][s] * V('L3.PRD21.JAM_MESIN_STD', t, p=p, s=s) for p in P for s in S}
    jo = {(p, s): PR[t][p]['uin'][s] * jo_unit(p, s, t) for p in P for s in S}
    jm_s = {s: sum(jm[(p, s)] for p in P) for s in S}
    util = {s: jm_s[s] / avail[s] if avail[s] != 0 else F(0) for s in S}
    umax = max(util.values())
    fs = min(F(1), umax / V('L3.PRD21.UTIL_NORMAL', t))
    jm_p = {p: sum(jm[(p, s)] for s in S) for p in P}
    jo_p = {p: sum(jo[(p, s)] for s in S) for p in P}
    jm_tot = sum(jm_p.values()); jo_tot = sum(jo_p.values())
    # shift tambahan
    satu = {s: hk * V('L3.PRD21.JAM_SHIFT_L3', t, s=s) * V('L3.PRD21.LINI_L3', t, s=s) * (1 - henti[s]) for s in S}
    kurang = {s: max(F(0), jm_s[s] - avail[s]) for s in S}
    shift = {}
    for s in S:
        cad = V('L2.E2.SHIFT_CADANGAN', t, s=s)
        shift[s] = min(cad, F(math.ceil(kurang[s] / satu[s]))) if (cad != 0 and satu[s] != 0) else F(0)
    bshift = {s: shift[s] * V('L2.E2.BIAYA_SHIFT_DASAR', t, s=s) * IUPAH[t] * (1 + SK['SKEN_UPAH'][t]) for s in S}
    CAP[t] = dict(hk=hk, kotor=kotor, henti=henti, avail=avail, jm=jm, jo=jo, jm_s=jm_s, util=util, umax=umax, fs=fs,
                  jm_p=jm_p, jo_p=jo_p, jm_tot=jm_tot, jo_tot=jo_tot, satu=satu, kurang=kurang, shift=shift, bshift=bshift)

# ------------------------------------------------------------------ D. bahan (K-24..K-27)
def resep(p, m, t):
    if m == 'kain utama':
        e = V('L3.PRD21.MARKER_EFF', t, p=p)
        return V('L3.PRD21.METER_PCS_STD', t, p=p) / e if e != 0 else F(0)
    if m == 'benang': return V('L3.PRD21.BENANG_METER', t, p=p)
    if m == 'aksesori': return V('L3.PRD21.AKSESORI_PCS', t, p=p)
    if m == 'zat warna dan kimia': return V('L3.PRD21.KIMIA_UNIT', t, p=p) * (1 + V('L3.PRD21.ULANG_CELUP_PCT', t, p=p))
    if m == 'karton dan kemasan':
        isi = V('L3.PRD21.PCS_PER_KARTON', t, p=p)
        return 1 / isi if isi != 0 else F(0)
    return F(0)
BASIS_PAKAI = {m: V('L2.E2.BASIS_PAKAI', m=m, default='') for m in M}
TITIK = [s for s in S if V('L2.E2.STASIUN_PROSES', s=s, default='') == 'YA']
def pakai(t, p, m):
    r = PR[t][p]; b = BASIS_PAKAI[m]; rs = resep(p, m, t)
    if b == 'PROSES': q = sum(r['uout'][s] for s in TITIK) * rs
    elif b == 'BAGUS': q = r['prod'] * rs
    else: q = r['inp'] * (1 - V('L3.PRD21.REWORK_L3', t, p=p)) * rs
    return q * (1 + V('L3.PRD21.SELISIH_PAKAI_STD', t, m=m))
USE = {t: {(p, m): pakai(t, p, m) for p in P for m in M} for t in T}
def use_m(t, m): return sum(USE[t][(p, m)] for p in P)

BH = {t: {} for t in T}
for m in M:
    sq, sv = S0('L2.E2.STOK_UNIT', m=m), S0('L2.E2.SALDO_BAHAN', m=m)
    for t in T:
        po = V('L3.PRD21.HARGA_PO', t, m=m); lot = V('L3.PRD21.POTONGAN_LOT', t, m=m)
        ang = V('L3.PRD21.ONGKOS_ANGKUT', t, m=m); sus = V('L3.PRD21.SUSUT_TERIMA', t, m=m)
        landed = (po * (1 - lot) + ang) / (1 - sus) if sus != 1 else F(0)
        h = (landed + V('L2.E2.HARGA_USD', t, m=m) * KURS[t]) * (1 + SK['SKEN_BAHAN'][t])
        use = use_m(t, m); use_n = use_m(nxt(t), m)
        target = use_n * V('L3.PRD21.HARI_STOK', t, m=m) / DAYS[t]
        beli = max(F(0), use + target - sq)
        beli_rp = beli * h
        avg = (sv + beli_rp) / (sq + beli) if (sq + beli) != 0 else F(0)
        use_rp = use * avg
        BH[t][m] = dict(sq=sq, sv=sv, po=po, lot=lot, ang=ang, sus=sus, landed=landed, h=h, use=use, use_n=use_n, target=target,
                        beli=beli, beli_rp=beli_rp, avg=avg, use_rp=use_rp, eq=sq + beli - use, ev=sv + beli_rp - use_rp)
        sq, sv = sq + beli - use, sv + beli_rp - use_rp

# ------------------------------------------------------------------ I/J. aset tetap, sewa, prepaid (K-60..K-65)
FA = {t: {} for t in T}
for a in A:
    tuj = V('L1.11.TUJUAN', a=a, default=ATTR.get(('a', a, 'L1.11.TUJUAN'), ''))
    umur = V('L1.11.UMUR', a=a); sisa = V('L1.11.NILAI_SISA', a=a)
    tgl = V('L1.11.TGL', a=a, default=None); siap = V('L1.11.BULAN_SIAP', a=a, default=None)
    lepas = V('L1.11.BULAN_LEPAS', a=a, default=None)
    harga, akum, adp = S0('L1.11.HARGA', a=a), S0('L1.11.AKUM', a=a), S0('L1.11.ADP', a=a)
    for t in T:
        d = dict(tuj=tuj, umur=umur, sisa=sisa, h_awal=harga, ak_awal=akum, adp_awal=adp, capex=V('L1.11.CAPEX', t, a=a),
                 peny=F(0), lepas_h=F(0), lepas_ak=F(0), hasil=V('L1.11.HASIL_JUAL', t, a=a), laba=F(0), pindah=F(0))
        adp += d['capex']
        if siap is not None and str(siap) == t:
            d['pindah'] = adp; harga += adp; adp = F(0)
        if lepas is not None and str(lepas) == t:
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum)
            harga, akum = F(0), F(0)
        else:
            start = tgl if tgl is not None else siap
            if harga > 0 and start is not None and umur and mi(start) <= mi(t) < mi(start) + int(umur):
                d['peny'] = (harga - sisa) / umur
                akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp)
        FA[t][a] = d

LS = {t: {} for t in T}
for l in L_:
    tuj = V('L1.12.TUJUAN_SEWA', l=l, default=ATTR.get(('l', l, 'L1.12.TUJUAN_SEWA'), ''))
    mulai = str(V('L1.12.MULAI_SEWA', l=l, default=''))
    masa = int(V('L1.12.MASA_SEWA', l=l)); r = V('L1.12.DISKONTO', l=l) / 12
    bayar_m = V('L1.12.BAYAR_SEWA', mulai, l=l)     # pembayaran sama tiap bulan sejak mulai (K-64)
    PV = bayar_m * (1 - (1 + r) ** (-masa)) / r * (1 + r) if r != 0 else bayar_m * masa
    liab, rou = S0('L1.12.LIAB_SEWA', l=l), S0('L1.12.ROU', l=l)
    for t in T:
        d = dict(tuj=tuj, PV=PV, r=r, masa=masa, liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0))
        if mulai and mi(mulai) <= mi(t) < mi(mulai) + masa:
            if t == mulai:
                d['tambah'] = PV; liab += PV; rou += PV
            else:
                d['bunga'] = liab * r; liab += d['bunga']
            d['bayar'] = V('L1.12.BAYAR_SEWA', t, l=l); liab -= d['bayar']
            d['peny'] = PV / masa; rou -= d['peny']
        d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
        LS[t][l] = d

PP = {}
pre0 = S0('L1.12.PREPAID_SALDO'); pre = pre0
MASA_M = V('L1.12.MASA_MANFAAT'); SISA_AW = V('L1.12.SISA_MASA_AWAL')
cic0 = pre0 / (SISA_AW if SISA_AW != 0 else MASA_M) if (SISA_AW != 0 or MASA_M != 0) else F(0)
sisa0 = pre0
for t in T:
    a0 = min(cic0, sisa0); sisa0 -= a0
    amort = a0
    for tb in T:
        v = V('L1.12.PREPAID_BAYAR', tb) if tb in ISI.get(('L1.12.PREPAID_BAYAR', frozenset()), {}) else F(0)
        if v and mi(tb) <= mi(t) < mi(tb) + int(MASA_M):
            amort += v / MASA_M
    bayar = V('L1.12.PREPAID_BAYAR', t) if t in ISI.get(('L1.12.PREPAID_BAYAR', frozenset()), {}) else F(0)
    PP[t] = dict(awal=pre, bayar=bayar, amort=amort, amort0=a0, akhir=pre + bayar - amort)
    pre = PP[t]['akhir']

# ------------------------------------------------------------------ H. SDM (K-50..K-58)
TARIF_JAM = V('L1.9.TARIF_JAM_HARIAN')
SD = {t: {} for t in T}
thr_b = {k: S0('L1.9.UTANG_THR', k=k) for k in K}; bon_b = {k: S0('L1.9.UTANG_BONUS', k=k) for k in K}
BTHR, BBON = V('L1.9.BULAN_THR'), V('L1.9.BULAN_BONUS')
for t in T:
    nmon = int(t[-2:])
    # upah variabel engine (K-33 bagian 1), per produk
    uv_p = {}
    for p in P:
        x = F(0)
        for s in S:
            if BASIS_UPAH[s] == 'JAM': x += CAP[t]['jo'][(p, s)] * TARIF_JAM
            elif BASIS_UPAH[s] == 'BORONG':
                tb_ = V('L2.E2.TARIF_BORONG_PRODUK', t, p=p, s=s)
                x += PR[t][p]['uout'][s] * (tb_ if tb_ != 0 else V('L3.PRD21.TARIF_BORONG_L3', t, s=s))
        uv_p[p] = x * IUPAH[t] * (1 + SK['SKEN_UPAH'][t])
    uv = sum(uv_p.values()); shift_tot = sum(CAP[t]['bshift'].values())
    for k in K:
        hc = V('L1.9.HC_DASAR', t, k=k) + V('L1.9.HC_KHUSUS', t, k=k)
        dasar = (V('L1.9.GAJI_POKOK', t, k=k) + V('L1.9.TUNJANGAN', t, k=k)) * IUPAH[t] * (1 + SK['SKEN_UPAH'][t])
        gaji = hc * dasar * (1 + V('L1.9.LEMBUR_PCT', t, k=k))
        harian = (uv + shift_tot) if k == 'LANGSUNG' else F(0)
        thr = hc * dasar * V('L1.9.FAKTOR_THR', t, k=k) / 12
        bon = hc * dasar * V('L1.9.FAKTOR_BONUS', t, k=k) / 12
        def iur(tr, bt):
            tarif = V('L1.9.' + tr, t); batas = V('L1.9.' + bt, t)
            return hc * (min(dasar, batas) if batas != 0 else dasar) * tarif
        kes, jht, jkk, jkm, jp = iur('TARIF_KES', 'BATAS_KES'), iur('TARIF_JHT', 'BATAS_JHT'), iur('TARIF_JKK', 'BATAS_JKK'), \
            iur('TARIF_JKM', 'BATAS_JKM'), iur('TARIF_JP', 'BATAS_JP')
        bpjs = kes + jht + jkk + jkm + jp
        thr_aw = thr_b[k]; thr_bayar = thr_aw + thr if nmon == BTHR else F(0); thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]; bon_bayar = bon_aw + bon if nmon == BBON else F(0); bon_b[k] = bon_aw + bon - bon_bayar
        tot = gaji + harian + thr + bon + bpjs
        ug = (gaji + harian) * V('L1.9.HARI_BAYAR_GAJI', t) / DAYS[t]
        ub = bpjs * V('L1.9.HARI_BAYAR_BPJS', t) / DAYS[t]
        SD[t][k] = dict(hc=hc, dasar=dasar, gaji=gaji, harian=harian, thr=thr, bon=bon, kes=kes, jht=jht, jkk=jkk, jkm=jkm,
                        jp=jp, bpjs=bpjs, tot=tot, ug=ug, ub=ub, thr_aw=thr_aw, thr_bayar=thr_bayar, thr_ak=thr_b[k],
                        bon_aw=bon_aw, bon_bayar=bon_bayar, bon_ak=bon_b[k])
    SD[t]['_'] = dict(uv_p=uv_p, uv=uv, shift_tot=shift_tot)

# ------------------------------------------------------------------ E. biaya produk (K-28..K-35)
POOL_DASAR_ID = {'listrik pabrik': 'L2.E2.POOL_LISTRIK_DASAR', 'air dan utilitas': 'L2.E2.POOL_AIR_DASAR',
                 'pemeliharaan mesin': 'L2.E2.POOL_PEML_MESIN_DASAR', 'pemeliharaan bangunan': 'L2.E2.POOL_PEML_BANG_DASAR',
                 'rumah tangga pabrik': 'L2.E2.POOL_RT_PABRIK_DASAR', 'mutu dan sanitasi': 'L2.E2.POOL_MUTU_DASAR',
                 'asuransi pabrik': 'L2.E2.POOL_ASURANSI_PABRIK_DASAR'}
POOL_TARIF_ID = {'listrik pabrik': 'L2.E2.POOL_LISTRIK_TARIF', 'air dan utilitas': 'L2.E2.POOL_AIR_TARIF',
                 'pemeliharaan mesin': 'L2.E2.POOL_PEML_MESIN_TARIF'}
BASIS_POOL = {'SDM tidak langsung': 'JO', 'staf pabrik': 'JO', 'penyusutan pabrik': 'JM', 'listrik pabrik': 'JM',
              'air dan utilitas': 'JM', 'pemeliharaan mesin': 'JM', 'pemeliharaan bangunan': 'LUAS',
              'rumah tangga pabrik': 'JO', 'mutu dan sanitasi': 'VOL', 'asuransi pabrik': 'JM'}
CO = {t: {} for t in T}
wip_b = {p: S0('L2.E2.SALDO_WIP', p=p) for p in P}
fgv_b = {p: S0('L2.E2.SALDO_JADI', p=p) for p in P}
for t in T:
    I = IINF[t]; cap = CAP[t]; pb = V('L2.E2.PORSI_BERSAMA', t)
    sken_en = 1 + SK['SKEN_ENERGI'][t]
    # energi proses (K-28)
    en = {}
    for p in P:
        x = F(0)
        for s in S:
            for j in J:
                x += PR[t][p]['uout'][s] * V('L3.PRD21.ENERGI_STD', t, p=p, s=s, j=j) * V('L3.PRD21.HARGA_ENERGI_L3', t, j=j)
        en[p] = x * I * sken_en
    # pool (K-29, K-29a)
    peny_pabrik = (sum(FA[t][a]['peny'] for a in A if FA[t][a]['tuj'] == 'PABRIK') +
                   sum(LS[t][l]['peny'] for l in L_ if LS[t][l]['tuj'] == 'PABRIK')) * pb
    pool = {'SDM tidak langsung': SD[t]['TIDAK_LANGSUNG']['tot'] * pb, 'staf pabrik': SD[t]['STAF_PABRIK']['tot'] * pb,
            'penyusutan pabrik': peny_pabrik}
    for g, id_ in POOL_DASAR_ID.items():
        pool[g] = V(id_, t) * I * (sken_en if g == 'listrik pabrik' else 1)
    gerak = {g: V(id_, t) * cap['jm_tot'] * I * (sken_en if g == 'listrik pabrik' else 1) for g, id_ in POOL_TARIF_ID.items()}
    gerak_tot = sum(gerak.values())
    basis = {}
    for g in G:
        b = BASIS_POOL[g]
        if b == 'JO': basis[g] = cap['jo_p']
        elif b == 'JM': basis[g] = cap['jm_p']
        elif b == 'LUAS': basis[g] = {p: V('L2.E2.LUAS_PRODUK', t, p=p) for p in P}
        else: basis[g] = {p: PR[t][p]['prod'] for p in P}
    var = {g: pool[g] * V('L3.PRD21.POOL_VAR_L3', t, g=g) for g in G}
    tet = {g: pool[g] - var[g] for g in G}
    serap = {g: tet[g] * cap['fs'] for g in G}
    idle = sum(tet[g] - serap[g] for g in G)
    alok = {p: {} for p in P}
    for g in G:
        sb = sum(basis[g].values())
        if sb == 0:
            idle += var[g] + serap[g]
            for p in P: alok[p][g] = F(0)
        else:
            for p in P: alok[p][g] = (var[g] + serap[g]) * basis[g][p] / sb
    ovh_gerak = {p: (gerak_tot * cap['jm_p'][p] / cap['jm_tot'] if cap['jm_tot'] != 0 else F(0)) for p in P}
    # upah langsung (K-33)
    Ltot = SD[t]['LANGSUNG']['tot'] * pb
    uv_p = SD[t]['_']['uv_p']; uv = SD[t]['_']['uv']
    sh_p = {p: F(0) for p in P}
    for s in S:
        if cap['bshift'][s] != 0 and cap['jm_s'][s] != 0:
            for p in P: sh_p[p] += cap['bshift'][s] * cap['jm'][(p, s)] / cap['jm_s'][s]
    sisa_L = Ltot - uv - sum(cap['bshift'].values())
    upah = {}
    for p in P:
        sis = sisa_L * cap['jo_p'][p] / cap['jo_tot']
        upah[p] = dict(var=uv_p[p], shift=sh_p[p], sisa=sis, tot=uv_p[p] + sh_p[p] + sis)
    for p in P:
        bahan = sum(USE[t][(p, m)] * BH[t][m]['avg'] for m in M)
        ovh = sum(alok[p].values()) + ovh_gerak[p]
        biaya = bahan + upah[p]['tot'] + en[p] + ovh
        wip1 = biaya * V('L3.PRD21.HARI_BDP', t, p=p) / DAYS[t]
        sel = biaya + wip_b[p] - wip1
        r_ = PR[t][p]
        den = r_['awal'] + r_['prod']
        cpp = (fgv_b[p] + sel) / den if den != 0 else F(0)
        hpp = r_['jual'] * cpp; afk = r_['hapus'] * cpp
        fg1 = fgv_b[p] + sel - hpp - afk
        CO[t][p] = dict(bahan=bahan, upah=upah[p], en=en[p], ovh=ovh, alok=alok[p], ovh_gerak=ovh_gerak[p], biaya=biaya,
                        wip0=wip_b[p], wip1=wip1, sel=sel, fg0=fgv_b[p], cpp=cpp, hpp=hpp, afk=afk, fg1=fg1)
        wip_b[p] = wip1; fgv_b[p] = fg1
    pool_tunai = sum(pool[g] for g in POOL_DASAR_ID) + gerak_tot     # pool 4-10, dasar + kegiatan
    CO[t]['_'] = dict(pool=pool, gerak=gerak, gerak_tot=gerak_tot, var=var, tet=tet, serap=serap, idle=idle, basis=basis,
                      Ltot=Ltot, sisa_L=sisa_L, peny_pabrik=peny_pabrik, pool_tunai=pool_tunai, energi=sum(en.values()))

# ------------------------------------------------------------------ F..N lapis umum
GA_IDS = ['SEWA_KANTOR', 'UTIL_KANTOR', 'KOMUNIKASI', 'ATK', 'PERJALANAN', 'PROFESIONAL', 'IZIN', 'ASURANSI', 'TI',
          'PEML_KANTOR', 'REPRESENTASI', 'SUMBANGAN', 'BANK', 'LAIN_UMUM']
KI = [f for f in FAS if V('L1.12.JENIS', f=f, default=ATTR.get(('f', f, 'L1.12.JENIS'), '')) == 'BERJANGKA']
RK = [f for f in FAS if V('L1.12.JENIS', f=f, default=ATTR.get(('f', f, 'L1.12.JENIS'), '')) == 'REVOLVER']
assert len(RK) == 1
RK = RK[0]

O = dict(kas=S0('L1.15.KAS'), piut={c: S0('L1.14.PIUTANG', c=c) for c in C}, ckpn={c: S0('L1.14.CKPN_SALDO', c=c) for c in C},
         akr=S0('L1.12.AKRUAL'), ub=S0('L1.14.UTANG_BAHAN'), ul=S0('L1.14.UTANG_LAIN'), imb=S0('L1.9.LIAB_IMBALAN'),
         ppn=S0('L1.13.SALDO_PPN'), pph=S0('L1.13.UTANG_PPH'), prov=S0('L1.12.PROVISI'), dtax=S0('L1.13.PAJAK_TANGGUHAN_SALDO'),
         pin={f: S0('L1.12.PINJAMAN', f=f) for f in FAS}, modal=S0('L1.13.MODAL'), sl=S0('L1.13.SALDO_LABA'),
         oci=S0('L1.13.AKUM_OCI'), ug={k: S0('L1.9.UTANG_GAJI', k=k) for k in K}, ubp={k: S0('L1.9.UTANG_BPJS', k=k) for k in K},
         thr={k: S0('L1.9.UTANG_THR', k=k) for k in K}, bon={k: S0('L1.9.UTANG_BONUS', k=k) for k in K},
         bahan={m: S0('L2.E2.SALDO_BAHAN', m=m) for m in M}, wip={p: S0('L2.E2.SALDO_WIP', p=p) for p in P},
         fg={p: S0('L2.E2.SALDO_JADI', p=p) for p in P}, prepaid=pre0,
         fa_h={a: S0('L1.11.HARGA', a=a) for a in A}, fa_ak={a: S0('L1.11.AKUM', a=a) for a in A},
         adp={a: S0('L1.11.ADP', a=a) for a in A}, rou={l: S0('L1.12.ROU', l=l) for l in L_},
         liab_sewa={l: S0('L1.12.LIAB_SEWA', l=l) for l in L_},
         umpel={c: S0('L1.14.UM_PELANGGAN', c=c) for c in C}, umpem=S0('L1.14.UM_PEMASOK'))
OPEN = {}
OPEN['mka'] = (sum(O['piut'].values()) - sum(O['ckpn'].values()) + sum(O['bahan'].values()) + sum(O['wip'].values())
               + sum(O['fg'].values()) + O['prepaid'] + O['umpem'])
OPEN['mkl'] = (O['ub'] + O['ul'] + sum(O['umpel'].values()) + O['akr'] + sum(O['thr'].values()) + sum(O['ug'].values())
               + sum(O['ubp'].values()) + sum(O['bon'].values()) + O['imb'] + O['pph'] + O['ppn'] + O['prov'])
OPEN['aset'] = (O['kas'] + OPEN['mka'] + sum(O['fa_h'].values()) - sum(O['fa_ak'].values()) + sum(O['adp'].values())
                + sum(O['rou'].values()) + O['dtax'])
OPEN['liab'] = OPEN['mkl'] + sum(O['pin'].values()) + sum(O['liab_sewa'].values())
OPEN['ek'] = O['modal'] + O['sl'] + O['oci']

R = {}
st = dict(kas=O['kas'], piut=dict(O['piut']), ckpn=dict(O['ckpn']), akr=O['akr'], ub=O['ub'], ul=O['ul'], imb=O['imb'],
          ppn=O['ppn'], pph=O['pph'], prov=O['prov'], dtax=O['dtax'], pin=dict(O['pin']), modal=O['modal'], sl=O['sl'],
          oci=O['oci'], ug=dict(O['ug']), ubp=dict(O['ubp']), umpel=dict(O['umpel']), umpem=O['umpem'],
          lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0), mka=OPEN['mka'], mkl=OPEN['mkl'])
for t in T:
    D = DAYS[t]; I = IINF[t]
    neto_c = {c: sum(REV[t][(p, c)]['neto'] for p in P) for c in C}
    afal = {p: PR[t][p]['reject'] * V('L3.PRD21.AFAL_JUAL_PCT', t, p=p) * V('L3.PRD21.NRV_AFAL', t, p=p) for p in P}
    pend = sum(neto_c.values()) + sum(afal.values())
    hpp_p = sum(CO[t][p]['hpp'] for p in P); afk = sum(CO[t][p]['afk'] for p in P); idle = CO[t]['_']['idle']
    hpp = hpp_p + idle + afk
    # beban penjualan
    vol_c = {c: sum(REV[t][(p, c)]['vol'] for p in P) for c in C}
    kirim = sum(vol_c[c] * V('L1.8.KIRIM_UNIT', t, c=c) for c in C)
    komisi = sum(neto_c[c] * V('L1.8.KOMISI_PCT', t, c=c) for c in C)
    promosi = V('L1.8.PROMOSI_DASAR', t) * I
    listing = sum(V('L1.8.LISTING', t, c=c) for c in C)
    jual_khusus = sum(V('L2.E2.BEBAN_JUAL_LAIN', t, c=c) for c in C)
    piut = {c: neto_c[c] * (1 + V('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN) * V('L1.14.DSO', t, c=c) / D for c in C}
    ckpn = {c: piut[c] * V('L1.14.CKPN_PCT', t, c=c) for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = sum(FA[t][a]['peny'] for a in A if FA[t][a]['tuj'] == 'JUAL') + sum(LS[t][l]['peny'] for l in L_ if LS[t][l]['tuj'] == 'JUAL')
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + jual_khusus
    # beban umum
    ga = {g: sum(V(f'L1.10.{g}_DASAR', t, d=d) for d in DEPTS) * I for g in GA_IDS}
    ga_tot = sum(ga.values())
    peny_umum = sum(FA[t][a]['peny'] for a in A if FA[t][a]['tuj'] == 'UMUM') + sum(LS[t][l]['peny'] for l in L_ if LS[t][l]['tuj'] == 'UMUM')
    imbal = V('L1.9.IMBALAN_KERJA', t)
    alok_bersama = V('L1.18.BIAYA_BERSAMA', t) * V('L1.18.PORSI_ENTITAS', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + imbal + PP[t]['amort'] + alok_bersama
    # lain-lain
    laba_lepas = sum(FA[t][a]['laba'] for a in A)
    lain_in = V('L1.15.LAIN_LAIN', t); prov_beban = V('L1.12.PROVISI_BEBAN', t)
    lain = laba_lepas + lain_in - prov_beban
    ebit = pend - hpp - bj - bu + lain
    peny_fa = sum(FA[t][a]['peny'] for a in A); peny_rou = sum(LS[t][l]['peny'] for l in L_)
    peny_tot = peny_fa + peny_rou
    bunga_f = {f: st['pin'][f] * V('L1.12.BUNGA_PCT', t, f=f) / 12 for f in FAS}
    bunga_bank = sum(bunga_f.values()); bunga_sewa = sum(LS[t][l]['bunga'] for l in L_)
    pdpt_bunga = V('L1.15.PDPT_BUNGA', t)
    keu = bunga_bank + bunga_sewa - pdpt_bunga
    lsp = ebit - keu
    # PPh
    st['lsp_ytd'] += lsp; st['kor_ytd'] += V('L1.13.KOREKSI', t)
    pkp = st['lsp_ytd'] + st['kor_ytd'] - V('L1.13.RUGI_FISKAL_AWAL', t)
    pph_ytd = max(F(0), pkp) * TPPH
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    dtax1 = V('L1.13.PAJAK_TANGGUHAN_SALDO', t, default=st['dtax'])
    ptg = st['dtax'] - dtax1
    lb = lsp - pph - ptg
    oci = -V('L1.9.UKUR_ULANG', t)
    # PPN
    ppn_k = sum(neto_c[c] * V('L1.13.PORSI_KENA_PPN', t, c=c) for c in C) * TPPN + sum(afal.values()) * TPPN
    beli_b = sum(BH[t][m]['beli_rp'] for m in M)
    pool_tunai = CO[t]['_']['pool_tunai']; energi = CO[t]['_']['energi']
    dasar_lain = ga_tot + pool_tunai + energi + kirim + promosi + listing + jual_khusus
    capex = sum(FA[t][a]['capex'] for a in A)
    ppn_m = (beli_b + dasar_lain + capex) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph25 = V('L1.13.PPH25', t); pph29 = V('L1.13.BAYAR_PPH29', t)
    pph_akhir = st['pph'] + pph - pph25 - pph29
    # modal kerja
    ub = beli_b * (1 + TPPN * PMASUK) * V('L1.14.DPO_BAHAN', t) / D
    ul = dasar_lain * (1 + TPPN * PMASUK) * V('L1.14.DPO_LAIN', t) / D
    akr = (ga_tot + pool_tunai + energi) * V('L1.12.HARI_AKRUAL', t) / D
    pesangon = V('L1.9.BAYAR_PESANGON', t)
    imb = st['imb'] + imbal - pesangon + V('L1.9.UKUR_ULANG', t)
    prov = st['prov'] + prov_beban - V('L1.12.PROVISI_PAKAI', t)
    umpel = {c: V('L1.14.UM_PELANGGAN', t, c=c) for c in C}; umpem = V('L1.14.UM_PEMASOK', t)
    pers_b = sum(BH[t][m]['ev'] for m in M); pers_w = sum(CO[t][p]['wip1'] for p in P); pers_j = sum(CO[t][p]['fg1'] for p in P)
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    mka = sum(piut.values()) - sum(ckpn.values()) + pers_b + pers_w + pers_j + umpem + PP[t]['akhir']
    mkl = ub + ul + sum(umpel.values()) + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + prov
    # arus kas (K-103)
    op = lb + peny_tot + ptg - laba_lepas - (mka - st['mka']) + (mkl - st['mkl'])
    # catatan: pengukuran kembali menambah liabilitas (ikut di kenaikan MK liab) dan OCI (bukan laba bersih), sehingga
    # penyesuaian nonkasnya = − pengukuran kembali; di masukan ini nol.
    op += -V('L1.9.UKUR_ULANG', t)
    hasil = sum(FA[t][a]['hasil'] for a in A)
    inv = hasil - capex
    cair = sum(V('L1.12.CAIR', t, f=f) for f in KI); angs = sum(V('L1.12.ANGSURAN', t, f=f) for f in KI)
    pokok_sewa = sum(LS[t][l]['pokok'] for l in L_)
    setor_modal = V('L1.13.SETOR_MODAL', t); dividen = V('L1.13.DIVIDEN', t)
    fin0 = cair - angs - pokok_sewa + setor_modal - dividen
    kas_pre = st['kas'] + op + inv + fin0
    kmin = V('L1.12.KAS_MIN', t); plafon = V('L1.12.PLAFON', t, f=RK)
    if kas_pre < kmin: rv = min(kmin - kas_pre, plafon - st['pin'][RK])
    else: rv = -min(kas_pre - kmin, st['pin'][RK])
    fin = fin0 + rv
    kas = kas_pre + rv
    pin = {f: st['pin'][f] + (V('L1.12.CAIR', t, f=f) - V('L1.12.ANGSURAN', t, f=f) if f in KI else rv) for f in FAS}
    # kas metode langsung (pemeriksaan independen)
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['harian'] - (SD[t][k]['ug'] - st['ug'][k]) + SD[t][k]['bpjs']
                  - (SD[t][k]['ub'] - st['ubp'][k]) + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    masuk = (sum(neto_c[c] * (1 + V('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN) for c in C) - (sum(piut.values()) - sum(st['piut'].values()))
             + sum(afal.values()) * (1 + TPPN) + hasil + pdpt_bunga + lain_in + cair + max(F(0), rv) + setor_modal
             + (sum(umpel.values()) - sum(st['umpel'].values())))
    keluar = (beli_b * (1 + TPPN * PMASUK) - (ub - st['ub']) + dasar_lain * (1 + TPPN * PMASUK) - (ul - st['ul']) - (akr - st['akr'])
              + komisi + alok_bersama + sdm_kas + pesangon + PP[t]['bayar'] + capex * (1 + TPPN * PMASUK)
              + sum(LS[t][l]['bayar'] for l in L_) + bunga_bank + angs + setor + pph25 + pph29 + dividen + max(F(0), -rv)
              + (umpem - st['umpem']) + V('L1.12.PROVISI_PAKAI', t))
    kas_langsung = st['kas'] + masuk - keluar
    # neraca
    fa_h = sum(FA[t][a]['h'] for a in A); fa_ak = sum(FA[t][a]['ak'] for a in A); adp = sum(FA[t][a]['adp'] for a in A)
    rou = sum(LS[t][l]['rou'] for l in L_); liab_sewa = sum(LS[t][l]['liab'] for l in L_)
    sl = st['sl'] + lb - dividen
    akum_oci = st['oci'] + oci
    aset = kas + mka + (fa_h - fa_ak) + adp + rou + dtax1
    liab = mkl + sum(pin.values()) + liab_sewa
    modal = st['modal'] + setor_modal
    ek = modal + sl + akum_oci
    R[t] = dict(neto_c=neto_c, afal=afal, pend=pend, hpp_p=hpp_p, idle=idle, afk=afk, hpp=hpp, vol_c=vol_c, kirim=kirim,
                komisi=komisi, promosi=promosi, listing=listing, jual_khusus=jual_khusus, piut=piut, ckpn=ckpn, bck=bck,
                peny_jual=peny_jual, bj=bj, ga=ga, ga_tot=ga_tot, peny_umum=peny_umum, imbal=imbal, bu=bu,
                laba_lepas=laba_lepas, lain_in=lain_in, prov_beban=prov_beban, lain=lain, ebit=ebit, peny_fa=peny_fa,
                peny_rou=peny_rou, peny_tot=peny_tot, ebitda=ebit + peny_tot, bunga_f=bunga_f, bunga_bank=bunga_bank,
                bunga_sewa=bunga_sewa, pdpt_bunga=pdpt_bunga, keu=keu, lsp=lsp, pkp=pkp, pph_ytd=pph_ytd, pph=pph, ptg=ptg,
                dtax=dtax1, lb=lb, oci=oci, ppn_k=ppn_k, beli_b=beli_b, pool_tunai=pool_tunai, energi=energi,
                dasar_lain=dasar_lain, capex=capex, ppn_m=ppn_m, setor=setor, ppn_awal=st['ppn'], ppn_akhir=ppn_akhir,
                pph_awal=st['pph'], pph25=pph25, pph29=pph29, pph_akhir=pph_akhir, ub=ub, ul=ul, akr=akr, imb=imb,
                pesangon=pesangon, prov=prov, pers_b=pers_b, pers_w=pers_w, pers_j=pers_j, thr=thr, bon=bon, ug=ug, ubp=ubp,
                mka=mka, mkl=mkl, mka0=st['mka'], mkl0=st['mkl'], op=op, hasil=hasil, inv=inv, cair=cair, angs=angs,
                pokok_sewa=pokok_sewa, dividen=dividen, fin0=fin0, kas_pre=kas_pre, kmin=kmin, rv=rv, fin=fin,
                kas0=st['kas'], kas=kas, kas_langsung=kas_langsung, fa_h=fa_h, fa_ak=fa_ak, adp=adp, pin=pin, pin0=dict(st['pin']),
                sl=sl, sl0=st['sl'], akum_oci=akum_oci, modal=modal, aset=aset, liab=liab, ek=ek, rou=rou,
                liab_sewa=liab_sewa, prepaid=PP[t]['akhir'], sdm_kas=sdm_kas, umpem=umpem, umpel=umpel)
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, prov=prov,
              dtax=dtax1, pin=pin, modal=modal, sl=sl, oci=akum_oci, ug={k: SD[t][k]['ug'] for k in K},
              ubp={k: SD[t][k]['ub'] for k in K}, umpel=umpel, umpem=umpem, mka=mka, mkl=mkl)

# ------------------------------------------------------------------ pemeriksaan
CHECK = []
for t in T:
    x = R[t]
    CHECK.append(dict(t=t, neraca=x['aset'] - x['liab'] - x['ek'], kas_langsung=x['kas'] - x['kas_langsung'],
                      kas_tutup=x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas'],
                      upah_habis=sum(CO[t][p]['upah']['tot'] for p in P) - CO[t]['_']['Ltot'],
                      pool_habis=sum(CO[t][p]['ovh'] for p in P) + CO[t]['_']['idle']
                      - sum(CO[t]['_']['pool'].values()) - CO[t]['_']['gerak_tot']))
OPEN_CHECK = dict(neraca=OPEN['aset'] - OPEN['liab'] - OPEN['ek'], tb=sum(TB0.values()))

if __name__ == '__main__':
    print('pembuka:', {k: float(v) for k, v in OPEN_CHECK.items()})
    for c_ in CHECK: print({k: (v if k == 't' else float(v)) for k, v in c_.items()})
