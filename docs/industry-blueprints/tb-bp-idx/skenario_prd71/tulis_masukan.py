"""Masukan REKAAN PRD-71 (pabrik farmasi rekaan: obat produksi sendiri, obat lisensi prinsipal, dan jasa produksi maklon),
tiga bulan BP Jan-Mar 2027.

Pakai: python3 tulis_masukan.py [folder keluaran]   (baku: /home/claude/backtest/PRD-71/masukan)
Lapis umum berangkat dari masukan PRD-03/PRD-61 (struktur sama, besaran disesuaikan). Isian engine dan lapis khusus ditulis baru.
Isian ditaruh di lapis paling khusus: sel engine yang punya pengisi lapis 3 (masuk_ke) tidak diisi langsung.
Semua angka REKAAN. Tanpa nama perusahaan, orang, merek, atau kota. Satuan produk: kotak.
"""
import csv, os, sys
from fractions import Fraction as F

OUT = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/backtest/PRD-71/masukan'
os.makedirs(OUT, exist_ok=True)
T = ['2027-01', '2027-02', '2027-03']
HARI = {'2027-01': 31, '2027-02': 28, '2027-03': 31}
K3, E = 'L3.PRD71.', 'L2.E2.'


def W(nama, kepala, baris):
    with open(os.path.join(OUT, nama), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(kepala); w.writerows(baris)


def num(v):
    if isinstance(v, str): return v
    v = F(str(v)) if isinstance(v, float) else F(v)
    if v.denominator == 1: return str(v.numerator)
    return f'{float(v):.12f}'.rstrip('0').rstrip('.')


ix = lambda **kw: '|'.join(f'{k}={v}' for k, v in kw.items())

# ---------------------------------------------------------------- anggota (nama anggota mengikuti catatan registry L3)
OWN, LIS, MKL = 'obat produksi sendiri', 'obat lisensi prinsipal', 'jasa produksi maklon'
P = [OWN, LIS, MKL]
DST, RS, APT, PMK = 'distributor', 'rumah sakit dan program jaminan', 'apotek dan klinik', 'pemberi maklon'
C = [DST, RS, APT, PMK]
GRN, KMP, KMS = 'granulasi dan pencampuran', 'kompresi dan pengisian', 'kemas'
S = [GRN, KMP, KMS]
API, EKS, KMN = 'bahan aktif impor', 'eksipien dan bahan pembantu', 'kemasan primer dan sekunder'
M = [API, EKS, KMN]
ENR = 'listrik dan gas ruang bersih'
J = [ENR]
G = ['SDM tidak langsung', 'staf pabrik', 'penyusutan pabrik', 'listrik pabrik', 'air dan utilitas', 'pemeliharaan mesin', 'pemeliharaan bangunan',
     'rumah tangga pabrik', 'mutu dan laboratorium', 'asuransi pabrik']
KLP = ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK', 'JUAL', 'UMUM']
DEPT = 'keuangan dan umum'
# aset: tujuan, umur bulan, tgl perolehan, harga awal, akum awal, nilai sisa
AS = {
 'bangunan pabrik dan ruang bersih': ('PABRIK', 240, '2020-01', 60000000000, 21000000000, 0),
 'mesin granulasi, cetak, dan kemas': ('PABRIK', 120, '2021-07', 36000000000, 19800000000, 0),
 'peralatan laboratorium mutu': ('PABRIK', 96, '2023-01', 8000000000, 4000000000, 0),
 'mesin kemas tambahan': ('PABRIK', 120, None, 0, 0, 0),
 'kendaraan operasional': ('JUAL', 96, '2023-01', 2400000000, 960000000, 240000000),
 'peralatan kantor': ('UMUM', 48, '2025-01', 1200000000, 600000000, 0),
}
SEWA = 'gudang karantina bahan'

ang = [['p', 'E2', p, ''] for p in P] + [['c', 'E2', c, ''] for c in C] + [['s', 'E2', s, ''] for s in S] + [['m', 'E2', m, ''] for m in M]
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

# ---------------------------------------------------------------- lapis umum: kalender, indeks, kurs
add('L1.1.STATUS', '', '*', 'BP')
for t, v in zip(T, (10, 8, 13)): add('L1.1.HARI_LIBUR', '', t, v)      # Sabtu-Minggu; Maret: libur hari raya dan cuti bersama
for t in T: add('L1.1.INFLASI', '', t, 0.003)
add('L1.1.NAIK_UPAH', '', '2027-01', 0.065)
bulanan('L1.1.KURS', '', [16200, 16350, 16300])

# ---------------------------------------------------------------- penjualan (lapis 3); unit = kotak
VOL = {(OWN, DST): (210000, 250000, 260000), (OWN, RS): (80000, 95000, 105000), (OWN, APT): (55000, 65000, 70000),
       (LIS, DST): (48000, 60000, 64000), (LIS, RS): (28000, 34000, 38000), (LIS, APT): (14000, 18000, 20000),
       (MKL, PMK): (150000, 180000, 190000)}
for (p, c), v in VOL.items(): bulanan(K3 + 'VOL_JUAL_PC', ix(p=p, c=c), list(v))
HRG = {(OWN, DST): 32000, (OWN, RS): 28000, (OWN, APT): 36000, (LIS, DST): 85000, (LIS, RS): 78000, (LIS, APT): 92000, (MKL, PMK): 8000}
for (p, c), v in HRG.items(): add(K3 + 'HARGA_SALURAN', ix(p=p, c=c), '*', v)
add(K3 + 'HARGA_SALURAN', ix(p=OWN, c=APT), '2027-03', 37000)                # penyesuaian harga daftar apotek di Maret
RAB = {DST: .08, RS: .05, APT: .03}
for p in (OWN, LIS):
    for c, v in RAB.items(): add(K3 + 'RABAT_SALURAN', ix(p=p, c=c), '*', v)
bulanan(K3 + 'RABAT_SALURAN', ix(p=OWN, c=DST), [.10, .08, .08])               # program awal tahun distributor di Januari
for p, v in {OWN: 60, LIS: 60}.items(): add(K3 + 'HARI_RABAT', ix(p=p), '*', v)
RET = {DST: .015, RS: .005, APT: .01}
for p in (OWN, LIS):
    for c, v in RET.items(): add(K3 + 'RETUR_SALURAN', ix(p=p, c=c), '*', v)
for p, v in {OWN: 45, LIS: 45}.items(): add(K3 + 'HARI_RETUR', ix(p=p), '*', v)
for p, v in {OWN: .2, LIS: .25}.items(): add(K3 + 'HAK_KEMBALI', ix(p=p), '*', v)
# PORSI_INTERNAL_C dihapus dari registry di revisi 11 (mengisi porsi penjualan antar-engine yang dieliminasi)

# ---------------------------------------------------------------- royalti obat lisensi (lapis 3)
add(K3 + 'ROYALTI_LISENSI', '', '*', .06)
add(K3 + 'ROYALTI_MINIMUM', '', '*', 450000000)
add(K3 + 'HARI_BAYAR_ROYALTI_LS', '', '*', 45)

# ---------------------------------------------------------------- kapasitas dan jam (lapis 3)
LINI = {GRN: 2, KMP: 2, KMS: 2}; SHIFT = {s: 2 for s in S}; JAMSH = {s: F(15, 2) for s in S}
JMU = {GRN: F(4, 10000), KMP: F(5, 10000), KMS: F(6, 10000)}                   # jam mesin per kotak, sama untuk semua produk
KAPJ = {s: 1 / JMU[s] for s in S}                                              # kotak per jam per lini
HENTI = {GRN: .15, KMP: .12, KMS: .10}
ORANG = {GRN: 4, KMP: 3, KMS: 8}
for s in S:
    add(K3 + 'LINI_TAHAP', ix(s=s), '*', LINI[s]); add(K3 + 'SHIFT_TAHAP', ix(s=s), '*', SHIFT[s]); add(K3 + 'JAM_SHIFT_TAHAP', ix(s=s), '*', JAMSH[s])
    add(K3 + 'KAP_JAM_TAHAP', ix(s=s), '*', KAPJ[s]); add(K3 + 'HENTI_TAHAP', ix(s=s), '*', HENTI[s]); add(K3 + 'ORANG_TAHAP', ix(s=s), '*', ORANG[s])
add(K3 + 'KAP_NORMAL_PABRIK', '', '*', .8)
JOU = {GRN: F(16, 10000), KMP: F(15, 10000), KMS: F(48, 10000)}
REJ = {GRN: .01, KMP: .015, KMS: .005}
for p in P:
    for s in S:
        add(K3 + 'JAM_MESIN_UNIT_PS', ix(p=p, s=s), '*', JMU[s]); add(K3 + 'JAM_ORANG_UNIT_PS', ix(p=p, s=s), '*', JOU[s])
        add(K3 + 'REJECT_PS', ix(p=p, s=s), '*', REJ[s] * (F(1, 2) if p == MKL else 1))   # maklon: formula mapan milik pemberi maklon
for p, v in {OWN: .005, LIS: .004}.items(): add(K3 + 'REWORK_PRODUK', ix(p=p), '*', v)
# engine tanpa pengisi lapis 3: luas, shift cadangan tidak dipakai
for p, v in {OWN: 2400, LIS: 1400, MKL: 1200}.items(): add(E + 'LUAS_PRODUK', ix(p=p), '*', v)

# ---------------------------------------------------------------- energi ruang bersih (lapis 3)
for p in P:
    for s, v in {GRN: .08, KMP: .06, KMS: .03}.items(): add(K3 + 'ENERGI_PS', ix(p=p, s=s, j=ENR), '*', v)
add(K3 + 'HARGA_ENERGI_J', ix(j=ENR), '*', 1600)

# ---------------------------------------------------------------- formula dan harga bahan (lapis 3)
add(K3 + 'RESEP_SENDIRI_API', '', '*', .0031); add(K3 + 'RESEP_SENDIRI_EKS', '', '*', .006); add(K3 + 'RESEP_SENDIRI_KMS', '', '*', 1)
add(K3 + 'RESEP_LISENSI_API', '', '*', .009); add(K3 + 'RESEP_LISENSI_EKS', '', '*', .008); add(K3 + 'RESEP_LISENSI_KMS', '', '*', 1)
add(K3 + 'RESEP_MAKLON_KMS', '', '*', .25)                                      # sebagian pemberi maklon memakai kemasan sekunder pabrik
for m, v in {API: .005, EKS: .01, KMN: .015}.items(): add(K3 + 'SELISIH_PAKAI_M', ix(m=m), '*', v)
add(K3 + 'HARGA_PABEAN_API', '', '*', 80)                                       # USD per kg
add(K3 + 'TARIF_BEA_API', '', '*', .05)
add(K3 + 'KURS_CATAT', '', '*', 16100)
add(K3 + 'HARGA_EKSIPIEN', '', '*', 90000)                                      # Rp per kg
bulanan(K3 + 'HARGA_KEMASAN', '', [2200, 2200, 2300])                           # Rp per set; naik di Maret
for m, v in {API: 75, EKS: 30, KMN: 30}.items(): add(K3 + 'DIO_BAHAN_M', ix(m=m), '*', v)
for m, v in {API: .01, EKS: .005, KMN: .02}.items(): add(K3 + 'USANG_BAHAN', ix(m=m), '*', v)

# ---------------------------------------------------------------- stok jadi, proses, rilis QA (lapis 3)
for p, v in {OWN: 35, LIS: 45, MKL: 6}.items(): add(K3 + 'DIO_JADI_PRODUK', ix(p=p), '*', v)
for p, v in {OWN: 4, LIS: 4, MKL: 3}.items(): add(K3 + 'HARI_WIP_PRODUK', ix(p=p), '*', v)
for p, v in {OWN: .01, LIS: .015}.items(): add(K3 + 'USANG_JADI', ix(p=p), '*', v)
for p, v in {OWN: .002, LIS: .003}.items(): add(K3 + 'KEDALUWARSA_PRODUK', ix(p=p), '*', v)
for p, v in {OWN: 10, LIS: 12, MKL: 3}.items(): add(K3 + 'HARI_RILIS_QA', ix(p=p), '*', v)

# ---------------------------------------------------------------- overhead pabrik (lapis 3 dasar; engine: air, bangunan, rumah tangga, tarif, porsi variabel)
add(K3 + 'ENERGI_POOL', '', '*', 450000000); add(K3 + 'PEML_MESIN_POOL', '', '*', 220000000)
add(K3 + 'MUTU_POOL', '', '*', 650000000); add(K3 + 'ASURANSI_POOL', '', '*', 90000000); add(K3 + 'PORSI_BERSAMA_PABRIK', '', '*', 1)
add(E + 'POOL_AIR_DASAR', '', '*', 70000000); add(E + 'POOL_PEML_BANG_DASAR', '', '*', 60000000); add(E + 'POOL_RT_PABRIK_DASAR', '', '*', 90000000)
for k, v in {'LISTRIK': 120000, 'AIR': 25000, 'PEML_MESIN': 60000}.items(): add(E + f'POOL_{k}_TARIF', '', '*', v)
for g, v in {'listrik pabrik': .4, 'air dan utilitas': .3, 'pemeliharaan mesin': .3}.items(): add(E + 'POOL_VAR_PCT', ix(g=g), '*', v)

# ---------------------------------------------------------------- pengembangan produk (lapis 3; engine: sisa masa saldo pembuka)
add(K3 + 'PORSI_KAPITAL_PENG', '', '*', .15)
add(K3 + 'MASA_AMORT_PENG', '', '*', 60)
add(E + 'SISA_MASA_PENGEMBANGAN_AWAL', '', '*', 40)

# ---------------------------------------------------------------- lapis umum: SDM
SDM = {'LANGSUNG': (70, 5000000, 500000, .08), 'TIDAK_LANGSUNG': (45, 5500000, 500000, .05), 'STAF_PABRIK': (30, 12000000, 1500000, None),
       'JUAL': (80, 8500000, 2000000, None), 'UMUM': (35, 12000000, 2500000, None)}
for k, (hc, gp, tj, lb) in SDM.items():
    add('L1.9.HC_DASAR', ix(k=k), '*', hc); add('L1.9.GAJI_POKOK', ix(k=k), '*', gp); add('L1.9.TUNJANGAN', ix(k=k), '*', tj)
    if lb: add('L1.9.LEMBUR_PCT', ix(k=k), '*', lb)
    add('L1.9.FAKTOR_THR', ix(k=k), '*', 1); add('L1.9.FAKTOR_BONUS', ix(k=k), '*', 1)
for i, v in [('BULAN_THR', 3), ('BULAN_BONUS', 12), ('TARIF_KES', .04), ('BATAS_KES', 12000000), ('TARIF_JHT', .037), ('TARIF_JKK', .0054), ('TARIF_JKM', .003),
             ('TARIF_JP', .02), ('BATAS_JP', 10000000), ('HARI_BAYAR_GAJI', 5), ('HARI_BAYAR_BPJS', 10)]:
    add('L1.9.' + i, '', '*', v)
add('L1.12.HARI_AKRUAL', '', '*', 5)
add('L1.9.IMBALAN_KERJA', '', '*', 45000000)

# ---------------------------------------------------------------- lapis umum: beban jual dan umum
add('L1.10.SEWA_KANTOR_DASAR', ix(d=DEPT), '*', 70000000)
add('L1.10.PROFESIONAL_DASAR', ix(d=DEPT), '*', 110000000)
add('L1.10.ATK_DASAR', ix(d=DEPT), '*', 15000000)
add('L1.10.IZIN_DASAR', ix(d=DEPT), '*', 60000000)               # registrasi dan perpanjangan izin edar
for c, v in {DST: 300, RS: 450, APT: 600}.items(): add('L1.8.KIRIM_UNIT', ix(c=c), '*', v)   # pemberi maklon mengambil sendiri
add('L1.8.KOMISI_PCT', ix(c=RS), '*', .01)
add('L1.8.PROMOSI_DASAR', '', '*', 2200000000)                    # detailing, seminar, dan sampel
bulanan('L1.8.LISTING', ix(c=APT), [60000000, 60000000, 90000000])

# ---------------------------------------------------------------- lapis umum: modal kerja dan pajak
for c, (dso, ck) in {DST: (45, .005), RS: (90, .02), APT: (30, .01), PMK: (30, .005)}.items():
    add('L1.14.DSO', ix(c=c), '*', dso); add('L1.14.CKPN_PCT', ix(c=c), '*', ck)
    add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', 1)
add('L1.14.DPO_BAHAN', '', '*', 60); add('L1.14.DPO_LAIN', '', '*', 30)
add('L1.13.TARIF_PPN', '', '*', .11); add('L1.13.PORSI_PPN_MASUKAN', '', '*', .95); add('L1.13.TARIF_PPH', '', '*', .22)
for t in T:
    add('L1.13.KOREKSI', '', t, 30000000); add('L1.13.PPH25', '', t, 450000000); add('L1.15.PDPT_BUNGA', '', t, 12000000)
add('L1.13.DIVIDEN', '', '2027-03', 5000000000)

# ---------------------------------------------------------------- lapis umum: aset tetap, sewa, pendanaan
for a, (tuj, umur, tgl, harga, akum, sisa) in AS.items():
    add('L1.11.TUJUAN', ix(a=a), '*', tuj); add('L1.11.UMUR', ix(a=a), '*', umur)
    if sisa: add('L1.11.NILAI_SISA', ix(a=a), '*', sisa)
    if tgl: add('L1.11.TGL', ix(a=a), '*', tgl); add('L1.11.HARGA_AWAL', ix(a=a), '*', harga); add('L1.11.AKUM_AWAL', ix(a=a), '*', akum)
NB = 'mesin kemas tambahan'
add('L1.11.CAPEX', ix(a=NB), '2027-01', 2500000000); add('L1.11.CAPEX', ix(a=NB), '2027-02', 1500000000)
add('L1.11.BULAN_SIAP', ix(a=NB), '*', '2027-03')
add('L1.12.TUJUAN_SEWA', ix(l=SEWA), '*', 'PABRIK'); add('L1.12.MULAI_SEWA', ix(l=SEWA), '*', '2027-02')
add('L1.12.MASA_SEWA', ix(l=SEWA), '*', 36); add('L1.12.DISKONTO', ix(l=SEWA), '*', .11)
for t in ('2027-02', '2027-03'): add('L1.12.BAYAR_SEWA', ix(l=SEWA), t, 85000000)
add('L1.12.PREPAID_BAYAR', '', '2027-01', 960000000); add('L1.12.MASA_MANFAAT', '', '*', 12)     # asuransi gedung kantor dan kendaraan
add('L1.12.JENIS', ix(f='kredit investasi'), '*', 'BERJANGKA'); add('L1.12.JENIS', ix(f='rekening koran'), '*', 'REVOLVER')
add('L1.12.BUNGA_PCT', ix(f='kredit investasi'), '*', .095); add('L1.12.BUNGA_PCT', ix(f='rekening koran'), '*', .115)
add('L1.12.CAIR', ix(f='kredit investasi'), '2027-01', 3000000000)
for t in T: add('L1.12.ANGSURAN', ix(f='kredit investasi'), t, 500000000)
add('L1.12.PLAFON', ix(f='rekening koran'), '*', 20000000000)
add('L1.12.KAS_MIN', '', '*', 5000000000)
W('isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ---------------------------------------------------------------- saldo awal 31 Des 2026 dan neraca saldo pembuka
SA = []
def sa(i, idx, v): SA.append([i, idx, num(v)])
KAS = 14000000000
sa('L1.15.KAS', '', KAS)
PIUT = {DST: 15000000000, RS: 13000000000, APT: 3300000000, PMK: 1250000000}; CK = {DST: .005, RS: .02, APT: .01, PMK: .005}
for c in C: sa('L1.14.PIUTANG', ix(c=c), PIUT[c]); sa('L1.14.CKPN_SALDO', ix(c=c), PIUT[c] * CK[c])
STOK_M = {API: (6000, 1350000), EKS: (3000, 90000), KMN: (650000, 2150)}        # satuan, harga rata-rata
USG_M = {API: .01, EKS: .005, KMN: .02}
for m, (q, h) in STOK_M.items():
    sa(E + 'STOK_UNIT', ix(m=m), q); sa(E + 'SALDO_BAHAN', ix(m=m), q * h)
    sa(E + 'CAD_USANG_BAHAN', ix(m=m), q * h * USG_M[m])
JADI = {OWN: (400000, 12000, 1000000000), LIS: (160000, 21500, 500000000), MKL: (30000, 5500, 90000000)}      # kotak, biaya per kotak, saldo WIP
USG_J = {OWN: .01, LIS: .015}
for p, (q, h, w) in JADI.items():
    sa(E + 'SALDO_WIP', ix(p=p), w); sa(E + 'STOK_JADI_UNIT', ix(p=p), q); sa(E + 'SALDO_JADI', ix(p=p), q * h)
    if p in USG_J: sa(E + 'CAD_USANG_JADI', ix(p=p), q * h * USG_J[p])
LD, LR = {OWN: 1300000000, LIS: 950000000}, {OWN: 110000000, LIS: 80000000}
HAK = {OWN: 9000000, LIS: 12000000}
for p in (OWN, LIS):
    sa(E + 'LIAB_DISKON', ix(p=p), LD[p]); sa(E + 'LIAB_RETUR', ix(p=p), LR[p]); sa(E + 'PIUTANG_BRUTO', ix(p=p), LD[p] + LR[p]); sa(E + 'ASET_HAK', ix(p=p), HAK[p])
UROY = 700000000
sa(E + 'SALDO_UTANG_ROYALTI', ix(p=LIS), UROY)
PENG = 6000000000
sa(E + 'SALDO_PENGEMBANGAN', '', PENG)
for a, (tuj, umur, tgl, harga, akum, sisa) in AS.items():
    sa('L1.11.HARGA', ix(a=a), harga); sa('L1.11.AKUM', ix(a=a), akum); sa('L1.11.ADP', ix(a=a), 0)
PINJ = 22000000000
sa('L1.12.PINJAMAN', ix(f='kredit investasi'), PINJ); sa('L1.12.PINJAMAN', ix(f='rekening koran'), 0)
sa('L1.12.ROU', ix(l=SEWA), 0); sa('L1.12.LIAB_SEWA', ix(l=SEWA), 0)
PRE, AKR = 300000000, 280000000
sa('L1.12.PREPAID_SALDO', '', PRE); sa('L1.12.AKRUAL', '', AKR); sa('L1.12.PROVISI', '', 0)
UB, UL = 11000000000, 2000000000
sa('L1.14.UTANG_BAHAN', '', UB); sa('L1.14.UTANG_LAIN', '', UL)
UT = {}
for k, (hc, gp, tj, lb) in SDM.items():
    bln = hc * (gp + tj)
    g_, b_, t_ = round(bln * 5 / 31, -5), round(bln * .1, -5), round(bln * 9 / 12, -5)
    sa('L1.9.UTANG_GAJI', ix(k=k), g_); sa('L1.9.UTANG_BPJS', ix(k=k), b_); sa('L1.9.UTANG_THR', ix(k=k), t_); sa('L1.9.UTANG_BONUS', ix(k=k), 0)
    UT[k] = (g_, b_, t_)
LIMB, PPN = 3200000000, 900000000
sa('L1.9.LIAB_IMBALAN', '', LIMB); sa('L1.13.SALDO_PPN', '', PPN); sa('L1.13.UTANG_PPH', '', 0); sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', 0)
MODAL = 60000000000
sa('L1.13.MODAL', '', MODAL); sa('L1.13.AKUM_OCI', '', 0)
d = dict(KAS=KAS, PIUTANG=sum(PIUT.values()), CKPN=-sum(PIUT[c] * CK[c] for c in C), PREPAID=PRE,
         PERS_BAHAN=sum(q * h for q, h in STOK_M.values()), PERS_WIP=sum(w for _, _, w in JADI.values()), PERS_JADI=sum(q * h for q, h, _ in JADI.values()),
         PENYISIHAN_PERS=-(sum(STOK_M[m][0] * STOK_M[m][1] * USG_M[m] for m in USG_M) + sum(JADI[p][0] * JADI[p][1] * USG_J[p] for p in USG_J)),
         K20_PIUTANG_BRUTO=sum(LD[p] + LR[p] for p in LD), K20_ASET_HAK_KEMBALI=sum(HAK.values()), K18_ASET_PENGEMBANGAN=PENG,
         ASET_TETAP=sum(v[3] for v in AS.values()), AKUM=-sum(v[4] for v in AS.values()), UTANG_USAHA=-UB, UTANG_LAIN=-UL, AKRUAL=-AKR,
         UTANG_THR=-sum(v[2] for v in UT.values()), UTANG_GAJI=-sum(v[0] for v in UT.values()), UTANG_BPJS=-sum(v[1] for v in UT.values()),
         LIAB_IMBALAN=-LIMB, UTANG_PPN=-PPN, K20_LIAB_DISKON=-sum(LD.values()), K20_LIAB_RETUR=-sum(LR.values()), K3_UTANG_ROYALTI=-UROY,
         UTANG_BANK=-PINJ, MODAL=-MODAL)
d = {k: F(str(v)) if isinstance(v, float) else F(v) for k, v in d.items()}
d['SALDO_LABA'] = -sum(d.values())                          # saldo laba sebagai penyeimbang neraca pembuka
sa('L1.13.SALDO_LABA', '', -d['SALDO_LABA'])
W('saldo_awal.csv', ['id', 'indeks', 'nilai'], SA)
W('tb_awal.csv', ['akun', 'nilai'], [[k, num(v)] for k, v in d.items()])
assert sum(d.values()) == 0
print('isian', len(IS), 'saldo awal', len(SA), 'saldo laba awal', num(-d['SALDO_LABA']))
