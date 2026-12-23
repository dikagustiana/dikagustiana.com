# Menulis masukan REKAAN PRD-05 (pabrik pakan ternak rekaan), tiga bulan BP Jan-Mar 2027.
# Lapis umum berangkat dari masukan PRD-01 (disalin, anggota dan besaran disesuaikan); isian engine E3 dan lapis khusus ditulis baru.
# Satuan produk dan bahan curah: ton; karung: lembar. Paket ini TIDAK punya kunci hitung tangan. Pakai: python3 -I tulis_masukan.py
import csv, os
from fractions import Fraction as F

ASAL = '/home/claude/backtest/PRD-01/masukan'
OUT = '/home/claude/backtest/PRD-05'
MAS = OUT + '/masukan'
T = ['2027-01', '2027-02', '2027-03']
K3, E = 'L3.PRD05.', 'L2.E3.'

# ------------------------------------------------------------------ anggota
P = ['pakan unggas', 'pakan ruminansia', 'pakan akuakultur']
C = ['peternak mitra', 'distributor dan toko pakan', 'peternak mandiri']
S = ['penggilingan', 'pencampuran', 'pelet dan pendinginan', 'pengemasan']        # urutan = urutan alir
M = ['jagung dan bahan kasar', 'bungkil dan sumber protein', 'premix dan aditif', 'karung']
B = ['debu dan sisa giling']
J = ['listrik', 'uap']
BASIS = {'penggilingan': 'JAM', 'pencampuran': 'BULANAN', 'pelet dan pendinginan': 'BULANAN', 'pengemasan': 'BORONG'}
GANTI = {'mesin proses utama': 'hammer mill dan pellet mill', 'pengering baru': 'pengering jagung baru', 'kendaraan distribusi': 'truk pengiriman pakan',
         'gudang barang jadi': 'gudang bahan sewaan'}           # anggota lapis umum PRD-01 yang dinamai ulang
UN, RU, AK = P

# ------------------------------------------------------------------ penjualan (ton; Februari sepi karena hari pendek dan siklus panen ayam, Maret naik)
VOL = {  # (p, c): [Jan, Feb, Mar]
 (UN, 'peternak mitra'): [300, 250, 330], (UN, 'distributor dan toko pakan'): [220, 185, 240], (UN, 'peternak mandiri'): [80, 65, 90],
 (RU, 'distributor dan toko pakan'): [120, 105, 130], (RU, 'peternak mandiri'): [70, 60, 80],
 (AK, 'peternak mitra'): [60, 50, 70], (AK, 'distributor dan toko pakan'): [70, 60, 80], (AK, 'peternak mandiri'): [20, 15, 25],
}
HARGA = {UN: [8300000, 8700000, 8900000], RU: [0, 7500000, 7700000], AK: [11500000, 12000000, 12400000]}   # Rp/ton, urut C
DISKON = {'peternak mitra': .02, 'distributor dan toko pakan': .05}
KLAIM = {'peternak mitra': .005}
RETUR = {'distributor dan toko pakan': .003}

# ------------------------------------------------------------------ kapasitas (laju pelet 3 ton/jam; jam mesin pelet per ton = 1/laju)
LINI = {s: 1 for s in S}
SHIFT = {s: 2 for s in S}
JAMSHIFT = {s: 8 for s in S}
HENTI = {'penggilingan': .05, 'pencampuran': .05, 'pelet dan pendinginan': .08, 'pengemasan': .04}
LAJU_PELET = 3
KAP_JAM = {'penggilingan': 8, 'pencampuran': 6, 'pengemasan': 5}       # ton masuk per jam per lini; tanpa baris lapis 3
SHIFT_CAD = {'pelet dan pendinginan': 1}
BIAYA_SHIFT = {'pelet dan pendinginan': 30000000}
JM = {  # jam mesin per ton masuk tahap: giling (L3), campur, pelet, kemas
 UN: [.10, F(1, 6), F(1, 3), .18], RU: [.09, F(1, 6), F(1, 3), .18], AK: [.14, F(1, 6), F(1, 3), .2]}
JO = {  # jam orang per ton masuk tahap
 UN: [.2, .25, .4, .9], RU: [.2, .25, .4, .9], AK: [.3, .3, .5, 1.2]}
KAPN = .85
ORANG_PER_LINI = {'penggilingan': 1, 'pencampuran': 1, 'pelet dan pendinginan': 2, 'pengemasan': 4}
HC_HARIAN = 4
TARIF_BORONG = {'pengemasan': 25000}                            # per ton keluar tahap kemas
TARIF_JAM = 22000

# ------------------------------------------------------------------ rendemen dan produk ikutan
LOSS_GILING = {UN: .004, RU: .005, AK: .004}
KOEF_DEBU = {UN: .008, RU: .01, AK: .006}
REND_CAMPUR = {UN: .998, RU: .997, AK: .998}
FINES = {UN: .03, RU: .02, AK: .04}
SHRINK = {UN: .012, RU: .01, AK: .018}
REJECT = {UN: .003, RU: .003, AK: .004}
OVERWEIGHT = {UN: .004, RU: .005, AK: .003}
H_DEBU = [1800000, 1800000, 1700000]
BIAYA_IKUTAN = .1
DIO_IKUTAN = 5

# ------------------------------------------------------------------ bahan dan energi
FORMULA = {  # porsi per ton campuran: jagung dan bahan kasar, bungkil dan sumber protein, premix dan aditif
 UN: [.58, .39, .03], RU: [.66, .32, .02], AK: [.30, .64, .06]}
KARUNG_TON = {UN: 20, RU: 20, AK: F(100, 3)}                   # karung 50 kg; akuakultur 30 kg
DOSING = {'jagung dan bahan kasar': .003, 'bungkil dan sumber protein': .003, 'premix dan aditif': .005, 'karung': .01}
KA = [.03, .03, .05]                                           # susut air sampai kadar simpan; Maret panen raya, jagung lebih basah
REFAKSI_RP = [60000, 60000, 120000]
HARGA_JAGUNG = [5200000, 5300000, 4700000]                     # Rp/ton basah; Maret panen raya
BBM_DRYER = [12, 12, 20]                                       # kg bahan bakar per ton basah
HARGA_BBM = 1500
HARGA_BUNGKIL, HARGA_PREMIX, HARGA_KARUNG = 7600000, 22000000, 4500
LISTRIK_GILING = {UN: 9, RU: 8, AK: 14}
LISTRIK_PELET = {UN: 16, RU: 15, AK: 28}
UAP_TON = {UN: 60, RU: 55, AK: 90}
HENERGI = {'listrik': 1450, 'uap': 380}

# ------------------------------------------------------------------ stok
HARI_WIP = {UN: F(1, 2), RU: F(1, 2), AK: F(1, 2)}
HARI_STOK = {UN: 5, RU: 6, AK: 10}
DIOB = {'jagung dan bahan kasar': 30, 'bungkil dan sumber protein': 20, 'premix dan aditif': 30, 'karung': 30}
HAPUS = {UN: .002, RU: .002, AK: .005}
LUAS = {UN: 600, RU: 300, AK: 300}

# ------------------------------------------------------------------ overhead pabrik
POOL_DASAR = {'LISTRIK': 20000000, 'AIR': 5000000, 'PEML_MESIN': 15000000, 'PEML_BANG': 5000000, 'RT_PABRIK': 4000000, 'MUTU': 10000000, 'ASURANSI_PABRIK': 4000000}
POOL_TARIF = {'LISTRIK': 25000, 'AIR': 3000, 'PEML_MESIN': 15000}     # per jam mesin
POOL_VAR = {'SDM tidak langsung': .2, 'listrik pabrik': .6, 'air dan utilitas': .5, 'pemeliharaan mesin': .4, 'mutu dan sanitasi': .3}

# ------------------------------------------------------------------ lapis umum: penyesuaian terhadap PRD-01
A_MESIN, A_DRYER, A_TRUK, L_GUDANG = GANTI['mesin proses utama'], GANTI['pengering baru'], GANTI['kendaraan distribusi'], GANTI['gudang barang jadi']
L1_UBAH = {  # (id, indeks PRD-01 sesudah ganti nama): nilai baru untuk semua periode yang ada
 ('L1.9.TARIF_JAM_HARIAN', ''): TARIF_JAM,
 ('L1.9.HC_DASAR', 'k=LANGSUNG'): 18, ('L1.9.GAJI_POKOK', 'k=LANGSUNG'): 4300000,
 ('L1.9.HC_DASAR', 'k=TIDAK_LANGSUNG'): 8, ('L1.9.GAJI_POKOK', 'k=TIDAK_LANGSUNG'): 4000000,
 ('L1.9.HC_DASAR', 'k=STAF_PABRIK'): 6, ('L1.9.HC_DASAR', 'k=JUAL'): 8, ('L1.9.HC_DASAR', 'k=UMUM'): 7,
 ('L1.9.IMBALAN_KERJA', ''): 7000000, ('L1.9.BAYAR_PESANGON', ''): 10000000,
 ('L1.8.PROMOSI_DASAR', ''): 30000000,
 ('L1.10.SEWA_KANTOR_DASAR', 'd=keuangan dan umum'): 10000000, ('L1.10.PROFESIONAL_DASAR', 'd=keuangan dan umum'): 20000000,
 ('L1.10.ATK_DASAR', 'd=keuangan dan umum'): 2500000,
 ('L1.11.UMUR', 'a=' + A_MESIN): 180, ('L1.11.HARGA_AWAL', 'a=' + A_MESIN): 6000000000, ('L1.11.AKUM_AWAL', 'a=' + A_MESIN): 2000000000,
 ('L1.11.TGL', 'a=' + A_MESIN): '2021-07',
 ('L1.11.UMUR', 'a=' + A_DRYER): 120, ('L1.11.NILAI_SISA', 'a=' + A_DRYER): 60000000,
 ('L1.11.NILAI_SISA', 'a=' + A_TRUK): 120000000, ('L1.11.HARGA_AWAL', 'a=' + A_TRUK): 900000000,
 ('L1.11.AKUM_AWAL', 'a=' + A_TRUK): 350000000,
 ('L1.11.HARGA_AWAL', 'a=peralatan kantor'): 80000000, ('L1.11.AKUM_AWAL', 'a=peralatan kantor'): 40000000,
 ('L1.11.HASIL_JUAL', 'a=' + A_TRUK): 540000000,
 ('L1.12.BAYAR_SEWA', 'l=' + L_GUDANG): 40000000, ('L1.12.PREPAID_BAYAR', ''): 36000000,
 ('L1.12.ANGSURAN', 'f=kredit investasi'): 50000000, ('L1.12.PLAFON', 'f=rekening koran'): 2500000000, ('L1.12.KAS_MIN', ''): 800000000,
 ('L1.13.PPH25', ''): 60000000, ('L1.13.KOREKSI', ''): 5000000, ('L1.15.PDPT_BUNGA', ''): 800000, ('L1.15.LAIN_LAIN', ''): 3000000,
 ('L1.13.DIVIDEN', ''): 500000000,
}
L1_CAPEX = {'2027-01': 400000000, '2027-02': 200000000}            # pengering jagung baru
KANAL_L1 = {  # per kanal: kirim per ton, komisi, listing per bulan, CKPN, DSO, porsi kena PPN
 'peternak mitra': (180000, 0, 0, .01, 30, 1), 'distributor dan toko pakan': (140000, .01, 0, .015, 21, 1),
 'peternak mandiri': (50000, 0, 0, .005, 3, 1)}

# ------------------------------------------------------------------ saldo pembuka 31 Des 2026
STOK0 = {  # m: (unit, nilai)
 'jagung dan bahan kasar': (480, 480 * 5250000), 'bungkil dan sumber protein': (330, 330 * 7550000), 'premix dan aditif': (25, 25 * 22000000),
 'karung': (22000, 22000 * 4500)}
WIP0 = {UN: 70000000, RU: 20000000, AK: 26000000}
FG0 = {UN: (100, 100 * 7400000), RU: (40, 40 * 6800000), AK: (50, 50 * 8600000)}
IK0 = {'debu dan sisa giling': (4, 4 * 1600000)}
PIUTANG0 = {'peternak mitra': 3400000000, 'distributor dan toko pakan': 2500000000, 'peternak mandiri': 150000000}
O = dict(kas=1500000000, prepaid=18000000, akrual=60000000, utang_bahan=4100000000, utang_lain=350000000, imbalan=320000000, ppn=120000000,
         modal=5000000000, ki=3000000000, rk=500000000,
         gaji={'LANGSUNG': 25000000, 'TIDAK_LANGSUNG': 5400000, 'STAF_PABRIK': 7500000, 'JUAL': 7800000, 'UMUM': 11000000},
         bpjs={'LANGSUNG': 2300000, 'TIDAK_LANGSUNG': 1200000, 'STAF_PABRIK': 1500000, 'JUAL': 1800000, 'UMUM': 2300000},
         thr={'LANGSUNG': 50000000, 'TIDAK_LANGSUNG': 21000000, 'STAF_PABRIK': 36000000, 'JUAL': 36000000, 'UMUM': 52000000})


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

ang = [['p', 'E3', p, ''] for p in P] + [['c', 'E3', c, ''] for c in C] + [['s', 'E3', s, f'L2.E3.BASIS_UPAH={BASIS[s]}'] for s in S]
ang += [['m', 'E3', m, ''] for m in M] + [['b', 'E3', b, ''] for b in B] + [['j', 'E3', j, ''] for j in J]
for r in csv.DictReader(open(ASAL + '/anggota.csv')):
    if r['dimensi'] in 'gkudalf': ang.append([r['dimensi'], r['lingkup'], GANTI.get(r['anggota'], r['anggota']), r['atribut']])
W(MAS + '/anggota.csv', ['dimensi', 'lingkup', 'anggota', 'atribut'], ang)

IS = []
def add(i, x, per, v): IS.append([i, x, per, v if isinstance(v, str) else num(v)])
def addt(i, x, vs):
    if len(set(vs)) == 1: add(i, x, '*', vs[0])
    else:
        for t, v in zip(T, vs): add(i, x, t, v)

# lapis umum dari PRD-01: anggota dinamai ulang, besaran disesuaikan; baris berkanal ditulis ulang
for r in csv.DictReader(open(ASAL + '/isian.csv')):
    if not r['id'].startswith('L1.') or 'c=' in r['indeks']: continue
    x = ren(r['indeks']); k = (r['id'], x)
    if r['id'] == 'L1.11.CAPEX': continue
    v = L1_UBAH.get(k, r['nilai'])
    add(r['id'], x, r['periode'], v if isinstance(v, str) else v)
for t, v in L1_CAPEX.items(): add('L1.11.CAPEX', 'a=' + A_DRYER, t, v)
for c, (kirim, kom, lst, ck, dso, ppn) in KANAL_L1.items():
    add('L1.8.KIRIM_UNIT', ix(c=c), '*', kirim)
    if kom: add('L1.8.KOMISI_PCT', ix(c=c), '*', kom)
    if lst:
        for t in T: add('L1.8.LISTING', ix(c=c), t, lst)
    add('L1.14.CKPN_PCT', ix(c=c), '*', ck); add('L1.14.DSO', ix(c=c), '*', dso); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', ppn)

# engine E3 dan lapis khusus: isi pada lapis paling khusus
for (p, c), vs in VOL.items():
    for t, v in zip(T, vs): add(E + 'VOL_JUAL', ix(p=p, c=c), t, v)
for p, hs in HARGA.items():
    for c, h in zip(C, hs):
        if h: add(E + 'HARGA', ix(p=p, c=c), '*', h)
for p in P:
    for c in C:
        if (p, c) not in VOL: continue
        if c in DISKON: add(E + 'DISKON_PCT', ix(p=p, c=c), '*', DISKON[c])
        if c in KLAIM: add(E + 'KLAIM_PCT', ix(p=p, c=c), '*', KLAIM[c])
        if c in RETUR: add(E + 'RETUR_PCT', ix(p=p, c=c), '*', RETUR[c])
for b in B:
    addt(K3 + 'HARGA_DEBU', ix(b=b), H_DEBU); add(E + 'BIAYA_IKUTAN_PCT', ix(b=b), '*', BIAYA_IKUTAN); add(E + 'DIO_IKUTAN', ix(b=b), '*', DIO_IKUTAN)
for s in S:
    add(E + 'LINI', ix(s=s), '*', LINI[s]); add(E + 'SHIFT', ix(s=s), '*', SHIFT[s]); add(E + 'JAM_SHIFT', ix(s=s), '*', JAMSHIFT[s])
    add(E + 'BASIS_UPAH', ix(s=s), '*', BASIS[s]); add(K3 + 'HENTI_TAHAP', ix(s=s), '*', HENTI[s])
    if s in KAP_JAM: add(E + 'KAP_JAM', ix(s=s), '*', KAP_JAM[s])
add(K3 + 'LAJU_PELET', '', '*', LAJU_PELET)
for s, v in ORANG_PER_LINI.items(): add(E + 'ORANG_PER_LINI', ix(s=s), '*', v)
add(E + 'HC_HARIAN', '', '*', HC_HARIAN)
for s, v in SHIFT_CAD.items(): add(E + 'SHIFT_CADANGAN', ix(s=s), '*', v)
for s, v in BIAYA_SHIFT.items(): add(E + 'BIAYA_SHIFT_DASAR', ix(s=s), '*', v)
for p in P:
    for s, v in zip(S, JM[p]):
        if s == 'penggilingan': add(K3 + 'JAM_GILING', ix(p=p), '*', v)
        else: add(E + 'JAM_MESIN_UNIT', ix(p=p, s=s), '*', v)
    for s, v in zip(S, JO[p]): add(K3 + 'JAM_ORANG_TAHAP', ix(p=p, s=s), '*', v)
add(K3 + 'KAP_NORMAL_L3', '', '*', KAPN)
for s, v in TARIF_BORONG.items(): add(E + 'TARIF_BORONG', ix(s=s), '*', v)
for p in P:
    add(K3 + 'LOSS_GILING', ix(p=p), '*', LOSS_GILING[p]); add(K3 + 'KOEF_DEBU', ix(p=p), '*', KOEF_DEBU[p])
    add(K3 + 'REND_CAMPUR', ix(p=p), '*', REND_CAMPUR[p]); add(K3 + 'FINES', ix(p=p), '*', FINES[p]); add(K3 + 'SHRINK', ix(p=p), '*', SHRINK[p])
    add(K3 + 'REJECT_KARUNG', ix(p=p), '*', REJECT[p]); add(K3 + 'OVERWEIGHT', ix(p=p), '*', OVERWEIGHT[p])
    for m, v in zip(M, FORMULA[p]): add(K3 + 'PORSI_FORMULA', ix(p=p, m=m), '*', v)
    add(K3 + 'KARUNG_TON', ix(p=p), '*', KARUNG_TON[p])
    add(K3 + 'LISTRIK_GILING', ix(p=p), '*', LISTRIK_GILING[p]); add(K3 + 'LISTRIK_PELET', ix(p=p), '*', LISTRIK_PELET[p]); add(K3 + 'UAP_TON', ix(p=p), '*', UAP_TON[p])
    add(E + 'HARI_WIP', ix(p=p), '*', HARI_WIP[p]); add(K3 + 'HARI_STOK_JADI', ix(p=p), '*', HARI_STOK[p])
    add(E + 'PENGHAPUSAN_PCT', ix(p=p), '*', HAPUS[p]); add(E + 'LUAS_PRODUK', ix(p=p), '*', LUAS[p])
for m, v in DOSING.items(): add(K3 + 'SELISIH_DOSING', ix(m=m), '*', v)
addt(K3 + 'KA_BAHAN', '', KA); addt(K3 + 'REFAKSI_RP', '', REFAKSI_RP); addt(K3 + 'HARGA_JAGUNG', '', HARGA_JAGUNG)
addt(K3 + 'BBM_DRYER', '', BBM_DRYER); add(K3 + 'HARGA_BBM_DRYER', '', '*', HARGA_BBM)
add(K3 + 'HARGA_BUNGKIL', '', '*', HARGA_BUNGKIL); add(K3 + 'HARGA_PREMIX', '', '*', HARGA_PREMIX); add(K3 + 'HARGA_KARUNG', '', '*', HARGA_KARUNG)
for m in M: add(K3 + 'HARI_STOK_BAHAN', ix(m=m), '*', DIOB[m])
for j in J: add(K3 + 'HARGA_ENERGI_L3', ix(j=j), '*', HENERGI[j])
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
sa('L1.12.ROU', ix(l=L_GUDANG), 0); sa('L1.12.LIAB_SEWA', ix(l=L_GUDANG), 0)
sa('L1.12.PREPAID_SALDO', '', O['prepaid']); sa('L1.12.AKRUAL', '', O['akrual']); sa('L1.12.PROVISI', '', 0)
sa('L1.14.UTANG_BAHAN', '', O['utang_bahan']); sa('L1.14.UTANG_LAIN', '', O['utang_lain'])
KK = ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK', 'JUAL', 'UMUM']
for k in KK:
    sa('L1.9.UTANG_GAJI', ix(k=k), O['gaji'][k]); sa('L1.9.UTANG_BPJS', ix(k=k), O['bpjs'][k])
    sa('L1.9.UTANG_THR', ix(k=k), O['thr'][k]); sa('L1.9.UTANG_BONUS', ix(k=k), 0)
sa('L1.9.LIAB_IMBALAN', '', O['imbalan']); sa('L1.13.SALDO_PPN', '', O['ppn']); sa('L1.13.UTANG_PPH', '', 0)
sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', 0); sa('L1.13.MODAL', '', O['modal'])
TB0 = [('KAS', O['kas']), ('PIUTANG', sum(PIUTANG0.values())), ('CKPN', -sum(ckpn.values())), ('PREPAID', O['prepaid']),
       ('PERS_BAHAN', sum(v for _, v in STOK0.values())), ('PERS_WIP', sum(WIP0.values())), ('PERS_JADI', sum(v for _, v in FG0.values())),
       ('PERS_IKUTAN', sum(v for _, v in IK0.values())), ('ASET_TETAP', sum(harga.values())), ('AKUM', -sum(akum.values())),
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
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', E + 'SALDO_BAHAN': 'PERS_BAHAN', E + 'SALDO_WIP': 'PERS_WIP',
         E + 'SALDO_JADI': 'PERS_JADI', E + 'SALDO_IKUTAN': 'PERS_IKUTAN', 'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L1.12.PINJAMAN': 'UTANG_BANK',
         'L1.12.PREPAID_SALDO': 'PREPAID', 'L1.12.AKRUAL': 'AKRUAL', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA', 'L1.14.UTANG_LAIN': 'UTANG_LAIN',
         'L1.9.UTANG_GAJI': 'UTANG_GAJI', 'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR', 'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN',
         'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.MODAL': 'MODAL', 'L1.13.SALDO_LABA': 'SALDO_LABA'}
jml = {}
for i, x, v in SA:
    if i in mapsa: jml[mapsa[i]] = jml.get(mapsa[i], 0) + F(v)
    else: assert F(v) == 0 or i in (E + 'STOK_UNIT', E + 'STOK_JADI_UNIT', E + 'STOK_IKUTAN_UNIT'), i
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
angset = {(a[0], a[2]) for a in ang}
for row in IS + [[r[0], r[1]] for r in SA]:
    for kv in filter(None, row[1].split('|')):
        d, v = kv.split('=', 1); assert (d, v) in angset, (row[0], kv)
akun_ok = {r['kunci'] for r in rd('AKUN-TB.csv')}
for a, _ in TB0: assert a in akun_ok, a
# lapis paling khusus: tidak ada sel engine yang diisi padahal punya pengisi lapis 3
reg = list(csv.DictReader(open(OUT + '/paket/registry-L3-PRD-05.csv', encoding='utf-8')))
import re
isi_engine = {(i, x) for i, x, _, _ in IS if i.startswith(E)}
for r in reg:
    for tuj in filter(None, [r['masuk_ke']]):
        mm = re.match(r'(L2\.E3\.\w+)(?:\[(.*)\])?', tuj); tid, sel = mm.group(1), mm.group(2) or ''
        tetap = dict(kv.split('=', 1) for kv in sel.split(',') if '=' in kv)
        for i, x in isi_engine:
            if i != tid: continue
            dx = dict(kv.split('=', 1) for kv in x.split('|') if kv)
            assert not all(dx.get(k) == v for k, v in tetap.items()), ('isi di lapis 3', i, x, r['id'])
print('isian', len(IS), '| saldo_awal', len(SA), '| tb_awal', len(TB0), 'jumlah', sum(F(v) for _, v in TB0), '| saldo laba pembuka', num(laba))
