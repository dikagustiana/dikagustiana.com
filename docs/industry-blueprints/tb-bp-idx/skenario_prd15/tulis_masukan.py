# Menulis masukan REKAAN PRD-15 (pabrik keramik rekaan dengan dua engine), tiga bulan BP Jan-Mar 2027.
#   engine E3 (konversi rendemen): lini ubin - ubin keramik dan ubin granit porselen; satuan meter persegi setara.
#     Tahap: giling dan spray dryer, press, glasir dan dekorasi, kiln, sortir. Grade kedua dan afal dari sortir jadi produk ikutan.
#   engine E2 (produksi diskret): lini sanitasi - kloset, wastafel dan perlengkapan, paket kloset dan ubin proyek; satuan buah.
#     Tahap: slip casting, pengeringan dan rapikan, glasir sanitasi, pembakaran sanitasi, sortir sanitasi.
# Aliran antar-engine: (1) lini ubin menjual ubin keramik ke lini sanitasi lewat kanal 'transfer ke lini sanitasi' (PORSI_INTERNAL = 1),
# dipakai lini sanitasi sebagai bahan 'ubin lantai paket proyek' (3 m2 per paket, basis pakai BAGUS); penjualan ini dieliminasi dari
# pendapatan, beban pokok, piutang, utang bahan, dan PPN di lapis umum; (2) biaya bersama lapis umum (SDM langsung, SDM pabrik, penyusutan
# pabrik) dibagi 60% ubin dan 40% sanitasi; (3) dua kanal luar dipakai bersama (pengiriman, komisi, piutang, CKPN per kanal di lapis umum).
# Lapis umum berangkat dari masukan PRD-01 (disalin, anggota dan besaran disesuaikan, seperti PRD-04). Pola isian dari PRD-04.
# Paket ini TIDAK punya kunci hitung tangan. Pakai: python3 -I tulis_masukan.py
import csv, os, re, sys
from fractions import Fraction as F

ASAL = '/home/claude/backtest/PRD-01/masukan'
OUT = '/home/claude/backtest/PRD-15'
MAS = OUT + '/masukan'
T = ['2027-01', '2027-02', '2027-03']
K3, E3, E2 = 'L3.PRD15.', 'L2.E3.', 'L2.E2.'

# ------------------------------------------------------------------ anggota
TB, PRY, INT = 'toko bangunan dan distributor', 'proyek dan pengembang', 'transfer ke lini sanitasi'
C = [TB, PRY, INT]                                    # lapis umum: dua kanal luar bersama + kanal transfer internal lini ubin
C3, C2 = [TB, PRY, INT], [TB, PRY]
P3 = ['ubin keramik', 'ubin granit porselen']
KRM, GRN = P3
S3 = ['giling dan spray dryer', 'press', 'glasir dan dekorasi', 'kiln', 'sortir']        # urutan hulu ke hilir
GIL, PRS, GLZ, KLN, SRT = S3
M3 = ['tanah liat', 'feldspar', 'pasir silika dan frit', 'glasir', 'tinta digital', 'kemasan dan karton ubin']
KEL3 = {'tanah liat': 'BODY', 'feldspar': 'BODY', 'pasir silika dan frit': 'BODY', 'glasir': 'GLASIR', 'tinta digital': 'GLASIR', 'kemasan dan karton ubin': 'KEMASAN'}
B3 = ['ubin grade kedua', 'afal dan pecahan']
J3 = ['gas', 'listrik']
P2 = ['kloset', 'wastafel dan perlengkapan', 'paket kloset dan ubin proyek']
KLS, WST, PKT = P2
S2 = ['slip casting', 'pengeringan dan rapikan', 'glasir sanitasi', 'pembakaran sanitasi', 'sortir sanitasi']
CST, KRG, GLS, BKR, SRS = S2
UBIN_PKT = 'ubin lantai paket proyek'                 # bahan lini sanitasi yang dibeli dari lini ubin (sisi pembeli penjualan internal)
M2 = ['slip tanah liat dan kaolin', 'feldspar dan silika sanitasi', 'glasir sanitasi', 'cetakan gips', 'kemasan sanitasi', UBIN_PKT]
KEL2 = {'slip tanah liat dan kaolin': 'SLIP', 'feldspar dan silika sanitasi': 'SLIP', 'glasir sanitasi': 'GLASIR', 'cetakan gips': 'CETAKAN', 'kemasan sanitasi': 'KEMASAN'}
J2 = ['gas', 'listrik']
G = ['SDM tidak langsung', 'staf pabrik', 'penyusutan pabrik', 'listrik pabrik', 'air dan utilitas', 'pemeliharaan mesin', 'pemeliharaan bangunan',
     'rumah tangga pabrik', 'mutu dan laboratorium', 'asuransi pabrik']                     # urutan SUSUN_g kedua engine
BASIS3 = {GIL: 'BULANAN', PRS: 'BULANAN', GLZ: 'JAM', KLN: 'BULANAN', SRT: 'BORONG'}
BASIS2 = {CST: 'BORONG', KRG: 'JAM', GLS: 'BULANAN', BKR: 'BULANAN', SRS: 'BULANAN'}
GANTI = {'mesin proses utama': 'lini press dan kiln', 'pengering baru': 'kiln sanitasi baru', 'kendaraan distribusi': 'truk pengiriman',
         'gudang barang jadi': 'gudang barang jadi sewaan'}           # anggota lapis umum PRD-01 yang dinamai ulang

# ================================================================== ENGINE E3: lini ubin (satuan m2 setara)
# Februari sepi (musim hujan, bulan pendek); Maret ramai (proyek perumahan mengejar serah terima kuartal pertama).
VOL3 = {(KRM, TB): 30000, (KRM, PRY): 12000, (GRN, TB): 7000, (GRN, PRY): 5000}
POLA = [1, .8, 1.12]
for k, v in VOL3.items(): VOL3[k] = [round(v * f, -2) for f in POLA]
VOL_PAKET = [400, 300, 480]                          # paket kloset dan ubin proyek terjual (lini sanitasi), 3 m2 ubin per paket
M2_PAKET = 3
# VOL3[(KRM, INT)] diisi sesudah blok E2: sama dengan rencana beli ubin lini sanitasi (hitung tangan di bawah)
HARGA_DASAR = {KRM: 62000, GRN: 100000}; PREMI = {KRM: 0, GRN: .15}
TRADE3 = {TB: .12, PRY: .06, INT: .2}                # program dagang; kanal transfer: harga transfer = 80% harga daftar
RETUR3 = {(KRM, TB): .01, (GRN, TB): .006, (GRN, PRY): .004}
KLAIM3 = {(GRN, PRY): .005}
PORSI_INTERNAL3 = {INT: 1}
# bahan body dan harga
KG_BODY = {KRM: 18, GRN: 22}
PORSI_BODY = {KRM: {'tanah liat': .62, 'feldspar': .24, 'pasir silika dan frit': .14}, GRN: {'tanah liat': .45, 'feldspar': .38, 'pasir silika dan frit': .17}}
PO3 = {'tanah liat': 330, 'feldspar': [900, 900, 940], 'pasir silika dan frit': 1150, 'glasir': 9000, 'tinta digital': 180000, 'kemasan dan karton ubin': 3400}
ONGKOS3 = {'tanah liat': 60, 'feldspar': 70, 'pasir silika dan frit': 60, 'glasir': 200, 'tinta digital': 0, 'kemasan dan karton ubin': 50}
POTONG3 = {'feldspar': 40, 'glasir': 300}; PORSI_POTONG3 = {'feldspar': .5, 'glasir': .6}
SUSUT_TERIMA3 = {'tanah liat': .03, 'feldspar': .01, 'pasir silika dan frit': .01}      # kadar air dan susut timbang
HARI_STOK3 = {'tanah liat': 25, 'feldspar': 30, 'pasir silika dan frit': 30, 'glasir': 20, 'tinta digital': 30, 'kemasan dan karton ubin': 15}
SELISIH3 = {'tanah liat': .01, 'feldspar': .005, 'glasir': .01, 'kemasan dan karton ubin': .005}
# rendemen dan ikutan
SUSUT_BODY = {KRM: .06, GRN: .07}                    # kadar air serbuk dan susut spray dryer
REJECT_MENTAH = {KRM: .02, GRN: .03}; PORSI_DAUR_MENTAH = {KRM: .8, GRN: .8}
REND_GLASIR = {KRM: .99, GRN: .995}                  # engine: rendemen tahap glasir dan dekorasi (tanpa baris lapis khusus)
SUSUT_BAKAR = {KRM: .015, GRN: .02}
PORSI_GRADE_B = {KRM: .05, GRN: .06}; PORSI_AFAL = {KRM: .01, GRN: .012}; REGRIND = {KRM: .01, GRN: .012}; SAMPEL = {KRM: .002, GRN: .003}
HARGA_GRADE_B, HARGA_AFAL = 32000, 1500
BIAYA_IKUT3 = {'ubin grade kedua': .05, 'afal dan pecahan': .2}
DIO_IKUTAN3 = {'ubin grade kedua': 20, 'afal dan pecahan': 10}
# resep keluar per m2 barang jadi
GLASIR_M2 = {KRM: .55, GRN: .35}; TINTA_M2 = {KRM: .008, GRN: .012}; KEMASAN_M2 = {KRM: F(100, 144), GRN: F(100, 108)}
# energi (per m2 masuk tahap)
GAS_SPRAY = {KRM: .9, GRN: 1.1}; LISTRIK_GILING = {KRM: 1.6, GRN: 2.2}; GAS_KILN = {KRM: 1.2, GRN: 1.6}
LISTRIK_LAIN3 = {PRS: {KRM: .5, GRN: .8}, GLZ: {KRM: .3, GRN: .3}, KLN: {KRM: .4, GRN: .5}}   # engine: listrik tahap lain
HENERGI3 = {'gas': 4500, 'listrik': 1450}
# kapasitas: press 2 shift dasar dengan 1 shift cadangan; kiln 3 shift
KETUKAN, KEPING, M2_KEPING = 600, 2, F(16, 100)       # ubin 40 x 40 cm, 2 keping per ketukan
HENTI_PRESS, KAP_KILN, HENTI_KILN = .08, 160, .05
JAM_PRESS = {KRM: .0054, GRN: .0074}; JAM_KILN = {KRM: .0066, GRN: .0083}; JAM_GILING = {KRM: .0035, GRN: .0042}
JAM_LAIN3 = {GLZ: {KRM: .0045, GRN: .0045}, SRT: {KRM: .0042, GRN: .005}}                     # engine: jam mesin tahap lain
LINI3 = {s: 1 for s in S3}
SHIFT3 = {GIL: 3, PRS: 2, GLZ: 2, KLN: 3, SRT: 2}; JAMSHIFT3 = {s: 8 for s in S3}
HENTI_LAIN3 = {GIL: .05, GLZ: .06, SRT: .04}; KAP_LAIN3 = {GIL: 320, GLZ: 260, SRT: 280}
SHIFT_CAD3 = {PRS: 1}; BIAYA_SHIFT3 = {PRS: 45000000}
ORANG3 = {GIL: 3, PRS: 2, GLZ: 3, KLN: 2, SRT: 4}
HC_HARIAN3 = 6; BORONG3 = {SRT: 450}
JO3 = {KRM: [.0012, .0010, .0018, .0008, .0030], GRN: [.0014, .0012, .0020, .0010, .0036]}
KAP_NORMAL3 = .85
DIO_JADI3 = {KRM: 20, GRN: 20}; HARI_WIP3 = {KRM: 1, GRN: F(3, 2)}; LUAS3 = {KRM: 4000, GRN: 2500}
POOL3_DASAR = {'LISTRIK': 48000000, 'AIR': 14000000, 'PEML_MESIN': 36000000, 'PEML_BANG': 8000000, 'RT_PABRIK': 7000000, 'MUTU': 14000000, 'ASURANSI_PABRIK': 9000000}
POOL3_TARIF = {'LISTRIK': 15000, 'AIR': 3000, 'PEML_MESIN': 20000}       # per jam mesin
POOL3_VAR = {'SDM tidak langsung': .2, 'listrik pabrik': .5, 'air dan utilitas': .5, 'pemeliharaan mesin': .4, 'mutu dan laboratorium': .2}
PORSI_BERSAMA3 = .6

# ================================================================== ENGINE E2: lini sanitasi (satuan buah)
VOL2 = {(KLS, TB): 1400, (KLS, PRY): 700, (WST, TB): 1200, (WST, PRY): 500}
for k, v in VOL2.items(): VOL2[k] = [round(v * f, -1) for f in POLA]
VOL2[(PKT, PRY)] = VOL_PAKET
HARGA2 = {KLS: {TB: 620000, PRY: 590000}, WST: {TB: 280000, PRY: 265000}, PKT: {PRY: 900000}}
TRADE2 = {TB: .1, PRY: .05}
RETUR2 = {(KLS, TB): .008, (WST, TB): .01}
KLAIM2 = {(KLS, PRY): .004, (PKT, PRY): .004}
# bahan: harga landed
PO2 = {'slip tanah liat dan kaolin': [850, 850, 880], 'feldspar dan silika sanitasi': 1600, 'glasir sanitasi': 15000, 'cetakan gips': 1500000,
       'kemasan sanitasi': 22000}
ONGKOS2 = {'slip tanah liat dan kaolin': 50, 'feldspar dan silika sanitasi': 80, 'glasir sanitasi': 250, 'cetakan gips': 0, 'kemasan sanitasi': 500}
POTONG2 = {'glasir sanitasi': 600}; PORSI_POTONG2 = {'glasir sanitasi': .5}
SUSUT_TERIMA2 = {'slip tanah liat dan kaolin': .02, 'feldspar dan silika sanitasi': .01}
HARI_STOK2 = {'slip tanah liat dan kaolin': 25, 'feldspar dan silika sanitasi': 30, 'glasir sanitasi': 20, 'cetakan gips': 30, 'kemasan sanitasi': 15, UBIN_PKT: 10}
SELISIH2 = {'slip tanah liat dan kaolin': .01, 'glasir sanitasi': .015, UBIN_PKT: .01}
# resep per unit masuk
BERAT_SLIP = {KLS: 24, WST: 10, PKT: 24}
PORSI_SLIP = {p: {'slip tanah liat dan kaolin': .72, 'feldspar dan silika sanitasi': .28} for p in P2}
UMUR_TUANG = {KLS: 90, WST: 110, PKT: 90}
GLASIR_UNIT = {KLS: 1.3, WST: .6, PKT: 1.3}; KEMASAN_UNIT2 = {KLS: 1, WST: 1, PKT: 1}
RESEP_UBIN = {PKT: M2_PAKET}                          # engine: ubin per paket baik (basis pakai BAGUS)
# reject per tahap, daur slip, grade kedua
TUANG_REJECT = {KLS: .04, WST: .03, PKT: .04}; RETAK_KERING = {KLS: .05, WST: .03, PKT: .05}
REJECT_GLASIR2 = {KLS: .02, WST: .015, PKT: .02}; REJECT_BAKAR2 = {KLS: .06, WST: .04, PKT: .06}; REJECT_SORTIR2 = {KLS: .03, WST: .02, PKT: .02}
DAUR_SLIP = {KLS: .06, WST: .045, PKT: .06}
GRADE_B2 = {KLS: .35, WST: .3, PKT: .35}; NRV_B2 = {KLS: 380000, WST: 140000, PKT: 380000}
# energi per unit keluar tahap
GAS_SAN = {KLS: 7.5, WST: 3.5, PKT: 7.5}; LISTRIK_SLIP = {KLS: 2.5, WST: 1.2, PKT: 2.5}
GAS_KERING = {KLS: 1.2, WST: .6, PKT: 1.2}            # engine: gas ruang pengering
HENERGI2 = {'gas': 4500, 'listrik': 1450}
# kapasitas: tuang per cetakan per hari, cetakan aktif; kiln sanitasi dengan shift cadangan
TUANG_HARI, CETAKAN = 1, 280
KAP_KILN2, HENTI_KILN2 = 9.5, .05
JAM_KILN2 = {KLS: .118, WST: .083, PKT: .118}
JAM_LAIN2 = {CST: {KLS: .065, WST: .043, PKT: .065}, KRG: {KLS: .058, WST: .043, PKT: .058}, GLS: {KLS: .072, WST: .05, PKT: .072},
             SRS: {KLS: .06, WST: .04, PKT: .065}}
LINI2 = {CST: 1, KRG: 1, GLS: 1, BKR: 1, SRS: 1}
SHIFT2 = {CST: 2, KRG: 2, GLS: 2, BKR: 3, SRS: 1}; JAMSHIFT2 = {s: 8 for s in S2}
HENTI_LAIN2 = {CST: .05, KRG: .03, GLS: .05, SRS: .03}; KAP_LAIN2 = {KRG: 20, GLS: 16, SRS: 18}
SHIFT_CAD2 = {SRS: 1}; BIAYA_SHIFT2 = {SRS: 25000000}
ORANG2 = {CST: 9, KRG: 3, GLS: 4, BKR: 2, SRS: 5}
HC_HARIAN2 = 6; BORONG2 = {CST: 9000}
JO2 = {KLS: [.03, .012, .015, .006, .012], WST: [.02, .008, .01, .005, .009], PKT: [.03, .012, .015, .006, .014]}
KAP_NORMAL2 = .8
DIO_JADI2 = {KLS: 20, WST: 20, PKT: 10}; HARI_WIP2 = {KLS: 4, WST: 3, PKT: 4}; LUAS2 = {KLS: 1500, WST: 900, PKT: 400}
POOL2_DASAR = {'LISTRIK': 22000000, 'AIR': 10000000, 'PEML_MESIN': 15000000, 'PEML_BANG': 6000000, 'RT_PABRIK': 5000000, 'MUTU': 10000000, 'ASURANSI_PABRIK': 5500000}
POOL2_TARIF = {'LISTRIK': 9000, 'AIR': 2500, 'PEML_MESIN': 8000}
POOL2_VAR = {'SDM tidak langsung': .15, 'listrik pabrik': .5, 'air dan utilitas': .5, 'pemeliharaan mesin': .35, 'mutu dan laboratorium': .2}
PORSI_BERSAMA2 = .4

# ------------------------------------------------------------------ penjualan internal = rencana beli ubin lini sanitasi
# Hitung tangan (tanpa mesin) dari rencana paket: produksi paket = jual + stok target (jual bulan depan x hari stok / hari kalender) - stok lalu;
# pakai ubin = produksi paket x 3 m2 x (1 + selisih pakai); beli ubin = pakai + stok target ubin (pakai bulan depan x hari stok / hari kalender)
# - stok lalu. Bulan terakhir memakai bulan itu sendiri sebagai bulan depan. Volume transfer lini ubin = beli ubin lini sanitasi.
HARI_KAL = [31, 28, 31]
def rencana_beli_ubin(jual, stok_jadi0, stok_ubin0, dio_jadi, hari_stok, m2, selisih):
    jual = [F(v) for v in jual] + [F(jual[-1])]
    prod, sj = [], F(stok_jadi0)
    for t in range(3):
        tgt = jual[t + 1] * dio_jadi / HARI_KAL[t]
        v = max(F(0), jual[t] + tgt - sj); prod.append(v); sj = sj + v - jual[t]
    pakai = [v * m2 * (1 + F(str(selisih))) for v in prod] + [None]
    pakai[3] = pakai[2]
    beli, su = [], F(stok_ubin0)
    for t in range(3):
        b = max(F(0), pakai[t] + pakai[t + 1] * hari_stok / HARI_KAL[t] - su); beli.append(b); su = su + b - pakai[t]
    return beli

# ------------------------------------------------------------------ lapis umum: penyesuaian terhadap PRD-01
L1_UBAH = {
 ('L1.9.TARIF_JAM_HARIAN', ''): 24000,
 ('L1.9.HC_DASAR', 'k=LANGSUNG'): 70, ('L1.9.GAJI_POKOK', 'k=LANGSUNG'): 4300000, ('L1.9.TUNJANGAN', 'k=LANGSUNG'): 400000,
 ('L1.9.HC_DASAR', 'k=TIDAK_LANGSUNG'): 16, ('L1.9.GAJI_POKOK', 'k=TIDAK_LANGSUNG'): 4100000,
 ('L1.9.HC_DASAR', 'k=STAF_PABRIK'): 10, ('L1.9.HC_DASAR', 'k=JUAL'): 20, ('L1.9.HC_DASAR', 'k=UMUM'): 14,
 ('L1.9.IMBALAN_KERJA', ''): 12000000, ('L1.9.BAYAR_PESANGON', ''): 15000000,
 ('L1.8.PROMOSI_DASAR', ''): 220000000,
 ('L1.10.SEWA_KANTOR_DASAR', 'd=keuangan dan umum'): 25000000, ('L1.10.PROFESIONAL_DASAR', 'd=keuangan dan umum'): 40000000,
 ('L1.10.ATK_DASAR', 'd=keuangan dan umum'): 4000000,
 ('L1.11.UMUR', 'a=lini press dan kiln'): 180, ('L1.11.HARGA_AWAL', 'a=lini press dan kiln'): 16000000000,
 ('L1.11.AKUM_AWAL', 'a=lini press dan kiln'): 5300000000, ('L1.11.TGL', 'a=lini press dan kiln'): '2021-01',
 ('L1.11.UMUR', 'a=kiln sanitasi baru'): 120, ('L1.11.NILAI_SISA', 'a=kiln sanitasi baru'): 100000000,
 ('L1.11.NILAI_SISA', 'a=truk pengiriman'): 150000000, ('L1.11.HARGA_AWAL', 'a=truk pengiriman'): 900000000,
 ('L1.11.AKUM_AWAL', 'a=truk pengiriman'): 360000000,
 ('L1.11.HARGA_AWAL', 'a=peralatan kantor'): 90000000, ('L1.11.AKUM_AWAL', 'a=peralatan kantor'): 45000000,
 ('L1.11.HASIL_JUAL', 'a=truk pengiriman'): 520000000,
 ('L1.12.BAYAR_SEWA', 'l=gudang barang jadi sewaan'): 45000000, ('L1.12.PREPAID_BAYAR', ''): 48000000,
 ('L1.12.ANGSURAN', 'f=kredit investasi'): 110000000, ('L1.12.PLAFON', 'f=rekening koran'): 3000000000, ('L1.12.KAS_MIN', ''): 1200000000,
 ('L1.13.PPH25', ''): 110000000, ('L1.13.KOREKSI', ''): 8000000, ('L1.15.PDPT_BUNGA', ''): 1500000, ('L1.15.LAIN_LAIN', ''): 4000000,
 ('L1.13.DIVIDEN', ''): 600000000,
}
L1_CAPEX = {'2027-01': 700000000, '2027-02': 450000000}          # kiln sanitasi baru
KANAL_L1 = {  # per kanal: kirim per unit terjual, komisi, listing per bulan, CKPN, DSO, porsi kena PPN
 TB: (1800, .015, 20000000, .015, 40, 1), PRY: (2500, 0, 0, .02, 45, 1), INT: (0, 0, 0, 0, 0, 1)}

# ------------------------------------------------------------------ saldo pembuka 31 Des 2026
STOK3 = {'tanah liat': (950000, 950000 * 400), 'feldspar': (330000, 330000 * 950), 'pasir silika dan frit': (190000, 190000 * 1230),
         'glasir': (26000, 26000 * 8950), 'tinta digital': (550, 550 * 180000), 'kemasan dan karton ubin': (24000, 24000 * 3450)}
WIP3 = {KRM: 55000000, GRN: 30000000}
FG3 = {KRM: (32400, 32400 * 45000), GRN: (9000, 9000 * 70000)}
IK3 = {'ubin grade kedua': (2500, 2500 * 30000), 'afal dan pecahan': (300, 300 * 1200)}
STOK2 = {'slip tanah liat dan kaolin': (60000, 60000 * 915), 'feldspar dan silika sanitasi': (24000, 24000 * 1700), 'glasir sanitasi': (3000, 3000 * 15000),
         'cetakan gips': (45, 45 * 1500000), 'kemasan sanitasi': (1600, 1600 * 22500), UBIN_PKT: (400, 400 * 49600)}
WIP2 = {KLS: 95000000, WST: 22000000, PKT: 18000000}
FG2 = {KLS: (1600, 1600 * 330000), WST: (1250, 1250 * 140000), PKT: (150, 150 * 480000)}
PIUTANG0 = {TB: 4300000000, PRY: 3400000000, INT: 0}
O = dict(kas=1900000000, prepaid=24000000, akrual=160000000, utang_bahan=1000000000, utang_lain=950000000, imbalan=620000000, ppn=250000000,
         modal=8000000000, ki=6000000000, rk=600000000,
         gaji={'LANGSUNG': 75000000, 'TIDAK_LANGSUNG': 13000000, 'STAF_PABRIK': 16000000, 'JUAL': 13000000, 'UMUM': 17000000},
         bpjs={'LANGSUNG': 6500000, 'TIDAK_LANGSUNG': 2500000, 'STAF_PABRIK': 2600000, 'JUAL': 2600000, 'UMUM': 3200000},
         thr={'LANGSUNG': 160000000, 'TIDAK_LANGSUNG': 45000000, 'STAF_PABRIK': 60000000, 'JUAL': 52000000, 'UMUM': 70000000})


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
VOL3[(KRM, INT)] = rencana_beli_ubin(VOL_PAKET, FG2[PKT][0], STOK2[UBIN_PKT][0], DIO_JADI2[PKT], HARI_STOK2[UBIN_PKT], M2_PAKET, SELISIH2[UBIN_PKT])
W(MAS + '/periode.csv', ['periode', 'hari_kalender', 'status'], [r.values() for r in csv.DictReader(open(ASAL + '/periode.csv'))])

ang = [['c', 'L1', c, ''] for c in C]                 # kanal lapis umum = gabungan kanal kedua engine
for e, P, CC, S, M, J, BAS, KEL in (('E3', P3, C3, S3, M3, J3, BASIS3, KEL3), ('E2', P2, C2, S2, M2, J2, BASIS2, KEL2)):
    ang += [['p', e, p, ''] for p in P] + [['c', e, c, ''] for c in CC] + [['s', e, s, f'L2.{e}.BASIS_UPAH={BAS[s]}'] for s in S]
    ang += [['m', e, m, f'{K3}KELOMPOK_BAHAN_{e}={KEL[m]}' if m in KEL else ''] for m in M] + [['j', e, j, ''] for j in J] + [['g', e, g, ''] for g in G]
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
for t, v in L1_CAPEX.items(): add('L1.11.CAPEX', 'a=kiln sanitasi baru', t, v)
for c, (kirim, kom, lst, ck, dso, ppn) in KANAL_L1.items():
    if kirim: add('L1.8.KIRIM_UNIT', ix(c=c), '*', kirim)
    if kom: add('L1.8.KOMISI_PCT', ix(c=c), '*', kom)
    if lst:
        for t in T: add('L1.8.LISTING', ix(c=c), t, lst)
    if ck: add('L1.14.CKPN_PCT', ix(c=c), '*', ck)
    if dso: add('L1.14.DSO', ix(c=c), '*', dso)
    add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', ppn)

# ---------- E3 dan lapis khususnya: isi pada lapis paling khusus
for (p, c), vs in VOL3.items():
    for t, v in zip(T, vs): add(E3 + 'VOL_JUAL', ix(p=p, c=c), t, v)
for (p, c), v in KLAIM3.items(): add(E3 + 'KLAIM_PCT', ix(p=p, c=c), '*', v)
for c, v in TRADE3.items(): add(K3 + 'TRADE_E3', ix(c=c), '*', v)
for (p, c), v in RETUR3.items(): add(K3 + 'RETUR_E3', ix(p=p, c=c), '*', v)
for c, v in PORSI_INTERNAL3.items(): add(E3 + 'PORSI_INTERNAL', ix(c=c), '*', v)
for m in M3:
    addt(K3 + 'HARGA_PO_E3', ix(m=m), PO3[m]); add(K3 + 'ONGKOS_E3', ix(m=m), '*', ONGKOS3[m])
    if m in POTONG3: add(K3 + 'POTONGAN_E3', ix(m=m), '*', POTONG3[m]); add(K3 + 'PORSI_POTONG_E3', ix(m=m), '*', PORSI_POTONG3[m])
    if m in SUSUT_TERIMA3: add(K3 + 'SUSUT_TERIMA_E3', ix(m=m), '*', SUSUT_TERIMA3[m])
    add(K3 + 'HARI_STOK_E3', ix(m=m), '*', HARI_STOK3[m]); add(K3 + 'KELOMPOK_BAHAN_E3', ix(m=m), '*', KEL3[m])
    if m in SELISIH3: add(E3 + 'SELISIH_PAKAI', ix(m=m), '*', SELISIH3[m])
for p in P3:
    for nm, d in (('KG_BODY_M2', KG_BODY), ('GAS_SPRAY', GAS_SPRAY), ('LISTRIK_GILING', LISTRIK_GILING), ('SUSUT_BODY', SUSUT_BODY), ('JAM_GILING', JAM_GILING),
                  ('JAM_PRESS', JAM_PRESS), ('REJECT_MENTAH', REJECT_MENTAH), ('PORSI_DAUR_MENTAH', PORSI_DAUR_MENTAH), ('GLASIR_M2', GLASIR_M2),
                  ('TINTA_M2', TINTA_M2), ('KEMASAN_M2', KEMASAN_M2), ('HARGA_DASAR_SERI', HARGA_DASAR), ('PREMIUM_SERI', PREMI), ('GAS_KILN', GAS_KILN),
                  ('JAM_KILN', JAM_KILN), ('SUSUT_BAKAR', SUSUT_BAKAR), ('PORSI_GRADE_B', PORSI_GRADE_B), ('PORSI_AFAL', PORSI_AFAL), ('REGRIND_RATE', REGRIND),
                  ('SAMPEL_UJI', SAMPEL)):
        if d[p] or nm == 'PREMIUM_SERI': add(K3 + nm, ix(p=p), '*', d[p])
    for m, v in PORSI_BODY[p].items(): add(K3 + 'PORSI_BODY', ix(p=p, m=m), '*', v)
    for s, v in zip(S3, JO3[p]): add(K3 + 'JAM_ORANG_E3', ix(p=p, s=s), '*', v)
    for s, d in JAM_LAIN3.items(): add(E3 + 'JAM_MESIN_UNIT', ix(p=p, s=s), '*', d[p])
    for s, d in LISTRIK_LAIN3.items(): add(E3 + 'ENERGI_UNIT', ix(p=p, s=s, j='listrik'), '*', d[p])
    add(E3 + 'REND_PCT', ix(p=p, s=GLZ), '*', REND_GLASIR[p])
    add(E3 + 'DIO_JADI', ix(p=p), '*', DIO_JADI3[p]); add(E3 + 'HARI_WIP', ix(p=p), '*', HARI_WIP3[p]); add(E3 + 'LUAS_PRODUK', ix(p=p), '*', LUAS3[p])
add(K3 + 'KETUKAN_JAM', '', '*', KETUKAN); add(K3 + 'KEPING_KETUKAN', '', '*', KEPING); add(K3 + 'M2_KEPING', '', '*', M2_KEPING)
add(K3 + 'HENTI_PRESS', '', '*', HENTI_PRESS); add(K3 + 'KAP_KILN', '', '*', KAP_KILN); add(K3 + 'HENTI_KILN', '', '*', HENTI_KILN)
add(K3 + 'HARGA_GRADE_B', '', '*', HARGA_GRADE_B); add(K3 + 'HARGA_AFAL', '', '*', HARGA_AFAL)
for b, v in BIAYA_IKUT3.items(): add(K3 + 'BIAYA_IKUT_E3', ix(b=b), '*', v)
for b, v in DIO_IKUTAN3.items(): add(E3 + 'DIO_IKUTAN', ix(b=b), '*', v)
for j, v in HENERGI3.items(): add(K3 + 'HARGA_ENERGI_E3', ix(j=j), '*', v)
add(K3 + 'KAP_NORMAL_E3', '', '*', KAP_NORMAL3)
for s in S3:
    add(E3 + 'LINI', ix(s=s), '*', LINI3[s]); add(E3 + 'SHIFT', ix(s=s), '*', SHIFT3[s]); add(E3 + 'JAM_SHIFT', ix(s=s), '*', JAMSHIFT3[s])
    add(E3 + 'BASIS_UPAH', ix(s=s), '*', BASIS3[s]); add(E3 + 'ORANG_PER_LINI', ix(s=s), '*', ORANG3[s])
    if s in HENTI_LAIN3: add(E3 + 'HENTI_PCT', ix(s=s), '*', HENTI_LAIN3[s])
    if s in KAP_LAIN3: add(E3 + 'KAP_JAM', ix(s=s), '*', KAP_LAIN3[s])
for s, v in SHIFT_CAD3.items(): add(E3 + 'SHIFT_CADANGAN', ix(s=s), '*', v)
for s, v in BIAYA_SHIFT3.items(): add(E3 + 'BIAYA_SHIFT_DASAR', ix(s=s), '*', v)
add(E3 + 'HC_HARIAN', '', '*', HC_HARIAN3)
for s, v in BORONG3.items(): add(E3 + 'TARIF_BORONG', ix(s=s), '*', v)
add(K3 + 'PORSI_BERSAMA_E3', '', '*', PORSI_BERSAMA3)
for g, v in POOL3_DASAR.items(): add(E3 + f'POOL_{g}_DASAR', '', '*', v)
for g, v in POOL3_TARIF.items(): add(E3 + f'POOL_{g}_TARIF', '', '*', v)
for g, v in POOL3_VAR.items(): add(E3 + 'POOL_VAR_PCT', ix(g=g), '*', v)

# ---------- E2 dan lapis khususnya
HARGA_TRANSFER = F(HARGA_DASAR[KRM]) * (1 + F(str(PREMI[KRM]))) * (1 - F(str(TRADE3[INT])))   # harga beli ubin = harga jual transfer lini ubin
PO2[UBIN_PKT] = HARGA_TRANSFER; ONGKOS2[UBIN_PKT] = 0
for (p, c), vs in VOL2.items():
    for t, v in zip(T, vs): add(E2 + 'VOL_JUAL', ix(p=p, c=c), t, v)
    add(E2 + 'HARGA', ix(p=p, c=c), '*', HARGA2[p][c])
for (p, c), v in KLAIM2.items(): add(E2 + 'KLAIM_PCT', ix(p=p, c=c), '*', v)
for c, v in TRADE2.items(): add(K3 + 'TRADE_E2', ix(c=c), '*', v)
for (p, c), v in RETUR2.items(): add(K3 + 'RETUR_E2', ix(p=p, c=c), '*', v)
for m in M2:
    addt(K3 + 'HARGA_PO_E2', ix(m=m), PO2[m]); add(K3 + 'ONGKOS_E2', ix(m=m), '*', ONGKOS2[m])
    if m in POTONG2: add(K3 + 'POTONGAN_E2', ix(m=m), '*', POTONG2[m]); add(K3 + 'PORSI_POTONG_E2', ix(m=m), '*', PORSI_POTONG2[m])
    if m in SUSUT_TERIMA2: add(K3 + 'SUSUT_TERIMA_E2', ix(m=m), '*', SUSUT_TERIMA2[m])
    add(K3 + 'HARI_STOK_E2', ix(m=m), '*', HARI_STOK2[m])
    if m in KEL2: add(K3 + 'KELOMPOK_BAHAN_E2', ix(m=m), '*', KEL2[m])
    if m in SELISIH2: add(E2 + 'SELISIH_PAKAI', ix(m=m), '*', SELISIH2[m])
add(E2 + 'BASIS_PAKAI', ix(m=UBIN_PKT), '*', 'BAGUS')
for p in P2:
    for nm, d in (('BERAT_SLIP', BERAT_SLIP), ('UMUR_TUANG', UMUR_TUANG), ('GLASIR_UNIT', GLASIR_UNIT), ('KEMASAN_UNIT_E2', KEMASAN_UNIT2),
                  ('TUANG_REJECT', TUANG_REJECT), ('RETAK_KERING', RETAK_KERING), ('REJECT_GLASIR_E2', REJECT_GLASIR2), ('REJECT_BAKAR_E2', REJECT_BAKAR2),
                  ('REJECT_SORTIR_E2', REJECT_SORTIR2), ('DAUR_SLIP', DAUR_SLIP), ('GRADE_B_E2', GRADE_B2), ('NRV_B_E2', NRV_B2), ('GAS_SAN', GAS_SAN),
                  ('LISTRIK_SLIP', LISTRIK_SLIP), ('JAM_KILN_E2', JAM_KILN2)):
        add(K3 + nm, ix(p=p), '*', d[p])
    for m, v in PORSI_SLIP[p].items(): add(K3 + 'PORSI_SLIP', ix(p=p, m=m), '*', v)
    if p in RESEP_UBIN: add(E2 + 'RESEP', ix(p=p, m=UBIN_PKT), '*', RESEP_UBIN[p])
    for s, v in zip(S2, JO2[p]): add(K3 + 'JAM_ORANG_E2', ix(p=p, s=s), '*', v)
    for s, d in JAM_LAIN2.items(): add(E2 + 'JAM_MESIN_UNIT', ix(p=p, s=s), '*', d[p])
    add(E2 + 'ENERGI_UNIT', ix(p=p, s=KRG, j='gas'), '*', GAS_KERING[p])
    add(E2 + 'DIO_JADI', ix(p=p), '*', DIO_JADI2[p]); add(E2 + 'HARI_WIP', ix(p=p), '*', HARI_WIP2[p]); add(E2 + 'LUAS_PRODUK', ix(p=p), '*', LUAS2[p])
add(K3 + 'TUANG_CETAKAN_HARI', '', '*', TUANG_HARI); add(K3 + 'CETAKAN_AKTIF', '', '*', CETAKAN)
add(K3 + 'KAP_KILN_E2', '', '*', KAP_KILN2); add(K3 + 'HENTI_KILN_E2', '', '*', HENTI_KILN2)
for j, v in HENERGI2.items(): add(K3 + 'HARGA_ENERGI_E2', ix(j=j), '*', v)
add(K3 + 'KAP_NORMAL_E2', '', '*', KAP_NORMAL2)
for s in S2:
    add(E2 + 'LINI', ix(s=s), '*', LINI2[s]); add(E2 + 'SHIFT', ix(s=s), '*', SHIFT2[s]); add(E2 + 'JAM_SHIFT', ix(s=s), '*', JAMSHIFT2[s])
    add(E2 + 'BASIS_UPAH', ix(s=s), '*', BASIS2[s]); add(E2 + 'ORANG_PER_LINI', ix(s=s), '*', ORANG2[s])
    if s in HENTI_LAIN2: add(E2 + 'HENTI_PCT', ix(s=s), '*', HENTI_LAIN2[s])
    if s in KAP_LAIN2: add(E2 + 'KAP_JAM', ix(s=s), '*', KAP_LAIN2[s])
for s, v in SHIFT_CAD2.items(): add(E2 + 'SHIFT_CADANGAN', ix(s=s), '*', v)
for s, v in BIAYA_SHIFT2.items(): add(E2 + 'BIAYA_SHIFT_DASAR', ix(s=s), '*', v)
add(E2 + 'HC_HARIAN', '', '*', HC_HARIAN2)
for s, v in BORONG2.items(): add(E2 + 'TARIF_BORONG', ix(s=s), '*', v)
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
sa('L1.12.ROU', ix(l='gudang barang jadi sewaan'), 0); sa('L1.12.LIAB_SEWA', ix(l='gudang barang jadi sewaan'), 0)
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
reg = list(csv.DictReader(open(OUT + '/paket/registry-L3-PRD-15.csv', encoding='utf-8')))
isi_engine = {(i, x) for i, x, _, _ in IS if i.startswith('L2.E')}
for r in reg:
    if r['tipe'] == 'DIMENSI' or not r['masuk_ke']: continue
    mm = re.match(r'(L2\.E\d+\.\w+)(?:\[(.*)\])?', r['masuk_ke']); tid, sel = mm.group(1), mm.group(2) or ''
    tetap = dict(kv.split('=', 1) for kv in sel.split(',') if '=' in kv and ':' not in kv)
    saring = ':' in sel
    for i, x in isi_engine:
        if i != tid: continue
        dx = dict(kv.split('=', 1) for kv in x.split('|') if kv)
        if saring:      # [p,m: KELOMPOK=SLIP]: hanya anggota berkelompok itu yang diisi lapis 3
            at, nil = sel.split(':', 1)[1].split('=')
            kel = KEL3 if 'E3' in at else KEL2
            assert kel.get(dx.get('m')) != nil.strip(), ('isi di lapis 3', i, x, r['id'])
        else:
            assert not all(dx.get(k) == v for k, v in tetap.items()), ('isi di lapis 3', i, x, r['id'])
print('isian', len(IS), '| saldo_awal', len(SA), '| tb_awal', len(TB0), 'jumlah', sum(F(v) for _, v in TB0), '| saldo laba pembuka', num(laba))
print('harga transfer ubin per m2', num(HARGA_TRANSFER))
