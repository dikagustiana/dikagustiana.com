# Hitung tangan KUNCI OPS-52, langsung dari KEBIJAKAN.md OPS-52 dan masukan/ apa adanya.
# Tidak membaca registry/mesin. Presisi penuh (Fraction); pembulatan hanya saat menulis.
# Pola lapis umum mengikuti skenario_ops54/hitung.py, dibaca ulang butir per butir; bagian B-E ditulis baru.
import csv
from fractions import Fraction as F

OUT = '/home/claude/backtest/OPS-52'
MAS = OUT + '/masukan'
def rd(f): return list(csv.DictReader(open(f, encoding='utf-8')))

# ------------------------------------------------------------------ baca masukan
PER = rd(MAS + '/periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ANG = {}
for r in rd(MAS + '/anggota.csv'): ANG.setdefault(r['dimensi'], []).append(r['anggota'])
P, C, RR, S, M, G, K, DEPT, A, SEWA_L, FAS = (ANG[d] for d in 'pcrsmgkdalf')
TETAP, GANTI = RR
BH = M[0]
G1, G2, G3, G4, G5, G6, G7, G8, G9, G10 = G
KI, RK = FAS
SEWA = SEWA_L[0]
IS = {}
for r in rd(MAS + '/isian.csv'):
    for t in (T if r['periode'] == '*' else [r['periode']]):
        kk = (r['id'], r['indeks'], t)
        assert kk not in IS, kk
        IS[kk] = r['nilai']
IDS_ISIAN = {k_[0] for k_ in IS}
DIPAKAI = set()
def ix(**kw): return '|'.join(f'{k_}={v}' for k_, v in kw.items())
def V(id_, t, **kw):          # angka; kosong = nol (K-04)
    DIPAKAI.add(id_)
    s = IS.get((id_, ix(**kw), t), '')
    return F(s) if s != '' else F(0)
def ADA(id_, t, **kw):
    DIPAKAI.add(id_)
    return IS.get((id_, ix(**kw), t), '') != ''
def X(id_, **kw):             # teks (sama di semua bulan)
    DIPAKAI.add(id_)
    return IS.get((id_, ix(**kw), T[0]), '') or None
SA = {(r['id'], r['indeks']): F(r['nilai']) for r in rd(MAS + '/saldo_awal.csv')}
def O(id_, **kw): return SA.get((id_, ix(**kw)), F(0))
TB0 = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}

# ------------------------------------------------------------------ util
def fmt(x, d=2):
    x = F(x); n = 10 ** d
    v = abs(x) * n
    q_ = (v + F(1, 2)).__floor__()
    a_, b_ = divmod(q_, n)
    s = f'{a_:,}'.replace(',', '.') + (',' + str(b_).zfill(d) if d else '')
    return ('-' if x < 0 and q_ else '') + s
def rnd(x):
    x = F(x)
    return (x + F(1, 2)).__floor__() if x >= 0 else -((-x + F(1, 2)).__floor__())
def mi(ym):
    y, m = ym.split('-')[:2]; return int(y) * 12 + int(m) - 1
def nxt(i): return min(i + 1, len(T) - 1)      # K-03
ZERO = F(0)
HK = {t: DAYS[t] - V('L1.1.HARI_LIBUR', t) for t in T}       # K-05
for t in T: assert IS[('L1.1.STATUS', '', t)] == 'BP'
DIPAKAI.add('L1.1.STATUS')

# ------------------------------------------------------------------ K-07 indeks, K-08 skenario
IINF, IUPAH, IT = {}, {}, {}
a, b = F(1), F(1); e = {c: F(1) for c in C}
for t in T:
    a *= 1 + V('L1.1.INFLASI', t); b *= 1 + V('L1.1.NAIK_UPAH', t)
    IINF[t], IUPAH[t] = a, b
    for c in C: e[c] *= 1 + V('L3.OPS52.ESKALASI_TARIF', t, c=c)
    IT[t] = dict(e)                                           # K-13
SK = {t: {n: 1 + V('L1.17.SKEN_' + n, t) for n in ('VOL', 'HARGA', 'BAHAN', 'ENERGI', 'UPAH')} for t in T}

# ------------------------------------------------------------------ K-12..K-16 orang-bulan, tarif, pendapatan
OB, REV, VP = {}, {}, {}
for t in T:
    OB[t], REV[t], VP[t] = {}, {}, {}
    for p in P:
        for c in C:
            pos = V('L3.OPS52.POS_KONTRAK', t, p=p, c=c); kos = V('L3.OPS52.POSISI_KOSONG_HARI', t, p=p, c=c)
            fill = 1 - kos / (pos * DAYS[t]) if pos else F(1)
            ob = pos * fill
            vols = (ob - V('L2.E8.TOLAK_UNIT', t, p=p, c=c)) * SK[t]['VOL']
            vtt = V('L2.E8.VOL_TAK_TAGIH', t, p=p, c=c)
            by = V('L3.OPS52.BIAYA_ORANG', t, p=p, c=c); mk = V('L3.OPS52.MARKUP_FEE', t, p=p, c=c)
            tarif = by * (1 + mk) * IT[t][c]
            kot = vols * tarif * SK[t]['HARGA']
            disk = kot * V('L2.E8.DISKON_PCT', t, p=p, c=c)
            spct = V('L3.OPS52.POTONGAN_SLA_PCT', t, p=p, c=c)
            sla = (kot - disk) * spct
            OB[t][p, c] = dict(pos=pos, kos=kos, fill=fill, ob=ob, vols=vols, vtt=vtt)
            REV[t][p, c] = dict(by=by, mk=mk, tarif=tarif, kot=kot, disk=disk, spct=spct, sla=sla, neto=kot - disk - sla)
        tag = sum(OB[t][p, c]['vols'] for c in C); tt = sum(OB[t][p, c]['vtt'] for c in C)
        VP[t][p] = dict(tag=tag, tt=tt, kerja=tag + tt)
NETO_C = {t: {c: sum(REV[t][p, c]['neto'] for p in P) for c in C} for t in T}
VOL_C = {t: {c: sum(OB[t][p, c]['vols'] for p in P) for c in C} for t in T}

# ------------------------------------------------------------------ K-20 jam per orang-bulan, K-22 jam alat
JU, ALP = {}, {}
for t in T:
    JU[t], ALP[t] = {}, {}
    for p in P:
        js, sb_, pg = V('L3.OPS52.JAM_PER_SHIFT', t, p=p), V('L3.OPS52.SHIFT_PER_BULAN', t, p=p), V('L3.OPS52.PORSI_PENGGANTI', t, p=p)
        j_ = js * sb_
        tamb = 1 + V('L2.E8.ULANG_PCT', t, p=p) + V('L2.E8.QC_PCT', t, p=p) + V('L2.E8.TUNGGU_PCT', t, p=p)
        assert tamb == 1
        JU[t][p] = {'js': js, 'sb': sb_, 'pg': pg, 'jam': j_, TETAP: j_ * (1 - pg), GANTI: j_ * pg}
        ALP[t][p] = sum(V('L3.OPS52.JAM_ALAT_PENEMPATAN', t, p=p, s=s) for s in S)

# ------------------------------------------------------------------ K-21 butir 1, K-10, sisa K-21, K-22
HC = {t: {k: V('L1.9.HC_DASAR', t, k=k) + V('L1.9.HC_KHUSUS', t, k=k) for k in K} for t in T}
TN, JM = {}, {}
for t in T:
    TN[t] = {}
    for r in RR:
        tag = sum(VP[t][p]['tag'] * JU[t][p][r] for p in P); tt = sum(VP[t][p]['tt'] * JU[t][p][r] for p in P)
        butuh = tag + tt
        hadir = HK[t] - V('L2.E8.HARI_ABSEN', t, r=r); jh = V('L2.E8.JAM_SHIFT', t, r=r)
        orang = HC[t]['LANGSUNG'] * V('L2.E8.PORSI_PERAN', t, r=r)
        gz = butuh / (jh * hadir) if r == GANTI else ZERO
        reg = (orang + gz) * jh * hadir
        lem = V('L3.OPS52.JAM_LEMBUR_DIBAYAR', t, r=r)
        TN[t][r] = dict(tag=tag, tt=tt, butuh=butuh, hadir=hadir, jh=jh, orang=orang, gz=gz, reg=reg, lem=lem, kap=reg + lem,
                        jam_harian=gz * jh * hadir, util=butuh / reg)
    upen = max(TN[t][r]['util'] for r in RR)
    butuh_tot = sum(TN[t][r]['butuh'] for r in RR); kap_tot = sum(TN[t][r]['kap'] for r in RR)
    jo = {p: VP[t][p]['kerja'] * JU[t][p]['jam'] for p in P}; ja = {p: VP[t][p]['kerja'] * ALP[t][p] for p in P}
    JM[t] = dict(upen=upen, butuh_tot=butuh_tot, kap_tot=kap_tot, serap=min(F(1), butuh_tot / kap_tot), jo=jo, ja=ja,
                 jo_tot=sum(jo.values()), ja_tot=sum(ja.values()))

# ------------------------------------------------------------------ K-23..K-25 seragam, K-27 rekrutmen
SG, INV = {}, {}
for t in T:
    SG[t] = {}
    for p in P:
        kel, tam = V('L3.OPS52.KELUAR_ORANG', t, p=p), V('L3.OPS52.PENAMBAHAN_ORANG', t, p=p)
        dit = kel + tam; st_ = V('L3.OPS52.SET_SERAGAM_ORANG', t, p=p)
        kerja = VP[t][p]['kerja']
        unit = dit * st_ / kerja if kerja else ZERO
        pakai = kerja * unit * (1 + V('L2.E8.SELISIH_PAKAI', t, m=BH))
        kd, bk = V('L3.OPS52.KANDIDAT_DIPROSES', t, p=p), V('L3.OPS52.BIAYA_PER_KANDIDAT', t, p=p)
        rek = kd * bk if dit else ZERO
        SG[t][p] = dict(kel=kel, tam=tam, dit=dit, set=st_, unit=unit, pakai=pakai, kd=kd, bk=bk, rek=rek)
PAK = {t: sum(SG[t][p]['pakai'] for p in P) for t in T}
su, sv = O('L2.E8.STOK_UNIT', m=BH), O('L2.E8.SALDO_BAHAN', m=BH)
for i, t in enumerate(T):
    harga = V('L2.E8.HARGA_LOKAL', t, m=BH) * SK[t]['BAHAN']
    dio = V('L2.E8.DIO_BAHAN', t, m=BH)
    pn = PAK[T[nxt(i)]]
    target = pn * dio / DAYS[t]
    beli = max(ZERO, PAK[t] + target - su)
    beli_rp = beli * harga
    avg = (sv + beli_rp) / (su + beli)
    nil = PAK[t] * avg
    INV[t] = dict(su=su, sv=sv, harga=harga, dio=dio, pakai=PAK[t], pn=pn, target=target, beli=beli, beli_rp=beli_rp, avg=avg,
                  nil=nil, akhir=su + beli - PAK[t], ev=sv + beli_rp - nil)
    su, sv = INV[t]['akhir'], INV[t]['ev']
    for p in P: SG[t][p]['biaya'] = SG[t][p]['pakai'] * avg

# ------------------------------------------------------------------ K-19 aset kontrak, uang muka, dasar tagihan
KT = {}
ak0 = {c: O('L2.E8.ASET_BELUM_TAGIH', c=c) for c in C}; lk0 = {c: O('L2.E8.PDPT_MUKA', c=c) for c in C}
for t in T:
    KT[t] = {}
    for c in C:
        neto = NETO_C[t][c]; h = V('L2.E8.HARI_BELUM_TAGIH', t, c=c)
        ak = neto * h / DAYS[t]; um = V('L2.E8.UM_KONTRAK_TERIMA', t, c=c)
        diakui = min(lk0[c] + um, neto); lk = lk0[c] + um - diakui
        KT[t][c] = dict(neto=neto, h=h, ak0=ak0[c], ak=ak, um=um, lk0=lk0[c], diakui=diakui, lk=lk,
                        tagihan=neto - (ak - ak0[c]) - diakui)
        ak0[c], lk0[c] = ak, lk

# ------------------------------------------------------------------ I. aset tetap (K-60..K-63)
FA = {t: {} for t in T}
TUJ = {a_: X('L1.11.TUJUAN', a=a_) for a_ in A}
for a_ in A:
    umur, sisa = V('L1.11.UMUR', T[0], a=a_), V('L1.11.NILAI_SISA', T[0], a=a_)
    tgl, siap, lepas = X('L1.11.TGL', a=a_), X('L1.11.BULAN_SIAP', a=a_), X('L1.11.BULAN_LEPAS', a=a_)
    h, ak, adp = O('L1.11.HARGA', a=a_), O('L1.11.AKUM', a=a_), O('L1.11.ADP', a=a_)
    assert h == V('L1.11.HARGA_AWAL', T[0], a=a_) and ak == V('L1.11.AKUM_AWAL', T[0], a=a_)
    mulai = tgl or siap
    for t in T:
        d = dict(h0=h, ak0=ak, capex=V('L1.11.CAPEX', t, a=a_), pindah=ZERO, peny=ZERO, lepas=False, hasil=V('L1.11.HASIL_JUAL', t, a=a_),
                 laba=ZERO, sisa=sisa, umur=umur)
        adp += d['capex']
        if siap == t: d['pindah'] = adp; h += adp; adp = ZERO
        if lepas == t:
            d['lepas'] = True; d['laba'] = d['hasil'] - (h - ak); h = ak = ZERO
        elif h and mi(mulai) <= mi(t) < mi(mulai) + umur:
            d['peny'] = (h - sisa) / umur; ak += d['peny']
        d.update(h=h, ak=ak, adp=adp); FA[t][a_] = d
# ------------------------------------------------------------------ J. sewa (K-64), dibayar di muka (K-65)
SW_TUJ, SW_MUL = X('L1.12.TUJUAN_SEWA', l=SEWA), X('L1.12.MULAI_SEWA', l=SEWA)
SW_MASA = int(V('L1.12.MASA_SEWA', T[0], l=SEWA)); rs = V('L1.12.DISKONTO', T[0], l=SEWA) / 12
SW_BYR = V('L1.12.BAYAR_SEWA', SW_MUL, l=SEWA)
PV = sum(SW_BYR / (1 + rs) ** n for n in range(SW_MASA))      # anuitas di muka, dijumlah satu per satu
LS = {}; li, ro = O('L1.12.LIAB_SEWA', l=SEWA), O('L1.12.ROU', l=SEWA)
for t in T:
    d = dict(li0=li, tambah=ZERO, bunga=li * rs, bayar=V('L1.12.BAYAR_SEWA', t, l=SEWA), peny=ZERO)
    if t == SW_MUL: d['tambah'] = PV
    if mi(SW_MUL) <= mi(t) < mi(SW_MUL) + SW_MASA: d['peny'] = PV / SW_MASA
    li += d['tambah'] + d['bunga'] - d['bayar']; ro += d['tambah'] - d['peny']
    d.update(li=li, ro=ro, pokok=d['bayar'] - d['bunga']); LS[t] = d
PP = {}; pre0 = O('L1.12.PREPAID_SALDO'); pre, sisa0 = pre0, pre0
for i, t in enumerate(T):
    mm, sm = V('L1.12.MASA_MANFAAT', t), V('L1.12.SISA_MASA_AWAL', t)
    am0 = min(pre0 / (sm or mm), sisa0)
    am1 = sum(V('L1.12.PREPAID_BAYAR', u) / mm for u in T[:i + 1] if mi(t) < mi(u) + mm)
    byr = V('L1.12.PREPAID_BAYAR', t)
    PP[t] = dict(awal=pre, bayar=byr, am0=am0, am1=am1, amort=am0 + am1, akhir=pre + byr - am0 - am1)
    sisa0 -= am0; pre = PP[t]['akhir']
def peny_tuj(t, u): return sum(FA[t][a_]['peny'] for a_ in A if TUJ[a_] == u) + (LS[t]['peny'] if SW_TUJ == u else 0)

# ------------------------------------------------------------------ H. SDM (K-50..K-58)
SD = {t: {} for t in T}
thr_s = {k: O('L1.9.UTANG_THR', k=k) for k in K}; bon_s = {k: O('L1.9.UTANG_BONUS', k=k) for k in K}
def batas(x, id_, t): return min(x, V(id_, t)) if ADA(id_, t) else x
for t in T:
    bln = int(t[-2:])
    for k in K:
        n = HC[t][k]
        dasar = (V('L1.9.GAJI_POKOK', t, k=k) + V('L1.9.TUNJANGAN', t, k=k)) * IUPAH[t] * SK[t]['UPAH']
        lem = V('L1.9.LEMBUR_PCT', t, k=k)
        gaji = n * dasar * (1 + lem)
        jam = sum(TN[t][r]['jam_harian'] for r in RR) if k == 'LANGSUNG' else ZERO
        har = jam * V('L1.9.TARIF_JAM_HARIAN', t) * IUPAH[t] * SK[t]['UPAH']
        thr = n * dasar * V('L1.9.FAKTOR_THR', t, k=k) / 12; bon = n * dasar * V('L1.9.FAKTOR_BONUS', t, k=k) / 12
        bp = {q_: n * batas(dasar, 'L1.9.BATAS_' + q_, t) * V('L1.9.TARIF_' + q_, t) for q_ in ('KES', 'JHT', 'JKK', 'JKM', 'JP')}
        t0, b0 = thr_s[k], bon_s[k]
        tb_ = t0 + thr if V('L1.9.BULAN_THR', t) == bln else ZERO
        bb_ = b0 + bon if V('L1.9.BULAN_BONUS', t) == bln else ZERO
        thr_s[k] = t0 + thr - tb_; bon_s[k] = b0 + bon - bb_
        bpjs = sum(bp.values())
        SD[t][k] = dict(n=n, dasar=dasar, lem=lem, gaji=gaji, jam=jam, har=har, thr=thr, bon=bon, bp=bp, bpjs=bpjs,
                        tot=gaji + har + thr + bon + bpjs, thr0=t0, thr_byr=tb_, thr1=thr_s[k], bon0=b0, bon_byr=bb_, bon1=bon_s[k],
                        ug=(gaji + har) * V('L1.9.HARI_BAYAR_GAJI', t) / DAYS[t], ub=bpjs * V('L1.9.HARI_BAYAR_BPJS', t) / DAYS[t])

# ------------------------------------------------------------------ D. aset pengembangan (K-28)
DV = {}; s0 = O('L2.E8.SALDO_PENGEMBANGAN')
for i, t in enumerate(T):
    pk, pb = V('L2.E8.PORSI_KAPITAL', t), V('L2.E8.PORSI_BERSAMA', t)
    ds = SD[t]['TIDAK_LANGSUNG']['tot'] + SD[t]['STAF_PABRIK']['tot']
    DV[t] = dict(pk=pk, pb=pb, ds=ds, kap=ds * pb * pk, s0=s0)
    masa = V('L2.E8.MASA_AMORT_PENGEMBANGAN', t)
    DV[t]['masa'] = masa
    # saldo pembuka hanya dicicil bila sisa masanya diisi (kosong di masukan ini)
    sm = V('L2.E8.SISA_MASA_PENGEMBANGAN', T[0]); awal = O('L2.E8.SALDO_PENGEMBANGAN')
    DV[t]['amort0'] = min(awal / sm, max(ZERO, awal - i * awal / sm)) if sm else ZERO
    DV[t]['amort'] = sum(DV[u]['kap'] / masa for u in T[:i + 1] if mi(t) < mi(u) + masa) + DV[t]['amort0']
    s0 = s0 + DV[t]['kap'] - DV[t]['amort']; DV[t]['s1'] = s0

# ------------------------------------------------------------------ E. pool, alokasi, upah, beban pokok (K-29..K-37)
PID = {G4: 'PEML_ALAT', G5: 'KENDARAAN', G6: 'LISENSI', G7: 'UTIL_OPS', G8: 'ASURANSI_OPS', G9: 'PELATIHAN', G10: 'PEML_FASILITAS'}
BAS = {G1: 'orang', G2: 'orang', G3: 'alat', G4: 'alat', G5: 'orang', G6: 'unit', G7: 'alat', G8: 'orang', G9: 'orang', G10: 'luas'}
CO = {}
for t in T:
    j = JM[t]; I = IINF[t]; pb = DV[t]['pb']
    bs = {'orang': j['jo'], 'alat': j['ja'], 'unit': {p: VP[t][p]['kerja'] for p in P}, 'luas': {p: V('L2.E8.LUAS_JASA', t, p=p) for p in P}}
    sb = {k_: sum(v.values()) for k_, v in bs.items()}
    por = {k_: {p: bs[k_][p] / sb[k_] for p in P} for k_ in bs}
    en = lambda g: SK[t]['ENERGI'] if g == G7 else 1
    pool = {G1: SD[t]['TIDAK_LANGSUNG']['tot'] * pb * (1 - DV[t]['pk']), G2: SD[t]['STAF_PABRIK']['tot'] * pb * (1 - DV[t]['pk']),
            G3: peny_tuj(t, 'PABRIK') * pb}
    for g in G[3:]: pool[g] = V(f'L2.E8.POOL_{PID[g]}_DASAR', t) * I * en(g)
    trf = {g: V(f'L2.E8.POOL_{PID[g]}_TARIF', t) for g in (G4, G5, G7)}
    gerak = {g: trf[g] * sb[BAS[g]] * I * en(g) for g in trf}
    fs = min(F(1), j['upen'] / V('L2.E8.KAP_NORMAL', t))
    var = {g: pool[g] * V('L2.E8.POOL_VAR_PCT', t, g=g) for g in G}
    tet = {g: pool[g] - var[g] for g in G}
    idle = sum(tet[g] * (1 - fs) for g in G)
    sl_ = SD[t]['LANGSUNG']['tot'] * pb
    d = dict(pool=pool, trf=trf, gerak=gerak, fs=fs, var=var, tet=tet, idle=idle, sb=sb, por=por, sdm=sl_, bench=sl_ * (1 - j['serap']), L={})
    for p in P:
        alok = {g: (var[g] + tet[g] * fs) * por[BAS[g]][p] for g in G}
        og = sum(gerak[g] * por[BAS[g]][p] for g in gerak)
        ovh = sum(alok.values()) + og
        up = sl_ * j['serap'] * por['orang'][p]
        d['L'][p] = dict(alok=alok, og=og, ovh=ovh, upah=up, hpp=SG[t][p]['biaya'] + up + SG[t][p]['rek'] + ovh)
    CO[t] = d

# ------------------------------------------------------------------ neraca pembuka
def tot(id_): return sum(v for (i_, _), v in SA.items() if i_ == id_)
OPN = dict(
    mka=tot('L1.14.PIUTANG') - tot('L1.14.CKPN_SALDO') + tot('L2.E8.SALDO_BAHAN') + tot('L2.E8.ASET_BELUM_TAGIH') + tot('L2.E8.UM_DINAS')
        + tot('L1.14.UM_PEMASOK') + tot('L1.12.PREPAID_SALDO'),
    mkl=tot('L1.14.UTANG_BAHAN') + tot('L1.14.UTANG_LAIN') + tot('L1.12.AKRUAL') + tot('L1.9.UTANG_THR') + tot('L1.9.UTANG_GAJI')
        + tot('L1.9.UTANG_BPJS') + tot('L1.9.UTANG_BONUS') + tot('L1.9.LIAB_IMBALAN') + tot('L1.13.UTANG_PPH') + tot('L1.13.SALDO_PPN')
        + tot('L1.12.PROVISI') + tot('L2.E8.PDPT_MUKA'),
    fa=tot('L1.11.HARGA') - tot('L1.11.AKUM') + tot('L1.11.ADP'))
OPN['aset'] = tot('L1.15.KAS') + OPN['mka'] + OPN['fa'] + tot('L1.12.ROU') + tot('L2.E8.SALDO_PENGEMBANGAN') + tot('L1.13.PAJAK_TANGGUHAN_SALDO')
OPN['liab'] = OPN['mkl'] + tot('L1.12.PINJAMAN') + tot('L1.12.LIAB_SEWA')
OPN['ek'] = tot('L1.13.MODAL') + tot('L1.13.SALDO_LABA') + tot('L1.13.AKUM_OCI')

# ------------------------------------------------------------------ laporan
GA_ID = ['SEWA_KANTOR', 'UTIL_KANTOR', 'KOMUNIKASI', 'ATK', 'PERJALANAN', 'PROFESIONAL', 'IZIN', 'ASURANSI', 'TI', 'PEML_KANTOR',
         'REPRESENTASI', 'SUMBANGAN', 'BANK', 'LAIN_UMUM']
R = {}
s = dict(kas=tot('L1.15.KAS'), piut=tot('L1.14.PIUTANG'), ck=tot('L1.14.CKPN_SALDO'), ub=tot('L1.14.UTANG_BAHAN'), ul=tot('L1.14.UTANG_LAIN'),
         akr=tot('L1.12.AKRUAL'), imb=tot('L1.9.LIAB_IMBALAN'), prov=tot('L1.12.PROVISI'), ppn=tot('L1.13.SALDO_PPN'), pph=tot('L1.13.UTANG_PPH'),
         pt=tot('L1.13.PAJAK_TANGGUHAN_SALDO'), ki=O('L1.12.PINJAMAN', f=KI), rk=O('L1.12.PINJAMAN', f=RK), modal=tot('L1.13.MODAL'),
         sl=tot('L1.13.SALDO_LABA'), oci=tot('L1.13.AKUM_OCI'), ump=tot('L1.14.UM_PEMASOK'), ug=tot('L1.9.UTANG_GAJI'), ubp=tot('L1.9.UTANG_BPJS'),
         mka=OPN['mka'], mkl=OPN['mkl'], ak=tot('L2.E8.ASET_BELUM_TAGIH'), lk=tot('L2.E8.PDPT_MUKA'), lsp_y=ZERO, kor_y=ZERO, pph_y=ZERO)
for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]; x = {}; R[t] = x; co = CO[t]; kt = KT[t]
    x['awal'] = dict(s)
    x['kot'] = sum(r['kot'] for r in REV[t].values()); x['disk'] = sum(r['disk'] for r in REV[t].values()); x['sla'] = sum(r['sla'] for r in REV[t].values())
    x['pend'] = sum(NETO_C[t].values())
    x['hpp_l'] = sum(co['L'][p]['hpp'] for p in P)
    x['hpp'] = x['hpp_l'] + co['idle'] + co['bench'] + DV[t]['amort']
    # F. beban penjualan
    x['kirim'] = sum(VOL_C[t][c] * V('L1.8.KIRIM_UNIT', t, c=c) for c in C)
    x['komisi'] = sum(NETO_C[t][c] * V('L1.8.KOMISI_PCT', t, c=c) for c in C)
    x['promosi'] = V('L1.8.PROMOSI_DASAR', t) * I
    x['listing'] = sum(V('L1.8.LISTING', t, c=c) for c in C)
    x['khusus'] = sum(V('L2.E8.BEBAN_JUAL_LAIN', t, c=c) for c in C)
    tp = V('L1.13.TARIF_PPN', t); pkp = {c: V('L1.13.PORSI_KENA_PPN', t, c=c) for c in C}
    x['dso'] = {c: V('L1.14.DSO', t, c=c) for c in C}
    x['piut_c'] = {c: kt[c]['tagihan'] * (1 + pkp[c] * tp) * x['dso'][c] / D for c in C}
    x['ck_c'] = {c: x['piut_c'][c] * V('L1.14.CKPN_PCT', t, c=c) for c in C}
    x['piut'], x['ck'] = sum(x['piut_c'].values()), sum(x['ck_c'].values())
    x['bck'] = x['ck'] - s['ck']
    x['py_j'], x['py_u'], x['py_p'] = peny_tuj(t, 'JUAL'), peny_tuj(t, 'UMUM'), peny_tuj(t, 'PABRIK')
    x['bj'] = x['kirim'] + x['komisi'] + x['promosi'] + x['listing'] + SD[t]['JUAL']['tot'] + x['py_j'] + x['bck'] + x['khusus']
    # G. beban umum
    x['ga'] = {g: sum(V(f'L1.10.{g}_DASAR', t, d=d_) for d_ in DEPT) * I for g in GA_ID}
    x['gat'] = sum(x['ga'].values())
    x['imbal'] = V('L1.9.IMBALAN_KERJA', t)
    x['bersama'] = V('L1.18.BIAYA_BERSAMA', t) * V('L1.18.PORSI_ENTITAS', t)
    x['bu'] = x['gat'] + SD[t]['UMUM']['tot'] + x['py_u'] + x['imbal'] + PP[t]['amort'] + x['bersama']
    # K-100
    x['laba_lepas'] = sum(FA[t][a_]['laba'] for a_ in A)
    x['pb'], x['pp'] = V('L1.12.PROVISI_BEBAN', t), V('L1.12.PROVISI_PAKAI', t)
    x['ll'] = V('L1.15.LAIN_LAIN', t)
    x['lain'] = x['laba_lepas'] + x['ll'] - x['pb']
    x['ebit'] = x['pend'] - x['hpp'] - x['bj'] - x['bu'] + x['lain']
    x['py_reg'] = sum(FA[t][a_]['peny'] for a_ in A)
    x['py'] = x['py_reg'] + LS[t]['peny'] + DV[t]['amort']
    x['ebitda'] = x['ebit'] + x['py']
    x['b_ki'] = s['ki'] * V('L1.12.BUNGA_PCT', t, f=KI) / 12; x['b_rk'] = s['rk'] * V('L1.12.BUNGA_PCT', t, f=RK) / 12
    x['pbg'] = V('L1.15.PDPT_BUNGA', t)
    x['keu'] = x['b_ki'] + x['b_rk'] + LS[t]['bunga'] - x['pbg']
    x['lsp'] = x['ebit'] - x['keu']
    # L. pajak
    x['lsp_y'] = s['lsp_y'] + x['lsp']; x['kor_y'] = s['kor_y'] + V('L1.13.KOREKSI', t)
    x['pkp'] = x['lsp_y'] + x['kor_y'] - V('L1.13.RUGI_FISKAL_AWAL', t)
    x['pph_y'] = max(ZERO, x['pkp']) * V('L1.13.TARIF_PPH', t)
    x['pph_b'] = x['pph_y'] - s['pph_y']
    x['pt'] = V('L1.13.PAJAK_TANGGUHAN_SALDO', t); x['b_pt'] = s['pt'] - x['pt']
    x['lb'] = x['lsp'] - x['pph_b'] - x['b_pt']
    x['ukur'] = V('L1.9.UKUR_ULANG', t); x['oci_b'] = -x['ukur']
    x['ppn_um'] = sum(kt[c]['um'] * pkp[c] for c in C) * tp                    # K-80 revisi 10: terutang saat diterima
    x['ppn_k'] = sum(kt[c]['tagihan'] * pkp[c] for c in C) * tp + x['ppn_um']
    pm = V('L1.13.PORSI_PPN_MASUKAN', t)
    x['beli'] = INV[t]['beli_rp']
    x['pool_t'] = sum(co['pool'][g] for g in G[3:]) + sum(co['gerak'].values())
    x['rek'] = sum(SG[t][p]['rek'] for p in P)
    x['ovt'] = x['pool_t'] + x['rek']
    x['dbl'] = x['gat'] + x['ovt'] + x['kirim'] + x['promosi'] + x['listing'] + x['khusus']
    x['capex'] = sum(FA[t][a_]['capex'] for a_ in A)
    x['ppn_m'] = (x['beli'] + x['dbl'] + x['capex']) * tp * pm
    x['setor'] = max(ZERO, s['ppn'])
    x['ppn'] = s['ppn'] + x['ppn_k'] - x['ppn_m'] - x['setor']
    x['p25'], x['p29'] = V('L1.13.PPH25', t), V('L1.13.BAYAR_PPH29', t)
    x['pph'] = s['pph'] + x['pph_b'] - x['p25'] - x['p29']
    # M. modal kerja
    f_ = 1 + tp * pm; x['f'] = f_
    x['ub'] = x['beli'] * f_ * V('L1.14.DPO_BAHAN', t) / D
    x['ul'] = x['dbl'] * f_ * V('L1.14.DPO_LAIN', t) / D
    x['akr'] = (x['gat'] + x['ovt']) * V('L1.12.HARI_AKRUAL', t) / D
    x['pes'] = V('L1.9.BAYAR_PESANGON', t)
    x['imb'] = s['imb'] + x['imbal'] - x['pes'] + x['ukur']
    x['prov'] = s['prov'] + x['pb'] - x['pp']
    x['ump'] = V('L1.14.UM_PEMASOK', t)
    x['pers'] = INV[t]['ev']; x['ak'] = sum(kt[c]['ak'] for c in C); x['lk'] = sum(kt[c]['lk'] for c in C)
    for n_, kk in (('thr', 'thr1'), ('bon', 'bon1'), ('ug', 'ug'), ('ubp', 'ub')): x[n_] = sum(SD[t][k][kk] for k in K)
    x['pre'] = PP[t]['akhir']
    x['mka'] = x['piut'] - x['ck'] + x['pers'] + x['ak'] + x['ump'] + x['pre']
    x['mkl'] = (x['ub'] + x['ul'] + x['akr'] + x['thr'] + x['ug'] + x['ubp'] + x['bon'] + x['imb'] + x['pph'] + x['ppn'] + x['prov']
                + x['lk'])
    # N. arus kas (K-103), K-71
    x['op'] = x['lb'] + x['py'] + x['b_pt'] - x['laba_lepas'] - (x['mka'] - s['mka']) + (x['mkl'] - s['mkl']) - x['ukur']
    x['hasil'] = sum(FA[t][a_]['hasil'] for a_ in A)
    x['inv'] = x['hasil'] - x['capex'] - DV[t]['kap']
    x['cair'] = V('L1.12.CAIR', t, f=KI); x['angs'] = V('L1.12.ANGSURAN', t, f=KI)
    x['modal_b'], x['div'] = V('L1.13.SETOR_MODAL', t), V('L1.13.DIVIDEN', t)
    x['fin0'] = x['cair'] - x['angs'] - LS[t]['pokok'] + x['modal_b'] - x['div']
    x['kpre'] = s['kas'] + x['op'] + x['inv'] + x['fin0']
    x['kmin'], x['plaf'] = V('L1.12.KAS_MIN', t), V('L1.12.PLAFON', t, f=RK)
    x['rv'] = min(x['kmin'] - x['kpre'], x['plaf'] - s['rk']) if x['kpre'] < x['kmin'] else -min(x['kpre'] - x['kmin'], s['rk'])
    x['fin'] = x['fin0'] + x['rv']; x['net'] = x['op'] + x['inv'] + x['fin']; x['kas'] = s['kas'] + x['net']
    x['ki'] = s['ki'] + x['cair'] - x['angs']; x['rk'] = s['rk'] + x['rv']
    x['modal'] = s['modal'] + x['modal_b']; x['sl'] = s['sl'] + x['lb'] - x['div']; x['oci'] = s['oci'] + x['oci_b']
    x['fah'], x['faa'], x['adp'] = (sum(FA[t][a_][q_] for a_ in A) for q_ in ('h', 'ak', 'adp'))
    x['aset'] = x['kas'] + x['mka'] + x['fah'] - x['faa'] + x['adp'] + LS[t]['ro'] + DV[t]['s1'] + x['pt']
    x['liab'] = x['mkl'] + x['ki'] + x['rk'] + LS[t]['li']
    x['ek'] = x['modal'] + x['sl'] + x['oci']
    # uji kas metode langsung (hitungan kedua, tanpa lewat laba)
    thr_b = sum(SD[t][k]['thr_byr'] + SD[t][k]['bon_byr'] for k in K)
    beban_gaji = sum(SD[t][k]['gaji'] + SD[t][k]['har'] + SD[t][k]['bpjs'] for k in K)
    x['sdm_kas'] = beban_gaji + thr_b - (x['ug'] - s['ug']) - (x['ubp'] - s['ubp'])
    x['masuk'] = (sum(kt[c]['tagihan'] * (1 + pkp[c] * tp) for c in C) + sum(kt[c]['um'] for c in C) + x['ppn_um'] - (x['piut'] - s['piut']) + x['hasil'] + x['pbg'] + x['ll']
                  + x['cair'] + x['modal_b'] + x['rv'])
    x['keluar'] = (x['beli'] * f_ - (x['ub'] - s['ub']) + x['dbl'] * f_ - (x['ul'] - s['ul']) - (x['akr'] - s['akr']) + x['ump'] - s['ump']
                   + x['sdm_kas'] + x['komisi'] + x['bersama'] + x['pes'] + x['pp'] + PP[t]['bayar'] + x['capex'] * f_ + LS[t]['bayar']
                   + x['b_ki'] + x['b_rk'] + x['angs'] + x['setor'] + x['p25'] + x['p29'] + x['div'])
    x['kas_l'] = s['kas'] + x['masuk'] - x['keluar']
    s.update({k_: x[k_] for k_ in s})

# ------------------------------------------------------------------ pemeriksaan sendiri
def periksa():
    o = [('buka', 'tb_awal jumlah', sum(TB0.values())), ('buka', 'aset - liab - ekuitas', OPN['aset'] - OPN['liab'] - OPN['ek'])]
    for t in T:
        x = R[t]; co = CO[t]; n = INV[t]; j = JM[t]; q0 = x['awal']
        Z = lambda n_, v: o.append((t, n_, v))
        Z('aset - liab - ekuitas', x['aset'] - x['liab'] - x['ek'])
        Z('kas awal + arus bersih - kas akhir', q0['kas'] + x['op'] + x['inv'] + x['fin'] - x['kas'])
        Z('kas langsung - kas akhir', x['kas_l'] - x['kas'])
        Z('mutasi stok', n['su'] + n['beli'] - n['pakai'] - n['akhir'])
        Z('saldo seragam = stok x rata-rata', n['ev'] - n['akhir'] * n['avg'])
        Z('biaya seragam lini = nilai dipakai', sum(SG[t][p]['biaya'] for p in P) - n['nil'])
        for c in C:
            k_ = KT[t][c]
            Z('neto = tagihan + kenaikan aset kontrak + diakui ' + c, k_['neto'] - k_['tagihan'] - k_['ak'] + k_['ak0'] - k_['diakui'])
            Z('mutasi liabilitas kontrak ' + c, k_['lk0'] + k_['um'] - k_['diakui'] - k_['lk'])
        Z('mutasi aset pengembangan', DV[t]['s0'] + DV[t]['kap'] - DV[t]['amort'] - DV[t]['s1'])
        Z('overhead lini + menganggur = pool + bertarif', sum(co['L'][p]['ovh'] for p in P) + co['idle'] - sum(co['pool'].values()) - sum(co['gerak'].values()))
        Z('upah lini + tenaga menganggur = SDM LANGSUNG', sum(co['L'][p]['upah'] for p in P) + co['bench'] - SD[t]['LANGSUNG']['tot'])
        Z('jam orang lini = jam dibutuhkan', j['jo_tot'] - j['butuh_tot'])
        Z('tenaga pengganti: tersedia = dibutuhkan', TN[t][GANTI]['reg'] - TN[t][GANTI]['butuh'])
        Z('SDM TL+SP = pool 1 + 2 + kapitalisasi', DV[t]['ds'] - co['pool'][G1] - co['pool'][G2] - DV[t]['kap'])
        Z('mutasi saldo PPN', q0['ppn'] + x['ppn_k'] - x['ppn_m'] - x['setor'] - x['ppn'])
        Z('mutasi utang PPh', q0['pph'] + x['pph_b'] - x['p25'] - x['p29'] - x['pph'])
        Z('PPN keluaran = 11% x (neto - kenaikan aset kontrak + kenaikan liabilitas kontrak)', x['ppn_k'] - F(11, 100) * (x['pend'] - x['ak'] + q0['ak'] + x['lk'] - q0['lk']))
        Z('mutasi liab sewa', LS[t]['li0'] + LS[t]['tambah'] + LS[t]['bunga'] - LS[t]['bayar'] - LS[t]['li'])
        assert x['plaf'] >= x['rk'] >= 0
    return o

if __name__ == '__main__':
    # memo: input yang memang tidak masuk hitungan laporan
    print('isian yang tidak dibaca:', sorted(IDS_ISIAN - DIPAKAI))
    for t in T:
        x = R[t]; j = JM[t]
        print('==', t, 'indeks', float(IINF[t]), float(IUPAH[t]), 'util', [round(float(TN[t][r]['util']), 4) for r in RR], 'serap', round(float(j['serap']), 6),
              'fs', float(CO[t]['fs']), 'jam ganti', float(TN[t][GANTI]['butuh']), 'pakai', float(PAK[t]), 'target', float(INV[t]['target']))
        for k_ in ('pend hpp bj bu lain ebit py keu lsp pph_b b_pt lb op inv fin0 kpre rv fin kas rk ppn pph mka mkl aset liab ek').split():
            print('  ', k_, fmt(x[k_]))
        print('   bench', fmt(CO[t]['bench']), 'amort', fmt(DV[t]['amort']), 'harian', fmt(SD[t]['LANGSUNG']['har']), 'tagihan ritel', fmt(KT[t]['klien ritel']['tagihan']))
    print('PV sewa', fmt(PV))
    z = periksa(); print(len(z), 'butir; tidak nol:', [(a_, b_, float(c_)) for a_, b_, c_ in z if c_])
