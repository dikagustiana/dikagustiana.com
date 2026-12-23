# Menulis masukan REKAAN PRD-16 (pabrik baja batang, lembaran slitting, dan baja struktur fabrikasi rekaan), tiga bulan BP Jan-Mar 2027.
# Lapis umum berangkat dari masukan PRD-01 (disalin, anggota dan besaran disesuaikan); isian engine E3 dan lapis khusus ditulis baru.
# Paket ini TIDAK punya kunci hitung tangan. Pakai: python3 -I tulis_masukan.py
import csv, os, re
from fractions import Fraction as F

ASAL = '/home/claude/backtest/PRD-01/masukan'
OUT = '/home/claude/backtest/PRD-16'
MAS = OUT + '/masukan'
T = ['2027-01', '2027-02', '2027-03']
K3, E = 'L3.PRD16.', 'L2.E3.'

# ------------------------------------------------------------------ anggota (urutan sama dengan catatan baris DIMENSI registry)
BT, LB, FB = 'baja batang dan profil', 'lembaran slitting', 'baja struktur fabrikasi'
P = [BT, LB, FB]
DIST, PROY = 'distributor dan toko besi', 'proyek dan kontraktor'
C = [DIST, PROY]
S = ['pemanasan ulang billet', 'rolling mill', 'slitting dan shearing', 'fabrikasi struktur']   # urutan alir
FUR, MIL, SLT, FAB = S
BILLET, COIL, PLAT, KAWAT, KEMAS = M = ['billet', 'hot rolled coil', 'plat dan profil baja', 'kawat las dan cat', 'kemasan dan pengikat']
SCRAP = 'scrap mill dan afal'
B = [SCRAP]
GAS, LIS = J = ['gas furnace', 'listrik']
BASIS = {FUR: 'BULANAN', MIL: 'BULANAN', SLT: 'JAM', FAB: 'BORONG'}   # fabrikasi borongan: penanda rute membuat batang dan lembaran tidak ikut dibayar
GANTI = {'mesin proses utama': 'lini furnace dan rolling mill', 'pengering baru': 'mesin las otomatis baru', 'kendaraan distribusi': 'truk angkut',
         'gudang barang jadi': 'gudang coil sewaan'}          # anggota lapis umum PRD-01 yang dinamai ulang

# ------------------------------------------------------------------ penjualan (ton; Februari pendek dan sepi, Maret ramai)
VOL = {  # (p, c): [Jan, Feb, Mar]
 (BT, DIST): [190, 140, 230], (BT, PROY): [60, 45, 75],
 (LB, DIST): [150, 110, 175], (LB, PROY): [30, 22, 40],
 (FB, PROY): [48, 40, 62],
}
HARGA_ACUAN = {BT: [12900000, 12800000, 13300000], LB: [12000000, 12000000, 12300000], FB: [23000000, 23000000, 23000000]}
PREMI = {(BT, DIST): 150000, (BT, PROY): 350000, (LB, DIST): 100000, (LB, PROY): 250000, (FB, PROY): 500000}
PORSI_PENDEK = {BT: .04, LB: .02}
DISKON_PENDEK = {BT: .15, LB: .2}
PORSI_GRADE_A = {BT: .95, LB: .97, FB: .99}
DISKON_GRADE_B = {BT: .12, LB: .1, FB: .2}
DISKON = {DIST: .02, PROY: .01}
KLAIM = {PROY: .005}
RETUR = {DIST: .003}
NILAI_KONTRAK = 30000000000
PCT_SELESAI = [.065, .07, .11]

# ------------------------------------------------------------------ kapasitas (tahap penentu: rolling mill)
LINI = {FUR: 1, MIL: 1, SLT: 1, FAB: 3}
SHIFT = {s: 2 for s in S}
JAMSHIFT = {s: 8 for s in S}
HENTI = {FUR: .05, MIL: .12, SLT: .06, FAB: .1}
SHIFT_CAD = {MIL: 1}
BIAYA_SHIFT = {MIL: 45000000}
JAM_FURNACE, JAM_MILL, JAM_SLIT, JAM_LAS = {BT: .9}, {BT: 1.25}, {LB: .8}, {FB: 9}
JO = {(BT, FUR): .6, (BT, MIL): 1.6, (LB, SLT): 1.0, (FB, FAB): 14}      # jam orang per ton masuk tahap
KAPN = .85
ORANG_PER_LINI = {FUR: 3, MIL: 5, SLT: 3, FAB: 2}
HC_HARIAN = 12
TARIF_BORONG = {FAB: 650000}            # Rp per ton keluar fabrikasi
TARIF_JAM = 22000

# ------------------------------------------------------------------ rendemen dan scrap
SCALE_LOSS = {BT: .02}
# rute produk: tahap yang tidak dilalui ditandai TIDAK_LEWAT = YA (BP-SKEMA §14); rendemennya tidak diisi
LEWAT_TAHAP = {BT: [FUR, MIL], LB: [SLT], FB: [FAB]}
REND_MILL, KOEF_SCRAP_MILL = {BT: .93}, {BT: .045}
REND_SLIT, KOEF_SCRAP_SLIT = {LB: .96}, {LB: .035}
REND_FAB, KOEF_SCRAP_FAB = {FB: .92}, {FB: .06}
ULANG_FAB = {FB: .03}
H_SCRAP = [5400000, 5300000, 5600000]
OLAH_SCRAP = .08
DIO_SCRAP = 7

# ------------------------------------------------------------------ bahan dan energi
RESEP_BILLET, RESEP_COIL, RESEP_PLAT = {BT: 1}, {LB: 1}, {FB: 1}
KAWAT_TON = {FB: .025}
KEMASAN_TON = {BT: .004, LB: .006, FB: .002}
HARGA = {BILLET: [9000000, 8900000, 9300000], COIL: 9600000, PLAT: 10900000, KAWAT: 34000000, KEMAS: 14000000}
L3HARGA = {BILLET: 'HARGA_BILLET', COIL: 'HARGA_COIL', PLAT: 'HARGA_PLAT', KAWAT: 'HARGA_KAWAT', KEMAS: 'HARGA_KEMASAN'}
POTONGAN_LOT = {BILLET: .01, COIL: .005}
DIOB = {BILLET: [25, 25, 30], COIL: 30, PLAT: 20, KAWAT: 30, KEMAS: 30}
GAS_TON = {BT: 1.2}                     # MMBTU per ton billet masuk
TUNDA_PCT = {BT: [.05, .08, .04]}       # Februari: mill sering berhenti, billet tertahan di furnace
LISTRIK_MILL, LISTRIK_SLIT, LISTRIK_FAB = {BT: 110}, {LB: 25}, {FB: 180}   # kWh per ton masuk
H_GAS, H_LISTRIK = 150000, 1450

# ------------------------------------------------------------------ stok
HARI_WIP = {BT: 1, LB: 1, FB: 6}
HARI_STOK = {BT: 12, LB: 10, FB: 3}
SUSUT_OPNAME = {BT: .002, LB: .001}
LUAS = {BT: 1500, LB: 800, FB: 1200}

# ------------------------------------------------------------------ overhead pabrik
POOL_DASAR = {'LISTRIK': 40000000, 'AIR': 5000000, 'PEML_MESIN': 60000000, 'PEML_BANG': 8000000, 'RT_PABRIK': 6000000, 'MUTU': 10000000, 'ASURANSI_PABRIK': 12000000}
POOL_TARIF = {'LISTRIK': 30000, 'AIR': 2000, 'PEML_MESIN': 40000}     # per jam mesin
POOL_VAR = {'SDM tidak langsung': .2, 'listrik pabrik': .6, 'air dan utilitas': .5, 'pemeliharaan mesin': .4, 'mutu dan sanitasi': .3}

# ------------------------------------------------------------------ lapis umum: penyesuaian terhadap PRD-01
AS1, AS2, AS3, AS4, SEWA = 'lini furnace dan rolling mill', 'mesin las otomatis baru', 'truk angkut', 'peralatan kantor', 'gudang coil sewaan'
L1_UBAH = {  # (id, indeks PRD-01 sesudah ganti nama): nilai baru untuk semua periode yang ada
 ('L1.9.TARIF_JAM_HARIAN', ''): TARIF_JAM,
 ('L1.9.HC_DASAR', 'k=LANGSUNG'): 24, ('L1.9.GAJI_POKOK', 'k=LANGSUNG'): 4500000,
 ('L1.9.HC_DASAR', 'k=TIDAK_LANGSUNG'): 8, ('L1.9.GAJI_POKOK', 'k=TIDAK_LANGSUNG'): 4000000,
 ('L1.9.HC_DASAR', 'k=STAF_PABRIK'): 5, ('L1.9.HC_DASAR', 'k=JUAL'): 5, ('L1.9.HC_DASAR', 'k=UMUM'): 6,
 ('L1.9.IMBALAN_KERJA', ''): 6000000, ('L1.9.BAYAR_PESANGON', ''): 8000000,
 ('L1.8.PROMOSI_DASAR', ''): 10000000,
 ('L1.10.SEWA_KANTOR_DASAR', 'd=keuangan dan umum'): 9000000, ('L1.10.PROFESIONAL_DASAR', 'd=keuangan dan umum'): 15000000,
 ('L1.10.ATK_DASAR', 'd=keuangan dan umum'): 1500000,
 ('L1.11.UMUR', 'a=' + AS1): 180, ('L1.11.HARGA_AWAL', 'a=' + AS1): 12000000000, ('L1.11.AKUM_AWAL', 'a=' + AS1): 4000000000,
 ('L1.11.TGL', 'a=' + AS1): '2020-01',
 ('L1.11.UMUR', 'a=' + AS2): 96, ('L1.11.NILAI_SISA', 'a=' + AS2): 50000000,
 ('L1.11.NILAI_SISA', 'a=' + AS3): 100000000, ('L1.11.HARGA_AWAL', 'a=' + AS3): 900000000, ('L1.11.AKUM_AWAL', 'a=' + AS3): 350000000,
 ('L1.11.HARGA_AWAL', 'a=' + AS4): 100000000, ('L1.11.AKUM_AWAL', 'a=' + AS4): 50000000,
 ('L1.11.HASIL_JUAL', 'a=' + AS3): 450000000,
 ('L1.12.BAYAR_SEWA', 'l=' + SEWA): 35000000, ('L1.12.PREPAID_BAYAR', ''): 36000000,
 ('L1.12.ANGSURAN', 'f=kredit investasi'): 100000000, ('L1.12.PLAFON', 'f=rekening koran'): 4000000000, ('L1.12.KAS_MIN', ''): 1000000000,
 ('L1.14.DPO_BAHAN', ''): 30,
 ('L1.13.PORSI_PPN_MASUKAN', ''): .95,
 ('L1.13.PPH25', ''): 80000000, ('L1.13.KOREKSI', ''): 5000000, ('L1.15.PDPT_BUNGA', ''): 800000, ('L1.15.LAIN_LAIN', ''): 3000000,
 ('L1.13.DIVIDEN', ''): 500000000,
}
L1_CAPEX = {'2027-01': 400000000, '2027-02': 250000000}            # mesin las otomatis baru
KANAL_L1 = {  # per kanal: kirim per ton, komisi, listing per bulan, CKPN, DSO, porsi kena PPN
 DIST: (250000, .01, 0, .01, 30, 1), PROY: (400000, 0, 0, .02, 60, 1)}

# ------------------------------------------------------------------ saldo pembuka 31 Des 2026
STOK0 = {  # m: (ton, nilai)
 BILLET: (230, 230 * 8950000), COIL: (180, 180 * 9600000), PLAT: (40, 40 * 10900000), KAWAT: (1.2, 1.2 * 34000000), KEMAS: (2.5, 2.5 * 14000000)}
WIP0 = {BT: 95000000, LB: 60000000, FB: 150000000}
FG0 = {BT: (140, 140 * 10800000), LB: (50, 50 * 10500000), FB: (5, 5 * 17500000)}   # stok barang jadi pembuka besar: Januari produksi rendah
IK0 = {SCRAP: (18, 18 * 4900000)}
PIUTANG0 = {DIST: 4100000000, PROY: 4300000000}
LIAB_KONTRAK0 = 150000000                                          # penagihan proyek di atas progres per 31 Des 2026
O = dict(kas=2000000000, prepaid=24000000, akrual=80000000, utang_bahan=4200000000, utang_lain=350000000, imbalan=500000000, ppn=150000000,
         modal=8000000000, ki=6000000000, rk=1000000000,
         gaji={'LANGSUNG': 19000000, 'TIDAK_LANGSUNG': 5500000, 'STAF_PABRIK': 6600000, 'JUAL': 5000000, 'UMUM': 9900000},
         bpjs={'LANGSUNG': 3600000, 'TIDAK_LANGSUNG': 1100000, 'STAF_PABRIK': 1400000, 'JUAL': 1300000, 'UMUM': 2000000},
         thr={'LANGSUNG': 80000000, 'TIDAK_LANGSUNG': 24000000, 'STAF_PABRIK': 30000000, 'JUAL': 22000000, 'UMUM': 44000000})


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
    addt(K3 + 'HARGA_ACUAN', ix(p=p), HARGA_ACUAN[p])
    add(K3 + 'PORSI_GRADE_A', ix(p=p), '*', PORSI_GRADE_A[p]); add(K3 + 'DISKON_GRADE_B', ix(p=p), '*', DISKON_GRADE_B[p])
    if p in PORSI_PENDEK: add(K3 + 'PORSI_PENDEK', ix(p=p), '*', PORSI_PENDEK[p]); add(K3 + 'DISKON_PENDEK', ix(p=p), '*', DISKON_PENDEK[p])
    for c in C:
        if (p, c) in PREMI: add(K3 + 'PREMI_HARGA', ix(p=p, c=c), '*', PREMI[(p, c)])
        if (p, c) not in VOL: continue
        add(E + 'DISKON_PCT', ix(p=p, c=c), '*', DISKON[c])
        if c in KLAIM: add(E + 'KLAIM_PCT', ix(p=p, c=c), '*', KLAIM[c])
        if c in RETUR: add(E + 'RETUR_PCT', ix(p=p, c=c), '*', RETUR[c])
add(K3 + 'NILAI_KONTRAK', '', '*', NILAI_KONTRAK); addt(K3 + 'PCT_SELESAI', '', PCT_SELESAI)
addt(K3 + 'HARGA_IKUTAN_L3', ix(b=SCRAP), H_SCRAP); add(K3 + 'BIAYA_OLAH_IKUTAN', ix(b=SCRAP), '*', OLAH_SCRAP)
add(E + 'DIO_IKUTAN', ix(b=SCRAP), '*', DIO_SCRAP)
L3HENTI = {FUR: 'HENTI_FURNACE', MIL: 'HENTI_MILL', SLT: 'HENTI_SLIT', FAB: 'HENTI_FAB'}
L3JAM = {FUR: ('JAM_FURNACE', JAM_FURNACE), MIL: ('JAM_MILL', JAM_MILL), SLT: ('JAM_SLIT', JAM_SLIT), FAB: ('JAM_LAS', JAM_LAS)}
for s in S:
    add(E + 'LINI', ix(s=s), '*', LINI[s]); add(E + 'SHIFT', ix(s=s), '*', SHIFT[s]); add(E + 'JAM_SHIFT', ix(s=s), '*', JAMSHIFT[s])
    add(E + 'BASIS_UPAH', ix(s=s), '*', BASIS[s]); add(K3 + L3HENTI[s], '', '*', HENTI[s])
    nama, d = L3JAM[s]
    for p, v in d.items(): add(K3 + nama, ix(p=p), '*', v)
    # kapasitas input per jam per lini: kebalikan jam mesin per ton dari produk yang benar-benar melalui tahap itu
    add(E + 'KAP_JAM', ix(s=s), '*', F(1) / F(str(min(d.values()))))
    add(E + 'ORANG_PER_LINI', ix(s=s), '*', ORANG_PER_LINI[s])
for (p, s), v in JO.items(): add(K3 + 'JAM_ORANG_TAHAP', ix(p=p, s=s), '*', v)
add(E + 'HC_HARIAN', '', '*', HC_HARIAN)
for p in P:
    for s in S:
        if s not in LEWAT_TAHAP[p]: add(E + 'TIDAK_LEWAT', ix(p=p, s=s), '*', 'YA')
for s, v in SHIFT_CAD.items(): add(E + 'SHIFT_CADANGAN', ix(s=s), '*', v)
for s, v in BIAYA_SHIFT.items(): add(E + 'BIAYA_SHIFT_DASAR', ix(s=s), '*', v)
add(K3 + 'KAP_NORMAL_L3', '', '*', KAPN)
for s, v in TARIF_BORONG.items(): add(E + 'TARIF_BORONG', ix(s=s), '*', v)
for nama, d in (('SCALE_LOSS', SCALE_LOSS), ('REND_MILL', REND_MILL), ('KOEF_SCRAP_MILL', KOEF_SCRAP_MILL), ('REND_SLIT', REND_SLIT),
                ('KOEF_SCRAP_SLIT', KOEF_SCRAP_SLIT), ('REND_FAB', REND_FAB), ('KOEF_SCRAP_FAB', KOEF_SCRAP_FAB), ('ULANG_FAB', ULANG_FAB),
                ('RESEP_BILLET', RESEP_BILLET), ('RESEP_COIL', RESEP_COIL), ('RESEP_PLAT', RESEP_PLAT), ('KAWAT_TON', KAWAT_TON),
                ('KEMASAN_TON', KEMASAN_TON), ('GAS_TON', GAS_TON), ('TUNDA_PCT', TUNDA_PCT), ('LISTRIK_MILL', LISTRIK_MILL),
                ('LISTRIK_SLIT', LISTRIK_SLIT), ('LISTRIK_FAB', LISTRIK_FAB), ('HARI_STOK_JADI', HARI_STOK), ('SUSUT_OPNAME', SUSUT_OPNAME)):
    for p, v in d.items(): addt(K3 + nama, ix(p=p), v)
for p in P: add(E + 'HARI_WIP', ix(p=p), '*', HARI_WIP[p]); add(E + 'LUAS_PRODUK', ix(p=p), '*', LUAS[p])
for m in M:
    addt(K3 + L3HARGA[m], '', HARGA[m]); addt(K3 + 'HARI_STOK_BAHAN', ix(m=m), DIOB[m])
    if m in POTONGAN_LOT: add(K3 + 'POTONGAN_LOT', ix(m=m), '*', POTONGAN_LOT[m])
add(K3 + 'HARGA_GAS', '', '*', H_GAS); add(K3 + 'HARGA_LISTRIK', '', '*', H_LISTRIK)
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
for c in C: sa(E + 'SALDO_ASET_KONTRAK', ix(c=c), 0); sa(E + 'SALDO_LIAB_KONTRAK', ix(c=c), LIAB_KONTRAK0 if c == PROY else 0)
isi = {(r[0], r[1]): r[3] for r in IS}
ASET = [a for t, _, a, _ in ang if t == 'a']
harga = {a: F(isi.get(('L1.11.HARGA_AWAL', ix(a=a)), 0)) for a in ASET}
akum = {a: F(isi.get(('L1.11.AKUM_AWAL', ix(a=a)), 0)) for a in ASET}
for a in ASET: sa('L1.11.HARGA', ix(a=a), harga[a]); sa('L1.11.AKUM', ix(a=a), akum[a]); sa('L1.11.ADP', ix(a=a), 0)
sa('L1.12.PINJAMAN', ix(f='kredit investasi'), O['ki']); sa('L1.12.PINJAMAN', ix(f='rekening koran'), O['rk'])
sa('L1.12.ROU', ix(l=SEWA), 0); sa('L1.12.LIAB_SEWA', ix(l=SEWA), 0)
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
       ('LIAB_IMBALAN', -O['imbalan']), ('UTANG_PPN', -O['ppn']), ('K3_LIAB_KONTRAK', -LIAB_KONTRAK0),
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
         'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.MODAL': 'MODAL', 'L1.13.SALDO_LABA': 'SALDO_LABA', E + 'SALDO_LIAB_KONTRAK': 'K3_LIAB_KONTRAK'}
jml = {}
for i, x, v in SA:
    if i in mapsa: jml[mapsa[i]] = jml.get(mapsa[i], 0) + F(v)
    else: assert F(v) == 0 or i in (E + 'STOK_UNIT', E + 'STOK_JADI_UNIT', E + 'STOK_IKUTAN_UNIT'), i
for a, v in TB0: assert abs(jml[a]) == abs(v), (a, jml[a], v)
rd = lambda f: list(csv.DictReader(open(OUT + '/' + f, encoding='utf-8')))
di = {r['id']: r for r in rd('DAFTAR-INPUT.csv')}
# DAFTAR-INPUT.csv disusun sebelum penanda rute (BP-SKEMA §14); baris yang belum ada diambil dari registry paket
for f in ('registry-L1.csv', 'registry-L2-E3.csv', 'registry-L3-PRD-16.csv'):
    for r in csv.DictReader(open(OUT + '/paket/' + f, encoding='utf-8')):
        if r['id'] not in di and r['tipe'] in ('ASUMSI', 'AKTUAL', 'DIMENSI', 'KONSTANTA'): di[r['id']] = r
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
reg = list(csv.DictReader(open(OUT + '/paket/registry-L3-PRD-16.csv', encoding='utf-8')))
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
      '| ASUMSI lapis 3 terisi', len(asumsi3))
