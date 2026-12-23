"""Menulis masukan REKAAN OPS-51 (sekolah berasrama: kursi kelas dan tempat tidur asrama, siswa reguler dan siswa beasiswa), tiga bulan BP Jan-Mar 2027.

Lapis umum berangkat dari masukan OPS-40 (engine sama, E5): baris tanpa kanal disalin, nama aset dan sewa disesuaikan, besaran
SDM, aset, pinjaman, pajak, dan dividen ditulis ulang sesuai skala sekolah. Isian engine dan lapis khusus ditulis baru.
Isian ditulis pada lapis paling khusus: sel engine yang diisi lapis 3 lewat masuk_ke tidak diisi langsung (diperiksa di bawah).
Jasa pendidikan bukan objek PPN: porsi kena PPN dan porsi PPN masukan dikreditkan diisi nol.
Siswa awal bulan Februari dan Maret diisi sama dengan siswa aktif bulan sebelumnya (dihitung ulang di sini dengan rumus registry),
karena registry tidak menghubungkan keduanya (lihat CATATAN-PAKET.md).
Pakai: python3 -I tulis_masukan.py
"""
import csv, os
from fractions import Fraction as F

B = '/home/claude/backtest'
SUMBER = B + '/OPS-40/masukan'
OUT = B + '/OPS-51'
MAS = OUT + '/masukan'
os.makedirs(MAS, exist_ok=True)
T = ['2027-01', '2027-02', '2027-03']
K3, E = 'L3.OPS51.', 'L2.E5.'

KK, TT = 'kursi kelas', 'tempat tidur asrama'
TP = [KK, TT]
RG, BS = 'siswa reguler', 'siswa beasiswa'
C = [RG, BS]
EK, KT, BK = 'ekstrakurikuler', 'katering', 'buku dan seragam'
Q = [EK, KT, BK]
BKT, BBK = 'bahan katering', 'buku dan seragam'
M = [BKT, BBK]
GS = 'gas'
J = [GS]
BASIS = {KK: 'BORONG', TT: 'BULANAN'}      # kursi: gaji guru bulanan + honor jam lebih per kursi (TARIF_BORONG); asrama: pengasuh bergaji bulanan
GANTI = {'bangunan gudang berpendingin': 'gedung sekolah dan asrama', 'mesin pendingin': 'perlengkapan kelas dan laboratorium',
         'rak dan pendingin baru': 'ruang kelas tambahan', 'forklift sewa': 'bus antar jemput sewa'}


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
# LANGSUNG = guru dan pengasuh asrama; TIDAK_LANGSUNG = tata usaha, laboran, pustakawan; STAF_PABRIK = kepala sekolah dan wakil
SDM = {'LANGSUNG': (44, 6000000, 1000000), 'TIDAK_LANGSUNG': (14, 4300000, 500000), 'STAF_PABRIK': (5, 11000000, 2500000), 'JUAL': (3, 6000000, 1000000),
       'UMUM': (7, 9000000, 2000000)}
for k, (hc, gp, tj) in SDM.items():
    add('L1.9.HC_DASAR', ix(k=k), '*', hc); add('L1.9.GAJI_POKOK', ix(k=k), '*', gp); add('L1.9.TUNJANGAN', ix(k=k), '*', tj)
add('L1.9.TARIF_JAM_HARIAN', '', '*', 30000)
for t in T: add('L1.9.IMBALAN_KERJA', '', t, 9000000)
D = 'd=keuangan dan umum'
for g, v in (('SEWA_KANTOR', 0), ('UTIL_KANTOR', 5000000), ('PROFESIONAL', 20000000), ('ATK', 6000000), ('TI', 12000000), ('KOMUNIKASI', 4000000),
             ('PERJALANAN', 3000000), ('IZIN', 4000000)):
    if v: add(f'L1.10.{g}_DASAR', D, '*', v)
for t in T: add('L1.18.BIAYA_BERSAMA', '', t, 25000000)
add('L1.12.PROVISI_BEBAN', '', '2027-01', 15000000); add('L1.12.PROVISI_PAKAI', '', '2027-03', 6000000)
add('L1.15.LAIN_LAIN', '', '2027-02', 2000000)
for t in T: add('L1.15.PDPT_BUNGA', '', t, 1200000)
# beban penjualan: promosi penerimaan siswa baru; tanpa komisi kanal dan ongkos kirim
add('L1.8.PROMOSI_DASAR', '', '*', 20000000)
for c, ck, dso in ((RG, 0.01, 20), (BS, 0.005, 45)):              # SPP beasiswa sebagian dibayar penyandang dana, termin lebih panjang
    add('L1.14.CKPN_PCT', ix(c=c), '*', ck); add('L1.14.DSO', ix(c=c), '*', dso); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', 0)
add('L1.13.PORSI_PPN_MASUKAN', '', '*', 0)
add('L1.14.DPO_BAHAN', '', '*', 30); add('L1.14.DPO_LAIN', '', '*', 25)
# register aset tetap
ASET = {  # tujuan, umur, nilai sisa, tgl, harga awal, akum awal
    'gedung sekolah dan asrama': ('PABRIK', 360, None, '2016-07', 36000000000, 12600000000),
    'perlengkapan kelas dan laboratorium': ('PABRIK', 96, 200000000, '2021-07', 4800000000, 3000000000),
    'ruang kelas tambahan': ('PABRIK', 240, None, None, None, None),
    'kendaraan operasional': ('JUAL', 96, 50000000, '2022-01', 380000000, 190000000),
    'peralatan kantor': ('UMUM', 48, None, '2024-07', 240000000, 150000000)}
for a, (tj, um, ns, tg, ha, ak) in ASET.items():
    add('L1.11.TUJUAN', ix(a=a), '*', tj); add('L1.11.UMUR', ix(a=a), '*', um)
    if ns: add('L1.11.NILAI_SISA', ix(a=a), '*', ns)
    if tg: add('L1.11.TGL', ix(a=a), '*', tg); add('L1.11.HARGA_AWAL', ix(a=a), '*', ha); add('L1.11.AKUM_AWAL', ix(a=a), '*', ak)
add('L1.11.CAPEX', ix(a='ruang kelas tambahan'), '2027-01', 450000000)
add('L1.11.BULAN_SIAP', ix(a='ruang kelas tambahan'), '*', '2027-02')
add('L1.11.BULAN_LEPAS', ix(a='kendaraan operasional'), '*', '2027-03'); add('L1.11.HASIL_JUAL', ix(a='kendaraan operasional'), '2027-03', 200000000)
add('L1.12.PREPAID_BAYAR', '', '2027-01', 96000000)               # premi asuransi gedung setahun
for t in ('2027-02', '2027-03'): add('L1.12.BAYAR_SEWA', ix(l='bus antar jemput sewa'), t, 14000000)
for f, jn, bg in (('kredit investasi', 'BERJANGKA', 0.105), ('rekening koran', 'REVOLVER', 0.125)):
    add('L1.12.JENIS', ix(f=f), '*', jn); add('L1.12.BUNGA_PCT', ix(f=f), '*', bg)
for t in T: add('L1.12.ANGSURAN', ix(f='kredit investasi'), t, 200000000)
add('L1.12.PLAFON', ix(f='rekening koran'), '*', 1500000000); add('L1.12.KAS_MIN', '', '*', 800000000)
for t in T: add('L1.13.PPH25', '', t, 60000000); add('L1.13.KOREKSI', '', t, 5000000)
for t, v in zip(T, (9000000, 9500000, 9200000)): add('L1.13.PAJAK_TANGGUHAN_SALDO', '', t, v)
add('L1.13.BAYAR_PPH29', '', '2027-03', 70000000)
add('L1.13.DIVIDEN', '', '2027-03', 1000000000)

# ---- engine: hanya sel yang TIDAK diisi lapis khusus
for t in TP: add(E + 'BASIS_UPAH', ix(t=t), '*', BASIS[t])
add(E + 'HARI_TUTUP', ix(t=TT), '2027-03', 3)                     # asrama ditutup 3 hari untuk fumigasi (kapasitas per bulan tidak berubah: putaran 1/hari jual)
add(E + 'LUAS_UNIT', ix(t=KK), '*', 2); add(E + 'LUAS_UNIT', ix(t=TT), '*', 7)
add(E + 'JAM_ALAT_UNIT', ix(t=KK), '*', 6); add(E + 'JAM_ALAT_UNIT', ix(t=TT), '*', 30)   # jam AC, lampu, dan peralatan per kursi-bulan atau per tempat tidur-bulan
add(E + 'JAM_ORANG_UNIT', ix(t=TT), '*', 3)                      # pengasuh asrama per tempat tidur-bulan (kursi diisi lapis khusus)
add(E + 'JAM_ORANG_HARI', '', '*', 7); add(E + 'HC_HARIAN', '', '*', 2)
for m, d in ((BKT, 6), (BBK, 60)): add(E + 'DIO_BAHAN', ix(m=m), '*', d)
add(E + 'ENERGI_UNIT_Q', ix(q=KT, j=GS), '*', 0.9); add(E + 'HARGA_ENERGI', ix(j=GS), '*', 20000)     # kg gas per peserta katering-bulan
addb(E + 'BEBAN_JUAL_LAIN', ix(c=RG), (6000000, 6000000, 12000000))   # biaya tes dan wawancara calon siswa
add(E + 'PORSI_BERSAMA', '', '*', 1)
POOL = {'LISTRIK': 30000000, 'AIR': 9000000, 'PEML_ALAT': 12000000, 'PEML_BANG': 25000000, 'KEBERSIHAN': 30000000, 'MUTU': 6000000, 'ASURANSI': 0}
for g, v in POOL.items():
    if v: add(E + f'POOL_{g}_DASAR', '', '*', v)
for g, v in {'LISTRIK': 1400, 'AIR': 7000, 'PEML_ALAT': 300}.items(): add(E + f'POOL_{g}_TARIF', '', '*', v)   # listrik dan pemeliharaan per jam alat, air per unit-waktu
for g, v in {'SDM tidak langsung': 0.1, 'listrik fasilitas': 0.4, 'air dan utilitas': 0.4, 'pemeliharaan peralatan': 0.3}.items():
    add(E + 'POOL_VAR_PCT', ix(g=g), '*', v)
add(E + 'OKUPANSI_NORMAL', '', '*', 0.9)

# ---- lapis khusus OPS-51
ROMBEL, ROMBEL_TAMBAH, KURSI_ROMBEL = 24, (0, 1, 1), 30          # Feb: satu rombel dibuka untuk daftar tunggu
addb(K3 + 'ROMBEL_AKTIF', '', (ROMBEL,) * 3); addb(K3 + 'ROMBEL_TAMBAHAN', '', ROMBEL_TAMBAH); add(K3 + 'KURSI_PER_ROMBEL', '', '*', KURSI_ROMBEL)
add(K3 + 'KAMAR_ASRAMA', '', '*', 60); add(K3 + 'BED_PER_KAMAR', '', '*', 4)
LULUS = {RG: (0, 0, 0), BS: (0, 0, 0)}                           # tidak ada kelulusan di tengah tahun ajaran; diisi nol agar terlihat
KELUAR = {RG: F('0.004'), BS: F('0.002')}
PENDAFTAR = {RG: (60, 14, 10), BS: (8, 2, 0)}
LAYAK = {RG: F('0.6'), BS: F('0.5')}; KONV = {RG: F('0.7'), BS: F(1)}
AWAL_JAN = {RG: 640, BS: 60}
# siswa awal Feb dan Mar = siswa aktif bulan sebelumnya (pro rata bila permintaan melebihi kursi), dibulatkan ke siswa utuh
awal = {c: [AWAL_JAN[c]] for c in C}
for i in range(3):
    kap = (ROMBEL + ROMBEL_TAMBAH[i]) * KURSI_ROMBEL
    dim = {c: awal[c][i] * (1 - LULUS[c][i]) * (1 - KELUAR[c]) + PENDAFTAR[c][i] * LAYAK[c] * KONV[c] for c in C}
    f = min(F(1), kap / sum(dim.values()))
    if i < 2:
        for c in C: awal[c].append(round(dim[c] * f))
for c in C:
    addb(K3 + 'SISWA_AWAL', ix(c=c), awal[c]); addb(K3 + 'LULUS_PCT', ix(c=c), LULUS[c]); add(K3 + 'KELUAR_PCT', ix(c=c), '*', KELUAR[c])
    addb(K3 + 'PENDAFTAR', ix(c=c), PENDAFTAR[c]); add(K3 + 'PORSI_LAYAK', ix(c=c), '*', LAYAK[c]); add(K3 + 'KONVERSI', ix(c=c), '*', KONV[c])
add(K3 + 'TARIF_SPP', ix(c=RG), '*', 1500000); add(K3 + 'TARIF_SPP', ix(c=BS), '*', 1500000)
add(K3 + 'UANG_PANGKAL', ix(c=RG), '*', 12000000); add(K3 + 'UANG_PANGKAL', ix(c=BS), '*', 6000000)
add(K3 + 'TAHUN_STUDI', '', '*', 3)
add(K3 + 'POTONGAN_PCT', ix(c=RG), '*', 0.02); add(K3 + 'POTONGAN_PCT', ix(c=BS), '*', 0.5)   # reguler: potongan saudara kandung; beasiswa: separuh
add(K3 + 'TARIF_ASRAMA', ix(c=RG), '*', 2400000); add(K3 + 'TARIF_ASRAMA', ix(c=BS), '*', 1200000)
addb(K3 + 'PENGHUNI_ASRAMA', ix(c=RG), (190, 186, 118)); addb(K3 + 'PENGHUNI_ASRAMA', ix(c=BS), (36, 36, 30))   # Mar: masa ujian, sebagian siswa pulang
add(K3 + 'JAM_PELAJARAN_ROMBEL', '', '*', 168)
addb(K3 + 'JAM_LEBIH', '', (10, 12, 14)); add(K3 + 'HONOR_JAM', '', '*', 60000)
add(K3 + 'PARTISIPASI_EKSTRA', '', '*', 0.45); add(K3 + 'PARTISIPASI_KATERING', '', '*', 0.65); addb(K3 + 'PEMBELIAN_BUKU', '', (0.08, 0.02, 0.02))
for c, ek, kt, bk in ((RG, 250000, 480000, 1150000), (BS, 125000, 300000, 900000)):
    add(K3 + 'TARIF_EKSTRA', ix(c=c), '*', ek); add(K3 + 'TARIF_KATERING', ix(c=c), '*', kt); add(K3 + 'TARIF_BUKU', ix(c=c), '*', bk)
add(K3 + 'PELATIH_PER_PESERTA', '', '*', 110000)
add(K3 + 'BAHAN_PER_PORSI', '', '*', 22); addb(K3 + 'HARGA_BAHAN_KATERING', '', (13000, 13500, 13500))   # porsi per peserta-bulan, Rp per porsi
add(K3 + 'BUKU_PER_PAKET', '', '*', 1); add(K3 + 'HARGA_BUKU', '', '*', 820000)
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ---------------------------------------------------------------- saldo awal dan neraca saldo pembuka
SA = []
def sa(id_, idx, v): SA.append([id_, idx, num(v)])
sa('L1.15.KAS', '', 1800000000)
for c, p, ck in ((RG, 1250000000, 12500000), (BS, 165000000, 825000)): sa('L1.14.PIUTANG', ix(c=c), p); sa('L1.14.CKPN_SALDO', ix(c=c), ck)
for m, u, n in ((BKT, 2500, 32500000), (BBK, 40, 32800000)): sa(E + 'STOK_UNIT', ix(m=m), u); sa(E + 'SALDO_BAHAN', ix(m=m), n)
for c, ak, mk, dp, pg in ((RG, 0, 3600000000, 0, 0), (BS, 0, 150000000, 0, 0)):      # uang pangkal tahun-tahun lalu yang belum diakui
    sa(E + 'ASET_KONTRAK', ix(c=c), ak); sa(E + 'SALDO_MUKA', ix(c=c), mk); sa(E + 'SALDO_DEPOSIT', ix(c=c), dp); sa(E + 'SALDO_PUNGUT', ix(c=c), pg)
for a, (tj, um, ns, tg, ha, akm) in ASET.items():
    sa('L1.11.HARGA', ix(a=a), ha or 0); sa('L1.11.AKUM', ix(a=a), akm or 0); sa('L1.11.ADP', ix(a=a), 0)
sa('L1.12.PINJAMAN', ix(f='kredit investasi'), 12000000000); sa('L1.12.PINJAMAN', ix(f='rekening koran'), 0)
sa('L1.12.ROU', ix(l='bus antar jemput sewa'), 0); sa('L1.12.LIAB_SEWA', ix(l='bus antar jemput sewa'), 0)
sa('L1.12.PREPAID_SALDO', '', 16000000); sa('L1.12.AKRUAL', '', 90000000); sa('L1.12.PROVISI', '', 25000000)
sa('L1.14.UTANG_BAHAN', '', 70000000); sa('L1.14.UTANG_LAIN', '', 180000000)
for k, (hc, gp, tj) in SDM.items():
    du = gp + tj
    sa('L1.9.UTANG_GAJI', ix(k=k), round(hc * du * F(4, 31))); sa('L1.9.UTANG_BPJS', ix(k=k), round(hc * du * F(11, 100) * F(12, 31)))
    sa('L1.9.UTANG_THR', ix(k=k), round(hc * du * F(9, 12))); sa('L1.9.UTANG_BONUS', ix(k=k), 0)
sa('L1.9.LIAB_IMBALAN', '', 650000000)
sa('L1.13.SALDO_PPN', '', 0); sa('L1.13.UTANG_PPH', '', 80000000); sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', 8500000)
sa('L1.13.MODAL', '', 9000000000); sa('L1.13.AKUM_OCI', '', 0)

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
