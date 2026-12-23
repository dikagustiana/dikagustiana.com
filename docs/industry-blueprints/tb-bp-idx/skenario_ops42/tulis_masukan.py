"""Menulis masukan REKAAN OPS-42 (distributor BBM industri dan gas dengan depot dan armada sendiri, DUA ENGINE), tiga bulan BP Jan-Mar 2027.

  engine E1 (perdagangan dan distribusi): depot BBM dan gas. Tiga produk: BBM industri (liter), LPG tabung (kg), gas curah (kg); dua
     segmen pelanggan (pelanggan industri, agen dan pangkalan); dua pemasok. Tebusan dibayar di muka (uang muka tebusan), susut terima,
     susut tangki, dan susut angkut masuk beban susut persediaan; alokasi pemasok membatasi volume jual (LPG di bulan Maret).
  engine E6 (armada dan trip): truk tangki BBM, truk dan skid gas, dan tabung beredar (register tabung milik perusahaan). Armada tidak
     punya pendapatan sendiri: biayanya (awak, solar, ban, pelumas, servis, uang jalan, premi, pool) masuk beban pokok sebagai biaya angkutan.
Aliran antar-engine: (1) volume jual engine E1 per segmen dibagi (1 - susut angkut) dan isi per trip menjadi jumlah trip engine E6
(TRIP_BBM, TRIP_GAS -> L2.E6.VOL_LAYANAN); (2) biaya bersama lapis umum dibagi 40% depot, 60% armada; (3) segmen pelanggan dipakai
bersama: piutang, CKPN, komisi, PPN per kanal di lapis umum.
Lapis umum berangkat dari masukan OPS-41 (E6, jasa): baris tanpa kanal disalin, besaran SDM, aset, piutang, pinjaman, pajak ditulis ulang.
Isian ditulis pada lapis paling khusus (sel engine yang diisi lapis 3 lewat masuk_ke tidak diisi langsung; diperiksa di bawah).
Paket ini TIDAK punya kunci hitung tangan. Pakai: python3 -I tulis_masukan.py
"""
import csv, os
from fractions import Fraction as F

B = '/home/claude/backtest'
SUMBER = B + '/OPS-41/masukan'
OUT = B + '/OPS-42'
MAS = OUT + '/masukan'
os.makedirs(MAS, exist_ok=True)
T = ['2027-01', '2027-02', '2027-03']
HARI_KERJA = (26, 24, 26)                                     # hari kalender 31/28/31 dikurangi libur OPS-41 5/4/5
K3, E6, E1 = 'L3.OPS42.', 'L2.E6.', 'L2.E1.'

BBM, LPG, CUR = 'BBM industri', 'LPG tabung', 'gas curah'
P = [BBM, LPG, CUR]
IND, AGN = 'pelanggan industri', 'agen dan pangkalan'
C = [IND, AGN]                                                # kanal bersama kedua engine
UT, PD = 'pemasok utama', 'pemasok pendukung'
RR = [UT, PD]
TRM, TMB, ISI = 'bongkar dan terima', 'timbun dan dipping', 'pengisian dan muat'
S1 = [TRM, TMB, ISI]
BASIS = {TRM: 'BULANAN', TMB: 'BULANAN', ISI: 'BORONG'}
TKI, GAS, TAB = 'truk tangki BBM', 'truk dan skid gas', 'tabung beredar'
V6 = [TKI, GAS, TAB]
SOL, BAN, PLM = 'solar', 'ban', 'pelumas'
M6 = {SOL: 'BBM', BAN: 'PERAWATAN', PLM: 'PERAWATAN'}
G6 = ['sdm tidak langsung', 'staf armada', 'penyusutan armada', 'asuransi armada', 'izin dan uji berkala', 'pemeliharaan pool', 'telematika',
      'utilitas pool', 'rumah tangga pool']                   # urutan SUSUN_g engine E6
G1 = ['SDM tidak langsung', 'staf depot', 'penyusutan depot', 'listrik', 'air dan utilitas', 'pemeliharaan pompa', 'pemeliharaan tangki',
      'keamanan depot', 'tera dan dipping', 'asuransi stok dan depot']   # urutan SUSUN_g engine E1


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
ang += [['p', 'E1', p, ''] for p in P] + [['c', 'E1', c, ''] for c in C] + [['r', 'E1', r, ''] for r in RR]
ang += [['s', 'E1', s, f'L2.E1.BASIS_UPAH={BASIS[s]}'] for s in S1] + [['v', 'E1', 'jasa pendukung', '']] + [['g', 'E1', g, ''] for g in G1]
ang += [['v', 'E6', v, ''] for v in V6] + [['c', 'E6', c, ''] for c in C] + [['m', 'E6', m, f'L3.OPS42.KELOMPOK_INPUT={k}'] for m, k in M6.items()]
ang += [['g', 'E6', g, ''] for g in G6]
ASET = {  # tujuan, umur (bulan), nilai sisa, tgl perolehan, harga awal, akum awal
    'tangki timbun dan pipa depot': ('PABRIK', 240, None, '2019-01', 9600000000, 3840000000),
    'pompa, meter, dan filling plant': ('PABRIK', 120, None, '2022-01', 3600000000, 1800000000),
    'truk tangki dan truk gas': ('PABRIK', 96, 1870000000, '2023-01', 9350000000, 3740000000),
    'tabung gas lama': ('PABRIK', 120, None, '2022-07', 4800000000, 2160000000),
    'sistem otomasi tangki': ('PABRIK', 60, None, None, None, None),
    'kendaraan pemasaran': ('JUAL', 96, 72000000, '2023-01', 360000000, 144000000),
    'peralatan kantor dan sistem': ('UMUM', 48, None, '2025-01', 480000000, 240000000)}
for a in ang41:                                    # k, u, d, f dari OPS-41; a dan l ditulis ulang
    if a['lingkup'] != 'L1' or a['dimensi'] in 'acl': continue
    ang.append([a['dimensi'], a['lingkup'], a['anggota'], a['atribut']])
for a, (tj, *_) in ASET.items(): ang.append(['a', 'L1', a, f'L1.11.TUJUAN={tj}'])
SEWA = 'lahan pool truk'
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
               'L1.12.ANGSURAN', 'L1.12.PLAFON', 'L1.12.KAS_MIN', 'L1.10.SEWA_KANTOR_DASAR', 'L1.10.PROFESIONAL_DASAR', 'L1.10.TI_DASAR',
               'L1.12.PROVISI_BEBAN', 'L1.12.PROVISI_PAKAI', 'L1.15.LAIN_LAIN')
for r in is41:
    if not r['id'].startswith('L1.') or r['id'].startswith(TULIS_ULANG): continue
    add(r['id'], r['indeks'], r['periode'], r['nilai'])
SDM = {'LANGSUNG': (48, 4800000, 600000), 'TIDAK_LANGSUNG': (8, 5500000, 700000), 'STAF_PABRIK': (12, 8000000, 1200000), 'JUAL': (10, 7500000, 1500000),
       'UMUM': (14, 9500000, 2000000)}
for k, (hc, gp, tj) in SDM.items():
    add('L1.9.HC_DASAR', ix(k=k), '*', hc); add('L1.9.GAJI_POKOK', ix(k=k), '*', gp); add('L1.9.TUNJANGAN', ix(k=k), '*', tj)
add('L1.9.TARIF_JAM_HARIAN', '', '*', 22000)
add('L1.10.SEWA_KANTOR_DASAR', ix(d='keuangan'), '*', 30000000)
add('L1.10.PROFESIONAL_DASAR', ix(d='keuangan'), '*', 30000000)
add('L1.10.TI_DASAR', ix(d='keuangan'), '*', 15000000); add('L1.10.TI_DASAR', ix(d='SDM dan umum'), '*', 4000000)
add('L1.12.PROVISI_BEBAN', '', '2027-01', 5000000); add('L1.12.PROVISI_BEBAN', '', '2027-02', 25000000)   # provisi pemulihan tumpahan
add('L1.12.PROVISI_BEBAN', '', '2027-03', 5000000); add('L1.12.PROVISI_PAKAI', '', '2027-03', 12000000)
add('L1.15.LAIN_LAIN', '', '2027-02', 6000000)                         # penjualan drum dan tabung afkir
# beban penjualan: komisi pemasaran untuk agen dan pangkalan, promosi
add('L1.8.KOMISI_PCT', ix(c=AGN), '*', 0.002)
add('L1.8.PROMOSI_DASAR', '', '*', 20000000)
add('L1.8.LISTING', ix(c=IND), '2027-01', 12000000)                    # biaya tender kontrak pasok industri tahunan
for c, ck, dso in ((IND, 0.005, 30), (AGN, 0.002, 7)):
    add('L1.14.CKPN_PCT', ix(c=c), '*', ck); add('L1.14.DSO', ix(c=c), '*', dso); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', 1)
add('L1.14.DPO_BAHAN', '', '*', 7); add('L1.14.DPO_LAIN', '', '*', 30)
addb('L1.14.UM_PELANGGAN', ix(c=AGN), (450000000, 380000000, 500000000))   # agen membayar di muka sebelum pengiriman
addb('L1.14.UM_PEMASOK', '', (60000000, 50000000, 70000000))              # uang muka suku cadang dan ban
for a, (tj, um, ns, tg, ha, ak) in ASET.items():
    add('L1.11.TUJUAN', ix(a=a), '*', tj); add('L1.11.UMUR', ix(a=a), '*', um)
    if ns: add('L1.11.NILAI_SISA', ix(a=a), '*', ns)
    if tg: add('L1.11.TGL', ix(a=a), '*', tg); add('L1.11.HARGA_AWAL', ix(a=a), '*', ha); add('L1.11.AKUM_AWAL', ix(a=a), '*', ak)
add('L1.11.CAPEX', ix(a='sistem otomasi tangki'), '2027-02', 150000000); add('L1.11.CAPEX', ix(a='sistem otomasi tangki'), '2027-03', 200000000)
add('L1.11.BULAN_SIAP', ix(a='sistem otomasi tangki'), '*', '2027-03')
add('L1.11.BULAN_LEPAS', ix(a='kendaraan pemasaran'), '*', '2027-03'); add('L1.11.HASIL_JUAL', ix(a='kendaraan pemasaran'), '2027-03', 230000000)
add('L1.12.TUJUAN_SEWA', ix(l=SEWA), '*', 'PABRIK'); add('L1.12.MULAI_SEWA', ix(l=SEWA), '*', '2027-02')
add('L1.12.MASA_SEWA', ix(l=SEWA), '*', 36); add('L1.12.DISKONTO', ix(l=SEWA), '*', 0.1)
for t in T[1:]: add('L1.12.BAYAR_SEWA', ix(l=SEWA), t, 30000000)
add('L1.12.CAIR', ix(f='kredit investasi'), '2027-02', 900000000)            # pembiayaan truk tangki baru
for t, v in zip(T, (200000000, 200000000, 220000000)): add('L1.12.ANGSURAN', ix(f='kredit investasi'), t, v)
add('L1.12.PLAFON', ix(f='rekening koran'), '*', 20000000000); add('L1.12.KAS_MIN', '', '*', 3000000000)
add('L1.13.RUGI_FISKAL_AWAL', '', '*', 0)
for t, ptg in zip(T, (30000000, 26000000, 24000000)):
    add('L1.13.PPH25', '', t, 180000000); add('L1.13.PAJAK_TANGGUHAN_SALDO', '', t, ptg)
add('L1.13.BAYAR_PPH29', '', '2027-03', 140000000)
add('L1.13.DIVIDEN', '', '2027-03', 1500000000)

# ================================================================ ENGINE E1: depot BBM dan gas
# volume dipesan per produk dan segmen (liter atau kg); Februari sepi (bulan pendek, libur), Maret ramai (stok menjelang bulan puasa)
VOL = {(BBM, IND): (1400000, 1150000, 1500000), (BBM, AGN): (150000, 120000, 170000),
       (LPG, IND): (120000, 100000, 135000), (LPG, AGN): (380000, 320000, 425000),
       (CUR, IND): (250000, 210000, 270000)}
ALOK = {BBM: (1800000, 1800000, 1800000), LPG: (560000, 560000, 500000), CUR: (320000, 320000, 320000)}   # LPG Maret dibatasi alokasi pemasok
HBELI = {BBM: (13450, 13450, 13700), LPG: (10900, 10900, 10750), CUR: (9400, 9400, 9400)}
HJUAL = {(BBM, IND): (14250, 14250, 14500), (BBM, AGN): (14050, 14050, 14300), (LPG, IND): (12950, 12950, 12950), (LPG, AGN): (12400, 12400, 12400),
         (CUR, IND): (11150, 11150, 11150)}
PORSI_PMS = {(BBM, UT): 1, (LPG, UT): 0.8, (LPG, PD): 0.2, (CUR, UT): 0.6, (CUR, PD): 0.4}
for (p, c), vs in VOL.items(): addb(K3 + 'VOLUME_DIBUTUHKAN', ix(p=p, c=c), vs)
for (p, c), vs in HJUAL.items(): addb(K3 + 'HARGA_JUAL', ix(p=p, c=c), vs)
for p in P:
    addb(K3 + 'ALOKASI_PEMASOK', ix(p=p), ALOK[p]); addb(K3 + 'HARGA_BELI', ix(p=p), HBELI[p])
for (p, r), v in PORSI_PMS.items(): add(K3 + 'PORSI_PEMASOK', ix(p=p, r=r), '*', v)
addb(K3 + 'UANG_MUKA_TEBUSAN', ix(r=UT), (2500000000, 2100000000, 2800000000)); addb(K3 + 'UANG_MUKA_TEBUSAN', ix(r=PD), (300000000, 250000000, 340000000))
for p, st, stk, sa, hp, lt, sk, ru in ((BBM, 0.002, 0.001, 0.0015, 2, 2, 3, 1), (LPG, 0.001, 0.0005, 0.0005, 1, 2, 2, 2.2),
                                      (CUR, 0.0015, 0.001, 0.001, 1, 1, 3, 2)):
    add(K3 + 'SUSUT_TERIMA_PCT', ix(p=p), '*', st); add(K3 + 'SUSUT_TANGKI_PCT', ix(p=p), '*', stk); add(K3 + 'SUSUT_ANGKUT_PCT', ix(p=p), '*', sa)
    add(K3 + 'HARI_PENGAMAN', ix(p=p), '*', hp); add(K3 + 'LEAD_TIME_TEBUS', ix(p=p), '*', lt); add(K3 + 'SIKLUS_TEBUS', ix(p=p), '*', sk)
    add(K3 + 'RUANG_PER_UNIT', ix(p=p), '*', ru)
for r, kt, ht in ((UT, 0.3, 30), (PD, 0.5, 45)):
    add(K3 + 'KLAIM_DITOLAK_PCT', ix(r=r), '*', kt); add(K3 + 'HARI_TAGIH_KLAIM', ix(r=r), '*', ht)
add(K3 + 'KAP_TANGKI', '', '*', 1100000)                               # liter setara
for k, v in {'LISTRIK_DEPOT': 25000000, 'PEML_POMPA': 10000000, 'PEML_TANGKI': 8000000, 'KEAMANAN_DEPOT': 18000000, 'TERA_DIPPING': 6000000,
             'ASURANSI_DEPOT': 15000000}.items(): add(K3 + k, '', '*', v)
add(K3 + 'UTIL_NORMAL_DEPOT', '', '*', 0.8)
add(K3 + 'PORSI_BERSAMA_DEPOT', '', '*', 0.4)
# engine E1: sel yang tidak punya pengisi lapis khusus
for s, (li, sh, js, kj, hn, op) in {TRM: (2, 1, 8, 7500, 0.05, 2), TMB: (1, 3, 8, 20000, 0, 1), ISI: (3, 2, 7, 2700, 0.08, 2)}.items():
    add(E1 + 'LINI', ix(s=s), '*', li); add(E1 + 'SHIFT', ix(s=s), '*', sh); add(E1 + 'JAM_SHIFT', ix(s=s), '*', js); add(E1 + 'KAP_JAM', ix(s=s), '*', kj)
    if hn: add(E1 + 'HENTI_PCT', ix(s=s), '*', hn)
    add(E1 + 'ORANG_PER_LINI', ix(s=s), '*', op); add(E1 + 'BASIS_UPAH', ix(s=s), '*', BASIS[s])
add(E1 + 'BOBOT_MASUK', ix(s=TRM), '*', 1); add(E1 + 'BOBOT_MASUK', ix(s=TMB), '*', 0.5)
add(E1 + 'BOBOT_KELUAR', ix(s=TMB), '*', 0.5); add(E1 + 'BOBOT_KELUAR', ix(s=ISI), '*', 1)
for (p, s), v in {(BBM, TRM): 0.00004, (LPG, TRM): 0.00008, (CUR, TRM): 0.00006, (BBM, TMB): 0.00001, (LPG, TMB): 0.00002, (CUR, TMB): 0.00002,
                  (BBM, ISI): 0.00006, (LPG, ISI): 0.0002, (CUR, ISI): 0.0001}.items():
    add(E1 + 'JAM_MESIN_UNIT', ix(p=p, s=s), '*', v)                   # jam pompa per liter atau kg
for (p, s), v in {(BBM, TRM): 0.00025, (LPG, TRM): 0.0003, (CUR, TRM): 0.0003, (BBM, TMB): 0.0002, (LPG, TMB): 0.0002, (CUR, TMB): 0.0002,
                  (BBM, ISI): 0.0004, (LPG, ISI): 0.0015, (CUR, ISI): 0.0006}.items():
    add(E1 + 'JAM_ORANG_UNIT', ix(p=p, s=s), '*', v)                   # jam orang per liter atau kg (LPG: isi tabung)
add(E1 + 'HC_HARIAN', '', '*', 6)                                       # pengisi tabung borongan
add(E1 + 'TARIF_BORONG', ix(s=ISI), '*', 12)                           # per liter atau kg diisi dan dimuat
add(E1 + 'DISKON_PCT', ix(p=BBM, c=IND), '*', 0.003)                   # rabat volume kontrak industri
# pengiriman oleh engine armada: UKURAN_DROP, DROP_TRIP, KAP_MUAT engine persediaan tidak diisi (pengganjal 1 dicabut Des 2026; DROP dan TRIP dijaga)
add(E1 + 'POOL_AIR_DASAR', '', '*', 2500000)
for g, v in {'LISTRIK': 35000, 'AIR': 2000, 'PEML_ALAT': 12000}.items(): add(E1 + f'POOL_{g}_TARIF', '', '*', v)   # per jam pompa
for g, v in {'SDM tidak langsung': 0.2, 'listrik': 0.4, 'air dan utilitas': 0.5, 'pemeliharaan pompa': 0.4}.items(): add(E1 + 'POOL_VAR_PCT', ix(g=g), '*', v)
for p, v in ((BBM, 2400), (LPG, 1600), (CUR, 800)): add(E1 + 'LUAS_PRODUK', ix(p=p), '*', v)
add(E1 + 'RABAT_BELI_PCT', ix(r=UT), '*', 0.002)
add(E1 + 'INSENTIF_UNIT', ix(p=BBM), '*', 15)                          # insentif volume pemasok per liter terjual
add(E1 + 'PP_UNIT', ix(p=LPG), '2027-03', 150)                         # kompensasi turun harga LPG atas stok awal Maret
add(E1 + 'PORSI_DIBIAYAI', ix(p=BBM), '*', 0.5); add(E1 + 'BUNGA_STOK_PCT', '', '*', 0.095)   # pembiayaan stok BBM oleh bank

# ================================================================ ENGINE E6: armada truk dan tabung beredar
add(K3 + 'UNIT_MASUK', ix(v=TKI), '2027-02', 1); add(K3 + 'UNIT_MASUK', ix(v=TAB), '2027-02', 300)
for t in T: add(K3 + 'UNIT_KELUAR', ix(v=TAB), t, 40)                 # tabung afkir dan hilang
for v, aw, tr, hl, kap in ((TKI, 2, 1.5, 2, 8000), (GAS, 2, 2, 2, 4500), (TAB, 0, 0, 0, 0)):
    if aw: add(K3 + 'AWAK_PER_UNIT', ix(v=v), '*', aw)
    if tr: add(K3 + 'TRIP_PER_HARI', ix(v=v), '*', tr)                  # tabung tidak diisi (pengganjal 1 dicabut Des 2026; HARI_JALAN dijaga)
    if hl: add(K3 + 'HARI_LIBUR_OPERASI', ix(v=v), '*', hl)
    if kap: add(K3 + 'KAP_ISI', ix(v=v), '*', kap)
addb(K3 + 'HARI_SERVIS', ix(v=TKI), (1, 1.5, 1)); addb(K3 + 'HARI_SERVIS', ix(v=GAS), (1, 2, 1))
addb(K3 + 'HARI_SERVIS', ix(v=TAB), HARI_KERJA)                        # tabung bukan kendaraan: tidak punya hari siap jalan (CATATAN, celah)
for (v, c), (isi, km, uj, pr) in {(TKI, IND): (8000, 90, 250000, 75000), (TKI, AGN): (5000, 60, 180000, 60000),
                                  (GAS, IND): (4000, 70, 200000, 60000), (GAS, AGN): (3000, 45, 150000, 50000)}.items():
    i = ix(v=v, c=c)
    add(K3 + 'ISI_PER_TRIP', i, '*', isi); add(K3 + 'KM_TRIP', i, '*', km); add(K3 + 'UJ_TRIP', i, '*', uj); add(K3 + 'PREMI_TRIP', i, '*', pr)
for v, ks, ks_, bn, sv, pa in ((TKI, 0.5, 0.3, 0.0002, 450, 18000000), (GAS, 0.45, 0.22, 0.00015, 400, 12000000), (TAB, None, None, None, None, 30000)):
    if ks: add(K3 + 'KOSONG_BALIK', ix(v=v), '*', ks); add(K3 + 'KONSUMSI_SOLAR', ix(v=v), '*', ks_); add(K3 + 'BAN_PER_KM', ix(v=v), '*', bn)
    if sv: add(K3 + 'SERVIS_KM', ix(v=v), '*', sv)
    add(K3 + 'PREMI_ASURANSI', ix(v=v), '*', pa)
addb(K3 + 'HARGA_SOLAR', '', (13000, 13000, 13400)); add(K3 + 'HARGA_BAN', '', '*', 3200000)
for k, v in {'IZIN_KIR': 15000000, 'BENGKEL_POOL': 12000000, 'TELEMATIKA': 9000000, 'UTILITAS_POOL': 6000000}.items(): add(K3 + k, '', '*', v)
add(K3 + 'UTIL_NORMAL_ARMADA', '', '*', 0.8)
add(K3 + 'PORSI_BERSAMA_ARMADA', '', '*', 0.6)
for m, k in M6.items(): add(K3 + 'KELOMPOK_INPUT', ix(m=m), '*', k)
# tabung beredar: keluar ke dan kembali dari pelanggan (unit)
for c, kl, kb in ((IND, (2400, 2000, 2600), (2350, 2050, 2500)), (AGN, (600, 500, 650), (590, 510, 620))):
    addb(K3 + 'TABUNG_KELUAR', ix(c=c), kl); addb(K3 + 'TABUNG_KEMBALI', ix(c=c), kb)
# engine E6: sel yang tidak punya pengisi lapis khusus
for v in (TKI, GAS): add(E6 + 'STANDAR', ix(v=v, m=PLM), '*', 0.003)  # liter pelumas per km
add(E6 + 'HARGA_LOKAL', ix(m=PLM), '*', 55000)
add(E6 + 'SELISIH_PAKAI', ix(m=SOL), '*', 0.03)
add(E6 + 'PORSI_ENERGI', ix(m=SOL), '*', 1)
add(E6 + 'DIO_INPUT', ix(m=SOL), '*', 3); add(E6 + 'DIO_INPUT', ix(m=BAN), '*', 30); add(E6 + 'DIO_INPUT', ix(m=PLM), '*', 30)
add(E6 + 'SERVIS_BULAN_UNIT', ix(v=TKI), '*', 1500000); add(E6 + 'SERVIS_BULAN_UNIT', ix(v=GAS), '*', 1200000)
add(E6 + 'SERVIS_BULAN_UNIT', ix(v=TAB), '*', 2500)                    # uji ulang dan cat tabung, per tabung per bulan
add(E6 + 'DARURAT', ix(v=TKI), '2027-02', 8000000); add(E6 + 'KLAIM_PULIH_PCT', ix(v=TKI), '*', 0.6); add(E6 + 'HARI_KLAIM', '', '*', 30)
add(E6 + 'HARI_KASBON', '', '*', 2)
add(E6 + 'HARGA_UNIT', ix(v=TKI), '*', 1150000000); add(E6 + 'UMUR_UNIT', ix(v=TKI), '*', 96)
add(E6 + 'HARGA_UNIT', ix(v=TAB), '*', 1400000); add(E6 + 'UMUR_UNIT', ix(v=TAB), '*', 120)
add(E6 + 'POOL_RT_DASAR', '', '*', 5000000)
add(E6 + 'POOL_BENGKEL_TARIF', '', '*', 20000); addb(E6 + 'POOL_UTILITAS_TARIF', '', (5000, 5000, 5500))   # per unit-hari siap
for g, v in {'sdm tidak langsung': 0.2, 'pemeliharaan pool': 0.4, 'utilitas pool': 0.5}.items(): add(E6 + 'POOL_VAR_PCT', ix(g=g), '*', v)
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ---------------------------------------------------------------- saldo awal dan neraca saldo pembuka
SA = []
def sa(id_, idx, v): SA.append([id_, idx, num(v)])
sa('L1.15.KAS', '', 5000000000)
for c, p, ck in ((IND, 26500000000, 132500000), (AGN, 1100000000, 2200000)): sa('L1.14.PIUTANG', ix(c=c), p); sa('L1.14.CKPN_SALDO', ix(c=c), ck)
STOK0 = {BBM: (330000, 13400), LPG: (75000, 10900), CUR: (38000, 9400)}
for p, (u, h) in STOK0.items():
    sa(E1 + 'STOK_UNIT', ix(p=p), u); sa(E1 + 'SALDO_DAGANG', ix(p=p), u * h); sa(E1 + 'PENYISIHAN_SALDO', ix(p=p), 0)
for r, pp, um in ((UT, 95000000, 2400000000), (PD, 12000000, 280000000)): sa(E1 + 'PIUTANG_PRINSIPAL', ix(r=r), pp); sa(E1 + 'UM_PRINSIPAL', ix(r=r), um)
sa(E1 + 'SALDO_PEMBIAYAAN', '', 330000 * 13400 // 2)
for v, u in ((TKI, 6), (GAS, 5), (TAB, 4000)):
    sa(E6 + 'UNIT_AKHIR', ix(v=v), u); sa(E6 + 'DOCKING_SALDO', ix(v=v), 0); sa(E6 + 'UNIT_KELOLA', ix(v=v), 0); sa(E6 + 'ASET_UNIT_SALDO', ix(v=v), 0)
for m, u, n in ((SOL, 2000, 26000000), (BAN, 12, 38400000), (PLM, 300, 16500000)): sa(E6 + 'STOK_UNIT', ix(m=m), u); sa(E6 + 'SALDO_BAHAN', ix(m=m), n)
sa(E6 + 'KASBON_SALDO', '', 6000000); sa(E6 + 'PIUTANG_KLAIM', '', 0)
sa(K3 + 'TABUNG_DI_PELANGGAN', '', 2600)
for a, (tj, um, ns, tg, ha, akm) in ASET.items():
    sa('L1.11.HARGA', ix(a=a), ha or 0); sa('L1.11.AKUM', ix(a=a), akm or 0); sa('L1.11.ADP', ix(a=a), 0)
sa('L1.12.PINJAMAN', ix(f='kredit investasi'), 6000000000); sa('L1.12.PINJAMAN', ix(f='rekening koran'), 9000000000)
sa('L1.12.ROU', ix(l=SEWA), 0); sa('L1.12.LIAB_SEWA', ix(l=SEWA), 0)
sa('L1.12.PREPAID_SALDO', '', 6000000); sa('L1.12.AKRUAL', '', 260000000); sa('L1.12.PROVISI', '', 30000000)
sa('L1.14.UTANG_BAHAN', '', 5600000000); sa('L1.14.UTANG_LAIN', '', 1200000000)
sa('L1.14.UM_PELANGGAN', ix(c=IND), 0); sa('L1.14.UM_PELANGGAN', ix(c=AGN), 420000000)
sa('L1.14.UM_PEMASOK', '', 55000000)
for k, (hc, gp, tj) in SDM.items():
    du = gp + tj
    sa('L1.9.UTANG_GAJI', ix(k=k), round(hc * du * F(4, 31))); sa('L1.9.UTANG_BPJS', ix(k=k), round(hc * du * F(11, 100) * F(12, 31)))
    sa('L1.9.UTANG_THR', ix(k=k), round(hc * du * F(9, 12))); sa('L1.9.UTANG_BONUS', ix(k=k), round(hc * du * F(1, 4)))
sa('L1.9.LIAB_IMBALAN', '', 520000000)
sa('L1.13.SALDO_PPN', '', 210000000); sa('L1.13.UTANG_PPH', '', 160000000); sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', 32000000)
sa('L1.13.MODAL', '', 20000000000); sa('L1.13.AKUM_OCI', '', 0)
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN',
         E6 + 'SALDO_BAHAN': 'ARM_PERS_OPS', E6 + 'KASBON_SALDO': 'ARM_UM_OPS', E6 + 'PIUTANG_KLAIM': 'ARM_PIUTANG_KLAIM', E6 + 'DOCKING_SALDO': 'ARM_DOCKING',
         E6 + 'ASET_UNIT_SALDO': 'ARM_ASET_UNIT', E1 + 'SALDO_DAGANG': 'PERS_DAGANG', E1 + 'PENYISIHAN_SALDO': 'PENYISIHAN_PERS', E1 + 'SALDO_PEMBIAYAAN': 'UTANG_PEMBIAYAAN',
         E1 + 'PIUTANG_PRINSIPAL': 'PIUTANG_PRINSIPAL', E1 + 'UM_PRINSIPAL': 'UM_PRINSIPAL',
         'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L1.11.ADP': 'ADP', 'L1.12.PINJAMAN': 'UTANG_BANK', 'L1.12.PREPAID_SALDO': 'PREPAID',
         'L1.12.AKRUAL': 'AKRUAL', 'L1.12.PROVISI': 'PROVISI', 'L1.12.ROU': 'ROU', 'L1.12.LIAB_SEWA': 'LIAB_SEWA', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA',
         'L1.14.UTANG_LAIN': 'UTANG_LAIN', 'L1.14.UM_PELANGGAN': 'UM_JUAL', 'L1.14.UM_PEMASOK': 'UM_BELI', 'L1.9.UTANG_GAJI': 'UTANG_GAJI',
         'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR', 'L1.9.UTANG_BONUS': 'UTANG_BONUS', 'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN',
         'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.UTANG_PPH': 'UTANG_PPH', 'L1.13.PAJAK_TANGGUHAN_SALDO': 'ASET_PAJAK_TANGGUHAN', 'L1.13.MODAL': 'MODAL',
         'L1.13.AKUM_OCI': 'AKUM_OCI', 'L1.13.SALDO_LABA': 'SALDO_LABA'}
KUANT = {E6 + 'UNIT_AKHIR', E6 + 'UNIT_KELOLA', E6 + 'STOK_UNIT', E1 + 'STOK_UNIT', K3 + 'TABUNG_DI_PELANGGAN'}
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
