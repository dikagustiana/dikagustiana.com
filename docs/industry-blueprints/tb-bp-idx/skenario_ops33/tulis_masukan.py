"""Menulis masukan REKAAN OPS-33 (restoran dengan dapur sentral dan gudang bahan, TIGA ENGINE), tiga bulan BP Jan-Mar 2027.

  engine E1 (persediaan): gudang bahan - daging dan ayam beku, sayur dan buah segar, bahan kering dan bumbu (kg). Gudang tidak menjual
           ke luar; satu-satunya kanal adalah `dapur outlet` (transfer internal, PORSI_INTERNAL 1, harga transfer = biaya rata-rata gudang).
  engine E2 (BOM): dapur - menu makanan utama, menu minuman, camilan dan dessert (porsi); stasiun persiapan dapur sentral, masak dapur
           outlet, rakit dan kemas; bahan resep protein, sayur dan buah, bahan kering dan bumbu (dipasok gudang sendiri, INTERNAL),
           susu dan minuman dasar, kemasan (dibeli langsung dari luar, BELI). Kanal dine-in, take-away, delivery online.
  engine E5 (kapasitas): kursi dan meja - area duduk utama dan teras; cover dine-in, biaya layanan per cover, perlengkapan meja.
Aliran antar-engine: (1) PENJUALAN INTERNAL gudang ke dapur: kiriman gudang per produk = pembelian bahan dapur yang PRODUK_ASAL-nya
produk itu (peta bahan dapur -> produk gudang, isian lapis khusus `L3.OPS33.PRODUK_ASAL`; nama sengaja beda: protein <- daging dan ayam
beku, sayur dan buah <- sayur dan buah segar, bahan kering dan bumbu <- bahan kering dan bumbu); harga transfer bahan dapur = biaya per
unit gudang produk asalnya; dieliminasi sekali di lapis umum; (2) cover dine-in E5 x porsi per cover = volume dine-in menu E2;
(3) biaya bersama lapis umum dibagi PORSI_BERSAMA 60% dapur, 30% ruang makan, 10% gudang; (4) kanal dine-in dipakai E2 dan E5.
Isian ditulis pada lapis paling khusus (diperiksa di bawah). Paket ini TIDAK punya kunci hitung tangan; harapan aliran antar-engine
dihitung tangan di backtest/uji_ops33.py. Pakai: python3 -I tulis_masukan.py
"""
import csv, os
from fractions import Fraction as F

B = '/home/claude/backtest'
OUT = B + '/OPS-33'
MAS = OUT + '/masukan'
os.makedirs(MAS, exist_ok=True)
T = ['2027-01', '2027-02', '2027-03']
K3, E1, E2, E5 = 'L3.OPS33.', 'L2.E1.', 'L2.E2.', 'L2.E5.'

# ------------------------------------------------------------------ anggota
DAG, SAY, KER = 'daging dan ayam beku', 'sayur dan buah segar', 'bahan kering dan bumbu'          # produk gudang (E1)
P1 = [DAG, SAY, KER]
DAPUR = 'dapur outlet'
PS, PK = 'pemasok bahan segar', 'pemasok bahan kering'
TRM, SMP, KLR = 'terima dan periksa', 'simpan dan opname', 'keluarkan ke dapur'
S1 = [TRM, SMP, KLR]
MKN, MIN, CAM = 'menu makanan utama', 'menu minuman', 'camilan dan dessert'                       # menu (E2)
P2 = [MKN, MIN, CAM]
DIN, TAW, DLV = 'dine-in', 'take-away', 'delivery online'
C2 = [DIN, TAW, DLV]
PREP, MASAK, KEMAS = 'persiapan dapur sentral', 'masak dapur outlet', 'rakit dan kemas'
S2 = [PREP, MASAK, KEMAS]
PRO, SBU, BKB, SUS, KMS = 'protein', 'sayur dan buah', 'bahan kering dan bumbu', 'susu dan minuman dasar', 'kemasan'
M2 = [PRO, SBU, BKB, SUS, KMS]
ASAL = {PRO: 'INTERNAL', SBU: 'INTERNAL', BKB: 'INTERNAL', SUS: 'BELI', KMS: 'BELI'}
PETA = {PRO: DAG, SBU: SAY, BKB: KER}                                    # PRODUK_ASAL: bahan dapur -> produk gudang
GAS, LIS = 'gas dapur', 'listrik dapur'
UTM, TRS = 'area duduk utama', 'teras dan area luar'                     # zona kursi (E5)
T5 = [UTM, TRS]
PRL = 'perlengkapan meja dan kebersihan'
LRM = 'listrik ruang makan'
G1 = ['SDM tidak langsung', 'staf gudang', 'penyusutan gudang', 'listrik', 'air dan utilitas', 'pemeliharaan alat', 'pemeliharaan bangunan',
      'keamanan dan kebersihan', 'mutu dan opname', 'asuransi persediaan']                   # urutan SUSUN_g E1
G2 = ['SDM tidak langsung', 'staf dapur', 'penyusutan dapur', 'listrik dapur', 'air dan utilitas', 'pemeliharaan alat dapur',
      'pemeliharaan bangunan', 'rumah tangga dapur', 'mutu dan higiene', 'asuransi dapur']    # urutan SUSUN_g E2
G5 = ['SDM tidak langsung', 'staf ruang makan', 'penyusutan ruang makan', 'listrik ruang makan', 'air dan utilitas', 'pemeliharaan peralatan',
      'pemeliharaan bangunan', 'kebersihan dan keamanan', 'keselamatan dan mutu', 'asuransi ruang makan']   # urutan SUSUN_g E5
CL1 = [DIN, TAW, DLV, DAPUR]                                             # kanal lapis umum: kanal semua engine


def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)


def num(v):
    v = F(v)
    if v.denominator == 1: return str(v.numerator)
    return f"{float(v):.12f}".rstrip('0').rstrip('.')


def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())


rd = lambda f: list(csv.DictReader(open(f, encoding='utf-8')))

# ---------------------------------------------------------------- periode, anggota (PER LINGKUP)
W(MAS + '/periode.csv', ['periode', 'hari_kalender', 'status'], [[t, d, 'BP'] for t, d in zip(T, (31, 28, 31))])
ang = [['c', 'L1', c, ''] for c in CL1]
ang += [['p', 'E1', p, ''] for p in P1] + [['c', 'E1', DAPUR, '']] + [['r', 'E1', r, ''] for r in (PS, PK)]
ang += [['s', 'E1', s, 'L2.E1.BASIS_UPAH=BULANAN'] for s in S1] + [['g', 'E1', g, ''] for g in G1]
ang += [['p', 'E2', p, ''] for p in P2] + [['c', 'E2', c, ''] for c in C2] + [['s', 'E2', s, 'L2.E2.BASIS_UPAH=BULANAN'] for s in S2]
ang += [['m', 'E2', m, f'L3.OPS33.ASAL_BAHAN={ASAL[m]}'] for m in M2] + [['j', 'E2', j, ''] for j in (GAS, LIS)] + [['g', 'E2', g, ''] for g in G2]
ang += [['t', 'E5', t, 'L2.E5.BASIS_UPAH=BULANAN'] for t in T5] + [['c', 'E5', DIN, ''], ['m', 'E5', PRL, ''], ['j', 'E5', LRM, '']]
ang += [['g', 'E5', g, ''] for g in G5]
ang += [['k', 'L1', k, ''] for k in ('LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK', 'JUAL', 'UMUM')]
ang += [['u', 'L1', u, ''] for u in ('PABRIK', 'JUAL', 'UMUM')] + [['d', 'L1', 'keuangan dan umum', '']]
ASET = {  # tujuan, umur (bulan), nilai sisa, tgl perolehan, harga awal, akum awal
    'peralatan dapur sentral': ('PABRIK', 96, 60000000, '2023-01', 720000000, 360000000),
    'renovasi dan interior outlet': ('PABRIK', 60, None, '2024-07', 900000000, 450000000),
    'ruang dingin dan rak gudang': ('PABRIK', 96, 30000000, '2023-07', 360000000, 146250000),
    'oven kombinasi baru': ('PABRIK', 96, 20000000, None, None, None),
    'kendaraan belanja dan antar': ('JUAL', 96, 30000000, '2024-01', 240000000, 78750000),
    'peralatan kantor dan kasir': ('UMUM', 48, None, '2025-01', 96000000, 48000000)}
for a, (tj, *_) in ASET.items(): ang.append(['a', 'L1', a, f'L1.11.TUJUAN={tj}'])
SEWA = 'sewa ruko outlet kedua'
ang.append(['l', 'L1', SEWA, 'L1.12.TUJUAN_SEWA=PABRIK'])
ang += [['f', 'L1', 'kredit investasi', 'L1.12.JENIS=BERJANGKA'], ['f', 'L1', 'rekening koran', 'L1.12.JENIS=REVOLVER']]
W(MAS + '/anggota.csv', ['dimensi', 'lingkup', 'anggota', 'atribut'], ang)

# ---------------------------------------------------------------- isian
IS = []
def add(id_, idx, per, v): IS.append([id_, idx, per, v if isinstance(v, str) else num(v)])
def addb(id_, idx, vs):                         # isian per bulan; sama semua bulan -> '*'
    if len(set(vs)) == 1: add(id_, idx, '*', vs[0])
    else:
        for t, v in zip(T, vs):
            if v is not None: add(id_, idx, t, v)

# ================================================================ lapis umum
add('L1.1.STATUS', '', '*', 'BP')
addb('L1.1.HARI_LIBUR', '', (5, 4, 5)); addb('L1.1.INFLASI', '', (0.004, 0.006, 0.005)); add('L1.1.NAIK_UPAH', '', '2027-01', 0.05)
SDM = {'LANGSUNG': (58, 3900000, 400000), 'TIDAK_LANGSUNG': (6, 4200000, 400000), 'STAF_PABRIK': (4, 7000000, 1000000), 'JUAL': (3, 6000000, 1000000),
       'UMUM': (5, 8500000, 1500000)}
for k, (hc, gp, tj) in SDM.items():
    add('L1.9.HC_DASAR', ix(k=k), '*', hc); add('L1.9.GAJI_POKOK', ix(k=k), '*', gp); add('L1.9.TUNJANGAN', ix(k=k), '*', tj)
    add('L1.9.FAKTOR_THR', ix(k=k), '*', 1); add('L1.9.FAKTOR_BONUS', ix(k=k), '*', 1)
add('L1.9.LEMBUR_PCT', ix(k='LANGSUNG'), '*', 0.08)
add('L1.9.TARIF_JAM_HARIAN', '', '*', 22000)
for i_, v in (('BULAN_THR', 3), ('BULAN_BONUS', 12), ('TARIF_KES', 0.04), ('BATAS_KES', 12000000), ('TARIF_JHT', 0.037), ('TARIF_JKK', 0.0024),
              ('TARIF_JKM', 0.003), ('TARIF_JP', 0.02), ('BATAS_JP', 10000000), ('HARI_BAYAR_GAJI', 5), ('HARI_BAYAR_BPJS', 10)):
    add('L1.9.' + i_, '', '*', v)
addb('L1.9.IMBALAN_KERJA', '', (4000000, 4000000, 4000000)); add('L1.9.BAYAR_PESANGON', '', '2027-02', 6000000)
add('L1.12.HARI_AKRUAL', '', '*', 5)
D = 'keuangan dan umum'
for i_, v in (('SEWA_KANTOR_DASAR', 45000000), ('PROFESIONAL_DASAR', 9000000), ('ATK_DASAR', 1200000), ('UTIL_KANTOR_DASAR', 2500000),
              ('KOMUNIKASI_DASAR', 1800000), ('TI_DASAR', 3500000), ('BANK_DASAR', 900000)):
    add('L1.10.' + i_, ix(d=D), '*', v)
add('L1.8.PROMOSI_DASAR', '', '*', 30000000)                        # media sosial dan pemasaran digital
add('L1.8.LISTING', ix(c=DLV), '2027-02', 6000000)                  # biaya penempatan menu di aplikasi
for c, ck, dso in ((DIN, 0, 2), (TAW, 0, 1), (DLV, 0.005, 7)):      # kartu dan dompet digital cair 1-2 hari; platform 7 hari
    if ck: add('L1.14.CKPN_PCT', ix(c=c), '*', ck)
    add('L1.14.DSO', ix(c=c), '*', dso); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', 1)
add('L1.14.DPO_BAHAN', '', '*', 14); add('L1.14.DPO_LAIN', '', '*', 30)
for a, (tj, um, ns, tg, ha, ak) in ASET.items():
    add('L1.11.TUJUAN', ix(a=a), '*', tj); add('L1.11.UMUR', ix(a=a), '*', um)
    if ns: add('L1.11.NILAI_SISA', ix(a=a), '*', ns)
    if tg: add('L1.11.TGL', ix(a=a), '*', tg); add('L1.11.HARGA_AWAL', ix(a=a), '*', ha); add('L1.11.AKUM_AWAL', ix(a=a), '*', ak)
add('L1.11.CAPEX', ix(a='oven kombinasi baru'), '2027-02', 180000000); add('L1.11.BULAN_SIAP', ix(a='oven kombinasi baru'), '*', '2027-02')
add('L1.11.BULAN_LEPAS', ix(a='kendaraan belanja dan antar'), '*', '2027-03')
add('L1.11.HASIL_JUAL', ix(a='kendaraan belanja dan antar'), '2027-03', 150000000)
add('L1.12.TUJUAN_SEWA', ix(l=SEWA), '*', 'PABRIK'); add('L1.12.MULAI_SEWA', ix(l=SEWA), '*', '2027-03')
add('L1.12.MASA_SEWA', ix(l=SEWA), '*', 36); add('L1.12.DISKONTO', ix(l=SEWA), '*', 0.11)
add('L1.12.BAYAR_SEWA', ix(l=SEWA), '2027-03', 25000000)
add('L1.12.PREPAID_BAYAR', '', '2027-01', 18000000); add('L1.12.MASA_MANFAAT', '', '*', 12)   # asuransi tahunan
add('L1.12.JENIS', ix(f='kredit investasi'), '*', 'BERJANGKA'); add('L1.12.JENIS', ix(f='rekening koran'), '*', 'REVOLVER')
add('L1.12.BUNGA_PCT', ix(f='kredit investasi'), '*', 0.11); add('L1.12.BUNGA_PCT', ix(f='rekening koran'), '*', 0.13)
add('L1.12.CAIR', ix(f='kredit investasi'), '2027-02', 150000000)           # pembiayaan oven baru
addb('L1.12.ANGSURAN', ix(f='kredit investasi'), (20000000, 20000000, 22000000))
add('L1.12.PLAFON', ix(f='rekening koran'), '*', 400000000); add('L1.12.KAS_MIN', '', '*', 250000000)
add('L1.13.TARIF_PPN', '', '*', 0.11); add('L1.13.PORSI_PPN_MASUKAN', '', '*', 0.9); add('L1.13.TARIF_PPH', '', '*', 0.22)
add('L1.13.RUGI_FISKAL_AWAL', '', '*', 0)
for t, ptg in zip(T, (5000000, 4500000, 4000000)):
    add('L1.13.KOREKSI', '', t, 2500000); add('L1.13.PPH25', '', t, 12000000); add('L1.13.PAJAK_TANGGUHAN_SALDO', '', t, ptg)
add('L1.13.BAYAR_PPH29', '', '2027-03', 9000000); add('L1.13.DIVIDEN', '', '2027-03', 200000000)
addb('L1.15.PDPT_BUNGA', '', (300000, 300000, 300000)); add('L1.15.LAIN_LAIN', '', '2027-02', 1500000)

# ================================================================ ENGINE E5: kursi dan meja (ruang makan)
TX_DINE = {UTM: (3600, 3150, 3900), TRS: (1100, 1000, 1300)}            # transaksi dine-in per bulan
COVER_TX = {UTM: 2.5, TRS: 2}
for t in T5:
    addb(K3 + 'TRANSAKSI_DINE_IN', ix(t=t), TX_DINE[t]); add(K3 + 'COVER_PER_TX', ix(t=t), '*', COVER_TX[t])
for t, (kur, jb, jd, lay, pk, lu, jo, ja, kwh) in {UTM: (100, 12, F(3, 2), 5000, F(1, 2), 1.4, 0.1, 0.05, 0.15),
                                                   TRS: (40, 10, F(5, 4), 3000, F(1, 2), 1.6, 0.08, 0.03, 0.05)}.items():
    add(K3 + 'KURSI', ix(t=t), '*', kur); add(K3 + 'JAM_BUKA', ix(t=t), '*', jb); add(K3 + 'JAM_DUDUK', ix(t=t), '*', jd)
    add(K3 + 'BIAYA_LAYANAN_COVER', ix(t=t), '*', lay); add(K3 + 'PAKAI_PERLENGKAPAN', ix(t=t), '*', pk)
    add(E5 + 'LUAS_UNIT', ix(t=t), '*', lu); add(E5 + 'JAM_ORANG_UNIT', ix(t=t), '*', jo); add(E5 + 'JAM_ALAT_UNIT', ix(t=t), '*', ja)
    add(E5 + 'ENERGI_UNIT', ix(t=t, j=LRM), '*', kwh)
add(K3 + 'KURSI_TUTUP', ix(t=TRS), '2027-02', 10)                      # teras sebagian ditutup musim hujan
add(K3 + 'HARI_TUTUP_OUTLET', ix(t=UTM), '2027-03', 1); add(K3 + 'HARI_TUTUP_OUTLET', ix(t=TRS), '2027-03', 1)   # libur hari raya
add(K3 + 'HARGA_PERLENGKAPAN', '', '*', 1200)
add(E5 + 'DIO_BAHAN', ix(m=PRL), '*', 10)
add(E5 + 'HARGA_ENERGI', ix(j=LRM), '*', 1500)
add(E5 + 'JAM_ORANG_HARI', '', '*', 8)
for i_, v in (('LISTRIK_RUANG_MAKAN', 9000000), ('AIR_RUANG_MAKAN', 2500000), ('PEML_RUANG_MAKAN', 3000000), ('KEBERSIHAN_RUANG', 4000000)):
    add(K3 + i_, '', '*', v)
add(E5 + 'POOL_PEML_ALAT_DASAR', '', '*', 1500000); add(E5 + 'POOL_MUTU_DASAR', '', '*', 1000000); add(E5 + 'POOL_ASURANSI_DASAR', '', '*', 1200000)
for g, v in {'listrik ruang makan': 0.4, 'air dan utilitas': 0.3}.items(): add(E5 + 'POOL_VAR_PCT', ix(g=g), '*', v)
add(K3 + 'OKUPANSI_NORMAL_KURSI', '', '*', 0.35)
add(K3 + 'PORSI_BERSAMA_RUANG_MAKAN', '', '*', 0.3)

# ================================================================ ENGINE E2: dapur dan menu
PORSI_COVER = {MKN: F(9, 10), MIN: F(11, 10), CAM: F(2, 5)}
TX_TA, TX_DLV = (2400, 2100, 2600), (3000, 2700, 3300)
PORSI_TA = {MKN: F(6, 5), MIN: F(4, 5), CAM: F(3, 10)}
PORSI_DLV = {MKN: F(3, 2), MIN: 1, CAM: F(2, 5)}
for p in P2:
    add(K3 + 'PORSI_PER_COVER', ix(p=p), '*', PORSI_COVER[p]); add(K3 + 'PORSI_TX_TA', ix(p=p), '*', PORSI_TA[p])
    add(K3 + 'PORSI_TX_DLV', ix(p=p), '*', PORSI_DLV[p])
addb(K3 + 'TRANSAKSI_TAKE_AWAY', '', TX_TA); addb(K3 + 'TRANSAKSI_DELIVERY', '', TX_DLV)
HARGA_MENU = {MKN: (45000, 45000, 50000), MIN: (20000, 20000, 23000), CAM: (25000, 25000, 28000)}
for p in P2:
    for c, h in zip(C2, HARGA_MENU[p]): add(K3 + 'HARGA_MENU', ix(p=p, c=c), '*', h)
    add(K3 + 'DISKON_PROMO_PCT', ix(p=p, c=DLV), '*', 0.1); add(K3 + 'VOID_PCT', ix(p=p, c=DIN), '*', 0.005)
add(K3 + 'KOMISI_PLATFORM_PCT', '', '*', 0.2)
GRAM = {(MKN, PRO): F(3, 20), (MKN, SBU): F(2, 25), (MKN, BKB): F(3, 100), (MKN, KMS): F(1, 2),
        (MIN, SUS): F(3, 25), (MIN, BKB): F(1, 50), (MIN, KMS): F(2, 5),
        (CAM, BKB): F(3, 50), (CAM, SUS): F(3, 100), (CAM, SBU): F(1, 20), (CAM, KMS): F(1, 2)}   # kg (liter, buah) per porsi masuk
for (p, m), v in GRAM.items(): add(K3 + 'GRAMASI', ix(p=p, m=m), '*', v)
LOSS = {MKN: F(1, 20), CAM: F(1, 50)}                                  # susut persiapan (trim, tulang, kulit)
for p, v in LOSS.items(): add(K3 + 'LOSS_PREP_PCT', ix(p=p), '*', v)
OVERPORSI = {PRO: F(1, 50), SBU: F(1, 25)}
for m, v in OVERPORSI.items(): add(K3 + 'OVERPORSI_PCT', ix(m=m), '*', v)
for m in M2: add(K3 + 'ASAL_BAHAN', ix(m=m), '*', ASAL[m])
for m, p in PETA.items(): add(K3 + 'PRODUK_ASAL', ix(m=m), '*', p)
HARGA_LUAR = {SUS: (22000, 22000, 23000), KMS: (1500, 1500, 1500)}       # bahan BELI: harga beli langsung dari luar
for m, v in HARGA_LUAR.items(): addb(E2 + 'HARGA_LOKAL', ix(m=m), v)
DIO2 = {PRO: 2, SBU: 1, BKB: 4, SUS: 3, KMS: 10}
for m, v in DIO2.items(): add(E2 + 'DIO_BAHAN', ix(m=m), '*', v)
for s, (kap, li, js, sh, hn, kr) in {PREP: (180, 2, 8, 2, 0.05, 3), MASAK: (90, 4, 8, 2, 0.05, 2), KEMAS: (200, 2, 8, 2, 0, 2)}.items():
    add(K3 + 'KAP_PREP_JAM', ix(s=s), '*', kap); add(K3 + 'LINI_STASIUN', ix(s=s), '*', li); add(K3 + 'JAM_SHIFT_DAPUR', ix(s=s), '*', js)
    add(K3 + 'SHIFT_DAPUR', ix(s=s), '*', sh)
    if hn: add(K3 + 'HENTI_STASIUN', ix(s=s), '*', hn)
    add(K3 + 'KRU_PER_LINI', ix(s=s), '*', kr)
JKP = {(MKN, PREP): 0.04, (MKN, MASAK): 0.08, (MKN, KEMAS): 0.02, (MIN, PREP): 0.01, (MIN, MASAK): 0.03, (MIN, KEMAS): 0.01,
       (CAM, PREP): 0.03, (CAM, MASAK): 0.04, (CAM, KEMAS): 0.02}        # jam kru per porsi
JMS = {(MKN, PREP): 0.01, (MKN, MASAK): 0.03, (MIN, MASAK): 0.01, (CAM, PREP): 0.01, (CAM, MASAK): 0.02}   # jam alat per porsi
for (p, s), v in JKP.items(): add(K3 + 'JAM_KRU_PORSI', ix(p=p, s=s), '*', v)
for (p, s), v in JMS.items(): add(E2 + 'JAM_MESIN_UNIT', ix(p=p, s=s), '*', v)
EN = {(MKN, MASAK, GAS): 0.06, (MKN, MASAK, LIS): 0.1, (MIN, MASAK, LIS): 0.05, (CAM, MASAK, GAS): 0.03, (CAM, MASAK, LIS): 0.08,
      (MKN, PREP, LIS): 0.03, (CAM, PREP, LIS): 0.02}
for (p, s, j), v in EN.items(): add(K3 + 'ENERGI_PORSI', ix(p=p, s=s, j=j), '*', v)
add(K3 + 'HARGA_ENERGI_DAPUR', ix(j=GAS), '*', 19000); add(K3 + 'HARGA_ENERGI_DAPUR', ix(j=LIS), '*', 1500)
for p, v in {MKN: 1.2, MIN: 0.4, CAM: 0.8}.items(): add(E2 + 'LUAS_PRODUK', ix(p=p), '*', v)
add(K3 + 'PEML_ALAT_DAPUR', '', '*', 3500000); add(K3 + 'MUTU_HIGIENE', '', '*', 2500000); add(K3 + 'AIR_DAPUR', '', '*', 4000000)
add(E2 + 'POOL_LISTRIK_DASAR', '', '*', 7000000); add(E2 + 'POOL_PEML_BANG_DASAR', '', '*', 2000000); add(E2 + 'POOL_RT_PABRIK_DASAR', '', '*', 1500000)
add(E2 + 'POOL_ASURANSI_PABRIK_DASAR', '', '*', 1000000)
for g, v in {'listrik dapur': 0.5, 'air dan utilitas': 0.4, 'pemeliharaan alat dapur': 0.3}.items(): add(E2 + 'POOL_VAR_PCT', ix(g=g), '*', v)
add(K3 + 'UTIL_NORMAL_DAPUR', '', '*', 0.6)
add(K3 + 'PORSI_BERSAMA_DAPUR', '', '*', 0.6)

# ================================================================ ENGINE E1: gudang bahan
HB = {DAG: (85000, 85000, 88000), SAY: (18000, 20000, 18000), KER: (32000, 32000, 32000)}   # harga beli per kg
POL = {DAG: (3, 4, 2, F(1, 100), 0, F(1, 200), PS), SAY: (1, 2, 1, F(1, 20), F(1, 50), F(1, 50), PS), KER: (5, 7, 3, F(1, 200), 0, 0, PK)}
for p in P1:
    lt, sk, pg, su, ha, tt, r = POL[p]
    addb(K3 + 'HARGA_BELI_KG', ix(p=p), HB[p])
    add(K3 + 'LEAD_TIME_BAHAN', ix(p=p), '*', lt); add(K3 + 'SIKLUS_PESAN_BAHAN', ix(p=p), '*', sk); add(K3 + 'HARI_PAR_LEVEL', ix(p=p), '*', pg)
    add(K3 + 'WASTE_PCT', ix(p=p), '*', su)
    if ha: add(K3 + 'HAPUS_UMUR_PCT', ix(p=p), '*', ha)
    if tt: add(K3 + 'TOLAK_TERIMA_PCT', ix(p=p), '*', tt)
    add(K3 + 'PORSI_PEMASOK', ix(p=p, r=r), '*', 1)
    add(K3 + 'PEMENUHAN_DAPUR', ix(p=p), '*', 1)
    add(E1 + 'RUANG_UNIT', ix(p=p), '*', {DAG: 0.004, SAY: 0.006, KER: 0.003}[p]); add(E1 + 'LUAS_PRODUK', ix(p=p), '*', {DAG: 30, SAY: 15, KER: 25}[p])
    for s, (jm, jo) in {TRM: (0.002, 0.004), SMP: (0.001, 0.002), KLR: (0.002, 0.003)}.items():
        add(E1 + 'JAM_MESIN_UNIT', ix(p=p, s=s), '*', jm); add(E1 + 'JAM_ORANG_UNIT', ix(p=p, s=s), '*', jo)
add(K3 + 'PORSI_TRANSFER_DAPUR', '', '*', 1)
for s, (li, kj, js, sh, bm, bk, op) in {TRM: (1, 150, 8, 1, 1, 0, 2), SMP: (1, 400, 8, 1, 0.5, 0.5, 1), KLR: (1, 200, 8, 1, 0, 1, 2)}.items():
    add(E1 + 'LINI', ix(s=s), '*', li); add(E1 + 'KAP_JAM', ix(s=s), '*', kj); add(E1 + 'JAM_SHIFT', ix(s=s), '*', js); add(E1 + 'SHIFT', ix(s=s), '*', sh)
    if bm: add(E1 + 'BOBOT_MASUK', ix(s=s), '*', bm)
    if bk: add(E1 + 'BOBOT_KELUAR', ix(s=s), '*', bk)
    add(E1 + 'ORANG_PER_LINI', ix(s=s), '*', op)
add(E1 + 'KAP_RUANG', '', '*', 60)                                     # m3 ruang dingin dan rak
for i_, v in (('LISTRIK_RUANG_DINGIN', 6000000), ('PEML_PENDINGIN', 1500000), ('KEAMANAN_GUDANG', 1000000), ('MUTU_OPNAME', 800000),
              ('ASURANSI_STOK', 600000)):
    add(K3 + i_, '', '*', v)
add(E1 + 'POOL_AIR_DASAR', '', '*', 500000); add(E1 + 'POOL_PEML_BANG_DASAR', '', '*', 700000)
add(E1 + 'POOL_VAR_PCT', ix(g='listrik'), '*', 0.3)
add(K3 + 'UTIL_NORMAL_GUDANG', '', '*', 0.25)
add(K3 + 'PORSI_BERSAMA_GUDANG', '', '*', 0.1)
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ---------------------------------------------------------------- saldo awal dan neraca saldo pembuka
SA = []
def sa(id_, idx, v): SA.append([id_, idx, num(v)])
sa('L1.15.KAS', '', 650000000)
for c, p in ((DIN, 18000000), (TAW, 4000000), (DLV, 95000000)): sa('L1.14.PIUTANG', ix(c=c), p)
sa('L1.14.CKPN_SALDO', ix(c=DLV), 475000)
STOK1 = {DAG: (380, 84000), SAY: (120, 17500), KER: (900, 31000)}       # stok gudang pembuka kg, biaya per kg
for p, (u, h) in STOK1.items():
    sa(E1 + 'STOK_UNIT', ix(p=p), u); sa(E1 + 'SALDO_DAGANG', ix(p=p), u * h); sa(E1 + 'PENYISIHAN_SALDO', ix(p=p), 0)
sa(E1 + 'SALDO_PEMBIAYAAN', '', 0)
STOK2 = {PRO: (90, 84000), SBU: (30, 17500), BKB: (60, 31000), SUS: (110, 22000), KMS: (9000, 1500)}   # stok dapur pembuka
for m, (u, h) in STOK2.items(): sa(E2 + 'STOK_UNIT', ix(m=m), u); sa(E2 + 'SALDO_BAHAN', ix(m=m), u * h)
for p in P2: sa(E2 + 'SALDO_WIP', ix(p=p), 0); sa(E2 + 'STOK_JADI_UNIT', ix(p=p), 0); sa(E2 + 'SALDO_JADI', ix(p=p), 0)
sa(E5 + 'STOK_UNIT', ix(m=PRL), 2200); sa(E5 + 'SALDO_BAHAN', ix(m=PRL), 2200 * 1200)
for a, (tj, um, ns, tg, ha, akm) in ASET.items():
    sa('L1.11.HARGA', ix(a=a), ha or 0); sa('L1.11.AKUM', ix(a=a), akm or 0); sa('L1.11.ADP', ix(a=a), 0)
sa('L1.12.PINJAMAN', ix(f='kredit investasi'), 600000000); sa('L1.12.PINJAMAN', ix(f='rekening koran'), 0)
sa('L1.12.ROU', ix(l=SEWA), 0); sa('L1.12.LIAB_SEWA', ix(l=SEWA), 0)
sa('L1.12.PREPAID_SALDO', '', 3000000); sa('L1.12.AKRUAL', '', 28000000); sa('L1.12.PROVISI', '', 0)
sa('L1.14.UTANG_BAHAN', '', 98000000); sa('L1.14.UTANG_LAIN', '', 46000000)
for k, (hc, gp, tj) in SDM.items():
    du = gp + tj
    sa('L1.9.UTANG_GAJI', ix(k=k), round(hc * du * F(4, 31))); sa('L1.9.UTANG_BPJS', ix(k=k), round(hc * du * F(11, 100) * F(12, 31)))
    sa('L1.9.UTANG_THR', ix(k=k), round(hc * du * F(9, 12))); sa('L1.9.UTANG_BONUS', ix(k=k), 0)
sa('L1.9.LIAB_IMBALAN', '', 160000000)
sa('L1.13.SALDO_PPN', '', 21000000); sa('L1.13.UTANG_PPH', '', 9000000); sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', 5000000)
sa('L1.13.MODAL', '', 700000000); sa('L1.13.AKUM_OCI', '', 0)
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', E1 + 'SALDO_DAGANG': 'PERS_DAGANG',
         E1 + 'PENYISIHAN_SALDO': 'PENYISIHAN_PERS', E1 + 'SALDO_PEMBIAYAAN': 'UTANG_PEMBIAYAAN', E2 + 'SALDO_BAHAN': 'PERS_BAHAN',
         E2 + 'SALDO_WIP': 'PERS_WIP', E2 + 'SALDO_JADI': 'PERS_JADI', E5 + 'SALDO_BAHAN': 'PERS_BAHAN',
         'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L1.11.ADP': 'ADP', 'L1.12.PINJAMAN': 'UTANG_BANK', 'L1.12.PREPAID_SALDO': 'PREPAID',
         'L1.12.AKRUAL': 'AKRUAL', 'L1.12.PROVISI': 'PROVISI', 'L1.12.ROU': 'ROU', 'L1.12.LIAB_SEWA': 'LIAB_SEWA', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA',
         'L1.14.UTANG_LAIN': 'UTANG_LAIN', 'L1.9.UTANG_GAJI': 'UTANG_GAJI', 'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR',
         'L1.9.UTANG_BONUS': 'UTANG_BONUS', 'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN', 'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.UTANG_PPH': 'UTANG_PPH',
         'L1.13.PAJAK_TANGGUHAN_SALDO': 'ASET_PAJAK_TANGGUHAN', 'L1.13.MODAL': 'MODAL', 'L1.13.AKUM_OCI': 'AKUM_OCI', 'L1.13.SALDO_LABA': 'SALDO_LABA'}
KUANT = {E1 + 'STOK_UNIT', E2 + 'STOK_UNIT', E2 + 'STOK_JADI_UNIT', E5 + 'STOK_UNIT'}
KREDIT = {'CKPN', 'AKUM', 'UTANG_BANK', 'AKRUAL', 'PROVISI', 'LIAB_SEWA', 'UTANG_USAHA', 'UTANG_LAIN', 'UM_JUAL', 'UTANG_GAJI', 'UTANG_BPJS',
          'UTANG_THR', 'UTANG_BONUS', 'LIAB_IMBALAN', 'UTANG_PPN', 'UTANG_PPH', 'MODAL', 'AKUM_OCI', 'SALDO_LABA', 'PENYISIHAN_PERS', 'UTANG_PEMBIAYAAN'}
TB = {}
for id_, idx, v in SA:
    if id_ in KUANT: continue
    a = mapsa[id_]; TB[a] = TB.get(a, F(0)) + (-F(v) if a in KREDIT else F(v))
laba = sum(TB.values())                             # saldo laba pembuka = penyeimbang (kredit)
assert laba > 0, laba
sa('L1.13.SALDO_LABA', '', laba); TB['SALDO_LABA'] = -laba
W(MAS + '/saldo_awal.csv', ['id', 'indeks', 'nilai'], SA)
TB0 = [(a, v) for a, v in TB.items() if v != 0]
assert sum(v for _, v in TB0) == 0
W(MAS + '/tb_awal.csv', ['akun', 'nilai'], [[a, num(v)] for a, v in TB0])

# ---------------------------------------------------------------- pemeriksaan berkas
di = {r['id']: r for r in rd(OUT + '/DAFTAR-INPUT.csv')}
reg = {}
for f in os.listdir(OUT + '/paket'):
    if f.startswith('registry'): reg.update({r['id']: r for r in rd(OUT + '/paket/' + f)})
diisi_l3 = {}                                       # sel engine -> anggota tetap pada selektor masuk_ke (kosong = semua sel)
for r in reg.values():
    if r['lapis'] == '3' and r['masuk_ke'] and r['tipe'] != 'DIMENSI':
        tuju, _, sel = r['masuk_ke'].partition('[')
        if ':' in sel: continue                     # pengisi bersaringan atribut (HARGA_LOKAL bahan INTERNAL): dicek terpisah di bawah
        diisi_l3.setdefault(tuju, []).append({kv.split('=')[0]: kv.split('=')[1] for kv in sel.rstrip(']').split(',') if '=' in kv})
angset = {(a[0], a[1], a[2]) for a in ang}
for id_, idx, per, v in IS:
    assert id_ in di and di[id_]['tipe'] in ('ASUMSI', 'AKTUAL'), id_
    sel_isi = dict(kv.split('=', 1) for kv in idx.split('|')) if idx else {}
    assert not any(all(sel_isi.get(d) == a for d, a in tetap.items()) for tetap in diisi_l3.get(id_, [])), ('sel engine diisi lapis khusus', id_, idx)
    assert not (id_ == E2 + 'HARGA_LOKAL' and ASAL.get(sel_isi.get('m')) == 'INTERNAL'), ('harga bahan INTERNAL diisi harga transfer', idx)
    assert not id_.startswith('L1.17.') and id_ != 'L1.9.HC_KHUSUS', id_
    dims = [d for d in di[id_]['dimensi'].split(',') if d and d != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
    assert per == '*' or per in T
    for kv in (idx.split('|') if idx else []):
        d, a = kv.split('=', 1)
        assert any(x[0] == d and x[2] == a for x in angset), (id_, kv)
assert len({(a, b, c) for a, b, c, _ in IS}) == len(IS), [x for x in IS if sum(1 for y in IS if y[:3] == x[:3]) > 1][:5]
for m, p in PETA.items(): assert ASAL[m] == 'INTERNAL' and ('p', 'E1', p) in angset   # peta hanya untuk bahan INTERNAL, ke produk gudang yang ada
akun_ok = {r['kunci'] for r in rd(OUT + '/AKUN-TB.csv')}
for a, _ in TB0: assert a in akun_ok, a
ps = {r['id'] for r in rd(OUT + '/POS-SALDO.csv')}
for id_, idx, _ in SA: assert id_ in ps, id_
l3_asumsi = [i for i, r in reg.items() if r['lapis'] == '3' and r['tipe'] == 'ASUMSI']
terisi = {r[0] for r in IS}
print('isian', len(IS), '| saldo_awal', len(SA), '| tb_awal', len(TB0), 'jumlah', sum(v for _, v in TB0), '| saldo laba pembuka', num(laba))
print('ASUMSI lapis khusus diisi', len([i for i in l3_asumsi if i in terisi]), 'dari', len(l3_asumsi), '| tidak diisi:', [i for i in l3_asumsi if i not in terisi])
