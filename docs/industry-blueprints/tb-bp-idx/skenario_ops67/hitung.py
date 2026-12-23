# Hitung tangan KUNCI OPS-67 (penyusun skenario), langsung dari KEBIJAKAN.md OPS-67.
# Tidak membaca registry/mesin. Presisi penuh (Fraction); pembulatan hanya saat menulis kunci.
# Lapis umum (SDM, aset, sewa, pendanaan, pajak, modal kerja, laporan) disesuaikan dari skenario_ops41/hitung.py
# dengan membaca ulang setiap K-nn bertanda dagger; bagian B-E (kanal, peran, komisi, dana titipan, blok kuota,
# dana jamaah, promo dan poin, refund, pool, upah) ditulis baru dari KEBIJAKAN OPS-67.
import csv
from fractions import Fraction as F

OUT = '/home/claude/backtest/OPS-67'
MAS = OUT + '/masukan'

T = ['2027-01', '2027-02', '2027-03']
DAYS = {'2027-01': 31, '2027-02': 28, '2027-03': 31}
LIBUR = {'2027-01': 5, '2027-02': 4, '2027-03': 5}
TP, HT, PT, VD, PI, KB = ('tiket pesawat', 'hotel dan akomodasi darat', 'paket tur grup',
                          'visa dan dokumen perjalanan', 'perjalanan ibadah', 'korporat berkredit')
C = [TP, HT, PT, VD, PI, KB]
W_ = ['AGEN', 'PRINSIPAL']
AK, TD, MT, PD, TR = ('akomodasi dan hotel', 'transportasi darat', 'makan dan tiket masuk', 'pemandu dan tip',
                      'transfer dan perlengkapan')
M = [AK, TD, MT, PD, TR]
G = ['upah tidak langsung', 'gaji staf layanan', 'penyusutan ruang dan peralatan layanan', 'sistem reservasi dan distribusi',
     'pusat layanan pelanggan', 'biaya tetap gerbang pembayaran dan bank', 'pemeliharaan platform dan konten',
     'asuransi dan jaminan usaha perjalanan', 'utilitas dan perawatan ruang layanan']
G_SIS, G_PUS = G[3], G[4]
K = ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK', 'JUAL', 'UMUM']
A = ['renovasi ruang layanan', 'perangkat layanan baru', 'kendaraan pemasaran', 'peralatan kantor']
FAS = ['kredit investasi', 'rekening koran']
DEPT = ['keuangan', 'SDM dan umum']
SEWA = 'kantor layanan'

# ------------------------------------------------------------------ MASUKAN (REKAAN)
PERAN = {TP: 'AGEN', HT: 'AGEN', PT: 'PRINSIPAL', VD: 'AGEN', PI: 'PRINSIPAL', KB: 'AGEN'}
PELANGGAN = {TP: 'PENGGUNA', HT: 'MERCHANT', PT: 'PENGGUNA', VD: 'PENGGUNA', PI: 'PENGGUNA', KB: 'MERCHANT'}
# B. volume dan harga (K-11)
VOL = {TP: [4000, 3500, 4200], HT: [2500, 2200, 2800], PT: [300, 360, 420], VD: [600, 500, 700], PI: [100, 80, 150],
       KB: [1200, 1100, 1300]}
HARGA = {TP: [1500000, 1400000, 1600000], HT: [900000] * 3, PT: [9000000] * 3, VD: [800000] * 3, PI: [30000000] * 3,
         KB: [2000000] * 3}
# K-12, K-14
TAKE = {TP: F('0.02'), HT: F('0.12'), VD: F('0.04'), KB: F('0.03'), PT: F('0.05')}   # PT prinsipal: diisi, harus diabaikan
INSV = {TP: F('0.005'), HT: F('0.01'), KB: F('0.004')}
LAYANAN = {TP: 25000, KB: 40000}
BATAL = {TP: F('0.04'), HT: F('0.05'), KB: F('0.03'), PT: F('0.03'), PI: F('0.02')}
BALIK = {TP: F('0.5'), HT: F('0.8'), KB: F('0.6')}
# K-15, K-15a
POIN = {TP: F('0.005'), PT: F('0.004')}
TEBUS = {TP: F('0.20'), PT: F('0.15')}
HANGUS_POIN = {TP: F('0.05'), PT: F('0.05')}
PROMO = {TP: [F('0.01')] * 3, HT: [F('0.02')] * 3, PT: [F('0.02')] * 3, VD: [F('0.03'), F('0.06'), F('0.03')]}
MITRA = {HT: F('0.015'), KB: F('0.005'), PT: F('0.01')}
BEBAN_JUAL_LAIN = {HT: [8000000] * 3, TP: [5000000, 0, 5000000]}
KUOTA = {PT: 500, PI: 200}
# C. dana pelanggan
PK = {KB: F('0.7')}
HARI_REFUND = {TP: 20, HT: 14, VD: 10, KB: 20}
HARI_TITIP = {TP: 3, HT: 7, VD: 5, KB: 3}
HARI_UP = {TP: 15, HT: 10, VD: 10, KB: 14}
PEN = {TP: 1, KB: 1, PI: 1}
SETORAN_J = {PI: [800000000, 900000000, 1000000000]}
PORSI_J = {PI: F('0.5')}
HARI_MUKA = {PT: 20, PI: 45}
DOMPET = {TP: F('0.10'), HT: F('0.05')}
HARI_DOMPET = {TP: 10, HT: 7}
PUNG = {TP: F('0.10')}
HARI_PUNG = {TP: 15}
# D. blok
HANGUS_BLOK = {PT: F('0.02'), PI: F('0.01'), TP: F('0.10'), KB: F('0.05')}
HARI_STOK = {PT: 15, PI: 30}
TARIF_NET = {PT: 3000000, PI: 12000000}
DEP_BAYAR = {(PT, '2027-02'): 200000000}
PORSI_DEP = {PT: F('0.3')}
BIAYA_TUR = {(PT, AK): 1200000, (PT, TD): 600000, (PT, MT): 700000, (PT, PD): 200000, (PT, TR): 100000,
             (PI, AK): 5000000, (PI, TD): 1500000, (PI, MT): 2000000, (PI, PD): 500000,
             (HT, AK): 50000}                                    # HT agen: diisi, biaya tur harus nol (K-29)
P3 = {VD: 40000, PI: 2500000, PT: 100000}
KARTU = {TP: F('0.01'), HT: F('0.01'), KB: F('0.012')}
KOMP = {PT: F('0.003'), HT: F('0.002')}
SELISIH = {TP: F('0.002')}
FRAUD = {TP: F('0.001'), KB: F('0.0005')}
HARI_KASBON = {PT: 5, PI: 5}
HARI_UB = {PT: 20, PI: 25}
# E. layanan dan pool
JAM_LAYANAN = {TP: F('0.25'), HT: F('0.3'), PT: F(3), VD: F(1), PI: F(4), KB: F('0.5')}
JAM_KERJA = 8
PEMANDU = 6
PB = 1
TARIF_JAM = 25000
POOL_DASAR = {G[3]: 60000000, G[4]: 40000000, G[5]: 15000000, G[6]: 25000000, G[7]: 10000000, G[8]: 20000000}
POOL_ID = {G[3]: 'L2.E12.POOL_SISTEM_DASAR', G[4]: 'L2.E12.POOL_PUSAT_LAYANAN_DASAR', G[5]: 'L2.E12.POOL_GATEWAY_DASAR',
           G[6]: 'L2.E12.POOL_PLATFORM_DASAR', G[7]: 'L2.E12.POOL_JAMINAN_DASAR', G[8]: 'L2.E12.POOL_RUANG_DASAR'}
TARIF_SIS = [3000, 3000, 3000]
TARIF_PUS = [8000, 8000, 0]                                     # Maret kosong
POOL_VAR = {G[0]: F('0.3'), G[3]: F('0.5'), G[4]: F('0.4')}
POOL_BASIS = {G[0]: 'jam', G[1]: 'jam', G[2]: 'luas', G[3]: 'unit', G[4]: 'jam', G[5]: 'unit', G[6]: 'sistem',
              G[7]: 'unit', G[8]: 'luas'}
KAPN = F('0.85')
JAM_SISTEM = {TP: F('0.02'), HT: F('0.03'), PT: F('0.10'), VD: F('0.05'), PI: F('0.20'), KB: F('0.04')}
LUAS = {TP: 40, HT: 30, PT: 60, VD: 20, PI: 80, KB: 50}

# lapis umum
INFL = [F('0.004'), F('0.006'), F('0.005')]
NAIK_UPAH = [F('0.05'), 0, 0]
HC = {'LANGSUNG': 20, 'TIDAK_LANGSUNG': 3, 'STAF_PABRIK': 6, 'JUAL': 6, 'UMUM': 12}
GP = {'LANGSUNG': 5500000, 'TIDAK_LANGSUNG': 7000000, 'STAF_PABRIK': 6000000, 'JUAL': 6000000, 'UMUM': 9000000}
TJ = {'LANGSUNG': 500000, 'TIDAK_LANGSUNG': 1000000, 'STAF_PABRIK': 500000, 'JUAL': 500000, 'UMUM': 2000000}
LEMBUR = {'LANGSUNG': F('0.10'), 'TIDAK_LANGSUNG': F('0.05')}
FTHR = {k: 1 for k in K}; BULAN_THR = 3
FBON = {'LANGSUNG': F('0.5'), 'TIDAK_LANGSUNG': F('0.5'), 'STAF_PABRIK': 1, 'JUAL': 1, 'UMUM': 1}; BULAN_BONUS = 2
TKES, BKES = F('0.04'), 12000000
TJHT, TJKK, TJKM = F('0.037'), F('0.0054'), F('0.003')
TJP, BJP = F('0.02'), 10000000
HBG, HBB, HAKR = 5, 10, 5
IMBAL = 12000000
PESANGON = {'2027-02': 30000000}
UKUR_ULANG = {'2027-03': 15000000}

GA = {('L1.10.SEWA_KANTOR_DASAR', 'keuangan'): 20000000, ('L1.10.UTIL_KANTOR_DASAR', 'SDM dan umum'): 6000000,
      ('L1.10.KOMUNIKASI_DASAR', 'SDM dan umum'): 4000000, ('L1.10.ATK_DASAR', 'SDM dan umum'): 2500000,
      ('L1.10.PROFESIONAL_DASAR', 'keuangan'): 15000000, ('L1.10.TI_DASAR', 'keuangan'): 9000000,
      ('L1.10.TI_DASAR', 'SDM dan umum'): 3000000, ('L1.10.BANK_DASAR', 'keuangan'): 1500000}
BIAYA_BERSAMA, PORSI_ENTITAS = 20000000, F('0.25')
PROMOSI = 50000000
LISTING = {HT: 10000000}
KIRIM_UNIT = {VD: 15000}
KOMISI_PCT = {PT: F('0.03'), PI: F('0.02')}
CKPN_PCT = {KB: F('0.01')}
DSO = {KB: 30}
PKENA = {TP: F(1), HT: F(1), PT: F(1), VD: F(1), PI: F('0.5'), KB: F(1)}
DPO_B, DPO_L = 14, 20

AS = {  # tujuan, umur, nilai sisa, tgl, harga awal, akum awal
    'renovasi ruang layanan': ('PABRIK', 96, 0, '2024-01', 960000000, 360000000),
    'perangkat layanan baru': ('PABRIK', 48, 0, None, 0, 0),
    'kendaraan pemasaran': ('JUAL', 96, 48000000, '2023-01', 240000000, 96000000),
    'peralatan kantor': ('UMUM', 36, 0, '2025-07', 36000000, 18000000)}
CAPEX = {('perangkat layanan baru', '2027-01'): 120000000, ('perangkat layanan baru', '2027-02'): 72000000}
SIAP = {'perangkat layanan baru': '2027-02'}
LEPAS = {'kendaraan pemasaran': '2027-03'}
HASIL = {('kendaraan pemasaran', '2027-03'): 150000000}

SEWA_TUJUAN, SEWA_MULAI, SEWA_MASA, SEWA_BAYAR, SEWA_DISK = 'PABRIK', '2027-02', 36, 30000000, F('0.12')
PREPAID_BAYAR = {'2027-01': 24000000}; MASA_MANFAAT = 12; SISA_MASA_AWAL = 2
PROVISI_BEBAN = {'2027-01': 3000000, '2027-02': 10000000, '2027-03': 3000000}
PROVISI_PAKAI = {'2027-03': 5000000}

BUNGA = {'kredit investasi': F('0.10'), 'rekening koran': F('0.12')}
CAIR = {'2027-03': 500000000}
ANGSURAN = {'2027-01': 50000000, '2027-02': 50000000, '2027-03': 50000000}
PLAFON = 1500000000
KAS_MIN = 1500000000

TPPN, PMASUK = F('0.11'), F('0.9')
TPPH, KOREKSI, PPH25 = F('0.22'), 5000000, 60000000
RUGI_FISKAL_AWAL = 100000000
BAYAR_PPH29 = {'2027-03': 25000000}
PT_SALDO = [6000000, 2000000, -3000000]
LAIN_LAIN = {'2027-02': 2000000}
PDPT_BUNGA = 2000000
DIVIDEN = {'2027-03': 1500000000}
SETOR_MODAL = {}

def z(d): return {c: F(d.get(c, 0)) for c in C}
# saldo awal 31 Des 2026
O = dict(
    kas=16000000000,
    piutang=z({KB: 1750000000}), ckpn=z({KB: 17500000}),
    prepaid=6000000, akrual=120000000, utang_bahan=0, utang_lain=300000000,
    gaji={'LANGSUNG': 26000000, 'TIDAK_LANGSUNG': 6000000, 'STAF_PABRIK': 5000000, 'JUAL': 6000000, 'UMUM': 9000000},
    bpjs={'LANGSUNG': 4000000, 'TIDAK_LANGSUNG': 1000000, 'STAF_PABRIK': 1200000, 'JUAL': 1500000, 'UMUM': 3000000},
    imbalan=400000000, provisi=20000000, ppn=120000000, pph=25000000, pt=10000000, modal=3000000000, akum_oci=0,
    pinjaman={'kredit investasi': 3000000000, 'rekening koran': 500000000},
    # engine
    liab_poin=z({TP: 40000000, PT: 20000000}), dompet=z({TP: 190000000, HT: 25000000}), pung=z({TP: 280000000}),
    um=z({PT: 1700000000, PI: 4300000000}), jamaah=z({PI: 4000000000}),
    piut_ref=z({TP: 150000000, HT: 48000000, KB: 12000000}),
    titip=z({TP: 550000000, HT: 430000000, VD: 70000000, KB: 70000000}), up=z({KB: 700000000}),
    stok=z({TP: 50, HT: 30, PT: 150, VD: 10, PI: 40, KB: 20}),
    blok=z({TP: 70000000, HT: 24000000, PT: 435000000, VD: 3000000, PI: 460000000, KB: 36000000}),
    dep=z({PT: 300000000}), kasbon=z({PT: 130000000, PI: 140000000}), ub=z({PT: 1200000000, PI: 2000000000}))
O['kasdib'] = {c: PEN.get(c, 0) * (O['titip'][c] - O['piut_ref'][c] + O['jamaah'][c]) for c in C}    # P butir 21
O['thr'] = {k: F(HC[k] * (GP[k] + TJ[k]) * FTHR[k] * 9, 12) for k in K}      # akrual Apr-Des 2026, upah lama
O['bonus'] = {k: F(HC[k] * (GP[k] + TJ[k]) * FBON[k] * 10, 12) for k in K}   # akrual Mar-Des 2026, upah lama

# ------------------------------------------------------------------ util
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
def agen(c): return PERAN[c] == 'AGEN'

# ------------------------------------------------------------------ indeks (K-07)
IINF, IUPAH = {}, {}
a, b = F(1), F(1)
for i, t in enumerate(T):
    a *= (1 + INFL[i]); b *= (1 + NAIK_UPAH[i]); IINF[t] = a; IUPAH[t] = b

# ------------------------------------------------------------------ engine per kanal (B, C, D, K-29..K-29c)
def unit(c, i): return F(VOL[c][i])                        # K-11, skenario volume kosong
def ntb(c, i): return unit(c, i) * HARGA[c][i]              # skenario harga kosong
def ntb_p(c, i): return ntb(c, i) if not agen(c) else F(0)
def dipakai(c, i): return unit(c, i) * (1 - BATAL.get(c, 0)) if not agen(c) else F(0)   # K-28 butir 1

EN = {t: {} for t in T}
s_ = {k_: dict(O[k_]) for k_ in ('liab_poin', 'piut_ref', 'titip', 'up', 'jamaah', 'kasdib', 'pung', 'stok', 'blok', 'dep')}
for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]
    for c in C:
        e = {}
        e['unit'] = u = unit(c, i); e['harga'] = F(HARGA[c][i]); e['ntb'] = n = ntb(c, i)
        ag = agen(c)
        e['ntb_a'] = na = n if ag else F(0); e['ntb_p'] = npr = n if not ag else F(0)
        e['unit_a'] = u if ag else F(0); e['unit_p'] = u if not ag else F(0)
        # K-12
        e['komisi'] = na * TAKE.get(c, 0); e['ins'] = na * INSV.get(c, 0); e['lay'] = e['unit_a'] * LAYANAN.get(c, 0)
        # K-14
        e['refund'] = n * BATAL.get(c, 0)
        e['ref_a'] = e['refund'] if ag else F(0); e['ref_p'] = e['refund'] if not ag else F(0)
        e['kbatal'] = e['ref_a'] * TAKE.get(c, 0) * BALIK.get(c, 0)
        e['kneto'] = e['komisi'] + e['ins'] - e['kbatal']
        e['paket'] = npr                                                   # K-13
        # K-15
        e['poin0'] = s_['liab_poin'][c]
        e['terbit'] = n * POIN.get(c, 0); e['tebus'] = e['poin0'] * TEBUS.get(c, 0); e['hangus_poin'] = e['poin0'] * HANGUS_POIN.get(c, 0)
        e['poin'] = e['poin0'] + e['terbit'] - e['tebus'] - e['hangus_poin']
        # K-15a
        e['promo'] = n * PROMO.get(c, [0, 0, 0])[i]; e['mitra'] = n * MITRA.get(c, 0)
        e['imb_user'] = e['promo'] + e['terbit']
        e['imb_k'] = e['imb_user'] if PELANGGAN[c] == 'PENGGUNA' else e['mitra']
        e['pend_seb'] = e['komisi'] + e['ins'] + e['lay'] + e['paket'] + e['hangus_poin'] - e['kbatal'] - e['ref_p']
        e['pengurang'] = min(e['imb_k'], max(F(0), e['pend_seb']))
        e['beban_promo'] = e['imb_user'] + e['mitra'] - e['pengurang']
        e['neto'] = e['pend_seb'] - e['pengurang']                        # K-16
        # K-20
        pk = PK.get(c, F(0))
        e['ditagih'] = n - e['refund'] + e['lay']; e['tagih'] = e['ditagih'] * pk; e['terima'] = (n + e['lay']) * (1 - pk)
        # K-21
        e['pr0'] = s_['piut_ref'][c]
        e['bayar_ref'] = e['ref_a'] * (1 - pk) if ag else F(0)
        e['piut_ref'] = e['bayar_ref'] * HARI_REFUND.get(c, 0) / D if ag else F(0)
        e['konf'] = e['pr0'] + e['bayar_ref'] - e['piut_ref']
        # K-22
        e['ti0'] = s_['titip'][c]
        e['diterima'] = na * (1 - pk); e['dipotong'] = e['kneto'] * (1 - pk) if ag else F(0)
        e['target_t'] = (e['diterima'] - e['dipotong']) * HARI_TITIP.get(c, 0) / D if ag else F(0)
        e['setor_t_raw'] = e['ti0'] + e['diterima'] - e['konf'] - e['dipotong'] - e['target_t']
        e['setor_t'] = max(F(0), e['setor_t_raw']) if ag else F(0)
        e['titip'] = e['ti0'] + e['diterima'] - e['setor_t'] - e['konf'] - e['dipotong']
        # K-23
        e['up0'] = s_['up'][c]
        e['baru'] = (na - e['ref_a'] - e['kneto']) * pk if ag else F(0)
        e['setor_p_raw'] = e['up0'] + e['baru'] - e['baru'] * HARI_UP.get(c, 0) / D
        e['setor_p'] = max(F(0), e['setor_p_raw']) if ag else F(0)
        e['up'] = e['up0'] + e['baru'] - e['setor_p']
        # K-25
        e['j0'] = s_['jamaah'][c]
        e['setor_j'] = F(SETORAN_J.get(c, [0, 0, 0])[i])
        e['butuh_j'] = npr * PORSI_J.get(c, 0)
        e['pakai_j'] = min(e['j0'] + e['setor_j'], e['butuh_j'])
        e['jamaah'] = e['j0'] + e['setor_j'] - e['pakai_j']
        # K-24
        e['kd0'] = s_['kasdib'][c]
        e['kd_mut'] = (e['diterima'] - e['setor_t'] - e['dipotong'] - e['bayar_ref'] + e['setor_j'] - e['pakai_j'])
        e['kasdib'] = e['kd0'] + PEN.get(c, 0) * e['kd_mut']
        # K-26
        e['ntb_p_next'] = ntb_p(c, nxt_i(i))
        e['um'] = e['ntb_p_next'] * HARI_MUKA.get(c, 0) / D
        # K-27
        e['dompet'] = n * DOMPET.get(c, 0) * HARI_DOMPET.get(c, 0) / D
        # K-27a
        e['pg0'] = s_['pung'][c]
        e['pung_in'] = n * PUNG.get(c, 0)
        e['setor_pg_raw'] = e['pg0'] + e['pung_in'] - e['pung_in'] * HARI_PUNG.get(c, 0) / D
        e['setor_pg'] = max(F(0), e['setor_pg_raw'])
        e['pung'] = e['pg0'] + e['pung_in'] - e['setor_pg']
        # K-28
        e['st0'] = s_['stok'][c]; e['bl0'] = s_['blok'][c]
        e['dipakai'] = dipakai(c, i); e['dipakai_next'] = dipakai(c, nxt_i(i))
        e['hangus_u'] = e['st0'] * HANGUS_BLOK.get(c, 0)
        e['target_b'] = e['dipakai_next'] * HARI_STOK.get(c, 0) / D
        e['beli'] = max(F(0), e['dipakai'] + e['hangus_u'] + e['target_b'] - e['st0'])
        e['stok'] = e['st0'] + e['beli'] - e['dipakai'] - e['hangus_u']
        # K-28a
        e['hb'] = F(TARIF_NET.get(c, 0))                                  # skenario bahan kosong
        e['nbeli'] = e['beli'] * e['hb']
        e['avg'] = (e['bl0'] + e['nbeli']) / (e['st0'] + e['beli'])
        e['hpp_blok'] = e['dipakai'] * e['avg']; e['rugi_hangus'] = e['hangus_u'] * e['avg']
        e['blok'] = e['bl0'] + e['nbeli'] - e['hpp_blok'] - e['rugi_hangus']
        # K-28b
        e['dp0'] = s_['dep'][c]
        e['dep_bayar'] = F(DEP_BAYAR.get((c, t), 0))
        e['dep_pakai'] = min(e['dp0'] + e['dep_bayar'], e['nbeli'] * PORSI_DEP.get(c, 0))
        e['dep'] = e['dp0'] + e['dep_bayar'] - e['dep_pakai']
        # K-29
        e['tur_unit'] = sum(F(BIAYA_TUR.get((c, m), 0)) for m in M)
        e['tur'] = e['tur_unit'] * e['dipakai'] * I
        e['p3'] = u * P3.get(c, 0) * I
        # K-29a
        e['kartu'] = e['terima'] * KARTU.get(c, 0); e['komp'] = n * KOMP.get(c, 0)
        e['selisih'] = na * SELISIH.get(c, 0); e['fraud'] = n * FRAUD.get(c, 0)
        # K-29b
        e['kasbon'] = e['tur'] * HARI_KASBON.get(c, 0) / D
        # K-29c
        e['dasar_ub'] = e['nbeli'] - e['dep_pakai'] + e['tur'] + e['p3']
        e['ub'] = e['dasar_ub'] * (1 + TPPN * PMASUK) * HARI_UB.get(c, 0) / D
        e['dasar_ppn_e'] = e['nbeli'] + e['tur'] + e['p3']
        # K-30
        e['jam'] = u * JAM_LAYANAN.get(c, 0); e['jam_sis'] = u * JAM_SISTEM.get(c, 0); e['luas'] = F(LUAS.get(c, 0))
        # K-80
        e['dasar_ppn_k'] = (e['kneto'] + e['lay']) if ag else e['ditagih']
        # K-20 revisi 10: PPN di dalam tagihan kredit, dari dasar PPN keluaran kanal (K-80)
        e['ppn_tagih'] = e['dasar_ppn_k'] * pk * PKENA[c] * TPPN
        EN[t][c] = e
        for k_ in s_: s_[k_][c] = e[{'liab_poin': 'poin'}.get(k_, k_)]

# ------------------------------------------------------------------ aset tetap register, sewa, prepaid (K-60..K-65)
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
pre = F(O['prepaid']); pre_sisa = F(O['prepaid'])
for i, t in enumerate(T):
    pembagi = SISA_MASA_AWAL if SISA_MASA_AWAL else MASA_MANFAAT          # K-65
    am_awal = min(F(O['prepaid'], pembagi), pre_sisa)
    am_baru = F(0)
    for tb, v_ in PREPAID_BAYAR.items():
        if mi(t) >= mi(tb) and mi(t) < mi(tb) + MASA_MANFAAT:
            am_baru += F(v_, MASA_MANFAAT)
    bayar = F(PREPAID_BAYAR.get(t, 0))
    PP[t] = dict(awal=pre, bayar=bayar, am_awal=am_awal, sisa0=pre_sisa, am_baru=am_baru, amort=am_awal + am_baru,
                 akhir=pre + bayar - am_awal - am_baru)
    pre_sisa -= am_awal
    pre = PP[t]['akhir']
def peny_tuj(t, tuj):
    return sum(FA[t][a_]['peny'] for a_ in A if AS[a_][0] == tuj) + (LS[t]['peny'] if SEWA_TUJUAN == tuj else 0)

# ------------------------------------------------------------------ SDM (K-50..K-58, K-52)
SD = {t: {} for t in T}
thr_b = {k: F(O['thr'][k]) for k in K}; bon_b = {k: F(O['bonus'][k]) for k in K}
for i, t in enumerate(T):
    nmon = int(t[-2:]); hk = DAYS[t] - LIBUR[t]
    for k in K:
        dasar = (GP[k] + TJ[k]) * IUPAH[t]
        gaji = HC[k] * dasar * (1 + LEMBUR.get(k, 0))
        harian = F(0)
        if k == 'LANGSUNG':   # K-52
            harian = F(PEMANDU) * JAM_KERJA * hk * TARIF_JAM * IUPAH[t]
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
        tot = gaji + harian + thr + bon + bpjs
        ug = (gaji + harian) * HBG / DAYS[t]
        ub = bpjs * HBB / DAYS[t]
        SD[t][k] = dict(hc=F(HC[k]), dasar=dasar, gaji=gaji, harian=harian, thr=thr, bon=bon,
                        kes=kes, jht=jht, jkk=jkk, jkm=jkm, jp=jp, bpjs=bpjs, tot=tot, ug=ug, ub=ub, thr_aw=thr_aw,
                        thr_bayar=thr_bayar, thr_ak=thr_b[k], bon_aw=bon_aw, bon_ak=bon_b[k], bon_bayar=bon_bayar)

# ------------------------------------------------------------------ jam layanan, pool, alokasi, beban pokok (K-30..K-37)
CO = {t: {} for t in T}
for i, t in enumerate(T):
    I = IINF[t]; hk = DAYS[t] - LIBUR[t]; en = EN[t]
    jam = {c: en[c]['jam'] for c in C}; un = {c: en[c]['unit'] for c in C}
    sis = {c: en[c]['jam_sis'] for c in C}; lu = {c: en[c]['luas'] for c in C}
    jam_tot = sum(jam.values()); unit_tot = sum(un.values()); sis_tot = sum(sis.values()); luas_tot = sum(lu.values())
    orang = HC['LANGSUNG'] * PB + PEMANDU
    tersedia = F(orang) * JAM_KERJA * hk
    util = jam_tot / tersedia
    staf = jam_tot / (F(JAM_KERJA) * hk)
    pool = {G[0]: SD[t]['TIDAK_LANGSUNG']['tot'] * PB, G[1]: SD[t]['STAF_PABRIK']['tot'] * PB,
            G[2]: peny_tuj(t, 'PABRIK') * PB}
    for g_, v_ in POOL_DASAR.items(): pool[g_] = v_ * I
    gerak = {G_SIS: TARIF_SIS[i] * unit_tot * I, G_PUS: TARIF_PUS[i] * jam_tot * I}
    gerak_c = {c: gerak[G_SIS] * un[c] / unit_tot + gerak[G_PUS] * jam[c] / jam_tot for c in C}
    fs = min(F(1), util / KAPN)
    bas = {'jam': jam, 'unit': un, 'sistem': sis, 'luas': lu}
    btot = {'jam': jam_tot, 'unit': unit_tot, 'sistem': sis_tot, 'luas': luas_tot}
    var = {g_: pool[g_] * POOL_VAR.get(g_, 0) for g_ in G}
    tet = {g_: pool[g_] - var[g_] for g_ in G}
    serap = {g_: tet[g_] * fs for g_ in G}
    idle = sum(tet[g_] - serap[g_] for g_ in G)
    alok = {c: {g_: (var[g_] + serap[g_]) * bas[POOL_BASIS[g_]][c] / btot[POOL_BASIS[g_]] for g_ in G} for c in C}
    Lg = SD[t]['LANGSUNG']
    for c in C:
        e = en[c]
        upah = Lg['tot'] * PB * jam[c] / jam_tot                               # K-31
        ovh_alok = sum(alok[c].values())
        ovh = ovh_alok + gerak_c[c]                                            # K-35 butir 5
        bl = (e['hpp_blok'] + e['rugi_hangus'] + e['tur'] + e['p3'] + e['kartu'] + e['komp'] + e['selisih'] + e['fraud']
              + upah + ovh)                                                    # K-37
        CO[t][c] = dict(upah=upah, alok=alok[c], ovh_alok=ovh_alok, ovh_gerak=gerak_c[c], ovh=ovh, bl=bl,
                        lk=e['neto'] - bl)
    CO[t]['_'] = dict(pool=pool, gerak=gerak, gerak_tot=sum(gerak.values()), var=var, tet=tet, serap=serap, idle=idle,
                      jam_tot=jam_tot, unit_tot=unit_tot, sis_tot=sis_tot, luas_tot=luas_tot, orang=orang, tersedia=tersedia,
                      util=util, fs=fs, staf=staf, hk=hk)

# ------------------------------------------------------------------ laporan
def S(t, key): return sum(EN[t][c][key] for c in C)
R = {}
st = dict(kas=F(O['kas']), piut=dict(O['piutang']), ckpn=dict(O['ckpn']),
          akr=F(O['akrual']), ub=F(O['utang_bahan']), ul=F(O['utang_lain']), imb=F(O['imbalan']), ppn=F(O['ppn']),
          pph=F(O['pph']), ki=F(O['pinjaman']['kredit investasi']), rk=F(O['pinjaman']['rekening koran']),
          modal=F(O['modal']), ug={k: F(O['gaji'][k]) for k in K}, ubp={k: F(O['bpjs'][k]) for k in K},
          lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0), prov=F(O['provisi']), pt=F(O['pt']), oci=F(O['akum_oci']))
ENG_A = ['dep', 'piut_ref', 'kasbon']                                     # K-95 aset operasi lain engine
ENG_L = ['titip', 'up', 'ub', 'um', 'jamaah', 'pung', 'poin', 'dompet']    # K-96 liabilitas operasi lain engine
OKEY = {'dep': 'dep', 'piut_ref': 'piut_ref', 'kasbon': 'kasbon', 'titip': 'titip', 'up': 'up', 'ub': 'ub', 'um': 'um',
        'jamaah': 'jamaah', 'pung': 'pung', 'poin': 'liab_poin', 'dompet': 'dompet'}
def bs_open():
    piut = sum(O['piutang'].values()); ck = sum(O['ckpn'].values())
    pers = sum(O['blok'].values())
    lain_a = sum(sum(O[OKEY[k_]].values()) for k_ in ENG_A)
    lain_l = sum(sum(O[OKEY[k_]].values()) for k_ in ENG_L)
    mka = piut - ck + pers + lain_a + O['prepaid']                                        # K-95
    mkl = (O['utang_bahan'] + O['utang_lain'] + O['akrual'] + sum(O['thr'].values())
           + sum(O['gaji'].values()) + sum(O['bpjs'].values()) + sum(O['bonus'].values()) + O['imbalan']
           + O['pph'] + O['ppn'] + O['provisi'] + lain_l)                                  # K-96
    fa = sum(AS[a_][4] - AS[a_][5] for a_ in A)
    kd = sum(O['kasdib'].values())
    aset = O['kas'] + mka + fa + kd + O['pt']                                             # K-102
    liab = mkl + sum(O['pinjaman'].values())
    return dict(mka=F(mka), mkl=F(mkl), aset=F(aset), liab=F(liab), pers=F(pers), fa=F(fa), kd=F(kd), lain_a=F(lain_a),
                lain_l=F(lain_l))
OPEN = bs_open()
O['saldo_laba'] = OPEN['aset'] - OPEN['liab'] - O['modal'] - O['akum_oci']
st['sl'] = O['saldo_laba']
prev = dict(mka=OPEN['mka'], mkl=OPEN['mkl'], kd=OPEN['kd'])

for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]; en = EN[t]; c_ = CO[t]['_']
    neto_c = {c: en[c]['neto'] for c in C}
    pend = sum(neto_c.values())                                              # K-16
    bl_tot = sum(CO[t][c]['bl'] for c in C); idle = c_['idle']
    hpp = bl_tot + idle                                                      # K-37
    # beban penjualan (K-40..K-44)
    kirim = sum(en[c]['unit'] * KIRIM_UNIT.get(c, 0) for c in C)
    komisi = sum(neto_c[c] * KOMISI_PCT.get(c, 0) for c in C)
    promosi = PROMOSI * I
    listing = sum(F(LISTING.get(c, 0)) for c in C)
    jual_khusus = sum(F(BEBAN_JUAL_LAIN.get(c, [0, 0, 0])[i]) for c in C)
    beban_promo = S(t, 'beban_promo')
    piut = {c: (en[c]['tagih'] + en[c]['ppn_tagih']) * DSO.get(c, 0) / D for c in C}       # K-90 revisi 10
    ckpn = {c: piut[c] * CKPN_PCT.get(c, 0) for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = peny_tuj(t, 'JUAL')
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + beban_promo + jual_khusus
    # beban umum (K-45)
    ga = {k_: v_ * I for k_, v_ in GA.items()}
    ga_tot = sum(ga.values())
    peny_umum = peny_tuj(t, 'UMUM')
    bersama = BIAYA_BERSAMA * PORSI_ENTITAS
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + IMBAL + PP[t]['amort'] + bersama
    # lain-lain, keuangan (K-100)
    laba_lepas = sum(FA[t][a_]['laba'] for a_ in A)
    prov_b = F(PROVISI_BEBAN.get(t, 0)); prov_p = F(PROVISI_PAKAI.get(t, 0))
    lain = laba_lepas + LAIN_LAIN.get(t, 0) - prov_b
    ebit = pend - hpp - bj - bu + lain
    peny_reg = sum(FA[t][a_]['peny'] for a_ in A)
    peny_tot = peny_reg + LS[t]['peny']                                     # K-101
    bunga_ki = st['ki'] * BUNGA['kredit investasi'] / 12
    bunga_rk = st['rk'] * BUNGA['rekening koran'] / 12
    keu = bunga_ki + bunga_rk + LS[t]['bunga'] - PDPT_BUNGA
    lsp = ebit - keu
    # pajak (K-83..K-87)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += KOREKSI
    pkp = st['lsp_ytd'] + st['kor_ytd'] - RUGI_FISKAL_AWAL
    pph_ytd = max(F(0), pkp) * TPPH
    pph = pph_ytd - st['pph_ytd']; pph_ytd0 = st['pph_ytd']; st['pph_ytd'] = pph_ytd
    pt = F(PT_SALDO[i]); b_pt = st['pt'] - pt
    lb = lsp - pph - b_pt
    ukur = F(UKUR_ULANG.get(t, 0)); oci = -ukur
    # PPN (K-80..K-82)
    ppn_k = sum(en[c]['dasar_ppn_k'] * PKENA[c] for c in C) * TPPN
    dasar_e = S(t, 'dasar_ppn_e')
    pool_tunai = sum(c_['pool'][g_] for g_ in G[3:]) + c_['gerak_tot']        # K-66
    dasar_lain = ga_tot + pool_tunai + kirim + promosi + listing + jual_khusus  # K-81
    capex = sum(FA[t][a_]['capex'] for a_ in A)
    ppn_m = (dasar_e + dasar_lain + capex) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph29 = F(BAYAR_PPH29.get(t, 0))
    pph_akhir = st['pph'] + pph - PPH25 - pph29
    # modal kerja (K-90..K-96)
    ub = F(0) * (1 + TPPN * PMASUK) * DPO_B / D                               # K-91: pembelian bahan lapis umum nol
    ul = dasar_lain * (1 + TPPN * PMASUK) * DPO_L / D
    akr = (ga_tot + pool_tunai) * HAKR / D
    imb = st['imb'] + IMBAL - PESANGON.get(t, 0) + ukur
    prov = st['prov'] + prov_b - prov_p
    pers = S(t, 'blok')
    eng_a = {k_: S(t, k_) for k_ in ENG_A}; eng_l = {k_: S(t, k_) for k_ in ENG_L}
    lain_a = sum(eng_a.values()); lain_l = sum(eng_l.values())
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    mka = sum(piut.values()) - sum(ckpn.values()) + pers + lain_a + PP[t]['akhir']
    mkl = ub + ul + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + prov + lain_l
    kd = S(t, 'kasdib')
    # arus kas (K-103)
    op = (lb + peny_tot + b_pt - laba_lepas - (mka - prev['mka']) - (kd - prev['kd']) + (mkl - prev['mkl']) - ukur)
    hasil = sum(FA[t][a_]['hasil'] for a_ in A)
    inv = hasil - capex
    cair = F(CAIR.get(t, 0)); angs = F(ANGSURAN.get(t, 0)); setor_modal = F(SETOR_MODAL.get(t, 0)); div = F(DIVIDEN.get(t, 0))
    fin0 = cair - angs - LS[t]['pokok'] + setor_modal - div
    kas_pre = st['kas'] + op + inv + fin0
    sisa_plafon = PLAFON - st['rk']
    if kas_pre < KAS_MIN:
        rv = min(KAS_MIN - kas_pre, sisa_plafon)
    else:
        rv = -min(kas_pre - KAS_MIN, st['rk'])
    fin = fin0 + rv
    kas = kas_pre + rv
    # neraca (K-102)
    fa_h = sum(FA[t][a_]['h'] for a_ in A); fa_ak = sum(FA[t][a_]['ak'] for a_ in A); adp = sum(FA[t][a_]['adp'] for a_ in A)
    ki = st['ki'] + cair - angs; rk = st['rk'] + rv
    modal = st['modal'] + setor_modal
    sl = st['sl'] + lb - div
    akum_oci = st['oci'] + oci
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + kd + pt
    liab = mkl + ki + rk + LS[t]['liab']
    ek = modal + sl + akum_oci
    R[t] = dict(neto_c=neto_c, pend=pend, bl_tot=bl_tot, idle=idle, hpp=hpp, kirim=kirim, komisi=komisi,
                promosi=promosi, listing=listing, jual_khusus=jual_khusus, beban_promo=beban_promo, piut=piut, ckpn=ckpn,
                ckpn0=sum(st['ckpn'].values()), bck=bck, peny_jual=peny_jual, bj=bj, ga=ga, ga_tot=ga_tot, bersama=bersama,
                peny_umum=peny_umum, bu=bu, laba_lepas=laba_lepas, prov_b=prov_b, prov_p=prov_p, prov=prov, prov0=st['prov'],
                lain=lain, ebit=ebit, peny_reg=peny_reg, peny_tot=peny_tot,
                ebitda=ebit + peny_tot, bunga_ki=bunga_ki, bunga_rk=bunga_rk, keu=keu, lsp=lsp, lsp_ytd=st['lsp_ytd'],
                kor_ytd=st['kor_ytd'], pkp=pkp, pph_ytd=pph_ytd, pph_ytd0=pph_ytd0, pph=pph, pt=pt, pt0=st['pt'], b_pt=b_pt,
                lb=lb, ukur=ukur, oci=oci, akum_oci=akum_oci, ppn_k=ppn_k, dasar_e=dasar_e, pool_tunai=pool_tunai,
                dasar_lain=dasar_lain, capex=capex, ppn_m=ppn_m, setor=setor,
                ppn_awal=st['ppn'], ppn_akhir=ppn_akhir, pph_awal=st['pph'], pph29=pph29, pph_akhir=pph_akhir,
                ub=ub, ul=ul, akr=akr, imb=imb, imb0=st['imb'], pers=pers, eng_a=eng_a, eng_l=eng_l, lain_a=lain_a, lain_l=lain_l,
                thr=thr, bon=bon, ug=ug, ubp=ubp, mka=mka, mkl=mkl, mka0=prev['mka'], mkl0=prev['mkl'], kd=kd, kd0=prev['kd'],
                op=op, hasil=hasil, inv=inv, cair=cair, angs=angs, setor_modal=setor_modal, div=div, fin0=fin0,
                kas_pre=kas_pre, sisa_plafon=sisa_plafon, rv=rv, fin=fin, kas0=st['kas'], kas=kas,
                fa_h=fa_h, fa_ak=fa_ak, adp=adp, ki=ki, rk=rk, modal=modal, sl=sl, sl0=st['sl'], aset=aset,
                liab=liab, ek=ek, rou=LS[t]['rou'], liab_sewa=LS[t]['liab'], prepaid=PP[t]['akhir'], ki0=st['ki'], rk0=st['rk'])
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, ki=ki, rk=rk, sl=sl,
              ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K}, prov=prov, pt=pt, oci=akum_oci, modal=modal)
    prev = dict(mka=mka, mkl=mkl, kd=kd)

# ------------------------------------------------------------------ pemeriksaan sendiri
def periksa():
    out = []
    for i, t in enumerate(T):
        x = R[t]; c_ = CO[t]['_']; D = DAYS[t]
        out.append((t, 'aset - liabilitas - ekuitas', x['aset'] - x['liab'] - x['ek']))
        out.append((t, 'kas awal + arus kas bersih - kas akhir', x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']))
        for c in C:
            e = EN[t][c]
            out.append((t, f'mutasi liabilitas poin {c}', e['poin0'] + e['terbit'] - e['tebus'] - e['hangus_poin'] - e['poin']))
            out.append((t, f'pendapatan neto = sebelum imbalan - pengurang {c}', e['pend_seb'] - e['pengurang'] - e['neto']))
            out.append((t, f'mutasi piutang refund {c}', e['pr0'] + e['bayar_ref'] - e['konf'] - e['piut_ref']))
            out.append((t, f'mutasi dana titipan {c}', e['ti0'] + e['diterima'] - e['setor_t'] - e['konf'] - e['dipotong'] - e['titip']))
            out.append((t, f'dana titipan = target (setoran tidak terpotong) {c}', (e['titip'] - e['target_t']) if agen(c) else F(0)))
            out.append((t, f'utang pemasok = kewajiban baru x hari / hari kalender {c}',
                        (e['up'] - e['baru'] * HARI_UP.get(c, 0) / D) if agen(c) else F(0)))
            out.append((t, f'mutasi dana jamaah {c}', e['j0'] + e['setor_j'] - e['pakai_j'] - e['jamaah']))
            out.append((t, f'cek struktur kas dibatasi {c}',
                        e['kasdib'] - PEN.get(c, 0) * (e['titip'] - e['piut_ref'] + e['jamaah'])))
            out.append((t, f'utang pungutan = pungutan x hari / hari kalender {c}', e['pung'] - e['pung_in'] * HARI_PUNG.get(c, 0) / D))
            out.append((t, f'mutasi stok blok {c}', e['st0'] + e['beli'] - e['dipakai'] - e['hangus_u'] - e['stok']))
            out.append((t, f'saldo Rp blok = stok x harga rata-rata {c}', e['blok'] - e['stok'] * e['avg']))
            out.append((t, f'target stok blok tercapai {c}', e['stok'] - e['target_b'] if e['beli'] > 0 else F(0)))
            out.append((t, f'mutasi deposit {c}', e['dp0'] + e['dep_bayar'] - e['dep_pakai'] - e['dep']))
            assert e['st0'] + e['beli'] > 0 and e['unit'] > 0 and e['ntb'] > 0, (t, c)
            assert e['setor_t_raw'] >= 0 and e['setor_pg_raw'] >= 0 and e['setor_p_raw'] >= 0, (t, c)
            if not agen(c): assert e['beli'] > 0, (t, c)
            assert CO[t][c]['lk'] != 0
        out.append((t, 'pool (bagian dasar) - (alokasi + menganggur)',
                    sum(c_['pool'].values()) - sum(CO[t][c]['ovh_alok'] for c in C) - c_['idle']))
        out.append((t, 'bagian mengikuti kegiatan - dibebankan ke kanal', c_['gerak_tot'] - sum(CO[t][c]['ovh_gerak'] for c in C)))
        out.append((t, 'kontrol K-37: overhead kanal + menganggur - (pool + mengikuti kegiatan)',
                    sum(CO[t][c]['ovh'] for c in C) + c_['idle'] - sum(c_['pool'].values()) - c_['gerak_tot']))
        out.append((t, 'SDM LANGSUNG - upah layanan kanal', SD[t]['LANGSUNG']['tot'] - sum(CO[t][c]['upah'] for c in C)))
        out.append((t, 'pendapatan bersih - (komponen pendapatan)', x['pend'] - (S(t, 'komisi') + S(t, 'ins') + S(t, 'lay') + S(t, 'paket')
                    + S(t, 'hangus_poin') - S(t, 'kbatal') - S(t, 'ref_p') - S(t, 'pengurang'))))
        assert all(EN[t][c]['ntb'] for c in C) and S(t, 'ntb_a') and S(t, 'ntb_p') and S(t, 'dipakai')
    return out

if __name__ == '__main__':
    for t in T:
        x = R[t]; c_ = CO[t]['_']
        print('==', t, 'IINF', float(IINF[t]))
        for c in C:
            e = EN[t][c]; co = CO[t][c]
            print('  %-28s ntb %14s seb %12s imbk %11s peng %11s neto %13s bl %13s lk %13s titip %12s setor %13s kd %13s stok %8.2f beli %8.2f avg %10.0f' % (
                c, rnd(e['ntb']), rnd(e['pend_seb']), rnd(e['imb_k']), rnd(e['pengurang']), rnd(e['neto']), rnd(co['bl']), rnd(co['lk']),
                rnd(e['titip']), rnd(e['setor_t']), rnd(e['kasdib']), float(e['stok']), float(e['beli']), float(e['avg'])))
        print(' util', round(float(c_['util']), 5), 'fs', round(float(c_['fs']), 5), 'idle', rnd(c_['idle']), 'gerak', {g_: rnd(v_) for g_, v_ in c_['gerak'].items()})
        print(' pend', rnd(x['pend']), 'hpp', rnd(x['hpp']), 'bj', rnd(x['bj']), 'bu', rnd(x['bu']), 'lain', rnd(x['lain']),
              'ebit', rnd(x['ebit']), 'keu', rnd(x['keu']), 'lsp', rnd(x['lsp']), 'pph', rnd(x['pph']), 'lb', rnd(x['lb']))
        print(' kas', rnd(x['kas']), 'op', rnd(x['op']), 'inv', rnd(x['inv']), 'fin0', rnd(x['fin0']), 'kas_pre', rnd(x['kas_pre']),
              'rv', rnd(x['rv']), 'rk', rnd(x['rk']), 'ppn', rnd(x['ppn_akhir']), 'pph_akhir', rnd(x['pph_akhir']))
        print(' aset', rnd(x['aset']), 'mka', rnd(x['mka']), 'mkl', rnd(x['mkl']), 'kd', rnd(x['kd']), 'sl', rnd(x['sl']))
    print('saldo laba awal', float(O['saldo_laba']), 'aset awal', float(OPEN['aset']))
    bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
    print('periksa:', len(periksa()), 'butir; selisih tidak nol =', bad)
