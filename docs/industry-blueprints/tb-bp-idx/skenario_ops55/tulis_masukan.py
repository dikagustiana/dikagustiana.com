"""Menulis masukan REKAAN OPS-55 (taman rekreasi dengan kuota pengunjung harian dan slot venue acara; kanal loket, online, agen),
tiga bulan BP Jan-Mar 2027.

Lapis umum berangkat dari masukan OPS-40 (engine sama, E5): baris tanpa kanal disalin, nama aset dan sewa disesuaikan, besaran
SDM, aset, pinjaman, pajak, dan dividen ditulis ulang sesuai skala taman rekreasi. Isian engine dan lapis khusus ditulis baru.
Isian ditulis pada lapis paling khusus: sel engine yang diisi lapis 3 lewat masuk_ke tidak diisi langsung (diperiksa di bawah).
Jasa hiburan dikenai pajak daerah, bukan PPN: porsi kena PPN dan porsi PPN masukan dikreditkan diisi nol; pajak hiburan atas tiket dan
sewa venue diisi langsung di engine (L2.E5.PUNGUT_PCT), karena lapis khusus tidak punya barisnya.
Pakai: python3 -I tulis_masukan.py
"""
import csv, os
from fractions import Fraction as F

B = '/home/claude/backtest'
SUMBER = B + '/OPS-40/masukan'
OUT = B + '/OPS-55'
MAS = OUT + '/masukan'
os.makedirs(MAS, exist_ok=True)
T = ['2027-01', '2027-02', '2027-03']
K3, E = 'L3.OPS55.', 'L2.E5.'

KP, SV = 'kuota pengunjung', 'slot venue'
TP = [KP, SV]
LK, ON, AG = 'kanal loket', 'kanal online', 'kanal agen'
C = [LK, ON, AG]
FN, MC, WH = 'makanan dan minuman', 'merchandise', 'wahana berbayar'
Q = [FN, MC, WH]
BF, SM, KK = 'bahan makanan minuman', 'stok merchandise', 'bahan kimia kolam'
M = [BF, SM, KK]
LS, AR = 'listrik', 'air'
J = [LS, AR]
BASIS = {KP: 'JAM', SV: 'BULANAN'}
GANTI = {'bangunan gudang berpendingin': 'bangunan dan kolam', 'mesin pendingin': 'wahana dan mesin', 'rak dan pendingin baru': 'wahana baru',
         'forklift sewa': 'kereta wisata sewa'}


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
SDM = {'LANGSUNG': (60, 4600000, 400000), 'TIDAK_LANGSUNG': (35, 4500000, 400000), 'STAF_PABRIK': (8, 9500000, 1500000), 'JUAL': (6, 7000000, 1500000),
       'UMUM': (9, 10000000, 2500000)}
for k, (hc, gp, tj) in SDM.items():
    add('L1.9.HC_DASAR', ix(k=k), '*', hc); add('L1.9.GAJI_POKOK', ix(k=k), '*', gp); add('L1.9.TUNJANGAN', ix(k=k), '*', tj)
add('L1.9.TARIF_JAM_HARIAN', '', '*', 22000)
for t in T: add('L1.9.IMBALAN_KERJA', '', t, 10000000)
D = 'd=keuangan dan umum'
for g, v in (('SEWA_KANTOR', 0), ('UTIL_KANTOR', 5000000), ('PROFESIONAL', 25000000), ('ATK', 3000000), ('TI', 18000000), ('KOMUNIKASI', 4000000),
             ('PERJALANAN', 4000000), ('IZIN', 8000000)):
    if v: add(f'L1.10.{g}_DASAR', D, '*', v)
for t in T: add('L1.18.BIAYA_BERSAMA', '', t, 50000000)
add('L1.12.PROVISI_BEBAN', '', '2027-01', 15000000); add('L1.12.PROVISI_PAKAI', '', '2027-02', 6000000)   # klaim cedera pengunjung
add('L1.15.LAIN_LAIN', '', '2027-03', 4000000)
for t in T: add('L1.15.PDPT_BUNGA', '', t, 2000000)
# beban penjualan: komisi agen lewat L1.8.KOMISI (catatan registry L3.OPS55.KOMISI_AGEN), promosi musiman, listing di platform online; tanpa ongkos kirim
add('L1.8.KOMISI_PCT', ix(c=AG), '*', 0.1)
addb('L1.8.PROMOSI_DASAR', '', (150000000, 70000000, 110000000))
add('L1.8.LISTING', ix(c=ON), '2027-03', 12000000)
for c, ck, dso in ((LK, 0, 0), (ON, 0.002, 3), (AG, 0.015, 30)):
    if ck: add('L1.14.CKPN_PCT', ix(c=c), '*', ck)
    add('L1.14.DSO', ix(c=c), '*', dso); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', 0)
add('L1.13.PORSI_PPN_MASUKAN', '', '*', 0)
add('L1.14.DPO_BAHAN', '', '*', 30); add('L1.14.DPO_LAIN', '', '*', 25)
# register aset tetap
ASET = {  # tujuan, umur, nilai sisa, tgl, harga awal, akum awal
    'bangunan dan kolam': ('PABRIK', 300, None, '2017-01', 38000000000, 15200000000),
    'wahana dan mesin': ('PABRIK', 120, 1200000000, '2019-01', 14000000000, 9600000000),
    'wahana baru': ('PABRIK', 120, None, None, None, None),
    'kendaraan operasional': ('JUAL', 96, 50000000, '2023-01', 360000000, 155000000),
    'peralatan kantor': ('UMUM', 48, None, '2024-07', 300000000, 187500000)}
for a, (tj, um, ns, tg, ha, ak) in ASET.items():
    add('L1.11.TUJUAN', ix(a=a), '*', tj); add('L1.11.UMUR', ix(a=a), '*', um)
    if ns: add('L1.11.NILAI_SISA', ix(a=a), '*', ns)
    if tg: add('L1.11.TGL', ix(a=a), '*', tg); add('L1.11.HARGA_AWAL', ix(a=a), '*', ha); add('L1.11.AKUM_AWAL', ix(a=a), '*', ak)
add('L1.11.CAPEX', ix(a='wahana baru'), '2027-01', 700000000); add('L1.11.CAPEX', ix(a='wahana baru'), '2027-02', 1100000000)
add('L1.11.BULAN_SIAP', ix(a='wahana baru'), '*', '2027-03')
add('L1.11.BULAN_LEPAS', ix(a='kendaraan operasional'), '*', '2027-03'); add('L1.11.HASIL_JUAL', ix(a='kendaraan operasional'), '2027-03', 200000000)
add('L1.12.PREPAID_BAYAR', '', '2027-01', 120000000)              # premi asuransi gedung setahun
for t in ('2027-02', '2027-03'): add('L1.12.BAYAR_SEWA', ix(l='kereta wisata sewa'), t, 15000000)
for f, jn, bg in (('kredit investasi', 'BERJANGKA', 0.105), ('rekening koran', 'REVOLVER', 0.125)):
    add('L1.12.JENIS', ix(f=f), '*', jn); add('L1.12.BUNGA_PCT', ix(f=f), '*', bg)
for t in T: add('L1.12.ANGSURAN', ix(f='kredit investasi'), t, 250000000)
add('L1.12.PLAFON', ix(f='rekening koran'), '*', 2500000000); add('L1.12.KAS_MIN', '', '*', 1000000000)
for t, v in zip(T, (250000000, 250000000, 250000000)): add('L1.13.PPH25', '', t, v); add('L1.13.KOREKSI', '', t, 6000000)
for t, v in zip(T, (9000000, 9500000, 10000000)): add('L1.13.PAJAK_TANGGUHAN_SALDO', '', t, v)
add('L1.13.BAYAR_PPH29', '', '2027-03', 120000000)
add('L1.13.DIVIDEN', '', '2027-03', 3000000000)

# ---- engine: hanya sel yang TIDAK diisi lapis khusus
for t in TP: add(E + 'BASIS_UPAH', ix(t=t), '*', BASIS[t])
add(E + 'LUAS_UNIT', ix(t=KP), '*', 25); add(E + 'LUAS_UNIT', ix(t=SV), '*', 400)       # m² area per kuota pengunjung dan per slot venue
add(E + 'JAM_ALAT_UNIT', ix(t=KP), '*', 0.05); add(E + 'JAM_ALAT_UNIT', ix(t=SV), '*', 6)  # jam wahana dan pompa per pengunjung; jam peralatan per acara
add(E + 'JAM_ORANG_HARI', '', '*', 8)
for (t, j), v in {(KP, LS): 1.5, (KP, AR): 0.08, (SV, LS): 250, (SV, AR): 3}.items(): add(E + 'ENERGI_UNIT', ix(t=t, j=j), '*', v)
add(E + 'HARGA_ENERGI', ix(j=LS), '*', 1450); add(E + 'HARGA_ENERGI', ix(j=AR), '*', 12000)
for m, d in ((BF, 7), (SM, 45), (KK, 30)): add(E + 'DIO_BAHAN', ix(m=m), '*', d)
for c in C: add(E + 'PUNGUT_PCT', ix(c=c), '*', 0.1)            # pajak hiburan atas tiket dan sewa venue, disetor bulan berikutnya
add(E + 'HARI_BELUM_TAGIH', ix(c=AG), '*', 2)                    # rombongan agen yang sudah berkunjung belum ditagih
addb(E + 'BEBAN_JUAL_LAIN', ix(c=AG), (6000000, 4000000, 6000000))   # famtrip agen
add(E + 'PORSI_BERSAMA', '', '*', 1)
POOL = {'PEML_BANG': 75000000, 'KEBERSIHAN': 85000000, 'MUTU': 25000000}
for g, v in POOL.items(): add(E + f'POOL_{g}_DASAR', '', '*', v)
for g, v in {'LISTRIK': 20000, 'AIR': 300, 'PEML_ALAT': 12000}.items(): add(E + f'POOL_{g}_TARIF', '', '*', v)   # listrik dan perawatan per jam alat, air per unit-waktu
for g, v in {'SDM tidak langsung': 0.2, 'listrik fasilitas': 0.5, 'air dan utilitas': 0.4, 'pemeliharaan peralatan': 0.3}.items():
    add(E + 'POOL_VAR_PCT', ix(g=g), '*', v)
add(E + 'OKUPANSI_NORMAL', '', '*', 0.65)

# ---- lapis khusus OPS-55
add(K3 + 'KAP_HARIAN', '', '*', 1200); add(K3 + 'SLOT_HARIAN', '', '*', 3)
addb(K3 + 'HARI_TUTUP_OPS', ix(t=KP), (None, 3, None)); addb(K3 + 'HARI_TUTUP_OPS', ix(t=SV), (None, 3, None))   # Feb: pemeliharaan tahunan kolam
add(K3 + 'PUTARAN_HARI', ix(t=KP), '*', 1); add(K3 + 'PUTARAN_HARI', ix(t=SV), '*', 1)
add(K3 + 'KAP_WAHANA_JAM', '', '*', 250); add(K3 + 'SIKLUS_JAM', '', '*', 10); add(K3 + 'PENUMPANG_SIKLUS', '', '*', 30)
add(K3 + 'JAM_OPERASI_WAHANA', '', '*', 10)
for c, vs in {LK: (12000, 5000, 8000), ON: (19000, 7500, 12500), AG: (9000, 3000, 6000)}.items(): addb(K3 + 'PENGUNJUNG_DIMINTA', ix(c=c), vs)
for c, vs in {ON: (30, 20, 35), AG: (40, 25, 45)}.items(): addb(K3 + 'SLOT_DIMINTA', ix(c=c), vs)
for c, v in {LK: 100000, ON: 95000, AG: 85000}.items(): add(K3 + 'HARGA_TIKET', ix(c=c), '*', v)
for c in C: addb(K3 + 'PREMI_MUSIM', ix(c=c), (0.15, None, 0.05))          # Jan libur sekolah, Mar libur panjang
add(K3 + 'DISKON_PAKET', ix(c=ON), '*', 0.05); add(K3 + 'DISKON_PAKET', ix(c=AG), '*', 0.1)
add(K3 + 'TARIF_VENUE', ix(c=ON), '*', 7500000); add(K3 + 'TARIF_VENUE', ix(c=AG), '*', 7000000)
add(K3 + 'PORSI_MUKA', ix(c=ON), '*', 0.5); add(K3 + 'PORSI_MUKA', ix(c=AG), '*', 0.3)
add(K3 + 'MASA_TIKET_MUKA', ix(c=ON), '*', 2); add(K3 + 'MASA_TIKET_MUKA', ix(c=AG), '*', 3)
add(K3 + 'NOSHOW_PCT', ix(c=ON), '*', 0.03); add(K3 + 'NOSHOW_PCT', ix(c=AG), '*', 0.01)
addb(K3 + 'JAM_HENTI_WAHANA', '', (20, 40, 10))
for c, v in {LK: 0.5, ON: 0.5, AG: 0.3}.items(): add(K3 + 'KOMPENSASI_PCT', ix(c=c), '*', v)
add(K3 + 'BELANJA_FNB', '', '*', 1); add(K3 + 'BELANJA_MERCH', '', '*', 0.1); add(K3 + 'BELANJA_WAHANA', '', '*', 0.4)
for c, (fb, mc, wh) in {LK: (45000, 120000, 25000), ON: (45000, 120000, 25000), AG: (40000, 110000, 20000)}.items():
    add(K3 + 'CHECK_FNB', ix(c=c), '*', fb); add(K3 + 'CHECK_MERCH', ix(c=c), '*', mc); add(K3 + 'TARIF_WAHANA_TAMBAHAN', ix(c=c), '*', wh)
add(K3 + 'RESEP_FNB', '', '*', 0.35); add(K3 + 'RESEP_MERCH', '', '*', 1)
addb(K3 + 'HARGA_FNB', '', (40000, 40000, 41500)); add(K3 + 'HARGA_MERCH', '', '*', 55000)
add(K3 + 'KIMIA_PENGUNJUNG', '', '*', 0.02); add(K3 + 'HARGA_KIMIA', '', '*', 35000)
addb(K3 + 'HARIAN_LEPAS', '', (25, 8, 15))
add(K3 + 'JAM_ORANG_PENGUNJUNG', '', '*', 0.25); add(K3 + 'JAM_ORANG_SLOT', '', '*', 12)
add(K3 + 'LISTRIK_TETAP', '', '*', 130000000); add(K3 + 'AIR_TETAP', '', '*', 45000000)
add(K3 + 'PERAWATAN_WAHANA', '', '*', 95000000); add(K3 + 'ASURANSI_WAHANA', '', '*', 40000000)
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ---------------------------------------------------------------- saldo awal dan neraca saldo pembuka
SA = []
def sa(id_, idx, v): SA.append([id_, idx, num(v)])
sa('L1.15.KAS', '', 2200000000)
for c, p, ck in ((LK, 0, 0), (ON, 120000000, 240000), (AG, 700000000, 10500000)): sa('L1.14.PIUTANG', ix(c=c), p); sa('L1.14.CKPN_SALDO', ix(c=c), ck)
for m, u, n in ((BF, 900, 36000000), (SM, 1500, 82500000), (KK, 600, 21000000)): sa(E + 'STOK_UNIT', ix(m=m), u); sa(E + 'SALDO_BAHAN', ix(m=m), n)
for c, ak, mk, dp, pg in ((LK, 0, 0, 0, 110000000), (ON, 0, 450000000, 0, 170000000), (AG, 30000000, 250000000, 0, 80000000)):
    sa(E + 'ASET_KONTRAK', ix(c=c), ak); sa(E + 'SALDO_MUKA', ix(c=c), mk); sa(E + 'SALDO_DEPOSIT', ix(c=c), dp); sa(E + 'SALDO_PUNGUT', ix(c=c), pg)
for a, (tj, um, ns, tg, ha, akm) in ASET.items():
    sa('L1.11.HARGA', ix(a=a), ha or 0); sa('L1.11.AKUM', ix(a=a), akm or 0); sa('L1.11.ADP', ix(a=a), 0)
sa('L1.12.PINJAMAN', ix(f='kredit investasi'), 15000000000); sa('L1.12.PINJAMAN', ix(f='rekening koran'), 400000000)
sa('L1.12.ROU', ix(l='kereta wisata sewa'), 0); sa('L1.12.LIAB_SEWA', ix(l='kereta wisata sewa'), 0)
sa('L1.12.PREPAID_SALDO', '', 20000000); sa('L1.12.AKRUAL', '', 120000000); sa('L1.12.PROVISI', '', 30000000)
sa('L1.14.UTANG_BAHAN', '', 110000000); sa('L1.14.UTANG_LAIN', '', 380000000)
for k, (hc, gp, tj) in SDM.items():
    du = gp + tj
    sa('L1.9.UTANG_GAJI', ix(k=k), round(hc * du * F(4, 31))); sa('L1.9.UTANG_BPJS', ix(k=k), round(hc * du * F(11, 100) * F(12, 31)))
    sa('L1.9.UTANG_THR', ix(k=k), round(hc * du * F(9, 12))); sa('L1.9.UTANG_BONUS', ix(k=k), 0)
sa('L1.9.LIAB_IMBALAN', '', 750000000)
sa('L1.13.SALDO_PPN', '', 0); sa('L1.13.UTANG_PPH', '', 150000000); sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', 8500000)
sa('L1.13.MODAL', '', 8000000000); sa('L1.13.AKUM_OCI', '', 0)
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
