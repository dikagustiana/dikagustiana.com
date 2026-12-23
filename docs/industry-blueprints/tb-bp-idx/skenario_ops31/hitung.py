# Hitung tangan KUNCI OPS-31 (penyusun skenario), langsung dari KEBIJAKAN.md OPS-31.
# Tidak membaca registry/mesin. Presisi penuh (Fraction); pembulatan hanya saat menulis kunci.
# Lapis umum (SDM, aset, sewa, pendanaan, pajak, modal kerja, laporan) disesuaikan dari skenario_prd01/hitung.py;
# bagian B-E (penjualan multikanal, pengiriman, kapasitas, pembelian, prinsipal, persediaan, pool) ditulis baru.
import csv
from fractions import Fraction as F

OUT = '/home/claude/backtest/OPS-31'
MAS = OUT + '/masukan'

T = ['2027-01', '2027-02', '2027-03']
DAYS = {'2027-01': 31, '2027-02': 28, '2027-03': 31}
LIBUR = {'2027-01': 5, '2027-02': 4, '2027-03': 5}
P = ['atasan', 'bawahan']
C = ['toko', 'konsinyasi', 'online']
RR = ['vendor utama', 'maklon']
S = ['terima', 'simpan', 'ambil dan kemas', 'muat dan kirim', 'retur']
V = ['jasa pendukung']
G = ['SDM tidak langsung', 'staf gudang dan toko', 'penyusutan', 'listrik', 'air dan utilitas',
     'pemeliharaan alat', 'pemeliharaan bangunan', 'keamanan dan kebersihan', 'mutu dan opname', 'asuransi persediaan']
K = ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK', 'JUAL', 'UMUM']
A = ['rak dan alat angkut gudang', 'perlengkapan toko baru', 'kendaraan operasional lama', 'peralatan kantor']
FAS = ['kredit investasi', 'rekening koran']
DEPT = 'keuangan dan umum'
SEWA = 'ruang pamer'
BASIS = {'terima': 'BORONG', 'simpan': 'BULANAN', 'ambil dan kemas': 'JAM', 'muat dan kirim': 'BULANAN', 'retur': 'JAM'}

# ------------------------------------------------------------------ MASUKAN
# B. penjualan (pcs)
MINTA = {('atasan', 'toko'): [3000, 3400, 2800], ('atasan', 'konsinyasi'): [2000, 2300, 1900],
         ('atasan', 'online'): [1500, 1800, 1400],
         ('bawahan', 'toko'): [2000, 2200, 1800], ('bawahan', 'konsinyasi'): [1500, 1600, 1300],
         ('bawahan', 'online'): [1000, 1200, 900]}
TEPAT = {('atasan', 'toko'): F('0.95'), ('atasan', 'konsinyasi'): F(1), ('atasan', 'online'): F(1),
         ('bawahan', 'toko'): F(1), ('bawahan', 'konsinyasi'): F('0.9'), ('bawahan', 'online'): F(1)}
HDAFTAR = {('atasan', 'toko'): 200000, ('atasan', 'konsinyasi'): 220000, ('atasan', 'online'): 190000,
           ('bawahan', 'toko'): 300000, ('bawahan', 'konsinyasi'): 330000, ('bawahan', 'online'): 280000}
MARKDOWN = {('atasan', 'toko'): F('0.10'), ('atasan', 'konsinyasi'): F('0.05'), ('atasan', 'online'): F('0.12'),
            ('bawahan', 'toko'): F('0.08'), ('bawahan', 'konsinyasi'): F('0.05'), ('bawahan', 'online'): F('0.10')}
MARGIN_DS = {'konsinyasi': F('0.25')}
PROMO = {('atasan', 'toko'): F('0.02'), ('atasan', 'online'): F('0.03'),
         ('bawahan', 'konsinyasi'): F('0.02'), ('bawahan', 'online'): F('0.03')}
RETUR = {('atasan', 'online'): F('0.08'), ('bawahan', 'online'): F('0.06'), ('atasan', 'toko'): F('0.01')}
LAYAK = {'atasan': F('0.7'), 'bawahan': F('0.6')}
KOMISI_MP = {'online': F('0.08')}
SUBSIDI = {'online': 5000}
COUNTER = {'konsinyasi': 5}
SPG = {'konsinyasi': F('1.5')}

# pengiriman (K-15a)
UKURAN_DROP = {'toko': 200, 'konsinyasi': 100, 'online': 2}
PORSI_SENDIRI = {'toko': F(1), 'konsinyasi': F('0.6')}
DROP_TRIP = {'toko': 4, 'konsinyasi': 5, 'online': 50}
KAP_MUAT = {'toko': 600, 'konsinyasi': 800, 'online': 500}
KM_TRIP = {'toko': 60, 'konsinyasi': 80}
LITER_KM = {'toko': F('0.15'), 'konsinyasi': F('0.15')}
HARGA_BBM = 10000
PERAWATAN_KM = {'toko': 800, 'konsinyasi': 1000}
TOL_TRIP = {'toko': 50000, 'konsinyasi': 75000}
TARIF_ANGKUT = {'konsinyasi': 1500, 'online': 9000}

# C. kapasitas
SHIFT = {s: 1 for s in S}
JAMSHIFT = {s: 8 for s in S}
LINI = {'terima': 2, 'simpan': 1, 'ambil dan kemas': 3, 'muat dan kirim': 2, 'retur': 1}
HENTI = {'terima': F('0.05'), 'ambil dan kemas': F('0.10'), 'muat dan kirim': F('0.05')}
KAP_JAM = {'terima': 60, 'simpan': 200, 'ambil dan kemas': 25, 'muat dan kirim': 40, 'retur': 5}
ORANG_LINI = {'terima': 1, 'simpan': 2, 'ambil dan kemas': 2, 'muat dan kirim': 2, 'retur': 1}
HC_HARIAN = 6
BOBOT_MASUK = {'terima': F(1), 'simpan': F(1)}
BOBOT_KELUAR = {'ambil dan kemas': F(1), 'muat dan kirim': F('0.9')}
BOBOT_RETUR = {'retur': F(1), 'simpan': F('0.5')}
JM = {('atasan', 'terima'): F('0.010'), ('bawahan', 'terima'): F('0.012'),
      ('atasan', 'simpan'): F('0.005'), ('bawahan', 'simpan'): F('0.008'),
      ('atasan', 'ambil dan kemas'): F('0.020'), ('bawahan', 'ambil dan kemas'): F('0.025'),
      ('atasan', 'muat dan kirim'): F('0.008'), ('bawahan', 'muat dan kirim'): F('0.010')}
JO = {('atasan', 'terima'): F('0.020'), ('bawahan', 'terima'): F('0.025'),
      ('atasan', 'simpan'): F('0.010'), ('bawahan', 'simpan'): F('0.012'),
      ('atasan', 'ambil dan kemas'): F('0.050'), ('bawahan', 'ambil dan kemas'): F('0.060'),
      ('atasan', 'muat dan kirim'): F('0.015'), ('bawahan', 'muat dan kirim'): F('0.020'),
      ('atasan', 'retur'): F('0.20'), ('bawahan', 'retur'): F('0.25')}
RUANG_UNIT = {'atasan': F('0.02'), 'bawahan': F('0.03')}
KAP_RUANG = 260
KAPN = F('0.85')
TARIF_BORONG = {'terima': 300}
TARIF_JAM = 18000

# D. pembelian, prinsipal, persediaan
LEAD = {'atasan': [10] * 3, 'bawahan': [14] * 3}
SIKLUS = {'atasan': [7] * 3, 'bawahan': [7] * 3}
PENGAMAN_DASAR = {'atasan': [5] * 3, 'bawahan': [4] * 3}
STOK_TAMBAH = {'atasan': [3, 3, 2], 'bawahan': [2, 2, 2]}
RUSAK_TERIMA = {'atasan': F('0.010'), 'bawahan': F('0.005')}
KURANG_TERIMA = {'atasan': F('0.005'), 'bawahan': F('0.005')}
OPNAME = {'atasan': F('0.004'), 'bawahan': F('0.003')}
HAPUS = {'atasan': F('0.010'), 'bawahan': F('0.006')}
HBELI = {'atasan': [100000, 100000, 103000], 'bawahan': [155000, 155000, 155000]}
ONGKOS_MASUK = {'atasan': 1500, 'bawahan': 2000}
PORSI_TRANSFER = {'atasan': F('0.10'), 'bawahan': F('0.08')}
ONGKOS_TRANSFER = {'atasan': 4000, 'bawahan': 5000}
PORSI_PR = {('atasan', 'vendor utama'): F('0.7'), ('atasan', 'maklon'): F('0.3'),
            ('bawahan', 'vendor utama'): F('0.4'), ('bawahan', 'maklon'): F('0.6')}
RABAT = {'vendor utama': F('0.03'), 'maklon': F('0.01')}
PP_UNIT = {'atasan': [0, 1000, 0], 'bawahan': [0, 0, 1500]}
INSENTIF = {'atasan': 500, 'bawahan': 800}
KLAIM_RUSAK = {'atasan': F('0.5'), 'bawahan': F('0.4')}
TOLAK = {'vendor utama': F('0.05'), 'maklon': F('0.10')}
HARI_KLAIM = {'vendor utama': 30, 'maklon': 20}
UM_VENDOR = {'vendor utama': [60000000, 80000000, 70000000], 'maklon': [20000000, 20000000, 25000000]}
USANG = {'atasan': F('0.08'), 'bawahan': F('0.10')}
NRV = {'atasan': F('0.30'), 'bawahan': F('0.25')}
DIBIAYAI = {'atasan': F('0.5'), 'bawahan': F('0.4')}
BUNGA_STOK = F('0.11')

# E. pool
LUAS = {'atasan': 700, 'bawahan': 500}
POOL_DASAR = {'listrik': 12000000, 'air dan utilitas': 3000000, 'pemeliharaan alat': 5000000,
              'pemeliharaan bangunan': 4000000, 'keamanan dan kebersihan': 6000000, 'mutu dan opname': 3000000,
              'asuransi persediaan': 2500000}
POOL_ID = {'listrik': 'L2.E1.POOL_LISTRIK_DASAR', 'air dan utilitas': 'L2.E1.POOL_AIR_DASAR',
           'pemeliharaan alat': 'L2.E1.POOL_PEML_ALAT_DASAR', 'pemeliharaan bangunan': 'L2.E1.POOL_PEML_BANG_DASAR',
           'keamanan dan kebersihan': 'L2.E1.POOL_KEAMANAN_DASAR', 'mutu dan opname': 'L2.E1.POOL_MUTU_DASAR',
           'asuransi persediaan': 'L2.E1.POOL_ASURANSI_STOK_DASAR'}
POOL_TARIF = {'listrik': 15000, 'pemeliharaan alat': 6000}      # Rp per jam alat, harga Des 2026; air kosong
POOL_TARIF_ID = {'listrik': 'L2.E1.POOL_LISTRIK_TARIF', 'pemeliharaan alat': 'L2.E1.POOL_PEML_ALAT_TARIF'}
POOL_VAR = {'SDM tidak langsung': F('0.2'), 'listrik': F('0.6'), 'air dan utilitas': F('0.5'), 'pemeliharaan alat': F('0.4')}
POOL_BASIS = {'SDM tidak langsung': 'jam orang', 'staf gudang dan toko': 'jam orang', 'penyusutan': 'jam alat',
              'listrik': 'jam alat', 'air dan utilitas': 'jam alat', 'pemeliharaan alat': 'jam alat',
              'pemeliharaan bangunan': 'luas', 'keamanan dan kebersihan': 'luas', 'mutu dan opname': 'unit terjual',
              'asuransi persediaan': 'luas'}

# lapis umum
INFL = [F('0.004'), F('0.006'), F('0.005')]
NAIK_UPAH = [F('0.05'), 0, 0]
HC_DASAR = {'LANGSUNG': 10, 'TIDAK_LANGSUNG': 3, 'STAF_PABRIK': 4, 'JUAL': 6, 'UMUM': 6}
HC_KHUSUS = {'JUAL': sum(COUNTER[c] * SPG[c] for c in COUNTER)}      # K-18: 5 x 1,5 = 7,5
HC = {k: HC_DASAR[k] + HC_KHUSUS.get(k, 0) for k in K}
GP = {'LANGSUNG': 4000000, 'TIDAK_LANGSUNG': 4200000, 'STAF_PABRIK': 7000000, 'JUAL': 4500000, 'UMUM': 8000000}
TJ = {'LANGSUNG': 500000, 'TIDAK_LANGSUNG': 300000, 'STAF_PABRIK': 1000000, 'JUAL': 500000, 'UMUM': 2000000}
LEMBUR = {'LANGSUNG': F('0.10'), 'TIDAK_LANGSUNG': F('0.05')}
FTHR = {k: 1 for k in K}; BULAN_THR = 3
FBON = {k: 1 for k in K}; BULAN_BONUS = 12
TKES, BKES = F('0.04'), 12000000
TJHT, TJKK, TJKM = F('0.037'), F('0.0024'), F('0.003')
TJP, BJP = F('0.02'), 10000000
HBG, HBB, HAKR = 5, 10, 5
IMBAL = 4000000
PESANGON = {'2027-02': 6000000}
UKUR_ULANG = {'2027-03': 6000000}

GA = {'L1.10.SEWA_KANTOR_DASAR': 12000000, 'L1.10.KOMUNIKASI_DASAR': 2000000, 'L1.10.ATK_DASAR': 1500000,
      'L1.10.PROFESIONAL_DASAR': 10000000, 'L1.10.TI_DASAR': 4000000}
PROMOSI = 25000000
LISTING = {'konsinyasi': 5000000}
CKPN_PCT = {'konsinyasi': F('0.01'), 'online': F('0.005')}
DSO = {'toko': 2, 'konsinyasi': 30, 'online': 7}
DPO_B, DPO_L = 20, 20
UM_PELANGGAN = {'toko': [6000000, 8000000, 4000000]}
UM_PEMASOK = [12000000, 12000000, 8000000]

AS = {  # tujuan, umur, nilai sisa, tgl, harga awal, akum awal
    'rak dan alat angkut gudang': ('PABRIK', 120, 0, '2022-01', 720000000, 360000000),
    'perlengkapan toko baru': ('PABRIK', 60, 30000000, None, 0, 0),
    'kendaraan operasional lama': ('JUAL', 96, 48000000, '2023-01', 240000000, 96000000),
    'peralatan kantor': ('UMUM', 36, 0, '2025-07', 36000000, 18000000)}
CAPEX = {('perlengkapan toko baru', '2027-01'): 100000000, ('perlengkapan toko baru', '2027-02'): 250000000}
SIAP = {'perlengkapan toko baru': '2027-02'}
LEPAS = {'kendaraan operasional lama': '2027-03'}
HASIL = {('kendaraan operasional lama', '2027-03'): 150000000}

SEWA_TUJUAN, SEWA_MULAI, SEWA_MASA, SEWA_BAYAR, SEWA_DISK = 'JUAL', '2027-02', 24, 12000000, F('0.12')
PREPAID_BAYAR = {'2027-01': 12000000}; MASA_MANFAAT = 12
PROVISI_BEBAN = {'2027-01': 2000000, '2027-02': 2000000, '2027-03': 2000000}
PROVISI_PAKAI = {'2027-03': 3000000}

BUNGA = {'kredit investasi': F('0.12'), 'rekening koran': F('0.15')}
ANGSURAN = 10000000
PLAFON = 500000000
KAS_MIN = 300000000

TPPN, PKENA, PMASUK = F('0.11'), {'toko': F(1), 'konsinyasi': F(1), 'online': F('0.9')}, F('0.9')
TPPH, KOREKSI, PPH25 = F('0.22'), 2000000, 20000000
PT_SALDO = [10000000, 12000000, 9000000]
LAIN_LAIN = {'2027-02': 1000000}
PDPT_BUNGA = 300000
DIVIDEN = {'2027-03': 150000000}

# saldo awal 31 Des 2026
O = dict(
    kas=300000000,
    piutang={'toko': 40000000, 'konsinyasi': 480000000, 'online': 60000000},
    ckpn={'toko': 0, 'konsinyasi': 4800000, 'online': 300000},
    stok={'atasan': 5200, 'bawahan': 3500},
    hrg={'atasan': 101000, 'bawahan': 156500},
    penyisihan={'atasan': 12000000, 'bawahan': 13000000},
    piut_pr={'vendor utama': 30000000, 'maklon': 8000000},
    um_pr={'vendor utama': 50000000, 'maklon': 20000000},
    pembiayaan=480000000,
    um_pelanggan={'toko': 5000000, 'konsinyasi': 0, 'online': 0},
    um_pemasok=10000000,
    pinjaman={'kredit investasi': 300000000, 'rekening koran': 100000000},
    prepaid=6000000, akrual=9000000, utang_bahan=900000000, utang_lain=150000000,
    gaji={'LANGSUNG': 12000000, 'TIDAK_LANGSUNG': 2200000, 'STAF_PABRIK': 5000000, 'JUAL': 10500000, 'UMUM': 8000000},
    bpjs={'LANGSUNG': 1500000, 'TIDAK_LANGSUNG': 450000, 'STAF_PABRIK': 1000000, 'JUAL': 2100000, 'UMUM': 1500000},
    imbalan=100000000, provisi=5000000, ppn=60000000, pph=0, pt=10000000, modal=200000000, akum_oci=0)
O['thr'] = {k: F(HC[k] * (GP[k] + TJ[k]) * FTHR[k] * 9, 12) for k in K}   # akrual Apr-Des 2026, upah lama
O['bonus'] = {k: 0 for k in K}
O['dagang'] = {p: O['stok'][p] * O['hrg'][p] for p in P}

# ------------------------------------------------------------------ util
def ti(t): return T.index(t)
def fmt(x, d=2):
    x = F(x)
    s = f"{float(x):,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())
def nxt_i(i): return i + 1 if i < len(T) - 1 else i      # K-03
def mi(ym):
    y, m = ym.split('-'); return int(y) * 12 + int(m) - 1

# ------------------------------------------------------------------ indeks (K-07)
IINF, IUPAH = {}, {}
a, b = F(1), F(1)
for i, t in enumerate(T):
    a *= (1 + INFL[i]); b *= (1 + NAIK_UPAH[i]); IINF[t] = a; IUPAH[t] = b

# ------------------------------------------------------------------ penjualan (K-10..K-14)
REV = {t: {} for t in T}
for i, t in enumerate(T):
    for p in P:
        for c in C:
            minta = F(MINTA[(p, c)][i]); v = minta * TEPAT[(p, c)]            # skenario volume kosong
            h = F(HDAFTAR[(p, c)])
            kot = v * h
            dpct = MARKDOWN.get((p, c), 0) + MARGIN_DS.get(c, 0)              # K-11: dijumlahkan
            pot = kot * dpct
            promo = (kot - pot) * PROMO.get((p, c), 0)                        # K-12
            ret = (kot - pot - promo) * RETUR.get((p, c), 0)                  # K-13
            REV[t][(p, c)] = dict(minta=minta, v=v, h=h, kot=kot, dpct=dpct, pot=pot, promo=promo, ret=ret,
                                  neto=kot - pot - promo - ret, uret=v * RETUR.get((p, c), 0))
JUAL = {t: {p: sum(REV[t][(p, c)]['v'] for c in C) for p in P} for t in T}        # unit terjual per produk
KIRIMU = {t: {c: sum(REV[t][(p, c)]['v'] for p in P) for c in C} for t in T}      # unit terkirim per kanal
URET = {t: {p: sum(REV[t][(p, c)]['uret'] for c in C) for p in P} for t in T}     # unit retur per produk
NETO_C = {t: {c: sum(REV[t][(p, c)]['neto'] for p in P) for c in C} for t in T}

# ------------------------------------------------------------------ biaya saluran, khusus, pengiriman (K-15, K-15a)
SHIP = {t: {} for t in T}
for t in T:
    for c in C:
        u = KIRIMU[t][c]; ps = PORSI_SENDIRI.get(c, F(0))
        titik = u / UKURAN_DROP[c]
        trip_a = titik * ps / DROP_TRIP[c]
        trip_b = u * ps / KAP_MUAT[c]
        trip = max(trip_a, trip_b)
        km = trip * KM_TRIP.get(c, 0)
        bbm = km * LITER_KM.get(c, 0) * HARGA_BBM * IINF[t]
        rawat = km * PERAWATAN_KM.get(c, 0) * IINF[t]
        tol = trip * TOL_TRIP.get(c, 0)
        jasa = u * (1 - ps) * TARIF_ANGKUT.get(c, 0)
        saluran = NETO_C[t][c] * KOMISI_MP.get(c, 0)
        khusus = u * SUBSIDI.get(c, 0)
        SHIP[t][c] = dict(u=u, ps=ps, titik=titik, trip_a=trip_a, trip_b=trip_b, trip=trip, km=km, bbm=bbm, rawat=rawat,
                          tol=tol, jasa=jasa, kirim=bbm + rawat + tol + jasa, saluran=saluran, khusus=khusus)

# ------------------------------------------------------------------ pembelian dan persediaan (K-24..K-28d)
INV = {t: {} for t in T}
for p in P:
    su, sv, pen0 = F(O['stok'][p]), F(O['dagang'][p]), F(O['penyisihan'][p])
    for i, t in enumerate(T):
        jual = JUAL[t][p]; jual_n = JUAL[T[nxt_i(i)]][p]
        uret = URET[t][p]; layak = uret * LAYAK[p]; rusak = uret - layak
        susut = su * OPNAME[p]; hapus = su * HAPUS[p]
        pengaman = PENGAMAN_DASAR[p][i] + STOK_TAMBAH[p][i]
        hari = LEAD[p][i] + SIKLUS[p][i] + pengaman
        target = jual_n * hari / DAYS[t]
        butuh = max(F(0), jual - layak + hapus + susut + target - su)
        sel_terima = RUSAK_TERIMA[p] + KURANG_TERIMA[p]
        ft = (1 - sel_terima) * (1 - 0)
        beli = butuh / ft
        masuk = beli * ft
        klaim_u = beli * sel_terima
        akhir = su + masuk - jual + layak - susut - hapus
        transfer = PORSI_TRANSFER[p] * ONGKOS_TRANSFER[p]
        hp = F(HBELI[p][i]) + ONGKOS_MASUK[p] + transfer                    # K-26
        beli_rp = beli * hp
        rabat_pct = sum(PORSI_PR[(p, r)] * RABAT[r] for r in RR)
        rabat = beli_rp * rabat_pct
        klaim_rp = klaim_u * hp
        komp = su * PP_UNIT[p][i]
        avg = (sv + beli_rp - klaim_rp - rabat - komp) / (su + masuk)        # K-28
        hpp = (jual - uret) * avg
        b_rusak = rusak * avg; b_susut = susut * avg; b_hapus = hapus * avg
        ev = sv + beli_rp - klaim_rp - rabat - komp - hpp - b_rusak - b_susut - b_hapus
        pen = ev * USANG[p] * NRV[p]                                         # K-28a
        insentif = jual * INSENTIF[p]                                        # K-28b
        klaim_rusak = b_rusak * KLAIM_RUSAK[p]
        INV[t][p] = dict(su=su, sv=sv, jual=jual, jual_n=jual_n, uret=uret, layak=layak, rusak=rusak, susut=susut, hapus=hapus,
                         pengaman=pengaman, hari=hari, target=target, butuh=butuh, sel_terima=sel_terima, ft=ft, beli=beli,
                         masuk=masuk, klaim_u=klaim_u, akhir=akhir, transfer=transfer, hp=hp, beli_rp=beli_rp,
                         rabat_pct=rabat_pct, rabat=rabat, klaim_rp=klaim_rp, komp=komp, avg=avg, hpp=hpp, b_rusak=b_rusak,
                         b_susut=b_susut, b_hapus=b_hapus, ev=ev, pen0=pen0, pen=pen, insentif=insentif,
                         klaim_rusak=klaim_rusak, biaya=ev * DIBIAYAI[p], ruang=akhir * RUANG_UNIT[p])
        su, sv, pen0 = akhir, ev, pen

# prinsipal (K-28c), pembiayaan (K-28d)
PRN = {t: {} for t in T}
piut_pr = {r: F(O['piut_pr'][r]) for r in RR}; um_pr = {r: F(O['um_pr'][r]) for r in RR}
FIN = {}
pemb = F(O['pembiayaan'])
for i, t in enumerate(T):
    for r in RR:
        bagi = sum((INV[t][p]['klaim_rp'] + INV[t][p]['klaim_rusak'] + INV[t][p]['insentif'] + INV[t][p]['komp']) * PORSI_PR[(p, r)]
                   for p in P)
        beli_r = sum(INV[t][p]['beli_rp'] * PORSI_PR[(p, r)] for p in P)
        rab = beli_r * RABAT[r]
        terhitung = bagi + rab
        tolak = terhitung * TOLAK[r]
        piut = (terhitung - tolak) * HARI_KLAIM[r] / DAYS[t]
        PRN[t][r] = dict(bagi=bagi, beli_r=beli_r, rab=rab, terhitung=terhitung, tolak=tolak, piut0=piut_pr[r], piut=piut,
                         um0=um_pr[r], um=F(UM_VENDOR[r][i]), terima_kas=terhitung - tolak - (piut - piut_pr[r]))
        piut_pr[r] = piut; um_pr[r] = F(UM_VENDOR[r][i])
    saldo = sum(INV[t][p]['biaya'] for p in P)
    FIN[t] = dict(awal=pemb, saldo=saldo, bunga=pemb * BUNGA_STOK / 12)
    pemb = saldo

# ------------------------------------------------------------------ kapasitas (K-20..K-23, K-31)
CAP = {t: {} for t in T}
for t in T:
    hk = DAYS[t] - LIBUR[t]
    avail = {s: hk * SHIFT[s] * JAMSHIFT[s] * LINI[s] * (1 - HENTI.get(s, 0)) for s in S}
    kapu = {s: avail[s] * KAP_JAM[s] for s in S}
    ua = {(p, s): INV[t][p]['beli'] * BOBOT_MASUK.get(s, 0) + JUAL[t][p] * BOBOT_KELUAR.get(s, 0) + URET[t][p] * BOBOT_RETUR.get(s, 0)
          for p in P for s in S}
    ua_s = {s: sum(ua[(p, s)] for p in P) for s in S}
    jm_s = {s: sum(ua[(p, s)] * JM.get((p, s), 0) for p in P) for s in S}
    jo_s = {s: sum(ua[(p, s)] * JO.get((p, s), 0) for p in P) for s in S}
    jm_p = {p: sum(ua[(p, s)] * JM.get((p, s), 0) for s in S) for p in P}
    jo_p = {p: sum(ua[(p, s)] * JO.get((p, s), 0) for s in S) for p in P}
    opr = {s: ORANG_LINI[s] * LINI[s] * SHIFT[s] for s in S}
    jo_av = {s: opr[s] * JAMSHIFT[s] * hk for s in S}
    r1 = {s: jm_s[s] / avail[s] for s in S}; r2 = {s: ua_s[s] / kapu[s] for s in S}; r3 = {s: jo_s[s] / jo_av[s] for s in S}
    util = {s: max(r1[s], r2[s], r3[s]) for s in S}
    umax = max(util.values())
    ruang = sum(INV[t][p]['ruang'] for p in P)
    util_ruang = ruang / KAP_RUANG
    acuan = max(umax, util_ruang)
    fs = min(F(1), acuan / KAPN)
    CAP[t] = dict(hk=hk, avail=avail, kapu=kapu, ua=ua, ua_s=ua_s, jm_s=jm_s, jo_s=jo_s, jm_p=jm_p, jo_p=jo_p, opr=opr, jo_av=jo_av,
                  r1=r1, r2=r2, r3=r3, util=util, umax=umax, ruang=ruang, util_ruang=util_ruang, acuan=acuan, fs=fs,
                  jm_tot=sum(jm_p.values()), jo_tot=sum(jo_p.values()))

# ------------------------------------------------------------------ aset tetap, sewa, prepaid (K-60..K-65)
FA = {t: {} for t in T}
for a_ in A:
    tuj, umur, sisa, tgl, h0, ak0 = AS[a_]
    harga, akum, adp = F(h0), F(ak0), F(0)
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=F(CAPEX.get((a_, t), 0)), peny=F(0),
                 lepas_h=F(0), lepas_ak=F(0), hasil=F(HASIL.get((a_, t), 0)), laba=F(0), pindah=F(0))
        adp += d['capex']
        if SIAP.get(a_) == t:
            d['pindah'] = adp; harga += adp; adp = F(0)
        if LEPAS.get(a_) == t:
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum)
            harga, akum = F(0), F(0)
        else:
            start = tgl if tgl else SIAP.get(a_)
            if harga > 0 and start and mi(t) >= mi(start) and mi(t) < mi(start) + umur:
                d['peny'] = (harga - sisa) / umur
                akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=tuj)
        FA[t][a_] = d
rs = SEWA_DISK / 12
PV = SEWA_BAYAR * (1 - (1 + rs) ** (-SEWA_MASA)) / rs * (1 + rs)
LS = {}
liab, rou = F(0), F(0)
for t in T:
    d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0))
    if mi(t) >= mi(SEWA_MULAI) and mi(t) < mi(SEWA_MULAI) + SEWA_MASA:
        if t == SEWA_MULAI:
            d['tambah'] = PV; liab += PV; rou += PV
        else:
            d['bunga'] = liab * rs; liab += d['bunga']
        d['bayar'] = F(SEWA_BAYAR); liab -= d['bayar']
        d['peny'] = PV / SEWA_MASA; rou -= d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
    LS[t] = d
PP = {}
pre = F(O['prepaid'])
for i, t in enumerate(T):
    amort = F(O['prepaid'], MASA_MANFAAT) if i < MASA_MANFAAT else F(0)
    for tb, v in PREPAID_BAYAR.items():
        if mi(t) >= mi(tb) and mi(t) < mi(tb) + MASA_MANFAAT:
            amort += F(v, MASA_MANFAAT)
    bayar = F(PREPAID_BAYAR.get(t, 0))
    PP[t] = dict(awal=pre, bayar=bayar, amort=amort, akhir=pre + bayar - amort)
    pre = PP[t]['akhir']
def peny_tuj(t, tuj):
    return sum(FA[t][a_]['peny'] for a_ in A if AS[a_][0] == tuj) + (LS[t]['peny'] if SEWA_TUJUAN == tuj else 0)

# ------------------------------------------------------------------ SDM (K-50..K-58)
SD = {t: {} for t in T}
thr_b = {k: F(O['thr'][k]) for k in K}; bon_b = {k: F(O['bonus'][k]) for k in K}
for i, t in enumerate(T):
    nmon = int(t[-2:])
    for k in K:
        dasar = (GP[k] + TJ[k]) * IUPAH[t]
        gaji = HC[k] * dasar * (1 + LEMBUR.get(k, 0))
        harian = borong = F(0)
        if k == 'LANGSUNG':   # K-52
            harian = sum(CAP[t]['jo_s'][s] for s in S if BASIS[s] == 'JAM') * TARIF_JAM * IUPAH[t]
            borong = sum(CAP[t]['ua_s'][s] * TARIF_BORONG.get(s, 0) for s in S if BASIS[s] == 'BORONG') * IUPAH[t]
        upah_hb = harian + borong
        thr = HC[k] * dasar * FTHR[k] / 12
        bon = HC[k] * dasar * FBON[k] / 12
        kes = HC[k] * min(dasar, BKES) * TKES
        jht = HC[k] * dasar * TJHT; jkk = HC[k] * dasar * TJKK; jkm = HC[k] * dasar * TJKM
        jp = HC[k] * min(dasar, BJP) * TJP
        bpjs = kes + jht + jkk + jkm + jp
        thr_aw = thr_b[k]
        thr_bayar = thr_aw + thr if nmon == BULAN_THR else F(0)
        thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]
        bon_bayar = bon_aw + bon if nmon == BULAN_BONUS else F(0)
        bon_b[k] = bon_aw + bon - bon_bayar
        tot = gaji + upah_hb + thr + bon + bpjs
        ug = (gaji + upah_hb) * HBG / DAYS[t]
        ub = bpjs * HBB / DAYS[t]
        SD[t][k] = dict(hc=F(HC[k]), dasar=dasar, gaji=gaji, harian=harian, borong=borong, upah_hb=upah_hb, thr=thr, bon=bon,
                        kes=kes, jht=jht, jkk=jkk, jkm=jkm, jp=jp, bpjs=bpjs, tot=tot, ug=ug, ub=ub, thr_aw=thr_aw,
                        thr_bayar=thr_bayar, thr_ak=thr_b[k], bon_ak=bon_b[k], bon_bayar=bon_bayar)

# ------------------------------------------------------------------ pool, alokasi, upah layan (K-29..K-34)
CO = {t: {} for t in T}
for t in T:
    I = IINF[t]; cap = CAP[t]
    pool = {'SDM tidak langsung': SD[t]['TIDAK_LANGSUNG']['tot'], 'staf gudang dan toko': SD[t]['STAF_PABRIK']['tot'],
            'penyusutan': peny_tuj(t, 'PABRIK')}
    for g_, v in POOL_DASAR.items(): pool[g_] = v * I
    gerak = {g_: POOL_TARIF.get(g_, 0) * cap['jm_tot'] * I for g_ in ('listrik', 'air dan utilitas', 'pemeliharaan alat')}
    gerak_tot = sum(gerak.values())
    ovh_gerak = {p: (gerak_tot * cap['jm_p'][p] / cap['jm_tot'] if cap['jm_tot'] else F(0)) for p in P}
    bas = {'jam orang': cap['jo_p'], 'jam alat': cap['jm_p'], 'luas': {p: F(LUAS[p]) for p in P}, 'unit terjual': JUAL[t]}
    var = {g_: pool[g_] * POOL_VAR.get(g_, 0) for g_ in G}
    tet = {g_: pool[g_] - var[g_] for g_ in G}
    serap = {g_: tet[g_] * cap['fs'] for g_ in G}
    idle = sum(tet[g_] - serap[g_] for g_ in G)
    alok = {p: {g_: (var[g_] + serap[g_]) * bas[POOL_BASIS[g_]][p] / sum(bas[POOL_BASIS[g_]].values()) for g_ in G} for p in P}
    Lg = SD[t]['LANGSUNG']
    for p in P:
        upah = Lg['tot'] * cap['jo_p'][p] / cap['jo_tot']
        ovh_alok = sum(alok[p].values())
        ovh = ovh_alok + ovh_gerak[p]
        CO[t][p] = dict(upah=upah, alok=alok[p], ovh_alok=ovh_alok, ovh_gerak=ovh_gerak[p], ovh=ovh, layan=upah + ovh)
    CO[t]['_'] = dict(pool=pool, gerak=gerak, gerak_tot=gerak_tot, var=var, tet=tet, serap=serap, idle=idle, bas=bas)

# ------------------------------------------------------------------ laporan
R = {}
st = dict(kas=F(O['kas']), piut={c: F(O['piutang'][c]) for c in C}, ckpn={c: F(O['ckpn'][c]) for c in C},
          akr=F(O['akrual']), ub=F(O['utang_bahan']), ul=F(O['utang_lain']), imb=F(O['imbalan']), ppn=F(O['ppn']),
          pph=F(O['pph']), ki=F(O['pinjaman']['kredit investasi']), rk=F(O['pinjaman']['rekening koran']),
          modal=F(O['modal']), ug={k: F(O['gaji'][k]) for k in K}, ubp={k: F(O['bpjs'][k]) for k in K},
          lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0), prov=F(O['provisi']), pt=F(O['pt']), oci=F(O['akum_oci']),
          ump={c: F(O['um_pelanggan'][c]) for c in C}, umpk=F(O['um_pemasok']))

def bs_open():
    piut = sum(O['piutang'].values()); ck = sum(O['ckpn'].values())
    pers = sum(O['dagang'].values()) - sum(O['penyisihan'].values())
    lain_e = sum(O['piut_pr'].values()) + sum(O['um_pr'].values())
    mka = piut - ck + pers + lain_e + O['um_pemasok'] + O['prepaid'] + max(0, -O['ppn']) + max(0, -O['pph'])
    mkl = (O['utang_bahan'] + O['utang_lain'] + sum(O['um_pelanggan'].values()) + O['akrual'] + sum(O['thr'].values())
           + sum(O['gaji'].values()) + sum(O['bpjs'].values()) + sum(O['bonus'].values()) + O['imbalan']
           + max(0, O['pph']) + max(0, O['ppn']) + O['provisi'] + O['pembiayaan'])
    fa = sum(AS[a_][4] - AS[a_][5] for a_ in A)
    aset = O['kas'] + mka + fa + max(0, O['pt'])
    liab = mkl + sum(O['pinjaman'].values()) + max(0, -O['pt'])
    return dict(mka=F(mka), mkl=F(mkl), aset=F(aset), liab=F(liab), pers=F(pers), fa=F(fa))
OPEN = bs_open()
O['saldo_laba'] = OPEN['aset'] - OPEN['liab'] - O['modal'] - O['akum_oci']
st['sl'] = O['saldo_laba']
prev = dict(mka=OPEN['mka'], mkl=OPEN['mkl'])

for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]
    rev = REV[t]; neto_c = NETO_C[t]
    pend = sum(neto_c.values())                                              # K-16
    # beban pokok (K-37)
    hpp_b = sum(INV[t][p]['hpp'] for p in P); layan = sum(CO[t][p]['layan'] for p in P); idle = CO[t]['_']['idle']
    rusak = sum(INV[t][p]['b_rusak'] for p in P); susut = sum(INV[t][p]['b_susut'] for p in P)
    hapus = sum(INV[t][p]['b_hapus'] for p in P)
    pen_akhir = sum(INV[t][p]['pen'] for p in P); pen_awal = sum(INV[t][p]['pen0'] for p in P)
    b_nrv = pen_akhir - pen_awal
    tolak = sum(PRN[t][r]['tolak'] for r in RR)
    insentif = sum(INV[t][p]['insentif'] for p in P); klaim_rusak = sum(INV[t][p]['klaim_rusak'] for p in P)
    hpp = hpp_b + layan + idle + rusak + susut + hapus + b_nrv + tolak - insentif - klaim_rusak
    # beban penjualan (K-40..K-44)
    promosi = PROMOSI * I
    listing = sum(LISTING.get(c, 0) for c in C)
    kirim_e = sum(SHIP[t][c]['kirim'] for c in C); saluran = sum(SHIP[t][c]['saluran'] for c in C)
    khusus = sum(SHIP[t][c]['khusus'] for c in C)
    jual_engine = kirim_e + saluran + khusus
    piut = {c: neto_c[c] * (1 + PKENA[c] * TPPN) * DSO[c] / D for c in C}
    ckpn = {c: piut[c] * CKPN_PCT.get(c, 0) for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = peny_tuj(t, 'JUAL')
    bj = promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + jual_engine
    # beban umum (K-45)
    ga = {k_: v * I for k_, v in GA.items()}
    ga_tot = sum(ga.values())
    peny_umum = peny_tuj(t, 'UMUM')
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + IMBAL + PP[t]['amort']
    # lain-lain, keuangan (K-100)
    laba_lepas = sum(FA[t][a_]['laba'] for a_ in A)
    prov_b = F(PROVISI_BEBAN.get(t, 0)); prov_p = F(PROVISI_PAKAI.get(t, 0))
    lain = laba_lepas + LAIN_LAIN.get(t, 0) - prov_b
    ebit = pend - hpp - bj - bu + lain
    peny_tot = sum(FA[t][a_]['peny'] for a_ in A) + LS[t]['peny']
    bunga_ki = st['ki'] * BUNGA['kredit investasi'] / 12
    bunga_rk = st['rk'] * BUNGA['rekening koran'] / 12
    bunga_stok = FIN[t]['bunga']
    keu = bunga_ki + bunga_rk + LS[t]['bunga'] + bunga_stok - PDPT_BUNGA
    lsp = ebit - keu
    # pajak (K-83..K-87)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += KOREKSI
    pkp = st['lsp_ytd'] + st['kor_ytd']
    pph_ytd = max(F(0), pkp) * TPPH
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    pt = F(PT_SALDO[i]); b_pt = st['pt'] - pt
    lb = lsp - pph - b_pt
    ukur = F(UKUR_ULANG.get(t, 0)); oci = -ukur
    # PPN (K-80..K-82)
    ppn_k = sum(neto_c[c] * PKENA[c] for c in C) * TPPN
    beli_b = sum(INV[t][p]['beli_rp'] for p in P)
    pool_tunai = sum(CO[t]['_']['pool'][g_] for g_ in POOL_DASAR) + CO[t]['_']['gerak_tot']
    dasar_lain = ga_tot + pool_tunai + promosi + listing + jual_engine
    capex = sum(FA[t][a_]['capex'] for a_ in A)
    ppn_m = (beli_b + dasar_lain + capex) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph_akhir = st['pph'] + pph - PPH25
    # modal kerja (K-90..K-96)
    ub = beli_b * (1 + TPPN * PMASUK) * DPO_B / D
    ul = dasar_lain * (1 + TPPN * PMASUK) * DPO_L / D
    akr = (ga_tot + pool_tunai) * HAKR / D
    imb = st['imb'] + IMBAL - PESANGON.get(t, 0) + ukur
    prov = st['prov'] + prov_b - prov_p
    pers_bruto = sum(INV[t][p]['ev'] for p in P)
    pers = pers_bruto - pen_akhir
    piut_pr = sum(PRN[t][r]['piut'] for r in RR); um_pr = sum(PRN[t][r]['um'] for r in RR)
    ump = {c: F(UM_PELANGGAN.get(c, [0, 0, 0])[i]) for c in C}; umpk = F(UM_PEMASOK[i])
    pemb = FIN[t]['saldo']
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    mka = (sum(piut.values()) - sum(ckpn.values()) + pers + piut_pr + um_pr + umpk + PP[t]['akhir']
           + max(F(0), -ppn_akhir) + max(F(0), -pph_akhir))
    mkl = (ub + ul + sum(ump.values()) + akr + thr + ug + ubp + bon + imb + max(F(0), pph_akhir) + max(F(0), ppn_akhir)
           + prov + pemb)
    # arus kas (K-103)
    op = lb + peny_tot + b_pt - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl']) - ukur
    hasil = sum(FA[t][a_]['hasil'] for a_ in A)
    inv = hasil - capex
    fin0 = 0 - ANGSURAN - LS[t]['pokok'] - DIVIDEN.get(t, 0)
    kas_pre = st['kas'] + op + inv + fin0
    if kas_pre < KAS_MIN:
        rv = min(KAS_MIN - kas_pre, PLAFON - st['rk'])
    else:
        rv = -min(kas_pre - KAS_MIN, st['rk'])
    fin = fin0 + rv
    kas = kas_pre + rv
    # kas metode langsung (pemeriksaan terpisah)
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['upah_hb'] - (SD[t][k]['ug'] - st['ug'][k]) +
                  SD[t][k]['bpjs'] - (SD[t][k]['ub'] - st['ubp'][k]) + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    f_ = 1 + TPPN * PMASUK
    masuk = (sum(neto_c[c] * (1 + PKENA[c] * TPPN) for c in C) - (sum(piut.values()) - sum(st['piut'].values()))
             + (sum(ump.values()) - sum(st['ump'].values()))
             + sum(PRN[t][r]['terima_kas'] for r in RR) + (pemb - FIN[t]['awal'])
             + hasil + PDPT_BUNGA + LAIN_LAIN.get(t, 0) + max(F(0), rv))
    keluar = (beli_b * f_ - (ub - st['ub']) + dasar_lain * f_ - (ul - st['ul']) - (akr - st['akr'])
              + sum(PRN[t][r]['um'] - PRN[t][r]['um0'] for r in RR) + (umpk - st['umpk'])
              + sdm_kas + PESANGON.get(t, 0) + prov_p + PP[t]['bayar'] + capex * f_ + LS[t]['bayar']
              + bunga_ki + bunga_rk + bunga_stok + ANGSURAN + setor + PPH25 + DIVIDEN.get(t, 0) + max(F(0), -rv))
    kas_langsung = st['kas'] + masuk - keluar
    # neraca (K-102)
    fa_h = sum(FA[t][a_]['h'] for a_ in A); fa_ak = sum(FA[t][a_]['ak'] for a_ in A); adp = sum(FA[t][a_]['adp'] for a_ in A)
    ki = st['ki'] - ANGSURAN; rk = st['rk'] + rv
    sl = st['sl'] + lb - DIVIDEN.get(t, 0)
    akum_oci = st['oci'] + oci
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + max(F(0), pt)
    liab = mkl + ki + rk + LS[t]['liab'] + max(F(0), -pt)
    ek = st['modal'] + sl + akum_oci
    R[t] = dict(rev=rev, neto_c=neto_c, pend=pend, hpp_b=hpp_b, layan=layan, idle=idle, rusak=rusak, susut=susut, hapus=hapus,
                pen_akhir=pen_akhir, pen_awal=pen_awal, b_nrv=b_nrv, tolak=tolak, insentif=insentif, klaim_rusak=klaim_rusak,
                hpp=hpp, promosi=promosi, listing=listing, kirim_e=kirim_e, saluran=saluran, khusus=khusus,
                jual_engine=jual_engine, piut=piut, ckpn=ckpn, ckpn0=sum(st['ckpn'].values()),
                piut0=sum(st['piut'].values()), bck=bck, peny_jual=peny_jual, bj=bj, ga=ga, ga_tot=ga_tot,
                peny_umum=peny_umum, bu=bu, laba_lepas=laba_lepas, prov_b=prov_b, prov_p=prov_p, prov=prov, prov0=st['prov'],
                lain=lain, ebit=ebit, peny_tot=peny_tot, ebitda=ebit + peny_tot, bunga_ki=bunga_ki, bunga_rk=bunga_rk,
                bunga_stok=bunga_stok, keu=keu, lsp=lsp, pkp=pkp, pph_ytd=pph_ytd, pph=pph, pt=pt, pt0=st['pt'], b_pt=b_pt,
                lb=lb, ukur=ukur, oci=oci, akum_oci=akum_oci, ppn_k=ppn_k, beli_b=beli_b, pool_tunai=pool_tunai,
                dasar_lain=dasar_lain, capex=capex, ppn_m=ppn_m, setor=setor, ppn_awal=st['ppn'], ppn_akhir=ppn_akhir,
                pph_awal=st['pph'], pph_akhir=pph_akhir, ub=ub, ul=ul, akr=akr, imb=imb, imb0=st['imb'],
                pers_bruto=pers_bruto, pers=pers, piut_pr=piut_pr, um_pr=um_pr, ump=ump, umpk=umpk, pemb=pemb,
                thr=thr, bon=bon, ug=ug, ubp=ubp, mka=mka, mkl=mkl, mka0=prev['mka'], mkl0=prev['mkl'], op=op, hasil=hasil,
                inv=inv, fin0=fin0, kas_pre=kas_pre, rv=rv, fin=fin, kas0=st['kas'], kas=kas, kas_langsung=kas_langsung,
                masuk=masuk, keluar=keluar, fa_h=fa_h, fa_ak=fa_ak, adp=adp, ki=ki, rk=rk, sl=sl, sl0=st['sl'], aset=aset,
                liab=liab, ek=ek, rou=LS[t]['rou'], liab_sewa=LS[t]['liab'], prepaid=PP[t]['akhir'], ki0=st['ki'],
                rk0=st['rk'], sdm_kas=sdm_kas)
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, ki=ki, rk=rk, sl=sl,
              ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K}, prov=prov, pt=pt, oci=akum_oci,
              ump=ump, umpk=umpk)
    prev = dict(mka=mka, mkl=mkl)

# ------------------------------------------------------------------ pemeriksaan sendiri
def periksa():
    out = []
    for t in T:
        x = R[t]
        out.append((t, 'aset - liab - ekuitas', x['aset'] - x['liab'] - x['ek']))
        out.append((t, 'kas tidak langsung - kas langsung', x['kas'] - x['kas_langsung']))
        out.append((t, 'kas awal + arus kas bersih - kas akhir', x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']))
        for p in P:
            v = INV[t][p]
            out.append((t, f'mutasi unit {p}', v['su'] + v['masuk'] - v['jual'] + v['layak'] - v['susut'] - v['hapus'] - v['akhir']))
            out.append((t, f'unit dibeli = layak + diklaim {p}', v['beli'] - v['masuk'] - v['klaim_u']))
            out.append((t, f'saldo Rp = stok akhir x biaya rata-rata {p}', v['ev'] - v['akhir'] * v['avg']))
            out.append((t, f'target stok tercapai {p}', v['akhir'] - v['target']))
            assert v['butuh'] > 0, (t, p)
        out.append((t, 'rabat per produk - rabat per prinsipal',
                    sum(INV[t][p]['rabat'] for p in P) - sum(PRN[t][r]['rab'] for r in RR)))
        out.append((t, 'klaim terhitung - komponen',
                    sum(PRN[t][r]['terhitung'] for r in RR) - sum(INV[t][p][k_] for p in P
                        for k_ in ('klaim_rp', 'klaim_rusak', 'insentif', 'komp', 'rabat'))))
        c_ = CO[t]['_']
        out.append((t, 'pool dasar - (alokasi + menganggur)',
                    sum(c_['pool'].values()) - sum(CO[t][p]['ovh_alok'] for p in P) - c_['idle']))
        out.append((t, 'gerak - alokasi gerak', c_['gerak_tot'] - sum(CO[t][p]['ovh_gerak'] for p in P)))
        out.append((t, 'SDM langsung - upah produk', SD[t]['LANGSUNG']['tot'] - sum(CO[t][p]['upah'] for p in P)))
    return out

if __name__ == '__main__':
    for t in T:
        x = R[t]; cap = CAP[t]
        print('==', t, 'IINF', float(IINF[t]), 'hk', cap['hk'])
        for p in P:
            v = INV[t][p]
            print('  ', p, 'jual', float(v['jual']), 'retur', float(v['uret']), 'target', round(float(v['target']), 1), 'beli', round(float(v['beli']), 1),
                  'akhir', round(float(v['akhir']), 1), 'hp', float(v['hp']), 'avg', round(float(v['avg']), 2), 'ev', rnd(v['ev']))
        print(' r1', {s: round(float(v), 3) for s, v in cap['r1'].items()})
        print(' r2', {s: round(float(v), 3) for s, v in cap['r2'].items()})
        print(' r3', {s: round(float(v), 3) for s, v in cap['r3'].items()})
        print(' umax', round(float(cap['umax']), 4), 'ruang', round(float(cap['util_ruang']), 4), 'fs', round(float(cap['fs']), 4),
              'jm', round(float(cap['jm_tot']), 1), 'jo', round(float(cap['jo_tot']), 1))
        for c in C:
            s_ = SHIP[t][c]
            print('  ', c, 'unit', float(s_['u']), 'trip a/b', round(float(s_['trip_a']), 3), round(float(s_['trip_b']), 3),
                  'kirim', rnd(s_['kirim']), 'saluran', rnd(s_['saluran']), 'khusus', rnd(s_['khusus']), 'neto', rnd(x['neto_c'][c]))
        for r in RR:
            q = PRN[t][r]; print('  ', r, 'terhitung', rnd(q['terhitung']), 'tolak', rnd(q['tolak']), 'piut', rnd(q['piut']))
        print(' SDM', {k: rnd(SD[t][k]['tot']) for k in K}, 'harian', rnd(SD[t]['LANGSUNG']['harian']), 'borong', rnd(SD[t]['LANGSUNG']['borong']))
        print(' pend', rnd(x['pend']), 'hpp', rnd(x['hpp']), '(barang', rnd(x['hpp_b']), 'layan', rnd(x['layan']), 'idle', rnd(x['idle']),
              'nrv', rnd(x['b_nrv']), ') bj', rnd(x['bj']), 'bu', rnd(x['bu']), 'ebit', rnd(x['ebit']), 'keu', rnd(x['keu']), 'lb', rnd(x['lb']))
        print(' kas', rnd(x['kas']), 'op', rnd(x['op']), 'kas_pre', rnd(x['kas_pre']), 'rv', rnd(x['rv']), 'rk', rnd(x['rk']), 'ppn', rnd(x['ppn_akhir']),
              'piut', rnd(sum(x['piut'].values())), 'ub', rnd(x['ub']), 'ul', rnd(x['ul']), 'akr', rnd(x['akr']), 'pemb', rnd(x['pemb']),
              'aset', rnd(x['aset']))
    print('saldo laba awal', O['saldo_laba'], 'aset awal', OPEN['aset'])
    bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
    print('periksa: selisih tidak nol =', bad)
