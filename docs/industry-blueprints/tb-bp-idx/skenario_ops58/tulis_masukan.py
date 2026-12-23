"""Menulis masukan REKAAN OPS-58 (kontraktor jasa pengeboran: rig darat dan rig lepas pantai disewakan per hari rig), tiga bulan BP Jan-Mar 2027.

Lapis umum berangkat dari masukan OPS-40 (engine sama, E5): baris tanpa kanal disalin, nama sewa disesuaikan, besaran
SDM, register aset, pinjaman, pajak, dan dividen ditulis ulang sesuai skala kontraktor pengeboran. Isian engine dan lapis khusus ditulis baru.
Isian ditulis pada lapis paling khusus: sel engine yang diisi lapis 3 lewat masuk_ke tidak diisi langsung (diperiksa di bawah).
Kanal (c) paket ini adalah kode tagih hari rig: tarif operasi, tarif siaga, tarif pindah dan mobilisasi.
Pakai: python3 -I tulis_masukan.py
"""
import csv, os
from fractions import Fraction as F

B = '/home/claude/backtest'
SUMBER = B + '/OPS-40/masukan'
OUT = B + '/OPS-58'
MAS = OUT + '/masukan'
os.makedirs(MAS, exist_ok=True)
T = ['2027-01', '2027-02', '2027-03']
K3, E = 'L3.OPS58.', 'L2.E5.'

RD, RL = 'rig darat', 'rig lepas pantai'
TP = [RD, RL]
OP, SG, PD = 'tarif operasi', 'tarif siaga', 'tarif pindah dan mobilisasi'
C = [OP, SG, PD]
KT, SK, MB = 'layanan tambahan crew dan katering', 'sub-kontrak dan sewa alat diteruskan', 'mobilisasi diamortisasi'
Q = [KT, SK, MB]
BBM, LUM, BOR, SC, JS = 'BBM', 'lumpur dan bahan kimia pengeboran', 'mata bor', 'suku cadang dan bahan perawatan', 'jasa sub-kontrak dan sewa alat'
M = [BBM, LUM, BOR, SC, JS]
J = ['listrik jaringan']
SEWA = 'kamp lapangan sewa'
GANTI = {'forklift sewa': SEWA}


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

# ---------------------------------------------------------------- register aset tetap (dipakai anggota dan isian)
ASET = {  # tujuan, umur (bulan), nilai sisa, tgl perolehan, harga awal, akum awal
    'rig darat dan peralatan': ('PABRIK', 240, 24000000000, '2019-01', 240000000000, 86400000000),
    'rig lepas pantai dan peralatan': ('PABRIK', 300, 42000000000, '2021-01', 420000000000, 90720000000),
    'perawatan besar rig darat': ('PABRIK', 48, None, None, None, None),
    'kendaraan operasional': ('JUAL', 96, 60000000, '2023-01', 480000000, 180000000),
    'peralatan kantor': ('UMUM', 36, None, '2025-07', 120000000, 60000000)}

# ---------------------------------------------------------------- periode, anggota
W(MAS + '/periode.csv', ['periode', 'hari_kalender', 'status'], [[t, d, 'BP'] for t, d in zip(T, (31, 28, 31))])
ang = [['t', 'E5', t, f'{K3}BASIS_UPAH_CREW=BULANAN'] for t in TP] + [['c', 'E5', c, ''] for c in C] + [['q', 'E5', q, ''] for q in Q]
ang += [['m', 'E5', m, ''] for m in M] + [['j', 'E5', j, ''] for j in J]
for a in ang40:                                    # pool dan dimensi lapis umum dari OPS-40, kecuali aset (ditulis ulang)
    if a['dimensi'] in 'tcqmj' and a['lingkup'] == 'E5': continue
    if a['dimensi'] == 'a': continue
    ang.append([a['dimensi'], a['lingkup'], GANTI.get(a['anggota'], a['anggota']), a['atribut']])
ang += [['a', 'L1', a, f'L1.11.TUJUAN={v[0]}'] for a, v in ASET.items()]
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
               'L1.13.PORSI_KENA_PPN', 'L1.13.PPH25', 'L1.13.DIVIDEN', 'L1.13.BAYAR_PPH29', 'L1.13.KOREKSI', 'L1.9.HC_DASAR', 'L1.9.GAJI_POKOK',
               'L1.9.TUNJANGAN', 'L1.9.TARIF_JAM_HARIAN', 'L1.10.', 'L1.18.BIAYA_BERSAMA', 'L1.12.PROVISI_BEBAN', 'L1.12.PROVISI_PAKAI', 'L1.15.LAIN_LAIN',
               'L1.12.BAYAR_SEWA', 'L1.15.PDPT_BUNGA', 'L1.13.PAJAK_TANGGUHAN_SALDO')
for r in is40:
    if not r['id'].startswith('L1.') or r['id'].startswith(TULIS_ULANG): continue
    add(r['id'], ganti(r['indeks']), r['periode'], r['nilai'])
# kurs: harga mata bor impor dalam USD (lapis khusus HARGA_BAHAN_USD) dikali kurs bulan itu; porsi valas pinjaman, sewa, dan kas kosong
addb('L1.1.KURS', '', (16000, 16150, 16300))
# SDM: crew rig bergaji bulanan (LANGSUNG), roustabout harian, teknisi dan pengawas lapangan
SDM = {'LANGSUNG': (190, 9000000, 3000000), 'TIDAK_LANGSUNG': (40, 7000000, 1500000), 'STAF_PABRIK': (25, 16000000, 4000000), 'JUAL': (6, 15000000, 3000000),
       'UMUM': (22, 14000000, 3500000)}
for k, (hc, gp, tj) in SDM.items():
    add('L1.9.HC_DASAR', ix(k=k), '*', hc); add('L1.9.GAJI_POKOK', ix(k=k), '*', gp); add('L1.9.TUNJANGAN', ix(k=k), '*', tj)
add('L1.9.TARIF_JAM_HARIAN', '', '*', 30000)
D = 'd=keuangan dan umum'
for g, v in (('SEWA_KANTOR', 60000000), ('UTIL_KANTOR', 12000000), ('PROFESIONAL', 90000000), ('ATK', 8000000), ('TI', 35000000), ('KOMUNIKASI', 15000000),
             ('PERJALANAN', 40000000), ('IZIN', 25000000)):
    add(f'L1.10.{g}_DASAR', D, '*', v)
for t in T: add('L1.18.BIAYA_BERSAMA', '', t, 200000000)
add('L1.12.PROVISI_BEBAN', '', '2027-01', 120000000); add('L1.12.PROVISI_PAKAI', '', '2027-03', 50000000)   # provisi pemulihan lokasi
add('L1.15.LAIN_LAIN', '', '2027-02', 15000000)
for t in T[1:]: add('L1.12.BAYAR_SEWA', ix(l=SEWA), t, 90000000)
for t, v in zip(T, (25000000, 22000000, 18000000)): add('L1.15.PDPT_BUNGA', '', t, v)
for t, v in zip(T, (450000000, 470000000, 460000000)): add('L1.13.PAJAK_TANGGUHAN_SALDO', '', t, v)
# beban penjualan: biaya tender dan prakualifikasi, promosi; tanpa ongkos kirim dan komisi (kontrak langsung dengan operator)
add('L1.8.PROMOSI_DASAR', '', '*', 40000000)
add('L1.8.LISTING', ix(c=OP), '2027-02', 180000000)
for c, ck, dso in ((OP, 0.01, 60), (SG, 0.02, 75), (PD, 0.01, 45)):
    add('L1.14.CKPN_PCT', ix(c=c), '*', ck); add('L1.14.DSO', ix(c=c), '*', dso); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', 1)
add('L1.14.DPO_BAHAN', '', '*', 45); add('L1.14.DPO_LAIN', '', '*', 30)
for a, (tj, um, ns, tg, ha, ak) in ASET.items():
    add('L1.11.TUJUAN', ix(a=a), '*', tj); add('L1.11.UMUR', ix(a=a), '*', um)
    if ns: add('L1.11.NILAI_SISA', ix(a=a), '*', ns)
    if tg: add('L1.11.TGL', ix(a=a), '*', tg); add('L1.11.HARGA_AWAL', ix(a=a), '*', ha); add('L1.11.AKUM_AWAL', ix(a=a), '*', ak)
# sertifikasi ulang satu rig darat di Februari: dikapitalisasi lewat capex aset tetap (kebijakan registry PEML_RIG_RUTIN)
add('L1.11.CAPEX', ix(a='perawatan besar rig darat'), '2027-01', 3000000000); add('L1.11.CAPEX', ix(a='perawatan besar rig darat'), '2027-02', 5000000000)
add('L1.11.BULAN_SIAP', ix(a='perawatan besar rig darat'), '*', '2027-03')
add('L1.11.BULAN_LEPAS', ix(a='kendaraan operasional'), '*', '2027-03'); add('L1.11.HASIL_JUAL', ix(a='kendaraan operasional'), '2027-03', 320000000)
add('L1.12.PREPAID_BAYAR', '', '2027-01', 600000000)
for f, jn, bg in (('kredit investasi', 'BERJANGKA', 0.095), ('rekening koran', 'REVOLVER', 0.12)):
    add('L1.12.JENIS', ix(f=f), '*', jn); add('L1.12.BUNGA_PCT', ix(f=f), '*', bg)
for t in T: add('L1.12.ANGSURAN', ix(f='kredit investasi'), t, 2500000000)
add('L1.12.PLAFON', ix(f='rekening koran'), '*', 15000000000); add('L1.12.KAS_MIN', '', '*', 8000000000)
for t in T: add('L1.13.PPH25', '', t, 450000000); add('L1.13.KOREKSI', '', t, 40000000)
add('L1.13.BAYAR_PPH29', '', '2027-03', 900000000)
add('L1.13.DIVIDEN', '', '2027-03', 4000000000)

# ---- engine: hanya sel yang TIDAK diisi lapis khusus
# LUAS_UNIT tidak diisi (pengganjal dicabut Des 2026): pool berbasis LUAS (mobilisasi, kamp) tanpa driver -> kapasitas menganggur E5 (penjaga BP-SKEMA §13)
add(E + 'JAM_ORANG_HARI', '', '*', 8); add(E + 'HC_HARIAN', '', '*', 20)
addb(E + 'BEBAN_JUAL_LAIN', ix(c=OP), (60000000, 60000000, 75000000))     # biaya jaminan penawaran dan pelaksanaan kontrak
POOL = {'LISTRIK': 90000000, 'AIR': 40000000}                              # listrik kamp dan air bersih lokasi; pool lain diisi lapis khusus
for g, v in POOL.items(): add(E + f'POOL_{g}_DASAR', '', '*', v)
for g, v in {'LISTRIK': 30000, 'AIR': 400000, 'PEML_ALAT': 150000}.items(): add(E + f'POOL_{g}_TARIF', '', '*', v)   # listrik dan pemeliharaan per jam rig, air per hari rig
for g, v in {'SDM tidak langsung': 0.1, 'listrik fasilitas': 0.5, 'air dan utilitas': 0.6, 'pemeliharaan peralatan': 0.4}.items():
    add(E + 'POOL_VAR_PCT', ix(g=g), '*', v)

# ---- lapis khusus OPS-58
add(K3 + 'RIG_DIMILIKI', ix(t=RD), '*', 4); add(K3 + 'RIG_DIMILIKI', ix(t=RL), '*', 1)
addb(K3 + 'RIG_PERAWATAN_BESAR', ix(t=RD), (0, 1, 0))                     # sertifikasi ulang satu rig darat sebulan penuh
addb(K3 + 'HARI_HENTI_INSPEKSI', ix(t=RD), (2, 0, 0)); addb(K3 + 'HARI_HENTI_INSPEKSI', ix(t=RL), (0, 0, 3))
add(K3 + 'HARI_RIG_PER_HARI', ix(t=RD), '*', 1); add(K3 + 'HARI_RIG_PER_HARI', ix(t=RL), '*', 1)
DIMINTA = {(RD, OP): (88, 50, 105), (RD, SG): (12, 8, 14), (RD, PD): (8, 4, 10),
           (RL, OP): (26, 12, 24), (RL, SG): (3, 6, 2), (RL, PD): (2, 3, 1)}
for (t, c), vs in DIMINTA.items(): addb(K3 + 'HARI_RIG_DIMINTA', ix(t=t, c=c), vs)
addb(K3 + 'HARI_KONTRAK_SISA', ix(t=RD), (900, 792, 1100)); addb(K3 + 'HARI_KONTRAK_SISA', ix(t=RL), (400, 369, 348))   # kontrak baru rig darat di Maret
add(K3 + 'UTIL_NORMAL', '', '*', 0.85)
TARIF = {(RD, OP): 100000000, (RD, SG): 85000000, (RD, PD): 75000000, (RL, OP): 320000000, (RL, SG): 270000000, (RL, PD): 220000000}
for (t, c), v in TARIF.items(): add(K3 + 'TARIF_HARIAN', ix(t=t, c=c), '*', v)
addb(K3 + 'NPT_KONTRAKTOR', ix(t=RD), (0.03, 0.02, 0.04)); add(K3 + 'NPT_KONTRAKTOR', ix(t=RL), '*', 0.02)
add(K3 + 'SENGKETA_PCT', ix(t=RD, c=OP), '*', 0.01); add(K3 + 'SENGKETA_PCT', ix(t=RL, c=SG), '*', 0.05)
for (q, t), v in {(KT, RD): 1, (KT, RL): 1, (SK, RD): 0.3, (SK, RL): 0.5, (MB, RD): 1, (MB, RL): 1}.items():
    add(K3 + 'LAYANAN_PER_HARI_RIG', ix(q=q, t=t), '*', v)
for (q, c), v in {(KT, OP): 6000000, (KT, SG): 6000000, (KT, PD): 6000000, (SK, OP): 25000000, (MB, OP): 4000000, (MB, SG): 4000000}.items():
    add(K3 + 'TARIF_LAYANAN_KONTRAK', ix(q=q, c=c), '*', v)
add(K3 + 'LAYANAN_DITOLAK_PCT', ix(q=KT), '*', 0.01); add(K3 + 'LAYANAN_DITOLAK_PCT', ix(q=SK), '*', 0.04)
add(K3 + 'PORSI_MOBILISASI_MUKA', ix(c=PD), '*', 0.6); add(K3 + 'MASA_MOBILISASI', ix(c=PD), '*', 3)
add(K3 + 'HARI_BELUM_BERNOTA', ix(c=OP), '*', 12); add(K3 + 'HARI_BELUM_BERNOTA', ix(c=SG), '*', 12); add(K3 + 'HARI_BELUM_BERNOTA', ix(c=PD), '*', 8)
add(K3 + 'PORSI_BERSAMA_RIG', '', '*', 1)
add(K3 + 'JAM_ORANG_RIG', ix(t=RD), '*', 144); add(K3 + 'JAM_ORANG_RIG', ix(t=RL), '*', 400)
add(K3 + 'JAM_ALAT_RIG', ix(t=RD), '*', 20); add(K3 + 'JAM_ALAT_RIG', ix(t=RL), '*', 22)
RESEP = {(RD, BBM): 1000, (RL, BBM): 3000, (RD, LUM): 1, (RL, LUM): 2, (RD, BOR): 0.04, (RL, BOR): 0.06, (RD, SC): 0.5, (RL, SC): 1}
for (t, m), v in RESEP.items(): add(K3 + 'PAKAI_BAHAN_HARI_RIG', ix(t=t, m=m), '*', v)
addb(K3 + 'HARGA_BAHAN_RP', ix(m=BBM), (13500, 13800, 13800))
add(K3 + 'HARGA_BAHAN_RP', ix(m=LUM), '*', 2500000); add(K3 + 'HARGA_BAHAN_RP', ix(m=SC), '*', 4000000); add(K3 + 'HARGA_BAHAN_RP', ix(m=JS), '*', 20000000)
add(K3 + 'HARGA_BAHAN_USD', ix(m=BOR), '*', 10000)                       # mata bor impor; harga rupiah dikosongkan
for m, v in {BBM: 7, LUM: 20, BOR: 45, SC: 60}.items(): add(K3 + 'HARI_STOK_BAHAN', ix(m=m), '*', v)
add(K3 + 'PAKAI_BAHAN_LAYANAN', ix(q=SK, m=JS), '*', 1)
add(K3 + 'PEML_RIG_RUTIN', '', '*', 450000000)
addb(K3 + 'BIAYA_MOBILISASI', '', (350000000, 250000000, 400000000))
add(K3 + 'CAMP_KEAMANAN', '', '*', 380000000)
add(K3 + 'INSPEKSI_SERTIFIKASI', '', '*', 120000000)
add(K3 + 'ASURANSI_RIG', '', '*', 260000000)
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ---------------------------------------------------------------- saldo awal dan neraca saldo pembuka
SA = []
def sa(id_, idx, v): SA.append([id_, idx, num(v)])
sa('L1.15.KAS', '', 12000000000)
for c, p, ck in ((OP, 30000000000, 300000000), (SG, 4000000000, 80000000), (PD, 1500000000, 15000000)):
    sa('L1.14.PIUTANG', ix(c=c), p); sa('L1.14.CKPN_SALDO', ix(c=c), ck)
STOK = {BBM: (150000, 2025000000), LUM: (60, 150000000), BOR: (6, 950000000), SC: (90, 360000000), JS: (0, 0)}
for m, (u, n) in STOK.items(): sa(E + 'STOK_UNIT', ix(m=m), u); sa(E + 'SALDO_BAHAN', ix(m=m), n)
for c, ak, mk in ((OP, 4500000000, 0), (SG, 450000000, 0), (PD, 150000000, 400000000)):
    sa(E + 'ASET_KONTRAK', ix(c=c), ak); sa(E + 'SALDO_MUKA', ix(c=c), mk); sa(E + 'SALDO_DEPOSIT', ix(c=c), 0)
for a, (tj, um, ns, tg, ha, akm) in ASET.items():
    sa('L1.11.HARGA', ix(a=a), ha or 0); sa('L1.11.AKUM', ix(a=a), akm or 0); sa('L1.11.ADP', ix(a=a), 0)
sa('L1.12.PINJAMAN', ix(f='kredit investasi'), 100000000000); sa('L1.12.PINJAMAN', ix(f='rekening koran'), 2000000000)
sa('L1.12.ROU', ix(l=SEWA), 0); sa('L1.12.LIAB_SEWA', ix(l=SEWA), 0)
sa('L1.12.PREPAID_SALDO', '', 300000000); sa('L1.12.AKRUAL', '', 900000000); sa('L1.12.PROVISI', '', 400000000)
sa('L1.14.UTANG_BAHAN', '', 2200000000); sa('L1.14.UTANG_LAIN', '', 2500000000)
for k, (hc, gp, tj) in SDM.items():
    du = gp + tj
    sa('L1.9.UTANG_GAJI', ix(k=k), round(hc * du * F(4, 31))); sa('L1.9.UTANG_BPJS', ix(k=k), round(hc * du * F(11, 100) * F(12, 31)))
    sa('L1.9.UTANG_THR', ix(k=k), round(hc * du * F(9, 12))); sa('L1.9.UTANG_BONUS', ix(k=k), 0)
sa('L1.9.LIAB_IMBALAN', '', 2500000000)
sa('L1.13.SALDO_PPN', '', 1800000000); sa('L1.13.UTANG_PPH', '', 900000000); sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', 450000000)
sa('L1.13.MODAL', '', 250000000000); sa('L1.13.AKUM_OCI', '', 0)
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', E + 'SALDO_BAHAN': 'PERS_BAHAN', E + 'ASET_KONTRAK': 'K5_ASET_KONTRAK',
         E + 'SALDO_MUKA': 'UM_JUAL', E + 'SALDO_DEPOSIT': 'K5_JAMINAN', 'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L1.11.ADP': 'ADP',
         'L1.12.PINJAMAN': 'UTANG_BANK', 'L1.12.PREPAID_SALDO': 'PREPAID', 'L1.12.AKRUAL': 'AKRUAL', 'L1.12.PROVISI': 'PROVISI', 'L1.12.ROU': 'ROU',
         'L1.12.LIAB_SEWA': 'LIAB_SEWA', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA', 'L1.14.UTANG_LAIN': 'UTANG_LAIN', 'L1.9.UTANG_GAJI': 'UTANG_GAJI',
         'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR', 'L1.9.UTANG_BONUS': 'UTANG_BONUS', 'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN',
         'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.UTANG_PPH': 'UTANG_PPH', 'L1.13.PAJAK_TANGGUHAN_SALDO': 'ASET_PAJAK_TANGGUHAN', 'L1.13.MODAL': 'MODAL',
         'L1.13.AKUM_OCI': 'AKUM_OCI', 'L1.13.SALDO_LABA': 'SALDO_LABA'}
KREDIT = {'CKPN', 'AKUM', 'UTANG_BANK', 'AKRUAL', 'PROVISI', 'LIAB_SEWA', 'UTANG_USAHA', 'UTANG_LAIN', 'UM_JUAL', 'K5_JAMINAN', 'UTANG_GAJI', 'UTANG_BPJS',
          'UTANG_THR', 'UTANG_BONUS', 'LIAB_IMBALAN', 'UTANG_PPN', 'UTANG_PPH', 'MODAL', 'AKUM_OCI', 'SALDO_LABA'}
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
for m in M: assert not ((K3 + 'HARGA_BAHAN_RP', ix(m=m)) in {(r[0], r[1]) for r in IS} and (K3 + 'HARGA_BAHAN_USD', ix(m=m)) in {(r[0], r[1]) for r in IS}), m
akun_ok = {r['kunci'] for r in rd(OUT + '/AKUN-TB.csv')}
for a, _ in TB0: assert a in akun_ok, a
ps = {r['id'] for r in rd(OUT + '/POS-SALDO.csv')}
for id_, idx, _ in SA: assert id_ in ps, id_
l3_asumsi = [i for i, r in reg.items() if r['lapis'] == '3' and r['tipe'] == 'ASUMSI']
terisi = {r[0] for r in IS} | {kv.split('=')[0] for a in ang for kv in a[3].split(';') if kv}
print('isian', len(IS), '| saldo_awal', len(SA), '| tb_awal', len(TB0), 'jumlah', sum(v for _, v in TB0), '| saldo laba pembuka', num(laba))
print('ASUMSI lapis khusus diisi', len([i for i in l3_asumsi if i in terisi]), 'dari', len(l3_asumsi), '| tidak diisi:', [i for i in l3_asumsi if i not in terisi])
