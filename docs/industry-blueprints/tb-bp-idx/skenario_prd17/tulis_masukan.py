"""Masukan REKAAN PRD-17 (pabrik kemasan plastik rekaan: cetak injeksi, cetak tiup, kantong film cetak), tiga bulan BP Jan-Mar 2027.

Pakai: python3 tulis_masukan.py [folder keluaran]   (baku: /home/claude/backtest/PRD-17/masukan)
Lapis umum berangkat dari masukan PRD-03 (struktur sama, besaran disesuaikan). Isian engine dan lapis khusus ditulis baru.
Isian ditaruh di lapis paling khusus: sel engine yang punya pengisi lapis 3 (masuk_ke) tidak diisi langsung.
Semua angka REKAAN. Tanpa nama perusahaan, orang, merek, atau kota.
"""
import csv, os, sys
from fractions import Fraction as F

OUT = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/backtest/PRD-17/masukan'
os.makedirs(OUT, exist_ok=True)
T = ['2027-01', '2027-02', '2027-03']
HARI = {'2027-01': 31, '2027-02': 28, '2027-03': 31}
K3, E = 'L3.PRD17.', 'L2.E2.'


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
P = ['ember dan tutup', 'botol dan jeriken', 'kantong film cetak']
EMB, BTL, KTG = P
C = ['distributor dan grosir', 'pabrik pengguna kemasan', 'ritel modern']
DIS, PAB, RIT = C
S = ['pencampuran', 'molding', 'ekstrusi film', 'cetak dan laminasi', 'potong dan kantong', 'uji dan kemas']
CAM, MLD, EKS, CTK, PTG, KMS = S
GRUP = {s: ('SIKLUS' if s == MLD else 'LAIN') for s in S}
BASIS_UPAH = {CAM: 'BULANAN', MLD: 'BULANAN', EKS: 'BULANAN', CTK: 'BULANAN', PTG: 'BORONG', KMS: 'BORONG'}
# rute: produk cetak tidak lewat stasiun film, kantong tidak lewat molding (L2.E2.TIDAK_LEWAT, BP-SKEMA §14)
TIDAK_LEWAT = [(EMB, EKS), (EMB, CTK), (EMB, PTG), (BTL, EKS), (BTL, CTK), (BTL, PTG), (KTG, MLD)]
M = ['resin', 'masterbatch', 'tinta cetak', 'film laminasi', 'perekat']
KEL = {'resin': 'CAMPURAN', 'masterbatch': 'CAMPURAN', 'tinta cetak': 'PENOLONG', 'perekat': 'PENOLONG', 'film laminasi': 'LAMINASI'}
BASIS_PAKAI = {'resin': 'MASUK', 'masterbatch': 'MASUK', 'tinta cetak': 'PROSES', 'perekat': 'PROSES', 'film laminasi': 'PROSES'}
J = ['listrik', 'gas']
G = ['SDM tidak langsung', 'staf pabrik', 'penyusutan pabrik', 'listrik pabrik', 'air dan utilitas', 'pemeliharaan mesin', 'pemeliharaan bangunan',
     'rumah tangga pabrik', 'mutu dan sanitasi', 'asuransi pabrik']
KLP = ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK', 'JUAL', 'UMUM']
DEPT = 'keuangan dan umum'
# aset: tujuan, umur bulan, tgl perolehan, harga awal, akum awal, nilai sisa
AS = {
 'mesin injeksi dan tiup': ('PABRIK', 120, '2021-01', 2400000000, 1440000000, 0),
 'cetakan dan silinder cetak': ('PABRIK', 60, '2024-01', 900000000, 540000000, 0),
 'mesin ekstrusi baru': ('PABRIK', 96, None, 0, 0, 40000000),
 'kendaraan distribusi': ('JUAL', 96, '2023-01', 360000000, 144000000, 72000000),
 'peralatan kantor': ('UMUM', 36, '2025-07', 48000000, 24000000, 0),
}
SEWA = 'gudang barang jadi'

ang = [['p', 'E2', p, ''] for p in P] + [['c', 'E2', c, ''] for c in C]
ang += [['s', 'E2', s, f'{K3}GRUP_STASIUN={GRUP[s]};{K3}BASIS_UPAH_L3={BASIS_UPAH[s]}'] for s in S]
ang += [['m', 'E2', m, f'{K3}KELOMPOK_BAHAN={KEL[m]}'] for m in M]
ang += [['j', 'E2', j, ''] for j in J] + [['g', 'E2', g, ''] for g in G]
ang += [['k', 'L1', k, ''] for k in KLP] + [['u', 'L1', u, ''] for u in ('PABRIK', 'JUAL', 'UMUM')] + [['d', 'L1', DEPT, '']]
for a, v in AS.items():
    ang.append(['a', 'L1', a, f'L1.11.TUJUAN={v[0]}' + (f';{K3}KELAS_CETAKAN=CETAKAN' if a == 'cetakan dan silinder cetak' else '')])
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
 EMB: ((88000, 70000, 116000), {DIS: .5, PAB: .2, RIT: .3}),
 BTL: ((200000, 170000, 250000), {DIS: .3, PAB: .6, RIT: .1}),
 KTG: ((1200000, 1000000, 1300000), {DIS: .3, PAB: .5, RIT: .2}),
}
for p, (tot, porsi) in VOL.items():
    for c in C: bulanan(E + 'VOL_JUAL', ix(p=p, c=c), [round(v * porsi[c]) for v in tot])
for p in (BTL, KTG): add(E + 'KLAIM_PCT', ix(p=p, c=PAB), '*', 0.005)
# harga jual: diisi lewat lapis 3 (HARGA_JUAL_RESIN -> L2.E2.HARGA)
for p, v in {EMB: 5400, BTL: 2300, KTG: 600}.items(): add(K3 + 'HARGA_KONVERSI', ix(p=p), '*', v)
for p, v in {EMB: 1, BTL: .8, KTG: 1}.items(): add(K3 + 'PASS_THROUGH', ix(p=p), '*', v)
for c, v in {DIS: .06, PAB: .02, RIT: .1}.items(): add(K3 + 'DISKON_KANAL', ix(c=c), '*', v)
for p in P:
    for c, v in {DIS: .01, PAB: .005, RIT: .02}.items(): add(K3 + 'RETUR_KANAL', ix(p=p, c=c), '*', v)
for p, v in {EMB: .4, BTL: .3, KTG: .5}.items(): add(K3 + 'AFAL_JUAL_PCT', ix(p=p), '*', v)
for p, v in {EMB: 1800, BTL: 600, KTG: 60}.items(): add(K3 + 'NRV_AFAL', ix(p=p), '*', v)

# ---------------------------------------------------------------- kapasitas dan jam (lapis 3)
LINI = {CAM: 1, MLD: 3, EKS: 1, CTK: 1, PTG: 2, KMS: 1}
SHIFT = {s: 2 for s in S}
JAMSH = {s: 7.5 for s in S}
KAPJ = {CAM: 400000, MLD: 400, EKS: 14000, CTK: 12000, PTG: 9000, KMS: 160000}
SETUP_JAM = {MLD: 3, EKS: 2, CTK: 4, PTG: 1}
SETUP_KALI = {MLD: 20, EKS: 6, CTK: 12, PTG: 8}
HENTI_LAIN = {CAM: .05, MLD: .06, EKS: .05, CTK: .06, PTG: .05, KMS: .04}
ORANG = {CAM: 2, MLD: 2, EKS: 2, CTK: 3, PTG: 2, KMS: 5}
for s in S:
    add(K3 + 'GRUP_STASIUN', ix(s=s), '*', GRUP[s]); add(K3 + 'BASIS_UPAH_L3', ix(s=s), '*', BASIS_UPAH[s])
    add(K3 + 'LINI_L3', ix(s=s), '*', LINI[s]); add(K3 + 'SHIFT_L3', ix(s=s), '*', SHIFT[s]); add(K3 + 'JAM_SHIFT_L3', ix(s=s), '*', JAMSH[s])
    add(K3 + 'KAP_JAM_L3', ix(s=s), '*', KAPJ[s]); add(K3 + 'HENTI_LAIN_PCT', ix(s=s), '*', HENTI_LAIN[s]); add(K3 + 'ORANG_LINI', ix(s=s), '*', ORANG[s])
    if s in SETUP_JAM: add(K3 + 'SETUP_JAM', ix(s=s), '*', SETUP_JAM[s]); add(K3 + 'SETUP_KALI', ix(s=s), '*', SETUP_KALI[s])
add(E + 'SHIFT_CADANGAN', ix(s=MLD), '*', 1)                     # engine tanpa pengisi lapis 3
add(E + 'BIAYA_SHIFT_DASAR', ix(s=MLD), '*', 42000000)
add(E + 'HC_HARIAN', '', '*', 14)
add(K3 + 'UTIL_NORMAL', '', '*', 0.85)
for p, s in TIDAK_LEWAT: add(E + 'TIDAK_LEWAT', ix(p=p, s=s), '*', 'YA')   # engine tanpa pengisi lapis 3
# siklus cetak: cavity dan waktu siklus (jam). Kantong tidak lewat molding: siklus dan cavity kosong
for p, v in {EMB: 2, BTL: 4}.items(): add(K3 + 'CAVITY_AKTIF', ix(p=p), '*', v)
for p, v in {EMB: 0.0125, BTL: 0.0055}.items(): add(K3 + 'WAKTU_SIKLUS', ix(p=p), '*', v)
JML = {(EMB, CAM): .0002, (BTL, CAM): .00008, (KTG, CAM): .000006, (KTG, EKS): .00008, (KTG, CTK): .00009, (KTG, PTG): .00011,
       (EMB, KMS): .000012, (BTL, KMS): .000008, (KTG, KMS): .000005}
for (p, s), v in JML.items(): add(K3 + 'JAM_MESIN_LAIN', ix(p=p, s=s), '*', v)
JO = {(EMB, CAM): .0008, (BTL, CAM): .0003, (KTG, CAM): .00002, (EMB, MLD): .006, (BTL, MLD): .003, (KTG, EKS): .0003, (KTG, CTK): .0005,
      (KTG, PTG): .0009, (EMB, KMS): .003, (BTL, KMS): .0015, (KTG, KMS): .0006}
for (p, s), v in JO.items(): add(K3 + 'JAM_ORANG_STD', ix(p=p, s=s), '*', v)
REJ = {(EMB, MLD): .03, (EMB, KMS): .01, (BTL, MLD): .04, (BTL, KMS): .01, (KTG, EKS): .03, (KTG, CTK): .04, (KTG, PTG): .03, (KTG, KMS): .01}
for (p, s), v in REJ.items(): add(K3 + 'REJECT_STASIUN', ix(p=p, s=s), '*', v)
add(K3 + 'TARIF_BORONG_L3', ix(s=KMS), '*', 14)
add(K3 + 'TARIF_BORONG_L3', ix(s=PTG), '*', 20)                # potong dan kantong borongan per pcs keluar (hanya kantong lewat)
add('L1.9.TARIF_JAM_HARIAN', '', '*', 22000)

# ---------------------------------------------------------------- resep (lapis 3)
GRAM = {EMB: 350, BTL: 120, KTG: 11.5}
PORSI = {(EMB, 'resin'): .97, (EMB, 'masterbatch'): .03, (BTL, 'resin'): .98, (BTL, 'masterbatch'): .02, (KTG, 'resin'): .99, (KTG, 'masterbatch'): .01}
for p, v in GRAM.items(): add(K3 + 'GRAM_PCS', ix(p=p), '*', v)
for (p, m), v in PORSI.items(): add(K3 + 'PORSI_CAMPURAN', ix(p=p, m=m), '*', v)
for p, v in {EMB: .08, BTL: .05, KTG: .03}.items(): add(K3 + 'REGRIND_PCT', ix(p=p), '*', v)
add(K3 + 'TINTA_PCS', ix(p=KTG), '*', 0.0004)
add(K3 + 'PEREKAT_PCS', ix(p=KTG), '*', 0.00015)
add(K3 + 'FILM_LAMINASI_PCS', ix(p=KTG), '*', 0.12)
for m, v in {'resin': .01, 'masterbatch': .02, 'tinta cetak': .03, 'film laminasi': .02, 'perekat': .03}.items(): add(K3 + 'SELISIH_PAKAI_STD', ix(m=m), '*', v)
for m in M:
    add(K3 + 'KELOMPOK_BAHAN', ix(m=m), '*', KEL[m])
    add(E + 'BASIS_PAKAI', ix(m=m), '*', BASIS_PAKAI[m])        # engine tanpa pengisi lapis 3
add(E + 'STASIUN_PROSES', ix(s=CTK), '*', 'YA')                 # titik pakai tinta, perekat, film laminasi
# ketebalan film (pembanding BOM kantong): mikron x gram/cm3 x m2 = gram
add(K3 + 'TEBAL_FILM', ix(p=KTG), '*', 50)
add(K3 + 'DENSITAS_RESIN', ix(m='resin'), '*', 0.92)
add(K3 + 'LUAS_FILM_PCS', ix(p=KTG), '*', 0.25)

# ---------------------------------------------------------------- harga bahan (lapis 3 -> HARGA_LANDED -> L2.E2.HARGA_LOKAL), stok
PO = {'resin': (18500, 19300, 19000), 'masterbatch': (45000,) * 3, 'tinta cetak': (85000,) * 3, 'film laminasi': (900,) * 3, 'perekat': (42000,) * 3}
ANGKUT = {'resin': 250, 'masterbatch': 400, 'tinta cetak': 600, 'film laminasi': 10, 'perekat': 500}
POT = {'resin': .005, 'masterbatch': .01, 'tinta cetak': 0, 'film laminasi': .01, 'perekat': 0}
SUSUT = {'resin': .003, 'masterbatch': 0, 'tinta cetak': .005, 'film laminasi': .02, 'perekat': .005}
HSTOK = {'resin': 15, 'masterbatch': 30, 'tinta cetak': 25, 'film laminasi': 30, 'perekat': 30}
for m in M:
    bulanan(K3 + 'HARGA_PO', ix(m=m), list(PO[m])); add(K3 + 'ONGKOS_ANGKUT', ix(m=m), '*', ANGKUT[m])
    if POT[m]: add(K3 + 'POTONGAN_LOT', ix(m=m), '*', POT[m])
    if SUSUT[m]: add(K3 + 'SUSUT_TERIMA', ix(m=m), '*', SUSUT[m])
    add(K3 + 'HARI_STOK', ix(m=m), '*', HSTOK[m])

# ---------------------------------------------------------------- energi (lapis 3)
EN = {(EMB, MLD, 'listrik'): .35, (BTL, MLD, 'listrik'): .12, (EMB, CAM, 'listrik'): .01, (BTL, CAM, 'listrik'): .004, (KTG, CAM, 'listrik'): .0004,
      (KTG, EKS, 'listrik'): .012, (KTG, CTK, 'listrik'): .003, (KTG, CTK, 'gas'): .0008, (KTG, PTG, 'listrik'): .002,
      (EMB, KMS, 'listrik'): .004, (BTL, KMS, 'listrik'): .002, (KTG, KMS, 'listrik'): .0002}
for (p, s, j), v in EN.items(): add(K3 + 'ENERGI_STD', ix(p=p, s=s, j=j), '*', v)
add(K3 + 'HARGA_ENERGI_L3', ix(j='listrik'), '*', 1450)
add(K3 + 'HARGA_ENERGI_L3', ix(j='gas'), '*', 6500)

# ---------------------------------------------------------------- stok jadi dan proses (lapis 3)
for p, v in {EMB: 15, BTL: 10, KTG: 12}.items(): add(K3 + 'HARI_FG', ix(p=p), '*', v)
for p, v in {EMB: 1, BTL: 1, KTG: 2}.items(): add(K3 + 'HARI_BDP', ix(p=p), '*', v)
for p, v in {EMB: 400, BTL: 250, KTG: 350}.items(): add(E + 'LUAS_PRODUK', ix(p=p), '*', v)   # engine tanpa pengisi lapis 3; basis pool bangunan

# ---------------------------------------------------------------- cetakan (lapis 3, memo penyusutan per shot)
for p, v in {EMB: 500000, BTL: 800000, KTG: 3000000}.items(): add(K3 + 'UMUR_SHOT', ix(p=p), '*', v)
for p, v in {EMB: .5, BTL: .35, KTG: .15}.items(): add(K3 + 'PORSI_CETAKAN', ix(p=p), '*', v)
add(K3 + 'KELAS_CETAKAN', ix(a='cetakan dan silinder cetak'), '*', 'CETAKAN')

# ---------------------------------------------------------------- overhead pabrik (engine; porsi variabel lewat lapis 3)
add(E + 'PORSI_BERSAMA', '', '*', 1)
for k, v in {'LISTRIK': 35e6, 'AIR': 12e6, 'PEML_MESIN': 30e6, 'PEML_BANG': 8e6, 'RT_PABRIK': 6e6, 'MUTU': 10e6, 'ASURANSI_PABRIK': 5e6}.items():
    add(E + f'POOL_{k}_DASAR', '', '*', int(v))
for k, v in {'LISTRIK': 25000, 'AIR': 3000, 'PEML_MESIN': 15000}.items(): add(E + f'POOL_{k}_TARIF', '', '*', v)
for g, v in {'listrik pabrik': .5, 'air dan utilitas': .4, 'pemeliharaan mesin': .3}.items(): add(K3 + 'POOL_VAR_L3', ix(g=g), '*', v)

# ---------------------------------------------------------------- lapis umum: SDM
SDM = {  # hc, gaji, tunjangan, lembur
 'LANGSUNG': (30, 4300000, 400000, .1), 'TIDAK_LANGSUNG': (10, 4000000, 300000, .05), 'STAF_PABRIK': (6, 7500000, 1000000, None),
 'JUAL': (8, 5500000, 1200000, None), 'UMUM': (7, 8500000, 2000000, None)}
for k, (hc, gp, tj, lb) in SDM.items():
    add('L1.9.HC_DASAR', ix(k=k), '*', hc); add('L1.9.GAJI_POKOK', ix(k=k), '*', gp); add('L1.9.TUNJANGAN', ix(k=k), '*', tj)
    if lb: add('L1.9.LEMBUR_PCT', ix(k=k), '*', lb)
    add('L1.9.FAKTOR_THR', ix(k=k), '*', 1); add('L1.9.FAKTOR_BONUS', ix(k=k), '*', 1)
for i, v in [('BULAN_THR', 3), ('BULAN_BONUS', 12), ('TARIF_KES', .04), ('BATAS_KES', 12000000), ('TARIF_JHT', .037), ('TARIF_JKK', .0024), ('TARIF_JKM', .003),
             ('TARIF_JP', .02), ('BATAS_JP', 10000000), ('HARI_BAYAR_GAJI', 5), ('HARI_BAYAR_BPJS', 10)]:
    add('L1.9.' + i, '', '*', v)
add('L1.12.HARI_AKRUAL', '', '*', 5)
add('L1.9.IMBALAN_KERJA', '', '*', 6000000)
add('L1.9.BAYAR_PESANGON', '', '2027-02', 9000000)

# ---------------------------------------------------------------- lapis umum: beban jual dan umum
add('L1.10.SEWA_KANTOR_DASAR', ix(d=DEPT), '*', 9000000)
add('L1.10.PROFESIONAL_DASAR', ix(d=DEPT), '*', 15000000)
add('L1.10.ATK_DASAR', ix(d=DEPT), '*', 2000000)
for c, v in {DIS: 30, PAB: 45, RIT: 40}.items(): add('L1.8.KIRIM_UNIT', ix(c=c), '*', v)
add('L1.8.KOMISI_PCT', ix(c=DIS), '*', .01)
add('L1.8.PROMOSI_DASAR', '', '*', 20000000)
add('L1.8.LISTING', ix(c=RIT), '*', 8000000)

# ---------------------------------------------------------------- lapis umum: modal kerja dan pajak
for c, (dso, ck) in {DIS: (30, .01), PAB: (45, .01), RIT: (60, .02)}.items():
    add('L1.14.DSO', ix(c=c), '*', dso); add('L1.14.CKPN_PCT', ix(c=c), '*', ck); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', 1)
add('L1.14.DPO_BAHAN', '', '*', 30); add('L1.14.DPO_LAIN', '', '*', 20)
add('L1.13.TARIF_PPN', '', '*', .11); add('L1.13.PORSI_PPN_MASUKAN', '', '*', .9); add('L1.13.TARIF_PPH', '', '*', .22)
for t in T:
    add('L1.13.KOREKSI', '', t, 3000000); add('L1.13.PPH25', '', t, 12000000); add('L1.15.PDPT_BUNGA', '', t, 400000)
add('L1.15.LAIN_LAIN', '', '2027-02', 1500000)
add('L1.13.DIVIDEN', '', '2027-03', 300000000)

# ---------------------------------------------------------------- lapis umum: aset tetap, sewa, pendanaan
for a, (tuj, umur, tgl, harga, akum, sisa) in AS.items():
    add('L1.11.TUJUAN', ix(a=a), '*', tuj); add('L1.11.UMUR', ix(a=a), '*', umur)
    if sisa: add('L1.11.NILAI_SISA', ix(a=a), '*', sisa)
    if tgl: add('L1.11.TGL', ix(a=a), '*', tgl); add('L1.11.HARGA_AWAL', ix(a=a), '*', harga); add('L1.11.AKUM_AWAL', ix(a=a), '*', akum)
add('L1.11.CAPEX', ix(a='mesin ekstrusi baru'), '2027-01', 400000000)
add('L1.11.CAPEX', ix(a='mesin ekstrusi baru'), '2027-02', 200000000)
add('L1.11.BULAN_SIAP', ix(a='mesin ekstrusi baru'), '*', '2027-02')
add('L1.11.BULAN_LEPAS', ix(a='kendaraan distribusi'), '*', '2027-03')
add('L1.11.HASIL_JUAL', ix(a='kendaraan distribusi'), '2027-03', 230000000)
add('L1.12.TUJUAN_SEWA', ix(l=SEWA), '*', 'PABRIK'); add('L1.12.MULAI_SEWA', ix(l=SEWA), '*', '2027-02')
add('L1.12.MASA_SEWA', ix(l=SEWA), '*', 24); add('L1.12.DISKONTO', ix(l=SEWA), '*', .12)
for t in ('2027-02', '2027-03'): add('L1.12.BAYAR_SEWA', ix(l=SEWA), t, 15000000)
add('L1.12.PREPAID_BAYAR', '', '2027-01', 24000000); add('L1.12.MASA_MANFAAT', '', '*', 12)
add('L1.12.JENIS', ix(f='kredit investasi'), '*', 'BERJANGKA'); add('L1.12.JENIS', ix(f='rekening koran'), '*', 'REVOLVER')
add('L1.12.BUNGA_PCT', ix(f='kredit investasi'), '*', .11); add('L1.12.BUNGA_PCT', ix(f='rekening koran'), '*', .14)
add('L1.12.CAIR', ix(f='kredit investasi'), '2027-01', 300000000)
for t in T: add('L1.12.ANGSURAN', ix(f='kredit investasi'), t, 25000000)
add('L1.12.PLAFON', ix(f='rekening koran'), '*', 1000000000)
add('L1.12.KAS_MIN', '', '*', 400000000)
W('isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ---------------------------------------------------------------- saldo awal 31 Des 2026 dan neraca saldo pembuka
SA = []
def sa(i, idx, v): SA.append([i, idx, num(v)])
KAS = 1200000000
sa('L1.15.KAS', '', KAS)
PIUT = {DIS: 1050000000, PAB: 2000000000, RIT: 1250000000}
CK = {DIS: .01, PAB: .01, RIT: .02}
for c in C: sa('L1.14.PIUTANG', ix(c=c), PIUT[c]); sa('L1.14.CKPN_SALDO', ix(c=c), PIUT[c] * CK[c])
STOK_M = {'resin': (36000, 18700), 'masterbatch': (1000, 45400), 'tinta cetak': (420, 85500), 'film laminasi': (155000, 925), 'perekat': (165, 42700)}
for m, (q, h) in STOK_M.items(): sa(E + 'STOK_UNIT', ix(m=m), q); sa(E + 'SALDO_BAHAN', ix(m=m), q * h)
JADI = {EMB: (40000, 9050, 24000000), BTL: (62000, 3150, 19000000), KTG: (440000, 660, 48000000)}  # unit, biaya per unit, saldo WIP
for p, (q, h, w) in JADI.items(): sa(E + 'SALDO_WIP', ix(p=p), w); sa(E + 'STOK_JADI_UNIT', ix(p=p), q); sa(E + 'SALDO_JADI', ix(p=p), q * h)
for a, (tuj, umur, tgl, harga, akum, sisa) in AS.items():
    sa('L1.11.HARGA', ix(a=a), harga); sa('L1.11.AKUM', ix(a=a), akum); sa('L1.11.ADP', ix(a=a), 0)
sa('L1.12.PINJAMAN', ix(f='kredit investasi'), 1500000000); sa('L1.12.PINJAMAN', ix(f='rekening koran'), 0)
sa('L1.12.ROU', ix(l=SEWA), 0); sa('L1.12.LIAB_SEWA', ix(l=SEWA), 0)
sa('L1.12.PREPAID_SALDO', '', 12000000); sa('L1.12.AKRUAL', '', 16000000); sa('L1.12.PROVISI', '', 0)
UB, UL = 1600000000, 270000000
sa('L1.14.UTANG_BAHAN', '', UB); sa('L1.14.UTANG_LAIN', '', UL)
UT = {}
for k, (hc, gp, tj, lb) in SDM.items():
    bln = hc * (gp + tj)
    g_, b_, t_ = round(bln * 5 / 31, -5), round(bln * .1, -5), round(bln * 9 / 12, -5)
    sa('L1.9.UTANG_GAJI', ix(k=k), g_); sa('L1.9.UTANG_BPJS', ix(k=k), b_); sa('L1.9.UTANG_THR', ix(k=k), t_); sa('L1.9.UTANG_BONUS', ix(k=k), 0)
    UT[k] = (g_, b_, t_)
LIMB, PPN = 260000000, 90000000
sa('L1.9.LIAB_IMBALAN', '', LIMB); sa('L1.13.SALDO_PPN', '', PPN); sa('L1.13.UTANG_PPH', '', 0); sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', 0)
MODAL = 3000000000
sa('L1.13.MODAL', '', MODAL); sa('L1.13.AKUM_OCI', '', 0)
d = dict(KAS=KAS, PIUTANG=sum(PIUT.values()), CKPN=-sum(PIUT[c] * CK[c] for c in C), PREPAID=12000000,
         PERS_BAHAN=sum(q * h for q, h in STOK_M.values()), PERS_WIP=sum(w for _, _, w in JADI.values()), PERS_JADI=sum(q * h for q, h, _ in JADI.values()),
         ASET_TETAP=sum(v[3] for v in AS.values()), AKUM=-sum(v[4] for v in AS.values()), UTANG_USAHA=-UB, UTANG_LAIN=-UL, AKRUAL=-16000000,
         UTANG_THR=-sum(v[2] for v in UT.values()), UTANG_GAJI=-sum(v[0] for v in UT.values()), UTANG_BPJS=-sum(v[1] for v in UT.values()),
         LIAB_IMBALAN=-LIMB, UTANG_PPN=-PPN, UTANG_BANK=-1500000000, MODAL=-MODAL)
d['SALDO_LABA'] = -sum(d.values())                          # saldo laba sebagai penyeimbang neraca pembuka
sa('L1.13.SALDO_LABA', '', -d['SALDO_LABA'])
W('saldo_awal.csv', ['id', 'indeks', 'nilai'], SA)
W('tb_awal.csv', ['akun', 'nilai'], [[k, num(v)] for k, v in d.items()])
assert sum(d.values()) == 0
print('isian', len(IS), 'saldo awal', len(SA), 'saldo laba awal', -d['SALDO_LABA'])
