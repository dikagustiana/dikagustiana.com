"""Masukan REKAAN PRD-26 (percetakan rekaan: kemasan karton lipat, label dan stiker, cetak komersial dan buku), tiga bulan BP Jan-Mar 2027.

Pakai: python3 tulis_masukan.py [folder keluaran]   (baku: /home/claude/backtest/PRD-26/masukan)
Lapis umum berangkat dari masukan PRD-03 (lewat struktur PRD-17, besaran disesuaikan). Isian engine dan lapis khusus ditulis baru.
Isian ditaruh di lapis paling khusus: sel engine yang punya pengisi lapis 3 (masuk_ke) tidak diisi langsung.
Semua angka REKAAN. Tanpa nama perusahaan, orang, merek, atau kota.
"""
import csv, os, sys
from fractions import Fraction as F

OUT = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/backtest/PRD-26/masukan'
os.makedirs(OUT, exist_ok=True)
T = ['2027-01', '2027-02', '2027-03']
HARI = {'2027-01': 31, '2027-02': 28, '2027-03': 31}
K3, E = 'L3.PRD26.', 'L2.E2.'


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
P = ['kemasan karton lipat', 'label dan stiker', 'cetak komersial dan buku']
KMS, LBL, BKU = P
C = ['pelanggan merek dan korporasi', 'penerbit dan agen', 'instansi dan lembaga', 'daring']
MRK, PNB, INS, DRG = C
S = ['pra-cetak dan plate', 'potong plano', 'cetak', 'finishing', 'uji dan kemas']   # urutan proses hulu ke hilir
PRA, PTG, CTK, FIN, UJI = S
GRUP = {PRA: 'LAIN', PTG: 'LAIN', CTK: 'CETAK', FIN: 'LAIN', UJI: 'QC'}
BASIS_UPAH = {PRA: 'BULANAN', PTG: 'JAM', CTK: 'BULANAN', FIN: 'BORONG', UJI: 'JAM'}
M = ['kertas dan karton', 'plate', 'tinta', 'film dan varnish', 'lem dan bahan finishing', 'jasa subkon', 'karton kemas']
KRT, PLT, TNT, FLM, LEM, SUB, KTN = M
BASIS_PAKAI = {KRT: 'MASUK', PLT: 'BAGUS', TNT: 'PROSES', FLM: 'PROSES', LEM: 'BAGUS', SUB: 'BAGUS', KTN: 'BAGUS'}
J = ['listrik', 'gas']
G = ['SDM tidak langsung', 'staf pabrik', 'penyusutan pabrik', 'listrik pabrik', 'air dan utilitas', 'pemeliharaan mesin', 'pemeliharaan bangunan',
     'rumah tangga pabrik', 'mutu dan sanitasi', 'asuransi pabrik']
KLP = ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK', 'JUAL', 'UMUM']
DEPT = 'keuangan dan umum'
# aset: tujuan, umur bulan, tgl perolehan, harga awal, akum awal, nilai sisa
AS = {
 'mesin cetak offset dan CTP': ('PABRIK', 120, '2021-01', 3000000000, 1800000000, 0),
 'mesin potong dan finishing': ('PABRIK', 96, '2023-01', 1200000000, 600000000, 0),
 'mesin pons otomatis baru': ('PABRIK', 96, None, 0, 0, 30000000),
 'kendaraan distribusi': ('JUAL', 96, '2023-01', 360000000, 144000000, 72000000),
 'peralatan kantor': ('UMUM', 36, '2025-07', 48000000, 24000000, 0),
}
BARU = 'mesin pons otomatis baru'
SEWA = 'gudang kertas'

ang = [['p', 'E2', p, ''] for p in P] + [['c', 'E2', c, ''] for c in C]
ang += [['s', 'E2', s, f'{K3}GRUP_STASIUN={GRUP[s]};{K3}BASIS_UPAH_L3={BASIS_UPAH[s]}'] for s in S]
ang += [['m', 'E2', m, ''] for m in M]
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
# Januari sepi (awal tahun, pesanan pelanggan belum masuk): kapasitas cetak menganggur. Maret ramai: shift cadangan cetak terbuka.
VOL = {  # p -> total pcs per bulan; porsi kanal
 KMS: ((900000, 760000, 1120000), {MRK: .9, DRG: .1}),
 LBL: ((2200000, 1900000, 2700000), {MRK: .7, DRG: .3}),
 BKU: ((45000, 38000, 56000), {PNB: .6, INS: .3, DRG: .1}),
}
for p, (tot, porsi) in VOL.items():
    for c, v in porsi.items(): bulanan(E + 'VOL_JUAL', ix(p=p, c=c), [round(x * v) for x in tot])
add(E + 'KLAIM_PCT', ix(p=KMS, c=MRK), '*', 0.005)
add(E + 'KLAIM_PCT', ix(p=LBL, c=MRK), '*', 0.003)
# harga jual: lewat lapis 3 (HARGA_PCS + revisi ditagih -> HARGA_JOB -> L2.E2.HARGA)
for p, v in {KMS: 1300, LBL: 185, BKU: 14000}.items(): add(K3 + 'HARGA_PCS', ix(p=p), '*', v)
for p, v in {KMS: 3, LBL: 2, BKU: 4}.items(): add(K3 + 'REVISI_KALI', ix(p=p), '*', v)
for p, v in {KMS: 1, LBL: .5, BKU: 2}.items(): add(K3 + 'REVISI_DITAGIH', ix(p=p), '*', v)
for p, v in {KMS: 300000, LBL: 200000, BKU: 400000}.items(): add(K3 + 'TARIF_REVISI', ix(p=p), '*', v)
for c, v in {MRK: .03, PNB: .15, INS: .02, DRG: .05}.items(): add(K3 + 'DISKON_KANAL', ix(c=c), '*', v)
RET = {(KMS, MRK): .005, (KMS, DRG): .01, (LBL, MRK): .004, (LBL, DRG): .01, (BKU, PNB): .03, (BKU, INS): .005, (BKU, DRG): .02}
for (p, c), v in RET.items(): add(K3 + 'RETUR_KANAL', ix(p=p, c=c), '*', v)
for p, v in {KMS: .9, LBL: .8, BKU: .9}.items(): add(K3 + 'AFAL_JUAL_PCT', ix(p=p), '*', v)
for p, v in {KMS: 40, LBL: 2, BKU: 400}.items(): add(K3 + 'NRV_AFAL', ix(p=p), '*', v)

# ---------------------------------------------------------------- job, plate, kertas (lapis 3)
for p, v in {KMS: 6, LBL: 40, BKU: .5}.items(): add(K3 + 'UP', ix(p=p), '*', v)                 # buku: 2 lembar plano per pcs
for p, v in {KMS: 10000, LBL: 40000, BKU: 2500}.items(): add(K3 + 'PCS_PER_JOB', ix(p=p), '*', v)
for p, v in {KMS: 5, LBL: 4, BKU: 8}.items(): add(K3 + 'PLATE_PER_JOB', ix(p=p), '*', v)
for p, v in {KMS: .3, LBL: .2, BKU: .5}.items(): add(K3 + 'PLATE_ULANG', ix(p=p), '*', v)
for p, v in {KMS: .0015, LBL: .0012, BKU: .0015}.items(): add(K3 + 'TINTA_LEMBAR', ix(p=p), '*', v)
for p, v in {KMS: .05, LBL: .005, BKU: .08}.items(): add(K3 + 'FILM_PCS', ix(p=p), '*', v)
for p, v in {KMS: .0004, BKU: .012}.items(): add(K3 + 'LEM_PCS', ix(p=p), '*', v)        # label: perekat sudah di bahan stiker
add(K3 + 'SUBKON_PCS', ix(p=BKU), '*', .25)                                                 # jilid hard cover di luar
for p, v in {KMS: 1 / 400, LBL: 1 / 4000, BKU: 1 / 40}.items(): add(K3 + 'KARTON_PCS', ix(p=p), '*', v)
for m, v in {KRT: .01, PLT: .02, TNT: .03, FLM: .02, LEM: .03, KTN: .01}.items(): add(K3 + 'SELISIH_PAKAI_STD', ix(m=m), '*', v)
for p, v in {KMS: .02, BKU: .03}.items(): add(K3 + 'REWORK_L3', ix(p=p), '*', v)
for m in M: add(E + 'BASIS_PAKAI', ix(m=m), '*', BASIS_PAKAI[m])          # engine tanpa pengisi lapis 3
add(E + 'STASIUN_PROSES', ix(s=CTK), '*', 'YA')                           # titik pakai tinta, film dan varnish

# ---------------------------------------------------------------- waste (lapis 3)
for p, v in {KMS: .04, LBL: .05, BKU: .03}.items(): add(K3 + 'WASTE_MAKE_READY', ix(p=p), '*', v)
for p, v in {KMS: .02, LBL: .02, BKU: .015}.items(): add(K3 + 'WASTE_JALAN', ix(p=p), '*', v)
for p, v in {KMS: .01, LBL: .005, BKU: .01}.items(): add(K3 + 'CETAK_ULANG_PCT', ix(p=p), '*', v)
REJ = {(KMS, PTG): .005, (LBL, PTG): .005, (BKU, PTG): .005, (KMS, FIN): .02, (LBL, FIN): .02, (BKU, FIN): .015}
for (p, s), v in REJ.items(): add(K3 + 'REJECT_LAIN', ix(p=p, s=s), '*', v)

# ---------------------------------------------------------------- kapasitas dan jam (lapis 3)
LINI = {PRA: 1, PTG: 1, CTK: 1, FIN: 2, UJI: 1}
SHIFT = {s: 2 for s in S}
JAMSH = {s: 7.5 for s in S}
KAPJ = {PRA: 25000, PTG: 20000, CTK: 20000, FIN: 12000, UJI: 15000}       # pcs per jam per lini (memo kapasitas)
SETUP_JAM = {PTG: .5, CTK: 2, FIN: 1.5}
SETUP_KALI = {PTG: 20, CTK: 6, FIN: 30}
HENTI_LAIN = {PRA: .04, PTG: .05, CTK: .05, FIN: .05, UJI: .03}
ORANG = {PRA: 2, PTG: 2, CTK: 3, FIN: 4, UJI: 5}
for s in S:
    add(K3 + 'GRUP_STASIUN', ix(s=s), '*', GRUP[s]); add(K3 + 'BASIS_UPAH_L3', ix(s=s), '*', BASIS_UPAH[s])
    add(K3 + 'LINI_L3', ix(s=s), '*', LINI[s]); add(K3 + 'SHIFT_L3', ix(s=s), '*', SHIFT[s]); add(K3 + 'JAM_SHIFT_L3', ix(s=s), '*', JAMSH[s])
    add(K3 + 'KAP_JAM_L3', ix(s=s), '*', KAPJ[s]); add(K3 + 'HENTI_LAIN_PCT', ix(s=s), '*', HENTI_LAIN[s]); add(K3 + 'ORANG_LINI', ix(s=s), '*', ORANG[s])
    if s in SETUP_JAM: add(K3 + 'SETUP_JAM', ix(s=s), '*', SETUP_JAM[s]); add(K3 + 'SETUP_KALI', ix(s=s), '*', SETUP_KALI[s])
add(E + 'SHIFT_CADANGAN', ix(s=CTK), '*', 1)                     # engine tanpa pengisi lapis 3
add(E + 'BIAYA_SHIFT_DASAR', ix(s=CTK), '*', 35000000)
add(E + 'HC_HARIAN', '', '*', 16)
add(K3 + 'UTIL_NORMAL', '', '*', 0.85)
# mesin cetak: lembar per jam dan make-ready per job; stasiun lain dari log mesin
for p, v in {KMS: 6000, LBL: 7000, BKU: 8000}.items(): add(K3 + 'LEMBAR_PER_JAM', ix(p=p), '*', v)
for p, v in {KMS: 1.5, LBL: 1, BKU: 2.5}.items(): add(K3 + 'JAM_MR_JOB', ix(p=p), '*', v)
JML = {(KMS, PRA): .000106, (LBL, PRA): .000021, (BKU, PRA): .00068,
       (KMS, PTG): .00011, (LBL, PTG): .0000167, (BKU, PTG): .00133,
       (KMS, FIN): .0002, (LBL, FIN): .000033, (BKU, FIN): .00167}
for (p, s), v in JML.items(): add(K3 + 'JAM_MESIN_LAIN', ix(p=p, s=s), '*', v)
JO = {(KMS, PRA): .0002, (LBL, PRA): .00004, (BKU, PRA): .0013, (KMS, PTG): .00022, (LBL, PTG): .000034, (BKU, PTG): .0027,
      (KMS, CTK): .0005, (LBL, CTK): .00009, (BKU, CTK): .0035, (KMS, FIN): .0008, (LBL, FIN): .00013, (BKU, FIN): .0067,
      (KMS, UJI): .00033, (LBL, UJI): .00005, (BKU, UJI): .0033}
for (p, s), v in JO.items(): add(K3 + 'JAM_ORANG_STD', ix(p=p, s=s), '*', v)
add(K3 + 'TARIF_BORONG_L3', ix(s=FIN), '*', 4)
add('L1.9.TARIF_JAM_HARIAN', '', '*', 22000)

# ---------------------------------------------------------------- harga bahan (lapis 3 -> L2.E2.HARGA_LOKAL), stok
HB = {KRT: (2800, 2950, 2900), PLT: (140000,) * 3, TNT: (115000,) * 3, FLM: (1400,) * 3, LEM: (45000,) * 3, SUB: (4500,) * 3, KTN: (7500,) * 3}
HSTOK = {KRT: 20, PLT: 30, TNT: 30, FLM: 30, LEM: 30, KTN: 20}              # jasa subkon tanpa stok
for m in M:
    bulanan(K3 + 'HARGA_BAHAN_L3', ix(m=m), list(HB[m]))
    if m in HSTOK: add(K3 + 'HARI_STOK', ix(m=m), '*', HSTOK[m])

# ---------------------------------------------------------------- energi (lapis 3)
EN = {(KMS, PRA, 'listrik'): .002, (LBL, PRA, 'listrik'): .0004, (BKU, PRA, 'listrik'): .014,
      (KMS, PTG, 'listrik'): .0017, (LBL, PTG, 'listrik'): .00025, (BKU, PTG, 'listrik'): .02,
      (KMS, CTK, 'listrik'): .0107, (LBL, CTK, 'listrik'): .0017, (BKU, CTK, 'listrik'): .075,
      (KMS, CTK, 'gas'): .001, (LBL, CTK, 'gas'): .0002, (BKU, CTK, 'gas'): .005,
      (KMS, FIN, 'listrik'): .004, (LBL, FIN, 'listrik'): .0007, (BKU, FIN, 'listrik'): .03,
      (KMS, UJI, 'listrik'): .0003, (LBL, UJI, 'listrik'): .00005, (BKU, UJI, 'listrik'): .003}
for (p, s, j), v in EN.items(): add(K3 + 'ENERGI_STD', ix(p=p, s=s, j=j), '*', v)
add(K3 + 'HARGA_ENERGI_L3', ix(j='listrik'), '*', 1450)
add(K3 + 'HARGA_ENERGI_L3', ix(j='gas'), '*', 6500)

# ---------------------------------------------------------------- stok jadi dan proses (lapis 3)
for p, v in {KMS: 7, LBL: 10, BKU: 15}.items(): add(K3 + 'HARI_FG', ix(p=p), '*', v)
for p, v in {KMS: 2, LBL: 2, BKU: 4}.items(): add(K3 + 'HARI_BDP', ix(p=p), '*', v)
for p, v in {KMS: 450, LBL: 200, BKU: 350}.items(): add(E + 'LUAS_PRODUK', ix(p=p), '*', v)   # engine tanpa pengisi lapis 3; basis pool bangunan

# ---------------------------------------------------------------- overhead pabrik (engine; porsi variabel lewat lapis 3)
add(E + 'PORSI_BERSAMA', '', '*', 1)
for k, v in {'LISTRIK': 30e6, 'AIR': 8e6, 'PEML_MESIN': 25e6, 'PEML_BANG': 6e6, 'RT_PABRIK': 5e6, 'MUTU': 7e6, 'ASURANSI_PABRIK': 5e6}.items():
    add(E + f'POOL_{k}_DASAR', '', '*', int(v))
for k, v in {'LISTRIK': 20000, 'AIR': 2500, 'PEML_MESIN': 18000}.items(): add(E + f'POOL_{k}_TARIF', '', '*', v)
for g, v in {'listrik pabrik': .5, 'air dan utilitas': .3, 'pemeliharaan mesin': .4}.items(): add(K3 + 'POOL_VAR_L3', ix(g=g), '*', v)

# ---------------------------------------------------------------- lapis umum: SDM
SDM = {  # hc, gaji, tunjangan, lembur
 'LANGSUNG': (24, 4300000, 400000, .1), 'TIDAK_LANGSUNG': (8, 4000000, 300000, .05), 'STAF_PABRIK': (5, 7500000, 1000000, None),
 'JUAL': (6, 5500000, 1200000, None), 'UMUM': (6, 8500000, 2000000, None)}
for k, (hc, gp, tj, lb) in SDM.items():
    add('L1.9.HC_DASAR', ix(k=k), '*', hc); add('L1.9.GAJI_POKOK', ix(k=k), '*', gp); add('L1.9.TUNJANGAN', ix(k=k), '*', tj)
    if lb: add('L1.9.LEMBUR_PCT', ix(k=k), '*', lb)
    add('L1.9.FAKTOR_THR', ix(k=k), '*', 1); add('L1.9.FAKTOR_BONUS', ix(k=k), '*', 1)
for i, v in [('BULAN_THR', 3), ('BULAN_BONUS', 12), ('TARIF_KES', .04), ('BATAS_KES', 12000000), ('TARIF_JHT', .037), ('TARIF_JKK', .0024), ('TARIF_JKM', .003),
             ('TARIF_JP', .02), ('BATAS_JP', 10000000), ('HARI_BAYAR_GAJI', 5), ('HARI_BAYAR_BPJS', 10)]:
    add('L1.9.' + i, '', '*', v)
add('L1.12.HARI_AKRUAL', '', '*', 5)
add('L1.9.IMBALAN_KERJA', '', '*', 5000000)
add('L1.9.BAYAR_PESANGON', '', '2027-02', 8000000)

# ---------------------------------------------------------------- lapis umum: beban jual dan umum
add('L1.10.SEWA_KANTOR_DASAR', ix(d=DEPT), '*', 8000000)
add('L1.10.PROFESIONAL_DASAR', ix(d=DEPT), '*', 12000000)
add('L1.10.ATK_DASAR', ix(d=DEPT), '*', 2000000)
for c, v in {MRK: 5, PNB: 150, INS: 150, DRG: 10}.items(): add('L1.8.KIRIM_UNIT', ix(c=c), '*', v)
add('L1.8.KOMISI_PCT', ix(c=PNB), '*', .02)
add('L1.8.PROMOSI_DASAR', '', '*', 12000000)
add('L1.8.LISTING', ix(c=DRG), '*', 5000000)

# ---------------------------------------------------------------- lapis umum: modal kerja dan pajak
for c, (dso, ck) in {MRK: (45, .01), PNB: (60, .02), INS: (60, .01), DRG: (7, .005)}.items():
    add('L1.14.DSO', ix(c=c), '*', dso); add('L1.14.CKPN_PCT', ix(c=c), '*', ck); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', 1)
add('L1.14.DPO_BAHAN', '', '*', 30); add('L1.14.DPO_LAIN', '', '*', 20)
add('L1.13.TARIF_PPN', '', '*', .11); add('L1.13.PORSI_PPN_MASUKAN', '', '*', .9); add('L1.13.TARIF_PPH', '', '*', .22)
for t in T:
    add('L1.13.KOREKSI', '', t, 2500000); add('L1.13.PPH25', '', t, 10000000); add('L1.15.PDPT_BUNGA', '', t, 300000)
add('L1.15.LAIN_LAIN', '', '2027-02', 1200000)
add('L1.13.DIVIDEN', '', '2027-03', 150000000)

# ---------------------------------------------------------------- lapis umum: aset tetap, sewa, pendanaan
for a, (tuj, umur, tgl, harga, akum, sisa) in AS.items():
    add('L1.11.TUJUAN', ix(a=a), '*', tuj); add('L1.11.UMUR', ix(a=a), '*', umur)
    if sisa: add('L1.11.NILAI_SISA', ix(a=a), '*', sisa)
    if tgl: add('L1.11.TGL', ix(a=a), '*', tgl); add('L1.11.HARGA_AWAL', ix(a=a), '*', harga); add('L1.11.AKUM_AWAL', ix(a=a), '*', akum)
add('L1.11.CAPEX', ix(a=BARU), '2027-01', 350000000)
add('L1.11.CAPEX', ix(a=BARU), '2027-02', 150000000)
add('L1.11.BULAN_SIAP', ix(a=BARU), '*', '2027-02')
add('L1.11.BULAN_LEPAS', ix(a='kendaraan distribusi'), '*', '2027-03')
add('L1.11.HASIL_JUAL', ix(a='kendaraan distribusi'), '2027-03', 220000000)
add('L1.12.TUJUAN_SEWA', ix(l=SEWA), '*', 'PABRIK'); add('L1.12.MULAI_SEWA', ix(l=SEWA), '*', '2027-02')
add('L1.12.MASA_SEWA', ix(l=SEWA), '*', 24); add('L1.12.DISKONTO', ix(l=SEWA), '*', .12)
for t in ('2027-02', '2027-03'): add('L1.12.BAYAR_SEWA', ix(l=SEWA), t, 12000000)
add('L1.12.PREPAID_BAYAR', '', '2027-01', 24000000); add('L1.12.MASA_MANFAAT', '', '*', 12)
add('L1.12.JENIS', ix(f='kredit investasi'), '*', 'BERJANGKA'); add('L1.12.JENIS', ix(f='rekening koran'), '*', 'REVOLVER')
add('L1.12.BUNGA_PCT', ix(f='kredit investasi'), '*', .11); add('L1.12.BUNGA_PCT', ix(f='rekening koran'), '*', .14)
add('L1.12.CAIR', ix(f='kredit investasi'), '2027-01', 250000000)
for t in T: add('L1.12.ANGSURAN', ix(f='kredit investasi'), t, 25000000)
add('L1.12.PLAFON', ix(f='rekening koran'), '*', 1000000000)
add('L1.12.KAS_MIN', '', '*', 350000000)
W('isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ---------------------------------------------------------------- saldo awal 31 Des 2026 dan neraca saldo pembuka
SA = []
def sa(i, idx, v): SA.append([i, idx, num(v)])
KAS = 1000000000
sa('L1.15.KAS', '', KAS)
PIUT = {MRK: 2000000000, PNB: 800000000, INS: 350000000, DRG: 30000000}
CK = {MRK: .01, PNB: .02, INS: .01, DRG: .005}
for c in C: sa('L1.14.PIUTANG', ix(c=c), PIUT[c]); sa('L1.14.CKPN_SALDO', ix(c=c), PIUT[c] * CK[c])
STOK_M = {KRT: (230000, 2800), PLT: (900, 140000), TNT: (500, 115000), FLM: (70000, 1400), LEM: (1000, 45000), SUB: (0, 0), KTN: (3000, 7500)}
for m, (q, h) in STOK_M.items(): sa(E + 'STOK_UNIT', ix(m=m), q); sa(E + 'SALDO_BAHAN', ix(m=m), q * h)
JADI = {KMS: (230000, 1000, 65000000), LBL: (800000, 130, 20000000), BKU: (25000, 10500, 60000000)}  # unit, biaya per unit, saldo WIP
for p, (q, h, w) in JADI.items(): sa(E + 'SALDO_WIP', ix(p=p), w); sa(E + 'STOK_JADI_UNIT', ix(p=p), q); sa(E + 'SALDO_JADI', ix(p=p), q * h)
for a, (tuj, umur, tgl, harga, akum, sisa) in AS.items():
    sa('L1.11.HARGA', ix(a=a), harga); sa('L1.11.AKUM', ix(a=a), akum); sa('L1.11.ADP', ix(a=a), 0)
sa('L1.12.PINJAMAN', ix(f='kredit investasi'), 1500000000); sa('L1.12.PINJAMAN', ix(f='rekening koran'), 0)
sa('L1.12.ROU', ix(l=SEWA), 0); sa('L1.12.LIAB_SEWA', ix(l=SEWA), 0)
sa('L1.12.PREPAID_SALDO', '', 10000000); sa('L1.12.AKRUAL', '', 14000000); sa('L1.12.PROVISI', '', 0)
UB, UL = 1300000000, 220000000
sa('L1.14.UTANG_BAHAN', '', UB); sa('L1.14.UTANG_LAIN', '', UL)
UT = {}
for k, (hc, gp, tj, lb) in SDM.items():
    bln = hc * (gp + tj)
    g_, b_, t_ = round(bln * 5 / 31, -5), round(bln * .1, -5), round(bln * 9 / 12, -5)
    sa('L1.9.UTANG_GAJI', ix(k=k), g_); sa('L1.9.UTANG_BPJS', ix(k=k), b_); sa('L1.9.UTANG_THR', ix(k=k), t_); sa('L1.9.UTANG_BONUS', ix(k=k), 0)
    UT[k] = (g_, b_, t_)
LIMB, PPN = 220000000, 80000000
sa('L1.9.LIAB_IMBALAN', '', LIMB); sa('L1.13.SALDO_PPN', '', PPN); sa('L1.13.UTANG_PPH', '', 0); sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', 0)
MODAL = 3000000000
sa('L1.13.MODAL', '', MODAL); sa('L1.13.AKUM_OCI', '', 0)
d = dict(KAS=KAS, PIUTANG=sum(PIUT.values()), CKPN=-sum(PIUT[c] * CK[c] for c in C), PREPAID=10000000,
         PERS_BAHAN=sum(q * h for q, h in STOK_M.values()), PERS_WIP=sum(w for _, _, w in JADI.values()), PERS_JADI=sum(q * h for q, h, _ in JADI.values()),
         ASET_TETAP=sum(v[3] for v in AS.values()), AKUM=-sum(v[4] for v in AS.values()), UTANG_USAHA=-UB, UTANG_LAIN=-UL, AKRUAL=-14000000,
         UTANG_THR=-sum(v[2] for v in UT.values()), UTANG_GAJI=-sum(v[0] for v in UT.values()), UTANG_BPJS=-sum(v[1] for v in UT.values()),
         LIAB_IMBALAN=-LIMB, UTANG_PPN=-PPN, UTANG_BANK=-1500000000, MODAL=-MODAL)
d = {k: F(str(v)) if isinstance(v, float) else F(v) for k, v in d.items()}
d['SALDO_LABA'] = -sum(d.values())                          # saldo laba sebagai penyeimbang neraca pembuka
sa('L1.13.SALDO_LABA', '', -d['SALDO_LABA'])
W('saldo_awal.csv', ['id', 'indeks', 'nilai'], SA)
W('tb_awal.csv', ['akun', 'nilai'], [[k, num(v)] for k, v in d.items()])
assert sum(d.values()) == 0
print('isian', len(IS), 'saldo awal', len(SA), 'saldo laba awal', float(-d['SALDO_LABA']))
