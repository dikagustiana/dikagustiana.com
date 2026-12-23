"""Menulis masukan REKAAN OPS-32 (jaringan toko elektronik dan gadget dengan gudang pusat, penjualan tunai dan cicilan, serta jasa servis), tiga bulan BP Jan-Mar 2027.

Lapis umum berangkat dari masukan OPS-31 (disalin; kanal, aset, sewa, SDM, dan modal kerja disesuaikan). Isian engine dan lapis khusus ditulis baru.
Isian ditulis pada lapis paling khusus: sel engine yang diisi lapis 3 lewat masuk_ke tidak diisi langsung.
Cerita: delapan toko elektronik dipasok satu gudang pusat; toko kesembilan buka Februari (perlengkapan toko baru dan sewa toko baru).
Februari permintaan naik menjelang hari raya, Maret turun sesudahnya sehingga kapasitas gudang sempat menganggur.
Ponsel turun harga karena model baru (Februari, sebagian ditutup price protection); televisi turun harga Maret, ditutup penuh.
Pakai: python3 -I tulis_masukan.py
"""
import csv, os
from fractions import Fraction as F

B = '/home/claude/backtest'
SUMBER = B + '/OPS-31/masukan'
OUT = B + '/OPS-32'
MAS = OUT + '/masukan'
os.makedirs(MAS, exist_ok=True)
T = ['2027-01', '2027-02', '2027-03']
K3, E = 'L3.OPS32.', 'L2.E1.'

P = ['ponsel', 'televisi dan audio', 'peralatan rumah tangga', 'komputer dan aksesoris']
C = ['tunai dan kartu', 'cicilan lewat pembiayaan', 'cicilan kartu bank']
RR = ['distributor utama', 'distributor pendukung']
S = ['terima', 'simpan', 'ambil dan kemas', 'muat dan kirim', 'retur']
V = ['servis berbayar', 'garansi tambahan', 'pemasangan dan aksesoris']
BASIS = {'terima': 'BORONG', 'simpan': 'BULANAN', 'ambil dan kemas': 'JAM', 'muat dan kirim': 'BULANAN', 'retur': 'JAM'}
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
ang += [['s', 'E1', s, f'L2.E1.BASIS_UPAH={BASIS[s]}'] for s in S] + [['v', 'E1', v, ''] for v in V]
for a in ang31:                                    # pool dan seluruh dimensi lapis umum dari OPS-31
    if a['dimensi'] in 'pcrsv' and a['lingkup'] == 'E1': continue
    nm = GANTI_SEWA.get(a['anggota'], a['anggota'])
    at = a['atribut']
    if nm == 'perlengkapan toko baru': at = 'L1.11.TUJUAN=JUAL'          # etalase, rak, dan kasir toko baru: beban penjualan
    ang.append([a['dimensi'], a['lingkup'], nm, at])
W(MAS + '/anggota.csv', ['dimensi', 'lingkup', 'anggota', 'atribut'], ang)

# ---------------------------------------------------------------- isian
IS = []
def add(id_, idx, per, v): IS.append([id_, idx, per, v if isinstance(v, str) else num(v)])
def addb(id_, idx, vs):                         # isian per bulan; sama semua bulan -> '*'
    if len(set(vs)) == 1: add(id_, idx, '*', vs[0])
    else:
        for t, v in zip(T, vs):
            if v: add(id_, idx, t, v)

# lapis umum: salin OPS-31 kecuali baris berkanal (ditulis ulang di bawah) dan baris yang disesuaikan
UBAH_L1 = {'L1.8.LISTING', 'L1.14.DSO', 'L1.14.CKPN_PCT', 'L1.14.UM_PELANGGAN', 'L1.13.PORSI_KENA_PPN', 'L1.12.BAYAR_SEWA', 'L1.11.TUJUAN',
           'L1.13.PPH25', 'L1.13.DIVIDEN', 'L1.9.HC_DASAR', 'L1.14.DPO_BAHAN', 'L1.12.KAS_MIN', 'L1.8.PROMOSI_DASAR', 'L1.13.PORSI_PPN_MASUKAN',
           'L1.10.SEWA_KANTOR_DASAR'}
for r in is31:
    if not r['id'].startswith('L1.') or r['id'] in UBAH_L1: continue
    add(r['id'], ganti(r['indeks']), r['periode'], r['nilai'])
HC_JUAL = 66                                       # pramuniaga dan kasir sembilan toko (toko baru merekrut sejak Januari) plus tim penjualan pusat
for k, v in {'LANGSUNG': 10, 'TIDAK_LANGSUNG': 3, 'STAF_PABRIK': 4, 'JUAL': HC_JUAL, 'UMUM': 8}.items(): add('L1.9.HC_DASAR', ix(k=k), '*', v)
for a, v in (('rak dan alat angkut gudang', 'PABRIK'), ('perlengkapan toko baru', 'JUAL'), ('kendaraan operasional lama', 'JUAL'), ('peralatan kantor', 'UMUM')):
    add('L1.11.TUJUAN', ix(a=a), '*', v)
for t in T[1:]: add('L1.12.BAYAR_SEWA', ix(l='toko baru'), t, 25000000)
add('L1.10.SEWA_KANTOR_DASAR', ix(d='keuangan dan umum'), '*', 20000000)
for t in T: add('L1.13.PPH25', '', t, 60000000)
add('L1.13.DIVIDEN', '', '2027-03', 400000000)
add('L1.8.PROMOSI_DASAR', '', '*', 90000000)
add('L1.14.DPO_BAHAN', '', '*', 30)
add('L1.12.KAS_MIN', '', '*', 1500000000)
add('L1.13.PORSI_PPN_MASUKAN', '', '*', 0.95)
for c, v in zip(C, (2, 14, 5)): add('L1.14.DSO', ix(c=c), '*', v)            # kartu cair 2 hari; perusahaan pembiayaan 14 hari; bank 5 hari
add('L1.14.CKPN_PCT', ix(c='cicilan lewat pembiayaan'), '*', 0.003)
for t, v in zip(T, (40000000, 70000000, 30000000)): add('L1.14.UM_PELANGGAN', ix(c='tunai dan kartu'), t, v)   # uang muka pesanan inden
for c in C: add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', 1)

# ---- engine: hanya sel yang TIDAK diisi lapis khusus
for p, vs in zip(P, ((0.98, 0.97, 0.97), (0.96, 0.95, 0.95), (0.97, 0.96, 0.96), (0.95, 0.94, 0.95))):
    for c, v in zip(C, vs): add(E + 'PEMENUHAN', ix(p=p, c=c), '*', v)
for p, c, v in (('ponsel', 'tunai dan kartu', 0.02), ('komputer dan aksesoris', 'cicilan kartu bank', 0.015), ('televisi dan audio', 'tunai dan kartu', 0.01)):
    add(E + 'PROMO_PCT', ix(p=p, c=c), '*', v)                                 # bundling dan voucer belanja
for p, vs in zip(P, ((0.01, 0.005, 0.008), (0.006, 0.004, 0.005), (0.008, 0.006, 0.006), (0.012, 0.008, 0.01))):
    for c, v in zip(C, vs): add(E + 'RETUR_PCT', ix(p=p, c=c), '*', v)
for p, v in zip(P, (0.6, 0.5, 0.6, 0.7)): add(E + 'LAYAK_PCT', ix(p=p), '*', v)
# pengantaran ke rumah pelanggan: televisi dan peralatan rumah tangga dominan; armada sendiri sebagian, sisanya jasa angkut
for c, ud, ps, dt, km, lk, pk, tol, ta, kp in zip(C, (2.5, 2, 2.5), (0.7, 0.7, 0.6), (10, 10, 10), (25, 30, 25), (0.12, 0.12, 0.12),
                                                (900, 900, 900), (5000, 5000, 5000), (35000, 35000, 35000), (40, 40, 40)):
    add(E + 'UKURAN_DROP', ix(c=c), '*', ud); add(E + 'PORSI_SENDIRI', ix(c=c), '*', ps); add(E + 'DROP_TRIP', ix(c=c), '*', dt)
    add(E + 'KM_TRIP', ix(c=c), '*', km); add(E + 'LITER_KM', ix(c=c), '*', lk); add(E + 'PERAWATAN_KM', ix(c=c), '*', pk)
    add(E + 'TOL_TRIP', ix(c=c), '*', tol); add(E + 'TARIF_ANGKUT', ix(c=c), '*', ta); add(E + 'KAP_MUAT', ix(c=c), '*', kp)
add(E + 'HARGA_BBM', '', '*', 10000)
KAPS = {  # shift, jam per shift, lini, kapasitas unit per jam, orang per lini, henti
    'terima': (1, 8, 1, 16, 2, 0.05), 'simpan': (1, 8, 1, 20, 2, 0), 'ambil dan kemas': (1, 8, 2, 7.7, 2, 0.1),
    'muat dan kirim': (1, 8, 1, 16, 2, 0.05), 'retur': (1, 8, 1, 2, 1, 0)}
for s, (sh, js, li, kj, ol, h) in KAPS.items():
    add(E + 'SHIFT', ix(s=s), '*', sh); add(E + 'JAM_SHIFT', ix(s=s), '*', js); add(E + 'LINI', ix(s=s), '*', li)
    add(E + 'KAP_JAM', ix(s=s), '*', kj); add(E + 'ORANG_PER_LINI', ix(s=s), '*', ol); add(E + 'BASIS_UPAH', ix(s=s), '*', BASIS[s])
    if h: add(E + 'HENTI_PCT', ix(s=s), '*', h)
for s, v in (('terima', 1), ('simpan', 1)): add(E + 'BOBOT_MASUK', ix(s=s), '*', v)
for s, v in (('ambil dan kemas', 1), ('muat dan kirim', 1)): add(E + 'BOBOT_KELUAR', ix(s=s), '*', v)
for s, v in (('retur', 1), ('simpan', 0.5)): add(E + 'BOBOT_RETUR', ix(s=s), '*', v)
add(E + 'TARIF_BORONG', ix(s='terima'), '*', 2500)
JM = {'terima': (0.01, 0.04, 0.05, 0.02), 'simpan': (0.005, 0.03, 0.04, 0.01), 'ambil dan kemas': (0.02, 0.06, 0.07, 0.03),
      'muat dan kirim': (0.01, 0.05, 0.06, 0.02)}
JO = {'terima': (0.03, 0.12, 0.14, 0.05), 'simpan': (0.01, 0.05, 0.06, 0.02), 'ambil dan kemas': (0.05, 0.15, 0.18, 0.08),
      'muat dan kirim': (0.03, 0.12, 0.14, 0.05), 'retur': (0.3, 0.6, 0.6, 0.4)}
for s, vs in JM.items():
    for p, v in zip(P, vs): add(E + 'JAM_MESIN_UNIT', ix(p=p, s=s), '*', v)
for s, vs in JO.items():
    for p, v in zip(P, vs): add(E + 'JAM_ORANG_UNIT', ix(p=p, s=s), '*', v)
add(E + 'HC_HARIAN', '', '*', 4)
for p, v in zip(P, (0.004, 0.35, 0.4, 0.06)): add(E + 'RUANG_UNIT', ix(p=p), '*', v)     # m3 per unit
add(E + 'KAP_RUANG', '', '*', 900)
add(E + 'KAP_NORMAL', '', '*', 0.85)
for p, vs in zip(P, ((2550000, 2400000, 2400000), (4600000, 4600000, 4650000), (2650000, 2650000, 2650000), (6100000, 6100000, 6100000))):
    addb(E + 'HARGA_LOKAL', ix(p=p), vs)
for p, v in zip(P, (5000, 40000, 35000, 15000)): add(E + 'ONGKOS_MASUK', ix(p=p), '*', v)
for p, v in (('komputer dan aksesoris', 0.002), ('ponsel', 0.001)): add(E + 'HAPUS_PCT', ix(p=p), '*', v)   # aksesoris dan unit pajang dihapus
PORSI_PR = {('ponsel', 'distributor utama'): 0.8, ('ponsel', 'distributor pendukung'): 0.2, ('televisi dan audio', 'distributor utama'): 1,
            ('peralatan rumah tangga', 'distributor utama'): 0.6, ('peralatan rumah tangga', 'distributor pendukung'): 0.4,
            ('komputer dan aksesoris', 'distributor pendukung'): 1}
for (p, r), v in PORSI_PR.items(): add(E + 'PORSI_PRINSIPAL', ix(p=p, r=r), '*', v)
for p, v in zip(P, (0.8, 0.9, 0.7, 0.6)): add(E + 'KLAIM_RUSAK_PCT', ix(p=p), '*', v)        # retur rusak diklaim ke prinsipal
for r, tol in zip(RR, (0.02, 0.06)): add(E + 'TOLAK_PCT', ix(r=r), '*', tol)
for t, v in zip(T, (150000000, 250000000, 100000000)): add(E + 'UM_PRINSIPAL', ix(r='distributor utama'), t, v)   # deposit alokasi model baru
add(E + 'PORSI_DIBIAYAI', ix(p='televisi dan audio'), '*', 0.3); add(E + 'PORSI_DIBIAYAI', ix(p='peralatan rumah tangga'), '*', 0.3)
add(E + 'BUNGA_STOK_PCT', '', '*', 0.1)
for p, v in zip(P, (200, 900, 1000, 300)): add(E + 'LUAS_PRODUK', ix(p=p), '*', v)
add(E + 'PORSI_BERSAMA', '', '*', 1)
POOL = {'LISTRIK': 18000000, 'AIR': 3000000, 'PEML_ALAT': 5000000, 'PEML_BANG': 6000000, 'KEAMANAN': 15000000, 'MUTU': 4000000, 'ASURANSI_STOK': 12000000}
for g, v in POOL.items(): add(E + f'POOL_{g}_DASAR', '', '*', v)
for g, v in {'LISTRIK': 9000, 'AIR': 1500, 'PEML_ALAT': 4000}.items(): add(E + f'POOL_{g}_TARIF', '', '*', v)   # tarif pool mengikuti jam alat
for g, v in {'SDM tidak langsung': 0.2, 'listrik': 0.4, 'air dan utilitas': 0.5, 'pemeliharaan alat': 0.4}.items(): add(E + 'POOL_VAR_PCT', ix(g=g), '*', v)

# ---- lapis khusus OPS-32
# toko dan permintaan
addb(K3 + 'JUMLAH_TOKO', '', (8, 9, 9))
UPT = {'ponsel': (95, 42, 30), 'televisi dan audio': (24, 20, 12), 'peralatan rumah tangga': (34, 26, 10), 'komputer dan aksesoris': (12, 7, 11)}
MUSIM = (1, 0.93, 0.82)                           # Januari promo awal tahun; Februari per toko sedikit turun; Maret turun lagi
for p, vs in UPT.items():
    for c, v in zip(C, vs): addb(K3 + 'UNIT_PER_TOKO_MODEL', ix(p=p, c=c), tuple(round(F(v) * F(str(m))) for m in MUSIM))
# harga jual dan diskon
HD = {'ponsel': (3000000, 3150000, 3100000), 'televisi dan audio': (5400000, 5650000, 5600000), 'peralatan rumah tangga': (3150000, 3300000, 3250000),
      'komputer dan aksesoris': (6950000, 7250000, 7200000)}
for p, vs in HD.items():
    for c, v in zip(C, vs):
        if p == 'ponsel': addb(K3 + 'HARGA_DAFTAR', ix(p=p, c=c), (v, v - 200000, v - 200000))       # turun harga karena model baru
        elif p == 'televisi dan audio': addb(K3 + 'HARGA_DAFTAR', ix(p=p, c=c), (v, v, v - 300000))
        else: add(K3 + 'HARGA_DAFTAR', ix(p=p, c=c), '*', v)
for p in P:
    for c, v in zip(C, (0.03, 0.0, 0.01)):
        if v: add(K3 + 'DISKON_PELANGGAN', ix(p=p, c=c), '*', v)
# pembelian dan stok
for p, lt, sk, pd, tb, rs, kr, so, ul in zip(P, (5, 10, 10, 14), (7, 14, 14, 14), (5, 7, 7, 7), ((0, 3, 0), (0, 0, 0), (0, 2, 0), (0, 0, 0)),
                                             (0.002, 0.004, 0.005, 0.002), (0.001, 0.001, 0.002, 0.001), (0.002, 0.001, 0.001, 0.003), (0.08, 0.06, 0.04, 0.12)):
    add(K3 + 'LEAD_TIME_PRINSIPAL', ix(p=p), '*', lt); add(K3 + 'SIKLUS_PESAN_SKU', ix(p=p), '*', sk); add(K3 + 'HARI_PENGAMAN_DASAR', ix(p=p), '*', pd)
    if any(tb): addb(K3 + 'HARI_STOK_TAMBAH', ix(p=p), tb)
    add(K3 + 'RUSAK_TERIMA_PCT', ix(p=p), '*', rs); add(K3 + 'KURANG_TERIMA_PCT', ix(p=p), '*', kr)
    add(K3 + 'SELISIH_OPNAME_PCT', ix(p=p), '*', so); add(K3 + 'PORSI_UMUR_LAMA', ix(p=p), '*', ul)
# penurunan harga model lama dan price protection
addb(K3 + 'PENURUNAN_HARGA_UNIT', ix(p='ponsel'), (0, 200000, 200000)); addb(K3 + 'PP_DITERIMA_UNIT', ix(p='ponsel'), (0, 150000, 0))
addb(K3 + 'PENURUNAN_HARGA_UNIT', ix(p='televisi dan audio'), (0, 0, 300000)); addb(K3 + 'PP_DITERIMA_UNIT', ix(p='televisi dan audio'), (0, 0, 300000))
add(K3 + 'PENURUNAN_HARGA_UNIT', ix(p='komputer dan aksesoris'), '*', 400000)                      # generasi lama tanpa price protection
# prinsipal: rabat target, insentif, hari tagih
for r, ct, tr, ht in zip(RR, (1.05, 0.9), (0.02, 0.01), (45, 30)):
    add(K3 + 'CAPAI_TARGET', ix(r=r), '*', ct); add(K3 + 'TARIF_RABAT_TARGET', ix(r=r), '*', tr); add(K3 + 'HARI_TAGIH', ix(r=r), '*', ht)
for p, v in zip(P, (30000, 60000, 25000, 50000)): add(K3 + 'INSENTIF_TARGET_UNIT', ix(p=p), '*', v)
# jasa: attach rate, tarif, jam teknisi, suku cadang
for v, at, tp, jt, sc in zip(V, (0.04, 0.15, 0.2), (250000, 350000, 150000), (2, 0.3, 1), (90000, 60000, 70000)):
    add(K3 + 'ATTACH_RATE', ix(v=v), '*', at); add(K3 + 'TARIF_PAKET', ix(v=v), '*', tp)
    add(K3 + 'JAM_TEKNISI', ix(v=v), '*', jt); add(K3 + 'SUKU_CADANG_UNIT', ix(v=v), '*', sc)
add(K3 + 'JAM_TEKNISI_BULAN', '', '*', 173)
# garansi pabrik: unit masuk servis dan ongkos kirim ke service center
for p, us, ks in zip(P, ((25, 28, 22), (10, 11, 9), (12, 13, 10), (8, 8, 7)), (75000, 250000, 200000, 100000)):
    addb(K3 + 'UNIT_SERVIS_GARANSI', ix(p=p), us); add(K3 + 'KIRIM_SERVIS_UNIT', ix(p=p), '*', ks)
# pembayaran: MDR, subsidi cicilan, uang muka
for c, md, sb, um in zip(C, (0.007, 0, 0.025), (0, 150000, 100000), (0, 0.2, 0)):
    if md: add(K3 + 'MDR_PCT', ix(c=c), '*', md)
    if sb: add(K3 + 'SUBSIDI_CICILAN_UNIT', ix(c=c), '*', sb)
    if um: add(K3 + 'UANG_MUKA_PCT', ix(c=c), '*', um)
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ---------------------------------------------------------------- saldo awal dan neraca saldo pembuka
STOK = dict(zip(P, (1300, 520, 620, 300)))
HPP0 = dict(zip(P, (2540000, 4610000, 2670000, 6080000)))          # rata-rata tertimbang pembuka, sedikit di bawah harga beli + ongkos masuk
DAGANG = {p: STOK[p] * HPP0[p] for p in P}
# penyisihan pembuka komputer: saldo x porsi umur lama x penurunan harga / harga beli (penurunan 400 rb berlaku sejak Desember)
PENY0 = {p: 0 for p in P}; PENY0['komputer dan aksesoris'] = round(DAGANG['komputer dan aksesoris'] * F('0.12') * F(400000, 6100000 + 15000))
O = dict(kas=3000000000, piutang=dict(zip(C, (180000000, 1150000000, 140000000))), ckpn=dict(zip(C, (0, 3450000, 0))),
         piut_pr=dict(zip(RR, (260000000, 60000000))), um_pr=dict(zip(RR, (120000000, 0))),
         pembiayaan=int((DAGANG['televisi dan audio'] + DAGANG['peralatan rumah tangga']) * F('0.3')),
         utang_bahan=8400000000, um_pelanggan=dict(zip(C, (35000000, 0, 0))), modal=2500000000)
SA = []
def sa(id_, idx, v): SA.append([id_, idx, num(v)])
GANTI_SA = {'L1.15.KAS', 'L1.14.PIUTANG', 'L1.14.CKPN_SALDO', 'L1.14.UM_PELANGGAN', 'L2.E1.STOK_UNIT', 'L2.E1.SALDO_DAGANG', 'L2.E1.PENYISIHAN_SALDO',
            'L2.E1.PIUTANG_PRINSIPAL', 'L2.E1.UM_PRINSIPAL', 'L2.E1.SALDO_PEMBIAYAAN', 'L1.14.UTANG_BAHAN', 'L1.13.MODAL', 'L1.13.SALDO_LABA',
            'L1.9.UTANG_GAJI', 'L1.9.UTANG_BPJS', 'L1.9.UTANG_THR'}
sa('L1.15.KAS', '', O['kas'])
for c in C: sa('L1.14.PIUTANG', ix(c=c), O['piutang'][c]); sa('L1.14.CKPN_SALDO', ix(c=c), O['ckpn'][c])
for p in P: sa('L2.E1.STOK_UNIT', ix(p=p), STOK[p]); sa('L2.E1.SALDO_DAGANG', ix(p=p), DAGANG[p]); sa('L2.E1.PENYISIHAN_SALDO', ix(p=p), PENY0[p])
for r in RR: sa('L2.E1.PIUTANG_PRINSIPAL', ix(r=r), O['piut_pr'][r]); sa('L2.E1.UM_PRINSIPAL', ix(r=r), O['um_pr'][r])
sa('L2.E1.SALDO_PEMBIAYAAN', '', O['pembiayaan']); sa('L1.14.UTANG_BAHAN', '', O['utang_bahan'])
for c in C: sa('L1.14.UM_PELANGGAN', ix(c=c), O['um_pelanggan'][c])
sa('L1.13.MODAL', '', O['modal'])
# utang gaji, BPJS, dan THR kelompok JUAL ikut pramuniaga dan teknisi (sekitar 71 orang, upah Desember 5 jt); THR terakru 9 bulan; kelompok lain dari OPS-31
UPAH_JUAL, HC_J = 5000000, HC_JUAL + 5
UTANG_SDM_JUAL = {'L1.9.UTANG_GAJI': HC_J * UPAH_JUAL * 5 // 31, 'L1.9.UTANG_BPJS': HC_J * UPAH_JUAL * F('0.1024') * 10 / 31,
                  'L1.9.UTANG_THR': HC_J * UPAH_JUAL * 9 // 12}
GESER = {'L1.14.UTANG_LAIN': 450000000, 'L1.12.AKRUAL': 60000000, 'L1.13.SALDO_PPN': 180000000}     # disesuaikan dengan skala paket ini
for r in sa31:
    if r['id'] in UTANG_SDM_JUAL:
        sa(r['id'], r['indeks'], round(UTANG_SDM_JUAL[r['id']]) if r['indeks'] == 'k=JUAL' else r['nilai'])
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
