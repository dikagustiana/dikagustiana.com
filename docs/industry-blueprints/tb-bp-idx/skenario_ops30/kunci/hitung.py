# Hitung tangan KUNCI OPS-30 (penyusun kunci), langsung dari KEBIJAKAN.md OPS-30 dan masukan/ apa adanya.
# Tidak membaca registry/mesin. Presisi penuh (Fraction); pembulatan hanya saat menulis kunci.
# Lapis umum disesuaikan dari skenario_ops31/hitung.py (butir bertanda dibaca ulang);
# bagian B-E (toko, pengiriman, jam awak, kapasitas, pembelian per kg, trimming, pemasok, persediaan, pool) ditulis baru.
import csv
from fractions import Fraction as F

OUT = '/home/claude/backtest/OPS-30'
MAS = OUT + '/masukan'

# ------------------------------------------------------------------ baca masukan apa adanya
def rd(path): return list(csv.DictReader(open(path, encoding='utf-8')))
PER = rd(MAS + '/periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ANG = rd(MAS + '/anggota.csv')
def mem(d): return [r['anggota'] for r in ANG if r['dimensi'] == d]
def attr(d, a):
    out = {}
    for r in ANG:
        if r['dimensi'] == d:
            for kv in (r['atribut'] or '').split(';'):
                if kv:
                    k_, v = kv.split('=', 1); out.setdefault(r['anggota'], {})[k_] = v
    return out
P, C, RR, S, V, G, K, A, FAS = mem('p'), mem('c'), mem('r'), mem('s'), mem('v'), mem('g'), mem('k'), mem('a'), mem('f')
DEPT = mem('d')[0]; SEWA = mem('l')[0]
BASIS = {s: attr('s', '')[s]['L2.E1.BASIS_UPAH'] for s in S}
TUJ_A = {a_: attr('a', '')[a_]['L1.11.TUJUAN'] for a_ in A}
JENIS = {f_: attr('f', '')[f_]['L1.12.JENIS'] for f_ in FAS}

ISI = {}
for r in rd(MAS + '/isian.csv'):
    ISI.setdefault((r['id'], r['indeks']), {})[r['periode']] = r['nilai']
def _ix(kw): return '|'.join(f'{k}={v}' for k, v in kw.items())
def raw(id_, t='*', **kw):
    d = ISI.get((id_, _ix(kw)))
    if d is None: return None
    if t in d: return d[t]
    return d.get('*')
def val(id_, t='*', **kw):
    """Isian angka; kosong = 0 (K-04); isian berperiode menimpa '*'."""
    x = raw(id_, t, **kw)
    return F(x) if x not in (None, '') else F(0)
def txt(id_, t='*', **kw): return raw(id_, t, **kw)
SA = {}
for r in rd(MAS + '/saldo_awal.csv'): SA[(r['id'], r['indeks'])] = F(r['nilai'])
def sa(id_, **kw): return SA.get((id_, _ix(kw)), F(0))
TB0 = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}

# ------------------------------------------------------------------ util
def ti(t): return T.index(t)
def fmt(x, d=2):
    x = F(x); s = f"{float(x):,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())
def nxt_i(i): return i + 1 if i < len(T) - 1 else i      # K-03
def mi(ym):
    y, m = ym.split('-'); return int(y) * 12 + int(m) - 1

LIBUR = {t: val('L1.1.HARI_LIBUR', t) for t in T}
assert all(txt('L1.1.STATUS', t) == 'BP' for t in T)          # K-06

# ------------------------------------------------------------------ indeks (K-07) dan skenario (K-08, kosong)
IINF, IUPAH = {}, {}
a, b = F(1), F(1)
for t in T:
    a *= 1 + val('L1.1.INFLASI', t); b *= 1 + val('L1.1.NAIK_UPAH', t); IINF[t] = a; IUPAH[t] = b
SKEN = {k_: {t: val('L1.17.SKEN_' + k_, t) for t in T} for k_ in ('VOL', 'HARGA', 'BAHAN', 'ENERGI', 'UPAH')}
assert all(v == 0 for d in SKEN.values() for v in d.values())

# ------------------------------------------------------------------ K-18 lapis khusus: karyawan toko, listrik, ruang jual
TOKO = {t: {c: val('L3.OPS30.JUMLAH_TOKO', t, c=c) for c in C} for t in T}
L18 = {}
for t in T:
    hc = sum(TOKO[t][c] * val('L3.OPS30.KARYAWAN_TOKO', t, c=c) for c in C)
    lis = sum(TOKO[t][c] * val('L3.OPS30.LISTRIK_TOKO', t, c=c) for c in C) + val('L3.OPS30.LISTRIK_DC', t)
    ruang = sum(TOKO[t][c] * val('L3.OPS30.LUAS_JUAL_TOKO', t, c=c) for c in C)
    L18[t] = dict(hc=hc, listrik=lis, ruang=ruang)

# ------------------------------------------------------------------ penjualan (K-10..K-14)
REV = {t: {} for t in T}
for t in T:
    for p in P:
        for c in C:
            struk = TOKO[t][c] * val('L3.OPS30.STRUK_HARI', t, c=c) * val('L3.OPS30.HARI_BUKA', t, c=c)
            minta = struk * val('L3.OPS30.UNIT_PER_STRUK', t, p=p, c=c)
            penuhi = (val('L3.OPS30.FILL_DC', t, p=p) * (1 - val('L3.OPS30.RAK_KOSONG_PCT', t, c=c))
                      * val('L3.OPS30.KOMPLIANSI_PLANOGRAM', t, c=c))
            v = minta * penuhi * (1 + SKEN['VOL'][t])
            h = val('L3.OPS30.HARGA_DAFTAR', t, p=p, c=c) * (1 + SKEN['HARGA'][t])
            kot = v * h
            dpct = val('L3.OPS30.DISKON_PELANGGAN', t, p=p, c=c)
            pot = kot * dpct
            ppct = val('L3.OPS30.PROMO_RAK', t, p=p, c=c)
            promo = (kot - pot) * ppct
            rpct = val('L2.E1.RETUR_PCT', t, p=p, c=c)
            ret = (kot - pot - promo) * rpct
            REV[t][(p, c)] = dict(struk=struk, minta=minta, penuhi=penuhi, v=v, h=h, kot=kot, dpct=dpct, pot=pot, ppct=ppct,
                                  promo=promo, rpct=rpct, ret=ret, neto=kot - pot - promo - ret, uret=v * rpct)
JUAL = {t: {p: sum(REV[t][(p, c)]['v'] for c in C) for p in P} for t in T}
KIRIMU = {t: {c: sum(REV[t][(p, c)]['v'] for p in P) for c in C} for t in T}
URET = {t: {p: sum(REV[t][(p, c)]['uret'] for c in C) for p in P} for t in T}
NETO_C = {t: {c: sum(REV[t][(p, c)]['neto'] for p in P) for c in C} for t in T}

# ------------------------------------------------------------------ biaya saluran, selisih kas, pengiriman (K-15, K-15a), jam awak (K-15b)
SHIP = {t: {} for t in T}
AWAK = {}
def bagi(a_, b_): return a_ / b_ if b_ else F(0)
for t in T:
    I = IINF[t]
    for c in C:
        u = KIRIMU[t][c]; ps = val('L2.E1.PORSI_SENDIRI', t, c=c)
        ud = val('L2.E1.UKURAN_DROP', t, c=c)
        titik = bagi(u, ud)
        trip_a = bagi(titik * ps, val('L3.OPS30.DROP_RUTE', t, c=c))
        trip_b = bagi(u * ps, val('L2.E1.KAP_MUAT', t, c=c))
        trip = max(trip_a, trip_b)
        km = trip * val('L3.OPS30.KM_RUTE', t, c=c)
        bbm = km * val('L3.OPS30.BBM_KM', t, c=c) * val('L2.E1.HARGA_BBM', t) * I * (1 + SKEN['ENERGI'][t])
        rawat = km * val('L2.E1.PERAWATAN_KM', t, c=c) * I
        tol = trip * val('L3.OPS30.TOL_PER_TRIP', t, c=c)
        jasa = u * (1 - ps) * val('L2.E1.TARIF_ANGKUT', t, c=c)
        saluran = NETO_C[t][c] * val('L2.E1.KOMISI_SALURAN_PCT', t, c=c)
        khusus = val('L3.OPS30.SELISIH_KAS', t, c=c)
        jam = trip * val('L3.OPS30.JAM_TRIP', t, c=c)
        SHIP[t][c] = dict(u=u, ps=ps, titik=titik, trip_a=trip_a, trip_b=trip_b, trip=trip, km=km, bbm=bbm, rawat=rawat,
                          tol=tol, jasa=jasa, kirim=bbm + rawat + tol + jasa, saluran=saluran, khusus=khusus, jam=jam)
    AWAK[t] = bagi(sum(SHIP[t][c]['jam'] for c in C), sum(KIRIMU[t][c] for c in C))

# ------------------------------------------------------------------ pembelian dan persediaan (K-24..K-28d)
RABAT = {r: val('L3.OPS30.CAPAI_TARGET', '*', r=r) * val('L3.OPS30.TARIF_RABAT_TARGET', '*', r=r) for r in RR}   # K-27
INV = {t: {} for t in T}
for p in P:
    su, sv, pen0 = sa('L2.E1.STOK_UNIT', p=p), sa('L2.E1.SALDO_DAGANG', p=p), sa('L2.E1.PENYISIHAN_SALDO', p=p)
    for i, t in enumerate(T):
        jual = JUAL[t][p]; jual_n = JUAL[T[nxt_i(i)]][p]
        uret = URET[t][p]; layak = uret * val('L2.E1.LAYAK_PCT', t, p=p); rusak = uret - layak
        susut = su * val('L3.OPS30.SELISIH_OPNAME_PCT', t, p=p); hapus = su * val('L3.OPS30.HAPUS_KADALUWARSA', t, p=p)
        pengaman = val('L3.OPS30.HARI_PENGAMAN_DASAR', t, p=p) + val('L3.OPS30.HARI_STOK_TAMBAH', t, p=p)
        hari = val('L3.OPS30.LEAD_TIME_PRINSIPAL', t, p=p) + val('L3.OPS30.SIKLUS_PESAN_SKU', t, p=p) + pengaman
        target = jual_n * hari / DAYS[t]
        butuh = max(F(0), jual - layak + hapus + susut + target - su)
        sel_terima = val('L3.OPS30.RUSAK_TERIMA_PCT', t, p=p) + val('L3.OPS30.KURANG_TERIMA_PCT', t, p=p)
        trim = val('L3.OPS30.TRIMMING_PCT', t, p=p)
        ft = (1 - sel_terima) * (1 - trim)
        beli = butuh / ft
        masuk = beli * ft
        klaim_u = beli * sel_terima
        akhir = su + masuk - jual + layak - susut - hapus
        hkg = val('L3.OPS30.HARGA_PER_KG', t, p=p) * val('L3.OPS30.KG_PER_UNIT', t, p=p)
        hp = hkg * (1 + SKEN['BAHAN'][t]) + val('L2.E1.ONGKOS_MASUK', t, p=p)        # K-26 (biaya masuk/proses kosong)
        beli_rp = beli * hp
        rabat_pct = sum(val('L2.E1.PORSI_PRINSIPAL', t, p=p, r=r) * RABAT[r] for r in RR)
        rabat = beli_rp * rabat_pct
        klaim_rp = klaim_u * hp
        komp = su * val('L2.E1.PP_UNIT', t, p=p)
        den = su + masuk
        avg = (sv + beli_rp - klaim_rp - rabat - komp) / den if den else F(0)     # K-28
        hpp = (jual - uret) * avg
        b_rusak = rusak * avg; b_susut = susut * avg; b_hapus = hapus * avg
        ev = sv + beli_rp - klaim_rp - rabat - komp - hpp - b_rusak - b_susut - b_hapus
        pen = ev * val('L2.E1.USANG_PCT', t, p=p) * val('L2.E1.NRV_POTONG_PCT', t, p=p)     # K-28a
        insentif = jual * val('L3.OPS30.INSENTIF_TARGET_UNIT', t, p=p)                   # K-28b
        klaim_rusak = b_rusak * val('L2.E1.KLAIM_RUSAK_PCT', t, p=p)
        INV[t][p] = dict(su=su, sv=sv, jual=jual, jual_n=jual_n, uret=uret, layak=layak, rusak=rusak, susut=susut, hapus=hapus,
                         pengaman=pengaman, hari=hari, target=target, butuh=butuh, sel_terima=sel_terima, trim=trim, ft=ft,
                         beli=beli, masuk=masuk, klaim_u=klaim_u, akhir=akhir, hkg=hkg, hp=hp, beli_rp=beli_rp,
                         rabat_pct=rabat_pct, rabat=rabat, klaim_rp=klaim_rp, komp=komp, avg=avg, hpp=hpp, b_rusak=b_rusak,
                         b_susut=b_susut, b_hapus=b_hapus, ev=ev, pen0=pen0, pen=pen, insentif=insentif,
                         klaim_rusak=klaim_rusak, biaya=ev * val('L2.E1.PORSI_DIBIAYAI', t, p=p),
                         ruang=akhir * val('L3.OPS30.LUAS_RAK_UNIT', t, p=p))
        su, sv, pen0 = akhir, ev, pen

PRN = {t: {} for t in T}
piut_pr = {r: sa('L2.E1.PIUTANG_PRINSIPAL', r=r) for r in RR}; um_pr = {r: sa('L2.E1.UM_PRINSIPAL', r=r) for r in RR}
FIN = {}
pemb = sa('L2.E1.SALDO_PEMBIAYAAN')
for i, t in enumerate(T):
    for r in RR:
        pr = {p: val('L2.E1.PORSI_PRINSIPAL', t, p=p, r=r) for p in P}
        bag = sum((INV[t][p]['klaim_rp'] + INV[t][p]['klaim_rusak'] + INV[t][p]['insentif'] + INV[t][p]['komp']) * pr[p] for p in P)
        beli_r = sum(INV[t][p]['beli_rp'] * pr[p] for p in P)
        rab = beli_r * RABAT[r]
        terhitung = bag + rab
        tolak = terhitung * val('L2.E1.TOLAK_PCT', t, r=r)
        piut = (terhitung - tolak) * val('L2.E1.HARI_TAGIH_KLAIM', t, r=r) / DAYS[t]
        um = val('L2.E1.UM_PRINSIPAL', t, r=r)
        PRN[t][r] = dict(bagi=bag, beli_r=beli_r, rab=rab, terhitung=terhitung, tolak=tolak, piut0=piut_pr[r], piut=piut,
                         um0=um_pr[r], um=um, terima_kas=terhitung - tolak - (piut - piut_pr[r]))
        piut_pr[r] = piut; um_pr[r] = um
    saldo = sum(INV[t][p]['biaya'] for p in P)
    FIN[t] = dict(awal=pemb, saldo=saldo, bunga=pemb * val('L2.E1.BUNGA_STOK_PCT', t) / 12)
    pemb = saldo

# ------------------------------------------------------------------ kapasitas (K-20..K-23, K-31)
CAP = {t: {} for t in T}
for t in T:
    hk = DAYS[t] - LIBUR[t]
    sh = {s: val('L2.E1.SHIFT', t, s=s) for s in S}; js = {s: val('L2.E1.JAM_SHIFT', t, s=s) for s in S}
    ln = {s: val('L2.E1.LINI', t, s=s) for s in S}
    avail = {s: hk * sh[s] * js[s] * ln[s] * (1 - val('L2.E1.HENTI_PCT', t, s=s)) for s in S}
    kapu = {s: avail[s] * val('L2.E1.KAP_JAM', t, s=s) for s in S}
    ua = {(p, s): INV[t][p]['beli'] * val('L2.E1.BOBOT_MASUK', t, s=s) + JUAL[t][p] * val('L2.E1.BOBOT_KELUAR', t, s=s)
          + URET[t][p] * val('L2.E1.BOBOT_RETUR', t, s=s) for p in P for s in S}
    JMU = {(p, s): val('L2.E1.JAM_MESIN_UNIT', t, p=p, s=s) for p in P for s in S}
    JOU = {(p, s): (AWAK[t] if s == 'muat dan kirim' else val('L2.E1.JAM_ORANG_UNIT', t, p=p, s=s)) for p in P for s in S}
    ua_s = {s: sum(ua[(p, s)] for p in P) for s in S}
    jm_s = {s: sum(ua[(p, s)] * JMU[(p, s)] for p in P) for s in S}
    jo_s = {s: sum(ua[(p, s)] * JOU[(p, s)] for p in P) for s in S}
    jm_p = {p: sum(ua[(p, s)] * JMU[(p, s)] for s in S) for p in P}
    jo_p = {p: sum(ua[(p, s)] * JOU[(p, s)] for s in S) for p in P}
    opr = {s: val('L2.E1.ORANG_PER_LINI', t, s=s) * ln[s] * sh[s] for s in S}
    jo_av = {s: opr[s] * js[s] * hk for s in S}
    r1 = {s: bagi(jm_s[s], avail[s]) for s in S}; r2 = {s: bagi(ua_s[s], kapu[s]) for s in S}
    r3 = {s: bagi(jo_s[s], jo_av[s]) for s in S}
    util = {s: max(r1[s], r2[s], r3[s]) for s in S}
    umax = max(util.values())
    ruang = sum(INV[t][p]['ruang'] for p in P)
    kap_ruang = L18[t]['ruang']
    util_ruang = bagi(ruang, kap_ruang)
    acuan = max(umax, util_ruang)
    kapn = val('L2.E1.KAP_NORMAL', t)
    fs = min(F(1), acuan / kapn)
    CAP[t] = dict(hk=hk, avail=avail, kapu=kapu, ua=ua, ua_s=ua_s, jm_s=jm_s, jo_s=jo_s, jm_p=jm_p, jo_p=jo_p, opr=opr, jo_av=jo_av,
                  r1=r1, r2=r2, r3=r3, util=util, umax=umax, ruang=ruang, kap_ruang=kap_ruang, util_ruang=util_ruang,
                  acuan=acuan, kapn=kapn, fs=fs, jm_tot=sum(jm_p.values()), jo_tot=sum(jo_p.values()), JOU=JOU)

# ------------------------------------------------------------------ aset tetap, sewa, prepaid (K-60..K-65)
AS = {}
for a_ in A:
    AS[a_] = (TUJ_A[a_], val('L1.11.UMUR', a=a_), val('L1.11.NILAI_SISA', a=a_), txt('L1.11.TGL', a=a_),
              sa('L1.11.HARGA', a=a_), sa('L1.11.AKUM', a=a_))
    assert sa('L1.11.HARGA', a=a_) == val('L1.11.HARGA_AWAL', a=a_) and sa('L1.11.AKUM', a=a_) == val('L1.11.AKUM_AWAL', a=a_)
SIAP = {a_: txt('L1.11.BULAN_SIAP', a=a_) for a_ in A if txt('L1.11.BULAN_SIAP', a=a_)}
LEPAS = {a_: txt('L1.11.BULAN_LEPAS', a=a_) for a_ in A if txt('L1.11.BULAN_LEPAS', a=a_)}
FA = {t: {} for t in T}
for a_ in A:
    tuj, umur, sisa, tgl, h0, ak0 = AS[a_]
    harga, akum, adp = h0, ak0, sa('L1.11.ADP', a=a_)
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=val('L1.11.CAPEX', t, a=a_), peny=F(0),
                 lepas_h=F(0), lepas_ak=F(0), hasil=val('L1.11.HASIL_JUAL', t, a=a_), laba=F(0), pindah=F(0))
        adp += d['capex']
        if SIAP.get(a_) == t:
            d['pindah'] = adp; harga += adp; adp = F(0)
        if LEPAS.get(a_) == t:
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum)
            harga, akum = F(0), F(0)
        else:
            start = tgl if tgl else SIAP.get(a_)
            if harga > 0 and start and mi(t) >= mi(start) and mi(t) < mi(start) + umur:
                d['peny'] = (harga - sisa) / umur
                akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=tuj)
        FA[t][a_] = d
SEWA_TUJUAN = txt('L1.12.TUJUAN_SEWA', l=SEWA); SEWA_MULAI = txt('L1.12.MULAI_SEWA', l=SEWA)
SEWA_MASA = int(val('L1.12.MASA_SEWA', l=SEWA)); SEWA_DISK = val('L1.12.DISKONTO', l=SEWA)
SEWA_BAYAR0 = val('L1.12.BAYAR_SEWA', SEWA_MULAI, l=SEWA)
rs = SEWA_DISK / 12
PV = SEWA_BAYAR0 * (1 - (1 + rs) ** (-SEWA_MASA)) / rs * (1 + rs)     # anuitas di muka, pembayaran bulan mulai
LS = {}
liab, rou = sa('L1.12.LIAB_SEWA', l=SEWA), sa('L1.12.ROU', l=SEWA)
for t in T:
    d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=liab * rs, bayar=F(0), peny=F(0))
    liab += d['bunga']
    if t == SEWA_MULAI:
        d['tambah'] = PV; liab += PV; rou += PV
    if mi(t) >= mi(SEWA_MULAI) and mi(t) < mi(SEWA_MULAI) + SEWA_MASA:
        d['peny'] = PV / SEWA_MASA; rou -= d['peny']
    d['bayar'] = val('L1.12.BAYAR_SEWA', t, l=SEWA); liab -= d['bayar']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
    LS[t] = d
MASA_MANFAAT = val('L1.12.MASA_MANFAAT'); SISA_AWAL = val('L1.12.SISA_MASA_AWAL')
PP = {}
pre = sa('L1.12.PREPAID_SALDO'); pre0_sisa = pre
cic0 = pre / (SISA_AWAL if SISA_AWAL else MASA_MANFAAT)
for i, t in enumerate(T):
    a0 = min(cic0, pre0_sisa); pre0_sisa -= a0
    amort = a0
    for tb in T:
        vb = val('L1.12.PREPAID_BAYAR', tb)
        if vb and mi(t) >= mi(tb) and mi(t) < mi(tb) + MASA_MANFAAT:
            amort += vb / MASA_MANFAAT
    bayar = val('L1.12.PREPAID_BAYAR', t)
    PP[t] = dict(awal=pre, bayar=bayar, amort=amort, akhir=pre + bayar - amort)
    pre = PP[t]['akhir']
def peny_tuj(t, tuj):
    return sum(FA[t][a_]['peny'] for a_ in A if AS[a_][0] == tuj) + (LS[t]['peny'] if SEWA_TUJUAN == tuj else 0)

# ------------------------------------------------------------------ SDM (K-50..K-58)
SD = {t: {} for t in T}
thr_b = {k: sa('L1.9.UTANG_THR', k=k) for k in K}; bon_b = {k: sa('L1.9.UTANG_BONUS', k=k) for k in K}
BULAN_THR = int(val('L1.9.BULAN_THR')); BULAN_BONUS = int(val('L1.9.BULAN_BONUS'))
def batas(x): return x if x else None
for i, t in enumerate(T):
    nmon = int(t[-2:])
    for k in K:
        hc = val('L1.9.HC_DASAR', t, k=k) + (L18[t]['hc'] if k == 'JUAL' else 0)
        dasar = (val('L1.9.GAJI_POKOK', t, k=k) + val('L1.9.TUNJANGAN', t, k=k)) * IUPAH[t] * (1 + SKEN['UPAH'][t])
        gaji = hc * dasar * (1 + val('L1.9.LEMBUR_PCT', t, k=k))
        harian = borong = F(0)
        if k == 'LANGSUNG':   # K-52
            tj = val('L1.9.TARIF_JAM_HARIAN', t)
            harian = sum(CAP[t]['jo_s'][s] for s in S if BASIS[s] == 'JAM') * tj * IUPAH[t] * (1 + SKEN['UPAH'][t])
            borong = sum(CAP[t]['ua_s'][s] * val('L2.E1.TARIF_BORONG', t, s=s) for s in S if BASIS[s] == 'BORONG') \
                * IUPAH[t] * (1 + SKEN['UPAH'][t])
        upah_hb = harian + borong
        thr = hc * dasar * val('L1.9.FAKTOR_THR', t, k=k) / 12
        bon = hc * dasar * val('L1.9.FAKTOR_BONUS', t, k=k) / 12
        def prog(nm):
            bt = batas(val('L1.9.BATAS_' + nm, t))
            return hc * (min(dasar, bt) if bt is not None else dasar) * val('L1.9.TARIF_' + nm, t)
        kes, jht, jkk, jkm, jp = prog('KES'), prog('JHT'), prog('JKK'), prog('JKM'), prog('JP')
        bpjs = kes + jht + jkk + jkm + jp
        thr_aw = thr_b[k]
        thr_bayar = thr_aw + thr if nmon == BULAN_THR else F(0)
        thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]
        bon_bayar = bon_aw + bon if nmon == BULAN_BONUS else F(0)
        bon_b[k] = bon_aw + bon - bon_bayar
        tot = gaji + upah_hb + thr + bon + bpjs
        ug = (gaji + upah_hb) * val('L1.9.HARI_BAYAR_GAJI', t) / DAYS[t]
        ub = bpjs * val('L1.9.HARI_BAYAR_BPJS', t) / DAYS[t]
        SD[t][k] = dict(hc=hc, dasar=dasar, gaji=gaji, harian=harian, borong=borong, upah_hb=upah_hb, thr=thr, bon=bon,
                        kes=kes, jht=jht, jkk=jkk, jkm=jkm, jp=jp, bpjs=bpjs, tot=tot, ug=ug, ub=ub, thr_aw=thr_aw,
                        thr_bayar=thr_bayar, thr_ak=thr_b[k], bon_ak=bon_b[k], bon_bayar=bon_bayar)

# ------------------------------------------------------------------ pool, alokasi, upah layan (K-29..K-34)
POOL_ID = {'air dan utilitas': 'L2.E1.POOL_AIR_DASAR', 'pemeliharaan alat': 'L2.E1.POOL_PEML_ALAT_DASAR',
           'pemeliharaan bangunan': 'L2.E1.POOL_PEML_BANG_DASAR', 'keamanan dan kebersihan': 'L2.E1.POOL_KEAMANAN_DASAR',
           'mutu dan opname': 'L2.E1.POOL_MUTU_DASAR', 'asuransi persediaan': 'L2.E1.POOL_ASURANSI_STOK_DASAR'}
TARIF_ID = {'listrik': 'L2.E1.POOL_LISTRIK_TARIF', 'air dan utilitas': 'L2.E1.POOL_AIR_TARIF',
            'pemeliharaan alat': 'L2.E1.POOL_PEML_ALAT_TARIF'}
assert G[0] == 'SDM tidak langsung' and len(G) == 10
POOL_BASIS = dict(zip(G, ['jam orang', 'jam orang', 'jam alat', 'jam alat', 'jam alat', 'jam alat', 'luas', 'luas',
                          'unit terjual', 'luas']))      # K-29: urutan pool menentukan basis
POOL_TUNAI = G[3:]                                       # pool 4-10
CO = {t: {} for t in T}
for t in T:
    I = IINF[t]; cap = CAP[t]; pb = val('L2.E1.PORSI_BERSAMA', t)
    pool = {G[0]: SD[t]['TIDAK_LANGSUNG']['tot'] * pb, G[1]: SD[t]['STAF_PABRIK']['tot'] * pb,
            G[2]: peny_tuj(t, 'PABRIK') * pb,
            'listrik': L18[t]['listrik'] * I * (1 + SKEN['ENERGI'][t])}
    for g_, id_ in POOL_ID.items(): pool[g_] = val(id_, t) * I
    gerak = {g_: val(id_, t) * cap['jm_tot'] * I * ((1 + SKEN['ENERGI'][t]) if g_ == 'listrik' else 1)
             for g_, id_ in TARIF_ID.items()}
    gerak_tot = sum(gerak.values())
    ovh_gerak = {p: bagi(gerak_tot * cap['jm_p'][p], cap['jm_tot']) for p in P}
    bas = {'jam orang': cap['jo_p'], 'jam alat': cap['jm_p'], 'luas': {p: val('L2.E1.LUAS_PRODUK', t, p=p) for p in P},
           'unit terjual': JUAL[t]}
    var = {g_: pool[g_] * val('L2.E1.POOL_VAR_PCT', t, g=g_) for g_ in G}
    tet = {g_: pool[g_] - var[g_] for g_ in G}
    serap = {g_: tet[g_] * cap['fs'] for g_ in G}
    nobas = [g_ for g_ in G if sum(bas[POOL_BASIS[g_]].values()) == 0]
    idle = sum(tet[g_] - serap[g_] for g_ in G) + sum(var[g_] + serap[g_] for g_ in nobas)
    alok = {p: {g_: (F(0) if g_ in nobas else (var[g_] + serap[g_]) * bas[POOL_BASIS[g_]][p] / sum(bas[POOL_BASIS[g_]].values()))
                for g_ in G} for p in P}
    Lg = SD[t]['LANGSUNG']
    for p in P:
        upah = Lg['tot'] * pb * cap['jo_p'][p] / cap['jo_tot']
        ovh_alok = sum(alok[p].values())
        ovh = ovh_alok + ovh_gerak[p]
        CO[t][p] = dict(upah=upah, alok=alok[p], ovh_alok=ovh_alok, ovh_gerak=ovh_gerak[p], ovh=ovh, layan=upah + ovh)
    CO[t]['_'] = dict(pool=pool, gerak=gerak, gerak_tot=gerak_tot, var=var, tet=tet, serap=serap, idle=idle, bas=bas)

# ------------------------------------------------------------------ lapis umum: masukan lain
GA_IDS = ['L1.10.SEWA_KANTOR_DASAR', 'L1.10.UTIL_KANTOR_DASAR', 'L1.10.KOMUNIKASI_DASAR', 'L1.10.ATK_DASAR',
          'L1.10.PERJALANAN_DASAR', 'L1.10.PROFESIONAL_DASAR', 'L1.10.IZIN_DASAR', 'L1.10.ASURANSI_DASAR', 'L1.10.TI_DASAR',
          'L1.10.PEML_KANTOR_DASAR', 'L1.10.REPRESENTASI_DASAR', 'L1.10.SUMBANGAN_DASAR', 'L1.10.BANK_DASAR',
          'L1.10.LAIN_UMUM_DASAR']
TPPN = val('L1.13.TARIF_PPN'); PMASUK = val('L1.13.PORSI_PPN_MASUKAN'); TPPH = val('L1.13.TARIF_PPH')
PKENA = {c: val('L1.13.PORSI_KENA_PPN', c=c) for c in C}
KI, RK = [f_ for f_ in FAS if JENIS[f_] == 'BERJANGKA'][0], [f_ for f_ in FAS if JENIS[f_] == 'REVOLVER'][0]
O = dict(kas=sa('L1.15.KAS'), ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'), pt=sa('L1.13.PAJAK_TANGGUHAN_SALDO'),
         modal=sa('L1.13.MODAL'), sl=sa('L1.13.SALDO_LABA'), oci=sa('L1.13.AKUM_OCI'))

def bs_open():
    piut = sum(sa('L1.14.PIUTANG', c=c) for c in C); ck = sum(sa('L1.14.CKPN_SALDO', c=c) for c in C)
    pers = sum(sa('L2.E1.SALDO_DAGANG', p=p) for p in P) - sum(sa('L2.E1.PENYISIHAN_SALDO', p=p) for p in P)
    lain_e = sum(sa('L2.E1.PIUTANG_PRINSIPAL', r=r) + sa('L2.E1.UM_PRINSIPAL', r=r) for r in RR)
    mka = piut - ck + pers + lain_e + sa('L1.14.UM_PEMASOK') + sa('L1.12.PREPAID_SALDO')
    mkl = (sa('L1.14.UTANG_BAHAN') + sa('L1.14.UTANG_LAIN') + sum(sa('L1.14.UM_PELANGGAN', c=c) for c in C)
           + sa('L1.12.AKRUAL') + sum(sa('L1.9.UTANG_THR', k=k) + sa('L1.9.UTANG_GAJI', k=k) + sa('L1.9.UTANG_BPJS', k=k)
                                       + sa('L1.9.UTANG_BONUS', k=k) for k in K)
           + sa('L1.9.LIAB_IMBALAN') + O['pph'] + O['ppn'] + sa('L1.12.PROVISI') + sa('L2.E1.SALDO_PEMBIAYAAN'))
    fa = sum(AS[a_][4] - AS[a_][5] + sa('L1.11.ADP', a=a_) for a_ in A)
    aset = O['kas'] + mka + fa + sa('L1.12.ROU', l=SEWA) + O['pt']
    liab = mkl + sum(sa('L1.12.PINJAMAN', f=f_) for f_ in FAS) + sa('L1.12.LIAB_SEWA', l=SEWA)
    return dict(mka=mka, mkl=mkl, aset=aset, liab=liab, pers=pers, fa=fa, ek=O['modal'] + O['sl'] + O['oci'])
OPEN = bs_open()
assert OPEN['aset'] == OPEN['liab'] + OPEN['ek'], (OPEN['aset'] - OPEN['liab'] - OPEN['ek'])

# ------------------------------------------------------------------ laporan
R = {}
st = dict(kas=O['kas'], piut={c: sa('L1.14.PIUTANG', c=c) for c in C}, ckpn={c: sa('L1.14.CKPN_SALDO', c=c) for c in C},
          akr=sa('L1.12.AKRUAL'), ub=sa('L1.14.UTANG_BAHAN'), ul=sa('L1.14.UTANG_LAIN'), imb=sa('L1.9.LIAB_IMBALAN'),
          ppn=O['ppn'], pph=O['pph'], ki=sa('L1.12.PINJAMAN', f=KI), rk=sa('L1.12.PINJAMAN', f=RK),
          modal=O['modal'], ug={k: sa('L1.9.UTANG_GAJI', k=k) for k in K}, ubp={k: sa('L1.9.UTANG_BPJS', k=k) for k in K},
          lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0), prov=sa('L1.12.PROVISI'), pt=O['pt'], oci=O['oci'],
          ump={c: sa('L1.14.UM_PELANGGAN', c=c) for c in C}, umpk=sa('L1.14.UM_PEMASOK'), sl=O['sl'])
prev = dict(mka=OPEN['mka'], mkl=OPEN['mkl'])
RUGI_FISKAL = val('L1.13.RUGI_FISKAL_AWAL')

for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]
    rev = REV[t]; neto_c = NETO_C[t]
    pend = sum(neto_c.values())                                              # K-16 (jasa nol, internal nol)
    # beban pokok (K-37)
    hpp_b = sum(INV[t][p]['hpp'] for p in P); layan = sum(CO[t][p]['layan'] for p in P); idle = CO[t]['_']['idle']
    rusak = sum(INV[t][p]['b_rusak'] for p in P); susut = sum(INV[t][p]['b_susut'] for p in P)
    hapus = sum(INV[t][p]['b_hapus'] for p in P)
    pen_akhir = sum(INV[t][p]['pen'] for p in P); pen_awal = sum(INV[t][p]['pen0'] for p in P)
    b_nrv = pen_akhir - pen_awal
    tolak = sum(PRN[t][r]['tolak'] for r in RR)
    insentif = sum(INV[t][p]['insentif'] for p in P); klaim_rusak = sum(INV[t][p]['klaim_rusak'] for p in P)
    hpp = hpp_b + layan + idle + rusak + susut + hapus + b_nrv + tolak - insentif - klaim_rusak
    # beban penjualan (K-40..K-44)
    kirim_l1 = sum(KIRIMU[t][c] * val('L1.8.KIRIM_UNIT', t, c=c) for c in C)
    komisi_l1 = sum(neto_c[c] * val('L1.8.KOMISI_PCT', t, c=c) for c in C)
    promosi = val('L1.8.PROMOSI_DASAR', t) * I
    listing = sum(val('L1.8.LISTING', t, c=c) for c in C)
    kirim_e = sum(SHIP[t][c]['kirim'] for c in C); saluran = sum(SHIP[t][c]['saluran'] for c in C)
    khusus = sum(SHIP[t][c]['khusus'] for c in C)
    jual_engine = kirim_e + saluran + khusus
    piut = {c: neto_c[c] * (1 + PKENA[c] * TPPN) * val('L1.14.DSO', t, c=c) / D for c in C}
    ckpn = {c: piut[c] * val('L1.14.CKPN_PCT', t, c=c) for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = peny_tuj(t, 'JUAL')
    bj = kirim_l1 + komisi_l1 + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + jual_engine
    # beban umum (K-45)
    ga = {k_: val(k_, t, d=DEPT) * I for k_ in GA_IDS}
    ga_tot = sum(ga.values())
    peny_umum = peny_tuj(t, 'UMUM')
    imbal = val('L1.9.IMBALAN_KERJA', t)
    alok_bersama = val('L1.18.BIAYA_BERSAMA', t) * val('L1.18.PORSI_ENTITAS', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + imbal + PP[t]['amort'] + alok_bersama
    # lain-lain, keuangan (K-100)
    laba_lepas = sum(FA[t][a_]['laba'] for a_ in A)
    prov_b = val('L1.12.PROVISI_BEBAN', t); prov_p = val('L1.12.PROVISI_PAKAI', t)
    lain_in = val('L1.15.LAIN_LAIN', t)
    lain = laba_lepas + lain_in - prov_b
    ebit = pend - hpp - bj - bu + lain
    peny_tot = sum(FA[t][a_]['peny'] for a_ in A) + LS[t]['peny']
    bunga_ki = st['ki'] * val('L1.12.BUNGA_PCT', t, f=KI) / 12
    bunga_rk = st['rk'] * val('L1.12.BUNGA_PCT', t, f=RK) / 12
    bunga_stok = FIN[t]['bunga']
    pbunga = val('L1.15.PDPT_BUNGA', t)
    keu = bunga_ki + bunga_rk + LS[t]['bunga'] + bunga_stok - pbunga
    lsp = ebit - keu
    # pajak (K-83..K-87)
    kor = val('L1.13.KOREKSI', t)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += kor
    pkp = st['lsp_ytd'] + st['kor_ytd'] - RUGI_FISKAL
    pph_ytd = max(F(0), pkp) * TPPH
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    pt = val('L1.13.PAJAK_TANGGUHAN_SALDO', t); b_pt = st['pt'] - pt
    lb = lsp - pph - b_pt
    ukur = val('L1.9.UKUR_ULANG', t); oci = -ukur
    # PPN (K-80..K-82)
    ppn_k = sum(neto_c[c] * PKENA[c] for c in C) * TPPN
    beli_b = sum(INV[t][p]['beli_rp'] for p in P)
    pool_tunai = sum(CO[t]['_']['pool'][g_] for g_ in POOL_TUNAI) + CO[t]['_']['gerak_tot']
    dasar_lain = ga_tot + pool_tunai + kirim_l1 + promosi + listing + jual_engine
    capex = sum(FA[t][a_]['capex'] for a_ in A)
    ppn_m = (beli_b + dasar_lain + capex) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph25 = val('L1.13.PPH25', t); pph29 = val('L1.13.BAYAR_PPH29', t)
    pph_akhir = st['pph'] + pph - pph25 - pph29
    # modal kerja (K-90..K-96)
    f_ = 1 + TPPN * PMASUK
    ub = beli_b * f_ * val('L1.14.DPO_BAHAN', t) / D
    ul = dasar_lain * f_ * val('L1.14.DPO_LAIN', t) / D
    akr = (ga_tot + pool_tunai) * val('L1.12.HARI_AKRUAL', t) / D
    pesangon = val('L1.9.BAYAR_PESANGON', t)
    imb = st['imb'] + imbal - pesangon + ukur
    prov = st['prov'] + prov_b - prov_p
    pers_bruto = sum(INV[t][p]['ev'] for p in P)
    pers = pers_bruto - pen_akhir
    piut_pr = sum(PRN[t][r]['piut'] for r in RR); um_pr = sum(PRN[t][r]['um'] for r in RR)
    ump = {c: val('L1.14.UM_PELANGGAN', t, c=c) for c in C}; umpk = val('L1.14.UM_PEMASOK', t)
    pemb = FIN[t]['saldo']
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    mka = sum(piut.values()) - sum(ckpn.values()) + pers + piut_pr + um_pr + umpk + PP[t]['akhir']
    mkl = ub + ul + sum(ump.values()) + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + prov + pemb
    # arus kas (K-103)
    op = lb + peny_tot + b_pt - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl']) - ukur
    hasil = sum(FA[t][a_]['hasil'] for a_ in A)
    inv = hasil - capex
    cair = val('L1.12.CAIR', t, f=KI); angs = val('L1.12.ANGSURAN', t, f=KI)
    setor_modal = val('L1.13.SETOR_MODAL', t); dividen = val('L1.13.DIVIDEN', t)
    fin0 = cair - angs - LS[t]['pokok'] + setor_modal - dividen
    kas_pre = st['kas'] + op + inv + fin0
    kas_min = val('L1.12.KAS_MIN', t); plafon = val('L1.12.PLAFON', t, f=RK)
    if kas_pre < kas_min:
        rv = min(kas_min - kas_pre, plafon - st['rk'])
    else:
        rv = -min(kas_pre - kas_min, st['rk'])
    fin = fin0 + rv
    kas = kas_pre + rv
    # kas metode langsung (pemeriksaan terpisah)
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['upah_hb'] - (SD[t][k]['ug'] - st['ug'][k]) +
                  SD[t][k]['bpjs'] - (SD[t][k]['ub'] - st['ubp'][k]) + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    masuk = (sum(neto_c[c] * (1 + PKENA[c] * TPPN) for c in C) - (sum(piut.values()) - sum(st['piut'].values()))
             + (sum(ump.values()) - sum(st['ump'].values()))
             + sum(PRN[t][r]['terima_kas'] for r in RR) + (pemb - FIN[t]['awal'])
             + hasil + pbunga + lain_in + max(F(0), rv) + cair + setor_modal)
    keluar = (beli_b * f_ - (ub - st['ub']) + dasar_lain * f_ - (ul - st['ul']) - (akr - st['akr'])
              + sum(PRN[t][r]['um'] - PRN[t][r]['um0'] for r in RR) + (umpk - st['umpk'])
              + sdm_kas + pesangon + prov_p + PP[t]['bayar'] + capex * f_ + LS[t]['bayar'] + komisi_l1 + alok_bersama
              + bunga_ki + bunga_rk + bunga_stok + angs + setor + pph25 + pph29 + dividen + max(F(0), -rv))
    kas_langsung = st['kas'] + masuk - keluar
    # neraca (K-102)
    fa_h = sum(FA[t][a_]['h'] for a_ in A); fa_ak = sum(FA[t][a_]['ak'] for a_ in A); adp = sum(FA[t][a_]['adp'] for a_ in A)
    ki = st['ki'] + cair - angs; rk = st['rk'] + rv
    sl = st['sl'] + lb - dividen
    akum_oci = st['oci'] + oci
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + pt
    liab = mkl + ki + rk + LS[t]['liab']
    ek = st['modal'] + setor_modal + sl + akum_oci
    R[t] = dict(rev=rev, neto_c=neto_c, pend=pend, hpp_b=hpp_b, layan=layan, idle=idle, rusak=rusak, susut=susut, hapus=hapus,
                pen_akhir=pen_akhir, pen_awal=pen_awal, b_nrv=b_nrv, tolak=tolak, insentif=insentif, klaim_rusak=klaim_rusak,
                hpp=hpp, kirim_l1=kirim_l1, komisi_l1=komisi_l1, promosi=promosi, listing=listing, kirim_e=kirim_e,
                saluran=saluran, khusus=khusus, jual_engine=jual_engine, piut=piut, ckpn=ckpn, ckpn0=sum(st['ckpn'].values()),
                piut0=sum(st['piut'].values()), bck=bck, peny_jual=peny_jual, bj=bj, ga=ga, ga_tot=ga_tot,
                peny_umum=peny_umum, imbal=imbal, alok_bersama=alok_bersama, bu=bu, laba_lepas=laba_lepas, prov_b=prov_b,
                prov_p=prov_p, prov=prov, prov0=st['prov'], lain_in=lain_in, lain=lain, ebit=ebit, peny_tot=peny_tot,
                ebitda=ebit + peny_tot, bunga_ki=bunga_ki, bunga_rk=bunga_rk, bunga_stok=bunga_stok, pbunga=pbunga, keu=keu,
                lsp=lsp, kor=kor, pkp=pkp, pph_ytd=pph_ytd, pph=pph, pt=pt, pt0=st['pt'], b_pt=b_pt, lb=lb, ukur=ukur, oci=oci,
                akum_oci=akum_oci, ppn_k=ppn_k, beli_b=beli_b, pool_tunai=pool_tunai, dasar_lain=dasar_lain, capex=capex,
                ppn_m=ppn_m, setor=setor, ppn_awal=st['ppn'], ppn_akhir=ppn_akhir, pph_awal=st['pph'], pph_akhir=pph_akhir,
                pph25=pph25, pph29=pph29, ub=ub, ul=ul, akr=akr, imb=imb, imb0=st['imb'], pesangon=pesangon,
                pers_bruto=pers_bruto, pers=pers, piut_pr=piut_pr, um_pr=um_pr, ump=ump, umpk=umpk, pemb=pemb,
                thr=thr, bon=bon, ug=ug, ubp=ubp, mka=mka, mkl=mkl, mka0=prev['mka'], mkl0=prev['mkl'], op=op, hasil=hasil,
                inv=inv, cair=cair, angs=angs, setor_modal=setor_modal, dividen=dividen, fin0=fin0, kas_pre=kas_pre, rv=rv,
                fin=fin, kas0=st['kas'], kas=kas, kas_langsung=kas_langsung, masuk=masuk, keluar=keluar, fa_h=fa_h,
                fa_ak=fa_ak, adp=adp, ki=ki, rk=rk, sl=sl, sl0=st['sl'], aset=aset, liab=liab, ek=ek, modal=st['modal'] + setor_modal,
                rou=LS[t]['rou'], liab_sewa=LS[t]['liab'], prepaid=PP[t]['akhir'], ki0=st['ki'], rk0=st['rk'], sdm_kas=sdm_kas,
                kas_min=kas_min)
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, ki=ki, rk=rk, sl=sl,
              ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K}, prov=prov, pt=pt, oci=akum_oci,
              ump=ump, umpk=umpk, modal=st['modal'] + setor_modal)
    prev = dict(mka=mka, mkl=mkl)

# ------------------------------------------------------------------ pemeriksaan sendiri
def periksa():
    out = []
    for t in T:
        x = R[t]
        out.append((t, 'aset - liab - ekuitas', x['aset'] - x['liab'] - x['ek']))
        out.append((t, 'kas tidak langsung - kas langsung', x['kas'] - x['kas_langsung']))
        out.append((t, 'kas awal + arus kas bersih - kas akhir', x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']))
        for p in P:
            v = INV[t][p]
            out.append((t, f'mutasi unit {p}', v['su'] + v['masuk'] - v['jual'] + v['layak'] - v['susut'] - v['hapus'] - v['akhir']))
            out.append((t, f'unit layak = kebutuhan {p}', v['masuk'] - v['butuh']))
            out.append((t, f'saldo Rp = stok akhir x biaya rata-rata {p}', v['ev'] - v['akhir'] * v['avg']))
            out.append((t, f'target stok tercapai {p}', v['akhir'] - v['target']))
            assert v['butuh'] > 0, (t, p)
        out.append((t, 'rabat per produk - rabat per pemasok',
                    sum(INV[t][p]['rabat'] for p in P) - sum(PRN[t][r]['rab'] for r in RR)))
        out.append((t, 'klaim terhitung - komponen',
                    sum(PRN[t][r]['terhitung'] for r in RR) - sum(INV[t][p][k_] for p in P
                        for k_ in ('klaim_rp', 'klaim_rusak', 'insentif', 'komp', 'rabat'))))
        c_ = CO[t]['_']
        out.append((t, 'pool dasar - (alokasi + menganggur)',
                    sum(c_['pool'].values()) - sum(CO[t][p]['ovh_alok'] for p in P) - c_['idle']))
        out.append((t, 'gerak - alokasi gerak', c_['gerak_tot'] - sum(CO[t][p]['ovh_gerak'] for p in P)))
        out.append((t, 'SDM langsung - upah produk', SD[t]['LANGSUNG']['tot'] - sum(CO[t][p]['upah'] for p in P)))
        out.append((t, 'jam awak = jam orang muat dan kirim', sum(SHIP[t][c]['jam'] for c in C) - CAP[t]['jo_s']['muat dan kirim']))
    return out

if __name__ == '__main__':
    for t in T:
        x = R[t]; cap = CAP[t]
        print('==', t, 'IINF', float(IINF[t]), 'hk', cap['hk'], 'L18', {k_: float(v) for k_, v in L18[t].items()})
        for p in P:
            v = INV[t][p]
            print('  ', p, 'jual', round(float(v['jual']), 1), 'retur', round(float(v['uret']), 2), 'target', round(float(v['target']), 1),
                  'beli', round(float(v['beli']), 1), 'akhir', round(float(v['akhir']), 1), 'hp', float(v['hp']),
                  'avg', round(float(v['avg']), 2), 'ev', rnd(v['ev']), 'pen', rnd(v['pen']))
        print(' util', {s: round(float(v), 4) for s, v in cap['util'].items()})
        print(' umax', round(float(cap['umax']), 4), 'ruang', round(float(cap['util_ruang']), 4), 'fs', round(float(cap['fs']), 4),
              'jm', round(float(cap['jm_tot']), 1), 'jo', round(float(cap['jo_tot']), 1), 'awak/unit', round(float(AWAK[t]), 6))
        for c in C:
            s_ = SHIP[t][c]
            print('  ', c, 'unit', round(float(s_['u']), 1), 'trip a/b', round(float(s_['trip_a']), 3), round(float(s_['trip_b']), 3),
                  'kirim', rnd(s_['kirim']), 'saluran', rnd(s_['saluran']), 'khusus', rnd(s_['khusus']), 'neto', rnd(x['neto_c'][c]))
        for r in RR:
            q = PRN[t][r]; print('  ', r, 'terhitung', rnd(q['terhitung']), 'tolak', rnd(q['tolak']), 'piut', rnd(q['piut']))
        print(' SDM', {k: rnd(SD[t][k]['tot']) for k in K}, 'harian', rnd(SD[t]['LANGSUNG']['harian']), 'borong', rnd(SD[t]['LANGSUNG']['borong']))
        print(' pend', rnd(x['pend']), 'hpp', rnd(x['hpp']), '(barang', rnd(x['hpp_b']), 'layan', rnd(x['layan']), 'idle', rnd(x['idle']),
              'nrv', rnd(x['b_nrv']), ') bj', rnd(x['bj']), 'bu', rnd(x['bu']), 'ebit', rnd(x['ebit']), 'keu', rnd(x['keu']), 'lb', rnd(x['lb']))
        print(' kas', rnd(x['kas']), 'op', rnd(x['op']), 'kas_pre', rnd(x['kas_pre']), 'rv', rnd(x['rv']), 'ppn', rnd(x['ppn_akhir']),
              'pph', rnd(x['pph_akhir']), 'aset', rnd(x['aset']), 'liab+ek', rnd(x['liab'] + x['ek']))
    bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
    print('periksa: selisih tidak nol =', bad)
