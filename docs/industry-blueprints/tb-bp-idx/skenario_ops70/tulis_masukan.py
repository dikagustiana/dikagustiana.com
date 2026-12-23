"""Menulis masukan REKAAN OPS-70 (platform belanja daring dengan ritel sendiri dan marketplace, DUA ENGINE), tiga bulan BP Jan-Mar 2027.

  engine E1 (perdagangan dan distribusi): ritel sendiri (first party). Tiga kategori barang dagang (barang konsumen cepat laku,
     elektronik dan rumah tangga, fashion dan perlengkapan) dijual lewat dua kanal penjualan langsung (situs dan aplikasi; siaran
     langsung dan homeshop). Gudang pemenuhan sendiri lima aktivitas; kirim lewat kurir pihak ketiga, sebagian pesanan siaran langsung
     dengan van sendiri. Elektronik diimpor (harga USD, bea masuk) dan sebagian persediaannya dibiayai pemberi pinjaman.
  engine E12 (perantara): marketplace penjual pihak ketiga, dua kategori (barang konsumen; elektronik dan rumah tangga) berperan AGEN
     (komisi, biaya layanan, dana penjual ditampung di rekening penampung), dan jasa iklan penjual berperan PRINSIPAL (bruto per seribu
     tayang, biaya penayangan di beban pokok, saldo iklan prabayar sebagai uang muka pelanggan).
Aliran antar-engine: (1) penjualan internal: 12% jasa iklan penjual dibeli ritel sendiri (`L2.E12.PORSI_INTERNAL[c=iklan penjual]`),
dieliminasi di lapis umum; (2) biaya bersama lapis umum (SDM langsung, SDM tidak langsung, staf operasi, penyusutan operasi) dibagi 60%
ritel, 40% marketplace; (3) kanal: lapis umum memakai gabungan lima kanal kedua engine (piutang mitra pembayaran, CKPN, komisi, PPN,
program dagang per kanal). Kepemilikan kanal: kanal penjualan langsung hanya di lingkup E1, kanal marketplace dan iklan hanya di E12.
Lapis umum berangkat dari masukan OPS-31 (E1): baris tanpa kanal disalin, besaran SDM, aset, piutang, pinjaman, pajak ditulis ulang.
Isian ditulis pada lapis paling khusus (sel engine yang diisi lapis 3 lewat masuk_ke tidak diisi langsung; diperiksa di bawah).
Paket ini TIDAK punya kunci hitung tangan. Pakai: python3 -I tulis_masukan.py
"""
import csv, os
from fractions import Fraction as F

B = '/home/claude/backtest'
SUMBER = B + '/OPS-31/masukan'
OUT = B + '/OPS-70'
MAS = OUT + '/masukan'
os.makedirs(MAS, exist_ok=True)
T = ['2027-01', '2027-02', '2027-03']
HK = (31, 28, 31)
K3, E1, E12 = 'L3.OPS70.', 'L2.E1.', 'L2.E12.'

SITUS, LIVE = 'penjualan langsung situs dan aplikasi', 'penjualan langsung siaran langsung dan homeshop'
MPK, MPE, IKL = 'marketplace barang konsumen', 'marketplace elektronik dan rumah tangga', 'iklan penjual'
C1, C12 = [SITUS, LIVE], [MPK, MPE, IKL]
FM, EL, FS = 'barang konsumen cepat laku', 'elektronik dan rumah tangga', 'fashion dan perlengkapan'
P1 = [FM, EL, FS]
UT, LK = 'pemasok utama', 'pemasok lokal'
R1 = [UT, LK]
TER, SIM, AMB, MUA, RET = 'terima', 'simpan', 'ambil dan kemas', 'muat dan kirim', 'retur'
S1 = [TER, SIM, AMB, MUA, RET]
BASIS = {TER: 'BORONG', SIM: 'BULANAN', AMB: 'JAM', MUA: 'BULANAN', RET: 'JAM'}
JASA = 'jasa pemenuhan untuk penjual'
G1 = ['upah tidak langsung', 'gaji staf gudang dan toko', 'penyusutan gudang toko dan armada', 'listrik gudang dan toko', 'air dan utilitas gudang',
      'pemeliharaan alat angkut dan rak', 'pemeliharaan bangunan gudang dan toko', 'keamanan dan kebersihan', 'pengendalian mutu tanggal kedaluwarsa dan opname',
      'asuransi persediaan dan gudang']                                   # urutan SUSUN_g engine E1 (catatan L3.OPS70.POOL_E1)
G12 = ['upah tidak langsung', 'gaji staf layanan', 'penyusutan ruang dan peralatan layanan', 'sistem reservasi dan distribusi', 'pusat layanan pelanggan',
       'biaya tetap gerbang pembayaran dan bank', 'pemeliharaan platform dan konten', 'asuransi dan jaminan usaha perjalanan', 'utilitas dan perawatan ruang layanan']
SRV, DAT = 'server dan penayangan iklan', 'data dan pengukuran iklan'   # komponen biaya langsung iklan (m, lingkup E12)


def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)


def num(v):
    v = F(v)
    if v.denominator == 1: return str(v.numerator)
    return f"{float(v):.12f}".rstrip('0').rstrip('.')


def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())


rd = lambda f: list(csv.DictReader(open(f, encoding='utf-8')))
ang31 = rd(SUMBER + '/anggota.csv'); is31 = rd(SUMBER + '/isian.csv')

# ---------------------------------------------------------------- periode, anggota (PER LINGKUP)
W(MAS + '/periode.csv', ['periode', 'hari_kalender', 'status'], [[t, d, 'BP'] for t, d in zip(T, HK)])
ang = [['c', 'L1', c, ''] for c in C1 + C12]
ang += [['p', 'E1', p, ''] for p in P1] + [['c', 'E1', c, ''] for c in C1] + [['r', 'E1', r, ''] for r in R1]
ang += [['s', 'E1', s, f'L2.E1.BASIS_UPAH={BASIS[s]}'] for s in S1] + [['v', 'E1', JASA, '']] + [['g', 'E1', g, ''] for g in G1]
ang += [['c', 'E12', c, ''] for c in C12] + [['w', 'E12', w, ''] for w in ('AGEN', 'PRINSIPAL')] + [['m', 'E12', m, ''] for m in (SRV, DAT)]
ang += [['g', 'E12', g, ''] for g in G12]
ASET = {  # tujuan, umur (bulan), nilai sisa, tgl perolehan, harga awal, akum awal
    'rak dan konveyor gudang pemenuhan': ('PABRIK', 120, 300000000, '2022-01', 4800000000, 2250000000),
    'server dan perangkat platform': ('PABRIK', 48, None, '2025-01', 3600000000, 1800000000),
    'van pengiriman': ('PABRIK', 96, 120000000, '2024-07', 1200000000, 337500000),
    'sistem sortir otomatis': ('PABRIK', 96, 100000000, None, None, None),
    'kendaraan pemasaran': ('JUAL', 96, 48000000, '2023-01', 240000000, 96000000),
    'peralatan kantor': ('UMUM', 48, None, '2025-07', 600000000, 225000000)}
for a in ang31:                                    # k, u, d, f dari OPS-31; a dan l ditulis ulang
    if a['lingkup'] != 'L1' or a['dimensi'] in 'acl': continue
    ang.append([a['dimensi'], a['lingkup'], a['anggota'], a['atribut']])
for a, (tj, *_) in ASET.items(): ang.append(['a', 'L1', a, f'L1.11.TUJUAN={tj}'])
SEWA = 'gudang pemenuhan tambahan'
ang.append(['l', 'L1', SEWA, 'L1.12.TUJUAN_SEWA=PABRIK'])
W(MAS + '/anggota.csv', ['dimensi', 'lingkup', 'anggota', 'atribut'], ang)
D = 'keuangan dan umum'

# ---------------------------------------------------------------- isian
IS = []
def add(id_, idx, per, v): IS.append([id_, idx, per, v if isinstance(v, str) else num(v)])
def addb(id_, idx, vs):                         # isian per bulan; sama semua bulan -> '*'
    if len(set(vs)) == 1: add(id_, idx, '*', vs[0])
    else:
        for t, v in zip(T, vs):
            if v is not None: add(id_, idx, t, v)

# lapis umum: salin OPS-31 kecuali baris berkanal, berskala, dan register aset/sewa/pinjaman
TULIS_ULANG = ('L1.8.', 'L1.14.', 'L1.11.', 'L1.12.TUJUAN_SEWA', 'L1.12.MULAI_SEWA', 'L1.12.MASA_SEWA', 'L1.12.DISKONTO', 'L1.12.BAYAR_SEWA',
               'L1.12.PREPAID_BAYAR', 'L1.12.PROVISI_BEBAN', 'L1.12.PROVISI_PAKAI', 'L1.13.PORSI_KENA_PPN', 'L1.13.PPH25', 'L1.13.DIVIDEN',
               'L1.13.PAJAK_TANGGUHAN_SALDO', 'L1.13.KOREKSI', 'L1.9.HC_DASAR', 'L1.9.GAJI_POKOK', 'L1.9.TUNJANGAN', 'L1.9.TARIF_JAM_HARIAN',
               'L1.9.IMBALAN_KERJA', 'L1.9.BAYAR_PESANGON', 'L1.9.UKUR_ULANG', 'L1.12.CAIR', 'L1.12.ANGSURAN', 'L1.12.PLAFON', 'L1.12.KAS_MIN',
               'L1.10.', 'L1.15.PDPT_BUNGA', 'L1.15.LAIN_LAIN')
for r in is31:
    if not r['id'].startswith('L1.') or r['id'].startswith(TULIS_ULANG): continue
    add(r['id'], r['indeks'], r['periode'], r['nilai'])
SDM = {'LANGSUNG': (70, 4800000, 600000), 'TIDAK_LANGSUNG': (12, 5500000, 700000), 'STAF_PABRIK': (18, 8500000, 1500000), 'JUAL': (22, 9000000, 2000000),
       'UMUM': (28, 11000000, 2500000)}
for k, (hc, gp, tj) in SDM.items():
    add('L1.9.HC_DASAR', ix(k=k), '*', hc); add('L1.9.GAJI_POKOK', ix(k=k), '*', gp); add('L1.9.TUNJANGAN', ix(k=k), '*', tj)
add('L1.9.TARIF_JAM_HARIAN', '', '*', 22000)
addb('L1.9.IMBALAN_KERJA', '', (25000000, 25000000, 25000000)); add('L1.9.BAYAR_PESANGON', '', '2027-02', 30000000); add('L1.9.UKUR_ULANG', '', '2027-03', 20000000)
add('L1.1.KURS', '', '2027-01', 15900); add('L1.1.KURS', '', '2027-02', 16000); add('L1.1.KURS', '', '2027-03', 16200)
for g, v in {'SEWA_KANTOR': 90000000, 'UTIL_KANTOR': 15000000, 'KOMUNIKASI': 12000000, 'ATK': 4000000, 'PERJALANAN': 18000000, 'PROFESIONAL': 60000000,
             'TI': 85000000, 'ASURANSI': 8000000, 'BANK': 6000000}.items():
    add(f'L1.10.{g}_DASAR', ix(d=D), '*', v)
# beban penjualan: kampanye merek platform, komisi afiliasi siaran langsung dan tenaga penjual iklan, slot homeshop
add('L1.8.PROMOSI_DASAR', '', '*', 300000000)
add('L1.8.KOMISI_PCT', ix(c=LIVE), '*', 0.02); add('L1.8.KOMISI_PCT', ix(c=IKL), '*', 0.03)
addb('L1.8.LISTING', ix(c=LIVE), (60000000, 60000000, 90000000))
# piutang kepada mitra pembayaran per kanal, CKPN, PPN
for c, dso, ck in ((SITUS, 2, 0.002), (LIVE, 3, 0.003), (MPK, 3, 0.001), (MPE, 5, 0.002), (IKL, 30, 0.01)):
    add('L1.14.DSO', ix(c=c), '*', dso); add('L1.14.CKPN_PCT', ix(c=c), '*', ck); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', 1)
add('L1.14.DPO_BAHAN', '', '*', 30); add('L1.14.DPO_LAIN', '', '*', 30)
addb('L1.14.UM_PEMASOK', '', (150000000, 120000000, 180000000))       # uang muka slot kurir dan pengemasan
for a, (tj, um, ns, tg, ha, ak) in ASET.items():
    add('L1.11.TUJUAN', ix(a=a), '*', tj); add('L1.11.UMUR', ix(a=a), '*', um)
    if ns: add('L1.11.NILAI_SISA', ix(a=a), '*', ns)
    if tg: add('L1.11.TGL', ix(a=a), '*', tg); add('L1.11.HARGA_AWAL', ix(a=a), '*', ha); add('L1.11.AKUM_AWAL', ix(a=a), '*', ak)
add('L1.11.CAPEX', ix(a='sistem sortir otomatis'), '2027-01', 600000000); add('L1.11.CAPEX', ix(a='sistem sortir otomatis'), '2027-02', 900000000)
add('L1.11.BULAN_SIAP', ix(a='sistem sortir otomatis'), '*', '2027-02')
add('L1.11.BULAN_LEPAS', ix(a='kendaraan pemasaran'), '*', '2027-03'); add('L1.11.HASIL_JUAL', ix(a='kendaraan pemasaran'), '2027-03', 150000000)
add('L1.12.TUJUAN_SEWA', ix(l=SEWA), '*', 'PABRIK'); add('L1.12.MULAI_SEWA', ix(l=SEWA), '*', '2027-02')
add('L1.12.MASA_SEWA', ix(l=SEWA), '*', 36); add('L1.12.DISKONTO', ix(l=SEWA), '*', 0.11)
for t in T[1:]: add('L1.12.BAYAR_SEWA', ix(l=SEWA), t, 85000000)
add('L1.12.PREPAID_BAYAR', '', '2027-01', 240000000)                  # lisensi perangkat lunak gudang setahun
add('L1.12.CAIR', ix(f='kredit investasi'), '2027-02', 1200000000)    # pembiayaan sistem sortir
for t, v in zip(T, (125000000, 125000000, 150000000)): add('L1.12.ANGSURAN', ix(f='kredit investasi'), t, v)
add('L1.12.PLAFON', ix(f='rekening koran'), '*', 5000000000); add('L1.12.KAS_MIN', '', '*', 3000000000)
addb('L1.12.PROVISI_BEBAN', '', (30000000, 25000000, 35000000)); add('L1.12.PROVISI_PAKAI', '', '2027-03', 40000000)   # provisi retur dan sengketa
for t, ptg, kor in zip(T, (40000000, 42000000, 45000000), (15000000, 12000000, 18000000)):
    add('L1.13.PPH25', '', t, 90000000); add('L1.13.PAJAK_TANGGUHAN_SALDO', '', t, ptg); add('L1.13.KOREKSI', '', t, kor)
add('L1.13.DIVIDEN', '', '2027-03', 1000000000)
addb('L1.15.PDPT_BUNGA', '', (9000000, 8000000, 9000000)); add('L1.15.LAIN_LAIN', '', '2027-02', 5000000)

# ================================================================ ENGINE E1: ritel sendiri (kanal penjualan langsung)
# pesanan per kategori dan kanal; Februari sepi, Maret ramai menjelang bulan puasa
VOL1 = {(FM, SITUS): (30000, 24000, 36000), (FM, LIVE): (8000, 6500, 10000), (EL, SITUS): (2500, 1900, 2800), (EL, LIVE): (900, 700, 1100),
        (FS, SITUS): (6000, 4800, 7500), (FS, LIVE): (3000, 2400, 3800)}
HARGA1 = {(FM, SITUS): 45000, (FM, LIVE): 44000, (EL, SITUS): 850000, (EL, LIVE): 830000, (FS, SITUS): 180000, (FS, LIVE): 175000}
PENUHI = {(FM, SITUS): 0.97, (FM, LIVE): 0.95, (EL, SITUS): 0.98, (EL, LIVE): 0.96, (FS, SITUS): 0.96, (FS, LIVE): 0.94}
DISK1 = {(FM, SITUS): 0.03, (FM, LIVE): 0.05, (EL, SITUS): 0.02, (EL, LIVE): 0.04, (FS, SITUS): 0.08, (FS, LIVE): 0.12}
PROMO1 = {(FM, SITUS): 0.02, (FM, LIVE): 0.03, (EL, SITUS): 0.01, (EL, LIVE): 0.02, (FS, SITUS): 0.03, (FS, LIVE): 0.04}
RETUR1 = {(FM, SITUS): 0.01, (FM, LIVE): 0.015, (EL, SITUS): 0.03, (EL, LIVE): 0.04, (FS, SITUS): 0.08, (FS, LIVE): 0.1}
for (p, c), vs in VOL1.items():
    i = ix(p=p, c=c)
    addb(K3 + 'VOL_PESAN_E1', i, vs); add(K3 + 'PEMENUHAN_E1', i, '*', PENUHI[p, c])
    addb(K3 + 'HARGA_E1', i, (HARGA1[p, c], HARGA1[p, c], HARGA1[p, c] if p != FS else HARGA1[p, c] + 5000))   # koleksi baru fashion Maret
    add(K3 + 'DISKON_PCT_E1', i, '*', DISK1[p, c]); add(K3 + 'PROMO_PCT_E1', i, '*', PROMO1[p, c]); add(K3 + 'RETUR_PCT_E1', i, '*', RETUR1[p, c])
for p, v in ((FM, 0.5), (EL, 0.7), (FS, 0.85)): add(K3 + 'LAYAK_PCT_E1', ix(p=p), '*', v)
add(K3 + 'KOMISI_SALURAN_PCT_E1', ix(c=SITUS), '*', 0.015); add(K3 + 'KOMISI_SALURAN_PCT_E1', ix(c=LIVE), '*', 0.02)
# pengiriman: kurir pihak ketiga; 30% paket siaran langsung dalam kota diantar van sendiri
add(K3 + 'UKURAN_DROP_E1', ix(c=SITUS), '*', 1.6); add(K3 + 'UKURAN_DROP_E1', ix(c=LIVE), '*', 1.3)
add(K3 + 'DROP_TRIP_E1', ix(c=SITUS), '*', 250); add(K3 + 'DROP_TRIP_E1', ix(c=LIVE), '*', 40)
add(K3 + 'KAP_MUAT_E1', ix(c=SITUS), '*', 500); add(K3 + 'KAP_MUAT_E1', ix(c=LIVE), '*', 80)
add(K3 + 'PORSI_SENDIRI_E1', ix(c=LIVE), '*', 0.3)
add(K3 + 'KM_TRIP_E1', ix(c=LIVE), '*', 70); add(K3 + 'LITER_KM_E1', ix(c=LIVE), '*', 0.12); add(K3 + 'PERAWATAN_KM_E1', ix(c=LIVE), '*', 600)
add(K3 + 'TOL_TRIP_E1', ix(c=LIVE), '*', 40000); add(K3 + 'HARGA_BBM_E1', '', '*', 12500)
add(K3 + 'TARIF_ANGKUT_E1', ix(c=SITUS), '*', 9000); add(K3 + 'TARIF_ANGKUT_E1', ix(c=LIVE), '*', 11000)
add(E1 + 'BEBAN_JUAL_LAIN', ix(c=LIVE), '*', 45000000)                 # honor pembawa acara siaran langsung
add(E1 + 'GARANSI_PCT', ix(p=EL), '*', 0.005)
# kapasitas gudang pemenuhan: (lini, kapasitas unit per jam, jam per shift, shift, henti, orang per lini, bobot masuk, keluar, retur)
KAPS = {TER: (2, 200, 8, 1, 0.05, 3, 1, 0, 0), SIM: (1, 400, 8, 1, 0, 4, 0.5, 0.5, 0.5), AMB: (4, 40, 8, 2, 0.1, 4, 0, 1, 0),
        MUA: (3, 110, 8, 1, 0.05, 3, 0, 1, 0), RET: (1, 15, 8, 1, 0, 3, 0, 0, 1)}
for s, (li, kj, js, sh, he, op, bm, bk, br) in KAPS.items():
    i = ix(s=s)
    add(K3 + 'LINI_E1', i, '*', li); add(K3 + 'KAP_JAM_E1', i, '*', kj); add(K3 + 'JAM_SHIFT_E1', i, '*', js); add(K3 + 'SHIFT_E1', i, '*', sh)
    if he: add(K3 + 'HENTI_PCT_E1', i, '*', he)
    add(K3 + 'ORANG_PER_LINI_E1', i, '*', op)
    if bm: add(K3 + 'BOBOT_MASUK_E1', i, '*', bm)
    if bk: add(K3 + 'BOBOT_KELUAR_E1', i, '*', bk)
    if br: add(K3 + 'BOBOT_RETUR_E1', i, '*', br)
    add(K3 + 'BASIS_UPAH_E1', i, '*', BASIS[s])
add(K3 + 'TARIF_BORONG_E1', ix(s=TER), '*', 250)
JMU = {FM: (0.004, 0.001, 0.012, 0.004, 0), EL: (0.01, 0.002, 0.02, 0.008, 0), FS: (0.003, 0.001, 0.015, 0.004, 0)}   # jam mesin per unit (s urut S1)
JOU = {FM: (0.01, 0.003, 0.06, 0.01, 0.15), EL: (0.03, 0.006, 0.12, 0.02, 0.4), FS: (0.008, 0.003, 0.08, 0.01, 0.2)}
for p in P1:
    for s, jm, jo in zip(S1, JMU[p], JOU[p]):
        if jm: add(K3 + 'JAM_MESIN_UNIT_E1', ix(p=p, s=s), '*', jm)
        add(K3 + 'JAM_ORANG_UNIT_E1', ix(p=p, s=s), '*', jo)
for p, v in ((FM, 0.01), (EL, 0.08), (FS, 0.006)): add(K3 + 'RUANG_UNIT_E1', ix(p=p), '*', v)
add(K3 + 'KAP_RUANG_E1', '', '*', 1000)
add(E1 + 'HC_HARIAN', '', '*', 12)
add(E1 + 'LUAS_PRODUK', ix(p=FM), '*', 1200); add(E1 + 'LUAS_PRODUK', ix(p=EL), '*', 1500); add(E1 + 'LUAS_PRODUK', ix(p=FS), '*', 700)
# pool gudang pemenuhan
for g, v in {'LISTRIK': 60000000, 'AIR': 8000000, 'PEML_ALAT': 15000000, 'PEML_BANG': 12000000, 'KEAMANAN': 35000000, 'MUTU': 10000000,
             'ASURANSI_STOK': 9000000}.items(): add(K3 + f'POOL_{g}_DASAR_E1', '', '*', v)
add(E1 + 'POOL_LISTRIK_TARIF', '', '*', 20000); add(E1 + 'POOL_AIR_TARIF', '', '*', 2000); addb(E1 + 'POOL_PEML_ALAT_TARIF', '', (8000, 8000, 9000))   # per jam mesin
for g, v in {G1[0]: 0.2, G1[3]: 0.5, G1[4]: 0.5, G1[5]: 0.4}.items(): add(K3 + 'POOL_VAR_PCT_E1', ix(g=g), '*', v)
add(K3 + 'KAP_NORMAL_E1', '', '*', 0.8)
# pengadaan
for p, r, v in ((FM, UT, 0.7), (FM, LK, 0.3), (EL, UT, 1), (FS, UT, 0.2), (FS, LK, 0.8)): add(K3 + 'PORSI_PRINSIPAL_E1', ix(p=p, r=r), '*', v)
for p, lt, sk, pg in ((FM, 5, 7, 3), (EL, 14, 14, 7), (FS, 10, 14, 5)):
    add(K3 + 'LEAD_TIME_E1', ix(p=p), '*', lt); add(K3 + 'SIKLUS_PESAN_E1', ix(p=p), '*', sk); add(K3 + 'PENGAMAN_E1', ix(p=p), '*', pg)
for p, su, ha, st in ((FM, 0.002, 0.005, 0.005), (EL, 0.001, 0.001, 0.003), (FS, 0.003, 0.002, 0.005)):
    add(K3 + 'SUSUT_PCT_E1', ix(p=p), '*', su); add(K3 + 'HAPUS_PCT_E1', ix(p=p), '*', ha); add(K3 + 'SELISIH_TERIMA_PCT_E1', ix(p=p), '*', st)
addb(K3 + 'HARGA_LOKAL_E1', ix(p=FM), (35000, 35000, 35500)); add(K3 + 'HARGA_LOKAL_E1', ix(p=FS), '*', 98000)
add(K3 + 'HARGA_USD_E1', ix(p=EL), '*', 40); add(K3 + 'BEA_PCT_E1', ix(p=EL), '*', 0.075)
for p, om, bm in ((FM, 600, 300), (EL, 6000, 2000), (FS, 1500, 500)):
    add(K3 + 'ONGKOS_MASUK_E1', ix(p=p), '*', om); add(K3 + 'BIAYA_MASUK_UNIT_E1', ix(p=p), '*', bm)
add(K3 + 'RABAT_BELI_PCT_E1', ix(r=UT), '*', 0.02); add(K3 + 'RABAT_BELI_PCT_E1', ix(r=LK), '*', 0.01)
for p, v in ((FM, 0.6), (EL, 0.8), (FS, 0.5)): add(K3 + 'KLAIM_RUSAK_PCT_E1', ix(p=p), '*', v)
add(K3 + 'TOLAK_PCT_E1', ix(r=UT), '*', 0.05); add(K3 + 'TOLAK_PCT_E1', ix(r=LK), '*', 0.1)
add(K3 + 'HARI_TAGIH_KLAIM_E1', ix(r=UT), '*', 30); add(K3 + 'HARI_TAGIH_KLAIM_E1', ix(r=LK), '*', 20)
addb(K3 + 'UM_PRINSIPAL_E1', ix(r=UT), (300000000, 250000000, 350000000)); add(K3 + 'UM_PRINSIPAL_E1', ix(r=LK), '*', 50000000)
for p, us, nr in ((FM, 0.05, 0.3), (EL, 0.08, 0.25), (FS, 0.12, 0.4)):
    add(K3 + 'USANG_PCT_E1', ix(p=p), '*', us); add(K3 + 'NRV_POTONG_PCT_E1', ix(p=p), '*', nr)
add(E1 + 'PP_UNIT', ix(p=EL), '2027-03', 8000)                        # perlindungan harga elektronik dari prinsipal
add(E1 + 'INSENTIF_UNIT', ix(p=FM), '*', 300)
add(E1 + 'PORSI_DIBIAYAI', ix(p=EL), '*', 0.4); add(E1 + 'BUNGA_STOK_PCT', '', '*', 0.1)
# jasa pemenuhan untuk penjual marketplace (pendapatan jasa pendukung gudang)
addb(E1 + 'VOL_JASA', ix(v=JASA), (6000, 5000, 7000)); add(E1 + 'TARIF_JASA', ix(v=JASA), '*', 12000); add(E1 + 'BIAYA_JASA_UNIT', ix(v=JASA), '*', 7000)
add(K3 + 'PORSI_BERSAMA_E1', '', '*', 0.6)

# ================================================================ ENGINE E12: marketplace dan iklan penjual
add(K3 + 'PERAN_E12', ix(c=MPK), '*', 'AGEN'); add(K3 + 'PERAN_E12', ix(c=MPE), '*', 'AGEN'); add(K3 + 'PERAN_E12', ix(c=IKL), '*', 'PRINSIPAL')
for c in C12: add(K3 + 'PELANGGAN_KONTRAK_E12', ix(c=c), '*', 'MERCHANT')      # pelanggan menurut kontrak: penjual
addb(K3 + 'VOL_JUAL_E12', ix(c=MPK), (220000, 175000, 255000)); addb(K3 + 'VOL_JUAL_E12', ix(c=MPE), (45000, 36000, 52000))
addb(K3 + 'VOL_JUAL_E12', ix(c=IKL), (40000, 34000, 48000))                      # seribu tayangan
addb(K3 + 'HARGA_E12', ix(c=MPK), (120000, 118000, 125000)); add(K3 + 'HARGA_E12', ix(c=MPE), '*', 1400000)
addb(K3 + 'HARGA_E12', ix(c=IKL), (25000, 25000, 27000))
add(K3 + 'TAKE_RATE_E12', ix(c=MPK), '*', 0.08); add(K3 + 'TAKE_RATE_E12', ix(c=MPE), '*', 0.04)
add(K3 + 'LAYANAN_UNIT_E12', ix(c=MPK), '*', 2000); add(K3 + 'LAYANAN_UNIT_E12', ix(c=MPE), '*', 2500)
add(K3 + 'REFUND_PCT_E12', ix(c=MPK), '*', 0.02); add(K3 + 'REFUND_PCT_E12', ix(c=MPE), '*', 0.03); add(K3 + 'REFUND_PCT_E12', ix(c=IKL), '*', 0.01)
add(K3 + 'PORSI_KOMISI_BALIK_E12', ix(c=MPK), '*', 1); add(K3 + 'PORSI_KOMISI_BALIK_E12', ix(c=MPE), '*', 1)
add(K3 + 'HARI_REFUND_E12', ix(c=MPK), '*', 7); add(K3 + 'HARI_REFUND_E12', ix(c=MPE), '*', 10)
addb(K3 + 'PROMO_PCT_E12', ix(c=MPK), (0.01, 0.01, 0.02)); add(K3 + 'PROMO_PCT_E12', ix(c=MPE), '*', 0.005)   # voucher pembeli, kampanye Maret
add(K3 + 'INSENTIF_MITRA_PCT_E12', ix(c=MPK), '*', 0.005); add(K3 + 'INSENTIF_MITRA_PCT_E12', ix(c=MPE), '*', 0.002)
add(K3 + 'INSENTIF_MITRA_PCT_E12', ix(c=IKL), '*', 0.03)                           # kredit iklan gratis untuk penjual baru
add(K3 + 'POIN_PCT_E12', ix(c=MPK), '*', 0.003); add(K3 + 'POIN_PCT_E12', ix(c=MPE), '*', 0.002)
for c in (MPK, MPE): add(K3 + 'TEBUS_POIN_PCT_E12', ix(c=c), '*', 0.25); add(K3 + 'HANGUS_POIN_PCT_E12', ix(c=c), '*', 0.03)
add(K3 + 'DOMPET_PCT_E12', ix(c=MPK), '*', 0.08); add(K3 + 'DOMPET_PCT_E12', ix(c=MPE), '*', 0.05)
add(K3 + 'HARI_DOMPET_E12', ix(c=MPK), '*', 12); add(K3 + 'HARI_DOMPET_E12', ix(c=MPE), '*', 10)
add(K3 + 'KARTU_PCT_E12', ix(c=MPK), '*', 0.007); add(K3 + 'KARTU_PCT_E12', ix(c=MPE), '*', 0.005); add(K3 + 'KARTU_PCT_E12', ix(c=IKL), '*', 0.005)
add(K3 + 'PORSI_KREDIT_E12', ix(c=MPK), '*', 0.3); add(K3 + 'PORSI_KREDIT_E12', ix(c=MPE), '*', 0.45); add(K3 + 'PORSI_KREDIT_E12', ix(c=IKL), '*', 0.3)
add(K3 + 'PORSI_PENAMPUNG_E12', ix(c=MPK), '*', 1); add(K3 + 'PORSI_PENAMPUNG_E12', ix(c=MPE), '*', 1)
add(K3 + 'FRAUD_PCT_E12', ix(c=MPK), '*', 0.0005); add(K3 + 'FRAUD_PCT_E12', ix(c=MPE), '*', 0.0008)
add(K3 + 'PUNGUTAN_PCT_E12', ix(c=MPK), '*', 0.005); add(K3 + 'PUNGUTAN_PCT_E12', ix(c=MPE), '*', 0.005)
add(K3 + 'HARI_SETOR_PUNGUTAN_E12', ix(c=MPK), '*', 15); add(K3 + 'HARI_SETOR_PUNGUTAN_E12', ix(c=MPE), '*', 15)
add(K3 + 'HARI_TITIP_E12', ix(c=MPK), '*', 7); add(K3 + 'HARI_TITIP_E12', ix(c=MPE), '*', 9)
add(K3 + 'HARI_UTANG_PEMASOK_E12', ix(c=MPK), '*', 5); add(K3 + 'HARI_UTANG_PEMASOK_E12', ix(c=MPE), '*', 7)
add(K3 + 'HARI_MUKA_E12', ix(c=IKL), '*', 15)
add(K3 + 'JAM_LAYANAN_UNIT_E12', ix(c=MPK), '*', 0.017); add(K3 + 'JAM_LAYANAN_UNIT_E12', ix(c=MPE), '*', 0.04)
add(K3 + 'JAM_LAYANAN_UNIT_E12', ix(c=IKL), '*', 0.01)
add(K3 + 'PORSI_BERSAMA_E12', '', '*', 0.4)
# engine E12: sel yang tidak punya pengisi lapis khusus
add(E12 + 'PORSI_INTERNAL', ix(c=IKL), '*', 0.12)                         # iklan yang dibeli ritel sendiri (penjualan antar-engine)
add(E12 + 'KUOTA_MAKS', ix(c=IKL), '*', 60000)                          # kapasitas slot tayang iklan per bulan (seribu tayang)
add(E12 + 'BIAYA_UNIT', ix(c=IKL, m=SRV), '*', 4000); add(E12 + 'BIAYA_UNIT', ix(c=IKL, m=DAT), '*', 1500)
add(E12 + 'PIHAK3_UNIT', ix(c=MPE), '*', 1500)                           # proteksi pengiriman elektronik
add(E12 + 'KOMP_PCT', ix(c=MPK), '*', 0.0003); add(E12 + 'KOMP_PCT', ix(c=MPE), '*', 0.0005)
add(E12 + 'HARI_UTANG_BIAYA', ix(c=IKL), '*', 20); add(E12 + 'HARI_UTANG_BIAYA', ix(c=MPE), '*', 20)
addb(E12 + 'BEBAN_JUAL_LAIN', ix(c=MPK), (80000000, 60000000, 150000000))   # acara belanja kampanye
add(E12 + 'JAM_KERJA_ORANG', '', '*', 8); add(E12 + 'HC_HARIAN', '', '*', 6)
for g, v in {'SISTEM': 350000000, 'PUSAT_LAYANAN': 250000000, 'GATEWAY': 120000000, 'PLATFORM': 400000000, 'JAMINAN': 40000000, 'RUANG': 80000000}.items():
    add(E12 + f'POOL_{g}_DASAR', '', '*', v)
add(E12 + 'POOL_SISTEM_TARIF', '', '*', 600); addb(E12 + 'POOL_PUSAT_LAYANAN_TARIF', '', (25000, 25000, 27000))   # per pesanan; per jam layanan
for g, v in {G12[0]: 0.3, G12[3]: 0.4, G12[4]: 0.4}.items(): add(E12 + 'POOL_VAR_PCT', ix(g=g), '*', v)
add(E12 + 'KAP_NORMAL', '', '*', 0.8)
for c, js, lu in ((MPK, 0.002, 300), (MPE, 0.004, 200), (IKL, 0.001, 120)):
    add(E12 + 'JAM_SISTEM_UNIT', ix(c=c), '*', js); add(E12 + 'LUAS_KANAL', ix(c=c), '*', lu)
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ---------------------------------------------------------------- saldo awal dan neraca saldo pembuka
SA = []
def sa(id_, idx, v): SA.append([id_, idx, num(v)])
sa('L1.15.KAS', '', 30000000000)
for c, p, ck in ((SITUS, 720000000, 1440000), (LIVE, 330000000, 990000), (MPK, 760000000, 760000), (MPE, 3300000000, 6600000), (IKL, 340000000, 3400000)):
    sa('L1.14.PIUTANG', ix(c=c), p); sa('L1.14.CKPN_SALDO', ix(c=c), ck)
STOK0 = {FM: (15000, 36100), EL: (3100, 700000), FS: (6900, 100000)}   # unit, harga pokok per unit
for p in P1:
    u, h = STOK0[p]
    sa(E1 + 'STOK_UNIT', ix(p=p), u); sa(E1 + 'SALDO_DAGANG', ix(p=p), u * h)
    sa(E1 + 'PENYISIHAN_SALDO', ix(p=p), {FM: 8000000, EL: 43000000, FS: 33000000}[p])
sa(E1 + 'PIUTANG_PRINSIPAL', ix(r=UT), 95000000); sa(E1 + 'PIUTANG_PRINSIPAL', ix(r=LK), 20000000)
sa(E1 + 'UM_PRINSIPAL', ix(r=UT), 280000000); sa(E1 + 'UM_PRINSIPAL', ix(r=LK), 50000000)
sa(E1 + 'SALDO_PEMBIAYAAN', '', 868000000)
E12SA = {  # per kanal: stok blok, saldo blok, deposit, kasbon, piutang refund, kas penampung, titipan, utang pemasok, utang biaya, UM pelanggan,
           # dana jamaah, pungutan, poin, dompet
    MPK: dict(PIUT_REFUND=120000000, KAS_DIBATASI_E=4600000000, DANA_TITIPAN=4720000000, UTANG_PEMASOK=1200000000, UTANG_PUNGUTAN=60000000,
              LIAB_POIN=120000000, LIAB_DOMPET=800000000),
    MPE: dict(PIUT_REFUND=300000000, KAS_DIBATASI_E=10900000000, DANA_TITIPAN=11200000000, UTANG_PEMASOK=6200000000, UTANG_PUNGUTAN=140000000,
              LIAB_POIN=180000000, LIAB_DOMPET=1000000000),
    IKL: dict(UTANG_BIAYA=160000000, UM_PELANGGAN=480000000)}
# Kanal AGEN tanpa blok kuota: STOK_UNIT dan SALDO_BLOK 0. Pengganjal lama (STOK_UNIT 1 bernilai 0 supaya L2.E12.HARGA_RATA tidak bagi nol)
# dicabut Des 2026 sesudah penjaga pembagi registry (kerja/PENJAGA-PEMBAGI.md bagian 4 no. 20; BP-SKEMA §13).
for c in C12:
    for k in ('STOK_UNIT', 'SALDO_BLOK', 'DEPOSIT', 'UM_PEMANDU', 'PIUT_REFUND', 'KAS_DIBATASI_E', 'DANA_TITIPAN', 'UTANG_PEMASOK', 'UTANG_BIAYA',
              'UM_PELANGGAN', 'DANA_JAMAAH', 'UTANG_PUNGUTAN', 'LIAB_POIN', 'LIAB_DOMPET'):
        sa(E12 + k, ix(c=c), E12SA[c].get(k, 0))
for a, (tj, um, ns, tg, ha, akm) in ASET.items():
    sa('L1.11.HARGA', ix(a=a), ha or 0); sa('L1.11.AKUM', ix(a=a), akm or 0); sa('L1.11.ADP', ix(a=a), 0)
sa('L1.12.PINJAMAN', ix(f='kredit investasi'), 4000000000); sa('L1.12.PINJAMAN', ix(f='rekening koran'), 0)
sa('L1.12.ROU', ix(l=SEWA), 0); sa('L1.12.LIAB_SEWA', ix(l=SEWA), 0)
sa('L1.12.PREPAID_SALDO', '', 30000000); sa('L1.12.AKRUAL', '', 350000000); sa('L1.12.PROVISI', '', 120000000)
sa('L1.14.UTANG_BAHAN', '', 4600000000); sa('L1.14.UTANG_LAIN', '', 2600000000)
for c in C1 + C12: sa('L1.14.UM_PELANGGAN', ix(c=c), 0)
sa('L1.14.UM_PEMASOK', '', 140000000)
for k, (hc, gp, tj) in SDM.items():
    du = gp + tj
    sa('L1.9.UTANG_GAJI', ix(k=k), round(hc * du * F(5, 31))); sa('L1.9.UTANG_BPJS', ix(k=k), round(hc * du * F(11, 100) * F(10, 31)))
    sa('L1.9.UTANG_THR', ix(k=k), round(hc * du * F(9, 12))); sa('L1.9.UTANG_BONUS', ix(k=k), 0)
sa('L1.9.LIAB_IMBALAN', '', 900000000)
sa('L1.13.SALDO_PPN', '', 210000000); sa('L1.13.UTANG_PPH', '', 120000000); sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', 38000000)
sa('L1.13.MODAL', '', 15000000000); sa('L1.13.AKUM_OCI', '', 0)
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN',
         E1 + 'SALDO_DAGANG': 'PERS_DAGANG', E1 + 'PENYISIHAN_SALDO': 'PENYISIHAN_PERS', E1 + 'PIUTANG_PRINSIPAL': 'PIUTANG_PRINSIPAL',
         E1 + 'UM_PRINSIPAL': 'UM_PRINSIPAL', E1 + 'SALDO_PEMBIAYAAN': 'UTANG_PEMBIAYAAN',
         E12 + 'SALDO_BLOK': 'K16_PERS_BLOK', E12 + 'DEPOSIT': 'K16_DEPOSIT_PEMASOK', E12 + 'UM_PEMANDU': 'K16_UM_PEMANDU', E12 + 'PIUT_REFUND': 'K16_PIUT_REFUND',
         E12 + 'KAS_DIBATASI_E': 'K16_KAS_TITIPAN', E12 + 'DANA_TITIPAN': 'K16_DANA_TITIPAN', E12 + 'UTANG_PEMASOK': 'K16_UTANG_PEMASOK',
         E12 + 'UTANG_BIAYA': 'K16_UTANG_BIAYA', E12 + 'UM_PELANGGAN': 'K16_UM_PELANGGAN', E12 + 'DANA_JAMAAH': 'K16_DANA_JAMAAH',
         E12 + 'UTANG_PUNGUTAN': 'K16_UTANG_PUNGUTAN', E12 + 'LIAB_POIN': 'K16_LIAB_POIN', E12 + 'LIAB_DOMPET': 'K16_LIAB_DOMPET',
         'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L1.11.ADP': 'ADP', 'L1.12.PINJAMAN': 'UTANG_BANK', 'L1.12.PREPAID_SALDO': 'PREPAID',
         'L1.12.AKRUAL': 'AKRUAL', 'L1.12.PROVISI': 'PROVISI', 'L1.12.ROU': 'ROU', 'L1.12.LIAB_SEWA': 'LIAB_SEWA', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA',
         'L1.14.UTANG_LAIN': 'UTANG_LAIN', 'L1.14.UM_PELANGGAN': 'UM_JUAL', 'L1.14.UM_PEMASOK': 'UM_BELI', 'L1.9.UTANG_GAJI': 'UTANG_GAJI',
         'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR', 'L1.9.UTANG_BONUS': 'UTANG_BONUS', 'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN',
         'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.UTANG_PPH': 'UTANG_PPH', 'L1.13.PAJAK_TANGGUHAN_SALDO': 'ASET_PAJAK_TANGGUHAN', 'L1.13.MODAL': 'MODAL',
         'L1.13.AKUM_OCI': 'AKUM_OCI', 'L1.13.SALDO_LABA': 'SALDO_LABA'}
KUANT = {E1 + 'STOK_UNIT', E12 + 'STOK_UNIT'}
KREDIT = {'CKPN', 'AKUM', 'UTANG_BANK', 'AKRUAL', 'PROVISI', 'LIAB_SEWA', 'UTANG_USAHA', 'UTANG_LAIN', 'UM_JUAL', 'UTANG_GAJI', 'UTANG_BPJS',
          'UTANG_THR', 'UTANG_BONUS', 'LIAB_IMBALAN', 'UTANG_PPN', 'UTANG_PPH', 'MODAL', 'AKUM_OCI', 'SALDO_LABA', 'PENYISIHAN_PERS', 'UTANG_PEMBIAYAAN',
          'K16_DANA_TITIPAN', 'K16_UTANG_PEMASOK', 'K16_UTANG_BIAYA', 'K16_UM_PELANGGAN', 'K16_DANA_JAMAAH', 'K16_UTANG_PUNGUTAN', 'K16_LIAB_POIN',
          'K16_LIAB_DOMPET'}
TB = {}
for id_, idx, v in SA:
    if id_ in KUANT: continue
    a = mapsa[id_]; TB[a] = TB.get(a, F(0)) + (-F(v) if a in KREDIT else F(v))
laba = sum(TB.values())                             # saldo laba pembuka = penyeimbang (kredit)
assert laba > 0, laba
sa('L1.13.SALDO_LABA', '', laba); TB['SALDO_LABA'] = -laba
W(MAS + '/saldo_awal.csv', ['id', 'indeks', 'nilai'], SA)
TB0 = [(a, v) for a, v in TB.items() if v != 0]
assert sum(v for _, v in TB0) == 0
W(MAS + '/tb_awal.csv', ['akun', 'nilai'], [[a, num(v)] for a, v in TB0])
# struktur rekening penampung pembuka: kas dibatasi = dana titipan - piutang refund (porsi penampung 100%)
for c in (MPK, MPE): assert E12SA[c]['KAS_DIBATASI_E'] == E12SA[c]['DANA_TITIPAN'] - E12SA[c]['PIUT_REFUND'], c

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
lingkup = lambda id_: 'E1' if id_.startswith(E1) or (id_.startswith(K3) and reg[id_]['masuk_ke'].startswith(E1)) else \
                      'E12' if id_.startswith(E12) or (id_.startswith(K3) and reg[id_]['masuk_ke'].startswith(E12)) else 'L1'
angset = {(a[0], a[1], a[2]) for a in ang}
for id_, idx, per, v in IS:
    assert id_ in di and di[id_]['tipe'] in ('ASUMSI', 'AKTUAL'), id_
    sel_isi = dict(kv.split('=', 1) for kv in idx.split('|')) if idx else {}
    assert not any(all(sel_isi.get(d) == a for d, a in tetap.items()) for tetap in diisi_l3.get(id_, [])), ('sel engine diisi lapis khusus', id_, idx)
    assert not id_.startswith('L1.17.') and id_ != 'L1.9.HC_KHUSUS', id_
    dims = [d for d in di[id_]['dimensi'].split(',') if d and d != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
    assert per == '*' or per in T
    lk = lingkup(id_)
    for kv in (idx.split('|') if idx else []):
        d, a = kv.split('=', 1)
        assert (d, lk, a) in angset, (id_, lk, kv)
assert len({(a, b, c) for a, b, c, _ in IS}) == len(IS), [x for x in IS if sum(1 for y in IS if y[:3] == x[:3]) > 1][:5]
akun_ok = {r['kunci'] for r in rd(OUT + '/AKUN-TB.csv')}
for a, _ in TB0: assert a in akun_ok, a
ps = {r['id'] for r in rd(OUT + '/POS-SALDO.csv')}
for id_, idx, _ in SA: assert id_ in ps, id_
l3_asumsi = [i for i, r in reg.items() if r['lapis'] == '3' and r['tipe'] == 'ASUMSI']
terisi = {r[0] for r in IS}
print('isian', len(IS), '| saldo_awal', len(SA), '| tb_awal', len(TB0), 'jumlah', sum(v for _, v in TB0), '| saldo laba pembuka', num(laba))
print('ASUMSI lapis khusus diisi', len([i for i in l3_asumsi if i in terisi]), 'dari', len(l3_asumsi), '| tidak diisi:', [i for i in l3_asumsi if i not in terisi])
