# Hitung tangan KUNCI OPS-35 (penyusun kunci), langsung dari KEBIJAKAN.md OPS-35 dan masukan/ apa adanya.
# Tidak membaca registry/mesin/paket. Presisi penuh (Fraction); pembulatan hanya saat menulis kunci.
# Lapis umum disesuaikan dari skenario_ops31/hitung.py (butir bertanda † dibaca ulang: PPN, PPh, pajak tangguhan bertanda;
# sewa tujuan JUAL; tarif pool air diisi); bagian B-E ditulis baru dari KEBIJAKAN OPS-35.
import csv
from fractions import Fraction as F

OUT = '/home/claude/backtest/OPS-35'
MAS = OUT + '/masukan'

def rd(path): return list(csv.DictReader(open(path, encoding='utf-8')))

PER = rd(MAS + '/periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ANG = rd(MAS + '/anggota.csv')
def mem(d): return [r['anggota'] for r in ANG if r['dimensi'] == d]
P, C, RR, S, G, K, A, FAS = mem('p'), mem('c'), mem('r'), mem('s'), mem('g'), mem('k'), mem('a'), mem('f')
V = mem('v')                       # kosong (K-17)
DEPT = mem('d')[0]
SEWA = mem('l')[0]
assert G == ['SDM tidak langsung', 'staf gudang dan toko', 'penyusutan', 'listrik', 'air dan utilitas', 'pemeliharaan alat',
             'pemeliharaan bangunan', 'keamanan dan kebersihan', 'mutu dan opname', 'asuransi persediaan']

# ------------------------------------------------------------------ pemuat isian
ISI = {}
for r in rd(MAS + '/isian.csv'):
    ISI.setdefault((r['id'], r['indeks']), {})[r['periode']] = r['nilai']
def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())
def raw(id_, t=None, **kw):
    d = ISI.get((id_, ix(**kw)))
    if not d: return None
    if t is not None and t in d: return d[t]
    return d.get('*')
def g(id_, t=None, **kw):
    v = raw(id_, t, **kw)
    if v is None or v == '': return F(0)
    return F(v)
def gs(id_, t=None, **kw):
    v = raw(id_, t, **kw)
    return v if v else None
SA = {}
for r in rd(MAS + '/saldo_awal.csv'):
    SA[(r['id'], r['indeks'])] = F(r['nilai'])
def sa(id_, **kw): return SA.get((id_, ix(**kw)), F(0))
TB_AWAL = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}

# ------------------------------------------------------------------ util
def ti(t): return T.index(t)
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
def sdiv(a, b): return F(a) / b if b else F(0)

# ------------------------------------------------------------------ kalender, indeks, skenario (K-05, K-07, K-08)
LIBUR = {t: g('L1.1.HARI_LIBUR', t) for t in T}
HK = {t: DAYS[t] - LIBUR[t] for t in T}
IINF, IUPAH = {}, {}
a_, b_ = F(1), F(1)
for t in T:
    a_ *= 1 + g('L1.1.INFLASI', t); b_ *= 1 + g('L1.1.NAIK_UPAH', t); IINF[t] = a_; IUPAH[t] = b_
SK_VOL = {t: g('L1.17.SKEN_VOL', t) for t in T}
SK_HRG = {t: g('L1.17.SKEN_HARGA', t) for t in T}
SK_BHN = {t: g('L1.17.SKEN_BAHAN', t) for t in T}
SK_ENG = {t: g('L1.17.SKEN_ENERGI', t) for t in T}
SK_UPH = {t: g('L1.17.SKEN_UPAH', t) for t in T}
KURS = {t: g('L1.1.KURS', t) for t in T}
KURS_PEN = g('L3.OPS35.KURS_PENAWARAN')

# ------------------------------------------------------------------ penjualan (K-10..K-14)
LANDED = {t: {p: g('L3.OPS35.HARGA_USD_PEMASOK', t, p=p) * g('L3.OPS35.KURS_PENAWARAN', t) * (1 + g('L3.OPS35.BEA_PUNGUTAN_PCT', t, p=p))
                 + g('L3.OPS35.FREIGHT_UNIT', t, p=p) + g('L3.OPS35.PPJK_UNIT', t, p=p) for p in P} for t in T}
REV = {t: {} for t in T}
for t in T:
    for p in P:
        for c in C:
            rfq = g('L3.OPS35.UNIT_RFQ', t, p=p, c=c); hit = g('L3.OPS35.HIT_RATE', t, c=c)
            pesan = rfq * hit
            pstok = g('L3.OPS35.PEMENUHAN_STOK', t, p=p); tahan = g('L3.OPS35.PORSI_TAHAN_KREDIT', t, c=c)
            pem = pstok * (1 - tahan)
            v = pesan * pem * (1 + SK_VOL[t])
            mk = g('L3.OPS35.MARKUP_TARGET', t, c=c)
            hdasar = LANDED[t][p] * (1 + mk)
            h = hdasar * (1 + SK_HRG[t])
            kot = v * h
            dpct = g('L3.OPS35.DISKON_PO', t, p=p, c=c)
            pot = kot * dpct
            ppct = g('L2.E1.PROMO_PCT', t, p=p, c=c)
            promo = (kot - pot) * ppct
            rpct = g('L2.E1.RETUR_PCT', t, p=p, c=c)
            ret = (kot - pot - promo) * rpct
            REV[t][(p, c)] = dict(rfq=rfq, hit=hit, pesan=pesan, pstok=pstok, tahan=tahan, pem=pem, v=v, mk=mk, hdasar=hdasar, h=h,
                                  kot=kot, dpct=dpct, pot=pot, ppct=ppct, promo=promo, rpct=rpct, ret=ret,
                                  neto=kot - pot - promo - ret, uret=v * rpct)
JUAL = {t: {p: sum(REV[t][(p, c)]['v'] for c in C) for p in P} for t in T}
KIRIMU = {t: {c: sum(REV[t][(p, c)]['v'] for p in P) for c in C} for t in T}
URET = {t: {p: sum(REV[t][(p, c)]['uret'] for c in C) for p in P} for t in T}
NETO_C = {t: {c: sum(REV[t][(p, c)]['neto'] for p in P) for c in C} for t in T}

# ------------------------------------------------------------------ biaya saluran, khusus, pengiriman, jam awak (K-15, K-15a, K-15b)
SHIP = {t: {} for t in T}
JAWAK = {}
for t in T:
    for c in C:
        u = KIRIMU[t][c]; ps = g('L3.OPS35.PORSI_ARMADA_SENDIRI', t, c=c)
        drop = g('L2.E1.UKURAN_DROP', t, c=c); dr = g('L3.OPS35.DROP_RUTE', t, c=c); kap = g('L2.E1.KAP_MUAT', t, c=c)
        titik = sdiv(u, drop)
        trip_a = sdiv(titik * ps, dr)
        trip_b = sdiv(u * ps, kap)
        trip = max(trip_a, trip_b)
        kmr = g('L3.OPS35.KM_RUTE', t, c=c); lkm = g('L3.OPS35.BBM_KM', t, c=c); hbbm = g('L2.E1.HARGA_BBM', t)
        prw = g('L2.E1.PERAWATAN_KM', t, c=c); tolr = g('L3.OPS35.TOL_PER_TRIP', t, c=c); tarif = g('L2.E1.TARIF_ANGKUT', t, c=c)
        km = trip * kmr
        bbm = km * lkm * hbbm * IINF[t] * (1 + SK_ENG[t])
        rawat = km * prw * IINF[t]
        tol = trip * tolr
        jasa = u * (1 - ps) * tarif
        kom = g('L2.E1.KOMISI_SALURAN_PCT', t, c=c)
        saluran = NETO_C[t][c] * kom
        khusus = g('L2.E1.BEBAN_JUAL_LAIN', t, c=c)
        jtrip = g('L3.OPS35.JAM_TRIP', t, c=c)
        SHIP[t][c] = dict(u=u, ps=ps, drop=drop, dr=dr, kap=kap, titik=titik, trip_a=trip_a, trip_b=trip_b, trip=trip, kmr=kmr, km=km,
                          lkm=lkm, hbbm=hbbm, prw=prw, tolr=tolr, tarif=tarif, bbm=bbm, rawat=rawat, tol=tol, jasa=jasa,
                          kirim=bbm + rawat + tol + jasa, kom=kom, saluran=saluran, khusus=khusus, jtrip=jtrip, jam=trip * jtrip)
    JAWAK[t] = sdiv(sum(SHIP[t][c]['jam'] for c in C), sum(KIRIMU[t].values()))

# ------------------------------------------------------------------ pembelian dan persediaan (K-24..K-28d)
INV = {t: {} for t in T}
for p in P:
    su, sv, pen0 = sa('L2.E1.STOK_UNIT', p=p), sa('L2.E1.SALDO_DAGANG', p=p), sa('L2.E1.PENYISIHAN_SALDO', p=p)
    for i, t in enumerate(T):
        D = DAYS[t]
        jual = JUAL[t][p]; jual_n = JUAL[T[nxt_i(i)]][p]
        uret = URET[t][p]; lpct = g('L2.E1.LAYAK_PCT', t, p=p); layak = uret * lpct; rusak = uret - layak
        opn = g('L3.OPS35.SELISIH_OPNAME_PCT', t, p=p); hps = g('L2.E1.HAPUS_PCT', t, p=p)
        susut = su * opn; hapus = su * hps
        lead = g('L3.OPS35.LEAD_TIME_PRINSIPAL', t, p=p); siklus = g('L3.OPS35.SIKLUS_PESAN_SKU', t, p=p)
        pdasar = g('L3.OPS35.HARI_PENGAMAN_DASAR', t, p=p); ptambah = g('L3.OPS35.HARI_STOK_TAMBAH', t, p=p)
        pengaman = pdasar + ptambah
        hari = lead + siklus + pengaman
        target = jual_n * hari / D
        butuh = max(F(0), jual - layak + hapus + susut + target - su)
        rt = g('L3.OPS35.RUSAK_TERIMA_PCT', t, p=p); kt = g('L3.OPS35.KURANG_TERIMA_PCT', t, p=p)
        sel_terima = rt + kt
        ft = 1 - sel_terima
        beli = butuh / ft
        masuk = beli * ft
        klaim_u = beli * sel_terima
        akhir = su + masuk - jual + layak - susut - hapus
        usd = g('L3.OPS35.HARGA_USD_PEMASOK', t, p=p); bea = g('L3.OPS35.BEA_PUNGUTAN_PCT', t, p=p)
        frt = g('L3.OPS35.FREIGHT_UNIT', t, p=p); ppjk = g('L3.OPS35.PPJK_UNIT', t, p=p)
        hb = usd * KURS[t] * (1 + bea)
        hp = hb * (1 + SK_BHN[t]) + frt + ppjk                               # K-26
        beli_rp = beli * hp
        rabat_pct = sum(g('L2.E1.PORSI_PRINSIPAL', t, p=p, r=r) * g('L3.OPS35.RABAT_PRINSIPAL_PCT', t, r=r) for r in RR)
        rabat = beli_rp * rabat_pct
        klaim_rp = klaim_u * hp
        ppu = g('L2.E1.PP_UNIT', t, p=p)
        komp = su * ppu
        den = su + masuk
        avg = sdiv(sv + beli_rp - klaim_rp - rabat - komp, den)               # K-28
        hpp = (jual - uret) * avg
        b_rusak = rusak * avg; b_susut = susut * avg; b_hapus = hapus * avg
        ev = sv + beli_rp - klaim_rp - rabat - komp - hpp - b_rusak - b_susut - b_hapus
        usang = g('L3.OPS35.PORSI_UMUR_LAMA', t, p=p); nrv = g('L3.OPS35.NRV_POTONGAN', t, p=p)
        pen = ev * usang * nrv                                               # K-28a
        ins_u = g('L2.E1.INSENTIF_UNIT', t, p=p); krp = g('L2.E1.KLAIM_RUSAK_PCT', t, p=p)
        insentif = jual * ins_u                                              # K-28b
        klaim_rusak = b_rusak * krp
        dib = g('L3.OPS35.PORSI_STOK_DIBIAYAI', t, p=p)
        ruang_u = g('L2.E1.RUANG_UNIT', t, p=p)
        INV[t][p] = dict(su=su, sv=sv, jual=jual, jual_n=jual_n, uret=uret, lpct=lpct, layak=layak, rusak=rusak, opn=opn, hps=hps,
                         susut=susut, hapus=hapus, lead=lead, siklus=siklus, pdasar=pdasar, ptambah=ptambah, pengaman=pengaman,
                         hari=hari, target=target, butuh=butuh, rt=rt, kt=kt, sel_terima=sel_terima, ft=ft, beli=beli, masuk=masuk,
                         klaim_u=klaim_u, akhir=akhir, usd=usd, bea=bea, frt=frt, ppjk=ppjk, hb=hb, hp=hp, beli_rp=beli_rp,
                         rabat_pct=rabat_pct, rabat=rabat, klaim_rp=klaim_rp, ppu=ppu, komp=komp, avg=avg, hpp=hpp, b_rusak=b_rusak,
                         b_susut=b_susut, b_hapus=b_hapus, ev=ev, usang=usang, nrv=nrv, pen0=pen0, pen=pen, ins_u=ins_u, krp=krp,
                         insentif=insentif, klaim_rusak=klaim_rusak, dib=dib, biaya=ev * dib, ruang_u=ruang_u, ruang=akhir * ruang_u)
        su, sv, pen0 = akhir, ev, pen

# pemasok (K-28c), pembiayaan (K-28d)
PRN = {t: {} for t in T}
piut_pr = {r: sa('L2.E1.PIUTANG_PRINSIPAL', r=r) for r in RR}; um_pr = {r: sa('L2.E1.UM_PRINSIPAL', r=r) for r in RR}
FIN = {}
pemb = sa('L2.E1.SALDO_PEMBIAYAAN')
for i, t in enumerate(T):
    for r in RR:
        porsi = {p: g('L2.E1.PORSI_PRINSIPAL', t, p=p, r=r) for p in P}
        bagi = sum((INV[t][p]['klaim_rp'] + INV[t][p]['klaim_rusak'] + INV[t][p]['insentif'] + INV[t][p]['komp']) * porsi[p] for p in P)
        beli_r = sum(INV[t][p]['beli_rp'] * porsi[p] for p in P)
        rpct = g('L3.OPS35.RABAT_PRINSIPAL_PCT', t, r=r)
        rab = beli_r * rpct
        terhitung = bagi + rab
        tpct = g('L2.E1.TOLAK_PCT', t, r=r); hari = g('L2.E1.HARI_TAGIH_KLAIM', t, r=r)
        tolak = terhitung * tpct
        piut = (terhitung - tolak) * hari / DAYS[t]
        um = g('L3.OPS35.UANG_MUKA_PEMASOK', t, r=r)
        PRN[t][r] = dict(porsi=porsi, bagi=bagi, beli_r=beli_r, rpct=rpct, rab=rab, terhitung=terhitung, tpct=tpct, tolak=tolak, hari=hari,
                         piut0=piut_pr[r], piut=piut, um0=um_pr[r], um=um, terima_kas=terhitung - tolak - (piut - piut_pr[r]))
        piut_pr[r] = piut; um_pr[r] = um
    saldo = sum(INV[t][p]['biaya'] for p in P)
    bpct = g('L3.OPS35.BUNGA_MODAL_KERJA', t)
    FIN[t] = dict(awal=pemb, saldo=saldo, bpct=bpct, bunga=pemb * bpct / 12)
    pemb = saldo

# ------------------------------------------------------------------ kapasitas (K-20..K-23, K-31)
BASIS = {s: gs('L2.E1.BASIS_UPAH', None, s=s) for s in S}
CAP = {t: {} for t in T}
for t in T:
    hk = HK[t]
    sh = {s: g('L2.E1.SHIFT', t, s=s) for s in S}; js = {s: g('L2.E1.JAM_SHIFT', t, s=s) for s in S}
    ln = {s: g('L2.E1.LINI', t, s=s) for s in S}; ht = {s: g('L2.E1.HENTI_PCT', t, s=s) for s in S}
    kj = {s: g('L2.E1.KAP_JAM', t, s=s) for s in S}; ol = {s: g('L2.E1.ORANG_PER_LINI', t, s=s) for s in S}
    avail = {s: hk * sh[s] * js[s] * ln[s] * (1 - ht[s]) for s in S}
    kapu = {s: avail[s] * kj[s] for s in S}
    bm = {s: g('L2.E1.BOBOT_MASUK', t, s=s) for s in S}; bk = {s: g('L2.E1.BOBOT_KELUAR', t, s=s) for s in S}
    br = {s: g('L2.E1.BOBOT_RETUR', t, s=s) for s in S}
    ua = {(p, s): INV[t][p]['beli'] * bm[s] + JUAL[t][p] * bk[s] + URET[t][p] * br[s] for p in P for s in S}
    ua_s = {s: sum(ua[(p, s)] for p in P) for s in S}
    JM = {(p, s): g('L2.E1.JAM_MESIN_UNIT', t, p=p, s=s) for p in P for s in S}
    JO = {(p, s): (JAWAK[t] if s == 'muat dan kirim' else g('L2.E1.JAM_ORANG_UNIT', t, p=p, s=s)) for p in P for s in S}
    jm_s = {s: sum(ua[(p, s)] * JM[(p, s)] for p in P) for s in S}
    jo_s = {s: sum(ua[(p, s)] * JO[(p, s)] for p in P) for s in S}
    jm_p = {p: sum(ua[(p, s)] * JM[(p, s)] for s in S) for p in P}
    jo_p = {p: sum(ua[(p, s)] * JO[(p, s)] for s in S) for p in P}
    opr = {s: ol[s] * ln[s] * sh[s] for s in S}
    jo_av = {s: opr[s] * js[s] * hk for s in S}
    r1 = {s: sdiv(jm_s[s], avail[s]) for s in S}; r2 = {s: sdiv(ua_s[s], kapu[s]) for s in S}; r3 = {s: sdiv(jo_s[s], jo_av[s]) for s in S}
    util = {s: max(r1[s], r2[s], r3[s]) for s in S}
    umax = max(util.values())
    ruang = sum(INV[t][p]['ruang'] for p in P)
    kr_ = g('L2.E1.KAP_RUANG', t)
    util_ruang = sdiv(ruang, kr_)
    acuan = max(umax, util_ruang)
    kapn = g('L2.E1.KAP_NORMAL', t)
    fs = min(F(1), acuan / kapn)
    CAP[t] = dict(hk=hk, sh=sh, js=js, ln=ln, ht=ht, kj=kj, ol=ol, avail=avail, kapu=kapu, bm=bm, bk=bk, br=br, ua=ua, ua_s=ua_s, JM=JM, JO=JO,
                  jm_s=jm_s, jo_s=jo_s, jm_p=jm_p, jo_p=jo_p, opr=opr, jo_av=jo_av, r1=r1, r2=r2, r3=r3, util=util, umax=umax,
                  ruang=ruang, kap_ruang=kr_, util_ruang=util_ruang, acuan=acuan, kapn=kapn, fs=fs,
                  jm_tot=sum(jm_p.values()), jo_tot=sum(jo_p.values()))

# ------------------------------------------------------------------ aset tetap, sewa, prepaid (K-60..K-65)
AS = {}
for a in A:
    AS[a] = dict(tuj=gs('L1.11.TUJUAN', None, a=a), umur=g('L1.11.UMUR', None, a=a), sisa=g('L1.11.NILAI_SISA', None, a=a),
                 tgl=gs('L1.11.TGL', None, a=a), h0=sa('L1.11.HARGA', a=a), ak0=sa('L1.11.AKUM', a=a), adp0=sa('L1.11.ADP', a=a),
                 siap=gs('L1.11.BULAN_SIAP', None, a=a), lepas=gs('L1.11.BULAN_LEPAS', None, a=a))
    assert AS[a]['h0'] == g('L1.11.HARGA_AWAL', None, a=a) and AS[a]['ak0'] == g('L1.11.AKUM_AWAL', None, a=a), a
FA = {t: {} for t in T}
for a in A:
    z = AS[a]
    harga, akum, adp = z['h0'], z['ak0'], z['adp0']
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=g('L1.11.CAPEX', t, a=a), peny=F(0),
                 lepas_h=F(0), lepas_ak=F(0), hasil=F(0), laba=F(0), pindah=F(0))
        adp += d['capex']
        if z['siap'] == t:
            d['pindah'] = adp; harga += adp; adp = F(0)
        if z['lepas'] == t:
            d['hasil'] = g('L1.11.HASIL_JUAL', t, a=a)
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum)
            harga, akum = F(0), F(0)
        else:
            start = z['tgl'] if z['tgl'] else z['siap']
            if harga > 0 and start and mi(t) >= mi(start) and mi(t) < mi(start) + int(z['umur']):
                d['peny'] = (harga - z['sisa']) / z['umur']
                akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=z['tuj'])
        FA[t][a] = d
SEWA_TUJUAN = gs('L1.12.TUJUAN_SEWA', None, l=SEWA); SEWA_MULAI = gs('L1.12.MULAI_SEWA', None, l=SEWA)
SEWA_MASA = int(g('L1.12.MASA_SEWA', None, l=SEWA)); SEWA_DISK = g('L1.12.DISKONTO', None, l=SEWA)
SEWA_BAYAR0 = g('L1.12.BAYAR_SEWA', SEWA_MULAI, l=SEWA)
rs = SEWA_DISK / 12
PV = SEWA_BAYAR0 * (1 - (1 + rs) ** (-SEWA_MASA)) / rs * (1 + rs)          # anuitas di muka
LS = {}
liab, rou = sa('L1.12.LIAB_SEWA', l=SEWA), sa('L1.12.ROU', l=SEWA)
for t in T:
    d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0))
    if mi(t) >= mi(SEWA_MULAI) and mi(t) < mi(SEWA_MULAI) + SEWA_MASA:
        d['bunga'] = liab * rs
        if t == SEWA_MULAI:
            d['tambah'] = PV; rou += PV
        d['bayar'] = g('L1.12.BAYAR_SEWA', t, l=SEWA)
        liab = liab + d['tambah'] + d['bunga'] - d['bayar']
        d['peny'] = PV / SEWA_MASA; rou -= d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
    LS[t] = d
PP = {}
PRE0 = sa('L1.12.PREPAID_SALDO'); MASA_MANFAAT = int(g('L1.12.MASA_MANFAAT')); SISA_AWAL = g('L1.12.SISA_MASA_AWAL')
pre = PRE0; sisa0 = PRE0
for i, t in enumerate(T):
    am0 = min(sisa0, PRE0 / (SISA_AWAL if SISA_AWAL else MASA_MANFAAT)); sisa0 -= am0
    amort = am0
    for tb in T:
        v = g('L1.12.PREPAID_BAYAR', tb)
        if v and tb in ISI.get(('L1.12.PREPAID_BAYAR', ''), {}) and mi(t) >= mi(tb) and mi(t) < mi(tb) + MASA_MANFAAT:
            amort += v / MASA_MANFAAT
    bayar = g('L1.12.PREPAID_BAYAR', t) if t in ISI.get(('L1.12.PREPAID_BAYAR', ''), {}) else F(0)
    PP[t] = dict(awal=pre, bayar=bayar, am0=am0, amort=amort, akhir=pre + bayar - amort)
    pre = PP[t]['akhir']
def peny_tuj(t, tuj):
    return sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == tuj) + (LS[t]['peny'] if SEWA_TUJUAN == tuj else 0)

# ------------------------------------------------------------------ SDM (K-50..K-58)
SD = {t: {} for t in T}
thr_b = {k: sa('L1.9.UTANG_THR', k=k) for k in K}; bon_b = {k: sa('L1.9.UTANG_BONUS', k=k) for k in K}
for i, t in enumerate(T):
    nmon = int(t[-2:])
    TKES, BKES = g('L1.9.TARIF_KES', t), g('L1.9.BATAS_KES', t)
    TJHT, BJHT = g('L1.9.TARIF_JHT', t), g('L1.9.BATAS_JHT', t)
    TJKK, BJKK = g('L1.9.TARIF_JKK', t), g('L1.9.BATAS_JKK', t)
    TJKM, BJKM = g('L1.9.TARIF_JKM', t), g('L1.9.BATAS_JKM', t)
    TJP, BJP = g('L1.9.TARIF_JP', t), g('L1.9.BATAS_JP', t)
    def cap_(x, b): return min(x, b) if b else x
    HBG, HBB = g('L1.9.HARI_BAYAR_GAJI', t), g('L1.9.HARI_BAYAR_BPJS', t)
    BTHR, BBON = int(g('L1.9.BULAN_THR', t)), int(g('L1.9.BULAN_BONUS', t))
    TJAM = g('L1.9.TARIF_JAM_HARIAN', t)
    for k in K:
        hc = g('L1.9.HC_DASAR', t, k=k) + g('L1.9.HC_KHUSUS', t, k=k)
        gp, tj = g('L1.9.GAJI_POKOK', t, k=k), g('L1.9.TUNJANGAN', t, k=k)
        dasar = (gp + tj) * IUPAH[t] * (1 + SK_UPH[t])
        lem = g('L1.9.LEMBUR_PCT', t, k=k)
        gaji = hc * dasar * (1 + lem)
        harian = borong = F(0)
        if k == 'LANGSUNG':   # K-52
            harian = sum(CAP[t]['jo_s'][s] for s in S if BASIS[s] == 'JAM') * TJAM * IUPAH[t] * (1 + SK_UPH[t])
            borong = sum(CAP[t]['ua_s'][s] * g('L2.E1.TARIF_BORONG', t, s=s) for s in S if BASIS[s] == 'BORONG') * IUPAH[t] * (1 + SK_UPH[t])
        upah_hb = harian + borong
        fthr, fbon = g('L1.9.FAKTOR_THR', t, k=k), g('L1.9.FAKTOR_BONUS', t, k=k)
        thr = hc * dasar * fthr / 12
        bon = hc * dasar * fbon / 12
        kes = hc * cap_(dasar, BKES) * TKES
        jht = hc * cap_(dasar, BJHT) * TJHT; jkk = hc * cap_(dasar, BJKK) * TJKK; jkm = hc * cap_(dasar, BJKM) * TJKM
        jp = hc * cap_(dasar, BJP) * TJP
        bpjs = kes + jht + jkk + jkm + jp
        thr_aw = thr_b[k]
        thr_bayar = thr_aw + thr if nmon == BTHR else F(0)
        thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]
        bon_bayar = bon_aw + bon if nmon == BBON else F(0)
        bon_b[k] = bon_aw + bon - bon_bayar
        tot = gaji + upah_hb + thr + bon + bpjs
        ug = (gaji + upah_hb) * HBG / DAYS[t]
        ub = bpjs * HBB / DAYS[t]
        SD[t][k] = dict(hc=hc, gp=gp, tj=tj, lem=lem, dasar=dasar, gaji=gaji, harian=harian, borong=borong, upah_hb=upah_hb, thr=thr, bon=bon,
                        kes=kes, jht=jht, jkk=jkk, jkm=jkm, jp=jp, bpjs=bpjs, tot=tot, ug=ug, ub=ub, thr_aw=thr_aw,
                        thr_bayar=thr_bayar, thr_ak=thr_b[k], bon_ak=bon_b[k], bon_bayar=bon_bayar)

# ------------------------------------------------------------------ pool, alokasi, upah layan (K-29..K-34)
POOL_ID = {'listrik': 'L2.E1.POOL_LISTRIK_DASAR', 'air dan utilitas': 'L2.E1.POOL_AIR_DASAR',
           'pemeliharaan alat': 'L2.E1.POOL_PEML_ALAT_DASAR', 'pemeliharaan bangunan': 'L2.E1.POOL_PEML_BANG_DASAR',
           'keamanan dan kebersihan': 'L2.E1.POOL_KEAMANAN_DASAR', 'mutu dan opname': 'L2.E1.POOL_MUTU_DASAR',
           'asuransi persediaan': 'L2.E1.POOL_ASURANSI_STOK_DASAR'}
POOL_TARIF_ID = {'listrik': 'L2.E1.POOL_LISTRIK_TARIF', 'air dan utilitas': 'L2.E1.POOL_AIR_TARIF',
                 'pemeliharaan alat': 'L2.E1.POOL_PEML_ALAT_TARIF'}
POOL_BASIS = dict(zip(G, ['jam orang', 'jam orang', 'jam alat', 'jam alat', 'jam alat', 'jam alat', 'luas', 'luas', 'unit terjual', 'luas']))
CO = {t: {} for t in T}
for t in T:
    I = IINF[t]; cap = CAP[t]; pb = g('L2.E1.PORSI_BERSAMA', t)
    pool = {G[0]: SD[t]['TIDAK_LANGSUNG']['tot'] * pb, G[1]: SD[t]['STAF_PABRIK']['tot'] * pb, G[2]: peny_tuj(t, 'PABRIK') * pb}
    for g_, id_ in POOL_ID.items():
        pool[g_] = g(id_, t) * I * ((1 + SK_ENG[t]) if g_ == 'listrik' else 1)
    gerak = {g_: g(id_, t) * cap['jm_tot'] * I * ((1 + SK_ENG[t]) if g_ == 'listrik' else 1) for g_, id_ in POOL_TARIF_ID.items()}
    gerak_tot = sum(gerak.values())
    ovh_gerak = {p: sdiv(gerak_tot * cap['jm_p'][p], cap['jm_tot']) for p in P}
    luas = {p: g('L2.E1.LUAS_PRODUK', t, p=p) for p in P}
    bas = {'jam orang': cap['jo_p'], 'jam alat': cap['jm_p'], 'luas': luas, 'unit terjual': JUAL[t]}
    vpct = {g_: g('L2.E1.POOL_VAR_PCT', t, g=g_) for g_ in G}
    var = {g_: pool[g_] * vpct[g_] for g_ in G}
    tet = {g_: pool[g_] - var[g_] for g_ in G}
    serap = {g_: tet[g_] * cap['fs'] for g_ in G}
    nolbas = {g_: sum(bas[POOL_BASIS[g_]].values()) == 0 for g_ in G}
    idle = sum(tet[g_] - serap[g_] for g_ in G) + sum(var[g_] + serap[g_] for g_ in G if nolbas[g_])
    alok = {p: {g_: (F(0) if nolbas[g_] else (var[g_] + serap[g_]) * bas[POOL_BASIS[g_]][p] / sum(bas[POOL_BASIS[g_]].values())) for g_ in G} for p in P}
    Lg = SD[t]['LANGSUNG']
    for p in P:
        upah = Lg['tot'] * pb * cap['jo_p'][p] / cap['jo_tot']
        ovh_alok = sum(alok[p].values())
        ovh = ovh_alok + ovh_gerak[p]
        CO[t][p] = dict(upah=upah, alok=alok[p], ovh_alok=ovh_alok, ovh_gerak=ovh_gerak[p], ovh=ovh, layan=upah + ovh)
    CO[t]['_'] = dict(pool=pool, gerak=gerak, gerak_tot=gerak_tot, var=var, tet=tet, serap=serap, idle=idle, bas=bas, vpct=vpct, luas=luas, pb=pb)

# ------------------------------------------------------------------ laporan
GA_IDS = ['L1.10.SEWA_KANTOR_DASAR', 'L1.10.UTIL_KANTOR_DASAR', 'L1.10.KOMUNIKASI_DASAR', 'L1.10.ATK_DASAR', 'L1.10.PERJALANAN_DASAR',
          'L1.10.PROFESIONAL_DASAR', 'L1.10.IZIN_DASAR', 'L1.10.ASURANSI_DASAR', 'L1.10.TI_DASAR', 'L1.10.PEML_KANTOR_DASAR',
          'L1.10.REPRESENTASI_DASAR', 'L1.10.SUMBANGAN_DASAR', 'L1.10.BANK_DASAR', 'L1.10.LAIN_UMUM_DASAR']
PEMBUKA = dict(
    kas=sa('L1.15.KAS'), piut={c: sa('L1.14.PIUTANG', c=c) for c in C}, ckpn={c: sa('L1.14.CKPN_SALDO', c=c) for c in C},
    akr=sa('L1.12.AKRUAL'), ub=sa('L1.14.UTANG_BAHAN'), ul=sa('L1.14.UTANG_LAIN'), imb=sa('L1.9.LIAB_IMBALAN'), ppn=sa('L1.13.SALDO_PPN'),
    pph=sa('L1.13.UTANG_PPH'), ki=sa('L1.12.PINJAMAN', f='kredit investasi'), rk=sa('L1.12.PINJAMAN', f='rekening koran'),
    modal=sa('L1.13.MODAL'), ug={k: sa('L1.9.UTANG_GAJI', k=k) for k in K}, ubp={k: sa('L1.9.UTANG_BPJS', k=k) for k in K},
    thr={k: sa('L1.9.UTANG_THR', k=k) for k in K}, bon={k: sa('L1.9.UTANG_BONUS', k=k) for k in K},
    prov=sa('L1.12.PROVISI'), pt=sa('L1.13.PAJAK_TANGGUHAN_SALDO'), oci=sa('L1.13.AKUM_OCI'), sl=sa('L1.13.SALDO_LABA'),
    ump={c: sa('L1.14.UM_PELANGGAN', c=c) for c in C}, umpk=sa('L1.14.UM_PEMASOK'), prepaid=PRE0,
    dagang={p: sa('L2.E1.SALDO_DAGANG', p=p) for p in P}, penyisihan={p: sa('L2.E1.PENYISIHAN_SALDO', p=p) for p in P},
    piut_pr={r: sa('L2.E1.PIUTANG_PRINSIPAL', r=r) for r in RR}, um_pr={r: sa('L2.E1.UM_PRINSIPAL', r=r) for r in RR},
    pemb=sa('L2.E1.SALDO_PEMBIAYAAN'), rou=sa('L1.12.ROU', l=SEWA), liab_sewa=sa('L1.12.LIAB_SEWA', l=SEWA))
O = PEMBUKA
def bs_open():
    pers = sum(O['dagang'].values()) - sum(O['penyisihan'].values())
    mka = (sum(O['piut'].values()) - sum(O['ckpn'].values()) + pers + sum(O['piut_pr'].values()) + sum(O['um_pr'].values())
           + O['umpk'] + O['prepaid'])
    mkl = (O['ub'] + O['ul'] + sum(O['ump'].values()) + O['akr'] + sum(O['thr'].values()) + sum(O['ug'].values()) + sum(O['ubp'].values())
           + sum(O['bon'].values()) + O['imb'] + O['pph'] + O['ppn'] + O['prov'] + O['pemb'])
    fa = sum(AS[a]['h0'] - AS[a]['ak0'] + AS[a]['adp0'] for a in A)
    aset = O['kas'] + mka + fa + O['rou'] + O['pt']
    liab = mkl + O['ki'] + O['rk'] + O['liab_sewa']
    return dict(mka=mka, mkl=mkl, aset=aset, liab=liab, pers=pers, fa=fa, ek=O['modal'] + O['sl'] + O['oci'])
OPEN = bs_open()

TPPN = g('L1.13.TARIF_PPN'); PKENA = {c: g('L1.13.PORSI_KENA_PPN', None, c=c) for c in C}; PMASUK = g('L1.13.PORSI_PPN_MASUKAN')
TPPH = g('L1.13.TARIF_PPH'); RUGI0 = g('L1.13.RUGI_FISKAL_AWAL')
R = {}
st = dict(kas=O['kas'], piut=dict(O['piut']), ckpn=dict(O['ckpn']), akr=O['akr'], ub=O['ub'], ul=O['ul'], imb=O['imb'], ppn=O['ppn'],
          pph=O['pph'], ki=O['ki'], rk=O['rk'], ug=dict(O['ug']), ubp=dict(O['ubp']), lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0),
          prov=O['prov'], pt=O['pt'], oci=O['oci'], ump=dict(O['ump']), umpk=O['umpk'], sl=O['sl'])
prev = dict(mka=OPEN['mka'], mkl=OPEN['mkl'])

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
    kirim_l1 = sum(KIRIMU[t][c] * g('L1.8.KIRIM_UNIT', t, c=c) for c in C)
    komisi_l1 = sum(neto_c[c] * g('L1.8.KOMISI_PCT', t, c=c) for c in C)
    promosi = g('L1.8.PROMOSI_DASAR', t) * I
    listing = sum(g('L1.8.LISTING', t, c=c) for c in C)
    kirim_e = sum(SHIP[t][c]['kirim'] for c in C); saluran = sum(SHIP[t][c]['saluran'] for c in C)
    khusus = sum(SHIP[t][c]['khusus'] for c in C)
    jual_engine = kirim_e + saluran + khusus
    dso = {c: g('L1.14.DSO', t, c=c) for c in C}; ckp = {c: g('L1.14.CKPN_PCT', t, c=c) for c in C}
    piut = {c: neto_c[c] * (1 + PKENA[c] * TPPN) * dso[c] / D for c in C}
    ckpn = {c: piut[c] * ckp[c] for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = peny_tuj(t, 'JUAL')
    bj = kirim_l1 + komisi_l1 + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + jual_engine
    # beban umum (K-45)
    ga = {id_: g(id_, t, d=DEPT) * I for id_ in GA_IDS}
    ga_tot = sum(ga.values())
    peny_umum = peny_tuj(t, 'UMUM')
    imbal = g('L1.9.IMBALAN_KERJA', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + imbal + PP[t]['amort']   # biaya bersama kosong
    # lain-lain, keuangan (K-100)
    laba_lepas = sum(FA[t][a]['laba'] for a in A)
    prov_b = g('L1.12.PROVISI_BEBAN', t) if t in ISI.get(('L1.12.PROVISI_BEBAN', ''), {}) or '*' in ISI.get(('L1.12.PROVISI_BEBAN', ''), {}) else F(0)
    prov_p = g('L1.12.PROVISI_PAKAI', t) if t in ISI.get(('L1.12.PROVISI_PAKAI', ''), {}) else F(0)
    lainlain = g('L1.15.LAIN_LAIN', t) if t in ISI.get(('L1.15.LAIN_LAIN', ''), {}) else F(0)
    pdpt_bunga = g('L1.15.PDPT_BUNGA', t) if t in ISI.get(('L1.15.PDPT_BUNGA', ''), {}) else F(0)
    lain = laba_lepas + lainlain - prov_b
    ebit = pend - hpp - bj - bu + lain
    peny_tot = sum(FA[t][a]['peny'] for a in A) + LS[t]['peny']
    bki = g('L1.12.BUNGA_PCT', t, f='kredit investasi'); brk = g('L1.12.BUNGA_PCT', t, f='rekening koran')
    bunga_ki = st['ki'] * bki / 12
    bunga_rk = st['rk'] * brk / 12
    bunga_stok = FIN[t]['bunga']
    keu = bunga_ki + bunga_rk + LS[t]['bunga'] + bunga_stok - pdpt_bunga
    lsp = ebit - keu
    # pajak (K-83..K-87)
    kor = g('L1.13.KOREKSI', t) if t in ISI.get(('L1.13.KOREKSI', ''), {}) else F(0)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += kor
    pkp = st['lsp_ytd'] + st['kor_ytd'] - RUGI0
    pph_ytd = max(F(0), pkp) * TPPH
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    pt = g('L1.13.PAJAK_TANGGUHAN_SALDO', t); b_pt = st['pt'] - pt
    lb = lsp - pph - b_pt
    ukur = g('L1.9.UKUR_ULANG', t) if t in ISI.get(('L1.9.UKUR_ULANG', ''), {}) else F(0)
    oci = -ukur
    # PPN (K-80..K-82)
    ppn_k = sum(neto_c[c] * PKENA[c] for c in C) * TPPN
    beli_b = sum(INV[t][p]['beli_rp'] for p in P)
    pool_tunai = sum(CO[t]['_']['pool'][g_] for g_ in POOL_ID) + CO[t]['_']['gerak_tot']
    dasar_lain = ga_tot + pool_tunai + kirim_l1 + promosi + listing + jual_engine
    capex = sum(FA[t][a]['capex'] for a in A)
    ppn_m = (beli_b + dasar_lain + capex) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph25 = g('L1.13.PPH25', t) if t in ISI.get(('L1.13.PPH25', ''), {}) else F(0)
    pph29 = g('L1.13.BAYAR_PPH29', t) if t in ISI.get(('L1.13.BAYAR_PPH29', ''), {}) else F(0)
    pph_akhir = st['pph'] + pph - pph25 - pph29
    # modal kerja (K-90..K-96)
    f_ = 1 + TPPN * PMASUK
    ub = beli_b * f_ * g('L1.14.DPO_BAHAN', t) / D
    ul = dasar_lain * f_ * g('L1.14.DPO_LAIN', t) / D
    akr = (ga_tot + pool_tunai) * g('L1.12.HARI_AKRUAL', t) / D
    pesangon = g('L1.9.BAYAR_PESANGON', t) if t in ISI.get(('L1.9.BAYAR_PESANGON', ''), {}) else F(0)
    imb = st['imb'] + imbal - pesangon + ukur
    prov = st['prov'] + prov_b - prov_p
    pers_bruto = sum(INV[t][p]['ev'] for p in P)
    pers = pers_bruto - pen_akhir
    piut_pr = sum(PRN[t][r]['piut'] for r in RR); um_pr = sum(PRN[t][r]['um'] for r in RR)
    ump = {c: (g('L1.14.UM_PELANGGAN', t, c=c) if raw('L1.14.UM_PELANGGAN', t, c=c) is not None else F(0)) for c in C}
    umpk = g('L1.14.UM_PEMASOK', t)
    pemb = FIN[t]['saldo']
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    mka = sum(piut.values()) - sum(ckpn.values()) + pers + piut_pr + um_pr + umpk + PP[t]['akhir']
    mkl = ub + ul + sum(ump.values()) + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + prov + pemb
    # arus kas (K-103)
    op = lb + peny_tot + b_pt - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl']) - ukur
    hasil = sum(FA[t][a]['hasil'] for a in A)
    inv = hasil - capex
    angs = g('L1.12.ANGSURAN', t, f='kredit investasi') if t in ISI.get(('L1.12.ANGSURAN', 'f=kredit investasi'), {}) else F(0)
    cair = g('L1.12.CAIR', t, f='kredit investasi') if t in ISI.get(('L1.12.CAIR', 'f=kredit investasi'), {}) else F(0)
    dividen = g('L1.13.DIVIDEN', t) if t in ISI.get(('L1.13.DIVIDEN', ''), {}) else F(0)
    setmod = g('L1.13.SETOR_MODAL', t) if t in ISI.get(('L1.13.SETOR_MODAL', ''), {}) else F(0)
    fin0 = cair - angs - LS[t]['pokok'] + setmod - dividen
    kas_pre = st['kas'] + op + inv + fin0
    KAS_MIN = g('L1.12.KAS_MIN', t); PLAFON = g('L1.12.PLAFON', t, f='rekening koran')
    if kas_pre < KAS_MIN:
        rv = min(KAS_MIN - kas_pre, PLAFON - st['rk'])
    else:
        rv = -min(kas_pre - KAS_MIN, st['rk'])
    fin = fin0 + rv
    kas = kas_pre + rv
    # kas metode langsung (pemeriksaan terpisah)
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['upah_hb'] - (SD[t][k]['ug'] - st['ug'][k]) +
                  SD[t][k]['bpjs'] - (SD[t][k]['ub'] - st['ubp'][k]) + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    masuk = (sum(neto_c[c] * (1 + PKENA[c] * TPPN) for c in C) - (sum(piut.values()) - sum(st['piut'].values()))
             + (sum(ump.values()) - sum(st['ump'].values()))
             + sum(PRN[t][r]['terima_kas'] for r in RR) + (pemb - FIN[t]['awal'])
             + hasil + pdpt_bunga + lainlain + max(F(0), rv) + cair + setmod)
    keluar = (beli_b * f_ - (ub - st['ub']) + dasar_lain * f_ - (ul - st['ul']) - (akr - st['akr'])
              + sum(PRN[t][r]['um'] - PRN[t][r]['um0'] for r in RR) + (umpk - st['umpk'])
              + sdm_kas + pesangon + prov_p + PP[t]['bayar'] + capex * f_ + LS[t]['bayar']
              + bunga_ki + bunga_rk + bunga_stok + angs + setor + pph25 + pph29 + dividen + max(F(0), -rv))
    kas_langsung = st['kas'] + masuk - keluar
    # neraca (K-102)
    fa_h = sum(FA[t][a]['h'] for a in A); fa_ak = sum(FA[t][a]['ak'] for a in A); adp = sum(FA[t][a]['adp'] for a in A)
    ki = st['ki'] + cair - angs; rk = st['rk'] + rv
    sl = st['sl'] + lb - dividen
    akum_oci = st['oci'] + oci
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + pt
    liab = mkl + ki + rk + LS[t]['liab']
    ek = O['modal'] + setmod + sl + akum_oci
    R[t] = dict(rev=rev, neto_c=neto_c, pend=pend, hpp_b=hpp_b, layan=layan, idle=idle, rusak=rusak, susut=susut, hapus=hapus,
                pen_akhir=pen_akhir, pen_awal=pen_awal, b_nrv=b_nrv, tolak=tolak, insentif=insentif, klaim_rusak=klaim_rusak,
                hpp=hpp, kirim_l1=kirim_l1, komisi_l1=komisi_l1, promosi=promosi, listing=listing, kirim_e=kirim_e, saluran=saluran,
                khusus=khusus, jual_engine=jual_engine, dso=dso, ckp=ckp, piut=piut, ckpn=ckpn, ckpn0=sum(st['ckpn'].values()),
                piut0=sum(st['piut'].values()), bck=bck, peny_jual=peny_jual, bj=bj, ga=ga, ga_tot=ga_tot, imbal=imbal,
                peny_umum=peny_umum, bu=bu, laba_lepas=laba_lepas, prov_b=prov_b, prov_p=prov_p, prov=prov, prov0=st['prov'],
                lainlain=lainlain, pdpt_bunga=pdpt_bunga, lain=lain, ebit=ebit, peny_tot=peny_tot, ebitda=ebit + peny_tot,
                bki=bki, brk=brk, bunga_ki=bunga_ki, bunga_rk=bunga_rk, bunga_stok=bunga_stok, keu=keu, lsp=lsp, kor=kor, pkp=pkp,
                pph_ytd=pph_ytd, pph=pph, pt=pt, pt0=st['pt'], b_pt=b_pt, lb=lb, ukur=ukur, oci=oci, akum_oci=akum_oci, ppn_k=ppn_k,
                beli_b=beli_b, pool_tunai=pool_tunai, dasar_lain=dasar_lain, capex=capex, ppn_m=ppn_m, setor=setor,
                ppn_awal=st['ppn'], ppn_akhir=ppn_akhir, pph25=pph25, pph29=pph29, pph_awal=st['pph'], pph_akhir=pph_akhir,
                ub=ub, ul=ul, akr=akr, pesangon=pesangon, imb=imb, imb0=st['imb'], pers_bruto=pers_bruto, pers=pers,
                piut_pr=piut_pr, um_pr=um_pr, ump=ump, umpk=umpk, pemb=pemb, thr=thr, bon=bon, ug=ug, ubp=ubp, mka=mka, mkl=mkl,
                mka0=prev['mka'], mkl0=prev['mkl'], op=op, hasil=hasil, inv=inv, angs=angs, cair=cair, dividen=dividen,
                setmod=setmod, fin0=fin0, kas_pre=kas_pre, KAS_MIN=KAS_MIN, PLAFON=PLAFON, rv=rv, fin=fin, kas0=st['kas'],
                kas=kas, kas_langsung=kas_langsung, masuk=masuk, keluar=keluar, fa_h=fa_h, fa_ak=fa_ak, adp=adp, ki=ki, rk=rk,
                sl=sl, sl0=st['sl'], aset=aset, liab=liab, ek=ek, rou=LS[t]['rou'], liab_sewa=LS[t]['liab'],
                prepaid=PP[t]['akhir'], ki0=st['ki'], rk0=st['rk'], sdm_kas=sdm_kas, f_=f_)
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, ki=ki, rk=rk, sl=sl,
              ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K}, prov=prov, pt=pt, oci=akum_oci,
              ump=ump, umpk=umpk)
    prev = dict(mka=mka, mkl=mkl)

# ------------------------------------------------------------------ pemeriksaan sendiri
def periksa():
    out = [('pembuka', 'aset - liab - ekuitas (neraca pembuka)', OPEN['aset'] - OPEN['liab'] - OPEN['ek']),
           ('pembuka', 'jumlah tb_awal', sum(TB_AWAL.values()))]
    for t in T:
        x = R[t]
        out.append((t, 'aset - liab - ekuitas', x['aset'] - x['liab'] - x['ek']))
        out.append((t, 'kas tidak langsung - kas langsung', x['kas'] - x['kas_langsung']))
        out.append((t, 'kas awal + arus kas bersih - kas akhir', x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']))
        for p in P:
            v = INV[t][p]
            out.append((t, f'mutasi unit {p}', v['su'] + v['masuk'] - v['jual'] + v['layak'] - v['susut'] - v['hapus'] - v['akhir']))
            out.append((t, f'unit dibeli = layak + diklaim {p}', v['beli'] - v['masuk'] - v['klaim_u']))
            out.append((t, f'mutasi Rp persediaan {p}', v['sv'] + v['beli_rp'] - v['klaim_rp'] - v['rabat'] - v['komp'] - v['hpp']
                        - v['b_rusak'] - v['b_susut'] - v['b_hapus'] - v['ev']))
            out.append((t, f'saldo Rp = stok akhir x biaya rata-rata {p}', v['ev'] - v['akhir'] * v['avg']))
            out.append((t, f'target stok tercapai {p}', v['akhir'] - v['target']))
            assert v['butuh'] > 0, (t, p)
        for r in RR:
            z = PRN[t][r]
            out.append((t, f'mutasi piutang pemasok {r}', z['piut0'] + (z['terhitung'] - z['tolak']) - z['terima_kas'] - z['piut']))
        out.append((t, 'mutasi pembiayaan', FIN[t]['awal'] + (FIN[t]['saldo'] - FIN[t]['awal']) - FIN[t]['saldo']))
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
        out.append((t, 'jam orang muat dan kirim - jam awak trip',
                    CAP[t]['jo_s']['muat dan kirim'] - sum(SHIP[t][c]['jam'] for c in C)))
        ls = LS[t]
        out.append((t, 'mutasi liabilitas sewa', ls['liab_awal'] + ls['tambah'] + ls['bunga'] - ls['bayar'] - ls['liab']))
    return out

if __name__ == '__main__':
    for t in T:
        x = R[t]; cap = CAP[t]
        print('==', t, 'IINF', float(IINF[t]), 'hk', cap['hk'], 'jam awak', float(JAWAK[t]))
        for p in P:
            v = INV[t][p]
            print('  ', p, 'jual', round(float(v['jual']), 2), 'target', round(float(v['target']), 2), 'beli', round(float(v['beli']), 2),
                  'hp', float(v['hp']), 'avg', round(float(v['avg']), 2), 'ev', rnd(v['ev']))
        print(' util', {s: round(float(v), 4) for s, v in cap['util'].items()}, 'ruang', round(float(cap['util_ruang']), 4), 'fs', round(float(cap['fs']), 4))
        for c in C:
            s_ = SHIP[t][c]
            print('  ', c, 'unit', round(float(s_['u']), 2), 'trip', round(float(s_['trip_a']), 3), round(float(s_['trip_b']), 3), 'kirim', rnd(s_['kirim']))
        print(' pend', rnd(x['pend']), 'hpp', rnd(x['hpp']), 'idle', rnd(x['idle']), 'nrv', rnd(x['b_nrv']), 'bj', rnd(x['bj']), 'bu', rnd(x['bu']),
              'ebit', rnd(x['ebit']), 'keu', rnd(x['keu']), 'lb', rnd(x['lb']), 'bunga stok', rnd(x['bunga_stok']))
        print(' kas', rnd(x['kas']), 'rv', rnd(x['rv']), 'ppn', rnd(x['ppn_akhir']), 'pph', rnd(x['pph_akhir']), 'aset', rnd(x['aset']), 'liab+ek', rnd(x['liab'] + x['ek']))
    print('aset awal', float(OPEN['aset']), 'liab+ek awal', float(OPEN['liab'] + OPEN['ek']))
    bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
    print('periksa: selisih tidak nol =', bad)
