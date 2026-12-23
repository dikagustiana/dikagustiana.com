"""Menulis masukan REKAAN OPS-78 (utilitas gas dan air terpadu rekaan, DUA ENGINE), tiga bulan BP Jan-Mar 2027.

  engine E3 (konversi rendemen): instalasi pengolahan - gas bumi olahan dan air bersih olahan untuk jaringan ritel sendiri (transfer internal
           pada harga pokok), jasa transmisi gas pihak ketiga (per volume dan kapasitas dipesan), jasa terminal tangki (sewa tangki dan lewat
           terminal). Stasiun: penerimaan, pengolahan, transmisi, terminal. Retribusi air baku lewat baris royalti engine; aset jaringan kelolaan
           engine dan provisi pembongkaran lewat blok ASET_LAIN.
  engine E10 (pelanggan berlangganan): jaringan ritel gas dan air - golongan pelanggan, abonemen, tarif blok, kompensasi tarif pemerintah untuk
           rumah tangga air, sambungan baru (meter dipasang milik perusahaan, sebagian pipa sambung dibayar pelanggan), prabayar air, pool layanan.
Aliran antar-engine: (1) PENJUALAN INTERNAL: gas dan air olahan dipasok E3 ke jaringan ritel E10 lewat kanal 'distribusi ritel sendiri'
(PORSI_INTERNAL = 1 dari rumus lapis khusus) pada harga = HPP per unit E3; E10 mencatat biaya pasokan VOL_DISTRIBUSI x BIAYA_PASOKAN_UNIT
(rumus lapis khusus = penjualan internal E3 / volume masuk jaringan), dieliminasi sekali di laporan; (2) biaya bersama lapis umum dibagi
PORSI_BERSAMA 55% pengolahan, 45% jaringan ritel; (3) kanal dipakai bersama: kelima kanal terdaftar di lapis umum dan kedua engine, kanal milik
engine lain dikosongkan (cek lapis khusus CEK_KEPEMILIKAN_KANAL).
Lapis umum berangkat dari masukan OPS-40 (seperti OPS-69): baris tanpa kanal disalin, sisanya ditulis ulang sesuai skala.
Isian ditulis pada lapis paling khusus (diperiksa di bawah). Paket ini TIDAK punya kunci hitung tangan. Pakai: python3 -I tulis_masukan.py
"""
import csv, os
from fractions import Fraction as F

B = '/home/claude/backtest'
SUMBER = B + '/OPS-40/masukan'
OUT = B + '/OPS-78'
MAS = OUT + '/masukan'
os.makedirs(MAS, exist_ok=True)
T = ['2027-01', '2027-02', '2027-03']
K3, E3, E10 = 'L3.OPS78.', 'L2.E3.', 'L2.E10.'
M9, J = 1000000000, 1000000

# ------------------------------------------------------------------ anggota
GAS, AIR, TV, TK, ST, TL = ('gas bumi olahan', 'air bersih olahan', 'jasa transmisi gas per volume', 'jasa transmisi gas kapasitas dipesan',
                            'jasa sewa tangki', 'jasa lewat terminal')
P3 = [GAS, AIR, TV, TK, ST, TL]
RG, RA, INT, PT, PN = 'ritel gas', 'ritel air', 'distribusi ritel sendiri', 'pengguna transmisi pihak ketiga', 'penyewa terminal pihak ketiga'
C = [RG, RA, INT, PT, PN]                                   # kanal bersama: daftar sama di lapis umum dan kedua engine
TERIMA, OLAH, TRANS, TERM = 'penerimaan', 'pengolahan', 'transmisi', 'terminal'
S3 = [TERIMA, OLAH, TRANS, TERM]                            # hulu ke hilir
IKUT = 'produk ikutan olah tidak dipakai'
GP, AB, KIM, MPM = 'gas dari pemasok', 'air baku', 'bahan kimia olah', 'material pipa dan meter'
M3 = [GP, AB, KIM, MPM]
LI, BBK = 'listrik instalasi', 'bahan bakar kompresor'
KEM = 'kemasan tidak dipakai'
G3 = ['upah tidak langsung instalasi', 'gaji staf instalasi', 'penyusutan instalasi dan jaringan', 'listrik instalasi', 'air instalasi',
      'pemeliharaan mesin instalasi', 'pemeliharaan bangunan instalasi', 'rumah tangga instalasi', 'mutu dan laboratorium', 'asuransi instalasi']   # urutan SUSUN_g E3
RTG, KIG, RTA, NIA = 'rumah tangga gas', 'komersial dan industri gas', 'rumah tangga air', 'niaga dan industri air'
O10 = [RTG, KIG, RTA, NIA]
KANAL_O = {RTG: RG, KIG: RG, RTA: RA, NIA: RA}
BD, BP_ = 'blok dasar', 'blok progresif'
MTR, PIPA = 'meter pelanggan', 'pipa sambung pelanggan'
JG, JA = 'jaringan gas', 'jaringan air'
SEG_O = {RTG: JG, KIG: JG, RTA: JA, NIA: JA}
PJ, BM = 'pemeliharaan jaringan distribusi', 'baca meter dan tagih'
FT = 'fase teknologi tidak dipakai'
G10 = ['biaya SDM operasi layanan', 'upah tidak langsung layanan', 'gaji staf layanan', 'penyusutan fasilitas layanan', 'pusat data tagihan',
       'keamanan jaringan', 'pemeliharaan jaringan distribusi umum', 'asuransi jaringan']                                      # urutan SUSUN_g E10
GANTI = {'bangunan gudang berpendingin': 'instalasi pengolahan gas dan air', 'mesin pendingin': 'pipa transmisi dan jaringan distribusi',
         'rak dan pendingin baru': 'perluasan jaringan pipa', 'forklift sewa': 'tangki terminal sewaan'}


def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)


def num(v):
    v = F(v) if not isinstance(v, F) else v
    if v.denominator == 1: return str(v.numerator)
    return f"{float(v):.12f}".rstrip('0').rstrip('.')


def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())


rd = lambda f: list(csv.DictReader(open(f, encoding='utf-8')))
ang40 = rd(SUMBER + '/anggota.csv'); is40 = rd(SUMBER + '/isian.csv')

W(MAS + '/periode.csv', ['periode', 'hari_kalender', 'status'], [[t, d, 'BP'] for t, d in zip(T, (31, 28, 31))])
BASIS3 = {TERIMA: 'BULANAN', OLAH: 'BULANAN', TRANS: 'BULANAN', TERM: 'JAM'}
ang = [['c', 'L1', c, ''] for c in C]
ang += [['p', 'E3', p, ''] for p in P3] + [['c', 'E3', c, ''] for c in C] + [['s', 'E3', s, f'L2.E3.BASIS_UPAH={BASIS3[s]}'] for s in S3]
ang += [['b', 'E3', IKUT, '']] + [['m', 'E3', m, ''] for m in M3] + [['j', 'E3', j, ''] for j in (LI, BBK)] + [['q', 'E3', KEM, '']]
ang += [['g', 'E3', g, ''] for g in G3]
ang += [['o', 'E10', o, ''] for o in O10] + [['c', 'E10', c, ''] for c in C] + [['t', 'E10', t, ''] for t in (BD, BP_)]
ang += [['v', 'E10', v, ''] for v in (MTR, PIPA)] + [['w', 'E10', w, ''] for w in (JG, JA)] + [['y', 'E10', y, ''] for y in (PJ, BM)]
ang += [['h', 'E10', FT, '']] + [['g', 'E10', g, ''] for g in G10]
for a in ang40:                                                           # dimensi lapis umum dari OPS-40, aset dan sewa dinamai ulang
    if a['lingkup'] != 'L1' or a['dimensi'] == 'c': continue
    ang.append([a['dimensi'], a['lingkup'], GANTI.get(a['anggota'], a['anggota']), a['atribut']])
W(MAS + '/anggota.csv', ['dimensi', 'lingkup', 'anggota', 'atribut'], ang)

# ------------------------------------------------------------------ isian
IS = []
def add(id_, idx, per, v): IS.append([id_, idx, per, v if isinstance(v, str) else num(v)])
def addb(id_, idx, vs):                         # isian per bulan; sama semua bulan -> '*'; None dilewati
    if not isinstance(vs, (list, tuple)): vs = [vs] * 3
    if len(set(vs)) == 1:
        if vs[0] is not None: add(id_, idx, '*', vs[0])
    else:
        for t, v in zip(T, vs):
            if v is not None: add(id_, idx, t, v)

# ---- lapis umum: salin OPS-40 kecuali baris yang ditulis ulang
TULIS_ULANG = ('L1.8.', 'L1.14.', 'L1.11.', 'L1.12.', 'L1.13.PORSI_KENA_PPN', 'L1.13.PORSI_PPN_MASUKAN', 'L1.13.PPH25', 'L1.13.DIVIDEN', 'L1.13.BAYAR_PPH29',
               'L1.13.KOREKSI', 'L1.13.PAJAK_TANGGUHAN_SALDO', 'L1.9.HC_DASAR', 'L1.9.GAJI_POKOK', 'L1.9.TUNJANGAN', 'L1.9.TARIF_JAM_HARIAN', 'L1.9.IMBALAN_KERJA',
               'L1.9.BAYAR_PESANGON', 'L1.9.UKUR_ULANG', 'L1.10.', 'L1.18.BIAYA_BERSAMA', 'L1.15.LAIN_LAIN', 'L1.15.PDPT_BUNGA')
for r in is40:
    if not r['id'].startswith('L1.') or r['id'].startswith(TULIS_ULANG): continue
    add(r['id'], r['indeks'], r['periode'], r['nilai'])
for r in is40:                                                            # sewa dan aset: hanya baris tanpa angka skala yang disalin, nama diganti
    if r['id'] in ('L1.12.HARI_AKRUAL', 'L1.12.MASA_MANFAAT', 'L1.12.TUJUAN_SEWA', 'L1.12.DISKONTO'):
        idx = r['indeks']
        for a, b in GANTI.items(): idx = idx.replace('=' + a, '=' + b)
        add(r['id'], idx, r['periode'], r['nilai'])
add('L1.1.KURS', '', '*', 16200)
SDM = {'LANGSUNG': (240, 6500000, 1200000), 'TIDAK_LANGSUNG': (60, 6000000, 1000000), 'STAF_PABRIK': (40, 12000000, 2500000), 'JUAL': (45, 9000000, 2000000),
       'UMUM': (70, 13000000, 3000000)}
for k, (hc, gp, tj) in SDM.items():
    add('L1.9.HC_DASAR', ix(k=k), '*', hc); add('L1.9.GAJI_POKOK', ix(k=k), '*', gp); add('L1.9.TUNJANGAN', ix(k=k), '*', tj)
add('L1.9.TARIF_JAM_HARIAN', '', '*', 28000)
for t in T: add('L1.9.IMBALAN_KERJA', '', t, 55 * J)
add('L1.9.BAYAR_PESANGON', '', '2027-02', 80 * J); add('L1.9.UKUR_ULANG', '', '2027-03', 30 * J)
D = 'd=keuangan dan umum'
for g, v in (('SEWA_KANTOR', 60 * J), ('UTIL_KANTOR', 25 * J), ('PROFESIONAL', 150 * J), ('ATK', 10 * J), ('TI', 90 * J), ('KOMUNIKASI', 30 * J),
             ('PERJALANAN', 40 * J), ('IZIN', 75 * J), ('ASURANSI', 20 * J), ('BANK', 8 * J)):
    add(f'L1.10.{g}_DASAR', D, '*', v)
for t in T: add('L1.18.BIAYA_BERSAMA', '', t, 350 * J)
add('L1.12.PROVISI_BEBAN', '', '2027-02', 200 * J); add('L1.12.PROVISI_PAKAI', '', '2027-03', 60 * J)   # klaim kerusakan jalan akibat galian pipa
add('L1.15.LAIN_LAIN', '', '2027-03', 30 * J)
for t in T: add('L1.15.PDPT_BUNGA', '', t, 40 * J)
addb('L1.8.PROMOSI_DASAR', '', (300 * J, 250 * J, 350 * J))            # kampanye sambungan baru dan keselamatan gas
for c, ck, dso, ppn in ((RG, 0.015, 25, 0), (RA, 0.03, 30, 0), (PT, 0.005, 30, 1), (PN, 0.005, 30, 1)):
    add('L1.14.CKPN_PCT', ix(c=c), '*', ck); add('L1.14.DSO', ix(c=c), '*', dso); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', ppn)
add('L1.13.PORSI_PPN_MASUKAN', '', '*', 0.2)
add('L1.14.DPO_BAHAN', '', '*', 30); add('L1.14.DPO_LAIN', '', '*', 30)
ASET = {  # tujuan, umur, nilai sisa, tgl, harga awal, akum awal
    'instalasi pengolahan gas dan air': ('PABRIK', 240, 12 * M9, '2018-01', 260 * M9, 95 * M9),
    'pipa transmisi dan jaringan distribusi': ('PABRIK', 360, 20 * M9, '2016-07', 430 * M9, 125 * M9),
    'perluasan jaringan pipa': ('PABRIK', 360, 1 * M9, None, None, None),
    'kendaraan operasional': ('JUAL', 96, 300 * J, '2022-01', 3600 * J, 2200 * J),
    'peralatan kantor': ('UMUM', 48, None, '2025-01', 2400 * J, 1200 * J)}
for a, (tj, um, ns, tg, ha, ak) in ASET.items():
    add('L1.11.TUJUAN', ix(a=a), '*', tj); add('L1.11.UMUR', ix(a=a), '*', um)
    if ns: add('L1.11.NILAI_SISA', ix(a=a), '*', ns)
    if tg: add('L1.11.TGL', ix(a=a), '*', tg); add('L1.11.HARGA_AWAL', ix(a=a), '*', ha); add('L1.11.AKUM_AWAL', ix(a=a), '*', ak)
add('L1.11.CAPEX', ix(a='perluasan jaringan pipa'), '2027-01', 6 * M9); add('L1.11.CAPEX', ix(a='perluasan jaringan pipa'), '2027-02', 4 * M9)
add('L1.11.BULAN_SIAP', ix(a='perluasan jaringan pipa'), '*', '2027-03')
add('L1.11.BULAN_LEPAS', ix(a='kendaraan operasional'), '*', '2027-03'); add('L1.11.HASIL_JUAL', ix(a='kendaraan operasional'), '2027-03', 1500 * J)
add('L1.12.PREPAID_BAYAR', '', '2027-01', 1800 * J)                    # premi asuransi instalasi dan jaringan setahun
add('L1.12.MULAI_SEWA', ix(l='tangki terminal sewaan'), '*', '2027-02'); add('L1.12.MASA_SEWA', ix(l='tangki terminal sewaan'), '*', 60)
for t in ('2027-02', '2027-03'): add('L1.12.BAYAR_SEWA', ix(l='tangki terminal sewaan'), t, 250 * J)
for f, jn, bg in (('kredit investasi', 'BERJANGKA', 0.095), ('rekening koran', 'REVOLVER', 0.11)):
    add('L1.12.JENIS', ix(f=f), '*', jn); add('L1.12.BUNGA_PCT', ix(f=f), '*', bg)
for t in T: add('L1.12.ANGSURAN', ix(f='kredit investasi'), t, 2 * M9)
add('L1.12.PLAFON', ix(f='rekening koran'), '*', 30 * M9); add('L1.12.KAS_MIN', '', '*', 10 * M9)
for t in T: add('L1.13.PPH25', '', t, 1900 * J); add('L1.13.KOREKSI', '', t, 120 * J)
for t, v in zip(T, (1300 * J, 1340 * J, 1380 * J)): add('L1.13.PAJAK_TANGGUHAN_SALDO', '', t, v)
add('L1.13.BAYAR_PPH29', '', '2027-03', 3 * M9); add('L1.13.DIVIDEN', '', '2027-03', 15 * M9)

# ================================================================== ENGINE E3 (instalasi pengolahan, transmisi, terminal) - lapis khusus lebih dahulu
# Volume: pasok gas dan air ke jaringan ritel sendiri = volume masuk jaringan E10 (CEK_VOL_ENGINE). Februari: pengguna transmisi pihak ketiga
# memangkas nominasi selama perawatan sumur hulu -> utilisasi transmisi (tahap penentu) di bawah normal, kapasitas menganggur.
PASOK_GAS = (3150000, 2985000, 3220000)                                 # m3 gas masuk jaringan ritel
PASOK_AIR = (3270000, 3200000, 3420000)                                 # m3 air masuk jaringan ritel
addb(K3 + 'PASOK_RITEL_GAS', '', PASOK_GAS); addb(K3 + 'PASOK_RITEL_AIR', '', PASOK_AIR)
addb(K3 + 'VOL_TRANSMISI', ix(p=TV), (8200000, 4600000, 8600000)); add(K3 + 'VOL_TRANSMISI', ix(p=TK), '*', 10000000)   # m3; kapasitas dipesan per bulan
add(K3 + 'TARIF_TRANSMISI', ix(p=TV), '*', 430); add(K3 + 'TARIF_TRANSMISI', ix(p=TK), '*', 110)
add(K3 + 'VOL_TERMINAL', ix(p=ST), '*', 42000); addb(K3 + 'VOL_TERMINAL', ix(p=TL), (155000, 120000, 170000))         # m3 tangki disewa; m3 lewat
add(K3 + 'TARIF_TERMINAL', ix(p=ST), '*', 92000); add(K3 + 'TARIF_TERMINAL', ix(p=TL), '*', 14500)
add(K3 + 'DISKON_PCT_E3', ix(p=TV, c=PT), '*', 0.02)                    # potongan volume pengirim jangka panjang
add(K3 + 'KLAIM_PCT_E3', ix(p=TL, c=PN), '*', 0.004)                    # klaim susut produk penyewa
add(K3 + 'RETUR_PCT_E3', ix(p=ST, c=PN), '*', 0.003)                    # pengembalian sewa atas tangki tidak siap
REND = {GAS: (0.998, 0.99, 0.996, None), AIR: (0.99, 0.96, 0.985, None)}   # None = tidak diisi (kosong = rendemen penuh, BP-SKEMA §14)
for p in P3:
    for s, r in zip(S3, REND.get(p, (None,) * 4)):
        if r is not None: add(K3 + 'REND_PCT_E3', ix(p=p, s=s), '*', r)
# rute (BP-SKEMA §14): produk hanya melewati tahap yang punya jam di bawah; tahap lain ditandai TIDAK_LEWAT di sel engine (tanpa baris L3).
# Dulu (Des 2026) rendemen 100% diisi untuk tahap yang tidak dilalui supaya INPUT_STASIUN tidak bagi nol; dicabut.
RUTE = {GAS: (TERIMA, OLAH, TRANS), AIR: (TERIMA, OLAH, TRANS), TV: (TRANS,), TK: (), ST: (TERM,), TL: (TERM,)}   # TK: kapasitas dipesan, tanpa arus fisik
JM = {(GAS, TERIMA): 0.00009, (GAS, OLAH): 0.00012, (GAS, TRANS): 0.000068, (AIR, TERIMA): 0.00008, (AIR, OLAH): 0.00012, (AIR, TRANS): 0.00006,
      (TV, TRANS): 0.000068, (ST, TERM): 0.003, (TL, TERM): 0.0012}
for (p, s), v in JM.items(): add(K3 + 'JAM_MESIN_UNIT_E3', ix(p=p, s=s), '*', v)
JO = {(GAS, TERIMA): 0.00004, (GAS, OLAH): 0.00006, (GAS, TRANS): 0.00002, (AIR, TERIMA): 0.00004, (AIR, OLAH): 0.00008, (AIR, TRANS): 0.00003,
      (TV, TRANS): 0.000015, (ST, TERM): 0.004, (TL, TERM): 0.008}
for (p, s), v in JO.items(): add(K3 + 'JAM_ORANG_UNIT_E3', ix(p=p, s=s), '*', v)
for s, (li, kj, js, sh, he, op) in {TERIMA: (2, 30000, 8, 3, 0.03, 4), OLAH: (2, 30000, 8, 3, 0.04, 8), TRANS: (2, 30000, 8, 3, 0.02, 4),
                                    TERM: (1, 60000, 8, 3, 0.05, 6)}.items():
    add(K3 + 'LINI_E3', ix(s=s), '*', li); add(K3 + 'KAP_JAM_E3', ix(s=s), '*', kj); add(K3 + 'JAM_SHIFT_E3', ix(s=s), '*', js)
    add(K3 + 'SHIFT_E3', ix(s=s), '*', sh); add(K3 + 'HENTI_PCT_E3', ix(s=s), '*', he); add(K3 + 'ORANG_PER_LINI_E3', ix(s=s), '*', op)
    add(K3 + 'BASIS_UPAH_E3', ix(s=s), '*', BASIS3[s])
add(K3 + 'HC_HARIAN_E3', '', '*', 20)
for k, v in (('LISTRIK', 420 * J), ('AIR', 60 * J), ('PEML_MESIN', 650 * J), ('PEML_BANG', 180 * J), ('RT_PABRIK', 120 * J), ('MUTU', 210 * J),
             ('ASURANSI_PABRIK', 260 * J)):
    add(K3 + f'POOL_{k}_DASAR_E3', '', '*', v)
for g, v in {'upah tidak langsung instalasi': 0.15, 'listrik instalasi': 0.5, 'air instalasi': 0.4, 'pemeliharaan mesin instalasi': 0.35,
             'mutu dan laboratorium': 0.3}.items():
    add(K3 + 'POOL_VAR_PCT_E3', ix(g=g), '*', v)
add(K3 + 'KAP_NORMAL_E3', '', '*', 0.8)
for p, v in {GAS: 3500, AIR: 9000, TV: 2500, TK: 500, ST: 12000, TL: 3000}.items(): add(K3 + 'LUAS_PRODUK_E3', ix(p=p), '*', v)
add(K3 + 'RESEP_MASUK_E3', ix(p=GAS, m=GP), '*', 1); add(K3 + 'RESEP_MASUK_E3', ix(p=AIR, m=AB), '*', 1)
add(K3 + 'RESEP_MASUK_E3', ix(p=AIR, m=KIM), '*', 0.032)              # koagulan dan kaporit per m3 air baku
add(K3 + 'RESEP_KELUAR_E3', ix(p=GAS, m=KIM), '*', 0.0004)            # odoran per m3 gas olahan
add(K3 + 'REWORK_PCT_E3', ix(p=AIR), '*', 0.03)                         # air cucian filter diolah ulang
add(K3 + 'SELISIH_PAKAI_E3', ix(m=KIM), '*', 0.02)
add(K3 + 'HARGA_USD_E3', ix(m=GP), '*', 0.24); add(K3 + 'HARGA_LOKAL_E3', ix(m=AB), '*', 150)
add(K3 + 'HARGA_LOKAL_E3', ix(m=KIM), '*', 9500); add(K3 + 'HARGA_LOKAL_E3', ix(m=MPM), '*', 420000)
add(K3 + 'REFAKSI_PCT_E3', ix(m=GP), '*', 0.005)                        # koreksi nilai kalor gas
add(K3 + 'DIO_BAHAN_E3', ix(m=KIM), '*', 20)
for p in P3: add(K3 + 'DIO_JADI_E3', ix(p=p), '*', 0)
add(K3 + 'HARI_WIP_E3', ix(p=AIR), '*', 0.5); add(K3 + 'HARI_WIP_E3', ix(p=GAS), '*', 0.2)
ENERGI = {(GAS, OLAH, LI): 0.012, (GAS, TRANS, BBK): 0.0015, (AIR, TERIMA, LI): 0.08, (AIR, OLAH, LI): 0.22, (AIR, TRANS, LI): 0.18,
          (TV, TRANS, BBK): 0.0015, (TL, TERM, LI): 0.6, (ST, TERM, LI): 0.4}
for (p, s, j), v in ENERGI.items(): add(K3 + 'ENERGI_UNIT_E3', ix(p=p, s=s, j=j), '*', v)
add(K3 + 'HARGA_ENERGI_E3', ix(j=LI), '*', 1450); add(K3 + 'HARGA_ENERGI_E3', ix(j=BBK), '*', 12500)
add(K3 + 'CAPEX_ASET_LAIN_E3', '', '2027-02', 2500 * J)                  # penggantian pipa intake air baku dan katup transmisi
add(K3 + 'DEPLESI_ASET_LAIN_E3', '', '*', 150 * J)
add(K3 + 'BEBAN_PROVISI_E3', '', '2027-02', 400 * J)                     # tambahan kewajiban pembongkaran pipa lama
add(K3 + 'AKRESI_LAIN_E3', '', '*', 45 * J); add(K3 + 'REALISASI_PROVISI_E3', '', '2027-03', 300 * J)
add(K3 + 'HARI_BAYAR_ROYALTI_E3', '', '*', 30)
add(K3 + 'TARIF_RETRIBUSI', '', '*', 110)                               # Rp per m3 air baku diambil
add(K3 + 'VOL_MIN_KONTRAK', ix(m=GP), '*', 3200000); add(K3 + 'PORSI_TEBUS', ix(m=GP), '*', 0.7)   # ambil-atau-bayar gas (memo)
add(K3 + 'VOL_MIN_KONTRAK', ix(m=AB), '*', 3300000); add(K3 + 'PORSI_TEBUS', ix(m=AB), '*', 0)
add(K3 + 'PORSI_BERSAMA_E3', '', '*', 0.55)
# engine E3: hanya sel tanpa pengisi lapis khusus
add(E3 + 'SHIFT_CADANGAN', ix(s=TERM), '*', 1); add(E3 + 'BIAYA_SHIFT_DASAR', ix(s=TERM), '*', 45 * J)
add(E3 + 'DIO_IKUTAN', ix(b=IKUT), '*', 0)
# anggota ikutan dari registry 'tidak dipakai': dulu diakali endapan lumpur 0,2% (KOEF_IKUTAN air, pengolahan) karena HARGA_RATA_IKUTAN tanpa penjaga 0/0;
# penjaga kini terpasang (BP-SKEMA §13), endapan dicabut (Des 2026).
for p in P3:
    for s in S3:
        if s not in RUTE[p]: add(E3 + 'TIDAK_LEWAT', ix(p=p, s=s), '*', 'YA')
for g, v in {'LISTRIK': 60000, 'AIR': 8000, 'PEML_MESIN': 45000}.items(): add(E3 + f'POOL_{g}_TARIF', '', '*', v)   # per jam mesin

# ================================================================== ENGINE E10 (jaringan ritel gas dan air) - lapis khusus lebih dahulu
PEL0 = {RTG: 45000, KIG: 600, RTA: 120000, NIA: 6000}
ARPU = {RTG: 15000, KIG: 250000, RTA: 10000, NIA: 40000}               # abonemen per bulan
VOLP = {RTG: (15, 14, 15), KIG: (4000, 3800, 4100), RTA: (18, 17.5, 18.5), NIA: (60, 58, 62)}   # m3 per pelanggan
BLOK = {RTG: (10, 4500, 6000), KIG: (1000, 6500, 7200), RTA: (10, 2500, 4000), NIA: (10, 7000, 9500)}   # batas blok dasar, tarif dasar, progresif
for o in O10:
    c = KANAL_O[o]
    addb(K3 + 'PEL_BARU_E10', ix(o=o, c=c), {RTG: (600, 550, 700), KIG: (5, 4, 8), RTA: (1500, 1300, 1700), NIA: (40, 35, 45)}[o])
    add(K3 + 'CHURN_PCT_E10', ix(o=o), '*', {RTG: 0.003, KIG: 0.004, RTA: 0.004, NIA: 0.003}[o])
    add(K3 + 'PORSI_AKTIF_BARU_E10', ix(o=o), '*', 0.5)
    addb(K3 + 'ARPU_E10', ix(o=o, c=c), (ARPU[o], ARPU[o], ARPU[o]) if o != RTA else (10000, 10000, 11000))   # penyesuaian beban tetap air Maret
    addb(K3 + 'VOL_PEL_E10', ix(o=o, c=c), VOLP[o])
    bb, td, tp = BLOK[o]
    add(K3 + 'BATAS_BAWAH_E10', ix(o=o, t=BD), '*', 0); add(K3 + 'BATAS_ATAS_E10', ix(o=o, t=BD), '*', bb); add(K3 + 'BATAS_BAWAH_E10', ix(o=o, t=BP_), '*', bb)
    add(K3 + 'TARIF_JENJANG_E10', ix(o=o, t=BD), '*', td); add(K3 + 'TARIF_JENJANG_E10', ix(o=o, t=BP_), '*', tp)
    add(K3 + 'MUATAN_PEL_E10', ix(o=o), '*', VOLP[o][0]); add(K3 + 'PORSI_SEGMEN_E10', ix(o=o, w=SEG_O[o]), '*', 1)
    add(K3 + 'PERANGKAT_BARU_E10', ix(o=o, v=MTR), '*', 1); add(K3 + 'PERANGKAT_BARU_E10', ix(o=o, v=PIPA), '*', 1)
    add(K3 + 'UMUR_PELANGGAN_E10', ix(o=o), '*', {RTG: 120, KIG: 96, RTA: 144, NIA: 120}[o])
    add(K3 + 'BIAYA_AKTIVASI_E10', ix(o=o, c=c), '*', {RTG: 500000, KIG: 5000000, RTA: 300000, NIA: 1000000}[o])
    add(K3 + 'HARI_BELUM_TAGIH_E10', ix(o=o), '*', 15)
    add(K3 + 'PAKAI_BIAYA_E10', ix(o=o, y=PJ), '*', VOLP[o][0]); add(K3 + 'PAKAI_BIAYA_E10', ix(o=o, y=BM), '*', 1)
add(K3 + 'KOMPENSASI_UNIT_E10', ix(o=RTA, c=RA), '*', 450)              # kompensasi tarif rumah tangga air di bawah biaya
add(K3 + 'DISKON_PCT_E10', ix(o=KIG, c=RG), '*', 0.015)                 # potongan kontrak volume industri
add(K3 + 'PORSI_DIJUAL_E10', ix(v=MTR), '*', 0); add(K3 + 'PORSI_DIJUAL_E10', ix(v=PIPA), '*', 0.4)   # meter milik perusahaan; 40% pipa sambung dibeli pelanggan
add(K3 + 'PORSI_PRABAYAR_E10', ix(o=RTA), '*', 0.25); add(K3 + 'HARI_MUKA_E10', ix(o=RTA), '*', 20); add(K3 + 'PORSI_KEDALUWARSA_E10', ix(o=RTA), '*', 0.002)
add(K3 + 'HARGA_USD_E10', ix(v=MTR), '*', 42); addb(K3 + 'HARGA_LOKAL_E10', ix(v=PIPA), (380000, 380000, 395000))
add(K3 + 'DIO_PERANGKAT_E10', ix(v=MTR), '*', 30); add(K3 + 'DIO_PERANGKAT_E10', ix(v=PIPA), '*', 45)
add(K3 + 'HARGA_PASANG_E10', ix(v=MTR), '*', 950000); add(K3 + 'HARGA_PASANG_E10', ix(v=PIPA), '*', 1650000)
add(K3 + 'UMUR_PERANGKAT_E10', ix(v=MTR), '*', 120); add(K3 + 'UMUR_PERANGKAT_E10', ix(v=PIPA), '*', 240)
add(K3 + 'HARGA_BIAYA_E10', ix(y=PJ), '*', 95); add(K3 + 'HARGA_BIAYA_E10', ix(y=BM), '*', 4500)
addb(K3 + 'VOL_DISTRIBUSI_E10', '', [g + a for g, a in zip(PASOK_GAS, PASOK_AIR)])
addb(K3 + 'KAP_JARINGAN_E10', ix(w=JG), (3500000, 3500000, 4400000)); addb(K3 + 'KAP_JARINGAN_E10', ix(w=JA), (2900000, 2900000, 3600000))  # jaringan baru Maret
for k, v in (('PUSAT_DATA', 380 * J), ('KEAMANAN', 120 * J), ('PEML_PLATFORM', 520 * J), ('ASURANSI', 140 * J)): add(K3 + f'POOL_{k}_DASAR_E10', '', '*', v)
for g, v in {'pusat data tagihan': 0.3, 'pemeliharaan jaringan distribusi umum': 0.4, 'upah tidak langsung layanan': 0.1}.items():
    add(K3 + 'POOL_VAR_PCT_E10', ix(g=g), '*', v)
add(K3 + 'KAP_NORMAL_E10', '', '*', 0.8)
for o, (jo, jm, lu) in {RTG: (5200, 2600, 1200), KIG: (1800, 900, 400), RTA: (9000, 5200, 2600), NIA: (1500, 800, 300)}.items():
    add(K3 + 'JAM_ORANG_PLAN_E10', ix(o=o), '*', jo); add(K3 + 'JAM_MESIN_PLAN_E10', ix(o=o), '*', jm); add(K3 + 'LUAS_PLAN_E10', ix(o=o), '*', lu)
add(K3 + 'PORSI_BERSAMA_E10', '', '*', 0.45)
# engine E10: hanya sel tanpa pengisi lapis khusus
for o in O10:
    c = KANAL_O[o]
    add(E10 + 'BAYAR_PERANGKAT', ix(o=o, v=PIPA), '*', {RTG: 800000, KIG: 6000000, RTA: 400000, NIA: 1200000}[o])
    add(E10 + 'SSP_BERULANG', ix(o=o), '*', 12 * ARPU[o]); add(E10 + 'KOMITMEN_KONTRAK', ix(o=o), '*', 12 * ARPU[o])   # kontrak sambung minimum 12 bulan
    add(E10 + 'TIKET_PER_PEL', ix(o=o), '*', {RTG: 0.02, KIG: 0.05, RTA: 0.03, NIA: 0.03}[o])
    add(E10 + 'BIAYA_TIKET', ix(o=o), '*', {RTG: 30000, KIG: 120000, RTA: 25000, NIA: 40000}[o])
    add(E10 + 'KOMISI_UNIT', ix(o=o, c=c), '*', {RTG: 50000, KIG: 1500000, RTA: 30000, NIA: 150000}[o])   # insentif kontraktor sambungan
add(E10 + 'SSP_PERANGKAT', ix(v=MTR), '*', 950000); add(E10 + 'SSP_PERANGKAT', ix(v=PIPA), '*', 1700000)
add(E10 + 'GARANSI_PCT', ix(o=KIG), '*', 0.02); add(E10 + 'GARANSI_PCT', ix(o=RTG), '*', 0.01); add(E10 + 'PORSI_SELESAI_GARANSI', '', '*', 0.2)
add(E10 + 'MENIT_HENTI', ix(o=KIG), '2027-02', 300); add(E10 + 'MENIT_TARGET', ix(o=KIG), '*', 120); add(E10 + 'TARIF_KREDIT', ix(o=KIG), '*', 1500)
add(E10 + 'PUNGUTAN_PCT', ix(c=RG), '*', 0.003); add(E10 + 'HARI_BAYAR_PUNGUTAN', '', '*', 30)        # iuran badan pengatur atas niaga gas
add(E10 + 'JAM_OPERASI', '', '*', 17500); add(E10 + 'JAM_PRODUKTIF', '', '*', 160)
add(E10 + 'UMUR_MANFAAT', '', '*', 60)                                                                 # sistem tagihan dan baca meter
add(E10 + 'POOL_PUSAT_DATA_TARIF', '', '*', 25000); add(E10 + 'POOL_PEML_PLATFORM_TARIF', '', '*', 900)  # per jam server; per pelanggan ditagih
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ------------------------------------------------------------------ saldo awal dan neraca saldo pembuka 31 Des 2026
SA = []
def sa(id_, idx, v): SA.append([id_, idx, num(v)])
sa('L1.15.KAS', '', 32 * M9)
PIUT = {RG: (19 * M9, 0.015), RA: (11 * M9, 0.03), PT: (4400 * J, 0.005), PN: (5800 * J, 0.005)}
for c, (p, ck) in PIUT.items(): sa('L1.14.PIUTANG', ix(c=c), p); sa('L1.14.CKPN_SALDO', ix(c=c), F(p) * F(str(ck)))
STOK3 = {GP: (0, 0), AB: (0, 0), KIM: (70000, 70000 * 9500), MPM: (900, 900 * 420000)}
for m, (u, v) in STOK3.items(): sa(E3 + 'STOK_UNIT', ix(m=m), u); sa(E3 + 'SALDO_BAHAN', ix(m=m), v)
for p in P3: sa(E3 + 'STOK_JADI_UNIT', ix(p=p), 0); sa(E3 + 'SALDO_JADI', ix(p=p), 0); sa(E3 + 'SALDO_WIP', ix(p=p), {GAS: 85 * J, AIR: 95 * J}.get(p, 0))
sa(E3 + 'STOK_IKUTAN_UNIT', ix(b=IKUT), 0); sa(E3 + 'SALDO_IKUTAN', ix(b=IKUT), 0)
sa(E3 + 'SALDO_ASET_LAIN', '', 36 * M9); sa(E3 + 'SALDO_PROVISI_LAIN', '', 6 * M9); sa(E3 + 'SALDO_UTANG_ROYALTI', '', 380 * J)
for o in O10:
    c = KANAL_O[o]
    sa(E10 + 'PEL_AKHIR', ix(o=o, c=c), PEL0[o]); sa(E10 + 'ARPU_BP', ix(o=o, c=c), ARPU[o])
sa(E10 + 'ASET_BUNDEL', ix(o=KIG, c=RG), 150 * J); sa(E10 + 'ASET_BUNDEL', ix(o=RTG, c=RG), 90 * J)
for o, v in {RTG: 2700 * J, KIG: 300 * J, RTA: 4300 * J, NIA: 480 * J}.items(): sa(E10 + 'SALDO_AKTIVASI', ix(o=o, c=KANAL_O[o]), v)
sa(E10 + 'SALDO_MUKA', ix(o=RTA, c=RA), 380 * J)
for o, v in {RTG: 1900 * J, KIG: 7500 * J, RTA: 3300 * J, NIA: 1500 * J}.items(): sa(E10 + 'ASET_BELUM_TAGIH', ix(o=o, c=KANAL_O[o]), v)
for o, v in {RTG: 260 * J, KIG: 700 * J, RTA: 410 * J, NIA: 60 * J}.items(): sa(E10 + 'ASET_KOMISI', ix(o=o, c=KANAL_O[o]), v)
sa(E10 + 'SALDO_PUNGUTAN', '', 60 * J)
sa(E10 + 'STOK_UNIT', ix(v=MTR), 2200); sa(E10 + 'SALDO_PERANGKAT', ix(v=MTR), 2200 * 680000)
sa(E10 + 'STOK_UNIT', ix(v=PIPA), 1300); sa(E10 + 'SALDO_PERANGKAT', ix(v=PIPA), 1300 * 380000)
sa(E10 + 'ASET_PERANGKAT', ix(v=MTR), 95 * M9); sa(E10 + 'ASET_PERANGKAT', ix(v=PIPA), 140 * M9)
sa(E10 + 'ASET_PL_SIAP', '', 4800 * J); sa(E10 + 'ASET_PL_DEV', '', 0)
sa(E10 + 'SALDO_GARANSI', '', 45 * J); sa(E10 + 'PROVISI_RUGI', '', 0)
for a, (tj, um, ns, tg, ha, akm) in ASET.items():
    sa('L1.11.HARGA', ix(a=a), ha or 0); sa('L1.11.AKUM', ix(a=a), akm or 0); sa('L1.11.ADP', ix(a=a), 0)
sa('L1.12.PINJAMAN', ix(f='kredit investasi'), 180 * M9); sa('L1.12.PINJAMAN', ix(f='rekening koran'), 0)
sa('L1.12.ROU', ix(l='tangki terminal sewaan'), 0); sa('L1.12.LIAB_SEWA', ix(l='tangki terminal sewaan'), 0)
sa('L1.12.PREPAID_SALDO', '', 400 * J); sa('L1.12.AKRUAL', '', 2600 * J); sa('L1.12.PROVISI', '', 350 * J)
sa('L1.14.UTANG_BAHAN', '', 13 * M9); sa('L1.14.UTANG_LAIN', '', 3600 * J)
for k, (hc, gp, tj) in SDM.items():
    du = gp + tj
    sa('L1.9.UTANG_GAJI', ix(k=k), round(hc * du * F(4, 31))); sa('L1.9.UTANG_BPJS', ix(k=k), round(hc * du * F(11, 100) * F(12, 31)))
    sa('L1.9.UTANG_THR', ix(k=k), round(hc * du * F(9, 12))); sa('L1.9.UTANG_BONUS', ix(k=k), 0)
sa('L1.9.LIAB_IMBALAN', '', 9 * M9)
sa('L1.13.SALDO_PPN', '', 900 * J); sa('L1.13.UTANG_PPH', '', 3 * M9); sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', 1250 * J)
sa('L1.13.MODAL', '', 300 * M9); sa('L1.13.AKUM_OCI', '', 0)

# akun TB dari kolom akun_penampung registry (nama akun -> kunci AKUN-TB); kuantitas dan tarif tanpa akun
akun = {r['nama']: (r['kunci'], r['jenis']) for r in rd(OUT + '/AKUN-TB.csv')}
reg = {}
for f in os.listdir(OUT + '/paket'):
    if f.startswith('registry'): reg.update({r['id']: r for r in rd(OUT + '/paket/' + f)})
LAMA = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', 'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L1.11.ADP': 'ADP',
        'L1.12.PINJAMAN': 'UTANG_BANK', 'L1.12.PREPAID_SALDO': 'PREPAID', 'L1.12.AKRUAL': 'AKRUAL', 'L1.12.PROVISI': 'PROVISI', 'L1.12.ROU': 'ROU', 'L1.12.LIAB_SEWA': 'LIAB_SEWA',
        'L1.14.UTANG_BAHAN': 'UTANG_USAHA', 'L1.14.UTANG_LAIN': 'UTANG_LAIN', 'L1.9.UTANG_GAJI': 'UTANG_GAJI', 'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR',
        'L1.9.UTANG_BONUS': 'UTANG_BONUS', 'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN', 'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.UTANG_PPH': 'UTANG_PPH',
        'L1.13.PAJAK_TANGGUHAN_SALDO': 'ASET_PAJAK_TANGGUHAN', 'L1.13.MODAL': 'MODAL', 'L1.13.AKUM_OCI': 'AKUM_OCI', 'L1.13.SALDO_LABA': 'SALDO_LABA'}
jenis = {k: j for k, j in akun.values()}
def akun_dari(i):
    if i in LAMA: return LAMA[i]
    ap = reg[i]['akun_penampung']
    return akun[ap[3:]][0] if ap.startswith('TB:') else None
KREDIT = lambda a: jenis[a] in ('liabilitas', 'ekuitas') or a in ('CKPN', 'AKUM')
TB0d = {}
for id_, idx, v in SA:
    a = akun_dari(id_)
    if a is None: continue
    TB0d[a] = TB0d.get(a, F(0)) + (-F(v) if KREDIT(a) else F(v))
laba = sum(TB0d.values())                         # saldo laba pembuka = penyeimbang (kredit)
assert laba > 0, laba
sa('L1.13.SALDO_LABA', '', laba); TB0d['SALDO_LABA'] = -laba
W(MAS + '/saldo_awal.csv', ['id', 'indeks', 'nilai'], SA)
TB0 = [(a, v) for a, v in TB0d.items() if v != 0]
assert sum(v for _, v in TB0) == 0
W(MAS + '/tb_awal.csv', ['akun', 'nilai'], [[a, num(v)] for a, v in TB0])

# ------------------------------------------------------------------ pemeriksaan berkas
di = {r['id']: r for r in rd(OUT + '/DAFTAR-INPUT.csv')}
for i, r in reg.items():                            # DAFTAR-INPUT.csv dibuat sebelum tambal rute; baris ASUMSI baru (mis. L2.E3.TIDAK_LEWAT) diambil dari registry paket
    if i not in di and r['tipe'] == 'ASUMSI': di[i] = {'tipe': r['tipe'], 'dimensi': r['dimensi']}
diisi_l3 = {}                                       # sel engine -> anggota tetap pada selektor masuk_ke (kosong = semua sel)
for r in reg.values():
    if r['lapis'] == '3' and r['masuk_ke'] and r['tipe'] != 'DIMENSI':
        tuju, _, sel = r['masuk_ke'].partition('[')
        diisi_l3.setdefault(tuju, []).append({kv.split('=')[0]: kv.split('=')[1] for kv in sel.rstrip(']').split(',') if '=' in kv})
lk_ang = {}
for d, lk, a, _ in ang: lk_ang.setdefault(d, {}).setdefault(lk, set()).add(a)
def lingkup(i):                                     # lingkup baris isian: engine baris L2, engine tujuan masuk_ke untuk L3 (tanpa masuk_ke: E3), selain itu L1
    if i.startswith('L2.E'): return i.split('.')[1]
    if i.startswith(K3):
        mk = reg[i]['masuk_ke']
        return mk.split('.')[1] if mk else 'E3'
    return 'L1'
for id_, idx, per, v in IS:
    assert id_ in di and di[id_]['tipe'] in ('ASUMSI', 'AKTUAL'), id_
    sel_isi = dict(kv.split('=', 1) for kv in idx.split('|')) if idx else {}
    assert not any(all(sel_isi.get(d) == a for d, a in tetap.items()) for tetap in diisi_l3.get(id_, [])), ('sel engine diisi lapis khusus', id_, idx)
    dims = [d for d in di[id_]['dimensi'].split(',') if d and d != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
    assert per == '*' or per in T
    for kv in (idx.split('|') if idx else []):
        d, a = kv.split('=', 1); lks = lk_ang[d]; lk = lingkup(id_) if lingkup(id_) in lks else 'L1'
        assert a in lks[lk], (id_, kv, lk)
assert len({(a, b, c) for a, b, c, _ in IS}) == len(IS)
akun_ok = {r['kunci'] for r in rd(OUT + '/AKUN-TB.csv')}
for a, _ in TB0: assert a in akun_ok, a
ps = {r['id']: r for r in rd(OUT + '/POS-SALDO.csv')}
for id_, idx, _ in SA:
    assert id_ in ps, id_
    dims = [d for d in ps[id_]['dimensi'].split(',') if d and d != '-']
    assert ([kv.split('=')[0] for kv in idx.split('|')] if idx else []) == dims, (id_, idx, dims)
l3_asumsi = [i for i, r in reg.items() if r['lapis'] == '3' and r['tipe'] == 'ASUMSI']
terisi = {r[0] for r in IS}
print('isian', len(IS), '| saldo_awal', len(SA), '| tb_awal', len(TB0), 'jumlah', sum(v for _, v in TB0), '| saldo laba pembuka', num(laba))
print('ASUMSI lapis khusus diisi', len([i for i in l3_asumsi if i in terisi]), 'dari', len(l3_asumsi), '| tidak diisi:', [i for i in l3_asumsi if i not in terisi])
