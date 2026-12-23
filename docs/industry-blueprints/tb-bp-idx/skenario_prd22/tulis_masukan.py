"""Masukan REKAAN PRD-22 (pabrik komponen otomotif rekaan: komponen logam, ban baru, ban vulkanisir), tiga bulan BP Jan-Mar 2027.

Pakai: python3 tulis_masukan.py [folder keluaran]   (baku: /home/claude/backtest/PRD-22/masukan)
Lapis umum berangkat dari masukan PRD-03/PRD-17 (struktur sama, besaran disesuaikan). Isian engine dan lapis khusus ditulis baru.
Isian ditaruh di lapis paling khusus: sel engine yang punya pengisi lapis 3 (masuk_ke) tidak diisi langsung.
Semua angka REKAAN. Tanpa nama perusahaan, orang, merek, atau kota.
"""
import csv, os, sys
from fractions import Fraction as F

OUT = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/backtest/PRD-22/masukan'
os.makedirs(OUT, exist_ok=True)
T = ['2027-01', '2027-02', '2027-03']
HARI = {'2027-01': 31, '2027-02': 28, '2027-03': 31}
K3, E = 'L3.PRD22.', 'L2.E2.'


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
P = ['komponen logam', 'ban baru', 'ban vulkanisir']
KOM, BAN, VUL = P
C = ['OEM', 'aftermarket dan distributor', 'ekspor', 'daring']
OEM, AFT, EKS, DAR = C
S = ['mixing compound', 'komponen dan building', 'curing', 'stamping dan machining', 'pelapisan', 'inspeksi dan kemas']
MIX, BLD, CUR, STM, LAP, INS = S
BASIS_UPAH = {MIX: 'BULANAN', BLD: 'BULANAN', CUR: 'BULANAN', STM: 'JAM', LAP: 'BULANAN', INS: 'BORONG'}
M = ['baja coil', 'karet dan polimer', 'bahan kimia karet', 'kain ban dan bead', 'cat dan pelapis', 'jasa subkon', 'kemasan']
BAJA, KARET, KIMIA, KAIN, CAT, SUB, KMS = M
KEL = {BAJA: 'BOM', KARET: 'BOM', KIMIA: 'BOM', KAIN: 'BOM', CAT: 'LAIN', SUB: 'LAIN', KMS: 'LAIN'}
BASIS_PAKAI = {BAJA: 'MASUK', KARET: 'MASUK', KIMIA: 'MASUK', KAIN: 'MASUK', CAT: 'PROSES', SUB: 'BAGUS', KMS: 'BAGUS'}
J = ['listrik', 'uap', 'gas']
G = ['SDM tidak langsung', 'staf pabrik', 'penyusutan pabrik', 'listrik pabrik', 'air dan utilitas', 'pemeliharaan mesin', 'pemeliharaan bangunan',
     'rumah tangga pabrik', 'mutu dan sanitasi', 'asuransi pabrik']
KLP = ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK', 'JUAL', 'UMUM']
DEPT = 'keuangan dan umum'
# aset: tujuan, umur bulan, tgl perolehan, harga awal, akum awal, nilai sisa
AS = {
 'mesin mixing building dan press': ('PABRIK', 120, '2021-01', 6000000000, 3600000000, 0),
 'mesin stamping dan cetakan ban': ('PABRIK', 60, '2024-01', 2400000000, 1440000000, 0),
 'press curing baru': ('PABRIK', 96, None, 0, 0, 80000000),
 'kendaraan distribusi': ('JUAL', 96, '2023-01', 480000000, 192000000, 96000000),
 'peralatan kantor': ('UMUM', 36, '2025-07', 72000000, 36000000, 0),
}
SEWA = 'gudang barang jadi'

ang = [['p', 'E2', p, ''] for p in P] + [['c', 'E2', c, ''] for c in C]
ang += [['s', 'E2', s, f'{K3}BASIS_UPAH_L3={BASIS_UPAH[s]}'] for s in S]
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

# ---------------------------------------------------------------- penjualan (engine tanpa pengisi lapis 3: VOL_JUAL, KLAIM_PCT)
VOL = {  # p -> total per bulan; porsi kanal
 KOM: ((60000, 50000, 64000), {OEM: .7, AFT: .2, EKS: .1}),
 BAN: ((4500, 3900, 5600), {OEM: .4, AFT: .35, EKS: .15, DAR: .1}),
 VUL: ((1300, 1150, 1900), {AFT: .8, DAR: .2}),
}
for p, (tot, porsi) in VOL.items():
    for c, pr in porsi.items(): bulanan(E + 'VOL_JUAL', ix(p=p, c=c), [round(v * pr) for v in tot])
for p in (KOM, BAN): add(E + 'KLAIM_PCT', ix(p=p, c=OEM), '*', 0.005)
# harga jual: lewat lapis 3 (HARGA_JUAL_BAHAN -> L2.E2.HARGA)
for p, v in {KOM: 21000, BAN: 260000, VUL: 560000}.items(): add(K3 + 'HARGA_KONVERSI', ix(p=p), '*', v)
for p, v in {KOM: 1, BAN: .9, VUL: 1}.items(): add(K3 + 'PASS_THROUGH', ix(p=p), '*', v)
for c, v in {OEM: .02, AFT: .07, EKS: .01, DAR: .1}.items(): add(K3 + 'DISKON_KANAL', ix(c=c), '*', v)
for p in P:
    for c, v in {OEM: .005, AFT: .015, EKS: .005, DAR: .03}.items(): add(K3 + 'RETUR_KANAL', ix(p=p, c=c), '*', v)
for p, v in {KOM: .8, BAN: .3, VUL: .2}.items(): add(K3 + 'AFAL_JUAL_PCT', ix(p=p), '*', v)
for p, v in {KOM: 3000, BAN: 25000, VUL: 40000}.items(): add(K3 + 'NRV_AFAL', ix(p=p), '*', v)

# ---------------------------------------------------------------- kapasitas dan jam (lapis 3)
LINI = {MIX: 1, BLD: 4, CUR: 13, STM: 6, LAP: 2, INS: 3}
SHIFT = {s: 2 for s in S}
JAMSH = {s: 8 for s in S}
KAPJ = {MIX: 40, BLD: 10, CUR: 3, STM: 50, LAP: 220, INS: 120}
SETUP_JAM = {MIX: 0.5, BLD: 1, CUR: 2, STM: 1.5, LAP: 2}
SETUP_KALI = {MIX: 20, BLD: 16, CUR: 40, STM: 30, LAP: 6}
HENTI_LAIN = {MIX: .05, BLD: .05, CUR: .06, STM: .05, LAP: .05, INS: .03}
ORANG = {MIX: 3, BLD: 2, CUR: 1, STM: 1, LAP: 3, INS: 4}
for s in S:
    add(K3 + 'BASIS_UPAH_L3', ix(s=s), '*', BASIS_UPAH[s])
    add(K3 + 'LINI_L3', ix(s=s), '*', LINI[s]); add(K3 + 'SHIFT_L3', ix(s=s), '*', SHIFT[s]); add(K3 + 'JAM_SHIFT_L3', ix(s=s), '*', JAMSH[s])
    add(K3 + 'KAP_JAM_L3', ix(s=s), '*', KAPJ[s]); add(K3 + 'HENTI_LAIN_PCT', ix(s=s), '*', HENTI_LAIN[s]); add(K3 + 'ORANG_LINI', ix(s=s), '*', ORANG[s])
    if s in SETUP_JAM: add(K3 + 'SETUP_JAM', ix(s=s), '*', SETUP_JAM[s]); add(K3 + 'SETUP_KALI', ix(s=s), '*', SETUP_KALI[s])
add(E + 'SHIFT_CADANGAN', ix(s=CUR), '*', 1)                     # engine tanpa pengisi lapis 3
add(E + 'BIAYA_SHIFT_DASAR', ix(s=CUR), '*', 60000000)
add(E + 'HC_HARIAN', '', '*', 20)
add(K3 + 'UTIL_NORMAL', '', '*', 0.85)
# rute produk (BP-SKEMA §14): stasiun yang tidak dilewati produk ditandai TIDAK_LEWAT = YA (engine tanpa pengisi lapis 3);
# jam, energi, dan reject di stasiun itu tetap kosong. Komponen logam tidak lewat mixing, building, curing; ban tidak lewat stamping dan pelapisan.
RUTE = {KOM: (STM, LAP, INS), BAN: (MIX, BLD, CUR, INS), VUL: (MIX, BLD, CUR, INS)}
for p in P:
    for s in S:
        if s not in RUTE[p]: add(E + 'TIDAK_LEWAT', ix(p=p, s=s), '*', 'YA')
JM = {(KOM, STM): .025, (KOM, LAP): .005, (KOM, INS): .002,
      (BAN, MIX): .03, (BAN, BLD): .12, (BAN, CUR): .40, (BAN, INS): .02,
      (VUL, MIX): .04, (VUL, BLD): .25, (VUL, CUR): 1.5, (VUL, INS): .03}
for (p, s), v in JM.items(): add(K3 + 'JAM_MESIN_STD', ix(p=p, s=s), '*', v)
JO = {(KOM, STM): .03, (KOM, LAP): .01, (KOM, INS): .004,
      (BAN, MIX): .06, (BAN, BLD): .2, (BAN, CUR): .1, (BAN, INS): .03,
      (VUL, MIX): .08, (VUL, BLD): .5, (VUL, CUR): .3, (VUL, INS): .05}
for (p, s), v in JO.items(): add(K3 + 'JAM_ORANG_STD', ix(p=p, s=s), '*', v)
REJ = {(KOM, STM): .02, (KOM, LAP): .01, (KOM, INS): .005,
       (BAN, MIX): .005, (BAN, BLD): .01, (BAN, CUR): .015, (BAN, INS): .01,
       (VUL, BLD): .02, (VUL, CUR): .02, (VUL, INS): .015}
for (p, s), v in REJ.items(): add(K3 + 'REJECT_STASIUN', ix(p=p, s=s), '*', v)
for p, v in {KOM: .05, BAN: .1, VUL: .05}.items(): add(K3 + 'REWORK_L3', ix(p=p), '*', v)
add(K3 + 'TARIF_BORONG_L3', ix(s=INS), '*', 450)
add('L1.9.TARIF_JAM_HARIAN', '', '*', 25000)

# ---------------------------------------------------------------- resep (lapis 3)
BOM = {(KOM, BAJA): .9, (BAN, KARET): 5.5, (BAN, KIMIA): 1.2, (BAN, KAIN): 1.6, (VUL, KARET): 9, (VUL, KIMIA): 1.5}
for (p, m), v in BOM.items(): add(K3 + 'KOEFISIEN_BOM', ix(p=p, m=m), '*', v)
add(K3 + 'PELAPIS_PCS', ix(p=KOM), '*', 0.015)
add(K3 + 'SUBKON_PCS', ix(p=KOM), '*', 1)
for p, v in {KOM: .04, BAN: 1, VUL: 1}.items(): add(K3 + 'KEMASAN_PCS', ix(p=p), '*', v)
for m, v in {BAJA: .02, KARET: .015, KIMIA: .02, KAIN: .01, CAT: .03, KMS: .01}.items(): add(K3 + 'SELISIH_PAKAI_STD', ix(m=m), '*', v)
for m in M:
    add(K3 + 'KELOMPOK_BAHAN', ix(m=m), '*', KEL[m])
    add(E + 'BASIS_PAKAI', ix(m=m), '*', BASIS_PAKAI[m])        # engine tanpa pengisi lapis 3
add(E + 'STASIUN_PROSES', ix(s=LAP), '*', 'YA')                 # titik pakai cat dan pelapis

# ---------------------------------------------------------------- harga bahan (lapis 3 -> HARGA_LANDED -> L2.E2.HARGA_LOKAL), stok
PO = {BAJA: (14000, 14000, 14500), KARET: (32000, 34000, 33000), KIMIA: (40000,) * 3, KAIN: (55000,) * 3, CAT: (85000,) * 3, SUB: (2500,) * 3,
      KMS: (5000,) * 3}
ANGKUT = {BAJA: 150, KARET: 400, KIMIA: 500, KAIN: 600, CAT: 1000, SUB: 100, KMS: 50}
POT = {BAJA: .005, KARET: .01, KIMIA: 0, KAIN: .005, CAT: 0, SUB: .01, KMS: 0}
SUSUT = {BAJA: .003, KARET: .002, KIMIA: .005, KAIN: 0, CAT: .01, SUB: 0, KMS: .005}
HSTOK = {BAJA: 20, KARET: 25, KIMIA: 30, KAIN: 30, CAT: 30, SUB: 0, KMS: 20}
for m in M:
    bulanan(K3 + 'HARGA_PO', ix(m=m), list(PO[m])); add(K3 + 'ONGKOS_ANGKUT', ix(m=m), '*', ANGKUT[m])
    if POT[m]: add(K3 + 'POTONGAN_LOT', ix(m=m), '*', POT[m])
    if SUSUT[m]: add(K3 + 'SUSUT_TERIMA', ix(m=m), '*', SUSUT[m])
    if HSTOK[m]: add(K3 + 'HARI_STOK', ix(m=m), '*', HSTOK[m])

# ---------------------------------------------------------------- energi (lapis 3)
EN = {(BAN, MIX, 'listrik'): 6, (VUL, MIX, 'listrik'): 8, (BAN, BLD, 'listrik'): 1.5, (VUL, BLD, 'listrik'): 3,
      (BAN, CUR, 'uap'): .05, (VUL, CUR, 'uap'): .15, (BAN, CUR, 'listrik'): 2, (VUL, CUR, 'listrik'): 6,
      (KOM, STM, 'listrik'): .6, (KOM, LAP, 'gas'): .05, (KOM, LAP, 'listrik'): .3,
      (KOM, INS, 'listrik'): .02, (BAN, INS, 'listrik'): .2, (VUL, INS, 'listrik'): .3}
for (p, s, j), v in EN.items(): add(K3 + 'ENERGI_STD', ix(p=p, s=s, j=j), '*', v)
for j, v in {'listrik': 1450, 'uap': 350000, 'gas': 7000}.items(): add(K3 + 'HARGA_ENERGI_L3', ix(j=j), '*', v)

# ---------------------------------------------------------------- stok jadi dan proses (lapis 3)
for p, v in {KOM: 10, BAN: 10, VUL: 7}.items(): add(K3 + 'HARI_FG', ix(p=p), '*', v)
for p, v in {KOM: 2, BAN: 1, VUL: 3}.items(): add(K3 + 'HARI_BDP', ix(p=p), '*', v)
for p, v in {KOM: 300, BAN: 900, VUL: 400}.items(): add(E + 'LUAS_PRODUK', ix(p=p), '*', v)   # engine tanpa pengisi lapis 3; basis pool bangunan

# ---------------------------------------------------------------- overhead pabrik (engine; porsi variabel lewat lapis 3)
add(E + 'PORSI_BERSAMA', '', '*', 1)
for k, v in {'LISTRIK': 60e6, 'AIR': 15e6, 'PEML_MESIN': 40e6, 'PEML_BANG': 12e6, 'RT_PABRIK': 10e6, 'MUTU': 20e6, 'ASURANSI_PABRIK': 10e6}.items():
    add(E + f'POOL_{k}_DASAR', '', '*', int(v))
for k, v in {'LISTRIK': 20000, 'AIR': 4000, 'PEML_MESIN': 12000}.items(): add(E + f'POOL_{k}_TARIF', '', '*', v)
for g, v in {'listrik pabrik': .5, 'air dan utilitas': .4, 'pemeliharaan mesin': .3}.items(): add(K3 + 'POOL_VAR_L3', ix(g=g), '*', v)

# ---------------------------------------------------------------- lapis umum: SDM
SDM = {  # hc, gaji, tunjangan, lembur
 'LANGSUNG': (95, 4400000, 450000, .1), 'TIDAK_LANGSUNG': (30, 4200000, 350000, .05), 'STAF_PABRIK': (12, 8000000, 1200000, None),
 'JUAL': (14, 6000000, 1500000, None), 'UMUM': (12, 9000000, 2200000, None)}
for k, (hc, gp, tj, lb) in SDM.items():
    add('L1.9.HC_DASAR', ix(k=k), '*', hc); add('L1.9.GAJI_POKOK', ix(k=k), '*', gp); add('L1.9.TUNJANGAN', ix(k=k), '*', tj)
    if lb: add('L1.9.LEMBUR_PCT', ix(k=k), '*', lb)
    add('L1.9.FAKTOR_THR', ix(k=k), '*', 1); add('L1.9.FAKTOR_BONUS', ix(k=k), '*', 1)
for i, v in [('BULAN_THR', 3), ('BULAN_BONUS', 12), ('TARIF_KES', .04), ('BATAS_KES', 12000000), ('TARIF_JHT', .037), ('TARIF_JKK', .0054), ('TARIF_JKM', .003),
             ('TARIF_JP', .02), ('BATAS_JP', 10000000), ('HARI_BAYAR_GAJI', 5), ('HARI_BAYAR_BPJS', 10)]:
    add('L1.9.' + i, '', '*', v)
add('L1.12.HARI_AKRUAL', '', '*', 5)
add('L1.9.IMBALAN_KERJA', '', '*', 12000000)
add('L1.9.BAYAR_PESANGON', '', '2027-02', 15000000)

# ---------------------------------------------------------------- lapis umum: beban jual dan umum
add('L1.10.SEWA_KANTOR_DASAR', ix(d=DEPT), '*', 15000000)
add('L1.10.PROFESIONAL_DASAR', ix(d=DEPT), '*', 25000000)
add('L1.10.ATK_DASAR', ix(d=DEPT), '*', 3000000)
for c, v in {OEM: 150, AFT: 1200, EKS: 2500, DAR: 9000}.items(): add('L1.8.KIRIM_UNIT', ix(c=c), '*', v)
add('L1.8.KOMISI_PCT', ix(c=AFT), '*', .015)
add('L1.8.KOMISI_PCT', ix(c=DAR), '*', .05)
add('L1.8.PROMOSI_DASAR', '', '*', 35000000)
add('L1.8.LISTING', ix(c=DAR), '*', 5000000)

# ---------------------------------------------------------------- lapis umum: modal kerja dan pajak
for c, (dso, ck, ppn) in {OEM: (60, .005, 1), AFT: (45, .02, 1), EKS: (45, .01, 0), DAR: (7, 0, 1)}.items():
    add('L1.14.DSO', ix(c=c), '*', dso); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', ppn)
    if ck: add('L1.14.CKPN_PCT', ix(c=c), '*', ck)
add('L1.14.DPO_BAHAN', '', '*', 30); add('L1.14.DPO_LAIN', '', '*', 20)
add('L1.13.TARIF_PPN', '', '*', .11); add('L1.13.PORSI_PPN_MASUKAN', '', '*', .9); add('L1.13.TARIF_PPH', '', '*', .22)
for t in T:
    add('L1.13.KOREKSI', '', t, 5000000); add('L1.13.PPH25', '', t, 25000000); add('L1.15.PDPT_BUNGA', '', t, 800000)
add('L1.15.LAIN_LAIN', '', '2027-02', 2500000)
add('L1.13.DIVIDEN', '', '2027-03', 600000000)

# ---------------------------------------------------------------- lapis umum: aset tetap, sewa, pendanaan
for a, (tuj, umur, tgl, harga, akum, sisa) in AS.items():
    add('L1.11.TUJUAN', ix(a=a), '*', tuj); add('L1.11.UMUR', ix(a=a), '*', umur)
    if sisa: add('L1.11.NILAI_SISA', ix(a=a), '*', sisa)
    if tgl: add('L1.11.TGL', ix(a=a), '*', tgl); add('L1.11.HARGA_AWAL', ix(a=a), '*', harga); add('L1.11.AKUM_AWAL', ix(a=a), '*', akum)
add('L1.11.CAPEX', ix(a='press curing baru'), '2027-01', 700000000)
add('L1.11.CAPEX', ix(a='press curing baru'), '2027-02', 300000000)
add('L1.11.BULAN_SIAP', ix(a='press curing baru'), '*', '2027-02')
add('L1.11.BULAN_LEPAS', ix(a='kendaraan distribusi'), '*', '2027-03')
add('L1.11.HASIL_JUAL', ix(a='kendaraan distribusi'), '2027-03', 300000000)
add('L1.12.TUJUAN_SEWA', ix(l=SEWA), '*', 'PABRIK'); add('L1.12.MULAI_SEWA', ix(l=SEWA), '*', '2027-02')
add('L1.12.MASA_SEWA', ix(l=SEWA), '*', 24); add('L1.12.DISKONTO', ix(l=SEWA), '*', .12)
for t in ('2027-02', '2027-03'): add('L1.12.BAYAR_SEWA', ix(l=SEWA), t, 20000000)
add('L1.12.PREPAID_BAYAR', '', '2027-01', 36000000); add('L1.12.MASA_MANFAAT', '', '*', 12)
add('L1.12.JENIS', ix(f='kredit investasi'), '*', 'BERJANGKA'); add('L1.12.JENIS', ix(f='rekening koran'), '*', 'REVOLVER')
add('L1.12.BUNGA_PCT', ix(f='kredit investasi'), '*', .11); add('L1.12.BUNGA_PCT', ix(f='rekening koran'), '*', .14)
add('L1.12.CAIR', ix(f='kredit investasi'), '2027-01', 600000000)
for t in T: add('L1.12.ANGSURAN', ix(f='kredit investasi'), t, 50000000)
add('L1.12.PLAFON', ix(f='rekening koran'), '*', 3000000000)
add('L1.12.KAS_MIN', '', '*', 800000000)
W('isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ---------------------------------------------------------------- saldo awal 31 Des 2026 dan neraca saldo pembuka
SA = []
def sa(i, idx, v): SA.append([i, idx, num(v)])
KAS = 2500000000
sa('L1.15.KAS', '', KAS)
PIUT = {OEM: 5400000000, AFT: 3500000000, EKS: 880000000, DAR: 115000000}
CK = {OEM: .005, AFT: .02, EKS: .01, DAR: 0}
for c in C:
    sa('L1.14.PIUTANG', ix(c=c), PIUT[c])
    if CK[c]: sa('L1.14.CKPN_SALDO', ix(c=c), PIUT[c] * CK[c])
STOK_M = {BAJA: (38000, 14200), KARET: (34000, 32700), KIMIA: (8300, 40700), KAIN: (8000, 55600), CAT: (900, 86800), SUB: (0, 0), KMS: (6000, 5050)}
for m, (q, h) in STOK_M.items():
    if q: sa(E + 'STOK_UNIT', ix(m=m), q); sa(E + 'SALDO_BAHAN', ix(m=m), q * h)
JADI = {KOM: (17000, 28500, 100000000), BAN: (1400, 420000, 60000000), VUL: (270, 680000, 100000000)}  # unit, biaya per unit, saldo WIP
for p, (q, h, w) in JADI.items(): sa(E + 'SALDO_WIP', ix(p=p), w); sa(E + 'STOK_JADI_UNIT', ix(p=p), q); sa(E + 'SALDO_JADI', ix(p=p), q * h)
for a, (tuj, umur, tgl, harga, akum, sisa) in AS.items():
    sa('L1.11.HARGA', ix(a=a), harga); sa('L1.11.AKUM', ix(a=a), akum); sa('L1.11.ADP', ix(a=a), 0)
sa('L1.12.PINJAMAN', ix(f='kredit investasi'), 3000000000); sa('L1.12.PINJAMAN', ix(f='rekening koran'), 0)
sa('L1.12.ROU', ix(l=SEWA), 0); sa('L1.12.LIAB_SEWA', ix(l=SEWA), 0)
sa('L1.12.PREPAID_SALDO', '', 20000000); sa('L1.12.AKRUAL', '', 30000000); sa('L1.12.PROVISI', '', 0)
UB, UL = 3300000000, 420000000
sa('L1.14.UTANG_BAHAN', '', UB); sa('L1.14.UTANG_LAIN', '', UL)
UT = {}
for k, (hc, gp, tj, lb) in SDM.items():
    bln = hc * (gp + tj)
    g_, b_, t_ = round(bln * 5 / 31, -5), round(bln * .1, -5), round(bln * 9 / 12, -5)
    sa('L1.9.UTANG_GAJI', ix(k=k), g_); sa('L1.9.UTANG_BPJS', ix(k=k), b_); sa('L1.9.UTANG_THR', ix(k=k), t_); sa('L1.9.UTANG_BONUS', ix(k=k), 0)
    UT[k] = (g_, b_, t_)
LIMB, PPN = 450000000, 160000000
sa('L1.9.LIAB_IMBALAN', '', LIMB); sa('L1.13.SALDO_PPN', '', PPN); sa('L1.13.UTANG_PPH', '', 0); sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', 0)
MODAL = 6000000000
sa('L1.13.MODAL', '', MODAL); sa('L1.13.AKUM_OCI', '', 0)
d = dict(KAS=KAS, PIUTANG=sum(PIUT.values()), CKPN=-sum(PIUT[c] * CK[c] for c in C), PREPAID=20000000,
         PERS_BAHAN=sum(q * h for q, h in STOK_M.values()), PERS_WIP=sum(w for _, _, w in JADI.values()), PERS_JADI=sum(q * h for q, h, _ in JADI.values()),
         ASET_TETAP=sum(v[3] for v in AS.values()), AKUM=-sum(v[4] for v in AS.values()), UTANG_USAHA=-UB, UTANG_LAIN=-UL, AKRUAL=-30000000,
         UTANG_THR=-sum(v[2] for v in UT.values()), UTANG_GAJI=-sum(v[0] for v in UT.values()), UTANG_BPJS=-sum(v[1] for v in UT.values()),
         LIAB_IMBALAN=-LIMB, UTANG_PPN=-PPN, UTANG_BANK=-3000000000, MODAL=-MODAL)
d = {k: F(str(v)) if isinstance(v, float) else F(v) for k, v in d.items()}
d['SALDO_LABA'] = -sum(d.values())                          # saldo laba sebagai penyeimbang neraca pembuka
sa('L1.13.SALDO_LABA', '', -d['SALDO_LABA'])
W('saldo_awal.csv', ['id', 'indeks', 'nilai'], SA)
W('tb_awal.csv', ['akun', 'nilai'], [[k, num(v)] for k, v in d.items()])
assert sum(d.values()) == 0
print('isian', len(IS), 'saldo awal', len(SA), 'saldo laba awal', num(-d['SALDO_LABA']))
