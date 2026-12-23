# Menulis masukan REKAAN PRD-65 (pabrik minuman beralkohol rekaan: bir, anggur, spirit; cukai dan kemasan beredar), tiga bulan BP Jan-Mar 2027.
# Lapis umum berangkat dari masukan PRD-01 (disalin, anggota dan besaran disesuaikan); isian engine E3 dan lapis khusus ditulis baru.
# Semua angka REKAAN, termasuk tarif cukai (ilustrasi, bukan tarif berlaku). Paket ini TIDAK punya kunci hitung tangan.
# Pakai: python3 -I tulis_masukan.py
import csv, os, re
from fractions import Fraction as F

ASAL = '/home/claude/backtest/PRD-01/masukan'
OUT = '/home/claude/backtest/PRD-65'
MAS = OUT + '/masukan'
T = ['2027-01', '2027-02', '2027-03']
K3, E = 'L3.PRD65.', 'L2.E3.'

# ------------------------------------------------------------------ anggota (urutan sama dengan catatan baris DIMENSI registry)
BIR, ANG, SPI = P = ['bir dan malt', 'anggur', 'spirit dan minuman campuran']
DIST, ECER = C = ['distributor berizin', 'pengecer berizin']
FER, MAT, BOT = S = ['fermentasi dan distilasi', 'pematangan', 'pembotolan dan pita']
MOL, MALT, BUAH, RAGI, TUTUP = M = ['molase dan gula', 'malt dan biji-bijian', 'buah dan anggur', 'ragi dan bahan pembantu', 'tutup dan label']
AMPAS, CO2 = B = ['ampas dan ragi bekas', 'karbon dioksida']
UAP, LIS = J = ['uap proses', 'listrik proses']
BTL, KRAT, KEG = Q = ['botol beredar', 'krat', 'keg']
BASIS = {FER: 'BULANAN', MAT: 'BULANAN', BOT: 'JAM'}
GANTI = {'mesin proses utama': 'tangki fermentasi dan distilasi', 'pengering baru': 'lini pembotolan baru', 'kendaraan distribusi': 'truk distribusi',
         'gudang barang jadi': 'gudang barang jadi sewaan'}

# ------------------------------------------------------------------ penjualan (botol; Februari pendek, Maret ramai)
VOL = {(BIR, DIST): [150000, 135000, 170000], (BIR, ECER): [40000, 36000, 46000],
       (ANG, DIST): [8000, 7000, 9000], (ANG, ECER): [4000, 3500, 4500],
       (SPI, DIST): [15000, 13500, 17000], (SPI, ECER): [6000, 5500, 7000]}
HARGA = {(BIR, DIST): 20000, (BIR, ECER): 21500,
         (ANG, DIST): [80000, 56000, 80000], (ANG, ECER): [86000, 60000, 86000],   # Februari: cuci gudang anggur
         (SPI, DIST): 150000, (SPI, ECER): 158000}
DISKON = {DIST: .03, ECER: .01}
RETUR = {(BIR, DIST): .004, (BIR, ECER): .006, (ANG, ECER): .003, (SPI, ECER): .002}

# ------------------------------------------------------------------ resep dan rendemen
ISI = {BIR: .62, ANG: .75, SPI: .7}
YIELD = {BIR: 6, ANG: .7, SPI: .55}                      # liter cairan per kg bahan
KOMP_MOL = {BIR: .15, ANG: .05, SPI: .85}
KOMP_MALT = {BIR: .85, SPI: .15}                          # anggur tanpa malt; porsi buah = sisanya
RAGI_BTL = {BIR: .002, ANG: .0015, SPI: .003}             # kg per botol setara masuk
TUTUP_BTL = {BIR: 1, ANG: 3, SPI: 3}                      # set per botol jadi
REND_FER = {BIR: .88, ANG: .86, SPI: .85}
SUSUT_UAP = {BIR: .01, ANG: .02, SPI: .03}
YIELD_BTL = {BIR: .98, ANG: .985, SPI: .99}
KOEF_AMPAS = {BIR: .06, ANG: .08, SPI: .1}
KOEF_CO2 = {BIR: .03, ANG: .02, SPI: .02}
H_AMPAS, H_CO2 = 150, 250                                 # Rp per satuan setara botol
SELISIH = {MOL: .005, MALT: .01, BUAH: .02, TUTUP: .005}
H_IMPOR = {MALT: .8, RAGI: 9}                             # USD per kg
H_LOKAL = {MOL: 4500, BUAH: 12000, TUTUP: [700, 700, 720]}
BEA = {MALT: .1, RAGI: .12}
DIOB = {MOL: 30, MALT: 45, BUAH: 20, RAGI: 60, TUTUP: 30}
KURS = [16200, 16350, 16100]
KURS_CATAT = 16000

# ------------------------------------------------------------------ stok
HARI_PROSES = {BIR: 10, ANG: 14, SPI: 5}
HARI_MATANG = {BIR: 14, ANG: 30, SPI: 30}          # pematangan dipendekkan: lihat CATATAN-PAKET (WIP berumur panjang)
HARI_SIAP = {BIR: 2, ANG: 5, SPI: 5}
HARI_JADI = {BIR: 12, ANG: 30, SPI: 25}
AFKIR = {BIR: .005, ANG: .002}

# ------------------------------------------------------------------ kapasitas (stasiun penentu: pembotolan)
JAM_SHIFT = {FER: 8, MAT: 8, BOT: 8}
SHIFT = {FER: 3, MAT: 3, BOT: 1}
LINI = {FER: 2, MAT: 4, BOT: 1}
HENTI = {FER: .05, MAT: .03, BOT: .08}
JMU = {(BIR, FER): .0004, (ANG, FER): .0008, (SPI, FER): .0025,
       (BIR, MAT): .0002, (ANG, MAT): .0004, (SPI, MAT): .0006,
       (BIR, BOT): 1 / F(1700), (ANG, BOT): 1 / F(800), (SPI, BOT): 1 / F(800)}
JOU = {(BIR, FER): .001, (ANG, FER): .002, (SPI, FER): .003,
       (BIR, MAT): .0005, (ANG, MAT): .001, (SPI, MAT): .001,
       (BIR, BOT): .004, (ANG, BOT): .0086, (SPI, BOT): .0086}
ORANG = {FER: 2, MAT: 1, BOT: 7}
HC_HARIAN = 10
KAPN = .85
TARIF_JAM = 22000

# ------------------------------------------------------------------ energi (kg uap dan kWh per botol setara masuk stasiun)
UAP_BTL = {(BIR, FER): .8, (ANG, FER): .3, (SPI, FER): 3, (BIR, BOT): .3, (ANG, BOT): .1, (SPI, BOT): .1}
LIS_BTL = {(BIR, FER): .05, (ANG, FER): .05, (SPI, FER): .1, (BIR, MAT): .04, (ANG, MAT): .06, (SPI, MAT): .01,
           (BIR, BOT): .02, (ANG, BOT): .02, (SPI, BOT): .02}
H_UAP, H_LIS = 450, [1450, 1450, 1500]

# ------------------------------------------------------------------ overhead pabrik
PEML_TANGKI, MUTU = 45000000, 25000000
POOL_DASAR = {'LISTRIK': 30000000, 'AIR': 15000000, 'PEML_BANG': 8000000, 'RT_PABRIK': 6000000, 'ASURANSI_PABRIK': 10000000}
POOL_TARIF = {'LISTRIK': 40000, 'AIR': 15000, 'PEML_MESIN': 25000}      # per jam mesin
POOL_VAR = {'SDM tidak langsung': .2, 'listrik pabrik': .6, 'air dan utilitas': .5, 'pemeliharaan mesin': .4, 'mutu dan sanitasi': .3}
BIAYA_IKUTAN, DIO_IKUTAN = .1, 5
LUAS = {BIR: 1200, ANG: 500, SPI: 800}             # m2 lantai produksi per produk (dasar alokasi pemeliharaan bangunan)

# ------------------------------------------------------------------ cukai (tarif REKAAN per liter, bukan tarif berlaku)
TARIF_LITER = {BIR: 15000, ANG: 35000, SPI: 140000}
LUNAS_KELUAR = {BIR: 1}            # bir: seluruhnya dilunasi saat keluar pabrik, tanpa pita (PITA_RATA kini dijaga, BP-SKEMA §13; dulu 0,6 sebagai pengganjal)
PITA_RUSAK = {ANG: .005, SPI: .003}   # hanya produk berpita
HARI_PITA = {ANG: 30, SPI: 30}
TUNDA = {BIR: 1, ANG: .8, SPI: .8}
HARI_TUNDA = {BIR: 30, ANG: 60, SPI: 60}
JAMINAN_PCT = .012
REFUND = {BIR: .5, ANG: .5}          # porsi cukai barang musnah yang dikembalikan
NRV = {BIR: 9000, ANG: [75000, 40000, 76000], SPI: 130000}

# ------------------------------------------------------------------ kemasan beredar
KEM_HARGA = {BTL: 3000, KRAT: 45000, KEG: 1500000}
KEM_BELI = {BTL: [20000, 15000, 25000], KRAT: [1500, 0, 1000], KEG: [0, 0, 20]}
KEM_PER_BTL = {BTL: .85, KRAT: F(85, 1200), KEG: .0005}
KEMBALI = {BTL: .8, KRAT: .85, KEG: .7}
HILANG = {BTL: .04, KRAT: .02, KEG: .01}
PUTARAN = {BTL: 20, KRAT: 50, KEG: 100}
JAMINAN_UNIT = {BTL: 1000, KRAT: 20000, KEG: 1000000}

# ------------------------------------------------------------------ lapis umum: penyesuaian terhadap PRD-01
AS1, AS2, AS3, AS4, SEWA = 'tangki fermentasi dan distilasi', 'lini pembotolan baru', 'truk distribusi', 'peralatan kantor', 'gudang barang jadi sewaan'
L1_UBAH = {
 ('L1.9.TARIF_JAM_HARIAN', ''): TARIF_JAM,
 ('L1.9.HC_DASAR', 'k=LANGSUNG'): 22, ('L1.9.GAJI_POKOK', 'k=LANGSUNG'): 4500000,
 ('L1.9.HC_DASAR', 'k=TIDAK_LANGSUNG'): 8, ('L1.9.GAJI_POKOK', 'k=TIDAK_LANGSUNG'): 4000000,
 ('L1.9.HC_DASAR', 'k=STAF_PABRIK'): 6, ('L1.9.HC_DASAR', 'k=JUAL'): 8, ('L1.9.HC_DASAR', 'k=UMUM'): 7,
 ('L1.9.IMBALAN_KERJA', ''): 6000000, ('L1.9.BAYAR_PESANGON', ''): 8000000,
 ('L1.8.PROMOSI_DASAR', ''): 120000000,
 ('L1.10.SEWA_KANTOR_DASAR', 'd=keuangan dan umum'): 12000000, ('L1.10.PROFESIONAL_DASAR', 'd=keuangan dan umum'): 25000000,
 ('L1.10.ATK_DASAR', 'd=keuangan dan umum'): 2000000,
 ('L1.11.UMUR', 'a=' + AS1): 180, ('L1.11.HARGA_AWAL', 'a=' + AS1): 15000000000, ('L1.11.AKUM_AWAL', 'a=' + AS1): 5000000000,
 ('L1.11.TGL', 'a=' + AS1): '2020-01',
 ('L1.11.UMUR', 'a=' + AS2): 96, ('L1.11.NILAI_SISA', 'a=' + AS2): 100000000,
 ('L1.11.NILAI_SISA', 'a=' + AS3): 100000000, ('L1.11.HARGA_AWAL', 'a=' + AS3): 1200000000, ('L1.11.AKUM_AWAL', 'a=' + AS3): 450000000,
 ('L1.11.HARGA_AWAL', 'a=' + AS4): 150000000, ('L1.11.AKUM_AWAL', 'a=' + AS4): 75000000,
 ('L1.11.HASIL_JUAL', 'a=' + AS3): 600000000,
 ('L1.12.BAYAR_SEWA', 'l=' + SEWA): 40000000, ('L1.12.PREPAID_BAYAR', ''): 60000000,
 ('L1.12.ANGSURAN', 'f=kredit investasi'): 150000000, ('L1.12.PLAFON', 'f=rekening koran'): 6000000000, ('L1.12.KAS_MIN', ''): 1500000000,
 ('L1.14.DPO_BAHAN', ''): 30,
 ('L1.13.PORSI_PPN_MASUKAN', ''): .95,
 ('L1.13.PPH25', ''): 150000000, ('L1.13.KOREKSI', ''): 40000000, ('L1.15.PDPT_BUNGA', ''): 1000000, ('L1.15.LAIN_LAIN', ''): 3000000,
 ('L1.13.DIVIDEN', ''): 1000000000,
}
L1_CAPEX = {'2027-01': 600000000, '2027-02': 400000000}
KANAL_L1 = {DIST: (300, .01, 0, .01, 30, 1), ECER: (500, 0, 15000000, .02, 21, 1)}   # kirim per botol, komisi, listing, CKPN, DSO, porsi PPN

# ------------------------------------------------------------------ saldo pembuka 31 Des 2026
STOK0 = {MOL: (35000, 4400), MALT: (32000, 14000), BUAH: (10000, 12000), RAGI: (1000, 160000), TUTUP: (260000, 700)}   # (kg/set, Rp per satuan)
WIP0 = {BIR: 780000000, ANG: 330000000, SPI: 450000000}
FG0 = {BIR: (90000, 4700), ANG: (11000, 26000), SPI: (16000, 21000)}     # Januari produksi bir rendah karena stok pembuka besar
CUKAI_FG0 = {ANG: F(11000) * F(35000) * F('.75') * F('1.005'), SPI: F(16000) * F(140000) * F('.7') * F('1.003')}
PITA0 = {ANG: 12000, SPI: 21000}                                      # lembar pita di gudang (bir tanpa pita)
IK0 = {AMPAS: (2000, 140), CO2: (500, 230)}
UTANG_CUKAI0 = {BIR: 1700000000, ANG: 520000000, SPI: 3300000000}
KEM0 = {BTL: (220000, 300000, 1800), KRAT: (18000, 25000, 30000), KEG: (150, 220, 1100000)}   # (di pasar, milik, nilai buku per unit)
PIUTANG0 = {DIST: 6800000000, ECER: 1900000000}
O = dict(kas=3000000000, prepaid=40000000, akrual=150000000, utang_bahan=900000000, utang_lain=500000000, imbalan=700000000, ppn=700000000,
         modal=11000000000, ki=8000000000, rk=1500000000,
         gaji={'LANGSUNG': 19000000, 'TIDAK_LANGSUNG': 5500000, 'STAF_PABRIK': 8000000, 'JUAL': 8000000, 'UMUM': 12000000},
         bpjs={'LANGSUNG': 3600000, 'TIDAK_LANGSUNG': 1100000, 'STAF_PABRIK': 1600000, 'JUAL': 1800000, 'UMUM': 2400000},
         thr={'LANGSUNG': 80000000, 'TIDAK_LANGSUNG': 24000000, 'STAF_PABRIK': 36000000, 'JUAL': 32000000, 'UMUM': 52000000})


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
ang += [['m', 'E3', m, ''] for m in M] + [['b', 'E3', b, ''] for b in B] + [['j', 'E3', j, ''] for j in J] + [['q', 'E3', q, ''] for q in Q]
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

for r in csv.DictReader(open(ASAL + '/isian.csv')):
    if not r['id'].startswith('L1.') or 'c=' in r['indeks']: continue
    x = ren(r['indeks']); k = (r['id'], x)
    if r['id'] == 'L1.11.CAPEX': continue
    add(r['id'], x, r['periode'], L1_UBAH.get(k, r['nilai']))
for t, v in L1_CAPEX.items(): add('L1.11.CAPEX', 'a=' + AS2, t, v)
for c, (kirim, kom, lst, ck, dso, ppn) in KANAL_L1.items():
    add('L1.8.KIRIM_UNIT', ix(c=c), '*', kirim)
    if kom: add('L1.8.KOMISI_PCT', ix(c=c), '*', kom)
    if lst:
        for t in T: add('L1.8.LISTING', ix(c=c), t, lst)
    add('L1.14.CKPN_PCT', ix(c=c), '*', ck); add('L1.14.DSO', ix(c=c), '*', dso); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', ppn)
addt('L1.1.KURS', '', KURS)

# lapis khusus (lapis paling khusus); engine hanya bila tidak punya pengisi lapis 3
for (p, c), vs in VOL.items():
    for t, v in zip(T, vs): add(K3 + 'VOL_BOTOL', ix(p=p, c=c), t, v)
    addt(K3 + 'HARGA_BOTOL', ix(p=p, c=c), HARGA[(p, c)])
    if (p, c) in RETUR: add(K3 + 'RETUR_BOTOL', ix(p=p, c=c), '*', RETUR[(p, c)])
for c in C: add(K3 + 'DISKON_KANAL', ix(c=c), '*', DISKON[c])
for p in P:
    for nama, d in (('ISI_LITER', ISI), ('YIELD_ALKOHOL', YIELD), ('KOMPOSISI_MOLASE', KOMP_MOL), ('KOMPOSISI_MALT', KOMP_MALT), ('RAGI_BOTOL', RAGI_BTL),
                    ('TUTUP_LABEL', TUTUP_BTL), ('REND_FERMENTASI', REND_FER), ('SUSUT_PENGUAPAN', SUSUT_UAP), ('YIELD_BOTOL', YIELD_BTL),
                    ('KOEF_AMPAS', KOEF_AMPAS), ('KOEF_CO2', KOEF_CO2), ('HARI_PROSES', HARI_PROSES), ('HARI_MATANG', HARI_MATANG),
                    ('HARI_SIAP_BOTOL', HARI_SIAP), ('HARI_JADI', HARI_JADI), ('AFKIR_PCT', AFKIR), ('TARIF_LITER', TARIF_LITER),
                    ('PORSI_LUNAS_KELUAR', LUNAS_KELUAR), ('PITA_RUSAK', PITA_RUSAK), ('HARI_PITA', HARI_PITA), ('TUNDA_PCT', TUNDA),
                    ('HARI_TUNDA', HARI_TUNDA), ('REFUND_PCT', REFUND), ('NRV_BOTOL', NRV)):
        if p in d: addt(K3 + nama, ix(p=p), d[p])
    for s in S:
        if (p, s) in JMU: add(K3 + 'JAM_MESIN_BOTOL', ix(p=p, s=s), '*', JMU[(p, s)])
        if (p, s) in JOU: add(K3 + 'JAM_ORANG_BOTOL', ix(p=p, s=s), '*', JOU[(p, s)])
        if (p, s) in UAP_BTL: add(K3 + 'ENERGI_BOTOL_UAP', ix(p=p, s=s), '*', UAP_BTL[(p, s)])
        if (p, s) in LIS_BTL: add(K3 + 'ENERGI_BOTOL_LISTRIK', ix(p=p, s=s), '*', LIS_BTL[(p, s)])
add(K3 + 'HARGA_AMPAS', '', '*', H_AMPAS); add(K3 + 'HARGA_CO2', '', '*', H_CO2)
for m in M:
    if m in SELISIH: add(K3 + 'SELISIH_BAHAN', ix(m=m), '*', SELISIH[m])
    if m in H_IMPOR: add(K3 + 'HARGA_IMPOR', ix(m=m), '*', H_IMPOR[m])
    if m in H_LOKAL: addt(K3 + 'HARGA_BAHAN_LOKAL', ix(m=m), H_LOKAL[m])
    if m in BEA: add(K3 + 'BEA_ANGKUT', ix(m=m), '*', BEA[m])
    add(K3 + 'HARI_STOK_BAHAN', ix(m=m), '*', DIOB[m])
add(K3 + 'KURS_CATAT', '', '*', KURS_CATAT)
for s in S:
    add(K3 + 'JAM_SHIFT_ST', ix(s=s), '*', JAM_SHIFT[s]); add(K3 + 'SHIFT_ST', ix(s=s), '*', SHIFT[s]); add(K3 + 'LINI_ST', ix(s=s), '*', LINI[s])
    add(K3 + 'HENTI_ST', ix(s=s), '*', HENTI[s]); add(K3 + 'ORANG_STASIUN', ix(s=s), '*', ORANG[s])
    # kapasitas input per jam per lini: kebalikan jam mesin per botol tercepat di stasiun itu
    add(K3 + 'KAP_JAM_ST', ix(s=s), '*', 1 / min(F(str(v)) if not isinstance(v, F) else v for (p, s2), v in JMU.items() if s2 == s))
    add(E + 'BASIS_UPAH', ix(s=s), '*', BASIS[s])
add(K3 + 'HARGA_UAP', '', '*', H_UAP); addt(K3 + 'HARGA_LISTRIK', '', H_LIS)
add(K3 + 'PEML_TANGKI', '', '*', PEML_TANGKI); add(K3 + 'MUTU_PABRIK', '', '*', MUTU)
add(K3 + 'KAP_NORMAL_PABRIK', '', '*', KAPN); add(K3 + 'PORSI_BERSAMA_PABRIK', '', '*', 1)
add(K3 + 'JAMINAN_PCT', '', '*', JAMINAN_PCT)
for q in Q:
    add(K3 + 'HARGA_KEMASAN_BEREDAR', ix(q=q), '*', KEM_HARGA[q]); addt(K3 + 'BELI_KEMASAN', ix(q=q), KEM_BELI[q])
    add(K3 + 'KEMASAN_PER_BOTOL', ix(q=q), '*', KEM_PER_BTL[q]); add(K3 + 'KEMBALI_PCT', ix(q=q), '*', KEMBALI[q])
    add(K3 + 'HILANG_PCT', ix(q=q), '*', HILANG[q]); add(K3 + 'PUTARAN', ix(q=q), '*', PUTARAN[q]); add(K3 + 'JAMINAN_UNIT', ix(q=q), '*', JAMINAN_UNIT[q])
# engine: baris tanpa pengisi lapis 3
add(E + 'HC_HARIAN', '', '*', HC_HARIAN)
for p in P: add(E + 'LUAS_PRODUK', ix(p=p), '*', LUAS[p])
for b in B: add(E + 'BIAYA_IKUTAN_PCT', ix(b=b), '*', BIAYA_IKUTAN); add(E + 'DIO_IKUTAN', ix(b=b), '*', DIO_IKUTAN)
for g, v in POOL_DASAR.items(): add(E + f'POOL_{g}_DASAR', '', '*', v)
for g, v in POOL_TARIF.items(): add(E + f'POOL_{g}_TARIF', '', '*', v)
for g, v in POOL_VAR.items(): add(E + 'POOL_VAR_PCT', ix(g=g), '*', v)
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ------------------------------------------------------------------ saldo_awal dan tb_awal
SA = []
def sa(i, x, v): SA.append([i, x, num(v)])
ckpn = {c: F(PIUTANG0[c]) * F(str(KANAL_L1[c][3])) for c in C}
nilai_pita = {p: F(TARIF_LITER[p]) * F(str(ISI[p])) for p in P}
sa('L1.15.KAS', '', O['kas']); sa('L1.1.KURS', '', 16000)
for c in C: sa('L1.14.PIUTANG', ix(c=c), PIUTANG0[c]); sa('L1.14.CKPN_SALDO', ix(c=c), ckpn[c])
for m in M: sa(E + 'STOK_UNIT', ix(m=m), STOK0[m][0]); sa(E + 'SALDO_BAHAN', ix(m=m), STOK0[m][0] * STOK0[m][1])
for p in P:
    sa(E + 'SALDO_WIP', ix(p=p), WIP0[p]); sa(E + 'STOK_JADI_UNIT', ix(p=p), FG0[p][0]); sa(E + 'SALDO_JADI', ix(p=p), FG0[p][0] * FG0[p][1])
    sa(E + 'CUKAI_JADI_SALDO', ix(p=p), CUKAI_FG0.get(p, 0)); sa(E + 'PITA_STOK_UNIT', ix(p=p), PITA0.get(p, 0))
    sa(E + 'PITA_SALDO', ix(p=p), PITA0.get(p, 0) * nilai_pita[p]); sa(E + 'UTANG_CUKAI', ix(p=p), UTANG_CUKAI0[p]); sa(E + 'CAD_NRV', ix(p=p), 0)
for b in B: sa(E + 'STOK_IKUTAN_UNIT', ix(b=b), IK0[b][0]); sa(E + 'SALDO_IKUTAN', ix(b=b), IK0[b][0] * IK0[b][1])
for q in Q:
    pasar, milik, nbv = KEM0[q]
    sa(E + 'KEM_PASAR', ix(q=q), pasar); sa(E + 'KEM_MILIK', ix(q=q), milik); sa(E + 'SALDO_KEMASAN', ix(q=q), milik * nbv)
    sa(E + 'SALDO_JAMINAN', ix(q=q), pasar * JAMINAN_UNIT[q])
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
jv = lambda d: sum(F(a) * F(str(b)) for a, b in d.values())
TB0 = [('KAS', O['kas']), ('PIUTANG', sum(PIUTANG0.values())), ('CKPN', -sum(ckpn.values())), ('PREPAID', O['prepaid']),
       ('PERS_BAHAN', jv(STOK0)), ('PERS_WIP', sum(WIP0.values())), ('PERS_JADI', jv(FG0) + sum(CUKAI_FG0.values())),
       ('PERS_IKUTAN', jv(IK0)), ('K18_PERS_PITA', sum(PITA0[p] * nilai_pita[p] for p in PITA0)),
       ('K18_KEMASAN_BEREDAR', sum(F(m) * F(n) for _, m, n in KEM0.values())), ('ASET_TETAP', sum(harga.values())), ('AKUM', -sum(akum.values())),
       ('UTANG_USAHA', -O['utang_bahan']), ('UTANG_LAIN', -O['utang_lain']), ('AKRUAL', -O['akrual']),
       ('UTANG_THR', -sum(O['thr'].values())), ('UTANG_GAJI', -sum(O['gaji'].values())), ('UTANG_BPJS', -sum(O['bpjs'].values())),
       ('LIAB_IMBALAN', -O['imbalan']), ('UTANG_PPN', -O['ppn']), ('K18_UTANG_CUKAI', -sum(UTANG_CUKAI0.values())),
       ('K18_JAMINAN_KEMASAN', -sum(KEM0[q][0] * JAMINAN_UNIT[q] for q in Q)),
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
         E + 'SALDO_JADI': 'PERS_JADI', E + 'CUKAI_JADI_SALDO': 'PERS_JADI', E + 'SALDO_IKUTAN': 'PERS_IKUTAN', E + 'PITA_SALDO': 'K18_PERS_PITA',
         E + 'SALDO_KEMASAN': 'K18_KEMASAN_BEREDAR', E + 'UTANG_CUKAI': 'K18_UTANG_CUKAI', E + 'SALDO_JAMINAN': 'K18_JAMINAN_KEMASAN',
         'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L1.12.PINJAMAN': 'UTANG_BANK',
         'L1.12.PREPAID_SALDO': 'PREPAID', 'L1.12.AKRUAL': 'AKRUAL', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA', 'L1.14.UTANG_LAIN': 'UTANG_LAIN',
         'L1.9.UTANG_GAJI': 'UTANG_GAJI', 'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR', 'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN',
         'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.MODAL': 'MODAL', 'L1.13.SALDO_LABA': 'SALDO_LABA'}
jml = {}
for i, x, v in SA:
    if i in mapsa: jml[mapsa[i]] = jml.get(mapsa[i], 0) + F(v)
    else: assert F(v) == 0 or i in (E + 'STOK_UNIT', E + 'STOK_JADI_UNIT', E + 'STOK_IKUTAN_UNIT', E + 'PITA_STOK_UNIT', E + 'KEM_PASAR', E + 'KEM_MILIK', 'L1.1.KURS'), i
for a, v in TB0: assert abs(jml[a]) == abs(v), (a, jml[a], v)
rd = lambda f: list(csv.DictReader(open(OUT + '/' + f, encoding='utf-8')))
di = {r['id']: r for r in rd('DAFTAR-INPUT.csv')}
for i, x, per, v in IS:
    assert i in di, i
    dims = [d for d in di[i]['dimensi'].split(',') if d and d != '-']
    assert ([kv.split('=')[0] for kv in x.split('|')] if x else []) == dims, (i, x, dims)
    assert di[i]['tipe'] == 'ASUMSI' or i.startswith('L1.11.'), (i, di[i]['tipe'])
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
reg = list(csv.DictReader(open(OUT + '/paket/registry-L3-PRD-65.csv', encoding='utf-8')))
for r in reg:
    if r['tipe'] == 'DIMENSI':
        daftar = [x.strip() for x in r['catatan'].split(';') if not x.strip().startswith('milik')]
        daftar = [re.split(r'\. ', x)[0] for x in daftar]
        assert [a[2] for a in ang if a[0] == r['dimensi']] == daftar, (r['id'], daftar)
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
print('isian', len(IS), '| saldo_awal', len(SA), '| tb_awal', len(TB0), 'jumlah', sum(v for _, v in TB0), '| saldo laba pembuka', num(laba),
      '| ASUMSI lapis 3 terisi', len(asumsi3) - len(kosong), 'dari', len(asumsi3), '| kosong:', kosong)
