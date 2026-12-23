"""Menulis masukan REKAAN OPS-27 (distributor barang dagang ke toko, proyek, dan grosir), tiga bulan BP Jan-Mar 2027.

Lapis umum berangkat dari masukan OPS-31 (disalin, kanal dan nama aset disesuaikan). Isian engine dan lapis khusus ditulis baru.
Isian ditulis pada lapis paling khusus: sel engine yang diisi lapis 3 lewat masuk_ke tidak diisi langsung.
Pakai: python3 -I tulis_masukan.py
"""
import csv, os
from fractions import Fraction as F

B = '/home/claude/backtest'
SUMBER = B + '/OPS-31/masukan'
OUT = B + '/OPS-27'
MAS = OUT + '/masukan'
os.makedirs(MAS, exist_ok=True)
T = ['2027-01', '2027-02', '2027-03']
K3, E = 'L3.OPS27.', 'L2.E1.'

P = ['barang cepat laku', 'barang menengah', 'barang lambat', 'barang proyek']
C = ['toko dan pengecer', 'proyek dan kontraktor', 'grosir']
RR = ['prinsipal utama', 'prinsipal pendukung']
S = ['terima', 'simpan', 'ambil dan kemas', 'muat dan kirim', 'retur']
BASIS = {'terima': 'BORONG', 'simpan': 'BULANAN', 'ambil dan kemas': 'JAM', 'muat dan kirim': 'JAM', 'retur': 'JAM'}
GANTI_ASET = {'perlengkapan toko baru': 'rak tambahan gudang'}
GANTI_SEWA = {'ruang pamer': 'gudang transit'}


def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)


def num(v):
    v = F(v)
    if v.denominator == 1: return str(v.numerator)
    return f"{float(v):.12f}".rstrip('0').rstrip('.')


def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())


def ganti(idx):
    for a, b in list(GANTI_ASET.items()) + list(GANTI_SEWA.items()): idx = idx.replace('=' + a, '=' + b)
    return idx


rd = lambda f: list(csv.DictReader(open(f, encoding='utf-8')))
ang31 = rd(SUMBER + '/anggota.csv'); is31 = rd(SUMBER + '/isian.csv'); sa31 = rd(SUMBER + '/saldo_awal.csv')

# ---------------------------------------------------------------- periode, anggota
W(MAS + '/periode.csv', ['periode', 'hari_kalender', 'status'], [[t, d, 'BP'] for t, d in zip(T, (31, 28, 31))])
ang = [['p', 'E1', p, ''] for p in P] + [['c', 'E1', c, ''] for c in C] + [['r', 'E1', r, ''] for r in RR]
ang += [['s', 'E1', s, f'L2.E1.BASIS_UPAH={BASIS[s]}'] for s in S]
for a in ang31:                                    # layanan, pool, dan seluruh dimensi lapis umum dari OPS-31
    if a['dimensi'] in 'pcrs' and a['lingkup'] == 'E1': continue
    nm = GANTI_ASET.get(a['anggota'], GANTI_SEWA.get(a['anggota'], a['anggota']))
    at = a['atribut']
    if nm == 'gudang transit': at = 'L1.12.TUJUAN_SEWA=PABRIK'
    ang.append([a['dimensi'], a['lingkup'], nm, at])
W(MAS + '/anggota.csv', ['dimensi', 'lingkup', 'anggota', 'atribut'], ang)

# ---------------------------------------------------------------- isian
IS = []
def add(id_, idx, per, v): IS.append([id_, idx, per, v if isinstance(v, str) else num(v)])
def addb(id_, idx, vs):                         # isian per bulan; sama semua bulan -> '*'
    if len(set(vs)) == 1: add(id_, idx, '*', vs[0])
    else:
        for t, v in zip(T, vs): add(id_, idx, t, v)

# lapis umum: salin OPS-31 kecuali baris berkanal (ditulis ulang di bawah) dan baris yang disesuaikan
UBAH_L1 = {'L1.8.LISTING', 'L1.14.DSO', 'L1.14.CKPN_PCT', 'L1.14.UM_PELANGGAN', 'L1.13.PORSI_KENA_PPN', 'L1.12.TUJUAN_SEWA', 'L1.12.BAYAR_SEWA',
           'L1.13.PPH25', 'L1.13.DIVIDEN', 'L1.9.HC_DASAR'}
for r in is31:
    if not r['id'].startswith('L1.') or r['id'] in UBAH_L1: continue
    add(r['id'], ganti(r['indeks']), r['periode'], r['nilai'])
for k, v in {'LANGSUNG': 8, 'TIDAK_LANGSUNG': 3, 'STAF_PABRIK': 4, 'JUAL': 8, 'UMUM': 6}.items(): add('L1.9.HC_DASAR', ix(k=k), '*', v)
add('L1.12.TUJUAN_SEWA', ix(l='gudang transit'), '*', 'PABRIK')
for t in T[1:]: add('L1.12.BAYAR_SEWA', ix(l='gudang transit'), t, 15000000)
for t in T: add('L1.13.PPH25', '', t, 15000000)
add('L1.13.DIVIDEN', '', '2027-03', 100000000)
for t in T: add('L1.8.LISTING', ix(c='toko dan pengecer'), t, 3000000)
for c, v in zip(C, (10, 45, 21)): add('L1.14.DSO', ix(c=c), '*', v)
add('L1.14.CKPN_PCT', ix(c='proyek dan kontraktor'), '*', 0.01); add('L1.14.CKPN_PCT', ix(c='grosir'), '*', 0.005)
for t, v in zip(T, (20000000, 25000000, 15000000)): add('L1.14.UM_PELANGGAN', ix(c='proyek dan kontraktor'), t, v)
for c in C: add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', 1)

# ---- engine: hanya sel yang TIDAK diisi lapis khusus
VOL = {  # unit dipesan per bulan (Jan, Feb, Mar); Maret turun sehingga kapasitas gudang sempat menganggur
    ('barang cepat laku', 'toko dan pengecer'): (12000, 11400, 9000), ('barang cepat laku', 'proyek dan kontraktor'): (1000, 950, 800),
    ('barang cepat laku', 'grosir'): (8000, 7600, 6200),
    ('barang menengah', 'toko dan pengecer'): (5000, 4800, 3900), ('barang menengah', 'proyek dan kontraktor'): (1500, 1450, 1150),
    ('barang menengah', 'grosir'): (3000, 2850, 2300),
    ('barang lambat', 'toko dan pengecer'): (1200, 1150, 950), ('barang lambat', 'proyek dan kontraktor'): (300, 280, 240),
    ('barang lambat', 'grosir'): (600, 570, 460),
    ('barang proyek', 'toko dan pengecer'): (200, 190, 160), ('barang proyek', 'proyek dan kontraktor'): (2500, 2400, 1900),
    ('barang proyek', 'grosir'): (300, 285, 230)}
for (p, c), vs in VOL.items():
    vs = vs[:2] + (round(vs[2] * 1.06),)
    for t, v in zip(T, vs): add(E + 'VOL_PESAN', ix(p=p, c=c), t, v)
add(E + 'PROMO_PCT', ix(p='barang cepat laku', c='toko dan pengecer'), '*', 0.01)
add(E + 'PROMO_PCT', ix(p='barang menengah', c='grosir'), '*', 0.015)
add(E + 'KOMISI_SALURAN_PCT', ix(c='grosir'), '*', 0.01)
for c, v in zip(C, (700, 1000, 900)): add(E + 'PERAWATAN_KM', ix(c=c), '*', v)
add(E + 'HARGA_BBM', '', '*', 10000)
KAPS = {  # shift, jam per shift, lini, kapasitas unit per jam, orang per lini, henti
    'terima': (1, 8, 2, 120, 2, 0.05), 'simpan': (1, 8, 1, 250, 2, 0), 'ambil dan kemas': (1, 8, 3, 75, 3, 0.1),
    'muat dan kirim': (1, 8, 2, 100, 4, 0.05), 'retur': (1, 8, 1, 10, 1, 0)}
for s, (sh, js, li, kj, ol, h) in KAPS.items():
    add(E + 'SHIFT', ix(s=s), '*', sh); add(E + 'JAM_SHIFT', ix(s=s), '*', js); add(E + 'LINI', ix(s=s), '*', li)
    add(E + 'KAP_JAM', ix(s=s), '*', kj); add(E + 'ORANG_PER_LINI', ix(s=s), '*', ol); add(E + 'BASIS_UPAH', ix(s=s), '*', BASIS[s])
    if h: add(E + 'HENTI_PCT', ix(s=s), '*', h)
for s, v in (('terima', 1), ('simpan', 1)): add(E + 'BOBOT_MASUK', ix(s=s), '*', v)
for s, v in (('ambil dan kemas', 1), ('muat dan kirim', 0.9)): add(E + 'BOBOT_KELUAR', ix(s=s), '*', v)
for s, v in (('retur', 1), ('simpan', 0.5)): add(E + 'BOBOT_RETUR', ix(s=s), '*', v)
add(E + 'TARIF_BORONG', ix(s='terima'), '*', 250)
JM = {'terima': (0.007, 0.008, 0.009, 0.012), 'simpan': (0.003, 0.004, 0.005, 0.008), 'ambil dan kemas': (0.011, 0.013, 0.016, 0.025),
      'muat dan kirim': (0.007, 0.009, 0.011, 0.02)}
JO = {'terima': (0.012, 0.015, 0.02, 0.03), 'simpan': (0.005, 0.006, 0.008, 0.012), 'ambil dan kemas': (0.03, 0.035, 0.045, 0.06),
      'retur': (0.15, 0.2, 0.25, 0.3)}            # jam orang muat dan kirim diisi lapis khusus (jam awak per unit)
for s, vs in JM.items():
    for p, v in zip(P, vs): add(E + 'JAM_MESIN_UNIT', ix(p=p, s=s), '*', v)
for s, vs in JO.items():
    for p, v in zip(P, vs): add(E + 'JAM_ORANG_UNIT', ix(p=p, s=s), '*', v)
add(E + 'HC_HARIAN', '', '*', 16)
for p, v in zip(P, (0.01, 0.02, 0.03, 0.08)): add(E + 'RUANG_UNIT', ix(p=p), '*', v)
add(E + 'KAP_RUANG', '', '*', 900); add(E + 'KAP_NORMAL', '', '*', 0.85)
add(E + 'HAPUS_PCT', ix(p='barang lambat'), '*', 0.005)
HBELI = {'barang cepat laku': (18500, 18500, 18900), 'barang menengah': (44500,) * 3, 'barang lambat': (82000,) * 3, 'barang proyek': (145000, 147000, 147000)}
for p in P:
    addb(E + 'HARGA_LOKAL', ix(p=p), HBELI[p])
for p, v in zip(P, (300, 600, 1000, 2000)): add(E + 'ONGKOS_MASUK', ix(p=p), '*', v)
PORSI_PR = {('barang cepat laku', 'prinsipal utama'): 1, ('barang menengah', 'prinsipal utama'): 0.7, ('barang menengah', 'prinsipal pendukung'): 0.3,
            ('barang lambat', 'prinsipal pendukung'): 1, ('barang proyek', 'prinsipal utama'): 0.5, ('barang proyek', 'prinsipal pendukung'): 0.5}
for (p, r), v in PORSI_PR.items(): add(E + 'PORSI_PRINSIPAL', ix(p=p, r=r), '*', v)
add(E + 'PP_UNIT', ix(p='barang menengah'), '2027-02', 1000)
for p, v in (('barang lambat', 0.3), ('barang proyek', 0.5)): add(E + 'PORSI_DIBIAYAI', ix(p=p), '*', v)
add(E + 'BUNGA_STOK_PCT', '', '*', 0.11)
for p, v in zip(P, (300, 300, 200, 500)): add(E + 'LUAS_PRODUK', ix(p=p), '*', v)
for t, v in zip(T, (40000000, 50000000, 30000000)): add(E + 'UM_PRINSIPAL', ix(r='prinsipal utama'), t, v)
add(E + 'PORSI_BERSAMA', '', '*', 1)
POOL = {'LISTRIK': 12000000, 'AIR': 3000000, 'PEML_ALAT': 5000000, 'PEML_BANG': 5000000, 'KEAMANAN': 7000000, 'MUTU': 3000000, 'ASURANSI_STOK': 3500000}
for g, v in POOL.items(): add(E + f'POOL_{g}_DASAR', '', '*', v)
for g, v in {'LISTRIK': 8000, 'AIR': 1500, 'PEML_ALAT': 5000}.items(): add(E + f'POOL_{g}_TARIF', '', '*', v)   # tarif pool mengikuti jam alat
for g, v in {'SDM tidak langsung': 0.2, 'listrik': 0.6, 'air dan utilitas': 0.5, 'pemeliharaan alat': 0.4}.items(): add(E + 'POOL_VAR_PCT', ix(g=g), '*', v)

# ---- lapis khusus OPS-27
for p, lt, sk, pd, tb in zip(P, (7, 10, 14, 21), (7, 7, 14, 14), (5, 5, 7, 7), ((0, 5, 0), (0, 0, 0), (0, 0, 0), (2, 2, 2))):
    add(K3 + 'LEAD_TIME_PRINSIPAL', ix(p=p), '*', lt); add(K3 + 'SIKLUS_PESAN_SKU', ix(p=p), '*', sk)
    add(K3 + 'HARI_PENGAMAN_DASAR', ix(p=p), '*', pd)
    if any(tb): addb(K3 + 'HARI_STOK_TAMBAH', ix(p=p), tb)
for p, a, b in zip(P, (0.005, 0.004, 0.006, 0.003), (0.003, 0.002, 0.002, 0.001)):
    add(K3 + 'RUSAK_TERIMA_PCT', ix(p=p), '*', a); add(K3 + 'KURANG_TERIMA_PCT', ix(p=p), '*', b)
for p, u, o, n in zip(P, (0.02, 0.05, 0.2, 0.1), (0.002, 0.002, 0.003, 0.001), (0.3, 0.3, 0.4, 0.3)):
    add(K3 + 'PORSI_UMUR_LAMA', ix(p=p), '*', u); add(K3 + 'SELISIH_OPNAME_PCT', ix(p=p), '*', o); add(K3 + 'NRV_POTONGAN', ix(p=p), '*', n)
HDAFTAR = {'barang cepat laku': (29500, 28500, 27500), 'barang menengah': (68000, 66000, 64000), 'barang lambat': (138000, 132000, 128000),
           'barang proyek': (228000, 218000, 212000)}
for p, vs in HDAFTAR.items():
    for c, v in zip(C, vs):
        if p == 'barang cepat laku' and c == 'toko dan pengecer': addb(K3 + 'HARGA_DAFTAR', ix(p=p, c=c), (29500, 29500, 30500))
        else: add(K3 + 'HARGA_DAFTAR', ix(p=p, c=c), '*', v)
for p in P:
    for c, v in zip(C, (0.02, 0.05, 0.07)): add(K3 + 'DISKON_PELANGGAN', ix(p=p, c=c), '*', v)
for c, vs in zip(C, ((3000, 2850, 2440), (150, 145, 127), (400, 380, 330))): addb(K3 + 'PESANAN_BULAN', ix(c=c), vs)
for c, v in zip(C, (0.01, 0.05, 0.02)): add(K3 + 'PORSI_TAHAN_KREDIT', ix(c=c), '*', v)
for p, v in zip(P, (0.98, 0.96, 0.92, 0.95)): add(K3 + 'PEMENUHAN_STOK', ix(p=p), '*', v)
for p, v in zip(P, (5, 10, 15, 40)): add(K3 + 'BERAT_UNIT', ix(p=p), '*', v)
for c, kg, dr, ps, km, bbm, jt, tol in zip(C, (2000, 4000, 4000), (20, 4, 6), (1, 0.8, 0.5), (60, 90, 50), (0.12, 0.2, 0.2), (8, 6, 5), (30000, 80000, 40000)):
    add(K3 + 'KAP_KG_ARMADA', ix(c=c), '*', kg); add(K3 + 'DROP_RUTE', ix(c=c), '*', dr); add(K3 + 'PORSI_ARMADA_SENDIRI', ix(c=c), '*', ps)
    add(K3 + 'KM_RUTE', ix(c=c), '*', km); add(K3 + 'BBM_KM', ix(c=c), '*', bbm); add(K3 + 'JAM_TRIP', ix(c=c), '*', jt)
    add(K3 + 'TOL_PER_TRIP', ix(c=c), '*', tol)
add(K3 + 'TARIF_KG_ANGKUT', ix(c='proyek dan kontraktor'), '*', 400); add(K3 + 'TARIF_KG_ANGKUT', ix(c='grosir'), '*', 350)
for p in P:
    add(K3 + 'RETUR_ALASAN_1', ix(p=p, c='toko dan pengecer'), '*', 0.005)
    add(K3 + 'RETUR_ALASAN_1', ix(p=p, c='grosir'), '*', 0.003)
for p, v in zip(P, (0.01, 0.008, 0.006, 0.012)):
    for c in C: add(K3 + 'RETUR_ALASAN_2', ix(p=p, c=c), '*', v)
for p, v in (('barang cepat laku', 0.01), ('barang menengah', 0.008), ('barang lambat', 0.015)): add(K3 + 'RETUR_ALASAN_3', ix(p=p, c='grosir'), '*', v)
for p, l, k in zip(P, (0.7, 0.6, 0.5, 0.6), (0.5, 0.5, 0.3, 0.4)):
    add(K3 + 'LAYAK_JUAL_PCT', ix(p=p), '*', l); add(K3 + 'KLAIM_RUSAK_DITERIMA', ix(p=p), '*', k)
for r, ct, tr, tol, ht in zip(RR, (1.05, 0.9), (0.02, 0.015), (0.05, 0.1), (45, 30)):
    add(K3 + 'CAPAI_TARGET', ix(r=r), '*', ct); add(K3 + 'TARIF_RABAT_TARGET', ix(r=r), '*', tr)
    add(K3 + 'KLAIM_DITOLAK_PCT', ix(r=r), '*', tol); add(K3 + 'HARI_TAGIH', ix(r=r), '*', ht)
add(K3 + 'INSENTIF_TARGET_UNIT', ix(p='barang cepat laku'), '*', 200); add(K3 + 'INSENTIF_TARGET_UNIT', ix(p='barang menengah'), '*', 500)
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ---------------------------------------------------------------- saldo awal dan neraca saldo pembuka
O = dict(kas=400000000, piutang=dict(zip(C, (260000000, 900000000, 320000000))), ckpn=dict(zip(C, (0, 9000000, 1600000))),
         stok=dict(zip(P, (13000, 6500, 2500, 3800))), dagang=dict(zip(P, (243100000, 293150000, 207500000, 558600000))),
         penyisihan=dict(zip(P, (1500000, 4500000, 17200000, 17300000))), piut_pr=dict(zip(RR, (55000000, 15000000))),
         um_pr=dict(zip(RR, (40000000, 0))), pembiayaan=350000000, utang_bahan=1000000000, um_pelanggan=dict(zip(C, (0, 18000000, 0))), modal=1000000000)
SA = []
def sa(id_, idx, v): SA.append([id_, idx, num(v)])
GANTI_SA = {'L1.15.KAS': None, 'L1.14.PIUTANG': None, 'L1.14.CKPN_SALDO': None, 'L1.14.UM_PELANGGAN': None, 'L2.E1.STOK_UNIT': None,
            'L2.E1.SALDO_DAGANG': None, 'L2.E1.PENYISIHAN_SALDO': None, 'L2.E1.PIUTANG_PRINSIPAL': None, 'L2.E1.UM_PRINSIPAL': None,
            'L2.E1.SALDO_PEMBIAYAAN': None, 'L1.14.UTANG_BAHAN': None, 'L1.13.MODAL': None, 'L1.13.SALDO_LABA': None}
sa('L1.15.KAS', '', O['kas'])
for c in C: sa('L1.14.PIUTANG', ix(c=c), O['piutang'][c]); sa('L1.14.CKPN_SALDO', ix(c=c), O['ckpn'][c])
for p in P: sa('L2.E1.STOK_UNIT', ix(p=p), O['stok'][p]); sa('L2.E1.SALDO_DAGANG', ix(p=p), O['dagang'][p]); sa('L2.E1.PENYISIHAN_SALDO', ix(p=p), O['penyisihan'][p])
for r in RR: sa('L2.E1.PIUTANG_PRINSIPAL', ix(r=r), O['piut_pr'][r]); sa('L2.E1.UM_PRINSIPAL', ix(r=r), O['um_pr'][r])
sa('L2.E1.SALDO_PEMBIAYAAN', '', O['pembiayaan']); sa('L1.14.UTANG_BAHAN', '', O['utang_bahan'])
for c in C: sa('L1.14.UM_PELANGGAN', ix(c=c), O['um_pelanggan'][c])
sa('L1.13.MODAL', '', O['modal'])
for r in sa31:                                      # sisa lapis umum dari OPS-31 (aset, pinjaman, SDM, pajak, akrual)
    if r['id'] in GANTI_SA: continue
    sa(r['id'], ganti(r['indeks']), r['nilai'])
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
    assert not id_.startswith('L1.17.') and id_ != 'L1.9.HC_KHUSUS', id_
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
