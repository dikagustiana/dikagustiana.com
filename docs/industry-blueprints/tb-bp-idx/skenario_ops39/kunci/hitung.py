# Hitung tangan KUNCI OPS-39 (penyusun kunci), langsung dari KEBIJAKAN.md OPS-39 dan masukan/*.csv.
# Tidak membaca registry, model, atau mesin. Presisi penuh (Fraction); pembulatan hanya saat menulis.
import csv
from fractions import Fraction as F

OUT = '/home/claude/backtest/OPS-39'
MAS = OUT + '/masukan'
T = ['2027-01', '2027-02', '2027-03']

def rd(f):
    with open(f, encoding='utf-8') as h:
        return list(csv.DictReader(h))

# ------------------------------------------------------------------ MASUKAN (dibaca apa adanya)
DAYS = {r['periode']: int(r['hari_kalender']) for r in rd(MAS + '/periode.csv')}
ISI = {}
for r in rd(MAS + '/isian.csv'):
    key = (r['id'], r['indeks'], r['periode'])
    assert key not in ISI, key
    ISI[key] = r['nilai']
PAKAI_ISI = set()                      # baris isian yang benar-benar dibaca (untuk daftar baris tak terpakai)

def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())
def raw(id_, t='*', **kw):             # K-04: isian per bulan menimpa '*'; kosong = None
    i = ix(**kw)
    for per in ((t, '*') if t != '*' else ('*',)):
        if (id_, i, per) in ISI:
            PAKAI_ISI.add((id_, i, per)); return ISI[(id_, i, per)]
    return None
def g(id_, t='*', **kw):
    v = raw(id_, t, **kw)
    return F(0) if v in (None, '') else F(v)

ANG = rd(MAS + '/anggota.csv')
def ang(d, l): return [r['anggota'] for r in ANG if r['dimensi'] == d and r['lingkup'] == l]
ATR = {(r['dimensi'], r['lingkup'], r['anggota']): dict(x.split('=') for x in r['atribut'].split(';') if x) for r in ANG}
C = ang('c', 'L1'); V6 = ang('v', 'E6'); M = ang('m', 'E6'); G6 = ang('g', 'E6')
S = ang('s', 'E1'); V1 = ang('v', 'E1'); G1 = ang('g', 'E1'); PR = ang('p', 'E1')[0]
K = ang('k', 'L1'); A = ang('a', 'L1'); DEP = ang('d', 'L1'); FAS = ang('f', 'L1'); SW = ang('l', 'L1')[0]
KTR, SPT = C
FCL, LCL, UDR, DRT, PKP = V6
KPB, AGN, HDL = V1
SA = {(r['id'], r['indeks']): F(r['nilai']) for r in rd(MAS + '/saldo_awal.csv')}
def sa(id_, **kw): return SA.get((id_, ix(**kw)), F(0))
TB0 = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}

# K-08, K-09, K-154: skenario, valas, porsi internal kosong
for (id_, _, _) in ISI:
    assert not id_.startswith('L1.17.') or id_ == 'L1.17.SKEN_VOL', id_
    assert id_ not in ('L1.1.KURS', 'L2.E6.HARGA_USD', 'L2.E1.HARGA_USD', 'L2.E6.PORSI_INTERNAL', 'L2.E1.PORSI_INTERNAL',
                       'L1.8.KIRIM_UNIT', 'L1.9.HC_KHUSUS', 'L1.13.SETOR_MODAL', 'L2.E6.UNIT_BELI', 'L2.E6.UNIT_LEPAS'), id_
    # K-28: docking dan unit kelolaan kosong, jadi amortisasi, penyusutan, dan laba pelepasannya nol (porsi lepas tidak hidup)
    assert id_ not in ('L2.E6.UNIT_LEPAS_KELOLA', 'L2.E6.DOCKING_BAYAR', 'L2.E6.HARGA_UNIT', 'L2.E6.HASIL_LEPAS_UNIT'), id_
assert not any(sa(x) or any(sa(x, v=v) for v in V6) for x in ('L2.E6.DOCKING_SALDO', 'L2.E6.UNIT_KELOLA', 'L2.E6.ASET_UNIT_SALDO', 'L2.E6.BRUTO_BARU'))
def sken_vol(t): return 1 + g('L1.17.SKEN_VOL', t)           # K-08: masuk tepat satu kali

def rnd(x, d=0):
    """bulat setengah menjauhi nol, tepat (tanpa float); d desimal"""
    x = F(x) * 10 ** d
    n = (abs(x) + F(1, 2)).__floor__()
    return n if x >= 0 else -n
def nx(i): return min(i + 1, len(T) - 1)                      # K-03
def mi(ym):
    y, m = ym.split('-'); return int(y) * 12 + int(m) - 1

# ------------------------------------------------------------------ indeks dan kalender (K-05, K-07)
IINF, IUPAH, HK = {}, {}, {}
a = b = F(1)
for t in T:
    a *= 1 + g('L1.1.INFLASI', t); b *= 1 + g('L1.1.NAIK_UPAH', t)
    IINF[t], IUPAH[t] = a, b
    HK[t] = DAYS[t] - g('L1.1.HARI_LIBUR', t)

# ------------------------------------------------------------------ B.1 freight (K-10..K-17)
FR = {t: {} for t in T}
for t in T:
    for v in V6:
        for c in C:
            q = dict(v=v, c=c)
            akt = g('L3.OPS39.BERAT_AKTUAL', t, **q); m3 = g('L3.OPS39.VOLUME_M3', t, **q)
            volu = m3 * g('L3.OPS39.FAKTOR_VOLUMETRIK', t, v=v)
            cw = max(akt, volu)                                             # K-10
            mu = min(cw, g('L3.OPS39.KAP_RUANG', t, v=v))                   # K-11
            n_isi = g('L3.OPS39.VOL_SHIPMENT', t, **q); n = n_isi * sken_vol(t)       # K-12
            pc = g('L3.OPS39.PORSI_CARRIER', t, **q)
            nv = n * pc; ns = n - nv                                        # K-12
            hj = g('L3.OPS39.TARIF_JUAL_KG', t, **q) * mu
            hb = g('L3.OPS39.TARIF_BELI_KG', t, **q) * mu
            dasar = n * hj                                                  # K-13
            tamb = n * g('L3.OPS39.BIAYA_TAMBAHAN', t, **q)                 # K-14
            lewat = n * g('L2.E6.JAM_LEWAT', t, **q) * g('L2.E6.TARIF_JAM_LEWAT', t, **q)
            pot = dasar * g('L2.E6.DISKON_PCT', t, **q)                     # K-15
            kl = dasar * g('L2.E6.KLAIM_PCT', t, **q)
            FR[t][v, c] = dict(akt=akt, volu=volu, m3=m3, cw=cw, mu=mu, n=n, n_isi=n_isi, pc=pc, nv=nv, ns=ns, hj=hj, hb=hb, dasar=dasar,
                               tamb=tamb, lewat=lewat, pot=pot, klaim=kl, neto=dasar + tamb + lewat - pot - kl, vendor=nv * hb)
NETO_C = {t: {c: sum(FR[t][v, c]['neto'] for v in V6) for c in C} for t in T}
KHUSUS = {t: sum(g('L2.E6.BEBAN_JUAL_LAIN', t, c=c) for c in C) for t in T}
def ship(t, *vs): return sum(FR[t][v, c]['n'] for v in vs for c in C)

# ------------------------------------------------------------------ E.3 m3 dan jasa (K-150, K-110, K-151, K-111)
GD = {t: {} for t in T}
for t in T:
    m3k = {c: FR[t][LCL, c]['n_isi'] * FR[t][LCL, c]['m3'] for c in C}
    kel = {c: m3k[c] * g('L3.OPS39.PEMENUHAN_KONSOL', t, c=c) * sken_vol(t) for c in C}
    vj = {KPB: g('L3.OPS39.PORSI_KEPABEANAN', t) * ship(t, FCL, LCL, UDR),
          AGN: g('L3.OPS39.PORSI_AGEN', t) * ship(t, FCL, LCL, UDR, DRT), HDL: sum(kel.values())}
    GD[t] = dict(m3k=m3k, kel=kel, keluar=sum(kel.values()), vj=vj,
                 pj={v: vj[v] * g('L3.OPS39.TARIF_JASA', t, v=v) for v in V1},
                 hj={v: vj[v] * g('L3.OPS39.BIAYA_JASA', t, v=v) * IINF[t] for v in V1})

# ------------------------------------------------------------------ C.1 armada (K-18..K-20)
AR = {}
for t in T:
    d = {}
    for v in V6:
        unit = sa('L2.E6.UNIT_AKHIR', v=v)
        hs = HK[t] + g('L2.E6.HARI_LIBUR_JALAN', t, v=v) - g('L2.E6.HARI_OFF', t, v=v)
        awak = unit * g('L2.E6.AWAK_UNIT', t, v=v)
        ns = sum(FR[t][v, c]['ns'] for c in C); lh = g('L2.E6.LAYANAN_HARI', t, v=v)
        kmm = sum(FR[t][v, c]['ns'] * g('L2.E6.JARAK_LAYANAN', t, v=v, c=c) for c in C)
        d[v] = dict(unit=unit, hs=hs, uhs=unit * hs, awak=awak, ohs=awak * hs, ns=ns, uhp=ns / lh if lh else F(0), kmm=kmm,
                    km=kmm / (1 - g('L2.E6.KOSONG_PCT', t, v=v)))
    uhs = sum(d[v]['uhs'] for v in V6); uhp = sum(d[v]['uhp'] for v in V6)
    ut = uhp / uhs
    AR[t] = dict(v=d, uhs=uhs, uhp=uhp, util=ut, fs=min(F(1), ut / g('L2.E6.KAP_NORMAL', t)))

# ------------------------------------------------------------------ D.1 input operasi (K-21..K-23)
BH = {t: {} for t in T}
def pakai(t, v, m): return AR[t]['v'][v]['km'] * g('L2.E6.STANDAR', t, v=v, m=m) * (1 + g('L2.E6.SELISIH_PAKAI', t, m=m))
for m in M:
    su, sv = sa('L2.E6.STOK_UNIT', m=m), sa('L2.E6.SALDO_BAHAN', m=m)
    for i, t in enumerate(T):
        pv = {v: pakai(t, v, m) for v in V6}; pk = sum(pv.values())
        pkn = sum(pakai(T[nx(i)], v, m) for v in V6)
        target = pkn * g('L2.E6.DIO_INPUT', t, m=m) / DAYS[t]
        beli = max(F(0), pk + target - su)
        h = g('L2.E6.HARGA_LOKAL', t, m=m); rp = beli * h
        avg = (sv + rp) / (su + beli)
        BH[t][m] = dict(su=su, sv=sv, pv=pv, pk=pk, pkn=pkn, target=target, beli=beli, h=h, rp=rp, avg=avg,
                        akhir=su + beli - pk, ev=sv + rp - pk * avg)
        su, sv = BH[t][m]['akhir'], BH[t][m]['ev']
JEN = {ATR['m', 'E6', m]['L2.E6.JENIS_INPUT']: m for m in M}
assert set(JEN) == {'BBM', 'PERAWATAN'}

# ------------------------------------------------------------------ D.1 beban langsung armada (K-24..K-27)
BA = {}
def sisa_klaim(i, pulih):
    """K-27: (klaim bulan itu belum cair, sisa klaim bulan lalu belum cair); saldo pembuka cair di Januari"""
    t = T[i]; hr = g('L2.E6.HARI_KLAIM', t)
    ini = min(pulih[t], pulih[t] * hr / DAYS[t])
    if i == 0: return ini, F(0)
    l = T[i - 1]
    return ini, min(pulih[l], pulih[l] * max(F(0), hr - DAYS[t]) / DAYS[l])
PULIH = {t: sum(g('L2.E6.DARURAT', t, v=v) * g('L2.E6.KLAIM_PULIH_PCT', t, v=v) for v in V6) for t in T}
for i, t in enumerate(T):
    d = {}
    for v in V6:
        x = AR[t]['v'][v]; dar = g('L2.E6.DARURAT', t, v=v)
        d[v] = dict(uj=sum(FR[t][v, c]['ns'] * g('L2.E6.UJ_LAYANAN', t, v=v, c=c) for c in C) * IINF[t],
                    rute=sum(FR[t][v, c]['ns'] * g('L2.E6.RUTE_LAYANAN', t, v=v, c=c) for c in C) * IINF[t],
                    vendor=sum(FR[t][v, c]['vendor'] for c in C),
                    servis=(x['km'] * g('L2.E6.SERVIS_KM', t, v=v) + x['unit'] * g('L2.E6.SERVIS_BULAN_UNIT', t, v=v)) * IINF[t],
                    darurat=dar, pulih=dar * g('L2.E6.KLAIM_PULIH_PCT', t, v=v),
                    bbm=BH[t][JEN['BBM']]['pv'][v] * BH[t][JEN['BBM']]['avg'],
                    awat=BH[t][JEN['PERAWATAN']]['pv'][v] * BH[t][JEN['PERAWATAN']]['avg'])
    s = {k_: sum(d[v][k_] for v in V6) for k_ in d[PKP]}
    s['kasbon'] = s['uj'] * g('L2.E6.HARI_KASBON', t) / DAYS[t]
    assert s['pulih'] == PULIH[t]
    s['pk_ini'], s['pk_lalu'] = sisa_klaim(i, PULIH); s['pklaim'] = s['pk_ini'] + s['pk_lalu']
    BA[t] = dict(v=d, **s)

# ------------------------------------------------------------------ D.2 isi gudang (K-122)
# klaim selisih terima = m3 diklaim x harga perolehan TANPA biaya proses sendiri; harga beli kosong, jadi nol
for (id_, _, _) in ISI: assert id_ not in ('L2.E1.HARGA_LOKAL', 'L2.E1.ONGKOS_MASUK', 'L2.E1.BIAYA_MASUK_UNIT', 'L2.E1.BEA_PCT'), id_
IG = {}
su = sa('L2.E1.STOK_UNIT', p=PR)
for i, t in enumerate(T):
    kel = GD[t]['keluar']
    target = GD[T[nx(i)]]['keluar'] * g('L2.E1.SIKLUS_PESAN', t, p=PR) / DAYS[t]
    butuh = max(F(0), kel + target - su); st_ = g('L2.E1.SELISIH_TERIMA_PCT', t, p=PR)
    terima = butuh / (1 - st_)
    IG[t] = dict(awal=su, target=target, butuh=butuh, st=st_, terima=terima, akhir=su + terima * (1 - st_) - kel)
    su = IG[t]['akhir']

# ------------------------------------------------------------------ C.2 kapasitas gudang (K-120, K-121, K-131)
CG = {}
for t in T:
    d = {}
    for s in S:
        sh, js, ln = (g('L3.OPS39.' + n, t, s=s) for n in ('SHIFT_GUDANG', 'JAM_SHIFT_GUDANG', 'LINI_GUDANG'))
        av = HK[t] * sh * js * ln * (1 - g('L2.E1.HENTI_PCT', t, s=s))
        kap = av * g('L3.OPS39.KAP_JAM_GUDANG', t, s=s)
        ua = IG[t]['terima'] * g('L3.OPS39.BOBOT_MASUK_GUDANG', t, s=s) + GD[t]['keluar'] * g('L3.OPS39.BOBOT_KELUAR_GUDANG', t, s=s)
        jm = ua * g('L2.E1.JAM_MESIN_UNIT', t, p=PR, s=s); jo = ua * g('L3.OPS39.JAM_HANDLING', t, p=PR, s=s)
        opr = g('L3.OPS39.ORANG_PER_TITIK', t, s=s) * ln * sh; joav = opr * js * HK[t]
        d[s] = dict(av=av, kap=kap, ua=ua, jm=jm, jo=jo, opr=opr, joav=joav, r1=jm / av, r2=ua / kap, r3=jo / joav,
                    util=max(jm / av, ua / kap, jo / joav))
    um = max(d[s]['util'] for s in S)
    ur = IG[t]['akhir'] * g('L2.E1.RUANG_UNIT', t, p=PR) / g('L2.E1.KAP_RUANG', t)
    CG[t] = dict(s=d, jm=sum(d[s]['jm'] for s in S), jo=sum(d[s]['jo'] for s in S), umax=um, ur=ur,
                 fs=min(F(1), max(um, ur) / g('L3.OPS39.UTIL_NORMAL_GUDANG', t)))

# ------------------------------------------------------------------ I. aset tetap (K-60..K-63)
FA = {t: {} for t in T}
for a_ in A:
    q = dict(a=a_)
    umur, sisa = g('L1.11.UMUR', **q), g('L1.11.NILAI_SISA', **q)
    tgl, siap, lepas = raw('L1.11.TGL', **q), raw('L1.11.BULAN_SIAP', **q), raw('L1.11.BULAN_LEPAS', **q)
    h, ak, adp = g('L1.11.HARGA_AWAL', **q), g('L1.11.AKUM_AWAL', **q), sa('L1.11.ADP', **q)
    assert h == sa('L1.11.HARGA', **q) and ak == sa('L1.11.AKUM', **q)
    tuj = raw('L1.11.TUJUAN', **q); assert tuj == ATR['a', 'L1', a_]['L1.11.TUJUAN']
    for t in T:
        d = dict(tuj=tuj, h0=h, ak0=ak, capex=g('L1.11.CAPEX', t, **q), peny=F(0), hasil=g('L1.11.HASIL_JUAL', t, **q), laba=F(0))
        adp += d['capex']
        if siap == t: h += adp; adp = F(0)
        if lepas == t:
            d['laba'] = d['hasil'] - (h - ak); h = ak = F(0)
        else:
            mul = tgl or siap
            if h > 0 and mi(mul) <= mi(t) < mi(mul) + umur:
                d['peny'] = (h - sisa) / umur; ak += d['peny']
        d.update(h=h, ak=ak, adp=adp); FA[t][a_] = d

# ------------------------------------------------------------------ J. sewa (K-64), biaya dibayar di muka (K-65)
MULAI, MASA, RS = raw('L1.12.MULAI_SEWA', l=SW), int(g('L1.12.MASA_SEWA', l=SW)), g('L1.12.DISKONTO', l=SW) / 12
BYR0 = g('L1.12.BAYAR_SEWA', MULAI, l=SW)
PV = sum(BYR0 / (1 + RS) ** n for n in range(MASA))          # anuitas di muka
LS = {}; liab, rou = sa('L1.12.LIAB_SEWA', l=SW), sa('L1.12.ROU', l=SW)
for t in T:
    d = dict(tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0), liab0=liab)
    if mi(MULAI) <= mi(t) < mi(MULAI) + MASA:
        if t == MULAI: d['tambah'] = PV; liab += PV; rou += PV
        else: d['bunga'] = liab * RS
        d['bayar'] = g('L1.12.BAYAR_SEWA', t, l=SW); d['peny'] = PV / MASA
        liab += d['bunga'] - d['bayar']; rou -= d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga']); LS[t] = d
SEWA_TUJ = raw('L1.12.TUJUAN_SEWA', l=SW)
PP = {}; pre0 = pre = sa('L1.12.PREPAID_SALDO'); MM = g('L1.12.MASA_MANFAAT')
sisa_ = raw('L1.12.SISA_MASA_AWAL'); SISA = F(sisa_) if sisa_ not in (None, '') else MM
for i, t in enumerate(T):
    am_l = pre0 / SISA if i < SISA else F(0)
    am_b = sum(g('L1.12.PREPAID_BAYAR', tb) / MM for tb in T[:i + 1] if mi(t) < mi(tb) + MM)
    by = g('L1.12.PREPAID_BAYAR', t)
    PP[t] = dict(awal=pre, bayar=by, am_l=am_l, am_b=am_b, amort=am_l + am_b, akhir=pre + by - am_l - am_b)
    pre = PP[t]['akhir']
def peny_tuj(t, u):
    return sum(FA[t][x]['peny'] for x in A if FA[t][x]['tuj'] == u) + (LS[t]['peny'] if SEWA_TUJ == u else 0)

# ------------------------------------------------------------------ H. SDM (K-50..K-58)
UH = {}
for t in T:
    tj = g('L1.9.TARIF_JAM_HARIAN', t)
    jam6 = sum(FR[t][v, c]['ns'] * g('L2.E6.JAM_ORANG_LAYANAN', t, v=v, c=c) for v in V6 for c in C)
    prem = sum(FR[t][v, c]['ns'] * g('L2.E6.PREMI_LAYANAN', t, v=v, c=c) for v in V6 for c in C)
    bas = {s: ATR['s', 'E1', s]['L2.E1.BASIS_UPAH'] for s in S}
    jam1 = sum(CG[t]['s'][s]['jo'] for s in S if bas[s] == 'JAM') * tj
    bor = sum(CG[t]['s'][s]['ua'] * g('L2.E1.TARIF_BORONG', t, s=s) for s in S if bas[s] == 'BORONG')
    UH[t] = dict(jam6=jam6, prem=prem, e6=(jam6 * tj + prem) * IUPAH[t], e1=(jam1 + bor) * IUPAH[t])
SD = {t: {} for t in T}
thr_ = {k: sa('L1.9.UTANG_THR', k=k) for k in K}; bon_ = {k: sa('L1.9.UTANG_BONUS', k=k) for k in K}
def batas(x, id_):
    b_ = raw(id_); return x if b_ in (None, '') else min(x, F(b_))
for t in T:
    nb = int(t[-2:])
    for k in K:
        hc = g('L1.9.HC_DASAR', t, k=k)
        dsr = (g('L1.9.GAJI_POKOK', t, k=k) + g('L1.9.TUNJANGAN', t, k=k)) * IUPAH[t]
        gaji = hc * dsr * (1 + g('L1.9.LEMBUR_PCT', t, k=k))
        uh = UH[t]['e6'] + UH[t]['e1'] if k == 'LANGSUNG' else F(0)
        thr = hc * dsr * g('L1.9.FAKTOR_THR', t, k=k) / 12; bon = hc * dsr * g('L1.9.FAKTOR_BONUS', t, k=k) / 12
        prg = {n: hc * batas(dsr, 'L1.9.BATAS_' + n) * g('L1.9.TARIF_' + n, t) for n in ('KES', 'JHT', 'JKK', 'JKM', 'JP')}
        bp = sum(prg.values())
        tb = thr_[k] + thr if nb == g('L1.9.BULAN_THR') else F(0); thr_[k] += thr - tb
        bb = bon_[k] + bon if nb == g('L1.9.BULAN_BONUS') else F(0); bon_[k] += bon - bb
        SD[t][k] = dict(hc=hc, dasar=dsr, gaji=gaji, uh=uh, thr=thr, bon=bon, bpjs=bp, prg=prg, tot=gaji + uh + thr + bon + bp,
                        ug=(gaji + uh) * g('L1.9.HARI_BAYAR_GAJI', t) / DAYS[t], ub=bp * g('L1.9.HARI_BAYAR_BPJS', t) / DAYS[t],
                        thr_bayar=tb, bon_bayar=bb, thr_ak=thr_[k], bon_ak=bon_[k])

# ------------------------------------------------------------------ E. pool dan beban pokok (K-29..K-37, K-129..K-137, K-152)
CO = {}
for t in T:
    I = IINF[t]; p6 = g('L3.OPS39.PORSI_BERSAMA_FREIGHT', t); p1 = g('L3.OPS39.PORSI_BERSAMA_GUDANG_KONSOL', t)
    bers = dict(L=SD[t]['LANGSUNG']['tot'], TL=SD[t]['TIDAK_LANGSUNG']['tot'], SP=SD[t]['STAF_PABRIK']['tot'], PY=peny_tuj(t, 'PABRIK'))
    # E6
    premi = sum(AR[t]['v'][v]['unit'] * g('L2.E6.PREMI_UNIT_TAHUN', t, v=v) for v in V6) / 12 * I
    pool = dict(zip(G6, [bers['TL'] * p6, bers['SP'] * p6, bers['PY'] * p6, premi] +
                    [g('L2.E6.POOL_%s_DASAR' % n, t) * I for n in ('IZIN', 'BENGKEL', 'TELEMATIKA', 'UTILITAS', 'RT')]))
    ger = {G6[5]: g('L2.E6.POOL_BENGKEL_TARIF', t) * AR[t]['uhs'] * I, G6[7]: g('L2.E6.POOL_UTILITAS_TARIF', t) * AR[t]['uhs'] * I}
    var = {x: pool[x] * g('L2.E6.POOL_VAR_PCT', t, g=x) for x in G6}; tet = {x: pool[x] - var[x] for x in G6}
    fs = AR[t]['fs']; ser = {x: tet[x] * fs for x in G6}; idle = sum(tet[x] - ser[x] for x in G6)
    ohs = sum(AR[t]['v'][v]['ohs'] for v in V6); awk = sum(AR[t]['v'][v]['awak'] for v in V6)
    hv = {}
    for v in V6:
        x_ = AR[t]['v'][v]; po = x_['ohs'] / ohs; pu = x_['uhs'] / AR[t]['uhs']
        alok = sum((var[x] + ser[x]) * (po if x in (G6[0], G6[1], G6[8]) else pu) for x in G6)
        ovg = sum(ger.values()) * pu; upah = bers['L'] * p6 * x_['awak'] / awk
        b_ = BA[t]['v'][v]
        hv[v] = dict(alok=alok, ovg=ovg, ovh=alok + ovg, upah=upah,
                     hpp=upah + b_['bbm'] + b_['awat'] + b_['servis'] + b_['darurat'] + b_['uj'] + b_['rute'] + b_['vendor'] + alok + ovg)
    e6 = dict(pool=pool, ger=ger, var=var, tet=tet, ser=ser, idle=idle, v=hv, hpp=sum(hv[v]['hpp'] for v in V6) + idle,
              ptunai=sum(pool[x] for x in G6[3:]) + sum(ger.values()))
    e6['tunai'] = e6['ptunai'] + BA[t]['servis'] + BA[t]['rute'] + BA[t]['vendor'] + BA[t]['darurat']   # K-66: tanpa uang jalan (K-24)
    # E1 (satu produk: alokasi 100%)
    dsr1 = ['L3.OPS39.LISTRIK_GUDANG', 'L2.E1.POOL_AIR_DASAR', 'L2.E1.POOL_PEML_ALAT_DASAR', 'L3.OPS39.PEML_GUDANG',
            'L3.OPS39.KEAMANAN_GUDANG', 'L2.E1.POOL_MUTU_DASAR', 'L3.OPS39.ASURANSI_GUDANG']
    pool = dict(zip(G1, [bers['TL'] * p1, bers['SP'] * p1, bers['PY'] * p1] + [g(n, t) * I for n in dsr1]))
    ger = {G1[3 + j]: g('L2.E1.POOL_%s_TARIF' % n, t) * CG[t]['jm'] * I for j, n in enumerate(('LISTRIK', 'AIR', 'PEML_ALAT'))}
    var = {x: pool[x] * g('L2.E1.POOL_VAR_PCT', t, g=x) for x in G1}; tet = {x: pool[x] - var[x] for x in G1}
    fs = CG[t]['fs']; ser = {x: tet[x] * fs for x in G1}; idle = sum(tet[x] - ser[x] for x in G1)
    gud = sum(var.values()) + sum(ser.values()) + sum(ger.values()); upah = bers['L'] * p1
    hj = sum(GD[t]['hj'].values())
    e1 = dict(pool=pool, ger=ger, var=var, tet=tet, ser=ser, idle=idle, gud=gud, upah=upah, layan=upah + gud, hj=hj,
              hpp=upah + gud + idle + hj, tunai=sum(pool[x] for x in G1[3:]) + sum(ger.values()))
    CO[t] = dict(bers=bers, p6=p6, p1=p1, e6=e6, e1=e1)
GPKG = {t: {v: (sum(FR[t][v, c]['neto'] for c in C) - CO[t]['e6']['v'][v]['hpp']) / sum(FR[t][v, c]['n'] for c in C)
            / sum(FR[t][v, c]['mu'] for c in C) for v in V6} for t in T}

# ------------------------------------------------------------------ F, G, K..N laporan
GAID = ['SEWA_KANTOR', 'UTIL_KANTOR', 'KOMUNIKASI', 'ATK', 'PERJALANAN', 'PROFESIONAL', 'IZIN', 'ASURANSI', 'TI', 'PEML_KANTOR',
        'REPRESENTASI', 'SUMBANGAN', 'BANK', 'LAIN_UMUM']
KI = [f for f in FAS if ATR['f', 'L1', f]['L1.12.JENIS'] == 'BERJANGKA'][0]
RK = [f for f in FAS if ATR['f', 'L1', f]['L1.12.JENIS'] == 'REVOLVER'][0]
TP, PM, TPH = g('L1.13.TARIF_PPN'), g('L1.13.PORSI_PPN_MASUKAN'), g('L1.13.TARIF_PPH')
PF = 1 + TP * PM
def bs_awal():
    piut = sum(sa('L1.14.PIUTANG', c=c) for c in C); ck = sum(sa('L1.14.CKPN_SALDO', c=c) for c in C)
    pers = sum(sa('L2.E6.SALDO_BAHAN', m=m) for m in M); oplain = sa('L2.E6.KASBON_SALDO') + sa('L2.E6.PIUTANG_KLAIM')
    mka = piut - ck + pers + oplain + sa('L1.14.PIUTANG_TALANGAN') + sa('L1.14.UM_PEMASOK') + sa('L1.12.PREPAID_SALDO')
    mkl = (sa('L1.14.UTANG_BAHAN') + sa('L1.14.UTANG_LAIN') + sum(sa('L1.14.UM_PELANGGAN', c=c) for c in C) + sa('L1.12.AKRUAL')
           + sum(sa('L1.9.' + n, k=k) for n in ('UTANG_THR', 'UTANG_GAJI', 'UTANG_BPJS', 'UTANG_BONUS') for k in K)
           + sa('L1.9.LIAB_IMBALAN') + sa('L1.13.UTANG_PPH') + sa('L1.13.SALDO_PPN') + sa('L1.12.PROVISI'))
    fa = sum(sa('L1.11.HARGA', a=x) - sa('L1.11.AKUM', a=x) for x in A)
    aset = sa('L1.15.KAS') + mka + fa + sa('L1.13.PAJAK_TANGGUHAN_SALDO')
    liab = mkl + sum(sa('L1.12.PINJAMAN', f=f) for f in FAS)
    return dict(mka=mka, mkl=mkl, aset=aset, liab=liab, ek=sa('L1.13.MODAL') + sa('L1.13.SALDO_LABA') + sa('L1.13.AKUM_OCI'))
OPEN = bs_awal()
R = {}
z = dict(kas=sa('L1.15.KAS'), piut=sum(sa('L1.14.PIUTANG', c=c) for c in C), ckpn=sum(sa('L1.14.CKPN_SALDO', c=c) for c in C),
         tal=sa('L1.14.PIUTANG_TALANGAN'), kasbon=sa('L2.E6.KASBON_SALDO'), pklaim=sa('L2.E6.PIUTANG_KLAIM'),
         umpk=sa('L1.14.UM_PEMASOK'), ump=sum(sa('L1.14.UM_PELANGGAN', c=c) for c in C), ub=sa('L1.14.UTANG_BAHAN'),
         ul=sa('L1.14.UTANG_LAIN'), akr=sa('L1.12.AKRUAL'), ug=sum(sa('L1.9.UTANG_GAJI', k=k) for k in K),
         ubp=sum(sa('L1.9.UTANG_BPJS', k=k) for k in K), imb=sa('L1.9.LIAB_IMBALAN'), prov=sa('L1.12.PROVISI'),
         ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'), pt=sa('L1.13.PAJAK_TANGGUHAN_SALDO'), ki=sa('L1.12.PINJAMAN', f=KI),
         rk=sa('L1.12.PINJAMAN', f=RK), sl=sa('L1.13.SALDO_LABA'), oci=sa('L1.13.AKUM_OCI'), modal=sa('L1.13.MODAL'),
         mka=OPEN['mka'], mkl=OPEN['mkl'], pkp=-g('L1.13.RUGI_FISKAL_AWAL'), pph_ytd=F(0))
for t in T:
    D, I, y = DAYS[t], IINF[t], {}
    y['z'] = z; e6, e1 = CO[t]['e6'], CO[t]['e1']
    y['fr'] = sum(NETO_C[t].values()); y['jasa'] = sum(GD[t]['pj'].values()); y['pend'] = y['fr'] + y['jasa']
    y['hpp'] = e6['hpp'] + e1['hpp']; y['lk'] = y['pend'] - y['hpp']
    # F
    y['komisi'] = sum(NETO_C[t][c] * g('L1.8.KOMISI_PCT', t, c=c) for c in C)
    y['promosi'] = g('L1.8.PROMOSI_DASAR', t) * I; y['listing'] = sum(g('L1.8.LISTING', t, c=c) for c in C)
    y['piut_c'] = {c: NETO_C[t][c] * (1 + g('L1.13.PORSI_KENA_PPN', t, c=c) * TP) * g('L1.14.DSO', t, c=c) / D for c in C}
    y['ckpn_c'] = {c: y['piut_c'][c] * g('L1.14.CKPN_PCT', t, c=c) for c in C}
    y['piut'], y['ckpn'] = sum(y['piut_c'].values()), sum(y['ckpn_c'].values())
    y['bck'] = y['ckpn'] - z['ckpn']; y['peny_jual'] = peny_tuj(t, 'JUAL')
    y['bj'] = y['komisi'] + y['promosi'] + y['listing'] + SD[t]['JUAL']['tot'] + y['peny_jual'] + y['bck'] + KHUSUS[t]
    # G
    y['ga'] = {n: sum(g('L1.10.%s_DASAR' % n, t, d=d) for d in DEP) * I for n in GAID}; y['gat'] = sum(y['ga'].values())
    y['imbal'] = g('L1.9.IMBALAN_KERJA', t); y['alok'] = g('L1.18.BIAYA_BERSAMA', t) * g('L1.18.PORSI_ENTITAS', t)
    y['peny_umum'] = peny_tuj(t, 'UMUM')
    y['bu'] = y['gat'] + SD[t]['UMUM']['tot'] + y['peny_umum'] + y['imbal'] + PP[t]['amort'] + y['alok']
    # K-100
    y['lepas'] = sum(FA[t][x]['laba'] for x in A); y['ll'] = g('L1.15.LAIN_LAIN', t); y['pb'] = g('L1.12.PROVISI_BEBAN', t)
    y['lain'] = y['lepas'] + y['ll'] - y['pb'] + BA[t]['pulih']
    y['ebit'] = y['lk'] - y['bj'] - y['bu'] + y['lain']
    y['peny_reg'] = sum(FA[t][x]['peny'] for x in A); y['peny'] = y['peny_reg'] + LS[t]['peny']
    y['b_ki'] = z['ki'] * g('L1.12.BUNGA_PCT', t, f=KI) / 12; y['b_rk'] = z['rk'] * g('L1.12.BUNGA_PCT', t, f=RK) / 12
    y['pbunga'] = g('L1.15.PDPT_BUNGA', t)
    y['keu'] = y['b_ki'] + y['b_rk'] + LS[t]['bunga'] - y['pbunga']; y['lsp'] = y['ebit'] - y['keu']
    # L
    y['kor'] = g('L1.13.KOREKSI', t); y['pkp'] = z['pkp'] + y['lsp'] + y['kor']
    y['pph_ytd'] = max(F(0), y['pkp']) * TPH; y['pajak'] = y['pph_ytd'] - z['pph_ytd']
    y['pt'] = g('L1.13.PAJAK_TANGGUHAN_SALDO', t); y['bpt'] = z['pt'] - y['pt']
    y['lb'] = y['lsp'] - y['pajak'] - y['bpt']
    y['uk'] = g('L1.9.UKUR_ULANG', t); y['ocib'] = -y['uk']; y['oci'] = z['oci'] - y['uk']
    y['ppn_k'] = (sum(NETO_C[t][c] * g('L1.13.PORSI_KENA_PPN', t, c=c) for c in C) + y['jasa']) * TP
    y['beli'] = sum(BH[t][m]['rp'] for m in M); y['capex'] = sum(FA[t][x]['capex'] for x in A)
    y['tunai'] = e6['tunai'] + e1['tunai']
    y['dl'] = y['gat'] + y['tunai'] + y['promosi'] + y['listing'] + KHUSUS[t]
    y['ppn_m'] = (y['beli'] + y['dl'] + y['capex']) * TP * PM
    y['setor'] = max(F(0), z['ppn']); y['ppn'] = z['ppn'] + y['ppn_k'] - y['ppn_m'] - y['setor']
    y['p25'], y['p29'] = g('L1.13.PPH25', t), g('L1.13.BAYAR_PPH29', t)
    y['pph'] = z['pph'] + y['pajak'] - y['p25'] - y['p29']
    # M
    y['ub'] = y['beli'] * PF * g('L1.14.DPO_BAHAN', t) / D; y['ul'] = y['dl'] * PF * g('L1.14.DPO_LAIN', t) / D
    y['akr'] = (y['gat'] + y['tunai']) * g('L1.12.HARI_AKRUAL', t) / D
    y['pes'] = g('L1.9.BAYAR_PESANGON', t); y['imb'] = z['imb'] + y['imbal'] - y['pes'] + y['uk']
    y['pp'] = g('L1.12.PROVISI_PAKAI', t); y['prov'] = z['prov'] + y['pb'] - y['pp']
    y['pers'] = sum(BH[t][m]['ev'] for m in M); y['kasbon'], y['pklaim'] = BA[t]['kasbon'], BA[t]['pklaim']
    y['tal'] = g('L3.OPS39.TALANGAN_BULAN', t) * g('L3.OPS39.HARI_TAGIH_TALANGAN', t) / D
    y['ump'] = sum(g('L1.14.UM_PELANGGAN', t, c=c) for c in C); y['umpk'] = g('L1.14.UM_PEMASOK', t)
    y['prepaid'] = PP[t]['akhir']
    for n, k_ in (('thr', 'thr_ak'), ('bon', 'bon_ak'), ('ug', 'ug'), ('ubp', 'ub')): y[n] = sum(SD[t][k][k_] for k in K)
    y['mka'] = y['piut'] - y['ckpn'] + y['pers'] + y['kasbon'] + y['pklaim'] + y['tal'] + y['umpk'] + y['prepaid']
    y['mkl'] = (y['ub'] + y['ul'] + y['ump'] + y['akr'] + y['thr'] + y['ug'] + y['ubp'] + y['bon'] + y['imb'] + y['pph'] + y['ppn']
                + y['prov'])
    # K-103, K-71
    y['op'] = y['lb'] + y['peny'] + y['bpt'] - y['lepas'] - (y['mka'] - z['mka']) + (y['mkl'] - z['mkl']) - y['uk']
    y['hasil'] = sum(FA[t][x]['hasil'] for x in A); y['inv'] = y['hasil'] - y['capex']
    y['cair'] = sum(g('L1.12.CAIR', t, f=f) for f in FAS); y['angs'] = sum(g('L1.12.ANGSURAN', t, f=f) for f in FAS)
    y['div'] = g('L1.13.DIVIDEN', t)
    y['fin0'] = y['cair'] - y['angs'] - LS[t]['pokok'] - y['div']
    pre_ = z['kas'] + y['op'] + y['inv'] + y['fin0']; kmin = g('L1.12.KAS_MIN', t)
    y['kas_pre'] = pre_
    y['rv'] = min(kmin - pre_, g('L1.12.PLAFON', t, f=RK) - z['rk']) if pre_ < kmin else -min(pre_ - kmin, z['rk'])
    y['fin'] = y['fin0'] + y['rv']; y['net'] = y['op'] + y['inv'] + y['fin']; y['kas'] = z['kas'] + y['net']
    # kas metode langsung (pemeriksaan terpisah, disusun dari penerimaan dan pembayaran)
    sdm = sum(SD[t][k]['gaji'] + SD[t][k]['uh'] + SD[t][k]['bpjs'] + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K) \
        - (y['ug'] - z['ug']) - (y['ubp'] - z['ubp'])
    masuk = (sum(NETO_C[t][c] * (1 + g('L1.13.PORSI_KENA_PPN', t, c=c) * TP) for c in C) - (y['piut'] - z['piut'])
             + y['jasa'] * (1 + TP) + y['ump'] - z['ump'] + BA[t]['pulih'] - (y['pklaim'] - z['pklaim']) + y['hasil']
             + y['pbunga'] + y['ll'] + y['cair'] + y['rv'])
    keluar = (y['beli'] * PF - (y['ub'] - z['ub']) + y['dl'] * PF - (y['ul'] - z['ul']) - (y['akr'] - z['akr']) + e1['hj'] + BA[t]['uj']
              + y['komisi'] + y['alok'] + (y['kasbon'] - z['kasbon']) + (y['tal'] - z['tal']) + (y['umpk'] - z['umpk']) + sdm
              + y['pes'] + y['pp'] + PP[t]['bayar'] + y['capex'] * PF + LS[t]['bayar'] + y['b_ki'] + y['b_rk'] + y['angs']
              + y['setor'] + y['p25'] + y['p29'] + y['div'])
    y['masuk'], y['keluar'], y['kas_langsung'] = masuk, keluar, z['kas'] + masuk - keluar
    # neraca (K-102)
    y['ki'] = z['ki'] + y['cair'] - y['angs']; y['rk'] = z['rk'] + y['rv']
    y['fa_h'], y['fa_ak'], y['adp'] = (sum(FA[t][x][n] for x in A) for n in ('h', 'ak', 'adp'))
    y['rou'], y['ls'] = LS[t]['rou'], LS[t]['liab']
    y['modal'] = z['modal']; y['sl'] = z['sl'] + y['lb'] - y['div']
    y['aset'] = y['kas'] + y['mka'] + y['fa_h'] - y['fa_ak'] + y['adp'] + y['rou'] + y['pt']
    y['liab'] = y['mkl'] + y['ki'] + y['rk'] + y['ls']; y['ek'] = y['modal'] + y['sl'] + y['oci']
    R[t] = y; z = y

# ------------------------------------------------------------------ pemeriksaan sendiri
def periksa():
    o = [('awal', 'tb_awal berjumlah nol', sum(TB0.values())), ('awal', 'aset - liab - ekuitas pembuka', OPEN['aset'] - OPEN['liab'] - OPEN['ek'])]
    for t in T:
        x, e6, e1 = R[t], CO[t]['e6'], CO[t]['e1']
        o += [(t, 'aset - liab - ekuitas', x['aset'] - x['liab'] - x['ek']), (t, 'kas - kas metode langsung', x['kas'] - x['kas_langsung']),
              (t, 'kas awal + arus bersih - kas akhir', x['z']['kas'] + x['op'] + x['inv'] + x['fin'] - x['kas'])]
        for m in M:
            q = BH[t][m]
            o += [(t, f'mutasi satuan {m}', q['su'] + q['beli'] - q['pk'] - q['akhir']), (t, f'stok = target {m}', q['akhir'] - q['target']),
                  (t, f'saldo Rp = stok x rata-rata {m}', q['ev'] - q['akhir'] * q['avg'])]
        q = IG[t]
        o += [(t, 'isi gudang = target', q['akhir'] - q['target']),
              (t, 'pool E6 - alokasi - menganggur', sum(e6['pool'].values()) - sum(e6['v'][v]['alok'] for v in V6) - e6['idle']),
              (t, 'tarif E6 - alokasi', sum(e6['ger'].values()) - sum(e6['v'][v]['ovg'] for v in V6)),
              (t, 'pool E1 - biaya gudang - menganggur', sum(e1['pool'].values()) + sum(e1['ger'].values()) - e1['gud'] - e1['idle']),
              (t, 'biaya bersama - E6 - E1', sum(CO[t]['bers'].values()) - sum(e6['pool'][k] for k in G6[:3]) - sum(e6['v'][v]['upah'] for v in V6)
               - sum(e1['pool'][k] for k in G1[:3]) - e1['upah']),
              (t, 'shipment - vendor - sendiri', sum(FR[t][k_]['n'] - FR[t][k_]['nv'] - FR[t][k_]['ns'] for k_ in FR[t]))]
    return o

if __name__ == '__main__':
    r = lambda v: f"{rnd(v):,}"
    for t in T:
        x = R[t]
        print('==', t)
        print(' hs', float(AR[t]['v'][PKP]['hs']), 'uhs', float(AR[t]['uhs']), 'uhp', float(AR[t]['uhp']), 'util', round(float(AR[t]['util']), 4), 'fs6', round(float(AR[t]['fs']), 4), 'km', float(AR[t]['v'][PKP]['km']))
        print(' fr', r(x['fr']), 'jasa', r(x['jasa']), 'pend', r(x['pend']), 'm3k', [float(v) for v in GD[t]['m3k'].values()], 'keluar', float(GD[t]['keluar']), 'terima', round(float(IG[t]['terima']), 4))
        print(' util', round(float(CG[t]['umax']), 4), 'ruang', round(float(CG[t]['ur']), 4), 'fs1', round(float(CG[t]['fs']), 4), {s: round(float(CG[t]['s'][s]['util']), 4) for s in S})
        print(' idle6', r(CO[t]['e6']['idle']), 'idle1', r(CO[t]['e1']['idle']), 'hpp6', r(CO[t]['e6']['hpp']), 'hpp1', r(CO[t]['e1']['hpp']), 'tunai6', r(CO[t]['e6']['tunai']), 'tunai1', r(CO[t]['e1']['tunai']), 'bersama', r(sum(CO[t]['bers'].values())))
        print(' uh', r(UH[t]['e6']), r(UH[t]['e1']), 'vendor', r(BA[t]['vendor']), 'pklaim', r(x['pklaim']), 'tal', r(x['tal']), 'ppn_k', r(x['ppn_k']), 'ppn', r(x['ppn']), 'pph', r(x['pph']), 'bck', r(x['bck']))
        print(' bj', r(x['bj']), 'bu', r(x['bu']), 'ebit', r(x['ebit']), 'lb', r(x['lb']), 'kas', r(x['kas']), 'rv', r(x['rv']), 'aset', r(x['aset']), 'l+e', r(x['liab'] + x['ek']))
    print('PV', r(PV), 'peny rou', r(PV / MASA))
    print('selisih tidak nol:', [(a_, n, float(v)) for a_, n, v in periksa() if v != 0], 'dari', len(periksa()))
    print('isian tak terbaca:', sorted({k_ for k_ in ISI if k_ not in PAKAI_ISI}))
