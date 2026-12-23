"""Menulis masukan REKAAN OPS-79 (operator angkutan penyeberangan penumpang dan kendaraan rekaan, DUA ENGINE), tiga bulan BP Jan-Mar 2027.

  engine E5 (kapasitas per satuan waktu): penjualan kapasitas - kapasitas penumpang (tempat duduk x km) dan kapasitas barang dan
           kendaraan (ruang kendaraan x km). Semua pendapatan (tiket penumpang berjadwal, angkutan barang kendaraan dan pos, layanan
           publik bersubsidi, pendapatan nontarif) milik engine ini. Blok konsesi E5 dipakai untuk kompensasi layanan publik (PSO),
           provisi kondisi pengembalian armada sewa, dan kompensasi penumpang (denda pelayanan).
  engine E6 (armada dan trip): operasi armada - armada penumpang (kapal cepat) dan armada barang dan kendaraan (kapal roro; satu unit
           sewa). Armada TIDAK punya pendapatan; perjalanan dijadwalkan per kelas armada dan kanal (L3.OPS79.JADWAL_PERJALANAN).
Aliran antar-engine: (1) biaya bersama lapis umum (SDM langsung, SDM tidak langsung, staf, penyusutan aset tujuan pabrik termasuk aset hak
guna kapal sewa) dibagi PORSI_BERSAMA 30% penjualan dan layanan penumpang (E5), 70% operasi armada (E6); (2) kanal dipakai bersama (piutang,
CKPN, PPN per kanal di lapis umum membaca L2.IF jumlah kedua engine); (3) jadwal armada E6 dibatasi kapasitas-km E5 (CEK_JADWAL_KAPASITAS) dan
pos memo lapis khusus menggabungkan kedua engine (perjalanan E6, pendapatan E5, beban pokok E5 + E6). Tidak ada penjualan internal.
Permintaan kapasitas-km E5 disusun dari jadwal E6: perjalanan x muatan per perjalanan x jarak (data rekaan yang selaras).
Lapis umum berangkat dari masukan OPS-40 (engine E5 sama): baris tanpa kanal disalin, sisanya ditulis ulang sesuai skala.
Isian ditulis pada lapis paling khusus (diperiksa di bawah). Paket ini TIDAK punya kunci hitung tangan. Pakai: python3 -I tulis_masukan.py
"""
import csv, os
from fractions import Fraction as F

B = '/home/claude/backtest'
SUMBER = B + '/OPS-40/masukan'
OUT = B + '/OPS-79'
MAS = OUT + '/masukan'
os.makedirs(MAS, exist_ok=True)
T = ['2027-01', '2027-02', '2027-03']
K3, E5, E6 = 'L3.OPS79.', 'L2.E5.', 'L2.E6.'
M9, J = 1000000000, 1000000

# ------------------------------------------------------------------ anggota
TP, TB = 'kapasitas penumpang', 'kapasitas barang dan kendaraan'
TT = [TP, TB]
PB, BK, PS = 'penumpang berjadwal', 'barang kendaraan dan pos', 'layanan publik bersubsidi'
C = [PB, BK, PS]
QT, QR, QK = 'pendapatan tambahan penumpang', 'biaya administrasi dan penalti refund', 'tiket kedaluwarsa tidak terpakai'
MK = 'makanan dan minuman penumpang'
LT = 'listrik terminal dan dermaga'
OP, OK, OD = 'kompensasi layanan publik', 'kondisi pengembalian armada', 'kompensasi penumpang'
VP, VB = 'armada penumpang', 'armada barang dan kendaraan'
V = [VP, VB]
BBM, KOMP = 'bahan bakar', 'komponen perawatan'
BASIS = {TP: 'BULANAN', TB: 'BULANAN'}
G5 = ['SDM tidak langsung', 'staf operasi', 'penyusutan aset operasi', 'listrik terminal', 'air dan utilitas', 'pemeliharaan peralatan', 'pemeliharaan terminal',
      'kebersihan dan keamanan', 'keselamatan dan mutu', 'asuransi operasi']        # urutan SUSUN_g E5
G6 = ['sdm tidak langsung', 'staf armada', 'penyusutan armada', 'asuransi armada', 'izin dan kelaikan', 'hangar galangan dan bengkel', 'sistem operasi',
      'utilitas pool', 'rumah tangga pool']                                           # urutan SUSUN_g E6
SEWA = 'kapal roro sewa'
GANTI = {'forklift sewa': SEWA}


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
ang = [['c', 'L1', c, ''] for c in C]                                     # kanal bersama: daftar lapis umum = daftar tiap engine
ang += [['t', 'E5', t, f'L2.E5.BASIS_UPAH={BASIS[t]}'] for t in TT] + [['c', 'E5', c, ''] for c in C] + [['q', 'E5', q, ''] for q in (QT, QR, QK)]
ang += [['m', 'E5', MK, ''], ['j', 'E5', LT, '']] + [['o', 'E5', o, ''] for o in (OP, OK, OD)] + [['g', 'E5', g, ''] for g in G5]
ang += [['v', 'E6', v, ''] for v in V] + [['c', 'E6', c, ''] for c in C] + [['m', 'E6', m, ''] for m in (BBM, KOMP)] + [['g', 'E6', g, ''] for g in G6]
ASET = {  # tujuan, umur, nilai sisa, tgl, harga awal, akum awal
    'dermaga dan terminal': ('PABRIK', 240, None, '2020-01', 24 * M9, 8400 * J),
    'peralatan terminal dan tiket': ('PABRIK', 60, None, '2024-01', 3 * M9, 1800 * J),
    'gangway dan peralatan sandar baru': ('PABRIK', 96, 100 * J, None, None, None),
    'kendaraan operasional': ('JUAL', 96, 100 * J, '2023-01', 1200 * J, 600 * J),
    'peralatan kantor': ('UMUM', 48, None, '2025-01', 800 * J, 400 * J)}
for a in ang40:                                                           # dimensi lapis umum dari OPS-40; aset ditulis ulang, sewa dinamai ulang
    if a['lingkup'] == 'E5' or a['dimensi'] == 'a': continue
    ang.append([a['dimensi'], a['lingkup'], GANTI.get(a['anggota'], a['anggota']), a['atribut']])
ang += [['a', 'L1', a, f'L1.11.TUJUAN={v[0]}'] for a, v in ASET.items()]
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
TULIS_ULANG = ('L1.8.', 'L1.14.', 'L1.11.', 'L1.12.JENIS', 'L1.12.BUNGA_PCT', 'L1.12.ANGSURAN', 'L1.12.PLAFON', 'L1.12.KAS_MIN', 'L1.12.PREPAID_BAYAR',
               'L1.12.BAYAR_SEWA', 'L1.12.TUJUAN_SEWA', 'L1.12.MULAI_SEWA', 'L1.12.MASA_SEWA', 'L1.12.DISKONTO', 'L1.13.PORSI_KENA_PPN',
               'L1.13.PORSI_PPN_MASUKAN', 'L1.13.PPH25', 'L1.13.DIVIDEN', 'L1.13.BAYAR_PPH29', 'L1.13.KOREKSI', 'L1.13.PAJAK_TANGGUHAN_SALDO',
               'L1.9.HC_DASAR', 'L1.9.GAJI_POKOK', 'L1.9.TUNJANGAN', 'L1.9.TARIF_JAM_HARIAN', 'L1.9.IMBALAN_KERJA', 'L1.9.BAYAR_PESANGON',
               'L1.9.UKUR_ULANG', 'L1.10.', 'L1.18.BIAYA_BERSAMA', 'L1.12.PROVISI_BEBAN', 'L1.12.PROVISI_PAKAI', 'L1.15.LAIN_LAIN', 'L1.15.PDPT_BUNGA')
for r in is40:
    if not r['id'].startswith('L1.') or r['id'].startswith(TULIS_ULANG): continue
    add(r['id'], r['indeks'], r['periode'], r['nilai'])
SDM = {'LANGSUNG': (262, 6500000, 1500000), 'TIDAK_LANGSUNG': (40, 4800000, 600000), 'STAF_PABRIK': (15, 12000000, 2000000), 'JUAL': (25, 7000000, 1500000),
       'UMUM': (20, 13000000, 3000000)}
for k, (hc, gp, tj) in SDM.items():
    add('L1.9.HC_DASAR', ix(k=k), '*', hc); add('L1.9.GAJI_POKOK', ix(k=k), '*', gp); add('L1.9.TUNJANGAN', ix(k=k), '*', tj)
add('L1.9.TARIF_JAM_HARIAN', '', '*', 25000)
for t in T: add('L1.9.IMBALAN_KERJA', '', t, 45 * J)
add('L1.9.BAYAR_PESANGON', '', '2027-02', 60 * J); add('L1.9.UKUR_ULANG', '', '2027-03', 20 * J)
D = 'd=keuangan dan umum'
for g, v in (('SEWA_KANTOR', 60 * J), ('UTIL_KANTOR', 20 * J), ('PROFESIONAL', 120 * J), ('ATK', 10 * J), ('TI', 60 * J), ('KOMUNIKASI', 15 * J),
             ('PERJALANAN', 30 * J), ('IZIN', 25 * J), ('ASURANSI', 15 * J), ('BANK', 8 * J)):
    add(f'L1.10.{g}_DASAR', D, '*', v)
for t in T: add('L1.18.BIAYA_BERSAMA', '', t, 250 * J)
add('L1.12.PROVISI_BEBAN', '', '2027-02', 80 * J); add('L1.12.PROVISI_PAKAI', '', '2027-03', 30 * J)   # tuntutan hukum penumpang
add('L1.15.LAIN_LAIN', '', '2027-02', 15 * J)
for t in T: add('L1.15.PDPT_BUNGA', '', t, 20 * J)
addb('L1.1.KURS', '', (16100, 16350, 16250))                                # kurs Rp per USD (harga bahan bakar kontrak USD)
# beban penjualan per kanal: komisi dan biaya pembayaran di lapis khusus (masuk ke beban penjualan khusus engine); lapis umum hanya promosi
addb('L1.8.PROMOSI_DASAR', '', (80 * J, 60 * J, 90 * J))
for c, ck, dso in ((PB, 0.005, 7), (BK, 0.02, 30), (PS, 0.01, 10)):
    add('L1.14.CKPN_PCT', ix(c=c), '*', ck); add('L1.14.DSO', ix(c=c), '*', dso); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', 1)
add('L1.13.PORSI_PPN_MASUKAN', '', '*', 0.9)
add('L1.14.DPO_BAHAN', '', '*', 30); add('L1.14.DPO_LAIN', '', '*', 30)
# uang muka pemasok: uang muka pembelian kapal (lunas Februari), deposit sewa kapal roro, dana perawatan dibayar ke lessor
addb('L1.14.UM_PEMASOK', '', (5000 * J, 1500 * J, 1600 * J))
for a, (tj, um, ns, tg, ha, ak) in ASET.items():
    add('L1.11.TUJUAN', ix(a=a), '*', tj); add('L1.11.UMUR', ix(a=a), '*', um)
    if ns: add('L1.11.NILAI_SISA', ix(a=a), '*', ns)
    if tg: add('L1.11.TGL', ix(a=a), '*', tg); add('L1.11.HARGA_AWAL', ix(a=a), '*', ha); add('L1.11.AKUM_AWAL', ix(a=a), '*', ak)
add('L1.11.CAPEX', ix(a='gangway dan peralatan sandar baru'), '2027-01', 1500 * J)
add('L1.11.BULAN_SIAP', ix(a='gangway dan peralatan sandar baru'), '*', '2027-02')
add('L1.12.PREPAID_BAYAR', '', '2027-01', 1200 * J)                   # premi asuransi tanggung jawab penumpang dan aset setahun
L_SEWA, BAYAR, MASA, DISK = ix(l=SEWA), 380 * J, 60, F(1, 10)          # kapal roro sewa sejak Juli 2026, 60 bulan, bayar di muka tiap bulan
add('L1.12.TUJUAN_SEWA', L_SEWA, '*', 'PABRIK'); add('L1.12.MULAI_SEWA', L_SEWA, '*', '2026-07'); add('L1.12.MASA_SEWA', L_SEWA, '*', MASA)
add('L1.12.DISKONTO', L_SEWA, '*', DISK)
for t in T: add('L1.12.BAYAR_SEWA', L_SEWA, t, BAYAR)
for f, jn, bg in (('kredit investasi', 'BERJANGKA', 0.095), ('rekening koran', 'REVOLVER', 0.11)):
    add('L1.12.JENIS', ix(f=f), '*', jn); add('L1.12.BUNGA_PCT', ix(f=f), '*', bg)
for t in T: add('L1.12.ANGSURAN', ix(f='kredit investasi'), t, 1000 * J)
add('L1.12.CAIR', ix(f='kredit investasi'), '2027-02', 14 * M9)       # kredit investasi kapal penumpang baru
add('L1.12.PLAFON', ix(f='rekening koran'), '*', 15 * M9); add('L1.12.KAS_MIN', '', '*', 6 * M9)
for t in T: add('L1.13.PPH25', '', t, 350 * J); add('L1.13.KOREKSI', '', t, 40 * J)
for t, v in zip(T, (520 * J, 530 * J, 545 * J)): add('L1.13.PAJAK_TANGGUHAN_SALDO', '', t, v)
add('L1.13.BAYAR_PPH29', '', '2027-03', 600 * J); add('L1.13.DIVIDEN', '', '2027-03', 3 * M9)

# ================================================================== ENGINE E5 (penjualan kapasitas dan layanan penumpang) - lapis khusus lebih dahulu
# jadwal armada (E6) lebih dahulu: permintaan kapasitas-km E5 = perjalanan x muatan per perjalanan x jarak
JADWAL = {(VP, PB): (290, 230, 300), (VP, PS): (40, 38, 40), (VB, BK): (290, 250, 300), (VB, PS): (20, 18, 20)}
MUATAN = {(VP, PB): (200, 175, 210), (VP, PS): (150, 140, 150), (VB, BK): (40, 35, 42), (VB, PS): (30, 25, 30)}
JARAK = {VP: 100, VB: 60}
TIPE = {VP: TP, VB: TB}
for (v, c), js in JADWAL.items():
    addb(K3 + 'PERMINTAAN_KAPASITAS_KM', ix(t=TIPE[v], c=c), [j * m * JARAK[v] for j, m in zip(js, MUATAN[(v, c)])])
addb(K3 + 'KAP_TEMPAT_TERPASANG', ix(t=TP), (1500, 1500, 1750)); add(K3 + 'KAP_TEMPAT_TERPASANG', ix(t=TB), '*', 200)
add(K3 + 'TEMPAT_TUTUP_PERAWATAN', ix(t=TP), '2027-03', 250)          # satu kapal penumpang docking sepanjang Maret
add(K3 + 'HARI_TUTUP_PERAWATAN', ix(t=TB), '2027-02', 1)              # perawatan dermaga kendaraan
add(K3 + 'KM_PER_TEMPAT_HARI', ix(t=TP), '*', 200); add(K3 + 'KM_PER_TEMPAT_HARI', ix(t=TB), '*', 180)
add(K3 + 'UTIL_NORMAL', '', '*', 0.6)
add(K3 + 'JARAK_RATA_PENUMPANG', '', '*', 100)
for (t, c), v in {(TP, PB): 1550, (TP, PS): 500, (TB, BK): 10000, (TB, PS): 3500}.items(): add(K3 + 'YIELD_KELAS', ix(t=t, c=c), '*', v)
add(K3 + 'POTONGAN_KELAS_PCT', ix(t=TP, c=PB), '*', 0.04); add(K3 + 'POTONGAN_KELAS_PCT', ix(t=TB, c=BK), '*', 0.02)
for c, p, r, m in ((PB, 0.55, 0.03, 2), (BK, 0.15, 0.01, 1), (PS, 0.2, 0.02, 2)):
    add(K3 + 'PORSI_TIKET_DIMUKA', ix(c=c), '*', p); add(K3 + 'REFUND_PCT', ix(c=c), '*', r); add(K3 + 'MASA_JUAL_KE_BERANGKAT', ix(c=c), '*', m)
add(K3 + 'PUNGUTAN_PENUMPANG_PCT', ix(c=PB), '*', 0.06); add(K3 + 'PUNGUTAN_PENUMPANG_PCT', ix(c=PS), '*', 0.03)
for (q, t), v in {(QT, TP): 0.004, (QR, TP): 0.0003, (QR, TB): 0.0002, (QK, TP): 0.0001}.items(): add(K3 + 'INTENSITAS_NONTARIF', ix(q=q, t=t), '*', v)
for (q, c), v in {(QT, PB): 35000, (QT, PS): 10000, (QR, PB): 25000, (QR, BK): 50000, (QK, PB): 145000, (QK, PS): 50000}.items():
    add(K3 + 'TARIF_NONTARIF', ix(q=q, c=c), '*', v)
for c, k, b in ((PB, 0.04, 0.012), (BK, 0.015, 0.005)): add(K3 + 'KOMISI_PCT', ix(c=c), '*', k); add(K3 + 'BIAYA_BAYAR_PCT', ix(c=c), '*', b)
add(K3 + 'PAKAI_MAKANAN_TAMBAHAN', ix(q=QT, m=MK), '*', 0.5)
addb(K3 + 'HARGA_MAKANAN', ix(m=MK), (15000, 15000, 15500)); add(K3 + 'STOK_MAKANAN', ix(m=MK), '*', 7)
add(K3 + 'PORSI_BERSAMA_E5', '', '*', 0.3)
# kompensasi layanan publik (PSO): unit layanan = perjalanan lintas perintis terlaksana (jadwal kanal layanan publik kedua kelas armada)
addb(K3 + 'UNIT_LAYANAN_PUBLIK', '', [sum(JADWAL[(v, PS)][i] for v in V) for i in range(3)]); add(K3 + 'TARIF_KOMPENSASI', '', '*', 14 * J)
add(K3 + 'PORSI_KANAL_KOMPENSASI', ix(c=PS), '*', 1)
add(K3 + 'KOMPENSASI_DITERIMA', '', '2027-02', 2400 * J)              # pencairan kompensasi triwulan IV 2026
addb(K3 + 'KEJADIAN_KOMPENSASI_PENUMPANG', '', (3, 9, 2)); add(K3 + 'NILAI_KOMPENSASI_PENUMPANG', '', '*', 4 * J)   # Februari: cuaca buruk, pembatalan
# kondisi pengembalian kapal roro sewa
add(K3 + 'ESTIMASI_KONDISI_KEMBALI', '', '*', 7500 * J); add(K3 + 'DEPOSIT_DIKLAIM_DIHARAPKAN', '', '*', 2500 * J)
addb(K3 + 'JAM_OPERASI_BULAN', '', (420, 330, 430)); add(K3 + 'JAM_SAMPAI_KEMBALI', '', '*', 24000)
add(K3 + 'DISKONTO_KEMBALI', '', '*', 0.07); add(K3 + 'PEKERJAAN_KEMBALI_BAYAR', '', '2027-03', 60 * J)
# porsi uang muka pemasok (tampilan): Januari masih ada uang muka kapal baru
addb(K3 + 'PORSI_UM_PEMBELIAN', '', (0.6, 0, 0)); addb(K3 + 'PORSI_DEPOSIT_SEWA', '', (0.1, 0.35, 0.35)); addb(K3 + 'PORSI_DEPOSIT_PERAWATAN', '', (0.3, 0.65, 0.65))
# program loyalitas (memo) dan antarpengangkut (memo)
addb(K3 + 'POIN_DIBERIKAN', '', (1200000, 800000, 1300000)); addb(K3 + 'POIN_DITUKAR', '', (500000, 450000, 600000))
addb(K3 + 'POIN_KEDALUWARSA', '', (50000, 40000, 60000)); add(K3 + 'NILAI_WAJAR_POIN', '', '*', 10)
add(K3 + 'PORSI_DITERIMA_DARI_PENGANGKUT', '', '*', 0.02); add(K3 + 'PORSI_DIANGKUT_UNTUK_PENGANGKUT', '', '*', 0.035)
# engine E5: hanya sel tanpa pengisi lapis khusus
add(E5 + 'JAM_ORANG_UNIT', ix(t=TP), '*', 0.001); add(E5 + 'JAM_ORANG_UNIT', ix(t=TB), '*', 0.003)
add(E5 + 'JAM_ORANG_HARI', '', '*', 8)
add(E5 + 'JAM_ALAT_UNIT', ix(t=TP), '*', 0.0002); add(E5 + 'JAM_ALAT_UNIT', ix(t=TB), '*', 0.001)
add(E5 + 'LUAS_UNIT', ix(t=TP), '*', 2); add(E5 + 'LUAS_UNIT', ix(t=TB), '*', 30)
add(E5 + 'ENERGI_UNIT', ix(t=TP, j=LT), '*', 0.005); add(E5 + 'ENERGI_UNIT', ix(t=TB, j=LT), '*', 0.02)
add(E5 + 'HARGA_ENERGI', ix(j=LT), '*', 1450)
for g, v in {'LISTRIK': 80 * J, 'AIR': 15 * J, 'PEML_ALAT': 40 * J, 'PEML_BANG': 60 * J, 'KEBERSIHAN': 70 * J, 'MUTU': 30 * J, 'ASURANSI': 25 * J}.items():
    add(E5 + f'POOL_{g}_DASAR', '', '*', v)
for g, v in {'LISTRIK': 60000, 'AIR': 2, 'PEML_ALAT': 45000}.items(): add(E5 + f'POOL_{g}_TARIF', '', '*', v)   # listrik, alat per jam alat; air per kapasitas-km terjual
for g, v in {'SDM tidak langsung': 0.2, 'listrik terminal': 0.4, 'air dan utilitas': 0.4, 'pemeliharaan peralatan': 0.3, 'kebersihan dan keamanan': 0.2}.items():
    add(E5 + 'POOL_VAR_PCT', ix(g=g), '*', v)
add(E5 + 'HARI_BELUM_TAGIH', ix(c=BK), '*', 6)                         # tagihan korporat angkutan kendaraan dan pos bulanan
add(E5 + 'DEPOSIT_TERIMA', ix(c=BK), '2027-01', 300 * J); add(E5 + 'DEPOSIT_KEMBALI', ix(c=BK), '2027-03', 100 * J)
add(E5 + 'DEPOSIT_POTONG', ix(c=BK), '2027-02', 15 * J)               # jaminan pelanggan korporat dipotong atas tunggakan

# ================================================================== ENGINE E6 (operasi armada) - lapis khusus lebih dahulu
for (v, c), js in JADWAL.items():
    addb(K3 + 'JADWAL_PERJALANAN', ix(v=v, c=c), js); addb(K3 + 'MUATAN_PER_PERJALANAN', ix(v=v, c=c), MUATAN[(v, c)])
    add(K3 + 'JARAK_PERJALANAN', ix(v=v, c=c), '*', JARAK[v])
addb(K3 + 'WAKTU_SIAP_ARMADA', ix(v=VP), (2, 2, 6)); addb(K3 + 'WAKTU_SIAP_ARMADA', ix(v=VB), (2, 3, 2))
add(K3 + 'HARI_LIBUR_ARMADA', ix(v=VP), '*', 5); add(K3 + 'HARI_LIBUR_ARMADA', ix(v=VB), '*', 5)
add(K3 + 'PERJALANAN_PER_HARI_SIAP', ix(v=VP), '*', 2); add(K3 + 'PERJALANAN_PER_HARI_SIAP', ix(v=VB), '*', 3)
add(K3 + 'KAP_TEMPAT_ARMADA', ix(v=VP), '*', 250); add(K3 + 'KAP_TEMPAT_ARMADA', ix(v=VB), '*', 50)
add(K3 + 'POSISI_KOSONG_PCT', ix(v=VP), '*', 0.06); add(K3 + 'POSISI_KOSONG_PCT', ix(v=VB), '*', 0.08)
add(K3 + 'KELOMPOK_INPUT_ARMADA', ix(m=BBM), '*', 'BBM'); add(K3 + 'KELOMPOK_INPUT_ARMADA', ix(m=KOMP), '*', 'PERAWATAN')
add(K3 + 'KONSUMSI_BAHAN_BAKAR', ix(v=VP), '*', 5); add(K3 + 'KONSUMSI_BAHAN_BAKAR', ix(v=VB), '*', 8)
add(K3 + 'KONSUMSI_KOMPONEN', ix(v=VP), '*', 0.01); add(K3 + 'KONSUMSI_KOMPONEN', ix(v=VB), '*', 0.012)
addb(K3 + 'HARGA_BAHAN_BAKAR_USD', '', (0.78, 0.8, 0.82)); add(K3 + 'HARGA_KOMPONEN', '', '*', 450000)
add(K3 + 'STOK_INPUT_ARMADA', ix(m=BBM), '*', 5); add(K3 + 'STOK_INPUT_ARMADA', ix(m=KOMP), '*', 45)
for (v, c), x in {(VP, PB): 1500000, (VP, PS): 1000000, (VB, BK): 2500000, (VB, PS): 1800000}.items():
    add(K3 + 'JASA_PRASARANA_PERJALANAN', ix(v=v, c=c), '*', x)
for (v, c) in JADWAL:
    add(K3 + 'TUNJANGAN_AWAK_PERJALANAN', ix(v=v, c=c), '*', 400000 if v == VP else 500000)
    add(K3 + 'PREMI_AWAK_PERJALANAN', ix(v=v, c=c), '*', 150000 if v == VP else 200000)
add(K3 + 'AWAK_PER_UNIT', ix(v=VP), '*', 18); add(K3 + 'AWAK_PER_UNIT', ix(v=VB), '*', 22)
add(K3 + 'SERVIS_PER_KM', ix(v=VP), '*', 5000); add(K3 + 'SERVIS_PER_KM', ix(v=VB), '*', 7000)
add(K3 + 'SERVIS_BULANAN', ix(v=VP), '*', 35 * J); add(K3 + 'SERVIS_BULANAN', ix(v=VB), '*', 50 * J)
add(K3 + 'ASURANSI_ARMADA', ix(v=VP), '*', 300 * J); add(K3 + 'ASURANSI_ARMADA', ix(v=VB), '*', 420 * J)
add(K3 + 'IZIN_KELAIKAN', '', '*', 55 * J); add(K3 + 'SISTEM_OPERASI', '', '*', 70 * J); add(K3 + 'HANGAR_BENGKEL', '', '*', 110 * J)
add(K3 + 'PERAWATAN_BERAT_BAYAR', ix(v=VP), '2027-03', 2400 * J)
add(K3 + 'INTERVAL_PERAWATAN_BERAT', ix(v=VP), '*', 30); add(K3 + 'INTERVAL_PERAWATAN_BERAT', ix(v=VB), '*', 30)
add(K3 + 'SISA_UMUR_DOCKING', ix(v=VP), '*', 15); add(K3 + 'SISA_UMUR_DOCKING', ix(v=VB), '*', 20)
add(K3 + 'UNIT_BARU', ix(v=VP), '2027-02', 1); add(K3 + 'HARGA_UNIT_BARU', ix(v=VP), '*', 21 * M9); add(K3 + 'UMUR_UNIT_BARU', ix(v=VP), '*', 240)
add(K3 + 'PORSI_BERSAMA_E6', '', '*', 0.7)
add(K3 + 'KAP_NORMAL_ARMADA', '', '*', 0.9)
# engine E6: hanya sel tanpa pengisi lapis khusus
add(E6 + 'SELISIH_PAKAI', ix(m=BBM), '*', 0.02); add(E6 + 'PORSI_ENERGI', ix(m=BBM), '*', 1)
add(E6 + 'HARI_KASBON', '', '*', 5)
add(E6 + 'DARURAT', ix(v=VB), '2027-02', 120 * J); add(E6 + 'KLAIM_PULIH_PCT', ix(v=VB), '*', 0.7); add(E6 + 'HARI_KLAIM', '', '*', 45)
add(E6 + 'UNIT_SISA_UMUR', ix(v=VP), '*', 150); add(E6 + 'UNIT_SISA_UMUR', ix(v=VB), '*', 180)
add(E6 + 'POOL_UTILITAS_DASAR', '', '*', 25 * J); add(E6 + 'POOL_RT_DASAR', '', '*', 15 * J)
add(E6 + 'POOL_BENGKEL_TARIF', '', '*', 40000); add(E6 + 'POOL_UTILITAS_TARIF', '', '*', 15000)     # per unit-hari siap
for g, v in {'sdm tidak langsung': 0.2, 'hangar galangan dan bengkel': 0.4, 'utilitas pool': 0.5}.items(): add(E6 + 'POOL_VAR_PCT', ix(g=g), '*', v)
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ------------------------------------------------------------------ saldo awal dan neraca saldo pembuka 31 Des 2026
SA = []
def sa(id_, idx, v): SA.append([id_, idx, num(v)])
sa('L1.15.KAS', '', 12 * M9)
PIUT = {PB: (1900 * J, 0.005), BK: (6300 * J, 0.02), PS: (150 * J, 0.01)}
for c, (p, ck) in PIUT.items(): sa('L1.14.PIUTANG', ix(c=c), p); sa('L1.14.CKPN_SALDO', ix(c=c), F(p) * F(str(ck)))
sa(E5 + 'STOK_UNIT', ix(m=MK), 2600); sa(E5 + 'SALDO_BAHAN', ix(m=MK), 2600 * 14800)
for c, ak, mk, dp, pg in ((PB, 0, 0, 0, 480 * J), (BK, 1200 * J, 0, 600 * J, 0), (PS, 0, 0, 0, 10 * J)):
    sa(E5 + 'ASET_KONTRAK', ix(c=c), ak); sa(E5 + 'SALDO_MUKA', ix(c=c), mk); sa(E5 + 'SALDO_DEPOSIT', ix(c=c), dp); sa(E5 + 'SALDO_PUNGUT', ix(c=c), pg)
for o, pv, pk in ((OP, 0, 2400 * J), (OK, 520 * J, 0), (OD, 0, 0)):
    sa(E5 + 'SALDO_PROVISI', ix(o=o), pv); sa(E5 + 'SALDO_PIUT_KOMP', ix(o=o), pk)
UNIT0 = {VP: (6, 6, 78 * M9, 2200 * J), VB: (4, 3, 54 * M9, 3600 * J)}   # unit armada, unit kelolaan, nilai buku kelolaan, saldo docking
for v, (u, uk, nb, dk) in UNIT0.items():
    sa(E6 + 'UNIT_AKHIR', ix(v=v), u); sa(E6 + 'UNIT_KELOLA', ix(v=v), uk); sa(E6 + 'ASET_UNIT_SALDO', ix(v=v), nb); sa(E6 + 'DOCKING_SALDO', ix(v=v), dk)
STOK6 = {BBM: (54000, 54000 * 12400), KOMP: (900, 900 * 440000)}
for m, (u, v) in STOK6.items(): sa(E6 + 'STOK_UNIT', ix(m=m), u); sa(E6 + 'SALDO_BAHAN', ix(m=m), v)
sa(E6 + 'KASBON_SALDO', '', 46 * J); sa(E6 + 'PIUTANG_KLAIM', '', 0)
for a, (tj, um, ns, tg, ha, akm) in ASET.items():
    sa('L1.11.HARGA', ix(a=a), ha or 0); sa('L1.11.AKUM', ix(a=a), akm or 0); sa('L1.11.ADP', ix(a=a), 0)
sa('L1.12.PINJAMAN', ix(f='kredit investasi'), 65 * M9); sa('L1.12.PINJAMAN', ix(f='rekening koran'), 0)
# sewa kapal roro: anuitas di muka (NILAI_KINI mesin), penyusutan garis lurus 60 bulan; Juli-Desember 2026 sudah berjalan 6 bulan
r = DISK / 12
pv = F(BAYAR) * (1 - (1 + r) ** -MASA) / r * (1 + r)
liab = F(0)
for k in range(6):                              # bulan mulai: liabilitas = nilai kini, bunga dari saldo awal (nol), lalu bayar
    awal = liab
    liab = awal + (pv if k == 0 else 0) + awal * r - BAYAR
sa('L1.12.ROU', L_SEWA, round(pv - pv / MASA * 6)); sa('L1.12.LIAB_SEWA', L_SEWA, round(liab))
sa('L1.12.PREPAID_SALDO', '', 200 * J); sa('L1.12.AKRUAL', '', 750 * J); sa('L1.12.PROVISI', '', 250 * J)
sa('L1.14.UTANG_BAHAN', '', 5200 * J); sa('L1.14.UTANG_LAIN', '', 4600 * J); sa('L1.14.UM_PEMASOK', '', 5000 * J)
for k, (hc, gp, tj) in SDM.items():
    du = gp + tj
    sa('L1.9.UTANG_GAJI', ix(k=k), round(hc * du * F(4, 31))); sa('L1.9.UTANG_BPJS', ix(k=k), round(hc * du * F(11, 100) * F(12, 31)))
    sa('L1.9.UTANG_THR', ix(k=k), round(hc * du * F(9, 12))); sa('L1.9.UTANG_BONUS', ix(k=k), 0)
sa('L1.9.LIAB_IMBALAN', '', 5 * M9)
sa('L1.13.SALDO_PPN', '', 900 * J); sa('L1.13.UTANG_PPH', '', 600 * J); sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', 510 * J)
sa('L1.13.MODAL', '', 60 * M9); sa('L1.13.AKUM_OCI', '', 0)
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', E5 + 'SALDO_BAHAN': 'PERS_BAHAN', E5 + 'ASET_KONTRAK': 'K5_ASET_KONTRAK',
         E5 + 'SALDO_MUKA': 'UM_JUAL', E5 + 'SALDO_DEPOSIT': 'K5_JAMINAN', E5 + 'SALDO_PUNGUT': 'K5_UTANG_PUNGUT', E5 + 'SALDO_PROVISI': 'K17_PROVISI_PEML',
         E5 + 'SALDO_PIUT_KOMP': 'K17_PIUT_KOMPENSASI',
         E6 + 'SALDO_BAHAN': 'ARM_PERS_OPS', E6 + 'KASBON_SALDO': 'ARM_UM_OPS', E6 + 'PIUTANG_KLAIM': 'ARM_PIUTANG_KLAIM', E6 + 'DOCKING_SALDO': 'ARM_DOCKING',
         E6 + 'ASET_UNIT_SALDO': 'ARM_ASET_UNIT',
         'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L1.11.ADP': 'ADP', 'L1.12.PINJAMAN': 'UTANG_BANK', 'L1.12.PREPAID_SALDO': 'PREPAID',
         'L1.12.AKRUAL': 'AKRUAL', 'L1.12.PROVISI': 'PROVISI', 'L1.12.ROU': 'ROU', 'L1.12.LIAB_SEWA': 'LIAB_SEWA', 'L1.14.UM_PEMASOK': 'UM_BELI',
         'L1.14.UTANG_BAHAN': 'UTANG_USAHA', 'L1.14.UTANG_LAIN': 'UTANG_LAIN', 'L1.9.UTANG_GAJI': 'UTANG_GAJI', 'L1.9.UTANG_BPJS': 'UTANG_BPJS',
         'L1.9.UTANG_THR': 'UTANG_THR', 'L1.9.UTANG_BONUS': 'UTANG_BONUS', 'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN', 'L1.13.SALDO_PPN': 'UTANG_PPN',
         'L1.13.UTANG_PPH': 'UTANG_PPH', 'L1.13.PAJAK_TANGGUHAN_SALDO': 'ASET_PAJAK_TANGGUHAN', 'L1.13.MODAL': 'MODAL', 'L1.13.AKUM_OCI': 'AKUM_OCI',
         'L1.13.SALDO_LABA': 'SALDO_LABA'}
KREDIT = {'CKPN', 'AKUM', 'UTANG_BANK', 'AKRUAL', 'PROVISI', 'LIAB_SEWA', 'UTANG_USAHA', 'UTANG_LAIN', 'UM_JUAL', 'K5_JAMINAN', 'K5_UTANG_PUNGUT', 'UTANG_GAJI',
          'UTANG_BPJS', 'UTANG_THR', 'UTANG_BONUS', 'LIAB_IMBALAN', 'UTANG_PPN', 'UTANG_PPH', 'MODAL', 'AKUM_OCI', 'SALDO_LABA', 'K17_PROVISI_PEML'}
KUANTITAS = {E5 + 'STOK_UNIT', E6 + 'STOK_UNIT', E6 + 'UNIT_AKHIR', E6 + 'UNIT_KELOLA'}
TB0d = {}
for id_, idx, v in SA:
    if id_ in KUANTITAS: continue
    a = mapsa[id_]; TB0d[a] = TB0d.get(a, F(0)) + (-F(v) if a in KREDIT else F(v))
laba = sum(TB0d.values())                         # saldo laba pembuka = penyeimbang (kredit)
assert laba > 0, laba
sa('L1.13.SALDO_LABA', '', laba); TB0d['SALDO_LABA'] = -laba
W(MAS + '/saldo_awal.csv', ['id', 'indeks', 'nilai'], SA)
TB0 = [(a, v) for a, v in TB0d.items() if v != 0]
assert sum(v for _, v in TB0) == 0
W(MAS + '/tb_awal.csv', ['akun', 'nilai'], [[a, num(v)] for a, v in TB0])

# ------------------------------------------------------------------ pemeriksaan berkas
di = {r['id']: r for r in rd(OUT + '/DAFTAR-INPUT.csv')}
reg = {}
for f in os.listdir(OUT + '/paket'):
    if f.startswith('registry'): reg.update({r['id']: r for r in rd(OUT + '/paket/' + f)})
diisi_l3 = {}                                       # sel engine -> anggota tetap pada selektor masuk_ke (kosong = semua sel)
for r in reg.values():
    if r['lapis'] == '3' and r['masuk_ke'] and r['tipe'] != 'DIMENSI':
        tuju, _, sel = r['masuk_ke'].partition('[')
        diisi_l3.setdefault(tuju, []).append({kv.split('=')[0]: kv.split('=')[1] for kv in sel.rstrip(']').split(',') if '=' in kv})
lk_ang = {}
for d, lk, a, _ in ang: lk_ang.setdefault(d, {}).setdefault(lk, set()).add(a)
def lingkup(i):                                     # lingkup baris isian: engine baris L2, engine tujuan masuk_ke untuk L3 (tanpa masuk_ke: E5), selain itu L1
    if i.startswith('L2.E'): return i.split('.')[1]
    if i.startswith(K3):
        mk = reg[i]['masuk_ke']
        return mk.split('.')[1] if mk else 'E5'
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
