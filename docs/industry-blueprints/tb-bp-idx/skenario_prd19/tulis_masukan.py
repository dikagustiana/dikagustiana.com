# Menulis masukan REKAAN PRD-19 (pabrik kertas kemasan dari kertas bekas dengan unit converting karton gelombang rekaan),
# tiga bulan BP Jan-Mar 2027. Lapis umum berangkat dari masukan PRD-01 (disalin, anggota dan besaran disesuaikan);
# isian engine E3 dan lapis khusus ditulis baru. Paket ini TIDAK punya kunci hitung tangan. Pakai: python3 -I tulis_masukan.py
# Rute produk (Des 2026): tahap yang tidak dilalui ditandai L2.E3.TIDAK_LEWAT = YA; pengganjal lama dicabut (lihat CATATAN-PAKET).
import csv, os, re, sys
from fractions import Fraction as F

ASAL = '/home/claude/backtest/PRD-01/masukan'
OUT = '/home/claude/backtest/PRD-19'
MAS = OUT + '/masukan'
T = ['2027-01', '2027-02', '2027-03']
K3, E = 'L3.PRD19.', 'L2.E3.'

# ------------------------------------------------------------------ anggota (urutan sama dengan catatan baris DIMENSI registry)
KK, KG = P = ['kertas kemasan', 'karton gelombang']
KONV, PENG = C = ['pabrik karton dan konverter', 'pabrik pengguna kemasan']
S = ['pulping dan pembersihan stock', 'mesin kertas', 'rewinding dan potong', 'converting karton gelombang']   # urutan alir
PUL, PM, REW, CNV = S
OCC, PULP, KIMIA, BBM, ROLL, LEM = M = ['kertas bekas OCC', 'pulp beli', 'pati dan bahan kimia', 'bahan bakar boiler', 'kertas roll untuk converting',
                                        'lem tinta dan kemasan']
AFAL = 'afal kertas dan trim'
B = [AFAL]
LIS = 'listrik'
J = [LIS]
BASIS = {PUL: 'BULANAN', PM: 'BULANAN', REW: 'JAM', CNV: 'JAM'}     # tanpa BORONG: arus semu tahap yang tidak dilalui (celah PRD-16 no. 2)
GANTI = {'mesin proses utama': 'lini mesin kertas', 'pengering baru': 'corrugator baru', 'kendaraan distribusi': 'truk angkut',
         'gudang barang jadi': 'gudang roll sewaan'}          # anggota lapis umum PRD-01 yang dinamai ulang

# ------------------------------------------------------------------ penjualan (ton; Februari pendek dan sepi, Maret ramai)
VOL = {  # (p, c): [Jan, Feb, Mar]
 (KK, KONV): [820, 700, 1000], (KK, PENG): [150, 120, 180],
 (KG, PENG): [260, 230, 390],
}
HARGA_DASAR = {(KK, KONV): 8400000, (KK, PENG): 8700000, (KG, PENG): 13200000}
PORSI_GRADE_A = {KK: .92, KG: .97}
DISKON_GRADE_B = {KK: .1, KG: .15}
DISKON = {KONV: .015, PENG: .01}
KLAIM = {PENG: .004}
RETUR = {PENG: .002}

# ------------------------------------------------------------------ kapasitas (tahap penentu: mesin kertas, converting di Maret)
LINI = {PUL: 1, PM: 1, REW: 1, CNV: 1}
SHIFT = {PUL: 3, PM: 3, REW: 2, CNV: 2}
JAMSHIFT = {s: 8 for s in S}
HENTI = {PUL: .06, PM: .12, REW: .05, CNV: .12}
SHIFT_CAD = {CNV: 1}
BIAYA_SHIFT = {CNV: 38000000}
JAM_PULP, JAM_REWIND, JAM_CONV = {KK: .2}, {KK: .14}, {KG: .95}            # jam mesin per ton masuk tahap
KECEPATAN, LEBAR, GSM, FAKTOR_KAP = {KK: 180}, {KK: 1.8}, {KK: 125}, {KK: F('0.00006')}   # m/menit, m, g/m2; 60 menit / 1.000.000 g per ton
JO = {(KK, PUL): .3, (KK, PM): .5, (KK, REW): .35, (KG, CNV): 3.2}      # jam orang per ton masuk tahap
KAPN = .85
ORANG_PER_LINI = {PUL: 4, PM: 6, REW: 4, CNV: 10}
HC_HARIAN = 15
TARIF_JAM = 22000

# ------------------------------------------------------------------ rendemen dan afal
KADAR_AIR, SAMPAH_PCT = {KK: .1}, {KK: .08}               # karton gelombang kosong: REND_STOCK = 1
REND_MESIN, REND_REWIND, REND_CONV = {KK: .96}, {KK: .97}, {KG: .92}   # tahap yang tidak dilalui: kosong dan ditandai TIDAK_LEWAT
TIDAK_LEWAT = [(KG, PUL), (KG, PM), (KG, REW), (KK, CNV)]           # rute produk (BP-SKEMA §14)
BROKE_PCT = {KK: .03}
TRIM_REWIND, TRIM_CONV = {KK: .02}, {KG: .05}
H_AFAL = [2300000, 2300000, 2450000]
OLAH_AFAL = .1
DIO_AFAL = 10

# ------------------------------------------------------------------ bahan dan energi
RESEP_OCC = {KK: 1}
PULP_TON, KIMIA_TON = {KK: .05}, {KK: .03}
UAP_TON, RASIO_UAP, SUSUT_UAP = {KK: 2.2}, 5.5, .08
M2_PCS, GSM_LAPIS, TAKE_UP, PCS_PER_UNIT, KG_PER_UNIT = {KG: 1.25}, {KG: 560}, {KG: 1.2}, {KG: 1190}, 1000
LEM_TON = {KK: .004, KG: .04}
HARGA = {OCC: [3000000, 3100000, 2900000], PULP: 9000000, KIMIA: 8000000, BBM: 1300000, ROLL: 7800000, LEM: 12000000}
L3HARGA = {OCC: 'HARGA_OCC', PULP: 'HARGA_PULP', KIMIA: 'HARGA_KIMIA', BBM: 'HARGA_BBM', ROLL: 'HARGA_ROLL', LEM: 'HARGA_LEM'}
POTONGAN_LOT = {OCC: .02}
DIOB = {OCC: [20, 20, 28], PULP: 30, KIMIA: 30, BBM: 20, ROLL: 20, LEM: 30}
LISTRIK_PULP, LISTRIK_MESIN, LISTRIK_REWIND, LISTRIK_CONV = {KK: 60}, {KK: 350}, {KK: 20}, {KG: 90}   # kWh per ton masuk
H_LISTRIK = 1450

# ------------------------------------------------------------------ stok
HARI_WIP = {KK: 1, KG: 2}
HARI_STOK = {KK: 14, KG: 7}
SUSUT_OPNAME = {KK: .002, KG: .003}
LUAS = {KK: 4000, KG: 1500}

# ------------------------------------------------------------------ overhead pabrik
POOL_DASAR = {'LISTRIK': 60000000, 'AIR': 25000000, 'PEML_MESIN': 90000000, 'PEML_BANG': 10000000, 'RT_PABRIK': 8000000, 'MUTU': 12000000, 'ASURANSI_PABRIK': 18000000}
POOL_TARIF = {'LISTRIK': 25000, 'AIR': 15000, 'PEML_MESIN': 60000}     # per jam mesin
POOL_VAR = {'SDM tidak langsung': .2, 'listrik pabrik': .6, 'air dan utilitas': .5, 'pemeliharaan mesin': .4, 'mutu dan sanitasi': .3}

# ------------------------------------------------------------------ lapis umum: penyesuaian terhadap PRD-01
AS1, AS2, AS3, AS4, SEWA = 'lini mesin kertas', 'corrugator baru', 'truk angkut', 'peralatan kantor', 'gudang roll sewaan'
L1_UBAH = {  # (id, indeks PRD-01 sesudah ganti nama): nilai baru untuk semua periode yang ada
 ('L1.9.TARIF_JAM_HARIAN', ''): TARIF_JAM,
 ('L1.9.HC_DASAR', 'k=LANGSUNG'): 44, ('L1.9.GAJI_POKOK', 'k=LANGSUNG'): 4800000,
 ('L1.9.HC_DASAR', 'k=TIDAK_LANGSUNG'): 14, ('L1.9.GAJI_POKOK', 'k=TIDAK_LANGSUNG'): 4200000,
 ('L1.9.HC_DASAR', 'k=STAF_PABRIK'): 7, ('L1.9.HC_DASAR', 'k=JUAL'): 6, ('L1.9.HC_DASAR', 'k=UMUM'): 9,
 ('L1.9.IMBALAN_KERJA', ''): 9000000, ('L1.9.BAYAR_PESANGON', ''): 12000000,
 ('L1.8.PROMOSI_DASAR', ''): 12000000,
 ('L1.10.SEWA_KANTOR_DASAR', 'd=keuangan dan umum'): 12000000, ('L1.10.PROFESIONAL_DASAR', 'd=keuangan dan umum'): 20000000,
 ('L1.10.ATK_DASAR', 'd=keuangan dan umum'): 2000000,
 ('L1.11.UMUR', 'a=' + AS1): 240, ('L1.11.HARGA_AWAL', 'a=' + AS1): 36000000000, ('L1.11.AKUM_AWAL', 'a=' + AS1): 12000000000,
 ('L1.11.TGL', 'a=' + AS1): '2019-01',
 ('L1.11.UMUR', 'a=' + AS2): 120, ('L1.11.NILAI_SISA', 'a=' + AS2): 100000000,
 ('L1.11.NILAI_SISA', 'a=' + AS3): 120000000, ('L1.11.HARGA_AWAL', 'a=' + AS3): 1200000000, ('L1.11.AKUM_AWAL', 'a=' + AS3): 500000000,
 ('L1.11.HARGA_AWAL', 'a=' + AS4): 150000000, ('L1.11.AKUM_AWAL', 'a=' + AS4): 70000000,
 ('L1.11.HASIL_JUAL', 'a=' + AS3): 600000000,
 ('L1.12.BAYAR_SEWA', 'l=' + SEWA): 45000000, ('L1.12.PREPAID_BAYAR', ''): 48000000,
 ('L1.12.ANGSURAN', 'f=kredit investasi'): 250000000, ('L1.12.PLAFON', 'f=rekening koran'): 6000000000, ('L1.12.KAS_MIN', ''): 1500000000,
 ('L1.14.DPO_BAHAN', ''): 30,
 ('L1.13.PORSI_PPN_MASUKAN', ''): .95,
 ('L1.13.PPH25', ''): 150000000, ('L1.13.KOREKSI', ''): 8000000, ('L1.15.PDPT_BUNGA', ''): 1500000, ('L1.15.LAIN_LAIN', ''): 4000000,
 ('L1.13.DIVIDEN', ''): 800000000,
}
L1_CAPEX = {'2027-01': 900000000, '2027-02': 600000000}            # corrugator baru
KANAL_L1 = {  # per kanal: kirim per ton, komisi, listing per bulan, CKPN, DSO, porsi kena PPN
 KONV: (180000, .005, 0, .01, 45, 1), PENG: (300000, 0, 0, .015, 60, 1)}

# ------------------------------------------------------------------ saldo pembuka 31 Des 2026
STOK0 = {  # m: (ton, nilai)
 OCC: (950, 950 * 2950000), PULP: (40, 40 * 9000000), KIMIA: (30, 30 * 8000000), BBM: (380, 380 * 1300000), ROLL: (180, 180 * 7800000), LEM: (12, 12 * 12000000)}
WIP0 = {KK: 240000000, KG: 150000000}
FG0 = {KK: (700, 700 * 6900000), KG: (60, 60 * 10600000)}   # stok kertas pembuka besar: Januari produksi rendah
IK0 = {AFAL: (25, 25 * 2000000)}
PIUTANG0 = {KONV: 13500000000, PENG: 10500000000}
O = dict(kas=3000000000, prepaid=30000000, akrual=150000000, utang_bahan=7500000000, utang_lain=600000000, imbalan=900000000, ppn=300000000,
         modal=20000000000, ki=14000000000, rk=1500000000,
         gaji={'LANGSUNG': 34000000, 'TIDAK_LANGSUNG': 10500000, 'STAF_PABRIK': 9000000, 'JUAL': 6000000, 'UMUM': 14500000},
         bpjs={'LANGSUNG': 6500000, 'TIDAK_LANGSUNG': 2000000, 'STAF_PABRIK': 1700000, 'JUAL': 1600000, 'UMUM': 2900000},
         thr={'LANGSUNG': 160000000, 'TIDAK_LANGSUNG': 46000000, 'STAF_PABRIK': 42000000, 'JUAL': 27000000, 'UMUM': 67000000})


# ================================================================== tulis
def num(v):
    v = F(str(v)) if not isinstance(v, F) else v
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

ang = [['p', 'E3', p, ''] for p in P] + [['c', 'E3', c, ''] for c in C] + [['s', 'E3', s, f'L2.E3.BASIS_UPAH={BASIS[s]}'] for s in S]
ang += [['m', 'E3', m, ''] for m in M] + [['b', 'E3', b, ''] for b in B] + [['j', 'E3', j, ''] for j in J]
for r in csv.DictReader(open(ASAL + '/anggota.csv')):
    if r['dimensi'] in 'gkudalf': ang.append([r['dimensi'], r['lingkup'], GANTI.get(r['anggota'], r['anggota']), r['atribut']])
W(MAS + '/anggota.csv', ['dimensi', 'lingkup', 'anggota', 'atribut'], ang)

IS = []
def add(i, x, per, v): IS.append([i, x, per, v if isinstance(v, str) else num(v)])
def addt(i, x, vs):
    if not isinstance(vs, list): vs = [vs] * 3
    if len(set(vs)) == 1: add(i, x, '*', vs[0])
    else:
        for t, v in zip(T, vs): add(i, x, t, v)

# lapis umum dari PRD-01: anggota dinamai ulang, besaran disesuaikan; baris berkanal ditulis ulang
for r in csv.DictReader(open(ASAL + '/isian.csv')):
    if not r['id'].startswith('L1.') or 'c=' in r['indeks']: continue
    x = ren(r['indeks']); k = (r['id'], x)
    if r['id'] == 'L1.11.CAPEX': continue
    v = L1_UBAH.get(k, r['nilai'])
    add(r['id'], x, r['periode'], v)
for t, v in L1_CAPEX.items(): add('L1.11.CAPEX', 'a=' + AS2, t, v)
for c, (kirim, kom, lst, ck, dso, ppn) in KANAL_L1.items():
    add('L1.8.KIRIM_UNIT', ix(c=c), '*', kirim)
    if kom: add('L1.8.KOMISI_PCT', ix(c=c), '*', kom)
    if lst:
        for t in T: add('L1.8.LISTING', ix(c=c), t, lst)
    add('L1.14.CKPN_PCT', ix(c=c), '*', ck); add('L1.14.DSO', ix(c=c), '*', dso); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', ppn)

# engine E3 dan lapis khusus: isi pada lapis paling khusus
for (p, c), vs in VOL.items():
    for t, v in zip(T, vs): add(E + 'VOL_JUAL', ix(p=p, c=c), t, v)
for p in P:
    add(K3 + 'PORSI_GRADE_A', ix(p=p), '*', PORSI_GRADE_A[p]); add(K3 + 'DISKON_GRADE_B', ix(p=p), '*', DISKON_GRADE_B[p])
    for c in C:
        if (p, c) not in VOL: continue
        add(K3 + 'HARGA_DASAR', ix(p=p, c=c), '*', HARGA_DASAR[(p, c)])
        add(E + 'DISKON_PCT', ix(p=p, c=c), '*', DISKON[c])
        if c in KLAIM: add(E + 'KLAIM_PCT', ix(p=p, c=c), '*', KLAIM[c])
        if c in RETUR: add(E + 'RETUR_PCT', ix(p=p, c=c), '*', RETUR[c])
addt(K3 + 'HARGA_IKUTAN_L3', ix(b=AFAL), H_AFAL); add(K3 + 'BIAYA_OLAH_IKUTAN', ix(b=AFAL), '*', OLAH_AFAL)
add(E + 'DIO_IKUTAN', ix(b=AFAL), '*', DIO_AFAL)
L3HENTI = {PUL: 'HENTI_PULP', PM: 'HENTI_MESIN', REW: 'HENTI_REWIND', CNV: 'HENTI_CONV'}
L3JAM = {PUL: ('JAM_PULP', JAM_PULP), REW: ('JAM_REWIND', JAM_REWIND), CNV: ('JAM_CONV', JAM_CONV)}
ton_jam = KECEPATAN[KK] * LEBAR[KK] * GSM[KK] * FAKTOR_KAP[KK]
for s in S:
    add(E + 'LINI', ix(s=s), '*', LINI[s]); add(E + 'SHIFT', ix(s=s), '*', SHIFT[s]); add(E + 'JAM_SHIFT', ix(s=s), '*', JAMSHIFT[s])
    add(E + 'BASIS_UPAH', ix(s=s), '*', BASIS[s]); add(K3 + L3HENTI[s], '', '*', HENTI[s])
    if s in L3JAM:
        nama, d = L3JAM[s]
        for p, v in d.items(): add(K3 + nama, ix(p=p), '*', v)
        kap = F(1) / F(str(min(d.values())))
    else:
        kap = F(str(ton_jam))
    # kapasitas input per jam per lini: dari produk yang benar-benar melalui tahap itu (KAP_JAM tanpa baris lapis 3)
    add(E + 'KAP_JAM', ix(s=s), '*', kap)
    add(E + 'ORANG_PER_LINI', ix(s=s), '*', ORANG_PER_LINI[s])
for (p, s), v in JO.items(): add(K3 + 'JAM_ORANG_TAHAP', ix(p=p, s=s), '*', v)
for p, s in TIDAK_LEWAT: add(E + 'TIDAK_LEWAT', ix(p=p, s=s), '*', 'YA')
add(E + 'HC_HARIAN', '', '*', HC_HARIAN)
for s, v in SHIFT_CAD.items(): add(E + 'SHIFT_CADANGAN', ix(s=s), '*', v)
for s, v in BIAYA_SHIFT.items(): add(E + 'BIAYA_SHIFT_DASAR', ix(s=s), '*', v)
add(K3 + 'KAP_NORMAL_L3', '', '*', KAPN)
for nama, d in (('KECEPATAN', KECEPATAN), ('LEBAR', LEBAR), ('GSM', GSM), ('FAKTOR_KAP', FAKTOR_KAP),
                ('KADAR_AIR', KADAR_AIR), ('SAMPAH_PCT', SAMPAH_PCT), ('REND_MESIN', REND_MESIN), ('REND_REWIND', REND_REWIND), ('REND_CONV', REND_CONV),
                ('BROKE_PCT', BROKE_PCT), ('TRIM_REWIND', TRIM_REWIND), ('TRIM_CONV', TRIM_CONV),
                ('RESEP_OCC', RESEP_OCC), ('PULP_TON', PULP_TON), ('KIMIA_TON', KIMIA_TON), ('UAP_TON', UAP_TON),
                ('M2_PCS', M2_PCS), ('GSM_LAPIS', GSM_LAPIS), ('TAKE_UP', TAKE_UP), ('PCS_PER_UNIT', PCS_PER_UNIT), ('LEM_TON', LEM_TON),
                ('LISTRIK_PULP', LISTRIK_PULP), ('LISTRIK_MESIN', LISTRIK_MESIN), ('LISTRIK_REWIND', LISTRIK_REWIND), ('LISTRIK_CONV', LISTRIK_CONV),
                ('HARI_STOK_JADI', HARI_STOK), ('SUSUT_OPNAME', SUSUT_OPNAME)):
    for p, v in d.items(): addt(K3 + nama, ix(p=p), v)
add(K3 + 'RASIO_UAP', '', '*', RASIO_UAP); add(K3 + 'SUSUT_UAP', '', '*', SUSUT_UAP); add(K3 + 'KG_PER_UNIT', '', '*', KG_PER_UNIT)
for p in P: add(E + 'HARI_WIP', ix(p=p), '*', HARI_WIP[p]); add(E + 'LUAS_PRODUK', ix(p=p), '*', LUAS[p])
for m in M:
    addt(K3 + L3HARGA[m], '', HARGA[m]); addt(K3 + 'HARI_STOK_BAHAN', ix(m=m), DIOB[m])
    if m in POTONGAN_LOT: add(K3 + 'POTONGAN_LOT', ix(m=m), '*', POTONGAN_LOT[m])
add(K3 + 'HARGA_LISTRIK', '', '*', H_LISTRIK)
add(E + 'PORSI_BERSAMA', '', '*', 1)
for g, v in POOL_DASAR.items(): add(E + f'POOL_{g}_DASAR', '', '*', v)
for g, v in POOL_TARIF.items(): add(E + f'POOL_{g}_TARIF', '', '*', v)
for g, v in POOL_VAR.items(): add(E + 'POOL_VAR_PCT', ix(g=g), '*', v)
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ------------------------------------------------------------------ saldo_awal dan tb_awal
SA = []
def sa(i, x, v): SA.append([i, x, num(v)])
ckpn = {c: F(PIUTANG0[c]) * F(str(KANAL_L1[c][3])) for c in C}
sa('L1.15.KAS', '', O['kas'])
for c in C: sa('L1.14.PIUTANG', ix(c=c), PIUTANG0[c]); sa('L1.14.CKPN_SALDO', ix(c=c), ckpn[c])
for m in M: sa(E + 'STOK_UNIT', ix(m=m), STOK0[m][0]); sa(E + 'SALDO_BAHAN', ix(m=m), STOK0[m][1])
for p in P: sa(E + 'SALDO_WIP', ix(p=p), WIP0[p]); sa(E + 'STOK_JADI_UNIT', ix(p=p), FG0[p][0]); sa(E + 'SALDO_JADI', ix(p=p), FG0[p][1])
for b in B: sa(E + 'STOK_IKUTAN_UNIT', ix(b=b), IK0[b][0]); sa(E + 'SALDO_IKUTAN', ix(b=b), IK0[b][1])
isi = {(r[0], r[1]): r[3] for r in IS}
ASET = [a for t, _, a, _ in ang if t == 'a']
harga = {a: F(isi.get(('L1.11.HARGA_AWAL', ix(a=a)), 0)) for a in ASET}
akum = {a: F(isi.get(('L1.11.AKUM_AWAL', ix(a=a)), 0)) for a in ASET}
for a in ASET: sa('L1.11.HARGA', ix(a=a), harga[a]); sa('L1.11.AKUM', ix(a=a), akum[a]); sa('L1.11.ADP', ix(a=a), 0)
sa('L1.12.PINJAMAN', ix(f='kredit investasi'), O['ki']); sa('L1.12.PINJAMAN', ix(f='rekening koran'), O['rk'])
sa('L1.12.ROU', ix(l=SEWA), 0); sa('L1.12.LIAB_SEWA', ix(l=SEWA), 0)
sa('L1.12.PREPAID_SALDO', '', O['prepaid']); sa('L1.12.AKRUAL', '', O['akrual']); sa('L1.12.PROVISI', '', 0)
sa('L1.14.UTANG_BAHAN', '', O['utang_bahan']); sa('L1.14.UTANG_LAIN', '', O['utang_lain'])
KK_ = ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK', 'JUAL', 'UMUM']
for k in KK_:
    sa('L1.9.UTANG_GAJI', ix(k=k), O['gaji'][k]); sa('L1.9.UTANG_BPJS', ix(k=k), O['bpjs'][k])
    sa('L1.9.UTANG_THR', ix(k=k), O['thr'][k]); sa('L1.9.UTANG_BONUS', ix(k=k), 0)
sa('L1.9.LIAB_IMBALAN', '', O['imbalan']); sa('L1.13.SALDO_PPN', '', O['ppn']); sa('L1.13.UTANG_PPH', '', 0)
sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', 0); sa('L1.13.MODAL', '', O['modal'])
TB0 = [('KAS', O['kas']), ('PIUTANG', sum(PIUTANG0.values())), ('CKPN', -sum(ckpn.values())), ('PREPAID', O['prepaid']),
       ('PERS_BAHAN', sum(v for _, v in STOK0.values())), ('PERS_WIP', sum(WIP0.values())), ('PERS_JADI', sum(v for _, v in FG0.values())),
       ('PERS_IKUTAN', sum(v for _, v in IK0.values())), ('ASET_TETAP', sum(harga.values())), ('AKUM', -sum(akum.values())),
       ('UTANG_USAHA', -O['utang_bahan']), ('UTANG_LAIN', -O['utang_lain']), ('AKRUAL', -O['akrual']),
       ('UTANG_THR', -sum(O['thr'].values())), ('UTANG_GAJI', -sum(O['gaji'].values())), ('UTANG_BPJS', -sum(O['bpjs'].values())),
       ('LIAB_IMBALAN', -O['imbalan']), ('UTANG_PPN', -O['ppn']),
       ('UTANG_BANK', -(O['ki'] + O['rk'])), ('MODAL', -O['modal'])]
TB0 = [(a, F(str(v)) if not isinstance(v, F) else v) for a, v in TB0]
laba = sum(v for _, v in TB0)                     # saldo laba ditahan = penyeimbang neraca pembuka
assert laba > 0, laba
TB0.append(('SALDO_LABA', -laba))
sa('L1.13.SALDO_LABA', '', laba); sa('L1.13.AKUM_OCI', '', 0)
W(MAS + '/saldo_awal.csv', ['id', 'indeks', 'nilai'], SA)
W(MAS + '/tb_awal.csv', ['akun', 'nilai'], [[a, num(v)] for a, v in TB0])

# ------------------------------------------------------------------ pemeriksaan berkas
assert sum(v for _, v in TB0) == 0
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', E + 'SALDO_BAHAN': 'PERS_BAHAN', E + 'SALDO_WIP': 'PERS_WIP',
         E + 'SALDO_JADI': 'PERS_JADI', E + 'SALDO_IKUTAN': 'PERS_IKUTAN', 'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L1.12.PINJAMAN': 'UTANG_BANK',
         'L1.12.PREPAID_SALDO': 'PREPAID', 'L1.12.AKRUAL': 'AKRUAL', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA', 'L1.14.UTANG_LAIN': 'UTANG_LAIN',
         'L1.9.UTANG_GAJI': 'UTANG_GAJI', 'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR', 'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN',
         'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.MODAL': 'MODAL', 'L1.13.SALDO_LABA': 'SALDO_LABA'}
jml = {}
for i, x, v in SA:
    if i in mapsa: jml[mapsa[i]] = jml.get(mapsa[i], 0) + F(v)
    else: assert F(v) == 0 or i in (E + 'STOK_UNIT', E + 'STOK_JADI_UNIT', E + 'STOK_IKUTAN_UNIT'), i
for a, v in TB0: assert abs(jml[a]) == abs(v), (a, jml[a], v)
rd = lambda f: list(csv.DictReader(open(OUT + '/' + f, encoding='utf-8')))
di = {r['id']: r for r in rd('DAFTAR-INPUT.csv')}
for f in ('registry-L2-E3.csv',):   # baris registry yang lebih baru dari DAFTAR-INPUT.csv (penanda rute)
    for r in csv.DictReader(open(OUT + '/paket/' + f, encoding='utf-8')):
        if r['id'] not in di: di[r['id']] = r
for i, x, per, v in IS:
    assert i in di, i
    dims = [d for d in di[i]['dimensi'].split(',') if d and d != '-']
    assert ([kv.split('=')[0] for kv in x.split('|')] if x else []) == dims, (i, x, dims)
    assert di[i]['tipe'] == 'ASUMSI' or i.startswith('L1.11.'), (i, di[i]['tipe'])   # register aset tetap pembuka (K-06)
ps = {r['id']: r for r in rd('POS-SALDO.csv')}
for i, x, v in SA:
    dims = [d for d in ps[i]['dimensi'].split(',') if d and d != '-']
    assert ([kv.split('=')[0] for kv in x.split('|')] if x else []) == dims, (i, x, dims)
angset = {(a[0], a[2]) for a in ang}
for row in IS + [[r[0], r[1]] for r in SA]:
    for kv in filter(None, row[1].split('|')):
        d, v = kv.split('=', 1); assert (d, v) in angset, (row[0], kv)
akun_ok = {r['kunci'] for r in rd('AKUN-TB.csv')}
for a, _ in TB0: assert a in akun_ok, a
# anggota lapis 3 sama dengan catatan baris DIMENSI registry
reg = list(csv.DictReader(open(OUT + '/paket/registry-L3-PRD-19.csv', encoding='utf-8')))
for r in reg:
    if r['tipe'] == 'DIMENSI':
        assert [a[2] for a in ang if a[0] == r['dimensi']] == [x.strip() for x in r['catatan'].split(';')], r['id']
# lapis paling khusus: tidak ada sel engine yang diisi padahal punya pengisi lapis 3
isi_engine = {(i, x) for i, x, _, _ in IS if i.startswith(E)}
for r in reg:
    for tuj in filter(None, [r['masuk_ke']]):
        mm = re.match(r'(L2\.E3\.\w+)(?:\[(.*)\])?', tuj); tid, sel = mm.group(1), mm.group(2) or ''
        tetap = dict(kv.split('=', 1) for kv in sel.split(',') if '=' in kv)
        for i, x in isi_engine:
            if i != tid: continue
            dx = dict(kv.split('=', 1) for kv in x.split('|') if kv)
            assert not all(dx.get(k) == v for k, v in tetap.items()), ('isi di lapis 3', i, x, r['id'])
# semua input ASUMSI lapis 3 terisi
asumsi3 = [r['id'] for r in reg if r['tipe'] == 'ASUMSI']
kosong = [i for i in asumsi3 if i not in {q[0] for q in IS}]
assert not kosong, kosong
print('isian', len(IS), '| saldo_awal', len(SA), '| tb_awal', len(TB0), 'jumlah', sum(v for _, v in TB0), '| saldo laba pembuka', num(laba),
      '| ASUMSI lapis 3 terisi', len(asumsi3), '| tidak lewat', len(TIDAK_LEWAT))
