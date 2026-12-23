"""Masukan REKAAN PRD-18 (pabrik cat dan kimia formulasi rekaan: cat dekoratif air dan solvent, cat industri, kimia formulasi),
tiga bulan BP Jan-Mar 2027.

Pakai: python3 tulis_masukan.py [folder keluaran]   (baku: /home/claude/backtest/PRD-18/masukan)
Lapis umum berangkat dari masukan PRD-03 lewat pola PRD-17 (struktur sama, besaran disesuaikan). Isian engine dan lapis khusus ditulis baru.
Isian ditaruh di lapis paling khusus: sel engine yang punya pengisi lapis 3 (masuk_ke) tidak diisi langsung (diperiksa di akhir skrip).
Semua angka REKAAN. Tanpa nama perusahaan, orang, merek, atau kota.
"""
import csv, os, sys
from fractions import Fraction as F

OUT = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/backtest/PRD-18/masukan'
PAKET = '/home/claude/backtest/PRD-18/paket'
os.makedirs(OUT, exist_ok=True)
T = ['2027-01', '2027-02', '2027-03']
HARI = {'2027-01': 31, '2027-02': 28, '2027-03': 31}
K3, E = 'L3.PRD18.', 'L2.E2.'


def W(nama, kepala, baris):
    with open(os.path.join(OUT, nama), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(kepala); w.writerows(baris)


def num(v):
    if isinstance(v, str): return v
    v = F(str(v)) if isinstance(v, float) else F(v)
    if v.denominator == 1: return str(v.numerator)
    return f'{float(v):.12f}'.rstrip('0').rstrip('.')


ix = lambda **kw: '|'.join(f'{k}={v}' for k, v in kw.items())

# ---------------------------------------------------------------- anggota
P = ['cat dekoratif air', 'cat dekoratif solvent', 'cat industri dan coating', 'kimia formulasi']
AIR, SOL, IND, KIM = P
C = ['distributor dan toko cat', 'kontraktor dan proyek', 'pabrik pengguna', 'ritel modern', 'daring']
DIS, KON, PAB, RIT, DAR = C
S = ['penimbangan dan premix', 'dispersi dan penggilingan', 'let-down dan tinting', 'blending kimia', 'uji dan pengisian']
PRE, DSP, LET, BLD, ISI = S
GRUP = {s: ('GILING' if s == DSP else 'LAIN') for s in S}
BASIS_UPAH = {PRE: 'BULANAN', DSP: 'BULANAN', LET: 'JAM', BLD: 'BULANAN', ISI: 'BORONG'}
M = ['titanium dioksida', 'pigmen dan ekstender', 'resin dan binder', 'pelarut dan air', 'aditif', 'bahan aktif kimia', 'tinter', 'kaleng dan kemasan']
TIO, PIG, RES, PEL, ADT, AKT, TIN, KMS = M
KEL = {TIO: 'FORMULA', PIG: 'FORMULA', RES: 'FORMULA', PEL: 'FORMULA', ADT: 'FORMULA', AKT: 'AKTIF', TIN: 'TINTER', KMS: 'KEMASAN'}
BASIS_PAKAI = {m: 'MASUK' for m in M}
BASIS_PAKAI.update({TIN: 'PROSES', KMS: 'BAGUS'})               # tinter di let-down; kemasan per liter hasil baik
J = ['listrik', 'uap']
G = ['SDM tidak langsung', 'staf pabrik', 'penyusutan pabrik', 'listrik pabrik', 'air dan utilitas', 'pemeliharaan mesin', 'pemeliharaan bangunan',
     'rumah tangga pabrik', 'mutu dan sanitasi', 'asuransi pabrik']
KLP = ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK', 'JUAL', 'UMUM']
DEPT = 'keuangan dan umum'
# aset: tujuan, umur bulan, tgl perolehan, harga awal, akum awal, nilai sisa
AS = {
 'mesin dispersi dan giling': ('PABRIK', 120, '2020-01', 3000000000, 2100000000, 0),
 'tangki dan mesin pengisian': ('PABRIK', 96, '2022-01', 1200000000, 600000000, 0),
 'mesin giling baru': ('PABRIK', 120, None, 0, 0, 50000000),
 'kendaraan distribusi': ('JUAL', 96, '2023-01', 480000000, 192000000, 96000000),
 'peralatan kantor': ('UMUM', 36, '2025-07', 60000000, 30000000, 0),
}
SEWA = 'gudang barang jadi'

ang = [['p', 'E2', p, ''] for p in P] + [['c', 'E2', c, ''] for c in C]
ang += [['s', 'E2', s, f'{K3}GRUP_STASIUN={GRUP[s]};{K3}BASIS_UPAH_L3={BASIS_UPAH[s]}'] for s in S]
ang += [['m', 'E2', m, f'{K3}KELOMPOK_BAHAN={KEL[m]}'] for m in M]
ang += [['j', 'E2', j, ''] for j in J] + [['g', 'E2', g, ''] for g in G]
ang += [['k', 'L1', k, ''] for k in KLP] + [['u', 'L1', u, ''] for u in ('PABRIK', 'JUAL', 'UMUM')] + [['d', 'L1', DEPT, '']]
for a, v in AS.items(): ang.append(['a', 'L1', a, f'L1.11.TUJUAN={v[0]}'])
ang += [['l', 'L1', SEWA, 'L1.12.TUJUAN_SEWA=PABRIK'], ['f', 'L1', 'kredit investasi', 'L1.12.JENIS=BERJANGKA'], ['f', 'L1', 'rekening koran', 'L1.12.JENIS=REVOLVER']]
W('anggota.csv', ['dimensi', 'lingkup', 'anggota', 'atribut'], ang)
W('periode.csv', ['periode', 'hari_kalender', 'status'], [[t, HARI[t], 'BP'] for t in T])

IS = []
def add(i, idx, per, v): IS.append([i, idx, per, num(v)])
def bulanan(i, idx, vs):
    if len(set(vs)) == 1: add(i, idx, '*', vs[0])
    else:
        for t, v in zip(T, vs): add(i, idx, t, v)

# ---------------------------------------------------------------- lapis umum: kalender, indeks
add('L1.1.STATUS', '', '*', 'BP')
for t, v in zip(T, (6, 5, 5)): add('L1.1.HARI_LIBUR', '', t, v)
for t in T: add('L1.1.INFLASI', '', t, 0.004)
add('L1.1.NAIK_UPAH', '', '2027-01', 0.06)

# ---------------------------------------------------------------- penjualan (engine tanpa pengisi lapis 3: VOL_JUAL, HARGA, KLAIM_PCT)
# liter per bulan; Januari sepi (musim hujan), Maret ramai (pengecatan menjelang hari raya)
VOL = {
 AIR: ((36000, 40000, 56000), {DIS: .55, KON: .2, RIT: .15, DAR: .1}),
 SOL: ((13000, 14000, 18000), {DIS: .6, KON: .25, RIT: .1, DAR: .05}),
 IND: ((8000, 9500, 10500), {KON: .3, PAB: .7}),
 KIM: ((7000, 8000, 8500), {DIS: .4, PAB: .6}),
}
HARGA = {  # harga daftar per liter, tanpa PPN
 AIR: {DIS: 50000, KON: 48500, RIT: 54000, DAR: 56000},
 SOL: {DIS: 66000, KON: 64000, RIT: 70000, DAR: 72000},
 IND: {KON: 86000, PAB: 83000},
 KIM: {DIS: 74000, PAB: 70000},
}
for p, (tot, porsi) in VOL.items():
    for c, w in porsi.items():
        bulanan(E + 'VOL_JUAL', ix(p=p, c=c), [round(v * w) for v in tot])
        add(E + 'HARGA', ix(p=p, c=c), '*', HARGA[p][c])
for p in (IND, KIM): add(E + 'KLAIM_PCT', ix(p=p, c=PAB), '*', 0.004)
add(E + 'KLAIM_PCT', ix(p=AIR, c=KON), '*', 0.003)
for c, v in {DIS: .08, KON: .05, PAB: .02, RIT: .12, DAR: .06}.items(): add(K3 + 'DISKON_KANAL', ix(c=c), '*', v)
RET = {DIS: .01, KON: .005, PAB: .003, RIT: .02, DAR: .03}
for p, (tot, porsi) in VOL.items():
    for c in porsi: add(K3 + 'RETUR_KANAL', ix(p=p, c=c), '*', RET[c])
for p, v in {AIR: .3, SOL: .25, IND: .2, KIM: .1}.items(): add(K3 + 'AFAL_JUAL_PCT', ix(p=p), '*', v)
for p, v in {AIR: 9000, SOL: 12000, IND: 15000, KIM: 6000}.items(): add(K3 + 'NRV_AFAL', ix(p=p), '*', v)

# ---------------------------------------------------------------- kapasitas dan jam (lapis 3)
LINI = {PRE: 1, DSP: 1, LET: 1, BLD: 1, ISI: 1}
SHIFT = {PRE: 2, DSP: 2, LET: 2, BLD: 1, ISI: 2}
JAMSH = {s: 7 for s in S}
KAPJ = {PRE: 600, DSP: 300, LET: 500, BLD: 400, ISI: 600}           # liter per jam per lini, kapasitas nominal
SETUP_JAM = {PRE: .5, DSP: 1.5, LET: 1, BLD: 1, ISI: .5}           # cuci dan ganti warna
SETUP_KALI = {PRE: 30, DSP: 30, LET: 40, BLD: 10, ISI: 40}
HENTI_LAIN = {PRE: .04, DSP: .05, LET: .04, BLD: .03, ISI: .04}
ORANG = {PRE: 2, DSP: 2, LET: 3, BLD: 2, ISI: 4}
for s in S:
    add(K3 + 'GRUP_STASIUN', ix(s=s), '*', GRUP[s]); add(K3 + 'BASIS_UPAH_L3', ix(s=s), '*', BASIS_UPAH[s])
    add(K3 + 'LINI_L3', ix(s=s), '*', LINI[s]); add(K3 + 'SHIFT_L3', ix(s=s), '*', SHIFT[s]); add(K3 + 'JAM_SHIFT_L3', ix(s=s), '*', JAMSH[s])
    add(K3 + 'KAP_JAM_L3', ix(s=s), '*', KAPJ[s]); add(K3 + 'HENTI_LAIN_PCT', ix(s=s), '*', HENTI_LAIN[s]); add(K3 + 'ORANG_LINI', ix(s=s), '*', ORANG[s])
    add(K3 + 'SETUP_JAM', ix(s=s), '*', SETUP_JAM[s]); add(K3 + 'SETUP_KALI', ix(s=s), '*', SETUP_KALI[s])
# rute (L2.E2.TIDAK_LEWAT, BP-SKEMA §14): cat tidak lewat blending kimia; kimia formulasi tidak lewat dispersi dan let-down.
# Dulu tanpa penanda: cat ikut "masuk" blending dan kimia ikut "masuk" dispersi/let-down sehingga CEK_KAP_UNIT blending negatif.
TIDAK_LEWAT = [(AIR, BLD), (SOL, BLD), (IND, BLD), (KIM, DSP), (KIM, LET)]
for p, s in TIDAK_LEWAT: add(E + 'TIDAK_LEWAT', ix(p=p, s=s), '*', 'YA')   # engine tanpa pengisi lapis 3
add(E + 'SHIFT_CADANGAN', ix(s=DSP), '*', 1)                     # engine tanpa pengisi lapis 3
add(E + 'BIAYA_SHIFT_DASAR', ix(s=DSP), '*', 38000000)
add(E + 'HC_HARIAN', '', '*', 10)
add(K3 + 'UTIL_NORMAL', '', '*', 0.85)
# batch dan giling
LITER = {AIR: 2000, SOL: 1500, IND: 1000, KIM: 3000}
JGIL = {AIR: 5, SOL: 6, IND: 8}                                    # kimia formulasi tidak digiling: jam giling 0
ULANG = {AIR: .04, SOL: .06, IND: .12}
for p in P: add(K3 + 'LITER_BATCH', ix(p=p), '*', LITER[p])
for p, v in JGIL.items(): add(K3 + 'JAM_GILING_BATCH', ix(p=p), '*', v)
for p, v in ULANG.items(): add(K3 + 'ULANG_GILING_PCT', ix(p=p), '*', v)
JML = {(AIR, PRE): .0006, (SOL, PRE): .0007, (IND, PRE): .0009, (KIM, PRE): .0004,
       (AIR, LET): .0010, (SOL, LET): .0012, (IND, LET): .0020,
       (KIM, BLD): .0030,
       (AIR, ISI): .0008, (SOL, ISI): .0008, (IND, ISI): .0010, (KIM, ISI): .0007}
for (p, s), v in JML.items(): add(K3 + 'JAM_MESIN_LAIN', ix(p=p, s=s), '*', v)
JO = {(AIR, PRE): .001, (SOL, PRE): .0012, (IND, PRE): .0015, (KIM, PRE): .0008,
      (AIR, DSP): .002, (SOL, DSP): .003, (IND, DSP): .005,
      (AIR, LET): .002, (SOL, LET): .0025, (IND, LET): .004,
      (KIM, BLD): .004,
      (AIR, ISI): .0015, (SOL, ISI): .0015, (IND, ISI): .002, (KIM, ISI): .0012}
for (p, s), v in JO.items(): add(K3 + 'JAM_ORANG_STD', ix(p=p, s=s), '*', v)
REJ = {(AIR, DSP): .01, (SOL, DSP): .012, (IND, DSP): .015, (AIR, LET): .012, (SOL, LET): .015, (IND, LET): .02,
       (KIM, BLD): .01, (AIR, ISI): .005, (SOL, ISI): .006, (IND, ISI): .008, (KIM, ISI): .004}
for (p, s), v in REJ.items(): add(K3 + 'REJECT_STASIUN', ix(p=p, s=s), '*', v)
for p, v in {AIR: .01, SOL: .008, IND: .005}.items(): add(K3 + 'REWORK_L3', ix(p=p), '*', v)
add(K3 + 'TARIF_BORONG_L3', ix(s=ISI), '*', 180)
add('L1.9.TARIF_JAM_HARIAN', '', '*', 24000)

# ---------------------------------------------------------------- resep (lapis 3): kg bahan per batch formula
TAKARAN = {
 AIR: {TIO: 500, PIG: 700, RES: 600, PEL: 700, ADT: 60},
 SOL: {TIO: 300, PIG: 450, RES: 600, PEL: 450, ADT: 45},
 IND: {TIO: 150, PIG: 250, RES: 500, PEL: 350, ADT: 40},
 KIM: {PEL: 2400, ADT: 300, AKT: 750},
}
for p, d in TAKARAN.items():
    for m, v in d.items(): add(K3 + 'TAKARAN_BATCH', ix(p=p, m=m), '*', v)
add(K3 + 'KELEBIHAN_AKTIF', ix(p=KIM), '*', 0.02)
for p, v in {AIR: .006, SOL: .004, IND: .008}.items(): add(K3 + 'TINTER_L', ix(p=p), '*', v)
for p, v in {AIR: .32, SOL: .45, IND: .055, KIM: .052}.items(): add(K3 + 'KEMASAN_L', ix(p=p), '*', v)
for m, v in {TIO: .01, PIG: .015, RES: .01, PEL: .02, ADT: .02, AKT: .005, TIN: .03, KMS: .01}.items(): add(K3 + 'SELISIH_PAKAI_STD', ix(m=m), '*', v)
for m in M:
    add(K3 + 'KELOMPOK_BAHAN', ix(m=m), '*', KEL[m])
    add(E + 'BASIS_PAKAI', ix(m=m), '*', BASIS_PAKAI[m])        # engine tanpa pengisi lapis 3
add(E + 'STASIUN_PROSES', ix(s=LET), '*', 'YA')                 # titik pakai tinter

# ---------------------------------------------------------------- harga bahan (lapis 3 -> HARGA_LANDED -> L2.E2.HARGA_LOKAL), stok
PO = {TIO: (44000, 46500, 46500), PIG: (5800,) * 3, RES: (27000, 27000, 27800), PEL: (9500,) * 3, ADT: (62000,) * 3,
      AKT: (118000,) * 3, TIN: (88000,) * 3, KMS: (6200,) * 3}
ANGKUT = {TIO: 400, PIG: 250, RES: 350, PEL: 300, ADT: 500, AKT: 800, TIN: 600, KMS: 150}
POT = {TIO: .005, PIG: .01, RES: .005, PEL: 0, ADT: 0, AKT: .01, TIN: 0, KMS: .01}
SUSUT = {TIO: .003, PIG: .008, RES: .004, PEL: .01, ADT: .002, AKT: .002, TIN: .002, KMS: .005}
HSTOK = {TIO: 30, PIG: 20, RES: 20, PEL: 15, ADT: 30, AKT: 25, TIN: 30, KMS: 20}
for m in M:
    bulanan(K3 + 'HARGA_PO', ix(m=m), list(PO[m])); add(K3 + 'ONGKOS_ANGKUT', ix(m=m), '*', ANGKUT[m])
    if POT[m]: add(K3 + 'POTONGAN_LOT', ix(m=m), '*', POT[m])
    add(K3 + 'SUSUT_TERIMA', ix(m=m), '*', SUSUT[m])
    add(K3 + 'HARI_STOK', ix(m=m), '*', HSTOK[m])

# ---------------------------------------------------------------- energi (lapis 3): kWh atau kg uap per liter keluar stasiun
EN = {(AIR, PRE, 'listrik'): .02, (SOL, PRE, 'listrik'): .02, (IND, PRE, 'listrik'): .03, (KIM, PRE, 'listrik'): .01,
      (AIR, DSP, 'listrik'): .15, (SOL, DSP, 'listrik'): .2, (IND, DSP, 'listrik'): .35,
      (AIR, LET, 'listrik'): .03, (SOL, LET, 'listrik'): .03, (IND, LET, 'listrik'): .05, (IND, LET, 'uap'): .3,
      (KIM, BLD, 'listrik'): .05, (KIM, BLD, 'uap'): .2,
      (AIR, ISI, 'listrik'): .01, (SOL, ISI, 'listrik'): .01, (IND, ISI, 'listrik'): .012, (KIM, ISI, 'listrik'): .008}
for (p, s, j), v in EN.items(): add(K3 + 'ENERGI_STD', ix(p=p, s=s, j=j), '*', v)
add(K3 + 'HARGA_ENERGI_L3', ix(j='listrik'), '*', 1450)
add(K3 + 'HARGA_ENERGI_L3', ix(j='uap'), '*', 380)

# ---------------------------------------------------------------- stok jadi dan proses (lapis 3)
for p, v in {AIR: 20, SOL: 25, IND: 15, KIM: 15}.items(): add(K3 + 'HARI_FG', ix(p=p), '*', v)
for p, v in {AIR: 2, SOL: 2, IND: 3, KIM: 1}.items(): add(K3 + 'HARI_BDP', ix(p=p), '*', v)
for p, v in {AIR: .004, SOL: .005, IND: .003, KIM: .01}.items(): add(K3 + 'HAPUS_PCT', ix(p=p), '*', v)
for p, v in {AIR: 600, SOL: 350, IND: 250, KIM: 200}.items(): add(E + 'LUAS_PRODUK', ix(p=p), '*', v)   # engine tanpa pengisi lapis 3; basis pool bangunan

# ---------------------------------------------------------------- overhead pabrik (engine; porsi variabel lewat lapis 3)
add(E + 'PORSI_BERSAMA', '', '*', 1)
for k, v in {'LISTRIK': 30e6, 'AIR': 10e6, 'PEML_MESIN': 25e6, 'PEML_BANG': 9e6, 'RT_PABRIK': 7e6, 'MUTU': 18e6, 'ASURANSI_PABRIK': 6e6}.items():
    add(E + f'POOL_{k}_DASAR', '', '*', int(v))
for k, v in {'LISTRIK': 30000, 'AIR': 5000, 'PEML_MESIN': 20000}.items(): add(E + f'POOL_{k}_TARIF', '', '*', v)
for g, v in {'listrik pabrik': .4, 'air dan utilitas': .3, 'pemeliharaan mesin': .3, 'mutu dan sanitasi': .2}.items(): add(K3 + 'POOL_VAR_L3', ix(g=g), '*', v)

# ---------------------------------------------------------------- lapis umum: SDM
SDM = {  # hc, gaji, tunjangan, lembur
 'LANGSUNG': (32, 4400000, 400000, .1), 'TIDAK_LANGSUNG': (12, 4100000, 300000, .05), 'STAF_PABRIK': (8, 8000000, 1000000, None),
 'JUAL': (14, 5800000, 1500000, None), 'UMUM': (9, 9000000, 2000000, None)}
for k, (hc, gp, tj, lb) in SDM.items():
    add('L1.9.HC_DASAR', ix(k=k), '*', hc); add('L1.9.GAJI_POKOK', ix(k=k), '*', gp); add('L1.9.TUNJANGAN', ix(k=k), '*', tj)
    if lb: add('L1.9.LEMBUR_PCT', ix(k=k), '*', lb)
    add('L1.9.FAKTOR_THR', ix(k=k), '*', 1); add('L1.9.FAKTOR_BONUS', ix(k=k), '*', 1)
for i, v in [('BULAN_THR', 3), ('BULAN_BONUS', 12), ('TARIF_KES', .04), ('BATAS_KES', 12000000), ('TARIF_JHT', .037), ('TARIF_JKK', .0054), ('TARIF_JKM', .003),
             ('TARIF_JP', .02), ('BATAS_JP', 10000000), ('HARI_BAYAR_GAJI', 5), ('HARI_BAYAR_BPJS', 10)]:
    add('L1.9.' + i, '', '*', v)
add('L1.12.HARI_AKRUAL', '', '*', 5)
add('L1.9.IMBALAN_KERJA', '', '*', 8000000)
add('L1.9.BAYAR_PESANGON', '', '2027-02', 12000000)

# ---------------------------------------------------------------- lapis umum: beban jual dan umum
add('L1.10.SEWA_KANTOR_DASAR', ix(d=DEPT), '*', 12000000)
add('L1.10.PROFESIONAL_DASAR', ix(d=DEPT), '*', 18000000)
add('L1.10.ATK_DASAR', ix(d=DEPT), '*', 2500000)
for c, v in {DIS: 450, KON: 600, PAB: 500, RIT: 550, DAR: 900}.items(): add('L1.8.KIRIM_UNIT', ix(c=c), '*', v)
add('L1.8.KOMISI_PCT', ix(c=KON), '*', .015)
add('L1.8.KOMISI_PCT', ix(c=DAR), '*', .05)
add('L1.8.PROMOSI_DASAR', '', '*', 45000000)
add('L1.8.LISTING', ix(c=RIT), '*', 12000000)

# ---------------------------------------------------------------- lapis umum: modal kerja dan pajak
for c, (dso, ck) in {DIS: (45, .01), KON: (75, .03), PAB: (60, .01), RIT: (60, .015), DAR: (7, 0)}.items():
    add('L1.14.DSO', ix(c=c), '*', dso)
    if ck: add('L1.14.CKPN_PCT', ix(c=c), '*', ck)
    add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', 1)
add('L1.14.DPO_BAHAN', '', '*', 45); add('L1.14.DPO_LAIN', '', '*', 20)
add('L1.13.TARIF_PPN', '', '*', .11); add('L1.13.PORSI_PPN_MASUKAN', '', '*', .9); add('L1.13.TARIF_PPH', '', '*', .22)
for t in T:
    add('L1.13.KOREKSI', '', t, 4000000); add('L1.13.PPH25', '', t, 30000000); add('L1.15.PDPT_BUNGA', '', t, 500000)
add('L1.15.LAIN_LAIN', '', '2027-02', 2000000)
add('L1.13.DIVIDEN', '', '2027-03', 400000000)

# ---------------------------------------------------------------- lapis umum: aset tetap, sewa, pendanaan
for a, (tuj, umur, tgl, harga, akum, sisa) in AS.items():
    add('L1.11.TUJUAN', ix(a=a), '*', tuj); add('L1.11.UMUR', ix(a=a), '*', umur)
    if sisa: add('L1.11.NILAI_SISA', ix(a=a), '*', sisa)
    if tgl: add('L1.11.TGL', ix(a=a), '*', tgl); add('L1.11.HARGA_AWAL', ix(a=a), '*', harga); add('L1.11.AKUM_AWAL', ix(a=a), '*', akum)
add('L1.11.CAPEX', ix(a='mesin giling baru'), '2027-02', 350000000)
add('L1.11.CAPEX', ix(a='mesin giling baru'), '2027-03', 250000000)
add('L1.11.BULAN_SIAP', ix(a='mesin giling baru'), '*', '2027-03')
add('L1.11.BULAN_LEPAS', ix(a='kendaraan distribusi'), '*', '2027-02')
add('L1.11.HASIL_JUAL', ix(a='kendaraan distribusi'), '2027-02', 300000000)
add('L1.12.TUJUAN_SEWA', ix(l=SEWA), '*', 'PABRIK'); add('L1.12.MULAI_SEWA', ix(l=SEWA), '*', '2027-01')
add('L1.12.MASA_SEWA', ix(l=SEWA), '*', 36); add('L1.12.DISKONTO', ix(l=SEWA), '*', .11)
for t in T: add('L1.12.BAYAR_SEWA', ix(l=SEWA), t, 18000000)
add('L1.12.PREPAID_BAYAR', '', '2027-01', 36000000); add('L1.12.MASA_MANFAAT', '', '*', 12)
add('L1.12.JENIS', ix(f='kredit investasi'), '*', 'BERJANGKA'); add('L1.12.JENIS', ix(f='rekening koran'), '*', 'REVOLVER')
add('L1.12.BUNGA_PCT', ix(f='kredit investasi'), '*', .105); add('L1.12.BUNGA_PCT', ix(f='rekening koran'), '*', .13)
add('L1.12.CAIR', ix(f='kredit investasi'), '2027-02', 400000000)
for t in T: add('L1.12.ANGSURAN', ix(f='kredit investasi'), t, 40000000)
add('L1.12.PLAFON', ix(f='rekening koran'), '*', 1500000000)
add('L1.12.KAS_MIN', '', '*', 500000000)
W('isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ---------------------------------------------------------------- saldo awal 31 Des 2026 dan neraca saldo pembuka
SA = []
def sa(i, idx, v): SA.append([i, idx, num(v)])
KAS = 1500000000
sa('L1.15.KAS', '', KAS)
PIUT = {DIS: 1700000000, KON: 1000000000, PAB: 1300000000, RIT: 520000000, DAR: 40000000}
CK = {DIS: .01, KON: .03, PAB: .01, RIT: .015, DAR: 0}
for c in C: sa('L1.14.PIUTANG', ix(c=c), PIUT[c]); sa('L1.14.CKPN_SALDO', ix(c=c), PIUT[c] * CK[c])
STOK_M = {TIO: (21000, 45000), PIG: (25000, 5900), RES: (24000, 27300), PEL: (22000, 9700), ADT: (2400, 62200), AKT: (1900, 118500),
          TIN: (150, 88300), KMS: (17000, 6250)}
for m, (q, h) in STOK_M.items(): sa(E + 'STOK_UNIT', ix(m=m), q); sa(E + 'SALDO_BAHAN', ix(m=m), q * h)
JADI = {AIR: (30000, 36500, 75000000), SOL: (12500, 41000, 40000000), IND: (4500, 47000, 55000000), KIM: (3600, 51500, 11000000)}  # liter, biaya per liter, saldo WIP
for p, (q, h, w) in JADI.items(): sa(E + 'SALDO_WIP', ix(p=p), w); sa(E + 'STOK_JADI_UNIT', ix(p=p), q); sa(E + 'SALDO_JADI', ix(p=p), q * h)
for a, (tuj, umur, tgl, harga, akum, sisa) in AS.items():
    sa('L1.11.HARGA', ix(a=a), harga); sa('L1.11.AKUM', ix(a=a), akum); sa('L1.11.ADP', ix(a=a), 0)
sa('L1.12.PINJAMAN', ix(f='kredit investasi'), 1800000000); sa('L1.12.PINJAMAN', ix(f='rekening koran'), 0)
sa('L1.12.ROU', ix(l=SEWA), 0); sa('L1.12.LIAB_SEWA', ix(l=SEWA), 0)
sa('L1.12.PREPAID_SALDO', '', 15000000); sa('L1.12.AKRUAL', '', 22000000); sa('L1.12.PROVISI', '', 0)
UB, UL = 2600000000, 380000000
sa('L1.14.UTANG_BAHAN', '', UB); sa('L1.14.UTANG_LAIN', '', UL)
UT = {}
for k, (hc, gp, tj, lb) in SDM.items():
    bln = hc * (gp + tj)
    g_, b_, t_ = round(bln * 5 / 31, -5), round(bln * .1, -5), round(bln * 9 / 12, -5)
    sa('L1.9.UTANG_GAJI', ix(k=k), g_); sa('L1.9.UTANG_BPJS', ix(k=k), b_); sa('L1.9.UTANG_THR', ix(k=k), t_); sa('L1.9.UTANG_BONUS', ix(k=k), 0)
    UT[k] = (g_, b_, t_)
LIMB, PPN = 340000000, 150000000
sa('L1.9.LIAB_IMBALAN', '', LIMB); sa('L1.13.SALDO_PPN', '', PPN); sa('L1.13.UTANG_PPH', '', 0); sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', 0)
MODAL = 4000000000
sa('L1.13.MODAL', '', MODAL); sa('L1.13.AKUM_OCI', '', 0)
d = dict(KAS=KAS, PIUTANG=sum(PIUT.values()), CKPN=-sum(PIUT[c] * CK[c] for c in C), PREPAID=15000000,
         PERS_BAHAN=sum(q * h for q, h in STOK_M.values()), PERS_WIP=sum(w for _, _, w in JADI.values()), PERS_JADI=sum(q * h for q, h, _ in JADI.values()),
         ASET_TETAP=sum(v[3] for v in AS.values()), AKUM=-sum(v[4] for v in AS.values()), UTANG_USAHA=-UB, UTANG_LAIN=-UL, AKRUAL=-22000000,
         UTANG_THR=-sum(v[2] for v in UT.values()), UTANG_GAJI=-sum(v[0] for v in UT.values()), UTANG_BPJS=-sum(v[1] for v in UT.values()),
         LIAB_IMBALAN=-LIMB, UTANG_PPN=-PPN, UTANG_BANK=-1800000000, MODAL=-MODAL)
d['SALDO_LABA'] = -sum(d.values())                          # saldo laba sebagai penyeimbang neraca pembuka
sa('L1.13.SALDO_LABA', '', -d['SALDO_LABA'])
W('saldo_awal.csv', ['id', 'indeks', 'nilai'], SA)
W('tb_awal.csv', ['akun', 'nilai'], [[k, num(v)] for k, v in d.items()])

# ---------------------------------------------------------------- pemeriksaan
assert sum(d.values()) == 0, 'tb_awal tidak berjumlah nol'
akun = {r['kunci'] for r in csv.DictReader(open('/home/claude/backtest/PRD-18/AKUN-TB.csv', encoding='utf-8'))}
assert set(d) <= akun, set(d) - akun
reg = {}
for f in os.listdir(PAKET):
    if f.startswith('registry') and f.endswith('.csv'):
        for r in csv.DictReader(open(os.path.join(PAKET, f), encoding='utf-8')): reg[r['id']] = r
diisi_l3 = {r['masuk_ke'].split('[')[0] for r in reg.values() if r['id'].startswith(K3) and r['masuk_ke']}
anggota = {}
for dm, _, a, _ in ang: anggota.setdefault(dm, set()).add(a)
for i, idx, per, v in IS:
    assert i in reg, i
    assert i not in diisi_l3, f'{i} punya pengisi lapis 3, isi di lapis 3'
    dims = [x for x in reg[i]['dimensi'].split(',') if x not in ('-', '')]
    kv = dict(x.split('=', 1) for x in idx.split('|')) if idx else {}
    assert sorted(kv) == sorted(dims), (i, idx, dims)
    for k, a in kv.items(): assert a in anggota[k], (i, k, a)
print('isian', len(IS), 'saldo awal', len(SA), 'saldo laba awal', -d['SALDO_LABA'])
