# Hitung tangan KUNCI OPS-55 (penyusun kunci), langsung dari KEBIJAKAN.md OPS-55 dan masukan/*.csv apa adanya.
# Tidak membaca registry, mesin, atau keluarannya. Presisi penuh (Fraction); pembulatan hanya saat menulis.
# Pola lapis umum mengikuti skenario_ops40/hitung.py sesudah membaca ulang setiap butir K-nn OPS-55.
import csv
from fractions import Fraction as F
OUT = '/home/claude/backtest/OPS-55'
MAS = OUT + '/masukan'
def rd(p):
    with open(p, encoding='utf-8') as f: return list(csv.DictReader(f))

# ------------------------------------------------------------------ MASUKAN
_per = rd(MAS + '/periode.csv')
T = [r['periode'] for r in _per]
DAYS = {r['periode']: int(r['hari_kalender']) for r in _per}
assert all(r['status'] == 'BP' for r in _per)
_ang = rd(MAS + '/anggota.csv')
def dim(d): return [r['anggota'] for r in _ang if r['dimensi'] == d]
TP, C, Q, M, J, G, K, A, FAS = (dim(d) for d in 'tcqmjgkaf')
DEPT, SEWA = dim('d')[0], dim('l')[0]
KP, SV = 'kuota pengunjung', 'slot venue'
LK, ON, AG = 'kanal loket', 'kanal online', 'kanal agen'
FB, MC, WB = 'makanan dan minuman', 'merchandise', 'wahana berbayar'
BF, BM, BK = 'bahan makanan minuman', 'stok merchandise', 'bahan kimia kolam'
KI, RK = 'kredit investasi', 'rekening koran'
assert (TP, C, Q, M) == ([KP, SV], [LK, ON, AG], [FB, MC, WB], [BF, BM, BK]) and len(G) == 10
def kunci_idx(s): return tuple(sorted(s.split('|'))) if s else ()
ISI = {}
for r in rd(MAS + '/isian.csv'):
    k_ = (r['id'], kunci_idx(r['indeks']), r['periode']); assert k_ not in ISI, k_
    ISI[k_] = r['nilai']
DIPAKAI = set()
def raw(id_, t, /, **ix):
    """Nilai isian: periode khusus menimpa '*' (K-04); kosong = None."""
    idx = tuple(sorted(f'{a}={b}' for a, b in ix.items()))
    for p in (t, '*'):
        if (id_, idx, p) in ISI:
            DIPAKAI.add(id_); return ISI[(id_, idx, p)]
    return None
def I_(id_, t, /, **ix):
    v = raw(id_, t, **ix)
    return F(v) if v not in (None, '') else F(0)
SA = {(r['id'], kunci_idx(r['indeks'])): F(r['nilai']) for r in rd(MAS + '/saldo_awal.csv')}
SA_PAKAI = set()
def S(id_, /, **ix):
    k_ = (id_, tuple(sorted(f'{a}={b}' for a, b in ix.items())))
    SA_PAKAI.add(k_); return SA.get(k_, F(0))
TB0 = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}
assert not any(k_[0].startswith('L1.17.') for k_ in ISI)      # skenario dasar (K-08)
L3, L5 = 'L3.OPS55.', 'L2.E5.'

# ------------------------------------------------------------------ util
def fmt(x, d=2):
    s = f"{float(F(x)):,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())
def nxt_t(i): return T[min(i + 1, len(T) - 1)]                # K-03
def mi(ym): y, m = ym.split('-'); return int(y) * 12 + int(m) - 1

# ------------------------------------------------------------------ indeks (K-07)
IINF, IUPAH = {}, {}
a, b = F(1), F(1)
for t in T:
    a *= 1 + I_('L1.1.INFLASI', t); b *= 1 + I_('L1.1.NAIK_UPAH', t); IINF[t] = a; IUPAH[t] = b

# ------------------------------------------------------------------ C. kapasitas dan volume (K-20..K-23a)
BASIS = {tp: raw(L5 + 'BASIS_UPAH', T[0], t=tp) for tp in TP}
V = {}
for t in T:
    D = DAYS[t]
    pasang = {KP: I_(L3 + 'KAP_HARIAN', t), SV: I_(L3 + 'SLOT_HARIAN', t)}
    sedia = {tp: pasang[tp] - I_(L5 + 'UNIT_TUTUP', t, t=tp) for tp in TP}
    hjual = {tp: D - I_(L3 + 'HARI_TUTUP_OPS', t, t=tp) for tp in TP}
    kap = {tp: sedia[tp] * hjual[tp] * I_(L3 + 'PUTARAN_HARI', t, t=tp) for tp in TP}
    luas = {tp: sedia[tp] * I_(L5 + 'LUAS_UNIT', t, t=tp) for tp in TP}
    minta = {}
    for c in C:
        minta[(KP, c)] = I_(L3 + 'PENGUNJUNG_DIMINTA', t, c=c); minta[(SV, c)] = I_(L3 + 'SLOT_DIMINTA', t, c=c)
    minta_t = {tp: sum(minta[(tp, c)] for c in C) for tp in TP}
    jual = {(tp, c): minta[(tp, c)] * (F(1) if minta_t[tp] <= kap[tp] else kap[tp] / minta_t[tp]) for tp in TP for c in C}
    tolak = {k_: minta[k_] - jual[k_] for k_ in jual}
    jual_t = {tp: sum(jual[(tp, c)] for c in C) for tp in TP}
    okup = sum(jual_t.values()) / sum(kap.values())
    inten = {FB: I_(L3 + 'BELANJA_FNB', t), MC: I_(L3 + 'BELANJA_MERCH', t), WB: I_(L3 + 'BELANJA_WAHANA', t)}
    vol = {q: {c: jual[(KP, c)] * inten[q] for c in C} for q in Q}
    jo_u = {KP: I_(L3 + 'JAM_ORANG_PENGUNJUNG', t), SV: I_(L3 + 'JAM_ORANG_SLOT', t)}
    ja_u = {tp: I_(L5 + 'JAM_ALAT_UNIT', t, t=tp) for tp in TP}
    jo = {tp: jual_t[tp] * jo_u[tp] for tp in TP}; ja = {tp: jual_t[tp] * ja_u[tp] for tp in TP}
    V[t] = dict(pasang=pasang, sedia=sedia, hjual=hjual, kap=kap, luas=luas, minta=minta, minta_t=minta_t, jual=jual, tolak=tolak,
                jual_t=jual_t, okup=okup, okup_t={tp: jual_t[tp] / kap[tp] for tp in TP}, inten=inten, vol=vol,
                vol_q={q: sum(vol[q].values()) for q in Q}, jo_u=jo_u, ja_u=ja_u, jo=jo, ja=ja, jo_tot=sum(jo.values()),
                ja_tot=sum(ja.values()), unit_tot=sum(jual_t.values()), fs=min(F(1), okup / I_(L5 + 'OKUPANSI_NORMAL', t)),
                hk=D - I_('L1.1.HARI_LIBUR', t))

# ------------------------------------------------------------------ B. pendapatan, muka, hangus, pungutan (K-10..K-19b)
P = {}
for i, t in enumerate(T):
    v = V[t]; D = DAYS[t]
    porsi_henti = I_(L3 + 'JAM_HENTI_WAHANA', t) / (I_(L3 + 'JAM_OPERASI_WAHANA', t) * v['hjual'][KP])
    hef = {c: I_(L3 + 'HARGA_TIKET', t, c=c) * (1 + I_(L3 + 'PREMI_MUSIM', t, c=c)) for c in C}
    klp = {c: I_(L3 + 'KOMPENSASI_PCT', t, c=c) * porsi_henti for c in C}
    rev = {}
    for c in C:
        kot = v['jual'][(KP, c)] * hef[c]
        pot = kot * I_(L3 + 'DISKON_PAKET', t, c=c)
        kl = (kot - pot) * klp[c]
        rev[(KP, c)] = dict(trf=hef[c], kot=kot, pot=pot, kl=kl, neto=kot - pot - kl)
        tv = I_(L3 + 'TARIF_VENUE', t, c=c); kot = v['jual'][(SV, c)] * tv
        rev[(SV, c)] = dict(trf=tv, kot=kot, pot=F(0), kl=F(0), neto=kot)
    trq = {FB: {c: I_(L3 + 'CHECK_FNB', t, c=c) for c in C}, MC: {c: I_(L3 + 'CHECK_MERCH', t, c=c) for c in C},
           WB: {c: I_(L3 + 'TARIF_WAHANA_TAMBAHAN', t, c=c) for c in C}}
    lay = {q: {c: v['vol'][q][c] * trq[q][c] for c in C} for q in Q}
    kaps_c = {c: sum(rev[(tp, c)]['neto'] for tp in TP) for c in C}
    lay_c = {c: sum(lay[q][c] for q in Q) for c in C}
    kot_c = {c: sum(rev[(tp, c)]['kot'] for tp in TP) for c in C}
    terima = {c: I_(L3 + 'PORSI_MUKA', t, c=c) * kot_c[c] for c in C}
    hangus = {c: I_(L3 + 'NOSHOW_PCT', t, c=c) * rev[(KP, c)]['kot'] for c in C}
    pungut = {c: I_(L5 + 'PUNGUT_PCT', t, c=c) * sum(rev[(tp, c)]['kot'] - rev[(tp, c)]['pot'] for tp in TP) for c in C}
    P[t] = dict(porsi_henti=porsi_henti, hef=hef, klp=klp, rev=rev, trq=trq, lay=lay, kaps_c=kaps_c, lay_c=lay_c, kot_c=kot_c,
                neto_c={c: kaps_c[c] + lay_c[c] for c in C}, terima=terima, hangus=hangus, pungut=pungut,
                kontrak={c: kaps_c[c] * I_(L5 + 'HARI_BELUM_TAGIH', t, c=c) / D for c in C})
    P[t]['pend'] = sum(P[t]['neto_c'].values())
muka0 = {c: S(L5 + 'SALDO_MUKA', c=c) for c in C}; pung0 = {c: S(L5 + 'SALDO_PUNGUT', c=c) for c in C}
dep0 = {c: S(L5 + 'SALDO_DEPOSIT', c=c) for c in C}
for t in T:
    p = P[t]
    kini = {}
    for c in C:                                               # K-18: mulai bulan penerimaan, selama masa bulan penerimaan itu
        kini[c] = F(0)
        for tj in T:
            masa = I_(L3 + 'MASA_TIKET_MUKA', tj, c=c)
            if masa and mi(tj) <= mi(t) < mi(tj) + masa: kini[c] += P[tj]['terima'][c] / masa
            assert masa or P[tj]['terima'][c] == 0
    p['muka0'] = muka0; p['diakui'] = kini
    p['muka'] = muka0 = {c: muka0[c] + p['terima'][c] - kini[c] for c in C}
    p['pung0'] = p['setor_pungut'] = pung0
    p['s_pungut'] = pung0 = {c: p['pung0'][c] + p['pungut'][c] - p['setor_pungut'][c] for c in C}
    p['dep0'] = dep0
    p['dep'] = dep0 = {c: dep0[c] + p['hangus'][c] - p['hangus'][c] for c in C}

# ------------------------------------------------------------------ D. bahan (K-24, K-26, K-27)
RESEP = {t: {BF: I_(L3 + 'RESEP_FNB', t), BM: I_(L3 + 'RESEP_MERCH', t), BK: I_(L3 + 'KIMIA_PENGUNJUNG', t)} for t in T}
HB_ID = {BF: 'HARGA_FNB', BM: 'HARGA_MERCH', BK: 'HARGA_KIMIA'}
def dasar_pakai(t, m): return {BF: V[t]['vol_q'][FB], BM: V[t]['vol_q'][MC], BK: V[t]['jual_t'][KP]}[m]
def pakai(t, m): return dasar_pakai(t, m) * RESEP[t][m]
BH = {t: {} for t in T}
for m in M:
    sq, sv = S(L5 + 'STOK_UNIT', m=m), S(L5 + 'SALDO_BAHAN', m=m)
    for i, t in enumerate(T):
        use, use_n = pakai(t, m), pakai(nxt_t(i), m)
        dio = I_(L5 + 'DIO_BAHAN', t, m=m); target = use_n * dio / DAYS[t]
        beli = max(F(0), use + target - sq); h = I_(L3 + HB_ID[m], t)
        beli_rp = beli * h; avg = (sv + beli_rp) / (sq + beli); use_rp = use * avg
        BH[t][m] = dict(sq=sq, sv=sv, use=use, use_n=use_n, dio=dio, target=target, beli=beli, h=h, beli_rp=beli_rp, avg=avg,
                        use_rp=use_rp, eq=sq + beli - use, ev=sv + beli_rp - use_rp)
        sq, sv = BH[t][m]['eq'], BH[t][m]['ev']

# ------------------------------------------------------------------ I, J. aset tetap, sewa, biaya dibayar di muka (K-60..K-65)
FA = {t: {} for t in T}; AS = {}
for a_ in A:
    g = lambda s: raw('L1.11.' + s, T[0], a=a_)
    tuj, umur, sisa, tgl, siap, lepas = g('TUJUAN'), F(g('UMUR')), F(g('NILAI_SISA') or 0), g('TGL'), g('BULAN_SIAP'), g('BULAN_LEPAS')
    AS[a_] = dict(tuj=tuj, umur=umur, sisa=sisa, tgl=tgl, siap=siap, lepas=lepas)
    harga, akum, adp = S('L1.11.HARGA', a=a_), S('L1.11.AKUM', a=a_), S('L1.11.ADP', a=a_)
    assert harga == I_('L1.11.HARGA_AWAL', T[0], a=a_) and akum == I_('L1.11.AKUM_AWAL', T[0], a=a_)
    AS[a_].update(h0=harga, ak0=akum)
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=I_('L1.11.CAPEX', t, a=a_), hasil=I_('L1.11.HASIL_JUAL', t, a=a_),
                 peny=F(0), lepas_h=F(0), lepas_ak=F(0), laba=F(0), pindah=F(0))
        adp += d['capex']
        if siap == t: d['pindah'] = adp; harga += adp; adp = F(0)
        if lepas == t:
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum); harga = akum = F(0)
        else:
            mulai = tgl or siap
            if harga > 0 and mi(mulai) <= mi(t) < mi(mulai) + umur:
                d['peny'] = (harga - sisa) / umur; akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp); FA[t][a_] = d
def peny_tuj(t, u): return sum(FA[t][a_]['peny'] for a_ in A if AS[a_]['tuj'] == u)
assert raw('L1.12.TUJUAN_SEWA', T[0], l=SEWA) == 'PABRIK'
SEWA_MULAI = raw('L1.12.MULAI_SEWA', T[0], l=SEWA); SEWA_MASA = int(I_('L1.12.MASA_SEWA', T[0], l=SEWA))
r = I_('L1.12.DISKONTO', T[0], l=SEWA) / 12; SEWA_BAYAR = I_('L1.12.BAYAR_SEWA', SEWA_MULAI, l=SEWA)
PV = sum(SEWA_BAYAR / (1 + r) ** n_ for n_ in range(SEWA_MASA))
LS = {}; liab, rou = S('L1.12.LIAB_SEWA', l=SEWA), S('L1.12.ROU', l=SEWA)
for t in T:
    aktif = mi(SEWA_MULAI) <= mi(t) < mi(SEWA_MULAI) + SEWA_MASA
    d = dict(liab_awal=liab, rou_awal=rou, bunga=liab * r, tambah=PV if t == SEWA_MULAI else F(0), bayar=I_('L1.12.BAYAR_SEWA', t, l=SEWA),
             peny=PV / SEWA_MASA if aktif else F(0))
    liab += d['tambah'] + d['bunga'] - d['bayar']; rou += d['tambah'] - d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga']); LS[t] = d
PP = {}; pre = pre0 = S('L1.12.PREPAID_SALDO')
for i, t in enumerate(T):
    n_aw = int(I_('L1.12.SISA_MASA_AWAL', t) or I_('L1.12.MASA_MANFAAT', t))
    am_aw = pre0 / n_aw if i < n_aw else F(0); am_br = F(0)
    for tj in T:
        n_ = I_('L1.12.MASA_MANFAAT', tj)
        if mi(tj) <= mi(t) < mi(tj) + n_: am_br += I_('L1.12.PREPAID_BAYAR', tj) / n_
    PP[t] = dict(awal=pre, bayar=I_('L1.12.PREPAID_BAYAR', t), am_aw=am_aw, am_br=am_br, amort=am_aw + am_br)
    pre = PP[t]['akhir'] = pre + PP[t]['bayar'] - PP[t]['amort']

# ------------------------------------------------------------------ H. SDM (K-50..K-58)
SD = {t: {} for t in T}
thr_b = {k: S('L1.9.UTANG_THR', k=k) for k in K}; bon_b = {k: S('L1.9.UTANG_BONUS', k=k) for k in K}
def batas(id_, t, x): b_ = raw(id_, t); return min(x, F(b_)) if b_ else x
for t in T:
    nmon = int(t[-2:]); D = DAYS[t]
    for k in K:
        n_ = I_('L1.9.HC_DASAR', t, k=k) + I_('L1.9.HC_KHUSUS', t, k=k)
        dasar = (I_('L1.9.GAJI_POKOK', t, k=k) + I_('L1.9.TUNJANGAN', t, k=k)) * IUPAH[t]
        gaji = n_ * dasar * (1 + I_('L1.9.LEMBUR_PCT', t, k=k))
        harian = (sum(V[t]['jo'][tp] for tp in TP if BASIS[tp] == 'JAM') * I_('L1.9.TARIF_JAM_HARIAN', t) * IUPAH[t]) if k == 'LANGSUNG' else F(0)
        thr = n_ * dasar * I_('L1.9.FAKTOR_THR', t, k=k) / 12; bon = n_ * dasar * I_('L1.9.FAKTOR_BONUS', t, k=k) / 12
        bp = {x: n_ * batas('L1.9.BATAS_' + x, t, dasar) * I_('L1.9.TARIF_' + x, t) for x in ('KES', 'JHT', 'JKK', 'JKM', 'JP')}
        bpjs = sum(bp.values())
        thr_aw, bon_aw = thr_b[k], bon_b[k]
        thr_bayar = thr_aw + thr if nmon == int(I_('L1.9.BULAN_THR', t)) else F(0)
        bon_bayar = bon_aw + bon if nmon == int(I_('L1.9.BULAN_BONUS', t)) else F(0)
        thr_b[k] = thr_aw + thr - thr_bayar; bon_b[k] = bon_aw + bon - bon_bayar
        SD[t][k] = dict(n=n_, dasar=dasar, gaji=gaji, harian=harian, thr=thr, bon=bon, bp=bp, bpjs=bpjs, tot=gaji + harian + thr + bon + bpjs,
                        ug=(gaji + harian) * I_('L1.9.HARI_BAYAR_GAJI', t) / D, ub=bpjs * I_('L1.9.HARI_BAYAR_BPJS', t) / D,
                        thr_aw=thr_aw, thr_bayar=thr_bayar, thr_ak=thr_b[k], bon_bayar=bon_bayar, bon_ak=bon_b[k])

# ------------------------------------------------------------------ D, E. energi, pool, beban pokok (K-28..K-38)
POOL_ID = {3: L3 + 'LISTRIK_TETAP', 4: L3 + 'AIR_TETAP', 5: L3 + 'PERAWATAN_WAHANA', 6: L5 + 'POOL_PEML_BANG_DASAR',
           7: L5 + 'POOL_KEBERSIHAN_DASAR', 8: L5 + 'POOL_MUTU_DASAR', 9: L3 + 'ASURANSI_WAHANA'}
GERAK_ID = {3: (L5 + 'POOL_LISTRIK_TARIF', 'ja'), 4: (L5 + 'POOL_AIR_TARIF', 'unit'), 5: (L5 + 'POOL_PEML_ALAT_TARIF', 'ja')}
POOL_BASIS = ['jo', 'jo', 'ja', 'ja', 'unit', 'ja', 'luas', 'luas', 'unit', 'ja']
CO = {}
for t in T:
    v = V[t]; I = IINF[t]; pb = I_(L5 + 'PORSI_BERSAMA', t)
    en_u = {tp: sum(I_(L5 + 'ENERGI_UNIT', t, t=tp, j=j) * I_(L5 + 'HARGA_ENERGI', t, j=j) for j in J) for tp in TP}
    en_t = {tp: v['jual_t'][tp] * en_u[tp] * I for tp in TP}
    bs = {'jo': v['jo'], 'ja': v['ja'], 'unit': v['jual_t'], 'luas': v['luas']}
    pool = {G[0]: SD[t]['TIDAK_LANGSUNG']['tot'] * pb, G[1]: SD[t]['STAF_PABRIK']['tot'] * pb, G[2]: (peny_tuj(t, 'PABRIK') + LS[t]['peny']) * pb}
    pdas = {}
    for n_, id_ in POOL_ID.items(): pdas[G[n_]] = I_(id_, t); pool[G[n_]] = pdas[G[n_]] * I
    gerak, gerak_t, gtrf = {}, {tp: F(0) for tp in TP}, {}
    for n_, (id_, bn) in GERAK_ID.items():
        tot = sum(bs[bn].values()); gtrf[G[n_]] = I_(id_, t); gerak[G[n_]] = gtrf[G[n_]] * tot * I
        for tp in TP: gerak_t[tp] += gerak[G[n_]] * bs[bn][tp] / tot
    vp = {g: I_(L5 + 'POOL_VAR_PCT', t, g=g) for g in G}
    var = {g: pool[g] * vp[g] for g in G}; tet = {g: pool[g] - var[g] for g in G}
    serap = {g: tet[g] * v['fs'] for g in G}; idle = sum(tet[g] - serap[g] for g in G)
    alok = {tp: {g: (var[g] + serap[g]) * bs[POOL_BASIS[n_]][tp] / sum(bs[POOL_BASIS[n_]].values()) for n_, g in enumerate(G)} for tp in TP}
    upah = {tp: SD[t]['LANGSUNG']['tot'] * pb * v['jo'][tp] / v['jo_tot'] for tp in TP}
    bahan_t = {KP: BH[t][BK]['use_rp'], SV: F(0)}
    ovh_alok = {tp: sum(alok[tp].values()) for tp in TP}; ovh = {tp: ovh_alok[tp] + gerak_t[tp] for tp in TP}
    hpp_t = {tp: bahan_t[tp] + upah[tp] + en_t[tp] + ovh[tp] for tp in TP}
    hpp_q = {FB: BH[t][BF]['use_rp'], MC: BH[t][BM]['use_rp'], WB: F(0)}
    energi = sum(en_t.values()); gtot = sum(gerak.values())
    CO[t] = dict(en_u=en_u, en_t=en_t, pool=pool, pdas=pdas, gerak=gerak, gerak_t=gerak_t, gtrf=gtrf, vp=vp, var=var, tet=tet, serap=serap,
                 idle=idle, alok=alok, upah=upah, bahan_t=bahan_t, ovh_alok=ovh_alok, ovh=ovh, hpp_t=hpp_t, hpp_q=hpp_q,
                 hpp=sum(hpp_t.values()) + sum(hpp_q.values()) + idle, energi=energi, gtot=gtot,
                 tunai=sum(pool[g] for g in G[3:]) + gtot + energi)          # K-38

# ------------------------------------------------------------------ F, G, K-N. laporan
GA_AKUN = {'SEWA_KANTOR': 'GA_SEWA_KANTOR', 'UTIL_KANTOR': 'GA_UTIL_KANTOR', 'KOMUNIKASI': 'GA_KOMUNIKASI', 'ATK': 'GA_ATK', 'PERJALANAN': 'GA_PERJALANAN',
           'PROFESIONAL': 'GA_PROFESIONAL', 'IZIN': 'GA_IZIN', 'ASURANSI': 'GA_ASURANSI', 'TI': 'GA_TI', 'PEML_KANTOR': 'GA_PEML_KANTOR',
           'REPRESENTASI': 'GA_REPRESENTASI', 'SUMBANGAN': 'GA_SUMBANGAN', 'BANK': 'GA_BANK', 'LAIN_UMUM': 'GA_LAIN_UMUM'}
st = dict(kas=S('L1.15.KAS'), piut={c: S('L1.14.PIUTANG', c=c) for c in C}, ckpn={c: S('L1.14.CKPN_SALDO', c=c) for c in C},
          kontrak={c: S(L5 + 'ASET_KONTRAK', c=c) for c in C}, akr=S('L1.12.AKRUAL'), prov=S('L1.12.PROVISI'), ub=S('L1.14.UTANG_BAHAN'),
          ul=S('L1.14.UTANG_LAIN'), imb=S('L1.9.LIAB_IMBALAN'), ppn=S('L1.13.SALDO_PPN'), pph=S('L1.13.UTANG_PPH'), dta=S('L1.13.PAJAK_TANGGUHAN_SALDO'),
          ki=S('L1.12.PINJAMAN', f=KI), rk=S('L1.12.PINJAMAN', f=RK), modal=S('L1.13.MODAL'), oci=S('L1.13.AKUM_OCI'), sl=S('L1.13.SALDO_LABA'),
          ug={k: S('L1.9.UTANG_GAJI', k=k) for k in K}, ubp={k: S('L1.9.UTANG_BPJS', k=k) for k in K}, lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0))
_thr0 = sum(S('L1.9.UTANG_THR', k=k) for k in K); _bon0 = sum(S('L1.9.UTANG_BONUS', k=k) for k in K)
st['mka'] = sum(st['piut'].values()) - sum(st['ckpn'].values()) + sum(S(L5 + 'SALDO_BAHAN', m=m) for m in M) + sum(st['kontrak'].values()) + pre0
st['mkl'] = (st['ub'] + st['ul'] + st['akr'] + _thr0 + _bon0 + sum(st['ug'].values()) + sum(st['ubp'].values()) + st['imb'] + st['pph'] + st['ppn'] +
             st['prov'] + sum(S(L5 + x, c=c) for x in ('SALDO_MUKA', 'SALDO_PUNGUT', 'SALDO_DEPOSIT') for c in C))
OPEN = dict(st)
OPEN['fa'] = sum(AS[a_]['h0'] - AS[a_]['ak0'] for a_ in A)
OPEN['aset'] = st['kas'] + st['mka'] + OPEN['fa'] + st['dta']; OPEN['liab'] = st['mkl'] + st['ki'] + st['rk']
OPEN['ek'] = st['modal'] + st['sl'] + st['oci']
assert OPEN['aset'] == OPEN['liab'] + OPEN['ek'], 'neraca pembuka'
assert sum(TB0.values()) == 0, 'tb_awal'
R = {}
for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]; v = V[t]; p = P[t]; co = CO[t]
    # beban penjualan (K-40..K-44, K-90, K-13)
    kirim = sum(sum(v['jual'][(tp, c)] for tp in TP) * I_('L1.8.KIRIM_UNIT', t, c=c) for c in C)
    kom_c = {c: p['neto_c'][c] * I_('L1.8.KOMISI_PCT', t, c=c) for c in C}; komisi = sum(kom_c.values())
    promosi = I_('L1.8.PROMOSI_DASAR', t) * I
    listing = sum(I_('L1.8.LISTING', t, c=c) for c in C); khusus = sum(I_(L5 + 'BEBAN_JUAL_LAIN', t, c=c) for c in C)
    tppn, pmas = I_('L1.13.TARIF_PPN', t), I_('L1.13.PORSI_PPN_MASUKAN', t)
    pk = {c: I_('L1.13.PORSI_KENA_PPN', t, c=c) for c in C}
    tagihan = {c: p['neto_c'][c] - p['diakui'][c] for c in C}
    piut = {c: tagihan[c] * (1 + pk[c] * tppn) * I_('L1.14.DSO', t, c=c) / D for c in C}
    ckpn = {c: piut[c] * I_('L1.14.CKPN_PCT', t, c=c) for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_tuj(t, 'JUAL') + bck + khusus
    # beban umum (K-45)
    ga = {k_: I_(f'L1.10.{k_}_DASAR', t, d=DEPT) * I for k_ in GA_AKUN}; ga_tot = sum(ga.values())
    imbal = I_('L1.9.IMBALAN_KERJA', t); bersama = I_('L1.18.BIAYA_BERSAMA', t) * I_('L1.18.PORSI_ENTITAS', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_tuj(t, 'UMUM') + imbal + PP[t]['amort'] + bersama
    # lain-lain, laba usaha, keuangan (K-100, K-101)
    laba_lepas = sum(FA[t][a_]['laba'] for a_ in A); hangus = sum(p['hangus'].values())
    lain_in = I_('L1.15.LAIN_LAIN', t); pr_b, pr_p = I_('L1.12.PROVISI_BEBAN', t), I_('L1.12.PROVISI_PAKAI', t)
    lain = laba_lepas + hangus + lain_in - pr_b
    ebit = p['pend'] - co['hpp'] - bj - bu + lain
    peny_at = sum(FA[t][a_]['peny'] for a_ in A); peny_tot = peny_at + LS[t]['peny']
    b_ki = st['ki'] * I_('L1.12.BUNGA_PCT', t, f=KI) / 12; b_rk = st['rk'] * I_('L1.12.BUNGA_PCT', t, f=RK) / 12
    p_bunga = I_('L1.15.PDPT_BUNGA', t); keu = b_ki + b_rk + LS[t]['bunga'] - p_bunga
    lsp = ebit - keu
    # pajak (K-80..K-87)
    lsp_ytd = st['lsp_ytd'] + lsp; kor_ytd = st['kor_ytd'] + I_('L1.13.KOREKSI', t)
    pkp = lsp_ytd + kor_ytd - I_('L1.13.RUGI_FISKAL_AWAL', t)
    pph_ytd = max(F(0), pkp) * I_('L1.13.TARIF_PPH', t); pph = pph_ytd - st['pph_ytd']
    dta = I_('L1.13.PAJAK_TANGGUHAN_SALDO', t); tangguh = st['dta'] - dta
    lb = lsp - pph - tangguh
    ukur = I_('L1.9.UKUR_ULANG', t); oci = -ukur
    ppn_k = sum((p['neto_c'][c] - p['diakui'][c] + p['terima'][c]) * pk[c] for c in C) * tppn
    beli = sum(BH[t][m]['beli_rp'] for m in M)
    dasar_lain = ga_tot + co['tunai'] + kirim + promosi + listing + khusus
    capex = sum(FA[t][a_]['capex'] for a_ in A)
    ppn_m = (beli + dasar_lain + capex) * tppn * pmas; setor = max(F(0), st['ppn']); ppn = st['ppn'] + ppn_k - ppn_m - setor
    pph25, pph29 = I_('L1.13.PPH25', t), I_('L1.13.BAYAR_PPH29', t); ut_pph = st['pph'] + pph - pph25 - pph29
    # modal kerja (K-90..K-96)
    ub = beli * (1 + tppn * pmas) * I_('L1.14.DPO_BAHAN', t) / D; ul = dasar_lain * (1 + tppn * pmas) * I_('L1.14.DPO_LAIN', t) / D
    akr = (ga_tot + co['tunai']) * I_('L1.12.HARI_AKRUAL', t) / D
    pesangon = I_('L1.9.BAYAR_PESANGON', t); imb = st['imb'] + imbal - pesangon + ukur; prov = st['prov'] + pr_b - pr_p
    pers = sum(BH[t][m]['ev'] for m in M)
    thr, bon, ug, ubp = (sum(SD[t][k][x] for k in K) for x in ('thr_ak', 'bon_ak', 'ug', 'ub'))
    mka = sum(piut.values()) - sum(ckpn.values()) + pers + sum(p['kontrak'].values()) + PP[t]['akhir']
    mkl = ub + ul + akr + thr + ug + ubp + bon + imb + ut_pph + ppn + prov + sum(p['muka'].values()) + sum(p['dep'].values()) + sum(p['s_pungut'].values())
    # arus kas (K-103), revolver (K-71)
    op = lb + peny_tot + tangguh - laba_lepas - (mka - st['mka']) + (mkl - st['mkl']) - ukur
    hasil = sum(FA[t][a_]['hasil'] for a_ in A); inv = hasil - capex
    cair, angs = I_('L1.12.CAIR', t, f=KI), I_('L1.12.ANGSURAN', t, f=KI); dividen, setoran = I_('L1.13.DIVIDEN', t), I_('L1.13.SETOR_MODAL', t)
    fin0 = cair - angs - LS[t]['pokok'] + setoran - dividen
    kas_pre = st['kas'] + op + inv + fin0; kmin, plafon = I_('L1.12.KAS_MIN', t), I_('L1.12.PLAFON', t, f=RK)
    rv = min(kmin - kas_pre, plafon - st['rk']) if kas_pre < kmin else -min(kas_pre - kmin, st['rk'])
    fin = fin0 + rv; kas = kas_pre + rv
    ki, rk = st['ki'] + cair - angs, st['rk'] + rv
    # neraca (K-102)
    fa_h = sum(FA[t][a_]['h'] for a_ in A); fa_ak = sum(FA[t][a_]['ak'] for a_ in A); adp = sum(FA[t][a_]['adp'] for a_ in A)
    aset = kas + mka + fa_h - fa_ak + adp + LS[t]['rou'] + dta; tliab = mkl + ki + rk + LS[t]['liab']
    sl = st['sl'] + lb - dividen; modal = st['modal'] + setoran; aoci = st['oci'] + oci; ek = modal + sl + aoci
    # kas metode langsung (pemeriksaan silang)
    masuk = (sum(tagihan[c] + p['terima'][c] for c in C) + ppn_k - (sum(piut.values()) - sum(st['piut'].values()))
             - (sum(p['kontrak'].values()) - sum(st['kontrak'].values())) + hangus + sum(p['pungut'].values()) + lain_in + p_bunga + hasil + cair + setoran)
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['harian'] - SD[t][k]['ug'] + st['ug'][k] + SD[t][k]['bpjs'] - SD[t][k]['ub'] + st['ubp'][k]
                  + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    keluar = (beli - (ub - st['ub']) + dasar_lain - (ul - st['ul']) - (akr - st['akr']) + ppn_m + setor + komisi + bersama + sdm_kas + pesangon + pr_p
              + PP[t]['bayar'] + sum(p['setor_pungut'].values()) + b_ki + b_rk + LS[t]['bayar'] + pph25 + pph29 + capex + angs + dividen)
    kas_l = st['kas'] + masuk - keluar + rv
    # memo lapis khusus (O.1)
    vis = v['jual_t'][KP]
    tetap_hari = sum(co['tet'].values()) / v['hjual'][KP]
    var_hpp = sum(BH[t][m]['use_rp'] for m in M) + SD[t]['LANGSUNG']['harian'] + co['energi'] + sum(co['var'].values()) + co['gtot']
    margin = (p['pend'] - var_hpp) / vis
    tiket_neto = (sum(p['rev'][(KP, c)]['neto'] for c in C) - komisi) / vis
    x = dict(kirim=kirim, kom_c=kom_c, komisi=komisi, promosi=promosi, listing=listing, khusus=khusus, tagihan=tagihan, piut=piut, ckpn=ckpn, bck=bck, bj=bj,
             ga=ga, ga_tot=ga_tot, imbal=imbal, bersama=bersama, bu=bu, laba_lepas=laba_lepas, hangus=hangus, lain_in=lain_in, pr_b=pr_b, pr_p=pr_p, lain=lain,
             ebit=ebit, peny_at=peny_at, peny_tot=peny_tot, ebitda=ebit + peny_tot, b_ki=b_ki, b_rk=b_rk, p_bunga=p_bunga, keu=keu, lsp=lsp, lsp_ytd=lsp_ytd,
             kor_ytd=kor_ytd, pkp=pkp, pph_ytd=pph_ytd, pph=pph, dta=dta, tangguh=tangguh, lb=lb, ukur=ukur, oci=oci, ppn_k=ppn_k, ppn_m=ppn_m, setor=setor, ppn=ppn,
             beli=beli, dasar_lain=dasar_lain, capex=capex, pph25=pph25, pph29=pph29, ut_pph=ut_pph, ub=ub, ul=ul, akr=akr, pesangon=pesangon, imb=imb, prov=prov,
             pers=pers, thr=thr, bon=bon, ug=ug, ubp=ubp, mka=mka, mkl=mkl, op=op, hasil=hasil, inv=inv, angs=angs, dividen=dividen, fin0=fin0, kas_pre=kas_pre,
             rv=rv, fin=fin, kas=kas, ki=ki, rk=rk, fa_h=fa_h, fa_ak=fa_ak, adp=adp, aset=aset, tliab=tliab, sl=sl, modal=modal, aoci=aoci, ek=ek, masuk=masuk,
             keluar=keluar, kas_l=kas_l, tetap_hari=tetap_hari, var_hpp=var_hpp, margin=margin, tiket_neto=tiket_neto, impas=tetap_hari / margin,
             kmin=kmin, awal=dict(st))
    R[t] = x
    st.update(kas=kas, piut=piut, ckpn=ckpn, kontrak=p['kontrak'], akr=akr, prov=prov, ub=ub, ul=ul, imb=imb, ppn=ppn, pph=ut_pph, dta=dta, ki=ki, rk=rk,
              modal=modal, oci=aoci, sl=sl, ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K}, lsp_ytd=lsp_ytd, kor_ytd=kor_ytd,
              pph_ytd=pph_ytd, mka=mka, mkl=mkl)

# ------------------------------------------------------------------ pemeriksaan sendiri
def periksa():
    o = []
    for t in T:
        x, v, p, co = R[t], V[t], P[t], CO[t]
        o += [(t, 'aset - liabilitas - ekuitas', x['aset'] - x['tliab'] - x['ek']),
              (t, 'kas awal + arus kas bersih - kas akhir', x['awal']['kas'] + x['op'] + x['inv'] + x['fin'] - x['kas']),
              (t, 'kas tidak langsung - kas langsung', x['kas'] - x['kas_l']),
              (t, 'pool dasar - alokasi - menganggur', sum(co['pool'].values()) - sum(co['ovh_alok'].values()) - co['idle']),
              (t, 'bagian mengikuti kegiatan - dibebankan ke tipe', co['gtot'] - sum(co['gerak_t'].values())),
              (t, 'SDM LANGSUNG - upah langsung tipe', SD[t]['LANGSUNG']['tot'] - sum(co['upah'].values())),
              (t, 'pemakaian bahan Rp - biaya bahan tipe dan lini', sum(BH[t][m]['use_rp'] for m in M) - sum(co['bahan_t'].values()) - sum(co['hpp_q'].values())),
              (t, 'permintaan - terjual - ditolak', sum(v['minta'].values()) - sum(v['jual'].values()) - sum(v['tolak'].values())),
              (t, 'beban pokok = seluruh sumber biaya', co['hpp'] - (sum(BH[t][m]['use_rp'] for m in M) + SD[t]['LANGSUNG']['tot'] + sum(co['pool'].values()) + co['gtot'] + co['energi']))]
        for m in M:
            h = BH[t][m]; o.append((t, f'mutasi Rp {m}', h['sv'] + h['beli_rp'] - h['use_rp'] - h['ev'])); o.append((t, f'stok x rata-rata {m}', h['eq'] * h['avg'] - h['ev']))
            assert h['eq'] >= 0
        for c in C:
            o.append((t, f'mutasi uang muka {c}', p['muka0'][c] + p['terima'][c] - p['diakui'][c] - p['muka'][c]))
            o.append((t, f'saldo pungutan = pungutan bulan itu {c}', p['s_pungut'][c] - p['pungut'][c]))
            o.append((t, f'deposit nol {c}', p['dep'][c])); assert x['tagihan'][c] >= 0
        for tp in TP: assert v['jual_t'][tp] <= v['kap'][tp]
    return o
MEMO_ISIAN = {'L1.1.STATUS', 'L1.12.JENIS', L5 + 'JAM_ORANG_HARI', L3 + 'KAP_WAHANA_JAM', L3 + 'SIKLUS_JAM', L3 + 'PENUMPANG_SIKLUS', L3 + 'HARIAN_LEPAS'}
assert {k_[0] for k_ in ISI} - DIPAKAI == MEMO_ISIAN, ({k_[0] for k_ in ISI} - DIPAKAI) ^ MEMO_ISIAN
assert set(SA) <= SA_PAKAI, set(SA) - SA_PAKAI

if __name__ == '__main__':
    for t in T:
        x, v, p, co = R[t], V[t], P[t], CO[t]
        print('==', t, 'okup', float(v['okup']), 'fs', float(v['fs']), 'idle', rnd(co['idle']), 'hangus', {c: rnd(p['hangus'][c]) for c in C})
        for k_ in ('bj', 'bu', 'lain', 'ebit', 'keu', 'lsp', 'pph', 'lb', 'mka', 'mkl', 'op', 'inv', 'fin', 'rv', 'kas', 'aset', 'tliab', 'ek', 'bck', 'laba_lepas', 'ut_pph', 'tiket_neto', 'tetap_hari', 'margin', 'impas'):
            print(f'  {k_:12s}{fmt(x[k_]):>24s}')
        print('  pend', fmt(p['pend']), 'hpp', fmt(co['hpp']), 'piut', {c: rnd(x['piut'][c]) for c in C})
    print('PV sewa', fmt(PV))
    print('periksa', len(periksa()), 'tidak nol:', [(a, b, float(c)) for a, b, c in periksa() if c != 0])
