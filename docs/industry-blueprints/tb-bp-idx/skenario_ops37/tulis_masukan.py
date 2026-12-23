"""Menulis masukan REKAAN OPS-37 (angkutan barang truk: engkel, tronton, trailer kontainer, tangki), tiga bulan BP Jan-Mar 2027.

Lapis umum berangkat dari masukan OPS-41 (engine sama, E6): baris tanpa kanal disalin, nama aset disesuaikan, besaran SDM,
aset, piutang, pajak, dan dividen ditulis ulang sesuai skala angkutan truk. Isian engine dan lapis khusus ditulis baru.
Isian ditulis pada lapis paling khusus: sel engine yang diisi lapis 3 lewat masuk_ke tidak diisi langsung (diperiksa di bawah).
Pakai: python3 -I tulis_masukan.py
"""
import csv, os
from fractions import Fraction as F

B = '/home/claude/backtest'
SUMBER = B + '/OPS-41/masukan'
OUT = B + '/OPS-37'
MAS = OUT + '/masukan'
os.makedirs(MAS, exist_ok=True)
T = ['2027-01', '2027-02', '2027-03']
K3, E = 'L3.OPS37.', 'L2.E6.'

EK, TR, KT, TG = 'truk engkel', 'truk tronton', 'trailer kontainer', 'truk tangki'
V = [EK, TR, KT, TG]
KD, OS, MB = 'kontrak dedicated', 'order spot', 'muatan balik'
C = [KD, OS, MB]
SOL, BAN, PEL = 'solar', 'ban', 'pelumas'
M = {SOL: 'BBM', BAN: 'PERAWATAN', PEL: 'PERAWATAN'}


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
ASET = {  # tujuan, umur (bulan), nilai sisa, tgl perolehan, harga awal, akum awal
    'armada lama truk engkel': ('PABRIK', 96, 2100000000, '2023-01', 10500000000, 3150000000),
    'armada lama truk tronton': ('PABRIK', 120, 7200000000, '2022-07', 36000000000, 9720000000),
    'armada lama trailer kontainer': ('PABRIK', 120, 4400000000, '2021-01', 22000000000, 8800000000),
    'armada lama truk tangki': ('PABRIK', 120, 1600000000, '2024-01', 8000000000, 1536000000),
    'peralatan bengkel baru': ('PABRIK', 60, 20000000, None, None, None),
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
SDM = {'LANGSUNG': (165, 4300000, 600000), 'TIDAK_LANGSUNG': (10, 4500000, 500000), 'STAF_PABRIK': (12, 7000000, 1000000), 'JUAL': (8, 6000000, 1000000),
       'UMUM': (14, 8500000, 2000000)}
for k, (hc, gp, tj) in SDM.items():
    add('L1.9.HC_DASAR', ix(k=k), '*', hc); add('L1.9.GAJI_POKOK', ix(k=k), '*', gp); add('L1.9.TUNJANGAN', ix(k=k), '*', tj)
add('L1.9.TARIF_JAM_HARIAN', '', '*', 12000)        # uang makan dan lembur awak per jam trip (lihat CATATAN-PAKET, celah 1)
# beban penjualan: komisi perantara order spot, promosi, tanpa ongkos kirim
add('L1.8.KOMISI_PCT', ix(c=OS), '*', 0.02)
add('L1.8.PROMOSI_DASAR', '', '*', 15000000)
add('L1.8.LISTING', ix(c=KD), '2027-02', 10000000)
for c, ck, dso, ppn in ((KD, 0.01, 45, 1), (OS, 0.02, 30, 1), (MB, 0.02, 21, 1)):
    add('L1.14.CKPN_PCT', ix(c=c), '*', ck); add('L1.14.DSO', ix(c=c), '*', dso); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', ppn)
add('L1.14.DPO_BAHAN', '', '*', 14); add('L1.14.DPO_LAIN', '', '*', 21)
addb('L1.14.UM_PELANGGAN', ix(c=OS), (40000000, 30000000, 45000000))
addb('L1.14.UM_PEMASOK', '', (30000000, 30000000, 20000000))
for a, (tj, um, ns, tg, ha, ak) in ASET.items():
    add('L1.11.TUJUAN', ix(a=a), '*', tj); add('L1.11.UMUR', ix(a=a), '*', um)
    if ns: add('L1.11.NILAI_SISA', ix(a=a), '*', ns)
    if tg: add('L1.11.TGL', ix(a=a), '*', tg); add('L1.11.HARGA_AWAL', ix(a=a), '*', ha); add('L1.11.AKUM_AWAL', ix(a=a), '*', ak)
add('L1.11.CAPEX', ix(a='peralatan bengkel baru'), '2027-01', 120000000); add('L1.11.CAPEX', ix(a='peralatan bengkel baru'), '2027-02', 150000000)
add('L1.11.BULAN_SIAP', ix(a='peralatan bengkel baru'), '*', '2027-02')
add('L1.11.BULAN_LEPAS', ix(a='kendaraan pemasaran'), '*', '2027-03'); add('L1.11.HASIL_JUAL', ix(a='kendaraan pemasaran'), '2027-03', 150000000)
add('L1.12.CAIR', ix(f='kredit investasi'), '2027-01', 3000000000)       # pembiayaan tronton baru
for t, v in zip(T, (150000000, 150000000, 175000000)): add('L1.12.ANGSURAN', ix(f='kredit investasi'), t, v)
add('L1.12.PLAFON', ix(f='rekening koran'), '*', 3000000000); add('L1.12.KAS_MIN', '', '*', 1500000000)
for t, ptg in zip(T, (12000000, 9000000, 5000000)):
    add('L1.13.PPH25', '', t, 120000000); add('L1.13.PAJAK_TANGGUHAN_SALDO', '', t, ptg)
add('L1.13.BAYAR_PPH29', '', '2027-03', 60000000)
add('L1.13.DIVIDEN', '', '2027-03', 1500000000)

# ---- engine: hanya sel yang TIDAK diisi lapis khusus
add(E + 'HC_HARIAN', '', '*', 8)                              # kenek dan buruh borongan
add(E + 'HARGA_UNIT', ix(v=TR), '*', 950000000); add(E + 'HARGA_UNIT', ix(v=TG), '*', 880000000)
add(E + 'UMUR_UNIT', ix(v=TR), '*', 120); add(E + 'UMUR_UNIT', ix(v=TG), '*', 120)
add(E + 'UNIT_SISA_UMUR', ix(v=EK), '*', 40)                  # unit engkel kelolaan dari tahun lalu
add(E + 'UNIT_LEPAS_KELOLA', ix(v=EK), '2027-02', 2)
add(E + 'HASIL_LEPAS_UNIT', ix(v=EK), '*', 260000000)
add(E + 'SERVIS_BULAN_UNIT', ix(v=TG), '*', 750000)          # kalibrasi tangki dan sertifikasi
add(E + 'JAM_LEWAT', ix(v=KT, c=OS), '*', 2); add(E + 'TARIF_JAM_LEWAT', ix(v=KT, c=OS), '*', 75000)        # demurrage truk di depo
add(E + 'JAM_LEWAT', ix(v=TR, c=KD), '*', 1); add(E + 'TARIF_JAM_LEWAT', ix(v=TR, c=KD), '*', 100000)
add(E + 'DISKON_PCT', ix(v=TR, c=KD), '*', 0.03); add(E + 'DISKON_PCT', ix(v=KT, c=KD), '*', 0.02)
for c in C: add(E + 'RUTE_LAYANAN', ix(v=KT, c=c), '*', 85000)                                               # gerbang depo dan pelabuhan
add(E + 'TARIF_TANGANI', ix(v=TR, c=OS), '*', 12000); add(E + 'TARIF_TANGANI', ix(v=EK, c=OS), '*', 15000)   # buruh muat per ton
addb(E + 'BEBAN_JUAL_LAIN', ix(c=OS), (12000000, 9000000, 13000000))                                           # biaya aplikasi order
for v, s in ((EK, 0.002), (TR, 0.004), (KT, 0.005), (TG, 0.004)): add(E + 'STANDAR', ix(v=v, m=PEL), '*', s)
add(E + 'SELISIH_PAKAI', ix(m=SOL), '*', 0.03); add(E + 'SELISIH_PAKAI', ix(m=PEL), '*', 0.02)
addb(E + 'HARGA_LOKAL', ix(m=PEL), (55000, 55000, 57000))
add(E + 'PORSI_ENERGI', ix(m=SOL), '*', 1)
add(E + 'DIO_INPUT', ix(m=SOL), '*', 3); add(E + 'DIO_INPUT', ix(m=BAN), '*', 30); add(E + 'DIO_INPUT', ix(m=PEL), '*', 20)
for v, p in ((EK, 4000000), (TR, 12000000), (KT, 15000000), (TG, 14000000)): add(E + 'PREMI_UNIT_TAHUN', ix(v=v), '*', p)
add(E + 'PORSI_BERSAMA', '', '*', 1)
for g, v in {'IZIN': 35000000, 'BENGKEL': 45000000, 'TELEMATIKA': 15000000, 'UTILITAS': 12000000, 'RT': 8000000}.items(): add(E + f'POOL_{g}_DASAR', '', '*', v)
add(E + 'POOL_BENGKEL_TARIF', '', '*', 6000)                  # per unit-hari siap
addb(E + 'POOL_UTILITAS_TARIF', '', (2500, 2500, 3000))
for g, v in {'sdm tidak langsung': 0.2, 'pemeliharaan pool': 0.4, 'utilitas pool': 0.5}.items(): add(E + 'POOL_VAR_PCT', ix(g=g), '*', v)
add(E + 'KAP_NORMAL', '', '*', 0.82)

# ---- lapis khusus OPS-37
add(K3 + 'PEMBELIAN_TRUK', ix(v=TR), '2027-01', 4); add(K3 + 'PEMBELIAN_TRUK', ix(v=TG), '2027-03', 2)
add(K3 + 'PELEPASAN_TRUK', ix(v=EK), '2027-02', 2)
for v, sp, tpd, lib, kap in ((EK, 1, 1.5, 3, 5), (TR, 2, 0.5, 3, 20), (KT, 1.2, 1, 4, 25), (TG, 2, 0.8, 4, 16)):
    add(K3 + 'SOPIR_PER_TRUK', ix(v=v), '*', sp); add(K3 + 'TRIP_PER_HARI', ix(v=v), '*', tpd)
    add(K3 + 'HARI_LIBUR_OPERASI', ix(v=v), '*', lib); add(K3 + 'KAP_TONASE', ix(v=v), '*', kap)
addb(K3 + 'HARI_SERVIS', ix(v=EK), (2, 2, 2)); addb(K3 + 'HARI_SERVIS', ix(v=TR), (2, 3, 2))
addb(K3 + 'HARI_SERVIS', ix(v=KT), (2, 2, 3)); addb(K3 + 'HARI_SERVIS', ix(v=TG), (2, 2, 2))
VOL = {(EK, KD): (700, 640, 720), (EK, OS): (300, 170, 320), (EK, MB): (100, 50, 110),
       (TR, KD): (300, 270, 320), (TR, OS): (150, 80, 170), (TR, MB): (60, 25, 70),
       (KT, KD): (350, 300, 360), (KT, OS): (120, 60, 130), (KT, MB): (40, 15, 45),
       (TG, KD): (170, 150, 185), (TG, OS): (20, 10, 25)}
for (v, c), vs in VOL.items(): addb(K3 + 'VOL_TRIP', ix(v=v, c=c), vs)
#            tonase, km bermuatan, jam jalan, jam henti, uang jalan, premi
PER = {(EK, KD): (4.5, 60, 2, 2.5, 150000, 50000), (EK, OS): (4, 80, 2.5, 3, 180000, 60000), (EK, MB): (3.5, 50, 1.5, 2, 100000, 40000),
       (TR, KD): (18, 350, 8, 6, 1200000, 300000), (TR, OS): (17, 400, 9, 6, 1350000, 320000), (TR, MB): (14, 300, 7, 5, 900000, 250000),
       (KT, KD): (22, 40, 1.5, 3, 220000, 70000), (KT, OS): (21, 60, 2, 3.5, 260000, 80000), (KT, MB): (18, 40, 1.5, 2.5, 180000, 60000),
       (TG, KD): (15.5, 150, 4, 3, 500000, 150000), (TG, OS): (15, 200, 5, 3, 650000, 180000)}
for (v, c), (ton, km, jj, jh, uj, pr) in PER.items():
    i = ix(v=v, c=c)
    add(K3 + 'TONASE_TRIP', i, '*', ton); add(K3 + 'JARAK_TRIP', i, '*', km); add(K3 + 'JAM_JALAN_TRIP', i, '*', jj); add(K3 + 'JAM_HENTI_TRIP', i, '*', jh)
    add(K3 + 'UJ_TRIP', i, '*', uj); add(K3 + 'PREMI_SOPIR_TRIP', i, '*', pr)
for v, t in ((EK, 1600000), (TR, 9500000), (KT, 2200000), (TG, 5500000)): add(K3 + 'TARIF_TRIP_KONTRAK', ix(v=v, c=KD), '*', t)
for (v, c), t in {(EK, OS): 380000, (EK, MB): 250000, (TR, OS): 520000, (TR, MB): 350000, (KT, OS): 110000, (KT, MB): 70000, (TG, OS): 400000}.items():
    add(K3 + 'TARIF_TON', ix(v=v, c=c), '*', t)
addb(K3 + 'SURCHARGE_TRIP', ix(v=TR, c=OS), (350000, 350000, 450000)); addb(K3 + 'SURCHARGE_TRIP', ix(v=TG, c=KD), (150000, 150000, 250000))
add(K3 + 'SURCHARGE_TRIP', ix(v=EK, c=OS), '*', 40000)
for (v, c), (pv, tv) in {(EK, OS): (0.1, 1300000), (TR, OS): (0.2, 7600000), (KT, OS): (0.15, 2000000)}.items():
    add(K3 + 'PORSI_VENDOR', ix(v=v, c=c), '*', pv); add(K3 + 'TARIF_VENDOR_TRIP', ix(v=v, c=c), '*', tv)
add(K3 + 'HARI_KASBON_SOPIR', '', '*', 4)
for v, kb in ((EK, 0.12), (TR, 0.30), (KT, 0.38), (TG, 0.28)): add(K3 + 'KONSUMSI_BBM', ix(v=v), '*', kb)
addb(K3 + 'HARGA_SOLAR', '', (12500, 12500, 13000))
add(K3 + 'DARURAT_JALAN', ix(v=TR), '2027-01', 35000000); add(K3 + 'DARURAT_JALAN', ix(v=EK), '2027-02', 8000000)
add(K3 + 'DARURAT_JALAN', ix(v=KT), '2027-03', 20000000); add(K3 + 'DARURAT_JALAN', ix(v=TG), '2027-03', 15000000)
for v, k in ((EK, 0.3), (TR, 0.6), (KT, 0.5), (TG, 0.7)): add(K3 + 'KLAIM_ASURANSI_PCT', ix(v=v), '*', k)
add(K3 + 'HARI_KLAIM_ASURANSI', '', '*', 45)
for (v, c), (s, pt) in {(TG, KD): (0.003, 2), (TG, OS): (0.004, 2), (TR, OS): (0.002, 1.5), (TR, MB): (0.002, 1.5)}.items():
    add(K3 + 'SUSUT_PCT', ix(v=v, c=c), '*', s); add(K3 + 'PORSI_TANGGUNG', ix(v=v, c=c), '*', pt)
for v, ob, pj in ((EK, 0.15, 0.5), (TR, 0.2, 0.5), (KT, 0.1, 0.5), (TG, 0, 0.5)):
    add(K3 + 'ORDER_BALIK_PCT', ix(v=v), '*', ob); add(K3 + 'PORSI_JARAK_BALIK', ix(v=v), '*', pj)
for v, be, ki, jb, ub in ((EK, 2500000, 10000, 6, 60000), (TR, 6000000, 15000, 10, 70000), (KT, 7000000, 15000, 22, 80000), (TG, 6000000, 12000, 10, 70000)):
    add(K3 + 'BIAYA_SERVIS_EVENT', ix(v=v), '*', be); add(K3 + 'KM_INTERVAL_SERVIS', ix(v=v), '*', ki)
    add(K3 + 'JUMLAH_BAN', ix(v=v), '*', jb); add(K3 + 'UMUR_BAN_KM', ix(v=v), '*', ub)
add(K3 + 'HARGA_BAN', '', '*', 3200000)
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ---------------------------------------------------------------- saldo awal dan neraca saldo pembuka
SA = []
def sa(id_, idx, v): SA.append([id_, idx, num(v)])
sa('L1.15.KAS', '', 2500000000)
for c, p, ck in ((KD, 7200000000, 72000000), (OS, 1500000000, 30000000), (MB, 150000000, 3000000)): sa('L1.14.PIUTANG', ix(c=c), p); sa('L1.14.CKPN_SALDO', ix(c=c), ck)
for v, u, uk, nb in ((EK, 30, 6, 1500000000), (TR, 40, 0, 0), (KT, 20, 0, 0), (TG, 10, 0, 0)):
    sa(E + 'UNIT_AKHIR', ix(v=v), u); sa(E + 'DOCKING_SALDO', ix(v=v), 0); sa(E + 'UNIT_KELOLA', ix(v=v), uk); sa(E + 'ASET_UNIT_SALDO', ix(v=v), nb)
for m, u, n in ((SOL, 18000, 225000000), (BAN, 60, 192000000), (PEL, 600, 33000000)): sa(E + 'STOK_UNIT', ix(m=m), u); sa(E + 'SALDO_BAHAN', ix(m=m), n)
sa(E + 'KASBON_SALDO', '', 120000000); sa(E + 'PIUTANG_KLAIM', '', 25000000)
for a, (tj, um, ns, tg, ha, akm) in ASET.items():
    sa('L1.11.HARGA', ix(a=a), ha or 0); sa('L1.11.AKUM', ix(a=a), akm or 0); sa('L1.11.ADP', ix(a=a), 0)
sa('L1.12.PINJAMAN', ix(f='kredit investasi'), 14000000000); sa('L1.12.PINJAMAN', ix(f='rekening koran'), 800000000)
sa('L1.12.ROU', ix(l='lahan pool'), 0); sa('L1.12.LIAB_SEWA', ix(l='lahan pool'), 0)
sa('L1.12.PREPAID_SALDO', '', 6000000); sa('L1.12.AKRUAL', '', 180000000); sa('L1.12.PROVISI', '', 20000000)
sa('L1.14.UTANG_BAHAN', '', 450000000); sa('L1.14.UTANG_LAIN', '', 650000000)
sa('L1.14.UM_PELANGGAN', ix(c=KD), 0); sa('L1.14.UM_PELANGGAN', ix(c=OS), 35000000); sa('L1.14.UM_PELANGGAN', ix(c=MB), 0)
sa('L1.14.UM_PEMASOK', '', 25000000)
for k, (hc, gp, tj) in SDM.items():
    du = gp + tj
    sa('L1.9.UTANG_GAJI', ix(k=k), round(hc * du * F(4, 31))); sa('L1.9.UTANG_BPJS', ix(k=k), round(hc * du * F(11, 100) * F(12, 31)))
    sa('L1.9.UTANG_THR', ix(k=k), round(hc * du * F(9, 12))); sa('L1.9.UTANG_BONUS', ix(k=k), round(hc * du * F(1, 4)))
sa('L1.9.LIAB_IMBALAN', '', 450000000)
sa('L1.13.SALDO_PPN', '', 160000000); sa('L1.13.UTANG_PPH', '', 60000000); sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', 15000000)
sa('L1.13.MODAL', '', 30000000000); sa('L1.13.AKUM_OCI', '', 0)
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
