"""Menulis masukan REKAAN OPS-48 (hotel dengan kamar dan ruang pertemuan, kanal langsung, OTA, dan korporat), tiga bulan BP Jan-Mar 2027.

Lapis umum berangkat dari masukan OPS-40 (engine sama, E5): baris tanpa kanal disalin, nama aset dan sewa disesuaikan, besaran
SDM, aset, pinjaman, pajak, dan dividen ditulis ulang sesuai skala hotel. Isian engine dan lapis khusus ditulis baru.
Isian ditulis pada lapis paling khusus: sel engine yang diisi lapis 3 lewat masuk_ke tidak diisi langsung (diperiksa di bawah).
Jasa hotel bukan objek PPN (dikenai pajak daerah, L3.OPS48.TARIF_PB1): porsi kena PPN dan porsi PPN masukan dikreditkan diisi nol.
Pakai: python3 -I tulis_masukan.py
"""
import csv, os
from fractions import Fraction as F

B = '/home/claude/backtest'
SUMBER = B + '/OPS-40/masukan'
OUT = B + '/OPS-48'
MAS = OUT + '/masukan'
os.makedirs(MAS, exist_ok=True)
T = ['2027-01', '2027-02', '2027-03']
K3, E = 'L3.OPS48.', 'L2.E5.'

KM, RP = 'kamar hotel', 'ruang pertemuan'
TP = [KM, RP]
LG, OTA, KP = 'kanal langsung', 'kanal OTA', 'kanal korporat'
C = [LG, OTA, KP]
RS, BQ, MB = 'restoran', 'banquet', 'minibar dan laundry'
Q = [RS, BQ, MB]
AM, FB, SC = 'amenities dan linen', 'bahan makanan dan minuman', 'suku cadang perbaikan'
M = [AM, FB, SC]
LS, AR, GS = 'listrik', 'air', 'gas'
J = [LS, AR, GS]
BASIS = {KM: 'JAM', RP: 'BULANAN'}
GANTI = {'bangunan gudang berpendingin': 'bangunan hotel', 'mesin pendingin': 'mesin dan instalasi gedung', 'rak dan pendingin baru': 'renovasi kamar',
         'forklift sewa': 'kendaraan antar jemput sewa'}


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
ang40 = rd(SUMBER + '/anggota.csv'); is40 = rd(SUMBER + '/isian.csv')

# ---------------------------------------------------------------- periode, anggota
W(MAS + '/periode.csv', ['periode', 'hari_kalender', 'status'], [[t, d, 'BP'] for t, d in zip(T, (31, 28, 31))])
ang = [['t', 'E5', t, f'L2.E5.BASIS_UPAH={BASIS[t]}'] for t in TP] + [['c', 'E5', c, ''] for c in C] + [['q', 'E5', q, ''] for q in Q]
ang += [['m', 'E5', m, ''] for m in M] + [['j', 'E5', j, ''] for j in J]
for a in ang40:                                    # pool dan seluruh dimensi lapis umum dari OPS-40
    if a['dimensi'] in 'tcqmj' and a['lingkup'] == 'E5': continue
    ang.append([a['dimensi'], a['lingkup'], GANTI.get(a['anggota'], a['anggota']), a['atribut']])
W(MAS + '/anggota.csv', ['dimensi', 'lingkup', 'anggota', 'atribut'], ang)

# ---------------------------------------------------------------- isian
IS = []
def add(id_, idx, per, v): IS.append([id_, idx, per, v if isinstance(v, str) else num(v)])
def addb(id_, idx, vs):                         # isian per bulan; sama semua bulan -> '*'
    if len(set(vs)) == 1: add(id_, idx, '*', vs[0])
    else:
        for t, v in zip(T, vs):
            if v is not None: add(id_, idx, t, v)

# lapis umum: salin OPS-40 kecuali baris yang ditulis ulang di bawah (berkanal, berskala, dan register aset)
TULIS_ULANG = ('L1.8.', 'L1.14.', 'L1.11.', 'L1.12.JENIS', 'L1.12.BUNGA_PCT', 'L1.12.ANGSURAN', 'L1.12.PLAFON', 'L1.12.KAS_MIN', 'L1.12.PREPAID_BAYAR',
               'L1.12.BAYAR_SEWA', 'L1.13.PORSI_KENA_PPN', 'L1.13.PORSI_PPN_MASUKAN', 'L1.13.PPH25', 'L1.13.DIVIDEN', 'L1.13.BAYAR_PPH29', 'L1.13.KOREKSI',
               'L1.13.PAJAK_TANGGUHAN_SALDO', 'L1.9.HC_DASAR', 'L1.9.GAJI_POKOK', 'L1.9.TUNJANGAN', 'L1.9.TARIF_JAM_HARIAN', 'L1.9.IMBALAN_KERJA',
               'L1.10.', 'L1.18.BIAYA_BERSAMA', 'L1.12.PROVISI_BEBAN', 'L1.12.PROVISI_PAKAI', 'L1.15.LAIN_LAIN', 'L1.15.PDPT_BUNGA')
for r in is40:
    if not r['id'].startswith('L1.') or r['id'].startswith(TULIS_ULANG): continue
    add(r['id'], ganti(r['indeks']), r['periode'], r['nilai'])
SDM = {'LANGSUNG': (18, 4800000, 500000), 'TIDAK_LANGSUNG': (20, 4500000, 400000), 'STAF_PABRIK': (6, 10000000, 1500000), 'JUAL': (5, 7000000, 1500000),
       'UMUM': (8, 10000000, 2500000)}
for k, (hc, gp, tj) in SDM.items():
    add('L1.9.HC_DASAR', ix(k=k), '*', hc); add('L1.9.GAJI_POKOK', ix(k=k), '*', gp); add('L1.9.TUNJANGAN', ix(k=k), '*', tj)
add('L1.9.TARIF_JAM_HARIAN', '', '*', 25000)
for t in T: add('L1.9.IMBALAN_KERJA', '', t, 12000000)
D = 'd=keuangan dan umum'
for g, v in (('SEWA_KANTOR', 0), ('UTIL_KANTOR', 6000000), ('PROFESIONAL', 30000000), ('ATK', 4000000), ('TI', 15000000), ('KOMUNIKASI', 5000000),
             ('PERJALANAN', 5000000), ('IZIN', 6000000)):
    if v: add(f'L1.10.{g}_DASAR', D, '*', v)
for t in T: add('L1.18.BIAYA_BERSAMA', '', t, 60000000)
add('L1.12.PROVISI_BEBAN', '', '2027-01', 20000000); add('L1.12.PROVISI_PAKAI', '', '2027-03', 8000000)
add('L1.15.LAIN_LAIN', '', '2027-02', 3000000)
for t in T: add('L1.15.PDPT_BUNGA', '', t, 1500000)
# beban penjualan: komisi kanal OTA lewat L1.8.KOMISI (catatan registry L3.OPS48.KOMISI_KANAL), promosi, listing OTA; tanpa ongkos kirim
add('L1.8.KOMISI_PCT', ix(c=OTA), '*', 0.15)
add('L1.8.PROMOSI_DASAR', '', '*', 40000000)
add('L1.8.LISTING', ix(c=OTA), '2027-02', 15000000)
for c, ck, dso in ((LG, 0.005, 2), (OTA, 0.01, 30), (KP, 0.02, 45)):
    add('L1.14.CKPN_PCT', ix(c=c), '*', ck); add('L1.14.DSO', ix(c=c), '*', dso); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', 0)
add('L1.13.PORSI_PPN_MASUKAN', '', '*', 0)
add('L1.14.DPO_BAHAN', '', '*', 30); add('L1.14.DPO_LAIN', '', '*', 25)
# register aset tetap
ASET = {  # tujuan, umur, nilai sisa, tgl, harga awal, akum awal
    'bangunan hotel': ('PABRIK', 360, None, '2018-01', 72000000000, 21600000000),
    'mesin dan instalasi gedung': ('PABRIK', 180, 1500000000, '2018-01', 15000000000, 7020000000),
    'renovasi kamar': ('PABRIK', 96, None, None, None, None),
    'kendaraan operasional': ('JUAL', 96, 60000000, '2023-01', 420000000, 180000000),
    'peralatan kantor': ('UMUM', 48, None, '2024-07', 360000000, 225000000)}
for a, (tj, um, ns, tg, ha, ak) in ASET.items():
    add('L1.11.TUJUAN', ix(a=a), '*', tj); add('L1.11.UMUR', ix(a=a), '*', um)
    if ns: add('L1.11.NILAI_SISA', ix(a=a), '*', ns)
    if tg: add('L1.11.TGL', ix(a=a), '*', tg); add('L1.11.HARGA_AWAL', ix(a=a), '*', ha); add('L1.11.AKUM_AWAL', ix(a=a), '*', ak)
add('L1.11.CAPEX', ix(a='renovasi kamar'), '2027-01', 900000000); add('L1.11.CAPEX', ix(a='renovasi kamar'), '2027-02', 600000000)
add('L1.11.BULAN_SIAP', ix(a='renovasi kamar'), '*', '2027-03')
add('L1.11.BULAN_LEPAS', ix(a='kendaraan operasional'), '*', '2027-03'); add('L1.11.HASIL_JUAL', ix(a='kendaraan operasional'), '2027-03', 230000000)
add('L1.12.PREPAID_BAYAR', '', '2027-01', 180000000)              # premi asuransi gedung setahun
for t in ('2027-02', '2027-03'): add('L1.12.BAYAR_SEWA', ix(l='kendaraan antar jemput sewa'), t, 18000000)
for f, jn, bg in (('kredit investasi', 'BERJANGKA', 0.105), ('rekening koran', 'REVOLVER', 0.125)):
    add('L1.12.JENIS', ix(f=f), '*', jn); add('L1.12.BUNGA_PCT', ix(f=f), '*', bg)
for t in T: add('L1.12.ANGSURAN', ix(f='kredit investasi'), t, 350000000)
add('L1.12.PLAFON', ix(f='rekening koran'), '*', 3000000000); add('L1.12.KAS_MIN', '', '*', 1500000000)
for t, v in zip(T, (180000000, 180000000, 180000000)): add('L1.13.PPH25', '', t, v); add('L1.13.KOREKSI', '', t, 8000000)
for t, v in zip(T, (12000000, 13000000, 12500000)): add('L1.13.PAJAK_TANGGUHAN_SALDO', '', t, v)
add('L1.13.BAYAR_PPH29', '', '2027-03', 150000000)
add('L1.13.DIVIDEN', '', '2027-03', 2000000000)

# ---- engine: hanya sel yang TIDAK diisi lapis khusus
add(E + 'HARI_TUTUP', ix(t=RP), '2027-02', 3)                    # pengecatan ruang pertemuan
for t in TP: add(E + 'BASIS_UPAH', ix(t=t), '*', BASIS[t])
add(E + 'LUAS_UNIT', ix(t=KM), '*', 32); add(E + 'LUAS_UNIT', ix(t=RP), '*', 150)
add(E + 'JAM_ALAT_UNIT', ix(t=KM), '*', 10); add(E + 'JAM_ALAT_UNIT', ix(t=RP), '*', 6)   # jam AC dan peralatan per kamar-malam atau per sesi
add(E + 'JAM_ORANG_HARI', '', '*', 8); add(E + 'HC_HARIAN', '', '*', 6)
for m, d in ((AM, 30), (FB, 7), (SC, 60)): add(E + 'DIO_BAHAN', ix(m=m), '*', d)
add(E + 'ENERGI_UNIT_Q', ix(q=RS, j=GS), '*', 0.15); add(E + 'ENERGI_UNIT_Q', ix(q=BQ, j=GS), '*', 0.1)
add(E + 'HARI_BELUM_TAGIH', ix(c=OTA), '*', 2); add(E + 'HARI_BELUM_TAGIH', ix(c=KP), '*', 3)
addb(E + 'BEBAN_JUAL_LAIN', ix(c=KP), (8000000, 8000000, 10000000))
add(E + 'PORSI_BERSAMA', '', '*', 1)
POOL = {'LISTRIK': 60000000, 'AIR': 15000000, 'PEML_ALAT': 25000000, 'PEML_BANG': 30000000, 'KEBERSIHAN': 35000000, 'MUTU': 8000000, 'ASURANSI': 20000000}
for g, v in POOL.items(): add(E + f'POOL_{g}_DASAR', '', '*', v)
for g, v in {'LISTRIK': 1500, 'AIR': 1000, 'PEML_ALAT': 400}.items(): add(E + f'POOL_{g}_TARIF', '', '*', v)   # listrik dan pemeliharaan per jam alat, air per unit-waktu
for g, v in {'SDM tidak langsung': 0.2, 'listrik fasilitas': 0.5, 'air dan utilitas': 0.4, 'pemeliharaan peralatan': 0.3}.items():
    add(E + 'POOL_VAR_PCT', ix(g=g), '*', v)
add(E + 'OKUPANSI_NORMAL', '', '*', 0.7)

# ---- lapis khusus OPS-48
add(K3 + 'KAMAR_FISIK', ix(t=KM), '*', 120); add(K3 + 'KAMAR_FISIK', ix(t=RP), '*', 4)
addb(K3 + 'HARI_OOO', ix(t=KM), (62, 112, 31))                    # Feb: renovasi satu lantai
add(K3 + 'PUTARAN_JUAL', ix(t=KM), '*', 1); add(K3 + 'PUTARAN_JUAL', ix(t=RP), '*', 2)
DIMINTA = {(KM, LG): (900, 620, 1150), (KM, OTA): (1300, 950, 1750), (KM, KP): (650, 480, 1000),
           (RP, LG): (40, 25, 50), (RP, KP): (110, 70, 150)}
for (t, c), vs in DIMINTA.items(): addb(K3 + 'MALAM_DIMINTA', ix(t=t, c=c), vs)
for (t, c), v in {(KM, LG): 850000, (KM, OTA): 780000, (KM, KP): 700000, (RP, LG): 3500000, (RP, KP): 3000000}.items():
    add(K3 + 'TARIF_BAR', ix(t=t, c=c), '*', v)
for (t, c), v in {(KM, LG): 0.02, (KM, OTA): 0.01, (KM, KP): 0.03, (RP, KP): 0.05}.items(): add(K3 + 'DISKON_POSTING', ix(t=t, c=c), '*', v)
for c, ns, nt, pj, pm, mm in ((LG, 0.03, 0.5, 0.2, 0.15, 2), (OTA, 0.05, 1, 0.1, None, None), (KP, 0.02, 0.3, 0.1, 0.1, 3)):
    add(K3 + 'NOSHOW_PCT', ix(c=c), '*', ns); add(K3 + 'NOSHOW_TAGIH_PCT', ix(c=c), '*', nt); add(K3 + 'PORSI_JAMINAN', ix(c=c), '*', pj)
    if pm: add(K3 + 'PORSI_MUKA', ix(c=c), '*', pm); add(K3 + 'MASA_UANG_MUKA', ix(c=c), '*', mm)
add(K3 + 'TARIF_PB1', '', '*', 0.1); add(K3 + 'TARIF_SC', '', '*', 0.05)
add(K3 + 'KAMAR_PER_ATTENDANT', ix(t=KM), '*', 14); add(K3 + 'KAMAR_PER_ATTENDANT', ix(t=RP), '*', 4)
add(K3 + 'JAM_SHIFT', '', '*', 8)
add(K3 + 'AMENITI_KAMAR', '', '*', 1); addb(K3 + 'HARGA_AMENITI', '', (35000, 35000, 36500))
add(K3 + 'MINIBAR_PER_KAMAR', '', '*', 0.3)
for c in C: add(K3 + 'TARIF_MINIBAR', ix(c=c), '*', 60000); add(K3 + 'AVERAGE_CHECK', ix(c=c), '*', 125000 if c != KP else 115000)
add(K3 + 'COVER_PER_KAMAR', '', '*', 0.8)
add(K3 + 'PAX_PER_SESI', '', '*', 25)
add(K3 + 'HARGA_PER_PAX', ix(c=LG), '*', 185000); add(K3 + 'HARGA_PER_PAX', ix(c=KP), '*', 175000)
add(K3 + 'RESEP_COVER', '', '*', 0.5); add(K3 + 'RESEP_PAX', '', '*', 0.6)
addb(K3 + 'HARGA_BAHAN_FNB', '', (80000, 82000, 82000))
add(K3 + 'LISTRIK_KAMAR', '', '*', 25); add(K3 + 'AIR_KAMAR', '', '*', 0.6); add(K3 + 'GAS_KAMAR', '', '*', 0.3)
add(K3 + 'HARGA_LISTRIK', '', '*', 1450); add(K3 + 'HARGA_AIR', '', '*', 12000); add(K3 + 'HARGA_GAS', '', '*', 18000)
add(K3 + 'SUKU_CADANG_KAMAR', '', '*', 0.02); add(K3 + 'HARGA_SUKU_CADANG', '', '*', 150000)
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ---------------------------------------------------------------- saldo awal dan neraca saldo pembuka
SA = []
def sa(id_, idx, v): SA.append([id_, idx, num(v)])
sa('L1.15.KAS', '', 2500000000)
for c, p, ck in ((LG, 60000000, 300000), (OTA, 950000000, 9500000), (KP, 1100000000, 22000000)): sa('L1.14.PIUTANG', ix(c=c), p); sa('L1.14.CKPN_SALDO', ix(c=c), ck)
for m, u, n in ((AM, 3000, 105000000), (FB, 450, 36000000), (SC, 120, 18000000)): sa(E + 'STOK_UNIT', ix(m=m), u); sa(E + 'SALDO_BAHAN', ix(m=m), n)
for c, ak, mk, dp, pg in ((LG, 0, 70000000, 40000000, 120000000), (OTA, 50000000, 0, 20000000, 160000000), (KP, 65000000, 110000000, 30000000, 110000000)):
    sa(E + 'ASET_KONTRAK', ix(c=c), ak); sa(E + 'SALDO_MUKA', ix(c=c), mk); sa(E + 'SALDO_DEPOSIT', ix(c=c), dp); sa(E + 'SALDO_PUNGUT', ix(c=c), pg)
for a, (tj, um, ns, tg, ha, akm) in ASET.items():
    sa('L1.11.HARGA', ix(a=a), ha or 0); sa('L1.11.AKUM', ix(a=a), akm or 0); sa('L1.11.ADP', ix(a=a), 0)
sa('L1.12.PINJAMAN', ix(f='kredit investasi'), 25000000000); sa('L1.12.PINJAMAN', ix(f='rekening koran'), 500000000)
sa('L1.12.ROU', ix(l='kendaraan antar jemput sewa'), 0); sa('L1.12.LIAB_SEWA', ix(l='kendaraan antar jemput sewa'), 0)
sa('L1.12.PREPAID_SALDO', '', 30000000); sa('L1.12.AKRUAL', '', 150000000); sa('L1.12.PROVISI', '', 40000000)
sa('L1.14.UTANG_BAHAN', '', 160000000); sa('L1.14.UTANG_LAIN', '', 450000000)
for k, (hc, gp, tj) in SDM.items():
    du = gp + tj
    sa('L1.9.UTANG_GAJI', ix(k=k), round(hc * du * F(4, 31))); sa('L1.9.UTANG_BPJS', ix(k=k), round(hc * du * F(11, 100) * F(12, 31)))
    sa('L1.9.UTANG_THR', ix(k=k), round(hc * du * F(9, 12))); sa('L1.9.UTANG_BONUS', ix(k=k), 0)
sa('L1.9.LIAB_IMBALAN', '', 900000000)
sa('L1.13.SALDO_PPN', '', 0); sa('L1.13.UTANG_PPH', '', 200000000); sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', 11000000)
sa('L1.13.MODAL', '', 30000000000); sa('L1.13.AKUM_OCI', '', 0)
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', E + 'SALDO_BAHAN': 'PERS_BAHAN', E + 'ASET_KONTRAK': 'K5_ASET_KONTRAK',
         E + 'SALDO_MUKA': 'UM_JUAL', E + 'SALDO_DEPOSIT': 'K5_JAMINAN', E + 'SALDO_PUNGUT': 'K5_UTANG_PUNGUT', 'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM',
         'L1.11.ADP': 'ADP', 'L1.12.PINJAMAN': 'UTANG_BANK', 'L1.12.PREPAID_SALDO': 'PREPAID', 'L1.12.AKRUAL': 'AKRUAL', 'L1.12.PROVISI': 'PROVISI', 'L1.12.ROU': 'ROU',
         'L1.12.LIAB_SEWA': 'LIAB_SEWA', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA', 'L1.14.UTANG_LAIN': 'UTANG_LAIN', 'L1.9.UTANG_GAJI': 'UTANG_GAJI',
         'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR', 'L1.9.UTANG_BONUS': 'UTANG_BONUS', 'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN',
         'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.UTANG_PPH': 'UTANG_PPH', 'L1.13.PAJAK_TANGGUHAN_SALDO': 'ASET_PAJAK_TANGGUHAN', 'L1.13.MODAL': 'MODAL',
         'L1.13.AKUM_OCI': 'AKUM_OCI', 'L1.13.SALDO_LABA': 'SALDO_LABA'}
KREDIT = {'CKPN', 'AKUM', 'UTANG_BANK', 'AKRUAL', 'PROVISI', 'LIAB_SEWA', 'UTANG_USAHA', 'UTANG_LAIN', 'UM_JUAL', 'K5_JAMINAN', 'K5_UTANG_PUNGUT', 'UTANG_GAJI',
          'UTANG_BPJS', 'UTANG_THR', 'UTANG_BONUS', 'LIAB_IMBALAN', 'UTANG_PPN', 'UTANG_PPH', 'MODAL', 'AKUM_OCI', 'SALDO_LABA'}
TB = {}
for id_, idx, v in SA:
    if id_ == E + 'STOK_UNIT': continue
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
