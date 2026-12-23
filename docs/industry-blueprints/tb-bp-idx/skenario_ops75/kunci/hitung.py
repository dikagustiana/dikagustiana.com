# Hitung tangan KUNCI OPS-75 dari KEBIJAKAN.md + masukan/ (apa adanya). Presisi penuh (Fraction).
# Tidak membaca registry, mesin, paket, atau keluaran mesin. Pembulatan hanya di tulis.py.
import csv
from fractions import Fraction as F
OUT = '/home/claude/backtest/OPS-75'
MAS = OUT + '/masukan'
rd = lambda p: list(csv.DictReader(open(p, encoding='utf-8')))
T = [r['periode'] for r in rd(MAS + '/periode.csv')]
DAYS = {r['periode']: int(r['hari_kalender']) for r in rd(MAS + '/periode.csv')}
ANG = {}
for r in rd(MAS + '/anggota.csv'): ANG.setdefault(r['dimensi'], []).append(r['anggota'])
IS = {(r['id'], r['indeks'], r['periode']): r['nilai'] for r in rd(MAS + '/isian.csv')}
TERPAKAI = set()
def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())
def raw(id_, t, /, **kw):
    for p in (t, '*'):                       # isian berperiode menimpa '*' (K-04)
        k = (id_, ix(**kw), p)
        if k in IS: TERPAKAI.add(k); return IS[k]
    return None
def g(id_, t, /, **kw):
    v = raw(id_, t, **kw); return F(v) if v is not None else F(0)
SA = {(r['id'], r['indeks']): F(r['nilai']) for r in rd(MAS + '/saldo_awal.csv')}
SAPAKAI = set()
def s0(id_, /, **kw):
    k = (id_, ix(**kw)); SAPAKAI.add(k); return SA.get(k, F(0))
TP, C, Q, M, J, O, G, K, A, FAS = (ANG[d] for d in 'tcqmjogkaf')
LJ, TM, RK = TP
TN, UE, MO, PK, PB, KS = C
TOL, REL, BDR = O
MAT, EN, BHO = M[0], J[0], Q[0]
SEWA, DEPT = ANG['l'][0], ANG['d'][0]
KI, RKR = FAS
L3 = 'L3.OPS75.'; E5 = 'L2.E5.'
def mi(ym): y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
def rnd(x):
    x = F(x); return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())
def fmt(x, d=2):
    return f"{float(F(x)):,.{d}f}".replace(',', '_').replace('.', ',').replace('_', '.')
sm = lambda d: sum(d.values(), F(0))
# K-08, K-09, K-17: blok kosong harus benar-benar kosong
KOSONG = ['L1.17.', 'L1.1.KURS', E5 + 'HARGA_USD', E5 + 'HARI_TUTUP', E5 + 'BEBAN_JUAL_LAIN', E5 + 'TARIF_SELISIH', E5 + 'INSENTIF',
          E5 + 'CAPEX_PROPERTI', E5 + 'PUNGUT', E5 + 'DEPOSIT_POTONG', E5 + 'RESEP_LAYANAN', E5 + 'ENERGI_UNIT_Q', E5 + 'TARIF_BORONG',
          E5 + 'PORSI_INTERNAL', E5 + 'PORSI_GARIS_LURUS', 'L1.8.KIRIM', 'L1.8.LISTING', 'L1.13.SETOR_MODAL', 'L1.13.DIVIDEN',
          'L1.13.RUGI', 'L1.14.UM_', 'L1.14.TALANGAN', 'L1.12.DERIVATIF', 'L1.12.CAIR', 'L1.9.HC_KHUSUS', 'L1.12.SISA_MASA',
          'L1.12.PORSI_', 'L1.12.KAS_DIBATASI', 'L1.9.BATAS_JHT', 'L1.9.BATAS_JKK', 'L1.9.BATAS_JKM']
for (id_, _, _) in IS: assert not any(id_.startswith(p) for p in KOSONG), id_

# ---------- indeks K-07
IINF, IUPAH = {}, {}
a, b = F(1), F(1)
for t in T:
    a *= 1 + g('L1.1.INFLASI', t); b *= 1 + g('L1.1.NAIK_UPAH', t); IINF[t], IUPAH[t] = a, b

# ---------- C. kapasitas dan volume (K-20..K-23a)
V = {}
for t in T:
    D = DAYS[t]
    unit = {LJ: g(L3 + 'LAJUR_KM', t), TM: g(L3 + 'KAP_TERMINAL', t), RK: g(L3 + 'RUANG_SEWA', t)}
    sedia = {p: unit[p] - g(E5 + 'UNIT_TUTUP', t, t=p) for p in TP}
    kap = {p: sedia[p] * D * g(L3 + 'PUTARAN_HARI', t, t=p) for p in TP}
    luas = {p: sedia[p] * g(E5 + 'LUAS_UNIT', t, t=p) for p in TP}
    minta = {(p, c): g(L3 + 'LALIN_DIMINTA', t, t=p, c=c) for p in TP for c in C}
    mt = {p: sum(minta[p, c] for c in C) for p in TP}
    jual = {(p, c): minta[p, c] * (min(F(1), kap[p] / mt[p]) if mt[p] else 0) for p in TP for c in C}
    tagih = {(p, c): max(jual[p, c], g(L3 + 'MIN_TAGIH_KONTRAK', t, t=p, c=c)) for p in TP for c in C}
    jt = {p: sum(jual[p, c] for c in C) for p in TP}
    jo = {p: jt[p] * g(L3 + 'JAM_ORANG_UNIT', t, t=p) for p in TP}
    ja = {p: jt[p] * g(L3 + 'JAM_ALAT_UNIT', t, t=p) for p in TP}
    okup = sm(jt) / sm(kap); un = g(L3 + 'UTIL_NORMAL', t)
    omzet = {c: jual[RK, c] * g(L3 + 'OMZET_PER_RUANG', t) for c in C}
    V[t] = dict(unit=unit, sedia=sedia, kap=kap, luas=luas, minta=minta, jual=jual, tagih=tagih, jt=jt, jo=jo, ja=ja, okup=okup,
                un=un, fs=min(F(1), okup / un), omzet=omzet, lalin=jt[LJ] + jt[TM], hk=D - g('L1.1.HARI_LIBUR', t))

# ---------- D. bahan (K-24, K-26, K-27)
UT = {t: {p: V[t]['jt'][p] * g(L3 + 'PAKAI_MATERIAL', t, t=p, m=MAT) for p in TP} for t in T}
BH = {}
q0, r0_ = s0(E5 + 'STOK_UNIT', m=MAT), s0(E5 + 'SALDO_BAHAN', m=MAT)
for i, t in enumerate(T):
    use = sm(UT[t]); nxt = sm(UT[T[min(i + 1, len(T) - 1)]])
    target = nxt * g(E5 + 'DIO_BAHAN', t, m=MAT) / DAYS[t]
    beli = max(F(0), use + target - q0); h = g(L3 + 'HARGA_MATERIAL', t, m=MAT); brp = beli * h
    avg = (r0_ + brp) / (q0 + beli)
    BH[t] = dict(q0=q0, r0=r0_, use=use, nxt=nxt, target=target, beli=beli, h=h, brp=brp, avg=avg, urp=use * avg,
                 q1=q0 + beli - use, r1=r0_ + brp - use * avg, tipe={p: UT[t][p] * avg for p in TP})
    q0, r0_ = BH[t]['q1'], BH[t]['r1']

# ---------- I, J. aset, sewa, dibayar di muka (K-60..K-65)
FA = {t: {} for t in T}
TUJ = {a_: raw('L1.11.TUJUAN', T[0], a=a_) for a_ in A}
for a_ in A:
    umur, sisa = g('L1.11.UMUR', T[0], a=a_), g('L1.11.NILAI_SISA', T[0], a=a_)
    tgl, siap, lepas = (raw('L1.11.' + x, T[0], a=a_) for x in ('TGL', 'BULAN_SIAP', 'BULAN_LEPAS'))
    H, AK, ADP = s0('L1.11.HARGA', a=a_), s0('L1.11.AKUM', a=a_), s0('L1.11.ADP', a=a_)
    assert H == g('L1.11.HARGA_AWAL', T[0], a=a_) and AK == g('L1.11.AKUM_AWAL', T[0], a=a_)
    for t in T:
        d = dict(h0=H, ak0=AK, adp0=ADP, capex=g('L1.11.CAPEX', t, a=a_), hasil=g('L1.11.HASIL_JUAL', t, a=a_), laba=F(0), peny=F(0))
        ADP += d['capex']
        if siap == t: H += ADP; ADP = F(0)
        if lepas == t:
            d['laba'] = d['hasil'] - (H - AK); H = AK = F(0)
        else:
            m0 = tgl or siap
            if H and mi(m0) <= mi(t) < mi(m0) + umur: d['peny'] = (H - sisa) / umur
            AK += d['peny']
        d.update(h=H, ak=AK, adp=ADP); FA[t][a_] = d
LS = {}
rr = g('L1.12.DISKONTO', T[0], l=SEWA) / 12; N = int(g('L1.12.MASA_SEWA', T[0], l=SEWA)); mulai = raw('L1.12.MULAI_SEWA', T[0], l=SEWA)
raw('L1.12.TUJUAN_SEWA', T[0], l=SEWA)
b0 = g('L1.12.BAYAR_SEWA', mulai, l=SEWA)
PV = sum(b0 / (1 + rr) ** n for n in range(N))
li, ro = s0('L1.12.LIAB_SEWA', l=SEWA), s0('L1.12.ROU', l=SEWA)
for t in T:
    bng = li * rr; tb = PV if t == mulai else F(0); byr = g('L1.12.BAYAR_SEWA', t, l=SEWA)
    pn = PV / N if mi(mulai) <= mi(t) < mi(mulai) + N else F(0)
    LS[t] = dict(l0=li, tambah=tb, bunga=bng, bayar=byr, peny=pn, liab=li + tb + bng - byr, rou=ro + tb - pn, pokok=byr - bng)
    li, ro = LS[t]['liab'], LS[t]['rou']
PP = {}; sal = p0 = s0('L1.12.PREPAID_SALDO'); MM = g('L1.12.MASA_MANFAAT', T[0])
for i, t in enumerate(T):
    am = (p0 / MM if i < MM else F(0)) + sum(g('L1.12.PREPAID_BAYAR', tj) / MM for tj in T if mi(tj) <= mi(t) < mi(tj) + MM)
    by = g('L1.12.PREPAID_BAYAR', t); PP[t] = dict(awal=sal, bayar=by, amort=am, akhir=sal + by - am); sal = PP[t]['akhir']

# ---------- H. SDM (K-50..K-58)
SD = {t: {} for t in T}
thr0 = {k: s0('L1.9.UTANG_THR', k=k) for k in K}; bon0 = {k: s0('L1.9.UTANG_BONUS', k=k) for k in K}
for t in T:
    bln = int(t[-2:])
    for k in K:
        hc = g('L1.9.HC_DASAR', t, k=k); du = (g('L1.9.GAJI_POKOK', t, k=k) + g('L1.9.TUNJANGAN', t, k=k)) * IUPAH[t]
        gaji = hc * du * (1 + g('L1.9.LEMBUR_PCT', t, k=k))
        har = (sum(V[t]['jo'][p] for p in TP if raw(E5 + 'BASIS_UPAH', t, t=p) == 'JAM') * g('L1.9.TARIF_JAM_HARIAN', t) * IUPAH[t]
               if k == 'LANGSUNG' else F(0))
        thr = hc * du * g('L1.9.FAKTOR_THR', t, k=k) / 12; bon = hc * du * g('L1.9.FAKTOR_BONUS', t, k=k) / 12
        bp = {}
        for p in ['KES', 'JHT', 'JKK', 'JKM', 'JP']:
            bt = raw('L1.9.BATAS_' + p, t)
            bp[p] = hc * (min(du, F(bt)) if bt is not None else du) * g('L1.9.TARIF_' + p, t)
        thrb = thr0[k] + thr if bln == g('L1.9.BULAN_THR', t) else F(0)
        bonb = bon0[k] + bon if bln == g('L1.9.BULAN_BONUS', t) else F(0)
        bpj = sm(bp)
        SD[t][k] = dict(hc=hc, du=du, gaji=gaji, har=har, thr=thr, bon=bon, bp=bp, bpjs=bpj, tot=gaji + har + thr + bon + bpj,
                        ug=(gaji + har) * g('L1.9.HARI_BAYAR_GAJI', t) / DAYS[t], ub=bpj * g('L1.9.HARI_BAYAR_BPJS', t) / DAYS[t],
                        thr0=thr0[k], thrb=thrb, thr1=thr0[k] + thr - thrb, bon0=bon0[k], bonb=bonb, bon1=bon0[k] + bon - bonb)
        thr0[k], bon0[k] = SD[t][k]['thr1'], SD[t][k]['bon1']

# ---------- E.1 pool dan beban pokok operasi (K-28..K-34)
DASAR = {G[3]: 'LISTRIK_FASILITAS', G[4]: 'AIR_FASILITAS', G[5]: 'PEML_ALAT_RUTIN', G[6]: 'PEML_JALAN_REL', G[7]: 'KEAMANAN_KEBERSIHAN',
         G[8]: 'KESELAMATAN_LAYANAN', G[9]: 'ASURANSI_ASET'}
BAS = dict(zip(G, ['jo', 'jo', 'ja', 'ja', 'jt', 'ja', 'luas', 'luas', 'jt', 'ja']))
CO = {}
for t in T:
    v, I = V[t], IINF[t]; pb = g(E5 + 'PORSI_BERSAMA', t)
    en = {p: v['jt'][p] * g(L3 + 'ENERGI_PER_UNIT', t, t=p, j=EN) * g(L3 + 'HARGA_ENERGI_OPS', t, j=EN) * I for p in TP}
    pab = sum(FA[t][a_]['peny'] for a_ in A if TUJ[a_] == 'PABRIK') + LS[t]['peny']
    pool = {G[0]: SD[t]['TIDAK_LANGSUNG']['tot'] * pb, G[1]: SD[t]['STAF_PABRIK']['tot'] * pb, G[2]: pab * pb}
    for x in G[3:]: pool[x] = g(L3 + DASAR[x], t) * I
    gerak = {G[3]: g(E5 + 'POOL_LISTRIK_TARIF', t) * sm(v['ja']) * I, G[4]: g(E5 + 'POOL_AIR_TARIF', t) * sm(v['jt']) * I,
             G[5]: g(E5 + 'POOL_PEML_ALAT_TARIF', t) * sm(v['ja']) * I}
    var = {x: pool[x] * g(E5 + 'POOL_VAR_PCT', t, g=x) for x in G}; tet = {x: pool[x] - var[x] for x in G}
    serap = {x: tet[x] * v['fs'] for x in G}; idle = sm(tet) - sm(serap)
    porsi = {x: {p: v[BAS[x]][p] / sm(v[BAS[x]]) for p in TP} for x in G}
    alok = {p: {x: (var[x] + serap[x]) * porsi[x][p] for x in G} for p in TP}
    og = {p: sum(gerak[x] * porsi[x][p] for x in gerak) for p in TP}
    ovh = {p: sm(alok[p]) + og[p] for p in TP}
    upah = {p: SD[t]['LANGSUNG']['tot'] * pb * v['jo'][p] / sm(v['jo']) for p in TP}
    hpt = {p: BH[t]['tipe'][p] + upah[p] + en[p] + ovh[p] for p in TP}
    tunai = {x: pool[x] + gerak.get(x, 0) for x in G[3:]}
    CO[t] = dict(en=en, pab=pab, pool=pool, gerak=gerak, var=var, tet=tet, serap=serap, idle=idle, alok=alok, og=og, ovh=ovh, upah=upah,
                 hpt=hpt, tunai=tunai)

# ---------- bulan demi bulan: B, E.2, F, G, K, L, M, N
GA = {'SEWA_KANTOR': 0, 'UTIL_KANTOR': 0, 'KOMUNIKASI': 0, 'ATK': 0, 'PERJALANAN': 0, 'PROFESIONAL': 0, 'IZIN': 0, 'ASURANSI': 0, 'TI': 0,
      'PEML_KANTOR': 0, 'REPRESENTASI': 0, 'SUMBANGAN': 0, 'BANK': 0, 'LAIN_UMUM': 0}
KN = ['HAK', 'PIUT_KONS', 'UTANG_BAGI', 'LIAB_KONS', 'PROVISI', 'PIUT_KOMP']
P = dict(kas=s0('L1.15.KAS'), piut={c: s0('L1.14.PIUTANG', c=c) for c in C}, ckpn={c: s0('L1.14.CKPN_SALDO', c=c) for c in C},
         ak={c: s0(E5 + 'ASET_KONTRAK', c=c) for c in C}, muka={c: s0(E5 + 'SALDO_MUKA', c=c) for c in C},
         dep={c: s0(E5 + 'SALDO_DEPOSIT', c=c) for c in C}, uk={o: s0(E5 + 'UTANG_KONTRAKTOR', o=o) for o in O},
         **{n: {o: s0(E5 + 'SALDO_' + n, o=o) for o in O} for n in KN},
         ki=s0('L1.12.PINJAMAN', f=KI), rk=s0('L1.12.PINJAMAN', f=RKR), akr=s0('L1.12.AKRUAL'), prov=s0('L1.12.PROVISI'),
         ub=s0('L1.14.UTANG_BAHAN'), ul=s0('L1.14.UTANG_LAIN'), ug=sum(s0('L1.9.UTANG_GAJI', k=k) for k in K),
         ubp=sum(s0('L1.9.UTANG_BPJS', k=k) for k in K), thr=sum(s0('L1.9.UTANG_THR', k=k) for k in K),
         bon=sum(s0('L1.9.UTANG_BONUS', k=k) for k in K), imb=s0('L1.9.LIAB_IMBALAN'), ppn=s0('L1.13.SALDO_PPN'), pph=s0('L1.13.UTANG_PPH'),
         dta=s0('L1.13.PAJAK_TANGGUHAN_SALDO'), modal=s0('L1.13.MODAL'), oci=s0('L1.13.AKUM_OCI'), sl=s0('L1.13.SALDO_LABA'),
         pers=s0(E5 + 'SALDO_BAHAN', m=MAT), prepaid=s0('L1.12.PREPAID_SALDO'), lsp_y=F(0), kor_y=F(0), pph_y=F(0),
         fa_h=sum(s0('L1.11.HARGA', a=x) for x in A), fa_ak=sum(s0('L1.11.AKUM', a=x) for x in A), adp=F(0), rou=F(0), liab_sewa=F(0))
def neraca(x):
    x['mka'] = (sm(x['piut']) - sm(x['ckpn']) + x['pers'] + sm(x['ak']) + sm(x['PIUT_KONS']) + sm(x['PIUT_KOMP']) + x['prepaid'])
    x['mkl'] = (x['ub'] + x['ul'] + x['akr'] + x['thr'] + x['ug'] + x['ubp'] + x['bon'] + x['imb'] + x['pph'] + x['ppn'] + x['prov']
                + sm(x['muka']) + sm(x['dep']) + sm(x['uk']) + sm(x['UTANG_BAGI']) + sm(x['LIAB_KONS']) + sm(x['PROVISI']))
def total(x):
    x['aset'] = x['kas'] + x['mka'] + x['fa_h'] - x['fa_ak'] + x['adp'] + x['rou'] + sm(x['HAK']) + x['dta']
    x['liab'] = x['mkl'] + x['ki'] + x['rk'] + x['liab_sewa']; x['ek'] = x['modal'] + x['sl'] + x['oci']
neraca(P); total(P); BUKA = P
R = {}
for i, t in enumerate(T):
    D, I, v, co = DAYS[t], IINF[t], V[t], CO[t]; x = dict(p=P); ppn = g('L1.13.TARIF_PPN', t); f1 = 1 + ppn * g('L1.13.PORSI_PPN_MASUKAN', t)
    # B
    rev = {}
    for p in TP:
        for c in C:
            us = raw(L3 + 'TARIF_USUL', t, t=p, c=c)
            tr = F(us) if us is not None else g(L3 + 'TARIF_LAMA', t, t=p, c=c)
            kot = v['tagih'][p, c] * tr; pot = kot * g(L3 + 'DISKON_LANGGANAN', t, t=p, c=c)
            kl = (kot - pot) * g(L3 + 'KEBOCORAN_PCT', t, t=p, c=c)
            rev[p, c] = dict(tr=tr, kot=kot, pot=pot, kl=kl, neto=kot - pot - kl)
    kapn = {c: sum(rev[p, c]['neto'] for p in TP) for c in C}
    lay = {c: v['omzet'][c] * g(L3 + 'PERSEN_OMZET', t) if c == PK else F(0) for c in C}
    neto = {c: kapn[c] + lay[c] for c in C}; NT = sm(neto)
    # E.2
    bk = {o: g(L3 + 'BIAYA_SERTIFIKAT', t, o=o) for o in O}; pk = {o: bk[o] * (1 + g(L3 + 'MARGIN_KONSTR', t, o=o)) for o in O}
    pj = {o: g(L3 + 'PORSI_JAMINAN', t, o=o) for o in O}; jamin = {o: pk[o] * pj[o] for o in O}
    ukh = {o: bk[o] * f1 * g(L3 + 'HARI_UTANG_KONTRAKTOR', t) / D for o in O}   # K-35b angka 1: menurut hari
    ukb = {o: P['uk'][o] + bk[o] * f1 for o in O}                                # K-35b angka 2: batas per perjanjian (revisi 11)
    uk = {o: min(ukh[o], ukb[o]) for o in O}
    b_ki, b_rk = P['ki'] * g('L1.12.BUNGA_PCT', t, f=KI) / 12, P['rk'] * g('L1.12.BUNGA_PCT', t, f=RKR) / 12
    bkap = {o: min(P['HAK'][o] * g(L3 + 'TARIF_BUNGA_KAPITAL', t, o=o) / 12, b_ki + b_rk) for o in O}
    kwj = {o: g(L3 + 'KEWAJIBAN_TETAP', t, o=o) for o in O}
    th = {o: pk[o] - jamin[o] + bkap[o] + kwj[o] for o in O}
    pl = {o: g(L3 + 'PORSI_LALIN_KONSESI', t, o=o) for o in O}; ll = {o: sm(v['jt']) * pl[o] for o in O}
    sisa = {o: raw(L3 + 'SISA_LALIN_PROYEKSI', t, o=o) for o in O}
    pa = {o: min(F(1), ll[o] / F(sisa[o])) if sisa[o] is not None else F(0) for o in O}
    am = {o: (P['HAK'][o] + th[o]) * pa[o] for o in O}; HAK = {o: P['HAK'][o] + th[o] - am[o] for o in O}
    be = {o: P['PIUT_KONS'][o] * g(L3 + 'SUKU_EFEKTIF', t, o=o) / 12 for o in O}; ks = {o: g(L3 + 'PEMBAYARAN_KETERSEDIAAN', t, o=o) for o in O}
    PIK = {o: P['PIUT_KONS'][o] + jamin[o] + be[o] - ks[o] for o in O}
    bh = {o: NT * pl[o] * g(L3 + 'PERSEN_BAGI_HASIL', t, o=o) for o in O}; setb = dict(P['UTANG_BAGI'])
    UBG = {o: P['UTANG_BAGI'][o] + bh[o] - setb[o] for o in O}
    akl = {o: P['LIAB_KONS'][o] * g(L3 + 'TARIF_AKRESI', t, o=o) / 12 for o in O}; bt = {o: g(L3 + 'BAYAR_TETAP', t, o=o) for o in O}
    LK = {o: P['LIAB_KONS'][o] + kwj[o] + akl[o] - bt[o] for o in O}
    sik = {o: raw(L3 + 'SIKLUS_PEML', t, o=o) for o in O}
    tp = {o: g(L3 + 'ESTIMASI_BESAR', t, o=o) / F(sik[o]) if sik[o] is not None else F(0) for o in O}
    akp = {o: P['PROVISI'][o] * g(L3 + 'DISKONTO_PEML', t, o=o) / 12 for o in O}; pb = {o: g(L3 + 'PEKERJAAN_BESAR', t, o=o) for o in O}
    PRV = {o: P['PROVISI'][o] + tp[o] + akp[o] - pb[o] for o in O}
    kk = {o: g(L3 + 'KLAIM_KOMP', t, o=o) for o in O}; tk = {o: g(L3 + 'TERIMA_KOMP', t, o=o) for o in O}
    PKO = {o: P['PIUT_KOMP'][o] + kk[o] - tk[o] for o in O}
    denda = sum(g(L3 + 'HARI_LANGGAR', t, o=o) * g(L3 + 'DENDA_PER_HARI', t, o=o) for o in O)
    blb = {c: kapn[c] * g(L3 + 'PERSEN_BIAYA_PENERBIT', t, c=c) for c in C}
    bersih = {c: neto[c] + sm(pk) * g(L3 + 'PORSI_KANAL_KONSTRUKSI', t, c=c) + sm(kk) * g(L3 + 'PORSI_KANAL_KOMPENSASI', t, c=c) for c in C}
    pend = sm(bersih)
    # K-18, 19, 19a
    trm = {c: g(L3 + 'TERIMA_MUKA_KANAL', t, c=c) for c in C}
    dia = {c: sum(g(L3 + 'TERIMA_MUKA_KANAL', tj, c=c) / g(L3 + 'MASA_MUKA_KANAL', tj, c=c) for tj in T
                  if g(L3 + 'TERIMA_MUKA_KANAL', tj, c=c) and mi(tj) <= mi(t) < mi(tj) + g(L3 + 'MASA_MUKA_KANAL', tj, c=c)) + F(0) for c in C}
    muka = {c: P['muka'][c] + trm[c] - dia[c] for c in C}
    jt_, jk_ = ({c: g(L3 + n, t, c=c) for c in C} for n in ('JAMINAN_TERIMA', 'JAMINAN_KEMBALI'))
    dep = {c: P['dep'][c] + jt_[c] - jk_[c] for c in C}
    ak = {c: kapn[c] * g(L3 + 'HARI_TAGIH_KOMERSIAL', t, c=c) / D for c in C}
    # K-37
    hpp_ops = sm(co['hpt']); hpp = hpp_ops + co['idle'] + sm(bk) + sm(am) + sm(bh) + sm(tp) + sm(blb)
    tunai = sm(co['tunai']) + sm(co['en']) + sm(blb)
    # F, G
    kn = {c: g('L1.13.PORSI_KENA_PPN', t, c=c) for c in C}
    piut = {c: (neto[c] - dia[c]) * (1 + kn[c] * ppn) * g('L1.14.DSO', t, c=c) / D for c in C}
    ckpn = {c: piut[c] * g('L1.14.CKPN_PCT', t, c=c) for c in C}; bck = sm(ckpn) - sm(P['ckpn'])
    kom = sum(bersih[c] * g('L1.8.KOMISI_PCT', t, c=c) for c in C); pro = g('L1.8.PROMOSI_DASAR', t) * I
    pj_ = {u: sum(FA[t][a_]['peny'] for a_ in A if TUJ[a_] == u) for u in ANG['u']}
    bj = kom + pro + SD[t]['JUAL']['tot'] + pj_['JUAL'] + bck
    ga = {k: g(f'L1.10.{k}_DASAR', t, d=DEPT) * I for k in GA}; gat = sm(ga)
    imbb = g('L1.9.IMBALAN_KERJA', t); bsm = g('L1.18.BIAYA_BERSAMA', t) * g('L1.18.PORSI_ENTITAS', t)
    bu = gat + SD[t]['UMUM']['tot'] + pj_['UMUM'] + imbb + PP[t]['amort'] + bsm
    # N laba rugi
    llep = sum(FA[t][a_]['laba'] for a_ in A); inl = g('L1.15.LAIN_LAIN', t); pvb, pvp = g('L1.12.PROVISI_BEBAN', t), g('L1.12.PROVISI_PAKAI', t)
    lain = llep + sm(be) - denda + inl - pvb; ebit = pend - hpp - bj - bu + lain
    peny_at = sum(FA[t][a_]['peny'] for a_ in A); peny = peny_at + LS[t]['peny'] + sm(am)
    pdb = g('L1.15.PDPT_BUNGA', t); keu = b_ki + b_rk + LS[t]['bunga'] + sm(akl) + sm(akp) - sm(bkap) - pdb; lsp = ebit - keu
    lsp_y, kor_y = P['lsp_y'] + lsp, P['kor_y'] + g('L1.13.KOREKSI', t); pph_y = max(F(0), lsp_y + kor_y) * g('L1.13.TARIF_PPH', t)
    pph = pph_y - P['pph_y']; dta = g('L1.13.PAJAK_TANGGUHAN_SALDO', t); bt_ = P['dta'] - dta; lb = lsp - pph - bt_
    uu = g('L1.9.UKUR_ULANG', t)
    # L PPN, PPh
    ppk = sum((neto[c] - dia[c] + trm[c]) * kn[c] for c in C) * ppn
    dl = gat + tunai + pro; capex = sum(FA[t][a_]['capex'] for a_ in A); dk = sm(bk) + sm(pb)
    ppm = (BH[t]['brp'] + dl + capex + dk) * ppn * g('L1.13.PORSI_PPN_MASUKAN', t)
    setor = max(F(0), P['ppn']); p25, p29 = g('L1.13.PPH25', t), g('L1.13.BAYAR_PPH29', t); pes = g('L1.9.BAYAR_PESANGON', t)
    x.update(rev=rev, kapn=kapn, lay=lay, neto=neto, NT=NT, bk=bk, pk=pk, pj=pj, jamin=jamin, uk=uk, ukh=ukh, ukb=ukb, b_ki=b_ki, b_rk=b_rk, bkap=bkap, kwj=kwj, th=th,
             pl=pl, ll=ll, sisa=sisa, pa=pa, am=am, HAK=HAK, be=be, ks=ks, PIUT_KONS=PIK, bh=bh, setb=setb, UTANG_BAGI=UBG, akl=akl, bt=bt,
             LIAB_KONS=LK, tp=tp, akp=akp, pb=pb, PROVISI=PRV, kk=kk, tk=tk, PIUT_KOMP=PKO, denda=denda, blb=blb, bersih=bersih, pend=pend,
             trm=trm, dia=dia, muka=muka, jt_=jt_, jk_=jk_, dep=dep, ak=ak, hpp_ops=hpp_ops, hpp=hpp, tunai=tunai, piut=piut, ckpn=ckpn, bck=bck,
             kom=kom, pro=pro, pj_=pj_, bj=bj, ga=ga, gat=gat, imbb=imbb, bsm=bsm, bu=bu, llep=llep, inl=inl, pvb=pvb, pvp=pvp, lain=lain,
             ebit=ebit, peny_at=peny_at, peny=peny, pdb=pdb, keu=keu, lsp=lsp, lsp_y=lsp_y, kor_y=kor_y, pph_y=pph_y, pphb=pph, dta=dta, bt_=bt_,
             lb=lb, uu=uu, ocib=-uu, ppk=ppk, dl=dl, capex=capex, dk=dk, ppm=ppm, setor=setor, p25=p25, p29=p29, pes=pes,
             ppn=P['ppn'] + ppk - ppm - setor, pph=P['pph'] + pph - p25 - p29, oci=P['oci'] - uu, modal=P['modal'], sl=P['sl'] + lb,
             ub=BH[t]['brp'] * f1 * g('L1.14.DPO_BAHAN', t) / D, ul=dl * f1 * g('L1.14.DPO_LAIN', t) / D,
             akr=(gat + tunai) * g('L1.12.HARI_AKRUAL', t) / D, imb=P['imb'] + imbb - pes + uu, prov=P['prov'] + pvb - pvp,
             ug=sum(SD[t][k]['ug'] for k in K), ubp=sum(SD[t][k]['ub'] for k in K), thr=sum(SD[t][k]['thr1'] for k in K),
             bon=sum(SD[t][k]['bon1'] for k in K), pers=BH[t]['r1'], prepaid=PP[t]['akhir'], rou=LS[t]['rou'], liab_sewa=LS[t]['liab'],
             fa_h=sum(FA[t][a_]['h'] for a_ in A), fa_ak=sum(FA[t][a_]['ak'] for a_ in A), adp=sum(FA[t][a_]['adp'] for a_ in A))
    neraca(x)
    # arus kas
    ang = g('L1.12.ANGSURAN', t, f=KI); hsl = sum(FA[t][a_]['hasil'] for a_ in A)
    op = lb + peny + bt_ - llep - (x['mka'] - P['mka']) + (x['mkl'] - P['mkl']) - uu
    inv = hsl - capex - sm(th); fin0 = -ang - LS[t]['pokok']; kp = P['kas'] + op + inv + fin0
    kmin = g('L1.12.KAS_MIN', t); plaf = g('L1.12.PLAFON', t, f=RKR)
    rv = min(kmin - kp, plaf - P['rk']) if kp < kmin else -min(kp - kmin, P['rk'])
    x.update(ang=ang, hsl=hsl, op=op, inv=inv, fin0=fin0, kp=kp, kmin=kmin, rv=rv, fin=fin0 + rv, kas=kp + rv, ki=P['ki'] - ang, rk=P['rk'] + rv)
    total(x)
    # kas metode langsung: pemeriksaan silang yang tidak memakai laba, mka, atau mkl
    sdm = (sum(SD[t][k]['gaji'] + SD[t][k]['har'] + SD[t][k]['bpjs'] + SD[t][k]['thrb'] + SD[t][k]['bonb'] for k in K)
           - (x['ug'] - P['ug']) - (x['ubp'] - P['ubp']))
    masuk = (sum((neto[c] - dia[c] + trm[c]) * (1 + kn[c] * ppn) for c in C) - (sm(piut) - sm(P['piut'])) - (sm(ak) - sm(P['ak']))
             + sm(jt_) - sm(jk_) + sm(tk) + sm(ks) + hsl + pdb + inl)
    keluar = (BH[t]['brp'] * f1 - (x['ub'] - P['ub']) + dl * f1 - (x['ul'] - P['ul']) - (x['akr'] - P['akr']) + kom + bsm + sdm + pes + pvp
              + PP[t]['bayar'] + capex * f1 + LS[t]['bayar'] + b_ki + b_rk + ang + setor + p25 + p29
              + sm(bk) * f1 - (sm(uk) - sm(P['uk'])) + sm(pb) * f1 + sm(setb) + sm(bt) + denda)
    x['kasl'] = P['kas'] + masuk - keluar + rv
    # memo O.1
    x['yield'] = (NT + sm(kk) + sm(be)) / v['lalin']; x['biaya'] = (hpp - sm(bk)) / v['lalin']
    x['pml'] = (BH[t]['tipe'][LJ] + co['pool'][G[6]] + co['pool'][G[5]] + co['gerak'][G[5]]) / v['sedia'][LJ]
    x['fadp'] = sum((HAK[o] for o in O if sisa[o] is None), F(0))
    R[t] = P = x

def periksa():
    o_ = []; ad = lambda t, n, z: o_.append((t, n, z))
    tb0 = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}
    ad('awal', 'jumlah tb_awal', sm(tb0)); ad('awal', 'aset - liab - ekuitas', BUKA['aset'] - BUKA['liab'] - BUKA['ek'])
    for n, z in [('KAS', BUKA['kas']), ('PIUTANG', sm(BUKA['piut'])), ('K17_HAK_KONSESI', sm(BUKA['HAK'])), ('SALDO_LABA', -BUKA['sl']),
                 ('UTANG_BANK', -BUKA['ki'] - BUKA['rk']), ('UTANG_THR', -BUKA['thr']), ('UTANG_GAJI', -BUKA['ug']), ('UTANG_BPJS', -BUKA['ubp']),
                 ('ASET_TETAP', BUKA['fa_h']), ('AKUM', -BUKA['fa_ak']), ('K17_UTANG_KONTRAKTOR', -sm(BUKA['uk'])),
                 ('K17_PROVISI_PEML', -sm(BUKA['PROVISI'])), ('UTANG_PPN', -BUKA['ppn']), ('UTANG_PPH', -BUKA['pph'])]:
        ad('awal', 'tb_awal vs saldo_awal ' + n, tb0[n] - z)
    for t in T:
        x, v, co, p = R[t], V[t], CO[t], R[t]['p']
        ad(t, 'aset - liabilitas - ekuitas', x['aset'] - x['liab'] - x['ek'])
        ad(t, 'kas awal + arus bersih - kas akhir', p['kas'] + x['op'] + x['inv'] + x['fin'] - x['kas'])
        ad(t, 'kas tidak langsung - kas langsung', x['kas'] - x['kasl'])
        ad(t, 'pool dasar - alokasi - menganggur', sm(co['pool']) - sum(sm(co['alok'][q]) for q in TP) - co['idle'])
        ad(t, 'bagian mengikuti kegiatan - beban ke tipe', sm(co['gerak']) - sm(co['og']))
        ad(t, 'SDM langsung - upah tipe', SD[t]['LANGSUNG']['tot'] - sm(co['upah']))
        ad(t, 'material tipe - pemakaian Rp', sm(BH[t]['tipe']) - BH[t]['urp'])
        ad(t, 'pendapatan konstruksi - dijamin - ke hak', sm(x['pk']) - sm(x['jamin']) - (sm(x['th']) - sm(x['bkap']) - sm(x['kwj'])))
        for o in O:
            bay = p['uk'][o] + x['bk'][o] * F(111, 100) - x['uk'][o]
            ad(t, 'utang kontraktor: bayar tidak negatif ' + o, min(F(0), bay)); ad(t, 'utang kontraktor = hari atau batas ' + o, (x['uk'][o] - x['ukh'][o]) * (x['uk'][o] - x['ukb'][o]))
            ad(t, 'mutasi hak ' + o, p['HAK'][o] + x['th'][o] - x['am'][o] - x['HAK'][o])
            ad(t, 'mutasi piutang konsesi ' + o, p['PIUT_KONS'][o] + x['jamin'][o] + x['be'][o] - x['ks'][o] - x['PIUT_KONS'][o])
            ad(t, 'utang bagi hasil = beban bulan itu ' + o, x['UTANG_BAGI'][o] - x['bh'][o])
            ad(t, 'mutasi liabilitas konsesi ' + o, p['LIAB_KONS'][o] + x['kwj'][o] + x['akl'][o] - x['bt'][o] - x['LIAB_KONS'][o])
            ad(t, 'mutasi provisi ' + o, p['PROVISI'][o] + x['tp'][o] + x['akp'][o] - x['pb'][o] - x['PROVISI'][o])
            assert x['bkap'][o] < x['b_ki'] + x['b_rk'] or x['bkap'][o] == 0
        for c in C: ad(t, 'mutasi di muka ' + c, p['muka'][c] + x['trm'][c] - x['dia'][c] - x['muka'][c])
        ad(t, 'mutasi PPN', p['ppn'] + x['ppk'] - x['ppm'] - x['setor'] - x['ppn']); ad(t, 'mutasi utang PPh', p['pph'] + x['pphb'] - x['p25'] - x['p29'] - x['pph'])
        ad(t, 'mutasi bahan Rp', BH[t]['r0'] + BH[t]['brp'] - BH[t]['urp'] - BH[t]['r1'])
    # angka contoh yang disebut KEBIJAKAN (dibulatkan ke rupiah)
    J_, F_, M_ = T
    for n, a_, b_ in [('K-16 neto Jan', R[J_]['NT'], 40361310000), ('K-16 pend Jan', R[J_]['pend'], 62741310000), ('K-31 idle Feb', CO[F_]['idle'], 228975780),
                      ('K-35b rel Jan', R[J_]['uk'][REL], 12890322581), ('K-35b tol Mar', R[M_]['uk'][TOL], 5550000000), ('K-35b tol Mar menurut hari', R[M_]['ukh'][TOL], 8056451613), ('K-35c Jan', R[J_]['bkap'][BDR], 2533333333), ('K-35d Jan', R[J_]['th'][BDR], 10021333333),
                      ('K-35e lalin tol Jan', R[J_]['ll'][TOL], 2179600), ('K-35g tol Jan', R[J_]['bh'][TOL], 322890480), ('K-52 Jan', SD[J_]['LANGSUNG']['har'], 138000000),
                      ('K-52 Feb', SD[F_]['LANGSUNG']['har'], 99840000), ('K-64 PV', PV, 3862047803), ('K-63 laba', R[M_]['llep'], 468750000),
                      ('K-80 Jan', R[J_]['ppk'], 4681744100), ('K-82 Jan', R[J_]['ppn'], 1383123494), ('K-82 Feb', R[F_]['ppn'], -129100248),
                      ('K-71 kas Mar', R[M_]['kas'], 40000000000)]: ad('contoh', n, F(rnd(a_) - b_))
    return o_
if __name__ == '__main__':
    for t in T:
        x = R[t]
        for n in 'pend hpp bj bu lain ebit keu lsp pphb lb kas op inv fin0 rv rk ppn pph mka mkl aset liab ek'.split(): print(t, n, fmt(x[n], 2))
        print(t, 'okup', float(V[t]['okup']), 'fs', float(V[t]['fs']), 'idle', fmt(CO[t]['idle']), 'yield', float(x['yield']), 'biaya', float(x['biaya']), 'pml', fmt(x['pml']), 'liab+ek', fmt(x['liab'] + x['ek']))
    z = periksa(); print('periksa', len(z), 'tidak nol:', [(a_, b_, float(c_)) for a_, b_, c_ in z if c_])
    print('isian belum dipakai:', sorted({k[0] for k in IS if k not in TERPAKAI}))
    print('saldo awal belum dipakai:', sorted({k[0] for k in SA if k not in SAPAKAI}))
