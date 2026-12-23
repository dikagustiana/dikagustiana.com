# Hitung tangan KUNCI PRD-08 (penyusun kunci), langsung dari KEBIJAKAN.md PRD-08 dan masukan/ yang sudah ada.
# Tidak membaca registry, rumus, mesin, atau keluaran mesin. Presisi penuh (Fraction); pembulatan hanya saat menulis.
# Lapis umum disesuaikan dari pola skenario_prd01/hitung.py (dibaca ulang per butir K-nn PRD-08);
# E4 (tambak) dan E3 (pabrik) serta aliran antar-engine ditulis baru dari bagian B-E KEBIJAKAN PRD-08.
import csv, math
from fractions import Fraction as F

OUT = '/home/claude/backtest/PRD-08'
MAS = OUT + '/masukan'

# ------------------------------------------------------------------ pemuat masukan
def rd(path): return list(csv.DictReader(open(path, encoding='utf-8')))
PER = rd(MAS + '/periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ANG = rd(MAS + '/anggota.csv')
def members(d, lk): return [r['anggota'] for r in ANG if r['dimensi'] == d and r['lingkup'] == lk]

def pidx(s):
    if not s: return frozenset()
    return frozenset(tuple(kv.split('=', 1)) for kv in s.split('|'))
ISI = {}
for r in rd(MAS + '/isian.csv'):
    ISI[(r['id'], pidx(r['indeks']), r['periode'])] = r['nilai']
def raw(id_, t='*', **ix):
    k = frozenset(ix.items())
    if (id_, k, t) in ISI: return ISI[(id_, k, t)]
    if (id_, k, '*') in ISI: return ISI[(id_, k, '*')]
    return None
def V(id_, t='*', **ix):
    v = raw(id_, t, **ix)
    return F(v) if v not in (None, '') else F(0)
def TX(id_, t='*', **ix):
    return raw(id_, t, **ix)
SAW = {}
for r in rd(MAS + '/saldo_awal.csv'):
    SAW[(r['id'], pidx(r['indeks']))] = F(r['nilai'])
def S0(id_, **ix): return SAW.get((id_, frozenset(ix.items())), F(0))
TB0 = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}

# ------------------------------------------------------------------ anggota
C = members('c', 'L1')                         # 4 kanal lapis umum (K-240)
H = members('h', 'E4'); S4 = members('s', 'E4'); M4 = members('m', 'E4'); P4 = members('p', 'E4')
C4 = members('c', 'E4'); G4 = members('g', 'E4')
P3 = members('p', 'E3'); C3 = members('c', 'E3'); S3 = members('s', 'E3'); M3 = members('m', 'E3')
B3 = members('b', 'E3'); J3 = members('j', 'E3'); G3 = members('g', 'E3')
K = members('k', 'L1'); A = members('a', 'L1'); L_ = members('l', 'L1'); FAS = members('f', 'L1')
DEPT = members('d', 'L1')[0]
SEWA = L_[0]
CINT = 'pabrik pengolahan sendiri'; CPAS = 'pasar segar dan pengepul'
UDANG4, IKAN4 = 'udang panen segar', 'ikan panen segar'
CUCI = S3[0]
BASIS = {s: TX('L3.PRD08.BASIS_UPAH_TAHAP', s=s) for s in S3}
for r in ANG:   # atribut anggota harus sama dengan isian (bagian P)
    if r['dimensi'] == 's' and r['lingkup'] == 'E3':
        assert r['atribut'] == 'L2.E3.BASIS_UPAH=' + BASIS[r['anggota']]
OWN3 = {'udang segar tambak sendiri': UDANG4, 'ikan segar tambak sendiri': IKAN4}
SUPP3 = {'udang segar pemasok': 'L3.PRD08.HARGA_PEMASOK_UDANG', 'ikan segar pemasok': 'L3.PRD08.HARGA_PEMASOK_IKAN'}

# ------------------------------------------------------------------ util
def ti(t): return T.index(t)
def nxt_t(i): return T[i + 1] if i < len(T) - 1 else T[i]     # K-03
def mi(ym): y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())
def fmt(x, d=2):
    s = f"{float(F(x)):,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def dv(a, b): return F(a) / b if b != 0 else F(0)

# ------------------------------------------------------------------ kalender, indeks, skenario (K-05, K-07, K-08)
HK = {t: DAYS[t] - V('L1.1.HARI_LIBUR', t) for t in T}
IINF, IUPAH = {}, {}
a_, b_ = F(1), F(1)
for t in T:
    a_ *= 1 + V('L1.1.INFLASI', t); b_ *= 1 + V('L1.1.NAIK_UPAH', t); IINF[t] = a_; IUPAH[t] = b_
SK = {t: dict(vol=V('L1.17.SKEN_VOL', t), harga=V('L1.17.SKEN_HARGA', t), bahan=V('L1.17.SKEN_BAHAN', t),
              energi=V('L1.17.SKEN_ENERGI', t), upah=V('L1.17.SKEN_UPAH', t)) for t in T}
TARIF_JAM = V('L1.9.TARIF_JAM_HARIAN')
PB4 = V('L3.PRD08.PORSI_BERSAMA_E4'); PB3 = V('L3.PRD08.PORSI_BERSAMA_E3')

# ================================================================== E3: rencana produksi (independen dari E4)
VOL3 = {t: {(p, c): V('L3.PRD08.VOL_JUAL_BEKU', t, p=p, c=c) * (1 + SK[t]['vol']) for p in P3 for c in C3} for t in T}
JUAL3 = {t: {p: sum(VOL3[t][(p, c)] for c in C3) for p in P3} for t in T}
REND = {(p, s): (V('L3.PRD08.REND_TAHAP', p=p, s=s) if raw('L3.PRD08.REND_TAHAP', p=p, s=s) else F(1)) for p in P3 for s in S3}
PR = {t: {} for t in T}
for p in P3:
    awal = S0('L2.E3.STOK_JADI_UNIT', p=p)
    for i, t in enumerate(T):
        D = DAYS[t]
        jual = JUAL3[t][p]; jual_n = JUAL3[nxt_t(i)][p]
        target = jual_n * V('L3.PRD08.DIO_JADI_L3', p=p) / D
        hapus = awal * V('L3.PRD08.SUSUT_COLD', p=p)
        prod = max(F(0), jual + target + hapus - awal)
        akhir = awal + prod - jual - hapus
        uin, uout = {}, {}
        x = prod
        for s in reversed(S3):          # K-21: masuk tahap s = produksi / hasil kali rendemen s..akhir
            uout[s] = x; uin[s] = x / REND[(p, s)]; x = uin[s]
        ik = {b: uin[CUCI] * V('L3.PRD08.KOEF_IKUTAN_TAHAP', p=p, b=b, s=CUCI) for b in B3}   # K-23a
        PR[t][p] = dict(awal=awal, jual=jual, jual_n=jual_n, target=target, hapus=hapus, prod=prod, akhir=akhir,
                        uin=uin, uout=uout, ik=ik)
        awal = akhir

# ------------------------------------------------------------------ E3: jam, utilisasi, shift (K-20, K-22, K-22a, K-31)
CAP3 = {}
for t in T:
    hk = HK[t]
    jps = {s: hk * V('L3.PRD08.JAM_SHIFT_TAHAP', s=s) * V('L3.PRD08.LINI_TAHAP', s=s) * (1 - V('L3.PRD08.HENTI_TAHAP', s=s)) for s in S3}
    avail = {s: V('L3.PRD08.SHIFT_TAHAP', s=s) * jps[s] for s in S3}
    JM = {(p, s): V('L3.PRD08.JAM_MESIN_KG', p=p, s=s) for p in P3 for s in S3}
    JO = {(p, s): V('L3.PRD08.JAM_ORANG_KG', p=p, s=s) for p in P3 for s in S3}
    jm_s = {s: sum(PR[t][p]['uin'][s] * JM[(p, s)] for p in P3) for s in S3}
    jo_s = {s: sum(PR[t][p]['uin'][s] * JO[(p, s)] for p in P3) for s in S3}
    util = {s: dv(jm_s[s], avail[s]) for s in S3}
    umax = max(util.values())
    fs = min(F(1), umax / V('L2.E3.KAP_NORMAL'))
    kurang = {s: max(F(0), jm_s[s] - avail[s]) for s in S3}
    buka, biaya_shift = {}, {}
    for s in S3:
        cad = V('L2.E3.SHIFT_CADANGAN', s=s)
        buka[s] = min(cad, F(math.ceil(kurang[s] / jps[s]))) if (cad > 0 and jps[s] > 0) else F(0)
        biaya_shift[s] = buka[s] * V('L2.E3.BIAYA_SHIFT_DASAR', s=s) * IUPAH[t] * (1 + SK[t]['upah'])
    jm_p = {p: sum(PR[t][p]['uin'][s] * JM[(p, s)] for s in S3) for p in P3}
    jo_p = {p: sum(PR[t][p]['uin'][s] * JO[(p, s)] for s in S3) for p in P3}
    # K-33 upah harian dan borongan engine E3 (tanpa biaya shift)
    up_jam = sum(jo_s[s] for s in S3 if BASIS[s] == 'JAM') * TARIF_JAM
    up_bor = sum(sum(PR[t][p]['uout'][s] for p in P3) * V('L3.PRD08.TARIF_BORONG_TAHAP', s=s) for s in S3 if BASIS[s] == 'BORONG')
    upvar = (up_jam + up_bor) * IUPAH[t] * (1 + SK[t]['upah'])
    CAP3[t] = dict(jps=jps, avail=avail, jm_s=jm_s, jo_s=jo_s, util=util, umax=umax, fs=fs, kurang=kurang, buka=buka,
                   biaya_shift=biaya_shift, jm_p=jm_p, jo_p=jo_p, jm_tot=sum(jm_p.values()), jo_tot=sum(jo_p.values()),
                   up_jam=up_jam, up_bor=up_bor, upvar=upvar, shift_tot=sum(biaya_shift.values()))

# ------------------------------------------------------------------ E3: produk ikutan (K-23a, K-23b, K-15)
IK = {t: {} for t in T}
for b in B3:
    su, sv = S0('L2.E3.STOK_IKUTAN_UNIT', b=b), S0('L2.E3.SALDO_IKUTAN', b=b)
    for i, t in enumerate(T):
        harga = V('L3.PRD08.HARGA_IKUTAN_L3', t, b=b) * (1 + SK[t]['harga'])
        olah_pct = V('L3.PRD08.BIAYA_JUAL_IKUTAN', t, b=b)
        nrv = harga * (1 - olah_pct)
        per_p = {p: PR[t][p]['ik'][b] for p in P3}
        bentuk = sum(per_p.values())
        bentuk_n = sum(PR[nxt_t(i)][p]['ik'][b] for p in P3)
        masuk = bentuk * nrv
        target = bentuk_n * V('L3.PRD08.DIO_IKUTAN_L3', b=b) / DAYS[t]
        ju = max(F(0), su + bentuk - target)
        avg = dv(sv + masuk, su + bentuk)
        hpp = ju * avg; pdpt = ju * harga; olah = pdpt * olah_pct
        IK[t][b] = dict(su=su, sv=sv, harga=harga, nrv=nrv, per_p=per_p, bentuk=bentuk, bentuk_n=bentuk_n, masuk=masuk,
                        target=target, ju=ju, avg=avg, hpp=hpp, pdpt=pdpt, olah=olah, eu=su + bentuk - ju, ev=sv + masuk - hpp)
        su, sv = su + bentuk - ju, sv + masuk - hpp
KREDIT = {t: {p: sum(PR[t][p]['ik'][b] * IK[t][b]['nrv'] for b in B3) for p in P3} for t in T}

# ------------------------------------------------------------------ E3: pemakaian bahan (K-24)
def pakai3(t, p, m):
    r = PR[t][p]
    if m == 'karton dan kemasan':
        q = r['prod'] * V('L3.PRD08.KARTON_PER_KG', t, p=p)
    elif m == 'air dan es glazing':
        g = V('L3.PRD08.GLAZING_PCT', t, p=p)
        q = r['prod'] * dv(g, 1 - g)
    else:
        q = r['uin'][CUCI] * V('L3.PRD08.PORSI_BAHAN_MASUK', t, p=p, m=m)
    return q * (1 + V('L2.E3.SELISIH_PAKAI', t, m=m))
USE3 = {t: {(p, m): pakai3(t, p, m) for p in P3 for m in M3} for t in T}

# ================================================================== E4: populasi, ekor-hari, bobot (K-118..K-123a)
KOLAM = {h: TX('L3.PRD08.KOLAM_KOHORT', h=h) for h in H}
for h in H: assert KOLAM[h] in S4, (h, KOLAM[h])
POP = {t: {} for t in T}
for h in H:
    pop0 = S0('L2.E4.POP', h=h); umur0 = S0('L2.E4.UMUR', h=h); bobot0 = S0('L2.E4.BOBOT', h=h)
    for t in T:
        D = DAYS[t]
        assert TX('L3.PRD08.KOLAM_KOHORT', t, h=h) == KOLAM[h]
        luas = V('L3.PRD08.LUAS_KOLAM', t, h=h); kep = V('L3.PRD08.KEPADATAN', t, h=h)
        tolak = V('L3.PRD08.BENUR_DITOLAK_PCT', t, h=h); mort = V('L3.PRD08.MORT_BULANAN', t, h=h)
        cull = V('L3.PRD08.CULL_PANEN_DINI', t, h=h); ppanen = V('L3.PRD08.PORSI_PANEN_KOLAM', t, h=h)
        pb = V('L2.E4.PORSI_BULAN', t, h=h)
        adg = V('L3.PRD08.ADG_G', t, h=h) / 1000
        masuk = luas * kep
        masuk_h = masuk * (1 - tolak)
        tersedia = pop0 + masuk_h
        mati = masuk * tolak + tersedia * mort
        buang = tersedia * cull
        hidup = tersedia * (1 - mort - cull)
        panen = hidup * ppanen
        pop1 = pop0 + masuk - mati - buang - panen
        eh = (pop0 + (masuk - mati - buang - panen) * pb) * D
        if masuk > 0:
            umur = V('L3.PRD08.UMUR_PL', t, h=h) + D * pb
            bobot = V('L3.PRD08.ABW_BENUR_G', t, h=h) / 1000 + adg * D * pb
        else:
            umur = umur0 + D; bobot = bobot0 + adg * D
        panen_kg = panen * bobot
        POP[t][h] = dict(pop0=pop0, luas=luas, kep=kep, tolak=tolak, mort=mort, cull=cull, ppanen=ppanen, pb=pb, adg=adg,
                         masuk=masuk, masuk_h=masuk_h, tersedia=tersedia, mati=mati, buang=buang, hidup=hidup, panen=panen,
                         pop1=pop1, eh=eh, umur0=umur0, bobot0=bobot0, umur=umur, bobot=bobot, panen_kg=panen_kg,
                         jo=eh * V('L3.PRD08.JAM_ORANG_KOLAM', t, h=h))
        pop0, umur0, bobot0 = pop1, umur, bobot
KAP4 = {}
for t in T:
    D = DAYS[t]
    kap = {s: V('L3.PRD08.JML_KOLAM', t, s=s) * V('L3.PRD08.KAP_EKOR_KOLAM', t, s=s) * (D - V('L3.PRD08.KOSONG_KOLAM', t, s=s)) for s in S4}
    eh_s = {s: sum(POP[t][h]['eh'] for h in H if KOLAM[h] == s) for s in S4}
    util = dv(sum(eh_s.values()), sum(kap.values()))
    butuh = {s: sum(POP[t][h]['jo'] for h in H if KOLAM[h] == s) for s in S4}
    sedia = {s: V('L3.PRD08.JML_KOLAM', t, s=s) * V('L3.PRD08.ORANG_PER_KOLAM', t, s=s) * V('L2.E4.JAM_ORANG_HARI', t, s=s) * HK[t] for s in S4}
    kurang = {s: max(F(0), butuh[s] - sedia[s]) for s in S4}
    upah4 = sum(kurang.values()) * TARIF_JAM * IUPAH[t] * (1 + SK[t]['upah'])   # K-52 butir 2
    fs = min(F(1), util / V('L2.E4.KAP_NORMAL'))
    KAP4[t] = dict(kap=kap, eh_s=eh_s, util=util, butuh=butuh, sedia=sedia, kurang=kurang, upah=upah4, fs=fs,
                   eh_tot=sum(POP[t][h]['eh'] for h in H), jo_tot=sum(POP[t][h]['jo'] for h in H))

# ------------------------------------------------------------------ E4: bahan tambak (K-124..K-127), benur (K-128)
def pakai4(t, h, m):
    x = POP[t][h]
    if m == 'pakan pelet': per_eh, per_in = V('L3.PRD08.FCR_RENCANA', t, h=h) * x['adg'], F(0)
    elif m == 'obat dan kimia tambak': per_eh, per_in = V('L3.PRD08.OBAT_EKOR_HARI', t, h=h), F(0)
    else: per_eh, per_in = F(0), dv(V('L3.PRD08.PERSIAPAN_M2', t, h=h, m=m), x['kep'])
    std = x['eh'] * per_eh + x['masuk'] * per_in
    return std * (1 + V('L2.E4.SELISIH_PAKAI', t, m=m))
USE4 = {t: {(h, m): pakai4(t, h, m) for h in H for m in M4} for t in T}
HARGA4_ID = {'pakan pelet': 'L3.PRD08.HARGA_PAKAN', 'kapur dan probiotik persiapan': 'L3.PRD08.HARGA_KAPUR',
             'obat dan kimia tambak': 'L3.PRD08.HARGA_OBAT'}
BH4 = {t: {} for t in T}
for m in M4:
    sq, sv = S0('L2.E4.STOK_UNIT', m=m), S0('L2.E4.SALDO_BAHAN', m=m)
    for i, t in enumerate(T):
        use = sum(USE4[t][(h, m)] for h in H); use_n = sum(USE4[nxt_t(i)][(h, m)] for h in H)
        target = use_n * V('L3.PRD08.DIO_BAHAN_TAMBAK', t, m=m) / DAYS[t]
        beli = max(F(0), use + target - sq)
        hg = V(HARGA4_ID[m], t) * (1 + SK[t]['bahan'])
        beli_rp = beli * hg
        avg = dv(sv + beli_rp, sq + beli)
        use_rp = use * avg
        BH4[t][m] = dict(sq=sq, sv=sv, use=use, use_n=use_n, target=target, beli=beli, h=hg, beli_rp=beli_rp, avg=avg,
                         use_rp=use_rp, eq=sq + beli - use, ev=sv + beli_rp - use_rp)
        sq, sv = sq + beli - use, sv + beli_rp - use_rp
BENUR = {t: {h: POP[t][h]['masuk'] * V('L3.PRD08.HARGA_BENUR', t, h=h) for h in H} for t in T}

# ================================================================== aset tetap, sewa, prepaid (K-60..K-65)
AS = {}
for a in A:
    AS[a] = dict(tuj=TX('L1.11.TUJUAN', a=a), umur=int(V('L1.11.UMUR', a=a)), sisa=V('L1.11.NILAI_SISA', a=a),
                 tgl=TX('L1.11.TGL', a=a), siap=TX('L1.11.BULAN_SIAP', a=a), lepas=TX('L1.11.BULAN_LEPAS', a=a))
    attr = [r['atribut'] for r in ANG if r['dimensi'] == 'a' and r['anggota'] == a][0]
    assert attr == 'L1.11.TUJUAN=' + AS[a]['tuj'], (a, attr)
FA = {t: {} for t in T}
for a in A:
    d0 = AS[a]
    harga, akum, adp = S0('L1.11.HARGA', a=a), S0('L1.11.AKUM', a=a), S0('L1.11.ADP', a=a)
    if d0['tgl']:
        assert harga == V('L1.11.HARGA_AWAL', a=a) and akum == V('L1.11.AKUM_AWAL', a=a)
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=V('L1.11.CAPEX', t, a=a), peny=F(0),
                 lepas_h=F(0), lepas_ak=F(0), hasil=V('L1.11.HASIL_JUAL', t, a=a), laba=F(0), pindah=F(0))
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
                d['peny'] = (harga - d0['sisa']) / d0['umur']
                akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=d0['tuj'])
        FA[t][a] = d
SW = dict(tuj=TX('L1.12.TUJUAN_SEWA', l=SEWA), mulai=TX('L1.12.MULAI_SEWA', l=SEWA), masa=int(V('L1.12.MASA_SEWA', l=SEWA)),
          disk=V('L1.12.DISKONTO', l=SEWA))
LS = {}
liab, rou = S0('L1.12.LIAB_SEWA', l=SEWA), S0('L1.12.ROU', l=SEWA)
rr = SW['disk'] / 12
for t in T:
    bayar = V('L1.12.BAYAR_SEWA', t, l=SEWA)
    pv = bayar * (1 - (1 + rr) ** (-SW['masa'])) / rr * (1 + rr) if bayar else F(0)
    d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0), pv=pv)
    if mi(SW['mulai']) <= mi(t) < mi(SW['mulai']) + SW['masa']:
        if t == SW['mulai']:
            d['tambah'] = pv; liab += pv; rou += pv
        else:
            d['bunga'] = liab * rr; liab += d['bunga']
        d['bayar'] = bayar; liab -= bayar
        d['peny'] = pv / SW['masa']; rou -= d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
    LS[t] = d
PP = {}
pre = S0('L1.12.PREPAID_SALDO'); sisa_awal = S0('L1.12.PREPAID_SALDO')
MASA_M = V('L1.12.MASA_MANFAAT')
for i, t in enumerate(T):
    am0 = min(sisa_awal, S0('L1.12.PREPAID_SALDO') / MASA_M) if MASA_M else F(0)
    sisa_awal -= am0
    amort = am0
    for tb in T:
        v = V('L1.12.PREPAID_BAYAR', tb)
        if v and mi(tb) <= mi(t) < mi(tb) + int(MASA_M):
            amort += v / MASA_M
    bayar = V('L1.12.PREPAID_BAYAR', t)
    PP[t] = dict(awal=pre, bayar=bayar, amort=amort, am0=am0, akhir=pre + bayar - amort)
    pre = PP[t]['akhir']
PENY_PABRIK = {t: sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == 'PABRIK') + (LS[t]['peny'] if SW['tuj'] == 'PABRIK' else 0) for t in T}

# ================================================================== SDM (K-50..K-58)
SD = {t: {} for t in T}
thr_b = {k: S0('L1.9.UTANG_THR', k=k) for k in K}; bon_b = {k: S0('L1.9.UTANG_BONUS', k=k) for k in K}
BATAS = {pr: V('L1.9.BATAS_' + pr) for pr in ('KES', 'JHT', 'JKK', 'JKM', 'JP')}
TARIF = {pr: V('L1.9.TARIF_' + pr) for pr in ('KES', 'JHT', 'JKK', 'JKM', 'JP')}
for t in T:
    nmon = int(t[-2:]); D = DAYS[t]
    for k in K:
        hc = V('L1.9.HC_DASAR', t, k=k) + V('L1.9.HC_KHUSUS', t, k=k)
        dasar = (V('L1.9.GAJI_POKOK', t, k=k) + V('L1.9.TUNJANGAN', t, k=k)) * IUPAH[t] * (1 + SK[t]['upah'])
        gaji = hc * dasar * (1 + V('L1.9.LEMBUR_PCT', t, k=k))
        e3v = e3s = e4v = F(0)
        if k == 'LANGSUNG':              # K-52
            e3v = CAP3[t]['upvar']; e3s = CAP3[t]['shift_tot']; e4v = KAP4[t]['upah']
        harian = e3v + e3s + e4v
        thr = hc * dasar * V('L1.9.FAKTOR_THR', t, k=k) / 12
        bon = hc * dasar * V('L1.9.FAKTOR_BONUS', t, k=k) / 12
        bp = {pr: hc * (min(dasar, BATAS[pr]) if BATAS[pr] else dasar) * TARIF[pr] for pr in TARIF}
        bpjs = sum(bp.values())
        thr_aw = thr_b[k]
        thr_bayar = thr_aw + thr if nmon == int(V('L1.9.BULAN_THR', t)) else F(0)
        thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]
        bon_bayar = bon_aw + bon if nmon == int(V('L1.9.BULAN_BONUS', t)) else F(0)
        bon_b[k] = bon_aw + bon - bon_bayar
        tot = gaji + harian + thr + bon + bpjs
        ug = (gaji + harian) * V('L1.9.HARI_BAYAR_GAJI', t) / D
        ub = bpjs * V('L1.9.HARI_BAYAR_BPJS', t) / D
        SD[t][k] = dict(hc=hc, dasar=dasar, gaji=gaji, e3v=e3v, e3s=e3s, e4v=e4v, harian=harian, thr=thr, bon=bon, bp=bp,
                        bpjs=bpjs, tot=tot, ug=ug, ub=ub, thr_aw=thr_aw, thr_bayar=thr_bayar, thr_ak=thr_b[k],
                        bon_ak=bon_b[k], bon_bayar=bon_bayar)

# ================================================================== E4: pool, alokasi, aset biologis, persediaan hasil
E4POOL_DASAR = {'pemeliharaan kolam': 'L2.E4.POOL_PEML_KDG_DASAR', 'sanitasi dan biosekuriti': 'L2.E4.POOL_SANITASI_DASAR',
                'rumah tangga tambak': 'L2.E4.POOL_RT_FARM_DASAR', 'laboratorium kualitas air': 'L2.E4.POOL_LAB_KESEHATAN_DASAR',
                'asuransi tambak': 'L2.E4.POOL_ASURANSI_TERNAK_DASAR'}
assert G4 == ['SDM tidak langsung', 'staf tambak', 'penyusutan tambak', 'listrik dan aerasi', 'pemeliharaan kolam',
              'sanitasi dan biosekuriti', 'rumah tangga tambak', 'laboratorium kualitas air', 'asuransi tambak']
E4 = {t: {} for t in T}
bio_b = {h: S0('L2.E4.BIO_BIAYA', h=h) for h in H}
hs_q = {p: S0('L2.E4.STOK_KG', p=p) for p in P4}; hs_v = {p: S0('L2.E4.SALDO_HASIL', p=p) for p in P4}
for t in T:
    I = IINF[t]; D = DAYS[t]; kp = KAP4[t]; po = POP[t]
    en = 1 + SK[t]['energi']
    listrik_dasar0 = V('L3.PRD08.UNIT_AERATOR', t) * V('L3.PRD08.DAYA_AERATOR', t) * V('L3.PRD08.JAM_AERATOR', t) * V('L3.PRD08.TARIF_LISTRIK_TAMBAK', t)
    pool = {'SDM tidak langsung': SD[t]['TIDAK_LANGSUNG']['tot'] * PB4, 'staf tambak': SD[t]['STAF_PABRIK']['tot'] * PB4,
            'penyusutan tambak': PENY_PABRIK[t] * PB4, 'listrik dan aerasi': listrik_dasar0 * I * en}
    for g, id_ in E4POOL_DASAR.items(): pool[g] = V(id_, t) * I
    gerak = {'listrik dan aerasi': V('L2.E4.POOL_LISTRIK_TARIF', t) * kp['eh_tot'] * I * en,
             'sanitasi dan biosekuriti': V('L2.E4.POOL_SANITASI_TARIF', t) * kp['eh_tot'] * I}
    gerak_tot = sum(gerak.values())
    ovh_gerak = {h: dv(gerak_tot * po[h]['eh'], kp['eh_tot']) for h in H}
    bas_jo = {h: po[h]['jo'] for h in H}; bas_luas = {h: po[h]['luas'] for h in H}
    bas_eh = {h: po[h]['eh'] for h in H}; bas_kg = {h: po[h]['panen_kg'] for h in H}
    basis = {'SDM tidak langsung': bas_jo, 'staf tambak': bas_jo, 'penyusutan tambak': bas_luas, 'listrik dan aerasi': bas_eh,
             'pemeliharaan kolam': bas_luas, 'sanitasi dan biosekuriti': bas_eh, 'rumah tangga tambak': bas_jo,
             'laboratorium kualitas air': bas_kg, 'asuransi tambak': bas_eh}
    var = {g: pool[g] * V('L2.E4.POOL_VAR_PCT', t, g=g) for g in G4}
    tet = {g: pool[g] - var[g] for g in G4}
    serap = {g: tet[g] * kp['fs'] for g in G4}
    idle = sum(tet[g] - serap[g] for g in G4)
    alok = {h: {} for h in H}
    for g in G4:
        sb = sum(basis[g].values())
        if sb == 0:
            idle += var[g] + serap[g]
            for h in H: alok[h][g] = F(0)
        else:
            for h in H: alok[h][g] = (var[g] + serap[g]) * basis[g][h] / sb
    upah_tot = SD[t]['LANGSUNG']['tot'] * PB4
    co = {}
    for h in H:
        x = po[h]
        bahan_m = {m: USE4[t][(h, m)] * BH4[t][m]['avg'] for m in M4}
        bahan = sum(bahan_m.values())
        upah = upah_tot * x['jo'] / kp['jo_tot']
        ovh_alok = sum(alok[h].values()); ovh = ovh_alok + ovh_gerak[h]
        biaya = bahan + upah + ovh
        kapital = biaya * V('L3.PRD08.PORSI_KAPITAL_KOLAM', t, h=h)
        tersedia = bio_b[h] + BENUR[t][h] + kapital
        cpe = dv(tersedia, x['pop0'] + x['masuk'])
        mati_rp = (x['mati'] + x['buang']) * cpe
        panen_rp = x['panen'] * cpe
        bio1 = tersedia - mati_rp - panen_rp
        afkir = x['buang'] * x['bobot'] * V('L2.E4.PORSI_AFKIR_JUAL', t, h=h) * V('L2.E4.HARGA_AFKIR', t, h=h) * (1 + SK[t]['harga'])
        co[h] = dict(bahan_m=bahan_m, bahan=bahan, upah=upah, ovh_alok=ovh_alok, ovh_gerak=ovh_gerak[h], ovh=ovh, alok=alok[h],
                     biaya=biaya, kapital=kapital, bio0=bio_b[h], benur=BENUR[t][h], tersedia=tersedia, cpe=cpe,
                     mati_rp=mati_rp, panen_rp=panen_rp, bio1=bio1, afkir=afkir)
        bio_b[h] = bio1
    # K-136a, K-136b persediaan hasil panen
    hp = {}
    for p in P4:
        kgm = sum(po[h]['panen_kg'] * V('L3.PRD08.BAURAN_PANEN_PRODUK', t, h=h, p=p) for h in H) * (1 - V('L2.E4.SUSUT_PROSES', t, p=p))
        rpm = sum(co[h]['panen_rp'] * V('L3.PRD08.BAURAN_PANEN_PRODUK', t, h=h, p=p) for h in H)
        q0, v0 = hs_q[p], hs_v[p]
        target = kgm * V('L3.PRD08.DIO_HASIL_SEGAR', t, p=p) / D
        susut = q0 * V('L3.PRD08.SUSUT_HASIL_SEGAR', t, p=p)
        jual = max(F(0), q0 + kgm - target - susut)
        q1 = q0 + kgm - jual - susut
        avg = dv(v0 + rpm, q0 + kgm)
        hpp = jual * avg; susut_rp = susut * avg
        v1 = v0 + rpm - hpp - susut_rp
        kanal = {}
        for c in C4:
            vol = jual * V('L3.PRD08.PORSI_KANAL_PANEN', t, p=p, c=c)
            sk = 1 + SK[t]['harga']
            if c == CINT: hrg = dv(avg, sk)                      # harga transfer K-111
            else: hrg = V('L3.PRD08.HARGA_PASAR_SEGAR', t, p=p)
            kot = vol * hrg * sk
            pot = kot * V('L2.E4.DISKON_PCT', t, p=p, c=c); kl = kot * V('L2.E4.KLAIM_PCT', t, p=p, c=c)
            ret = (kot - pot) * V('L2.E4.RETUR_PCT', t, p=p, c=c)
            kanal[c] = dict(vol=vol, h=hrg, kot=kot, pot=pot, kl=kl, ret=ret, neto=kot - pot - kl - ret)
        hp[p] = dict(kgm=kgm, rpm=rpm, q0=q0, v0=v0, target=target, susut=susut, jual=jual, q1=q1, avg=avg, hpp=hpp,
                     susut_rp=susut_rp, v1=v1, kanal=kanal, transfer=dv(avg, 1 + SK[t]['harga']))
        hs_q[p], hs_v[p] = q1, v1
    porsi_int = {c: (F(1) if c == CINT else F(0)) for c in C4}            # K-116
    neto_c = {c: sum(hp[p]['kanal'][c]['neto'] for p in P4) for c in C4}
    internal = neto_c[CINT] * porsi_int[CINT]
    afkir_tot = sum(co[h]['afkir'] for h in H)
    mati_tot = sum(co[h]['mati_rp'] for h in H)
    susut_tot = sum(hp[p]['susut_rp'] for p in P4)
    hpp_hasil = sum(hp[p]['hpp'] for p in P4)
    hpp4 = hpp_hasil + idle + mati_tot + susut_tot
    beli_bahan = sum(BH4[t][m]['beli_rp'] for m in M4)
    benur_tot = sum(BENUR[t].values())
    pool_tunai = sum(pool[g] for g in G4[3:]) + gerak_tot
    E4[t] = dict(pool=pool, gerak=gerak, gerak_tot=gerak_tot, var=var, tet=tet, serap=serap, idle=idle, basis=basis,
                 listrik_dasar0=listrik_dasar0, upah_tot=upah_tot, co=co, hp=hp, porsi_int=porsi_int, neto_c=neto_c,
                 internal=internal, afkir=afkir_tot, mati=mati_tot, susut=susut_tot, hpp_hasil=hpp_hasil, hpp=hpp4,
                 beli_bahan=beli_bahan, benur=benur_tot, pool_tunai=pool_tunai,
                 kg_c={c: sum(hp[p]['kanal'][c]['vol'] for p in P4) for c in C4},
                 bio=sum(co[h]['bio1'] for h in H), pers_b=sum(BH4[t][m]['ev'] for m in M4), pers_h=sum(hp[p]['v1'] for p in P4))

# ================================================================== E3: bahan, biaya produksi (K-25..K-37)
def harga3(t, m):
    if m in OWN3:      # K-25: biaya rata-rata per kg E4 (dibentuk dari harga transfer, skenario dinetralkan)
        rej = V('L3.PRD08.REJECT_PEMASOK_PCT', t, m=m)
        return dv(E4[t]['hp'][OWN3[m]]['avg'] * (1 - rej), 1 - rej) if (1 - rej) != 0 else F(0)
    if m in SUPP3:
        rej = V('L3.PRD08.REJECT_PEMASOK_PCT', t, m=m)
        return dv(V(SUPP3[m], t), 1 - rej) * (1 + SK[t]['bahan'])
    if m == 'karton dan kemasan': return V('L3.PRD08.HARGA_KARTON', t) * (1 + SK[t]['bahan'])
    return V('L3.PRD08.HARGA_ES', t) * (1 + SK[t]['bahan'])
BH3 = {t: {} for t in T}
for m in M3:
    sq, sv = S0('L2.E3.STOK_UNIT', m=m), S0('L2.E3.SALDO_BAHAN', m=m)
    for i, t in enumerate(T):
        use = sum(USE3[t][(p, m)] for p in P3); use_n = sum(USE3[nxt_t(i)][(p, m)] for p in P3)
        target = use_n * V('L3.PRD08.DIO_BAHAN_PABRIK', t, m=m) / DAYS[t]
        beli = max(F(0), use + target - sq)
        hg = harga3(t, m)
        beli_rp = beli * hg
        avg = dv(sv + beli_rp, sq + beli)
        use_rp = use * avg
        BH3[t][m] = dict(sq=sq, sv=sv, use=use, use_n=use_n, target=target, beli=beli, h=hg, beli_rp=beli_rp, avg=avg,
                         use_rp=use_rp, eq=sq + beli - use, ev=sv + beli_rp - use_rp)
        sq, sv = sq + beli - use, sv + beli_rp - use_rp

E3POOL_DASAR = {'listrik pabrik': 'L2.E3.POOL_LISTRIK_DASAR', 'air dan utilitas': 'L2.E3.POOL_AIR_DASAR',
                'pemeliharaan mesin': 'L2.E3.POOL_PEML_MESIN_DASAR', 'pemeliharaan bangunan': 'L2.E3.POOL_PEML_BANG_DASAR',
                'rumah tangga pabrik': 'L2.E3.POOL_RT_PABRIK_DASAR', 'mutu dan sanitasi': 'L2.E3.POOL_MUTU_DASAR',
                'asuransi pabrik': 'L2.E3.POOL_ASURANSI_PABRIK_DASAR'}
E3POOL_TARIF = {'listrik pabrik': 'L2.E3.POOL_LISTRIK_TARIF', 'air dan utilitas': 'L2.E3.POOL_AIR_TARIF',
                'pemeliharaan mesin': 'L2.E3.POOL_PEML_MESIN_TARIF'}
assert G3 == ['SDM tidak langsung', 'staf pabrik', 'penyusutan pabrik'] + list(E3POOL_DASAR)
E3 = {t: {} for t in T}
wip_b = {p: S0('L2.E3.SALDO_WIP', p=p) for p in P3}
fgv_b = {p: S0('L2.E3.SALDO_JADI', p=p) for p in P3}
for t in T:
    I = IINF[t]; cap = CAP3[t]; D = DAYS[t]
    en = 1 + SK[t]['energi']
    energi = {}
    for p in P3:
        d = {}
        for s in S3:
            for j in J3:
                q = V('L3.PRD08.ENERGI_KG', t, p=p, s=s, j=j)
                if q: d[(s, j)] = PR[t][p]['uin'][s] * q * V('L3.PRD08.HARGA_ENERGI_L3', t, j=j) * I * en
        energi[p] = dict(rinci=d, tot=sum(d.values()))
    pool = {'SDM tidak langsung': SD[t]['TIDAK_LANGSUNG']['tot'] * PB3, 'staf pabrik': SD[t]['STAF_PABRIK']['tot'] * PB3,
            'penyusutan pabrik': PENY_PABRIK[t] * PB3}
    for g, id_ in E3POOL_DASAR.items():
        pool[g] = V(id_, t) * I * (en if g == 'listrik pabrik' else 1)
    gerak = {g: V(id_, t) * cap['jm_tot'] * I * (en if g == 'listrik pabrik' else 1) for g, id_ in E3POOL_TARIF.items()}
    gerak_tot = sum(gerak.values())
    ovh_gerak = {p: dv(gerak_tot * cap['jm_p'][p], cap['jm_tot']) for p in P3}
    luas = {p: V('L2.E3.LUAS_PRODUK', t, p=p) for p in P3}
    prodkg = {p: PR[t][p]['prod'] for p in P3}
    basis = {}
    for g in G3:
        if g in ('SDM tidak langsung', 'staf pabrik', 'rumah tangga pabrik'): basis[g] = cap['jo_p']
        elif g == 'pemeliharaan bangunan': basis[g] = luas
        elif g == 'mutu dan sanitasi': basis[g] = prodkg
        else: basis[g] = cap['jm_p']
    var = {g: pool[g] * V('L2.E3.POOL_VAR_PCT', t, g=g) for g in G3}
    tet = {g: pool[g] - var[g] for g in G3}
    serap = {g: tet[g] * cap['fs'] for g in G3}
    idle = sum(tet[g] - serap[g] for g in G3)
    alok = {p: {} for p in P3}
    for g in G3:
        sb = sum(basis[g].values())
        if sb == 0:
            idle += var[g] + serap[g]
            for p in P3: alok[p][g] = F(0)
        else:
            for p in P3: alok[p][g] = (var[g] + serap[g]) * basis[g][p] / sb
    upah_tot = SD[t]['LANGSUNG']['tot'] * PB3
    co = {}
    for p in P3:
        bahan_m = {m: USE3[t][(p, m)] * BH3[t][m]['avg'] for m in M3}
        bahan = sum(bahan_m.values())
        upah = upah_tot * cap['jo_p'][p] / cap['jo_tot']
        ovh_alok = sum(alok[p].values()); ovh = ovh_alok + ovh_gerak[p]
        biaya = bahan + upah + energi[p]['tot'] + ovh - KREDIT[t][p]
        wip1 = biaya * V('L3.PRD08.HARI_BDP', t, p=p) / D
        sel = biaya + wip_b[p] - wip1
        r_ = PR[t][p]
        cpp = dv(fgv_b[p] + sel, r_['awal'] + r_['prod'])
        hpp = r_['jual'] * cpp; afk = r_['hapus'] * cpp
        fg1 = fgv_b[p] + sel - hpp - afk
        co[p] = dict(bahan_m=bahan_m, bahan=bahan, upah=upah, en=energi[p], ovh_alok=ovh_alok, ovh_gerak=ovh_gerak[p], ovh=ovh,
                     alok=alok[p], kredit=KREDIT[t][p], biaya=biaya, wip0=wip_b[p], wip1=wip1, sel=sel, fg0=fgv_b[p],
                     cpp=cpp, hpp=hpp, afk=afk, fg1=fg1)
        wip_b[p] = wip1; fgv_b[p] = fg1
    # pendapatan E3 (K-10..K-16)
    rev = {}
    for p in P3:
        for c in C3:
            v = VOL3[t][(p, c)]; hrg = V('L3.PRD08.HARGA_JUAL_BEKU', t, p=p, c=c) * (1 + SK[t]['harga'])
            kot = v * hrg
            pot = kot * V('L3.PRD08.POTONGAN_MUTU', t, p=p, c=c); kl = kot * V('L2.E3.KLAIM_PCT', t, p=p, c=c)
            ret = (kot - pot) * V('L2.E3.RETUR_PCT', t, p=p, c=c)
            rev[(p, c)] = dict(v=v, h=hrg, kot=kot, pot=pot, kl=kl, ret=ret, neto=kot - pot - kl - ret)
    neto_c = {c: sum(rev[(p, c)]['neto'] for p in P3) for c in C3}
    hpp_p = sum(co[p]['hpp'] for p in P3); afk = sum(co[p]['afk'] for p in P3)
    hpp_ik = sum(IK[t][b]['hpp'] for b in B3)
    E3[t] = dict(pool=pool, gerak=gerak, gerak_tot=gerak_tot, var=var, tet=tet, serap=serap, idle=idle, basis=basis,
                 upah_tot=upah_tot, co=co, rev=rev, neto_c=neto_c, hpp_p=hpp_p, afk=afk, hpp_ik=hpp_ik,
                 hpp=hpp_p + idle + afk + hpp_ik, pd_ik=sum(IK[t][b]['pdpt'] for b in B3),
                 olah=sum(IK[t][b]['olah'] for b in B3), energi=sum(energi[p]['tot'] for p in P3),
                 pool_tunai=sum(pool[g] for g in E3POOL_DASAR) + gerak_tot,
                 beli=sum(BH3[t][m]['beli_rp'] for m in M3), beli_own=sum(BH3[t][m]['beli_rp'] for m in OWN3),
                 kg_own={m: BH3[t][m]['beli'] for m in OWN3},
                 vol_c={c: sum(VOL3[t][(p, c)] for p in P3) for c in C3},
                 pers=sum(BH3[t][m]['ev'] for m in M3) + sum(co[p]['wip1'] for p in P3) + sum(co[p]['fg1'] for p in P3)
                      + sum(IK[t][b]['ev'] for b in B3))

# ================================================================== lapis umum: laporan (K-40..K-103, K-240..K-243)
TPPN = V('L1.13.TARIF_PPN'); PMASUK = V('L1.13.PORSI_PPN_MASUKAN'); TPPH = V('L1.13.TARIF_PPH')
GA_ID = ['L1.10.SEWA_KANTOR_DASAR', 'L1.10.UTIL_KANTOR_DASAR', 'L1.10.KOMUNIKASI_DASAR', 'L1.10.ATK_DASAR',
         'L1.10.PERJALANAN_DASAR', 'L1.10.PROFESIONAL_DASAR', 'L1.10.IZIN_DASAR', 'L1.10.ASURANSI_DASAR', 'L1.10.TI_DASAR',
         'L1.10.PEML_KANTOR_DASAR', 'L1.10.REPRESENTASI_DASAR', 'L1.10.SUMBANGAN_DASAR', 'L1.10.BANK_DASAR', 'L1.10.LAIN_UMUM_DASAR']
GA_AKUN = dict(zip(GA_ID, ['GA_SEWA_KANTOR', 'GA_UTIL_KANTOR', 'GA_KOMUNIKASI', 'GA_ATK', 'GA_PERJALANAN', 'GA_PROFESIONAL',
                           'GA_IZIN', 'GA_ASURANSI', 'GA_TI', 'GA_PEML_KANTOR', 'GA_REPRESENTASI', 'GA_SUMBANGAN', 'GA_BANK',
                           'GA_LAIN_UMUM']))
R = {}
st = dict(kas=S0('L1.15.KAS'), piut={c: S0('L1.14.PIUTANG', c=c) for c in C}, ckpn={c: S0('L1.14.CKPN_SALDO', c=c) for c in C},
          akr=S0('L1.12.AKRUAL'), ub=S0('L1.14.UTANG_BAHAN'), ul=S0('L1.14.UTANG_LAIN'), imb=S0('L1.9.LIAB_IMBALAN'),
          ppn=S0('L1.13.SALDO_PPN'), pph=S0('L1.13.UTANG_PPH'), pin={f: S0('L1.12.PINJAMAN', f=f) for f in FAS},
          modal=S0('L1.13.MODAL'), sl=S0('L1.13.SALDO_LABA'), oci=S0('L1.13.AKUM_OCI'), dt=S0('L1.13.PAJAK_TANGGUHAN_SALDO'),
          ug={k: S0('L1.9.UTANG_GAJI', k=k) for k in K}, ubp={k: S0('L1.9.UTANG_BPJS', k=k) for k in K},
          lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0))
JENIS = {f: TX('L1.12.JENIS', f=f) for f in FAS}
KI = [f for f in FAS if JENIS[f] == 'BERJANGKA'][0]; RK = [f for f in FAS if JENIS[f] == 'REVOLVER'][0]
for f in FAS:
    attr = [r['atribut'] for r in ANG if r['dimensi'] == 'f' and r['anggota'] == f][0]
    assert attr == 'L1.12.JENIS=' + JENIS[f]

def open_bs():
    piut = sum(st['piut'].values()); ck = sum(st['ckpn'].values())
    pers = (sum(S0('L2.E3.SALDO_BAHAN', m=m) for m in M3) + sum(S0('L2.E3.SALDO_WIP', p=p) for p in P3)
            + sum(S0('L2.E3.SALDO_JADI', p=p) for p in P3) + sum(S0('L2.E3.SALDO_IKUTAN', b=b) for b in B3)
            + sum(S0('L2.E4.SALDO_BAHAN', m=m) for m in M4) + sum(S0('L2.E4.SALDO_HASIL', p=p) for p in P4))
    bio = sum(S0('L2.E4.BIO_BIAYA', h=h) for h in H)
    mka = piut - ck + pers + bio + S0('L1.12.PREPAID_SALDO') + S0('L1.14.UM_PEMASOK')
    mkl = (st['ub'] + st['ul'] + st['akr'] + sum(S0('L1.9.UTANG_THR', k=k) for k in K) + sum(st['ug'].values())
           + sum(st['ubp'].values()) + sum(S0('L1.9.UTANG_BONUS', k=k) for k in K) + st['imb'] + st['pph'] + st['ppn']
           + S0('L1.12.PROVISI'))
    fa = sum(S0('L1.11.HARGA', a=a) - S0('L1.11.AKUM', a=a) + S0('L1.11.ADP', a=a) for a in A)
    aset = st['kas'] + mka + fa + S0('L1.12.ROU', l=SEWA) + st['dt']
    liab = mkl + sum(st['pin'].values()) + S0('L1.12.LIAB_SEWA', l=SEWA)
    return dict(mka=mka, mkl=mkl, aset=aset, liab=liab, pers=pers, bio=bio, fa=fa)
OPEN = open_bs()
prev = dict(mka=OPEN['mka'], mkl=OPEN['mkl'])

for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]; e3 = E3[t]; e4 = E4[t]
    # pendapatan dan beban pokok (K-242, K-243)
    neto_c = {c: e3['neto_c'].get(c, F(0)) + e4['neto_c'].get(c, F(0)) for c in C}
    porsi_int = {c: e4['porsi_int'].get(c, F(0)) for c in C}
    internal = e4['internal']
    pd_samp = e3['pd_ik'] + e4['afkir']
    pend = sum(neto_c.values()) + pd_samp - internal
    hpp = e3['hpp'] + e4['hpp'] - internal
    dasar_c = {c: neto_c[c] * (1 - porsi_int[c]) for c in C}
    # beban penjualan (K-40..K-44, K-90)
    kg_c = {c: e3['vol_c'].get(c, F(0)) + e4['kg_c'].get(c, F(0)) for c in C}
    kirim = sum(kg_c[c] * V('L1.8.KIRIM_UNIT', t, c=c) for c in C)
    komisi = sum(neto_c[c] * V('L1.8.KOMISI_PCT', t, c=c) for c in C)
    promosi = V('L1.8.PROMOSI_DASAR', t) * I
    listing = sum(V('L1.8.LISTING', t, c=c) for c in C)
    jual_engine = e3['olah']
    piut = {c: dasar_c[c] * (1 + V('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN) * V('L1.14.DSO', t, c=c) / D for c in C}
    ckpn = {c: piut[c] * V('L1.14.CKPN_PCT', t, c=c) for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == 'JUAL') + (LS[t]['peny'] if SW['tuj'] == 'JUAL' else 0)
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + jual_engine
    # beban umum (K-45)
    ga = {id_: V(id_, t, d=DEPT) * I for id_ in GA_ID}
    ga_tot = sum(ga.values())
    peny_umum = sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == 'UMUM') + (LS[t]['peny'] if SW['tuj'] == 'UMUM' else 0)
    imbal = V('L1.9.IMBALAN_KERJA', t)
    jasa = V('L1.18.BIAYA_BERSAMA', t) * V('L1.18.PORSI_ENTITAS', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + imbal + PP[t]['amort'] + jasa
    # lain-lain, keuangan (K-63, K-67, K-70, K-71, K-100)
    laba_lepas = sum(FA[t][a]['laba'] for a in A)
    lain_in = V('L1.15.LAIN_LAIN', t); prov = V('L1.12.PROVISI_BEBAN', t)
    lain = laba_lepas + lain_in - prov
    ebit = pend - hpp - bj - bu + lain
    peny_reg = sum(FA[t][a]['peny'] for a in A)
    peny_tot = peny_reg + LS[t]['peny']
    bunga = {f: st['pin'][f] * V('L1.12.BUNGA_PCT', t, f=f) / 12 for f in FAS}
    pdpt_bunga = V('L1.15.PDPT_BUNGA', t)
    keu = sum(bunga.values()) + LS[t]['bunga'] - pdpt_bunga
    lsp = ebit - keu
    # PPh (K-83..K-87)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += V('L1.13.KOREKSI', t)
    pkp = st['lsp_ytd'] + st['kor_ytd'] - V('L1.13.RUGI_FISKAL_AWAL', t)
    pph_ytd = max(F(0), pkp) * TPPH
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    dt1 = V('L1.13.PAJAK_TANGGUHAN_SALDO', t) if raw('L1.13.PAJAK_TANGGUHAN_SALDO', t) else st['dt']
    pajak_tg = st['dt'] - dt1
    lb = lsp - pph - pajak_tg
    # PPN (K-80..K-82)
    ppn_k = (sum(dasar_c[c] * V('L1.13.PORSI_KENA_PPN', t, c=c) for c in C) + pd_samp) * TPPN
    beli_bersih = e3['beli'] + e4['beli_bahan'] + e4['benur'] - internal
    ovh_tunai = e3['pool_tunai'] + e3['energi'] + e4['pool_tunai']
    dasar_lain = ga_tot + ovh_tunai + kirim + promosi + listing + jual_engine
    capex = sum(FA[t][a]['capex'] for a in A)
    ppn_m = (beli_bersih + dasar_lain + capex) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph25 = V('L1.13.PPH25', t); pph29 = V('L1.13.BAYAR_PPH29', t)
    pph_akhir = st['pph'] + pph - pph25 - pph29
    # modal kerja (K-90..K-96)
    ub = beli_bersih * (1 + TPPN * PMASUK) * V('L1.14.DPO_BAHAN', t) / D
    ul = dasar_lain * (1 + TPPN * PMASUK) * V('L1.14.DPO_LAIN', t) / D
    akr = (ga_tot + ovh_tunai) * V('L1.12.HARI_AKRUAL', t) / D
    pesangon = V('L1.9.BAYAR_PESANGON', t); ukur = V('L1.9.UKUR_ULANG', t)
    imb = st['imb'] + imbal - pesangon + ukur
    pers = e3['pers'] + e4['pers_b'] + e4['pers_h']
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    um_pel = sum(V('L1.14.UM_PELANGGAN', t, c=c) for c in C); um_pem = V('L1.14.UM_PEMASOK', t)
    mka = sum(piut.values()) - sum(ckpn.values()) + pers + e4['bio'] + um_pem + PP[t]['akhir']
    mkl = ub + ul + um_pel + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir
    oci = -ukur
    # arus kas (K-103)
    op = lb + peny_tot + pajak_tg - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl']) - ukur
    hasil = sum(FA[t][a]['hasil'] for a in A)
    inv = hasil - capex
    cair = {f: V('L1.12.CAIR', t, f=f) for f in FAS}; angs = {f: V('L1.12.ANGSURAN', t, f=f) for f in FAS}
    setor_modal = V('L1.13.SETOR_MODAL', t); dividen = V('L1.13.DIVIDEN', t)
    fin0 = cair[KI] - angs[KI] - LS[t]['pokok'] + setor_modal - dividen
    kas_pre = st['kas'] + op + inv + fin0
    kmin = V('L1.12.KAS_MIN', t); plafon = V('L1.12.PLAFON', t, f=RK)
    rv = min(kmin - kas_pre, plafon - st['pin'][RK]) if kas_pre < kmin else -min(kas_pre - kmin, st['pin'][RK])
    fin = fin0 + rv
    kas = kas_pre + rv
    # kas metode langsung (pemeriksaan independen)
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['harian'] - (SD[t][k]['ug'] - st['ug'][k]) + SD[t][k]['bpjs']
                  - (SD[t][k]['ub'] - st['ubp'][k]) + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    masuk = (sum(dasar_c[c] * (1 + V('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN) for c in C) - (sum(piut.values()) - sum(st['piut'].values()))
             + pd_samp * (1 + TPPN) + hasil + pdpt_bunga + lain_in + max(F(0), rv))
    keluar = (beli_bersih * (1 + TPPN * PMASUK) - (ub - st['ub']) + dasar_lain * (1 + TPPN * PMASUK) - (ul - st['ul']) - (akr - st['akr'])
              + komisi + sdm_kas + pesangon + PP[t]['bayar'] + capex * (1 + TPPN * PMASUK) + LS[t]['bayar'] + jasa
              + sum(bunga.values()) + sum(angs.values()) + setor + pph25 + pph29 + dividen + max(F(0), -rv))
    kas_langsung = st['kas'] + masuk - keluar
    # neraca (K-102)
    fa_h = sum(FA[t][a]['h'] for a in A); fa_ak = sum(FA[t][a]['ak'] for a in A); adp = sum(FA[t][a]['adp'] for a in A)
    pin = {KI: st['pin'][KI] + cair[KI] - angs[KI], RK: st['pin'][RK] + rv}
    sl = st['sl'] + lb - dividen
    oci_ak = st['oci'] + oci
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + dt1
    liab = mkl + sum(pin.values()) + LS[t]['liab']
    ek = st['modal'] + setor_modal + sl + oci_ak
    R[t] = dict(neto_c=neto_c, porsi_int=porsi_int, internal=internal, pd_samp=pd_samp, pend=pend, hpp=hpp, dasar_c=dasar_c,
                kg_c=kg_c, kirim=kirim, komisi=komisi, promosi=promosi, listing=listing, jual_engine=jual_engine, piut=piut,
                ckpn=ckpn, ckpn0=sum(st['ckpn'].values()), piut0=sum(st['piut'].values()), bck=bck, peny_jual=peny_jual,
                bj=bj, ga=ga, ga_tot=ga_tot, peny_umum=peny_umum, imbal=imbal, jasa=jasa, bu=bu, laba_lepas=laba_lepas,
                lain_in=lain_in, lain=lain, ebit=ebit, peny_reg=peny_reg, peny_tot=peny_tot, ebitda=ebit + peny_tot,
                bunga=bunga, pdpt_bunga=pdpt_bunga, keu=keu, lsp=lsp, pkp=pkp, pph_ytd=pph_ytd, pph=pph, pajak_tg=pajak_tg,
                lb=lb, ppn_k=ppn_k, beli_bersih=beli_bersih, ovh_tunai=ovh_tunai, dasar_lain=dasar_lain, capex=capex,
                ppn_m=ppn_m, setor=setor, ppn_awal=st['ppn'], ppn_akhir=ppn_akhir, pph_awal=st['pph'], pph_akhir=pph_akhir,
                pph25=pph25, ub=ub, ul=ul, akr=akr, imb=imb, imb0=st['imb'], pesangon=pesangon, pers=pers, thr=thr, bon=bon,
                ug=ug, ubp=ubp, mka=mka, mkl=mkl, mka0=prev['mka'], mkl0=prev['mkl'], op=op, hasil=hasil, inv=inv,
                fin0=fin0, kas_pre=kas_pre, rv=rv, fin=fin, kas0=st['kas'], kas=kas, kas_langsung=kas_langsung,
                fa_h=fa_h, fa_ak=fa_ak, adp=adp, pin=pin, pin0=dict(st['pin']), sl=sl, sl0=st['sl'], dividen=dividen,
                aset=aset, liab=liab, ek=ek, oci=oci, oci_ak=oci_ak, rou=LS[t]['rou'], liab_sewa=LS[t]['liab'],
                prepaid=PP[t]['akhir'], dt=dt1, sdm_kas=sdm_kas, modal=st['modal'] + setor_modal)
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, pin=pin, sl=sl,
              oci=oci_ak, dt=dt1, modal=st['modal'] + setor_modal,
              ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K})
    prev = dict(mka=mka, mkl=mkl)

# ------------------------------------------------------------------ pemeriksaan sendiri
def periksa():
    out = []
    out.append(('awal', 'tb_awal berjumlah nol', sum(TB0.values())))
    out.append(('awal', 'neraca pembuka aset - liab - ekuitas', OPEN['aset'] - OPEN['liab'] - S0('L1.13.MODAL') - S0('L1.13.SALDO_LABA') - S0('L1.13.AKUM_OCI')))
    for t in T:
        x = R[t]; e3 = E3[t]; e4 = E4[t]
        out.append((t, 'aset - liab - ekuitas', x['aset'] - x['liab'] - x['ek']))
        out.append((t, 'kas tidak langsung - kas langsung', x['kas'] - x['kas_langsung']))
        out.append((t, 'kas awal + arus kas bersih - kas akhir', x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']))
        # E3
        out.append((t, 'E3 kredit ikutan - nilai masuk persediaan ikutan', sum(KREDIT[t].values()) - sum(IK[t][b]['masuk'] for b in B3)))
        out.append((t, 'E3 pool dasar - (alokasi + menganggur)', sum(e3['pool'].values()) - sum(e3['co'][p]['ovh_alok'] for p in P3) - e3['idle']))
        out.append((t, 'E3 gerak - alokasi gerak', e3['gerak_tot'] - sum(e3['co'][p]['ovh_gerak'] for p in P3)))
        out.append((t, 'E3 SDM langsung porsi E3 - upah produk', e3['upah_tot'] - sum(e3['co'][p]['upah'] for p in P3)))
        for p in P3:
            r_ = PR[t][p]
            out.append((t, f'E3 mutasi stok jadi {p}', r_['awal'] + r_['prod'] - r_['jual'] - r_['hapus'] - r_['akhir']))
        for m in M3:
            h = BH3[t][m]
            out.append((t, f'E3 mutasi bahan Rp {m}', h['sv'] + h['beli_rp'] - h['use_rp'] - h['ev']))
        # E4
        out.append((t, 'E4 pool dasar - (alokasi + menganggur)', sum(e4['pool'].values()) - sum(e4['co'][h]['ovh_alok'] for h in H) - e4['idle']))
        out.append((t, 'E4 gerak - alokasi gerak', e4['gerak_tot'] - sum(e4['co'][h]['ovh_gerak'] for h in H)))
        out.append((t, 'E4 SDM langsung porsi E4 - upah kohort', e4['upah_tot'] - sum(e4['co'][h]['upah'] for h in H)))
        out.append((t, 'biaya bersama: porsi E3 + porsi E4 - 1', PB3 + PB4 - 1))
        for h in H:
            c = e4['co'][h]; x_ = POP[t][h]
            out.append((t, f'E4 aset biologis menutup {h}', c['tersedia'] - c['mati_rp'] - c['panen_rp'] - c['bio1']))
            out.append((t, f'E4 bio = populasi akhir x biaya per ekor {h}', c['bio1'] - x_['pop1'] * c['cpe']))
        for p in P4:
            hp = e4['hp'][p]
            out.append((t, f'E4 mutasi persediaan hasil Rp {p}', hp['v0'] + hp['rpm'] - hp['hpp'] - hp['susut_rp'] - hp['v1']))
            out.append((t, f'E4 porsi kanal menutup {p}', sum(hp['kanal'][c]['vol'] for c in C4) - hp['jual']))
        # transfer antar-engine (memo, K-242): kg dan Rp
        out.append((t, 'transfer kg udang E4 - E3', e4['hp'][UDANG4]['kanal'][CINT]['vol'] - BH3[t]['udang segar tambak sendiri']['beli']))
        out.append((t, 'transfer kg ikan E4 - E3', e4['hp'][IKAN4]['kanal'][CINT]['vol'] - BH3[t]['ikan segar tambak sendiri']['beli']))
        out.append((t, 'transfer Rp E4 - E3', e4['internal'] - e3['beli_own']))
    return out

if __name__ == '__main__':
    for t in T:
        x = R[t]; c3 = CAP3[t]; k4 = KAP4[t]
        print('==', t, 'hk', HK[t], 'IINF', float(IINF[t]), 'IUPAH', float(IUPAH[t]))
        print(' E3 prod', {p[:18]: round(float(PR[t][p]['prod'])) for p in P3})
        print(' E3 util', {s[:10]: round(float(c3['util'][s]), 4) for s in S3}, 'fs', round(float(c3['fs']), 6), 'buka', {s[:10]: int(v) for s, v in c3['buka'].items()})
        print(' E3 upvar', rnd(c3['upvar']), 'shift', rnd(c3['shift_tot']))
        print(' E4 util', round(float(k4['util']), 4), 'fs', round(float(k4['fs']), 6), 'kurang', {s: round(float(v), 2) for s, v in k4['kurang'].items()}, 'upah', rnd(k4['upah']))
        for h in H:
            p_ = POP[t][h]; c = E4[t]['co'][h]
            print('  ', h, 'masuk', round(float(p_['masuk'])), 'pop1', round(float(p_['pop1']), 2), 'eh', round(float(p_['eh'])),
                  'bobot', float(p_['bobot']), 'panen_kg', round(float(p_['panen_kg']), 2), 'biaya', rnd(c['biaya']), 'bio1', rnd(c['bio1']), 'mati', rnd(c['mati_rp']))
        for p in P4:
            hp = E4[t]['hp'][p]
            print('  ', p, 'kgm', round(float(hp['kgm']), 2), 'jual', round(float(hp['jual']), 2), 'avg', round(float(hp['avg']), 4), 'v1', rnd(hp['v1']))
        print('  transfer kg', {m: (round(float(E4[t]['hp'][OWN3[m]]['kanal'][CINT]['vol']), 6), round(float(BH3[t][m]['beli']), 6)) for m in OWN3})
        print(' pend', rnd(x['pend']), 'hpp', rnd(x['hpp']), 'bj', rnd(x['bj']), 'bu', rnd(x['bu']), 'ebit', rnd(x['ebit']), 'lb', rnd(x['lb']))
        print(' kas', rnd(x['kas']), 'op', rnd(x['op']), 'rv', rnd(x['rv']), 'ppn', rnd(x['ppn_akhir']), 'pph', rnd(x['pph_akhir']),
              'aset', rnd(x['aset']))
    bad = [(t, n, float(v)) for t, n, v in periksa() if abs(v) > F(1, 10**6)]
    print('periksa: selisih > 1e-6 =', bad)
