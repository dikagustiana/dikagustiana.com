# Hitung tangan KUNCI OPS-46 (penyusun skenario), langsung dari KEBIJAKAN.md OPS-46.
# Tidak membaca registry/mesin. Presisi penuh (Fraction); pembulatan hanya saat menulis kunci.
# Lapis umum (SDM, aset, sewa, pendanaan, pajak, modal kerja, laporan) disesuaikan dari skenario_ops41/hitung.py
# dengan membaca ulang setiap K-nn bertanda dagger; bagian B-E (kontrak, anggaran, progres, pendapatan, termin,
# uang muka, retensi, aset/liabilitas kontrak, material, subkon, sumber daya, pool, upah) ditulis baru.
import csv
from fractions import Fraction as F

OUT = '/home/claude/backtest/OPS-46'
MAS = OUT + '/masukan'

T = ['2027-01', '2027-02', '2027-03']
DAYS = {'2027-01': 31, '2027-02': 28, '2027-03': 31}
LIBUR = {'2027-01': 6, '2027-02': 5, '2027-03': 6}
GD, SJ, MEP, DB = 'gedung dan perumahan', 'sipil jalan dan jembatan', 'MEP dan interior', 'design and build'
RR = [GD, SJ, MEP, DB]
PT, PS, AF, ME, PL = ('persiapan dan tanah', 'pondasi dan struktur', 'arsitektur dan finishing',
                      'mekanikal dan elektrikal', 'pekerjaan luar dan sipil')
II = [PT, PS, AF, ME, PL]
SW, PM, PP_, KU = 'pemilik swasta', 'pemilik pemerintah', 'pengembang properti', 'kontraktor utama pemberi subkon'
C = [SW, PM, PP_, KU]
SEM, BAJ, KAY, BAT, KER, KAB, ASP, CAT = ('semen dan beton siap pakai', 'baja tulangan', 'kayu dan bekisting', 'bata dan blok',
                                          'keramik dan lapisan akhir', 'kabel dan pipa', 'aspal dan agregat', 'cat dan pelapis')
M = [SEM, BAJ, KAY, BAT, KER, KAB, ASP, CAT]
GALI, ANGKAT, PERANCAH, REGU = 'alat gali dan angkut', 'alat angkat', 'perancah dan bekisting', 'regu tukang'
S = [GALI, ANGKAT, PERANCAH, REGU]
G = ['sdm tidak langsung', 'staf proyek', 'penyusutan alat', 'kantor lapangan', 'utilitas lapangan', 'pemeliharaan alat',
     'keselamatan kerja', 'asuransi konstruksi', 'pengamanan lokasi', 'uji mutu']
K = ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK', 'JUAL', 'UMUM']
A = ['alat berat lama', 'perancah baja', 'alat angkat baru', 'kendaraan operasional lapangan', 'kendaraan pemasaran',
     'peralatan kantor']
FAS = ['kredit investasi', 'rekening koran']
DEPT = ['keuangan', 'SDM dan umum']
SEWA = 'gudang dan base camp'

# ------------------------------------------------------------------ MASUKAN (REKAAN)
# B. kontrak dan anggaran (K-10..K-12), sama untuk ketiga bulan
PEMILIK = {GD: PP_, SJ: PM, MEP: KU, DB: SW}
BASIS = {PT: 'BORONG', PS: 'JAM', AF: 'BORONG', ME: 'BULANAN', PL: 'JAM'}
VOL_RAP = {GD: {PT: 8000, PS: 2500, AF: 30000, ME: 25000, PL: 6000},
           SJ: {PT: 40000, PS: 1500, AF: 0, ME: 2000, PL: 60000},
           MEP: {PT: 0, PS: 200, AF: 12000, ME: 60000, PL: 0},
           DB: {PT: 5000, PS: 1200, AF: 15000, ME: 18000, PL: 4000}}
KOEF = {(PT, SEM): F('0.02'), (PT, KAY): F('0.1'),
        (PS, SEM): F('1.05'), (PS, BAJ): 120, (PS, KAY): 6,
        (AF, BAT): 1, (AF, KER): F('1.05'), (AF, SEM): F('0.03'), (AF, CAT): F('0.3'),
        (ME, KAB): F('1.1'), (ME, CAT): F('0.02'),
        (PL, ASP): F('0.12'), (PL, SEM): F('0.05'), (PL, BAJ): 2}
HARGA_ACUAN = {SEM: 1100000, BAJ: 14000, KAY: 180000, BAT: 95000, KER: 160000, KAB: 45000, ASP: 900000, CAT: 60000}
UPAH_DEF = {PT: 35000, PS: 650000, AF: 120000, ME: 40000, PL: 30000}
ALAT_DEF = {PT: 60000, PS: 250000, AF: 15000, ME: 10000, PL: 60000}
UPAH_KHUSUS = {(SJ, PL): 28000, (MEP, PS): 700000, (MEP, ME): 45000}
ALAT_KHUSUS = {(SJ, PT): 70000, (SJ, PL): 70000, (MEP, ME): 12000}
RAP_OVH = {GD: 3200000000, SJ: 2000000000, MEP: 1300000000, DB: 1900000000}
MARKUP = {GD: F('0.12'), SJ: F('0.10'), MEP: F('0.18'), DB: F('0.15')}
NEGO = {GD: F('0.03'), MEP: F('0.02')}
NK_LANGSUNG = {SJ: 34500000000, DB: 21500000000}
# VO (K-12)
VOL_VO = {(GD, PS, '2027-01'): 40, (GD, PS, '2027-02'): 30, (GD, AF, '2027-02'): -500, (MEP, ME, '2027-03'): 3000}
HARGA_VO = {(MEP, ME): 150000}
VO_SAH = {(GD, '2027-01'): F('0.5'), (GD, '2027-02'): F(1), (MEP, '2027-03'): F('0.8')}
# progres (K-13, K-14)
KURVA = {GD: {PT: ['0.02', '0.02', '0.015'], PS: ['0.07', '0.08', '0.06'], AF: ['0.09', '0.10', '0.08'],
              ME: ['0.08', '0.09', '0.07'], PL: ['0.05', '0.06', '0.04']},
         SJ: {PT: ['0.015', '0.01', '0'], PS: ['0.02', '0.015', '0'], AF: ['0', '0', '0'], ME: ['0.05', '0.03', '0'],
              PL: ['0.02', '0.02', '0']},
         MEP: {PT: ['0', '0', '0'], PS: ['0.2', '0.3', '0.3'], AF: ['0.03', '0.08', '0.12'], ME: ['0.05', '0.10', '0.15'],
               PL: ['0', '0', '0']},
         DB: {PT: ['0', '0.20', '0.30'], PS: ['0', '0.04', '0.08'], AF: ['0', '0', '0.03'], ME: ['0', '0', '0.02'],
              PL: ['0', '0', '0']}}
KURVA = {r: {i: [F(x) for x in v] for i, v in d.items()} for r, d in KURVA.items()}
OVERRUN = {GD: F('0.25'), MEP: F('0.03')}
# termin, uang muka, retensi (K-19)
TERMIN = {GD: ['0.06', '0.07', '0.06'], SJ: ['0.04', '0', '0.06'], MEP: ['0', '0.08', '0.10'], DB: ['0', '0', '0.05']}
TERMIN = {r: [F(x) for x in v] for r, v in TERMIN.items()}
UM_PCT = {GD: F('0.10'), SJ: F('0.15'), MEP: F('0.20'), DB: F('0.15')}
RET_PCT = {GD: F('0.05'), SJ: F('0.05'), MEP: F('0.05'), DB: F('0.05')}
BULAN_KONTRAK = {GD: '2026-03', SJ: '2025-06', MEP: '2027-01', DB: '2027-02'}
BULAN_FHO = {GD: '2028-09', SJ: '2027-03'}
# pemeliharaan (K-19b)
GARANSI = {GD: F('0.01'), SJ: F('0.015'), MEP: F('0.01')}
CACAT = {(SJ, '2027-02'): 12, (SJ, '2027-03'): 8}
BIAYA_CACAT = {SJ: 2500000}
# tender (K-18), per kelas pemilik
DITAWAR = {SW: [20000000000, 15000000000, 25000000000], PM: [30000000000, 0, 18000000000]}
DILEWATI = {SW: [10000000000, 8000000000, 6000000000], PM: [5000000000, 12000000000, 0]}
WIN = {SW: F('0.25'), PM: F('0.20')}
TELAAH = {SW: F('0.0005'), PM: F('0.0004')}
TAWAL = {SW: F('0.005'), PM: F('0.006')}
# C. material (K-20..K-23)
WASTE = {SEM: F('0.03'), BAJ: F('0.05'), BAT: F('0.04'), KER: F('0.05'), KAB: F('0.02'), ASP: F('0.02')}
HARGA_BELI = {SEM: [1150000, 1150000, 1180000], BAJ: [14500, 14600, 14600], KAY: [175000, 175000, 175000],
              BAT: [98000, 98000, 98000], KER: [155000, 155000, 158000], KAB: [47000, 47000, 47000],
              ASP: [950000, 950000, 960000], CAT: [62000, 62000, 62000]}
HARI_STOK = {SEM: 5, BAJ: 15, KAY: 10, BAT: 10, KER: 15, KAB: 20, ASP: 7, CAT: 30}
USANG = {KAY: F('0.05'), CAT: F('0.02')}
# subkon (K-24)
SUBKON = {(GD, AF): F('0.4'), (MEP, AF): F('0.3'), (SJ, PS): F('0.25'), (MEP, ME): F('0.5')}
OPNAME = {(GD, AF): 115000, (MEP, AF): 125000, (SJ, PS): 850000, (MEP, ME): 55000}
# sumber daya (K-25)
UNIT_SD = {GALI: 2, ANGKAT: 1, PERANCAH: 7, REGU: 24}
SHIFT = {GALI: 2, ANGKAT: 1, PERANCAH: 1, REGU: 1}
JAM_SHIFT = {GALI: 7, ANGKAT: 8, PERANCAH: 8, REGU: 8}
HENTI = {GALI: F('0.10'), ANGKAT: F('0.05')}
JAM_SD = {(PT, GALI): F('0.15'), (PT, REGU): F('0.02'),
          (PS, GALI): F('0.2'), (PS, ANGKAT): F('0.4'), (PS, PERANCAH): F('1.5'), (PS, REGU): 2,
          (AF, PERANCAH): F('0.3'), (AF, REGU): F('0.5'),
          (ME, ANGKAT): F('0.01'), (ME, REGU): F('0.2'),
          (PL, GALI): F('0.25'), (PL, REGU): F('0.1')}
PORSI_SEWA = {GALI: F('0.4'), ANGKAT: F('0.3'), PERANCAH: F('0.2')}
TARIF_SEWA = {GALI: 450000, ANGKAT: 600000, PERANCAH: 25000}
# keterlambatan dan mobilisasi (K-26)
MINGGU_TUNDA = {(GD, '2027-02'): 2, (GD, '2027-03'): 1}
BIAYA_MINGGU = {GD: 45000000}
MOBIL = {(DB, '2027-02'): 350000000, (SJ, '2027-03'): 150000000}
# D. tenaga lapangan (K-27, K-28, K-52)
HARI_ORANG = {PT: F('0.05'), PS: F('1.2'), AF: F('0.25'), ME: F('0.08'), PL: F('0.05')}
JAM_HARI_ORANG = 8
TARIF_BORONG = {PT: 30000, AF: 95000}
TARIF_JAM = 25000
# E. pool (K-29..K-32)
POOL_DASAR = {'kantor lapangan': 60000000, 'utilitas lapangan': 30000000, 'pemeliharaan alat': 25000000,
              'keselamatan kerja': 35000000, 'asuransi konstruksi': 25000000, 'pengamanan lokasi': 40000000,
              'uji mutu': 15000000}
POOL_ID = {'kantor lapangan': 'L2.E7.POOL_KANTOR_LAP_DASAR', 'utilitas lapangan': 'L2.E7.POOL_UTIL_LAP_DASAR',
           'pemeliharaan alat': 'L2.E7.POOL_PEML_ALAT_DASAR', 'keselamatan kerja': 'L2.E7.POOL_KESELAMATAN_DASAR',
           'asuransi konstruksi': 'L2.E7.POOL_ASURANSI_CAR_DASAR', 'pengamanan lokasi': 'L2.E7.POOL_PENGAMANAN_DASAR',
           'uji mutu': 'L2.E7.POOL_UJI_MUTU_DASAR'}
POOL_TARIF = {'utilitas lapangan': [15000, 15000, 16000], 'pemeliharaan alat': [8000, 8000, 0],
              'uji mutu': [0, F('0.002'), F('0.0025')]}
POOL_TARIF_ID = {'utilitas lapangan': 'L2.E7.POOL_UTIL_LAP_TARIF', 'pemeliharaan alat': 'L2.E7.POOL_PEML_ALAT_TARIF',
                 'uji mutu': 'L2.E7.POOL_UJI_MUTU_TARIF'}
POOL_BASIS = {'sdm tidak langsung': 'jo', 'staf proyek': 'jo', 'penyusutan alat': 'jsd', 'kantor lapangan': 'luas',
              'utilitas lapangan': 'jsd', 'pemeliharaan alat': 'jsd', 'keselamatan kerja': 'jo',
              'asuransi konstruksi': 'ev', 'pengamanan lokasi': 'luas', 'uji mutu': 'ev'}
GERAK_BASIS = {'utilitas lapangan': 'jsd', 'pemeliharaan alat': 'jsd', 'uji mutu': 'ev'}
POOL_VAR = {'sdm tidak langsung': F('0.3'), 'utilitas lapangan': F('0.5'), 'pemeliharaan alat': F('0.4'), 'uji mutu': F('0.6')}
KAPN = F('0.85')
PORSI_BERSAMA = 1
LUAS = {GD: [4000, 4000, 4000], SJ: [6000, 6000, 3000], MEP: [1500, 1500, 1500], DB: [0, 2500, 2500]}

# lapis umum
INFL = [F('0.004'), F('0.003'), F('0.005')]
NAIK_UPAH = [F('0.06'), 0, 0]
HC = {'LANGSUNG': 60, 'TIDAK_LANGSUNG': 24, 'STAF_PABRIK': 18, 'JUAL': 6, 'UMUM': 10}
GP = {'LANGSUNG': 3800000, 'TIDAK_LANGSUNG': 5000000, 'STAF_PABRIK': 8000000, 'JUAL': 7000000, 'UMUM': 10000000}
TJ = {'LANGSUNG': 400000, 'TIDAK_LANGSUNG': 800000, 'STAF_PABRIK': 1000000, 'JUAL': 1000000, 'UMUM': 2000000}
LEMBUR = {'LANGSUNG': F('0.15'), 'TIDAK_LANGSUNG': F('0.10')}
FTHR = {k: 1 for k in K}; BULAN_THR = 3
FBON = {'LANGSUNG': F('0.5'), 'TIDAK_LANGSUNG': F('0.5'), 'STAF_PABRIK': 1, 'JUAL': 1, 'UMUM': 1}; BULAN_BONUS = 2
TKES, BKES = F('0.04'), 12000000
TJHT, TJKK, TJKM = F('0.037'), F('0.0174'), F('0.003')
TJP, BJP = F('0.02'), 10000000
HBG, HBB, HAKR = 5, 10, 6
IMBAL = 15000000
PESANGON = {'2027-02': 40000000}
UKUR_ULANG = {'2027-03': 20000000}

GA = {('L1.10.SEWA_KANTOR_DASAR', 'keuangan'): 25000000, ('L1.10.UTIL_KANTOR_DASAR', 'SDM dan umum'): 7000000,
      ('L1.10.KOMUNIKASI_DASAR', 'SDM dan umum'): 5000000, ('L1.10.ATK_DASAR', 'SDM dan umum'): 3000000,
      ('L1.10.PERJALANAN_DASAR', 'keuangan'): 8000000,
      ('L1.10.PROFESIONAL_DASAR', 'keuangan'): 20000000, ('L1.10.IZIN_DASAR', 'SDM dan umum'): 4000000,
      ('L1.10.TI_DASAR', 'keuangan'): 9000000, ('L1.10.TI_DASAR', 'SDM dan umum'): 3000000,
      ('L1.10.BANK_DASAR', 'keuangan'): 2000000}
BIAYA_BERSAMA, PORSI_ENTITAS = 40000000, F('0.25')
PROMOSI = 15000000
LISTING = {SW: 4000000}
KOMISI_PCT = {PP_: F('0.01')}
CKPN_PCT = {SW: F('0.01'), PP_: F('0.02'), KU: F('0.01')}
DSO = {SW: 30, PM: 60, PP_: 45, KU: 30}
DPO_B, DPO_L = 30, 20
UM_PEMASOK = [100000000, 80000000, 120000000]

AS = {  # tujuan, umur, nilai sisa, tgl, harga awal, akum awal
    'alat berat lama': ('PABRIK', 96, 1200000000, '2023-01', 9600000000, 4200000000),
    'perancah baja': ('PABRIK', 60, 0, '2024-07', 1800000000, 900000000),
    'alat angkat baru': ('PABRIK', 96, 150000000, None, 0, 0),
    'kendaraan operasional lapangan': ('PABRIK', 60, 30000000, '2022-01', 330000000, 300000000),
    'kendaraan pemasaran': ('JUAL', 96, 48000000, '2023-01', 240000000, 96000000),
    'peralatan kantor': ('UMUM', 36, 0, '2025-07', 36000000, 18000000)}
CAPEX = {('alat angkat baru', '2027-01'): 900000000, ('alat angkat baru', '2027-02'): 600000000}
SIAP = {'alat angkat baru': '2027-02'}
LEPAS = {'kendaraan operasional lapangan': '2027-03'}
HASIL = {('kendaraan operasional lapangan', '2027-03'): 45000000}

SEWA_TUJUAN, SEWA_MULAI, SEWA_MASA, SEWA_BAYAR, SEWA_DISK = 'PABRIK', '2027-02', 24, 30000000, F('0.12')
PREPAID_BAYAR = {'2027-01': 36000000}; MASA_MANFAAT = 12; SISA_MASA_AWAL = 3
PROVISI_BEBAN = {'2027-01': 5000000}
PROVISI_PAKAI = {'2027-03': 3000000}

BUNGA = {'kredit investasi': F('0.10'), 'rekening koran': F('0.12')}
CAIR = {'2027-01': 1000000000}
ANGSURAN = {'2027-01': 150000000, '2027-02': 150000000, '2027-03': 150000000}
PLAFON = 5000000000
KAS_MIN = 2000000000

TPPN, PKENA, PMASUK = F('0.11'), {SW: F(1), PM: F(1), PP_: F(1), KU: F('0.95')}, F('0.9')
TPPH, KOREKSI, PPH25 = F('0.22'), 10000000, 40000000
RUGI_FISKAL_AWAL = 0
BAYAR_PPH29 = {'2027-03': 30000000}
PT_SALDO = [15000000, 12000000, -4000000]
LAIN_LAIN = {'2027-02': 3000000}
PDPT_BUNGA = 2000000
DIVIDEN = {'2027-03': 500000000}
SETOR_MODAL = {}

# saldo awal 31 Des 2026 (engine, per proyek)
E0 = {
    GD: dict(vo_sah=300000000, ev=16500000000, biaya=19000000000, termin=17760000000,
             um=150000000, ret=888000000, peml=180000000),
    SJ: dict(vo_sah=0, ev=29300000000, biaya=28100000000, termin=31050000000,
             um=0, ret=1552500000, peml=450000000),
    MEP: dict(vo_sah=0, ev=0, biaya=0, termin=0, um=0, ret=0, peml=0),
    DB: dict(vo_sah=0, ev=0, biaya=0, termin=0, um=0, ret=0, peml=0)}
VO_KUM0 = {(GD, PS): 60}
KURVA_KUM0 = {GD: {PT: F('0.9'), PS: F('0.6'), AF: F('0.45'), ME: F('0.4'), PL: F('0.2')},
              SJ: {PT: F('0.975'), PS: F('0.96'), AF: 0, ME: F('0.9'), PL: F('0.95')}}
STOK0 = {SEM: 120, BAJ: 20000, KAY: 800, BAT: 1500, KER: 600, KAB: 3000, ASP: 400, CAT: 500}
HRG0 = {SEM: 1080000, BAJ: 13800, KAY: 170000, BAT: 92000, KER: 150000, KAB: 44000, ASP: 880000, CAT: 58000}
CAD0 = {KAY: 4000000, CAT: 300000}

O = dict(
    kas=4000000000,
    piutang={SW: 0, PM: 2000000000, PP_: 2400000000, KU: 0},
    ckpn={SW: 0, PM: 0, PP_: 48000000, KU: 0},
    um_pemasok=90000000,
    pinjaman={'kredit investasi': 6000000000, 'rekening koran': 1000000000},
    prepaid=9000000, akrual=120000000, utang_bahan=1200000000, utang_lain=300000000,
    gaji={'LANGSUNG': 40000000, 'TIDAK_LANGSUNG': 21000000, 'STAF_PABRIK': 48000000, 'JUAL': 8000000, 'UMUM': 33000000},
    bpjs={'LANGSUNG': 11000000, 'TIDAK_LANGSUNG': 5000000, 'STAF_PABRIK': 11000000, 'JUAL': 2000000, 'UMUM': 8000000},
    imbalan=600000000, provisi=30000000, ppn=150000000, pph=60000000, pt=15000000, modal=6000000000, akum_oci=0)
O['thr'] = {k: F(HC[k] * (GP[k] + TJ[k]) * FTHR[k] * 9, 12) for k in K}      # akrual Apr-Des 2026, upah lama
O['bonus'] = {k: F(HC[k] * (GP[k] + TJ[k]) * FBON[k] * 10, 12) for k in K}   # akrual Mar-Des 2026, upah lama
O['pers'] = {m: STOK0[m] * HRG0[m] for m in M}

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
def upah_u(r, i): return F(UPAH_KHUSUS.get((r, i), UPAH_DEF[i]))
def alat_u(r, i): return F(ALAT_KHUSUS.get((r, i), ALAT_DEF[i]))
RI = [(r, i) for r in RR for i in II]

# ------------------------------------------------------------------ indeks (K-07)
IINF, IUPAH = {}, {}
a, b = F(1), F(1)
for i_, t in enumerate(T):
    a *= (1 + INFL[i_]); b *= (1 + NAIK_UPAH[i_]); IINF[t] = a; IUPAH[t] = b

# ------------------------------------------------------------------ anggaran, nilai kontrak, harga kontrak (K-10..K-12)
BAHAN_U = {i: sum(F(KOEF.get((i, m), 0)) * HARGA_ACUAN[m] for m in M) for i in II}
BL_U = {(r, i): BAHAN_U[i] + upah_u(r, i) + alat_u(r, i) for (r, i) in RI}
ANG_BL = {(r, i): VOL_RAP[r][i] * BL_U[(r, i)] for (r, i) in RI}
ANG_BL_R = {r: sum(ANG_BL[(r, i)] for i in II) for r in RR}
RAP = {r: ANG_BL_R[r] + RAP_OVH[r] for r in RR}
RAB = {r: RAP[r] / (1 - MARKUP[r]) for r in RR}                          # skenario harga kosong
NK_AWAL = {r: (F(NK_LANGSUNG[r]) if r in NK_LANGSUNG else RAB[r] * (1 - NEGO.get(r, 0))) for r in RR}
HK = {(r, i): NK_AWAL[r] * BL_U[(r, i)] / ANG_BL_R[r] for (r, i) in RI}
HVO = {(r, i): (F(HARGA_VO[(r, i)]) if (r, i) in HARGA_VO else HK[(r, i)]) for (r, i) in RI}

# saldo pembuka pendapatan kumulatif dan provisi kerugian: dibulatkan ke juta dari estimasi 31 Des 2026 dengan rumus
# K-14, K-15, K-19c (penyusun memakai rumus yang sama supaya Januari tidak memuat koreksi estimasi besar)
OPEN_EST = {}
for r in RR:
    e = E0[r]
    if e['biaya'] == 0:
        e['pdpt'] = 0; e['rugi'] = 0; OPEN_EST[r] = None; continue
    ang0 = sum((VOL_RAP[r][i] + VO_KUM0.get((r, i), 0)) * BL_U[(r, i)] for i in II)
    eff0 = NK_AWAL[r] + e['vo_sah']
    prog0 = F(e['ev']) / ang0
    eac0 = e['biaya'] + (ang0 - e['ev']) * (1 + OVERRUN.get(r, 0)) + RAP_OVH[r] * (1 - prog0)
    poc0 = min(F(1), F(e['biaya']) / eac0)
    e['pdpt'] = rnd(eff0 * poc0 / 1000000) * 1000000
    e['rugi'] = rnd(max(F(0), eac0 - eff0) * (1 - poc0) / 1000000) * 1000000
    OPEN_EST[r] = dict(ang0=ang0, eff0=eff0, prog0=prog0, eac0=eac0, poc0=poc0)
for r in RR:
    E0[r]['neto'] = E0[r]['pdpt'] - E0[r]['termin']

# ------------------------------------------------------------------ volume, progres (K-13), VO (K-12)
PR = {t: {} for t in T}          # per proyek
VOL = {t: {} for t in T}         # per proyek x item
vo_kum = {(r, i): F(VO_KUM0.get((r, i), 0)) for (r, i) in RI}
vo_sah_kum = {r: F(E0[r]['vo_sah']) for r in RR}
ev_kum = {r: F(E0[r]['ev']) for r in RR}
for ti, t in enumerate(T):
    for r in RR:
        for i in II:
            vvo = F(VOL_VO.get((r, i, t), 0))
            vol = VOL_RAP[r][i] * KURVA[r][i][ti] + vvo                    # skenario volume kosong
            vo_kum[(r, i)] += vvo
            VOL[t][(r, i)] = dict(vvo=vvo, vol=vol, vo_kum=vo_kum[(r, i)], kurva=KURVA[r][i][ti])
        vo_dikerjakan = sum(VOL[t][(r, i)]['vvo'] * HVO[(r, i)] for i in II)
        vo_sah = vo_dikerjakan * VO_SAH.get((r, t), 0)
        vs0 = vo_sah_kum[r]; vo_sah_kum[r] += vo_sah
        efektif = NK_AWAL[r] + vo_sah_kum[r]
        ev = sum(VOL[t][(r, i)]['vol'] * BL_U[(r, i)] for i in II)
        ev0 = ev_kum[r]; ev_kum[r] += ev
        ang_vo = sum((VOL_RAP[r][i] + vo_kum[(r, i)]) * BL_U[(r, i)] for i in II)
        progres = ev_kum[r] / ang_vo
        PR[t][r] = dict(vo_dik=vo_dikerjakan, vo_sah=vo_sah, vs0=vs0, vo_sah_kum=vo_sah_kum[r], efektif=efektif, ev=ev, ev0=ev0,
                        ev_kum=ev_kum[r], ang_vo=ang_vo, progres=progres)

# ------------------------------------------------------------------ material: pemakaian, penerimaan, harga rata-rata (K-20..K-23)
PAKAI = {t: {} for t in T}       # (r,i,m) -> pemakaian rencana
for t in T:
    for (r, i) in RI:
        for m in M:
            k_ = F(KOEF.get((i, m), 0))
            if k_:
                std = VOL[t][(r, i)]['vol'] * k_
                PAKAI[t][(r, i, m)] = dict(std=std, ren=std * (1 + WASTE.get(m, 0)))
PAKAI_M = {t: {m: sum(v['ren'] for (r, i, mm), v in PAKAI[t].items() if mm == m) for m in M} for t in T}
INV = {t: {} for t in T}
for m in M:
    su, sv, cad = F(STOK0[m]), F(O['pers'][m]), F(CAD0.get(m, 0))
    for ti, t in enumerate(T):
        harga = F(HARGA_BELI[m][ti])                                           # skenario bahan kosong
        pakai = PAKAI_M[t][m]; pakai_n = PAKAI_M[T[nxt_i(ti)]][m]
        target = pakai_n * HARI_STOK[m] / DAYS[t]
        beli = max(F(0), pakai + target - su)
        akhir = su + beli - pakai
        beli_rp = beli * harga
        avg = (sv + beli_rp) / (su + beli)
        nilai_pakai = pakai * avg
        ev = sv + beli_rp - nilai_pakai
        cad_ak = ev * USANG.get(m, 0)
        INV[t][m] = dict(su=su, sv=sv, harga=harga, pakai=pakai, pakai_n=pakai_n, target=target, beli=beli, akhir=akhir,
                         beli_rp=beli_rp, avg=avg, nilai_pakai=nilai_pakai, ev=ev, cad0=cad, cad=cad_ak, b_usang=cad_ak - cad)
        su, sv, cad = akhir, ev, cad_ak

# ------------------------------------------------------------------ subkon, sumber daya, sewa alat, jam orang (K-24, K-25, K-27)
DC = {t: {} for t in T}          # biaya langsung per proyek
SDR = {t: {} for t in T}         # per sumber daya
for t in T:
    hk = DAYS[t] - LIBUR[t]
    for r in RR:
        bahan_ri = {i: sum(PAKAI[t][(r, i, m)]['ren'] * INV[t][m]['avg'] for m in M if (r, i, m) in PAKAI[t]) for i in II}
        subkon_ri = {i: VOL[t][(r, i)]['vol'] * SUBKON.get((r, i), 0) * OPNAME.get((r, i), 0) for i in II}
        sewa_ri = {i: sum(VOL[t][(r, i)]['vol'] * JAM_SD.get((i, s), 0) * PORSI_SEWA.get(s, 0) * TARIF_SEWA.get(s, 0) for s in S)
                   for i in II}
        jam_rs = {s: sum(VOL[t][(r, i)]['vol'] * JAM_SD.get((i, s), 0) for i in II) for s in S}
        jo_ri = {i: VOL[t][(r, i)]['vol'] * HARI_ORANG[i] * JAM_HARI_ORANG * (1 - SUBKON.get((r, i), 0)) for i in II}
        sendiri_ri = {i: VOL[t][(r, i)]['vol'] * (1 - SUBKON.get((r, i), 0)) for i in II}
        DC[t][r] = dict(bahan_ri=bahan_ri, bahan=sum(bahan_ri.values()), subkon_ri=subkon_ri, subkon=sum(subkon_ri.values()),
                        sewa_ri=sewa_ri, sewa=sum(sewa_ri.values()), ss=sum(subkon_ri.values()) + sum(sewa_ri.values()),
                        jam_rs=jam_rs, jsd=sum(jam_rs.values()), jo_ri=jo_ri, jo=sum(jo_ri.values()), sendiri_ri=sendiri_ri,
                        tunda=F(MINGGU_TUNDA.get((r, t), 0)) * BIAYA_MINGGU.get(r, 0), mobil=F(MOBIL.get((r, t), 0)))
    for s in S:
        tersedia = hk * SHIFT[s] * JAM_SHIFT[s] * UNIT_SD[s] * (1 - HENTI.get(s, 0))
        butuh = sum(DC[t][r]['jam_rs'][s] for r in RR)
        sendiri = butuh * (1 - PORSI_SEWA.get(s, 0))
        SDR[t][s] = dict(tersedia=tersedia, butuh=butuh, sendiri=sendiri, util=sendiri / tersedia)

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
PPD = {}
pre = F(O['prepaid']); pre_sisa = F(O['prepaid'])
for t in T:
    pembagi = SISA_MASA_AWAL if SISA_MASA_AWAL else MASA_MANFAAT          # K-65
    am_awal = min(F(O['prepaid'], pembagi), pre_sisa)
    am_baru = F(0)
    for tb_, v_ in PREPAID_BAYAR.items():
        if mi(t) >= mi(tb_) and mi(t) < mi(tb_) + MASA_MANFAAT:
            am_baru += F(v_, MASA_MANFAAT)
    bayar = F(PREPAID_BAYAR.get(t, 0))
    PPD[t] = dict(awal=pre, bayar=bayar, am_awal=am_awal, sisa0=pre_sisa, am_baru=am_baru, amort=am_awal + am_baru,
                  akhir=pre + bayar - am_awal - am_baru)
    pre_sisa -= am_awal
    pre = PPD[t]['akhir']
def peny_tuj(t, tuj):
    return sum(FA[t][a_]['peny'] for a_ in A if AS[a_][0] == tuj) + (LS[t]['peny'] if SEWA_TUJUAN == tuj else 0)

# ------------------------------------------------------------------ SDM (K-50..K-58), upah harian dan borongan (K-52)
SD = {t: {} for t in T}
thr_b = {k: F(O['thr'][k]) for k in K}; bon_b = {k: F(O['bonus'][k]) for k in K}
for ti, t in enumerate(T):
    nmon = int(t[-2:])
    jo_jam = sum(DC[t][r]['jo_ri'][i] for r in RR for i in II if BASIS[i] == 'JAM')
    vol_borong = {i: sum(DC[t][r]['sendiri_ri'][i] for r in RR) for i in II if BASIS[i] == 'BORONG'}
    for k in K:
        dasar = (GP[k] + TJ[k]) * IUPAH[t]
        gaji = HC[k] * dasar * (1 + LEMBUR.get(k, 0))
        harian = borong = F(0)
        if k == 'LANGSUNG':
            harian = jo_jam * TARIF_JAM * IUPAH[t]
            borong = sum(vol_borong[i] * TARIF_BORONG.get(i, 0) for i in vol_borong) * IUPAH[t]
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
        SD[t][k] = dict(hc=F(HC[k]), dasar=dasar, gaji=gaji, jo_jam=jo_jam, vol_borong=vol_borong, harian=harian, borong=borong,
                        upah_hb=upah_hb, thr=thr, bon=bon, kes=kes, jht=jht, jkk=jkk, jkm=jkm, jp=jp, bpjs=bpjs, tot=tot, ug=ug,
                        ub=ub, thr_aw=thr_aw, thr_bayar=thr_bayar, thr_ak=thr_b[k], bon_aw=bon_aw, bon_ak=bon_b[k],
                        bon_bayar=bon_bayar)

# ------------------------------------------------------------------ pool, faktor serap, alokasi, upah langsung, biaya kontrak (K-29..K-34)
CO = {t: {} for t in T}
for ti, t in enumerate(T):
    I = IINF[t]
    bas = {'jo': {r: DC[t][r]['jo'] for r in RR}, 'jsd': {r: DC[t][r]['jsd'] for r in RR},
           'ev': {r: PR[t][r]['ev'] for r in RR}, 'luas': {r: F(LUAS[r][ti]) for r in RR}}
    tot_b = {k_: sum(v.values()) for k_, v in bas.items()}
    pool = {'sdm tidak langsung': SD[t]['TIDAK_LANGSUNG']['tot'] * PORSI_BERSAMA,
            'staf proyek': SD[t]['STAF_PABRIK']['tot'] * PORSI_BERSAMA,
            'penyusutan alat': peny_tuj(t, 'PABRIK') * PORSI_BERSAMA}
    for g_, v_ in POOL_DASAR.items(): pool[g_] = v_ * I                   # skenario energi kosong
    gerak = {g_: POOL_TARIF[g_][ti] * tot_b[GERAK_BASIS[g_]] * I for g_ in POOL_TARIF}   # K-29a
    gerak_r = {r: sum((gerak[g_] * bas[GERAK_BASIS[g_]][r] / tot_b[GERAK_BASIS[g_]] if tot_b[GERAK_BASIS[g_]] else F(0))
                      for g_ in POOL_TARIF) for r in RR}
    util_max = max(SDR[t][s]['util'] for s in S)
    s_max = [s for s in S if SDR[t][s]['util'] == util_max][0]
    fs = min(F(1), util_max / KAPN)
    var = {g_: pool[g_] * POOL_VAR.get(g_, 0) for g_ in G}
    tet = {g_: pool[g_] - var[g_] for g_ in G}
    serap = {g_: tet[g_] * fs for g_ in G}
    idle = sum(tet[g_] - serap[g_] for g_ in G)
    alok = {r: {g_: (var[g_] + serap[g_]) * bas[POOL_BASIS[g_]][r] / tot_b[POOL_BASIS[g_]] for g_ in G} for r in RR}
    Lg = SD[t]['LANGSUNG']
    jo_tot = tot_b['jo']
    for r in RR:
        upah = Lg['tot'] * PORSI_BERSAMA * DC[t][r]['jo'] / jo_tot                  # K-33
        ovh_alok = sum(alok[r].values())
        ovh = ovh_alok + gerak_r[r]
        d = DC[t][r]
        biaya = d['bahan'] + upah + d['ss'] + ovh + d['tunda'] + d['mobil']          # K-34
        CO[t][r] = dict(upah=upah, alok=alok[r], ovh_alok=ovh_alok, ovh_gerak=gerak_r[r], ovh=ovh, biaya=biaya)
    CO[t]['_'] = dict(bas=bas, tot_b=tot_b, pool=pool, gerak=gerak, gerak_tot=sum(gerak.values()), var=var, tet=tet,
                      serap=serap, idle=idle, util_max=util_max, s_max=s_max, fs=fs, jo_tot=jo_tot)

# ------------------------------------------------------------------ EAC, POC, pendapatan, termin, kontrak (K-14..K-19c)
KT = {t: {} for t in T}
st_k = {r: dict(biaya=F(E0[r]['biaya']), pdpt=F(E0[r]['pdpt']), um=F(E0[r]['um']), ret=F(E0[r]['ret']), neto=F(E0[r]['neto']),
                peml=F(E0[r]['peml']), rugi=F(E0[r]['rugi']), termin=F(E0[r]['termin'])) for r in RR}
for ti, t in enumerate(T):
    for r in RR:
        p = PR[t][r]; s0 = dict(st_k[r])
        biaya = CO[t][r]['biaya']
        biaya_kum = s0['biaya'] + biaya
        sisa_bl = (p['ang_vo'] - p['ev_kum']) * (1 + OVERRUN.get(r, 0))
        sisa_ovh = RAP_OVH[r] * (1 - p['progres'])
        eac = biaya_kum + sisa_bl + sisa_ovh
        poc = F(0) if eac == 0 else min(F(1), biaya_kum / eac)
        pdpt_kum = p['efektif'] * poc
        pdpt = pdpt_kum - s0['pdpt']
        # termin, uang muka, retensi
        bruto = p['efektif'] * TERMIN[r][ti]
        um_terima = NK_AWAL[r] * UM_PCT.get(r, 0) if BULAN_KONTRAK.get(r) == t else F(0)
        batas_um = bruto * UM_PCT.get(r, 0)
        pot_um = min(s0['um'] + um_terima, batas_um)
        um = s0['um'] + um_terima - pot_um
        ret_tahan = bruto * RET_PCT.get(r, 0)
        ret_tagih = s0['ret'] + ret_tahan if BULAN_FHO.get(r) == t else F(0)
        ret = s0['ret'] + ret_tahan - ret_tagih
        neto_termin = bruto - pot_um - ret_tahan
        tagih = neto_termin + ret_tagih
        dasar_ppn = um_terima + bruto - pot_um
        neto = s0['neto'] + pdpt - bruto
        aset_k = neto if neto > 0 else F(0)
        liab_k = -neto if neto < 0 else F(0)
        # pemeliharaan dan kerugian
        b_peml = pdpt * GARANSI.get(r, 0)
        perbaikan = F(CACAT.get((r, t), 0)) * BIAYA_CACAT.get(r, 0)
        peml = s0['peml'] + b_peml - perbaikan
        rugi_belum = max(F(0), eac - p['efektif']) * (1 - poc)
        b_rugi = rugi_belum - s0['rugi']
        KT[t][r] = dict(biaya=biaya, biaya_kum0=s0['biaya'], biaya_kum=biaya_kum, sisa_bl=sisa_bl, sisa_ovh=sisa_ovh, eac=eac,
                        poc=poc, pdpt_kum0=s0['pdpt'], pdpt_kum=pdpt_kum, pdpt=pdpt, bruto=bruto, um0=s0['um'], um_terima=um_terima,
                        batas_um=batas_um, pot_um=pot_um, um=um, ret0=s0['ret'], ret_tahan=ret_tahan, ret_tagih=ret_tagih,
                        ret=ret, neto_termin=neto_termin, tagih=tagih, dasar_ppn=dasar_ppn, neto0=s0['neto'], neto=neto,
                        aset_k=aset_k, liab_k=liab_k, peml0=s0['peml'], b_peml=b_peml, perbaikan=perbaikan, peml=peml,
                        rugi0=s0['rugi'], rugi=rugi_belum, b_rugi=b_rugi, termin_kum=s0['termin'] + bruto,
                        mengikat=(s0['um'] + um_terima < batas_um))
        st_k[r] = dict(biaya=biaya_kum, pdpt=pdpt_kum, um=um, ret=ret, neto=neto, peml=peml, rugi=rugi_belum,
                       termin=s0['termin'] + bruto)

# ------------------------------------------------------------------ laporan
OPEN_K = dict(aset_k=sum(max(F(0), F(E0[r]['neto'])) for r in RR), liab_k=sum(max(F(0), -F(E0[r]['neto'])) for r in RR),
              ret=sum(F(E0[r]['ret']) for r in RR), um=sum(F(E0[r]['um']) for r in RR), peml=sum(F(E0[r]['peml']) for r in RR),
              rugi=sum(F(E0[r]['rugi']) for r in RR), pers=sum(F(O['pers'][m]) for m in M), cad=sum(F(CAD0.get(m, 0)) for m in M))
def bs_open():
    piut = sum(O['piutang'].values()); ck = sum(O['ckpn'].values())
    mka = (piut - ck + OPEN_K['pers'] - OPEN_K['cad'] + OPEN_K['aset_k'] + OPEN_K['ret'] + O['um_pemasok'] + O['prepaid'])
    mkl = (O['utang_bahan'] + O['utang_lain'] + O['akrual'] + sum(O['thr'].values()) + sum(O['gaji'].values())
           + sum(O['bpjs'].values()) + sum(O['bonus'].values()) + O['imbalan'] + O['pph'] + O['ppn'] + O['provisi']
           + OPEN_K['liab_k'] + OPEN_K['um'] + OPEN_K['peml'] + OPEN_K['rugi'])
    fa = sum(AS[a_][4] - AS[a_][5] for a_ in A)
    aset = O['kas'] + mka + fa + O['pt']
    liab = mkl + sum(O['pinjaman'].values())
    return dict(mka=F(mka), mkl=F(mkl), aset=F(aset), liab=F(liab), fa=F(fa))
OPEN = bs_open()
O['saldo_laba'] = OPEN['aset'] - OPEN['liab'] - O['modal'] - O['akum_oci']

R = {}
st = dict(kas=F(O['kas']), piut={c: F(O['piutang'][c]) for c in C}, ckpn={c: F(O['ckpn'][c]) for c in C},
          akr=F(O['akrual']), ub=F(O['utang_bahan']), ul=F(O['utang_lain']), imb=F(O['imbalan']), ppn=F(O['ppn']),
          pph=F(O['pph']), ki=F(O['pinjaman']['kredit investasi']), rk=F(O['pinjaman']['rekening koran']),
          modal=F(O['modal']), ug={k: F(O['gaji'][k]) for k in K}, ubp={k: F(O['bpjs'][k]) for k in K},
          lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0), prov=F(O['provisi']), pt=F(O['pt']), oci=F(O['akum_oci']),
          umpk=F(O['um_pemasok']), sl=O['saldo_laba'], prepaid=F(O['prepaid']))
prev = dict(mka=OPEN['mka'], mkl=OPEN['mkl'])

for ti, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]; c_ = CO[t]['_']; kt = KT[t]
    # pendapatan (K-15, K-16)
    pdpt_c = {c: sum(kt[r]['pdpt'] for r in RR if PEMILIK[r] == c) for c in C}
    pend = sum(pdpt_c.values())
    # beban pokok (K-37)
    biaya_kontrak = sum(kt[r]['biaya'] for r in RR)
    b_peml = sum(kt[r]['b_peml'] for r in RR); b_rugi = sum(kt[r]['b_rugi'] for r in RR)
    b_usang = sum(INV[t][m]['b_usang'] for m in M)
    idle = c_['idle']
    hpp = biaya_kontrak + b_peml + b_rugi + idle + b_usang
    # beban penjualan (K-18, K-40..K-44)
    tender_c = {c: (F(DITAWAR.get(c, [0, 0, 0])[ti]) + F(DILEWATI.get(c, [0, 0, 0])[ti])) * TELAAH.get(c, 0)
                + F(DITAWAR.get(c, [0, 0, 0])[ti]) * WIN.get(c, 0) * TAWAL.get(c, 0) for c in C}
    tender = sum(tender_c.values())
    kirim = F(0)
    komisi = sum(pdpt_c[c] * KOMISI_PCT.get(c, 0) for c in C)
    promosi = PROMOSI * I
    listing = sum(F(LISTING.get(c, 0)) for c in C)
    tagih_c = {c: sum(kt[r]['tagih'] for r in RR if PEMILIK[r] == c) for c in C}
    piut = {c: tagih_c[c] * (1 + PKENA[c] * TPPN) * DSO[c] / D for c in C}
    ckpn = {c: piut[c] * CKPN_PCT.get(c, 0) for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = peny_tuj(t, 'JUAL')
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + tender
    # beban umum (K-45)
    ga = {k_: v_ * I for k_, v_ in GA.items()}
    ga_tot = sum(ga.values())
    peny_umum = peny_tuj(t, 'UMUM')
    bersama = BIAYA_BERSAMA * PORSI_ENTITAS
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + IMBAL + PPD[t]['amort'] + bersama
    # lain-lain (K-100)
    laba_lepas = sum(FA[t][a_]['laba'] for a_ in A)
    prov_b = F(PROVISI_BEBAN.get(t, 0)); prov_p = F(PROVISI_PAKAI.get(t, 0))
    lain = laba_lepas + LAIN_LAIN.get(t, 0) - prov_b
    ebit = pend - hpp - bj - bu + lain
    peny_reg = sum(FA[t][a_]['peny'] for a_ in A)
    peny_tot = peny_reg + LS[t]['peny']                                     # K-101
    bunga_ki = st['ki'] * BUNGA['kredit investasi'] / 12
    bunga_rk = st['rk'] * BUNGA['rekening koran'] / 12
    keu = bunga_ki + bunga_rk + LS[t]['bunga'] - PDPT_BUNGA
    lsp = ebit - keu
    # pajak (K-83..K-87)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += KOREKSI
    pkp = st['lsp_ytd'] + st['kor_ytd'] - RUGI_FISKAL_AWAL
    pph_ytd = max(F(0), pkp) * TPPH
    pph = pph_ytd - st['pph_ytd']; pph_ytd0 = st['pph_ytd']; st['pph_ytd'] = pph_ytd
    pt = F(PT_SALDO[ti]); b_pt = st['pt'] - pt
    lb = lsp - pph - b_pt
    ukur = F(UKUR_ULANG.get(t, 0)); oci = -ukur
    # PPN (K-80..K-82)
    dasar_ppn_c = {c: sum(kt[r]['dasar_ppn'] for r in RR if PEMILIK[r] == c) for c in C}
    ppn_k = sum(dasar_ppn_c[c] * PKENA[c] for c in C) * TPPN
    beli_mat = sum(INV[t][m]['beli_rp'] for m in M)
    ss_tot = sum(DC[t][r]['ss'] for r in RR)
    beli_engine = beli_mat + ss_tot
    pool_tunai = sum(c_['pool'][g_] for g_ in G[3:]) + c_['gerak_tot']        # K-66: pool 4-10 dasar + bertarif
    dasar_lain = ga_tot + pool_tunai + kirim + promosi + listing + tender
    capex = sum(FA[t][a_]['capex'] for a_ in A)
    ppn_m = (beli_engine + dasar_lain + capex) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph29 = F(BAYAR_PPH29.get(t, 0))
    pph_akhir = st['pph'] + pph - PPH25 - pph29
    # modal kerja (K-90..K-96)
    ub = beli_engine * (1 + TPPN * PMASUK) * DPO_B / D
    ul = dasar_lain * (1 + TPPN * PMASUK) * DPO_L / D
    akr = (ga_tot + pool_tunai) * HAKR / D
    imb = st['imb'] + IMBAL - PESANGON.get(t, 0) + ukur
    prov = st['prov'] + prov_b - prov_p
    pers_m = sum(INV[t][m]['ev'] for m in M); cad = sum(INV[t][m]['cad'] for m in M)
    pers = pers_m - cad                                                         # K-94
    aset_k = sum(kt[r]['aset_k'] for r in RR); liab_k = sum(kt[r]['liab_k'] for r in RR)
    ret = sum(kt[r]['ret'] for r in RR); umk = sum(kt[r]['um'] for r in RR)
    peml = sum(kt[r]['peml'] for r in RR); rugi = sum(kt[r]['rugi'] for r in RR)
    umpk = F(UM_PEMASOK[ti])
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    mka = sum(piut.values()) - sum(ckpn.values()) + pers + aset_k + ret + umpk + PPD[t]['akhir']
    mkl = (ub + ul + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + prov + liab_k + umk + peml + rugi)
    # arus kas (K-103)
    op = lb + peny_tot + b_pt - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl']) - ukur
    hasil = sum(FA[t][a_]['hasil'] for a_ in A)
    inv = hasil - capex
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
    f_ = 1 + TPPN * PMASUK
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['upah_hb'] - (SD[t][k]['ug'] - st['ug'][k]) +
                  SD[t][k]['bpjs'] - (SD[t][k]['ub'] - st['ubp'][k]) + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    tagih_ppn = sum(tagih_c[c] * (1 + PKENA[c] * TPPN) for c in C)
    um_terima = sum(kt[r]['um_terima'] for r in RR)
    masuk = (sum(tagih_c.values()) + um_terima + ppn_k - (sum(piut.values()) - sum(st['piut'].values()))
             + hasil + PDPT_BUNGA + LAIN_LAIN.get(t, 0) + cair + setor_modal + max(F(0), rv))
    tunda = sum(DC[t][r]['tunda'] for r in RR); mobil = sum(DC[t][r]['mobil'] for r in RR)
    perbaikan = sum(kt[r]['perbaikan'] for r in RR)
    keluar = (beli_engine * f_ - (ub - st['ub']) + dasar_lain * f_ - (ul - st['ul']) - (akr - st['akr'])
              + (umpk - st['umpk'])
              + sdm_kas + komisi + bersama + PESANGON.get(t, 0) + prov_p + PPD[t]['bayar'] + tunda + mobil + perbaikan
              + capex * f_ + LS[t]['bayar']
              + bunga_ki + bunga_rk + angs + setor + PPH25 + pph29 + div + max(F(0), -rv))
    kas_langsung = st['kas'] + masuk - keluar
    # neraca (K-102)
    fa_h = sum(FA[t][a_]['h'] for a_ in A); fa_ak = sum(FA[t][a_]['ak'] for a_ in A); adp = sum(FA[t][a_]['adp'] for a_ in A)
    ki = st['ki'] + cair - angs; rk = st['rk'] + rv
    modal = st['modal'] + setor_modal
    sl = st['sl'] + lb - div
    akum_oci = st['oci'] + oci
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + pt
    liab = mkl + ki + rk + LS[t]['liab']
    ek = modal + sl + akum_oci
    R[t] = dict(pdpt_c=pdpt_c, pend=pend, biaya_kontrak=biaya_kontrak, b_peml=b_peml, b_rugi=b_rugi, b_usang=b_usang, idle=idle,
                hpp=hpp, tender_c=tender_c, tender=tender, kirim=kirim, komisi=komisi, promosi=promosi, listing=listing,
                tagih_c=tagih_c, piut=piut, ckpn=ckpn, ckpn0=sum(st['ckpn'].values()), piut0=sum(st['piut'].values()), bck=bck,
                peny_jual=peny_jual, bj=bj, ga=ga, ga_tot=ga_tot, bersama=bersama, peny_umum=peny_umum, bu=bu,
                laba_lepas=laba_lepas, prov_b=prov_b, prov_p=prov_p, prov=prov, prov0=st['prov'], lain=lain, ebit=ebit,
                peny_reg=peny_reg, peny_tot=peny_tot, ebitda=ebit + peny_tot, bunga_ki=bunga_ki, bunga_rk=bunga_rk, keu=keu,
                lsp=lsp, lsp_ytd=st['lsp_ytd'], kor_ytd=st['kor_ytd'], pkp=pkp, pph_ytd=pph_ytd, pph_ytd0=pph_ytd0, pph=pph,
                pt=pt, pt0=st['pt'], b_pt=b_pt, lb=lb, ukur=ukur, oci=oci, akum_oci=akum_oci, dasar_ppn_c=dasar_ppn_c,
                ppn_k=ppn_k, beli_mat=beli_mat, ss_tot=ss_tot, beli_engine=beli_engine, pool_tunai=pool_tunai,
                dasar_lain=dasar_lain, capex=capex, ppn_m=ppn_m, setor=setor, ppn_awal=st['ppn'], ppn_akhir=ppn_akhir,
                pph_awal=st['pph'], pph29=pph29, pph_akhir=pph_akhir, ub=ub, ul=ul, akr=akr, imb=imb, imb0=st['imb'],
                pers_m=pers_m, cad=cad, pers=pers, aset_k=aset_k, liab_k=liab_k, ret=ret, umk=umk, peml=peml, rugi=rugi,
                umpk=umpk, thr=thr, bon=bon, ug=ug, ubp=ubp, mka=mka, mkl=mkl, mka0=prev['mka'], mkl0=prev['mkl'], op=op,
                hasil=hasil, inv=inv, cair=cair, angs=angs, setor_modal=setor_modal, div=div, fin0=fin0, kas_pre=kas_pre,
                sisa_plafon=sisa_plafon, rv=rv, fin=fin, kas0=st['kas'], kas=kas, kas_langsung=kas_langsung, masuk=masuk,
                keluar=keluar, fa_h=fa_h, fa_ak=fa_ak, adp=adp, ki=ki, rk=rk, modal=modal, sl=sl, sl0=st['sl'], aset=aset,
                liab=liab, ek=ek, rou=LS[t]['rou'], liab_sewa=LS[t]['liab'], prepaid=PPD[t]['akhir'], ki0=st['ki'],
                rk0=st['rk'], sdm_kas=sdm_kas, tunda=tunda, mobil=mobil, perbaikan=perbaikan, um_terima=um_terima,
                tagih_ppn=tagih_ppn)
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, ki=ki, rk=rk, sl=sl,
              ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K}, prov=prov, pt=pt, oci=akum_oci,
              umpk=umpk, modal=modal, prepaid=PPD[t]['akhir'])
    prev = dict(mka=mka, mkl=mkl)

# ------------------------------------------------------------------ pemeriksaan sendiri
def periksa():
    out = []
    for ti, t in enumerate(T):
        x = R[t]; c_ = CO[t]['_']; kt = KT[t]
        out.append((t, 'aset - liabilitas - ekuitas', x['aset'] - x['liab'] - x['ek']))
        out.append((t, 'kas tidak langsung - kas langsung', x['kas'] - x['kas_langsung']))
        out.append((t, 'kas awal + arus kas bersih - kas akhir', x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']))
        for r in RR:
            k_ = kt[r]; p = PR[t][r]
            out.append((t, f'mutasi biaya kontrak kumulatif {r}', k_['biaya_kum0'] + k_['biaya'] - k_['biaya_kum']))
            out.append((t, f'mutasi pendapatan kumulatif {r}', k_['pdpt_kum0'] + k_['pdpt'] - k_['pdpt_kum']))
            out.append((t, f'mutasi uang muka kontrak {r}', k_['um0'] + k_['um_terima'] - k_['pot_um'] - k_['um']))
            out.append((t, f'mutasi piutang retensi {r}', k_['ret0'] + k_['ret_tahan'] - k_['ret_tagih'] - k_['ret']))
            out.append((t, f'posisi neto = aset - liabilitas kontrak {r}', k_['neto'] - k_['aset_k'] + k_['liab_k']))
            out.append((t, f'mutasi posisi neto {r}', k_['neto0'] + k_['pdpt'] - k_['bruto'] - k_['neto']))
            out.append((t, f'mutasi provisi pemeliharaan {r}', k_['peml0'] + k_['b_peml'] - k_['perbaikan'] - k_['peml']))
            out.append((t, f'mutasi provisi kerugian {r}', k_['rugi0'] + k_['b_rugi'] - k_['rugi']))
            out.append((t, f'mutasi nilai terpasang kumulatif {r}', p['ev0'] + p['ev'] - p['ev_kum']))
            out.append((t, f'mutasi VO sah kumulatif {r}', p['vs0'] + p['vo_sah'] - p['vo_sah_kum']))
            out.append((t, f'EAC = biaya kum + sisa BL + sisa overhead {r}', k_['eac'] - k_['biaya_kum'] - k_['sisa_bl'] - k_['sisa_ovh']))
            assert p['ang_vo'] > 0 and ANG_BL_R[r] > 0 and NK_AWAL[r] > 0 and MARKUP[r] < 1
        for m in M:
            n = INV[t][m]
            out.append((t, f'mutasi stok {m}', n['su'] + n['beli'] - n['pakai'] - n['akhir']))
            out.append((t, f'saldo Rp = stok akhir x harga rata-rata {m}', n['ev'] - n['akhir'] * n['avg']))
            out.append((t, f'nilai terpasang = biaya bahan per proyek {m}',
                        n['nilai_pakai'] - sum(PAKAI[t][(r, i, m)]['ren'] * n['avg'] for (r, i) in RI if (r, i, m) in PAKAI[t])))
            out.append((t, f'mutasi cadangan usang {m}', n['cad0'] + n['b_usang'] - n['cad']))
            assert n['su'] + n['beli'] > 0, (t, m)
        for s in S: assert SDR[t][s]['tersedia'] > 0
        for k_ in ('jo', 'jsd', 'ev', 'luas'): assert c_['tot_b'][k_] > 0, (t, k_)
        out.append((t, 'pool dasar - (alokasi + menganggur)',
                    sum(c_['pool'].values()) - sum(CO[t][r]['ovh_alok'] for r in RR) - c_['idle']))
        out.append((t, 'bagian bertarif - overhead mengikuti kegiatan', c_['gerak_tot'] - sum(CO[t][r]['ovh_gerak'] for r in RR)))
        out.append((t, 'kontrol K-37: overhead proyek + menganggur - (pool + bertarif)',
                    sum(CO[t][r]['ovh'] for r in RR) + c_['idle'] - sum(c_['pool'].values()) - c_['gerak_tot']))
        out.append((t, 'SDM langsung - upah langsung proyek', SD[t]['LANGSUNG']['tot'] - sum(CO[t][r]['upah'] for r in RR)))
        out.append((t, 'pendapatan per kelas = pendapatan per proyek', sum(x['pdpt_c'].values()) - sum(kt[r]['pdpt'] for r in RR)))
    return out

if __name__ == '__main__':
    for t in T:
        x = R[t]; c_ = CO[t]['_']
        print('==', t, 'IINF', float(IINF[t]), 'util', {s: round(float(SDR[t][s]['util']), 3) for s in S}, 'fs', round(float(c_['fs']), 4),
              'idle', rnd(c_['idle']))
        for r in RR:
            k_ = KT[t][r]; p = PR[t][r]; c = CO[t][r]
            print('  ', r[:12], 'NK', rnd(NK_AWAL[r]), 'eff', rnd(p['efektif']), 'ev', rnd(p['ev']), 'prog', round(float(p['progres']), 4),
                  'biaya', rnd(k_['biaya']), '(bahan', rnd(DC[t][r]['bahan']), 'upah', rnd(c['upah']), 'ss', rnd(DC[t][r]['ss']),
                  'ovh', rnd(c['ovh']), ')', 'EAC', rnd(k_['eac']), 'POC', round(float(k_['poc']), 4), 'pdpt', rnd(k_['pdpt']),
                  'bruto', rnd(k_['bruto']), 'potum', rnd(k_['pot_um']), 'ikat', k_['mengikat'], 'neto', rnd(k_['neto']),
                  'rugi', rnd(k_['rugi']), 'brugi', rnd(k_['b_rugi']))
        for m in M:
            n = INV[t][m]
            print('    ', m[:12], 'pakai', round(float(n['pakai']), 2), 'target', round(float(n['target']), 2), 'beli', round(float(n['beli']), 2),
                  'avg', round(float(n['avg']), 2), 'ev', rnd(n['ev']))
        print(' SDM', {k: rnd(SD[t][k]['tot']) for k in K}, 'harian', rnd(SD[t]['LANGSUNG']['harian']), 'borong', rnd(SD[t]['LANGSUNG']['borong']))
        print(' pend', rnd(x['pend']), 'hpp', rnd(x['hpp']), 'bj', rnd(x['bj']), 'bu', rnd(x['bu']), 'lain', rnd(x['lain']),
              'ebit', rnd(x['ebit']), 'keu', rnd(x['keu']), 'lsp', rnd(x['lsp']), 'pph', rnd(x['pph']), 'lb', rnd(x['lb']))
        print(' kas', rnd(x['kas']), 'op', rnd(x['op']), 'inv', rnd(x['inv']), 'fin0', rnd(x['fin0']), 'kas_pre', rnd(x['kas_pre']),
              'rv', rnd(x['rv']), 'rk', rnd(x['rk']), 'ppn', rnd(x['ppn_akhir']), 'pph_akhir', rnd(x['pph_akhir']),
              'aset', rnd(x['aset']), 'mka', rnd(x['mka']), 'mkl', rnd(x['mkl']))
    print('saldo laba awal', float(O['saldo_laba']), 'aset awal', float(OPEN['aset']))
    bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
    print('periksa:', len(periksa()), 'butir; selisih tidak nol =', bad)
