"""Menulis masukan REKAAN PRD-13 (usaha produksi dan pengolahan benih dengan penangkar kontrak), tiga bulan BP Jan-Mar 2027.

Lapis umum berangkat dari masukan OPS-31 (disalin; kanal, aset, sewa, SDM, pajak, dan modal kerja disesuaikan). Isian engine dan lapis khusus ditulis baru.
Isian ditulis pada lapis paling khusus: sel engine yang diisi lapis 3 lewat masuk_ke tidak diisi langsung.
Cerita: calon benih dibeli dari penangkar kontrak (luas tanam x hasil x lolos sertifikasi) dan sisanya dari petani dan pengepul dengan harga
harian yang disetarakan kering; dikeringkan, disortasi, diberi perlakuan, dikemas, lalu dijual ke kios tani, distributor cabang, dan
pabrik pakan. Februari puncak musim tanam (mesin pengering baru siap, sewa gudang cabang mulai); Maret permintaan benih turun sehingga
kapasitas gudang dan pengolahan sempat menganggur.
Pakai: python3 -I tulis_masukan.py
"""
import csv, os
from fractions import Fraction as F

B = '/home/claude/backtest'
SUMBER = B + '/OPS-31/masukan'
OUT = B + '/PRD-13'
MAS = OUT + '/masukan'
os.makedirs(MAS, exist_ok=True)
T = ['2027-01', '2027-02', '2027-03']
K3, E = 'L3.PRD13.', 'L2.E1.'

BPJ, KH, KOM, KEM = 'benih padi dan jagung', 'benih kedelai dan hortikultura', 'komoditas kering asalan', 'produk kemasan eceran'
P = [BPJ, KH, KOM, KEM]
KIOS, DIST, PAB = 'kios tani', 'distributor cabang', 'pabrik pakan dan industri'
C = [KIOS, DIST, PAB]
PEN, PET = 'penangkar kontrak', 'petani dan pengepul'
RR = [PEN, PET]
S = ['terima', 'simpan', 'ambil dan kemas', 'muat dan kirim', 'retur']
BASIS = {'terima': 'BORONG', 'simpan': 'BULANAN', 'ambil dan kemas': 'JAM', 'muat dan kirim': 'JAM', 'retur': 'JAM'}
GANTI = {'ruang pamer': 'gudang cabang', 'perlengkapan toko baru': 'mesin pengering baru'}


def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)


def num(v):
    v = F(v)
    if v.denominator == 1: return str(v.numerator)
    return f"{float(v):.12f}".rstrip('0').rstrip('.')


def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())


def ganti(idx):
    for a, b in GANTI.items(): idx = idx.replace('=' + a, '=' + b)
    return idx


rd = lambda f: list(csv.DictReader(open(f, encoding='utf-8')))
ang31 = rd(SUMBER + '/anggota.csv'); is31 = rd(SUMBER + '/isian.csv'); sa31 = rd(SUMBER + '/saldo_awal.csv')

# ---------------------------------------------------------------- periode, anggota
W(MAS + '/periode.csv', ['periode', 'hari_kalender', 'status'], [[t, d, 'BP'] for t, d in zip(T, (31, 28, 31))])
ang = [['p', 'E1', p, ''] for p in P] + [['c', 'E1', c, ''] for c in C] + [['r', 'E1', r, ''] for r in RR]
ang += [['s', 'E1', s, f'L2.E1.BASIS_UPAH={BASIS[s]}'] for s in S]
for a in ang31:                                    # layanan, pool, dan seluruh dimensi lapis umum dari OPS-31
    if a['dimensi'] in 'pcrs' and a['lingkup'] == 'E1': continue
    nm = GANTI.get(a['anggota'], a['anggota'])
    ang.append([a['dimensi'], a['lingkup'], nm, a['atribut']])
W(MAS + '/anggota.csv', ['dimensi', 'lingkup', 'anggota', 'atribut'], ang)

# ---------------------------------------------------------------- isian
IS = []
def add(id_, idx, per, v): IS.append([id_, idx, per, v if isinstance(v, str) else num(v)])
def addb(id_, idx, vs):                         # isian per bulan; sama semua bulan -> '*'
    if len(set(vs)) == 1: add(id_, idx, '*', vs[0])
    else:
        for t, v in zip(T, vs): add(id_, idx, t, v)

# lapis umum: salin OPS-31 kecuali baris berkanal (ditulis ulang di bawah) dan baris yang disesuaikan
UBAH_L1 = {'L1.8.LISTING', 'L1.14.DSO', 'L1.14.CKPN_PCT', 'L1.14.UM_PELANGGAN', 'L1.13.PORSI_KENA_PPN', 'L1.13.PPH25', 'L1.13.DIVIDEN', 'L1.9.HC_DASAR',
           'L1.14.DPO_BAHAN', 'L1.12.KAS_MIN', 'L1.8.PROMOSI_DASAR', 'L1.13.PORSI_PPN_MASUKAN', 'L1.12.PLAFON', 'L1.11.CAPEX'}
for r in is31:
    if not r['id'].startswith('L1.') or r['id'] in UBAH_L1: continue
    add(r['id'], ganti(r['indeks']), r['periode'], r['nilai'])
for k, v in {'LANGSUNG': 14, 'TIDAK_LANGSUNG': 4, 'STAF_PABRIK': 4, 'JUAL': 8, 'UMUM': 7}.items(): add('L1.9.HC_DASAR', ix(k=k), '*', v)
add('L1.11.CAPEX', ix(a='mesin pengering baru'), '2027-01', 150000000); add('L1.11.CAPEX', ix(a='mesin pengering baru'), '2027-02', 350000000)
for t in T: add('L1.13.PPH25', '', t, 30000000)
add('L1.13.DIVIDEN', '', '2027-03', 150000000)
add('L1.8.PROMOSI_DASAR', '', '*', 20000000)                    # demplot dan temu tani
add('L1.14.DPO_BAHAN', '', '*', 14)
add('L1.12.KAS_MIN', '', '*', 400000000)
add('L1.12.PLAFON', ix(f='rekening koran'), '*', 1500000000)
add('L1.13.PORSI_PPN_MASUKAN', '', '*', 0.3)
for c, v in zip(C, (21, 30, 14)): add('L1.14.DSO', ix(c=c), '*', v)
for c, v in ((KIOS, 0.01), (DIST, 0.005)): add('L1.14.CKPN_PCT', ix(c=c), '*', v)
for t, v in zip(T, (40000000, 60000000, 25000000)): add('L1.14.UM_PELANGGAN', ix(c=DIST), t, v)   # uang muka pesanan distributor
for c, v in zip(C, (0.1, 0.1, 0.5)): add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', v)   # benih sebagian besar tidak dipungut PPN

# ---- engine: hanya sel yang TIDAK diisi lapis khusus
PEM = {BPJ: (0.98, 0.97, None), KH: (0.97, 0.96, None), KOM: (None, None, 0.99), KEM: (0.98, 0.98, None)}
for p, vs in PEM.items():
    for c, v in zip(C, vs):
        if v: add(E + 'PEMENUHAN', ix(p=p, c=c), '*', v)
add(E + 'KOMISI_SALURAN_PCT', ix(c=DIST), '*', 0.02)               # komisi distributor cabang
for c, v in zip(C, (500, 3000, 10000)): add(E + 'UKURAN_DROP', ix(c=c), '*', v)
for c, v in zip(C, (1, 0.5, 0)):
    if v: add(E + 'PORSI_SENDIRI', ix(c=c), '*', v)
for c, v in ((KIOS, 4), (DIST, 1)): add(E + 'DROP_TRIP', ix(c=c), '*', v)
for c, v in ((KIOS, 4000), (DIST, 8000)): add(E + 'KAP_MUAT', ix(c=c), '*', v)
for c, v in ((KIOS, 90), (DIST, 140)): add(E + 'KM_TRIP', ix(c=c), '*', v)
for c, v in ((KIOS, 0.12), (DIST, 0.16)): add(E + 'LITER_KM', ix(c=c), '*', v)
for c, v in ((KIOS, 700), (DIST, 900)): add(E + 'PERAWATAN_KM', ix(c=c), '*', v)
add(E + 'TOL_TRIP', ix(c=DIST), '*', 60000)
for c, v in ((DIST, 220), (PAB, 120)): add(E + 'TARIF_ANGKUT', ix(c=c), '*', v)
add(E + 'HARGA_BBM', '', '*', 10000)
# pengganjal dicabut Des 2026 (kerja/PENJAGA-PEMBAGI.md bagian 4 no. 3-4; TRIP dan UTIL_RUANG kini dijaga): drop per trip dan muatan
# pabrik pakan (tanpa armada sendiri) serta ruang simpan per kg dan kapasitas ruang tidak diisi; utilisasi ruang = nol, faktor serap dari aktivitas
KAPS = {  # shift, jam per shift, lini, kapasitas kg per jam, orang per lini, henti
    'terima': (1, 8, 2, 850, 3, 0.05), 'simpan': (1, 8, 1, 1650, 3, 0), 'ambil dan kemas': (1, 8, 2, 750, 4, 0.1),
    'muat dan kirim': (1, 8, 2, 700, 4, 0.05), 'retur': (1, 8, 1, 50, 1, 0)}
for s, (sh, js, li, kj, ol, h) in KAPS.items():
    add(E + 'SHIFT', ix(s=s), '*', sh); add(E + 'JAM_SHIFT', ix(s=s), '*', js); add(E + 'LINI', ix(s=s), '*', li)
    add(E + 'KAP_JAM', ix(s=s), '*', kj); add(E + 'ORANG_PER_LINI', ix(s=s), '*', ol)
    if h: add(E + 'HENTI_PCT', ix(s=s), '*', h)
for s, v in (('terima', 1), ('simpan', 1)): add(E + 'BOBOT_MASUK', ix(s=s), '*', v)
for s, v in (('ambil dan kemas', 1), ('muat dan kirim', 1)): add(E + 'BOBOT_KELUAR', ix(s=s), '*', v)
for s, v in (('retur', 1), ('simpan', 0.5)): add(E + 'BOBOT_RETUR', ix(s=s), '*', v)
add(E + 'TARIF_BORONG', ix(s='terima'), '*', 15)
JM = {'terima': (0.0011, 0.0013, 0.0010, 0.0015), 'simpan': (0.0005, 0.0006, 0.0004, 0.0006), 'ambil dan kemas': (0.0012, 0.0014, 0.0009, 0.0026),
      'muat dan kirim': (0.0010, 0.0011, 0.0009, 0.0012)}
JO = {'terima': (0.003, 0.0035, 0.0025, 0.004), 'simpan': (0.0012, 0.0015, 0.001, 0.0015), 'ambil dan kemas': (0.0035, 0.0043, 0.0026, 0.0078),
      'muat dan kirim': (0.003, 0.0035, 0.0025, 0.004), 'retur': (0.04, 0.05, 0.03, 0.05)}
for s, vs in JM.items():
    for p, v in zip(P, vs): add(E + 'JAM_MESIN_UNIT', ix(p=p, s=s), '*', v)
for s, vs in JO.items():
    for p, v in zip(P, vs): add(E + 'JAM_ORANG_UNIT', ix(p=p, s=s), '*', v)
add(E + 'HC_HARIAN', '', '*', 30)
add(E + 'KAP_NORMAL', '', '*', 0.85)
PORSI_PR = {(BPJ, PEN): 0.7, (BPJ, PET): 0.3, (KH, PEN): 0.4, (KH, PET): 0.6, (KOM, PEN): 0.3, (KOM, PET): 0.7, (KEM, PEN): 1}
for (p, r), v in PORSI_PR.items(): add(E + 'PORSI_PRINSIPAL', ix(p=p, r=r), '*', v)
for p, v in zip(P, (600, 300, 1200, 100)): add(E + 'LUAS_PRODUK', ix(p=p), '*', v)
add(E + 'PORSI_BERSAMA', '', '*', 1)
POOL = {'LISTRIK': 18000000, 'AIR': 3000000, 'PEML_ALAT': 9000000, 'PEML_BANG': 6000000, 'KEAMANAN': 10000000, 'MUTU': 8000000, 'ASURANSI_STOK': 4000000}
for g, v in POOL.items(): add(E + f'POOL_{g}_DASAR', '', '*', v)
for g, v in {'LISTRIK': 3000, 'AIR': 300, 'PEML_ALAT': 1500}.items(): add(E + f'POOL_{g}_TARIF', '', '*', v)   # tarif pool mengikuti jam alat
for g, v in {'SDM tidak langsung': 0.2, 'listrik': 0.4, 'air dan utilitas': 0.5, 'pemeliharaan alat': 0.4}.items(): add(E + 'POOL_VAR_PCT', ix(g=g), '*', v)

# ---- lapis khusus PRD-13
# permintaan per produk dan kanal (kg): Februari puncak tanam, Maret benih turun
DEM = {(BPJ, KIOS): (30000, 34000, 18000), (BPJ, DIST): (45000, 50000, 27000), (KH, KIOS): (8000, 9000, 6000), (KH, DIST): (10000, 11000, 7000),
       (KOM, PAB): (150000, 140000, 150000), (KEM, KIOS): (2000, 2200, 1600), (KEM, DIST): (1500, 1600, 1200)}
for (p, c), vs in DEM.items(): addb(K3 + 'PERMINTAAN_KG', ix(p=p, c=c), vs)
# harga daftar dan diskon
HD = {(BPJ, KIOS): 18000, (BPJ, DIST): 16500, (KH, KIOS): 32000, (KH, DIST): 29500, (KEM, KIOS): 48000, (KEM, DIST): 44000}
for (p, c), v in HD.items(): add(K3 + 'HARGA_DAFTAR', ix(p=p, c=c), '*', v)
addb(K3 + 'HARGA_DAFTAR', ix(p=KOM, c=PAB), (7800, 8000, 7700))
for p in (BPJ, KH, KEM):
    add(K3 + 'DISKON_PELANGGAN', ix(p=p, c=KIOS), '*', 0.02); add(K3 + 'DISKON_PELANGGAN', ix(p=p, c=DIST), '*', 0.05)
add(K3 + 'DISKON_PELANGGAN', ix(p=KOM, c=PAB), '*', 0.005)
# retur dan uji ulang retur
for (p, c), v in {(BPJ, KIOS): 0.03, (BPJ, DIST): 0.02, (KH, KIOS): 0.03, (KH, DIST): 0.02, (KOM, PAB): 0.005, (KEM, KIOS): 0.02, (KEM, DIST): 0.01}.items():
    add(K3 + 'TINGKAT_RETUR', ix(p=p, c=c), '*', v)
for p, v in zip(P, (0.6, 0.5, 0.8, 0.7)): add(K3 + 'DAYA_KECAMBAH_RETUR', ix(p=p), '*', v)
# kontrak penangkar: luas, hasil, lolos sertifikasi, harga kontrak
# hanya benih bersertifikat punya kontrak penangkar; komoditas asalan dan kemasan eceran tanpa kontrak (dibeli harga harian).
# Pengganjal dicabut Des 2026 (PENJAGA-PEMBAGI bagian 4 no. 1; LOLOS_SERT kini dijaga): luas, hasil, luas lolos, dan harga kontrak
# komoditas (5 ha, lolos 100%) dan kemasan eceran (1 ha) tidak diisi.
for p, lk, yl, ll in zip((BPJ, KH), ((15, 18, 10), (4, 5, 3)), (5000, 2000), ((13, 16, 9), (3.6, 4.5, 2.7))):
    addb(K3 + 'LUAS_KONTRAK', ix(p=p), lk); add(K3 + 'YIELD_RENCANA', ix(p=p), '*', yl); addb(K3 + 'LUAS_LOLOS', ix(p=p), ll)
for p, v in zip((BPJ, KH), (7800, 13000)): add(K3 + 'HARGA_KONTRAK_KG', ix(p=p), '*', v)
for p, vs in zip(P, ((7000, 7200, 6900), (12000, 12000, 12000), (4600, 4800, 4500), (21000, 21000, 21000))): addb(K3 + 'HARGA_HARIAN_KG', ix(p=p), vs)
for p, kt, ks in zip(P, (0.22, 0.18, 0.25, 0.10), (0.12, 0.11, 0.15, 0.10)):
    add(K3 + 'KADAR_AIR_TERIMA', ix(p=p), '*', kt); add(K3 + 'KADAR_AIR_STANDAR', ix(p=p), '*', ks)
# uang muka dan benih sumber untuk penangkar (saldo akhir bulan)
addb(K3 + 'UANG_MUKA_KONTRAK', ix(r=PEN), (250000000, 300000000, 150000000)); add(K3 + 'UANG_MUKA_KONTRAK', ix(r=PET), '*', 20000000)
addb(K3 + 'BENIH_SUMBER_KG', ix(r=PEN), (2000, 2500, 1000)); add(K3 + 'HARGA_BENIH_SUMBER', ix(r=PEN), '*', 12000)
# pengolahan: pengeringan, sortasi, perlakuan, kemas, pindah gudang
for p, ka, kb, rs in zip(P, (0.22, 0.18, 0.25, 0.10), (0.11, 0.10, 0.15, 0.10), (0.90, 0.85, 0.97, 1)):
    add(K3 + 'KADAR_AIR_AWAL', ix(p=p), '*', ka); add(K3 + 'KADAR_AIR_AKHIR', ix(p=p), '*', kb); add(K3 + 'RENDEMEN_SORTASI', ix(p=p), '*', rs)
for p, en, pl, km, an in zip(P, (250, 300, 180, 0), (450, 700, 0, 0), (350, 500, 60, 1800), (120, 150, 80, 100)):
    if en: add(K3 + 'ENERGI_KG', ix(p=p), '*', en)
    if pl: add(K3 + 'PERLAKUAN_KG', ix(p=p), '*', pl)
    add(K3 + 'KEMASAN_KG', ix(p=p), '*', km); add(K3 + 'ANGKUT_PINDAH_KG', ix(p=p), '*', an)
# penerimaan dan stok
for p, a, b in zip(P, (0.005, 0.006, 0.004, 0.002), (0.003, 0.003, 0.006, 0.001)):
    add(K3 + 'RUSAK_TERIMA_PCT', ix(p=p), '*', a); add(K3 + 'KURANG_TERIMA_PCT', ix(p=p), '*', b)
for p, lt, sk, pd, tb in zip(P, (10, 14, 3, 7), (7, 14, 3, 7), (7, 10, 3, 5), ((0, 5, 0), (0, 3, 0), (0, 0, 0), (0, 0, 0))):
    add(K3 + 'LEAD_TIME_PRINSIPAL', ix(p=p), '*', lt); add(K3 + 'SIKLUS_PESAN_SKU', ix(p=p), '*', sk)
    add(K3 + 'HARI_PENGAMAN_DASAR', ix(p=p), '*', pd)
    if any(tb): addb(K3 + 'HARI_STOK_TAMBAH', ix(p=p), tb)
for p, o, h in zip(P, (0.002, 0.002, 0.005, 0.001), (0.004, 0.006, 0.002, 0.005)):
    add(K3 + 'SELISIH_OPNAME_PCT', ix(p=p), '*', o); add(K3 + 'HAPUS_KADALUWARSA', ix(p=p), '*', h)
# mutu stok: umur, daya kecambah, NRV
# komoditas tidak diuji kecambah: daya kecambah dan minimum tidak diisi (pengganjal daya = minimum dicabut Des 2026,
# PENJAGA-PEMBAGI bagian 4 no. 2; PORSI_GAGAL_UJI kini dijaga)
for p, lu, dk, dm, nrv in zip(P, (0.03, 0.05, 0, 0.04), (0.84, 0.78, None, 0.88), (0.85, 0.80, None, 0.85), (0.5, 0.6, 0.2, 0.5)):
    if lu: add(K3 + 'PORSI_LEWAT_UMUR', ix(p=p), '*', lu)
    if dk is not None: add(K3 + 'DAYA_KECAMBAH_PCT', ix(p=p), '*', dk); add(K3 + 'DAYA_MINIMUM_PCT', ix(p=p), '*', dm)
    add(K3 + 'NRV_POTONGAN', ix(p=p), '*', nrv)
# kiriman pusat ke cabang menurut surat jalan (memo; pembandingnya baris aktual)
for c, vs in ((KIOS, (40000, 45000, 26000)), (DIST, (56000, 62000, 35000))): addb(K3 + 'KG_KIRIM_CABANG', ix(c=c), vs)
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ---------------------------------------------------------------- saldo awal dan neraca saldo pembuka
O = dict(kas=1500000000, piutang=dict(zip(C, (620000000, 1050000000, 560000000))), ckpn=dict(zip(C, (6200000, 5250000, 0))),
         stok=dict(zip(P, (62000, 24000, 42000, 2600))), dagang=dict(zip(P, (706800000, 458400000, 268800000, 60840000))),
         penyisihan=dict(zip(P, (14840000, 20630000, 0, 1220000))), um_pr=dict(zip(RR, (200000000, 15000000))),
         utang_bahan=1000000000, um_pelanggan=dict(zip(C, (0, 30000000, 0))), modal=1500000000)
SA = []
def sa(id_, idx, v): SA.append([id_, idx, num(v)])
GANTI_SA = {'L1.15.KAS', 'L1.14.PIUTANG', 'L1.14.CKPN_SALDO', 'L1.14.UM_PELANGGAN', 'L2.E1.STOK_UNIT', 'L2.E1.SALDO_DAGANG', 'L2.E1.PENYISIHAN_SALDO',
            'L2.E1.PIUTANG_PRINSIPAL', 'L2.E1.UM_PRINSIPAL', 'L2.E1.SALDO_PEMBIAYAAN', 'L1.14.UTANG_BAHAN', 'L1.13.MODAL', 'L1.13.SALDO_LABA'}
sa('L1.15.KAS', '', O['kas'])
for c in C: sa('L1.14.PIUTANG', ix(c=c), O['piutang'][c]); sa('L1.14.CKPN_SALDO', ix(c=c), O['ckpn'][c])
for p in P: sa('L2.E1.STOK_UNIT', ix(p=p), O['stok'][p]); sa('L2.E1.SALDO_DAGANG', ix(p=p), O['dagang'][p]); sa('L2.E1.PENYISIHAN_SALDO', ix(p=p), O['penyisihan'][p])
for r in RR: sa('L2.E1.UM_PRINSIPAL', ix(r=r), O['um_pr'][r])
sa('L1.14.UTANG_BAHAN', '', O['utang_bahan'])
for c in C: sa('L1.14.UM_PELANGGAN', ix(c=c), O['um_pelanggan'][c])
sa('L1.13.MODAL', '', O['modal'])
GESER = {'L1.14.UTANG_LAIN': 150000000, 'L1.12.AKRUAL': 20000000, 'L1.13.SALDO_PPN': 20000000}   # disesuaikan dengan skala paket ini
for r in sa31:                                      # sisa lapis umum dari OPS-31 (aset, pinjaman, SDM, pajak, akrual)
    if r['id'] in GANTI_SA: continue
    sa(r['id'], ganti(r['indeks']), GESER.get(r['id'], r['nilai']))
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
