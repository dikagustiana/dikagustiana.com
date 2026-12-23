# Hitung tangan KUNCI PRD-80 (penyusun kunci), langsung dari backtest/PRD-80/KEBIJAKAN.md.
# Masukan dibaca apa adanya dari backtest/PRD-80/masukan/ (tidak diubah).
# Tidak membaca registry/mesin/paket. Presisi penuh (Fraction); pembulatan hanya saat menulis.
# Lapis umum diadaptasi dari skenario_prd01/hitung.py dengan butir bertanda dagger dibaca ulang
# (saldo PPN dan PPh bertanda di liabilitas modal kerja, aset/provisi engine, dst.).
import csv
from fractions import Fraction as F

OUT = '/home/claude/backtest/PRD-80'
MAS = OUT + '/masukan'

# ------------------------------------------------------------------ baca masukan
def rd(path): return list(csv.DictReader(open(path, encoding='utf-8')))
PER = rd(MAS + '/periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ANG = rd(MAS + '/anggota.csv')
def members(d): return [r['anggota'] for r in ANG if r['dimensi'] == d]
P = members('p'); C = members('c'); S = members('s'); M = members('m'); B = members('b'); J = members('j')
G = members('g'); K = members('k'); A = members('a'); L = members('l'); FAS = members('f'); DEPT = members('d')
assert P == ['produk ringan', 'produk tengah', 'produk berat', 'pupuk urea', 'jasa olah umpan pelanggan']
assert S == ['unit proses utama', 'blending dan tangki penerima', 'unit amonia dan urea']
RINGAN, TENGAH, BERAT, UREA, JASA = P
KOM, PEM, KJASA = C
UTAMA, BLEND, PUPUK = S
UMPAN, GAS, KIMIA = M
BEL, GSISA = B
GASB, LISTRIK = J

def pidx(s):
    if not s: return frozenset()
    return frozenset(tuple(kv.split('=', 1)) for kv in s.split('|'))
ISI = {}
for r in rd(MAS + '/isian.csv'):
    ISI.setdefault((r['id'], pidx(r['indeks'])), {})[r['periode']] = r['nilai']
SAW = {(r['id'], pidx(r['indeks'])): r['nilai'] for r in rd(MAS + '/saldo_awal.csv')}
TB0 = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}

def raw(id_, t='*', **kw):
    d = ISI.get((id_, frozenset(kw.items())))
    if d is None: return None
    if t in d: return d[t]
    return d.get('*')
def g(id_, t='*', **kw):
    v = raw(id_, t, **kw)
    return F(v) if v not in (None, '') else F(0)       # K-04 kosong = nol
def isi(id_, t='*', **kw):
    v = raw(id_, t, **kw); return v not in (None, '')
def sa(id_, **kw):
    v = SAW.get((id_, frozenset(kw.items()))); return F(v) if v not in (None, '') else F(0)

def ti(t): return T.index(t)
def nxt_t(i): return T[i + 1] if i < len(T) - 1 else T[i]          # K-03
def mi(ym):
    y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())
def fmt(x, d=2):
    s = f"{float(F(x)):,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')

# ------------------------------------------------------------------ indeks (K-07), skenario (K-08), kurs (K-09)
IINF, IUPAH = {}, {}
a_, b_ = F(1), F(1)
for t in T:
    a_ *= 1 + g('L1.1.INFLASI', t); b_ *= 1 + g('L1.1.NAIK_UPAH', t); IINF[t] = a_; IUPAH[t] = b_
SK = {t: dict(vol=g('L1.17.SKEN_VOL', t), harga=g('L1.17.SKEN_HARGA', t), bahan=g('L1.17.SKEN_BAHAN', t),
              energi=g('L1.17.SKEN_ENERGI', t), upah=g('L1.17.SKEN_UPAH', t)) for t in T}
KURS = {t: g('L1.1.KURS', t) for t in T}
KURS0 = sa('L1.1.KURS')
HK = {t: DAYS[t] - g('L1.1.HARI_LIBUR', t) for t in T}     # K-05

# ------------------------------------------------------------------ atribut produk dan rute (K-21, K-24)
GAB = {p: g('L3.PRD80.GABUNGAN', p=p) == 1 for p in P}
HASIL = {p: g('L3.PRD80.HASIL_PCT', p=p) for p in P}
HASIL_TOT = sum(HASIL[p] for p in P if GAB[p])
PORSI_UTAMA = {p: g('L3.PRD80.PORSI_UTAMA', p=p) for p in P}
LEWAT = {(p, s): raw('L2.E3.TIDAK_LEWAT', p=p, s=s) != 'YA' for p in P for s in S}
REND_PUPUK = g('L3.PRD80.REND_PUPUK')
def rend(p, s):
    if not LEWAT[(p, s)]: return F(1)
    if s == UTAMA: return HASIL_TOT if GAB[p] else F(1)
    if s == BLEND: return g('L2.E3.REND_PCT', p=p, s=s)
    return PORSI_UTAMA[p] + (1 - PORSI_UTAMA[p]) * REND_PUPUK
REND = {p: {s: rend(p, s) for s in S} for p in P}

# ------------------------------------------------------------------ kapasitas (K-20)
CAPH = {}
for t in T:
    d = {}
    for s in S:
        henti = g('L3.PRD80.HENTI_LAIN', s=s) + g('L3.PRD80.HARI_HENTI_TA', t) / DAYS[t]
        jam = HK[t] * g('L3.PRD80.SHIFT_PROSES', s=s) * g('L3.PRD80.JAM_SHIFT_PROSES', s=s) * g('L3.PRD80.LINI_PROSES', s=s) * (1 - henti)
        d[s] = dict(henti=henti, avail=jam, kap=jam * g('L3.PRD80.KAP_JAM_PROSES', s=s))
    CAPH[t] = d

# ------------------------------------------------------------------ umpan gabungan dan volume jual (K-10)
UMPAN_OLAH, VOLD, VOL = {}, {}, {}
for t in T:
    jasa = g('L3.PRD80.TARGET_LAIN', t, p=JASA)
    UMPAN_OLAH[t] = CAPH[t][UTAMA]['kap'] * g('L3.PRD80.FAKTOR_OPERASI', t) - jasa
    for p in P:
        VOLD[(t, p)] = UMPAN_OLAH[t] * HASIL[p] if GAB[p] else g('L3.PRD80.TARGET_LAIN', t, p=p)
        for c in C:
            VOL[(t, p, c)] = VOLD[(t, p)] * g('L3.PRD80.SHARE_KANAL', p=p, c=c) * (1 + SK[t]['vol'])
JUAL = {(t, p): sum(VOL[(t, p, c)] for c in C) for t in T for p in P}

# ------------------------------------------------------------------ harga komersial (K-11) dan NRV titik pisah (K-24)
HKOM, NRVSP, BOBOT, BOBOT_U = {}, {}, {}, {}
for t in T:
    for p in P:
        HKOM[(t, p)] = ((g('L3.PRD80.HARGA_ACUAN_USD', t, p=p) + g('L3.PRD80.PREMI_USD', p=p)) * KURS[t]
                        * (1 + g('L3.PRD80.PENYESUAIAN_HARGA', p=p)))
        NRVSP[(t, p)] = HKOM[(t, p)] * (1 + SK[t]['harga']) - g('L3.PRD80.BIAYA_LANJUT', p=p)

# ------------------------------------------------------------------ rencana barang jadi (K-23) dan alur massa (K-21)
PR = {t: {} for t in T}
for p in P:
    awal = sa('L2.E3.STOK_JADI_UNIT', p=p)
    for i, t in enumerate(T):
        tn = nxt_t(i)
        target = JUAL[(tn, p)] * g('L3.PRD80.DIO_PRODUK', t, p=p) / DAYS[t]
        hapus = awal * g('L3.PRD80.SUSUT_TANGKI', p=p)
        prod = max(F(0), JUAL[(t, p)] + target + hapus - awal)
        akhir = awal + prod - JUAL[(t, p)] - hapus
        uin, uout = {}, {}
        for k_, s in enumerate(S):
            prodr = F(1)
            for s2 in S[k_:]: prodr *= REND[p][s2]
            uin[s] = prod / prodr if LEWAT[(p, s)] else F(0)
            uout[s] = uin[s] * REND[p][s]
        inp = prod / (REND[p][UTAMA] * REND[p][BLEND] * REND[p][PUPUK])
        ik = {b: uin[UTAMA] * g('L3.PRD80.KOEF_IKUT', p=p, b=b) for b in B}
        PR[t][p] = dict(awal=awal, jual=JUAL[(t, p)], target=target, hapus=hapus, prod=prod, akhir=akhir,
                        uin=uin, uout=uout, inp=inp, ik=ik)
        awal = akhir

# ------------------------------------------------------------------ bobot nilai jual relatif (K-24, revisi 11)
# ditimbang ton umpan masuk unit (input produksi K-21, sebelum olah ulang), bukan hasil persen
RSV = {}
for t in T:
    ton = sum(PR[t][p]['inp'] for p in P if GAB[p])
    nilai = sum(PR[t][p]['inp'] * NRVSP[(t, p)] for p in P if GAB[p])
    rata = nilai / ton if ton != 0 else F(0)
    RSV[t] = dict(ton=ton, nilai=nilai, rata=rata)
    for p in P:
        if GAB[p]: BOBOT[(t, p)] = NRVSP[(t, p)] / rata if nilai != 0 else F(0)
        else: BOBOT[(t, p)] = F(1)
        BOBOT_U[(t, p)] = PORSI_UTAMA[p] * BOBOT[(t, p)]

# ------------------------------------------------------------------ jam mesin, jam orang, utilisasi (K-22, K-31)
JM_U = {UTAMA: g('L3.PRD80.JAM_DASAR_UTAMA'), PUPUK: g('L3.PRD80.JAM_DASAR_PUPUK')}
JO_U = {UTAMA: g('L3.PRD80.ORANG_DASAR_UTAMA'), PUPUK: g('L3.PRD80.ORANG_DASAR_PUPUK')}
def jm_unit(t, p, s):
    if s == UTAMA: return JM_U[UTAMA] * BOBOT_U[(t, p)]
    if s == PUPUK: return JM_U[PUPUK] * (1 - PORSI_UTAMA[p])
    return g('L2.E3.JAM_MESIN_UNIT', p=p, s=s)
def jo_unit(t, p, s):
    if s == UTAMA: return JO_U[UTAMA] * BOBOT_U[(t, p)]
    if s == PUPUK: return JO_U[PUPUK] * (1 - PORSI_UTAMA[p])
    return g('L2.E3.JAM_ORANG_UNIT', p=p, s=s)
KAPN = g('L3.PRD80.KAP_NORMAL_PROSES')
CAP = {}
for t in T:
    jm_ps = {(p, s): PR[t][p]['uin'][s] * jm_unit(t, p, s) for p in P for s in S}
    jo_ps = {(p, s): PR[t][p]['uin'][s] * jo_unit(t, p, s) for p in P for s in S}
    jm_s = {s: sum(jm_ps[(p, s)] for p in P) for s in S}
    jo_s = {s: sum(jo_ps[(p, s)] for p in P) for s in S}
    avail = {s: CAPH[t][s]['avail'] for s in S}
    util = {s: jm_s[s] / avail[s] if avail[s] != 0 else F(0) for s in S}
    umax = max(util.values())
    fs = min(F(1), umax / KAPN)
    jm_p = {p: sum(jm_ps[(p, s)] for s in S) for p in P}
    jo_p = {p: sum(jo_ps[(p, s)] for s in S) for p in P}
    CAP[t] = dict(jm_ps=jm_ps, jo_ps=jo_ps, jm_s=jm_s, jo_s=jo_s, avail=avail, util=util, umax=umax, fs=fs,
                  jm_p=jm_p, jo_p=jo_p, jm_tot=sum(jm_p.values()), jo_tot=sum(jo_p.values()))

# ------------------------------------------------------------------ produk ikutan (K-23a, K-23b, K-15)
IK = {t: {} for t in T}
for b in B:
    su, sv = sa('L2.E3.STOK_IKUTAN_UNIT', b=b), sa('L2.E3.SALDO_IKUTAN', b=b)
    for i, t in enumerate(T):
        harga = g('L3.PRD80.HARGA_IKUT', t, b=b) * (1 + SK[t]['harga'])
        pct = g('L3.PRD80.BIAYA_JUAL_IKUT', b=b)
        nrv = harga * (1 - pct)
        per_p = {p: PR[t][p]['ik'][b] for p in P}
        bentuk = sum(per_p.values())
        bentuk_n = sum(PR[nxt_t(i)][p]['ik'][b] for p in P)
        masuk = bentuk * nrv
        target = bentuk_n * g('L3.PRD80.DIO_IKUT', b=b) / DAYS[t]
        ju = max(F(0), su + bentuk - target)
        avg = (sv + masuk) / (su + bentuk) if su + bentuk != 0 else F(0)
        hpp = ju * avg
        pdpt = ju * harga
        bjual = pdpt * pct
        IK[t][b] = dict(su=su, sv=sv, harga=harga, pct=pct, nrv=nrv, per_p=per_p, bentuk=bentuk, bentuk_n=bentuk_n,
                        masuk=masuk, target=target, ju=ju, avg=avg, hpp=hpp, pdpt=pdpt, bjual=bjual,
                        eu=su + bentuk - ju, ev=sv + masuk - hpp)
        su, sv = su + bentuk - ju, sv + masuk - hpp
KREDIT = {t: {p: sum(PR[t][p]['ik'][b] * IK[t][b]['nrv'] for b in B) for p in P} for t in T}

# ------------------------------------------------------------------ bahan (K-24..K-27)
def pakai(t, p, m):
    r = PR[t][p]; rw = g('L3.PRD80.REWORK_OFFSPEC', p=p)
    if m == UMPAN: return r['inp'] * (BOBOT[(t, p)] if GAB[p] else F(0)) * (1 - rw)
    if m == GAS: return r['inp'] * g('L3.PRD80.RESEP_GAS', p=p) * (1 - rw)
    return r['prod'] * g('L3.PRD80.RESEP_KIMIA', p=p)
USE = {t: {(p, m): pakai(t, p, m) for p in P for m in M} for t in T}
def harga_bahan(t, m):
    if m == UMPAN: lok, usd = g('L3.PRD80.BIAYA_DARAT_UMPAN'), g('L3.PRD80.ACUAN_UMPAN_USD', t) + g('L3.PRD80.PREMI_UMPAN_USD')
    elif m == GAS: lok, usd = F(0), g('L3.PRD80.HARGA_GAS_USD')
    else: lok, usd = g('L3.PRD80.HARGA_KIMIA'), F(0)
    return (lok + usd * KURS[t]) * (1 + SK[t]['bahan'])
DIOB = {UMPAN: g('L3.PRD80.DIO_UMPAN'), GAS: F(0), KIMIA: g('L3.PRD80.DIO_KIMIA')}
BH = {t: {} for t in T}
for m in M:
    sq, sv = sa('L2.E3.STOK_UNIT', m=m), sa('L2.E3.SALDO_BAHAN', m=m)
    for i, t in enumerate(T):
        use = sum(USE[t][(p, m)] for p in P)
        use_n = sum(USE[nxt_t(i)][(p, m)] for p in P)
        target = use_n * DIOB[m] / DAYS[t]
        beli = max(F(0), use + target - sq)
        h = harga_bahan(t, m)
        beli_rp = beli * h
        avg = (sv + beli_rp) / (sq + beli) if sq + beli != 0 else F(0)
        use_rp = use * avg
        BH[t][m] = dict(sq=sq, sv=sv, use=use, use_n=use_n, target=target, beli=beli, h=h, beli_rp=beli_rp,
                        avg=avg, use_rp=use_rp, eq=sq + beli - use, ev=sv + beli_rp - use_rp)
        sq, sv = sq + beli - use, sv + beli_rp - use_rp

# ------------------------------------------------------------------ aset kelolaan engine (K-39), hak ambil-atau-bayar (K-39b), provisi (K-39a)
EA, HAK = {}, {}
kat, ta, top = sa('L3.PRD80.SALDO_KAT'), sa('L3.PRD80.SALDO_TA'), sa('L3.PRD80.SALDO_TOP')
ea0 = sa('L2.E3.SALDO_ASET_LAIN')
assert ea0 == kat + ta
hak0 = sa('L2.E3.SALDO_HAK_BAHAN')
assert hak0 == top      # hak yang sama, tidak dijumlah (K-39b)
ea = ea0
for t in T:
    gas_ambil = BH[t][GAS]['use']
    kurang = max(F(0), g('L3.PRD80.MIN_GAS_HARIAN') * DAYS[t] * g('L3.PRD80.MIN_GAS_PCT') - gas_ambil)
    bayar = kurang * BH[t][GAS]['h']
    hangus = bayar * (1 - g('L3.PRD80.PORSI_BISA_DIAMBIL'))
    pakai_hak = (top + bayar - hangus) * g('L3.PRD80.PAKAI_SUSULAN', t) / g('L3.PRD80.SISA_SUSULAN', t)
    top1 = top + bayar - hangus - pakai_hak
    pasang = g('L3.PRD80.KATALIS_PASANG', t)
    am_kat = (kat + pasang) * UMPAN_OLAH[t] / g('L3.PRD80.KAP_KATALIS', t)
    kat1 = kat + pasang - am_kat
    kap = g('L3.PRD80.TA_BIAYA_KAP', t); hapus = g('L3.PRD80.TA_HAPUS_SISA', t)
    am_ta = (ta + kap) / g('L3.PRD80.SISA_BULAN_TA', t)
    ta1 = ta + kap - am_ta - hapus
    belanja = pasang + kap                  # K-39 langkah 3
    beban = am_kat + am_ta + hapus          # K-39 langkah 4
    ea1 = ea + belanja - beban
    assert ea1 == kat1 + ta1
    HAK[t] = dict(gas_ambil=gas_ambil, kurang=kurang, bayar=bayar, hangus=hangus, pakai_hak=pakai_hak,
                  beban=pakai_hak + hangus, top0=top, top1=top1)
    EA[t] = dict(pasang=pasang, am_kat=am_kat, kat0=kat, kat1=kat1, kap=kap, hapus=hapus, am_ta=am_ta, ta0=ta, ta1=ta1,
                 belanja=belanja, beban=beban, ea0=ea, ea1=ea1)
    kat, ta, top, ea = kat1, ta1, top1, ea1
PV_ARO = g('L3.PRD80.ESTIMASI_BONGKAR') * g('L3.PRD80.FAKTOR_NK')
PVS = {}
pv = sa('L2.E3.SALDO_PROVISI_LAIN')
for t in T:
    tambah = max(F(0), PV_ARO - pv) / g('L3.PRD80.SISA_BULAN_ARO')
    akresi = pv * g('L3.PRD80.TARIF_AKRESI')
    real = g('L3.PRD80.REALISASI_BONGKAR', t)
    PVS[t] = dict(awal=pv, tambah=tambah, akresi=akresi, real=real, akhir=pv + tambah + akresi - real)
    pv = PVS[t]['akhir']

# ------------------------------------------------------------------ aset tetap, sewa, prepaid (K-60..K-65)
FA = {t: {} for t in T}
AS = {}
for a in A:
    AS[a] = dict(tuj=raw('L1.11.TUJUAN', a=a), umur=g('L1.11.UMUR', a=a), sisa=g('L1.11.NILAI_SISA', a=a),
                 tgl=raw('L1.11.TGL', a=a), siap=raw('L1.11.BULAN_SIAP', a=a), lepas=raw('L1.11.BULAN_LEPAS', a=a))
    harga, akum, adp = sa('L1.11.HARGA', a=a), sa('L1.11.AKUM', a=a), sa('L1.11.ADP', a=a)
    x = AS[a]
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=g('L1.11.CAPEX', t, a=a), peny=F(0),
                 lepas_h=F(0), lepas_ak=F(0), hasil=g('L1.11.HASIL_JUAL', t, a=a), laba=F(0), pindah=F(0))
        adp += d['capex']
        if x['siap'] == t:
            d['pindah'] = adp; harga += adp; adp = F(0)
        if x['lepas'] == t:
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum)
            harga, akum = F(0), F(0)
        else:
            start = x['tgl'] if x['tgl'] else x['siap']
            if harga > 0 and start and mi(t) >= mi(start) and mi(t) < mi(start) + int(x['umur']):
                d['peny'] = (harga - x['sisa']) / x['umur']
                akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=x['tuj'])
        FA[t][a] = d
SEWA = L[0]
SW = dict(tuj=raw('L1.12.TUJUAN_SEWA', l=SEWA), mulai=raw('L1.12.MULAI_SEWA', l=SEWA), masa=int(g('L1.12.MASA_SEWA', l=SEWA)),
          disk=g('L1.12.DISKONTO', l=SEWA))
LS = {}
liab, rou = sa('L1.12.LIAB_SEWA', l=SEWA), sa('L1.12.ROU', l=SEWA)
r_ = SW['disk'] / 12
for t in T:
    bayar = g('L1.12.BAYAR_SEWA', t, l=SEWA)
    d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0), pv=F(0))
    if mi(t) >= mi(SW['mulai']) and mi(t) < mi(SW['mulai']) + SW['masa']:
        pv_ = bayar * (1 - (1 + r_) ** (-SW['masa'])) / r_ * (1 + r_)
        d['pv'] = pv_
        if t == SW['mulai']:
            d['tambah'] = pv_; liab += pv_; rou += pv_
        else:
            d['bunga'] = liab * r_; liab += d['bunga']
        d['bayar'] = bayar; liab -= bayar
        d['peny'] = pv_ / SW['masa']; rou -= d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
    LS[t] = d
PP = {}
pre0 = sa('L1.12.PREPAID_SALDO'); pre = pre0; sisa_awal = pre0
MASA = g('L1.12.MASA_MANFAAT')
for t in T:
    cic = min(pre0 / MASA, sisa_awal) if MASA else F(0)
    sisa_awal -= cic
    amort = cic
    for tb in T:
        v = g('L1.12.PREPAID_BAYAR', tb)
        if v and mi(t) >= mi(tb) and mi(t) < mi(tb) + int(MASA): amort += v / MASA
    bayar = g('L1.12.PREPAID_BAYAR', t)
    PP[t] = dict(awal=pre, bayar=bayar, amort=amort, akhir=pre + bayar - amort)
    pre = PP[t]['akhir']

# ------------------------------------------------------------------ SDM (K-50..K-58)
SD = {t: {} for t in T}
thr_b = {k: sa('L1.9.UTANG_THR', k=k) for k in K}; bon_b = {k: sa('L1.9.UTANG_BONUS', k=k) for k in K}
BULAN_THR, BULAN_BONUS = int(g('L1.9.BULAN_THR')), int(g('L1.9.BULAN_BONUS'))
def batas(id_): return g(id_) if isi(id_) else None
BAT = {pr: batas('L1.9.BATAS_' + pr) for pr in ('KES', 'JHT', 'JKK', 'JKM', 'JP')}
TAR = {pr: g('L1.9.TARIF_' + pr) for pr in ('KES', 'JHT', 'JKK', 'JKM', 'JP')}
for t in T:
    nmon = int(t[-2:])
    for k in K:
        hc = g('L1.9.HC_DASAR', k=k) + g('L1.9.HC_KHUSUS', t, k=k)
        dasar = (g('L1.9.GAJI_POKOK', k=k) + g('L1.9.TUNJANGAN', k=k)) * IUPAH[t] * (1 + SK[t]['upah'])
        gaji = hc * dasar * (1 + g('L1.9.LEMBUR_PCT', k=k))
        upah_hb = F(0)    # K-52: tiga unit BULANAN, tanpa shift tambahan
        thr = hc * dasar * g('L1.9.FAKTOR_THR', k=k) / 12
        bon = hc * dasar * g('L1.9.FAKTOR_BONUS', k=k) / 12
        prog = {pr: hc * (min(dasar, BAT[pr]) if BAT[pr] is not None else dasar) * TAR[pr] for pr in TAR}
        bpjs = sum(prog.values())
        thr_aw = thr_b[k]; thr_bayar = thr_aw + thr if nmon == BULAN_THR else F(0); thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]; bon_bayar = bon_aw + bon if nmon == BULAN_BONUS else F(0); bon_b[k] = bon_aw + bon - bon_bayar
        tot = gaji + upah_hb + thr + bon + bpjs
        ug = (gaji + upah_hb) * g('L1.9.HARI_BAYAR_GAJI') / DAYS[t]
        ub = bpjs * g('L1.9.HARI_BAYAR_BPJS') / DAYS[t]
        SD[t][k] = dict(hc=hc, dasar=dasar, gaji=gaji, upah_hb=upah_hb, thr=thr, bon=bon, prog=prog, bpjs=bpjs, tot=tot,
                        ug=ug, ub=ub, thr_aw=thr_aw, thr_bayar=thr_bayar, thr_ak=thr_b[k], bon_ak=bon_b[k], bon_bayar=bon_bayar)

# ------------------------------------------------------------------ biaya produksi (K-28..K-35)
POOL_DASAR_ID = {'listrik pabrik': 'L3.PRD80.LISTRIK_TETAP', 'air dan utilitas': 'L3.PRD80.AIR_UTILITAS',
                 'pemeliharaan bangunan': 'L3.PRD80.PEML_BANGUNAN', 'rumah tangga pabrik': 'L3.PRD80.LINGKUNGAN_LIMBAH',
                 'mutu dan sanitasi': 'L3.PRD80.MUTU_LAB', 'asuransi pabrik': 'L3.PRD80.ASURANSI_PABRIK'}
GERAK_ID = {'listrik pabrik': 'L2.E3.POOL_LISTRIK_TARIF', 'air dan utilitas': 'L2.E3.POOL_AIR_TARIF',
            'pemeliharaan mesin': 'L2.E3.POOL_PEML_MESIN_TARIF'}
POOL_TUNAI = G[3:]   # pool 4-10
PORSI_B = g('L2.E3.PORSI_BERSAMA')
CO = {t: {} for t in T}
wip_b = {p: sa('L2.E3.SALDO_WIP', p=p) for p in P}
fgv_b = {p: sa('L2.E3.SALDO_JADI', p=p) for p in P}
for t in T:
    I = IINF[t]; cap = CAP[t]; ske = SK[t]['energi']
    hgas = g('L3.PRD80.HARGA_GAS_USD') * KURS[t]
    hlis = g('L3.PRD80.HARGA_LISTRIK_BELI')
    en = {}
    for p in P:
        u = PR[t][p]['uin']
        d = {(UTAMA, GASB): u[UTAMA] * g('L3.PRD80.ENERGI_GAS_UTAMA') * BOBOT_U[(t, p)] * hgas * (1 + ske),
             (UTAMA, LISTRIK): u[UTAMA] * g('L3.PRD80.ENERGI_LISTRIK_UTAMA') * BOBOT_U[(t, p)] * hlis * I * (1 + ske),
             (PUPUK, GASB): u[PUPUK] * g('L3.PRD80.ENERGI_GAS_PUPUK') * (1 - PORSI_UTAMA[p]) * hgas * (1 + ske)}
        en[p] = dict(rinci=d, tot=sum(d.values()))
    peny_pabrik = sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == 'PABRIK') + (LS[t]['peny'] if SW['tuj'] == 'PABRIK' else 0)
    pool = {'SDM tidak langsung': SD[t]['TIDAK_LANGSUNG']['tot'] * PORSI_B, 'staf pabrik': SD[t]['STAF_PABRIK']['tot'] * PORSI_B,
            'penyusutan pabrik': peny_pabrik * PORSI_B}
    for g_, id_ in POOL_DASAR_ID.items(): pool[g_] = g(id_) * I
    pool['listrik pabrik'] *= (1 + ske)
    pool['pemeliharaan mesin'] = (g('L3.PRD80.PEML_RUTIN') + g('L3.PRD80.TA_BIAYA_BEBAN', t)) * I
    gerak = {g_: g(id_) * cap['jm_tot'] * I * ((1 + ske) if g_ == 'listrik pabrik' else 1) for g_, id_ in GERAK_ID.items()}
    gerak_tot = sum(gerak.values())
    ovh_gerak = {p: gerak_tot * cap['jm_p'][p] / cap['jm_tot'] for p in P}
    basis = {}
    for g_ in G:
        if g_ in ('SDM tidak langsung', 'staf pabrik', 'rumah tangga pabrik'): basis[g_] = cap['jo_p']
        elif g_ == 'pemeliharaan bangunan': basis[g_] = {p: g('L2.E3.LUAS_PRODUK', p=p) for p in P}
        elif g_ == 'mutu dan sanitasi': basis[g_] = {p: PR[t][p]['prod'] for p in P}
        else: basis[g_] = cap['jm_p']
    var = {g_: pool[g_] * g('L2.E3.POOL_VAR_PCT', g=g_) for g_ in G}
    tet = {g_: pool[g_] - var[g_] for g_ in G}
    serap = {g_: tet[g_] * cap['fs'] for g_ in G}
    idle = sum(tet[g_] - serap[g_] for g_ in G)
    alok = {p: {g_: (var[g_] + serap[g_]) * basis[g_][p] / sum(basis[g_].values()) for g_ in G} for p in P}
    Lg = SD[t]['LANGSUNG']
    upah = {p: Lg['tot'] * PORSI_B * cap['jo_p'][p] / cap['jo_tot'] for p in P}
    for p in P:
        bahan_m = {m: USE[t][(p, m)] * BH[t][m]['avg'] for m in M}
        bahan = sum(bahan_m.values())
        ovh_alok = sum(alok[p].values())
        ovh = ovh_alok + ovh_gerak[p]
        biaya = bahan + upah[p] + en[p]['tot'] + ovh - KREDIT[t][p]
        wip1 = biaya * g('L3.PRD80.HARI_WIP_P', p=p) / DAYS[t]
        sel = biaya + wip_b[p] - wip1
        r = PR[t][p]
        cpp = (fgv_b[p] + sel) / (r['awal'] + r['prod']) if r['awal'] + r['prod'] != 0 else F(0)
        hpp = r['jual'] * cpp; afk = r['hapus'] * cpp
        fg1 = fgv_b[p] + sel - hpp - afk
        CO[t][p] = dict(bahan=bahan, bahan_m=bahan_m, upah=upah[p], en=en[p], ovh=ovh, ovh_alok=ovh_alok, ovh_gerak=ovh_gerak[p],
                        alok=alok[p], serap_konv=upah[p] + en[p]['tot'] + ovh, kredit=KREDIT[t][p], biaya=biaya, wip0=wip_b[p], wip1=wip1,
                        sel=sel, fg0=fgv_b[p], cpp=cpp, hpp=hpp, afk=afk, fg1=fg1)
        wip_b[p] = wip1; fgv_b[p] = fg1
    CO[t]['_'] = dict(pool=pool, gerak=gerak, gerak_tot=gerak_tot, var=var, tet=tet, serap=serap, idle=idle, basis=basis,
                      peny_pabrik=peny_pabrik, hgas=hgas, hlis=hlis,
                      pool_tunai=sum(pool[g_] for g_ in POOL_TUNAI) + gerak_tot)

# ------------------------------------------------------------------ pendapatan (K-11..K-16, K-19)
REV = {t: {} for t in T}
SUB = {t: {} for t in T}
for t in T:
    sh = SK[t]['harga']
    for p in P:
        het_isi = isi('L3.PRD80.HET', p=p)
        het = g('L3.PRD80.HET', p=p)
        sub = max(F(0), CO[t][p]['cpp'] * (1 + g('L3.PRD80.MARGIN_SUBSIDI', p=p)) - het) if het_isi else F(0)
        SUB[t][p] = sub
        for c in C:
            v = VOL[(t, p, c)]
            if c == KOM:
                h = HKOM[(t, p)]; dpct = g('L3.PRD80.DISKON_VOLUME', p=p); kpct = g('L3.PRD80.KLAIM_MUTU', p=p)
            elif c == PEM:
                h = het + sub if het_isi else F(0); dpct = F(0)
                kpct = g('L3.PRD80.KOREKSI_VERIF', p=p) * sub / h if h != 0 else F(0)
            else:
                h = g('L3.PRD80.TARIF_OLAH') if p == JASA else F(0); dpct = F(0); kpct = F(0)
            kot = v * h * (1 + sh)
            pot = kot * dpct; kl = kot * kpct; ret = F(0)
            REV[t][(p, c)] = dict(v=v, h=h, kot=kot, pot=pot, kl=kl, ret=ret, neto=kot - pot - kl - ret,
                                  sub_rp=(sub * v * (1 + sh) - kl) if c == PEM else F(0))
DIST = {t: {c: sum(VOL[(t, p, c)] for p in P) * g('L3.PRD80.ONGKOS_DIST', c=c) for c in C} for t in T}

# ------------------------------------------------------------------ laporan dan lapis umum
TPPN = g('L1.13.TARIF_PPN'); PMASUK = g('L1.13.PORSI_PPN_MASUKAN'); TPPH = g('L1.13.TARIF_PPH')
PKENA = {c: g('L1.13.PORSI_KENA_PPN', c=c) for c in C}
GA_ID = {'GA_SEWA_KANTOR': 'L1.10.SEWA_KANTOR_DASAR', 'GA_UTIL_KANTOR': 'L1.10.UTIL_KANTOR_DASAR',
         'GA_KOMUNIKASI': 'L1.10.KOMUNIKASI_DASAR', 'GA_ATK': 'L1.10.ATK_DASAR', 'GA_PERJALANAN': 'L1.10.PERJALANAN_DASAR',
         'GA_PROFESIONAL': 'L1.10.PROFESIONAL_DASAR', 'GA_IZIN': 'L1.10.IZIN_DASAR', 'GA_ASURANSI': 'L1.10.ASURANSI_DASAR',
         'GA_TI': 'L1.10.TI_DASAR', 'GA_PEML_KANTOR': 'L1.10.PEML_KANTOR_DASAR', 'GA_REPRESENTASI': 'L1.10.REPRESENTASI_DASAR',
         'GA_SUMBANGAN': 'L1.10.SUMBANGAN_DASAR', 'GA_BANK': 'L1.10.BANK_DASAR', 'GA_LAIN_UMUM': 'L1.10.LAIN_UMUM_DASAR'}
FKI, FRK = FAS
R = {}
st = dict(kas=sa('L1.15.KAS'), piut={c: sa('L1.14.PIUTANG', c=c) for c in C}, ckpn={c: sa('L1.14.CKPN_SALDO', c=c) for c in C},
          akr=sa('L1.12.AKRUAL'), ub=sa('L1.14.UTANG_BAHAN'), ul=sa('L1.14.UTANG_LAIN'), imb=sa('L1.9.LIAB_IMBALAN'),
          ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'), ki=sa('L1.12.PINJAMAN', f=FKI), rk=sa('L1.12.PINJAMAN', f=FRK),
          modal=sa('L1.13.MODAL'), sl=sa('L1.13.SALDO_LABA'), oci=sa('L1.13.AKUM_OCI'),
          ug={k: sa('L1.9.UTANG_GAJI', k=k) for k in K}, ubp={k: sa('L1.9.UTANG_BPJS', k=k) for k in K},
          lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0))

def open_bs():
    piut = sum(st['piut'].values()); ck = sum(st['ckpn'].values())
    pers = (sum(sa('L2.E3.SALDO_BAHAN', m=m) for m in M) + sum(sa('L2.E3.SALDO_WIP', p=p) for p in P)
            + sum(sa('L2.E3.SALDO_JADI', p=p) for p in P) + sum(sa('L2.E3.SALDO_IKUTAN', b=b) for b in B))
    mka = piut - ck + pers + pre0 + hak0
    mkl = (st['ub'] + st['ul'] + st['akr'] + sum(sa('L1.9.UTANG_THR', k=k) for k in K) + sum(st['ug'].values())
           + sum(st['ubp'].values()) + sum(sa('L1.9.UTANG_BONUS', k=k) for k in K) + st['imb'] + st['pph'] + st['ppn']
           + sa('L1.12.PROVISI') + sa('L2.E3.SALDO_PROVISI_LAIN'))
    fa = sum(sa('L1.11.HARGA', a=a) - sa('L1.11.AKUM', a=a) + sa('L1.11.ADP', a=a) for a in A)
    aset = st['kas'] + mka + fa + sa('L1.12.ROU', l=SEWA) + ea0
    liab = mkl + st['ki'] + st['rk'] + sa('L1.12.LIAB_SEWA', l=SEWA)
    return dict(mka=mka, mkl=mkl, aset=aset, liab=liab, ek=st['modal'] + st['sl'] + st['oci'], pers=pers)
OPEN = open_bs()
prev = dict(mka=OPEN['mka'], mkl=OPEN['mkl'])

for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]; x = {}
    rev = REV[t]
    neto_c = {c: sum(rev[(p, c)]['neto'] for p in P) for c in C}
    pd_ik = sum(IK[t][b]['pdpt'] for b in B)
    pend = sum(neto_c.values()) + pd_ik
    # beban pokok (K-37)
    hpp_p = sum(CO[t][p]['hpp'] for p in P); afk = sum(CO[t][p]['afk'] for p in P); idle = CO[t]['_']['idle']
    hpp_ik = sum(IK[t][b]['hpp'] for b in B)
    depl = EA[t]['beban']; bprov = PVS[t]['tambah']
    bhak = HAK[t]['beban']; bayar_hak = HAK[t]['bayar']      # K-39b
    hpp = hpp_p + idle + afk + hpp_ik + depl + bprov + bhak
    # beban penjualan (K-40..K-44, K-90, K-15, K-19)
    vol_c = {c: sum(VOL[(t, p, c)] for p in P) for c in C}
    kirim = sum(vol_c[c] * g('L1.8.KIRIM_UNIT', c=c) for c in C)
    komisi = sum(neto_c[c] * g('L1.8.KOMISI_PCT', c=c) for c in C)
    promosi = g('L1.8.PROMOSI_DASAR') * I
    listing = sum(g('L1.8.LISTING', t, c=c) for c in C)
    dist = sum(DIST[t].values())
    bjual_ik = sum(IK[t][b]['bjual'] for b in B)
    jual_khusus = dist + bjual_ik
    piut = {c: neto_c[c] * (1 + PKENA[c] * TPPN) * g('L1.14.DSO', c=c) / D for c in C}
    ckpn = {c: piut[c] * g('L1.14.CKPN_PCT', c=c) for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == 'JUAL') + (LS[t]['peny'] if SW['tuj'] == 'JUAL' else 0)
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + jual_khusus
    # beban umum (K-45)
    ga = {k_: sum(g(id_, t, d=d_) for d_ in DEPT) * I for k_, id_ in GA_ID.items()}
    ga_tot = sum(ga.values())
    peny_umum = sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == 'UMUM') + (LS[t]['peny'] if SW['tuj'] == 'UMUM' else 0)
    imbal = g('L1.9.IMBALAN_KERJA', t)
    alok_bersama = g('L1.18.BIAYA_BERSAMA', t) * g('L1.18.PORSI_ENTITAS', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + imbal + PP[t]['amort'] + alok_bersama
    # lain-lain, keuangan
    laba_lepas = sum(FA[t][a]['laba'] for a in A)
    lain_in = g('L1.15.LAIN_LAIN', t)
    prov_beban = g('L1.12.PROVISI_BEBAN', t)
    lain = laba_lepas + lain_in - prov_beban
    ebit = pend - hpp - bj - bu + lain
    peny_fa = sum(FA[t][a]['peny'] for a in A)
    peny_tot = peny_fa + LS[t]['peny'] + depl
    bunga_ki = st['ki'] * g('L1.12.BUNGA_PCT', f=FKI) / 12
    bunga_rk = st['rk'] * g('L1.12.BUNGA_PCT', f=FRK) / 12
    pdpt_bunga = g('L1.15.PDPT_BUNGA', t)
    akresi = PVS[t]['akresi']
    keu = bunga_ki + bunga_rk + LS[t]['bunga'] + akresi - pdpt_bunga
    lsp = ebit - keu
    # PPh (K-83..K-87)
    kor = g('L1.13.KOREKSI', t)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += kor
    pkp = st['lsp_ytd'] + st['kor_ytd'] - g('L1.13.RUGI_FISKAL_AWAL')
    pph_ytd = max(F(0), pkp) * TPPH
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    lb = lsp - pph
    oci = F(0)
    # PPN (K-80..K-82)
    ppn_k = sum(neto_c[c] * PKENA[c] for c in C) * TPPN + pd_ik * TPPN
    beli_b = sum(BH[t][m]['beli_rp'] for m in M)
    pool_tunai = CO[t]['_']['pool_tunai']
    energi = sum(CO[t][p]['en']['tot'] for p in P)
    dasar_lain = ga_tot + pool_tunai + energi + kirim + promosi + listing + jual_khusus
    capex = sum(FA[t][a]['capex'] for a in A)
    belanja = EA[t]['belanja']
    ppn_m = (beli_b + dasar_lain + capex + belanja + bayar_hak) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph25 = g('L1.13.PPH25', t); pph29 = g('L1.13.BAYAR_PPH29', t)
    pph_akhir = st['pph'] + pph - pph25 - pph29
    # modal kerja (K-90..K-96)
    ub = beli_b * (1 + TPPN * PMASUK) * g('L1.14.DPO_BAHAN') / D
    ul = dasar_lain * (1 + TPPN * PMASUK) * g('L1.14.DPO_LAIN') / D
    akr = (ga_tot + pool_tunai + energi) * g('L1.12.HARI_AKRUAL') / D
    pesangon = g('L1.9.BAYAR_PESANGON', t)
    imb = st['imb'] + imbal - pesangon + g('L1.9.UKUR_ULANG', t)
    pers_b = sum(BH[t][m]['ev'] for m in M); pers_w = sum(CO[t][p]['wip1'] for p in P)
    pers_j = sum(CO[t][p]['fg1'] for p in P); pers_i = sum(IK[t][b]['ev'] for b in B)
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    prov_eng = PVS[t]['akhir']
    mka = sum(piut.values()) - sum(ckpn.values()) + pers_b + pers_w + pers_j + pers_i + HAK[t]['top1'] + PP[t]['akhir']
    mkl = ub + ul + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + prov_eng
    # arus kas (K-103)
    op = lb + peny_tot + 0 - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl'])
    hasil = sum(FA[t][a]['hasil'] for a in A)
    inv = hasil - capex - belanja
    cair = g('L1.12.CAIR', t, f=FKI); angs = g('L1.12.ANGSURAN', t, f=FKI)
    dividen = g('L1.13.DIVIDEN', t); setor_modal = g('L1.13.SETOR_MODAL', t)
    fin0 = cair - angs - LS[t]['pokok'] + setor_modal - dividen
    kas_pre = st['kas'] + op + inv + fin0
    kas_min = g('L1.12.KAS_MIN'); plafon = g('L1.12.PLAFON', f=FRK)
    if kas_pre < kas_min: rv = min(kas_min - kas_pre, plafon - st['rk'])
    else: rv = -min(kas_pre - kas_min, st['rk'])
    fin = fin0 + rv
    kas = kas_pre + rv
    # kas metode langsung (pemeriksaan independen)
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['upah_hb'] - (SD[t][k]['ug'] - st['ug'][k]) +
                  SD[t][k]['bpjs'] - (SD[t][k]['ub'] - st['ubp'][k]) + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    masuk = (sum(neto_c[c] * (1 + PKENA[c] * TPPN) for c in C) - (sum(piut.values()) - sum(st['piut'].values()))
             + pd_ik * (1 + TPPN) + hasil + pdpt_bunga + lain_in + max(F(0), rv) + cair + setor_modal)
    keluar = (beli_b * (1 + TPPN * PMASUK) - (ub - st['ub']) + dasar_lain * (1 + TPPN * PMASUK) - (ul - st['ul']) - (akr - st['akr'])
              + komisi + sdm_kas + pesangon + PP[t]['bayar'] + (capex + belanja + bayar_hak) * (1 + TPPN * PMASUK) + LS[t]['bayar']
              + bunga_ki + bunga_rk + angs + setor + pph25 + pph29 + dividen + max(F(0), -rv) + PVS[t]['real'] + alok_bersama)
    kas_langsung = st['kas'] + masuk - keluar
    # neraca (K-102)
    fa_h = sum(FA[t][a]['h'] for a in A); fa_ak = sum(FA[t][a]['ak'] for a in A); adp = sum(FA[t][a]['adp'] for a in A)
    ki = st['ki'] + cair - angs; rk = st['rk'] + rv
    sl = st['sl'] + lb - dividen
    akum_oci = st['oci'] + oci
    modal = st['modal'] + setor_modal
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + EA[t]['ea1']
    liab = mkl + ki + rk + LS[t]['liab']
    ek = modal + sl + akum_oci
    R[t] = dict(rev=rev, neto_c=neto_c, pd_ik=pd_ik, pend=pend, hpp_p=hpp_p, idle=idle, afk=afk, hpp_ik=hpp_ik, depl=depl, bhak=bhak, bayar_hak=bayar_hak, hak1=HAK[t]['top1'],
                serap_konv=sum(CO[t][p]['serap_konv'] for p in P),
                bprov=bprov, hpp=hpp, vol_c=vol_c, kirim=kirim, komisi=komisi, promosi=promosi, listing=listing, dist=dist,
                bjual_ik=bjual_ik, jual_khusus=jual_khusus, piut=piut, ckpn=ckpn, ckpn0=sum(st['ckpn'].values()),
                piut0=sum(st['piut'].values()), bck=bck, peny_jual=peny_jual, bj=bj, ga=ga, ga_tot=ga_tot, peny_umum=peny_umum,
                imbal=imbal, bu=bu, laba_lepas=laba_lepas, lain_in=lain_in, lain=lain, ebit=ebit, peny_fa=peny_fa,
                peny_tot=peny_tot, ebitda=ebit + peny_tot, bunga_ki=bunga_ki, bunga_rk=bunga_rk, pdpt_bunga=pdpt_bunga,
                akresi=akresi, keu=keu, lsp=lsp, kor=kor, pkp=pkp, pph_ytd=pph_ytd, pph=pph, lb=lb, oci=oci, ppn_k=ppn_k,
                beli_b=beli_b, pool_tunai=pool_tunai, energi=energi, dasar_lain=dasar_lain, capex=capex, belanja=belanja,
                ppn_m=ppn_m, setor=setor, ppn_awal=st['ppn'], ppn_akhir=ppn_akhir, pph25=pph25, pph29=pph29,
                pph_awal=st['pph'], pph_akhir=pph_akhir, ub=ub, ul=ul, akr=akr, imb=imb, pesangon=pesangon,
                pers_b=pers_b, pers_w=pers_w, pers_j=pers_j, pers_i=pers_i, thr=thr, bon=bon, ug=ug, ubp=ubp, prov_eng=prov_eng,
                mka=mka, mkl=mkl, mka0=prev['mka'], mkl0=prev['mkl'], op=op, hasil=hasil, inv=inv, angs=angs, dividen=dividen,
                fin0=fin0, kas_pre=kas_pre, rv=rv, fin=fin, kas0=st['kas'], kas=kas, kas_langsung=kas_langsung,
                fa_h=fa_h, fa_ak=fa_ak, adp=adp, ki=ki, rk=rk, sl=sl, sl0=st['sl'], modal=modal, akum_oci=akum_oci,
                aset=aset, liab=liab, ek=ek, rou=LS[t]['rou'], liab_sewa=LS[t]['liab'], prepaid=PP[t]['akhir'],
                ki0=st['ki'], rk0=st['rk'], imb0=st['imb'], akr0=st['akr'], ub0=st['ub'], ul0=st['ul'], ea1=EA[t]['ea1'])
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, ki=ki, rk=rk, sl=sl,
              modal=modal, oci=akum_oci, ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K})
    prev = dict(mka=mka, mkl=mkl)

# ------------------------------------------------------------------ pemeriksaan sendiri
def periksa():
    out = [('2026-12', 'neraca pembuka aset - liab - ekuitas', OPEN['aset'] - OPEN['liab'] - OPEN['ek']),
           ('2026-12', 'tb_awal berjumlah nol', sum(TB0.values()))]
    for t in T:
        x = R[t]; c_ = CO[t]['_']
        out.append((t, 'aset - liab - ekuitas', x['aset'] - x['liab'] - x['ek']))
        out.append((t, 'kas tidak langsung - kas langsung', x['kas'] - x['kas_langsung']))
        out.append((t, 'kas awal + arus kas bersih - kas akhir', x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']))
        for p in P:
            r = PR[t][p]
            out.append((t, f'mutasi barang jadi unit {p}', r['awal'] + r['prod'] - r['jual'] - r['hapus'] - r['akhir']))
            c = CO[t][p]
            out.append((t, f'mutasi barang jadi Rp {p}', c['fg0'] + c['sel'] - c['hpp'] - c['afk'] - c['fg1']))
            out.append((t, f'mutasi WIP {p}', c['wip0'] + c['biaya'] - c['sel'] - c['wip1']))
        for m in M:
            h = BH[t][m]
            out.append((t, f'mutasi bahan Rp {m}', h['sv'] + h['beli_rp'] - h['use_rp'] - h['ev']))
            out.append((t, f'biaya bahan produk = pemakaian {m}', sum(CO[t][p]['bahan_m'][m] for p in P) - h['use_rp']))
        for b in B:
            k = IK[t][b]
            out.append((t, f'mutasi ikutan Rp {b}', k['sv'] + k['masuk'] - k['hpp'] - k['ev']))
        e = EA[t]
        out.append((t, 'aset engine = komponen', e['ea1'] - e['kat1'] - e['ta1']))
        h_ = HAK[t]
        out.append((t, 'mutasi hak ambil-atau-bayar', h_['top0'] + h_['bayar'] - h_['hangus'] - h_['pakai_hak'] - h_['top1']))
        out.append((t, 'mutasi PPN', x['ppn_awal'] + x['ppn_k'] - x['ppn_m'] - x['setor'] - x['ppn_akhir']))
        out.append((t, 'mutasi PPh', x['pph_awal'] + x['pph'] - x['pph25'] - x['pph29'] - x['pph_akhir']))
        out.append((t, 'mutasi provisi engine', PVS[t]['awal'] + PVS[t]['tambah'] + PVS[t]['akresi'] - PVS[t]['real'] - PVS[t]['akhir']))
        out.append((t, 'kredit ikutan - nilai masuk persediaan ikutan', sum(KREDIT[t].values()) - sum(IK[t][b]['masuk'] for b in B)))
        out.append((t, 'pool dasar - (alokasi + menganggur)', sum(c_['pool'].values()) - sum(CO[t][p]['ovh_alok'] for p in P) - c_['idle']))
        out.append((t, 'gerak - alokasi gerak', c_['gerak_tot'] - sum(CO[t][p]['ovh_gerak'] for p in P)))
        out.append((t, 'SDM langsung - upah produk', SD[t]['LANGSUNG']['tot'] - sum(CO[t][p]['upah'] for p in P)))
        out.append((t, 'bobot: jumlah ton masuk x bobot - jumlah ton masuk', sum(PR[t][p]['inp'] * BOBOT[(t, p)] for p in P if GAB[p]) - RSV[t]['ton']))
    return out

if __name__ == '__main__':
    for t in T:
        x = R[t]; cap = CAP[t]
        print('==', t, 'umpan', float(UMPAN_OLAH[t]), 'util', {s: round(float(cap['util'][s]), 4) for s in S}, 'fs', float(cap['fs']))
        print(' prod', {p: round(float(PR[t][p]['prod'])) for p in P})
        print(' bobot', {p: round(float(BOBOT[(t, p)]), 4) for p in P})
        print(' cpp', {p: round(float(CO[t][p]['cpp'])) for p in P}, 'sub', {p: round(float(SUB[t][p])) for p in P})
        print(' gas', round(float(BH[t][GAS]['use'])), 'top', round(float(HAK[t]['bayar'])), 'beban eng', round(float(EA[t]['beban'])))
        print(' pend', rnd(x['pend']), 'hpp', rnd(x['hpp']), 'idle', rnd(x['idle']), 'bj', rnd(x['bj']), 'bu', rnd(x['bu']),
              'ebit', rnd(x['ebit']), 'lb', rnd(x['lb']))
        print(' kas', rnd(x['kas']), 'op', rnd(x['op']), 'inv', rnd(x['inv']), 'rv', rnd(x['rv']), 'ppn', rnd(x['ppn_akhir']),
              'pph', rnd(x['pph_akhir']), 'aset', rnd(x['aset']), 'liab+ek', rnd(x['liab'] + x['ek']))
    bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
    print('periksa: selisih tidak nol =', bad)
