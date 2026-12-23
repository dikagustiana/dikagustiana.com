# Hitung tangan KUNCI PRD-13 (penyusun kunci), langsung dari KEBIJAKAN.md PRD-13 dan masukan/ apa adanya.
# Tidak membaca registry/mesin. Presisi penuh (Fraction); pembulatan hanya saat menulis kunci.
# Lapis umum diadaptasi dari skenario_ops31/hitung.py (dibaca ulang per butir, terutama yang bertanda dagger);
# bagian B-E (engine E1 + lapis khusus PRD-13) ditulis baru.
import csv
from fractions import Fraction as F

OUT = '/home/claude/backtest/PRD-13'
MAS = OUT + '/masukan'

def rd(path): return list(csv.DictReader(open(path, encoding='utf-8')))

PER = rd(MAS + '/periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}

ANG = rd(MAS + '/anggota.csv')
def mem(d): return [r['anggota'] for r in ANG if r['dimensi'] == d]
P, C, RR, S, V, G, K = mem('p'), mem('c'), mem('r'), mem('s'), mem('v'), mem('g'), mem('k')
A, FAS, LSEWA = mem('a'), mem('f'), mem('l')
DEPT = mem('d')[0]
def attr(d, a, key):
    for r in ANG:
        if r['dimensi'] == d and r['anggota'] == a:
            for kv in r['atribut'].split(';'):
                if kv and kv.split('=')[0] == key: return kv.split('=', 1)[1]
    return None
BASIS = {s: attr('s', s, 'L2.E1.BASIS_UPAH') for s in S}
JENIS = {f: attr('f', f, 'L1.12.JENIS') for f in FAS}
assert G == ['SDM tidak langsung', 'staf gudang dan toko', 'penyusutan', 'listrik', 'air dan utilitas', 'pemeliharaan alat',
             'pemeliharaan bangunan', 'keamanan dan kebersihan', 'mutu dan opname', 'asuransi persediaan']

# ------------------------------------------------------------------ pemuat isian (K-04: kosong = nol; berperiode menimpa '*')
ISIAN = {}
for r in rd(MAS + '/isian.csv'):
    ISIAN[(r['id'], r['indeks'], r['periode'])] = r['nilai']
def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())
def raw(id_, t='*', **kw):
    idx = ix(**kw)
    if t != '*' and (id_, idx, t) in ISIAN: return ISIAN[(id_, idx, t)]
    return ISIAN.get((id_, idx, '*'))
def g(id_, t='*', **kw):
    v = raw(id_, t, **kw)
    return F(0) if v is None or v == '' else F(v)
def gs(id_, t='*', **kw): return raw(id_, t, **kw)
def isset(id_, t='*', **kw): return raw(id_, t, **kw) not in (None, '')

SA = {}
for r in rd(MAS + '/saldo_awal.csv'): SA[(r['id'], r['indeks'])] = F(r['nilai'])
def sa(id_, **kw): return SA.get((id_, ix(**kw)), F(0))
TB0 = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}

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
def sdiv(a, b): return F(0) if b == 0 else F(a) / F(b)  # pembagi dijaga

# ------------------------------------------------------------------ kalender, indeks, skenario (K-05, K-07, K-08)
LIBUR = {t: g('L1.1.HARI_LIBUR', t) for t in T}
HK = {t: DAYS[t] - LIBUR[t] for t in T}
IINF, IUPAH = {}, {}
a_, b_ = F(1), F(1)
for t in T:
    a_ *= 1 + g('L1.1.INFLASI', t); b_ *= 1 + g('L1.1.NAIK_UPAH', t); IINF[t] = a_; IUPAH[t] = b_
SKV = {t: g('L1.17.SKEN_VOL', t) for t in T}; SKH = {t: g('L1.17.SKEN_HARGA', t) for t in T}
SKB = {t: g('L1.17.SKEN_BAHAN', t) for t in T}; SKE = {t: g('L1.17.SKEN_ENERGI', t) for t in T}
SKU = {t: g('L1.17.SKEN_UPAH', t) for t in T}

# ------------------------------------------------------------------ B. penjualan (K-10..K-14)
REV = {t: {} for t in T}
for t in T:
    for p in P:
        for c in C:
            minta = g('L3.PRD13.PERMINTAAN_KG', t, p=p, c=c)
            pen = g('L2.E1.PEMENUHAN', t, p=p, c=c)
            v = minta * pen * (1 + SKV[t])
            h = g('L3.PRD13.HARGA_DAFTAR', t, p=p, c=c) * (1 + SKH[t])
            kot = v * h
            dpct = g('L3.PRD13.DISKON_PELANGGAN', t, p=p, c=c)
            pot = kot * dpct
            promo = (kot - pot) * g('L2.E1.PROMO_PCT', t, p=p, c=c)
            rpct = g('L3.PRD13.TINGKAT_RETUR', t, p=p, c=c)
            ret = (kot - pot - promo) * rpct
            REV[t][(p, c)] = dict(minta=minta, pen=pen, v=v, h=h, kot=kot, dpct=dpct, pot=pot, promo=promo, rpct=rpct, ret=ret,
                                  neto=kot - pot - promo - ret, uret=v * rpct)
JUAL = {t: {p: sum(REV[t][(p, c)]['v'] for c in C) for p in P} for t in T}
KIRIMU = {t: {c: sum(REV[t][(p, c)]['v'] for p in P) for c in C} for t in T}
URET = {t: {p: sum(REV[t][(p, c)]['uret'] for c in C) for p in P} for t in T}
NETO_C = {t: {c: sum(REV[t][(p, c)]['neto'] for p in P) for c in C} for t in T}

# ------------------------------------------------------------------ biaya saluran, pengiriman (K-15, K-15a)
SHIP = {t: {} for t in T}
for t in T:
    for c in C:
        u = KIRIMU[t][c]; ps = g('L2.E1.PORSI_SENDIRI', t, c=c)
        titik = sdiv(u, g('L2.E1.UKURAN_DROP', t, c=c))
        trip_a = sdiv(titik * ps, g('L2.E1.DROP_TRIP', t, c=c))
        trip_b = sdiv(u * ps, g('L2.E1.KAP_MUAT', t, c=c))
        trip = max(trip_a, trip_b)
        km = trip * g('L2.E1.KM_TRIP', t, c=c)
        bbm = km * g('L2.E1.LITER_KM', t, c=c) * g('L2.E1.HARGA_BBM', t) * IINF[t] * (1 + SKE[t])
        rawat = km * g('L2.E1.PERAWATAN_KM', t, c=c) * IINF[t]
        tol = trip * g('L2.E1.TOL_TRIP', t, c=c)
        jasa = u * (1 - ps) * g('L2.E1.TARIF_ANGKUT', t, c=c)
        saluran = NETO_C[t][c] * g('L2.E1.KOMISI_SALURAN_PCT', t, c=c)
        khusus = g('L2.E1.BEBAN_JUAL_LAIN', t, c=c)
        SHIP[t][c] = dict(u=u, ps=ps, titik=titik, trip_a=trip_a, trip_b=trip_b, trip=trip, km=km, bbm=bbm, rawat=rawat,
                          tol=tol, jasa=jasa, kirim=bbm + rawat + tol + jasa, saluran=saluran, khusus=khusus)

# ------------------------------------------------------------------ D. susut proses, harga beli, persediaan (K-24..K-28c)
SUSUT_PROSES = {}
for p in P:
    awal, akhir_ka = g('L3.PRD13.KADAR_AIR_AWAL', p=p), g('L3.PRD13.KADAR_AIR_AKHIR', p=p)
    hb = sdiv(1 - awal, 1 - akhir_ka)
    sk = 1 - hb
    rend = (1 - sk) * g('L3.PRD13.RENDEMEN_SORTASI', p=p)
    SUSUT_PROSES[p] = dict(sk=sk, rend=rend, sp=1 - rend)

INV = {t: {} for t in T}
for p in P:
    su, sv, pen0 = sa('L2.E1.STOK_UNIT', p=p), sa('L2.E1.SALDO_DAGANG', p=p), sa('L2.E1.PENYISIHAN_SALDO', p=p)
    for i, t in enumerate(T):
        jual = JUAL[t][p]; jual_n = JUAL[T[nxt_i(i)]][p]
        uret = URET[t][p]; layak = uret * g('L3.PRD13.DAYA_KECAMBAH_RETUR', t, p=p); rusak = uret - layak
        susut = su * g('L3.PRD13.SELISIH_OPNAME_PCT', t, p=p); hapus = su * g('L3.PRD13.HAPUS_KADALUWARSA', t, p=p)
        pengaman = g('L3.PRD13.HARI_PENGAMAN_DASAR', t, p=p) + g('L3.PRD13.HARI_STOK_TAMBAH', t, p=p)
        lead = g('L3.PRD13.LEAD_TIME_PRINSIPAL', t, p=p); siklus = g('L3.PRD13.SIKLUS_PESAN_SKU', t, p=p)
        hari = lead + siklus + pengaman
        target = jual_n * hari / DAYS[t]
        butuh = max(F(0), jual - layak + hapus + susut + target - su)
        sel_terima = g('L3.PRD13.RUSAK_TERIMA_PCT', t, p=p) + g('L3.PRD13.KURANG_TERIMA_PCT', t, p=p)
        sp = SUSUT_PROSES[p]['sp']
        ft = (1 - sel_terima) * (1 - sp)
        beli = butuh / ft
        masuk = beli * ft
        klaim_u = beli * sel_terima
        susut_proses_u = beli - masuk - klaim_u
        akhir = su + masuk - jual + layak - susut - hapus
        # K-26b harga beli
        luas = g('L3.PRD13.LUAS_KONTRAK', t, p=p); yld = g('L3.PRD13.YIELD_RENCANA', t, p=p); lolos = g('L3.PRD13.LUAS_LOLOS', t, p=p)
        target_prod = luas * yld
        porsi_lolos = sdiv(lolos, luas)
        kg_calon = target_prod * porsi_lolos
        pk = min(F(1), sdiv(kg_calon, beli))
        fk = sdiv(1 - g('L3.PRD13.KADAR_AIR_TERIMA', t, p=p), 1 - g('L3.PRD13.KADAR_AIR_STANDAR', t, p=p))
        hk_ = g('L3.PRD13.HARGA_KONTRAK_KG', t, p=p); hh = g('L3.PRD13.HARGA_HARIAN_KG', t, p=p)
        hbb = pk * hk_ + (1 - pk) * hh          # revisi 10: harga per kg basah, harga harian apa adanya
        # tampilan dan cek saja, tidak masuk rupiah
        hsk = pk * hk_ + ((1 - pk) * hh / fk if fk != 0 else F(0))
        cek_ka = min(F(0), SUSUT_PROSES[p]['sk'] - (1 - fk))
        # K-26
        bmasuk = g('L3.PRD13.KEMASAN_KG', t, p=p) + g('L3.PRD13.ANGKUT_PINDAH_KG', t, p=p)
        bproses = g('L3.PRD13.ENERGI_KG', t, p=p) + g('L3.PRD13.PERLAKUAN_KG', t, p=p)
        hp = hbb * (1 + SKB[t]) + bmasuk + bproses
        beli_rp = beli * (hp - bproses)
        proses = beli * bproses
        # K-27
        rabat = F(0)      # persen rabat kosong
        klaim_rp = klaim_u * (hp - bproses)      # revisi 11: tanpa biaya proses per kg
        komp = su * g('L2.E1.PP_UNIT', t, p=p)
        avg = (sv + beli_rp + proses - klaim_rp - rabat - komp) / (su + masuk)
        hpp = (jual - uret) * avg
        b_rusak = rusak * avg; b_susut = susut * avg; b_hapus = hapus * avg
        ev = sv + beli_rp + proses - klaim_rp - rabat - komp - hpp - b_rusak - b_susut - b_hapus
        # K-28a
        dmin = g('L3.PRD13.DAYA_MINIMUM_PCT', t, p=p)
        gagal = max(F(0), sdiv(dmin - g('L3.PRD13.DAYA_KECAMBAH_PCT', t, p=p), dmin))
        berisiko = min(F(1), g('L3.PRD13.PORSI_LEWAT_UMUR', t, p=p) + gagal)
        nrv = g('L3.PRD13.NRV_POTONGAN', t, p=p)
        pen = ev * berisiko * nrv
        INV[t][p] = dict(su=su, sv=sv, jual=jual, jual_n=jual_n, uret=uret, layak=layak, rusak=rusak, susut=susut, hapus=hapus,
                         pengaman=pengaman, lead=lead, siklus=siklus, hari=hari, target=target, butuh=butuh,
                         sel_terima=sel_terima, sp=sp, ft=ft, beli=beli, masuk=masuk, klaim_u=klaim_u,
                         susut_proses_u=susut_proses_u, akhir=akhir, luas=luas, yld=yld, lolos=lolos, target_prod=target_prod,
                         porsi_lolos=porsi_lolos, kg_calon=kg_calon, pk=pk, fk=fk, hk=hk_, hh=hh, hbb=hbb, hsk=hsk, cek_ka=cek_ka, bmasuk=bmasuk,
                         bproses=bproses, hp=hp, beli_rp=beli_rp, proses=proses, rabat=rabat, klaim_rp=klaim_rp, komp=komp,
                         avg=avg, hpp=hpp, b_rusak=b_rusak, b_susut=b_susut, b_hapus=b_hapus, ev=ev, dmin=dmin, gagal=gagal,
                         berisiko=berisiko, nrv=nrv, pen0=pen0, pen=pen)
        su, sv, pen0 = akhir, ev, pen

# K-28c prinsipal: klaim terhitung (memo), piutang nol, uang muka penangkar
PRN = {t: {} for t in T}
um_prev = {r: sa('L2.E1.UM_PRINSIPAL', r=r) for r in RR}
for t in T:
    for r in RR:
        bagi = sum((INV[t][p]['klaim_rp'] + INV[t][p]['komp']) * g('L2.E1.PORSI_PRINSIPAL', t, p=p, r=r) for p in P)
        rab = sum(INV[t][p]['beli_rp'] * g('L2.E1.PORSI_PRINSIPAL', t, p=p, r=r) for p in P) * g('L2.E1.RABAT_BELI_PCT', t, r=r)
        terhitung = bagi + rab
        tolak = terhitung * g('L2.E1.TOLAK_PCT', t, r=r)
        piut = (terhitung - tolak) * g('L2.E1.HARI_TAGIH_KLAIM', t, r=r) / DAYS[t]
        umk = g('L3.PRD13.UANG_MUKA_KONTRAK', t, r=r); bs = g('L3.PRD13.BENIH_SUMBER_KG', t, r=r)
        hbs = g('L3.PRD13.HARGA_BENIH_SUMBER', t, r=r)
        um = umk + bs * hbs
        PRN[t][r] = dict(terhitung=terhitung, tolak=tolak, piut=piut, umk=umk, bs=bs, hbs=hbs, um0=um_prev[r], um=um)
        um_prev[r] = um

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
    JMU = {(p, s): g('L2.E1.JAM_MESIN_UNIT', t, p=p, s=s) for p in P for s in S}
    JOU = {(p, s): g('L2.E1.JAM_ORANG_UNIT', t, p=p, s=s) for p in P for s in S}
    jm_s = {s: sum(ua[(p, s)] * JMU[(p, s)] for p in P) for s in S}
    jo_s = {s: sum(ua[(p, s)] * JOU[(p, s)] for p in P) for s in S}
    jm_p = {p: sum(ua[(p, s)] * JMU[(p, s)] for s in S) for p in P}
    jo_p = {p: sum(ua[(p, s)] * JOU[(p, s)] for s in S) for p in P}
    opr = {s: g('L2.E1.ORANG_PER_LINI', t, s=s) * ln[s] * sh[s] for s in S}
    jo_av = {s: opr[s] * js[s] * hk for s in S}
    r1 = {s: sdiv(jm_s[s], avail[s]) for s in S}; r2 = {s: sdiv(ua_s[s], kapu[s]) for s in S}
    r3 = {s: sdiv(jo_s[s], jo_av[s]) for s in S}
    util = {s: max(r1[s], r2[s], r3[s]) for s in S}
    umax = max(util.values())
    ruang = sum(INV[t][p]['akhir'] * g('L2.E1.RUANG_UNIT', t, p=p) for p in P)
    util_ruang = sdiv(ruang, g('L2.E1.KAP_RUANG', t))
    acuan = max(umax, util_ruang)
    fs = min(F(1), acuan / g('L2.E1.KAP_NORMAL', t))
    CAP[t] = dict(hk=hk, avail=avail, kapu=kapu, ua=ua, ua_s=ua_s, jm_s=jm_s, jo_s=jo_s, jm_p=jm_p, jo_p=jo_p, opr=opr, jo_av=jo_av,
                  r1=r1, r2=r2, r3=r3, util=util, umax=umax, ruang=ruang, util_ruang=util_ruang, acuan=acuan, fs=fs,
                  jm_tot=sum(jm_p.values()), jo_tot=sum(jo_p.values()), kapn=g('L2.E1.KAP_NORMAL', t))

# ------------------------------------------------------------------ I, J. aset tetap, sewa, prepaid (K-60..K-65)
AS = {}
for a in A:
    AS[a] = dict(tuj=gs('L1.11.TUJUAN', a=a) or attr('a', a, 'L1.11.TUJUAN'), umur=int(g('L1.11.UMUR', a=a)),
                 sisa=g('L1.11.NILAI_SISA', a=a), tgl=gs('L1.11.TGL', a=a), h0=sa('L1.11.HARGA', a=a), ak0=sa('L1.11.AKUM', a=a),
                 adp0=sa('L1.11.ADP', a=a), siap=gs('L1.11.BULAN_SIAP', a=a), lepas=gs('L1.11.BULAN_LEPAS', a=a))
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
            start = d0['tgl'] if d0['tgl'] else d0['siap']
            if harga > 0 and start and mi(t) >= mi(start) and mi(t) < mi(start) + d0['umur']:
                d['peny'] = (harga - d0['sisa']) / d0['umur']
                akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=d0['tuj'])
        FA[t][a] = d

SW = LSEWA[0]
SEWA_TUJUAN = gs('L1.12.TUJUAN_SEWA', l=SW) or attr('l', SW, 'L1.12.TUJUAN_SEWA')
SEWA_MULAI = gs('L1.12.MULAI_SEWA', l=SW); SEWA_MASA = int(g('L1.12.MASA_SEWA', l=SW)); SEWA_DISK = g('L1.12.DISKONTO', l=SW)
SEWA_BAYAR0 = g('L1.12.BAYAR_SEWA', SEWA_MULAI, l=SW)   # nilai kini memakai pembayaran bulan mulai
rs = SEWA_DISK / 12
PV = SEWA_BAYAR0 * (1 - (1 + rs) ** (-SEWA_MASA)) / rs * (1 + rs)
LS = {}
liab, rou = sa('L1.12.LIAB_SEWA', l=SW), sa('L1.12.ROU', l=SW)
for t in T:
    d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0))
    if mi(t) >= mi(SEWA_MULAI) and mi(t) < mi(SEWA_MULAI) + SEWA_MASA:
        if t == SEWA_MULAI:
            d['tambah'] = PV
        d['bunga'] = liab * rs
        liab += d['tambah'] + d['bunga']
        d['bayar'] = g('L1.12.BAYAR_SEWA', t, l=SW); liab -= d['bayar']
        rou += d['tambah']
        d['peny'] = PV / SEWA_MASA; rou -= d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
    LS[t] = d

PP = {}
pre0 = sa('L1.12.PREPAID_SALDO'); pre = pre0
masa = g('L1.12.MASA_MANFAAT')
sisa_awal = g('L1.12.SISA_MASA_AWAL')
cic0 = pre0 / (sisa_awal if sisa_awal else masa)
sisa0 = pre0
bayars = {t: g('L1.12.PREPAID_BAYAR', t) for t in T}
for t in T:
    a0 = min(cic0, sisa0); sisa0 -= a0
    amort = a0
    for tb, v in bayars.items():
        if v and mi(t) >= mi(tb) and mi(t) < mi(tb) + masa:
            amort += v / masa
    PP[t] = dict(awal=pre, bayar=bayars[t], amort=amort, amort0=a0, akhir=pre + bayars[t] - amort)
    pre = PP[t]['akhir']

def peny_tuj(t, tuj):
    return sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == tuj) + (LS[t]['peny'] if SEWA_TUJUAN == tuj else 0)

# ------------------------------------------------------------------ H. SDM (K-50..K-58)
HC = {k: g('L1.9.HC_DASAR', k=k) + g('L1.9.HC_KHUSUS', k=k) for k in K}
SD = {t: {} for t in T}
thr_b = {k: sa('L1.9.UTANG_THR', k=k) for k in K}; bon_b = {k: sa('L1.9.UTANG_BONUS', k=k) for k in K}
ug0 = {k: sa('L1.9.UTANG_GAJI', k=k) for k in K}; ub0 = {k: sa('L1.9.UTANG_BPJS', k=k) for k in K}
TJAM = {t: g('L1.9.TARIF_JAM_HARIAN', t) for t in T}
for t in T:
    nmon = int(t[-2:]); D = DAYS[t]
    bthr = int(g('L1.9.BULAN_THR', t)); bbon = int(g('L1.9.BULAN_BONUS', t))
    def batas(id_):
        v = g(id_, t); return v if v else None
    BK, BJ, BKK, BKM, BP_ = batas('L1.9.BATAS_KES'), batas('L1.9.BATAS_JHT'), batas('L1.9.BATAS_JKK'), batas('L1.9.BATAS_JKM'), batas('L1.9.BATAS_JP')
    cap_ = lambda x, b: min(x, b) if b is not None else x
    for k in K:
        dasar = (g('L1.9.GAJI_POKOK', t, k=k) + g('L1.9.TUNJANGAN', t, k=k)) * IUPAH[t] * (1 + SKU[t])
        gaji = HC[k] * dasar * (1 + g('L1.9.LEMBUR_PCT', t, k=k))
        harian = borong = F(0)
        if k == 'LANGSUNG':   # K-52
            harian = sum(CAP[t]['jo_s'][s] for s in S if BASIS[s] == 'JAM') * TJAM[t] * IUPAH[t] * (1 + SKU[t])
            borong = sum(CAP[t]['ua_s'][s] * g('L2.E1.TARIF_BORONG', t, s=s) for s in S if BASIS[s] == 'BORONG') * IUPAH[t] * (1 + SKU[t])
        upah_hb = harian + borong
        thr = HC[k] * dasar * g('L1.9.FAKTOR_THR', t, k=k) / 12
        bon = HC[k] * dasar * g('L1.9.FAKTOR_BONUS', t, k=k) / 12
        kes = HC[k] * cap_(dasar, BK) * g('L1.9.TARIF_KES', t)
        jht = HC[k] * cap_(dasar, BJ) * g('L1.9.TARIF_JHT', t)
        jkk = HC[k] * cap_(dasar, BKK) * g('L1.9.TARIF_JKK', t)
        jkm = HC[k] * cap_(dasar, BKM) * g('L1.9.TARIF_JKM', t)
        jp = HC[k] * cap_(dasar, BP_) * g('L1.9.TARIF_JP', t)
        bpjs = kes + jht + jkk + jkm + jp
        thr_aw = thr_b[k]
        thr_bayar = thr_aw + thr if nmon == bthr else F(0)
        thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]
        bon_bayar = bon_aw + bon if nmon == bbon else F(0)
        bon_b[k] = bon_aw + bon - bon_bayar
        tot = gaji + upah_hb + thr + bon + bpjs
        ug = (gaji + upah_hb) * g('L1.9.HARI_BAYAR_GAJI', t) / D
        ub = bpjs * g('L1.9.HARI_BAYAR_BPJS', t) / D
        SD[t][k] = dict(hc=HC[k], dasar=dasar, gaji=gaji, harian=harian, borong=borong, upah_hb=upah_hb, thr=thr, bon=bon,
                        kes=kes, jht=jht, jkk=jkk, jkm=jkm, jp=jp, bpjs=bpjs, tot=tot, ug=ug, ub=ub, ug0=ug0[k], ub0=ub0[k],
                        thr_aw=thr_aw, thr_bayar=thr_bayar, thr_ak=thr_b[k], bon_ak=bon_b[k], bon_bayar=bon_bayar)
        ug0[k] = ug; ub0[k] = ub

# ------------------------------------------------------------------ E. pool, alokasi, upah layan (K-29..K-34)
POOL_ID = {'listrik': 'L2.E1.POOL_LISTRIK_DASAR', 'air dan utilitas': 'L2.E1.POOL_AIR_DASAR',
           'pemeliharaan alat': 'L2.E1.POOL_PEML_ALAT_DASAR', 'pemeliharaan bangunan': 'L2.E1.POOL_PEML_BANG_DASAR',
           'keamanan dan kebersihan': 'L2.E1.POOL_KEAMANAN_DASAR', 'mutu dan opname': 'L2.E1.POOL_MUTU_DASAR',
           'asuransi persediaan': 'L2.E1.POOL_ASURANSI_STOK_DASAR'}
POOL_TARIF_ID = {'listrik': 'L2.E1.POOL_LISTRIK_TARIF', 'air dan utilitas': 'L2.E1.POOL_AIR_TARIF',
                 'pemeliharaan alat': 'L2.E1.POOL_PEML_ALAT_TARIF'}
POOL_BASIS = dict(zip(G, ['jam orang', 'jam orang', 'jam alat', 'jam alat', 'jam alat', 'jam alat', 'luas', 'luas',
                          'unit terjual', 'luas']))
CO = {t: {} for t in T}
for t in T:
    I = IINF[t]; cap = CAP[t]; bersama = g('L2.E1.PORSI_BERSAMA', t)
    pool = {G[0]: SD[t]['TIDAK_LANGSUNG']['tot'] * bersama, G[1]: SD[t]['STAF_PABRIK']['tot'] * bersama,
            G[2]: peny_tuj(t, 'PABRIK') * bersama}
    for g_, id_ in POOL_ID.items():
        pool[g_] = g(id_, t) * I * ((1 + SKE[t]) if g_ == 'listrik' else 1)
    gerak = {g_: g(id_, t) * cap['jm_tot'] * I * ((1 + SKE[t]) if g_ == 'listrik' else 1) for g_, id_ in POOL_TARIF_ID.items()}
    gerak_tot = sum(gerak.values())
    ovh_gerak = {p: sdiv(gerak_tot * cap['jm_p'][p], cap['jm_tot']) for p in P}
    bas = {'jam orang': cap['jo_p'], 'jam alat': cap['jm_p'], 'luas': {p: g('L2.E1.LUAS_PRODUK', t, p=p) for p in P},
           'unit terjual': JUAL[t]}
    vpct = {g_: g('L2.E1.POOL_VAR_PCT', t, g=g_) for g_ in G}
    var = {g_: pool[g_] * vpct[g_] for g_ in G}
    tet = {g_: pool[g_] - var[g_] for g_ in G}
    serap = {g_: tet[g_] * cap['fs'] for g_ in G}
    nobasis = [g_ for g_ in G if sum(bas[POOL_BASIS[g_]].values()) == 0]
    idle = sum(tet[g_] - serap[g_] for g_ in G) + sum(var[g_] + serap[g_] for g_ in nobasis)
    alok = {p: {g_: (F(0) if g_ in nobasis else (var[g_] + serap[g_]) * bas[POOL_BASIS[g_]][p] / sum(bas[POOL_BASIS[g_]].values()))
                for g_ in G} for p in P}
    Lg = SD[t]['LANGSUNG']
    for p in P:
        upah = Lg['tot'] * bersama * cap['jo_p'][p] / cap['jo_tot']
        ovh_alok = sum(alok[p].values())
        ovh = ovh_alok + ovh_gerak[p]
        CO[t][p] = dict(upah=upah, alok=alok[p], ovh_alok=ovh_alok, ovh_gerak=ovh_gerak[p], ovh=ovh, layan=upah + ovh)
    CO[t]['_'] = dict(pool=pool, gerak=gerak, gerak_tot=gerak_tot, vpct=vpct, var=var, tet=tet, serap=serap, idle=idle, bas=bas,
                      nobasis=nobasis, bersama=bersama)

# ------------------------------------------------------------------ laporan (F..N)
GA_IDS = ['L1.10.SEWA_KANTOR_DASAR', 'L1.10.UTIL_KANTOR_DASAR', 'L1.10.KOMUNIKASI_DASAR', 'L1.10.ATK_DASAR',
          'L1.10.PERJALANAN_DASAR', 'L1.10.PROFESIONAL_DASAR', 'L1.10.IZIN_DASAR', 'L1.10.ASURANSI_DASAR', 'L1.10.TI_DASAR',
          'L1.10.PEML_KANTOR_DASAR', 'L1.10.REPRESENTASI_DASAR', 'L1.10.SUMBANGAN_DASAR', 'L1.10.BANK_DASAR',
          'L1.10.LAIN_UMUM_DASAR']
KI = [f for f in FAS if JENIS[f] == 'BERJANGKA'][0]; RK = [f for f in FAS if JENIS[f] == 'REVOLVER'][0]
TPPN = {t: g('L1.13.TARIF_PPN', t) for t in T}; PMASUK = {t: g('L1.13.PORSI_PPN_MASUKAN', t) for t in T}

O = dict(kas=sa('L1.15.KAS'), piut={c: sa('L1.14.PIUTANG', c=c) for c in C}, ckpn={c: sa('L1.14.CKPN_SALDO', c=c) for c in C},
         akr=sa('L1.12.AKRUAL'), ub=sa('L1.14.UTANG_BAHAN'), ul=sa('L1.14.UTANG_LAIN'), imb=sa('L1.9.LIAB_IMBALAN'),
         ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'), ki=sa('L1.12.PINJAMAN', f=KI), rk=sa('L1.12.PINJAMAN', f=RK),
         modal=sa('L1.13.MODAL'), prov=sa('L1.12.PROVISI'), pt=sa('L1.13.PAJAK_TANGGUHAN_SALDO'), oci=sa('L1.13.AKUM_OCI'),
         ump={c: sa('L1.14.UM_PELANGGAN', c=c) for c in C}, umpk=sa('L1.14.UM_PEMASOK'), sl=sa('L1.13.SALDO_LABA'),
         dagang={p: sa('L2.E1.SALDO_DAGANG', p=p) for p in P}, pen={p: sa('L2.E1.PENYISIHAN_SALDO', p=p) for p in P},
         piut_pr={r: sa('L2.E1.PIUTANG_PRINSIPAL', r=r) for r in RR}, um_pr={r: sa('L2.E1.UM_PRINSIPAL', r=r) for r in RR},
         pemb=sa('L2.E1.SALDO_PEMBIAYAAN'), prepaid=sa('L1.12.PREPAID_SALDO'),
         thr={k: sa('L1.9.UTANG_THR', k=k) for k in K}, bon={k: sa('L1.9.UTANG_BONUS', k=k) for k in K},
         ug={k: sa('L1.9.UTANG_GAJI', k=k) for k in K}, ubp={k: sa('L1.9.UTANG_BPJS', k=k) for k in K})

def bs_open():
    mka = (sum(O['piut'].values()) - sum(O['ckpn'].values()) + sum(O['dagang'].values()) - sum(O['pen'].values())
           + sum(O['piut_pr'].values()) + sum(O['um_pr'].values()) + O['umpk'] + O['prepaid'])
    mkl = (O['ub'] + O['ul'] + sum(O['ump'].values()) + O['akr'] + sum(O['thr'].values()) + sum(O['ug'].values())
           + sum(O['ubp'].values()) + sum(O['bon'].values()) + O['imb'] + O['pph'] + O['ppn'] + O['prov'] + O['pemb'])
    fa = sum(AS[a]['h0'] - AS[a]['ak0'] + AS[a]['adp0'] for a in A)
    aset = O['kas'] + mka + fa + sa('L1.12.ROU', l=SW) + O['pt']
    liab = mkl + O['ki'] + O['rk'] + sa('L1.12.LIAB_SEWA', l=SW)
    return dict(mka=mka, mkl=mkl, aset=aset, liab=liab, fa=fa, ek=O['modal'] + O['sl'] + O['oci'])
OPEN = bs_open()

R = {}
st = dict(kas=O['kas'], piut=dict(O['piut']), ckpn=dict(O['ckpn']), akr=O['akr'], ub=O['ub'], ul=O['ul'], imb=O['imb'],
          ppn=O['ppn'], pph=O['pph'], ki=O['ki'], rk=O['rk'], lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0), prov=O['prov'],
          pt=O['pt'], oci=O['oci'], ump=dict(O['ump']), umpk=O['umpk'], sl=O['sl'], modal=O['modal'])
prev = dict(mka=OPEN['mka'], mkl=OPEN['mkl'])
RUGI_FISKAL = g('L1.13.RUGI_FISKAL_AWAL')

for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]; tp = TPPN[t]; pm = PMASUK[t]
    rev = REV[t]; neto_c = NETO_C[t]
    pend = sum(neto_c.values())                                              # K-16
    # beban pokok (K-37)
    hpp_b = sum(INV[t][p]['hpp'] for p in P); layan = sum(CO[t][p]['layan'] for p in P); idle = CO[t]['_']['idle']
    rusak = sum(INV[t][p]['b_rusak'] for p in P); susut = sum(INV[t][p]['b_susut'] for p in P)
    hapus = sum(INV[t][p]['b_hapus'] for p in P)
    pen_akhir = sum(INV[t][p]['pen'] for p in P); pen_awal = sum(INV[t][p]['pen0'] for p in P)
    b_nrv = pen_akhir - pen_awal
    tolak = sum(PRN[t][r]['tolak'] for r in RR)
    hpp = hpp_b + layan + idle + rusak + susut + hapus + b_nrv + tolak
    # beban penjualan (K-40..K-44)
    kirim_l1 = sum(KIRIMU[t][c] * g('L1.8.KIRIM_UNIT', t, c=c) for c in C)
    komisi_l1 = sum(neto_c[c] * g('L1.8.KOMISI_PCT', t, c=c) for c in C)
    promosi = g('L1.8.PROMOSI_DASAR', t) * I
    listing = sum(g('L1.8.LISTING', t, c=c) for c in C)
    kirim_e = sum(SHIP[t][c]['kirim'] for c in C); saluran = sum(SHIP[t][c]['saluran'] for c in C)
    khusus = sum(SHIP[t][c]['khusus'] for c in C)
    jual_engine = kirim_e + saluran + khusus
    piut = {c: neto_c[c] * (1 + g('L1.13.PORSI_KENA_PPN', t, c=c) * tp) * g('L1.14.DSO', t, c=c) / D for c in C}
    ckpn = {c: piut[c] * g('L1.14.CKPN_PCT', t, c=c) for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = peny_tuj(t, 'JUAL')
    bj = kirim_l1 + komisi_l1 + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + jual_engine
    # beban umum (K-45)
    ga = {k_: g(k_, t, d=DEPT) * I for k_ in GA_IDS}
    ga_tot = sum(ga.values())
    peny_umum = peny_tuj(t, 'UMUM')
    imbal = g('L1.9.IMBALAN_KERJA', t)
    bersama_ent = g('L1.18.BIAYA_BERSAMA', t) * g('L1.18.PORSI_ENTITAS', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + imbal + PP[t]['amort'] + bersama_ent
    # lain-lain, keuangan (K-100)
    laba_lepas = sum(FA[t][a]['laba'] for a in A)
    prov_b = g('L1.12.PROVISI_BEBAN', t); prov_p = g('L1.12.PROVISI_PAKAI', t)
    lain_in = g('L1.15.LAIN_LAIN', t)
    lain = laba_lepas + lain_in - prov_b
    ebit = pend - hpp - bj - bu + lain
    peny_tot = sum(FA[t][a]['peny'] for a in A) + LS[t]['peny']
    bunga_ki = st['ki'] * g('L1.12.BUNGA_PCT', t, f=KI) / 12
    bunga_rk = st['rk'] * g('L1.12.BUNGA_PCT', t, f=RK) / 12
    pdpt_bunga = g('L1.15.PDPT_BUNGA', t)
    keu = bunga_ki + bunga_rk + LS[t]['bunga'] - pdpt_bunga
    lsp = ebit - keu
    # pajak (K-83..K-87)
    kor = g('L1.13.KOREKSI', t)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += kor
    pkp = st['lsp_ytd'] + st['kor_ytd'] - RUGI_FISKAL
    pph_ytd = max(F(0), pkp) * g('L1.13.TARIF_PPH', t)
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    pt = g('L1.13.PAJAK_TANGGUHAN_SALDO', t); b_pt = st['pt'] - pt
    lb = lsp - pph - b_pt
    ukur = g('L1.9.UKUR_ULANG', t); oci = -ukur
    # PPN (K-80..K-82)
    ppn_k = sum(neto_c[c] * g('L1.13.PORSI_KENA_PPN', t, c=c) for c in C) * tp
    beli_b = sum(INV[t][p]['beli_rp'] + INV[t][p]['proses'] for p in P)
    pool_tunai = sum(CO[t]['_']['pool'][g_] for g_ in POOL_ID) + CO[t]['_']['gerak_tot']
    dasar_lain = ga_tot + pool_tunai + kirim_l1 + promosi + listing + jual_engine
    capex = sum(FA[t][a]['capex'] for a in A)
    ppn_m = (beli_b + dasar_lain + capex) * tp * pm
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph25 = g('L1.13.PPH25', t); pph29 = g('L1.13.BAYAR_PPH29', t)
    pph_akhir = st['pph'] + pph - pph25 - pph29
    # modal kerja (K-90..K-96)
    ub = beli_b * (1 + tp * pm) * g('L1.14.DPO_BAHAN', t) / D
    ul = dasar_lain * (1 + tp * pm) * g('L1.14.DPO_LAIN', t) / D
    akr = (ga_tot + pool_tunai) * g('L1.12.HARI_AKRUAL', t) / D
    pesangon = g('L1.9.BAYAR_PESANGON', t)
    imb = st['imb'] + imbal - pesangon + ukur
    prov = st['prov'] + prov_b - prov_p
    pers_bruto = sum(INV[t][p]['ev'] for p in P)
    pers = pers_bruto - pen_akhir
    piut_pr = sum(PRN[t][r]['piut'] for r in RR); um_pr = sum(PRN[t][r]['um'] for r in RR)
    ump = {c: g('L1.14.UM_PELANGGAN', t, c=c) for c in C}; umpk = g('L1.14.UM_PEMASOK', t)
    pemb = F(0)
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    mka = sum(piut.values()) - sum(ckpn.values()) + pers + piut_pr + um_pr + umpk + PP[t]['akhir']
    mkl = ub + ul + sum(ump.values()) + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + prov + pemb
    # arus kas (K-103)
    op = lb + peny_tot + b_pt - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl']) - ukur
    hasil = sum(FA[t][a]['hasil'] for a in A)
    inv = hasil - capex
    cair = g('L1.12.CAIR', t, f=KI); angs = g('L1.12.ANGSURAN', t, f=KI)
    setor_modal = g('L1.13.SETOR_MODAL', t); div = g('L1.13.DIVIDEN', t)
    fin0 = cair - angs - LS[t]['pokok'] + setor_modal - div
    kas_pre = st['kas'] + op + inv + fin0
    kas_min = g('L1.12.KAS_MIN', t); plafon = g('L1.12.PLAFON', t, f=RK)
    if kas_pre < kas_min:
        rv = min(kas_min - kas_pre, plafon - st['rk'])
    else:
        rv = -min(kas_pre - kas_min, st['rk'])
    fin = fin0 + rv
    kas = kas_pre + rv
    # kas metode langsung (pemeriksaan terpisah)
    f_ = 1 + tp * pm
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['upah_hb'] - (SD[t][k]['ug'] - SD[t][k]['ug0']) +
                  SD[t][k]['bpjs'] - (SD[t][k]['ub'] - SD[t][k]['ub0']) + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    klaim_kas = sum(INV[t][p]['klaim_rp'] for p in P)
    masuk = (sum(neto_c[c] * (1 + g('L1.13.PORSI_KENA_PPN', t, c=c) * tp) for c in C) - (sum(piut.values()) - sum(st['piut'].values()))
             + (sum(ump.values()) - sum(st['ump'].values())) + klaim_kas
             + hasil + pdpt_bunga + lain_in + max(F(0), rv) + cair + setor_modal)
    keluar = (beli_b * f_ - (ub - st['ub']) + dasar_lain * f_ - (ul - st['ul']) - (akr - st['akr'])
              + sum(PRN[t][r]['um'] - PRN[t][r]['um0'] for r in RR) + (umpk - st['umpk'])
              + sdm_kas + pesangon + prov_p + PP[t]['bayar'] + capex * f_ + LS[t]['bayar'] + komisi_l1 + bersama_ent
              + bunga_ki + bunga_rk + angs + setor + pph25 + pph29 + div + max(F(0), -rv))
    kas_langsung = st['kas'] + masuk - keluar
    # neraca (K-102)
    fa_h = sum(FA[t][a]['h'] for a in A); fa_ak = sum(FA[t][a]['ak'] for a in A); adp = sum(FA[t][a]['adp'] for a in A)
    ki = st['ki'] + cair - angs; rk = st['rk'] + rv
    sl = st['sl'] + lb - div
    akum_oci = st['oci'] + oci
    modal = st['modal'] + setor_modal
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + pt
    liab = mkl + ki + rk + LS[t]['liab']
    ek = modal + sl + akum_oci
    R[t] = dict(rev=rev, neto_c=neto_c, pend=pend, hpp_b=hpp_b, layan=layan, idle=idle, rusak=rusak, susut=susut, hapus=hapus,
                pen_akhir=pen_akhir, pen_awal=pen_awal, b_nrv=b_nrv, tolak=tolak, hpp=hpp, kirim_l1=kirim_l1, komisi_l1=komisi_l1,
                promosi=promosi, listing=listing, kirim_e=kirim_e, saluran=saluran, khusus=khusus,
                jual_engine=jual_engine, piut=piut, ckpn=ckpn, ckpn0=sum(st['ckpn'].values()),
                piut0=sum(st['piut'].values()), bck=bck, peny_jual=peny_jual, bj=bj, ga=ga, ga_tot=ga_tot,
                peny_umum=peny_umum, imbal=imbal, bersama_ent=bersama_ent, bu=bu, laba_lepas=laba_lepas, prov_b=prov_b,
                prov_p=prov_p, prov=prov, prov0=st['prov'], lain_in=lain_in,
                lain=lain, ebit=ebit, peny_tot=peny_tot, ebitda=ebit + peny_tot, bunga_ki=bunga_ki, bunga_rk=bunga_rk,
                pdpt_bunga=pdpt_bunga, keu=keu, lsp=lsp, kor=kor, pkp=pkp, pph_ytd=pph_ytd, pph=pph, pt=pt, pt0=st['pt'],
                b_pt=b_pt, lb=lb, ukur=ukur, oci=oci, akum_oci=akum_oci, ppn_k=ppn_k, beli_b=beli_b, pool_tunai=pool_tunai,
                dasar_lain=dasar_lain, capex=capex, ppn_m=ppn_m, setor=setor, ppn_awal=st['ppn'], ppn_akhir=ppn_akhir,
                pph25=pph25, pph29=pph29, pph_awal=st['pph'], pph_akhir=pph_akhir, ub=ub, ul=ul, akr=akr, imb=imb,
                imb0=st['imb'], pesangon=pesangon, pers_bruto=pers_bruto, pers=pers, piut_pr=piut_pr, um_pr=um_pr, ump=ump,
                umpk=umpk, pemb=pemb, thr=thr, bon=bon, ug=ug, ubp=ubp, mka=mka, mkl=mkl, mka0=prev['mka'], mkl0=prev['mkl'],
                op=op, hasil=hasil, inv=inv, cair=cair, angs=angs, setor_modal=setor_modal, div=div, fin0=fin0,
                kas_pre=kas_pre, kas_min=kas_min, rv=rv, fin=fin, kas0=st['kas'], kas=kas, kas_langsung=kas_langsung,
                masuk=masuk, keluar=keluar, fa_h=fa_h, fa_ak=fa_ak, adp=adp, ki=ki, rk=rk, sl=sl, sl0=st['sl'], aset=aset,
                liab=liab, ek=ek, modal=modal, rou=LS[t]['rou'], liab_sewa=LS[t]['liab'], prepaid=PP[t]['akhir'],
                ki0=st['ki'], rk0=st['rk'], sdm_kas=sdm_kas, klaim_kas=klaim_kas)
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, ki=ki, rk=rk, sl=sl,
              prov=prov, pt=pt, oci=akum_oci, ump=ump, umpk=umpk, modal=modal)
    prev = dict(mka=mka, mkl=mkl)

# ------------------------------------------------------------------ pemeriksaan sendiri
def periksa():
    out = [('2026-12', 'neraca pembuka: aset - liab - ekuitas', OPEN['aset'] - OPEN['liab'] - OPEN['ek']),
           ('2026-12', 'tb_awal berjumlah nol', sum(TB0.values()))]
    for t in T:
        x = R[t]
        out.append((t, 'aset - liab - ekuitas', x['aset'] - x['liab'] - x['ek']))
        out.append((t, 'kas tidak langsung - kas langsung', x['kas'] - x['kas_langsung']))
        out.append((t, 'kas awal + arus kas bersih - kas akhir', x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']))
        for p in P:
            v = INV[t][p]
            out.append((t, f'mutasi unit {p}', v['su'] + v['masuk'] - v['jual'] + v['layak'] - v['susut'] - v['hapus'] - v['akhir']))
            out.append((t, f'unit dibeli = layak + diklaim + susut proses {p}', v['beli'] - v['masuk'] - v['klaim_u'] - v['susut_proses_u']))
            out.append((t, f'saldo Rp = stok akhir x biaya rata-rata {p}', v['ev'] - v['akhir'] * v['avg']))
            out.append((t, f'mutasi Rp {p}', v['sv'] + v['beli_rp'] + v['proses'] - v['klaim_rp'] - v['hpp'] - v['b_rusak']
                        - v['b_susut'] - v['b_hapus'] - v['ev']))
            if v['butuh'] > 0: out.append((t, f'target stok tercapai {p}', v['akhir'] - v['target']))
        c_ = CO[t]['_']
        out.append((t, 'pool dasar - (alokasi + menganggur)',
                    sum(c_['pool'].values()) - sum(CO[t][p]['ovh_alok'] for p in P) - c_['idle']))
        out.append((t, 'gerak - alokasi gerak', c_['gerak_tot'] - sum(CO[t][p]['ovh_gerak'] for p in P)))
        out.append((t, 'SDM langsung - upah produk', SD[t]['LANGSUNG']['tot'] - sum(CO[t][p]['upah'] for p in P)))
    return out

if __name__ == '__main__':
    for t in T:
        x = R[t]; cap = CAP[t]
        print('==', t, 'IINF', float(IINF[t]), 'hk', cap['hk'])
        for p in P:
            v = INV[t][p]
            print('  ', p[:12], 'jual', round(float(v['jual']), 1), 'retur', round(float(v['uret']), 1), 'target', round(float(v['target']), 1),
                  'butuh', round(float(v['butuh']), 1), 'beli', round(float(v['beli']), 1), 'akhir', round(float(v['akhir']), 1),
                  'pk', round(float(v['pk']), 4), 'hbb', round(float(v['hbb']), 2), 'hp', round(float(v['hp']), 2),
                  'avg', round(float(v['avg']), 2), 'ev', rnd(v['ev']), 'pen', rnd(v['pen']))
        print(' util', {s: round(float(v), 3) for s, v in cap['util'].items()})
        print(' umax', round(float(cap['umax']), 4), 'fs', round(float(cap['fs']), 4),
              'jm', round(float(cap['jm_tot']), 1), 'jo', round(float(cap['jo_tot']), 1))
        for c in C:
            s_ = SHIP[t][c]
            print('  ', c, 'unit', float(s_['u']), 'trip a/b', round(float(s_['trip_a']), 3), round(float(s_['trip_b']), 3),
                  'kirim', rnd(s_['kirim']), 'saluran', rnd(s_['saluran']), 'neto', rnd(x['neto_c'][c]))
        print(' SDM', {k: rnd(SD[t][k]['tot']) for k in K}, 'harian', rnd(SD[t]['LANGSUNG']['harian']), 'borong', rnd(SD[t]['LANGSUNG']['borong']))
        print(' pend', rnd(x['pend']), 'hpp', rnd(x['hpp']), '(barang', rnd(x['hpp_b']), 'layan', rnd(x['layan']), 'idle', rnd(x['idle']),
              'nrv', rnd(x['b_nrv']), ') bj', rnd(x['bj']), 'bu', rnd(x['bu']), 'ebit', rnd(x['ebit']), 'keu', rnd(x['keu']), 'lb', rnd(x['lb']))
        print(' kas', rnd(x['kas']), 'op', rnd(x['op']), 'kas_pre', rnd(x['kas_pre']), 'rv', rnd(x['rv']), 'rk', rnd(x['rk']),
              'ppn', rnd(x['ppn_akhir']), 'pph', rnd(x['pph_akhir']), 'aset', rnd(x['aset']), 'liab+ek', rnd(x['liab'] + x['ek']))
    print('neraca pembuka aset', OPEN['aset'], 'liab', OPEN['liab'], 'ek', OPEN['ek'])
    bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
    print('periksa: selisih tidak nol =', bad)
