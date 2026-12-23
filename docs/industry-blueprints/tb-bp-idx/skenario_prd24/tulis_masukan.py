"""Masukan REKAAN PRD-24 (pabrik alat kesehatan sekali pakai rekaan: sarung tangan, masker medis, kasa dan perban, produk steril),
tiga bulan BP Jan-Mar 2027. Satuan produk: box.

Pakai: python3 tulis_masukan.py [folder keluaran]   (baku: /home/claude/backtest/PRD-24/masukan)
Lapis umum berangkat dari masukan PRD-03/PRD-22 (struktur sama, besaran disesuaikan). Isian engine dan lapis khusus ditulis baru.
Isian ditaruh di lapis paling khusus: sel engine yang punya pengisi lapis 3 (masuk_ke) tidak diisi langsung.
Semua angka REKAAN. Tanpa nama perusahaan, orang, merek, atau kota.
"""
import csv, os, sys
from fractions import Fraction as F

OUT = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/backtest/PRD-24/masukan'
os.makedirs(OUT, exist_ok=True)
T = ['2027-01', '2027-02', '2027-03']
HARI = {'2027-01': 31, '2027-02': 28, '2027-03': 31}
K3, E = 'L3.PRD24.', 'L2.E2.'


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
P = ['sarung tangan', 'masker medis', 'kasa dan perban', 'produk steril']
SRT, MSK, KSA, STL = P
C = ['distributor alat kesehatan', 'rumah sakit dan klinik', 'ritel dan apotek', 'ekspor']
DST, RS, RTL, EKS = C
S = ['compounding', 'lini celup', 'perakitan masker', 'potong dan lipat kasa', 'sterilisasi', 'inspeksi dan kemas']
CMP, CLP, PMS, PLK, STR, INS = S
BASIS_UPAH = {CMP: 'BULANAN', CLP: 'BULANAN', PMS: 'JAM', PLK: 'JAM', STR: 'BULANAN', INS: 'BORONG'}
M = ['lateks atau nitril', 'bahan kimia compound', 'non-woven dan komponen masker', 'kain kasa dan kapas', 'jasa sterilisasi EO', 'kemasan primer', 'box dan karton']
NIT, KIM, NWV, KAS_, EO, PRM, BOX = M
KEL = {NIT: 'FORMULA', KIM: 'FORMULA', NWV: 'FORMULA', KAS_: 'FORMULA', EO: 'LAIN', PRM: 'LAIN', BOX: 'LAIN'}
BASIS_PAKAI = {NIT: 'MASUK', KIM: 'MASUK', NWV: 'MASUK', KAS_: 'MASUK', EO: 'BAGUS', PRM: 'BAGUS', BOX: 'BAGUS'}
J = ['listrik', 'gas']
G = ['SDM tidak langsung', 'staf pabrik', 'penyusutan pabrik', 'listrik pabrik', 'air dan utilitas', 'pemeliharaan mesin', 'pemeliharaan bangunan',
     'rumah tangga pabrik', 'mutu dan sanitasi', 'asuransi pabrik']
KLP = ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK', 'JUAL', 'UMUM']
DEPT = 'keuangan dan umum'
# aset: tujuan, umur bulan, tgl perolehan, harga awal, akum awal, nilai sisa
AS = {
 'lini celup dan compounding': ('PABRIK', 120, '2022-01', 5000000000, 2500000000, 0),
 'mesin masker dan kasa': ('PABRIK', 60, '2024-01', 1800000000, 1080000000, 0),
 'ruang aerasi steril baru': ('PABRIK', 96, None, 0, 0, 60000000),
 'kendaraan distribusi': ('JUAL', 96, '2023-01', 400000000, 160000000, 80000000),
 'peralatan kantor': ('UMUM', 36, '2025-07', 60000000, 30000000, 0),
}
SEWA = 'gudang karantina dan barang jadi'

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
for t, v in zip(T, (5, 4, 7)): add('L1.1.HARI_LIBUR', '', t, v)      # Maret: libur hari raya dan cuti bersama
for t in T: add('L1.1.INFLASI', '', t, 0.003)
add('L1.1.NAIK_UPAH', '', '2027-01', 0.065)

# ---------------------------------------------------------------- penjualan (lapis 3: permintaan dan tahan izin -> L2.E2.VOL_JUAL)
VOL = {  # p -> permintaan total per bulan; porsi kanal
 SRT: ((66000, 70000, 84000), {DST: .5, RS: .25, RTL: .1, EKS: .15}),
 MSK: ((85000, 80000, 95000), {DST: .45, RS: .3, RTL: .2, EKS: .05}),
 KSA: ((30000, 28000, 33000), {DST: .5, RS: .35, RTL: .15}),
 STL: ((8000, 8500, 10000), {DST: .3, RS: .7}),
}
for p, (tot, porsi) in VOL.items():
    for c, q in porsi.items(): bulanan(K3 + 'PERMINTAAN', ix(p=p, c=c), [round(v * q) for v in tot])
# SKU tertahan izin edar: varian produk steril baru menunggu izin (Jan 20%, Feb 10%), masker satu varian tertahan sepanjang kuartal
bulanan(K3 + 'TAHAN_IZIN_PCT', ix(p=STL), [.2, .1, 0])
add(K3 + 'TAHAN_IZIN_PCT', ix(p=MSK), '*', .02)
HRG = {SRT: {DST: 44000, RS: 47000, RTL: 53000, EKS: 42000}, MSK: {DST: 15000, RS: 16500, RTL: 19500, EKS: 14000},
       KSA: {DST: 27500, RS: 29500, RTL: 33500}, STL: {DST: 48000, RS: 52000}}
for p, hc in HRG.items():
    for c, v in hc.items(): add(K3 + 'HARGA_BOX', ix(p=p, c=c), '*', v)
add(K3 + 'HARGA_BOX', ix(p=SRT, c=EKS), '2027-03', 43500)      # harga ekspor naik di Maret
for c, v in {DST: .05, RS: .02, RTL: .08}.items(): add(K3 + 'DISKON_KANAL', ix(c=c), '*', v)
RET = {(SRT, DST): .005, (SRT, RS): .003, (SRT, RTL): .01, (SRT, EKS): .002, (MSK, DST): .005, (MSK, RTL): .015, (KSA, DST): .004, (KSA, RTL): .01,
       (STL, DST): .003, (STL, RS): .002}
for (p, c), v in RET.items(): add(K3 + 'RETUR_KANAL', ix(p=p, c=c), '*', v)
add(E + 'KLAIM_PCT', ix(p=SRT, c=RS), '*', .004)               # engine tanpa pengisi lapis 3: klaim mutu tender rumah sakit
for p, v in {SRT: .6, MSK: .3, KSA: .4}.items(): add(K3 + 'AFAL_JUAL_PCT', ix(p=p), '*', v)   # produk steril: reject dimusnahkan
for p, v in {SRT: 15000, MSK: 4000, KSA: 6000}.items(): add(K3 + 'NRV_AFAL', ix(p=p), '*', v)

# ---------------------------------------------------------------- kapasitas dan jam (lapis 3)
LINI = {CMP: 1, CLP: 2, PMS: 3, PLK: 2, STR: 1, INS: 4}
SHIFT = {CMP: 3, CLP: 2, PMS: 2, PLK: 1, STR: 1, INS: 1}
JAMSH = {s: 8 for s in S}
KAPJ = {CMP: 400, CLP: 120, PMS: 110, PLK: 150, STR: 200, INS: 400}
SETUP_JAM = {CMP: .5, CLP: 2, PMS: .5, PLK: .5, STR: 1}
SETUP_KALI = {CMP: 30, CLP: 8, PMS: 20, PLK: 20, STR: 10}
HENTI_LAIN = {CMP: .04, CLP: .06, PMS: .05, PLK: .05, STR: .05, INS: .03}
ORANG = {CMP: 2, CLP: 6, PMS: 2, PLK: 7, STR: 3, INS: 6}
for s in S:
    add(K3 + 'BASIS_UPAH_L3', ix(s=s), '*', BASIS_UPAH[s])
    add(K3 + 'LINI_L3', ix(s=s), '*', LINI[s]); add(K3 + 'SHIFT_L3', ix(s=s), '*', SHIFT[s]); add(K3 + 'JAM_SHIFT_L3', ix(s=s), '*', JAMSH[s])
    add(K3 + 'KAP_JAM_L3', ix(s=s), '*', KAPJ[s]); add(K3 + 'HENTI_LAIN_PCT', ix(s=s), '*', HENTI_LAIN[s]); add(K3 + 'ORANG_LINI', ix(s=s), '*', ORANG[s])
    if s in SETUP_JAM: add(K3 + 'SETUP_JAM', ix(s=s), '*', SETUP_JAM[s]); add(K3 + 'SETUP_KALI', ix(s=s), '*', SETUP_KALI[s])
add(E + 'SHIFT_CADANGAN', ix(s=CLP), '*', 1)                     # engine tanpa pengisi lapis 3
add(E + 'BIAYA_SHIFT_DASAR', ix(s=CLP), '*', 75000000)
add(E + 'HC_HARIAN', '', '*', 12)
add(K3 + 'UTIL_NORMAL', '', '*', 0.85)
# rute: stasiun yang tidak dilewati produk ditandai L2.E2.TIDAK_LEWAT = YA (BP-SKEMA par. 14; engine tanpa pengisi lapis 3).
# Jam, energi, dan reject hanya diisi di stasiun rute. Penanda diturunkan dari pasangan JM di bawah.
JM = {(SRT, CMP): .0025, (SRT, CLP): F(1, 120), (SRT, INS): .0015,
      (MSK, PMS): F(1, 110), (MSK, INS): .001,
      (KSA, PLK): .006, (KSA, INS): .0015,
      (STL, PLK): .01, (STL, STR): .005, (STL, INS): .003}
for (p, s), v in JM.items(): add(K3 + 'JAM_MESIN_STD', ix(p=p, s=s), '*', v)
for p in P:
    for s in S:
        if (p, s) not in JM: add(E + 'TIDAK_LEWAT', ix(p=p, s=s), '*', 'YA')
JO = {(SRT, CMP): .005, (SRT, CLP): .03, (SRT, INS): .02,
      (MSK, PMS): .02, (MSK, INS): .01,
      (KSA, PLK): .05, (KSA, INS): .02,
      (STL, PLK): .08, (STL, STR): .02, (STL, INS): .04}
for (p, s), v in JO.items(): add(K3 + 'JAM_ORANG_STD', ix(p=p, s=s), '*', v)
REJ = {(SRT, CMP): .005, (SRT, CLP): .04, (SRT, INS): .01,
       (MSK, PMS): .02, (MSK, INS): .005,
       (KSA, PLK): .01, (KSA, INS): .005,
       (STL, PLK): .01, (STL, STR): .005, (STL, INS): .01}
for (p, s), v in REJ.items(): add(K3 + 'REJECT_STASIUN', ix(p=p, s=s), '*', v)
add(K3 + 'TARIF_BORONG_L3', ix(s=INS), '*', 350)
add('L1.9.TARIF_JAM_HARIAN', '', '*', 24000)

# ---------------------------------------------------------------- resep (lapis 3)
KOEF = {(SRT, NIT): .40, (SRT, KIM): .04, (MSK, NWV): .16, (KSA, KAS_): .22, (STL, KAS_): .15, (STL, NWV): .03}
for (p, m), v in KOEF.items(): add(K3 + 'KOEF_BAHAN', ix(p=p, m=m), '*', v)
# sterilisasi EO jasa luar: siklus per box = 1 / (box per palet x palet per siklus). Hanya produk steril.
# Produk lain box per palet kosong: SIKLUS_PER_BOX dijaga menjadi nol (BP-SKEMA par. 13)
add(K3 + 'PALET_PER_SIKLUS', '', '*', 20)
add(K3 + 'BOX_PER_PALET', ix(p=STL), '*', 60)
for p, v in {SRT: 1, MSK: 5, KSA: 10, STL: 10}.items(): add(K3 + 'KEMASAN_PRIMER_BOX', ix(p=p), '*', v)
for p, v in {SRT: 1.1, MSK: 1.05, KSA: 1.1, STL: 1.2}.items(): add(K3 + 'KARTON_BOX', ix(p=p), '*', v)
for m, v in {NIT: .015, KIM: .02, NWV: .01, KAS_: .015, PRM: .01, BOX: .01}.items(): add(K3 + 'SELISIH_PAKAI_STD', ix(m=m), '*', v)
for m in M:
    add(K3 + 'KELOMPOK_BAHAN', ix(m=m), '*', KEL[m])
    add(E + 'BASIS_PAKAI', ix(m=m), '*', BASIS_PAKAI[m])        # engine tanpa pengisi lapis 3

# ---------------------------------------------------------------- harga bahan (lapis 3 -> HARGA_LANDED -> L2.E2.HARGA_LOKAL), stok
PO = {NIT: (34000, 35000, 35500), KIM: (48000,) * 3, NWV: (41000,) * 3, KAS_: (60000, 60000, 61000), EO: (15000000,) * 3, PRM: (300,) * 3,
      BOX: (1500,) * 3}
ANGKUT = {NIT: 400, KIM: 500, NWV: 300, KAS_: 400, EO: 500000, PRM: 5, BOX: 20}
POT = {NIT: .01, KIM: 0, NWV: .005, KAS_: .01, EO: 0, PRM: .02, BOX: 0}
SUSUT = {NIT: .003, KIM: .005, NWV: .002, KAS_: .004, EO: 0, PRM: 0, BOX: .005}
HSTOK = {NIT: 25, KIM: 30, NWV: 20, KAS_: 25, EO: 0, PRM: 30, BOX: 20}
for m in M:
    bulanan(K3 + 'HARGA_PO', ix(m=m), list(PO[m])); add(K3 + 'ONGKOS_ANGKUT', ix(m=m), '*', ANGKUT[m])
    if POT[m]: add(K3 + 'POTONGAN_LOT', ix(m=m), '*', POT[m])
    if SUSUT[m]: add(K3 + 'SUSUT_TERIMA', ix(m=m), '*', SUSUT[m])
    if HSTOK[m]: add(K3 + 'HARI_STOK', ix(m=m), '*', HSTOK[m])

# ---------------------------------------------------------------- energi (lapis 3)
EN = {(SRT, CMP, 'listrik'): .3, (SRT, CLP, 'listrik'): 1.5, (SRT, CLP, 'gas'): .45, (SRT, INS, 'listrik'): .05,
      (MSK, PMS, 'listrik'): .35, (MSK, INS, 'listrik'): .03,
      (KSA, PLK, 'listrik'): .2, (KSA, INS, 'listrik'): .05,
      (STL, PLK, 'listrik'): .3, (STL, STR, 'listrik'): .5, (STL, INS, 'listrik'): .05}
for (p, s, j), v in EN.items(): add(K3 + 'ENERGI_STD', ix(p=p, s=s, j=j), '*', v)
for j, v in {'listrik': 1450, 'gas': 7000}.items(): add(K3 + 'HARGA_ENERGI_L3', ix(j=j), '*', v)

# ---------------------------------------------------------------- stok jadi dan proses (lapis 3)
for p, v in {SRT: 20, MSK: 20, KSA: 15, STL: 25}.items(): add(K3 + 'HARI_FG', ix(p=p), '*', v)
for p, v in {SRT: 2, MSK: 1, KSA: 1, STL: 2}.items(): add(K3 + 'HARI_PROSES', ix(p=p), '*', v)
for p, v in {SRT: 1, STL: 7}.items(): add(K3 + 'HARI_KARANTINA', ix(p=p), '*', v)         # rilis lot sarung tangan, aerasi dan rilis steril
for p, v in {SRT: .002, MSK: .003, KSA: .002, STL: .005}.items(): add(K3 + 'HAPUS_PCT', ix(p=p), '*', v)
for p, v in {SRT: 600, MSK: 500, KSA: 300, STL: 200}.items(): add(E + 'LUAS_PRODUK', ix(p=p), '*', v)   # engine tanpa pengisi lapis 3

# ---------------------------------------------------------------- overhead pabrik (engine; porsi variabel lewat lapis 3)
add(E + 'PORSI_BERSAMA', '', '*', 1)
for k, v in {'LISTRIK': 50e6, 'AIR': 15e6, 'PEML_MESIN': 35e6, 'PEML_BANG': 10e6, 'RT_PABRIK': 10e6, 'MUTU': 30e6, 'ASURANSI_PABRIK': 8e6}.items():
    add(E + f'POOL_{k}_DASAR', '', '*', int(v))
for k, v in {'LISTRIK': 15000, 'AIR': 3000, 'PEML_MESIN': 8000}.items(): add(E + f'POOL_{k}_TARIF', '', '*', v)
for g, v in {'listrik pabrik': .5, 'air dan utilitas': .4, 'pemeliharaan mesin': .3}.items(): add(K3 + 'POOL_VAR_L3', ix(g=g), '*', v)

# ---------------------------------------------------------------- lapis umum: SDM
SDM = {  # hc, gaji, tunjangan, lembur
 'LANGSUNG': (72, 4300000, 400000, .08), 'TIDAK_LANGSUNG': (20, 4100000, 300000, .05), 'STAF_PABRIK': (10, 8500000, 1200000, None),
 'JUAL': (10, 6000000, 1500000, None), 'UMUM': (10, 9000000, 2000000, None)}
for k, (hc, gp, tj, lb) in SDM.items():
    add('L1.9.HC_DASAR', ix(k=k), '*', hc); add('L1.9.GAJI_POKOK', ix(k=k), '*', gp); add('L1.9.TUNJANGAN', ix(k=k), '*', tj)
    if lb: add('L1.9.LEMBUR_PCT', ix(k=k), '*', lb)
    add('L1.9.FAKTOR_THR', ix(k=k), '*', 1); add('L1.9.FAKTOR_BONUS', ix(k=k), '*', 1)
for i, v in [('BULAN_THR', 3), ('BULAN_BONUS', 12), ('TARIF_KES', .04), ('BATAS_KES', 12000000), ('TARIF_JHT', .037), ('TARIF_JKK', .0054), ('TARIF_JKM', .003),
             ('TARIF_JP', .02), ('BATAS_JP', 10000000), ('HARI_BAYAR_GAJI', 5), ('HARI_BAYAR_BPJS', 10)]:
    add('L1.9.' + i, '', '*', v)
add('L1.12.HARI_AKRUAL', '', '*', 5)
add('L1.9.IMBALAN_KERJA', '', '*', 9000000)
add('L1.9.BAYAR_PESANGON', '', '2027-02', 10000000)

# ---------------------------------------------------------------- lapis umum: beban jual dan umum
add('L1.10.SEWA_KANTOR_DASAR', ix(d=DEPT), '*', 12000000)
add('L1.10.PROFESIONAL_DASAR', ix(d=DEPT), '*', 30000000)      # termasuk konsultan regulasi izin edar
add('L1.10.ATK_DASAR', ix(d=DEPT), '*', 3000000)
for c, v in {DST: 400, RS: 900, RTL: 1500, EKS: 1200}.items(): add('L1.8.KIRIM_UNIT', ix(c=c), '*', v)
add('L1.8.KOMISI_PCT', ix(c=RS), '*', .01)
add('L1.8.PROMOSI_DASAR', '', '*', 60000000)
add('L1.8.LISTING', ix(c=RTL), '*', 8000000)

# ---------------------------------------------------------------- lapis umum: modal kerja dan pajak
for c, (dso, ck, ppn) in {DST: (45, .01, 1), RS: (60, .02, 1), RTL: (30, .01, 1), EKS: (45, .005, 0)}.items():
    add('L1.14.DSO', ix(c=c), '*', dso); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', ppn)
    if ck: add('L1.14.CKPN_PCT', ix(c=c), '*', ck)
add('L1.14.DPO_BAHAN', '', '*', 30); add('L1.14.DPO_LAIN', '', '*', 20)
add('L1.13.TARIF_PPN', '', '*', .11); add('L1.13.PORSI_PPN_MASUKAN', '', '*', .9); add('L1.13.TARIF_PPH', '', '*', .22)
for t in T:
    add('L1.13.KOREKSI', '', t, 4000000); add('L1.13.PPH25', '', t, 30000000); add('L1.15.PDPT_BUNGA', '', t, 600000)
add('L1.15.LAIN_LAIN', '', '2027-02', 2000000)
add('L1.13.DIVIDEN', '', '2027-03', 500000000)

# ---------------------------------------------------------------- lapis umum: aset tetap, sewa, pendanaan
for a, (tuj, umur, tgl, harga, akum, sisa) in AS.items():
    add('L1.11.TUJUAN', ix(a=a), '*', tuj); add('L1.11.UMUR', ix(a=a), '*', umur)
    if sisa: add('L1.11.NILAI_SISA', ix(a=a), '*', sisa)
    if tgl: add('L1.11.TGL', ix(a=a), '*', tgl); add('L1.11.HARGA_AWAL', ix(a=a), '*', harga); add('L1.11.AKUM_AWAL', ix(a=a), '*', akum)
add('L1.11.CAPEX', ix(a='ruang aerasi steril baru'), '2027-01', 400000000)
add('L1.11.CAPEX', ix(a='ruang aerasi steril baru'), '2027-02', 200000000)
add('L1.11.BULAN_SIAP', ix(a='ruang aerasi steril baru'), '*', '2027-02')
add('L1.11.BULAN_LEPAS', ix(a='kendaraan distribusi'), '*', '2027-03')
add('L1.11.HASIL_JUAL', ix(a='kendaraan distribusi'), '2027-03', 250000000)
add('L1.12.TUJUAN_SEWA', ix(l=SEWA), '*', 'PABRIK'); add('L1.12.MULAI_SEWA', ix(l=SEWA), '*', '2027-02')
add('L1.12.MASA_SEWA', ix(l=SEWA), '*', 24); add('L1.12.DISKONTO', ix(l=SEWA), '*', .12)
for t in ('2027-02', '2027-03'): add('L1.12.BAYAR_SEWA', ix(l=SEWA), t, 15000000)
add('L1.12.PREPAID_BAYAR', '', '2027-01', 36000000); add('L1.12.MASA_MANFAAT', '', '*', 12)
add('L1.12.JENIS', ix(f='kredit investasi'), '*', 'BERJANGKA'); add('L1.12.JENIS', ix(f='rekening koran'), '*', 'REVOLVER')
add('L1.12.BUNGA_PCT', ix(f='kredit investasi'), '*', .11); add('L1.12.BUNGA_PCT', ix(f='rekening koran'), '*', .14)
add('L1.12.CAIR', ix(f='kredit investasi'), '2027-01', 400000000)
for t in T: add('L1.12.ANGSURAN', ix(f='kredit investasi'), t, 45000000)
add('L1.12.PLAFON', ix(f='rekening koran'), '*', 2500000000)
add('L1.12.KAS_MIN', '', '*', 700000000)
W('isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ---------------------------------------------------------------- saldo awal 31 Des 2026 dan neraca saldo pembuka
SA = []
def sa(i, idx, v): SA.append([i, idx, num(v)])
KAS = 1800000000
sa('L1.15.KAS', '', KAS)
PIUT = {DST: 3800000000, RS: 3600000000, RTL: 800000000, EKS: 700000000}
CK = {DST: .01, RS: .02, RTL: .01, EKS: .005}
for c in C:
    sa('L1.14.PIUTANG', ix(c=c), PIUT[c])
    if CK[c]: sa('L1.14.CKPN_SALDO', ix(c=c), PIUT[c] * CK[c])
STOK_M = {NIT: (30000, 34800), KIM: (3000, 48500), NWV: (9300, 41500), KAS_: (6500, 60500), EO: (0, 0), PRM: (875000, 300), BOX: (140000, 1520)}
for m, (q, h) in STOK_M.items():
    if q: sa(E + 'STOK_UNIT', ix(m=m), q); sa(E + 'SALDO_BAHAN', ix(m=m), q * h)
JADI = {SRT: (48000, 31000, 100000000), MSK: (60000, 12500, 30000000), KSA: (14000, 24000, 20000000), STL: (6000, 36000, 60000000)}  # unit, biaya per unit, saldo WIP
for p, (q, h, w) in JADI.items(): sa(E + 'SALDO_WIP', ix(p=p), w); sa(E + 'STOK_JADI_UNIT', ix(p=p), q); sa(E + 'SALDO_JADI', ix(p=p), q * h)
for a, (tuj, umur, tgl, harga, akum, sisa) in AS.items():
    sa('L1.11.HARGA', ix(a=a), harga); sa('L1.11.AKUM', ix(a=a), akum); sa('L1.11.ADP', ix(a=a), 0)
sa('L1.12.PINJAMAN', ix(f='kredit investasi'), 2500000000); sa('L1.12.PINJAMAN', ix(f='rekening koran'), 0)
sa('L1.12.ROU', ix(l=SEWA), 0); sa('L1.12.LIAB_SEWA', ix(l=SEWA), 0)
sa('L1.12.PREPAID_SALDO', '', 15000000); sa('L1.12.AKRUAL', '', 25000000); sa('L1.12.PROVISI', '', 0)
UB, UL = 3400000000, 600000000
sa('L1.14.UTANG_BAHAN', '', UB); sa('L1.14.UTANG_LAIN', '', UL)
UT = {}
for k, (hc, gp, tj, lb) in SDM.items():
    bln = hc * (gp + tj)
    g_, b_, t_ = round(bln * 5 / 31, -5), round(bln * .1, -5), round(bln * 9 / 12, -5)
    sa('L1.9.UTANG_GAJI', ix(k=k), g_); sa('L1.9.UTANG_BPJS', ix(k=k), b_); sa('L1.9.UTANG_THR', ix(k=k), t_); sa('L1.9.UTANG_BONUS', ix(k=k), 0)
    UT[k] = (g_, b_, t_)
LIMB, PPN = 380000000, 150000000
sa('L1.9.LIAB_IMBALAN', '', LIMB); sa('L1.13.SALDO_PPN', '', PPN); sa('L1.13.UTANG_PPH', '', 0); sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', 0)
MODAL = 5000000000
sa('L1.13.MODAL', '', MODAL); sa('L1.13.AKUM_OCI', '', 0)
d = dict(KAS=KAS, PIUTANG=sum(PIUT.values()), CKPN=-sum(PIUT[c] * CK[c] for c in C), PREPAID=15000000,
         PERS_BAHAN=sum(q * h for q, h in STOK_M.values()), PERS_WIP=sum(w for _, _, w in JADI.values()), PERS_JADI=sum(q * h for q, h, _ in JADI.values()),
         ASET_TETAP=sum(v[3] for v in AS.values()), AKUM=-sum(v[4] for v in AS.values()), UTANG_USAHA=-UB, UTANG_LAIN=-UL, AKRUAL=-25000000,
         UTANG_THR=-sum(v[2] for v in UT.values()), UTANG_GAJI=-sum(v[0] for v in UT.values()), UTANG_BPJS=-sum(v[1] for v in UT.values()),
         LIAB_IMBALAN=-LIMB, UTANG_PPN=-PPN, UTANG_BANK=-2500000000, MODAL=-MODAL)
d = {k: F(str(v)) if isinstance(v, float) else F(v) for k, v in d.items()}
d['SALDO_LABA'] = -sum(d.values())                          # saldo laba sebagai penyeimbang neraca pembuka
sa('L1.13.SALDO_LABA', '', -d['SALDO_LABA'])
W('saldo_awal.csv', ['id', 'indeks', 'nilai'], SA)
W('tb_awal.csv', ['akun', 'nilai'], [[k, num(v)] for k, v in d.items()])
assert sum(d.values()) == 0
print('isian', len(IS), 'saldo awal', len(SA), 'saldo laba awal', num(-d['SALDO_LABA']))
