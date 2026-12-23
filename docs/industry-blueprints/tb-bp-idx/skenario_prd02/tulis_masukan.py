# Menulis masukan REKAAN PRD-02 (pabrik makanan beku olahan rekaan), tiga bulan BP Jan-Mar 2027.
# Lapis umum berangkat dari masukan PRD-01 (disalin, anggota dan besaran disesuaikan); isian engine E3 dan lapis khusus ditulis baru.
# Paket ini TIDAK punya kunci hitung tangan. Pakai: python3 -I tulis_masukan.py
import csv, os
from fractions import Fraction as F

ASAL = '/home/claude/backtest/PRD-01/masukan'
OUT = '/home/claude/backtest/PRD-02'
MAS = OUT + '/masukan'
T = ['2027-01', '2027-02', '2027-03']
K3, E = 'L3.PRD02.', 'L2.E3.'

# ------------------------------------------------------------------ anggota
P = ['daging olahan beku', 'ikan olahan beku', 'siap saji beku']
C = ['ritel modern', 'horeka dan institusi', 'distributor beku', 'daring']
S = ['thawing', 'penggilingan', 'pembentukan', 'pemasakan', 'pembekuan', 'pengemasan']      # urutan = urutan alir
M = ['protein bahan baku', 'bahan pengisi dan bumbu', 'minyak goreng', 'kemasan primer', 'karton kemasan']
B = ['trimming dan potongan', 'produk turun kelas']
J = ['gas', 'listrik pembekuan', 'uap']
BASIS = {'thawing': 'JAM', 'penggilingan': 'JAM', 'pembentukan': 'BULANAN', 'pemasakan': 'BULANAN', 'pembekuan': 'JAM', 'pengemasan': 'BORONG'}
GANTI = {'mesin proses utama': 'lini produksi beku', 'pengering baru': 'freezer spiral baru', 'kendaraan distribusi': 'kendaraan berpendingin',
         'gudang barang jadi': 'gudang beku sewaan'}           # anggota lapis umum PRD-01 yang dinamai ulang

# ------------------------------------------------------------------ penjualan (kg; Februari sepi sesudah musim liburan, Maret ramai menjelang hari raya)
VOL = {  # (p, c): [Jan, Feb, Mar]
 ('daging olahan beku', 'ritel modern'): [9000, 6000, 11500], ('daging olahan beku', 'horeka dan institusi'): [4000, 2800, 5200],
 ('daging olahan beku', 'distributor beku'): [6000, 4000, 7800], ('daging olahan beku', 'daring'): [1500, 1100, 2000],
 ('ikan olahan beku', 'ritel modern'): [5000, 3400, 6400], ('ikan olahan beku', 'horeka dan institusi'): [2500, 1800, 3200],
 ('ikan olahan beku', 'distributor beku'): [4000, 2700, 5100], ('ikan olahan beku', 'daring'): [800, 600, 1000],
 ('siap saji beku', 'ritel modern'): [2500, 1800, 3200], ('siap saji beku', 'horeka dan institusi'): [3000, 2100, 3800],
 ('siap saji beku', 'daring'): [1200, 900, 1500],
}
HARGA = {'daging olahan beku': [68000, 64000, 70000, 72000], 'ikan olahan beku': [70000, 66000, 71000, 74000], 'siap saji beku': [85000, 79000, 0, 89000]}
DISKON = {'ritel modern': .08, 'horeka dan institusi': .03, 'distributor beku': .1, 'daring': .05}
KLAIM = {'ritel modern': .01}
RETUR = {'ritel modern': .015, 'daring': .01}
BERAT_PAK = {'daging olahan beku': 500, 'ikan olahan beku': 400, 'siap saji beku': 1000}

# ------------------------------------------------------------------ kapasitas
LINI = {'thawing': 2, 'penggilingan': 1, 'pembentukan': 2, 'pemasakan': 1, 'pembekuan': 1, 'pengemasan': 2}
SHIFT = {s: 2 for s in S}
JAMSHIFT = {s: 8 for s in S}
HENTI = {'thawing': .03, 'penggilingan': .05, 'pembentukan': .05, 'pemasakan': .08, 'pembekuan': .05, 'pengemasan': .04}
SHIFT_CAD = {'pemasakan': 1, 'pembekuan': 1}
BIAYA_SHIFT = {'pemasakan': 22000000, 'pembekuan': 26000000}
JM = {  # jam mesin per kg masuk tahap: thawing, giling (L3), bentuk, masak, beku (L3), kemas
 'daging olahan beku': [.0012, .0035, .0060, .0070, .0072, .0050],
 'ikan olahan beku': [.0010, .0030, .0065, .0068, .0070, .0055],
 'siap saji beku': [.0015, .0020, .0080, .0095, .0090, .0045]}
JO = {  # jam orang per kg masuk tahap
 'daging olahan beku': [.004, .006, .012, .006, .004, .015],
 'ikan olahan beku': [.004, .006, .014, .006, .004, .016],
 'siap saji beku': [.005, .004, .020, .010, .005, .014]}
KAPN = .82
ORANG_PER_LINI = {'thawing': 1, 'penggilingan': 1, 'pembentukan': 2, 'pemasakan': 2, 'pembekuan': 1, 'pengemasan': 2}
HC_HARIAN = 6                                                   # pekerja harian untuk tahap berbasis jam; HC LANGSUNG + harian >= kebutuhan stasiun
TARIF_BORONG = {'pengemasan': 350}
TARIF_JAM = 23000

# ------------------------------------------------------------------ rendemen dan produk ikutan
DRIP = {'daging olahan beku': .04, 'ikan olahan beku': .05, 'siap saji beku': .03}
REND_GILING = {'daging olahan beku': .96, 'ikan olahan beku': .95, 'siap saji beku': .97}
KOEF_TRIM = {'daging olahan beku': .03, 'ikan olahan beku': .04, 'siap saji beku': .02}
REND_BENTUK = {'daging olahan beku': .98, 'ikan olahan beku': .97, 'siap saji beku': .98}
REWORK = {'daging olahan beku': .03, 'ikan olahan beku': .04, 'siap saji beku': .02}
LOSS_MASAK = {'daging olahan beku': .08, 'ikan olahan beku': .07, 'siap saji beku': .10}
REND_BEKU = {'daging olahan beku': .99, 'ikan olahan beku': .99, 'siap saji beku': .985}
REJECT = {'daging olahan beku': .03, 'ikan olahan beku': .035, 'siap saji beku': .025}
KOEF_TK = {'daging olahan beku': .02, 'ikan olahan beku': .025, 'siap saji beku': .015}   # bagian dari masuk tahap kemas, <= reject
H_IKUTAN = {'trimming dan potongan': [9000, 9000, 9500], 'produk turun kelas': [30000, 30000, 30000]}
OLAH_IKUTAN = {'trimming dan potongan': .1, 'produk turun kelas': .15}
DIO_IKUTAN = {'trimming dan potongan': 4, 'produk turun kelas': 10}

# ------------------------------------------------------------------ bahan dan energi
RESEP_PROTEIN = {'daging olahan beku': .8, 'ikan olahan beku': .85, 'siap saji beku': .6}
PENGISI = {'daging olahan beku': .22, 'ikan olahan beku': .18, 'siap saji beku': .38}
MINYAK = {'daging olahan beku': .03, 'ikan olahan beku': .04, 'siap saji beku': .02}
KEMASAN_PAK = {'daging olahan beku': 1, 'ikan olahan beku': 1, 'siap saji beku': 1}
KARTON_PAK = {'daging olahan beku': F(1, 20), 'ikan olahan beku': F(1, 24), 'siap saji beku': F(1, 12)}
TAKARAN = {'protein bahan baku': .005, 'bahan pengisi dan bumbu': .01, 'minyak goreng': .02, 'kemasan primer': .01, 'karton kemasan': .005}
GLAZING = .05
HARGA_PROTEIN = [34000, 34000, 35500]
HARGA_LOKAL = {'bahan pengisi dan bumbu': 15000, 'minyak goreng': 19000, 'kemasan primer': 950, 'karton kemasan': 7500}
DIOB = {'protein bahan baku': 10, 'bahan pengisi dan bumbu': 20, 'minyak goreng': 15, 'kemasan primer': 30, 'karton kemasan': 30}
GAS_KG = {'daging olahan beku': .045, 'ikan olahan beku': .04, 'siap saji beku': .06}
LISTRIK_BEKU = {'daging olahan beku': .28, 'ikan olahan beku': .27, 'siap saji beku': .32}
UAP_KG = {'siap saji beku': .35}                                # uap pemasakan, tanpa baris lapis khusus: diisi di sel engine
LISTRIK_KEMAS = {'daging olahan beku': .02, 'ikan olahan beku': .02, 'siap saji beku': .02}  # listrik pembekuan di ruang kemas bersuhu rendah
HENERGI = {'gas': 7500, 'listrik pembekuan': 1450, 'uap': 320}

# ------------------------------------------------------------------ stok
HARI_WIP = {'daging olahan beku': 1, 'ikan olahan beku': 1, 'siap saji beku': 1}
HARI_STOK = {'daging olahan beku': 14, 'ikan olahan beku': 12, 'siap saji beku': 10}
KEDALUWARSA = {'daging olahan beku': .005, 'ikan olahan beku': .008, 'siap saji beku': .012}
UMUR = {'daging olahan beku': 270, 'ikan olahan beku': 180, 'siap saji beku': 120}
LUAS = {'daging olahan beku': 500, 'ikan olahan beku': 350, 'siap saji beku': 300}

# ------------------------------------------------------------------ overhead pabrik
POOL_DASAR = {'LISTRIK': 18000000, 'AIR': 6000000, 'PEML_MESIN': 9000000, 'PEML_BANG': 4000000, 'RT_PABRIK': 3000000, 'MUTU': 8000000, 'ASURANSI_PABRIK': 2500000}
POOL_TARIF = {'LISTRIK': 18000, 'AIR': 4000, 'PEML_MESIN': 7000}     # per jam mesin
POOL_VAR = {'SDM tidak langsung': .2, 'listrik pabrik': .6, 'air dan utilitas': .5, 'pemeliharaan mesin': .4, 'mutu dan sanitasi': .3}

# ------------------------------------------------------------------ lapis umum: penyesuaian terhadap PRD-01
L1_UBAH = {  # (id, indeks PRD-01 sesudah ganti nama): nilai baru untuk semua periode yang ada
 ('L1.9.TARIF_JAM_HARIAN', ''): TARIF_JAM,
 ('L1.9.HC_DASAR', 'k=LANGSUNG'): 24, ('L1.9.GAJI_POKOK', 'k=LANGSUNG'): 4300000,
 ('L1.9.HC_DASAR', 'k=TIDAK_LANGSUNG'): 8, ('L1.9.GAJI_POKOK', 'k=TIDAK_LANGSUNG'): 4000000,
 ('L1.9.HC_DASAR', 'k=STAF_PABRIK'): 5, ('L1.9.HC_DASAR', 'k=JUAL'): 7, ('L1.9.HC_DASAR', 'k=UMUM'): 6,
 ('L1.9.IMBALAN_KERJA', ''): 6000000, ('L1.9.BAYAR_PESANGON', ''): 8000000,
 ('L1.8.PROMOSI_DASAR', ''): 25000000,
 ('L1.10.SEWA_KANTOR_DASAR', 'd=keuangan dan umum'): 9000000, ('L1.10.PROFESIONAL_DASAR', 'd=keuangan dan umum'): 15000000,
 ('L1.10.ATK_DASAR', 'd=keuangan dan umum'): 2000000,
 ('L1.11.UMUR', 'a=lini produksi beku'): 120, ('L1.11.HARGA_AWAL', 'a=lini produksi beku'): 2400000000, ('L1.11.AKUM_AWAL', 'a=lini produksi beku'): 900000000,
 ('L1.11.TGL', 'a=lini produksi beku'): '2022-04',
 ('L1.11.UMUR', 'a=freezer spiral baru'): 96, ('L1.11.NILAI_SISA', 'a=freezer spiral baru'): 60000000,
 ('L1.11.NILAI_SISA', 'a=kendaraan berpendingin'): 90000000, ('L1.11.HARGA_AWAL', 'a=kendaraan berpendingin'): 540000000,
 ('L1.11.AKUM_AWAL', 'a=kendaraan berpendingin'): 210000000,
 ('L1.11.HARGA_AWAL', 'a=peralatan kantor'): 60000000, ('L1.11.AKUM_AWAL', 'a=peralatan kantor'): 30000000,
 ('L1.11.HASIL_JUAL', 'a=kendaraan berpendingin'): 300000000,
 ('L1.12.BAYAR_SEWA', 'l=gudang beku sewaan'): 25000000, ('L1.12.PREPAID_BAYAR', ''): 24000000,
 ('L1.12.ANGSURAN', 'f=kredit investasi'): 25000000, ('L1.12.PLAFON', 'f=rekening koran'): 800000000, ('L1.12.KAS_MIN', ''): 400000000,
 ('L1.13.PPH25', ''): 30000000, ('L1.13.KOREKSI', ''): 4000000, ('L1.15.PDPT_BUNGA', ''): 500000, ('L1.15.LAIN_LAIN', ''): 2000000,
 ('L1.13.DIVIDEN', ''): 200000000,
}
L1_CAPEX = {'2027-01': 250000000, '2027-02': 150000000}            # freezer spiral baru
KANAL_L1 = {  # per kanal: kirim per kg, komisi, listing per bulan, CKPN, DSO, porsi kena PPN
 'ritel modern': (1400, 0, 18000000, .01, 45, 1), 'horeka dan institusi': (1100, 0, 0, .015, 30, 1),
 'distributor beku': (700, .02, 0, .02, 21, 1), 'daring': (2800, .06, 0, .005, 7, 1)}

# ------------------------------------------------------------------ saldo pembuka 31 Des 2026
STOK0 = {  # m: (unit, nilai)
 'protein bahan baku': (17000, 17000 * 35800), 'bahan pengisi dan bumbu': (4500, 4500 * 15000), 'minyak goreng': (900, 900 * 19000),
 'kemasan primer': (85000, 85000 * 950), 'karton kemasan': (3000, 3000 * 7500)}
WIP0 = {'daging olahan beku': 42000000, 'ikan olahan beku': 25000000, 'siap saji beku': 21000000}
FG0 = {'daging olahan beku': (9500, 9500 * 52000), 'ikan olahan beku': (5000, 5000 * 50500), 'siap saji beku': (2300, 2300 * 66000)}
IK0 = {'trimming dan potongan': (1200, 1200 * 8100), 'produk turun kelas': (900, 900 * 25500)}
PIUTANG0 = {'ritel modern': 1650000000, 'horeka dan institusi': 520000000, 'distributor beku': 420000000, 'daring': 60000000}
O = dict(kas=650000000, prepaid=12000000, akrual=30000000, utang_bahan=820000000, utang_lain=160000000, imbalan=260000000, ppn=45000000,
         modal=1500000000, ki=1500000000, rk=200000000,
         gaji={'LANGSUNG': 34000000, 'TIDAK_LANGSUNG': 5400000, 'STAF_PABRIK': 6300000, 'JUAL': 6800000, 'UMUM': 9600000},
         bpjs={'LANGSUNG': 3000000, 'TIDAK_LANGSUNG': 1200000, 'STAF_PABRIK': 1300000, 'JUAL': 1600000, 'UMUM': 2000000},
         thr={'LANGSUNG': 68000000, 'TIDAK_LANGSUNG': 21000000, 'STAF_PABRIK': 30000000, 'JUAL': 31000000, 'UMUM': 45000000})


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
for t, v in L1_CAPEX.items(): add('L1.11.CAPEX', 'a=freezer spiral baru', t, v)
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
        add(E + 'DISKON_PCT', ix(p=p, c=c), '*', DISKON[c])
        if c in KLAIM: add(E + 'KLAIM_PCT', ix(p=p, c=c), '*', KLAIM[c])
        if c in RETUR: add(E + 'RETUR_PCT', ix(p=p, c=c), '*', RETUR[c])
for b in B:
    addt(K3 + 'HARGA_IKUTAN_L3', ix(b=b), H_IKUTAN[b]); add(K3 + 'BIAYA_OLAH_IKUTAN', ix(b=b), '*', OLAH_IKUTAN[b])
    add(E + 'DIO_IKUTAN', ix(b=b), '*', DIO_IKUTAN[b])
for s in S:
    add(E + 'LINI', ix(s=s), '*', LINI[s]); add(E + 'SHIFT', ix(s=s), '*', SHIFT[s]); add(E + 'JAM_SHIFT', ix(s=s), '*', JAMSHIFT[s])
    add(E + 'BASIS_UPAH', ix(s=s), '*', BASIS[s]); add(K3 + 'HENTI_TAHAP', ix(s=s), '*', HENTI[s])
for s, v in ORANG_PER_LINI.items(): add(E + 'ORANG_PER_LINI', ix(s=s), '*', v)
add(E + 'HC_HARIAN', '', '*', HC_HARIAN)
for s, v in SHIFT_CAD.items(): add(E + 'SHIFT_CADANGAN', ix(s=s), '*', v)
for s, v in BIAYA_SHIFT.items(): add(E + 'BIAYA_SHIFT_DASAR', ix(s=s), '*', v)
for p in P:
    for s, v in zip(S, JM[p]):
        if s == 'penggilingan': add(K3 + 'JAM_GILING', ix(p=p), '*', v)
        elif s == 'pembekuan': add(K3 + 'JAM_BEKU', ix(p=p), '*', v)
        else: add(E + 'JAM_MESIN_UNIT', ix(p=p, s=s), '*', v)
    for s, v in zip(S, JO[p]): add(K3 + 'JAM_ORANG_TAHAP', ix(p=p, s=s), '*', v)
add(K3 + 'KAP_NORMAL_L3', '', '*', KAPN)
for s, v in TARIF_BORONG.items(): add(E + 'TARIF_BORONG', ix(s=s), '*', v)
for p in P:
    add(K3 + 'BERAT_PAK', ix(p=p), '*', BERAT_PAK[p])
    add(K3 + 'DRIP', ix(p=p), '*', DRIP[p]); add(K3 + 'REND_GILING', ix(p=p), '*', REND_GILING[p]); add(K3 + 'KOEF_TRIMMING', ix(p=p), '*', KOEF_TRIM[p])
    add(K3 + 'REND_BENTUK', ix(p=p), '*', REND_BENTUK[p]); add(K3 + 'REWORK_BENTUK', ix(p=p), '*', REWORK[p])
    add(K3 + 'LOSS_MASAK', ix(p=p), '*', LOSS_MASAK[p]); add(K3 + 'REND_BEKU', ix(p=p), '*', REND_BEKU[p])
    add(K3 + 'REJECT_KEMAS', ix(p=p), '*', REJECT[p]); add(K3 + 'KOEF_TURUN_KELAS', ix(p=p), '*', KOEF_TK[p])
    add(K3 + 'RESEP_PROTEIN', ix(p=p), '*', RESEP_PROTEIN[p]); add(K3 + 'PORSI_PENGISI', ix(p=p), '*', PENGISI[p])
    add(K3 + 'MINYAK_KG', ix(p=p), '*', MINYAK[p]); add(K3 + 'KEMASAN_PAK', ix(p=p), '*', KEMASAN_PAK[p]); add(K3 + 'KARTON_PAK', ix(p=p), '*', KARTON_PAK[p])
    add(K3 + 'GAS_KG', ix(p=p), '*', GAS_KG[p]); add(K3 + 'LISTRIK_BEKU', ix(p=p), '*', LISTRIK_BEKU[p])
    add(E + 'ENERGI_UNIT', ix(p=p, s='pengemasan', j='listrik pembekuan'), '*', LISTRIK_KEMAS[p])
    if p in UAP_KG: add(E + 'ENERGI_UNIT', ix(p=p, s='pemasakan', j='uap'), '*', UAP_KG[p])
    add(E + 'HARI_WIP', ix(p=p), '*', HARI_WIP[p]); add(K3 + 'HARI_STOK_JADI', ix(p=p), '*', HARI_STOK[p])
    add(K3 + 'KEDALUWARSA', ix(p=p), '*', KEDALUWARSA[p]); add(K3 + 'UMUR_SIMPAN', ix(p=p), '*', UMUR[p]); add(E + 'LUAS_PRODUK', ix(p=p), '*', LUAS[p])
for m, v in TAKARAN.items(): add(K3 + 'SELISIH_TAKARAN', ix(m=m), '*', v)
add(K3 + 'GLAZING', '', '*', GLAZING); addt(K3 + 'HARGA_PROTEIN', '', HARGA_PROTEIN)
for m, v in HARGA_LOKAL.items(): add(E + 'HARGA_LOKAL', ix(m=m), '*', v)
for m in M: add(E + 'DIO_BAHAN', ix(m=m), '*', DIOB[m])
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
sa('L1.12.ROU', ix(l='gudang beku sewaan'), 0); sa('L1.12.LIAB_SEWA', ix(l='gudang beku sewaan'), 0)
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
reg = list(csv.DictReader(open(OUT + '/paket/registry-L3-PRD-02.csv', encoding='utf-8')))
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
