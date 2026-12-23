"""Menulis masukan REKAAN OPS-43 (terminal bongkar muat curah dan umum: dermaga, alat bongkar muat, lapangan penumpukan), tiga bulan BP Jan-Mar 2027.

Lapis umum berangkat dari masukan OPS-40 (engine sama, E5): baris tanpa kanal disalin, nama aset dan sewa disesuaikan, besaran
SDM, aset, pinjaman, pajak, dan dividen ditulis ulang sesuai skala terminal. Isian engine dan lapis khusus ditulis baru.
Isian ditulis pada lapis paling khusus: sel engine yang diisi lapis 3 lewat masuk_ke tidak diisi langsung (diperiksa di bawah).
Pakai: python3 -I tulis_masukan.py
"""
import csv, os
from fractions import Fraction as F

B = '/home/claude/backtest'
SUMBER = B + '/OPS-40/masukan'
OUT = B + '/OPS-43'
MAS = OUT + '/masukan'
os.makedirs(MAS, exist_ok=True)
T = ['2027-01', '2027-02', '2027-03']
K3, E = 'L3.OPS43.', 'L2.E5.'

DM, AL, LP = 'dermaga tambat', 'alat bongkar muat', 'lapangan penumpukan'
TP = [DM, AL, LP]
KT, SP = 'pemilik barang kontrak', 'pemilik barang spot'
C = [KT, SP]
JK, BM, TG = 'jasa kapal', 'bongkar muat', 'timbang dan gerbang'
Q = [JK, BM, TG]
M = ['air bersih', 'suku cadang alat']
J = ['solar']
BASIS = {DM: 'BULANAN', AL: 'JAM', LP: 'BULANAN'}
GANTI = {'bangunan gudang berpendingin': 'dermaga dan lapangan', 'mesin pendingin': 'alat bongkar muat utama', 'rak dan pendingin baru': 'perlengkapan lapangan baru',
         'forklift sewa': 'alat angkat sewa'}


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
ang40 = rd(SUMBER + '/anggota.csv'); is40 = rd(SUMBER + '/isian.csv'); sa40 = rd(SUMBER + '/saldo_awal.csv')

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
               'L1.13.PORSI_KENA_PPN', 'L1.13.PPH25', 'L1.13.DIVIDEN', 'L1.13.BAYAR_PPH29', 'L1.13.KOREKSI', 'L1.9.HC_DASAR', 'L1.9.GAJI_POKOK',
               'L1.9.TUNJANGAN', 'L1.9.TARIF_JAM_HARIAN', 'L1.10.', 'L1.18.BIAYA_BERSAMA', 'L1.12.PROVISI_BEBAN', 'L1.12.PROVISI_PAKAI', 'L1.15.LAIN_LAIN')
for r in is40:
    if not r['id'].startswith('L1.') or r['id'].startswith(TULIS_ULANG): continue
    add(r['id'], ganti(r['indeks']), r['periode'], r['nilai'])
SDM = {'LANGSUNG': (14, 5000000, 600000), 'TIDAK_LANGSUNG': (8, 4500000, 400000), 'STAF_PABRIK': (6, 9000000, 1500000), 'JUAL': (4, 7000000, 1500000),
       'UMUM': (8, 10000000, 2500000)}
for k, (hc, gp, tj) in SDM.items():
    add('L1.9.HC_DASAR', ix(k=k), '*', hc); add('L1.9.GAJI_POKOK', ix(k=k), '*', gp); add('L1.9.TUNJANGAN', ix(k=k), '*', tj)
add('L1.9.TARIF_JAM_HARIAN', '', '*', 25000)
D = 'd=keuangan dan umum'
for g, v in (('SEWA_KANTOR', 15000000), ('UTIL_KANTOR', 4000000), ('PROFESIONAL', 25000000), ('ATK', 2500000), ('TI', 8000000), ('KOMUNIKASI', 3000000),
             ('PERJALANAN', 6000000), ('IZIN', 5000000)):
    add(f'L1.10.{g}_DASAR', D, '*', v)
for t in T: add('L1.18.BIAYA_BERSAMA', '', t, 40000000)
add('L1.12.PROVISI_BEBAN', '', '2027-01', 15000000); add('L1.12.PROVISI_PAKAI', '', '2027-03', 6000000)
add('L1.15.LAIN_LAIN', '', '2027-02', 2500000)
# beban penjualan: komisi agen untuk pemilik barang spot, promosi; tanpa ongkos kirim (jasa diserahkan di terminal)
add('L1.8.KOMISI_PCT', ix(c=SP), '*', 0.015)
add('L1.8.PROMOSI_DASAR', '', '*', 12000000)
add('L1.8.LISTING', ix(c=KT), '2027-02', 8000000)
for c, ck, dso in ((KT, 0.01, 30), (SP, 0.025, 14)):
    add('L1.14.CKPN_PCT', ix(c=c), '*', ck); add('L1.14.DSO', ix(c=c), '*', dso); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', 1)
add('L1.14.DPO_BAHAN', '', '*', 30); add('L1.14.DPO_LAIN', '', '*', 25)
# register aset tetap
ASET = {  # tujuan, umur, nilai sisa, tgl, harga awal, akum awal
    'dermaga dan lapangan': ('PABRIK', 300, None, '2020-01', 18000000000, 5040000000),
    'alat bongkar muat utama': ('PABRIK', 120, 1200000000, '2022-01', 12000000000, 5400000000),
    'perlengkapan lapangan baru': ('PABRIK', 60, 30000000, None, None, None),
    'kendaraan operasional': ('JUAL', 96, 48000000, '2023-01', 240000000, 96000000),
    'peralatan kantor': ('UMUM', 36, None, '2025-07', 60000000, 30000000)}
for a, (tj, um, ns, tg, ha, ak) in ASET.items():
    add('L1.11.TUJUAN', ix(a=a), '*', tj); add('L1.11.UMUR', ix(a=a), '*', um)
    if ns: add('L1.11.NILAI_SISA', ix(a=a), '*', ns)
    if tg: add('L1.11.TGL', ix(a=a), '*', tg); add('L1.11.HARGA_AWAL', ix(a=a), '*', ha); add('L1.11.AKUM_AWAL', ix(a=a), '*', ak)
add('L1.11.CAPEX', ix(a='perlengkapan lapangan baru'), '2027-01', 400000000); add('L1.11.CAPEX', ix(a='perlengkapan lapangan baru'), '2027-02', 200000000)
add('L1.11.BULAN_SIAP', ix(a='perlengkapan lapangan baru'), '*', '2027-02')
add('L1.11.BULAN_LEPAS', ix(a='kendaraan operasional'), '*', '2027-03'); add('L1.11.HASIL_JUAL', ix(a='kendaraan operasional'), '2027-03', 150000000)
add('L1.12.PREPAID_BAYAR', '', '2027-01', 60000000)
for f, jn, bg in (('kredit investasi', 'BERJANGKA', 0.105), ('rekening koran', 'REVOLVER', 0.13)):
    add('L1.12.JENIS', ix(f=f), '*', jn); add('L1.12.BUNGA_PCT', ix(f=f), '*', bg)
for t in T: add('L1.12.ANGSURAN', ix(f='kredit investasi'), t, 150000000)
add('L1.12.PLAFON', ix(f='rekening koran'), '*', 2000000000); add('L1.12.KAS_MIN', '', '*', 1000000000)
for t, v in zip(T, (150000000, 150000000, 150000000)): add('L1.13.PPH25', '', t, v); add('L1.13.KOREKSI', '', t, 5000000)
add('L1.13.BAYAR_PPH29', '', '2027-03', 100000000)
add('L1.13.DIVIDEN', '', '2027-03', 2500000000)

# ---- engine: hanya sel yang TIDAK diisi lapis khusus
add(E + 'HARI_TUTUP', ix(t=LP), '2027-03', 2)                   # perbaikan perkerasan lapangan
for t in TP: add(E + 'BASIS_UPAH', ix(t=t), '*', BASIS[t])
add(E + 'JAM_ORANG_UNIT', ix(t=DM), '*', 0.002); add(E + 'JAM_ORANG_UNIT', ix(t=LP), '*', 0.0005)   # jam orang alat diisi lapis khusus
add(E + 'JAM_ALAT_UNIT', ix(t=AL), '*', 1)
add(E + 'JAM_ORANG_HARI', '', '*', 8); add(E + 'HC_HARIAN', '', '*', 25)
addb(E + 'HARGA_LOKAL', ix(m='air bersih'), (30000, 30000, 32000))
add(E + 'DIO_BAHAN', ix(m='air bersih'), '*', 5); add(E + 'DIO_BAHAN', ix(m='suku cadang alat'), '*', 45)
add(E + 'TERIMA_MUKA', ix(c=KT), '2027-01', 300000000); add(E + 'MASA_MUKA', ix(c=KT), '*', 3)
add(E + 'DEPOSIT_TERIMA', ix(c=SP), '2027-01', 100000000); add(E + 'DEPOSIT_KEMBALI', ix(c=SP), '2027-02', 40000000)
add(E + 'DEPOSIT_POTONG', ix(c=SP), '2027-03', 10000000)
addb(E + 'BEBAN_JUAL_LAIN', ix(c=KT), (5000000, 5000000, 6000000))
add(E + 'PORSI_BERSAMA', '', '*', 1)
POOL = {'LISTRIK': 80000000, 'AIR': 15000000, 'PEML_ALAT': 60000000, 'PEML_BANG': 40000000, 'KEBERSIHAN': 50000000, 'MUTU': 15000000, 'ASURANSI': 40000000}
for g, v in POOL.items(): add(E + f'POOL_{g}_DASAR', '', '*', v)
for g, v in {'LISTRIK': 15000, 'AIR': 2, 'PEML_ALAT': 40000}.items(): add(E + f'POOL_{g}_TARIF', '', '*', v)   # listrik dan pemeliharaan per jam alat, air per unit-waktu
for g, v in {'SDM tidak langsung': 0.2, 'listrik fasilitas': 0.5, 'air dan utilitas': 0.4, 'pemeliharaan peralatan': 0.3}.items():
    add(E + 'POOL_VAR_PCT', ix(g=g), '*', v)
add(E + 'OKUPANSI_NORMAL', '', '*', 0.75)

# ---- lapis khusus OPS-43
for t, kf, jo, lu in ((DM, 250, 24, 20), (AL, 3, 20, 200), (LP, 12000, 1, 1)):
    add(K3 + 'KAPASITAS_FISIK', ix(t=t), '*', kf); add(K3 + 'JAM_OPERASI_HARI', ix(t=t), '*', jo); add(K3 + 'LUAS_PER_UNIT', ix(t=t), '*', lu)
addb(K3 + 'JAM_TURUN_ALAT', ix(t=AL), (40, 25, 60))          # jam turun rata-rata per unit alat
addb(K3 + 'JAM_TURUN_ALAT', ix(t=DM), (None, 24, None))      # perbaikan fender Februari
addb(K3 + 'JAM_HENTI_ALAT', ix(t=AL), (30, 20, 35))
add(K3 + 'PORSI_HENTI_PELANGGAN', ix(t=AL), '*', 0.4)
DIMINTA = {(DM, KT): (95000, 100000, 80000), (DM, SP): (50000, 60000, 35000),
           (AL, KT): (850, 900, 700), (AL, SP): (450, 500, 300),
           (LP, KT): (200000, 210000, 160000), (LP, SP): (130000, 150000, 90000)}
for (t, c), vs in DIMINTA.items(): addb(K3 + 'JAM_DIMINTA', ix(t=t, c=c), vs)
add(K3 + 'PRODUKTIVITAS_ALAT', '', '*', 120)
add(K3 + 'METER_PER_KAPAL', '', '*', 120); add(K3 + 'GT_PER_METER', ix(t=DM), '*', 65)
add(K3 + 'JAM_TAMBAT_KUNJUNGAN', '', '*', 30); add(K3 + 'JAM_ETMAL', '', '*', 24)
for c, jk, tb, bm, gb in ((KT, 3000000, 110, 15000, 50000), (SP, 3500000, 130, 18000, 60000)):
    add(K3 + 'TARIF_JASA_KAPAL', ix(c=c), '*', jk); add(K3 + 'TARIF_TAMBAT', ix(c=c), '*', tb)
    add(K3 + 'TARIF_BONGKAR_MUAT', ix(c=c), '*', bm); add(K3 + 'TARIF_GERBANG', ix(c=c), '*', gb)
add(K3 + 'AIR_PER_KUNJUNGAN', '', '*', 20)
add(K3 + 'ORANG_PER_REGU', '', '*', 4); add(K3 + 'JAM_MEKANIK_PER_JAM', '', '*', 0.3)
add(K3 + 'TARIF_TKBM', '', '*', 6000)
add(K3 + 'SOLAR_PER_JAM', '', '*', 20); add(K3 + 'HARGA_SOLAR', '', '*', 13000)
add(K3 + 'SUKU_CADANG_PER_JAM', '', '*', 0.5); add(K3 + 'HARGA_SUKU_CADANG', '', '*', 250000)
add(K3 + 'TON_PER_TRUK', '', '*', 30)
add(K3 + 'KEPADATAN_TUMPUK', '', '*', 2); add(K3 + 'DWELL_RATA', '', '*', 7)
for c, hb, pl, td, tl in ((KT, 3, 0.3, 1500, 3000), (SP, 2, 0.4, 1800, 3600)):
    add(K3 + 'HARI_BEBAS', ix(c=c), '*', hb); add(K3 + 'PORSI_HARI_LANJUT', ix(c=c), '*', pl)
    add(K3 + 'TARIF_TUMPUK_DASAR', ix(t=LP, c=c), '*', td); add(K3 + 'TARIF_TUMPUK_LANJUT', ix(t=LP, c=c), '*', tl)
add(K3 + 'DISKON_NOTA', ix(t=DM, c=KT), '*', 0.05); add(K3 + 'DISKON_NOTA', ix(t=LP, c=KT), '*', 0.05)
add(K3 + 'HARI_BELUM_NOTA', ix(c=KT), '*', 4); add(K3 + 'HARI_BELUM_NOTA', ix(c=SP), '*', 2)
add(K3 + 'KLAIM_SUSUT_PCT', ix(t=LP, c=KT), '*', 0.003); add(K3 + 'KLAIM_SUSUT_PCT', ix(t=LP, c=SP), '*', 0.005)
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ---------------------------------------------------------------- saldo awal dan neraca saldo pembuka
SA = []
def sa(id_, idx, v): SA.append([id_, idx, num(v)])
sa('L1.15.KAS', '', 1500000000)
for c, p, ck in ((KT, 2800000000, 28000000), (SP, 700000000, 17500000)): sa('L1.14.PIUTANG', ix(c=c), p); sa('L1.14.CKPN_SALDO', ix(c=c), ck)
for m, u, n in (('air bersih', 120, 3600000), ('suku cadang alat', 900, 225000000)): sa(E + 'STOK_UNIT', ix(m=m), u); sa(E + 'SALDO_BAHAN', ix(m=m), n)
for c, ak, mk, dp in ((KT, 40000000, 0, 150000000), (SP, 10000000, 0, 60000000)):
    sa(E + 'ASET_KONTRAK', ix(c=c), ak); sa(E + 'SALDO_MUKA', ix(c=c), mk); sa(E + 'SALDO_DEPOSIT', ix(c=c), dp)
for a, (tj, um, ns, tg, ha, akm) in ASET.items():
    sa('L1.11.HARGA', ix(a=a), ha or 0); sa('L1.11.AKUM', ix(a=a), akm or 0); sa('L1.11.ADP', ix(a=a), 0)
sa('L1.12.PINJAMAN', ix(f='kredit investasi'), 8000000000); sa('L1.12.PINJAMAN', ix(f='rekening koran'), 300000000)
sa('L1.12.ROU', ix(l='alat angkat sewa'), 0); sa('L1.12.LIAB_SEWA', ix(l='alat angkat sewa'), 0)
sa('L1.12.PREPAID_SALDO', '', 20000000); sa('L1.12.AKRUAL', '', 120000000); sa('L1.12.PROVISI', '', 25000000)
sa('L1.14.UTANG_BAHAN', '', 180000000); sa('L1.14.UTANG_LAIN', '', 600000000)
for k, (hc, gp, tj) in SDM.items():
    du = gp + tj
    sa('L1.9.UTANG_GAJI', ix(k=k), round(hc * du * F(4, 31))); sa('L1.9.UTANG_BPJS', ix(k=k), round(hc * du * F(11, 100) * F(12, 31)))
    sa('L1.9.UTANG_THR', ix(k=k), round(hc * du * F(9, 12))); sa('L1.9.UTANG_BONUS', ix(k=k), 0)
sa('L1.9.LIAB_IMBALAN', '', 300000000)
sa('L1.13.SALDO_PPN', '', 90000000); sa('L1.13.UTANG_PPH', '', 120000000); sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', 8000000)
sa('L1.13.MODAL', '', 10000000000); sa('L1.13.AKUM_OCI', '', 0)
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
akun_ok = {r['kunci'] for r in rd(OUT + '/AKUN-TB.csv')}
for a, _ in TB0: assert a in akun_ok, a
ps = {r['id'] for r in rd(OUT + '/POS-SALDO.csv')}
for id_, idx, _ in SA: assert id_ in ps, id_
l3_asumsi = [i for i, r in reg.items() if r['lapis'] == '3' and r['tipe'] == 'ASUMSI']
terisi = {r[0] for r in IS}
print('isian', len(IS), '| saldo_awal', len(SA), '| tb_awal', len(TB0), 'jumlah', sum(v for _, v in TB0), '| saldo laba pembuka', num(laba))
print('ASUMSI lapis khusus diisi', len([i for i in l3_asumsi if i in terisi]), 'dari', len(l3_asumsi), '| tidak diisi:', [i for i in l3_asumsi if i not in terisi])
