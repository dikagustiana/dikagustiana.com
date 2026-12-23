# Hitung tangan KUNCI OPS-27 (penyusun kunci), langsung dari KEBIJAKAN.md OPS-27 dan masukan/ apa adanya.
# Tidak membaca registry/mesin/paket/tertutup. Presisi penuh (Fraction); pembulatan hanya saat menulis kunci.
# Lapis umum disesuaikan dari skenario_ops31/hitung.py (butir bertanda † dibaca ulang); bagian B-E ditulis baru.
import csv
from fractions import Fraction as F

OUT = '/home/claude/backtest/OPS-27'
MAS = OUT + '/masukan'

def rd(path): return list(csv.DictReader(open(path, encoding='utf-8')))

# ------------------------------------------------------------------ baca masukan
PER = rd(MAS + '/periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ANG = rd(MAS + '/anggota.csv')
def mem(d): return [r['anggota'] for r in ANG if r['dimensi'] == d]
def attr(d, a, key):
    for r in ANG:
        if r['dimensi'] == d and r['anggota'] == a and r['atribut']:
            for kv in r['atribut'].split(';'):
                k_, v = kv.split('=', 1)
                if k_ == key: return v
    return None
P, C, RR, S, G, K, A, FAS = mem('p'), mem('c'), mem('r'), mem('s'), mem('g'), mem('k'), mem('a'), mem('f')
DEPT = mem('d')[0]; SEWA = mem('l')[0]

ISI = {}
for r in rd(MAS + '/isian.csv'):
    ISI.setdefault(r['id'], {})[(r['indeks'], r['periode'])] = r['nilai']
def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())
def raw(id_, idx='', t=None):
    d = ISI.get(id_, {})
    if t is not None and (idx, t) in d: return d[(idx, t)]
    return d.get((idx, '*'))
def g(id_, idx='', t=None):
    v = raw(id_, idx, t)
    return F(v) if v not in (None, '') else F(0)
def gt(id_, idx='', t=None): return raw(id_, idx, t)

SA = {}
for r in rd(MAS + '/saldo_awal.csv'): SA[(r['id'], r['indeks'])] = F(r['nilai'])
def sa(id_, idx=''): return SA.get((id_, idx), F(0))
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
def dv(a, b): return a / b if b else F(0)                  # pembagi dijaga

BASIS = {s: attr('s', s, 'L2.E1.BASIS_UPAH') for s in S}
assert all(BASIS[s] == gt('L2.E1.BASIS_UPAH', ix(s=s)) for s in S)
POOL_BASIS = dict(zip(G, ['jam orang', 'jam orang', 'jam alat', 'jam alat', 'jam alat', 'jam alat', 'luas', 'luas', 'unit terjual', 'luas']))
POOL_DASAR_ID = {G[3]: 'L2.E1.POOL_LISTRIK_DASAR', G[4]: 'L2.E1.POOL_AIR_DASAR', G[5]: 'L2.E1.POOL_PEML_ALAT_DASAR',
                 G[6]: 'L2.E1.POOL_PEML_BANG_DASAR', G[7]: 'L2.E1.POOL_KEAMANAN_DASAR', G[8]: 'L2.E1.POOL_MUTU_DASAR',
                 G[9]: 'L2.E1.POOL_ASURANSI_STOK_DASAR'}
POOL_TARIF_ID = {G[3]: 'L2.E1.POOL_LISTRIK_TARIF', G[4]: 'L2.E1.POOL_AIR_TARIF', G[5]: 'L2.E1.POOL_PEML_ALAT_TARIF'}
GA_ID = ['L1.10.SEWA_KANTOR_DASAR', 'L1.10.UTIL_KANTOR_DASAR', 'L1.10.KOMUNIKASI_DASAR', 'L1.10.ATK_DASAR', 'L1.10.PERJALANAN_DASAR',
         'L1.10.PROFESIONAL_DASAR', 'L1.10.IZIN_DASAR', 'L1.10.ASURANSI_DASAR', 'L1.10.TI_DASAR', 'L1.10.PEML_KANTOR_DASAR',
         'L1.10.REPRESENTASI_DASAR', 'L1.10.SUMBANGAN_DASAR', 'L1.10.BANK_DASAR', 'L1.10.LAIN_UMUM_DASAR']

# skenario (K-08) kosong di masukan ini; tetap dibaca
SV, SH, SB, SE, SU = (g('L1.17.' + n) for n in ('SKEN_VOL', 'SKEN_HARGA', 'SKEN_BAHAN', 'SKEN_ENERGI', 'SKEN_UPAH'))

# ------------------------------------------------------------------ kalender, indeks (K-05, K-07)
HK = {t: DAYS[t] - g('L1.1.HARI_LIBUR', '', t) for t in T}
IINF, IUPAH = {}, {}
a_, b_ = F(1), F(1)
for t in T:
    a_ *= 1 + g('L1.1.INFLASI', '', t); b_ *= 1 + g('L1.1.NAIK_UPAH', '', t); IINF[t] = a_; IUPAH[t] = b_

# ------------------------------------------------------------------ B. penjualan (K-10..K-14)
REV = {t: {} for t in T}
for t in T:
    for p in P:
        for c in C:
            pc_ = ix(p=p, c=c)
            pesan = g('L2.E1.VOL_PESAN', pc_, t)
            pem = g('L3.OPS27.PEMENUHAN_STOK', ix(p=p), t) * (1 - g('L3.OPS27.PORSI_TAHAN_KREDIT', ix(c=c), t))
            v = pesan * pem * (1 + SV)
            h = g('L3.OPS27.HARGA_DAFTAR', pc_, t) * (1 + SH)
            kot = v * h
            dpct = g('L3.OPS27.DISKON_PELANGGAN', pc_, t)
            pot = kot * dpct
            ppct = g('L2.E1.PROMO_PCT', pc_, t)
            promo = (kot - pot) * ppct
            rpct = sum(g(f'L3.OPS27.RETUR_ALASAN_{j}', pc_, t) for j in (1, 2, 3))
            ret = (kot - pot - promo) * rpct
            REV[t][(p, c)] = dict(pesan=pesan, pem=pem, v=v, h=h, kot=kot, dpct=dpct, pot=pot, ppct=ppct, promo=promo,
                                  rpct=rpct, ret=ret, neto=kot - pot - promo - ret, uret=v * rpct)
JUAL = {t: {p: sum(REV[t][(p, c)]['v'] for c in C) for p in P} for t in T}
KIRIMU = {t: {c: sum(REV[t][(p, c)]['v'] for p in P) for c in C} for t in T}
URET = {t: {p: sum(REV[t][(p, c)]['uret'] for c in C) for p in P} for t in T}
NETO_C = {t: {c: sum(REV[t][(p, c)]['neto'] for p in P) for c in C} for t in T}

# ------------------------------------------------------------------ K-15, K-15a, K-15b
SHIP = {t: {} for t in T}
AWAK = {}      # jam awak per unit ditangani (K-15b, revisi 10): diisi di bagian C sesudah unit ditangani (K-21)
for t in T:
    for c in C:
        cc = ix(c=c); u = KIRIMU[t][c]
        pes = g('L3.OPS27.PESANAN_BULAN', cc, t)
        upp = dv(u, pes)                                                           # unit per pesanan = unit per titik antar
        berat = dv(sum(g('L3.OPS27.BERAT_UNIT', ix(p=p), t) * REV[t][(p, c)]['v'] for p in P), u)
        muat = dv(g('L3.OPS27.KAP_KG_ARMADA', cc, t), berat)
        tarif_u = g('L3.OPS27.TARIF_KG_ANGKUT', cc, t) * berat
        ps = g('L3.OPS27.PORSI_ARMADA_SENDIRI', cc, t)
        drop = g('L3.OPS27.DROP_RUTE', cc, t)
        titik = dv(u, upp)
        trip_a = dv(titik * ps, drop)
        trip_b = dv(u * ps, muat)
        trip = max(trip_a, trip_b)
        km = trip * g('L3.OPS27.KM_RUTE', cc, t)
        bbm = km * g('L3.OPS27.BBM_KM', cc, t) * g('L2.E1.HARGA_BBM', '', t) * IINF[t] * (1 + SE)
        rawat = km * g('L2.E1.PERAWATAN_KM', cc, t) * IINF[t]
        tol = trip * g('L3.OPS27.TOL_PER_TRIP', cc, t)
        jasa = u * (1 - ps) * tarif_u
        saluran = NETO_C[t][c] * g('L2.E1.KOMISI_SALURAN_PCT', cc, t)
        khusus = g('L2.E1.BEBAN_JUAL_LAIN', cc, t)
        jam_trip = g('L3.OPS27.JAM_TRIP', cc, t)
        SHIP[t][c] = dict(u=u, pes=pes, upp=upp, berat=berat, muat=muat, tarif_u=tarif_u, ps=ps, drop=drop, titik=titik,
                          trip_a=trip_a, trip_b=trip_b, trip=trip, km=km, bbm=bbm, rawat=rawat, tol=tol, jasa=jasa,
                          kirim=bbm + rawat + tol + jasa, saluran=saluran, khusus=khusus, jam_trip=jam_trip,
                          jam_awak=trip * jam_trip)

# ------------------------------------------------------------------ D. pembelian dan persediaan (K-24..K-28d)
RABAT_R = {r: g('L3.OPS27.CAPAI_TARGET', ix(r=r)) * g('L3.OPS27.TARIF_RABAT_TARGET', ix(r=r)) for r in RR}
PORSI_PR = {(p, r): g('L2.E1.PORSI_PRINSIPAL', ix(p=p, r=r)) for p in P for r in RR}
INV = {t: {} for t in T}
for p in P:
    pp_ = ix(p=p)
    su, sv, pen0 = sa('L2.E1.STOK_UNIT', pp_), sa('L2.E1.SALDO_DAGANG', pp_), sa('L2.E1.PENYISIHAN_SALDO', pp_)
    for i, t in enumerate(T):
        jual = JUAL[t][p]; jual_n = JUAL[T[nxt_i(i)]][p]
        uret = URET[t][p]; lpct = g('L3.OPS27.LAYAK_JUAL_PCT', pp_, t)
        layak = uret * lpct; rusak = uret - layak
        susut = su * g('L3.OPS27.SELISIH_OPNAME_PCT', pp_, t); hapus = su * g('L2.E1.HAPUS_PCT', pp_, t)
        pengaman = g('L3.OPS27.HARI_PENGAMAN_DASAR', pp_, t) + g('L3.OPS27.HARI_STOK_TAMBAH', pp_, t)
        hari = g('L3.OPS27.LEAD_TIME_PRINSIPAL', pp_, t) + g('L3.OPS27.SIKLUS_PESAN_SKU', pp_, t) + pengaman
        target = jual_n * hari / DAYS[t]
        butuh = max(F(0), jual - layak + hapus + susut + target - su)
        sel_terima = g('L3.OPS27.RUSAK_TERIMA_PCT', pp_, t) + g('L3.OPS27.KURANG_TERIMA_PCT', pp_, t)
        ft = 1 - sel_terima
        beli = butuh / ft
        masuk = beli * ft
        klaim_u = beli * sel_terima
        akhir = su + masuk - jual + layak - susut - hapus
        hp = g('L2.E1.HARGA_LOKAL', pp_, t) * (1 + SB) + g('L2.E1.ONGKOS_MASUK', pp_, t)
        beli_rp = beli * hp
        rabat_pct = sum(PORSI_PR[(p, r)] * RABAT_R[r] for r in RR)
        rabat = beli_rp * rabat_pct
        klaim_rp = klaim_u * hp
        komp = su * g('L2.E1.PP_UNIT', pp_, t)
        avg = dv(sv + beli_rp - klaim_rp - rabat - komp, su + masuk)
        hpp = (jual - uret) * avg
        b_rusak = rusak * avg; b_susut = susut * avg; b_hapus = hapus * avg
        ev = sv + beli_rp - klaim_rp - rabat - komp - hpp - b_rusak - b_susut - b_hapus
        umur_lama = g('L3.OPS27.PORSI_UMUR_LAMA', pp_, t); nrv = g('L3.OPS27.NRV_POTONGAN', pp_, t)
        pen = ev * umur_lama * nrv
        insentif = jual * g('L3.OPS27.INSENTIF_TARGET_UNIT', pp_, t)
        klaim_rusak = b_rusak * g('L3.OPS27.KLAIM_RUSAK_DITERIMA', pp_, t)
        INV[t][p] = dict(su=su, sv=sv, jual=jual, jual_n=jual_n, uret=uret, lpct=lpct, layak=layak, rusak=rusak, susut=susut,
                         hapus=hapus, pengaman=pengaman, hari=hari, target=target, butuh=butuh, sel_terima=sel_terima, ft=ft,
                         beli=beli, masuk=masuk, klaim_u=klaim_u, akhir=akhir, hp=hp, beli_rp=beli_rp, rabat_pct=rabat_pct,
                         rabat=rabat, klaim_rp=klaim_rp, komp=komp, avg=avg, hpp=hpp, b_rusak=b_rusak, b_susut=b_susut,
                         b_hapus=b_hapus, ev=ev, pen0=pen0, pen=pen, umur_lama=umur_lama, nrv=nrv, insentif=insentif,
                         klaim_rusak=klaim_rusak, biaya=ev * g('L2.E1.PORSI_DIBIAYAI', pp_, t),
                         ruang=akhir * g('L2.E1.RUANG_UNIT', pp_, t))
        su, sv, pen0 = akhir, ev, pen

PRN = {t: {} for t in T}
piut_pr = {r: sa('L2.E1.PIUTANG_PRINSIPAL', ix(r=r)) for r in RR}
um_pr = {r: sa('L2.E1.UM_PRINSIPAL', ix(r=r)) for r in RR}
FIN = {}
pemb = sa('L2.E1.SALDO_PEMBIAYAAN')
for i, t in enumerate(T):
    for r in RR:
        rr_ = ix(r=r)
        bagi = sum((INV[t][p]['klaim_rp'] + INV[t][p]['klaim_rusak'] + INV[t][p]['insentif'] + INV[t][p]['komp']) * PORSI_PR[(p, r)]
                   for p in P)
        beli_r = sum(INV[t][p]['beli_rp'] * PORSI_PR[(p, r)] for p in P)
        rab = beli_r * RABAT_R[r]
        terhitung = bagi + rab
        tolak = terhitung * g('L3.OPS27.KLAIM_DITOLAK_PCT', rr_, t)
        piut = (terhitung - tolak) * g('L3.OPS27.HARI_TAGIH', rr_, t) / DAYS[t]
        um = g('L2.E1.UM_PRINSIPAL', rr_, t)
        PRN[t][r] = dict(bagi=bagi, beli_r=beli_r, rab=rab, terhitung=terhitung, tolak=tolak, piut0=piut_pr[r], piut=piut,
                         um0=um_pr[r], um=um, terima_kas=terhitung - tolak - (piut - piut_pr[r]))
        piut_pr[r] = piut; um_pr[r] = um
    saldo = sum(INV[t][p]['biaya'] for p in P)
    FIN[t] = dict(awal=pemb, saldo=saldo, bunga=pemb * g('L2.E1.BUNGA_STOK_PCT', '', t) / 12)
    pemb = saldo

# ------------------------------------------------------------------ C. kapasitas (K-20..K-23, K-31)
CAP = {t: {} for t in T}
for t in T:
    hk = HK[t]
    def gs(id_, s): return g(id_, ix(s=s), t)
    avail = {s: hk * gs('L2.E1.SHIFT', s) * gs('L2.E1.JAM_SHIFT', s) * gs('L2.E1.LINI', s) * (1 - gs('L2.E1.HENTI_PCT', s)) for s in S}
    kapu = {s: avail[s] * gs('L2.E1.KAP_JAM', s) for s in S}
    ua = {(p, s): INV[t][p]['beli'] * gs('L2.E1.BOBOT_MASUK', s) + JUAL[t][p] * gs('L2.E1.BOBOT_KELUAR', s)
          + URET[t][p] * gs('L2.E1.BOBOT_RETUR', s) for p in P for s in S}
    AWAK[t] = dv(sum(SHIP[t][c]['jam_awak'] for c in C), sum(ua[(p, 'muat dan kirim')] for p in P))   # K-15b
    JMU = {(p, s): g('L2.E1.JAM_MESIN_UNIT', ix(p=p, s=s), t) for p in P for s in S}
    JOU = {(p, s): (AWAK[t] if s == 'muat dan kirim' else g('L2.E1.JAM_ORANG_UNIT', ix(p=p, s=s), t)) for p in P for s in S}
    ua_s = {s: sum(ua[(p, s)] for p in P) for s in S}
    jm_s = {s: sum(ua[(p, s)] * JMU[(p, s)] for p in P) for s in S}
    jo_s = {s: sum(ua[(p, s)] * JOU[(p, s)] for p in P) for s in S}
    jm_p = {p: sum(ua[(p, s)] * JMU[(p, s)] for s in S) for p in P}
    jo_p = {p: sum(ua[(p, s)] * JOU[(p, s)] for s in S) for p in P}
    opr = {s: gs('L2.E1.ORANG_PER_LINI', s) * gs('L2.E1.LINI', s) * gs('L2.E1.SHIFT', s) for s in S}
    jo_av = {s: opr[s] * gs('L2.E1.JAM_SHIFT', s) * hk for s in S}
    r1 = {s: dv(jm_s[s], avail[s]) for s in S}; r2 = {s: dv(ua_s[s], kapu[s]) for s in S}; r3 = {s: dv(jo_s[s], jo_av[s]) for s in S}
    util = {s: max(r1[s], r2[s], r3[s]) for s in S}
    umax = max(util.values()); s_max = max(S, key=lambda s: util[s])
    ruang = sum(INV[t][p]['ruang'] for p in P)
    util_ruang = dv(ruang, g('L2.E1.KAP_RUANG', '', t))
    acuan = max(umax, util_ruang)
    kapn = g('L2.E1.KAP_NORMAL', '', t)
    fs = min(F(1), acuan / kapn)
    CAP[t] = dict(hk=hk, avail=avail, kapu=kapu, ua=ua, ua_s=ua_s, jm_s=jm_s, jo_s=jo_s, jm_p=jm_p, jo_p=jo_p, opr=opr, jo_av=jo_av,
                  r1=r1, r2=r2, r3=r3, util=util, umax=umax, s_max=s_max, ruang=ruang, util_ruang=util_ruang, acuan=acuan,
                  kapn=kapn, fs=fs, jm_tot=sum(jm_p.values()), jo_tot=sum(jo_p.values()), JOU=JOU, JMU=JMU)

# ------------------------------------------------------------------ I, J. aset tetap, sewa, prepaid (K-60..K-65)
FA = {t: {} for t in T}
AS = {}
for a in A:
    ia = ix(a=a)
    AS[a] = dict(tuj=attr('a', a, 'L1.11.TUJUAN'), umur=g('L1.11.UMUR', ia), sisa=g('L1.11.NILAI_SISA', ia), tgl=gt('L1.11.TGL', ia),
                 siap=gt('L1.11.BULAN_SIAP', ia), lepas=gt('L1.11.BULAN_LEPAS', ia), h0=sa('L1.11.HARGA', ia), ak0=sa('L1.11.AKUM', ia),
                 adp0=sa('L1.11.ADP', ia))
    assert AS[a]['tuj'] == gt('L1.11.TUJUAN', ia)
    harga, akum, adp = AS[a]['h0'], AS[a]['ak0'], AS[a]['adp0']
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=g('L1.11.CAPEX', ia, t), peny=F(0),
                 lepas_h=F(0), lepas_ak=F(0), hasil=g('L1.11.HASIL_JUAL', ia, t), laba=F(0), pindah=F(0))
        adp += d['capex']
        if AS[a]['siap'] == t:
            d['pindah'] = adp; harga += adp; adp = F(0)
        if AS[a]['lepas'] == t:
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum)
            harga, akum = F(0), F(0)
        else:
            start = AS[a]['tgl'] or AS[a]['siap']
            umur = AS[a]['umur']
            if harga > 0 and start and mi(t) >= mi(start) and mi(t) < mi(start) + umur:
                d['peny'] = (harga - AS[a]['sisa']) / umur
                akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=AS[a]['tuj'])
        FA[t][a] = d

il = ix(l=SEWA)
SEWA_TUJUAN = attr('l', SEWA, 'L1.12.TUJUAN_SEWA'); SEWA_MULAI = gt('L1.12.MULAI_SEWA', il)
SEWA_MASA = int(g('L1.12.MASA_SEWA', il)); SEWA_DISK = g('L1.12.DISKONTO', il)
SEWA_BAYAR0 = g('L1.12.BAYAR_SEWA', il, SEWA_MULAI)          # nilai kini memakai pembayaran bulan mulai
rs = SEWA_DISK / 12
PV = SEWA_BAYAR0 * (1 - (1 + rs) ** (-SEWA_MASA)) / rs * (1 + rs)
LS = {}
liab, rou = sa('L1.12.LIAB_SEWA', il), sa('L1.12.ROU', il)
for t in T:
    d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0))
    if mi(t) >= mi(SEWA_MULAI) and mi(t) < mi(SEWA_MULAI) + SEWA_MASA:
        d['bunga'] = liab * rs
        if t == SEWA_MULAI:
            d['tambah'] = PV
        liab += d['tambah'] + d['bunga']
        d['bayar'] = g('L1.12.BAYAR_SEWA', il, t); liab -= d['bayar']
        d['peny'] = PV / SEWA_MASA; rou += d['tambah'] - d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
    LS[t] = d

PP = {}
pre0 = sa('L1.12.PREPAID_SALDO'); pre = pre0
MM = g('L1.12.MASA_MANFAAT')
SISA_AWAL = g('L1.12.SISA_MASA_AWAL') or MM
sisa_open = pre0
PBAYAR = {tb: F(v) for (idx, tb), v in ISI.get('L1.12.PREPAID_BAYAR', {}).items() if idx == '' and tb != '*' and v}
for i, t in enumerate(T):
    amort_open = min(sisa_open, pre0 / SISA_AWAL) if SISA_AWAL else F(0)
    sisa_open -= amort_open
    amort = amort_open
    for tb, v in PBAYAR.items():
        if mi(t) >= mi(tb) and mi(t) < mi(tb) + MM:
            amort += v / MM
    bayar = PBAYAR.get(t, F(0))
    PP[t] = dict(awal=pre, bayar=bayar, amort=amort, amort_open=amort_open, akhir=pre + bayar - amort)
    pre = PP[t]['akhir']

def peny_tuj(t, tuj):
    return sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == tuj) + (LS[t]['peny'] if SEWA_TUJUAN == tuj else 0)

# ------------------------------------------------------------------ H. SDM (K-50..K-58)
SD = {t: {} for t in T}
thr_b = {k: sa('L1.9.UTANG_THR', ix(k=k)) for k in K}; bon_b = {k: sa('L1.9.UTANG_BONUS', ix(k=k)) for k in K}
for i, t in enumerate(T):
    nmon = int(t[-2:])
    bthr = int(g('L1.9.BULAN_THR', '', t)); bbon = int(g('L1.9.BULAN_BONUS', '', t))
    tkes, bkes = g('L1.9.TARIF_KES', '', t), g('L1.9.BATAS_KES', '', t)
    tjht, bjht = g('L1.9.TARIF_JHT', '', t), g('L1.9.BATAS_JHT', '', t)
    tjkk, bjkk = g('L1.9.TARIF_JKK', '', t), g('L1.9.BATAS_JKK', '', t)
    tjkm, bjkm = g('L1.9.TARIF_JKM', '', t), g('L1.9.BATAS_JKM', '', t)
    tjp, bjp = g('L1.9.TARIF_JP', '', t), g('L1.9.BATAS_JP', '', t)
    def cap_(x, b): return min(x, b) if b else x
    for k in K:
        kk = ix(k=k)
        hc = g('L1.9.HC_DASAR', kk, t) + g('L1.9.HC_KHUSUS', kk, t)
        dasar = (g('L1.9.GAJI_POKOK', kk, t) + g('L1.9.TUNJANGAN', kk, t)) * IUPAH[t] * (1 + SU)
        gaji = hc * dasar * (1 + g('L1.9.LEMBUR_PCT', kk, t))
        harian = borong = F(0)
        if k == 'LANGSUNG':   # K-52
            harian = sum(CAP[t]['jo_s'][s] for s in S if BASIS[s] == 'JAM') * g('L1.9.TARIF_JAM_HARIAN', '', t) * IUPAH[t] * (1 + SU)
            borong = sum(CAP[t]['ua_s'][s] * g('L2.E1.TARIF_BORONG', ix(s=s), t) for s in S if BASIS[s] == 'BORONG') * IUPAH[t] * (1 + SU)
        upah_hb = harian + borong
        thr = hc * dasar * g('L1.9.FAKTOR_THR', kk, t) / 12
        bon = hc * dasar * g('L1.9.FAKTOR_BONUS', kk, t) / 12
        kes = hc * cap_(dasar, bkes) * tkes
        jht = hc * cap_(dasar, bjht) * tjht; jkk = hc * cap_(dasar, bjkk) * tjkk; jkm = hc * cap_(dasar, bjkm) * tjkm
        jp = hc * cap_(dasar, bjp) * tjp
        bpjs = kes + jht + jkk + jkm + jp
        thr_aw = thr_b[k]; thr_bayar = thr_aw + thr if nmon == bthr else F(0); thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]; bon_bayar = bon_aw + bon if nmon == bbon else F(0); bon_b[k] = bon_aw + bon - bon_bayar
        tot = gaji + upah_hb + thr + bon + bpjs
        ug = (gaji + upah_hb) * g('L1.9.HARI_BAYAR_GAJI', '', t) / DAYS[t]
        ub = bpjs * g('L1.9.HARI_BAYAR_BPJS', '', t) / DAYS[t]
        SD[t][k] = dict(hc=hc, dasar=dasar, gaji=gaji, harian=harian, borong=borong, upah_hb=upah_hb, thr=thr, bon=bon,
                        kes=kes, jht=jht, jkk=jkk, jkm=jkm, jp=jp, bpjs=bpjs, tot=tot, ug=ug, ub=ub, thr_aw=thr_aw,
                        thr_bayar=thr_bayar, thr_ak=thr_b[k], bon_ak=bon_b[k], bon_bayar=bon_bayar)

# ------------------------------------------------------------------ E. pool, alokasi, upah layan (K-29..K-34)
CO = {t: {} for t in T}
for t in T:
    I = IINF[t]; cap = CAP[t]; pb = g('L2.E1.PORSI_BERSAMA', '', t)
    pool = {G[0]: SD[t]['TIDAK_LANGSUNG']['tot'] * pb, G[1]: SD[t]['STAF_PABRIK']['tot'] * pb, G[2]: peny_tuj(t, 'PABRIK') * pb}
    for g_, id_ in POOL_DASAR_ID.items():
        pool[g_] = g(id_, '', t) * I * ((1 + SE) if g_ == 'listrik' else 1)
    gerak = {g_: g(id_, '', t) * cap['jm_tot'] * I * ((1 + SE) if g_ == 'listrik' else 1) for g_, id_ in POOL_TARIF_ID.items()}
    gerak_tot = sum(gerak.values())
    ovh_gerak = {p: dv(gerak_tot * cap['jm_p'][p], cap['jm_tot']) for p in P}
    luas = {p: g('L2.E1.LUAS_PRODUK', ix(p=p), t) for p in P}
    bas = {'jam orang': cap['jo_p'], 'jam alat': cap['jm_p'], 'luas': luas, 'unit terjual': JUAL[t]}
    var = {g_: pool[g_] * g('L2.E1.POOL_VAR_PCT', ix(g=g_), t) for g_ in G}
    tet = {g_: pool[g_] - var[g_] for g_ in G}
    serap = {g_: tet[g_] * cap['fs'] for g_ in G}
    nobasis = {g_: sum(bas[POOL_BASIS[g_]].values()) == 0 for g_ in G}
    idle = sum(tet[g_] - serap[g_] for g_ in G) + sum(var[g_] + serap[g_] for g_ in G if nobasis[g_])
    alok = {p: {g_: (F(0) if nobasis[g_] else (var[g_] + serap[g_]) * bas[POOL_BASIS[g_]][p] / sum(bas[POOL_BASIS[g_]].values()))
                 for g_ in G} for p in P}
    Lg = SD[t]['LANGSUNG']
    for p in P:
        upah = Lg['tot'] * pb * cap['jo_p'][p] / cap['jo_tot']
        ovh_alok = sum(alok[p].values())
        ovh = ovh_alok + ovh_gerak[p]
        CO[t][p] = dict(upah=upah, alok=alok[p], ovh_alok=ovh_alok, ovh_gerak=ovh_gerak[p], ovh=ovh, layan=upah + ovh)
    CO[t]['_'] = dict(pool=pool, gerak=gerak, gerak_tot=gerak_tot, var=var, tet=tet, serap=serap, idle=idle, bas=bas)

# ------------------------------------------------------------------ laporan (K-80..K-104)
CPEN = {c: g('L1.14.CKPN_PCT', ix(c=c)) for c in C}
R = {}
st = dict(kas=sa('L1.15.KAS'), piut={c: sa('L1.14.PIUTANG', ix(c=c)) for c in C}, ckpn={c: sa('L1.14.CKPN_SALDO', ix(c=c)) for c in C},
          akr=sa('L1.12.AKRUAL'), ub=sa('L1.14.UTANG_BAHAN'), ul=sa('L1.14.UTANG_LAIN'), imb=sa('L1.9.LIAB_IMBALAN'),
          ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'), ki=sa('L1.12.PINJAMAN', ix(f='kredit investasi')),
          rk=sa('L1.12.PINJAMAN', ix(f='rekening koran')), modal=sa('L1.13.MODAL'),
          ug={k: sa('L1.9.UTANG_GAJI', ix(k=k)) for k in K}, ubp={k: sa('L1.9.UTANG_BPJS', ix(k=k)) for k in K},
          lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0), prov=sa('L1.12.PROVISI'), pt=sa('L1.13.PAJAK_TANGGUHAN_SALDO'),
          oci=sa('L1.13.AKUM_OCI'), ump={c: sa('L1.14.UM_PELANGGAN', ix(c=c)) for c in C}, umpk=sa('L1.14.UM_PEMASOK'),
          sl=sa('L1.13.SALDO_LABA'))
FKI, FRK = 'kredit investasi', 'rekening koran'
assert attr('f', FKI, 'L1.12.JENIS') == 'BERJANGKA' and attr('f', FRK, 'L1.12.JENIS') == 'REVOLVER'

def bs_open():
    piut = sum(st['piut'].values()); ck = sum(st['ckpn'].values())
    dag = sum(sa('L2.E1.SALDO_DAGANG', ix(p=p)) for p in P); pen = sum(sa('L2.E1.PENYISIHAN_SALDO', ix(p=p)) for p in P)
    lain_e = sum(sa('L2.E1.PIUTANG_PRINSIPAL', ix(r=r)) + sa('L2.E1.UM_PRINSIPAL', ix(r=r)) for r in RR)
    mka = piut - ck + dag - pen + lain_e + st['umpk'] + pre0
    mkl = (st['ub'] + st['ul'] + sum(st['ump'].values()) + st['akr'] + sum(sa('L1.9.UTANG_THR', ix(k=k)) for k in K)
           + sum(st['ug'].values()) + sum(st['ubp'].values()) + sum(sa('L1.9.UTANG_BONUS', ix(k=k)) for k in K) + st['imb']
           + st['pph'] + st['ppn'] + st['prov'] + sa('L2.E1.SALDO_PEMBIAYAAN'))
    fa = sum(AS[a]['h0'] - AS[a]['ak0'] + AS[a]['adp0'] for a in A)
    aset = st['kas'] + mka + fa + sa('L1.12.ROU', il) + st['pt']
    liab = mkl + st['ki'] + st['rk'] + sa('L1.12.LIAB_SEWA', il)
    return dict(mka=mka, mkl=mkl, aset=aset, liab=liab, ek=st['modal'] + st['sl'] + st['oci'], fa=fa)
OPEN = bs_open()
prev = dict(mka=OPEN['mka'], mkl=OPEN['mkl'])

for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]
    TPPN, PMASUK = g('L1.13.TARIF_PPN', '', t), g('L1.13.PORSI_PPN_MASUKAN', '', t)
    PKENA = {c: g('L1.13.PORSI_KENA_PPN', ix(c=c), t) for c in C}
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
    kirim_l1 = sum(KIRIMU[t][c] * g('L1.8.KIRIM_UNIT', ix(c=c), t) for c in C)
    komisi_l1 = sum(neto_c[c] * g('L1.8.KOMISI_PCT', ix(c=c), t) for c in C)
    promosi = g('L1.8.PROMOSI_DASAR', '', t) * I
    listing = sum(g('L1.8.LISTING', ix(c=c), t) for c in C)
    kirim_e = sum(SHIP[t][c]['kirim'] for c in C); saluran = sum(SHIP[t][c]['saluran'] for c in C)
    khusus = sum(SHIP[t][c]['khusus'] for c in C)
    jual_engine = kirim_e + saluran + khusus
    piut = {c: neto_c[c] * (1 + PKENA[c] * TPPN) * g('L1.14.DSO', ix(c=c), t) / D for c in C}
    ckpn = {c: piut[c] * CPEN[c] for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = peny_tuj(t, 'JUAL')
    bj = kirim_l1 + komisi_l1 + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + jual_engine
    # beban umum (K-45)
    ga = {id_: g(id_, ix(d=DEPT), t) * I for id_ in GA_ID}
    ga_tot = sum(ga.values())
    peny_umum = peny_tuj(t, 'UMUM')
    imbal = g('L1.9.IMBALAN_KERJA', '', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + imbal + PP[t]['amort']
    # lain-lain, keuangan (K-100)
    laba_lepas = sum(FA[t][a]['laba'] for a in A)
    prov_b = g('L1.12.PROVISI_BEBAN', '', t) if ('', t) in ISI.get('L1.12.PROVISI_BEBAN', {}) else F(0)
    prov_p = g('L1.12.PROVISI_PAKAI', '', t) if ('', t) in ISI.get('L1.12.PROVISI_PAKAI', {}) else F(0)
    lain_in = g('L1.15.LAIN_LAIN', '', t) if ('', t) in ISI.get('L1.15.LAIN_LAIN', {}) else F(0)
    pdpt_bunga = g('L1.15.PDPT_BUNGA', '', t)
    lain = laba_lepas + lain_in - prov_b
    ebit = pend - hpp - bj - bu + lain
    peny_tot = sum(FA[t][a]['peny'] for a in A) + LS[t]['peny']
    bunga_ki = st['ki'] * g('L1.12.BUNGA_PCT', ix(f=FKI), t) / 12
    bunga_rk = st['rk'] * g('L1.12.BUNGA_PCT', ix(f=FRK), t) / 12
    bunga_stok = FIN[t]['bunga']
    keu = bunga_ki + bunga_rk + LS[t]['bunga'] + bunga_stok - pdpt_bunga
    lsp = ebit - keu
    # pajak (K-83..K-87)
    kor = g('L1.13.KOREKSI', '', t)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += kor
    pkp = st['lsp_ytd'] + st['kor_ytd'] - g('L1.13.RUGI_FISKAL_AWAL', '', t)
    pph_ytd = max(F(0), pkp) * g('L1.13.TARIF_PPH', '', t)
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    pt = g('L1.13.PAJAK_TANGGUHAN_SALDO', '', t); b_pt = st['pt'] - pt
    lb = lsp - pph - b_pt
    ukur = g('L1.9.UKUR_ULANG', '', t) if ('', t) in ISI.get('L1.9.UKUR_ULANG', {}) else F(0)
    oci = -ukur
    pesangon = g('L1.9.BAYAR_PESANGON', '', t) if ('', t) in ISI.get('L1.9.BAYAR_PESANGON', {}) else F(0)
    # PPN (K-80..K-82)
    ppn_k = sum(neto_c[c] * PKENA[c] for c in C) * TPPN
    beli_b = sum(INV[t][p]['beli_rp'] for p in P)
    pool_tunai = sum(CO[t]['_']['pool'][g_] for g_ in POOL_DASAR_ID) + CO[t]['_']['gerak_tot']
    dasar_lain = ga_tot + pool_tunai + kirim_l1 + promosi + listing + jual_engine
    capex = sum(FA[t][a]['capex'] for a in A)
    ppn_m = (beli_b + dasar_lain + capex) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph25 = g('L1.13.PPH25', '', t) if ('', t) in ISI.get('L1.13.PPH25', {}) else F(0)
    pph29 = g('L1.13.BAYAR_PPH29', '', t) if ('', t) in ISI.get('L1.13.BAYAR_PPH29', {}) else F(0)
    pph_akhir = st['pph'] + pph - pph25 - pph29
    # modal kerja (K-90..K-96)
    f_ = 1 + TPPN * PMASUK
    ub = beli_b * f_ * g('L1.14.DPO_BAHAN', '', t) / D
    ul = dasar_lain * f_ * g('L1.14.DPO_LAIN', '', t) / D
    akr = (ga_tot + pool_tunai) * g('L1.12.HARI_AKRUAL', '', t) / D
    imb = st['imb'] + imbal - pesangon + ukur
    prov = st['prov'] + prov_b - prov_p
    pers_bruto = sum(INV[t][p]['ev'] for p in P)
    pers = pers_bruto - pen_akhir
    piut_pr = sum(PRN[t][r]['piut'] for r in RR); um_pr = sum(PRN[t][r]['um'] for r in RR)
    ump = {c: (g('L1.14.UM_PELANGGAN', ix(c=c), t) if (ix(c=c), t) in ISI.get('L1.14.UM_PELANGGAN', {}) or
               (ix(c=c), '*') in ISI.get('L1.14.UM_PELANGGAN', {}) else F(0)) for c in C}
    umpk = g('L1.14.UM_PEMASOK', '', t)
    pemb = FIN[t]['saldo']
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    mka = sum(piut.values()) - sum(ckpn.values()) + pers + piut_pr + um_pr + umpk + PP[t]['akhir']
    mkl = ub + ul + sum(ump.values()) + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + prov + pemb
    # arus kas (K-103)
    op = lb + peny_tot + b_pt - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl']) - ukur
    hasil = sum(FA[t][a]['hasil'] for a in A)
    inv = hasil - capex
    cair = g('L1.12.CAIR', ix(f=FKI), t) if (ix(f=FKI), t) in ISI.get('L1.12.CAIR', {}) else F(0)
    angs = g('L1.12.ANGSURAN', ix(f=FKI), t) if (ix(f=FKI), t) in ISI.get('L1.12.ANGSURAN', {}) else F(0)
    setor_modal = g('L1.13.SETOR_MODAL', '', t) if ('', t) in ISI.get('L1.13.SETOR_MODAL', {}) else F(0)
    divi = g('L1.13.DIVIDEN', '', t) if ('', t) in ISI.get('L1.13.DIVIDEN', {}) else F(0)
    fin0 = cair - angs - LS[t]['pokok'] + setor_modal - divi
    kas_pre = st['kas'] + op + inv + fin0
    kas_min = g('L1.12.KAS_MIN', '', t); plafon = g('L1.12.PLAFON', ix(f=FRK), t)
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
             + hasil + pdpt_bunga + lain_in + cair + setor_modal + max(F(0), rv))
    keluar = (beli_b * f_ - (ub - st['ub']) + dasar_lain * f_ - (ul - st['ul']) - (akr - st['akr'])
              + sum(PRN[t][r]['um'] - PRN[t][r]['um0'] for r in RR) + (umpk - st['umpk'])
              + sdm_kas + pesangon + prov_p + PP[t]['bayar'] + capex * f_ + LS[t]['bayar']
              + bunga_ki + bunga_rk + bunga_stok + angs + setor + pph25 + pph29 + divi + max(F(0), -rv))
    kas_langsung = st['kas'] + masuk - keluar
    # neraca (K-102)
    fa_h = sum(FA[t][a]['h'] for a in A); fa_ak = sum(FA[t][a]['ak'] for a in A); adp = sum(FA[t][a]['adp'] for a in A)
    ki = st['ki'] + cair - angs; rk = st['rk'] + rv
    sl = st['sl'] + lb - divi
    akum_oci = st['oci'] + oci
    modal = st['modal'] + setor_modal
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + pt
    liab = mkl + ki + rk + LS[t]['liab']
    ek = modal + sl + akum_oci
    R[t] = dict(rev=rev, neto_c=neto_c, pend=pend, hpp_b=hpp_b, layan=layan, idle=idle, rusak=rusak, susut=susut, hapus=hapus,
                pen_akhir=pen_akhir, pen_awal=pen_awal, b_nrv=b_nrv, tolak=tolak, insentif=insentif, klaim_rusak=klaim_rusak,
                hpp=hpp, kirim_l1=kirim_l1, komisi_l1=komisi_l1, promosi=promosi, listing=listing, kirim_e=kirim_e,
                saluran=saluran, khusus=khusus, jual_engine=jual_engine, piut=piut, ckpn=ckpn, ckpn0=sum(st['ckpn'].values()),
                piut0=sum(st['piut'].values()), bck=bck, peny_jual=peny_jual, bj=bj, ga=ga, ga_tot=ga_tot,
                peny_umum=peny_umum, imbal=imbal, bu=bu, laba_lepas=laba_lepas, prov_b=prov_b, prov_p=prov_p, prov=prov,
                prov0=st['prov'], lain_in=lain_in, pdpt_bunga=pdpt_bunga, lain=lain, ebit=ebit, peny_tot=peny_tot,
                ebitda=ebit + peny_tot, bunga_ki=bunga_ki, bunga_rk=bunga_rk, bunga_stok=bunga_stok, keu=keu, lsp=lsp,
                kor=kor, pkp=pkp, pph_ytd=pph_ytd, pph=pph, pt=pt, pt0=st['pt'], b_pt=b_pt, lb=lb, ukur=ukur, oci=oci,
                akum_oci=akum_oci, pesangon=pesangon, ppn_k=ppn_k, beli_b=beli_b, pool_tunai=pool_tunai,
                dasar_lain=dasar_lain, capex=capex, ppn_m=ppn_m, setor=setor, ppn_awal=st['ppn'], ppn_akhir=ppn_akhir,
                pph25=pph25, pph29=pph29, pph_awal=st['pph'], pph_akhir=pph_akhir, ub=ub, ul=ul, akr=akr, imb=imb,
                imb0=st['imb'], pers_bruto=pers_bruto, pers=pers, piut_pr=piut_pr, um_pr=um_pr, ump=ump, umpk=umpk,
                pemb=pemb, thr=thr, bon=bon, ug=ug, ubp=ubp, mka=mka, mkl=mkl, mka0=prev['mka'], mkl0=prev['mkl'], op=op,
                hasil=hasil, inv=inv, cair=cair, angs=angs, setor_modal=setor_modal, divi=divi, fin0=fin0, kas_pre=kas_pre,
                kas_min=kas_min, rv=rv, fin=fin, kas0=st['kas'], kas=kas, kas_langsung=kas_langsung, masuk=masuk,
                keluar=keluar, fa_h=fa_h, fa_ak=fa_ak, adp=adp, ki=ki, rk=rk, sl=sl, sl0=st['sl'], modal=modal, aset=aset,
                liab=liab, ek=ek, rou=LS[t]['rou'], liab_sewa=LS[t]['liab'], prepaid=PP[t]['akhir'], ki0=st['ki'],
                rk0=st['rk'], sdm_kas=sdm_kas, f_=f_, TPPN=TPPN, PMASUK=PMASUK)
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, ki=ki, rk=rk, sl=sl,
              ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K}, prov=prov, pt=pt, oci=akum_oci,
              ump=ump, umpk=umpk, modal=modal)
    prev = dict(mka=mka, mkl=mkl)

# ------------------------------------------------------------------ pemeriksaan sendiri
def periksa():
    out = [('pembuka', 'aset - liab - ekuitas pembuka', OPEN['aset'] - OPEN['liab'] - OPEN['ek']),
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
            out.append((t, f'target stok tercapai {p}', v['akhir'] - v['target']))
            assert v['butuh'] > 0, (t, p)
        out.append((t, 'rabat per produk - rabat per prinsipal',
                    sum(INV[t][p]['rabat'] for p in P) - sum(PRN[t][r]['rab'] for r in RR)))
        out.append((t, 'klaim terhitung - komponen',
                    sum(PRN[t][r]['terhitung'] for r in RR) - sum(INV[t][p][k_] for p in P
                        for k_ in ('klaim_rp', 'klaim_rusak', 'insentif', 'komp', 'rabat'))))
        out.append((t, 'jam orang muat dan kirim - jam awak semua trip (K-22)',
                    CAP[t]['jo_s']['muat dan kirim'] - sum(SHIP[t][c]['jam_awak'] for c in C)))
        c_ = CO[t]['_']
        out.append((t, 'pool dasar - (alokasi + menganggur)',
                    sum(c_['pool'].values()) - sum(CO[t][p]['ovh_alok'] for p in P) - c_['idle']))
        out.append((t, 'gerak - alokasi gerak', c_['gerak_tot'] - sum(CO[t][p]['ovh_gerak'] for p in P)))
        out.append((t, 'SDM langsung - upah produk', SD[t]['LANGSUNG']['tot'] - sum(CO[t][p]['upah'] for p in P)))
        out.append((t, 'utang pembiayaan: awal + perubahan - akhir', FIN[t]['awal'] + (FIN[t]['saldo'] - FIN[t]['awal']) - FIN[t]['saldo']))
    return out

if __name__ == '__main__':
    print('pembuka aset', float(OPEN['aset']), 'liab', float(OPEN['liab']), 'ek', float(OPEN['ek']))
    for t in T:
        x = R[t]; cap = CAP[t]
        print('==', t, 'IINF', float(IINF[t]), 'hk', cap['hk'], 'awak', round(float(AWAK[t]), 5))
        for p in P:
            v = INV[t][p]
            print('  ', p, 'jual', round(float(v['jual']), 2), 'retur', round(float(v['uret']), 2), 'target', round(float(v['target']), 1),
                  'beli', round(float(v['beli']), 1), 'akhir', round(float(v['akhir']), 1), 'avg', round(float(v['avg']), 2), 'ev', rnd(v['ev']))
        print(' util', {s: round(float(v), 3) for s, v in cap['util'].items()})
        print(' umax', round(float(cap['umax']), 4), cap['s_max'], 'ruang', round(float(cap['util_ruang']), 4), 'fs', round(float(cap['fs']), 4))
        for c in C:
            s_ = SHIP[t][c]
            print('  ', c, 'unit', round(float(s_['u']), 2), 'trip a/b', round(float(s_['trip_a']), 3), round(float(s_['trip_b']), 3),
                  'kirim', rnd(s_['kirim']), 'saluran', rnd(s_['saluran']), 'neto', rnd(x['neto_c'][c]))
        print(' pend', rnd(x['pend']), 'hpp', rnd(x['hpp']), 'idle', rnd(x['idle']), 'nrv', rnd(x['b_nrv']), 'bj', rnd(x['bj']),
              'bu', rnd(x['bu']), 'ebit', rnd(x['ebit']), 'lb', rnd(x['lb']))
        print(' kas', rnd(x['kas']), 'op', rnd(x['op']), 'rv', rnd(x['rv']), 'rk', rnd(x['rk']), 'ppn', rnd(x['ppn_akhir']),
              'pph', rnd(x['pph_akhir']), 'aset', rnd(x['aset']), 'liab+ek', rnd(x['liab'] + x['ek']))
    bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
    print('periksa: selisih tidak nol =', bad)
