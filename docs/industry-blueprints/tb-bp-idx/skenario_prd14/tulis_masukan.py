# Menulis masukan REKAAN PRD-14 (pabrik semen terpadu rekaan dengan unit bata ringan dan mortar), tiga bulan BP Jan-Mar 2027.
# Lapis umum berangkat dari masukan PRD-01 (disalin, anggota dan besaran disesuaikan); isian engine E3 dan lapis khusus ditulis baru.
# Paket ini TIDAK punya kunci hitung tangan. Pakai: python3 -I tulis_masukan.py
import csv, os, re, math
from fractions import Fraction as F

ASAL = '/home/claude/backtest/PRD-01/masukan'
OUT = '/home/claude/backtest/PRD-14'
MAS = OUT + '/masukan'
T = ['2027-01', '2027-02', '2027-03']
K3, E = 'L3.PRD14.', 'L2.E3.'

# ------------------------------------------------------------------ anggota (nama sama dengan catatan DIMENSI registry)
SK, SC, AAC, MOR = 'semen kantong', 'semen curah', 'bata ringan AAC', 'mortar instan'
P = [SK, SC, AAC, MOR]
SEMEN = [SK, SC]
TOKO, PROYEK, BETON = 'toko bangunan dan distributor', 'proyek dan kontraktor', 'pabrik beton'
C = [TOKO, PROYEK, BETON]
S = ['penggilingan bahan baku', 'pembakaran klinker', 'penggilingan semen', 'pengantongan atau curah', 'pencetakan bata ringan', 'autoklaf', 'pencampuran mortar']
RAW, KILN, FIN, PACK, CETAK, AUTO, MIX = S
RAWM, KLB, GYP, ADT, PSR, SMB, KTG = M = ['batu kapur dan tanah liat', 'klinker beli', 'gypsum', 'aditif dan fly ash', 'pasir dan kapur', 'semen untuk bata ringan', 'kantong dan kemasan']
B = ['reject bata ringan dan sisa produk']
REJ = B[0]
J = ['batubara', 'listrik', 'bahan bakar boiler']
BASIS = {RAW: 'BULANAN', KILN: 'BULANAN', FIN: 'BULANAN', PACK: 'BORONG', CETAK: 'JAM', AUTO: 'BULANAN', MIX: 'JAM'}
GANTI = {'mesin proses utama': 'kiln dan penggilingan', 'pengering baru': 'mesin cetak bata ringan baru', 'kendaraan distribusi': 'truk curah',
         'gudang barang jadi': 'gudang semen sewaan'}          # anggota lapis umum PRD-01 yang dinamai ulang

# ------------------------------------------------------------------ penjualan (ton; bata ringan m3). Jan musim hujan, Feb pendek dan sepi, Mar ramai
VOL = {  # (p, c): [Jan, Feb, Mar]
 (SK, TOKO): [8450, 5000, 9800], (SK, PROYEK): [2100, 1200, 2700],
 (SC, PROYEK): [1600, 1000, 2000], (SC, BETON): [3800, 2600, 4400],
 (AAC, TOKO): [2600, 2000, 3200], (AAC, PROYEK): [2400, 1900, 3000],
 (MOR, TOKO): [700, 550, 850], (MOR, PROYEK): [400, 300, 520],
}
HARGA = {SK: [1060000, 1010000, 1010000], SC: [930000, 910000, 900000], AAC: [640000, 610000, 610000], MOR: [1380000, 1320000, 1320000]}  # urut kanal C
DISKON = {TOKO: .025, PROYEK: .01, BETON: .015}
KLAIM = {PROYEK: .002}
RETUR = {TOKO: .003}

# ------------------------------------------------------------------ kapasitas (tahap penentu: pembakaran klinker; pengantongan buka shift cadangan di Maret)
LINI = {RAW: 1, KILN: 1, FIN: 1, PACK: 1, CETAK: 1, AUTO: 1, MIX: 1}
SHIFT = {RAW: 3, KILN: 3, FIN: 3, PACK: 2, CETAK: 2, AUTO: 3, MIX: 2}
JAMSHIFT = {s: 8 for s in S}
HENTI = {RAW: .1, KILN: .08, FIN: .1, PACK: .05, CETAK: .06, AUTO: .05, MIX: .05}
SHIFT_CAD = {PACK: 1, CETAK: 1}
BIAYA_SHIFT = {PACK: 45000000, CETAK: 40000000}
JM = {  # jam mesin per unit masuk tahap; 0 = tahap tidak dilalui
 SK:  {RAW: .016, KILN: .026, FIN: .021, PACK: .032},
 SC:  {RAW: .016, KILN: .026, FIN: .019, PACK: .004},
 AAC: {CETAK: .052, AUTO: .042},
 MOR: {MIX: .16},
}
JAM_KILN_MAR = {SK: .0268, SC: .0268}               # Maret: umpan basah musim hujan, laju kiln turun
JO = {  # jam orang per unit masuk tahap
 SK:  {RAW: .03, KILN: .045, FIN: .03, PACK: .12},
 SC:  {RAW: .03, KILN: .045, FIN: .03, PACK: .03},
 AAC: {CETAK: .3, AUTO: .1},
 MOR: {MIX: .55},
}
KAPN = .85
ORANG_PER_LINI = {RAW: 3, KILN: 4, FIN: 3, PACK: 6, CETAK: 7, AUTO: 2, MIX: 4}
HC_HARIAN = 25
TARIF_BORONG = {PACK: 2650}   # Rp per ton keluar pengantongan atau curah = tarif semen kantong (~ JO 0,12 x TARIF_JAM / REND_PACK); dulu 1.950 satu tarif rata-rata kantong dan curah
TARIF_BORONG_PRODUK = {(SC, PACK): 660}   # curah: muat curah ~ JO 0,03 x TARIF_JAM / REND_PACK (BP-SKEMA §15; kosong = tarif tahap)
TARIF_JAM = 22000

# ------------------------------------------------------------------ rendemen, komposisi, dan produk ikutan
LOSS_RAW = {SK: .02, SC: .02}
REND_KLINKER_FISIK = {SK: .62, SC: .62}                     # produk yang tidak lewat kiln ditandai TIDAK_LEWAT (REND_KILN rumus L3 = 0 untuknya)
PORSI_GYPSUM = {SK: .04, SC: .045}
PORSI_ADITIF = {SK: .18, SC: .05}
PORSI_KLINKER_BELI = {SK: [.08, .08, .15], SC: [.08, .08, .15]}   # Maret: kiln penuh, klinker beli dinaikkan
RESEP_RAW = {SK: 1, SC: 1}
PANAS_SPESIFIK = {SK: 760000, SC: 760000}            # kkal per ton klinker
NILAI_KALOR = [5200000, 5200000, 4900000]            # kkal per ton batubara; Maret batubara kalori lebih rendah
LISTRIK_RAW = {SK: 24, SC: 24}
LOSS_FINISH = {SK: .99, SC: .99}                     # masuk REND_PCT: diisi rendemen, bukan susut (lihat CATATAN)
LISTRIK_FINISH = {SK: 36, SC: 40}
ISI_SAK = {SK: .05, SC: 30, AAC: 2, MOR: .04}        # curah: satu segel muatan per 30 t; bata ringan: satu bungkus palet per 2 m3
PECAH_PCT = {SK: .012, SC: 0, AAC: .02, MOR: .01}
REND_PACK = {SK: .995, SC: .998}
REJECT_AAC = {AAC: .02}
KOEF_REJECT = {AAC: .03}
SEMEN_M3 = {AAC: .075, MOR: .24}
PASIR_M3 = {AAC: .52, MOR: .77}
BOILER_M3 = {AAC: 6}
SIKLUS_UNIT = {AAC: .0035}
JAM_SIKLUS = 12
LOSS_MORTAR = {MOR: .985}                            # masuk REND_PCT: diisi rendemen
ISI_SAK_MORTAR = {MOR: .04}
REND_AUTO = {AAC: .99}                                # tanpa baris lapis 3: diisi di sel engine
H_IKUTAN = {REJ: [55000, 55000, 60000]}
OLAH_IKUTAN = {REJ: .25}
DIO_IKUTAN = {REJ: 10}

# ------------------------------------------------------------------ bahan dan energi
BIAYA_QUARRY = 38000
HARGA_BAHAN = {KLB: [880000, 880000, 910000], GYP: 950000, ADT: 240000, PSR: 175000, SMB: 1020000, KTG: 4200}
REFAKSI = {RAWM: .05, GYP: .02, PSR: .03}
DIOB = {RAWM: 20, KLB: 15, GYP: 30, ADT: 20, PSR: 15, SMB: 7, KTG: 30}
LISTRIK_LAIN = {SK: {KILN: 22, PACK: 1.5}, SC: {KILN: 22, PACK: 1}, AAC: {CETAK: 9, AUTO: 3}, MOR: {MIX: 6}}   # tanpa baris lapis 3
HENERGI = {'batubara': [1250000, 1250000, 1320000], 'listrik': 1450, 'bahan bakar boiler': 9500}
HENTI_L3 = {RAW: 'HENTI_RAW', KILN: 'HENTI_KILN', FIN: 'HENTI_FINISH'}

# ------------------------------------------------------------------ stok
HARI_WIP = {SK: 4, SC: 4, AAC: 1, MOR: .5}
HARI_STOK = {SK: 6, SC: 3, AAC: 10, MOR: 8}
SUSUT_OPNAME = {SK: .002, SC: .001, AAC: .004, MOR: .002}
LUAS = {SK: 4000, SC: 2500, AAC: 3000, MOR: 800}

# ------------------------------------------------------------------ overhead pabrik
POOL_DASAR = {'LISTRIK': 140000000, 'AIR': 30000000, 'PEML_MESIN': 220000000, 'PEML_BANG': 35000000, 'RT_PABRIK': 30000000, 'MUTU': 55000000, 'ASURANSI_PABRIK': 75000000}
POOL_TARIF = {'LISTRIK': 150000, 'AIR': 12000, 'PEML_MESIN': 140000}     # per jam mesin
POOL_VAR = {'SDM tidak langsung': .2, 'listrik pabrik': .6, 'air dan utilitas': .5, 'pemeliharaan mesin': .4, 'mutu dan sanitasi': .3}

# ------------------------------------------------------------------ lapis umum: penyesuaian terhadap PRD-01
KD, BRU, TRK, KTR = 'kiln dan penggilingan', 'mesin cetak bata ringan baru', 'truk curah', 'peralatan kantor'
L1_UBAH = {
 ('L1.9.TARIF_JAM_HARIAN', ''): TARIF_JAM,
 ('L1.9.HC_DASAR', 'k=LANGSUNG'): 50, ('L1.9.GAJI_POKOK', 'k=LANGSUNG'): 4300000,
 ('L1.9.HC_DASAR', 'k=TIDAK_LANGSUNG'): 15, ('L1.9.GAJI_POKOK', 'k=TIDAK_LANGSUNG'): 4000000,
 ('L1.9.HC_DASAR', 'k=STAF_PABRIK'): 12, ('L1.9.GAJI_POKOK', 'k=STAF_PABRIK'): 9000000,
 ('L1.9.HC_DASAR', 'k=JUAL'): 10, ('L1.9.HC_DASAR', 'k=UMUM'): 12,
 ('L1.9.IMBALAN_KERJA', ''): 18000000, ('L1.9.BAYAR_PESANGON', ''): 25000000,
 ('L1.8.PROMOSI_DASAR', ''): 60000000,
 ('L1.10.SEWA_KANTOR_DASAR', 'd=keuangan dan umum'): 25000000, ('L1.10.PROFESIONAL_DASAR', 'd=keuangan dan umum'): 40000000,
 ('L1.10.ATK_DASAR', 'd=keuangan dan umum'): 5000000,
 ('L1.11.UMUR', f'a={KD}'): 240, ('L1.11.HARGA_AWAL', f'a={KD}'): 95000000000, ('L1.11.AKUM_AWAL', f'a={KD}'): 30000000000,
 ('L1.11.TGL', f'a={KD}'): '2019-07',
 ('L1.11.UMUR', f'a={BRU}'): 120, ('L1.11.NILAI_SISA', f'a={BRU}'): 200000000,
 ('L1.11.NILAI_SISA', f'a={TRK}'): 300000000, ('L1.11.HARGA_AWAL', f'a={TRK}'): 3000000000,
 ('L1.11.AKUM_AWAL', f'a={TRK}'): 1200000000,
 ('L1.11.HARGA_AWAL', f'a={KTR}'): 400000000, ('L1.11.AKUM_AWAL', f'a={KTR}'): 200000000,
 ('L1.11.HASIL_JUAL', f'a={TRK}'): 1000000000,
 ('L1.12.BAYAR_SEWA', 'l=gudang semen sewaan'): 60000000, ('L1.12.PREPAID_BAYAR', ''): 120000000,
 ('L1.12.ANGSURAN', 'f=kredit investasi'): 800000000, ('L1.12.PLAFON', 'f=rekening koran'): 10000000000, ('L1.12.KAS_MIN', ''): 3000000000,
 ('L1.13.PORSI_PPN_MASUKAN', ''): .85,
 ('L1.13.PPH25', ''): 350000000, ('L1.13.KOREKSI', ''): 15000000, ('L1.15.PDPT_BUNGA', ''): 3000000, ('L1.15.LAIN_LAIN', ''): 10000000,
 ('L1.13.DIVIDEN', ''): 2500000000,
}
L1_CAPEX = {'2027-01': 2500000000, '2027-02': 1500000000}            # mesin cetak bata ringan baru
KANAL_L1 = {  # per kanal: kirim per unit, komisi, CKPN, DSO, porsi kena PPN
 TOKO: (40000, .01, .01, 21, 1), PROYEK: (60000, 0, .02, 60, 1), BETON: (25000, 0, .005, 30, 1)}

# ------------------------------------------------------------------ saldo pembuka 31 Des 2026
STOK0 = {  # m: (unit, nilai)
 RAWM: (22000, 22000 * 40000), KLB: (1200, 1200 * 870000), GYP: (900, 900 * 965000), ADT: (2400, 2400 * 240000),
 PSR: (2500, 2500 * 180000), SMB: (90, 90 * 1010000), KTG: (220000, 220000 * 4150)}
WIP0 = {SK: 1300000000, SC: 650000000, AAC: 45000000, MOR: 12000000}
FG0 = {SK: (2300, 2300 * 690000), SC: (500, 500 * 640000), AAC: (1700, 1700 * 400000), MOR: (300, 300 * 720000)}
IK0 = {REJ: (60, 60 * 41000)}
PIUTANG0 = {TOKO: 9500000000, PROYEK: 9000000000, BETON: 4400000000}
O = dict(kas=8000000000, prepaid=60000000, akrual=600000000, utang_bahan=6500000000, utang_lain=1200000000, imbalan=1800000000, ppn=900000000,
         modal=40000000000, ki=30000000000, rk=2000000000,
         gaji={'LANGSUNG': 38000000, 'TIDAK_LANGSUNG': 10500000, 'STAF_PABRIK': 18000000, 'JUAL': 10000000, 'UMUM': 19000000},
         bpjs={'LANGSUNG': 9000000, 'TIDAK_LANGSUNG': 2500000, 'STAF_PABRIK': 4300000, 'JUAL': 2400000, 'UMUM': 4500000},
         thr={'LANGSUNG': 160000000, 'TIDAK_LANGSUNG': 45000000, 'STAF_PABRIK': 75000000, 'JUAL': 45000000, 'UMUM': 85000000})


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
for t, v in L1_CAPEX.items(): add('L1.11.CAPEX', f'a={BRU}', t, v)
for c, (kirim, kom, ck, dso, ppn) in KANAL_L1.items():
    add('L1.8.KIRIM_UNIT', ix(c=c), '*', kirim)
    if kom: add('L1.8.KOMISI_PCT', ix(c=c), '*', kom)
    add('L1.14.CKPN_PCT', ix(c=c), '*', ck); add('L1.14.DSO', ix(c=c), '*', dso); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', ppn)

# engine E3 dan lapis khusus: isi pada lapis paling khusus
for (p, c), vs in VOL.items():
    for t, v in zip(T, vs): add(E + 'VOL_JUAL', ix(p=p, c=c), t, v)
for p, hs in HARGA.items():
    for c, h in zip(C, hs): add(E + 'HARGA', ix(p=p, c=c), '*', h)
for p in P:
    for c in C:
        add(E + 'DISKON_PCT', ix(p=p, c=c), '*', DISKON[c])
        if c in KLAIM: add(E + 'KLAIM_PCT', ix(p=p, c=c), '*', KLAIM[c])
        if c in RETUR: add(E + 'RETUR_PCT', ix(p=p, c=c), '*', RETUR[c])
for b in B:
    addt(K3 + 'HARGA_IKUTAN_L3', ix(b=b), H_IKUTAN[b]); add(K3 + 'BIAYA_OLAH_IKUTAN', ix(b=b), '*', OLAH_IKUTAN[b])
    add(E + 'DIO_IKUTAN', ix(b=b), '*', DIO_IKUTAN[b])
for s in S:
    add(E + 'LINI', ix(s=s), '*', LINI[s]); add(E + 'SHIFT', ix(s=s), '*', SHIFT[s]); add(E + 'JAM_SHIFT', ix(s=s), '*', JAMSHIFT[s])
    add(E + 'BASIS_UPAH', ix(s=s), '*', BASIS[s])
    if s in HENTI_L3: add(K3 + HENTI_L3[s], '', '*', HENTI[s])
    else: add(E + 'HENTI_PCT', ix(s=s), '*', HENTI[s])
    # kapasitas input per jam per lini: kebalikan jam mesin per unit tercepat di tahap itu (pembanding CEK_KAP_UNIT)
    add(E + 'KAP_JAM', ix(s=s), '*', F(math.ceil(10 / min(JM[p][s] if s != AUTO else SIKLUS_UNIT[p] * JAM_SIKLUS for p in P if s in JM[p])), 10))
for s, v in ORANG_PER_LINI.items(): add(E + 'ORANG_PER_LINI', ix(s=s), '*', v)
add(E + 'HC_HARIAN', '', '*', HC_HARIAN)
for s, v in SHIFT_CAD.items(): add(E + 'SHIFT_CADANGAN', ix(s=s), '*', v)
for s, v in BIAYA_SHIFT.items(): add(E + 'BIAYA_SHIFT_DASAR', ix(s=s), '*', v)
for s, v in TARIF_BORONG.items(): add(E + 'TARIF_BORONG', ix(s=s), '*', v)
for (p, s), v in TARIF_BORONG_PRODUK.items(): add(E + 'TARIF_BORONG_PRODUK', ix(p=p, s=s), '*', v)
L3JAM = {RAW: 'JAM_RAW', KILN: 'JAM_KILN', FIN: 'JAM_FINISH', CETAK: 'JAM_CETAK'}     # autoklaf lewat SIKLUS_UNIT × JAM_SIKLUS
for p in P:
    for s, v in JM[p].items():
        if s == AUTO: continue
        if s == KILN: addt(K3 + 'JAM_KILN', ix(p=p), [v, v, JAM_KILN_MAR[p]])
        elif s in L3JAM: add(K3 + L3JAM[s], ix(p=p), '*', v)
        else: add(E + 'JAM_MESIN_UNIT', ix(p=p, s=s), '*', v)
    for s, v in JO[p].items(): add(K3 + 'JAM_ORANG_TAHAP', ix(p=p, s=s), '*', v)
    for s, v in LISTRIK_LAIN[p].items(): add(E + 'ENERGI_UNIT', ix(p=p, s=s, j='listrik'), '*', v)
    if p in REND_AUTO: add(E + 'REND_PCT', ix(p=p, s=AUTO), '*', REND_AUTO[p])
    for s in S:   # rute: tahap yang tidak dilalui produk (tanpa jam mesin di JM) ditandai
        if s not in JM[p]: add(E + 'TIDAK_LEWAT', ix(p=p, s=s), '*', 'YA')
    for nama, d in (('LOSS_RAW', LOSS_RAW), ('REND_KLINKER_FISIK', REND_KLINKER_FISIK), ('PORSI_GYPSUM', PORSI_GYPSUM), ('PORSI_ADITIF', PORSI_ADITIF),
                    ('RESEP_RAW', RESEP_RAW), ('PANAS_SPESIFIK', PANAS_SPESIFIK), ('LISTRIK_RAW', LISTRIK_RAW), ('LOSS_FINISH', LOSS_FINISH),
                    ('LISTRIK_FINISH', LISTRIK_FINISH), ('ISI_SAK', ISI_SAK), ('PECAH_PCT', PECAH_PCT), ('REND_PACK', REND_PACK),
                    ('REJECT_AAC', REJECT_AAC), ('KOEF_REJECT', KOEF_REJECT), ('SEMEN_M3', SEMEN_M3), ('PASIR_M3', PASIR_M3),
                    ('BOILER_M3', BOILER_M3), ('SIKLUS_UNIT', SIKLUS_UNIT), ('LOSS_MORTAR', LOSS_MORTAR), ('ISI_SAK_MORTAR', ISI_SAK_MORTAR),
                    ('PORSI_KLINKER_BELI', PORSI_KLINKER_BELI)):
        if p in d: addt(K3 + nama, ix(p=p), d[p])
    add(E + 'HARI_WIP', ix(p=p), '*', HARI_WIP[p]); add(K3 + 'HARI_STOK_JADI', ix(p=p), '*', HARI_STOK[p])
    add(K3 + 'SUSUT_OPNAME', ix(p=p), '*', SUSUT_OPNAME[p]); add(E + 'LUAS_PRODUK', ix(p=p), '*', LUAS[p])
add(K3 + 'JAM_SIKLUS', '', '*', JAM_SIKLUS)
addt(K3 + 'NILAI_KALOR', '', NILAI_KALOR)
add(K3 + 'KAP_NORMAL_L3', '', '*', KAPN)
add(K3 + 'BIAYA_QUARRY', '', '*', BIAYA_QUARRY)
for m, nama in ((KLB, 'HARGA_KLINKER_BELI'), (GYP, 'HARGA_GYPSUM'), (ADT, 'HARGA_ADITIF'), (PSR, 'HARGA_PASIR'), (SMB, 'HARGA_SEMEN_BATA'), (KTG, 'HARGA_KANTONG')):
    addt(K3 + nama, '', HARGA_BAHAN[m])
for m in M:
    if m in REFAKSI: add(K3 + 'REFAKSI_BAHAN', ix(m=m), '*', REFAKSI[m])
    add(K3 + 'HARI_STOK_BAHAN', ix(m=m), '*', DIOB[m])
addt(K3 + 'HARGA_BATUBARA', '', HENERGI['batubara']); add(K3 + 'HARGA_LISTRIK', '', '*', HENERGI['listrik'])
add(K3 + 'HARGA_BBM_BOILER', '', '*', HENERGI['bahan bakar boiler'])
add(E + 'PORSI_BERSAMA', '', '*', 1)
for g, v in POOL_DASAR.items(): add(E + f'POOL_{g}_DASAR', '', '*', v)
for g, v in POOL_TARIF.items(): add(E + f'POOL_{g}_TARIF', '', '*', v)
for g, v in POOL_VAR.items(): add(E + 'POOL_VAR_PCT', ix(g=g), '*', v)
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ------------------------------------------------------------------ saldo_awal dan tb_awal
SA = []
def sa(i, x, v): SA.append([i, x, num(v)])
ckpn = {c: F(PIUTANG0[c]) * F(str(KANAL_L1[c][2])) for c in C}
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
sa('L1.12.ROU', ix(l='gudang semen sewaan'), 0); sa('L1.12.LIAB_SEWA', ix(l='gudang semen sewaan'), 0)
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
reg = list(csv.DictReader(open(OUT + '/paket/registry-L3-PRD-14.csv', encoding='utf-8')))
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
asumsi3 = [r['id'] for r in reg if r['tipe'] == 'ASUMSI']
kosong = [i for i in asumsi3 if i not in {q[0] for q in IS}]
assert not kosong, kosong
print('isian', len(IS), '| saldo_awal', len(SA), '| tb_awal', len(TB0), 'jumlah', sum(F(v) for _, v in TB0), '| saldo laba pembuka', num(laba),
      '| ASUMSI lapis 3 terisi', len(asumsi3))
