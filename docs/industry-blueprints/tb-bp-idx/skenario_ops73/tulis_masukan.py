"""Menulis masukan REKAAN OPS-73 (platform digital terpadu rekaan, DUA ENGINE), tiga bulan BP Jan-Mar 2027.

  engine E12 (perantara): marketplace transaksi - pembeli membayar lewat platform, platform berperan AGEN dan mengakui komisi transaksi
           (take rate) dan biaya layanan per pesanan; dana pembeli untuk mitra ditampung di rekening penampung (kas dibatasi) sampai dicairkan,
           saldo dompet pengguna, poin, voucher pembeli (beban pemasaran), subsidi kepada mitra (mengurangi pendapatan). Kanal milik engine
           ini: komisi transaksi platform.
  engine E10 (pelanggan berlangganan): langganan konsumen bulanan dan tahunan prabayar (tanpa iklan) dan pengguna gratis dengan iklan
           (pendapatan iklan per tayang berjenjang); hosting, verifikasi, moderasi per pemakaian; tenaga teknologi (riset, pengembangan
           dikapitalisasi, pemeliharaan); pool platform. Kanal milik engine ini: langganan konsumen dan iklan tayang.
Aliran antar-engine: (1) PENJUALAN INTERNAL: voucher langganan dijual lewat checkout marketplace; komisi marketplace atas voucher itu
(3% pendapatan kanal komisi transaksi, L2.E12.PORSI_INTERNAL) ditagih ke unit langganan dan dicatat E10 sebagai biaya pasokan
(VOL_DISTRIBUSI voucher x BIAYA_PASOKAN_UNIT), dieliminasi sekali di laporan; (2) biaya bersama lapis umum (SDM langsung, tidak langsung,
staf, penyusutan operasi) dibagi PORSI_BERSAMA 45% marketplace, 55% langganan; (3) kanal: lapis umum memakai ketiga kanal (piutang, CKPN,
PPN per kanal membaca L2.IF); kepemilikan per lingkup di anggota.csv (kanal komisi hanya c,E12; langganan dan iklan hanya c,E10).
Lapis umum berangkat dari masukan OPS-40 (baris tanpa kanal dan tanpa skala disalin), sisanya ditulis ulang.
Isian ditulis pada lapis paling khusus (diperiksa di bawah). Paket ini TIDAK punya kunci hitung tangan. Pakai: python3 -I tulis_masukan.py
"""
import csv, os
from fractions import Fraction as F

B = '/home/claude/backtest'
SUMBER = B + '/OPS-40/masukan'
OUT = B + '/OPS-73'
MAS = OUT + '/masukan'
os.makedirs(MAS, exist_ok=True)
T = ['2027-01', '2027-02', '2027-03']
K3, E12, E10 = 'L3.OPS73.', 'L2.E12.', 'L2.E10.'
M9, J = 1000000000, 1000000

# ------------------------------------------------------------------ anggota
KT, LK, IK = 'komisi transaksi platform', 'langganan konsumen', 'iklan tayang'
C = [KT, LK, IK]                                                          # lapis umum: ketiga kanal
G12 = ['upah tidak langsung', 'gaji staf layanan', 'penyusutan ruang dan peralatan layanan', 'sistem reservasi dan distribusi', 'pusat layanan pelanggan',
       'biaya tetap gerbang pembayaran dan bank', 'pemeliharaan platform dan konten', 'asuransi dan jaminan usaha perjalanan',
       'utilitas dan perawatan ruang layanan']                                                          # urutan SUSUN_g E12 (nama dari DIMENSI L3)
KOMP_TP = 'komponen biaya langsung tidak dipakai'                                                     # m E12 (tanpa DIMENSI L3)
BUL, THN, GRT = 'langganan konsumen bulanan', 'langganan konsumen tahunan prabayar', 'pengguna gratis dengan iklan'
O10 = [BUL, THN, GRT]
JD, JV = 'jenjang tayang dasar', 'jenjang tayang volume'
KOMP = 'kapasitas komputasi dan penyimpanan'
HOST, VER, MOD = 'hosting dan cloud', 'verifikasi akun', 'moderasi dan keamanan konten'
RIS, PGB, PML = 'riset', 'pengembangan', 'pemeliharaan'
PTP = 'perangkat pelanggan tidak dipakai'                                                             # v E10 (tanpa DIMENSI L3)
G10 = ['biaya SDM operasi layanan', 'upah tidak langsung', 'gaji staf layanan', 'penyusutan fasilitas layanan', 'pusat data dan kolokasi',
       'keamanan siber dan kepatuhan', 'pemeliharaan platform dan jaringan', 'asuransi layanan dan tanggung gugat']   # urutan SUSUN_g E10
GANTI = {'bangunan gudang berpendingin': 'server dan perangkat jaringan', 'mesin pendingin': 'perangkat keamanan dan penyimpanan data',
         'rak dan pendingin baru': 'klaster server baru', 'forklift sewa': 'ruang pusat data sewa'}


def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)


def num(v):
    v = F(v) if not isinstance(v, F) else v
    if v.denominator == 1: return str(v.numerator)
    for k in range(1, 13):                       # desimal tepat bila penyebut membagi 10^k (pasokan internal harus sama persis)
        if (10 ** k) % v.denominator == 0:
            s = str(abs(v.numerator) * (10 ** k // v.denominator)).rjust(k + 1, '0')
            return ('-' if v < 0 else '') + (s[:-k] + '.' + s[-k:]).rstrip('0').rstrip('.')
    return f"{float(v):.12f}".rstrip('0').rstrip('.')


def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())


rd = lambda f: list(csv.DictReader(open(f, encoding='utf-8')))
ang40 = rd(SUMBER + '/anggota.csv'); is40 = rd(SUMBER + '/isian.csv')

W(MAS + '/periode.csv', ['periode', 'hari_kalender', 'status'], [[t, d, 'BP'] for t, d in zip(T, (31, 28, 31))])
ang = [['c', 'L1', c, ''] for c in C]
ang += [['c', 'E12', KT, '']] + [['w', 'E12', w, ''] for w in ('AGEN', 'PRINSIPAL')] + [['m', 'E12', KOMP_TP, '']] + [['g', 'E12', g, ''] for g in G12]
ang += [['o', 'E10', o, ''] for o in O10] + [['c', 'E10', c, ''] for c in (LK, IK)] + [['t', 'E10', t, ''] for t in (JD, JV)] + [['w', 'E10', KOMP, '']]
ang += [['y', 'E10', y, ''] for y in (HOST, VER, MOD)] + [['h', 'E10', h, ''] for h in (RIS, PGB, PML)] + [['v', 'E10', PTP, '']] + [['g', 'E10', g, ''] for g in G10]
for a in ang40:                                                           # dimensi lapis umum dari OPS-40, aset dan sewa dinamai ulang
    if a['lingkup'] != 'L1': continue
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
for r in is40:                                                            # sewa dan akrual: hanya baris tanpa angka skala, nama diganti
    if r['id'] in ('L1.12.HARI_AKRUAL', 'L1.12.MASA_MANFAAT', 'L1.12.TUJUAN_SEWA', 'L1.12.DISKONTO'):
        idx = r['indeks']
        for a, b in GANTI.items(): idx = idx.replace('=' + a, '=' + b)
        add(r['id'], idx, r['periode'], r['nilai'])
# SDM: tenaga langsung = insinyur dan operasi layanan (dipakai bersama), tidak langsung, staf operasi, penjualan, umum
SDM = {'LANGSUNG': (200, 13000000, 2000000), 'TIDAK_LANGSUNG': (30, 8000000, 1000000), 'STAF_PABRIK': (25, 16000000, 3000000), 'JUAL': (45, 12000000, 2500000),
       'UMUM': (50, 15000000, 3500000)}
for k, (hc, gp, tj) in SDM.items():
    add('L1.9.HC_DASAR', ix(k=k), '*', hc); add('L1.9.GAJI_POKOK', ix(k=k), '*', gp); add('L1.9.TUNJANGAN', ix(k=k), '*', tj)
add('L1.9.TARIF_JAM_HARIAN', '', '*', 28000)
for t in T: add('L1.9.IMBALAN_KERJA', '', t, 45 * J)
add('L1.9.BAYAR_PESANGON', '', '2027-02', 80 * J); add('L1.9.UKUR_ULANG', '', '2027-03', 25 * J)
D = 'd=keuangan dan umum'
for g, v in (('SEWA_KANTOR', 160 * J), ('UTIL_KANTOR', 25 * J), ('PROFESIONAL', 180 * J), ('ATK', 6 * J), ('TI', 140 * J), ('KOMUNIKASI', 30 * J),
             ('PERJALANAN', 35 * J), ('IZIN', 20 * J), ('ASURANSI', 15 * J), ('BANK', 10 * J)):
    add(f'L1.10.{g}_DASAR', D, '*', v)
for t in T: add('L1.18.BIAYA_BERSAMA', '', t, 400 * J)
add('L1.12.PROVISI_BEBAN', '', '2027-02', 120 * J); add('L1.12.PROVISI_PAKAI', '', '2027-03', 40 * J)   # sengketa perlindungan data pengguna
add('L1.15.LAIN_LAIN', '', '2027-03', 20 * J)
for t in T: add('L1.15.PDPT_BUNGA', '', t, 30 * J)
# beban penjualan: kampanye merek, komisi agen penjual iklan
addb('L1.8.PROMOSI_DASAR', '', (1500 * J, 1100 * J, 1800 * J))
add('L1.8.KOMISI_PCT', ix(c=IK), '*', 0.03)
for c, ck, dso in ((KT, 0.01, 30), (LK, 0.002, 3), (IK, 0.02, 45)):     # KT: penjualan kredit korporat; LK: mitra pembayaran; IK: pengiklan
    add('L1.14.CKPN_PCT', ix(c=c), '*', ck); add('L1.14.DSO', ix(c=c), '*', dso); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', 1)
add('L1.13.PORSI_PPN_MASUKAN', '', '*', 0.9)
add('L1.14.DPO_BAHAN', '', '*', 30); add('L1.14.DPO_LAIN', '', '*', 30)
ASET = {  # tujuan, umur, nilai sisa, tgl, harga awal, akum awal
    'server dan perangkat jaringan': ('PABRIK', 48, None, '2024-07', 14 * M9, 7 * M9),
    'perangkat keamanan dan penyimpanan data': ('PABRIK', 60, 200 * J, '2025-01', 6 * M9, 2400 * J),
    'klaster server baru': ('PABRIK', 48, None, None, None, None),
    'kendaraan operasional': ('JUAL', 96, 100 * J, '2023-01', 900 * J, 450 * J),
    'peralatan kantor': ('UMUM', 48, None, '2025-01', 1200 * J, 600 * J)}
for a, (tj, um, ns, tg, ha, ak) in ASET.items():
    add('L1.11.TUJUAN', ix(a=a), '*', tj); add('L1.11.UMUR', ix(a=a), '*', um)
    if ns: add('L1.11.NILAI_SISA', ix(a=a), '*', ns)
    if tg: add('L1.11.TGL', ix(a=a), '*', tg); add('L1.11.HARGA_AWAL', ix(a=a), '*', ha); add('L1.11.AKUM_AWAL', ix(a=a), '*', ak)
add('L1.11.CAPEX', ix(a='klaster server baru'), '2027-01', 2400 * J); add('L1.11.CAPEX', ix(a='klaster server baru'), '2027-02', 1600 * J)
add('L1.11.BULAN_SIAP', ix(a='klaster server baru'), '*', '2027-03')     # klaster baru siap Maret (kapasitas komputasi naik)
add('L1.11.BULAN_LEPAS', ix(a='kendaraan operasional'), '*', '2027-03'); add('L1.11.HASIL_JUAL', ix(a='kendaraan operasional'), '2027-03', 500 * J)
add('L1.12.PREPAID_BAYAR', '', '2027-01', 900 * J)                    # lisensi perangkat lunak dan asuransi siber setahun
SW = 'ruang pusat data sewa'
add('L1.12.MULAI_SEWA', ix(l=SW), '*', '2027-02'); add('L1.12.MASA_SEWA', ix(l=SW), '*', 36)
for t in ('2027-02', '2027-03'): add('L1.12.BAYAR_SEWA', ix(l=SW), t, 120 * J)
for f, jn, bg in (('kredit investasi', 'BERJANGKA', 0.095), ('rekening koran', 'REVOLVER', 0.11)):
    add('L1.12.JENIS', ix(f=f), '*', jn); add('L1.12.BUNGA_PCT', ix(f=f), '*', bg)
for t in T: add('L1.12.ANGSURAN', ix(f='kredit investasi'), t, 400 * J)
add('L1.12.PLAFON', ix(f='rekening koran'), '*', 10 * M9); add('L1.12.KAS_MIN', '', '*', 5 * M9)
for t in T: add('L1.13.PPH25', '', t, 700 * J); add('L1.13.KOREKSI', '', t, 60 * J)
for t, v in zip(T, (350 * J, 365 * J, 380 * J)): add('L1.13.PAJAK_TANGGUHAN_SALDO', '', t, v)
add('L1.13.BAYAR_PPH29', '', '2027-03', 600 * J); add('L1.13.DIVIDEN', '', '2027-03', 5 * M9)

# ================================================================== ENGINE E12 (marketplace transaksi) - lapis khusus lebih dahulu
# Februari sepi (bulan pendek, sesudah kampanye akhir tahun): utilisasi layanan di bawah normal -> kapasitas menganggur
VOL12 = (1100000, 820000, 1250000); HRG12 = (135000, 132000, 140000)
TAKE, LAYANAN, REFUND, BALIK = F('0.045'), 1000, F('0.025'), 1
PROMO12 = (F('0.006'), F('0.006'), F('0.012'))                        # voucher pembeli; kampanye Maret
MITRA12, POIN12, TEBUS12, HANGUS12 = F('0.004'), F('0.002'), F('0.3'), F('0.02')
add(K3 + 'PERAN_E12', ix(c=KT), '*', 'AGEN'); add(K3 + 'PELANGGAN_KONTRAK_E12', ix(c=KT), '*', 'MERCHANT')   # pelanggan menurut kontrak: mitra penjual
addb(K3 + 'VOL_JUAL_E12', ix(c=KT), VOL12); addb(K3 + 'HARGA_E12', ix(c=KT), HRG12)
add(K3 + 'TAKE_RATE_E12', ix(c=KT), '*', TAKE); add(K3 + 'REFUND_PCT_E12', ix(c=KT), '*', REFUND); add(K3 + 'PORSI_KOMISI_BALIK_E12', ix(c=KT), '*', BALIK)
addb(K3 + 'PROMO_PCT_E12', ix(c=KT), PROMO12); add(K3 + 'INSENTIF_MITRA_PCT_E12', ix(c=KT), '*', MITRA12)
add(K3 + 'DOMPET_PCT_E12', ix(c=KT), '*', 0.15); add(K3 + 'HARI_DOMPET_E12', ix(c=KT), '*', 10)
add(K3 + 'KARTU_PCT_E12', ix(c=KT), '*', 0.007); add(K3 + 'FRAUD_PCT_E12', ix(c=KT), '*', 0.0006)
add(K3 + 'PUNGUTAN_PCT_E12', ix(c=KT), '*', 0.002); add(K3 + 'HARI_SETOR_PUNGUTAN_E12', ix(c=KT), '*', 15)   # pajak dipungut atas transaksi mitra
add(K3 + 'HARI_TITIP_E12', ix(c=KT), '*', 5); add(K3 + 'HARI_UTANG_PEMASOK_E12', ix(c=KT), '*', 10)
add(K3 + 'PORSI_PENAMPUNG_E12', ix(c=KT), '*', 1); add(K3 + 'JAM_LAYANAN_UNIT_E12', ix(c=KT), '*', 0.0135)
add(K3 + 'PORSI_BERSAMA_E12', '', '*', 0.45)
# engine E12: hanya sel tanpa pengisi lapis khusus
PORSI_INT = F('0.03')
add(E12 + 'PORSI_INTERNAL', ix(c=KT), '*', PORSI_INT)                 # komisi atas voucher langganan sendiri (penjualan ke E10)
add(E12 + 'LAYANAN_UNIT', ix(c=KT), '*', LAYANAN)                     # biaya layanan per pesanan
add(E12 + 'PORSI_KREDIT', ix(c=KT), '*', 0.05); add(E12 + 'HARI_REFUND', ix(c=KT), '*', 7)   # pembeli korporat berkredit
add(E12 + 'POIN_PCT', ix(c=KT), '*', POIN12); add(E12 + 'TEBUS_POIN_PCT', ix(c=KT), '*', TEBUS12); add(E12 + 'HANGUS_POIN_PCT', ix(c=KT), '*', HANGUS12)
add(E12 + 'KOMP_PCT', ix(c=KT), '*', 0.0002)
addb(E12 + 'BEBAN_JUAL_LAIN', ix(c=KT), (150 * J, 100 * J, 250 * J))   # acara belanja kampanye
add(E12 + 'JAM_KERJA_ORANG', '', '*', 8); add(E12 + 'HC_HARIAN', '', '*', 20)
for g, v in {'SISTEM': 450 * J, 'PUSAT_LAYANAN': 300 * J, 'GATEWAY': 150 * J, 'PLATFORM': 500 * J, 'JAMINAN': 50 * J, 'RUANG': 90 * J}.items():
    add(E12 + f'POOL_{g}_DASAR', '', '*', v)
add(E12 + 'POOL_SISTEM_TARIF', '', '*', 350); addb(E12 + 'POOL_PUSAT_LAYANAN_TARIF', '', (22000, 22000, 24000))   # per pesanan; per jam layanan
for g, v in {G12[0]: 0.3, G12[3]: 0.4, G12[4]: 0.4}.items(): add(E12 + 'POOL_VAR_PCT', ix(g=g), '*', v)
add(E12 + 'KAP_NORMAL', '', '*', 0.65)
add(E12 + 'JAM_SISTEM_UNIT', ix(c=KT), '*', 0.002); add(E12 + 'LUAS_KANAL', ix(c=KT), '*', 400)

# ================================================================== ENGINE E10 (langganan dan iklan) - lapis khusus lebih dahulu
addb(K3 + 'PEL_BARU_E10', ix(o=BUL, c=LK), (21000, 16000, 24000)); addb(K3 + 'PEL_BARU_E10', ix(o=THN, c=LK), (6000, 3500, 5000))
addb(K3 + 'PEL_BARU_E10', ix(o=GRT, c=IK), (260000, 200000, 280000))
addb(K3 + 'CHURN_PCT_E10', ix(o=BUL), (0.07, 0.08, 0.065)); add(K3 + 'CHURN_PCT_E10', ix(o=THN), '*', 0.01); add(K3 + 'CHURN_PCT_E10', ix(o=GRT), '*', 0.08)
for o in O10: add(K3 + 'PORSI_AKTIF_BARU_E10', ix(o=o), '*', 0.5)
addb(K3 + 'ARPU_E10', ix(o=BUL, c=LK), (39000, 39000, 42000)); add(K3 + 'ARPU_E10', ix(o=THN, c=LK), '*', 37500)   # kenaikan harga paket bulanan Maret
addb(K3 + 'VOL_PEL_E10', ix(o=GRT, c=IK), (150, 130, 160))            # tayang iklan per pengguna gratis
add(K3 + 'BATAS_BAWAH_E10', ix(o=GRT, t=JD), '*', 0); add(K3 + 'BATAS_ATAS_E10', ix(o=GRT, t=JD), '*', 100); add(K3 + 'TARIF_JENJANG_E10', ix(o=GRT, t=JD), '*', 12)
add(K3 + 'BATAS_BAWAH_E10', ix(o=GRT, t=JV), '*', 100); add(K3 + 'TARIF_JENJANG_E10', ix(o=GRT, t=JV), '*', 8)   # jenjang volume tanpa batas atas
add(K3 + 'DISKON_PCT_E10', ix(o=BUL, c=LK), '*', 0.04); addb(K3 + 'DISKON_PCT_E10', ix(o=THN, c=LK), (0.1, 0.06, 0.06)); add(K3 + 'DISKON_PCT_E10', ix(o=GRT, c=IK), '*', 0.12)
addb(K3 + 'MENIT_HENTI_E10', ix(o=BUL), (20, 150, 30)); addb(K3 + 'MENIT_HENTI_E10', ix(o=THN), (20, 150, 30))   # gangguan layanan Februari
for o in (BUL, THN): add(K3 + 'MENIT_TARGET_E10', ix(o=o), '*', 45); add(K3 + 'TARIF_KREDIT_E10', ix(o=o), '*', 3)
for o, u in ((BUL, 18), (THN, 30), (GRT, 12)): add(K3 + 'UMUR_PELANGGAN_E10', ix(o=o), '*', u)
add(K3 + 'PORSI_PRABAYAR_E10', ix(o=BUL), '*', 1); add(K3 + 'PORSI_PRABAYAR_E10', ix(o=THN), '*', 1)
add(K3 + 'HARI_MUKA_E10', ix(o=BUL), '*', 12); add(K3 + 'HARI_MUKA_E10', ix(o=THN), '*', 170)
add(K3 + 'PORSI_KEDALUWARSA_E10', ix(o=BUL), '*', 0.005)              # voucher bulanan tidak diaktifkan
add(K3 + 'HARI_BELUM_TAGIH_E10', ix(o=GRT), '*', 12)                   # iklan ditagih ke pengiklan sesudah tayang
addb(K3 + 'JAM_FASE_E10', ix(h=RIS), (1500, 1400, 1500)); addb(K3 + 'JAM_FASE_E10', ix(h=PGB), (5200, 5000, 5400)); add(K3 + 'JAM_FASE_E10', ix(h=PML), '*', 1800)
addb(K3 + 'JAM_OPERASI_E10', '', (8800, 8600, 8800)); add(K3 + 'JAM_PRODUKTIF_E10', '', '*', 160)
add(K3 + 'PORSI_KAPITAL_E10', ix(h=PGB), '*', 0.75)
addb(K3 + 'PORSI_RILIS_E10', '', (0, 0, 0.6))                          # fitur pembayaran langganan dirilis Maret
add(K3 + 'UMUR_MANFAAT_E10', '', '*', 36)
for o, h, v, m in ((BUL, 8, 0.02, 0.1), (THN, 8, 0.02, 0.1), (GRT, 2.5, 0.01, 0.3)):
    add(K3 + 'PAKAI_BIAYA_E10', ix(o=o, y=HOST), '*', h); add(K3 + 'PAKAI_BIAYA_E10', ix(o=o, y=VER), '*', v); add(K3 + 'PAKAI_BIAYA_E10', ix(o=o, y=MOD), '*', m)
add(K3 + 'HARGA_BIAYA_E10', ix(y=HOST), '*', 150); add(K3 + 'HARGA_BIAYA_E10', ix(y=VER), '*', 2500); add(K3 + 'HARGA_BIAYA_E10', ix(y=MOD), '*', 300)
for o, tk, bt in ((BUL, 0.02, 15000), (THN, 0.015, 15000), (GRT, 0.002, 8000)):
    add(K3 + 'TIKET_PER_PEL_E10', ix(o=o), '*', tk); add(K3 + 'BIAYA_TIKET_E10', ix(o=o), '*', bt)
for o, mu in ((BUL, 1), (THN, 1), (GRT, 0.3)): add(K3 + 'MUATAN_PEL_E10', ix(o=o), '*', mu); add(K3 + 'PORSI_SEGMEN_E10', ix(o=o, w=KOMP), '*', 1)
addb(K3 + 'KAP_JARINGAN_E10', ix(w=KOMP), (1350000, 1350000, 2100000))   # klaster server baru siap Maret -> utilisasi di bawah normal
for o, jo, jm, lu in ((BUL, 2600, (9000, 8600, 9400), 500), (THN, 1200, (3600, 3500, 3700), 200), (GRT, 1800, (21000, 19000, 22500), 700)):
    add(K3 + 'JAM_ORANG_PLAN_E10', ix(o=o), '*', jo); addb(K3 + 'JAM_MESIN_PLAN_E10', ix(o=o), jm); add(K3 + 'LUAS_PLAN_E10', ix(o=o), '*', lu)
for k, v in (('PUSAT_DATA', 900 * J), ('KEAMANAN', 300 * J), ('PEML_PLATFORM', 250 * J), ('ASURANSI', 60 * J)): add(K3 + f'POOL_{k}_DASAR_E10', '', '*', v)
for g, v in {'pusat data dan kolokasi': 0.4, 'pemeliharaan platform dan jaringan': 0.3, 'upah tidak langsung': 0.1}.items():
    add(K3 + 'POOL_VAR_PCT_E10', ix(g=g), '*', v)
add(K3 + 'KAP_NORMAL_E10', '', '*', 0.75)
add(K3 + 'PORSI_BERSAMA_E10', '', '*', 0.55)
# engine E10: hanya sel tanpa pengisi lapis khusus
add(E10 + 'KOMISI_UNIT', ix(o=BUL, c=LK), '*', 8000); add(E10 + 'KOMISI_UNIT', ix(o=THN, c=LK), '*', 30000)   # komisi afiliasi per pelanggan baru
add(E10 + 'PORSI_PERPANJANG', ix(o=THN), '*', 0.02); add(E10 + 'KOMISI_PERP_UNIT', ix(o=THN), '*', 10000)
add(E10 + 'BEBAN_RUGI_KONTRAK', '', '2027-02', 90 * J); add(E10 + 'PAKAI_RUGI_KONTRAK', '', '2027-03', 30 * J)   # jaminan minimum lisensi musik merugi
add(E10 + 'POOL_PUSAT_DATA_TARIF', '', '*', 12000); add(E10 + 'POOL_PEML_PLATFORM_TARIF', '', '*', 25)   # per jam server; per pengguna ditagih
# perangkat: anggota "tidak dipakai"; harga dan umur diisi supaya ALOK_PERANGKAT dan PENY_PERANGKAT tidak bagi nol
# (pengganjal DIBIARKAN: PENJAGA-PEMBAGI §4 butir 34 BELUM, kelas b)
add(E10 + 'SSP_PERANGKAT', ix(v=PTP), '*', 1); add(E10 + 'UMUR_PERANGKAT', ix(v=PTP), '*', 1)
# ---- pasokan internal: komisi marketplace atas voucher langganan (sama dengan IF_PDPT_INTERNAL E12, dihitung dari isian E12 di atas)
LIAB_POIN0 = 300 * J                                                  # saldo poin pembuka (juga di saldo_awal)
liab_poin = F(LIAB_POIN0); INTERNAL = []
for v, h, pr in zip(VOL12, HRG12, PROMO12):
    gtv = F(v) * h
    hangus = liab_poin * HANGUS12; liab_poin = liab_poin + gtv * POIN12 - liab_poin * (TEBUS12 + HANGUS12)
    sebelum = gtv * TAKE + v * LAYANAN + hangus - gtv * REFUND * TAKE * BALIK
    pengurang = min(gtv * MITRA12, max(F(0), sebelum))                # pelanggan menurut kontrak MERCHANT: subsidi mitra mengurangi pendapatan
    INTERNAL.append((sebelum - pengurang) * PORSI_INT)
UNIT_PASOKAN = 2000                                                   # komisi per voucher langganan
addb(E10 + 'VOL_DISTRIBUSI', '', [x / UNIT_PASOKAN for x in INTERNAL]); add(E10 + 'BIAYA_PASOKAN_UNIT', '', '*', UNIT_PASOKAN)
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ------------------------------------------------------------------ saldo awal dan neraca saldo pembuka 31 Des 2026
SA = []
def sa(id_, idx, v): SA.append([id_, idx, num(v)])
sa('L1.15.KAS', '', 42 * M9)
PIUT = {KT: (7 * M9, 0.01), LK: (0, 0.002), IK: (5800 * J, 0.02)}
for c, (p, ck) in PIUT.items(): sa('L1.14.PIUTANG', ix(c=c), p); sa('L1.14.CKPN_SALDO', ix(c=c), F(p) * F(str(ck)))
# E12 per kanal; tanpa stok blok kuota (pengganjal STOK_UNIT 1 dicabut Des 2026: L2.E12.HARGA_RATA kini dijaga, BP-SKEMA §13)
E12SA = dict(PIUT_REFUND=800 * J, KAS_DIBATASI_E=20200 * J, DANA_TITIPAN=21 * M9, UTANG_PEMASOK=2 * M9, UTANG_PUNGUTAN=150 * J,
             LIAB_POIN=LIAB_POIN0, LIAB_DOMPET=6500 * J)
for k in ('STOK_UNIT', 'SALDO_BLOK', 'DEPOSIT', 'UM_PEMANDU', 'PIUT_REFUND', 'KAS_DIBATASI_E', 'DANA_TITIPAN', 'UTANG_PEMASOK', 'UTANG_BIAYA',
          'UM_PELANGGAN', 'DANA_JAMAAH', 'UTANG_PUNGUTAN', 'LIAB_POIN', 'LIAB_DOMPET'):
    sa(E12 + k, ix(c=KT), E12SA.get(k, 0))
assert E12SA['KAS_DIBATASI_E'] == E12SA['DANA_TITIPAN'] - E12SA['PIUT_REFUND']      # struktur rekening penampung pembuka (porsi 100%)
sa(E10 + 'PEL_AKHIR', ix(o=BUL, c=LK), 220000); sa(E10 + 'PEL_AKHIR', ix(o=THN, c=LK), 90000); sa(E10 + 'PEL_AKHIR', ix(o=GRT, c=IK), 2600000)
sa(E10 + 'ARPU_BP', ix(o=BUL, c=LK), 39000); sa(E10 + 'ARPU_BP', ix(o=THN, c=LK), 37500)
sa(E10 + 'SALDO_MUKA', ix(o=BUL, c=LK), 3200 * J); sa(E10 + 'SALDO_MUKA', ix(o=THN, c=LK), 17500 * J)
sa(E10 + 'ASET_BELUM_TAGIH', ix(o=GRT, c=IK), 1400 * J)
sa(E10 + 'ASET_KOMISI', ix(o=BUL, c=LK), 300 * J); sa(E10 + 'ASET_KOMISI', ix(o=THN, c=LK), 1500 * J)
sa(E10 + 'STOK_UNIT', ix(v=PTP), 0); sa(E10 + 'SALDO_PERANGKAT', ix(v=PTP), 0)   # tanpa stok (pengganjal 1 unit dicabut Des 2026: HARGA_RATA E10 dijaga)
sa(E10 + 'ASET_PERANGKAT', ix(v=PTP), 0)
sa(E10 + 'ASET_PL_SIAP', '', 6 * M9); sa(E10 + 'ASET_PL_DEV', '', 2500 * J)
sa(E10 + 'SALDO_PUNGUTAN', '', 0); sa(E10 + 'SALDO_GARANSI', '', 0); sa(E10 + 'PROVISI_RUGI', '', 0)
for a, (tj, um, ns, tg, ha, akm) in ASET.items():
    sa('L1.11.HARGA', ix(a=a), ha or 0); sa('L1.11.AKUM', ix(a=a), akm or 0); sa('L1.11.ADP', ix(a=a), 0)
sa('L1.12.PINJAMAN', ix(f='kredit investasi'), 12 * M9); sa('L1.12.PINJAMAN', ix(f='rekening koran'), 0)
sa('L1.12.ROU', ix(l=SW), 0); sa('L1.12.LIAB_SEWA', ix(l=SW), 0)
sa('L1.12.PREPAID_SALDO', '', 200 * J); sa('L1.12.AKRUAL', '', 1800 * J); sa('L1.12.PROVISI', '', 150 * J)
sa('L1.14.UTANG_BAHAN', '', 0); sa('L1.14.UTANG_LAIN', '', 2600 * J)
for k, (hc, gp, tj) in SDM.items():
    du = gp + tj
    sa('L1.9.UTANG_GAJI', ix(k=k), round(hc * du * F(4, 31))); sa('L1.9.UTANG_BPJS', ix(k=k), round(hc * du * F(11, 100) * F(12, 31)))
    sa('L1.9.UTANG_THR', ix(k=k), round(hc * du * F(9, 12))); sa('L1.9.UTANG_BONUS', ix(k=k), 0)
sa('L1.9.LIAB_IMBALAN', '', 3 * M9)
sa('L1.13.SALDO_PPN', '', 1600 * J); sa('L1.13.UTANG_PPH', '', 800 * J); sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', 340 * J)
sa('L1.13.MODAL', '', 15 * M9); sa('L1.13.AKUM_OCI', '', 0)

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
diisi_l3 = {}                                       # sel engine -> anggota tetap pada selektor masuk_ke (kosong = semua sel)
for r in reg.values():
    if r['lapis'] == '3' and r['masuk_ke'] and r['tipe'] != 'DIMENSI':
        tuju, _, sel = r['masuk_ke'].partition('[')
        diisi_l3.setdefault(tuju, []).append({kv.split('=')[0]: kv.split('=')[1] for kv in sel.rstrip(']').split(',') if '=' in kv})
angset = {(a[0], a[1], a[2]) for a in ang}
def lingkup(i):                                     # lingkup baris isian: engine baris L2, engine tujuan masuk_ke untuk L3, selain itu L1
    if i.startswith('L2.E'): return i.split('.')[1]
    if i.startswith(K3): return reg[i]['masuk_ke'].split('.')[1]
    return 'L1'
for id_, idx, per, v in IS:
    assert id_ in di and di[id_]['tipe'] in ('ASUMSI', 'AKTUAL'), id_
    sel_isi = dict(kv.split('=', 1) for kv in idx.split('|')) if idx else {}
    assert not any(all(sel_isi.get(d) == a for d, a in tetap.items()) for tetap in diisi_l3.get(id_, [])), ('sel engine diisi lapis khusus', id_, idx)
    assert not id_.startswith('L1.17.'), id_
    dims = [d for d in di[id_]['dimensi'].split(',') if d and d != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
    assert per == '*' or per in T
    for kv in (idx.split('|') if idx else []):
        d, a = kv.split('=', 1)
        assert (d, lingkup(id_), a) in angset, (id_, kv, lingkup(id_))
assert len({(a, b, c) for a, b, c, _ in IS}) == len(IS), [x for x in IS if sum(1 for y in IS if y[:3] == x[:3]) > 1][:5]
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
print('penjualan internal E12 -> E10 (komisi voucher):', [num(x) for x in INTERNAL])
