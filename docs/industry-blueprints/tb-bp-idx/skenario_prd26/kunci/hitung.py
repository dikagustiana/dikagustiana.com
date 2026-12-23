# Hitung tangan KUNCI PRD-26 (penyusun kunci), langsung dari KEBIJAKAN.md PRD-26 dan masukan/ yang sudah ditetapkan.
# Tidak membaca registry, paket, tertutup, mesin, atau keluaran mesin. Presisi penuh (Fraction); pembulatan hanya saat menulis.
import csv, math
from fractions import Fraction as F

OUT = '/home/claude/backtest/PRD-26'
MAS = OUT + '/masukan'

# ------------------------------------------------------------------ baca masukan
def rd(path):
    with open(path, encoding='utf-8') as f:
        return list(csv.DictReader(f))

PER = rd(MAS + '/periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}

ANG = rd(MAS + '/anggota.csv')
def dim(d): return [r['anggota'] for r in ANG if r['dimensi'] == d]
P, C, S, M, J, G = dim('p'), dim('c'), dim('s'), dim('m'), dim('j'), dim('g')
K, A, FAS = dim('k'), dim('a'), dim('f')
SEWA = dim('l')[0]
ATTR = {}
for r in ANG:
    if r['atribut']:
        for kv in r['atribut'].split(';'):
            k_, v_ = kv.split('=', 1); ATTR[(r['dimensi'], r['anggota'], k_)] = v_

def num(s):
    try: return F(s)
    except (ValueError, ZeroDivisionError): return s

ISI = {}   # (id, frozenset(idx items)) -> {periode or '*': nilai}
for r in rd(MAS + '/isian.csv'):
    idx = frozenset(tuple(x.split('=', 1)) for x in r['indeks'].split('|')) if r['indeks'] else frozenset()
    ISI.setdefault((r['id'], idx), {})[r['periode']] = num(r['nilai'])
DIPAKAI = set()
def g(id_, t=None, default=F(0), **kw):
    """nilai isian; '*' berlaku semua bulan; kosong = default (nol, K-04)."""
    key = (id_, frozenset(kw.items()))
    d = ISI.get(key)
    if d is None: return default
    DIPAKAI.add(key)
    if t is not None and t in d: return d[t]
    if '*' in d: return d['*']
    return default

SA = {}
for r in rd(MAS + '/saldo_awal.csv'):
    SA[(r['id'], r['indeks'])] = F(r['nilai'])
def sa(id_, **kw):
    idx = '|'.join(f'{k}={v}' for k, v in kw.items())
    return SA.get((id_, idx), F(0))
TB0 = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}

# ------------------------------------------------------------------ util
def ti(t): return T.index(t)
def mi(ym):
    y, m = str(ym).split('-'); return int(y) * 12 + int(m) - 1
def nxt(i): return T[i + 1] if i < len(T) - 1 else T[i]   # K-03
def fmt(x, d=2):
    s = f"{float(F(x)):,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())
def sdiv(a, b): return F(0) if b == 0 else F(a) / b

GRUP = {s: g('L3.PRD26.GRUP_STASIUN', s=s, default='') for s in S}
BASIS_UPAH = {s: g('L3.PRD26.BASIS_UPAH_L3', s=s, default='') for s in S}
for s in S:   # atribut anggota harus sama dengan isian
    assert ATTR[('s', s, 'L3.PRD26.GRUP_STASIUN')] == GRUP[s] and ATTR[('s', s, 'L3.PRD26.BASIS_UPAH_L3')] == BASIS_UPAH[s]
CETAK = [s for s in S if GRUP[s] == 'CETAK']
TITIK = [s for s in S if g('L2.E2.STASIUN_PROSES', s=s, default='') == 'YA']
TUJ_A = {a: g('L1.11.TUJUAN', a=a, default='') for a in A}

# ------------------------------------------------------------------ indeks dan kalender (K-05, K-07, K-08)
IINF, IUPAH, HK = {}, {}, {}
a_, b_ = F(1), F(1)
for t in T:
    a_ *= 1 + g('L1.1.INFLASI', t); b_ *= 1 + g('L1.1.NAIK_UPAH', t)
    IINF[t], IUPAH[t] = a_, b_
    HK[t] = DAYS[t] - g('L1.1.HARI_LIBUR', t)
SK = {k: (lambda t, k=k: 1 + g('L1.17.SKEN_' + k, t)) for k in ['VOL', 'HARGA', 'BAHAN', 'ENERGI', 'UPAH']}

# ------------------------------------------------------------------ harga job (K-10a) dan resep (K-24)
HARGA_JOB = {}
for p in P:
    pj = g('L3.PRD26.PCS_PER_JOB', p=p)
    HARGA_JOB[p] = g('L3.PRD26.HARGA_PCS', p=p) + sdiv(g('L3.PRD26.REVISI_DITAGIH', p=p) * g('L3.PRD26.TARIF_REVISI', p=p), pj)
RESEP = {}
for p in P:
    up = g('L3.PRD26.UP', p=p); pj = g('L3.PRD26.PCS_PER_JOB', p=p)
    RESEP[(p, 'kertas dan karton')] = sdiv(1, up)
    RESEP[(p, 'plate')] = sdiv(g('L3.PRD26.PLATE_PER_JOB', p=p) + g('L3.PRD26.PLATE_ULANG', p=p), pj)
    RESEP[(p, 'tinta')] = sdiv(g('L3.PRD26.TINTA_LEMBAR', p=p), up)
    RESEP[(p, 'film dan varnish')] = g('L3.PRD26.FILM_PCS', p=p)
    RESEP[(p, 'lem dan bahan finishing')] = g('L3.PRD26.LEM_PCS', p=p)
    RESEP[(p, 'jasa subkon')] = g('L3.PRD26.SUBKON_PCS', p=p)
    RESEP[(p, 'karton kemas')] = g('L3.PRD26.KARTON_PCS', p=p)
PLATE_PCS = {p: RESEP[(p, 'plate')] for p in P}

# reject per stasiun (K-21a) dan jam per unit masuk (K-22)
REJ, JMU, JOU = {}, {}, {}
JM_CETAK = {}
for p in P:
    up = g('L3.PRD26.UP', p=p); pj = g('L3.PRD26.PCS_PER_JOB', p=p); lpj = g('L3.PRD26.LEMBAR_PER_JAM', p=p)
    jalan = sdiv(sdiv(1, up), lpj)
    mr = sdiv(g('L3.PRD26.JAM_MR_JOB', p=p), pj)
    JM_CETAK[p] = dict(jalan=jalan, mr=mr, tot=jalan + mr)
    for s in S:
        if GRUP[s] == 'CETAK':
            REJ[(p, s)] = g('L3.PRD26.WASTE_MAKE_READY', p=p) + g('L3.PRD26.WASTE_JALAN', p=p)
            JMU[(p, s)] = JM_CETAK[p]['tot']
        elif GRUP[s] == 'QC':
            REJ[(p, s)] = g('L3.PRD26.CETAK_ULANG_PCT', p=p); JMU[(p, s)] = F(0)
        else:
            REJ[(p, s)] = g('L3.PRD26.REJECT_LAIN', p=p, s=s); JMU[(p, s)] = g('L3.PRD26.JAM_MESIN_LAIN', p=p, s=s)
        if g('L2.E2.TIDAK_LEWAT', p=p, s=s, default='') == 'YA':
            REJ[(p, s)] = F(0)
        JOU[(p, s)] = g('L3.PRD26.JAM_ORANG_STD', p=p, s=s)
LEWAT = {(p, s): g('L2.E2.TIDAK_LEWAT', p=p, s=s, default='') != 'YA' for p in P for s in S}
assert all(LEWAT.values())

# ------------------------------------------------------------------ volume jual dan rencana barang jadi (K-10, K-23, K-21a)
VOL = {t: {(p, c): g('L2.E2.VOL_JUAL', t, p=p, c=c) * SK['VOL'](t) for p in P for c in C} for t in T}
JUAL = {t: {p: sum(VOL[t][(p, c)] for c in C) for p in P} for t in T}
PR = {t: {} for t in T}
for p in P:
    awal = sa('L2.E2.STOK_JADI_UNIT', p=p)
    hari_fg = g('L3.PRD26.HARI_FG', p=p)
    for i, t in enumerate(T):
        target = JUAL[nxt(i)][p] * hari_fg / DAYS[t]
        hapus = awal * g('L2.E2.PENGHAPUSAN_PCT', t, p=p)
        prod = max(F(0), JUAL[t][p] + target + hapus - awal)
        akhir = awal + prod - JUAL[t][p] - hapus
        uin, uout = {}, {}
        for k_, s in enumerate(S):
            fh = F(1)
            for s2 in S[k_:]: fh *= (1 - REJ[(p, s2)])
            uin[s] = prod / fh
            uout[s] = uin[s] * (1 - REJ[(p, s)])
        assert uout[S[-1]] == prod
        PR[t][p] = dict(awal=awal, jual=JUAL[t][p], target=target, hapus=hapus, prod=prod, akhir=akhir,
                        uin=uin, uout=uout, input=uin[S[0]], rusak=uin[S[0]] - prod)
        awal = akhir

# ------------------------------------------------------------------ kapasitas, jam, utilisasi, shift (K-20, K-22, K-22a)
CAP = {}
for t in T:
    d = dict(kotor={}, henti={}, avail={}, satu={}, jm_s={}, jo_s={}, util={}, kurang={}, shift={}, bshift={})
    for s in S:
        lini = g('L3.PRD26.LINI_L3', s=s); sh = g('L3.PRD26.SHIFT_L3', s=s); js = g('L3.PRD26.JAM_SHIFT_L3', s=s)
        kotor = HK[t] * sh * js * lini
        henti = g('L3.PRD26.HENTI_LAIN_PCT', s=s) + sdiv(g('L3.PRD26.SETUP_JAM', s=s) * g('L3.PRD26.SETUP_KALI', s=s), kotor)
        d['kotor'][s], d['henti'][s] = kotor, henti
        d['avail'][s] = kotor * (1 - henti)
        d['satu'][s] = HK[t] * js * lini * (1 - henti)
        d['jm_s'][s] = sum(PR[t][p]['uin'][s] * JMU[(p, s)] for p in P)
        d['jo_s'][s] = sum(PR[t][p]['uin'][s] * JOU[(p, s)] for p in P)
        d['util'][s] = sdiv(d['jm_s'][s], d['avail'][s])
        cad = g('L2.E2.SHIFT_CADANGAN', s=s)
        kurang = max(F(0), d['jm_s'][s] - d['avail'][s])
        if cad == 0 or d['satu'][s] == 0 or kurang == 0: n = 0
        else: n = min(int(cad), math.ceil(kurang / d['satu'][s]))
        d['kurang'][s], d['shift'][s] = kurang, n
        d['bshift'][s] = n * g('L2.E2.BIAYA_SHIFT_DASAR', s=s) * IUPAH[t] * SK['UPAH'](t)
    d['umax'] = max(d['util'].values())
    d['kapn'] = g('L3.PRD26.UTIL_NORMAL')
    d['fs'] = min(F(1), d['umax'] / d['kapn'])
    d['jm_p'] = {p: sum(PR[t][p]['uin'][s] * JMU[(p, s)] for s in S) for p in P}
    d['jo_p'] = {p: sum(PR[t][p]['uin'][s] * JOU[(p, s)] for s in S) for p in P}
    d['jm_tot'] = sum(d['jm_p'].values()); d['jo_tot'] = sum(d['jo_p'].values())
    d['shift_p'] = {p: sum(sdiv(d['bshift'][s] * PR[t][p]['uin'][s] * JMU[(p, s)], d['jm_s'][s]) for s in S) for p in P}
    d['bshift_tot'] = sum(d['bshift'].values())
    # upah variabel K-33 butir 1
    tj = g('L1.9.TARIF_JAM_HARIAN')
    uv = {}
    for p in P:
        v = F(0)
        for s in S:
            if BASIS_UPAH[s] == 'JAM': v += PR[t][p]['uin'][s] * JOU[(p, s)] * tj
            elif BASIS_UPAH[s] == 'BORONG':
                tb = g('L2.E2.TARIF_BORONG_PRODUK', p=p, s=s) or g('L3.PRD26.TARIF_BORONG_L3', s=s)
                v += PR[t][p]['uout'][s] * tb
        uv[p] = v * IUPAH[t] * SK['UPAH'](t)
    d['uv_p'] = uv; d['uv_tot'] = sum(uv.values())
    CAP[t] = d

# ------------------------------------------------------------------ bahan (K-25..K-27)
BASIS_PAKAI = {m: g('L2.E2.BASIS_PAKAI', m=m, default='') for m in M}
def pakai(t, p, m):
    r = PR[t][p]; sel = 1 + g('L3.PRD26.SELISIH_PAKAI_STD', m=m); b = BASIS_PAKAI[m]
    if b == 'PROSES':
        dasar = sum(r['uout'][s] for s in TITIK)
    elif b == 'BAGUS':
        dasar = r['prod']
    else:
        dasar = r['input'] * (1 - g('L3.PRD26.REWORK_L3', p=p))
    return dasar * RESEP[(p, m)] * sel
USE = {t: {(p, m): pakai(t, p, m) for p in P for m in M} for t in T}
BH = {t: {} for t in T}
for m in M:
    sq, sv = sa('L2.E2.STOK_UNIT', m=m), sa('L2.E2.SALDO_BAHAN', m=m)
    for i, t in enumerate(T):
        use = sum(USE[t][(p, m)] for p in P)
        use_n = sum(USE[nxt(i)][(p, m)] for p in P)
        target = use_n * g('L3.PRD26.HARI_STOK', m=m) / DAYS[t]
        beli = max(F(0), use + target - sq)
        h = (g('L3.PRD26.HARGA_BAHAN_L3', t, m=m) + g('L2.E2.HARGA_USD', t, m=m) * g('L1.1.KURS', t)) * SK['BAHAN'](t)
        beli_rp = beli * h
        avg = sdiv(sv + beli_rp, sq + beli)
        use_rp = use * avg
        BH[t][m] = dict(sq=sq, sv=sv, use=use, use_n=use_n, target=target, beli=beli, h=h, beli_rp=beli_rp,
                        avg=avg, use_rp=use_rp, eq=sq + beli - use, ev=sv + beli_rp - use_rp)
        sq, sv = sq + beli - use, sv + beli_rp - use_rp

# ------------------------------------------------------------------ aset tetap (K-60..K-63), sewa (K-64), prepaid (K-65)
FA = {t: {} for t in T}
for a in A:
    umur = g('L1.11.UMUR', a=a); sisa = g('L1.11.NILAI_SISA', a=a); tgl = g('L1.11.TGL', a=a, default=None)
    siap = g('L1.11.BULAN_SIAP', a=a, default=None); lepas = g('L1.11.BULAN_LEPAS', a=a, default=None)
    harga, akum, adp = sa('L1.11.HARGA', a=a), sa('L1.11.AKUM', a=a), sa('L1.11.ADP', a=a)
    assert harga == g('L1.11.HARGA_AWAL', a=a) and akum == g('L1.11.AKUM_AWAL', a=a)
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=g('L1.11.CAPEX', t, a=a), peny=F(0),
                 lepas_h=F(0), lepas_ak=F(0), hasil=g('L1.11.HASIL_JUAL', t, a=a) if lepas == t else F(0), laba=F(0), pindah=F(0))
        adp += d['capex']
        if siap == t:
            d['pindah'] = adp; harga += adp; adp = F(0)
        if lepas == t:
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum)
            harga, akum = F(0), F(0)
        else:
            start = tgl if tgl else siap
            if harga > 0 and start and mi(start) <= mi(t) < mi(start) + int(umur):
                d['peny'] = (harga - sisa) / umur
                akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=TUJ_A[a])
        FA[t][a] = d

S_MULAI = g('L1.12.MULAI_SEWA', l=SEWA, default=None); S_MASA = int(g('L1.12.MASA_SEWA', l=SEWA))
S_DISK = g('L1.12.DISKONTO', l=SEWA); S_TUJ = g('L1.12.TUJUAN_SEWA', l=SEWA, default='')
S_BAYAR = g('L1.12.BAYAR_SEWA', S_MULAI, l=SEWA)
r_ = S_DISK / 12
PV = S_BAYAR * (1 - (1 + r_) ** (-S_MASA)) / r_ * (1 + r_)
LS = {}
liab, rou = sa('L1.12.LIAB_SEWA', l=SEWA), sa('L1.12.ROU', l=SEWA)
for t in T:
    d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0))
    if mi(S_MULAI) <= mi(t) < mi(S_MULAI) + S_MASA:
        if t == S_MULAI:
            d['tambah'] = PV; liab += PV; rou += PV
        else:
            d['bunga'] = liab * r_; liab += d['bunga']
        d['bayar'] = g('L1.12.BAYAR_SEWA', t, l=SEWA); liab -= d['bayar']
        d['peny'] = PV / S_MASA; rou -= d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'], tuj=S_TUJ)
    LS[t] = d

PP = {}
pre0 = sa('L1.12.PREPAID_SALDO'); pre = pre0
masa = int(g('L1.12.MASA_MANFAAT')); sisa_awal = g('L1.12.SISA_MASA_AWAL')
cic0 = pre0 / (sisa_awal if sisa_awal else masa)
sisa0 = pre0
for t in T:
    a0 = min(cic0, sisa0); sisa0 -= a0
    amort = a0
    for tb in T:
        v = g('L1.12.PREPAID_BAYAR', tb)
        if v and tb in ISI.get(('L1.12.PREPAID_BAYAR', frozenset()), {}) and mi(tb) <= mi(t) < mi(tb) + masa:
            amort += v / masa
    bayar = g('L1.12.PREPAID_BAYAR', t) if t in ISI.get(('L1.12.PREPAID_BAYAR', frozenset()), {}) else F(0)
    PP[t] = dict(awal=pre, bayar=bayar, amort=amort, amort0=a0, akhir=pre + bayar - amort)
    pre = PP[t]['akhir']

# ------------------------------------------------------------------ SDM (K-50..K-58)
def per_bulan(id_, t, **kw):
    """isian yang hanya berlaku di bulan yang diisi (bukan '*')."""
    d = ISI.get((id_, frozenset(kw.items())), {})
    if t in d: return d[t]
    if '*' in d: return d['*']
    return F(0)
SD = {t: {} for t in T}
thr_b = {k: sa('L1.9.UTANG_THR', k=k) for k in K}; bon_b = {k: sa('L1.9.UTANG_BONUS', k=k) for k in K}
TARIF = {pr: g('L1.9.TARIF_' + pr) for pr in ['KES', 'JHT', 'JKK', 'JKM', 'JP']}
BATAS = {pr: g('L1.9.BATAS_' + pr) for pr in ['KES', 'JHT', 'JKK', 'JKM', 'JP']}
B_THR, B_BON = int(g('L1.9.BULAN_THR')), int(g('L1.9.BULAN_BONUS'))
HBG, HBB = g('L1.9.HARI_BAYAR_GAJI'), g('L1.9.HARI_BAYAR_BPJS')
for t in T:
    nmon = int(t[-2:])
    for k in K:
        hc = g('L1.9.HC_DASAR', k=k) + g('L1.9.HC_KHUSUS', t, k=k)
        dasar = (g('L1.9.GAJI_POKOK', k=k) + g('L1.9.TUNJANGAN', k=k)) * IUPAH[t] * SK['UPAH'](t)
        gaji = hc * dasar * (1 + g('L1.9.LEMBUR_PCT', k=k))
        harian = CAP[t]['uv_tot'] + CAP[t]['bshift_tot'] if k == 'LANGSUNG' else F(0)
        thr = hc * dasar * g('L1.9.FAKTOR_THR', k=k) / 12
        bon = hc * dasar * g('L1.9.FAKTOR_BONUS', k=k) / 12
        bp = {pr: hc * (min(dasar, BATAS[pr]) if BATAS[pr] else dasar) * TARIF[pr] for pr in TARIF}
        bpjs = sum(bp.values())
        thr_aw = thr_b[k]; thr_bayar = thr_aw + thr if nmon == B_THR else F(0); thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]; bon_bayar = bon_aw + bon if nmon == B_BON else F(0); bon_b[k] = bon_aw + bon - bon_bayar
        tot = gaji + harian + thr + bon + bpjs
        ug = (gaji + harian) * HBG / DAYS[t]
        ub = bpjs * HBB / DAYS[t]
        SD[t][k] = dict(hc=hc, dasar=dasar, gaji=gaji, harian=harian, thr=thr, bon=bon, bp=bp, bpjs=bpjs, tot=tot, ug=ug, ub=ub,
                        thr_aw=thr_aw, thr_bayar=thr_bayar, thr_ak=thr_b[k], bon_aw=bon_aw, bon_bayar=bon_bayar, bon_ak=bon_b[k])

# ------------------------------------------------------------------ biaya produksi (K-28..K-35)
POOL_ID = {'listrik pabrik': 'LISTRIK', 'air dan utilitas': 'AIR', 'pemeliharaan mesin': 'PEML_MESIN',
           'pemeliharaan bangunan': 'PEML_BANG', 'rumah tangga pabrik': 'RT_PABRIK', 'mutu dan sanitasi': 'MUTU',
           'asuransi pabrik': 'ASURANSI_PABRIK'}
GERAK = ['listrik pabrik', 'air dan utilitas', 'pemeliharaan mesin']
BASIS_POOL = {'SDM tidak langsung': 'jo', 'staf pabrik': 'jo', 'penyusutan pabrik': 'jm', 'listrik pabrik': 'jm',
              'air dan utilitas': 'jm', 'pemeliharaan mesin': 'jm', 'pemeliharaan bangunan': 'luas',
              'rumah tangga pabrik': 'jo', 'mutu dan sanitasi': 'vol', 'asuransi pabrik': 'jm'}
CO = {t: {} for t in T}
wip_b = {p: sa('L2.E2.SALDO_WIP', p=p) for p in P}
fgv_b = {p: sa('L2.E2.SALDO_JADI', p=p) for p in P}
PB = g('L2.E2.PORSI_BERSAMA')
for t in T:
    I = IINF[t]; cap = CAP[t]
    # energi proses K-28
    en = {}
    for p in P:
        rinci = {}
        for s in S:
            for j in J:
                e = g('L3.PRD26.ENERGI_STD', p=p, s=s, j=j)
                if e:
                    rinci[(s, j)] = PR[t][p]['uout'][s] * e * g('L3.PRD26.HARGA_ENERGI_L3', j=j) * I * SK['ENERGI'](t)
        en[p] = dict(rinci=rinci, tot=sum(rinci.values()))
    # pool K-29, K-29a
    peny_pabrik = sum(FA[t][a]['peny'] for a in A if TUJ_A[a] == 'PABRIK') + (LS[t]['peny'] if S_TUJ == 'PABRIK' else 0)
    pool = {'SDM tidak langsung': SD[t]['TIDAK_LANGSUNG']['tot'] * PB, 'staf pabrik': SD[t]['STAF_PABRIK']['tot'] * PB,
            'penyusutan pabrik': peny_pabrik * PB}
    for g_, kk in POOL_ID.items():
        pool[g_] = g(f'L2.E2.POOL_{kk}_DASAR') * I * (SK['ENERGI'](t) if g_ == 'listrik pabrik' else 1)
    gerak = {g_: g(f'L2.E2.POOL_{POOL_ID[g_]}_TARIF') * cap['jm_tot'] * I * (SK['ENERGI'](t) if g_ == 'listrik pabrik' else 1)
             for g_ in GERAK}
    pool_bayar = {g_: pool[g_] + gerak.get(g_, 0) for g_ in POOL_ID}   # pool 4-10 yang dibayar
    basis = {}
    for g_ in G:
        b = BASIS_POOL[g_]
        if b == 'jo': basis[g_] = cap['jo_p']
        elif b == 'jm': basis[g_] = cap['jm_p']
        elif b == 'luas': basis[g_] = {p: g('L2.E2.LUAS_PRODUK', p=p) for p in P}
        else: basis[g_] = {p: PR[t][p]['prod'] for p in P}
    var = {g_: pool[g_] * g('L3.PRD26.POOL_VAR_L3', g=g_) for g_ in G}
    tet = {g_: pool[g_] - var[g_] for g_ in G}
    serap = {g_: tet[g_] * cap['fs'] for g_ in G}
    idle = sum(tet[g_] - serap[g_] for g_ in G)
    for g_ in G:
        assert sum(basis[g_].values()) != 0
    alok = {p: {g_: (var[g_] + serap[g_]) * basis[g_][p] / sum(basis[g_].values()) for g_ in G} for p in P}
    gerak_tot = sum(gerak.values())
    ovh_gerak = {p: sdiv(gerak_tot * cap['jm_p'][p], cap['jm_tot']) for p in P}
    # upah langsung K-33
    Ltot = SD[t]['LANGSUNG']['tot'] * PB
    sisa = Ltot - (cap['uv_tot'] + cap['bshift_tot'])
    upah = {}
    for p in P:
        u1 = cap['uv_p'][p]; u2 = cap['shift_p'][p]; u3 = sisa * cap['jo_p'][p] / cap['jo_tot']
        upah[p] = dict(u1=u1, u2=u2, u3=u3, tot=u1 + u2 + u3)
    for p in P:
        bahan_r = {m: USE[t][(p, m)] * BH[t][m]['avg'] for m in M}
        bahan = sum(bahan_r.values())
        ovh_pool = sum(alok[p].values())
        ovh = ovh_pool + ovh_gerak[p]
        biaya = bahan + upah[p]['tot'] + en[p]['tot'] + ovh
        wip1 = biaya * g('L3.PRD26.HARI_BDP', p=p) / DAYS[t]
        sel = biaya + wip_b[p] - wip1
        r = PR[t][p]
        cpp = sdiv(fgv_b[p] + sel, r['awal'] + r['prod'])
        hpp = r['jual'] * cpp; afk = r['hapus'] * cpp
        fg1 = fgv_b[p] + sel - hpp - afk
        CO[t][p] = dict(bahan=bahan, bahan_r=bahan_r, upah=upah[p], en=en[p], ovh_pool=ovh_pool, ovh_gerak=ovh_gerak[p], ovh=ovh,
                        alok=alok[p], biaya=biaya, wip0=wip_b[p], wip1=wip1, sel=sel, fg0=fgv_b[p], cpp=cpp, hpp=hpp, afk=afk, fg1=fg1)
        wip_b[p] = wip1; fgv_b[p] = fg1
    CO[t]['_'] = dict(pool=pool, gerak=gerak, gerak_tot=gerak_tot, pool_bayar=pool_bayar, var=var, tet=tet, serap=serap,
                      idle=idle, basis=basis, Ltot=Ltot, sisa=sisa, peny_pabrik=peny_pabrik)

# ------------------------------------------------------------------ lapis umum: penjualan, beban, pajak, kas
GA_ID = ['SEWA_KANTOR', 'UTIL_KANTOR', 'KOMUNIKASI', 'ATK', 'PERJALANAN', 'PROFESIONAL', 'IZIN', 'ASURANSI', 'TI',
         'PEML_KANTOR', 'REPRESENTASI', 'SUMBANGAN', 'BANK', 'LAIN_UMUM']
DEPT = dim('d')
TPPN, PMASUK, TPPH = g('L1.13.TARIF_PPN'), g('L1.13.PORSI_PPN_MASUKAN'), g('L1.13.TARIF_PPH')
PKENA = {c: g('L1.13.PORSI_KENA_PPN', c=c) for c in C}
KAS_MIN = g('L1.12.KAS_MIN')
REV = [f for f in FAS if g('L1.12.JENIS', f=f, default='') == 'REVOLVER'][0]
BJ = [f for f in FAS if g('L1.12.JENIS', f=f, default='') == 'BERJANGKA']

R = {}
st = dict(kas=sa('L1.15.KAS'), piut={c: sa('L1.14.PIUTANG', c=c) for c in C}, ckpn={c: sa('L1.14.CKPN_SALDO', c=c) for c in C},
          akr=sa('L1.12.AKRUAL'), ub=sa('L1.14.UTANG_BAHAN'), ul=sa('L1.14.UTANG_LAIN'), imb=sa('L1.9.LIAB_IMBALAN'),
          ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'), pin={f: sa('L1.12.PINJAMAN', f=f) for f in FAS},
          modal=sa('L1.13.MODAL'), sl=sa('L1.13.SALDO_LABA'), oci=sa('L1.13.AKUM_OCI'), prov=sa('L1.12.PROVISI'),
          dt=sa('L1.13.PAJAK_TANGGUHAN_SALDO'),
          ug={k: sa('L1.9.UTANG_GAJI', k=k) for k in K}, ubp={k: sa('L1.9.UTANG_BPJS', k=k) for k in K},
          lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0))

def neraca_pembuka():
    piut = sum(st['piut'].values()); ck = sum(st['ckpn'].values())
    pers = sum(sa('L2.E2.SALDO_BAHAN', m=m) for m in M) + sum(sa('L2.E2.SALDO_WIP', p=p) for p in P) + sum(sa('L2.E2.SALDO_JADI', p=p) for p in P)
    mka = piut - ck + pers + st_prepaid0 + g('L1.14.UM_PEMASOK', T[0]) * 0
    mkl = (st['ub'] + st['ul'] + st['akr'] + sum(sa('L1.9.UTANG_THR', k=k) for k in K) + sum(st['ug'].values()) +
           sum(st['ubp'].values()) + sum(sa('L1.9.UTANG_BONUS', k=k) for k in K) + st['imb'] + st['pph'] + st['ppn'] + st['prov'])
    fa = sum(sa('L1.11.HARGA', a=a) - sa('L1.11.AKUM', a=a) + sa('L1.11.ADP', a=a) for a in A)
    rou = sa('L1.12.ROU', l=SEWA)
    aset = st['kas'] + mka + fa + rou + st['dt']
    liab = mkl + sum(st['pin'].values()) + sa('L1.12.LIAB_SEWA', l=SEWA)
    ek = st['modal'] + st['sl'] + st['oci']
    return dict(mka=mka, mkl=mkl, aset=aset, liab=liab, ek=ek, pers=pers)
st_prepaid0 = pre0
OPEN = neraca_pembuka()
assert OPEN['aset'] == OPEN['liab'] + OPEN['ek'], OPEN
assert sum(TB0.values()) == 0
prev = dict(mka=OPEN['mka'], mkl=OPEN['mkl'])

for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]
    # pendapatan K-10..K-16
    rev = {}
    for p in P:
        for c in C:
            v = VOL[t][(p, c)]; h = HARGA_JOB[p] * SK['HARGA'](t)
            kot = v * h
            pot = kot * g('L3.PRD26.DISKON_KANAL', c=c)
            kl = kot * g('L2.E2.KLAIM_PCT', p=p, c=c)
            ret = g('L3.PRD26.RETUR_KANAL', p=p, c=c) * (kot - pot)
            rev[(p, c)] = dict(v=v, h=h, kot=kot, pot=pot, kl=kl, ret=ret, neto=kot - pot - kl - ret)
    neto_c = {c: sum(rev[(p, c)]['neto'] for p in P) for c in C}
    afal = {p: PR[t][p]['rusak'] * g('L3.PRD26.AFAL_JUAL_PCT', p=p) * g('L3.PRD26.NRV_AFAL', p=p) for p in P}
    pend = sum(neto_c.values()) + sum(afal.values())
    kot_tot = sum(r['kot'] for r in rev.values()); pot_tot = sum(r['pot'] for r in rev.values())
    kl_tot = sum(r['kl'] for r in rev.values()); ret_tot = sum(r['ret'] for r in rev.values())
    # beban pokok K-37
    hpp_p = sum(CO[t][p]['hpp'] for p in P); afk = sum(CO[t][p]['afk'] for p in P); idle = CO[t]['_']['idle']
    hpp = hpp_p + idle + afk
    # beban penjualan K-40..K-44
    vol_c = {c: sum(VOL[t][(p, c)] for p in P) for c in C}
    kirim = sum(vol_c[c] * g('L1.8.KIRIM_UNIT', c=c) for c in C)
    komisi = sum(neto_c[c] * g('L1.8.KOMISI_PCT', c=c) for c in C)
    promosi = g('L1.8.PROMOSI_DASAR') * I
    listing = sum(g('L1.8.LISTING', t, c=c) for c in C)
    jual_khusus = F(0)
    piut = {c: neto_c[c] * (1 + PKENA[c] * TPPN) * g('L1.14.DSO', c=c) / D for c in C}
    ckpn = {c: piut[c] * g('L1.14.CKPN_PCT', c=c) for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = sum(FA[t][a]['peny'] for a in A if TUJ_A[a] == 'JUAL') + (LS[t]['peny'] if S_TUJ == 'JUAL' else 0)
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + jual_khusus
    # beban umum K-45
    ga = {gid: sum(g(f'L1.10.{gid}_DASAR', d=d_) for d_ in DEPT) * I for gid in GA_ID}
    ga_tot = sum(ga.values())
    peny_umum = sum(FA[t][a]['peny'] for a in A if TUJ_A[a] == 'UMUM') + (LS[t]['peny'] if S_TUJ == 'UMUM' else 0)
    imbal = g('L1.9.IMBALAN_KERJA', t)
    alok_bersama = g('L1.18.BIAYA_BERSAMA', t) * g('L1.18.PORSI_ENTITAS', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + imbal + PP[t]['amort'] + alok_bersama
    # lain-lain
    laba_lepas = sum(FA[t][a]['laba'] for a in A)
    lain_in = g('L1.15.LAIN_LAIN', t); prov_beban = g('L1.12.PROVISI_BEBAN', t)
    lain = laba_lepas + lain_in - prov_beban
    ebit = pend - hpp - bj - bu + lain
    peny_tot = sum(FA[t][a]['peny'] for a in A) + LS[t]['peny']
    bunga = {f: st['pin'][f] * g('L1.12.BUNGA_PCT', f=f) / 12 for f in FAS}
    pdpt_bunga = g('L1.15.PDPT_BUNGA', t)
    keu = sum(bunga.values()) + LS[t]['bunga'] - pdpt_bunga
    lsp = ebit - keu
    # PPh K-83, K-85, K-87
    kor = g('L1.13.KOREKSI', t)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += kor
    pkp = st['lsp_ytd'] + st['kor_ytd'] - g('L1.13.RUGI_FISKAL_AWAL')
    pph_ytd = max(F(0), pkp) * TPPH
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    dt = g('L1.13.PAJAK_TANGGUHAN_SALDO', t)
    b_dt = st['dt'] - dt
    lb = lsp - pph - b_dt
    # PPN K-80..K-82
    ppn_k = (sum(neto_c[c] * PKENA[c] for c in C) + sum(afal.values())) * TPPN
    beli_b = sum(BH[t][m]['beli_rp'] for m in M)
    pool_tunai = sum(CO[t]['_']['pool_bayar'].values())
    energi = sum(CO[t][p]['en']['tot'] for p in P)
    ovh_tunai = pool_tunai + energi
    dasar_lain = ga_tot + ovh_tunai + kirim + promosi + listing + jual_khusus
    capex = sum(FA[t][a]['capex'] for a in A)
    ppn_m = (beli_b + dasar_lain + capex) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph25 = g('L1.13.PPH25', t); pph29 = g('L1.13.BAYAR_PPH29', t)
    pph_akhir = st['pph'] + pph - pph25 - pph29
    # modal kerja K-90..K-96
    ub = beli_b * (1 + TPPN * PMASUK) * g('L1.14.DPO_BAHAN') / D
    ul = dasar_lain * (1 + TPPN * PMASUK) * g('L1.14.DPO_LAIN') / D
    akr = (ga_tot + ovh_tunai) * g('L1.12.HARI_AKRUAL') / D
    pesangon = g('L1.9.BAYAR_PESANGON', t); ukur = g('L1.9.UKUR_ULANG', t)
    imb = st['imb'] + imbal - pesangon + ukur
    prov = st['prov'] + prov_beban - g('L1.12.PROVISI_PAKAI', t)
    pers_b = sum(BH[t][m]['ev'] for m in M); pers_w = sum(CO[t][p]['wip1'] for p in P); pers_j = sum(CO[t][p]['fg1'] for p in P)
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    um_pem = g('L1.14.UM_PEMASOK', t); um_pel = sum(g('L1.14.UM_PELANGGAN', t, c=c) for c in C)
    mka = sum(piut.values()) - sum(ckpn.values()) + pers_b + pers_w + pers_j + um_pem + PP[t]['akhir']
    mkl = ub + ul + um_pel + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + prov
    # arus kas K-103
    oci = -ukur
    op = lb + peny_tot + b_dt - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl']) - ukur
    hasil = sum(FA[t][a]['hasil'] for a in A)
    inv = hasil - capex
    cair = sum(g('L1.12.CAIR', t, f=f) for f in BJ); angs = sum(g('L1.12.ANGSURAN', t, f=f) for f in BJ)
    setmod = g('L1.13.SETOR_MODAL', t); div = g('L1.13.DIVIDEN', t)
    fin0 = cair - angs - LS[t]['pokok'] + setmod - div
    kas_pre = st['kas'] + op + inv + fin0
    rk0 = st['pin'][REV]; plafon = g('L1.12.PLAFON', f=REV)
    if kas_pre < KAS_MIN: rv = min(KAS_MIN - kas_pre, plafon - rk0)
    else: rv = -min(kas_pre - KAS_MIN, rk0)
    fin = fin0 + rv
    kas = kas_pre + rv
    # kas metode langsung (pemeriksaan independen)
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['harian'] - (SD[t][k]['ug'] - st['ug'][k]) +
                  SD[t][k]['bpjs'] - (SD[t][k]['ub'] - st['ubp'][k]) + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    masuk = (sum(neto_c[c] * (1 + PKENA[c] * TPPN) for c in C) - (sum(piut.values()) - sum(st['piut'].values()))
             + sum(afal.values()) * (1 + TPPN) + hasil + pdpt_bunga + lain_in + max(F(0), rv) + cair + setmod)
    keluar = (beli_b * (1 + TPPN * PMASUK) - (ub - st['ub']) + dasar_lain * (1 + TPPN * PMASUK) - (ul - st['ul']) - (akr - st['akr'])
              + komisi + sdm_kas + pesangon + PP[t]['bayar'] + capex * (1 + TPPN * PMASUK) + LS[t]['bayar']
              + sum(bunga.values()) + angs + setor + pph25 + pph29 + div + max(F(0), -rv) + alok_bersama)
    kas_langsung = st['kas'] + masuk - keluar
    # neraca K-102
    pin = dict(st['pin'])
    for f in BJ: pin[f] = st['pin'][f] + g('L1.12.CAIR', t, f=f) - g('L1.12.ANGSURAN', t, f=f)
    pin[REV] = rk0 + rv
    fa_h = sum(FA[t][a]['h'] for a in A); fa_ak = sum(FA[t][a]['ak'] for a in A); adp = sum(FA[t][a]['adp'] for a in A)
    sl = st['sl'] + lb - div
    akum_oci = st['oci'] + oci
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + dt
    liab = mkl + sum(pin.values()) + LS[t]['liab']
    ek = st['modal'] + setmod + sl + akum_oci
    R[t] = dict(rev=rev, neto_c=neto_c, afal=afal, pend=pend, kot_tot=kot_tot, pot_tot=pot_tot, kl_tot=kl_tot, ret_tot=ret_tot,
                hpp_p=hpp_p, idle=idle, afk=afk, hpp=hpp, vol_c=vol_c, kirim=kirim, komisi=komisi, promosi=promosi, listing=listing,
                piut=piut, ckpn=ckpn, bck=bck, peny_jual=peny_jual, bj=bj, ga=ga, ga_tot=ga_tot, peny_umum=peny_umum, imbal=imbal,
                bu=bu, laba_lepas=laba_lepas, lain_in=lain_in, lain=lain, ebit=ebit, peny_tot=peny_tot, ebitda=ebit + peny_tot,
                bunga=bunga, pdpt_bunga=pdpt_bunga, keu=keu, lsp=lsp, kor=kor, pkp=pkp, pph_ytd=pph_ytd, pph=pph, b_dt=b_dt, dt=dt,
                lb=lb, oci=oci, ppn_k=ppn_k, beli_b=beli_b, pool_tunai=pool_tunai, energi=energi, ovh_tunai=ovh_tunai,
                dasar_lain=dasar_lain, capex=capex, ppn_m=ppn_m, setor=setor, ppn_awal=st['ppn'], ppn_akhir=ppn_akhir,
                pph25=pph25, pph29=pph29, pph_awal=st['pph'], pph_akhir=pph_akhir, ub=ub, ul=ul, akr=akr, imb=imb, prov=prov,
                pesangon=pesangon, pers_b=pers_b, pers_w=pers_w, pers_j=pers_j, thr=thr, bon=bon, ug=ug, ubp=ubp,
                mka=mka, mkl=mkl, mka0=prev['mka'], mkl0=prev['mkl'], op=op, hasil=hasil, inv=inv, cair=cair, angs=angs,
                fin0=fin0, kas_pre=kas_pre, rv=rv, fin=fin, kas0=st['kas'], kas=kas, kas_langsung=kas_langsung,
                fa_h=fa_h, fa_ak=fa_ak, adp=adp, pin=pin, pin0=dict(st['pin']), sl=sl, sl0=st['sl'], div=div, akum_oci=akum_oci,
                aset=aset, liab=liab, ek=ek, rou=LS[t]['rou'], liab_sewa=LS[t]['liab'], prepaid=PP[t]['akhir'],
                modal=st['modal'] + setmod, sdm_kas=sdm_kas, um_pem=um_pem, um_pel=um_pel)
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, pin=pin, sl=sl,
              oci=akum_oci, prov=prov, dt=dt, modal=st['modal'] + setmod,
              ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K})
    prev = dict(mka=mka, mkl=mkl)

# ------------------------------------------------------------------ pemeriksaan sendiri
CHECK = []
for t in T:
    x = R[t]
    CHECK.append(dict(t=t, neraca=x['aset'] - x['liab'] - x['ek'], kas_langsung=x['kas'] - x['kas_langsung'],
                      kas=x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']))
    # mutasi bahan, WIP, FG, pool
    for m in M:
        b = BH[t][m]; assert b['sv'] + b['beli_rp'] - b['use_rp'] == b['ev']
    _ = CO[t]['_']
    alok_tot = sum(sum(CO[t][p]['alok'].values()) for p in P)
    assert alok_tot + _['idle'] == sum(_['pool'].values()), t
    assert sum(CO[t][p]['ovh_gerak'] for p in P) == _['gerak_tot']
    assert sum(CO[t][p]['upah']['tot'] for p in P) == _['Ltot']
    for p in P:
        c = CO[t][p]; assert c['fg0'] + c['sel'] - c['hpp'] - c['afk'] == c['fg1']
