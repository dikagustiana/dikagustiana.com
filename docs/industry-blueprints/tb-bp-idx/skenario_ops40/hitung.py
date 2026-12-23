# Hitung tangan KUNCI OPS-40 (penyusun skenario), langsung dari KEBIJAKAN.md OPS-40.
# Tidak membaca registry/mesin. Presisi penuh (Fraction); pembulatan hanya saat menulis kunci.
# Lapis umum (SDM, aset, sewa, pendanaan, pajak, modal kerja, laporan) disesuaikan dari skenario_prd01/hitung.py
# setelah membaca ulang K-01..K-09 dan K-40..K-104 OPS-40; bagian B-E (kapasitas palet-hari, okupansi, layanan,
# pembayaran di muka, uang jaminan, aset kontrak, bahan, energi, upah, pool) ditulis baru.
import csv
from fractions import Fraction as F

OUT = '/home/claude/backtest/OPS-40'
MAS = OUT + '/masukan'

T = ['2027-01', '2027-02', '2027-03']
DAYS = {'2027-01': 31, '2027-02': 28, '2027-03': 31}
LIBUR = {'2027-01': 6, '2027-02': 5, '2027-03': 5}
DG, BK, DD = 'posisi palet dingin', 'posisi palet beku', 'area dedicated'
TP = [DG, BK, DD]                                   # dimensi t
KT, SP, DC = 'pelanggan kontrak', 'pelanggan spot', 'pelanggan dedicated'
C = [KT, SP, DC]                                    # dimensi c
HM, HK, BL, JT = 'handling masuk', 'handling keluar', 'blasting', 'jasa tambahan'
Q = [HM, HK, BL, JT]                                # dimensi q
PB, RF = 'bahan pembungkus', 'refrigeran'
M = [PB, RF]                                        # dimensi m
J = ['listrik']
G = ['SDM tidak langsung', 'staf operasi', 'penyusutan aset operasi', 'listrik fasilitas', 'air dan utilitas',
     'pemeliharaan peralatan', 'pemeliharaan bangunan', 'kebersihan dan keamanan', 'keselamatan dan mutu', 'asuransi operasi']
K = ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK', 'JUAL', 'UMUM']
A = ['bangunan gudang berpendingin', 'mesin pendingin', 'rak dan pendingin baru', 'kendaraan operasional', 'peralatan kantor']
FAS = ['kredit investasi', 'rekening koran']
DEPT = 'keuangan dan umum'
SEWA = 'forklift sewa'
BASIS = {DG: 'JAM', BK: 'BORONG', DD: 'BULANAN'}

# ------------------------------------------------------------------ MASUKAN
# C. kapasitas (K-20)
POSISI = {DG: 1200, BK: 800, DD: 400}
POSISI_TUTUP = {DG: [0, 40, 0]}                    # mesin pendingin satu ruang dingin diperbaiki di Februari
HARI_TUTUP = {BK: [0, 0, 2], DD: [0, 0, 1]}        # defrost besar dan pemeliharaan di Maret
LUAS = {DG: F('1.5'), BK: F('1.5'), DD: F(2)}
PUTARAN = 1
# permintaan palet-hari (K-21)
MINTA = {(DG, KT): [18000, 19000, 16000], (DG, SP): [10000, 16000, 8000],
         (BK, KT): [14000, 13000, 12000], (BK, SP): [6000, 5600, 5000],
         (DD, DC): [8000, 7600, 8400]}
# tarif (K-10), minimum (K-22), potongan dan klaim (K-11, K-12)
TARIF = {(DG, KT): 9000, (DG, SP): 11000, (BK, KT): 12000, (BK, SP): 14500, (DD, DC): 5000}
SEWA_AREA = {(DD, DC): 186000}                     # Rp per posisi per bulan
MIN_CHARGE = {(BK, KT): 12400}                     # palet-hari per bulan
POSISI_TETAP = {(DD, DC): 300}                     # posisi disewa tetap
DISKON = {(DG, KT): F('0.05'), (BK, KT): F('0.04'), (DD, DC): F('0.03')}
KLAIM_SUHU = {(DG, KT): F('0.002'), (BK, KT): F('0.004'), (BK, SP): F('0.006')}
KLAIM_HILANG = {(DG, KT): F('0.001'), (DG, SP): F('0.002'), (DD, DC): F('0.001')}
# layanan (K-15, K-23)
LAMA = {DG: 10, BK: 20, DD: 25}
KG_PALET = {DG: 600, BK: 800, DD: 700}
PORSI_BLAST = {BK: F('0.25'), DD: F('0.10')}
JASA_POSISI = {DG: F('0.02'), BK: F('0.01'), DD: F('0.05')}
TARIF_Q = {HM: {KT: 20000, SP: 24000, DC: 18000}, HK: {KT: 18000, SP: 22000, DC: 16000},
           BL: {KT: 450, SP: 520, DC: 400}, JT: {KT: 15000, SP: 18000, DC: 14000}}
TARIF_Q_ID = {HM: 'L3.OPS40.TARIF_HANDLING_MASUK', HK: 'L3.OPS40.TARIF_HANDLING_KELUAR',
              BL: 'L3.OPS40.TARIF_BLASTING', JT: 'L3.OPS40.TARIF_JASA_TAMBAHAN'}
# jam orang dan jam alat (K-23a)
JAM_ORANG_PALET = {DG: F('0.5'), BK: F('0.6'), DD: F('0.4')}
JAM_KOMPRESOR = {DG: F('0.05'), BK: F('0.08'), DD: F('0.06')}
KG_BATCH, JAM_BATCH = 4000, 8
JAM_ORANG_HARI, HC_HARIAN = 8, 30
# pembayaran di muka, uang jaminan, aset kontrak (K-18, K-19, K-19a)
TERIMA_MUKA = {(DC, '2027-01'): 90000000, (KT, '2027-03'): 60000000}
MASA_MUKA = {DC: 3, KT: 2}
DEP_TERIMA = {(SP, '2027-01'): 10000000}
DEP_KEMBALI = {(KT, '2027-02'): 5000000}
DEP_POTONG = {(SP, '2027-03'): 3000000}
HARI_BELUM_TAGIH = {KT: 3, DC: 5}
BEBAN_JUAL_LAIN = {KT: [4000000, 4000000, 5000000], SP: [1500000, 1500000, 1500000]}
# D. bahan dan energi
REFRIGERAN = {DG: F('0.002'), BK: F('0.004'), DD: F('0.003')}   # kg per palet-hari
PEMBUNGKUS = F('0.25')                                         # rol per palet masuk
HARGA_LOKAL = {PB: [40000, 40000, 42000], RF: [150000, 155000, 155000]}
DIOB = {PB: 10, RF: 30}
KWH_POSISI = {DG: F('1.5'), BK: F(3), DD: F(2)}
KWH_KG_BLAST = F('0.15')
TARIF_LISTRIK = 1500
# E. upah dan pool
TARIF_JAM = 22000
TARIF_BORONG = {BK: 900}                 # Rp per palet-hari terjual
TARIF_BORONG_Q = {HM: 2000, BL: 40}      # Rp per palet masuk; Rp per kg blasting
POOL_DASAR = {'listrik fasilitas': 20000000, 'air dan utilitas': 6000000, 'pemeliharaan peralatan': 9000000,
              'pemeliharaan bangunan': 5000000, 'kebersihan dan keamanan': 7000000, 'keselamatan dan mutu': 4000000,
              'asuransi operasi': 3000000}
POOL_ID = {'listrik fasilitas': 'L2.E5.POOL_LISTRIK_DASAR', 'air dan utilitas': 'L2.E5.POOL_AIR_DASAR',
           'pemeliharaan peralatan': 'L2.E5.POOL_PEML_ALAT_DASAR', 'pemeliharaan bangunan': 'L2.E5.POOL_PEML_BANG_DASAR',
           'kebersihan dan keamanan': 'L2.E5.POOL_KEBERSIHAN_DASAR', 'keselamatan dan mutu': 'L2.E5.POOL_MUTU_DASAR',
           'asuransi operasi': 'L2.E5.POOL_ASURANSI_DASAR'}
POOL_TARIF = {'listrik fasilitas': 5000, 'air dan utilitas': 100}   # Rp/jam alat; Rp/palet-hari terjual; pool 6 kosong
POOL_TARIF_ID = {'listrik fasilitas': 'L2.E5.POOL_LISTRIK_TARIF', 'air dan utilitas': 'L2.E5.POOL_AIR_TARIF'}
POOL_VAR = {'SDM tidak langsung': F('0.2'), 'listrik fasilitas': F('0.5'), 'air dan utilitas': F('0.4'),
            'pemeliharaan peralatan': F('0.3')}
POOL_BASIS = {'SDM tidak langsung': 'jo', 'staf operasi': 'jo', 'penyusutan aset operasi': 'ja', 'listrik fasilitas': 'ja',
              'air dan utilitas': 'ph', 'pemeliharaan peralatan': 'ja', 'pemeliharaan bangunan': 'luas',
              'kebersihan dan keamanan': 'luas', 'keselamatan dan mutu': 'ph', 'asuransi operasi': 'ja'}
OKUP_NORMAL = F('0.80')

# lapis umum
INFL = [F('0.004'), F('0.003'), F('0.005')]
NAIK_UPAH = [0, F('0.04'), 0]            # kenaikan upah berlaku Februari
HC = {'LANGSUNG': 8, 'TIDAK_LANGSUNG': 4, 'STAF_PABRIK': 3, 'JUAL': 3, 'UMUM': 4}
GP = {'LANGSUNG': 4000000, 'TIDAK_LANGSUNG': 3800000, 'STAF_PABRIK': 7000000, 'JUAL': 5000000, 'UMUM': 8000000}
TJ = {'LANGSUNG': 500000, 'TIDAK_LANGSUNG': 300000, 'STAF_PABRIK': 1000000, 'JUAL': 1000000, 'UMUM': 2000000}
LEMBUR = {'LANGSUNG': F('0.10'), 'TIDAK_LANGSUNG': F('0.05')}
FTHR = {k: 1 for k in K}; BULAN_THR = 3
FBON = {'LANGSUNG': 1, 'TIDAK_LANGSUNG': 1, 'STAF_PABRIK': 1, 'JUAL': 1, 'UMUM': 2}; BULAN_BONUS = 12
TKES, BKES = F('0.04'), 12000000
TJHT, TJKK, TJKM = F('0.037'), F('0.0054'), F('0.003')
TJP, BJP = F('0.02'), 10000000
HBG, HBB, HAKR = 4, 12, 6
IMBAL = 4000000
PESANGON = {'2027-02': 6000000}
UKUR_ULANG = {'2027-03': 5000000}
PROVISI_BEBAN = {'2027-01': 6000000}
PROVISI_PAKAI = {'2027-03': 2500000}

GA = {'L1.10.SEWA_KANTOR_DASAR': 6000000, 'L1.10.UTIL_KANTOR_DASAR': 1500000, 'L1.10.PROFESIONAL_DASAR': 10000000,
      'L1.10.ATK_DASAR': 1000000, 'L1.10.TI_DASAR': 3000000}
GA_AKUN = {'L1.10.SEWA_KANTOR_DASAR': 'GA_SEWA_KANTOR', 'L1.10.UTIL_KANTOR_DASAR': 'GA_UTIL_KANTOR',
           'L1.10.PROFESIONAL_DASAR': 'GA_PROFESIONAL', 'L1.10.ATK_DASAR': 'GA_ATK', 'L1.10.TI_DASAR': 'GA_TI'}
BIAYA_BERSAMA, PORSI_ENTITAS = 16000000, F('0.25')
KIRIM = {KT: 150, SP: 250}
KOMISI = {SP: F('0.02')}
PROMOSI = 6000000
LISTING = {(KT, '2027-01'): 3000000, (KT, '2027-03'): 3000000}
CKPN_PCT = {KT: F('0.01'), SP: F('0.03'), DC: F('0.005')}
DSO = {KT: 30, SP: 14, DC: 20}
DPO_B, DPO_L = 25, 20

AS = {  # tujuan, umur, nilai sisa, tgl, harga awal, akum awal
    'bangunan gudang berpendingin': ('PABRIK', 240, 0, '2022-01', 3600000000, 900000000),
    'mesin pendingin': ('PABRIK', 120, 120000000, '2023-01', 1200000000, 432000000),
    'rak dan pendingin baru': ('PABRIK', 60, 30000000, None, 0, 0),
    'kendaraan operasional': ('JUAL', 96, 48000000, '2023-01', 240000000, 96000000),
    'peralatan kantor': ('UMUM', 36, 0, '2025-07', 36000000, 18000000)}
CAPEX = {('rak dan pendingin baru', '2027-01'): 200000000, ('rak dan pendingin baru', '2027-02'): 100000000}
SIAP = {'rak dan pendingin baru': '2027-02'}
LEPAS = {'kendaraan operasional': '2027-03'}
HASIL = {('kendaraan operasional', '2027-03'): 150000000}

SEWA_MULAI, SEWA_MASA, SEWA_BAYAR, SEWA_DISK = '2027-02', 24, 12000000, F('0.12')
PREPAID_BAYAR = {'2027-01': 24000000}; MASA_MANFAAT = 12

BUNGA = {'kredit investasi': F('0.11'), 'rekening koran': F('0.14')}
ANGSURAN = 25000000
PLAFON = 500000000
KAS_MIN = 200000000

TPPN, PKENA, PMASUK = F('0.11'), {KT: F(1), SP: F('0.9'), DC: F(1)}, F('0.9')
TPPH, KOREKSI, PPH25 = F('0.22'), 2000000, 8000000
PPH29 = {'2027-03': 15000000}
DTA = [8000000, 9500000, 9000000]        # saldo aset pajak tangguhan neto akhir bulan
LAIN_LAIN = {'2027-02': 1000000}
PDPT_BUNGA = 300000
DIVIDEN = {'2027-03': 300000000}

# saldo awal 31 Des 2026
O = dict(
    kas=350000000,
    piutang={KT: 430000000, SP: 120000000, DC: 85000000},
    ckpn={KT: 4300000, SP: 3600000, DC: 425000},
    stok={PB: 400, RF: 150}, hrg={PB: 39000, RF: 148000},
    aset_kontrak={KT: 28000000, SP: 0, DC: 14000000},
    muka={KT: 0, SP: 0, DC: 12000000},
    deposit={KT: 50000000, SP: 20000000, DC: 30000000},
    pinjaman={'kredit investasi': 1500000000, 'rekening koran': 100000000},
    prepaid=9000000, akrual=50000000, utang_bahan=45000000, utang_lain=240000000,
    gaji={'LANGSUNG': 21000000, 'TIDAK_LANGSUNG': 2600000, 'STAF_PABRIK': 3900000, 'JUAL': 2900000, 'UMUM': 6400000},
    bpjs={'LANGSUNG': 1200000, 'TIDAK_LANGSUNG': 600000, 'STAF_PABRIK': 800000, 'JUAL': 700000, 'UMUM': 1300000},
    imbalan=150000000, ppn=25000000, pph=15000000, provisi=10000000, dta=8000000, modal=2000000000, akum_oci=0)
O['thr'] = {k: F(HC[k] * (GP[k] + TJ[k]) * FTHR[k] * 9, 12) for k in K}   # akrual Apr-Des 2026
O['bonus'] = {k: 0 for k in K}                                            # bonus dibayar Desember
O['bahan'] = {m: O['stok'][m] * O['hrg'][m] for m in M}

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
def mi(ym):
    y, m = ym.split('-'); return int(y) * 12 + int(m) - 1

# ------------------------------------------------------------------ indeks (K-07)
IINF, IUPAH = {}, {}
a, b = F(1), F(1)
for i, t in enumerate(T):
    a *= (1 + INFL[i]); b *= (1 + NAIK_UPAH[i]); IINF[t] = a; IUPAH[t] = b

# ------------------------------------------------------------------ kapasitas, terjual, ditagih, layanan (K-20..K-23a)
INT = {HM: {tp: F(1, LAMA[tp]) for tp in TP}, HK: {tp: F(1, LAMA[tp]) for tp in TP},
       BL: {tp: F(1, LAMA[tp]) * PORSI_BLAST.get(tp, 0) * KG_PALET[tp] for tp in TP},
       JT: {tp: JASA_POSISI.get(tp, F(0)) for tp in TP}}
KG_JAM = F(KG_BATCH, JAM_BATCH)
JO_UNIT = {tp: JAM_ORANG_PALET[tp] * 2 / LAMA[tp] for tp in TP}          # jam orang per palet-hari
JA_BLAST = {tp: INT[BL][tp] / KG_JAM for tp in TP}                       # jam ruang blast per palet-hari
JA_UNIT = {tp: JAM_KOMPRESOR[tp] + JA_BLAST[tp] for tp in TP}            # jam alat per palet-hari
V = {}
for i, t in enumerate(T):
    D = DAYS[t]
    sedia = {tp: POSISI[tp] - POSISI_TUTUP.get(tp, [0, 0, 0])[i] for tp in TP}
    hjual = {tp: D - HARI_TUTUP.get(tp, [0, 0, 0])[i] for tp in TP}
    kap = {tp: F(sedia[tp] * hjual[tp] * PUTARAN) for tp in TP}
    luas = {tp: sedia[tp] * LUAS[tp] for tp in TP}
    minta = {(tp, c): F(MINTA.get((tp, c), [0, 0, 0])[i]) for tp in TP for c in C}
    minta_t = {tp: sum(minta[(tp, c)] for c in C) for tp in TP}
    jual = {}
    for tp in TP:
        for c in C:
            jual[(tp, c)] = minta[(tp, c)] if minta_t[tp] <= kap[tp] else minta[(tp, c)] * kap[tp] / minta_t[tp]
    tolak = {k_: minta[k_] - jual[k_] for k_ in jual}
    jual_t = {tp: sum(jual[(tp, c)] for c in C) for tp in TP}
    jual_c = {c: sum(jual[(tp, c)] for tp in TP) for c in C}
    okup_t = {tp: jual_t[tp] / kap[tp] for tp in TP}
    okup = sum(jual_t.values()) / sum(kap.values())
    mint = {(tp, c): F(MIN_CHARGE.get((tp, c), 0)) + POSISI_TETAP.get((tp, c), 0) * hjual[tp] for tp in TP for c in C}
    tagih = {k_: max(jual[k_], mint[k_]) for k_ in jual}
    tagih_t = {tp: sum(tagih[(tp, c)] for c in C) for tp in TP}
    vol = {q: {c: sum(jual[(tp, c)] * INT[q][tp] for tp in TP) for c in C} for q in Q}
    vol_q = {q: sum(vol[q].values()) for q in Q}
    jo = {tp: jual_t[tp] * JO_UNIT[tp] for tp in TP}
    ja = {tp: jual_t[tp] * JA_UNIT[tp] for tp in TP}
    fs = min(F(1), okup / OKUP_NORMAL)
    V[t] = dict(sedia=sedia, hjual=hjual, kap=kap, luas=luas, minta=minta, minta_t=minta_t, jual=jual, tolak=tolak,
                jual_t=jual_t, jual_c=jual_c, okup_t=okup_t, okup=okup, mint=mint, tagih=tagih, tagih_t=tagih_t,
                vol=vol, vol_q=vol_q, jo=jo, ja=ja, jo_tot=sum(jo.values()), ja_tot=sum(ja.values()),
                ph_tot=sum(jual_t.values()), fs=fs, hk=D - LIBUR[t])
    V[t]['hc_butuh'] = V[t]['jo_tot'] / (JAM_ORANG_HARI * V[t]['hk'])

# ------------------------------------------------------------------ bahan (K-24, K-26, K-27)
USE_T = {t: {tp: V[t]['jual_t'][tp] * REFRIGERAN[tp] for tp in TP} for t in T}       # refrigeran per tipe
USE_Q = {t: V[t]['vol_q'][HM] * PEMBUNGKUS for t in T}                               # pembungkus pada handling masuk
def pakai(t, m): return USE_Q[t] if m == PB else sum(USE_T[t].values())
BH = {t: {} for t in T}
for m in M:
    sq, sv = F(O['stok'][m]), F(O['bahan'][m])
    for i, t in enumerate(T):
        use = pakai(t, m); use_n = pakai(nxt_t(i), m)
        target = use_n * DIOB[m] / DAYS[t]
        beli = max(F(0), use + target - sq)
        h = F(HARGA_LOKAL[m][i])
        beli_rp = beli * h
        avg = (sv + beli_rp) / (sq + beli)
        use_rp = use * avg
        BH[t][m] = dict(sq=sq, sv=sv, use=use, use_n=use_n, target=target, beli=beli, h=h, beli_rp=beli_rp,
                        avg=avg, use_rp=use_rp, eq=sq + beli - use, ev=sv + beli_rp - use_rp)
        sq, sv = sq + beli - use, sv + beli_rp - use_rp

# ------------------------------------------------------------------ aset tetap, sewa, biaya dibayar di muka (K-60..K-65)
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
PV = SEWA_BAYAR * (1 - (1 + r) ** (-SEWA_MASA)) / r * (1 + r)     # anuitas di muka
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
    for tb_, v in PREPAID_BAYAR.items():
        if mi(t) >= mi(tb_) and mi(t) < mi(tb_) + MASA_MANFAAT:
            amort += F(v, MASA_MANFAAT)
    bayar = F(PREPAID_BAYAR.get(t, 0))
    PP[t] = dict(awal=pre, bayar=bayar, amort=amort, akhir=pre + bayar - amort)
    pre = PP[t]['akhir']

# ------------------------------------------------------------------ SDM (K-50..K-58)
SD = {t: {} for t in T}
thr_b = {k: F(O['thr'][k]) for k in K}; bon_b = {k: F(O['bonus'][k]) for k in K}
for i, t in enumerate(T):
    nmon = int(t[-2:]); v = V[t]
    for k in K:
        dasar = (GP[k] + TJ[k]) * IUPAH[t]
        gaji = HC[k] * dasar * (1 + LEMBUR.get(k, 0))
        harian = borong = borong_q = F(0)
        if k == 'LANGSUNG':   # K-52
            harian = sum(v['jo'][tp] for tp in TP if BASIS[tp] == 'JAM') * TARIF_JAM * IUPAH[t]
            borong = sum(v['jual_t'][tp] * TARIF_BORONG.get(tp, 0) for tp in TP if BASIS[tp] == 'BORONG') * IUPAH[t]
            borong_q = sum(v['vol_q'][q] * TARIF_BORONG_Q.get(q, 0) for q in Q) * IUPAH[t]
        upah_hb = harian + borong + borong_q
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
        SD[t][k] = dict(dasar=dasar, gaji=gaji, harian=harian, borong=borong, borong_q=borong_q, upah_hb=upah_hb, thr=thr,
                        bon=bon, kes=kes, jht=jht, jkk=jkk, jkm=jkm, jp=jp, bpjs=bpjs, tot=tot, ug=ug, ub=ub, thr_aw=thr_aw,
                        thr_bayar=thr_bayar, thr_ak=thr_b[k], bon_aw=bon_aw, bon_ak=bon_b[k], bon_bayar=bon_bayar)

# ------------------------------------------------------------------ biaya operasi (K-27..K-37)
CO = {}
for t in T:
    I = IINF[t]; v = V[t]
    en_t = {tp: v['jual_t'][tp] * KWH_POSISI[tp] * TARIF_LISTRIK * I for tp in TP}          # K-28
    en_q = {q: (v['vol_q'][q] * KWH_KG_BLAST * TARIF_LISTRIK * I if q == BL else F(0)) for q in Q}
    bahan_t = {tp: USE_T[t][tp] * BH[t][RF]['avg'] for tp in TP}                            # K-27
    bahan_q = {q: (USE_Q[t] * BH[t][PB]['avg'] if q == HM else F(0)) for q in Q}
    peny_pabrik = sum(FA[t][a_]['peny'] for a_ in A if AS[a_][0] == 'PABRIK') + LS[t]['peny']
    pool = {'SDM tidak langsung': SD[t]['TIDAK_LANGSUNG']['tot'], 'staf operasi': SD[t]['STAF_PABRIK']['tot'],
            'penyusutan aset operasi': peny_pabrik}
    for g_, val in POOL_DASAR.items(): pool[g_] = val * I                                    # K-29 bagian dasar
    gerak = {'listrik fasilitas': POOL_TARIF.get('listrik fasilitas', 0) * v['ja_tot'] * I,  # K-29a
             'air dan utilitas': POOL_TARIF.get('air dan utilitas', 0) * v['ph_tot'] * I,
             'pemeliharaan peralatan': POOL_TARIF.get('pemeliharaan peralatan', 0) * v['ja_tot'] * I}
    ovh_gerak = {tp: gerak['listrik fasilitas'] * v['ja'][tp] / v['ja_tot'] + gerak['air dan utilitas'] * v['jual_t'][tp] / v['ph_tot']
                 + gerak['pemeliharaan peralatan'] * v['ja'][tp] / v['ja_tot'] for tp in TP}
    bs = {'jo': v['jo'], 'ja': v['ja'], 'ph': v['jual_t'], 'luas': v['luas']}
    var = {g_: pool[g_] * POOL_VAR.get(g_, 0) for g_ in G}                                  # K-30
    tet = {g_: pool[g_] - var[g_] for g_ in G}
    serap = {g_: tet[g_] * v['fs'] for g_ in G}                                             # K-31
    idle = sum(tet[g_] - serap[g_] for g_ in G)
    alok = {tp: {g_: (var[g_] + serap[g_]) * bs[POOL_BASIS[g_]][tp] / sum(bs[POOL_BASIS[g_]].values()) for g_ in G} for tp in TP}
    Lg = SD[t]['LANGSUNG']
    upah = {tp: Lg['tot'] * v['jo'][tp] / v['jo_tot'] for tp in TP}                         # K-33
    ovh_alok = {tp: sum(alok[tp].values()) for tp in TP}
    ovh = {tp: ovh_alok[tp] + ovh_gerak[tp] for tp in TP}
    hpp_t = {tp: bahan_t[tp] + upah[tp] + en_t[tp] + ovh[tp] for tp in TP}                  # K-34
    hpp_q = {q: bahan_q[q] + en_q[q] for q in Q}
    hpp = sum(hpp_t.values()) + sum(hpp_q.values()) + idle                                  # K-37
    CO[t] = dict(en_t=en_t, en_q=en_q, bahan_t=bahan_t, bahan_q=bahan_q, peny_pabrik=peny_pabrik, pool=pool, gerak=gerak,
                 gerak_tot=sum(gerak.values()), ovh_gerak=ovh_gerak, var=var, tet=tet, serap=serap, idle=idle, alok=alok,
                 upah=upah, ovh_alok=ovh_alok, ovh=ovh, hpp_t=hpp_t, hpp_q=hpp_q, hpp=hpp,
                 energi=sum(en_t.values()) + sum(en_q.values()))

# ------------------------------------------------------------------ pendapatan, beban, pajak, kas
R = {}
st = dict(kas=F(O['kas']), piut={c: F(O['piutang'][c]) for c in C}, ckpn={c: F(O['ckpn'][c]) for c in C},
          akr=F(O['akrual']), ub=F(O['utang_bahan']), ul=F(O['utang_lain']), imb=F(O['imbalan']), ppn=F(O['ppn']),
          pph=F(O['pph']), ki=F(O['pinjaman']['kredit investasi']), rk=F(O['pinjaman']['rekening koran']),
          modal=F(O['modal']), ug={k: F(O['gaji'][k]) for k in K}, ubp={k: F(O['bpjs'][k]) for k in K},
          muka={c: F(O['muka'][c]) for c in C}, dep={c: F(O['deposit'][c]) for c in C},
          ak={c: F(O['aset_kontrak'][c]) for c in C}, prov=F(O['provisi']), dta=F(O['dta']), oci=F(O['akum_oci']),
          lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0))

def bs_open():
    piut = sum(O['piutang'].values()); ck = sum(O['ckpn'].values())
    pers = sum(O['bahan'].values())
    mka = piut - ck + pers + sum(O['aset_kontrak'].values()) + O['prepaid'] + max(0, -O['ppn']) + max(0, -O['pph'])
    mkl = (O['utang_bahan'] + O['utang_lain'] + O['akrual'] + sum(O['thr'].values()) + sum(O['gaji'].values()) +
           sum(O['bpjs'].values()) + sum(O['bonus'].values()) + O['imbalan'] + max(0, O['pph']) + max(0, O['ppn']) +
           O['provisi'] + sum(O['muka'].values()) + sum(O['deposit'].values()))
    fa = sum(AS[a_][4] - AS[a_][5] for a_ in A)
    aset = O['kas'] + mka + fa + max(0, O['dta'])
    liab = mkl + sum(O['pinjaman'].values()) + max(0, -O['dta'])
    return dict(mka=F(mka), mkl=F(mkl), aset=F(aset), liab=F(liab), pers=F(pers), fa=F(fa))
OPEN = bs_open()
O['saldo_laba'] = OPEN['aset'] - OPEN['liab'] - O['modal'] - O['akum_oci']
st['sl'] = O['saldo_laba']
prev = dict(mka=OPEN['mka'], mkl=OPEN['mkl'])

for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]; v = V[t]; co = CO[t]
    # pendapatan penyimpanan (K-10..K-14)
    rev = {}
    for tp in TP:
        for c in C:
            tef = F(TARIF.get((tp, c), 0)) + F(SEWA_AREA.get((tp, c), 0), D)
            kot = v['tagih'][(tp, c)] * tef
            pot = kot * DISKON.get((tp, c), 0)
            kp = KLAIM_SUHU.get((tp, c), F(0)) + KLAIM_HILANG.get((tp, c), F(0))
            kl = (kot - pot) * kp
            rev[(tp, c)] = dict(tef=tef, kot=kot, pot=pot, kp=kp, kl=kl, neto=kot - pot - kl)
    # layanan (K-15)
    lay = {q: {c: v['vol'][q][c] * TARIF_Q[q][c] for c in C} for q in Q}
    simpan_c = {c: sum(rev[(tp, c)]['neto'] for tp in TP) for c in C}
    lay_c = {c: sum(lay[q][c] for q in Q) for c in C}
    neto_c = {c: simpan_c[c] + lay_c[c] for c in C}                       # K-16
    pend = sum(neto_c.values())
    # pembayaran di muka (K-18)
    terima = {c: F(TERIMA_MUKA.get((c, t), 0)) for c in C}
    diakui = {c: sum(F(val, MASA_MUKA[cc]) for (cc, tj), val in TERIMA_MUKA.items()
                     if cc == c and mi(tj) <= mi(t) < mi(tj) + MASA_MUKA[cc]) for c in C}
    muka = {c: st['muka'][c] + terima[c] - diakui[c] for c in C}
    # uang jaminan (K-19)
    dpt = {c: F(DEP_TERIMA.get((c, t), 0)) for c in C}; dpk = {c: F(DEP_KEMBALI.get((c, t), 0)) for c in C}
    dpp = {c: F(DEP_POTONG.get((c, t), 0)) for c in C}
    dep = {c: st['dep'][c] + dpt[c] - dpk[c] - dpp[c] for c in C}
    # aset kontrak (K-19a)
    ak = {c: simpan_c[c] * HARI_BELUM_TAGIH.get(c, 0) / D for c in C}
    # beban pokok (K-37)
    hpp = co['hpp']
    # beban penjualan (K-40..K-44, K-90, K-13)
    kirim_c = {c: v['jual_c'][c] * KIRIM.get(c, 0) for c in C}; kirim = sum(kirim_c.values())
    komisi = sum(neto_c[c] * KOMISI.get(c, 0) for c in C)
    promosi = PROMOSI * I
    listing = sum(F(LISTING.get((c, t), 0)) for c in C)
    jual_khusus = sum(F(BEBAN_JUAL_LAIN.get(c, [0, 0, 0])[i]) for c in C)
    tagihan = {c: neto_c[c] - diakui[c] for c in C}
    piut = {c: tagihan[c] * (1 + PKENA[c] * TPPN) * DSO[c] / D for c in C}
    ckpn = {c: piut[c] * CKPN_PCT[c] for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = sum(FA[t][a_]['peny'] for a_ in A if AS[a_][0] == 'JUAL')
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + jual_khusus
    # beban umum (K-45)
    ga = {k_: val * I for k_, val in GA.items()}
    ga_tot = sum(ga.values())
    peny_umum = sum(FA[t][a_]['peny'] for a_ in A if AS[a_][0] == 'UMUM')
    bersama = BIAYA_BERSAMA * PORSI_ENTITAS
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + IMBAL + PP[t]['amort'] + bersama
    # lain-lain (K-100), keuangan
    laba_lepas = sum(FA[t][a_]['laba'] for a_ in A)
    prov_beban = F(PROVISI_BEBAN.get(t, 0)); prov_pakai = F(PROVISI_PAKAI.get(t, 0))
    dep_potong = sum(dpp.values())
    lain = laba_lepas + LAIN_LAIN.get(t, 0) + dep_potong - prov_beban
    ebit = pend - hpp - bj - bu + lain
    peny_tot = sum(FA[t][a_]['peny'] for a_ in A) + LS[t]['peny']
    bunga_ki = st['ki'] * BUNGA['kredit investasi'] / 12
    bunga_rk = st['rk'] * BUNGA['rekening koran'] / 12
    keu = bunga_ki + bunga_rk + LS[t]['bunga'] - PDPT_BUNGA
    lsp = ebit - keu
    # PPh (K-83..K-87)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += KOREKSI
    pkp = st['lsp_ytd'] + st['kor_ytd']
    pph_ytd = max(F(0), pkp) * TPPH
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    dta = F(DTA[i]); b_tangguh = st['dta'] - dta
    lb = lsp - pph - b_tangguh
    ukur = F(UKUR_ULANG.get(t, 0)); oci = -ukur
    lk = lb + oci
    # PPN (K-80..K-82)
    dasar_k = {c: (neto_c[c] - diakui[c] + terima[c]) * PKENA[c] for c in C}
    ppn_k = sum(dasar_k.values()) * TPPN
    beli_b = sum(BH[t][m]['beli_rp'] for m in M)
    pool_tunai = sum(co['pool'][g_] for g_ in POOL_DASAR) + co['gerak_tot']
    energi = co['energi']
    dasar_lain = ga_tot + pool_tunai + energi + kirim + promosi + listing + jual_khusus
    capex = sum(FA[t][a_]['capex'] for a_ in A)
    ppn_m = (beli_b + dasar_lain + capex) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph29 = F(PPH29.get(t, 0))
    pph_akhir = st['pph'] + pph - PPH25 - pph29
    # modal kerja (K-90..K-96)
    ub = beli_b * (1 + TPPN * PMASUK) * DPO_B / D
    ul = dasar_lain * (1 + TPPN * PMASUK) * DPO_L / D
    akr = (ga_tot + pool_tunai + energi) * HAKR / D
    imb = st['imb'] + IMBAL - PESANGON.get(t, 0) + ukur
    prov = st['prov'] + prov_beban - prov_pakai
    pers_b = sum(BH[t][m]['ev'] for m in M)
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    mka = (sum(piut.values()) - sum(ckpn.values()) + pers_b + sum(ak.values()) + PP[t]['akhir']
           + max(F(0), -ppn_akhir) + max(F(0), -pph_akhir))
    mkl = (ub + ul + akr + thr + ug + ubp + bon + imb + max(F(0), pph_akhir) + max(F(0), ppn_akhir) + prov
           + sum(muka.values()) + sum(dep.values()))
    # arus kas (K-103)
    op = lb + peny_tot + b_tangguh - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl']) - ukur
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
    # kas metode langsung (pemeriksaan silang)
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['upah_hb'] - (SD[t][k]['ug'] - st['ug'][k]) +
                  SD[t][k]['bpjs'] - (SD[t][k]['ub'] - st['ubp'][k]) + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    masuk = (sum((tagihan[c] + terima[c]) * (1 + PKENA[c] * TPPN) for c in C) - (sum(piut.values()) - sum(st['piut'].values()))
             - (sum(ak.values()) - sum(st['ak'].values())) + sum(dpt.values()) - sum(dpk.values())
             + hasil + PDPT_BUNGA + LAIN_LAIN.get(t, 0) + max(F(0), rv))
    keluar = (beli_b * (1 + TPPN * PMASUK) - (ub - st['ub']) + dasar_lain * (1 + TPPN * PMASUK) - (ul - st['ul']) - (akr - st['akr'])
              + komisi + bersama + sdm_kas + PESANGON.get(t, 0) + prov_pakai + PP[t]['bayar'] + capex * (1 + TPPN * PMASUK)
              + LS[t]['bayar'] + bunga_ki + bunga_rk + ANGSURAN + setor + PPH25 + pph29 + DIVIDEN.get(t, 0) + max(F(0), -rv))
    kas_langsung = st['kas'] + masuk - keluar
    # neraca (K-102)
    fa_h = sum(FA[t][a_]['h'] for a_ in A); fa_ak = sum(FA[t][a_]['ak'] for a_ in A); adp = sum(FA[t][a_]['adp'] for a_ in A)
    ki = st['ki'] - ANGSURAN; rk = st['rk'] + rv
    sl = st['sl'] + lb - DIVIDEN.get(t, 0)
    akum_oci = st['oci'] + oci
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + max(F(0), dta)
    liab = mkl + ki + rk + LS[t]['liab'] + max(F(0), -dta)
    ek = st['modal'] + sl + akum_oci
    R[t] = dict(rev=rev, lay=lay, simpan_c=simpan_c, lay_c=lay_c, neto_c=neto_c, pend=pend, terima=terima, diakui=diakui,
                muka=muka, muka0=dict(st['muka']), dpt=dpt, dpk=dpk, dpp=dpp, dep=dep, dep0=dict(st['dep']), ak=ak,
                ak0=dict(st['ak']), hpp=hpp, idle=co['idle'], kirim_c=kirim_c, kirim=kirim, komisi=komisi, promosi=promosi,
                listing=listing, jual_khusus=jual_khusus, tagihan=tagihan, piut=piut, ckpn=ckpn,
                ckpn0=sum(st['ckpn'].values()), piut0=sum(st['piut'].values()), bck=bck, peny_jual=peny_jual, bj=bj, ga=ga,
                ga_tot=ga_tot, peny_umum=peny_umum, bersama=bersama, bu=bu, laba_lepas=laba_lepas, prov_beban=prov_beban,
                prov_pakai=prov_pakai, dep_potong=dep_potong, lain=lain, ebit=ebit, peny_tot=peny_tot, ebitda=ebit + peny_tot,
                bunga_ki=bunga_ki, bunga_rk=bunga_rk, keu=keu, lsp=lsp, pkp=pkp, pph_ytd=pph_ytd, pph=pph, dta=dta,
                dta0=st['dta'], b_tangguh=b_tangguh, lb=lb, ukur=ukur, oci=oci, lk=lk, akum_oci=akum_oci, dasar_k=dasar_k,
                ppn_k=ppn_k, beli_b=beli_b, pool_tunai=pool_tunai, energi=energi, dasar_lain=dasar_lain, capex=capex,
                ppn_m=ppn_m, setor=setor, ppn_awal=st['ppn'], ppn_akhir=ppn_akhir, pph_awal=st['pph'], pph29=pph29,
                pph_akhir=pph_akhir, ub=ub, ul=ul, akr=akr, imb=imb, imb0=st['imb'], prov=prov, prov0=st['prov'],
                pers_b=pers_b, thr=thr, bon=bon, ug=ug, ubp=ubp, mka=mka, mkl=mkl, mka0=prev['mka'], mkl0=prev['mkl'],
                op=op, hasil=hasil, inv=inv, fin0=fin0, kas_pre=kas_pre, rv=rv, fin=fin, kas0=st['kas'], kas=kas,
                kas_langsung=kas_langsung, masuk=masuk, keluar=keluar, fa_h=fa_h, fa_ak=fa_ak, adp=adp, ki=ki, rk=rk, sl=sl,
                sl0=st['sl'], aset=aset, liab=liab, ek=ek, rou=LS[t]['rou'], liab_sewa=LS[t]['liab'],
                prepaid=PP[t]['akhir'], ki0=st['ki'], rk0=st['rk'], sdm_kas=sdm_kas)
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, ki=ki, rk=rk, sl=sl,
              ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K}, muka=muka, dep=dep, ak=ak, prov=prov,
              dta=dta, oci=akum_oci)
    prev = dict(mka=mka, mkl=mkl)

# ------------------------------------------------------------------ pemeriksaan sendiri
def periksa():
    out = []
    for i, t in enumerate(T):
        x = R[t]; v = V[t]; co = CO[t]
        out.append((t, 'aset - liab - ekuitas', x['aset'] - x['liab'] - x['ek']))
        out.append((t, 'kas tidak langsung - kas langsung', x['kas'] - x['kas_langsung']))
        out.append((t, 'kas awal + arus kas bersih - kas akhir', x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']))
        for m in M:
            h = BH[t][m]
            out.append((t, f'mutasi bahan {m}', h['sv'] + h['beli_rp'] - h['use_rp'] - h['ev']))
            assert h['eq'] >= 0 and h['sq'] + h['beli'] > 0
        out.append((t, 'biaya bahan tipe+layanan - pemakaian Rp',
                    sum(co['bahan_t'].values()) + sum(co['bahan_q'].values()) - sum(BH[t][m]['use_rp'] for m in M)))
        for c in C:
            out.append((t, f'mutasi diterima di muka {c}', x['muka0'][c] + x['terima'][c] - x['diakui'][c] - x['muka'][c]))
            out.append((t, f'mutasi uang jaminan {c}', x['dep0'][c] + x['dpt'][c] - x['dpk'][c] - x['dpp'][c] - x['dep'][c]))
            out.append((t, f'aset kontrak {c}', x['simpan_c'][c] * HARI_BELUM_TAGIH.get(c, 0) / DAYS[t] - x['ak'][c]))
            assert x['diakui'][c] <= x['neto_c'][c] and x['muka'][c] >= 0 and x['dep'][c] >= 0
        out.append((t, 'pool dasar - (alokasi + menganggur)',
                    sum(co['pool'].values()) - sum(co['ovh_alok'].values()) - co['idle']))
        out.append((t, 'gerak - beban langsung gerak', co['gerak_tot'] - sum(co['ovh_gerak'].values())))
        out.append((t, 'SDM langsung - upah tipe', SD[t]['LANGSUNG']['tot'] - sum(co['upah'].values())))
        out.append((t, 'terjual + ditolak - permintaan', sum(v['jual'].values()) + sum(v['tolak'].values()) - sum(v['minta'].values())))
        for tp in TP:
            assert v['kap'][tp] > 0 and v['minta_t'][tp] > 0 and v['jual_t'][tp] <= v['kap'][tp] and v['tagih_t'][tp] <= v['kap'][tp], (t, tp)
    # saldo diterima di muka kumulatif: pembuka + semua penerimaan - semua yang diperhitungkan
    for c in C:
        out.append(('Q1', f'diterima di muka kumulatif {c}',
                    O['muka'][c] + sum(R[t]['terima'][c] - R[t]['diakui'][c] for t in T) - R[T[-1]]['muka'][c]))
    return out

if __name__ == '__main__':
    for t in T:
        x = R[t]; v = V[t]; co = CO[t]
        print('==', t)
        print(' kap', {tp: float(v['kap'][tp]) for tp in TP}, 'minta', {tp: float(v['minta_t'][tp]) for tp in TP})
        print(' jual', {tp: float(v['jual_t'][tp]) for tp in TP}, 'tagih', {tp: float(v['tagih_t'][tp]) for tp in TP},
              'okup', round(float(v['okup']), 4), 'fs', round(float(v['fs']), 4))
        print(' vol_q', {q: round(float(v['vol_q'][q]), 1) for q in Q}, 'jo', round(float(v['jo_tot']), 1), 'ja', round(float(v['ja_tot']), 1),
              'hc butuh', round(float(v['hc_butuh']), 1))
        print(' simpan', {c: rnd(x['simpan_c'][c]) for c in C}, 'layanan', {c: rnd(x['lay_c'][c]) for c in C})
        print(' hpp_t', {tp: rnd(co['hpp_t'][tp]) for tp in TP}, 'hpp_q', {q: rnd(co['hpp_q'][q]) for q in Q}, 'idle', rnd(co['idle']))
        print(' SDM', {k: rnd(SD[t][k]['tot']) for k in K}, 'harian+borong', rnd(SD[t]['LANGSUNG']['upah_hb']))
        for m in M:
            h = BH[t][m]
            print('  ', m, 'pakai', round(float(h['use']), 2), 'beli', round(float(h['beli']), 2), 'avg', round(float(h['avg']), 2), 'akhir', round(float(h['eq']), 2))
        print(' pend', rnd(x['pend']), 'hpp', rnd(x['hpp']), 'bj', rnd(x['bj']), 'bu', rnd(x['bu']), 'lain', rnd(x['lain']),
              'ebit', rnd(x['ebit']), 'keu', rnd(x['keu']), 'lb', rnd(x['lb']))
        print(' kas', rnd(x['kas']), 'op', rnd(x['op']), 'inv', rnd(x['inv']), 'fin', rnd(x['fin']), 'rv', rnd(x['rv']), 'rk', rnd(x['rk']),
              'ppn', rnd(x['ppn_akhir']), 'pph', rnd(x['pph_akhir']), 'piut', rnd(sum(x['piut'].values())), 'ub', rnd(x['ub']),
              'ul', rnd(x['ul']), 'akr', rnd(x['akr']), 'ug', rnd(x['ug']), 'ubp', rnd(x['ubp']))
        print(' aset', rnd(x['aset']), 'liab', rnd(x['liab']), 'ek', rnd(x['ek']))
    print('saldo laba awal', O['saldo_laba'], 'aset awal', OPEN['aset'], 'mkl awal', OPEN['mkl'])
    bad = [(t, n, float(val)) for t, n, val in periksa() if val != 0]
    print('periksa:', len(periksa()), 'butir; selisih tidak nol =', bad)
