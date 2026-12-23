# Hitung tangan KUNCI OPS-32 (penyusun kunci), langsung dari KEBIJAKAN.md OPS-32 dan masukan/ apa adanya.
# Tidak membaca registry/mesin/paket. Presisi penuh (Fraction); pembulatan hanya saat menulis.
# Lapis umum disesuaikan dari skenario_ops31/hitung.py (dibaca ulang per butir, terutama yang bertanda †);
# bagian B-E (toko elektronik: unit per toko, jasa, garansi, MDR/subsidi, distributor, NRV model lama) ditulis baru.
import csv
from fractions import Fraction as F

OUT = '/home/claude/backtest/OPS-32'
MAS = OUT + '/masukan'

# ------------------------------------------------------------------ baca masukan
def rd(path): return list(csv.DictReader(open(path, encoding='utf-8')))
PER = rd(MAS + '/periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ANG = rd(MAS + '/anggota.csv')
def mem(d): return [r['anggota'] for r in ANG if r['dimensi'] == d]
P, C, RR, S, V, G, K, A = mem('p'), mem('c'), mem('r'), mem('s'), mem('v'), mem('g'), mem('k'), mem('a')
FAS = mem('f'); DEPTS = mem('d'); SEWAS = mem('l')
ATTR = {}
for r in ANG:
    for kv in filter(None, r['atribut'].split(';')):
        k_, v_ = kv.split('=', 1); ATTR[(r['dimensi'], r['anggota'], k_)] = v_

ISI = {}
for r in rd(MAS + '/isian.csv'):
    ISI[(r['id'], r['indeks'], r['periode'])] = r['nilai']
def raw(id_, idx='', t='*'):
    if (id_, idx, t) in ISI: return ISI[(id_, idx, t)]
    if (id_, idx, '*') in ISI: return ISI[(id_, idx, '*')]
    return None
def v(id_, idx='', t='*'):
    x = raw(id_, idx, t)
    return F(0) if x in (None, '') else F(x)
def txt(id_, idx='', t='*'):
    x = raw(id_, idx, t); return x if x else None
def ix(**kw): return '|'.join(f'{k}={x}' for k, x in kw.items())

SA = {}
for r in rd(MAS + '/saldo_awal.csv'): SA[(r['id'], r['indeks'])] = F(r['nilai'])
def sa(id_, idx=''): return SA.get((id_, idx), F(0))
TB0 = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}

def mi(ym):
    y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
def nxt_i(i): return i + 1 if i < len(T) - 1 else i      # K-03
def fmt(x, d=2):
    s = f"{float(F(x)):,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())

# ------------------------------------------------------------------ A. kalender, indeks, skenario
LIBUR = {t: v('L1.1.HARI_LIBUR', '', t) for t in T}
HK = {t: DAYS[t] - LIBUR[t] for t in T}
IINF, IUPAH = {}, {}
a_, b_ = F(1), F(1)
for t in T:
    a_ *= 1 + v('L1.1.INFLASI', '', t); b_ *= 1 + v('L1.1.NAIK_UPAH', '', t); IINF[t] = a_; IUPAH[t] = b_
SKV = {t: 1 + v('L1.17.SKEN_VOL', '', t) for t in T}
SKH = {t: 1 + v('L1.17.SKEN_HARGA', '', t) for t in T}
SKB = {t: 1 + v('L1.17.SKEN_BAHAN', '', t) for t in T}
SKE = {t: 1 + v('L1.17.SKEN_ENERGI', '', t) for t in T}
SKU = {t: 1 + v('L1.17.SKEN_UPAH', '', t) for t in T}
TPPN = v('L1.13.TARIF_PPN'); PMASUK = v('L1.13.PORSI_PPN_MASUKAN')
PKENA = {c: v('L1.13.PORSI_KENA_PPN', ix(c=c)) for c in C}

# ------------------------------------------------------------------ B. penjualan (K-10..K-14)
REV = {t: {} for t in T}
for t in T:
    toko = v('L3.OPS32.JUMLAH_TOKO', '', t)
    for p in P:
        for c in C:
            i_ = ix(p=p, c=c)
            upt = v('L3.OPS32.UNIT_PER_TOKO_MODEL', i_, t)
            minta = upt * toko
            pem = v('L2.E1.PEMENUHAN', i_, t)
            terpenuhi = minta * pem
            vol = terpenuhi * SKV[t]
            h = v('L3.OPS32.HARGA_DAFTAR', i_, t) * SKH[t]
            kot = vol * h
            dpct = v('L3.OPS32.DISKON_PELANGGAN', i_, t)
            pot = kot * dpct
            ppct = v('L2.E1.PROMO_PCT', i_, t)
            promo = (kot - pot) * ppct
            rpct = v('L2.E1.RETUR_PCT', i_, t)
            ret = (kot - pot - promo) * rpct
            REV[t][(p, c)] = dict(upt=upt, toko=toko, minta=minta, pem=pem, v=vol, h=h, kot=kot, dpct=dpct, pot=pot,
                                  ppct=ppct, promo=promo, rpct=rpct, ret=ret, neto=kot - pot - promo - ret, uret=vol * rpct)
JUAL = {t: {p: sum(REV[t][(p, c)]['v'] for c in C) for p in P} for t in T}
KIRIMU = {t: {c: sum(REV[t][(p, c)]['v'] for p in P) for c in C} for t in T}
URET = {t: {p: sum(REV[t][(p, c)]['uret'] for c in C) for p in P} for t in T}
NETO_C = {t: {c: sum(REV[t][(p, c)]['neto'] for p in P) for c in C} for t in T}
NETO_P = {t: {p: sum(REV[t][(p, c)]['neto'] for c in C) for p in P} for t in T}
JUAL_TOT = {t: sum(JUAL[t].values()) for t in T}

# K-14a jasa pendukung, K-18 teknisi
JS = {t: {} for t in T}
HC_TEK = {}
for t in T:
    for x in V:
        vol = v('L3.OPS32.ATTACH_RATE', ix(v=x), t) * JUAL_TOT[t]
        pd = vol * v('L3.OPS32.TARIF_PAKET', ix(v=x), t) * SKH[t]
        hp = vol * v('L3.OPS32.SUKU_CADANG_UNIT', ix(v=x), t) * IINF[t]
        jam = vol * v('L3.OPS32.JAM_TEKNISI', ix(v=x), t)
        JS[t][x] = dict(vol=vol, pdpt=pd, hpp=hp, jam=jam)
    jb = v('L3.OPS32.JAM_TEKNISI_BULAN', '', t)
    HC_TEK[t] = sum(JS[t][x]['jam'] for x in V) / jb if jb else F(0)
JASA_P = {t: sum(JS[t][x]['pdpt'] for x in V) for t in T}
JASA_H = {t: sum(JS[t][x]['hpp'] for x in V) for t in T}

# K-14b garansi
GAR = {t: {} for t in T}
for t in T:
    for p in P:
        rp = v('L3.OPS32.UNIT_SERVIS_GARANSI', ix(p=p), t) * v('L3.OPS32.KIRIM_SERVIS_UNIT', ix(p=p), t)
        pct = rp / NETO_P[t][p]                      # pembagi tidak dijaga
        GAR[t][p] = dict(pct=pct, rp=NETO_P[t][p] * pct)

# K-15, K-15a
SHIP = {t: {} for t in T}
for t in T:
    for c in C:
        i_ = ix(c=c)
        u = KIRIMU[t][c]; ps = v('L2.E1.PORSI_SENDIRI', i_, t)
        ud = v('L2.E1.UKURAN_DROP', i_, t); dt = v('L2.E1.DROP_TRIP', i_, t); km_ = v('L2.E1.KAP_MUAT', i_, t)
        titik = u / ud if ud else F(0)
        trip_a = titik * ps / dt if dt else F(0)
        trip_b = u * ps / km_ if km_ else F(0)
        trip = max(trip_a, trip_b)
        km = trip * v('L2.E1.KM_TRIP', i_, t)
        bbm = km * v('L2.E1.LITER_KM', i_, t) * v('L2.E1.HARGA_BBM', '', t) * IINF[t] * SKE[t]
        rawat = km * v('L2.E1.PERAWATAN_KM', i_, t) * IINF[t]
        tol = trip * v('L2.E1.TOL_TRIP', i_, t)
        jasa = u * (1 - ps) * v('L2.E1.TARIF_ANGKUT', i_, t)
        mdr = NETO_C[t][c] * v('L3.OPS32.MDR_PCT', i_, t)
        sub = u * v('L3.OPS32.SUBSIDI_CICILAN_UNIT', i_, t)
        SHIP[t][c] = dict(u=u, ps=ps, titik=titik, trip_a=trip_a, trip_b=trip_b, trip=trip, km=km, bbm=bbm, rawat=rawat,
                          tol=tol, jasa=jasa, kirim=bbm + rawat + tol + jasa, saluran=mdr, khusus=sub)

# ------------------------------------------------------------------ D. pembelian, persediaan, distributor
RAB_PCT = {r: v('L3.OPS32.CAPAI_TARGET', ix(r=r)) * v('L3.OPS32.TARIF_RABAT_TARGET', ix(r=r)) for r in RR}
INV = {t: {} for t in T}
for p in P:
    i_ = ix(p=p)
    su, sv, pen0 = sa('L2.E1.STOK_UNIT', i_), sa('L2.E1.SALDO_DAGANG', i_), sa('L2.E1.PENYISIHAN_SALDO', i_)
    ppk = sa('L3.OPS32.PP_KUM_UNIT', i_)      # revisi 11: price protection kumulatif per unit
    for i, t in enumerate(T):
        jual = JUAL[t][p]; jual_n = JUAL[T[nxt_i(i)]][p]
        uret = URET[t][p]; layak = uret * v('L2.E1.LAYAK_PCT', i_, t); rusak = uret - layak
        susut = su * v('L3.OPS32.SELISIH_OPNAME_PCT', i_, t); hapus = su * v('L2.E1.HAPUS_PCT', i_, t)
        pengaman = v('L3.OPS32.HARI_PENGAMAN_DASAR', i_, t) + v('L3.OPS32.HARI_STOK_TAMBAH', i_, t)
        hari = v('L3.OPS32.LEAD_TIME_PRINSIPAL', i_, t) + v('L3.OPS32.SIKLUS_PESAN_SKU', i_, t) + pengaman
        target = jual_n * hari / DAYS[t]
        butuh = max(F(0), jual - layak + hapus + susut + target - su)
        sel_terima = v('L3.OPS32.RUSAK_TERIMA_PCT', i_, t) + v('L3.OPS32.KURANG_TERIMA_PCT', i_, t)
        ft = (1 - sel_terima) * (1 - v('L2.E1.SUSUT_PROSES_PCT', i_, t))
        beli = butuh / ft                               # pembagi tidak dijaga
        masuk = beli * ft
        klaim_u = beli * sel_terima
        akhir = su + masuk - jual + layak - susut - hapus
        hp = v('L2.E1.HARGA_LOKAL', i_, t) * SKB[t] + v('L2.E1.ONGKOS_MASUK', i_, t) + v('L2.E1.BIAYA_MASUK_UNIT', i_, t) \
            + v('L2.E1.BIAYA_PROSES_UNIT', i_, t)
        beli_rp = beli * hp
        rabat_pct = sum(v('L2.E1.PORSI_PRINSIPAL', ix(p=p, r=r), t) * RAB_PCT[r] for r in RR)
        rabat = beli_rp * rabat_pct
        klaim_rp = klaim_u * (hp - v('L2.E1.BIAYA_PROSES_UNIT', i_, t))
        pp_u = v('L3.OPS32.PP_DITERIMA_UNIT', i_, t)
        komp = su * pp_u
        den = su + masuk
        avg = (sv + beli_rp - klaim_rp - rabat - komp) / den if den else F(0)
        hpp = (jual - uret) * avg
        b_rusak = rusak * avg; b_susut = susut * avg; b_hapus = hapus * avg
        ev = sv + beli_rp - klaim_rp - rabat - komp - hpp - b_rusak - b_susut - b_hapus
        turun = v('L3.OPS32.PENURUNAN_HARGA_UNIT', i_, t)
        ppk += pp_u
        nrv = max(F(0), turun - ppk) / avg if avg else F(0)      # K-28a butir 2 (revisi 11)
        umur = v('L3.OPS32.PORSI_UMUR_LAMA', i_, t)
        pen = ev * umur * nrv
        insentif = jual * v('L3.OPS32.INSENTIF_TARGET_UNIT', i_, t)
        klaim_rusak = b_rusak * v('L2.E1.KLAIM_RUSAK_PCT', i_, t)
        INV[t][p] = dict(su=su, sv=sv, jual=jual, jual_n=jual_n, uret=uret, layak=layak, rusak=rusak, susut=susut, hapus=hapus,
                         pengaman=pengaman, hari=hari, target=target, butuh=butuh, sel_terima=sel_terima, ft=ft, beli=beli,
                         masuk=masuk, klaim_u=klaim_u, akhir=akhir, hp=hp, beli_rp=beli_rp, rabat_pct=rabat_pct, rabat=rabat,
                         klaim_rp=klaim_rp, pp_u=pp_u, ppk=ppk, komp=komp, avg=avg, hpp=hpp, b_rusak=b_rusak, b_susut=b_susut,
                         b_hapus=b_hapus, ev=ev, turun=turun, nrv=nrv, umur=umur, pen0=pen0, pen=pen, insentif=insentif,
                         klaim_rusak=klaim_rusak, biaya=ev * v('L2.E1.PORSI_DIBIAYAI', i_, t),
                         ruang=akhir * v('L2.E1.RUANG_UNIT', i_, t))
        su, sv, pen0 = akhir, ev, pen

PRN = {t: {} for t in T}
piut_pr = {r: sa('L2.E1.PIUTANG_PRINSIPAL', ix(r=r)) for r in RR}; um_pr = {r: sa('L2.E1.UM_PRINSIPAL', ix(r=r)) for r in RR}
FIN = {}
pemb = sa('L2.E1.SALDO_PEMBIAYAAN')
for t in T:
    for r in RR:
        por = {p: v('L2.E1.PORSI_PRINSIPAL', ix(p=p, r=r), t) for p in P}
        bagi = sum((INV[t][p]['klaim_rp'] + INV[t][p]['klaim_rusak'] + INV[t][p]['insentif'] + INV[t][p]['komp']) * por[p] for p in P)
        beli_r = sum(INV[t][p]['beli_rp'] * por[p] for p in P)
        rab = beli_r * RAB_PCT[r]
        terhitung = bagi + rab
        tolak = terhitung * v('L2.E1.TOLAK_PCT', ix(r=r), t)
        piut = (terhitung - tolak) * v('L3.OPS32.HARI_TAGIH', ix(r=r), t) / DAYS[t]
        um = v('L2.E1.UM_PRINSIPAL', ix(r=r), t)
        PRN[t][r] = dict(bagi=bagi, beli_r=beli_r, rab=rab, terhitung=terhitung, tolak=tolak, piut0=piut_pr[r], piut=piut,
                         um0=um_pr[r], um=um, terima_kas=terhitung - tolak - (piut - piut_pr[r]))
        piut_pr[r] = piut; um_pr[r] = um
    saldo = sum(INV[t][p]['biaya'] for p in P)
    FIN[t] = dict(awal=pemb, saldo=saldo, bunga=pemb * v('L2.E1.BUNGA_STOK_PCT', '', t) / 12)
    pemb = saldo

# ------------------------------------------------------------------ C. kapasitas (K-20..K-23, K-31)
BASIS = {s: ATTR.get(('s', s, 'L2.E1.BASIS_UPAH')) or txt('L2.E1.BASIS_UPAH', ix(s=s)) for s in S}
CAP = {t: {} for t in T}
for t in T:
    hk = HK[t]
    sv_ = lambda id_, s: v(id_, ix(s=s), t)
    avail = {s: hk * sv_('L2.E1.SHIFT', s) * sv_('L2.E1.JAM_SHIFT', s) * sv_('L2.E1.LINI', s) * (1 - sv_('L2.E1.HENTI_PCT', s)) for s in S}
    kapu = {s: avail[s] * sv_('L2.E1.KAP_JAM', s) for s in S}
    ua = {(p, s): INV[t][p]['beli'] * sv_('L2.E1.BOBOT_MASUK', s) + JUAL[t][p] * sv_('L2.E1.BOBOT_KELUAR', s)
          + URET[t][p] * sv_('L2.E1.BOBOT_RETUR', s) for p in P for s in S}
    JM = {(p, s): v('L2.E1.JAM_MESIN_UNIT', ix(p=p, s=s), t) for p in P for s in S}
    JO = {(p, s): v('L2.E1.JAM_ORANG_UNIT', ix(p=p, s=s), t) for p in P for s in S}
    ua_s = {s: sum(ua[(p, s)] for p in P) for s in S}
    jm_s = {s: sum(ua[(p, s)] * JM[(p, s)] for p in P) for s in S}
    jo_s = {s: sum(ua[(p, s)] * JO[(p, s)] for p in P) for s in S}
    jm_p = {p: sum(ua[(p, s)] * JM[(p, s)] for s in S) for p in P}
    jo_p = {p: sum(ua[(p, s)] * JO[(p, s)] for s in S) for p in P}
    opr = {s: sv_('L2.E1.ORANG_PER_LINI', s) * sv_('L2.E1.LINI', s) * sv_('L2.E1.SHIFT', s) for s in S}
    jo_av = {s: opr[s] * sv_('L2.E1.JAM_SHIFT', s) * hk for s in S}
    r1 = {s: jm_s[s] / avail[s] if avail[s] else F(0) for s in S}
    r2 = {s: ua_s[s] / kapu[s] if kapu[s] else F(0) for s in S}
    r3 = {s: jo_s[s] / jo_av[s] if jo_av[s] else F(0) for s in S}
    util = {s: max(r1[s], r2[s], r3[s]) for s in S}
    umax = max(util.values())
    ruang = sum(INV[t][p]['ruang'] for p in P)
    kr_ = v('L2.E1.KAP_RUANG', '', t)
    util_ruang = ruang / kr_ if kr_ else F(0)
    acuan = max(umax, util_ruang)
    fs = min(F(1), acuan / v('L2.E1.KAP_NORMAL', '', t))
    CAP[t] = dict(hk=hk, avail=avail, kapu=kapu, ua=ua, ua_s=ua_s, jm_s=jm_s, jo_s=jo_s, jm_p=jm_p, jo_p=jo_p, opr=opr, jo_av=jo_av,
                  r1=r1, r2=r2, r3=r3, util=util, umax=umax, ruang=ruang, util_ruang=util_ruang, acuan=acuan, fs=fs,
                  jm_tot=sum(jm_p.values()), jo_tot=sum(jo_p.values()))

# ------------------------------------------------------------------ I, J. aset tetap, sewa, prepaid
AS = {}
for x in A:
    i_ = ix(a=x)
    AS[x] = dict(tuj=ATTR.get(('a', x, 'L1.11.TUJUAN')) or txt('L1.11.TUJUAN', i_), umur=v('L1.11.UMUR', i_),
                 sisa=v('L1.11.NILAI_SISA', i_), tgl=txt('L1.11.TGL', i_), h0=sa('L1.11.HARGA', i_), ak0=sa('L1.11.AKUM', i_),
                 siap=txt('L1.11.BULAN_SIAP', i_), lepas=txt('L1.11.BULAN_LEPAS', i_))
FA = {t: {} for t in T}
for x in A:
    d0 = AS[x]; i_ = ix(a=x)
    harga, akum, adp = d0['h0'], d0['ak0'], sa('L1.11.ADP', i_)
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=v('L1.11.CAPEX', i_, t), peny=F(0),
                 lepas_h=F(0), lepas_ak=F(0), hasil=F(0), laba=F(0), pindah=F(0))
        adp += d['capex']
        if d0['siap'] == t:
            d['pindah'] = adp; harga += adp; adp = F(0)
        if d0['lepas'] == t:
            d['hasil'] = v('L1.11.HASIL_JUAL', i_, t)
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum)
            harga, akum = F(0), F(0)
        else:
            start = d0['tgl'] if d0['tgl'] else d0['siap']
            if harga > 0 and start and mi(t) >= mi(start) and mi(t) < mi(start) + int(d0['umur']):
                d['peny'] = (harga - d0['sisa']) / d0['umur']
                akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=d0['tuj'])
        FA[t][x] = d

SEWA = SEWAS[0]
SW = dict(tuj=ATTR.get(('l', SEWA, 'L1.12.TUJUAN_SEWA')) or txt('L1.12.TUJUAN_SEWA', ix(l=SEWA)),
          mulai=txt('L1.12.MULAI_SEWA', ix(l=SEWA)), masa=v('L1.12.MASA_SEWA', ix(l=SEWA)), disk=v('L1.12.DISKONTO', ix(l=SEWA)))
rs = SW['disk'] / 12
BAYAR_MULAI = v('L1.12.BAYAR_SEWA', ix(l=SEWA), SW['mulai'])
PV = BAYAR_MULAI * (1 - (1 + rs) ** (-int(SW['masa']))) / rs * (1 + rs)
LS = {}
liab, rou = sa('L1.12.LIAB_SEWA', ix(l=SEWA)), sa('L1.12.ROU', ix(l=SEWA))
for t in T:
    d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=liab * rs, bayar=F(0), peny=F(0))
    liab += d['bunga']
    if t == SW['mulai']:
        d['tambah'] = PV; liab += PV; rou += PV
    d['bayar'] = v('L1.12.BAYAR_SEWA', ix(l=SEWA), t); liab -= d['bayar']
    if mi(t) >= mi(SW['mulai']) and mi(t) < mi(SW['mulai']) + int(SW['masa']):
        d['peny'] = PV / SW['masa']; rou -= d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
    LS[t] = d

PP = {}
pre0 = sa('L1.12.PREPAID_SALDO'); pre = pre0
MM = v('L1.12.MASA_MANFAAT'); SISA0 = v('L1.12.SISA_MASA_AWAL')
cicil0 = pre0 / (SISA0 if SISA0 else MM)
sisa_awal = pre0
for t in T:
    a0 = min(cicil0, sisa_awal); sisa_awal -= a0
    amort = a0
    for tb in T:
        b = v('L1.12.PREPAID_BAYAR', '', tb)
        if b and mi(t) >= mi(tb) and mi(t) < mi(tb) + int(MM):
            amort += b / MM
    bayar = v('L1.12.PREPAID_BAYAR', '', t)
    PP[t] = dict(awal=pre, bayar=bayar, amort=amort, akhir=pre + bayar - amort)
    pre = PP[t]['akhir']

def peny_tuj(t, tuj):
    return sum(FA[t][x]['peny'] for x in A if AS[x]['tuj'] == tuj) + (LS[t]['peny'] if SW['tuj'] == tuj else 0)

# ------------------------------------------------------------------ H. SDM (K-50..K-58)
SD = {t: {} for t in T}
thr_b = {k: sa('L1.9.UTANG_THR', ix(k=k)) for k in K}; bon_b = {k: sa('L1.9.UTANG_BONUS', ix(k=k)) for k in K}
for t in T:
    nmon = int(t[-2:])
    bthr = int(v('L1.9.BULAN_THR', '', t)); bbon = int(v('L1.9.BULAN_BONUS', '', t))
    for k in K:
        i_ = ix(k=k)
        hc = v('L1.9.HC_DASAR', i_, t) + (HC_TEK[t] if k == 'JUAL' else v('L1.9.HC_KHUSUS', i_, t))
        dasar = (v('L1.9.GAJI_POKOK', i_, t) + v('L1.9.TUNJANGAN', i_, t)) * IUPAH[t] * SKU[t]
        gaji = hc * dasar * (1 + v('L1.9.LEMBUR_PCT', i_, t))
        harian = borong = F(0)
        if k == 'LANGSUNG':   # K-52
            harian = sum(CAP[t]['jo_s'][s] for s in S if BASIS[s] == 'JAM') * v('L1.9.TARIF_JAM_HARIAN', '', t) * IUPAH[t] * SKU[t]
            borong = sum(CAP[t]['ua_s'][s] * v('L2.E1.TARIF_BORONG', ix(s=s), t) for s in S if BASIS[s] == 'BORONG') * IUPAH[t] * SKU[t]
        upah_hb = harian + borong
        thr = hc * dasar * v('L1.9.FAKTOR_THR', i_, t) / 12
        bon = hc * dasar * v('L1.9.FAKTOR_BONUS', i_, t) / 12
        def iur(prog):
            bt = v('L1.9.BATAS_' + prog, '', t)
            return hc * (min(dasar, bt) if bt else dasar) * v('L1.9.TARIF_' + prog, '', t)
        kes, jht, jkk, jkm, jp = iur('KES'), iur('JHT'), iur('JKK'), iur('JKM'), iur('JP')
        bpjs = kes + jht + jkk + jkm + jp
        thr_aw = thr_b[k]; thr_bayar = thr_aw + thr if nmon == bthr else F(0); thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]; bon_bayar = bon_aw + bon if nmon == bbon else F(0); bon_b[k] = bon_aw + bon - bon_bayar
        tot = gaji + upah_hb + thr + bon + bpjs
        ug = (gaji + upah_hb) * v('L1.9.HARI_BAYAR_GAJI', '', t) / DAYS[t]
        ub = bpjs * v('L1.9.HARI_BAYAR_BPJS', '', t) / DAYS[t]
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
# urutan pool menentukan basis (K-29); dipetakan dari posisi anggota g
BASIS_URUT = ['jam orang', 'jam orang', 'jam alat', 'jam alat', 'jam alat', 'jam alat', 'luas', 'luas', 'unit terjual', 'luas']
POOL_BASIS = {g: BASIS_URUT[i] for i, g in enumerate(G)}
assert G == ['SDM tidak langsung', 'staf gudang dan toko', 'penyusutan', 'listrik', 'air dan utilitas', 'pemeliharaan alat',
             'pemeliharaan bangunan', 'keamanan dan kebersihan', 'mutu dan opname', 'asuransi persediaan']
CO = {t: {} for t in T}
for t in T:
    I = IINF[t]; cap = CAP[t]; pb = v('L2.E1.PORSI_BERSAMA', '', t)
    pool = {'SDM tidak langsung': SD[t]['TIDAK_LANGSUNG']['tot'] * pb, 'staf gudang dan toko': SD[t]['STAF_PABRIK']['tot'] * pb,
            'penyusutan': peny_tuj(t, 'PABRIK') * pb}
    for g_, id_ in POOL_ID.items():
        pool[g_] = v(id_, '', t) * I * (SKE[t] if g_ == 'listrik' else 1)
    gerak = {g_: v(id_, '', t) * cap['jm_tot'] * I * (SKE[t] if g_ == 'listrik' else 1) for g_, id_ in POOL_TARIF_ID.items()}
    gerak_tot = sum(gerak.values())
    ovh_gerak = {p: (gerak_tot * cap['jm_p'][p] / cap['jm_tot'] if cap['jm_tot'] else F(0)) for p in P}
    bas = {'jam orang': cap['jo_p'], 'jam alat': cap['jm_p'], 'luas': {p: v('L2.E1.LUAS_PRODUK', ix(p=p), t) for p in P},
           'unit terjual': JUAL[t]}
    var = {g_: pool[g_] * v('L2.E1.POOL_VAR_PCT', ix(g=g_), t) for g_ in G}
    tet = {g_: pool[g_] - var[g_] for g_ in G}
    serap = {g_: tet[g_] * cap['fs'] for g_ in G}
    idle = sum(tet[g_] - serap[g_] for g_ in G)
    for g_ in G:
        if sum(bas[POOL_BASIS[g_]].values()) == 0: idle += var[g_] + serap[g_]
    alok = {p: {g_: ((var[g_] + serap[g_]) * bas[POOL_BASIS[g_]][p] / sum(bas[POOL_BASIS[g_]].values())
                     if sum(bas[POOL_BASIS[g_]].values()) else F(0)) for g_ in G} for p in P}
    Lg = SD[t]['LANGSUNG']['tot'] * pb
    for p in P:
        upah = Lg * cap['jo_p'][p] / cap['jo_tot']           # pembagi tidak dijaga
        ovh_alok = sum(alok[p].values())
        ovh = ovh_alok + ovh_gerak[p]
        CO[t][p] = dict(upah=upah, alok=alok[p], ovh_alok=ovh_alok, ovh_gerak=ovh_gerak[p], ovh=ovh, layan=upah + ovh)
    CO[t]['_'] = dict(pool=pool, gerak=gerak, gerak_tot=gerak_tot, var=var, tet=tet, serap=serap, idle=idle, bas=bas)

# ------------------------------------------------------------------ laporan
GA_IDS = ['L1.10.SEWA_KANTOR_DASAR', 'L1.10.UTIL_KANTOR_DASAR', 'L1.10.KOMUNIKASI_DASAR', 'L1.10.ATK_DASAR',
          'L1.10.PERJALANAN_DASAR', 'L1.10.PROFESIONAL_DASAR', 'L1.10.IZIN_DASAR', 'L1.10.ASURANSI_DASAR', 'L1.10.TI_DASAR',
          'L1.10.PEML_KANTOR_DASAR', 'L1.10.REPRESENTASI_DASAR', 'L1.10.SUMBANGAN_DASAR', 'L1.10.BANK_DASAR', 'L1.10.LAIN_UMUM_DASAR']
KI, RK = [f for f in FAS if ATTR.get(('f', f, 'L1.12.JENIS')) == 'BERJANGKA'][0], [f for f in FAS if ATTR.get(('f', f, 'L1.12.JENIS')) == 'REVOLVER'][0]

O = dict(kas=sa('L1.15.KAS'), modal=sa('L1.13.MODAL'), sl=sa('L1.13.SALDO_LABA'), oci=sa('L1.13.AKUM_OCI'),
         ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'), pt=sa('L1.13.PAJAK_TANGGUHAN_SALDO'))
st = dict(kas=O['kas'], piut={c: sa('L1.14.PIUTANG', ix(c=c)) for c in C}, ckpn={c: sa('L1.14.CKPN_SALDO', ix(c=c)) for c in C},
          akr=sa('L1.12.AKRUAL'), ub=sa('L1.14.UTANG_BAHAN'), ul=sa('L1.14.UTANG_LAIN'), imb=sa('L1.9.LIAB_IMBALAN'),
          ppn=O['ppn'], pph=O['pph'], ki=sa('L1.12.PINJAMAN', ix(f=KI)), rk=sa('L1.12.PINJAMAN', ix(f=RK)), modal=O['modal'],
          ug={k: sa('L1.9.UTANG_GAJI', ix(k=k)) for k in K}, ubp={k: sa('L1.9.UTANG_BPJS', ix(k=k)) for k in K},
          lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0), prov=sa('L1.12.PROVISI'), pt=O['pt'], oci=O['oci'],
          ump={c: sa('L1.14.UM_PELANGGAN', ix(c=c)) for c in C}, umpk=sa('L1.14.UM_PEMASOK'), sl=O['sl'])

def bs_open():
    piut = sum(st['piut'].values()); ck = sum(st['ckpn'].values())
    pers = sum(sa('L2.E1.SALDO_DAGANG', ix(p=p)) - sa('L2.E1.PENYISIHAN_SALDO', ix(p=p)) for p in P)
    lain_e = sum(sa('L2.E1.PIUTANG_PRINSIPAL', ix(r=r)) + sa('L2.E1.UM_PRINSIPAL', ix(r=r)) for r in RR)
    mka = piut - ck + pers + lain_e + st['umpk'] + pre0
    mkl = (st['ub'] + st['ul'] + sum(st['ump'].values()) + st['akr'] + sum(thr0.values()) + sum(st['ug'].values())
           + sum(st['ubp'].values()) + sum(bon0.values()) + st['imb'] + st['pph'] + st['ppn'] + st['prov']
           + sa('L2.E1.SALDO_PEMBIAYAAN'))
    fa = sum(AS[x]['h0'] - AS[x]['ak0'] + sa('L1.11.ADP', ix(a=x)) for x in A)
    aset = st['kas'] + mka + fa + sa('L1.12.ROU', ix(l=SEWA)) + st['pt']
    liab = mkl + st['ki'] + st['rk'] + sa('L1.12.LIAB_SEWA', ix(l=SEWA))
    return dict(mka=mka, mkl=mkl, aset=aset, liab=liab, ek=st['modal'] + st['sl'] + st['oci'])
thr0 = {k: sa('L1.9.UTANG_THR', ix(k=k)) for k in K}; bon0 = {k: sa('L1.9.UTANG_BONUS', ix(k=k)) for k in K}
OPEN = bs_open()
prev = dict(mka=OPEN['mka'], mkl=OPEN['mkl'])

R = {}
for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]
    rev = REV[t]; neto_c = NETO_C[t]
    pend = sum(neto_c.values()) + JASA_P[t]                                   # K-16
    # K-37
    hpp_b = sum(INV[t][p]['hpp'] for p in P); layan = sum(CO[t][p]['layan'] for p in P); idle = CO[t]['_']['idle']
    rusak = sum(INV[t][p]['b_rusak'] for p in P); susut = sum(INV[t][p]['b_susut'] for p in P)
    hapus = sum(INV[t][p]['b_hapus'] for p in P)
    pen_akhir = sum(INV[t][p]['pen'] for p in P); pen_awal = sum(INV[t][p]['pen0'] for p in P)
    b_nrv = pen_akhir - pen_awal
    tolak = sum(PRN[t][r]['tolak'] for r in RR)
    insentif = sum(INV[t][p]['insentif'] for p in P); klaim_rusak = sum(INV[t][p]['klaim_rusak'] for p in P)
    hpp_jasa = JASA_H[t]
    hpp = hpp_b + layan + idle + rusak + susut + hapus + b_nrv + tolak - insentif - klaim_rusak + hpp_jasa
    # K-40..K-44
    promosi = v('L1.8.PROMOSI_DASAR', '', t) * I
    listing = sum(v('L1.8.LISTING', ix(c=c), t) for c in C)
    kirim_l1 = sum(KIRIMU[t][c] * v('L1.8.KIRIM_UNIT', ix(c=c), t) for c in C)
    komisi_l1 = sum(neto_c[c] * v('L1.8.KOMISI_PCT', ix(c=c), t) for c in C)
    kirim_e = sum(SHIP[t][c]['kirim'] for c in C); saluran = sum(SHIP[t][c]['saluran'] for c in C)
    khusus = sum(SHIP[t][c]['khusus'] for c in C); garansi = sum(GAR[t][p]['rp'] for p in P)
    jual_engine = kirim_e + saluran + khusus + garansi
    piut = {c: neto_c[c] * (1 + PKENA[c] * TPPN) * v('L1.14.DSO', ix(c=c), t) / D for c in C}
    ckpn = {c: piut[c] * v('L1.14.CKPN_PCT', ix(c=c), t) for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = peny_tuj(t, 'JUAL')
    bj = kirim_l1 + komisi_l1 + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + jual_engine
    # K-45
    ga = {id_: sum(v(id_, ix(d=d), t) for d in DEPTS) * I for id_ in GA_IDS}
    ga_tot = sum(ga.values())
    peny_umum = peny_tuj(t, 'UMUM')
    imbal = v('L1.9.IMBALAN_KERJA', '', t)
    alok_bersama = v('L1.18.BIAYA_BERSAMA', '', t) * v('L1.18.PORSI_ENTITAS', '', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + imbal + PP[t]['amort'] + alok_bersama
    # lain-lain, keuangan
    laba_lepas = sum(FA[t][x]['laba'] for x in A)
    prov_b = v('L1.12.PROVISI_BEBAN', '', t); prov_p = v('L1.12.PROVISI_PAKAI', '', t)
    lain_in = v('L1.15.LAIN_LAIN', '', t); pbunga = v('L1.15.PDPT_BUNGA', '', t)
    lain = laba_lepas + lain_in - prov_b
    ebit = pend - hpp - bj - bu + lain
    peny_tot = sum(FA[t][x]['peny'] for x in A) + LS[t]['peny']
    bunga_ki = st['ki'] * v('L1.12.BUNGA_PCT', ix(f=KI), t) / 12
    bunga_rk = st['rk'] * v('L1.12.BUNGA_PCT', ix(f=RK), t) / 12
    bunga_stok = FIN[t]['bunga']
    keu = bunga_ki + bunga_rk + LS[t]['bunga'] + bunga_stok - pbunga
    lsp = ebit - keu
    # K-83..K-87
    st['lsp_ytd'] += lsp; st['kor_ytd'] += v('L1.13.KOREKSI', '', t)
    pkp = st['lsp_ytd'] + st['kor_ytd'] - v('L1.13.RUGI_FISKAL_AWAL', '', t)
    pph_ytd = max(F(0), pkp) * v('L1.13.TARIF_PPH', '', t)
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    pt = v('L1.13.PAJAK_TANGGUHAN_SALDO', '', t); b_pt = st['pt'] - pt
    lb = lsp - pph - b_pt
    ukur = v('L1.9.UKUR_ULANG', '', t); oci = -ukur
    # K-80..K-82
    ppn_k = (sum(neto_c[c] * PKENA[c] for c in C) + JASA_P[t]) * TPPN
    beli_b = sum(INV[t][p]['beli_rp'] for p in P)
    pool_tunai = sum(CO[t]['_']['pool'][g_] for g_ in POOL_ID) + CO[t]['_']['gerak_tot']
    dasar_lain = ga_tot + pool_tunai + kirim_l1 + promosi + listing + jual_engine
    capex = sum(FA[t][x]['capex'] for x in A)
    ppn_m = (beli_b + dasar_lain + capex) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph25 = v('L1.13.PPH25', '', t); pph29 = v('L1.13.BAYAR_PPH29', '', t)
    pph_akhir = st['pph'] + pph - pph25 - pph29
    # K-90..K-96
    f_ = 1 + TPPN * PMASUK
    ub = beli_b * f_ * v('L1.14.DPO_BAHAN', '', t) / D
    ul = dasar_lain * f_ * v('L1.14.DPO_LAIN', '', t) / D
    akr = (ga_tot + pool_tunai) * v('L1.12.HARI_AKRUAL', '', t) / D
    pesangon = v('L1.9.BAYAR_PESANGON', '', t)
    imb = st['imb'] + imbal - pesangon + ukur
    prov = st['prov'] + prov_b - prov_p
    pers_bruto = sum(INV[t][p]['ev'] for p in P)
    pers = pers_bruto - pen_akhir
    piut_pr = sum(PRN[t][r]['piut'] for r in RR); um_pr = sum(PRN[t][r]['um'] for r in RR)
    ump = {c: v('L1.14.UM_PELANGGAN', ix(c=c), t) for c in C}; umpk = v('L1.14.UM_PEMASOK', '', t)
    pemb = FIN[t]['saldo']
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    mka = sum(piut.values()) - sum(ckpn.values()) + pers + piut_pr + um_pr + umpk + PP[t]['akhir']
    mkl = ub + ul + sum(ump.values()) + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + prov + pemb
    # K-103
    op = lb + peny_tot + b_pt - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl']) - ukur
    hasil = sum(FA[t][x]['hasil'] for x in A)
    inv = hasil - capex
    cair = v('L1.12.CAIR', ix(f=KI), t); angs = v('L1.12.ANGSURAN', ix(f=KI), t)
    setmod = v('L1.13.SETOR_MODAL', '', t); div = v('L1.13.DIVIDEN', '', t)
    fin0 = cair - angs - LS[t]['pokok'] + setmod - div
    kas_pre = st['kas'] + op + inv + fin0
    kmin = v('L1.12.KAS_MIN', '', t); plaf = v('L1.12.PLAFON', ix(f=RK), t)
    rv = min(kmin - kas_pre, plaf - st['rk']) if kas_pre < kmin else -min(kas_pre - kmin, st['rk'])
    fin = fin0 + rv
    kas = kas_pre + rv
    # kas metode langsung (pemeriksaan terpisah)
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['upah_hb'] - (SD[t][k]['ug'] - st['ug'][k]) +
                  SD[t][k]['bpjs'] - (SD[t][k]['ub'] - st['ubp'][k]) + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    masuk = (sum(neto_c[c] * (1 + PKENA[c] * TPPN) for c in C) - (sum(piut.values()) - sum(st['piut'].values()))
             + JASA_P[t] * (1 + TPPN)
             + (sum(ump.values()) - sum(st['ump'].values()))
             + sum(PRN[t][r]['terima_kas'] for r in RR) + (pemb - FIN[t]['awal'])
             + hasil + pbunga + lain_in + max(F(0), rv) + cair + setmod)
    keluar = (beli_b * f_ - (ub - st['ub']) + dasar_lain * f_ - (ul - st['ul']) - (akr - st['akr'])
              + sum(PRN[t][r]['um'] - PRN[t][r]['um0'] for r in RR) + (umpk - st['umpk'])
              + hpp_jasa + komisi_l1 + alok_bersama
              + sdm_kas + pesangon + prov_p + PP[t]['bayar'] + capex * f_ + LS[t]['bayar']
              + bunga_ki + bunga_rk + bunga_stok + angs + setor + pph25 + pph29 + div + max(F(0), -rv))
    kas_langsung = st['kas'] + masuk - keluar
    # K-102
    fa_h = sum(FA[t][x]['h'] for x in A); fa_ak = sum(FA[t][x]['ak'] for x in A); adp = sum(FA[t][x]['adp'] for x in A)
    ki = st['ki'] + cair - angs; rk = st['rk'] + rv
    sl = st['sl'] + lb - div
    akum_oci = st['oci'] + oci
    modal = st['modal'] + setmod
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + pt
    liab = mkl + ki + rk + LS[t]['liab']
    ek = modal + sl + akum_oci
    R[t] = dict(rev=rev, neto_c=neto_c, pend=pend, hpp_b=hpp_b, layan=layan, idle=idle, rusak=rusak, susut=susut, hapus=hapus,
                pen_akhir=pen_akhir, pen_awal=pen_awal, b_nrv=b_nrv, tolak=tolak, insentif=insentif, klaim_rusak=klaim_rusak,
                hpp_jasa=hpp_jasa, hpp=hpp, promosi=promosi, listing=listing, kirim_l1=kirim_l1, komisi_l1=komisi_l1,
                kirim_e=kirim_e, saluran=saluran, khusus=khusus, garansi=garansi,
                jual_engine=jual_engine, piut=piut, ckpn=ckpn, ckpn0=sum(st['ckpn'].values()),
                piut0=sum(st['piut'].values()), bck=bck, peny_jual=peny_jual, bj=bj, ga=ga, ga_tot=ga_tot, imbal=imbal,
                peny_umum=peny_umum, bu=bu, laba_lepas=laba_lepas, prov_b=prov_b, prov_p=prov_p, prov=prov, prov0=st['prov'],
                lain_in=lain_in, pbunga=pbunga, lain=lain, ebit=ebit, peny_tot=peny_tot, ebitda=ebit + peny_tot,
                bunga_ki=bunga_ki, bunga_rk=bunga_rk,
                bunga_stok=bunga_stok, keu=keu, lsp=lsp, pkp=pkp, pph_ytd=pph_ytd, pph=pph, pt=pt, pt0=st['pt'], b_pt=b_pt,
                lb=lb, ukur=ukur, oci=oci, akum_oci=akum_oci, ppn_k=ppn_k, beli_b=beli_b, pool_tunai=pool_tunai,
                dasar_lain=dasar_lain, capex=capex, ppn_m=ppn_m, setor=setor, ppn_awal=st['ppn'], ppn_akhir=ppn_akhir,
                pph25=pph25, pph29=pph29, pph_awal=st['pph'], pph_akhir=pph_akhir, ub=ub, ul=ul, akr=akr, imb=imb, imb0=st['imb'],
                pesangon=pesangon, pers_bruto=pers_bruto, pers=pers, piut_pr=piut_pr, um_pr=um_pr, ump=ump, umpk=umpk, pemb=pemb,
                thr=thr, bon=bon, ug=ug, ubp=ubp, mka=mka, mkl=mkl, mka0=prev['mka'], mkl0=prev['mkl'], op=op, hasil=hasil,
                inv=inv, fin0=fin0, kas_pre=kas_pre, rv=rv, fin=fin, kas0=st['kas'], kas=kas, kas_langsung=kas_langsung,
                angs=angs, div=div, modal=modal,
                fa_h=fa_h, fa_ak=fa_ak, adp=adp, ki=ki, rk=rk, sl=sl, sl0=st['sl'], aset=aset,
                liab=liab, ek=ek, rou=LS[t]['rou'], liab_sewa=LS[t]['liab'], prepaid=PP[t]['akhir'], ki0=st['ki'],
                rk0=st['rk'], sdm_kas=sdm_kas)
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, ki=ki, rk=rk, sl=sl,
              ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K}, prov=prov, pt=pt, oci=akum_oci,
              ump=ump, umpk=umpk, modal=modal)
    prev = dict(mka=mka, mkl=mkl)

# ------------------------------------------------------------------ pemeriksaan sendiri
def periksa():
    out = [('2026-12', 'neraca pembuka aset - liab - ekuitas', OPEN['aset'] - OPEN['liab'] - OPEN['ek']),
           ('2026-12', 'tb_awal berjumlah nol', sum(TB0.values()))]
    for t in T:
        x = R[t]
        out.append((t, 'aset - liab - ekuitas', x['aset'] - x['liab'] - x['ek']))
        out.append((t, 'kas tidak langsung - kas langsung', x['kas'] - x['kas_langsung']))
        out.append((t, 'kas awal + arus kas bersih - kas akhir', x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']))
        for p in P:
            w_ = INV[t][p]
            out.append((t, f'mutasi unit {p}', w_['su'] + w_['masuk'] - w_['jual'] + w_['layak'] - w_['susut'] - w_['hapus'] - w_['akhir']))
            out.append((t, f'unit dibeli = layak + diklaim {p}', w_['beli'] - w_['masuk'] - w_['klaim_u']))
            out.append((t, f'saldo Rp = stok akhir x biaya rata-rata {p}', w_['ev'] - w_['akhir'] * w_['avg']))
            out.append((t, f'target stok tercapai {p}', w_['akhir'] - w_['target']))
            out.append((t, f'garansi = unit servis x biaya kirim {p}',
                        GAR[t][p]['rp'] - v('L3.OPS32.UNIT_SERVIS_GARANSI', ix(p=p), t) * v('L3.OPS32.KIRIM_SERVIS_UNIT', ix(p=p), t)))
            assert w_['butuh'] > 0, (t, p)
        out.append((t, 'rabat per produk - rabat per distributor',
                    sum(INV[t][p]['rabat'] for p in P) - sum(PRN[t][r]['rab'] for r in RR)))
        out.append((t, 'klaim terhitung - komponen',
                    sum(PRN[t][r]['terhitung'] for r in RR) - sum(INV[t][p][k_] for p in P
                        for k_ in ('klaim_rp', 'klaim_rusak', 'insentif', 'komp', 'rabat'))))
        c_ = CO[t]['_']
        out.append((t, 'pool dasar - (alokasi + menganggur)',
                    sum(c_['pool'].values()) - sum(CO[t][p]['ovh_alok'] for p in P) - c_['idle']))
        out.append((t, 'gerak - alokasi gerak', c_['gerak_tot'] - sum(CO[t][p]['ovh_gerak'] for p in P)))
        out.append((t, 'SDM langsung - upah produk', SD[t]['LANGSUNG']['tot'] - sum(CO[t][p]['upah'] for p in P)))
        out.append((t, 'mutasi aset tetap', sum(FA[t][x]['h_awal'] + FA[t][x]['pindah'] - FA[t][x]['lepas_h'] - FA[t][x]['h'] for x in A)))
        out.append((t, 'mutasi akumulasi', sum(FA[t][x]['ak_awal'] + FA[t][x]['peny'] - FA[t][x]['lepas_ak'] - FA[t][x]['ak'] for x in A)))
    return out

if __name__ == '__main__':
    for t in T:
        x = R[t]; cap = CAP[t]
        print('==', t, 'IINF', float(IINF[t]), 'hk', cap['hk'], 'teknisi', round(float(HC_TEK[t]), 4))
        for p in P:
            w_ = INV[t][p]
            print('  ', p, 'jual', round(float(w_['jual']), 2), 'retur', round(float(w_['uret']), 3), 'target', round(float(w_['target']), 1),
                  'beli', round(float(w_['beli']), 1), 'akhir', round(float(w_['akhir']), 1), 'hp', float(w_['hp']),
                  'avg', round(float(w_['avg']), 2), 'ev', rnd(w_['ev']), 'nrv', round(float(w_['nrv']), 5), 'pen', rnd(w_['pen']))
        print(' util', {s: round(float(u), 4) for s, u in cap['util'].items()})
        print(' umax', round(float(cap['umax']), 4), 'ruang', round(float(cap['util_ruang']), 4), 'fs', round(float(cap['fs']), 4),
              'jm', round(float(cap['jm_tot']), 1), 'jo', round(float(cap['jo_tot']), 1), 'idle', rnd(CO[t]['_']['idle']))
        for c in C:
            s_ = SHIP[t][c]
            print('  ', c, 'unit', round(float(s_['u']), 2), 'trip a/b', round(float(s_['trip_a']), 3), round(float(s_['trip_b']), 3),
                  'kirim', rnd(s_['kirim']), 'mdr', rnd(s_['saluran']), 'subsidi', rnd(s_['khusus']), 'neto', rnd(x['neto_c'][c]))
        print(' SDM', {k: rnd(SD[t][k]['tot']) for k in K}, 'harian', rnd(SD[t]['LANGSUNG']['harian']), 'borong', rnd(SD[t]['LANGSUNG']['borong']))
        print(' pend', rnd(x['pend']), 'hpp', rnd(x['hpp']), 'bj', rnd(x['bj']), 'bu', rnd(x['bu']), 'ebit', rnd(x['ebit']),
              'keu', rnd(x['keu']), 'lb', rnd(x['lb']), 'nrv', rnd(x['b_nrv']), 'bck', rnd(x['bck']))
        print(' kas', rnd(x['kas']), 'op', rnd(x['op']), 'rv', rnd(x['rv']), 'ppn', rnd(x['ppn_akhir']), 'pph', rnd(x['pph_akhir']),
              'aset', rnd(x['aset']), 'liab+ek', rnd(x['liab'] + x['ek']))
    bad = [(t, n, float(x)) for t, n, x in periksa() if x != 0]
    print('periksa: selisih tidak nol =', bad)
