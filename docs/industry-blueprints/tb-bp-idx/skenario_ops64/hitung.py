# Hitung tangan KUNCI OPS-64 (penyusun skenario), langsung dari KEBIJAKAN.md OPS-64.
# Tidak membaca registry/mesin. Presisi penuh (Fraction); pembulatan hanya saat menulis kunci.
# Lapis umum (SDM, aset, sewa, pendanaan, pajak, modal kerja, laporan) disesuaikan dari skenario_ops41/hitung.py
# dengan membaca ulang setiap K-nn bertanda dagger; bagian B-E (jasa manajemen, investee, dividen, bagian laba,
# nilai wajar, pembelian dan pelepasan, penurunan nilai, pinjaman anak, titipan, PPh final, koreksi fiskal,
# pendapatan investasi neto) ditulis baru dari KEBIJAKAN OPS-64.
import csv
from fractions import Fraction as F

OUT = '/home/claude/backtest/OPS-64'
MAS = OUT + '/masukan'

T = ['2027-01', '2027-02', '2027-03']
DAYS = {'2027-01': 31, '2027-02': 28, '2027-03': 31}
LIBUR = {'2027-01': 6, '2027-02': 5, '2027-03': 7}
K = ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK', 'JUAL', 'UMUM']

# ------------------------------------------------------------------ MASUKAN ENGINE E9 / OPS-64
EAO, EAJ, ASO, VB = 'entitas anak operasi', 'entitas anak jasa', 'asosiasi', 'ventura bersama'
SLR, SOCI, OBL = 'saham tercatat nilai wajar laba rugi', 'saham tercatat nilai wajar OCI', 'obligasi tercatat nilai wajar'
B = [EAO, EAJ, ASO, VB, SLR, SOCI, OBL]
MET = {EAO: 'BIAYA', EAJ: 'BIAYA', ASO: 'EKUITAS', VB: 'EKUITAS', SLR: 'NW_LR', SOCI: 'NW_OCI', OBL: 'NW_OCI'}
PMK, PIV = 'pinjaman modal kerja ke entitas anak', 'pinjaman investasi ke entitas anak'
Q = [PMK, PIV]
JMA, JPL = 'jasa manajemen ke entitas anak', 'jasa pendukung ke pihak berelasi lain'
C = [JMA, JPL]

# K-12 jasa manajemen (lapis 3 mengisi sel engine)
DASAR_FEE = {JMA: [20000000000, 18500000000, 21000000000], JPL: [3000000000, 3400000000, 3200000000]}
PERSEN_FEE = {JMA: F('0.025'), JPL: F('0.05')}
# K-18 biaya jasa pendukung investasi (dasar Des 2026, diindeks inflasi)
PENDUKUNG_DASAR = 25000000
# K-20 lembar beredar investee (setiap investee, setiap bulan)
BEREDAR = {EAO: 10000000, EAJ: 5000000, ASO: 8000000, VB: 4000000, SLR: 500000000, SOCI: 800000000, OBL: 50000000}
# saldo awal 31 Des 2026 per investee
LEMBAR0 = {EAO: 9000000, EAJ: 4000000, ASO: 3000000, VB: 2000000, SLR: 1000000, SOCI: 2000000, OBL: 1000000}
PNY0 = {EAO: 13500000000, EAJ: 4800000000, ASO: 7500000000, VB: 3000000000, SLR: 0, SOCI: 0, OBL: 0}
NW0 = {EAO: 0, EAJ: 0, ASO: 0, VB: 0, SLR: 5000000000, SOCI: 6000000000, OBL: 1010000000}
PIUT0 = {EAO: 300000000, EAJ: 0, ASO: 0, VB: 0, SLR: 0, SOCI: 0, OBL: 0}
# K-21 akuisisi
ANGGARAN = {(ASO, '2027-01'): 600000000, (SLR, '2027-01'): 520000000, (EAO, '2027-02'): 2000000000,
            (SOCI, '2027-02'): 310000000}
HARGA_BELI = {(ASO, '2027-01'): 3000, (SLR, '2027-01'): 5200, (EAO, '2027-02'): 2000, (SOCI, '2027-02'): 3100}
TRANS_PCT = {ASO: F('0.004'), SLR: F('0.003'), EAO: F('0.005'), SOCI: F('0.0035')}
# K-22 pelepasan
LEMBAR_JUAL = {(SLR, '2027-01'): 300000, (VB, '2027-02'): 500000, (SOCI, '2027-03'): 600000}
HARGA_JUAL = {(SLR, '2027-01'): 5300, (VB, '2027-02'): 1800, (SOCI, '2027-03'): 3250}
PORSI_BURSA = {SLR: 1, SOCI: 1}
# K-24 dividen
LABA_INV = {EAO: [1100000000, 1000000000, 1200000000], EAJ: [400000000, 380000000, 450000000],
            ASO: [800000000, 900000000, -300000000], VB: [200000000, 240000000, 260000000],
            SLR: [45000000000, 48000000000, 50000000000], SOCI: [55000000000, 60000000000, 58000000000]}
PAYOUT = {(EAO, '2027-02'): F('0.4'), (EAJ, '2027-01'): F('0.6'), (EAJ, '2027-03'): F('0.6'), (ASO, '2027-01'): F('0.5'),
          (VB, '2027-03'): F('0.5'), (SLR, '2027-03'): F('0.4'), (SOCI, '2027-02'): F('0.3')}
HARI_KAS = {EAO: 10, EAJ: 45, ASO: 15, VB: 20, SLR: 12, SOCI: 7}
# K-28, K-29 nilai wajar dan bunga obligasi
HARGA_AKHIR = {SLR: [5400, 5100, 5250], SOCI: [2950, 3150, 3050], OBL: [1015, 1005, 1012]}
KUPON = {OBL: F('0.08')}
# K-30 penurunan nilai
TERPULIHKAN = {(ASO, '2027-03'): 8300000000, (EAO, '2027-02'): 20000000000}
# K-32 pinjaman ke entitas anak
POKOK0 = {PMK: 3000000000, PIV: 6000000000}
CKPN0_Q = {PMK: 50000000, PIV: 90000000}
CAIR_Q = {(PMK, '2027-02'): 1000000000}
LUNAS_Q = {(PIV, '2027-01'): 500000000, (PIV, '2027-03'): 500000000}
ACUAN = {PMK: F('0.06'), PIV: F('0.06')}
MARGIN = {PMK: F('0.03'), PIV: F('0.04')}
CKPN_Q_PCT = {PMK: F('0.02'), PIV: F('0.015')}
# K-33 titipan kas
TITIPAN0 = 400000000
TITIPAN_TERIMA = {'2027-01': 250000000}
TITIPAN_KEMBALI = {'2027-02': 300000000, '2027-03': 100000000}
# K-34 PPh final
TARIF_FINAL_BUNGA, TARIF_FINAL_SAHAM = F('0.10'), F('0.001')
SALDO_PPHF0 = -3000000            # dibayar di muka (negatif), tetap sepanjang horizon
# K-36 porsi pendapatan investasi sebagai usaha pokok
POSISI = [F(1), F('0.6'), F('0.75')]
PORSI_BERSAMA = F(1)

# ------------------------------------------------------------------ MASUKAN LAPIS UMUM
INFL = [F('0.004'), F('0.006'), F('0.005')]
NAIK_UPAH = [F('0.05'), 0, 0]
HC = {'LANGSUNG': 6, 'TIDAK_LANGSUNG': 2, 'STAF_PABRIK': 3, 'JUAL': 2, 'UMUM': 5}
GP = {'LANGSUNG': 20000000, 'TIDAK_LANGSUNG': 10000000, 'STAF_PABRIK': 12000000, 'JUAL': 10000000, 'UMUM': 15000000}
TJ = {'LANGSUNG': 4000000, 'TIDAK_LANGSUNG': 1500000, 'STAF_PABRIK': 2000000, 'JUAL': 2000000, 'UMUM': 3000000}
LEMBUR = {'LANGSUNG': F('0.05'), 'TIDAK_LANGSUNG': F('0.03')}
FTHR = {k: 1 for k in K}; BULAN_THR = 3
FBON = {'LANGSUNG': 2, 'TIDAK_LANGSUNG': 1, 'STAF_PABRIK': 1, 'JUAL': 1, 'UMUM': 1}; BULAN_BONUS = 2
TKES, BKES = F('0.04'), 12000000
TJHT, TJKK, TJKM = F('0.037'), F('0.0024'), F('0.003')
TJP, BJP = F('0.02'), 10000000
HBG, HBB, HAKR = 5, 10, 5
IMBAL = 6000000
PESANGON = {'2027-02': 20000000}
UKUR_ULANG = {'2027-03': 8000000}
DEPT = ['direksi', 'keuangan']
GA = {('L1.10.SEWA_KANTOR_DASAR', 'keuangan'): 10000000, ('L1.10.UTIL_KANTOR_DASAR', 'keuangan'): 4000000,
      ('L1.10.KOMUNIKASI_DASAR', 'keuangan'): 3000000, ('L1.10.ATK_DASAR', 'keuangan'): 1500000,
      ('L1.10.PERJALANAN_DASAR', 'direksi'): 8000000, ('L1.10.PROFESIONAL_DASAR', 'keuangan'): 20000000,
      ('L1.10.TI_DASAR', 'keuangan'): 6000000, ('L1.10.REPRESENTASI_DASAR', 'direksi'): 5000000,
      ('L1.10.BANK_DASAR', 'keuangan'): 1000000}
BIAYA_BERSAMA, PORSI_ENTITAS = 12000000, F('0.5')
PROMOSI = 5000000
LISTING = {JPL: 1500000}
KOMISI_PCT = {JPL: F('0.02')}
CKPN_PCT = {JMA: F('0.01'), JPL: F('0.02')}
DSO = {JMA: 30, JPL: 20}
PKENA = {JMA: F(1), JPL: F('0.6')}
DPO_B, DPO_L = 14, 20
UM_PELANGGAN = {JPL: [10000000, 12000000, 8000000]}
UM_PEMASOK = [5000000, 5000000, 3000000]

AS = {  # tujuan, umur, nilai sisa, tgl, harga awal, akum awal
    'peralatan unit investasi': ('PABRIK', 60, 0, '2025-01', 600000000, 240000000),
    'kendaraan pemasaran': ('JUAL', 60, 30000000, '2023-07', 330000000, 210000000),
    'kendaraan direksi': ('UMUM', 96, 80000000, '2024-01', 880000000, 300000000),
    'perangkat TI kantor': ('UMUM', 48, 0, None, 0, 0)}
A = list(AS)
CAPEX = {('perangkat TI kantor', '2027-01'): 120000000}
SIAP = {'perangkat TI kantor': '2027-02'}
LEPAS = {'kendaraan pemasaran': '2027-03'}
HASIL = {('kendaraan pemasaran', '2027-03'): 100000000}

SEWA = 'ruang kerja unit investasi'
SEWA_TUJUAN, SEWA_MULAI, SEWA_MASA, SEWA_BAYAR, SEWA_DISK = 'PABRIK', '2027-02', 24, 15000000, F('0.10')
PREPAID_BAYAR = {'2027-01': 18000000}; MASA_MANFAAT = 12; SISA_MASA_AWAL = 3
PROVISI_BEBAN = {'2027-01': 2000000, '2027-02': 2000000, '2027-03': 2000000}
PROVISI_PAKAI = {'2027-02': 4000000}

FAS = ['kredit investasi', 'rekening koran']
BUNGA = {'kredit investasi': F('0.095'), 'rekening koran': F('0.11')}
CAIR = {'2027-02': 800000000}
ANGSURAN = {'2027-01': 100000000, '2027-02': 100000000, '2027-03': 100000000}
PLAFON = 1000000000
KAS_MIN = 500000000

TPPN, PMASUK = F('0.11'), F('0.9')
TPPH, KOREKSI, PPH25 = F('0.22'), 8000000, 20000000
RUGI_FISKAL_AWAL = 30000000
BAYAR_PPH29 = {'2027-03': 10000000}
PT_SALDO = [4000000, 2000000, -1000000]
LAIN_LAIN = {'2027-02': 1500000}
PDPT_BUNGA = 2000000
DIVIDEN = {'2027-03': 300000000}
SETOR_MODAL = {}

def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())

# saldo awal lapis umum 31 Des 2026
O = dict(
    kas=900000000,
    piutang={JMA: 420000000, JPL: 95000000},
    ckpn={JMA: 4200000, JPL: 1900000},
    um_pelanggan={JMA: 0, JPL: 9000000},
    um_pemasok=4000000,
    pinjaman={'kredit investasi': 4000000000, 'rekening koran': 300000000},
    prepaid=9000000, akrual=9000000, utang_bahan=12000000, utang_lain=45000000,
    gaji={'LANGSUNG': 21000000, 'TIDAK_LANGSUNG': 3800000, 'STAF_PABRIK': 6900000, 'JUAL': 3900000, 'UMUM': 14500000},
    bpjs={'LANGSUNG': 5500000, 'TIDAK_LANGSUNG': 900000, 'STAF_PABRIK': 1700000, 'JUAL': 1000000, 'UMUM': 3600000},
    imbalan=150000000, provisi=10000000, ppn=25000000, pph=15000000, pt=5000000, modal=30000000000, akum_oci=0,
    pphf=SALDO_PPHF0)
O['thr'] = {k: F(rnd(F(HC[k] * (GP[k] + TJ[k]) * FTHR[k] * 9, 12))) for k in K}      # akrual Apr-Des 2026, upah lama, dibulatkan
O['bonus'] = {k: F(rnd(F(HC[k] * (GP[k] + TJ[k]) * FBON[k] * 10, 12))) for k in K}   # akrual Mar-Des 2026, upah lama, dibulatkan

# ------------------------------------------------------------------ util
def fmt(x, d=2):
    x = F(x)
    s = f"{float(x):,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())
def mi(ym):
    y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
def pos_(x): return x if x > 0 else F(0)

# ------------------------------------------------------------------ indeks (K-07)
IINF, IUPAH = {}, {}
a, b = F(1), F(1)
for i, t in enumerate(T):
    a *= (1 + INFL[i]); b *= (1 + NAIK_UPAH[i]); IINF[t] = a; IUPAH[t] = b

# ------------------------------------------------------------------ jasa manajemen (K-12, K-16) dan pendukung (K-18)
JS = {t: {c: F(DASAR_FEE[c][i]) * PERSEN_FEE[c] for c in C} for i, t in enumerate(T)}   # skenario kosong
PENDUKUNG = {t: PENDUKUNG_DASAR * IINF[t] for t in T}

# ------------------------------------------------------------------ investee (K-20..K-31)
IV = {t: {} for t in T}
for bb in B:
    m = MET[bb]
    lem, pny, nw, piut = F(LEMBAR0[bb]), F(PNY0[bb]), F(NW0[bb]), F(PIUT0[bb])
    for i, t in enumerate(T):
        D = DAYS[t]
        d = dict(lem0=lem, pny0=pny, nw0=nw, piut0=piut)
        # K-21 akuisisi
        ang = F(ANGGARAN.get((bb, t), 0)); hb = HARGA_BELI.get((bb, t))
        lbeli = ang / hb if hb else F(0)
        akuis = lbeli * hb if hb else F(0)
        trans = ang * TRANS_PCT.get(bb, 0)
        if m == 'NW_LR':
            kap, btrans = akuis, trans
        else:
            kap, btrans = akuis + trans, F(0)
        # K-22 pelepasan
        lj = F(LEMBAR_JUAL.get((bb, t), 0)); hj = F(HARGA_JUAL.get((bb, t), 0))
        hasil = lj * hj
        porsi = min(F(1), lj / lem) if lem else F(0)
        lem_akhir = lem + lbeli - lj
        assert lj <= lem + lbeli
        persen = lem_akhir / BEREDAR[bb]
        # K-24 dividen
        laba = F(LABA_INV[bb][i]) if bb in LABA_INV else F(0)
        po = PAYOUT.get((bb, t), F(0))
        dps = laba * po / BEREDAR[bb]
        div = dps * lem
        div_pdpt = div if m in ('BIAYA', 'NW_LR', 'NW_OCI') else F(0)
        div_pot = div if m == 'EKUITAS' else F(0)
        # K-26 piutang dan kas dividen
        hk = HARI_KAS.get(bb, 0)
        piut_a = piut + div; piut_b = div * hk / D
        piut_akhir = min(piut_a, piut_b)
        kas_div = piut + div - piut_akhir
        # K-27 bagian laba
        bagian = laba * persen if m == 'EKUITAS' else F(0)
        # K-29 bunga surat (atas nilai NW akhir bulan lalu)
        bunga = nw * KUPON.get(bb, 0) / 12
        # nilai dilepas, laba lepas
        if m in ('BIAYA', 'EKUITAS'):
            dilepas = pny * porsi
            sebelum = pny + kap - dilepas + bagian - div_pot
            tp = TERPULIHKAN.get((bb, t))
            penurunan = max(F(0), sebelum - tp) if tp is not None else F(0)
            pny_akhir = sebelum - penurunan
            nw_akhir = F(0); ubah = F(0)
        else:
            dilepas = nw * porsi
            sebelum = F(0); tp = None; penurunan = F(0)
            pny_akhir = F(0)
            nw_akhir = lem_akhir * HARGA_AKHIR[bb][i]
            ubah = nw_akhir - (nw + kap - dilepas)
        laba_lepas = hasil - dilepas if m != 'NW_OCI' else F(0)
        ubah_lr = ubah if m == 'NW_LR' else F(0)
        oci_nw = (ubah + hasil - dilepas) if m == 'NW_OCI' else F(0)
        # K-34 bursa
        bursa = hasil * PORSI_BURSA.get(bb, 0)
        d.update(ang=ang, hb=hb, lbeli=lbeli, akuis=akuis, trans=trans, kap=kap, btrans=btrans, lj=lj, hj=hj, hasil=hasil,
                 porsi=porsi, lem=lem_akhir, persen=persen, laba=laba, po=po, dps=dps, div=div, div_pdpt=div_pdpt,
                 div_pot=div_pot, hk=hk, piut_a=piut_a, piut_b=piut_b, piut=piut_akhir, kas_div=kas_div, bagian=bagian,
                 bunga=bunga, dilepas=dilepas, sebelum=sebelum, tp=tp, penurunan=penurunan, pny=pny_akhir, nw=nw_akhir,
                 ubah=ubah, laba_lepas=laba_lepas, ubah_lr=ubah_lr, oci_nw=oci_nw, bursa=bursa,
                 koreksi_lepas=laba_lepas * PORSI_BURSA.get(bb, 0))
        IV[t][bb] = d
        lem, pny, nw, piut = lem_akhir, pny_akhir, nw_akhir, piut_akhir

# ------------------------------------------------------------------ pinjaman ke entitas anak (K-32), titipan (K-33)
PJ = {t: {} for t in T}
for qq in Q:
    pk, ck = F(POKOK0[qq]), F(CKPN0_Q[qq])
    for t in T:
        cair = F(CAIR_Q.get((qq, t), 0)); lunas = F(LUNAS_Q.get((qq, t), 0))
        assert lunas <= pk + cair
        suku = ACUAN[qq] + MARGIN[qq]
        bunga = pk * suku / 12
        pk_akhir = pk + cair - lunas
        ck_akhir = pk_akhir * CKPN_Q_PCT[qq]
        PJ[t][qq] = dict(pk0=pk, ck0=ck, cair=cair, lunas=lunas, suku=suku, bunga=bunga, pk=pk_akhir, ck=ck_akhir,
                         beban=ck_akhir - ck)
        pk, ck = pk_akhir, ck_akhir
TT = {}
s_ = F(TITIPAN0)
for t in T:
    tr = F(TITIPAN_TERIMA.get(t, 0)); kb = F(TITIPAN_KEMBALI.get(t, 0))
    assert kb <= s_ + tr
    TT[t] = dict(s0=s_, terima=tr, kembali=kb, s=s_ + tr - kb); s_ = TT[t]['s']

# ------------------------------------------------------------------ rekap engine (K-34..K-38)
EN = {}
for i, t in enumerate(T):
    iv = IV[t].values(); pj = PJ[t].values()
    S = lambda k_: sum(d[k_] for d in IV[t].values())
    e = dict(div_pdpt=S('div_pdpt'), div_pot=S('div_pot'), div=S('div'), bagian=S('bagian'), ubah_lr=S('ubah_lr'),
             laba_lepas=S('laba_lepas'), bunga_surat=S('bunga'), penurunan=S('penurunan'), btrans=S('btrans'),
             oci_nw=S('oci_nw'), hasil=S('hasil'), kap=S('kap'), kas_div=S('kas_div'), bursa=S('bursa'),
             koreksi_lepas=S('koreksi_lepas'), pny=S('pny'), nw=S('nw'), piut=S('piut'), pny0=S('pny0'), nw0=S('nw0'),
             piut0=S('piut0'), akuis=S('akuis'), trans=S('trans'))
    e['bunga_anak'] = sum(p['bunga'] for p in pj); e['beban_ckpn'] = sum(p['beban'] for p in pj)
    e['cair'] = sum(p['cair'] for p in pj); e['lunas'] = sum(p['lunas'] for p in pj)
    e['pokok'] = sum(p['pk'] for p in pj); e['ckpn'] = sum(p['ck'] for p in pj)
    e['pokok0'] = sum(p['pk0'] for p in pj); e['ckpn0'] = sum(p['ck0'] for p in pj)
    e['pendukung'] = PENDUKUNG[t]
    e['pphf'] = e['bunga_surat'] * TARIF_FINAL_BUNGA + e['bursa'] * TARIF_FINAL_SAHAM                      # K-34
    e['koreksi'] = (e['penurunan'] + e['beban_ckpn'] - e['div_pdpt'] - e['bagian'] - e['ubah_lr'] - e['bunga_surat']
                    - e['koreksi_lepas'])                                                                      # K-35
    e['pdpt_inv'] = (e['div_pdpt'] + e['bagian'] + e['ubah_lr'] + e['laba_lepas'] + e['bunga_anak'] + e['bunga_surat']
                     - e['penurunan'] - e['beban_ckpn'] - e['btrans'] - e['pendukung'])                       # K-36
    e['posisi'] = POSISI[i]
    e['inv_atas'] = e['pdpt_inv'] * POSISI[i]; e['inv_bawah'] = e['pdpt_inv'] * (1 - POSISI[i])
    e['kas_terima'] = e['kas_div'] + e['bunga_anak'] + e['bunga_surat'] - e['btrans'] - e['pendukung']        # K-38
    e['arus_inv'] = e['hasil'] - e['kap'] - e['cair'] + e['lunas']
    e['inv_total'] = e['pny'] + e['nw'] + e['pokok'] - e['ckpn'] + e['piut']
    e['inv_total0'] = e['pny0'] + e['nw0'] + e['pokok0'] - e['ckpn0'] + e['piut0']
    EN[t] = e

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

# ------------------------------------------------------------------ SDM (K-50..K-58); upah harian nol (K-52)
SD = {t: {} for t in T}
thr_b = {k: F(O['thr'][k]) for k in K}; bon_b = {k: F(O['bonus'][k]) for k in K}
for i, t in enumerate(T):
    nmon = int(t[-2:])
    for k in K:
        dasar = (GP[k] + TJ[k]) * IUPAH[t]
        gaji = HC[k] * dasar * (1 + LEMBUR.get(k, 0))
        upah_hb = F(0)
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
        SD[t][k] = dict(hc=F(HC[k]), dasar=dasar, gaji=gaji, upah_hb=upah_hb, thr=thr, bon=bon,
                        kes=kes, jht=jht, jkk=jkk, jkm=jkm, jp=jp, bpjs=bpjs, tot=tot, ug=ug, ub=ub, thr_aw=thr_aw,
                        thr_bayar=thr_bayar, thr_ak=thr_b[k], bon_aw=bon_aw, bon_ak=bon_b[k], bon_bayar=bon_bayar)

# ------------------------------------------------------------------ laporan
R = {}
st = dict(kas=F(O['kas']), piut={c: F(O['piutang'][c]) for c in C}, ckpn={c: F(O['ckpn'][c]) for c in C},
          akr=F(O['akrual']), ub=F(O['utang_bahan']), ul=F(O['utang_lain']), imb=F(O['imbalan']), ppn=F(O['ppn']),
          pph=F(O['pph']), ki=F(O['pinjaman']['kredit investasi']), rk=F(O['pinjaman']['rekening koran']),
          modal=F(O['modal']), ug={k: F(O['gaji'][k]) for k in K}, ubp={k: F(O['bpjs'][k]) for k in K},
          lsp_ytd=F(0), kor_ytd=F(0), kinv_ytd=F(0), pph_ytd=F(0), prov=F(O['provisi']), pt=F(O['pt']),
          oci=F(O['akum_oci']), ump={c: F(O['um_pelanggan'][c]) for c in C}, umpk=F(O['um_pemasok']),
          tit=F(TITIPAN0), pphf=F(O['pphf']))

def bs_open():
    piut = sum(O['piutang'].values()); ck = sum(O['ckpn'].values())
    mka = piut - ck + O['um_pemasok'] + O['prepaid'] + pos_(F(-O['pphf']))                 # K-95
    mkl = (O['utang_bahan'] + O['utang_lain'] + sum(O['um_pelanggan'].values()) + O['akrual'] + sum(O['thr'].values())
           + sum(O['gaji'].values()) + sum(O['bpjs'].values()) + sum(O['bonus'].values()) + O['imbalan']
           + O['pph'] + O['ppn'] + pos_(F(O['pphf'])) + O['provisi'] + TITIPAN0)                # K-96
    fa = sum(AS[a_][4] - AS[a_][5] for a_ in A)
    inv = (sum(PNY0.values()) + sum(NW0.values()) + sum(POKOK0.values()) - sum(CKPN0_Q.values()) + sum(PIUT0.values()))
    aset = O['kas'] + mka + fa + O['pt'] + inv                                                  # K-102
    liab = mkl + sum(O['pinjaman'].values())
    return dict(mka=F(mka), mkl=F(mkl), aset=F(aset), liab=F(liab), fa=F(fa), inv=F(inv))
OPEN = bs_open()
O['saldo_laba'] = OPEN['aset'] - OPEN['liab'] - O['modal'] - O['akum_oci']
st['sl'] = O['saldo_laba']
prev = dict(mka=OPEN['mka'], mkl=OPEN['mkl'])

for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]; e = EN[t]
    js = JS[t]
    pend = sum(js.values())                                                   # K-16
    # beban pokok (K-37)
    sdm_pabrik = sum(SD[t][k]['tot'] for k in ('LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK'))
    peny_pabrik_reg = sum(FA[t][a_]['peny'] for a_ in A if AS[a_][0] == 'PABRIK')
    peny_pabrik_rou = LS[t]['peny'] if SEWA_TUJUAN == 'PABRIK' else F(0)
    hpp = PORSI_BERSAMA * (sdm_pabrik + peny_pabrik_reg + peny_pabrik_rou)
    # beban penjualan (K-40..K-44)
    kirim = F(0)
    komisi = sum(js[c] * KOMISI_PCT.get(c, 0) for c in C)
    promosi = PROMOSI * I
    listing = sum(F(LISTING.get(c, 0)) for c in C)
    piut = {c: js[c] * (1 + PKENA[c] * TPPN) * DSO[c] / D for c in C}
    ckpn = {c: piut[c] * CKPN_PCT.get(c, 0) for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = peny_tuj(t, 'JUAL')
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck
    # beban umum (K-45)
    ga = {k_: v_ * I for k_, v_ in GA.items()}
    ga_tot = sum(ga.values())
    peny_umum = peny_tuj(t, 'UMUM')
    bersama = BIAYA_BERSAMA * PORSI_ENTITAS
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + IMBAL + PP[t]['amort'] + bersama
    # lain-lain (K-100)
    laba_lepas = sum(FA[t][a_]['laba'] for a_ in A)
    prov_b = F(PROVISI_BEBAN.get(t, 0)); prov_p = F(PROVISI_PAKAI.get(t, 0))
    lain = laba_lepas + LAIN_LAIN.get(t, 0) - prov_b
    ebit = pend - hpp - bj - bu + lain + e['inv_atas']
    peny_reg = sum(FA[t][a_]['peny'] for a_ in A)
    peny_tot = peny_reg + LS[t]['peny']                                       # K-101
    bunga_ki = st['ki'] * BUNGA['kredit investasi'] / 12
    bunga_rk = st['rk'] * BUNGA['rekening koran'] / 12
    keu = bunga_ki + bunga_rk + LS[t]['bunga'] - PDPT_BUNGA
    lsp = ebit - keu + e['inv_bawah']
    # pajak (K-83..K-87)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += KOREKSI; st['kinv_ytd'] += e['koreksi']
    pkp = st['lsp_ytd'] + st['kor_ytd'] + st['kinv_ytd'] - RUGI_FISKAL_AWAL
    pph_ytd = max(F(0), pkp) * TPPH
    pph = pph_ytd - st['pph_ytd']; pph_ytd0 = st['pph_ytd']; st['pph_ytd'] = pph_ytd
    pt = F(PT_SALDO[i]); b_pt = st['pt'] - pt
    pphf = e['pphf']
    lb = lsp - pph - b_pt - pphf
    ukur = F(UKUR_ULANG.get(t, 0)); oci_uk = -ukur
    oci = oci_uk + e['oci_nw']
    # PPN (K-80..K-82)
    ppn_k = sum(js[c] * PKENA[c] for c in C) * TPPN
    dasar_lain = ga_tot + kirim + promosi + listing
    capex = sum(FA[t][a_]['capex'] for a_ in A)
    ppn_m = (dasar_lain + capex) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph29 = F(BAYAR_PPH29.get(t, 0))
    pph_akhir = st['pph'] + pph - PPH25 - pph29
    pphf_akhir = st['pphf'] + pphf - pphf                                     # K-86: disetor sebesar beban
    # modal kerja (K-90..K-96)
    ub = F(0)                                                                 # K-91
    ul = dasar_lain * (1 + TPPN * PMASUK) * DPO_L / D
    akr = ga_tot * HAKR / D
    imb = st['imb'] + IMBAL - PESANGON.get(t, 0) + ukur
    prov = st['prov'] + prov_b - prov_p
    ump = {c: F(UM_PELANGGAN.get(c, [0, 0, 0])[i]) for c in C}; umpk = F(UM_PEMASOK[i])
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    tit = TT[t]['s']
    mka = sum(piut.values()) - sum(ckpn.values()) + umpk + PP[t]['akhir'] + pos_(-pphf_akhir)
    mkl = (ub + ul + sum(ump.values()) + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + pos_(pphf_akhir)
           + prov + tit)
    # arus kas (K-103)
    nonkas_inv = e['pdpt_inv'] - e['kas_terima']
    op = lb + peny_tot + b_pt - laba_lepas - nonkas_inv - (mka - prev['mka']) + (mkl - prev['mkl']) - ukur
    hasil = sum(FA[t][a_]['hasil'] for a_ in A)
    inv = hasil - capex + e['arus_inv']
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
    # kas metode langsung (pemeriksaan terpisah)
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['upah_hb'] - (SD[t][k]['ug'] - st['ug'][k]) +
                  SD[t][k]['bpjs'] - (SD[t][k]['ub'] - st['ubp'][k]) + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    f_ = 1 + TPPN * PMASUK
    masuk = (sum(js[c] * (1 + PKENA[c] * TPPN) for c in C) - (sum(piut.values()) - sum(st['piut'].values()))
             + (sum(ump.values()) - sum(st['ump'].values()))
             + e['kas_div'] + e['bunga_anak'] + e['bunga_surat'] + e['hasil'] + e['lunas'] + TT[t]['terima']
             + hasil + PDPT_BUNGA + LAIN_LAIN.get(t, 0) + cair + setor_modal + max(F(0), rv))
    keluar = (-(ub - st['ub']) + dasar_lain * f_ - (ul - st['ul']) - (akr - st['akr']) + (umpk - st['umpk'])
              + sdm_kas + komisi + bersama + PESANGON.get(t, 0) + prov_p + PP[t]['bayar']
              + capex * f_ + LS[t]['bayar'] + e['pendukung'] + e['btrans'] + e['kap'] + e['cair'] + TT[t]['kembali'] + pphf
              + bunga_ki + bunga_rk + angs + setor + PPH25 + pph29 + div + max(F(0), -rv))
    kas_langsung = st['kas'] + masuk - keluar
    # neraca (K-102)
    fa_h = sum(FA[t][a_]['h'] for a_ in A); fa_ak = sum(FA[t][a_]['ak'] for a_ in A); adp = sum(FA[t][a_]['adp'] for a_ in A)
    ki = st['ki'] + cair - angs; rk = st['rk'] + rv
    modal = st['modal'] + setor_modal
    sl = st['sl'] + lb - div
    akum_oci = st['oci'] + oci
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + pt + e['inv_total']
    liab = mkl + ki + rk + LS[t]['liab']
    ek = modal + sl + akum_oci
    R[t] = dict(js=js, pend=pend, sdm_pabrik=sdm_pabrik, peny_pabrik_reg=peny_pabrik_reg, peny_pabrik_rou=peny_pabrik_rou,
                hpp=hpp, kirim=kirim, komisi=komisi, promosi=promosi, listing=listing, piut=piut, ckpn=ckpn,
                ckpn0=sum(st['ckpn'].values()), piut0=sum(st['piut'].values()), bck=bck, peny_jual=peny_jual, bj=bj, ga=ga,
                ga_tot=ga_tot, bersama=bersama, peny_umum=peny_umum, bu=bu, laba_lepas=laba_lepas,
                prov_b=prov_b, prov_p=prov_p, prov=prov, prov0=st['prov'], lain=lain, ebit=ebit, peny_reg=peny_reg,
                peny_tot=peny_tot, ebitda=ebit + peny_tot, bunga_ki=bunga_ki, bunga_rk=bunga_rk, keu=keu, lsp=lsp,
                lsp_ytd=st['lsp_ytd'], kor_ytd=st['kor_ytd'], kinv_ytd=st['kinv_ytd'], pkp=pkp, pph_ytd=pph_ytd,
                pph_ytd0=pph_ytd0, pph=pph, pt=pt, pt0=st['pt'], b_pt=b_pt, pphf=pphf, pphf_akhir=pphf_akhir, lb=lb,
                ukur=ukur, oci_uk=oci_uk, oci=oci, akum_oci=akum_oci, ppn_k=ppn_k, dasar_lain=dasar_lain, capex=capex,
                ppn_m=ppn_m, setor=setor, ppn_awal=st['ppn'], ppn_akhir=ppn_akhir, pph_awal=st['pph'], pph29=pph29,
                pph_akhir=pph_akhir, ub=ub, ub0=st['ub'], ul=ul, akr=akr, imb=imb, imb0=st['imb'], ump=ump, umpk=umpk,
                thr=thr, bon=bon, ug=ug, ubp=ubp, tit=tit, mka=mka, mkl=mkl, mka0=prev['mka'], mkl0=prev['mkl'],
                nonkas_inv=nonkas_inv, op=op, hasil=hasil, inv=inv, cair=cair, angs=angs, setor_modal=setor_modal, div=div,
                fin0=fin0, kas_pre=kas_pre, sisa_plafon=sisa_plafon, rv=rv, fin=fin, kas0=st['kas'], kas=kas,
                kas_langsung=kas_langsung, masuk=masuk, keluar=keluar, fa_h=fa_h, fa_ak=fa_ak, adp=adp, ki=ki, rk=rk,
                modal=modal, sl=sl, sl0=st['sl'], aset=aset, liab=liab, ek=ek, rou=LS[t]['rou'], liab_sewa=LS[t]['liab'],
                prepaid=PP[t]['akhir'], ki0=st['ki'], rk0=st['rk'], sdm_kas=sdm_kas)
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, ki=ki, rk=rk, sl=sl,
              ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K}, prov=prov, pt=pt, oci=akum_oci,
              ump=ump, umpk=umpk, modal=modal, tit=tit, pphf=pphf_akhir)
    prev = dict(mka=mka, mkl=mkl)

# ------------------------------------------------------------------ pemeriksaan sendiri
def periksa():
    out = []
    for i, t in enumerate(T):
        x = R[t]; e = EN[t]
        out.append((t, 'aset - liabilitas - ekuitas', x['aset'] - x['liab'] - x['ek']))
        out.append((t, 'kas tidak langsung - kas langsung', x['kas'] - x['kas_langsung']))
        out.append((t, 'kas awal + arus kas bersih - kas akhir', x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']))
        out.append((t, 'kontrol K-38: perubahan saldo investasi - (nonkas - arus investasi engine + OCI investasi)',
                    (e['inv_total'] - e['inv_total0']) - (e['pdpt_inv'] - e['kas_terima'] - e['arus_inv'] + e['oci_nw'])))
        for bb in B:
            d = IV[t][bb]
            out.append((t, f'mutasi lembar {bb}', d['lem0'] + d['lbeli'] - d['lj'] - d['lem']))
            out.append((t, f'mutasi penyertaan {bb}', d['pny0'] + (d['kap'] if MET[bb] in ('BIAYA', 'EKUITAS') else 0)
                        - (d['dilepas'] if MET[bb] in ('BIAYA', 'EKUITAS') else 0) + d['bagian'] - d['div_pot'] - d['penurunan'] - d['pny']))
            out.append((t, f'mutasi nilai wajar {bb}', d['nw0'] + (d['kap'] if MET[bb] in ('NW_LR', 'NW_OCI') else 0)
                        - (d['dilepas'] if MET[bb] in ('NW_LR', 'NW_OCI') else 0) + d['ubah'] - d['nw']))
            out.append((t, f'mutasi piutang dividen {bb}', d['piut0'] + d['div'] - d['kas_div'] - d['piut']))
            out.append((t, f'partisi dividen {bb}', d['div'] - d['div_pdpt'] - d['div_pot']))
            assert d['lem'] >= 0 and d['penurunan'] <= max(d['sebelum'], 0) + 0
            assert not (MET[bb] in ('NW_LR', 'NW_OCI') and d['pny'] != 0)
            assert not (MET[bb] in ('BIAYA', 'EKUITAS') and d['nw'] != 0)
        for qq in Q:
            p = PJ[t][qq]
            out.append((t, f'mutasi pokok {qq}', p['pk0'] + p['cair'] - p['lunas'] - p['pk']))
            out.append((t, f'mutasi cadangan {qq}', p['ck0'] + p['beban'] - p['ck']))
        out.append((t, 'mutasi titipan', TT[t]['s0'] + TT[t]['terima'] - TT[t]['kembali'] - TT[t]['s']))
        out.append((t, 'saldo PPh final tetap', x['pphf_akhir'] - O['pphf']))
        assert x['pkp'] > 0, (t, 'PKP harus positif (P15)')
    return out

if __name__ == '__main__':
    for t in T:
        x = R[t]; e = EN[t]
        print('==', t, 'IINF', float(IINF[t]))
        for bb in B:
            d = IV[t][bb]
            print('  ', bb[:22].ljust(22), MET[bb].ljust(7), 'lem', float(d['lem']), 'div', rnd(d['div']), 'piut', rnd(d['piut']),
                  'kasdiv', rnd(d['kas_div']), 'bag', rnd(d['bagian']), 'lepas', rnd(d['laba_lepas']), 'ubah', rnd(d['ubah']),
                  'pen', rnd(d['penurunan']), 'pny', rnd(d['pny']), 'nw', rnd(d['nw']))
        print(' pend', rnd(x['pend']), 'hpp', rnd(x['hpp']), 'bj', rnd(x['bj']), 'bu', rnd(x['bu']), 'lain', rnd(x['lain']),
              'inv_atas', rnd(e['inv_atas']), 'ebit', rnd(x['ebit']), 'keu', rnd(x['keu']), 'inv_bawah', rnd(e['inv_bawah']),
              'lsp', rnd(x['lsp']), 'pph', rnd(x['pph']), 'pphf', rnd(x['pphf']), 'lb', rnd(x['lb']))
        print(' pdpt_inv', rnd(e['pdpt_inv']), 'koreksi', rnd(e['koreksi']), 'pkp', rnd(x['pkp']), 'kas_terima', rnd(e['kas_terima']),
              'arus_inv', rnd(e['arus_inv']), 'oci_nw', rnd(e['oci_nw']))
        print(' kas', rnd(x['kas']), 'op', rnd(x['op']), 'inv', rnd(x['inv']), 'fin0', rnd(x['fin0']), 'kas_pre', rnd(x['kas_pre']),
              'rv', rnd(x['rv']), 'rk', rnd(x['rk']), 'ppn', rnd(x['ppn_akhir']), 'pph_akhir', rnd(x['pph_akhir']),
              'aset', rnd(x['aset']), 'mka', rnd(x['mka']), 'mkl', rnd(x['mkl']))
    print('saldo laba awal', O['saldo_laba'], 'aset awal', OPEN['aset'])
    bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
    print('periksa:', len(periksa()), 'butir; selisih tidak nol =', bad)
