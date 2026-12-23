# Menulis masukan REKAAN PRD-11 (penggilingan padi dan gandum rekaan), tiga bulan BP Jan-Mar 2027.
# Lapis umum berangkat dari masukan PRD-01 (disalin, anggota dan besaran disesuaikan); isian engine E3 dan lapis khusus ditulis baru.
# Paket ini TIDAK punya kunci hitung tangan. Pakai: python3 -I tulis_masukan.py
import csv, os, re
from fractions import Fraction as F

ASAL = '/home/claude/backtest/PRD-01/masukan'
OUT = '/home/claude/backtest/PRD-11'
MAS = OUT + '/masukan'
T = ['2027-01', '2027-02', '2027-03']
K3, E = 'L3.PRD11.', 'L2.E3.'

# ------------------------------------------------------------------ anggota
BR, TP = 'beras sosoh kemasan', 'tepung terigu kemasan'
P = [BR, TP]
C = ['distributor dan grosir', 'industri pengguna', 'ritel modern']
S = ['pembersihan dan pengeringan', 'pecah kulit atau tempering', 'penyosohan atau penggilingan roller', 'sortasi dan grading', 'pengemasan']  # urutan alir
KER, PEC, GIL, SOR, KEM = S
M = ['gabah', 'gandum', 'kemasan']
B = ['menir', 'dedak', 'sekam', 'beras patah', 'bran dan pollard']
J = ['listrik', 'bahan bakar pengering']
BASIS = {KER: 'JAM', PEC: 'BULANAN', GIL: 'BULANAN', SOR: 'JAM', KEM: 'BORONG'}
GANTI = {'mesin proses utama': 'lini penggilingan', 'pengering baru': 'pengering gabah baru', 'kendaraan distribusi': 'truk distribusi',
         'gudang barang jadi': 'gudang gabah sewaan'}          # anggota lapis umum PRD-01 yang dinamai ulang

# ------------------------------------------------------------------ penjualan (kg; Februari pendek dan sepi, Maret ramai)
VOL = {  # (p, c): [Jan, Feb, Mar]
 (BR, 'distributor dan grosir'): [120000, 84000, 132000], (BR, 'industri pengguna'): [40000, 29000, 44000], (BR, 'ritel modern'): [30000, 21000, 34000],
 (TP, 'distributor dan grosir'): [110000, 78000, 121000], (TP, 'industri pengguna'): [130000, 95000, 140000], (TP, 'ritel modern'): [15000, 10500, 17000],
}
HARGA = {BR: [13900, 14200, 15800], TP: [9300, 9000, 11200]}        # urut kanal C
DISKON = {'distributor dan grosir': .03, 'industri pengguna': .01, 'ritel modern': .08}
KLAIM = {'ritel modern': .005}
RETUR = {'distributor dan grosir': .005, 'ritel modern': .01}

# ------------------------------------------------------------------ kapasitas (tahap penentu: pengeringan)
LINI = {KER: 1, PEC: 1, GIL: 2, SOR: 1, KEM: 2}
SHIFT = {s: 2 for s in S}
JAMSHIFT = {s: 8 for s in S}
HENTI = {KER: .08, PEC: .05, GIL: .06, SOR: .04, KEM: .03}
SHIFT_CAD = {KER: 1}
BIAYA_SHIFT = {KER: 18000000}
JAM_KERING_BR = [.0007, .0007, .00095]           # gabah panen raya Maret lebih basah: jam pengering naik
JM = {BR: [.0007, .00045, .0008, .0004, .0005],    # jam mesin per kg masuk tahap
      TP: [.0003, .0004, .0009, .0002, .0003]}
JO = {BR: [.0015, .001, .0012, .0012, .002],         # jam orang per kg masuk tahap
      TP: [.0006, .0008, .0012, .0004, .0015]}
KAPN = .8
ORANG_PER_LINI = {KER: 2, PEC: 2, GIL: 2, SOR: 2, KEM: 3}
HC_HARIAN = 12
TARIF_BORONG = {KEM: 45}
TARIF_JAM = 21000

# ------------------------------------------------------------------ rendemen dan produk ikutan (per p; Maret panen raya: gabah basah)
SUSUT_KERING = {BR: [.03, .03, .045], TP: [.012, .012, .012]}
REND_PECAH = {BR: .78, TP: 1}                          # tempering: air tidak dapat menaikkan rendemen di atas 1 (lihat CATATAN)
KOEF_SEKAM = {BR: .2}
REND_GILING = {BR: .88, TP: .76}
KOEF_MENIR = {BR: .02}
KOEF_DEDAK = {BR: .09}
KOEF_BRAN = {TP: .235}
PORSI_KEPALA = {BR: .86, TP: .995}
KOEF_PATAH = {BR: .13}
ISI_SAK = {BR: 5, TP: 25}
SAK_RUSAK = {BR: .01, TP: .005}
SELISIH_ISI = {BR: .004, TP: .003}
REJECT_KEMAS = {BR: .005, TP: .004}
H_IKUTAN = {'menir': [7000, 7000, 6800], 'dedak': [3600, 3600, 3200], 'sekam': [300, 300, 300], 'beras patah': [9800, 9800, 9500], 'bran dan pollard': [3300, 3300, 3300]}
OLAH_IKUTAN = {'menir': .05, 'dedak': .08, 'sekam': .2, 'beras patah': .05, 'bran dan pollard': .06}
DIO_IKUTAN = {'menir': 5, 'dedak': 7, 'sekam': 3, 'beras patah': 5, 'bran dan pollard': 7}

# ------------------------------------------------------------------ bahan dan energi
RESEP_GABAH, RESEP_GANDUM = 1, 1
REFRAKSI_GABAH = [.03, .03, .06]
REFRAKSI_GANDUM = .005
HARGA_GABAH = [7300, 7500, 6600]
HARGA_GANDUM = 5350
HARGA_KARUNG = 1800
DIOB = {'gabah': [20, 20, 35], 'gandum': [25, 25, 25], 'kemasan': [30, 30, 30]}
BBM_KERING = {BR: .04}
LISTRIK_GILING = {BR: .03, TP: .05}
LISTRIK_LAIN = {BR: {KER: .008, PEC: .015, SOR: .006, KEM: .004}, TP: {KER: .006, PEC: .01, SOR: .004, KEM: .003}}  # tanpa baris lapis 3
HENERGI = {'listrik': 1450, 'bahan bakar pengering': 2500}

# ------------------------------------------------------------------ stok
HARI_WIP = {BR: 1, TP: 1}
HARI_STOK = {BR: 10, TP: 8}
SUSUT_OPNAME = {BR: .003, TP: .002}
LUAS = {BR: 600, TP: 500}

# ------------------------------------------------------------------ overhead pabrik
POOL_DASAR = {'LISTRIK': 15000000, 'AIR': 3000000, 'PEML_MESIN': 12000000, 'PEML_BANG': 4000000, 'RT_PABRIK': 3000000, 'MUTU': 6000000, 'ASURANSI_PABRIK': 2500000}
POOL_TARIF = {'LISTRIK': 25000, 'AIR': 2000, 'PEML_MESIN': 15000}     # per jam mesin
POOL_VAR = {'SDM tidak langsung': .2, 'listrik pabrik': .6, 'air dan utilitas': .5, 'pemeliharaan mesin': .4, 'mutu dan sanitasi': .3}

# ------------------------------------------------------------------ lapis umum: penyesuaian terhadap PRD-01
L1_UBAH = {  # (id, indeks PRD-01 sesudah ganti nama): nilai baru untuk semua periode yang ada
 ('L1.9.TARIF_JAM_HARIAN', ''): TARIF_JAM,
 ('L1.9.HC_DASAR', 'k=LANGSUNG'): 20, ('L1.9.GAJI_POKOK', 'k=LANGSUNG'): 3600000,
 ('L1.9.HC_DASAR', 'k=TIDAK_LANGSUNG'): 6, ('L1.9.GAJI_POKOK', 'k=TIDAK_LANGSUNG'): 3500000,
 ('L1.9.HC_DASAR', 'k=STAF_PABRIK'): 4, ('L1.9.HC_DASAR', 'k=JUAL'): 5, ('L1.9.HC_DASAR', 'k=UMUM'): 5,
 ('L1.9.IMBALAN_KERJA', ''): 5000000, ('L1.9.BAYAR_PESANGON', ''): 6000000,
 ('L1.8.PROMOSI_DASAR', ''): 12000000,
 ('L1.10.SEWA_KANTOR_DASAR', 'd=keuangan dan umum'): 7000000, ('L1.10.PROFESIONAL_DASAR', 'd=keuangan dan umum'): 12000000,
 ('L1.10.ATK_DASAR', 'd=keuangan dan umum'): 1500000,
 ('L1.11.UMUR', 'a=lini penggilingan'): 120, ('L1.11.HARGA_AWAL', 'a=lini penggilingan'): 4500000000, ('L1.11.AKUM_AWAL', 'a=lini penggilingan'): 1500000000,
 ('L1.11.TGL', 'a=lini penggilingan'): '2021-06',
 ('L1.11.UMUR', 'a=pengering gabah baru'): 96, ('L1.11.NILAI_SISA', 'a=pengering gabah baru'): 50000000,
 ('L1.11.NILAI_SISA', 'a=truk distribusi'): 80000000, ('L1.11.HARGA_AWAL', 'a=truk distribusi'): 600000000,
 ('L1.11.AKUM_AWAL', 'a=truk distribusi'): 250000000,
 ('L1.11.HARGA_AWAL', 'a=peralatan kantor'): 80000000, ('L1.11.AKUM_AWAL', 'a=peralatan kantor'): 40000000,
 ('L1.11.HASIL_JUAL', 'a=truk distribusi'): 300000000,
 ('L1.12.BAYAR_SEWA', 'l=gudang gabah sewaan'): 30000000, ('L1.12.PREPAID_BAYAR', ''): 24000000,
 ('L1.12.ANGSURAN', 'f=kredit investasi'): 40000000, ('L1.12.PLAFON', 'f=rekening koran'): 2000000000, ('L1.12.KAS_MIN', ''): 600000000,
 ('L1.13.PORSI_PPN_MASUKAN', ''): .45,                 # gabah petani tanpa PPN masukan; gandum dan kemasan ber-PPN
 ('L1.13.PPH25', ''): 40000000, ('L1.13.KOREKSI', ''): 4000000, ('L1.15.PDPT_BUNGA', ''): 500000, ('L1.15.LAIN_LAIN', ''): 2000000,
 ('L1.13.DIVIDEN', ''): 300000000,
}
L1_CAPEX = {'2027-01': 300000000, '2027-02': 200000000}            # pengering gabah baru
KANAL_L1 = {  # per kanal: kirim per kg, komisi, listing per bulan, CKPN, DSO, porsi kena PPN (beras dibebaskan PPN; porsi = bagian tepung)
 'distributor dan grosir': (180, .01, 0, .015, 21, .4), 'industri pengguna': (120, 0, 0, .01, 30, .65), 'ritel modern': (350, 0, 12000000, .005, 45, .3)}

# ------------------------------------------------------------------ saldo pembuka 31 Des 2026
STOK0 = {  # m: (unit, nilai)
 'gabah': (230000, 230000 * 7450), 'gandum': (290000, 290000 * 5390), 'kemasan': (50000, 50000 * 1800)}
WIP0 = {BR: 70000000, TP: 55000000}
FG0 = {BR: (115000, 115000 * 11700), TP: (115000, 115000 * 6900)}
IK0 = {'menir': (1200, 1200 * 6650), 'dedak': (6000, 6000 * 3300), 'sekam': (4000, 4000 * 240), 'beras patah': (4300, 4300 * 9300), 'bran dan pollard': (19000, 19000 * 3100)}
PIUTANG0 = {'distributor dan grosir': 1750000000, 'industri pengguna': 1700000000, 'ritel modern': 850000000}
O = dict(kas=1200000000, prepaid=12000000, akrual=45000000, utang_bahan=2600000000, utang_lain=250000000, imbalan=300000000, ppn=60000000,
         modal=3000000000, ki=2500000000, rk=500000000,
         gaji={'LANGSUNG': 13000000, 'TIDAK_LANGSUNG': 3500000, 'STAF_PABRIK': 5300000, 'JUAL': 5000000, 'UMUM': 8300000},
         bpjs={'LANGSUNG': 2500000, 'TIDAK_LANGSUNG': 800000, 'STAF_PABRIK': 1100000, 'JUAL': 1300000, 'UMUM': 1700000},
         thr={'LANGSUNG': 55000000, 'TIDAK_LANGSUNG': 15000000, 'STAF_PABRIK': 24000000, 'JUAL': 22000000, 'UMUM': 37000000})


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
for t, v in L1_CAPEX.items(): add('L1.11.CAPEX', 'a=pengering gabah baru', t, v)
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
    add(E + 'BASIS_UPAH', ix(s=s), '*', BASIS[s]); add(K3 + 'HENTI_TAHAP', ix(s=s), '*', HENTI[s])
    # kapasitas input per jam per lini pada campuran desain 1:1 menurut berat masuk, jam mesin kondisi normal (spesifikasi):
    # kebalikan rata-rata jam mesin per kg kedua produk. Dulu kebalikan jam produk tercepat ("diberi ruang") supaya CEK_KAP_UNIT
    # tidak negatif di bulan shift tambahan; sejak BP-SKEMA §14 cek itu memakai KAP_BULAN_EFEKTIF (dicabut Des 2026, CATATAN-PAKET)
    add(E + 'KAP_JAM', ix(s=s), '*', round(len(P) / sum(JM[p][S.index(s)] for p in P)))
for s, v in ORANG_PER_LINI.items(): add(E + 'ORANG_PER_LINI', ix(s=s), '*', v)
add(E + 'HC_HARIAN', '', '*', HC_HARIAN)
for s, v in SHIFT_CAD.items(): add(E + 'SHIFT_CADANGAN', ix(s=s), '*', v)
for s, v in BIAYA_SHIFT.items(): add(E + 'BIAYA_SHIFT_DASAR', ix(s=s), '*', v)
L3JAM = {KER: 'JAM_KERING', PEC: 'JAM_PECAH', GIL: 'JAM_GILING', SOR: 'JAM_SORTASI'}
for p in P:
    for s, v in zip(S, JM[p]):
        if s == KER and p == BR: addt(K3 + 'JAM_KERING', ix(p=p), JAM_KERING_BR)
        elif s in L3JAM: add(K3 + L3JAM[s], ix(p=p), '*', v)
        else: add(E + 'JAM_MESIN_UNIT', ix(p=p, s=s), '*', v)
    for s, v in zip(S, JO[p]): add(K3 + 'JAM_ORANG_TAHAP', ix(p=p, s=s), '*', v)
add(K3 + 'KAP_NORMAL_L3', '', '*', KAPN)
for s, v in TARIF_BORONG.items(): add(E + 'TARIF_BORONG', ix(s=s), '*', v)
for p in P:
    addt(K3 + 'SUSUT_KERING', ix(p=p), SUSUT_KERING[p])
    add(K3 + 'REND_PECAH', ix(p=p), '*', REND_PECAH[p]); add(K3 + 'REND_GILING', ix(p=p), '*', REND_GILING[p])
    add(K3 + 'PORSI_KEPALA', ix(p=p), '*', PORSI_KEPALA[p])
    for nama, d in (('KOEF_SEKAM', KOEF_SEKAM), ('KOEF_MENIR', KOEF_MENIR), ('KOEF_DEDAK', KOEF_DEDAK), ('KOEF_BRAN', KOEF_BRAN), ('KOEF_PATAH', KOEF_PATAH),
                    ('BBM_KERING', BBM_KERING)):
        if p in d: add(K3 + nama, ix(p=p), '*', d[p])
    add(K3 + 'LISTRIK_GILING', ix(p=p), '*', LISTRIK_GILING[p])
    for s, v in LISTRIK_LAIN[p].items(): add(E + 'ENERGI_UNIT', ix(p=p, s=s, j='listrik'), '*', v)
    add(K3 + 'ISI_SAK', ix(p=p), '*', ISI_SAK[p]); add(K3 + 'SAK_RUSAK', ix(p=p), '*', SAK_RUSAK[p])
    add(K3 + 'SELISIH_ISI', ix(p=p), '*', SELISIH_ISI[p]); add(K3 + 'REJECT_KEMAS', ix(p=p), '*', REJECT_KEMAS[p])
    add(E + 'HARI_WIP', ix(p=p), '*', HARI_WIP[p]); add(K3 + 'HARI_STOK_JADI', ix(p=p), '*', HARI_STOK[p])
    add(K3 + 'SUSUT_OPNAME', ix(p=p), '*', SUSUT_OPNAME[p]); add(E + 'LUAS_PRODUK', ix(p=p), '*', LUAS[p])
add(K3 + 'RESEP_GABAH', '', '*', RESEP_GABAH); add(K3 + 'RESEP_GANDUM', '', '*', RESEP_GANDUM)
addt(K3 + 'REFRAKSI_GABAH', '', REFRAKSI_GABAH); add(K3 + 'REFRAKSI_GANDUM', '', '*', REFRAKSI_GANDUM)
addt(K3 + 'HARGA_GABAH', '', HARGA_GABAH); add(K3 + 'HARGA_GANDUM', '', '*', HARGA_GANDUM); add(K3 + 'HARGA_KARUNG', '', '*', HARGA_KARUNG)
for m in M: addt(E + 'DIO_BAHAN', ix(m=m), DIOB[m])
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
sa('L1.12.ROU', ix(l='gudang gabah sewaan'), 0); sa('L1.12.LIAB_SEWA', ix(l='gudang gabah sewaan'), 0)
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
# anggota lapis 3 sama dengan catatan baris DIMENSI registry
reg = list(csv.DictReader(open(OUT + '/paket/registry-L3-PRD-11.csv', encoding='utf-8')))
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
# semua input ASUMSI lapis 3 terisi, kecuali yang tidak bermakna (dicatat di CATATAN-PAKET)
asumsi3 = [r['id'] for r in reg if r['tipe'] == 'ASUMSI']
kosong = [i for i in asumsi3 if i not in {q[0] for q in IS}]
assert not kosong, kosong
print('isian', len(IS), '| saldo_awal', len(SA), '| tb_awal', len(TB0), 'jumlah', sum(F(v) for _, v in TB0), '| saldo laba pembuka', num(laba),
      '| ASUMSI lapis 3 terisi', len(asumsi3))
