# Hitung tangan KUNCI OPS-41 (penyusun skenario), langsung dari KEBIJAKAN.md OPS-41.
# Tidak membaca registry/mesin. Presisi penuh (Fraction); pembulatan hanya saat menulis kunci.
# Lapis umum (SDM, aset, sewa, pendanaan, pajak, modal kerja, laporan) disesuaikan dari skenario_ops31/hitung.py
# dengan membaca ulang setiap K-nn bertanda dagger; bagian B-E (armada, hari sewa, pendapatan, biaya operasi,
# aset kelolaan engine, pool, upah awak) ditulis baru dari KEBIJAKAN OPS-41.
import csv, os
from fractions import Fraction as F

OUT = os.environ.get('OPS41_OUT', '/home/claude/backtest/OPS-41')   # folder uji coba boleh diberikan lewat OPS41_OUT
MAS = OUT + '/masukan'

T = ['2027-01', '2027-02', '2027-03']
DAYS = {'2027-01': 31, '2027-02': 28, '2027-03': 31}
LIBUR = {'2027-01': 5, '2027-02': 4, '2027-03': 5}
MP, MV, BP = 'mobil penumpang', 'minibus dan van', 'bus pariwisata'
KK, SH, SS, SK = 'kontrak korporat', 'sewa harian', 'sewa dengan sopir', 'shuttle karyawan'
V = [MP, MV, BP]
C = [KK, SH, SS, SK]
BBM, BAN, OLI = 'bahan bakar', 'ban', 'pelumas'
M = [BBM, BAN, OLI]
KELOMPOK = {BBM: 'BBM', BAN: 'PERAWATAN', OLI: 'PERAWATAN'}
G = ['sdm tidak langsung', 'staf armada', 'penyusutan armada', 'asuransi armada', 'izin dan uji berkala',
     'pemeliharaan pool', 'telematika', 'utilitas pool', 'rumah tangga pool']
K = ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK', 'JUAL', 'UMUM']
A = ['armada lama mobil penumpang', 'armada lama minibus dan van', 'armada lama bus pariwisata',
     'peralatan bengkel baru', 'kendaraan pemasaran', 'peralatan kantor']
FAS = ['kredit investasi', 'rekening koran']
DEPT = ['keuangan', 'SDM dan umum']
SEWA = 'lahan pool'

# ------------------------------------------------------------------ MASUKAN
# B. armada (K-10, K-11)
UNIT0 = {MP: 120, MV: 60, BP: 24}                                 # unit armada 31 Des 2026
BELI_UNIT = {(MP, '2027-01'): 12, (MV, '2027-02'): 2}              # unit baru dibeli
UMUR_LEPAS = {MP: 60, MV: 72, BP: 120}                            # bulan
KM_LEPAS = {MP: 150000, MV: 300000, BP: 600000}
KM_ODO = {MP: 3000, MV: 3000, BP: 4000}                           # km odometer per unit per bulan
HARI_SERVIS = {MP: 1, MV: 2, BP: 2}
LIBUR_OPERASI = {MP: 4, MV: 2, BP: 3}
SOPIR = {MP: F('0.3'), MV: F('0.8'), BP: 2}
LAYANAN_HARI = {MP: 1, MV: 1, BP: 1}
KURSI = {MP: 5, MV: 14, BP: 40}
# volume (K-12)
CADANGAN = {MP: F('0.05'), MV: F('0.10')}
PORSI_UNIT = {(MP, KK): F('0.50'), (MP, SH): F('0.25'), (MP, SS): F('0.15'),
              (MV, KK): F('0.30'), (MV, SH): F('0.10'), (MV, SS): F('0.20'), (MV, SK): F('0.40'),
              (BP, SS): F('0.60'), (BP, SK): F('0.30')}
DURASI = {KK: 12, SH: F('0.25'), SS: F('0.5'), SK: 24}            # bulan
JEDA = {KK: 6, SH: 2, SS: 3}                                      # hari menganggur antarsewa
SUBKON = {(MV, SK): F('0.20'), (BP, SS): F('0.10')}
# tarif (K-13..K-15)
TARIF_BULAN = {(MP, KK): 9800000, (MV, KK): 14800000, (MV, SK): 17000000, (BP, SK): 51000000}
TARIF_HARI = {(MP, SH): 480000, (MP, SS): 690000, (MV, SH): 740000, (MV, SS): 1000000, (BP, SS): 3500000}
TAMBAHAN = {(MP, SS): 40000, (MV, SS): 50000, (BP, SS): 150000}
JAM_LEWAT = {(MP, SH): F('0.5'), (BP, SS): 1}
TARIF_LEWAT = {(MP, SH): 40000, (BP, SS): 150000}
DISKON = {(MP, KK): F('0.05'), (MV, KK): F('0.04')}
KLAIM = {(MP, KK): F('0.01'), (MV, SK): F('0.005')}
BEBAN_JUAL_LAIN = {SH: [6000000, 6000000, 7500000], SS: [4000000, 0, 4000000]}
# C. biaya operasi (K-20..K-27)
KM_HARI = {(MP, KK): 80, (MP, SH): 100, (MP, SS): 150, (MV, KK): 90, (MV, SH): 110, (MV, SS): 160, (MV, SK): 120,
           (BP, SS): 220, (BP, SK): 100}
PORSI_BBM = {KK: F('0.3'), SS: 1, SK: 1}                          # sewa harian nol: penyewa menanggung BBM
KOSONG = {MP: F('0.05'), MV: F('0.08'), BP: F('0.12')}
LITER_KM = {MP: F('0.08'), MV: F('0.11'), BP: F('0.28')}
STANDAR = {(MP, BAN): F('0.0001'), (MV, BAN): F('0.0001'), (BP, BAN): F('0.00015'),
           (MP, OLI): F('0.0005'), (MV, OLI): F('0.0007'), (BP, OLI): F('0.002')}
SELISIH = {BBM: F('0.03'), OLI: F('0.02')}
HARGA_BBM = [10000, 10000, 10400]
HARGA_LOKAL = {BAN: [1200000, 1200000, 1200000], OLI: [60000, 62000, 62000]}
PORSI_ENERGI = {BBM: 1}
DIO = {BBM: 5, BAN: 30, OLI: 20}
UJ_HARI = {(MP, SS): 60000, (MV, SS): 75000, (MV, SK): 50000, (BP, SS): 250000, (BP, SK): 100000}
RUTE = {(MV, SK): 10000, (BP, SS): 50000}
PENUMPANG = {(MP, KK): 2, (MP, SH): 3, (MP, SS): 3, (MV, KK): 8, (MV, SH): 9, (MV, SS): 10, (MV, SK): 16,
             (BP, SS): 30, (BP, SK): 32}
TARIF_TANGANI = {(MV, SK): 1500, (BP, SS): 2000, (BP, SK): 1500}
HARI_KASBON = 3
TARIF_VENDOR = {(MV, SK): 550000, (BP, SS): 2800000}
SERVIS_KM = {MP: 150, MV: 200, BP: 400}
SERVIS_UNIT = {MP: 300000, MV: 400000, BP: 1000000}
KERUSAKAN = {(MP, '2027-01'): 30000000, (BP, '2027-02'): 45000000, (MP, '2027-03'): 18000000, (MV, '2027-03'): 12000000}
KLAIM_PULIH = {MP: F('0.6'), MV: F('0.5'), BP: F('0.8')}
HARI_KLAIM = 20
# D. aset kelolaan engine (K-28, K-28a, K-28b)
DOCK_BAYAR = {(MP, '2027-01'): 36000000, (BP, '2027-02'): 120000000}
DOCK_INTERVAL = {MP: 12, BP: 24}
DOCK_SISA = {MV: F('2.5'), BP: 16}
DOCK0 = {MP: 0, MV: 36000000, BP: 240000000}
HARGA_BELI_UNIT = {MP: 280000000, MV: 450000000}
UMUR_EKONOMIS = {MP: 60, MV: 72}
UNIT_SISA_UMUR = {MP: 48}
KELOLA0 = {MP: 10, MV: 0, BP: 0}
NB0 = {MP: 2400000000, MV: 0, BP: 0}
LEPAS_KELOLA = {(MP, '2027-02'): 2, (BP, '2027-03'): 1}
HARGA_JUAL_LEPAS = {MP: 200000000, BP: 900000000}
# E. upah awak dan pool (K-29..K-33, K-52)
JAM_ORANG = {(BP, SS): 2, (BP, SK): 1}
PREMI_AWAK = {(MP, SS): 50000, (MV, SS): 60000, (MV, SK): 40000, (BP, SS): 100000}
TARIF_JAM = 20000
PREMI_UNIT = {MP: 6000000, MV: 9000000, BP: 24000000}
POOL_DASAR = {'izin dan uji berkala': 30000000, 'pemeliharaan pool': 40000000, 'telematika': 12000000,
              'utilitas pool': 15000000, 'rumah tangga pool': 8000000}
POOL_ID = {'izin dan uji berkala': 'L2.E6.POOL_IZIN_DASAR', 'pemeliharaan pool': 'L2.E6.POOL_BENGKEL_DASAR',
           'telematika': 'L2.E6.POOL_TELEMATIKA_DASAR', 'utilitas pool': 'L2.E6.POOL_UTILITAS_DASAR',
           'rumah tangga pool': 'L2.E6.POOL_RT_DASAR'}
POOL_TARIF = {'pemeliharaan pool': [5000, 5000, 5000], 'utilitas pool': [2000, 2000, 0]}   # Rp per unit-hari siap; utilitas Maret kosong
POOL_TARIF_ID = {'pemeliharaan pool': 'L2.E6.POOL_BENGKEL_TARIF', 'utilitas pool': 'L2.E6.POOL_UTILITAS_TARIF'}
POOL_VAR = {'sdm tidak langsung': F('0.2'), 'pemeliharaan pool': F('0.4'), 'utilitas pool': F('0.5')}
POOL_BASIS = {'sdm tidak langsung': 'orang', 'staf armada': 'orang', 'penyusutan armada': 'unit', 'asuransi armada': 'unit',
              'izin dan uji berkala': 'unit', 'pemeliharaan pool': 'unit', 'telematika': 'unit', 'utilitas pool': 'unit',
              'rumah tangga pool': 'orang'}
KAPN = F('0.84')

# lapis umum
INFL = [F('0.004'), F('0.006'), F('0.005')]
NAIK_UPAH = [F('0.05'), 0, 0]
HC = {'LANGSUNG': 120, 'TIDAK_LANGSUNG': 6, 'STAF_PABRIK': 9, 'JUAL': 9, 'UMUM': 12}
GP = {'LANGSUNG': 4000000, 'TIDAK_LANGSUNG': 4500000, 'STAF_PABRIK': 7000000, 'JUAL': 5000000, 'UMUM': 8000000}
TJ = {'LANGSUNG': 500000, 'TIDAK_LANGSUNG': 500000, 'STAF_PABRIK': 1000000, 'JUAL': 500000, 'UMUM': 2000000}
LEMBUR = {'LANGSUNG': F('0.10'), 'TIDAK_LANGSUNG': F('0.05')}
FTHR = {k: 1 for k in K}; BULAN_THR = 3
FBON = {'LANGSUNG': F('0.5'), 'TIDAK_LANGSUNG': F('0.5'), 'STAF_PABRIK': 1, 'JUAL': 1, 'UMUM': 1}; BULAN_BONUS = 2
TKES, BKES = F('0.04'), 12000000
TJHT, TJKK, TJKM = F('0.037'), F('0.0054'), F('0.003')
TJP, BJP = F('0.02'), 10000000
HBG, HBB, HAKR = 5, 10, 5
IMBAL = 12000000
PESANGON = {'2027-02': 30000000}
UKUR_ULANG = {'2027-03': 15000000}

GA = {('L1.10.SEWA_KANTOR_DASAR', 'keuangan'): 20000000, ('L1.10.UTIL_KANTOR_DASAR', 'SDM dan umum'): 6000000,
      ('L1.10.KOMUNIKASI_DASAR', 'SDM dan umum'): 4000000, ('L1.10.ATK_DASAR', 'SDM dan umum'): 2500000,
      ('L1.10.PROFESIONAL_DASAR', 'keuangan'): 15000000, ('L1.10.TI_DASAR', 'keuangan'): 9000000,
      ('L1.10.TI_DASAR', 'SDM dan umum'): 3000000, ('L1.10.BANK_DASAR', 'keuangan'): 1500000}
BIAYA_BERSAMA, PORSI_ENTITAS = 20000000, F('0.25')
PROMOSI = 30000000
LISTING = {SH: 5000000}
KIRIM_UNIT = {SH: 10000}
KOMISI_PCT = {SH: F('0.03'), SS: F('0.02')}
CKPN_PCT = {KK: F('0.01'), SS: F('0.005')}
DSO = {KK: 30, SH: 2, SS: 7, SK: 30}
DPO_B, DPO_L = 14, 20
UM_PELANGGAN = {SH: [18000000, 22000000, 16000000]}
UM_PEMASOK = [25000000, 25000000, 15000000]

AS = {  # tujuan, umur, nilai sisa, tgl, harga awal, akum awal
    'armada lama mobil penumpang': ('PABRIK', 96, 7920000000, '2024-01', 26400000000, 6930000000),
    'armada lama minibus dan van': ('PABRIK', 120, 6840000000, '2023-07', 22800000000, 5586000000),
    'armada lama bus pariwisata': ('PABRIK', 144, 6720000000, '2022-01', 33600000000, 11200000000),
    'peralatan bengkel baru': ('PABRIK', 60, 24000000, None, 0, 0),
    'kendaraan pemasaran': ('JUAL', 96, 48000000, '2023-01', 240000000, 96000000),
    'peralatan kantor': ('UMUM', 36, 0, '2025-07', 36000000, 18000000)}
CAPEX = {('peralatan bengkel baru', '2027-01'): 84000000, ('peralatan bengkel baru', '2027-02'): 180000000}
SIAP = {'peralatan bengkel baru': '2027-02'}
LEPAS = {'kendaraan pemasaran': '2027-03'}
HASIL = {('kendaraan pemasaran', '2027-03'): 150000000}

SEWA_TUJUAN, SEWA_MULAI, SEWA_MASA, SEWA_BAYAR, SEWA_DISK = 'PABRIK', '2027-02', 36, 25000000, F('0.12')
PREPAID_BAYAR = {'2027-01': 24000000}; MASA_MANFAAT = 12; SISA_MASA_AWAL = 2
PROVISI_BEBAN = {'2027-01': 3000000, '2027-02': 40000000, '2027-03': 3000000}
PROVISI_PAKAI = {'2027-03': 5000000}

BUNGA = {'kredit investasi': F('0.10'), 'rekening koran': F('0.12')}
CAIR = {'2027-01': 1500000000}
ANGSURAN = {'2027-01': 100000000, '2027-02': 100000000, '2027-03': 125000000}
PLAFON = 1200000000
KAS_MIN = 1000000000

TPPN, PKENA, PMASUK = F('0.11'), {KK: F(1), SH: F(1), SS: F(1), SK: F('0.9')}, F('0.9')
TPPH, KOREKSI, PPH25 = F('0.22'), 5000000, 30000000
RUGI_FISKAL_AWAL = 60000000
BAYAR_PPH29 = {'2027-03': 25000000}
PT_SALDO = [6000000, 2000000, -3000000]
LAIN_LAIN = {'2027-02': 2000000}
PDPT_BUNGA = 1500000
DIVIDEN = {'2027-03': 600000000}
SETOR_MODAL = {'2027-02': 1500000000}

# saldo awal 31 Des 2026
O = dict(
    kas=1500000000,
    piutang={KK: 790000000, SH: 28000000, SS: 470000000, SK: 760000000},
    ckpn={KK: 7900000, SH: 0, SS: 2350000, SK: 0},
    stok={BBM: 9000, BAN: 40, OLI: 250},
    hrg={BBM: 9800, BAN: 1150000, OLI: 58000},
    kasbon=16000000, piut_klaim=12000000,
    um_pelanggan={KK: 0, SH: 15000000, SS: 0, SK: 0},
    um_pemasok=20000000,
    pinjaman={'kredit investasi': 9000000000, 'rekening koran': 500000000},
    prepaid=6000000, akrual=150000000, utang_bahan=300000000, utang_lain=700000000,
    gaji={'LANGSUNG': 118000000, 'TIDAK_LANGSUNG': 5000000, 'STAF_PABRIK': 13000000, 'JUAL': 7000000, 'UMUM': 16000000},
    bpjs={'LANGSUNG': 18000000, 'TIDAK_LANGSUNG': 1000000, 'STAF_PABRIK': 2600000, 'JUAL': 1400000, 'UMUM': 3000000},
    imbalan=400000000, provisi=20000000, ppn=120000000, pph=25000000, pt=10000000, modal=40000000000, akum_oci=0)
O['thr'] = {k: F(HC[k] * (GP[k] + TJ[k]) * FTHR[k] * 9, 12) for k in K}      # akrual Apr-Des 2026, upah lama
O['bonus'] = {k: F(HC[k] * (GP[k] + TJ[k]) * FBON[k] * 10, 12) for k in K}   # akrual Mar-Des 2026, upah lama
O['pers'] = {m: O['stok'][m] * O['hrg'][m] for m in M}

# ------------------------------------------------------------------ util
def fmt(x, d=2):
    x = F(x)
    s = f"{float(x):,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())
def nxt_i(i): return i + 1 if i < len(T) - 1 else i      # K-03
def mi(ym):
    y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
VC = [(v, c) for v in V for c in C]

# ------------------------------------------------------------------ indeks (K-07)
IINF, IUPAH = {}, {}
a, b = F(1), F(1)
for i, t in enumerate(T):
    a *= (1 + INFL[i]); b *= (1 + NAIK_UPAH[i]); IINF[t] = a; IUPAH[t] = b

# ------------------------------------------------------------------ armada (K-10, K-11)
FL = {t: {} for t in T}
for v in V:
    akhir = F(UNIT0[v])
    umur_km = F(KM_LEPAS[v], KM_ODO[v])
    umur = min(F(UMUR_LEPAS[v]), umur_km)
    for t in T:
        hk = DAYS[t] - LIBUR[t]
        sedia = akhir
        beli = F(BELI_UNIT.get((v, t), 0))
        keluar = sedia / umur
        akhir = sedia + beli - keluar
        hs = hk + LIBUR_OPERASI[v] - HARI_SERVIS[v]
        awak = sedia * SOPIR[v]
        FL[t][v] = dict(hk=hk, sedia=sedia, beli=beli, umur_km=umur_km, umur=umur, keluar=keluar, akhir=akhir, hs=hs,
                        uhs=sedia * hs, awak=awak, ohs=awak * hs)

# ------------------------------------------------------------------ volume dan pendapatan (K-12..K-16)
REV = {t: {} for t in T}
for t in T:
    D = DAYS[t]
    for (v, c) in VC:
        dapat = FL[t][v]['sedia'] * (1 - CADANGAN.get(v, 0))
        usewa = dapat * PORSI_UNIT.get((v, c), 0)
        ph = 1 - F(JEDA.get(c, 0)) / (F(DURASI[c]) * D)
        hsewa = usewa * D * ph
        vol = hsewa                                                    # skenario volume kosong
        sub = vol * SUBKON.get((v, c), 0); sendiri = vol - sub
        if (v, c) in TARIF_HARI: tarif = F(TARIF_HARI[(v, c)])
        else: tarif = F(TARIF_BULAN.get((v, c), 0), D)
        kot = vol * tarif
        tamb = vol * TAMBAHAN.get((v, c), 0)
        lewat = vol * JAM_LEWAT.get((v, c), 0) * TARIF_LEWAT.get((v, c), 0)
        pot = kot * DISKON.get((v, c), 0)
        klaim = kot * KLAIM.get((v, c), 0)
        REV[t][(v, c)] = dict(dapat=dapat, usewa=usewa, ph=ph, hsewa=hsewa, vol=vol, sub=sub, sendiri=sendiri, tarif=tarif,
                              kot=kot, tamb=tamb, lewat=lewat, pot=pot, klaim=klaim, neto=kot + tamb + lewat - pot - klaim)
NETO_C = {t: {c: sum(REV[t][(v, c)]['neto'] for v in V) for c in C} for t in T}
VOL_C = {t: {c: sum(REV[t][(v, c)]['vol'] for v in V) for c in C} for t in T}
SENDIRI_V = {t: {v: sum(REV[t][(v, c)]['sendiri'] for c in C) for v in V} for t in T}

# ------------------------------------------------------------------ km dan pemakaian input (K-20, K-21)
OPS = {t: {} for t in T}
for t in T:
    for v in V:
        kmd = {c: F(KM_HARI.get((v, c), 0)) * PORSI_BBM.get(c, 0) for c in C}
        muat = sum(REV[t][(v, c)]['sendiri'] * kmd[c] for c in C)
        total = muat / (1 - KOSONG[v])
        std = {BBM: LITER_KM[v], BAN: STANDAR[(v, BAN)], OLI: STANDAR[(v, OLI)]}
        pstd = {m: total * std[m] for m in M}
        pakai = {m: pstd[m] * (1 + SELISIH.get(m, 0)) for m in M}
        OPS[t][v] = dict(kmd=kmd, muat=muat, total=total, std=std, pstd=pstd, pakai=pakai)
PAKAI_M = {t: {m: sum(OPS[t][v]['pakai'][m] for v in V) for m in M} for t in T}

# ------------------------------------------------------------------ pembelian dan persediaan input (K-22, K-23)
INV = {t: {} for t in T}
for m in M:
    su, sv = F(O['stok'][m]), F(O['pers'][m])
    for i, t in enumerate(T):
        harga = F(HARGA_BBM[i]) if m == BBM else F(HARGA_LOKAL[m][i])       # skenario bahan/energi kosong
        pakai = PAKAI_M[t][m]; pakai_n = PAKAI_M[T[nxt_i(i)]][m]
        target = pakai_n * DIO[m] / DAYS[t]
        beli = max(F(0), pakai + target - su)
        akhir = su + beli - pakai
        beli_rp = beli * harga
        avg = (sv + beli_rp) / (su + beli)
        nilai_pakai = pakai * avg
        ev = sv + beli_rp - nilai_pakai
        INV[t][m] = dict(su=su, sv=sv, harga=harga, pakai=pakai, pakai_n=pakai_n, target=target, beli=beli, akhir=akhir,
                         beli_rp=beli_rp, avg=avg, nilai_pakai=nilai_pakai, ev=ev)
        su, sv = akhir, ev

# ------------------------------------------------------------------ biaya operasi per kelas (K-23..K-27)
BO = {t: {} for t in T}
for t in T:
    I = IINF[t]
    for v in V:
        o = OPS[t][v]; fl = FL[t][v]
        b_in = {m: o['pakai'][m] * INV[t][m]['avg'] for m in M}
        bbm = sum(b_in[m] for m in M if KELOMPOK[m] == 'BBM')
        awat = sum(b_in[m] for m in M if KELOMPOK[m] == 'PERAWATAN')
        lain_in = sum(b_in[m] for m in M if KELOMPOK[m] == 'LAIN')
        uj = sum(REV[t][(v, c)]['sendiri'] * UJ_HARI.get((v, c), 0) for c in C) * I
        rute = sum(REV[t][(v, c)]['sendiri'] * RUTE.get((v, c), 0) for c in C) * I
        muatan = {c: min(F(PENUMPANG.get((v, c), 0)), F(KURSI[v])) for c in C}
        tangani = sum(REV[t][(v, c)]['sendiri'] * muatan[c] * TARIF_TANGANI.get((v, c), 0) for c in C) * I
        vendor = sum(REV[t][(v, c)]['sub'] * TARIF_VENDOR.get((v, c), 0) for c in C)
        servis = (o['total'] * SERVIS_KM[v] + fl['sedia'] * SERVIS_UNIT[v]) * I
        rusak = F(KERUSAKAN.get((v, t), 0))
        pulih = rusak * KLAIM_PULIH.get(v, 0)
        BO[t][v] = dict(b_in=b_in, bbm=bbm, awat=awat, lain_in=lain_in, uj=uj, rute=rute, muatan=muatan, tangani=tangani,
                        vendor=vendor, servis=servis, rusak=rusak, pulih=pulih)

# ------------------------------------------------------------------ aset kelolaan engine (K-28, K-28a, K-28b)
EA = {t: {} for t in T}
for v in V:
    dsaldo = F(DOCK0[v]); dbuka = F(DOCK0[v]); dbuka_sisa = dbuka
    nb = F(NB0[v]); uk = F(KELOLA0[v]); ubuka = F(NB0[v]); ubuka_sisa = ubuka
    bruto = F(0); turun = []                       # revisi 10: harga perolehan pembelian yang masih dimiliki; (bulan lepas, bruto dilepas)
    for t in T:
        # K-28 perawatan besar
        bayar = F(DOCK_BAYAR.get((v, t), 0))
        cic_d = [(tb, F(val, DOCK_INTERVAL[v])) for (vv, tb), val in DOCK_BAYAR.items()
                 if vv == v and mi(tb) <= mi(t) < mi(tb) + DOCK_INTERVAL[v]]
        am_baru = sum(x for _, x in cic_d)
        am_buka = min(dbuka / DOCK_SISA[v], dbuka_sisa) if v in DOCK_SISA else F(0)
        d0 = dsaldo; dsisa0 = dbuka_sisa
        dbuka_sisa -= am_buka
        dsaldo = dsaldo + bayar - am_baru - am_buka
        # K-28b pelepasan
        isi = F(LEPAS_KELOLA.get((v, t), 0))
        lepas_u = min(isi, uk)
        nb_unit = nb / uk if uk else F(0)
        nb_lepas = lepas_u * nb_unit
        hasil = lepas_u * HARGA_JUAL_LEPAS.get(v, 0)
        laba = hasil - nb_lepas
        porsi = lepas_u / uk if uk else F(0)                            # porsi unit dilepas (revisi 10)
        bruto0 = bruto; bruto_lepas = porsi * bruto0
        if bruto_lepas: turun.append((t, bruto_lepas))
        # K-28a pembelian dan penyusutan
        ubeli = FL[t][v]['beli']
        beli_rp = ubeli * HARGA_BELI_UNIT.get(v, 0)
        dasar0 = ubuka; ubuka = ubuka * (1 - porsi)                     # dasar turun sebelum cicilan bulan lepas
        cicil_buka = ubuka / UNIT_SISA_UMUR[v] if v in UNIT_SISA_UMUR else F(0)
        batas_a = ubuka_sisa * (1 - porsi); batas_b = nb - nb_lepas
        p_buka = min(cicil_buka, batas_a, batas_b) if v in UNIT_SISA_UMUR else F(0)
        cic_u = [(tb, FL[tb][v]['beli'] * HARGA_BELI_UNIT[v] / UMUR_EKONOMIS[v]) for tb in T
                 if FL[tb][v]['beli'] and mi(tb) <= mi(t) < mi(tb) + UMUR_EKONOMIS[v]]
        cic_turun = [(tl, x / UMUR_EKONOMIS[v]) for tl, x in turun if mi(tl) <= mi(t) < mi(tl) + UMUR_EKONOMIS[v]]
        cicil_baru = sum(x for _, x in cic_u) - sum(x for _, x in cic_turun)
        batas_baru = nb + beli_rp - nb_lepas - p_buka
        p_baru = max(F(0), min(cicil_baru, batas_baru))
        bruto = bruto0 + beli_rp - bruto_lepas
        nb0, uk0, usisa0 = nb, uk, ubuka_sisa
        ubuka_sisa = batas_a - p_buka
        nb = nb + beli_rp - p_buka - p_baru - nb_lepas
        uk = uk + ubeli - lepas_u
        EA[t][v] = dict(d0=d0, bayar=bayar, cic_d=cic_d, am_baru=am_baru, am_buka=am_buka, dsisa0=dsisa0, amort=am_baru + am_buka,
                        dsaldo=dsaldo, isi=isi, lepas_u=lepas_u, nb_unit=nb_unit, nb_lepas=nb_lepas, hasil=hasil, laba=laba,
                        ubeli=ubeli, beli_rp=beli_rp, cicil_buka=cicil_buka, batas_a=batas_a, batas_b=batas_b, p_buka=p_buka,
                        cic_u=cic_u, cicil_baru=cicil_baru, batas_baru=batas_baru, p_baru=p_baru, peny=p_buka + p_baru,
                        nb0=nb0, uk0=uk0, usisa0=usisa0, nb=nb, uk=uk, porsi=porsi, dasar0=dasar0, dasar=ubuka,
                        bruto0=bruto0, bruto_lepas=bruto_lepas, bruto=bruto, cic_turun=cic_turun, usisa=ubuka_sisa)

# ------------------------------------------------------------------ aset tetap register, sewa, prepaid (K-60..K-65)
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
pre = F(O['prepaid']); pre_sisa = F(O['prepaid'])
for i, t in enumerate(T):
    pembagi = SISA_MASA_AWAL if SISA_MASA_AWAL else MASA_MANFAAT          # K-65
    am_awal = min(F(O['prepaid'], pembagi), pre_sisa)
    am_baru = F(0)
    for tb, v_ in PREPAID_BAYAR.items():
        if mi(t) >= mi(tb) and mi(t) < mi(tb) + MASA_MANFAAT:
            am_baru += F(v_, MASA_MANFAAT)
    bayar = F(PREPAID_BAYAR.get(t, 0))
    PP[t] = dict(awal=pre, bayar=bayar, am_awal=am_awal, sisa0=pre_sisa, am_baru=am_baru, amort=am_awal + am_baru,
                 akhir=pre + bayar - am_awal - am_baru)
    pre_sisa -= am_awal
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
        jam = harian = premi = F(0)
        if k == 'LANGSUNG':   # K-52
            jam = sum(REV[t][vc]['sendiri'] * JAM_ORANG.get(vc, 0) for vc in VC)
            harian = jam * TARIF_JAM * IUPAH[t]
            premi = sum(REV[t][vc]['sendiri'] * PREMI_AWAK.get(vc, 0) for vc in VC) * IUPAH[t]
        upah_hb = harian + premi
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
        SD[t][k] = dict(hc=F(HC[k]), dasar=dasar, gaji=gaji, jam=jam, harian=harian, premi=premi, upah_hb=upah_hb, thr=thr, bon=bon,
                        kes=kes, jht=jht, jkk=jkk, jkm=jkm, jp=jp, bpjs=bpjs, tot=tot, ug=ug, ub=ub, thr_aw=thr_aw,
                        thr_bayar=thr_bayar, thr_ak=thr_b[k], bon_aw=bon_aw, bon_ak=bon_b[k], bon_bayar=bon_bayar)

# ------------------------------------------------------------------ pool, utilisasi, alokasi, upah awak (K-29..K-33)
CO = {t: {} for t in T}
for i, t in enumerate(T):
    I = IINF[t]
    uhs = {v: FL[t][v]['uhs'] for v in V}; ohs = {v: FL[t][v]['ohs'] for v in V}; awak = {v: FL[t][v]['awak'] for v in V}
    uhs_tot = sum(uhs.values()); ohs_tot = sum(ohs.values()); awak_tot = sum(awak.values())
    asuransi = sum(FL[t][v]['sedia'] * PREMI_UNIT[v] for v in V) / 12 * I
    pool = {'sdm tidak langsung': SD[t]['TIDAK_LANGSUNG']['tot'], 'staf armada': SD[t]['STAF_PABRIK']['tot'],
            'penyusutan armada': peny_tuj(t, 'PABRIK'), 'asuransi armada': asuransi}
    for g_, v_ in POOL_DASAR.items(): pool[g_] = v_ * I                 # skenario energi kosong
    gerak = {g_: POOL_TARIF[g_][i] * uhs_tot * I for g_ in POOL_TARIF}  # K-29a
    gerak_tot = sum(gerak.values())
    ovh_gerak = {v: (gerak_tot * uhs[v] / uhs_tot if uhs_tot else F(0)) for v in V}
    terpakai = {v: SENDIRI_V[t][v] / LAYANAN_HARI[v] for v in V}        # K-31
    util = sum(terpakai.values()) / uhs_tot
    fs = min(F(1), util / KAPN)
    bas = {'orang': ohs, 'unit': uhs}
    var = {g_: pool[g_] * POOL_VAR.get(g_, 0) for g_ in G}
    tet = {g_: pool[g_] - var[g_] for g_ in G}
    serap = {g_: tet[g_] * fs for g_ in G}
    idle = sum(tet[g_] - serap[g_] for g_ in G)
    alok = {v: {g_: (var[g_] + serap[g_]) * bas[POOL_BASIS[g_]][v] / sum(bas[POOL_BASIS[g_]].values()) for g_ in G} for v in V}
    Lg = SD[t]['LANGSUNG']
    for v in V:
        upah = Lg['tot'] * awak[v] / awak_tot                           # K-33
        ovh_alok = sum(alok[v].values())
        ovh = ovh_alok + ovh_gerak[v]
        b = BO[t][v]; e = EA[t][v]
        hpp = (upah + b['bbm'] + b['awat'] + b['lain_in'] + b['servis'] + b['rusak'] + b['uj'] + b['rute'] + b['tangani']
               + b['vendor'] + e['amort'] + e['peny'] + ovh)            # K-37
        CO[t][v] = dict(upah=upah, alok=alok[v], ovh_alok=ovh_alok, ovh_gerak=ovh_gerak[v], ovh=ovh, hpp=hpp,
                        terpakai=terpakai[v])
    CO[t]['_'] = dict(pool=pool, gerak=gerak, gerak_tot=gerak_tot, var=var, tet=tet, serap=serap, idle=idle, uhs_tot=uhs_tot,
                      ohs_tot=ohs_tot, awak_tot=awak_tot, util=util, fs=fs, asuransi=asuransi,
                      terpakai_tot=sum(terpakai.values()))

# ------------------------------------------------------------------ laporan
R = {}
st = dict(kas=F(O['kas']), piut={c: F(O['piutang'][c]) for c in C}, ckpn={c: F(O['ckpn'][c]) for c in C},
          akr=F(O['akrual']), ub=F(O['utang_bahan']), ul=F(O['utang_lain']), imb=F(O['imbalan']), ppn=F(O['ppn']),
          pph=F(O['pph']), ki=F(O['pinjaman']['kredit investasi']), rk=F(O['pinjaman']['rekening koran']),
          modal=F(O['modal']), ug={k: F(O['gaji'][k]) for k in K}, ubp={k: F(O['bpjs'][k]) for k in K},
          lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0), prov=F(O['provisi']), pt=F(O['pt']), oci=F(O['akum_oci']),
          ump={c: F(O['um_pelanggan'][c]) for c in C}, umpk=F(O['um_pemasok']), kasbon=F(O['kasbon']),
          pklaim=F(O['piut_klaim']))

def bs_open():
    piut = sum(O['piutang'].values()); ck = sum(O['ckpn'].values())
    pers = sum(O['pers'].values())
    lain_e = O['kasbon'] + O['piut_klaim']
    mka = piut - ck + pers + lain_e + O['um_pemasok'] + O['prepaid']                     # K-95: tanpa PPN/PPh lebih bayar
    mkl = (O['utang_bahan'] + O['utang_lain'] + sum(O['um_pelanggan'].values()) + O['akrual'] + sum(O['thr'].values())
           + sum(O['gaji'].values()) + sum(O['bpjs'].values()) + sum(O['bonus'].values()) + O['imbalan']
           + O['pph'] + O['ppn'] + O['provisi'])                                          # K-96: saldo bertanda
    fa = sum(AS[a_][4] - AS[a_][5] for a_ in A)
    kelola = sum(DOCK0.values()) + sum(NB0.values())
    aset = O['kas'] + mka + fa + kelola + O['pt']                                         # K-102: pajak tangguhan bertanda
    liab = mkl + sum(O['pinjaman'].values())
    return dict(mka=F(mka), mkl=F(mkl), aset=F(aset), liab=F(liab), pers=F(pers), fa=F(fa), kelola=F(kelola))
OPEN = bs_open()
O['saldo_laba'] = OPEN['aset'] - OPEN['liab'] - O['modal'] - O['akum_oci']
st['sl'] = O['saldo_laba']
prev = dict(mka=OPEN['mka'], mkl=OPEN['mkl'])

for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]
    rev = REV[t]; neto_c = NETO_C[t]; c_ = CO[t]['_']
    pend = sum(neto_c.values())                                              # K-16
    # beban pokok (K-37)
    hpp_kelas = sum(CO[t][v]['hpp'] for v in V); idle = c_['idle']
    hpp = hpp_kelas + idle
    # beban penjualan (K-40..K-44)
    kirim = sum(VOL_C[t][c] * KIRIM_UNIT.get(c, 0) for c in C)
    komisi = sum(neto_c[c] * KOMISI_PCT.get(c, 0) for c in C)
    promosi = PROMOSI * I
    listing = sum(LISTING.get(c, 0) for c in C)
    jual_khusus = sum(F(BEBAN_JUAL_LAIN.get(c, [0, 0, 0])[i]) for c in C)
    piut = {c: neto_c[c] * (1 + PKENA[c] * TPPN) * DSO[c] / D for c in C}
    ckpn = {c: piut[c] * CKPN_PCT.get(c, 0) for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = peny_tuj(t, 'JUAL')
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + jual_khusus
    # beban umum (K-45)
    ga = {k_: v_ * I for k_, v_ in GA.items()}
    ga_tot = sum(ga.values())
    peny_umum = peny_tuj(t, 'UMUM')
    bersama = BIAYA_BERSAMA * PORSI_ENTITAS
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + IMBAL + PP[t]['amort'] + bersama
    # lain-lain, keuangan (K-100)
    laba_lepas = sum(FA[t][a_]['laba'] for a_ in A)
    laba_lepas_unit = sum(EA[t][v]['laba'] for v in V)
    pulih = sum(BO[t][v]['pulih'] for v in V)
    prov_b = F(PROVISI_BEBAN.get(t, 0)); prov_p = F(PROVISI_PAKAI.get(t, 0))
    lain = laba_lepas + LAIN_LAIN.get(t, 0) - prov_b + pulih + laba_lepas_unit
    ebit = pend - hpp - bj - bu + lain
    peny_reg = sum(FA[t][a_]['peny'] for a_ in A)
    amort_dock = sum(EA[t][v]['amort'] for v in V); peny_unit = sum(EA[t][v]['peny'] for v in V)
    peny_tot = peny_reg + LS[t]['peny'] + amort_dock + peny_unit            # K-101
    bunga_ki = st['ki'] * BUNGA['kredit investasi'] / 12
    bunga_rk = st['rk'] * BUNGA['rekening koran'] / 12
    keu = bunga_ki + bunga_rk + LS[t]['bunga'] - PDPT_BUNGA
    lsp = ebit - keu
    # pajak (K-83..K-87)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += KOREKSI
    pkp = st['lsp_ytd'] + st['kor_ytd'] - RUGI_FISKAL_AWAL
    pph_ytd = max(F(0), pkp) * TPPH
    pph = pph_ytd - st['pph_ytd']; pph_ytd0 = st['pph_ytd']; st['pph_ytd'] = pph_ytd
    pt = F(PT_SALDO[i]); b_pt = st['pt'] - pt
    lb = lsp - pph - b_pt
    ukur = F(UKUR_ULANG.get(t, 0)); oci = -ukur
    # PPN (K-80..K-82)
    ppn_k = sum(neto_c[c] * PKENA[c] for c in C) * TPPN
    beli_b = sum(INV[t][m]['beli_rp'] for m in M)
    pool_tunai = sum(c_['pool'][g_] for g_ in G[3:]) + c_['gerak_tot']
    servis = sum(BO[t][v]['servis'] for v in V); uj = sum(BO[t][v]['uj'] for v in V); rute = sum(BO[t][v]['rute'] for v in V)
    tangani = sum(BO[t][v]['tangani'] for v in V); vendor = sum(BO[t][v]['vendor'] for v in V)
    rusak = sum(BO[t][v]['rusak'] for v in V)
    ovh_tunai = pool_tunai + servis + rute + tangani + vendor + rusak   # K-66 revisi 10: uang jalan tunai lewat kasbon
    dasar_lain = ga_tot + ovh_tunai + kirim + promosi + listing + jual_khusus
    capex = sum(FA[t][a_]['capex'] for a_ in A)
    dock_bayar = sum(EA[t][v]['bayar'] for v in V); beli_unit = sum(EA[t][v]['beli_rp'] for v in V)
    ppn_m = (beli_b + dasar_lain + capex + dock_bayar + beli_unit) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph29 = F(BAYAR_PPH29.get(t, 0))
    pph_akhir = st['pph'] + pph - PPH25 - pph29
    # modal kerja (K-90..K-96)
    ub = beli_b * (1 + TPPN * PMASUK) * DPO_B / D
    ul = dasar_lain * (1 + TPPN * PMASUK) * DPO_L / D
    akr = (ga_tot + ovh_tunai) * HAKR / D
    imb = st['imb'] + IMBAL - PESANGON.get(t, 0) + ukur
    prov = st['prov'] + prov_b - prov_p
    pers = sum(INV[t][m]['ev'] for m in M)
    kasbon = uj * HARI_KASBON / D
    pklaim = pulih * HARI_KLAIM / D
    ump = {c: F(UM_PELANGGAN.get(c, [0, 0, 0])[i]) for c in C}; umpk = F(UM_PEMASOK[i])
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    mka = sum(piut.values()) - sum(ckpn.values()) + pers + kasbon + pklaim + umpk + PP[t]['akhir']
    mkl = (ub + ul + sum(ump.values()) + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + prov)
    # arus kas (K-103)
    op = lb + peny_tot + b_pt - laba_lepas - laba_lepas_unit - (mka - prev['mka']) + (mkl - prev['mkl']) - ukur
    hasil = sum(FA[t][a_]['hasil'] for a_ in A); hasil_unit = sum(EA[t][v]['hasil'] for v in V)
    inv = hasil + hasil_unit - capex - dock_bayar - beli_unit
    cair = F(CAIR.get(t, 0)); angs = F(ANGSURAN.get(t, 0)); setor_modal = F(SETOR_MODAL.get(t, 0)); div = F(DIVIDEN.get(t, 0))
    fin0 = cair - angs - LS[t]['pokok'] + setor_modal - div
    kas_pre = st['kas'] + op + inv + fin0
    sisa_plafon = PLAFON - st['rk']
    if kas_pre < KAS_MIN:
        rv = min(KAS_MIN - kas_pre, sisa_plafon)
    else:
        rv = -min(kas_pre - KAS_MIN, st['rk'])
    fin = fin0 + rv
    kas = kas_pre + rv
    # kas metode langsung (pemeriksaan terpisah)
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['upah_hb'] - (SD[t][k]['ug'] - st['ug'][k]) +
                  SD[t][k]['bpjs'] - (SD[t][k]['ub'] - st['ubp'][k]) + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    f_ = 1 + TPPN * PMASUK
    masuk = (sum(neto_c[c] * (1 + PKENA[c] * TPPN) for c in C) - (sum(piut.values()) - sum(st['piut'].values()))
             + (sum(ump.values()) - sum(st['ump'].values()))
             + pulih - (pklaim - st['pklaim'])
             + hasil + hasil_unit + PDPT_BUNGA + LAIN_LAIN.get(t, 0) + cair + setor_modal + max(F(0), rv))
    keluar = (beli_b * f_ - (ub - st['ub']) + dasar_lain * f_ - (ul - st['ul']) - (akr - st['akr'])
              + uj + (kasbon - st['kasbon']) + (umpk - st['umpk'])
              + sdm_kas + komisi + bersama + PESANGON.get(t, 0) + prov_p + PP[t]['bayar']
              + (capex + dock_bayar + beli_unit) * f_ + LS[t]['bayar']
              + bunga_ki + bunga_rk + angs + setor + PPH25 + pph29 + div + max(F(0), -rv))
    kas_langsung = st['kas'] + masuk - keluar
    # neraca (K-102)
    fa_h = sum(FA[t][a_]['h'] for a_ in A); fa_ak = sum(FA[t][a_]['ak'] for a_ in A); adp = sum(FA[t][a_]['adp'] for a_ in A)
    dock_saldo = sum(EA[t][v]['dsaldo'] for v in V); nb_unit = sum(EA[t][v]['nb'] for v in V)
    kelola = dock_saldo + nb_unit
    ki = st['ki'] + cair - angs; rk = st['rk'] + rv
    modal = st['modal'] + setor_modal
    sl = st['sl'] + lb - div
    akum_oci = st['oci'] + oci
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + kelola + pt
    liab = mkl + ki + rk + LS[t]['liab']
    ek = modal + sl + akum_oci
    R[t] = dict(rev=rev, neto_c=neto_c, pend=pend, hpp_kelas=hpp_kelas, idle=idle, hpp=hpp, kirim=kirim, komisi=komisi,
                promosi=promosi, listing=listing, jual_khusus=jual_khusus, piut=piut, ckpn=ckpn, ckpn0=sum(st['ckpn'].values()),
                piut0=sum(st['piut'].values()), bck=bck, peny_jual=peny_jual, bj=bj, ga=ga, ga_tot=ga_tot, bersama=bersama,
                peny_umum=peny_umum, bu=bu, laba_lepas=laba_lepas, laba_lepas_unit=laba_lepas_unit, pulih=pulih,
                prov_b=prov_b, prov_p=prov_p, prov=prov, prov0=st['prov'],
                lain=lain, ebit=ebit, peny_reg=peny_reg, amort_dock=amort_dock, peny_unit=peny_unit, peny_tot=peny_tot,
                ebitda=ebit + peny_tot, bunga_ki=bunga_ki, bunga_rk=bunga_rk, keu=keu, lsp=lsp, lsp_ytd=st['lsp_ytd'],
                kor_ytd=st['kor_ytd'], pkp=pkp, pph_ytd=pph_ytd, pph_ytd0=pph_ytd0, pph=pph, pt=pt, pt0=st['pt'], b_pt=b_pt,
                lb=lb, ukur=ukur, oci=oci, akum_oci=akum_oci, ppn_k=ppn_k, beli_b=beli_b, pool_tunai=pool_tunai,
                servis=servis, uj=uj, rute=rute, tangani=tangani, vendor=vendor, rusak=rusak, ovh_tunai=ovh_tunai,
                dasar_lain=dasar_lain, capex=capex, dock_bayar=dock_bayar, beli_unit=beli_unit, ppn_m=ppn_m, setor=setor,
                ppn_awal=st['ppn'], ppn_akhir=ppn_akhir, pph_awal=st['pph'], pph29=pph29, pph_akhir=pph_akhir,
                ub=ub, ul=ul, akr=akr, imb=imb, imb0=st['imb'], pers=pers, kasbon=kasbon, pklaim=pklaim, ump=ump, umpk=umpk,
                thr=thr, bon=bon, ug=ug, ubp=ubp, mka=mka, mkl=mkl, mka0=prev['mka'], mkl0=prev['mkl'], op=op, hasil=hasil,
                hasil_unit=hasil_unit, inv=inv, cair=cair, angs=angs, setor_modal=setor_modal, div=div, fin0=fin0,
                kas_pre=kas_pre, sisa_plafon=sisa_plafon, rv=rv, fin=fin, kas0=st['kas'], kas=kas, kas_langsung=kas_langsung,
                masuk=masuk, keluar=keluar, fa_h=fa_h, fa_ak=fa_ak, adp=adp, dock_saldo=dock_saldo, nb_unit=nb_unit,
                kelola=kelola, ki=ki, rk=rk, modal=modal, sl=sl, sl0=st['sl'], aset=aset,
                liab=liab, ek=ek, rou=LS[t]['rou'], liab_sewa=LS[t]['liab'], prepaid=PP[t]['akhir'], ki0=st['ki'],
                rk0=st['rk'], sdm_kas=sdm_kas)
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, ki=ki, rk=rk, sl=sl,
              ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K}, prov=prov, pt=pt, oci=akum_oci,
              ump=ump, umpk=umpk, kasbon=kasbon, pklaim=pklaim, modal=modal)
    prev = dict(mka=mka, mkl=mkl)

# ------------------------------------------------------------------ pemeriksaan sendiri
def periksa():
    out = []
    for i, t in enumerate(T):
        x = R[t]; c_ = CO[t]['_']
        out.append((t, 'aset - liabilitas - ekuitas', x['aset'] - x['liab'] - x['ek']))
        out.append((t, 'kas tidak langsung - kas langsung', x['kas'] - x['kas_langsung']))
        ppn0 = F(O['ppn']) if i == 0 else R[T[i - 1]]['ppn_akhir']; pph0 = F(O['pph']) if i == 0 else R[T[i - 1]]['pph_akhir']
        out.append((t, 'mutasi saldo PPN', ppn0 + x['ppn_k'] - x['ppn_m'] - x['setor'] - x['ppn_akhir']))
        out.append((t, 'mutasi utang PPh', pph0 + x['pph'] - PPH25 - x['pph29'] - x['pph_akhir']))
        out.append((t, 'kas awal + arus kas bersih - kas akhir', x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']))
        for v in V:
            f = FL[t][v]; e = EA[t][v]
            awal = F(UNIT0[v]) if i == 0 else FL[T[i - 1]][v]['akhir']
            assert 0 <= e['porsi'] <= 1 and e['usisa'] >= 0 and e['bruto'] >= 0
            out.append((t, f'mutasi unit armada {v}', awal + f['beli'] - f['keluar'] - f['akhir']))
            out.append((t, f'mutasi nilai buku unit baru {v}', e['nb0'] + e['beli_rp'] - e['peny'] - e['nb_lepas'] - e['nb']))
            out.append((t, f'mutasi harga perolehan pembelian yang dimiliki {v}', e['bruto0'] + e['beli_rp'] - e['bruto_lepas'] - e['bruto']))
            # hitungan kedua K-28a: tiap rombongan pembelian dan saldo pembuka dikali sisa porsi sesudah tiap pelepasan
            def sisa_porsi(sejak):
                p = F(1)
                for tt in T[sejak:i + 1]: p *= 1 - EA[tt][v]['porsi']
                return p
            alt = F(NB0[v]) * sisa_porsi(0) / UNIT_SISA_UMUR[v] if v in UNIT_SISA_UMUR else F(0)
            alt += sum(EA[T[j]][v]['beli_rp'] * sisa_porsi(j + 1) / UMUR_EKONOMIS[v] for j in range(i + 1) if EA[T[j]][v]['beli_rp'])
            out.append((t, f'penyusutan unit baru = hitungan per rombongan {v}', e['peny'] - alt))
            out.append((t, f'mutasi unit kelolaan {v}', e['uk0'] + e['ubeli'] - e['lepas_u'] - e['uk']))
            out.append((t, f'mutasi perawatan besar {v}', e['d0'] + e['bayar'] - e['amort'] - e['dsaldo']))
            out.append((t, f'laba lepas = hasil - nilai buku {v}', e['hasil'] - e['nb_lepas'] - e['laba']))
            assert e['nb'] >= 0 and e['dsaldo'] >= 0 and f['sedia'] > 0 and f['hs'] > 0 and OPS[t][v]['total'] > 0
            assert sum(REV[t][(v, c)]['hsewa'] for c in C) > 0
        for m in M:
            n = INV[t][m]
            out.append((t, f'mutasi stok {m}', n['su'] + n['beli'] - n['pakai'] - n['akhir']))
            out.append((t, f'saldo Rp = stok akhir x harga rata-rata {m}', n['ev'] - n['akhir'] * n['avg']))
            out.append((t, f'target stok tercapai {m}', n['akhir'] - n['target']))
            out.append((t, f'nilai dipakai = beban per kelas {m}', n['nilai_pakai'] - sum(BO[t][v]['b_in'][m] for v in V)))
            assert n['beli'] > 0, (t, m)
        out.append((t, 'pool dasar - (alokasi + menganggur)',
                    sum(c_['pool'].values()) - sum(CO[t][v]['ovh_alok'] for v in V) - c_['idle']))
        out.append((t, 'bagian bertarif - overhead mengikuti kegiatan', c_['gerak_tot'] - sum(CO[t][v]['ovh_gerak'] for v in V)))
        out.append((t, 'kontrol K-37: overhead kelas + menganggur - (pool + bertarif)',
                    sum(CO[t][v]['ovh'] for v in V) + c_['idle'] - sum(c_['pool'].values()) - c_['gerak_tot']))
        out.append((t, 'SDM langsung - upah awak kelas', SD[t]['LANGSUNG']['tot'] - sum(CO[t][v]['upah'] for v in V)))
        out.append((t, 'volume = sendiri + pihak ketiga', sum(r['vol'] - r['sendiri'] - r['sub'] for r in REV[t].values())))
    return out

if __name__ == '__main__':
    for t in T:
        x = R[t]; c_ = CO[t]['_']
        print('==', t, 'IINF', float(IINF[t]))
        for v in V:
            f = FL[t][v]; e = EA[t][v]
            print('  ', v, 'sedia', float(f['sedia']), 'keluar', round(float(f['keluar']), 4), 'akhir', round(float(f['akhir']), 4),
                  'uhs', float(f['uhs']), 'terpakai', round(float(CO[t][v]['terpakai']), 1), 'km', round(float(OPS[t][v]['total'])),
                  'hpp', rnd(CO[t][v]['hpp']), 'nb', rnd(e['nb']), 'dock', rnd(e['dsaldo']), 'laba', rnd(e['laba']))
        for m in M:
            n = INV[t][m]
            print('  ', m, 'pakai', round(float(n['pakai']), 2), 'target', round(float(n['target']), 2), 'beli', round(float(n['beli']), 2),
                  'avg', round(float(n['avg']), 2), 'ev', rnd(n['ev']))
        print(' util', round(float(c_['util']), 5), 'fs', round(float(c_['fs']), 5), 'idle', rnd(c_['idle']),
              'pool', {g_: rnd(v_) for g_, v_ in c_['pool'].items()}, 'gerak', {g_: rnd(v_) for g_, v_ in c_['gerak'].items()})
        print(' neto', {c: rnd(v_) for c, v_ in x['neto_c'].items()})
        print(' SDM', {k: rnd(SD[t][k]['tot']) for k in K}, 'harian', rnd(SD[t]['LANGSUNG']['harian']), 'premi', rnd(SD[t]['LANGSUNG']['premi']))
        print(' pend', rnd(x['pend']), 'hpp', rnd(x['hpp']), 'bj', rnd(x['bj']), 'bu', rnd(x['bu']), 'lain', rnd(x['lain']),
              'ebit', rnd(x['ebit']), 'keu', rnd(x['keu']), 'lsp', rnd(x['lsp']), 'pph', rnd(x['pph']), 'lb', rnd(x['lb']))
        print(' kas', rnd(x['kas']), 'op', rnd(x['op']), 'inv', rnd(x['inv']), 'fin0', rnd(x['fin0']), 'kas_pre', rnd(x['kas_pre']),
              'rv', rnd(x['rv']), 'rk', rnd(x['rk']), 'ppn', rnd(x['ppn_akhir']), 'pph_akhir', rnd(x['pph_akhir']))
        print(' piut', {c: rnd(v_) for c, v_ in x['piut'].items()}, 'ub', rnd(x['ub']), 'ul', rnd(x['ul']), 'akr', rnd(x['akr']),
              'ug', rnd(x['ug']), 'ubp', rnd(x['ubp']), 'kasbon', rnd(x['kasbon']), 'pklaim', rnd(x['pklaim']),
              'aset', rnd(x['aset']), 'mka', rnd(x['mka']), 'mkl', rnd(x['mkl']))
    print('saldo laba awal', O['saldo_laba'], 'aset awal', OPEN['aset'])
    bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
    print('periksa:', len(periksa()), 'butir; selisih tidak nol =', bad)
