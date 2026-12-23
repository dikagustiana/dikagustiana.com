# Menulis masukan REKAAN PRD-45 (tambang terbuka batubara atau bijih rekaan dengan kontraktor penambangan dan angkutan,
# crushing dan blending sendiri, pemuatan di pelabuhan sendiri), tiga bulan BP Jan-Mar 2027.
# Lapis umum berangkat dari masukan PRD-01 (disalin, anggota dan besaran disesuaikan); isian engine E3 dan lapis khusus ditulis baru.
# Paket ini TIDAK punya kunci hitung tangan. Pakai: python3 -I tulis_masukan.py
import csv, os, re
from fractions import Fraction as F

ASAL = '/home/claude/backtest/PRD-01/masukan'
OUT = '/home/claude/backtest/PRD-45'
MAS = OUT + '/masukan'
T = ['2027-01', '2027-02', '2027-03']
K3, E = 'L3.PRD45.', 'L2.E3.'

# ------------------------------------------------------------------ anggota (urutan sama dengan catatan baris DIMENSI registry)
UT, RD = P = ['produk kualitas utama', 'produk blending kualitas rendah']
KON, SPOT = C = ['kontrak pembeli utama', 'pembeli spot']
S = ['penggalian dan grade control', 'crushing screening dan blending', 'hauling dan stockpile pelabuhan', 'pemuatan dan tonase final']  # urutan alir
GAL, CRU, HAU, LOD = S
JASA, ANGKUT = M = ['jasa penambangan dan pengupasan', 'jasa angkutan']
LG = 'low grade dan fines terjual'
B = [LG]
SOLAR, LIS = J = ['solar dan genset', 'listrik']
BASIS = {GAL: 'BULANAN', CRU: 'BULANAN', HAU: 'JAM', LOD: 'BORONG'}
GANTI = {'mesin proses utama': 'crusher dan conveyor', 'pengering baru': 'genset baru', 'kendaraan distribusi': 'kendaraan sarana tambang',
         'gudang barang jadi': 'lahan stockpile pelabuhan sewaan'}          # anggota lapis umum PRD-01 yang dinamai ulang

# ------------------------------------------------------------------ penjualan (ton; Februari musim hujan: angkut dan muat tertahan, Maret pulih)
VOL = {  # (p, c): [Jan, Feb, Mar]   -> L3 TARGET_JUAL
 (UT, KON): [14000, 11000, 16000], (UT, SPOT): [3000, 2000, 4000],
 (RD, KON): [4000, 3500, 4500], (RD, SPOT): [2000, 1500, 2500],
}
HARGA_ACUAN = [1050000, 1020000, 1080000]     # per ton pada kualitas acuan
KUALITAS_ACUAN = 6000
KUALITAS_RENCANA = {UT: 5300, RD: 4400}
KUALITAS_JUAL = {UT: 5200, RD: 4300}           # dilusi terhadap rencana
PREMI_KANAL = {(UT, SPOT): .03, (RD, KON): -.02, (RD, SPOT): .01}
DISKON = {KON: .005}
KLAIM = {SPOT: .008}
TARIF_ROYALTI = .07
HARI_BAYAR_ROYALTI = 20
KUOTA_RKAB = 30000                              # ton per bulan
KAP_ANGKUT = 32000
CADANGAN = [5000000, 4975000, 4955000]          # cadangan tersisa awal bulan (ton)

# ------------------------------------------------------------------ penambangan oleh kontraktor
STRIP_RATIO = [7, 7.4, 6.8]                    # bcm per ton masuk penggalian
TARIF_OB = 32000                               # Rp per bcm
ESKALASI_BBM = [.02, .02, .035]
TARIF_GALI = 22000
RESEP_JASA = {UT: 1, RD: 1}
TARIF_ANGKUT = 95000
ANGKUT_TON = {UT: 1, RD: 1}

# ------------------------------------------------------------------ kapasitas (tahap penentu: crushing)
LINI = {GAL: 3, CRU: 1, HAU: 1, LOD: 1}
SHIFT = {GAL: 2, CRU: 1, HAU: 1, LOD: 1}
JAMSHIFT = {s: 10 for s in S}
KAP_JAM = {GAL: 200, CRU: 130, HAU: 400, LOD: 800}   # ton masuk per jam per lini
HENTI = {GAL: [.2, .3, .2], CRU: [.15, .2, .15], HAU: .1, LOD: .1}   # Februari: hujan
JAM_CRUSH = {UT: F(1, 130), RD: F(1, 120)}
JAM_HAUL = {UT: F(1, 400), RD: F(1, 400)}
JAM_LOAD = {UT: F(1, 800), RD: F(1, 800)}
JO = {GAL: .002, CRU: .012, HAU: .004, LOD: .003}   # jam orang per ton masuk tahap, kedua produk
SHIFT_CAD = {CRU: 1}
BIAYA_SHIFT = {CRU: 60000000}
KAPN = .85
ORANG_PER_LINI = {GAL: 2, CRU: 6, HAU: 4, LOD: 5}
HC_HARIAN = 15
TARIF_BORONG = {LOD: 1200}
TARIF_JAM = 25000

# ------------------------------------------------------------------ rendemen dan produk ikutan
REND_GALI, KOEF_LOWGRADE = {UT: .95, RD: .93}, {UT: .03, RD: .05}
REND_CRUSH, KOEF_FINES = {UT: .92, RD: .90}, {UT: .04, RD: .06}
REND_HAUL, REND_LOAD = {UT: .995, RD: .993}, {UT: .998, RD: .997}
H_IKUTAN = 350000
OLAH_IKUTAN = .1
DIO_IKUTAN = 15

# ------------------------------------------------------------------ energi pengolahan
SOLAR_CRUSH, LISTRIK_CRUSH = {UT: .9, RD: 1.0}, {UT: 2.5, RD: 2.8}
H_SOLAR, H_LISTRIK = [13500, 13500, 14200], 1450

# ------------------------------------------------------------------ stok
HARI_ROM = {UT: 3, RD: 3}
HARI_STOK = {UT: 10, RD: 12}
SUSUT_OPNAME = {UT: .003, RD: .005}
LUAS = {UT: 20000, RD: 8000}                   # m2 area stockpile dan olah

# ------------------------------------------------------------------ properti tambang, reklamasi
CAPEX_TAMBANG = [800000000, 500000000, 1200000000]
ESTIMASI_TUTUP = 42000000000
LUAS_LAHAN = [318, 322, 327]
REALISASI_RECL = [150000000, 100000000, 250000000]
TARIF_AKRESI = .0055

# ------------------------------------------------------------------ overhead pabrik (area olah dan pelabuhan)
POOL_DASAR = {'LISTRIK': 60000000, 'AIR': 8000000, 'PEML_MESIN': 150000000, 'PEML_BANG': 20000000, 'RT_PABRIK': 30000000, 'MUTU': 45000000, 'ASURANSI_PABRIK': 25000000}
POOL_TARIF = {'LISTRIK': 150000, 'AIR': 10000, 'PEML_MESIN': 400000}     # per jam mesin
POOL_VAR = {'SDM tidak langsung': .2, 'listrik pabrik': .6, 'air dan utilitas': .5, 'pemeliharaan mesin': .4, 'mutu dan sanitasi': .3}

# ------------------------------------------------------------------ lapis umum: penyesuaian terhadap PRD-01
AS1, AS2, AS3, AS4, SEWA = 'crusher dan conveyor', 'genset baru', 'kendaraan sarana tambang', 'peralatan kantor', 'lahan stockpile pelabuhan sewaan'
L1_UBAH = {  # (id, indeks PRD-01 sesudah ganti nama): nilai baru untuk semua periode yang ada
 ('L1.9.TARIF_JAM_HARIAN', ''): TARIF_JAM,
 ('L1.9.HC_DASAR', 'k=LANGSUNG'): 28, ('L1.9.GAJI_POKOK', 'k=LANGSUNG'): 5500000,
 ('L1.9.HC_DASAR', 'k=TIDAK_LANGSUNG'): 10, ('L1.9.GAJI_POKOK', 'k=TIDAK_LANGSUNG'): 4800000,
 ('L1.9.HC_DASAR', 'k=STAF_PABRIK'): 8, ('L1.9.GAJI_POKOK', 'k=STAF_PABRIK'): 9000000,
 ('L1.9.HC_DASAR', 'k=JUAL'): 3, ('L1.9.GAJI_POKOK', 'k=JUAL'): 9000000, ('L1.9.HC_DASAR', 'k=UMUM'): 10, ('L1.9.GAJI_POKOK', 'k=UMUM'): 10000000,
 ('L1.9.IMBALAN_KERJA', ''): 15000000, ('L1.9.BAYAR_PESANGON', ''): 20000000,
 ('L1.8.PROMOSI_DASAR', ''): 5000000,
 ('L1.10.SEWA_KANTOR_DASAR', 'd=keuangan dan umum'): 25000000, ('L1.10.PROFESIONAL_DASAR', 'd=keuangan dan umum'): 60000000,
 ('L1.10.ATK_DASAR', 'd=keuangan dan umum'): 4000000,
 ('L1.11.UMUR', 'a=' + AS1): 120, ('L1.11.HARGA_AWAL', 'a=' + AS1): 25000000000, ('L1.11.AKUM_AWAL', 'a=' + AS1): 8000000000,
 ('L1.11.TGL', 'a=' + AS1): '2022-06',
 ('L1.11.UMUR', 'a=' + AS2): 96, ('L1.11.NILAI_SISA', 'a=' + AS2): 100000000,
 ('L1.11.UMUR', 'a=' + AS3): 60, ('L1.11.NILAI_SISA', 'a=' + AS3): 200000000, ('L1.11.HARGA_AWAL', 'a=' + AS3): 2000000000, ('L1.11.AKUM_AWAL', 'a=' + AS3): 800000000,
 ('L1.11.HARGA_AWAL', 'a=' + AS4): 300000000, ('L1.11.AKUM_AWAL', 'a=' + AS4): 150000000,
 ('L1.11.HASIL_JUAL', 'a=' + AS3): 1100000000,
 ('L1.12.BAYAR_SEWA', 'l=' + SEWA): 120000000, ('L1.12.PREPAID_BAYAR', ''): 240000000,
 ('L1.12.ANGSURAN', 'f=kredit investasi'): 500000000, ('L1.12.PLAFON', 'f=rekening koran'): 15000000000, ('L1.12.KAS_MIN', ''): 3000000000,
 ('L1.14.DPO_BAHAN', ''): 30,
 ('L1.13.PORSI_PPN_MASUKAN', ''): .95,
 ('L1.13.PPH25', ''): 400000000, ('L1.13.KOREKSI', ''): 30000000, ('L1.15.PDPT_BUNGA', ''): 6000000, ('L1.15.LAIN_LAIN', ''): 10000000,
 ('L1.13.DIVIDEN', ''): 8000000000,
}
L1_CAPEX = {'2027-01': 1000000000, '2027-02': 500000000}            # genset baru
KANAL_L1 = {  # per kanal: kirim per ton (agen dan surveyor), komisi, listing per bulan, CKPN, DSO, porsi kena PPN
 KON: (15000, 0, 0, .005, 30, 1), SPOT: (25000, .01, 0, .01, 15, 1)}

# ------------------------------------------------------------------ saldo pembuka 31 Des 2026
WIP0 = {UT: 700000000, RD: 250000000}
FG0 = {UT: (7000, 7000 * 430000), RD: (2500, 2500 * 440000)}   # stok pelabuhan pembuka besar: Januari produksi di bawah penjualan
IK0 = {LG: (1500, 1500 * 300000)}
PIUTANG0 = {KON: 17000000000, SPOT: 2500000000}
ASET_LAIN0 = 60000000000                       # properti pertambangan neto
PROVISI0 = 30000000000                         # provisi reklamasi dan penutupan
ROYALTI0 = 1100000000                          # royalti Desember belum disetor
O = dict(kas=12000000000, prepaid=200000000, akrual=500000000, utang_bahan=7800000000, utang_lain=1500000000, imbalan=2000000000, ppn=1200000000,
         modal=35000000000, ki=20000000000, rk=3000000000,
         gaji={'LANGSUNG': 26000000, 'TIDAK_LANGSUNG': 8000000, 'STAF_PABRIK': 12000000, 'JUAL': 4500000, 'UMUM': 16500000},
         bpjs={'LANGSUNG': 9000000, 'TIDAK_LANGSUNG': 3000000, 'STAF_PABRIK': 4500000, 'JUAL': 1700000, 'UMUM': 6000000},
         thr={'LANGSUNG': 145000000, 'TIDAK_LANGSUNG': 45000000, 'STAF_PABRIK': 70000000, 'JUAL': 26000000, 'UMUM': 95000000})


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
for (p, c), vs in VOL.items(): addt(K3 + 'TARGET_JUAL', ix(p=p, c=c), vs)
addt(K3 + 'HARGA_ACUAN', '', HARGA_ACUAN); add(K3 + 'KUALITAS_ACUAN', '', '*', KUALITAS_ACUAN)
for p in P:
    add(K3 + 'KUALITAS_RENCANA', ix(p=p), '*', KUALITAS_RENCANA[p]); add(K3 + 'KUALITAS_JUAL', ix(p=p), '*', KUALITAS_JUAL[p])
    for c in C:
        if (p, c) in PREMI_KANAL: add(K3 + 'PREMI_KANAL', ix(p=p, c=c), '*', PREMI_KANAL[(p, c)])
        if (p, c) not in VOL: continue
        if c in DISKON: add(E + 'DISKON_PCT', ix(p=p, c=c), '*', DISKON[c])
        if c in KLAIM: add(E + 'KLAIM_PCT', ix(p=p, c=c), '*', KLAIM[c])
add(K3 + 'TARIF_ROYALTI', '', '*', TARIF_ROYALTI); add(K3 + 'HARI_BAYAR_ROYALTI', '', '*', HARI_BAYAR_ROYALTI)
add(K3 + 'KUOTA_RKAB', '', '*', KUOTA_RKAB); add(K3 + 'KAP_ANGKUT', '', '*', KAP_ANGKUT); addt(K3 + 'CADANGAN_TON', '', CADANGAN)
addt(K3 + 'STRIP_RATIO', '', STRIP_RATIO); add(K3 + 'TARIF_OB', '', '*', TARIF_OB); addt(K3 + 'ESKALASI_BBM', '', ESKALASI_BBM)
add(K3 + 'TARIF_GALI', '', '*', TARIF_GALI); add(K3 + 'TARIF_ANGKUT', '', '*', TARIF_ANGKUT)
add(E + 'HARGA_IKUTAN', ix(b=LG), '*', H_IKUTAN); add(E + 'BIAYA_IKUTAN_PCT', ix(b=LG), '*', OLAH_IKUTAN); add(E + 'DIO_IKUTAN', ix(b=LG), '*', DIO_IKUTAN)
L3HENTI = {GAL: 'HENTI_GALI', CRU: 'HENTI_CRUSH', HAU: 'HENTI_HAUL', LOD: 'HENTI_LOAD'}
for s in S:
    add(E + 'LINI', ix(s=s), '*', LINI[s]); add(E + 'SHIFT', ix(s=s), '*', SHIFT[s]); add(E + 'JAM_SHIFT', ix(s=s), '*', JAMSHIFT[s])
    add(E + 'KAP_JAM', ix(s=s), '*', KAP_JAM[s]); add(E + 'ORANG_PER_LINI', ix(s=s), '*', ORANG_PER_LINI[s])
    add(E + 'BASIS_UPAH', ix(s=s), '*', BASIS[s]); addt(K3 + L3HENTI[s], '', HENTI[s])
    for p in P: add(K3 + 'JAM_ORANG_TAHAP', ix(p=p, s=s), '*', JO[s])
add(E + 'HC_HARIAN', '', '*', HC_HARIAN)
for s, v in SHIFT_CAD.items(): add(E + 'SHIFT_CADANGAN', ix(s=s), '*', v)
for s, v in BIAYA_SHIFT.items(): add(E + 'BIAYA_SHIFT_DASAR', ix(s=s), '*', v)
for s, v in TARIF_BORONG.items(): add(E + 'TARIF_BORONG', ix(s=s), '*', v)
add(K3 + 'KAP_NORMAL_L3', '', '*', KAPN)
for nama, d in (('RESEP_JASA', RESEP_JASA), ('ANGKUT_TON', ANGKUT_TON), ('REND_GALI', REND_GALI), ('KOEF_LOWGRADE', KOEF_LOWGRADE),
                ('REND_CRUSH', REND_CRUSH), ('KOEF_FINES', KOEF_FINES), ('REND_HAUL', REND_HAUL), ('REND_LOAD', REND_LOAD),
                ('SOLAR_CRUSH', SOLAR_CRUSH), ('LISTRIK_CRUSH', LISTRIK_CRUSH), ('JAM_CRUSH', JAM_CRUSH), ('JAM_HAUL', JAM_HAUL), ('JAM_LOAD', JAM_LOAD),
                ('HARI_ROM', HARI_ROM), ('HARI_STOK_JADI', HARI_STOK), ('SUSUT_OPNAME', SUSUT_OPNAME)):
    for p, v in d.items(): addt(K3 + nama, ix(p=p), v)
for p in P: add(E + 'LUAS_PRODUK', ix(p=p), '*', LUAS[p])
addt(K3 + 'HARGA_SOLAR', '', H_SOLAR); add(K3 + 'HARGA_LISTRIK', '', '*', H_LISTRIK)
addt(K3 + 'CAPEX_TAMBANG', '', CAPEX_TAMBANG); add(K3 + 'ESTIMASI_TUTUP', '', '*', ESTIMASI_TUTUP); addt(K3 + 'LUAS_LAHAN', '', LUAS_LAHAN)
addt(K3 + 'REALISASI_RECL', '', REALISASI_RECL); add(K3 + 'TARIF_AKRESI', '', '*', TARIF_AKRESI)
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
for m in M: sa(E + 'STOK_UNIT', ix(m=m), 0); sa(E + 'SALDO_BAHAN', ix(m=m), 0)        # jasa tidak disimpan
for p in P: sa(E + 'SALDO_WIP', ix(p=p), WIP0[p]); sa(E + 'STOK_JADI_UNIT', ix(p=p), FG0[p][0]); sa(E + 'SALDO_JADI', ix(p=p), FG0[p][1])
for b in B: sa(E + 'STOK_IKUTAN_UNIT', ix(b=b), IK0[b][0]); sa(E + 'SALDO_IKUTAN', ix(b=b), IK0[b][1])
sa(E + 'SALDO_ASET_LAIN', '', ASET_LAIN0); sa(E + 'SALDO_PROVISI_LAIN', '', PROVISI0); sa(E + 'SALDO_UTANG_ROYALTI', '', ROYALTI0)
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
       ('PERS_WIP', sum(WIP0.values())), ('PERS_JADI', sum(v for _, v in FG0.values())),
       ('PERS_IKUTAN', sum(v for _, v in IK0.values())), ('ASET_TETAP', sum(harga.values())), ('AKUM', -sum(akum.values())),
       ('K3_ASET_ENGINE', ASET_LAIN0),
       ('UTANG_USAHA', -O['utang_bahan']), ('UTANG_LAIN', -O['utang_lain']), ('AKRUAL', -O['akrual']),
       ('UTANG_THR', -sum(O['thr'].values())), ('UTANG_GAJI', -sum(O['gaji'].values())), ('UTANG_BPJS', -sum(O['bpjs'].values())),
       ('LIAB_IMBALAN', -O['imbalan']), ('UTANG_PPN', -O['ppn']), ('K3_PROVISI_ENGINE', -PROVISI0), ('K3_UTANG_ROYALTI', -ROYALTI0),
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
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', E + 'SALDO_WIP': 'PERS_WIP',
         E + 'SALDO_JADI': 'PERS_JADI', E + 'SALDO_IKUTAN': 'PERS_IKUTAN', 'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L1.12.PINJAMAN': 'UTANG_BANK',
         'L1.12.PREPAID_SALDO': 'PREPAID', 'L1.12.AKRUAL': 'AKRUAL', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA', 'L1.14.UTANG_LAIN': 'UTANG_LAIN',
         'L1.9.UTANG_GAJI': 'UTANG_GAJI', 'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR', 'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN',
         'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.MODAL': 'MODAL', 'L1.13.SALDO_LABA': 'SALDO_LABA', E + 'SALDO_ASET_LAIN': 'K3_ASET_ENGINE',
         E + 'SALDO_PROVISI_LAIN': 'K3_PROVISI_ENGINE', E + 'SALDO_UTANG_ROYALTI': 'K3_UTANG_ROYALTI'}
jml = {}
for i, x, v in SA:
    if i in mapsa: jml[mapsa[i]] = jml.get(mapsa[i], 0) + F(v)
    else: assert F(v) == 0 or i in (E + 'STOK_UNIT', E + 'STOK_JADI_UNIT', E + 'STOK_IKUTAN_UNIT'), i
for a, v in TB0: assert abs(jml[a]) == abs(v), (a, jml[a], v)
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
reg = list(csv.DictReader(open(OUT + '/paket/registry-L3-PRD-45.csv', encoding='utf-8')))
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
