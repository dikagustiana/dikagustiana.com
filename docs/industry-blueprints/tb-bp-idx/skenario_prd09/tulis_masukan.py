# Menulis masukan REKAAN PRD-09 (kebun kelapa sawit dan pabrik kelapa sawit rekaan, dua engine), tiga bulan BP Jan-Mar 2027.
#   engine E4 (kohort biologis): kebun - blok tanaman belum menghasilkan (TBM, biaya dikapitalisasi, tanam baru Februari) dan tiga blok
#                                 tanaman menghasilkan (muda, prima, tua; biaya pemeliharaan langsung ke biaya TBS, tanaman diamortisasi);
#                                 TBS panen dikirim ke PKS sendiri pada harga pokok atau dijual ke PKS pihak ketiga.
#   engine E3 (konversi rendemen): PKS - TBS kebun sendiri, plasma, dan pihak ketiga diolah menjadi CPO; tandan kosong, inti sawit,
#                                 dan cangkang sebagai produk ikutan. Kanal kilang dan pembeli domestik, pembeli ekspor.
# Aliran antar-engine: (1) transfer TBS ke PKS sendiri pada harga pokok kebun (L3 HARGA_TRANSFER_TBS -> harga kanal 'PKS sendiri' E4;
#   L3 HARGA_TBS_SENDIRI -> harga bahan 'TBS kebun sendiri' E3), dieliminasi lewat L2.IF.PDPT_INTERNAL (PORSI_INTERNAL kanal itu = 1
#   dari rumus lapis khusus); (2) biaya bersama lapis umum dibagi 65% kebun, 35% PKS; (3) kanal lapis umum = gabungan kanal kedua engine.
# Kuantitas transfer tidak ditautkan registry (hanya dicek L3 CEK_TRANSFER_TBS): porsi kanal PKS sendiri di E4 dihitung dari pembelian
#   TBS kebun sendiri PKS (BELI_UNIT E3) dibagi volume jual TBS kebun (JUAL_P E4), dari jalan mesin sementara di akhir berkas ini,
#   ditulis dengan presisi Decimal 34 digit (pola PRD-08).
# Lapis umum berangkat dari masukan PRD-01 (disalin, anggota dan besaran disesuaikan, seperti PRD-04 dan PRD-08).
# Paket ini TIDAK punya kunci hitung tangan. Pakai: python3 -I tulis_masukan.py
import csv, os, re
from fractions import Fraction as F

ASAL = '/home/claude/backtest/PRD-01/masukan'
OUT = '/home/claude/backtest/PRD-09'
MAS = OUT + '/masukan'
T = ['2027-01', '2027-02', '2027-03']
K3, E3, E4 = 'L3.PRD09.', 'L2.E3.', 'L2.E4.'

# ------------------------------------------------------------------ anggota
# E4 kebun
H = ['blok tanaman belum menghasilkan', 'blok tanaman menghasilkan muda', 'blok tanaman menghasilkan prima', 'blok tanaman menghasilkan tua']
S4 = ['hamparan tanaman belum menghasilkan', 'hamparan tanaman menghasilkan']
M4 = ['pupuk', 'herbisida dan pestisida']
P4 = ['TBS panen kebun']
C4 = ['PKS sendiri', 'pabrik kelapa sawit pihak ketiga']
G4 = ['SDM tidak langsung', 'staf kebun', 'penyusutan kebun', 'listrik dan air emplasemen', 'pemeliharaan jalan dan jembatan', 'pengendalian hama dan sanitasi',
      'rumah tangga dan keamanan kebun', 'riset agronomi dan analisa daun', 'asuransi tanaman']                          # urutan SUSUN_g E4
# E3 PKS
S3 = ['sterilisasi dan perontokan', 'pengepresan dan pemisahan inti', 'klarifikasi dan pemurnian minyak']              # hulu ke hilir
B3 = ['tandan kosong', 'inti sawit', 'cangkang']
P3 = ['CPO']
C3 = ['kilang dan pembeli domestik', 'pembeli ekspor']
M3 = ['TBS kebun sendiri', 'TBS plasma', 'TBS pihak ketiga', 'jasa angkut TBS', 'bahan kimia dan penolong PKS']
J3 = ['listrik jaringan', 'solar']
G3 = ['SDM tidak langsung', 'staf PKS', 'penyusutan PKS', 'listrik PKS', 'air dan utilitas', 'pemeliharaan mesin', 'pemeliharaan bangunan',
      'rumah tangga PKS', 'mutu dan laboratorium', 'asuransi PKS']                                                       # urutan SUSUN_g E3
CL1 = C3 + C4                                                                                                          # kanal lapis umum: gabungan
TBM, MUDA, PRIMA, TUA = H
HTBM, HTM = S4
PUPUK, HERB = M4
TBS = P4[0]
PKS, PIHAK3 = C4
CPO = P3[0]
DOM, EKS = C3
SENDIRI, PLASMA, LUAR, ANGKUT, KIMIA = M3
TANKOS, INTI, CANGKANG = B3
ST1, ST2, ST3 = S3
GANTI = {'mesin proses utama': 'mesin dan instalasi PKS', 'pengering baru': 'boiler dan turbin baru',
         'kendaraan distribusi': 'truk tangki CPO', 'gudang barang jadi': 'tangki timbun sewaan'}       # anggota lapis umum PRD-01 dinamai ulang
ASET_BARU = 'jalan jembatan dan bangunan kebun'

# ================================================================== ENGINE E4: kebun (pokok = ekor, janjang = hasil, satuan hasil kg TBS)
LUAS_BLOK = {TBM: [400, 450, 450], MUDA: 700, PRIMA: 1300, TUA: 600}               # ha (TBM bertambah 50 ha tanam baru Februari)
POKOK_HA = {TBM: 136, MUDA: 136, PRIMA: 130, TUA: 120}
LUAS_TANAM = {TBM: [0, 50, 0]}
UMUR_TANAM = {TBM: 365}; HARGA_BIBIT = {TBM: 45000}; AFKIR_BIBIT = {TBM: .03}       # bibit siap tanam umur 12 bulan
HAMPARAN = {TBM: HTBM, MUDA: HTM, PRIMA: HTM, TUA: HTM}
MORT = {TBM: .0008, MUDA: .0003, PRIMA: .0003, TUA: .0006}
KAPITAL = {TBM: 1, MUDA: 0, PRIMA: 0, TUA: 0}
PORSI_TM = {TBM: 0, MUDA: 1, PRIMA: 1, TUA: 1}
UMUR_EKONOMIS = 9125                                                               # 25 tahun
HK_HA = {TBM: 60, MUDA: 45, PRIMA: 50, TUA: 45}; JAM_PER_HK = 7
DOSIS = {(TBM, PUPUK): 3, (MUDA, PUPUK): 6, (PRIMA, PUPUK): 8, (TUA, PUPUK): 6,
         (TBM, HERB): .4, (MUDA, HERB): .12, (PRIMA, HERB): .12, (TUA, HERB): .15}   # kg per pokok per tahun
HARGA_PUPUK, HARGA_HERB = [7200, 7200, 7500], 85000
DIO_BAHAN4 = {PUPUK: 20, HERB: 30}
SELISIH4 = {PUPUK: .02}
JANJANG = {MUDA: [.028, .024, .030], PRIMA: [.024, .020, .026], TUA: [.016, .013, .017]}   # janjang per pokok per hari (Februari musim trek)
BJR = {MUDA: 11, PRIMA: 20, TUA: 26}
ANCAK = {HTBM: (100, 600, .5), HTM: (1000, 350, .4)}                                # jumlah ancak, pokok per ancak, pemanen per ancak
BORONG_RAWAT = {HTBM: 4, HTM: 2}; PREMI = {HTM: 400}                               # Rp per pokok-hari, Rp per janjang
JAM_ORANG_HARI4 = 7; HC_HARIAN4 = 40
HARGA_TBS_LUAR = [2620, 2580, 2680]
DIO_TBS = .5; SUSUT_TBS = .01; SUSUT_PANEN = .01                                   # restan di TPH, susut restan, brondolan tertinggal
KAP_NORMAL4 = .9
POOL4_DASAR = {'LISTRIK': 30000000, 'PEML_KDG': 180000000, 'SANITASI': 60000000, 'RT_FARM': 120000000, 'LAB_KESEHATAN': 25000000, 'ASURANSI_TERNAK': 40000000}
POOL4_TARIF = {'LISTRIK': .02, 'SANITASI': 1}                                      # per pokok-hari
POOL4_VAR = {'SDM tidak langsung': .2, 'listrik dan air emplasemen': .5, 'pengendalian hama dan sanitasi': .5}
PORSI_BERSAMA4 = .65

# ================================================================== ENGINE E3: PKS (satuan kg)
# Februari musim trek: TBS diolah turun, PKS di bawah utilisasi normal; pengapalan ekspor sebagian ditunda ke Maret.
VOL3 = {(CPO, DOM): [1140000, 540000, 1100000], (CPO, EKS): [760000, 230000, 740000]}
HARGA3 = {DOM: [12400, 12200, 12600], EKS: [12700, 12500, 12900]}
FFA3 = {DOM: .005, EKS: .01}
KLAIM3 = {(CPO, EKS): .002}
KOEF = {(TANKOS, ST1): .22, (INTI, ST2): .074, (CANGKANG, ST2): .088}
LOSS = {ST1: .10, ST2: .438, ST3: .228}                                             # uap air dan kehilangan minyak per tahap
LINI3 = {s: 1 for s in S3}; SHIFT3 = {s: 1 for s in S3}; JAMSHIFT3 = {s: 14 for s in S3}; HENTI3 = {ST1: .08, ST2: .08, ST3: .05}
KAP3 = {ST1: 30000, ST2: 22000, ST3: 10000}                                         # kg masuk tahap per jam
JM3 = {s: F(1, KAP3[s]) for s in S3}
ORANG3 = {ST1: 10, ST2: 10, ST3: 8}; HC_HARIAN3 = 10
JO3 = {ST1: .0004, ST2: .0006, ST3: .0012}                                          # jam orang per kg masuk tahap (engine)
BASIS3 = {ST1: 'BULANAN', ST2: 'JAM', ST3: 'BORONG'}
BORONG3 = {ST3: 25}
KAP_NORMAL3 = .75
ENERGI3 = {(ST1, 'listrik jaringan'): .004, (ST2, 'listrik jaringan'): .008, (ST3, 'listrik jaringan'): .006, (ST1, 'solar'): .0006}
HARGA_ENERGI3 = {'listrik jaringan': 1450, 'solar': 13500}
PORSI_SENDIRI = [.52, .50, .53]; PORSI_PLASMA = [.25, .25, .25]                      # sisanya TBS pihak ketiga
HARGA_PLASMA, POT_PLASMA = [2600, 2560, 2650], .02
HARGA_PIHAK3, POT_PIHAK3 = [2550, 2520, 2600], .04
REFAKSI = {SENDIRI: .01, PLASMA: .03, LUAR: .05}
HARGA_ANGKUT, HARGA_KIMIA = 120, 25000
KIMIA_KG = .0003
SELISIH3 = {KIMIA: .02}
DIO_BAHAN3 = {SENDIRI: .5, PLASMA: .5, LUAR: .5, ANGKUT: 0, KIMIA: 30}
HARGA_IKUTAN = {TANKOS: 40, INTI: 7800, CANGKANG: 1100}; BIAYA_IKUTAN = {TANKOS: .3, INTI: .03, CANGKANG: .05}; DIO_IKUTAN = {TANKOS: 5, INTI: 10, CANGKANG: 10}
HARI_WIP = .5; DIO_JADI3 = 12; SUSUT_TANGKI = .001
LUAS3 = {CPO: 5000}
POOL3_DASAR = {'LISTRIK': 120000000, 'AIR': 60000000, 'PEML_MESIN': 250000000, 'PEML_BANG': 40000000, 'RT_PABRIK': 50000000, 'MUTU': 45000000, 'ASURANSI_PABRIK': 60000000}
POOL3_TARIF = {'LISTRIK': 150000, 'AIR': 40000, 'PEML_MESIN': 200000}                # per jam mesin
POOL3_VAR = {'SDM tidak langsung': .2, 'listrik PKS': .5, 'air dan utilitas': .5, 'pemeliharaan mesin': .4, 'mutu dan laboratorium': .3}
PORSI_BERSAMA3 = .35
PORSI_TRANSFER = ['0.9', '0.9', '0.9']                                               # sementara; dihitung ulang di akhir berkas

# ------------------------------------------------------------------ lapis umum: penyesuaian terhadap PRD-01
KK_ = ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK', 'JUAL', 'UMUM']
L1_UBAH = {
 ('L1.9.TARIF_JAM_HARIAN', ''): 18000,
 ('L1.9.HC_DASAR', 'k=LANGSUNG'): 440, ('L1.9.GAJI_POKOK', 'k=LANGSUNG'): 3300000, ('L1.9.TUNJANGAN', 'k=LANGSUNG'): 300000,
 ('L1.9.HC_DASAR', 'k=TIDAK_LANGSUNG'): 40, ('L1.9.GAJI_POKOK', 'k=TIDAK_LANGSUNG'): 3600000,
 ('L1.9.HC_DASAR', 'k=STAF_PABRIK'): 35, ('L1.9.GAJI_POKOK', 'k=STAF_PABRIK'): 8000000,
 ('L1.9.HC_DASAR', 'k=JUAL'): 6, ('L1.9.GAJI_POKOK', 'k=JUAL'): 7000000, ('L1.9.HC_DASAR', 'k=UMUM'): 25, ('L1.9.GAJI_POKOK', 'k=UMUM'): 10000000,
 ('L1.9.IMBALAN_KERJA', ''): 60000000, ('L1.9.BAYAR_PESANGON', ''): 80000000,
 ('L1.8.PROMOSI_DASAR', ''): 10000000,
 ('L1.10.SEWA_KANTOR_DASAR', 'd=keuangan dan umum'): 40000000, ('L1.10.PROFESIONAL_DASAR', 'd=keuangan dan umum'): 75000000,
 ('L1.10.ATK_DASAR', 'd=keuangan dan umum'): 8000000,
 ('L1.11.UMUR', 'a=mesin dan instalasi PKS'): 240, ('L1.11.TGL', 'a=mesin dan instalasi PKS'): '2019-01',
 ('L1.11.HARGA_AWAL', 'a=mesin dan instalasi PKS'): 85000000000, ('L1.11.AKUM_AWAL', 'a=mesin dan instalasi PKS'): 34000000000,
 ('L1.11.UMUR', 'a=boiler dan turbin baru'): 120, ('L1.11.NILAI_SISA', 'a=boiler dan turbin baru'): 100000000,
 ('L1.11.HARGA_AWAL', 'a=truk tangki CPO'): 2400000000, ('L1.11.AKUM_AWAL', 'a=truk tangki CPO'): 960000000,
 ('L1.11.NILAI_SISA', 'a=truk tangki CPO'): 240000000, ('L1.11.HASIL_JUAL', 'a=truk tangki CPO'): 1300000000,
 ('L1.11.HARGA_AWAL', 'a=peralatan kantor'): 300000000, ('L1.11.AKUM_AWAL', 'a=peralatan kantor'): 150000000,
 ('L1.12.BAYAR_SEWA', 'l=tangki timbun sewaan'): 150000000, ('L1.12.PREPAID_BAYAR', ''): 240000000,
 ('L1.12.BUNGA_PCT', 'f=kredit investasi'): .1, ('L1.12.BUNGA_PCT', 'f=rekening koran'): .12,
 ('L1.12.ANGSURAN', 'f=kredit investasi'): 400000000, ('L1.12.PLAFON', 'f=rekening koran'): 20000000000, ('L1.12.KAS_MIN', ''): 8000000000,
 ('L1.13.PORSI_PPN_MASUKAN', ''): .6,
 ('L1.13.PPH25', ''): 900000000, ('L1.13.KOREKSI', ''): 40000000, ('L1.15.PDPT_BUNGA', ''): 8000000, ('L1.15.LAIN_LAIN', ''): 12000000,
 ('L1.13.DIVIDEN', ''): 12000000000, ('L1.14.DPO_BAHAN', ''): 7, ('L1.14.DPO_LAIN', ''): 15,
}
L1_CAPEX = {'2027-01': 1500000000, '2027-02': 1000000000}            # boiler dan turbin baru
ASET_BARU_ISI = dict(TUJUAN='PABRIK', UMUR=240, TGL='2015-07', HARGA_AWAL=30000000000, AKUM_AWAL=17000000000)
KANAL_L1 = {  # per kanal: kirim per kg, komisi, listing per bulan, CKPN, DSO, porsi kena PPN (kanal PKS sendiri: tidak diisi)
 DOM: (120, 0, 0, .003, 14, 1), EKS: (250, .005, 0, .002, 30, 0), PIHAK3: (60, 0, 0, .005, 7, 1)}

# ------------------------------------------------------------------ saldo pembuka 31 Des 2026
POP0 = {TBM: dict(POP=53000, MASUK_KUM=54400, KELUAR_KUM=1400, UMUR=540, BIO=28000000000),
        MUDA: dict(POP=94500, MASUK_KUM=95200, KELUAR_KUM=700, UMUR=2000, BIO=38500000000),
        PRIMA: dict(POP=165000, MASUK_KUM=169000, KELUAR_KUM=4000, UMUR=4000, BIO=52000000000),
        TUA: dict(POP=70000, MASUK_KUM=72000, KELUAR_KUM=2000, UMUR=7300, BIO=7200000000)}
STOK4 = {PUPUK: (150000, 150000 * 7200), HERB: (3000, 3000 * 85000)}
HASIL0 = {TBS: (80000, 80000 * 1150)}
STOK3 = {SENDIRI: (120000, 120000 * 1150), PLASMA: (60000, 60000 * 2630), LUAR: (50000, 50000 * 2550), ANGKUT: (0, 0), KIMIA: (2000, 2000 * 25000)}
WIP3 = {CPO: 190000000}
FG3 = {CPO: (600000, 600000 * 7600)}
IK3 = {TANKOS: (300000, 300000 * 28), INTI: (120000, 120000 * 7300), CANGKANG: (200000, 200000 * 1000)}
PIUTANG0 = {DOM: 7000000000, EKS: 9000000000, PIHAK3: 250000000}
O = dict(kas=15000000000, prepaid=150000000, akrual=400000000, utang_bahan=2600000000, utang_lain=900000000, imbalan=3500000000, ppn=600000000,
         modal=120000000000, ki=25000000000, rk=5000000000,
         gaji={'LANGSUNG': 260000000, 'TIDAK_LANGSUNG': 24000000, 'STAF_PABRIK': 46000000, 'JUAL': 7000000, 'UMUM': 40000000},
         bpjs={'LANGSUNG': 55000000, 'TIDAK_LANGSUNG': 5000000, 'STAF_PABRIK': 10000000, 'JUAL': 1500000, 'UMUM': 9000000},
         thr={'LANGSUNG': 1200000000, 'TIDAK_LANGSUNG': 110000000, 'STAF_PABRIK': 210000000, 'JUAL': 32000000, 'UMUM': 190000000})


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
for t, v in L1_CAPEX.items(): add('L1.11.CAPEX', 'a=boiler dan turbin baru', t, v)
for k, v in ASET_BARU_ISI.items(): add('L1.11.' + k, ix(a=ASET_BARU), '*', v)
for c, (kirim, kom, lst, ck, dso, ppn) in KANAL_L1.items():
    add('L1.8.KIRIM_UNIT', ix(c=c), '*', kirim)
    if kom: add('L1.8.KOMISI_PCT', ix(c=c), '*', kom)
    if lst:
        for t in T: add('L1.8.LISTING', ix(c=c), t, lst)
    add('L1.14.CKPN_PCT', ix(c=c), '*', ck); add('L1.14.DSO', ix(c=c), '*', dso); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', ppn)

# ---------- E4 dan lapis khususnya: isi pada lapis paling khusus
for h in H:
    addt(K3 + 'LUAS_BLOK', ix(h=h), LUAS_BLOK[h]); add(K3 + 'POKOK_HA', ix(h=h), '*', POKOK_HA[h]); add(K3 + 'HAMPARAN_BLOK', ix(h=h), '*', HAMPARAN[h])
    if h in LUAS_TANAM:
        addt(K3 + 'LUAS_TANAM', ix(h=h), LUAS_TANAM[h]); add(K3 + 'UMUR_TANAM', ix(h=h), '*', UMUR_TANAM[h])
        add(K3 + 'HARGA_BIBIT', ix(h=h), '*', HARGA_BIBIT[h]); add(K3 + 'AFKIR_BIBIT_PCT', ix(h=h), '*', AFKIR_BIBIT[h])
    add(K3 + 'MORT_POKOK', ix(h=h), '*', MORT[h]); add(K3 + 'PORSI_KAPITAL_BLOK', ix(h=h), '*', KAPITAL[h]); add(K3 + 'PORSI_TM', ix(h=h), '*', PORSI_TM[h])
    add(K3 + 'UMUR_EKONOMIS', ix(h=h), '*', UMUR_EKONOMIS); add(K3 + 'HK_HA_TAHUN', ix(h=h), '*', HK_HA[h])
    for m in M4: add(K3 + 'DOSIS_TAHUN', ix(h=h, m=m), '*', DOSIS[(h, m)])
    if h in JANJANG: addt(K3 + 'JANJANG_POKOK_HARI', ix(h=h), JANJANG[h]); add(K3 + 'BJR', ix(h=h), '*', BJR[h])
    add(K3 + 'BAURAN_TBS', ix(h=h, p=TBS), '*', 1)
    add(E4 + 'PORSI_BULAN', ix(h=h), '*', .5)
add(K3 + 'JAM_PER_HK', '', '*', JAM_PER_HK)
for s in S4:
    n, kap, org = ANCAK[s]
    add(K3 + 'JML_ANCAK', ix(s=s), '*', n); add(K3 + 'POKOK_ANCAK', ix(s=s), '*', kap); add(K3 + 'PEMANEN_ANCAK', ix(s=s), '*', org)
    add(K3 + 'BORONG_RAWAT', ix(s=s), '*', BORONG_RAWAT[s])
    if s in PREMI: add(K3 + 'PREMI_JANJANG', ix(s=s), '*', PREMI[s])
    add(E4 + 'JAM_ORANG_HARI', ix(s=s), '*', JAM_ORANG_HARI4)
add(E4 + 'HC_HARIAN', '', '*', HC_HARIAN4)
addt(K3 + 'HARGA_PUPUK', '', HARGA_PUPUK); add(K3 + 'HARGA_HERBISIDA', '', '*', HARGA_HERB)
for m, v in DIO_BAHAN4.items(): add(K3 + 'DIO_BAHAN_KEBUN', ix(m=m), '*', v)
for m, v in SELISIH4.items(): add(E4 + 'SELISIH_PAKAI', ix(m=m), '*', v)
addt(K3 + 'HARGA_TBS_LUAR', ix(p=TBS), HARGA_TBS_LUAR); add(K3 + 'DIO_TBS_KEBUN', ix(p=TBS), '*', DIO_TBS)
add(E4 + 'SUSUT_PCT', ix(p=TBS), '*', SUSUT_TBS); add(E4 + 'SUSUT_PROSES', ix(p=TBS), '*', SUSUT_PANEN)
for t, v in zip(T, PORSI_TRANSFER):
    add(K3 + 'PORSI_KANAL_TBS', ix(p=TBS, c=PKS), t, v)
    add(K3 + 'PORSI_KANAL_TBS', ix(p=TBS, c=PIHAK3), t, str(1 - __import__('decimal').Decimal(v)))
add(E4 + 'KAP_NORMAL', '', '*', KAP_NORMAL4)
add(K3 + 'PORSI_BERSAMA_E4', '', '*', PORSI_BERSAMA4)
for g, v in POOL4_DASAR.items(): add(E4 + f'POOL_{g}_DASAR', '', '*', v)
for g, v in POOL4_TARIF.items(): add(E4 + f'POOL_{g}_TARIF', '', '*', v)
for g, v in POOL4_VAR.items(): add(E4 + 'POOL_VAR_PCT', ix(g=g), '*', v)

# ---------- E3 dan lapis khususnya
for (p, c), vs in VOL3.items():
    addt(K3 + 'VOL_JUAL_CPO', ix(p=p, c=c), vs); addt(K3 + 'HARGA_CPO', ix(p=p, c=c), HARGA3[c]); add(K3 + 'POTONGAN_FFA', ix(p=p, c=c), '*', FFA3[c])
for (p, c), v in KLAIM3.items(): add(E3 + 'KLAIM_PCT', ix(p=p, c=c), '*', v)
for (b, s), v in KOEF.items(): add(K3 + 'KOEF_IKUTAN_TAHAP', ix(b=b, s=s), '*', v)
for s in S3:
    add(K3 + 'LOSS_TAHAP', ix(s=s), '*', LOSS[s])
    add(K3 + 'LINI_TAHAP', ix(s=s), '*', LINI3[s]); add(K3 + 'SHIFT_TAHAP', ix(s=s), '*', SHIFT3[s]); add(K3 + 'JAM_SHIFT_TAHAP', ix(s=s), '*', JAMSHIFT3[s])
    add(K3 + 'HENTI_TAHAP', ix(s=s), '*', HENTI3[s]); add(K3 + 'KAP_JAM_TAHAP', ix(s=s), '*', KAP3[s]); add(K3 + 'ORANG_LINI', ix(s=s), '*', ORANG3[s])
    add(K3 + 'JAM_MESIN_KG', ix(p=CPO, s=s), '*', num(JM3[s]))
    add(E3 + 'JAM_ORANG_UNIT', ix(p=CPO, s=s), '*', JO3[s])
    if s in BORONG3: add(E3 + 'TARIF_BORONG', ix(s=s), '*', BORONG3[s])
for (s, j), v in ENERGI3.items(): add(K3 + 'ENERGI_KG', ix(p=CPO, s=s, j=j), '*', v)
for j, v in HARGA_ENERGI3.items(): add(K3 + 'HARGA_ENERGI_L3', ix(j=j), '*', v)
for b in B3:
    add(K3 + 'HARGA_IKUTAN_L3', ix(b=b), '*', HARGA_IKUTAN[b]); add(K3 + 'BIAYA_JUAL_IKUTAN', ix(b=b), '*', BIAYA_IKUTAN[b]); add(K3 + 'DIO_IKUTAN_L3', ix(b=b), '*', DIO_IKUTAN[b])
D_ = __import__('decimal').Decimal
pl = [D_(str(x)) for x in PORSI_PLASMA]; ps_ = [D_(str(x)) for x in PORSI_SENDIRI]
addt(K3 + 'PORSI_BAHAN_MASUK', ix(p=CPO, m=SENDIRI), PORSI_SENDIRI)
addt(K3 + 'PORSI_BAHAN_MASUK', ix(p=CPO, m=PLASMA), PORSI_PLASMA)
addt(K3 + 'PORSI_BAHAN_MASUK', ix(p=CPO, m=LUAR), [str(1 - a - b) for a, b in zip(ps_, pl)])
addt(K3 + 'PORSI_BAHAN_MASUK', ix(p=CPO, m=ANGKUT), [str(a + b) for a, b in zip(ps_, pl)])          # angkut TBS kebun sendiri dan plasma
add(K3 + 'PORSI_BAHAN_MASUK', ix(p=CPO, m=KIMIA), '*', KIMIA_KG)
addt(K3 + 'HARGA_TBS_PLASMA', '', HARGA_PLASMA); add(K3 + 'POTONGAN_PLASMA', '', '*', POT_PLASMA)
addt(K3 + 'HARGA_TBS_PIHAK3', '', HARGA_PIHAK3); add(K3 + 'POTONGAN_PIHAK3', '', '*', POT_PIHAK3)
add(K3 + 'HARGA_ANGKUT', '', '*', HARGA_ANGKUT); add(K3 + 'HARGA_KIMIA_PKS', '', '*', HARGA_KIMIA)
for m, v in REFAKSI.items(): add(E3 + 'REFAKSI_PCT', ix(m=m), '*', v)
for m, v in SELISIH3.items(): add(E3 + 'SELISIH_PAKAI', ix(m=m), '*', v)
for m, v in DIO_BAHAN3.items(): add(K3 + 'DIO_BAHAN_PKS', ix(m=m), '*', v)
add(K3 + 'DIO_JADI_L3', ix(p=CPO), '*', DIO_JADI3); add(K3 + 'SUSUT_TANGKI', ix(p=CPO), '*', SUSUT_TANGKI)
add(E3 + 'HARI_WIP', ix(p=CPO), '*', HARI_WIP); add(E3 + 'LUAS_PRODUK', ix(p=CPO), '*', LUAS3[CPO])
add(E3 + 'HC_HARIAN', '', '*', HC_HARIAN3); add(E3 + 'KAP_NORMAL', '', '*', KAP_NORMAL3)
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
    sa(E4 + 'UMUR', ix(h=h), d['UMUR']); sa(E4 + 'BOBOT', ix(h=h), 0); sa(E4 + 'KG_HIDUP', ix(h=h), 0)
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
sa('L1.12.ROU', ix(l='tangki timbun sewaan'), 0); sa('L1.12.LIAB_SEWA', ix(l='tangki timbun sewaan'), 0)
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
L3_E4 = {'POKOK_HA', 'LUAS_TANAM', 'HK_HA_TAHUN', 'JAM_PER_HK', 'DOSIS_TAHUN', 'BORONG_RAWAT', 'PREMI_JANJANG'}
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
reg = list(csv.DictReader(open(OUT + '/paket/registry-L3-PRD-09.csv', encoding='utf-8')))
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

# ------------------------------------------------------------------ porsi kanal PKS sendiri (E4) = pembelian TBS kebun sendiri PKS / JUAL_P
# Jalan mesin sementara ke /tmp/p09_porsi; BELI_UNIT E3 dan JUAL_P E4 tidak bergantung pada porsi ini, jadi satu kali cukup.
import subprocess, decimal
decimal.getcontext().prec = 34
subprocess.run(['python3', '-I', '/home/claude/mesin/hitung.py', OUT + '/paket', MAS, '/tmp/p09_porsi'], check=True, stdout=subprocess.DEVNULL)
hasil = {(r['id'], r['indeks'], r['periode']): r['nilai'] for r in csv.DictReader(open('/tmp/p09_porsi/hasil.csv'))}
D = decimal.Decimal
for n, t in enumerate(T):
    beli = D(hasil[(E3 + 'BELI_UNIT', ix(m=SENDIRI), t)])
    jual = D(hasil[(E4 + 'JUAL_P', ix(p=TBS), t)])
    assert 0 < beli <= jual, (t, beli, jual)
    PORSI_TRANSFER[n] = format(beli / jual, 'f')
IS = [r for r in IS if r[0] != K3 + 'PORSI_KANAL_TBS']
for t, v in zip(T, PORSI_TRANSFER):
    add(K3 + 'PORSI_KANAL_TBS', ix(p=TBS, c=PKS), t, v); add(K3 + 'PORSI_KANAL_TBS', ix(p=TBS, c=PIHAK3), t, format(1 - D(v), 'f'))
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)
print('porsi kanal PKS sendiri', [v[:8] for v in PORSI_TRANSFER])
print('isian', len(IS), '| saldo_awal', len(SA), '| tb_awal', len(TB0), 'jumlah', sum(F(v) for _, v in TB0), '| saldo laba pembuka', num(laba))
