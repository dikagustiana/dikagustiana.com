"""Menulis masukan REKAAN OPS-30 (jaringan toko ritel swalayan dengan pusat distribusi sendiri), tiga bulan BP Jan-Mar 2027.

Lapis umum berangkat dari masukan OPS-31 (disalin; kanal, aset, sewa, SDM, dan modal kerja disesuaikan). Isian engine dan lapis khusus ditulis baru.
Isian ditulis pada lapis paling khusus: sel engine yang diisi lapis 3 lewat masuk_ke tidak diisi langsung.
Cerita: tiga format toko (minimarket, swalayan, gerai segar) dipasok satu pusat distribusi; satu minimarket baru buka Februari
(perlengkapan toko baru dan sewa toko baru); Maret struk per hari turun sehingga kapasitas pusat distribusi sempat menganggur.
Pakai: python3 -I tulis_masukan.py
"""
import csv, os
from fractions import Fraction as F

B = '/home/claude/backtest'
SUMBER = B + '/OPS-31/masukan'
OUT = B + '/OPS-30'
MAS = OUT + '/masukan'
os.makedirs(MAS, exist_ok=True)
T = ['2027-01', '2027-02', '2027-03']
K3, E = 'L3.OPS30.', 'L2.E1.'

P = ['barang kering', 'barang segar', 'barang berpendingin', 'barang dagang lain']
C = ['minimarket', 'swalayan', 'gerai segar']
RR = ['pemasok utama', 'pemasok pendukung']
S = ['terima', 'simpan', 'ambil dan kemas', 'muat dan kirim', 'retur']
BASIS = {'terima': 'BORONG', 'simpan': 'BULANAN', 'ambil dan kemas': 'JAM', 'muat dan kirim': 'JAM', 'retur': 'JAM'}
GANTI_SEWA = {'ruang pamer': 'toko baru'}


def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)


def num(v):
    v = F(v)
    if v.denominator == 1: return str(v.numerator)
    return f"{float(v):.12f}".rstrip('0').rstrip('.')


def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())


def ganti(idx):
    for a, b in GANTI_SEWA.items(): idx = idx.replace('=' + a, '=' + b)
    return idx


rd = lambda f: list(csv.DictReader(open(f, encoding='utf-8')))
ang31 = rd(SUMBER + '/anggota.csv'); is31 = rd(SUMBER + '/isian.csv'); sa31 = rd(SUMBER + '/saldo_awal.csv')

# ---------------------------------------------------------------- periode, anggota
W(MAS + '/periode.csv', ['periode', 'hari_kalender', 'status'], [[t, d, 'BP'] for t, d in zip(T, (31, 28, 31))])
ang = [['p', 'E1', p, ''] for p in P] + [['c', 'E1', c, ''] for c in C] + [['r', 'E1', r, ''] for r in RR]
ang += [['s', 'E1', s, f'L2.E1.BASIS_UPAH={BASIS[s]}'] for s in S]
for a in ang31:                                    # layanan, pool, dan seluruh dimensi lapis umum dari OPS-31
    if a['dimensi'] in 'pcrs' and a['lingkup'] == 'E1': continue
    nm = GANTI_SEWA.get(a['anggota'], a['anggota'])
    at = a['atribut']
    if nm == 'perlengkapan toko baru': at = 'L1.11.TUJUAN=JUAL'          # rak, kasir, dan pendingin toko baru: beban penjualan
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
UBAH_L1 = {'L1.8.LISTING', 'L1.14.DSO', 'L1.14.CKPN_PCT', 'L1.14.UM_PELANGGAN', 'L1.13.PORSI_KENA_PPN', 'L1.12.BAYAR_SEWA', 'L1.11.TUJUAN',
           'L1.13.PPH25', 'L1.13.DIVIDEN', 'L1.9.HC_DASAR', 'L1.14.DPO_BAHAN', 'L1.12.KAS_MIN', 'L1.8.PROMOSI_DASAR', 'L1.13.PORSI_PPN_MASUKAN'}
for r in is31:
    if not r['id'].startswith('L1.') or r['id'] in UBAH_L1: continue
    add(r['id'], ganti(r['indeks']), r['periode'], r['nilai'])
for k, v in {'LANGSUNG': 10, 'TIDAK_LANGSUNG': 3, 'STAF_PABRIK': 4, 'JUAL': 5, 'UMUM': 7}.items(): add('L1.9.HC_DASAR', ix(k=k), '*', v)
for a, v in (('rak dan alat angkut gudang', 'PABRIK'), ('perlengkapan toko baru', 'JUAL'), ('kendaraan operasional lama', 'JUAL'), ('peralatan kantor', 'UMUM')):
    add('L1.11.TUJUAN', ix(a=a), '*', v)
for t in T[1:]: add('L1.12.BAYAR_SEWA', ix(l='toko baru'), t, 15000000)
for t in T: add('L1.13.PPH25', '', t, 25000000)
add('L1.13.DIVIDEN', '', '2027-03', 200000000)
add('L1.8.PROMOSI_DASAR', '', '*', 30000000)
add('L1.14.DPO_BAHAN', '', '*', 21)
add('L1.12.KAS_MIN', '', '*', 400000000)
add('L1.13.PORSI_PPN_MASUKAN', '', '*', 0.7)
for c, v in zip(C, (1, 2, 1)): add('L1.14.DSO', ix(c=c), '*', v)                 # penjualan kartu dan dompet digital cair 1-2 hari
for t, v in zip(T, (25000000, 30000000, 20000000)): add('L1.14.UM_PELANGGAN', ix(c='swalayan'), t, v)   # voucer belanja terjual belum ditukar
for c, v in zip(C, (0.8, 0.75, 0.3)): add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', v)   # bahan pokok dan barang segar tidak kena PPN

# ---- engine: hanya sel yang TIDAK diisi lapis khusus
for p, c, v in (('barang kering', 'minimarket', 0.002), ('barang segar', 'swalayan', 0.004), ('barang berpendingin', 'swalayan', 0.003),
                ('barang dagang lain', 'minimarket', 0.002), ('barang dagang lain', 'swalayan', 0.003), ('barang segar', 'gerai segar', 0.005)):
    add(E + 'RETUR_PCT', ix(p=p, c=c), '*', v)
for p, v in zip(P, (0.8, 0.3, 0.5, 0.8)): add(E + 'LAYAK_PCT', ix(p=p), '*', v)
for c, v in zip(C, (0.006, 0.007, 0.005)): add(E + 'KOMISI_SALURAN_PCT', ix(c=c), '*', v)   # biaya pedagang kartu dan dompet digital
for c, v in zip(C, (1500, 2500, 800)): add(E + 'UKURAN_DROP', ix(c=c), '*', v)          # unit per kunjungan toko
for c, v in zip(C, (1, 1, 0.6)): add(E + 'PORSI_SENDIRI', ix(c=c), '*', v)
for c, v in zip(C, (3500, 5000, 2500)): add(E + 'KAP_MUAT', ix(c=c), '*', v)
add(E + 'TARIF_ANGKUT', ix(c='gerai segar'), '*', 450)
for c, v in zip(C, (600, 800, 700)): add(E + 'PERAWATAN_KM', ix(c=c), '*', v)
add(E + 'HARGA_BBM', '', '*', 10000)
KAPS = {  # shift, jam per shift, lini, kapasitas unit per jam, orang per lini, henti
    'terima': (1, 8, 2, 800, 3, 0.05), 'simpan': (1, 8, 1, 1400, 3, 0), 'ambil dan kemas': (2, 7, 3, 300, 4, 0.1),
    'muat dan kirim': (1, 8, 2, 700, 4, 0.05), 'retur': (1, 8, 1, 20, 1, 0)}
for s, (sh, js, li, kj, ol, h) in KAPS.items():
    add(E + 'SHIFT', ix(s=s), '*', sh); add(E + 'JAM_SHIFT', ix(s=s), '*', js); add(E + 'LINI', ix(s=s), '*', li)
    add(E + 'KAP_JAM', ix(s=s), '*', kj); add(E + 'ORANG_PER_LINI', ix(s=s), '*', ol); add(E + 'BASIS_UPAH', ix(s=s), '*', BASIS[s])
    if h: add(E + 'HENTI_PCT', ix(s=s), '*', h)
for s, v in (('terima', 1), ('simpan', 1)): add(E + 'BOBOT_MASUK', ix(s=s), '*', v)
for s, v in (('ambil dan kemas', 1), ('muat dan kirim', 1)): add(E + 'BOBOT_KELUAR', ix(s=s), '*', v)
for s, v in (('retur', 1), ('simpan', 0.5)): add(E + 'BOBOT_RETUR', ix(s=s), '*', v)
add(E + 'TARIF_BORONG', ix(s='terima'), '*', 60)
JM = {'terima': (0.0012, 0.0015, 0.0014, 0.0013), 'simpan': (0.0005, 0.0007, 0.0009, 0.0006), 'ambil dan kemas': (0.002, 0.003, 0.0025, 0.0022),
      'muat dan kirim': (0.0011, 0.0013, 0.0013, 0.0012)}
JO = {'terima': (0.003, 0.004, 0.0035, 0.003), 'simpan': (0.0015, 0.002, 0.0025, 0.0015), 'ambil dan kemas': (0.008, 0.014, 0.01, 0.009),
      'retur': (0.05, 0.08, 0.06, 0.05)}            # jam orang muat dan kirim diisi lapis khusus (jam awak per unit)
for s, vs in JM.items():
    for p, v in zip(P, vs): add(E + 'JAM_MESIN_UNIT', ix(p=p, s=s), '*', v)
for s, vs in JO.items():
    for p, v in zip(P, vs): add(E + 'JAM_ORANG_UNIT', ix(p=p, s=s), '*', v)
add(E + 'HC_HARIAN', '', '*', 40)
add(E + 'KAP_NORMAL', '', '*', 0.85)
for p, v in zip(P, (300, 250, 350, 100)): add(E + 'ONGKOS_MASUK', ix(p=p), '*', v)
for p, v in zip(P, (0.01, 0.0, 0.0, 0.03)):
    if v: add(E + 'USANG_PCT', ix(p=p), '*', v)
for p, v in (('barang kering', 0.3), ('barang dagang lain', 0.4)): add(E + 'NRV_POTONG_PCT', ix(p=p), '*', v)
PORSI_PR = {('barang kering', 'pemasok utama'): 0.8, ('barang kering', 'pemasok pendukung'): 0.2, ('barang segar', 'pemasok pendukung'): 1,
            ('barang berpendingin', 'pemasok utama'): 1, ('barang dagang lain', 'pemasok utama'): 0.5, ('barang dagang lain', 'pemasok pendukung'): 0.5}
for (p, r), v in PORSI_PR.items(): add(E + 'PORSI_PRINSIPAL', ix(p=p, r=r), '*', v)
for p, v in zip(P, (0.3, 0.0, 0.5, 0.2)):
    if v: add(E + 'KLAIM_RUSAK_PCT', ix(p=p), '*', v)
for r, tol, ht in zip(RR, (0.03, 0.08), (30, 45)): add(E + 'TOLAK_PCT', ix(r=r), '*', tol); add(E + 'HARI_TAGIH_KLAIM', ix(r=r), '*', ht)
add(E + 'PP_UNIT', ix(p='barang berpendingin'), '2027-02', 300)
add(E + 'PORSI_DIBIAYAI', ix(p='barang kering'), '*', 0.3)
add(E + 'BUNGA_STOK_PCT', '', '*', 0.1)
for p, v in zip(P, (500, 200, 300, 150)): add(E + 'LUAS_PRODUK', ix(p=p), '*', v)
for t, v in zip(T, (60000000, 80000000, 50000000)): add(E + 'UM_PRINSIPAL', ix(r='pemasok utama'), t, v)
add(E + 'PORSI_BERSAMA', '', '*', 1)
POOL = {'AIR': 4000000, 'PEML_ALAT': 6000000, 'PEML_BANG': 8000000, 'KEAMANAN': 12000000, 'MUTU': 4000000, 'ASURANSI_STOK': 5000000}   # listrik dasar diisi lapis khusus
for g, v in POOL.items(): add(E + f'POOL_{g}_DASAR', '', '*', v)
for g, v in {'LISTRIK': 2500, 'AIR': 400, 'PEML_ALAT': 1500}.items(): add(E + f'POOL_{g}_TARIF', '', '*', v)   # tarif pool mengikuti jam alat
for g, v in {'SDM tidak langsung': 0.2, 'listrik': 0.3, 'air dan utilitas': 0.5, 'pemeliharaan alat': 0.4}.items(): add(E + 'POOL_VAR_PCT', ix(g=g), '*', v)

# ---- lapis khusus OPS-30
# toko dan permintaan
addb(K3 + 'JUMLAH_TOKO', ix(c='minimarket'), (6, 7, 7)); add(K3 + 'JUMLAH_TOKO', ix(c='swalayan'), '*', 1); add(K3 + 'JUMLAH_TOKO', ix(c='gerai segar'), '*', 3)
for c, vs in zip(C, ((180, 182, 150), (520, 525, 430), (120, 122, 100))): addb(K3 + 'STRUK_HARI', ix(c=c), vs)
for c in C: addb(K3 + 'HARI_BUKA', ix(c=c), (31, 28, 31))
UPS = {'minimarket': (2.0, 0.3, 0.6, 0.5), 'swalayan': (3.5, 1.5, 1.2, 1.0), 'gerai segar': (0.4, 2.5, 0.8, 0.1)}
for c, vs in UPS.items():
    for p, v in zip(P, vs): add(K3 + 'UNIT_PER_STRUK', ix(p=p, c=c), '*', v)
for c, v in zip(C, (150, 1200, 80)): add(K3 + 'LUAS_JUAL_TOKO', ix(c=c), '*', v)
for p, v in zip(P, (0.004, 0.006, 0.005, 0.004)): add(K3 + 'LUAS_RAK_UNIT', ix(p=p), '*', v)
for c, v in zip(C, (0.98, 0.97, 0.99)): add(K3 + 'KOMPLIANSI_PLANOGRAM', ix(c=c), '*', v)
for p, v in zip(P, (0.98, 0.95, 0.97, 0.96)): add(K3 + 'FILL_DC', ix(p=p), '*', v)
for c, v in zip(C, (0.03, 0.02, 0.04)): add(K3 + 'RAK_KOSONG_PCT', ix(c=c), '*', v)
# harga jual, diskon anggota, promo rak
HD = {'barang kering': (16000, 15500, 16500), 'barang segar': (30000, 29000, 28500), 'barang berpendingin': (37000, 36000, 37500),
      'barang dagang lain': (25000, 24000, 25500)}
for p, vs in HD.items():
    for c, v in zip(C, vs):
        if p == 'barang segar' and c == 'gerai segar': addb(K3 + 'HARGA_DAFTAR', ix(p=p, c=c), (28500, 28500, 29500))
        else: add(K3 + 'HARGA_DAFTAR', ix(p=p, c=c), '*', v)
for p in P:
    for c, v in zip(C, (0.01, 0.02, 0.01)): add(K3 + 'DISKON_PELANGGAN', ix(p=p, c=c), '*', v)
for p, c, v in (('barang kering', 'minimarket', 0.03), ('barang kering', 'swalayan', 0.04), ('barang berpendingin', 'swalayan', 0.03),
                ('barang dagang lain', 'minimarket', 0.02), ('barang segar', 'gerai segar', 0.02)):
    add(K3 + 'PROMO_RAK', ix(p=p, c=c), '*', v)
# pembelian: harga per kg, berat, trimming, selisih terima
for p, vs, kg in zip(P, ((11000, 11000, 11200), (38000, 39000, 39000), (60000, 60000, 60000), (30000, 30000, 30000)), (1.0, 0.5, 0.4, 0.5)):
    addb(K3 + 'HARGA_PER_KG', ix(p=p), vs); add(K3 + 'KG_PER_UNIT', ix(p=p), '*', kg)
for p, v in (('barang segar', 0.08), ('barang berpendingin', 0.02)): add(K3 + 'TRIMMING_PCT', ix(p=p), '*', v)
for p, a, b in zip(P, (0.002, 0.01, 0.005, 0.003), (0.002, 0.005, 0.002, 0.002)):
    add(K3 + 'RUSAK_TERIMA_PCT', ix(p=p), '*', a); add(K3 + 'KURANG_TERIMA_PCT', ix(p=p), '*', b)
for p, lt, sk, pd, tb in zip(P, (7, 1, 3, 10), (7, 1, 3, 7), (5, 1, 2, 5), ((0, 3, 0), (0, 0, 0), (0, 0, 0), (2, 2, 2))):
    add(K3 + 'LEAD_TIME_PRINSIPAL', ix(p=p), '*', lt); add(K3 + 'SIKLUS_PESAN_SKU', ix(p=p), '*', sk)
    add(K3 + 'HARI_PENGAMAN_DASAR', ix(p=p), '*', pd)
    if any(tb): addb(K3 + 'HARI_STOK_TAMBAH', ix(p=p), tb)
for p, o, h in zip(P, (0.002, 0.01, 0.004, 0.002), (0.002, 0.03, 0.01, 0.001)):
    add(K3 + 'SELISIH_OPNAME_PCT', ix(p=p), '*', o); add(K3 + 'HAPUS_KADALUWARSA', ix(p=p), '*', h)
# pemasok: rabat target dan insentif
for r, ct, tr in zip(RR, (1.02, 0.9), (0.02, 0.01)):
    add(K3 + 'CAPAI_TARGET', ix(r=r), '*', ct); add(K3 + 'TARIF_RABAT_TARGET', ix(r=r), '*', tr)
add(K3 + 'INSENTIF_TARGET_UNIT', ix(p='barang kering'), '*', 150); add(K3 + 'INSENTIF_TARGET_UNIT', ix(p='barang berpendingin'), '*', 300)
# pengiriman ke toko
for c, dr, km, bbm, jt, tol in zip(C, (2, 1, 3), (40, 25, 35), (0.12, 0.15, 0.1), (6, 4, 5), (25000, 15000, 20000)):
    add(K3 + 'DROP_RUTE', ix(c=c), '*', dr); add(K3 + 'KM_RUTE', ix(c=c), '*', km); add(K3 + 'BBM_KM', ix(c=c), '*', bbm)
    add(K3 + 'JAM_TRIP', ix(c=c), '*', jt); add(K3 + 'TOL_PER_TRIP', ix(c=c), '*', tol)
# biaya toko
for c, kt, lt, sk, pt in zip(C, (6, 28, 4), (12000000, 60000000, 9000000), (1200000, 800000, 600000), (0.6, 0.4, 0.8)):
    add(K3 + 'KARYAWAN_TOKO', ix(c=c), '*', kt); add(K3 + 'LISTRIK_TOKO', ix(c=c), '*', lt); add(K3 + 'PORSI_TUNAI', ix(c=c), '*', pt)
    if c == 'minimarket': addb(K3 + 'SELISIH_KAS', ix(c=c), (sk, 1400000, 1100000))
    else: add(K3 + 'SELISIH_KAS', ix(c=c), '*', sk)
add(K3 + 'LISTRIK_DC', '', '*', 30000000)
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ---------------------------------------------------------------- saldo awal dan neraca saldo pembuka
O = dict(kas=2600000000, piutang=dict(zip(C, (60000000, 75000000, 25000000))), ckpn=dict(zip(C, (0, 0, 0))),
         stok=dict(zip(P, (78000, 6000, 12500, 24000))), dagang=dict(zip(P, (881400000, 123600000, 306250000, 370800000))),
         penyisihan=dict(zip(P, (2644200, 0, 0, 4449600))), piut_pr=dict(zip(RR, (80000000, 50000000))),
         um_pr=dict(zip(RR, (50000000, 0))), pembiayaan=264420000, utang_bahan=2700000000, um_pelanggan=dict(zip(C, (0, 22000000, 0))), modal=500000000)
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
# utang gaji, BPJS, dan THR kelompok JUAL ikut karyawan toko (sekitar 80 orang); kelompok lain dari OPS-31
GESER = {'L1.14.UTANG_LAIN': 230000000, 'L1.12.AKRUAL': 40000000}     # disesuaikan dengan skala pembelian dan beban paket ini
UTANG_SDM_JUAL = {'L1.9.UTANG_GAJI': 65000000, 'L1.9.UTANG_BPJS': 13000000, 'L1.9.UTANG_THR': 305000000}
for r in sa31:
    if r['id'] in UTANG_SDM_JUAL:
        sa(r['id'], r['indeks'], UTANG_SDM_JUAL[r['id']] if r['indeks'] == 'k=JUAL' else r['nilai'])
for r in sa31:                                      # sisa lapis umum dari OPS-31 (aset, pinjaman, pajak, akrual)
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
