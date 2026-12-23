"""Masukan REKAAN PRD-61 (pabrik perakitan kendaraan bermotor rekaan dari kit terurai impor, dengan suku cadang purna jual),
tiga bulan BP Jan-Mar 2027.

Pakai: python3 tulis_masukan.py [folder keluaran]   (baku: /home/claude/backtest/PRD-61/masukan)
Lapis umum berangkat dari masukan PRD-03/PRD-24 (struktur sama, besaran disesuaikan). Isian engine dan lapis khusus ditulis baru.
Isian ditaruh di lapis paling khusus: sel engine yang punya pengisi lapis 3 (masuk_ke) tidak diisi langsung.
Semua angka REKAAN. Tanpa nama perusahaan, orang, merek, atau kota.
"""
import csv, os, sys
from fractions import Fraction as F

OUT = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/backtest/PRD-61/masukan'
os.makedirs(OUT, exist_ok=True)
T = ['2027-01', '2027-02', '2027-03']
HARI = {'2027-01': 31, '2027-02': 28, '2027-03': 31}
K3, E = 'L3.PRD61.', 'L2.E2.'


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
UNIT, SC = 'unit rakitan', 'suku cadang purna jual'
P = [UNIT, SC]
DLR, ARM = 'dealer resmi', 'penjualan armada'
C = [DLR, ARM]
PRS, CAT, RKT = 'press dan las', 'cat', 'rakit dan uji akhir'
S = [PRS, CAT, RKT]
LOK, KIT, SCB, CTB = 'komponen lokal', 'kit terurai impor', 'suku cadang beli jadi', 'cat dan bahan habis'
M = [LOK, KIT, SCB, CTB]
LST = 'listrik pabrik'
J = [LST]
G = ['SDM tidak langsung', 'staf pabrik', 'penyusutan pabrik', 'listrik pabrik', 'air dan utilitas', 'pemeliharaan mesin', 'pemeliharaan bangunan',
     'rumah tangga pabrik', 'mutu dan uji tipe', 'asuransi pabrik']
KLP = ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK', 'JUAL', 'UMUM']
DEPT = 'keuangan dan umum'
# aset: tujuan, umur bulan, tgl perolehan, harga awal, akum awal, nilai sisa
AS = {
 'lini press, las, dan cat': ('PABRIK', 120, '2022-01', 60000000000, 30000000000, 0),
 'lini rakit dan fasilitas uji': ('PABRIK', 120, '2023-07', 35000000000, 14000000000, 0),
 'perkakas dan cetakan model berjalan': ('PABRIK', 60, '2024-01', 20000000000, 12000000000, 0),
 'perkakas dan cetakan model baru': ('PABRIK', 48, None, 0, 0, 0),
 'kendaraan operasional': ('JUAL', 96, '2023-01', 2000000000, 800000000, 200000000),
 'peralatan kantor': ('UMUM', 48, '2025-01', 1000000000, 500000000, 0),
}
SEWA = 'gudang suku cadang'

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

# ---------------------------------------------------------------- penjualan (lapis 3)
VOL = {(UNIT, DLR): (230, 280, 310), (UNIT, ARM): (40, 50, 50), (SC, DLR): (11000, 11500, 13000)}
for (p, c), v in VOL.items(): bulanan(K3 + 'VOL_JUAL_PC', ix(p=p, c=c), list(v))
HRG = {(UNIT, DLR): 198000000, (UNIT, ARM): 190000000, (SC, DLR): 480000}
for (p, c), v in HRG.items(): add(K3 + 'HARGA_DAFTAR', ix(p=p, c=c), '*', v)
add(K3 + 'HARGA_DAFTAR', ix(p=UNIT, c=DLR), '2027-03', 201000000)          # penyesuaian harga daftar menjelang hari raya
for (p, c), v in {(UNIT, DLR): .04, (UNIT, ARM): .06, (SC, DLR): .08}.items(): add(K3 + 'INSENTIF_DEALER', ix(p=p, c=c), '*', v)
bulanan(K3 + 'INSENTIF_DEALER', ix(p=UNIT, c=DLR), [.05, .04, .04])        # program awal tahun di Januari
for p, v in {UNIT: 45, SC: 30}.items(): add(K3 + 'HARI_INSENTIF', ix(p=p), '*', v)
for (p, c), v in {(UNIT, DLR): .002, (SC, DLR): .015}.items(): add(K3 + 'RETUR_DEALER', ix(p=p, c=c), '*', v)
add(K3 + 'PPNBM_TARIF_PRODUK', ix(p=UNIT), '*', .15)                       # suku cadang tidak kena PPnBM
add(K3 + 'HARI_SETOR_PPNBM_PRODUK', ix(p=UNIT), '*', 30)
# engine tanpa pengisi lapis 3: retur terutang dan hak pengembalian
for p, v in {UNIT: 30, SC: 30}.items(): add(E + 'HARI_LIAB_RETUR', ix(p=p), '*', v)
for p, v in {UNIT: .95, SC: .8}.items(): add(E + 'HAK_KEMBALI_PCT', ix(p=p), '*', v)

# ---------------------------------------------------------------- garansi dan recall (lapis 3)
for p, v in {UNIT: 1500000, SC: 6000}.items(): add(K3 + 'GARANSI_PER_UNIT', ix(p=p), '*', v)
add(K3 + 'PELUANG_RECALL', ix(p=UNIT), '*', .004); add(K3 + 'BIAYA_RECALL_UNIT', ix(p=UNIT), '*', 8000000)
for p, v in {UNIT: .08, SC: .1}.items(): add(K3 + 'GARANSI_PAKAI_PRODUK', ix(p=p), '*', v)

# ---------------------------------------------------------------- kapasitas dan jam (lapis 3)
LINI = {PRS: 2, CAT: 1, RKT: 1}; SHIFT = {s: 2 for s in S}; JAMSH = {s: 7.5 for s in S}
KAPJ = {PRS: F(1, 1) / F(6, 5), CAT: F(10, 7), RKT: F(5, 4)}                 # unit per jam per lini = 1 / jam mesin per unit
HENTI = {PRS: .08, CAT: .08, RKT: .06}
ORANG = {PRS: 6, CAT: 6, RKT: 26}
for s in S:
    add(K3 + 'LINI_PUSAT', ix(s=s), '*', LINI[s]); add(K3 + 'SHIFT_PUSAT', ix(s=s), '*', SHIFT[s]); add(K3 + 'JAM_SHIFT_PUSAT', ix(s=s), '*', JAMSH[s])
    add(K3 + 'KAP_JAM_PUSAT', ix(s=s), '*', KAPJ[s]); add(K3 + 'HENTI_PUSAT', ix(s=s), '*', HENTI[s]); add(K3 + 'ORANG_PUSAT', ix(s=s), '*', ORANG[s])
add(K3 + 'KAP_NORMAL_PABRIK', '', '*', .85)
for s, v in {PRS: 1.2, CAT: .7, RKT: .8}.items(): add(K3 + 'JAM_MESIN_UNIT_PS', ix(p=UNIT, s=s), '*', v)   # suku cadang tidak lewat pusat kerja
for s, v in {PRS: 6, CAT: 4, RKT: 16}.items(): add(K3 + 'JAM_ORANG_UNIT_PS', ix(p=UNIT, s=s), '*', v)
for s, v in {PRS: .003, CAT: .005, RKT: .002}.items(): add(K3 + 'REJECT_PS', ix(p=UNIT, s=s), '*', v)
add(K3 + 'REWORK_PRODUK', ix(p=UNIT), '*', .01)
# rute (BP-SKEMA §14): suku cadang dibeli jadi dan tidak melewati pusat kerja. Dulu tanpa penanda sehingga unitnya masuk ketiga pusat kerja
# sebagai arus semu (CEK_KAP_UNIT negatif); kini ditandai TIDAK_LEWAT=YA. Engine tanpa pengisi lapis 3, jadi diisi langsung.
for s in S: add(E + 'TIDAK_LEWAT', ix(p=SC, s=s), '*', 'YA')
# engine tanpa pengisi lapis 3: shift cadangan lini rakit, basis upah, pekerja harian, luas
add(E + 'SHIFT_CADANGAN', ix(s=RKT), '*', 1)
add(E + 'BIAYA_SHIFT_DASAR', ix(s=RKT), '*', 180000000)
add(E + 'BASIS_UPAH', ix(s=CAT), '*', 'JAM')                                # pembantu cat dibayar per jam
add(E + 'HC_HARIAN', '', '*', 10)
add('L1.9.TARIF_JAM_HARIAN', '', '*', 30000)
for p, v in {UNIT: 18000, SC: 3000}.items(): add(E + 'LUAS_PRODUK', ix(p=p), '*', v)

# ---------------------------------------------------------------- energi (lapis 3)
for s, v in {PRS: 120, CAT: 180, RKT: 60}.items(): add(K3 + 'ENERGI_PS', ix(p=UNIT, s=s, j=LST), '*', v)
add(K3 + 'HARGA_LISTRIK', ix(j=LST), '*', 1500)

# ---------------------------------------------------------------- resep dan harga bahan (lapis 3)
add(K3 + 'RESEP_UNIT_LOKAL', '', '*', 1); add(K3 + 'RESEP_UNIT_KIT', '', '*', 1); add(K3 + 'RESEP_UNIT_CAT', '', '*', 14)
add(K3 + 'RESEP_SUKU_CADANG', '', '*', 1)
for m, v in {LOK: .005, CTB: .03}.items(): add(K3 + 'SELISIH_PAKAI_M', ix(m=m), '*', v)
bulanan(K3 + 'HARGA_KOMPONEN', '', [16500000, 16500000, 16800000])
add(K3 + 'HARGA_CAT', '', '*', 160000)
add(K3 + 'HARGA_SUKU_CADANG_BELI', '', '*', 345000)
add(K3 + 'HARGA_PABEAN_KIT', '', '*', 7500)
add(K3 + 'TARIF_BEA_KIT', '', '*', .1)
add(K3 + 'KURS_CATAT', '', '*', 16100)
for m, v in {LOK: 10, KIT: 30, SCB: 10, CTB: 15}.items(): add(K3 + 'DIO_BAHAN_M', ix(m=m), '*', v)
for m, v in {LOK: .01, KIT: .005, SCB: .02}.items(): add(K3 + 'USANG_BAHAN', ix(m=m), '*', v)

# ---------------------------------------------------------------- stok jadi dan proses (lapis 3)
for p, v in {UNIT: 10, SC: 45}.items(): add(K3 + 'DIO_JADI_PRODUK', ix(p=p), '*', v)
add(K3 + 'HARI_WIP_PRODUK', ix(p=UNIT), '*', 3)
for p, v in {UNIT: .005, SC: .03}.items(): add(K3 + 'USANG_JADI', ix(p=p), '*', v)
add(K3 + 'AFKIR_PRODUK', ix(p=SC), '*', .002)

# ---------------------------------------------------------------- overhead pabrik (lapis 3 dasar; engine: air, rumah tangga, tarif, porsi variabel)
add(K3 + 'LISTRIK_POOL', '', '*', 350000000); add(K3 + 'PEML_MESIN_POOL', '', '*', 250000000); add(K3 + 'PEML_BANGUNAN_POOL', '', '*', 80000000)
add(K3 + 'MUTU_POOL', '', '*', 300000000); add(K3 + 'ASURANSI_POOL', '', '*', 120000000); add(K3 + 'PORSI_BERSAMA_PABRIK', '', '*', 1)
add(E + 'POOL_AIR_DASAR', '', '*', 60000000); add(E + 'POOL_RT_PABRIK_DASAR', '', '*', 60000000)
for k, v in {'LISTRIK': 150000, 'AIR': 20000, 'PEML_MESIN': 80000}.items(): add(E + f'POOL_{k}_TARIF', '', '*', v)
for g, v in {'listrik pabrik': .4, 'air dan utilitas': .3, 'pemeliharaan mesin': .3}.items(): add(E + 'POOL_VAR_PCT', ix(g=g), '*', v)

# ---------------------------------------------------------------- lapis umum: SDM
SDM = {'LANGSUNG': (80, 5200000, 500000, .08), 'TIDAK_LANGSUNG': (40, 5500000, 400000, .05), 'STAF_PABRIK': (25, 11000000, 1500000, None),
       'JUAL': (30, 8000000, 2000000, None), 'UMUM': (30, 12000000, 2500000, None)}
for k, (hc, gp, tj, lb) in SDM.items():
    add('L1.9.HC_DASAR', ix(k=k), '*', hc); add('L1.9.GAJI_POKOK', ix(k=k), '*', gp); add('L1.9.TUNJANGAN', ix(k=k), '*', tj)
    if lb: add('L1.9.LEMBUR_PCT', ix(k=k), '*', lb)
    add('L1.9.FAKTOR_THR', ix(k=k), '*', 1); add('L1.9.FAKTOR_BONUS', ix(k=k), '*', 1)
for i, v in [('BULAN_THR', 3), ('BULAN_BONUS', 12), ('TARIF_KES', .04), ('BATAS_KES', 12000000), ('TARIF_JHT', .037), ('TARIF_JKK', .0054), ('TARIF_JKM', .003),
             ('TARIF_JP', .02), ('BATAS_JP', 10000000), ('HARI_BAYAR_GAJI', 5), ('HARI_BAYAR_BPJS', 10)]:
    add('L1.9.' + i, '', '*', v)
add('L1.12.HARI_AKRUAL', '', '*', 5)
add('L1.9.IMBALAN_KERJA', '', '*', 40000000)

# ---------------------------------------------------------------- lapis umum: beban jual dan umum
add('L1.10.SEWA_KANTOR_DASAR', ix(d=DEPT), '*', 60000000)
add('L1.10.PROFESIONAL_DASAR', ix(d=DEPT), '*', 120000000)     # termasuk konsultan uji tipe dan kepabeanan
add('L1.10.ATK_DASAR', ix(d=DEPT), '*', 15000000)
add('L1.8.KIRIM_UNIT', ix(c=ARM), '*', 1200000)               # dealer menanggung angkut sendiri; lihat CATATAN-PAKET (satuan campur)
add('L1.8.KOMISI_PCT', ix(c=ARM), '*', .005)
add('L1.8.PROMOSI_DASAR', '', '*', 900000000)
bulanan('L1.8.LISTING', ix(c=DLR), [400000000, 300000000, 500000000])     # program pameran dealer

# ---------------------------------------------------------------- lapis umum: modal kerja dan pajak
for c, (dso, ck) in {DLR: (30, .005), ARM: (45, .01)}.items():
    add('L1.14.DSO', ix(c=c), '*', dso); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', 1); add('L1.14.CKPN_PCT', ix(c=c), '*', ck)
add('L1.14.DPO_BAHAN', '', '*', 40); add('L1.14.DPO_LAIN', '', '*', 25)
add('L1.13.TARIF_PPN', '', '*', .11); add('L1.13.PORSI_PPN_MASUKAN', '', '*', .95); add('L1.13.TARIF_PPH', '', '*', .22)
for t in T:
    add('L1.13.KOREKSI', '', t, 25000000); add('L1.13.PPH25', '', t, 900000000); add('L1.15.PDPT_BUNGA', '', t, 15000000)
add('L1.13.DIVIDEN', '', '2027-03', 8000000000)

# ---------------------------------------------------------------- lapis umum: aset tetap, sewa, pendanaan
for a, (tuj, umur, tgl, harga, akum, sisa) in AS.items():
    add('L1.11.TUJUAN', ix(a=a), '*', tuj); add('L1.11.UMUR', ix(a=a), '*', umur)
    if sisa: add('L1.11.NILAI_SISA', ix(a=a), '*', sisa)
    if tgl: add('L1.11.TGL', ix(a=a), '*', tgl); add('L1.11.HARGA_AWAL', ix(a=a), '*', harga); add('L1.11.AKUM_AWAL', ix(a=a), '*', akum)
NB = 'perkakas dan cetakan model baru'
add('L1.11.CAPEX', ix(a=NB), '2027-01', 4000000000); add('L1.11.CAPEX', ix(a=NB), '2027-02', 3000000000)
add('L1.11.BULAN_SIAP', ix(a=NB), '*', '2027-03')
add('L1.12.TUJUAN_SEWA', ix(l=SEWA), '*', 'PABRIK'); add('L1.12.MULAI_SEWA', ix(l=SEWA), '*', '2027-02')
add('L1.12.MASA_SEWA', ix(l=SEWA), '*', 36); add('L1.12.DISKONTO', ix(l=SEWA), '*', .11)
for t in ('2027-02', '2027-03'): add('L1.12.BAYAR_SEWA', ix(l=SEWA), t, 120000000)
add('L1.12.PREPAID_BAYAR', '', '2027-01', 1440000000); add('L1.12.MASA_MANFAAT', '', '*', 12)     # asuransi kendaraan dan gedung kantor
add('L1.12.JENIS', ix(f='kredit investasi'), '*', 'BERJANGKA'); add('L1.12.JENIS', ix(f='rekening koran'), '*', 'REVOLVER')
add('L1.12.BUNGA_PCT', ix(f='kredit investasi'), '*', .095); add('L1.12.BUNGA_PCT', ix(f='rekening koran'), '*', .115)
add('L1.12.CAIR', ix(f='kredit investasi'), '2027-01', 5000000000)
for t in T: add('L1.12.ANGSURAN', ix(f='kredit investasi'), t, 800000000)
add('L1.12.PLAFON', ix(f='rekening koran'), '*', 40000000000)
add('L1.12.KAS_MIN', '', '*', 10000000000)
W('isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ---------------------------------------------------------------- saldo awal 31 Des 2026 dan neraca saldo pembuka
SA = []
def sa(i, idx, v): SA.append([i, idx, num(v)])
KAS = 25000000000
sa('L1.15.KAS', '', KAS)
PIUT = {DLR: 62000000000, ARM: 13000000000}; CK = {DLR: .005, ARM: .01}
for c in C: sa('L1.14.PIUTANG', ix(c=c), PIUT[c]); sa('L1.14.CKPN_SALDO', ix(c=c), PIUT[c] * CK[c])
STOK_M = {LOK: (95, 16300000), KIT: (290, 132000000), SCB: (4000, 345000), CTB: (2000, 158000)}
USG_M = {LOK: .01, KIT: .005, SCB: .02}
for m, (q, h) in STOK_M.items():
    sa(E + 'STOK_UNIT', ix(m=m), q); sa(E + 'SALDO_BAHAN', ix(m=m), q * h)
    if m in USG_M: sa(E + 'CAD_USANG_BAHAN', ix(m=m), q * h * USG_M[m])
JADI = {UNIT: (100, 158000000, 2600000000), SC: (17000, 352000, 0)}      # unit, biaya per unit, saldo WIP
USG_J = {UNIT: .005, SC: .03}
for p, (q, h, w) in JADI.items():
    if w: sa(E + 'SALDO_WIP', ix(p=p), w)
    sa(E + 'STOK_JADI_UNIT', ix(p=p), q); sa(E + 'SALDO_JADI', ix(p=p), q * h); sa(E + 'CAD_USANG_JADI', ix(p=p), q * h * USG_J[p])
GAR = {UNIT: 4500000000, SC: 20000000}
for p, v in GAR.items(): sa(E + 'SALDO_GARANSI', ix(p=p), v)
LD, LR = {UNIT: 3300000000, SC: 250000000}, {UNIT: 110000000, SC: 75000000}
HAK = {UNIT: 100000000, SC: 45000000}
for p in P:
    sa(E + 'LIAB_DISKON', ix(p=p), LD[p]); sa(E + 'LIAB_RETUR', ix(p=p), LR[p]); sa(E + 'PIUTANG_BRUTO', ix(p=p), LD[p] + LR[p]); sa(E + 'ASET_HAK', ix(p=p), HAK[p])
UPB, PPB = 7600000000, 7800000000
sa(E + 'UTANG_PPNBM', ix(p=UNIT), UPB); sa(E + 'PIUTANG_PPNBM', ix(p=UNIT), PPB)
for a, (tuj, umur, tgl, harga, akum, sisa) in AS.items():
    sa('L1.11.HARGA', ix(a=a), harga); sa('L1.11.AKUM', ix(a=a), akum); sa('L1.11.ADP', ix(a=a), 0)
PINJ = 30000000000
sa('L1.12.PINJAMAN', ix(f='kredit investasi'), PINJ); sa('L1.12.PINJAMAN', ix(f='rekening koran'), 0)
sa('L1.12.ROU', ix(l=SEWA), 0); sa('L1.12.LIAB_SEWA', ix(l=SEWA), 0)
PRE, AKR = 400000000, 350000000
sa('L1.12.PREPAID_SALDO', '', PRE); sa('L1.12.AKRUAL', '', AKR); sa('L1.12.PROVISI', '', 0)
UB, UL = 60000000000, 3500000000
sa('L1.14.UTANG_BAHAN', '', UB); sa('L1.14.UTANG_LAIN', '', UL)
UT = {}
for k, (hc, gp, tj, lb) in SDM.items():
    bln = hc * (gp + tj)
    g_, b_, t_ = round(bln * 5 / 31, -5), round(bln * .1, -5), round(bln * 9 / 12, -5)
    sa('L1.9.UTANG_GAJI', ix(k=k), g_); sa('L1.9.UTANG_BPJS', ix(k=k), b_); sa('L1.9.UTANG_THR', ix(k=k), t_); sa('L1.9.UTANG_BONUS', ix(k=k), 0)
    UT[k] = (g_, b_, t_)
LIMB, PPN = 2500000000, 1800000000
sa('L1.9.LIAB_IMBALAN', '', LIMB); sa('L1.13.SALDO_PPN', '', PPN); sa('L1.13.UTANG_PPH', '', 0); sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', 0)
MODAL = 80000000000
sa('L1.13.MODAL', '', MODAL); sa('L1.13.AKUM_OCI', '', 0)
d = dict(KAS=KAS, PIUTANG=sum(PIUT.values()), CKPN=-sum(PIUT[c] * CK[c] for c in C), PREPAID=PRE,
         PERS_BAHAN=sum(q * h for q, h in STOK_M.values()), PERS_WIP=sum(w for _, _, w in JADI.values()), PERS_JADI=sum(q * h for q, h, _ in JADI.values()),
         PENYISIHAN_PERS=-(sum(STOK_M[m][0] * STOK_M[m][1] * USG_M[m] for m in USG_M) + sum(JADI[p][0] * JADI[p][1] * USG_J[p] for p in P)),
         K20_PIUTANG_BRUTO=sum(LD[p] + LR[p] for p in P), K20_ASET_HAK_KEMBALI=sum(HAK.values()), K20_PIUTANG_PPNBM=PPB,
         ASET_TETAP=sum(v[3] for v in AS.values()), AKUM=-sum(v[4] for v in AS.values()), UTANG_USAHA=-UB, UTANG_LAIN=-UL, AKRUAL=-AKR,
         UTANG_THR=-sum(v[2] for v in UT.values()), UTANG_GAJI=-sum(v[0] for v in UT.values()), UTANG_BPJS=-sum(v[1] for v in UT.values()),
         LIAB_IMBALAN=-LIMB, UTANG_PPN=-PPN, K18_PROVISI_GARANSI=-sum(GAR.values()), K20_LIAB_DISKON=-sum(LD.values()), K20_LIAB_RETUR=-sum(LR.values()),
         K20_UTANG_PPNBM=-UPB, UTANG_BANK=-PINJ, MODAL=-MODAL)
d = {k: F(str(v)) if isinstance(v, float) else F(v) for k, v in d.items()}
d['SALDO_LABA'] = -sum(d.values())                          # saldo laba sebagai penyeimbang neraca pembuka
sa('L1.13.SALDO_LABA', '', -d['SALDO_LABA'])
W('saldo_awal.csv', ['id', 'indeks', 'nilai'], SA)
W('tb_awal.csv', ['akun', 'nilai'], [[k, num(v)] for k, v in d.items()])
assert sum(d.values()) == 0
print('isian', len(IS), 'saldo awal', len(SA), 'saldo laba awal', num(-d['SALDO_LABA']))
