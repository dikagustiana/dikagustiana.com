# Hitung tangan KUNCI PRD-47 (penyusun kunci), langsung dari KEBIJAKAN.md + masukan/ apa adanya.
# Tidak membaca registry, mesin, paket, atau berkas terlarang. Presisi penuh (Fraction); pembulatan hanya saat menulis.
import csv, math
from fractions import Fraction as F

OUT = '/home/claude/backtest/PRD-47'
MAS = OUT + '/masukan'
T = ['2027-01', '2027-02', '2027-03']

# ------------------------------------------------------------------ baca masukan
def rd(path): return list(csv.DictReader(open(path, encoding='utf-8')))
ANG = rd(MAS + '/anggota.csv')
def mem(dim, lingkup): return [r['anggota'] for r in ANG if r['dimensi'] == dim and r['lingkup'] == lingkup]
DAYS = {r['periode']: int(r['hari_kalender']) for r in rd(MAS + '/periode.csv')}

def pidx(s):
    if not s: return frozenset()
    return frozenset(tuple(kv.split('=', 1)) for kv in s.split('|'))
def num(v):
    try: return F(v)
    except (ValueError, ZeroDivisionError): return v
ISI = {}
for r in rd(MAS + '/isian.csv'):
    ISI.setdefault((r['id'], pidx(r['indeks'])), {})[r['periode']] = num(r['nilai'])
def g(id_, t=None, **kw):
    """nilai isian; periode menimpa '*'; kosong = 0 (K-04)"""
    d = ISI.get((id_, frozenset(kw.items())))
    if d is None: return F(0)
    if t is not None and t in d: return d[t]
    return d.get('*', F(0))
def gs(id_, t=None, **kw):
    d = ISI.get((id_, frozenset(kw.items())))
    if d is None: return None
    if t is not None and t in d: return d[t]
    return d.get('*')
SA = {}
for r in rd(MAS + '/saldo_awal.csv'): SA[(r['id'], pidx(r['indeks']))] = F(r['nilai'])
def sa(id_, **kw): return SA.get((id_, frozenset(kw.items())), F(0))
TB0 = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}

# ------------------------------------------------------------------ anggota
CL = mem('c', 'L1')                       # lima kanal lapis umum
P = mem('p', 'E2'); C2 = mem('c', 'E2'); S2 = mem('s', 'E2'); M2 = mem('m', 'E2'); J2 = mem('j', 'E2'); G2 = mem('g', 'E2')
R7 = mem('r', 'E7'); I7 = mem('i', 'E7'); C7 = mem('c', 'E7'); M7 = mem('m', 'E7'); S7 = mem('s', 'E7'); G7 = mem('g', 'E7')
K = mem('k', 'L1'); DEPT = mem('d', 'L1'); A = mem('a', 'L1'); SEWA = mem('l', 'L1')[0]; FAS = mem('f', 'L1')
RM, PUTUS, PASOK = 'penjualan ready mix', 'penjualan precast putus', 'pasokan ke kontrak precast'
PS, PP_ = 'precast struktur', 'precast pelat dan dinding'
BETON = [p for p in P if p not in (PS, PP_)]
EL_S, EL_P, GROUT = 'elemen struktur', 'elemen pelat dan dinding', 'grout dan bahan sambung'
GED, INF = R7
I_S, I_P, I_G = I7
BAT, CET, CUR = S2

def mi(ym): y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
def nxt(i): return T[i + 1] if i < 2 else T[i]        # K-03
def ti(t): return T.index(t)

# ------------------------------------------------------------------ K-05, K-07, K-08
HK = {t: DAYS[t] - g('L1.1.HARI_LIBUR', t) for t in T}
IINF, IUPAH = {}, {}
a_, b_ = F(1), F(1)
for t in T:
    a_ *= 1 + g('L1.1.INFLASI', t); b_ *= 1 + g('L1.1.NAIK_UPAH', t); IINF[t] = a_; IUPAH[t] = b_
SK = {t: {k: g('L1.17.SKEN_' + k, t) for k in ('VOL', 'HARGA', 'BAHAN', 'ENERGI', 'UPAH')} for t in T}
TARIF_JAM = {t: g('L1.9.TARIF_JAM_HARIAN', t) for t in T}

# ================================================================== 1. KONTRAK: volume dan material (K-113, K-120, K-124..K-127)
CV = {t: {} for t in T}
vo_kum = {(r, i): F(0) for r in R7 for i in I7}   # saldo awal VOL_VO_KUM nol
for t in T:
    x = CV[t]
    x['vol'] = {}; x['vo'] = {}
    for r in R7:
        for i in I7:
            vo = g('L2.E7.VOL_VO', t, r=r, i=i)
            x['vol'][(r, i)] = g('L3.PRD47.VOL_PASANG', t, r=r, i=i) * g('L3.PRD47.PORSI_PASANG_BULAN', t, r=r, i=i) * (1 + SK[t]['VOL']) + vo
            x['vo'][(r, i)] = vo
            vo_kum[(r, i)] += vo
    x['vo_kum'] = dict(vo_kum)
    # K-120 pemakaian material
    x['koef'] = {(i, m): g('L3.PRD47.KOEF_ELEMEN', t, i=i, m=m) for i in I7 for m in M7}
    x['pakai_std'] = {(r, i, m): x['vol'][(r, i)] * x['koef'][(i, m)] for r in R7 for i in I7 for m in M7}
    x['pakai'] = {k: v * (1 + g('L2.E7.SELISIH_PAKAI', t, m=k[2])) for k, v in x['pakai_std'].items()}
    x['pakai_m'] = {m: sum(x['pakai'][(r, i, m)] for r in R7 for i in I7) for m in M7}
    # K-124 subkon
    x['psub'] = {(r, i): g('L3.PRD47.PORSI_SUBKON_PASANG', t, r=r, i=i) for r in R7 for i in I7}
    x['subkon'] = {(r, i): x['vol'][(r, i)] * x['psub'][(r, i)] * g('L3.PRD47.HARGA_SUBKON_PASANG', t, r=r, i=i) for r in R7 for i in I7}
    # K-125 sumber daya
    x['avail'] = {s: HK[t] * g('L2.E7.SHIFT', t, s=s) * g('L2.E7.JAM_SHIFT', t, s=s) * g('L2.E7.UNIT_SD', t, s=s) * (1 - g('L2.E7.HENTI_PCT', t, s=s)) for s in S7}
    x['jam_rs'] = {(r, s): sum(x['vol'][(r, i)] * g('L2.E7.JAM_SD_UNIT', t, i=i, s=s) for i in I7) for r in R7 for s in S7}
    x['jamsd_r'] = {r: sum(x['jam_rs'][(r, s)] for s in S7) for r in R7}
    x['own_s'] = {s: sum(x['jam_rs'][(r, s)] for r in R7) * (1 - g('L2.E7.PORSI_SEWA', t, s=s)) for s in S7}
    x['util'] = {s: (x['own_s'][s] / x['avail'][s] if x['avail'][s] else F(0)) for s in S7}
    x['umax'] = max(x['util'].values())
    x['fs'] = min(F(1), x['umax'] / g('L2.E7.KAP_NORMAL', t))
    x['sewa'] = {(r, i): sum(x['vol'][(r, i)] * g('L2.E7.JAM_SD_UNIT', t, i=i, s=s) * g('L2.E7.PORSI_SEWA', t, s=s) * g('L2.E7.TARIF_SEWA', t, s=s) for s in S7)
                 for r in R7 for i in I7}
    # K-127 jam orang
    x['jo'] = {(r, i): x['vol'][(r, i)] * g('L2.E7.JAM_ORANG_UNIT', t, i=i) * (1 - x['psub'][(r, i)]) for r in R7 for i in I7}
    x['jo_r'] = {r: sum(x['jo'][(r, i)] for i in I7) for r in R7}
    x['jo_tot'] = sum(x['jo_r'].values())
    x['sendiri'] = {i: sum(x['vol'][(r, i)] * (1 - x['psub'][(r, i)]) for r in R7) for i in I7}
    # K-128 upah harian dan borongan kontrak
    basis = {i: gs('L2.E7.BASIS_UPAH', t, i=i) for i in I7}
    jam_part = sum(x['jo'][(r, i)] for r in R7 for i in I7 if basis[i] == 'JAM') * TARIF_JAM[t]
    bor_part = sum(x['sendiri'][i] * g('L2.E7.TARIF_BORONG', t, i=i) for i in I7 if basis[i] == 'BORONG')
    x['upah_var'] = (jam_part + bor_part) * IUPAH[t] * (1 + SK[t]['UPAH'])
    x['mobil'] = {r: g('L2.E7.MOBIL_DEMOB', t, r=r) for r in R7}

# ================================================================== 2. PLANT: volume, produksi, kapasitas, bahan, energi
PV_ = {t: {} for t in T}
for t in T:
    x = PV_[t]; cv = CV[t]
    vol = {}
    for p in P:
        for c in C2:
            v = F(0)
            if c == RM and p in BETON:
                v = g('L3.PRD47.M3_DIMINTA', t, p=p, c=c) * (1 - g('L3.PRD47.TOLAK_PCT', t, p=p, c=c)) * (1 + SK[t]['VOL'])
            elif c == PUTUS and p in (PS, PP_):
                v = g('L3.PRD47.UNIT_PUTUS', t, p=p) * (1 + SK[t]['VOL'])
            elif c == PASOK and p in (PS, PP_):
                el = EL_S if p == PS else EL_P
                f_ = 1 + SK[t]['VOL']
                v = (cv['pakai_m'][el] / f_ * f_) if f_ else F(0)
            vol[(p, c)] = v
    x['vol'] = vol
    x['jual'] = {p: sum(vol[(p, c)] for c in C2) for p in P}
    x['diterima'] = {(p, c): (g('L3.PRD47.M3_DIMINTA', t, p=p, c=c) * (1 - g('L3.PRD47.TOLAK_PCT', t, p=p, c=c)) if (c == RM and p in BETON) else F(0))
                     for p in P for c in C2}

# K-23 rencana barang jadi
stok = {p: sa('L2.E2.STOK_JADI_UNIT', p=p) for p in P}
for i, t in enumerate(T):
    x = PV_[t]; x['fg'] = {}
    for p in P:
        aw = stok[p]
        target = PV_[nxt(i)]['jual'][p] * g('L3.PRD47.DIO_YARD', t, p=p) / DAYS[t]
        hapus = aw * g('L3.PRD47.HAPUS_YARD', t, p=p)
        prod = max(F(0), x['jual'][p] + target + hapus - aw)
        ak = aw + prod - x['jual'][p] - hapus
        x['fg'][p] = dict(awal=aw, target=target, hapus=hapus, prod=prod, akhir=ak)
        stok[p] = ak

# K-21, K-21a, K-20, K-22, K-22a
for t in T:
    x = PV_[t]
    lewat = {(p, s): gs('L2.E2.TIDAK_LEWAT', t, p=p, s=s) != 'YA' for p in P for s in S2}
    rej = {}
    for p in P:
        rej[(p, BAT)] = g('L3.PRD47.KEMBALI_PCT', t, p=p)
        rej[(p, CET)] = g('L3.PRD47.REJECT_CETAK', t, p=p)
        rej[(p, CUR)] = g('L3.PRD47.REJECT_UJI', t, p=p)
    uin, uout, hilir = {}, {}, {}
    for p in P:
        prod = x['fg'][p]['prod']
        for k_, s in enumerate(S2):
            fh = F(1)
            for s2 in S2[k_:]:
                if lewat[(p, s2)]: fh *= 1 - rej[(p, s2)]
            hilir[(p, s)] = fh
            uin[(p, s)] = prod / fh if lewat[(p, s)] else F(0)
            uout[(p, s)] = uin[(p, s)] * (1 - rej[(p, s)])
    x.update(lewat=lewat, rej=rej, uin=uin, uout=uout, hilir=hilir)
    x['input_prod'] = {p: uin[(p, BAT)] for p in P}
    x['avail'] = {s: HK[t] * g('L3.PRD47.SHIFT_HARI', t, s=s) * g('L3.PRD47.JAM_PER_SHIFT', t, s=s) * g('L3.PRD47.LINI', t, s=s)
                  * (1 - g('L3.PRD47.HENTI_STASIUN', t, s=s)) for s in S2}
    x['jm_ps'] = {(p, s): uin[(p, s)] * g('L3.PRD47.JAM_MESIN_UNIT', t, p=p, s=s) for p in P for s in S2}
    x['jo_ps'] = {(p, s): uin[(p, s)] * g('L3.PRD47.JAM_ORANG_UNIT', t, p=p, s=s) for p in P for s in S2}
    x['jm_s'] = {s: sum(x['jm_ps'][(p, s)] for p in P) for s in S2}
    x['jm_p'] = {p: sum(x['jm_ps'][(p, s)] for s in S2) for p in P}
    x['jo_p'] = {p: sum(x['jo_ps'][(p, s)] for s in S2) for p in P}
    x['util'] = {s: (x['jm_s'][s] / x['avail'][s] if x['avail'][s] else F(0)) for s in S2}
    x['umax'] = max(x['util'].values())
    x['penentu'] = max(S2, key=lambda s: x['util'][s])
    x['fs'] = min(F(1), x['umax'] / g('L2.E2.KAP_NORMAL', t))
    x['shift'], x['bshift'] = {}, {}
    for s in S2:
        cad = g('L2.E2.SHIFT_CADANGAN', t, s=s)
        satu = HK[t] * g('L3.PRD47.JAM_PER_SHIFT', t, s=s) * g('L3.PRD47.LINI', t, s=s) * (1 - g('L3.PRD47.HENTI_STASIUN', t, s=s))
        kurang = max(F(0), x['jm_s'][s] - x['avail'][s])
        n = min(cad, F(math.ceil(kurang / satu))) if (cad and satu) else F(0)
        x['shift'][s] = n
        x['bshift'][s] = n * g('L2.E2.BIAYA_SHIFT_DASAR', t, s=s) * IUPAH[t] * (1 + SK[t]['UPAH'])
    # K-33 butir 1: upah harian dan borongan plant per produk
    basis = {s: gs('L3.PRD47.BASIS_UPAH', t, s=s) for s in S2}
    x['basis'] = basis
    x['uvar_p'] = {}
    for p in P:
        v = F(0)
        for s in S2:
            if basis[s] == 'JAM': v += x['jo_ps'][(p, s)] * TARIF_JAM[t]
            elif basis[s] == 'BORONG': v += uout[(p, s)] * g('L2.E2.TARIF_BORONG', t, s=s)
        x['uvar_p'][p] = v * IUPAH[t] * (1 + SK[t]['UPAH'])
    x['uvar'] = sum(x['uvar_p'].values())
    x['shift_p'] = {p: sum((x['bshift'][s] * x['jm_ps'][(p, s)] / x['jm_s'][s]) if x['jm_s'][s] else F(0) for s in S2) for p in P}
    x['shift_tot'] = sum(x['bshift'].values())
    # K-28 energi
    x['en_p'] = {p: sum(uout[(p, s)] * g('L3.PRD47.ENERGI_UNIT', t, p=p, s=s, j=j) * g('L3.PRD47.HARGA_ENERGI', t, j=j) * IINF[t] * (1 + SK[t]['ENERGI'])
                        for s in S2 for j in J2) for p in P}

# K-24..K-27 bahan
for t in T:
    x = PV_[t]
    x['pakai_pm'] = {(p, m): x['input_prod'][p] * g('L3.PRD47.MIX_DESIGN', t, p=p, m=m) * (1 - g('L2.E2.REWORK_PCT', t, p=p))
                     * (1 + g('L3.PRD47.VARIAN_BAHAN', t, m=m)) for p in P for m in M2}
    x['pakai_m'] = {m: sum(x['pakai_pm'][(p, m)] for p in P) for m in M2}
sq = {m: sa('L2.E2.STOK_UNIT', m=m) for m in M2}; sv = {m: sa('L2.E2.SALDO_BAHAN', m=m) for m in M2}
for i, t in enumerate(T):
    x = PV_[t]; x['bh'] = {}
    for m in M2:
        use = x['pakai_m'][m]
        target = PV_[nxt(i)]['pakai_m'][m] * g('L3.PRD47.HARI_STOK_BAHAN', t, m=m) / DAYS[t]
        beli = max(F(0), use + target - sq[m])
        h = g('L3.PRD47.HARGA_BELI', t, m=m) * (1 + SK[t]['BAHAN'])
        beli_rp = beli * h
        avg = (sv[m] + beli_rp) / (sq[m] + beli) if (sq[m] + beli) else F(0)
        use_rp = use * avg
        x['bh'][m] = dict(sq=sq[m], sv=sv[m], use=use, target=target, beli=beli, h=h, beli_rp=beli_rp, avg=avg, use_rp=use_rp,
                          eq=sq[m] + beli - use, ev=sv[m] + beli_rp - use_rp)
        sq[m], sv[m] = sq[m] + beli - use, sv[m] + beli_rp - use_rp
    x['bahan_p'] = {p: sum(x['pakai_pm'][(p, m)] * x['bh'][m]['avg'] for m in M2) for p in P}
    x['beli_rp'] = sum(x['bh'][m]['beli_rp'] for m in M2)

# ================================================================== 3. ASET TETAP, SEWA, PREPAID (K-60..K-65)
FA = {t: {} for t in T}
for a in A:
    tuj = gs('L1.11.TUJUAN', None, a=a); umur = g('L1.11.UMUR', None, a=a); sisa = g('L1.11.NILAI_SISA', None, a=a)
    tgl = gs('L1.11.TGL', None, a=a); siap = gs('L1.11.BULAN_SIAP', None, a=a); lepas = gs('L1.11.BULAN_LEPAS', None, a=a)
    harga, akum, adp = sa('L1.11.HARGA', a=a), sa('L1.11.AKUM', a=a), sa('L1.11.ADP', a=a)
    for t in T:
        d = dict(h0=harga, ak0=akum, adp0=adp, capex=g('L1.11.CAPEX', t, a=a), peny=F(0), lepas_h=F(0), lepas_ak=F(0),
                 hasil=g('L1.11.HASIL_JUAL', t, a=a), laba=F(0), pindah=F(0), tuj=tuj)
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
        d.update(h=harga, ak=akum, adp=adp)
        FA[t][a] = d
LS = {}
liab, rou = sa('L1.12.LIAB_SEWA', l=SEWA), sa('L1.12.ROU', l=SEWA)
mulai = gs('L1.12.MULAI_SEWA', None, l=SEWA); masa = int(g('L1.12.MASA_SEWA', None, l=SEWA)); disk = g('L1.12.DISKONTO', None, l=SEWA)
rr = disk / 12
PVL = F(0)
for t in T:
    d = dict(liab0=liab, rou0=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0))
    if mi(mulai) <= mi(t) < mi(mulai) + masa:
        if t == mulai:
            bayar0 = g('L1.12.BAYAR_SEWA', t, l=SEWA)
            PVL = sum(bayar0 / (1 + rr) ** k for k in range(masa))       # anuitas di muka
            d['tambah'] = PVL; liab += PVL; rou += PVL
        else:
            d['bunga'] = liab * rr; liab += d['bunga']
        d['bayar'] = g('L1.12.BAYAR_SEWA', t, l=SEWA); liab -= d['bayar']
        d['peny'] = PVL / masa; rou -= d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'], tuj=gs('L1.12.TUJUAN_SEWA', None, l=SEWA))
    LS[t] = d
PPD = {}
pre = sa('L1.12.PREPAID_SALDO'); pre0 = pre
masa_m = g('L1.12.MASA_MANFAAT'); sisa_aw = g('L1.12.SISA_MASA_AWAL')
cicil_aw = pre0 / (sisa_aw if sisa_aw else masa_m) if (sisa_aw or masa_m) else F(0)
sisa_open = pre0
for t in T:
    am_open = min(cicil_aw, sisa_open); sisa_open -= am_open
    am_new = F(0)
    for tb in T:
        v = g('L1.12.PREPAID_BAYAR', tb)
        if v and mi(tb) <= mi(t) < mi(tb) + int(masa_m): am_new += v / masa_m
    bayar = g('L1.12.PREPAID_BAYAR', t)
    PPD[t] = dict(awal=pre, bayar=bayar, am_open=am_open, am_new=am_new, amort=am_open + am_new, akhir=pre + bayar - am_open - am_new)
    pre = PPD[t]['akhir']
def peny_tuj(t, u):
    return sum(FA[t][a]['peny'] for a in A if FA[t][a]['tuj'] == u) + (LS[t]['peny'] if LS[t]['tuj'] == u else F(0))

# ================================================================== 4. SDM lapis umum (K-50..K-58)
SD = {t: {} for t in T}
thr_b = {k: sa('L1.9.UTANG_THR', k=k) for k in K}; bon_b = {k: sa('L1.9.UTANG_BONUS', k=k) for k in K}
for t in T:
    nmon = int(t[-2:])
    bln_thr = g('L1.9.BULAN_THR', t); bln_bon = g('L1.9.BULAN_BONUS', t)
    for k in K:
        hc = g('L1.9.HC_DASAR', t, k=k) + g('L1.9.HC_KHUSUS', t, k=k)
        dasar = (g('L1.9.GAJI_POKOK', t, k=k) + g('L1.9.TUNJANGAN', t, k=k)) * IUPAH[t] * (1 + SK[t]['UPAH'])
        gaji = hc * dasar * (1 + g('L1.9.LEMBUR_PCT', t, k=k))
        harian = F(0)
        if k == 'LANGSUNG':
            harian = PV_[t]['uvar'] + PV_[t]['shift_tot'] + CV[t]['upah_var']
        thr = hc * dasar * g('L1.9.FAKTOR_THR', t, k=k) / 12
        bon = hc * dasar * g('L1.9.FAKTOR_BONUS', t, k=k) / 12
        def iur(prog, bataskey):
            bt = g('L1.9.BATAS_' + bataskey, t)
            return hc * (min(dasar, bt) if bt else dasar) * g('L1.9.TARIF_' + prog, t)
        kes, jht, jkk, jkm, jp = iur('KES', 'KES'), iur('JHT', 'JHT'), iur('JKK', 'JKK'), iur('JKM', 'JKM'), iur('JP', 'JP')
        bpjs = kes + jht + jkk + jkm + jp
        thr_aw = thr_b[k]; thr_bayar = thr_aw + thr if nmon == bln_thr else F(0); thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]; bon_bayar = bon_aw + bon if nmon == bln_bon else F(0); bon_b[k] = bon_aw + bon - bon_bayar
        tot = gaji + harian + thr + bon + bpjs
        ug = (gaji + harian) * g('L1.9.HARI_BAYAR_GAJI', t) / DAYS[t]
        ub = bpjs * g('L1.9.HARI_BAYAR_BPJS', t) / DAYS[t]
        SD[t][k] = dict(hc=hc, dasar=dasar, gaji=gaji, harian=harian, thr=thr, bon=bon, kes=kes, jht=jht, jkk=jkk, jkm=jkm, jp=jp,
                        bpjs=bpjs, tot=tot, ug=ug, ub=ub, thr_bayar=thr_bayar, thr_ak=thr_b[k], bon_bayar=bon_bayar, bon_ak=bon_b[k])

# ================================================================== 5. BIAYA PRODUK PLANT (K-29..K-37)
PB2 = g('L3.PRD47.PORSI_BERSAMA_E2'); PB7 = g('L3.PRD47.PORSI_BERSAMA_E7')
POOL2_DASAR = {'listrik plant umum': 'L2.E2.POOL_LISTRIK_DASAR', 'air dan utilitas plant': 'L2.E2.POOL_AIR_DASAR',
               'pemeliharaan mesin plant': 'L2.E2.POOL_PEML_MESIN_DASAR', 'pemeliharaan bangunan plant': 'L2.E2.POOL_PEML_BANG_DASAR',
               'rumah tangga plant': 'L2.E2.POOL_RT_PABRIK_DASAR', 'mutu dan laboratorium': 'L2.E2.POOL_MUTU_DASAR',
               'asuransi plant': 'L2.E2.POOL_ASURANSI_PABRIK_DASAR'}
POOL2_TARIF = {'listrik plant umum': 'L2.E2.POOL_LISTRIK_TARIF', 'air dan utilitas plant': 'L2.E2.POOL_AIR_TARIF',
               'pemeliharaan mesin plant': 'L2.E2.POOL_PEML_MESIN_TARIF'}
BASIS2 = {G2[0]: 'jo', G2[1]: 'jo', G2[2]: 'jm', G2[3]: 'jm', G2[4]: 'jm', G2[5]: 'jm', G2[6]: 'luas', G2[7]: 'jo', G2[8]: 'vol', G2[9]: 'jm'}
CO = {t: {} for t in T}
wip_b = {p: sa('L2.E2.SALDO_WIP', p=p) for p in P}; fgv_b = {p: sa('L2.E2.SALDO_JADI', p=p) for p in P}
for t in T:
    x = PV_[t]; I = IINF[t]; c = {}
    pool = {G2[0]: SD[t]['TIDAK_LANGSUNG']['tot'] * PB2, G2[1]: SD[t]['STAF_PABRIK']['tot'] * PB2, G2[2]: peny_tuj(t, 'PABRIK') * PB2}
    for g_, id_ in POOL2_DASAR.items():
        f_ = (1 + SK[t]['ENERGI']) if g_ == 'listrik plant umum' else 1
        pool[g_] = g(id_, t) * I * f_
    jm_tot = sum(x['jm_p'].values())
    gerak = {}
    for g_, id_ in POOL2_TARIF.items():
        f_ = (1 + SK[t]['ENERGI']) if g_ == 'listrik plant umum' else 1
        gerak[g_] = g(id_, t) * jm_tot * I * f_
    bases = {'jo': x['jo_p'], 'jm': x['jm_p'], 'luas': {p: g('L2.E2.LUAS_PRODUK', t, p=p) for p in P},
             'vol': {p: x['fg'][p]['prod'] for p in P}}
    var = {g_: pool[g_] * g('L2.E2.POOL_VAR_PCT', t, g=g_) for g_ in G2}
    tet = {g_: pool[g_] - var[g_] for g_ in G2}
    serap = {g_: tet[g_] * x['fs'] for g_ in G2}
    idle = F(0); alok = {p: {} for p in P}
    for g_ in G2:
        b = bases[BASIS2[g_]]; bt = sum(b.values())
        if bt:
            idle += tet[g_] - serap[g_]
            for p in P: alok[p][g_] = (var[g_] + serap[g_]) * b[p] / bt
        else:
            idle += var[g_] + tet[g_]
            for p in P: alok[p][g_] = F(0)
    gerak_p = {p: (sum(gerak.values()) * x['jm_p'][p] / jm_tot if jm_tot else F(0)) for p in P}
    if not jm_tot: idle += sum(gerak.values())
    # K-33 upah langsung
    L70 = SD[t]['LANGSUNG']['tot'] * PB2
    sisa = L70 - (x['uvar'] + x['shift_tot'])
    jo_tot = sum(x['jo_p'].values())
    upah = {p: x['uvar_p'][p] + x['shift_p'][p] + sisa * x['jo_p'][p] / jo_tot for p in P}
    c['_'] = dict(pool=pool, gerak=gerak, var=var, tet=tet, serap=serap, idle=idle, alok=alok, gerak_p=gerak_p, L70=L70, sisa=sisa,
                  jo_tot=jo_tot, jm_tot=jm_tot, bases=bases)
    for p in P:
        ovh = sum(alok[p].values()) + gerak_p[p]
        biaya = x['bahan_p'][p] + upah[p] + x['en_p'][p] + ovh
        wip1 = biaya * g('L2.E2.HARI_WIP', t, p=p) / DAYS[t]
        sel = biaya + wip_b[p] - wip1
        fg = x['fg'][p]
        den = fg['awal'] + fg['prod']
        cpp = (fgv_b[p] + sel) / den if den else F(0)
        hpp = x['jual'][p] * cpp; afk = fg['hapus'] * cpp
        fg1 = fgv_b[p] + sel - hpp - afk
        c[p] = dict(bahan=x['bahan_p'][p], upah=upah[p], en=x['en_p'][p], ovh=ovh, biaya=biaya, wip0=wip_b[p], wip1=wip1, sel=sel,
                    fg0=fgv_b[p], cpp=cpp, hpp=hpp, afk=afk, fg1=fg1)
        wip_b[p] = wip1; fgv_b[p] = fg1
    c['_']['hpp_p'] = sum(c[p]['hpp'] for p in P); c['_']['afk'] = sum(c[p]['afk'] for p in P)
    c['_']['bp_plant'] = c['_']['hpp_p'] + idle + c['_']['afk']
    c['_']['ovh_tunai'] = sum(pool[g_] for g_ in POOL2_DASAR) + sum(gerak.values()) + sum(x['en_p'].values())
    c['_']['pers'] = sum(x['bh'][m]['ev'] for m in M2) + sum(c[p]['wip1'] for p in P) + sum(c[p]['fg1'] for p in P)
    CO[t] = c
    # K-10a..K-16 pendapatan plant
    rev = {}
    for p in P:
        for cc in C2:
            v = x['vol'][(p, cc)]
            h = (c[p]['cpp'] if cc == PASOK else g('L3.PRD47.HARGA_MUTU', t, p=p, c=cc)) * (1 + SK[t]['HARGA'])
            kot = v * h
            pot = kot * g('L3.PRD47.DISKON_MUTU', t, p=p, c=cc)
            kl = kot * g('L3.PRD47.KLAIM_MUTU', t, p=p, c=cc)
            ret = (kot - pot) * g('L2.E2.RETUR_PCT', t, p=p, c=cc)
            rev[(p, cc)] = dict(v=v, h=h, kot=kot, pot=pot, kl=kl, ret=ret, neto=kot - pot - kl - ret)
    x['rev'] = rev
    x['neto_c'] = {cc: sum(rev[(p, cc)]['neto'] for p in P) for cc in C2}
    x['pint'] = {cc: (g('L3.PRD47.PORSI_INTERNAL_PASOK', t) if cc == PASOK else g('L2.E2.PORSI_INTERNAL', t, c=cc)) for cc in C2}
    x['dasar_c'] = {cc: x['neto_c'][cc] * (1 - x['pint'][cc]) for cc in C2}
    x['internal'] = sum(x['neto_c'][cc] * x['pint'][cc] for cc in C2)
    x['vol_c'] = {cc: sum(x['vol'][(p, cc)] for p in P) for cc in C2}
    x['kirim_c'] = {cc: x['vol_c'][cc] * g('L3.PRD47.KIRIM_PER_M3', t, c=cc) for cc in C2}
    x['kirim'] = sum(x['kirim_c'].values())

# ================================================================== 6. KONTRAK: anggaran, nilai, biaya, progres, pendapatan, termin
POOL7_DASAR = {G7[3]: 'L2.E7.POOL_KANTOR_LAP_DASAR', G7[4]: 'L2.E7.POOL_UTIL_LAP_DASAR', G7[5]: 'L2.E7.POOL_PEML_ALAT_DASAR',
               G7[6]: 'L2.E7.POOL_KESELAMATAN_DASAR', G7[7]: 'L2.E7.POOL_ASURANSI_CAR_DASAR', G7[8]: 'L2.E7.POOL_PENGAMANAN_DASAR',
               G7[9]: 'L2.E7.POOL_UJI_MUTU_DASAR'}
BASIS7 = {G7[0]: 'jo', G7[1]: 'jo', G7[2]: 'jsd', G7[3]: 'luas', G7[4]: 'jsd', G7[5]: 'jsd', G7[6]: 'jo', G7[7]: 'ev', G7[8]: 'luas', G7[9]: 'ev'}
KC = {t: {} for t in T}
st7 = {r: dict(vo_sah_kum=sa('L2.E7.VO_SAH_KUM', r=r), ev_kum=sa('L2.E7.EV_KUM', r=r), biaya_kum=sa('L2.E7.BIAYA_KUM', r=r),
               pdpt_kum=sa('L2.E7.PDPT_KUM', r=r), um=sa('L2.E7.UM_SALDO', r=r), ret=sa('L2.E7.RETENSI_SALDO', r=r),
               neto=sa('L2.E7.NETO_KONTRAK', r=r), peml=sa('L2.E7.PROVISI_PEML', r=r), rugi=sa('L2.E7.RUGI_KONTRAK_SALDO', r=r))
       for r in R7}
# K-111 (revisi 10): nilai kontrak dari anggaran terkunci sejak kontrak berlaku; keadaan akhir bulan lalu
berlaku = {r: sa('L2.E7.KONTRAK_BERLAKU', r=r) != 0 for r in R7}
nka_lalu = {r: sa('L2.E7.NILAI_KONTRAK_AWAL', r=r) for r in R7}
mq = {m: sa('L2.E7.STOK_UNIT', m=m) for m in M7}; mv = {m: sa('L2.E7.SALDO_MATERIAL', m=m) for m in M7}
mcad = {m: sa('L2.E7.CAD_USANG_BAHAN', m=m) for m in M7}
for i_, t in enumerate(T):
    cv = CV[t]; I = IINF[t]; x = KC[t]
    cpp = {EL_S: CO[t][PS]['cpp'], EL_P: CO[t][PP_]['cpp']}
    # K-110
    acuan = {EL_S: cpp[EL_S], EL_P: cpp[EL_P], GROUT: g('L3.PRD47.HARGA_GROUT', t)}
    bahan_u = {i: sum(cv['koef'][(i, m)] * acuan[m] for m in M7) for i in I7}
    blu = {(r, i): bahan_u[i] + g('L3.PRD47.RAP_PASANG', t, r=r, i=i) + g('L3.PRD47.RAP_ALAT_PASANG', t, r=r, i=i) for r in R7 for i in I7}
    vrap = {(r, i): g('L3.PRD47.VOL_PASANG', t, r=r, i=i) for r in R7 for i in I7}
    abl = {(r, i): vrap[(r, i)] * blu[(r, i)] for r in R7 for i in I7}
    abl_r = {r: sum(abl[(r, i)] for i in I7) for r in R7}
    ovh_rap = {r: g('L3.PRD47.RAP_OVH_PASANG', t, r=r) for r in R7}
    rap = {r: abl_r[r] + ovh_rap[r] for r in R7}
    # K-111
    rab = {r: rap[r] / (1 - g('L3.PRD47.MARKUP_KONTRAK', t, r=r)) * (1 + SK[t]['HARGA']) for r in R7}
    nka = {}
    for r in R7:
        lg = gs('L2.E7.NILAI_KONTRAK_LANGSUNG', t, r=r)
        if lg is not None: nka[r] = F(lg)                       # nilai langsung mengikuti isian tiap bulan
        elif berlaku[r]: nka[r] = nka_lalu[r]                   # terkunci
        else: nka[r] = rab[r] * (1 - g('L2.E7.DISKON_NEGO', t, r=r))
    for r in R7:
        nka_lalu[r] = nka[r]
        if gs('L3.PRD47.BULAN_TTD', t, r=r) == t or (i_ == 0 and sa('L2.E7.BUKU_PESANAN', r=r) != 0): berlaku[r] = True
    # K-112
    hk_i = {(r, i): nka[r] * blu[(r, i)] / abl_r[r] for r in R7 for i in I7}
    vo_val, vo_sah, nke = {}, {}, {}
    for r in R7:
        vv = F(0)
        for i in I7:
            hvo = gs('L2.E7.HARGA_VO', t, r=r, i=i)
            hv = F(hvo) if hvo is not None else hk_i[(r, i)]
            vv += cv['vo'][(r, i)] * hv
        vo_val[r] = vv; vo_sah[r] = vv * g('L2.E7.VO_SAH_PCT', t, r=r)
        st7[r]['vo_sah_kum'] += vo_sah[r]
        nke[r] = nka[r] + st7[r]['vo_sah_kum']
    # K-113
    ev = {r: sum(cv['vol'][(r, i)] * blu[(r, i)] for i in I7) for r in R7}
    abl_vo = {r: sum((vrap[(r, i)] + cv['vo_kum'][(r, i)]) * blu[(r, i)] for i in I7) for r in R7}
    ev_kum = {}
    for r in R7:
        st7[r]['ev_kum'] += ev[r]; ev_kum[r] = st7[r]['ev_kum']
    prog = {r: ev_kum[r] / abl_vo[r] for r in R7}
    # K-121..K-123 material
    mat = {}
    for m in M7:
        use = cv['pakai_m'][m]
        target = CV[nxt(i_)]['pakai_m'][m] * g('L2.E7.DIO_BAHAN', t, m=m) / DAYS[t]
        terima = max(F(0), use + target - mq[m])
        h = g('L2.E7.HARGA_LOKAL', t, m=m) * (1 + SK[t]['BAHAN'])
        nilai = terima * h
        avg = (mv[m] + nilai) / (mq[m] + terima) if (mq[m] + terima) else F(0)
        pasang = use * avg
        eq = mq[m] + terima - use; ev_ = mv[m] + nilai - pasang
        cad = ev_ * g('L2.E7.USANG_BAHAN_PCT', t, m=m)
        mat[m] = dict(q0=mq[m], v0=mv[m], use=use, target=target, terima=terima, h=h, nilai=nilai, avg=avg, pasang=pasang, eq=eq, ev=ev_,
                      cad0=mcad[m], cad=cad, nrv=cad - mcad[m])
        mq[m], mv[m], mcad[m] = eq, ev_, cad
    bmat_r = {r: sum(cv['pakai'][(r, i, m)] * mat[m]['avg'] for i in I7 for m in M7) for r in R7}
    # K-129..K-132 pool lapangan
    pool = {G7[0]: SD[t]['TIDAK_LANGSUNG']['tot'] * PB7, G7[1]: SD[t]['STAF_PABRIK']['tot'] * PB7, G7[2]: peny_tuj(t, 'PABRIK') * PB7}
    for g_, id_ in POOL7_DASAR.items():
        f_ = (1 + SK[t]['ENERGI']) if g_ == G7[4] else 1
        pool[g_] = g(id_, t) * I * f_
    jsd_tot = sum(cv['jamsd_r'].values()); ev_tot = sum(ev.values())
    gerak = {G7[4]: g('L2.E7.POOL_UTIL_LAP_TARIF', t) * jsd_tot * I * (1 + SK[t]['ENERGI']),
             G7[5]: g('L2.E7.POOL_PEML_ALAT_TARIF', t) * jsd_tot * I,
             G7[9]: g('L2.E7.POOL_UJI_MUTU_TARIF', t) * ev_tot * I}
    bases = {'jo': cv['jo_r'], 'jsd': cv['jamsd_r'], 'luas': {r: g('L2.E7.LUAS_LOKASI', t, r=r) for r in R7}, 'ev': ev}
    var = {g_: pool[g_] * g('L2.E7.POOL_VAR_PCT', t, g=g_) for g_ in G7}
    tet = {g_: pool[g_] - var[g_] for g_ in G7}
    serap = {g_: tet[g_] * cv['fs'] for g_ in G7}
    idle = F(0); alok = {r: {} for r in R7}
    for g_ in G7:
        b = bases[BASIS7[g_]]; bt = sum(b.values())
        if bt:
            idle += tet[g_] - serap[g_]
            for r in R7: alok[r][g_] = (var[g_] + serap[g_]) * b[r] / bt
        else:
            idle += var[g_] + tet[g_]
            for r in R7: alok[r][g_] = F(0)
    gerak_r = {}
    for r in R7:
        v = F(0)
        for g_, val in gerak.items():
            b = bases[BASIS7[g_]]; bt = sum(b.values())
            if bt: v += val * b[r] / bt
        gerak_r[r] = v
    for g_, val in gerak.items():
        if not sum(bases[BASIS7[g_]].values()): idle += val
    ovh_r = {r: sum(alok[r].values()) + gerak_r[r] for r in R7}
    # K-133
    L30 = SD[t]['LANGSUNG']['tot'] * PB7
    upah_r = {r: (L30 * cv['jo_r'][r] / cv['jo_tot'] if cv['jo_tot'] else F(0)) for r in R7}
    # K-134
    subsewa_r = {r: sum(cv['subkon'][(r, i)] + cv['sewa'][(r, i)] for i in I7) for r in R7}
    biaya = {r: bmat_r[r] + upah_r[r] + subsewa_r[r] + ovh_r[r] + cv['mobil'][r] for r in R7}
    # K-114
    eac, poc, pdpt, sisa_bl, sisa_ovh = {}, {}, {}, {}, {}
    for r in R7:
        st7[r]['biaya_kum'] += biaya[r]
        bk = st7[r]['biaya_kum']
        sisa_bl[r] = (abl_vo[r] - ev_kum[r]) * (1 + g('L2.E7.OVERRUN_SISA', t, r=r))
        sisa_ovh[r] = ovh_rap[r] * (1 - prog[r])
        eac[r] = bk + sisa_bl[r] + sisa_ovh[r]
        poc[r] = F(0) if eac[r] == 0 else min(F(1), bk / eac[r])
        pk = nke[r] * poc[r]
        pdpt[r] = pk - st7[r]['pdpt_kum']; st7[r]['pdpt_kum'] = pk
    # K-119
    tb_, umd, pel, retd, rett, tneto, dpiut, dppn = {}, {}, {}, {}, {}, {}, {}, {}
    peml_b, perb, rugi_unr, rugi_b, aset_k, liab_k = {}, {}, {}, {}, {}, {}
    st_snap = {}
    for r in R7:
        s_ = st7[r]
        tb_[r] = nke[r] * g('L3.PRD47.PORSI_TERMIN', t, r=r)
        umpct = g('L2.E7.UM_PCT', t, r=r)
        umd[r] = nka[r] * umpct if gs('L3.PRD47.BULAN_TTD', t, r=r) == t else F(0)
        pel[r] = min(s_['um'] + umd[r], tb_[r] * umpct)
        um0 = s_['um']; s_['um'] = s_['um'] + umd[r] - pel[r]
        retd[r] = tb_[r] * g('L3.PRD47.PORSI_RETENSI', t, r=r)
        rett[r] = (s_['ret'] + retd[r]) if gs('L3.PRD47.BULAN_SERAH', t, r=r) == t else F(0)
        ret0 = s_['ret']; s_['ret'] = s_['ret'] + retd[r] - rett[r]
        tneto[r] = tb_[r] - pel[r] - retd[r]
        dpiut[r] = tneto[r] + rett[r]
        dppn[r] = umd[r] + tb_[r] - pel[r]
        # K-119a
        neto0 = s_['neto']; s_['neto'] = s_['neto'] + pdpt[r] - tb_[r]
        aset_k[r] = max(F(0), s_['neto']); liab_k[r] = max(F(0), -s_['neto'])
        # K-119b
        peml_b[r] = pdpt[r] * g('L2.E7.GARANSI_PCT', t, r=r)
        perb[r] = g('L2.E7.BIAYA_PERBAIKAN', t, r=r)
        peml0 = s_['peml']; s_['peml'] = s_['peml'] + peml_b[r] - perb[r]
        # K-119c
        rugi_unr[r] = max(F(0), eac[r] - nke[r]) * (1 - poc[r])
        rugi_b[r] = rugi_unr[r] - s_['rugi']; rugi0 = s_['rugi']; s_['rugi'] = rugi_unr[r]
        st_snap[r] = dict(um0=um0, ret0=ret0, neto0=neto0, peml0=peml0, rugi0=rugi0)
    # K-118 tender
    tender = {}
    for c_ in C7:
        dit = g('L2.E7.NILAI_DITAWAR', t, c=c_); lew = g('L2.E7.NILAI_DILEWATI', t, c=c_)
        menang = dit * g('L2.E7.WIN_RATE', t, c=c_)
        tender[c_] = (dit + lew) * g('L2.E7.TARIF_TELAAH', t, c=c_) + menang * g('L2.E7.TARIF_AWAL', t, c=c_)
    owner = {r: gs('L2.E7.PEMILIK', t, r=r) for r in R7}
    pdpt_c = {c_: sum(pdpt[r] for r in R7 if owner[r] == c_) for c_ in C7}
    dpiut_c = {c_: sum(dpiut[r] for r in R7 if owner[r] == c_) for c_ in C7}
    dppn_c = {c_: sum(dppn[r] for r in R7 if owner[r] == c_) for c_ in C7}
    nrv = sum(mat[m]['nrv'] for m in M7)
    bp_kontrak = sum(biaya[r] + peml_b[r] + rugi_b[r] for r in R7) + idle + nrv
    beli_k = sum(mat[m]['nilai'] for m in M7) + sum(subsewa_r.values())
    ovh_tunai = sum(pool[g_] for g_ in POOL7_DASAR) + sum(gerak.values())
    x.update(acuan=acuan, bahan_u=bahan_u, blu=blu, abl=abl, abl_r=abl_r, rap=rap, rab=rab, nka=nka, hk_i=hk_i, vo_val=vo_val, vo_sah=vo_sah,
             nke=nke, ev=ev, ev_kum=ev_kum, abl_vo=abl_vo, prog=prog, mat=mat, bmat_r=bmat_r, pool=pool, gerak=gerak, var=var, tet=tet,
             serap=serap, idle=idle, alok=alok, gerak_r=gerak_r, ovh_r=ovh_r, L30=L30, upah_r=upah_r, subsewa_r=subsewa_r, biaya=biaya,
             biaya_kum={r: st7[r]['biaya_kum'] for r in R7}, pdpt_kum={r: st7[r]['pdpt_kum'] for r in R7},
             vo_sah_kum={r: st7[r]['vo_sah_kum'] for r in R7}, sisa_bl=sisa_bl, sisa_ovh=sisa_ovh, eac=eac, poc=poc, pdpt=pdpt,
             tb=tb_, umd=umd, pel=pel, retd=retd, rett=rett, tneto=tneto, dpiut=dpiut, dppn=dppn, peml_b=peml_b, perb=perb,
             rugi_unr=rugi_unr, rugi_b=rugi_b, aset_k=aset_k, liab_k=liab_k, um={r: st7[r]['um'] for r in R7},
             ret={r: st7[r]['ret'] for r in R7}, peml={r: st7[r]['peml'] for r in R7}, rugi={r: st7[r]['rugi'] for r in R7},
             snap=st_snap, tender=tender, owner=owner, pdpt_c=pdpt_c, dpiut_c=dpiut_c, dppn_c=dppn_c, nrv=nrv, bp_kontrak=bp_kontrak,
             beli_k=beli_k, ovh_tunai=ovh_tunai, jsd_tot=jsd_tot, ev_tot=ev_tot, bases=bases,
             pers_mat=sum(mat[m]['ev'] for m in M7), cad_mat=sum(mat[m]['cad'] for m in M7))

# ================================================================== 7. LAPIS UMUM (F..N)
GA_IDS = ['L1.10.SEWA_KANTOR_DASAR', 'L1.10.UTIL_KANTOR_DASAR', 'L1.10.KOMUNIKASI_DASAR', 'L1.10.ATK_DASAR', 'L1.10.PERJALANAN_DASAR',
          'L1.10.PROFESIONAL_DASAR', 'L1.10.IZIN_DASAR', 'L1.10.ASURANSI_DASAR', 'L1.10.TI_DASAR', 'L1.10.PEML_KANTOR_DASAR',
          'L1.10.REPRESENTASI_DASAR', 'L1.10.SUMBANGAN_DASAR', 'L1.10.BANK_DASAR', 'L1.10.LAIN_UMUM_DASAR']
TPPN = g('L1.13.TARIF_PPN'); PMASUK = g('L1.13.PORSI_PPN_MASUKAN'); TPPH = g('L1.13.TARIF_PPH')
KI, RK = FAS
O = dict(kas=sa('L1.15.KAS'), piut={c: sa('L1.14.PIUTANG', c=c) for c in CL}, ckpn={c: sa('L1.14.CKPN_SALDO', c=c) for c in CL},
         ump={c: sa('L1.14.UM_PELANGGAN', c=c) for c in CL}, umpk=sa('L1.14.UM_PEMASOK'), prepaid=sa('L1.12.PREPAID_SALDO'),
         akr=sa('L1.12.AKRUAL'), prov=sa('L1.12.PROVISI'), ub=sa('L1.14.UTANG_BAHAN'), ul=sa('L1.14.UTANG_LAIN'),
         imb=sa('L1.9.LIAB_IMBALAN'), ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'), pt=sa('L1.13.PAJAK_TANGGUHAN_SALDO'),
         modal=sa('L1.13.MODAL'), sl=sa('L1.13.SALDO_LABA'), oci=sa('L1.13.AKUM_OCI'),
         pinj={f: sa('L1.12.PINJAMAN', f=f) for f in FAS},
         ug={k: sa('L1.9.UTANG_GAJI', k=k) for k in K}, ubp={k: sa('L1.9.UTANG_BPJS', k=k) for k in K},
         thr={k: sa('L1.9.UTANG_THR', k=k) for k in K}, bon={k: sa('L1.9.UTANG_BONUS', k=k) for k in K})

def opening():
    pers = (sum(sa('L2.E2.SALDO_BAHAN', m=m) for m in M2) + sum(sa('L2.E2.SALDO_WIP', p=p) + sa('L2.E2.SALDO_JADI', p=p) for p in P)
            + sum(sa('L2.E7.SALDO_MATERIAL', m=m) - sa('L2.E7.CAD_USANG_BAHAN', m=m) for m in M7))
    ak = sum(sa('L2.E7.ASET_KONTRAK', r=r) + sa('L2.E7.RETENSI_SALDO', r=r) for r in R7)
    lk = sum(sa('L2.E7.LIAB_KONTRAK', r=r) + sa('L2.E7.UM_SALDO', r=r) + sa('L2.E7.PROVISI_PEML', r=r) + sa('L2.E7.RUGI_KONTRAK_SALDO', r=r) for r in R7)
    mka = sum(O['piut'].values()) - sum(O['ckpn'].values()) + pers + ak + O['umpk'] + O['prepaid']
    mkl = (O['ub'] + O['ul'] + sum(O['ump'].values()) + O['akr'] + sum(O['thr'].values()) + sum(O['ug'].values()) + sum(O['ubp'].values())
           + sum(O['bon'].values()) + O['imb'] + O['pph'] + O['ppn'] + O['prov'] + lk)
    fa = sum(sa('L1.11.HARGA', a=a) - sa('L1.11.AKUM', a=a) + sa('L1.11.ADP', a=a) for a in A)
    aset = O['kas'] + mka + fa + sa('L1.12.ROU', l=SEWA) + O['pt']
    liab = mkl + sum(O['pinj'].values()) + sa('L1.12.LIAB_SEWA', l=SEWA)
    ek = O['modal'] + O['sl'] + O['oci']
    return dict(mka=mka, mkl=mkl, aset=aset, liab=liab, ek=ek, pers=pers, ak=ak, lk=lk)
OPEN = opening()

R = {}
st = dict(kas=O['kas'], piut=dict(O['piut']), ckpn=dict(O['ckpn']), akr=O['akr'], ub=O['ub'], ul=O['ul'], imb=O['imb'], ppn=O['ppn'],
          pph=O['pph'], pt=O['pt'], prov=O['prov'], ki=O['pinj'][KI], rk=O['pinj'][RK], sl=O['sl'], oci=O['oci'], umpk=O['umpk'],
          ug=dict(O['ug']), ubp=dict(O['ubp']), lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0))
prev = dict(mka=OPEN['mka'], mkl=OPEN['mkl'])
for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]; x = PV_[t]; k7 = KC[t]; c2 = CO[t]['_']
    # pendapatan per kanal lapis umum (K-140, K-144)
    neto = {c: (x['neto_c'][c] if c in C2 else k7['pdpt_c'][c]) for c in CL}
    dpiut = {c: (x['dasar_c'][c] if c in C2 else k7['dpiut_c'][c]) for c in CL}
    dppn = {c: (x['dasar_c'][c] if c in C2 else k7['dppn_c'][c]) for c in CL}
    volc = {c: (x['vol_c'][c] if c in C2 else F(0)) for c in CL}
    internal = x['internal']
    pend = sum(neto.values()) - internal
    bp_plant = c2['bp_plant']; bp_k = k7['bp_kontrak']
    hpp = bp_plant + bp_k - internal
    # beban penjualan
    kirim_lu = sum(volc[c] * g('L1.8.KIRIM_UNIT', t, c=c) for c in CL)
    komisi = sum(neto[c] * g('L1.8.KOMISI_PCT', t, c=c) for c in CL)
    promosi = g('L1.8.PROMOSI_DASAR', t) * I
    listing = sum(g('L1.8.LISTING', t, c=c) for c in CL)
    piut = {c: dpiut[c] * (1 + g('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN) * g('L1.14.DSO', t, c=c) / D for c in CL}
    ckpn = {c: piut[c] * g('L1.14.CKPN_PCT', t, c=c) for c in CL}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    jual_khusus = x['kirim'] + sum(k7['tender'].values())
    peny_jual = peny_tuj(t, 'JUAL')
    bj = kirim_lu + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + jual_khusus
    # beban umum
    ga = {id_: sum(g(id_, t, d=d) for d in DEPT) * I for id_ in GA_IDS}
    ga_tot = sum(ga.values())
    peny_umum = peny_tuj(t, 'UMUM')
    imbal = g('L1.9.IMBALAN_KERJA', t)
    jasa = g('L1.18.BIAYA_BERSAMA', t) * g('L1.18.PORSI_ENTITAS', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + imbal + PPD[t]['amort'] + jasa
    # lain-lain
    laba_lepas = sum(FA[t][a]['laba'] for a in A)
    lain_in = g('L1.15.LAIN_LAIN', t)
    prov_b = g('L1.12.PROVISI_BEBAN', t); prov_pakai = g('L1.12.PROVISI_PAKAI', t)
    lain = laba_lepas + lain_in - prov_b
    ebit = pend - hpp - bj - bu + lain
    peny_tot = sum(FA[t][a]['peny'] for a in A) + LS[t]['peny']
    bunga_ki = st['ki'] * g('L1.12.BUNGA_PCT', t, f=KI) / 12
    bunga_rk = st['rk'] * g('L1.12.BUNGA_PCT', t, f=RK) / 12
    pdpt_bunga = g('L1.15.PDPT_BUNGA', t)
    keu = bunga_ki + bunga_rk + LS[t]['bunga'] - pdpt_bunga
    lsp = ebit - keu
    # K-83, K-85, K-87
    st['lsp_ytd'] += lsp; st['kor_ytd'] += g('L1.13.KOREKSI', t)
    pkp = st['lsp_ytd'] + st['kor_ytd'] - g('L1.13.RUGI_FISKAL_AWAL', t)
    pph_ytd = max(F(0), pkp) * TPPH
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    pt = g('L1.13.PAJAK_TANGGUHAN_SALDO', t)
    b_pt = st['pt'] - pt
    lb = lsp - pph - b_pt
    ukur = g('L1.9.UKUR_ULANG', t)
    oci = -ukur
    # PPN (K-80..K-82)
    ppn_k = sum(dppn[c] * g('L1.13.PORSI_KENA_PPN', t, c=c) for c in CL) * TPPN
    beli_bersih = x['beli_rp'] + k7['beli_k'] - internal
    ovh_tunai = c2['ovh_tunai'] + k7['ovh_tunai']
    dasar_lain = ga_tot + ovh_tunai + kirim_lu + promosi + listing + jual_khusus
    capex = sum(FA[t][a]['capex'] for a in A)
    ppn_m = (beli_bersih + dasar_lain + capex) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph25 = g('L1.13.PPH25', t); pph29 = g('L1.13.BAYAR_PPH29', t)
    pph_akhir = st['pph'] + pph - pph25 - pph29
    # modal kerja (K-90..K-96)
    ub = beli_bersih * (1 + TPPN * PMASUK) * g('L1.14.DPO_BAHAN', t) / D
    ul = dasar_lain * (1 + TPPN * PMASUK) * g('L1.14.DPO_LAIN', t) / D
    akr = (ga_tot + ovh_tunai) * g('L1.12.HARI_AKRUAL', t) / D
    imb = st['imb'] + imbal - g('L1.9.BAYAR_PESANGON', t) + ukur
    prov = st['prov'] + prov_b - prov_pakai
    ump = {c: g('L1.14.UM_PELANGGAN', t, c=c) for c in CL}
    umpk = g('L1.14.UM_PEMASOK', t)
    pers_plant = c2['pers']
    pers = pers_plant + k7['pers_mat'] - k7['cad_mat']
    aset_op = sum(k7['aset_k'].values()) + sum(k7['ret'].values())
    liab_op = sum(k7['liab_k'].values()) + sum(k7['um'].values()) + sum(k7['peml'].values()) + sum(k7['rugi'].values())
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    mka = sum(piut.values()) - sum(ckpn.values()) + pers + aset_op + umpk + PPD[t]['akhir']
    mkl = ub + ul + sum(ump.values()) + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + prov + liab_op
    # arus kas (K-103)
    op = lb + peny_tot + b_pt - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl']) - ukur
    hasil = sum(FA[t][a]['hasil'] for a in A)
    inv = hasil - capex
    cair = g('L1.12.CAIR', t, f=KI); angs = g('L1.12.ANGSURAN', t, f=KI)
    setor_modal = g('L1.13.SETOR_MODAL', t); div = g('L1.13.DIVIDEN', t)
    fin0 = cair - angs - LS[t]['pokok'] + setor_modal - div
    kas_pre = st['kas'] + op + inv + fin0
    kmin = g('L1.12.KAS_MIN', t); plaf = g('L1.12.PLAFON', t, f=RK)
    if kas_pre < kmin: rv = min(kmin - kas_pre, plaf - st['rk'])
    else: rv = -min(kas_pre - kmin, st['rk'])
    fin = fin0 + rv
    kas = kas_pre + rv
    # kas metode langsung (pemeriksaan independen)
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['harian'] - (SD[t][k]['ug'] - st['ug'][k]) + SD[t][k]['bpjs'] - (SD[t][k]['ub'] - st['ubp'][k])
                  + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    piut_masuk = sum(dpiut[c] * (1 + g('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN) for c in CL) - (sum(piut.values()) - sum(st['piut'].values()))
    # konvensi model: PPN keluaran atas (dasar PPN - dasar piutang) kontrak (uang muka, retensi) dianggap diterima tunai
    ppn_tunai = sum((dppn[c] - dpiut[c]) * g('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN for c in CL)
    um_masuk = sum(k7['umd'].values())
    masuk = (piut_masuk + ppn_tunai + um_masuk + hasil + pdpt_bunga + lain_in + cair + setor_modal + max(F(0), rv)
             + (sum(ump.values()) - sum(st.get('ump', O['ump']).values())))
    keluar = (beli_bersih * (1 + TPPN * PMASUK) - (ub - st['ub']) + dasar_lain * (1 + TPPN * PMASUK) - (ul - st['ul']) - (akr - st['akr'])
              + komisi + jasa + sdm_kas + g('L1.9.BAYAR_PESANGON', t) + PPD[t]['bayar'] + capex * (1 + TPPN * PMASUK) + LS[t]['bayar']
              + bunga_ki + bunga_rk + angs + setor + pph25 + pph29 + div + max(F(0), -rv) + prov_pakai
              + sum(CV[t]['mobil'].values()) + sum(k7['perb'].values())
              + (umpk - st['umpk']))
    kas_langsung = st['kas'] + masuk - keluar
    # neraca (K-102)
    fa_h = sum(FA[t][a]['h'] for a in A); fa_ak = sum(FA[t][a]['ak'] for a in A); adp = sum(FA[t][a]['adp'] for a in A)
    ki = st['ki'] + cair - angs; rk = st['rk'] + rv
    sl = st['sl'] + lb - div
    akum_oci = st['oci'] + oci
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + pt
    liab = mkl + ki + rk + LS[t]['liab']
    ek = O['modal'] + setor_modal + sl + akum_oci
    R[t] = dict(neto=neto, dpiut=dpiut, dppn=dppn, volc=volc, internal=internal, pend=pend, bp_plant=bp_plant, bp_k=bp_k, hpp=hpp,
                kirim_lu=kirim_lu, komisi=komisi, promosi=promosi, listing=listing, piut=piut, ckpn=ckpn, bck=bck, jual_khusus=jual_khusus,
                peny_jual=peny_jual, bj=bj, ga=ga, ga_tot=ga_tot, peny_umum=peny_umum, imbal=imbal, jasa=jasa, bu=bu, laba_lepas=laba_lepas,
                lain_in=lain_in, prov_b=prov_b, lain=lain, ebit=ebit, peny_tot=peny_tot, ebitda=ebit + peny_tot, bunga_ki=bunga_ki,
                bunga_rk=bunga_rk, pdpt_bunga=pdpt_bunga, keu=keu, lsp=lsp, pkp=pkp, pph_ytd=pph_ytd, pph=pph, pt=pt, b_pt=b_pt, lb=lb,
                oci=oci, ukur=ukur, ppn_k=ppn_k, beli_bersih=beli_bersih, ovh_tunai=ovh_tunai, dasar_lain=dasar_lain, capex=capex, ppn_m=ppn_m,
                setor=setor, ppn0=st['ppn'], ppn_akhir=ppn_akhir, pph0=st['pph'], pph25=pph25, pph29=pph29, pph_akhir=pph_akhir, ub=ub, ul=ul,
                akr=akr, imb=imb, prov=prov, prov_pakai=prov_pakai, ump=ump, umpk=umpk, pers_plant=pers_plant, pers=pers, aset_op=aset_op,
                liab_op=liab_op, thr=thr, bon=bon, ug=ug, ubp=ubp, mka=mka, mkl=mkl, mka0=prev['mka'], mkl0=prev['mkl'], op=op, hasil=hasil,
                inv=inv, cair=cair, angs=angs, div=div, setor_modal=setor_modal, fin0=fin0, kas_pre=kas_pre, rv=rv, fin=fin, kas0=st['kas'],
                kas=kas, kas_langsung=kas_langsung, masuk=masuk, keluar=keluar, fa_h=fa_h, fa_ak=fa_ak, adp=adp, ki0=st['ki'], rk0=st['rk'],
                ki=ki, rk=rk, sl0=st['sl'], sl=sl, akum_oci=akum_oci, aset=aset, liab=liab, ek=ek, rou=LS[t]['rou'], liab_sewa=LS[t]['liab'],
                prepaid=PPD[t]['akhir'], sdm_kas=sdm_kas, ckpn0=sum(st['ckpn'].values()))
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, pt=pt, prov=prov, ki=ki, rk=rk,
              sl=sl, oci=akum_oci, umpk=umpk, ump=ump, ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K})
    prev = dict(mka=mka, mkl=mkl)

# ================================================================== 8. PEMERIKSAAN SENDIRI
def periksa():
    out = []
    out.append(('-', 'tb_awal jumlah nol', sum(TB0.values())))
    out.append(('-', 'neraca pembuka seimbang', OPEN['aset'] - OPEN['liab'] - OPEN['ek']))
    for t in T:
        x = R[t]; c2 = CO[t]['_']; k7 = KC[t]; pv = PV_[t]
        out.append((t, 'aset - (liab + ekuitas)', x['aset'] - x['liab'] - x['ek']))
        out.append((t, 'kas akhir - (kas awal + arus kas bersih)', x['kas'] - (x['kas0'] + x['op'] + x['inv'] + x['fin'])))
        out.append((t, 'kas tidak langsung - kas langsung', x['kas'] - x['kas_langsung']))
        # pool plant habis: alokasi + gerak + idle = jumlah pool
        tot_alok = sum(sum(c2['alok'][p].values()) + c2['gerak_p'][p] for p in P)
        out.append((t, 'pool plant habis teralokasi', tot_alok + c2['idle'] - sum(c2['pool'].values()) - sum(c2['gerak'].values())))
        out.append((t, 'upah plant utuh (= LANGSUNG x 0,7)', sum(CO[t][p]['upah'] for p in P) - c2['L70']))
        tot7 = sum(k7['ovh_r'].values())
        out.append((t, 'pool kontrak habis teralokasi', tot7 + k7['idle'] - sum(k7['pool'].values()) - sum(k7['gerak'].values())))
        out.append((t, 'upah kontrak utuh (= LANGSUNG x 0,3)', sum(k7['upah_r'].values()) - k7['L30']))
        out.append((t, 'porsi bersama 0,7 + 0,3 = 1', PB2 + PB7 - 1))
        out.append((t, 'mutasi utang PPh', x['pph0'] + x['pph'] - x['pph25'] - x['pph29'] - x['pph_akhir']))
        out.append((t, 'mutasi saldo PPN', x['ppn0'] + x['ppn_k'] - x['ppn_m'] - x['setor'] - x['ppn_akhir']))
        for r in R7:                                                  # K-111 revisi 10
            if gs('L2.E7.NILAI_KONTRAK_LANGSUNG', t, r=r) is None and gs('L3.PRD47.BULAN_TTD', t, r=r) < t:
                ttd = gs('L3.PRD47.BULAN_TTD', t, r=r)
                out.append((t, f'nilai kontrak terkunci {r}', k7['nka'][r] - KC[ttd]['nka'][r]))
        for m in M2:
            b = pv['bh'][m]
            out.append((t, f'mutasi bahan {m} (Rp)', b['sv'] + b['beli_rp'] - b['use_rp'] - b['ev']))
        for p in P:
            c = CO[t][p]; fg = pv['fg'][p]
            out.append((t, f'mutasi barang jadi {p} (Rp)', c['fg0'] + c['sel'] - c['hpp'] - c['afk'] - c['fg1']))
            out.append((t, f'mutasi barang jadi {p} (unit)', fg['awal'] + fg['prod'] - pv['jual'][p] - fg['hapus'] - fg['akhir']))
            out.append((t, f'mutasi WIP {p}', c['wip0'] + c['biaya'] - c['sel'] - c['wip1']))
        for m in M7:
            mm = k7['mat'][m]
            out.append((t, f'mutasi material {m} (Rp)', mm['v0'] + mm['nilai'] - mm['pasang'] - mm['ev']))
        out.append((t, 'material terpasang = biaya material kontrak', sum(k7['mat'][m]['pasang'] for m in M7) - sum(k7['bmat_r'].values())))
        out.append((t, 'unit pasokan plant = pemakaian elemen kontrak',
                    pv['vol_c'][PASOK] - CV[t]['pakai_m'][EL_S] - CV[t]['pakai_m'][EL_P]))
        for r in R7:
            sn = k7['snap'][r]
            out.append((t, f'mutasi uang muka {r}', sn['um0'] + k7['umd'][r] - k7['pel'][r] - k7['um'][r]))
            out.append((t, f'mutasi retensi {r}', sn['ret0'] + k7['retd'][r] - k7['rett'][r] - k7['ret'][r]))
            out.append((t, f'mutasi provisi pemeliharaan {r}', sn['peml0'] + k7['peml_b'][r] - k7['perb'][r] - k7['peml'][r]))
            out.append((t, f'aset - liab kontrak = posisi neto {r}', k7['aset_k'][r] - k7['liab_k'][r] - (sn['neto0'] + k7['pdpt'][r] - k7['tb'][r])))
        out.append((t, 'akumulasi + harga aset', sum(FA[t][a]['h0'] - FA[t][a]['ak0'] + FA[t][a]['adp0'] + FA[t][a]['capex'] - FA[t][a]['peny']
                                                    - (FA[t][a]['lepas_h'] - FA[t][a]['lepas_ak']) - (FA[t][a]['h'] - FA[t][a]['ak'] + FA[t][a]['adp']) for a in A)))
    return out
