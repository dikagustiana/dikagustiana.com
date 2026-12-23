# Hitung tangan KUNCI PRD-07 (penyusun skenario), langsung dari KEBIJAKAN.md PRD-07. DATA REKAAN.
# Tidak membaca registry/mesin. Presisi penuh (Fraction); pembulatan hanya saat menulis kunci.
# Lapis umum (SDM, aset, sewa, pendanaan, pajak, modal kerja, laporan) disesuaikan dari skenario_ops31/hitung.py
# setelah membaca ulang K-40..K-104 PRD-07; bagian B-E (kohort ternak, bahan, pool, aset biologis, persediaan hasil,
# penjualan) ditulis baru dari KEBIJAKAN PRD-07.
import csv
from fractions import Fraction as F

OUT = '/home/claude/backtest/PRD-07'
MAS = OUT + '/masukan'

T = ['2027-01', '2027-02', '2027-03']
DAYS = {'2027-01': 31, '2027-02': 28, '2027-03': 31}
LIBUR = {'2027-01': 5, '2027-02': 4, '2027-03': 5}
PS, IP, KD = 'kelompok penggemukan sapi', 'kelompok induk perah', 'kelompok kambing dan domba'
H = [PS, IP, KD]
SP, SI, SK = 'pen penggemukan', 'kandang induk perah', 'kandang kambing dan domba'
S = [SP, SI, SK]
PH, PK, PB, PT_ = 'ternak hidup jual', 'karkas dan daging', 'susu segar mutu baik', 'susu segar mutu standar'
P = [PH, PK, PB, PT_]
CP, CR, CS, CH = 'pedagang ternak dan jagal', 'rumah potong dan pengolah daging', 'pengolah susu dan koperasi', 'ritel dan horeka'
C = [CP, CR, CS, CH]
M = ['hijauan', 'konsentrat', 'silase', 'mineral dan premiks', 'obat dan vitamin', 'vaksin', 'alas kandang']
G = ['SDM tidak langsung', 'staf farm', 'penyusutan kandang', 'listrik dan air kandang', 'pemeliharaan kandang',
     'sanitasi dan biosekuriti', 'rumah tangga farm', 'laboratorium kesehatan', 'asuransi ternak']
K = ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK', 'JUAL', 'UMUM']
A = ['kandang dan instalasi farm', 'mesin perah baru', 'kendaraan angkut lama', 'peralatan kantor']
FAS = ['kredit investasi', 'rekening koran']
DEPT = 'keuangan dan umum'
SEWA = 'lahan hijauan'

# ------------------------------------------------------------------ MASUKAN (REKAAN)
# C. populasi (K-18..K-23a)
PEN = {PS: [SP, SP, SP], IP: [SI, SI, SI], KD: [SK, SK, SP]}          # KD pindah ke pen penggemukan di Maret
MASUK = {PS: [0, 100, 0]}
MATI_TIBA = {PS: F('0.01')}
MORT = {PS: F('0.005'), IP: F('0.003'), KD: F('0.01')}
CULL = {PS: F('0.01'), IP: F('0.005'), KD: F('0.015')}
PORSI_JUAL = {PS: [F('0.20'), F('0.10'), F('0.25')], IP: [0, F('0.02'), 0], KD: [F('0.10'), F('0.15'), F('0.12')]}
PORSI_BULAN = {PS: [F('0.5'), F('0.4'), F('0.5')], IP: [F('0.5')] * 3, KD: [F('0.5')] * 3}
PORSI_LAKTASI = {IP: F('0.75'), KD: F('0.30')}
UMUR_MASUK = {PS: 430}
BOBOT_KIRIM = {PS: 400}
SUSUT_JALAN = {PS: F('0.04')}
ADG = {PS: F('1.2'), IP: F('0.05'), KD: F('0.08')}
LITER = {IP: 18, KD: F('1.2')}
BERAT_LITER = {IP: F('1.03'), KD: F('1.04')}
JML_PEN = {SP: 4, SI: 2, SK: 5}
KAP_PEN = {SP: 80, SI: 75, SK: 100}
HARI_KOSONG = {SP: 2, SI: 1, SK: 3}
ORANG_PEN = {SP: F('0.5'), SI: 2, SK: F('0.4')}
JAM_ORANG_HARI = {SP: 7, SI: 7, SK: 7}
HC_HARIAN = 3
JO = {PS: F('0.05'), IP: F('0.25'), KD: F('0.03')}
KAPN = [F('0.85'), F('0.65'), F('0.80')]
TARIF_JAM = 15000
TARIF_BORONG = {SP: 400, SK: 150}
LUAS = {PS: 2000, IP: 1500, KD: 1200}

# D. bahan (K-24..K-28)
BK = {PS: 9, IP: 16, KD: F('1.2')}
RANSUM = {(PS, 'hijauan'): F('0.30'), (PS, 'konsentrat'): F('0.50'), (PS, 'silase'): F('0.18'), (PS, 'mineral dan premiks'): F('0.02'),
          (IP, 'hijauan'): F('0.40'), (IP, 'konsentrat'): F('0.35'), (IP, 'silase'): F('0.23'), (IP, 'mineral dan premiks'): F('0.02'),
          (KD, 'hijauan'): F('0.60'), (KD, 'konsentrat'): F('0.30'), (KD, 'silase'): F('0.08'), (KD, 'mineral dan premiks'): F('0.02')}
SEGAR = {'hijauan': 5, 'konsentrat': F('1.15'), 'silase': 3, 'mineral dan premiks': 1}
OBAT = {(PS, 'obat dan vitamin'): F('0.02'), (IP, 'obat dan vitamin'): F('0.03'), (KD, 'obat dan vitamin'): F('0.01'),
        (IP, 'vaksin'): F('0.002'), (KD, 'vaksin'): F('0.001'),
        (PS, 'alas kandang'): F('0.5'), (IP, 'alas kandang'): 1, (KD, 'alas kandang'): F('0.1')}
DOSIS = {(PS, 'obat dan vitamin'): 2, (PS, 'vaksin'): 1}
SELISIH = {'hijauan': F('0.05'), 'konsentrat': F('0.02'), 'silase': F('0.04')}
TANDA_PAKAN = {'hijauan': 1, 'konsentrat': 1, 'silase': 1, 'mineral dan premiks': 1}
HARGA_BAHAN = {'hijauan': [600] * 3, 'konsentrat': [5000, 5100, 5100], 'silase': [1200] * 3, 'mineral dan premiks': [12000] * 3,
               'obat dan vitamin': [8000] * 3, 'vaksin': [25000] * 3, 'alas kandang': [1500] * 3}
DIO_BAHAN = {'hijauan': 3, 'konsentrat': 14, 'silase': 30, 'mineral dan premiks': 30, 'obat dan vitamin': 30, 'vaksin': 30,
             'alas kandang': 10}
HARGA_BAKALAN = {PS: 50000}

# E. pool, aset biologis, persediaan hasil
POOL_DASAR = {'listrik dan air kandang': 15000000, 'pemeliharaan kandang': 8000000, 'sanitasi dan biosekuriti': 6000000,
              'rumah tangga farm': 5000000, 'laboratorium kesehatan': 4000000, 'asuransi ternak': 7000000}
POOL_ID = {'listrik dan air kandang': 'L2.E4.POOL_LISTRIK_DASAR', 'pemeliharaan kandang': 'L2.E4.POOL_PEML_KDG_DASAR',
           'sanitasi dan biosekuriti': 'L2.E4.POOL_SANITASI_DASAR', 'rumah tangga farm': 'L2.E4.POOL_RT_FARM_DASAR',
           'laboratorium kesehatan': 'L2.E4.POOL_LAB_KESEHATAN_DASAR', 'asuransi ternak': 'L2.E4.POOL_ASURANSI_TERNAK_DASAR'}
TARIF_LISTRIK = [300, 300, 300]          # Rp per ekor-hari, harga Des 2026
TARIF_SANITASI = [100, 0, 100]           # kosong di Februari
POOL_VAR = {'SDM tidak langsung': F('0.2'), 'listrik dan air kandang': F('0.5'), 'sanitasi dan biosekuriti': F('0.4')}
POOL_BASIS = {'SDM tidak langsung': 'jam orang', 'staf farm': 'jam orang', 'penyusutan kandang': 'luas',
              'listrik dan air kandang': 'ekor-hari', 'pemeliharaan kandang': 'luas', 'sanitasi dan biosekuriti': 'ekor-hari',
              'rumah tangga farm': 'jam orang', 'laboratorium kesehatan': 'keluaran kg', 'asuransi ternak': 'ekor-hari'}
PORSI_KAPITAL = {PS: F(1), KD: F('0.6')}
UMUR_AFKIR = {IP: 2800, KD: 1500}
HARGA_WAJAR = {PS: 56000}
BIAYA_JUAL_NW = {PS: F('0.03')}
PORSI_NW = {PS: F('0.4')}
TARIF_PLASMA = {KD: 3000}
HARI_PLASMA = 10
BAURAN_MUTU = {(IP, PB): F('0.8'), (IP, PT_): F('0.2'), (KD, PB): F('0.5'), (KD, PT_): F('0.5')}
BAURAN_JUAL = {(PS, PH): F('0.6'), (PS, PK): F('0.4'), (IP, PK): F(1), (KD, PH): F('0.7'), (KD, PK): F('0.3')}
PERSEN_KARKAS = F('0.5')
DIO_STOK = {PH: 2, PK: 5, PB: 1, PT_: 1}
SUSUT_STOK = {PK: F('0.01'), PB: F('0.005')}
PORSI_AFKIR_JUAL = {PS: F('0.8'), KD: F('0.5')}
HARGA_AFKIR = {PS: 30000, KD: 25000}

# B. penjualan
PORSI_KANAL = {(PH, CP): F('0.8'), (PH, CR): F('0.2'), (PK, CR): F('0.6'), (PK, CH): F('0.4'),
               (PB, CS): F('0.7'), (PB, CH): F('0.3'), (PT_, CS): F(1)}
HARGA_KG = {(PH, CP): 60000, (PH, CR): 61000, (PK, CR): 124000, (PK, CH): 132000}
HARGA_LITER = {(PB, CS): 9600, (PB, CH): 11000, (PT_, CS): 8600}
DISKON = {(PB, CH): F('0.03'), (PK, CH): F('0.02'), (PH, CP): F('0.01')}
KLAIM = {(PB, CH): F('0.01'), (PB, CS): F('0.005')}
RETUR = {(PB, CH): F('0.02'), (PK, CH): F('0.01')}
BEBAN_JUAL_LAIN = {CH: [3000000] * 3, CS: [1500000, 0, 0]}
KIRIM_UNIT = {CR: 300, CS: 150, CH: 800}
KOMISI = {CP: F('0.01'), CH: F('0.02')}

# lapis umum
INFL = [F('0.004'), F('0.006'), F('0.005')]
NAIK_UPAH = [F('0.05'), 0, 0]
HC = {'LANGSUNG': 8, 'TIDAK_LANGSUNG': 2, 'STAF_PABRIK': 3, 'JUAL': 3, 'UMUM': 5}
GP = {'LANGSUNG': 3600000, 'TIDAK_LANGSUNG': 4200000, 'STAF_PABRIK': 7000000, 'JUAL': 4500000, 'UMUM': 8000000}
TJ = {'LANGSUNG': 400000, 'TIDAK_LANGSUNG': 300000, 'STAF_PABRIK': 1000000, 'JUAL': 500000, 'UMUM': 2000000}
LEMBUR = {'LANGSUNG': F('0.10'), 'TIDAK_LANGSUNG': F('0.05')}
FTHR = {k: 1 for k in K}; BULAN_THR = 3
FBON = {k: 1 for k in K}; BULAN_BONUS = 12
TKES, BKES = F('0.04'), 12000000
TJHT, TJKK, TJKM = F('0.037'), F('0.0054'), F('0.003')
TJP, BJP = F('0.02'), 10000000
HBG, HBB, HAKR = 5, 10, 5
IMBAL = 4000000
PESANGON = {'2027-02': 6000000}
UKUR_ULANG = {'2027-03': 6000000}

GA = {'L1.10.SEWA_KANTOR_DASAR': 6000000, 'L1.10.UTIL_KANTOR_DASAR': 1500000, 'L1.10.KOMUNIKASI_DASAR': 2000000,
      'L1.10.ATK_DASAR': 1000000, 'L1.10.PROFESIONAL_DASAR': 8000000, 'L1.10.TI_DASAR': 3000000}
BIAYA_BERSAMA, PORSI_ENTITAS = 10000000, F('0.3')
PROMOSI = 4000000
LISTING = {CH: 2000000}
CKPN_PCT = {CP: F('0.005'), CH: F('0.01')}
DSO = {CP: 7, CR: 14, CS: 15, CH: 30}
DPO_B, DPO_L = 20, 20
UM_PELANGGAN = {CH: [6000000, 8000000, 4000000]}
UM_PEMASOK = [12000000, 12000000, 8000000]

AS = {  # tujuan, umur, nilai sisa, tgl, harga awal, akum awal
    'kandang dan instalasi farm': ('PABRIK', 240, 0, '2022-01', 3600000000, 900000000),
    'mesin perah baru': ('PABRIK', 96, 16000000, None, 0, 0),
    'kendaraan angkut lama': ('JUAL', 96, 48000000, '2023-01', 240000000, 96000000),
    'peralatan kantor': ('UMUM', 36, 0, '2025-07', 36000000, 18000000)}
CAPEX = {('mesin perah baru', '2027-01'): 150000000, ('mesin perah baru', '2027-02'): 250000000}
SIAP = {'mesin perah baru': '2027-02'}
LEPAS = {'kendaraan angkut lama': '2027-03'}
HASIL = {('kendaraan angkut lama', '2027-03'): 150000000}

SEWA_TUJUAN, SEWA_MULAI, SEWA_MASA, SEWA_BAYAR, SEWA_DISK = 'PABRIK', '2027-02', 24, 12000000, F('0.12')
PREPAID_BAYAR = {'2027-01': 12000000}; MASA_MANFAAT = 12
PROVISI_BEBAN = {'2027-01': 2000000, '2027-02': 2000000, '2027-03': 2000000}
PROVISI_PAKAI = {'2027-03': 3000000}

BUNGA = {'kredit investasi': F('0.12'), 'rekening koran': F('0.15')}
ANGSURAN = 20000000
PLAFON = 3000000000
KAS_MIN = 300000000

TPPN, PKENA, PMASUK = F('0.11'), {CP: F(1), CR: F(1), CS: F('0.6'), CH: F(1)}, F('0.8')
TPPH, KOREKSI, PPH25 = F('0.22'), 2000000, 5000000
PT_SALDO = [10000000, 12000000, 9000000]
LAIN_LAIN = {'2027-02': 1000000}
PDPT_BUNGA = 300000
SETOR_MODAL = {'2027-02': 500000000}
DIVIDEN = {'2027-03': 100000000}

# saldo awal 31 Des 2026
O = dict(
    kas=400000000,
    pop={PS: 200, IP: 120, KD: 400}, umur={PS: 400, IP: 1500, KD: 300}, bobot={PS: 350, IP: 450, KD: 30},
    masuk_kum={PS: 220, IP: 130, KD: 450},
    bio={PS: 3200000000, IP: 2400000000, KD: 600000000}, adj={PS: 240000000, IP: 0, KD: 0},
    stok_b={'hijauan': 25000, 'konsentrat': 24000, 'silase': 160000, 'mineral dan premiks': 2000, 'obat dan vitamin': 300,
            'vaksin': 20, 'alas kandang': 2000},
    hrg_b={'hijauan': 580, 'konsentrat': 4900, 'silase': 1150, 'mineral dan premiks': 11500, 'obat dan vitamin': 7800,
           'vaksin': 24000, 'alas kandang': 1450},
    stok_p={PH: 0, PK: 800, PB: 1500, PT_: 400}, hrg_p={PH: 0, PK: 95000, PB: 7000, PT_: 7000},
    plasma=2000000,
    piutang={CP: 60000000, CR: 90000000, CS: 180000000, CH: 150000000},
    ckpn={CP: 300000, CR: 0, CS: 0, CH: 1500000},
    um_pelanggan={CP: 0, CR: 0, CS: 0, CH: 5000000}, um_pemasok=10000000,
    pinjaman={'kredit investasi': 1200000000, 'rekening koran': 200000000},
    prepaid=6000000, akrual=8000000, utang_bahan=350000000, utang_lain=60000000,
    gaji={'LANGSUNG': 6000000, 'TIDAK_LANGSUNG': 1500000, 'STAF_PABRIK': 4000000, 'JUAL': 2500000, 'UMUM': 8000000},
    bpjs={'LANGSUNG': 1000000, 'TIDAK_LANGSUNG': 300000, 'STAF_PABRIK': 800000, 'JUAL': 500000, 'UMUM': 1500000},
    imbalan=100000000, provisi=5000000, ppn=30000000, pph=0, pt=10000000, modal=5000000000, akum_oci=0)
O['thr'] = {k: F(HC[k] * (GP[k] + TJ[k]) * FTHR[k] * 9, 12) for k in K}   # akrual Apr-Des 2026, upah lama
O['bonus'] = {k: 0 for k in K}
O['saldo_b'] = {m: O['stok_b'][m] * O['hrg_b'][m] for m in M}
O['saldo_p'] = {p: O['stok_p'][p] * O['hrg_p'][p] for p in P}

for h in H:
    assert sum(F(v) for (h_, m), v in RANSUM.items() if h_ == h) == 1
    for d_ in (BAURAN_MUTU, BAURAN_JUAL):
        tot = sum(F(v) for (h_, p), v in d_.items() if h_ == h); assert tot in (0, 1), (h, tot)
for p in P: assert sum(F(v) for (p_, c), v in PORSI_KANAL.items() if p_ == p) == 1
# ------------------------------------------------------------------ util
def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())
def nxt_i(i): return i + 1 if i < len(T) - 1 else i      # K-03
def mi(ym):
    y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
Z = F(0)

# ------------------------------------------------------------------ indeks (K-07)
IINF, IUPAH = {}, {}
a, b = F(1), F(1)
for i, t in enumerate(T):
    a *= (1 + INFL[i]); b *= (1 + NAIK_UPAH[i]); IINF[t] = a; IUPAH[t] = b

# ------------------------------------------------------------------ populasi, umur, bobot, hasil (K-19..K-22)
POPL = {t: {} for t in T}
for h in H:
    pop0, umur0, bobot0 = F(O['pop'][h]), F(O['umur'][h]), F(O['bobot'][h])
    for i, t in enumerate(T):
        D = DAYS[t]
        masuk = F(MASUK.get(h, [0, 0, 0])[i]); mt = F(MATI_TIBA.get(h, 0))
        masuk_hidup = masuk * (1 - mt)
        tersedia = pop0 + masuk_hidup
        mati_tiba = masuk * mt; mati_mort = tersedia * MORT[h]
        mati = mati_tiba + mati_mort
        cull = tersedia * CULL[h]
        hidup = tersedia * (1 - MORT[h] - CULL[h])
        pj = F(PORSI_JUAL[h][i]); panen = hidup * pj
        pop = pop0 + masuk - mati - cull - panen
        pb = F(PORSI_BULAN[h][i])
        neto = masuk - mati - cull - panen
        eh = (pop0 + neto * pb) * D                                           # K-20
        pl = F(PORSI_LAKTASI.get(h, 0)); eh_prod = eh * pl
        bobot_tiba = F(BOBOT_KIRIM.get(h, 0)) * (1 - F(SUSUT_JALAN.get(h, 0)))
        if masuk == 0:                                                        # K-21
            umur = umur0 + D; bobot = bobot0 + ADG[h] * D
        else:
            umur = F(UMUR_MASUK.get(h, 0)) + D * pb; bobot = bobot_tiba + ADG[h] * D * pb
        kg_hidup = pop * bobot; panen_kg = panen * bobot
        liter = eh_prod * F(LITER.get(h, 0)); hasil_kg = liter * F(BERAT_LITER.get(h, 0))   # K-22
        POPL[t][h] = dict(pop0=pop0, umur0=umur0, bobot0=bobot0, masuk=masuk, mt=mt, masuk_hidup=masuk_hidup, tersedia=tersedia,
                          mati_tiba=mati_tiba, mati_mort=mati_mort, mati=mati, cull=cull, hidup=hidup, pj=pj, panen=panen, pop=pop,
                          pb=pb, neto=neto, eh=eh, pl=pl, eh_prod=eh_prod, bobot_tiba=bobot_tiba, umur=umur, bobot=bobot,
                          kg_hidup=kg_hidup, panen_kg=panen_kg, liter=liter, hasil_kg=hasil_kg, keluaran=hasil_kg + panen_kg,
                          jo=eh * JO[h], pen=PEN[h][i])
        pop0, umur0, bobot0 = pop, umur, bobot

# ------------------------------------------------------------------ kapasitas pen, jam orang (K-23, K-23a)
CAP = {}
for i, t in enumerate(T):
    D = DAYS[t]; hk = D - LIBUR[t]
    kap = {s: F(JML_PEN[s] * KAP_PEN[s] * (D - HARI_KOSONG[s])) for s in S}
    eh_s = {s: sum(POPL[t][h]['eh'] for h in H if POPL[t][h]['pen'] == s) for s in S}
    jo_s = {s: sum(POPL[t][h]['jo'] for h in H if POPL[t][h]['pen'] == s) for s in S}
    orang = {s: JML_PEN[s] * F(ORANG_PEN[s]) for s in S}
    jo_av = {s: orang[s] * JAM_ORANG_HARI[s] * hk for s in S}
    kurang = {s: max(Z, jo_s[s] - jo_av[s]) for s in S}
    eh_tot = sum(POPL[t][h]['eh'] for h in H)
    util = sum(eh_s.values()) / sum(kap.values())
    fs = min(F(1), util / KAPN[i])                                            # K-31
    CAP[t] = dict(hk=hk, kap=kap, eh_s=eh_s, jo_s=jo_s, orang=orang, jo_av=jo_av, kurang=kurang, eh_tot=eh_tot, util=util, fs=fs,
                  kapn=KAPN[i], jo_tot=sum(POPL[t][h]['jo'] for h in H))
    assert sum(eh_s.values()) == eh_tot

# ------------------------------------------------------------------ bahan (K-24..K-27)
KONS = {(h, m): F(BK[h]) * F(RANSUM.get((h, m), 0)) * F(SEGAR.get(m, 0)) + F(OBAT.get((h, m), 0)) for h in H for m in M}
USE = {t: {} for t in T}
for t in T:
    for h in H:
        for m in M:
            std = POPL[t][h]['eh'] * KONS[(h, m)] + POPL[t][h]['masuk'] * F(DOSIS.get((h, m), 0))
            USE[t][(h, m)] = dict(std=std, ren=std * (1 + F(SELISIH.get(m, 0))))
PAKAI = {t: {m: sum(USE[t][(h, m)]['ren'] for h in H) for m in M} for t in T}
BHN = {t: {} for t in T}
for m in M:
    su, sv = F(O['stok_b'][m]), F(O['saldo_b'][m])
    for i, t in enumerate(T):
        D = DAYS[t]
        harga = F(HARGA_BAHAN[m][i])
        pakai = PAKAI[t][m]; pakai_n = PAKAI[T[nxt_i(i)]][m]
        target = pakai_n * DIO_BAHAN[m] / D
        beli = max(Z, pakai + target - su)
        akhir = su + beli - pakai
        beli_rp = beli * harga
        avg = (sv + beli_rp) / (su + beli)
        dipakai = pakai * avg
        ev = sv + beli_rp - dipakai
        BHN[t][m] = dict(su=su, sv=sv, harga=harga, pakai=pakai, pakai_n=pakai_n, target=target, beli=beli, akhir=akhir,
                         beli_rp=beli_rp, avg=avg, dipakai=dipakai, ev=ev)
        su, sv = akhir, ev
PAKAN = {t: {h: sum(USE[t][(h, m)]['ren'] * BHN[t][m]['avg'] for m in M) for h in H} for t in T}

# pembelian ternak (K-28)
HARGA_MASUK = {h: F(HARGA_BAKALAN.get(h, 0)) * F(BOBOT_KIRIM.get(h, 0)) for h in H}
BELI_TERNAK = {t: {h: POPL[t][h]['masuk'] * HARGA_MASUK[h] for h in H} for t in T}

# ------------------------------------------------------------------ aset tetap, sewa, prepaid (K-60..K-65)
FA = {t: {} for t in T}
for a_ in A:
    tuj, umur_, sisa, tgl, h0, ak0 = AS[a_]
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
            if harga > 0 and start and mi(t) >= mi(start) and mi(t) < mi(start) + umur_:
                d['peny'] = (harga - sisa) / umur_
                akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=tuj)
        FA[t][a_] = d
rs = SEWA_DISK / 12
PV = SEWA_BAYAR * (1 - (1 + rs) ** (-SEWA_MASA)) / rs * (1 + rs)
LS = {}
liab, rou = F(0), F(0)
for t in T:
    d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0))
    if mi(t) >= mi(SEWA_MULAI) and mi(t) < mi(SEWA_MULAI) + SEWA_MASA:
        if t == SEWA_MULAI:
            d['tambah'] = PV; liab += PV; rou += PV
        else:
            d['bunga'] = liab * rs; liab += d['bunga']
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
def peny_tuj(t, tuj):
    return sum(FA[t][a_]['peny'] for a_ in A if AS[a_][0] == tuj) + (LS[t]['peny'] if SEWA_TUJUAN == tuj else 0)

# ------------------------------------------------------------------ SDM (K-50..K-58)
SD = {t: {} for t in T}
thr_b = {k: F(O['thr'][k]) for k in K}; bon_b = {k: F(O['bonus'][k]) for k in K}
for i, t in enumerate(T):
    nmon = int(t[-2:])
    for k in K:
        dasar = (GP[k] + TJ[k]) * IUPAH[t]
        gaji = HC[k] * dasar * (1 + LEMBUR.get(k, 0))
        harian = borong = F(0)
        if k == 'LANGSUNG':   # K-52
            harian = sum(CAP[t]['kurang'].values()) * TARIF_JAM * IUPAH[t]
            borong = sum(CAP[t]['eh_s'][s] * TARIF_BORONG.get(s, 0) for s in S) * IUPAH[t]
        upah_hb = harian + borong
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
        SD[t][k] = dict(hc=F(HC[k]), dasar=dasar, gaji=gaji, harian=harian, borong=borong, upah_hb=upah_hb, thr=thr, bon=bon,
                        kes=kes, jht=jht, jkk=jkk, jkm=jkm, jp=jp, bpjs=bpjs, tot=tot, ug=ug, ub=ub, thr_aw=thr_aw,
                        thr_bayar=thr_bayar, thr_ak=thr_b[k], bon_aw=bon_aw, bon_ak=bon_b[k], bon_bayar=bon_bayar)

# ------------------------------------------------------------------ pool, alokasi, upah langsung (K-29..K-34)
CO = {t: {} for t in T}
for i, t in enumerate(T):
    I = IINF[t]; cap = CAP[t]
    pool = {'SDM tidak langsung': SD[t]['TIDAK_LANGSUNG']['tot'], 'staf farm': SD[t]['STAF_PABRIK']['tot'],
            'penyusutan kandang': peny_tuj(t, 'PABRIK')}
    for g_, v in POOL_DASAR.items(): pool[g_] = v * I
    gerak = {'listrik dan air kandang': TARIF_LISTRIK[i] * cap['eh_tot'] * I,
             'sanitasi dan biosekuriti': TARIF_SANITASI[i] * cap['eh_tot'] * I}
    gerak_tot = sum(gerak.values())
    bas = {'jam orang': {h: POPL[t][h]['jo'] for h in H}, 'ekor-hari': {h: POPL[t][h]['eh'] for h in H},
           'luas': {h: F(LUAS[h]) for h in H}, 'keluaran kg': {h: POPL[t][h]['keluaran'] for h in H}}
    var = {g_: pool[g_] * POOL_VAR.get(g_, 0) for g_ in G}
    tet = {g_: pool[g_] - var[g_] for g_ in G}
    serap = {g_: tet[g_] * cap['fs'] for g_ in G}
    idle = sum(tet[g_] - serap[g_] for g_ in G)
    Lg = SD[t]['LANGSUNG']
    for h in H:
        alok = {g_: (var[g_] + serap[g_]) * bas[POOL_BASIS[g_]][h] / sum(bas[POOL_BASIS[g_]].values()) for g_ in G}
        ovh_gerak = gerak_tot * POPL[t][h]['eh'] / cap['eh_tot']
        ovh_alok = sum(alok.values())
        upah = Lg['tot'] * POPL[t][h]['jo'] / cap['jo_tot']                   # K-33
        ovh = ovh_alok + ovh_gerak
        biaya = PAKAN[t][h] + upah + ovh                                      # K-34
        pk = F(PORSI_KAPITAL.get(h, 0))
        CO[t][h] = dict(alok=alok, ovh_alok=ovh_alok, ovh_gerak=ovh_gerak, ovh=ovh, upah=upah, pakan=PAKAN[t][h], biaya=biaya,
                        pk=pk, kapital=biaya * pk, langsung=biaya * (1 - pk))
    CO[t]['_'] = dict(pool=pool, gerak=gerak, gerak_tot=gerak_tot, var=var, tet=tet, serap=serap, idle=idle, bas=bas)

# ------------------------------------------------------------------ aset biologis (K-35, K-35a, K-35b)
BIO = {t: {} for t in T}
for h in H:
    bio0, adj0 = F(O['bio'][h]), F(O['adj'][h])
    for i, t in enumerate(T):
        D = DAYS[t]; q = POPL[t][h]; c = CO[t][h]
        beli = BELI_TERNAK[t][h]
        tersedia = bio0 + beli + c['kapital']
        per_ekor = tersedia / (q['pop0'] + q['masuk'])
        kematian = (q['mati'] + q['cull']) * per_ekor
        panen_rp = q['panen'] * per_ekor
        sisa_hari = max(F(D), F(UMUR_AFKIR.get(h, 0)) - q['umur'] + D)
        p_amort = q['pl'] * D / sisa_hari
        amort = (tersedia - kematian - panen_rp) * p_amort
        bio = tersedia - kematian - panen_rp - amort
        hw = F(HARGA_WAJAR.get(h, 0)); bj = F(BIAYA_JUAL_NW.get(h, 0)); pnw = F(PORSI_NW.get(h, 0))
        nw = q['kg_hidup'] * hw * (1 - bj)
        adj = pnw * (nw - bio)
        nw_panen = q['panen_kg'] * hw * (1 - bj)
        lepas = pnw * (nw_panen - panen_rp)
        ubah = adj - adj0 + lepas
        plasma = q['panen_kg'] * F(TARIF_PLASMA.get(h, 0))
        berulang = c['langsung'] + amort                                      # K-36a
        pindah = panen_rp + lepas + plasma
        BIO[t][h] = dict(bio0=bio0, adj0=adj0, beli=beli, tersedia=tersedia, per_ekor=per_ekor, kematian=kematian,
                         panen_rp=panen_rp, sisa_hari=sisa_hari, p_amort=p_amort, amort=amort, bio=bio, hw=hw, bj=bj, pnw=pnw,
                         nw=nw, adj=adj, nw_panen=nw_panen, lepas=lepas, ubah=ubah, plasma=plasma, berulang=berulang,
                         pindah=pindah)
        bio0, adj0 = bio, adj
PLS = {}
up0 = F(O['plasma'])
for t in T:
    tot = sum(BIO[t][h]['plasma'] for h in H)
    up = tot * HARI_PLASMA / DAYS[t]
    PLS[t] = dict(awal=up0, tot=tot, utang=up, bayar=tot - (up - up0))
    up0 = up

# ------------------------------------------------------------------ persediaan hasil (K-36a, K-36b)
SUSUT_PROSES = {PK: 1 - PERSEN_KARKAS}
PRD = {t: {} for t in T}
HSL = {t: {} for t in T}
for t in T:
    for h in H:
        for p in P:
            bm = F(BAURAN_MUTU.get((h, p), 0)); bjl = F(BAURAN_JUAL.get((h, p), 0))
            kg = (POPL[t][h]['hasil_kg'] * bm + POPL[t][h]['panen_kg'] * bjl) * (1 - F(SUSUT_PROSES.get(p, 0)))
            rp = BIO[t][h]['berulang'] * bm + BIO[t][h]['pindah'] * bjl
            PRD[t][(h, p)] = dict(kg=kg, rp=rp)
for p in P:
    sk, sv = F(O['stok_p'][p]), F(O['saldo_p'][p])
    for i, t in enumerate(T):
        D = DAYS[t]
        prod = sum(PRD[t][(h, p)]['kg'] for h in H); masuk_rp = sum(PRD[t][(h, p)]['rp'] for h in H)
        target = prod * DIO_STOK[p] / D
        susut = sk * F(SUSUT_STOK.get(p, 0))
        jual = max(Z, sk + prod - target - susut)
        akhir = sk + prod - jual - susut
        avg = (sv + masuk_rp) / (sk + prod)
        hpp = jual * avg; b_susut = susut * avg
        ev = sv + masuk_rp - hpp - b_susut
        HSL[t][p] = dict(sk=sk, sv=sv, prod=prod, masuk_rp=masuk_rp, target=target, susut=susut, jual=jual, akhir=akhir, avg=avg,
                         hpp=hpp, b_susut=b_susut, ev=ev)
        sk, sv = akhir, ev

# ------------------------------------------------------------------ penjualan (K-10..K-14)
REV = {t: {} for t in T}
AFK = {t: {} for t in T}
for t in T:
    for p in P:
        for c in C:
            v = HSL[t][p]['jual'] * F(PORSI_KANAL.get((p, c), 0))
            h_ = F(HARGA_KG.get((p, c), 0)) + F(HARGA_LITER.get((p, c), 0)) / BERAT_LITER[IP]     # K-11
            kot = v * h_
            pot = kot * F(DISKON.get((p, c), 0))
            kl = kot * F(KLAIM.get((p, c), 0))
            ret = (kot - pot) * F(RETUR.get((p, c), 0))
            REV[t][(p, c)] = dict(v=v, h=h_, kot=kot, pot=pot, kl=kl, ret=ret, neto=kot - pot - kl - ret)
    for h in H:
        q = POPL[t][h]
        AFK[t][h] = q['cull'] * q['bobot'] * F(PORSI_AFKIR_JUAL.get(h, 0)) * F(HARGA_AFKIR.get(h, 0))
VOL_C = {t: {c: sum(REV[t][(p, c)]['v'] for p in P) for c in C} for t in T}
NETO_C = {t: {c: sum(REV[t][(p, c)]['neto'] for p in P) for c in C} for t in T}

# ------------------------------------------------------------------ laporan
R = {}
st = dict(kas=F(O['kas']), piut={c: F(O['piutang'][c]) for c in C}, ckpn={c: F(O['ckpn'][c]) for c in C},
          akr=F(O['akrual']), ub=F(O['utang_bahan']), ul=F(O['utang_lain']), imb=F(O['imbalan']), ppn=F(O['ppn']),
          pph=F(O['pph']), ki=F(O['pinjaman']['kredit investasi']), rk=F(O['pinjaman']['rekening koran']),
          modal=F(O['modal']), ug={k: F(O['gaji'][k]) for k in K}, ubp={k: F(O['bpjs'][k]) for k in K},
          lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0), prov=F(O['provisi']), pt=F(O['pt']), oci=F(O['akum_oci']),
          ump={c: F(O['um_pelanggan'][c]) for c in C}, umpk=F(O['um_pemasok']))

def bs_open():
    piut = sum(O['piutang'].values()); ck = sum(O['ckpn'].values())
    pers = sum(O['saldo_b'].values()) + sum(O['saldo_p'].values())
    bio = sum(O['bio'].values()) + sum(O['adj'].values())
    mka = piut - ck + pers + bio + O['um_pemasok'] + O['prepaid'] + max(0, -O['ppn']) + max(0, -O['pph'])
    mkl = (O['utang_bahan'] + O['utang_lain'] + sum(O['um_pelanggan'].values()) + O['akrual'] + sum(O['thr'].values())
           + sum(O['gaji'].values()) + sum(O['bpjs'].values()) + sum(O['bonus'].values()) + O['imbalan']
           + max(0, O['pph']) + max(0, O['ppn']) + O['provisi'] + O['plasma'])
    fa = sum(AS[a_][4] - AS[a_][5] for a_ in A)
    aset = O['kas'] + mka + fa + max(0, O['pt'])
    liab = mkl + sum(O['pinjaman'].values()) + max(0, -O['pt'])
    return dict(mka=F(mka), mkl=F(mkl), aset=F(aset), liab=F(liab), pers=F(pers), fa=F(fa), bio=F(bio))
OPEN = bs_open()
O['saldo_laba'] = OPEN['aset'] - OPEN['liab'] - O['modal'] - O['akum_oci']
st['sl'] = O['saldo_laba']
prev = dict(mka=OPEN['mka'], mkl=OPEN['mkl'])

for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]
    rev = REV[t]; neto_c = NETO_C[t]
    afkir = sum(AFK[t].values())
    pend = sum(neto_c.values()) + afkir                                      # K-16
    # beban pokok (K-37)
    hpp_p = sum(HSL[t][p]['hpp'] for p in P); idle = CO[t]['_']['idle']
    kematian = sum(BIO[t][h]['kematian'] for h in H); susut = sum(HSL[t][p]['b_susut'] for p in P)
    hpp = hpp_p + idle + kematian + susut
    # beban penjualan (K-40..K-44)
    kirim = sum(VOL_C[t][c] * KIRIM_UNIT.get(c, 0) for c in C)
    komisi = sum(neto_c[c] * KOMISI.get(c, 0) for c in C)
    promosi = PROMOSI * I
    listing = sum(LISTING.get(c, 0) for c in C)
    khusus = sum(F(BEBAN_JUAL_LAIN.get(c, [0, 0, 0])[i]) for c in C)
    piut = {c: neto_c[c] * (1 + PKENA[c] * TPPN) * DSO[c] / D for c in C}
    ckpn = {c: piut[c] * CKPN_PCT.get(c, 0) for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = peny_tuj(t, 'JUAL')
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + khusus
    # beban umum (K-45)
    ga = {k_: v * I for k_, v in GA.items()}
    ga_tot = sum(ga.values())
    peny_umum = peny_tuj(t, 'UMUM')
    bersama = BIAYA_BERSAMA * PORSI_ENTITAS
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + IMBAL + PP[t]['amort'] + bersama
    # lain-lain, keuangan (K-100)
    laba_lepas = sum(FA[t][a_]['laba'] for a_ in A)
    prov_b = F(PROVISI_BEBAN.get(t, 0)); prov_p = F(PROVISI_PAKAI.get(t, 0))
    ubah_nw = sum(BIO[t][h]['ubah'] for h in H)
    lain = laba_lepas + LAIN_LAIN.get(t, 0) - prov_b + ubah_nw
    ebit = pend - hpp - bj - bu + lain
    peny_tot = sum(FA[t][a_]['peny'] for a_ in A) + LS[t]['peny']
    bunga_ki = st['ki'] * BUNGA['kredit investasi'] / 12
    bunga_rk = st['rk'] * BUNGA['rekening koran'] / 12
    keu = bunga_ki + bunga_rk + LS[t]['bunga'] - PDPT_BUNGA
    lsp = ebit - keu
    # pajak (K-83..K-87)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += KOREKSI
    pkp = st['lsp_ytd'] + st['kor_ytd']
    pph_ytd = max(F(0), pkp) * TPPH
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    pt = F(PT_SALDO[i]); b_pt = st['pt'] - pt
    lb = lsp - pph - b_pt
    ukur = F(UKUR_ULANG.get(t, 0)); oci = -ukur
    # PPN (K-80..K-82)
    ppn_k = (sum(neto_c[c] * PKENA[c] for c in C) + afkir) * TPPN
    beli_bahan = sum(BHN[t][m]['beli_rp'] for m in M); beli_ternak = sum(BELI_TERNAK[t].values())
    beli_b = beli_bahan + beli_ternak
    pool_tunai = sum(CO[t]['_']['pool'][g_] for g_ in POOL_DASAR) + CO[t]['_']['gerak_tot']
    dasar_lain = ga_tot + pool_tunai + kirim + promosi + listing + khusus
    capex = sum(FA[t][a_]['capex'] for a_ in A)
    ppn_m = (beli_b + dasar_lain + capex) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph_akhir = st['pph'] + pph - PPH25
    # modal kerja (K-90..K-96)
    ub = beli_b * (1 + TPPN * PMASUK) * DPO_B / D
    ul = dasar_lain * (1 + TPPN * PMASUK) * DPO_L / D
    akr = (ga_tot + pool_tunai) * HAKR / D
    imb = st['imb'] + IMBAL - PESANGON.get(t, 0) + ukur
    prov = st['prov'] + prov_b - prov_p
    pers_bahan = sum(BHN[t][m]['ev'] for m in M); pers_hasil = sum(HSL[t][p]['ev'] for p in P)
    bio_biaya = sum(BIO[t][h]['bio'] for h in H); bio_adj = sum(BIO[t][h]['adj'] for h in H)
    ump = {c: F(UM_PELANGGAN.get(c, [0, 0, 0])[i]) for c in C}; umpk = F(UM_PEMASOK[i])
    plasma = PLS[t]['utang']
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    mka = (sum(piut.values()) - sum(ckpn.values()) + pers_bahan + pers_hasil + bio_biaya + bio_adj + umpk + PP[t]['akhir']
           + max(F(0), -ppn_akhir) + max(F(0), -pph_akhir))
    mkl = (ub + ul + sum(ump.values()) + akr + thr + ug + ubp + bon + imb + max(F(0), pph_akhir) + max(F(0), ppn_akhir)
           + prov + plasma)
    # arus kas (K-103)
    op = lb + peny_tot + b_pt - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl']) - ukur
    hasil = sum(FA[t][a_]['hasil'] for a_ in A)
    inv = hasil - capex
    setor_modal = F(SETOR_MODAL.get(t, 0)); dividen = F(DIVIDEN.get(t, 0))
    fin0 = 0 - ANGSURAN - LS[t]['pokok'] + setor_modal - dividen
    kas_pre = st['kas'] + op + inv + fin0
    if kas_pre < KAS_MIN:
        rv = min(KAS_MIN - kas_pre, PLAFON - st['rk'])
    else:
        rv = -min(kas_pre - KAS_MIN, st['rk'])
    fin = fin0 + rv
    kas = kas_pre + rv
    # kas metode langsung (pemeriksaan terpisah)
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['upah_hb'] - (SD[t][k]['ug'] - st['ug'][k]) +
                  SD[t][k]['bpjs'] - (SD[t][k]['ub'] - st['ubp'][k]) + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    f_ = 1 + TPPN * PMASUK
    masuk = (sum(neto_c[c] * (1 + PKENA[c] * TPPN) for c in C) - (sum(piut.values()) - sum(st['piut'].values()))
             + afkir * (1 + TPPN) + (sum(ump.values()) - sum(st['ump'].values()))
             + hasil + PDPT_BUNGA + LAIN_LAIN.get(t, 0) + setor_modal + max(F(0), rv))
    keluar = (beli_b * f_ - (ub - st['ub']) + dasar_lain * f_ - (ul - st['ul']) - (akr - st['akr'])
              + (umpk - st['umpk']) + komisi + bersama + PLS[t]['bayar']
              + sdm_kas + PESANGON.get(t, 0) + prov_p + PP[t]['bayar'] + capex * f_ + LS[t]['bayar']
              + bunga_ki + bunga_rk + ANGSURAN + setor + PPH25 + dividen + max(F(0), -rv))
    kas_langsung = st['kas'] + masuk - keluar
    # neraca (K-102)
    fa_h = sum(FA[t][a_]['h'] for a_ in A); fa_ak = sum(FA[t][a_]['ak'] for a_ in A); adp = sum(FA[t][a_]['adp'] for a_ in A)
    ki = st['ki'] - ANGSURAN; rk = st['rk'] + rv
    modal = st['modal'] + setor_modal
    sl = st['sl'] + lb - dividen
    akum_oci = st['oci'] + oci
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + max(F(0), pt)
    liab = mkl + ki + rk + LS[t]['liab'] + max(F(0), -pt)
    ek = modal + sl + akum_oci
    R[t] = dict(rev=rev, neto_c=neto_c, afkir=afkir, pend=pend, hpp_p=hpp_p, idle=idle, kematian=kematian, susut=susut, hpp=hpp,
                kirim=kirim, komisi=komisi, promosi=promosi, listing=listing, khusus=khusus, piut=piut, ckpn=ckpn,
                ckpn0=sum(st['ckpn'].values()), piut0=sum(st['piut'].values()), bck=bck, peny_jual=peny_jual, bj=bj, ga=ga,
                ga_tot=ga_tot, peny_umum=peny_umum, bersama=bersama, bu=bu, laba_lepas=laba_lepas, prov_b=prov_b, prov_p=prov_p,
                prov=prov, prov0=st['prov'], ubah_nw=ubah_nw, lain=lain, ebit=ebit, peny_tot=peny_tot, ebitda=ebit + peny_tot,
                bunga_ki=bunga_ki, bunga_rk=bunga_rk, keu=keu, lsp=lsp, pkp=pkp, pph_ytd=pph_ytd, pph=pph, pt=pt, pt0=st['pt'],
                b_pt=b_pt, lb=lb, ukur=ukur, oci=oci, akum_oci=akum_oci, ppn_k=ppn_k, beli_bahan=beli_bahan,
                beli_ternak=beli_ternak, beli_b=beli_b, pool_tunai=pool_tunai, dasar_lain=dasar_lain, capex=capex, ppn_m=ppn_m,
                setor=setor, ppn_awal=st['ppn'], ppn_akhir=ppn_akhir, pph_awal=st['pph'], pph_akhir=pph_akhir, ub=ub, ul=ul,
                akr=akr, imb=imb, imb0=st['imb'], pers_bahan=pers_bahan, pers_hasil=pers_hasil, bio_biaya=bio_biaya,
                bio_adj=bio_adj, ump=ump, umpk=umpk, plasma=plasma, thr=thr, bon=bon, ug=ug, ubp=ubp, mka=mka, mkl=mkl,
                mka0=prev['mka'], mkl0=prev['mkl'], op=op, hasil=hasil, inv=inv, setor_modal=setor_modal, dividen=dividen,
                fin0=fin0, kas_pre=kas_pre, rv=rv, fin=fin, kas0=st['kas'], kas=kas, kas_langsung=kas_langsung, masuk=masuk,
                keluar=keluar, fa_h=fa_h, fa_ak=fa_ak, adp=adp, ki=ki, rk=rk, modal=modal, sl=sl, sl0=st['sl'], aset=aset,
                liab=liab, ek=ek, rou=LS[t]['rou'], liab_sewa=LS[t]['liab'], prepaid=PP[t]['akhir'], ki0=st['ki'], rk0=st['rk'],
                sdm_kas=sdm_kas)
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, ki=ki, rk=rk, sl=sl,
              modal=modal, ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K}, prov=prov, pt=pt,
              oci=akum_oci, ump=ump, umpk=umpk)
    prev = dict(mka=mka, mkl=mkl)

# ------------------------------------------------------------------ pemeriksaan sendiri
# ------------------------------------------------------------------ revisi 11: akun TB BIAYA_DISERAP (bagian O, K-34)
def biaya_diserap(t):
    """biaya konversi semua kelompok bulan itu, seluruhnya (tanpa porsi dikapitalisasi): (upah langsung K-33, overhead K-32)"""
    return sum((F(CO[t][h]['upah']) for h in H), F(0)), sum((F(CO[t][h]['ovh']) for h in H), F(0))
def biaya_diserap_uji(t):
    """jalan kedua (butir Pemeriksaan bagian O): SDM LANGSUNG + sembilan pool + bagian mengikuti kegiatan - menganggur"""
    c_ = CO[t]['_']
    return SD[t]['LANGSUNG']['tot'] + sum(c_['pool'].values()) + c_['gerak_tot'] - c_['idle']

def periksa():
    out = []
    bio_prev = OPEN['bio'] + sum(O['saldo_p'].values())
    for i, t in enumerate(T):
        x = R[t]; c_ = CO[t]['_']
        out.append((t, 'aset - liab - ekuitas', x['aset'] - x['liab'] - x['ek']))
        out.append((t, 'kas tidak langsung - kas langsung', x['kas'] - x['kas_langsung']))
        out.append((t, 'kas awal + arus kas bersih - kas akhir', x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']))
        for h in H:
            q = POPL[t][h]; b_ = BIO[t][h]
            out.append((t, f'mutasi ekor {h}', q['pop0'] + q['masuk'] - q['mati'] - q['cull'] - q['panen'] - q['pop']))
            out.append((t, f'ekor: tersedia = mati mort + cull + hidup {h}', q['tersedia'] - q['mati_mort'] - q['cull'] - q['hidup']))
            out.append((t, f'mutasi Rp aset biologis {h}',
                        b_['bio0'] + b_['beli'] + CO[t][h]['kapital'] - b_['kematian'] - b_['panen_rp'] - b_['amort'] - b_['bio']))
            out.append((t, f'biaya per ekor x ekor = biaya tersedia {h}',
                        b_['per_ekor'] * (q['pop'] + q['mati'] + q['cull'] + q['panen']) - b_['tersedia']))
            out.append((t, f'biaya kelompok = kapital + langsung {h}', CO[t][h]['biaya'] - CO[t][h]['kapital'] - CO[t][h]['langsung']))
        for m in M:
            v = BHN[t][m]
            out.append((t, f'mutasi unit bahan {m}', v['su'] + v['beli'] - v['pakai'] - v['akhir']))
            out.append((t, f'saldo Rp bahan = stok akhir x rata-rata {m}', v['ev'] - v['akhir'] * v['avg']))
            out.append((t, f'bahan dipakai = jumlah biaya bahan kelompok {m}',
                        v['dipakai'] - sum(USE[t][(h, m)]['ren'] * v['avg'] for h in H)))
            assert v['su'] + v['beli'] > 0, (t, m)
            assert (v['beli'] > 0) != (m == 'silase' and i == 0), (t, m)      # syarat P-8: hanya silase Januari tidak dibeli
        for p in P:
            v = HSL[t][p]
            out.append((t, f'mutasi kg produk {p}', v['sk'] + v['prod'] - v['jual'] - v['susut'] - v['akhir']))
            out.append((t, f'saldo Rp produk = stok akhir x rata-rata {p}', v['ev'] - v['akhir'] * v['avg']))
            out.append((t, f'volume jual produk = jumlah kanal {p}', v['jual'] - sum(REV[t][(p, c)]['v'] for c in C)))
            assert v['jual'] > 0 and v['prod'] > 0, (t, p)
        out.append((t, 'pool dasar - (alokasi + menganggur)',
                    sum(c_['pool'].values()) - sum(CO[t][h]['ovh_alok'] for h in H) - c_['idle']))
        out.append((t, 'gerak - alokasi gerak', c_['gerak_tot'] - sum(CO[t][h]['ovh_gerak'] for h in H)))
        out.append((t, 'SDM langsung - upah kelompok', SD[t]['LANGSUNG']['tot'] - sum(CO[t][h]['upah'] for h in H)))
        out.append((t, 'biaya masuk persediaan hasil = biaya hasil berulang + biaya panen pindah',
                    sum(HSL[t][p]['masuk_rp'] for p in P) - sum(BIO[t][h]['berulang'] + BIO[t][h]['pindah'] for h in H)))
        # penutupan besar: aset biologis + persediaan hasil
        now = x['bio_biaya'] + x['bio_adj'] + x['pers_hasil']
        out.append((t, 'aset biologis + persediaan hasil: awal + biaya kelompok + beli ternak + plasma + untung NW - kematian - HPP produk - susut = akhir',
                    bio_prev + sum(CO[t][h]['biaya'] for h in H) + x['beli_ternak'] + PLS[t]['tot'] + x['ubah_nw']
                    - x['kematian'] - x['hpp_p'] - x['susut'] - now))
        bio_prev = now
    return out

if __name__ == '__main__':
    fl = lambda v, n=1: round(float(v), n)
    for i, t in enumerate(T):
        x = R[t]; cap = CAP[t]
        print('==', t, 'util', fl(cap['util'], 4), 'kapn', float(cap['kapn']), 'fs', fl(cap['fs'], 4), 'eh', fl(cap['eh_tot']))
        for h in H:
            q = POPL[t][h]; b_ = BIO[t][h]; c = CO[t][h]
            print('  ', h[:22], 'pop', fl(q['pop'], 2), 'panen', fl(q['panen'], 2), 'eh', fl(q['eh']), 'umur', fl(q['umur']), 'bobot', fl(q['bobot'], 2),
                  'hasil', fl(q['hasil_kg']), 'pakan', rnd(c['pakan']), 'upah', rnd(c['upah']), 'ovh', rnd(c['ovh']),
                  'per_ekor', rnd(b_['per_ekor']), 'bio', rnd(b_['bio']), 'adj', rnd(b_['adj']), 'ubah', rnd(b_['ubah']), 'amort', rnd(b_['amort']))
        print('  eh_s', {s[-9:]: fl(v) for s, v in cap['eh_s'].items()}, 'kurang', {s[-9:]: fl(v) for s, v in cap['kurang'].items()},
              'jo_s', {s[-9:]: fl(v) for s, v in cap['jo_s'].items()}, 'av', {s[-9:]: fl(v) for s, v in cap['jo_av'].items()})
        for m in M:
            v = BHN[t][m]; print('    ', m[:10], 'pakai', fl(v['pakai']), 'target', fl(v['target']), 'beli', fl(v['beli']), 'avg', fl(v['avg'], 2), 'ev', rnd(v['ev']))
        for p in P:
            v = HSL[t][p]; print('    ', p[:18], 'prod', fl(v['prod']), 'jual', fl(v['jual']), 'akhir', fl(v['akhir']), 'avg', fl(v['avg'], 2), 'hpp', rnd(v['hpp']), 'ev', rnd(v['ev']))
        print(' neto_c', {c[:8]: rnd(v) for c, v in x['neto_c'].items()}, 'afkir', rnd(x['afkir']))
        print(' SDM', {k: rnd(SD[t][k]['tot']) for k in K}, 'harian', rnd(SD[t]['LANGSUNG']['harian']), 'borong', rnd(SD[t]['LANGSUNG']['borong']))
        print(' pend', rnd(x['pend']), 'hpp', rnd(x['hpp']), '(produk', rnd(x['hpp_p']), 'idle', rnd(x['idle']), 'mati', rnd(x['kematian']),
              'susut', rnd(x['susut']), ') bj', rnd(x['bj']), 'bu', rnd(x['bu']), 'lain', rnd(x['lain']), 'ebit', rnd(x['ebit']), 'keu', rnd(x['keu']),
              'lsp', rnd(x['lsp']), 'pph', rnd(x['pph']), 'lb', rnd(x['lb']))
        print(' kas', rnd(x['kas']), 'op', rnd(x['op']), 'kas_pre', rnd(x['kas_pre']), 'rv', rnd(x['rv']), 'rk', rnd(x['rk']), 'ppn', rnd(x['ppn_akhir']),
              'pph_akhir', rnd(x['pph_akhir']), 'ub', rnd(x['ub']), 'ul', rnd(x['ul']), 'aset', rnd(x['aset']))
    print('saldo laba awal', O['saldo_laba'], 'aset awal', OPEN['aset'])
    chk = periksa()
    bad = [(t, n, float(v)) for t, n, v in chk if v != 0]
    print('periksa:', len(chk), 'butir; selisih tidak nol =', bad)
