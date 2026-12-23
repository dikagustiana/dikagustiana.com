# Hitung tangan KUNCI PRD-23 (penyusun kunci), langsung dari KEBIJAKAN.md PRD-23 dan masukan/ yang sudah ditetapkan.
# Tidak membaca registry, mesin, paket, tertutup, atau keluaran mesin. Presisi penuh (Fraction); pembulatan hanya saat menulis.
import csv, math
from fractions import Fraction as F

OUT = '/home/claude/backtest/PRD-23'
MAS = OUT + '/masukan'

# ------------------------------------------------------------------ baca masukan
def rcsv(p):
    with open(p, encoding='utf-8') as f:
        return list(csv.DictReader(f))

PER = rcsv(MAS + '/periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}

ANG = rcsv(MAS + '/anggota.csv')
def mem(d): return [r['anggota'] for r in ANG if r['dimensi'] == d]
def attr(d, name):
    for r in ANG:
        if r['dimensi'] == d and r['anggota'] == name:
            return dict(kv.split('=', 1) for kv in r['atribut'].split(';') if kv)
    return {}
P, C, S, M, J, G = mem('p'), mem('c'), mem('s'), mem('m'), mem('j'), mem('g')
K, A, FAS = mem('k'), mem('a'), mem('f')
SEWA = mem('l')[0]; DEPT = mem('d')[0]

def key(idx):
    if not idx: return frozenset()
    return frozenset(tuple(x.split('=', 1)) for x in idx.split('|'))

ISI = {}   # (id, key) -> {periode or '*': nilai str}
for r in rcsv(MAS + '/isian.csv'):
    ISI.setdefault((r['id'], key(r['indeks'])), {})[r['periode']] = r['nilai']

def raw(id_, t=None, **ix):
    d = ISI.get((id_, frozenset(ix.items())))
    if not d: return None
    if t is not None and t in d: return d[t]
    return d.get('*')
def v(id_, t=None, **ix):
    x = raw(id_, t, **ix)
    if x is None or x == '': return F(0)
    return F(x)
def txt(id_, t=None, **ix):
    x = raw(id_, t, **ix)
    return x or ''

SA = {}
for r in rcsv(MAS + '/saldo_awal.csv'):
    SA[(r['id'], key(r['indeks']))] = F(r['nilai'])
def sa(id_, **ix): return SA.get((id_, frozenset(ix.items())), F(0))
TB0 = {r['akun']: F(r['nilai']) for r in rcsv(MAS + '/tb_awal.csv')}

def nxt(i): return T[i + 1] if i + 1 < len(T) else T[i]   # K-03
def mi(ym):
    y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())
def div(a, b): return F(0) if b == 0 else F(a) / F(b)

# ------------------------------------------------------------------ K-05, K-07, K-08
HK = {t: DAYS[t] - v('L1.1.HARI_LIBUR', t) for t in T}
IINF, IUPAH = {}, {}
a_, b_ = F(1), F(1)
for t in T:
    a_ *= 1 + v('L1.1.INFLASI', t); b_ *= 1 + v('L1.1.NAIK_UPAH', t)
    IINF[t], IUPAH[t] = a_, b_
SK = {t: dict(vol=v('L1.17.SKEN_VOL', t), harga=v('L1.17.SKEN_HARGA', t), bahan=v('L1.17.SKEN_BAHAN', t),
              energi=v('L1.17.SKEN_ENERGI', t), upah=v('L1.17.SKEN_UPAH', t)) for t in T}

# ------------------------------------------------------------------ B. penjualan (K-10..K-16)
VOL = {t: {(p, c): v('L2.E2.VOL_JUAL', t, p=p, c=c) * (1 + SK[t]['vol']) for p in P for c in C} for t in T}
JUAL = {t: {p: sum(VOL[t][(p, c)] for c in C) for p in P} for t in T}
HARGA = {}
for t in T:
    acuan = v('L3.PRD23.HARGA_ACUAN_TEMBAGA', t)
    HARGA[t] = {p: (v('L3.PRD23.HARGA_KONVERSI', t, p=p) + v('L3.PRD23.KG_TEMBAGA_M', t, p=p) * acuan) * (1 + SK[t]['harga']) for p in P}
REV = {}
for t in T:
    REV[t] = {}
    for p in P:
        for c in C:
            kot = VOL[t][(p, c)] * HARGA[t][p]
            pot = kot * v('L3.PRD23.DISKON_KANAL', t, c=c)
            kl = kot * v('L2.E2.KLAIM_PCT', t, p=p, c=c)
            ret = v('L3.PRD23.RETUR_KANAL', t, p=p, c=c) * (kot - pot)
            REV[t][(p, c)] = dict(kot=kot, pot=pot, kl=kl, ret=ret, neto=kot - pot - kl - ret)

# ------------------------------------------------------------------ C. kapasitas, rute, rencana (K-20..K-23)
LEWAT = {(p, s): txt('L2.E2.TIDAK_LEWAT', None, p=p, s=s).upper() != 'YA' for p in P for s in S}
GRUP = {s: (txt('L3.PRD23.GRUP_STASIUN', None, s=s) or attr('s', s).get('L3.PRD23.GRUP_STASIUN', '')) for s in S}
BASIS_UPAH = {s: (txt('L3.PRD23.BASIS_UPAH_L3', None, s=s) or attr('s', s).get('L3.PRD23.BASIS_UPAH_L3', '')) for s in S}

PR = {t: {} for t in T}
for p in P:
    awal = sa('L2.E2.STOK_JADI_UNIT', p=p)
    for i, t in enumerate(T):
        target = JUAL[nxt(i)][p] * v('L3.PRD23.HARI_FG', t, p=p) / DAYS[t]
        hapus = awal * v('L2.E2.PENGHAPUSAN_PCT', t, p=p)
        prod = max(F(0), JUAL[t][p] + target + hapus - awal)
        akhir = awal + prod - JUAL[t][p] - hapus
        # K-21a
        rej = {s: (v('L3.PRD23.REJECT_STASIUN', t, p=p, s=s) if LEWAT[(p, s)] else F(0)) for s in S}
        fh = {}
        for j, s in enumerate(S):
            f_ = F(1)
            for s2 in S[j:]:
                if LEWAT[(p, s2)]: f_ *= 1 - rej[s2]
            fh[s] = f_
        uin = {s: (prod / fh[s] if LEWAT[(p, s)] else F(0)) for s in S}
        uout = {s: uin[s] * (1 - rej[s]) for s in S}
        inp = prod / fh[S[0]]
        PR[t][p] = dict(awal=awal, jual=JUAL[t][p], target=target, hapus=hapus, prod=prod, akhir=akhir,
                        rej=rej, fh=fh, uin=uin, uout=uout, inp=inp, reject=inp - prod)
        awal = akhir

CAP = {}
for t in T:
    hk = HK[t]
    gross, henti, avail, satu = {}, {}, {}, {}
    for s in S:
        lini, shift, jam = v('L3.PRD23.LINI_L3', t, s=s), v('L3.PRD23.SHIFT_L3', t, s=s), v('L3.PRD23.JAM_SHIFT_L3', t, s=s)
        gross[s] = hk * shift * jam * lini
        setup = div(v('L3.PRD23.SETUP_JAM', t, s=s) * v('L3.PRD23.SETUP_KALI', t, s=s), gross[s])
        henti[s] = v('L3.PRD23.HENTI_LAIN_PCT', t, s=s) + setup
        avail[s] = gross[s] * (1 - henti[s])
        satu[s] = hk * jam * lini * (1 - henti[s])
    jm_ps = {(p, s): PR[t][p]['uin'][s] * v('L3.PRD23.JAM_MESIN_STD', t, p=p, s=s) for p in P for s in S}
    def jo_unit(p, s):
        if GRUP[s] == 'PANEL':
            return v('L3.PRD23.JAM_TEKNISI', t, p=p) + v('L3.PRD23.JAM_PERBAIKAN', t, p=p)
        return v('L3.PRD23.JAM_ORANG_LAIN', t, p=p, s=s)
    jo_ps = {(p, s): PR[t][p]['uin'][s] * jo_unit(p, s) for p in P for s in S}
    jm_s = {s: sum(jm_ps[(p, s)] for p in P) for s in S}
    jo_s = {s: sum(jo_ps[(p, s)] for p in P) for s in S}
    jm_p = {p: sum(jm_ps[(p, s)] for s in S) for p in P}
    jo_p = {p: sum(jo_ps[(p, s)] for s in S) for p in P}
    util = {s: div(jm_s[s], avail[s]) for s in S}
    umax = max(util.values())
    fs = min(F(1), umax / v('L3.PRD23.UTIL_NORMAL', t))
    # K-22a
    cad = {s: v('L2.E2.SHIFT_CADANGAN', t, s=s) for s in S}
    kurang = {s: max(F(0), jm_s[s] - avail[s]) for s in S}
    buka = {}
    for s in S:
        if cad[s] == 0 or satu[s] == 0: buka[s] = 0
        else: buka[s] = min(int(cad[s]), math.ceil(kurang[s] / satu[s]))
    bshift = {s: buka[s] * v('L2.E2.BIAYA_SHIFT_DASAR', t, s=s) * IUPAH[t] * (1 + SK[t]['upah']) for s in S}
    hc = {s: v('L3.PRD23.ORANG_LINI', t, s=s) * v('L3.PRD23.LINI_L3', t, s=s) * (v('L3.PRD23.SHIFT_L3', t, s=s) + buka[s]) for s in S}
    CAP[t] = dict(hk=hk, gross=gross, henti=henti, avail=avail, satu=satu, jm_ps=jm_ps, jo_ps=jo_ps, jm_s=jm_s, jo_s=jo_s,
                  jm_p=jm_p, jo_p=jo_p, util=util, umax=umax, fs=fs, kurang=kurang, buka=buka, bshift=bshift, hc=hc)

# ------------------------------------------------------------------ D. bahan (K-24..K-27)
def resep(t, p, m):
    if m == 'rod tembaga': return v('L3.PRD23.KG_TEMBAGA_M', t, p=p)
    if m == 'compound insulasi dan selubung': return v('L3.PRD23.KG_COMPOUND_M', t, p=p)
    if m == 'komponen panel': return v('L3.PRD23.QTY_KOMPONEN', t, p=p) + v('L3.PRD23.KOMPONEN_TAMBAHAN', t, p=p)
    if m == 'pelat baja': return v('L3.PRD23.PELAT_UNIT', t, p=p)
    if m == 'cat': return v('L3.PRD23.CAT_UNIT', t, p=p)
    if m == 'komponen lampu': return v('L3.PRD23.KOMPONEN_LAMPU', t, p=p)
    if m == 'kemasan dan drum': return div(1, v('L3.PRD23.PANJANG_DRUM', t, p=p))
    return F(0)
BASIS_PAKAI = {m: (txt('L2.E2.BASIS_PAKAI', None, m=m) or 'MASUK').upper() for m in M}
TITIK = {s: txt('L2.E2.STASIUN_PROSES', None, s=s).upper() == 'YA' for s in S}
USE_STD, USE = {}, {}
for t in T:
    USE_STD[t], USE[t] = {}, {}
    for p in P:
        r = PR[t][p]
        for m in M:
            rs = resep(t, p, m); b = BASIS_PAKAI[m]
            if b == 'PROSES': q = sum(r['uout'][s] for s in S if TITIK[s]) * rs
            elif b == 'BAGUS': q = r['prod'] * rs
            else: q = r['inp'] * (1 - v('L3.PRD23.REWORK_L3', t, p=p)) * rs
            USE_STD[t][(p, m)] = q
            USE[t][(p, m)] = q * (1 + v('L3.PRD23.SELISIH_PAKAI_STD', t, m=m))
HB = {}
for t in T:
    HB[t] = {}
    for m in M:
        susut = v('L3.PRD23.SUSUT_TERIMA', t, m=m)
        landed = F(0) if susut == 1 else (v('L3.PRD23.HARGA_PO', t, m=m) * (1 - v('L3.PRD23.POTONGAN_LOT', t, m=m)) + v('L3.PRD23.ONGKOS_ANGKUT', t, m=m)) / (1 - susut)
        HB[t][m] = (landed + v('L2.E2.HARGA_USD', t, m=m) * v('L1.1.KURS', t)) * (1 + SK[t]['bahan'])
BH = {t: {} for t in T}
for m in M:
    sq, sv = sa('L2.E2.STOK_UNIT', m=m), sa('L2.E2.SALDO_BAHAN', m=m)
    for i, t in enumerate(T):
        use = sum(USE[t][(p, m)] for p in P)
        use_n = sum(USE[nxt(i)][(p, m)] for p in P)
        target = use_n * v('L3.PRD23.HARI_STOK', t, m=m) / DAYS[t]
        beli = max(F(0), use + target - sq)
        h = HB[t][m]; beli_rp = beli * h
        avg = div(sv + beli_rp, sq + beli)
        use_rp = use * avg
        BH[t][m] = dict(sq=sq, sv=sv, use=use, use_n=use_n, target=target, beli=beli, h=h, beli_rp=beli_rp, avg=avg,
                        use_rp=use_rp, eq=sq + beli - use, ev=sv + beli_rp - use_rp)
        sq, sv = sq + beli - use, sv + beli_rp - use_rp

# ------------------------------------------------------------------ I/J. aset tetap, sewa, prepaid (K-60..K-65)
FA = {t: {} for t in T}
for a in A:
    tuj = txt('L1.11.TUJUAN', None, a=a) or attr('a', a).get('L1.11.TUJUAN')
    umur = v('L1.11.UMUR', None, a=a); sisa = v('L1.11.NILAI_SISA', None, a=a); tgl = txt('L1.11.TGL', None, a=a)
    siap = txt('L1.11.BULAN_SIAP', None, a=a); lepas = txt('L1.11.BULAN_LEPAS', None, a=a)
    harga, akum, adp = sa('L1.11.HARGA', a=a), sa('L1.11.AKUM', a=a), sa('L1.11.ADP', a=a)
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=v('L1.11.CAPEX', t, a=a), peny=F(0), lepas_h=F(0),
                 lepas_ak=F(0), hasil=v('L1.11.HASIL_JUAL', t, a=a), laba=F(0), pindah=F(0))
        adp += d['capex']
        if siap == t:
            d['pindah'] = adp; harga += adp; adp = F(0)
        if lepas == t:
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum)
            harga, akum = F(0), F(0)
        else:
            start = tgl if tgl else siap
            if harga > 0 and start and umur > 0 and mi(start) <= mi(t) < mi(start) + int(umur):
                d['peny'] = (harga - sisa) / umur
                akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=tuj)
        FA[t][a] = d

LS = {}
s_tuj = txt('L1.12.TUJUAN_SEWA', None, l=SEWA) or attr('l', SEWA).get('L1.12.TUJUAN_SEWA')
s_mulai = txt('L1.12.MULAI_SEWA', None, l=SEWA); s_masa = int(v('L1.12.MASA_SEWA', None, l=SEWA))
s_r = v('L1.12.DISKONTO', None, l=SEWA) / 12
s_bayar = v('L1.12.BAYAR_SEWA', s_mulai, l=SEWA)
PV = s_bayar * (1 - (1 + s_r) ** (-s_masa)) / s_r * (1 + s_r) if s_r else s_bayar * s_masa
liab, rou = sa('L1.12.LIAB_SEWA', l=SEWA), sa('L1.12.ROU', l=SEWA)
for t in T:
    d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0))
    if mi(s_mulai) <= mi(t) < mi(s_mulai) + s_masa:
        if t == s_mulai:
            d['tambah'] = PV; liab += PV; rou += PV
        else:
            d['bunga'] = liab * s_r; liab += d['bunga']
        d['bayar'] = v('L1.12.BAYAR_SEWA', t, l=SEWA); liab -= d['bayar']
        d['peny'] = PV / s_masa; rou -= d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'], tuj=s_tuj)
    LS[t] = d

PP = {}
pre0 = sa('L1.12.PREPAID_SALDO'); pre = pre0
masa_awal = v('L1.12.SISA_MASA_AWAL') or v('L1.12.MASA_MANFAAT', T[0])
sisa_awal = pre0
for i, t in enumerate(T):
    cic0 = min(sisa_awal, div(pre0, masa_awal)); sisa_awal -= cic0
    amort = cic0
    for tb in T[:i + 1]:
        byr = v('L1.12.PREPAID_BAYAR', tb) if raw('L1.12.PREPAID_BAYAR', tb) and tb in ISI.get(('L1.12.PREPAID_BAYAR', frozenset()), {}) else F(0)
        mm = v('L1.12.MASA_MANFAAT', tb)
        if byr and mm and mi(tb) <= mi(t) < mi(tb) + int(mm):
            amort += byr / mm
    bayar = v('L1.12.PREPAID_BAYAR', t) if t in ISI.get(('L1.12.PREPAID_BAYAR', frozenset()), {}) else F(0)
    PP[t] = dict(awal=pre, bayar=bayar, amort=amort, cic0=cic0, akhir=pre + bayar - amort)
    pre = PP[t]['akhir']

# ------------------------------------------------------------------ E. upah variabel engine (K-33 bagian 1) dan SDM (K-50..K-58)
UV = {}
for t in T:
    fk = IUPAH[t] * (1 + SK[t]['upah'])
    tj = v('L1.9.TARIF_JAM_HARIAN', t)
    up = {}
    for p in P:
        x = F(0)
        for s in S:
            if BASIS_UPAH[s] == 'JAM': x += CAP[t]['jo_ps'][(p, s)] * tj
            elif BASIS_UPAH[s] == 'BORONG':
                tarif = v('L2.E2.TARIF_BORONG_PRODUK', t, p=p, s=s) or v('L3.PRD23.TARIF_BORONG_L3', t, s=s)
                x += PR[t][p]['uout'][s] * tarif
        up[p] = x * fk
    UV[t] = dict(p=up, tot=sum(up.values()), shift=sum(CAP[t]['bshift'].values()))

SD = {t: {} for t in T}
thr_b = {k: sa('L1.9.UTANG_THR', k=k) for k in K}; bon_b = {k: sa('L1.9.UTANG_BONUS', k=k) for k in K}
for t in T:
    nmon = int(t[-2:])
    bthr, bbon = int(v('L1.9.BULAN_THR', t)), int(v('L1.9.BULAN_BONUS', t))
    for k in K:
        hc = v('L1.9.HC_DASAR', t, k=k) + v('L1.9.HC_KHUSUS', t, k=k)
        dasar = (v('L1.9.GAJI_POKOK', t, k=k) + v('L1.9.TUNJANGAN', t, k=k)) * IUPAH[t] * (1 + SK[t]['upah'])
        gaji = hc * dasar * (1 + v('L1.9.LEMBUR_PCT', t, k=k))
        harian = UV[t]['tot'] + UV[t]['shift'] if k == 'LANGSUNG' else F(0)
        thr = hc * dasar * v('L1.9.FAKTOR_THR', t, k=k) / 12
        bon = hc * dasar * v('L1.9.FAKTOR_BONUS', t, k=k) / 12
        def cap_(bid): b = v(bid, t); return dasar if b == 0 else min(dasar, b)
        kes = hc * cap_('L1.9.BATAS_KES') * v('L1.9.TARIF_KES', t)
        jht = hc * cap_('L1.9.BATAS_JHT') * v('L1.9.TARIF_JHT', t)
        jkk = hc * cap_('L1.9.BATAS_JKK') * v('L1.9.TARIF_JKK', t)
        jkm = hc * cap_('L1.9.BATAS_JKM') * v('L1.9.TARIF_JKM', t)
        jp = hc * cap_('L1.9.BATAS_JP') * v('L1.9.TARIF_JP', t)
        bpjs = kes + jht + jkk + jkm + jp
        thr_aw = thr_b[k]; thr_bayar = thr_aw + thr if nmon == bthr else F(0); thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]; bon_bayar = bon_aw + bon if nmon == bbon else F(0); bon_b[k] = bon_aw + bon - bon_bayar
        tot = gaji + harian + thr + bon + bpjs
        ug = (gaji + harian) * v('L1.9.HARI_BAYAR_GAJI', t) / DAYS[t]
        ub = bpjs * v('L1.9.HARI_BAYAR_BPJS', t) / DAYS[t]
        SD[t][k] = dict(hc=hc, dasar=dasar, gaji=gaji, harian=harian, thr=thr, bon=bon, kes=kes, jht=jht, jkk=jkk, jkm=jkm,
                        jp=jp, bpjs=bpjs, tot=tot, ug=ug, ub=ub, thr_aw=thr_aw, thr_bayar=thr_bayar, thr_ak=thr_b[k],
                        bon_aw=bon_aw, bon_bayar=bon_bayar, bon_ak=bon_b[k])

# ------------------------------------------------------------------ E. energi, pool, upah langsung, biaya produk (K-28..K-37)
POOL_ID = {'listrik pabrik': 'L2.E2.POOL_LISTRIK_DASAR', 'air dan utilitas': 'L2.E2.POOL_AIR_DASAR',
           'pemeliharaan mesin': 'L2.E2.POOL_PEML_MESIN_DASAR', 'pemeliharaan bangunan': 'L2.E2.POOL_PEML_BANG_DASAR',
           'rumah tangga pabrik': 'L2.E2.POOL_RT_PABRIK_DASAR', 'mutu dan sanitasi': 'L2.E2.POOL_MUTU_DASAR',
           'asuransi pabrik': 'L2.E2.POOL_ASURANSI_PABRIK_DASAR'}
TARIF_ID = {'listrik pabrik': 'L2.E2.POOL_LISTRIK_TARIF', 'air dan utilitas': 'L2.E2.POOL_AIR_TARIF',
            'pemeliharaan mesin': 'L2.E2.POOL_PEML_MESIN_TARIF'}
G_TUNAI = list(POOL_ID)  # pool 4..10
CO = {t: {} for t in T}
wip_b = {p: sa('L2.E2.SALDO_WIP', p=p) for p in P}
fgv_b = {p: sa('L2.E2.SALDO_JADI', p=p) for p in P}
for t in T:
    I = IINF[t]; cap = CAP[t]; porsi = v('L2.E2.PORSI_BERSAMA', t)
    en = {}
    for p in P:
        tot = F(0); rinci = {}
        for s in S:
            for j in J:
                x = PR[t][p]['uout'][s] * v('L3.PRD23.ENERGI_STD', t, p=p, s=s, j=j) * v('L3.PRD23.HARGA_ENERGI_L3', t, j=j) * I * (1 + SK[t]['energi'])
                if x: rinci[(s, j)] = x
                tot += x
        en[p] = dict(tot=tot, rinci=rinci)
    peny_pabrik = (sum(FA[t][a]['peny'] for a in A if FA[t][a]['tuj'] == 'PABRIK') + (LS[t]['peny'] if s_tuj == 'PABRIK' else 0)) * porsi
    pool = {'SDM tidak langsung': SD[t]['TIDAK_LANGSUNG']['tot'] * porsi, 'staf pabrik': SD[t]['STAF_PABRIK']['tot'] * porsi,
            'penyusutan pabrik': peny_pabrik}
    for g in G_TUNAI:
        pool[g] = v(POOL_ID[g], t) * I * ((1 + SK[t]['energi']) if g == 'listrik pabrik' else 1)
    jm_tot = sum(cap['jm_p'].values())
    gerak = {g: v(TARIF_ID[g], t) * jm_tot * I * ((1 + SK[t]['energi']) if g == 'listrik pabrik' else 1) for g in TARIF_ID}
    basis = {}
    for g in G:
        if g in ('SDM tidak langsung', 'staf pabrik', 'rumah tangga pabrik'): basis[g] = cap['jo_p']
        elif g == 'pemeliharaan bangunan': basis[g] = {p: v('L2.E2.LUAS_PRODUK', t, p=p) for p in P}
        elif g == 'mutu dan sanitasi': basis[g] = {p: PR[t][p]['prod'] for p in P}
        else: basis[g] = cap['jm_p']
    var = {g: pool[g] * v('L3.PRD23.POOL_VAR_L3', t, g=g) for g in G}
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
    ogerak = {p: div(sum(gerak.values()) * cap['jm_p'][p], jm_tot) for p in P}
    # upah langsung (K-33)
    Ltot = SD[t]['LANGSUNG']['tot'] * porsi
    shift_p = {p: sum(div(cap['bshift'][s] * cap['jm_ps'][(p, s)], cap['jm_s'][s]) for s in S) for p in P}
    sisa_L = Ltot - (UV[t]['tot'] + UV[t]['shift'])
    jo_tot = sum(cap['jo_p'].values())
    upah = {}
    for p in P:
        b1 = UV[t]['p'][p]; b2 = shift_p[p]; b3 = sisa_L * cap['jo_p'][p] / jo_tot
        upah[p] = dict(b1=b1, b2=b2, b3=b3, tot=b1 + b2 + b3)
    for p in P:
        bahan = sum(USE[t][(p, m)] * BH[t][m]['avg'] for m in M)
        ovh = sum(alok[p].values()) + ogerak[p]
        biaya = bahan + upah[p]['tot'] + en[p]['tot'] + ovh
        wip1 = biaya * v('L3.PRD23.HARI_BDP', t, p=p) / DAYS[t]
        sel = biaya + wip_b[p] - wip1
        r = PR[t][p]
        cpp = div(fgv_b[p] + sel, r['awal'] + r['prod'])
        hpp = r['jual'] * cpp; afk = r['hapus'] * cpp
        fg1 = fgv_b[p] + sel - hpp - afk
        CO[t][p] = dict(bahan=bahan, upah=upah[p], en=en[p], ovh=ovh, alok=alok[p], ogerak=ogerak[p], biaya=biaya,
                        wip0=wip_b[p], wip1=wip1, sel=sel, fg0=fgv_b[p], cpp=cpp, hpp=hpp, afk=afk, fg1=fg1)
        wip_b[p] = wip1; fgv_b[p] = fg1
    pool_tunai = sum(pool[g] for g in G_TUNAI) + sum(gerak.values())
    energi = sum(en[p]['tot'] for p in P)
    CO[t]['_'] = dict(pool=pool, gerak=gerak, var=var, tet=tet, serap=serap, idle=idle, basis=basis, jm_tot=jm_tot,
                      Ltot=Ltot, sisa_L=sisa_L, jo_tot=jo_tot, shift_p=shift_p, peny_pabrik=peny_pabrik,
                      pool_tunai=pool_tunai, energi=energi, ovh_tunai=pool_tunai + energi)

# ------------------------------------------------------------------ lapis umum: laporan, pajak, kas
TPPN = v('L1.13.TARIF_PPN'); PMASUK = v('L1.13.PORSI_PPN_MASUKAN'); TPPH = v('L1.13.TARIF_PPH')
GA_ID = ['L1.10.SEWA_KANTOR_DASAR', 'L1.10.UTIL_KANTOR_DASAR', 'L1.10.KOMUNIKASI_DASAR', 'L1.10.ATK_DASAR',
         'L1.10.PERJALANAN_DASAR', 'L1.10.PROFESIONAL_DASAR', 'L1.10.IZIN_DASAR', 'L1.10.ASURANSI_DASAR', 'L1.10.TI_DASAR',
         'L1.10.PEML_KANTOR_DASAR', 'L1.10.REPRESENTASI_DASAR', 'L1.10.SUMBANGAN_DASAR', 'L1.10.BANK_DASAR', 'L1.10.LAIN_UMUM_DASAR']
GA_AKUN = ['GA_SEWA_KANTOR', 'GA_UTIL_KANTOR', 'GA_KOMUNIKASI', 'GA_ATK', 'GA_PERJALANAN', 'GA_PROFESIONAL', 'GA_IZIN',
           'GA_ASURANSI', 'GA_TI', 'GA_PEML_KANTOR', 'GA_REPRESENTASI', 'GA_SUMBANGAN', 'GA_BANK', 'GA_LAIN_UMUM']

O = dict(kas=sa('L1.15.KAS'), piut={c: sa('L1.14.PIUTANG', c=c) for c in C}, ckpn={c: sa('L1.14.CKPN_SALDO', c=c) for c in C},
         akr=sa('L1.12.AKRUAL'), ub=sa('L1.14.UTANG_BAHAN'), ul=sa('L1.14.UTANG_LAIN'), imb=sa('L1.9.LIAB_IMBALAN'),
         ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'), dt=sa('L1.13.PAJAK_TANGGUHAN_SALDO'), prov=sa('L1.12.PROVISI'),
         pinj={f: sa('L1.12.PINJAMAN', f=f) for f in FAS}, modal=sa('L1.13.MODAL'), sl=sa('L1.13.SALDO_LABA'),
         oci=sa('L1.13.AKUM_OCI'), prepaid=pre0, ump=sa('L1.14.UM_PEMASOK'), umc={c: sa('L1.14.UM_PELANGGAN', c=c) for c in C},
         gaji={k: sa('L1.9.UTANG_GAJI', k=k) for k in K}, bpjs={k: sa('L1.9.UTANG_BPJS', k=k) for k in K},
         thr={k: sa('L1.9.UTANG_THR', k=k) for k in K}, bonus={k: sa('L1.9.UTANG_BONUS', k=k) for k in K})
O['bahan'] = sum(sa('L2.E2.SALDO_BAHAN', m=m) for m in M)
O['wip'] = sum(sa('L2.E2.SALDO_WIP', p=p) for p in P)
O['fg'] = sum(sa('L2.E2.SALDO_JADI', p=p) for p in P)
O['fa'] = sum(sa('L1.11.HARGA', a=a) - sa('L1.11.AKUM', a=a) + sa('L1.11.ADP', a=a) for a in A)
O['mka'] = (sum(O['piut'].values()) - sum(O['ckpn'].values()) + O['bahan'] + O['wip'] + O['fg'] + O['ump'] + O['prepaid'])
O['mkl'] = (O['ub'] + O['ul'] + sum(O['umc'].values()) + O['akr'] + sum(O['thr'].values()) + sum(O['gaji'].values()) +
            sum(O['bpjs'].values()) + sum(O['bonus'].values()) + O['imb'] + O['pph'] + O['ppn'] + O['prov'])
O['aset'] = O['kas'] + O['mka'] + O['fa'] + sa('L1.12.ROU', l=SEWA) + O['dt']
O['liab'] = O['mkl'] + sum(O['pinj'].values()) + sa('L1.12.LIAB_SEWA', l=SEWA)
O['ek'] = O['modal'] + O['sl'] + O['oci']

KI = [f for f in FAS if (txt('L1.12.JENIS', None, f=f) or attr('f', f).get('L1.12.JENIS')) == 'BERJANGKA']
RK = [f for f in FAS if (txt('L1.12.JENIS', None, f=f) or attr('f', f).get('L1.12.JENIS')) == 'REVOLVER']
rkf = RK[0]

R = {}
st = dict(kas=O['kas'], piut=dict(O['piut']), ckpn=dict(O['ckpn']), akr=O['akr'], ub=O['ub'], ul=O['ul'], imb=O['imb'],
          ppn=O['ppn'], pph=O['pph'], dt=O['dt'], prov=O['prov'], pinj=dict(O['pinj']), modal=O['modal'], sl=O['sl'], oci=O['oci'],
          ug=dict(O['gaji']), ubp=dict(O['bpjs']), lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0))
prev = dict(mka=O['mka'], mkl=O['mkl'])
for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]
    rev = REV[t]
    neto_c = {c: sum(rev[(p, c)]['neto'] for p in P) for c in C}
    kot_tot = sum(r_['kot'] for r_ in rev.values()); pot_tot = sum(r_['pot'] for r_ in rev.values())
    kl_tot = sum(r_['kl'] for r_ in rev.values()); ret_tot = sum(r_['ret'] for r_ in rev.values())
    kw = {p: PR[t][p]['reject'] * v('L3.PRD23.AFAL_JUAL_PCT', t, p=p) * v('L3.PRD23.NRV_AFAL', t, p=p) for p in P}
    pend = sum(neto_c.values()) + sum(kw.values())
    hpp_p = sum(CO[t][p]['hpp'] for p in P); afk = sum(CO[t][p]['afk'] for p in P); idle = CO[t]['_']['idle']
    hpp = hpp_p + idle + afk
    vol_c = {c: sum(VOL[t][(p, c)] for p in P) for c in C}
    kirim = sum(vol_c[c] * v('L1.8.KIRIM_UNIT', t, c=c) for c in C)
    komisi = sum(neto_c[c] * v('L1.8.KOMISI_PCT', t, c=c) for c in C)
    promosi = v('L1.8.PROMOSI_DASAR', t) * I
    listing = sum(v('L1.8.LISTING', t, c=c) for c in C)
    jual_khusus = sum(v('L2.E2.BEBAN_JUAL_LAIN', t, c=c) for c in C)
    piut = {c: neto_c[c] * (1 + v('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN) * v('L1.14.DSO', t, c=c) / D for c in C}
    ckpn = {c: piut[c] * v('L1.14.CKPN_PCT', t, c=c) for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = sum(FA[t][a]['peny'] for a in A if FA[t][a]['tuj'] == 'JUAL') + (LS[t]['peny'] if s_tuj == 'JUAL' else 0)
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + jual_khusus
    ga = {gid: v(gid, t, d=DEPT) * I for gid in GA_ID}
    ga_tot = sum(ga.values())
    peny_umum = sum(FA[t][a]['peny'] for a in A if FA[t][a]['tuj'] == 'UMUM') + (LS[t]['peny'] if s_tuj == 'UMUM' else 0)
    imbal = v('L1.9.IMBALAN_KERJA', t)
    alok_bersama = v('L1.18.BIAYA_BERSAMA', t) * v('L1.18.PORSI_ENTITAS', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + imbal + PP[t]['amort'] + alok_bersama
    laba_lepas = sum(FA[t][a]['laba'] for a in A)
    prov_beban = v('L1.12.PROVISI_BEBAN', t)
    lain_in = v('L1.15.LAIN_LAIN', t)
    lain = laba_lepas + lain_in - prov_beban
    ebit = pend - hpp - bj - bu + lain
    peny_fa = sum(FA[t][a]['peny'] for a in A)
    peny_tot = peny_fa + LS[t]['peny']
    bunga = {f: st['pinj'][f] * v('L1.12.BUNGA_PCT', t, f=f) / 12 for f in FAS}
    pdpt_bunga = v('L1.15.PDPT_BUNGA', t)
    keu = sum(bunga.values()) + LS[t]['bunga'] - pdpt_bunga
    lsp = ebit - keu
    st['lsp_ytd'] += lsp; st['kor_ytd'] += v('L1.13.KOREKSI', t)
    pkp = st['lsp_ytd'] + st['kor_ytd'] - v('L1.13.RUGI_FISKAL_AWAL', t)
    pph_ytd = max(F(0), pkp) * TPPH
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    raw_dt = raw('L1.13.PAJAK_TANGGUHAN_SALDO', t)
    dt = F(raw_dt) if raw_dt not in (None, '') else st['dt']
    beban_dt = st['dt'] - dt
    lb = lsp - pph - beban_dt
    ukur = v('L1.9.UKUR_ULANG', t); oci = -ukur
    # PPN
    ppn_k = sum(neto_c[c] * v('L1.13.PORSI_KENA_PPN', t, c=c) for c in C) * TPPN + sum(kw.values()) * TPPN
    beli_b = sum(BH[t][m]['beli_rp'] for m in M)
    pool_tunai = CO[t]['_']['pool_tunai']; energi = CO[t]['_']['energi']
    dasar_lain = ga_tot + pool_tunai + energi + kirim + promosi + listing + jual_khusus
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
    imb = st['imb'] + imbal - pesangon + ukur
    prov = st['prov'] + prov_beban - v('L1.12.PROVISI_PAKAI', t)
    pers_b = sum(BH[t][m]['ev'] for m in M); pers_w = sum(CO[t][p]['wip1'] for p in P); pers_j = sum(CO[t][p]['fg1'] for p in P)
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    ump = v('L1.14.UM_PEMASOK', t); umc = sum(v('L1.14.UM_PELANGGAN', t, c=c) for c in C)
    mka = sum(piut.values()) - sum(ckpn.values()) + pers_b + pers_w + pers_j + ump + PP[t]['akhir']
    mkl = ub + ul + umc + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + prov
    # arus kas
    op = lb + peny_tot + beban_dt - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl']) - ukur
    hasil = sum(FA[t][a]['hasil'] for a in A)
    inv = hasil - capex
    cair = sum(v('L1.12.CAIR', t, f=f) for f in KI); angs = sum(v('L1.12.ANGSURAN', t, f=f) for f in KI)
    setmod = v('L1.13.SETOR_MODAL', t); divd = v('L1.13.DIVIDEN', t)
    fin0 = cair - angs - LS[t]['pokok'] + setmod - divd
    kas_pre = st['kas'] + op + inv + fin0
    kmin = v('L1.12.KAS_MIN', t); plafon = v('L1.12.PLAFON', t, f=rkf)
    if kas_pre < kmin: rv = min(kmin - kas_pre, plafon - st['pinj'][rkf])
    else: rv = -min(kas_pre - kmin, st['pinj'][rkf])
    fin = fin0 + rv
    kas = kas_pre + rv
    # kas metode langsung (cek independen)
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['harian'] - (SD[t][k]['ug'] - st['ug'][k]) + SD[t][k]['bpjs'] -
                  (SD[t][k]['ub'] - st['ubp'][k]) + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    masuk = (sum(neto_c[c] * (1 + v('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN) for c in C) - (sum(piut.values()) - sum(st['piut'].values()))
             + sum(kw.values()) * (1 + TPPN) + hasil + pdpt_bunga + lain_in + cair + max(F(0), rv))
    keluar = (beli_b * (1 + TPPN * PMASUK) - (ub - st['ub']) + dasar_lain * (1 + TPPN * PMASUK) - (ul - st['ul']) - (akr - st['akr'])
              + komisi + sdm_kas + pesangon + PP[t]['bayar'] + capex * (1 + TPPN * PMASUK) + LS[t]['bayar'] + alok_bersama
              + sum(bunga.values()) + angs + setor + pph25 + pph29 + divd + max(F(0), -rv) + v('L1.12.PROVISI_PAKAI', t))
    kas_langsung = st['kas'] + masuk - keluar
    # neraca
    fa_h = sum(FA[t][a]['h'] for a in A); fa_ak = sum(FA[t][a]['ak'] for a in A); adp = sum(FA[t][a]['adp'] for a in A)
    pinj = dict(st['pinj'])
    for f in KI: pinj[f] = st['pinj'][f] + v('L1.12.CAIR', t, f=f) - v('L1.12.ANGSURAN', t, f=f)
    pinj[rkf] = st['pinj'][rkf] + rv
    sl = st['sl'] + lb - divd
    akum_oci = st['oci'] + oci
    modal = st['modal'] + setmod
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + dt
    liab = mkl + sum(pinj.values()) + LS[t]['liab']
    ek = modal + sl + akum_oci
    R[t] = dict(neto_c=neto_c, kot_tot=kot_tot, pot_tot=pot_tot, kl_tot=kl_tot, ret_tot=ret_tot, kw=kw, pend=pend,
                hpp_p=hpp_p, idle=idle, afk=afk, hpp=hpp, vol_c=vol_c, kirim=kirim, komisi=komisi, promosi=promosi,
                listing=listing, jual_khusus=jual_khusus, piut=piut, ckpn=ckpn, bck=bck, peny_jual=peny_jual, bj=bj, ga=ga,
                ga_tot=ga_tot, peny_umum=peny_umum, imbal=imbal, bu=bu, laba_lepas=laba_lepas, lain_in=lain_in, prov_beban=prov_beban,
                lain=lain, ebit=ebit, peny_fa=peny_fa, peny_tot=peny_tot, ebitda=ebit + peny_tot, bunga=bunga, pdpt_bunga=pdpt_bunga,
                keu=keu, lsp=lsp, pkp=pkp, pph_ytd=pph_ytd, pph=pph, dt=dt, beban_dt=beban_dt, lb=lb, oci=oci, ukur=ukur,
                ppn_k=ppn_k, beli_b=beli_b, pool_tunai=pool_tunai, energi=energi, dasar_lain=dasar_lain, capex=capex, ppn_m=ppn_m,
                setor=setor, ppn_awal=st['ppn'], ppn_akhir=ppn_akhir, pph_awal=st['pph'], pph25=pph25, pph29=pph29,
                pph_akhir=pph_akhir, ub=ub, ul=ul, akr=akr, pesangon=pesangon, imb=imb, prov=prov, pers_b=pers_b, pers_w=pers_w,
                pers_j=pers_j, thr=thr, bon=bon, ug=ug, ubp=ubp, ump=ump, umc=umc, mka=mka, mkl=mkl, mka0=prev['mka'],
                mkl0=prev['mkl'], op=op, hasil=hasil, inv=inv, cair=cair, angs=angs, setmod=setmod, divd=divd, fin0=fin0,
                kas_pre=kas_pre, kmin=kmin, rv=rv, fin=fin, kas0=st['kas'], kas=kas, kas_langsung=kas_langsung, fa_h=fa_h,
                fa_ak=fa_ak, adp=adp, pinj=pinj, pinj0=dict(st['pinj']), sl=sl, sl0=st['sl'], modal=modal, akum_oci=akum_oci,
                aset=aset, liab=liab, ek=ek, rou=LS[t]['rou'], liab_sewa=LS[t]['liab'], prepaid=PP[t]['akhir'],
                alok_bersama=alok_bersama, sdm_kas=sdm_kas, piut0=sum(st['piut'].values()), ckpn0=sum(st['ckpn'].values()))
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, dt=dt, prov=prov,
              pinj=pinj, sl=sl, oci=akum_oci, modal=modal, ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K})
    prev = dict(mka=mka, mkl=mkl)

# ------------------------------------------------------------------ pemeriksaan sendiri
CHECK = []
for t in T:
    x = R[t]; co = CO[t]['_']
    alok_tot = sum(sum(CO[t][p]['alok'].values()) + CO[t][p]['ogerak'] for p in P)
    pool_all = sum(co['pool'].values()) + sum(co['gerak'].values())
    upah_tot = sum(CO[t][p]['upah']['tot'] for p in P)
    CHECK.append(dict(t=t, neraca=x['aset'] - x['liab'] - x['ek'], kas_langsung=x['kas'] - x['kas_langsung'],
                      kas_arus=x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas'],
                      pool=pool_all - alok_tot - co['idle'], upah=upah_tot - co['Ltot']))
