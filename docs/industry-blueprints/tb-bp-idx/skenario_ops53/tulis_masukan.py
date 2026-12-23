"""Menulis masukan REKAAN OPS-53 (jasa manajemen fasilitas terpadu: kebersihan, keamanan, mekanikal elektrikal, taman, pest control,
pekerjaan tambahan) di tiga lokasi pelanggan, tiga bulan BP Jan-Mar 2027.

Lapis umum berangkat dari masukan OPS-54 (engine sama, E8): baris L1 tanpa kanal disalin, besaran SDM langsung dan tarif harian
ditulis ulang, nama aset dan sewa diganti nama generik jasa fasilitas, baris berkanal (piutang, CKPN, PPN) ditulis baru untuk tiga
lokasi. Isian engine dan lapis khusus ditulis baru.
Isian ditulis pada lapis paling khusus: sel engine yang diisi lapis 3 lewat masuk_ke tidak diisi langsung (diperiksa di bawah).
Semua 18 pasangan lingkup x lokasi dilayani: POTONGAN_KPI_PCT (masuk_ke POTONGAN_SLA_PCT semua sel) membagi dengan pendapatan,
sehingga pasangan tanpa pendapatan membuat laporan galat (lihat CATATAN-PAKET.md).
Cerita: Februari lokasi kawasan komersial direnovasi sebagian, luas dilayani turun, kapasitas orang menganggur. Maret order tambahan
melonjak, sebagian ditolak, lembur menutup kekurangan jam.
Pakai: python3 -I tulis_masukan.py
"""
import csv, os
from fractions import Fraction as F

B = '/home/claude/backtest'
SUMBER = B + '/OPS-54/masukan'
OUT = B + '/OPS-53'
MAS = OUT + '/masukan'
os.makedirs(MAS, exist_ok=True)
T = ['2027-01', '2027-02', '2027-03']
K3, E = 'L3.OPS53.', 'L2.E8.'

KB, KM, ME, TM, PC, TB = 'kebersihan', 'keamanan', 'mekanikal elektrikal', 'taman', 'pest control', 'pekerjaan tambahan'
P = [KB, KM, ME, TM, PC, TB]
KONTRAK = [KB, KM, ME, TM, PC]
GK, PB, KK = 'lokasi gedung perkantoran', 'lokasi pabrik', 'lokasi kawasan komersial'
C = [GK, PB, KK]
RB, RK, RT, RP = 'petugas kebersihan', 'petugas keamanan', 'teknisi mekanikal elektrikal', 'petugas taman dan pest control'
R = [RB, RK, RT, RP]
MP, GS, KD = 'mesin poles dan peralatan kebersihan', 'genset portabel dan peralatan teknik', 'kendaraan operasional lokasi'
S = [MP, GS, KD]
BK, MS = 'bahan kimia kebersihan', 'material dan suku cadang'
M = [BK, MS]
GANTI = {'peralatan uji lama': 'peralatan layanan lama', 'peralatan laboratorium baru': 'peralatan layanan baru',
         'kendaraan operasi': 'kendaraan operasi', 'gedung laboratorium': 'gudang dan mes operasi'}


def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)


def num(v):
    v = F(v)
    if v.denominator == 1: return str(v.numerator)
    return f"{float(v):.12f}".rstrip('0').rstrip('.')


def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())


def ganti(idx):                                     # nama aset dan sewa OPS-54 -> nama generik jasa fasilitas
    out = []
    for kv in (idx.split('|') if idx else []):
        d, a = kv.split('=', 1); out.append(f'{d}={GANTI.get(a, a)}')
    return '|'.join(out)


rd = lambda f: list(csv.DictReader(open(f, encoding='utf-8')))
ang54 = rd(SUMBER + '/anggota.csv'); is54 = rd(SUMBER + '/isian.csv')

# ---------------------------------------------------------------- periode, anggota
W(MAS + '/periode.csv', ['periode', 'hari_kalender', 'status'], [[t, d, 'BP'] for t, d in zip(T, (31, 28, 31))])
ang = [['p', 'E8', x, ''] for x in P] + [['c', 'E8', x, ''] for x in C] + [['r', 'E8', x, ''] for x in R]
ang += [['s', 'E8', x, ''] for x in S] + [['m', 'E8', x, ''] for x in M]
for a in ang54:                                    # pool dan seluruh dimensi lapis umum dari OPS-54
    if a['dimensi'] in 'pcrsm' and a['lingkup'] == 'E8': continue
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

# lapis umum: salin OPS-54 kecuali baris berkanal dan baris yang ditulis ulang di bawah
TULIS_ULANG = ('L1.8.LISTING', 'L1.8.KIRIM_UNIT', 'L1.8.KOMISI_PCT', 'L1.14.CKPN_PCT', 'L1.14.DSO', 'L1.13.PORSI_KENA_PPN', 'L1.9.TARIF_JAM_HARIAN')
LANGSUNG = (150, 5000000, 600000)                 # orang, gaji pokok, tunjangan tenaga lokasi
for r in is54:
    if not r['id'].startswith('L1.') or r['id'].startswith(TULIS_ULANG): continue
    if r['indeks'] == 'k=LANGSUNG' and r['id'] in ('L1.9.HC_DASAR', 'L1.9.GAJI_POKOK', 'L1.9.TUNJANGAN'):
        r['nilai'] = num(LANGSUNG[('L1.9.HC_DASAR', 'L1.9.GAJI_POKOK', 'L1.9.TUNJANGAN').index(r['id'])])
    add(r['id'], ganti(r['indeks']), r['periode'], r['nilai'])
add('L1.9.TARIF_JAM_HARIAN', '', '*', 28000)
for c, ck, dso in ((GK, 0.01, 45), (PB, 0.01, 60), (KK, 0.015, 40)):
    add('L1.14.CKPN_PCT', ix(c=c), '*', ck); add('L1.14.DSO', ix(c=c), '*', dso); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', 1)

# ---- engine: hanya sel yang TIDAK diisi lapis khusus
for r_, po, sh, hh, ab in ((RB, 0.56, 8, 5, 1.5), (RK, 0.19, 12, 2, 1.5), (RT, 0.14, 8, 0, 1), (RP, 0.11, 8, 0, 1.5)):
    add(E + 'PORSI_PERAN', ix(r=r_), '*', po); add(E + 'JAM_SHIFT', ix(r=r_), '*', sh); add(E + 'HARI_ABSEN', ix(r=r_), '*', ab)
    if hh: add(E + 'HC_HARIAN_R', ix(r=r_), '*', hh)
for s, u, j, h in ((MP, 3, 8, 0.05), (GS, 3, 8, 0.08), (KD, 3, 10, 0.05)):
    add(E + 'UNIT_ALAT', ix(s=s), '*', u); add(E + 'JAM_OPERASI_ALAT', ix(s=s), '*', j); add(E + 'HENTI_ALAT_PCT', ix(s=s), '*', h)
add(E + 'TOLAK_UNIT', ix(p=TB, c=KK), '2027-03', 6)                 # order tambahan ditolak karena jam teknisi penuh
add(E + 'TOLAK_UNIT', ix(p=TB, c=GK), '2027-03', 4)
for p, u in ((KB, 0.02), (TM, 0.01), (TB, 0.05)): add(E + 'ULANG_PCT', ix(p=p), '*', u)          # komplain dan pekerjaan ulang
for p, q in ((KB, 0.03), (KM, 0.02), (ME, 0.03), (TM, 0.02), (PC, 0.02)): add(E + 'QC_PCT', ix(p=p), '*', q)   # inspeksi supervisor
add(E + 'TUNGGU_PCT', ix(p=TB), '*', 0.08)                          # menunggu izin kerja dan akses area
add(E + 'DINAS_UNIT', ix(p=TB), '*', 1); add(E + 'TARIF_DINAS', ix(p=TB), '*', 60000)   # transport teknisi per order
add(E + 'TAGIH_DINAS_PCT', ix(p=TB), '*', 0.5)
for c, h in ((GK, 10), (PB, 12), (KK, 8)): add(E + 'HARI_BELUM_TAGIH', ix(c=c), '*', h)
add(E + 'UM_KONTRAK_TERIMA', ix(c=KK), '2027-01', 300000000); add(E + 'UM_KONTRAK_TERIMA', ix(c=PB), '2027-03', 150000000)
add(E + 'BEBAN_JUAL_LAIN', ix(c=PB), '2027-02', 6000000); add(E + 'BEBAN_JUAL_LAIN', ix(c=KK), '2027-03', 8000000)   # dokumen tender perpanjangan
add(E + 'BIAYA_LAIN', ix(p=ME), '2027-02', 15000000); add(E + 'BIAYA_LAIN', ix(p=KM), '2027-03', 9000000)   # sertifikasi peralatan, seragam
for m, h in ((BK, (26000, 26000, 27000)), (MS, (150000,) * 3)): addb(E + 'HARGA_LOKAL', ix(m=m), h)
for m, d in ((BK, 20), (MS, 45)): add(E + 'DIO_BAHAN', ix(m=m), '*', d)
for m, d in ((BK, 0.03), (MS, 0.02)): add(E + 'SELISIH_PAKAI', ix(m=m), '*', d)
add(E + 'HARI_UM_DINAS', '', '*', 5)
addb(E + 'PORSI_KAPITAL', '', (0.05, 0.05, 0.08))                   # penyusunan SOP dan sistem pemeliharaan terencana
add(E + 'MASA_AMORT_PENGEMBANGAN', '', '*', 36)
add(E + 'PORSI_BERSAMA', '', '*', 1)
POOL = {'PEML_ALAT': 12000000, 'KENDARAAN': 15000000, 'LISENSI': 8000000, 'UTIL_OPS': 10000000, 'ASURANSI_OPS': 18000000, 'PELATIHAN': 12000000,
        'PEML_FASILITAS': 6000000}
for g, v in POOL.items(): add(E + f'POOL_{g}_DASAR', '', '*', v)
add(E + 'POOL_PEML_ALAT_TARIF', '', '*', 15000); add(E + 'POOL_KENDARAAN_TARIF', '', '*', 600)
addb(E + 'POOL_UTIL_OPS_TARIF', '', (9000, 9000, 9500))
for g, v in {'upah tidak langsung': 0.2, 'pemeliharaan dan kalibrasi peralatan': 0.4, 'kendaraan operasional': 0.5, 'utilitas operasi': 0.5}.items():
    add(E + 'POOL_VAR_PCT', ix(g=g), '*', v)
add(E + 'KAP_NORMAL', '', '*', 0.9)
for p, l in ((KB, 120), (KM, 40), (ME, 90), (TM, 60), (PC, 30), (TB, 50)): add(E + 'LUAS_JASA', ix(p=p), '*', l)

# ---- lapis khusus OPS-53
LUAS = {KB: {GK: 40000, PB: 25000, KK: 30000}, KM: {GK: 40000, PB: 60000, KK: 50000}, ME: {GK: 40000, PB: 25000, KK: 30000},
        TM: {GK: 5000, PB: 8000, KK: 12000}, PC: {GK: 40000, PB: 25000, KK: 30000}}
for p, dc in LUAS.items():
    for c, v in dc.items():
        addb(K3 + 'LUAS_DILAYANI', ix(p=p, c=c), (v, v // 2 if c == KK else v, v))   # Feb: separuh kawasan komersial direnovasi
ASET = {ME: {GK: 120, PB: 200, KK: 150}, KM: {GK: 40, PB: 60, KK: 70}, PC: {GK: 80, PB: 150, KK: 100}}
for p, dc in ASET.items():
    for c, v in dc.items(): add(K3 + 'ASET_DILAYANI', ix(p=p, c=c), '*', v)
for p, v in ((ME, 1.5), (KM, 1), (PC, 2)): add(K3 + 'TUGAS_PER_ASET', ix(p=p), '*', v)
for p, v in ((KB, 8), (KM, 24), (ME, 16), (TM, 8), (PC, 8)): add(K3 + 'JAM_OPERASI_LOKASI', ix(p=p), '*', v)
for c, vs in ((GK, (25, 18, 32)), (PB, (30, 22, 36)), (KK, (20, 8, 34))): addb(K3 + 'ORDER_TAMBAHAN', ix(p=TB, c=c), vs)
DASAR = {KB: 8600, KM: 2600, ME: 2700, TM: 5400, PC: 900, TB: 1300000}
MARKUP = {(KB, GK): 0.30, (KB, PB): 0.26, (KB, KK): 0.32, (KM, GK): 0.28, (KM, PB): 0.25, (KM, KK): 0.30, (ME, GK): 0.32, (ME, PB): 0.28, (ME, KK): 0.32,
          (TM, GK): 0.30, (TM, PB): 0.25, (TM, KK): 0.30, (PC, GK): 0.35, (PC, PB): 0.30, (PC, KK): 0.35, (TB, GK): 0.40, (TB, PB): 0.35, (TB, KK): 0.40}
for (p, c), mk in MARKUP.items():
    add(K3 + 'BIAYA_DASAR_UNIT', ix(p=p, c=c), '*', DASAR[p] * (F(105, 100) if c == KK else 1)); add(K3 + 'MARKUP_KONTRAK', ix(p=p, c=c), '*', mk)
for (p, r_), v in (((KB, RB), 1250), ((KM, RK), 12000), ((ME, RT), 12000), ((TM, RP), 2000), ((PC, RP), 40000)):
    add(K3 + 'PRODUKTIVITAS_M2', ix(p=p, r=r_), '*', v)
for r_, v in ((RT, 6), (RB, 4)): add(K3 + 'JAM_TEKNISI_ORDER', ix(p=TB, r=r_), '*', v)
POS = {(KM, PB): (24, 36, 12), (KB, KK): (16, 0, 20), (KM, GK): (0, 0, 12)}           # jam pos kosong
for (p, c), vs in POS.items(): addb(K3 + 'JAM_POS_KOSONG', ix(p=p, c=c), vs)
for (p, c), v in (((KM, PB), 150000), ((KB, KK), 100000), ((KM, GK), 175000)): add(K3 + 'POTONGAN_PER_JAM', ix(p=p, c=c), '*', v)
for r_, vs in ((RB, (300, 0, 500)), (RK, (400, 200, 450)), (RT, (120, 0, 260)), (RP, (60, 0, 80))): addb(K3 + 'JAM_LEMBUR_LOKASI', ix(r=r_), vs)
MAT = {(KB, BK): 0.012, (PC, BK): 0.003, (TB, BK): 2, (ME, MS): 0.0025, (TM, MS): 0.003, (TB, MS): 1.5}
for (p, m), v in MAT.items(): add(K3 + 'MATERIAL_UNIT', ix(p=p, m=m), '*', v)
for p, v in ((PC, 400), (ME, 300)): add(K3 + 'BIAYA_SUBKON_UNIT', ix(p=p), '*', v)   # fumigasi; perawatan lift dan chiller
ALAT = {(KB, MP): 0.004, (TB, MP): 2, (ME, GS): 0.002, (TB, GS): 3, (KM, KD): 0.001, (TM, KD): 0.004, (PC, KD): 0.002, (TB, KD): 1.5}
for (p, s), v in ALAT.items(): add(K3 + 'JAM_ALAT_LINGKUP', ix(p=p, s=s), '*', v)
for c, vs in ((GK, (2, 1, 2)), (KK, (1, 0, 3))): addb(K3 + 'ORDER_TAK_TAGIH', ix(p=TB, c=c), vs)   # perbaikan garansi tanpa tagihan
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ---------------------------------------------------------------- saldo awal dan neraca saldo pembuka
sa54 = {(r['id'], r['indeks']): r['nilai'] for r in rd(SUMBER + '/saldo_awal.csv')}
SA = []
def sa(id_, idx, v): SA.append([id_, idx, num(v)])
sa('L1.15.KAS', '', 2600000000)
for c, p_, ck in ((GK, 1500000000, 15000000), (PB, 1900000000, 19000000), (KK, 950000000, 14250000)):
    sa('L1.14.PIUTANG', ix(c=c), p_); sa('L1.14.CKPN_SALDO', ix(c=c), ck)
for c, ab, mk in ((GK, 220000000, 0), (PB, 300000000, 100000000), (KK, 180000000, 50000000)):
    sa(E + 'ASET_BELUM_TAGIH', ix(c=c), ab); sa(E + 'PDPT_MUKA', ix(c=c), mk)
for m, u, h in ((BK, 900, 25500), (MS, 350, 148000)): sa(E + 'STOK_UNIT', ix(m=m), u); sa(E + 'SALDO_BAHAN', ix(m=m), u * h)
sa(E + 'UM_DINAS', '', 1000000); sa(E + 'SALDO_PENGEMBANGAN', '', 60000000)
for (id_, idx), v in sa54.items():                 # register aset, sewa, pinjaman, akrual, SDM, pajak, modal: dari OPS-54
    if id_.startswith(('L1.11.', 'L1.12.', 'L1.9.', 'L1.13.', 'L1.14.UTANG_', 'L1.14.UM_PEMASOK')) and id_ != 'L1.13.SALDO_LABA':
        if id_ in ('L1.9.UTANG_GAJI', 'L1.9.UTANG_BPJS', 'L1.9.UTANG_THR', 'L1.9.UTANG_BONUS') and idx == 'k=LANGSUNG':
            v = F(v) * 2                            # tenaga lokasi 150 orang (OPS-54: 60 orang bergaji lebih tinggi)
        sa(id_, ganti(idx), F(v))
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
TB_ = {}
for id_, idx, v in SA:
    if id_ == E + 'STOK_UNIT': continue
    a = mapsa[id_]; TB_[a] = TB_.get(a, F(0)) + (-F(v) if a in KREDIT else F(v))
laba = sum(TB_.values())                            # saldo laba pembuka = penyeimbang (kredit)
assert laba > 0, laba
sa('L1.13.SALDO_LABA', '', laba); TB_['SALDO_LABA'] = -laba
W(MAS + '/saldo_awal.csv', ['id', 'indeks', 'nilai'], SA)
TB0 = [(a, v) for a, v in TB_.items() if v != 0]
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
for idx in {r[1] for r in IS} | {r[1] for r in SA}:
    for kv in (idx.split('|') if idx else []): assert kv.split('=', 1)[1] not in GANTI or kv.split('=', 1)[1] == GANTI[kv.split('=', 1)[1]], kv
l3_asumsi = [i for i, r in reg.items() if r['lapis'] == '3' and r['tipe'] == 'ASUMSI']
terisi = {r[0] for r in IS}
print('isian', len(IS), '| saldo_awal', len(SA), '| tb_awal', len(TB0), 'jumlah', sum(v for _, v in TB0), '| saldo laba pembuka', num(laba))
print('ASUMSI lapis khusus diisi', len([i for i in l3_asumsi if i in terisi]), 'dari', len(l3_asumsi), '| tidak diisi:', [i for i in l3_asumsi if i not in terisi])
