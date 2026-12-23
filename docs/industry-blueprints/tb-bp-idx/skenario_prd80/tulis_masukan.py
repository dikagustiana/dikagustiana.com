# Menulis masukan REKAAN PRD-80 (kompleks kilang dan pabrik pupuk rekaan: umpan gabungan diolah jadi produk ringan, tengah, berat;
# pupuk urea dari gas umpan; jasa olah umpan pelanggan), tiga bulan BP Jan-Mar 2027.
# Lapis umum berangkat dari masukan PRD-01 (disalin, anggota dan besaran disesuaikan); isian engine E3 dan lapis khusus ditulis baru.
# Paket ini TIDAK punya kunci hitung tangan. Pakai: python3 -I tulis_masukan.py
import csv, os, re
from fractions import Fraction as F

ASAL = '/home/claude/backtest/PRD-01/masukan'
OUT = '/home/claude/backtest/PRD-80'
MAS = OUT + '/masukan'
T = ['2027-01', '2027-02', '2027-03']
K3, E = 'L3.PRD80.', 'L2.E3.'

# ------------------------------------------------------------------ anggota (urutan sama dengan catatan baris DIMENSI registry)
RNG, TGH, BRT, UREA, JASA = P = ['produk ringan', 'produk tengah', 'produk berat', 'pupuk urea', 'jasa olah umpan pelanggan']
GAB = [RNG, TGH, BRT]                                              # produk gabungan dari umpan bersama
KOM, PEM, PJO = C = ['pembeli komersial', 'pemerintah penugasan', 'pelanggan jasa olah']
UTAMA, BLEND, PUPUK = S = ['unit proses utama', 'blending dan tangki penerima', 'unit amonia dan urea']
UMPAN, GASU, KIMIA = M = ['umpan olah', 'gas umpan', 'katalis dan bahan kimia penolong']
GBK, LIS = J = ['gas bakar proses', 'listrik dan uap beli']
SULFUR, GSISA = B = ['belerang', 'gas sisa terjual']
BASIS = {UTAMA: 'BULANAN', BLEND: 'BULANAN', PUPUK: 'BULANAN'}      # operator unit proses bergaji bulanan
GANTI = {'mesin proses utama': 'peralatan kilang dan pabrik pupuk', 'pengering baru': 'tangki timbun baru', 'kendaraan distribusi': 'truk tangki distribusi',
         'gudang barang jadi': 'gudang pupuk sewaan'}

# ------------------------------------------------------------------ kapasitas dan operasi (ton; gas dalam mmbtu; listrik dalam kWh)
LINI = {UTAMA: 1, BLEND: 1, PUPUK: 1}
KAP_JAM = {UTAMA: 180, BLEND: 300, PUPUK: 40}                      # ton masuk unit per jam
SHIFT, JAMSHIFT = 3, 8                                             # operasi kontinu
HENTI_LAIN = {UTAMA: .03, BLEND: .02, PUPUK: .04}
HARI_TA = {'2027-02': 10}                                          # turnaround besar seluruh kompleks di Februari
FAKTOR_OP = [.92, .80, .90]                                        # Februari: mulai ulang bertahap sesudah turnaround
ORANG = {UTAMA: 12, BLEND: 5, PUPUK: 8}
KAPN = .85
TARGET_LAIN = {UREA: [25000, 11500, 24000], JASA: [25000, 15000, 25000]}
HASIL = {RNG: .30, TGH: .40, BRT: .22}
SHARE = {(RNG, KOM): 1, (TGH, KOM): .6, (TGH, PEM): .4, (BRT, KOM): 1, (UREA, KOM): .3, (UREA, PEM): .7, (JASA, PJO): 1}
KUOTA = {TGH: 18000, UREA: 19000}
REND_PUPUK = .98
REND_BLEND = {RNG: .997, TGH: .997, BRT: .997, UREA: 1, JASA: 1}  # engine (tanpa baris lapis 3): susut tangki penerima dan blending
TIDAK_LEWAT = {(UREA, UTAMA), (RNG, PUPUK), (TGH, PUPUK), (BRT, PUPUK), (JASA, PUPUK)}   # rute (BP-SKEMA §14): urea tidak lewat unit utama; produk kilang dan jasa olah tidak lewat unit pupuk
KOEF = {(RNG, SULFUR): .003, (TGH, SULFUR): .006, (BRT, SULFUR): .015, (RNG, GSISA): .03, (TGH, GSISA): .03, (BRT, GSISA): .03}
HARGA_IKUT = {SULFUR: [2400000, 2450000, 2500000], GSISA: 3800000}
BIAYA_JUAL_IKUT = {SULFUR: .08, GSISA: .04}
DIO_IKUT = {SULFUR: 20}
BIAYA_LANJUT = {RNG: 400000, TGH: 250000, BRT: 100000}
RESEP_GAS = {UREA: 22}                                             # mmbtu gas umpan per ton masuk unit pupuk
RESEP_KIMIA = {RNG: 1.5, TGH: 1, BRT: .5, UREA: 2, JASA: .8}      # kg per ton produk
REWORK = {TGH: .005, BRT: .01}
HARI_WIP = {RNG: 1, TGH: 1, BRT: 1.5, UREA: .5}
DIO_PRODUK = {RNG: [15, 7, 8], TGH: [20, 9, 10], BRT: [15, 7, 8], UREA: [10, 3, 5]}   # stok ditahan rendah sesudah turnaround
SUSUT_TANGKI = {RNG: .002, TGH: .001, BRT: .0005, UREA: .001}
STOK_WAJIB = {TGH: 6000, UREA: 2000}

# ------------------------------------------------------------------ harga bahan dan energi
KURS0, KURS = 16100, [16200, 16300, 16250]
ACUAN_UMPAN, PREMI_UMPAN, DARAT = [545, 555, 550], -8, 250000      # USD/ton; Rp/ton
DIO_UMPAN = 15
HARGA_GAS_USD = 6.5                                                # USD/mmbtu, gas umpan dan gas bakar
HARGA_KIMIA, DIO_KIMIA = 25000, 45
EN_GAS_UTAMA, EN_LIS_UTAMA, EN_GAS_PUPUK = .9, 35, 5
HARGA_LISTRIK = 1500
JAM_DASAR_UTAMA, JAM_DASAR_PUPUK = F(1, 180), F(1, 40)
ORANG_DASAR_UTAMA, ORANG_DASAR_PUPUK = .06, .2
JM_BLEND, JO_BLEND = F(1, 300), .015                               # engine, unit blending

# ------------------------------------------------------------------ overhead, aset kelolaan engine, provisi
LISTRIK_TETAP, AIR_UTIL, PEML_RUTIN, PEML_BANG, LINGKUNGAN, MUTU, ASURANSI = 3e9, 1.5e9, 4e9, .8e9, 1.2e9, 1e9, 2.2e9
POOL_TARIF = {'LISTRIK': 1200000, 'AIR': 250000, 'PEML_MESIN': 900000}     # per jam mesin
POOL_VAR = {'SDM tidak langsung': .1, 'listrik pabrik': .6, 'air dan utilitas': .5, 'pemeliharaan mesin': .5, 'mutu dan sanitasi': .2}
LUAS = {RNG: 3, TGH: 4, BRT: 2, UREA: 5, JASA: 1}
MIN_GAS, MIN_GAS_PCT, PORSI_BISA = 16000, .9, .8
SISA_SUSULAN, PAKAI_SUSULAN = [20000, 190000, 185000], {'2027-01': 5000, '2027-03': 30000}
KATALIS_PASANG, KAP_KATALIS = {'2027-02': 45000000000}, [1100000, 1600000, 1550000]
TA_KAP, TA_BEBAN, TA_HAPUS, SISA_BULAN_TA = {'2027-02': 60000000000}, {'2027-02': 9000000000}, {'2027-02': 3000000000}, [2, 48, 47]
EST_BONGKAR, FAKTOR_NK, SISA_ARO, AKRESI, REAL_BONGKAR = 600000000000, .25, 240, .005, {'2027-03': 600000000}

# ------------------------------------------------------------------ harga jual
ACUAN = {RNG: [760, 775, 770], TGH: [740, 750, 745], BRT: [500, 490, 505], UREA: [380, 390, 385]}   # USD/ton
PREMI = {RNG: 15, TGH: 20, BRT: -15, UREA: 5}
PENY_HARGA = {RNG: -.01, TGH: -.01, BRT: -.01}
DISKON = {TGH: .01, BRT: .015}
KLAIM_MUTU = {RNG: .001, BRT: .003}
HET = {TGH: 9000000, UREA: 2250000}                                # angka rekaan, bukan harga eceran tertinggi yang berlaku
MARGIN_SUB = {TGH: .05, UREA: .1}
KOREKSI_VERIF = {TGH: .02, UREA: .02}
TARIF_OLAH = 950000
ONGKOS_DIST = {KOM: 150000, PEM: 400000}
BIAYA_JUAL_NRV = {RNG: .03, TGH: .03, BRT: .03, UREA: .03}
PORSI_VALAS_UTANG = .6

# ------------------------------------------------------------------ lapis umum: penyesuaian terhadap PRD-01
AS1, AS2, AS3, AS4, SEWA = 'peralatan kilang dan pabrik pupuk', 'tangki timbun baru', 'truk tangki distribusi', 'peralatan kantor', 'gudang pupuk sewaan'
L1_UBAH = {
 ('L1.9.TARIF_JAM_HARIAN', ''): 40000,
 ('L1.9.HC_DASAR', 'k=LANGSUNG'): 76, ('L1.9.GAJI_POKOK', 'k=LANGSUNG'): 9000000, ('L1.9.TUNJANGAN', 'k=LANGSUNG'): 2000000,
 ('L1.9.HC_DASAR', 'k=TIDAK_LANGSUNG'): 30, ('L1.9.GAJI_POKOK', 'k=TIDAK_LANGSUNG'): 7000000,
 ('L1.9.HC_DASAR', 'k=STAF_PABRIK'): 25, ('L1.9.GAJI_POKOK', 'k=STAF_PABRIK'): 16000000, ('L1.9.TUNJANGAN', 'k=STAF_PABRIK'): 4000000,
 ('L1.9.HC_DASAR', 'k=JUAL'): 10, ('L1.9.GAJI_POKOK', 'k=JUAL'): 14000000,
 ('L1.9.HC_DASAR', 'k=UMUM'): 30, ('L1.9.GAJI_POKOK', 'k=UMUM'): 18000000, ('L1.9.TUNJANGAN', 'k=UMUM'): 5000000,
 ('L1.9.IMBALAN_KERJA', ''): 150000000, ('L1.9.BAYAR_PESANGON', ''): 200000000,
 ('L1.8.PROMOSI_DASAR', ''): 50000000,
 ('L1.10.SEWA_KANTOR_DASAR', 'd=keuangan dan umum'): 150000000, ('L1.10.PROFESIONAL_DASAR', 'd=keuangan dan umum'): 800000000,
 ('L1.10.ATK_DASAR', 'd=keuangan dan umum'): 30000000,
 ('L1.11.UMUR', 'a=' + AS1): 300, ('L1.11.HARGA_AWAL', 'a=' + AS1): 2400000000000, ('L1.11.AKUM_AWAL', 'a=' + AS1): 900000000000,
 ('L1.11.UMUR', 'a=' + AS2): 240, ('L1.11.NILAI_SISA', 'a=' + AS2): 0,
 ('L1.11.NILAI_SISA', 'a=' + AS3): 3000000000, ('L1.11.HARGA_AWAL', 'a=' + AS3): 30000000000, ('L1.11.AKUM_AWAL', 'a=' + AS3): 12000000000,
 ('L1.11.HARGA_AWAL', 'a=' + AS4): 6000000000, ('L1.11.AKUM_AWAL', 'a=' + AS4): 3000000000,
 ('L1.11.HASIL_JUAL', 'a=' + AS3): 15000000000,
 ('L1.12.BAYAR_SEWA', 'l=' + SEWA): 1500000000, ('L1.12.PREPAID_BAYAR', ''): 6000000000,
 ('L1.12.BUNGA_PCT', 'f=kredit investasi'): .1, ('L1.12.BUNGA_PCT', 'f=rekening koran'): .12,
 ('L1.12.ANGSURAN', 'f=kredit investasi'): 25000000000, ('L1.12.PLAFON', 'f=rekening koran'): 800000000000, ('L1.12.KAS_MIN', ''): 200000000000,
 ('L1.14.DPO_BAHAN', ''): 30, ('L1.14.DPO_LAIN', ''): 30,
 ('L1.13.PPH25', ''): 25000000000, ('L1.13.KOREKSI', ''): 2000000000, ('L1.15.PDPT_BUNGA', ''): 500000000, ('L1.15.LAIN_LAIN', ''): 200000000,
 ('L1.13.DIVIDEN', ''): 150000000000,
 ('L1.1.HARI_LIBUR', ''): 0,                  # kompleks beroperasi setiap hari
}
L1_CAPEX = {'2027-01': 20000000000, '2027-02': 15000000000}
KANAL_L1 = {  # kirim per unit, komisi, CKPN, DSO, porsi kena PPN
 KOM: (0, 0, .003, 30, 1), PEM: (0, 0, .001, 60, 1), PJO: (0, 0, .005, 30, 1)}

# ------------------------------------------------------------------ saldo pembuka 31 Des 2026
STOK0 = {UMPAN: (50000, 50000 * 9000000), GASU: (0, 0), KIMIA: (200000, 200000 * 24000)}
WIP0 = {RNG: 30000000000, TGH: 40000000000, BRT: 15000000000, UREA: 4000000000, JASA: 0}
FG0 = {RNG: (9000, 9000 * 11000000), TGH: (11000, 11000 * 11000000), BRT: (8000, 8000 * 7300000), UREA: (8000, 8000 * 3300000), JASA: (0, 0)}
IKUT0 = {SULFUR: (1500, 1500 * 2200000), GSISA: (0, 0)}
PIUTANG0 = {KOM: 1000000000000, PEM: 450000000000, PJO: 25000000000}
KAT0, TA0, TOP0 = 40000000000, 6000000000, 2000000000
PROVISI0 = 140000000000
O = dict(kas=350000000000, prepaid=4000000000, akrual=30000000000, utang_bahan=900000000000, utang_lain=60000000000, imbalan=25000000000, ppn=20000000000,
         modal=1500000000000, ki=1500000000000, rk=0,
         gaji={'LANGSUNG': 140000000, 'TIDAK_LANGSUNG': 40000000, 'STAF_PABRIK': 70000000, 'JUAL': 25000000, 'UMUM': 100000000},
         bpjs={'LANGSUNG': 50000000, 'TIDAK_LANGSUNG': 15000000, 'STAF_PABRIK': 25000000, 'JUAL': 9000000, 'UMUM': 35000000},
         thr={'LANGSUNG': 2500000000, 'TIDAK_LANGSUNG': 650000000, 'STAF_PABRIK': 1250000000, 'JUAL': 400000000, 'UMUM': 1700000000})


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
ang += [['b', 'E3', b, ''] for b in B] + [['m', 'E3', m, ''] for m in M] + [['j', 'E3', j, ''] for j in J]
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
def addd(i, x, d):
    for t, v in d.items(): add(i, x, t, v)

# lapis umum dari PRD-01
for r in csv.DictReader(open(ASAL + '/isian.csv')):
    if not r['id'].startswith('L1.') or 'c=' in r['indeks']: continue
    x = ren(r['indeks']); k = (r['id'], x)
    if r['id'] == 'L1.11.CAPEX': continue
    if r['id'] == 'L1.1.HARI_LIBUR':
        if r['periode'] == T[0]: add('L1.1.HARI_LIBUR', '', '*', 0)
        continue
    add(r['id'], x, r['periode'], L1_UBAH.get(k, r['nilai']))
for t, v in L1_CAPEX.items(): add('L1.11.CAPEX', 'a=' + AS2, t, v)
addt('L1.1.KURS', '', KURS)
for c, (kirim, kom, ck, dso, ppn) in KANAL_L1.items():
    if kirim: add('L1.8.KIRIM_UNIT', ix(c=c), '*', kirim)
    if kom: add('L1.8.KOMISI_PCT', ix(c=c), '*', kom)
    add('L1.14.CKPN_PCT', ix(c=c), '*', ck); add('L1.14.DSO', ix(c=c), '*', dso)
    if ppn: add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', ppn)

# lapis khusus (dan engine bila tidak punya pengisi lapis 3)
for s in S:
    add(K3 + 'LINI_PROSES', ix(s=s), '*', LINI[s]); add(K3 + 'KAP_JAM_PROSES', ix(s=s), '*', KAP_JAM[s]); add(K3 + 'SHIFT_PROSES', ix(s=s), '*', SHIFT)
    add(K3 + 'JAM_SHIFT_PROSES', ix(s=s), '*', JAMSHIFT); add(K3 + 'HENTI_LAIN', ix(s=s), '*', HENTI_LAIN[s]); add(K3 + 'ORANG_LINI', ix(s=s), '*', ORANG[s])
    add(E + 'BASIS_UPAH', ix(s=s), '*', BASIS[s])
addd(K3 + 'HARI_HENTI_TA', '', HARI_TA); addt(K3 + 'FAKTOR_OPERASI', '', FAKTOR_OP); add(K3 + 'KAP_NORMAL_PROSES', '', '*', KAPN)
for p in P:
    if p in TARGET_LAIN: addt(K3 + 'TARGET_LAIN', ix(p=p), TARGET_LAIN[p])
    if p in HASIL: add(K3 + 'HASIL_PCT', ix(p=p), '*', HASIL[p]); add(K3 + 'GABUNGAN', ix(p=p), '*', 1)
    if p != UREA: add(K3 + 'PORSI_UTAMA', ix(p=p), '*', 1)
    for c in C:
        if (p, c) in SHARE: add(K3 + 'SHARE_KANAL', ix(p=p, c=c), '*', SHARE[(p, c)])
    if p in KUOTA: add(K3 + 'KUOTA_PENUGASAN', ix(p=p), '*', KUOTA[p])
    for b in B:
        if (p, b) in KOEF: add(K3 + 'KOEF_IKUT', ix(p=p, b=b), '*', KOEF[(p, b)])
    if p in BIAYA_LANJUT: add(K3 + 'BIAYA_LANJUT', ix(p=p), '*', BIAYA_LANJUT[p])
    if p in RESEP_GAS: add(K3 + 'RESEP_GAS', ix(p=p), '*', RESEP_GAS[p])
    add(K3 + 'RESEP_KIMIA', ix(p=p), '*', RESEP_KIMIA[p])
    if p in REWORK: add(K3 + 'REWORK_OFFSPEC', ix(p=p), '*', REWORK[p])
    if p in HARI_WIP: add(K3 + 'HARI_WIP_P', ix(p=p), '*', HARI_WIP[p])
    if p in DIO_PRODUK: addt(K3 + 'DIO_PRODUK', ix(p=p), DIO_PRODUK[p])
    if p in SUSUT_TANGKI: add(K3 + 'SUSUT_TANGKI', ix(p=p), '*', SUSUT_TANGKI[p])
    if p in STOK_WAJIB: add(K3 + 'STOK_WAJIB', ix(p=p), '*', STOK_WAJIB[p])
    if p in ACUAN: addt(K3 + 'HARGA_ACUAN_USD', ix(p=p), ACUAN[p]); add(K3 + 'PREMI_USD', ix(p=p), '*', PREMI[p])
    if p in PENY_HARGA: add(K3 + 'PENYESUAIAN_HARGA', ix(p=p), '*', PENY_HARGA[p])
    if p in DISKON: add(K3 + 'DISKON_VOLUME', ix(p=p), '*', DISKON[p])
    if p in KLAIM_MUTU: add(K3 + 'KLAIM_MUTU', ix(p=p), '*', KLAIM_MUTU[p])
    if p in HET: add(K3 + 'HET', ix(p=p), '*', HET[p]); add(K3 + 'MARGIN_SUBSIDI', ix(p=p), '*', MARGIN_SUB[p]); add(K3 + 'KOREKSI_VERIF', ix(p=p), '*', KOREKSI_VERIF[p])
    if p in BIAYA_JUAL_NRV: add(K3 + 'BIAYA_JUAL_NRV', ix(p=p), '*', BIAYA_JUAL_NRV[p])
    add(E + 'REND_PCT', ix(p=p, s=BLEND), '*', REND_BLEND[p])
    for s in S:
        if (p, s) in TIDAK_LEWAT: add(E + 'TIDAK_LEWAT', ix(p=p, s=s), '*', 'YA')
    add(E + 'JAM_MESIN_UNIT', ix(p=p, s=BLEND), '*', JM_BLEND); add(E + 'JAM_ORANG_UNIT', ix(p=p, s=BLEND), '*', JO_BLEND)
    add(E + 'LUAS_PRODUK', ix(p=p), '*', LUAS[p])
add(K3 + 'REND_PUPUK', '', '*', REND_PUPUK)
for b in B:
    addt(K3 + 'HARGA_IKUT', ix(b=b), HARGA_IKUT[b]); add(K3 + 'BIAYA_JUAL_IKUT', ix(b=b), '*', BIAYA_JUAL_IKUT[b])
    if b in DIO_IKUT: add(K3 + 'DIO_IKUT', ix(b=b), '*', DIO_IKUT[b])
addt(K3 + 'ACUAN_UMPAN_USD', '', ACUAN_UMPAN)
for i, v in (('PREMI_UMPAN_USD', PREMI_UMPAN), ('BIAYA_DARAT_UMPAN', DARAT), ('DIO_UMPAN', DIO_UMPAN), ('HARGA_GAS_USD', HARGA_GAS_USD), ('HARGA_KIMIA', HARGA_KIMIA),
             ('DIO_KIMIA', DIO_KIMIA), ('ENERGI_GAS_UTAMA', EN_GAS_UTAMA), ('ENERGI_LISTRIK_UTAMA', EN_LIS_UTAMA), ('ENERGI_GAS_PUPUK', EN_GAS_PUPUK),
             ('HARGA_LISTRIK_BELI', HARGA_LISTRIK), ('JAM_DASAR_UTAMA', JAM_DASAR_UTAMA), ('JAM_DASAR_PUPUK', JAM_DASAR_PUPUK),
             ('ORANG_DASAR_UTAMA', ORANG_DASAR_UTAMA), ('ORANG_DASAR_PUPUK', ORANG_DASAR_PUPUK), ('LISTRIK_TETAP', LISTRIK_TETAP), ('AIR_UTILITAS', AIR_UTIL),
             ('PEML_RUTIN', PEML_RUTIN), ('PEML_BANGUNAN', PEML_BANG), ('LINGKUNGAN_LIMBAH', LINGKUNGAN), ('MUTU_LAB', MUTU), ('ASURANSI_PABRIK', ASURANSI),
             ('MIN_GAS_HARIAN', MIN_GAS), ('MIN_GAS_PCT', MIN_GAS_PCT), ('PORSI_BISA_DIAMBIL', PORSI_BISA), ('TARIF_OLAH', TARIF_OLAH),
             ('PORSI_VALAS_UTANG', PORSI_VALAS_UTANG), ('ESTIMASI_BONGKAR', EST_BONGKAR), ('FAKTOR_NK', FAKTOR_NK), ('SISA_BULAN_ARO', SISA_ARO),
             ('TARIF_AKRESI', AKRESI)):
    add(K3 + i, '', '*', v)
addt(K3 + 'SISA_SUSULAN', '', SISA_SUSULAN); addd(K3 + 'PAKAI_SUSULAN', '', PAKAI_SUSULAN)
addd(K3 + 'KATALIS_PASANG', '', KATALIS_PASANG); addt(K3 + 'KAP_KATALIS', '', KAP_KATALIS)
addd(K3 + 'TA_BIAYA_KAP', '', TA_KAP); addd(K3 + 'TA_BIAYA_BEBAN', '', TA_BEBAN); addd(K3 + 'TA_HAPUS_SISA', '', TA_HAPUS); addt(K3 + 'SISA_BULAN_TA', '', SISA_BULAN_TA)
addd(K3 + 'REALISASI_BONGKAR', '', REAL_BONGKAR)
for c, v in ONGKOS_DIST.items(): add(K3 + 'ONGKOS_DIST', ix(c=c), '*', v)
add(E + 'PORSI_BERSAMA', '', '*', 1)
for g, v in POOL_TARIF.items(): add(E + f'POOL_{g}_TARIF', '', '*', v)
for g, v in POOL_VAR.items(): add(E + 'POOL_VAR_PCT', ix(g=g), '*', v)

# ------------------------------------------------------------------ saldo_awal dan tb_awal
SA = []
def sa(i, x, v): SA.append([i, x, num(v)])
ckpn = {c: F(PIUTANG0[c]) * F(str(KANAL_L1[c][2])) for c in C}
sa('L1.15.KAS', '', O['kas']); sa('L1.1.KURS', '', KURS0)
for c in C: sa('L1.14.PIUTANG', ix(c=c), PIUTANG0[c]); sa('L1.14.CKPN_SALDO', ix(c=c), ckpn[c])
for b in B: sa(E + 'STOK_IKUTAN_UNIT', ix(b=b), IKUT0[b][0]); sa(E + 'SALDO_IKUTAN', ix(b=b), IKUT0[b][1])
for m in M: sa(E + 'STOK_UNIT', ix(m=m), STOK0[m][0]); sa(E + 'SALDO_BAHAN', ix(m=m), STOK0[m][1])
for p in P: sa(E + 'SALDO_WIP', ix(p=p), WIP0[p]); sa(E + 'STOK_JADI_UNIT', ix(p=p), FG0[p][0]); sa(E + 'SALDO_JADI', ix(p=p), FG0[p][1])
sa(E + 'SALDO_ASET_LAIN', '', KAT0 + TA0); sa(E + 'SALDO_HAK_BAHAN', '', TOP0); sa(K3 + 'SALDO_KAT', '', KAT0); sa(K3 + 'SALDO_TA', '', TA0); sa(K3 + 'SALDO_TOP', '', TOP0)
sa(E + 'SALDO_PROVISI_LAIN', '', PROVISI0)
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
       ('PERS_IKUTAN', sum(v for _, v in IKUT0.values())),
       ('ASET_TETAP', sum(harga.values())), ('AKUM', -sum(akum.values())), ('K3_ASET_ENGINE', KAT0 + TA0), ('K3_HAK_BAHAN', TOP0),
       ('UTANG_USAHA', -O['utang_bahan']), ('UTANG_LAIN', -O['utang_lain']), ('AKRUAL', -O['akrual']), ('UTANG_PPN', -O['ppn']),
       ('UTANG_THR', -sum(O['thr'].values())), ('UTANG_GAJI', -sum(O['gaji'].values())), ('UTANG_BPJS', -sum(O['bpjs'].values())),
       ('LIAB_IMBALAN', -O['imbalan']), ('K3_PROVISI_ENGINE', -PROVISI0),
       ('UTANG_BANK', -(O['ki'] + O['rk'])), ('MODAL', -O['modal'])]
TB0 = [(a, F(str(v)) if not isinstance(v, F) else v) for a, v in TB0 if v != 0]
laba = sum(v for _, v in TB0)
assert laba > 0, laba
TB0.append(('SALDO_LABA', -laba))
sa('L1.13.SALDO_LABA', '', laba); sa('L1.13.AKUM_OCI', '', 0)
W(MAS + '/saldo_awal.csv', ['id', 'indeks', 'nilai'], SA)
W(MAS + '/tb_awal.csv', ['akun', 'nilai'], [[a, num(v)] for a, v in TB0])
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ------------------------------------------------------------------ pemeriksaan berkas
assert sum(v for _, v in TB0) == 0
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', E + 'SALDO_BAHAN': 'PERS_BAHAN', E + 'SALDO_WIP': 'PERS_WIP',
         E + 'SALDO_JADI': 'PERS_JADI', E + 'SALDO_IKUTAN': 'PERS_IKUTAN', 'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L1.12.PINJAMAN': 'UTANG_BANK',
         'L1.12.PREPAID_SALDO': 'PREPAID', 'L1.12.AKRUAL': 'AKRUAL', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA', 'L1.14.UTANG_LAIN': 'UTANG_LAIN',
         'L1.9.UTANG_GAJI': 'UTANG_GAJI', 'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR', 'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN',
         'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.MODAL': 'MODAL', 'L1.13.SALDO_LABA': 'SALDO_LABA', E + 'SALDO_ASET_LAIN': 'K3_ASET_ENGINE', E + 'SALDO_HAK_BAHAN': 'K3_HAK_BAHAN',
         E + 'SALDO_PROVISI_LAIN': 'K3_PROVISI_ENGINE'}
MEMO = {K3 + 'SALDO_KAT', K3 + 'SALDO_TA', K3 + 'SALDO_TOP', 'L1.1.KURS', E + 'STOK_UNIT', E + 'STOK_JADI_UNIT', E + 'STOK_IKUTAN_UNIT'}
jml = {}
for i, x, v in SA:
    if i in mapsa: jml[mapsa[i]] = jml.get(mapsa[i], 0) + F(v)
    else: assert F(v) == 0 or i in MEMO, i
for a, v in TB0: assert abs(jml[a]) == abs(v), (a, jml[a], v)
assert F(KAT0 + TA0 + TOP0) == sum(F(v) for i, x, v in SA if i in {K3 + 'SALDO_KAT', K3 + 'SALDO_TA', K3 + 'SALDO_TOP'})
rd = lambda f: list(csv.DictReader(open(OUT + '/' + f, encoding='utf-8')))
di = {r['id']: r for r in rd('DAFTAR-INPUT.csv')}
for f in ('registry-L2-E3.csv',):   # baris registry yang lebih baru dari DAFTAR-INPUT.csv (penanda rute)
    for r in csv.DictReader(open(OUT + '/paket/' + f, encoding='utf-8')):
        if r['id'] not in di: di[r['id']] = r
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
reg = list(csv.DictReader(open(OUT + '/paket/registry-L3-PRD-80.csv', encoding='utf-8')))
for r in reg:
    if r['tipe'] == 'DIMENSI':
        assert [a[2] for a in ang if a[0] == r['dimensi']] == [x.strip() for x in r['catatan'].split(';')], r['id']
isi_engine = {(i, x) for i, x, _, _ in IS if i.startswith(E)}
for r in reg:
    for tuj in filter(None, [r['masuk_ke']]):
        mm = re.match(r'(L2\.E3\.\w+)(?:\[(.*)\])?', tuj)
        if not mm: continue
        tid, sel = mm.group(1), mm.group(2) or ''
        tetap = dict(kv.split('=', 1) for kv in sel.split(',') if '=' in kv)
        for i, x in isi_engine:
            if i != tid: continue
            dx = dict(kv.split('=', 1) for kv in x.split('|') if kv)
            assert not all(dx.get(k) == v for k, v in tetap.items()), ('isi di lapis 3', i, x, r['id'])
asumsi3 = [r['id'] for r in reg if r['tipe'] == 'ASUMSI']
kosong = [i for i in asumsi3 if i not in {q[0] for q in IS}]
print('isian', len(IS), '| saldo_awal', len(SA), '| tb_awal', len(TB0), 'jumlah', sum(v for _, v in TB0), '| saldo laba pembuka', num(laba),
      '| ASUMSI lapis 3 terisi', len(asumsi3) - len(kosong), 'dari', len(asumsi3), '| kosong:', kosong)
