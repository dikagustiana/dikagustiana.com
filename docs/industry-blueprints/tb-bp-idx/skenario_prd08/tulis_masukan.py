# Menulis masukan REKAAN PRD-08 (tambak dan pabrik pembekuan hasil perairan rekaan, dua engine), tiga bulan BP Jan-Mar 2027.
#   engine E4 (kohort biologis): tambak - kohort kolam udang intensif, kohort kolam udang tradisional, kohort kolam ikan;
#                                 hasil panen segar dijual ke pasar segar dan pengepul, atau ditransfer ke pabrik sendiri pada harga pokok.
#   engine E3 (konversi rendemen): pabrik pembekuan - udang beku headless besar dan kecil, udang beku kupas, fillet ikan beku;
#                                 bahan segar dari tambak sendiri (transfer) dan dari pemasok; kepala, kulit, dan tulang sebagai produk ikutan.
# Aliran antar-engine: (1) transfer udang dan ikan panen ke pabrik sendiri pada harga pokok (L3 HARGA_TRANSFER_* -> harga kanal
#   'pabrik pengolahan sendiri' E4; L3 HARGA_BAHAN_SENDIRI_* -> harga bahan '... tambak sendiri' E3), dieliminasi lewat
#   L2.IF.PDPT_INTERNAL (PORSI_INTERNAL kanal itu = 1 dari rumus lapis khusus); (2) biaya bersama lapis umum dibagi 25% tambak, 75% pabrik;
#   (3) kanal lapis umum = gabungan kanal kedua engine.
# Kuantitas transfer tidak ditautkan registry (hanya dicek L3 CEK_TRANSFER_UDANG/IKAN): porsi kanal pabrik sendiri di E4 (PORSI_TRANSFER)
#   dihitung dari kebutuhan bahan tambak sendiri pabrik (INPUT_UNIT x porsi bahan; hari stok bahan sendiri nol, stok awal nol) dibagi
#   volume jual hasil segar, dari jalan mesin sementara di akhir berkas ini, ditulis dengan presisi Decimal mesin (34 digit).
# Lapis umum berangkat dari masukan PRD-01 (disalin, anggota dan besaran disesuaikan, seperti PRD-04).
# Paket ini TIDAK punya kunci hitung tangan. Pakai: python3 -I tulis_masukan.py
import csv, os, re
from fractions import Fraction as F

ASAL = '/home/claude/backtest/PRD-01/masukan'
OUT = '/home/claude/backtest/PRD-08'
MAS = OUT + '/masukan'
T = ['2027-01', '2027-02', '2027-03']
K3, E3, E4 = 'L3.PRD08.', 'L2.E3.', 'L2.E4.'

# ------------------------------------------------------------------ anggota
# E4 tambak
H = ['kohort kolam udang intensif', 'kohort kolam udang tradisional', 'kohort kolam ikan']
S4 = ['kolam udang intensif', 'kolam udang tradisional', 'kolam ikan']
M4 = ['pakan pelet', 'kapur dan probiotik persiapan', 'obat dan kimia tambak']
P4 = ['udang panen segar', 'ikan panen segar']
C4 = ['pabrik pengolahan sendiri', 'pasar segar dan pengepul']
G4 = ['SDM tidak langsung', 'staf tambak', 'penyusutan tambak', 'listrik dan aerasi', 'pemeliharaan kolam', 'sanitasi dan biosekuriti',
      'rumah tangga tambak', 'laboratorium kualitas air', 'asuransi tambak']                           # urutan SUSUN_g E4
# E3 pabrik
S3 = ['cuci dan potong kepala atau kupas', 'sortir ukuran', 'pembekuan', 'glazing dan kemas']             # hulu ke hilir
B3 = ['kepala dan kulit udang', 'tulang dan kepala ikan']
P3 = ['udang beku headless ukuran besar', 'udang beku headless ukuran kecil', 'udang beku kupas', 'fillet ikan beku']
C3 = ['pembeli ekspor', 'distributor dalam negeri']
M3 = ['udang segar tambak sendiri', 'udang segar pemasok', 'ikan segar tambak sendiri', 'ikan segar pemasok', 'karton dan kemasan', 'air dan es glazing']
J3 = ['listrik jaringan', 'bahan bakar genset']
G3 = ['SDM tidak langsung', 'staf pabrik', 'penyusutan pabrik', 'listrik pabrik', 'air dan utilitas', 'pemeliharaan mesin', 'pemeliharaan bangunan',
      'rumah tangga pabrik', 'mutu dan sanitasi', 'asuransi pabrik']                                     # urutan SUSUN_g E3
CL1 = C3 + C4                                                                                           # kanal lapis umum: gabungan
INT, TRAD, IKAN = H
KI, KT, KK = S4
UDG, IKN = P4
PABRIK, PASAR = C4
HB, HK, KUP, FIL = P3
EKS, DOM = C3
US, UP, IS_, IP, KARTON, ES = M3
CUCI, SORTIR, BEKU, KEMAS = S3
GANTI = {'mesin proses utama': 'lini pembekuan dan cold storage', 'pengering baru': 'kincir dan pompa tambak baru',
         'kendaraan distribusi': 'truk berpendingin', 'gudang barang jadi': 'cold storage sewaan'}          # anggota lapis umum PRD-01 dinamai ulang
ASET_BARU = 'kolam dan saluran tambak'

# ================================================================== ENGINE E4: tambak (satuan hasil kg)
# Siklus: udang intensif dipanen habis Januari, kolam dikeringkan, ditebar ulang Februari; udang tradisional ditebar Januari (kolam kosong
# sejak panen Desember), panen parsial Maret; ikan panen parsial Januari, panen habis Februari, ditebar ulang Maret.
# Luas kolam diisi hanya di bulan tebar (TEBAR = luas x kepadatan; lihat CATATAN-PAKET.md celah 1).
LUAS = {INT: [0, 30000, 0], TRAD: [150000, 0, 0], IKAN: [0, 0, 20000]}             # m2 ditebar per bulan
KEPADATAN = {INT: 120, TRAD: 12, IKAN: 5}                                         # ekor/m2
KOLAM_KOHORT = {INT: KI, TRAD: KT, IKAN: KK}
ABW_G = {INT: .008, TRAD: .01, IKAN: 10}                                          # gram saat tebar
UMUR_PL = {INT: 12, TRAD: 12, IKAN: 30}
HARGA_BENUR = {INT: 55, TRAD: 40, IKAN: 450}
DITOLAK = {INT: .03, TRAD: .05, IKAN: .02}
PERSIAPAN = {INT: .25, TRAD: .1, IKAN: .15}                                        # kg kapur dan probiotik per m2
FCR = {INT: [1.45, 1.0, 1.1], TRAD: [.7, .8, .9], IKAN: [1.5, 1.5, 1.2]}
ADG_G = {INT: [.22, .07, .16], TRAD: [.12, .12, .12], IKAN: [2, 2.5, 2.5]}
OBAT = {INT: .0000015, TRAD: .0000005, IKAN: .00002}                               # kg per ekor-hari
MORT = {INT: [.035, .06, .04], TRAD: [.15, .06, .05], IKAN: [.02, .03, .05]}
CULL = {INT: [.005, 0, .005], TRAD: [0, 0, 0], IKAN: [0, 0, 0]}
PANEN = {INT: [1, 0, 0], TRAD: [0, 0, .15], IKAN: [.4, 1, 0]}
JAM_ORANG4 = {INT: .0000105, TRAD: .000018, IKAN: .00035}
JML_KOLAM = {KI: 6, KT: 10, KK: 4}; KAP_EKOR = {KI: 650000, KT: 200000, KK: 30000}; ORANG_KOLAM = {KI: 1.5, KT: .5, KK: .5}
KOSONG = {KI: [12, 10, 0], KT: [8, 0, 0], KK: [0, 8, 10]}
JAM_ORANG_HARI4 = 7; HC_HARIAN4 = 4
AERATOR = dict(UNIT_AERATOR=48, DAYA_AERATOR=.75, JAM_AERATOR=620, TARIF_LISTRIK_TAMBAK=1450)
HARGA_PAKAN, HARGA_OBAT, HARGA_KAPUR = [15000, 15000, 15500], 60000, 2500
DIO_BAHAN4 = {'pakan pelet': 10, 'kapur dan probiotik persiapan': 15, 'obat dan kimia tambak': 20}
SELISIH4 = {'pakan pelet': .03}
HARGA_PASAR = {UDG: [74000, 74000, 70000], IKN: 26000}
DIO_SEGAR = {UDG: 1, IKN: 1}; SUSUT_SEGAR = {UDG: .02, IKN: .02}; SUSUT_PROSES4 = {UDG: .01}
DISKON4 = {(UDG, PASAR): .01, (IKN, PASAR): .01}
AFKIR_JUAL = {INT: .8}; HARGA_AFKIR = {INT: 38000}
KAP_NORMAL4 = .65
POOL4_DASAR = {'PEML_KDG': 15000000, 'SANITASI': 8000000, 'RT_FARM': 6000000, 'LAB_KESEHATAN': 5000000, 'ASURANSI_TERNAK': 3000000}
POOL4_TARIF = {'LISTRIK': .06, 'SANITASI': .03}
POOL4_VAR = {'SDM tidak langsung': .2, 'listrik dan aerasi': .6, 'sanitasi dan biosekuriti': .4}
PORSI_BERSAMA4 = .25

# ================================================================== ENGINE E3: pabrik pembekuan (satuan produk kg berat bersih)
# Februari sepi (bulan pendek); Maret ramai (kontrak ekspor baru).
VOL3 = {(HB, EKS): [28000, 24000, 33000], (HB, DOM): [4000, 3500, 5000], (HK, EKS): [14000, 12000, 16500], (HK, DOM): [6000, 5000, 7000],
        (KUP, EKS): [9000, 8000, 11500], (KUP, DOM): [2000, 1800, 2500], (FIL, EKS): [4000, 4500, 4500], (FIL, DOM): [3000, 3500, 3000]}
HARGA3 = {HB: {EKS: 168000, DOM: 155000}, HK: {EKS: 146000, DOM: 138000}, KUP: {EKS: 190000, DOM: 178000}, FIL: {EKS: 82000, DOM: 76000}}
POTONGAN3 = {EKS: .015, DOM: .03}
KLAIM3 = {(HB, EKS): .005, (HK, EKS): .005}
RETUR3 = {(p, DOM): .005 for p in P3}
REND = {HB: [.65, .995, .985, .998], HK: [.63, .995, .985, .998], KUP: [.55, .995, .985, .998], FIL: [.42, .995, .985, .998]}
KOEF = {(HB, 'kepala dan kulit udang'): .33, (HK, 'kepala dan kulit udang'): .35, (KUP, 'kepala dan kulit udang'): .43,
        (FIL, 'tulang dan kepala ikan'): .55}                                       # di tahap cuci dan potong kepala atau kupas
HARGA_IKUTAN = {'kepala dan kulit udang': 4500, 'tulang dan kepala ikan': 2500}; BIAYA_IKUTAN = {b: .1 for b in B3}; DIO_IKUTAN = {b: 3 for b in B3}
JM3 = {SORTIR: .0004, BEKU: .0042, KEMAS: .0012}                                    # jam mesin per kg masuk tahap (semua produk)
JO3 = {HB: [.09, .01, .004, .012], HK: [.11, .012, .004, .012], KUP: [.16, .01, .004, .012], FIL: [.12, .008, .004, .012]}
LINI3 = {CUCI: 1, SORTIR: 1, BEKU: 1, KEMAS: 1}; SHIFT3 = {s: 2 for s in S3}; JAMSHIFT3 = {s: 7.5 for s in S3}
HENTI3 = {CUCI: .03, SORTIR: .04, BEKU: .06, KEMAS: .04}
KAP3 = {CUCI: 700, SORTIR: 2500, BEKU: 240, KEMAS: 830}
ORANG3 = {CUCI: 48, SORTIR: 8, BEKU: 4, KEMAS: 12}; HC_HARIAN3 = 15
BASIS3 = {CUCI: 'BORONG', SORTIR: 'JAM', BEKU: 'BULANAN', KEMAS: 'BORONG'}
BORONG3 = {CUCI: 800, KEMAS: 150}
SHIFT_CAD3 = {BEKU: 1}; BIAYA_SHIFT3 = {BEKU: 30000000}
KAP_NORMAL3 = .85
ENERGI3 = {(CUCI, 'listrik jaringan'): .02, (SORTIR, 'listrik jaringan'): .01, (BEKU, 'listrik jaringan'): .45, (BEKU, 'bahan bakar genset'): .04,
           (KEMAS, 'listrik jaringan'): .03}
HARGA_ENERGI3 = {'listrik jaringan': 1450, 'bahan bakar genset': 4800}
GLAZING = {HB: .1, HK: .12, KUP: .15, FIL: .08}; KARTON_KG = {p: .1 for p in P3}
HARGA_KARTON, HARGA_ES = 12000, 400
HARGA_PEMASOK_UDANG, HARGA_PEMASOK_IKAN = [78000, 78000, 80000], 23000
REJECT = {UP: .02, IP: .03}
SELISIH3 = {KARTON: .01, ES: .02}
DIO_BAHAN3 = {US: 0, UP: 1, IS_: 0, IP: 1, KARTON: 25, ES: 2}
HARI_BDP = {p: 1 for p in P3}; DIO_JADI3 = {HB: 20, HK: 20, KUP: 20, FIL: 15}; SUSUT_COLD = {p: .002 for p in P3}
LUAS3 = {HB: 400, HK: 300, KUP: 300, FIL: 200}
POOL3_DASAR = {'LISTRIK': 35000000, 'AIR': 12000000, 'PEML_MESIN': 15000000, 'PEML_BANG': 5000000, 'RT_PABRIK': 6000000, 'MUTU': 18000000, 'ASURANSI_PABRIK': 4000000}
POOL3_TARIF = {'LISTRIK': 40000, 'AIR': 10000, 'PEML_MESIN': 15000}
POOL3_VAR = {'SDM tidak langsung': .2, 'listrik pabrik': .6, 'air dan utilitas': .5, 'pemeliharaan mesin': .4, 'mutu dan sanitasi': .3}
PORSI_BERSAMA3 = .75
# porsi bahan tambak sendiri per bulan (sisanya pemasok) dan porsi kanal pabrik sendiri di E4, dipilih dari jalan mesin sebelumnya
# (lihat kepala berkas): kebutuhan bahan sendiri = jumlah INPUT_UNIT produk udang (ikan) x porsi; porsi kanal = kebutuhan / JUAL_P E4.
PORSI_SENDIRI = {'udang': [.55, .015, .012], 'ikan': [.8, .9, .05]}
PORSI_TRANSFER = {UDG: ['0.5', '0.5', '0.5'], IKN: ['0.5', '0.5', '0.5']}         # sementara; dihitung ulang di akhir berkas (porsi_transfer)

# ------------------------------------------------------------------ lapis umum: penyesuaian terhadap PRD-01
KK_ = ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK', 'JUAL', 'UMUM']
L1_UBAH = {
 ('L1.9.TARIF_JAM_HARIAN', ''): 22000,
 ('L1.9.HC_DASAR', 'k=LANGSUNG'): 142, ('L1.9.GAJI_POKOK', 'k=LANGSUNG'): 3300000, ('L1.9.TUNJANGAN', 'k=LANGSUNG'): 300000,
 ('L1.9.HC_DASAR', 'k=TIDAK_LANGSUNG'): 14, ('L1.9.GAJI_POKOK', 'k=TIDAK_LANGSUNG'): 3600000,
 ('L1.9.HC_DASAR', 'k=STAF_PABRIK'): 10, ('L1.9.GAJI_POKOK', 'k=STAF_PABRIK'): 7500000,
 ('L1.9.HC_DASAR', 'k=JUAL'): 6, ('L1.9.GAJI_POKOK', 'k=JUAL'): 6000000, ('L1.9.HC_DASAR', 'k=UMUM'): 8, ('L1.9.GAJI_POKOK', 'k=UMUM'): 9000000,
 ('L1.9.IMBALAN_KERJA', ''): 12000000, ('L1.9.BAYAR_PESANGON', ''): 15000000,
 ('L1.8.PROMOSI_DASAR', ''): 20000000,
 ('L1.10.SEWA_KANTOR_DASAR', 'd=keuangan dan umum'): 15000000, ('L1.10.PROFESIONAL_DASAR', 'd=keuangan dan umum'): 25000000,
 ('L1.10.ATK_DASAR', 'd=keuangan dan umum'): 3000000,
 ('L1.11.HARGA_AWAL', 'a=lini pembekuan dan cold storage'): 9000000000, ('L1.11.AKUM_AWAL', 'a=lini pembekuan dan cold storage'): 3600000000,
 ('L1.11.UMUR', 'a=kincir dan pompa tambak baru'): 60, ('L1.11.NILAI_SISA', 'a=kincir dan pompa tambak baru'): 20000000,
 ('L1.11.HARGA_AWAL', 'a=truk berpendingin'): 900000000, ('L1.11.AKUM_AWAL', 'a=truk berpendingin'): 360000000,
 ('L1.11.NILAI_SISA', 'a=truk berpendingin'): 90000000, ('L1.11.HASIL_JUAL', 'a=truk berpendingin'): 480000000,
 ('L1.11.HARGA_AWAL', 'a=peralatan kantor'): 120000000, ('L1.11.AKUM_AWAL', 'a=peralatan kantor'): 60000000,
 ('L1.12.BAYAR_SEWA', 'l=cold storage sewaan'): 60000000, ('L1.12.PREPAID_BAYAR', ''): 60000000,
 ('L1.12.BUNGA_PCT', 'f=kredit investasi'): .11, ('L1.12.BUNGA_PCT', 'f=rekening koran'): .13,
 ('L1.12.ANGSURAN', 'f=kredit investasi'): 100000000, ('L1.12.PLAFON', 'f=rekening koran'): 6000000000, ('L1.12.KAS_MIN', ''): 2500000000,
 ('L1.13.PORSI_PPN_MASUKAN', ''): .15,
 ('L1.13.PPH25', ''): 60000000, ('L1.13.KOREKSI', ''): 5000000, ('L1.15.PDPT_BUNGA', ''): 1500000, ('L1.15.LAIN_LAIN', ''): 3000000,
 ('L1.13.DIVIDEN', ''): 1000000000, ('L1.14.DPO_BAHAN', ''): 7,
}
L1_CAPEX = {'2027-01': 300000000, '2027-02': 200000000}            # kincir dan pompa tambak baru
ASET_BARU_ISI = dict(TUJUAN='PABRIK', UMUR=180, TGL='2021-07', HARGA_AWAL=6000000000, AKUM_AWAL=1800000000)
KANAL_L1 = {  # per kanal: kirim per kg, komisi, listing per bulan, CKPN, DSO, porsi kena PPN (kanal pabrik sendiri: tidak diisi)
 EKS: (1800, .01, 0, .005, 45, 0), DOM: (900, 0, 15000000, .01, 21, 1), PASAR: (250, 0, 0, .005, 3, 0)}

# ------------------------------------------------------------------ saldo pembuka 31 Des 2026
POP0 = {INT: dict(POP=2850000, MASUK_KUM=3600000, KELUAR_KUM=750000, UMUR=95, BOBOT=F(19, 1000), BIO=2900000000),
        TRAD: dict(POP=0, MASUK_KUM=1600000, KELUAR_KUM=600000, UMUR=0, BOBOT=0, BIO=0),
        IKAN: dict(POP=90000, MASUK_KUM=100000, KELUAR_KUM=10000, UMUR=110, BOBOT=F(42, 100), BIO=640000000)}
STOK4 = {'pakan pelet': (12000, 12000 * 15000), 'kapur dan probiotik persiapan': (6000, 6000 * 2500), 'obat dan kimia tambak': (400, 400 * 60000)}
HASIL0 = {UDG: (1500, 1500 * 50000), IKN: (500, 500 * 19000)}
STOK3 = {US: (0, 0), UP: (3000, 3000 * 79600), IS_: (0, 0), IP: (600, 600 * 23700), KARTON: (8000, 8000 * 12000), ES: (5000, 5000 * 400)}
WIP3 = {HB: 110000000, HK: 70000000, KUP: 45000000, FIL: 15000000}
FG3 = {HB: (21000, 21000 * 123000), HK: (13000, 13000 * 97000), KUP: (7000, 7000 * 142000), FIL: (3500, 3500 * 55000)}
IK3 = {'kepala dan kulit udang': (5000, 5000 * 4000), 'tulang dan kepala ikan': (1000, 1000 * 2200)}
PIUTANG0 = {EKS: 11500000000, DOM: 1000000000, PASAR: 30000000}
O = dict(kas=3500000000, prepaid=30000000, akrual=60000000, utang_bahan=1700000000, utang_lain=300000000, imbalan=450000000, ppn=120000000,
         modal=15000000000, ki=6000000000, rk=1500000000,
         gaji={'LANGSUNG': 75000000, 'TIDAK_LANGSUNG': 8000000, 'STAF_PABRIK': 12000000, 'JUAL': 6000000, 'UMUM': 11000000},
         bpjs={'LANGSUNG': 18000000, 'TIDAK_LANGSUNG': 2000000, 'STAF_PABRIK': 3000000, 'JUAL': 1500000, 'UMUM': 2500000},
         thr={'LANGSUNG': 380000000, 'TIDAK_LANGSUNG': 40000000, 'STAF_PABRIK': 60000000, 'JUAL': 27000000, 'UMUM': 55000000})


# ================================================================== tulis
def num(v):
    if isinstance(v, str): return v
    v = F(v) if not isinstance(v, F) else v
    if v.denominator == 1: return str(v.numerator)
    return f"{float(v):.12f}".rstrip('0').rstrip('.')

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)

def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())
def ren(s):
    for a, b in GANTI.items(): s = s.replace('=' + a, '=' + b)
    return s

os.makedirs(MAS, exist_ok=True)
W(MAS + '/periode.csv', ['periode', 'hari_kalender', 'status'], [r.values() for r in csv.DictReader(open(ASAL + '/periode.csv'))])

ang = [['c', 'L1', c, ''] for c in CL1]
ang += [['h', 'E4', h, ''] for h in H] + [['s', 'E4', s, ''] for s in S4] + [['m', 'E4', m, ''] for m in M4] + [['p', 'E4', p, ''] for p in P4]
ang += [['c', 'E4', c, ''] for c in C4] + [['g', 'E4', g, ''] for g in G4]
ang += [['p', 'E3', p, ''] for p in P3] + [['c', 'E3', c, ''] for c in C3] + [['s', 'E3', s, f'L2.E3.BASIS_UPAH={BASIS3[s]}'] for s in S3]
ang += [['m', 'E3', m, ''] for m in M3] + [['b', 'E3', b, ''] for b in B3] + [['j', 'E3', j, ''] for j in J3] + [['g', 'E3', g, ''] for g in G3]
for r in csv.DictReader(open(ASAL + '/anggota.csv')):
    if r['dimensi'] in 'kudalf':
        ang.append([r['dimensi'], r['lingkup'], GANTI.get(r['anggota'], r['anggota']), r['atribut']])
        if r['anggota'] == 'mesin proses utama': ang.append(['a', 'L1', ASET_BARU, 'L1.11.TUJUAN=PABRIK'])
W(MAS + '/anggota.csv', ['dimensi', 'lingkup', 'anggota', 'atribut'], ang)

IS = []
def add(i, x, per, v): IS.append([i, x, per, v if isinstance(v, str) and not re.fullmatch(r'-?\d+(\.\d+)?', v) else num(v)])
def addt(i, x, vs):
    if not isinstance(vs, list): vs = [vs] * len(T)
    if len(set(vs)) == 1: add(i, x, '*', vs[0])
    else:
        for t, v in zip(T, vs): add(i, x, t, v)

# lapis umum dari PRD-01: anggota dinamai ulang, besaran disesuaikan; baris berkanal ditulis ulang
for r in csv.DictReader(open(ASAL + '/isian.csv')):
    if not r['id'].startswith('L1.') or 'c=' in r['indeks']: continue
    x = ren(r['indeks']); k = (r['id'], x)
    if r['id'] == 'L1.11.CAPEX': continue
    add(r['id'], x, r['periode'], L1_UBAH.get(k, L1_UBAH.get((r['id'], ''), r['nilai']) if r['indeks'] == '' else L1_UBAH.get(k, r['nilai'])))
for t, v in L1_CAPEX.items(): add('L1.11.CAPEX', 'a=kincir dan pompa tambak baru', t, v)
for k, v in ASET_BARU_ISI.items(): add('L1.11.' + k, ix(a=ASET_BARU), '*', v)
for c, (kirim, kom, lst, ck, dso, ppn) in KANAL_L1.items():
    add('L1.8.KIRIM_UNIT', ix(c=c), '*', kirim)
    if kom: add('L1.8.KOMISI_PCT', ix(c=c), '*', kom)
    if lst:
        for t in T: add('L1.8.LISTING', ix(c=c), t, lst)
    add('L1.14.CKPN_PCT', ix(c=c), '*', ck); add('L1.14.DSO', ix(c=c), '*', dso); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', ppn)

# ---------- E4 dan lapis khususnya: isi pada lapis paling khusus
for h in H:
    addt(K3 + 'LUAS_KOLAM', ix(h=h), LUAS[h]); add(K3 + 'KEPADATAN', ix(h=h), '*', KEPADATAN[h]); add(K3 + 'KOLAM_KOHORT', ix(h=h), '*', KOLAM_KOHORT[h])
    add(K3 + 'PERSIAPAN_M2', ix(h=h, m='kapur dan probiotik persiapan'), '*', PERSIAPAN[h])
    add(K3 + 'ABW_BENUR_G', ix(h=h), '*', ABW_G[h]); add(K3 + 'UMUR_PL', ix(h=h), '*', UMUR_PL[h]); add(K3 + 'HARGA_BENUR', ix(h=h), '*', HARGA_BENUR[h])
    add(K3 + 'BENUR_DITOLAK_PCT', ix(h=h), '*', DITOLAK[h]); add(K3 + 'PORSI_KAPITAL_KOLAM', ix(h=h), '*', 1)
    addt(K3 + 'FCR_RENCANA', ix(h=h), FCR[h]); addt(K3 + 'ADG_G', ix(h=h), ADG_G[h]); add(K3 + 'OBAT_EKOR_HARI', ix(h=h), '*', OBAT[h])
    add(K3 + 'JAM_ORANG_KOLAM', ix(h=h), '*', JAM_ORANG4[h]); addt(K3 + 'MORT_BULANAN', ix(h=h), MORT[h])
    if any(CULL[h]): addt(K3 + 'CULL_PANEN_DINI', ix(h=h), CULL[h])
    addt(K3 + 'PORSI_PANEN_KOLAM', ix(h=h), PANEN[h])
    add(K3 + 'BAURAN_PANEN_PRODUK', ix(h=h, p=IKN if h == IKAN else UDG), '*', 1)
    add(E4 + 'PORSI_BULAN', ix(h=h), '*', .5)
    if h in AFKIR_JUAL: add(E4 + 'PORSI_AFKIR_JUAL', ix(h=h), '*', AFKIR_JUAL[h]); add(E4 + 'HARGA_AFKIR', ix(h=h), '*', HARGA_AFKIR[h])
for s in S4:
    addt(K3 + 'KOSONG_KOLAM', ix(s=s), KOSONG[s]); add(K3 + 'JML_KOLAM', ix(s=s), '*', JML_KOLAM[s]); add(K3 + 'KAP_EKOR_KOLAM', ix(s=s), '*', KAP_EKOR[s])
    add(K3 + 'ORANG_PER_KOLAM', ix(s=s), '*', ORANG_KOLAM[s]); add(E4 + 'JAM_ORANG_HARI', ix(s=s), '*', JAM_ORANG_HARI4)
add(E4 + 'HC_HARIAN', '', '*', HC_HARIAN4)
for k, v in AERATOR.items(): add(K3 + k, '', '*', v)
addt(K3 + 'HARGA_PAKAN', '', HARGA_PAKAN); add(K3 + 'HARGA_OBAT', '', '*', HARGA_OBAT); add(K3 + 'HARGA_KAPUR', '', '*', HARGA_KAPUR)
for m, v in DIO_BAHAN4.items(): add(K3 + 'DIO_BAHAN_TAMBAK', ix(m=m), '*', v)
for m, v in SELISIH4.items(): add(E4 + 'SELISIH_PAKAI', ix(m=m), '*', v)
add(E4 + 'TANDA_PAKAN', ix(m='pakan pelet'), '*', 1)
for p in P4:
    addt(K3 + 'HARGA_PASAR_SEGAR', ix(p=p), HARGA_PASAR[p]); add(K3 + 'DIO_HASIL_SEGAR', ix(p=p), '*', DIO_SEGAR[p])
    add(K3 + 'SUSUT_HASIL_SEGAR', ix(p=p), '*', SUSUT_SEGAR[p])
    if p in SUSUT_PROSES4: add(E4 + 'SUSUT_PROSES', ix(p=p), '*', SUSUT_PROSES4[p])
    for t, v in zip(T, PORSI_TRANSFER[p]):
        add(K3 + 'PORSI_KANAL_PANEN', ix(p=p, c=PABRIK), t, v)
        add(K3 + 'PORSI_KANAL_PANEN', ix(p=p, c=PASAR), t, str(1 - __import__('decimal').Decimal(v)))
for (p, c), v in DISKON4.items(): add(E4 + 'DISKON_PCT', ix(p=p, c=c), '*', v)
add(E4 + 'KAP_NORMAL', '', '*', KAP_NORMAL4)
add(K3 + 'PORSI_BERSAMA_E4', '', '*', PORSI_BERSAMA4)
for g, v in POOL4_DASAR.items(): add(E4 + f'POOL_{g}_DASAR', '', '*', v)
for g, v in POOL4_TARIF.items(): add(E4 + f'POOL_{g}_TARIF', '', '*', v)
for g, v in POOL4_VAR.items(): add(E4 + 'POOL_VAR_PCT', ix(g=g), '*', v)

# ---------- E3 dan lapis khususnya
for (p, c), vs in VOL3.items():
    addt(K3 + 'VOL_JUAL_BEKU', ix(p=p, c=c), vs)
    add(K3 + 'HARGA_JUAL_BEKU', ix(p=p, c=c), '*', HARGA3[p][c]); add(K3 + 'POTONGAN_MUTU', ix(p=p, c=c), '*', POTONGAN3[c])
for (p, c), v in KLAIM3.items(): add(E3 + 'KLAIM_PCT', ix(p=p, c=c), '*', v)
for (p, c), v in RETUR3.items(): add(E3 + 'RETUR_PCT', ix(p=p, c=c), '*', v)
for p in P3:
    for s, r in zip(S3, REND[p]): add(K3 + 'REND_TAHAP', ix(p=p, s=s), '*', r)
    for s, v in zip(S3, JO3[p]): add(K3 + 'JAM_ORANG_KG', ix(p=p, s=s), '*', v)
    for s, v in JM3.items(): add(K3 + 'JAM_MESIN_KG', ix(p=p, s=s), '*', v)
    for (s, j), v in ENERGI3.items(): add(K3 + 'ENERGI_KG', ix(p=p, s=s, j=j), '*', v)
    jenis = 'ikan' if p == FIL else 'udang'
    sendiri, pemasok = (IS_, IP) if p == FIL else (US, UP)
    addt(K3 + 'PORSI_BAHAN_MASUK', ix(p=p, m=sendiri), PORSI_SENDIRI[jenis])
    addt(K3 + 'PORSI_BAHAN_MASUK', ix(p=p, m=pemasok), [str(1 - __import__('decimal').Decimal(str(v))) for v in PORSI_SENDIRI[jenis]])
    add(K3 + 'HARI_BDP', ix(p=p), '*', HARI_BDP[p]); add(K3 + 'DIO_JADI_L3', ix(p=p), '*', DIO_JADI3[p]); add(K3 + 'SUSUT_COLD', ix(p=p), '*', SUSUT_COLD[p])
    add(K3 + 'GLAZING_PCT', ix(p=p), '*', GLAZING[p]); add(K3 + 'KARTON_PER_KG', ix(p=p), '*', KARTON_KG[p])
    add(E3 + 'LUAS_PRODUK', ix(p=p), '*', LUAS3[p])
for (p, b), v in KOEF.items(): add(K3 + 'KOEF_IKUTAN_TAHAP', ix(p=p, b=b, s=CUCI), '*', v)
for b in B3:
    add(K3 + 'HARGA_IKUTAN_L3', ix(b=b), '*', HARGA_IKUTAN[b]); add(K3 + 'BIAYA_JUAL_IKUTAN', ix(b=b), '*', BIAYA_IKUTAN[b]); add(K3 + 'DIO_IKUTAN_L3', ix(b=b), '*', DIO_IKUTAN[b])
for s in S3:
    add(K3 + 'LINI_TAHAP', ix(s=s), '*', LINI3[s]); add(K3 + 'SHIFT_TAHAP', ix(s=s), '*', SHIFT3[s]); add(K3 + 'JAM_SHIFT_TAHAP', ix(s=s), '*', JAMSHIFT3[s])
    add(K3 + 'HENTI_TAHAP', ix(s=s), '*', HENTI3[s]); add(K3 + 'KAP_JAM_TAHAP', ix(s=s), '*', KAP3[s]); add(K3 + 'ORANG_PER_LINI_TAHAP', ix(s=s), '*', ORANG3[s])
    add(K3 + 'BASIS_UPAH_TAHAP', ix(s=s), '*', BASIS3[s])
    if s in BORONG3: add(K3 + 'TARIF_BORONG_TAHAP', ix(s=s), '*', BORONG3[s])
for s, v in SHIFT_CAD3.items(): add(E3 + 'SHIFT_CADANGAN', ix(s=s), '*', v)
for s, v in BIAYA_SHIFT3.items(): add(E3 + 'BIAYA_SHIFT_DASAR', ix(s=s), '*', v)
add(E3 + 'HC_HARIAN', '', '*', HC_HARIAN3); add(E3 + 'KAP_NORMAL', '', '*', KAP_NORMAL3)
for j, v in HARGA_ENERGI3.items(): add(K3 + 'HARGA_ENERGI_L3', ix(j=j), '*', v)
add(K3 + 'HARGA_KARTON', '', '*', HARGA_KARTON); add(K3 + 'HARGA_ES', '', '*', HARGA_ES)
addt(K3 + 'HARGA_PEMASOK_UDANG', '', HARGA_PEMASOK_UDANG); add(K3 + 'HARGA_PEMASOK_IKAN', '', '*', HARGA_PEMASOK_IKAN)
for m, v in REJECT.items(): add(K3 + 'REJECT_PEMASOK_PCT', ix(m=m), '*', v)
for m, v in SELISIH3.items(): add(E3 + 'SELISIH_PAKAI', ix(m=m), '*', v)
for m, v in DIO_BAHAN3.items(): add(K3 + 'DIO_BAHAN_PABRIK', ix(m=m), '*', v)
add(K3 + 'PORSI_BERSAMA_E3', '', '*', PORSI_BERSAMA3)
for g, v in POOL3_DASAR.items(): add(E3 + f'POOL_{g}_DASAR', '', '*', v)
for g, v in POOL3_TARIF.items(): add(E3 + f'POOL_{g}_TARIF', '', '*', v)
for g, v in POOL3_VAR.items(): add(E3 + 'POOL_VAR_PCT', ix(g=g), '*', v)
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ------------------------------------------------------------------ saldo_awal dan tb_awal
SA = []
def sa(i, x, v): SA.append([i, x, num(v)])
ckpn = {c: F(PIUTANG0[c]) * F(str(KANAL_L1[c][3])) for c in PIUTANG0}
sa('L1.15.KAS', '', O['kas'])
for c in CL1: sa('L1.14.PIUTANG', ix(c=c), PIUTANG0.get(c, 0)); sa('L1.14.CKPN_SALDO', ix(c=c), ckpn.get(c, 0))
for h in H:
    d = POP0[h]
    sa(E4 + 'POP', ix(h=h), d['POP']); sa(E4 + 'MASUK_KUM', ix(h=h), d['MASUK_KUM']); sa(E4 + 'KELUAR_KUM', ix(h=h), d['KELUAR_KUM'])
    sa(E4 + 'UMUR', ix(h=h), d['UMUR']); sa(E4 + 'BOBOT', ix(h=h), d['BOBOT']); sa(E4 + 'KG_HIDUP', ix(h=h), d['POP'] * d['BOBOT'])
    sa(E4 + 'HASIL_KG_KUM', ix(h=h), 0); sa(E4 + 'BIO_BIAYA', ix(h=h), d['BIO']); sa(E4 + 'ADJ_NW', ix(h=h), 0)
for m in M4: sa(E4 + 'STOK_UNIT', ix(m=m), STOK4[m][0]); sa(E4 + 'SALDO_BAHAN', ix(m=m), STOK4[m][1])
for p in P4: sa(E4 + 'STOK_KG', ix(p=p), HASIL0[p][0]); sa(E4 + 'SALDO_HASIL', ix(p=p), HASIL0[p][1])
sa(E4 + 'UTANG_PLASMA', '', 0)
for m in M3: sa(E3 + 'STOK_UNIT', ix(m=m), STOK3[m][0]); sa(E3 + 'SALDO_BAHAN', ix(m=m), STOK3[m][1])
for p in P3: sa(E3 + 'SALDO_WIP', ix(p=p), WIP3[p]); sa(E3 + 'STOK_JADI_UNIT', ix(p=p), FG3[p][0]); sa(E3 + 'SALDO_JADI', ix(p=p), FG3[p][1])
for b in B3: sa(E3 + 'STOK_IKUTAN_UNIT', ix(b=b), IK3[b][0]); sa(E3 + 'SALDO_IKUTAN', ix(b=b), IK3[b][1])
isi = {(r[0], r[1]): r[3] for r in IS}
ASET = [a for t, _, a, _ in ang if t == 'a']
harga = {a: F(isi.get(('L1.11.HARGA_AWAL', ix(a=a)), 0)) for a in ASET}
akum = {a: F(isi.get(('L1.11.AKUM_AWAL', ix(a=a)), 0)) for a in ASET}
for a in ASET: sa('L1.11.HARGA', ix(a=a), harga[a]); sa('L1.11.AKUM', ix(a=a), akum[a]); sa('L1.11.ADP', ix(a=a), 0)
sa('L1.12.PINJAMAN', ix(f='kredit investasi'), O['ki']); sa('L1.12.PINJAMAN', ix(f='rekening koran'), O['rk'])
sa('L1.12.ROU', ix(l='cold storage sewaan'), 0); sa('L1.12.LIAB_SEWA', ix(l='cold storage sewaan'), 0)
sa('L1.12.PREPAID_SALDO', '', O['prepaid']); sa('L1.12.AKRUAL', '', O['akrual']); sa('L1.12.PROVISI', '', 0)
sa('L1.14.UTANG_BAHAN', '', O['utang_bahan']); sa('L1.14.UTANG_LAIN', '', O['utang_lain'])
for k in KK_:
    sa('L1.9.UTANG_GAJI', ix(k=k), O['gaji'][k]); sa('L1.9.UTANG_BPJS', ix(k=k), O['bpjs'][k])
    sa('L1.9.UTANG_THR', ix(k=k), O['thr'][k]); sa('L1.9.UTANG_BONUS', ix(k=k), 0)
sa('L1.9.LIAB_IMBALAN', '', O['imbalan']); sa('L1.13.SALDO_PPN', '', O['ppn']); sa('L1.13.UTANG_PPH', '', 0)
sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', 0); sa('L1.13.MODAL', '', O['modal'])
jml_nilai = lambda d: sum(F(v) for _, v in d.values())
TB0 = [('KAS', O['kas']), ('PIUTANG', sum(PIUTANG0.values())), ('CKPN', -sum(ckpn.values())), ('PREPAID', O['prepaid']),
       ('PERS_BAHAN', jml_nilai(STOK3) + jml_nilai(STOK4)), ('PERS_WIP', sum(WIP3.values())), ('PERS_JADI', jml_nilai(FG3)), ('PERS_IKUTAN', jml_nilai(IK3)),
       ('PERS_PANEN', jml_nilai(HASIL0)), ('ASET_BIO_BIAYA', sum(POP0[h]['BIO'] for h in H)),
       ('ASET_TETAP', sum(harga.values())), ('AKUM', -sum(akum.values())),
       ('UTANG_USAHA', -O['utang_bahan']), ('UTANG_LAIN', -O['utang_lain']), ('AKRUAL', -O['akrual']),
       ('UTANG_THR', -sum(O['thr'].values())), ('UTANG_GAJI', -sum(O['gaji'].values())), ('UTANG_BPJS', -sum(O['bpjs'].values())),
       ('LIAB_IMBALAN', -O['imbalan']), ('UTANG_PPN', -O['ppn']), ('UTANG_BANK', -(O['ki'] + O['rk'])), ('MODAL', -O['modal'])]
laba = sum(F(v) for _, v in TB0)                     # saldo laba ditahan = penyeimbang neraca pembuka
assert laba > 0, laba
TB0.append(('SALDO_LABA', -laba))
sa('L1.13.SALDO_LABA', '', laba); sa('L1.13.AKUM_OCI', '', 0)
W(MAS + '/saldo_awal.csv', ['id', 'indeks', 'nilai'], SA)
W(MAS + '/tb_awal.csv', ['akun', 'nilai'], [[a, num(v)] for a, v in TB0])

# ------------------------------------------------------------------ pemeriksaan berkas
assert sum(F(v) for _, v in TB0) == 0
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', 'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L1.12.PINJAMAN': 'UTANG_BANK',
         'L1.12.PREPAID_SALDO': 'PREPAID', 'L1.12.AKRUAL': 'AKRUAL', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA', 'L1.14.UTANG_LAIN': 'UTANG_LAIN',
         'L1.9.UTANG_GAJI': 'UTANG_GAJI', 'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR', 'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN',
         'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.MODAL': 'MODAL', 'L1.13.SALDO_LABA': 'SALDO_LABA', E3 + 'SALDO_IKUTAN': 'PERS_IKUTAN',
         E3 + 'SALDO_BAHAN': 'PERS_BAHAN', E4 + 'SALDO_BAHAN': 'PERS_BAHAN', E3 + 'SALDO_WIP': 'PERS_WIP', E3 + 'SALDO_JADI': 'PERS_JADI',
         E4 + 'SALDO_HASIL': 'PERS_PANEN', E4 + 'BIO_BIAYA': 'ASET_BIO_BIAYA'}
kuantitas = {E3 + 'STOK_UNIT', E3 + 'STOK_JADI_UNIT', E3 + 'STOK_IKUTAN_UNIT', E4 + 'STOK_UNIT', E4 + 'STOK_KG'} | \
            {E4 + x for x in ('POP', 'MASUK_KUM', 'KELUAR_KUM', 'UMUR', 'BOBOT', 'KG_HIDUP')}
jml = {}
for i, x, v in SA:
    if i in mapsa: jml[mapsa[i]] = jml.get(mapsa[i], 0) + F(v)
    else: assert F(v) == 0 or i in kuantitas, i
for a, v in TB0: assert abs(jml[a]) == abs(F(v)), (a, jml[a], v)
rd = lambda f: list(csv.DictReader(open(OUT + '/' + f, encoding='utf-8')))
di = {r['id']: r for r in rd('DAFTAR-INPUT.csv')}
for i, x, per, v in IS:
    assert i in di, i
    dims = [d for d in di[i]['dimensi'].split(',') if d and d != '-']
    assert ([kv.split('=')[0] for kv in x.split('|')] if x else []) == dims, (i, x, dims)
    assert di[i]['tipe'] == 'ASUMSI' or i.startswith('L1.11.'), (i, di[i]['tipe'])   # register aset tetap pembuka (K-06)
ps = {r['id']: r for r in rd('POS-SALDO.csv')}
for i, x, v in SA:
    dims = [d for d in ps[i]['dimensi'].split(',') if d and d != '-']
    assert ([kv.split('=')[0] for kv in x.split('|')] if x else []) == dims, (i, x, dims)
# anggota per lingkup: tiap indeks isian harus anggota lingkup engine barisnya (L3 mengikuti engine tujuan masuk_ke atau rujukan balik)
lk_ang = {}
for d, lk, a, _ in ang: lk_ang.setdefault(d, {}).setdefault(lk, set()).add(a)
L3_E4 = {'KEPADATAN', 'PERSIAPAN_M2', 'ABW_BENUR_G', 'FCR_RENCANA', 'ADG_G'}
def lingkup(i):
    if i.startswith('L2.E'): return i.split('.')[1]
    if i.startswith(K3):
        mk = di[i]['masuk_ke']
        if mk: return mk.split('.')[1]
        return 'E4' if i[len(K3):] in L3_E4 else 'E3'
    return 'L1'
for row in IS + [[r[0], r[1]] for r in SA]:
    for kv in filter(None, row[1].split('|')):
        d, v = kv.split('=', 1); lks = lk_ang[d]
        lk = lingkup(row[0]) if lingkup(row[0]) in lks else 'L1'
        assert v in lks[lk], (row[0], kv, lk)
akun_ok = {r['kunci'] for r in rd('AKUN-TB.csv')}
for a, _ in TB0: assert a in akun_ok, a
# lapis paling khusus: tidak ada sel engine yang diisi padahal punya pengisi lapis 3
reg = list(csv.DictReader(open(OUT + '/paket/registry-L3-PRD-08.csv', encoding='utf-8')))
isi_engine = {(i, x) for i, x, _, _ in IS if i.startswith('L2.E')}
for r in reg:
    if r['tipe'] == 'DIMENSI': continue
    for tuj in filter(None, [r['masuk_ke']]):
        mm = re.match(r'(L2\.E\d+\.\w+)(?:\[(.*)\])?', tuj); tid, sel = mm.group(1), mm.group(2) or ''
        tetap = dict(kv.split('=', 1) for kv in sel.split(',') if '=' in kv)
        for i, x in isi_engine:
            if i != tid: continue
            dx = dict(kv.split('=', 1) for kv in x.split('|') if kv)
            assert not all(dx.get(k) == v for k, v in tetap.items()), ('isi di lapis 3', i, x, r['id'])

# ------------------------------------------------------------------ porsi kanal pabrik sendiri (E4) = kebutuhan bahan sendiri pabrik / JUAL_P
# Jalan mesin sementara ke /tmp/p08_porsi; kebutuhan dan JUAL_P tidak bergantung pada porsi ini, jadi satu kali cukup.
import subprocess, decimal
decimal.getcontext().prec = 34
subprocess.run(['python3', '-I', '/home/claude/mesin/hitung.py', OUT + '/paket', MAS, '/tmp/p08_porsi'], check=True, stdout=subprocess.DEVNULL)
hasil = {(r['id'], r['indeks'], r['periode']): r['nilai'] for r in csv.DictReader(open('/tmp/p08_porsi/hasil.csv'))}
D = decimal.Decimal
for p, prods, jenis in ((UDG, (HB, HK, KUP), 'udang'), (IKN, (FIL,), 'ikan')):
    for n, t in enumerate(T):
        butuh = sum(D(hasil[(E3 + 'INPUT_UNIT', ix(p=q), t)]) for q in prods) * D(str(PORSI_SENDIRI[jenis][n]))
        jual = D(hasil[(E4 + 'JUAL_P', ix(p=p), t)])
        assert 0 < butuh <= jual, (p, t, butuh, jual)
        PORSI_TRANSFER[p][n] = format(butuh / jual, 'f')
IS = [r for r in IS if r[0] != K3 + 'PORSI_KANAL_PANEN']
for p in P4:
    for t, v in zip(T, PORSI_TRANSFER[p]):
        add(K3 + 'PORSI_KANAL_PANEN', ix(p=p, c=PABRIK), t, v); add(K3 + 'PORSI_KANAL_PANEN', ix(p=p, c=PASAR), t, format(1 - D(v), 'f'))
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)
print('porsi kanal pabrik sendiri', {p: [v[:8] for v in PORSI_TRANSFER[p]] for p in P4})
print('isian', len(IS), '| saldo_awal', len(SA), '| tb_awal', len(TB0), 'jumlah', sum(F(v) for _, v in TB0), '| saldo laba pembuka', num(laba))
