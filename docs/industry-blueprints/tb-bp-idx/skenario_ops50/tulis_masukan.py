"""Menulis masukan REKAAN OPS-50 (laboratorium pengujian dan kalibrasi: uji air dan lingkungan, pangan dan pakan, mikrobiologi,
kalibrasi alat, pemeriksaan klinik rujukan), tiga bulan BP Jan-Mar 2027.

Lapis umum berangkat dari masukan OPS-54 (engine sama, E8): baris L1 tanpa kanal disalin, besaran SDM langsung dan tarif harian
ditulis ulang, baris berkanal (beban jual, piutang, PPN) ditulis baru untuk empat kelompok pelanggan. Nama aset dan sewa OPS-54
sudah generik untuk laboratorium dan dipakai apa adanya. Isian engine dan lapis khusus ditulis baru.
Isian ditulis pada lapis paling khusus: sel engine yang diisi lapis 3 lewat masuk_ke tidak diisi langsung (diperiksa di bawah).
Pemeriksaan klinik bukan objek PPN: porsi kena PPN klinik mitra kecil (hanya uji mikrobiologi lingkungan klinik).
Pakai: python3 -I tulis_masukan.py
"""
import csv, os
from fractions import Fraction as F

B = '/home/claude/backtest'
SUMBER = B + '/OPS-54/masukan'
OUT = B + '/OPS-50'
MAS = OUT + '/masukan'
os.makedirs(MAS, exist_ok=True)
T = ['2027-01', '2027-02', '2027-03']
K3, E = 'L3.OPS50.', 'L2.E8.'

AIR, PGN, MKR, KAL, KLN = 'uji air dan lingkungan', 'uji pangan dan pakan', 'uji mikrobiologi', 'kalibrasi alat', 'pemeriksaan klinik rujukan'
P = [AIR, PGN, MKR, KAL, KLN]
KORP, ORD, INS, KMT = 'kontrak korporasi', 'pelanggan per order', 'instansi pemerintah', 'klinik mitra'
C = [KORP, ORD, INS, KMT]
AN, SP, PM = 'analis laboratorium', 'petugas sampling', 'penyelia mutu'
R = [AN, SP, PM]
GC, LC, AAS, ICP, INK = 'kromatograf gas', 'kromatograf cair', 'spektrometer serapan atom', 'spektrometer plasma', 'inkubator mikrobiologi'
S = [GC, LC, AAS, ICP, INK]
RG, ST, GS, KF = 'reagen kimia', 'standar acuan', 'gas instrumen', 'kolom dan filter'
M = [RG, ST, GS, KF]


def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)


def num(v):
    v = F(v)
    if v.denominator == 1: return str(v.numerator)
    return f"{float(v):.12f}".rstrip('0').rstrip('.')


def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())


rd = lambda f: list(csv.DictReader(open(f, encoding='utf-8')))
ang54 = rd(SUMBER + '/anggota.csv'); is54 = rd(SUMBER + '/isian.csv')

# ---------------------------------------------------------------- periode, anggota
W(MAS + '/periode.csv', ['periode', 'hari_kalender', 'status'], [[t, d, 'BP'] for t, d in zip(T, (31, 28, 31))])
ang = [['p', 'E8', x, ''] for x in P] + [['c', 'E8', x, ''] for x in C] + [['r', 'E8', x, ''] for x in R]
ang += [['s', 'E8', x, ''] for x in S] + [['m', 'E8', x, ''] for x in M]
for a in ang54:                                    # pool dan seluruh dimensi lapis umum dari OPS-54
    if a['dimensi'] in 'pcrsm' and a['lingkup'] == 'E8': continue
    ang.append([a['dimensi'], a['lingkup'], a['anggota'], a['atribut']])
W(MAS + '/anggota.csv', ['dimensi', 'lingkup', 'anggota', 'atribut'], ang)

# ---------------------------------------------------------------- isian
IS = []
def add(id_, idx, per, v): IS.append([id_, idx, per, v if isinstance(v, str) else num(v)])
def addb(id_, idx, vs):                         # isian per bulan; sama semua bulan -> '*'
    if len(set(vs)) == 1: add(id_, idx, '*', vs[0])
    else:
        for t, v in zip(T, vs):
            if v is not None: add(id_, idx, t, v)

# lapis umum: salin OPS-54 kecuali baris berkanal dan baris yang ditulis ulang di bawah
TULIS_ULANG = ('L1.8.LISTING', 'L1.8.KIRIM_UNIT', 'L1.8.KOMISI_PCT', 'L1.14.CKPN_PCT', 'L1.14.DSO', 'L1.13.PORSI_KENA_PPN', 'L1.9.TARIF_JAM_HARIAN')
LANGSUNG = (47, 6500000, 800000)
for r in is54:
    if not r['id'].startswith('L1.') or r['id'].startswith(TULIS_ULANG): continue
    if r['indeks'] == 'k=LANGSUNG' and r['id'] in ('L1.9.HC_DASAR', 'L1.9.GAJI_POKOK', 'L1.9.TUNJANGAN'):
        r['nilai'] = num(LANGSUNG[('L1.9.HC_DASAR', 'L1.9.GAJI_POKOK', 'L1.9.TUNJANGAN').index(r['id'])])
    add(r['id'], r['indeks'], r['periode'], r['nilai'])
add('L1.9.TARIF_JAM_HARIAN', '', '*', 35000)
add('L1.8.KOMISI_PCT', ix(c=ORD), '*', 0.02)                       # komisi agen pemasaran order lepas
for t in T: add('L1.8.LISTING', ix(c=ORD), t, 2500000)             # biaya pajang di direktori laboratorium
for c, ck, dso, ppn in ((KORP, 0.01, 45, 1), (ORD, 0.02, 14, 1), (INS, 0.015, 60, 1), (KMT, 0.01, 30, 0.2)):
    add('L1.14.CKPN_PCT', ix(c=c), '*', ck); add('L1.14.DSO', ix(c=c), '*', dso); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', ppn)

# ---- engine: hanya sel yang TIDAK diisi lapis khusus
for r_, po, hh, ab, lb in ((AN, 0.7, 2, 1.5, 300), (SP, 0.18, 2, 1, 40), (PM, 0.12, 0, 1, 20)):
    add(E + 'PORSI_PERAN', ix(r=r_), '*', po); add(E + 'JAM_SHIFT', ix(r=r_), '*', 8); add(E + 'HARI_ABSEN', ix(r=r_), '*', ab); add(E + 'JAM_LEMBUR', ix(r=r_), '*', lb)
    if hh: add(E + 'HC_HARIAN_R', ix(r=r_), '*', hh)
for s, u, j in ((GC, 3, 12), (LC, 3, 12), (AAS, 2, 16), (ICP, 1, 16), (INK, 4, 24)):
    add(E + 'UNIT_ALAT', ix(s=s), '*', u); add(E + 'JAM_OPERASI_ALAT', ix(s=s), '*', j)
addb(E + 'VOL_TAK_TAGIH', ix(p=AIR, c=KORP), (40, 30, 40))         # uji ulang atas keberatan pelanggan kontrak, tanpa tagihan
add(E + 'POTONGAN_SLA_PCT', ix(p=AIR, c=INS), '*', 0.02)            # denda keterlambatan laporan
add(E + 'POTONGAN_SLA_PCT', ix(p=KLN, c=KMT), '*', 0.01)
add(E + 'TUNGGU_PCT', ix(p=KAL), '*', 0.05)                         # menunggu alat pelanggan siap dikalibrasi di lokasi
add(E + 'TAGIH_DINAS_PCT', ix(p=AIR), '*', 0.5); add(E + 'TAGIH_DINAS_PCT', ix(p=KAL), '*', 0.3)
for c, h in ((KORP, 8), (ORD, 3), (INS, 12), (KMT, 5)): add(E + 'HARI_BELUM_TAGIH', ix(c=c), '*', h)
add(E + 'UM_KONTRAK_TERIMA', ix(c=INS), '2027-01', 250000000); add(E + 'UM_KONTRAK_TERIMA', ix(c=KORP), '2027-02', 150000000)
add(E + 'BEBAN_JUAL_LAIN', ix(c=INS), '2027-01', 5000000); add(E + 'BEBAN_JUAL_LAIN', ix(c=INS), '2027-03', 7000000)   # biaya dokumen tender
add(E + 'SUBKON_UNIT', ix(p=KLN), '*', 4000); add(E + 'SUBKON_UNIT', ix(p=PGN), '*', 6000)   # parameter dirujuk ke laboratorium lain
add(E + 'BIAYA_LAIN', ix(p=KAL), '2027-02', 12000000); add(E + 'BIAYA_LAIN', ix(p=AIR), '2027-03', 15000000)   # uji profisiensi
for m, h in ((RG, (45000, 45000, 47000)), (ST, (80000,) * 3), (GS, (120000,) * 3), (KF, (3500000,) * 3)): addb(E + 'HARGA_LOKAL', ix(m=m), h)
for m, d in ((RG, 30), (ST, 45), (GS, 20), (KF, 60)): add(E + 'DIO_BAHAN', ix(m=m), '*', d)
add(E + 'HARI_UM_DINAS', '', '*', 5)
addb(E + 'PORSI_KAPITAL', '', (0.15, 0.2, 0.1))                    # pengembangan dan validasi metode uji baru
add(E + 'MASA_AMORT_PENGEMBANGAN', '', '*', 36)
add(E + 'PORSI_BERSAMA', '', '*', 1)
POOL = {'PEML_ALAT': 40000000, 'KENDARAAN': 25000000, 'LISENSI': 20000000, 'UTIL_OPS': 35000000, 'ASURANSI_OPS': 12000000, 'PELATIHAN': 10000000,
        'PEML_FASILITAS': 15000000}
for g, v in POOL.items(): add(E + f'POOL_{g}_DASAR', '', '*', v)
add(E + 'POOL_PEML_ALAT_TARIF', '', '*', 6000); add(E + 'POOL_KENDARAAN_TARIF', '', '*', 3000)
addb(E + 'POOL_UTIL_OPS_TARIF', '', (4000, 4000, 4200))
for g, v in {'upah tidak langsung': 0.2, 'pemeliharaan dan kalibrasi peralatan': 0.4, 'kendaraan operasional': 0.5, 'utilitas operasi': 0.5}.items():
    add(E + 'POOL_VAR_PCT', ix(g=g), '*', v)
add(E + 'KAP_NORMAL', '', '*', 0.85)
for p, l in ((AIR, 220), (PGN, 200), (MKR, 160), (KAL, 80), (KLN, 140)): add(E + 'LUAS_JASA', ix(p=p), '*', l)

# ---- lapis khusus OPS-50
SAMPEL = {(AIR, KORP): (250, 210, 280), (AIR, ORD): (125, 100, 150), (AIR, INS): (170, 125, 210),
          (PGN, KORP): (210, 170, 240), (PGN, ORD): (110, 85, 135), (PGN, INS): (55, 40, 70),
          (MKR, KORP): (280, 240, 320), (MKR, ORD): (170, 140, 195), (MKR, KMT): (210, 180, 240),
          (KAL, KORP): (85, 70, 100), (KAL, ORD): (40, 35, 50), (KAL, INS): (35, 28, 42),
          (KLN, KMT): (1800, 1500, 2000), (KLN, ORD): (350, 280, 390)}
for (p, c), vs in SAMPEL.items(): addb(K3 + 'SAMPEL_MASUK', ix(p=p, c=c), vs)
for p, v in ((AIR, 8), (PGN, 6), (MKR, 3), (KAL, 5), (KLN, 4)): add(K3 + 'PARAM_PER_SAMPEL', ix(p=p), '*', v)
for p, v in ((AIR, 0.03), (PGN, 0.02), (MKR, 0.04), (KAL, 0.01), (KLN, 0.02)): add(K3 + 'TOLAK_SAMPEL_PCT', ix(p=p), '*', v)
TOLAK = {(AIR, INS): (None, None, 240), (PGN, ORD): (None, None, 90), (KLN, ORD): (40, None, 120)}   # parameter ditolak karena antrean penuh
for (p, c), vs in TOLAK.items(): addb(K3 + 'ORDER_TOLAK', ix(p=p, c=c), vs)
HARGA = {(AIR, KORP): 110000, (AIR, ORD): 130000, (AIR, INS): 115000, (PGN, KORP): 140000, (PGN, ORD): 165000, (PGN, INS): 145000,
         (MKR, KORP): 160000, (MKR, ORD): 185000, (MKR, KMT): 150000, (KAL, KORP): 300000, (KAL, ORD): 350000, (KAL, INS): 320000,
         (KLN, KMT): 85000, (KLN, ORD): 110000}
for (p, c), v in HARGA.items(): add(K3 + 'HARGA_PARAMETER', ix(p=p, c=c), '*', round(v * F(108, 100), -3))
DISKON = {(AIR, KORP): 0.1, (PGN, KORP): 0.1, (MKR, KORP): 0.08, (KAL, KORP): 0.1, (AIR, INS): 0.05, (PGN, INS): 0.05, (MKR, KMT): 0.1, (KLN, KMT): 0.15}
for (p, c), v in DISKON.items(): add(K3 + 'DISKON_KONTRAK', ix(p=p, c=c), '*', v)
# sampling: sampel per order, jarak, jam petugas, biaya per km
for p, so, km, jam, bk in ((AIR, 4, 60, 5, 5000), (PGN, 3, 40, 3, 4000), (MKR, 5, 20, 1.5, 4000), (KAL, 2, 50, 2, 4500), (KLN, 20, 15, 1.5, 4000)):
    add(K3 + 'SAMPEL_PER_ORDER', ix(p=p), '*', so); add(K3 + 'KM_PER_ORDER', ix(p=p), '*', km); add(K3 + 'JAM_SAMPLING_ORDER', ix(p=p), '*', jam)
    add(K3 + 'BIAYA_KM', ix(p=p), '*', bk)
# batch, QC, ulang, jam analis dan penyelia
for p, sb, qc, ub, uh, vf, prep, run in ((AIR, 20, 2, 0.02, 0.02, 0.05, 1.2, 0.15), (PGN, 15, 2, 0.03, 0.02, 0.06, 2.0, 0.2), (MKR, 25, 2, 0.03, 0.02, 0.05, 0.9, 0.3),
                                         (KAL, 10, 1, 0.01, 0.01, 0.1, 0.5, 0.8), (KLN, 40, 2, 0.01, 0.01, 0.03, 0.3, 0.06)):
    add(K3 + 'SAMPEL_BATCH', ix(p=p), '*', sb); add(K3 + 'SAMPEL_QC_BATCH', ix(p=p), '*', qc); add(K3 + 'ULANG_BATCH', ix(p=p), '*', ub)
    add(K3 + 'ULANG_HASIL', ix(p=p), '*', uh); add(K3 + 'JAM_VERIF_PARAM', ix(p=p), '*', vf); add(K3 + 'JAM_PREP_SAMPEL', ix(p=p), '*', prep)
    add(K3 + 'JAM_RUN_ANALIS', ix(p=p), '*', run)
# instrumen: jam run per parameter, kalibrasi dan henti per bulan (kalibrasi alat tidak memakai instrumen ini)
RUN = {(AIR, GC): 0.1, (AIR, AAS): 0.08, (AIR, ICP): 0.06, (PGN, LC): 0.15, (PGN, GC): 0.1, (PGN, AAS): 0.05, (MKR, INK): 0.8, (KLN, LC): 0.04, (KLN, AAS): 0.02}
for (p, s), v in RUN.items(): add(K3 + 'JAM_RUN_PARAM', ix(p=p, s=s), '*', v)
for s, kb, ht in ((GC, 20, (30, 30, 30)), (LC, 20, (24, 40, 24)), (AAS, 16, (20, 20, 20)), (ICP, 12, (16, 16, 16)), (INK, 8, (10, 10, 10))):
    add(K3 + 'JAM_KALIBRASI', ix(s=s), '*', kb); addb(K3 + 'JAM_HENTI', ix(s=s), ht)
# bahan: reagen per sampel, standar per parameter, injeksi, gas, kolom, kedaluwarsa
for p, rg, st in ((AIR, 1.0, 0.05), (PGN, 1.5, 0.06), (MKR, 1.2, 0.02), (KAL, 0.1, 0.3), (KLN, 0.25, 0.02)):
    add(K3 + 'REAGEN_PER_SAMPEL', ix(p=p), '*', rg); add(K3 + 'STANDAR_PER_PARAM', ix(p=p), '*', st)
for p, inj, gs, kf in ((AIR, 1.2, 0.02, 0.001), (PGN, 1.5, 0.02, 0.0012), (KLN, 1.0, 0.01, 0.0008)):
    add(K3 + 'INJEKSI_PER_PARAM', ix(p=p), '*', inj); add(K3 + 'GAS_PER_INJEKSI', ix(p=p), '*', gs); add(K3 + 'KOLOM_PER_INJEKSI', ix(p=p), '*', kf)
for m, v in ((RG, 0.04), (ST, 0.06), (GS, 0.01), (KF, 0.02)): add(K3 + 'KEDALUWARSA_REAGEN', ix(m=m), '*', v)
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ---------------------------------------------------------------- saldo awal dan neraca saldo pembuka
sa54 = {(r['id'], r['indeks']): r['nilai'] for r in rd(SUMBER + '/saldo_awal.csv')}
SA = []
def sa(id_, idx, v): SA.append([id_, idx, num(v)])
sa('L1.15.KAS', '', 1500000000)
for c, p_, ck in ((KORP, 1300000000, 13000000), (ORD, 150000000, 3000000), (INS, 900000000, 13500000), (KMT, 380000000, 3800000)):
    sa('L1.14.PIUTANG', ix(c=c), p_); sa('L1.14.CKPN_SALDO', ix(c=c), ck)
for c, ab, mk in ((KORP, 280000000, 120000000), (ORD, 25000000, 0), (INS, 230000000, 80000000), (KMT, 90000000, 0)):
    sa(E + 'ASET_BELUM_TAGIH', ix(c=c), ab); sa(E + 'PDPT_MUKA', ix(c=c), mk)
for m, u, h in ((RG, 1800, 44000), (ST, 600, 78000), (GS, 180, 118000), (KF, 30, 3400000)): sa(E + 'STOK_UNIT', ix(m=m), u); sa(E + 'SALDO_BAHAN', ix(m=m), u * h)
sa(E + 'UM_DINAS', '', 12000000); sa(E + 'SALDO_PENGEMBANGAN', '', 150000000)
for (id_, idx), v in sa54.items():                 # register aset, sewa, pinjaman, akrual, SDM, pajak, modal: dari OPS-54
    if id_.startswith(('L1.11.', 'L1.12.', 'L1.9.', 'L1.13.', 'L1.14.UTANG_', 'L1.14.UM_PEMASOK')) and id_ != 'L1.13.SALDO_LABA':
        sa(id_, idx, F(v))
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', E + 'SALDO_BAHAN': 'K8_PERS_HABIS', E + 'ASET_BELUM_TAGIH': 'K8_ASET_KONTRAK',
         E + 'PDPT_MUKA': 'K8_LIAB_MUKA', E + 'UM_DINAS': 'K8_UM_DINAS', E + 'SALDO_PENGEMBANGAN': 'K18_ASET_PENGEMBANGAN',
         'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L1.11.ADP': 'ADP', 'L1.12.PINJAMAN': 'UTANG_BANK', 'L1.12.PREPAID_SALDO': 'PREPAID',
         'L1.12.AKRUAL': 'AKRUAL', 'L1.12.PROVISI': 'PROVISI', 'L1.12.ROU': 'ROU', 'L1.12.LIAB_SEWA': 'LIAB_SEWA', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA',
         'L1.14.UTANG_LAIN': 'UTANG_LAIN', 'L1.14.UM_PEMASOK': 'UM_BELI', 'L1.9.UTANG_GAJI': 'UTANG_GAJI', 'L1.9.UTANG_BPJS': 'UTANG_BPJS',
         'L1.9.UTANG_THR': 'UTANG_THR', 'L1.9.UTANG_BONUS': 'UTANG_BONUS', 'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN', 'L1.13.SALDO_PPN': 'UTANG_PPN',
         'L1.13.UTANG_PPH': 'UTANG_PPH', 'L1.13.PAJAK_TANGGUHAN_SALDO': 'ASET_PAJAK_TANGGUHAN', 'L1.13.MODAL': 'MODAL', 'L1.13.AKUM_OCI': 'AKUM_OCI',
         'L1.13.SALDO_LABA': 'SALDO_LABA'}
KREDIT = {'CKPN', 'AKUM', 'UTANG_BANK', 'AKRUAL', 'PROVISI', 'LIAB_SEWA', 'UTANG_USAHA', 'UTANG_LAIN', 'K8_LIAB_MUKA', 'UTANG_GAJI',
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
