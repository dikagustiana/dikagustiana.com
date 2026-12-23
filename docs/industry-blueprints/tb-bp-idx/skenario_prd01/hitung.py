# Hitung tangan KUNCI PRD-01 (versi penyusun skenario), langsung dari KEBIJAKAN.md PRD-01.
# Tidak membaca registry/mesin. Presisi penuh (Fraction); pembulatan hanya saat menulis kunci.
# Bagian lapis umum (SDM, aset, sewa, pendanaan, pajak, modal kerja, laporan) disesuaikan dari
# skenario_prd03/hitung.py; bagian B-E (penjualan, rendemen, ikutan, bahan, energi, shift, pool) ditulis baru.
import csv, math
from fractions import Fraction as F

OUT = '/home/claude/backtest/PRD-01'
MAS = OUT + '/masukan'

T = ['2027-01', '2027-02', '2027-03']
DAYS = {'2027-01': 31, '2027-02': 28, '2027-03': 31}
LIBUR = {'2027-01': 6, '2027-02': 5, '2027-03': 5}
P = ['pati', 'tepung']
C = ['industri pengguna', 'distributor']
S = ['persiapan bahan', 'proses utama', 'pengeringan', 'kemas']
M = ['bahan baku utama', 'bahan penolong', 'kemasan']
B = ['ampas dan bungkil', 'limbah persiapan']
J = ['listrik', 'gas', 'biomassa']
G = ['SDM tidak langsung', 'staf pabrik', 'penyusutan pabrik', 'listrik pabrik', 'air dan utilitas',
     'pemeliharaan mesin', 'pemeliharaan bangunan', 'rumah tangga pabrik', 'mutu dan sanitasi', 'asuransi pabrik']
K = ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK', 'JUAL', 'UMUM']
A = ['mesin proses utama', 'pengering baru', 'kendaraan distribusi', 'peralatan kantor']
FAS = ['kredit investasi', 'rekening koran']
DEPT = 'keuangan dan umum'
SEWA = 'gudang barang jadi'
BASIS = {'persiapan bahan': 'JAM', 'proses utama': 'BULANAN', 'pengeringan': 'JAM', 'kemas': 'BORONG'}
TAHAP_IKUTAN = {'ampas dan bungkil': 'proses utama', 'limbah persiapan': 'persiapan bahan'}

# ------------------------------------------------------------------ MASUKAN
# penjualan (kg)
VOL = {('pati', 'industri pengguna'): [30000, 33000, 25000],
       ('pati', 'distributor'): [20000, 23000, 17000],
       ('tepung', 'industri pengguna'): [24000, 27000, 20000],
       ('tepung', 'distributor'): [16000, 18000, 13000]}
H_ATAS = {('pati', 'industri pengguna'): 13000, ('pati', 'distributor'): 13500,
          ('tepung', 'industri pengguna'): 11000, ('tepung', 'distributor'): 11500}
H_BAWAH = {('pati', 'industri pengguna'): 11500, ('pati', 'distributor'): 12000,
           ('tepung', 'industri pengguna'): 9800, ('tepung', 'distributor'): 10000}
PORSI_ATAS = {'pati': F('0.8'), 'tepung': F('0.7')}
DISKON = {('pati', 'industri pengguna'): F('0.03'), ('pati', 'distributor'): F('0.06'),
          ('tepung', 'industri pengguna'): F('0.02'), ('tepung', 'distributor'): F('0.05')}
KLAIM = {('pati', 'industri pengguna'): F('0.01'), ('tepung', 'industri pengguna'): F('0.005')}
RETUR = {('pati', 'industri pengguna'): F('0.01'), ('pati', 'distributor'): F('0.02'),
         ('tepung', 'industri pengguna'): F('0.01'), ('tepung', 'distributor'): F('0.03')}

# produk ikutan
H_IKUTAN = {'ampas dan bungkil': [600, 600, 650], 'limbah persiapan': [200, 200, 200]}
OLAH_IKUTAN = {'ampas dan bungkil': F('0.10'), 'limbah persiapan': F('0.20')}
DIO_IKUTAN = {'ampas dan bungkil': 5, 'limbah persiapan': 3}
KOEF_LIMBAH = {'pati': F('0.06'), 'tepung': F('0.08')}
KOEF_AMPAS = {'pati': F('0.25'), 'tepung': F('0.15')}

# kapasitas
LINI = {'persiapan bahan': 1, 'proses utama': 1, 'pengeringan': 2, 'kemas': 1}
SHIFT = {'persiapan bahan': 2, 'proses utama': 2, 'pengeringan': 1, 'kemas': 1}
JAMSHIFT = {s: 8 for s in S}
HENTI = {'persiapan bahan': F('0.05'), 'proses utama': F('0.10'), 'pengeringan': F('0.05')}
SHIFT_CAD = {'proses utama': 1, 'pengeringan': 1}
BIAYA_SHIFT_DASAR = {'proses utama': 18000000, 'pengeringan': 9000000}
JM = {('pati', 'persiapan bahan'): F('0.0010'), ('pati', 'proses utama'): F('0.0012'),
      ('pati', 'pengeringan'): F('0.0020'), ('pati', 'kemas'): F('0.0015'),
      ('tepung', 'persiapan bahan'): F('0.0008'), ('tepung', 'proses utama'): F('0.0014'),
      ('tepung', 'pengeringan'): F('0.0025'), ('tepung', 'kemas'): F('0.0020')}
JO = {('pati', 'persiapan bahan'): F('0.0020'), ('pati', 'proses utama'): F('0.0015'),
      ('pati', 'pengeringan'): F('0.0010'), ('pati', 'kemas'): F('0.0040'),
      ('tepung', 'persiapan bahan'): F('0.0025'), ('tepung', 'proses utama'): F('0.0020'),
      ('tepung', 'pengeringan'): F('0.0012'), ('tepung', 'kemas'): F('0.0050')}
KAPN = F('0.85')
TARIF_BORONG = {'kemas': 120}   # Rp per kg keluar tahap, dasar Des 2026
TARIF_JAM = 20000               # Rp/jam, dasar Des 2026

# rendemen
REND_PERSIAPAN = {'pati': F('0.90'), 'tepung': F('0.85')}
KADAR_ZAT = {'pati': F('0.40'), 'tepung': F('0.60')}
LOSS_STANDAR = {'pati': F('0.05'), 'tepung': F('0.04')}
SUSUT_KERING = {'pati': F('0.20'), 'tepung': F('0.25')}
REND_KEMAS = {'pati': F('0.99'), 'tepung': F('0.98')}
REND = {p: {'persiapan bahan': REND_PERSIAPAN[p], 'proses utama': KADAR_ZAT[p] * (1 - LOSS_STANDAR[p]),
            'pengeringan': 1 - SUSUT_KERING[p], 'kemas': REND_KEMAS[p]} for p in P}

# bahan
RESEP_UTAMA = {'pati': F('1'), 'tepung': F('1.05')}          # kg bahan baku utama per kg masuk tahap pertama
RESEP_PENOLONG = {'pati': F('0.002'), 'tepung': F('0.001')}  # kg bahan penolong per kg masuk tahap pertama
KEMASAN_KG = {'pati': F('0.04'), 'tepung': F('0.05')}        # satuan kemasan per kg barang jadi
PROSES_ULANG = {'pati': F('0.02'), 'tepung': F('0.03')}
SELISIH = {'bahan baku utama': F('0.01'), 'kemasan': F('0.02')}
HARGA_KIRIMAN = [1500, 1560, 1560]   # Rp per kg bayar, bahan baku utama
REFAKSI = F('0.04')
HARGA_LOKAL = {'bahan penolong': [12000] * 3, 'kemasan': [3000] * 3}
DIOB = {'bahan baku utama': 4, 'bahan penolong': 20, 'kemasan': 15}
def harga_bahan(m, i):
    if m == 'bahan baku utama': return F(HARGA_KIRIMAN[i]) / (1 - REFAKSI)
    return F(HARGA_LOKAL[m][i])

# energi: (produk, tahap, jenis) -> satuan energi per kg masuk tahap
EN_UNIT = {}
LISTRIK_KG = {'pati': F('0.05'), 'tepung': F('0.04')}
GAS_KG = {'pati': F('0.002'), 'tepung': F('0.003')}
BIOMASSA_KG = {'pati': F('0.08'), 'tepung': F('0.10')}
LISTRIK_KEMAS = {'pati': F('0.01'), 'tepung': F('0.012')}   # sel lain L2.E3.ENERGI_UNIT, diisi langsung
for p in P:
    EN_UNIT[(p, 'proses utama', 'listrik')] = LISTRIK_KG[p]
    EN_UNIT[(p, 'proses utama', 'gas')] = GAS_KG[p]
    EN_UNIT[(p, 'pengeringan', 'biomassa')] = BIOMASSA_KG[p]
    EN_UNIT[(p, 'kemas', 'listrik')] = LISTRIK_KEMAS[p]
HENERGI = {'listrik': 1500, 'gas': 6000, 'biomassa': 800}

HARI_WIP = {'pati': 2, 'tepung': 1}
DIOJ = {'pati': 7, 'tepung': 5}
HAPUS_PCT = {'pati': F('0.01'), 'tepung': F('0.02')}
LUAS = {'pati': 600, 'tepung': 400}

POOL_DASAR = {'listrik pabrik': 12000000, 'air dan utilitas': 5000000, 'pemeliharaan mesin': 6000000,
              'pemeliharaan bangunan': 3000000, 'rumah tangga pabrik': 2000000, 'mutu dan sanitasi': 4000000,
              'asuransi pabrik': 1500000}
POOL_ID = {'listrik pabrik': 'L2.E3.POOL_LISTRIK_DASAR', 'air dan utilitas': 'L2.E3.POOL_AIR_DASAR',
           'pemeliharaan mesin': 'L2.E3.POOL_PEML_MESIN_DASAR', 'pemeliharaan bangunan': 'L2.E3.POOL_PEML_BANG_DASAR',
           'rumah tangga pabrik': 'L2.E3.POOL_RT_PABRIK_DASAR', 'mutu dan sanitasi': 'L2.E3.POOL_MUTU_DASAR',
           'asuransi pabrik': 'L2.E3.POOL_ASURANSI_PABRIK_DASAR'}
POOL_TARIF = {'listrik pabrik': 20000, 'pemeliharaan mesin': 8000}   # Rp per jam mesin, harga awal; air kosong
POOL_TARIF_ID = {'listrik pabrik': 'L2.E3.POOL_LISTRIK_TARIF', 'pemeliharaan mesin': 'L2.E3.POOL_PEML_MESIN_TARIF'}
POOL_VAR = {'SDM tidak langsung': F('0.2'), 'listrik pabrik': F('0.6'), 'air dan utilitas': F('0.5'),
            'pemeliharaan mesin': F('0.4')}

INFL = [F('0.005')] * 3
NAIK_UPAH = [F('0.05'), 0, 0]
HC = {'LANGSUNG': 8, 'TIDAK_LANGSUNG': 4, 'STAF_PABRIK': 3, 'JUAL': 4, 'UMUM': 4}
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
KIRIM = {'industri pengguna': 150, 'distributor': 250}
KOMISI = {'distributor': F('0.02')}
PROMOSI = 8000000
LISTING = {'distributor': 4000000}
CKPN_PCT = {'industri pengguna': F('0.01'), 'distributor': F('0.03')}
DSO = {'industri pengguna': 30, 'distributor': 15}
DPO_B, DPO_L = 20, 20

AS = {  # tujuan, umur, nilai sisa, tgl, harga awal, akum awal
    'mesin proses utama': ('PABRIK', 120, 0, '2022-01', 720000000, 360000000),
    'pengering baru': ('PABRIK', 60, 30000000, None, 0, 0),
    'kendaraan distribusi': ('JUAL', 96, 48000000, '2023-01', 240000000, 96000000),
    'peralatan kantor': ('UMUM', 36, 0, '2025-07', 36000000, 18000000)}
CAPEX = {('pengering baru', '2027-01'): 100000000, ('pengering baru', '2027-02'): 50000000}
SIAP = {'pengering baru': '2027-02'}
LEPAS = {'kendaraan distribusi': '2027-03'}
HASIL = {('kendaraan distribusi', '2027-03'): 150000000}

SEWA_MULAI, SEWA_MASA, SEWA_BAYAR, SEWA_DISK = '2027-02', 24, 10000000, F('0.12')
PREPAID_BAYAR = {'2027-01': 12000000}; MASA_MANFAAT = 12

BUNGA = {'kredit investasi': F('0.12'), 'rekening koran': F('0.15')}
ANGSURAN = 10000000
PLAFON = 300000000
KAS_MIN = 150000000

TPPN, PKENA, PMASUK = F('0.11'), {'industri pengguna': F('1'), 'distributor': F('0.8')}, F('0.9')
TPPH, KOREKSI, PPH25 = F('0.22'), 2000000, 5000000
LAIN_LAIN = {'2027-02': 1000000}
PDPT_BUNGA = 200000
DIVIDEN = {'2027-03': 400000000}

# saldo awal 31 Des 2026
O = dict(
    kas=260000000,
    piutang={'industri pengguna': 540000000, 'distributor': 150000000},
    ckpn={'industri pengguna': 5400000, 'distributor': 4500000},
    stok={'bahan baku utama': 40000, 'bahan penolong': 400, 'kemasan': 1800},
    hrg={'bahan baku utama': 1550, 'bahan penolong': 11800, 'kemasan': 2950},
    wip={'pati': 22000000, 'tepung': 9000000},
    fgu={'pati': 10000, 'tepung': 6000},
    fgc={'pati': 7800, 'tepung': 6800},
    iku={'ampas dan bungkil': 9000, 'limbah persiapan': 2400},
    ikc={'ampas dan bungkil': 520, 'limbah persiapan': 150},
    pinjaman={'kredit investasi': 500000000, 'rekening koran': 80000000},
    prepaid=6000000, akrual=14000000, utang_bahan=330000000, utang_lain=90000000,
    gaji={'LANGSUNG': 14000000, 'TIDAK_LANGSUNG': 2500000, 'STAF_PABRIK': 3800000, 'JUAL': 3900000, 'UMUM': 6400000},
    bpjs={'LANGSUNG': 1200000, 'TIDAK_LANGSUNG': 600000, 'STAF_PABRIK': 800000, 'JUAL': 900000, 'UMUM': 1300000},
    imbalan=120000000, ppn=18000000, pph=0, modal=300000000)
O['thr'] = {k: F(HC[k] * (GP[k] + TJ[k]) * FTHR[k] * 9, 12) for k in K}   # akrual Apr-Des 2026, upah lama
O['bonus'] = {k: 0 for k in K}
O['bahan'] = {m: O['stok'][m] * O['hrg'][m] for m in M}
O['fg'] = {p: O['fgu'][p] * O['fgc'][p] for p in P}
O['ikv'] = {b: O['iku'][b] * O['ikc'][b] for b in B}

# ------------------------------------------------------------------ util
def ti(t): return T.index(t)
def fmt(x, d=2):
    x = F(x)
    s = f"{float(x):,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())
def nxt_t(i): return T[i + 1] if i < len(T) - 1 else T[i]   # K-03

# ------------------------------------------------------------------ indeks (K-07)
IINF, IUPAH = {}, {}
a, b = F(1), F(1)
for i, t in enumerate(T):
    a *= (1 + INFL[i]); b *= (1 + NAIK_UPAH[i]); IINF[t] = a; IUPAH[t] = b

# ------------------------------------------------------------------ rencana barang jadi (K-23) + alur massa (K-21)
jual = {p: [sum(VOL[(p, c)][i] for c in C) for i in range(3)] for p in P}
PR = {t: {} for t in T}
for p in P:
    awal = F(O['fgu'][p])
    for i, t in enumerate(T):
        nxt = jual[p][i + 1] if i < 2 else jual[p][i]
        target = F(nxt * DIOJ[p], DAYS[t])
        hapus = awal * HAPUS_PCT[p]
        prod = max(F(0), jual[p][i] + target + hapus - awal)
        akhir = awal + prod - jual[p][i] - hapus
        uin, uout = {}, {}
        x = prod
        for s in reversed(S):      # dari hilir ke hulu: masuk = keluar / rendemen
            uout[s] = x
            uin[s] = x / REND[p][s]
            x = uin[s]
        ik = {b: uin[TAHAP_IKUTAN[b]] * (KOEF_AMPAS[p] if b == 'ampas dan bungkil' else KOEF_LIMBAH[p]) for b in B}
        susut = {s: uin[s] - uout[s] - sum(ik[b] for b in B if TAHAP_IKUTAN[b] == s) for s in S}
        PR[t][p] = dict(awal=awal, jual=F(jual[p][i]), target=target, hapus=hapus, prod=prod, akhir=akhir,
                        nxt=nxt, uin=uin, uout=uout, ik=ik, susut=susut)
        awal = akhir

# ------------------------------------------------------------------ jam, utilisasi, shift tambahan (K-20, K-22, K-22a, K-31)
CAP = {t: {} for t in T}
for t in T:
    hk = DAYS[t] - LIBUR[t]
    jps = {s: hk * JAMSHIFT[s] * LINI[s] * (1 - HENTI.get(s, 0)) for s in S}      # jam mesin per shift
    avail = {s: SHIFT[s] * jps[s] for s in S}                                     # shift dasar
    jm_s = {s: sum(PR[t][p]['uin'][s] * JM[(p, s)] for p in P) for s in S}
    jo_s = {s: sum(PR[t][p]['uin'][s] * JO[(p, s)] for p in P) for s in S}
    util = {s: jm_s[s] / avail[s] for s in S}
    umax = max(util.values())
    fs = min(F(1), umax / KAPN)
    kurang = {s: max(F(0), jm_s[s] - avail[s]) for s in S}
    shift_buka = {s: min(SHIFT_CAD.get(s, 0), math.ceil(kurang[s] / jps[s])) for s in S}
    biaya_shift = {s: shift_buka[s] * BIAYA_SHIFT_DASAR.get(s, 0) * IUPAH[t] for s in S}
    efektif = {s: avail[s] + shift_buka[s] * jps[s] for s in S}
    jm_p = {p: sum(PR[t][p]['uin'][s] * JM[(p, s)] for s in S) for p in P}
    jo_p = {p: sum(PR[t][p]['uin'][s] * JO[(p, s)] for s in S) for p in P}
    CAP[t] = dict(hk=hk, jps=jps, avail=avail, jm_s=jm_s, jo_s=jo_s, util=util, umax=umax, fs=fs, kurang=kurang,
                  shift=shift_buka, biaya_shift=biaya_shift, efektif=efektif, jm_p=jm_p, jo_p=jo_p,
                  jm_tot=sum(jm_p.values()), jo_tot=sum(jo_p.values()))

# ------------------------------------------------------------------ produk ikutan (K-23a, K-23b, K-15)
IK = {t: {} for t in T}
for b in B:
    su, sv = F(O['iku'][b]), F(O['ikv'][b])
    for i, t in enumerate(T):
        harga = F(H_IKUTAN[b][i])
        nrv = harga * (1 - OLAH_IKUTAN[b])
        per_p = {p: PR[t][p]['ik'][b] for p in P}
        bentuk = sum(per_p.values())
        bentuk_n = sum(PR[nxt_t(i)][p]['ik'][b] for p in P)
        masuk = bentuk * nrv
        target = bentuk_n * DIO_IKUTAN[b] / DAYS[t]
        ju = max(F(0), su + bentuk - target)
        avg = (sv + masuk) / (su + bentuk)
        hpp = ju * avg
        pdpt = ju * harga
        olah = pdpt * OLAH_IKUTAN[b]
        IK[t][b] = dict(su=su, sv=sv, harga=harga, nrv=nrv, per_p=per_p, bentuk=bentuk, bentuk_n=bentuk_n, masuk=masuk,
                        target=target, ju=ju, avg=avg, hpp=hpp, pdpt=pdpt, olah=olah, eu=su + bentuk - ju, ev=sv + masuk - hpp)
        su, sv = su + bentuk - ju, sv + masuk - hpp
KREDIT = {t: {p: sum(PR[t][p]['ik'][b] * IK[t][b]['nrv'] for b in B) for p in P} for t in T}

# ------------------------------------------------------------------ bahan (K-24..K-27)
def pakai_qty(t, p, m):
    r = PR[t][p]
    masuk = r['uin'][S[0]]
    if m == 'bahan baku utama': q = masuk * RESEP_UTAMA[p] * (1 - PROSES_ULANG[p])
    elif m == 'bahan penolong': q = masuk * RESEP_PENOLONG[p] * (1 - PROSES_ULANG[p])
    else: q = r['prod'] * KEMASAN_KG[p]
    return q * (1 + SELISIH.get(m, 0))
USE = {t: {(p, m): pakai_qty(t, p, m) for p in P for m in M} for t in T}
BH = {t: {} for t in T}
for m in M:
    sq, sv = F(O['stok'][m]), F(O['bahan'][m])
    for i, t in enumerate(T):
        use = sum(USE[t][(p, m)] for p in P)
        use_n = sum(USE[nxt_t(i)][(p, m)] for p in P)
        target = use_n * DIOB[m] / DAYS[t]
        beli = max(F(0), use + target - sq)
        h = harga_bahan(m, i)
        beli_rp = beli * h
        avg = (sv + beli_rp) / (sq + beli)
        use_rp = use * avg
        BH[t][m] = dict(sq=sq, sv=sv, use=use, use_n=use_n, target=target, beli=beli, h=h, beli_rp=beli_rp,
                        avg=avg, use_rp=use_rp, eq=sq + beli - use, ev=sv + beli_rp - use_rp)
        sq, sv = sq + beli - use, sv + beli_rp - use_rp

# ------------------------------------------------------------------ aset tetap, sewa, prepaid (K-60..K-65)
def mi(ym):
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
        harian = borong = shiftb = F(0)
        if k == 'LANGSUNG':   # K-52
            harian = sum(CAP[t]['jo_s'][s] for s in S if BASIS[s] == 'JAM') * TARIF_JAM * IUPAH[t]
            borong = sum(sum(PR[t][p]['uout'][s] for p in P) * TARIF_BORONG.get(s, 0) for s in S if BASIS[s] == 'BORONG') * IUPAH[t]
            shiftb = sum(CAP[t]['biaya_shift'].values())
        upah_hb = harian + borong + shiftb      # "upah harian dan borongan" termasuk biaya shift tambahan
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
        tot = gaji + upah_hb + thr + bon + bpjs
        ug = (gaji + upah_hb) * HBG / DAYS[t]
        ub = bpjs * HBB / DAYS[t]
        SD[t][k] = dict(dasar=dasar, gaji=gaji, harian=harian, borong=borong, shiftb=shiftb, upah_hb=upah_hb, thr=thr, bon=bon,
                        kes=kes, jht=jht, jkk=jkk, jkm=jkm, jp=jp, bpjs=bpjs, tot=tot, ug=ug, ub=ub, thr_aw=thr_aw,
                        thr_bayar=thr_bayar, thr_ak=thr_b[k], bon_ak=bon_b[k], bon_bayar=bon_bayar)

# ------------------------------------------------------------------ biaya produksi (K-28..K-35)
CO = {t: {} for t in T}
wip_b = {p: F(O['wip'][p]) for p in P}
fgv_b = {p: F(O['fg'][p]) for p in P}
for t in T:
    I = IINF[t]; cap = CAP[t]
    # energi proses (K-28): unit MASUK tahap x pemakaian x harga x indeks inflasi
    en = {}
    for p in P:
        d = {}
        for (pp, s, j), q in EN_UNIT.items():
            if pp == p: d[(s, j)] = PR[t][p]['uin'][s] * q * HENERGI[j] * I
        en[p] = dict(rinci=d, tot=sum(d.values()))
    # pool (K-29): bagian dasar
    peny_pabrik = sum(FA[t][a_]['peny'] for a_ in A if AS[a_][0] == 'PABRIK') + LS[t]['peny']
    pool = {'SDM tidak langsung': SD[t]['TIDAK_LANGSUNG']['tot'], 'staf pabrik': SD[t]['STAF_PABRIK']['tot'],
            'penyusutan pabrik': peny_pabrik}
    for g_, v in POOL_DASAR.items():
        pool[g_] = v * I
    # bagian mengikuti kegiatan (K-29a)
    gerak = {g_: POOL_TARIF.get(g_, 0) * cap['jm_tot'] * I for g_ in ('listrik pabrik', 'air dan utilitas', 'pemeliharaan mesin')}
    gerak_tot = sum(gerak.values())
    ovh_gerak = {p: gerak_tot * cap['jm_p'][p] / cap['jm_tot'] for p in P}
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
    # upah langsung (K-33): seluruh biaya SDM LANGSUNG menurut jam orang
    Lg = SD[t]['LANGSUNG']
    upah = {p: Lg['tot'] * cap['jo_p'][p] / cap['jo_tot'] for p in P}
    for p in P:
        bahan_m = {m: USE[t][(p, m)] * BH[t][m]['avg'] for m in M}
        bahan = sum(bahan_m.values())
        ovh_alok = sum(alok[p].values())
        ovh = ovh_alok + ovh_gerak[p]
        biaya = bahan + upah[p] + en[p]['tot'] + ovh - KREDIT[t][p]
        wip1 = biaya * HARI_WIP[p] / DAYS[t]
        sel = biaya + wip_b[p] - wip1
        r_ = PR[t][p]
        cpp = (fgv_b[p] + sel) / (r_['awal'] + r_['prod'])
        hpp = r_['jual'] * cpp; afk = r_['hapus'] * cpp
        fg1 = fgv_b[p] + sel - hpp - afk
        CO[t][p] = dict(bahan=bahan, bahan_m=bahan_m, upah=upah[p], en=en[p], ovh=ovh, ovh_alok=ovh_alok, ovh_gerak=ovh_gerak[p],
                        alok=alok[p], kredit=KREDIT[t][p], biaya=biaya, wip0=wip_b[p], wip1=wip1,
                        sel=sel, fg0=fgv_b[p], cpp=cpp, hpp=hpp, afk=afk, fg1=fg1)
        wip_b[p] = wip1; fgv_b[p] = fg1
    CO[t]['_'] = dict(pool=pool, gerak=gerak, gerak_tot=gerak_tot, var=var, tet=tet, serap=serap, idle=idle, basis=basis,
                      peny_pabrik=peny_pabrik)

# ------------------------------------------------------------------ penjualan, beban, pajak, kas
R = {}
st = dict(kas=F(O['kas']), piut={c: F(O['piutang'][c]) for c in C}, ckpn={c: F(O['ckpn'][c]) for c in C},
          akr=F(O['akrual']), ub=F(O['utang_bahan']), ul=F(O['utang_lain']), imb=F(O['imbalan']), ppn=F(O['ppn']),
          pph=F(O['pph']), ki=F(O['pinjaman']['kredit investasi']), rk=F(O['pinjaman']['rekening koran']),
          modal=F(O['modal']), ug={k: F(O['gaji'][k]) for k in K}, ubp={k: F(O['bpjs'][k]) for k in K},
          lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0))

def bs_open():
    piut = sum(O['piutang'].values()); ck = sum(O['ckpn'].values())
    pers = sum(O['bahan'].values()) + sum(O['wip'].values()) + sum(O['fg'].values()) + sum(O['ikv'].values())
    mka = piut - ck + pers + O['prepaid'] + max(0, -O['ppn']) + max(0, -O['pph'])
    mkl = (O['utang_bahan'] + O['utang_lain'] + O['akrual'] + sum(O['thr'].values()) + sum(O['gaji'].values()) +
           sum(O['bpjs'].values()) + sum(O['bonus'].values()) + O['imbalan'] + max(0, O['pph']) + max(0, O['ppn']))
    fa = sum(AS[a_][4] - AS[a_][5] for a_ in A)
    aset = O['kas'] + mka + fa
    liab = mkl + sum(O['pinjaman'].values())
    return dict(mka=F(mka), mkl=F(mkl), aset=F(aset), liab=F(liab), pers=F(pers), fa=F(fa))
OPEN = bs_open()
O['saldo_laba'] = OPEN['aset'] - OPEN['liab'] - O['modal']
st['sl'] = O['saldo_laba']
prev = dict(mka=OPEN['mka'], mkl=OPEN['mkl'])

HDAFTAR = {(p, c): H_ATAS[(p, c)] * PORSI_ATAS[p] + H_BAWAH[(p, c)] * (1 - PORSI_ATAS[p]) for p in P for c in C}  # K-10

for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]
    # pendapatan (K-10..K-16)
    rev = {}
    for p in P:
        for c in C:
            v = VOL[(p, c)][i]; kot = v * HDAFTAR[(p, c)]
            pot = kot * DISKON.get((p, c), 0); kl = kot * KLAIM.get((p, c), 0); ret = RETUR.get((p, c), 0) * (kot - pot)
            rev[(p, c)] = dict(v=v, h=HDAFTAR[(p, c)], kot=kot, pot=pot, kl=kl, ret=ret, neto=kot - pot - kl - ret)
    neto_c = {c: sum(rev[(p, c)]['neto'] for p in P) for c in C}
    pd_ik = sum(IK[t][b]['pdpt'] for b in B)
    pend = sum(neto_c.values()) + pd_ik
    # beban pokok (K-37)
    hpp_p = sum(CO[t][p]['hpp'] for p in P); afk = sum(CO[t][p]['afk'] for p in P); idle = CO[t]['_']['idle']
    hpp_ik = sum(IK[t][b]['hpp'] for b in B)
    hpp = hpp_p + idle + afk + hpp_ik
    # beban penjualan (K-40..K-44, K-90, K-15)
    vol_c = {c: sum(VOL[(p, c)][i] for p in P) for c in C}
    kirim = sum(vol_c[c] * KIRIM[c] for c in C)
    komisi = sum(neto_c[c] * KOMISI.get(c, 0) for c in C)
    promosi = PROMOSI * I
    listing = sum(LISTING.get(c, 0) for c in C)
    olah_ik = sum(IK[t][b]['olah'] for b in B)
    piut = {c: neto_c[c] * (1 + PKENA[c] * TPPN) * DSO[c] / D for c in C}
    ckpn = {c: piut[c] * CKPN_PCT[c] for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = sum(FA[t][a_]['peny'] for a_ in A if AS[a_][0] == 'JUAL')
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + olah_ik
    # beban umum (K-45)
    ga = {k_: v * I for k_, v in GA.items()}
    ga_tot = sum(ga.values())
    peny_umum = sum(FA[t][a_]['peny'] for a_ in A if AS[a_][0] == 'UMUM')
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + IMBAL + PP[t]['amort']
    # lain-lain, keuangan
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
    ppn_k = sum(neto_c[c] * PKENA[c] for c in C) * TPPN + pd_ik * TPPN
    beli_b = sum(BH[t][m]['beli_rp'] for m in M)
    pool_tunai = sum(CO[t]['_']['pool'][g_] for g_ in POOL_DASAR) + CO[t]['_']['gerak_tot']
    energi = sum(CO[t][p]['en']['tot'] for p in P)
    dasar_lain = ga_tot + pool_tunai + energi + kirim + promosi + listing + olah_ik
    capex = sum(FA[t][a_]['capex'] for a_ in A)
    ppn_m = (beli_b + dasar_lain + capex) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph_akhir = st['pph'] + pph - PPH25
    # modal kerja (K-90..K-96)
    ub = beli_b * (1 + TPPN * PMASUK) * DPO_B / D
    ul = dasar_lain * (1 + TPPN * PMASUK) * DPO_L / D
    akr = (ga_tot + pool_tunai + energi) * HAKR / D
    imb = st['imb'] + IMBAL - PESANGON.get(t, 0)
    pers_b = sum(BH[t][m]['ev'] for m in M); pers_w = sum(CO[t][p]['wip1'] for p in P); pers_j = sum(CO[t][p]['fg1'] for p in P)
    pers_i = sum(IK[t][b]['ev'] for b in B)
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    mka = (sum(piut.values()) - sum(ckpn.values()) + pers_b + pers_w + pers_j + pers_i + PP[t]['akhir']
           + max(F(0), -ppn_akhir) + max(F(0), -pph_akhir))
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
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['upah_hb'] - (SD[t][k]['ug'] - st['ug'][k]) +
                  SD[t][k]['bpjs'] - (SD[t][k]['ub'] - st['ubp'][k]) + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    masuk = (sum(neto_c[c] * (1 + PKENA[c] * TPPN) for c in C) - (sum(piut.values()) - sum(st['piut'].values()))
             + pd_ik * (1 + TPPN) + hasil + PDPT_BUNGA + LAIN_LAIN.get(t, 0) + max(F(0), rv))
    keluar = (beli_b * (1 + TPPN * PMASUK) - (ub - st['ub']) + dasar_lain * (1 + TPPN * PMASUK) - (ul - st['ul']) - (akr - st['akr'])
              + komisi + sdm_kas + PESANGON.get(t, 0) + PP[t]['bayar'] + capex * (1 + TPPN * PMASUK) + LS[t]['bayar']
              + bunga_ki + bunga_rk + ANGSURAN + setor + PPH25 + DIVIDEN.get(t, 0) + max(F(0), -rv))
    kas_langsung = st['kas'] + masuk - keluar
    # neraca (K-102)
    fa_h = sum(FA[t][a_]['h'] for a_ in A); fa_ak = sum(FA[t][a_]['ak'] for a_ in A); adp = sum(FA[t][a_]['adp'] for a_ in A)
    ki = st['ki'] - ANGSURAN; rk = st['rk'] + rv
    sl = st['sl'] + lb - DIVIDEN.get(t, 0)
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou']
    liab = mkl + ki + rk + LS[t]['liab']
    ek = st['modal'] + sl
    R[t] = dict(rev=rev, neto_c=neto_c, pd_ik=pd_ik, pend=pend, hpp_p=hpp_p, idle=idle, afk=afk, hpp_ik=hpp_ik, hpp=hpp,
                vol_c=vol_c, kirim=kirim, komisi=komisi, promosi=promosi, listing=listing, olah_ik=olah_ik, piut=piut,
                ckpn=ckpn, ckpn0=sum(st['ckpn'].values()), piut0=sum(st['piut'].values()), bck=bck, peny_jual=peny_jual,
                bj=bj, ga=ga, ga_tot=ga_tot, peny_umum=peny_umum, bu=bu, laba_lepas=laba_lepas, lain=lain, ebit=ebit,
                peny_tot=peny_tot, ebitda=ebit + peny_tot, bunga_ki=bunga_ki, bunga_rk=bunga_rk, keu=keu, lsp=lsp, pkp=pkp,
                pph_ytd=pph_ytd, pph=pph, lb=lb, ppn_k=ppn_k, beli_b=beli_b, pool_tunai=pool_tunai, energi=energi,
                dasar_lain=dasar_lain, capex=capex, ppn_m=ppn_m, setor=setor, ppn_awal=st['ppn'], ppn_akhir=ppn_akhir,
                pph_awal=st['pph'], pph_akhir=pph_akhir, ub=ub, ul=ul, akr=akr, imb=imb, pers_b=pers_b, pers_w=pers_w,
                pers_j=pers_j, pers_i=pers_i, thr=thr, bon=bon, ug=ug, ubp=ubp, mka=mka, mkl=mkl, mka0=prev['mka'],
                mkl0=prev['mkl'], op=op, hasil=hasil, inv=inv, fin0=fin0, kas_pre=kas_pre, rv=rv, fin=fin, kas0=st['kas'],
                kas=kas, kas_langsung=kas_langsung, masuk=masuk, keluar=keluar, fa_h=fa_h, fa_ak=fa_ak, adp=adp, ki=ki,
                rk=rk, sl=sl, sl0=st['sl'], aset=aset, liab=liab, ek=ek, rou=LS[t]['rou'], liab_sewa=LS[t]['liab'],
                prepaid=PP[t]['akhir'], ki0=st['ki'], rk0=st['rk'], sdm_kas=sdm_kas, imb0=st['imb'])
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, ki=ki, rk=rk, sl=sl,
              ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K})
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
            for s in S:
                r_ = PR[t][p]
                ik = sum(r_['ik'][b] for b in B if TAHAP_IKUTAN[b] == s)
                out.append((t, f'neraca massa {p}/{s}', r_['uin'][s] - r_['uout'][s] - ik - r_['susut'][s]))
                assert r_['susut'][s] >= 0, (t, p, s)
        out.append((t, 'kredit ikutan - nilai masuk persediaan ikutan',
                    sum(KREDIT[t].values()) - sum(IK[t][b]['masuk'] for b in B)))
        c_ = CO[t]['_']
        out.append((t, 'pool dasar - (alokasi + menganggur)',
                    sum(c_['pool'].values()) - sum(CO[t][p]['ovh_alok'] for p in P) - c_['idle']))
        out.append((t, 'gerak - alokasi gerak', c_['gerak_tot'] - sum(CO[t][p]['ovh_gerak'] for p in P)))
        out.append((t, 'SDM langsung - upah produk', SD[t]['LANGSUNG']['tot'] - sum(CO[t][p]['upah'] for p in P)))
    return out

# ------------------------------------------------------------------ Revisi 11: biaya konversi diserap (KEBIJAKAN bagian O, K-34)
KONV, DISERAP, LRK = {}, {}, {}      # per bulan: biaya konversi per produk; saldo kumulatif BIAYA_DISERAP; akun laba rugi lengkap kumulatif
_ser, _lr, _lbk = F(0), {}, F(0)
for t in T:
    x = R[t]; c_ = CO[t]['_']
    # K-33 upah langsung + K-28 energi proses + K-32/K-29a overhead (alokasi pool + bagian mengikuti kegiatan)
    KONV[t] = {p: dict(upah=CO[t][p]['upah'], energi=CO[t][p]['en']['tot'], alok=CO[t][p]['ovh_alok'], gerak=CO[t][p]['ovh_gerak']) for p in P}
    konv = sum(sum(d.values()) for d in KONV[t].values())
    # pemeriksaan silang dari sisi sifat biaya
    silang = SD[t]['LANGSUNG']['tot'] + sum(c_['pool'].values()) + c_['gerak_tot'] + x['energi'] - c_['idle']
    assert konv == silang, (t, konv, silang)
    _ser -= konv; DISERAP[t] = _ser
    # akun laba rugi lengkap menurut sifat, untuk hubungan kontrol TB (2); yang tidak ditulis di kunci.csv tetap dihitung di sini
    bulan = {'PENJUALAN': -sum(r_['kot'] for r_ in x['rev'].values()), 'POTONGAN': sum(r_['pot'] for r_ in x['rev'].values()),
             'KLAIM': sum(r_['kl'] for r_ in x['rev'].values()), 'RETUR': sum(r_['ret'] for r_ in x['rev'].values()),
             'PDPT_SAMPINGAN': -x['pd_ik'], 'HPP': x['hpp_p'], 'IDLE': x['idle'], 'AFKIR': x['afk'], 'HPP_IKUTAN': x['hpp_ik'],
             'ENERGI': x['energi'], 'OVH_* (tujuh pool tunai)': x['pool_tunai'],
             'GAJI_POKOK': sum(SD[t][k]['gaji'] for k in K), 'UPAH_HARIAN': sum(SD[t][k]['upah_hb'] for k in K),
             'THR': sum(SD[t][k]['thr'] for k in K), 'BONUS': sum(SD[t][k]['bon'] for k in K), 'BPJS_*': sum(SD[t][k]['bpjs'] for k in K),
             'IMBALAN': F(IMBAL), 'PENY': sum(FA[t][a_]['peny'] for a_ in A), 'PENY_ROU': LS[t]['peny'],
             'KIRIM': x['kirim'], 'KOMISI': x['komisi'], 'PROMOSI': x['promosi'], 'LISTING': x['listing'], 'CKPN_BEBAN': x['bck'],
             'JUAL_KHUSUS': x['olah_ik'], 'GA_*': x['ga_tot'], 'AMORT_PREPAID': PP[t]['amort'], 'JASA_MANAJEMEN': F(0),
             'LABA_JUAL_ASET': -x['laba_lepas'], 'LAIN_LAIN': -(F(LAIN_LAIN.get(t, 0))), 'PROVISI_BEBAN': F(0), 'PDPT_BUNGA': -(F(PDPT_BUNGA)),
             'BUNGA_BANK': x['bunga_ki'] + x['bunga_rk'], 'BUNGA_SEWA': LS[t]['bunga'], 'PAJAK_KINI': x['pph'], 'PAJAK_TANGGUHAN': F(0),
             'BIAYA_DISERAP': -konv}
    for k_, v_ in bulan.items(): _lr[k_] = _lr.get(k_, F(0)) + v_
    LRK[t] = dict(_lr); _lbk += x['lb']
    assert sum(LRK[t].values()) == -_lbk + LRK[t]['IDLE'], (t, float(sum(LRK[t].values()) + _lbk - LRK[t]['IDLE']))
    LRK[t]['_lb_kum'] = _lbk

if __name__ == '__main__':
    for t in T:
        x = R[t]; cap = CAP[t]
        print('==', t)
        print(' prod', {p: float(PR[t][p]['prod']) for p in P}, 'uin', {p: [round(float(PR[t][p]['uin'][s])) for s in S] for p in P})
        print(' util', {s: round(float(cap['util'][s]), 4) for s in S}, 'fs', float(cap['fs']), 'shift', cap['shift'],
              'kurang', {s: round(float(v), 2) for s, v in cap['kurang'].items()}, 'jps', {s: float(v) for s, v in cap['jps'].items()})
        print(' cpp', {p: round(float(CO[t][p]['cpp'])) for p in P}, 'biaya', {p: round(float(CO[t][p]['biaya'])) for p in P})
        for p in P:
            c = CO[t][p]
            print('  ', p, 'bahan', round(float(c['bahan'])), 'upah', round(float(c['upah'])), 'en', round(float(c['en']['tot'])),
                  'ovh', round(float(c['ovh'])), 'gerak', round(float(c['ovh_gerak'])), 'kredit', round(float(c['kredit'])))
        for b in B:
            k = IK[t][b]
            print('  ', b, 'bentuk', round(float(k['bentuk'])), 'jual', round(float(k['ju'])), 'avg', round(float(k['avg']), 2),
                  'akhir', round(float(k['eu'])), round(float(k['ev'])))
        for m in M:
            h = BH[t][m]
            print('  ', m, 'pakai', round(float(h['use'])), 'beli', round(float(h['beli'])), 'avg', round(float(h['avg']), 2), 'akhir', round(float(h['eq'])))
        print(' pend', rnd(x['pend']), 'hpp', rnd(x['hpp']), 'idle', rnd(x['idle']), 'bj', rnd(x['bj']), 'bu', rnd(x['bu']),
              'ebit', rnd(x['ebit']), 'lb', rnd(x['lb']))
        print(' kas', rnd(x['kas']), 'op', rnd(x['op']), 'rv', rnd(x['rv']), 'rk', rnd(x['rk']), 'ppn', rnd(x['ppn_akhir']),
              'piut', rnd(sum(x['piut'].values())), 'ub', rnd(x['ub']), 'ul', rnd(x['ul']), 'akr', rnd(x['akr']), 'ug', rnd(x['ug']))
    print('saldo laba awal', O['saldo_laba'], 'aset awal', OPEN['aset'])
    bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
    print('periksa: selisih tidak nol =', bad)
