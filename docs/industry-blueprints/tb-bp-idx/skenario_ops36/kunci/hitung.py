# Hitung tangan KUNCI OPS-36 (penyusun kunci), langsung dari KEBIJAKAN.md OPS-36 + masukan/*.csv apa adanya.
# Tidak membaca registry/mesin/paket. Presisi penuh (Fraction); pembulatan hanya saat menulis.
# Lapis umum disesuaikan dari skenario_ops31/hitung.py (butir bertanda † dibaca ulang); bagian B-E ditulis baru.
import csv
from fractions import Fraction as F

OUT = '/home/claude/backtest/OPS-36'
MAS = OUT + '/masukan'

def rd(path): return list(csv.DictReader(open(path, encoding='utf-8')))

# ------------------------------------------------------------------ baca masukan
PER = rd(MAS + '/periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ANG = rd(MAS + '/anggota.csv')
def mem(d): return [r['anggota'] for r in ANG if r['dimensi'] == d]
P, C, RR, S, G = mem('p'), mem('c'), mem('r'), mem('s'), mem('g')
K, A, FAS, DEPTS, SEWAS = mem('k'), mem('a'), mem('f'), mem('d'), mem('l')
ATTR = {}
for r in ANG:
    for kv in (r['atribut'] or '').split(';'):
        if kv:
            k_, v = kv.split('=', 1); ATTR[(r['dimensi'], r['anggota'], k_)] = v
BASIS = {s: ATTR[('s', s, 'L2.E1.BASIS_UPAH')] for s in S}

ISI = {}
for r in rd(MAS + '/isian.csv'):
    ISI[(r['id'], r['indeks'], r['periode'])] = r['nilai']
def key(**kw):
    return '|'.join(f'{k_}={v}' for k_, v in kw.items())
TERPAKAI = set()                            # (id, indeks) yang diminta hitungan, untuk uji masukan tak terpakai
def raw(id_, t, **kw):
    ix = key(**kw); TERPAKAI.add((id_, ix))
    if (id_, ix, t) in ISI: return ISI[(id_, ix, t)]
    if (id_, ix, '*') in ISI: return ISI[(id_, ix, '*')]
    return None
def val(id_, t, **kw):                      # K-04: kosong = nol; isian berperiode menimpa '*'
    v = raw(id_, t, **kw)
    return F(v) if v not in (None, '') else F(0)
def txt(id_, t='*', **kw):
    return raw(id_, t, **kw)
def isi_ada(id_, t, **kw): return raw(id_, t, **kw) not in (None, '')

SA = {}
for r in rd(MAS + '/saldo_awal.csv'):
    SA[(r['id'], r['indeks'])] = F(r['nilai'])
SA_PAKAI = set()
def sa(id_, **kw):
    SA_PAKAI.add((id_, key(**kw))); return SA.get((id_, key(**kw)), F(0))
TB0 = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}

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
def dv(a, b): return F(a) / b if b else F(0)             # pembagi dijaga

# ------------------------------------------------------------------ A. kalender, indeks, skenario
HK = {t: DAYS[t] - val('L1.1.HARI_LIBUR', t) for t in T}
IINF, IUPAH = {}, {}
a_, b_ = F(1), F(1)
for t in T:
    a_ *= (1 + val('L1.1.INFLASI', t)); b_ *= (1 + val('L1.1.NAIK_UPAH', t)); IINF[t] = a_; IUPAH[t] = b_
SKV = {t: val('L1.17.SKEN_VOL', t) for t in T}; SKH = {t: val('L1.17.SKEN_HARGA', t) for t in T}
SKB = {t: val('L1.17.SKEN_BAHAN', t) for t in T}; SKE = {t: val('L1.17.SKEN_ENERGI', t) for t in T}
SKU = {t: val('L1.17.SKEN_UPAH', t) for t in T}
KURS = {t: val('L1.1.KURS', t) for t in T}

# ------------------------------------------------------------------ B. penjualan (K-10..K-14)
REV = {t: {} for t in T}
for t in T:
    for p in P:
        for c in C:
            pem = val('L3.OPS36.PEMENUHAN_STOK', t, p=p) * (1 - val('L3.OPS36.PORSI_TAHAN_KREDIT', t, c=c))
            pesan = val('L2.E1.VOL_PESAN', t, p=p, c=c)
            v = pesan * pem * (1 + SKV[t])
            h = val('L3.OPS36.HARGA_DAFTAR', t, p=p, c=c) * (1 + SKH[t])
            kot = v * h
            pot = kot * val('L3.OPS36.DISKON_PELANGGAN', t, p=p, c=c)
            promo = (kot - pot) * val('L2.E1.PROMO_PCT', t, p=p, c=c)
            rma = val('L3.OPS36.RMA_PCT', t, p=p, c=c)
            ret = (kot - pot - promo) * rma
            REV[t][(p, c)] = dict(pesan=pesan, pem=pem, v=v, h=h, kot=kot, pot=pot, promo=promo, ret=ret, rma=rma,
                                  neto=kot - pot - promo - ret, uret=v * rma)
JUAL = {t: {p: sum(REV[t][(p, c)]['v'] for c in C) for p in P} for t in T}
KIRIMU = {t: {c: sum(REV[t][(p, c)]['v'] for p in P) for c in C} for t in T}
URET = {t: {p: sum(REV[t][(p, c)]['uret'] for c in C) for p in P} for t in T}
NETO_C = {t: {c: sum(REV[t][(p, c)]['neto'] for p in P) for c in C} for t in T}
NETO_P = {t: {p: sum(REV[t][(p, c)]['neto'] for c in C) for p in P} for t in T}

# ------------------------------------------------------------------ K-15, K-15a, K-15b, K-15c
SHIP = {t: {} for t in T}
JAWAK = {}
GAR = {t: {} for t in T}
for t in T:
    for c in C:
        u = KIRIMU[t][c]; ps = val('L3.OPS36.PORSI_ARMADA_SENDIRI', t, c=c)
        drop = val('L2.E1.UKURAN_DROP', t, c=c)
        titik = dv(u, drop)
        trip_a = dv(titik * ps, val('L3.OPS36.DROP_RUTE', t, c=c))
        trip_b = dv(u * ps, val('L2.E1.KAP_MUAT', t, c=c))
        trip = max(trip_a, trip_b)
        km = trip * val('L3.OPS36.KM_RUTE', t, c=c)
        bbm = km * val('L3.OPS36.BBM_KM', t, c=c) * val('L2.E1.HARGA_BBM', t) * IINF[t] * (1 + SKE[t])
        rawat = km * val('L2.E1.PERAWATAN_KM', t, c=c) * IINF[t]
        tol = trip * val('L3.OPS36.TOL_PER_TRIP', t, c=c)
        jasa = u * (1 - ps) * val('L2.E1.TARIF_ANGKUT', t, c=c)
        kirim = bbm + rawat + tol + jasa
        saluran = NETO_C[t][c] * val('L2.E1.KOMISI_SALURAN_PCT', t, c=c)
        khusus = val('L2.E1.BEBAN_JUAL_LAIN', t, c=c)
        kpu = dv(dv(kirim, titik), drop) if titik and drop else F(0)
        SHIP[t][c] = dict(u=u, ps=ps, drop=drop, titik=titik, trip_a=trip_a, trip_b=trip_b, trip=trip, km=km, bbm=bbm,
                          rawat=rawat, tol=tol, jasa=jasa, kirim=kirim, saluran=saluran, khusus=khusus, kpu=kpu,
                          jam=trip * val('L3.OPS36.JAM_TRIP', t, c=c))
    for p in P:
        GAR[t][p] = NETO_P[t][p] * val('L3.OPS36.GARANSI_PCT_SERVIS', t, p=p)

# ------------------------------------------------------------------ D. pembelian, prinsipal, persediaan (K-24..K-28d)
INV = {t: {} for t in T}
PRN = {t: {} for t in T}
FIN = {}
st_su = {p: sa('L2.E1.STOK_UNIT', p=p) for p in P}
st_sv = {p: sa('L2.E1.SALDO_DAGANG', p=p) for p in P}
st_pen = {p: sa('L2.E1.PENYISIHAN_SALDO', p=p) for p in P}
st_piut = {r: sa('L2.E1.PIUTANG_PRINSIPAL', r=r) for r in RR}
st_um = {r: sa('L2.E1.UM_PRINSIPAL', r=r) for r in RR}
pemb = sa('L2.E1.SALDO_PEMBIAYAAN')
PORSI = {(p, r): val('L2.E1.PORSI_PRINSIPAL', '*', p=p, r=r) for p in P for r in RR}
for i, t in enumerate(T):
    D = DAYS[t]; tn = T[nxt_i(i)]
    for p in P:
        su, sv = st_su[p], st_sv[p]
        jual = JUAL[t][p]; jual_n = JUAL[tn][p]
        uret = URET[t][p]; layak = uret * val('L3.OPS36.LAYAK_RMA_PCT', t, p=p); rusak = uret - layak
        susut = su * val('L3.OPS36.SELISIH_OPNAME_PCT', t, p=p); hapus = su * val('L2.E1.HAPUS_PCT', t, p=p)
        pengaman = val('L3.OPS36.HARI_PENGAMAN_DASAR', t, p=p) + val('L3.OPS36.HARI_STOK_TAMBAH', t, p=p)
        hari = val('L3.OPS36.LEAD_TIME_PRINSIPAL', t, p=p) + val('L3.OPS36.SIKLUS_PESAN_SKU', t, p=p) + pengaman
        target = jual_n * hari / D
        butuh = max(F(0), jual - layak + hapus + susut + target - su)
        sel = val('L3.OPS36.RUSAK_TERIMA_PCT', t, p=p) + val('L3.OPS36.KURANG_TERIMA_PCT', t, p=p)
        ft = 1 - sel
        beli = butuh / ft
        masuk = beli * ft
        klaim_u = beli * sel
        akhir = su + masuk - jual + layak - susut - hapus
        hp = (val('L3.OPS36.HARGA_USD_PO', t, p=p) * KURS[t] * (1 + val('L3.OPS36.BEA_IMPOR_PCT', t, p=p)) * (1 + SKB[t])
              + val('L3.OPS36.ANGKUT_IMPOR_UNIT', t, p=p))
        INV[t][p] = dict(su=su, sv=sv, jual=jual, jual_n=jual_n, uret=uret, layak=layak, rusak=rusak, susut=susut,
                         hapus=hapus, pengaman=pengaman, hari=hari, target=target, butuh=butuh, sel=sel, ft=ft, beli=beli,
                         masuk=masuk, klaim_u=klaim_u, akhir=akhir, hp=hp, beli_rp=beli * hp)
    # pencapaian target dan persen rabat per prinsipal (K-27)
    for r in RR:
        sellin = sum(INV[t][p]['beli'] * PORSI[(p, r)] for p in P)
        penc = dv(sellin, val('L3.OPS36.TARGET_SELLIN', t, r=r))
        PRN[t][r] = dict(sellin=sellin, penc=penc, rate=penc * val('L3.OPS36.TARIF_REBATE_TARGET', t, r=r))
    for p in P:
        v = INV[t][p]; su, sv = v['su'], v['sv']
        rabat_pct = sum(PORSI[(p, r)] * PRN[t][r]['rate'] for r in RR)
        rabat = v['beli_rp'] * rabat_pct
        klaim_rp = v['klaim_u'] * v['hp']
        pp_unit = val('L3.OPS36.SELISIH_HARGA_PRINSIPAL', t, p=p) * val('L3.OPS36.PORSI_BERHAK_PP', t, p=p)
        komp = su * pp_unit
        avg = dv(sv + v['beli_rp'] - klaim_rp - rabat - komp, su + v['masuk'])
        hpp = (v['jual'] - v['uret']) * avg
        b_rusak = v['rusak'] * avg; b_susut = v['susut'] * avg; b_hapus = v['hapus'] * avg
        ev = sv + v['beli_rp'] - klaim_rp - rabat - komp - hpp - b_rusak - b_susut - b_hapus
        pen = ev * val('L3.OPS36.PORSI_UMUR_LAMA', t, p=p) * val('L3.OPS36.NRV_POTONGAN', t, p=p)
        # K-28b (revisi 10): MDF atas unit semua kanal; backend hanya atas unit kanal 'proyek special bid'; sebelum retur
        mdf = val('L3.OPS36.MDF_UNIT', t, p=p); bid = val('L3.OPS36.BACKEND_BID_UNIT', t, p=p)
        u_bid = REV[t][(p, 'proyek special bid')]['v']
        insentif = v['jual'] * mdf + u_bid * bid
        ins_unit = dv(insentif, v['jual'])
        klaim_rusak = b_rusak * val('L3.OPS36.KLAIM_RUSAK_DITERIMA', t, p=p)
        v.update(rabat_pct=rabat_pct, rabat=rabat, klaim_rp=klaim_rp, pp_unit=pp_unit, komp=komp, avg=avg, hpp=hpp,
                 b_rusak=b_rusak, b_susut=b_susut, b_hapus=b_hapus, ev=ev, pen0=st_pen[p], pen=pen, ins_unit=ins_unit, mdf=mdf, bid=bid, u_bid=u_bid,
                 insentif=insentif, klaim_rusak=klaim_rusak, biaya=ev * val('L2.E1.PORSI_DIBIAYAI', t, p=p),
                 ruang=v['akhir'] * val('L2.E1.RUANG_UNIT', t, p=p))
        st_su[p], st_sv[p], st_pen[p] = v['akhir'], ev, pen
    for r in RR:
        bagi = sum((INV[t][p]['klaim_rp'] + INV[t][p]['klaim_rusak'] + INV[t][p]['insentif'] + INV[t][p]['komp'])
                   * PORSI[(p, r)] for p in P)
        beli_r = sum(INV[t][p]['beli_rp'] * PORSI[(p, r)] for p in P)
        rab = beli_r * PRN[t][r]['rate']
        terhitung = bagi + rab
        tolak = terhitung * val('L3.OPS36.KLAIM_DITOLAK_PCT', t, r=r)
        piut = (terhitung - tolak) * val('L3.OPS36.HARI_TAGIH', t, r=r) / D
        um = val('L2.E1.UM_PRINSIPAL', t, r=r)
        PRN[t][r].update(bagi=bagi, beli_r=beli_r, rab=rab, terhitung=terhitung, tolak=tolak, piut0=st_piut[r], piut=piut,
                         um0=st_um[r], um=um, terima_kas=terhitung - tolak - (piut - st_piut[r]))
        st_piut[r] = piut; st_um[r] = um
    saldo = sum(INV[t][p]['biaya'] for p in P)
    FIN[t] = dict(awal=pemb, saldo=saldo, bunga=pemb * val('L2.E1.BUNGA_STOK_PCT', t) / 12)
    pemb = saldo

# ------------------------------------------------------------------ C. kapasitas (K-20..K-23, K-31)
CAP = {t: {} for t in T}
for t in T:
    hk = HK[t]
    sh = {s: val('L2.E1.SHIFT', t, s=s) for s in S}; js = {s: val('L2.E1.JAM_SHIFT', t, s=s) for s in S}
    ln = {s: val('L2.E1.LINI', t, s=s) for s in S}
    avail = {s: hk * sh[s] * js[s] * ln[s] * (1 - val('L2.E1.HENTI_PCT', t, s=s)) for s in S}
    kapu = {s: avail[s] * val('L2.E1.KAP_JAM', t, s=s) for s in S}
    ua = {(p, s): INV[t][p]['beli'] * val('L2.E1.BOBOT_MASUK', t, s=s) + JUAL[t][p] * val('L2.E1.BOBOT_KELUAR', t, s=s)
          + URET[t][p] * val('L2.E1.BOBOT_RETUR', t, s=s) for p in P for s in S}
    # K-15b (revisi 10): pembagi = unit ditangani aktivitas 'muat dan kirim' (K-21, berbobot), bukan unit terkirim
    JAWAK[t] = dv(sum(SHIP[t][c]['jam'] for c in C), sum(ua[(p, 'muat dan kirim')] for p in P))
    jmu = {(p, s): val('L2.E1.JAM_MESIN_UNIT', t, p=p, s=s) for p in P for s in S}
    jou = {(p, s): (JAWAK[t] if s == 'muat dan kirim' else val('L2.E1.JAM_ORANG_UNIT', t, p=p, s=s)) for p in P for s in S}
    ua_s = {s: sum(ua[(p, s)] for p in P) for s in S}
    jm_s = {s: sum(ua[(p, s)] * jmu[(p, s)] for p in P) for s in S}
    jo_s = {s: sum(ua[(p, s)] * jou[(p, s)] for p in P) for s in S}
    jm_p = {p: sum(ua[(p, s)] * jmu[(p, s)] for s in S) for p in P}
    jo_p = {p: sum(ua[(p, s)] * jou[(p, s)] for s in S) for p in P}
    opr = {s: val('L2.E1.ORANG_PER_LINI', t, s=s) * ln[s] * sh[s] for s in S}
    jo_av = {s: opr[s] * js[s] * hk for s in S}
    r1 = {s: dv(jm_s[s], avail[s]) for s in S}; r2 = {s: dv(ua_s[s], kapu[s]) for s in S}
    r3 = {s: dv(jo_s[s], jo_av[s]) for s in S}
    util = {s: max(r1[s], r2[s], r3[s]) for s in S}
    umax = max(util.values())
    ruang = sum(INV[t][p]['ruang'] for p in P)
    util_ruang = dv(ruang, val('L2.E1.KAP_RUANG', t))
    acuan = max(umax, util_ruang)
    fs = min(F(1), acuan / val('L2.E1.KAP_NORMAL', t))
    CAP[t] = dict(hk=hk, avail=avail, kapu=kapu, ua=ua, ua_s=ua_s, jm_s=jm_s, jo_s=jo_s, jm_p=jm_p, jo_p=jo_p, opr=opr,
                  jo_av=jo_av, r1=r1, r2=r2, r3=r3, util=util, umax=umax, ruang=ruang, util_ruang=util_ruang, acuan=acuan,
                  fs=fs, jm_tot=sum(jm_p.values()), jo_tot=sum(jo_p.values()))

# ------------------------------------------------------------------ I, J. aset tetap, sewa, prepaid (K-60..K-65)
AS = {}
for a in A:
    AS[a] = dict(tuj=txt('L1.11.TUJUAN', a=a) or ATTR.get(('a', a, 'L1.11.TUJUAN')), umur=int(val('L1.11.UMUR', '*', a=a)),
                 sisa=val('L1.11.NILAI_SISA', '*', a=a), tgl=txt('L1.11.TGL', a=a), siap=txt('L1.11.BULAN_SIAP', a=a),
                 lepas=txt('L1.11.BULAN_LEPAS', a=a), h0=sa('L1.11.HARGA', a=a), ak0=sa('L1.11.AKUM', a=a),
                 adp0=sa('L1.11.ADP', a=a))
FA = {t: {} for t in T}
for a in A:
    d0 = AS[a]; harga, akum, adp = d0['h0'], d0['ak0'], d0['adp0']
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=val('L1.11.CAPEX', t, a=a), peny=F(0), lepas_h=F(0),
                 lepas_ak=F(0), hasil=val('L1.11.HASIL_JUAL', t, a=a), laba=F(0), pindah=F(0))
        adp += d['capex']
        if d0['siap'] == t:
            d['pindah'] = adp; harga += adp; adp = F(0)
        if d0['lepas'] == t:
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum)
            harga, akum = F(0), F(0)
        else:
            start = d0['tgl'] or d0['siap']
            if harga > 0 and start and mi(t) >= mi(start) and mi(t) < mi(start) + d0['umur']:
                d['peny'] = (harga - d0['sisa']) / d0['umur']
                akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=d0['tuj'])
        FA[t][a] = d
SW = SEWAS[0]
SEWA_TUJUAN = txt('L1.12.TUJUAN_SEWA', l=SW) or ATTR.get(('l', SW, 'L1.12.TUJUAN_SEWA'))
SEWA_MULAI = txt('L1.12.MULAI_SEWA', l=SW); SEWA_MASA = int(val('L1.12.MASA_SEWA', '*', l=SW))
SEWA_DISK = val('L1.12.DISKONTO', '*', l=SW)
rs = SEWA_DISK / 12
BAYAR_MULAI = val('L1.12.BAYAR_SEWA', SEWA_MULAI, l=SW)
PV = BAYAR_MULAI * (1 - (1 + rs) ** (-SEWA_MASA)) / rs * (1 + rs)
LS = {}
liab, rou = sa('L1.12.LIAB_SEWA', l=SW), sa('L1.12.ROU', l=SW)
for t in T:
    d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=liab * rs, bayar=F(0), peny=F(0))
    liab += d['bunga']
    if t == SEWA_MULAI:
        d['tambah'] = PV; liab += PV; rou += PV
    if mi(t) >= mi(SEWA_MULAI) and mi(t) < mi(SEWA_MULAI) + SEWA_MASA:
        d['bayar'] = val('L1.12.BAYAR_SEWA', t, l=SW); liab -= d['bayar']
        d['peny'] = PV / SEWA_MASA; rou -= d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
    LS[t] = d
PP = {}
pre = sa('L1.12.PREPAID_SALDO'); PRE0 = pre
MASA_M = int(val('L1.12.MASA_MANFAAT', '*'))
SISA_AW = val('L1.12.SISA_MASA_AWAL', '*')
amort0_unit = PRE0 / (SISA_AW if SISA_AW else MASA_M)
sisa0 = PRE0
PAY = [(t, val('L1.12.PREPAID_BAYAR', t)) for t in T if val('L1.12.PREPAID_BAYAR', t)]
for t in T:
    a0 = min(amort0_unit, sisa0); sisa0 -= a0
    amort = a0
    for tb, v in PAY:
        if mi(t) >= mi(tb) and mi(t) < mi(tb) + MASA_M:
            amort += v / MASA_M
    bayar = val('L1.12.PREPAID_BAYAR', t)
    PP[t] = dict(awal=pre, bayar=bayar, amort=amort, amort0=a0, akhir=pre + bayar - amort)
    pre = PP[t]['akhir']
def peny_tuj(t, tuj):
    return sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == tuj) + (LS[t]['peny'] if SEWA_TUJUAN == tuj else 0)

# ------------------------------------------------------------------ H. SDM (K-50..K-58)
SD = {t: {} for t in T}
thr_b = {k: sa('L1.9.UTANG_THR', k=k) for k in K}; bon_b = {k: sa('L1.9.UTANG_BONUS', k=k) for k in K}
for t in T:
    nmon = int(t[-2:])
    bln_thr = int(val('L1.9.BULAN_THR', t)); bln_bon = int(val('L1.9.BULAN_BONUS', t))
    def batas(id_):
        return val(id_, t) if isi_ada(id_, t) else None
    for k in K:
        hc = val('L1.9.HC_DASAR', t, k=k) + val('L1.9.HC_KHUSUS', t, k=k)
        dasar = (val('L1.9.GAJI_POKOK', t, k=k) + val('L1.9.TUNJANGAN', t, k=k)) * IUPAH[t] * (1 + SKU[t])
        gaji = hc * dasar * (1 + val('L1.9.LEMBUR_PCT', t, k=k))
        harian = borong = F(0)
        if k == 'LANGSUNG':
            harian = (sum(CAP[t]['jo_s'][s] for s in S if BASIS[s] == 'JAM') * val('L1.9.TARIF_JAM_HARIAN', t)
                      * IUPAH[t] * (1 + SKU[t]))
            borong = (sum(CAP[t]['ua_s'][s] * val('L2.E1.TARIF_BORONG', t, s=s) for s in S if BASIS[s] == 'BORONG')
                      * IUPAH[t] * (1 + SKU[t]))
        upah_hb = harian + borong
        thr = hc * dasar * val('L1.9.FAKTOR_THR', t, k=k) / 12
        bon = hc * dasar * val('L1.9.FAKTOR_BONUS', t, k=k) / 12
        prog = {}
        for nm, tid, bid in (('kes', 'L1.9.TARIF_KES', 'L1.9.BATAS_KES'), ('jht', 'L1.9.TARIF_JHT', 'L1.9.BATAS_JHT'),
                             ('jkk', 'L1.9.TARIF_JKK', 'L1.9.BATAS_JKK'), ('jkm', 'L1.9.TARIF_JKM', 'L1.9.BATAS_JKM'),
                             ('jp', 'L1.9.TARIF_JP', 'L1.9.BATAS_JP')):
            bt = batas(bid)
            prog[nm] = hc * (min(dasar, bt) if bt is not None else dasar) * val(tid, t)
        bpjs = sum(prog.values())
        thr_aw = thr_b[k]
        thr_bayar = thr_aw + thr if nmon == bln_thr else F(0)
        thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]
        bon_bayar = bon_aw + bon if nmon == bln_bon else F(0)
        bon_b[k] = bon_aw + bon - bon_bayar
        tot = gaji + upah_hb + thr + bon + bpjs
        ug = (gaji + upah_hb) * val('L1.9.HARI_BAYAR_GAJI', t) / DAYS[t]
        ub = bpjs * val('L1.9.HARI_BAYAR_BPJS', t) / DAYS[t]
        SD[t][k] = dict(hc=hc, dasar=dasar, gaji=gaji, harian=harian, borong=borong, upah_hb=upah_hb, thr=thr, bon=bon,
                        bpjs=bpjs, tot=tot, ug=ug, ub=ub, thr_aw=thr_aw, thr_bayar=thr_bayar, thr_ak=thr_b[k],
                        bon_ak=bon_b[k], bon_bayar=bon_bayar, **prog)

# ------------------------------------------------------------------ E. pool, alokasi, upah layan (K-29..K-34)
POOL_ID = {3: 'L2.E1.POOL_LISTRIK_DASAR', 4: 'L2.E1.POOL_AIR_DASAR', 5: 'L2.E1.POOL_PEML_ALAT_DASAR',
           6: 'L2.E1.POOL_PEML_BANG_DASAR', 7: 'L2.E1.POOL_KEAMANAN_DASAR', 8: 'L2.E1.POOL_MUTU_DASAR',
           9: 'L2.E1.POOL_ASURANSI_STOK_DASAR'}
TARIF_ID = {3: 'L2.E1.POOL_LISTRIK_TARIF', 4: 'L2.E1.POOL_AIR_TARIF', 5: 'L2.E1.POOL_PEML_ALAT_TARIF'}
BAS_IDX = ['jam orang', 'jam orang', 'jam alat', 'jam alat', 'jam alat', 'jam alat', 'luas', 'luas', 'unit terjual', 'luas']
POOL_BASIS = {G[j]: BAS_IDX[j] for j in range(10)}
CO = {t: {} for t in T}
for t in T:
    I = IINF[t]; cap = CAP[t]; pb = val('L2.E1.PORSI_BERSAMA', t)
    pool = {G[0]: SD[t]['TIDAK_LANGSUNG']['tot'] * pb, G[1]: SD[t]['STAF_PABRIK']['tot'] * pb,
            G[2]: peny_tuj(t, 'PABRIK') * pb}
    gerak = {}
    for j in range(3, 10):
        en = (1 + SKE[t]) if j == 3 else 1
        pool[G[j]] = val(POOL_ID[j], t) * I * en
        if j in TARIF_ID:
            gerak[G[j]] = val(TARIF_ID[j], t) * cap['jm_tot'] * I * en
    gerak_tot = sum(gerak.values())
    ovh_gerak = {p: dv(gerak_tot * cap['jm_p'][p], cap['jm_tot']) for p in P}
    bas = {'jam orang': cap['jo_p'], 'jam alat': cap['jm_p'], 'luas': {p: val('L2.E1.LUAS_PRODUK', t, p=p) for p in P},
           'unit terjual': JUAL[t]}
    var = {g: pool[g] * val('L2.E1.POOL_VAR_PCT', t, g=g) for g in G}
    tet = {g: pool[g] - var[g] for g in G}
    serap = {g: tet[g] * cap['fs'] for g in G}
    idle = sum(tet[g] - serap[g] for g in G)
    tanpa_basis = [g for g in G if sum(bas[POOL_BASIS[g]].values()) == 0]
    idle += sum(var[g] + serap[g] for g in tanpa_basis)
    alok = {p: {g: (dv((var[g] + serap[g]) * bas[POOL_BASIS[g]][p], sum(bas[POOL_BASIS[g]].values()))) for g in G}
            for p in P}
    Lg = SD[t]['LANGSUNG']
    for p in P:
        upah = Lg['tot'] * pb * cap['jo_p'][p] / cap['jo_tot']
        ovh_alok = sum(alok[p].values())
        ovh = ovh_alok + ovh_gerak[p]
        CO[t][p] = dict(upah=upah, alok=alok[p], ovh_alok=ovh_alok, ovh_gerak=ovh_gerak[p], ovh=ovh, layan=upah + ovh)
    CO[t]['_'] = dict(pool=pool, gerak=gerak, gerak_tot=gerak_tot, var=var, tet=tet, serap=serap, idle=idle, bas=bas,
                      tanpa_basis=tanpa_basis)

# ------------------------------------------------------------------ F-N. laporan
GA_IDS = ['L1.10.SEWA_KANTOR_DASAR', 'L1.10.UTIL_KANTOR_DASAR', 'L1.10.KOMUNIKASI_DASAR', 'L1.10.ATK_DASAR',
          'L1.10.PERJALANAN_DASAR', 'L1.10.PROFESIONAL_DASAR', 'L1.10.IZIN_DASAR', 'L1.10.ASURANSI_DASAR',
          'L1.10.TI_DASAR', 'L1.10.PEML_KANTOR_DASAR', 'L1.10.REPRESENTASI_DASAR', 'L1.10.SUMBANGAN_DASAR',
          'L1.10.BANK_DASAR', 'L1.10.LAIN_UMUM_DASAR']
KI, RK = [f for f in FAS if ATTR.get(('f', f, 'L1.12.JENIS')) == 'BERJANGKA' or txt('L1.12.JENIS', f=f) == 'BERJANGKA'][0], \
         [f for f in FAS if ATTR.get(('f', f, 'L1.12.JENIS')) == 'REVOLVER' or txt('L1.12.JENIS', f=f) == 'REVOLVER'][0]
R = {}
OPEN = dict(kas=sa('L1.15.KAS'),
            piut={c: sa('L1.14.PIUTANG', c=c) for c in C}, ckpn={c: sa('L1.14.CKPN_SALDO', c=c) for c in C},
            ump={c: sa('L1.14.UM_PELANGGAN', c=c) for c in C})
st = dict(kas=OPEN['kas'], piut=dict(OPEN['piut']), ckpn=dict(OPEN['ckpn']), akr=sa('L1.12.AKRUAL'),
          ub=sa('L1.14.UTANG_BAHAN'), ul=sa('L1.14.UTANG_LAIN'), imb=sa('L1.9.LIAB_IMBALAN'), ppn=sa('L1.13.SALDO_PPN'),
          pph=sa('L1.13.UTANG_PPH'), ki=sa('L1.12.PINJAMAN', f=KI), rk=sa('L1.12.PINJAMAN', f=RK), modal=sa('L1.13.MODAL'),
          ug={k: sa('L1.9.UTANG_GAJI', k=k) for k in K}, ubp={k: sa('L1.9.UTANG_BPJS', k=k) for k in K},
          lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0), prov=sa('L1.12.PROVISI'), pt=sa('L1.13.PAJAK_TANGGUHAN_SALDO'),
          oci=sa('L1.13.AKUM_OCI'), ump=dict(OPEN['ump']), umpk=sa('L1.14.UM_PEMASOK'), sl=sa('L1.13.SALDO_LABA'))

def bs_open():
    piut = sum(OPEN['piut'].values()); ck = sum(OPEN['ckpn'].values())
    pers = sum(sa('L2.E1.SALDO_DAGANG', p=p) for p in P) - sum(sa('L2.E1.PENYISIHAN_SALDO', p=p) for p in P)
    lain_e = sum(sa('L2.E1.PIUTANG_PRINSIPAL', r=r) + sa('L2.E1.UM_PRINSIPAL', r=r) for r in RR)
    mka = piut - ck + pers + lain_e + st['umpk'] + PRE0
    mkl = (st['ub'] + st['ul'] + sum(OPEN['ump'].values()) + st['akr'] + sum(sa('L1.9.UTANG_THR', k=k) for k in K)
           + sum(st['ug'].values()) + sum(st['ubp'].values()) + sum(sa('L1.9.UTANG_BONUS', k=k) for k in K) + st['imb']
           + st['pph'] + st['ppn'] + st['prov'] + sa('L2.E1.SALDO_PEMBIAYAAN'))
    fa = sum(AS[a]['h0'] - AS[a]['ak0'] + AS[a]['adp0'] for a in A)
    aset = st['kas'] + mka + fa + sa('L1.12.ROU', l=SW) + st['pt']
    liab = mkl + st['ki'] + st['rk'] + sa('L1.12.LIAB_SEWA', l=SW)
    return dict(mka=mka, mkl=mkl, aset=aset, liab=liab, ek=st['modal'] + st['sl'] + st['oci'])
BO = bs_open()
prev = dict(mka=BO['mka'], mkl=BO['mkl'])

TPPN = {t: val('L1.13.TARIF_PPN', t) for t in T}
for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]; tp = TPPN[t]; pm = val('L1.13.PORSI_PPN_MASUKAN', t)
    rev = REV[t]; neto_c = NETO_C[t]
    pend = sum(neto_c.values())                                              # K-16 (jasa, internal nol)
    # K-37
    hpp_b = sum(INV[t][p]['hpp'] for p in P); layan = sum(CO[t][p]['layan'] for p in P); idle = CO[t]['_']['idle']
    rusak = sum(INV[t][p]['b_rusak'] for p in P); susut = sum(INV[t][p]['b_susut'] for p in P)
    hapus = sum(INV[t][p]['b_hapus'] for p in P)
    pen_akhir = sum(INV[t][p]['pen'] for p in P); pen_awal = sum(INV[t][p]['pen0'] for p in P)
    b_nrv = pen_akhir - pen_awal
    tolak = sum(PRN[t][r]['tolak'] for r in RR)
    insentif = sum(INV[t][p]['insentif'] for p in P); klaim_rusak = sum(INV[t][p]['klaim_rusak'] for p in P)
    hpp = hpp_b + layan + idle + rusak + susut + hapus + b_nrv + tolak - insentif - klaim_rusak
    # K-40..K-44
    kirim_l1 = sum(KIRIMU[t][c] * val('L1.8.KIRIM_UNIT', t, c=c) for c in C)
    komisi_l1 = sum(neto_c[c] * val('L1.8.KOMISI_PCT', t, c=c) for c in C)
    promosi = val('L1.8.PROMOSI_DASAR', t) * I
    listing = sum(val('L1.8.LISTING', t, c=c) for c in C)
    kirim_e = sum(SHIP[t][c]['kirim'] for c in C); saluran = sum(SHIP[t][c]['saluran'] for c in C)
    khusus = sum(SHIP[t][c]['khusus'] for c in C); garansi = sum(GAR[t].values())
    jual_engine = kirim_e + saluran + khusus + garansi
    piut = {c: neto_c[c] * (1 + val('L1.13.PORSI_KENA_PPN', t, c=c) * tp) * val('L1.14.DSO', t, c=c) / D for c in C}
    ckpn = {c: piut[c] * val('L1.14.CKPN_PCT', t, c=c) for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = peny_tuj(t, 'JUAL')
    bj = kirim_l1 + komisi_l1 + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + jual_engine
    # K-45
    ga = {id_: sum(val(id_, t, d=d) for d in DEPTS) * I for id_ in GA_IDS}
    ga_tot = sum(ga.values())
    alokasi = val('L1.18.BIAYA_BERSAMA', t) * val('L1.18.PORSI_ENTITAS', t)
    peny_umum = peny_tuj(t, 'UMUM')
    imbal = val('L1.9.IMBALAN_KERJA', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + imbal + PP[t]['amort'] + alokasi
    # K-100
    laba_lepas = sum(FA[t][a]['laba'] for a in A)
    prov_b = val('L1.12.PROVISI_BEBAN', t); prov_p = val('L1.12.PROVISI_PAKAI', t)
    lain_in = val('L1.15.LAIN_LAIN', t)
    lain = laba_lepas + lain_in - prov_b
    ebit = pend - hpp - bj - bu + lain
    peny_tot = sum(FA[t][a]['peny'] for a in A) + LS[t]['peny']
    bunga_ki = st['ki'] * val('L1.12.BUNGA_PCT', t, f=KI) / 12
    bunga_rk = st['rk'] * val('L1.12.BUNGA_PCT', t, f=RK) / 12
    bunga_stok = FIN[t]['bunga']
    pdpt_bunga = val('L1.15.PDPT_BUNGA', t)
    keu = bunga_ki + bunga_rk + LS[t]['bunga'] + bunga_stok - pdpt_bunga
    lsp = ebit - keu
    # K-83..K-87
    kor = val('L1.13.KOREKSI', t)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += kor
    pkp = st['lsp_ytd'] + st['kor_ytd'] - val('L1.13.RUGI_FISKAL_AWAL', t)
    pph_ytd = max(F(0), pkp) * val('L1.13.TARIF_PPH', t)
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    pt = val('L1.13.PAJAK_TANGGUHAN_SALDO', t); b_pt = st['pt'] - pt
    lb = lsp - pph - b_pt
    ukur = val('L1.9.UKUR_ULANG', t); oci = -ukur
    # K-80..K-82
    ppn_k = sum(neto_c[c] * val('L1.13.PORSI_KENA_PPN', t, c=c) for c in C) * tp
    beli_b = sum(INV[t][p]['beli_rp'] for p in P)
    pool_tunai = sum(CO[t]['_']['pool'][G[j]] for j in range(3, 10)) + CO[t]['_']['gerak_tot']
    dasar_lain = ga_tot + pool_tunai + kirim_l1 + promosi + listing + jual_engine
    capex = sum(FA[t][a]['capex'] for a in A)
    ppn_m = (beli_b + dasar_lain + capex) * tp * pm
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph25 = val('L1.13.PPH25', t); pph29 = val('L1.13.BAYAR_PPH29', t)
    pph_akhir = st['pph'] + pph - pph25 - pph29
    # K-90..K-96
    f_ = 1 + tp * pm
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
    # K-103
    op = lb + peny_tot + b_pt - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl']) - ukur
    hasil = sum(FA[t][a]['hasil'] for a in A)
    inv = hasil - capex
    cair = val('L1.12.CAIR', t, f=KI); angs = val('L1.12.ANGSURAN', t, f=KI)
    setmod = val('L1.13.SETOR_MODAL', t); divi = val('L1.13.DIVIDEN', t)
    fin0 = cair - angs - LS[t]['pokok'] + setmod - divi
    kas_pre = st['kas'] + op + inv + fin0
    kasmin = val('L1.12.KAS_MIN', t); plafon = val('L1.12.PLAFON', t, f=RK)
    if kas_pre < kasmin:
        rv = min(kasmin - kas_pre, plafon - st['rk'])
    else:
        rv = -min(kas_pre - kasmin, st['rk'])
    fin = fin0 + rv
    kas = kas_pre + rv
    # kas metode langsung (pemeriksaan terpisah)
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['upah_hb'] - (SD[t][k]['ug'] - st['ug'][k]) +
                  SD[t][k]['bpjs'] - (SD[t][k]['ub'] - st['ubp'][k]) + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar']
                  for k in K)
    masuk = (sum(neto_c[c] * (1 + val('L1.13.PORSI_KENA_PPN', t, c=c) * tp) for c in C)
             - (sum(piut.values()) - sum(st['piut'].values()))
             + (sum(ump.values()) - sum(st['ump'].values()))
             + sum(PRN[t][r]['terima_kas'] for r in RR) + (pemb - FIN[t]['awal'])
             + hasil + pdpt_bunga + lain_in + max(F(0), rv) + cair + setmod)
    keluar = (beli_b * f_ - (ub - st['ub']) + dasar_lain * f_ - (ul - st['ul']) - (akr - st['akr']) + komisi_l1
              + sum(PRN[t][r]['um'] - PRN[t][r]['um0'] for r in RR) + (umpk - st['umpk']) + alokasi
              + sdm_kas + pesangon + prov_p + PP[t]['bayar'] + capex * f_ + LS[t]['bayar']
              + bunga_ki + bunga_rk + bunga_stok + angs + setor + pph25 + pph29 + divi + max(F(0), -rv))
    kas_langsung = st['kas'] + masuk - keluar
    # K-102
    fa_h = sum(FA[t][a]['h'] for a in A); fa_ak = sum(FA[t][a]['ak'] for a in A); adp = sum(FA[t][a]['adp'] for a in A)
    ki = st['ki'] + cair - angs; rk = st['rk'] + rv
    sl = st['sl'] + lb - divi
    akum_oci = st['oci'] + oci
    modal = st['modal'] + setmod
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + pt
    liab = mkl + ki + rk + LS[t]['liab']
    ek = modal + sl + akum_oci
    R[t] = dict(pend=pend, hpp_b=hpp_b, layan=layan, idle=idle, rusak=rusak, susut=susut, hapus=hapus,
                pen_akhir=pen_akhir, pen_awal=pen_awal, b_nrv=b_nrv, tolak=tolak, insentif=insentif,
                klaim_rusak=klaim_rusak, hpp=hpp, kirim_l1=kirim_l1, komisi_l1=komisi_l1, promosi=promosi,
                listing=listing, kirim_e=kirim_e, saluran=saluran, khusus=khusus, garansi=garansi,
                jual_engine=jual_engine, piut=piut, ckpn=ckpn, ckpn0=sum(st['ckpn'].values()), bck=bck,
                peny_jual=peny_jual, bj=bj, ga=ga, ga_tot=ga_tot, alokasi=alokasi, peny_umum=peny_umum, imbal=imbal,
                bu=bu, laba_lepas=laba_lepas, prov_b=prov_b, prov_p=prov_p, prov=prov, prov0=st['prov'],
                lain_in=lain_in, lain=lain, ebit=ebit, peny_tot=peny_tot, ebitda=ebit + peny_tot, bunga_ki=bunga_ki,
                bunga_rk=bunga_rk, bunga_stok=bunga_stok, pdpt_bunga=pdpt_bunga, keu=keu, lsp=lsp, kor=kor, pkp=pkp,
                pph_ytd=pph_ytd, pph=pph, pt=pt, pt0=st['pt'], b_pt=b_pt, lb=lb, ukur=ukur, oci=oci,
                akum_oci=akum_oci, ppn_k=ppn_k, beli_b=beli_b, pool_tunai=pool_tunai, dasar_lain=dasar_lain,
                capex=capex, ppn_m=ppn_m, setor=setor, ppn_awal=st['ppn'], ppn_akhir=ppn_akhir, pph_awal=st['pph'],
                pph25=pph25, pph29=pph29, pph_akhir=pph_akhir, ub=ub, ul=ul, akr=akr, pesangon=pesangon, imb=imb,
                imb0=st['imb'], pers_bruto=pers_bruto, pers=pers, piut_pr=piut_pr, um_pr=um_pr, ump=ump, umpk=umpk,
                pemb=pemb, thr=thr, bon=bon, ug=ug, ubp=ubp, mka=mka, mkl=mkl, mka0=prev['mka'], mkl0=prev['mkl'],
                op=op, hasil=hasil, inv=inv, cair=cair, angs=angs, setmod=setmod, divi=divi, fin0=fin0,
                kas_pre=kas_pre, kasmin=kasmin, rv=rv, fin=fin, kas0=st['kas'], kas=kas, kas_langsung=kas_langsung,
                fa_h=fa_h, fa_ak=fa_ak, adp=adp, ki=ki, rk=rk, sl=sl, sl0=st['sl'], modal=modal, aset=aset,
                liab=liab, ek=ek, rou=LS[t]['rou'], liab_sewa=LS[t]['liab'], prepaid=PP[t]['akhir'], ki0=st['ki'],
                rk0=st['rk'])
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, ki=ki,
              rk=rk, sl=sl, ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K}, prov=prov, pt=pt,
              oci=akum_oci, ump=ump, umpk=umpk, modal=modal)
    prev = dict(mka=mka, mkl=mkl)

# ------------------------------------------------------------------ pemeriksaan sendiri
def periksa():
    out = [('2026-12', 'neraca pembuka aset - liab - ekuitas', BO['aset'] - BO['liab'] - BO['ek']),
           ('2026-12', 'tb_awal berjumlah nol', sum(TB0.values()))]
    # saldo_awal selaras tb_awal, per akun (debit positif, kredit negatif)
    j = lambda id_, d, m: sum(sa(id_, **{d: z}) for z in m)
    pas = {'KAS': sa('L1.15.KAS'), 'PIUTANG': j('L1.14.PIUTANG', 'c', C), 'CKPN': -j('L1.14.CKPN_SALDO', 'c', C),
           'UM_BELI': sa('L1.14.UM_PEMASOK'), 'PREPAID': sa('L1.12.PREPAID_SALDO'), 'ASET_TETAP': j('L1.11.HARGA', 'a', A),
           'AKUM': -j('L1.11.AKUM', 'a', A), 'ADP': j('L1.11.ADP', 'a', A), 'ROU': sa('L1.12.ROU', l=SW),
           'ASET_PAJAK_TANGGUHAN': sa('L1.13.PAJAK_TANGGUHAN_SALDO'), 'PERS_DAGANG': j('L2.E1.SALDO_DAGANG', 'p', P),
           'PENYISIHAN_PERS': -j('L2.E1.PENYISIHAN_SALDO', 'p', P), 'PIUTANG_PRINSIPAL': j('L2.E1.PIUTANG_PRINSIPAL', 'r', RR),
           'UM_PRINSIPAL': j('L2.E1.UM_PRINSIPAL', 'r', RR), 'UTANG_USAHA': -sa('L1.14.UTANG_BAHAN'),
           'UTANG_LAIN': -sa('L1.14.UTANG_LAIN'), 'UM_JUAL': -j('L1.14.UM_PELANGGAN', 'c', C), 'AKRUAL': -sa('L1.12.AKRUAL'),
           'UTANG_THR': -j('L1.9.UTANG_THR', 'k', K), 'UTANG_GAJI': -j('L1.9.UTANG_GAJI', 'k', K),
           'UTANG_BPJS': -j('L1.9.UTANG_BPJS', 'k', K), 'UTANG_BONUS': -j('L1.9.UTANG_BONUS', 'k', K),
           'LIAB_IMBALAN': -sa('L1.9.LIAB_IMBALAN'), 'UTANG_PPH': -sa('L1.13.UTANG_PPH'), 'UTANG_PPN': -sa('L1.13.SALDO_PPN'),
           'UTANG_BANK': -j('L1.12.PINJAMAN', 'f', FAS), 'LIAB_SEWA': -sa('L1.12.LIAB_SEWA', l=SW), 'PROVISI': -sa('L1.12.PROVISI'),
           'UTANG_PEMBIAYAAN': -sa('L2.E1.SALDO_PEMBIAYAAN'), 'MODAL': -sa('L1.13.MODAL'), 'AKUM_OCI': -sa('L1.13.AKUM_OCI'),
           'SALDO_LABA': -sa('L1.13.SALDO_LABA')}
    for ak in sorted(set(pas) | set(TB0)):
        out.append(('2026-12', f'tb_awal - saldo_awal {ak}', TB0.get(ak, F(0)) - pas.get(ak, F(0))))
    pph0 = sa('L1.13.UTANG_PPH'); ppn0 = sa('L1.13.SALDO_PPN'); pin0 = j('L1.12.PINJAMAN', 'f', FAS); sl0 = sa('L1.13.SALDO_LABA')
    pr0 = {r: sa('L2.E1.PIUTANG_PRINSIPAL', r=r) for r in RR}
    for t in T:
        x = R[t]
        # mutasi saldo, dirantai dari saldo pembuka
        pph0 += x['pph'] - x['pph25'] - x['pph29']; out.append((t, 'mutasi utang PPh', pph0 - x['pph_akhir']))
        ppn0 += x['ppn_k'] - x['ppn_m'] - x['setor']; out.append((t, 'mutasi saldo PPN', ppn0 - x['ppn_akhir']))
        pin0 += x['cair'] - x['angs'] + x['rv']; out.append((t, 'mutasi pinjaman', pin0 - x['ki'] - x['rk']))
        sl0 += x['lb'] - x['divi']; out.append((t, 'mutasi saldo laba', sl0 - x['sl']))
        for r in RR:
            z = PRN[t][r]; pr0[r] += z['terhitung'] - z['tolak'] - z['terima_kas']
            out.append((t, f'mutasi piutang {r}', pr0[r] - z['piut']))
        # K-22: jam orang muat dan kirim = jumlah (trip x jam awak per trip)
        out.append((t, 'jam awak - trip x jam', CAP[t]['jo_s']['muat dan kirim'] - sum(SHIP[t][c]['jam'] for c in C)))
        # K-28b lewat jalan lain: jumlah per kanal, dan rata-rata MDF + backend x porsi unit special bid
        for p in P:
            v = INV[t][p]
            lain = sum(REV[t][(p, c)]['v'] * (v['mdf'] + (v['bid'] if c == 'proyek special bid' else 0)) for c in C)
            out.append((t, f'insentif per kanal {p}', lain - v['insentif']))
            out.append((t, f'insentif per unit {p}', v['ins_unit'] - v['mdf'] - v['bid'] * dv(v['u_bid'], v['jual'])))
        out.append((t, 'aset - liab - ekuitas', x['aset'] - x['liab'] - x['ek']))
        out.append((t, 'kas tidak langsung - kas langsung', x['kas'] - x['kas_langsung']))
        out.append((t, 'kas awal + arus kas bersih - kas akhir', x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']))
        for p in P:
            v = INV[t][p]
            out.append((t, f'mutasi unit {p}', v['su'] + v['masuk'] - v['jual'] + v['layak'] - v['susut'] - v['hapus'] - v['akhir']))
            out.append((t, f'unit dibeli = layak + diklaim {p}', v['beli'] - v['masuk'] - v['klaim_u']))
            out.append((t, f'saldo Rp = stok akhir x biaya rata-rata {p}', v['ev'] - v['akhir'] * v['avg']))
            out.append((t, f'target stok tercapai {p}', v['akhir'] - v['target']))
            assert v['butuh'] > 0, (t, p)
        out.append((t, 'rabat per produk - rabat per prinsipal',
                    sum(INV[t][p]['rabat'] for p in P) - sum(PRN[t][r]['rab'] for r in RR)))
        out.append((t, 'klaim terhitung - komponen',
                    sum(PRN[t][r]['terhitung'] for r in RR) - sum(INV[t][p][k_] for p in P
                        for k_ in ('klaim_rp', 'klaim_rusak', 'insentif', 'komp', 'rabat'))))
        c_ = CO[t]['_']
        out.append((t, 'pool dasar - (alokasi + menganggur)',
                    sum(c_['pool'].values()) - sum(CO[t][p]['ovh_alok'] for p in P) - c_['idle']))
        out.append((t, 'gerak - alokasi gerak', c_['gerak_tot'] - sum(CO[t][p]['ovh_gerak'] for p in P)))
        out.append((t, 'SDM langsung - upah produk', SD[t]['LANGSUNG']['tot'] - sum(CO[t][p]['upah'] for p in P)))
    return out

if __name__ == '__main__':
    for t in T:
        x = R[t]; cap = CAP[t]
        print('==', t, 'IINF', float(IINF[t]), 'hk', cap['hk'], 'jam awak/unit', round(float(JAWAK[t]), 5))
        for p in P:
            v = INV[t][p]
            print('  ', p, 'jual', round(float(v['jual']), 3), 'retur', round(float(v['uret']), 3), 'target', round(float(v['target']), 1),
                  'beli', round(float(v['beli']), 1), 'akhir', round(float(v['akhir']), 1), 'hp', float(v['hp']),
                  'avg', round(float(v['avg']), 2), 'ev', rnd(v['ev']), 'pen', rnd(v['pen']))
        for r in RR:
            q = PRN[t][r]; print('  ', r, 'penc', round(float(q['penc']), 4), 'terhitung', rnd(q['terhitung']), 'tolak', rnd(q['tolak']), 'piut', rnd(q['piut']))
        print(' util', {s: round(float(v), 4) for s, v in cap['util'].items()})
        print(' umax', round(float(cap['umax']), 4), 'ruang', round(float(cap['util_ruang']), 4), 'fs', round(float(cap['fs']), 4),
              'idle', rnd(CO[t]['_']['idle']))
        for c in C:
            s_ = SHIP[t][c]
            print('  ', c, 'unit', round(float(s_['u']), 3), 'trip a/b', round(float(s_['trip_a']), 3), round(float(s_['trip_b']), 3),
                  'kirim', rnd(s_['kirim']), 'saluran', rnd(s_['saluran']), 'neto', rnd(NETO_C[t][c]))
        print(' pend', rnd(x['pend']), 'hpp', rnd(x['hpp']), 'bj', rnd(x['bj']), 'bu', rnd(x['bu']), 'ebit', rnd(x['ebit']),
              'keu', rnd(x['keu']), 'lb', rnd(x['lb']), 'pph', rnd(x['pph']))
        print(' kas', rnd(x['kas']), 'op', rnd(x['op']), 'rv', rnd(x['rv']), 'rk', rnd(x['rk']), 'ppn', rnd(x['ppn_akhir']),
              'utang pph', rnd(x['pph_akhir']), 'aset', rnd(x['aset']), 'liab', rnd(x['liab']), 'ek', rnd(x['ek']))
    bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
    print('periksa: selisih tidak nol =', bad)
