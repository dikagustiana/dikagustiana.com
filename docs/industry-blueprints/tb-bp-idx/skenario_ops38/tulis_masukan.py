"""Menulis masukan REKAAN OPS-38 (pelayaran barang: tug dan tongkang, kapal kontainer, kapal kargo umum), tiga bulan BP Jan-Mar 2027.

Lapis umum berangkat dari masukan OPS-41 (engine sama, E6): baris tanpa kanal disalin, nama aset disesuaikan, besaran SDM,
aset, piutang, pajak, dan dividen ditulis ulang sesuai skala pelayaran. Isian engine dan lapis khusus ditulis baru.
Isian ditulis pada lapis paling khusus: sel engine yang diisi lapis 3 lewat masuk_ke tidak diisi langsung (diperiksa di bawah).
Pakai: python3 -I tulis_masukan.py
"""
import csv, os
from fractions import Fraction as F

B = '/home/claude/backtest'
SUMBER = B + '/OPS-41/masukan'
OUT = B + '/OPS-38'
MAS = OUT + '/masukan'
os.makedirs(MAS, exist_ok=True)
T = ['2027-01', '2027-02', '2027-03']
K3, E = 'L3.OPS38.', 'L2.E6.'

TT, KK, KU = 'tug dan tongkang', 'kapal kontainer', 'kapal kargo umum'
V = [TT, KK, KU]
KA, SB, VS = 'kontrak angkut per ton', 'sewa berjangka per hari', 'voyage spot'
C = [KA, SB, VS]
BUN, PEL = 'bunker', 'pelumas'
M = {BUN: 'BBM', PEL: 'PERAWATAN'}


def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)


def num(v):
    v = F(v)
    if v.denominator == 1: return str(v.numerator)
    return f"{float(v):.12f}".rstrip('0').rstrip('.')


def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())


rd = lambda f: list(csv.DictReader(open(f, encoding='utf-8')))
ang41 = rd(SUMBER + '/anggota.csv'); is41 = rd(SUMBER + '/isian.csv')

# ---------------------------------------------------------------- periode, anggota
W(MAS + '/periode.csv', ['periode', 'hari_kalender', 'status'], [[t, d, 'BP'] for t, d in zip(T, (31, 28, 31))])
ang = [['v', 'E6', v, ''] for v in V] + [['c', 'E6', c, ''] for c in C] + [['m', 'E6', m, f'{K3}KELOMPOK_INPUT={k}'] for m, k in M.items()]
ASET = {  # tujuan, umur (bulan), nilai sisa, tgl perolehan, harga awal, akum awal (garis lurus sampai Des 2026)
    'armada lama tug dan tongkang': ('PABRIK', 180, 25600000000, '2020-01', 256000000000, 107520000000),
    'armada lama kapal kontainer': ('PABRIK', 240, 22000000000, '2019-01', 220000000000, 79200000000),
    'armada lama kapal kargo umum': ('PABRIK', 240, 18000000000, '2017-01', 180000000000, 81000000000),
    'peralatan bengkel baru': ('PABRIK', 60, 50000000, None, None, None),
    'kendaraan pemasaran': ('JUAL', 96, 48000000, '2023-01', 240000000, 96000000),
    'peralatan kantor': ('UMUM', 36, None, '2025-07', 36000000, 18000000)}
for a in ang41:                                    # pool, SDM, pendanaan, sewa dari OPS-41; aset ditulis ulang
    if a['lingkup'] == 'E6' and a['dimensi'] in 'vcm': continue
    if a['dimensi'] == 'a': continue
    ang.append([a['dimensi'], a['lingkup'], a['anggota'], a['atribut']])
for a, (tj, *_) in ASET.items(): ang.append(['a', 'L1', a, f'L1.11.TUJUAN={tj}'])
W(MAS + '/anggota.csv', ['dimensi', 'lingkup', 'anggota', 'atribut'], ang)

# ---------------------------------------------------------------- isian
IS = []
def add(id_, idx, per, v): IS.append([id_, idx, per, v if isinstance(v, str) else num(v)])
def addb(id_, idx, vs):                         # isian per bulan; sama semua bulan -> '*'
    if len(set(vs)) == 1: add(id_, idx, '*', vs[0])
    else:
        for t, v in zip(T, vs):
            if v is not None: add(id_, idx, t, v)

# lapis umum: salin OPS-41 kecuali baris yang ditulis ulang di bawah (berkanal, berskala, register aset)
TULIS_ULANG = ('L1.8.', 'L1.14.', 'L1.11.', 'L1.13.PORSI_KENA_PPN', 'L1.13.PPH25', 'L1.13.DIVIDEN', 'L1.13.BAYAR_PPH29', 'L1.13.SETOR_MODAL',
               'L1.13.PAJAK_TANGGUHAN_SALDO', 'L1.9.HC_DASAR', 'L1.9.GAJI_POKOK', 'L1.9.TUNJANGAN', 'L1.9.TARIF_JAM_HARIAN', 'L1.12.CAIR',
               'L1.12.ANGSURAN', 'L1.12.PLAFON', 'L1.12.KAS_MIN')
for r in is41:
    if not r['id'].startswith('L1.') or r['id'].startswith(TULIS_ULANG): continue
    add(r['id'], r['indeks'], r['periode'], r['nilai'])
SDM = {'LANGSUNG': (210, 9500000, 3000000), 'TIDAK_LANGSUNG': (20, 6000000, 1000000), 'STAF_PABRIK': (15, 12000000, 2500000), 'JUAL': (10, 9000000, 1500000),
       'UMUM': (20, 11000000, 2500000)}
for k, (hc, gp, tj) in SDM.items():
    add('L1.9.HC_DASAR', ix(k=k), '*', hc); add('L1.9.GAJI_POKOK', ix(k=k), '*', gp); add('L1.9.TUNJANGAN', ix(k=k), '*', tj)
add('L1.9.TARIF_JAM_HARIAN', '', '*', 30000)        # buruh lashing dan bongkar harian per jam
# beban penjualan: komisi broker voyage spot, promosi, tanpa ongkos kirim
add('L1.8.KOMISI_PCT', ix(c=VS), '*', 0.0125)
add('L1.8.PROMOSI_DASAR', '', '*', 50000000)
add('L1.8.LISTING', ix(c=VS), '2027-02', 75000000)
for c, ck, dso, ppn in ((KA, 0.01, 30, 1), (SB, 0.005, 15, 1), (VS, 0.015, 21, 1)):
    add('L1.14.CKPN_PCT', ix(c=c), '*', ck); add('L1.14.DSO', ix(c=c), '*', dso); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', ppn)
add('L1.14.DPO_BAHAN', '', '*', 14); add('L1.14.DPO_LAIN', '', '*', 21)
addb('L1.14.UM_PELANGGAN', ix(c=SB), (6000000000, 6000000000, 6500000000))       # hire sewa berjangka dibayar di muka
addb('L1.14.UM_PEMASOK', '', (1500000000, 1500000000, 1200000000))               # deposit bunker
for a, (tj, um, ns, tg, ha, ak) in ASET.items():
    add('L1.11.TUJUAN', ix(a=a), '*', tj); add('L1.11.UMUR', ix(a=a), '*', um)
    if ns: add('L1.11.NILAI_SISA', ix(a=a), '*', ns)
    if tg: add('L1.11.TGL', ix(a=a), '*', tg); add('L1.11.HARGA_AWAL', ix(a=a), '*', ha); add('L1.11.AKUM_AWAL', ix(a=a), '*', ak)
add('L1.11.CAPEX', ix(a='peralatan bengkel baru'), '2027-01', 900000000); add('L1.11.CAPEX', ix(a='peralatan bengkel baru'), '2027-02', 600000000)
add('L1.11.BULAN_SIAP', ix(a='peralatan bengkel baru'), '*', '2027-02')
add('L1.11.BULAN_LEPAS', ix(a='kendaraan pemasaran'), '*', '2027-03'); add('L1.11.HASIL_JUAL', ix(a='kendaraan pemasaran'), '2027-03', 150000000)
add('L1.12.CAIR', ix(f='kredit investasi'), '2027-02', 25000000000)      # pembiayaan satu set tug dan tongkang baru
for t, v in zip(T, (2500000000, 2500000000, 2700000000)): add('L1.12.ANGSURAN', ix(f='kredit investasi'), t, v)
add('L1.12.PLAFON', ix(f='rekening koran'), '*', 30000000000); add('L1.12.KAS_MIN', '', '*', 15000000000)
for t, ptg in zip(T, (180000000, 150000000, 120000000)):
    add('L1.13.PPH25', '', t, 1200000000); add('L1.13.PAJAK_TANGGUHAN_SALDO', '', t, ptg)
add('L1.13.BAYAR_PPH29', '', '2027-03', 2000000000)
add('L1.13.DIVIDEN', '', '2027-03', 12000000000)

# ---- engine: hanya sel yang TIDAK diisi lapis khusus
add(E + 'HC_HARIAN', '', '*', 8)                              # buruh lashing harian
add(E + 'HARGA_UNIT', ix(v=TT), '*', 34000000000); add(E + 'UMUR_UNIT', ix(v=TT), '*', 180)
add(E + 'UNIT_SISA_UMUR', ix(v=TT), '*', 110)                 # dua set tug dan tongkang kelolaan dari tahun lalu
add(E + 'UNIT_LEPAS_KELOLA', ix(v=TT), '2027-03', 1)
add(E + 'HASIL_LEPAS_UNIT', ix(v=TT), '*', 22800000000)
for v, s in ((TT, 18), (KK, 20), (KU, 12)): add(E + 'DOCKING_SISA_UMUR', ix(v=v), '*', s)
add(E + 'SERVIS_KM', ix(v=KU), '*', 1500000)                  # per hari layar: perawatan mesin induk kargo umum
add(E + 'DARURAT', ix(v=TT), '2027-02', 1500000000); add(E + 'DARURAT', ix(v=KU), '2027-03', 600000000)
add(E + 'KLAIM_PULIH_PCT', ix(v=TT), '*', 0.7); add(E + 'KLAIM_PULIH_PCT', ix(v=KU), '*', 0.5)
add(E + 'HARI_KLAIM', '', '*', 60)
add(E + 'DISKON_PCT', ix(v=TT, c=KA), '*', 0.02)              # rabat volume kontrak batu bara
add(E + 'SUBKON_PCT', ix(v=KU, c=VS), '*', 0.25); add(E + 'TARIF_VENDOR', ix(v=KU, c=VS), '*', 1000000000)   # kapal carteran masuk untuk spot
add(E + 'UJ_LAYANAN', ix(v=TT, c=KA), '*', 8000000); add(E + 'UJ_LAYANAN', ix(v=TT, c=VS), '*', 9000000)
add(E + 'UJ_LAYANAN', ix(v=KU, c=KA), '*', 12000000); add(E + 'UJ_LAYANAN', ix(v=KU, c=VS), '*', 14000000)
add(E + 'HARI_KASBON', '', '*', 7)
add(E + 'TARIF_TANGANI', ix(v=KU, c=VS), '*', 25000)          # stevedoring liner term per ton
addb(E + 'BEBAN_JUAL_LAIN', ix(c=VS), (150000000, 90000000, 160000000))           # langganan bursa muatan
add(E + 'JAM_ORANG_LAYANAN', ix(v=KU, c=VS), '*', 40); add(E + 'PREMI_LAYANAN', ix(v=TT, c=KA), '*', 3000000)
for v, s in ((TT, 40), (KK, 120), (KU, 80)): add(E + 'STANDAR', ix(v=v, m=PEL), '*', s)             # liter pelumas per hari layar
add(E + 'SELISIH_PAKAI', ix(m=BUN), '*', 0.02); add(E + 'SELISIH_PAKAI', ix(m=PEL), '*', 0.03)
addb(E + 'HARGA_LOKAL', ix(m=PEL), (45000, 45000, 46000))
add(E + 'PORSI_ENERGI', ix(m=BUN), '*', 1)
add(E + 'PORSI_BERSAMA', '', '*', 1)
for g, v in {'IZIN': 350000000, 'BENGKEL': 400000000, 'TELEMATIKA': 150000000, 'UTILITAS': 80000000, 'RT': 60000000}.items(): add(E + f'POOL_{g}_DASAR', '', '*', v)
add(E + 'POOL_BENGKEL_TARIF', '', '*', 150000)                # per unit-hari siap
addb(E + 'POOL_UTILITAS_TARIF', '', (40000, 40000, 45000))
for g, v in {'sdm tidak langsung': 0.2, 'pemeliharaan pool': 0.4, 'utilitas pool': 0.5}.items(): add(E + 'POOL_VAR_PCT', ix(g=g), '*', v)
add(E + 'KAP_NORMAL', '', '*', 0.8)

# ---- lapis khusus OPS-38
add(K3 + 'PEMBELIAN_KAPAL', ix(v=TT), '2027-02', 1); add(K3 + 'PELEPASAN_KAPAL', ix(v=TT), '2027-03', 1)
add(K3 + 'JAM_PER_HARI', '', '*', 24)
for v in V: addb(K3 + 'HARI_LIBUR_OPERASI', ix(v=v), (5, 4, 5))   # kapal berlayar semua hari kalender
#          awak, kap ton, mil/hari, ballast, bunker t/hari, off-hire jam, servis/bulan, premi/tahun, interval docking
for v, aw, kt, mh, bl, bb, oh, sv, pr, itv in ((TT, 9, 8000, 130, 0.45, 3.5, 12, 90000000, 450000000, 30),
                                               (KK, 22, 11000, 300, 0.15, 14, 18, 300000000, 2200000000, 30),
                                               (KU, 18, 7000, 240, 0.35, 9, 24, 180000000, 900000000, 30)):
    add(K3 + 'AWAK_PER_KAPAL', ix(v=v), '*', aw); add(K3 + 'KAP_TON', ix(v=v), '*', kt); add(K3 + 'MIL_PER_HARI', ix(v=v), '*', mh)
    add(K3 + 'BALLAST_PCT', ix(v=v), '*', bl); add(K3 + 'BBM_PER_HARI', ix(v=v), '*', bb); add(K3 + 'JAM_OFF_HIRE', ix(v=v), '*', oh)
    add(K3 + 'SERVIS_BULAN_KAPAL', ix(v=v), '*', sv); add(K3 + 'PREMI_KAPAL', ix(v=v), '*', pr); add(K3 + 'INTERVAL_DOCK', ix(v=v), '*', itv)
addb(K3 + 'HARI_DOCKING', ix(v=TT), (0, 2, 0.5)); addb(K3 + 'HARI_DOCKING', ix(v=KU), (0, 0, 5))
add(K3 + 'ANGGARAN_DOCKING', ix(v=TT), '2027-02', 4500000000); add(K3 + 'ANGGARAN_DOCKING', ix(v=KU), '2027-03', 7000000000)
VOL = {(TT, KA): (22, 16, 24), (TT, SB): (8, 8, 9), (TT, VS): (6, 2, 7),
       (KK, KA): (4, 3, 4), (KK, SB): (5, 5, 5),
       (KU, KA): (6, 5, 5), (KU, VS): (6, 4, 5)}
for (v, c), vs in VOL.items(): addb(K3 + 'VOL_VOYAGE', ix(v=v, c=c), vs)
#            ton muat, mil, NOR, muat, tunggu, bongkar, tunda (jam)
PER = {(TT, KA): (7800, 500, 6, 30, 18, 30, 6), (TT, SB): (7600, 400, 4, 24, 12, 24, 4), (TT, VS): (7500, 650, 8, 36, 24, 36, 8),
       (KK, KA): (9000, 1200, 4, 20, 10, 20, 0), (KK, SB): (8500, 1000, 4, 16, 8, 16, 0),
       (KU, KA): (6800, 900, 8, 48, 24, 48, 4), (KU, VS): (7200, 1100, 10, 54, 30, 54, 6)}
for (v, c), (ton, mil, nor, mu, tu, bo, td) in PER.items():
    i = ix(v=v, c=c)
    add(K3 + 'TON_MUAT', i, '*', ton); add(K3 + 'MIL_VOYAGE', i, '*', mil); add(K3 + 'JAM_NOR', i, '*', nor); add(K3 + 'JAM_MUAT', i, '*', mu)
    add(K3 + 'JAM_TUNGGU', i, '*', tu); add(K3 + 'JAM_BONGKAR', i, '*', bo)
    if td: add(K3 + 'JAM_TUNDA', i, '*', td)
for (v, c), t in {(TT, KA): 95000, (TT, VS): 115000, (KK, KA): 210000, (KU, KA): 200000, (KU, VS): 232000}.items(): add(K3 + 'TARIF_TON', ix(v=v, c=c), '*', t)
addb(K3 + 'TARIF_SEWA_HARI', ix(v=TT, c=SB), (110000000, 110000000, 115000000)); add(K3 + 'TARIF_SEWA_HARI', ix(v=KK, c=SB), '*', 260000000)
#          laytime diizinkan (jam), demurrage per hari  (sewa berjangka tanpa demurrage)
for (v, c), (ji, dm) in {(TT, KA): (72, 60000000), (TT, VS): (96, 60000000), (KK, KA): (60, 150000000), (KU, KA): (120, 70000000), (KU, VS): (132, 75000000)}.items():
    add(K3 + 'JAM_IZIN', ix(v=v, c=c), '*', ji); add(K3 + 'TARIF_DEM_HARI', ix(v=v, c=c), '*', dm)
addb(K3 + 'HARGA_BUNKER', '', (13000000, 13000000, 13600000))
add(K3 + 'HARI_ROB', ix(m=BUN), '*', 10); add(K3 + 'HARI_ROB', ix(m=PEL), '*', 45)
for (v, c), p in {(TT, KA): 45000000, (TT, VS): 55000000, (KK, KA): 180000000, (KU, KA): 120000000, (KU, VS): 140000000}.items():
    add(K3 + 'PELABUHAN_VOYAGE', ix(v=v, c=c), '*', p)        # sewa berjangka: pelabuhan ditanggung penyewa
for (v, c), (s, pt) in {(TT, KA): (0.005, 1.5), (TT, VS): (0.004, 1.5), (KU, VS): (0.003, 2)}.items():
    add(K3 + 'SUSUT_PCT', ix(v=v, c=c), '*', s); add(K3 + 'PORSI_TANGGUNG', ix(v=v, c=c), '*', pt)
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ---------------------------------------------------------------- saldo awal dan neraca saldo pembuka
SA = []
def sa(id_, idx, v): SA.append([id_, idx, num(v)])
sa('L1.15.KAS', '', 40000000000)
for c, p, ck in ((KA, 25000000000, 250000000), (SB, 5000000000, 25000000), (VS, 6000000000, 90000000)): sa('L1.14.PIUTANG', ix(c=c), p); sa('L1.14.CKPN_SALDO', ix(c=c), ck)
for v, u, dk, uk, nb in ((TT, 10, 6000000000, 2, 44000000000), (KK, 2, 9000000000, 0, 0), (KU, 4, 5000000000, 0, 0)):
    sa(E + 'UNIT_AKHIR', ix(v=v), u); sa(E + 'DOCKING_SALDO', ix(v=v), dk); sa(E + 'UNIT_KELOLA', ix(v=v), uk); sa(E + 'ASET_UNIT_SALDO', ix(v=v), nb)
for m, u, n in ((BUN, 1200, 15360000000), (PEL, 60000, 2640000000)): sa(E + 'STOK_UNIT', ix(m=m), u); sa(E + 'SALDO_BAHAN', ix(m=m), n)
sa(E + 'KASBON_SALDO', '', 600000000); sa(E + 'PIUTANG_KLAIM', '', 300000000)
for a, (tj, um, ns, tg, ha, akm) in ASET.items():
    sa('L1.11.HARGA', ix(a=a), ha or 0); sa('L1.11.AKUM', ix(a=a), akm or 0); sa('L1.11.ADP', ix(a=a), 0)
sa('L1.12.PINJAMAN', ix(f='kredit investasi'), 150000000000); sa('L1.12.PINJAMAN', ix(f='rekening koran'), 5000000000)
sa('L1.12.ROU', ix(l='lahan pool'), 0); sa('L1.12.LIAB_SEWA', ix(l='lahan pool'), 0)
sa('L1.12.PREPAID_SALDO', '', 300000000); sa('L1.12.AKRUAL', '', 2000000000); sa('L1.12.PROVISI', '', 500000000)
sa('L1.14.UTANG_BAHAN', '', 9000000000); sa('L1.14.UTANG_LAIN', '', 6000000000)
sa('L1.14.UM_PELANGGAN', ix(c=KA), 0); sa('L1.14.UM_PELANGGAN', ix(c=SB), 5500000000); sa('L1.14.UM_PELANGGAN', ix(c=VS), 0)
sa('L1.14.UM_PEMASOK', '', 1200000000)
for k, (hc, gp, tj) in SDM.items():
    du = gp + tj
    sa('L1.9.UTANG_GAJI', ix(k=k), round(hc * du * F(4, 31))); sa('L1.9.UTANG_BPJS', ix(k=k), round(hc * du * F(11, 100) * F(12, 31)))
    sa('L1.9.UTANG_THR', ix(k=k), round(hc * du * F(9, 12))); sa('L1.9.UTANG_BONUS', ix(k=k), round(hc * du * F(1, 4)))
sa('L1.9.LIAB_IMBALAN', '', 6000000000)
sa('L1.13.SALDO_PPN', '', 3000000000); sa('L1.13.UTANG_PPH', '', 1500000000); sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', 200000000)
sa('L1.13.MODAL', '', 300000000000); sa('L1.13.AKUM_OCI', '', 0)
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', E + 'SALDO_BAHAN': 'ARM_PERS_OPS', E + 'KASBON_SALDO': 'ARM_UM_OPS',
         E + 'PIUTANG_KLAIM': 'ARM_PIUTANG_KLAIM', E + 'DOCKING_SALDO': 'ARM_DOCKING', E + 'ASET_UNIT_SALDO': 'ARM_ASET_UNIT',
         'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L1.11.ADP': 'ADP', 'L1.12.PINJAMAN': 'UTANG_BANK', 'L1.12.PREPAID_SALDO': 'PREPAID',
         'L1.12.AKRUAL': 'AKRUAL', 'L1.12.PROVISI': 'PROVISI', 'L1.12.ROU': 'ROU', 'L1.12.LIAB_SEWA': 'LIAB_SEWA', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA',
         'L1.14.UTANG_LAIN': 'UTANG_LAIN', 'L1.14.UM_PELANGGAN': 'UM_JUAL', 'L1.14.UM_PEMASOK': 'UM_BELI', 'L1.9.UTANG_GAJI': 'UTANG_GAJI',
         'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR', 'L1.9.UTANG_BONUS': 'UTANG_BONUS', 'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN',
         'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.UTANG_PPH': 'UTANG_PPH', 'L1.13.PAJAK_TANGGUHAN_SALDO': 'ASET_PAJAK_TANGGUHAN', 'L1.13.MODAL': 'MODAL',
         'L1.13.AKUM_OCI': 'AKUM_OCI', 'L1.13.SALDO_LABA': 'SALDO_LABA'}
KUANT = {E + 'UNIT_AKHIR', E + 'UNIT_KELOLA', E + 'STOK_UNIT'}
KREDIT = {'CKPN', 'AKUM', 'UTANG_BANK', 'AKRUAL', 'PROVISI', 'LIAB_SEWA', 'UTANG_USAHA', 'UTANG_LAIN', 'UM_JUAL', 'UTANG_GAJI', 'UTANG_BPJS',
          'UTANG_THR', 'UTANG_BONUS', 'LIAB_IMBALAN', 'UTANG_PPN', 'UTANG_PPH', 'MODAL', 'AKUM_OCI', 'SALDO_LABA'}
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
        diisi_l3.setdefault(tuju, []).append({kv.split('=')[0]: kv.split('=')[1] for kv in sel.rstrip(']').split(',') if '=' in kv})
angset = {(a[0], a[2]) for a in ang}
for id_, idx, per, v in IS:
    assert id_ in di and di[id_]['tipe'] in ('ASUMSI', 'AKTUAL'), id_
    sel_isi = dict(kv.split('=', 1) for kv in idx.split('|')) if idx else {}
    assert not any(all(sel_isi.get(d) == a for d, a in tetap.items()) for tetap in diisi_l3.get(id_, [])), ('sel engine diisi lapis khusus', id_, idx)
    assert not id_.startswith('L1.17.') and id_ != 'L1.9.HC_KHUSUS', id_
    dims = [d for d in di[id_]['dimensi'].split(',') if d and d != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
    assert per == '*' or per in T
    for kv in (idx.split('|') if idx else []):
        d, a = kv.split('=', 1); assert (d, a) in angset, (id_, kv)
assert len({(a, b, c) for a, b, c, _ in IS}) == len(IS), [x for x in IS if sum(1 for y in IS if y[:3] == x[:3]) > 1][:5]
akun_ok = {r['kunci'] for r in rd(OUT + '/AKUN-TB.csv')}
for a, _ in TB0: assert a in akun_ok, a
ps = {r['id'] for r in rd(OUT + '/POS-SALDO.csv')}
for id_, idx, _ in SA: assert id_ in ps, id_
l3_asumsi = [i for i, r in reg.items() if r['lapis'] == '3' and r['tipe'] == 'ASUMSI']
terisi = {r[0] for r in IS} | {K3 + 'KELOMPOK_INPUT'}
print('isian', len(IS), '| saldo_awal', len(SA), '| tb_awal', len(TB0), 'jumlah', sum(v for _, v in TB0), '| saldo laba pembuka', num(laba))
print('ASUMSI lapis khusus diisi', len([i for i in l3_asumsi if i in terisi]), 'dari', len(l3_asumsi), '| tidak diisi:', [i for i in l3_asumsi if i not in terisi])
