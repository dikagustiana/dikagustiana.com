# Menulis masukan REKAAN PRD-10 (kebun dan pabrik pengolahan hasil perkebunan rekaan, dua engine), tiga bulan BP Jan-Mar 2027.
#   engine E4 (kohort biologis): kebun - blok karet belum menghasilkan (sisip/tanam Februari), blok karet menghasilkan (sadap; gugur daun
#                                 Februari-Maret), petak tebu tanaman pertama (tanam Januari, belum ditebang), petak tebu keprasan (tebang
#                                 Januari-Maret), blok kakao menghasilkan. Hasil mentah dijual ke pembeli luar atau ditransfer ke pabrik sendiri
#                                 pada harga pokok.
#   engine E3 (konversi rendemen): pabrik - karet remah (giling dan cuci, pengeringan, pres dan kemas), gula kristal (giling dan ekstraksi
#                                 nira, pemurnian dan kristalisasi), biji kakao kering (fermentasi, pengeringan); bahan dari kebun sendiri
#                                 (transfer) dan dari petani; tetes serta ampas dan blotong sebagai produk samping.
# Aliran antar-engine: (1) transfer karet, tebu, dan kakao ke pabrik sendiri pada harga pokok (L3 HARGA_TRANSFER_* -> harga kanal
#   'pabrik pengolahan sendiri' E4; L3 HARGA_BAHAN_SENDIRI_* -> harga bahan '... kebun sendiri' E3), dieliminasi lewat L2.IF.PDPT_INTERNAL
#   (PORSI_INTERNAL kanal itu = 1 dari rumus lapis khusus); (2) biaya bersama lapis umum dibagi kebun dan pabrik (PORSI_BERSAMA_E4/E3);
#   (3) kanal lapis umum = gabungan kanal kedua engine.
# Kuantitas transfer tidak ditautkan registry (hanya dicek L3 CEK_TRANSFER_KARET/TEBU/KAKAO). Skrip ini memakai dua jalan mesin sementara:
#   (a) porsi bahan kebun sendiri di pabrik (PORSI_BAHAN_MASUK) = bagian tetap dari pasokan kebun dibagi kebutuhan bahan (INPUT_UNIT), dibulatkan
#       ke bawah tiga desimal; (b) porsi kanal pabrik sendiri di E4 (PORSI_KANAL_KEBUN) = BELI_UNIT bahan sendiri pabrik / JUAL_P kebun, presisi
#       Decimal mesin (34 digit). INPUT_UNIT dan JUAL_P tidak bergantung pada kedua porsi itu; BELI_UNIT tidak bergantung pada porsi kanal.
# Lapis umum berangkat dari masukan PRD-01 (disalin, anggota dan besaran disesuaikan, seperti PRD-08).
# Paket ini TIDAK punya kunci hitung tangan. Pakai: python3 -I tulis_masukan.py
import csv, os, re, subprocess, decimal
from fractions import Fraction as F

ASAL = '/home/claude/backtest/PRD-01/masukan'
OUT = '/home/claude/backtest/PRD-10'
MAS = OUT + '/masukan'
T = ['2027-01', '2027-02', '2027-03']
K3, E3, E4 = 'L3.PRD10.', 'L2.E3.', 'L2.E4.'
D = decimal.Decimal
decimal.getcontext().prec = 34

# ------------------------------------------------------------------ anggota
# E4 kebun
H = ['blok karet belum menghasilkan', 'blok karet menghasilkan', 'petak tebu tanaman pertama', 'petak tebu keprasan', 'blok kakao menghasilkan']
S4 = ['hamparan karet', 'hamparan tebu', 'hamparan kakao']
M4 = ['pupuk', 'pestisida dan herbisida']
P4 = ['karet kering kebun', 'tebu tebang kebun', 'biji kakao basah kebun']
C4 = ['pabrik pengolahan sendiri', 'pembeli luar']
G4 = ['SDM tidak langsung kebun', 'staf kebun', 'penyusutan kebun', 'listrik dan air kebun', 'pemeliharaan jalan dan saluran', 'pengendalian hama dan limbah',
      'rumah tangga dan keamanan kebun', 'laboratorium tanah dan daun', 'asuransi tanaman']                      # urutan SUSUN_g E4
# E3 pabrik
S3 = ['penggilingan dan pencucian karet', 'pengeringan karet', 'pengepresan dan kemas karet', 'penggilingan tebu dan ekstraksi nira',
      'pemurnian dan kristalisasi gula', 'fermentasi kakao', 'pengeringan kakao']                                   # hulu ke hilir
B3 = ['tetes tebu', 'ampas dan blotong']
P3 = ['karet remah', 'gula kristal', 'biji kakao kering']
C3 = ['pembeli domestik', 'pembeli ekspor']
M3 = ['karet kebun sendiri', 'karet petani', 'tebu kebun sendiri', 'tebu rakyat', 'biji kakao basah kebun sendiri', 'biji kakao basah petani',
      'jasa tebang dan angkut tebu', 'bahan penolong olah', 'kemasan dan karung']
J3 = ['bahan bakar dryer dan boiler', 'listrik jaringan']
G3 = ['SDM tidak langsung', 'staf pabrik', 'penyusutan pabrik', 'listrik pabrik', 'air dan utilitas', 'pemeliharaan mesin', 'pemeliharaan bangunan',
      'rumah tangga pabrik', 'mutu dan laboratorium', 'asuransi pabrik']                                         # urutan SUSUN_g E3
CL1 = C3 + C4                                                                                                    # kanal lapis umum: gabungan
KBM, KTM, PC, KEP, KAK = H
HK_, HT, HC_ = S4
KRT, TBU, KKO = P4
PABRIK, LUAR = C4
SIR, GULA, BKK = P3
DOM, EKS = C3
MKS, MKP, MTS, MTR, MCS, MCP, JASA, PENOLONG, KEMASAN = M3
GK, KK, PK, GT, KR, FM, KC = S3
TETES, AMPAS = B3
BB, LIS = J3
GANTI = {'mesin proses utama': 'pabrik gula dan gilingan', 'pengering baru': 'dryer karet baru',
         'kendaraan distribusi': 'truk angkut produk', 'gudang barang jadi': 'gudang penyangga sewaan'}       # anggota lapis umum PRD-01 dinamai ulang
ASET_BARU = 'pabrik karet dan kakao'

# ================================================================== ENGINE E4: kebun (populasi karet dan kakao dalam pokok, tebu dalam hektare)
LUAS_BLOK = {KBM: [300, 320, 320], KTM: 1200, PC: 120, KEP: 400, KAK: 250}                 # ha, basis alokasi LUAS
KEPADATAN = {KBM: 500, KTM: 450, PC: 1, KEP: 1, KAK: 1000}                                  # pokok/ha; tebu ha/ha
LUAS_TANAM = {KBM: [0, 20, 0], PC: [120, 0, 0]}                                             # ha ditanam (sisip karet Feb, tanam tebu Jan)
UMUR_TANAM = {KBM: 120, PC: 0}
HAMPARAN_BLOK = {KBM: HK_, KTM: HK_, PC: HT, KEP: HT, KAK: HC_}
MORT = {KBM: .001, KTM: .0004, PC: .002, KEP: .001, KAK: .0008}
PORSI_KAPITAL = {KBM: 1, KTM: 0, PC: 1, KEP: 1, KAK: 0}
PORSI_PRODUKTIF = {KBM: 0, KTM: 1, PC: 0, KEP: 0, KAK: 1}
UMUR_EKONOMIS = {KBM: 9125, KTM: 9125, PC: 365, KEP: 365, KAK: 9125}                      # hari
HK_HA = {KBM: 40, KTM: 100, PC: 120, KEP: 70, KAK: 120}                                   # HK per ha per tahun
JAM_PER_HK = 7
DOSIS = {(KBM, 'pupuk'): .8, (KTM, 'pupuk'): 1.2, (PC, 'pupuk'): 1000, (KEP, 'pupuk'): 800, (KAK, 'pupuk'): .8,
         (KBM, 'pestisida dan herbisida'): .03, (KTM, 'pestisida dan herbisida'): .02, (PC, 'pestisida dan herbisida'): 8,
         (KEP, 'pestisida dan herbisida'): 6, (KAK, 'pestisida dan herbisida'): .05}       # kg per populasi per tahun
HARGA_PUPUK, HARGA_PESTISIDA = [9500, 9500, 9800], 90000
DIO_BAHAN4 = {'pupuk': 30, 'pestisida dan herbisida': 30}
SELISIH4 = {'pupuk': .02}
BIBIT_HARGA = {KBM: 18000, PC: 16000000}                                                   # Rp per pokok; tebu Rp per ha
TARGET_HASIL = {KTM: [.0166, .013, .0136], KAK: [.075, .052, .046]}                       # kg basah karet / buah kakao per pokok-hari
BERAT_HASIL = {KTM: .55, KAK: .11}                                                         # KKK; kg biji basah per buah
PERTUMBUHAN = {PC: [150, 200, 230], KEP: [110, 100, 90]}                                   # kg per ha per hari
PORSI_TEBANG = {KEP: [.17, .15, .2]}
PORSI_BULAN4 = {PC: .5, KBM: .5}
JML_PLOT = {HK_: 400, HT: 60, HC_: 50}; POP_PLOT = {HK_: 1700, HT: 12, HC_: 5000}; PEKERJA_PLOT = {HK_: 1.15, HT: 2.5, HC_: 2}
BORONG_RAWAT = {HK_: 1.5, HT: 2000, HC_: 2}                                                 # Rp per populasi-hari
PREMI_KG = {HK_: 800, HT: 5, HC_: 600}                                                      # Rp per kg hasil
JAM_ORANG_HARI4 = 7; HC_HARIAN4 = 40
HARGA_JUAL_LUAR = {KRT: [20500, 20800, 21000], TBU: 600, KKO: 23000}
DIO_HASIL = {KRT: 3, TBU: .5, KKO: .5}
SUSUT_HASIL4 = {KRT: .005, TBU: .03, KKO: .01}
DISKON4 = {(KRT, LUAR): .01, (KKO, LUAR): .01}
KAP_NORMAL4 = .85
POOL4_DASAR = {'LISTRIK': 25000000, 'PEML_KDG': 60000000, 'SANITASI': 15000000, 'RT_FARM': 45000000, 'LAB_KESEHATAN': 12000000, 'ASURANSI_TERNAK': 20000000}
POOL4_TARIF = {'LISTRIK': .02, 'SANITASI': .01}                                             # Rp per populasi-hari
POOL4_VAR = {'SDM tidak langsung kebun': .2, 'listrik dan air kebun': .5, 'pengendalian hama dan limbah': .4}
PORSI_BERSAMA4 = .62

# ================================================================== ENGINE E3: pabrik (satuan kg)
# Februari sepi: karet gugur daun, kakao di luar panen raya, gula menunggu stok; utilisasi tahap penentu di bawah normal (kapasitas menganggur).
VOL3 = {(SIR, EKS): [200000, 120000, 185000], (SIR, DOM): [40000, 25000, 38000], (GULA, DOM): [720000, 400000, 750000],
        (BKK, EKS): [25000, 14000, 18000], (BKK, DOM): [8000, 5000, 7000]}
HARGA3 = {(SIR, EKS): 29500, (SIR, DOM): 28800, (GULA, DOM): 13800, (BKK, EKS): 84000, (BKK, DOM): 80000}
POTONGAN3 = {(SIR, EKS): .005, (SIR, DOM): .01, (GULA, DOM): .01, (BKK, EKS): .005, (BKK, DOM): .01}
KLAIM3 = {(SIR, EKS): .003, (BKK, EKS): .004}
RETUR3 = {(SIR, DOM): .002, (GULA, DOM): .002, (BKK, DOM): .002}
REND = {SIR: {GK: .97, KK: .985, PK: .998}, GULA: {GT: .64, KR: .117}, BKK: {FM: .82, KC: .47}}   # hanya tahap yang dilalui
# rute (BP-SKEMA §14): tahap yang tidak dilalui produk ditandai TIDAK_LEWAT = YA dan rendemennya dibiarkan kosong
#   (dulu diisi rendemen 1 karena rendemen kosong = 0; pengganjal itu dicabut Des 2026, kerja/RUTE-PRODUK.md bagian 5 no. 5)
KOEF = {(GULA, AMPAS, GT): .32, (GULA, TETES, KR): .07, (GULA, AMPAS, KR): .055}
HARGA_IKUTAN = {TETES: 1800, AMPAS: 60}; BIAYA_IKUTAN = {TETES: .05, AMPAS: .1}; DIO_IKUTAN = {TETES: 15, AMPAS: 3}
JM3 = {(SIR, GK): .0008, (SIR, KK): .0011, (SIR, PK): .0007, (GULA, GT): .0000502, (GULA, KR): .00007, (BKK, FM): .0014, (BKK, KC): .0045}   # jam/kg masuk
JO3 = {(SIR, GK): .0012, (SIR, KK): .0006, (SIR, PK): .0008, (GULA, GT): .00006, (GULA, KR): .0001, (BKK, FM): .004, (BKK, KC): .003}    # jam orang/kg masuk
LINI3 = {s: 1 for s in S3}
SHIFT3 = {GK: 2, KK: 2, PK: 2, GT: 3, KR: 3, FM: 1, KC: 2}
JAMSHIFT3 = {GK: 7.5, KK: 7.5, PK: 7.5, GT: 8, KR: 8, FM: 7.5, KC: 7.5}
HENTI3 = {GK: .1, KK: .08, PK: .05, GT: .12, KR: .1, FM: .05, KC: .05}
KAP3 = {GK: 1400, KK: 1000, PK: 1600, GT: 28000, KR: 1900, FM: 800, KC: 250}                  # kg masuk per jam per lini
ORANG3 = {GK: 12, KK: 6, PK: 10, GT: 20, KR: 15, FM: 8, KC: 6}; HC_HARIAN3 = 30
BASIS3 = {GK: 'BULANAN', KK: 'BULANAN', PK: 'JAM', GT: 'BULANAN', KR: 'BULANAN', FM: 'JAM', KC: 'BULANAN'}
KAP_NORMAL3 = .8
ENERGI3 = {(SIR, GK, LIS): .06, (SIR, KK, BB): .07, (SIR, KK, LIS): .03, (SIR, PK, LIS): .02, (GULA, GT, LIS): .012, (GULA, GT, BB): .0015,
           (GULA, KR, LIS): .02, (BKK, FM, LIS): .005, (BKK, KC, BB): .09, (BKK, KC, LIS): .02}
HARGA_ENERGI3 = {BB: 9000, LIS: 1450}
KEMASAN_KG = {SIR: .0286, GULA: .02, BKK: .016}; PENOLONG_KG = {SIR: .005, GULA: .02}
HARGA_PENOLONG, HARGA_KEMASAN, HARGA_JASA_TEBANG = 4200, 7500, 95
HARGA_BASAH_KARET, KKK_PCT = [10200, 10400, 10600], .52
HARGA_BASAH_KAKAO = [21500, 22000, 22500]
PORSI_PETANI, HARGA_GULA_REF = .66, [12800, 12800, 13000]
REFAKSI3 = {MKP: .03, MCP: .02}
SELISIH3 = {PENOLONG: .02, KEMASAN: .01}
DIO_BAHAN3 = {MKS: 2, MKP: 5, MTS: 0, MTR: .5, MCS: 0, MCP: 2, JASA: 0, PENOLONG: 30, KEMASAN: 30}
HARI_WIP = {SIR: 1, GULA: .5, BKK: 5}; DIO_JADI3 = {SIR: 15, GULA: 5, BKK: 20}; SUSUT_GUDANG = {SIR: .001, GULA: .002, BKK: .003}
LUAS3 = {SIR: 1500, GULA: 4000, BKK: 800}
POOL3_DASAR = {'LISTRIK': 120000000, 'AIR': 40000000, 'PEML_MESIN': 150000000, 'PEML_BANG': 20000000, 'RT_PABRIK': 25000000, 'MUTU': 30000000,
               'ASURANSI_PABRIK': 25000000}
POOL3_TARIF = {'LISTRIK': 50000, 'AIR': 15000, 'PEML_MESIN': 40000}                          # Rp per jam mesin
POOL3_VAR = {'SDM tidak langsung': .2, 'listrik pabrik': .6, 'air dan utilitas': .5, 'pemeliharaan mesin': .4, 'mutu dan laboratorium': .3}
PORSI_BERSAMA3 = .38
# bahan kebun sendiri: pabrik mengambil bagian tetap pasokan kebun (sisanya dijual ke pembeli luar); porsi dihitung di akhir berkas
AMBIL = {KRT: .9, TBU: .93, KKO: .85}
SENDIRI = {SIR: (KRT, MKS, MKP), GULA: (TBU, MTS, MTR), BKK: (KKO, MCS, MCP)}
PORSI_SENDIRI = {p: ['0.5'] * 3 for p in P3}                                                 # sementara; dihitung ulang (porsi_sendiri)
PORSI_TRANSFER = {p: ['0.5'] * 3 for p in P4}                                                # sementara; dihitung ulang (porsi_transfer)

# ------------------------------------------------------------------ lapis umum: penyesuaian terhadap PRD-01
KK_ = ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK', 'JUAL', 'UMUM']
L1_UBAH = {
 ('L1.9.TARIF_JAM_HARIAN', ''): 21000,
 ('L1.9.HC_DASAR', 'k=LANGSUNG'): 830, ('L1.9.GAJI_POKOK', 'k=LANGSUNG'): 2900000, ('L1.9.TUNJANGAN', 'k=LANGSUNG'): 250000,
 ('L1.9.HC_DASAR', 'k=TIDAK_LANGSUNG'): 45, ('L1.9.GAJI_POKOK', 'k=TIDAK_LANGSUNG'): 3500000,
 ('L1.9.HC_DASAR', 'k=STAF_PABRIK'): 30, ('L1.9.GAJI_POKOK', 'k=STAF_PABRIK'): 8000000,
 ('L1.9.HC_DASAR', 'k=JUAL'): 8, ('L1.9.GAJI_POKOK', 'k=JUAL'): 7000000, ('L1.9.HC_DASAR', 'k=UMUM'): 18, ('L1.9.GAJI_POKOK', 'k=UMUM'): 10000000,
 ('L1.9.IMBALAN_KERJA', ''): 40000000, ('L1.9.BAYAR_PESANGON', ''): 60000000,
 ('L1.8.PROMOSI_DASAR', ''): 15000000,
 ('L1.10.SEWA_KANTOR_DASAR', 'd=keuangan dan umum'): 30000000, ('L1.10.PROFESIONAL_DASAR', 'd=keuangan dan umum'): 60000000,
 ('L1.10.ATK_DASAR', 'd=keuangan dan umum'): 6000000,
 ('L1.11.HARGA_AWAL', 'a=pabrik gula dan gilingan'): 45000000000, ('L1.11.AKUM_AWAL', 'a=pabrik gula dan gilingan'): 18000000000,
 ('L1.11.UMUR', 'a=dryer karet baru'): 96, ('L1.11.NILAI_SISA', 'a=dryer karet baru'): 50000000,
 ('L1.11.HARGA_AWAL', 'a=truk angkut produk'): 1800000000, ('L1.11.AKUM_AWAL', 'a=truk angkut produk'): 720000000,
 ('L1.11.NILAI_SISA', 'a=truk angkut produk'): 180000000, ('L1.11.HASIL_JUAL', 'a=truk angkut produk'): 950000000,
 ('L1.11.HARGA_AWAL', 'a=peralatan kantor'): 300000000, ('L1.11.AKUM_AWAL', 'a=peralatan kantor'): 150000000,
 ('L1.12.BAYAR_SEWA', 'l=gudang penyangga sewaan'): 90000000, ('L1.12.PREPAID_BAYAR', ''): 240000000,
 ('L1.12.BUNGA_PCT', 'f=kredit investasi'): .105, ('L1.12.BUNGA_PCT', 'f=rekening koran'): .125,
 ('L1.12.ANGSURAN', 'f=kredit investasi'): 400000000, ('L1.12.PLAFON', 'f=rekening koran'): 12000000000, ('L1.12.KAS_MIN', ''): 4000000000,
 ('L1.13.PORSI_PPN_MASUKAN', ''): .35,
 ('L1.13.PPH25', ''): 350000000, ('L1.13.KOREKSI', ''): 20000000, ('L1.15.PDPT_BUNGA', ''): 4000000, ('L1.15.LAIN_LAIN', ''): 10000000,
 ('L1.13.DIVIDEN', ''): 3000000000, ('L1.14.DPO_BAHAN', ''): 7,
}
L1_CAPEX = {'2027-01': 450000000, '2027-02': 350000000}            # dryer karet baru
ASET_BARU_ISI = dict(TUJUAN='PABRIK', UMUR=180, TGL='2020-07', HARGA_AWAL=15000000000, AKUM_AWAL=6000000000)
KANAL_L1 = {  # per kanal: kirim per kg, komisi, listing per bulan, CKPN, DSO, porsi kena PPN (kanal pabrik sendiri: tidak diisi)
 EKS: (450, .005, 0, .003, 30, 0), DOM: (250, 0, 10000000, .01, 14, 1), LUAR: (0, 0, 0, .005, 7, 1)}

# ------------------------------------------------------------------ saldo pembuka 31 Des 2026
POP0 = {KBM: dict(POP=145000, MASUK_KUM=150000, KELUAR_KUM=5000, UMUR=900, BOBOT=0, BIO=9000000000),
        KTM: dict(POP=520000, MASUK_KUM=560000, KELUAR_KUM=40000, UMUR=4380, BOBOT=0, BIO=36000000000),
        PC: dict(POP=0, MASUK_KUM=0, KELUAR_KUM=0, UMUR=0, BOBOT=0, BIO=0),
        KEP: dict(POP=400, MASUK_KUM=420, KELUAR_KUM=20, UMUR=300, BOBOT=82000, BIO=9600000000),
        KAK: dict(POP=240000, MASUK_KUM=250000, KELUAR_KUM=10000, UMUR=3285, BOBOT=0, BIO=10000000000)}
STOK4 = {'pupuk': (60000, 60000 * 9500), 'pestisida dan herbisida': (3000, 3000 * 90000)}
HASIL0 = {KRT: (15000, 15000 * 9000), TBU: (80000, 80000 * 330), KKO: (1500, 1500 * 12000)}
STOK3 = {MKS: (8000, 8000 * 9000), MKP: (30000, 30000 * 20200), MTS: (0, 0), MTR: (70000, 70000 * 600), MCS: (0, 0), MCP: (1000, 1000 * 22000),
         JASA: (0, 0), PENOLONG: (20000, 20000 * 4200), KEMASAN: (15000, 15000 * 7500)}
WIP3 = {SIR: 200000000, GULA: 150000000, BKK: 300000000}
FG3 = {SIR: (120000, 120000 * 21000), GULA: (150000, 150000 * 9500), BKK: (20000, 20000 * 52000)}
IK3 = {TETES: (200000, 200000 * 1600), AMPAS: (300000, 300000 * 50)}
PIUTANG0 = {EKS: 6000000000, DOM: 7000000000, LUAR: 300000000}
O = dict(kas=6000000000, prepaid=120000000, akrual=250000000, utang_bahan=4500000000, utang_lain=900000000, imbalan=2500000000, ppn=600000000,
         modal=60000000000, ki=20000000000, rk=3000000000,
         gaji={'LANGSUNG': 380000000, 'TIDAK_LANGSUNG': 26000000, 'STAF_PABRIK': 40000000, 'JUAL': 9000000, 'UMUM': 30000000},
         bpjs={'LANGSUNG': 90000000, 'TIDAK_LANGSUNG': 7000000, 'STAF_PABRIK': 10000000, 'JUAL': 2500000, 'UMUM': 7000000},
         thr={'LANGSUNG': 1700000000, 'TIDAK_LANGSUNG': 120000000, 'STAF_PABRIK': 180000000, 'JUAL': 42000000, 'UMUM': 135000000})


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

def tulis_isian():
    IS.clear()
    # lapis umum dari PRD-01: anggota dinamai ulang, besaran disesuaikan; baris berkanal ditulis ulang
    for r in csv.DictReader(open(ASAL + '/isian.csv')):
        if not r['id'].startswith('L1.') or 'c=' in r['indeks']: continue
        x = ren(r['indeks']); k = (r['id'], x)
        if r['id'] == 'L1.11.CAPEX': continue
        add(r['id'], x, r['periode'], L1_UBAH.get(k, L1_UBAH.get((r['id'], ''), r['nilai']) if r['indeks'] == '' else L1_UBAH.get(k, r['nilai'])))
    for t, v in L1_CAPEX.items(): add('L1.11.CAPEX', 'a=dryer karet baru', t, v)
    for k, v in ASET_BARU_ISI.items(): add('L1.11.' + k, ix(a=ASET_BARU), '*', v)
    for c, (kirim, kom, lst, ck, dso, ppn) in KANAL_L1.items():
        if kirim: add('L1.8.KIRIM_UNIT', ix(c=c), '*', kirim)
        if kom: add('L1.8.KOMISI_PCT', ix(c=c), '*', kom)
        if lst:
            for t in T: add('L1.8.LISTING', ix(c=c), t, lst)
        add('L1.14.CKPN_PCT', ix(c=c), '*', ck); add('L1.14.DSO', ix(c=c), '*', dso); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', ppn)

    # ---------- E4 dan lapis khususnya: isi pada lapis paling khusus
    for h in H:
        addt(K3 + 'LUAS_BLOK', ix(h=h), LUAS_BLOK[h]); add(K3 + 'KEPADATAN', ix(h=h), '*', KEPADATAN[h])
        if h in LUAS_TANAM: addt(K3 + 'LUAS_TANAM', ix(h=h), LUAS_TANAM[h]); add(K3 + 'UMUR_TANAM', ix(h=h), '*', UMUR_TANAM[h])
        if h in BIBIT_HARGA: add(K3 + 'BIBIT_HARGA', ix(h=h), '*', BIBIT_HARGA[h])
        add(K3 + 'HAMPARAN_BLOK', ix(h=h), '*', HAMPARAN_BLOK[h]); add(K3 + 'MORT_POPULASI', ix(h=h), '*', MORT[h])
        add(K3 + 'PORSI_KAPITAL_BLOK', ix(h=h), '*', PORSI_KAPITAL[h]); add(K3 + 'PORSI_PRODUKTIF_BLOK', ix(h=h), '*', PORSI_PRODUKTIF[h])
        add(K3 + 'UMUR_EKONOMIS', ix(h=h), '*', UMUR_EKONOMIS[h]); add(K3 + 'HK_HA_TAHUN', ix(h=h), '*', HK_HA[h])
        for m in M4: add(K3 + 'DOSIS_TAHUN', ix(h=h, m=m), '*', DOSIS[(h, m)])
        if h in TARGET_HASIL:
            addt(K3 + 'TARGET_HASIL', ix(h=h), TARGET_HASIL[h]); add(K3 + 'BERAT_PER_HASIL', ix(h=h), '*', BERAT_HASIL[h])
            add(K3 + 'BAURAN_HASIL_KEBUN', ix(h=h, p=KRT if h == KTM else KKO), '*', 1)
        if h in PERTUMBUHAN:
            addt(K3 + 'PERTUMBUHAN_TEBU', ix(h=h), PERTUMBUHAN[h]); add(K3 + 'BAURAN_TEBANG', ix(h=h, p=TBU), '*', 1)
        if h in PORSI_TEBANG: addt(K3 + 'PORSI_TEBANG', ix(h=h), PORSI_TEBANG[h])
        if h in PORSI_BULAN4: add(E4 + 'PORSI_BULAN', ix(h=h), '*', PORSI_BULAN4[h])
    add(K3 + 'JAM_PER_HK', '', '*', JAM_PER_HK)
    for s in S4:
        add(K3 + 'JML_PLOT', ix(s=s), '*', JML_PLOT[s]); add(K3 + 'POPULASI_PLOT', ix(s=s), '*', POP_PLOT[s]); add(K3 + 'PEKERJA_PLOT', ix(s=s), '*', PEKERJA_PLOT[s])
        add(K3 + 'BORONG_RAWAT', ix(s=s), '*', BORONG_RAWAT[s]); add(K3 + 'PREMI_KG', ix(s=s), '*', PREMI_KG[s])
        add(E4 + 'JAM_ORANG_HARI', ix(s=s), '*', JAM_ORANG_HARI4)
    add(E4 + 'HC_HARIAN', '', '*', HC_HARIAN4)
    addt(K3 + 'HARGA_PUPUK', '', HARGA_PUPUK); add(K3 + 'HARGA_PESTISIDA', '', '*', HARGA_PESTISIDA)
    for m, v in DIO_BAHAN4.items(): add(K3 + 'DIO_BAHAN_KEBUN', ix(m=m), '*', v)
    for m, v in SELISIH4.items(): add(E4 + 'SELISIH_PAKAI', ix(m=m), '*', v)
    for p in P4:
        addt(K3 + 'HARGA_JUAL_LUAR', ix(p=p), HARGA_JUAL_LUAR[p]); add(K3 + 'DIO_HASIL_KEBUN', ix(p=p), '*', DIO_HASIL[p])
        add(E4 + 'SUSUT_PCT', ix(p=p), '*', SUSUT_HASIL4[p])
        for t, v in zip(T, PORSI_TRANSFER[p]):
            add(K3 + 'PORSI_KANAL_KEBUN', ix(p=p, c=PABRIK), t, v); add(K3 + 'PORSI_KANAL_KEBUN', ix(p=p, c=LUAR), t, format(1 - D(v), 'f'))
    for (p, c), v in DISKON4.items(): add(E4 + 'DISKON_PCT', ix(p=p, c=c), '*', v)
    add(E4 + 'KAP_NORMAL', '', '*', KAP_NORMAL4)
    add(K3 + 'PORSI_BERSAMA_E4', '', '*', PORSI_BERSAMA4)
    for g, v in POOL4_DASAR.items(): add(E4 + f'POOL_{g}_DASAR', '', '*', v)
    for g, v in POOL4_TARIF.items(): add(E4 + f'POOL_{g}_TARIF', '', '*', v)
    for g, v in POOL4_VAR.items(): add(E4 + 'POOL_VAR_PCT', ix(g=g), '*', v)

    # ---------- E3 dan lapis khususnya
    for (p, c), vs in VOL3.items():
        addt(K3 + 'VOL_JUAL_OLAHAN', ix(p=p, c=c), vs)
        add(K3 + 'HARGA_OLAHAN', ix(p=p, c=c), '*', HARGA3[(p, c)]); add(K3 + 'POTONGAN_MUTU', ix(p=p, c=c), '*', POTONGAN3[(p, c)])
    for (p, c), v in KLAIM3.items(): add(E3 + 'KLAIM_PCT', ix(p=p, c=c), '*', v)
    for (p, c), v in RETUR3.items(): add(E3 + 'RETUR_PCT', ix(p=p, c=c), '*', v)
    for p in P3:
        for s in S3:
            if s in REND[p]: add(K3 + 'REND_TAHAP', ix(p=p, s=s), '*', REND[p][s])
            else: add(E3 + 'TIDAK_LEWAT', ix(p=p, s=s), '*', 'YA')
            if (p, s) in JM3: add(K3 + 'JAM_MESIN_KG', ix(p=p, s=s), '*', JM3[(p, s)])
            if (p, s) in JO3: add(E3 + 'JAM_ORANG_UNIT', ix(p=p, s=s), '*', JO3[(p, s)])
            for j in J3:
                if (p, s, j) in ENERGI3: add(K3 + 'ENERGI_KG', ix(p=p, s=s, j=j), '*', ENERGI3[(p, s, j)])
        hasil, sendiri, luar = SENDIRI[p]
        addt(K3 + 'PORSI_BAHAN_MASUK', ix(p=p, m=sendiri), PORSI_SENDIRI[p])
        addt(K3 + 'PORSI_BAHAN_MASUK', ix(p=p, m=luar), [format(1 - D(v), 'f') for v in PORSI_SENDIRI[p]])
        if p == GULA: addt(K3 + 'PORSI_BAHAN_MASUK', ix(p=p, m=JASA), PORSI_SENDIRI[p])        # jasa tebang dan angkut hanya untuk tebu kebun sendiri
        add(K3 + 'KEMASAN_KG', ix(p=p), '*', KEMASAN_KG[p])
        if p in PENOLONG_KG: add(K3 + 'PENOLONG_KG', ix(p=p), '*', PENOLONG_KG[p])
        add(E3 + 'HARI_WIP', ix(p=p), '*', HARI_WIP[p]); add(K3 + 'DIO_JADI_L3', ix(p=p), '*', DIO_JADI3[p]); add(K3 + 'SUSUT_GUDANG', ix(p=p), '*', SUSUT_GUDANG[p])
        add(E3 + 'LUAS_PRODUK', ix(p=p), '*', LUAS3[p])
    for (p, b, s), v in KOEF.items(): add(K3 + 'KOEF_IKUTAN_TAHAP', ix(p=p, b=b, s=s), '*', v)
    for b in B3:
        add(K3 + 'HARGA_IKUTAN_L3', ix(b=b), '*', HARGA_IKUTAN[b]); add(K3 + 'BIAYA_JUAL_IKUTAN', ix(b=b), '*', BIAYA_IKUTAN[b]); add(K3 + 'DIO_IKUTAN_L3', ix(b=b), '*', DIO_IKUTAN[b])
    for s in S3:
        add(K3 + 'LINI_TAHAP', ix(s=s), '*', LINI3[s]); add(K3 + 'SHIFT_TAHAP', ix(s=s), '*', SHIFT3[s]); add(K3 + 'JAM_SHIFT_TAHAP', ix(s=s), '*', JAMSHIFT3[s])
        add(K3 + 'HENTI_TAHAP', ix(s=s), '*', HENTI3[s]); add(K3 + 'KAP_JAM_TAHAP', ix(s=s), '*', KAP3[s]); add(K3 + 'ORANG_LINI', ix(s=s), '*', ORANG3[s])
    add(E3 + 'HC_HARIAN', '', '*', HC_HARIAN3); add(E3 + 'KAP_NORMAL', '', '*', KAP_NORMAL3)
    for j, v in HARGA_ENERGI3.items(): add(K3 + 'HARGA_ENERGI_L3', ix(j=j), '*', v)
    add(K3 + 'HARGA_PENOLONG', '', '*', HARGA_PENOLONG); add(K3 + 'HARGA_KEMASAN', '', '*', HARGA_KEMASAN); add(K3 + 'HARGA_JASA_TEBANG', '', '*', HARGA_JASA_TEBANG)
    addt(K3 + 'HARGA_BASAH_KARET', '', HARGA_BASAH_KARET); add(K3 + 'KKK_PCT', '', '*', KKK_PCT); addt(K3 + 'HARGA_BASAH_KAKAO', '', HARGA_BASAH_KAKAO)
    add(K3 + 'PORSI_PETANI', '', '*', PORSI_PETANI); addt(K3 + 'HARGA_GULA_REF', '', HARGA_GULA_REF)
    for m, v in REFAKSI3.items(): add(E3 + 'REFAKSI_PCT', ix(m=m), '*', v)
    for m, v in SELISIH3.items(): add(E3 + 'SELISIH_PAKAI', ix(m=m), '*', v)
    for m, v in DIO_BAHAN3.items(): add(K3 + 'DIO_BAHAN_PABRIK', ix(m=m), '*', v)
    add(K3 + 'PORSI_BERSAMA_E3', '', '*', PORSI_BERSAMA3)
    for g, v in POOL3_DASAR.items(): add(E3 + f'POOL_{g}_DASAR', '', '*', v)
    for g, v in POOL3_TARIF.items(): add(E3 + f'POOL_{g}_TARIF', '', '*', v)
    for g, v in POOL3_VAR.items(): add(E3 + 'POOL_VAR_PCT', ix(g=g), '*', v)
    W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

tulis_isian()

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
sa('L1.12.ROU', ix(l='gudang penyangga sewaan'), 0); sa('L1.12.LIAB_SEWA', ix(l='gudang penyangga sewaan'), 0)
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
for r in csv.DictReader(open(OUT + '/paket/registry-L2-E3.csv', encoding='utf-8')):   # DAFTAR-INPUT.csv dibuat sebelum penanda rute
    if r['id'] == E3 + 'TIDAK_LEWAT' and r['id'] not in di: di[r['id']] = r
ps = {r['id']: r for r in rd('POS-SALDO.csv')}
lk_ang = {}
for d, lk, a, _ in ang: lk_ang.setdefault(d, {}).setdefault(lk, set()).add(a)
L3_E4 = {'KEPADATAN', 'LUAS_TANAM', 'HK_HA_TAHUN', 'DOSIS_TAHUN', 'BORONG_RAWAT', 'PREMI_KG'}       # L3 tanpa masuk_ke, dipakai pengisi E4
def lingkup(i):
    if i.startswith('L2.E'): return i.split('.')[1]
    if i.startswith(K3):
        mk = di[i]['masuk_ke']
        if mk: return mk.split('.')[1]
        return 'E4' if i[len(K3):] in L3_E4 else 'E3'
    return 'L1'
reg = list(csv.DictReader(open(OUT + '/paket/registry-L3-PRD-10.csv', encoding='utf-8')))
akun_ok = {r['kunci'] for r in rd('AKUN-TB.csv')}
for a, _ in TB0: assert a in akun_ok, a

def periksa():
    for i, x, per, v in IS:
        assert i in di, i
        dims = [d for d in di[i]['dimensi'].split(',') if d and d != '-']
        assert ([kv.split('=')[0] for kv in x.split('|')] if x else []) == dims, (i, x, dims)
        assert di[i]['tipe'] == 'ASUMSI' or i.startswith('L1.11.'), (i, di[i]['tipe'])   # register aset tetap pembuka (K-06)
    for i, x, v in SA:
        dims = [d for d in ps[i]['dimensi'].split(',') if d and d != '-']
        assert ([kv.split('=')[0] for kv in x.split('|')] if x else []) == dims, (i, x, dims)
    # anggota per lingkup: tiap indeks isian harus anggota lingkup engine barisnya
    for row in IS + [[r[0], r[1]] for r in SA]:
        for kv in filter(None, row[1].split('|')):
            d, v = kv.split('=', 1); lks = lk_ang[d]
            lk = lingkup(row[0]) if lingkup(row[0]) in lks else 'L1'
            assert v in lks[lk], (row[0], kv, lk)
    # hamparan kohort adalah anggota hamparan
    for i, x, per, v in IS:
        if i == K3 + 'HAMPARAN_BLOK': assert v in S4, v
    # porsi kanal, bauran, dan porsi bahan masuk berjumlah 1
    tot = {}
    for i, x, per, v in IS:
        if i in (K3 + 'PORSI_KANAL_KEBUN',):
            p = x.split('|')[0]
            for t in (T if per == '*' else [per]): tot[(i, p, t)] = tot.get((i, p, t), 0) + D(v)
        if i == K3 + 'PORSI_BAHAN_MASUK' and 'jasa' not in x:
            p = x.split('|')[0]
            for t in (T if per == '*' else [per]): tot[(i, p, t)] = tot.get((i, p, t), 0) + D(v)
    assert all(v == 1 for v in tot.values()), [k for k, v in tot.items() if v != 1]
    # lapis paling khusus: tidak ada sel engine yang diisi padahal punya pengisi lapis 3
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
periksa()

# ------------------------------------------------------------------ porsi bahan sendiri (E3) dan porsi kanal pabrik sendiri (E4)
def jalan(tag):
    subprocess.run(['python3', '-I', '/home/claude/mesin/hitung.py', OUT + '/paket', MAS, '/tmp/p10_' + tag], check=True, stdout=subprocess.DEVNULL)
    return {(r['id'], r['indeks'], r['periode']): r['nilai'] for r in csv.DictReader(open(f'/tmp/p10_{tag}/hasil.csv'))}
# (a) porsi bahan sendiri = AMBIL x JUAL_P kebun / INPUT_UNIT pabrik, dibulatkan ke bawah tiga desimal, paling besar 0.95
hasil = jalan('porsi1')
for p, (hk, ms, ml) in SENDIRI.items():
    for n, t in enumerate(T):
        jual = D(hasil[(E4 + 'JUAL_P', ix(p=hk), t)]); butuh = D(hasil[(E3 + 'INPUT_UNIT', ix(p=p), t)])
        v = min(D('0.95'), (D(str(AMBIL[hk])) * jual / butuh).quantize(D('0.001'), rounding=decimal.ROUND_FLOOR))
        assert v > D('0.2'), (p, t, v)
        PORSI_SENDIRI[p][n] = format(v, 'f')
tulis_isian()
# (b) porsi kanal pabrik sendiri = BELI_UNIT bahan sendiri / JUAL_P
hasil = jalan('porsi2')
for p, (hk, ms, ml) in SENDIRI.items():
    for n, t in enumerate(T):
        beli = D(hasil[(E3 + 'BELI_UNIT', ix(m=ms), t)]); jual = D(hasil[(E4 + 'JUAL_P', ix(p=hk), t)])
        assert 0 < beli <= jual, (hk, t, beli, jual)
        PORSI_TRANSFER[hk][n] = format(beli / jual, 'f')
tulis_isian()
periksa()
print('porsi bahan sendiri', {p: v for p, v in PORSI_SENDIRI.items()})
print('porsi kanal pabrik sendiri', {p: [v[:8] for v in PORSI_TRANSFER[p]] for p in P4})
print('isian', len(IS), '| saldo_awal', len(SA), '| tb_awal', len(TB0), 'jumlah', sum(F(v) for _, v in TB0), '| saldo laba pembuka', num(laba))
