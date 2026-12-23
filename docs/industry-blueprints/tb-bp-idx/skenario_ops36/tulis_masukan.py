"""Menulis masukan REKAAN OPS-36 (distributor perangkat TI dua tingkat: barang impor dalam USD), tiga bulan BP Jan-Mar 2027.

Lapis umum berangkat dari masukan OPS-31 (disalin; kanal, aset, sewa, SDM, modal kerja, kurs, dan pajak disesuaikan). Isian engine dan lapis khusus ditulis baru.
Isian ditulis pada lapis paling khusus: sel engine yang diisi lapis 3 lewat masuk_ke tidak diisi langsung.
Cerita: satu distributor dengan satu gudang pusat. Empat kelompok barang (laptop dan desktop, server dan penyimpanan, komponen, perangkat jaringan)
diimpor dari dua prinsipal dengan harga USD, dijual ke reseller, proyek special bid, dan system integrator. Februari prinsipal perangkat menurunkan
harga laptop (price protection atas stok), rupiah melemah, dan stok perangkat jaringan ditambah untuk mengejar target sell-in.
Maret permintaan turun sehingga kapasitas gudang sempat menganggur. THR dibayar Maret.
Pakai: python3 -I tulis_masukan.py
"""
import csv, os
from fractions import Fraction as F

B = '/home/claude/backtest'
SUMBER = B + '/OPS-31/masukan'
OUT = B + '/OPS-36'
MAS = OUT + '/masukan'
os.makedirs(MAS, exist_ok=True)
T = ['2027-01', '2027-02', '2027-03']
K3, E = 'L3.OPS36.', 'L2.E1.'

LP, SV, KO, JR = 'laptop dan desktop', 'server dan penyimpanan', 'komponen', 'perangkat jaringan'
P = [LP, SV, KO, JR]
RS, SB, SI = 'reseller', 'proyek special bid', 'system integrator'
C = [RS, SB, SI]
PR, PJ = 'prinsipal perangkat', 'prinsipal jaringan'
RR = [PR, PJ]
S = ['terima', 'simpan', 'ambil dan kemas', 'muat dan kirim', 'retur']
BASIS = {'terima': 'BORONG', 'simpan': 'BULANAN', 'ambil dan kemas': 'JAM', 'muat dan kirim': 'BULANAN', 'retur': 'JAM'}
GANTI_ASET = {'perlengkapan toko baru': 'rak gudang tambahan', 'ruang pamer': 'kantor cabang penjualan'}


def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)


def num(v):
    v = F(v)
    if v.denominator == 1: return str(v.numerator)
    return f"{float(v):.12f}".rstrip('0').rstrip('.')


def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())


def ganti(idx):
    for a, b in GANTI_ASET.items(): idx = idx.replace('=' + a, '=' + b)
    return idx


rd = lambda f: list(csv.DictReader(open(f, encoding='utf-8')))
ang31 = rd(SUMBER + '/anggota.csv'); is31 = rd(SUMBER + '/isian.csv'); sa31 = rd(SUMBER + '/saldo_awal.csv')

# ---------------------------------------------------------------- periode, anggota
W(MAS + '/periode.csv', ['periode', 'hari_kalender', 'status'], [[t, d, 'BP'] for t, d in zip(T, (31, 28, 31))])
ang = [['p', 'E1', p, ''] for p in P] + [['c', 'E1', c, ''] for c in C] + [['r', 'E1', r, ''] for r in RR]
ang += [['s', 'E1', s, f'L2.E1.BASIS_UPAH={BASIS[s]}'] for s in S]
for a in ang31:                                    # pool dan seluruh dimensi lapis umum dari OPS-31
    if a['dimensi'] in 'pcrsv' and a['lingkup'] == 'E1': continue
    ang.append([a['dimensi'], a['lingkup'], GANTI_ASET.get(a['anggota'], a['anggota']), a['atribut']])
W(MAS + '/anggota.csv', ['dimensi', 'lingkup', 'anggota', 'atribut'], ang)

# ---------------------------------------------------------------- isian
IS = []
def add(id_, idx, per, v): IS.append([id_, idx, per, v if isinstance(v, str) else num(v)])
def addb(id_, idx, vs):                         # isian per bulan; sama semua bulan -> '*'
    if len(set(vs)) == 1: add(id_, idx, '*', vs[0])
    else:
        for t, v in zip(T, vs): add(id_, idx, t, v)

# lapis umum: salin OPS-31 kecuali baris berkanal (ditulis ulang di bawah) dan baris yang disesuaikan
UBAH_L1 = {'L1.8.LISTING', 'L1.14.DSO', 'L1.14.CKPN_PCT', 'L1.14.UM_PELANGGAN', 'L1.13.PORSI_KENA_PPN', 'L1.12.BAYAR_SEWA', 'L1.11.CAPEX',
           'L1.13.PPH25', 'L1.13.DIVIDEN', 'L1.9.HC_DASAR', 'L1.14.DPO_BAHAN', 'L1.12.KAS_MIN', 'L1.8.PROMOSI_DASAR', 'L1.13.PORSI_PPN_MASUKAN',
           'L1.14.UM_PEMASOK', 'L1.13.KOREKSI', 'L1.13.PAJAK_TANGGUHAN_SALDO', 'L1.12.PLAFON', 'L1.12.ANGSURAN', 'L1.10.SEWA_KANTOR_DASAR',
           'L1.10.PROFESIONAL_DASAR', 'L1.10.TI_DASAR'}
for r in is31:
    if not r['id'].startswith('L1.') or r['id'] in UBAH_L1: continue
    add(r['id'], ganti(r['indeks']), r['periode'], r['nilai'])
HC = {'LANGSUNG': 24, 'TIDAK_LANGSUNG': 5, 'STAF_PABRIK': 6, 'JUAL': 28, 'UMUM': 16}
for k, v in HC.items(): add('L1.9.HC_DASAR', ix(k=k), '*', v)
addb('L1.1.KURS', '', (16000, 16250, 16150))                                              # rupiah melemah Februari
for t, v in zip(T, (400000000, 300000000)): add('L1.11.CAPEX', ix(a='rak gudang tambahan'), t, v)
for t, v in zip(T[1:], (25000000, 25000000)): add('L1.12.BAYAR_SEWA', ix(l='kantor cabang penjualan'), t, v)
for t in T: add('L1.12.ANGSURAN', ix(f='kredit investasi'), t, 25000000)
add('L1.12.PLAFON', ix(f='rekening koran'), '*', 15000000000)
add('L1.10.SEWA_KANTOR_DASAR', ix(d='keuangan dan umum'), '*', 45000000)
add('L1.10.PROFESIONAL_DASAR', ix(d='keuangan dan umum'), '*', 30000000)
add('L1.10.TI_DASAR', ix(d='keuangan dan umum'), '*', 25000000)
for t in T: add('L1.13.PPH25', '', t, 150000000)
for t, k, pt in zip(T, (8000000, 8000000, 8000000), (40000000, 45000000, 42000000)):
    add('L1.13.KOREKSI', '', t, k); add('L1.13.PAJAK_TANGGUHAN_SALDO', '', t, pt)
add('L1.13.DIVIDEN', '', '2027-03', 1000000000)
add('L1.8.PROMOSI_DASAR', '', '*', 150000000)
for t in T: add('L1.8.LISTING', ix(c=RS), t, 40000000)                                   # program pameran dan katalog reseller
add('L1.14.DPO_BAHAN', '', '*', 30)                                                       # termin prinsipal
add('L1.12.KAS_MIN', '', '*', 3000000000)
add('L1.13.PORSI_PPN_MASUKAN', '', '*', 0.95)
for c, v in zip(C, (30, 50, 40)): add('L1.14.DSO', ix(c=c), '*', v)
for c, v in zip(C, (0.004, 0.002, 0.003)): add('L1.14.CKPN_PCT', ix(c=c), '*', v)
for t, v in zip(T, (500000000, 600000000, 400000000)): add('L1.14.UM_PELANGGAN', ix(c=SB), t, v)   # uang muka proyek
for t, v in zip(T, (50000000, 60000000, 40000000)): add('L1.14.UM_PEMASOK', '', t, v)
for c in C: add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', 1)

# ---- engine: hanya sel yang TIDAK diisi lapis khusus
VOL = {  # unit dipesan per bulan
    (LP, RS): (950, 980, 780), (LP, SB): (350, 330, 280), (LP, SI): (250, 260, 200),
    (SV, RS): (15, 16, 12), (SV, SB): (25, 24, 20), (SV, SI): (22, 23, 18),
    (KO, RS): (6200, 6400, 5000), (KO, SI): (1800, 1850, 1450),
    (JR, RS): (700, 720, 560), (JR, SB): (200, 210, 170), (JR, SI): (320, 330, 260)}
for (p, c), vs in VOL.items(): addb(E + 'VOL_PESAN', ix(p=p, c=c), vs)
add(E + 'PROMO_PCT', ix(p=LP, c=RS), '*', 0.005)                                        # program poin reseller
for c, v in zip(C, (0.003, 0.005, 0.004)): add(E + 'KOMISI_SALURAN_PCT', ix(c=c), '*', v)   # komisi tenaga jual dan biaya kartu
for c, ud, km in zip(C, (20, 30, 15), (300, 200, 150)):
    add(E + 'UKURAN_DROP', ix(c=c), '*', ud); add(E + 'KAP_MUAT', ix(c=c), '*', km)
for c, v in zip(C, (850, 900, 850)): add(E + 'PERAWATAN_KM', ix(c=c), '*', v)
for c, v in ((RS, 25000), (SI, 30000)): add(E + 'TARIF_ANGKUT', ix(c=c), '*', v)      # ekspedisi untuk luar rute sendiri
add(E + 'HARGA_BBM', '', '*', 10000)
KAPS = {  # shift, jam per shift, lini, kapasitas unit per jam, orang per lini, henti
    'terima': (1, 8, 1, 60, 3, 0.05), 'simpan': (1, 8, 1, 80, 2, 0), 'ambil dan kemas': (1, 8, 1, 60, 4, 0.05),
    'muat dan kirim': (1, 8, 1, 65, 4, 0.05), 'retur': (1, 8, 1, 6, 1, 0)}
for s, (sh, js, li, kj, ol, h) in KAPS.items():
    add(E + 'SHIFT', ix(s=s), '*', sh); add(E + 'JAM_SHIFT', ix(s=s), '*', js); add(E + 'LINI', ix(s=s), '*', li)
    add(E + 'KAP_JAM', ix(s=s), '*', kj); add(E + 'ORANG_PER_LINI', ix(s=s), '*', ol); add(E + 'BASIS_UPAH', ix(s=s), '*', BASIS[s])
    if h: add(E + 'HENTI_PCT', ix(s=s), '*', h)
for s, v in (('terima', 1), ('simpan', 1)): add(E + 'BOBOT_MASUK', ix(s=s), '*', v)
for s, v in (('ambil dan kemas', 1), ('muat dan kirim', 1)): add(E + 'BOBOT_KELUAR', ix(s=s), '*', v)
for s, v in (('retur', 1), ('simpan', 0.5)): add(E + 'BOBOT_RETUR', ix(s=s), '*', v)
add(E + 'TARIF_BORONG', ix(s='terima'), '*', 500)
JM = {'terima': (0.01, 0.1, 0.001, 0.003), 'simpan': (0.005, 0.05, 0.0005, 0.002), 'ambil dan kemas': (0.01, 0.1, 0.001, 0.003),
      'muat dan kirim': (0.008, 0.08, 0.001, 0.002)}
JO = {'terima': (0.03, 0.3, 0.008, 0.015), 'simpan': (0.01, 0.1, 0.002, 0.005), 'ambil dan kemas': (0.05, 0.5, 0.012, 0.03),
      'retur': (0.3, 1.5, 0.05, 0.15)}                                                  # muat dan kirim diisi lapis khusus (jam awak)
for s, vs in JM.items():
    for p, v in zip(P, vs): add(E + 'JAM_MESIN_UNIT', ix(p=p, s=s), '*', v)
for s, vs in JO.items():
    for p, v in zip(P, vs): add(E + 'JAM_ORANG_UNIT', ix(p=p, s=s), '*', v)
for p, v in zip(P, (0.03, 0.5, 0.002, 0.01)): add(E + 'RUANG_UNIT', ix(p=p), '*', v)   # m2 rak per unit
add(E + 'KAP_RUANG', '', '*', 300)
add(E + 'HC_HARIAN', '', '*', 6)
add(E + 'KAP_NORMAL', '', '*', 0.85)
add(E + 'HAPUS_PCT', ix(p=KO), '*', 0.001)
PORSI_PR = {(LP, PR): 1, (SV, PR): 1, (KO, PR): 0.6, (KO, PJ): 0.4, (JR, PJ): 1}
for (p, r), v in PORSI_PR.items(): add(E + 'PORSI_PRINSIPAL', ix(p=p, r=r), '*', v)
add(E + 'UM_PRINSIPAL', ix(r=PJ), '*', 1000000000)                                      # deposit kredit ke prinsipal jaringan
add(E + 'PORSI_DIBIAYAI', ix(p=LP), '*', 0.6); add(E + 'PORSI_DIBIAYAI', ix(p=SV), '*', 0.6)   # pembiayaan impor (trust receipt)
add(E + 'BUNGA_STOK_PCT', '', '*', 0.09)
for p, v in zip(P, (1000, 500, 300, 200)): add(E + 'LUAS_PRODUK', ix(p=p), '*', v)
add(E + 'PORSI_BERSAMA', '', '*', 1)
POOL = {'LISTRIK': 60000000, 'AIR': 8000000, 'PEML_ALAT': 20000000, 'PEML_BANG': 15000000, 'KEAMANAN': 30000000, 'MUTU': 10000000, 'ASURANSI_STOK': 45000000}
for g, v in POOL.items(): add(E + f'POOL_{g}_DASAR', '', '*', v)
for g, v in {'LISTRIK': 20000, 'AIR': 3000, 'PEML_ALAT': 15000}.items(): add(E + f'POOL_{g}_TARIF', '', '*', v)   # tarif pool mengikuti jam alat
for g, v in {'SDM tidak langsung': 0.2, 'listrik': 0.3, 'air dan utilitas': 0.5, 'pemeliharaan alat': 0.4}.items(): add(E + 'POOL_VAR_PCT', ix(g=g), '*', v)

# ---- lapis khusus OPS-36
# harga daftar dan diskon pelanggan; laptop turun harga sejak Februari
HD = {(LP, RS): (9600000, 9300000, 9300000), (LP, SB): (9200000, 8900000, 8900000), (LP, SI): (9500000, 9200000, 9200000),
      (SV, RS): 126000000, (SV, SB): 122000000, (SV, SI): 124000000,
      (KO, RS): 660000, (KO, SI): 650000,
      (JR, RS): 2750000, (JR, SB): 2650000, (JR, SI): 2700000}
DS = {(LP, RS): 0.03, (LP, SB): 0.01, (LP, SI): 0.04, (SV, RS): 0.02, (SV, SB): 0.01, (SV, SI): 0.03,
      (KO, RS): 0.02, (KO, SI): 0.03, (JR, RS): 0.03, (JR, SB): 0.01, (JR, SI): 0.03}
for (p, c), v in HD.items():
    if isinstance(v, tuple): addb(K3 + 'HARGA_DAFTAR', ix(p=p, c=c), v)
    else: add(K3 + 'HARGA_DAFTAR', ix(p=p, c=c), '*', v)
for (p, c), v in DS.items(): add(K3 + 'DISKON_PELANGGAN', ix(p=p, c=c), '*', v)
for c, v in zip(C, (0.03, 0.01, 0.02)): add(K3 + 'PORSI_TAHAN_KREDIT', ix(c=c), '*', v)
for p, v in zip(P, (0.97, 0.95, 0.98, 0.96)): add(K3 + 'PEMENUHAN_STOK', ix(p=p), '*', v)
RMA = {(LP, RS): 0.01, (LP, SB): 0.005, (LP, SI): 0.008, (SV, RS): 0.004, (SV, SB): 0.002, (SV, SI): 0.003,
       (KO, RS): 0.015, (KO, SI): 0.01, (JR, RS): 0.01, (JR, SB): 0.005, (JR, SI): 0.008}
for (p, c), v in RMA.items(): add(K3 + 'RMA_PCT', ix(p=p, c=c), '*', v)
for p, ly, gs, kr in zip(P, (0.5, 0.6, 0.4, 0.5), (0.002, 0.003, 0.001, 0.002), (0.9, 1, 0.8, 0.9)):
    add(K3 + 'LAYAK_RMA_PCT', ix(p=p), '*', ly); add(K3 + 'GARANSI_PCT_SERVIS', ix(p=p), '*', gs); add(K3 + 'KLAIM_RUSAK_DITERIMA', ix(p=p), '*', kr)
# pengiriman: rute armada sendiri
for c, dr, ps, km, bb, jt, tol in zip(C, (8, 2, 5), (0.7, 1, 0.8), (80, 60, 70), (0.12, 0.13, 0.12), (8, 6, 7), (75000, 50000, 60000)):
    add(K3 + 'DROP_RUTE', ix(c=c), '*', dr); add(K3 + 'PORSI_ARMADA_SENDIRI', ix(c=c), '*', ps); add(K3 + 'KM_RUTE', ix(c=c), '*', km)
    add(K3 + 'BBM_KM', ix(c=c), '*', bb); add(K3 + 'JAM_TRIP', ix(c=c), '*', jt); add(K3 + 'TOL_PER_TRIP', ix(c=c), '*', tol)
# pembelian impor: harga USD, kurs acuan PO, bea, angkut
addb(K3 + 'HARGA_USD_PO', ix(p=LP), (520, 502, 502))                                    # prinsipal menurunkan harga laptop Februari
for p, v in ((SV, 7000), (KO, 35), (JR, 150)): add(K3 + 'HARGA_USD_PO', ix(p=p), '*', v)
add(K3 + 'KURS_ACUAN_PO', '', '*', 16000)
for p, be, an in zip(P, (0.02, 0.01, 0.05, 0.025), (60000, 800000, 5000, 15000)):
    add(K3 + 'BEA_IMPOR_PCT', ix(p=p), '*', be); add(K3 + 'ANGKUT_IMPOR_UNIT', ix(p=p), '*', an)
# stok: waktu tunggu, siklus, pengaman, terima, opname, umur, NRV
for p, lt, sk, pd in zip(P, (30, 45, 30, 35), (14, 14, 14, 14), (10, 14, 10, 10)):
    add(K3 + 'LEAD_TIME_PRINSIPAL', ix(p=p), '*', lt); add(K3 + 'SIKLUS_PESAN_SKU', ix(p=p), '*', sk); add(K3 + 'HARI_PENGAMAN_DASAR', ix(p=p), '*', pd)
addb(K3 + 'HARI_STOK_TAMBAH', ix(p=JR), (0, 7, 0))                                       # Februari menambah stok jaringan untuk target sell-in
for p, rs, kr, op in zip(P, (0.002, 0.001, 0.003, 0.002), (0.001, 0.0005, 0.002, 0.001), (0.0005, 0.0002, 0.002, 0.001)):
    add(K3 + 'RUSAK_TERIMA_PCT', ix(p=p), '*', rs); add(K3 + 'KURANG_TERIMA_PCT', ix(p=p), '*', kr); add(K3 + 'SELISIH_OPNAME_PCT', ix(p=p), '*', op)
for p, u, n in zip(P, (0.08, 0.1, 0.15, 0.08), (0.15, 0.2, 0.3, 0.15)):
    add(K3 + 'PORSI_UMUR_LAMA', ix(p=p), '*', u); add(K3 + 'NRV_POTONGAN', ix(p=p), '*', n)
# price protection: laptop Februari (stok lama berhak sebagian), komponen Maret
addb(K3 + 'SELISIH_HARGA_PRINSIPAL', ix(p=LP), (0, 290000, 0)); add(K3 + 'PORSI_BERHAK_PP', ix(p=LP), '*', 0.8)
addb(K3 + 'SELISIH_HARGA_PRINSIPAL', ix(p=KO), (0, 0, 20000)); add(K3 + 'PORSI_BERHAK_PP', ix(p=KO), '*', 1)
# prinsipal: target sell-in dan rebate, MDF, backend special bid, klaim
for r, tg, tr, tol, ht in zip(RR, (6000, 4200), (0.02, 0.025), (0.02, 0.04), (45, 60)):
    add(K3 + 'TARGET_SELLIN', ix(r=r), '*', tg); add(K3 + 'TARIF_REBATE_TARGET', ix(r=r), '*', tr)
    add(K3 + 'KLAIM_DITOLAK_PCT', ix(r=r), '*', tol); add(K3 + 'HARI_TAGIH', ix(r=r), '*', ht)
for p, m, bb in zip(P, (40000, 500000, 3000, 15000), (60000, 1500000, 0, 20000)):
    add(K3 + 'MDF_UNIT', ix(p=p), '*', m)
    if bb: add(K3 + 'BACKEND_BID_UNIT', ix(p=p), '*', bb)
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ---------------------------------------------------------------- saldo awal dan neraca saldo pembuka
STOK = dict(zip(P, (2550, 140, 13500, 2200)))
HPP0 = dict(zip(P, (8550000, 113900000, 593000, 2475000)))
DAG = {p: STOK[p] * HPP0[p] for p in P}
USANG = {LP: F('0.08') * F('0.15'), SV: F('0.1') * F('0.2'), KO: F('0.15') * F('0.3'), JR: F('0.08') * F('0.15')}
O = dict(kas=6000000000, piutang=dict(zip(C, (16500000000, 11000000000, 9000000000))), ckpn=dict(zip(C, (60000000, 20000000, 25000000))),
         stok=STOK, dagang=DAG, penyisihan={p: round(DAG[p] * USANG[p]) for p in P},
         piut_pr=dict(zip(RR, (900000000, 420000000))), um_pr=dict(zip(RR, (0, 1000000000))), pembiayaan=(DAG[LP] + DAG[SV]) * F('0.6'),
         utang_bahan=28000000000, um_pelanggan=dict(zip(C, (0, 450000000, 0))), modal=20000000000)
SA = []
def sa(id_, idx, v): SA.append([id_, idx, num(v)])
GANTI_SA = {'L1.15.KAS', 'L1.14.PIUTANG', 'L1.14.CKPN_SALDO', 'L1.14.UM_PELANGGAN', 'L2.E1.STOK_UNIT', 'L2.E1.SALDO_DAGANG', 'L2.E1.PENYISIHAN_SALDO',
            'L2.E1.PIUTANG_PRINSIPAL', 'L2.E1.UM_PRINSIPAL', 'L2.E1.SALDO_PEMBIAYAAN', 'L1.14.UTANG_BAHAN', 'L1.13.MODAL', 'L1.13.SALDO_LABA',
            'L1.9.UTANG_GAJI', 'L1.9.UTANG_BPJS', 'L1.9.UTANG_THR'}
sa('L1.15.KAS', '', O['kas'])
for c in C: sa('L1.14.PIUTANG', ix(c=c), O['piutang'][c]); sa('L1.14.CKPN_SALDO', ix(c=c), O['ckpn'][c])
for p in P: sa('L2.E1.STOK_UNIT', ix(p=p), O['stok'][p]); sa('L2.E1.SALDO_DAGANG', ix(p=p), O['dagang'][p]); sa('L2.E1.PENYISIHAN_SALDO', ix(p=p), O['penyisihan'][p])
for r in RR: sa('L2.E1.PIUTANG_PRINSIPAL', ix(r=r), O['piut_pr'][r]); sa('L2.E1.UM_PRINSIPAL', ix(r=r), O['um_pr'][r])
sa('L2.E1.SALDO_PEMBIAYAAN', '', O['pembiayaan']); sa('L1.14.UTANG_BAHAN', '', O['utang_bahan'])
for c in C: sa('L1.14.UM_PELANGGAN', ix(c=c), O['um_pelanggan'][c])
sa('L1.13.MODAL', '', O['modal'])
# utang gaji, BPJS, dan THR per kelompok: OPS-31 diskalakan menurut jumlah karyawan
HC31 = {'LANGSUNG': 10, 'TIDAK_LANGSUNG': 3, 'STAF_PABRIK': 4, 'JUAL': 6, 'UMUM': 6}
GESER = {'L1.14.UTANG_LAIN': 600000000, 'L1.12.AKRUAL': 150000000, 'L1.13.SALDO_PPN': 1800000000, 'L1.12.PINJAMAN': None,
         'L1.9.LIAB_IMBALAN': 400000000, 'L1.12.PREPAID_SALDO': 30000000, 'L1.12.PROVISI': 20000000}
PINJ = {'kredit investasi': 1500000000, 'rekening koran': 0}
for r in sa31:
    if r['id'] in ('L1.9.UTANG_GAJI', 'L1.9.UTANG_BPJS', 'L1.9.UTANG_THR'):
        k = r['indeks'][2:]; sa(r['id'], r['indeks'], round(F(r['nilai']) * HC[k] / HC31[k], -3))
for r in sa31:                                      # sisa lapis umum dari OPS-31 (aset, pinjaman, pajak, akrual)
    if r['id'] in GANTI_SA: continue
    if r['id'] == 'L1.12.PINJAMAN': sa(r['id'], r['indeks'], PINJ[r['indeks'][2:]]); continue
    sa(r['id'], ganti(r['indeks']), GESER.get(r['id']) or r['nilai'])
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', 'L2.E1.SALDO_DAGANG': 'PERS_DAGANG',
         'L2.E1.PENYISIHAN_SALDO': 'PENYISIHAN_PERS', 'L2.E1.PIUTANG_PRINSIPAL': 'PIUTANG_PRINSIPAL', 'L2.E1.UM_PRINSIPAL': 'UM_PRINSIPAL',
         'L2.E1.SALDO_PEMBIAYAAN': 'UTANG_PEMBIAYAAN', 'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L1.11.ADP': 'ADP', 'L1.12.PINJAMAN': 'UTANG_BANK',
         'L1.12.PREPAID_SALDO': 'PREPAID', 'L1.12.AKRUAL': 'AKRUAL', 'L1.12.PROVISI': 'PROVISI', 'L1.12.ROU': 'ROU', 'L1.12.LIAB_SEWA': 'LIAB_SEWA',
         'L1.14.UTANG_BAHAN': 'UTANG_USAHA', 'L1.14.UTANG_LAIN': 'UTANG_LAIN', 'L1.14.UM_PELANGGAN': 'UM_JUAL', 'L1.14.UM_PEMASOK': 'UM_BELI',
         'L1.9.UTANG_GAJI': 'UTANG_GAJI', 'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR', 'L1.9.UTANG_BONUS': 'UTANG_BONUS',
         'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN', 'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.UTANG_PPH': 'UTANG_PPH',
         'L1.13.PAJAK_TANGGUHAN_SALDO': 'ASET_PAJAK_TANGGUHAN', 'L1.13.MODAL': 'MODAL', 'L1.13.AKUM_OCI': 'AKUM_OCI', 'L1.13.SALDO_LABA': 'SALDO_LABA'}
KREDIT = {'CKPN', 'PENYISIHAN_PERS', 'AKUM', 'UTANG_PEMBIAYAAN', 'UTANG_BANK', 'AKRUAL', 'PROVISI', 'LIAB_SEWA', 'UTANG_USAHA', 'UTANG_LAIN', 'UM_JUAL',
          'UTANG_GAJI', 'UTANG_BPJS', 'UTANG_THR', 'UTANG_BONUS', 'LIAB_IMBALAN', 'UTANG_PPN', 'UTANG_PPH', 'MODAL', 'AKUM_OCI', 'SALDO_LABA'}
TB = {}
for id_, idx, v in SA:
    if id_ == 'L2.E1.STOK_UNIT': continue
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
    assert not id_.startswith('L1.17.'), id_
    dims = [d for d in di[id_]['dimensi'].split(',') if d and d != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
    assert per == '*' or per in T
    for kv in (idx.split('|') if idx else []):
        d, a = kv.split('=', 1); assert (d, a) in angset, (id_, kv)
assert len({(a, b, c) for a, b, c, _ in IS}) == len(IS)
akun_ok = {r['kunci'] for r in rd(OUT + '/AKUN-TB.csv')}
for a, _ in TB0: assert a in akun_ok, a
ps = {r['id'] for r in rd(OUT + '/POS-SALDO.csv')}
for id_, idx, _ in SA: assert id_ in ps, id_
l3_asumsi = [i for i, r in reg.items() if r['lapis'] == '3' and r['tipe'] == 'ASUMSI']
terisi = {r[0] for r in IS}
print('isian', len(IS), '| saldo_awal', len(SA), '| tb_awal', len(TB0), 'jumlah', sum(v for _, v in TB0), '| saldo laba pembuka', num(laba))
print('ASUMSI lapis khusus diisi', len([i for i in l3_asumsi if i in terisi]), 'dari', len(l3_asumsi), '| tidak diisi:', [i for i in l3_asumsi if i not in terisi])
