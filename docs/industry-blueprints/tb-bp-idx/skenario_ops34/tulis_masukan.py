"""Menulis masukan REKAAN OPS-34 (diler mobil: unit baru, unit bekas, suku cadang, dan bengkel), tiga bulan BP Jan-Mar 2027.

Lapis umum berangkat dari masukan OPS-31 (disalin; kanal, aset, SDM, modal kerja, dan pajak disesuaikan). Isian engine dan lapis khusus ditulis baru.
Isian ditulis pada lapis paling khusus: sel engine yang diisi lapis 3 lewat masuk_ke tidak diisi langsung.
Cerita: satu diler dengan ruang pamer, gudang unit dan suku cadang, dan bengkel. Unit baru dibeli dari prinsipal utama dengan pembiayaan
persediaan (wholesale financing); unit bekas dari tukar tambah; suku cadang dari dua prinsipal. Volume dari SPK x konversi ke faktur.
Februari harga perolehan unit baru naik dan prinsipal memberi kompensasi harga atas stok; stok unit baru ditambah untuk mengejar target.
Maret SPK turun sehingga kapasitas gudang dan bengkel sempat menganggur. THR dibayar Maret.
Pakai: python3 -I tulis_masukan.py
"""
import csv, os
from fractions import Fraction as F

B = '/home/claude/backtest'
SUMBER = B + '/OPS-31/masukan'
OUT = B + '/OPS-34'
MAS = OUT + '/masukan'
os.makedirs(MAS, exist_ok=True)
T = ['2027-01', '2027-02', '2027-03']
K3, E = 'L3.OPS34.', 'L2.E1.'

P = ['baru', 'bekas', 'part']
C = ['tunai', 'leasing', 'korporasi']
RR = ['ATPM utama', 'ATPM pendukung']
S = ['terima', 'simpan', 'ambil dan kemas', 'muat dan kirim', 'retur']
V = ['servis', 'garansi', 'refund']
BASIS = {'terima': 'BORONG', 'simpan': 'BULANAN', 'ambil dan kemas': 'JAM', 'muat dan kirim': 'BULANAN', 'retur': 'JAM'}
GANTI_ASET = {'perlengkapan toko baru': 'peralatan bengkel baru'}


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
ang += [['s', 'E1', s, f'L2.E1.BASIS_UPAH={BASIS[s]}'] for s in S] + [['v', 'E1', v, ''] for v in V]
for a in ang31:                                    # pool dan seluruh dimensi lapis umum dari OPS-31
    if a['dimensi'] in 'pcrsv' and a['lingkup'] == 'E1': continue
    nm = GANTI_ASET.get(a['anggota'], a['anggota'])
    at = a['atribut']
    if nm == 'peralatan bengkel baru': at = 'L1.11.TUJUAN=JUAL'          # lift dan alat diagnosis bengkel: beban penjualan (mekanik kelompok JUAL)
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
           'L1.13.PPH25', 'L1.13.DIVIDEN', 'L1.9.HC_DASAR', 'L1.14.DPO_BAHAN', 'L1.12.KAS_MIN', 'L1.8.PROMOSI_DASAR', 'L1.13.PORSI_PPN_MASUKAN',
           'L1.14.UM_PEMASOK', 'L1.13.KOREKSI', 'L1.13.PAJAK_TANGGUHAN_SALDO'}
for r in is31:
    if not r['id'].startswith('L1.') or r['id'] in UBAH_L1: continue
    add(r['id'], ganti(r['indeks']), r['periode'], r['nilai'])
HC = {'LANGSUNG': 6, 'TIDAK_LANGSUNG': 2, 'STAF_PABRIK': 3, 'JUAL': 14, 'UMUM': 8}   # JUAL: tenaga penjual; mekanik ditambah lapis khusus
for k, v in HC.items(): add('L1.9.HC_DASAR', ix(k=k), '*', v)
for a, v in (('rak dan alat angkut gudang', 'PABRIK'), ('peralatan bengkel baru', 'JUAL'), ('kendaraan operasional lama', 'JUAL'), ('peralatan kantor', 'UMUM')):
    add('L1.11.TUJUAN', ix(a=a), '*', v)
for t, v in zip(T[1:], (30000000, 30000000)): add('L1.12.BAYAR_SEWA', ix(l='ruang pamer'), t, v)   # ruang pamer tambahan mulai Februari
for t in T: add('L1.13.PPH25', '', t, 60000000)
for t, k, pt in zip(T, (5000000, 5000000, 5000000), (15000000, 18000000, 16000000)):
    add('L1.13.KOREKSI', '', t, k); add('L1.13.PAJAK_TANGGUHAN_SALDO', '', t, pt)
add('L1.13.DIVIDEN', '', '2027-03', 400000000)
add('L1.8.PROMOSI_DASAR', '', '*', 120000000)
for t in T: add('L1.8.LISTING', ix(c='korporasi'), t, 10000000)                        # program armada untuk pelanggan korporasi
add('L1.14.DPO_BAHAN', '', '*', 7)                                                        # prinsipal menagih cepat; unit baru dibiayai wholesale
add('L1.12.KAS_MIN', '', '*', 1000000000)
add('L1.13.PORSI_PPN_MASUKAN', '', '*', 0.9)
for c, v in zip(C, (1, 12, 30)): add('L1.14.DSO', ix(c=c), '*', v)                      # leasing cair sekitar dua pekan; korporasi 30 hari
add('L1.14.CKPN_PCT', ix(c='korporasi'), '*', 0.005)
for c, vs in (('tunai', (400000000, 450000000, 300000000)), ('leasing', (200000000, 220000000, 150000000))):   # tanda jadi SPK
    for t, v in zip(T, vs): add('L1.14.UM_PELANGGAN', ix(c=c), t, v)
for t, v in zip(T, (20000000, 20000000, 15000000)): add('L1.14.UM_PEMASOK', '', t, v)
for c in C: add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', 1)

# ---- engine: hanya sel yang TIDAK diisi lapis khusus
PEM = {'baru': 0.95, 'bekas': 0.9, 'part': 0.97}                     # ketersediaan unit atau suku cadang saat faktur
for p, c in (('baru', 'tunai'), ('baru', 'leasing'), ('baru', 'korporasi'), ('bekas', 'tunai'), ('bekas', 'leasing'), ('part', 'tunai'), ('part', 'korporasi')):
    add(E + 'PEMENUHAN', ix(p=p, c=c), '*', PEM[p])
for c in ('tunai', 'leasing'): add(E + 'PROMO_PCT', ix(p='baru', c=c), '*', 0.01)       # aksesori hadiah
for c, v in (('tunai', 0.01), ('korporasi', 0.015)): add(E + 'RETUR_PCT', ix(p='part', c=c), '*', v)
add(E + 'LAYAK_PCT', ix(p='part'), '*', 0.6)
for c, v in zip(C, (0.005, 0.01, 0.005)): add(E + 'KOMISI_SALURAN_PCT', ix(c=c), '*', v)   # biaya kartu dan komisi agen
add(E + 'GARANSI_PCT', ix(p='bekas'), '*', 0.01)                                         # garansi diler atas unit bekas
for v, b in zip(V, (25000, 20000, 0)):
    if b: add(E + 'BIAYA_JASA_UNIT', ix(v=v), '*', b)                                   # bahan habis pakai bengkel per jam
for c, ud, dt, km, lk, tol, km_ in zip(C, (200, 1, 100), (1, 1, 2), (400, 1, 300), (0.2, 0.12, 0.15), (20000, 50000, 30000), (30, 35, 40)):
    add(E + 'UKURAN_DROP', ix(c=c), '*', ud); add(E + 'DROP_TRIP', ix(c=c), '*', dt); add(E + 'KAP_MUAT', ix(c=c), '*', km)
    add(E + 'LITER_KM', ix(c=c), '*', lk); add(E + 'TOL_TRIP', ix(c=c), '*', tol); add(E + 'KM_TRIP', ix(c=c), '*', km_)
for c, v in zip(C, (1, 1, 0.8)): add(E + 'PORSI_SENDIRI', ix(c=c), '*', v)
for c, v in zip(C, (600, 900, 700)): add(E + 'PERAWATAN_KM', ix(c=c), '*', v)
add(E + 'TARIF_ANGKUT', ix(c='korporasi'), '*', 2000)
add(E + 'HARGA_BBM', '', '*', 10000)
KAPS = {  # shift, jam per shift, lini, kapasitas unit per jam, orang per lini, henti
    'terima': (1, 8, 1, 100, 2, 0.05), 'simpan': (1, 8, 1, 120, 2, 0), 'ambil dan kemas': (1, 8, 1, 80, 2, 0.05),
    'muat dan kirim': (1, 8, 1, 80, 2, 0.05), 'retur': (1, 8, 1, 10, 1, 0)}
for s, (sh, js, li, kj, ol, h) in KAPS.items():
    add(E + 'SHIFT', ix(s=s), '*', sh); add(E + 'JAM_SHIFT', ix(s=s), '*', js); add(E + 'LINI', ix(s=s), '*', li)
    add(E + 'KAP_JAM', ix(s=s), '*', kj); add(E + 'ORANG_PER_LINI', ix(s=s), '*', ol); add(E + 'BASIS_UPAH', ix(s=s), '*', BASIS[s])
    if h: add(E + 'HENTI_PCT', ix(s=s), '*', h)
for s, v in (('terima', 1), ('simpan', 1)): add(E + 'BOBOT_MASUK', ix(s=s), '*', v)
for s, v in (('ambil dan kemas', 1), ('muat dan kirim', 1)): add(E + 'BOBOT_KELUAR', ix(s=s), '*', v)
for s, v in (('retur', 1), ('simpan', 0.5)): add(E + 'BOBOT_RETUR', ix(s=s), '*', v)
add(E + 'TARIF_BORONG', ix(s='terima'), '*', 300)
JM = {'terima': (0.5, 0.5, 0.002), 'simpan': (0.2, 0.2, 0.001), 'ambil dan kemas': (0.8, 0.8, 0.004), 'muat dan kirim': (0.5, 0.5, 0.002)}
JO = {'terima': (1.0, 1.0, 0.004), 'simpan': (0.4, 0.4, 0.002), 'ambil dan kemas': (2.3, 2.3, 0.025), 'muat dan kirim': (1.0, 1.0, 0.004),
      'retur': (0, 0, 0.05)}
for s, vs in JM.items():
    for p, v in zip(P, vs): add(E + 'JAM_MESIN_UNIT', ix(p=p, s=s), '*', v)
for s, vs in JO.items():
    for p, v in zip(P, vs):
        if v: add(E + 'JAM_ORANG_UNIT', ix(p=p, s=s), '*', v)
for p, v in zip(P, (12, 12, 0.005)): add(E + 'RUANG_UNIT', ix(p=p), '*', v)           # m2 per unit
add(E + 'KAP_RUANG', '', '*', 1600)
add(E + 'HC_HARIAN', '', '*', 8)
add(E + 'KAP_NORMAL', '', '*', 0.85)
add(E + 'HAPUS_PCT', ix(p='part'), '*', 0.002)
for p, v in zip(P, (1200000, 300000, 1500)): add(E + 'ONGKOS_MASUK', ix(p=p), '*', v)  # angkut car carrier, derek, ongkir suku cadang
PORSI_PR = {('baru', 'ATPM utama'): 1, ('part', 'ATPM utama'): 0.7, ('part', 'ATPM pendukung'): 0.3}   # unit bekas dari tukar tambah, tanpa prinsipal
for (p, r), v in PORSI_PR.items(): add(E + 'PORSI_PRINSIPAL', ix(p=p, r=r), '*', v)
add(E + 'KLAIM_RUSAK_PCT', ix(p='part'), '*', 0.5)
for r, tol in zip(RR, (0.02, 0.05)): add(E + 'TOLAK_PCT', ix(r=r), '*', tol)
add(E + 'PP_UNIT', ix(p='baru'), '2027-02', 1500000)                                     # kompensasi harga atas stok saat harga naik
for t, v in zip(T, (500000000, 600000000, 400000000)): add(E + 'UM_PRINSIPAL', ix(r='ATPM utama'), t, v)
for p, v in zip(P, (800, 300, 200)): add(E + 'LUAS_PRODUK', ix(p=p), '*', v)
add(E + 'PORSI_BERSAMA', '', '*', 1)
POOL = {'LISTRIK': 25000000, 'AIR': 5000000, 'PEML_ALAT': 8000000, 'PEML_BANG': 10000000, 'KEAMANAN': 15000000, 'MUTU': 3000000, 'ASURANSI_STOK': 12000000}
for g, v in POOL.items(): add(E + f'POOL_{g}_DASAR', '', '*', v)
for g, v in {'LISTRIK': 1500, 'AIR': 300, 'PEML_ALAT': 1000}.items(): add(E + f'POOL_{g}_TARIF', '', '*', v)   # tarif pool mengikuti jam alat
for g, v in {'SDM tidak langsung': 0.2, 'listrik': 0.3, 'air dan utilitas': 0.5, 'pemeliharaan alat': 0.4}.items(): add(E + 'POOL_VAR_PCT', ix(g=g), '*', v)

# ---- lapis khusus OPS-34
# SPK dan konversi ke faktur (volume pesan)
SPK = {('baru', 'tunai'): ((20, 18, 14), 0.85), ('baru', 'leasing'): ((50, 46, 36), 0.8), ('baru', 'korporasi'): ((8, 10, 6), 0.95),
       ('bekas', 'tunai'): ((10, 10, 8), 0.9), ('bekas', 'leasing'): ((8, 8, 6), 0.85),
       ('part', 'tunai'): ((6000, 5800, 5000), 0.95), ('part', 'korporasi'): ((2500, 2600, 2000), 0.98)}
for (p, c), (vs, kv) in SPK.items():
    addb(K3 + 'SPK_TERBUKA', ix(p=p, c=c), vs); add(K3 + 'KONVERSI_SPK', ix(p=p, c=c), '*', kv)
# harga daftar dan diskon
HD = {('baru', 'tunai'): 232000000, ('baru', 'leasing'): 232000000, ('baru', 'korporasi'): 228000000,
      ('bekas', 'tunai'): 150000000, ('bekas', 'leasing'): 152000000, ('part', 'tunai'): 120000, ('part', 'korporasi'): 110000}
DS = {('baru', 'tunai'): 0.03, ('baru', 'leasing'): 0.02, ('baru', 'korporasi'): 0.05, ('bekas', 'tunai'): 0.01, ('bekas', 'leasing'): 0.01,
      ('part', 'korporasi'): 0.08}
for (p, c), v in HD.items():
    if (p, c) == ('baru', 'tunai'): addb(K3 + 'HARGA_DAFTAR', ix(p=p, c=c), (v, v, 236000000))
    elif (p, c) == ('baru', 'leasing'): addb(K3 + 'HARGA_DAFTAR', ix(p=p, c=c), (v, v, 236000000))
    else: add(K3 + 'HARGA_DAFTAR', ix(p=p, c=c), '*', v)
for (p, c), v in DS.items(): add(K3 + 'DISKON_PELANGGAN', ix(p=p, c=c), '*', v)
# perolehan dan biaya masuk
addb(K3 + 'HARGA_PEROLEHAN', ix(p='baru'), (212000000, 215000000, 215000000))
add(K3 + 'HARGA_PEROLEHAN', ix(p='bekas'), '*', 128000000); add(K3 + 'HARGA_PEROLEHAN', ix(p='part'), '*', 72000)
for p, jam, tarif in (('baru', 3, 80000), ('bekas', 2, 80000)): add(K3 + 'JAM_PDI', ix(p=p), '*', jam); add(K3 + 'TARIF_PDI_JAM', ix(p=p), '*', tarif)
add(K3 + 'REKONDISI_UNIT', ix(p='bekas'), '*', 4500000)
for p, a, o in (('baru', 24800000, 24500000), ('bekas', 3000000, 3000000)):
    add(K3 + 'BBN_AKTUAL_UNIT', ix(p=p), '*', a); add(K3 + 'BBN_DALAM_OTR_UNIT', ix(p=p), '*', o)
for p, a, b in (('baru', 0.002, 0), ('part', 0.003, 0.002)):
    add(K3 + 'RUSAK_TERIMA_PCT', ix(p=p), '*', a)
    if b: add(K3 + 'KURANG_TERIMA_PCT', ix(p=p), '*', b)
# stok: waktu tunggu, siklus, pengaman, umur, NRV, opname
for p, lt, sk, pd in zip(P, (14, 7, 10), (7, 7, 7), (7, 10, 10)):
    add(K3 + 'LEAD_TIME_PRINSIPAL', ix(p=p), '*', lt); add(K3 + 'SIKLUS_PESAN_SKU', ix(p=p), '*', sk); add(K3 + 'HARI_PENGAMAN_DASAR', ix(p=p), '*', pd)
addb(K3 + 'HARI_STOK_TAMBAH', ix(p='baru'), (0, 5, 0))                                   # Februari menambah stok untuk mengejar target prinsipal
for p, u, n in zip(P, (0.05, 0.15, 0.08), (0.05, 0.1, 0.3)):
    add(K3 + 'PORSI_UMUR_LAMA', ix(p=p), '*', u); add(K3 + 'NRV_POTONGAN', ix(p=p), '*', n)
add(K3 + 'SELISIH_OPNAME_PCT', ix(p='part'), '*', 0.003)
# pembiayaan persediaan
add(K3 + 'PORSI_WHOLESALE', ix(p='baru'), '*', 0.8); add(K3 + 'BUNGA_WHOLESALE', '', '*', 0.09)
# prinsipal: target, rabat, insentif, hari tagih
for r, ct, tr, ht in zip(RR, (1.05, 0.9), (0.015, 0.01), (30, 45)):
    add(K3 + 'CAPAI_TARGET', ix(r=r), '*', ct); add(K3 + 'TARIF_RABAT_TARGET', ix(r=r), '*', tr); add(K3 + 'HARI_TAGIH', ix(r=r), '*', ht)
add(K3 + 'INSENTIF_TARGET_UNIT', ix(p='baru'), '*', 2500000)
# bengkel dan refund leasing
for v, vs, jp in (('servis', (24, 25, 20), 1.6), ('garansi', (4, 4, 3), 2.5), ('refund', (1.3, 1.4, 1.0), 1)):
    addb(K3 + 'UNIT_ENTRY_HARI', ix(v=v), vs); add(K3 + 'JAM_PER_ENTRY', ix(v=v), '*', jp)
for v, kp in (('servis', 1400), ('garansi', 350)): add(K3 + 'KAPASITAS_JASA', ix(v=v), '*', kp)   # refund tidak memakai jam mekanik
add(K3 + 'JAM_HADIR_MEKANIK_BULAN', '', '*', 175)
add(K3 + 'TARIF_SERVIS', '', '*', 180000); add(K3 + 'TARIF_GARANSI_ATPM', '', '*', 150000)
add(K3 + 'NILAI_PEMBIAYAAN_UNIT', '', '*', 170000000); add(K3 + 'REFUND_LEASING_PCT', '', '*', 0.025)
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ---------------------------------------------------------------- saldo awal dan neraca saldo pembuka
DAG = dict(zip(P, (55 * 208000000, 13 * 132000000, 7000 * 73000)))
USANG = dict(zip(P, (F('0.05') * F('0.05'), F('0.15') * F('0.1'), F('0.08') * F('0.3'))))
O = dict(kas=2500000000, piutang=dict(zip(C, (200000000, 4300000000, 1900000000))), ckpn=dict(zip(C, (0, 0, 9500000))),
         stok=dict(zip(P, (55, 13, 7000))), dagang=DAG, penyisihan={p: DAG[p] * USANG[p] for p in P},
         piut_pr=dict(zip(RR, (340000000, 8000000))), um_pr=dict(zip(RR, (500000000, 0))), pembiayaan=DAG['baru'] * F('0.8'),
         utang_bahan=3300000000, um_pelanggan=dict(zip(C, (380000000, 180000000, 0))), modal=5000000000)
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
# utang gaji, BPJS, dan THR per kelompok: OPS-31 diskalakan menurut jumlah karyawan (JUAL termasuk 10 mekanik)
HC31 = {'LANGSUNG': 10, 'TIDAK_LANGSUNG': 3, 'STAF_PABRIK': 4, 'JUAL': 6, 'UMUM': 6}
HC34 = dict(HC, JUAL=HC['JUAL'] + 10)
GESER = {'L1.14.UTANG_LAIN': 400000000, 'L1.12.AKRUAL': 60000000, 'L1.13.SALDO_PPN': 450000000}   # disesuaikan dengan skala diler
for r in sa31:
    if r['id'] in ('L1.9.UTANG_GAJI', 'L1.9.UTANG_BPJS', 'L1.9.UTANG_THR'):
        k = r['indeks'][2:]; sa(r['id'], r['indeks'], round(F(r['nilai']) * HC34[k] / HC31[k], -3))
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
