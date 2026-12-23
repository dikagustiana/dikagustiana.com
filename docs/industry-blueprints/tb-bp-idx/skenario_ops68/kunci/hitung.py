# Hitung tangan KUNCI OPS-68 (penyusun kunci), langsung dari KEBIJAKAN.md OPS-68 + masukan/ apa adanya.
# Tidak membaca registry/mesin. Presisi penuh (Fraction); pembulatan hanya saat menulis.
import csv
from fractions import Fraction as F

OUT = '/home/claude/backtest/OPS-68'
MAS = OUT + '/masukan'
T = ['2027-01', '2027-02', '2027-03']

def rd(f): return list(csv.DictReader(open(f, encoding='utf-8')))
_IS = {(r['id'], r['indeks'], r['periode']): r['nilai'] for r in rd(MAS + '/isian.csv')}
_SA = {(r['id'], r['indeks']): F(r['nilai']) for r in rd(MAS + '/saldo_awal.csv')}
TB0 = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}
_AG = rd(MAS + '/anggota.csv')
DAYS = {r['periode']: int(r['hari_kalender']) for r in rd(MAS + '/periode.csv')}
assert all(r['status'] == 'BP' for r in rd(MAS + '/periode.csv'))
PAKAI_ID = set()

def raw(id_, t='*', **ix):
    """nilai teks isian; kosong -> None. Bulan spesifik mengalahkan '*'."""
    PAKAI_ID.add(id_)
    i = '|'.join(f'{a}={b}' for a, b in ix.items())
    if (id_, i, t) in _IS: return _IS[(id_, i, t)]
    return _IS.get((id_, i, '*'))
def V(id_, t='*', **ix):
    r = raw(id_, t, **ix)
    return F(r) if r not in (None, '') else F(0)               # K-04
SA_PAKAI = set()
def S0(id_, **ix):
    i = '|'.join(f'{a}={b}' for a, b in ix.items())
    SA_PAKAI.add((id_, i))
    return _SA.get((id_, i), F(0))
def ang(d, lk): return [r['anggota'] for r in _AG if r['dimensi'] == d and r['lingkup'] == lk]
def mi(ym):
    y, m = ym.split('-')[:2]; return int(y) * 12 + int(m) - 1
def nx(i): return T[i + 1] if i < len(T) - 1 else T[i]        # K-03

C = ang('c', 'L1'); CM = ang('c', 'E12'); CK = ang('c', 'E8')
TV, DG, LR, CT = CM
RET, PRO = CK
MK = ang('m', 'E12'); GM = ang('g', 'E12')
P = ang('p', 'E8'); RT, PJ = P
RR = ang('r', 'E8'); SS = ang('s', 'E8'); BH = ang('m', 'E8')[0]; GK = ang('g', 'E8')
K = ang('k', 'L1'); DEPT = ang('d', 'L1'); A = ang('a', 'L1'); L = ang('l', 'L1'); FAS = ang('f', 'L1')
KI, RK = FAS
assert len(GM) == 9 and len(GK) == 10 and set(CM + CK) == set(C)
for sk in ('VOL', 'HARGA', 'BAHAN', 'ENERGI', 'UPAH'):
    assert V('L1.17.SKEN_' + sk) == 0 and not any(k[0] == 'L1.17.SKEN_' + sk for k in _IS)   # K-08 kosong = faktor 1

# ------------------------------------------------------------------ A. kalender dan indeks
HK, IINF, IUPAH = {}, {}, {}
a = b = F(1)
for t in T:
    HK[t] = DAYS[t] - V('L1.1.HARI_LIBUR', t)
    a *= 1 + V('L1.1.INFLASI', t); b *= 1 + V('L1.1.NAIK_UPAH', t)
    IINF[t], IUPAH[t] = a, b
TPPN, PMASUK = V('L1.13.TARIF_PPN'), V('L1.13.PORSI_PPN_MASUKAN')
FPPNM = 1 + TPPN * PMASUK

# ================================================================== B.1 + C.1 + D.1 ENGINE MEDIA
O3 = 'L3.OPS68.'
AGEN = {c: raw(O3 + 'PERAN_E12', c=c) == 'AGEN' for c in CM}
assert all(raw(O3 + 'PERAN_E12', c=c) in ('AGEN', 'PRINSIPAL') for c in CM)
assert all(raw(O3 + 'PELANGGAN_KONTRAK_E12', c=c) == 'PENGGUNA' for c in CM)
def E12(n, t, c): return V(O3 + n + '_E12', t, c=c)
MD = {t: {} for t in T}
for t in T:                                                    # K-11..K-16, K-20
    for c in CM:
        ag = AGEN[c]
        vol = E12('VOL_JUAL', t, c); harga = E12('HARGA', t, c)
        ntb = vol * harga
        ntb_a = ntb if ag else F(0); ntb_p = F(0) if ag else ntb
        take = E12('TAKE_RATE', t, c)
        kom = ntb_a * take
        reb = ntb_a * E12('INSENTIF_PCT', t, c)
        fee = vol * E12('LAYANAN_UNIT', t, c) if ag else F(0)
        refund = ntb * E12('REFUND_PCT', t, c)
        ref_a = refund if ag else F(0); ref_p = F(0) if ag else refund
        kbatal = ref_a * take * E12('PORSI_KOMISI_BALIK', t, c)
        kneto = kom + reb - kbatal
        promo = ntb * E12('PROMO_PCT', t, c)
        pra = kom + reb + fee + ntb_p - kbatal - ref_p
        kurang = min(promo, max(F(0), pra))
        bpromo = promo - kurang
        neto = pra - kurang
        tagih = ntb - refund + fee
        pk = E12('PORSI_KREDIT', t, c)
        MD[t][c] = dict(vol=vol, harga=harga, ntb=ntb, ntb_a=ntb_a, ntb_p=ntb_p, take=take, kom=kom, reb=reb, fee=fee, refund=refund,
                        ref_a=ref_a, ref_p=ref_p, kbatal=kbatal, kneto=kneto, promo=promo, pra=pra, kurang=kurang, bpromo=bpromo,
                        neto=neto, tagih=tagih, pk=pk, tk=tagih * pk, dppn=(kneto + fee) if ag else tagih,
                        ppnp=((kneto + fee) if ag else tagih) * pk * V('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN,   # K-20 PPN atas tagihan kredit
                        jual_lain=V('L2.E12.BEBAN_JUAL_LAIN', t, c=c))
for c in CM:
    ag = AGEN[c]
    pr0 = S0('L2.E12.PIUT_REFUND', c=c); dt0 = S0('L2.E12.DANA_TITIPAN', c=c); up0 = S0('L2.E12.UTANG_PEMASOK', c=c)
    su = S0('L2.E12.STOK_UNIT', c=c); sv = S0('L2.E12.SALDO_BLOK', c=c); dp0 = S0('L2.E12.DEPOSIT', c=c)
    um0 = S0('L2.E12.UM_PELANGGAN', c=c); ubi0 = S0('L2.E12.UTANG_BIAYA', c=c)
    for i, t in enumerate(T):
        D = DAYS[t]; m = MD[t][c]; n = MD[nx(i)][c]
        # K-21
        rb = m['ref_a'] * (1 - m['pk'])
        pr = rb * E12('HARI_REFUND', t, c) / D
        rk_ = pr0 + rb - pr
        # K-22
        dterima = m['ntb_a'] * (1 - m['pk']); kpot = m['kneto'] * (1 - m['pk'])
        target = (dterima - kpot) * E12('HARI_TITIP', t, c) / D
        setor_mentah = dt0 + dterima - rk_ - kpot - target
        setor = max(F(0), setor_mentah)
        dt = dt0 + dterima - setor - rk_ - kpot
        # K-23
        kb = (m['ntb_a'] - m['ref_a'] - m['kneto']) * m['pk']
        setk = max(F(0), up0 + kb - kb * E12('HARI_UTANG_PEMASOK', t, c) / D)
        up = up0 + kb - setk
        # K-26 (revisi 11): hanya bagian NTB prinsipal bulan berikut yang tidak dijual kredit
        umd_ = n['ntb_p'] * (1 - n['pk'])
        um = umd_ * E12('HARI_MUKA', t, c) / D
        m.update(um_ntb=n['ntb_p'], um_pk=n['pk'], um_dasar=umd_, um0=um0)
        # K-28, K-28a
        def upakai(tt): return F(0) if ag else MD[tt][c]['vol'] * (1 - E12('REFUND_PCT', tt, c))
        pakai = upakai(t); hangus = su * E12('HANGUS_PCT', t, c)
        tstok = upakai(nx(i)) * E12('HARI_STOK_BLOK', t, c) / D
        beli = max(F(0), pakai + hangus + tstok - su)
        sak = su + beli - pakai - hangus
        beli_rp = beli * E12('HARGA_BELI', t, c)
        avg = (sv + beli_rp) / (su + beli) if su + beli else F(0)
        hpp_blok = pakai * avg; hpp_hangus = hangus * avg
        ev = sv + beli_rp - hpp_blok - hpp_hangus
        # K-28b
        dbayar = V('L2.E12.DEPOSIT_BAYAR', t, c=c)
        dpakai = min(dp0 + dbayar, beli_rp * E12('PORSI_DEPOSIT', t, c))
        dp = dp0 + dbayar - dpakai
        # K-29, K-29a, K-29c
        biaya_u = sum(V('L2.E12.BIAYA_UNIT', t, c=c, m=x) for x in MK)
        tur = biaya_u * pakai * IINF[t]
        selisih = m['ntb_a'] * E12('SELISIH_PCT', t, c)
        ubi = (beli_rp - dpakai + tur) * FPPNM * E12('HARI_UTANG_BIAYA', t, c) / D
        m.update(rb=rb, pr0=pr0, pr=pr, rk=rk_, dterima=dterima, kpot=kpot, target=target, setor=setor, setor_mentah=setor_mentah,
                 dt0=dt0, dt=dt, kb=kb, up0=up0, setk=setk, up=up, um=um, um0=um0, su=su, pakai=pakai, hangus=hangus, tstok=tstok,
                 beli=beli, sak=sak, sv=sv, beli_rp=beli_rp, avg=avg, hpp_blok=hpp_blok, hpp_hangus=hpp_hangus, ev=ev, dp0=dp0,
                 dbayar=dbayar, dpakai=dpakai, dp=dp, biaya_u=biaya_u, tur=tur, selisih=selisih, ubi=ubi, ubi0=ubi0)
        pr0, dt0, up0, su, sv, dp0, um0, ubi0 = pr, dt, up, sak, ev, dp, um, ubi

# ================================================================== B.2 + C.2 + D.2 ENGINE KREATIF
HCD = {k: V('L1.9.HC_DASAR', k=k) for k in K}
def E8(n, t='*', **ix): return V(O3 + n + '_E8', t, **ix)
TN = {t: {} for t in T}
for t in T:                                                    # K-110
    for r in RR:
        orang = HCD['LANGSUNG'] * E8('PORSI_PERAN', t, r=r); harian = E8('HC_HARIAN_R', t, r=r)
        hadir = HK[t] - E8('HARI_ABSEN', t, r=r); js = E8('JAM_SHIFT', t, r=r)
        reg = (orang + harian) * js * hadir
        TN[t][r] = dict(orang=orang, harian=harian, hadir=hadir, js=js, reg=reg, lembur=E8('JAM_LEMBUR', t, r=r),
                        kap=reg + E8('JAM_LEMBUR', t, r=r), jh=harian * js * hadir)
KR = {t: {} for t in T}; VP = {t: {} for t in T}
for t in T:                                                    # K-112..K-116
    for p in P:
        for c in CK:
            ix = dict(p=p, c=c)
            tag = E8('PERMINTAAN', t, **ix) - E8('TOLAK_UNIT', t, **ix); tt = E8('VOL_TAK_TAGIH', t, **ix)
            kot = tag * E8('HARGA', t, **ix)
            disk = kot * E8('DISKON_PCT', t, **ix); sla = (kot - disk) * E8('POTONGAN_SLA_PCT', t, **ix)
            KR[t][(p, c)] = dict(minta=E8('PERMINTAAN', t, **ix), tolak=E8('TOLAK_UNIT', t, **ix), tag=tag, tt=tt,
                                 harga=E8('HARGA', t, **ix), kot=kot, disk=disk, sla=sla, neto=kot - disk - sla)
        tg = sum(KR[t][(p, c)]['tag'] for c in CK); tt = sum(KR[t][(p, c)]['tt'] for c in CK)
        VP[t][p] = dict(tag=tg, tt=tt, kerja=tg + tt)
NK = {t: {c: sum(KR[t][(p, c)]['neto'] for p in P) for c in CK} for t in T}
KT = {t: {} for t in T}                                        # K-119
PINT = {t: {c: V('L2.E8.PORSI_INTERNAL', t, c=c) for c in CK} for t in T}
for c in CK:
    ak0 = S0('L2.E8.ASET_BELUM_TAGIH', c=c); lk0 = S0('L2.E8.PDPT_MUKA', c=c)
    for t in T:
        neto = NK[t][c]
        ak = neto * E8('HARI_BELUM_TAGIH', t, c=c) / DAYS[t]
        um = E8('UM_KONTRAK_TERIMA', t, c=c)
        diakui = min(lk0 + um, neto); lk = lk0 + um - diakui
        tg = neto - (ak - ak0) - diakui
        KT[t][c] = dict(neto=neto, ak0=ak0, ak=ak, um=um, lk0=lk0, diakui=diakui, lk=lk, tagihan=tg, dasar=tg * (1 - PINT[t][c]), dppn=(tg + um) * (1 - PINT[t][c]),
                        jual_lain=V('L2.E8.BEBAN_JUAL_LAIN', t, c=c))
        ak0, lk0 = ak, lk
JU = {(p, r): E8('JAM_UNIT', p=p, r=r) for p in P for r in RR}   # K-120
UL = {p: E8('ULANG_PCT', p=p) for p in P}; QC = {p: E8('QC_PCT', p=p) for p in P}; TG = {p: E8('TUNGGU_PCT', p=p) for p in P}
JUP = {p: sum(JU[(p, r)] for r in RR) for p in P}
JAU = {p: sum(V('L2.E8.JAM_ALAT_UNIT', p=p, s=s) for s in SS) for p in P}
JM = {}
for t in T:                                                    # K-121, K-122
    pr_ = {}
    for r in RR:
        d = dict(tag=sum(VP[t][p]['tag'] * JU[(p, r)] for p in P), tt=sum(VP[t][p]['tt'] * JU[(p, r)] for p in P),
                 ul=sum(VP[t][p]['kerja'] * JU[(p, r)] * UL[p] for p in P), qc=sum(VP[t][p]['kerja'] * JU[(p, r)] * QC[p] for p in P),
                 tg=sum(VP[t][p]['kerja'] * JU[(p, r)] * TG[p] for p in P))
        d['butuh'] = sum(d.values()); d['util'] = d['butuh'] / TN[t][r]['reg']
        pr_[r] = d
    pen = max(RR, key=lambda r: pr_[r]['util'])
    bt = sum(pr_[r]['butuh'] for r in RR); kp = sum(TN[t][r]['kap'] for r in RR)
    jo = {p: VP[t][p]['kerja'] * JUP[p] * (1 + UL[p] + QC[p] + TG[p]) for p in P}
    ja = {p: VP[t][p]['kerja'] * JAU[p] * (1 + UL[p]) for p in P}
    JM[t] = dict(r=pr_, pen=pen, upen=pr_[pen]['util'], bt=bt, kp=kp, serap=min(F(1), bt / kp), jo=jo, ja=ja,
                 jot=sum(jo.values()), jat=sum(ja.values()))
PK = {t: {p: VP[t][p]['kerja'] * V('L2.E8.RESEP', t, p=p, m=BH) * (1 + UL[p]) * (1 + V('L2.E8.SELISIH_PAKAI', t, m=BH)) for p in P} for t in T}
INV = {}                                                       # K-123..K-125
su, sv = S0('L2.E8.STOK_UNIT', m=BH), S0('L2.E8.SALDO_BAHAN', m=BH)
assert not any(k[0] in ('L2.E8.HARGA_USD', 'L1.1.KURS') for k in _IS)
for i, t in enumerate(T):
    pk = sum(PK[t].values()); pkn = sum(PK[nx(i)].values())
    harga = V('L2.E8.HARGA_LOKAL', t, m=BH)
    tg = pkn * V('L2.E8.DIO_BAHAN', t, m=BH) / DAYS[t]
    beli = max(F(0), pk + tg - su); brp = beli * harga
    avg = (sv + brp) / (su + beli)
    d = dict(su=su, sv=sv, harga=harga, pakai=pk, pkn=pkn, target=tg, beli=beli, beli_rp=brp, avg=avg, np=pk * avg)
    su, sv = su + beli - pk, sv + brp - pk * avg
    d.update(sak=su, ev=sv); INV[t] = d
DL = {t: {} for t in T}
for t in T:                                                    # K-126, K-127, K-115
    for p in P:
        u = VP[t][p]['kerja']
        din = u * V('L2.E8.DINAS_UNIT', t, p=p) * V('L2.E8.TARIF_DINAS', t, p=p) * IINF[t]
        DL[t][p] = dict(bahan=PK[t][p] * INV[t]['avg'], dinas=din, tagih=din * V('L2.E8.TAGIH_DINAS_PCT', t, p=p) * (VP[t][p]['tag'] / u if u else 0),
                        sub=u * E8('SUBKON_UNIT', t, p=p) * IINF[t], lain=V('L2.E8.BIAYA_LAIN', t, p=p))

# ================================================================== H. SDM
SD = {t: {} for t in T}; PITCH = {}
thr0 = {k: S0('L1.9.UTANG_THR', k=k) for k in K}; bon0 = {k: S0('L1.9.UTANG_BONUS', k=k) for k in K}
UH = {}
for t in T:
    jp_ = V(O3 + 'JAM_PER_ORANG_PITCH', t)
    PITCH[t] = V(O3 + 'JAM_PITCH', t) / jp_ if jp_ else F(0)
    tj = V('L1.9.TARIF_JAM_HARIAN', t) * IUPAH[t]
    jm_media = V('L2.E12.HC_HARIAN', t) * V('L2.E12.JAM_KERJA_ORANG', t) * HK[t]
    jm_krea = sum(TN[t][r]['jh'] for r in RR)
    UH[t] = dict(tj=tj, jm=jm_media, jk=jm_krea, media=jm_media * tj, krea=jm_krea * tj)
    bln = int(t[-2:])
    for k in K:
        hc = HCD[k] + (PITCH[t] if k == 'JUAL' else 0)
        ds = (V('L1.9.GAJI_POKOK', t, k=k) + V('L1.9.TUNJANGAN', t, k=k)) * IUPAH[t]
        gaji = hc * ds * (1 + V('L1.9.LEMBUR_PCT', t, k=k))
        har = UH[t]['media'] + UH[t]['krea'] if k == 'LANGSUNG' else F(0)
        thr = hc * ds * V('L1.9.FAKTOR_THR', t, k=k) / 12; bon = hc * ds * V('L1.9.FAKTOR_BONUS', t, k=k) / 12
        def iur(pr):
            bt_ = raw('L1.9.BATAS_' + pr, t)
            return hc * (min(ds, F(bt_)) if bt_ else ds) * V('L1.9.TARIF_' + pr, t)
        ip = {pr: iur(pr) for pr in ('KES', 'JHT', 'JKK', 'JKM', 'JP')}
        bpjs = sum(ip.values())
        tb_ = thr0[k] + thr if bln == V('L1.9.BULAN_THR', t) else F(0)
        bb_ = bon0[k] + bon if bln == V('L1.9.BULAN_BONUS', t) else F(0)
        SD[t][k] = dict(hc=hc, ds=ds, gaji=gaji, har=har, thr=thr, bon=bon, ip=ip, bpjs=bpjs, tot=gaji + har + thr + bon + bpjs,
                        thr0=thr0[k], thr_b=tb_, thr1=thr0[k] + thr - tb_, bon0=bon0[k], bon_b=bb_, bon1=bon0[k] + bon - bb_,
                        ug=(gaji + har) * V('L1.9.HARI_BAYAR_GAJI', t) / DAYS[t], ub=bpjs * V('L1.9.HARI_BAYAR_BPJS', t) / DAYS[t])
        thr0[k], bon0[k] = SD[t][k]['thr1'], SD[t][k]['bon1']

# ================================================================== I, J. aset tetap, sewa, dibayar di muka
ATR = {(r['dimensi'], r['anggota']): r['atribut'] for r in _AG}
FA = {t: {} for t in T}; TUJ = {}
for a_ in A:
    TUJ[a_] = raw('L1.11.TUJUAN', a=a_); assert ATR[('a', a_)] == 'L1.11.TUJUAN=' + TUJ[a_]
    umur = V('L1.11.UMUR', a=a_); sisa = V('L1.11.NILAI_SISA', a=a_); tgl = raw('L1.11.TGL', a=a_)
    siap = raw('L1.11.BULAN_SIAP', a=a_); lepas = raw('L1.11.BULAN_LEPAS', a=a_)
    h, ak, adp = S0('L1.11.HARGA', a=a_), S0('L1.11.AKUM', a=a_), S0('L1.11.ADP', a=a_)
    assert h == V('L1.11.HARGA_AWAL', a=a_) and ak == V('L1.11.AKUM_AWAL', a=a_)
    for t in T:
        d = dict(h0=h, ak0=ak, adp0=adp, capex=V('L1.11.CAPEX', t, a=a_), hasil=V('L1.11.HASIL_JUAL', t, a=a_), peny=F(0), laba=F(0), pindah=F(0))
        adp += d['capex']
        if siap == t: d['pindah'] = adp; h += adp; adp = F(0)
        if lepas == t:
            d['laba'] = d['hasil'] - (h - ak); h = ak = F(0)
        else:
            mulai = tgl or siap
            if h > 0 and mi(mulai) <= mi(t) < mi(mulai) + umur:
                d['peny'] = (h - sisa) / umur; ak += d['peny']
        d.update(h=h, ak=ak, adp=adp, umur=umur, sisa=sisa); FA[t][a_] = d
LS = {t: {} for t in T}; TUJS = {}
for l_ in L:
    TUJS[l_] = raw('L1.12.TUJUAN_SEWA', l=l_); assert ATR[('l', l_)] == 'L1.12.TUJUAN_SEWA=' + TUJS[l_]
    mulai = raw('L1.12.MULAI_SEWA', l=l_); masa = int(V('L1.12.MASA_SEWA', l=l_)); r_ = V('L1.12.DISKONTO', l=l_) / 12
    byr0 = V('L1.12.BAYAR_SEWA', mulai, l=l_)
    pv = sum(byr0 / (1 + r_) ** n_ for n_ in range(masa))
    li, ro = S0('L1.12.LIAB_SEWA', l=l_), S0('L1.12.ROU', l=l_)
    for t in T:
        d = dict(li0=li, ro0=ro, tambah=pv if t == mulai else F(0), bunga=li * r_, bayar=V('L1.12.BAYAR_SEWA', t, l=l_), pv=pv, masa=masa,
                 peny=pv / masa if mi(mulai) <= mi(t) < mi(mulai) + masa else F(0))
        li = li + d['tambah'] + d['bunga'] - d['bayar']; ro = ro + d['tambah'] - d['peny']
        d.update(li=li, ro=ro, pokok=d['bayar'] - d['bunga']); LS[t][l_] = d
PP = {}                                                        # K-65
s0 = S0('L1.12.PREPAID_SALDO'); sisa_aw = s0; saldo = s0
mm = V('L1.12.MASA_MANFAAT'); sm = V('L1.12.SISA_MASA_AWAL') or mm
for t in T:
    aw = min(s0 / sm, sisa_aw)
    br = sum(V('L1.12.PREPAID_BAYAR', tb) / mm for tb in T if mi(tb) <= mi(t) < mi(tb) + mm)
    PP[t] = dict(awal=saldo, bayar=V('L1.12.PREPAID_BAYAR', t), am_awal=aw, am_baru=br, amort=aw + br)
    saldo = saldo + PP[t]['bayar'] - aw - br; sisa_aw -= aw; PP[t]['akhir'] = saldo
def peny_tuj(t, u):
    return sum(FA[t][a_]['peny'] for a_ in A if TUJ[a_] == u) + sum(LS[t][l_]['peny'] for l_ in L if TUJS[l_] == u)

# ================================================================== E. pool, serap, alokasi, beban pokok
PBM, PBK = V(O3 + 'PORSI_BERSAMA_E12'), V(O3 + 'PORSI_BERSAMA_E8')
def alokasi(pool, var_pct, bas_pool, basis, util, kapn, ang_):
    fs = min(F(1), util / kapn)
    var = {g: pool[g] * var_pct[g] for g in pool}; tet = {g: pool[g] - var[g] for g in pool}
    idle = sum(tet[g] * (1 - fs) for g in pool)
    sb = {b_: sum(v.values()) for b_, v in basis.items()}
    assert all(sb[bas_pool[g]] > 0 for g in pool)
    al = {x: {g: (var[g] + tet[g] * fs) * basis[bas_pool[g]][x] / sb[bas_pool[g]] for g in pool} for x in ang_}
    return fs, var, tet, idle, sb, al
BM = dict(zip(GM, ['jam', 'jam', 'luas', 'unit', 'jam', 'unit', 'sistem', 'unit', 'luas']))
BK = dict(zip(GK, ['orang', 'orang', 'alat', 'alat', 'orang', 'unit', 'alat', 'orang', 'orang', 'luas']))
NDM = dict(zip(GM[3:], ['SISTEM', 'PUSAT_LAYANAN', 'GATEWAY', 'PLATFORM', 'JAMINAN', 'RUANG']))
NDK = dict(zip(GK[3:], ['PEML_ALAT', 'KENDARAAN', 'LISENSI', 'UTIL_OPS', 'ASURANSI_OPS', 'PELATIHAN', 'PEML_FASILITAS']))
EM, EK = {}, {}
for t in T:
    I = IINF[t]; dep = peny_tuj(t, 'PABRIK'); sl, stl, ssp = (SD[t][k]['tot'] for k in ('LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK'))
    # ---------- media (K-30..K-37)
    jl = {c: MD[t][c]['vol'] * E12('JAM_LAYANAN_UNIT', t, c) for c in CM}; jlt = sum(jl.values())
    jt = (HCD['LANGSUNG'] * PBM + V('L2.E12.HC_HARIAN', t)) * V('L2.E12.JAM_KERJA_ORANG', t) * HK[t]
    ut = jlt / jt
    pool = {GM[0]: stl * PBM, GM[1]: ssp * PBM, GM[2]: dep * PBM}
    for g, n_ in NDM.items(): pool[g] = V(f'L2.E12.POOL_{n_}_DASAR', t) * I
    bas = dict(jam=jl, unit={c: MD[t][c]['vol'] for c in CM}, sistem={c: MD[t][c]['vol'] * V('L2.E12.JAM_SISTEM_UNIT', t, c=c) for c in CM},
               luas={c: V('L2.E12.LUAS_KANAL', t, c=c) for c in CM})
    fs, var, tet, idle, sb, al = alokasi(pool, {g: V('L2.E12.POOL_VAR_PCT', t, g=g) for g in GM}, BM, bas, ut, V('L2.E12.KAP_NORMAL', t), CM)
    ger = {GM[3]: V('L2.E12.POOL_SISTEM_TARIF', t) * sb['unit'] * I, GM[4]: V('L2.E12.POOL_PUSAT_LAYANAN_TARIF', t) * sb['jam'] * I}
    d = dict(jl=jl, jlt=jlt, jt=jt, ut=ut, pool=pool, bas=bas, sb=sb, fs=fs, var=var, tet=tet, idle=idle, al=al, ger=ger, sdm=sl * PBM, c={})
    for c in CM:
        m = MD[t][c]
        upah = d['sdm'] * jl[c] / jlt
        og = sum(ger[g] * bas[BM[g]][c] / sb[BM[g]] for g in ger); oa = sum(al[c].values())
        d['c'][c] = dict(upah=upah, og=og, oa=oa, ovh=oa + og, bl=m['hpp_blok'] + m['hpp_hangus'] + m['tur'] + m['selisih'] + upah + oa + og)
    d['hpp'] = sum(d['c'][c]['bl'] for c in CM) + idle
    d['tunai'] = sum(pool[g] for g in GM[3:]) + sum(ger.values())
    EM[t] = d
    # ---------- kreatif (K-129..K-137)
    j = JM[t]
    pool = {GK[0]: stl * PBK, GK[1]: ssp * PBK, GK[2]: dep * PBK}
    for g, n_ in NDK.items(): pool[g] = V(f'L3.OPS68.POOL_{n_}_DASAR_E8', t) * I
    bas = dict(orang=j['jo'], alat=j['ja'], unit={p: VP[t][p]['kerja'] for p in P}, luas={p: V('L2.E8.LUAS_JASA', t, p=p) for p in P})
    fs, var, tet, idle, sb, al = alokasi(pool, {g: E8('POOL_VAR_PCT', t, g=g) for g in GK}, BK, bas, j['upen'], E8('KAP_NORMAL', t), P)
    ger = {GK[3]: V('L2.E8.POOL_PEML_ALAT_TARIF', t) * j['jat'] * I, GK[4]: V('L2.E8.POOL_KENDARAAN_TARIF', t) * j['jot'] * I,
           GK[6]: V('L2.E8.POOL_UTIL_OPS_TARIF', t) * j['jat'] * I}
    sdm = sl * PBK
    d = dict(pool=pool, bas=bas, sb=sb, fs=fs, var=var, tet=tet, idle=idle, al=al, ger=ger, sdm=sdm, terserap=sdm * j['serap'],
             bench=sdm * (1 - j['serap']), p={})
    for p in P:
        upah = d['terserap'] * j['jo'][p] / j['jot']; x = DL[t][p]
        og = sum(ger[g] * bas[BK[g]][p] / sb[BK[g]] for g in ger); oa = sum(al[p].values())
        d['p'][p] = dict(upah=upah, og=og, oa=oa, ovh=oa + og, hpp=x['bahan'] + upah + x['dinas'] + x['sub'] + x['lain'] + oa + og)
    d['hpp'] = sum(d['p'][p]['hpp'] for p in P) + idle + d['bench']
    d['dinas'], d['sub'], d['lain'], d['tagih'] = (sum(DL[t][p][q_] for p in P) for q_ in ('dinas', 'sub', 'lain', 'tagih'))
    d['pt'] = sum(pool[g] for g in GK[3:]) + sum(ger.values())
    d['tunai'] = d['pt'] + d['dinas'] + d['sub'] + d['lain']
    d['umd'] = d['dinas'] * V('L2.E8.HARI_UM_DINAS', t) / DAYS[t]
    EK[t] = d

# ================================================================== F, G, K..N laporan
GAN = ['SEWA_KANTOR', 'UTIL_KANTOR', 'KOMUNIKASI', 'ATK', 'PERJALANAN', 'PROFESIONAL', 'IZIN', 'ASURANSI', 'TI', 'PEML_KANTOR',
       'REPRESENTASI', 'SUMBANGAN', 'BANK', 'LAIN_UMUM']
assert raw('L1.12.JENIS', f=KI) == 'BERJANGKA' and raw('L1.12.JENIS', f=RK) == 'REVOLVER'
R = {}
def sj(id_, d, ang_): return {x: S0(id_, **{d: x}) for x in ang_}
piut0 = sj('L1.14.PIUTANG', 'c', C); ck0 = sj('L1.14.CKPN_SALDO', 'c', C)
s = dict(kas=S0('L1.15.KAS'), ppn=S0('L1.13.SALDO_PPN'), pph=S0('L1.13.UTANG_PPH'), pt=S0('L1.13.PAJAK_TANGGUHAN_SALDO'),
         imb=S0('L1.9.LIAB_IMBALAN'), prov=S0('L1.12.PROVISI'), ki=S0('L1.12.PINJAMAN', f=KI), rk=S0('L1.12.PINJAMAN', f=RK),
         modal=S0('L1.13.MODAL'), sl=S0('L1.13.SALDO_LABA'), oci=S0('L1.13.AKUM_OCI'), ck=sum(ck0.values()), lsp=F(0), kor=F(0), pphy=F(0))
O = dict(piut=sum(piut0.values()), ck=s['ck'], pers=sum(sj('L2.E12.SALDO_BLOK', 'c', CM).values()) + S0('L2.E8.SALDO_BAHAN', m=BH),
         aol=sum(sum(sj('L2.E12.' + n_, 'c', CM).values()) for n_ in ('PIUT_REFUND', 'DEPOSIT')) + sum(sj('L2.E8.ASET_BELUM_TAGIH', 'c', CK).values()) + S0('L2.E8.UM_DINAS'),
         ump=S0('L1.14.UM_PEMASOK'), pre=S0('L1.12.PREPAID_SALDO'),
         ub=S0('L1.14.UTANG_BAHAN'), ul=S0('L1.14.UTANG_LAIN'), akr=S0('L1.12.AKRUAL'),
         thr=sum(sj('L1.9.UTANG_THR', 'k', K).values()), bon=sum(sj('L1.9.UTANG_BONUS', 'k', K).values()),
         ug=sum(sj('L1.9.UTANG_GAJI', 'k', K).values()), ubp=sum(sj('L1.9.UTANG_BPJS', 'k', K).values()),
         lol=sum(sum(sj('L2.E12.' + n_, 'c', CM).values()) for n_ in ('DANA_TITIPAN', 'UTANG_PEMASOK', 'UM_PELANGGAN', 'UTANG_BIAYA')) + sum(sj('L2.E8.PDPT_MUKA', 'c', CK).values()))
O['mka'] = O['piut'] - O['ck'] + O['pers'] + O['aol'] + O['ump'] + O['pre']
O['mkl'] = O['ub'] + O['ul'] + O['akr'] + O['thr'] + O['ug'] + O['ubp'] + O['bon'] + s['imb'] + s['pph'] + s['ppn'] + s['prov'] + O['lol']
O['fa'] = sum(FA[T[0]][a_]['h0'] - FA[T[0]][a_]['ak0'] + FA[T[0]][a_]['adp0'] for a_ in A)
O['aset'] = s['kas'] + O['mka'] + O['fa'] + s['pt'] + sum(LS[T[0]][l_]['ro0'] for l_ in L)
O['liab'] = O['mkl'] + s['ki'] + s['rk'] + sum(LS[T[0]][l_]['li0'] for l_ in L)
O['ek'] = s['modal'] + s['sl'] + s['oci']
assert O['aset'] == O['liab'] + O['ek'], (float(O['aset']), float(O['liab'] + O['ek']))
assert sum(TB0.values()) == 0
O['ppn'], O['pph'], O['kas'], O['sl'] = s['ppn'], s['pph'], s['kas'], s['sl']
mka0, mkl0 = O['mka'], O['mkl']
for t in T:
    D = DAYS[t]; I = IINF[t]; m = MD[t]; kt = KT[t]; em, ek = EM[t], EK[t]; x = {}
    # pendapatan dan eliminasi (K-142, K-143)
    neto = {c: (m[c]['neto'] if c in CM else NK[t][c]) for c in C}
    internal = sum(NK[t][c] * PINT[t][c] for c in CK)
    pend = sum(neto.values()) + ek['tagih'] - internal
    hpp = em['hpp'] + ek['hpp'] - internal
    # F
    vol = {c: (m[c]['vol'] if c in CM else sum(KR[t][(p, c)]['tag'] for p in P)) for c in C}
    kirim = sum(vol[c] * V('L1.8.KIRIM_UNIT', t, c=c) for c in C); listing = sum(V('L1.8.LISTING', t, c=c) for c in C)
    assert kirim == 0 and listing == 0
    komisi = sum(neto[c] * V('L1.8.KOMISI_PCT', t, c=c) for c in C)
    promosi = V('L1.8.PROMOSI_DASAR', t) * I
    khusus = sum(m[c]['jual_lain'] for c in CM) + sum(kt[c]['jual_lain'] for c in CK); bpromo = sum(m[c]['bpromo'] for c in CM)
    dpiut = {c: (m[c]['tk'] if c in CM else kt[c]['dasar']) for c in C}
    kena = {c: V('L1.13.PORSI_KENA_PPN', t, c=c) for c in C}; dso = {c: V('L1.14.DSO', t, c=c) for c in C}
    ppnp = {c: (m[c]['ppnp'] if c in CM else dpiut[c] * kena[c] * TPPN) for c in C}
    piut = {c: (dpiut[c] + ppnp[c]) * dso[c] / D for c in C}
    ck = {c: piut[c] * V('L1.14.CKPN_PCT', t, c=c) for c in C}
    bck = sum(ck.values()) - s['ck']
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_tuj(t, 'JUAL') + bck + bpromo + khusus
    # G
    ga = {n_: sum(V(f'L1.10.{n_}_DASAR', t, d=d_) for d_ in DEPT) * I for n_ in GAN}; gat = sum(ga.values())
    bersama = V('L1.18.BIAYA_BERSAMA', t) * V('L1.18.PORSI_ENTITAS', t); imbal = V('L1.9.IMBALAN_KERJA', t)
    bu = gat + SD[t]['UMUM']['tot'] + peny_tuj(t, 'UMUM') + imbal + PP[t]['amort'] + bersama
    # lain, keuangan
    lepas = sum(FA[t][a_]['laba'] for a_ in A); ll = V('L1.15.LAIN_LAIN', t); pb = V('L1.12.PROVISI_BEBAN', t); pp = V('L1.12.PROVISI_PAKAI', t)
    lain = lepas + ll - pb
    ebit = pend - hpp - bj - bu + lain
    preg = sum(FA[t][a_]['peny'] for a_ in A); prou = sum(LS[t][l_]['peny'] for l_ in L); ptot = preg + prou
    bki = s['ki'] * V('L1.12.BUNGA_PCT', t, f=KI) / 12; brk = s['rk'] * V('L1.12.BUNGA_PCT', t, f=RK) / 12
    bsw = sum(LS[t][l_]['bunga'] for l_ in L); pbg = V('L1.15.PDPT_BUNGA', t)
    keu = bki + brk + bsw - pbg
    lsp = ebit - keu
    # L pajak
    s['lsp'] += lsp; s['kor'] += V('L1.13.KOREKSI', t)
    pkp = s['lsp'] + s['kor'] - V('L1.13.RUGI_FISKAL_AWAL', t)
    pphy = max(F(0), pkp) * V('L1.13.TARIF_PPH', t); pph = pphy - s['pphy']; pphy0 = s['pphy']; s['pphy'] = pphy
    pt = V('L1.13.PAJAK_TANGGUHAN_SALDO', t); bpt = s['pt'] - pt
    lb = lsp - pph - bpt
    ukur = V('L1.9.UKUR_ULANG', t); oci = -ukur
    dppn = {c: (m[c]['dppn'] if c in CM else kt[c]['dppn']) for c in C}
    ppnk = (sum(dppn[c] * kena[c] for c in C) + ek['tagih']) * TPPN
    beli_b = INV[t]['beli_rp'] - internal
    ovt = em['tunai'] + ek['tunai']
    dbl = gat + ovt + kirim + promosi + listing + khusus
    capex = sum(FA[t][a_]['capex'] for a_ in A)
    dmed = sum(m[c]['beli_rp'] + m[c]['tur'] for c in CM)
    ppnm = (beli_b + dbl + capex + dmed) * TPPN * PMASUK
    setor = max(F(0), s['ppn']); ppn = s['ppn'] + ppnk - ppnm - setor
    p25, p29 = V('L1.13.PPH25', t), V('L1.13.BAYAR_PPH29', t); uph = s['pph'] + pph - p25 - p29
    # M modal kerja
    ub = beli_b * FPPNM * V('L1.14.DPO_BAHAN', t) / D; ul = dbl * FPPNM * V('L1.14.DPO_LAIN', t) / D
    akr = (gat + ovt) * V('L1.12.HARI_AKRUAL', t) / D
    pes = V('L1.9.BAYAR_PESANGON', t); imb = s['imb'] + imbal - pes + ukur; prov = s['prov'] + pb - pp
    blok = sum(m[c]['ev'] for c in CM); pers = blok + INV[t]['ev']
    sm_ = {n_: sum(m[c][n_] for c in CM) for n_ in ('pr', 'dp', 'dt', 'up', 'um', 'ubi')}
    akt = sum(kt[c]['ak'] for c in CK); lkt = sum(kt[c]['lk'] for c in CK)
    ump = V('L1.14.UM_PEMASOK', t)
    ug, ubp, thr, bon = (sum(SD[t][k][q_] for k in K) for q_ in ('ug', 'ub', 'thr1', 'bon1'))
    aol = sm_['pr'] + sm_['dp'] + akt + ek['umd']
    lol = sm_['dt'] + sm_['up'] + sm_['um'] + sm_['ubi'] + lkt
    mka = sum(piut.values()) - sum(ck.values()) + pers + aol + ump + PP[t]['akhir']
    mkl = ub + ul + akr + thr + ug + ubp + bon + imb + uph + ppn + prov + lol
    # N arus kas
    op = lb + ptot + bpt - lepas - (mka - mka0) + (mkl - mkl0) - ukur
    hasil = sum(FA[t][a_]['hasil'] for a_ in A); inv = hasil - capex
    cair, angs = V('L1.12.CAIR', t, f=KI), V('L1.12.ANGSURAN', t, f=KI); pokok = sum(LS[t][l_]['pokok'] for l_ in L)
    sm2, div = V('L1.13.SETOR_MODAL', t), V('L1.13.DIVIDEN', t)
    fin0 = cair - angs - pokok + sm2 - div
    pre = s['kas'] + op + inv + fin0; kmin = V('L1.12.KAS_MIN', t); sisa_pl = V('L1.12.PLAFON', t, f=RK) - s['rk']
    rv = min(kmin - pre, sisa_pl) if pre < kmin else -min(pre - kmin, s['rk'])
    fin = fin0 + rv; kas = pre + rv
    ki, rk = s['ki'] + cair - angs, s['rk'] + rv
    modal = s['modal'] + sm2; sl = s['sl'] + lb - div; ao = s['oci'] + oci
    fh, fk, adp = (sum(FA[t][a_][q_] for a_ in A) for q_ in ('h', 'ak', 'adp'))
    rou = sum(LS[t][l_]['ro'] for l_ in L); lsw = sum(LS[t][l_]['li'] for l_ in L)
    aset = kas + mka + fh - fk + adp + rou + pt
    liab = mkl + ki + rk + lsw; ekt = modal + sl + ao
    R[t] = dict(neto=neto, internal=internal, tagih=ek['tagih'], pend=pend, hpp=hpp, vol=vol, kirim=kirim, listing=listing, komisi=komisi, promosi=promosi,
                khusus=khusus, bpromo=bpromo, dpiut=dpiut, ppnp=ppnp, kena=kena, dso=dso, piut=piut, ck=ck, ckt0=s['ck'], bck=bck, bj=bj, ga=ga, gat=gat, bersama=bersama, imbal=imbal,
                bu=bu, lepas=lepas, ll=ll, pb=pb, pp=pp, lain=lain, ebit=ebit, preg=preg, prou=prou, ptot=ptot, bki=bki, brk=brk, bsw=bsw, pbg=pbg, keu=keu,
                lsp=lsp, lspy=s['lsp'], kory=s['kor'], pkp=pkp, pphy=pphy, pphy0=pphy0, pph=pph, pt=pt, pt0=s['pt'], bpt=bpt, lb=lb, ukur=ukur, oci=oci, dppn=dppn, ppnk=ppnk,
                beli_b=beli_b, ovt=ovt, dbl=dbl, capex=capex, dmed=dmed, ppnm=ppnm, setor=setor, ppn=ppn, ppn0=s['ppn'], p25=p25, p29=p29, uph=uph, uph0=s['pph'],
                ub=ub, ul=ul, akr=akr, pes=pes, imb=imb, imb0=s['imb'], prov=prov, prov0=s['prov'], blok=blok, pers=pers, sm=sm_, akt=akt, lkt=lkt, ump=ump, ug=ug, ubp=ubp, thr=thr,
                bon=bon, aol=aol, lol=lol, mka=mka, mkl=mkl, mka0=mka0, mkl0=mkl0, op=op, hasil=hasil, inv=inv, cair=cair, angs=angs, pokok=pokok,
                setor_modal=sm2, div=div, fin0=fin0, pre=pre, rv=rv, fin=fin, kas0=s['kas'], kas=kas, ki0=s['ki'], rk0=s['rk'], ki=ki, rk=rk, modal=modal, sl0=s['sl'], sl=sl, ao=ao,
                fh=fh, fk=fk, adp=adp, rou=rou, lsw=lsw, aset=aset, liab=liab, ek=ekt,
                smkm=sum(piut.values()) - sm_['dt'] - sm_['up'] - sm_['ubi'])
    s.update(kas=kas, ppn=ppn, pph=uph, pt=pt, imb=imb, prov=prov, ki=ki, rk=rk, modal=modal, sl=sl, oci=ao, ck=sum(ck.values()))
    mka0, mkl0 = mka, mkl

# ================================================================== pemeriksaan sendiri (semua harus nol)
def periksa():
    o = []
    for t in T:
        x = R[t]; em, ek = EM[t], EK[t]; j = JM[t]
        o += [(t, 'aset - liabilitas - ekuitas', x['aset'] - x['liab'] - x['ek']),
              (t, 'kas awal + arus kas bersih - kas akhir', x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']),
              (t, 'media: pool dasar - alokasi - menganggur', sum(em['pool'].values()) - sum(em['c'][c]['oa'] for c in CM) - em['idle']),
              (t, 'media: bagian bertarif - alokasi', sum(em['ger'].values()) - sum(em['c'][c]['og'] for c in CM)),
              (t, 'kreatif: pool dasar - alokasi - menganggur', sum(ek['pool'].values()) - sum(ek['p'][p]['oa'] for p in P) - ek['idle']),
              (t, 'kreatif: bagian bertarif - alokasi', sum(ek['ger'].values()) - sum(ek['p'][p]['og'] for p in P)),
              (t, 'SDM LANGSUNG - upah kanal - upah lini - tenaga menganggur', SD[t]['LANGSUNG']['tot'] - sum(em['c'][c]['upah'] for c in CM)
               - sum(ek['p'][p]['upah'] for p in P) - ek['bench']),
              (t, 'SDM TL + SP - pool 1 dan 2 kedua engine', SD[t]['TIDAK_LANGSUNG']['tot'] + SD[t]['STAF_PABRIK']['tot']
               - sum(em['pool'][g] for g in GM[:2]) - sum(ek['pool'][g] for g in GK[:2])),
              (t, 'penyusutan total - pool 3 kedua engine - JUAL - UMUM', x['ptot'] - em['pool'][GM[2]] - ek['pool'][GK[2]] - peny_tuj(t, 'JUAL') - peny_tuj(t, 'UMUM')),
              (t, 'jam orang semua lini - jam dibutuhkan semua peran', j['jot'] - j['bt']),
              (t, 'mutasi stok bahan (satuan)', INV[t]['su'] + INV[t]['beli'] - INV[t]['pakai'] - INV[t]['sak']),
              (t, 'mutasi stok bahan (Rp) lawan biaya bahan lini', INV[t]['sv'] + INV[t]['beli_rp'] - sum(DL[t][p]['bahan'] for p in P) - INV[t]['ev']),
              (t, 'saldo Rp bahan - stok akhir x harga rata-rata', INV[t]['ev'] - INV[t]['sak'] * INV[t]['avg'])]
        l = LS[t][L[0]]
        o += [(t, 'mutasi saldo PPN', x['ppn0'] + x['ppnk'] - x['ppnm'] - x['setor'] - x['ppn']),
              (t, 'mutasi utang PPh', x['uph0'] + x['pph'] - x['p25'] - x['p29'] - x['uph']),
              (t, 'mutasi liabilitas imbalan kerja', x['imb0'] + x['imbal'] - x['pes'] + x['ukur'] - x['imb']),
              (t, 'mutasi provisi', x['prov0'] + x['pb'] - x['pp'] - x['prov']),
              (t, 'mutasi pinjaman', x['ki0'] + x['rk0'] + x['cair'] - x['angs'] + x['rv'] - x['ki'] - x['rk']),
              (t, 'mutasi liabilitas sewa', l['li0'] + l['tambah'] + l['bunga'] - l['bayar'] - l['li']),
              (t, 'mutasi biaya dibayar di muka', PP[t]['awal'] + PP[t]['bayar'] - PP[t]['amort'] - PP[t]['akhir']),
              (t, 'mutasi utang THR dan bonus', sum(SD[t][k]['thr0'] + SD[t][k]['thr'] - SD[t][k]['thr_b'] - SD[t][k]['thr1'] + SD[t][k]['bon0'] + SD[t][k]['bon'] - SD[t][k]['bon_b'] - SD[t][k]['bon1'] for k in K))]
        for c in CM:
            m = MD[t][c]
            o += [(t, f'mutasi dana titipan {c}', m['dt0'] + m['dterima'] - m['setor'] - m['rk'] - m['kpot'] - m['dt']),
                  (t, f'mutasi piutang refund {c}', m['pr0'] + m['rb'] - m['rk'] - m['pr']),
                  (t, f'mutasi utang pemilik media {c}', m['up0'] + m['kb'] - m['setk'] - m['up']),
                  (t, f'mutasi blok unit {c}', m['su'] + m['beli'] - m['pakai'] - m['hangus'] - m['sak']),
                  (t, f'saldo Rp blok - stok akhir x harga rata-rata {c}', m['ev'] - m['sak'] * m['avg']),
                  (t, f'mutasi deposit {c}', m['dp0'] + m['dbayar'] - m['dpakai'] - m['dp'])]
        for c in CK:
            k_ = KT[t][c]
            o.append((t, f'neto = tagihan + kenaikan aset kontrak + diakui dari uang muka {c}', k_['neto'] - k_['tagihan'] - (k_['ak'] - k_['ak0']) - k_['diakui']))
            o.append((t, f'mutasi liabilitas kontrak {c}', k_['lk0'] + k_['um'] - k_['diakui'] - k_['lk']))
    return o

def rnd(x):
    x = F(x); return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())

if __name__ == '__main__':
    tidak = sorted({k[0] for k in _IS} - PAKAI_ID); print('id isian tidak dipakai:', tidak)
    print('saldo awal bukan nol yang tidak dipakai:', [k for k, v in _SA.items() if v and k not in SA_PAKAI])
    for t in T:
        x = R[t]; print('==', t)
        for k_ in ('pend', 'hpp', 'bj', 'bck', 'bu', 'lain', 'ebit', 'keu', 'lsp', 'pphy', 'pph', 'lb', 'beli_b', 'ovt', 'dmed', 'dbl', 'ppnk', 'ppnm', 'ppn', 'uph', 'op', 'inv', 'fin0', 'pre', 'rv', 'kas', 'aset', 'liab', 'ek', 'internal', 'komisi'):
            print(f"  {k_:9s}{float(x[k_]):24,.2f}")
        print('  media hpp', float(EM[t]['hpp']), 'idle', float(EM[t]['idle']), 'fs', float(EM[t]['fs']), 'ut', float(EM[t]['ut']), 'jt', float(EM[t]['jt']), 'sdm', float(EM[t]['sdm']))
        print('  kreatif hpp', float(EK[t]['hpp']), 'idle', float(EK[t]['idle']), 'bench', float(EK[t]['bench']), 'fs', float(EK[t]['fs']), 'upen', float(JM[t]['upen']), JM[t]['pen'], 'serap', float(JM[t]['serap']))
        print('  UH', float(UH[t]['media']), float(UH[t]['krea']), 'avg', float(INV[t]['avg']), 'min setor mentah', float(min(MD[t][c]['setor_mentah'] for c in CM)))
    print('PV sewa', float(LS[T[0]][L[0]]['pv']), 'nilai buku pembuka', float(O['fa']), 'aset pembuka', float(O['aset']))
    pr = periksa(); print('periksa', len(pr), 'tidak nol:', [(a, b_, float(v)) for a, b_, v in pr if v])
