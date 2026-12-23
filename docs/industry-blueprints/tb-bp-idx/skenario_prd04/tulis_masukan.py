# Menulis masukan REKAAN PRD-04 (pabrik minuman rekaan dengan dua engine), tiga bulan BP Jan-Mar 2027.
#   engine E3 (konversi rendemen): lini susu - susu pasteurisasi dan yoghurt, susu UHT dan kental; krim terpisah sebagai produk ikutan.
#   engine E2 (produksi diskret): lini minuman nonsusu - teh siap minum, sari buah, air minum dalam kemasan.
# Harga bahan E2 diisi di lapis khusus (HARGA_PO_E2 dst.); sejak langkah 3b mesin (MESIN.md §3.1) baris itu dibaca di lingkup E2.
# Lapis umum berangkat dari masukan PRD-01 (disalin, anggota dan besaran disesuaikan, seperti PRD-02); pola isian engine E2 dari PRD-03
# dan E3 dari PRD-01, ditulis ulang untuk produk paket ini. Aliran antar-engine: (1) biaya bersama lapis umum dibagi ke dua engine
# (PORSI_BERSAMA 55% susu, 45% minuman; jumlah 100%), (2) penjualan susu UHT ke lini minuman (teh susu) yang dicatat di kanal horeka dan
# institusi engine E3 (PORSI_INTERNAL), dieliminasi dari pendapatan, beban pokok, piutang, utang bahan, dan PPN di lapis umum, (3) kanal
# penjualan yang sama dipakai bersama kedua engine (pengiriman, komisi, piutang per kanal di lapis umum).
# Paket ini TIDAK punya kunci hitung tangan. Pakai: python3 -I tulis_masukan.py
import csv, os, re
from fractions import Fraction as F

ASAL = '/home/claude/backtest/PRD-01/masukan'
OUT = '/home/claude/backtest/PRD-04'
MAS = OUT + '/masukan'
T = ['2027-01', '2027-02', '2027-03']
K3, E3, E2 = 'L3.PRD04.', 'L2.E3.', 'L2.E2.'

# ------------------------------------------------------------------ anggota
C = ['ritel modern', 'distributor dan pasar tradisional', 'horeka dan institusi', 'daring']        # dipakai bersama kedua engine
P3 = ['susu pasteurisasi dan yoghurt', 'susu UHT dan kental']
S3 = ['penerimaan dan standardisasi', 'perlakuan panas', 'pengisian', 'pengemasan']                    # urutan hulu ke hilir
M3 = ['susu segar', 'kultur dan bahan penstabil', 'gula dan perisa susu', 'kemasan primer susu', 'karton dan palet susu']
B3 = ['krim terpisah']
J3 = ['uap', 'listrik', 'pendingin']
P2 = ['teh dan minuman siap minum', 'sari buah', 'air minum dalam kemasan']
S2 = ['pencampuran sirup', 'pengisian minuman', 'pengemasan minuman']
M2 = ['gula dan pemanis', 'konsentrat dan perisa', 'air proses dan bahan curah', 'kemasan primer minuman', 'karton minuman']
J2 = ['listrik', 'uap']
G = ['SDM tidak langsung', 'staf pabrik', 'penyusutan pabrik', 'listrik pabrik', 'air dan utilitas', 'pemeliharaan mesin', 'pemeliharaan bangunan',
     'rumah tangga pabrik', 'mutu dan sanitasi', 'asuransi pabrik']                                     # urutan SUSUN_g kedua engine
BASIS3 = {'penerimaan dan standardisasi': 'BULANAN', 'perlakuan panas': 'BULANAN', 'pengisian': 'JAM', 'pengemasan': 'BORONG'}
BASIS2 = {'pencampuran sirup': 'BULANAN', 'pengisian minuman': 'JAM', 'pengemasan minuman': 'BORONG'}
GANTI = {'mesin proses utama': 'lini proses dan pengisian', 'pengering baru': 'mesin pengisi aseptik baru', 'kendaraan distribusi': 'kendaraan berpendingin',
         'gudang barang jadi': 'gudang dingin sewaan'}           # anggota lapis umum PRD-01 yang dinamai ulang
SP, UHT = P3
TEH, SARI, AMDK = P2
RM, DPT, HRK, DRG = C

# ================================================================== ENGINE E3: lini susu (satuan produk liter)
# Februari sepi (bulan pendek, sesudah libur akhir tahun); Maret ramai menjelang bulan puasa.
VOL3 = {(SP, RM): [16000, 13500, 19000], (SP, DPT): [9000, 7500, 10500], (SP, HRK): [6000, 5200, 7000], (SP, DRG): [2500, 2200, 3000],
        (UHT, RM): [22000, 18500, 26000], (UHT, DPT): [20000, 16500, 23500], (UHT, HRK): [12000, 10500, 14500], (UHT, DRG): [3000, 2600, 3600]}
HARGA3 = {SP: {RM: 24000, DPT: 22000, HRK: 21500, DRG: 25000}, UHT: {RM: 19500, DPT: 18000, HRK: 17500, DRG: 20500}}
for k, v in VOL3.items(): VOL3[k] = [v[0], round(v[0] * .7, -2), round(v[0] * 1.12, -2)]   # Februari turun 30%, Maret naik 12% dari Januari
KLAIM3 = {RM: .005}
TRADE3 = {RM: .08, DPT: .1, HRK: .03, DRG: .05}                  # L3 TRADE_E3 (sama untuk semua produk di kanal)
RETUR3 = {(SP, RM): .02, (SP, DPT): .015, (UHT, RM): .005}         # L3 RETUR_E3
KEDALUWARSA3 = {SP: .012, UHT: .003}
UMUR3 = {SP: 14, UHT: 270}
PORSI_INTERNAL3 = {HRK: .25}       # seperempat penjualan kanal horeka dan institusi lini susu adalah susu UHT untuk lini minuman (teh susu)
# komposisi susu segar dan harga per kg padatan
LEMAK, SNF, BJ = .038, .082, 1.03
HARGA_PADATAN, POTONGAN_MUTU, SUSUT_TERIMA3 = [58000, 58000, 60000], 120, .004
# rendemen tahap
KRIM = {SP: .04, UHT: .025}; SUSUT_STD = {SP: .005, UHT: .005}
LOSS_PANAS = {SP: .01, UHT: .015}
LOSS_ISI3 = {SP: .01, UHT: .008}; FLUSH3 = {SP: .006, UHT: .01}
BATCH_GAGAL3 = {SP: .012, UHT: .004}
HARGA_KRIM, BIAYA_KRIM = [26000, 26000, 27000], .08
DIO_IKUTAN = {'krim terpisah': 5}
# kapasitas: shift dasar perlakuan panas 2 x 8 jam; Maret butuh shift tambahan; Februari ada kapasitas menganggur
LINI3 = {'penerimaan dan standardisasi': 1, 'perlakuan panas': 1, 'pengisian': 1, 'pengemasan': 1}
SHIFT3 = {'penerimaan dan standardisasi': 1, 'perlakuan panas': 2, 'pengisian': 2, 'pengemasan': 2}; JAMSHIFT3 = {s: 8 for s in S3}
HENTI3 = {'penerimaan dan standardisasi': .03, 'perlakuan panas': .06, 'pengemasan': .04}; HENTI_ISI3 = .07
KAP3 = {'penerimaan dan standardisasi': 900, 'perlakuan panas': 420, 'pengemasan': 500}; KAP_ISI3 = 300
JM3 = {SP: {'penerimaan dan standardisasi': .0009, 'pengemasan': .0016}, UHT: {'penerimaan dan standardisasi': .0009, 'pengemasan': .0012}}
JAM_PANAS = {SP: .0041, UHT: .0039}; JAM_ISI3 = {SP: .0028, UHT: .0022}
JO3 = {SP: [.0015, .002, .003, .006], UHT: [.0012, .0018, .0024, .004]}
SHIFT_CAD3 = {'perlakuan panas': 1}; BIAYA_SHIFT3 = {'perlakuan panas': 24000000}
ORANG3 = {'penerimaan dan standardisasi': 2, 'perlakuan panas': 2, 'pengisian': 2, 'pengemasan': 2}
HC_HARIAN3 = 5; BORONG3 = {'pengemasan': 140}
KAP_NORMAL3 = .9
# bahan dan energi
KULTUR = {SP: .012, UHT: .002}; PERISA = {SP: .05, UHT: .03}
KEMASAN3 = {SP: 4, UHT: 1}; KARTON3 = {SP: F(1, 48), UHT: F(1, 24)}
SELISIH3 = {'susu segar': .002, 'kultur dan bahan penstabil': .01, 'gula dan perisa susu': .01, 'kemasan primer susu': .005, 'karton dan palet susu': .005}
HARGA_LOKAL3 = {'kultur dan bahan penstabil': 85000, 'gula dan perisa susu': 16000, 'kemasan primer susu': [550, 550, 580], 'karton dan palet susu': 4200}
HARGA_LOKAL3_UHT = None
UAP3 = {SP: .03, UHT: .05}; LISTRIK3 = {SP: .05, UHT: .07}; PENDINGIN3 = {SP: .06, UHT: .02}
LISTRIK_ISI3 = {SP: .02, UHT: .03}                                # engine: listrik di tahap pengisian (tanpa baris lapis khusus)
HENERGI3 = {'uap': 450, 'listrik': 1450, 'pendingin': 1300}
HARI_STOK3 = {'susu segar': 2, 'kultur dan bahan penstabil': 30, 'gula dan perisa susu': 20, 'kemasan primer susu': 25, 'karton dan palet susu': 25}
INKUBASI = {SP: 1, UHT: 1}; DIO_JADI3 = {SP: 4, UHT: 8}
LUAS3 = {SP: 300, UHT: 500}
PADATAN_PRODUK = {SP: .125, UHT: .12}; PADATAN_KRIM, PADATAN_SUSUT = .42, .1236
ISI_UNIT3 = {SP: F(1, 4), UHT: 1}
POOL3_DASAR = {'LISTRIK': 16000000, 'AIR': 7000000, 'PEML_MESIN': 9000000, 'PEML_BANG': 3000000, 'RT_PABRIK': 2500000, 'MUTU': 9000000, 'ASURANSI_PABRIK': 2500000}
POOL3_TARIF = {'LISTRIK': 30000, 'AIR': 9000, 'PEML_MESIN': 12000}
POOL3_VAR = {'SDM tidak langsung': .2, 'listrik pabrik': .6, 'air dan utilitas': .5, 'pemeliharaan mesin': .4, 'mutu dan sanitasi': .3}
PORSI_BERSAMA3 = .55

# ================================================================== ENGINE E2: lini minuman nonsusu (satuan produk liter)
VOL2 = {(TEH, RM): [40000, 34000, 52000], (TEH, DPT): [42000, 36000, 54000], (TEH, HRK): [14000, 12000, 17000], (TEH, DRG): [4000, 3500, 5000],
        (SARI, RM): [14000, 12000, 17500], (SARI, DPT): [9000, 7500, 11000], (SARI, HRK): [7000, 6000, 8500], (SARI, DRG): [2000, 1800, 2500],
        (AMDK, RM): [60000, 55000, 70000], (AMDK, DPT): [90000, 82000, 105000], (AMDK, HRK): [45000, 41000, 52000]}
HARGA2 = {TEH: {RM: 7800, DPT: 7000, HRK: 7200, DRG: 8200}, SARI: {RM: 15500, DPT: 14000, HRK: 14500, DRG: 16000}, AMDK: {RM: 3000, DPT: 2600, HRK: 2700}}
KLAIM2 = {RM: .004}
TRADE2 = {RM: .09, DPT: .11, HRK: .04, DRG: .06}
RETUR2 = {(TEH, RM): .008, (SARI, RM): .012, (SARI, DPT): .01}
KEDALUWARSA2 = {TEH: .004, SARI: .008, AMDK: .001}
# harga bahan landed
PO2 = {'gula dan pemanis': [13500, 13500, 14200], 'konsentrat dan perisa': 95000, 'air proses dan bahan curah': 35, 'kemasan primer minuman': 620, 'karton minuman': 3800}
ONGKOS2 = {'gula dan pemanis': 300, 'konsentrat dan perisa': 1500, 'air proses dan bahan curah': 0, 'kemasan primer minuman': 15, 'karton minuman': 120}
POTONG2 = {'gula dan pemanis': 400, 'kemasan primer minuman': 30}
PORSI_POTONG2 = {'gula dan pemanis': .5, 'kemasan primer minuman': .8}
SUSUT_TERIMA2 = {'gula dan pemanis': .005, 'konsentrat dan perisa': .002, 'kemasan primer minuman': .01, 'karton minuman': .005}
HARI_STOK2 = {'gula dan pemanis': 20, 'konsentrat dan perisa': 30, 'air proses dan bahan curah': 1, 'kemasan primer minuman': 25, 'karton minuman': 25}
# resep per liter produk masuk
GULA2 = {TEH: .07, SARI: .09}; KONS2 = {TEH: .004, SARI: .03, AMDK: .0001}; AIR2 = {TEH: .95, SARI: .9, AMDK: 1.05}
KEMASAN2 = {TEH: F(2), SARI: F(4), AMDK: F(2, 3)}; KARTON2 = {TEH: F(1, 48), SARI: F(1, 96), AMDK: F(1, 16)}
BRIX_LEBIH = .015; SELISIH2_LAIN = {'kemasan primer minuman': .006, 'karton minuman': .004}
SETEL_ULANG = {TEH: .01, SARI: .015, AMDK: .002}
REJECT_CAMPUR = {TEH: .005, SARI: .008}; LOSS_ISI2 = {TEH: .008, SARI: .01, AMDK: .004}; FLUSH2 = {TEH: .004, SARI: .006, AMDK: .002}
BATCH_GAGAL2 = {TEH: .003, SARI: .004, AMDK: .002}
LISTRIK2 = {TEH: .03, SARI: .035, AMDK: .02}; UAP2 = {TEH: .02, SARI: .04}
HENERGI2 = {'listrik': 1450, 'uap': 450}
# kapasitas: AMDK tidak lewat pencampuran sirup. Sejak rute produk (BP-SKEMA §14) ditandai TIDAK_LEWAT=YA, sehingga unit AMDK tidak lagi masuk
# stasiun itu (dulu masuk tanpa jam mesin dan jam orang, arus semu di cek kapasitas unit). Jam di stasiun itu tetap tidak diisi.
TIDAK_LEWAT2 = {(AMDK, 'pencampuran sirup')}
LINI2 = {'pencampuran sirup': 1, 'pengisian minuman': 2, 'pengemasan minuman': 1}
SHIFT2 = {'pencampuran sirup': 1, 'pengisian minuman': 1, 'pengemasan minuman': 2}; JAMSHIFT2 = {s: 8 for s in S2}
HENTI2 = {'pencampuran sirup': .05, 'pengemasan minuman': .04}; HENTI_ISI2 = .08
KAP2 = {'pencampuran sirup': 1500, 'pengisian minuman': 1400, 'pengemasan minuman': 1600}
JM2 = {TEH: {'pencampuran sirup': .0007, 'pengemasan minuman': .0003}, SARI: {'pencampuran sirup': .0009, 'pengemasan minuman': .0004},
       AMDK: {'pengemasan minuman': .00025}}
JAM_ISI2 = {TEH: .0011, SARI: .0013, AMDK: .0009}
JO2 = {TEH: [.0006, .0008, .0012], SARI: [.0008, .001, .0015], AMDK: [0, .0005, .0008]}
ORANG2 = {'pencampuran sirup': 2, 'pengisian minuman': 2, 'pengemasan minuman': 2}
HC_HARIAN2 = 4; BORONG2 = {'pengemasan minuman': 45}
SHIFT_CAD2 = {'pengisian minuman': 1}; BIAYA_SHIFT2 = {'pengisian minuman': 20000000}
KAP_NORMAL2 = .8
DIO_JADI2 = {TEH: 12, SARI: 15, AMDK: 7}; HARI_WIP2 = {TEH: F(1, 2), SARI: F(1, 2), AMDK: F(1, 4)}
LUAS2 = {TEH: 400, SARI: 200, AMDK: 600}
POOL2_DASAR = {'LISTRIK': 12000000, 'AIR': 9000000, 'PEML_MESIN': 7000000, 'PEML_BANG': 2500000, 'RT_PABRIK': 2000000, 'MUTU': 5000000, 'ASURANSI_PABRIK': 2000000}
POOL2_TARIF = {'LISTRIK': 25000, 'AIR': 10000, 'PEML_MESIN': 8000}
POOL2_VAR = {'SDM tidak langsung': .15, 'listrik pabrik': .6, 'air dan utilitas': .6, 'pemeliharaan mesin': .4, 'mutu dan sanitasi': .25}
PORSI_BERSAMA2 = .45

# ------------------------------------------------------------------ lapis umum: penyesuaian terhadap PRD-01
L1_UBAH = {
 ('L1.9.TARIF_JAM_HARIAN', ''): 23000,
 ('L1.9.HC_DASAR', 'k=LANGSUNG'): 34, ('L1.9.GAJI_POKOK', 'k=LANGSUNG'): 4400000,
 ('L1.9.HC_DASAR', 'k=TIDAK_LANGSUNG'): 10, ('L1.9.GAJI_POKOK', 'k=TIDAK_LANGSUNG'): 4100000,
 ('L1.9.HC_DASAR', 'k=STAF_PABRIK'): 7, ('L1.9.HC_DASAR', 'k=JUAL'): 9, ('L1.9.HC_DASAR', 'k=UMUM'): 7,
 ('L1.9.IMBALAN_KERJA', ''): 8000000, ('L1.9.BAYAR_PESANGON', ''): 10000000,
 ('L1.8.PROMOSI_DASAR', ''): 60000000,
 ('L1.10.SEWA_KANTOR_DASAR', 'd=keuangan dan umum'): 10000000, ('L1.10.PROFESIONAL_DASAR', 'd=keuangan dan umum'): 18000000,
 ('L1.10.ATK_DASAR', 'd=keuangan dan umum'): 2500000,
 ('L1.11.UMUR', 'a=lini proses dan pengisian'): 120, ('L1.11.HARGA_AWAL', 'a=lini proses dan pengisian'): 4200000000,
 ('L1.11.AKUM_AWAL', 'a=lini proses dan pengisian'): 1500000000, ('L1.11.TGL', 'a=lini proses dan pengisian'): '2022-01',
 ('L1.11.UMUR', 'a=mesin pengisi aseptik baru'): 120, ('L1.11.NILAI_SISA', 'a=mesin pengisi aseptik baru'): 80000000,
 ('L1.11.NILAI_SISA', 'a=kendaraan berpendingin'): 90000000, ('L1.11.HARGA_AWAL', 'a=kendaraan berpendingin'): 600000000,
 ('L1.11.AKUM_AWAL', 'a=kendaraan berpendingin'): 240000000,
 ('L1.11.HARGA_AWAL', 'a=peralatan kantor'): 70000000, ('L1.11.AKUM_AWAL', 'a=peralatan kantor'): 35000000,
 ('L1.11.HASIL_JUAL', 'a=kendaraan berpendingin'): 330000000,
 ('L1.12.BAYAR_SEWA', 'l=gudang dingin sewaan'): 30000000, ('L1.12.PREPAID_BAYAR', ''): 30000000,
 ('L1.12.ANGSURAN', 'f=kredit investasi'): 35000000, ('L1.12.PLAFON', 'f=rekening koran'): 1500000000, ('L1.12.KAS_MIN', ''): 600000000,
 ('L1.13.PPH25', ''): 45000000, ('L1.13.KOREKSI', ''): 5000000, ('L1.15.PDPT_BUNGA', ''): 700000, ('L1.15.LAIN_LAIN', ''): 2500000,
 ('L1.13.DIVIDEN', ''): 250000000,
}
L1_CAPEX = {'2027-01': 400000000, '2027-02': 250000000}          # mesin pengisi aseptik baru
KANAL_L1 = {  # per kanal: kirim per liter, komisi, listing per bulan, CKPN, DSO, porsi kena PPN
 RM: (260, 0, 25000000, .01, 45, 1), DPT: (180, .02, 0, .02, 30, 1), HRK: (220, 0, 0, .015, 30, 1), DRG: (650, .06, 0, .005, 7, 1)}

# ------------------------------------------------------------------ saldo pembuka 31 Des 2026
STOK3 = {'susu segar': (16000, 16000 * 7100), 'kultur dan bahan penstabil': (800, 800 * 85000), 'gula dan perisa susu': (2500, 2500 * 16000),
         'kemasan primer susu': (230000, 230000 * 550), 'karton dan palet susu': (1500, 1500 * 4200)}
WIP3 = {SP: 9000000, UHT: 16000000}
FG3 = {SP: (4500, 4500 * 13500), UHT: (17000, 17000 * 10500)}
IK3 = {'krim terpisah': (800, 800 * 23500)}
STOK2 = {'gula dan pemanis': (14000, 14000 * 13600), 'konsentrat dan perisa': (900, 900 * 96000), 'air proses dan bahan curah': (12000, 12000 * 35),
         'kemasan primer minuman': (380000, 380000 * 600), 'karton minuman': (5500, 5500 * 3900)}
WIP2 = {TEH: 6000000, SARI: 5000000, AMDK: 2000000}
FG2 = {TEH: (40000, 40000 * 4400), SARI: (15000, 15000 * 8200), AMDK: (45000, 45000 * 1500)}
PIUTANG0 = {RM: 2900000000, DPT: 1700000000, HRK: 950000000, DRG: 60000000}
O = dict(kas=1100000000, prepaid=15000000, akrual=45000000, utang_bahan=1300000000, utang_lain=220000000, imbalan=340000000, ppn=70000000,
         modal=2500000000, ki=2000000000, rk=300000000,
         gaji={'LANGSUNG': 48000000, 'TIDAK_LANGSUNG': 7000000, 'STAF_PABRIK': 8500000, 'JUAL': 8800000, 'UMUM': 11000000},
         bpjs={'LANGSUNG': 4200000, 'TIDAK_LANGSUNG': 1500000, 'STAF_PABRIK': 1700000, 'JUAL': 2000000, 'UMUM': 2300000},
         thr={'LANGSUNG': 98000000, 'TIDAK_LANGSUNG': 27000000, 'STAF_PABRIK': 40000000, 'JUAL': 40000000, 'UMUM': 52000000})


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

ang = [['c', 'L1', c, ''] for c in C]                                   # kanal bersama: daftar lapis umum sama dengan daftar tiap engine
for e, P, S, M, J, BAS in (('E3', P3, S3, M3, J3, BASIS3), ('E2', P2, S2, M2, J2, BASIS2)):
    ang += [['p', e, p, ''] for p in P] + [['c', e, c, ''] for c in C] + [['s', e, s, f'L2.{e}.BASIS_UPAH={BAS[s]}'] for s in S]
    ang += [['m', e, m, ''] for m in M] + [['j', e, j, ''] for j in J] + [['g', e, g, ''] for g in G]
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
for t, v in L1_CAPEX.items(): add('L1.11.CAPEX', 'a=mesin pengisi aseptik baru', t, v)
for c, (kirim, kom, lst, ck, dso, ppn) in KANAL_L1.items():
    add('L1.8.KIRIM_UNIT', ix(c=c), '*', kirim)
    if kom: add('L1.8.KOMISI_PCT', ix(c=c), '*', kom)
    if lst:
        for t in T: add('L1.8.LISTING', ix(c=c), t, lst)
    add('L1.14.CKPN_PCT', ix(c=c), '*', ck); add('L1.14.DSO', ix(c=c), '*', dso); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', ppn)

# ---------- E3 dan lapis khususnya: isi pada lapis paling khusus
for (p, c), vs in VOL3.items():
    for t, v in zip(T, vs): add(E3 + 'VOL_JUAL', ix(p=p, c=c), t, v)
    add(E3 + 'HARGA', ix(p=p, c=c), '*', HARGA3[p][c])
    if c in KLAIM3: add(E3 + 'KLAIM_PCT', ix(p=p, c=c), '*', KLAIM3[c])
for c, v in TRADE3.items(): add(K3 + 'TRADE_E3', ix(c=c), '*', v)
for (p, c), v in RETUR3.items(): add(K3 + 'RETUR_E3', ix(p=p, c=c), '*', v)
for c, v in PORSI_INTERNAL3.items(): add(E3 + 'PORSI_INTERNAL', ix(c=c), '*', v)
add(K3 + 'LEMAK', '', '*', LEMAK); add(K3 + 'SNF', '', '*', SNF); add(K3 + 'BJ_SUSU', '', '*', BJ)
addt(K3 + 'HARGA_PADATAN', '', HARGA_PADATAN); add(K3 + 'POTONGAN_MUTU', '', '*', POTONGAN_MUTU); add(K3 + 'SUSUT_TERIMA_E3', '', '*', SUSUT_TERIMA3)
addt(K3 + 'HARGA_KRIM', '', HARGA_KRIM); add(K3 + 'BIAYA_KRIM_PCT', '', '*', BIAYA_KRIM)
for b, v in DIO_IKUTAN.items(): add(E3 + 'DIO_IKUTAN', ix(b=b), '*', v)
for p in P3:
    for nm, d in (('KRIM_PCT', KRIM), ('SUSUT_STD', SUSUT_STD), ('LOSS_PANAS', LOSS_PANAS), ('LOSS_ISI_E3', LOSS_ISI3), ('FLUSH_CIP_E3', FLUSH3),
                  ('BATCH_GAGAL_E3', BATCH_GAGAL3), ('JAM_PANAS', JAM_PANAS), ('JAM_ISI_E3', JAM_ISI3), ('KULTUR_E3', KULTUR), ('PERISA_E3', PERISA),
                  ('KEMASAN_E3', KEMASAN3), ('KARTON_E3', KARTON3), ('UAP_E3', UAP3), ('LISTRIK_E3', LISTRIK3), ('PENDINGIN_E3', PENDINGIN3),
                  ('HARI_INKUBASI_E3', INKUBASI), ('KEDALUWARSA_E3', KEDALUWARSA3), ('UMUR_SIMPAN_E3', UMUR3), ('PADATAN_PRODUK', PADATAN_PRODUK),
                  ('ISI_UNIT_E3', ISI_UNIT3)):
        add(K3 + nm, ix(p=p), '*', d[p])
    for s, v in zip(S3, JO3[p]): add(K3 + 'JAM_ORANG_E3', ix(p=p, s=s), '*', v)
    for s, v in JM3[p].items(): add(E3 + 'JAM_MESIN_UNIT', ix(p=p, s=s), '*', v)
    add(E3 + 'RESEP_MASUK', ix(p=p, m='susu segar'), '*', 1)              # engine: susu segar per liter masuk, tanpa baris lapis khusus
    add(E3 + 'ENERGI_UNIT', ix(p=p, s='pengisian', j='listrik'), '*', LISTRIK_ISI3[p])
    add(E3 + 'DIO_JADI', ix(p=p), '*', DIO_JADI3[p]); add(E3 + 'LUAS_PRODUK', ix(p=p), '*', LUAS3[p])
add(K3 + 'PADATAN_KRIM', '', '*', PADATAN_KRIM); add(K3 + 'PADATAN_SUSUT', '', '*', PADATAN_SUSUT)
for s in S3:
    add(E3 + 'LINI', ix(s=s), '*', LINI3[s]); add(E3 + 'SHIFT', ix(s=s), '*', SHIFT3[s]); add(E3 + 'JAM_SHIFT', ix(s=s), '*', JAMSHIFT3[s])
    add(E3 + 'BASIS_UPAH', ix(s=s), '*', BASIS3[s]); add(E3 + 'ORANG_PER_LINI', ix(s=s), '*', ORANG3[s])
    if s in HENTI3: add(E3 + 'HENTI_PCT', ix(s=s), '*', HENTI3[s])
    if s in KAP3: add(E3 + 'KAP_JAM', ix(s=s), '*', KAP3[s])
add(K3 + 'HENTI_ISI_E3', '', '*', HENTI_ISI3); add(K3 + 'KAP_ISI_E3', '', '*', KAP_ISI3); add(K3 + 'KAP_NORMAL_E3', '', '*', KAP_NORMAL3)
for s, v in SHIFT_CAD3.items(): add(E3 + 'SHIFT_CADANGAN', ix(s=s), '*', v)
for s, v in BIAYA_SHIFT3.items(): add(E3 + 'BIAYA_SHIFT_DASAR', ix(s=s), '*', v)
add(E3 + 'HC_HARIAN', '', '*', HC_HARIAN3)
for s, v in BORONG3.items(): add(E3 + 'TARIF_BORONG', ix(s=s), '*', v)
for m, v in SELISIH3.items(): add(K3 + 'SELISIH_PAKAI_E3', ix(m=m), '*', v)
for m, v in HARGA_LOKAL3.items(): addt(E3 + 'HARGA_LOKAL', ix(m=m), v)
for m, v in HARI_STOK3.items(): add(K3 + 'HARI_STOK_E3', ix(m=m), '*', v)
for j, v in HENERGI3.items(): add(K3 + 'HARGA_ENERGI_E3', ix(j=j), '*', v)
add(K3 + 'PORSI_BERSAMA_E3', '', '*', PORSI_BERSAMA3)
for g, v in POOL3_DASAR.items(): add(E3 + f'POOL_{g}_DASAR', '', '*', v)
for g, v in POOL3_TARIF.items(): add(E3 + f'POOL_{g}_TARIF', '', '*', v)
for g, v in POOL3_VAR.items(): add(E3 + 'POOL_VAR_PCT', ix(g=g), '*', v)

# ---------- E2 dan lapis khususnya
for (p, c), vs in VOL2.items():
    for t, v in zip(T, vs): add(E2 + 'VOL_JUAL', ix(p=p, c=c), t, v)
    add(E2 + 'HARGA', ix(p=p, c=c), '*', HARGA2[p][c])
    if c in KLAIM2: add(E2 + 'KLAIM_PCT', ix(p=p, c=c), '*', KLAIM2[c])
for c, v in TRADE2.items(): add(K3 + 'TRADE_E2', ix(c=c), '*', v)
for (p, c), v in RETUR2.items(): add(K3 + 'RETUR_E2', ix(p=p, c=c), '*', v)
for m in M2:
    addt(K3 + 'HARGA_PO_E2', ix(m=m), PO2[m]); add(K3 + 'ONGKOS_E2', ix(m=m), '*', ONGKOS2[m])
    if m in POTONG2: add(K3 + 'POTONGAN_E2', ix(m=m), '*', POTONG2[m]); add(K3 + 'PORSI_POTONG_E2', ix(m=m), '*', PORSI_POTONG2[m])
    if m in SUSUT_TERIMA2: add(K3 + 'SUSUT_TERIMA_E2', ix(m=m), '*', SUSUT_TERIMA2[m])
    add(K3 + 'HARI_STOK_E2', ix(m=m), '*', HARI_STOK2[m])
for m, v in SELISIH2_LAIN.items(): add(E2 + 'SELISIH_PAKAI', ix(m=m), '*', v)
add(K3 + 'BRIX_LEBIH_E2', '', '*', BRIX_LEBIH)
for p in P2:
    for nm, d in (('GULA_E2', GULA2), ('KONSENTRAT_E2', KONS2), ('AIR_E2', AIR2), ('KEMASAN_E2', KEMASAN2), ('KARTON_E2', KARTON2), ('SETEL_ULANG_E2', SETEL_ULANG),
                  ('REJECT_CAMPUR_E2', REJECT_CAMPUR), ('LOSS_ISI_E2', LOSS_ISI2), ('FLUSH_CIP_E2', FLUSH2), ('BATCH_GAGAL_E2', BATCH_GAGAL2),
                  ('LISTRIK_E2', LISTRIK2), ('UAP_E2', UAP2), ('JAM_ISI_E2', JAM_ISI2), ('KEDALUWARSA_E2', KEDALUWARSA2)):
        if p in d: add(K3 + nm, ix(p=p), '*', d[p])
    for s, v in zip(S2, JO2[p]):
        if v: add(K3 + 'JAM_ORANG_E2', ix(p=p, s=s), '*', v)
    for s, v in JM2[p].items(): add(E2 + 'JAM_MESIN_UNIT', ix(p=p, s=s), '*', v)
    for s in S2:
        if (p, s) in TIDAK_LEWAT2: add(E2 + 'TIDAK_LEWAT', ix(p=p, s=s), '*', 'YA')
    add(E2 + 'DIO_JADI', ix(p=p), '*', DIO_JADI2[p]); add(E2 + 'HARI_WIP', ix(p=p), '*', HARI_WIP2[p]); add(E2 + 'LUAS_PRODUK', ix(p=p), '*', LUAS2[p])
for s in S2:
    add(E2 + 'LINI', ix(s=s), '*', LINI2[s]); add(E2 + 'SHIFT', ix(s=s), '*', SHIFT2[s]); add(E2 + 'JAM_SHIFT', ix(s=s), '*', JAMSHIFT2[s])
    add(E2 + 'BASIS_UPAH', ix(s=s), '*', BASIS2[s]); add(E2 + 'ORANG_PER_LINI', ix(s=s), '*', ORANG2[s]); add(E2 + 'KAP_JAM', ix(s=s), '*', KAP2[s])
    if s in HENTI2: add(E2 + 'HENTI_PCT', ix(s=s), '*', HENTI2[s])
add(K3 + 'HENTI_ISI_E2', '', '*', HENTI_ISI2); add(K3 + 'KAP_NORMAL_E2', '', '*', KAP_NORMAL2)
for s, v in SHIFT_CAD2.items(): add(E2 + 'SHIFT_CADANGAN', ix(s=s), '*', v)
for s, v in BIAYA_SHIFT2.items(): add(E2 + 'BIAYA_SHIFT_DASAR', ix(s=s), '*', v)
add(E2 + 'HC_HARIAN', '', '*', HC_HARIAN2)
for s, v in BORONG2.items(): add(E2 + 'TARIF_BORONG', ix(s=s), '*', v)
for j, v in HENERGI2.items(): add(K3 + 'HARGA_ENERGI_E2', ix(j=j), '*', v)
add(K3 + 'PORSI_BERSAMA_E2', '', '*', PORSI_BERSAMA2)
for g, v in POOL2_DASAR.items(): add(E2 + f'POOL_{g}_DASAR', '', '*', v)
for g, v in POOL2_TARIF.items(): add(E2 + f'POOL_{g}_TARIF', '', '*', v)
for g, v in POOL2_VAR.items(): add(E2 + 'POOL_VAR_PCT', ix(g=g), '*', v)
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ------------------------------------------------------------------ saldo_awal dan tb_awal
SA = []
def sa(i, x, v): SA.append([i, x, num(v)])
ckpn = {c: F(PIUTANG0[c]) * F(str(KANAL_L1[c][3])) for c in C}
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
sa('L1.12.ROU', ix(l='gudang dingin sewaan'), 0); sa('L1.12.LIAB_SEWA', ix(l='gudang dingin sewaan'), 0)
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
# DAFTAR-INPUT.csv dibuat sebelum rute produk; baris ASUMSI baru di salinan paket (mis. L2.E2.TIDAK_LEWAT) dibaca dari registry paket
for f in sorted(os.listdir(OUT + '/paket')):
    if f.startswith('registry-') and f.endswith('.csv'):
        for r in csv.DictReader(open(OUT + '/paket/' + f, encoding='utf-8')):
            if r['tipe'] == 'ASUMSI' and r['id'] not in di: di[r['id']] = r
for i, x, per, v in IS:
    assert i in di, i
    dims = [d for d in di[i]['dimensi'].split(',') if d and d != '-']
    assert ([kv.split('=')[0] for kv in x.split('|')] if x else []) == dims, (i, x, dims)
    assert di[i]['tipe'] == 'ASUMSI' or i.startswith('L1.11.'), (i, di[i]['tipe'])   # register aset tetap pembuka (K-06)
ps = {r['id']: r for r in rd('POS-SALDO.csv')}
for i, x, v in SA:
    dims = [d for d in ps[i]['dimensi'].split(',') if d and d != '-']
    assert ([kv.split('=')[0] for kv in x.split('|')] if x else []) == dims, (i, x, dims)
# anggota per lingkup: tiap indeks isian harus anggota lingkup engine barisnya (L3 mengikuti engine tujuan masuk_ke)
lk_ang = {}
for d, lk, a, _ in ang: lk_ang.setdefault(d, {}).setdefault(lk, set()).add(a)
def lingkup(i):
    if i.startswith('L2.E'): return i.split('.')[1]
    if i.startswith(K3): return 'E2' if i.endswith('_E2') or 'E2' in di[i]['masuk_ke'] else 'E3'
    return 'L1'
for row in IS + [[r[0], r[1]] for r in SA]:
    for kv in filter(None, row[1].split('|')):
        d, v = kv.split('=', 1); lks = lk_ang[d]
        lk = lingkup(row[0]) if lingkup(row[0]) in lks else 'L1'
        assert v in lks[lk], (row[0], kv, lk)
akun_ok = {r['kunci'] for r in rd('AKUN-TB.csv')}
for a, _ in TB0: assert a in akun_ok, a
# lapis paling khusus: tidak ada sel engine yang diisi padahal punya pengisi lapis 3
reg = list(csv.DictReader(open(OUT + '/paket/registry-L3-PRD-04.csv', encoding='utf-8')))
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
print('isian', len(IS), '| saldo_awal', len(SA), '| tb_awal', len(TB0), 'jumlah', sum(F(v) for _, v in TB0), '| saldo laba pembuka', num(laba))
