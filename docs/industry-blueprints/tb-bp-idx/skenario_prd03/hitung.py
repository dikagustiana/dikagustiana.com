# Hitung tangan KUNCI PRD-03 (versi penyusun skenario), langsung dari KEBIJAKAN.md.
# Tidak membaca registry/mesin. Presisi penuh (Fraction); pembulatan hanya di kunci.csv.
import csv, os
from fractions import Fraction as F

OUT = '/home/claude/backtest/PRD-03'
MAS = OUT + '/masukan'

T = ['2027-01', '2027-02', '2027-03']
DAYS = {'2027-01': 31, '2027-02': 28, '2027-03': 31}
LIBUR = {'2027-01': 6, '2027-02': 5, '2027-03': 5}
P = ['roti tawar', 'makanan ringan goreng']
C = ['ritel modern', 'pasar tradisional']
S = ['campur', 'oven', 'kemas']
M = ['tepung terigu', 'gula', 'minyak goreng', 'kemasan primer', 'karton']
KEL = {'tepung terigu': 'ADONAN', 'gula': 'ADONAN', 'minyak goreng': 'MINYAK', 'kemasan primer': 'KEMASAN', 'karton': 'KEMASAN'}
J = ['gas', 'listrik']
G = ['SDM tidak langsung', 'staf pabrik', 'penyusutan pabrik', 'listrik pabrik', 'air dan utilitas',
     'pemeliharaan mesin', 'pemeliharaan bangunan', 'rumah tangga pabrik', 'mutu dan sanitasi', 'asuransi pabrik']
K = ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK', 'JUAL', 'UMUM']
A = ['oven lini 1', 'mesin kemas baru', 'kendaraan distribusi', 'peralatan kantor']
FAS = ['kredit investasi', 'rekening koran']
DEPT = 'keuangan dan umum'
SEWA = 'gudang barang jadi'
BASIS = {'campur': 'BULANAN', 'oven': 'JAM', 'kemas': 'BORONG'}

# ------------------------------------------------------------------ MASUKAN
VOL = {('roti tawar', 'ritel modern'): [12000, 10800, 13200],
       ('roti tawar', 'pasar tradisional'): [18000, 16200, 19800],
       ('makanan ringan goreng', 'ritel modern'): [15000, 13500, 16500],
       ('makanan ringan goreng', 'pasar tradisional'): [9000, 8100, 9900]}
HARGA = {('roti tawar', 'ritel modern'): 15000, ('roti tawar', 'pasar tradisional'): 14000,
         ('makanan ringan goreng', 'ritel modern'): 10000, ('makanan ringan goreng', 'pasar tradisional'): 9500}
TS = {'ritel modern': F('0.10'), 'pasar tradisional': F('0.05')}
KLAIM = {('roti tawar', 'ritel modern'): F('0.01'), ('makanan ringan goreng', 'ritel modern'): F('0.005')}
RETUR = {('roti tawar', 'ritel modern'): F('0.05'), ('roti tawar', 'pasar tradisional'): F('0.04'),
         ('makanan ringan goreng', 'ritel modern'): F('0.02'), ('makanan ringan goreng', 'pasar tradisional'): F('0.01')}
BRETUR = {'ritel modern': 500, 'pasar tradisional': 300}
GRADE2 = {'roti tawar': F('0.5'), 'makanan ringan goreng': F('0.4')}
NRV2 = {'roti tawar': 3000, 'makanan ringan goreng': 2000}

LINI = {s: 1 for s in S}; SHIFT = {s: 2 for s in S}; JAMSHIFT = {s: 8 for s in S}
HENTI = {'oven': F('0.10')}
JM = {('roti tawar', 'campur'): F('0.0007'), ('roti tawar', 'oven'): F('0.005'), ('roti tawar', 'kemas'): F('0.0007'),
      ('makanan ringan goreng', 'campur'): F('0.0004'), ('makanan ringan goreng', 'oven'): F('0.006'), ('makanan ringan goreng', 'kemas'): F('0.0007')}
JO = {('roti tawar', 'campur'): F('0.002'), ('roti tawar', 'oven'): F('0.004'), ('roti tawar', 'kemas'): F('0.006'),
      ('makanan ringan goreng', 'campur'): F('0.0015'), ('makanan ringan goreng', 'oven'): F('0.005'), ('makanan ringan goreng', 'kemas'): F('0.007')}
KAPN = F('0.90')
TARIF_BORONG = 150  # kemas, Rp/pak keluar, dasar Des 2026
TARIF_JAM = 20000   # Rp/jam, dasar Des 2026

BERAT = {'roti tawar': 400, 'makanan ringan goreng': 100}
OW = {'roti tawar': F('0.02'), 'makanan ringan goreng': F('0.03')}
SUSUT = {'roti tawar': F('0.10'), 'makanan ringan goreng': F('0.20')}
BAB = {'roti tawar': 102, 'makanan ringan goreng': 103}
TAKAR = {('roti tawar', 'tepung terigu'): F('63'), ('roti tawar', 'gula'): F('6.75'),
         ('makanan ringan goreng', 'tepung terigu'): F('64'), ('makanan ringan goreng', 'gula'): F('8')}
TRIM = {'roti tawar': F('0.02'), 'makanan ringan goreng': F('0.01')}
RWK = {'roti tawar': F('0.01'), 'makanan ringan goreng': F('0.02')}
OIL = {'makanan ringan goreng': F('0.25')}
KEMPAK = {'roti tawar': F('1.02'), 'makanan ringan goreng': F('1.05')}
KARTON = {'roti tawar': F('0.05'), 'makanan ringan goreng': F('0.025')}
SELISIH = {'tepung terigu': F('0.01'), 'minyak goreng': F('0.02')}
HBAHAN = {'tepung terigu': [10000, 10500, 10500], 'gula': [15000] * 3, 'minyak goreng': [20000] * 3,
          'kemasan primer': [500] * 3, 'karton': [4000] * 3}
DIOB = {'tepung terigu': 10, 'gula': 15, 'minyak goreng': 7, 'kemasan primer': 20, 'karton': 20}
REJ_OVEN = {'roti tawar': F('0.04'), 'makanan ringan goreng': F('0.05')}
REJ_KEMAS = {'roti tawar': F('0.02'), 'makanan ringan goreng': F('0.03')}
GAS = {'roti tawar': F('0.10'), 'makanan ringan goreng': F('0.30')}
LIS = {'roti tawar': F('0.05'), 'makanan ringan goreng': F('0.08')}
HENERGI = {'gas': 5000, 'listrik': 1500}
HARI_WIP = {'roti tawar': 1, 'makanan ringan goreng': 2}
DIOJ = {'roti tawar': 3, 'makanan ringan goreng': 10}
KEDAL = {'roti tawar': F('0.10'), 'makanan ringan goreng': F('0.02')}

POOL_DASAR = {'listrik pabrik': 20000000, 'air dan utilitas': 5000000, 'pemeliharaan mesin': 8000000,
              'pemeliharaan bangunan': 3000000, 'rumah tangga pabrik': 2000000, 'mutu dan sanitasi': 4000000,
              'asuransi pabrik': 1500000}
POOL_ID = {'listrik pabrik': 'L2.E2.POOL_LISTRIK_DASAR', 'air dan utilitas': 'L2.E2.POOL_AIR_DASAR',
           'pemeliharaan mesin': 'L2.E2.POOL_PEML_MESIN_DASAR', 'pemeliharaan bangunan': 'L2.E2.POOL_PEML_BANG_DASAR',
           'rumah tangga pabrik': 'L2.E2.POOL_RT_PABRIK_DASAR', 'mutu dan sanitasi': 'L2.E2.POOL_MUTU_DASAR',
           'asuransi pabrik': 'L2.E2.POOL_ASURANSI_PABRIK_DASAR'}
POOL_VAR = {'listrik pabrik': F('0.6'), 'air dan utilitas': F('0.5'), 'pemeliharaan mesin': F('0.4')}
LUAS = {'roti tawar': 300, 'makanan ringan goreng': 200}

INFL = [F('0.005')] * 3
NAIK_UPAH = [F('0.05'), 0, 0]
HC = {'LANGSUNG': 6, 'TIDAK_LANGSUNG': 4, 'STAF_PABRIK': 3, 'JUAL': 5, 'UMUM': 4}
GP = {'LANGSUNG': 4000000, 'TIDAK_LANGSUNG': 3800000, 'STAF_PABRIK': 7000000, 'JUAL': 5000000, 'UMUM': 8000000}
TJ = {'LANGSUNG': 500000, 'TIDAK_LANGSUNG': 300000, 'STAF_PABRIK': 1000000, 'JUAL': 1000000, 'UMUM': 2000000}
LEMBUR = {'LANGSUNG': F('0.10'), 'TIDAK_LANGSUNG': F('0.05')}
FTHR = {k: 1 for k in K}; BULAN_THR = 3
FBON = {k: 1 for k in K}; BULAN_BONUS = 12
TKES, BKES = F('0.04'), 12000000
TJHT, TJKK, TJKM = F('0.037'), F('0.0024'), F('0.003')
TJP, BJP = F('0.02'), 10000000
HBG, HBB, HAKR = 5, 10, 5
IMBAL = 3000000
PESANGON = {'2027-02': 5000000}

GA = {'L1.10.SEWA_KANTOR_DASAR': 6000000, 'L1.10.PROFESIONAL_DASAR': 10000000, 'L1.10.ATK_DASAR': 1000000}
KIRIM = {'ritel modern': 300, 'pasar tradisional': 200}
KOMISI = {'pasar tradisional': F('0.02')}
PROMOSI = 15000000
LISTING = {'ritel modern': 5000000}
CKPN_PCT = {'ritel modern': F('0.02'), 'pasar tradisional': F('0.03')}
DSO = {'ritel modern': 45, 'pasar tradisional': 15}
DPO_B, DPO_L = 30, 20

AS = {  # tujuan, umur, nilai sisa, tgl, harga awal, akum awal
    'oven lini 1': ('PABRIK', 120, 0, '2022-01', 600000000, 300000000),
    'mesin kemas baru': ('PABRIK', 60, 30000000, None, 0, 0),
    'kendaraan distribusi': ('JUAL', 96, 48000000, '2023-01', 240000000, 96000000),
    'peralatan kantor': ('UMUM', 36, 0, '2025-07', 36000000, 18000000)}
CAPEX = {('mesin kemas baru', '2027-01'): 100000000, ('mesin kemas baru', '2027-02'): 50000000}
SIAP = {'mesin kemas baru': '2027-02'}
LEPAS = {'kendaraan distribusi': '2027-03'}
HASIL = {('kendaraan distribusi', '2027-03'): 150000000}

SEWA_MULAI, SEWA_MASA, SEWA_BAYAR, SEWA_DISK = '2027-02', 24, 10000000, F('0.12')
PREPAID_BAYAR = {'2027-01': 12000000}; MASA_MANFAAT = 12

BUNGA = {'kredit investasi': F('0.12'), 'rekening koran': F('0.15')}
ANGSURAN = 10000000
PLAFON = 200000000
KAS_MIN = 150000000

TPPN, PKENA, PMASUK = F('0.11'), {'ritel modern': F('1'), 'pasar tradisional': F('0.8')}, F('0.9')
TPPH, KOREKSI, PPH25 = F('0.22'), 2000000, 5000000
LAIN_LAIN = {'2027-02': 1000000}
PDPT_BUNGA = 200000
DIVIDEN = {'2027-03': 250000000}

# saldo awal 31 Des 2026
O = dict(
    kas=300000000,
    piutang={'ritel modern': 450000000, 'pasar tradisional': 160000000},
    ckpn={'ritel modern': 9000000, 'pasar tradisional': 4800000},
    stok={'tepung terigu': 3000, 'gula': 500, 'minyak goreng': 150, 'kemasan primer': 35000, 'karton': 1400},
    hrg={'tepung terigu': 9800, 'gula': 15000, 'minyak goreng': 19000, 'kemasan primer': 480, 'karton': 4000},
    wip={'roti tawar': 6000000, 'makanan ringan goreng': 5000000},
    fgu={'roti tawar': 3000, 'makanan ringan goreng': 8000},
    fgc={'roti tawar': 6500, 'makanan ringan goreng': 3500},
    pinjaman={'kredit investasi': 500000000, 'rekening koran': 50000000},
    prepaid=6000000, akrual=11000000, utang_bahan=175000000, utang_lain=75000000,
    gaji={'LANGSUNG': 15000000, 'TIDAK_LANGSUNG': 2500000, 'STAF_PABRIK': 3800000, 'JUAL': 4800000, 'UMUM': 6400000},
    bpjs={'LANGSUNG': 1000000, 'TIDAK_LANGSUNG': 600000, 'STAF_PABRIK': 800000, 'JUAL': 1100000, 'UMUM': 1300000},
    imbalan=120000000, ppn=15000000, pph=0, modal=300000000)
O['thr'] = {k: F(HC[k] * (GP[k] + TJ[k]) * FTHR[k] * 9, 12) for k in K}   # Apr-Des 2026, upah lama
O['bonus'] = {k: 0 for k in K}
O['bahan'] = {m: O['stok'][m] * O['hrg'][m] for m in M}
O['fg'] = {p: O['fgu'][p] * O['fgc'][p] for p in P}

# ------------------------------------------------------------------ util
def ti(t): return T.index(t)
def fmt(x, d=2):
    x = F(x)
    s = f"{float(x):,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())

LOG = {t: [] for t in T}
def lg(t, s): LOG[t].append(s)

# ------------------------------------------------------------------ indeks (K-07)
IINF, IUPAH = {}, {}
a, b = F(1), F(1)
for i, t in enumerate(T):
    a *= (1 + INFL[i]); b *= (1 + NAIK_UPAH[i]); IINF[t] = a; IUPAH[t] = b

# ------------------------------------------------------------------ rencana barang jadi (K-23) + alur unit (K-21)
jual = {p: [sum(VOL[(p, c)][i] for c in C) for i in range(3)] for p in P}
PR = {t: {} for t in T}
for p in P:
    awal = F(O['fgu'][p])
    for i, t in enumerate(T):
        nxt = jual[p][i + 1] if i < 2 else jual[p][i]
        target = F(nxt * DIOJ[p], DAYS[t])
        hapus = awal * KEDAL[p]
        prod = max(F(0), jual[p][i] + target + hapus - awal)
        akhir = awal + prod - jual[p][i] - hapus
        in_kemas = prod / (1 - REJ_KEMAS[p])
        in_oven = in_kemas / (1 - REJ_OVEN[p])
        units_in = {'campur': in_oven, 'oven': in_oven, 'kemas': in_kemas}
        units_out = {'campur': in_oven, 'oven': in_kemas, 'kemas': prod}
        PR[t][p] = dict(awal=awal, jual=F(jual[p][i]), target=target, hapus=hapus, prod=prod, akhir=akhir,
                        nxt=nxt, uin=units_in, uout=units_out, reject=in_oven - prod)
        awal = akhir

# jam (K-20, K-22)
CAP = {t: {} for t in T}
for t in T:
    hk = DAYS[t] - LIBUR[t]
    avail = {s: hk * SHIFT[s] * JAMSHIFT[s] * LINI[s] * (1 - HENTI.get(s, 0)) for s in S}
    jm_s = {s: sum(PR[t][p]['uin'][s] * JM[(p, s)] for p in P) for s in S}
    util = {s: jm_s[s] / avail[s] for s in S}
    umax = max(util.values())
    fs = min(F(1), umax / KAPN)
    jm_p = {p: sum(PR[t][p]['uin'][s] * JM[(p, s)] for s in S) for p in P}
    jo_p = {p: sum(PR[t][p]['uin'][s] * JO[(p, s)] for s in S) for p in P}
    jo_oven = {p: PR[t][p]['uin']['oven'] * JO[(p, 'oven')] for p in P}
    CAP[t] = dict(hk=hk, avail=avail, jm_s=jm_s, util=util, umax=umax, fs=fs, jm_p=jm_p, jo_p=jo_p, jo_oven=jo_oven)

# ------------------------------------------------------------------ bahan (K-24..K-27)
def per_unit_adonan(p, m):
    ppb = F(BAB[p]) * (1 - SUSUT[p]) * 1000 / (BERAT[p] * (1 + OW[p]))
    return TAKAR.get((p, m), F(0)) / ppb, ppb
def pakai_qty(t, p, m):
    r = PR[t][p]; sel = 1 + SELISIH.get(m, 0)
    if KEL[m] == 'ADONAN':
        pu, _ = per_unit_adonan(p, m)
        return r['uin']['campur'] * pu * (1 - (TRIM[p] + RWK[p])) * sel
    if KEL[m] == 'MINYAK':
        return r['uout']['oven'] * OIL.get(p, 0) * BERAT[p] / 1000 * sel
    if m == 'kemasan primer':
        return r['prod'] * KEMPAK[p] * sel
    return r['prod'] * KARTON[p] * sel
USE = {t: {(p, m): pakai_qty(t, p, m) for p in P for m in M} for t in T}
BH = {t: {} for t in T}
for m in M:
    sq, sv = F(O['stok'][m]), F(O['bahan'][m])
    for i, t in enumerate(T):
        use = sum(USE[t][(p, m)] for p in P)
        use_n = sum(USE[T[i + 1] if i < 2 else t][(p, m)] for p in P)
        target = use_n * DIOB[m] / DAYS[t]
        beli = max(F(0), use + target - sq)
        h = HBAHAN[m][i]
        beli_rp = beli * h
        avg = (sv + beli_rp) / (sq + beli)
        use_rp = use * avg
        BH[t][m] = dict(sq=sq, sv=sv, use=use, use_n=use_n, target=target, beli=beli, h=h, beli_rp=beli_rp,
                        avg=avg, use_rp=use_rp, eq=sq + beli - use, ev=sv + beli_rp - use_rp)
        sq, sv = sq + beli - use, sv + beli_rp - use_rp

# ------------------------------------------------------------------ aset tetap, sewa, prepaid
def mi(ym):  # index bulan
    y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
FA = {t: {} for t in T}
for a_ in A:
    tuj, umur, sisa, tgl, h0, ak0 = AS[a_]
    harga, akum, adp = F(h0), F(ak0), F(0)
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=F(CAPEX.get((a_, t), 0)), peny=F(0),
                 lepas_h=F(0), lepas_ak=F(0), hasil=F(HASIL.get((a_, t), 0)), laba=F(0), pindah=F(0))
        adp += d['capex']
        if SIAP.get(a_) == t:
            d['pindah'] = adp; harga += adp; adp = F(0)
        if LEPAS.get(a_) == t:
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum)
            harga, akum = F(0), F(0)
        else:
            start = tgl if tgl else SIAP.get(a_)
            if harga > 0 and start and mi(t) >= mi(start) and mi(t) < mi(start) + umur:
                d['peny'] = (harga - sisa) / umur
                akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=tuj)
        FA[t][a_] = d
r = SEWA_DISK / 12
PV = SEWA_BAYAR * (1 - (1 + r) ** (-SEWA_MASA)) / r * (1 + r)
LS = {}
liab, rou = F(0), F(0)
for t in T:
    d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0))
    if mi(t) >= mi(SEWA_MULAI) and mi(t) < mi(SEWA_MULAI) + SEWA_MASA:
        if t == SEWA_MULAI:
            d['tambah'] = PV; liab += PV; rou += PV
        else:
            d['bunga'] = liab * r; liab += d['bunga']
        d['bayar'] = F(SEWA_BAYAR); liab -= d['bayar']
        d['peny'] = PV / SEWA_MASA; rou -= d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
    LS[t] = d
PP = {}
pre = F(O['prepaid'])
for i, t in enumerate(T):
    amort = F(O['prepaid'], MASA_MANFAAT) if i < MASA_MANFAAT else F(0)
    for tb, v in PREPAID_BAYAR.items():
        if mi(t) >= mi(tb) and mi(t) < mi(tb) + MASA_MANFAAT:
            amort += F(v, MASA_MANFAAT)
    bayar = F(PREPAID_BAYAR.get(t, 0))
    PP[t] = dict(awal=pre, bayar=bayar, amort=amort, akhir=pre + bayar - amort)
    pre = PP[t]['akhir']

# ------------------------------------------------------------------ SDM (K-50..K-58)
SD = {t: {} for t in T}
thr_b = {k: F(O['thr'][k]) for k in K}; bon_b = {k: F(O['bonus'][k]) for k in K}
for i, t in enumerate(T):
    nmon = int(t[-2:])
    for k in K:
        dasar = (GP[k] + TJ[k]) * IUPAH[t]
        gaji = HC[k] * dasar * (1 + LEMBUR.get(k, 0))
        harian = borong = F(0)
        if k == 'LANGSUNG':
            harian = sum(CAP[t]['jo_oven'][p] for p in P) * TARIF_JAM * IUPAH[t]
            borong = sum(PR[t][p]['uout']['kemas'] for p in P) * TARIF_BORONG * IUPAH[t]
        thr = HC[k] * dasar * FTHR[k] / 12
        bon = HC[k] * dasar * FBON[k] / 12
        kes = HC[k] * min(dasar, BKES) * TKES
        jht = HC[k] * dasar * TJHT; jkk = HC[k] * dasar * TJKK; jkm = HC[k] * dasar * TJKM
        jp = HC[k] * min(dasar, BJP) * TJP
        bpjs = kes + jht + jkk + jkm + jp
        thr_aw = thr_b[k]
        thr_bayar = thr_aw + thr if nmon == BULAN_THR else F(0)
        thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]
        bon_bayar = bon_aw + bon if nmon == BULAN_BONUS else F(0)
        bon_b[k] = bon_aw + bon - bon_bayar
        tot = gaji + harian + borong + thr + bon + bpjs
        ug = (gaji + harian + borong) * HBG / DAYS[t]
        ub = bpjs * HBB / DAYS[t]
        SD[t][k] = dict(dasar=dasar, gaji=gaji, harian=harian, borong=borong, thr=thr, bon=bon, kes=kes, jht=jht,
                        jkk=jkk, jkm=jkm, jp=jp, bpjs=bpjs, tot=tot, ug=ug, ub=ub, thr_aw=thr_aw, thr_bayar=thr_bayar,
                        thr_ak=thr_b[k], bon_ak=bon_b[k], bon_bayar=bon_bayar)

# ------------------------------------------------------------------ biaya produksi (K-28..K-35)
CO = {t: {} for t in T}
wip_b = {p: F(O['wip'][p]) for p in P}
fgv_b = {p: F(O['fg'][p]) for p in P}
for t in T:
    I = IINF[t]; cap = CAP[t]
    # energi
    en = {}
    for p in P:
        out = PR[t][p]['uout']['oven']
        g = out * GAS[p] * BERAT[p] / 1000 * HENERGI['gas'] * I
        l = out * LIS[p] * BERAT[p] / 1000 * HENERGI['listrik'] * I
        en[p] = dict(gas=g, lis=l, tot=g + l)
    # pools
    peny_pabrik = sum(FA[t][a_]['peny'] for a_ in A if AS[a_][0] == 'PABRIK') + LS[t]['peny']
    pool = {'SDM tidak langsung': SD[t]['TIDAK_LANGSUNG']['tot'], 'staf pabrik': SD[t]['STAF_PABRIK']['tot'],
            'penyusutan pabrik': peny_pabrik}
    for g_, v in POOL_DASAR.items():
        pool[g_] = v * I
    basis = {}
    for g_ in G:
        if g_ in ('SDM tidak langsung', 'staf pabrik', 'rumah tangga pabrik'): basis[g_] = cap['jo_p']
        elif g_ == 'pemeliharaan bangunan': basis[g_] = {p: F(LUAS[p]) for p in P}
        elif g_ == 'mutu dan sanitasi': basis[g_] = {p: PR[t][p]['prod'] for p in P}
        else: basis[g_] = cap['jm_p']
    var = {g_: pool[g_] * POOL_VAR.get(g_, 0) for g_ in G}
    tet = {g_: pool[g_] - var[g_] for g_ in G}
    serap = {g_: tet[g_] * cap['fs'] for g_ in G}
    idle = sum(tet[g_] - serap[g_] for g_ in G)
    alok = {p: {g_: (var[g_] + serap[g_]) * basis[g_][p] / sum(basis[g_].values()) for g_ in G} for p in P}
    # upah langsung
    L = SD[t]['LANGSUNG']
    bulanan_L = L['tot'] - L['harian'] - L['borong']
    jo_tot = sum(cap['jo_p'].values())
    upah = {}
    for p in P:
        bor = PR[t][p]['uout']['kemas'] * TARIF_BORONG * IUPAH[t]
        har = cap['jo_oven'][p] * TARIF_JAM * IUPAH[t]
        bul = bulanan_L * cap['jo_p'][p] / jo_tot
        upah[p] = dict(bor=bor, har=har, bul=bul, tot=bor + har + bul)
    for p in P:
        bahan = sum(USE[t][(p, m)] * BH[t][m]['avg'] for m in M)
        ovh = sum(alok[p].values())
        biaya = bahan + upah[p]['tot'] + en[p]['tot'] + ovh
        wip1 = biaya * HARI_WIP[p] / DAYS[t]
        sel = biaya + wip_b[p] - wip1
        r_ = PR[t][p]
        cpp = (fgv_b[p] + sel) / (r_['awal'] + r_['prod'])
        hpp = r_['jual'] * cpp; afk = r_['hapus'] * cpp
        fg1 = fgv_b[p] + sel - hpp - afk
        CO[t][p] = dict(bahan=bahan, upah=upah[p], en=en[p], ovh=ovh, alok=alok[p], biaya=biaya, wip0=wip_b[p], wip1=wip1,
                        sel=sel, fg0=fgv_b[p], cpp=cpp, hpp=hpp, afk=afk, fg1=fg1)
        wip_b[p] = wip1; fgv_b[p] = fg1
    CO[t]['_'] = dict(pool=pool, var=var, tet=tet, serap=serap, idle=idle, basis=basis, bulanan_L=bulanan_L, jo_tot=jo_tot,
                      peny_pabrik=peny_pabrik)

# ------------------------------------------------------------------ penjualan, beban, pajak, kas
R = {}
st = dict(kas=F(O['kas']), piut={c: F(O['piutang'][c]) for c in C}, ckpn={c: F(O['ckpn'][c]) for c in C},
          akr=F(O['akrual']), ub=F(O['utang_bahan']), ul=F(O['utang_lain']), imb=F(O['imbalan']), ppn=F(O['ppn']),
          pph=F(O['pph']), ki=F(O['pinjaman']['kredit investasi']), rk=F(O['pinjaman']['rekening koran']),
          modal=F(O['modal']), ug={k: F(O['gaji'][k]) for k in K}, ubp={k: F(O['bpjs'][k]) for k in K},
          lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0))

def bs_open():
    """neraca pembuka -> dict pos"""
    piut = sum(O['piutang'].values()); ck = sum(O['ckpn'].values())
    pers = sum(O['bahan'].values()) + sum(O['wip'].values()) + sum(O['fg'].values())
    mka = piut - ck + pers + O['prepaid'] + max(0, -O['ppn']) + max(0, -O['pph'])
    mkl = (O['utang_bahan'] + O['utang_lain'] + O['akrual'] + sum(O['thr'].values()) + sum(O['gaji'].values()) +
           sum(O['bpjs'].values()) + sum(O['bonus'].values()) + O['imbalan'] + max(0, O['pph']) + max(0, O['ppn']))
    fa = sum(AS[a_][4] - AS[a_][5] for a_ in A)
    aset = O['kas'] + mka + fa
    liab = mkl + sum(O['pinjaman'].values())
    return dict(mka=F(mka), mkl=F(mkl), aset=F(aset), liab=F(liab))
OPEN = bs_open()
O['saldo_laba'] = OPEN['aset'] - OPEN['liab'] - O['modal']
st['sl'] = O['saldo_laba']
prev = dict(mka=OPEN['mka'], mkl=OPEN['mkl'])

for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]; x = {}
    # pendapatan (K-10..K-16)
    rev = {}
    for p in P:
        for c in C:
            v = VOL[(p, c)][i]; kot = F(v * HARGA[(p, c)])
            pot = kot * TS[c]; kl = kot * KLAIM.get((p, c), 0); ret = RETUR[(p, c)] * (kot - pot)
            rev[(p, c)] = dict(v=v, kot=kot, pot=pot, kl=kl, ret=ret, neto=kot - pot - kl - ret)
    neto_c = {c: sum(rev[(p, c)]['neto'] for p in P) for c in C}
    kw = {p: PR[t][p]['reject'] * GRADE2[p] * NRV2[p] for p in P}
    pend = sum(neto_c.values()) + sum(kw.values())
    # HPP (K-37)
    hpp_p = sum(CO[t][p]['hpp'] for p in P); afk = sum(CO[t][p]['afk'] for p in P); idle = CO[t]['_']['idle']
    hpp = hpp_p + idle + afk
    # beban penjualan (K-40..K-44, K-90, K-13)
    vol_c = {c: sum(VOL[(p, c)][i] for p in P) for c in C}
    kirim = sum(vol_c[c] * KIRIM[c] for c in C)
    komisi = sum(neto_c[c] * KOMISI.get(c, 0) for c in C)
    promosi = PROMOSI * I
    listing = sum(LISTING.get(c, 0) for c in C)
    bretur = sum(VOL[(p, c)][i] * RETUR[(p, c)] * BRETUR[c] for p in P for c in C)
    piut = {c: neto_c[c] * (1 + PKENA[c] * TPPN) * DSO[c] / D for c in C}
    ckpn = {c: piut[c] * CKPN_PCT[c] for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = sum(FA[t][a_]['peny'] for a_ in A if AS[a_][0] == 'JUAL')
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + bretur
    # beban umum (K-45)
    ga = {k_: v * I for k_, v in GA.items()}
    ga_tot = sum(ga.values())
    peny_umum = sum(FA[t][a_]['peny'] for a_ in A if AS[a_][0] == 'UMUM')
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + IMBAL + PP[t]['amort']
    # lain-lain
    laba_lepas = sum(FA[t][a_]['laba'] for a_ in A)
    lain = laba_lepas + LAIN_LAIN.get(t, 0)
    ebit = pend - hpp - bj - bu + lain
    peny_tot = sum(FA[t][a_]['peny'] for a_ in A) + LS[t]['peny']
    bunga_ki = st['ki'] * BUNGA['kredit investasi'] / 12
    bunga_rk = st['rk'] * BUNGA['rekening koran'] / 12
    keu = bunga_ki + bunga_rk + LS[t]['bunga'] - PDPT_BUNGA
    lsp = ebit - keu
    # PPh (K-83)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += KOREKSI
    pkp = st['lsp_ytd'] + st['kor_ytd']
    pph_ytd = max(F(0), pkp) * TPPH
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    lb = lsp - pph
    # PPN (K-80..K-82)
    ppn_k = sum(neto_c[c] * PKENA[c] for c in C) * TPPN + sum(kw.values()) * TPPN
    beli_b = sum(BH[t][m]['beli_rp'] for m in M)
    pool_tunai = sum(CO[t]['_']['pool'][g_] for g_ in POOL_DASAR)
    energi = sum(CO[t][p]['en']['tot'] for p in P)
    dasar_lain = ga_tot + pool_tunai + energi + kirim + promosi + listing + bretur
    capex = sum(FA[t][a_]['capex'] for a_ in A)
    ppn_m = (beli_b + dasar_lain + capex) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    # PPh utang (K-84)
    pph_akhir = st['pph'] + pph - PPH25
    # modal kerja
    ub = beli_b * (1 + TPPN * PMASUK) * DPO_B / D
    ul = dasar_lain * (1 + TPPN * PMASUK) * DPO_L / D
    akr = (ga_tot + pool_tunai + energi) * HAKR / D
    imb = st['imb'] + IMBAL - PESANGON.get(t, 0)
    pers_b = sum(BH[t][m]['ev'] for m in M); pers_w = sum(CO[t][p]['wip1'] for p in P); pers_j = sum(CO[t][p]['fg1'] for p in P)
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    mka = sum(piut.values()) - sum(ckpn.values()) + pers_b + pers_w + pers_j + PP[t]['akhir'] + max(F(0), -ppn_akhir) + max(F(0), -pph_akhir)
    mkl = ub + ul + akr + thr + ug + ubp + bon + imb + max(F(0), pph_akhir) + max(F(0), ppn_akhir)
    # arus kas (K-103)
    op = lb + peny_tot + 0 - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl'])
    hasil = sum(FA[t][a_]['hasil'] for a_ in A)
    inv = hasil - capex
    fin0 = 0 - ANGSURAN - LS[t]['pokok'] - DIVIDEN.get(t, 0)
    kas_pre = st['kas'] + op + inv + fin0
    if kas_pre < KAS_MIN:
        rv = min(KAS_MIN - kas_pre, PLAFON - st['rk'])
    else:
        rv = -min(kas_pre - KAS_MIN, st['rk'])
    fin = fin0 + rv
    kas = kas_pre + rv
    # kas metode langsung (pemeriksaan independen)
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['harian'] + SD[t][k]['borong'] - (SD[t][k]['ug'] - st['ug'][k]) +
                  SD[t][k]['bpjs'] - (SD[t][k]['ub'] - st['ubp'][k]) + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    masuk = (sum(neto_c[c] * (1 + PKENA[c] * TPPN) for c in C) - (sum(piut.values()) - sum(st['piut'].values()))
             + sum(kw.values()) * (1 + TPPN) + hasil + PDPT_BUNGA + LAIN_LAIN.get(t, 0) + max(F(0), rv))
    keluar = (beli_b * (1 + TPPN * PMASUK) - (ub - st['ub']) + dasar_lain * (1 + TPPN * PMASUK) - (ul - st['ul']) - (akr - st['akr'])
              + komisi + sdm_kas + PESANGON.get(t, 0) + PP[t]['bayar'] + capex * (1 + TPPN * PMASUK) + LS[t]['bayar']
              + bunga_ki + bunga_rk + ANGSURAN + setor + PPH25 + DIVIDEN.get(t, 0) + max(F(0), -rv))
    kas_langsung = st['kas'] + masuk - keluar
    # neraca
    fa_h = sum(FA[t][a_]['h'] for a_ in A); fa_ak = sum(FA[t][a_]['ak'] for a_ in A); adp = sum(FA[t][a_]['adp'] for a_ in A)
    ki = st['ki'] - ANGSURAN; rk = st['rk'] + rv
    sl = st['sl'] + lb - DIVIDEN.get(t, 0)
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou']
    liab = mkl + ki + rk + LS[t]['liab']
    ek = st['modal'] + sl
    x = dict(rev=rev, neto_c=neto_c, kw=kw, pend=pend, hpp_p=hpp_p, idle=idle, afk=afk, hpp=hpp, vol_c=vol_c, kirim=kirim,
             komisi=komisi, promosi=promosi, listing=listing, bretur=bretur, piut=piut, ckpn=ckpn, bck=bck, peny_jual=peny_jual,
             bj=bj, ga=ga, ga_tot=ga_tot, peny_umum=peny_umum, bu=bu, laba_lepas=laba_lepas, lain=lain, ebit=ebit,
             peny_tot=peny_tot, ebitda=ebit + peny_tot, bunga_ki=bunga_ki, bunga_rk=bunga_rk, keu=keu, lsp=lsp, pkp=pkp,
             pph_ytd=pph_ytd, pph=pph, lb=lb, ppn_k=ppn_k, beli_b=beli_b, pool_tunai=pool_tunai, energi=energi,
             dasar_lain=dasar_lain, capex=capex, ppn_m=ppn_m, setor=setor, ppn_awal=st['ppn'], ppn_akhir=ppn_akhir,
             pph_awal=st['pph'], pph_akhir=pph_akhir, ub=ub, ul=ul, akr=akr, imb=imb, pers_b=pers_b, pers_w=pers_w,
             pers_j=pers_j, thr=thr, bon=bon, ug=ug, ubp=ubp, mka=mka, mkl=mkl, mka0=prev['mka'], mkl0=prev['mkl'],
             op=op, hasil=hasil, inv=inv, fin0=fin0, kas_pre=kas_pre, rv=rv, fin=fin, kas0=st['kas'], kas=kas,
             kas_langsung=kas_langsung, masuk=masuk, keluar=keluar, fa_h=fa_h, fa_ak=fa_ak, adp=adp, ki=ki, rk=rk, sl=sl,
             sl0=st['sl'], aset=aset, liab=liab, ek=ek, rou=LS[t]['rou'], liab_sewa=LS[t]['liab'], prepaid=PP[t]['akhir'],
             ki0=st['ki'], rk0=st['rk'], sdm_kas=sdm_kas)
    R[t] = x
    # gulir saldo
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, ki=ki, rk=rk, sl=sl,
              ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K})
    prev = dict(mka=mka, mkl=mkl)

# ------------------------------------------------------------------ pemeriksaan
CHECK = []
for t in T:
    x = R[t]
    CHECK.append((t, float(x['aset'] - x['liab'] - x['ek']), float(x['kas'] - x['kas_langsung']),
                  float(x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas'])))
