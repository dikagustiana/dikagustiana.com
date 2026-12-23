"""Menulis masukan REKAAN OPS-39 (freight forwarder dengan gudang konsolidasi, DUA ENGINE), tiga bulan BP Jan-Mar 2027.

  engine E6 (armada dan trip): operasi freight per moda - laut FCL, laut LCL konsolidasi, udara, darat dan domestik, pickup dan
     trucking lokal. Semua moda diangkut carrier (porsi carrier 100%), kecuali pickup dan trucking lokal yang sebagian memakai
     armada pickup sendiri (delapan unit, satu sopir per unit). Pendapatan bruto per shipment = sell rate per kg chargeable x
     chargeable weight; beban carrier = buy rate x chargeable weight.
  engine E1 (perdagangan dan distribusi, mode jasa): gudang konsolidasi (CFS) dan jasa pendukung. Kargo milik pelanggan:
     harga beli, harga jual, saldo persediaan barang kosong; yang dipakai hanya kapasitas, jam handling, pool gudang, dan jasa
     (kepabeanan dan dokumen, agen tujuan, handling konsolidasi).
Aliran antar-engine: (1) volume LCL engine E6 (shipment x m3 per shipment) menjadi volume masuk gudang engine E1 (M3_KONSOL);
(2) volume jasa kepabeanan dan agen tujuan engine E1 dihitung dari shipment engine E6 (VOL_KEPABEANAN, VOL_AGEN);
(3) biaya bersama lapis umum (SDM langsung, SDM tidak langsung, staf operasi, penyusutan operasi) dibagi 45% freight, 55% gudang;
(4) kanal (pelanggan kontrak dan spot) dipakai bersama: piutang, CKPN, komisi, PPN per kanal di lapis umum.
Lapis umum berangkat dari masukan OPS-41 (E6, jasa): baris tanpa kanal disalin, besaran SDM, aset, piutang, pinjaman, pajak ditulis ulang.
Isian ditulis pada lapis paling khusus (sel engine yang diisi lapis 3 lewat masuk_ke tidak diisi langsung; diperiksa di bawah).
Paket ini TIDAK punya kunci hitung tangan. Pakai: python3 -I tulis_masukan.py
"""
import csv, os
from fractions import Fraction as F

B = '/home/claude/backtest'
SUMBER = B + '/OPS-41/masukan'
OUT = B + '/OPS-39'
MAS = OUT + '/masukan'
os.makedirs(MAS, exist_ok=True)
T = ['2027-01', '2027-02', '2027-03']
K3, E6, E1 = 'L3.OPS39.', 'L2.E6.', 'L2.E1.'

FCL, LCL, UDR, DRT, PU = 'laut FCL', 'laut LCL konsolidasi', 'udara', 'darat dan domestik', 'pickup dan trucking lokal'
V6 = [FCL, LCL, UDR, DRT, PU]
KT, SP = 'pelanggan kontrak', 'pelanggan spot'
C = [KT, SP]                                                  # kanal bersama kedua engine
KARGO = 'kargo konsolidasi'
TERIMA, SIMPAN, STUFF = 'terima dan cek', 'simpan dan konsolidasi', 'stuffing dan muat'
S1 = [TERIMA, SIMPAN, STUFF]
BASIS = {TERIMA: 'BULANAN', SIMPAN: 'BULANAN', STUFF: 'BORONG'}
JK, JA, JH = 'jasa kepabeanan dan dokumen', 'jasa agen tujuan', 'jasa handling konsolidasi'
V1 = [JK, JA, JH]
SOL, PB = 'solar', 'pelumas dan ban'
M6 = {SOL: 'BBM', PB: 'PERAWATAN'}
G6 = ['sdm tidak langsung', 'staf operasi', 'penyusutan operasi', 'asuransi armada', 'izin dan lisensi', 'pemeliharaan armada', 'sistem pelacakan',
      'utilitas operasi', 'rumah tangga operasi']                # urutan SUSUN_g engine E6
G1 = ['SDM tidak langsung', 'staf gudang', 'penyusutan gudang', 'listrik', 'air dan utilitas', 'pemeliharaan alat', 'pemeliharaan bangunan',
      'keamanan dan kebersihan', 'mutu dan opname', 'asuransi gudang dan kargo']   # urutan SUSUN_g engine E1


def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)


def num(v):
    v = F(v)
    if v.denominator == 1: return str(v.numerator)
    return f"{float(v):.12f}".rstrip('0').rstrip('.')


def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())


rd = lambda f: list(csv.DictReader(open(f, encoding='utf-8')))
ang41 = rd(SUMBER + '/anggota.csv'); is41 = rd(SUMBER + '/isian.csv')

# ---------------------------------------------------------------- periode, anggota (PER LINGKUP)
W(MAS + '/periode.csv', ['periode', 'hari_kalender', 'status'], [[t, d, 'BP'] for t, d in zip(T, (31, 28, 31))])
ang = [['c', 'L1', c, ''] for c in C]
ang += [['v', 'E6', v, ''] for v in V6] + [['c', 'E6', c, ''] for c in C] + [['m', 'E6', m, f'L2.E6.JENIS_INPUT={k}'] for m, k in M6.items()]
ang += [['g', 'E6', g, ''] for g in G6]
ang += [['p', 'E1', KARGO, '']] + [['c', 'E1', c, ''] for c in C] + [['s', 'E1', s, f'L2.E1.BASIS_UPAH={BASIS[s]}'] for s in S1]
ang += [['v', 'E1', v, ''] for v in V1] + [['g', 'E1', g, ''] for g in G1]
ASET = {  # tujuan, umur (bulan), nilai sisa, tgl perolehan, harga awal, akum awal
    'armada pickup': ('PABRIK', 96, 560000000, '2024-01', 2800000000, 875000000),
    'bangunan gudang konsolidasi': ('PABRIK', 240, None, '2021-01', 6000000000, 1800000000),
    'forklift dan rak gudang': ('PABRIK', 96, 120000000, '2023-07', 1200000000, 506250000),
    'forklift baru': ('PABRIK', 96, 45000000, None, None, None),
    'kendaraan pemasaran': ('JUAL', 96, 48000000, '2023-01', 240000000, 96000000),
    'peralatan kantor dan sistem': ('UMUM', 48, None, '2025-01', 720000000, 360000000)}
for a in ang41:                                    # k, u, d, f dari OPS-41; a dan l ditulis ulang
    if a['lingkup'] != 'L1' or a['dimensi'] in 'acl': continue
    ang.append([a['dimensi'], a['lingkup'], a['anggota'], a['atribut']])
for a, (tj, *_) in ASET.items(): ang.append(['a', 'L1', a, f'L1.11.TUJUAN={tj}'])
SEWA = 'perluasan gudang konsolidasi'
ang.append(['l', 'L1', SEWA, 'L1.12.TUJUAN_SEWA=PABRIK'])
W(MAS + '/anggota.csv', ['dimensi', 'lingkup', 'anggota', 'atribut'], ang)

# ---------------------------------------------------------------- isian
IS = []
def add(id_, idx, per, v): IS.append([id_, idx, per, v if isinstance(v, str) else num(v)])
def addb(id_, idx, vs):                         # isian per bulan; sama semua bulan -> '*'
    if len(set(vs)) == 1: add(id_, idx, '*', vs[0])
    else:
        for t, v in zip(T, vs):
            if v is not None: add(id_, idx, t, v)

# lapis umum: salin OPS-41 kecuali baris berkanal, berskala, dan register aset/sewa
TULIS_ULANG = ('L1.8.', 'L1.14.', 'L1.11.', 'L1.12.TUJUAN_SEWA', 'L1.12.MULAI_SEWA', 'L1.12.MASA_SEWA', 'L1.12.DISKONTO', 'L1.12.BAYAR_SEWA',
               'L1.13.PORSI_KENA_PPN', 'L1.13.PPH25', 'L1.13.DIVIDEN', 'L1.13.BAYAR_PPH29', 'L1.13.SETOR_MODAL', 'L1.13.PAJAK_TANGGUHAN_SALDO',
               'L1.13.RUGI_FISKAL_AWAL', 'L1.9.HC_DASAR', 'L1.9.GAJI_POKOK', 'L1.9.TUNJANGAN', 'L1.9.TARIF_JAM_HARIAN', 'L1.12.CAIR',
               'L1.12.ANGSURAN', 'L1.12.PLAFON', 'L1.12.KAS_MIN', 'L1.10.SEWA_KANTOR_DASAR', 'L1.10.PROFESIONAL_DASAR', 'L1.10.TI_DASAR')
for r in is41:
    if not r['id'].startswith('L1.') or r['id'].startswith(TULIS_ULANG): continue
    add(r['id'], r['indeks'], r['periode'], r['nilai'])
SDM = {'LANGSUNG': (30, 4700000, 600000), 'TIDAK_LANGSUNG': (6, 5500000, 700000), 'STAF_PABRIK': (16, 7500000, 1000000), 'JUAL': (10, 7000000, 1500000),
       'UMUM': (12, 9000000, 2000000)}
for k, (hc, gp, tj) in SDM.items():
    add('L1.9.HC_DASAR', ix(k=k), '*', hc); add('L1.9.GAJI_POKOK', ix(k=k), '*', gp); add('L1.9.TUNJANGAN', ix(k=k), '*', tj)
add('L1.9.TARIF_JAM_HARIAN', '', '*', 25000)
add('L1.10.SEWA_KANTOR_DASAR', ix(d='keuangan'), '*', 35000000)
add('L1.10.PROFESIONAL_DASAR', ix(d='keuangan'), '*', 25000000)
add('L1.10.TI_DASAR', ix(d='keuangan'), '*', 18000000); add('L1.10.TI_DASAR', ix(d='SDM dan umum'), '*', 4000000)
# beban penjualan: komisi agen penjual untuk pelanggan spot, promosi dan pameran logistik
add('L1.8.KOMISI_PCT', ix(c=SP), '*', 0.015)
add('L1.8.PROMOSI_DASAR', '', '*', 25000000)
add('L1.8.LISTING', ix(c=KT), '2027-03', 15000000)                     # biaya tender kontrak tahunan
for c, ck, dso, ppn in ((KT, 0.01, 45, 0.1), (SP, 0.02, 14, 0.1)):     # PPN jasa freight: DPP nilai lain 10% dari tagihan
    add('L1.14.CKPN_PCT', ix(c=c), '*', ck); add('L1.14.DSO', ix(c=c), '*', dso); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', ppn)
add('L1.14.DPO_BAHAN', '', '*', 14); add('L1.14.DPO_LAIN', '', '*', 30)          # carrier ditagih 30 hari
addb('L1.14.UM_PELANGGAN', ix(c=SP), (120000000, 90000000, 140000000))         # deposit pelanggan spot sebelum booking
addb('L1.14.UM_PEMASOK', '', (250000000, 200000000, 300000000))                 # deposit ruang kapal dan pesawat
for a, (tj, um, ns, tg, ha, ak) in ASET.items():
    add('L1.11.TUJUAN', ix(a=a), '*', tj); add('L1.11.UMUR', ix(a=a), '*', um)
    if ns: add('L1.11.NILAI_SISA', ix(a=a), '*', ns)
    if tg: add('L1.11.TGL', ix(a=a), '*', tg); add('L1.11.HARGA_AWAL', ix(a=a), '*', ha); add('L1.11.AKUM_AWAL', ix(a=a), '*', ak)
add('L1.11.CAPEX', ix(a='forklift baru'), '2027-02', 450000000); add('L1.11.BULAN_SIAP', ix(a='forklift baru'), '*', '2027-02')
add('L1.11.BULAN_LEPAS', ix(a='kendaraan pemasaran'), '*', '2027-03'); add('L1.11.HASIL_JUAL', ix(a='kendaraan pemasaran'), '2027-03', 150000000)
add('L1.12.TUJUAN_SEWA', ix(l=SEWA), '*', 'PABRIK'); add('L1.12.MULAI_SEWA', ix(l=SEWA), '*', '2027-02')
add('L1.12.MASA_SEWA', ix(l=SEWA), '*', 36); add('L1.12.DISKONTO', ix(l=SEWA), '*', 0.11)
for t in T[1:]: add('L1.12.BAYAR_SEWA', ix(l=SEWA), t, 40000000)
add('L1.12.CAIR', ix(f='kredit investasi'), '2027-02', 400000000)            # pembiayaan forklift baru
for t, v in zip(T, (100000000, 100000000, 110000000)): add('L1.12.ANGSURAN', ix(f='kredit investasi'), t, v)
add('L1.12.PLAFON', ix(f='rekening koran'), '*', 3000000000); add('L1.12.KAS_MIN', '', '*', 2000000000)
add('L1.13.RUGI_FISKAL_AWAL', '', '*', 0)
for t, ptg in zip(T, (14000000, 12000000, 10000000)):
    add('L1.13.PPH25', '', t, 70000000); add('L1.13.PAJAK_TANGGUHAN_SALDO', '', t, ptg)
add('L1.13.BAYAR_PPH29', '', '2027-03', 45000000)
add('L1.13.DIVIDEN', '', '2027-03', 800000000)

# ================================================================ ENGINE E6: operasi freight
# volume shipment per moda dan pelanggan; Februari sepi (libur tahun baru Imlek, bulan pendek), Maret ramai menjelang bulan puasa
VOL = {(FCL, KT): (60, 46, 66), (FCL, SP): (24, 17, 28), (LCL, KT): (140, 100, 155), (LCL, SP): (90, 62, 100),
       (UDR, KT): (70, 58, 76), (UDR, SP): (40, 30, 45), (DRT, KT): (110, 88, 118), (DRT, SP): (50, 38, 56),
       (PU, KT): (260, 205, 280), (PU, SP): (120, 92, 135)}
#  per shipment: berat aktual kg, volume m3; faktor volumetrik per moda (kg per m3)
BERAT = {(FCL, KT): 18000, (FCL, SP): 16500, (LCL, KT): 1800, (LCL, SP): 1500, (UDR, KT): 260, (UDR, SP): 180,
         (DRT, KT): 3200, (DRT, SP): 2600, (PU, KT): 2000, (PU, SP): 1600}
M3 = {(FCL, KT): 55, (FCL, SP): 52, (LCL, KT): 4, (LCL, SP): 3.2, (UDR, KT): 1.5, (UDR, SP): 1.6,
      (DRT, KT): 12, (DRT, SP): 14, (PU, KT): 8, (PU, SP): 9}
FVOL = {FCL: 0, LCL: 1000, UDR: 167, DRT: 250, PU: 200}               # FCL: tarif per kg berat aktual kontainer
KAP = {FCL: 26000, LCL: 5000, UDR: 400, DRT: 8000, PU: 2500}          # kapasitas ruang per shipment; udara spot volumetrik 267 kg
JUAL = {(FCL, KT): 2000, (FCL, SP): 2300, (LCL, KT): 520, (LCL, SP): 600, (UDR, KT): 46000, (UDR, SP): 52000,
        (DRT, KT): 1250, (DRT, SP): 1400, (PU, KT): 650, (PU, SP): 750}
BELI = {(FCL, KT): 1720, (FCL, SP): 1800, (LCL, KT): 380, (LCL, SP): 380, (UDR, KT): 39500, (UDR, SP): 41000,
        (DRT, KT): 1020, (DRT, SP): 1060, (PU, KT): 560, (PU, SP): 580}
BELI_MAR = {(FCL, KT): 1800, (FCL, SP): 1900}                         # buy rate laut naik di Maret (kenaikan tarif carrier musim ramai)
TAMBAH = {(FCL, KT): 450000, (FCL, SP): 650000, (LCL, KT): 150000, (LCL, SP): 200000, (UDR, KT): 250000, (UDR, SP): 300000, (DRT, SP): 100000}
CARRIER = {(PU, KT): 0.35, (PU, SP): 0.5}                             # sisanya 100%: tanpa armada sendiri
for (v, c), vs in VOL.items():
    i = ix(v=v, c=c)
    addb(K3 + 'VOL_SHIPMENT', i, vs)
    add(K3 + 'BERAT_AKTUAL', i, '*', BERAT[v, c]); add(K3 + 'VOLUME_M3', i, '*', M3[v, c])
    add(K3 + 'PORSI_CARRIER', i, '*', CARRIER.get((v, c), 1))
    add(K3 + 'TARIF_JUAL_KG', i, '*', JUAL[v, c])
    addb(K3 + 'TARIF_BELI_KG', i, (BELI[v, c], BELI[v, c], BELI_MAR.get((v, c), BELI[v, c])))
    if (v, c) in TAMBAH: add(K3 + 'BIAYA_TAMBAHAN', i, '*', TAMBAH[v, c])
for v in V6:
    add(K3 + 'FAKTOR_VOLUMETRIK', ix(v=v), '*', FVOL[v]); add(K3 + 'KAP_RUANG', ix(v=v), '*', KAP[v])
# engine E6: hanya sel yang tidak diisi lapis khusus. Armada sendiri hanya pickup (8 unit, satu sopir per unit).
add(E6 + 'LAYANAN_HARI', ix(v=PU), '*', 1.3)                         # moda carrier tanpa armada sendiri: kosong (HARI_JALAN dijaga, BP-SKEMA §13)
add(E6 + 'AWAK_UNIT', ix(v=PU), '*', 1); add(E6 + 'HARI_LIBUR_JALAN', ix(v=PU), '*', 2); addb(E6 + 'HARI_OFF', ix(v=PU), (1, 1, 1.5))
add(E6 + 'HC_HARIAN', '', '*', 2)                                      # kenek borongan
add(E6 + 'JARAK_LAYANAN', ix(v=PU, c=KT), '*', 45); add(E6 + 'JARAK_LAYANAN', ix(v=PU, c=SP), '*', 55)
add(E6 + 'KOSONG_PCT', ix(v=PU), '*', 0.4)
add(E6 + 'UJ_LAYANAN', ix(v=PU, c=KT), '*', 60000); add(E6 + 'UJ_LAYANAN', ix(v=PU, c=SP), '*', 75000)   # tol, parkir, retribusi
add(E6 + 'RUTE_LAYANAN', ix(v=PU, c=SP), '*', 25000)                   # gate pass pelabuhan
add(E6 + 'HARI_KASBON', '', '*', 3)
add(E6 + 'JAM_ORANG_LAYANAN', ix(v=PU, c=SP), '*', 1)                  # lembur sopir order spot (jam per trip)
add(E6 + 'PREMI_LAYANAN', ix(v=PU, c=KT), '*', 15000); add(E6 + 'PREMI_LAYANAN', ix(v=PU, c=SP), '*', 20000)
add(E6 + 'DISKON_PCT', ix(v=FCL, c=KT), '*', 0.02); add(E6 + 'DISKON_PCT', ix(v=UDR, c=KT), '*', 0.01)    # rabat volume kontrak
add(E6 + 'KLAIM_PCT', ix(v=UDR, c=SP), '*', 0.003)                     # klaim kargo rusak atau terlambat
add(E6 + 'JAM_LEWAT', ix(v=FCL, c=SP), '*', 1); add(E6 + 'TARIF_JAM_LEWAT', ix(v=FCL, c=SP), '*', 900000)   # demurrage hari ditagihkan
addb(E6 + 'BEBAN_JUAL_LAIN', ix(c=SP), (18000000, 14000000, 20000000))  # platform pemesanan daring
add(E6 + 'STANDAR', ix(v=PU, m=SOL), '*', 0.12); add(E6 + 'STANDAR', ix(v=PU, m=PB), '*', 0.004)
add(E6 + 'SELISIH_PAKAI', ix(m=SOL), '*', 0.02)
addb(E6 + 'HARGA_LOKAL', ix(m=SOL), (12800, 12800, 13200)); add(E6 + 'HARGA_LOKAL', ix(m=PB), '*', 60000)
add(E6 + 'PORSI_ENERGI', ix(m=SOL), '*', 1)
add(E6 + 'DIO_INPUT', ix(m=SOL), '*', 4); add(E6 + 'DIO_INPUT', ix(m=PB), '*', 25)
add(E6 + 'SERVIS_KM', ix(v=PU), '*', 250); add(E6 + 'SERVIS_BULAN_UNIT', ix(v=PU), '*', 400000)
add(E6 + 'DARURAT', ix(v=PU), '2027-02', 6000000); add(E6 + 'KLAIM_PULIH_PCT', ix(v=PU), '*', 0.5); add(E6 + 'HARI_KLAIM', '', '*', 45)
add(E6 + 'PREMI_UNIT_TAHUN', ix(v=PU), '*', 7200000)
for g, v in {'IZIN': 28000000, 'BENGKEL': 9000000, 'TELEMATIKA': 22000000, 'UTILITAS': 14000000, 'RT': 9000000}.items(): add(E6 + f'POOL_{g}_DASAR', '', '*', v)
add(E6 + 'POOL_BENGKEL_TARIF', '', '*', 15000)                         # per unit-hari siap
addb(E6 + 'POOL_UTILITAS_TARIF', '', (4000, 4000, 4500))
for g, v in {'sdm tidak langsung': 0.2, 'pemeliharaan armada': 0.4, 'utilitas operasi': 0.5}.items(): add(E6 + 'POOL_VAR_PCT', ix(g=g), '*', v)
add(E6 + 'KAP_NORMAL', '', '*', 0.8)
add(K3 + 'PORSI_BERSAMA_FREIGHT', '', '*', 0.45)

# ================================================================ ENGINE E1: gudang konsolidasi dan jasa pendukung
add(K3 + 'PEMENUHAN_KONSOL', ix(c=KT), '*', 0.95); add(K3 + 'PEMENUHAN_KONSOL', ix(c=SP), '*', 0.9)   # sisanya langsung ke CFS pelabuhan
for s, (jh, bm, bk, li, kj, js, sh, op) in {TERIMA: (0.35, 1, 0, 2, 2.6, 7, 1, 3), SIMPAN: (0.2, 0.5, 0.5, 2, 4, 7, 1, 3),
                                             STUFF: (0.45, 0, 1, 2, 2.9, 7, 1, 4)}.items():
    add(K3 + 'JAM_HANDLING', ix(p=KARGO, s=s), '*', jh)
    if bm: add(K3 + 'BOBOT_MASUK_GUDANG', ix(s=s), '*', bm)
    if bk: add(K3 + 'BOBOT_KELUAR_GUDANG', ix(s=s), '*', bk)
    add(K3 + 'LINI_GUDANG', ix(s=s), '*', li); add(K3 + 'KAP_JAM_GUDANG', ix(s=s), '*', kj); add(K3 + 'JAM_SHIFT_GUDANG', ix(s=s), '*', js)
    add(K3 + 'SHIFT_GUDANG', ix(s=s), '*', sh); add(K3 + 'ORANG_PER_TITIK', ix(s=s), '*', op)
add(K3 + 'LISTRIK_GUDANG', '', '*', 16000000); add(K3 + 'PEML_GUDANG', '', '*', 7000000)
add(K3 + 'KEAMANAN_GUDANG', '', '*', 12000000); add(K3 + 'ASURANSI_GUDANG', '', '*', 9000000)
add(K3 + 'UTIL_NORMAL_GUDANG', '', '*', 0.8)
add(K3 + 'PORSI_KEPABEANAN', '', '*', 0.55); add(K3 + 'PORSI_AGEN', '', '*', 0.3)
for v, tj, bj in ((JK, 1500000, 650000), (JA, 1100000, 700000), (JH, 160000, 35000)):
    add(K3 + 'TARIF_JASA', ix(v=v), '*', tj); add(K3 + 'BIAYA_JASA', ix(v=v), '*', bj)
add(K3 + 'PORSI_BERSAMA_GUDANG_KONSOL', '', '*', 0.55)
# engine E1: sel yang tidak punya pengisi lapis khusus
for s, h in ((TERIMA, 0.05), (STUFF, 0.08)): add(E1 + 'HENTI_PCT', ix(s=s), '*', h)
for s, jm in ((TERIMA, 0.15), (SIMPAN, 0.1), (STUFF, 0.2)): add(E1 + 'JAM_MESIN_UNIT', ix(p=KARGO, s=s), '*', jm)   # jam forklift per m3
add(E1 + 'HC_HARIAN', '', '*', 3)
add(E1 + 'TARIF_BORONG', ix(s=STUFF), '*', 9000)                     # borongan stuffing per m3
add(E1 + 'RUANG_UNIT', ix(p=KARGO), '*', 1.25); add(E1 + 'KAP_RUANG', '', '*', 450)   # m3 lantai per m3 kargo (tumpukan terbatas)
add(E1 + 'LUAS_PRODUK', ix(p=KARGO), '*', 1800)
add(E1 + 'SIKLUS_PESAN', ix(p=KARGO), '*', 4)                         # rata-rata kargo menunggu konsolidasi 4 hari
add(E1 + 'SELISIH_TERIMA_PCT', ix(p=KARGO), '*', 0.002)               # selisih m3 terima lawan dokumen
# kargo diambil dan dikirim engine armada: UKURAN_DROP, DROP_TRIP, KAP_MUAT engine E1 kosong (DROP dan TRIP dijaga, BP-SKEMA §13)
for g, v in {'AIR': 3000000, 'PEML_ALAT': 6000000, 'MUTU': 4000000}.items(): add(E1 + f'POOL_{g}_DASAR', '', '*', v)
for g, v in {'LISTRIK': 12000, 'AIR': 1500, 'PEML_ALAT': 9000}.items(): add(E1 + f'POOL_{g}_TARIF', '', '*', v)   # per jam forklift
for g, v in {'SDM tidak langsung': 0.2, 'listrik': 0.5, 'air dan utilitas': 0.5, 'pemeliharaan alat': 0.4}.items(): add(E1 + 'POOL_VAR_PCT', ix(g=g), '*', v)
# talangan bea dan pajak impor atas nama pelanggan
addb(K3 + 'TALANGAN_BULAN', '', (950000000, 760000000, 1050000000)); add(K3 + 'HARI_TAGIH_TALANGAN', '', '*', 18)
add(K3 + 'PORSI_BELUM_TAGIH', '', '*', 0.08)                          # memo akrual carrier
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ---------------------------------------------------------------- saldo awal dan neraca saldo pembuka
SA = []
def sa(id_, idx, v): SA.append([id_, idx, num(v)])
sa('L1.15.KAS', '', 4200000000)
for c, p, ck in ((KT, 6900000000, 69000000), (SP, 950000000, 19000000)): sa('L1.14.PIUTANG', ix(c=c), p); sa('L1.14.CKPN_SALDO', ix(c=c), ck)
sa('L1.14.PIUTANG_TALANGAN', '', 560000000)
for v in V6:
    u = 8 if v == PU else 0
    sa(E6 + 'UNIT_AKHIR', ix(v=v), u); sa(E6 + 'DOCKING_SALDO', ix(v=v), 0); sa(E6 + 'UNIT_KELOLA', ix(v=v), 0); sa(E6 + 'ASET_UNIT_SALDO', ix(v=v), 0)
for m, u, n in ((SOL, 1200, 15000000), (PB, 80, 4800000)): sa(E6 + 'STOK_UNIT', ix(m=m), u); sa(E6 + 'SALDO_BAHAN', ix(m=m), n)
sa(E6 + 'KASBON_SALDO', '', 2500000); sa(E6 + 'PIUTANG_KLAIM', '', 0)
sa(E1 + 'STOK_UNIT', ix(p=KARGO), 95); sa(E1 + 'SALDO_DAGANG', ix(p=KARGO), 0); sa(E1 + 'PENYISIHAN_SALDO', ix(p=KARGO), 0)
sa(E1 + 'SALDO_PEMBIAYAAN', '', 0)
for a, (tj, um, ns, tg, ha, akm) in ASET.items():
    sa('L1.11.HARGA', ix(a=a), ha or 0); sa('L1.11.AKUM', ix(a=a), akm or 0); sa('L1.11.ADP', ix(a=a), 0)
sa('L1.12.PINJAMAN', ix(f='kredit investasi'), 2500000000); sa('L1.12.PINJAMAN', ix(f='rekening koran'), 0)
sa('L1.12.ROU', ix(l=SEWA), 0); sa('L1.12.LIAB_SEWA', ix(l=SEWA), 0)
sa('L1.12.PREPAID_SALDO', '', 6000000); sa('L1.12.AKRUAL', '', 220000000); sa('L1.12.PROVISI', '', 20000000)
sa('L1.14.UTANG_BAHAN', '', 8000000); sa('L1.14.UTANG_LAIN', '', 5200000000)
sa('L1.14.UM_PELANGGAN', ix(c=KT), 0); sa('L1.14.UM_PELANGGAN', ix(c=SP), 100000000)
sa('L1.14.UM_PEMASOK', '', 220000000)
for k, (hc, gp, tj) in SDM.items():
    du = gp + tj
    sa('L1.9.UTANG_GAJI', ix(k=k), round(hc * du * F(4, 31))); sa('L1.9.UTANG_BPJS', ix(k=k), round(hc * du * F(11, 100) * F(12, 31)))
    sa('L1.9.UTANG_THR', ix(k=k), round(hc * du * F(9, 12))); sa('L1.9.UTANG_BONUS', ix(k=k), round(hc * du * F(1, 4)))
sa('L1.9.LIAB_IMBALAN', '', 380000000)
sa('L1.13.SALDO_PPN', '', 45000000); sa('L1.13.UTANG_PPH', '', 50000000); sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', 15000000)
sa('L1.13.MODAL', '', 8000000000); sa('L1.13.AKUM_OCI', '', 0)
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', 'L1.14.PIUTANG_TALANGAN': 'PIUTANG_TALANGAN',
         E6 + 'SALDO_BAHAN': 'ARM_PERS_OPS', E6 + 'KASBON_SALDO': 'ARM_UM_OPS', E6 + 'PIUTANG_KLAIM': 'ARM_PIUTANG_KLAIM', E6 + 'DOCKING_SALDO': 'ARM_DOCKING',
         E6 + 'ASET_UNIT_SALDO': 'ARM_ASET_UNIT', E1 + 'SALDO_DAGANG': 'PERS_DAGANG', E1 + 'PENYISIHAN_SALDO': 'PENYISIHAN_PERS', E1 + 'SALDO_PEMBIAYAAN': 'UTANG_PEMBIAYAAN',
         'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L1.11.ADP': 'ADP', 'L1.12.PINJAMAN': 'UTANG_BANK', 'L1.12.PREPAID_SALDO': 'PREPAID',
         'L1.12.AKRUAL': 'AKRUAL', 'L1.12.PROVISI': 'PROVISI', 'L1.12.ROU': 'ROU', 'L1.12.LIAB_SEWA': 'LIAB_SEWA', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA',
         'L1.14.UTANG_LAIN': 'UTANG_LAIN', 'L1.14.UM_PELANGGAN': 'UM_JUAL', 'L1.14.UM_PEMASOK': 'UM_BELI', 'L1.9.UTANG_GAJI': 'UTANG_GAJI',
         'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR', 'L1.9.UTANG_BONUS': 'UTANG_BONUS', 'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN',
         'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.UTANG_PPH': 'UTANG_PPH', 'L1.13.PAJAK_TANGGUHAN_SALDO': 'ASET_PAJAK_TANGGUHAN', 'L1.13.MODAL': 'MODAL',
         'L1.13.AKUM_OCI': 'AKUM_OCI', 'L1.13.SALDO_LABA': 'SALDO_LABA'}
KUANT = {E6 + 'UNIT_AKHIR', E6 + 'UNIT_KELOLA', E6 + 'STOK_UNIT', E1 + 'STOK_UNIT'}
KREDIT = {'CKPN', 'AKUM', 'UTANG_BANK', 'AKRUAL', 'PROVISI', 'LIAB_SEWA', 'UTANG_USAHA', 'UTANG_LAIN', 'UM_JUAL', 'UTANG_GAJI', 'UTANG_BPJS',
          'UTANG_THR', 'UTANG_BONUS', 'LIAB_IMBALAN', 'UTANG_PPN', 'UTANG_PPH', 'MODAL', 'AKUM_OCI', 'SALDO_LABA', 'PENYISIHAN_PERS', 'UTANG_PEMBIAYAAN'}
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
    for kv in (idx.split('|') if idx else []):
        d, a = kv.split('=', 1)
        assert any(x[0] == d and x[2] == a for x in angset), (id_, kv)
assert len({(a, b, c) for a, b, c, _ in IS}) == len(IS), [x for x in IS if sum(1 for y in IS if y[:3] == x[:3]) > 1][:5]
akun_ok = {r['kunci'] for r in rd(OUT + '/AKUN-TB.csv')}
for a, _ in TB0: assert a in akun_ok, a
ps = {r['id'] for r in rd(OUT + '/POS-SALDO.csv')}
for id_, idx, _ in SA: assert id_ in ps, id_
l3_asumsi = [i for i, r in reg.items() if r['lapis'] == '3' and r['tipe'] == 'ASUMSI']
terisi = {r[0] for r in IS}
print('isian', len(IS), '| saldo_awal', len(SA), '| tb_awal', len(TB0), 'jumlah', sum(v for _, v in TB0), '| saldo laba pembuka', num(laba))
print('ASUMSI lapis khusus diisi', len([i for i in l3_asumsi if i in terisi]), 'dari', len(l3_asumsi), '| tidak diisi:', [i for i in l3_asumsi if i not in terisi])
