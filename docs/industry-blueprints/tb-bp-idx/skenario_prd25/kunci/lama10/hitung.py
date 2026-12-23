# Hitung tangan KUNCI PRD-25 (penyusun kunci), langsung dari KEBIJAKAN.md PRD-25 dan masukan/ yang sudah ditetapkan.
# Tidak membaca registry, mesin, paket, tertutup, atau keluaran mesin. Presisi penuh (Fraction); pembulatan hanya saat menulis.
import csv, math
from fractions import Fraction as F

OUT = '/home/claude/backtest/PRD-25'
MAS = OUT + '/masukan'

# ------------------------------------------------------------------ baca masukan
def rd(path): return list(csv.DictReader(open(path, encoding='utf-8')))
PER = rd(MAS + '/periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ANG = rd(MAS + '/anggota.csv')
def mem(d): return [r['anggota'] for r in ANG if r['dimensi'] == d]
P, C, S, M, J, G, K, A, FAS = mem('p'), mem('c'), mem('s'), mem('m'), mem('j'), mem('g'), mem('k'), mem('a'), mem('f')
DEPT = mem('d')[0]; SEWA = mem('l')[0]
ATTR = {}
for r in ANG:
    for kv in filter(None, r['atribut'].split(';')):
        k_, v_ = kv.split('=', 1); ATTR[(r['dimensi'], r['anggota'], k_)] = v_

ISI = {}
for r in rd(MAS + '/isian.csv'):
    ISI.setdefault((r['id'], r['indeks']), {})[r['periode']] = r['nilai']
def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())
def raw(id_, idx='', t=None):
    d = ISI.get((id_, idx))
    if not d: return None
    if t is not None and t in d: return d[t]
    return d.get('*')
def g(id_, idx='', t=None):
    v = raw(id_, idx, t)
    return F(0) if v in (None, '') else F(v)
def gs(id_, idx='', t=None):
    v = raw(id_, idx, t); return '' if v is None else v
def ada(id_, idx='', t=None): return raw(id_, idx, t) not in (None, '')

SA = {}
for r in rd(MAS + '/saldo_awal.csv'): SA[(r['id'], r['indeks'])] = F(r['nilai'])
def sa(id_, idx=''): return SA.get((id_, idx), F(0))
TB0 = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}

def ti(t): return T.index(t)
def nxt(t): i = ti(t); return T[i + 1] if i + 1 < len(T) else t      # K-03
def mi(ym): y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())
def fmt(x, d=2):
    s = f"{float(F(x)):,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')

# ------------------------------------------------------------------ indeks dan skenario (K-05, K-07, K-08)
HK = {t: DAYS[t] - g('L1.1.HARI_LIBUR', '', t) for t in T}
IINF, IUPAH = {}, {}
a_, b_ = F(1), F(1)
for t in T:
    a_ *= 1 + g('L1.1.INFLASI', '', t); b_ *= 1 + g('L1.1.NAIK_UPAH', '', t); IINF[t] = a_; IUPAH[t] = b_
SKV, SKH, SKB, SKE, SKU = {}, {}, {}, {}, {}
for t in T:
    SKV[t] = 1 + g('L1.17.SKEN_VOL', '', t); SKH[t] = 1 + g('L1.17.SKEN_HARGA', '', t); SKB[t] = 1 + g('L1.17.SKEN_BAHAN', '', t)
    SKE[t] = 1 + g('L1.17.SKEN_ENERGI', '', t); SKU[t] = 1 + g('L1.17.SKEN_UPAH', '', t)

# ------------------------------------------------------------------ penjualan (K-10..K-14)
VOL = {t: {(p, c): g('L2.E2.VOL_JUAL', ix(p=p, c=c), t) * SKV[t] for p in P for c in C} for t in T}
JUAL = {t: {p: sum(VOL[t][(p, c)] for c in C) for p in P} for t in T}
REV = {t: {} for t in T}
for t in T:
    for p in P:
        for c in C:
            v = VOL[t][(p, c)]
            h = g('L3.PRD25.HARGA_DAFTAR', ix(p=p, c=c), t) * SKH[t]
            kot = v * h
            pot = kot * g('L3.PRD25.DISKON_KANAL', ix(c=c), t)
            kl = kot * g('L2.E2.KLAIM_PCT', ix(p=p, c=c), t)
            ret = g('L3.PRD25.RETUR_KANAL', ix(p=p, c=c), t) * (kot - pot)
            REV[t][(p, c)] = dict(v=v, h=h, kot=kot, pot=pot, kl=kl, ret=ret, neto=kot - pot - kl - ret)

# ------------------------------------------------------------------ rute, reject, rencana barang jadi (K-21, K-21a, K-23)
LEWAT = {(p, s): gs('L2.E2.TIDAK_LEWAT', ix(p=p, s=s)) != 'YA' for p in P for s in S}
REJ = {(p, s): g('L3.PRD25.REJECT_STASIUN', ix(p=p, s=s)) for p in P for s in S}
def hilir(p, s):
    f = F(1)
    for s2 in S[S.index(s):]:
        if LEWAT[(p, s2)]: f *= 1 - REJ[(p, s2)]
    return f
PR = {t: {} for t in T}
for p in P:
    awal = sa('L2.E2.STOK_JADI_UNIT', ix(p=p))
    for t in T:
        hari_fg = g('L3.PRD25.HARI_FG', ix(p=p), t)
        target = JUAL[nxt(t)][p] * hari_fg / DAYS[t]
        hapus = awal * g('L3.PRD25.HAPUS_PCT', ix(p=p), t)
        prod = max(F(0), JUAL[t][p] + target + hapus - awal)
        akhir = awal + prod - JUAL[t][p] - hapus
        uin = {s: (prod / hilir(p, s) if LEWAT[(p, s)] else F(0)) for s in S}
        uout = {s: (uin[s] * (1 - REJ[(p, s)]) if LEWAT[(p, s)] else F(0)) for s in S}
        inp = prod / hilir(p, S[0])
        PR[t][p] = dict(awal=awal, jual=JUAL[t][p], target=target, hapus=hapus, prod=prod, akhir=akhir,
                        uin=uin, uout=uout, inp=inp, reject=inp - prod)
        awal = akhir

# ------------------------------------------------------------------ kapasitas, jam, shift tambahan (K-20, K-22, K-22a)
CAP = {t: {} for t in T}
for t in T:
    kotor, henti, avail, jam1 = {}, {}, {}, {}
    for s in S:
        lini = g('L3.PRD25.LINI_L3', ix(s=s), t); sh = g('L3.PRD25.SHIFT_L3', ix(s=s), t); js = g('L3.PRD25.JAM_SHIFT_L3', ix(s=s), t)
        kotor[s] = HK[t] * sh * js * lini
        setup = g('L3.PRD25.SETUP_JAM', ix(s=s), t) * g('L3.PRD25.SETUP_KALI', ix(s=s), t)
        henti[s] = g('L3.PRD25.HENTI_LAIN_PCT', ix(s=s), t) + (setup / kotor[s] if kotor[s] else F(0))
        avail[s] = kotor[s] * (1 - henti[s])
        jam1[s] = HK[t] * js * lini * (1 - henti[s])
    JMU = {(p, s): g('L3.PRD25.JAM_MESIN_STD', ix(p=p, s=s), t) for p in P for s in S}
    JOU = {(p, s): g('L3.PRD25.JAM_ORANG_STD', ix(p=p, s=s), t) for p in P for s in S}
    jm_ps = {(p, s): PR[t][p]['uin'][s] * JMU[(p, s)] for p in P for s in S}
    jo_ps = {(p, s): PR[t][p]['uin'][s] * JOU[(p, s)] for p in P for s in S}
    jm_s = {s: sum(jm_ps[(p, s)] for p in P) for s in S}
    jo_s = {s: sum(jo_ps[(p, s)] for p in P) for s in S}
    util = {s: (jm_s[s] / avail[s] if avail[s] else F(0)) for s in S}
    umax = max(util.values())
    kapn = g('L3.PRD25.UTIL_NORMAL', '', t)
    fs = min(F(1), umax / kapn)
    jm_p = {p: sum(jm_ps[(p, s)] for s in S) for p in P}
    jo_p = {p: sum(jo_ps[(p, s)] for s in S) for p in P}
    shift, bshift, kurang = {}, {}, {}
    for s in S:
        cad = g('L2.E2.SHIFT_CADANGAN', ix(s=s), t)
        kurang[s] = max(F(0), jm_s[s] - avail[s])
        if cad > 0 and jam1[s] > 0:
            n = kurang[s] / jam1[s]
            shift[s] = min(cad, F(math.ceil(n)))
        else:
            shift[s] = F(0)
        bshift[s] = shift[s] * g('L2.E2.BIAYA_SHIFT_DASAR', ix(s=s), t) * IUPAH[t] * SKU[t]
    shift_p = {p: sum((bshift[s] * jm_ps[(p, s)] / jm_s[s]) if jm_s[s] else F(0) for s in S) for p in P}
    CAP[t] = dict(kotor=kotor, henti=henti, avail=avail, jam1=jam1, jm_ps=jm_ps, jo_ps=jo_ps, jm_s=jm_s, jo_s=jo_s, util=util,
                  umax=umax, kapn=kapn, fs=fs, jm_p=jm_p, jo_p=jo_p, shift=shift, bshift=bshift, kurang=kurang, shift_p=shift_p,
                  jm_tot=sum(jm_p.values()), jo_tot=sum(jo_p.values()))

# ------------------------------------------------------------------ resep (K-24) dan pemakaian (K-25)
def resep(p, m, t):
    if m == 'bahan baku bulk':
        ren = g('L3.PRD25.RENDEMEN_BULK', ix(p=p), t)
        return (g('L3.PRD25.TAKARAN_ISI', ix(p=p), t) * (1 + g('L3.PRD25.OVERFILL', ix(p=p), t)) / ren) if ren else F(0)
    if m == 'noodle sabun': return g('L3.PRD25.NOODLE_PCS', ix(p=p), t)
    if m == 'pewangi dan aktif': return g('L3.PRD25.PEWANGI_PCS', ix(p=p), t)
    if m == 'kemasan primer': return g('L3.PRD25.KEMASAN_PCS', ix(p=p), t)
    if m == 'label': return g('L3.PRD25.LABEL_PCS', ix(p=p), t)
    if m == 'karton':
        k_ = g('L3.PRD25.PCS_PER_KARTON', ix(p=p), t); return 1 / k_ if k_ else F(0)
    return F(0)
BASIS_PAKAI = {m: (gs('L2.E2.BASIS_PAKAI', ix(m=m)) or 'MASUK') for m in M}
def pakai(t, p, m):
    r = PR[t][p]; b = BASIS_PAKAI[m]
    if b == 'BAGUS': q = r['prod'] * resep(p, m, t)
    elif b == 'PROSES': q = F(0)      # tidak ada stasiun titik pakai di paket ini
    else: q = r['inp'] * resep(p, m, t) * (1 - g('L3.PRD25.REWORK_L3', ix(p=p), t))
    return q * (1 + g('L3.PRD25.SELISIH_PAKAI_STD', ix(m=m), t))
USE = {t: {(p, m): pakai(t, p, m) for p in P for m in M} for t in T}

# ------------------------------------------------------------------ harga landed, pembelian, rata-rata (K-26, K-27)
def landed(m, t):
    su = g('L3.PRD25.SUSUT_TERIMA', ix(m=m), t)
    if su == 1: return F(0)
    return (g('L3.PRD25.HARGA_PO', ix(m=m), t) * (1 - g('L3.PRD25.POTONGAN_LOT', ix(m=m), t)) + g('L3.PRD25.ONGKOS_ANGKUT', ix(m=m), t)) / (1 - su)
BH = {t: {} for t in T}
for m in M:
    sq, sv = sa('L2.E2.STOK_UNIT', ix(m=m)), sa('L2.E2.SALDO_BAHAN', ix(m=m))
    for t in T:
        use = sum(USE[t][(p, m)] for p in P)
        use_n = sum(USE[nxt(t)][(p, m)] for p in P)
        target = use_n * g('L3.PRD25.HARI_STOK', ix(m=m), t) / DAYS[t]
        beli = max(F(0), use + target - sq)
        lnd = landed(m, t)
        h = (lnd + g('L2.E2.HARGA_USD', ix(m=m), t) * g('L1.1.KURS', '', t)) * SKB[t]
        beli_rp = beli * h
        avg = (sv + beli_rp) / (sq + beli) if (sq + beli) else F(0)
        use_rp = use * avg
        BH[t][m] = dict(sq=sq, sv=sv, use=use, use_n=use_n, target=target, beli=beli, landed=lnd, h=h, beli_rp=beli_rp,
                        avg=avg, use_rp=use_rp, eq=sq + beli - use, ev=sv + beli_rp - use_rp)
        sq, sv = sq + beli - use, sv + beli_rp - use_rp

# ------------------------------------------------------------------ aset tetap (K-60..K-63), sewa (K-64), prepaid (K-65)
AS = {}
for a in A:
    AS[a] = dict(tuj=gs('L1.11.TUJUAN', ix(a=a)) or ATTR.get(('a', a, 'L1.11.TUJUAN'), ''), umur=g('L1.11.UMUR', ix(a=a)),
                 sisa=g('L1.11.NILAI_SISA', ix(a=a)), tgl=gs('L1.11.TGL', ix(a=a)) or None,
                 h0=sa('L1.11.HARGA', ix(a=a)), ak0=sa('L1.11.AKUM', ix(a=a)), adp0=sa('L1.11.ADP', ix(a=a)),
                 siap=gs('L1.11.BULAN_SIAP', ix(a=a)) or None, lepas=gs('L1.11.BULAN_LEPAS', ix(a=a)) or None)
    assert AS[a]['h0'] == g('L1.11.HARGA_AWAL', ix(a=a)) and AS[a]['ak0'] == g('L1.11.AKUM_AWAL', ix(a=a)), a
FA = {t: {} for t in T}
for a in A:
    d0 = AS[a]; harga, akum, adp = d0['h0'], d0['ak0'], d0['adp0']
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=g('L1.11.CAPEX', ix(a=a), t),
                 peny=F(0), lepas_h=F(0), lepas_ak=F(0), hasil=F(0), laba=F(0), pindah=F(0))
        adp += d['capex']
        if d0['siap'] == t:
            d['pindah'] = adp; harga += adp; adp = F(0)
        if d0['lepas'] == t:
            d['hasil'] = g('L1.11.HASIL_JUAL', ix(a=a), t)
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum)
            harga, akum = F(0), F(0)
        else:
            start = d0['tgl'] or d0['siap']
            if harga > 0 and start and mi(t) >= mi(start) and mi(t) < mi(start) + int(d0['umur']):
                d['peny'] = (harga - d0['sisa']) / d0['umur']; akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=d0['tuj'])
        FA[t][a] = d
# CAPEX hanya pada bulan diisi (tidak ada nilai '*'); sederhanakan pembacaan
for a in A:
    for t in T:
        assert FA[t][a]['capex'] == F(ISI.get(('L1.11.CAPEX', ix(a=a)), {}).get(t, 0) or 0)

LIX = ix(l=SEWA)
SW_MULAI, SW_MASA, SW_DISK = gs('L1.12.MULAI_SEWA', LIX), int(g('L1.12.MASA_SEWA', LIX)), g('L1.12.DISKONTO', LIX)
SW_TUJ = gs('L1.12.TUJUAN_SEWA', LIX)
SW_BAYAR = g('L1.12.BAYAR_SEWA', LIX, SW_MULAI)
r_ = SW_DISK / 12
PV = SW_BAYAR * (1 - (1 + r_) ** (-SW_MASA)) / r_ * (1 + r_)
LS = {}
liab, rou = sa('L1.12.LIAB_SEWA', LIX), sa('L1.12.ROU', LIX)
for t in T:
    d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0))
    if mi(t) >= mi(SW_MULAI) and mi(t) < mi(SW_MULAI) + SW_MASA:
        if t == SW_MULAI:
            d['tambah'] = PV; liab += PV; rou += PV
        else:
            d['bunga'] = liab * r_; liab += d['bunga']
        d['bayar'] = g('L1.12.BAYAR_SEWA', LIX, t); liab -= d['bayar']
        d['peny'] = PV / SW_MASA; rou -= d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
    LS[t] = d

PP = {}
pre0 = sa('L1.12.PREPAID_SALDO'); pre = pre0
MM = g('L1.12.MASA_MANFAAT'); SISA_AW = g('L1.12.SISA_MASA_AWAL')
n_awal = SISA_AW if SISA_AW else MM
cic_awal = pre0 / n_awal if n_awal else F(0)
sisa_awal = pre0
PBAYAR = {t: g('L1.12.PREPAID_BAYAR', '', t) if t in ISI.get(('L1.12.PREPAID_BAYAR', ''), {}) else F(0) for t in T}
for t in T:
    am_aw = min(cic_awal, sisa_awal); sisa_awal -= am_aw
    am_baru = sum(PBAYAR[tb] / MM for tb in T if mi(tb) <= mi(t) < mi(tb) + int(MM))
    amort = am_aw + am_baru
    PP[t] = dict(awal=pre, bayar=PBAYAR[t], amort=amort, am_aw=am_aw, am_baru=am_baru, akhir=pre + PBAYAR[t] - amort)
    pre = PP[t]['akhir']

# ------------------------------------------------------------------ upah variabel engine (K-33 butir 1, K-52 angka 1)
BASIS_UPAH = {s: gs('L3.PRD25.BASIS_UPAH_L3', ix(s=s)) or ATTR.get(('s', s, 'L3.PRD25.BASIS_UPAH_L3'), 'BULANAN') for s in S}
UV = {t: {} for t in T}
for t in T:
    tj = g('L1.9.TARIF_JAM_HARIAN', '', t)
    for p in P:
        jam_part = sum(CAP[t]['jo_ps'][(p, s)] for s in S if BASIS_UPAH[s] == 'JAM') * tj
        bor_part = F(0)
        for s in S:
            if BASIS_UPAH[s] == 'BORONG':
                tarif = g('L2.E2.TARIF_BORONG_PRODUK', ix(p=p, s=s), t) if ada('L2.E2.TARIF_BORONG_PRODUK', ix(p=p, s=s), t) \
                    else g('L3.PRD25.TARIF_BORONG_L3', ix(s=s), t)
                bor_part += PR[t][p]['uout'][s] * tarif
        UV[t][p] = dict(jam=jam_part * IUPAH[t] * SKU[t], bor=bor_part * IUPAH[t] * SKU[t])
        UV[t][p]['tot'] = UV[t][p]['jam'] + UV[t][p]['bor']

# ------------------------------------------------------------------ SDM (K-50..K-58)
SD = {t: {} for t in T}
thr_b = {k: sa('L1.9.UTANG_THR', ix(k=k)) for k in K}; bon_b = {k: sa('L1.9.UTANG_BONUS', ix(k=k)) for k in K}
BULAN_THR = int(g('L1.9.BULAN_THR')); BULAN_BONUS = int(g('L1.9.BULAN_BONUS'))
def batas(id_, dasar):
    return min(dasar, g(id_)) if ada(id_) else dasar
for t in T:
    nmon = int(t[-2:])
    for k in K:
        kk = ix(k=k)
        hc = g('L1.9.HC_DASAR', kk, t) + g('L1.9.HC_KHUSUS', kk, t)
        dasar = (g('L1.9.GAJI_POKOK', kk, t) + g('L1.9.TUNJANGAN', kk, t)) * IUPAH[t] * SKU[t]
        gaji = hc * dasar * (1 + g('L1.9.LEMBUR_PCT', kk, t))
        uv = shiftc = F(0)
        if k == 'LANGSUNG':
            uv = sum(UV[t][p]['tot'] for p in P)
            shiftc = sum(CAP[t]['bshift'].values())
        harian = uv + shiftc
        thr = hc * dasar * g('L1.9.FAKTOR_THR', kk, t) / 12
        bon = hc * dasar * g('L1.9.FAKTOR_BONUS', kk, t) / 12
        kes = hc * batas('L1.9.BATAS_KES', dasar) * g('L1.9.TARIF_KES')
        jht = hc * batas('L1.9.BATAS_JHT', dasar) * g('L1.9.TARIF_JHT')
        jkk = hc * batas('L1.9.BATAS_JKK', dasar) * g('L1.9.TARIF_JKK')
        jkm = hc * batas('L1.9.BATAS_JKM', dasar) * g('L1.9.TARIF_JKM')
        jp = hc * batas('L1.9.BATAS_JP', dasar) * g('L1.9.TARIF_JP')
        bpjs = kes + jht + jkk + jkm + jp
        thr_aw = thr_b[k]; thr_bayar = thr_aw + thr if nmon == BULAN_THR else F(0); thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]; bon_bayar = bon_aw + bon if nmon == BULAN_BONUS else F(0); bon_b[k] = bon_aw + bon - bon_bayar
        tot = gaji + harian + thr + bon + bpjs
        ug = (gaji + harian) * g('L1.9.HARI_BAYAR_GAJI') / DAYS[t]
        ub = bpjs * g('L1.9.HARI_BAYAR_BPJS') / DAYS[t]
        SD[t][k] = dict(hc=hc, dasar=dasar, gaji=gaji, uv=uv, shiftc=shiftc, harian=harian, thr=thr, bon=bon, kes=kes, jht=jht,
                        jkk=jkk, jkm=jkm, jp=jp, bpjs=bpjs, tot=tot, ug=ug, ub=ub, thr_aw=thr_aw, thr_bayar=thr_bayar,
                        thr_ak=thr_b[k], bon_ak=bon_b[k], bon_bayar=bon_bayar)

# ------------------------------------------------------------------ energi, pool, biaya produk (K-28..K-35)
POOL_ID = {'listrik pabrik': 'L2.E2.POOL_LISTRIK_DASAR', 'air dan utilitas': 'L2.E2.POOL_AIR_DASAR',
           'pemeliharaan mesin': 'L2.E2.POOL_PEML_MESIN_DASAR', 'pemeliharaan bangunan': 'L2.E2.POOL_PEML_BANG_DASAR',
           'rumah tangga pabrik': 'L2.E2.POOL_RT_PABRIK_DASAR', 'mutu dan sanitasi': 'L2.E2.POOL_MUTU_DASAR',
           'asuransi pabrik': 'L2.E2.POOL_ASURANSI_PABRIK_DASAR'}
TARIF_ID = {'listrik pabrik': 'L2.E2.POOL_LISTRIK_TARIF', 'air dan utilitas': 'L2.E2.POOL_AIR_TARIF',
            'pemeliharaan mesin': 'L2.E2.POOL_PEML_MESIN_TARIF'}
BASIS_POOL = {'SDM tidak langsung': 'JO', 'staf pabrik': 'JO', 'penyusutan pabrik': 'JM', 'listrik pabrik': 'JM',
              'air dan utilitas': 'JM', 'pemeliharaan mesin': 'JM', 'pemeliharaan bangunan': 'LUAS',
              'rumah tangga pabrik': 'JO', 'mutu dan sanitasi': 'VOL', 'asuransi pabrik': 'JM'}
CO = {t: {} for t in T}
wip_b = {p: sa('L2.E2.SALDO_WIP', ix(p=p)) for p in P}
fgv_b = {p: sa('L2.E2.SALDO_JADI', ix(p=p)) for p in P}
for t in T:
    I = IINF[t]; cap = CAP[t]; PB = g('L2.E2.PORSI_BERSAMA', '', t)
    en = {}
    for p in P:
        tot = F(0); rinc = {}
        for j in J:
            hj = g('L3.PRD25.HARGA_ENERGI_L3', ix(j=j), t) * I * SKE[t]
            v = sum(PR[t][p]['uout'][s] * g('L3.PRD25.ENERGI_STD', ix(p=p, s=s, j=j), t) for s in S) * hj
            rinc[j] = v; tot += v
        en[p] = dict(rinc=rinc, tot=tot)
    peny_pabrik = (sum(FA[t][a]['peny'] for a in A if FA[t][a]['tuj'] == 'PABRIK') + (LS[t]['peny'] if SW_TUJ == 'PABRIK' else 0)) * PB
    pool = {'SDM tidak langsung': SD[t]['TIDAK_LANGSUNG']['tot'] * PB, 'staf pabrik': SD[t]['STAF_PABRIK']['tot'] * PB,
            'penyusutan pabrik': peny_pabrik}
    for g_, id_ in POOL_ID.items():
        pool[g_] = g(id_, '', t) * I * (SKE[t] if g_ == 'listrik pabrik' else 1)
    gerak = {}
    for g_, id_ in TARIF_ID.items():
        gerak[g_] = g(id_, '', t) * cap['jm_tot'] * I * (SKE[t] if g_ == 'listrik pabrik' else 1)
    basis = {}
    for g_ in G:
        b = BASIS_POOL[g_]
        if b == 'JO': basis[g_] = cap['jo_p']
        elif b == 'JM': basis[g_] = cap['jm_p']
        elif b == 'LUAS': basis[g_] = {p: g('L2.E2.LUAS_PRODUK', ix(p=p), t) for p in P}
        else: basis[g_] = {p: PR[t][p]['prod'] for p in P}
    var = {g_: pool[g_] * g('L3.PRD25.POOL_VAR_L3', ix(g=g_), t) for g_ in G}
    tet = {g_: pool[g_] - var[g_] for g_ in G}
    serap = {g_: tet[g_] * cap['fs'] for g_ in G}
    idle = sum(tet[g_] - serap[g_] for g_ in G)
    for g_ in G:
        if sum(basis[g_].values()) == 0: idle += var[g_] + serap[g_]
    alok = {p: {g_: ((var[g_] + serap[g_]) * basis[g_][p] / sum(basis[g_].values())) if sum(basis[g_].values()) else F(0)
                for g_ in G} for p in P}
    gerak_p = {p: (sum(gerak.values()) * cap['jm_p'][p] / cap['jm_tot']) if cap['jm_tot'] else F(0) for p in P}
    # upah langsung (K-33)
    Lk = SD[t]['LANGSUNG']
    langsung = Lk['tot'] * PB
    uv_tot = sum(UV[t][p]['tot'] for p in P); sh_tot = sum(cap['bshift'].values())
    sisa = langsung - (uv_tot + sh_tot)
    upah = {}
    for p in P:
        b3 = sisa * cap['jo_p'][p] / cap['jo_tot']
        upah[p] = dict(b1=UV[t][p]['tot'], b2=cap['shift_p'][p], b3=b3, tot=UV[t][p]['tot'] + cap['shift_p'][p] + b3)
    for p in P:
        bahan = sum(USE[t][(p, m)] * BH[t][m]['avg'] for m in M)
        ovh_alok = sum(alok[p].values())
        ovh = ovh_alok + gerak_p[p]
        biaya = bahan + upah[p]['tot'] + en[p]['tot'] + ovh
        wip1 = biaya * g('L3.PRD25.HARI_BDP', ix(p=p), t) / DAYS[t]
        sel = biaya + wip_b[p] - wip1
        r = PR[t][p]
        den = r['awal'] + r['prod']
        cpp = (fgv_b[p] + sel) / den if den else F(0)
        hpp = r['jual'] * cpp; afk = r['hapus'] * cpp
        fg1 = fgv_b[p] + sel - hpp - afk
        CO[t][p] = dict(bahan=bahan, upah=upah[p], en=en[p], ovh=ovh, ovh_alok=ovh_alok, gerak=gerak_p[p], alok=alok[p], biaya=biaya,
                        wip0=wip_b[p], wip1=wip1, sel=sel, fg0=fgv_b[p], cpp=cpp, hpp=hpp, afk=afk, fg1=fg1)
        wip_b[p] = wip1; fgv_b[p] = fg1
    CO[t]['_'] = dict(pool=pool, gerak=gerak, var=var, tet=tet, serap=serap, idle=idle, basis=basis, sisa=sisa, langsung=langsung,
                      uv_tot=uv_tot, sh_tot=sh_tot, peny_pabrik=peny_pabrik,
                      ovh_tunai=sum(pool[g_] for g_ in POOL_ID) + sum(gerak.values()))

# ------------------------------------------------------------------ laporan, pajak, kas (K-40..K-103)
GA_IDS = ['L1.10.SEWA_KANTOR_DASAR', 'L1.10.UTIL_KANTOR_DASAR', 'L1.10.KOMUNIKASI_DASAR', 'L1.10.ATK_DASAR', 'L1.10.PERJALANAN_DASAR',
          'L1.10.PROFESIONAL_DASAR', 'L1.10.IZIN_DASAR', 'L1.10.ASURANSI_DASAR', 'L1.10.TI_DASAR', 'L1.10.PEML_KANTOR_DASAR',
          'L1.10.REPRESENTASI_DASAR', 'L1.10.SUMBANGAN_DASAR', 'L1.10.BANK_DASAR', 'L1.10.LAIN_UMUM_DASAR']
TPPN = g('L1.13.TARIF_PPN'); PMASUK = g('L1.13.PORSI_PPN_MASUKAN'); TPPH = g('L1.13.TARIF_PPH')
PKENA = {c: g('L1.13.PORSI_KENA_PPN', ix(c=c)) for c in C}
RUGI_AWAL = g('L1.13.RUGI_FISKAL_AWAL')
def per(id_, idx, t):  # input bulanan tanpa '*'
    d = ISI.get((id_, idx), {}); v = d.get(t, d.get('*', '')); return F(v) if v not in ('', None) else F(0)
KI, RK = [f for f in FAS if ATTR.get(('f', f, 'L1.12.JENIS')) == 'BERJANGKA'], [f for f in FAS if ATTR.get(('f', f, 'L1.12.JENIS')) == 'REVOLVER']
KI, RK = KI[0], RK[0]

O = dict(kas=sa('L1.15.KAS'), piut={c: sa('L1.14.PIUTANG', ix(c=c)) for c in C}, ckpn={c: sa('L1.14.CKPN_SALDO', ix(c=c)) for c in C},
         akr=sa('L1.12.AKRUAL'), ub=sa('L1.14.UTANG_BAHAN'), ul=sa('L1.14.UTANG_LAIN'), imb=sa('L1.9.LIAB_IMBALAN'),
         ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'), ki=sa('L1.12.PINJAMAN', ix(f=KI)), rk=sa('L1.12.PINJAMAN', ix(f=RK)),
         modal=sa('L1.13.MODAL'), sl=sa('L1.13.SALDO_LABA'), oci=sa('L1.13.AKUM_OCI'), prov=sa('L1.12.PROVISI'),
         pt=sa('L1.13.PAJAK_TANGGUHAN_SALDO'), ump={c: sa('L1.14.UM_PELANGGAN', ix(c=c)) for c in C}, umb=sa('L1.14.UM_PEMASOK'),
         ug={k: sa('L1.9.UTANG_GAJI', ix(k=k)) for k in K}, ubp={k: sa('L1.9.UTANG_BPJS', ix(k=k)) for k in K},
         thr={k: sa('L1.9.UTANG_THR', ix(k=k)) for k in K}, bon={k: sa('L1.9.UTANG_BONUS', ix(k=k)) for k in K},
         bahan={m: sa('L2.E2.SALDO_BAHAN', ix(m=m)) for m in M}, wip={p: sa('L2.E2.SALDO_WIP', ix(p=p)) for p in P},
         fg={p: sa('L2.E2.SALDO_JADI', ix(p=p)) for p in P}, prepaid=sa('L1.12.PREPAID_SALDO'))
def mk_open():
    pers = sum(O['bahan'].values()) + sum(O['wip'].values()) + sum(O['fg'].values())
    mka = sum(O['piut'].values()) - sum(O['ckpn'].values()) + pers + O['umb'] + O['prepaid']
    mkl = (O['ub'] + O['ul'] + sum(O['ump'].values()) + O['akr'] + sum(O['thr'].values()) + sum(O['ug'].values()) +
           sum(O['ubp'].values()) + sum(O['bon'].values()) + O['imb'] + O['pph'] + O['ppn'] + O['prov'])
    fa = sum(AS[a]['h0'] - AS[a]['ak0'] + AS[a]['adp0'] for a in A)
    aset = O['kas'] + mka + fa + sa('L1.12.ROU', LIX) + O['pt']
    liab = mkl + O['ki'] + O['rk'] + sa('L1.12.LIAB_SEWA', LIX)
    return dict(mka=mka, mkl=mkl, aset=aset, liab=liab, ek=O['modal'] + O['sl'] + O['oci'])
OPEN = mk_open()

R = {}
st = dict(kas=O['kas'], piut=dict(O['piut']), ckpn=dict(O['ckpn']), akr=O['akr'], ub=O['ub'], ul=O['ul'], imb=O['imb'],
          ppn=O['ppn'], pph=O['pph'], ki=O['ki'], rk=O['rk'], sl=O['sl'], oci=O['oci'], prov=O['prov'], pt=O['pt'],
          ug=dict(O['ug']), ubp=dict(O['ubp']), lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0))
prev = dict(mka=OPEN['mka'], mkl=OPEN['mkl'])
KAS_MIN = g('L1.12.KAS_MIN'); PLAFON = g('L1.12.PLAFON', ix(f=RK))
for t in T:
    D = DAYS[t]; I = IINF[t]
    rev = REV[t]
    neto_c = {c: sum(rev[(p, c)]['neto'] for p in P) for c in C}
    kw = {p: PR[t][p]['reject'] * g('L3.PRD25.AFAL_JUAL_PCT', ix(p=p), t) * g('L3.PRD25.NRV_AFAL', ix(p=p), t) for p in P}
    pend = sum(neto_c.values()) + sum(kw.values())
    hpp_p = sum(CO[t][p]['hpp'] for p in P); afk = sum(CO[t][p]['afk'] for p in P); idle = CO[t]['_']['idle']
    hpp = hpp_p + afk + idle
    vol_c = {c: sum(VOL[t][(p, c)] for p in P) for c in C}
    kirim = sum(vol_c[c] * g('L1.8.KIRIM_UNIT', ix(c=c), t) for c in C)
    komisi = sum(neto_c[c] * g('L1.8.KOMISI_PCT', ix(c=c), t) for c in C)
    promosi = g('L1.8.PROMOSI_DASAR', '', t) * I
    listing = sum(g('L1.8.LISTING', ix(c=c), t) for c in C)
    khusus = sum(g('L2.E2.BEBAN_JUAL_LAIN', ix(c=c), t) for c in C)
    piut = {c: neto_c[c] * (1 + PKENA[c] * TPPN) * g('L1.14.DSO', ix(c=c), t) / D for c in C}
    ckpn = {c: piut[c] * g('L1.14.CKPN_PCT', ix(c=c), t) for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = sum(FA[t][a]['peny'] for a in A if FA[t][a]['tuj'] == 'JUAL') + (LS[t]['peny'] if SW_TUJ == 'JUAL' else 0)
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + khusus
    ga = {id_: g(id_, ix(d=DEPT), t) * I for id_ in GA_IDS}
    ga_tot = sum(ga.values())
    peny_umum = sum(FA[t][a]['peny'] for a in A if FA[t][a]['tuj'] == 'UMUM') + (LS[t]['peny'] if SW_TUJ == 'UMUM' else 0)
    imbal = g('L1.9.IMBALAN_KERJA', '', t)
    alok_bersama = g('L1.18.BIAYA_BERSAMA', '', t) * g('L1.18.PORSI_ENTITAS', '', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + imbal + PP[t]['amort'] + alok_bersama
    laba_lepas = sum(FA[t][a]['laba'] for a in A)
    lain_in = per('L1.15.LAIN_LAIN', '', t)
    prov_b = per('L1.12.PROVISI_BEBAN', '', t); prov_p = per('L1.12.PROVISI_PAKAI', '', t)
    lain = laba_lepas + lain_in - prov_b
    ebit = pend - hpp - bj - bu + lain
    peny_fa = sum(FA[t][a]['peny'] for a in A)
    peny_tot = peny_fa + LS[t]['peny']
    bunga_ki = st['ki'] * g('L1.12.BUNGA_PCT', ix(f=KI), t) / 12
    bunga_rk = st['rk'] * g('L1.12.BUNGA_PCT', ix(f=RK), t) / 12
    pbunga = per('L1.15.PDPT_BUNGA', '', t)
    keu = bunga_ki + bunga_rk + LS[t]['bunga'] - pbunga
    lsp = ebit - keu
    st['lsp_ytd'] += lsp; st['kor_ytd'] += per('L1.13.KOREKSI', '', t)
    pkp = st['lsp_ytd'] + st['kor_ytd'] - RUGI_AWAL
    pph_ytd = max(F(0), pkp) * TPPH
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    pt = g('L1.13.PAJAK_TANGGUHAN_SALDO', '', t) if ada('L1.13.PAJAK_TANGGUHAN_SALDO', '', t) else F(0)
    b_pt = st['pt'] - pt
    lb = lsp - pph - b_pt
    ukur = per('L1.9.UKUR_ULANG', '', t)
    oci = -ukur
    # PPN (K-80..K-82)
    ppn_k = (sum(neto_c[c] * PKENA[c] for c in C) + sum(kw.values())) * TPPN
    beli_b = sum(BH[t][m]['beli_rp'] for m in M)
    ovh_tunai = CO[t]['_']['ovh_tunai']
    energi = sum(CO[t][p]['en']['tot'] for p in P)
    dasar_lain = ga_tot + ovh_tunai + energi + kirim + promosi + listing + khusus
    capex = sum(FA[t][a]['capex'] for a in A)
    ppn_m = (beli_b + dasar_lain + capex) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph25 = per('L1.13.PPH25', '', t); pph29 = per('L1.13.BAYAR_PPH29', '', t)
    pph_akhir = st['pph'] + pph - pph25 - pph29
    # modal kerja (K-90..K-96)
    ub = beli_b * (1 + TPPN * PMASUK) * g('L1.14.DPO_BAHAN', '', t) / D
    ul = dasar_lain * (1 + TPPN * PMASUK) * g('L1.14.DPO_LAIN', '', t) / D
    akr = (ga_tot + ovh_tunai + energi) * g('L1.12.HARI_AKRUAL', '', t) / D
    pesangon = per('L1.9.BAYAR_PESANGON', '', t)
    imb = st['imb'] + imbal - pesangon + ukur
    prov = st['prov'] + prov_b - prov_p
    ump = {c: g('L1.14.UM_PELANGGAN', ix(c=c), t) for c in C}; umb = g('L1.14.UM_PEMASOK', '', t)
    pers_b = sum(BH[t][m]['ev'] for m in M); pers_w = sum(CO[t][p]['wip1'] for p in P); pers_j = sum(CO[t][p]['fg1'] for p in P)
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    mka = sum(piut.values()) - sum(ckpn.values()) + pers_b + pers_w + pers_j + umb + PP[t]['akhir']
    mkl = ub + ul + sum(ump.values()) + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + prov
    # arus kas (K-103)
    op = lb + peny_tot + b_pt - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl']) - ukur
    hasil = sum(FA[t][a]['hasil'] for a in A)
    inv = hasil - capex
    cair = per('L1.12.CAIR', ix(f=KI), t); angs = per('L1.12.ANGSURAN', ix(f=KI), t)
    setor_modal = per('L1.13.SETOR_MODAL', '', t); div = per('L1.13.DIVIDEN', '', t)
    fin0 = cair - angs - LS[t]['pokok'] + setor_modal - div
    kas_pre = st['kas'] + op + inv + fin0
    if kas_pre < KAS_MIN: rv = min(KAS_MIN - kas_pre, PLAFON - st['rk'])
    else: rv = -min(kas_pre - KAS_MIN, st['rk'])
    fin = fin0 + rv
    kas = kas_pre + rv
    # kas metode langsung (pemeriksaan independen)
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['harian'] - (SD[t][k]['ug'] - st['ug'][k]) + SD[t][k]['bpjs'] - (SD[t][k]['ub'] - st['ubp'][k])
                  + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    masuk = (sum(neto_c[c] * (1 + PKENA[c] * TPPN) for c in C) - (sum(piut.values()) - sum(st['piut'].values()))
             + sum(kw.values()) * (1 + TPPN) + hasil + pbunga + lain_in + cair + setor_modal + max(F(0), rv))
    keluar = (beli_b * (1 + TPPN * PMASUK) - (ub - st['ub']) + dasar_lain * (1 + TPPN * PMASUK) - (ul - st['ul']) - (akr - st['akr'])
              + komisi + sdm_kas + pesangon + PP[t]['bayar'] + capex * (1 + TPPN * PMASUK) + LS[t]['bayar'] + alok_bersama
              + bunga_ki + bunga_rk + angs + setor + pph25 + pph29 + div + prov_p + max(F(0), -rv))
    kas_langsung = st['kas'] + masuk - keluar
    fa_h = sum(FA[t][a]['h'] for a in A); fa_ak = sum(FA[t][a]['ak'] for a in A); adp = sum(FA[t][a]['adp'] for a in A)
    ki = st['ki'] + cair - angs; rk = st['rk'] + rv
    sl = st['sl'] + lb - div
    akum_oci = st['oci'] + oci
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + pt
    liab = mkl + ki + rk + LS[t]['liab']
    ek = O['modal'] + setor_modal + sl + akum_oci
    R[t] = dict(neto_c=neto_c, kw=kw, pend=pend, hpp_p=hpp_p, idle=idle, afk=afk, hpp=hpp, vol_c=vol_c, kirim=kirim, komisi=komisi,
                promosi=promosi, listing=listing, khusus=khusus, piut=piut, ckpn=ckpn, bck=bck, peny_jual=peny_jual, bj=bj, ga=ga,
                ga_tot=ga_tot, peny_umum=peny_umum, imbal=imbal, alok_bersama=alok_bersama, bu=bu, laba_lepas=laba_lepas,
                lain_in=lain_in, prov_b=prov_b, lain=lain, ebit=ebit, peny_fa=peny_fa, peny_tot=peny_tot, ebitda=ebit + peny_tot,
                bunga_ki=bunga_ki, bunga_rk=bunga_rk, pbunga=pbunga, keu=keu, lsp=lsp, lsp_ytd=st['lsp_ytd'], kor_ytd=st['kor_ytd'],
                pkp=pkp, pph_ytd=pph_ytd, pph=pph, pt=pt, b_pt=b_pt, lb=lb, oci=oci, ukur=ukur, ppn_k=ppn_k, beli_b=beli_b,
                ovh_tunai=ovh_tunai, energi=energi, dasar_lain=dasar_lain, capex=capex, ppn_m=ppn_m, setor=setor,
                ppn_awal=st['ppn'], ppn_akhir=ppn_akhir, pph_awal=st['pph'], pph25=pph25, pph29=pph29, pph_akhir=pph_akhir,
                ub=ub, ul=ul, akr=akr, imb=imb, pesangon=pesangon, prov=prov, ump=ump, umb=umb, pers_b=pers_b, pers_w=pers_w,
                pers_j=pers_j, thr=thr, bon=bon, ug=ug, ubp=ubp, mka=mka, mkl=mkl, mka0=prev['mka'], mkl0=prev['mkl'], op=op,
                hasil=hasil, inv=inv, cair=cair, angs=angs, div=div, setor_modal=setor_modal, fin0=fin0, kas_pre=kas_pre, rv=rv,
                fin=fin, kas0=st['kas'], kas=kas, kas_langsung=kas_langsung, fa_h=fa_h, fa_ak=fa_ak, adp=adp, ki=ki, rk=rk,
                ki0=st['ki'], rk0=st['rk'], sl=sl, sl0=st['sl'], akum_oci=akum_oci, aset=aset, liab=liab, ek=ek,
                rou=LS[t]['rou'], liab_sewa=LS[t]['liab'], prepaid=PP[t]['akhir'], sdm_kas=sdm_kas)
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, ki=ki, rk=rk, sl=sl,
              oci=akum_oci, prov=prov, pt=pt, ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K})
    prev = dict(mka=mka, mkl=mkl)

# ------------------------------------------------------------------ pemeriksaan identitas
def periksa():
    out = []
    out.append(('pembuka: aset - liab - ekuitas', '-', OPEN['aset'] - OPEN['liab'] - OPEN['ek']))
    out.append(('tb_awal berjumlah nol', '-', sum(TB0.values())))
    for t in T:
        x = R[t]; c_ = CO[t]['_']
        out.append(('aset - liab - ekuitas', t, x['aset'] - x['liab'] - x['ek']))
        out.append(('kas tidak langsung - kas langsung', t, x['kas'] - x['kas_langsung']))
        out.append(('kas awal + arus bersih - kas akhir', t, x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']))
        # pool habis teralokasi + menganggur
        alok_tot = sum(sum(CO[t][p]['alok'].values()) for p in P)
        out.append(('pool dasar = alokasi + menganggur', t, sum(c_['pool'].values()) - alok_tot - c_['idle']))
        out.append(('bagian gerak habis ke produk', t, sum(c_['gerak'].values()) - sum(CO[t][p]['gerak'] for p in P)))
        out.append(('upah langsung habis terbagi', t, sum(CO[t][p]['upah']['tot'] for p in P) - c_['langsung']))
        for m in M:
            b = BH[t][m]
            out.append((f'mutasi bahan {m}', t, b['sv'] + b['beli_rp'] - b['use_rp'] - b['ev']))
            out.append((f'saldo bahan = unit x rata-rata {m}', t, b['ev'] - b['eq'] * b['avg']))
        for p in P:
            co = CO[t][p]; r = PR[t][p]
            out.append((f'mutasi barang jadi {p}', t, co['fg0'] + co['sel'] - co['hpp'] - co['afk'] - co['fg1']))
            out.append((f'barang jadi = unit x biaya per unit {p}', t, co['fg1'] - r['akhir'] * co['cpp']))
            out.append((f'unit keluar uji = produksi {p}', t, r['uout'][S[-1]] - r['prod']))
        out.append(('mutasi PPN', t, x['ppn_awal'] + x['ppn_k'] - x['ppn_m'] - x['setor'] - x['ppn_akhir']))
        out.append(('mutasi PPh', t, x['pph_awal'] + x['pph'] - x['pph25'] - x['pph29'] - x['pph_akhir']))
        out.append(('mutasi saldo laba', t, x['sl0'] + x['lb'] - x['div'] - x['sl']))
        out.append(('mutasi sewa', t, LS[t]['liab_awal'] + LS[t]['tambah'] + LS[t]['bunga'] - LS[t]['bayar'] - LS[t]['liab']))
        out.append(('mutasi prepaid', t, PP[t]['awal'] + PP[t]['bayar'] - PP[t]['amort'] - PP[t]['akhir']))
    return out
