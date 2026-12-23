# Hitung tangan KUNCI OPS-33 (penyusun kunci), dari KEBIJAKAN.md OPS-33 + masukan/*.csv apa adanya.
# Tidak membaca registry/mesin. Presisi penuh (Fraction); pembulatan hanya saat menulis kunci.
# Lapis umum disesuaikan dari skenario_ops31/hitung.py; bagian B-E ditulis baru.
import csv
from fractions import Fraction as F

OUT = '/home/claude/backtest/OPS-33'
MAS = OUT + '/masukan'
def baca(p): return list(csv.DictReader(open(p, encoding='utf-8')))

# ------------------------------------------------------------------ MASUKAN
PER = baca(MAS + '/periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
assert all(r['status'] == 'BP' for r in PER)
ANG, ATR = {}, {}
for r in baca(MAS + '/anggota.csv'):
    ANG.setdefault((r['lingkup'], r['dimensi']), []).append(r['anggota'])
    for kv in filter(None, (r['atribut'] or '').split(';')):
        k_, v_ = kv.split('='); ATR[(k_, r['anggota'])] = v_
IS = {}
for r in baca(MAS + '/isian.csv'):
    k_ = (r['id'], r['indeks'], r['periode']); assert k_ not in IS, k_
    IS[k_] = r['nilai']
DIPAKAI = set()
def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())
def X(id_, t='*', /, **kw):          # teks; None bila kosong
    for p_ in (t, '*'):
        k_ = (id_, ix(**kw), p_)
        if k_ in IS: DIPAKAI.add(k_); return IS[k_]
    return None
def N(id_, t='*', /, **kw):          # angka; kosong = nol (K-04)
    v = X(id_, t, **kw); return F(v) if v is not None else F(0)
SAW = {(r['id'], r['indeks']): F(r['nilai']) for r in baca(MAS + '/saldo_awal.csv')}
def S0(id_, **kw): return SAW.get((id_, ix(**kw)), F(0))
TBA = {r['akun']: F(r['nilai']) for r in baca(MAS + '/tb_awal.csv')}

L3 = 'L3.OPS33.'
B1, KN1, S1, G1 = ANG[('E1', 'p')], ANG[('E1', 'c')], ANG[('E1', 's')], ANG[('E1', 'g')]     # gudang
M2, C2, S2, B2, J2, G2 = (ANG[('E2', d)] for d in ('p', 'c', 's', 'm', 'j', 'g'))           # dapur
Z5, C5, B5, J5, G5 = (ANG[('E5', d)] for d in ('t', 'c', 'm', 'j', 'g'))                    # ruang makan
C, K, A, SW, FAS, DEP = (ANG[('L1', d)] for d in ('c', 'k', 'a', 'l', 'f', 'd'))
PREP = 'persiapan dapur sentral'
assert not any(k_[0].startswith('L1.17.') for k_ in IS)              # K-08: semua faktor skenario = 1

def ti(t): return T.index(t)
def nx(t): return T[min(ti(t) + 1, len(T) - 1)]                      # K-03
def pv(t): return T[ti(t) - 1] if ti(t) else None
def mi(ym): y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
def fmt(x, d=2):
    return f"{float(F(x)):,.{d}f}".replace(',', '_').replace('.', ',').replace('_', '.')
def rnd(x):
    x = F(x); return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())
def bagi(a, b): return F(a) / b if b else F(0)

# ------------------------------------------------------------------ kalender dan indeks (K-05, K-07)
HK, IINF, IUPAH = {}, {}, {}
a, b = F(1), F(1)
for t in T:
    HK[t] = DAYS[t] - N('L1.1.HARI_LIBUR', t)
    a *= 1 + N('L1.1.INFLASI', t); b *= 1 + N('L1.1.NAIK_UPAH', t); IINF[t] = a; IUPAH[t] = b

# ------------------------------------------------------------------ 1. cover (K-210, K-220..K-222)
RM = {t: {} for t in T}
for t in T:
    for z in Z5:
        tx = N(L3 + 'TRANSAKSI_DINE_IN', t, t=z); cpt = N(L3 + 'COVER_PER_TX', t, t=z)
        kursi = N(L3 + 'KURSI', t, t=z) - N(L3 + 'KURSI_TUTUP', t, t=z)
        hari = DAYS[t] - N(L3 + 'HARI_TUTUP_OUTLET', t, t=z)
        putar = bagi(N(L3 + 'JAM_BUKA', t, t=z), N(L3 + 'JAM_DUDUK', t, t=z))
        kap = kursi * hari * putar; minta = tx * cpt; cov = min(minta, kap)
        tarif = N(L3 + 'BIAYA_LAYANAN_COVER', t, t=z)
        RM[t][z] = dict(tx=tx, cpt=cpt, minta=minta, kursi=kursi, hari=hari, putar=putar, kap=kap, cov=cov, tarif=tarif,
                        neto=cov * tarif, luas=kursi * N('L2.E5.LUAS_UNIT', t, t=z),
                        jo=cov * N('L2.E5.JAM_ORANG_UNIT', t, t=z), ja=cov * N('L2.E5.JAM_ALAT_UNIT', t, t=z),
                        pakai={m: cov * N(L3 + 'PAKAI_PERLENGKAPAN', t, t=z) for m in B5},
                        energi=sum(cov * N('L2.E5.ENERGI_UNIT', t, t=z, j=j) * N('L2.E5.HARGA_ENERGI', t, j=j) for j in J5) * IINF[t])
COVER = {t: sum(RM[t][z]['cov'] for z in Z5) for t in T}
OKUP = {t: COVER[t] / sum(RM[t][z]['kap'] for z in Z5) for t in T}

# ------------------------------------------------------------------ 2. porsi, jam dapur, bahan satuan (K-110..K-126)
VOL = {t: {} for t in T}
for t in T:
    for p in M2:
        VOL[t][(p, 'dine-in')] = COVER[t] * N(L3 + 'PORSI_PER_COVER', t, p=p)
        VOL[t][(p, 'take-away')] = N(L3 + 'TRANSAKSI_TAKE_AWAY', t) * N(L3 + 'PORSI_TX_TA', t, p=p)
        VOL[t][(p, 'delivery online')] = N(L3 + 'TRANSAKSI_DELIVERY', t) * N(L3 + 'PORSI_TX_DLV', t, p=p)
JUAL2 = {t: {p: sum(VOL[t][(p, c)] for c in C2) for p in M2} for t in T}
PROD = JUAL2                                                          # K-123: tanpa stok menu jadi
REV = {t: {} for t in T}
for t in T:
    for p in M2:
        for c in C2:
            v = VOL[t][(p, c)]; h = N(L3 + 'HARGA_MENU', t, p=p, c=c); kot = v * h
            pot = kot * N(L3 + 'DISKON_PROMO_PCT', t, p=p, c=c); ret = (kot - pot) * N(L3 + 'VOID_PCT', t, p=p, c=c)
            REV[t][(p, c)] = dict(v=v, h=h, kot=kot, pot=pot, ret=ret, neto=kot - pot - ret)
KOMISI = {t: sum(REV[t][(p, 'delivery online')]['neto'] for p in M2) * N(L3 + 'KOMISI_PLATFORM_PCT', t) for t in T}
DP = {t: {} for t in T}
for t in T:
    masuk, keluar = {}, {}
    for p in M2:
        assert S2[0] == PREP
        for s in S2:
            keluar[(p, s)] = PROD[t][p]
            masuk[(p, s)] = PROD[t][p] / (1 - N(L3 + 'LOSS_PREP_PCT', t, p=p)) if s == PREP else PROD[t][p]
    avail = {s: HK[t] * N(L3 + 'SHIFT_DAPUR', t, s=s) * N(L3 + 'JAM_SHIFT_DAPUR', t, s=s) * N(L3 + 'LINI_STASIUN', t, s=s)
             * (1 - N(L3 + 'HENTI_STASIUN', t, s=s)) for s in S2}
    ja = {(p, s): masuk[(p, s)] * N('L2.E2.JAM_MESIN_UNIT', t, p=p, s=s) for p in M2 for s in S2}
    jo = {(p, s): masuk[(p, s)] * N(L3 + 'JAM_KRU_PORSI', t, p=p, s=s) for p in M2 for s in S2}
    util = {s: bagi(sum(ja[(p, s)] for p in M2), avail[s]) for s in S2}
    en = {p: sum(keluar[(p, s)] * N(L3 + 'ENERGI_PORSI', t, p=p, s=s, j=j) * N(L3 + 'HARGA_ENERGI_DAPUR', t, j=j)
                 for s in S2 for j in J2) * IINF[t] for p in M2}
    pk = {(p, m): masuk[(p, PREP)] * N(L3 + 'GRAMASI', t, p=p, m=m) * (1 + N(L3 + 'OVERPORSI_PCT', t, m=m)) for p in M2 for m in B2}
    DP[t] = dict(masuk=masuk, avail=avail, ja=ja, jo=jo, util=util, umax=max(util.values()), energi=en, pk=pk,
                 pakai={m: sum(pk[(p, m)] for p in M2) for m in B2},
                 ja_p={p: sum(ja[(p, s)] for s in S2) for p in M2}, jo_p={p: sum(jo[(p, s)] for s in S2) for p in M2})
BD = {t: {} for t in T}                                               # bahan dapur
for m in B2:
    st0 = S0('L2.E2.STOK_UNIT', m=m)
    for t in T:
        pakai = DP[t]['pakai'][m]; target = DP[nx(t)]['pakai'][m] * N('L2.E2.DIO_BAHAN', t, m=m) / DAYS[t]
        beli = max(F(0), pakai + target - st0); ak = st0 + beli - pakai
        BD[t][m] = dict(st0=st0, pakai=pakai, target=target, beli=beli, akhir=ak, asal=X(L3 + 'ASAL_BAHAN', t, m=m),
                        prod=X(L3 + 'PRODUK_ASAL', t, m=m)); st0 = ak
        assert ATR[('L3.OPS33.ASAL_BAHAN', m)] == BD[t][m]['asal']

# ------------------------------------------------------------------ 3. gudang (K-10, K-20..K-28)
KIRIM = {t: {p: sum(BD[t][m]['beli'] for m in B2 if BD[t][m]['asal'] == 'INTERNAL' and BD[t][m]['prod'] == p) for p in B1} for t in T}
JUAL1 = {t: {p: KIRIM[t][p] * N(L3 + 'PEMENUHAN_DAPUR', t, p=p) for p in B1} for t in T}
GD = {t: {} for t in T}
for p in B1:
    su, sv = S0('L2.E1.STOK_UNIT', p=p), S0('L2.E1.SALDO_DAGANG', p=p)
    for t in T:
        jual = JUAL1[t][p]; susut = su * N(L3 + 'WASTE_PCT', t, p=p); buang = su * N(L3 + 'HAPUS_UMUR_PCT', t, p=p)
        hari = N(L3 + 'LEAD_TIME_BAHAN', t, p=p) + N(L3 + 'SIKLUS_PESAN_BAHAN', t, p=p) + N(L3 + 'HARI_PAR_LEVEL', t, p=p)
        target = JUAL1[nx(t)][p] * hari / DAYS[t]
        layak = max(F(0), jual + buang + susut + target - su); tol = N(L3 + 'TOLAK_TERIMA_PCT', t, p=p)
        beli = layak / (1 - tol); h = N(L3 + 'HARGA_BELI_KG', t, p=p); beli_rp = beli * h; klaim = beli * tol * h
        avg = bagi(sv + beli_rp - klaim, su + layak)
        ak = su + layak - jual - susut - buang; hpp = jual * avg; bs = susut * avg; bb = buang * avg
        ev = sv + beli_rp - klaim - hpp - bs - bb
        GD[t][p] = dict(su=su, sv=sv, jual=jual, susut=susut, buang=buang, hari=hari, target=target, layak=layak, tol=tol, beli=beli,
                        h=h, beli_rp=beli_rp, klaim=klaim, avg=avg, akhir=ak, hpp=hpp, b_susut=bs, b_buang=bb, ev=ev,
                        ruang=ak * N('L2.E1.RUANG_UNIT', t, p=p))
        su, sv = ak, ev
INTERNAL = {t: sum(GD[t][p]['hpp'] for p in B1) for t in T}           # K-10a = K-243
for t in T: assert N(L3 + 'PORSI_TRANSFER_DAPUR', t) == 1
CG = {}
for t in T:
    avail = {s: HK[t] * N('L2.E1.SHIFT', t, s=s) * N('L2.E1.JAM_SHIFT', t, s=s) * N('L2.E1.LINI', t, s=s) * (1 - N('L2.E1.HENTI_PCT', t, s=s)) for s in S1}
    kapu = {s: avail[s] * N('L2.E1.KAP_JAM', t, s=s) for s in S1}
    ua = {(p, s): GD[t][p]['beli'] * N('L2.E1.BOBOT_MASUK', t, s=s) + GD[t][p]['jual'] * N('L2.E1.BOBOT_KELUAR', t, s=s) for p in B1 for s in S1}
    ja = {(p, s): ua[(p, s)] * N('L2.E1.JAM_MESIN_UNIT', t, p=p, s=s) for p in B1 for s in S1}
    jo = {(p, s): ua[(p, s)] * N('L2.E1.JAM_ORANG_UNIT', t, p=p, s=s) for p in B1 for s in S1}
    joa = {s: N('L2.E1.ORANG_PER_LINI', t, s=s) * N('L2.E1.LINI', t, s=s) * N('L2.E1.SHIFT', t, s=s) * N('L2.E1.JAM_SHIFT', t, s=s) * HK[t] for s in S1}
    r1 = {s: bagi(sum(ja[(p, s)] for p in B1), avail[s]) for s in S1}
    r2 = {s: bagi(sum(ua[(p, s)] for p in B1), kapu[s]) for s in S1}
    r3 = {s: bagi(sum(jo[(p, s)] for p in B1), joa[s]) for s in S1}
    util = {s: max(r1[s], r2[s], r3[s]) for s in S1}
    CG[t] = dict(avail=avail, kapu=kapu, ua=ua, r1=r1, r2=r2, r3=r3, util=util, umax=max(util.values()), joa=joa,
                 uruang=sum(GD[t][p]['ruang'] for p in B1) / N('L2.E1.KAP_RUANG', t),
                 ja_p={p: sum(ja[(p, s)] for s in S1) for p in B1}, jo_p={p: sum(jo[(p, s)] for s in S1) for p in B1})

# ------------------------------------------------------------------ 4. rupiah bahan dapur dan perlengkapan (K-126, K-127, K-226)
for m in B2:
    sv = S0('L2.E2.SALDO_BAHAN', m=m)
    for t in T:
        d = BD[t][m]
        d['h'] = GD[t][d['prod']]['avg'] if d['asal'] == 'INTERNAL' else N('L2.E2.HARGA_LOKAL', t, m=m)
        d['sv'] = sv; d['beli_rp'] = d['beli'] * d['h']
        d['rata'] = bagi(sv + d['beli_rp'], d['st0'] + d['beli']); d['pakai_rp'] = d['pakai'] * d['rata']
        d['ev'] = sv + d['beli_rp'] - d['pakai_rp']; sv = d['ev']
BP5 = {t: {} for t in T}
for m in B5:
    st0, sv = S0('L2.E5.STOK_UNIT', m=m), S0('L2.E5.SALDO_BAHAN', m=m)
    for t in T:
        pakai = sum(RM[t][z]['pakai'][m] for z in Z5)
        target = sum(RM[nx(t)][z]['pakai'][m] for z in Z5) * N('L2.E5.DIO_BAHAN', t, m=m) / DAYS[t]
        beli = max(F(0), pakai + target - st0); h = N(L3 + 'HARGA_PERLENGKAPAN', t); beli_rp = beli * h
        rata = bagi(sv + beli_rp, st0 + beli); ev = sv + beli_rp - pakai * rata
        BP5[t][m] = dict(st0=st0, sv=sv, pakai=pakai, target=target, beli=beli, h=h, beli_rp=beli_rp, rata=rata, pakai_rp=pakai * rata,
                         akhir=st0 + beli - pakai, ev=ev)
        st0, sv = st0 + beli - pakai, ev

# ------------------------------------------------------------------ 5a. SDM (K-50..K-58)
SD = {t: {} for t in T}
BPR = ['KES', 'JHT', 'JKK', 'JKM', 'JP']
for bs_, dims in (('L2.E1.BASIS_UPAH', S1), ('L2.E2.BASIS_UPAH', S2), ('L2.E5.BASIS_UPAH', Z5)):
    assert all(ATR[(bs_, x)] == 'BULANAN' for x in dims)              # K-52: upah harian nol
thr_b = {k: S0('L1.9.UTANG_THR', k=k) for k in K}; bon_b = {k: S0('L1.9.UTANG_BONUS', k=k) for k in K}
for t in T:
    bl = int(t[-2:])
    for k in K:
        hc = N('L1.9.HC_DASAR', t, k=k) + N('L1.9.HC_KHUSUS', t, k=k)
        dasar = (N('L1.9.GAJI_POKOK', t, k=k) + N('L1.9.TUNJANGAN', t, k=k)) * IUPAH[t]
        gaji = hc * dasar * (1 + N('L1.9.LEMBUR_PCT', t, k=k))
        thr = hc * dasar * N('L1.9.FAKTOR_THR', t, k=k) / 12; bon = hc * dasar * N('L1.9.FAKTOR_BONUS', t, k=k) / 12
        ip = {}
        for r in BPR:
            bt = X('L1.9.BATAS_' + r, t); ip[r] = hc * (min(dasar, F(bt)) if bt is not None else dasar) * N('L1.9.TARIF_' + r, t)
        bpjs = sum(ip.values())
        thr0, bon0 = thr_b[k], bon_b[k]
        tb_ = thr0 + thr if bl == N('L1.9.BULAN_THR', t) else F(0); bb_ = bon0 + bon if bl == N('L1.9.BULAN_BONUS', t) else F(0)
        thr_b[k] = thr0 + thr - tb_; bon_b[k] = bon0 + bon - bb_
        SD[t][k] = dict(hc=hc, dasar=dasar, gaji=gaji, thr=thr, bon=bon, iur=ip, bpjs=bpjs, tot=gaji + thr + bon + bpjs,
                        ug=gaji * N('L1.9.HARI_BAYAR_GAJI', t) / DAYS[t], ub=bpjs * N('L1.9.HARI_BAYAR_BPJS', t) / DAYS[t],
                        thr0=thr0, thr_bayar=tb_, thr_ak=thr_b[k], bon_bayar=bb_, bon_ak=bon_b[k])

# ------------------------------------------------------------------ 5b. aset tetap, sewa, prepaid (K-60..K-65)
FA = {t: {} for t in T}
TUJ = {a_: X('L1.11.TUJUAN', a=a_) for a_ in A}
for a_ in A:
    assert ATR[('L1.11.TUJUAN', a_)] == TUJ[a_]
    harga, akum, adp = S0('L1.11.HARGA', a=a_), S0('L1.11.AKUM', a=a_), S0('L1.11.ADP', a=a_)
    assert harga == N('L1.11.HARGA_AWAL', a=a_) and akum == N('L1.11.AKUM_AWAL', a=a_)
    umur, sisa = N('L1.11.UMUR', a=a_), N('L1.11.NILAI_SISA', a=a_)
    tgl, siap, lepas = X('L1.11.TGL', a=a_), X('L1.11.BULAN_SIAP', a=a_), X('L1.11.BULAN_LEPAS', a=a_)
    for t in T:
        d = dict(h0=harga, ak0=akum, capex=N('L1.11.CAPEX', t, a=a_), hasil=N('L1.11.HASIL_JUAL', t, a=a_), peny=F(0), laba=F(0), pindah=F(0),
                 umur=umur, sisa=sisa)
        adp += d['capex']
        if siap == t: d['pindah'] = adp; harga += adp; adp = F(0)
        if lepas == t:
            d['laba'] = d['hasil'] - (harga - akum); harga, akum = F(0), F(0)
        else:
            mulai = tgl or siap
            if harga > 0 and mi(mulai) <= mi(t) < mi(mulai) + umur: d['peny'] = (harga - sisa) / umur; akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp); FA[t][a_] = d
LS = {t: {} for t in T}
TUJ_S = {l: X('L1.12.TUJUAN_SEWA', l=l) for l in SW}
for l in SW:
    mulai, masa, disk = X('L1.12.MULAI_SEWA', l=l), int(N('L1.12.MASA_SEWA', l=l)), N('L1.12.DISKONTO', l=l) / 12
    liab, rou = S0('L1.12.LIAB_SEWA', l=l), S0('L1.12.ROU', l=l)
    byr0 = N('L1.12.BAYAR_SEWA', mulai, l=l)
    PV = sum(byr0 / (1 + disk) ** n_ for n_ in range(masa))           # anuitas di muka
    for t in T:
        d = dict(tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0), pv=PV, liab0=liab)
        if mi(mulai) <= mi(t) < mi(mulai) + masa:
            if t == mulai: d['tambah'] = PV; liab += PV; rou += PV
            else: d['bunga'] = liab * disk; liab += d['bunga']
            d['bayar'] = N('L1.12.BAYAR_SEWA', t, l=l); liab -= d['bayar']; d['peny'] = PV / masa; rou -= d['peny']
        d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga']); LS[t][l] = d
PP = {}
pre = pre0 = S0('L1.12.PREPAID_SALDO'); mm = int(N('L1.12.MASA_MANFAAT'))
for i, t in enumerate(T):
    am = pre0 / mm if i < mm else F(0)
    for tb_ in T[:i + 1]:
        if i - ti(tb_) < mm: am += N('L1.12.PREPAID_BAYAR', tb_) / mm
    by = N('L1.12.PREPAID_BAYAR', t); PP[t] = dict(awal=pre, bayar=by, amort=am, akhir=pre + by - am); pre = PP[t]['akhir']
def peny_tuj(t, u): return sum(FA[t][a_]['peny'] for a_ in A if TUJ[a_] == u) + sum(LS[t][l]['peny'] for l in SW if TUJ_S[l] == u)

# ------------------------------------------------------------------ 6. pool, upah langsung, beban pokok engine (E.1..E.3)
PID = {'E1': [L3 + 'LISTRIK_RUANG_DINGIN', 'L2.E1.POOL_AIR_DASAR', L3 + 'PEML_PENDINGIN', 'L2.E1.POOL_PEML_BANG_DASAR',
              L3 + 'KEAMANAN_GUDANG', L3 + 'MUTU_OPNAME', L3 + 'ASURANSI_STOK'],
       'E2': ['L2.E2.POOL_LISTRIK_DASAR', L3 + 'AIR_DAPUR', L3 + 'PEML_ALAT_DAPUR', 'L2.E2.POOL_PEML_BANG_DASAR',
              'L2.E2.POOL_RT_PABRIK_DASAR', L3 + 'MUTU_HIGIENE', 'L2.E2.POOL_ASURANSI_PABRIK_DASAR'],
       'E5': [L3 + 'LISTRIK_RUANG_MAKAN', L3 + 'AIR_RUANG_MAKAN', 'L2.E5.POOL_PEML_ALAT_DASAR', L3 + 'PEML_RUANG_MAKAN',
              L3 + 'KEBERSIHAN_RUANG', 'L2.E5.POOL_MUTU_DASAR', 'L2.E5.POOL_ASURANSI_DASAR']}
PORSI_ID = {'E1': L3 + 'PORSI_BERSAMA_GUDANG', 'E2': L3 + 'PORSI_BERSAMA_DAPUR', 'E5': L3 + 'PORSI_BERSAMA_RUANG_MAKAN'}
NORM_ID = {'E1': L3 + 'UTIL_NORMAL_GUDANG', 'E2': L3 + 'UTIL_NORMAL_DAPUR', 'E5': L3 + 'OKUPANSI_NORMAL_KURSI'}
BASN = {'E1': ['jo', 'jo', 'ja', 'ja', 'ja', 'ja', 'luas', 'luas', 'unit', 'luas'],
        'E2': ['jo', 'jo', 'ja', 'ja', 'ja', 'ja', 'luas', 'jo', 'unit', 'ja'],
        'E5': ['jo', 'jo', 'ja', 'ja', 'unit', 'ja', 'luas', 'luas', 'unit', 'ja']}
GE = {'E1': G1, 'E2': G2, 'E5': G5}; OBJ = {'E1': B1, 'E2': M2, 'E5': Z5}
def basis(e, t):
    if e == 'E1': return dict(jo=CG[t]['jo_p'], ja=CG[t]['ja_p'], luas={p: N('L2.E1.LUAS_PRODUK', t, p=p) for p in B1}, unit=JUAL1[t])
    if e == 'E2': return dict(jo=DP[t]['jo_p'], ja=DP[t]['ja_p'], luas={p: N('L2.E2.LUAS_PRODUK', t, p=p) for p in M2}, unit=PROD[t])
    return {n_: {z: RM[t][z][k_] for z in Z5} for n_, k_ in (('jo', 'jo'), ('ja', 'ja'), ('luas', 'luas'), ('unit', 'cov'))}
CO = {t: {} for t in T}
for t in T:
    acuan = {'E1': max(CG[t]['umax'], CG[t]['uruang']), 'E2': DP[t]['umax'], 'E5': OKUP[t]}
    assert sum(N(PORSI_ID[e], t) for e in GE) == 1
    for e, gs in GE.items():
        ps = N(PORSI_ID[e], t); bs = basis(e, t); obj = OBJ[e]
        nil = [SD[t]['TIDAK_LANGSUNG']['tot'] * ps, SD[t]['STAF_PABRIK']['tot'] * ps, peny_tuj(t, 'PABRIK') * ps] + [N(i_, t) * IINF[t] for i_ in PID[e]]
        pool = dict(zip(gs, nil)); assert len(gs) == 10
        fs = min(F(1), acuan[e] / N(NORM_ID[e], t))
        var = {g: pool[g] * N(f'L2.{e}.POOL_VAR_PCT', t, g=g) for g in gs}
        serap = {g: (pool[g] - var[g]) * fs for g in gs}
        bn = dict(zip(gs, BASN[e])); tot = {n_: sum(v.values()) for n_, v in bs.items()}; assert all(tot.values())
        alok = {o: {g: (var[g] + serap[g]) * bs[bn[g]][o] / tot[bn[g]] for g in gs} for o in obj}
        CO[t][e] = dict(ps=ps, pool=pool, fs=fs, acuan=acuan[e], var=var, serap=serap, idle=sum(pool[g] - var[g] - serap[g] for g in gs),
                        alok=alok, ovh={o: sum(alok[o].values()) for o in obj}, bn=bn, bs=bs, tot=tot,
                        upah={o: SD[t]['LANGSUNG']['tot'] * ps * bs['jo'][o] / tot['jo'] for o in obj},
                        tunai=sum(nil[3:]), nil=nil)
    c2, c5, c1 = CO[t]['E2'], CO[t]['E5'], CO[t]['E1']
    c2['bahan'] = {p: sum(DP[t]['pk'][(p, m)] * BD[t][m]['rata'] for m in B2) for p in M2}
    c2['prod'] = {p: c2['bahan'][p] + c2['upah'][p] + DP[t]['energi'][p] + c2['ovh'][p] for p in M2}
    c2['unit'] = {p: c2['prod'][p] / PROD[t][p] for p in M2}
    c5['bahan'] = {z: sum(RM[t][z]['pakai'][m] * BP5[t][m]['rata'] for m in B5) for z in Z5}
    c5['hpp'] = {z: c5['bahan'][z] + c5['upah'][z] + RM[t][z]['energi'] + c5['ovh'][z] for z in Z5}
    c1['layan'] = {p: c1['upah'][p] + c1['ovh'][p] for p in B1}
    c1['susut'] = sum(GD[t][p]['b_susut'] for p in B1); c1['buang'] = sum(GD[t][p]['b_buang'] for p in B1)
    c1['total'] = INTERNAL[t] + c1['susut'] + c1['buang'] + sum(c1['layan'].values()) + c1['idle']          # K-37
    c2['total'] = sum(JUAL2[t][p] * c2['unit'][p] for p in M2) + c2['idle']                                 # K-137
    c5['total'] = sum(c5['hpp'].values()) + c5['idle']                                                       # K-237
    c1['biaya_tunai'] = c1['tunai']; c2['biaya_tunai'] = c2['tunai'] + sum(DP[t]['energi'].values())
    c5['biaya_tunai'] = c5['tunai'] + sum(RM[t][z]['energi'] for z in Z5)

# ------------------------------------------------------------------ 7. lapis umum (F..N)
NETO = {t: {c: (sum(REV[t][(p, c)]['neto'] for p in M2) if c in C2 else F(0)) for c in C} for t in T}    # dasar ke luar (K-240)
for t in T: NETO[t]['dine-in'] += sum(RM[t][z]['neto'] for z in Z5)
GAID = [('SEWA_KANTOR', 'GA_SEWA_KANTOR'), ('UTIL_KANTOR', 'GA_UTIL_KANTOR'), ('KOMUNIKASI', 'GA_KOMUNIKASI'), ('ATK', 'GA_ATK'),
        ('PERJALANAN', 'GA_PERJALANAN'), ('PROFESIONAL', 'GA_PROFESIONAL'), ('IZIN', 'GA_IZIN'), ('ASURANSI', 'GA_ASURANSI'), ('TI', 'GA_TI'),
        ('PEML_KANTOR', 'GA_PEML_KANTOR'), ('REPRESENTASI', 'GA_REPRESENTASI'), ('SUMBANGAN', 'GA_SUMBANGAN'), ('BANK', 'GA_BANK'),
        ('LAIN_UMUM', 'GA_LAIN_UMUM')]
KI, RK = [next(f for f in FAS if X('L1.12.JENIS', f=f) == j) for j in ('BERJANGKA', 'REVOLVER')]
st = dict(kas=S0('L1.15.KAS'), piut=sum(S0('L1.14.PIUTANG', c=c) for c in C), ckpn=sum(S0('L1.14.CKPN_SALDO', c=c) for c in C),
          akr=S0('L1.12.AKRUAL'), ub=S0('L1.14.UTANG_BAHAN'), ul=S0('L1.14.UTANG_LAIN'), imb=S0('L1.9.LIAB_IMBALAN'), ppn=S0('L1.13.SALDO_PPN'),
          pph=S0('L1.13.UTANG_PPH'), ki=S0('L1.12.PINJAMAN', f=KI), rk=S0('L1.12.PINJAMAN', f=RK), modal=S0('L1.13.MODAL'),
          sl=S0('L1.13.SALDO_LABA'), pt=S0('L1.13.PAJAK_TANGGUHAN_SALDO'), oci=S0('L1.13.AKUM_OCI'),
          ug=sum(S0('L1.9.UTANG_GAJI', k=k) for k in K), ubp=sum(S0('L1.9.UTANG_BPJS', k=k) for k in K),
          thr=sum(S0('L1.9.UTANG_THR', k=k) for k in K), bon=sum(S0('L1.9.UTANG_BONUS', k=k) for k in K),
          pers=sum(S0('L2.E1.SALDO_DAGANG', p=p) for p in B1) + sum(S0('L2.E2.SALDO_BAHAN', m=m) for m in B2) + sum(S0('L2.E5.SALDO_BAHAN', m=m) for m in B5))
st['mka'] = st['piut'] - st['ckpn'] + st['pers'] + pre0
st['mkl'] = sum(st[k_] for k_ in ('ub', 'ul', 'akr', 'thr', 'ug', 'ubp', 'bon', 'imb', 'pph', 'ppn'))
FA0 = sum(S0('L1.11.HARGA', a=a_) - S0('L1.11.AKUM', a=a_) for a_ in A)
OPEN = dict(st, fa=FA0, aset=st['kas'] + st['mka'] + FA0 + st['pt'], liab=st['mkl'] + st['ki'] + st['rk'], pre=pre0)
assert OPEN['aset'] == OPEN['liab'] + st['modal'] + st['sl'] + st['oci'] and sum(TBA.values()) == 0
lsp_y = kor_y = pph_y = F(0)
R = {}
for t in T:
    D = DAYS[t]; I = IINF[t]; o = dict(st); c1, c2, c5 = (CO[t][e] for e in ('E1', 'E2', 'E5')); x = {}
    x['pend'] = sum(NETO[t].values()) + INTERNAL[t] - INTERNAL[t]                       # K-243
    x['hpp'] = c1['total'] + c2['total'] + c5['total'] - INTERNAL[t]
    x['promosi'] = N('L1.8.PROMOSI_DASAR', t) * I; x['listing'] = sum(N('L1.8.LISTING', t, c=c) for c in C)
    x['ppnk'] = {c: N('L1.13.PORSI_KENA_PPN', t, c=c) for c in C}; tp = N('L1.13.TARIF_PPN', t)
    x['piut_c'] = {c: NETO[t][c] * (1 + x['ppnk'][c] * tp) * N('L1.14.DSO', t, c=c) / D for c in C}
    x['ckpn_c'] = {c: x['piut_c'][c] * N('L1.14.CKPN_PCT', t, c=c) for c in C}
    piut, ckpn = sum(x['piut_c'].values()), sum(x['ckpn_c'].values()); x['bck'] = ckpn - o['ckpn']
    x['peny_jual'] = peny_tuj(t, 'JUAL')
    x['bj'] = x['promosi'] + x['listing'] + SD[t]['JUAL']['tot'] + x['peny_jual'] + x['bck'] + KOMISI[t]
    x['ga'] = {ak: sum(N(f'L1.10.{n_}_DASAR', t, d=d) for d in DEP) * I for n_, ak in GAID}; ga = x['ga_tot'] = sum(x['ga'].values())
    x['peny_umum'] = peny_tuj(t, 'UMUM'); imbal = x['imbal'] = N('L1.9.IMBALAN_KERJA', t)
    x['bu'] = ga + SD[t]['UMUM']['tot'] + x['peny_umum'] + imbal + PP[t]['amort']
    x['lepas'] = sum(FA[t][a_]['laba'] for a_ in A); x['ll'] = N('L1.15.LAIN_LAIN', t); x['lain'] = x['lepas'] + x['ll']
    x['ebit'] = x['pend'] - x['hpp'] - x['bj'] - x['bu'] + x['lain']
    x['peny_at'] = sum(FA[t][a_]['peny'] for a_ in A); x['peny_rou'] = sum(LS[t][l]['peny'] for l in SW); x['peny'] = x['peny_at'] + x['peny_rou']
    x['b_ki'] = o['ki'] * N('L1.12.BUNGA_PCT', t, f=KI) / 12; x['b_rk'] = o['rk'] * N('L1.12.BUNGA_PCT', t, f=RK) / 12
    x['b_sewa'] = sum(LS[t][l]['bunga'] for l in SW); x['pb'] = N('L1.15.PDPT_BUNGA', t)
    x['keu'] = x['b_ki'] + x['b_rk'] + x['b_sewa'] - x['pb']; x['lsp'] = x['ebit'] - x['keu']
    # pajak
    lsp_y += x['lsp']; kor_y += N('L1.13.KOREKSI', t); x['pkp'] = lsp_y + kor_y - N('L1.13.RUGI_FISKAL_AWAL', t)
    x['lsp_y'], x['kor_y'] = lsp_y, kor_y
    x['pph_y'] = max(F(0), x['pkp']) * N('L1.13.TARIF_PPH', t); x['pph'] = x['pph_y'] - pph_y; pph_y = x['pph_y']
    pt = N('L1.13.PAJAK_TANGGUHAN_SALDO', t); x['b_pt'] = o['pt'] - pt; x['lb'] = x['lsp'] - x['pph'] - x['b_pt']
    ukur = N('L1.9.UKUR_ULANG', t); x['oci'] = -ukur
    x['ppn_k'] = sum(NETO[t][c] * x['ppnk'][c] for c in C) * tp
    x['beli_bruto'] = {'E1': sum(GD[t][p]['beli_rp'] for p in B1), 'E2': sum(BD[t][m]['beli_rp'] for m in B2), 'E5': sum(BP5[t][m]['beli_rp'] for m in B5)}
    x['beli'] = sum(x['beli_bruto'].values()) - INTERNAL[t]
    x['tunai'] = c1['biaya_tunai'] + c2['biaya_tunai'] + c5['biaya_tunai']
    x['dasar'] = ga + x['tunai'] + x['promosi'] + x['listing'] + KOMISI[t]
    x['capex'] = sum(FA[t][a_]['capex'] for a_ in A); pm = tp * N('L1.13.PORSI_PPN_MASUKAN', t)
    x['ppn_m'] = (x['beli'] + x['dasar'] + x['capex']) * pm; x['setor'] = max(F(0), o['ppn'])
    x['pph25'], x['pph29'] = N('L1.13.PPH25', t), N('L1.13.BAYAR_PPH29', t); x['pesangon'] = N('L1.9.BAYAR_PESANGON', t)
    st.update(piut=piut, ckpn=ckpn, pt=pt, oci=o['oci'] + x['oci'], ppn=o['ppn'] + x['ppn_k'] - x['ppn_m'] - x['setor'],
              pph=o['pph'] + x['pph'] - x['pph25'] - x['pph29'], ub=x['beli'] * (1 + pm) * N('L1.14.DPO_BAHAN', t) / D,
              ul=x['dasar'] * (1 + pm) * N('L1.14.DPO_LAIN', t) / D, akr=(ga + x['tunai']) * N('L1.12.HARI_AKRUAL', t) / D,
              imb=o['imb'] + imbal - x['pesangon'] + ukur, thr=sum(SD[t][k]['thr_ak'] for k in K), bon=sum(SD[t][k]['bon_ak'] for k in K),
              ug=sum(SD[t][k]['ug'] for k in K), ubp=sum(SD[t][k]['ub'] for k in K),
              pers=sum(GD[t][p]['ev'] for p in B1) + sum(BD[t][m]['ev'] for m in B2) + sum(BP5[t][m]['ev'] for m in B5))
    st['mka'] = piut - ckpn + st['pers'] + PP[t]['akhir']
    st['mkl'] = sum(st[k_] for k_ in ('ub', 'ul', 'akr', 'thr', 'ug', 'ubp', 'bon', 'imb', 'pph', 'ppn'))
    # arus kas (K-103), revolver (K-71)
    x['op'] = x['lb'] + x['peny'] + x['b_pt'] - x['lepas'] - (st['mka'] - o['mka']) + (st['mkl'] - o['mkl']) - ukur
    x['hasil'] = sum(FA[t][a_]['hasil'] for a_ in A); x['inv'] = x['hasil'] - x['capex']
    x['cair'], x['angs'] = N('L1.12.CAIR', t, f=KI), N('L1.12.ANGSURAN', t, f=KI); x['pokok'] = sum(LS[t][l]['pokok'] for l in SW)
    x['setoran'], x['div'] = N('L1.13.SETOR_MODAL', t), N('L1.13.DIVIDEN', t)
    x['fin0'] = x['cair'] - x['angs'] - x['pokok'] + x['setoran'] - x['div']
    x['kas_pre'] = o['kas'] + x['op'] + x['inv'] + x['fin0']; km = N('L1.12.KAS_MIN', t)
    x['rv'] = min(km - x['kas_pre'], N('L1.12.PLAFON', t, f=RK) - o['rk']) if x['kas_pre'] < km else -min(x['kas_pre'] - km, o['rk'])
    x['fin'] = x['fin0'] + x['rv']; x['net'] = x['op'] + x['inv'] + x['fin']
    st.update(kas=o['kas'] + x['net'], ki=o['ki'] + x['cair'] - x['angs'], rk=o['rk'] + x['rv'], modal=o['modal'] + x['setoran'],
              sl=o['sl'] + x['lb'] - x['div'])
    # kas metode langsung (pemeriksaan terpisah)
    f_ = 1 + pm; klaim = sum(GD[t][p]['klaim'] for p in B1)
    masuk = sum(NETO[t][c] * (1 + x['ppnk'][c] * tp) for c in C) - (piut - o['piut']) + klaim + x['hasil'] + x['pb'] + x['ll'] + x['cair'] + x['setoran'] + x['rv']
    sdm = sum(SD[t][k]['gaji'] + SD[t][k]['bpjs'] + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K) - (st['ug'] - o['ug']) - (st['ubp'] - o['ubp'])
    keluar = (x['beli'] * f_ - (st['ub'] - o['ub']) + x['dasar'] * f_ - (st['ul'] - o['ul']) - (st['akr'] - o['akr']) + sdm + x['pesangon']
              + PP[t]['bayar'] + x['capex'] * f_ + sum(LS[t][l]['bayar'] for l in SW) + x['b_ki'] + x['b_rk'] + x['angs'] + x['setor']
              + x['pph25'] + x['pph29'] + x['div'])
    x['kas_langsung'] = o['kas'] + masuk - keluar; x['klaim'] = klaim
    x['fa_h'] = sum(FA[t][a_]['h'] for a_ in A); x['fa_ak'] = sum(FA[t][a_]['ak'] for a_ in A); x['adp'] = sum(FA[t][a_]['adp'] for a_ in A)
    x['rou'] = sum(LS[t][l]['rou'] for l in SW); x['ls'] = sum(LS[t][l]['liab'] for l in SW)
    x['aset'] = st['kas'] + st['mka'] + x['fa_h'] - x['fa_ak'] + x['adp'] + x['rou'] + pt
    x['liab'] = st['mkl'] + st['ki'] + st['rk'] + x['ls']; x['ek'] = st['modal'] + st['sl'] + st['oci']
    x['s'] = dict(st); x['o'] = o; R[t] = x

# ------------------------------------------------------------------ pemeriksaan sendiri
def periksa():
    out = []
    for t in T:
        x = R[t]; q = lambda n_, v: out.append((t, n_, v))
        q('aset - liabilitas - ekuitas', x['aset'] - x['liab'] - x['ek'])
        q('kas akhir - kas awal - arus kas bersih', x['s']['kas'] - x['o']['kas'] - x['net'])
        q('kas tidak langsung - kas langsung', x['s']['kas'] - x['kas_langsung'])
        for p in B1:
            v = GD[t][p]; q('gudang: saldo Rp = stok x rata-rata ' + p, v['ev'] - v['akhir'] * v['avg']); q('gudang: target tercapai ' + p, v['akhir'] - v['target'])
            q('gudang: mutasi unit ' + p, v['su'] + v['beli'] * (1 - v['tol']) - v['jual'] - v['susut'] - v['buang'] - v['akhir'])
        for nm, dd in (('dapur ', BD[t]), ('meja ', BP5[t])):
            for m, v in dd.items():
                q(nm + 'saldo Rp = stok x rata-rata ' + m, v['ev'] - v['akhir'] * v['rata']); q(nm + 'target tercapai ' + m, v['akhir'] - v['target'])
                q(nm + 'mutasi unit ' + m, v['st0'] + v['beli'] - v['pakai'] - v['akhir'])
        for e in GE:
            c = CO[t][e]; q(e + ' pool - alokasi - menganggur', sum(c['pool'].values()) - sum(c['ovh'].values()) - c['idle'])
            q(e + ' upah langsung', SD[t]['LANGSUNG']['tot'] * c['ps'] - sum(c['upah'].values()))
        q('transfer: beli dapur INTERNAL - penjualan internal', sum(v['beli_rp'] for v in BD[t].values() if v['asal'] == 'INTERNAL') - INTERNAL[t])
        q('biaya bahan menu - pemakaian Rp', sum(CO[t]['E2']['bahan'].values()) - sum(v['pakai_rp'] for v in BD[t].values()))
    return out

if __name__ == '__main__':
    tidak = [k_ for k_ in IS if k_ not in DIPAKAI]
    print('isian tidak terpakai (memo):', sorted({k_[0] for k_ in tidak}))
    for t in T:
        x = R[t]; print('==', t)
        print(' kirim', {p: round(float(v), 2) for p, v in JUAL1[t].items()}, 'internal', rnd(INTERNAL[t]), 'komisi', rnd(KOMISI[t]))
        print(' util gudang', round(float(CG[t]['umax']), 4), round(float(CG[t]['uruang']), 4), 'dapur', round(float(DP[t]['umax']), 4), 'okupansi', round(float(OKUP[t]), 4))
        print(' fs', {e: round(float(CO[t][e]['fs']), 4) for e in GE}, 'idle', {e: rnd(CO[t][e]['idle']) for e in GE}, 'hpp', {e: rnd(CO[t][e]['total']) for e in GE})
        print(' SDM', {k: rnd(SD[t][k]['tot']) for k in K}, 'layanan', rnd(sum(RM[t][z]['neto'] for z in Z5)))
        print({k_: rnd(x[k_]) for k_ in ('pend', 'hpp', 'bj', 'bu', 'lain', 'ebit', 'keu', 'lsp', 'pph', 'lb', 'op', 'inv', 'fin', 'rv', 'aset', 'liab', 'ek', 'rou', 'ls')})
        print({k_: rnd(v) for k_, v in x['s'].items()})
    pr = periksa(); print('periksa:', len(pr), 'butir; tidak nol =', [(t, n_, float(v)) for t, n_, v in pr if v != 0])
