# Revisi 11: K-27, K-111, K-112, K-131/K-133 (dan K-14, K-38, K-117 revisi 10).
# Hitung tangan KUNCI OPS-44, langsung dari KEBIJAKAN.md OPS-44 + masukan/*.csv apa adanya.
# Presisi penuh (Fraction); pembulatan hanya saat menulis. Pola lapis umum: skenario_ops41/hitung.py,
# dibaca ulang butir demi butir; bagian B-E ditulis baru.
import csv
from fractions import Fraction as F
OUT = '/home/claude/backtest/OPS-44'
MAS = OUT + '/masukan'
rd = lambda f: list(csv.DictReader(open(f, encoding='utf-8')))
PER = rd(MAS + '/periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ANG = {}
for r in rd(MAS + '/anggota.csv'): ANG.setdefault((r['lingkup'], r['dimensi']), []).append(r['anggota'])
IS, DIPAKAI = {}, set()
def key(idx): return tuple(sorted(idx.split('|'))) if idx else ()
for r in rd(MAS + '/isian.csv'): IS[(r['id'], key(r['indeks']), r['periode'])] = r['nilai']
def raw(id_, t='*', **ix):
    k = tuple(sorted(f'{a}={b}' for a, b in ix.items()))
    for p in (t, '*'):
        if (id_, k, p) in IS:
            DIPAKAI.add((id_, k, p)); return IS[(id_, k, p)]
    return None
def g(id_, t='*', **ix):                      # K-04: kosong = nol
    v = raw(id_, t, **ix); return F(v) if v not in (None, '') else F(0)
SAW = {(r['id'], key(r['indeks'])): F(r['nilai']) for r in rd(MAS + '/saldo_awal.csv')}
def s0(id_, **ix): return SAW.get((id_, tuple(sorted(f'{a}={b}' for a, b in ix.items()))), F(0))
TB0 = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}

V, JK, M, G6 = ANG['E6', 'v'], ANG['E6', 'c'], ANG['E6', 'm'], ANG['E6', 'g']
RK, IT, S, G7, C = ANG['E7', 'r'], ANG['E7', 'i'], ANG['E7', 's'], ANG['E7', 'g'], ANG['L1', 'c']
K, A, DEPT, FAS, SEWA = ANG['L1', 'k'], ANG['L1', 'a'], ANG['L1', 'd'], ANG['L1', 'f'], ANG['L1', 'l']
UT, HL, SW = RK
SOLAR, BAN, OLI = 'solar', 'ban', 'pelumas'
STD_ID = {SOLAR: 'L3.OPS44.LITER_JAM', BAN: 'L3.OPS44.BAN_JAM', OLI: 'L3.OPS44.OLI_JAM'}
HARGA_ID = {SOLAR: 'L3.OPS44.HARGA_SOLAR', BAN: 'L3.OPS44.HARGA_BAN', OLI: 'L3.OPS44.HARGA_OLI'}
sm = lambda xs: sum(xs, F(0))
def rnd(x):
    x = F(x); return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())
def mi(ym): y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
nxt = lambda i: min(i + 1, len(T) - 1)        # K-03
prv = lambda i: T[i - 1]

# --------------------------------------------------------------- A. indeks (K-07), skenario (K-08, semua kosong)
IINF, IUPAH = {}, {}
a = b = F(1)
for t in T:
    a *= 1 + g('L1.1.INFLASI', t); b *= 1 + g('L1.1.NAIK_UPAH', t); IINF[t], IUPAH[t] = a, b
HK = {t: DAYS[t] - g('L1.1.HARI_LIBUR', t) for t in T}
f_vol = {t: 1 + g('L1.17.SKEN_VOL', t) for t in T}
f_en = {t: 1 + g('L1.17.SKEN_ENERGI', t) for t in T}
f_up = {t: 1 + g('L1.17.SKEN_UPAH', t) for t in T}
sk_bh = {t: g('L1.17.SKEN_BAHAN', t) for t in T}

# K-14, K-38, K-111, K-117 (revisi 10): cabang yang tidak dihitung di sini harus benar-benar kosong di masukan
KOSONG = ('L2.E6.UNIT_LEPAS_KELOLA', 'L2.E6.HASIL_LEPAS_UNIT', 'L2.E6.UNIT_SISA_UMUR', 'L2.E6.UJ_LAYANAN', 'L2.E6.HARI_KASBON', 'L2.E6.RUTE_LAYANAN',
          'L2.E6.TARIF_TANGANI', 'L2.E6.SUBKON_PCT', 'L2.E6.TARIF_VENDOR', 'L2.E6.KOSONG_PCT', 'L2.E6.SERVIS_BULAN_UNIT', 'L2.E6.DOCKING_BAYAR',
          'L2.E6.BEBAN_JUAL_LAIN', 'L2.E7.PORSI_KAPITAL', 'L2.E7.MASA_AMORT_PENGEMBANGAN', 'L2.E7.MARKUP', 'L2.E7.DISKON_NEGO', 'L2.E7.KOEF',
          'L2.E7.TARIF_BORONG', 'L2.E7.TARIF_SEWA', 'L2.E7.OVH_TUNDA', 'L2.E7.PORSI_INTERNAL', 'L2.E7.NILAI_KONTRAK_LANGSUNG', 'L2.E7.HARGA_VO')
assert not [k_ for k_, v_ in IS.items() if k_[0] in KOSONG and v_ not in ('', None) and (not v_.replace('.', '').isdigit() or F(v_) != 0)]

# --------------------------------------------------------------- B.1 armada tanpa rupiah (K-10..K-12, K-21)
FL = {t: {} for t in T}
for v in V:
    u = s0('L2.E6.UNIT_AKHIR', v=v)
    for t in T:
        masuk, keluar = g('L3.OPS44.UNIT_MASUK', t, v=v), g('L3.OPS44.UNIT_KELUAR', t, v=v)
        hs = HK[t] + g('L3.OPS44.HARI_LIBUR_KERJA', t, v=v) - g('L3.OPS44.HARI_BREAKDOWN', t, v=v)
        jh = g('L3.OPS44.JAM_HARI', t, v=v) * g('L3.OPS44.UT_FLEET', t, v=v)
        op = u * g('L3.OPS44.OPERATOR_UNIT', t, v=v)
        plan = {}
        for c in JK:
            pr = g('L3.OPS44.PRODUKTIVITAS', t, v=v, c=c)
            plan[c] = g('L3.OPS44.VOL_BCM', t, v=v, c=c) / pr if pr else F(0)
        jam = {c: plan[c] * f_vol[t] for c in JK}
        jv = sm(jam.values())
        pakai = {m: jv * g(STD_ID[m], t, v=v) * (1 + g('L2.E6.SELISIH_PAKAI', t, m=m)) for m in M}
        FL[t][v] = dict(awal=u, sedia=u, masuk=masuk, keluar=keluar, akhir=u + masuk - keluar, hs=hs, uhs=u * hs, jh=jh,
                        op=op, ohs=op * hs, plan=plan, jam=jam, jv=jv, pakai=pakai, hj=jv / jh)
        u = u + masuk - keluar

# --------------------------------------------------------------- B.2 kontrak tanpa rupiah (K-110, K-113, K-125, K-127)
LIVE = {}
KT = {t: {} for t in T}
for r in RK:
    volvo = {i: s0('L2.E7.VOL_VO_KUM', r=r, i=i) for i in IT}
    ev_kum = s0('L2.E7.EV_KUM', r=r)
    for t in T:
        d = {}
        d['vk'] = {i: g('L3.OPS44.VOL_KONTRAK', t, r=r, i=i) for i in IT}
        d['cu'] = {i: g('L3.OPS44.RAP_BIAYA_E7', t, r=r, i=i) + g('L3.OPS44.RAP_SEWA_ALAT', t, r=r, i=i) for i in IT}
        d['bac0'] = sm(d['vk'][i] * d['cu'][i] for i in IT)
        d['ovh_rap'] = g('L3.OPS44.RAP_OVH_LAP', t, r=r)
        d['vo'] = {i: g('L3.OPS44.VOL_KLAIM', t, r=r, i=i) for i in IT}
        volvo = {i: volvo[i] + d['vo'][i] for i in IT}
        d['volvo'] = volvo
        d['vt'] = {i: d['vk'][i] * g('L3.OPS44.PORSI_VOL_BULAN', t, r=r, i=i) * f_vol[t] + d['vo'][i] for i in IT}
        d['ev'] = sm(d['vt'][i] * d['cu'][i] for i in IT)
        d['ev0'] = ev_kum; ev_kum = ev_kum + d['ev']; d['ev_kum'] = ev_kum
        d['bac'] = sm((d['vk'][i] + volvo[i]) * d['cu'][i] for i in IT)
        d['prog'] = ev_kum / d['bac']
        d['psub'] = {i: g('L3.OPS44.PORSI_SUBKON_ALAT', t, r=r, i=i) for i in IT}
        d['jo'] = sm(d['vt'][i] * g('L2.E7.JAM_ORANG_UNIT', t, i=i) * (1 - d['psub'][i]) for i in IT)
        d['jsd_s'] = {s: sm(d['vt'][i] * g('L2.E7.JAM_SD_UNIT', t, i=i, s=s) for i in IT) for s in S}
        d['jsd'] = sm(d['jsd_s'].values())
        d['luas'] = g('L2.E7.LUAS_LOKASI', t, r=r)
        KT[t][r] = d
SDY = {t: {} for t in T}
for t in T:
    for s in S:
        ada = HK[t] * g('L2.E7.SHIFT', t, s=s) * g('L2.E7.JAM_SHIFT', t, s=s) * g('L2.E7.UNIT_SD', t, s=s)
        butuh = sm(KT[t][r]['jsd_s'][s] for r in RK)
        SDY[t][s] = dict(ada=ada, butuh=butuh, util=butuh / ada if ada else F(0))
UTIL7 = {t: max(SDY[t][s]['util'] for s in S) for t in T}

# --------------------------------------------------------------- D. SDM (K-33a, K-50..K-58)
SD = {t: {} for t in T}
thr_b = {k: s0('L1.9.UTANG_THR', k=k) for k in K}; bon_b = {k: s0('L1.9.UTANG_BONUS', k=k) for k in K}
for t in T:
    nmon = int(t[-2:])
    for k in K:
        hc = g('L1.9.HC_DASAR', t, k=k) + g('L1.9.HC_KHUSUS', t, k=k)
        dasar = (g('L1.9.GAJI_POKOK', t, k=k) + g('L1.9.TUNJANGAN', t, k=k)) * IUPAH[t] * f_up[t]
        gaji = hc * dasar * (1 + g('L1.9.LEMBUR_PCT', t, k=k))
        jam = premi0 = F(0)
        if k == 'LANGSUNG':
            jam = sm(FL[t][v]['jam'][c] * g('L2.E6.JAM_ORANG_LAYANAN', t, v=v, c=c) for v in V for c in JK)
            premi0 = sm(FL[t][v]['jam'][c] * g('L2.E6.PREMI_LAYANAN', t, v=v, c=c) for v in V for c in JK)
        uhb = (jam * g('L1.9.TARIF_JAM_HARIAN', t) + premi0) * IUPAH[t] * f_up[t]
        thr = hc * dasar * g('L1.9.FAKTOR_THR', t, k=k) / 12
        bon = hc * dasar * g('L1.9.FAKTOR_BONUS', t, k=k) / 12
        bp = {}
        for p in ('KES', 'JHT', 'JKK', 'JKM', 'JP'):
            bts = raw('L1.9.BATAS_' + p, t)
            bp[p] = hc * (min(dasar, F(bts)) if bts not in (None, '') else dasar) * g('L1.9.TARIF_' + p, t)
        bpjs = sm(bp.values())
        thr_aw, bon_aw = thr_b[k], bon_b[k]
        thr_bayar = thr_aw + thr if nmon == g('L1.9.BULAN_THR', t) else F(0)
        bon_bayar = bon_aw + bon if nmon == g('L1.9.BULAN_BONUS', t) else F(0)
        thr_b[k] = thr_aw + thr - thr_bayar; bon_b[k] = bon_aw + bon - bon_bayar
        SD[t][k] = dict(hc=hc, dasar=dasar, gaji=gaji, jam=jam, premi0=premi0, uhb=uhb, thr=thr, bon=bon, bp=bp, bpjs=bpjs,
                        tot=gaji + uhb + thr + bon + bpjs, ug=(gaji + uhb) * g('L1.9.HARI_BAYAR_GAJI', t) / DAYS[t],
                        ub=bpjs * g('L1.9.HARI_BAYAR_BPJS', t) / DAYS[t], thr_aw=thr_aw, thr_bayar=thr_bayar, thr_ak=thr_b[k],
                        bon_aw=bon_aw, bon_bayar=bon_bayar, bon_ak=bon_b[k])

# --------------------------------------------------------------- I-J. aset tetap, sewa, prepaid (K-60..K-65)
FA = {t: {} for t in T}
for a_ in A:
    tuj, umur, sisa = raw('L1.11.TUJUAN', a=a_), g('L1.11.UMUR', a=a_), g('L1.11.NILAI_SISA', a=a_)
    tgl, siap, lepas = raw('L1.11.TGL', a=a_), raw('L1.11.BULAN_SIAP', a=a_), raw('L1.11.BULAN_LEPAS', a=a_)
    h, ak, adp = g('L1.11.HARGA_AWAL', a=a_), g('L1.11.AKUM_AWAL', a=a_), s0('L1.11.ADP', a=a_)
    assert h == s0('L1.11.HARGA', a=a_) and ak == s0('L1.11.AKUM', a=a_)
    for t in T:
        d = dict(tuj=tuj, umur=umur, sisa=sisa, h0=h, ak0=ak, adp0=adp, capex=g('L1.11.CAPEX', t, a=a_), peny=F(0), laba=F(0),
                 hasil=g('L1.11.HASIL_JUAL', t, a=a_), pindah=F(0))
        adp += d['capex']
        if siap == t: d['pindah'] = adp; h += adp; adp = F(0)
        if lepas == t:
            d['laba'] = d['hasil'] - (h - ak); h = ak = F(0)
        else:
            st_ = tgl or siap
            if h > 0 and st_ and mi(st_) <= mi(t) < mi(st_) + umur:
                d['peny'] = (h - sisa) / umur; ak += d['peny']
        d.update(h=h, ak=ak, adp=adp); FA[t][a_] = d
LS = {}
l_ = SEWA[0]
assert len(SEWA) == 1
SMUL, SMASA, SR = raw('L1.12.MULAI_SEWA', l=l_), g('L1.12.MASA_SEWA', l=l_), g('L1.12.DISKONTO', l=l_) / 12
STUJ = raw('L1.12.TUJUAN_SEWA', l=l_)
PV = g('L1.12.BAYAR_SEWA', SMUL, l=l_) * (1 - (1 + SR) ** (-int(SMASA))) / SR * (1 + SR)
li, ro = F(0), F(0)
for t in T:
    d = dict(liab0=li, rou0=ro, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0))
    if mi(SMUL) <= mi(t) < mi(SMUL) + SMASA:
        if t == SMUL: d['tambah'] = PV; li += PV; ro += PV
        else: d['bunga'] = li * SR; li += d['bunga']
        d['bayar'] = g('L1.12.BAYAR_SEWA', t, l=l_); li -= d['bayar']
        d['peny'] = PV / SMASA; ro -= d['peny']
    d.update(liab=li, rou=ro, pokok=d['bayar'] - d['bunga']); LS[t] = d
PP = {}
pre0 = s0('L1.12.PREPAID_SALDO'); pre = sisa_p = pre0
MM, SM = g('L1.12.MASA_MANFAAT'), g('L1.12.SISA_MASA_AWAL')
for t in T:
    a1 = min(pre0 / (SM or MM), sisa_p); sisa_p -= a1
    a2 = sm(g('L1.12.PREPAID_BAYAR', tb) / MM for tb in T if mi(tb) <= mi(t) < mi(tb) + MM)
    by = g('L1.12.PREPAID_BAYAR', t)
    PP[t] = dict(awal=pre, bayar=by, a1=a1, a2=a2, amort=a1 + a2, akhir=pre + by - a1 - a2); pre = PP[t]['akhir']
def peny_tuj(t, u): return sm(FA[t][a_]['peny'] for a_ in A if FA[t][a_]['tuj'] == u) + (LS[t]['peny'] if STUJ == u else 0)

# --------------------------------------------------------------- C.1 input, servis, kerusakan, unit baru (K-22..K-28)
PAKAI = {t: {m: sm(FL[t][v]['pakai'][m] for v in V) for m in M} for t in T}
INV = {t: {} for t in T}
for m in M:
    su, sv = s0('L2.E6.STOK_UNIT', m=m), s0('L2.E6.SALDO_BAHAN', m=m)
    for i, t in enumerate(T):
        pe = g('L2.E6.PORSI_ENERGI', t, m=m)
        harga = g(HARGA_ID[m], t) * (1 + sk_bh[t] * (1 - pe) + (f_en[t] - 1) * pe)
        target = PAKAI[T[nxt(i)]][m] * g('L2.E6.DIO_INPUT', t, m=m) / DAYS[t]
        beli = max(F(0), PAKAI[t][m] + target - su)
        rp = beli * harga; avg = (sv + rp) / (su + beli) if su + beli else F(0)
        INV[t][m] = dict(su=su, sv=sv, harga=harga, pakai=PAKAI[t][m], target=target, beli=beli, rp=rp, avg=avg,
                         akhir=su + beli - PAKAI[t][m], ev=sv + rp - PAKAI[t][m] * avg)
        su, sv = INV[t][m]['akhir'], INV[t][m]['ev']
P6, P7 = g('L3.OPS44.PORSI_BERSAMA_E6'), g('L3.OPS44.PORSI_BERSAMA_E7')
BO = {t: {} for t in T}
nb = {v: s0('L2.E6.ASET_UNIT_SALDO', v=v) for v in V}
KEL = {m: raw('L3.OPS44.KELOMPOK_INPUT', m=m) for m in M}
for t in T:
    for v in V:
        fl = FL[t][v]
        bi = {m: fl['pakai'][m] * INV[t][m]['avg'] for m in M}
        sj = g('L3.OPS44.BIAYA_WO', t, v=v) / g('L3.OPS44.JAM_ANTAR_SERVIS', t, v=v)
        rusak = g('L3.OPS44.BIAYA_BREAKDOWN', t, v=v)
        beli_u = fl['masuk'] * g('L2.E6.HARGA_UNIT', t, v=v)
        pu = F(0)
        for tb in T:
            x = FL[tb][v]['masuk'] * g('L2.E6.HARGA_UNIT', tb, v=v); um = g('L2.E6.UMUR_UNIT', tb, v=v)
            if x and mi(tb) <= mi(t) < mi(tb) + um: pu += x / um
        nb0 = nb[v]; nb[v] = nb0 + beli_u - pu
        BO[t][v] = dict(bi=bi, bbm=sm(bi[m] for m in M if KEL[m] == 'BBM'), awat=sm(bi[m] for m in M if KEL[m] == 'PERAWATAN'),
                        sj=sj, servis=fl['jv'] * sj * IINF[t], rusak=rusak, pulih=rusak * g('L3.OPS44.PORSI_KLAIM_RUSAK', t, v=v),
                        beli_u=beli_u, pu=pu, nb0=nb0, nb=nb[v])

# --------------------------------------------------------------- E.1 pool armada (K-29..K-37)
BAS6 = dict(zip(G6, ['ohs', 'ohs', 'uhs', 'uhs', 'uhs', 'uhs', 'uhs', 'uhs', 'ohs']))
CO = {t: {} for t in T}
for t in T:
    I = IINF[t]; tk = lambda k: SD[t][k]['tot']
    jml = {b_: sm(FL[t][v][b_] for v in V) for b_ in ('uhs', 'ohs', 'op', 'hj')}
    pool = dict(zip(G6, [tk('TIDAK_LANGSUNG') * P6, tk('STAF_PABRIK') * P6, peny_tuj(t, 'PABRIK') * P6,
        sm(FL[t][v]['sedia'] * g('L2.E6.PREMI_UNIT_TAHUN', t, v=v) for v in V) / 12 * I,
        g('L2.E6.POOL_IZIN_DASAR', t) * I, g('L2.E6.POOL_BENGKEL_DASAR', t) * I, g('L2.E6.POOL_TELEMATIKA_DASAR', t) * I,
        g('L2.E6.POOL_UTILITAS_DASAR', t) * I * f_en[t], g('L2.E6.POOL_RT_DASAR', t) * I]))
    gerak = {G6[5]: g('L2.E6.POOL_BENGKEL_TARIF', t) * jml['uhs'] * I,
             G6[7]: g('L2.E6.POOL_UTILITAS_TARIF', t) * jml['uhs'] * I * f_en[t]}
    gt = sm(gerak.values())
    var = {p: pool[p] * g('L2.E6.POOL_VAR_PCT', t, g=p) for p in G6}
    tet = {p: pool[p] - var[p] for p in G6}
    util = jml['hj'] / jml['uhs']; fs = min(F(1), util / g('L2.E6.KAP_NORMAL', t))
    idle = sm(tet.values()) * (1 - fs)
    for v in V:
        fl, bo = FL[t][v], BO[t][v]
        alok = {p: (var[p] + tet[p] * fs) * fl[BAS6[p]] / jml[BAS6[p]] for p in G6}
        og = gt * fl['uhs'] / jml['uhs']; ovh = sm(alok.values()) + og
        upah = tk('LANGSUNG') * P6 * fl['op'] / jml['op']
        CO[t][v] = dict(alok=alok, og=og, ovh=ovh, upah=upah,
                        hpp=upah + bo['bbm'] + bo['awat'] + bo['servis'] + bo['rusak'] + bo['pu'] + ovh)
    kls = sm(CO[t][v]['hpp'] for v in V)
    CO[t]['_'] = dict(jml=jml, pool=pool, gerak=gerak, gt=gt, var=var, tet=tet, util=util, fs=fs, idle=idle, kelas=kls,
                      hpp=kls + idle, tunai=sm(pool[p] for p in G6[3:]) + gt + sm(BO[t][v]['servis'] + BO[t][v]['rusak'] for v in V))

# --------------------------------------------------------------- B.2, C.2, D.2, E.2 kontrak
BAS7 = dict(zip(G7, ['jo', 'jo', 'jsd', 'luas', 'jsd', 'jsd', 'jo', 'ev', 'luas', 'ev']))
KO = {}
st7 = {r: dict(vo=s0('L2.E7.VO_SAH_KUM', r=r), bk=s0('L2.E7.BIAYA_KUM', r=r), pk=s0('L2.E7.PDPT_KUM', r=r), um=s0('L2.E7.UM_SALDO', r=r),
               ret=s0('L2.E7.RETENSI_SALDO', r=r), neto=s0('L2.E7.NETO_KONTRAK', r=r), peml=s0('L2.E7.PROVISI_PEML', r=r),
               rugi=s0('L2.E7.RUGI_KONTRAK_SALDO', r=r), nk0=None, tarif=None, vk=None,
               kum={i: s0('L2.E7.KURVA_S_KUM', r=r, i=i) for i in IT}) for r in RK}     # K-111: porsi volume kumulatif pembuka wajib dibaca
for t in T:
    I = IINF[t]; tk = lambda k: SD[t][k]['tot']
    jml = {b_: sm(KT[t][r][b_] for r in RK) for b_ in ('jo', 'jsd', 'luas', 'ev')}
    pool = dict(zip(G7, [tk('TIDAK_LANGSUNG') * P7, tk('STAF_PABRIK') * P7, peny_tuj(t, 'PABRIK') * P7,
        g('L2.E7.POOL_KANTOR_LAP_DASAR', t) * I, g('L2.E7.POOL_UTIL_LAP_DASAR', t) * I, g('L2.E7.POOL_PEML_ALAT_DASAR', t) * I,
        g('L2.E7.POOL_KESELAMATAN_DASAR', t) * I, g('L2.E7.POOL_ASURANSI_CAR_DASAR', t) * I,
        g('L2.E7.POOL_PENGAMANAN_DASAR', t) * I, g('L2.E7.POOL_UJI_MUTU_DASAR', t) * I]))
    gt = g('L2.E7.POOL_UJI_MUTU_TARIF', t) * jml['ev'] * I
    var = {p: pool[p] * g('L2.E7.POOL_VAR_PCT', t, g=p) for p in G7}; tet = {p: pool[p] - var[p] for p in G7}
    fs = min(F(1), UTIL7[t] / g('L2.E7.KAP_NORMAL', t)); idle_pool = sm(tet.values()) * (1 - fs)
    idle_tk = tk('LANGSUNG') * P7 if jml['jo'] == 0 else F(0)      # K-131, K-133: tenaga langsung tanpa jam orang
    idle = idle_pool + idle_tk
    X = dict(jml=jml, pool=pool, gt=gt, var=var, tet=tet, fs=fs, util=UTIL7[t], idle=idle, idle_pool=idle_pool, idle_tk=idle_tk, tunai=sm(pool[p] for p in G7[3:]) + gt, r={})
    for r in RK:
        k_, s_ = KT[t][r], st7[r]; d = {}
        # K-111 tarif efektif
        d['tarif'] = {}
        for i in IT:
            td = g('L3.OPS44.TARIF_DASAR', t, r=r, i=i)
            d['tarif'][i] = td + td * g('L3.OPS44.PORSI_BBM_TARIF', t, i=i) * (g('L3.OPS44.INDEKS_SOLAR', t) - 1)
        # K-111 nilai kontrak awal: Januari penuh; sesudahnya kenaikan tarif hanya atas volume belum dikerjakan di awal bulan
        d['kum0'] = s_['kum']
        if s_['nk0'] is None:
            d['naik'] = {i: F(0) for i in IT}; d['nk0'] = sm(k_['vk'][i] * d['tarif'][i] for i in IT); d['nk_lalu'] = None
        else:
            d['naik'] = {i: s_['vk'][i] * (1 - s_['kum'][i]) * (d['tarif'][i] - s_['tarif'][i])
                         + (k_['vk'][i] - s_['vk'][i]) * d['tarif'][i] for i in IT}
            d['nk_lalu'] = s_['nk0']; d['tarif_lalu'] = s_['tarif']; d['nk0'] = s_['nk0'] + sm(d['naik'].values())
        d['kum'] = {i: s_['kum'][i] + g('L3.OPS44.PORSI_VOL_BULAN', t, r=r, i=i) for i in IT}   # tanpa skenario, tanpa VO
        # K-112
        d['vo'] = sm(k_['vo'][i] * d['tarif'][i] for i in IT) * g('L3.OPS44.VO_SAH', t, r=r)
        d['vo_kum'] = s_['vo'] + d['vo']; d['nk'] = d['nk0'] + d['vo_kum']
        # biaya kontrak (K-124, K-126, K-132, K-133, K-134)
        d['sub'] = sm(k_['vt'][i] * k_['psub'][i] * g('L3.OPS44.TARIF_SEWA_PER_SATUAN', t, r=r, i=i) for i in IT)
        akhir = raw('L3.OPS44.BULAN_SERAH_AKHIR', t, r=r) == t
        d['mob'] = g('L3.OPS44.BIAYA_MOBILISASI', t, r=r) * k_['ev'] / k_['bac'] + (g('L3.OPS44.BIAYA_DEMOB', t, r=r) if akhir else 0)
        d['alok'] = {p: (var[p] + tet[p] * fs) * k_[BAS7[p]] / jml[BAS7[p]] for p in G7}
        d['og'] = gt * k_['ev'] / jml['ev']; d['ovh'] = sm(d['alok'].values()) + d['og']
        d['upah'] = tk('LANGSUNG') * P7 * k_['jo'] / jml['jo'] if jml['jo'] else F(0)
        d['biaya'] = d['upah'] + d['sub'] + d['ovh'] + d['mob']
        # K-142, K-114
        d['arm'] = CO[t]['_']['kelas'] * k_['ev'] / jml['ev']
        d['bk0'] = s_['bk']; d['bk'] = s_['bk'] + d['biaya'] + d['arm']
        d['sisa'] = (k_['bac'] - k_['ev_kum']) * (1 + g('L2.E7.OVERRUN_SISA', t, r=r)); d['sisa_ovh'] = k_['ovh_rap'] * (1 - k_['prog'])
        d['eac'] = d['bk'] + d['sisa'] + d['sisa_ovh']; d['poc'] = min(F(1), d['bk'] / d['eac']) if d['eac'] else F(0)
        # K-115
        d['pk0'] = s_['pk']; d['pk'] = d['nk'] * d['poc']; d['pdpt'] = d['pk'] - s_['pk']
        # K-119
        d['termin'] = d['nk'] * g('L3.OPS44.PORSI_TERMIN', t, r=r); up = g('L2.E7.UM_PCT', t, r=r)
        d['um_in'] = d['nk0'] * up if raw('L3.OPS44.BULAN_TTD', t, r=r) == t else F(0)
        d['um0'] = s_['um']; d['pot'] = min(s_['um'] + d['um_in'], d['termin'] * up); d['um'] = s_['um'] + d['um_in'] - d['pot']
        d['ret0'] = s_['ret']; d['tahan'] = d['termin'] * g('L3.OPS44.PORSI_RETENSI', t, r=r)
        d['cair'] = s_['ret'] + d['tahan'] if akhir else F(0); d['ret'] = s_['ret'] + d['tahan'] - d['cair']
        d['dp'] = d['termin'] - d['pot'] - d['tahan'] + d['cair']; d['dppn'] = d['um_in'] + d['termin'] - d['pot']
        # K-119a..c
        d['neto0'] = s_['neto']; d['neto'] = s_['neto'] + d['pdpt'] - d['termin']
        d['ak'] = max(F(0), d['neto']); d['lk'] = max(F(0), -d['neto'])
        d['b_peml'] = d['pdpt'] * g('L2.E7.GARANSI_PCT', t, r=r); d['peml'] = s_['peml'] + d['b_peml'] - g('L2.E7.BIAYA_PERBAIKAN', t, r=r)
        d['rugi'] = max(F(0), d['eac'] - d['nk']) * (1 - d['poc']); d['b_rugi'] = d['rugi'] - s_['rugi']
        d['milik'] = raw('L2.E7.PEMILIK', t, r=r)
        X['r'][r] = d
        st7[r] = dict(vo=d['vo_kum'], bk=d['bk'], pk=d['pk'], um=d['um'], ret=d['ret'], neto=d['neto'], peml=d['peml'], rugi=d['rugi'],
                      nk0=d['nk0'], tarif=d['tarif'], vk=k_['vk'], kum=d['kum'])
    X['tender'] = {}
    for c in C:                                                              # K-118
        dit = g('L2.E7.NILAI_DITAWAR', t, c=c)
        X['tender'][c] = ((dit + g('L2.E7.NILAI_DILEWATI', t, c=c)) * g('L2.E7.TARIF_TELAAH', t, c=c)
                          + dit * g('L2.E7.WIN_RATE', t, c=c) * g('L2.E7.TARIF_AWAL', t, c=c))
    for nm, f_ in (('neto_c', 'pdpt'), ('dp_c', 'dp'), ('dppn_c', 'dppn')):
        X[nm] = {c: sm(d[f_] for d in X['r'].values() if d['milik'] == c) for c in C}
    X['hpp'] = sm(d['biaya'] + d['b_peml'] + d['b_rugi'] for d in X['r'].values()) + idle
    KO[t] = X
# K-27: piutang klaim = klaim bulan itu (paling banyak penuh) + bagian klaim bulan lalu yang belum cair (paling banyak penuh)
KLAIM = {}
for i, t in enumerate(T):
    kl = sm(BO[t][v]['pulih'] for v in V); hk = g('L2.E6.HARI_KLAIM', t)
    kl0 = sm(BO[prv(i)][v]['pulih'] for v in V) if i else F(0)
    p1 = min(F(1), hk / DAYS[t]); p0 = min(F(1), max(F(0), hk - DAYS[t]) / DAYS[prv(i)]) if i else F(0)
    KLAIM[t] = dict(kl=kl, kl0=kl0, p1=p1, p0=p0, saldo=kl * p1 + kl0 * p0, cek=min(F(0), DAYS[t] + DAYS[prv(i)] - hk) if i else F(0))
jr = lambda t, f_: sm(KO[t]['r'][r][f_] for r in RK)
jv_ = lambda t, f_: sm(BO[t][v][f_] for v in V)

# --------------------------------------------------------------- F-N. lapis umum dan laporan
GA_ID = ['SEWA_KANTOR', 'UTIL_KANTOR', 'KOMUNIKASI', 'ATK', 'PERJALANAN', 'PROFESIONAL', 'IZIN', 'ASURANSI', 'TI', 'PEML_KANTOR',
         'REPRESENTASI', 'SUMBANGAN', 'BANK', 'LAIN_UMUM']
KI, RKO = FAS
assert raw('L1.12.JENIS', f=KI) == 'BERJANGKA' and raw('L1.12.JENIS', f=RKO) == 'REVOLVER'
st = dict(kas=s0('L1.15.KAS'), piut=sm(s0('L1.14.PIUTANG', c=c) for c in C), ckpn=sm(s0('L1.14.CKPN_SALDO', c=c) for c in C),
          pers=sm(s0('L2.E6.SALDO_BAHAN', m=m) for m in M), pklaim=s0('L2.E6.PIUTANG_KLAIM'),
          ak=sm(s0('L2.E7.ASET_KONTRAK', r=r) for r in RK), ret=sm(s0('L2.E7.RETENSI_SALDO', r=r) for r in RK),
          umpk=s0('L1.14.UM_PEMASOK'), prepaid=pre0, ub=s0('L1.14.UTANG_BAHAN'), ul=s0('L1.14.UTANG_LAIN'), akr=s0('L1.12.AKRUAL'),
          thr=sm(s0('L1.9.UTANG_THR', k=k) for k in K), bon=sm(s0('L1.9.UTANG_BONUS', k=k) for k in K),
          ug=sm(s0('L1.9.UTANG_GAJI', k=k) for k in K), ubp=sm(s0('L1.9.UTANG_BPJS', k=k) for k in K), imb=s0('L1.9.LIAB_IMBALAN'),
          pph=s0('L1.13.UTANG_PPH'), ppn=s0('L1.13.SALDO_PPN'), prov=s0('L1.12.PROVISI'),
          lk=sm(s0('L2.E7.LIAB_KONTRAK', r=r) for r in RK), um=sm(s0('L2.E7.UM_SALDO', r=r) for r in RK),
          peml=sm(s0('L2.E7.PROVISI_PEML', r=r) for r in RK), rugi=sm(s0('L2.E7.RUGI_KONTRAK_SALDO', r=r) for r in RK),
          ki=s0('L1.12.PINJAMAN', f=KI), rk=s0('L1.12.PINJAMAN', f=RKO), pt=s0('L1.13.PAJAK_TANGGUHAN_SALDO'),
          modal=s0('L1.13.MODAL'), oci=s0('L1.13.AKUM_OCI'), sl=s0('L1.13.SALDO_LABA'))
def mk(s):   # K-95, K-96 (saldo pajak bertanda tetap di liabilitas)
    A_ = s['piut'] - s['ckpn'] + s['pers'] + s['pklaim'] + s['ak'] + s['ret'] + s['umpk'] + s['prepaid']
    L_ = sm(s[z] for z in ('ub', 'ul', 'akr', 'thr', 'ug', 'ubp', 'bon', 'imb', 'pph', 'ppn', 'prov', 'lk', 'um', 'peml', 'rugi'))
    return A_, L_
mka, mkl = mk(st)
OPEN = dict(st, mka=mka, mkl=mkl, fa=sm(FA[T[0]][a_]['h0'] - FA[T[0]][a_]['ak0'] + FA[T[0]][a_]['adp0'] for a_ in A))
OPEN['aset'] = OPEN['kas'] + mka + OPEN['fa'] + OPEN['pt']; OPEN['liab'] = mkl + OPEN['ki'] + OPEN['rk']
OPEN['ek'] = OPEN['modal'] + OPEN['sl'] + OPEN['oci']
assert OPEN['aset'] == OPEN['liab'] + OPEN['ek'] and sm(TB0.values()) == 0
st.update(mka=mka, mkl=mkl, lsp_ytd=F(0), kor=F(0), pph_ytd=F(0))
TPPN, PM, TPPH = g('L1.13.TARIF_PPN'), g('L1.13.PORSI_PPN_MASUKAN'), g('L1.13.TARIF_PPH')
R = {}
for t in T:
    D, I, x, o = DAYS[t], IINF[t], {}, st
    a6, k7 = CO[t]['_'], KO[t]
    x['o'] = dict(o)
    x['pend'] = sm(k7['neto_c'].values()); x['hpp6'], x['hpp7'] = a6['hpp'], k7['hpp']; x['hpp'] = x['hpp6'] + x['hpp7']
    x['lk_kotor'] = x['pend'] - x['hpp']
    # K-90
    x['piut_c'] = {c: k7['dp_c'][c] * (1 + g('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN) * g('L1.14.DSO', t, c=c) / D for c in C}
    x['ckpn_c'] = {c: x['piut_c'][c] * g('L1.14.CKPN_PCT', t, c=c) for c in C}
    x['piut'], x['ckpn'] = sm(x['piut_c'].values()), sm(x['ckpn_c'].values()); x['bck'] = x['ckpn'] - o['ckpn']
    # K-41..K-44
    x['komisi'] = sm(k7['neto_c'][c] * g('L1.8.KOMISI_PCT', t, c=c) for c in C)
    x['promosi'] = g('L1.8.PROMOSI_DASAR', t) * I; x['listing'] = sm(g('L1.8.LISTING', t, c=c) for c in C)
    x['tender'] = sm(k7['tender'].values()); x['sdm_jual'] = SD[t]['JUAL']['tot']; x['peny_jual'] = peny_tuj(t, 'JUAL')
    x['bj'] = x['komisi'] + x['promosi'] + x['listing'] + x['sdm_jual'] + x['peny_jual'] + x['bck'] + x['tender']
    # K-45
    x['ga'] = {n: sm(g(f'L1.10.{n}_DASAR', t, d=d) for d in DEPT) * I for n in GA_ID}; x['ga_tot'] = sm(x['ga'].values())
    x['sdm_umum'] = SD[t]['UMUM']['tot']; x['peny_umum'] = peny_tuj(t, 'UMUM'); x['imbal'] = g('L1.9.IMBALAN_KERJA', t)
    x['amort'] = PP[t]['amort']; x['bersama'] = g('L1.18.BIAYA_BERSAMA', t) * g('L1.18.PORSI_ENTITAS', t)
    x['bu'] = x['ga_tot'] + x['sdm_umum'] + x['peny_umum'] + x['imbal'] + x['amort'] + x['bersama']
    # K-100
    x['laba_lepas'] = sm(FA[t][a_]['laba'] for a_ in A); x['ll'] = g('L1.15.LAIN_LAIN', t); x['prov_b'] = g('L1.12.PROVISI_BEBAN', t)
    x['pulih'] = jv_(t, 'pulih'); x['lain'] = x['laba_lepas'] + x['ll'] - x['prov_b'] + x['pulih']
    x['ebit'] = x['lk_kotor'] - x['bj'] - x['bu'] + x['lain']
    x['peny_reg'] = sm(FA[t][a_]['peny'] for a_ in A); x['peny_unit'] = jv_(t, 'pu')
    x['peny'] = x['peny_reg'] + LS[t]['peny'] + x['peny_unit']; x['ebitda'] = x['ebit'] + x['peny']
    x['bunga_bank'] = o['ki'] * g('L1.12.BUNGA_PCT', t, f=KI) / 12 + o['rk'] * g('L1.12.BUNGA_PCT', t, f=RKO) / 12
    x['pdpt_bunga'] = g('L1.15.PDPT_BUNGA', t); x['keu'] = x['bunga_bank'] + LS[t]['bunga'] - x['pdpt_bunga']
    x['lsp'] = x['ebit'] - x['keu']
    # K-83..K-87
    x['lsp_ytd'] = o['lsp_ytd'] + x['lsp']; x['kor'] = o['kor'] + g('L1.13.KOREKSI', t)
    x['pph_ytd'] = max(F(0), x['lsp_ytd'] + x['kor'] - g('L1.13.RUGI_FISKAL_AWAL', t)) * TPPH
    x['pph_b'] = x['pph_ytd'] - o['pph_ytd']; x['pt'] = g('L1.13.PAJAK_TANGGUHAN_SALDO', t); x['b_pt'] = o['pt'] - x['pt']
    x['lb'] = x['lsp'] - x['pph_b'] - x['b_pt']
    x['ukur'] = g('L1.9.UKUR_ULANG', t); x['oci_b'] = -x['ukur']; x['oci'] = o['oci'] + x['oci_b']
    x['pph25'], x['pph29'] = g('L1.13.PPH25', t), g('L1.13.BAYAR_PPH29', t); x['pph'] = o['pph'] + x['pph_b'] - x['pph25'] - x['pph29']
    # K-80..K-82, K-66
    x['ppn_k'] = sm(k7['dppn_c'][c] * g('L1.13.PORSI_KENA_PPN', t, c=c) for c in C) * TPPN
    x['beli6'] = sm(INV[t][m]['rp'] for m in M); x['beli7'] = jr(t, 'sub'); x['beli'] = x['beli6'] + x['beli7']
    x['ovt'] = a6['tunai'] + k7['tunai']; x['dbl'] = x['ga_tot'] + x['ovt'] + x['promosi'] + x['listing'] + x['tender']
    x['capex'] = sm(FA[t][a_]['capex'] for a_ in A); x['beli_unit'] = jv_(t, 'beli_u')
    x['ppn_m'] = (x['beli'] + x['dbl'] + x['capex'] + x['beli_unit']) * TPPN * PM
    x['setor'] = max(F(0), o['ppn']); x['ppn'] = o['ppn'] + x['ppn_k'] - x['ppn_m'] - x['setor']
    # K-91..K-96
    ff = 1 + TPPN * PM
    x['ub'] = x['beli'] * ff * g('L1.14.DPO_BAHAN', t) / D; x['ul'] = x['dbl'] * ff * g('L1.14.DPO_LAIN', t) / D
    x['akr'] = (x['ga_tot'] + x['ovt']) * g('L1.12.HARI_AKRUAL', t) / D
    x['pesangon'] = g('L1.9.BAYAR_PESANGON', t); x['imb'] = o['imb'] + x['imbal'] - x['pesangon'] + x['ukur']
    x['prov_p'] = g('L1.12.PROVISI_PAKAI', t); x['prov'] = o['prov'] + x['prov_b'] - x['prov_p']
    x['pers'] = sm(INV[t][m]['ev'] for m in M); x['pklaim'] = KLAIM[t]['saldo']
    x['umpk'] = g('L1.14.UM_PEMASOK', t); x['prepaid'] = PP[t]['akhir']
    for z in ('ak', 'ret', 'lk', 'um', 'peml', 'rugi'): x[z] = jr(t, z)
    for z, zz in (('thr', 'thr_ak'), ('bon', 'bon_ak'), ('ug', 'ug'), ('ubp', 'ub')): x[z] = sm(SD[t][k][zz] for k in K)
    x['mka'], x['mkl'] = mk(x)
    # K-103, K-71
    x['op'] = x['lb'] + x['peny'] + x['b_pt'] - x['laba_lepas'] - (x['mka'] - o['mka']) + (x['mkl'] - o['mkl']) - x['ukur']
    x['hasil'] = sm(FA[t][a_]['hasil'] for a_ in A); x['inv'] = x['hasil'] - x['capex'] - x['beli_unit']
    x['cairk'], x['angs'] = g('L1.12.CAIR', t, f=KI), g('L1.12.ANGSURAN', t, f=KI)
    x['setor_modal'], x['div'] = g('L1.13.SETOR_MODAL', t), g('L1.13.DIVIDEN', t)
    x['fin0'] = x['cairk'] - x['angs'] - LS[t]['pokok'] + x['setor_modal'] - x['div']
    x['kas_pre'] = o['kas'] + x['op'] + x['inv'] + x['fin0']; km = g('L1.12.KAS_MIN', t)
    if x['kas_pre'] < km: x['rv'] = min(km - x['kas_pre'], g('L1.12.PLAFON', t, f=RKO) - o['rk'])
    else: x['rv'] = -min(x['kas_pre'] - km, o['rk'])
    x['fin'] = x['fin0'] + x['rv']; x['akb'] = x['op'] + x['inv'] + x['fin']; x['kas'] = o['kas'] + x['akb']
    # neraca K-102
    x['ki'], x['rk'] = o['ki'] + x['cairk'] - x['angs'], o['rk'] + x['rv']
    x['modal'] = o['modal'] + x['setor_modal']; x['sl'] = o['sl'] + x['lb'] - x['div']
    x['fa_h'], x['fa_ak'], x['adp'] = (sm(FA[t][a_][z] for a_ in A) for z in ('h', 'ak', 'adp')); x['nb'] = jv_(t, 'nb')
    x['rou'], x['ls'] = LS[t]['rou'], LS[t]['liab']
    x['aset'] = x['kas'] + x['mka'] + x['fa_h'] - x['fa_ak'] + x['adp'] + x['rou'] + x['nb'] + x['pt']
    x['liab'] = x['mkl'] + x['ki'] + x['rk'] + x['ls']; x['ek'] = x['modal'] + x['sl'] + x['oci']
    # kas metode langsung (uji terpisah)
    sdm = sm(SD[t][k][z] for k in K for z in ('gaji', 'uhb', 'bpjs', 'thr_bayar', 'bon_bayar')) - (x['ug'] - o['ug']) - (x['ubp'] - o['ubp'])
    masuk = (sm(k7['dp_c'][c] * (1 + g('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN) for c in C) - (x['piut'] - o['piut']) + jr(t, 'um_in')
             + (x['ppn_k'] - TPPN * sm(k7['dp_c'].values()))      # PPN atas uang muka dan retensi yang tidak lewat piutang
             + x['pulih'] - (x['pklaim'] - o['pklaim']) + x['hasil'] + x['pdpt_bunga'] + x['ll'] + x['cairk'] + x['setor_modal'] + x['rv'])
    keluar = (x['beli'] * ff - (x['ub'] - o['ub']) + x['dbl'] * ff - (x['ul'] - o['ul']) - (x['akr'] - o['akr']) + x['umpk'] - o['umpk']
              + sdm + jr(t, 'mob') + x['komisi'] + x['bersama'] + x['pesangon'] + x['prov_p'] + PP[t]['bayar']
              + (x['capex'] + x['beli_unit']) * ff + LS[t]['bayar'] + x['bunga_bank'] + x['angs'] + x['setor'] + x['pph25'] + x['pph29'] + x['div'])
    x['kas_langsung'] = o['kas'] + masuk - keluar
    R[t] = x
    st = {z: x[z] for z in st}

def periksa():
    o = []
    for i, t in enumerate(T):
        x, c6, k7 = R[t], CO[t]['_'], KO[t]
        o.append((t, 'aset - liabilitas - ekuitas', x['aset'] - x['liab'] - x['ek']))
        o.append((t, 'kas tidak langsung - kas langsung', x['kas'] - x['kas_langsung']))
        o.append((t, 'kas awal + arus bersih - kas akhir', x['o']['kas'] + x['op'] + x['inv'] + x['fin'] - x['kas']))
        o.append((t, 'pool armada - alokasi - menganggur', sm(c6['pool'].values()) + c6['gt'] - sm(CO[t][v]['ovh'] for v in V) - c6['idle']))
        o.append((t, 'pool kontrak - alokasi - menganggur', sm(k7['pool'].values()) + k7['gt'] - jr(t, 'ovh') - k7['idle_pool']))
        o.append((t, 'SDM LANGSUNG - upah armada - upah kontrak', SD[t]['LANGSUNG']['tot'] - sm(CO[t][v]['upah'] for v in V) - jr(t, 'upah') - k7['idle_tk']))
        o.append((t, 'biaya armada dibagikan', c6['kelas'] - jr(t, 'arm')))
        o.append((t, 'pendapatan kelas pemilik - kontrak', x['pend'] - jr(t, 'pdpt')))
        for m in M:
            n = INV[t][m]
            o.append((t, f'nilai pakai {m}', n['pakai'] * n['avg'] - sm(BO[t][v]['bi'][m] for v in V)))
            o.append((t, f'saldo = stok x rata-rata {m}', n['ev'] - n['akhir'] * n['avg']))
            o.append((t, f'target stok tercapai {m}', n['akhir'] - n['target']))
        for r in RK:
            d = k7['r'][r]; prev = KO[T[i - 1]]['r'][r] if i else None
            # K-111 dihitung lagi dengan jalan lain: volume tiap bulan pada tarif saat dikerjakan + sisa volume pada tarif bulan itu
            alt = F(0)
            for it in IT:
                kum, vkk = s0('L2.E7.KURVA_S_KUM', r=r, i=it), KT[t][r]['vk'][it]
                alt += kum * vkk * KO[T[0]]['r'][r]['tarif'][it]; sisa = 1 - kum
                for tt in T[:i]:
                    p = g('L3.OPS44.PORSI_VOL_BULAN', tt, r=r, i=it); alt += p * vkk * KO[tt]['r'][r]['tarif'][it]; sisa -= p
                alt += sisa * vkk * d['tarif'][it]
            o.append((t, f'nilai kontrak awal jalan kedua {r}', d['nk0'] - alt))
            o.append((t, f'pendapatan kumulatif {r}', d['pk0'] + d['pdpt'] - d['nk'] * d['poc']))
            o.append((t, f'uang muka {r}', d['um0'] + d['um_in'] - d['pot'] - d['um']))
            o.append((t, f'retensi {r}', d['ret0'] + d['tahan'] - d['cair'] - d['ret']))
            o.append((t, f'aset - liabilitas kontrak {r}', d['ak'] - d['lk'] - d['neto0'] - d['pdpt'] + d['termin']))
        # K-141: volume armada = volume kontrak dikurangi alat sewa
        for jk, it in zip(JK, IT):
            vol = sm(KT[t][r]['vt'][it] * (1 - KT[t][r]['psub'][it]) for r in RK)
            for v in V:
                q = g('L3.OPS44.VOL_BCM', t, v=v, c=jk)
                if q: o.append((t, f'volume armada {v} {jk}', q - vol))
    return o
