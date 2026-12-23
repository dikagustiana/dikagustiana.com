# Menulis masukan REKAAN PRD-12 (pabrik pengolahan hasil tani rekaan: pati, minyak kasar, jagung olahan, kacang olahan),
# tiga bulan BP Jan-Mar 2027. Lapis umum berangkat dari masukan PRD-01 (disalin, anggota dan besaran disesuaikan);
# isian engine E3 dan lapis khusus ditulis baru. Paket ini TIDAK punya kunci hitung tangan. Pakai: python3 -I tulis_masukan.py
import csv, os, re
from fractions import Fraction as F

ASAL = '/home/claude/backtest/PRD-01/masukan'
OUT = '/home/claude/backtest/PRD-12'
MAS = OUT + '/masukan'
T = ['2027-01', '2027-02', '2027-03']
K3, E = 'L3.PRD12.', 'L2.E3.'

# ------------------------------------------------------------------ anggota (nama dari catatan baris DIMENSI lapis 3)
PT, MK, JG, KC = 'produk pati', 'produk minyak kasar', 'produk jagung olahan', 'produk kacang olahan'
P = [PT, MK, JG, KC]
C = ['pabrik pengguna', 'distributor', 'ekspor']
S = ['persiapan bahan', 'ekstraksi atau pengepresan', 'pengeringan', 'sortasi dan kemas']   # urutan = urutan alir
SP, SE, SK, SS = S
M = ['bahan segar', 'kemasan']
B = ['ampas dan onggok', 'bungkil', 'kulit dan kotoran', 'grade bawah']
J = ['bahan bakar pengering', 'listrik', 'air proses']
BASIS = {SP: 'JAM', SE: 'BULANAN', SK: 'JAM', SS: 'BORONG'}
GANTI = {'mesin proses utama': 'lini ekstraksi dan pengepresan', 'pengering baru': 'pengering bahan bakar baru'}

# ------------------------------------------------------------------ penjualan (kg; Februari sepi, Maret ramai sesudah panen raya)
VOL = {  # (p, c): [Jan, Feb, Mar]
 (PT, 'pabrik pengguna'): [38000, 27000, 42000], (PT, 'distributor'): [14000, 10000, 16000],
 (MK, 'pabrik pengguna'): [24000, 17000, 27000], (MK, 'ekspor'): [20000, 9000, 24000],
 (JG, 'pabrik pengguna'): [45000, 33000, 50000], (JG, 'distributor'): [30000, 22000, 34000],
 (KC, 'distributor'): [16000, 12000, 18000], (KC, 'ekspor'): [12000, 8000, 15000],
}
HARGA = {(PT, 'pabrik pengguna'): 18500, (PT, 'distributor'): 19000, (MK, 'pabrik pengguna'): 12500, (MK, 'ekspor'): 13200,
         (JG, 'pabrik pengguna'): 9200, (JG, 'distributor'): 9500, (KC, 'distributor'): 13000, (KC, 'ekspor'): 14000}
DISKON = {'pabrik pengguna': .02, 'distributor': .05, 'ekspor': .01}
KLAIM = {'pabrik pengguna': .005, 'ekspor': .01}
RETUR = {'distributor': .01}

# ------------------------------------------------------------------ kapasitas dan jam
LINI = {SP: 1, SE: 2, SK: 1, SS: 1}
SHIFT = {SP: 2, SE: 2, SK: 2, SS: 2}
JAMSHIFT = {s: 8 for s in S}
HENTI = {SP: .04, SE: .08, SK: .06, SS: .03}
SHIFT_CAD = {SE: 1, SK: 1}
BIAYA_SHIFT = {SE: 24000000, SK: 15000000}
# rute produk (BP-SKEMA §14): minyak kasar tidak melalui pengeringan; penanda TIDAK_LEWAT = YA, dan isian tahap itu
# (susut air, jam mesin, jam orang, bahan bakar dan listrik pengering) tidak diisi. Pengganjal lama: susut air 1%.
TIDAK_LEWAT = {MK: [SK]}
JM = {  # jam mesin per kg masuk tahap: persiapan (L3), ekstraksi (L3), pengeringan (L3), sortasi dan kemas (L3); None = tidak dilalui
 PT: [.00040, .00155, .00150, .00080], MK: [.00060, .00280, None, .00070],
 JG: [.00045, .00112, .00120, .00075], KC: [.00080, .00084, .00140, .00120]}
# kg masuk per jam per lini, tanpa baris lapis 3: rata-rata bauran rencana Jan-Mar (kg masuk / jam mesin), dibulatkan ke bawah
# per 10 kg. Dulu diberi ruang (2.600 / 1.250 / 900 / 1.450) supaya CEK_KAP_UNIT tidak negatif di bulan shift tambahan;
# kini KAP_BULAN_EFEKTIF menghitung shift tambahan (BP-SKEMA §14), jadi ruang itu dicabut.
KAP_JAM = {SP: 2050, SE: 610, SK: 740, SS: 1210}
JO = {  # jam orang per kg masuk tahap
 PT: [.0012, .0010, .0008, .0030], MK: [.0015, .0016, None, .0025],
 JG: [.0010, .0008, .0007, .0028], KC: [.0030, .0008, .0009, .0045]}
KAPN = .85
ORANG_PER_LINI = {SP: 3, SE: 3, SK: 2, SS: 5}
HC_HARIAN = 12                                                  # HC LANGSUNG + harian >= kebutuhan operator (L1.9.CEK_HC)
TARIF_BORONG = {SS: 90}
TARIF_JAM = 21000

# ------------------------------------------------------------------ rendemen dan produk ikutan (lapis 3)
REND_PERSIAPAN = {PT: .85, MK: .92, JG: .80, KC: .70}
KOEF_KULIT = {PT: .13, MK: .07, JG: .18, KC: .28}
KADAR = {PT: .42, MK: .52, JG: .80, KC: .95}
SISA_AMPAS = {PT: .10, MK: .30, JG: .05, KC: .02}
KOEF_AMPAS = {PT: .30, MK: .03, JG: .15, KC: .04}
KOEF_BUNGKIL = {MK: .42}
SUSUT_AIR = {PT: .32, JG: .12, KC: .06}                         # minyak kasar tidak dikeringkan (TIDAK_LEWAT)
GRADE_UTAMA = {PT: .97, MK: .99, JG: .95, KC: .92}
GRADE_BAWAH = {PT: .025, MK: .005, JG: .04, KC: .07}
H_IKUTAN = {'ampas dan onggok': [700, 700, 750], 'bungkil': [3600, 3600, 3400], 'kulit dan kotoran': [150, 150, 150], 'grade bawah': [6500, 6500, 6500]}
OLAH_IKUTAN = {'ampas dan onggok': .15, 'bungkil': .08, 'kulit dan kotoran': .3, 'grade bawah': .05}
DIO_IKUTAN = {'ampas dan onggok': 3, 'bungkil': 10, 'kulit dan kotoran': 2, 'grade bawah': 15}

# ------------------------------------------------------------------ bahan, kemasan, energi
RESEP_BAHAN = {PT: 1, MK: 1, JG: F(102, 100), KC: F(101, 100)}
ISI_SAK = {PT: 25, MK: 20, JG: 25, KC: 25}                       # minyak dalam jeriken 20 kg
SAK_RUSAK = {PT: .01, MK: .005, JG: .015, KC: .01}
TAKARAN = {'bahan segar': .01, 'kemasan': .01}
RAFAKSI = .04
HARGA_BAHAN = [2600, 2600, 2450]                                 # harga turun di panen raya Maret
HARGA_KEMASAN = 6500
DIOB = {'bahan segar': 3, 'kemasan': 20}
AIR_KG = {PT: .006, MK: .001, JG: .002, KC: .003}               # m3 per kg masuk persiapan
LISTRIK_PROSES = {PT: .06, MK: .09, JG: .04, KC: .03}           # kWh per kg masuk ekstraksi
BBM_KERING = {PT: .22, JG: .12, KC: .10}               # kg bahan bakar per kg masuk pengering
LISTRIK_KERING = {PT: .015, JG: .012, KC: .015}       # tanpa baris lapis 3: diisi di sel engine
LISTRIK_KEMAS = {PT: .01, MK: .008, JG: .01, KC: .012}          # tanpa baris lapis 3: diisi di sel engine
HENERGI = {'bahan bakar pengering': 1100, 'listrik': 1450, 'air proses': 7000}

# ------------------------------------------------------------------ stok
HARI_WIP = {PT: 1, MK: 2, JG: 1, KC: 1}
HARI_STOK = {PT: 10, MK: 12, JG: 8, KC: 14}
SUSUT_OPNAME = {PT: .004, MK: .002, JG: .006, KC: .008}
LUAS = {PT: 700, MK: 450, JG: 600, KC: 350}

# ------------------------------------------------------------------ overhead pabrik
POOL_DASAR = {'LISTRIK': 16000000, 'AIR': 7000000, 'PEML_MESIN': 10000000, 'PEML_BANG': 4000000, 'RT_PABRIK': 3000000, 'MUTU': 7000000, 'ASURANSI_PABRIK': 2500000}
POOL_TARIF = {'LISTRIK': 16000, 'AIR': 3500, 'PEML_MESIN': 9000}     # per jam mesin
POOL_VAR = {'SDM tidak langsung': .2, 'listrik pabrik': .6, 'air dan utilitas': .5, 'pemeliharaan mesin': .4, 'mutu dan sanitasi': .3}

# ------------------------------------------------------------------ lapis umum: penyesuaian terhadap PRD-01
AX, AK = 'lini ekstraksi dan pengepresan', 'pengering bahan bakar baru'
L1_UBAH = {
 ('L1.9.TARIF_JAM_HARIAN', ''): TARIF_JAM,
 ('L1.9.HC_DASAR', 'k=LANGSUNG'): 22, ('L1.9.GAJI_POKOK', 'k=LANGSUNG'): 3900000,
 ('L1.9.HC_DASAR', 'k=TIDAK_LANGSUNG'): 8, ('L1.9.GAJI_POKOK', 'k=TIDAK_LANGSUNG'): 3800000,
 ('L1.9.HC_DASAR', 'k=STAF_PABRIK'): 5, ('L1.9.HC_DASAR', 'k=JUAL'): 6, ('L1.9.HC_DASAR', 'k=UMUM'): 6,
 ('L1.9.IMBALAN_KERJA', ''): 6000000, ('L1.9.BAYAR_PESANGON', ''): 8000000,
 ('L1.8.PROMOSI_DASAR', ''): 12000000,
 ('L1.10.SEWA_KANTOR_DASAR', 'd=keuangan dan umum'): 8000000, ('L1.10.PROFESIONAL_DASAR', 'd=keuangan dan umum'): 15000000,
 ('L1.10.ATK_DASAR', 'd=keuangan dan umum'): 2000000,
 ('L1.11.UMUR', 'a=' + AX): 120, ('L1.11.HARGA_AWAL', 'a=' + AX): 3000000000, ('L1.11.AKUM_AWAL', 'a=' + AX): 1100000000,
 ('L1.11.TGL', 'a=' + AX): '2021-07',
 ('L1.11.UMUR', 'a=' + AK): 96, ('L1.11.NILAI_SISA', 'a=' + AK): 50000000,
 ('L1.11.NILAI_SISA', 'a=kendaraan distribusi'): 80000000, ('L1.11.HARGA_AWAL', 'a=kendaraan distribusi'): 480000000,
 ('L1.11.AKUM_AWAL', 'a=kendaraan distribusi'): 200000000,
 ('L1.11.HARGA_AWAL', 'a=peralatan kantor'): 60000000, ('L1.11.AKUM_AWAL', 'a=peralatan kantor'): 30000000,
 ('L1.11.HASIL_JUAL', 'a=kendaraan distribusi'): 260000000,
 ('L1.12.BAYAR_SEWA', 'l=gudang barang jadi'): 20000000, ('L1.12.PREPAID_BAYAR', ''): 24000000,
 ('L1.12.ANGSURAN', 'f=kredit investasi'): 30000000, ('L1.12.PLAFON', 'f=rekening koran'): 1000000000, ('L1.12.KAS_MIN', ''): 350000000,
 ('L1.13.PPH25', ''): 25000000, ('L1.13.KOREKSI', ''): 4000000, ('L1.15.PDPT_BUNGA', ''): 500000, ('L1.15.LAIN_LAIN', ''): 2000000,
 ('L1.13.DIVIDEN', ''): 150000000,
}
L1_CAPEX = {'2027-01': 300000000, '2027-02': 200000000}            # pengering bahan bakar baru
KANAL_L1 = {  # per kanal: kirim per kg, komisi, listing per bulan, CKPN, DSO, porsi kena PPN
 'pabrik pengguna': (350, 0, 0, .01, 45, 1), 'distributor': (450, .015, 6000000, .02, 30, 1), 'ekspor': (600, .02, 0, .005, 60, 0)}

# ------------------------------------------------------------------ saldo pembuka 31 Des 2026
STOK0 = {'bahan segar': (75000, 75000 * 2700), 'kemasan': (9000, 9000 * 6500)}            # m: (unit, nilai)
WIP0 = {PT: 18000000, MK: 30000000, JG: 15000000, KC: 12000000}
FG0 = {PT: (26000, 26000 * 14500), MK: (24000, 24000 * 6800), JG: (29000, 29000 * 6500), KC: (18000, 18000 * 7600)}
IK0 = {'ampas dan onggok': (25000, 25000 * 595), 'bungkil': (7000, 7000 * 3300), 'kulit dan kotoran': (4000, 4000 * 105), 'grade bawah': (5000, 5000 * 6175)}
PIUTANG0 = {'pabrik pengguna': 1450000000, 'distributor': 610000000, 'ekspor': 1150000000}
O = dict(kas=700000000, prepaid=12000000, akrual=30000000, utang_bahan=700000000, utang_lain=140000000, imbalan=240000000, ppn=40000000,
         modal=2000000000, ki=1800000000, rk=150000000,
         gaji={'LANGSUNG': 32000000, 'TIDAK_LANGSUNG': 5000000, 'STAF_PABRIK': 6000000, 'JUAL': 5800000, 'UMUM': 9200000},
         bpjs={'LANGSUNG': 2900000, 'TIDAK_LANGSUNG': 1100000, 'STAF_PABRIK': 1200000, 'JUAL': 1400000, 'UMUM': 1900000},
         thr={'LANGSUNG': 66000000, 'TIDAK_LANGSUNG': 20000000, 'STAF_PABRIK': 28000000, 'JUAL': 27000000, 'UMUM': 42000000})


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
    add(r['id'], x, r['periode'], L1_UBAH.get(k, r['nilai']))
for t, v in L1_CAPEX.items(): add('L1.11.CAPEX', 'a=' + AK, t, v)
for c, (kirim, kom, lst, ck, dso, ppn) in KANAL_L1.items():
    add('L1.8.KIRIM_UNIT', ix(c=c), '*', kirim)
    if kom: add('L1.8.KOMISI_PCT', ix(c=c), '*', kom)
    if lst:
        for t in T: add('L1.8.LISTING', ix(c=c), t, lst)
    add('L1.14.CKPN_PCT', ix(c=c), '*', ck); add('L1.14.DSO', ix(c=c), '*', dso); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', ppn)

# engine E3 dan lapis khusus: isi pada lapis paling khusus
for (p, c), vs in VOL.items():
    for t, v in zip(T, vs): add(E + 'VOL_JUAL', ix(p=p, c=c), t, v)
for (p, c), h in HARGA.items():
    add(E + 'HARGA', ix(p=p, c=c), '*', h); add(E + 'DISKON_PCT', ix(p=p, c=c), '*', DISKON[c])
    if c in KLAIM: add(E + 'KLAIM_PCT', ix(p=p, c=c), '*', KLAIM[c])
    if c in RETUR: add(E + 'RETUR_PCT', ix(p=p, c=c), '*', RETUR[c])
for b in B:
    addt(K3 + 'HARGA_IKUTAN_L3', ix(b=b), H_IKUTAN[b]); add(K3 + 'BIAYA_OLAH_IKUTAN', ix(b=b), '*', OLAH_IKUTAN[b])
    add(E + 'DIO_IKUTAN', ix(b=b), '*', DIO_IKUTAN[b])
for s in S:
    add(E + 'LINI', ix(s=s), '*', LINI[s]); add(E + 'SHIFT', ix(s=s), '*', SHIFT[s]); add(E + 'JAM_SHIFT', ix(s=s), '*', JAMSHIFT[s])
    add(E + 'BASIS_UPAH', ix(s=s), '*', BASIS[s]); add(K3 + 'HENTI_TAHAP', ix(s=s), '*', HENTI[s]); add(E + 'KAP_JAM', ix(s=s), '*', KAP_JAM[s])
    add(E + 'ORANG_PER_LINI', ix(s=s), '*', ORANG_PER_LINI[s])
add(E + 'HC_HARIAN', '', '*', HC_HARIAN)
for s, v in SHIFT_CAD.items(): add(E + 'SHIFT_CADANGAN', ix(s=s), '*', v)
for s, v in BIAYA_SHIFT.items(): add(E + 'BIAYA_SHIFT_DASAR', ix(s=s), '*', v)
JM_L3 = dict(zip(S, ['JAM_PERSIAPAN', 'JAM_EKSTRAKSI', 'JAM_KERING', 'JAM_KEMAS']))
for p in P:
    for s, v in zip(S, JM[p]):
        if v is not None: add(K3 + JM_L3[s], ix(p=p), '*', v)
    for s, v in zip(S, JO[p]):
        if v is not None: add(K3 + 'JAM_ORANG_TAHAP', ix(p=p, s=s), '*', v)
    for s in TIDAK_LEWAT.get(p, []): add(E + 'TIDAK_LEWAT', ix(p=p, s=s), '*', 'YA')
add(K3 + 'KAP_NORMAL_L3', '', '*', KAPN)
for s, v in TARIF_BORONG.items(): add(E + 'TARIF_BORONG', ix(s=s), '*', v)
for p in P:
    add(K3 + 'REND_PERSIAPAN', ix(p=p), '*', REND_PERSIAPAN[p]); add(K3 + 'KOEF_KULIT', ix(p=p), '*', KOEF_KULIT[p])
    add(K3 + 'KADAR_UTAMA', ix(p=p), '*', KADAR[p]); add(K3 + 'SISA_AMPAS', ix(p=p), '*', SISA_AMPAS[p]); add(K3 + 'KOEF_AMPAS', ix(p=p), '*', KOEF_AMPAS[p])
    if p in KOEF_BUNGKIL: add(K3 + 'KOEF_BUNGKIL', ix(p=p), '*', KOEF_BUNGKIL[p])
    if p in SUSUT_AIR: add(K3 + 'SUSUT_AIR', ix(p=p), '*', SUSUT_AIR[p])
    add(K3 + 'PORSI_GRADE_UTAMA', ix(p=p), '*', GRADE_UTAMA[p]); add(K3 + 'KOEF_GRADE_BAWAH', ix(p=p), '*', GRADE_BAWAH[p])
    add(K3 + 'RESEP_BAHAN', ix(p=p), '*', RESEP_BAHAN[p]); add(K3 + 'ISI_SAK', ix(p=p), '*', ISI_SAK[p]); add(K3 + 'SAK_RUSAK', ix(p=p), '*', SAK_RUSAK[p])
    add(K3 + 'AIR_PROSES_KG', ix(p=p), '*', AIR_KG[p]); add(K3 + 'LISTRIK_PROSES', ix(p=p), '*', LISTRIK_PROSES[p])
    if p in BBM_KERING: add(K3 + 'BBM_KERING', ix(p=p), '*', BBM_KERING[p])
    if p in LISTRIK_KERING: add(E + 'ENERGI_UNIT', ix(p=p, s=SK, j='listrik'), '*', LISTRIK_KERING[p])
    add(E + 'ENERGI_UNIT', ix(p=p, s=SS, j='listrik'), '*', LISTRIK_KEMAS[p])
    add(E + 'HARI_WIP', ix(p=p), '*', HARI_WIP[p]); add(K3 + 'HARI_STOK_JADI', ix(p=p), '*', HARI_STOK[p])
    add(K3 + 'SUSUT_OPNAME', ix(p=p), '*', SUSUT_OPNAME[p]); add(E + 'LUAS_PRODUK', ix(p=p), '*', LUAS[p])
for m, v in TAKARAN.items(): add(E + 'SELISIH_PAKAI', ix(m=m), '*', v)
add(K3 + 'RAFAKSI', '', '*', RAFAKSI); addt(K3 + 'HARGA_BAHAN_L3', '', HARGA_BAHAN); add(K3 + 'HARGA_KEMASAN', '', '*', HARGA_KEMASAN)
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
sa('L1.12.ROU', ix(l='gudang barang jadi'), 0); sa('L1.12.LIAB_SEWA', ix(l='gudang barang jadi'), 0)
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
for r in csv.DictReader(open(OUT + '/paket/registry-L2-E3.csv', encoding='utf-8')):   # DAFTAR-INPUT.csv dibuat sebelum penanda rute
    if r['id'] == E + 'TIDAK_LEWAT' and r['id'] not in di: di[r['id']] = r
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
reg = list(csv.DictReader(open(OUT + '/paket/registry-L3-PRD-12.csv', encoding='utf-8')))
isi_engine = {(i, x) for i, x, _, _ in IS if i.startswith(E)}
for r in reg:
    for tuj in filter(None, [r['masuk_ke']]):
        mm = re.match(r'(L2\.E3\.\w+)(?:\[(.*)\])?', tuj); tid, sel = mm.group(1), mm.group(2) or ''
        tetap = dict(kv.split('=', 1) for kv in sel.split(',') if '=' in kv)
        for i, x in isi_engine:
            if i != tid: continue
            dx = dict(kv.split('=', 1) for kv in x.split('|') if kv)
            assert not all(dx.get(k) == v for k, v in tetap.items()), ('isi di lapis 3', i, x, r['id'])
# semua ASUMSI lapis 3 terisi
l3_asumsi = {r['id'] for r in reg if r['tipe'] == 'ASUMSI'}
kosong = l3_asumsi - {i for i, *_ in IS}
assert not kosong, kosong
print('isian', len(IS), '| saldo_awal', len(SA), '| tb_awal', len(TB0), 'jumlah', sum(F(v) for _, v in TB0), '| saldo laba pembuka', num(laba))
