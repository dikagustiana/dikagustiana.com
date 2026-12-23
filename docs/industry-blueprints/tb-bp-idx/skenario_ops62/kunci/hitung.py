# Hitung tangan KUNCI OPS-62 (penyusun kunci), langsung dari KEBIJAKAN.md OPS-62 dan masukan/ apa adanya.
# Tidak membaca registry, mesin, atau hasil. Presisi penuh (Fraction); pembulatan hanya saat menulis.
import csv
from fractions import Fraction as F

OUT = '/home/claude/backtest/OPS-62'
MAS = OUT + '/masukan'
NOL = F(0)

def baca(f):
    with open(MAS + '/' + f, encoding='utf-8') as h: return list(csv.DictReader(h))
def kunci_ix(s): return frozenset(tuple(x.split('=', 1)) for x in s.split('|')) if s else frozenset()

ISI, DIPAKAI = {}, set()
for r in baca('isian.csv'): ISI[(r['id'], kunci_ix(r['indeks']), r['periode'])] = r['nilai']
def mentah(id_, t_=None, /, **d):
    k = frozenset(d.items())
    for p in (t_, "*"):
        if (id_, k, p) in ISI:
            DIPAKAI.add((id_, k, p)); return ISI[(id_, k, p)]
    return None
def g(id_, t_=None, /, **d):               # kosong = nol (K-04)
    v = mentah(id_, t_, **d); return F(v) if v not in (None, '') else NOL
def L3(n): return 'L3.OPS62.' + n
def E5(n): return 'L2.E5.' + n
def E6(n): return 'L2.E6.' + n

SAL = {(r['id'], kunci_ix(r['indeks'])): F(r['nilai']) for r in baca('saldo_awal.csv')}
def s0(id_, **d): return SAL.get((id_, frozenset(d.items())), NOL)
TB0 = {r['akun']: F(r['nilai']) for r in baca('tb_awal.csv')}
PER = baca('periode.csv')
T = [r['periode'] for r in PER]; DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
assert all(r['status'] == 'BP' for r in PER)
ANG, ATR = {}, {}
for r in baca('anggota.csv'):
    ANG.setdefault((r['lingkup'], r['dimensi']), []).append(r['anggota'])
    ATR[(r['lingkup'], r['dimensi'], r['anggota'])] = dict(x.split('=') for x in r['atribut'].split(';')) if r['atribut'] else {}
C = ANG[('L1', 'c')]; UM, BB, MT = C
TJ = ANG[('E5', 't')]; TIM, SOR = TJ
Q = ANG[('E5', 'q')]; M5 = ANG[('E5', 'm')]; EN = ANG[('E5', 'j')]; KW = ANG[('E5', 'o')]; G5 = ANG[('E5', 'g')]
VV = ANG[('E6', 'v')]; TU, TK = VV; M6 = ANG[('E6', 'm')]; BBM, BAN = M6; G6 = ANG[('E6', 'g')]
K = ANG[('L1', 'k')]; A = ANG[('L1', 'a')]; FAS = ANG[('L1', 'f')]; SW = ANG[('L1', 'l')][0]; DEPT = ANG[('L1', 'd')][0]
KI, RK = FAS

def mi(ym): y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
def nx(i): return T[min(i + 1, len(T) - 1)]                                   # K-03
def jml(d): return sum(d.values(), NOL)
def rnd(x):
    x = F(x); return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())

# ---------------------------------------------------------------- K-05, K-07 (skenario K-08 kosong: faktor 1)
assert not any(k[0].startswith('L1.17.') for k in ISI)
IINF, IUPAH, HK = {}, {}, {}
a = b = F(1)
for t in T:
    a *= 1 + g('L1.1.INFLASI', t); b *= 1 + g('L1.1.NAIK_UPAH', t); IINF[t], IUPAH[t] = a, b
    HK[t] = DAYS[t] - g('L1.1.HARI_LIBUR', t)

# ---------------------------------------------------------------- C.1 kapasitas, ton (K-20..K-23a)
V = {}
for t in T:
    unit = {j: g(L3('UNIT_JALUR'), t, t=j) for j in TJ}
    hop = {j: DAYS[t] - g(L3('HARI_JALUR_HENTI'), t, t=j) for j in TJ}
    kap = {j: unit[j] * hop[j] * g(L3('TON_PER_JALUR_HARI'), t, t=j) for j in TJ}
    luas = {j: unit[j] * g(E5('LUAS_UNIT'), t, t=j) for j in TJ}
    minta = {(j, c): g(L3('TON_DITERIMA'), t, t=j, c=c) * (1 - g(L3('TOLAK_PCT'), t, t=j, c=c)) for j in TJ for c in C}
    olah = {}
    for j in TJ:
        tot = sum(minta[(j, c)] for c in C)
        f_ = F(1) if tot <= kap[j] else kap[j] / tot
        for c in C: olah[(j, c)] = minta[(j, c)] * f_
    olah_t = {j: sum(olah[(j, c)] for c in C) for j in TJ}
    tagih = {(j, c): max(olah[(j, c)], g(E5('MIN_TAGIH'), t, t=j, c=c)) for j in TJ for c in C}
    tagih_c = {c: sum(tagih[(j, c)] for j in TJ) for c in C}
    okup = jml(olah_t) / jml(kap)
    vol = {(q, c): sum(olah[(j, c)] * g(L3('INTENSITAS_TAGIHAN'), t, q=q, t=j) for j in TJ) for q in Q for c in C}
    jo = {j: olah_t[j] * g(L3('JAM_ORANG_JALUR'), t, t=j) for j in TJ}
    ja = {j: olah_t[j] * g(L3('JAM_ALAT_JALUR'), t, t=j) for j in TJ}
    fs5 = min(F(1), okup / g(L3('UTIL_NORMAL'), t))
    # K-19c 1..3
    timbun = g(L3('PORSI_TIMBUN'), t) * olah_t[TIM] + g(L3('RESIDU_SORTIR_PCT'), t) * olah_t[SOR]
    m3 = timbun / g(L3('KEPADATAN_URUG'), t)
    sisih = g(L3('ESTIMASI_PENUTUPAN'), t) * m3 / g(L3('KAPASITAS_URUG_TOTAL'), t)
    # K-150, K-110
    trip = {}
    for v in VV:
        for c in C:
            mu = g(L3('MUATAN_TON_TRIP'), t, v=v, c=c)
            trip[(v, c)] = g(L3('PORSI_ANGKUT'), t, v=v, c=c) * tagih_c[c] / mu if mu else NOL
    pihak3 = {k: trip[k] * g(L3('PORSI_SUBKON_ANGKUT'), t, v=k[0], c=k[1]) for k in trip}
    sendiri = {k: trip[k] - pihak3[k] for k in trip}
    V[t] = dict(unit=unit, hop=hop, kap=kap, luas=luas, minta=minta, olah=olah, olah_t=olah_t, tagih=tagih, tagih_c=tagih_c, okup=okup,
                vol=vol, jo=jo, ja=ja, fs5=fs5, timbun=timbun, m3=m3, sisih=sisih, trip=trip, pihak3=pihak3, sendiri=sendiri)

# ---------------------------------------------------------------- C.2 armada (K-111..K-113)
akhir = {v: s0(E6('UNIT_AKHIR'), v=v) for v in VV}
for t in T:
    x = V[t]
    x['truk'] = dict(akhir)
    akhir = {v: akhir[v] + g(L3('UNIT_BARU'), t, v=v) - g(E6('UNIT_LEPAS'), t, v=v) for v in VV}
    x['truk_akhir'] = dict(akhir)
    x['hsiap'] = {v: HK[t] + g(L3('HARI_LIBUR_ANGKUT'), t, v=v) - g(L3('HARI_SERVIS'), t, v=v) for v in VV}
    x['uhs'] = {v: x['truk'][v] * x['hsiap'][v] for v in VV}
    x['awak'] = {v: x['truk'][v] * g(L3('AWAK_PER_UNIT'), t, v=v) for v in VV}
    x['ohs'] = {v: x['awak'][v] * x['hsiap'][v] for v in VV}
    x['pakai_uh'] = {v: sum(x['sendiri'][(v, c)] for c in C) / g(L3('TRIP_PER_UNIT_HARI'), t, v=v) for v in VV}
    x['util'] = jml(x['pakai_uh']) / jml(x['uhs'])
    x['fs6'] = min(F(1), x['util'] / g(L3('KAP_NORMAL_ARMADA'), t))
    x['kmm'] = {v: sum(x['sendiri'][(v, c)] * g(L3('KM_PER_TRIP'), t, v=v, c=c) for c in C) for v in VV}
    x['km'] = {v: x['kmm'][v] / (1 - g(L3('KOSONG_KM_PCT'), t, v=v)) for v in VV}

# ---------------------------------------------------------------- D bahan (K-24..K-27, K-117..K-119)
def putar(m, st_id, sal_id, pakai, hari, harga):
    sq, sv = s0(st_id, m=m), s0(sal_id, m=m); out = {}
    for i, t in enumerate(T):
        use, un = pakai[t], pakai[nx(i)]
        target = un * hari(t) / DAYS[t]
        beli = max(NOL, use + target - sq); h = harga(t); brp = beli * h
        avg = (sv + brp) / (sq + beli)
        out[t] = dict(sq=sq, sv=sv, use=use, un=un, target=target, beli=beli, h=h, brp=brp, avg=avg, urp=use * avg,
                      eq=sq + beli - use, ev=sv + brp - use * avg)
        sq, sv = out[t]['eq'], out[t]['ev']
    return out
U5 = {t: {(j, m): V[t]['olah_t'][j] * g(L3('PAKAI_BAHAN_TON'), t, t=j, m=m) for j in TJ for m in M5} for t in T}
BH5 = {m: putar(m, E5('STOK_UNIT'), E5('SALDO_BAHAN'), {t: sum(U5[t][(j, m)] for j in TJ) for t in T},
                lambda t, m=m: g(L3('STOK_BAHAN_OLAH'), t, m=m), lambda t, m=m: g(L3('HARGA_BAHAN_OLAH'), t, m=m)) for m in M5}
STD = {BBM: L3('LITER_PER_KM'), BAN: L3('BAN_PER_KM')}; HRG6 = {BBM: L3('HARGA_BBM'), BAN: L3('HARGA_BAN')}
U6 = {t: {(v, m): V[t]['km'][v] * g(STD[m], t, v=v) * (1 + g(E6('SELISIH_PAKAI'), t, m=m)) for v in VV for m in M6} for t in T}
BH6 = {m: putar(m, E6('STOK_UNIT'), E6('SALDO_BAHAN'), {t: sum(U6[t][(v, m)] for v in VV) for t in T},
                lambda t, m=m: g(L3('STOK_INPUT_ARMADA'), t, m=m), lambda t, m=m: g(HRG6[m], t)) for m in M6}

# ---------------------------------------------------------------- I, J: register, sewa, dibayar di muka (K-60..K-65)
FA = {t: {} for t in T}; TUJ = {a_: ATR[('L1', 'a', a_)]['L1.11.TUJUAN'] for a_ in A}
for a_ in A:
    umur, sisa = g('L1.11.UMUR', a=a_), g('L1.11.NILAI_SISA', a=a_)
    tgl = mentah('L1.11.TGL', a=a_) or None; siap = mentah('L1.11.BULAN_SIAP', a=a_); lepas = mentah('L1.11.BULAN_LEPAS', a=a_)
    assert mentah('L1.11.TUJUAN', a=a_) == TUJ[a_]
    h, ak, adp = s0('L1.11.HARGA', a=a_), s0('L1.11.AKUM', a=a_), s0('L1.11.ADP', a=a_)
    assert h == g('L1.11.HARGA_AWAL', a=a_) and ak == g('L1.11.AKUM_AWAL', a=a_)
    for t in T:
        d = dict(h0=h, ak0=ak, adp0=adp, capex=g('L1.11.CAPEX', t, a=a_), peny=NOL, hasil=g('L1.11.HASIL_JUAL', t, a=a_), laba=NOL)
        adp += d['capex']
        if siap == t: h += adp; adp = NOL
        if lepas == t: d['laba'] = d['hasil'] - (h - ak); h = ak = NOL
        elif h > 0:
            mulai = mi(tgl or siap)
            if mulai <= mi(t) < mulai + umur: d['peny'] = (h - sisa) / umur; ak += d['peny']
        d.update(h=h, ak=ak, adp=adp); FA[t][a_] = d
def peny(t, tuj): return sum((FA[t][a_]['peny'] for a_ in A if TUJ[a_] == tuj), NOL)

r_ = g('L1.12.DISKONTO', l=SW) / 12; masa = int(g('L1.12.MASA_SEWA', l=SW)); mulai = mentah('L1.12.MULAI_SEWA', l=SW)
assert ATR[('L1', 'l', SW)]['L1.12.TUJUAN_SEWA'] == 'PABRIK'
pv = g('L1.12.BAYAR_SEWA', mulai, l=SW) * sum(1 / (1 + r_) ** n for n in range(masa))     # anuitas di muka
LS, li, ro = {}, NOL, NOL
for t in T:
    d = dict(liab0=li, tambah=NOL, bunga=NOL, bayar=NOL, peny=NOL)
    if mi(mulai) <= mi(t) < mi(mulai) + masa:
        if t == mulai: d['tambah'] = pv; li += pv; ro += pv
        else: d['bunga'] = li * r_; li += d['bunga']
        d['bayar'] = g('L1.12.BAYAR_SEWA', t, l=SW); li -= d['bayar']; d['peny'] = pv / masa; ro -= d['peny']
    d.update(liab=li, rou=ro, pokok=d['bayar'] - d['bunga']); LS[t] = d
PP, pre, pre0, mm = {}, s0('L1.12.PREPAID_SALDO'), s0('L1.12.PREPAID_SALDO'), g('L1.12.MASA_MANFAAT')
for i, t in enumerate(T):
    am = pre0 / mm if i < mm else NOL
    for u in T[:i + 1]:
        if i - T.index(u) < mm: am += g('L1.12.PREPAID_BAYAR', u) / mm
    by = g('L1.12.PREPAID_BAYAR', t); PP[t] = dict(awal=pre, bayar=by, amort=am, akhir=pre + by - am); pre = PP[t]['akhir']

# ---------------------------------------------------------------- H SDM (K-50..K-58)
SD, UH = {t: {} for t in T}, {}
thr0 = {k: s0('L1.9.UTANG_THR', k=k) for k in K}; bon0 = {k: s0('L1.9.UTANG_BONUS', k=k) for k in K}
def batas(id_, x): v = mentah(id_); return min(x, F(v)) if v else x
for t in T:
    x = V[t]; tj = g('L1.9.TARIF_JAM_HARIAN', t)
    uv5 = sum((x['jo'][j] for j in TJ if ATR[('E5', 't', j)]['L2.E5.BASIS_UPAH'] == 'JAM'), NOL) * tj * IUPAH[t]
    uv6 = sum(x['sendiri'][(v, c)] * (g(E6('JAM_ORANG_LAYANAN'), t, v=v, c=c) * tj + g(L3('PREMI_LEMBUR_TRIP'), t, v=v, c=c))
              for v in VV for c in C) * IUPAH[t]
    UH[t] = dict(e5=uv5, e6=uv6); bln = int(t[-2:])
    for k in K:
        hc = g('L1.9.HC_DASAR', t, k=k); ds = (g('L1.9.GAJI_POKOK', t, k=k) + g('L1.9.TUNJANGAN', t, k=k)) * IUPAH[t]
        d = dict(hc=hc, dasar=ds, gaji=hc * ds * (1 + g('L1.9.LEMBUR_PCT', t, k=k)), uh=uv5 + uv6 if k == 'LANGSUNG' else NOL,
                 thr=hc * ds * g('L1.9.FAKTOR_THR', t, k=k) / 12, bon=hc * ds * g('L1.9.FAKTOR_BONUS', t, k=k) / 12)
        for p in ('KES', 'JHT', 'JKK', 'JKM', 'JP'): d[p] = hc * batas('L1.9.BATAS_' + p, ds) * g('L1.9.TARIF_' + p, t)
        d['bpjs'] = d['KES'] + d['JHT'] + d['JKK'] + d['JKM'] + d['JP']
        d['tot'] = d['gaji'] + d['uh'] + d['thr'] + d['bon'] + d['bpjs']
        d['thr_bayar'] = thr0[k] + d['thr'] if bln == g('L1.9.BULAN_THR') else NOL
        d['bon_bayar'] = bon0[k] + d['bon'] if bln == g('L1.9.BULAN_BONUS') else NOL
        thr0[k] += d['thr'] - d['thr_bayar']; bon0[k] += d['bon'] - d['bon_bayar']
        d.update(thr_ak=thr0[k], bon_ak=bon0[k], ug=(d['gaji'] + d['uh']) * g('L1.9.HARI_BAYAR_GAJI', t) / DAYS[t],
                 ub=d['bpjs'] * g('L1.9.HARI_BAYAR_BPJS', t) / DAYS[t])
        SD[t][k] = d

# ---------------------------------------------------------------- D.2 beban operasi armada (K-120..K-125)
AR = {}
dk = {v: s0(E6('DOCKING_SALDO'), v=v) for v in VV}; dk0 = dict(dk); dkbuka = dict(dk)
nb = {v: s0(E6('ASET_UNIT_SALDO'), v=v) for v in VV}; nb0 = dict(nb); nbbuka = dict(nb)
kl = {v: s0(E6('UNIT_KELOLA'), v=v) for v in VV}
dasar = dict(nb0); bruto = {v: NOL for v in VV}; potong = {v: NOL for v in VV}      # K-124 rev 10: dasar pembuka, perolehan baru yang masih dimiliki, potongan cicilan
for i, t in enumerate(T):
    x, I = V[t], IINF[t]; d = {}
    d['uj'] = {v: sum(x['sendiri'][(v, c)] * g(L3('UANG_JALAN_TRIP'), t, v=v, c=c) for c in C) * I for v in VV}
    d['rute'] = {v: sum(x['sendiri'][(v, c)] * g(L3('RETRIBUSI_TRIP'), t, v=v, c=c) for c in C) * I for v in VV}
    d['vendor'] = {v: sum(x['pihak3'][(v, c)] * g(L3('TARIF_VENDOR_TRIP'), t, v=v, c=c) for c in C) for v in VV}
    d['kasbon'] = jml(d['uj']) * g(E6('HARI_KASBON'), t) / DAYS[t]
    d['servis'] = {v: (x['km'][v] * g(L3('SERVIS_PER_KM'), t, v=v) + x['truk'][v] * g(L3('SERVIS_BULANAN'), t, v=v)) * I for v in VV}
    d['darurat'] = {v: g(E6('DARURAT'), t, v=v) for v in VV}
    d['klaim'] = sum(d['darurat'][v] * g(E6('KLAIM_PULIH_PCT'), t, v=v) for v in VV)
    # K-122 rev 11: klaim bulan itu (paling banyak sebesar klaimnya) + sisa klaim bulan lalu yang belum cair
    hk = g(E6('HARI_KLAIM'), t); d['pk_ini'] = d['klaim'] * min(F(1), hk / DAYS[t])
    d['pk_lalu'] = AR[T[i - 1]]['klaim'] * min(F(1), max(NOL, hk - DAYS[t]) / DAYS[T[i - 1]]) if i else NOL
    d['piut_klaim'] = d['pk_ini'] + d['pk_lalu']
    # docking K-123
    d['dock0'] = dict(dk); d['dock_bayar'] = {v: g(E6('DOCKING_BAYAR'), t, v=v) for v in VV}; d['dock_am'] = {}
    d['dock_am_buka'], d['dock_am_baru'] = {}, {}
    for v in VV:
        su = mentah(E6('DOCKING_SISA_UMUR'), t, v=v)
        ab = min(dk0[v] / F(su), dkbuka[v]) if su else NOL; dkbuka[v] -= ab
        an = NOL
        for u in T[:i + 1]:
            pb = g(E6('DOCKING_BAYAR'), u, v=v)
            if pb and i - T.index(u) < g(E6('INTERVAL_DOCKING'), u, v=v): an += pb / g(E6('INTERVAL_DOCKING'), u, v=v)
        d['dock_am_buka'][v], d['dock_am_baru'][v], d['dock_am'][v] = ab, an, ab + an
        dk[v] += d['dock_bayar'][v] - ab - an
    d['dock'] = dict(dk)
    # truk kelolaan K-124, K-125
    d['nb0'] = dict(nb); d['kelola0'] = dict(kl)
    d['beli'] = {v: g(L3('UNIT_BARU'), t, v=v) * g(L3('HARGA_UNIT_BARU'), t, v=v) for v in VV}
    d['lepas_u'] = {v: min(g(E6('UNIT_LEPAS_KELOLA'), t, v=v), kl[v]) for v in VV}
    d['lepas_nb'] = {v: d['lepas_u'][v] * nb[v] / kl[v] if kl[v] else NOL for v in VV}
    d['lepas_kas'] = {v: d['lepas_u'][v] * g(E6('HASIL_LEPAS_UNIT'), t, v=v) for v in VV}
    d['lepas_laba'] = {v: d['lepas_kas'][v] - d['lepas_nb'][v] for v in VV}
    d['porsi'] = {v: d['lepas_u'][v] / kl[v] if kl[v] else NOL for v in VV}; d['dasar'] = {}
    d['peny_buka'], d['peny_baru'], d['peny'] = {}, {}, {}
    for v in VV:
        su = mentah(E6('UNIT_SISA_UMUR'), t, v=v)
        dasar[v] *= 1 - d['porsi'][v]; nbbuka[v] *= 1 - d['porsi'][v]; d['dasar'][v] = dasar[v]
        pb = min(dasar[v] / F(su), nbbuka[v], nb[v] - d['lepas_nb'][v]) if su else NOL; nbbuka[v] -= pb
        pn = NOL
        for u in T[:i + 1]:
            bl = g(L3('UNIT_BARU'), u, v=v) * g(L3('HARGA_UNIT_BARU'), u, v=v)
            if bl and i - T.index(u) < g(L3('UMUR_UNIT_BARU'), u, v=v): pn += bl / g(L3('UMUR_UNIT_BARU'), u, v=v)
        ikut = d['porsi'][v] * bruto[v]; bruto[v] += d['beli'][v] - ikut                # perolehan baru yang ikut dilepas
        if ikut: potong[v] += ikut / g(L3('UMUR_UNIT_BARU'), t, v=v)
        pn = min(max(NOL, pn - potong[v]), nb[v] - d['lepas_nb'][v] + d['beli'][v] - pb)
        d['peny_buka'][v], d['peny_baru'][v], d['peny'][v] = pb, pn, pb + pn
        nb[v] += d['beli'][v] - pb - pn - d['lepas_nb'][v]; kl[v] += g(L3('UNIT_BARU'), t, v=v) - d['lepas_u'][v]
    d['nb'] = dict(nb); d['kelola'] = dict(kl)
    AR[t] = d

# ---------------------------------------------------------------- E pool dan beban pokok (K-28..K-38, K-129..K-138)
P5, P6 = g(L3('PORSI_BERSAMA_E5')), g(L3('PORSI_BERSAMA_E6'))
DAS5 = dict(zip(G5[3:], [L3('LISTRIK_FASILITAS'), E5('POOL_AIR_DASAR'), L3('PEML_ALAT_FASILITAS'), L3('PEML_AREA'), L3('KOREKTIF_LINDI'),
                         L3('PEMANTAUAN_LINGKUNGAN'), L3('ASURANSI_FASILITAS')]))
BAS5 = dict(zip(G5, ['jo', 'jo', 'ja', 'ja', 'ton', 'ja', 'luas', 'luas', 'ton', 'ja']))
TRF5 = {G5[3]: E5('POOL_LISTRIK_TARIF'), G5[4]: E5('POOL_AIR_TARIF'), G5[5]: E5('POOL_PEML_ALAT_TARIF')}
BAS6 = dict(zip(G6, ['ohs', 'ohs', 'uhs', 'uhs', 'uhs', 'uhs', 'uhs', 'uhs', 'ohs']))
TRF6 = {G6[5]: E6('POOL_BENGKEL_TARIF'), G6[7]: E6('POOL_UTILITAS_TARIF')}
def alokasi(pool, var_id, fs, basis, bas_of, anggota, t):
    var = {p: pool[p] * g(var_id, t, g=p) for p in pool}; tet = {p: pool[p] - var[p] for p in pool}
    srp = {p: tet[p] * fs for p in pool}; idle = sum(tet[p] - srp[p] for p in pool)
    al = {(p, z): (var[p] + srp[p]) * basis[bas_of[p]][z] / jml(basis[bas_of[p]]) for p in pool for z in anggota}
    return dict(var=var, tet=tet, srp=srp, idle=idle, al=al)
CO = {}
for t in T:
    I, x, d = IINF[t], V[t], AR[t]
    bersama_peny = peny(t, 'PABRIK') + LS[t]['peny']
    bs = [SD[t]['TIDAK_LANGSUNG']['tot'], SD[t]['STAF_PABRIK']['tot'], bersama_peny]; lg = SD[t]['LANGSUNG']['tot']
    # E5
    basis5 = dict(jo=x['jo'], ja=x['ja'], ton=x['olah_t'], luas=x['luas'])
    pool5 = {G5[n]: bs[n] * P5 for n in range(3)}
    for p in G5[3:]: pool5[p] = g(DAS5[p], t) * I
    grk5 = {p: g(TRF5[p], t) * jml(basis5[BAS5[p]]) * I for p in TRF5}
    a5 = alokasi(pool5, E5('POOL_VAR_PCT'), x['fs5'], basis5, BAS5, TJ, t)
    ovg5 = {j: sum(grk5[p] * basis5[BAS5[p]][j] / jml(basis5[BAS5[p]]) for p in TRF5) for j in TJ}
    ov5 = {j: sum(a5['al'][(p, j)] for p in G5) + ovg5[j] for j in TJ}
    en5 = {j: x['olah_t'][j] * sum(g(E5('ENERGI_UNIT'), t, t=j, j=e) * g(E5('HARGA_ENERGI'), t, j=e) for e in EN) * I for j in TJ}
    up5 = {j: lg * P5 * x['jo'][j] / jml(x['jo']) for j in TJ}
    bh5 = {j: sum(U5[t][(j, m)] * BH5[m][t]['avg'] for m in M5) for j in TJ}
    hpp5 = {j: bh5[j] + up5[j] + en5[j] + ov5[j] for j in TJ}
    tot5 = jml(hpp5) + a5['idle'] + x['sisih']
    tunai5 = sum(pool5[p] for p in G5[3:]) + jml(grk5) + jml(en5)
    # E6
    basis6 = dict(ohs=x['ohs'], uhs=x['uhs'])
    pool6 = {G6[n]: bs[n] * P6 for n in range(3)}
    pool6[G6[3]] = sum(x['truk'][v] * g(L3('ASURANSI_ARMADA'), t, v=v) for v in VV) / 12 * I
    for p, id_ in zip(G6[4:], [L3('IZIN_UJI_ARMADA'), L3('BENGKEL_ARMADA'), E6('POOL_TELEMATIKA_DASAR'), E6('POOL_UTILITAS_DASAR'), E6('POOL_RT_DASAR')]):
        pool6[p] = g(id_, t) * I
    grk6 = {p: g(TRF6[p], t) * jml(x['uhs']) * I for p in TRF6}
    a6 = alokasi(pool6, E6('POOL_VAR_PCT'), x['fs6'], basis6, BAS6, VV, t)
    ov6 = {v: sum(a6['al'][(p, v)] for p in G6) + jml(grk6) * x['uhs'][v] / jml(x['uhs']) for v in VV}
    up6 = {v: lg * P6 * x['awak'][v] / jml(x['awak']) for v in VV}
    bh6 = {(v, m): U6[t][(v, m)] * BH6[m][t]['avg'] for v in VV for m in M6}
    hpp6 = {v: up6[v] + bh6[(v, BBM)] + bh6[(v, BAN)] + d['servis'][v] + d['darurat'][v] + d['uj'][v] + d['rute'][v] + d['vendor'][v]
            + d['dock_am'][v] + d['peny'][v] + ov6[v] for v in VV}
    tot6 = jml(hpp6) + a6['idle']
    tunai6 = sum(pool6[p] for p in G6[3:]) + jml(grk6) + sum(jml(d[k]) for k in ('servis', 'rute', 'vendor', 'darurat'))   # K-138 rev 10: tanpa uang jalan
    CO[t] = dict(bersama_peny=bersama_peny, pool5=pool5, grk5=grk5, a5=a5, ovg5=ovg5, ov5=ov5, en5=en5, up5=up5, bh5=bh5, hpp5=hpp5, tot5=tot5,
                 tunai5=tunai5, pool6=pool6, grk6=grk6, a6=a6, ov6=ov6, up6=up6, bh6=bh6, hpp6=hpp6, tot6=tot6, tunai6=tunai6,
                 bagian5=(lg + sum(bs)) * P5, bagian6=(lg + sum(bs)) * P6)

# ---------------------------------------------------------------- B, F, G, K..N
GA = {'SEWA_KANTOR': 'GA_SEWA_KANTOR', 'UTIL_KANTOR': 'GA_UTIL_KANTOR', 'KOMUNIKASI': 'GA_KOMUNIKASI', 'ATK': 'GA_ATK', 'PERJALANAN': 'GA_PERJALANAN',
      'PROFESIONAL': 'GA_PROFESIONAL', 'IZIN': 'GA_IZIN', 'ASURANSI': 'GA_ASURANSI', 'TI': 'GA_TI', 'PEML_KANTOR': 'GA_PEML_KANTOR',
      'REPRESENTASI': 'GA_REPRESENTASI', 'SUMBANGAN': 'GA_SUMBANGAN', 'BANK': 'GA_BANK', 'LAIN_UMUM': 'GA_LAIN_UMUM'}
s = dict(kas=s0('L1.15.KAS'), piut={c: s0('L1.14.PIUTANG', c=c) for c in C}, ckpn={c: s0('L1.14.CKPN_SALDO', c=c) for c in C},
         um={c: s0(E5('SALDO_MUKA'), c=c) for c in C}, dep={c: s0(E5('SALDO_DEPOSIT'), c=c) for c in C},
         pung={c: s0(E5('SALDO_PUNGUT'), c=c) for c in C}, akt={c: s0(E5('ASET_KONTRAK'), c=c) for c in C},
         prv={o: s0(E5('SALDO_PROVISI'), o=o) for o in KW}, kasbon=s0(E6('KASBON_SALDO')), pklaim=s0(E6('PIUTANG_KLAIM')),
         pers=sum(s0(E5('SALDO_BAHAN'), m=m) for m in M5) + sum(s0(E6('SALDO_BAHAN'), m=m) for m in M6),
         akr=s0('L1.12.AKRUAL'), prov=s0('L1.12.PROVISI'), kd=s0('L1.12.KAS_DIBATASI_LAIN'), pre=s0('L1.12.PREPAID_SALDO'),
         ub=s0('L1.14.UTANG_BAHAN'), ul=s0('L1.14.UTANG_LAIN'), imb=s0('L1.9.LIAB_IMBALAN'), ppn=s0('L1.13.SALDO_PPN'), pph=s0('L1.13.UTANG_PPH'),
         dta=s0('L1.13.PAJAK_TANGGUHAN_SALDO'), modal=s0('L1.13.MODAL'), oci=s0('L1.13.AKUM_OCI'), sl=s0('L1.13.SALDO_LABA'),
         pj={f: s0('L1.12.PINJAMAN', f=f) for f in FAS}, ug=sum(s0('L1.9.UTANG_GAJI', k=k) for k in K), ubp=sum(s0('L1.9.UTANG_BPJS', k=k) for k in K),
         thr=sum(s0('L1.9.UTANG_THR', k=k) for k in K), bon=sum(s0('L1.9.UTANG_BONUS', k=k) for k in K), rou=NOL, lsewa=NOL, adp=NOL,
         kelola=sum(nb0.values()) + sum(dk0.values()), fa=sum(s0('L1.11.HARGA', a=a_) - s0('L1.11.AKUM', a=a_) for a_ in A))
def mk_aset(z): return jml(z['piut']) - jml(z['ckpn']) + z['pers'] + jml(z['akt']) + z['kasbon'] + z['pklaim'] + z['pre']
def mk_liab(z): return (z['ub'] + z['ul'] + z['akr'] + z['thr'] + z['ug'] + z['ubp'] + z['bon'] + z['imb'] + z['pph'] + z['ppn'] + z['prov']
                        + jml(z['um']) + jml(z['dep']) + jml(z['pung']) + jml(z['prv']))
def aset(z): return z['kas'] + mk_aset(z) + z['fa'] + z['adp'] + z['rou'] + z['kelola'] + z['dta'] + z['kd']
def liab(z): return mk_liab(z) + jml(z['pj']) + z['lsewa']
def ekui(z): return z['modal'] + z['sl'] + z['oci']
BUKA = dict(s)
tp = g('L1.13.TARIF_PPN'); pk = g('L1.13.PORSI_PPN_MASUKAN'); R = {}
lspk = kork = pphk = NOL
for i, t in enumerate(T):
    D, I, x, d, co, z = DAYS[t], IINF[t], V[t], AR[t], CO[t], {}
    r = {}
    r['kot'] = {k: x['tagih'][k] * g(L3('TARIF_TON'), t, t=k[0], c=k[1]) for k in x['tagih']}
    r['pot'] = {k: r['kot'][k] * g(L3('POTONGAN_KHUSUS_PCT'), t, t=k[0], c=k[1]) for k in r['kot']}
    r['kl'] = {k: (r['kot'][k] - r['pot'][k]) * g(L3('SENGKETA_PCT'), t, t=k[0], c=k[1]) for k in r['kot']}
    r['net'] = {k: r['kot'][k] - r['pot'][k] - r['kl'][k] for k in r['kot']}
    r['lay'] = {(q, c): x['vol'][(q, c)] * g(L3('TARIF_KOMPONEN'), t, q=q, c=c) for q in Q for c in C}
    r['ton_c'] = {c: sum(r['net'][(j, c)] for j in TJ) for c in C}
    r['neto'] = {c: r['ton_c'][c] + sum(r['lay'][(q, c)] for q in Q) for c in C}
    # K-18
    r['terima'] = {c: g(L3('PORSI_UANG_MUKA'), t, c=c) * sum(r['kot'][(j, c)] for j in TJ) for c in C}
    r['diakui'] = {c: NOL for c in C}
    for n, u in enumerate(T[:i + 1]):
        tr = r['terima'] if u == t else R[u]['terima']
        for c in C:
            ms = g(L3('MASA_UANG_MUKA'), u, c=c)
            if ms and i - n < ms: r['diakui'][c] += tr[c] / ms
    z['um'] = {c: s['um'][c] + r['terima'][c] - r['diakui'][c] for c in C}
    r['dt'] = {c: g(E5('DEPOSIT_TERIMA'), t, c=c) for c in C}; r['dkb'] = {c: g(E5('DEPOSIT_KEMBALI'), t, c=c) for c in C}
    r['dp'] = {c: g(E5('DEPOSIT_POTONG'), t, c=c) for c in C}
    z['dep'] = {c: s['dep'][c] + r['dt'][c] - r['dkb'][c] - r['dp'][c] for c in C}
    z['akt'] = {c: r['ton_c'][c] * g(L3('HARI_BELUM_BERNOTA'), t, c=c) / D for c in C}
    r['pungut'] = {c: g(L3('PUNGUT_TITIPAN'), t, c=c) * sum(r['kot'][(j, c)] - r['pot'][(j, c)] for j in TJ) for c in C}
    r['setor_p'] = dict(s['pung']); z['pung'] = {c: s['pung'][c] + r['pungut'][c] - r['setor_p'][c] for c in C}
    PU = KW[0]
    r['akresi'] = s['prv'][PU] * g(L3('DISKONTO_PENUTUPAN'), t) / 12; r['kerja'] = g(L3('PEKERJAAN_PENUTUPAN'), t)
    z['prv'] = {PU: s['prv'][PU] + x['sisih'] + r['akresi'] - r['kerja'], KW[1]: s['prv'][KW[1]]}
    r['sanksi'] = g(L3('HARI_SANKSI'), t) * g(L3('NILAI_SANKSI'), t)
    r['pend'] = jml(r['neto']); r['hpp'] = co['tot5'] + co['tot6']
    # M (K-90)
    r['dasar_piut'] = {c: r['neto'][c] - r['diakui'][c] for c in C}
    kena = {c: g('L1.13.PORSI_KENA_PPN', t, c=c) for c in C}
    z['piut'] = {c: r['dasar_piut'][c] * (1 + kena[c] * tp) * g('L1.14.DSO', t, c=c) / D for c in C}
    z['ckpn'] = {c: z['piut'][c] * g('L1.14.CKPN_PCT', t, c=c) for c in C}
    r['bck'] = jml(z['ckpn']) - jml(s['ckpn'])
    # F, G
    r['komisi'] = sum(r['neto'][c] * g('L1.8.KOMISI_PCT', t, c=c) for c in C); r['promosi'] = g('L1.8.PROMOSI_DASAR', t) * I
    r['khusus'] = sum(g(E5('BEBAN_JUAL_LAIN'), t, c=c) for c in C)
    r['bj'] = r['komisi'] + r['promosi'] + SD[t]['JUAL']['tot'] + peny(t, 'JUAL') + r['bck'] + r['khusus']
    r['ga'] = {k: g(f'L1.10.{k}_DASAR', t, d=DEPT) * I for k in GA}; r['gat'] = jml(r['ga'])
    r['imbal'] = g('L1.9.IMBALAN_KERJA', t); r['bersama'] = g('L1.18.BIAYA_BERSAMA', t) * g('L1.18.PORSI_ENTITAS', t)
    r['bu'] = r['gat'] + SD[t]['UMUM']['tot'] + peny(t, 'UMUM') + r['imbal'] + PP[t]['amort'] + r['bersama']
    # K-100
    r['laba_reg'] = sum(FA[t][a_]['laba'] for a_ in A); r['laba_truk'] = jml(d['lepas_laba']); r['lainin'] = g('L1.15.LAIN_LAIN', t)
    r['pvb'], r['pvp'] = g('L1.12.PROVISI_BEBAN', t), g('L1.12.PROVISI_PAKAI', t)
    r['lain'] = r['laba_reg'] + r['laba_truk'] + jml(r['dp']) + d['klaim'] + r['lainin'] - r['pvb'] - r['sanksi']
    r['ebit'] = r['pend'] - r['hpp'] - r['bj'] - r['bu'] + r['lain']
    r['peny'] = sum(FA[t][a_]['peny'] for a_ in A) + LS[t]['peny'] + jml(d['dock_am']) + jml(d['peny'])
    r['bunga'] = {f: s['pj'][f] * g('L1.12.BUNGA_PCT', t, f=f) / 12 for f in FAS}; r['pbunga'] = g('L1.15.PDPT_BUNGA', t)
    r['keu'] = jml(r['bunga']) + LS[t]['bunga'] + r['akresi'] - r['pbunga']
    r['lsp'] = r['ebit'] - r['keu']
    lspk += r['lsp']; kork += g('L1.13.KOREKSI', t); r['lspk'], r['kork'] = lspk, kork
    r['pph_ytd'] = max(NOL, lspk + kork) * g('L1.13.TARIF_PPH'); r['pph'] = r['pph_ytd'] - pphk; pphk = r['pph_ytd']
    z['dta'] = g('L1.13.PAJAK_TANGGUHAN_SALDO', t); r['tangguh'] = s['dta'] - z['dta']
    r['lb'] = r['lsp'] - r['pph'] - r['tangguh']; r['ukur'] = g('L1.9.UKUR_ULANG', t); r['oci'] = -r['ukur']
    # PPN
    r['dasar_k'] = {c: (r['neto'][c] - r['diakui'][c] + r['terima'][c]) * kena[c] for c in C}; r['ppn_k'] = jml(r['dasar_k']) * tp
    r['beli'] = sum(BH5[m][t]['brp'] for m in M5) + sum(BH6[m][t]['brp'] for m in M6)
    r['nonbahan'] = r['gat'] + co['tunai5'] + co['tunai6'] + r['promosi'] + r['khusus']
    r['capex'] = sum(FA[t][a_]['capex'] for a_ in A); r['dockbeli'] = jml(d['dock_bayar']) + jml(d['beli'])
    r['ppn_m'] = (r['beli'] + r['nonbahan'] + r['capex'] + r['kerja'] + r['dockbeli']) * tp * pk
    r['setor'] = max(NOL, s['ppn']); z['ppn'] = s['ppn'] + r['ppn_k'] - r['ppn_m'] - r['setor']
    r['p25'], r['p29'] = g('L1.13.PPH25', t), g('L1.13.BAYAR_PPH29', t); z['pph'] = s['pph'] + r['pph'] - r['p25'] - r['p29']
    # modal kerja lain
    brt = 1 + tp * pk
    z['ub'] = r['beli'] * brt * g('L1.14.DPO_BAHAN', t) / D; z['ul'] = r['nonbahan'] * brt * g('L1.14.DPO_LAIN', t) / D
    z['akr'] = (r['gat'] + co['tunai5'] + co['tunai6']) * g('L1.12.HARI_AKRUAL', t) / D
    r['pesangon'] = g('L1.9.BAYAR_PESANGON', t); z['imb'] = s['imb'] + r['imbal'] - r['pesangon'] + r['ukur']
    z['prov'] = s['prov'] + r['pvb'] - r['pvp']; z['pre'] = PP[t]['akhir']; z['kasbon'] = d['kasbon']; z['pklaim'] = d['piut_klaim']
    z['pers'] = sum(BH5[m][t]['ev'] for m in M5) + sum(BH6[m][t]['ev'] for m in M6)
    for a1, b1 in (('ug', 'ug'), ('ubp', 'ub'), ('thr', 'thr_ak'), ('bon', 'bon_ak')): z[a1] = sum(SD[t][k][b1] for k in K)
    z['rou'], z['lsewa'], z['adp'] = LS[t]['rou'], LS[t]['liab'], sum(FA[t][a_]['adp'] for a_ in A)
    z['fa'] = sum(FA[t][a_]['h'] - FA[t][a_]['ak'] for a_ in A); z['kelola'] = jml(d['dock']) + jml(d['nb']); z['kd'] = g('L1.12.KAS_DIBATASI_LAIN', t)
    # arus kas K-103
    r['mka'], r['mkl'], r['mka0'], r['mkl0'] = mk_aset(z), mk_liab(z), mk_aset(s), mk_liab(s)
    r['op'] = r['lb'] + r['peny'] + r['tangguh'] - r['laba_reg'] - r['laba_truk'] - (r['mka'] - r['mka0']) + (r['mkl'] - r['mkl0']) - r['ukur']
    r['hasil'] = sum(FA[t][a_]['hasil'] for a_ in A) + jml(d['lepas_kas'])
    r['inv'] = r['hasil'] - r['capex'] - r['dockbeli'] - (z['kd'] - s['kd'])
    r['cair'] = sum(g('L1.12.CAIR', t, f=f) for f in FAS); r['angs'] = g('L1.12.ANGSURAN', t, f=KI); r['setmod'] = g('L1.13.SETOR_MODAL', t)
    r['div'] = g('L1.13.DIVIDEN', t)
    r['fin0'] = r['cair'] - r['angs'] - LS[t]['pokok'] + r['setmod'] - r['div']
    r['pra'] = s['kas'] + r['op'] + r['inv'] + r['fin0']; mn = g('L1.12.KAS_MIN', t)
    r['rv'] = (min(mn - r['pra'], g('L1.12.PLAFON', t, f=RK) - s['pj'][RK]) if r['pra'] < mn else -min(r['pra'] - mn, s['pj'][RK]))
    r['fin'] = r['fin0'] + r['rv']; z['kas'] = r['pra'] + r['rv']; r['bersih'] = r['op'] + r['inv'] + r['fin']
    z['pj'] = {KI: s['pj'][KI] + r['cair'] - r['angs'], RK: s['pj'][RK] + r['rv']}
    z['modal'] = s['modal'] + r['setmod']; z['sl'] = s['sl'] + r['lb'] - r['div']; z['oci'] = s['oci'] + r['oci']
    # kas metode langsung: pemeriksaan silang, dihitung dari penerimaan dan pembayaran per pos
    masuk = (sum(r['dasar_piut'][c] * (1 + kena[c] * tp) + r['terima'][c] * (1 + kena[c] * tp) for c in C) - (jml(z['piut']) - jml(s['piut']))
             - (jml(z['akt']) - jml(s['akt'])) + jml(r['dt']) - jml(r['dkb']) + jml(r['pungut']) - jml(r['setor_p'])
             + d['klaim'] - (z['pklaim'] - s['pklaim']) + r['lainin'] + r['pbunga'] + r['hasil'] + r['cair'] + r['setmod'] + r['rv'])
    sdm = sum(SD[t][k]['gaji'] + SD[t][k]['uh'] + SD[t][k]['bpjs'] + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K) - (z['ug'] - s['ug']) - (z['ubp'] - s['ubp'])
    keluar = ((r['beli'] + r['nonbahan']) * brt - (z['ub'] - s['ub']) - (z['ul'] - s['ul']) - (z['akr'] - s['akr']) + jml(d['uj']) + (z['kasbon'] - s['kasbon'])
              + (r['capex'] + r['dockbeli'] + r['kerja']) * brt + sdm + r['pesangon'] + r['komisi'] + r['bersama'] + PP[t]['bayar'] + r['pvp'] + r['sanksi']
              + LS[t]['bayar'] + jml(r['bunga']) + r['angs'] + r['div'] + r['setor'] + r['p25'] + r['p29'] + (z['kd'] - s['kd']))
    r['kas_langsung'] = s['kas'] + masuk - keluar
    r['aset'], r['liab'], r['ek'] = aset(z), liab(z), ekui(z); r['s0'] = s; r['z'] = z
    jasa = x['tagih_c'][UM] + x['tagih_c'][BB]; r['jasa'] = jasa; r['hpp_ton'] = r['hpp'] / jasa
    r['pdpt_kotor'] = jml(r['kot']) + jml(r['lay']); r['hari_piut'] = jml(z['piut']) * D / r['pdpt_kotor'] if r['pdpt_kotor'] else NOL       # O.1 rev 10
    R[t] = r; s = z

# K-17 rev 11: utang kontraktor konsesi; laten, isiannya kosong. Konstruksi yang diisi butuh hitungan K-17 penuh, jadi skrip berhenti.
UK, uk = {}, {o_: s0(E5('UTANG_KONTRAKTOR'), o=o_) for o_ in KW}
def utang_kontraktor(lalu, biaya, hari, kal):
    tagihan = biaya * (1 + tp * pk); return min(tagihan * hari / kal, lalu + tagihan)
for t in T:
    for o_ in KW:
        by = g(E5('BIAYA_KONSTRUKSI'), t, o=o_); assert by == 0 and uk[o_] == 0
        uk[o_] = utang_kontraktor(uk[o_], by, g(E5('HARI_BAYAR_KONTRAKTOR'), t), DAYS[t])
    UK[t] = dict(uk)

def periksa():
    o = [('buka', 'jumlah TB awal', sum(TB0.values())), ('buka', 'neraca pembuka', aset(BUKA) - liab(BUKA) - ekui(BUKA))]
    for t in T:
        r, z, w, co, x, d = R[t], R[t]['z'], R[t]['s0'], CO[t], V[t], AR[t]
        o += [(t, 'aset - (liabilitas + ekuitas)', r['aset'] - r['liab'] - r['ek']), (t, 'kas tak langsung - kas langsung', z['kas'] - r['kas_langsung']),
              (t, 'kas awal + arus bersih - kas akhir', w['kas'] + r['bersih'] - z['kas']),
              (t, 'pool E5 dasar - alokasi - menganggur', jml(co['pool5']) - jml(co['a5']['al']) - co['a5']['idle']),
              (t, 'pool E6 dasar - alokasi - menganggur', jml(co['pool6']) - jml(co['a6']['al']) - co['a6']['idle']),
              (t, 'bagian bertarif E5 habis', jml(co['grk5']) - jml(co['ovg5'])),
              (t, 'overhead E6 habis', jml(co['pool6']) + jml(co['grk6']) - jml(co['ov6']) - co['a6']['idle']),
              (t, 'upah LANGSUNG = E5 + E6', SD[t]['LANGSUNG']['tot'] - jml(co['up5']) - jml(co['up6'])),
              (t, 'bahan E5 = pemakaian', jml(co['bh5']) - sum(BH5[m][t]['urp'] for m in M5)), (t, 'input E6 = pemakaian', jml(co['bh6']) - sum(BH6[m][t]['urp'] for m in M6)),
              (t, 'mutasi docking', jml(d['dock0']) + jml(d['dock_bayar']) - jml(d['dock_am']) - jml(d['dock'])),
              (t, 'mutasi truk', jml(d['nb0']) + jml(d['beli']) - jml(d['peny']) - jml(d['lepas_nb']) - jml(d['nb'])),
              (t, 'mutasi uang muka', jml(w['um']) + jml(r['terima']) - jml(r['diakui']) - jml(z['um'])),
              (t, 'mutasi uang jaminan', jml(w['dep']) + jml(r['dt']) - jml(r['dkb']) - jml(r['dp']) - jml(z['dep'])),
              (t, 'pungutan akhir = pungutan bulan itu', jml(z['pung']) - jml(r['pungut'])),
              (t, 'mutasi provisi penutupan', jml(w['prv']) + x['sisih'] + r['akresi'] - r['kerja'] - jml(z['prv'])),
              (t, 'mutasi PPN', w['ppn'] + r['ppn_k'] - r['ppn_m'] - r['setor'] - z['ppn'])]
        for n, B in (('E5', BH5), ('E6', BH6)):
            for m in B: h = B[m][t]; o.append((t, f'mutasi stok {n} {m}', h['sv'] + h['brp'] - h['urp'] - h['ev']))
    return o

if __name__ == '__main__':
    # angka penanda yang dicetak di KEBIJAKAN, dibandingkan dengan hitungan sendiri
    def b3(n, f, *w):
        for t, e in zip(T, w):
            v = f(t); print('ok ' if abs(float(v) - e) <= (0.51 if abs(e) > 1000 else 0.0001) else 'BEDA', n, t, round(float(v), 4), e)
    b3('uang muka diterima', lambda t: jml(R[t]['terima']), 640200000, 469480000, 725560000)
    b3('diperhitungkan', lambda t: jml(R[t]['diakui']), 213400000, 369893333, 611746667)
    b3('neto umum', lambda t: R[t]['neto'][UM], 3013216400, 2558765000, 3272184800)
    b3('neto berbahaya', lambda t: R[t]['neto'][BB], 3188778000, 2338437200, 3613948400)
    b3('pungutan', lambda t: jml(R[t]['pungut']), 55854400, 47670000, 60650800)
    b3('provisi', lambda t: jml(R[t]['z']['prv']), 6759353333, 6975095689, 6907316327)
    b3('okupansi', lambda t: V[t]['okup'], .7720, .7238, .8443); b3('utilisasi', lambda t: V[t]['util'], .8450, .7551, .8326)
    b3('km umum', lambda t: V[t]['km'][TU], 66342.07, 56738.42, 72200.39); b3('km khusus', lambda t: V[t]['km'][TK], 46560, 34144, 52768)
    b3('vendor', lambda t: jml(AR[t]['vendor']), 116798500, 99576750, 126899500)
    b3('truk umum NB', lambda t: AR[t]['nb'][TU], 6390e6, 6300e6, 5865e6); b3('truk khusus NB', lambda t: AR[t]['nb'][TK], 4130e6, 6830833333, 6731666667)
    b3('HPP E5', lambda t: CO[t]['tot5'], 2659380502, 2463769853, 2839942565); b3('HPP E6', lambda t: CO[t]['tot6'], 2101781897, 2004137043, 2332942522)
    b3('tunai E5', lambda t: CO[t]['tunai5'], 1171032388, 1082400060, 1219886145); b3('tunai E6', lambda t: CO[t]['tunai6'], 502462057, 498276138, 544837129)
    b3('bagian E5', lambda t: CO[t]['bagian5'], 837524164, 867972043, 903054801); b3('bagian E6', lambda t: CO[t]['bagian6'], 685247043, 710158944, 738863019)
    b3('idle E5', lambda t: CO[t]['a5']['idle'], 0, 36508198, 0); b3('idle E6', lambda t: CO[t]['a6']['idle'], 0, 31245730, 0)
    b3('persediaan', lambda t: R[t]['z']['pers'], 296793999, 456719649, 416973110); b3('PPN', lambda t: R[t]['z']['ppn'], 319192448, -22094957, 511057336)
    b3('PPh', lambda t: R[t]['z']['pph'], 498700965, 270105424, -80402814); b3('lain-lain', lambda t: R[t]['lain'], 0, -151000000, -133333333)
    b3('penyusutan', lambda t: R[t]['peny'], 884166667, 953562998, 983146331); b3('investasi', lambda t: R[t]['inv'], -2450e6, -4050e6, 470e6)
    b3('kas pra revolver', lambda t: R[t]['pra'], 5897256743, 3685100071, 1798943844)
    b3('piutang klaim', lambda t: R[t]['z']['pklaim'], 0, 27000000, 0)
    for t in T:
        r = R[t]; print(t, {k: rnd(r[k]) for k in ('pend', 'hpp', 'bj', 'bu', 'lain', 'ebit', 'keu', 'lsp', 'pph', 'lb', 'op', 'inv', 'fin', 'rv', 'aset', 'liab', 'ek')}, 'kas', rnd(r['z']['kas']))
    o = periksa(); print('periksa', len(o), 'butir; tidak nol:', [(p, n, float(v)) for p, n, v in o if v != 0])
    print('isian tidak dipakai:', sorted({k[0] for k in ISI} - {k[0] for k in DIPAKAI}))
    print('isian sebagian tidak dipakai:', sorted(((k[0], dict(k[1]), k[2]) for k in set(ISI) - DIPAKAI if k[0] in {q[0] for q in DIPAKAI}), key=str))
