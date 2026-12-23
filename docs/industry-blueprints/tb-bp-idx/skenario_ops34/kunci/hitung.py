# Hitung tangan KUNCI OPS-34 (penyusun kunci), langsung dari backtest/OPS-34/KEBIJAKAN.md
# dan masukan/ yang sudah ada (dibaca apa adanya, tidak diubah).
# Tidak membaca registry/mesin/paket. Presisi penuh (Fraction); pembulatan hanya saat menulis kunci.
# Lapis umum diadaptasi dari skenario_ops31/hitung.py (butir bertanda † dibaca ulang);
# bagian B-E (diler mobil: SPK, jasa bengkel, refund leasing, mekanik, wholesale financing) ditulis baru.
import csv
from fractions import Fraction as F

OUT = '/home/claude/backtest/OPS-34'
MAS = OUT + '/masukan'

def rd(path): return list(csv.DictReader(open(path, encoding='utf-8')))

# ------------------------------------------------------------------ baca masukan
PER = rd(MAS + '/periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ANG = rd(MAS + '/anggota.csv')
def mem(d): return [r['anggota'] for r in ANG if r['dimensi'] == d]
P, C, RR, S, V, G, K = mem('p'), mem('c'), mem('r'), mem('s'), mem('v'), mem('g'), mem('k')
A, FAS = mem('a'), mem('f')
DEPT = mem('d')
SEWA = mem('l')[0]
ATTR = {}
for r in ANG:
    for kv in (r['atribut'].split(';') if r['atribut'] else []):
        k_, v_ = kv.split('=', 1); ATTR[(r['dimensi'], r['anggota'], k_)] = v_

ISI = {}
for r in rd(MAS + '/isian.csv'):
    ISI[(r['id'], r['indeks'], r['periode'])] = r['nilai']

def ixs(**kw):
    order = sorted(kw)              # urutan huruf dimensi (p,c / p,r / p,s)
    # urutan resmi mengikuti kolom dimensi; untuk pasangan yang dipakai di sini: p lebih dulu
    order = sorted(kw, key=lambda d: 'pvcrsgkudaflx'.index(d))
    return '|'.join(f'{d}={kw[d]}' for d in order)

def raw(id_, t, **kw):
    ix = ixs(**kw)
    if t is not None and (id_, ix, t) in ISI: return ISI[(id_, ix, t)]
    if (id_, ix, '*') in ISI: return ISI[(id_, ix, '*')]
    return None

def g(id_, t=None, **kw):
    v = raw(id_, t, **kw)
    return F(v) if v not in (None, '') else F(0)       # K-04 kosong = nol

def gt(id_, t=None, **kw):
    return raw(id_, t, **kw)

SAW = {}
for r in rd(MAS + '/saldo_awal.csv'): SAW[(r['id'], r['indeks'])] = F(r['nilai'])
def sa(id_, **kw): return SAW.get((id_, ixs(**kw)), F(0))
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
def dv(a, b): return F(a) / F(b) if b != 0 else F(0)     # pembagi dijaga

# ------------------------------------------------------------------ indeks dan kalender (K-05, K-07, K-08)
IINF, IUPAH, HK = {}, {}, {}
a_, b_ = F(1), F(1)
for t in T:
    a_ *= 1 + g('L1.1.INFLASI', t); b_ *= 1 + g('L1.1.NAIK_UPAH', t)
    IINF[t] = a_; IUPAH[t] = b_
    HK[t] = DAYS[t] - g('L1.1.HARI_LIBUR', t)
SK = {t: dict(vol=g('L1.17.SKEN_VOL', t), harga=g('L1.17.SKEN_HARGA', t), bahan=g('L1.17.SKEN_BAHAN', t),
              energi=g('L1.17.SKEN_ENERGI', t), upah=g('L1.17.SKEN_UPAH', t)) for t in T}
TPPN = g('L1.13.TARIF_PPN'); PMASUK = g('L1.13.PORSI_PPN_MASUKAN')

# ------------------------------------------------------------------ B. penjualan (K-10..K-14)
REV = {t: {} for t in T}
for t in T:
    for p in P:
        for c in C:
            spk = g('L3.OPS34.SPK_TERBUKA', t, p=p, c=c); konv = g('L3.OPS34.KONVERSI_SPK', t, p=p, c=c)
            faktur = spk * konv
            pemenuhan = g('L2.E1.PEMENUHAN', t, p=p, c=c)
            v = faktur * pemenuhan * (1 + SK[t]['vol'])
            h = g('L3.OPS34.HARGA_DAFTAR', t, p=p, c=c) * (1 + SK[t]['harga'])
            kot = v * h
            dpct = g('L3.OPS34.DISKON_PELANGGAN', t, p=p, c=c)
            pot = kot * dpct
            ppct = g('L2.E1.PROMO_PCT', t, p=p, c=c)
            promo = (kot - pot) * ppct
            rpct = g('L2.E1.RETUR_PCT', t, p=p, c=c)
            ret = (kot - pot - promo) * rpct
            REV[t][(p, c)] = dict(spk=spk, konv=konv, faktur=faktur, pemenuhan=pemenuhan, v=v, h=h, kot=kot, dpct=dpct,
                                  pot=pot, ppct=ppct, promo=promo, rpct=rpct, ret=ret, neto=kot - pot - promo - ret,
                                  uret=v * rpct)
JUAL = {t: {p: sum(REV[t][(p, c)]['v'] for c in C) for p in P} for t in T}
KIRIMU = {t: {c: sum(REV[t][(p, c)]['v'] for p in P) for c in C} for t in T}
URET = {t: {p: sum(REV[t][(p, c)]['uret'] for c in C) for p in P} for t in T}
NETO_C = {t: {c: sum(REV[t][(p, c)]['neto'] for p in P) for c in C} for t in T}
NETO_P = {t: {p: sum(REV[t][(p, c)]['neto'] for c in C) for p in P} for t in T}

# ------------------------------------------------------------------ biaya saluran, pengiriman, garansi (K-15, K-15a, K-15c)
SHIP = {t: {} for t in T}
for t in T:
    I = IINF[t]
    for c in C:
        u = KIRIMU[t][c]; ps = g('L2.E1.PORSI_SENDIRI', t, c=c)
        titik = dv(u, g('L2.E1.UKURAN_DROP', t, c=c))
        trip_a = dv(titik * ps, g('L2.E1.DROP_TRIP', t, c=c))
        trip_b = dv(u * ps, g('L2.E1.KAP_MUAT', t, c=c))
        trip = max(trip_a, trip_b)
        km = trip * g('L2.E1.KM_TRIP', t, c=c)
        bbm = km * g('L2.E1.LITER_KM', t, c=c) * g('L2.E1.HARGA_BBM', t) * I * (1 + SK[t]['energi'])
        rawat = km * g('L2.E1.PERAWATAN_KM', t, c=c) * I
        tol = trip * g('L2.E1.TOL_TRIP', t, c=c)
        jasa = u * (1 - ps) * g('L2.E1.TARIF_ANGKUT', t, c=c)
        saluran = NETO_C[t][c] * g('L2.E1.KOMISI_SALURAN_PCT', t, c=c)
        khusus = g('L2.E1.BEBAN_JUAL_LAIN', t, c=c)
        SHIP[t][c] = dict(u=u, ps=ps, titik=titik, trip_a=trip_a, trip_b=trip_b, trip=trip, km=km, bbm=bbm, rawat=rawat,
                          tol=tol, jasa=jasa, kirim=bbm + rawat + tol + jasa, saluran=saluran, khusus=khusus)
GAR = {t: {p: NETO_P[t][p] * g('L2.E1.GARANSI_PCT', t, p=p) for p in P} for t in T}

# ------------------------------------------------------------------ jasa bengkel dan refund (K-17), mekanik (K-18)
JASA = {t: {} for t in T}
for t in T:
    for v in V:
        uph = g('L3.OPS34.UNIT_ENTRY_HARI', t, v=v); jpe = g('L3.OPS34.JAM_PER_ENTRY', t, v=v)
        vol = uph * DAYS[t] * jpe
        if v == 'servis': tarif = g('L3.OPS34.TARIF_SERVIS', t)
        elif v == 'garansi': tarif = g('L3.OPS34.TARIF_GARANSI_ATPM', t)
        elif v == 'refund': tarif = g('L3.OPS34.NILAI_PEMBIAYAAN_UNIT', t) * g('L3.OPS34.REFUND_LEASING_PCT', t)
        else: tarif = F(0)
        pdpt = vol * tarif * (1 + SK[t]['harga'])
        bju = g('L2.E1.BIAYA_JASA_UNIT', t, v=v)
        hpp = vol * bju * IINF[t]
        JASA[t][v] = dict(uph=uph, jpe=jpe, vol=vol, tarif=tarif, pdpt=pdpt, bju=bju, hpp=hpp,
                          kap=g('L3.OPS34.KAPASITAS_JASA', t, v=v))
MEK = {t: dv(sum(JASA[t][v]['kap'] for v in V), g('L3.OPS34.JAM_HADIR_MEKANIK_BULAN', t)) for t in T}
REFUND_UNIT = {t: g('L3.OPS34.NILAI_PEMBIAYAAN_UNIT', t) * g('L3.OPS34.REFUND_LEASING_PCT', t) for t in T}

# ------------------------------------------------------------------ D. pembelian dan persediaan (K-24..K-28d)
RABAT_R = {t: {r: g('L3.OPS34.CAPAI_TARGET', t, r=r) * g('L3.OPS34.TARIF_RABAT_TARGET', t, r=r) for r in RR} for t in T}
INV = {t: {} for t in T}
BMASUK = {t: {} for t in T}
for p in P:
    su, sv, pen0 = sa('L2.E1.STOK_UNIT', p=p), sa('L2.E1.SALDO_DAGANG', p=p), sa('L2.E1.PENYISIHAN_SALDO', p=p)
    for i, t in enumerate(T):
        jual = JUAL[t][p]; jual_n = JUAL[T[nxt_i(i)]][p]
        uret = URET[t][p]; layak = uret * g('L2.E1.LAYAK_PCT', t, p=p); rusak = uret - layak
        susut = su * g('L3.OPS34.SELISIH_OPNAME_PCT', t, p=p); hapus = su * g('L2.E1.HAPUS_PCT', t, p=p)
        lead = g('L3.OPS34.LEAD_TIME_PRINSIPAL', t, p=p); siklus = g('L3.OPS34.SIKLUS_PESAN_SKU', t, p=p)
        pengaman = g('L3.OPS34.HARI_PENGAMAN_DASAR', t, p=p) + g('L3.OPS34.HARI_STOK_TAMBAH', t, p=p)
        hari = lead + siklus + pengaman
        target = jual_n * hari / DAYS[t]
        butuh = max(F(0), jual - layak + hapus + susut + target - su)
        sel_terima = g('L3.OPS34.RUSAK_TERIMA_PCT', t, p=p) + g('L3.OPS34.KURANG_TERIMA_PCT', t, p=p)
        ft = 1 - sel_terima
        beli = butuh / ft
        masuk = beli * ft
        klaim_u = beli * sel_terima
        akhir = su + masuk - jual + layak - susut - hapus
        bm = (g('L3.OPS34.JAM_PDI', t, p=p) * g('L3.OPS34.TARIF_PDI_JAM', t, p=p) + g('L3.OPS34.REKONDISI_UNIT', t, p=p)
              + g('L3.OPS34.BBN_AKTUAL_UNIT', t, p=p) - g('L3.OPS34.BBN_DALAM_OTR_UNIT', t, p=p))
        BMASUK[t][p] = bm
        hdasar = g('L3.OPS34.HARGA_PEROLEHAN', t, p=p)
        ongkos = g('L2.E1.ONGKOS_MASUK', t, p=p)
        hp = hdasar * (1 + SK[t]['bahan']) + ongkos + bm                      # K-26
        beli_rp = beli * hp
        porsi = {r: g('L2.E1.PORSI_PRINSIPAL', t, p=p, r=r) for r in RR}
        rabat_pct = sum(porsi[r] * RABAT_R[t][r] for r in RR)
        rabat = beli_rp * rabat_pct
        klaim_rp = klaim_u * hp
        komp = su * g('L2.E1.PP_UNIT', t, p=p)
        avg = dv(sv + beli_rp - klaim_rp - rabat - komp, su + masuk)         # K-28
        hpp = (jual - uret) * avg
        b_rusak = rusak * avg; b_susut = susut * avg; b_hapus = hapus * avg
        ev = sv + beli_rp - klaim_rp - rabat - komp - hpp - b_rusak - b_susut - b_hapus
        usang = g('L3.OPS34.PORSI_UMUR_LAMA', t, p=p); nrv = g('L3.OPS34.NRV_POTONGAN', t, p=p)
        pen = ev * usang * nrv                                                # K-28a
        insentif = jual * g('L3.OPS34.INSENTIF_TARGET_UNIT', t, p=p)        # K-28b
        klaim_rusak = b_rusak * g('L2.E1.KLAIM_RUSAK_PCT', t, p=p)
        dibiayai = g('L3.OPS34.PORSI_WHOLESALE', t, p=p)
        INV[t][p] = dict(su=su, sv=sv, jual=jual, jual_n=jual_n, uret=uret, layak=layak, rusak=rusak, susut=susut, hapus=hapus,
                         lead=lead, siklus=siklus, pengaman=pengaman, hari=hari, target=target, butuh=butuh,
                         sel_terima=sel_terima, ft=ft, beli=beli, masuk=masuk, klaim_u=klaim_u, akhir=akhir, bm=bm,
                         hdasar=hdasar, ongkos=ongkos, hp=hp, beli_rp=beli_rp, porsi=porsi, rabat_pct=rabat_pct, rabat=rabat,
                         klaim_rp=klaim_rp, komp=komp, avg=avg, hpp=hpp, b_rusak=b_rusak, b_susut=b_susut, b_hapus=b_hapus,
                         ev=ev, pen0=pen0, pen=pen, usang=usang, nrv=nrv, insentif=insentif, klaim_rusak=klaim_rusak,
                         dibiayai=dibiayai, biaya=ev * dibiayai, ruang=akhir * g('L2.E1.RUANG_UNIT', t, p=p))
        su, sv, pen0 = akhir, ev, pen

PRN = {t: {} for t in T}
piut_pr = {r: sa('L2.E1.PIUTANG_PRINSIPAL', r=r) for r in RR}; um_pr = {r: sa('L2.E1.UM_PRINSIPAL', r=r) for r in RR}
FIN = {}
pemb = sa('L2.E1.SALDO_PEMBIAYAAN')
for i, t in enumerate(T):
    for r in RR:
        bagi = sum((INV[t][p]['klaim_rp'] + INV[t][p]['klaim_rusak'] + INV[t][p]['insentif'] + INV[t][p]['komp'])
                   * INV[t][p]['porsi'][r] for p in P)
        beli_r = sum(INV[t][p]['beli_rp'] * INV[t][p]['porsi'][r] for p in P)
        rab = beli_r * RABAT_R[t][r]
        terhitung = bagi + rab
        tolak = terhitung * g('L2.E1.TOLAK_PCT', t, r=r)
        hari_tagih = g('L3.OPS34.HARI_TAGIH', t, r=r)
        piut = (terhitung - tolak) * hari_tagih / DAYS[t]
        um = g('L2.E1.UM_PRINSIPAL', t, r=r)
        PRN[t][r] = dict(bagi=bagi, beli_r=beli_r, rab=rab, terhitung=terhitung, tolak=tolak, hari=hari_tagih,
                         piut0=piut_pr[r], piut=piut, um0=um_pr[r], um=um, terima_kas=terhitung - tolak - (piut - piut_pr[r]))
        piut_pr[r] = piut; um_pr[r] = um
    saldo = sum(INV[t][p]['biaya'] for p in P)
    bunga_pct = g('L3.OPS34.BUNGA_WHOLESALE', t)
    FIN[t] = dict(awal=pemb, saldo=saldo, pct=bunga_pct, bunga=pemb * bunga_pct / 12)
    pemb = saldo

# ------------------------------------------------------------------ C. kapasitas (K-20..K-23, K-31)
CAP = {t: {} for t in T}
for t in T:
    hk = HK[t]
    sh = {s: g('L2.E1.SHIFT', t, s=s) for s in S}; js = {s: g('L2.E1.JAM_SHIFT', t, s=s) for s in S}
    ln = {s: g('L2.E1.LINI', t, s=s) for s in S}
    avail = {s: hk * sh[s] * js[s] * ln[s] * (1 - g('L2.E1.HENTI_PCT', t, s=s)) for s in S}
    kapu = {s: avail[s] * g('L2.E1.KAP_JAM', t, s=s) for s in S}
    ua = {(p, s): INV[t][p]['beli'] * g('L2.E1.BOBOT_MASUK', t, s=s) + JUAL[t][p] * g('L2.E1.BOBOT_KELUAR', t, s=s)
          + URET[t][p] * g('L2.E1.BOBOT_RETUR', t, s=s) for p in P for s in S}
    ua_s = {s: sum(ua[(p, s)] for p in P) for s in S}
    JM = {(p, s): g('L2.E1.JAM_MESIN_UNIT', t, p=p, s=s) for p in P for s in S}
    JO = {(p, s): g('L2.E1.JAM_ORANG_UNIT', t, p=p, s=s) for p in P for s in S}
    jm_s = {s: sum(ua[(p, s)] * JM[(p, s)] for p in P) for s in S}
    jo_s = {s: sum(ua[(p, s)] * JO[(p, s)] for p in P) for s in S}
    jm_p = {p: sum(ua[(p, s)] * JM[(p, s)] for s in S) for p in P}
    jo_p = {p: sum(ua[(p, s)] * JO[(p, s)] for s in S) for p in P}
    opr = {s: g('L2.E1.ORANG_PER_LINI', t, s=s) * ln[s] * sh[s] for s in S}
    jo_av = {s: opr[s] * js[s] * hk for s in S}
    r1 = {s: dv(jm_s[s], avail[s]) for s in S}; r2 = {s: dv(ua_s[s], kapu[s]) for s in S}
    r3 = {s: dv(jo_s[s], jo_av[s]) for s in S}
    util = {s: max(r1[s], r2[s], r3[s]) for s in S}
    umax = max(util.values())
    ruang = sum(INV[t][p]['ruang'] for p in P)
    util_ruang = dv(ruang, g('L2.E1.KAP_RUANG', t))
    acuan = max(umax, util_ruang)
    kapn = g('L2.E1.KAP_NORMAL', t)
    fs = min(F(1), acuan / kapn)
    CAP[t] = dict(hk=hk, avail=avail, kapu=kapu, ua=ua, ua_s=ua_s, jm_s=jm_s, jo_s=jo_s, jm_p=jm_p, jo_p=jo_p, opr=opr,
                  jo_av=jo_av, r1=r1, r2=r2, r3=r3, util=util, umax=umax, ruang=ruang, util_ruang=util_ruang, acuan=acuan,
                  kapn=kapn, fs=fs, jm_tot=sum(jm_p.values()), jo_tot=sum(jo_p.values()))

# ------------------------------------------------------------------ I, J. aset tetap, sewa, prepaid (K-60..K-65)
AS = {}
for a in A:
    AS[a] = dict(tuj=gt('L1.11.TUJUAN', None, a=a), umur=int(g('L1.11.UMUR', None, a=a)), sisa=g('L1.11.NILAI_SISA', None, a=a),
                 tgl=gt('L1.11.TGL', None, a=a), h0=sa('L1.11.HARGA', a=a), ak0=sa('L1.11.AKUM', a=a),
                 adp0=sa('L1.11.ADP', a=a), siap=gt('L1.11.BULAN_SIAP', None, a=a), lepas=gt('L1.11.BULAN_LEPAS', None, a=a))
FA = {t: {} for t in T}
for a in A:
    d0 = AS[a]
    harga, akum, adp = d0['h0'], d0['ak0'], d0['adp0']
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=g('L1.11.CAPEX', t, a=a), peny=F(0),
                 lepas_h=F(0), lepas_ak=F(0), hasil=g('L1.11.HASIL_JUAL', t, a=a), laba=F(0), pindah=F(0))
        adp += d['capex']
        if d0['siap'] == t:
            d['pindah'] = adp; harga += adp; adp = F(0)
        if d0['lepas'] == t:
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum)
            harga, akum = F(0), F(0)
        else:
            d['hasil'] = F(0)
            start = d0['tgl'] if d0['tgl'] else d0['siap']
            if harga > 0 and start and mi(t) >= mi(start) and mi(t) < mi(start) + d0['umur']:
                d['peny'] = (harga - d0['sisa']) / d0['umur']
                akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=d0['tuj'])
        FA[t][a] = d

SEWA_TUJUAN = gt('L1.12.TUJUAN_SEWA', None, l=SEWA); SEWA_MULAI = gt('L1.12.MULAI_SEWA', None, l=SEWA)
SEWA_MASA = int(g('L1.12.MASA_SEWA', None, l=SEWA)); SEWA_DISK = g('L1.12.DISKONTO', None, l=SEWA)
SEWA_BAYAR0 = g('L1.12.BAYAR_SEWA', SEWA_MULAI, l=SEWA)       # nilai kini memakai pembayaran bulan mulai
rs = SEWA_DISK / 12
PV = SEWA_BAYAR0 * (1 - (1 + rs) ** (-SEWA_MASA)) / rs * (1 + rs)
LS = {}
liab, rou = sa('L1.12.LIAB_SEWA', l=SEWA), sa('L1.12.ROU', l=SEWA)
for t in T:
    d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0))
    if mi(t) >= mi(SEWA_MULAI) and mi(t) < mi(SEWA_MULAI) + SEWA_MASA:
        d['bunga'] = liab * rs                         # bulan mulai: saldo lalu nol
        if t == SEWA_MULAI:
            d['tambah'] = PV
        liab += d['tambah'] + d['bunga']; rou += d['tambah']
        d['bayar'] = g('L1.12.BAYAR_SEWA', t, l=SEWA); liab -= d['bayar']
        d['peny'] = PV / SEWA_MASA; rou -= d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
    LS[t] = d

PP = {}
pre0 = sa('L1.12.PREPAID_SALDO'); pre = pre0
masa = g('L1.12.MASA_MANFAAT'); sisa_awal = g('L1.12.SISA_MASA_AWAL')
cicil0 = pre0 / (sisa_awal if sisa_awal else masa)
sisa_pembuka = pre0
for i, t in enumerate(T):
    a0 = min(cicil0, sisa_pembuka); sisa_pembuka -= a0
    amort = a0
    for tb in T[:i + 1]:
        v = g('L1.12.PREPAID_BAYAR', tb) if ('L1.12.PREPAID_BAYAR', '', tb) in ISI else F(0)
        if v and mi(t) < mi(tb) + int(masa):
            amort += v / masa
    bayar = g('L1.12.PREPAID_BAYAR', t) if ('L1.12.PREPAID_BAYAR', '', t) in ISI else F(0)
    PP[t] = dict(awal=pre, bayar=bayar, amort=amort, akhir=pre + bayar - amort)
    pre = PP[t]['akhir']

def peny_tuj(t, tuj):
    return sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == tuj) + (LS[t]['peny'] if SEWA_TUJUAN == tuj else 0)

# ------------------------------------------------------------------ H. SDM (K-50..K-58)
BASIS = {s: (gt('L2.E1.BASIS_UPAH', None, s=s) or ATTR.get(('s', s, 'L2.E1.BASIS_UPAH'))) for s in S}
SD = {t: {} for t in T}
thr_b = {k: sa('L1.9.UTANG_THR', k=k) for k in K}; bon_b = {k: sa('L1.9.UTANG_BONUS', k=k) for k in K}
for i, t in enumerate(T):
    nmon = int(t[-2:])
    bthr = int(g('L1.9.BULAN_THR', t)); bbon = int(g('L1.9.BULAN_BONUS', t))
    for k in K:
        hc_khusus = MEK[t] if k == 'JUAL' else F(0)                       # K-18, K-50
        hc = g('L1.9.HC_DASAR', t, k=k) + hc_khusus
        dasar = (g('L1.9.GAJI_POKOK', t, k=k) + g('L1.9.TUNJANGAN', t, k=k)) * IUPAH[t] * (1 + SK[t]['upah'])
        gaji = hc * dasar * (1 + g('L1.9.LEMBUR_PCT', t, k=k))
        harian = borong = F(0)
        if k == 'LANGSUNG':   # K-52
            harian = sum(CAP[t]['jo_s'][s] for s in S if BASIS[s] == 'JAM') * g('L1.9.TARIF_JAM_HARIAN', t) * IUPAH[t] * (1 + SK[t]['upah'])
            borong = sum(CAP[t]['ua_s'][s] * g('L2.E1.TARIF_BORONG', t, s=s) for s in S if BASIS[s] == 'BORONG') * IUPAH[t] * (1 + SK[t]['upah'])
        upah_hb = harian + borong
        thr = hc * dasar * g('L1.9.FAKTOR_THR', t, k=k) / 12
        bon = hc * dasar * g('L1.9.FAKTOR_BONUS', t, k=k) / 12
        def cap_(batas): return min(dasar, batas) if batas else dasar
        kes = hc * cap_(g('L1.9.BATAS_KES', t)) * g('L1.9.TARIF_KES', t)
        jht = hc * cap_(g('L1.9.BATAS_JHT', t)) * g('L1.9.TARIF_JHT', t)
        jkk = hc * cap_(g('L1.9.BATAS_JKK', t)) * g('L1.9.TARIF_JKK', t)
        jkm = hc * cap_(g('L1.9.BATAS_JKM', t)) * g('L1.9.TARIF_JKM', t)
        jp = hc * cap_(g('L1.9.BATAS_JP', t)) * g('L1.9.TARIF_JP', t)
        bpjs = kes + jht + jkk + jkm + jp
        thr_aw = thr_b[k]
        thr_bayar = thr_aw + thr if nmon == bthr else F(0)
        thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]
        bon_bayar = bon_aw + bon if nmon == bbon else F(0)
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
# urutan pool menentukan basis (K-29); nama anggota dari anggota.csv dipetakan menurut posisi
BASIS_URUT = ['jam orang', 'jam orang', 'jam alat', 'jam alat', 'jam alat', 'jam alat', 'luas', 'luas', 'unit terjual', 'luas']
POOL_BASIS = {G[i]: BASIS_URUT[i] for i in range(10)}
CO = {t: {} for t in T}
for t in T:
    I = IINF[t]; cap = CAP[t]; pb = g('L2.E1.PORSI_BERSAMA', t)
    pool = {G[0]: SD[t]['TIDAK_LANGSUNG']['tot'] * pb, G[1]: SD[t]['STAF_PABRIK']['tot'] * pb,
            G[2]: peny_tuj(t, 'PABRIK') * pb}
    for g_, id_ in POOL_ID.items():
        f_ = (1 + SK[t]['energi']) if g_ == 'listrik' else 1
        pool[g_] = g(id_, t) * I * f_
    gerak = {g_: g(POOL_TARIF_ID[g_], t) * cap['jm_tot'] * I * ((1 + SK[t]['energi']) if g_ == 'listrik' else 1)
             for g_ in POOL_TARIF_ID}
    gerak_tot = sum(gerak.values())
    ovh_gerak = {p: dv(gerak_tot * cap['jm_p'][p], cap['jm_tot']) for p in P}
    bas = {'jam orang': cap['jo_p'], 'jam alat': cap['jm_p'], 'luas': {p: g('L2.E1.LUAS_PRODUK', t, p=p) for p in P},
           'unit terjual': JUAL[t]}
    var = {g_: pool[g_] * g('L2.E1.POOL_VAR_PCT', t, g=g_) for g_ in G}
    tet = {g_: pool[g_] - var[g_] for g_ in G}
    serap = {g_: tet[g_] * cap['fs'] for g_ in G}
    nolbasis = [g_ for g_ in G if sum(bas[POOL_BASIS[g_]].values()) == 0]
    idle = sum(tet[g_] - serap[g_] for g_ in G) + sum(var[g_] + serap[g_] for g_ in nolbasis)
    alok = {p: {g_: (dv((var[g_] + serap[g_]) * bas[POOL_BASIS[g_]][p], sum(bas[POOL_BASIS[g_]].values())))
                for g_ in G} for p in P}
    Lg = SD[t]['LANGSUNG']
    for p in P:
        upah = Lg['tot'] * pb * cap['jo_p'][p] / cap['jo_tot']
        ovh_alok = sum(alok[p].values())
        ovh = ovh_alok + ovh_gerak[p]
        CO[t][p] = dict(upah=upah, alok=alok[p], ovh_alok=ovh_alok, ovh_gerak=ovh_gerak[p], ovh=ovh, layan=upah + ovh)
    CO[t]['_'] = dict(pool=pool, gerak=gerak, gerak_tot=gerak_tot, var=var, tet=tet, serap=serap, idle=idle, bas=bas)

# ------------------------------------------------------------------ laporan (F..N)
CKPN_PCT = {c: g('L1.14.CKPN_PCT', None, c=c) for c in C}
st = dict(kas=sa('L1.15.KAS'), piut={c: sa('L1.14.PIUTANG', c=c) for c in C}, ckpn={c: sa('L1.14.CKPN_SALDO', c=c) for c in C},
          akr=sa('L1.12.AKRUAL'), ub=sa('L1.14.UTANG_BAHAN'), ul=sa('L1.14.UTANG_LAIN'), imb=sa('L1.9.LIAB_IMBALAN'),
          ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'),
          loan={f: sa('L1.12.PINJAMAN', f=f) for f in FAS}, modal=sa('L1.13.MODAL'),
          ug={k: sa('L1.9.UTANG_GAJI', k=k) for k in K}, ubp={k: sa('L1.9.UTANG_BPJS', k=k) for k in K},
          lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0), prov=sa('L1.12.PROVISI'), pt=sa('L1.13.PAJAK_TANGGUHAN_SALDO'),
          oci=sa('L1.13.AKUM_OCI'), ump={c: sa('L1.14.UM_PELANGGAN', c=c) for c in C}, umpk=sa('L1.14.UM_PEMASOK'),
          sl=sa('L1.13.SALDO_LABA'))
JENIS = {f: gt('L1.12.JENIS', None, f=f) for f in FAS}
FBJ = [f for f in FAS if JENIS[f] == 'BERJANGKA']; FRV = [f for f in FAS if JENIS[f] == 'REVOLVER']

def bs_open():
    piut = sum(st['piut'].values()); ck = sum(st['ckpn'].values())
    pers = sum(sa('L2.E1.SALDO_DAGANG', p=p) for p in P) - sum(sa('L2.E1.PENYISIHAN_SALDO', p=p) for p in P)
    lain_e = sum(sa('L2.E1.PIUTANG_PRINSIPAL', r=r) + sa('L2.E1.UM_PRINSIPAL', r=r) for r in RR)
    mka = piut - ck + pers + lain_e + st['umpk'] + sa('L1.12.PREPAID_SALDO')
    mkl = (st['ub'] + st['ul'] + sum(st['ump'].values()) + st['akr'] + sum(sa('L1.9.UTANG_THR', k=k) for k in K)
           + sum(st['ug'].values()) + sum(st['ubp'].values()) + sum(sa('L1.9.UTANG_BONUS', k=k) for k in K) + st['imb']
           + st['pph'] + st['ppn'] + st['prov'] + sa('L2.E1.SALDO_PEMBIAYAAN'))
    fa = sum(AS[a]['h0'] - AS[a]['ak0'] + AS[a]['adp0'] for a in A)
    aset = st['kas'] + mka + fa + st['pt'] + sa('L1.12.ROU', l=SEWA)
    liab = mkl + sum(st['loan'].values()) + sa('L1.12.LIAB_SEWA', l=SEWA)
    return dict(mka=mka, mkl=mkl, aset=aset, liab=liab, pers=pers, fa=fa, ek=st['modal'] + st['sl'] + st['oci'])
OPEN = bs_open()
prev = dict(mka=OPEN['mka'], mkl=OPEN['mkl'])

GA_IDS = ['L1.10.SEWA_KANTOR_DASAR', 'L1.10.UTIL_KANTOR_DASAR', 'L1.10.KOMUNIKASI_DASAR', 'L1.10.ATK_DASAR',
          'L1.10.PERJALANAN_DASAR', 'L1.10.PROFESIONAL_DASAR', 'L1.10.IZIN_DASAR', 'L1.10.ASURANSI_DASAR', 'L1.10.TI_DASAR',
          'L1.10.PEML_KANTOR_DASAR', 'L1.10.REPRESENTASI_DASAR', 'L1.10.SUMBANGAN_DASAR', 'L1.10.BANK_DASAR',
          'L1.10.LAIN_UMUM_DASAR']
R = {}
for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]
    rev = REV[t]; neto_c = NETO_C[t]
    pdpt_jasa = sum(JASA[t][v]['pdpt'] for v in V); hpp_jasa = sum(JASA[t][v]['hpp'] for v in V)
    pend = sum(neto_c.values()) + pdpt_jasa                                   # K-16
    # beban pokok (K-37)
    hpp_b = sum(INV[t][p]['hpp'] for p in P); layan = sum(CO[t][p]['layan'] for p in P); idle = CO[t]['_']['idle']
    rusak = sum(INV[t][p]['b_rusak'] for p in P); susut = sum(INV[t][p]['b_susut'] for p in P)
    hapus = sum(INV[t][p]['b_hapus'] for p in P)
    pen_akhir = sum(INV[t][p]['pen'] for p in P); pen_awal = sum(INV[t][p]['pen0'] for p in P)
    b_nrv = pen_akhir - pen_awal
    tolak = sum(PRN[t][r]['tolak'] for r in RR)
    insentif = sum(INV[t][p]['insentif'] for p in P); klaim_rusak = sum(INV[t][p]['klaim_rusak'] for p in P)
    hpp = hpp_b + layan + idle + rusak + susut + hapus + b_nrv + tolak - insentif - klaim_rusak + hpp_jasa
    # beban penjualan (K-40..K-44)
    kirim_l1 = sum(KIRIMU[t][c] * g('L1.8.KIRIM_UNIT', t, c=c) for c in C)
    komisi_l1 = sum(neto_c[c] * g('L1.8.KOMISI_PCT', t, c=c) for c in C)
    promosi = g('L1.8.PROMOSI_DASAR', t) * I
    listing = sum(g('L1.8.LISTING', t, c=c) for c in C)
    kirim_e = sum(SHIP[t][c]['kirim'] for c in C); saluran = sum(SHIP[t][c]['saluran'] for c in C)
    khusus = sum(SHIP[t][c]['khusus'] for c in C); garansi = sum(GAR[t][p] for p in P)
    jual_engine = kirim_e + saluran + khusus + garansi
    pk = {c: g('L1.13.PORSI_KENA_PPN', t, c=c) for c in C}
    piut = {c: neto_c[c] * (1 + pk[c] * TPPN) * g('L1.14.DSO', t, c=c) / D for c in C}
    ckpn = {c: piut[c] * CKPN_PCT[c] for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = peny_tuj(t, 'JUAL')
    bj = kirim_l1 + komisi_l1 + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + jual_engine
    # beban umum (K-45)
    ga = {id_: sum(g(id_, t, d=d) for d in DEPT) * I for id_ in GA_IDS}
    ga_tot = sum(ga.values())
    peny_umum = peny_tuj(t, 'UMUM')
    imbal = g('L1.9.IMBALAN_KERJA', t)
    alok_bersama = g('L1.18.BIAYA_BERSAMA', t) * g('L1.18.PORSI_ENTITAS', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + imbal + PP[t]['amort'] + alok_bersama
    # lain-lain, keuangan (K-100)
    laba_lepas = sum(FA[t][a]['laba'] for a in A)
    prov_b = g('L1.12.PROVISI_BEBAN', t) if ('L1.12.PROVISI_BEBAN', '', t) in ISI else F(0)
    prov_p = g('L1.12.PROVISI_PAKAI', t) if ('L1.12.PROVISI_PAKAI', '', t) in ISI else F(0)
    lain_in = g('L1.15.LAIN_LAIN', t) if ('L1.15.LAIN_LAIN', '', t) in ISI else F(0)
    pbunga = g('L1.15.PDPT_BUNGA', t) if ('L1.15.PDPT_BUNGA', '', t) in ISI else F(0)
    lain = laba_lepas + lain_in - prov_b
    ebit = pend - hpp - bj - bu + lain
    peny_tot = sum(FA[t][a]['peny'] for a in A) + LS[t]['peny']
    bunga_f = {f: st['loan'][f] * g('L1.12.BUNGA_PCT', t, f=f) / 12 for f in FAS}
    bunga_stok = FIN[t]['bunga']
    keu = sum(bunga_f.values()) + LS[t]['bunga'] + bunga_stok - pbunga
    lsp = ebit - keu
    # pajak (K-83..K-87)
    kor = g('L1.13.KOREKSI', t) if ('L1.13.KOREKSI', '', t) in ISI else F(0)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += kor
    pkp = st['lsp_ytd'] + st['kor_ytd'] - g('L1.13.RUGI_FISKAL_AWAL', t)
    pph_ytd = max(F(0), pkp) * g('L1.13.TARIF_PPH', t)
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    pt = g('L1.13.PAJAK_TANGGUHAN_SALDO', t); b_pt = st['pt'] - pt
    lb = lsp - pph - b_pt
    ukur = g('L1.9.UKUR_ULANG', t) if ('L1.9.UKUR_ULANG', '', t) in ISI else F(0); oci = -ukur
    # PPN (K-80..K-82)
    ppn_k = (sum(neto_c[c] * pk[c] for c in C) + pdpt_jasa) * TPPN
    beli_b = sum(INV[t][p]['beli_rp'] for p in P)
    pool_tunai = sum(CO[t]['_']['pool'][g_] for g_ in POOL_ID) + CO[t]['_']['gerak_tot']
    dasar_lain = ga_tot + pool_tunai + kirim_l1 + promosi + listing + jual_engine
    capex = sum(FA[t][a]['capex'] for a in A)
    ppn_m = (beli_b + dasar_lain + capex) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph25 = g('L1.13.PPH25', t) if ('L1.13.PPH25', '', t) in ISI else F(0)
    pph29 = g('L1.13.BAYAR_PPH29', t) if ('L1.13.BAYAR_PPH29', '', t) in ISI else F(0)
    pph_akhir = st['pph'] + pph - pph25 - pph29
    # modal kerja (K-90..K-96)
    fm = 1 + TPPN * PMASUK
    ub = beli_b * fm * g('L1.14.DPO_BAHAN', t) / D
    ul = dasar_lain * fm * g('L1.14.DPO_LAIN', t) / D
    akr = (ga_tot + pool_tunai) * g('L1.12.HARI_AKRUAL', t) / D
    pesangon = g('L1.9.BAYAR_PESANGON', t) if ('L1.9.BAYAR_PESANGON', '', t) in ISI else F(0)
    imb = st['imb'] + imbal - pesangon + ukur
    prov = st['prov'] + prov_b - prov_p
    pers_bruto = sum(INV[t][p]['ev'] for p in P)
    pers = pers_bruto - pen_akhir
    piut_pr = sum(PRN[t][r]['piut'] for r in RR); um_pr = sum(PRN[t][r]['um'] for r in RR)
    ump = {c: (g('L1.14.UM_PELANGGAN', t, c=c) if ('L1.14.UM_PELANGGAN', ixs(c=c), t) in ISI else F(0)) for c in C}
    umpk = g('L1.14.UM_PEMASOK', t) if ('L1.14.UM_PEMASOK', '', t) in ISI else F(0)
    pemb = FIN[t]['saldo']
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    mka = sum(piut.values()) - sum(ckpn.values()) + pers + piut_pr + um_pr + umpk + PP[t]['akhir']
    mkl = ub + ul + sum(ump.values()) + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + prov + pemb
    # arus kas (K-103)
    op = lb + peny_tot + b_pt - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl']) - ukur
    hasil = sum(FA[t][a]['hasil'] for a in A)
    inv = hasil - capex
    cair = sum(g('L1.12.CAIR', t, f=f) for f in FBJ)
    angs = sum(g('L1.12.ANGSURAN', t, f=f) for f in FBJ)
    setor_modal = g('L1.13.SETOR_MODAL', t) if ('L1.13.SETOR_MODAL', '', t) in ISI else F(0)
    dividen = g('L1.13.DIVIDEN', t) if ('L1.13.DIVIDEN', '', t) in ISI else F(0)
    fin0 = cair - angs - LS[t]['pokok'] + setor_modal - dividen
    kas_pre = st['kas'] + op + inv + fin0
    frv = FRV[0]; rk0 = st['loan'][frv]
    kas_min = g('L1.12.KAS_MIN', t); plafon = g('L1.12.PLAFON', t, f=frv)
    if kas_pre < kas_min:
        rv = min(kas_min - kas_pre, plafon - rk0)
    else:
        rv = -min(kas_pre - kas_min, rk0)
    fin = fin0 + rv
    kas = kas_pre + rv
    # kas metode langsung (pemeriksaan terpisah)
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['upah_hb'] - (SD[t][k]['ug'] - st['ug'][k]) +
                  SD[t][k]['bpjs'] - (SD[t][k]['ub'] - st['ubp'][k]) + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    masuk = (sum(neto_c[c] * (1 + pk[c] * TPPN) for c in C) - (sum(piut.values()) - sum(st['piut'].values()))
             + (sum(ump.values()) - sum(st['ump'].values())) + pdpt_jasa * (1 + TPPN)
             + sum(PRN[t][r]['terima_kas'] for r in RR) + (pemb - FIN[t]['awal'])
             + hasil + pbunga + lain_in + cair + setor_modal + max(F(0), rv))
    keluar = (beli_b * fm - (ub - st['ub']) + dasar_lain * fm - (ul - st['ul']) - (akr - st['akr'])
              + sum(PRN[t][r]['um'] - PRN[t][r]['um0'] for r in RR) + (umpk - st['umpk'])
              + sdm_kas + pesangon + prov_p + PP[t]['bayar'] + capex * fm + LS[t]['bayar'] + hpp_jasa + komisi_l1
              + alok_bersama + sum(bunga_f.values()) + bunga_stok + angs + setor + pph25 + pph29 + dividen + max(F(0), -rv))
    kas_langsung = st['kas'] + masuk - keluar
    # neraca (K-102)
    fa_h = sum(FA[t][a]['h'] for a in A); fa_ak = sum(FA[t][a]['ak'] for a in A); adp = sum(FA[t][a]['adp'] for a in A)
    loan = dict(st['loan'])
    for f in FBJ: loan[f] = loan[f] + g('L1.12.CAIR', t, f=f) - g('L1.12.ANGSURAN', t, f=f)
    loan[frv] = rk0 + rv
    sl = st['sl'] + lb - dividen
    modal = st['modal'] + setor_modal
    akum_oci = st['oci'] + oci
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + pt
    liab = mkl + sum(loan.values()) + LS[t]['liab']
    ek = modal + sl + akum_oci
    R[t] = dict(rev=rev, neto_c=neto_c, pdpt_jasa=pdpt_jasa, hpp_jasa=hpp_jasa, pend=pend, hpp_b=hpp_b, layan=layan,
                idle=idle, rusak=rusak, susut=susut, hapus=hapus, pen_akhir=pen_akhir, pen_awal=pen_awal, b_nrv=b_nrv,
                tolak=tolak, insentif=insentif, klaim_rusak=klaim_rusak, hpp=hpp, kirim_l1=kirim_l1, komisi_l1=komisi_l1,
                promosi=promosi, listing=listing, kirim_e=kirim_e, saluran=saluran, khusus=khusus, garansi=garansi,
                jual_engine=jual_engine, piut=piut, ckpn=ckpn, ckpn0=sum(st['ckpn'].values()),
                piut0=sum(st['piut'].values()), bck=bck, peny_jual=peny_jual, bj=bj, ga=ga, ga_tot=ga_tot,
                peny_umum=peny_umum, imbal=imbal, alok_bersama=alok_bersama, bu=bu, laba_lepas=laba_lepas, prov_b=prov_b,
                prov_p=prov_p, prov=prov, prov0=st['prov'], lain_in=lain_in, pbunga=pbunga, lain=lain, ebit=ebit,
                peny_tot=peny_tot, ebitda=ebit + peny_tot, bunga_f=bunga_f, bunga_stok=bunga_stok, keu=keu, lsp=lsp,
                kor=kor, pkp=pkp, pph_ytd=pph_ytd, pph=pph, pt=pt, pt0=st['pt'], b_pt=b_pt, lb=lb, ukur=ukur, oci=oci,
                akum_oci=akum_oci, ppn_k=ppn_k, beli_b=beli_b, pool_tunai=pool_tunai, dasar_lain=dasar_lain, capex=capex,
                ppn_m=ppn_m, setor=setor, ppn_awal=st['ppn'], ppn_akhir=ppn_akhir, pph25=pph25, pph29=pph29,
                pph_awal=st['pph'], pph_akhir=pph_akhir, ub=ub, ul=ul, akr=akr, imb=imb, imb0=st['imb'], pesangon=pesangon,
                pers_bruto=pers_bruto, pers=pers, piut_pr=piut_pr, um_pr=um_pr, ump=ump, umpk=umpk, pemb=pemb,
                thr=thr, bon=bon, ug=ug, ubp=ubp, mka=mka, mkl=mkl, mka0=prev['mka'], mkl0=prev['mkl'], op=op,
                hasil=hasil, inv=inv, cair=cair, angs=angs, setor_modal=setor_modal, dividen=dividen, fin0=fin0,
                kas_pre=kas_pre, kas_min=kas_min, rv=rv, fin=fin, kas0=st['kas'], kas=kas, kas_langsung=kas_langsung,
                masuk=masuk, keluar=keluar, fa_h=fa_h, fa_ak=fa_ak, adp=adp, loan=loan, loan0=dict(st['loan']), sl=sl,
                sl0=st['sl'], modal=modal, aset=aset, liab=liab, ek=ek, rou=LS[t]['rou'], liab_sewa=LS[t]['liab'],
                prepaid=PP[t]['akhir'], sdm_kas=sdm_kas, pk=pk)
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, loan=loan, sl=sl,
              ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K}, prov=prov, pt=pt, oci=akum_oci,
              ump=ump, umpk=umpk, modal=modal)
    prev = dict(mka=mka, mkl=mkl)

# ------------------------------------------------------------------ pemeriksaan sendiri
def periksa():
    out = [('pembuka', 'aset - liab - ekuitas', OPEN['aset'] - OPEN['liab'] - OPEN['ek']),
           ('pembuka', 'jumlah tb_awal', sum(TB0.values()))]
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
            out.append((t, f'mutasi Rp {p}', v['sv'] + v['beli_rp'] - v['klaim_rp'] - v['rabat'] - v['komp'] - v['hpp']
                        - v['b_rusak'] - v['b_susut'] - v['b_hapus'] - v['ev']))
            if v['butuh'] > 0:
                out.append((t, f'target stok tercapai {p}', v['akhir'] - v['target']))
        out.append((t, 'rabat per produk - rabat per prinsipal',
                    sum(INV[t][p]['rabat'] for p in P) - sum(PRN[t][r]['rab'] for r in RR)))
        out.append((t, 'klaim terhitung - komponen (produk berprinsipal)',
                    sum(PRN[t][r]['terhitung'] for r in RR) - sum((INV[t][p]['klaim_rp'] + INV[t][p]['klaim_rusak']
                        + INV[t][p]['insentif'] + INV[t][p]['komp']) * sum(INV[t][p]['porsi'].values()) + INV[t][p]['rabat']
                        for p in P)))
        c_ = CO[t]['_']
        out.append((t, 'pool dasar - (alokasi + menganggur)',
                    sum(c_['pool'].values()) - sum(CO[t][p]['ovh_alok'] for p in P) - c_['idle']))
        out.append((t, 'gerak - alokasi gerak', c_['gerak_tot'] - sum(CO[t][p]['ovh_gerak'] for p in P)))
        out.append((t, 'SDM langsung - upah produk', SD[t]['LANGSUNG']['tot'] - sum(CO[t][p]['upah'] for p in P)))
        out.append((t, 'mutasi THR', sum(SD[t][k]['thr_aw'] + SD[t][k]['thr'] - SD[t][k]['thr_bayar'] - SD[t][k]['thr_ak'] for k in K)))
        out.append((t, 'mutasi sewa', LS[t]['liab_awal'] + LS[t]['tambah'] + LS[t]['bunga'] - LS[t]['bayar'] - LS[t]['liab']))
    return out

if __name__ == '__main__':
    for t in T:
        x = R[t]; cap = CAP[t]
        print('==', t, 'IINF', float(IINF[t]), 'hk', cap['hk'], 'mekanik', float(MEK[t]))
        for p in P:
            v = INV[t][p]
            print('  ', p, 'jual', float(v['jual']), 'retur', float(v['uret']), 'target', round(float(v['target']), 2), 'beli', round(float(v['beli']), 3),
                  'akhir', round(float(v['akhir']), 3), 'hp', float(v['hp']), 'avg', round(float(v['avg']), 2), 'ev', rnd(v['ev']), 'pen', rnd(v['pen']))
        print(' util', {s: round(float(v), 4) for s, v in cap['util'].items()})
        print(' umax', round(float(cap['umax']), 4), 'ruang', round(float(cap['util_ruang']), 4), 'fs', round(float(cap['fs']), 4),
              'jm', round(float(cap['jm_tot']), 1), 'jo', round(float(cap['jo_tot']), 1), 'idle', rnd(CO[t]['_']['idle']))
        for c in C:
            s_ = SHIP[t][c]
            print('  ', c, 'unit', float(s_['u']), 'trip a/b', round(float(s_['trip_a']), 3), round(float(s_['trip_b']), 3),
                  'kirim', rnd(s_['kirim']), 'saluran', rnd(s_['saluran']), 'neto', rnd(x['neto_c'][c]))
        for v in V: print('  ', v, 'vol', float(JASA[t][v]['vol']), 'pdpt', rnd(JASA[t][v]['pdpt']), 'hpp', rnd(JASA[t][v]['hpp']))
        for r in RR:
            q = PRN[t][r]; print('  ', r, 'terhitung', rnd(q['terhitung']), 'tolak', rnd(q['tolak']), 'piut', rnd(q['piut']))
        print(' SDM', {k: rnd(SD[t][k]['tot']) for k in K}, 'harian', rnd(SD[t]['LANGSUNG']['harian']), 'borong', rnd(SD[t]['LANGSUNG']['borong']))
        print(' pend', rnd(x['pend']), 'hpp', rnd(x['hpp']), 'bj', rnd(x['bj']), 'bu', rnd(x['bu']), 'ebit', rnd(x['ebit']),
              'keu', rnd(x['keu']), 'bunga stok', rnd(x['bunga_stok']), 'lb', rnd(x['lb']))
        print(' kas', rnd(x['kas']), 'op', rnd(x['op']), 'rv', rnd(x['rv']), 'ppn', rnd(x['ppn_akhir']), 'pph', rnd(x['pph_akhir']),
              'pemb', rnd(x['pemb']), 'aset', rnd(x['aset']), 'liab+ek', rnd(x['liab'] + x['ek']))
    print('pembuka aset', OPEN['aset'], 'liab+ek', OPEN['liab'] + OPEN['ek'])
    bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
    print('periksa: selisih tidak nol =', bad)
