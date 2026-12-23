"""Menulis masukan REKAAN OPS-56 (pusat belanja dan perkantoran sewa: zona ritel dan zona kantor; penyewa anchor, lini, dan kantor),
tiga bulan BP Jan-Mar 2027.

Lapis umum berangkat dari masukan OPS-40 (engine sama, E5): baris tanpa kanal disalin, nama aset dan sewa disesuaikan, besaran
SDM, aset, pinjaman, pajak, dan dividen ditulis ulang sesuai skala pusat belanja. Isian engine dan lapis khusus ditulis baru.
Isian ditulis pada lapis paling khusus: sel engine yang diisi lapis 3 lewat masuk_ke tidak diisi langsung (diperiksa di bawah).
Satuan jual engine adalah m²-bulan (putaran = 1 / hari jual). Komisi agen sewa lewat lapis khusus (BEBAN_JUAL_LAIN), sehingga
L1.8.KOMISI_PCT sengaja kosong (catatan registry L3.OPS56.KOMISI_AGEN). Baris AKTUAL lapis khusus tidak diisi: semua bulan BP.
Pakai: python3 -I tulis_masukan.py
"""
import csv, os
from fractions import Fraction as F

B = '/home/claude/backtest'
SUMBER = B + '/OPS-40/masukan'
OUT = B + '/OPS-56'
MAS = OUT + '/masukan'
os.makedirs(MAS, exist_ok=True)
T = ['2027-01', '2027-02', '2027-03']
K3, E = 'L3.OPS56.', 'L2.E5.'

ZR, ZK = 'zona ritel', 'zona kantor'
TP = [ZR, ZK]
AN, LN, KT = 'penyewa anchor', 'penyewa lini', 'penyewa kantor'
C = [AN, LN, KT]
PASANG = [(ZR, AN), (ZR, LN), (ZK, KT)]                # zona x kategori penyewa yang ada
SC, UT, TO, PK, AP = 'service charge', 'pemulihan utilitas', 'sewa bagi hasil omzet', 'parkir', 'area promosi'
Q = [SC, UT, TO, PK, AP]
BPG = 'bahan perawatan gedung'
M = [BPG]
LS, AR = 'listrik', 'air'
J = [LS, AR]
BASIS = {ZR: 'JAM', ZK: 'BULANAN'}
GANTI = {'bangunan gudang berpendingin': 'mekanikal elektrikal gedung', 'mesin pendingin': 'eskalator dan lift', 'rak dan pendingin baru': 'chiller baru',
         'forklift sewa': 'genset sewa'}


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
SDM = {'LANGSUNG': (14, 5200000, 500000), 'TIDAK_LANGSUNG': (20, 4900000, 400000), 'STAF_PABRIK': (10, 12000000, 2000000), 'JUAL': (8, 10000000, 2000000),
       'UMUM': (12, 12000000, 2500000)}
for k, (hc, gp, tj) in SDM.items():
    add('L1.9.HC_DASAR', ix(k=k), '*', hc); add('L1.9.GAJI_POKOK', ix(k=k), '*', gp); add('L1.9.TUNJANGAN', ix(k=k), '*', tj)
add('L1.9.TARIF_JAM_HARIAN', '', '*', 25000)
for t in T: add('L1.9.IMBALAN_KERJA', '', t, 12000000)
D = 'd=keuangan dan umum'
for g, v in (('UTIL_KANTOR', 6000000), ('PROFESIONAL', 45000000), ('ATK', 4000000), ('TI', 20000000), ('KOMUNIKASI', 5000000), ('PERJALANAN', 6000000),
             ('IZIN', 10000000)):
    add(f'L1.10.{g}_DASAR', D, '*', v)
for t in T: add('L1.18.BIAYA_BERSAMA', '', t, 60000000)
add('L1.12.PROVISI_BEBAN', '', '2027-01', 20000000); add('L1.12.PROVISI_PAKAI', '', '2027-03', 8000000)   # sengketa dengan penyewa
add('L1.15.LAIN_LAIN', '', '2027-02', 5000000)
for t in T: add('L1.15.PDPT_BUNGA', '', t, 8000000)
# beban penjualan: komisi agen sewa lewat lapis khusus (L1.8.KOMISI_PCT kosong), promosi pusat belanja, iklan ruang kantor di portal properti
addb('L1.8.PROMOSI_DASAR', '', (120000000, 90000000, 140000000))
add('L1.8.LISTING', ix(c=KT), '2027-02', 8000000)
for c, ck, dso in ((AN, 0.002, 30), (LN, 0.01, 15), (KT, 0.005, 20)):
    add('L1.14.CKPN_PCT', ix(c=c), '*', ck); add('L1.14.DSO', ix(c=c), '*', dso); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', 1)
add('L1.13.PORSI_PPN_MASUKAN', '', '*', 0.95)
add('L1.14.DPO_BAHAN', '', '*', 30); add('L1.14.DPO_LAIN', '', '*', 30)
# register aset tetap (bangunan dan tanah di properti investasi engine; register ini memuat sarana gedung yang disusutkan)
ASET = {  # tujuan, umur, nilai sisa, tgl, harga awal, akum awal
    'mekanikal elektrikal gedung': ('PABRIK', 180, None, '2018-01', 60000000000, 36000000000),
    'eskalator dan lift': ('PABRIK', 120, 2000000000, '2020-01', 24000000000, 15400000000),
    'chiller baru': ('PABRIK', 120, None, None, None, None),
    'kendaraan operasional': ('JUAL', 96, 60000000, '2023-01', 420000000, 180000000),
    'peralatan kantor': ('UMUM', 48, None, '2024-07', 480000000, 300000000)}
for a, (tj, um, ns, tg, ha, ak) in ASET.items():
    add('L1.11.TUJUAN', ix(a=a), '*', tj); add('L1.11.UMUR', ix(a=a), '*', um)
    if ns: add('L1.11.NILAI_SISA', ix(a=a), '*', ns)
    if tg: add('L1.11.TGL', ix(a=a), '*', tg); add('L1.11.HARGA_AWAL', ix(a=a), '*', ha); add('L1.11.AKUM_AWAL', ix(a=a), '*', ak)
add('L1.11.CAPEX', ix(a='chiller baru'), '2027-01', 1500000000); add('L1.11.CAPEX', ix(a='chiller baru'), '2027-02', 2000000000)
add('L1.11.BULAN_SIAP', ix(a='chiller baru'), '*', '2027-03')
add('L1.11.BULAN_LEPAS', ix(a='kendaraan operasional'), '*', '2027-03'); add('L1.11.HASIL_JUAL', ix(a='kendaraan operasional'), '2027-03', 230000000)
add('L1.12.PREPAID_BAYAR', '', '2027-01', 180000000)              # lisensi sistem gedung setahun
for t in ('2027-02', '2027-03'): add('L1.12.BAYAR_SEWA', ix(l='genset sewa'), t, 35000000)
for f, jn, bg in (('kredit investasi', 'BERJANGKA', 0.105), ('rekening koran', 'REVOLVER', 0.125)):
    add('L1.12.JENIS', ix(f=f), '*', jn); add('L1.12.BUNGA_PCT', ix(f=f), '*', bg)
for t in T: add('L1.12.ANGSURAN', ix(f='kredit investasi'), t, 1500000000)
add('L1.12.PLAFON', ix(f='rekening koran'), '*', 10000000000); add('L1.12.KAS_MIN', '', '*', 5000000000)
for t in T: add('L1.13.PPH25', '', t, 300000000); add('L1.13.KOREKSI', '', t, 10000000)
for t, v in zip(T, (15000000, 16000000, 17000000)): add('L1.13.PAJAK_TANGGUHAN_SALDO', '', t, v)
add('L1.13.BAYAR_PPH29', '', '2027-03', 300000000)
add('L1.13.DIVIDEN', '', '2027-03', 2500000000)

# ---- engine: hanya sel yang TIDAK diisi lapis khusus
for t in TP: add(E + 'BASIS_UPAH', ix(t=t), '*', BASIS[t])
for t in TP: add(E + 'LUAS_UNIT', ix(t=t), '*', 1)                 # satuan jual sudah m²
add(E + 'JAM_ORANG_UNIT', ix(t=ZR), '*', 0.08); add(E + 'JAM_ORANG_UNIT', ix(t=ZK), '*', 0.05)   # jam teknisi dan operator per m²-bulan terisi
add(E + 'JAM_ALAT_UNIT', ix(t=ZR), '*', 0.03); add(E + 'JAM_ALAT_UNIT', ix(t=ZK), '*', 0.02)     # jam operasi AC sentral dan transportasi vertikal per m²-bulan
add(E + 'JAM_ORANG_HARI', '', '*', 8)
add(E + 'TARIF_BORONG_Q', ix(q=PK), '*', 250)                      # juru parkir borongan per kendaraan
add(E + 'DIO_BAHAN', ix(m=BPG), '*', 30)
add(E + 'HARI_BELUM_TAGIH', ix(c=KT), '*', 5)                      # sewa kantor ditagih sesudah berita acara bulanan
add(E + 'PORSI_BERSAMA', '', '*', 1)
add(E + 'POOL_MUTU_DASAR', '', '*', 45000000)                      # keselamatan gedung dan sertifikasi
for g, v in {'LISTRIK': 150000, 'AIR': 1000, 'PEML_ALAT': 60000}.items(): add(E + f'POOL_{g}_TARIF', '', '*', v)   # listrik dan perawatan per jam alat, air per m²-bulan terisi
for g, v in {'SDM tidak langsung': 0.1, 'listrik fasilitas': 0.4, 'air dan utilitas': 0.3, 'pemeliharaan peralatan': 0.2}.items():
    add(E + 'POOL_VAR_PCT', ix(g=g), '*', v)
add(E + 'OKUPANSI_NORMAL', '', '*', 0.9)

# ---- lapis khusus OPS-56
add(K3 + 'NLA', ix(t=ZR), '*', 20000); add(K3 + 'NLA', ix(t=ZK), '*', 8000)
addb(K3 + 'M2_TIDAK_DISEWA', ix(t=ZR), (None, 500, 500))           # Feb-Mar: satu blok ritel direnovasi
P = {(ZR, AN): dict(DIMINTA=(8000, 8000, 8000), BARU=(None, None, 500), HABIS=(300, 500, 2000), PANJANG=(300, None, 2000),
                    ACUAN=100000, LAMA=95000, BARU_T=105000, PORSI_BARU=(0.1, 0.1, 0.35), BEBAS=(0.03, 0.03, 0.03), DISKON=None),
     (ZR, LN): dict(DIMINTA=(12900, 11000, 11900), BARU=(600, 400, 900), HABIS=(800, 1200, 700), PANJANG=(500, 600, 600),
                    ACUAN=320000, LAMA=300000, BARU_T=330000, PORSI_BARU=(0.15, 0.17, 0.2), BEBAS=(0.08, 0.05, 0.07), DISKON=(None, 0.02, None)),
     (ZK, KT): dict(DIMINTA=(6900, 6000, 6500), BARU=(300, 150, 800), HABIS=(400, 900, 300), PANJANG=(300, 300, 300),
                    ACUAN=155000, LAMA=160000, BARU_T=150000, PORSI_BARU=(0.2, 0.2, 0.2), BEBAS=(0.1, 0.06, 0.12), DISKON=(0.03, 0.03, 0.03))}
for (t, c), p in P.items():
    i = ix(t=t, c=c)
    addb(K3 + 'M2_DIMINTA', i, p['DIMINTA']); addb(K3 + 'M2_BARU', i, p['BARU']); addb(K3 + 'M2_HABIS', i, p['HABIS']); addb(K3 + 'M2_DIPERPANJANG', i, p['PANJANG'])
    add(K3 + 'TARIF_ACUAN', i, '*', p['ACUAN']); add(K3 + 'TARIF_LAMA', i, '*', p['LAMA']); add(K3 + 'TARIF_BARU', i, '*', p['BARU_T'])
    addb(K3 + 'PORSI_BARU', i, p['PORSI_BARU']); addb(K3 + 'PORSI_BEBAS_BERJALAN', i, p['BEBAS'])
    if p['DISKON']: addb(K3 + 'DISKON_SEWA', i, p['DISKON'])
for c, (tl, ko, ms, bb, fo, dp, pt, pm, bm, km, sc, tp, om, po, pk, ta) in {
        AN: (10, 90, 120, 6, 1000000, 3, 0.02, 0.5, 6, 0.02, 35000, 1650, 1700000, 0.06, 5000, 10000000),
        LN: (15, 45, 36, 2, 300000, 3, 0.1, 0.1, 3, 0.03, 65000, 1900, 3500000, 0.1, 5000, 12000000),
        KT: (20, 60, 36, 3, 500000, 3, 0.05, 0.3, 3, 0.05, 75000, 1800, None, None, 4000, None)}.items():
    i = ix(c=c)
    add(K3 + 'HARI_TERLAMBAT', i, '*', tl); add(K3 + 'HARI_KOSONG', i, '*', ko); add(K3 + 'MASA_SEWA', i, '*', ms); add(K3 + 'BULAN_BEBAS', i, '*', bb)
    add(K3 + 'FITOUT_PER_M2', i, '*', fo); add(K3 + 'DEPOSIT_BULAN', i, '*', dp); add(K3 + 'POTONG_PCT', i, '*', pt); add(K3 + 'PORSI_MUKA', i, '*', pm)
    add(K3 + 'BULAN_MUKA', i, '*', bm); add(K3 + 'KOMISI_PCT', i, '*', km); add(K3 + 'TARIF_SC', i, '*', sc); add(K3 + 'TARIF_PEMULIHAN', i, '*', tp)
    if om: add(K3 + 'OMZET_M2', i, '*', om); add(K3 + 'PERSEN_OMZET', i, '*', po)
    add(K3 + 'TARIF_PARKIR', i, '*', pk)
    if ta: add(K3 + 'TARIF_ATRIUM', i, '*', ta)                    # area promosi hanya di zona ritel
add(K3 + 'PORSI_SC', ix(t=ZR), '*', 0.7); add(K3 + 'PORSI_SC', ix(t=ZK), '*', 1)
add(K3 + 'PEMAKAIAN_LISTRIK', ix(t=ZR), '*', 45); add(K3 + 'PEMAKAIAN_LISTRIK', ix(t=ZK), '*', 25)
add(K3 + 'PEMAKAIAN_AIR', ix(t=ZR), '*', 0.3); add(K3 + 'PEMAKAIAN_AIR', ix(t=ZK), '*', 0.15)
add(K3 + 'HARGA_PEMASOK_LISTRIK', '', '*', 1450); add(K3 + 'HARGA_AIR', '', '*', 12000)
add(K3 + 'PORSI_TOR', '', '*', 0.5)
add(K3 + 'KENDARAAN_M2', ix(t=ZR), '*', 4); add(K3 + 'KENDARAAN_M2', ix(t=ZK), '*', 1.5)
addb(K3 + 'ATRIUM_TERJUAL', '', (24, 18, 26))
add(K3 + 'LISTRIK_GEDUNG', '', '*', 900000000); add(K3 + 'AIR_GEDUNG', '', '*', 120000000); add(K3 + 'PERAWATAN_ME', '', '*', 250000000)
add(K3 + 'PERAWATAN_BANGUNAN', '', '*', 180000000); add(K3 + 'KEBERSIHAN_KEAMANAN', '', '*', 650000000); add(K3 + 'ASURANSI_GEDUNG', '', '*', 90000000)
add(K3 + 'PERAWATAN_PER_M2', ix(t=ZR), '*', 0.05); add(K3 + 'PERAWATAN_PER_M2', ix(t=ZK), '*', 0.03)
addb(K3 + 'HARGA_PERAWATAN', '', (150000, 150000, 155000))
add(K3 + 'PEROLEHAN_PROPERTI', '', '2027-03', 2500000000)          # perluasan area food court
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ---------------------------------------------------------------- saldo awal dan neraca saldo pembuka
SA = []
def sa(id_, idx, v): SA.append([id_, idx, num(v)])
sa('L1.15.KAS', '', 12000000000)
for c, p, ck in ((AN, 950000000, 2000000), (LN, 2500000000, 25000000), (KT, 1070000000, 5000000)): sa('L1.14.PIUTANG', ix(c=c), p); sa('L1.14.CKPN_SALDO', ix(c=c), ck)
sa(E + 'STOK_UNIT', ix(m=BPG), 1200); sa(E + 'SALDO_BAHAN', ix(m=BPG), 180000000)
for c, ak, mk, dp, gl, ins in ((AN, 0, 1500000000, 2200000000, 600000000, 1200000000), (LN, 0, 0, 10000000000, 250000000, 900000000),
                               (KT, 160000000, 400000000, 2900000000, 120000000, 400000000)):
    sa(E + 'ASET_KONTRAK', ix(c=c), ak); sa(E + 'SALDO_MUKA', ix(c=c), mk); sa(E + 'SALDO_DEPOSIT', ix(c=c), dp)
    sa(E + 'SALDO_SEWA_GL', ix(c=c), gl); sa(E + 'SALDO_INSENTIF', ix(c=c), ins)
sa(E + 'SALDO_PROPERTI', '', 420000000000)
for a, (tj, um, ns, tg, ha, akm) in ASET.items():
    sa('L1.11.HARGA', ix(a=a), ha or 0); sa('L1.11.AKUM', ix(a=a), akm or 0); sa('L1.11.ADP', ix(a=a), 0)
sa('L1.12.PINJAMAN', ix(f='kredit investasi'), 120000000000); sa('L1.12.PINJAMAN', ix(f='rekening koran'), 0)
sa('L1.12.ROU', ix(l='genset sewa'), 0); sa('L1.12.LIAB_SEWA', ix(l='genset sewa'), 0)
sa('L1.12.PREPAID_SALDO', '', 60000000); sa('L1.12.AKRUAL', '', 400000000); sa('L1.12.PROVISI', '', 50000000)
sa('L1.14.UTANG_BAHAN', '', 160000000); sa('L1.14.UTANG_LAIN', '', 2500000000)
for k, (hc, gp, tj) in SDM.items():
    du = gp + tj
    sa('L1.9.UTANG_GAJI', ix(k=k), round(hc * du * F(4, 31))); sa('L1.9.UTANG_BPJS', ix(k=k), round(hc * du * F(11, 100) * F(12, 31)))
    sa('L1.9.UTANG_THR', ix(k=k), round(hc * du * F(9, 12))); sa('L1.9.UTANG_BONUS', ix(k=k), 0)
sa('L1.9.LIAB_IMBALAN', '', 1100000000)
sa('L1.13.SALDO_PPN', '', 700000000); sa('L1.13.UTANG_PPH', '', 300000000); sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', 14000000)
sa('L1.13.MODAL', '', 250000000000); sa('L1.13.AKUM_OCI', '', 0)
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', E + 'SALDO_BAHAN': 'PERS_BAHAN', E + 'ASET_KONTRAK': 'K5_ASET_KONTRAK',
         E + 'SALDO_MUKA': 'UM_JUAL', E + 'SALDO_DEPOSIT': 'K5_JAMINAN', E + 'SALDO_SEWA_GL': 'K5_ASET_SEWA_GL', E + 'SALDO_INSENTIF': 'K5_INSENTIF_TANGGUH',
         E + 'SALDO_PROPERTI': 'K5_PROP_INV', 'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM',
         'L1.11.ADP': 'ADP', 'L1.12.PINJAMAN': 'UTANG_BANK', 'L1.12.PREPAID_SALDO': 'PREPAID', 'L1.12.AKRUAL': 'AKRUAL', 'L1.12.PROVISI': 'PROVISI', 'L1.12.ROU': 'ROU',
         'L1.12.LIAB_SEWA': 'LIAB_SEWA', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA', 'L1.14.UTANG_LAIN': 'UTANG_LAIN', 'L1.9.UTANG_GAJI': 'UTANG_GAJI',
         'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR', 'L1.9.UTANG_BONUS': 'UTANG_BONUS', 'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN',
         'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.UTANG_PPH': 'UTANG_PPH', 'L1.13.PAJAK_TANGGUHAN_SALDO': 'ASET_PAJAK_TANGGUHAN', 'L1.13.MODAL': 'MODAL',
         'L1.13.AKUM_OCI': 'AKUM_OCI', 'L1.13.SALDO_LABA': 'SALDO_LABA'}
KREDIT = {'CKPN', 'AKUM', 'UTANG_BANK', 'AKRUAL', 'PROVISI', 'LIAB_SEWA', 'UTANG_USAHA', 'UTANG_LAIN', 'UM_JUAL', 'K5_JAMINAN', 'UTANG_GAJI',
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
