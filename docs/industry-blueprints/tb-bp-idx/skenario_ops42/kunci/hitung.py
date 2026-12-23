# Hitung tangan KUNCI OPS-42 (E1 depot + E6 armada), langsung dari KEBIJAKAN.md OPS-42 dan masukan/ apa adanya.
# Tidak membaca registry/mesin. Presisi penuh (Fraction); pembulatan hanya saat menulis kunci.
import csv
from fractions import Fraction as F

OUT = '/home/claude/backtest/OPS-42'
MAS = OUT + '/masukan'

def baca(f): return list(csv.DictReader(open(f, encoding='utf-8')))
PER = baca(MAS + '/periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
assert all(r['status'] == 'BP' for r in PER)
ANG = baca(MAS + '/anggota.csv')
def ang(d, l): return [r['anggota'] for r in ANG if r['dimensi'] == d and r['lingkup'] == l]
P, C, RR, S = ang('p', 'E1'), ang('c', 'E1'), ang('r', 'E1'), ang('s', 'E1')
G1, G6, V, M = ang('g', 'E1'), ang('g', 'E6'), ang('v', 'E6'), ang('m', 'E6')
K, A, DEP, FAS, LEASE = ang('k', 'L1'), ang('a', 'L1'), ang('d', 'L1'), ang('f', 'L1'), ang('l', 'L1')
BBM, LPG, CURAH = P
TT, TG, TB = V
assert len(G1) == 10 and len(G6) == 9 and ang('c', 'E6') == C == ang('c', 'L1')

IS = {}
for r in baca(MAS + '/isian.csv'):
    k = (r['id'], r['indeks'], r['periode']); assert k not in IS, k
    IS[k] = r['nilai']
DIPAKAI = set()
def X(id_, t='*', teks=False, **kw):
    """isian berperiode menimpa '*'; kosong = nol (K-04)"""
    idx = '|'.join(f'{a}={b}' for a, b in kw.items())
    for per in (t, '*'):
        if (id_, idx, per) in IS:
            DIPAKAI.add((id_, idx, per)); v = IS[(id_, idx, per)]
            return v if teks else F(v)
    return None if teks else F(0)
SA = {(r['id'], r['indeks']): F(r['nilai']) for r in baca(MAS + '/saldo_awal.csv')}
TB0 = {r['akun']: F(r['nilai']) for r in baca(MAS + '/tb_awal.csv')}
SA_PAKAI = set()
def O(id_, **kw):
    k = (id_, '|'.join(f'{a}={b}' for a, b in kw.items())); SA_PAKAI.add(k)
    return SA.get(k, F(0))
assert not any(k[0].startswith('L1.17.') and k[0] != 'L1.17.SKEN_VOL' for k in IS)      # K-08: skenario kosong, faktor 1
def sken_vol(t): return 1 + X('L1.17.SKEN_VOL', t)          # K-08: masuk satu kali di volume jual dan satu kali di trip armada
# K-128a: pelepasan unit kelolaan dan docking kosong
assert not any(k[0] in ('L2.E6.UNIT_LEPAS_KELOLA', 'L2.E6.HASIL_LEPAS_UNIT', 'L2.E6.UNIT_SISA_UMUR', 'L2.E6.DOCKING_BAYAR') for k in IS)
def mi(ym):
    y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
def nx(i): return T[min(i + 1, len(T) - 1)]                # K-03
def bagi(a, b): return a / b if b else F(0)
def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())

# ------------------------------------------------------------ K-05, K-07
HK = {t: DAYS[t] - X('L1.1.HARI_LIBUR', t) for t in T}
II, IU = {}, {}
a = b = F(1)
for t in T:
    a *= 1 + X('L1.1.INFLASI', t); b *= 1 + X('L1.1.NAIK_UPAH', t); II[t], IU[t] = a, b
L3 = 'L3.OPS42.'

# ------------------------------------------------------------ B.1 volume dan pendapatan (K-10..K-14)
REV = {t: {} for t in T}; PENUH = {t: {} for t in T}; BUTUHV = {t: {} for t in T}
for t in T:
    for p in P:
        BUTUHV[t][p] = sum(X(L3 + 'VOLUME_DIBUTUHKAN', t, p=p, c=c) for c in C)
        PENUH[t][p] = min(F(1), X(L3 + 'ALOKASI_PEMASOK', t, p=p) / BUTUHV[t][p]) if BUTUHV[t][p] else F(0)
        for c in C:
            vd = X(L3 + 'VOLUME_DIBUTUHKAN', t, p=p, c=c) * PENUH[t][p]; v = vd * sken_vol(t)
            h = X(L3 + 'HARGA_JUAL', t, p=p, c=c)
            pot = v * h * X('L2.E1.DISKON_PCT', t, p=p, c=c)
            REV[t][(p, c)] = dict(v=v, vd=vd, h=h, kot=v * h, pot=pot, neto=v * h - pot)
JUAL = {t: {p: sum(REV[t][(p, c)]['v'] for c in C) for p in P} for t in T}
NETO = {t: {c: sum(REV[t][(p, c)]['neto'] for p in P) for c in C} for t in T}

# ------------------------------------------------------------ D.1 pembelian dan persediaan depot (K-24..K-28b)
INV = {t: {} for t in T}
for p in P:
    su, sv = O('L2.E1.STOK_UNIT', p=p), O('L2.E1.SALDO_DAGANG', p=p)
    assert O('L2.E1.PENYISIHAN_SALDO', p=p) == 0
    for i, t in enumerate(T):
        j, jn = JUAL[t][p], JUAL[nx(i)][p]
        spct = X(L3 + 'SUSUT_TANGKI_PCT', t, p=p) + X(L3 + 'SUSUT_ANGKUT_PCT', t, p=p)
        susut = su * bagi(spct * j, su)
        hari = X(L3 + 'LEAD_TIME_TEBUS', t, p=p) + X(L3 + 'SIKLUS_TEBUS', t, p=p) + X(L3 + 'HARI_PENGAMAN', t, p=p)
        target = jn * hari / DAYS[t]
        butuh = max(F(0), j + susut + target - su); assert butuh > 0
        st_ = X(L3 + 'SUSUT_TERIMA_PCT', t, p=p)
        beli = butuh / (1 - st_); masuk = beli * (1 - st_); klaim_u = beli * st_
        akhir = su + masuk - j - susut
        hb = X(L3 + 'HARGA_BELI', t, p=p); beli_rp = beli * hb
        rpct = sum(X(L3 + 'PORSI_PEMASOK', t, p=p, r=r) * X('L2.E1.RABAT_BELI_PCT', t, r=r) for r in RR)
        # K-27: klaim dinilai harga beli TANPA biaya proses sendiri; biaya proses kosong (bila terisi, nilai masuk stok perlu ditambah)
        assert not any(k[0] == 'L2.E1.BIAYA_PROSES_UNIT' for k in IS)
        rabat = beli_rp * rpct; klaim = klaim_u * hb; komp = su * X('L2.E1.PP_UNIT', t, p=p)
        avg = bagi(sv + beli_rp - klaim - rabat - komp, su + masuk)
        hpp, bs = j * avg, susut * avg
        ev = sv + beli_rp - klaim - rabat - komp - hpp - bs
        INV[t][p] = dict(su=su, sv=sv, j=j, jn=jn, spct=spct, susut=susut, hari=hari, target=target, butuh=butuh, st=st_, beli=beli,
                         masuk=masuk, klaim_u=klaim_u, akhir=akhir, hb=hb, beli_rp=beli_rp, rpct=rpct, rabat=rabat, klaim=klaim,
                         komp=komp, avg=avg, hpp=hpp, bs=bs, ev=ev, ins=j * X('L2.E1.INSENTIF_UNIT', t, p=p),
                         biayai=ev * X('L2.E1.PORSI_DIBIAYAI', t, p=p))
        su, sv = akhir, ev

# ------------------------------------------------------------ pemasok (K-28c) dan pembiayaan stok (K-28d)
PR = {t: {} for t in T}; FIN = {}
pp0 = {r: O('L2.E1.PIUTANG_PRINSIPAL', r=r) for r in RR}; um0 = {r: O('L2.E1.UM_PRINSIPAL', r=r) for r in RR}
pemb = O('L2.E1.SALDO_PEMBIAYAAN')
for t in T:
    for r in RR:
        por = {p: X(L3 + 'PORSI_PEMASOK', t, p=p, r=r) for p in P}
        kik = sum((INV[t][p]['klaim'] + INV[t][p]['ins'] + INV[t][p]['komp']) * por[p] for p in P)
        beli_r = sum(INV[t][p]['beli_rp'] * por[p] for p in P)
        rab = beli_r * X('L2.E1.RABAT_BELI_PCT', t, r=r)
        hit = kik + rab; tolak = hit * X(L3 + 'KLAIM_DITOLAK_PCT', t, r=r)
        piut = (hit - tolak) * X(L3 + 'HARI_TAGIH_KLAIM', t, r=r) / DAYS[t]
        um = X(L3 + 'UANG_MUKA_TEBUSAN', t, r=r)
        PR[t][r] = dict(kik=kik, beli_r=beli_r, rab=rab, hit=hit, tolak=tolak, piut0=pp0[r], piut=piut, um0=um0[r], um=um)
        pp0[r], um0[r] = piut, um
    s_ = sum(INV[t][p]['biayai'] for p in P)
    FIN[t] = dict(awal=pemb, saldo=s_, bunga=pemb * X('L2.E1.BUNGA_STOK_PCT', t) / 12); pemb = s_

# ------------------------------------------------------------ C.1 kapasitas depot (K-20..K-23, K-31)
CAP = {}
for t in T:
    y = {n: {s: X('L2.E1.' + n, t, s=s) for s in S} for n in
         ('SHIFT', 'JAM_SHIFT', 'LINI', 'HENTI_PCT', 'KAP_JAM', 'ORANG_PER_LINI', 'BOBOT_MASUK', 'BOBOT_KELUAR')}
    av = {s: HK[t] * y['SHIFT'][s] * y['JAM_SHIFT'][s] * y['LINI'][s] * (1 - y['HENTI_PCT'][s]) for s in S}
    kap = {s: av[s] * y['KAP_JAM'][s] for s in S}
    ua = {(p, s): INV[t][p]['beli'] * y['BOBOT_MASUK'][s] + JUAL[t][p] * y['BOBOT_KELUAR'][s] for p in P for s in S}
    jm = {(p, s): ua[(p, s)] * X('L2.E1.JAM_MESIN_UNIT', t, p=p, s=s) for p in P for s in S}
    jo = {(p, s): ua[(p, s)] * X('L2.E1.JAM_ORANG_UNIT', t, p=p, s=s) for p in P for s in S}
    ua_s, jm_s, jo_s = ({s: sum(q[(p, s)] for p in P) for s in S} for q in (ua, jm, jo))
    jm_p, jo_p = ({p: sum(q[(p, s)] for s in S) for p in P} for q in (jm, jo))
    joav = {s: y['ORANG_PER_LINI'][s] * y['LINI'][s] * y['SHIFT'][s] * y['JAM_SHIFT'][s] * HK[t] for s in S}
    r1, r2, r3 = ({s: bagi(q[s], z[s]) for s in S} for q, z in ((jm_s, av), (ua_s, kap), (jo_s, joav)))
    ut = {s: max(r1[s], r2[s], r3[s]) for s in S}
    ruang = sum(INV[t][p]['akhir'] * X(L3 + 'RUANG_PER_UNIT', t, p=p) for p in P)
    ur = bagi(ruang, X(L3 + 'KAP_TANGKI', t)); ac = max(max(ut.values()), ur)
    CAP[t] = dict(av=av, kap=kap, ua=ua, ua_s=ua_s, jm_s=jm_s, jo_s=jo_s, jm_p=jm_p, jo_p=jo_p, joav=joav, r1=r1, r2=r2, r3=r3,
                  ut=ut, umax=max(ut.values()), ruang=ruang, ur=ur, ac=ac, fs=min(F(1), ac / X(L3 + 'UTIL_NORMAL_DEPOT', t)),
                  jm_tot=sum(jm_p.values()), jo_tot=sum(jo_p.values()))

# ------------------------------------------------------------ E.3 trip (K-150), B.2 armada (K-110, K-111), jarak (K-120)
BAWA = {TT: [BBM], TG: [LPG, CURAH], TB: []}
ARM = {t: {} for t in T}
unit = {v: O('L2.E6.UNIT_AKHIR', v=v) for v in V}
for t in T:
    for v in V:
        sedia = unit[v]; msk = X(L3 + 'UNIT_MASUK', t, v=v); klr = X(L3 + 'UNIT_KELUAR', t, v=v)
        hs = HK[t] + X(L3 + 'HARI_LIBUR_OPERASI', t, v=v) - X(L3 + 'HARI_SERVIS', t, v=v)
        awak = sedia * X(L3 + 'AWAK_PER_UNIT', t, v=v)
        mua = {c: min(X(L3 + 'ISI_PER_TRIP', t, v=v, c=c), X(L3 + 'KAP_ISI', t, v=v)) for c in C}
        dim = {c: sum(REV[t][(p, c)]['vd'] / (1 - X(L3 + 'SUSUT_ANGKUT_PCT', t, p=p)) for p in BAWA[v]) for c in C}
        trip_d = {c: bagi(dim[c], mua[c]) for c in C}              # K-150: trip dasar, sebelum skenario volume
        trip = {c: trip_d[c] * sken_vol(t) for c in C}             # K-112: trip armada
        jb = sum(trip[c] * X(L3 + 'KM_TRIP', t, v=v, c=c) for c in C)
        jt = bagi(jb, 1 - X(L3 + 'KOSONG_BALIK', t, v=v))
        uj = sum(trip[c] * X(L3 + 'UJ_TRIP', t, v=v, c=c) for c in C) * II[t]
        premi = sum(trip[c] * X(L3 + 'PREMI_TRIP', t, v=v, c=c) for c in C) * IU[t]
        servis = (jt * X(L3 + 'SERVIS_KM', t, v=v) + sedia * X('L2.E6.SERVIS_BULAN_UNIT', t, v=v)) * II[t]
        dar = X('L2.E6.DARURAT', t, v=v); pulih = dar * X('L2.E6.KLAIM_PULIH_PCT', t, v=v)
        unit[v] = sedia + msk - klr
        ARM[t][v] = dict(sedia=sedia, msk=msk, klr=klr, akhir=unit[v], hs=hs, uh=sedia * hs, awak=awak, oh=awak * hs, mua=mua, dim=dim,
                         trip=trip, trip_d=trip_d, jb=jb, jt=jt, uj=uj, premi=premi, servis=servis, dar=dar, pulih=pulih,
                         terpakai=bagi(sum(trip.values()), X(L3 + 'TRIP_PER_HARI', t, v=v)))

# ------------------------------------------------------------ input operasi (K-121..K-123)
def std(v, m, t):
    return {'solar': lambda: X(L3 + 'KONSUMSI_SOLAR', t, v=v), 'ban': lambda: X(L3 + 'BAN_PER_KM', t, v=v),
            'pelumas': lambda: X('L2.E6.STANDAR', t, v=v, m=m)}[m]()
def hrg(m, t):
    return {'solar': lambda: X(L3 + 'HARGA_SOLAR', t), 'ban': lambda: X(L3 + 'HARGA_BAN', t),
            'pelumas': lambda: X('L2.E6.HARGA_LOKAL', t, m=m)}[m]()
PAK = {t: {(v, m): ARM[t][v]['jt'] * std(v, m, t) * (1 + X('L2.E6.SELISIH_PAKAI', t, m=m)) for v in V for m in M} for t in T}
INP = {t: {} for t in T}
for m in M:
    su, sv = O('L2.E6.STOK_UNIT', m=m), O('L2.E6.SALDO_BAHAN', m=m)
    for i, t in enumerate(T):
        pk, pn = (sum(PAK[q][(v, m)] for v in V) for q in (t, nx(i)))
        target = pn * X('L2.E6.DIO_INPUT', t, m=m) / DAYS[t]
        beli = max(F(0), pk + target - su); assert beli > 0
        ak = su + beli - pk; h = hrg(m, t); br = beli * h
        avg = bagi(sv + br, su + beli); ev = sv + br - pk * avg
        INP[t][m] = dict(su=su, sv=sv, pk=pk, pn=pn, target=target, beli=beli, ak=ak, h=h, br=br, avg=avg, nilai=pk * avg, ev=ev)
        su, sv = ak, ev
for t in T:
    for v in V:
        kel = {m: X(L3 + 'KELOMPOK_INPUT', t, teks=True, m=m) for m in M}
        ARM[t][v]['bbm'] = sum(PAK[t][(v, m)] * INP[t][m]['avg'] for m in M if kel[m] == 'BBM')
        ARM[t][v]['awat'] = sum(PAK[t][(v, m)] * INP[t][m]['avg'] for m in M if kel[m] == 'PERAWATAN')

# ------------------------------------------------------------ unit baru (K-128)
UB = {t: {} for t in T}
for v in V:
    nb = O('L2.E6.ASET_UNIT_SALDO', v=v); beli_h = []; uk_, bruto, cic_lepas = O('L2.E6.UNIT_KELOLA', v=v), O('L2.E6.BRUTO_BARU', v=v), F(0)
    assert nb == 0 and O('L2.E6.UNIT_KELOLA', v=v) == 0 and O('L2.E6.DOCKING_SALDO', v=v) == 0
    for t in T:
        b_ = ARM[t][v]['msk'] * X('L2.E6.HARGA_UNIT', t, v=v); um = X('L2.E6.UMUR_UNIT', t, v=v)
        beli_h.append((t, b_))
        # K-128a (laten, nol di sini): porsi lepas rata-rata per kelas; cicilan pembelian yang dilepas berhenti sejak bulan lepas
        lp = X('L2.E6.UNIT_LEPAS_KELOLA', t, v=v); porsi = bagi(lp, uk_); br_l, nb_l = porsi * bruto, porsi * nb
        cic_lepas += bagi(br_l, um); bruto += b_ - br_l; uk_ += ARM[t][v]['msk'] - lp
        cic = sum(bagi(q, um) for tt, q in beli_h if mi(t) - mi(tt) < um) - cic_lepas
        pn_ = max(F(0), min(cic, nb + b_ - nb_l))
        UB[t][v] = dict(nb0=nb, beli=b_, peny=pn_, nb=nb + b_ - pn_ - nb_l); nb = UB[t][v]['nb']

# ------------------------------------------------------------ I. aset register (K-60..K-63)
FA = {t: {} for t in T}; TUJ = {a_: X('L1.11.TUJUAN', teks=True, a=a_) for a_ in A}
for a_ in A:
    h, ak, adp = O('L1.11.HARGA', a=a_), O('L1.11.AKUM', a=a_), O('L1.11.ADP', a=a_)
    assert h == X('L1.11.HARGA_AWAL', a=a_) and ak == X('L1.11.AKUM_AWAL', a=a_)
    um, sisa = X('L1.11.UMUR', a=a_), X('L1.11.NILAI_SISA', a=a_)
    tgl, siap, lepas = (X(q, teks=True, a=a_) for q in ('L1.11.TGL', 'L1.11.BULAN_SIAP', 'L1.11.BULAN_LEPAS'))
    for t in T:
        d = dict(h0=h, ak0=ak, capex=X('L1.11.CAPEX', t, a=a_), hasil=X('L1.11.HASIL_JUAL', t, a=a_), laba=F(0), peny=F(0))
        adp += d['capex']
        if siap == t: h += adp; adp = F(0)
        if lepas == t:
            d['laba'] = d['hasil'] - (h - ak); h = ak = F(0)
        else:
            mul = tgl or siap
            if h and mi(mul) <= mi(t) < mi(mul) + um: d['peny'] = (h - sisa) / um; ak += d['peny']
        d.update(h=h, ak=ak, adp=adp); FA[t][a_] = d

# ------------------------------------------------------------ J. sewa (K-64), dibayar di muka (K-65)
LS = {}
l_, = LEASE
MUL, MASA, DISK = X('L1.12.MULAI_SEWA', teks=True, l=l_), int(X('L1.12.MASA_SEWA', l=l_)), X('L1.12.DISKONTO', l=l_) / 12
TSEWA = X('L1.12.TUJUAN_SEWA', teks=True, l=l_); BYR = X('L1.12.BAYAR_SEWA', MUL, l=l_)
PV = sum(BYR / (1 + DISK) ** n for n in range(MASA))       # pembayaran pertama di muka
liab, rou = O('L1.12.LIAB_SEWA', l=l_), O('L1.12.ROU', l=l_)
for t in T:
    bunga = liab * DISK; akt = mi(MUL) <= mi(t) < mi(MUL) + MASA
    tam = PV if t == MUL else F(0); byr = X('L1.12.BAYAR_SEWA', t, l=l_); pn_ = PV / MASA if akt else F(0)
    l0 = liab; liab = liab + tam + bunga - byr; rou = rou + tam - pn_
    LS[t] = dict(l0=l0, tam=tam, bunga=bunga, byr=byr, peny=pn_, liab=liab, rou=rou, pokok=byr - bunga)
PP = {}
pre = buka = O('L1.12.PREPAID_SALDO'); MF = X('L1.12.MASA_MANFAAT'); SM = X('L1.12.SISA_MASA_AWAL') or MF
for i, t in enumerate(T):
    am = buka / SM if i < SM else F(0)
    am += sum(X('L1.12.PREPAID_BAYAR', q) / MF for q in T[:i + 1] if mi(t) - mi(q) < MF)
    byr = X('L1.12.PREPAID_BAYAR', t); PP[t] = dict(awal=pre, bayar=byr, amort=am, akhir=pre + byr - am); pre = PP[t]['akhir']
def peny_tuj(t, u): return sum(FA[t][a_]['peny'] for a_ in A if TUJ[a_] == u) + (LS[t]['peny'] if TSEWA == u else 0)

# ------------------------------------------------------------ H. SDM (K-50..K-58)
SD = {t: {} for t in T}
UV1, UV6 = {}, {}
thr0 = {k: O('L1.9.UTANG_THR', k=k) for k in K}; bon0 = {k: O('L1.9.UTANG_BONUS', k=k) for k in K}
for t in T:
    bas = {s: X('L2.E1.BASIS_UPAH', t, teks=True, s=s) for s in S}
    UV1[t] = (sum(CAP[t]['jo_s'][s] for s in S if bas[s] == 'JAM') * X('L1.9.TARIF_JAM_HARIAN', t)
              + sum(CAP[t]['ua_s'][s] * X('L2.E1.TARIF_BORONG', t, s=s) for s in S if bas[s] == 'BORONG')) * IU[t]
    UV6[t] = sum(ARM[t][v]['premi'] for v in V)
    for k in K:
        n = X('L1.9.HC_DASAR', t, k=k) + X('L1.9.HC_KHUSUS', t, k=k)
        d = (X('L1.9.GAJI_POKOK', t, k=k) + X('L1.9.TUNJANGAN', t, k=k)) * IU[t]
        gaji = n * d * (1 + X('L1.9.LEMBUR_PCT', t, k=k)); uv = UV1[t] + UV6[t] if k == 'LANGSUNG' else F(0)
        thr = n * d * X('L1.9.FAKTOR_THR', t, k=k) / 12; bon = n * d * X('L1.9.FAKTOR_BONUS', t, k=k) / 12
        bp = {}
        for z in ('KES', 'JHT', 'JKK', 'JKM', 'JP'):
            bts = X('L1.9.BATAS_' + z, t); bp[z] = n * (min(d, bts) if bts else d) * X('L1.9.TARIF_' + z, t)
        bpjs = sum(bp.values()); mon = int(t[-2:])
        tb_ = thr0[k] + thr if mon == X('L1.9.BULAN_THR', t) else F(0)
        bb_ = bon0[k] + bon if mon == X('L1.9.BULAN_BONUS', t) else F(0)
        SD[t][k] = dict(n=n, d=d, gaji=gaji, uv=uv, thr=thr, bon=bon, bp=bp, bpjs=bpjs, tot=gaji + uv + thr + bon + bpjs,
                        ug=(gaji + uv) * X('L1.9.HARI_BAYAR_GAJI', t) / DAYS[t], ub=bpjs * X('L1.9.HARI_BAYAR_BPJS', t) / DAYS[t],
                        thr_byr=tb_, bon_byr=bb_, thr_ak=thr0[k] + thr - tb_, bon_ak=bon0[k] + bon - bb_)
        thr0[k], bon0[k] = SD[t][k]['thr_ak'], SD[t][k]['bon_ak']

# ------------------------------------------------------------ E.1 pool depot (K-29..K-34)
def alokasi(G, pool, var_id, bas, anggota, fs, t):
    var = {g: pool[g] * X(var_id, t, g=g) for g in G}; tet = {g: pool[g] - var[g] for g in G}
    srp = {g: tet[g] * fs for g in G}; idle = sum(tet[g] - srp[g] for g in G); al = {}
    for g in G:
        tot = sum(bas[g].values())
        if not tot: idle += var[g] + srp[g]
        for x in anggota: al[(x, g)] = bagi((var[g] + srp[g]) * bas[g][x], tot)
    return dict(pool=pool, var=var, tet=tet, srp=srp, idle=idle, al=al)
P1, P6 = {}, {}
for t in T:
    I = II[t]; c_ = CAP[t]; po = X(L3 + 'PORSI_BERSAMA_DEPOT', t); jmt = c_['jm_tot']
    pp = dict(zip(G1, [SD[t]['TIDAK_LANGSUNG']['tot'] * po, SD[t]['STAF_PABRIK']['tot'] * po, peny_tuj(t, 'PABRIK') * po] +
                  [X(z, t) * I for z in (L3 + 'LISTRIK_DEPOT', 'L2.E1.POOL_AIR_DASAR', L3 + 'PEML_POMPA', L3 + 'PEML_TANGKI',
                                         L3 + 'KEAMANAN_DEPOT', L3 + 'TERA_DIPPING', L3 + 'ASURANSI_DEPOT')]))
    ger = {G1[3]: X('L2.E1.POOL_LISTRIK_TARIF', t) * jmt * I, G1[4]: X('L2.E1.POOL_AIR_TARIF', t) * jmt * I,
           G1[5]: X('L2.E1.POOL_PEML_ALAT_TARIF', t) * jmt * I}
    luas = {p: X('L2.E1.LUAS_PRODUK', t, p=p) for p in P}
    bas = dict(zip(G1, [c_['jo_p']] * 2 + [c_['jm_p']] * 4 + [luas, luas, JUAL[t], luas]))
    q = alokasi(G1, pp, 'L2.E1.POOL_VAR_PCT', bas, P, c_['fs'], t)
    q['ger'] = ger; q['gt'] = sum(ger.values())
    q['og'] = {p: q['gt'] * bagi(c_['jm_p'][p], jmt) for p in P}
    q['ovh'] = {p: sum(q['al'][(p, g)] for g in G1) + q['og'][p] for p in P}
    q['lab'] = SD[t]['LANGSUNG']['tot'] * po
    q['upah'] = {p: q['lab'] * c_['jo_p'][p] / c_['jo_tot'] for p in P}
    q['layan'] = {p: q['upah'][p] + q['ovh'][p] for p in P}
    q['tunai'] = sum(pp[g] for g in G1[3:]) + q['gt']; q['po'] = po
    P1[t] = q
# ------------------------------------------------------------ E.2 pool armada (K-129..K-137)
for t in T:
    I = II[t]; po = X(L3 + 'PORSI_BERSAMA_ARMADA', t); z = ARM[t]
    uht = sum(z[v]['uh'] for v in V); terp = sum(z[v]['terpakai'] for v in V); util = bagi(terp, uht)
    fs = min(F(1), util / X(L3 + 'UTIL_NORMAL_ARMADA', t))
    asr = sum(z[v]['sedia'] * X(L3 + 'PREMI_ASURANSI', t, v=v) for v in V) / 12 * I
    pp = dict(zip(G6, [SD[t]['TIDAK_LANGSUNG']['tot'] * po, SD[t]['STAF_PABRIK']['tot'] * po, peny_tuj(t, 'PABRIK') * po, asr] +
                  [X(y, t) * I for y in (L3 + 'IZIN_KIR', L3 + 'BENGKEL_POOL', L3 + 'TELEMATIKA', L3 + 'UTILITAS_POOL', 'L2.E6.POOL_RT_DASAR')]))
    ger = {G6[5]: X('L2.E6.POOL_BENGKEL_TARIF', t) * uht * I, G6[7]: X('L2.E6.POOL_UTILITAS_TARIF', t) * uht * I}
    uh = {v: z[v]['uh'] for v in V}; oh = {v: z[v]['oh'] for v in V}
    bas = dict(zip(G6, [oh, oh] + [uh] * 6 + [oh]))
    q = alokasi(G6, pp, 'L2.E6.POOL_VAR_PCT', bas, V, fs, t)
    q.update(ger=ger, gt=sum(ger.values()), uht=uht, terp=terp, util=util, fs=fs, po=po, lab=SD[t]['LANGSUNG']['tot'] * po)
    q['ovh'] = {v: sum(q['al'][(v, g)] for g in G6) + q['gt'] * bagi(uh[v], uht) for v in V}
    aw = sum(z[v]['awak'] for v in V); q['upah'] = {v: q['lab'] * z[v]['awak'] / aw for v in V}
    q['hpp'] = {v: q['upah'][v] + z[v]['bbm'] + z[v]['awat'] + z[v]['uj'] + z[v]['servis'] + z[v]['dar'] + UB[t][v]['peny'] + q['ovh'][v] for v in V}
    q['tunai'] = sum(pp[g] for g in G6[3:]) + q['gt']; q['hpp_tot'] = sum(q['hpp'].values()) + q['idle']
    P6[t] = q
OVT = {t: P1[t]['tunai'] + P6[t]['tunai'] + sum(ARM[t][v]['servis'] + ARM[t][v]['dar'] for v in V) for t in T}   # K-152: tanpa uang jalan (K-124)

# ------------------------------------------------------------ F..N laporan
GAID = ['SEWA_KANTOR', 'UTIL_KANTOR', 'KOMUNIKASI', 'ATK', 'PERJALANAN', 'PROFESIONAL', 'IZIN', 'ASURANSI', 'TI', 'PEML_KANTOR',
        'REPRESENTASI', 'SUMBANGAN', 'BANK', 'LAIN_UMUM']
KI, RK = [next(f for f in FAS if X('L1.12.JENIS', teks=True, f=f) == j) for j in ('BERJANGKA', 'REVOLVER')]
s0 = dict(kas=O('L1.15.KAS'), piut=sum(O('L1.14.PIUTANG', c=c) for c in C), ck=sum(O('L1.14.CKPN_SALDO', c=c) for c in C),
          pers1=sum(O('L2.E1.SALDO_DAGANG', p=p) for p in P), pers6=sum(O('L2.E6.SALDO_BAHAN', m=m) for m in M),
          ppr=sum(O('L2.E1.PIUTANG_PRINSIPAL', r=r) for r in RR), umt=sum(O('L2.E1.UM_PRINSIPAL', r=r) for r in RR),
          kasbon=O('L2.E6.KASBON_SALDO'), pkl=O('L2.E6.PIUTANG_KLAIM'), umpk=O('L1.14.UM_PEMASOK'), pre=O('L1.12.PREPAID_SALDO'),
          ub=O('L1.14.UTANG_BAHAN'), ul=O('L1.14.UTANG_LAIN'), ump=sum(O('L1.14.UM_PELANGGAN', c=c) for c in C), akr=O('L1.12.AKRUAL'),
          thr=sum(O('L1.9.UTANG_THR', k=k) for k in K), ug=sum(O('L1.9.UTANG_GAJI', k=k) for k in K),
          ubp=sum(O('L1.9.UTANG_BPJS', k=k) for k in K), bon=sum(O('L1.9.UTANG_BONUS', k=k) for k in K), imb=O('L1.9.LIAB_IMBALAN'),
          pph=O('L1.13.UTANG_PPH'), ppn=O('L1.13.SALDO_PPN'), prov=O('L1.12.PROVISI'), pemb=O('L2.E1.SALDO_PEMBIAYAAN'),
          ki=O('L1.12.PINJAMAN', f=KI), rk=O('L1.12.PINJAMAN', f=RK), pt=O('L1.13.PAJAK_TANGGUHAN_SALDO'), modal=O('L1.13.MODAL'),
          oci=O('L1.13.AKUM_OCI'), sl=O('L1.13.SALDO_LABA'), fa_h=sum(O('L1.11.HARGA', a=a_) for a_ in A),
          fa_ak=sum(O('L1.11.AKUM', a=a_) for a_ in A), adp=F(0), rou=F(0), ls=F(0), ubaru=F(0), lsp_y=F(0), kor_y=F(0), pph_y=F(0))
def total(s):
    s['mka'] = s['piut'] - s['ck'] + s['pers1'] + s['pers6'] + s['ppr'] + s['umt'] + s['kasbon'] + s['pkl'] + s['umpk'] + s['pre']
    s['mkl'] = sum(s[k_] for k_ in ('ub', 'ul', 'ump', 'akr', 'thr', 'ug', 'ubp', 'bon', 'imb', 'pph', 'ppn', 'prov', 'pemb'))
    s['aset'] = s['kas'] + s['mka'] + s['fa_h'] - s['fa_ak'] + s['adp'] + s['rou'] + s['ubaru'] + s['pt']
    s['liab'] = s['mkl'] + s['ki'] + s['rk'] + s['ls']; s['ek'] = s['modal'] + s['sl'] + s['oci']
    return s
OPEN = total(s0); s = s0; R = {}
for t in T:
    D, I = DAYS[t], II[t]; n = {}; inv = INV[t]; q1, q6, z = P1[t], P6[t], ARM[t]
    pend = sum(NETO[t].values())
    n['hpp_b'] = sum(inv[p]['hpp'] for p in P); n['bs'] = sum(inv[p]['bs'] for p in P); n['layan'] = sum(q1['layan'].values())
    n['tolak'] = sum(PR[t][r]['tolak'] for r in RR); n['ins'] = sum(inv[p]['ins'] for p in P)
    n['hpp1'] = n['hpp_b'] + n['bs'] + n['layan'] + q1['idle'] + n['tolak'] - n['ins']; n['hpp6'] = q6['hpp_tot']
    hpp = n['hpp1'] + n['hpp6']
    # F. beban penjualan
    n['kom_c'] = {c: NETO[t][c] * X('L1.8.KOMISI_PCT', t, c=c) for c in C}; n['kom'] = sum(n['kom_c'].values())
    n['promo'] = X('L1.8.PROMOSI_DASAR', t) * I; n['listing'] = sum(X('L1.8.LISTING', t, c=c) for c in C)
    kn = {c: X('L1.13.PORSI_KENA_PPN', t, c=c) for c in C}; tp = X('L1.13.TARIF_PPN', t); pm = X('L1.13.PORSI_PPN_MASUKAN', t)
    n['piut_c'] = {c: NETO[t][c] * (1 + kn[c] * tp) * X('L1.14.DSO', t, c=c) / D for c in C}
    n['ck_c'] = {c: n['piut_c'][c] * X('L1.14.CKPN_PCT', t, c=c) for c in C}
    n['piut'], n['ck'] = sum(n['piut_c'].values()), sum(n['ck_c'].values()); n['bck'] = n['ck'] - s['ck']
    bj = n['kom'] + n['promo'] + n['listing'] + SD[t]['JUAL']['tot'] + peny_tuj(t, 'JUAL') + n['bck']
    # G. beban umum
    n['ga'] = {g: sum(X(f'L1.10.{g}_DASAR', t, d=d) for d in DEP) * I for g in GAID}; ga = sum(n['ga'].values())
    n['jasa'] = X('L1.18.BIAYA_BERSAMA', t) * X('L1.18.PORSI_ENTITAS', t); n['imbal'] = X('L1.9.IMBALAN_KERJA', t)
    bu = ga + SD[t]['UMUM']['tot'] + peny_tuj(t, 'UMUM') + n['imbal'] + PP[t]['amort'] + n['jasa']
    # lain-lain, keuangan
    n['laba_lepas'] = sum(FA[t][a_]['laba'] for a_ in A); n['ll'] = X('L1.15.LAIN_LAIN', t); n['prov_b'] = X('L1.12.PROVISI_BEBAN', t)
    n['pulih'] = sum(z[v]['pulih'] for v in V); lain = n['laba_lepas'] + n['ll'] - n['prov_b'] + n['pulih']
    ebit = pend - hpp - bj - bu + lain
    n['pfa'] = sum(FA[t][a_]['peny'] for a_ in A); n['pub'] = sum(UB[t][v]['peny'] for v in V); pt_ = n['pfa'] + LS[t]['peny'] + n['pub']
    n['b_ki'] = s['ki'] * X('L1.12.BUNGA_PCT', t, f=KI) / 12; n['b_rk'] = s['rk'] * X('L1.12.BUNGA_PCT', t, f=RK) / 12
    n['pdb'] = X('L1.15.PDPT_BUNGA', t); keu = n['b_ki'] + n['b_rk'] + LS[t]['bunga'] + FIN[t]['bunga'] - n['pdb']; lsp = ebit - keu
    # L. pajak
    n['lsp_y'] = s['lsp_y'] + lsp; n['kor_y'] = s['kor_y'] + X('L1.13.KOREKSI', t)
    n['pph_y'] = max(F(0), n['lsp_y'] + n['kor_y'] - X('L1.13.RUGI_FISKAL_AWAL', t)) * X('L1.13.TARIF_PPH', t); pph = n['pph_y'] - s['pph_y']
    n['pt'] = X('L1.13.PAJAK_TANGGUHAN_SALDO', t); bpt = s['pt'] - n['pt']; lb = lsp - pph - bpt
    n['pph25'], n['pph29'] = X('L1.13.PPH25', t), X('L1.13.BAYAR_PPH29', t); n['pph'] = s['pph'] + pph - n['pph25'] - n['pph29']
    ppnk = sum(NETO[t][c] * kn[c] for c in C) * tp
    n['beli1'] = sum(inv[p]['beli_rp'] for p in P); n['beli6'] = sum(INP[t][m]['br'] for m in M); beli = n['beli1'] + n['beli6']
    dl = ga + OVT[t] + n['promo'] + n['listing']; capex = sum(FA[t][a_]['capex'] for a_ in A); bub = sum(UB[t][v]['beli'] for v in V)
    ppnm = (beli + dl + capex + bub) * tp * pm; setor = max(F(0), s['ppn']); n['ppn'] = s['ppn'] + ppnk - ppnm - setor
    # M. modal kerja
    fk = 1 + tp * pm
    n['ub'] = beli * fk * X('L1.14.DPO_BAHAN', t) / D; n['ul'] = dl * fk * X('L1.14.DPO_LAIN', t) / D
    n['akr'] = (ga + OVT[t]) * X('L1.12.HARI_AKRUAL', t) / D
    n['ump'] = sum(X('L1.14.UM_PELANGGAN', t, c=c) for c in C); n['umpk'] = X('L1.14.UM_PEMASOK', t)
    for a_, b_ in (('thr', 'thr_ak'), ('bon', 'bon_ak'), ('ug', 'ug'), ('ubp', 'ub')): n[a_] = sum(SD[t][k][b_] for k in K)
    n['pes'], uk = X('L1.9.BAYAR_PESANGON', t), X('L1.9.UKUR_ULANG', t); n['imb'] = s['imb'] + n['imbal'] - n['pes'] + uk
    n['prov_p'] = X('L1.12.PROVISI_PAKAI', t); n['prov'] = s['prov'] + n['prov_b'] - n['prov_p']; n['pemb'] = FIN[t]['saldo']
    n['pers1'] = sum(inv[p]['ev'] for p in P); n['pers6'] = sum(INP[t][m]['ev'] for m in M)
    n['ppr'] = sum(PR[t][r]['piut'] for r in RR); n['umt'] = sum(PR[t][r]['um'] for r in RR)
    uj = sum(z[v]['uj'] for v in V); n['kasbon'] = uj * X('L2.E6.HARI_KASBON', t) / D; hr_kl = X('L2.E6.HARI_KLAIM', t)
    # K-127: klaim bulan itu (paling banyak sebesar klaimnya) + sisa klaim bulan lalu; saldo pembuka cair di Januari
    n['pkl_ini'] = min(n['pulih'], n['pulih'] * hr_kl / D); n['pkl_lalu'] = F(0); t_l = T[T.index(t) - 1] if t != T[0] else None
    if t_l: n['pkl_lalu'] = min(R[t_l]['pulih'], R[t_l]['pulih'] * max(F(0), hr_kl - D) / DAYS[t_l])
    n['pkl'] = n['pkl_ini'] + n['pkl_lalu']
    n['pre'] = PP[t]['akhir']
    n['fa_h'], n['fa_ak'], n['adp'] = (sum(FA[t][a_][k_] for a_ in A) for k_ in ('h', 'ak', 'adp'))
    n['rou'], n['ls'], n['ubaru'] = LS[t]['rou'], LS[t]['liab'], sum(UB[t][v]['nb'] for v in V)
    # K. pendanaan; N. arus kas
    div, setm = X('L1.13.DIVIDEN', t), X('L1.13.SETOR_MODAL', t); cair, angs = X('L1.12.CAIR', t, f=KI), X('L1.12.ANGSURAN', t, f=KI)
    n['ki'] = s['ki'] + cair - angs; n['modal'] = s['modal'] + setm; n['sl'] = s['sl'] + lb - div; n['oci'] = s['oci'] - uk
    n['kas'], n['rk'] = F(0), F(0); total(n)
    op = lb + pt_ + bpt - n['laba_lepas'] - (n['mka'] - s['mka']) + (n['mkl'] - s['mkl']) - uk
    hasil = sum(FA[t][a_]['hasil'] for a_ in A); inves = hasil - capex - bub
    fin0 = cair - angs - LS[t]['pokok'] + setm - div; pra = s['kas'] + op + inves + fin0; kmin = X('L1.12.KAS_MIN', t)
    rv = min(kmin - pra, X('L1.12.PLAFON', t, f=RK) - s['rk']) if pra < kmin else -min(pra - kmin, s['rk'])
    n['kas'], n['rk'] = pra + rv, s['rk'] + rv; total(n)
    # kas metode langsung (uji silang terpisah)
    msk = (sum(NETO[t][c] * (1 + kn[c] * tp) for c in C) - (n['piut'] - s['piut']) + n['ump'] - s['ump']
           + sum(PR[t][r]['hit'] - PR[t][r]['tolak'] for r in RR) - (n['ppr'] - s['ppr']) + n['pemb'] - s['pemb']
           + n['pulih'] - (n['pkl'] - s['pkl']) + hasil + n['pdb'] + n['ll'] + cair + setm + rv)
    klr = (beli * fk - (n['ub'] - s['ub']) + dl * fk - (n['ul'] - s['ul']) - (n['akr'] - s['akr']) + uj + (n['kasbon'] - s['kasbon'])
           + n['umt'] - s['umt'] + n['umpk'] - s['umpk'] + (capex + bub) * fk + n['kom'] + n['jasa'] + n['pes'] + n['prov_p'] + PP[t]['bayar']
           + sum(SD[t][k]['gaji'] + SD[t][k]['uv'] + SD[t][k]['bpjs'] + SD[t][k]['thr_byr'] + SD[t][k]['bon_byr'] for k in K)
           - (n['ug'] - s['ug']) - (n['ubp'] - s['ubp']) + LS[t]['byr'] + n['b_ki'] + n['b_rk'] + FIN[t]['bunga'] + angs + setor
           + n['pph25'] + n['pph29'] + div)
    n.update(pend=pend, hpp=hpp, bj=bj, ga_tot=ga, bu=bu, lain=lain, ebit=ebit, peny=pt_, keu=keu, lsp=lsp, pph_b=pph, bpt=bpt, lb=lb,
             uk=uk, ppnk=ppnk, ppnm=ppnm, setor=setor, beli=beli, dl=dl, capex=capex, bub=bub, op=op, hasil=hasil, inves=inves, fin0=fin0,
             pra=pra, rv=rv, fin=fin0 + rv, langsung=s['kas'] + msk - klr, div=div, cair=cair, angs=angs, uj=uj, fk=fk, prev=s)
    R[t] = n; s = n

# ------------------------------------------------------------ pemeriksaan sendiri
def periksa():
    o = [('awal', 'tb_awal berjumlah nol', sum(TB0.values())), ('awal', 'aset - liab - ekuitas', OPEN['aset'] - OPEN['liab'] - OPEN['ek'])]
    for t in T:
        x = R[t]; q1, q6 = P1[t], P6[t]
        o += [(t, 'aset - liab - ekuitas', x['aset'] - x['liab'] - x['ek']), (t, 'kas - kas metode langsung', x['kas'] - x['langsung']),
              (t, 'kas awal + arus bersih - kas akhir', x['prev']['kas'] + x['op'] + x['inves'] + x['fin'] - x['kas'])]
        for p in P:
            v = INV[t][p]
            o += [(t, 'mutasi unit ' + p, v['su'] + v['beli'] - v['klaim_u'] - v['j'] - v['susut'] - v['akhir']),
                  (t, 'stok akhir = target ' + p, v['akhir'] - v['target']), (t, 'saldo Rp = unit x rata-rata ' + p, v['ev'] - v['akhir'] * v['avg'])]
        for m in M:
            v = INP[t][m]; o += [(t, 'saldo Rp input ' + m, v['ev'] - v['ak'] * v['avg']), (t, 'stok input = target ' + m, v['ak'] - v['target'])]
        o += [(t, 'rabat produk - rabat pemasok', sum(INV[t][p]['rabat'] for p in P) - sum(PR[t][r]['rab'] for r in RR)),
              (t, 'klaim terhitung - komponen', sum(PR[t][r]['hit'] for r in RR) - sum(INV[t][p][k_] for p in P for k_ in ('klaim', 'ins', 'komp', 'rabat'))),
              (t, 'pool depot habis', sum(q1['pool'].values()) + q1['gt'] - sum(q1['ovh'].values()) - q1['idle']),
              (t, 'pool armada habis', sum(q6['pool'].values()) + q6['gt'] - sum(q6['ovh'].values()) - q6['idle']),
              (t, 'upah langsung habis', SD[t]['LANGSUNG']['tot'] - sum(q1['upah'].values()) - sum(q6['upah'].values())),
              (t, 'biaya bersama habis', sum(SD[t][k]['tot'] for k in ('TIDAK_LANGSUNG', 'STAF_PABRIK')) + peny_tuj(t, 'PABRIK')
               - sum(q1['pool'][g] for g in G1[:3]) - sum(q6['pool'][g] for g in G6[:3])),
              (t, 'beban input kelas = nilai pakai', sum(ARM[t][v]['bbm'] + ARM[t][v]['awat'] for v in V) - sum(INP[t][m]['nilai'] for m in M))]
    return o

if __name__ == '__main__':
    f = float
    print('belum terpakai isian:', sorted({k[0] for k in IS if k not in DIPAKAI})); print('saldo awal tak terpakai:', set(SA) - SA_PAKAI)
    for t in T:
        x = R[t]; c_ = CAP[t]; q1, q6 = P1[t], P6[t]; z = ARM[t]
        print('==', t, 'II', f(II[t]), 'penuh', [f(v) for v in PENUH[t].values()])
        print(' umax', f(c_['umax']), {s_: f(v) for s_, v in c_['ut'].items()}, 'ruang', f(c_['ur']), 'fs1', f(c_['fs']), 'idle1', f(q1['idle']))
        print(' util6', f(q6['util']), 'fs6', f(q6['fs']), 'idle6', f(q6['idle']), 'sedia', [int(z[v]['sedia']) for v in V], 'hs', [f(z[v]['hs']) for v in V])
        print(' trip', {v: [round(f(q), 4) for q in z[v]['trip'].values()] for v in V}, 'km', [round(f(z[v]['jt']), 2) for v in V])
        print(' serap depot', f(q1['lab'] + sum(q1['pool'][g] for g in G1[:3])), 'armada', f(q6['lab'] + sum(q6['pool'][g] for g in G6[:3])))
        print(' borong', f(UV1[t]), 'asuransi', f(q6['pool'][G6[3]]), 'servis', [f(z[v]['servis']) for v in V], 'pkl', f(x['pkl']), 'bungastok', f(FIN[t]['bunga']))
        print(' PV', f(PV), f(LS[t]['bunga']), f(LS[t]['peny']), 'unitbaru', [f(UB[t][v]['peny']) for v in V], 'target', f(INV[t][BBM]['target']), 'susut', f(INV[t][BBM]['susut']))
        print(' hpp1', f(x['hpp1']), 'hpp6', f(x['hpp6']), 'hpp', f(x['hpp']), 'amort', f(PP[t]['amort']), 'lepas', f(x['laba_lepas']), 'bck', f(x['bck']))
        for k_ in 'pend bj bu lain ebit keu lsp pph_b lb pph ppn op inves fin rv rk kas mka mkl aset liab ek'.split(): print('  ', k_, f(x[k_]))
    print('selisih:', [(a_, b_, f(c)) for a_, b_, c in periksa() if c != 0], 'dari', len(periksa()))
