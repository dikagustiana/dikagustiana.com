# Menulis masukan REKAAN PRD-20 (industri kayu olahan dan mebel rekaan dengan dua engine), tiga bulan BP Jan-Mar 2027.
#   engine E3 (konversi rendemen): unit kayu olahan - papan kayu kering; satuan meter kubik papan.
#     Tahap: penggergajian (sebetan dan serbuk jadi produk ikutan), pengeringan kiln (papan pecah/melengkung susut).
#   engine E2 (produksi diskret): unit mebel - mebel ruang makan, mebel ruang tidur, lemari dan rak; satuan buah.
#     Tahap: komponen, perakitan, ampelas dan finishing, kemas.
# Aliran antar-engine: (1) unit kayu olahan menjual papan kayu kering ke unit mebel lewat kanal 'transfer ke produksi mebel'
# (PORSI_INTERNAL_E3 = 1). Volume dan harga transfer TIDAK diisi: registry lapis khusus menautkannya sendiri (TRANSFER_VOL = beli papan
# unit mebel, TRANSFER_HARGA = biaya per m3 papan, TRANSFER_HARGA_E2 = harga beli papan di unit mebel). Penjualan ini dieliminasi di lapis
# umum. (2) biaya bersama lapis umum (SDM langsung, SDM pabrik, penyusutan pabrik) dibagi 35% kayu olahan dan 65% mebel.
# (3) kanal: registry memisah kanal per engine (kayu olahan: pihak luar + transfer; mebel: ekspor, lokal, proyek); lapis umum membaca
# L2.IF.* per kanal dari gabungan kedua engine.
# Lapis umum berangkat dari masukan PRD-01 (disalin, anggota dan besaran disesuaikan, seperti PRD-15). Pola isian dari PRD-15.
# Paket ini TIDAK punya kunci hitung tangan. Pakai: python3 -I tulis_masukan.py
import csv, os, re, sys
from fractions import Fraction as F

ASAL = '/home/claude/backtest/PRD-01/masukan'
OUT = '/home/claude/backtest/PRD-20'
MAS = OUT + '/masukan'
T = ['2027-01', '2027-02', '2027-03']
K3, E3, E2 = 'L3.PRD20.', 'L2.E3.', 'L2.E2.'

# ------------------------------------------------------------------ anggota (catatan DIMENSI registry lapis khusus)
LUAR, INT = 'penjualan kayu olahan ke pihak luar', 'transfer ke produksi mebel'
EKS, LOK, PRY = 'ekspor per kontainer', 'pembeli lokal dan toko mebel', 'proyek dan institusi'
C3, C2 = [LUAR, INT], [EKS, LOK, PRY]
C = C3 + C2                                            # lapis umum: gabungan kanal kedua engine
PAPAN = 'papan kayu kering'
P3 = [PAPAN]
S3 = ['penggergajian', 'pengeringan kiln']; GRG, KLN = S3
KB, BPN = 'kayu bulat', 'bahan penolong penggergajian'
M3 = [KB, BPN]
J3 = ['listrik', 'panas boiler']
B3 = ['sebetan dan serbuk']; SEB = B3[0]
P2 = ['mebel ruang makan', 'mebel ruang tidur', 'lemari dan rak']; MKN, TDR, LMR = P2
S2 = ['komponen', 'perakitan', 'ampelas dan finishing', 'kemas']; KMP, RKT, FIN, KMS = S2
HW, LEM, CAT, AMP, KMB = 'hardware dan fitting', 'lem', 'cat dan bahan finishing', 'amplas dan thinner', 'kemasan dan karton mebel'
M2 = [PAPAN, HW, LEM, CAT, AMP, KMB]
KEL2 = {PAPAN: 'INTERNAL', HW: 'BELI', LEM: 'BELI', CAT: 'BELI', AMP: 'BELI', KMB: 'BELI'}
J2 = ['listrik', 'udara tekan']
G = ['SDM tidak langsung', 'staf pabrik', 'penyusutan pabrik', 'listrik pabrik', 'air dan utilitas', 'pemeliharaan mesin', 'pemeliharaan bangunan',
     'rumah tangga pabrik', 'mutu dan laboratorium', 'asuransi pabrik']                     # urutan SUSUN_g kedua engine
BASIS3 = {GRG: 'BORONG', KLN: 'BULANAN'}
BASIS2 = {KMP: 'JAM', RKT: 'BORONG', FIN: 'JAM', KMS: 'BULANAN'}      # perakitan diisi lewat L3 BASIS_UPAH_RAKIT
GANTI = {'mesin proses utama': 'lini gergaji dan kiln', 'pengering baru': 'mesin komponen CNC baru', 'kendaraan distribusi': 'truk angkut',
         'gudang barang jadi': 'gudang kontainer sewaan'}              # anggota lapis umum PRD-01 yang dinamai ulang

# ================================================================== ENGINE E3: kayu olahan (satuan m3 papan)
# Februari sepi (musim hujan, bulan pendek): penjualan papan ke luar turun; Maret ramai.
VOL3 = {(PAPAN, LUAR): [240, 150, 300]}               # m3 papan ke pihak luar; kanal transfer diisi registry (TRANSFER_VOL)
HARGA3 = {(PAPAN, LUAR): 7800000}
TRADE3 = {LUAR: .03}                                  # transfer tanpa program dagang (harga = biaya)
RETUR3 = {(PAPAN, LUAR): .005}
KLAIM3 = {(PAPAN, LUAR): .004}
PORSI_INTERNAL3 = 1
RESEP_MASUK3 = {KB: 1, BPN: 1}                        # per m3 kayu bulat masuk gergaji: 1 m3 kayu bulat, 1 paket bahan penolong
PO3 = {KB: [2300000, 2300000, 2380000], BPN: 42000}
ONGKOS3 = {KB: 170000, BPN: 0}
POTONG3 = {KB: 90000}; PORSI_POTONG3 = {KB: .4}       # potongan lot kayu bulat bergerowong
SUSUT_TERIMA3 = {KB: .02}                             # selisih ukur surat angkut terhadap diterima
HARI_STOK3 = {KB: 20, BPN: 30}
SELISIH3 = {KB: .01}
REND_GERGAJI, SEBETAN, SUSUT_KILN = .5, .44, .04
HARGA_SEBETAN, BIAYA_SEBETAN, DIO_IKUTAN3 = 160000, .15, 7
JAM_GERGAJI, JAM_KILN = F(1, 4), F(5, 2)              # jam mesin per m3 masuk
BAKAR_BOILER = F(6, 5)                                # GJ panas boiler per m3 masuk kiln
LISTRIK3 = {GRG: 18, KLN: 30}                         # kWh per m3 masuk; kiln diisi engine langsung (kipas)
HENERGI3 = {'listrik': 1450, 'panas boiler': 210000}
JO3 = {GRG: F(6, 5), KLN: F(2, 5)}                    # jam orang per m3 masuk
LINI3 = {GRG: 2, KLN: 3}; SHIFT3 = {GRG: 1, KLN: 3}; JAMSHIFT3 = {GRG: 8, KLN: 8}
HENTI3 = {GRG: .1, KLN: .05}; KAP_JAM3 = {GRG: 4, KLN: F(2, 5)}
SHIFT_CAD3 = {GRG: 1}; BIAYA_SHIFT3 = {GRG: 30000000}
ORANG3 = {GRG: 10, KLN: 1}; HC_HARIAN3 = 4; BORONG3 = {GRG: 35000}
KAP_NORMAL3 = .85
DIO_JADI3, HARI_WIP3, LUAS3 = 8, 6, 6000
POOL3_DASAR = {'LISTRIK': 30000000, 'AIR': 6000000, 'PEML_MESIN': 28000000, 'PEML_BANG': 6000000, 'RT_PABRIK': 5000000, 'MUTU': 6000000, 'ASURANSI_PABRIK': 7000000}
POOL3_TARIF = {'LISTRIK': 12000, 'AIR': 2000, 'PEML_MESIN': 15000}       # per jam mesin
POOL3_VAR = {'SDM tidak langsung': .2, 'listrik pabrik': .5, 'air dan utilitas': .5, 'pemeliharaan mesin': .4, 'mutu dan laboratorium': .2}
PORSI_BERSAMA3 = .35

# ================================================================== ENGINE E2: mebel (satuan buah)
POLA2 = {EKS: [1, .9, 1.1], LOK: [1, .8, 1.15], PRY: [1, .8, 1.2]}
VOL2 = {(MKN, EKS): 400, (TDR, EKS): 240, (LMR, EKS): 160, (MKN, LOK): 200, (TDR, LOK): 140, (LMR, LOK): 240,
        (MKN, PRY): 60, (TDR, PRY): 120, (LMR, PRY): 140}
for k, v in VOL2.items(): VOL2[k] = [round(v * f, -1) for f in POLA2[k[1]]]
KURS = [16200, 16250, 16300]
HARGA_USD = {MKN: 190, TDR: 245, LMR: 155}            # harga kontrak ekspor per unit
HARGA2 = {MKN: {LOK: 3400000, PRY: 3100000}, TDR: {LOK: 4300000, PRY: 3950000}, LMR: {LOK: 2700000, PRY: 2450000}}
TRADE2 = {EKS: .01, LOK: .12, PRY: .05}               # ekspor: rabat agen; lokal: program toko
RETUR2 = {(MKN, LOK): .01, (TDR, LOK): .008, (LMR, LOK): .012}
KLAIM2 = {(MKN, EKS): .006, (TDR, EKS): .006, (LMR, EKS): .006}       # klaim kerusakan kontainer
# resep per unit masuk komponen
M3_BERSIH = {MKN: F(11, 100), TDR: F(14, 100), LMR: F(9, 100)}; FAKTOR_SISA = {MKN: F(31, 20), TDR: F(3, 2), LMR: F(8, 5)}
SELISIH_KAYU = .02
HARDWARE = {MKN: 12, TDR: 18, LMR: 24}; LEM_U = {MKN: .3, TDR: .4, LMR: .35}
CAT_U = {MKN: 1.1, TDR: 1.4, LMR: 1.2}; ULANG = {MKN: .08, TDR: .06, LMR: .05}
AMPLAS = {MKN: 2.5, TDR: 3, LMR: 2.5}; KEMASAN = {MKN: 1, TDR: F(6, 5), LMR: 1}
DAUR_REJECT = {MKN: .03, TDR: .03, LMR: .02}
REJ_KMP = {MKN: .03, TDR: .03, LMR: .025}; REJ_RKT = {MKN: .015, TDR: .02, LMR: .01}; REJ_FIN = {MKN: .02, TDR: .025, LMR: .015}
GRADE_KW = {MKN: .5, TDR: .5, LMR: .4}; NRV_KW = {MKN: 1200000, TDR: 1500000, LMR: 900000}
# jam orang dan mesin per unit masuk
JAM_KMP = {MKN: F(11, 5), TDR: F(14, 5), LMR: 2}; JAM_RKT = {MKN: F(3, 2), TDR: 2, LMR: F(8, 5)}
JAM_FIN0 = {MKN: F(9, 5), TDR: F(11, 5), LMR: F(8, 5)}; JAM_KMS = {MKN: F(2, 5), TDR: F(1, 2), LMR: F(2, 5)}
JAM_MESIN_KMP = {MKN: F(4, 5), TDR: 1, LMR: F(7, 10)}
JAM_MESIN_LAIN2 = {RKT: {MKN: F(3, 10), TDR: F(2, 5), LMR: F(3, 10)}, FIN: {MKN: F(1, 4), TDR: F(3, 10), LMR: F(1, 4)},
                   KMS: {MKN: F(1, 10), TDR: F(1, 10), LMR: F(1, 10)}}
TARIF_RAKIT = 45000
LISTRIK_KMP = {MKN: 9, TDR: 11, LMR: 8}               # kWh per unit keluar komponen
UDARA_FIN = {MKN: 4, TDR: 5, LMR: 4}                  # Nm3 udara tekan per unit keluar finishing (engine)
HENERGI2 = {'listrik': 1450, 'udara tekan': 600}
LINI2 = {KMP: 4, RKT: 2, FIN: 2, KMS: 1}; SHIFT2 = {KMP: 2, RKT: 2, FIN: 2, KMS: 2}; JAMSHIFT2 = {s: 8 for s in S2}
HENTI2 = {KMP: .08, RKT: .05, FIN: .06, KMS: .05}; KAP_JAM2 = {KMP: F(6, 5), RKT: 3, FIN: 4, KMS: 10}
SHIFT_CAD2 = {KMP: 1}; BIAYA_SHIFT2 = {KMP: 40000000}
ORANG2 = {KMP: 6, RKT: 8, FIN: 6, KMS: 3}; HC_HARIAN2 = 15
KAP_NORMAL2 = .8
DIO_JADI2 = {MKN: 15, TDR: 15, LMR: 12}; HARI_WIP2 = {MKN: 6, TDR: 6, LMR: 5}; LUAS2 = {MKN: 1800, TDR: 2000, LMR: 1600}
PO2 = {HW: 6500, LEM: 38000, CAT: [85000, 85000, 88000], AMP: 12000, KMB: 65000}
ONGKOS2 = {HW: 0, LEM: 1000, CAT: 1500, AMP: 0, KMB: 2500}
POTONG2 = {CAT: 3000}; PORSI_POTONG2 = {CAT: .5}
SUSUT_TERIMA2 = {LEM: .01, CAT: .02}
HARI_STOK2 = {PAPAN: 12, HW: 30, LEM: 20, CAT: 25, AMP: 20, KMB: 15}
POOL2_DASAR = {'LISTRIK': 25000000, 'AIR': 8000000, 'PEML_MESIN': 20000000, 'PEML_BANG': 7000000, 'RT_PABRIK': 6000000, 'MUTU': 9000000, 'ASURANSI_PABRIK': 6000000}
POOL2_TARIF = {'LISTRIK': 4000, 'AIR': 1000, 'PEML_MESIN': 3500}
POOL2_VAR = {'SDM tidak langsung': .15, 'listrik pabrik': .5, 'air dan utilitas': .5, 'pemeliharaan mesin': .35, 'mutu dan laboratorium': .2}
PORSI_BERSAMA2 = .65

# ------------------------------------------------------------------ lapis umum: penyesuaian terhadap PRD-01
L1_UBAH = {
 ('L1.9.TARIF_JAM_HARIAN', ''): 23000,
 ('L1.9.HC_DASAR', 'k=LANGSUNG'): 135, ('L1.9.GAJI_POKOK', 'k=LANGSUNG'): 3900000, ('L1.9.TUNJANGAN', 'k=LANGSUNG'): 350000,
 ('L1.9.HC_DASAR', 'k=TIDAK_LANGSUNG'): 20, ('L1.9.GAJI_POKOK', 'k=TIDAK_LANGSUNG'): 4000000,
 ('L1.9.HC_DASAR', 'k=STAF_PABRIK'): 12, ('L1.9.HC_DASAR', 'k=JUAL'): 14, ('L1.9.HC_DASAR', 'k=UMUM'): 14,
 ('L1.9.IMBALAN_KERJA', ''): 14000000, ('L1.9.BAYAR_PESANGON', ''): 15000000,
 ('L1.8.PROMOSI_DASAR', ''): 120000000,
 ('L1.10.SEWA_KANTOR_DASAR', 'd=keuangan dan umum'): 25000000, ('L1.10.PROFESIONAL_DASAR', 'd=keuangan dan umum'): 40000000,
 ('L1.10.ATK_DASAR', 'd=keuangan dan umum'): 4000000,
 ('L1.11.UMUR', 'a=lini gergaji dan kiln'): 180, ('L1.11.HARGA_AWAL', 'a=lini gergaji dan kiln'): 14000000000,
 ('L1.11.AKUM_AWAL', 'a=lini gergaji dan kiln'): 4600000000, ('L1.11.TGL', 'a=lini gergaji dan kiln'): '2021-01',
 ('L1.11.UMUR', 'a=mesin komponen CNC baru'): 120, ('L1.11.NILAI_SISA', 'a=mesin komponen CNC baru'): 100000000,
 ('L1.11.NILAI_SISA', 'a=truk angkut'): 150000000, ('L1.11.HARGA_AWAL', 'a=truk angkut'): 900000000,
 ('L1.11.AKUM_AWAL', 'a=truk angkut'): 360000000,
 ('L1.11.HARGA_AWAL', 'a=peralatan kantor'): 90000000, ('L1.11.AKUM_AWAL', 'a=peralatan kantor'): 45000000,
 ('L1.11.HASIL_JUAL', 'a=truk angkut'): 520000000,
 ('L1.12.BAYAR_SEWA', 'l=gudang kontainer sewaan'): 40000000, ('L1.12.PREPAID_BAYAR', ''): 48000000,
 ('L1.12.ANGSURAN', 'f=kredit investasi'): 110000000, ('L1.12.PLAFON', 'f=rekening koran'): 3000000000, ('L1.12.KAS_MIN', ''): 1200000000,
 ('L1.13.PPH25', ''): 110000000, ('L1.13.KOREKSI', ''): 8000000, ('L1.15.PDPT_BUNGA', ''): 1500000, ('L1.15.LAIN_LAIN', ''): 4000000,
 ('L1.13.DIVIDEN', ''): 600000000,
}
L1_CAPEX = {'2027-01': 650000000, '2027-02': 400000000}          # mesin komponen CNC baru
KANAL_L1 = {  # per kanal: kirim per unit terjual, komisi, listing per bulan, CKPN, DSO, porsi kena PPN; transfer dikosongkan (catatan KANAL_E3)
 LUAR: (60000, 0, 0, .01, 30, 1), EKS: (55000, .02, 0, .005, 45, 0), LOK: (40000, .015, 15000000, .015, 40, 1), PRY: (45000, 0, 0, .02, 50, 1)}

# ------------------------------------------------------------------ saldo pembuka 31 Des 2026
STOK3 = {KB: (750, 750 * 2520000), BPN: (1100, 1100 * 42000)}
WIP3 = {PAPAN: 620000000}
FG3 = {PAPAN: (120, 120 * 5900000)}
IK3 = {SEB: (90, 90 * 136000)}
STOK2 = {PAPAN: (170, 170 * 5900000), HW: (52000, 52000 * 6500), LEM: (450, 450 * 39400), CAT: (2400, 2400 * 87000), AMP: (3500, 3500 * 12000),
         KMB: (900, 900 * 67500)}
WIP2 = {MKN: 330000000, TDR: 300000000, LMR: 230000000}
FG2 = {MKN: (330, 330 * 2150000), TDR: (230, 230 * 2750000), LMR: (230, 230 * 1650000)}
PIUTANG0 = {LUAR: 1700000000, INT: 0, EKS: 3600000000, LOK: 2100000000, PRY: 1300000000}
O = dict(kas=1900000000, prepaid=24000000, akrual=160000000, utang_bahan=1300000000, utang_lain=950000000, imbalan=620000000, ppn=200000000,
         modal=8000000000, ki=6000000000, rk=600000000,
         gaji={'LANGSUNG': 85000000, 'TIDAK_LANGSUNG': 13000000, 'STAF_PABRIK': 16000000, 'JUAL': 10000000, 'UMUM': 17000000},
         bpjs={'LANGSUNG': 9000000, 'TIDAK_LANGSUNG': 2500000, 'STAF_PABRIK': 2600000, 'JUAL': 2000000, 'UMUM': 3200000},
         thr={'LANGSUNG': 300000000, 'TIDAK_LANGSUNG': 45000000, 'STAF_PABRIK': 60000000, 'JUAL': 40000000, 'UMUM': 70000000})


# ================================================================== tulis
def num(v):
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

ang = [['c', 'L1', c, ''] for c in C]                 # kanal lapis umum = gabungan kanal kedua engine
for e, P, CC, S, M, J, BAS in (('E3', P3, C3, S3, M3, J3, BASIS3), ('E2', P2, C2, S2, M2, J2, BASIS2)):
    ang += [['p', e, p, ''] for p in P] + [['c', e, c, ''] for c in CC] + [['s', e, s, f'L2.{e}.BASIS_UPAH={BAS[s]}'] for s in S]
    ang += [['m', e, m, f'{K3}KELOMPOK_BAHAN_E2={KEL2[m]}' if e == 'E2' else ''] for m in M] + [['j', e, j, ''] for j in J] + [['g', e, g, ''] for g in G]
    if e == 'E3': ang += [['b', 'E3', b, ''] for b in B3]
for r in csv.DictReader(open(ASAL + '/anggota.csv')):
    if r['dimensi'] in 'kudalf': ang.append([r['dimensi'], r['lingkup'], GANTI.get(r['anggota'], r['anggota']), r['atribut']])
W(MAS + '/anggota.csv', ['dimensi', 'lingkup', 'anggota', 'atribut'], ang)

IS = []
def add(i, x, per, v): IS.append([i, x, per, v if isinstance(v, str) else num(v)])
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
    add(r['id'], x, r['periode'], L1_UBAH.get(k, r['nilai']))
for t, v in L1_CAPEX.items(): add('L1.11.CAPEX', 'a=mesin komponen CNC baru', t, v)
addt('L1.1.KURS', '', KURS)
for c, (kirim, kom, lst, ck, dso, ppn) in KANAL_L1.items():
    if kirim: add('L1.8.KIRIM_UNIT', ix(c=c), '*', kirim)
    if kom: add('L1.8.KOMISI_PCT', ix(c=c), '*', kom)
    if lst:
        for t in T: add('L1.8.LISTING', ix(c=c), t, lst)
    if ck: add('L1.14.CKPN_PCT', ix(c=c), '*', ck)
    if dso: add('L1.14.DSO', ix(c=c), '*', dso)
    if ppn: add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', ppn)

# ---------- E3 dan lapis khususnya: isi pada lapis paling khusus
for (p, c), vs in VOL3.items():
    for t, v in zip(T, vs): add(E3 + 'VOL_JUAL', ix(p=p, c=c), t, v)
for (p, c), v in HARGA3.items(): add(E3 + 'HARGA', ix(p=p, c=c), '*', v)
for (p, c), v in KLAIM3.items(): add(E3 + 'KLAIM_PCT', ix(p=p, c=c), '*', v)
for c, v in TRADE3.items(): add(K3 + 'TRADE_E3', ix(c=c), '*', v)
for (p, c), v in RETUR3.items(): add(K3 + 'RETUR_E3', ix(p=p, c=c), '*', v)
add(K3 + 'PORSI_INTERNAL_E3', '', '*', PORSI_INTERNAL3)
for m in M3:
    addt(K3 + 'HARGA_PO_E3', ix(m=m), PO3[m]); add(K3 + 'ONGKOS_E3', ix(m=m), '*', ONGKOS3[m])
    if m in POTONG3: add(K3 + 'POTONGAN_E3', ix(m=m), '*', POTONG3[m]); add(K3 + 'PORSI_POTONG_E3', ix(m=m), '*', PORSI_POTONG3[m])
    if m in SUSUT_TERIMA3: add(K3 + 'SUSUT_TERIMA_E3', ix(m=m), '*', SUSUT_TERIMA3[m])
    add(K3 + 'HARI_STOK_E3', ix(m=m), '*', HARI_STOK3[m])
    if m in SELISIH3: add(E3 + 'SELISIH_PAKAI', ix(m=m), '*', SELISIH3[m])
    add(E3 + 'RESEP_MASUK', ix(p=PAPAN, m=m), '*', RESEP_MASUK3[m])
p = PAPAN
add(K3 + 'REND_GERGAJI', ix(p=p), '*', REND_GERGAJI); add(K3 + 'SEBETAN_PCT', ix(p=p), '*', SEBETAN); add(K3 + 'SUSUT_KILN', ix(p=p), '*', SUSUT_KILN)
add(K3 + 'JAM_GERGAJI', ix(p=p), '*', JAM_GERGAJI); add(K3 + 'JAM_KILN_M3', ix(p=p), '*', JAM_KILN); add(K3 + 'BAKAR_BOILER', ix(p=p), '*', BAKAR_BOILER)
for s in S3: add(K3 + 'JAM_ORANG_E3', ix(p=p, s=s), '*', JO3[s]); add(E3 + 'ENERGI_UNIT', ix(p=p, s=s, j='listrik'), '*', LISTRIK3[s])
add(E3 + 'DIO_JADI', ix(p=p), '*', DIO_JADI3); add(E3 + 'HARI_WIP', ix(p=p), '*', HARI_WIP3); add(E3 + 'LUAS_PRODUK', ix(p=p), '*', LUAS3)
add(K3 + 'HARGA_SEBETAN', '', '*', HARGA_SEBETAN); add(K3 + 'BIAYA_SEBETAN', '', '*', BIAYA_SEBETAN)
add(E3 + 'DIO_IKUTAN', ix(b=SEB), '*', DIO_IKUTAN3)
for j, v in HENERGI3.items(): add(K3 + 'HARGA_ENERGI_E3', ix(j=j), '*', v)
add(K3 + 'KAP_NORMAL_E3', '', '*', KAP_NORMAL3)
for s in S3:
    add(E3 + 'LINI', ix(s=s), '*', LINI3[s]); add(E3 + 'SHIFT', ix(s=s), '*', SHIFT3[s]); add(E3 + 'JAM_SHIFT', ix(s=s), '*', JAMSHIFT3[s])
    add(E3 + 'BASIS_UPAH', ix(s=s), '*', BASIS3[s]); add(E3 + 'ORANG_PER_LINI', ix(s=s), '*', ORANG3[s])
    add(E3 + 'HENTI_PCT', ix(s=s), '*', HENTI3[s]); add(E3 + 'KAP_JAM', ix(s=s), '*', KAP_JAM3[s])
for s, v in SHIFT_CAD3.items(): add(E3 + 'SHIFT_CADANGAN', ix(s=s), '*', v)
for s, v in BIAYA_SHIFT3.items(): add(E3 + 'BIAYA_SHIFT_DASAR', ix(s=s), '*', v)
add(E3 + 'HC_HARIAN', '', '*', HC_HARIAN3)
for s, v in BORONG3.items(): add(E3 + 'TARIF_BORONG', ix(s=s), '*', v)
add(K3 + 'PORSI_BERSAMA_E3', '', '*', PORSI_BERSAMA3)
for g, v in POOL3_DASAR.items(): add(E3 + f'POOL_{g}_DASAR', '', '*', v)
for g, v in POOL3_TARIF.items(): add(E3 + f'POOL_{g}_TARIF', '', '*', v)
for g, v in POOL3_VAR.items(): add(E3 + 'POOL_VAR_PCT', ix(g=g), '*', v)

# ---------- E2 dan lapis khususnya
for (p, c), vs in VOL2.items():
    for t, v in zip(T, vs): add(E2 + 'VOL_JUAL', ix(p=p, c=c), t, v)
    if c != EKS: add(E2 + 'HARGA', ix(p=p, c=c), '*', HARGA2[p][c])
for (p, c), v in KLAIM2.items(): add(E2 + 'KLAIM_PCT', ix(p=p, c=c), '*', v)
for c, v in TRADE2.items(): add(K3 + 'TRADE_E2', ix(c=c), '*', v)
for (p, c), v in RETUR2.items(): add(K3 + 'RETUR_E2', ix(p=p, c=c), '*', v)
for m in M2:
    add(K3 + 'KELOMPOK_BAHAN_E2', ix(m=m), '*', KEL2[m]); add(K3 + 'HARI_STOK_E2', ix(m=m), '*', HARI_STOK2[m])
    if m == PAPAN: continue                            # harga papan: TRANSFER_HARGA_E2 (registry)
    addt(K3 + 'HARGA_PO_E2', ix(m=m), PO2[m]); add(K3 + 'ONGKOS_E2', ix(m=m), '*', ONGKOS2[m])
    if m in POTONG2: add(K3 + 'POTONGAN_E2', ix(m=m), '*', POTONG2[m]); add(K3 + 'PORSI_POTONG_E2', ix(m=m), '*', PORSI_POTONG2[m])
    if m in SUSUT_TERIMA2: add(K3 + 'SUSUT_TERIMA_E2', ix(m=m), '*', SUSUT_TERIMA2[m])
add(K3 + 'SELISIH_KAYU', '', '*', SELISIH_KAYU)
for p in P2:
    for nm, d in (('M3_BERSIH', M3_BERSIH), ('FAKTOR_SISA', FAKTOR_SISA), ('HARDWARE_UNIT', HARDWARE), ('LEM_UNIT', LEM_U), ('CAT_UNIT', CAT_U),
                  ('FINISH_ULANG', ULANG), ('AMPLAS_UNIT', AMPLAS), ('KEMASAN_MEBEL', KEMASAN), ('DAUR_REJECT_E2', DAUR_REJECT),
                  ('REJECT_KOMPONEN', REJ_KMP), ('REJECT_RAKIT', REJ_RKT), ('REJECT_FINISH', REJ_FIN), ('GRADE_KW_E2', GRADE_KW), ('NRV_KW_E2', NRV_KW),
                  ('JAM_KOMPONEN', JAM_KMP), ('JAM_RAKIT', JAM_RKT), ('JAM_FINISH_DASAR', JAM_FIN0), ('JAM_KEMAS_E2', JAM_KMS),
                  ('JAM_MESIN_KOMP', JAM_MESIN_KMP), ('LISTRIK_E2', LISTRIK_KMP), ('HARGA_KONTRAK_USD', HARGA_USD)):
        add(K3 + nm, ix(p=p), '*', d[p])
    for s, d in JAM_MESIN_LAIN2.items(): add(E2 + 'JAM_MESIN_UNIT', ix(p=p, s=s), '*', d[p])
    add(E2 + 'ENERGI_UNIT', ix(p=p, s=FIN, j='udara tekan'), '*', UDARA_FIN[p])
    add(E2 + 'DIO_JADI', ix(p=p), '*', DIO_JADI2[p]); add(E2 + 'HARI_WIP', ix(p=p), '*', HARI_WIP2[p]); add(E2 + 'LUAS_PRODUK', ix(p=p), '*', LUAS2[p])
add(K3 + 'BASIS_UPAH_RAKIT', '', '*', BASIS2[RKT]); add(K3 + 'TARIF_BORONG_RAKIT', '', '*', TARIF_RAKIT)
for j, v in HENERGI2.items(): add(K3 + 'HARGA_ENERGI_E2', ix(j=j), '*', v)
add(K3 + 'KAP_NORMAL_E2', '', '*', KAP_NORMAL2)
for s in S2:
    add(E2 + 'LINI', ix(s=s), '*', LINI2[s]); add(E2 + 'SHIFT', ix(s=s), '*', SHIFT2[s]); add(E2 + 'JAM_SHIFT', ix(s=s), '*', JAMSHIFT2[s])
    if s != RKT: add(E2 + 'BASIS_UPAH', ix(s=s), '*', BASIS2[s])
    add(E2 + 'ORANG_PER_LINI', ix(s=s), '*', ORANG2[s]); add(E2 + 'HENTI_PCT', ix(s=s), '*', HENTI2[s]); add(E2 + 'KAP_JAM', ix(s=s), '*', KAP_JAM2[s])
for s, v in SHIFT_CAD2.items(): add(E2 + 'SHIFT_CADANGAN', ix(s=s), '*', v)
for s, v in BIAYA_SHIFT2.items(): add(E2 + 'BIAYA_SHIFT_DASAR', ix(s=s), '*', v)
add(E2 + 'HC_HARIAN', '', '*', HC_HARIAN2)
add(K3 + 'PORSI_BERSAMA_E2', '', '*', PORSI_BERSAMA2)
for g, v in POOL2_DASAR.items(): add(E2 + f'POOL_{g}_DASAR', '', '*', v)
for g, v in POOL2_TARIF.items(): add(E2 + f'POOL_{g}_TARIF', '', '*', v)
for g, v in POOL2_VAR.items(): add(E2 + 'POOL_VAR_PCT', ix(g=g), '*', v)
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ------------------------------------------------------------------ saldo_awal dan tb_awal
SA = []
def sa(i, x, v): SA.append([i, x, num(v)])
ckpn = {c: F(PIUTANG0[c]) * F(str(KANAL_L1[c][3])) if c in KANAL_L1 else F(0) for c in C}
sa('L1.15.KAS', '', O['kas'])
for c in C: sa('L1.14.PIUTANG', ix(c=c), PIUTANG0[c]); sa('L1.14.CKPN_SALDO', ix(c=c), ckpn[c])
for E, STOK, WIP, FG, M, P in ((E3, STOK3, WIP3, FG3, M3, P3), (E2, STOK2, WIP2, FG2, M2, P2)):
    for m in M: sa(E + 'STOK_UNIT', ix(m=m), STOK[m][0]); sa(E + 'SALDO_BAHAN', ix(m=m), STOK[m][1])
    for p in P: sa(E + 'SALDO_WIP', ix(p=p), WIP[p]); sa(E + 'STOK_JADI_UNIT', ix(p=p), FG[p][0]); sa(E + 'SALDO_JADI', ix(p=p), FG[p][1])
for b in B3: sa(E3 + 'STOK_IKUTAN_UNIT', ix(b=b), IK3[b][0]); sa(E3 + 'SALDO_IKUTAN', ix(b=b), IK3[b][1])
isi = {(r[0], r[1]): r[3] for r in IS}
ASET = [a for t, _, a, _ in ang if t == 'a']
harga = {a: F(isi.get(('L1.11.HARGA_AWAL', ix(a=a)), 0)) for a in ASET}
akum = {a: F(isi.get(('L1.11.AKUM_AWAL', ix(a=a)), 0)) for a in ASET}
for a in ASET: sa('L1.11.HARGA', ix(a=a), harga[a]); sa('L1.11.AKUM', ix(a=a), akum[a]); sa('L1.11.ADP', ix(a=a), 0)
sa('L1.12.PINJAMAN', ix(f='kredit investasi'), O['ki']); sa('L1.12.PINJAMAN', ix(f='rekening koran'), O['rk'])
sa('L1.12.ROU', ix(l='gudang kontainer sewaan'), 0); sa('L1.12.LIAB_SEWA', ix(l='gudang kontainer sewaan'), 0)
sa('L1.12.PREPAID_SALDO', '', O['prepaid']); sa('L1.12.AKRUAL', '', O['akrual']); sa('L1.12.PROVISI', '', 0)
sa('L1.14.UTANG_BAHAN', '', O['utang_bahan']); sa('L1.14.UTANG_LAIN', '', O['utang_lain'])
KK = ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK', 'JUAL', 'UMUM']
for k in KK:
    sa('L1.9.UTANG_GAJI', ix(k=k), O['gaji'][k]); sa('L1.9.UTANG_BPJS', ix(k=k), O['bpjs'][k])
    sa('L1.9.UTANG_THR', ix(k=k), O['thr'][k]); sa('L1.9.UTANG_BONUS', ix(k=k), 0)
sa('L1.9.LIAB_IMBALAN', '', O['imbalan']); sa('L1.13.SALDO_PPN', '', O['ppn']); sa('L1.13.UTANG_PPH', '', 0)
sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', 0); sa('L1.13.MODAL', '', O['modal'])
jml_nilai = lambda d: sum(F(v) for _, v in d.values())
TB0 = [('KAS', O['kas']), ('PIUTANG', sum(PIUTANG0.values())), ('CKPN', -sum(ckpn.values())), ('PREPAID', O['prepaid']),
       ('PERS_BAHAN', jml_nilai(STOK3) + jml_nilai(STOK2)), ('PERS_WIP', sum(WIP3.values()) + sum(WIP2.values())),
       ('PERS_JADI', jml_nilai(FG3) + jml_nilai(FG2)), ('PERS_IKUTAN', jml_nilai(IK3)), ('ASET_TETAP', sum(harga.values())), ('AKUM', -sum(akum.values())),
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
         'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.MODAL': 'MODAL', 'L1.13.SALDO_LABA': 'SALDO_LABA', E3 + 'SALDO_IKUTAN': 'PERS_IKUTAN'}
for E in (E2, E3): mapsa.update({E + 'SALDO_BAHAN': 'PERS_BAHAN', E + 'SALDO_WIP': 'PERS_WIP', E + 'SALDO_JADI': 'PERS_JADI'})
kuantitas = {E + x for E in (E2, E3) for x in ('STOK_UNIT', 'STOK_JADI_UNIT')} | {E3 + 'STOK_IKUTAN_UNIT'}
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
# anggota per lingkup: tiap indeks isian harus anggota lingkup yang dipakai mesin untuk huruf itu di baris itu (fungsi mesin sendiri)
sys.path.insert(0, '/home/claude/mesin')
import hitung
PK = hitung.Paket(OUT + '/paket')
lk_ang = {}
for d, lk, a, _ in ang: lk_ang.setdefault(d, {}).setdefault(lk, set()).add(a)
for row in IS + [[r[0], r[1]] for r in SA]:
    for kv in filter(None, row[1].split('|')):
        d, v = kv.split('=', 1)
        lk = PK.lingkup_huruf(row[0], d)
        assert v in lk_ang[d].get(lk, set()), (row[0], kv, lk)
akun_ok = {r['kunci'] for r in rd('AKUN-TB.csv')}
for a, _ in TB0: assert a in akun_ok, a
# lapis paling khusus: tidak ada sel engine yang diisi padahal punya pengisi lapis 3
reg = list(csv.DictReader(open(OUT + '/paket/registry-L3-PRD-20.csv', encoding='utf-8')))
isi_engine = {(i, x) for i, x, _, _ in IS if i.startswith('L2.E')}
for r in reg:
    if r['tipe'] == 'DIMENSI' or not r['masuk_ke']: continue
    mm = re.match(r'(L2\.E\d+\.\w+)(?:\[(.*)\])?', r['masuk_ke']); tid, sel = mm.group(1), mm.group(2) or ''
    tetap = dict(kv.strip().split('=', 1) for kv in sel.split(',') if '=' in kv and ':' not in kv)
    saring = ':' in sel
    for i, x in isi_engine:
        if i != tid: continue
        dx = dict(kv.split('=', 1) for kv in x.split('|') if kv)
        if saring:      # [m: KELOMPOK_BAHAN_E2=BELI]: hanya anggota berkelompok itu yang diisi lapis 3
            at, nil = sel.split(':', 1)[1].split('=')
            assert KEL2.get(dx.get('m')) != nil.strip(), ('isi di lapis 3', i, x, r['id'])
        else:
            assert not all(dx.get(k) == v for k, v in tetap.items()), ('isi di lapis 3', i, x, r['id'])
print('isian', len(IS), '| saldo_awal', len(SA), '| tb_awal', len(TB0), 'jumlah', sum(F(v) for _, v in TB0), '| saldo laba pembuka', num(laba))
