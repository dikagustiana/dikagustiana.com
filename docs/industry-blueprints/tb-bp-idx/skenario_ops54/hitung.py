# Hitung tangan KUNCI OPS-54 (penyusun skenario), langsung dari KEBIJAKAN.md OPS-54.
# Tidak membaca registry/mesin. Presisi penuh (Fraction); pembulatan hanya saat menulis kunci.
# Lapis umum (SDM, aset, sewa, pendanaan, pajak, modal kerja, laporan) disesuaikan dari skenario_ops41/hitung.py
# dengan membaca ulang setiap K-nn bertanda dagger; bagian B-E (penugasan, jam orang, tarif, utilisasi, pendapatan,
# uang muka kontrak dan dasar tagihan, bahan, alat, aset pengembangan, utang gaji engine, pool, upah) ditulis baru.
import csv
from fractions import Fraction as F

OUT = '/home/claude/backtest/OPS-54'
MAS = OUT + '/masukan'

T = ['2027-01', '2027-02', '2027-03']
DAYS = {'2027-01': 31, '2027-02': 28, '2027-03': 31}
LIBUR = {'2027-01': 5, '2027-02': 4, '2027-03': 5}
SK, IT, PT, SS = ('survei kargo', 'inspeksi teknis dan riksa uji keselamatan kerja', 'pengujian tanpa rusak',
                  'sertifikasi sistem')
P = [SK, IT, PT, SS]
KR, SJ = 'kontrak kerangka', 'penugasan sekali jalan'
C = [KR, SJ]
IL, PL = 'inspektur lapangan', 'penyusun laporan dan reviewer'
RR = [IL, PL]
US, KAL, AUL = 'alat ultrasonik', 'kalibrator', 'alat ukur lapangan'
S = [US, KAL, AUL]
BH = 'bahan habis pakai pengujian'
M = [BH]
G = ['upah tidak langsung', 'gaji staf penyelia', 'penyusutan peralatan layanan', 'pemeliharaan dan kalibrasi peralatan',
     'kendaraan operasional', 'akreditasi dan lisensi layanan', 'utilitas operasi', 'asuransi operasi dan tanggung gugat',
     'pelatihan dan sertifikasi personel', 'pemeliharaan fasilitas operasi']
G1, G2, G3, G4, G5, G6, G7, G8, G9, G10 = G
K = ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK', 'JUAL', 'UMUM']
A = ['peralatan uji lama', 'kendaraan operasi', 'peralatan laboratorium baru', 'kendaraan pemasaran', 'peralatan kantor']
FAS = ['kredit investasi', 'rekening koran']
DEPT = ['keuangan', 'SDM dan umum']
SEWA = 'gedung laboratorium'

# ------------------------------------------------------------------ MASUKAN ENGINE E8 / OPS-54
# K-10 tenaga per peran
PORSI_PERAN = {IL: F('0.6'), PL: F('0.4')}
HARIAN_R = {IL: 2}                                   # pekerja harian dan pengganti (orang)
JAM_SHIFT = {IL: 8, PL: 8}
ABSEN = {IL: 2, PL: 1}
LEMBUR_JAM = {IL: 120, PL: 40}
# K-11 alat
UNIT_ALAT = {US: 5, KAL: 2, AUL: 10}
JAM_OP_ALAT = {US: 8, KAL: 6, AUL: 8}
HENTI = {US: F('0.10'), KAL: F('0.05'), AUL: F('0.15')}
# K-12 penugasan
HPP_ = {SK: 2, IT: 1, PT: 3, SS: 4}                  # hari-inspektur per penugasan
PENUGASAN = {(SK, KR): [70, 60, 72], (SK, SJ): [45, 38, 48], (IT, KR): [110, 95, 115], (IT, SJ): [60, 50, 62],
             (PT, KR): [30, 26, 32], (PT, SJ): [15, 12, 16], (SS, KR): [8, 7, 9], (SS, SJ): [5, 4, 5]}
TOLAK = {(SK, SJ): [5, 3, 4], (PT, SJ): [1, 0, 2]}
VTT = {(PT, KR): [6, 4, 6]}                          # hari-inspektur dikerjakan tanpa tagihan
# K-13 tarif
TARIF_HARI = {(SK, KR): 3500000, (SK, SJ): 4000000, (IT, KR): 3000000, (IT, SJ): 3500000,
              (PT, KR): 4500000, (PT, SJ): 5000000, (SS, KR): 6000000, (SS, SJ): 7000000}
JAM_TUNGGU_TAGIH = {SK: F('1.5')}
TARIF_TUNGGU = {(SK, KR): 150000, (SK, SJ): 200000}
# K-14
DISKON = {(IT, KR): F('0.05'), (SS, KR): F('0.03')}
SLA = {(IT, KR): F('0.02'), (PT, SJ): F('0.015')}
# K-15
DINAS_TAGIH = {SK: F('0.6'), PT: F('0.5')}
# K-18
BEBAN_JUAL_LAIN = {SJ: [8000000, 6000000, 9000000]}
# K-19
HARI_BELUM_TAGIH = {KR: 10, SJ: 5}
UM_KONTRAK = {KR: [1200000000, 0, 300000000]}
# K-20
JAM_LAP = {(SK, IL): 8, (IT, IL): 8, (PT, IL): 8, (SS, IL): 7}
JAM_SUS = {(SK, IL): 2, (SK, PL): 4, (IT, IL): 3, (IT, PL): 6, (PT, IL): 4, (PT, PL): 8, (SS, IL): 4, (SS, PL): 12}
JAM_REV = {(SK, PL): 1, (IT, PL): 2, (PT, IL): 1, (PT, PL): 3, (SS, PL): 4}
JAM_REVISI = {IT: 1, PT: 2, SS: 2}
PORSI_JALAN = {SK: F('0.05'), IT: F('0.08'), PT: F('0.05'), SS: F('0.02')}
TUNGGU_TT = {SK: F('0.03')}
QC = {IT: F('0.02'), PT: F('0.03'), SS: F('0.05')}
# K-22 jam alat per hari-inspektur
HARI_ALAT = {(SK, AUL): 2, (IT, KAL): 1, (IT, AUL): 4, (PT, US): 5, (PT, KAL): F('0.5')}
# K-23..K-25 bahan
BAHAN_HARI = {(IT, BH): F('0.5'), (PT, BH): 2}
SELISIH = {BH: F('0.05')}
HARGA_LOKAL = {BH: [150000, 150000, 155000]}
DIO = {BH: 15}
# K-26, K-27
DINAS_PER_HARI = {SK: 1, IT: F('0.5'), PT: 1, SS: F('0.5')}
BIAYA_DINAS_HARI = {SK: 350000, IT: 300000, PT: 400000, SS: 500000}
HARI_UM_DINAS = 7
SUBKON_UNIT = {PT: 250000}
BIAYA_LAIN = {(SS, '2027-02'): 15000000}
# K-28
PORSI_KAPITAL = [F('0.2'), F('0.25'), F('0.2')]
MASA_AMORT = 36
SISA_PENGEMBANGAN = None                              # revisi 10, K-28: kosong = saldo pembuka tidak diamortisasi
# K-29..K-31
POOL_DASAR = {G4: 30000000, G5: 45000000, G6: 25000000, G7: 18000000, G8: 20000000, G9: 15000000, G10: 12000000}
POOL_ID = {G4: 'L2.E8.POOL_PEML_ALAT_DASAR', G5: 'L2.E8.POOL_KENDARAAN_DASAR', G6: 'L2.E8.POOL_LISENSI_DASAR',
           G7: 'L2.E8.POOL_UTIL_OPS_DASAR', G8: 'L2.E8.POOL_ASURANSI_OPS_DASAR', G9: 'L2.E8.POOL_PELATIHAN_DASAR',
           G10: 'L2.E8.POOL_PEML_FASILITAS_DASAR'}
POOL_TARIF = {G4: [8000, 8000, 8000], G5: [5000, 5000, 5000], G7: [3000, 3000, 0]}   # utilitas Maret kosong
POOL_TARIF_ID = {G4: 'L2.E8.POOL_PEML_ALAT_TARIF', G5: 'L2.E8.POOL_KENDARAAN_TARIF', G7: 'L2.E8.POOL_UTIL_OPS_TARIF'}
TARIF_BASIS = {G4: 'alat', G5: 'orang', G7: 'alat'}
POOL_VAR = {G1: F('0.3'), G4: F('0.4'), G5: F('0.5'), G7: F('0.6')}
POOL_BASIS = {G1: 'orang', G2: 'orang', G3: 'alat', G4: 'alat', G5: 'orang', G6: 'unit', G7: 'alat', G8: 'orang',
              G9: 'orang', G10: 'luas'}
KAPN = F('0.85')
LUAS = {SK: 50, IT: 150, PT: 400, SS: 100}

# ------------------------------------------------------------------ lapis umum
INFL = [F('0.004'), F('0.006'), F('0.005')]
NAIK_UPAH = [F('0.06'), 0, 0]
HC = {'LANGSUNG': 60, 'TIDAK_LANGSUNG': 8, 'STAF_PABRIK': 6, 'JUAL': 6, 'UMUM': 10}
GP = {'LANGSUNG': 7000000, 'TIDAK_LANGSUNG': 5500000, 'STAF_PABRIK': 9000000, 'JUAL': 6000000, 'UMUM': 10000000}
TJ = {'LANGSUNG': 1000000, 'TIDAK_LANGSUNG': 500000, 'STAF_PABRIK': 1000000, 'JUAL': 1000000, 'UMUM': 2000000}
LEMBUR = {'LANGSUNG': F('0.10'), 'TIDAK_LANGSUNG': F('0.05')}
TARIF_JAM = 45000
FTHR = {k: 1 for k in K}; BULAN_THR = 3
FBON = {'LANGSUNG': F('0.5'), 'TIDAK_LANGSUNG': F('0.5'), 'STAF_PABRIK': 1, 'JUAL': 1, 'UMUM': 1}; BULAN_BONUS = 2
TKES, BKES = F('0.04'), 12000000
TJHT, TJKK, TJKM = F('0.037'), F('0.0054'), F('0.003')
TJP, BJP = F('0.02'), 10000000
HBG, HBB, HAKR = 5, 10, 5
IMBAL = 9000000
PESANGON = {'2027-02': 25000000}
UKUR_ULANG = {'2027-03': 12000000}

GA = {('L1.10.SEWA_KANTOR_DASAR', 'keuangan'): 18000000, ('L1.10.UTIL_KANTOR_DASAR', 'SDM dan umum'): 5000000,
      ('L1.10.KOMUNIKASI_DASAR', 'SDM dan umum'): 6000000, ('L1.10.ATK_DASAR', 'SDM dan umum'): 3000000,
      ('L1.10.PROFESIONAL_DASAR', 'keuangan'): 12000000, ('L1.10.TI_DASAR', 'keuangan'): 8000000,
      ('L1.10.TI_DASAR', 'SDM dan umum'): 4000000, ('L1.10.BANK_DASAR', 'keuangan'): 1500000}
BIAYA_BERSAMA, PORSI_ENTITAS = 20000000, F('0.25')
PROMOSI = 20000000
LISTING = {SJ: 3000000}
KIRIM_UNIT = {SJ: 25000}
KOMISI_PCT = {SJ: F('0.025')}
CKPN_PCT = {KR: F('0.01'), SJ: F('0.02')}
DSO = {KR: 45, SJ: 30}
DPO_B, DPO_L = 30, 20
UM_PEMASOK = [15000000, 15000000, 10000000]

AS = {  # tujuan, umur, nilai sisa, tgl, harga awal, akum awal
    'peralatan uji lama': ('PABRIK', 96, 0, '2023-01', 4800000000, 2400000000),
    'kendaraan operasi': ('PABRIK', 60, 60000000, '2025-01', 660000000, 240000000),
    'peralatan laboratorium baru': ('PABRIK', 60, 0, None, 0, 0),
    'kendaraan pemasaran': ('JUAL', 96, 48000000, '2023-01', 240000000, 96000000),
    'peralatan kantor': ('UMUM', 36, 0, '2025-07', 36000000, 18000000)}
CAPEX = {('peralatan laboratorium baru', '2027-01'): 300000000, ('peralatan laboratorium baru', '2027-02'): 150000000}
SIAP = {'peralatan laboratorium baru': '2027-02'}
LEPAS = {'kendaraan pemasaran': '2027-03'}
HASIL = {('kendaraan pemasaran', '2027-03'): 150000000}

SEWA_TUJUAN, SEWA_MULAI, SEWA_MASA, SEWA_BAYAR, SEWA_DISK = 'PABRIK', '2027-02', 36, 30000000, F('0.12')
PREPAID_BAYAR = {'2027-01': 36000000}; MASA_MANFAAT = 12; SISA_MASA_AWAL = 3
PROVISI_BEBAN = {'2027-01': 2000000, '2027-02': 2000000, '2027-03': 10000000}
PROVISI_PAKAI = {'2027-02': 4000000}

BUNGA = {'kredit investasi': F('0.10'), 'rekening koran': F('0.12')}
CAIR = {}
ANGSURAN = {'2027-01': 50000000, '2027-02': 50000000, '2027-03': 50000000}
PLAFON = 1000000000
KAS_MIN = 1000000000

TPPN, PKENA, PMASUK = F('0.11'), {KR: F(1), SJ: F('0.9')}, F('0.9')
TPPH, KOREKSI, PPH25 = F('0.22'), 4000000, 40000000
RUGI_FISKAL_AWAL = 50000000
BAYAR_PPH29 = {'2027-03': 20000000}
PT_SALDO = [8000000, 5000000, -2000000]
LAIN_LAIN = {'2027-02': 3000000}
PDPT_BUNGA = 1000000
DIVIDEN = {'2027-03': 400000000}
SETOR_MODAL = {'2027-02': 300000000}

# saldo awal 31 Des 2026
O = dict(
    kas=1800000000,
    piutang={KR: 1600000000, SJ: 900000000},
    ckpn={KR: 16000000, SJ: 18000000},
    stok={BH: 100}, hrg={BH: 140000},
    aset_kontrak={KR: 500000000, SJ: 140000000},
    liab_kontrak={KR: 400000000, SJ: 0},
    um_dinas=35000000, ug_engine=0, pengembangan=180000000,
    um_pemasok=12000000,
    pinjaman={'kredit investasi': 3000000000, 'rekening koran': 300000000},
    prepaid=9000000, akrual=45000000, utang_bahan=60000000, utang_lain=280000000,
    gaji={'LANGSUNG': 85000000, 'TIDAK_LANGSUNG': 7000000, 'STAF_PABRIK': 10000000, 'JUAL': 7000000, 'UMUM': 19000000},
    bpjs={'LANGSUNG': 20000000, 'TIDAK_LANGSUNG': 2000000, 'STAF_PABRIK': 2000000, 'JUAL': 1500000, 'UMUM': 3000000},
    imbalan=300000000, provisi=15000000, ppn=120000000, pph=25000000, pt=10000000, modal=2000000000, akum_oci=0)
O['thr'] = {k: F(HC[k] * (GP[k] + TJ[k]) * FTHR[k] * 9, 12) for k in K}      # akrual Apr-Des 2026, upah lama
O['bonus'] = {k: F(HC[k] * (GP[k] + TJ[k]) * FBON[k] * 10, 12) for k in K}   # akrual Mar-Des 2026, upah lama
# ug_engine: utang gaji engine dihapus di revisi 10 (K-34); disimpan nol hanya karena bagian masukan tulis.py menyebutnya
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
PC = [(p, c) for p in P for c in C]

# ------------------------------------------------------------------ indeks (K-07)
IINF, IUPAH = {}, {}
a, b = F(1), F(1)
for i, t in enumerate(T):
    a *= (1 + INFL[i]); b *= (1 + NAIK_UPAH[i]); IINF[t] = a; IUPAH[t] = b

# ------------------------------------------------------------------ K-20 parameter jam per lini (tidak berubah per bulan)
JU = {(p, r): F(JAM_LAP.get((p, r), 0)) + F(JAM_SUS.get((p, r), 0) + JAM_REV.get((p, r), 0), HPP_[p]) for p in P for r in RR}
SUSREV = {p: sum(F(JAM_SUS.get((p, r), 0) + JAM_REV.get((p, r), 0)) for r in RR) for p in P}
REVP = {p: F(JAM_REVISI.get(p, 0)) / SUSREV[p] for p in P}
TUNGGUP = {p: PORSI_JALAN.get(p, 0) + TUNGGU_TT.get(p, 0) for p in P}
QCP = {p: F(QC.get(p, 0)) for p in P}
JU_P = {p: sum(JU[(p, r)] for r in RR) for p in P}
ALAT_P = {p: sum(F(HARI_ALAT.get((p, s), 0)) for s in S) for p in P}

# ------------------------------------------------------------------ K-10, K-11 tenaga dan alat
TN = {t: {} for t in T}
AL = {t: {} for t in T}
for t in T:
    hk = DAYS[t] - LIBUR[t]
    for r in RR:
        orang = HC['LANGSUNG'] * PORSI_PERAN[r]
        harian = F(HARIAN_R.get(r, 0))
        hadir = hk - ABSEN[r]
        reg = (orang + harian) * JAM_SHIFT[r] * hadir
        kap = reg + LEMBUR_JAM[r]
        jh = harian * JAM_SHIFT[r] * hadir
        TN[t][r] = dict(hk=hk, orang=orang, harian=harian, hadir=hadir, reg=reg, kap=kap, jh=jh)
    for s in S:
        AL[t][s] = UNIT_ALAT[s] * JAM_OP_ALAT[s] * hk * (1 - HENTI[s])

# ------------------------------------------------------------------ K-12..K-16 volume dan pendapatan
REV = {t: {} for t in T}
VP = {t: {} for t in T}
for i, t in enumerate(T):
    for (p, c) in PC:
        pen = F(PENUGASAN.get((p, c), [0, 0, 0])[i])
        minta = pen * HPP_[p]
        tolak_pen = F(TOLAK.get((p, c), [0, 0, 0])[i])
        tolak = tolak_pen * HPP_[p]
        vol = minta - tolak
        vols = vol                                                   # skenario volume kosong
        vtt = F(VTT.get((p, c), [0, 0, 0])[i])
        harga = F(TARIF_HARI.get((p, c), 0)) + JAM_TUNGGU_TAGIH.get(p, 0) * TARIF_TUNGGU.get((p, c), 0)
        hs = harga                                                   # skenario harga kosong
        kot = vols * hs
        disk = kot * DISKON.get((p, c), 0)
        sla = (kot - disk) * SLA.get((p, c), 0)
        neto = kot - disk - sla
        REV[t][(p, c)] = dict(pen=pen, minta=minta, tolak_pen=tolak_pen, tolak=tolak, vol=vol, vols=vols, vtt=vtt, harga=harga,
                              hs=hs, kot=kot, disk=disk, sla=sla, neto=neto)
    for p in P:
        tag = sum(REV[t][(p, c)]['vols'] for c in C)
        tt = sum(REV[t][(p, c)]['vtt'] for c in C)
        VP[t][p] = dict(tag=tag, tt=tt, kerja=tag + tt)
NETO_C = {t: {c: sum(REV[t][(p, c)]['neto'] for p in P) for c in C} for t in T}
VOL_C = {t: {c: sum(REV[t][(p, c)]['vols'] for p in P) for c in C} for t in T}

# ------------------------------------------------------------------ K-21, K-22 jam
JM = {t: {} for t in T}
for t in T:
    per_r = {}
    for r in RR:
        tag = sum(VP[t][p]['tag'] * JU[(p, r)] for p in P)
        tt = sum(VP[t][p]['tt'] * JU[(p, r)] for p in P)
        rv = sum(VP[t][p]['kerja'] * JU[(p, r)] * REVP[p] for p in P)
        mt = sum(VP[t][p]['kerja'] * JU[(p, r)] * QCP[p] for p in P)
        tg = sum(VP[t][p]['kerja'] * JU[(p, r)] * TUNGGUP[p] for p in P)
        butuh = tag + tt + rv + mt + tg
        util = butuh / TN[t][r]['reg']
        per_r[r] = dict(tag=tag, tt=tt, rv=rv, mt=mt, tg=tg, butuh=butuh, util=util)
    penentu = max(RR, key=lambda r: per_r[r]['util'])
    upen = per_r[penentu]['util']
    butuh_tot = sum(per_r[r]['butuh'] for r in RR); kap_tot = sum(TN[t][r]['kap'] for r in RR)
    serap = min(F(1), butuh_tot / kap_tot)
    jo = {p: VP[t][p]['kerja'] * JU_P[p] * (1 + REVP[p] + QCP[p] + TUNGGUP[p]) for p in P}
    ja = {p: VP[t][p]['kerja'] * ALAT_P[p] * (1 + REVP[p]) for p in P}
    JM[t] = dict(r=per_r, penentu=penentu, upen=upen, butuh_tot=butuh_tot, kap_tot=kap_tot, serap=serap, jo=jo, ja=ja,
                 jo_tot=sum(jo.values()), ja_tot=sum(ja.values()), uk_tot=sum(VP[t][p]['kerja'] for p in P),
                 luas_tot=sum(LUAS.values()))

# ------------------------------------------------------------------ K-23..K-25 bahan
PK = {t: {(p, m): VP[t][p]['kerja'] * BAHAN_HARI.get((p, m), 0) * (1 + REVP[p]) * (1 + SELISIH.get(m, 0)) for p in P for m in M}
      for t in T}
PAKAI_M = {t: {m: sum(PK[t][(p, m)] for p in P) for m in M} for t in T}
INV = {t: {} for t in T}
for m in M:
    su, sv = F(O['stok'][m]), F(O['pers'][m])
    for i, t in enumerate(T):
        harga = F(HARGA_LOKAL[m][i])                                   # skenario bahan kosong, tidak diindeks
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
BB = {t: {(p, m): PK[t][(p, m)] * INV[t][m]['avg'] for p in P for m in M} for t in T}

# ------------------------------------------------------------------ K-26, K-27, K-15
DL = {t: {} for t in T}
for t in T:
    I = IINF[t]
    for p in P:
        dinas = VP[t][p]['kerja'] * DINAS_PER_HARI.get(p, 0) * BIAYA_DINAS_HARI.get(p, 0) * I
        # K-15 revisi 10: hanya perjalanan hari-inspektur yang ditagih
        ftag = VP[t][p]['tag'] / VP[t][p]['kerja'] if VP[t][p]['kerja'] else F(0)
        tagih = dinas * DINAS_TAGIH.get(p, 0) * ftag
        sub = VP[t][p]['kerja'] * SUBKON_UNIT.get(p, 0) * I
        lain = F(BIAYA_LAIN.get((p, t), 0))
        DL[t][p] = dict(dinas=dinas, ftag=ftag, tagih=tagih, sub=sub, lain=lain, bahan=sum(BB[t][(p, m)] for m in M))

# ------------------------------------------------------------------ K-19 aset kontrak, uang muka kontrak, dasar tagihan
KT = {t: {} for t in T}
ak_prev = {c: F(O['aset_kontrak'][c]) for c in C}; lk_prev = {c: F(O['liab_kontrak'][c]) for c in C}
for i, t in enumerate(T):
    for c in C:
        neto = NETO_C[t][c]
        ak = neto * HARI_BELUM_TAGIH[c] / DAYS[t]
        um = F(UM_KONTRAK.get(c, [0, 0, 0])[i])
        tersedia = lk_prev[c] + um
        diakui = min(tersedia, neto)
        lk = lk_prev[c] + um - diakui
        tagihan = neto - (ak - ak_prev[c]) - diakui
        KT[t][c] = dict(neto=neto, ak0=ak_prev[c], ak=ak, um=um, lk0=lk_prev[c], tersedia=tersedia, diakui=diakui, lk=lk,
                        tagihan=tagihan, dasar_ppn=tagihan + um)               # K-19 butir 6
        ak_prev[c] = ak; lk_prev[c] = lk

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
        dasar = (GP[k] + TJ[k]) * IUPAH[t]                          # skenario upah kosong
        gaji = HC[k] * dasar * (1 + LEMBUR.get(k, 0))
        jam = harian = F(0)
        if k == 'LANGSUNG':   # K-52
            jam = sum(TN[t][r]['jh'] for r in RR)
            harian = jam * TARIF_JAM * IUPAH[t]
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
        tot = gaji + harian + thr + bon + bpjs
        ug = (gaji + harian) * HBG / DAYS[t]
        ub = bpjs * HBB / DAYS[t]
        SD[t][k] = dict(hc=F(HC[k]), dasar=dasar, gaji=gaji, jam=jam, harian=harian, thr=thr, bon=bon,
                        kes=kes, jht=jht, jkk=jkk, jkm=jkm, jp=jp, bpjs=bpjs, tot=tot, ug=ug, ub=ub, thr_aw=thr_aw,
                        thr_bayar=thr_bayar, thr_ak=thr_b[k], bon_aw=bon_aw, bon_ak=bon_b[k], bon_bayar=bon_bayar)

# ------------------------------------------------------------------ K-28 aset pengembangan
DV = {}
saldo = F(O['pengembangan']); sisa_dev = F(O['pengembangan'])
for i, t in enumerate(T):
    pk = PORSI_KAPITAL[i]
    dasar_k = SD[t]['TIDAK_LANGSUNG']['tot'] + SD[t]['STAF_PABRIK']['tot']
    kap = dasar_k * 1 * pk
    DV[t] = dict(pk=pk, dasar=dasar_k, kap=kap)
for i, t in enumerate(T):
    cic = [(tb, DV[tb]['kap'] / MASA_AMORT) for tb in T if mi(tb) <= mi(t) < mi(tb) + MASA_AMORT]
    am_baru = sum(x for _, x in cic)
    am_awal = min(F(O['pengembangan']) / SISA_PENGEMBANGAN, sisa_dev) if SISA_PENGEMBANGAN else F(0)
    sisa_dev -= am_awal
    amort = am_baru + am_awal
    s0 = saldo
    saldo = saldo + DV[t]['kap'] - amort
    DV[t].update(cic=cic, am_awal=am_awal, amort=amort, s0=s0, saldo=saldo)

# ------------------------------------------------------------------ pool, faktor serap, alokasi, upah, beban pokok (K-29..K-37)
CO = {t: {} for t in T}
for i, t in enumerate(T):
    I = IINF[t]; j = JM[t]; pk = DV[t]['pk']
    pool = {G1: SD[t]['TIDAK_LANGSUNG']['tot'] * 1 * (1 - pk), G2: SD[t]['STAF_PABRIK']['tot'] * 1 * (1 - pk),
            G3: peny_tuj(t, 'PABRIK') * 1}
    for g_, v_ in POOL_DASAR.items(): pool[g_] = v_ * I                 # skenario energi kosong
    btot = {'orang': j['jo_tot'], 'alat': j['ja_tot']}
    gerak = {g_: POOL_TARIF[g_][i] * btot[TARIF_BASIS[g_]] * I for g_ in POOL_TARIF}   # K-29a
    gerak_tot = sum(gerak.values())
    bas = {'orang': j['jo'], 'alat': j['ja'], 'unit': {p: VP[t][p]['kerja'] for p in P}, 'luas': {p: F(LUAS[p]) for p in P}}
    sb = {k_: sum(v_.values()) for k_, v_ in bas.items()}
    ovh_gerak = {p: sum(gerak[g_] * bas[TARIF_BASIS[g_]][p] / sb[TARIF_BASIS[g_]] for g_ in POOL_TARIF) for p in P}
    gerak_p = {(g_, p): gerak[g_] * bas[TARIF_BASIS[g_]][p] / sb[TARIF_BASIS[g_]] for g_ in POOL_TARIF for p in P}
    fs = min(F(1), j['upen'] / KAPN)
    var = {g_: pool[g_] * POOL_VAR.get(g_, 0) for g_ in G}
    tet = {g_: pool[g_] - var[g_] for g_ in G}
    serap = {g_: tet[g_] * fs for g_ in G}
    idle = sum(tet[g_] - serap[g_] for g_ in G)
    alok = {p: {g_: (var[g_] + serap[g_]) * bas[POOL_BASIS[g_]][p] / sb[POOL_BASIS[g_]] for g_ in G} for p in P}
    sdm_l = SD[t]['LANGSUNG']['tot'] * 1
    upah_serap = sdm_l * j['serap']
    bench = sdm_l * (1 - j['serap'])
    for p in P:
        upah = upah_serap * j['jo'][p] / j['jo_tot']
        ovh_alok = sum(alok[p].values())
        ovh = ovh_alok + ovh_gerak[p]
        d = DL[t][p]
        hpp = d['bahan'] + upah + d['dinas'] + d['sub'] + d['lain'] + ovh      # K-37
        CO[t][p] = dict(upah=upah, alok=alok[p], ovh_alok=ovh_alok, ovh_gerak=ovh_gerak[p], ovh=ovh, hpp=hpp)
    CO[t]['_'] = dict(pool=pool, gerak=gerak, gerak_p=gerak_p, gerak_tot=gerak_tot, var=var, tet=tet, serap=serap, idle=idle,
                      fs=fs, sdm_l=sdm_l, upah_serap=upah_serap, bench=bench, sb=sb)

# ------------------------------------------------------------------ laporan
R = {}
st = dict(kas=F(O['kas']), piut={c: F(O['piutang'][c]) for c in C}, ckpn={c: F(O['ckpn'][c]) for c in C},
          akr=F(O['akrual']), ub=F(O['utang_bahan']), ul=F(O['utang_lain']), imb=F(O['imbalan']), ppn=F(O['ppn']),
          pph=F(O['pph']), ki=F(O['pinjaman']['kredit investasi']), rk=F(O['pinjaman']['rekening koran']),
          modal=F(O['modal']), ug={k: F(O['gaji'][k]) for k in K}, ubp={k: F(O['bpjs'][k]) for k in K},
          lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0), prov=F(O['provisi']), pt=F(O['pt']), oci=F(O['akum_oci']),
          umpk=F(O['um_pemasok']), umd=F(O['um_dinas']),
          ak={c: F(O['aset_kontrak'][c]) for c in C}, lk={c: F(O['liab_kontrak'][c]) for c in C})

def bs_open():
    piut = sum(O['piutang'].values()); ck = sum(O['ckpn'].values())
    pers = sum(O['pers'].values())
    lain_e = sum(O['aset_kontrak'].values()) + O['um_dinas']
    mka = piut - ck + pers + lain_e + O['um_pemasok'] + O['prepaid']                     # K-95
    mkl = (O['utang_bahan'] + O['utang_lain'] + O['akrual'] + sum(O['thr'].values())
           + sum(O['gaji'].values()) + sum(O['bpjs'].values()) + sum(O['bonus'].values()) + O['imbalan']
           + O['pph'] + O['ppn'] + O['provisi'] + sum(O['liab_kontrak'].values()))   # K-96
    fa = sum(AS[a_][4] - AS[a_][5] for a_ in A)
    aset = O['kas'] + mka + fa + O['pengembangan'] + O['pt']                               # K-102
    liab = mkl + sum(O['pinjaman'].values())
    return dict(mka=F(mka), mkl=F(mkl), aset=F(aset), liab=F(liab), pers=F(pers), fa=F(fa))
OPEN = bs_open()
O['saldo_laba'] = OPEN['aset'] - OPEN['liab'] - O['modal'] - O['akum_oci']
st['sl'] = O['saldo_laba']
prev = dict(mka=OPEN['mka'], mkl=OPEN['mkl'])

for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]
    rev = REV[t]; neto_c = NETO_C[t]; c_ = CO[t]['_']; kt = KT[t]
    tagih_dinas = sum(DL[t][p]['tagih'] for p in P)
    pend = sum(neto_c.values()) + tagih_dinas                                     # K-16
    # beban pokok (K-37)
    hpp_lini = sum(CO[t][p]['hpp'] for p in P)
    hpp = hpp_lini + c_['idle'] + c_['bench'] + DV[t]['amort']
    # beban penjualan (K-40..K-44)
    kirim = sum(VOL_C[t][c] * KIRIM_UNIT.get(c, 0) for c in C)
    komisi = sum(neto_c[c] * KOMISI_PCT.get(c, 0) for c in C)
    promosi = PROMOSI * I
    listing = sum(LISTING.get(c, 0) for c in C)
    jual_khusus = sum(F(BEBAN_JUAL_LAIN.get(c, [0, 0, 0])[i]) for c in C)
    piut = {c: kt[c]['tagihan'] * (1 + PKENA[c] * TPPN) * DSO[c] / D for c in C}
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
    prov_b = F(PROVISI_BEBAN.get(t, 0)); prov_p = F(PROVISI_PAKAI.get(t, 0))
    lain = laba_lepas + LAIN_LAIN.get(t, 0) - prov_b
    ebit = pend - hpp - bj - bu + lain
    peny_reg = sum(FA[t][a_]['peny'] for a_ in A)
    peny_tot = peny_reg + LS[t]['peny'] + DV[t]['amort']                    # K-101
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
    ppn_k = (sum(kt[c]['dasar_ppn'] * PKENA[c] for c in C) + tagih_dinas) * TPPN
    beli_b = sum(INV[t][m]['beli_rp'] for m in M)
    pool_tunai = sum(c_['pool'][g_] for g_ in G[3:]) + c_['gerak_tot']
    dinas = sum(DL[t][p]['dinas'] for p in P); sub = sum(DL[t][p]['sub'] for p in P); blain = sum(DL[t][p]['lain'] for p in P)
    ovh_tunai = pool_tunai + dinas + sub + blain                             # K-66
    dasar_lain = ga_tot + ovh_tunai + kirim + promosi + listing + jual_khusus
    capex = sum(FA[t][a_]['capex'] for a_ in A)
    ppn_m = (beli_b + dasar_lain + capex) * TPPN * PMASUK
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
    umd = dinas * HARI_UM_DINAS / D
    ak_tot = sum(kt[c]['ak'] for c in C); lk_tot = sum(kt[c]['lk'] for c in C)
    umpk = F(UM_PEMASOK[i])
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    mka = sum(piut.values()) - sum(ckpn.values()) + pers + ak_tot + umd + umpk + PP[t]['akhir']
    mkl = (ub + ul + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + prov + lk_tot)
    # arus kas (K-103)
    op = lb + peny_tot + b_pt - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl']) - ukur
    hasil = sum(FA[t][a_]['hasil'] for a_ in A)
    kapital = DV[t]['kap']
    inv = hasil - capex - kapital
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
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['harian'] - (SD[t][k]['ug'] - st['ug'][k]) +
                  SD[t][k]['bpjs'] - (SD[t][k]['ub'] - st['ubp'][k]) + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    f_ = 1 + TPPN * PMASUK
    masuk = (sum(kt[c]['tagihan'] * (1 + PKENA[c] * TPPN) for c in C) - (sum(piut.values()) - sum(st['piut'].values()))
             + tagih_dinas * (1 + TPPN) + sum(kt[c]['um'] * (1 + PKENA[c] * TPPN) for c in C)
             + hasil + PDPT_BUNGA + LAIN_LAIN.get(t, 0) + cair + setor_modal + max(F(0), rv))
    keluar = (beli_b * f_ - (ub - st['ub']) + dasar_lain * f_ - (ul - st['ul']) - (akr - st['akr'])
              + (umd - st['umd']) + (umpk - st['umpk'])
              + sdm_kas + komisi + bersama + PESANGON.get(t, 0) + prov_p + PP[t]['bayar']
              + capex * f_ + LS[t]['bayar']
              + bunga_ki + bunga_rk + angs + setor + PPH25 + pph29 + div + max(F(0), -rv))
    kas_langsung = st['kas'] + masuk - keluar
    # neraca (K-102)
    fa_h = sum(FA[t][a_]['h'] for a_ in A); fa_ak = sum(FA[t][a_]['ak'] for a_ in A); adp = sum(FA[t][a_]['adp'] for a_ in A)
    pengembangan = DV[t]['saldo']
    ki = st['ki'] + cair - angs; rk = st['rk'] + rv
    modal = st['modal'] + setor_modal
    sl = st['sl'] + lb - div
    akum_oci = st['oci'] + oci
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + pengembangan + pt
    liab = mkl + ki + rk + LS[t]['liab']
    ek = modal + sl + akum_oci
    R[t] = dict(rev=rev, neto_c=neto_c, tagih_dinas=tagih_dinas, pend=pend, hpp_lini=hpp_lini, idle=c_['idle'],
                bench=c_['bench'], amort=DV[t]['amort'], hpp=hpp, kirim=kirim, komisi=komisi,
                promosi=promosi, listing=listing, jual_khusus=jual_khusus, piut=piut, ckpn=ckpn, ckpn0=sum(st['ckpn'].values()),
                piut0=sum(st['piut'].values()), bck=bck, peny_jual=peny_jual, bj=bj, ga=ga, ga_tot=ga_tot, bersama=bersama,
                peny_umum=peny_umum, bu=bu, laba_lepas=laba_lepas,
                prov_b=prov_b, prov_p=prov_p, prov=prov, prov0=st['prov'],
                lain=lain, ebit=ebit, peny_reg=peny_reg, peny_tot=peny_tot,
                ebitda=ebit + peny_tot, bunga_ki=bunga_ki, bunga_rk=bunga_rk, keu=keu, lsp=lsp, lsp_ytd=st['lsp_ytd'],
                kor_ytd=st['kor_ytd'], pkp=pkp, pph_ytd=pph_ytd, pph_ytd0=pph_ytd0, pph=pph, pt=pt, pt0=st['pt'], b_pt=b_pt,
                lb=lb, ukur=ukur, oci=oci, akum_oci=akum_oci, ppn_k=ppn_k, beli_b=beli_b, pool_tunai=pool_tunai,
                dinas=dinas, sub=sub, blain=blain, ovh_tunai=ovh_tunai,
                dasar_lain=dasar_lain, capex=capex, ppn_m=ppn_m, setor=setor,
                ppn_awal=st['ppn'], ppn_akhir=ppn_akhir, pph_awal=st['pph'], pph29=pph29, pph_akhir=pph_akhir,
                ub=ub, ul=ul, akr=akr, imb=imb, imb0=st['imb'], pers=pers, umd=umd, ak_tot=ak_tot, lk_tot=lk_tot,
                umpk=umpk, thr=thr, bon=bon, ug=ug, ubp=ubp, mka=mka, mkl=mkl, mka0=prev['mka'], mkl0=prev['mkl'], op=op,
                hasil=hasil, kapital=kapital, inv=inv, cair=cair, angs=angs, setor_modal=setor_modal, div=div, fin0=fin0,
                kas_pre=kas_pre, sisa_plafon=sisa_plafon, rv=rv, fin=fin, kas0=st['kas'], kas=kas, kas_langsung=kas_langsung,
                masuk=masuk, keluar=keluar, fa_h=fa_h, fa_ak=fa_ak, adp=adp, pengembangan=pengembangan,
                ki=ki, rk=rk, modal=modal, sl=sl, sl0=st['sl'], aset=aset,
                liab=liab, ek=ek, rou=LS[t]['rou'], liab_sewa=LS[t]['liab'], prepaid=PP[t]['akhir'], ki0=st['ki'],
                rk0=st['rk'], sdm_kas=sdm_kas, umd0=st['umd'])
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, ki=ki, rk=rk, sl=sl,
              ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K}, prov=prov, pt=pt, oci=akum_oci,
              umpk=umpk, umd=umd, modal=modal)
    prev = dict(mka=mka, mkl=mkl)

# ------------------------------------------------------------------ pemeriksaan sendiri
def periksa():
    out = []
    for i, t in enumerate(T):
        x = R[t]; c_ = CO[t]['_']; j = JM[t]
        out.append((t, 'aset - liabilitas - ekuitas', x['aset'] - x['liab'] - x['ek']))
        out.append((t, 'kas tidak langsung - kas langsung', x['kas'] - x['kas_langsung']))
        out.append((t, 'kas awal + arus kas bersih - kas akhir', x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']))
        for m in M:
            n = INV[t][m]
            out.append((t, f'mutasi stok {m}', n['su'] + n['beli'] - n['pakai'] - n['akhir']))
            out.append((t, f'mutasi saldo Rp {m}', n['sv'] + n['beli_rp'] - n['nilai_pakai'] - n['ev']))
            out.append((t, f'saldo Rp = stok akhir x harga rata-rata {m}', n['ev'] - n['akhir'] * n['avg']))
            out.append((t, f'nilai dipakai = biaya bahan semua lini {m}', n['nilai_pakai'] - sum(BB[t][(p, m)] for p in P)))
            assert n['beli'] > 0 and n['su'] + n['beli'] > 0, (t, m)
        for c in C:
            k_ = KT[t][c]
            out.append((t, f'mutasi liabilitas kontrak {c}', k_['lk0'] + k_['um'] - k_['diakui'] - k_['lk']))
            out.append((t, f'neto = tagihan + kenaikan aset kontrak + diakui dari uang muka {c}',
                        k_['neto'] - k_['tagihan'] - (k_['ak'] - k_['ak0']) - k_['diakui']))
        out.append((t, 'mutasi saldo PPN', x['ppn_awal'] + x['ppn_k'] - x['ppn_m'] - x['setor'] - x['ppn_akhir']))
        out.append((t, 'mutasi utang PPh', x['pph_awal'] + x['pph'] - PPH25 - x['pph29'] - x['pph_akhir']))
        out.append((t, 'kontrol K-19: jumlah dasar PPN - (neto - kenaikan aset kontrak + kenaikan liabilitas kontrak)',
                    sum(KT[t][c]['dasar_ppn'] - (KT[t][c]['neto'] - KT[t][c]['ak'] + KT[t][c]['ak0'] + KT[t][c]['lk'] - KT[t][c]['lk0']) for c in C)))
        d = DV[t]
        out.append((t, 'mutasi aset pengembangan', d['s0'] + d['kap'] - d['amort'] - d['saldo']))
        out.append((t, 'pool dasar - (alokasi + menganggur)',
                    sum(c_['pool'].values()) - sum(CO[t][p]['ovh_alok'] for p in P) - c_['idle']))
        out.append((t, 'bagian bertarif - overhead mengikuti kegiatan', c_['gerak_tot'] - sum(CO[t][p]['ovh_gerak'] for p in P)))
        out.append((t, 'kontrol K-37: overhead lini + menganggur - (pool + bertarif)',
                    sum(CO[t][p]['ovh'] for p in P) + c_['idle'] - sum(c_['pool'].values()) - c_['gerak_tot']))
        out.append((t, 'kontrol K-37: upah lini + tenaga menganggur - SDM LANGSUNG',
                    sum(CO[t][p]['upah'] for p in P) + c_['bench'] - SD[t]['LANGSUNG']['tot']))
        out.append((t, 'kontrol K-22: jam orang semua lini - jam dibutuhkan semua peran', j['jo_tot'] - j['butuh_tot']))
        out.append((t, 'kontrol K-28: SDM TL + SP - (pool 1 + pool 2 + kapitalisasi)',
                    SD[t]['TIDAK_LANGSUNG']['tot'] + SD[t]['STAF_PABRIK']['tot'] - c_['pool'][G1] - c_['pool'][G2] - d['kap']))
        # pembagi wajib tidak nol
        for r in RR: assert TN[t][r]['reg'] > 0 and TN[t][r]['hadir'] > 0
        assert j['kap_tot'] > 0 and j['jo_tot'] > 0 and j['ja_tot'] > 0 and j['uk_tot'] > 0 and j['luas_tot'] > 0
        for p in P: assert VP[t][p]['tag'] > 0 and HPP_[p] > 0 and SUSREV[p] > 0, (t, p)
        for s in S: assert AL[t][s] > 0
    return out

if __name__ == '__main__':
    for t in T:
        x = R[t]; c_ = CO[t]['_']; j = JM[t]
        print('==', t, 'IINF', float(IINF[t]), 'IUPAH', float(IUPAH[t]))
        for r in RR:
            print('  ', r, 'reg', float(TN[t][r]['reg']), 'kap', float(TN[t][r]['kap']), 'butuh', round(float(j['r'][r]['butuh']), 1),
                  'util', round(float(j['r'][r]['util']), 4))
        print('  penentu', j['penentu'], 'serap', round(float(j['serap']), 4), 'fs', round(float(c_['fs']), 4),
              'idle', rnd(c_['idle']), 'bench', rnd(c_['bench']))
        for p in P:
            print('  ', p[:20], VP[t][p], 'jo', round(float(j['jo'][p]), 1), 'ja', round(float(j['ja'][p]), 1), 'hpp', rnd(CO[t][p]['hpp']))
        for s in S: print('   alat', s, round(float(AL[t][s]), 1))
        for m in M:
            n = INV[t][m]
            print('  ', m, 'pakai', round(float(n['pakai']), 2), 'target', round(float(n['target']), 2), 'beli', round(float(n['beli']), 2),
                  'avg', round(float(n['avg']), 2), 'ev', rnd(n['ev']))
        print(' kontrak', {c: {k_: rnd(v_) for k_, v_ in KT[t][c].items()} for c in C})
        print(' SDM', {k: rnd(SD[t][k]['tot']) for k in K}, 'harian', rnd(SD[t]['LANGSUNG']['harian']), 'kapital', rnd(DV[t]['kap']), 'amort', rnd(DV[t]['amort']))
        print(' pend', rnd(x['pend']), 'hpp', rnd(x['hpp']), 'bj', rnd(x['bj']), 'bu', rnd(x['bu']), 'lain', rnd(x['lain']),
              'ebit', rnd(x['ebit']), 'keu', rnd(x['keu']), 'lsp', rnd(x['lsp']), 'pph', rnd(x['pph']), 'lb', rnd(x['lb']))
        print(' kas', rnd(x['kas']), 'op', rnd(x['op']), 'inv', rnd(x['inv']), 'fin0', rnd(x['fin0']), 'kas_pre', rnd(x['kas_pre']),
              'rv', rnd(x['rv']), 'rk', rnd(x['rk']), 'ppn', rnd(x['ppn_akhir']), 'pph_akhir', rnd(x['pph_akhir']))
        print(' piut', {c: rnd(v_) for c, v_ in x['piut'].items()}, 'umd', rnd(x['umd']), 'aset', rnd(x['aset']), 'mka', rnd(x['mka']), 'mkl', rnd(x['mkl']))
    print('saldo laba awal', O['saldo_laba'], 'aset awal', OPEN['aset'])
    bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
    print('periksa:', len(periksa()), 'butir; selisih tidak nol =', bad)
