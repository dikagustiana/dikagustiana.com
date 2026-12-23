# Hitung tangan KUNCI OPS-29 (penyusun kunci), langsung dari KEBIJAKAN.md OPS-29 dan masukan/ apa adanya.
# Tidak membaca registry/mesin/paket. Presisi penuh (Fraction); pembulatan hanya saat menulis kunci.
# Lapis umum disesuaikan dari skenario_ops31/hitung.py (butir bertanda † dibaca ulang);
# bagian B-E (penjualan, pengiriman, jam awak, kapasitas, pembelian, prinsipal, persediaan, pool) ditulis baru.
import csv
from fractions import Fraction as F

OUT = '/home/claude/backtest/OPS-29'
MAS = OUT + '/masukan'

def rd(path): return list(csv.DictReader(open(path, encoding='utf-8')))

PER = rd(MAS + '/periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ANG = rd(MAS + '/anggota.csv')
def mem(d): return [r['anggota'] for r in ANG if r['dimensi'] == d]
P, C, RR, S, G, K, A = mem('p'), mem('c'), mem('r'), mem('s'), mem('g'), mem('k'), mem('a')
FAS = mem('f'); SEWA = mem('l')[0]; DEPT = mem('d')[0]
ATTR = {(r['dimensi'], r['anggota']): dict(kv.split('=', 1) for kv in r['atribut'].split(';') if kv) for r in ANG}
BASIS = {s: ATTR[('s', s)]['L2.E1.BASIS_UPAH'] for s in S}
JENIS = {f: ATTR[('f', f)]['L1.12.JENIS'] for f in FAS}
KI = [f for f in FAS if JENIS[f] == 'BERJANGKA'][0]; RK = [f for f in FAS if JENIS[f] == 'REVOLVER'][0]
assert G == ['SDM tidak langsung', 'staf gudang dan toko', 'penyusutan', 'listrik', 'air dan utilitas', 'pemeliharaan alat',
             'pemeliharaan bangunan', 'keamanan dan kebersihan', 'mutu dan opname', 'asuransi persediaan']
MK = 'muat dan kirim'; assert MK in S

ISI = {}
for r in rd(MAS + '/isian.csv'):
    ISI[(r['id'], r['indeks'], r['periode'])] = r['nilai']
def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())
def raw(id_, idx='', t='*'):
    if (id_, idx, t) in ISI: return ISI[(id_, idx, t)]
    return ISI.get((id_, idx, '*'))
def v(id_, idx='', t='*'):
    x = raw(id_, idx, t)
    return F(0) if x is None or x == '' else F(x)
def s_(id_, idx='', t='*'):
    x = raw(id_, idx, t); return x if x else None

SA = {}
for r in rd(MAS + '/saldo_awal.csv'): SA[(r['id'], r['indeks'])] = F(r['nilai'])
def sa(id_, idx=''): return SA.get((id_, idx), F(0))
TB0 = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}

# ------------------------------------------------------------------ util
def fmt(x, d=2):
    x = F(x); s = f"{float(x):,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())
def nxt_i(i): return i + 1 if i < len(T) - 1 else i      # K-03
def mi(ym):
    y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
def dv(a, b): return a / b if b != 0 else F(0)            # pembagi dijaga

# ------------------------------------------------------------------ indeks dan skenario (K-07, K-08)
IINF, IUPAH, SK = {}, {}, {}
a_, b_ = F(1), F(1)
for t in T:
    a_ *= 1 + v('L1.1.INFLASI', '', t); b_ *= 1 + v('L1.1.NAIK_UPAH', '', t); IINF[t] = a_; IUPAH[t] = b_
    SK[t] = {k: v('L1.17.SKEN_' + k, '', t) for k in ('VOL', 'HARGA', 'BAHAN', 'ENERGI', 'UPAH')}
HK = {t: DAYS[t] - v('L1.1.HARI_LIBUR', '', t) for t in T}   # K-05

# ------------------------------------------------------------------ penjualan (K-10..K-14)
REV = {t: {} for t in T}
for t in T:
    for p in P:
        for c in C:
            pc = ix(p=p, c=c)
            pesan = v('L3.OPS29.UNIT_PESAN', pc, t)
            pem = v('L3.OPS29.PEMENUHAN_STOK', ix(p=p), t) * (1 - v('L3.OPS29.PORSI_TAHAN_KREDIT', ix(c=c), t))
            vol = pesan * pem * (1 + SK[t]['VOL'])
            h = v('L3.OPS29.HARGA_DAFTAR', pc, t) * (1 + SK[t]['HARGA'])
            kot = vol * h
            pot = kot * v('L3.OPS29.DISKON_PELANGGAN', pc, t)
            promo = (kot - pot) * v('L2.E1.PROMO_PCT', pc, t)
            rpct = sum(v('L3.OPS29.RETUR_ALASAN_%d' % n, pc, t) for n in (1, 2, 3))
            ret = (kot - pot - promo) * rpct
            REV[t][(p, c)] = dict(pesan=pesan, pem=pem, v=vol, h=h, kot=kot, pot=pot, promo=promo, rpct=rpct, ret=ret,
                                  neto=kot - pot - promo - ret, uret=vol * rpct)
JUAL = {t: {p: sum(REV[t][(p, c)]['v'] for c in C) for p in P} for t in T}
KIRIMU = {t: {c: sum(REV[t][(p, c)]['v'] for p in P) for c in C} for t in T}
URET = {t: {p: sum(REV[t][(p, c)]['uret'] for c in C) for p in P} for t in T}
NETO_C = {t: {c: sum(REV[t][(p, c)]['neto'] for p in P) for c in C} for t in T}

# ------------------------------------------------------------------ saluran, pengiriman, jam awak (K-15, K-15a, K-15b)
SHIP = {t: {} for t in T}
AWAK = {}      # jam awak per unit ditangani (K-15b, revisi 10): diisi di bagian kapasitas sesudah unit ditangani (K-21)
for t in T:
    for c in C:
        ic = ix(c=c)
        u = KIRIMU[t][c]; ps = v('L3.OPS29.PORSI_ARMADA_SENDIRI', ic, t)
        ud = v('L2.E1.UKURAN_DROP', ic, t)
        titik = dv(u, ud)
        trip_a = dv(titik * ps, v('L3.OPS29.DROP_RUTE', ic, t))
        trip_b = dv(u * ps, v('L2.E1.KAP_MUAT', ic, t))
        trip = max(trip_a, trip_b)
        km = trip * v('L3.OPS29.KM_RUTE', ic, t)
        bbm = km * v('L3.OPS29.BBM_KM', ic, t) * v('L2.E1.HARGA_BBM', '', t) * IINF[t] * (1 + SK[t]['ENERGI'])
        rawat = km * v('L2.E1.PERAWATAN_KM', ic, t) * IINF[t]
        tol = trip * v('L3.OPS29.TOL_PER_TRIP', ic, t)
        jasa = u * (1 - ps) * v('L2.E1.TARIF_ANGKUT', ic, t)
        saluran = NETO_C[t][c] * v('L2.E1.KOMISI_SALURAN_PCT', ic, t)
        khusus = v('L2.E1.BEBAN_JUAL_LAIN', ic, t)
        kirim = bbm + rawat + tol + jasa
        SHIP[t][c] = dict(u=u, ps=ps, titik=titik, trip_a=trip_a, trip_b=trip_b, trip=trip, km=km, bbm=bbm, rawat=rawat,
                          tol=tol, jasa=jasa, kirim=kirim, saluran=saluran, khusus=khusus, jam=trip * v('L3.OPS29.JAM_TRIP', ic, t),
                          per_unit=(kirim / u if (titik != 0 and ud != 0) else F(0)))

# ------------------------------------------------------------------ pembelian dan persediaan (K-24..K-28b)
RABAT = {r: v('L3.OPS29.CAPAI_TARGET', ix(r=r)) * v('L3.OPS29.TARIF_RABAT_TARGET', ix(r=r)) for r in RR}
INV = {t: {} for t in T}
for p in P:
    ip = ix(p=p)
    su, sv, pen0 = sa('L2.E1.STOK_UNIT', ip), sa('L2.E1.SALDO_DAGANG', ip), sa('L2.E1.PENYISIHAN_SALDO', ip)
    for i, t in enumerate(T):
        jual = JUAL[t][p]; jual_n = JUAL[T[nxt_i(i)]][p]
        uret = URET[t][p]; layak = uret * v('L3.OPS29.LAYAK_JUAL_PCT', ip, t); rusak = uret - layak
        susut = su * v('L3.OPS29.SELISIH_OPNAME_PCT', ip, t); hapus = su * v('L3.OPS29.HAPUS_KADALUWARSA', ip, t)
        pengaman = v('L3.OPS29.HARI_PENGAMAN_DASAR', ip, t) + v('L3.OPS29.HARI_STOK_TAMBAH', ip, t)
        hari = v('L3.OPS29.LEAD_TIME_PRINSIPAL', ip, t) + v('L3.OPS29.SIKLUS_PESAN_SKU', ip, t) + pengaman
        target = jual_n * hari / DAYS[t]
        butuh = max(F(0), jual - layak + hapus + susut + target - su)
        sel_terima = v('L3.OPS29.RUSAK_TERIMA_PCT', ip, t) + v('L3.OPS29.KURANG_TERIMA_PCT', ip, t)
        ft = 1 - sel_terima
        beli = butuh / ft
        masuk = beli * ft
        klaim_u = beli * sel_terima
        akhir = su + masuk - jual + layak - susut - hapus
        hf_neto = v('L3.OPS29.HARGA_FAKTUR', ip, t) * (1 - v('L3.OPS29.DISKON_ONFAKTUR', ip, t))
        hp = hf_neto * (1 + SK[t]['BAHAN']) + v('L3.OPS29.ANGKUT_MASUK_UNIT', ip, t)
        beli_rp = beli * hp
        rabat_pct = sum(v('L2.E1.PORSI_PRINSIPAL', ix(p=p, r=r), t) * RABAT[r] for r in RR)
        rabat = beli_rp * rabat_pct
        klaim_rp = klaim_u * hp
        komp = su * v('L2.E1.PP_UNIT', ip, t)
        avg = dv(sv + beli_rp - klaim_rp - rabat - komp, su + masuk)
        hpp = (jual - uret) * avg
        b_rusak = rusak * avg; b_susut = susut * avg; b_hapus = hapus * avg
        ev = sv + beli_rp - klaim_rp - rabat - komp - hpp - b_rusak - b_susut - b_hapus
        pen = ev * v('L3.OPS29.PORSI_UMUR_LAMA', ip, t) * v('L3.OPS29.NRV_POTONGAN', ip, t)
        insentif = jual * v('L3.OPS29.INSENTIF_TARGET_UNIT', ip, t)
        klaim_rusak = b_rusak * v('L3.OPS29.KLAIM_RUSAK_DITERIMA', ip, t)
        INV[t][p] = dict(su=su, sv=sv, jual=jual, jual_n=jual_n, uret=uret, layak=layak, rusak=rusak, susut=susut, hapus=hapus,
                         pengaman=pengaman, hari=hari, target=target, butuh=butuh, sel_terima=sel_terima, ft=ft, beli=beli,
                         masuk=masuk, klaim_u=klaim_u, akhir=akhir, hf_neto=hf_neto, hp=hp, beli_rp=beli_rp,
                         rabat_pct=rabat_pct, rabat=rabat, klaim_rp=klaim_rp, komp=komp, avg=avg, hpp=hpp, b_rusak=b_rusak,
                         b_susut=b_susut, b_hapus=b_hapus, ev=ev, pen0=pen0, pen=pen, insentif=insentif,
                         klaim_rusak=klaim_rusak, biaya=ev * v('L2.E1.PORSI_DIBIAYAI', ip, t),
                         ruang=akhir * v('L2.E1.RUANG_UNIT', ip, t))
        su, sv, pen0 = akhir, ev, pen

# prinsipal (K-28c), pembiayaan (K-28d)
PRN = {t: {} for t in T}
piut_pr = {r: sa('L2.E1.PIUTANG_PRINSIPAL', ix(r=r)) for r in RR}; um_pr = {r: sa('L2.E1.UM_PRINSIPAL', ix(r=r)) for r in RR}
FIN = {}
pemb = sa('L2.E1.SALDO_PEMBIAYAAN')
for i, t in enumerate(T):
    for r in RR:
        pr = lambda p: v('L2.E1.PORSI_PRINSIPAL', ix(p=p, r=r), t)
        bagi = sum((INV[t][p]['klaim_rp'] + INV[t][p]['klaim_rusak'] + INV[t][p]['insentif'] + INV[t][p]['komp']) * pr(p) for p in P)
        beli_r = sum(INV[t][p]['beli_rp'] * pr(p) for p in P)
        rab = beli_r * RABAT[r]
        terhitung = bagi + rab
        tolak = terhitung * v('L2.E1.TOLAK_PCT', ix(r=r), t)
        piut = (terhitung - tolak) * v('L3.OPS29.HARI_TAGIH', ix(r=r), t) / DAYS[t]
        um = v('L2.E1.UM_PRINSIPAL', ix(r=r), t)
        PRN[t][r] = dict(bagi=bagi, beli_r=beli_r, rab=rab, terhitung=terhitung, tolak=tolak, piut0=piut_pr[r], piut=piut,
                         um0=um_pr[r], um=um, terima_kas=terhitung - tolak - (piut - piut_pr[r]))
        piut_pr[r] = piut; um_pr[r] = um
    saldo = sum(INV[t][p]['biaya'] for p in P)
    FIN[t] = dict(awal=pemb, saldo=saldo, bunga=pemb * v('L2.E1.BUNGA_STOK_PCT', '', t) / 12)
    pemb = saldo

# ------------------------------------------------------------------ kapasitas (K-20..K-23, K-31)
def bob(id_, s, t): return v(id_, ix(s=s), t)
def jo_unit(p, s, t): return AWAK[t] if s == MK else v('L2.E1.JAM_ORANG_UNIT', ix(p=p, s=s), t)
CAP = {t: {} for t in T}
for t in T:
    hk = HK[t]
    avail = {s: hk * v('L2.E1.SHIFT', ix(s=s), t) * v('L2.E1.JAM_SHIFT', ix(s=s), t) * v('L2.E1.LINI', ix(s=s), t)
             * (1 - v('L2.E1.HENTI_PCT', ix(s=s), t)) for s in S}
    kapu = {s: avail[s] * v('L2.E1.KAP_JAM', ix(s=s), t) for s in S}
    ua = {(p, s): INV[t][p]['beli'] * bob('L2.E1.BOBOT_MASUK', s, t) + JUAL[t][p] * bob('L2.E1.BOBOT_KELUAR', s, t)
          + URET[t][p] * bob('L2.E1.BOBOT_RETUR', s, t) for p in P for s in S}
    AWAK[t] = dv(sum(SHIP[t][c]['jam'] for c in C), sum(ua[(p, MK)] for p in P))   # K-15b
    jm = {(p, s): ua[(p, s)] * v('L2.E1.JAM_MESIN_UNIT', ix(p=p, s=s), t) for p in P for s in S}
    jo = {(p, s): ua[(p, s)] * jo_unit(p, s, t) for p in P for s in S}
    ua_s = {s: sum(ua[(p, s)] for p in P) for s in S}
    jm_s = {s: sum(jm[(p, s)] for p in P) for s in S}
    jo_s = {s: sum(jo[(p, s)] for p in P) for s in S}
    jm_p = {p: sum(jm[(p, s)] for s in S) for p in P}
    jo_p = {p: sum(jo[(p, s)] for s in S) for p in P}
    opr = {s: v('L2.E1.ORANG_PER_LINI', ix(s=s), t) * v('L2.E1.LINI', ix(s=s), t) * v('L2.E1.SHIFT', ix(s=s), t) for s in S}
    jo_av = {s: opr[s] * v('L2.E1.JAM_SHIFT', ix(s=s), t) * hk for s in S}
    r1 = {s: dv(jm_s[s], avail[s]) for s in S}; r2 = {s: dv(ua_s[s], kapu[s]) for s in S}; r3 = {s: dv(jo_s[s], jo_av[s]) for s in S}
    util = {s: max(r1[s], r2[s], r3[s]) for s in S}
    umax = max(util.values())
    ruang = sum(INV[t][p]['ruang'] for p in P)
    util_ruang = dv(ruang, v('L2.E1.KAP_RUANG', '', t))
    acuan = max(umax, util_ruang)
    fs = min(F(1), acuan / v('L2.E1.KAP_NORMAL', '', t))
    CAP[t] = dict(hk=hk, avail=avail, kapu=kapu, ua=ua, ua_s=ua_s, jm_s=jm_s, jo_s=jo_s, jm_p=jm_p, jo_p=jo_p, opr=opr, jo_av=jo_av,
                  r1=r1, r2=r2, r3=r3, util=util, umax=umax, ruang=ruang, util_ruang=util_ruang, acuan=acuan, fs=fs,
                  jm_tot=sum(jm_p.values()), jo_tot=sum(jo_p.values()))

# ------------------------------------------------------------------ aset tetap, sewa, prepaid (K-60..K-65)
AS = {}
for a in A:
    ia = ix(a=a)
    AS[a] = dict(tuj=s_('L1.11.TUJUAN', ia), umur=v('L1.11.UMUR', ia), sisa=v('L1.11.NILAI_SISA', ia), tgl=s_('L1.11.TGL', ia),
                 h0=sa('L1.11.HARGA', ia), ak0=sa('L1.11.AKUM', ia), adp0=sa('L1.11.ADP', ia),
                 siap=s_('L1.11.BULAN_SIAP', ia), lepas=s_('L1.11.BULAN_LEPAS', ia))
    assert AS[a]['tuj'] == ATTR[('a', a)]['L1.11.TUJUAN']
    assert AS[a]['h0'] == v('L1.11.HARGA_AWAL', ia) and AS[a]['ak0'] == v('L1.11.AKUM_AWAL', ia)
FA = {t: {} for t in T}
for a in A:
    d0 = AS[a]; harga, akum, adp = d0['h0'], d0['ak0'], d0['adp0']
    for t in T:
        ia = ix(a=a)
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=v('L1.11.CAPEX', ia, t), peny=F(0),
                 lepas_h=F(0), lepas_ak=F(0), hasil=v('L1.11.HASIL_JUAL', ia, t), laba=F(0), pindah=F(0))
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
il = ix(l=SEWA)
SEWA_TUJUAN = s_('L1.12.TUJUAN_SEWA', il); SEWA_MULAI = s_('L1.12.MULAI_SEWA', il)
SEWA_MASA = v('L1.12.MASA_SEWA', il); SEWA_DISK = v('L1.12.DISKONTO', il)
rs = SEWA_DISK / 12
PMT0 = v('L1.12.BAYAR_SEWA', il, SEWA_MULAI)
PV = PMT0 * (1 - (1 + rs) ** (-int(SEWA_MASA))) / rs * (1 + rs)
LS = {}
liab, rou = sa('L1.12.LIAB_SEWA', il), sa('L1.12.ROU', il)
for t in T:
    d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=liab * rs, bayar=F(0), peny=F(0))
    liab += d['bunga']
    if t == SEWA_MULAI:
        d['tambah'] = PV; liab += PV; rou += PV
    d['bayar'] = v('L1.12.BAYAR_SEWA', il, t); liab -= d['bayar']
    if mi(t) >= mi(SEWA_MULAI) and mi(t) < mi(SEWA_MULAI) + SEWA_MASA:
        d['peny'] = PV / SEWA_MASA; rou -= d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
    LS[t] = d
PP = {}
pre = sa('L1.12.PREPAID_SALDO'); sisa_awal = pre
for i, t in enumerate(T):
    masa = v('L1.12.MASA_MANFAAT', '', t); sisa_masa = v('L1.12.SISA_MASA_AWAL', '', t)
    a_open = min(sa('L1.12.PREPAID_SALDO') / (sisa_masa if sisa_masa else masa), sisa_awal)
    sisa_awal -= a_open
    amort = a_open
    for tb in T:
        bv = v('L1.12.PREPAID_BAYAR', '', tb) if ('L1.12.PREPAID_BAYAR', '', tb) in ISI else F(0)
        if bv and mi(t) >= mi(tb) and mi(t) < mi(tb) + masa:
            amort += bv / masa
    bayar = v('L1.12.PREPAID_BAYAR', '', t) if ('L1.12.PREPAID_BAYAR', '', t) in ISI else F(0)
    PP[t] = dict(awal=pre, bayar=bayar, amort=amort, akhir=pre + bayar - amort)
    pre = PP[t]['akhir']
def peny_tuj(t, tuj):
    return sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == tuj) + (LS[t]['peny'] if SEWA_TUJUAN == tuj else 0)

# ------------------------------------------------------------------ SDM (K-50..K-58)
SD = {t: {} for t in T}
thr_b = {k: sa('L1.9.UTANG_THR', ix(k=k)) for k in K}; bon_b = {k: sa('L1.9.UTANG_BONUS', ix(k=k)) for k in K}
def batas(id_, t):
    x = v(id_, '', t); return x if x else None
for t in T:
    nmon = int(t[-2:])
    for k in K:
        ik = ix(k=k)
        hc = v('L1.9.HC_DASAR', ik, t) + v('L1.9.HC_KHUSUS', ik, t)
        dasar = (v('L1.9.GAJI_POKOK', ik, t) + v('L1.9.TUNJANGAN', ik, t)) * IUPAH[t] * (1 + SK[t]['UPAH'])
        gaji = hc * dasar * (1 + v('L1.9.LEMBUR_PCT', ik, t))
        harian = borong = F(0)
        if k == 'LANGSUNG':   # K-52
            harian = (sum(CAP[t]['jo_s'][s] for s in S if BASIS[s] == 'JAM') * v('L1.9.TARIF_JAM_HARIAN', '', t)
                      * IUPAH[t] * (1 + SK[t]['UPAH']))
            borong = (sum(CAP[t]['ua_s'][s] * v('L2.E1.TARIF_BORONG', ix(s=s), t) for s in S if BASIS[s] == 'BORONG')
                      * IUPAH[t] * (1 + SK[t]['UPAH']))
        upah_hb = harian + borong
        thr = hc * dasar * v('L1.9.FAKTOR_THR', ik, t) / 12
        bon = hc * dasar * v('L1.9.FAKTOR_BONUS', ik, t) / 12
        prog = {}
        for pg in ('KES', 'JHT', 'JKK', 'JKM', 'JP'):
            bt = batas('L1.9.BATAS_' + pg, t)
            prog[pg] = hc * (min(dasar, bt) if bt is not None else dasar) * v('L1.9.TARIF_' + pg, '', t)
        bpjs = sum(prog.values())
        thr_aw = thr_b[k]
        thr_bayar = thr_aw + thr if nmon == int(v('L1.9.BULAN_THR', '', t)) else F(0)
        thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]
        bon_bayar = bon_aw + bon if nmon == int(v('L1.9.BULAN_BONUS', '', t)) else F(0)
        bon_b[k] = bon_aw + bon - bon_bayar
        tot = gaji + upah_hb + thr + bon + bpjs
        ug = (gaji + upah_hb) * v('L1.9.HARI_BAYAR_GAJI', '', t) / DAYS[t]
        ub = bpjs * v('L1.9.HARI_BAYAR_BPJS', '', t) / DAYS[t]
        SD[t][k] = dict(hc=hc, dasar=dasar, gaji=gaji, harian=harian, borong=borong, upah_hb=upah_hb, thr=thr, bon=bon,
                        kes=prog['KES'], jht=prog['JHT'], jkk=prog['JKK'], jkm=prog['JKM'], jp=prog['JP'], bpjs=bpjs, tot=tot,
                        ug=ug, ub=ub, thr_aw=thr_aw, thr_bayar=thr_bayar, thr_ak=thr_b[k], bon_ak=bon_b[k], bon_bayar=bon_bayar)

# ------------------------------------------------------------------ pool, alokasi, upah layan (K-29..K-34)
POOL_DASAR_ID = {'listrik': 'L3.OPS29.LISTRIK_RANTAI_DINGIN', 'air dan utilitas': 'L2.E1.POOL_AIR_DASAR',
                 'pemeliharaan alat': 'L3.OPS29.PEMELIHARAAN_PENDINGIN', 'pemeliharaan bangunan': 'L2.E1.POOL_PEML_BANG_DASAR',
                 'keamanan dan kebersihan': 'L2.E1.POOL_KEAMANAN_DASAR', 'mutu dan opname': 'L2.E1.POOL_MUTU_DASAR',
                 'asuransi persediaan': 'L2.E1.POOL_ASURANSI_STOK_DASAR'}
POOL_TARIF_ID = {'listrik': 'L2.E1.POOL_LISTRIK_TARIF', 'air dan utilitas': 'L2.E1.POOL_AIR_TARIF',
                 'pemeliharaan alat': 'L2.E1.POOL_PEML_ALAT_TARIF'}
POOL_BASIS = {'SDM tidak langsung': 'jam orang', 'staf gudang dan toko': 'jam orang', 'penyusutan': 'jam alat',
              'listrik': 'jam alat', 'air dan utilitas': 'jam alat', 'pemeliharaan alat': 'jam alat',
              'pemeliharaan bangunan': 'luas', 'keamanan dan kebersihan': 'luas', 'mutu dan opname': 'unit terjual',
              'asuransi persediaan': 'luas'}
CO = {t: {} for t in T}
for t in T:
    I = IINF[t]; cap = CAP[t]; pb = v('L2.E1.PORSI_BERSAMA', '', t); en = 1 + SK[t]['ENERGI']
    pool = {'SDM tidak langsung': SD[t]['TIDAK_LANGSUNG']['tot'] * pb, 'staf gudang dan toko': SD[t]['STAF_PABRIK']['tot'] * pb,
            'penyusutan': peny_tuj(t, 'PABRIK') * pb}
    for g, id_ in POOL_DASAR_ID.items():
        pool[g] = v(id_, '', t) * I * (en if g == 'listrik' else 1)
    gerak = {g: v(id_, '', t) * cap['jm_tot'] * I * (en if g == 'listrik' else 1) for g, id_ in POOL_TARIF_ID.items()}
    gerak_tot = sum(gerak.values())
    ovh_gerak = {p: dv(gerak_tot * cap['jm_p'][p], cap['jm_tot']) for p in P}
    bas = {'jam orang': cap['jo_p'], 'jam alat': cap['jm_p'], 'luas': {p: v('L2.E1.LUAS_PRODUK', ix(p=p), t) for p in P},
           'unit terjual': JUAL[t]}
    var = {g: pool[g] * v('L2.E1.POOL_VAR_PCT', ix(g=g), t) for g in G}
    tet = {g: pool[g] - var[g] for g in G}
    serap = {g: tet[g] * cap['fs'] for g in G}
    nolbasis = {g: sum(bas[POOL_BASIS[g]].values()) == 0 for g in G}
    idle = sum(tet[g] - serap[g] for g in G) + sum(var[g] + serap[g] for g in G if nolbasis[g])
    alok = {p: {g: (F(0) if nolbasis[g] else (var[g] + serap[g]) * bas[POOL_BASIS[g]][p] / sum(bas[POOL_BASIS[g]].values()))
                for g in G} for p in P}
    Lg = SD[t]['LANGSUNG']
    for p in P:
        upah = Lg['tot'] * pb * cap['jo_p'][p] / cap['jo_tot']
        ovh_alok = sum(alok[p].values())
        ovh = ovh_alok + ovh_gerak[p]
        CO[t][p] = dict(upah=upah, alok=alok[p], ovh_alok=ovh_alok, ovh_gerak=ovh_gerak[p], ovh=ovh, layan=upah + ovh)
    CO[t]['_'] = dict(pool=pool, gerak=gerak, gerak_tot=gerak_tot, var=var, tet=tet, serap=serap, idle=idle, bas=bas)

# ------------------------------------------------------------------ laporan
R = {}
def sk(id_, d): return {x: sa(id_, ix(**{d: x})) for x in {'c': C, 'k': K, 'f': FAS}[d]}
O = dict(kas=sa('L1.15.KAS'), piut=sk('L1.14.PIUTANG', 'c'), ckpn=sk('L1.14.CKPN_SALDO', 'c'), akr=sa('L1.12.AKRUAL'),
         ub=sa('L1.14.UTANG_BAHAN'), ul=sa('L1.14.UTANG_LAIN'), imb=sa('L1.9.LIAB_IMBALAN'), ppn=sa('L1.13.SALDO_PPN'),
         pph=sa('L1.13.UTANG_PPH'), pinj=sk('L1.12.PINJAMAN', 'f'), modal=sa('L1.13.MODAL'), ug=sk('L1.9.UTANG_GAJI', 'k'),
         ubp=sk('L1.9.UTANG_BPJS', 'k'), thr=sk('L1.9.UTANG_THR', 'k'), bon=sk('L1.9.UTANG_BONUS', 'k'),
         prov=sa('L1.12.PROVISI'), pt=sa('L1.13.PAJAK_TANGGUHAN_SALDO'), oci=sa('L1.13.AKUM_OCI'),
         ump=sk('L1.14.UM_PELANGGAN', 'c'), umpk=sa('L1.14.UM_PEMASOK'), sl=sa('L1.13.SALDO_LABA'),
         prepaid=sa('L1.12.PREPAID_SALDO'), pemb=sa('L2.E1.SALDO_PEMBIAYAAN'),
         dagang=sum(sa('L2.E1.SALDO_DAGANG', ix(p=p)) for p in P), pen=sum(sa('L2.E1.PENYISIHAN_SALDO', ix(p=p)) for p in P),
         piut_pr=sum(sa('L2.E1.PIUTANG_PRINSIPAL', ix(r=r)) for r in RR), um_pr=sum(sa('L2.E1.UM_PRINSIPAL', ix(r=r)) for r in RR),
         fa=sum(AS[a]['h0'] - AS[a]['ak0'] + AS[a]['adp0'] for a in A), rou=sa('L1.12.ROU', il), lsewa=sa('L1.12.LIAB_SEWA', il))
OPEN = {}
OPEN['mka'] = (sum(O['piut'].values()) - sum(O['ckpn'].values()) + O['dagang'] - O['pen'] + O['piut_pr'] + O['um_pr']
               + O['umpk'] + O['prepaid'])
OPEN['mkl'] = (O['ub'] + O['ul'] + sum(O['ump'].values()) + O['akr'] + sum(O['thr'].values()) + sum(O['ug'].values())
               + sum(O['ubp'].values()) + sum(O['bon'].values()) + O['imb'] + O['pph'] + O['ppn'] + O['prov'] + O['pemb'])
OPEN['aset'] = O['kas'] + OPEN['mka'] + O['fa'] + O['rou'] + O['pt']
OPEN['liab'] = OPEN['mkl'] + sum(O['pinj'].values()) + O['lsewa']
OPEN['ek'] = O['modal'] + O['sl'] + O['oci']
assert OPEN['aset'] == OPEN['liab'] + OPEN['ek'], (OPEN['aset'] - OPEN['liab'] - OPEN['ek'])
assert sum(TB0.values()) == 0

st = dict(kas=O['kas'], piut=dict(O['piut']), ckpn=dict(O['ckpn']), akr=O['akr'], ub=O['ub'], ul=O['ul'], imb=O['imb'],
          ppn=O['ppn'], pph=O['pph'], ki=O['pinj'][KI], rk=O['pinj'][RK], modal=O['modal'], ug=dict(O['ug']), ubp=dict(O['ubp']),
          lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0), prov=O['prov'], pt=O['pt'], oci=O['oci'], ump=dict(O['ump']), umpk=O['umpk'],
          sl=O['sl'])
prev = dict(mka=OPEN['mka'], mkl=OPEN['mkl'])
GA_ID = ['L1.10.SEWA_KANTOR_DASAR', 'L1.10.UTIL_KANTOR_DASAR', 'L1.10.KOMUNIKASI_DASAR', 'L1.10.ATK_DASAR',
         'L1.10.PERJALANAN_DASAR', 'L1.10.PROFESIONAL_DASAR', 'L1.10.IZIN_DASAR', 'L1.10.ASURANSI_DASAR', 'L1.10.TI_DASAR',
         'L1.10.PEML_KANTOR_DASAR', 'L1.10.REPRESENTASI_DASAR', 'L1.10.SUMBANGAN_DASAR', 'L1.10.BANK_DASAR', 'L1.10.LAIN_UMUM_DASAR']
TPPN = v('L1.13.TARIF_PPN'); PMASUK = v('L1.13.PORSI_PPN_MASUKAN')

for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]
    rev = REV[t]; neto_c = NETO_C[t]
    pend = sum(neto_c.values()) + 0 - 0                                       # K-16 (jasa, internal nol)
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
    kirim_l1 = sum(KIRIMU[t][c] * v('L1.8.KIRIM_UNIT', ix(c=c), t) for c in C)
    komisi_l1 = sum(neto_c[c] * v('L1.8.KOMISI_PCT', ix(c=c), t) for c in C)
    promosi = v('L1.8.PROMOSI_DASAR', '', t) * I
    listing = sum(v('L1.8.LISTING', ix(c=c), t) for c in C)
    kirim_e = sum(SHIP[t][c]['kirim'] for c in C); saluran = sum(SHIP[t][c]['saluran'] for c in C)
    khusus = sum(SHIP[t][c]['khusus'] for c in C)
    jual_engine = kirim_e + saluran + khusus
    piut = {c: neto_c[c] * (1 + v('L1.13.PORSI_KENA_PPN', ix(c=c), t) * TPPN) * v('L1.14.DSO', ix(c=c), t) / D for c in C}
    ckpn = {c: piut[c] * v('L1.14.CKPN_PCT', ix(c=c), t) for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = peny_tuj(t, 'JUAL')
    bj = kirim_l1 + komisi_l1 + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + jual_engine
    # beban umum (K-45)
    ga = {id_: v(id_, ix(d=DEPT), t) * I for id_ in GA_ID}
    ga_tot = sum(ga.values())
    peny_umum = peny_tuj(t, 'UMUM')
    imbal = v('L1.9.IMBALAN_KERJA', '', t)
    alok_bersama = v('L1.18.BIAYA_BERSAMA', '', t) * v('L1.18.PORSI_ENTITAS', '', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + imbal + PP[t]['amort'] + alok_bersama
    # lain-lain, keuangan (K-100)
    laba_lepas = sum(FA[t][a]['laba'] for a in A)
    prov_b = v('L1.12.PROVISI_BEBAN', '', t); prov_p = v('L1.12.PROVISI_PAKAI', '', t)
    lain_in = v('L1.15.LAIN_LAIN', '', t); pdpt_bunga = v('L1.15.PDPT_BUNGA', '', t)
    lain = laba_lepas + lain_in - prov_b
    ebit = pend - hpp - bj - bu + lain
    peny_tot = sum(FA[t][a]['peny'] for a in A) + LS[t]['peny']
    bunga_ki = st['ki'] * v('L1.12.BUNGA_PCT', ix(f=KI), t) / 12
    bunga_rk = st['rk'] * v('L1.12.BUNGA_PCT', ix(f=RK), t) / 12
    bunga_stok = FIN[t]['bunga']
    keu = bunga_ki + bunga_rk + LS[t]['bunga'] + bunga_stok - pdpt_bunga
    lsp = ebit - keu
    # pajak (K-83..K-87)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += v('L1.13.KOREKSI', '', t)
    pkp = st['lsp_ytd'] + st['kor_ytd'] - v('L1.13.RUGI_FISKAL_AWAL', '', t)
    pph_ytd = max(F(0), pkp) * v('L1.13.TARIF_PPH', '', t)
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    pt = v('L1.13.PAJAK_TANGGUHAN_SALDO', '', t); b_pt = st['pt'] - pt
    lb = lsp - pph - b_pt
    ukur = v('L1.9.UKUR_ULANG', '', t); oci = -ukur
    # PPN (K-80..K-82)
    ppn_k = sum(neto_c[c] * v('L1.13.PORSI_KENA_PPN', ix(c=c), t) for c in C) * TPPN
    beli_b = sum(INV[t][p]['beli_rp'] for p in P)
    pool_tunai = sum(CO[t]['_']['pool'][g] for g in POOL_DASAR_ID) + CO[t]['_']['gerak_tot']
    dasar_lain = ga_tot + pool_tunai + kirim_l1 + promosi + listing + jual_engine
    capex = sum(FA[t][a]['capex'] for a in A)
    ppn_m = (beli_b + dasar_lain + capex) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph25 = v('L1.13.PPH25', '', t); pph29 = v('L1.13.BAYAR_PPH29', '', t)
    pph_akhir = st['pph'] + pph - pph25 - pph29
    # modal kerja (K-90..K-96)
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
    # arus kas (K-103)
    op = lb + peny_tot + b_pt - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl']) - ukur
    hasil = sum(FA[t][a]['hasil'] for a in A)
    inv = hasil - capex
    cair = v('L1.12.CAIR', ix(f=KI), t); angs = v('L1.12.ANGSURAN', ix(f=KI), t)
    setmod = v('L1.13.SETOR_MODAL', '', t); divd = v('L1.13.DIVIDEN', '', t)
    fin0 = cair - angs - LS[t]['pokok'] + setmod - divd
    kas_pre = st['kas'] + op + inv + fin0
    kmin = v('L1.12.KAS_MIN', '', t); plafon = v('L1.12.PLAFON', ix(f=RK), t)
    if kas_pre < kmin:
        rv = min(kmin - kas_pre, plafon - st['rk'])
    else:
        rv = -min(kas_pre - kmin, st['rk'])
    fin = fin0 + rv
    kas = kas_pre + rv
    # kas metode langsung (pemeriksaan terpisah)
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['upah_hb'] - (SD[t][k]['ug'] - st['ug'][k]) +
                  SD[t][k]['bpjs'] - (SD[t][k]['ub'] - st['ubp'][k]) + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    masuk = (sum(neto_c[c] * (1 + v('L1.13.PORSI_KENA_PPN', ix(c=c), t) * TPPN) for c in C) - (sum(piut.values()) - sum(st['piut'].values()))
             + (sum(ump.values()) - sum(st['ump'].values()))
             + sum(PRN[t][r]['terima_kas'] for r in RR) + (pemb - FIN[t]['awal'])
             + hasil + pdpt_bunga + lain_in + max(F(0), rv) + cair + setmod)
    keluar = (beli_b * f_ - (ub - st['ub']) + dasar_lain * f_ - (ul - st['ul']) - (akr - st['akr'])
              + sum(PRN[t][r]['um'] - PRN[t][r]['um0'] for r in RR) + (umpk - st['umpk'])
              + sdm_kas + pesangon + prov_p + PP[t]['bayar'] + capex * f_ + LS[t]['bayar'] + komisi_l1 + alok_bersama
              + bunga_ki + bunga_rk + bunga_stok + angs + setor + pph25 + pph29 + divd + max(F(0), -rv))
    kas_langsung = st['kas'] + masuk - keluar
    # neraca (K-102)
    fa_h = sum(FA[t][a]['h'] for a in A); fa_ak = sum(FA[t][a]['ak'] for a in A); adp = sum(FA[t][a]['adp'] for a in A)
    ki = st['ki'] + cair - angs; rk = st['rk'] + rv
    sl = st['sl'] + lb - divd
    akum_oci = st['oci'] + oci
    modal = st['modal'] + setmod
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + pt
    liab = mkl + ki + rk + LS[t]['liab']
    ek = modal + sl + akum_oci
    R[t] = dict(rev=rev, neto_c=neto_c, pend=pend, hpp_b=hpp_b, layan=layan, idle=idle, rusak=rusak, susut=susut, hapus=hapus,
                pen_akhir=pen_akhir, pen_awal=pen_awal, b_nrv=b_nrv, tolak=tolak, insentif=insentif, klaim_rusak=klaim_rusak,
                hpp=hpp, kirim_l1=kirim_l1, komisi_l1=komisi_l1, promosi=promosi, listing=listing, kirim_e=kirim_e,
                saluran=saluran, khusus=khusus, jual_engine=jual_engine, piut=piut, ckpn=ckpn, ckpn0=sum(st['ckpn'].values()),
                piut0=sum(st['piut'].values()), bck=bck, peny_jual=peny_jual, bj=bj, ga=ga, ga_tot=ga_tot,
                peny_umum=peny_umum, imbal=imbal, alok_bersama=alok_bersama, bu=bu, laba_lepas=laba_lepas, prov_b=prov_b,
                prov_p=prov_p, prov=prov, prov0=st['prov'], lain_in=lain_in, pdpt_bunga=pdpt_bunga,
                lain=lain, ebit=ebit, peny_tot=peny_tot, ebitda=ebit + peny_tot, bunga_ki=bunga_ki, bunga_rk=bunga_rk,
                bunga_stok=bunga_stok, keu=keu, lsp=lsp, pkp=pkp, pph_ytd=pph_ytd, pph=pph, pt=pt, pt0=st['pt'], b_pt=b_pt,
                lb=lb, ukur=ukur, oci=oci, akum_oci=akum_oci, ppn_k=ppn_k, beli_b=beli_b, pool_tunai=pool_tunai,
                dasar_lain=dasar_lain, capex=capex, ppn_m=ppn_m, setor=setor, ppn_awal=st['ppn'], ppn_akhir=ppn_akhir,
                pph25=pph25, pph29=pph29, pph_awal=st['pph'], pph_akhir=pph_akhir, ub=ub, ul=ul, akr=akr, imb=imb, imb0=st['imb'],
                pesangon=pesangon, pers_bruto=pers_bruto, pers=pers, piut_pr=piut_pr, um_pr=um_pr, ump=ump, umpk=umpk, pemb=pemb,
                thr=thr, bon=bon, ug=ug, ubp=ubp, mka=mka, mkl=mkl, mka0=prev['mka'], mkl0=prev['mkl'], op=op, hasil=hasil,
                inv=inv, cair=cair, angs=angs, setmod=setmod, divd=divd, fin0=fin0, kas_pre=kas_pre, rv=rv, fin=fin,
                kas0=st['kas'], kas=kas, kas_langsung=kas_langsung, masuk=masuk, keluar=keluar, fa_h=fa_h, fa_ak=fa_ak,
                adp=adp, ki=ki, rk=rk, sl=sl, sl0=st['sl'], modal=modal, aset=aset, liab=liab, ek=ek, rou=LS[t]['rou'],
                liab_sewa=LS[t]['liab'], prepaid=PP[t]['akhir'], ki0=st['ki'], rk0=st['rk'], sdm_kas=sdm_kas, kmin=kmin)
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, ki=ki, rk=rk, sl=sl,
              ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K}, prov=prov, pt=pt, oci=akum_oci,
              ump=ump, umpk=umpk, modal=modal)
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
            q = INV[t][p]
            out.append((t, f'mutasi unit {p}', q['su'] + q['masuk'] - q['jual'] + q['layak'] - q['susut'] - q['hapus'] - q['akhir']))
            out.append((t, f'unit dibeli = layak + diklaim {p}', q['beli'] - q['masuk'] - q['klaim_u']))
            out.append((t, f'saldo Rp = stok akhir x biaya rata-rata {p}', q['ev'] - q['akhir'] * q['avg']))
            out.append((t, f'mutasi saldo Rp {p}', q['sv'] + q['beli_rp'] - q['klaim_rp'] - q['rabat'] - q['komp'] - q['hpp']
                        - q['b_rusak'] - q['b_susut'] - q['b_hapus'] - q['ev']))
            out.append((t, f'target stok tercapai {p}', q['akhir'] - q['target']))
            assert q['butuh'] > 0, (t, p)
        out.append((t, 'rabat per produk - rabat per prinsipal',
                    sum(INV[t][p]['rabat'] for p in P) - sum(PRN[t][r]['rab'] for r in RR)))
        out.append((t, 'klaim terhitung - komponen',
                    sum(PRN[t][r]['terhitung'] for r in RR) - sum(INV[t][p][k_] for p in P
                        for k_ in ('klaim_rp', 'klaim_rusak', 'insentif', 'komp', 'rabat'))))
        out.append((t, 'jam orang muat dan kirim - jam awak semua trip (K-22)',
                    CAP[t]['jo_s'][MK] - sum(SHIP[t][c]['jam'] for c in C)))
        c_ = CO[t]['_']
        out.append((t, 'pool dasar - (alokasi + menganggur)',
                    sum(c_['pool'].values()) - sum(CO[t][p]['ovh_alok'] for p in P) - c_['idle']))
        out.append((t, 'gerak - alokasi gerak', c_['gerak_tot'] - sum(CO[t][p]['ovh_gerak'] for p in P)))
        out.append((t, 'SDM langsung - upah produk', SD[t]['LANGSUNG']['tot'] - sum(CO[t][p]['upah'] for p in P)))
        out.append((t, 'kas akhir - kas minimum', x['kas'] - x['kmin']))
    return out

if __name__ == '__main__':
    for t in T:
        x = R[t]; cap = CAP[t]
        print('==', t, 'IINF', float(IINF[t]), 'hk', cap['hk'], 'awak', round(float(AWAK[t]), 6))
        for p in P:
            q = INV[t][p]
            print('  ', p, 'jual', round(float(q['jual']), 2), 'retur', round(float(q['uret']), 2), 'target', round(float(q['target']), 1),
                  'beli', round(float(q['beli']), 1), 'akhir', round(float(q['akhir']), 1), 'hp', float(q['hp']),
                  'avg', round(float(q['avg']), 2), 'ev', rnd(q['ev']))
        print(' util', {s: round(float(u), 4) for s, u in cap['util'].items()})
        print(' umax', round(float(cap['umax']), 4), 'ruang', round(float(cap['util_ruang']), 4), 'fs', round(float(cap['fs']), 4),
              'jm', round(float(cap['jm_tot']), 1), 'jo', round(float(cap['jo_tot']), 1), 'idle', rnd(CO[t]['_']['idle']))
        for c in C:
            s2 = SHIP[t][c]
            print('  ', c, 'unit', round(float(s2['u']), 2), 'trip a/b', round(float(s2['trip_a']), 3), round(float(s2['trip_b']), 3),
                  'kirim', rnd(s2['kirim']), 'saluran', rnd(s2['saluran']), 'neto', rnd(x['neto_c'][c]))
        for r in RR:
            q = PRN[t][r]; print('  ', r, 'terhitung', rnd(q['terhitung']), 'tolak', rnd(q['tolak']), 'piut', rnd(q['piut']))
        print(' SDM', {k: rnd(SD[t][k]['tot']) for k in K}, 'harian', rnd(SD[t]['LANGSUNG']['harian']), 'borong', rnd(SD[t]['LANGSUNG']['borong']))
        print(' pend', rnd(x['pend']), 'hpp', rnd(x['hpp']), '(barang', rnd(x['hpp_b']), 'layan', rnd(x['layan']), 'idle', rnd(x['idle']),
              'nrv', rnd(x['b_nrv']), ') bj', rnd(x['bj']), 'bu', rnd(x['bu']), 'ebit', rnd(x['ebit']), 'keu', rnd(x['keu']), 'lb', rnd(x['lb']))
        print(' kas', rnd(x['kas']), 'op', rnd(x['op']), 'kas_pre', rnd(x['kas_pre']), 'rv', rnd(x['rv']), 'rk', rnd(x['rk']),
              'ppn', rnd(x['ppn_akhir']), 'pph', rnd(x['pph_akhir']), 'aset', rnd(x['aset']), 'liab+ek', rnd(x['liab'] + x['ek']))
    bad = [(t, n, float(z)) for t, n, z in periksa() if z != 0]
    print('periksa: selisih tidak nol =', bad)
