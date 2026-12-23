"""Menulis masukan REKAAN OPS-75 (pengusahaan konsesi infrastruktur: jalan tol, jalur rel, dan bandara; pendapatan tarif,
aeronautika, sewa komersial, konstruksi, dan kompensasi), tiga bulan BP Jan-Mar 2027.

Lapis umum berangkat dari masukan OPS-40 (engine sama, E5): baris tanpa kanal disalin, nama aset dan sewa disesuaikan, besaran
SDM, beban umum, aset, pinjaman, dan pajak ditulis ulang sesuai skala pemegang konsesi. Isian engine dan lapis khusus ditulis baru.
Isian ditulis pada lapis paling khusus: sel engine yang diisi lapis 3 lewat masuk_ke tidak diisi langsung (diperiksa di bawah).
Tiga perjanjian konsesi menghidupkan tiga model akuntansi: jalan tol = aset takberwujud (beroperasi, amortisasi menurut lalu lintas,
provisi pemeliharaan besar, denda pelayanan, pelebaran lajur di Maret); jalur rel = aset keuangan (perpanjangan jalur dibangun,
pembayaran ketersediaan, kompensasi tarif); bandara = campuran (terminal baru dibangun, bunga dikapitalisasi, liabilitas pembayaran
tetap, provisi). Pakai: python3 -I tulis_masukan.py
"""
import csv, os
from fractions import Fraction as F

B = '/home/claude/backtest'
SUMBER = B + '/OPS-40/masukan'
OUT = B + '/OPS-75'
MAS = OUT + '/masukan'
os.makedirs(MAS, exist_ok=True)
T = ['2027-01', '2027-02', '2027-03']
K3, E = 'L3.OPS75.', 'L2.E5.'

LJ, TM, RK = 'kapasitas lajur jalan atau rel', 'kapasitas terminal dan landasan', 'ruang komersial'
TP = [LJ, TM, RK]
TN, UE, MK, PS, PK, KS = 'pengguna tunai', 'pengguna uang elektronik', 'maskapai dan operator kereta', 'penyewa komersial', 'pemberi konsesi', 'konstruksi'
C = [TN, UE, MK, PS, PK, KS]
OM = 'bagi hasil omzet penyewa'
MT = 'material pemeliharaan jalan dan rel'
EN = 'listrik dan bahan bakar operasi'
TOL, REL, BDR = 'konsesi jalan tol', 'konsesi jalur rel', 'konsesi bandara'
O = [TOL, REL, BDR]
MODE = {TOL: 'ASET_TAKBERWUJUD', REL: 'ASET_KEUANGAN', BDR: 'CAMPURAN'}
BASIS = {LJ: 'BULANAN', TM: 'JAM', RK: 'BULANAN'}
GANTI = {'bangunan gudang berpendingin': 'gedung kantor dan gerbang', 'mesin pendingin': 'peralatan tol dan sistem', 'rak dan pendingin baru': 'peralatan gerbang baru',
         'forklift sewa': 'kendaraan patroli sewa'}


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
M9 = 1000000000

# ---------------------------------------------------------------- periode, anggota
W(MAS + '/periode.csv', ['periode', 'hari_kalender', 'status'], [[t, d, 'BP'] for t, d in zip(T, (31, 28, 31))])
ang = [['t', 'E5', t, f'L2.E5.BASIS_UPAH={BASIS[t]}'] for t in TP] + [['c', 'E5', c, ''] for c in C] + [['q', 'E5', OM, ''], ['m', 'E5', MT, ''], ['j', 'E5', EN, '']]
ang += [['o', 'E5', o, f'L2.E5.MODE_KONSESI={MODE[o]}'] for o in O]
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
               'L1.9.BAYAR_PESANGON', 'L1.9.UKUR_ULANG', 'L1.10.', 'L1.18.BIAYA_BERSAMA', 'L1.12.PROVISI_BEBAN', 'L1.12.PROVISI_PAKAI', 'L1.15.LAIN_LAIN',
               'L1.15.PDPT_BUNGA')
for r in is40:
    if not r['id'].startswith('L1.') or r['id'].startswith(TULIS_ULANG): continue
    add(r['id'], ganti(r['indeks']), r['periode'], r['nilai'])
SDM = {'LANGSUNG': (90, 5500000, 600000), 'TIDAK_LANGSUNG': (60, 5000000, 500000), 'STAF_PABRIK': (25, 11000000, 2000000), 'JUAL': (8, 9000000, 2000000),
       'UMUM': (30, 14000000, 4000000)}
for k, (hc, gp, tj) in SDM.items():
    add('L1.9.HC_DASAR', ix(k=k), '*', hc); add('L1.9.GAJI_POKOK', ix(k=k), '*', gp); add('L1.9.TUNJANGAN', ix(k=k), '*', tj)
add('L1.9.TARIF_JAM_HARIAN', '', '*', 30000)
for t in T: add('L1.9.IMBALAN_KERJA', '', t, 90000000)
add('L1.9.BAYAR_PESANGON', '', '2027-02', 60000000); add('L1.9.UKUR_ULANG', '', '2027-03', 40000000)
D = 'd=keuangan dan umum'
for g, v in (('SEWA_KANTOR', 0), ('UTIL_KANTOR', 45000000), ('PROFESIONAL', 350000000), ('ATK', 25000000), ('TI', 220000000), ('KOMUNIKASI', 40000000),
             ('PERJALANAN', 60000000), ('IZIN', 50000000), ('ASURANSI', 30000000), ('BANK', 15000000)):
    if v: add(f'L1.10.{g}_DASAR', D, '*', v)
for t in T: add('L1.18.BIAYA_BERSAMA', '', t, 600000000)
add('L1.12.PROVISI_BEBAN', '', '2027-01', 250000000); add('L1.12.PROVISI_PAKAI', '', '2027-03', 90000000)   # klaim kecelakaan pengguna jalan
add('L1.15.LAIN_LAIN', '', '2027-02', 120000000)
for t in T: add('L1.15.PDPT_BUNGA', '', t, 150000000)
# beban penjualan: komisi agen kartu langganan, promosi; tanpa ongkos kirim. Kanal konstruksi dan pemberi konsesi tanpa komisi.
add('L1.8.KOMISI_PCT', ix(c=UE), '*', 0.002)
addb('L1.8.PROMOSI_DASAR', '', (300000000, 200000000, 250000000))
for c, ck, dso, ppn in ((TN, 0, 1, 1), (UE, 0, 2, 1), (MK, 0.01, 30, 1), (PS, 0.02, 15, 1), (PK, 0, 0, 0), (KS, 0, 0, 0)):
    if ck: add('L1.14.CKPN_PCT', ix(c=c), '*', ck)
    if dso: add('L1.14.DSO', ix(c=c), '*', dso)
    add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', ppn)
add('L1.13.PORSI_PPN_MASUKAN', '', '*', 1)
add('L1.14.DPO_BAHAN', '', '*', 30); add('L1.14.DPO_LAIN', '', '*', 30)
# register aset tetap milik sendiri (infrastruktur konsesi ada di hak konsesi, bukan di sini)
ASET = {  # tujuan, umur, nilai sisa, tgl, harga awal, akum awal
    'gedung kantor dan gerbang': ('PABRIK', 240, None, '2017-01', 180 * M9, 72 * M9),
    'peralatan tol dan sistem': ('PABRIK', 96, 5 * M9, '2021-01', 95 * M9, 54 * M9),
    'peralatan gerbang baru': ('PABRIK', 96, None, None, None, None),
    'kendaraan operasional': ('JUAL', 96, 300000000, '2023-01', 6 * M9, 2850000000),
    'peralatan kantor': ('UMUM', 48, None, '2024-07', 4 * M9, 2500000000)}
for a, (tj, um, ns, tg, ha, ak) in ASET.items():
    add('L1.11.TUJUAN', ix(a=a), '*', tj); add('L1.11.UMUR', ix(a=a), '*', um)
    if ns: add('L1.11.NILAI_SISA', ix(a=a), '*', ns)
    if tg: add('L1.11.TGL', ix(a=a), '*', tg); add('L1.11.HARGA_AWAL', ix(a=a), '*', ha); add('L1.11.AKUM_AWAL', ix(a=a), '*', ak)
add('L1.11.CAPEX', ix(a='peralatan gerbang baru'), '2027-01', 4 * M9); add('L1.11.CAPEX', ix(a='peralatan gerbang baru'), '2027-02', 3 * M9)
add('L1.11.BULAN_SIAP', ix(a='peralatan gerbang baru'), '*', '2027-03')
add('L1.11.BULAN_LEPAS', ix(a='kendaraan operasional'), '*', '2027-03'); add('L1.11.HASIL_JUAL', ix(a='kendaraan operasional'), '2027-03', 3500000000)
add('L1.12.PREPAID_BAYAR', '', '2027-01', 1800000000)             # premi asuransi kantor dan kendaraan setahun
for t in ('2027-02', '2027-03'): add('L1.12.BAYAR_SEWA', ix(l='kendaraan patroli sewa'), t, 180000000)
for f, jn, bg in (('kredit investasi', 'BERJANGKA', 0.095), ('rekening koran', 'REVOLVER', 0.11)):
    add('L1.12.JENIS', ix(f=f), '*', jn); add('L1.12.BUNGA_PCT', ix(f=f), '*', bg)
for t in T: add('L1.12.ANGSURAN', ix(f='kredit investasi'), t, 15 * M9)
add('L1.12.PLAFON', ix(f='rekening koran'), '*', 150 * M9); add('L1.12.KAS_MIN', '', '*', 40 * M9)
for t in T: add('L1.13.PPH25', '', t, 2800000000); add('L1.13.KOREKSI', '', t, 150000000)
for t, v in zip(T, (210000000, 230000000, 240000000)): add('L1.13.PAJAK_TANGGUHAN_SALDO', '', t, v)
add('L1.13.BAYAR_PPH29', '', '2027-03', 4 * M9)

# ---- engine: hanya sel yang TIDAK diisi lapis khusus
for t in TP: add(E + 'BASIS_UPAH', ix(t=t), '*', BASIS[t])
add(E + 'LUAS_UNIT', ix(t=LJ), '*', 3500); add(E + 'LUAS_UNIT', ix(t=TM), '*', 2000); add(E + 'LUAS_UNIT', ix(t=RK), '*', 1)   # m² area dirawat per unit
addb(E + 'UNIT_TUTUP', ix(t=LJ), (None, 12, None))              # Feb: 12 lajur-km ditutup untuk pelapisan ulang (pekerjaan besar)
add(E + 'JAM_ORANG_HARI', '', '*', 8)
add(E + 'DIO_BAHAN', ix(m=MT), '*', 20)
add(E + 'PORSI_BERSAMA', '', '*', 1)
for g, v in {'LISTRIK': 120000, 'AIR': 15, 'PEML_ALAT': 90000}.items(): add(E + f'POOL_{g}_TARIF', '', '*', v)   # listrik dan alat per jam alat, air per unit-waktu terjual
for g, v in {'SDM tidak langsung': 0.2, 'listrik fasilitas': 0.5, 'air dan utilitas': 0.4, 'pemeliharaan peralatan': 0.3}.items():
    add(E + 'POOL_VAR_PCT', ix(g=g), '*', v)

# ---- lapis khusus OPS-75: kapasitas, permintaan, tarif
add(K3 + 'LAJUR_KM', '', '*', 160); add(K3 + 'KAP_TERMINAL', '', '*', 10); add(K3 + 'RUANG_SEWA', '', '*', 12000)
add(K3 + 'PUTARAN_HARI', ix(t=LJ), '*', 500); add(K3 + 'PUTARAN_HARI', ix(t=TM), '*', 900); add(K3 + 'PUTARAN_HARI', ix(t=RK), '*', 1)
DEM = {(LJ, TN): (420000, 300000, 400000), (LJ, UE): (1750000, 1300000, 1720000), (LJ, MK): (30000, 27000, 30000),
       (TM, MK): (230000, 160000, 210000), (RK, PS): (294500, 252000, 303800)}
for (t, c), vs in DEM.items(): addb(K3 + 'LALIN_DIMINTA', ix(t=t, c=c), vs)
for (t, c), v in {(LJ, TN): 12000, (LJ, UE): 12000, (LJ, MK): 35000, (TM, MK): 50000, (RK, PS): 7000}.items(): add(K3 + 'TARIF_LAMA', ix(t=t, c=c), '*', v)
for c in (TN, UE): add(K3 + 'TARIF_USUL', ix(t=LJ, c=c), '2027-03', 12600)     # penyesuaian tarif tol 5% berlaku Maret
add(K3 + 'DISKON_LANGGANAN', ix(t=LJ, c=UE), '*', 0.02); add(K3 + 'DISKON_LANGGANAN', ix(t=TM, c=MK), '*', 0.03)
add(K3 + 'KEBOCORAN_PCT', ix(t=LJ, c=TN), '*', 0.004); add(K3 + 'KEBOCORAN_PCT', ix(t=LJ, c=UE), '*', 0.006)
addb(K3 + 'MIN_TAGIH_KONTRAK', ix(t=RK, c=PS), (290000, 270000, 290000))        # Feb: minimum kontrak di atas ruang tersewa
add(K3 + 'OMZET_PER_RUANG', '', '*', 30000); add(K3 + 'PERSEN_OMZET', '', '*', 0.07)
add(K3 + 'TERIMA_MUKA_KANAL', ix(c=PS), '2027-01', 2400000000); add(K3 + 'TERIMA_MUKA_KANAL', ix(c=UE), '2027-01', 300000000)
add(K3 + 'MASA_MUKA_KANAL', ix(c=PS), '*', 6); add(K3 + 'MASA_MUKA_KANAL', ix(c=UE), '*', 3)
add(K3 + 'JAMINAN_TERIMA', ix(c=PS), '2027-01', 500000000); add(K3 + 'JAMINAN_TERIMA', ix(c=PS), '2027-03', 200000000)
add(K3 + 'JAMINAN_KEMBALI', ix(c=PS), '2027-02', 150000000)
add(K3 + 'HARI_TAGIH_KOMERSIAL', ix(c=PS), '*', 5); add(K3 + 'HARI_TAGIH_KOMERSIAL', ix(c=MK), '*', 10)
# operasi
add(K3 + 'JAM_ORANG_UNIT', ix(t=LJ), '*', 0.004); add(K3 + 'JAM_ORANG_UNIT', ix(t=TM), '*', 0.02); add(K3 + 'JAM_ORANG_UNIT', ix(t=RK), '*', 0.002)
add(K3 + 'JAM_ALAT_UNIT', ix(t=LJ), '*', 0.0005); add(K3 + 'JAM_ALAT_UNIT', ix(t=TM), '*', 0.002)
add(K3 + 'PAKAI_MATERIAL', ix(t=LJ, m=MT), '*', 0.01); add(K3 + 'PAKAI_MATERIAL', ix(t=TM, m=MT), '*', 0.002)
addb(K3 + 'HARGA_MATERIAL', ix(m=MT), (15000, 15000, 15500))
add(K3 + 'ENERGI_PER_UNIT', ix(t=LJ, j=EN), '*', 0.05); add(K3 + 'ENERGI_PER_UNIT', ix(t=TM, j=EN), '*', 1.5); add(K3 + 'ENERGI_PER_UNIT', ix(t=RK, j=EN), '*', 0.3)
add(K3 + 'HARGA_ENERGI_OPS', ix(j=EN), '*', 1500)
for k, v in (('LISTRIK_FASILITAS', 400000000), ('AIR_FASILITAS', 120000000), ('PEML_ALAT_RUTIN', 350000000), ('PEML_JALAN_REL', 900000000),
             ('KEAMANAN_KEBERSIHAN', 750000000), ('KESELAMATAN_LAYANAN', 200000000), ('ASURANSI_ASET', 450000000)):
    add(K3 + k, '', '*', v)
add(K3 + 'UTIL_NORMAL', '', '*', 0.8)
# konsesi
for o in O: add(K3 + 'MODE_AKUNTANSI', ix(o=o), '*', MODE[o])
add(K3 + 'PORSI_JAMINAN', ix(o=REL), '*', 1); add(K3 + 'PORSI_JAMINAN', ix(o=BDR), '*', 0.4)
for o, vs in {TOL: (None, None, 5 * M9), REL: (8 * M9, 6 * M9, 9 * M9), BDR: (12 * M9, 10 * M9, 14 * M9)}.items(): addb(K3 + 'BIAYA_SERTIFIKAT', ix(o=o), vs)
add(K3 + 'MARGIN_KONSTR', ix(o=TOL), '*', 0.03); add(K3 + 'MARGIN_KONSTR', ix(o=REL), '*', 0.05); add(K3 + 'MARGIN_KONSTR', ix(o=BDR), '*', 0.04)
add(K3 + 'PORSI_KANAL_KONSTRUKSI', ix(c=KS), '*', 1)
add(K3 + 'HARI_UTANG_KONTRAKTOR', '', '*', 45)
add(K3 + 'TARIF_BUNGA_KAPITAL', ix(o=BDR), '*', 0.095)
for o, v in {TOL: 0.8, REL: 0.05, BDR: 0.15}.items(): add(K3 + 'PORSI_LALIN_KONSESI', ix(o=o), '*', v)
addb(K3 + 'SISA_LALIN_PROYEKSI', ix(o=TOL), (1100000000, 1097820000, 1096200000))
for o, b0 in {TOL: 300, REL: 360, BDR: 420}.items(): addb(K3 + 'SISA_BULAN_MASA', ix(o=o), (b0, b0 - 1, b0 - 2))
add(K3 + 'SUKU_EFEKTIF', ix(o=REL), '*', 0.09); add(K3 + 'SUKU_EFEKTIF', ix(o=BDR), '*', 0.09)
add(K3 + 'PEMBAYARAN_KETERSEDIAAN', ix(o=REL), '2027-03', 5 * M9)
add(K3 + 'PERSEN_BAGI_HASIL', ix(o=TOL), '*', 0.01); add(K3 + 'PERSEN_BAGI_HASIL', ix(o=BDR), '*', 0.05)
add(K3 + 'KEWAJIBAN_TETAP', ix(o=BDR), '2027-02', 10 * M9)         # hak tambahan atas lahan landasan, dibayar bertahap
add(K3 + 'TARIF_AKRESI', ix(o=BDR), '*', 0.085)
add(K3 + 'BAYAR_TETAP', ix(o=BDR), '2027-03', 3 * M9)
addb(K3 + 'KLAIM_KOMP', ix(o=REL), (1500000000, 1500000000, 1500000000)); add(K3 + 'KLAIM_KOMP', ix(o=TOL), '2027-02', 2 * M9)   # tol: tarif tertunda Feb
add(K3 + 'PORSI_KANAL_KOMPENSASI', ix(c=PK), '*', 1)
add(K3 + 'TERIMA_KOMP', ix(o=REL), '2027-03', 3 * M9)
add(K3 + 'ESTIMASI_BESAR', ix(o=TOL), '*', 60 * M9); add(K3 + 'ESTIMASI_BESAR', ix(o=BDR), '*', 24 * M9)
add(K3 + 'SIKLUS_PEML', ix(o=TOL), '*', 60); add(K3 + 'SIKLUS_PEML', ix(o=BDR), '*', 96)
add(K3 + 'DISKONTO_PEML', ix(o=TOL), '*', 0.08); add(K3 + 'DISKONTO_PEML', ix(o=BDR), '*', 0.08)
add(K3 + 'PEKERJAAN_BESAR', ix(o=TOL), '2027-02', 6 * M9)
add(K3 + 'HARI_LANGGAR', ix(o=TOL), '2027-02', 3); add(K3 + 'DENDA_PER_HARI', ix(o=TOL), '*', 25000000)
add(K3 + 'PERSEN_BIAYA_PENERBIT', ix(c=UE), '*', 0.01)
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ---------------------------------------------------------------- saldo awal dan neraca saldo pembuka
SA = []
def sa(id_, idx, v): SA.append([id_, idx, num(v)])
sa('L1.15.KAS', '', 85 * M9)
for c, p, ck in ((TN, 450000000, 0), (UE, 1500000000, 0), (MK, 13 * M9, 130000000), (PS, 1300000000, 26000000), (PK, 0, 0), (KS, 0, 0)):
    sa('L1.14.PIUTANG', ix(c=c), p); sa('L1.14.CKPN_SALDO', ix(c=c), ck)
sa(E + 'STOK_UNIT', ix(m=MT), 15000); sa(E + 'SALDO_BAHAN', ix(m=MT), 225000000)
for c, ak, mk, dp in ((TN, 0, 0, 0), (UE, 0, 0, 0), (MK, 3600000000, 0, 0), (PS, 330000000, 800000000, 3 * M9), (PK, 0, 0, 0), (KS, 0, 0, 0)):
    sa(E + 'ASET_KONTRAK', ix(c=c), ak); sa(E + 'SALDO_MUKA', ix(c=c), mk); sa(E + 'SALDO_DEPOSIT', ix(c=c), dp)
KON = {  # hak, piutang konsesi, utang bagi hasil, liabilitas konsesi, provisi, piutang kompensasi, utang kontraktor
    TOL: (2600 * M9, 0, 300000000, 0, 18 * M9, 0, 0),
    REL: (0, 150 * M9, 0, 0, 0, 4 * M9, 11280000000),
    BDR: (320 * M9, 60 * M9, 290000000, 85 * M9, 5 * M9, 0, 17720000000)}
for o, (hk, pk, ub, lk, pv, km, ut) in KON.items():
    for id_, v in (('SALDO_HAK', hk), ('SALDO_PIUT_KONS', pk), ('SALDO_UTANG_BAGI', ub), ('SALDO_LIAB_KONS', lk), ('SALDO_PROVISI', pv), ('SALDO_PIUT_KOMP', km),
                   ('UTANG_KONTRAKTOR', ut)):
        sa(E + id_, ix(o=o), v)
for a, (tj, um, ns, tg, ha, akm) in ASET.items():
    sa('L1.11.HARGA', ix(a=a), ha or 0); sa('L1.11.AKUM', ix(a=a), akm or 0); sa('L1.11.ADP', ix(a=a), 0)
sa('L1.12.PINJAMAN', ix(f='kredit investasi'), 1700 * M9); sa('L1.12.PINJAMAN', ix(f='rekening koran'), 0)
sa('L1.12.ROU', ix(l='kendaraan patroli sewa'), 0); sa('L1.12.LIAB_SEWA', ix(l='kendaraan patroli sewa'), 0)
sa('L1.12.PREPAID_SALDO', '', 300000000); sa('L1.12.AKRUAL', '', 4 * M9); sa('L1.12.PROVISI', '', 400000000)
sa('L1.14.UTANG_BAHAN', '', 250000000); sa('L1.14.UTANG_LAIN', '', 6 * M9)
for k, (hc, gp, tj) in SDM.items():
    du = gp + tj
    sa('L1.9.UTANG_GAJI', ix(k=k), round(hc * du * F(4, 31))); sa('L1.9.UTANG_BPJS', ix(k=k), round(hc * du * F(11, 100) * F(12, 31)))
    sa('L1.9.UTANG_THR', ix(k=k), round(hc * du * F(9, 12))); sa('L1.9.UTANG_BONUS', ix(k=k), 0)
sa('L1.9.LIAB_IMBALAN', '', 12 * M9)
sa('L1.13.SALDO_PPN', '', 3 * M9); sa('L1.13.UTANG_PPH', '', 4 * M9); sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', 200000000)
sa('L1.13.MODAL', '', 900 * M9); sa('L1.13.AKUM_OCI', '', 0)
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', E + 'SALDO_BAHAN': 'PERS_BAHAN', E + 'ASET_KONTRAK': 'K5_ASET_KONTRAK',
         E + 'SALDO_MUKA': 'UM_JUAL', E + 'SALDO_DEPOSIT': 'K5_JAMINAN', 'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM',
         'L1.11.ADP': 'ADP', 'L1.12.PINJAMAN': 'UTANG_BANK', 'L1.12.PREPAID_SALDO': 'PREPAID', 'L1.12.AKRUAL': 'AKRUAL', 'L1.12.PROVISI': 'PROVISI', 'L1.12.ROU': 'ROU',
         'L1.12.LIAB_SEWA': 'LIAB_SEWA', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA', 'L1.14.UTANG_LAIN': 'UTANG_LAIN', 'L1.9.UTANG_GAJI': 'UTANG_GAJI',
         'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR', 'L1.9.UTANG_BONUS': 'UTANG_BONUS', 'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN',
         'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.UTANG_PPH': 'UTANG_PPH', 'L1.13.PAJAK_TANGGUHAN_SALDO': 'ASET_PAJAK_TANGGUHAN', 'L1.13.MODAL': 'MODAL',
         'L1.13.AKUM_OCI': 'AKUM_OCI', 'L1.13.SALDO_LABA': 'SALDO_LABA',
         E + 'SALDO_HAK': 'K17_HAK_KONSESI', E + 'SALDO_PIUT_KONS': 'K17_PIUT_KONSESI', E + 'SALDO_PIUT_KOMP': 'K17_PIUT_KOMPENSASI',
         E + 'UTANG_KONTRAKTOR': 'K17_UTANG_KONTRAKTOR', E + 'SALDO_LIAB_KONS': 'K17_LIAB_KONSESI', E + 'SALDO_UTANG_BAGI': 'K17_UTANG_PEMBERI',
         E + 'SALDO_PROVISI': 'K17_PROVISI_PEML'}
KREDIT = {'CKPN', 'AKUM', 'UTANG_BANK', 'AKRUAL', 'PROVISI', 'LIAB_SEWA', 'UTANG_USAHA', 'UTANG_LAIN', 'UM_JUAL', 'K5_JAMINAN', 'UTANG_GAJI',
          'UTANG_BPJS', 'UTANG_THR', 'UTANG_BONUS', 'LIAB_IMBALAN', 'UTANG_PPN', 'UTANG_PPH', 'MODAL', 'AKUM_OCI', 'SALDO_LABA',
          'K17_UTANG_KONTRAKTOR', 'K17_LIAB_KONSESI', 'K17_UTANG_PEMBERI', 'K17_PROVISI_PEML'}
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
