# Hitung tangan KUNCI OPS-28 (penyusun kunci), langsung dari KEBIJAKAN.md OPS-28 + masukan/ apa adanya.
# Tidak membaca registry/mesin/paket. Presisi penuh (Fraction); pembulatan hanya saat menulis kunci.
# Lapis umum disesuaikan dari skenario_ops31/hitung.py (butir bertanda dibaca ulang);
# bagian B-E (kunjungan salesman, pengiriman berbobot, kapasitas, pembelian, prinsipal, persediaan, pool) ditulis baru.
import csv
from fractions import Fraction as F

OUT = '/home/claude/backtest/OPS-28'
MAS = OUT + '/masukan'

def rd(path): return list(csv.DictReader(open(path, encoding='utf-8')))

# ------------------------------------------------------------------ baca masukan
PER = rd(MAS + '/periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ANG = rd(MAS + '/anggota.csv')
def mem(d): return [r['anggota'] for r in ANG if r['dimensi'] == d]
P, C, RR, S, G, K = mem('p'), mem('c'), mem('r'), mem('s'), mem('g'), mem('k')
A, FAS = mem('a'), mem('f')
SEWA = mem('l')[0]; DEPT = mem('d')[0]
ATR = {(r['dimensi'], r['anggota']): dict(kv.split('=', 1) for kv in r['atribut'].split(';') if kv) for r in ANG}

ISI = {}
for r in rd(MAS + '/isian.csv'):
    v = r['nilai']
    try: v = F(v)
    except (ValueError, ZeroDivisionError): pass
    ISI.setdefault((r['id'], r['indeks']), {})[r['periode']] = v
def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())
def g(id_, t=None, **kw):
    """isian; isian berperiode menimpa '*'; kosong = 0 (K-04)"""
    d = ISI.get((id_, ix(**kw)))
    if not d: return F(0)
    if t in d: return d[t]
    if '*' in d: return d['*']
    return F(0)
def gs(id_, **kw):
    d = ISI.get((id_, ix(**kw)))
    return d.get('*') if d else None
def ada(id_, **kw): return (id_, ix(**kw)) in ISI

SAW = {}
for r in rd(MAS + '/saldo_awal.csv'): SAW[(r['id'], r['indeks'])] = F(r['nilai'])
def sa(id_, **kw): return SAW.get((id_, ix(**kw)), F(0))
TB_AWAL = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}

# ------------------------------------------------------------------ util
def fmt(x, d=2):
    x = F(x)
    s = f"{float(x):,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())
def nxt_i(i): return i + 1 if i < len(T) - 1 else i      # K-03
def mi(ym):
    y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
def nz(a, b): return a / b if b else F(0)                 # pembagi dijaga

# ------------------------------------------------------------------ K-05, K-07, K-08
LIBUR = {t: g('L1.1.HARI_LIBUR', t) for t in T}
HK = {t: DAYS[t] - LIBUR[t] for t in T}
IINF, IUPAH = {}, {}
a_, b_ = F(1), F(1)
for t in T:
    a_ *= (1 + g('L1.1.INFLASI', t)); b_ *= (1 + g('L1.1.NAIK_UPAH', t)); IINF[t] = a_; IUPAH[t] = b_
SKV = {t: g('L1.17.SKEN_VOL', t) for t in T}; SKH = {t: g('L1.17.SKEN_HARGA', t) for t in T}
SKB = {t: g('L1.17.SKEN_BAHAN', t) for t in T}; SKE = {t: g('L1.17.SKEN_ENERGI', t) for t in T}
SKU = {t: g('L1.17.SKEN_UPAH', t) for t in T}

# ------------------------------------------------------------------ B. penjualan (K-10..K-14)
REV = {t: {} for t in T}
EC = {t: {} for t in T}
for t in T:
    for c in C:
        od = g('L3.OPS28.OUTLET_DIKUNJUNGI', t, c=c); ob = g('L3.OPS28.OUTLET_BELANJA', t, c=c)
        EC[t][c] = dict(od=od, ob=ob, ec=nz(ob, od))
    for p in P:
        for c in C:
            od, ec = EC[t][c]['od'], EC[t][c]['ec']
            kpc = g('L3.OPS28.KARTON_PER_CALL', t, p=p, c=c)
            pesan = od * ec * kpc
            tt = g('L3.OPS28.TIDAK_TERKIRIM_PCT', t, p=p, c=c)
            pem = 1 - tt
            v = pesan * pem * (1 + SKV[t])
            h = g('L3.OPS28.HARGA_DAFTAR', t, p=p, c=c) * (1 + SKH[t])
            kot = v * h
            dpct = g('L3.OPS28.DISKON_PELANGGAN', t, p=p, c=c)
            pot = kot * dpct
            ppct = g('L3.OPS28.PROMO_OUTLET', t, p=p, c=c)
            promo = (kot - pot) * ppct
            r1 = g('L3.OPS28.RETUR_ALASAN_1', t, p=p, c=c); r2 = g('L3.OPS28.RETUR_ALASAN_2', t, p=p, c=c)
            r3 = g('L3.OPS28.RETUR_ALASAN_3', t, p=p, c=c)
            rpct = r1 + r2 + r3
            ret = (kot - pot - promo) * rpct
            REV[t][(p, c)] = dict(od=od, ec=ec, kpc=kpc, pesan=pesan, tt=tt, pem=pem, v=v, h=h, kot=kot, dpct=dpct, pot=pot,
                                  ppct=ppct, promo=promo, r1=r1, r2=r2, r3=r3, rpct=rpct, ret=ret,
                                  neto=kot - pot - promo - ret, uret=v * rpct)
JUAL = {t: {p: sum(REV[t][(p, c)]['v'] for c in C) for p in P} for t in T}
KIRIMU = {t: {c: sum(REV[t][(p, c)]['v'] for p in P) for c in C} for t in T}
URET = {t: {p: sum(REV[t][(p, c)]['uret'] for c in C) for p in P} for t in T}
NETO_C = {t: {c: sum(REV[t][(p, c)]['neto'] for p in P) for c in C} for t in T}

# ------------------------------------------------------------------ K-15, K-15a, K-15b
BERAT = {p: g('L3.OPS28.BERAT_UNIT', p=p) for p in P}
SHIP = {t: {} for t in T}
JAU = {}      # jam awak per unit ditangani (K-15b, revisi 10): diisi di bagian C sesudah unit ditangani (K-21)
for t in T:
    for c in C:
        u = KIRIMU[t][c]
        berat = nz(sum(BERAT[p] * REV[t][(p, c)]['v'] for p in P), u)
        kapkg = g('L3.OPS28.KAP_KG_ARMADA', t, c=c)
        muat = nz(kapkg, berat)
        ps = g('L3.OPS28.PORSI_ARMADA_SENDIRI', t, c=c)
        drop = g('L2.E1.UKURAN_DROP', t, c=c)
        titik = nz(u, drop)
        drute = g('L3.OPS28.DROP_RUTE', t, c=c)
        trip_a = nz(titik * ps, drute)
        trip_b = nz(u * ps, muat)
        trip = max(trip_a, trip_b)
        km = trip * g('L3.OPS28.KM_RUTE', t, c=c)
        bbm = km * g('L3.OPS28.BBM_KM', t, c=c) * g('L2.E1.HARGA_BBM', t) * IINF[t] * (1 + SKE[t])
        rawat = km * g('L2.E1.PERAWATAN_KM', t, c=c) * IINF[t]
        tol = trip * g('L3.OPS28.TOL_PER_TRIP', t, c=c)
        jasa = u * (1 - ps) * g('L2.E1.TARIF_ANGKUT', t, c=c)
        saluran = NETO_C[t][c] * g('L2.E1.KOMISI_SALURAN_PCT', t, c=c)
        khusus = g('L2.E1.BEBAN_JUAL_LAIN', t, c=c)
        jam = trip * g('L3.OPS28.JAM_TRIP', t, c=c)
        SHIP[t][c] = dict(u=u, berat=berat, kapkg=kapkg, muat=muat, ps=ps, drop=drop, titik=titik, drute=drute,
                          trip_a=trip_a, trip_b=trip_b, trip=trip, km=km, bbm=bbm, rawat=rawat, tol=tol, jasa=jasa,
                          kirim=bbm + rawat + tol + jasa, saluran=saluran, khusus=khusus, jam=jam)

# ------------------------------------------------------------------ D. pembelian dan persediaan (K-24..K-28d)
RABAT_R = {r: g('L3.OPS28.CAPAI_TARGET', r=r) * g('L3.OPS28.TARIF_RABAT_TARGET', r=r) for r in RR}   # K-27
PORSI_PR = {(p, r): g('L2.E1.PORSI_PRINSIPAL', p=p, r=r) for p in P for r in RR}
INV = {t: {} for t in T}
for p in P:
    su, sv, pen0 = sa('L2.E1.STOK_UNIT', p=p), sa('L2.E1.SALDO_DAGANG', p=p), sa('L2.E1.PENYISIHAN_SALDO', p=p)
    for i, t in enumerate(T):
        jual = JUAL[t][p]; jual_n = JUAL[T[nxt_i(i)]][p]
        uret = URET[t][p]; lpct = g('L3.OPS28.LAYAK_JUAL_PCT', t, p=p)
        layak = uret * lpct; rusak = uret - layak
        susut = su * g('L3.OPS28.SELISIH_OPNAME_PCT', t, p=p)
        hapus = su * g('L3.OPS28.HAPUS_KADALUWARSA', t, p=p)
        lead = g('L3.OPS28.LEAD_TIME_PRINSIPAL', t, p=p); siklus = g('L3.OPS28.SIKLUS_PESAN_SKU', t, p=p)
        pengaman = g('L3.OPS28.HARI_PENGAMAN_DASAR', t, p=p) + g('L3.OPS28.HARI_STOK_TAMBAH', t, p=p)
        hari = lead + siklus + pengaman
        target = jual_n * hari / DAYS[t]
        butuh_raw = jual - layak + hapus + susut + target - su
        butuh = max(F(0), butuh_raw)
        sel_terima = g('L3.OPS28.RUSAK_TERIMA_PCT', t, p=p) + g('L3.OPS28.KURANG_TERIMA_PCT', t, p=p)
        ft = (1 - sel_terima) * (1 - g('L2.E1.SUSUT_PROSES_PCT', t, p=p))
        beli = butuh / ft
        masuk = beli * ft
        klaim_u = beli * sel_terima
        akhir = su + masuk - jual + layak - susut - hapus
        hb = g('L3.OPS28.HARGA_BELI_PRINSIPAL', t, p=p)
        om = g('L2.E1.ONGKOS_MASUK', t, p=p)
        hp = hb * (1 + SKB[t]) + om + g('L2.E1.BIAYA_MASUK_UNIT', t, p=p) + g('L2.E1.BIAYA_PROSES_UNIT', t, p=p)
        beli_rp = beli * hp
        rabat_pct = sum(PORSI_PR[(p, r)] * RABAT_R[r] for r in RR)
        rabat = beli_rp * rabat_pct
        klaim_rp = klaim_u * hp
        komp = su * g('L2.E1.PP_UNIT', t, p=p)
        avg = nz(sv + beli_rp - klaim_rp - rabat - komp, su + masuk)
        hpp = (jual - uret) * avg
        b_rusak = rusak * avg; b_susut = susut * avg; b_hapus = hapus * avg
        ev = sv + beli_rp - klaim_rp - rabat - komp - hpp - b_rusak - b_susut - b_hapus
        usang = g('L3.OPS28.PORSI_UMUR_LAMA', t, p=p); nrv = g('L3.OPS28.NRV_POTONGAN', t, p=p)
        pen = ev * usang * nrv
        insentif = jual * g('L3.OPS28.INSENTIF_TARGET_UNIT', t, p=p)
        klaim_rusak = b_rusak * g('L3.OPS28.KLAIM_RUSAK_DITERIMA', t, p=p)
        INV[t][p] = dict(su=su, sv=sv, jual=jual, jual_n=jual_n, uret=uret, lpct=lpct, layak=layak, rusak=rusak, susut=susut,
                         hapus=hapus, lead=lead, siklus=siklus, pengaman=pengaman, hari=hari, target=target, butuh_raw=butuh_raw,
                         butuh=butuh, sel_terima=sel_terima, ft=ft, beli=beli, masuk=masuk, klaim_u=klaim_u, akhir=akhir,
                         hb=hb, om=om, hp=hp, beli_rp=beli_rp, rabat_pct=rabat_pct, rabat=rabat, klaim_rp=klaim_rp,
                         komp=komp, avg=avg, hpp=hpp, b_rusak=b_rusak, b_susut=b_susut, b_hapus=b_hapus, ev=ev, pen0=pen0,
                         pen=pen, usang=usang, nrv=nrv, insentif=insentif, klaim_rusak=klaim_rusak,
                         dibiayai=g('L2.E1.PORSI_DIBIAYAI', t, p=p),
                         biaya=ev * g('L2.E1.PORSI_DIBIAYAI', t, p=p), ruang=akhir * g('L2.E1.RUANG_UNIT', t, p=p))
        su, sv, pen0 = akhir, ev, pen

# prinsipal (K-28c), pembiayaan (K-28d)
PRN = {t: {} for t in T}
piut_pr = {r: sa('L2.E1.PIUTANG_PRINSIPAL', r=r) for r in RR}; um_pr = {r: sa('L2.E1.UM_PRINSIPAL', r=r) for r in RR}
FIN = {}
pemb = sa('L2.E1.SALDO_PEMBIAYAAN')
for i, t in enumerate(T):
    for r in RR:
        bagi = sum((INV[t][p]['klaim_rp'] + INV[t][p]['klaim_rusak'] + INV[t][p]['insentif'] + INV[t][p]['komp']) * PORSI_PR[(p, r)]
                   for p in P)
        beli_r = sum(INV[t][p]['beli_rp'] * PORSI_PR[(p, r)] for p in P)
        rab = beli_r * RABAT_R[r]
        terhitung = bagi + rab
        tolak = terhitung * g('L3.OPS28.KLAIM_DITOLAK_PCT', t, r=r)
        hari = g('L3.OPS28.HARI_TAGIH', t, r=r)
        piut = (terhitung - tolak) * hari / DAYS[t]
        um = g('L2.E1.UM_PRINSIPAL', t, r=r)
        PRN[t][r] = dict(bagi=bagi, beli_r=beli_r, rab=rab, terhitung=terhitung, tolak=tolak, hari=hari, piut0=piut_pr[r],
                         piut=piut, um0=um_pr[r], um=um, terima_kas=terhitung - tolak - (piut - piut_pr[r]))
        piut_pr[r] = piut; um_pr[r] = um
    saldo = sum(INV[t][p]['biaya'] for p in P)
    FIN[t] = dict(awal=pemb, saldo=saldo, bunga=pemb * g('L2.E1.BUNGA_STOK_PCT', t) / 12)
    pemb = saldo

# ------------------------------------------------------------------ C. kapasitas (K-20..K-23, K-31)
BASIS = {s: gs('L2.E1.BASIS_UPAH', s=s) or ATR[('s', s)].get('L2.E1.BASIS_UPAH') for s in S}
MUAT = 'muat dan kirim'
CAP = {t: {} for t in T}
for t in T:
    hk = HK[t]
    sh = {s: g('L2.E1.SHIFT', t, s=s) for s in S}; js = {s: g('L2.E1.JAM_SHIFT', t, s=s) for s in S}
    li = {s: g('L2.E1.LINI', t, s=s) for s in S}; he = {s: g('L2.E1.HENTI_PCT', t, s=s) for s in S}
    avail = {s: hk * sh[s] * js[s] * li[s] * (1 - he[s]) for s in S}
    kapu = {s: avail[s] * g('L2.E1.KAP_JAM', t, s=s) for s in S}
    ua = {(p, s): INV[t][p]['beli'] * g('L2.E1.BOBOT_MASUK', t, s=s) + JUAL[t][p] * g('L2.E1.BOBOT_KELUAR', t, s=s)
          + URET[t][p] * g('L2.E1.BOBOT_RETUR', t, s=s) for p in P for s in S}
    JAU[t] = nz(sum(SHIP[t][c]['jam'] for c in C), sum(ua[(p, MUAT)] for p in P))   # K-15b
    JMu = {(p, s): g('L2.E1.JAM_MESIN_UNIT', t, p=p, s=s) for p in P for s in S}
    JOu = {(p, s): (JAU[t] if s == MUAT else g('L2.E1.JAM_ORANG_UNIT', t, p=p, s=s)) for p in P for s in S}
    ua_s = {s: sum(ua[(p, s)] for p in P) for s in S}
    jm_s = {s: sum(ua[(p, s)] * JMu[(p, s)] for p in P) for s in S}
    jo_s = {s: sum(ua[(p, s)] * JOu[(p, s)] for p in P) for s in S}
    jm_p = {p: sum(ua[(p, s)] * JMu[(p, s)] for s in S) for p in P}
    jo_p = {p: sum(ua[(p, s)] * JOu[(p, s)] for s in S) for p in P}
    opr = {s: g('L2.E1.ORANG_PER_LINI', t, s=s) * li[s] * sh[s] for s in S}
    jo_av = {s: opr[s] * js[s] * hk for s in S}
    r1 = {s: nz(jm_s[s], avail[s]) for s in S}; r2 = {s: nz(ua_s[s], kapu[s]) for s in S}; r3 = {s: nz(jo_s[s], jo_av[s]) for s in S}
    util = {s: max(r1[s], r2[s], r3[s]) for s in S}
    umax = max(util.values())
    ruang = sum(INV[t][p]['ruang'] for p in P)
    util_ruang = nz(ruang, g('L2.E1.KAP_RUANG', t))
    acuan = max(umax, util_ruang)
    kapn = g('L2.E1.KAP_NORMAL', t)
    fs = min(F(1), acuan / kapn)
    CAP[t] = dict(hk=hk, avail=avail, kapu=kapu, ua=ua, ua_s=ua_s, jm_s=jm_s, jo_s=jo_s, jm_p=jm_p, jo_p=jo_p, opr=opr, jo_av=jo_av,
                  r1=r1, r2=r2, r3=r3, util=util, umax=umax, ruang=ruang, util_ruang=util_ruang, acuan=acuan, kapn=kapn, fs=fs,
                  jm_tot=sum(jm_p.values()), jo_tot=sum(jo_p.values()), JOu=JOu)

# ------------------------------------------------------------------ I, J. aset tetap, sewa, prepaid (K-60..K-65)
AS = {}
for a in A:
    AS[a] = dict(tuj=gs('L1.11.TUJUAN', a=a) or ATR[('a', a)].get('L1.11.TUJUAN'), umur=g('L1.11.UMUR', a=a),
                 sisa=g('L1.11.NILAI_SISA', a=a), tgl=gs('L1.11.TGL', a=a), h0=sa('L1.11.HARGA', a=a), ak0=sa('L1.11.AKUM', a=a),
                 adp0=sa('L1.11.ADP', a=a), siap=gs('L1.11.BULAN_SIAP', a=a), lepas=gs('L1.11.BULAN_LEPAS', a=a))
FA = {t: {} for t in T}
for a in A:
    s_ = AS[a]
    harga, akum, adp = s_['h0'], s_['ak0'], s_['adp0']
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=g('L1.11.CAPEX', t, a=a), peny=F(0),
                 lepas_h=F(0), lepas_ak=F(0), hasil=g('L1.11.HASIL_JUAL', t, a=a), laba=F(0), pindah=F(0))
        adp += d['capex']
        if s_['siap'] == t:
            d['pindah'] = adp; harga += adp; adp = F(0)
        if s_['lepas'] == t:
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum)
            harga, akum = F(0), F(0)
        else:
            start = s_['tgl'] if s_['tgl'] else s_['siap']
            if harga > 0 and start and mi(t) >= mi(start) and mi(t) < mi(start) + int(s_['umur']):
                d['peny'] = (harga - s_['sisa']) / s_['umur']
                akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=s_['tuj'])
        FA[t][a] = d
SEWA_TUJUAN = gs('L1.12.TUJUAN_SEWA', l=SEWA) or ATR[('l', SEWA)].get('L1.12.TUJUAN_SEWA')
SEWA_MULAI = gs('L1.12.MULAI_SEWA', l=SEWA); SEWA_MASA = int(g('L1.12.MASA_SEWA', l=SEWA)); SEWA_DISK = g('L1.12.DISKONTO', l=SEWA)
SEWA_BAYAR0 = g('L1.12.BAYAR_SEWA', SEWA_MULAI, l=SEWA)          # nilai kini memakai pembayaran bulan mulai
rs = SEWA_DISK / 12
PV = SEWA_BAYAR0 * (1 - (1 + rs) ** (-SEWA_MASA)) / rs * (1 + rs)
LS = {}
liab, rou = sa('L1.12.LIAB_SEWA', l=SEWA), sa('L1.12.ROU', l=SEWA)
for t in T:
    d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0))
    if mi(t) >= mi(SEWA_MULAI) and mi(t) < mi(SEWA_MULAI) + SEWA_MASA:
        if t == SEWA_MULAI:
            d['tambah'] = PV; liab += PV; rou += PV
        else:
            d['bunga'] = liab * rs; liab += d['bunga']
        d['bayar'] = g('L1.12.BAYAR_SEWA', t, l=SEWA); liab -= d['bayar']
        d['peny'] = PV / SEWA_MASA; rou -= d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
    LS[t] = d
PP = {}
pre0 = sa('L1.12.PREPAID_SALDO'); pre = pre0
MASA_MANFAAT = int(g('L1.12.MASA_MANFAAT'))
sisa_awal = g('L1.12.SISA_MASA_AWAL')
amort0 = pre0 / (sisa_awal if sisa_awal else MASA_MANFAAT)
sisa_pre0 = pre0
for i, t in enumerate(T):
    a0 = min(amort0, sisa_pre0); sisa_pre0 -= a0
    amort = a0
    for tb in T:
        v = g('L1.12.PREPAID_BAYAR', tb)
        if v and mi(t) >= mi(tb) and mi(t) < mi(tb) + MASA_MANFAAT:
            amort += v / MASA_MANFAAT
    bayar = g('L1.12.PREPAID_BAYAR', t)
    PP[t] = dict(awal=pre, bayar=bayar, amort=amort, akhir=pre + bayar - amort)
    pre = PP[t]['akhir']
def peny_tuj(t, tuj):
    return sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == tuj) + (LS[t]['peny'] if SEWA_TUJUAN == tuj else 0)

# ------------------------------------------------------------------ H. SDM (K-50..K-58)
SALESMAN = sum(g('L3.OPS28.JUMLAH_SALESMAN', c=c) for c in C)       # K-18
SD = {t: {} for t in T}
thr_b = {k: sa('L1.9.UTANG_THR', k=k) for k in K}; bon_b = {k: sa('L1.9.UTANG_BONUS', k=k) for k in K}
for i, t in enumerate(T):
    nmon = int(t[-2:])
    for k in K:
        hc = g('L1.9.HC_DASAR', t, k=k) + (SALESMAN if k == 'JUAL' else g('L1.9.HC_KHUSUS', t, k=k))
        dasar = (g('L1.9.GAJI_POKOK', t, k=k) + g('L1.9.TUNJANGAN', t, k=k)) * IUPAH[t] * (1 + SKU[t])
        gaji = hc * dasar * (1 + g('L1.9.LEMBUR_PCT', t, k=k))
        harian = borong = F(0)
        if k == 'LANGSUNG':   # K-52
            harian = sum(CAP[t]['jo_s'][s] for s in S if BASIS[s] == 'JAM') * g('L1.9.TARIF_JAM_HARIAN', t) * IUPAH[t] * (1 + SKU[t])
            borong = sum(CAP[t]['ua_s'][s] * g('L2.E1.TARIF_BORONG', t, s=s) for s in S if BASIS[s] == 'BORONG') * IUPAH[t] * (1 + SKU[t])
        upah_hb = harian + borong
        thr = hc * dasar * g('L1.9.FAKTOR_THR', t, k=k) / 12
        bon = hc * dasar * g('L1.9.FAKTOR_BONUS', t, k=k) / 12
        def cap_(bid):
            bt = g(bid, t); return min(dasar, bt) if bt else dasar
        kes = hc * cap_('L1.9.BATAS_KES') * g('L1.9.TARIF_KES', t)
        jht = hc * cap_('L1.9.BATAS_JHT') * g('L1.9.TARIF_JHT', t)
        jkk = hc * cap_('L1.9.BATAS_JKK') * g('L1.9.TARIF_JKK', t)
        jkm = hc * cap_('L1.9.BATAS_JKM') * g('L1.9.TARIF_JKM', t)
        jp = hc * cap_('L1.9.BATAS_JP') * g('L1.9.TARIF_JP', t)
        bpjs = kes + jht + jkk + jkm + jp
        thr_aw = thr_b[k]
        thr_bayar = thr_aw + thr if nmon == int(g('L1.9.BULAN_THR', t)) else F(0)
        thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]
        bon_bayar = bon_aw + bon if nmon == int(g('L1.9.BULAN_BONUS', t)) else F(0)
        bon_b[k] = bon_aw + bon - bon_bayar
        tot = gaji + upah_hb + thr + bon + bpjs
        ug = (gaji + upah_hb) * g('L1.9.HARI_BAYAR_GAJI', t) / DAYS[t]
        ub = bpjs * g('L1.9.HARI_BAYAR_BPJS', t) / DAYS[t]
        SD[t][k] = dict(hc=hc, dasar=dasar, gaji=gaji, harian=harian, borong=borong, upah_hb=upah_hb, thr=thr, bon=bon,
                        kes=kes, jht=jht, jkk=jkk, jkm=jkm, jp=jp, bpjs=bpjs, tot=tot, ug=ug, ub=ub, thr_aw=thr_aw,
                        thr_bayar=thr_bayar, thr_ak=thr_b[k], bon_ak=bon_b[k], bon_bayar=bon_bayar)

# ------------------------------------------------------------------ E. pool, alokasi, upah layan (K-29..K-34)
POOL_ID = {'listrik': 'L2.E1.POOL_LISTRIK_DASAR', 'air dan utilitas': 'L2.E1.POOL_AIR_DASAR',
           'pemeliharaan alat': 'L2.E1.POOL_PEML_ALAT_DASAR', 'pemeliharaan bangunan': 'L2.E1.POOL_PEML_BANG_DASAR',
           'keamanan dan kebersihan': 'L2.E1.POOL_KEAMANAN_DASAR', 'mutu dan opname': 'L2.E1.POOL_MUTU_DASAR',
           'asuransi persediaan': 'L2.E1.POOL_ASURANSI_STOK_DASAR'}
POOL_TARIF_ID = {'listrik': 'L2.E1.POOL_LISTRIK_TARIF', 'air dan utilitas': 'L2.E1.POOL_AIR_TARIF',
                 'pemeliharaan alat': 'L2.E1.POOL_PEML_ALAT_TARIF'}
BASIS_POOL = ['jam orang', 'jam orang', 'jam alat', 'jam alat', 'jam alat', 'jam alat', 'luas', 'luas', 'unit terjual', 'luas']
POOL_BASIS = dict(zip(G, BASIS_POOL))     # K-29: urutan pool menentukan basis
G_TUNAI = G[3:]                           # pool 4-10
CO = {t: {} for t in T}
for t in T:
    I = IINF[t]; cap = CAP[t]; pb = g('L2.E1.PORSI_BERSAMA', t)
    pool = {G[0]: SD[t]['TIDAK_LANGSUNG']['tot'] * pb, G[1]: SD[t]['STAF_PABRIK']['tot'] * pb, G[2]: peny_tuj(t, 'PABRIK') * pb}
    for g_ in G_TUNAI:
        pool[g_] = g(POOL_ID[g_], t) * I * ((1 + SKE[t]) if g_ == 'listrik' else 1)
    gerak = {g_: g(POOL_TARIF_ID[g_], t) * cap['jm_tot'] * I * ((1 + SKE[t]) if g_ == 'listrik' else 1) for g_ in POOL_TARIF_ID}
    gerak_tot = sum(gerak.values())
    ovh_gerak = {p: nz(gerak_tot * cap['jm_p'][p], cap['jm_tot']) for p in P}
    bas = {'jam orang': cap['jo_p'], 'jam alat': cap['jm_p'], 'luas': {p: g('L2.E1.LUAS_PRODUK', t, p=p) for p in P},
           'unit terjual': JUAL[t]}
    var = {g_: pool[g_] * g('L2.E1.POOL_VAR_PCT', t, g=g_) for g_ in G}
    tet = {g_: pool[g_] - var[g_] for g_ in G}
    serap = {g_: tet[g_] * cap['fs'] for g_ in G}
    idle = sum(tet[g_] - serap[g_] for g_ in G)
    nobasis = [g_ for g_ in G if sum(bas[POOL_BASIS[g_]].values()) == 0]
    idle += sum(var[g_] + serap[g_] for g_ in nobasis)
    alok = {p: {g_: (F(0) if g_ in nobasis else (var[g_] + serap[g_]) * bas[POOL_BASIS[g_]][p] / sum(bas[POOL_BASIS[g_]].values()))
                for g_ in G} for p in P}
    Lg = SD[t]['LANGSUNG']
    for p in P:
        upah = Lg['tot'] * pb * cap['jo_p'][p] / cap['jo_tot']
        ovh_alok = sum(alok[p].values())
        ovh = ovh_alok + ovh_gerak[p]
        CO[t][p] = dict(upah=upah, alok=alok[p], ovh_alok=ovh_alok, ovh_gerak=ovh_gerak[p], ovh=ovh, layan=upah + ovh)
    CO[t]['_'] = dict(pool=pool, gerak=gerak, gerak_tot=gerak_tot, var=var, tet=tet, serap=serap, idle=idle, bas=bas)

# ------------------------------------------------------------------ laporan
TPPN = g('L1.13.TARIF_PPN'); PMASUK = g('L1.13.PORSI_PPN_MASUKAN'); TPPH = g('L1.13.TARIF_PPH')
PKENA = {c: g('L1.13.PORSI_KENA_PPN', c=c) for c in C}
GA_IDS = ['L1.10.SEWA_KANTOR_DASAR', 'L1.10.UTIL_KANTOR_DASAR', 'L1.10.KOMUNIKASI_DASAR', 'L1.10.ATK_DASAR',
          'L1.10.PERJALANAN_DASAR', 'L1.10.PROFESIONAL_DASAR', 'L1.10.IZIN_DASAR', 'L1.10.ASURANSI_DASAR', 'L1.10.TI_DASAR',
          'L1.10.PEML_KANTOR_DASAR', 'L1.10.REPRESENTASI_DASAR', 'L1.10.SUMBANGAN_DASAR', 'L1.10.BANK_DASAR', 'L1.10.LAIN_UMUM_DASAR']
DEPTS = mem('d')

O = dict(kas=sa('L1.15.KAS'), piutang={c: sa('L1.14.PIUTANG', c=c) for c in C}, ckpn={c: sa('L1.14.CKPN_SALDO', c=c) for c in C},
         dagang={p: sa('L2.E1.SALDO_DAGANG', p=p) for p in P}, penyisihan={p: sa('L2.E1.PENYISIHAN_SALDO', p=p) for p in P},
         piut_pr={r: sa('L2.E1.PIUTANG_PRINSIPAL', r=r) for r in RR}, um_pr={r: sa('L2.E1.UM_PRINSIPAL', r=r) for r in RR},
         pembiayaan=sa('L2.E1.SALDO_PEMBIAYAAN'), um_pelanggan={c: sa('L1.14.UM_PELANGGAN', c=c) for c in C},
         um_pemasok=sa('L1.14.UM_PEMASOK'), pinjaman={f: sa('L1.12.PINJAMAN', f=f) for f in FAS},
         prepaid=sa('L1.12.PREPAID_SALDO'), akrual=sa('L1.12.AKRUAL'), utang_bahan=sa('L1.14.UTANG_BAHAN'),
         utang_lain=sa('L1.14.UTANG_LAIN'), gaji={k: sa('L1.9.UTANG_GAJI', k=k) for k in K}, bpjs={k: sa('L1.9.UTANG_BPJS', k=k) for k in K},
         thr={k: sa('L1.9.UTANG_THR', k=k) for k in K}, bonus={k: sa('L1.9.UTANG_BONUS', k=k) for k in K},
         imbalan=sa('L1.9.LIAB_IMBALAN'), provisi=sa('L1.12.PROVISI'), ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'),
         pt=sa('L1.13.PAJAK_TANGGUHAN_SALDO'), modal=sa('L1.13.MODAL'), akum_oci=sa('L1.13.AKUM_OCI'),
         saldo_laba=sa('L1.13.SALDO_LABA'), talangan=sa('L1.14.PIUTANG_TALANGAN'), pph_final=sa('L1.13.SALDO_PPH_FINAL'))
JENIS = {f: gs('L1.12.JENIS', f=f) or ATR[('f', f)].get('L1.12.JENIS') for f in FAS}
FB = [f for f in FAS if JENIS[f] == 'BERJANGKA']; FR = [f for f in FAS if JENIS[f] == 'REVOLVER'][0]

def bs_open():
    piut = sum(O['piutang'].values()); ck = sum(O['ckpn'].values())
    pers = sum(O['dagang'].values()) - sum(O['penyisihan'].values())
    lain_e = sum(O['piut_pr'].values()) + sum(O['um_pr'].values())
    mka = piut - ck + pers + lain_e + O['talangan'] + O['um_pemasok'] + O['prepaid']
    mkl = (O['utang_bahan'] + O['utang_lain'] + sum(O['um_pelanggan'].values()) + O['akrual'] + sum(O['thr'].values())
           + sum(O['gaji'].values()) + sum(O['bpjs'].values()) + sum(O['bonus'].values()) + O['imbalan']
           + O['pph'] + O['ppn'] + O['pph_final'] + O['provisi'] + O['pembiayaan'])
    fa = sum(AS[a]['h0'] - AS[a]['ak0'] + AS[a]['adp0'] for a in A)
    aset = O['kas'] + mka + fa + sa('L1.12.ROU', l=SEWA) + O['pt']
    liab = mkl + sum(O['pinjaman'].values()) + sa('L1.12.LIAB_SEWA', l=SEWA)
    return dict(mka=mka, mkl=mkl, aset=aset, liab=liab, pers=pers, fa=fa)
OPEN = bs_open()

R = {}
st = dict(kas=O['kas'], piut=dict(O['piutang']), ckpn=dict(O['ckpn']), akr=O['akrual'], ub=O['utang_bahan'], ul=O['utang_lain'],
          imb=O['imbalan'], ppn=O['ppn'], pph=O['pph'], pin={f: O['pinjaman'][f] for f in FAS}, modal=O['modal'],
          ug=dict(O['gaji']), ubp=dict(O['bpjs']), lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0), prov=O['provisi'], pt=O['pt'],
          oci=O['akum_oci'], ump=dict(O['um_pelanggan']), umpk=O['um_pemasok'], sl=O['saldo_laba'])
prev = dict(mka=OPEN['mka'], mkl=OPEN['mkl'])

for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]
    rev = REV[t]; neto_c = NETO_C[t]
    pend = sum(neto_c.values())                                              # K-16 (jasa, internal nol)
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
    promosi = g('L1.8.PROMOSI_DASAR', t) * I
    listing = sum(g('L1.8.LISTING', t, c=c) for c in C)
    kirim_l1 = sum(SHIP[t][c]['u'] * g('L1.8.KIRIM_UNIT', t, c=c) for c in C)          # kosong (K-40)
    komisi_l1 = sum(neto_c[c] * g('L1.8.KOMISI_PCT', t, c=c) for c in C)              # kosong (K-41)
    kirim_e = sum(SHIP[t][c]['kirim'] for c in C); saluran = sum(SHIP[t][c]['saluran'] for c in C)
    khusus = sum(SHIP[t][c]['khusus'] for c in C)
    jual_engine = kirim_e + saluran + khusus
    piut = {c: neto_c[c] * (1 + PKENA[c] * TPPN) * g('L1.14.DSO', t, c=c) / D for c in C}
    ckpn = {c: piut[c] * g('L1.14.CKPN_PCT', t, c=c) for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = peny_tuj(t, 'JUAL')
    bj = kirim_l1 + komisi_l1 + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + jual_engine
    # beban umum (K-45)
    ga = {id_: sum(g(id_, t, d=d) for d in DEPTS) * I for id_ in GA_IDS}
    ga_tot = sum(ga.values())
    peny_umum = peny_tuj(t, 'UMUM')
    imbal = g('L1.9.IMBALAN_KERJA', t)
    bbersama = g('L1.18.BIAYA_BERSAMA', t) * g('L1.18.PORSI_ENTITAS', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + imbal + PP[t]['amort'] + bbersama
    # lain-lain, keuangan (K-100)
    laba_lepas = sum(FA[t][a]['laba'] for a in A)
    prov_b = g('L1.12.PROVISI_BEBAN', t); prov_p = g('L1.12.PROVISI_PAKAI', t)
    lain_in = g('L1.15.LAIN_LAIN', t)
    lain = laba_lepas + lain_in - prov_b
    ebit = pend - hpp - bj - bu + lain
    peny_tot = sum(FA[t][a]['peny'] for a in A) + LS[t]['peny']
    bunga_f = {f: st['pin'][f] * g('L1.12.BUNGA_PCT', t, f=f) / 12 for f in FAS}
    bunga_stok = FIN[t]['bunga']
    pdpt_bunga = g('L1.15.PDPT_BUNGA', t)
    keu = sum(bunga_f.values()) + LS[t]['bunga'] + bunga_stok - pdpt_bunga
    lsp = ebit - keu
    # pajak (K-83..K-87)
    kor = g('L1.13.KOREKSI', t)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += kor
    pkp = st['lsp_ytd'] + st['kor_ytd'] - g('L1.13.RUGI_FISKAL_AWAL', t)
    pph_ytd = max(F(0), pkp) * TPPH
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    pt = g('L1.13.PAJAK_TANGGUHAN_SALDO', t); b_pt = st['pt'] - pt
    lb = lsp - pph - b_pt
    ukur = g('L1.9.UKUR_ULANG', t); oci = -ukur
    # PPN (K-80..K-82)
    ppn_k = sum(neto_c[c] * PKENA[c] for c in C) * TPPN
    beli_b = sum(INV[t][p]['beli_rp'] for p in P)
    pool_tunai = sum(CO[t]['_']['pool'][g_] for g_ in G_TUNAI) + CO[t]['_']['gerak_tot']
    dasar_lain = ga_tot + pool_tunai + kirim_l1 + promosi + listing + jual_engine
    capex = sum(FA[t][a]['capex'] for a in A)
    ppn_m = (beli_b + dasar_lain + capex) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph25 = g('L1.13.PPH25', t); pph29 = g('L1.13.BAYAR_PPH29', t)
    pph_akhir = st['pph'] + pph - pph25 - pph29
    # modal kerja (K-90..K-96)
    f_ = 1 + TPPN * PMASUK
    ub = beli_b * f_ * g('L1.14.DPO_BAHAN', t) / D
    ul = dasar_lain * f_ * g('L1.14.DPO_LAIN', t) / D
    akr = (ga_tot + pool_tunai) * g('L1.12.HARI_AKRUAL', t) / D
    pesangon = g('L1.9.BAYAR_PESANGON', t)
    imb = st['imb'] + imbal - pesangon + ukur
    prov = st['prov'] + prov_b - prov_p
    pers_bruto = sum(INV[t][p]['ev'] for p in P)
    pers = pers_bruto - pen_akhir
    piut_pr = sum(PRN[t][r]['piut'] for r in RR); um_pr = sum(PRN[t][r]['um'] for r in RR)
    ump = {c: g('L1.14.UM_PELANGGAN', t, c=c) for c in C}; umpk = g('L1.14.UM_PEMASOK', t)
    pemb = FIN[t]['saldo']
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    mka = sum(piut.values()) - sum(ckpn.values()) + pers + piut_pr + um_pr + umpk + PP[t]['akhir']
    mkl = (ub + ul + sum(ump.values()) + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + prov + pemb)
    # arus kas (K-103)
    op = lb + peny_tot + b_pt - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl']) - ukur
    hasil = sum(FA[t][a]['hasil'] for a in A)
    inv = hasil - capex
    cair = sum(g('L1.12.CAIR', t, f=f) for f in FB); angs = sum(g('L1.12.ANGSURAN', t, f=f) for f in FB)
    setmod = g('L1.13.SETOR_MODAL', t); div = g('L1.13.DIVIDEN', t)
    fin0 = cair - angs - LS[t]['pokok'] + setmod - div
    kas_pre = st['kas'] + op + inv + fin0
    kmin = g('L1.12.KAS_MIN', t); plafon = g('L1.12.PLAFON', t, f=FR)
    if kas_pre < kmin:
        rv = min(kmin - kas_pre, plafon - st['pin'][FR])
    else:
        rv = -min(kas_pre - kmin, st['pin'][FR])
    fin = fin0 + rv
    kas = kas_pre + rv
    # kas metode langsung (pemeriksaan terpisah)
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['upah_hb'] - (SD[t][k]['ug'] - st['ug'][k]) +
                  SD[t][k]['bpjs'] - (SD[t][k]['ub'] - st['ubp'][k]) + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    masuk = (sum(neto_c[c] * (1 + PKENA[c] * TPPN) for c in C) - (sum(piut.values()) - sum(st['piut'].values()))
             + (sum(ump.values()) - sum(st['ump'].values()))
             + sum(PRN[t][r]['terima_kas'] for r in RR) + (pemb - FIN[t]['awal'])
             + hasil + pdpt_bunga + lain_in + cair + setmod + max(F(0), rv))
    keluar = (beli_b * f_ - (ub - st['ub']) + dasar_lain * f_ - (ul - st['ul']) - (akr - st['akr'])
              + sum(PRN[t][r]['um'] - PRN[t][r]['um0'] for r in RR) + (umpk - st['umpk'])
              + sdm_kas + pesangon + prov_p + PP[t]['bayar'] + capex * f_ + LS[t]['bayar'] + bbersama
              + sum(bunga_f.values()) + bunga_stok + angs + setor + pph25 + pph29 + div + max(F(0), -rv))
    kas_langsung = st['kas'] + masuk - keluar
    # neraca (K-102)
    fa_h = sum(FA[t][a]['h'] for a in A); fa_ak = sum(FA[t][a]['ak'] for a in A); adp = sum(FA[t][a]['adp'] for a in A)
    pin = {f: st['pin'][f] + (g('L1.12.CAIR', t, f=f) - g('L1.12.ANGSURAN', t, f=f) if f in FB else rv) for f in FAS}
    sl = st['sl'] + lb - div
    akum_oci = st['oci'] + oci
    modal = st['modal'] + setmod
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + pt
    liab = mkl + sum(pin.values()) + LS[t]['liab']
    ek = modal + sl + akum_oci
    R[t] = dict(rev=rev, neto_c=neto_c, pend=pend, hpp_b=hpp_b, layan=layan, idle=idle, rusak=rusak, susut=susut, hapus=hapus,
                pen_akhir=pen_akhir, pen_awal=pen_awal, b_nrv=b_nrv, tolak=tolak, insentif=insentif, klaim_rusak=klaim_rusak,
                hpp=hpp, promosi=promosi, listing=listing, kirim_l1=kirim_l1, komisi_l1=komisi_l1, kirim_e=kirim_e,
                saluran=saluran, khusus=khusus, jual_engine=jual_engine, piut=piut, ckpn=ckpn, ckpn0=sum(st['ckpn'].values()),
                piut0=sum(st['piut'].values()), bck=bck, peny_jual=peny_jual, bj=bj, ga=ga, ga_tot=ga_tot,
                peny_umum=peny_umum, imbal=imbal, bbersama=bbersama, bu=bu, laba_lepas=laba_lepas, prov_b=prov_b, prov_p=prov_p,
                prov=prov, prov0=st['prov'], lain_in=lain_in, lain=lain, ebit=ebit, peny_tot=peny_tot, ebitda=ebit + peny_tot,
                bunga_f=bunga_f, bunga_stok=bunga_stok, pdpt_bunga=pdpt_bunga, keu=keu, lsp=lsp, kor=kor, pkp=pkp,
                pph_ytd=pph_ytd, pph=pph, pt=pt, pt0=st['pt'], b_pt=b_pt, lb=lb, ukur=ukur, oci=oci, akum_oci=akum_oci,
                ppn_k=ppn_k, beli_b=beli_b, pool_tunai=pool_tunai, dasar_lain=dasar_lain, capex=capex, ppn_m=ppn_m,
                setor=setor, ppn_awal=st['ppn'], ppn_akhir=ppn_akhir, pph25=pph25, pph29=pph29, pph_awal=st['pph'],
                pph_akhir=pph_akhir, ub=ub, ul=ul, akr=akr, imb=imb, imb0=st['imb'], pesangon=pesangon,
                pers_bruto=pers_bruto, pers=pers, piut_pr=piut_pr, um_pr=um_pr, ump=ump, umpk=umpk, pemb=pemb,
                thr=thr, bon=bon, ug=ug, ubp=ubp, mka=mka, mkl=mkl, mka0=prev['mka'], mkl0=prev['mkl'], op=op, hasil=hasil,
                inv=inv, cair=cair, angs=angs, setmod=setmod, div=div, fin0=fin0, kas_pre=kas_pre, kmin=kmin, rv=rv, fin=fin,
                kas0=st['kas'], kas=kas, kas_langsung=kas_langsung, masuk=masuk, keluar=keluar, fa_h=fa_h, fa_ak=fa_ak,
                adp=adp, pin=pin, pin0=dict(st['pin']), sl=sl, sl0=st['sl'], modal=modal, aset=aset, liab=liab, ek=ek,
                rou=LS[t]['rou'], liab_sewa=LS[t]['liab'], prepaid=PP[t]['akhir'], sdm_kas=sdm_kas)
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, pin=pin, sl=sl,
              ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K}, prov=prov, pt=pt, oci=akum_oci,
              ump=ump, umpk=umpk, modal=modal)
    prev = dict(mka=mka, mkl=mkl)

# ------------------------------------------------------------------ pemeriksaan sendiri
def periksa():
    out = []
    out.append(('2026-12', 'neraca pembuka: aset - liab - ekuitas', OPEN['aset'] - OPEN['liab'] - O['modal'] - O['saldo_laba'] - O['akum_oci']))
    out.append(('2026-12', 'tb_awal berjumlah nol', sum(TB_AWAL.values())))
    for t in T:
        x = R[t]
        out.append((t, 'aset - liab - ekuitas', x['aset'] - x['liab'] - x['ek']))
        out.append((t, 'kas tidak langsung - kas langsung', x['kas'] - x['kas_langsung']))
        out.append((t, 'kas awal + arus kas bersih - kas akhir', x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']))
        for p in P:
            v = INV[t][p]
            out.append((t, f'mutasi unit {p}', v['su'] + v['masuk'] - v['jual'] + v['layak'] - v['susut'] - v['hapus'] - v['akhir']))
            out.append((t, f'unit dibeli = layak + diklaim {p}', v['beli'] - v['masuk'] - v['klaim_u']))
            out.append((t, f'saldo Rp = stok akhir x biaya rata-rata {p}', v['ev'] - v['akhir'] * v['avg']))
            out.append((t, f'mutasi saldo Rp {p}', v['sv'] + v['beli_rp'] - v['klaim_rp'] - v['rabat'] - v['komp'] - v['hpp']
                        - v['b_rusak'] - v['b_susut'] - v['b_hapus'] - v['ev']))
            if v['butuh_raw'] > 0:
                out.append((t, f'target stok tercapai {p}', v['akhir'] - v['target']))
        out.append((t, 'rabat per produk - rabat per prinsipal',
                    sum(INV[t][p]['rabat'] for p in P) - sum(PRN[t][r]['rab'] for r in RR)))
        out.append((t, 'klaim terhitung - komponen',
                    sum(PRN[t][r]['terhitung'] for r in RR) - sum(INV[t][p][k_] for p in P
                        for k_ in ('klaim_rp', 'klaim_rusak', 'insentif', 'komp', 'rabat'))))
        out.append((t, 'jam orang muat dan kirim - jam awak semua trip (K-22)',
                    CAP[t]['jo_s'][MUAT] - sum(SHIP[t][c]['jam'] for c in C)))
        c_ = CO[t]['_']
        out.append((t, 'pool dasar - (alokasi + menganggur)',
                    sum(c_['pool'].values()) - sum(CO[t][p]['ovh_alok'] for p in P) - c_['idle']))
        out.append((t, 'gerak - alokasi gerak', c_['gerak_tot'] - sum(CO[t][p]['ovh_gerak'] for p in P)))
        out.append((t, 'SDM langsung - upah produk', SD[t]['LANGSUNG']['tot'] - sum(CO[t][p]['upah'] for p in P)))
        out.append((t, 'pendapatan = kotor - potongan - promo - retur',
                    x['pend'] - sum(v['kot'] - v['pot'] - v['promo'] - v['ret'] for v in x['rev'].values())))
    return out

if __name__ == '__main__':
    for t in T:
        x = R[t]; cap = CAP[t]
        print('==', t, 'IINF', float(IINF[t]), 'hk', cap['hk'], 'jam awak/unit', round(float(JAU[t]), 6))
        for p in P:
            v = INV[t][p]
            print('  ', p, 'jual', round(float(v['jual']), 2), 'retur', round(float(v['uret']), 2), 'target', round(float(v['target']), 1),
                  'beli', round(float(v['beli']), 1), 'akhir', round(float(v['akhir']), 1), 'hp', float(v['hp']),
                  'avg', round(float(v['avg']), 2), 'ev', rnd(v['ev']), 'butuh_raw', round(float(v['butuh_raw']), 1))
        print(' util', {s: round(float(v), 3) for s, v in cap['util'].items()})
        print(' umax', round(float(cap['umax']), 4), 'ruang', round(float(cap['util_ruang']), 4), 'fs', round(float(cap['fs']), 4))
        for c in C:
            s_ = SHIP[t][c]
            print('  ', c, 'unit', round(float(s_['u']), 2), 'trip a/b', round(float(s_['trip_a']), 3), round(float(s_['trip_b']), 3),
                  'kirim', rnd(s_['kirim']), 'saluran', rnd(s_['saluran']), 'neto', rnd(x['neto_c'][c]))
        print(' pend', rnd(x['pend']), 'hpp', rnd(x['hpp']), 'idle', rnd(x['idle']), 'nrv', rnd(x['b_nrv']), 'bj', rnd(x['bj']),
              'bu', rnd(x['bu']), 'ebit', rnd(x['ebit']), 'lb', rnd(x['lb']))
        print(' kas', rnd(x['kas']), 'rv', rnd(x['rv']), 'ppn', rnd(x['ppn_akhir']), 'pph', rnd(x['pph_akhir']), 'aset', rnd(x['aset']),
              'liab+ek', rnd(x['liab'] + x['ek']))
    bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
    print('periksa: selisih tidak nol =', bad)
