"""Menulis masukan REKAAN OPS-62 (pengelolaan limbah terpadu rekaan, DUA ENGINE), tiga bulan BP Jan-Mar 2027.

  engine E5 (kapasitas per satuan waktu): fasilitas olah - jalur penimbunan dan insinerasi (lahan urug berizin) dan jalur sortir dan
           daur ulang; satuan kapasitas ton per hari. Pendapatan semua kanal (jasa limbah umum, jasa limbah industri berbahaya,
           material pulihan dan energi) milik engine ini. Blok konsesi E5 dipakai untuk kewajiban lingkungan: provisi penutupan dan
           pasca-penutupan lahan urug (penyisihan menurut volume sel terpakai) dan sanksi lingkungan.
  engine E6 (armada dan trip): armada angkut - truk angkut limbah umum dan truk khusus limbah berbahaya. Armada TIDAK punya pendapatan;
           trip angkut = porsi ton ditagih fasilitas per kanal / muatan per trip (L3.OPS62.TRIP_ANGKUT).
Aliran antar-engine: (1) volume armada digerakkan ton ditagih fasilitas (E5 TAGIH -> E6 VOL_LAYANAN); (2) biaya bersama lapis umum
(SDM langsung, SDM tidak langsung, staf, penyusutan aset pabrik) dibagi PORSI_BERSAMA 55% fasilitas, 45% armada; (3) kanal dipakai
bersama (piutang, CKPN, komisi per kanal di lapis umum membaca L2.IF jumlah kedua engine). Tidak ada penjualan internal.
Lapis umum berangkat dari masukan OPS-40 (engine E5 sama): baris tanpa kanal disalin, sisanya ditulis ulang sesuai skala.
Isian ditulis pada lapis paling khusus (diperiksa di bawah). Paket ini TIDAK punya kunci hitung tangan. Pakai: python3 -I tulis_masukan.py
"""
import csv, os
from fractions import Fraction as F

B = '/home/claude/backtest'
SUMBER = B + '/OPS-40/masukan'
OUT = B + '/OPS-62'
MAS = OUT + '/masukan'
os.makedirs(MAS, exist_ok=True)
T = ['2027-01', '2027-02', '2027-03']
K3, E5, E6 = 'L3.OPS62.', 'L2.E5.', 'L2.E6.'
M9, J = 1000000000, 1000000

# ------------------------------------------------------------------ anggota
TB, SR = 'jalur penimbunan dan insinerasi', 'jalur sortir dan daur ulang'
TP = [TB, SR]
UM, BH, MP = 'jasa limbah umum', 'jasa limbah industri berbahaya', 'material pulihan dan energi'
C = [UM, BH, MP]
RET, SUR = 'retainer bulanan pelanggan', 'surcharge limbah khusus'
KIM, SOL = 'bahan kimia pengolahan', 'solar alat berat'
LP = 'listrik proses'
PEN, SAN = 'penutupan lahan urug', 'sanksi lingkungan'
TU, TK = 'truk angkut limbah umum', 'truk khusus limbah berbahaya'
V = [TU, TK]
BBM, BAN = 'BBM', 'ban dan pelumas'
BASIS = {TB: 'BULANAN', SR: 'JAM'}
G5 = ['SDM tidak langsung', 'staf operasi', 'penyusutan aset operasi', 'listrik fasilitas', 'air dan utilitas', 'pemeliharaan peralatan', 'pemeliharaan bangunan',
      'kebersihan dan keamanan', 'keselamatan dan mutu', 'asuransi operasi']        # urutan SUSUN_g E5
G6 = ['sdm tidak langsung', 'staf armada', 'penyusutan armada', 'asuransi armada', 'izin dan uji berkala', 'pemeliharaan pool', 'telematika', 'utilitas pool',
      'rumah tangga pool']                                                            # urutan SUSUN_g E6
GANTI = {'bangunan gudang berpendingin': 'sel penimbunan dan lahan urug', 'mesin pendingin': 'insinerator dan instalasi olah', 'rak dan pendingin baru': 'alat berat baru',
         'forklift sewa': 'ekskavator sewa'}


def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)


def num(v):
    v = F(v) if not isinstance(v, F) else v
    if v.denominator == 1: return str(v.numerator)
    return f"{float(v):.12f}".rstrip('0').rstrip('.')


def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())


def ganti(idx):
    for a, b in GANTI.items(): idx = idx.replace('=' + a, '=' + b)
    return idx


rd = lambda f: list(csv.DictReader(open(f, encoding='utf-8')))
ang40 = rd(SUMBER + '/anggota.csv'); is40 = rd(SUMBER + '/isian.csv')

W(MAS + '/periode.csv', ['periode', 'hari_kalender', 'status'], [[t, d, 'BP'] for t, d in zip(T, (31, 28, 31))])
ang = [['c', 'L1', c, ''] for c in C]                                     # kanal bersama: daftar lapis umum = daftar tiap engine
ang += [['t', 'E5', t, f'L2.E5.BASIS_UPAH={BASIS[t]}'] for t in TP] + [['c', 'E5', c, ''] for c in C] + [['q', 'E5', q, ''] for q in (RET, SUR)]
ang += [['m', 'E5', m, ''] for m in (KIM, SOL)] + [['j', 'E5', LP, '']] + [['o', 'E5', o, ''] for o in (PEN, SAN)] + [['g', 'E5', g, ''] for g in G5]
ang += [['v', 'E6', v, ''] for v in V] + [['c', 'E6', c, ''] for c in C] + [['m', 'E6', m, ''] for m in (BBM, BAN)] + [['g', 'E6', g, ''] for g in G6]
for a in ang40:                                                           # dimensi lapis umum dari OPS-40, aset dan sewa dinamai ulang
    if a['lingkup'] == 'E5': continue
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
TULIS_ULANG = ('L1.8.', 'L1.14.', 'L1.11.', 'L1.12.JENIS', 'L1.12.BUNGA_PCT', 'L1.12.ANGSURAN', 'L1.12.PLAFON', 'L1.12.KAS_MIN', 'L1.12.PREPAID_BAYAR',
               'L1.12.BAYAR_SEWA', 'L1.13.PORSI_KENA_PPN', 'L1.13.PORSI_PPN_MASUKAN', 'L1.13.PPH25', 'L1.13.DIVIDEN', 'L1.13.BAYAR_PPH29', 'L1.13.KOREKSI',
               'L1.13.PAJAK_TANGGUHAN_SALDO', 'L1.9.HC_DASAR', 'L1.9.GAJI_POKOK', 'L1.9.TUNJANGAN', 'L1.9.TARIF_JAM_HARIAN', 'L1.9.IMBALAN_KERJA',
               'L1.9.BAYAR_PESANGON', 'L1.9.UKUR_ULANG', 'L1.10.', 'L1.18.BIAYA_BERSAMA', 'L1.12.PROVISI_BEBAN', 'L1.12.PROVISI_PAKAI', 'L1.15.LAIN_LAIN',
               'L1.15.PDPT_BUNGA')
for r in is40:
    if not r['id'].startswith('L1.') or r['id'].startswith(TULIS_ULANG): continue
    add(r['id'], ganti(r['indeks']), r['periode'], r['nilai'])
SDM = {'LANGSUNG': (72, 4800000, 600000), 'TIDAK_LANGSUNG': (14, 4500000, 500000), 'STAF_PABRIK': (8, 9000000, 1500000), 'JUAL': (4, 8000000, 1500000),
       'UMUM': (12, 11000000, 2500000)}
for k, (hc, gp, tj) in SDM.items():
    add('L1.9.HC_DASAR', ix(k=k), '*', hc); add('L1.9.GAJI_POKOK', ix(k=k), '*', gp); add('L1.9.TUNJANGAN', ix(k=k), '*', tj)
add('L1.9.TARIF_JAM_HARIAN', '', '*', 25000)
for t in T: add('L1.9.IMBALAN_KERJA', '', t, 25 * J)
add('L1.9.BAYAR_PESANGON', '', '2027-02', 40 * J); add('L1.9.UKUR_ULANG', '', '2027-03', 15 * J)
D = 'd=keuangan dan umum'
for g, v in (('SEWA_KANTOR', 30 * J), ('UTIL_KANTOR', 12 * J), ('PROFESIONAL', 85 * J), ('ATK', 6 * J), ('TI', 25 * J), ('KOMUNIKASI', 9 * J),
             ('PERJALANAN', 15 * J), ('IZIN', 20 * J), ('ASURANSI', 8 * J), ('BANK', 4 * J)):
    add(f'L1.10.{g}_DASAR', D, '*', v)
for t in T: add('L1.18.BIAYA_BERSAMA', '', t, 200 * J)
add('L1.12.PROVISI_BEBAN', '', '2027-02', 60 * J); add('L1.12.PROVISI_PAKAI', '', '2027-03', 25 * J)   # klaim warga sekitar lokasi
add('L1.15.LAIN_LAIN', '', '2027-02', 12 * J)
for t in T: add('L1.15.PDPT_BUNGA', '', t, 9 * J)
# beban penjualan per kanal (kanal bersama kedua engine): komisi pialang material, promosi; tanpa ongkos kirim (armada sendiri di beban pokok)
add('L1.8.KOMISI_PCT', ix(c=MP), '*', 0.02)
addb('L1.8.PROMOSI_DASAR', '', (20 * J, 15 * J, 20 * J))
for c, ck, dso, ppn in ((UM, 0.02, 45, 1), (BH, 0.01, 30, 1), (MP, 0.005, 14, 1)):
    add('L1.14.CKPN_PCT', ix(c=c), '*', ck); add('L1.14.DSO', ix(c=c), '*', dso); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', ppn)
add('L1.13.PORSI_PPN_MASUKAN', '', '*', 0.9)
add('L1.14.DPO_BAHAN', '', '*', 30); add('L1.14.DPO_LAIN', '', '*', 25)
ASET = {  # tujuan, umur, nilai sisa, tgl, harga awal, akum awal
    'sel penimbunan dan lahan urug': ('PABRIK', 120, None, '2022-01', 60 * M9, 30 * M9),
    'insinerator dan instalasi olah': ('PABRIK', 180, 1200 * J, '2023-01', 36 * M9, 9280 * J),
    'alat berat baru': ('PABRIK', 96, 200 * J, None, None, None),
    'kendaraan operasional': ('JUAL', 96, 100 * J, '2023-01', 900 * J, 400 * J),
    'peralatan kantor': ('UMUM', 48, None, '2025-01', 600 * J, 300 * J)}
for a, (tj, um, ns, tg, ha, ak) in ASET.items():
    add('L1.11.TUJUAN', ix(a=a), '*', tj); add('L1.11.UMUR', ix(a=a), '*', um)
    if ns: add('L1.11.NILAI_SISA', ix(a=a), '*', ns)
    if tg: add('L1.11.TGL', ix(a=a), '*', tg); add('L1.11.HARGA_AWAL', ix(a=a), '*', ha); add('L1.11.AKUM_AWAL', ix(a=a), '*', ak)
add('L1.11.CAPEX', ix(a='alat berat baru'), '2027-01', 2400 * J); add('L1.11.CAPEX', ix(a='alat berat baru'), '2027-02', 1200 * J)
add('L1.11.BULAN_SIAP', ix(a='alat berat baru'), '*', '2027-03')
add('L1.11.BULAN_LEPAS', ix(a='kendaraan operasional'), '*', '2027-03'); add('L1.11.HASIL_JUAL', ix(a='kendaraan operasional'), '2027-03', 550 * J)
add('L1.12.PREPAID_BAYAR', '', '2027-01', 480 * J)                    # premi asuransi pencemaran dan aset setahun
for t in ('2027-02', '2027-03'): add('L1.12.BAYAR_SEWA', ix(l='ekskavator sewa'), t, 45 * J)
for f, jn, bg in (('kredit investasi', 'BERJANGKA', 0.095), ('rekening koran', 'REVOLVER', 0.11)):
    add('L1.12.JENIS', ix(f=f), '*', jn); add('L1.12.BUNGA_PCT', ix(f=f), '*', bg)
for t in T: add('L1.12.ANGSURAN', ix(f='kredit investasi'), t, 600 * J)
add('L1.12.PLAFON', ix(f='rekening koran'), '*', 10 * M9); add('L1.12.KAS_MIN', '', '*', 3 * M9)
for t in T: add('L1.13.PPH25', '', t, 300 * J); add('L1.13.KOREKSI', '', t, 25 * J)
for t, v in zip(T, (320 * J, 330 * J, 345 * J)): add('L1.13.PAJAK_TANGGUHAN_SALDO', '', t, v)
add('L1.13.BAYAR_PPH29', '', '2027-03', 450 * J); add('L1.13.DIVIDEN', '', '2027-03', 2 * M9)
for t, v in zip(T, (1950 * J, 2000 * J, 2050 * J)): add('L1.12.KAS_DIBATASI_LAIN', '', t, v)   # dana jaminan reklamasi, saldo akhir bulan

# ================================================================== ENGINE E5 (fasilitas olah) - lapis khusus lebih dahulu
# Februari sepi (bulan pendek, curah hujan tinggi menurunkan setoran) -> utilisasi di bawah normal, kapasitas menganggur
TON = {(TB, UM): (7600, 6000, 8200), (TB, BH): (1500, 1100, 1700), (SR, UM): (2800, 2300, 3100), (SR, MP): (900, 800, 1000)}
for (t, c), vs in TON.items(): addb(K3 + 'TON_DITERIMA', ix(t=t, c=c), vs)
for (t, c), v in {(TB, UM): 0.01, (TB, BH): 0.03, (SR, UM): 0.02}.items(): add(K3 + 'TOLAK_PCT', ix(t=t, c=c), '*', v)
for (t, c), v in {(TB, UM): 280000, (TB, BH): 2200000, (SR, UM): 250000, (SR, MP): 1200000}.items(): add(K3 + 'TARIF_TON', ix(t=t, c=c), '*', v)
add(K3 + 'POTONGAN_KHUSUS_PCT', ix(t=TB, c=BH), '*', 0.05)
add(K3 + 'SENGKETA_PCT', ix(t=TB, c=UM), '*', 0.005); add(K3 + 'SENGKETA_PCT', ix(t=TB, c=BH), '*', 0.01)
add(E5 + 'MIN_TAGIH', ix(t=TB, c=UM), '*', 6500)                        # kontrak kota: minimum 6.500 ton per bulan (berlaku di Februari)
add(K3 + 'UNIT_JALUR', ix(t=TB), '*', 2); add(K3 + 'UNIT_JALUR', ix(t=SR), '*', 1)
add(K3 + 'TON_PER_JALUR_HARI', ix(t=TB), '*', 200); add(K3 + 'TON_PER_JALUR_HARI', ix(t=SR), '*', 150)
addb(K3 + 'HARI_JALUR_HENTI', ix(t=TB), (1, 3, 1)); add(K3 + 'HARI_JALUR_HENTI', ix(t=SR), '*', 2)
add(K3 + 'UTIL_NORMAL', '', '*', 0.75)
add(K3 + 'INTENSITAS_TAGIHAN', ix(q=RET, t=TB), '*', 0.0015); add(K3 + 'INTENSITAS_TAGIHAN', ix(q=RET, t=SR), '*', 0.0015)
add(K3 + 'INTENSITAS_TAGIHAN', ix(q=SUR, t=TB), '*', 1)
add(K3 + 'TARIF_KOMPONEN', ix(q=RET, c=UM), '*', 15 * J); add(K3 + 'TARIF_KOMPONEN', ix(q=RET, c=BH), '*', 15 * J)
add(K3 + 'TARIF_KOMPONEN', ix(q=SUR, c=BH), '*', 100000)
add(K3 + 'PORSI_UANG_MUKA', ix(c=BH), '*', 0.2); add(K3 + 'MASA_UANG_MUKA', ix(c=BH), '*', 3)
add(K3 + 'HARI_BELUM_BERNOTA', ix(c=UM), '*', 5); add(K3 + 'HARI_BELUM_BERNOTA', ix(c=BH), '*', 7)
add(K3 + 'PUNGUT_TITIPAN', ix(c=UM), '*', 0.02)
add(K3 + 'PORSI_BERSAMA_E5', '', '*', 0.55)
add(K3 + 'JAM_ORANG_JALUR', ix(t=TB), '*', 0.08); add(K3 + 'JAM_ORANG_JALUR', ix(t=SR), '*', 0.25)
for t in TP: add(K3 + 'BASIS_UPAH_FASILITAS', ix(t=t), '*', BASIS[t])
add(K3 + 'JAM_ALAT_JALUR', ix(t=TB), '*', 0.01); add(K3 + 'JAM_ALAT_JALUR', ix(t=SR), '*', 0.006)
for (t, m), v in {(TB, KIM): 1.2, (SR, KIM): 0.3, (TB, SOL): 1.5, (SR, SOL): 0.8}.items(): add(K3 + 'PAKAI_BAHAN_TON', ix(t=t, m=m), '*', v)
add(K3 + 'HARGA_BAHAN_OLAH', ix(m=KIM), '*', 18000); addb(K3 + 'HARGA_BAHAN_OLAH', ix(m=SOL), (13500, 13500, 14000))
add(K3 + 'STOK_BAHAN_OLAH', ix(m=KIM), '*', 20); add(K3 + 'STOK_BAHAN_OLAH', ix(m=SOL), '*', 7)
for k, v in (('LISTRIK_FASILITAS', 180 * J), ('PEML_ALAT_FASILITAS', 220 * J), ('PEML_AREA', 90 * J), ('KOREKTIF_LINDI', 120 * J),
             ('PEMANTAUAN_LINGKUNGAN', 60 * J), ('ASURANSI_FASILITAS', 45 * J)):
    add(K3 + k, '', '*', v)
# lahan urug, provisi penutupan, sanksi
add(K3 + 'KAPASITAS_URUG_TOTAL', '', '*', 1500000); add(K3 + 'KEPADATAN_URUG', '', '*', 0.9)
add(K3 + 'PORSI_TIMBUN', '', '*', 0.6); add(K3 + 'RESIDU_SORTIR_PCT', '', '*', 0.3)
add(K3 + 'ESTIMASI_PENUTUPAN', '', '*', 45 * M9); add(K3 + 'DISKONTO_PENUTUPAN', '', '*', 0.08)
add(K3 + 'PEKERJAAN_PENUTUPAN', '', '2027-03', 350 * J)
add(K3 + 'HARI_SANKSI', '', '2027-02', 2); add(K3 + 'NILAI_SANKSI', '', '*', 75 * J)
# engine E5: hanya sel tanpa pengisi lapis khusus
add(E5 + 'LUAS_UNIT', ix(t=TB), '*', 40000); add(E5 + 'LUAS_UNIT', ix(t=SR), '*', 6000)
add(E5 + 'JAM_ORANG_HARI', '', '*', 8); add(E5 + 'HC_HARIAN', '', '*', 10)
add(E5 + 'ENERGI_UNIT', ix(t=TB, j=LP), '*', 25); add(E5 + 'ENERGI_UNIT', ix(t=SR, j=LP), '*', 8)
add(E5 + 'HARGA_ENERGI', ix(j=LP), '*', 1500)
add(E5 + 'POOL_AIR_DASAR', '', '*', 20 * J)
for g, v in {'LISTRIK': 150000, 'AIR': 2000, 'PEML_ALAT': 80000}.items(): add(E5 + f'POOL_{g}_TARIF', '', '*', v)   # listrik, alat per jam alat; air per ton terjual
for g, v in {'SDM tidak langsung': 0.2, 'listrik fasilitas': 0.5, 'air dan utilitas': 0.4, 'pemeliharaan peralatan': 0.3, 'kebersihan dan keamanan': 0.3}.items():
    add(E5 + 'POOL_VAR_PCT', ix(g=g), '*', v)
add(E5 + 'DEPOSIT_TERIMA', ix(c=BH), '2027-01', 300 * J); add(E5 + 'DEPOSIT_KEMBALI', ix(c=BH), '2027-03', 100 * J)
add(E5 + 'DEPOSIT_POTONG', ix(c=BH), '2027-02', 20 * J)               # jaminan dipotong atas limbah tak sesuai manifest
addb(E5 + 'BEBAN_JUAL_LAIN', ix(c=MP), (15 * J, 12 * J, 16 * J))       # biaya uji mutu material untuk pembeli

# ================================================================== ENGINE E6 (armada angkut) - lapis khusus lebih dahulu
for (v, c), x in {(TU, UM): 0.65, (TU, MP): 0.5, (TK, BH): 0.8}.items(): add(K3 + 'PORSI_ANGKUT', ix(v=v, c=c), '*', x)
for (v, c), x in {(TU, UM): 8, (TU, MP): 10, (TK, BH): 6}.items(): add(K3 + 'MUATAN_TON_TRIP', ix(v=v, c=c), '*', x)
add(K3 + 'KAP_MUATAN_TON', ix(v=TU), '*', 10); add(K3 + 'KAP_MUATAN_TON', ix(v=TK), '*', 8)
add(K3 + 'PORSI_SUBKON_ANGKUT', ix(v=TU, c=UM), '*', 0.1); add(K3 + 'TARIF_VENDOR_TRIP', ix(v=TU, c=UM), '*', 1400000)
add(K3 + 'TRIP_PER_UNIT_HARI', ix(v=TU), '*', 2); add(K3 + 'TRIP_PER_UNIT_HARI', ix(v=TK), '*', 1.5)
add(K3 + 'HARI_SERVIS', ix(v=TU), '*', 2); add(K3 + 'HARI_SERVIS', ix(v=TK), '*', 2)
add(K3 + 'HARI_LIBUR_ANGKUT', ix(v=TU), '*', 4)
for (v, c), x in {(TU, UM): 45, (TU, MP): 60, (TK, BH): 120}.items(): add(K3 + 'KM_PER_TRIP', ix(v=v, c=c), '*', x)
add(K3 + 'KOSONG_KM_PCT', ix(v=TU), '*', 0.45); add(K3 + 'KOSONG_KM_PCT', ix(v=TK), '*', 0.5)
add(K3 + 'LITER_PER_KM', ix(v=TU), '*', 0.33); add(K3 + 'LITER_PER_KM', ix(v=TK), '*', 0.4)
add(K3 + 'BAN_PER_KM', ix(v=TU), '*', 0.004); add(K3 + 'BAN_PER_KM', ix(v=TK), '*', 0.005)
add(K3 + 'KELOMPOK_INPUT_ARMADA', ix(m=BBM), '*', 'BBM'); add(K3 + 'KELOMPOK_INPUT_ARMADA', ix(m=BAN), '*', 'PERAWATAN')
addb(K3 + 'HARGA_BBM', '', (12500, 12500, 13000)); add(K3 + 'HARGA_BAN', '', '*', 250000)
add(K3 + 'STOK_INPUT_ARMADA', ix(m=BBM), '*', 4); add(K3 + 'STOK_INPUT_ARMADA', ix(m=BAN), '*', 30)
add(K3 + 'SERVIS_PER_KM', ix(v=TU), '*', 900); add(K3 + 'SERVIS_PER_KM', ix(v=TK), '*', 1300)
add(K3 + 'SERVIS_BULANAN', ix(v=TU), '*', 1500000); add(K3 + 'SERVIS_BULANAN', ix(v=TK), '*', 2500000)
add(K3 + 'RETRIBUSI_TRIP', ix(v=TU, c=UM), '*', 25000); add(K3 + 'RETRIBUSI_TRIP', ix(v=TK, c=BH), '*', 80000)
for (v, c), x in {(TU, UM): 75000, (TU, MP): 90000, (TK, BH): 200000}.items(): add(K3 + 'UANG_JALAN_TRIP', ix(v=v, c=c), '*', x)
add(K3 + 'AWAK_PER_UNIT', ix(v=TU), '*', 2.5); add(K3 + 'AWAK_PER_UNIT', ix(v=TK), '*', 2)
for (v, c), x in {(TU, UM): 40000, (TU, MP): 40000, (TK, BH): 120000}.items(): add(K3 + 'PREMI_LEMBUR_TRIP', ix(v=v, c=c), '*', x)
add(K3 + 'ASURANSI_ARMADA', ix(v=TU), '*', 18 * J); add(K3 + 'ASURANSI_ARMADA', ix(v=TK), '*', 30 * J)
add(K3 + 'IZIN_UJI_ARMADA', '', '*', 35 * J); add(K3 + 'BENGKEL_ARMADA', '', '*', 60 * J)
add(K3 + 'UNIT_BARU', ix(v=TK), '2027-02', 2); add(K3 + 'HARGA_UNIT_BARU', ix(v=TK), '*', 1400 * J); add(K3 + 'UMUR_UNIT_BARU', ix(v=TK), '*', 96)
add(K3 + 'PORSI_BERSAMA_E6', '', '*', 0.45)
add(K3 + 'KAP_NORMAL_ARMADA', '', '*', 0.8)
# engine E6: hanya sel tanpa pengisi lapis khusus
add(E6 + 'HC_HARIAN', '', '*', 6); add(E6 + 'JAM_ORANG_LAYANAN', ix(v=TU, c=UM), '*', 1)     # kenek harian per trip
add(E6 + 'SELISIH_PAKAI', ix(m=BBM), '*', 0.03); add(E6 + 'PORSI_ENERGI', ix(m=BBM), '*', 1)
add(E6 + 'HARI_KASBON', '', '*', 3)
add(E6 + 'DARURAT', ix(v=TU), '2027-02', 45 * J); add(E6 + 'KLAIM_PULIH_PCT', ix(v=TU), '*', 0.6); add(E6 + 'HARI_KLAIM', '', '*', 30)
add(E6 + 'DOCKING_BAYAR', ix(v=TK), '2027-03', 180 * J); add(E6 + 'INTERVAL_DOCKING', ix(v=TK), '*', 24); add(E6 + 'DOCKING_SISA_UMUR', ix(v=TK), '*', 15)
add(E6 + 'UNIT_SISA_UMUR', ix(v=TU), '*', 72); add(E6 + 'UNIT_SISA_UMUR', ix(v=TK), '*', 60)
add(E6 + 'UNIT_LEPAS', ix(v=TU), '2027-03', 1); add(E6 + 'UNIT_LEPAS_KELOLA', ix(v=TU), '2027-03', 1); add(E6 + 'HASIL_LEPAS_UNIT', ix(v=TU), '*', 150 * J)
for g, v in {'TELEMATIKA': 12 * J, 'UTILITAS': 15 * J, 'RT': 8 * J}.items(): add(E6 + f'POOL_{g}_DASAR', '', '*', v)
add(E6 + 'POOL_BENGKEL_TARIF', '', '*', 20000); add(E6 + 'POOL_UTILITAS_TARIF', '', '*', 5000)     # per unit-hari siap
for g, v in {'sdm tidak langsung': 0.2, 'pemeliharaan pool': 0.4, 'utilitas pool': 0.5}.items(): add(E6 + 'POOL_VAR_PCT', ix(g=g), '*', v)
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ------------------------------------------------------------------ saldo awal dan neraca saldo pembuka 31 Des 2026
SA = []
def sa(id_, idx, v): SA.append([id_, idx, num(v)])
sa('L1.15.KAS', '', 6 * M9)
PIUT = {UM: (4500 * J, 0.02), BH: (3400 * J, 0.01), MP: (500 * J, 0.005)}
for c, (p, ck) in PIUT.items(): sa('L1.14.PIUTANG', ix(c=c), p); sa('L1.14.CKPN_SALDO', ix(c=c), F(p) * F(str(ck)))
STOK5 = {KIM: (7700, 7700 * 18000), SOL: (3700, 3700 * 13500)}
for m, (u, v) in STOK5.items(): sa(E5 + 'STOK_UNIT', ix(m=m), u); sa(E5 + 'SALDO_BAHAN', ix(m=m), v)
for c, ak, mk, dp, pg in ((UM, 470 * J, 0, 0, 60 * J), (BH, 770 * J, 1300 * J, 800 * J, 0), (MP, 0, 0, 0, 0)):
    sa(E5 + 'ASET_KONTRAK', ix(c=c), ak); sa(E5 + 'SALDO_MUKA', ix(c=c), mk); sa(E5 + 'SALDO_DEPOSIT', ix(c=c), dp); sa(E5 + 'SALDO_PUNGUT', ix(c=c), pg)
sa(E5 + 'SALDO_PROVISI', ix(o=PEN), 6500 * J); sa(E5 + 'SALDO_PROVISI', ix(o=SAN), 0)
UNIT0 = {TU: (18, 6480 * J, 0), TK: (6, 4200 * J, 150 * J)}           # unit, nilai buku unit kelolaan, saldo docking
for v, (u, nb, dk) in UNIT0.items():
    sa(E6 + 'UNIT_AKHIR', ix(v=v), u); sa(E6 + 'UNIT_KELOLA', ix(v=v), u); sa(E6 + 'ASET_UNIT_SALDO', ix(v=v), nb); sa(E6 + 'DOCKING_SALDO', ix(v=v), dk)
STOK6 = {BBM: (5200, 5200 * 12400), BAN: (430, 430 * 245000)}
for m, (u, v) in STOK6.items(): sa(E6 + 'STOK_UNIT', ix(m=m), u); sa(E6 + 'SALDO_BAHAN', ix(m=m), v)
sa(E6 + 'KASBON_SALDO', '', 25 * J); sa(E6 + 'PIUTANG_KLAIM', '', 0)
for a, (tj, um, ns, tg, ha, akm) in ASET.items():
    sa('L1.11.HARGA', ix(a=a), ha or 0); sa('L1.11.AKUM', ix(a=a), akm or 0); sa('L1.11.ADP', ix(a=a), 0)
sa('L1.12.PINJAMAN', ix(f='kredit investasi'), 30 * M9); sa('L1.12.PINJAMAN', ix(f='rekening koran'), 0)
sa('L1.12.ROU', ix(l='ekskavator sewa'), 0); sa('L1.12.LIAB_SEWA', ix(l='ekskavator sewa'), 0)
sa('L1.12.KAS_DIBATASI_LAIN', '', 1900 * J)
sa('L1.12.PREPAID_SALDO', '', 120 * J); sa('L1.12.AKRUAL', '', 900 * J); sa('L1.12.PROVISI', '', 150 * J)
sa('L1.14.UTANG_BAHAN', '', 950 * J); sa('L1.14.UTANG_LAIN', '', 1100 * J)
for k, (hc, gp, tj) in SDM.items():
    du = gp + tj
    sa('L1.9.UTANG_GAJI', ix(k=k), round(hc * du * F(4, 31))); sa('L1.9.UTANG_BPJS', ix(k=k), round(hc * du * F(11, 100) * F(12, 31)))
    sa('L1.9.UTANG_THR', ix(k=k), round(hc * du * F(9, 12))); sa('L1.9.UTANG_BONUS', ix(k=k), 0)
sa('L1.9.LIAB_IMBALAN', '', 3 * M9)
sa('L1.13.SALDO_PPN', '', 450 * J); sa('L1.13.UTANG_PPH', '', 450 * J); sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', 310 * J)
sa('L1.13.MODAL', '', 30 * M9); sa('L1.13.AKUM_OCI', '', 0)
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', E5 + 'SALDO_BAHAN': 'PERS_BAHAN', E5 + 'ASET_KONTRAK': 'K5_ASET_KONTRAK',
         E5 + 'SALDO_MUKA': 'UM_JUAL', E5 + 'SALDO_DEPOSIT': 'K5_JAMINAN', E5 + 'SALDO_PUNGUT': 'K5_UTANG_PUNGUT', E5 + 'SALDO_PROVISI': 'K17_PROVISI_PEML',
         E6 + 'SALDO_BAHAN': 'ARM_PERS_OPS', E6 + 'KASBON_SALDO': 'ARM_UM_OPS', E6 + 'PIUTANG_KLAIM': 'ARM_PIUTANG_KLAIM', E6 + 'DOCKING_SALDO': 'ARM_DOCKING',
         E6 + 'ASET_UNIT_SALDO': 'ARM_ASET_UNIT',
         'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L1.11.ADP': 'ADP', 'L1.12.PINJAMAN': 'UTANG_BANK', 'L1.12.PREPAID_SALDO': 'PREPAID',
         'L1.12.AKRUAL': 'AKRUAL', 'L1.12.PROVISI': 'PROVISI', 'L1.12.ROU': 'ROU', 'L1.12.LIAB_SEWA': 'LIAB_SEWA', 'L1.12.KAS_DIBATASI_LAIN': 'KAS_DIBATASI_LAIN',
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
def lingkup(i):                                     # lingkup baris isian: engine baris L2, engine tujuan masuk_ke atau pemakai untuk L3, selain itu L1
    if i.startswith('L2.E'): return i.split('.')[1]
    if i.startswith(K3):
        mk = reg[i]['masuk_ke']
        if mk: return mk.split('.')[1]
        return 'E6' if i in (K3 + 'PORSI_ANGKUT',) else 'E5'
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
