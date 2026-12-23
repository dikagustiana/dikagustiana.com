"""Hitung tangan PRD-80 oleh PENULIS KEBIJAKAN: menghitung semua pos POS-LAPORAN, akun TB, dan POS-RINCI dari KEBIJAKAN.md
(bagian B-E ditulis dari kalimat kebijakan, bukan dari rumus) dan masukan/ apa adanya, lalu membandingkannya dengan keluaran
mesin yang SUDAH dibuat mandor di /tmp/s7/f/PRD-80 (mesin tidak dijalankan di sini).
Kerangka lapis umum disalin dari skenario_prd14/kunci/hitung.py (kunci PRD-14 yang cocok penuh; registry L1/E3/IF identik),
lalu disesuaikan untuk butir bertanda dagger di KEBIJAKAN PRD-80.
Revisi 11: bobot nilai jual atas ton masuk unit (K-24), gas bakar tanpa indeks (K-28), hak ambil-atau-bayar sebagai aset operasi (K-39b),
akun K3_HAK_BAHAN, K3_BEBAN_HAK_BAHAN, BIAYA_DISERAP, dan kontrol TB (O.2).
Pemakaian: python3 -I hitung_tangan.py [folder keluaran mesin]"""
import csv, math, sys
from fractions import Fraction as F

OUT = '/home/claude/backtest/PRD-80'
MAS = OUT + '/masukan'
MES = sys.argv[1] if len(sys.argv) > 1 else '/tmp/s7/f/PRD-80'

def rd(path): return list(csv.DictReader(open(path, encoding='utf-8')))

PER = rd(MAS + '/periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ANG = rd(MAS + '/anggota.csv')
def mem(d): return [r['anggota'] for r in ANG if r['dimensi'] == d]
P, C, S, M, B, J, G, K, A, FAS = (mem(x) for x in 'pcsmbjgkaf')
DEPT = mem('d')[0]; SEWA = mem('l')[0]
ATTR = {(r['dimensi'], r['anggota']): dict(kv.split('=', 1) for kv in r['atribut'].split(';') if kv) for r in ANG}

ISI = {}
for r in rd(MAS + '/isian.csv'):
    ISI.setdefault((r['id'], r['indeks']), {})[r['periode']] = r['nilai']
def num(v):
    try: return F(v)
    except (ValueError, ZeroDivisionError): return v
def ix(*pairs): return '|'.join(f'{d}={v}' for d, v in pairs)
def g(id_, t=None, idx=''):
    """nilai isian; kosong = 0 (K-04)."""
    d = ISI.get((id_, idx))
    if not d: return F(0)
    if t is not None and t in d: return num(d[t])
    if '*' in d: return num(d['*'])
    return F(0)
def kosong(id_, t, idx=''):
    d = ISI.get((id_, idx))
    return not d or (t not in d and '*' not in d)
def gs(id_, idx=''):
    d = ISI.get((id_, idx)); return d.get('*') if d else None

SA = {}
for r in rd(MAS + '/saldo_awal.csv'): SA[(r['id'], r['indeks'])] = F(r['nilai'])
def sa(id_, idx=''): return SA.get((id_, idx), F(0))
TB0 = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}

P_RINGAN, P_TENGAH, P_BERAT, P_UREA, P_JASA = P
C_KOM, C_PEM, C_JASA = C
S_UTAMA, S_BLEND, S_PUPUK = S
M_UMPAN, M_GAS, M_KIMIA = M
J_GAS, J_LIS = J
BASIS = {s: gs('L2.E3.BASIS_UPAH', ix(('s', s))) for s in S}
for s in S: assert BASIS[s] == ATTR[('s', s)]['L2.E3.BASIS_UPAH']
L3 = 'L3.PRD80.'
def g3(nm, t=None, idx=''): return g(L3 + nm, t, idx)

def nxt_t(i): return T[i + 1] if i < len(T) - 1 else T[i]   # K-03
def mi(ym):
    y, m = ym.split('-'); return int(y) * 12 + int(m) - 1

# indeks (K-07), skenario (K-08 kosong)
IINF, IUPAH = {}, {}
a_, b_ = F(1), F(1)
for t in T:
    a_ *= 1 + g('L1.1.INFLASI', t); b_ *= 1 + g('L1.1.NAIK_UPAH', t); IINF[t] = a_; IUPAH[t] = b_
SK = {k: {t: g('L1.17.' + k, t) for t in T} for k in ('SKEN_VOL', 'SKEN_HARGA', 'SKEN_BAHAN', 'SKEN_ENERGI', 'SKEN_UPAH')}
HK = {t: DAYS[t] - g('L1.1.HARI_LIBUR', t) for t in T}
KURS = {t: g('L1.1.KURS', t) for t in T}
# ================================================================== ENGINE E3 + LAPIS KHUSUS (bagian B-E kebijakan)
# ---- K-20 kalender unit, henti, jam tersedia, kapasitas
def henti(s, t): return g3('HENTI_LAIN', t, ix(('s', s))) + g3('HARI_HENTI_TA', t) / DAYS[t]
def jam_tersedia(s, t):
    q = ix(('s', s))
    return HK[t] * g3('SHIFT_PROSES', t, q) * g3('JAM_SHIFT_PROSES', t, q) * g3('LINI_PROSES', t, q) * (1 - henti(s, t))
def kap_bulan(s, t): return jam_tersedia(s, t) * g3('KAP_JAM_PROSES', t, ix(('s', s)))

# ---- K-10 umpan gabungan dan volume jual
def gab(p, t): return g3('GABUNGAN', t, ix(('p', p)))
def umpan_olah(t): return kap_bulan(S_UTAMA, t) * g3('FAKTOR_OPERASI', t) - g3('TARGET_LAIN', t, ix(('p', P_JASA)))
def y_gab(t): return sum(gab(p, t) * g3('HASIL_PCT', t, ix(('p', p))) for p in P)
def vol_dasar(p, t):
    q = ix(('p', p))
    return gab(p, t) * umpan_olah(t) * g3('HASIL_PCT', t, q) + (1 - gab(p, t)) * g3('TARGET_LAIN', t, q)
def vol(p, c, t): return vol_dasar(p, t) * g3('SHARE_KANAL', t, ix(('p', p), ('c', c))) * (1 + SK['SKEN_VOL'][t])
JUAL = {t: {p: sum(vol(p, c, t) for c in C) for p in P} for t in T}

# ---- K-12 harga komersial dan bobot nilai jual relatif (K-24)
def harga_kom(p, t):
    q = ix(('p', p))
    return (g3('HARGA_ACUAN_USD', t, q) + g3('PREMI_USD', t, q)) * KURS[t] * (1 + g3('PENYESUAIAN_HARGA', t, q))
def nrv_p(p, t): return harga_kom(p, t) * (1 + SK['SKEN_HARGA'][t]) - g3('BIAYA_LANJUT', t, ix(('p', p)))
# umpan masuk unit = input produksi K-21 (PR dihitung di K-23; tidak bergantung pada bobot)
def input_gab(t): return sum(gab(p, t) * PR[t][p]['input'] for p in P)
def s_rsv(t): return sum(gab(p, t) * PR[t][p]['input'] * nrv_p(p, t) for p in P)
def bobot_rsv(p, t):
    if not gab(p, t): return F(1)
    sr = s_rsv(t)
    return nrv_p(p, t) / (sr / input_gab(t)) if sr else F(0)
def porsi_utama(p, t): return g3('PORSI_UTAMA', t, ix(('p', p)))
def bobot_utama(p, t): return porsi_utama(p, t) * bobot_rsv(p, t)

# ---- K-21 rute dan rendemen
def lewat(p, s): return gs('L2.E3.TIDAK_LEWAT', ix(('p', p), ('s', s))) != 'YA'
def rend_isi(p, s, t):
    if s == S_UTAMA: return gab(p, t) * y_gab(t) + (1 - gab(p, t))
    if s == S_PUPUK: return porsi_utama(p, t) + (1 - porsi_utama(p, t)) * g3('REND_PUPUK', t)
    if kosong('L2.E3.REND_PCT', t, ix(('p', p), ('s', s))): return None
    return g('L2.E3.REND_PCT', t, ix(('p', p), ('s', s)))
def rend(p, s, t):
    if not lewat(p, s): return F(1)
    r = rend_isi(p, s, t)
    return F(1) if r is None else r
REND = {t: {p: {s: rend(p, s, t) for s in S} for p in P} for t in T}

# ---- K-23 rencana barang jadi + alur massa
PR = {t: {} for t in T}
for p in P:
    awal = sa('L2.E3.STOK_JADI_UNIT', ix(('p', p)))
    for i, t in enumerate(T):
        q = ix(('p', p))
        nxt = JUAL[nxt_t(i)][p]
        target = nxt * g3('DIO_PRODUK', t, q) / DAYS[t]
        hapus = awal * g3('SUSUT_TANGKI', t, q)
        prod = max(F(0), JUAL[t][p] + target + hapus - awal)
        akhir = awal + prod - JUAL[t][p] - hapus
        rantai, uin, uout = {}, {}, {}
        for k_, s in enumerate(S):
            hp = F(1)
            for s2 in S[k_:]: hp *= REND[t][p][s2]
            rantai[s] = prod / hp
            uin[s] = rantai[s] if lewat(p, s) else F(0)
            uout[s] = uin[s] * REND[t][p][s]
        PR[t][p] = dict(awal=awal, jual=JUAL[t][p], target=target, hapus=hapus, prod=prod, akhir=akhir, nxt=nxt,
                        uin=uin, uout=uout, input=rantai[S[0]])
        awal = akhir

# ---- K-22 jam mesin, jam orang, utilisasi (tanpa shift tambahan: cadangan kosong)
def jm_unit(p, s, t):
    if s == S_UTAMA: return g3('JAM_DASAR_UTAMA', t) * bobot_utama(p, t)
    if s == S_PUPUK: return g3('JAM_DASAR_PUPUK', t) * (1 - porsi_utama(p, t))
    return g('L2.E3.JAM_MESIN_UNIT', t, ix(('p', p), ('s', s)))
def jo_unit(p, s, t):
    if s == S_UTAMA: return g3('ORANG_DASAR_UTAMA', t) * bobot_utama(p, t)
    if s == S_PUPUK: return g3('ORANG_DASAR_PUPUK', t) * (1 - porsi_utama(p, t))
    return g('L2.E3.JAM_ORANG_UNIT', t, ix(('p', p), ('s', s)))
KAPN = {t: g3('KAP_NORMAL_PROSES', t) for t in T}
CAP = {}
for t in T:
    avail = {s: jam_tersedia(s, t) for s in S}
    jps = {s: HK[t] * g3('JAM_SHIFT_PROSES', t, ix(('s', s))) * g3('LINI_PROSES', t, ix(('s', s))) * (1 - henti(s, t)) for s in S}
    JMU = {(p, s): jm_unit(p, s, t) for p in P for s in S}
    JOU = {(p, s): jo_unit(p, s, t) for p in P for s in S}
    jm_s = {s: sum(PR[t][p]['uin'][s] * JMU[(p, s)] for p in P) for s in S}
    jo_s = {s: sum(PR[t][p]['uin'][s] * JOU[(p, s)] for p in P) for s in S}
    util = {s: (jm_s[s] / avail[s] if avail[s] != 0 else F(0)) for s in S}
    umax = max(util.values())
    fs = min(F(1), umax / KAPN[t])
    cad = {s: g('L2.E3.SHIFT_CADANGAN', t, ix(('s', s))) for s in S}
    assert not any(cad.values())
    shift = {s: 0 for s in S}; biaya_shift = {s: F(0) for s in S}
    jm_p = {p: sum(PR[t][p]['uin'][s] * JMU[(p, s)] for s in S) for p in P}
    jo_p = {p: sum(PR[t][p]['uin'][s] * JOU[(p, s)] for s in S) for p in P}
    hc = {s: g3('ORANG_LINI', t, ix(('s', s))) * g3('LINI_PROSES', t, ix(('s', s))) * g3('SHIFT_PROSES', t, ix(('s', s))) for s in S}
    CAP[t] = dict(avail=avail, jps=jps, JMU=JMU, JOU=JOU, jm_s=jm_s, jo_s=jo_s, util=util, umax=umax, fs=fs, shift=shift,
                  biaya_shift=biaya_shift, jm_p=jm_p, jo_p=jo_p, jm_tot=sum(jm_p.values()), jo_tot=sum(jo_p.values()),
                  penentu=max(S, key=lambda s: util[s]), hc=hc, kap={s: kap_bulan(s, t) for s in S})

# ---- K-23a/K-23b produk ikutan
def koef_ik(p, b, t): return g3('KOEF_IKUT', t, ix(('p', p), ('b', b)))
def bentuk_pb(t, p, b): return PR[t][p]['uin'][S_UTAMA] * koef_ik(p, b, t)
IK = {t: {} for t in T}
for b in B:
    qb = ix(('b', b))
    su, sv = sa('L2.E3.STOK_IKUTAN_UNIT', qb), sa('L2.E3.SALDO_IKUTAN', qb)
    for i, t in enumerate(T):
        harga = g3('HARGA_IKUT', t, qb) * (1 + SK['SKEN_HARGA'][t])
        bj_pct = g3('BIAYA_JUAL_IKUT', t, qb)
        nrv = harga * (1 - bj_pct)
        per_p = {p: bentuk_pb(t, p, b) for p in P}
        bentuk = sum(per_p.values())
        bentuk_n = sum(bentuk_pb(nxt_t(i), p, b) for p in P)
        masuk = bentuk * nrv
        target = bentuk_n * g3('DIO_IKUT', t, qb) / DAYS[t]
        ju = max(F(0), su + bentuk - target)
        avg = (sv + masuk) / (su + bentuk) if su + bentuk != 0 else F(0)
        hpp = ju * avg
        pdpt = ju * harga
        bjual = pdpt * bj_pct
        IK[t][b] = dict(su=su, sv=sv, harga=harga, nrv=nrv, per_p=per_p, bentuk=bentuk, masuk=masuk, target=target, ju=ju, avg=avg,
                        hpp=hpp, pdpt=pdpt, bjual=bjual, eu=su + bentuk - ju, ev=sv + masuk - hpp)
        su, sv = IK[t][b]['eu'], IK[t][b]['ev']
KREDIT = {t: {p: sum(IK[t][b]['per_p'][p] * IK[t][b]['nrv'] for b in B) for p in P} for t in T}

# ---- K-24..K-27 bahan
def resep_masuk(p, m, t):
    if m == M_UMPAN: return gab(p, t) * bobot_rsv(p, t)
    if m == M_GAS: return g3('RESEP_GAS', t, ix(('p', p)))
    return F(0)
def resep_keluar(p, m, t): return g3('RESEP_KIMIA', t, ix(('p', p))) if m == M_KIMIA else F(0)
def pakai_qty(t, p, m):
    r = PR[t][p]; rw = g3('REWORK_OFFSPEC', t, ix(('p', p)))
    return r['input'] * resep_masuk(p, m, t) * (1 - rw) + r['prod'] * resep_keluar(p, m, t)
def harga_bahan(m, t):
    if m == M_UMPAN: lok, usd = g3('BIAYA_DARAT_UMPAN', t), g3('ACUAN_UMPAN_USD', t) + g3('PREMI_UMPAN_USD', t)
    elif m == M_GAS: lok, usd = F(0), g3('HARGA_GAS_USD', t)
    else: lok, usd = g3('HARGA_KIMIA', t), F(0)
    return (lok + usd * KURS[t]) * (1 + SK['SKEN_BAHAN'][t])
DIO_B = {M_UMPAN: 'DIO_UMPAN', M_KIMIA: 'DIO_KIMIA'}
USE = {t: {(p, m): pakai_qty(t, p, m) for p in P for m in M} for t in T}
BH = {t: {} for t in T}
for m in M:
    sq, sv = sa('L2.E3.STOK_UNIT', ix(('m', m))), sa('L2.E3.SALDO_BAHAN', ix(('m', m)))
    for i, t in enumerate(T):
        use = sum(USE[t][(p, m)] for p in P)
        use_n = sum(USE[nxt_t(i)][(p, m)] for p in P)
        dio = g3(DIO_B[m], t) if m in DIO_B else F(0)
        target = use_n * dio / DAYS[t]
        beli = max(F(0), use + target - sq)
        h = harga_bahan(m, t)
        beli_rp = beli * h
        avg = (sv + beli_rp) / (sq + beli) if sq + beli != 0 else F(0)
        use_rp = use * avg
        BH[t][m] = dict(sq=sq, sv=sv, use=use, target=target, beli=beli, h=h, beli_rp=beli_rp, avg=avg, use_rp=use_rp,
                        eq=sq + beli - use, ev=sv + beli_rp - use_rp)
        sq, sv = BH[t][m]['eq'], BH[t][m]['ev']

# ---- K-28 energi proses
def en_unit(p, s, j, t):
    if s == S_UTAMA and j == J_GAS: return g3('ENERGI_GAS_UTAMA', t) * bobot_utama(p, t)
    if s == S_UTAMA and j == J_LIS: return g3('ENERGI_LISTRIK_UTAMA', t) * bobot_utama(p, t)
    if s == S_PUPUK and j == J_GAS: return g3('ENERGI_GAS_PUPUK', t) * (1 - porsi_utama(p, t))
    return g('L2.E3.ENERGI_UNIT', t, ix(('p', p), ('s', s), ('j', j)))
def harga_en(j, t):
    """harga yang benar-benar dibebankan: gas = USD x kurs tanpa indeks, listrik dan uap = harga dasar x indeks inflasi"""
    return g3('HARGA_GAS_USD', t) * KURS[t] if j == J_GAS else g3('HARGA_LISTRIK_BELI', t) * IINF[t]
EN = {t: {} for t in T}
for t in T:
    for p in P:
        q_j = {j: sum(PR[t][p]['uin'][s] * en_unit(p, s, j, t) for s in S) for j in J}
        rp = sum(q_j[j] * harga_en(j, t) for j in J) * (1 + SK['SKEN_ENERGI'][t])
        EN[t][p] = dict(q=q_j, tot=rp)

# ---- K-39 aset kelolaan engine (katalis, turnaround), K-39b hak ambil-atau-bayar gas, K-39a provisi pembongkaran
EG = {}
kat, ta, top = sa(L3 + 'SALDO_KAT'), sa(L3 + 'SALDO_TA'), sa('L2.E3.SALDO_HAK_BAHAN')
assert top == sa(L3 + 'SALDO_TOP') and kat + ta == sa('L2.E3.SALDO_ASET_LAIN')
aset_e, prov = sa('L2.E3.SALDO_ASET_LAIN'), sa('L2.E3.SALDO_PROVISI_LAIN')
for t in T:
    gas_ambil = BH[t][M_GAS]['use']
    kurang = max(F(0), g3('MIN_GAS_HARIAN', t) * DAYS[t] * g3('MIN_GAS_PCT', t) - gas_ambil)
    bayar = kurang * BH[t][M_GAS]['h']
    hangus = bayar * (1 - g3('PORSI_BISA_DIAMBIL', t))
    am_top = (top + bayar - hangus) * g3('PAKAI_SUSULAN', t) / g3('SISA_SUSULAN', t)
    pasang = g3('KATALIS_PASANG', t)
    am_kat = (kat + pasang) * umpan_olah(t) / g3('KAP_KATALIS', t)
    ta_kap, ta_hapus = g3('TA_BIAYA_KAP', t), g3('TA_HAPUS_SISA', t)
    am_ta = (ta + ta_kap) / g3('SISA_BULAN_TA', t)
    capex = pasang + ta_kap
    depl = am_kat + am_ta + ta_hapus
    kat1, ta1, top1 = kat + pasang - am_kat, ta + ta_kap - am_ta - ta_hapus, top + bayar - hangus - am_top
    aset1 = aset_e + capex - depl
    assert aset1 == kat1 + ta1
    est_nk = g3('ESTIMASI_BONGKAR', t) * g3('FAKTOR_NK', t)
    tambah = max(F(0), est_nk - prov) / g3('SISA_BULAN_ARO', t)
    akresi = prov * g3('TARIF_AKRESI', t)
    real = g3('REALISASI_BONGKAR', t)
    prov1 = prov + tambah + akresi - real
    EG[t] = dict(gas_ambil=gas_ambil, kurang=kurang, bayar=bayar, hangus=hangus, am_top=am_top, beban_hak=am_top + hangus, pasang=pasang, am_kat=am_kat,
                 ta_kap=ta_kap, ta_hapus=ta_hapus, am_ta=am_ta, capex=capex, depl=depl, kat=kat1, ta=ta1, top=top1,
                 aset0=aset_e, aset=aset1, est_nk=est_nk, prov0=prov, tambah=tambah, akresi=akresi, real=real, prov=prov1,
                 peml_ta=g3('TA_BIAYA_BEBAN', t))
    kat, ta, top, aset_e, prov = kat1, ta1, top1, aset1, prov1
# ------------------------------------------------------------------ aset tetap, sewa, prepaid (K-60..K-65)
AS = {}
for a in A:
    q = ix(('a', a))
    AS[a] = dict(tuj=gs('L1.11.TUJUAN', q), umur=int(g('L1.11.UMUR', None, q)), sisa=g('L1.11.NILAI_SISA', None, q),
                 tgl=gs('L1.11.TGL', q), h0=g('L1.11.HARGA_AWAL', None, q), ak0=g('L1.11.AKUM_AWAL', None, q),
                 siap=gs('L1.11.BULAN_SIAP', q), lepas=gs('L1.11.BULAN_LEPAS', q))
    assert AS[a]['tuj'] == ATTR[('a', a)]['L1.11.TUJUAN']
    assert AS[a]['h0'] == sa('L1.11.HARGA', q) and AS[a]['ak0'] == sa('L1.11.AKUM', q)
FA = {t: {} for t in T}
for a in A:
    x = AS[a]; q = ix(('a', a))
    harga, akum, adp = x['h0'], x['ak0'], sa('L1.11.ADP', q)
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=g('L1.11.CAPEX', t, q) if t in ISI.get(('L1.11.CAPEX', q), {}) else F(0),
                 peny=F(0), lepas_h=F(0), lepas_ak=F(0), hasil=F(0), laba=F(0), pindah=F(0))
        if t in ISI.get(('L1.11.HASIL_JUAL', q), {}): d['hasil'] = g('L1.11.HASIL_JUAL', t, q)
        adp += d['capex']
        if x['siap'] == t:
            d['pindah'] = adp; harga += adp; adp = F(0)
        if x['lepas'] == t:
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum)
            harga, akum = F(0), F(0)
        else:
            start = x['tgl'] if x['tgl'] else x['siap']
            if harga > 0 and start and mi(t) >= mi(start) and mi(t) < mi(start) + x['umur']:
                d['peny'] = (harga - x['sisa']) / x['umur']
                akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=x['tuj'])
        FA[t][a] = d
ql = ix(('l', SEWA))
SEWA_TUJ = gs('L1.12.TUJUAN_SEWA', ql); SEWA_MULAI = gs('L1.12.MULAI_SEWA', ql)
SEWA_MASA = int(g('L1.12.MASA_SEWA', None, ql)); SEWA_DISK = g('L1.12.DISKONTO', None, ql)
r_ = SEWA_DISK / 12
LS = {}
liab, rou = sa('L1.12.LIAB_SEWA', ql), sa('L1.12.ROU', ql)
for t in T:
    bayar_isi = g('L1.12.BAYAR_SEWA', t, ql) if t in ISI.get(('L1.12.BAYAR_SEWA', ql), {}) else F(0)
    PV = bayar_isi * (1 - (1 + r_) ** (-SEWA_MASA)) / r_ * (1 + r_)
    d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0), pv=PV)
    if mi(t) >= mi(SEWA_MULAI) and mi(t) < mi(SEWA_MULAI) + SEWA_MASA:
        if t == SEWA_MULAI:
            d['tambah'] = PV; liab += PV; rou += PV
        else:
            d['bunga'] = liab * r_; liab += d['bunga']
        d['bayar'] = bayar_isi; liab -= d['bayar']
        d['peny'] = PV / SEWA_MASA; rou -= d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
    LS[t] = d
PP = {}
pre0 = sa('L1.12.PREPAID_SALDO'); pre = pre0; sisa_awal = pre0
MASA = int(g('L1.12.MASA_MANFAAT')); SISA_MASA = g('L1.12.SISA_MASA_AWAL')
for t in T:
    cic = pre0 / (SISA_MASA if SISA_MASA else MASA)
    am_awal = min(cic, sisa_awal); sisa_awal -= am_awal
    amort = am_awal
    for tb, v in ISI.get(('L1.12.PREPAID_BAYAR', ''), {}).items():
        if mi(t) >= mi(tb) and mi(t) < mi(tb) + MASA: amort += F(v) / MASA
    bayar = g('L1.12.PREPAID_BAYAR', t) if t in ISI.get(('L1.12.PREPAID_BAYAR', ''), {}) else F(0)
    PP[t] = dict(awal=pre, bayar=bayar, amort=amort, am_awal=am_awal, akhir=pre + bayar - amort)
    pre = PP[t]['akhir']

# ------------------------------------------------------------------ SDM (K-50..K-58)
SD = {t: {} for t in T}
thr_b = {k: sa('L1.9.UTANG_THR', ix(('k', k))) for k in K}; bon_b = {k: sa('L1.9.UTANG_BONUS', ix(('k', k))) for k in K}
UPAHVAR = {}
for t in T:
    cap = CAP[t]; up = IUPAH[t] * (1 + SK['SKEN_UPAH'][t])
    harian = sum(cap['jo_s'][s] for s in S if BASIS[s] == 'JAM') * g('L1.9.TARIF_JAM_HARIAN', t) * up
    bor_rinci = {}
    for s in S:
        if BASIS[s] != 'BORONG': continue
        for p in P:
            tp = g('L2.E3.TARIF_BORONG_PRODUK', t, ix(('p', p), ('s', s)))
            tarif = tp if tp else g('L2.E3.TARIF_BORONG', t, ix(('s', s)))
            bor_rinci[(p, s)] = dict(u=PR[t][p]['uout'][s], tarif=tarif, rp=PR[t][p]['uout'][s] * tarif * up)
    borong = sum(v['rp'] for v in bor_rinci.values())
    UPAHVAR[t] = dict(harian=harian, borong=borong, bor_rinci=bor_rinci, tot=harian + borong)
    nmon = int(t[-2:])
    for k in K:
        qk = ix(('k', k))
        hc = g('L1.9.HC_DASAR', t, qk) + g('L1.9.HC_KHUSUS', t, qk)
        dasar = (g('L1.9.GAJI_POKOK', t, qk) + g('L1.9.TUNJANGAN', t, qk)) * up
        gaji = hc * dasar * (1 + g('L1.9.LEMBUR_PCT', t, qk))
        hv = bv = shb = F(0)
        if k == 'LANGSUNG':
            hv, bv = UPAHVAR[t]['harian'], UPAHVAR[t]['borong']; shb = sum(cap['biaya_shift'].values())
        upah_hb = hv + bv + shb
        thr = hc * dasar * g('L1.9.FAKTOR_THR', t, qk) / 12
        bon = hc * dasar * g('L1.9.FAKTOR_BONUS', t, qk) / 12
        def bp(tar, bat):
            bt = g(bat, t); return hc * (min(dasar, bt) if bt else dasar) * g(tar, t)
        kes = bp('L1.9.TARIF_KES', 'L1.9.BATAS_KES'); jht = bp('L1.9.TARIF_JHT', 'L1.9.BATAS_JHT')
        jkk = bp('L1.9.TARIF_JKK', 'L1.9.BATAS_JKK'); jkm = bp('L1.9.TARIF_JKM', 'L1.9.BATAS_JKM'); jp = bp('L1.9.TARIF_JP', 'L1.9.BATAS_JP')
        bpjs = kes + jht + jkk + jkm + jp
        thr_aw = thr_b[k]; thr_bayar = thr_aw + thr if nmon == int(g('L1.9.BULAN_THR', t)) else F(0)
        thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]; bon_bayar = bon_aw + bon if nmon == int(g('L1.9.BULAN_BONUS', t)) else F(0)
        bon_b[k] = bon_aw + bon - bon_bayar
        tot = gaji + upah_hb + thr + bon + bpjs
        ug = (gaji + upah_hb) * g('L1.9.HARI_BAYAR_GAJI', t) / DAYS[t]
        ub = bpjs * g('L1.9.HARI_BAYAR_BPJS', t) / DAYS[t]
        SD[t][k] = dict(hc=hc, dasar=dasar, gaji=gaji, harian=hv, borong=bv, shiftb=shb, upah_hb=upah_hb, thr=thr, bon=bon,
                        kes=kes, jht=jht, jkk=jkk, jkm=jkm, jp=jp, bpjs=bpjs, tot=tot, ug=ug, ub=ub, thr_aw=thr_aw,
                        thr_bayar=thr_bayar, thr_ak=thr_b[k], bon_ak=bon_b[k], bon_bayar=bon_bayar)

# ---- K-29..K-35 biaya produksi
POOL_DASAR = {'listrik pabrik': lambda t: g3('LISTRIK_TETAP', t), 'air dan utilitas': lambda t: g3('AIR_UTILITAS', t),
              'pemeliharaan mesin': lambda t: g3('PEML_RUTIN', t) + g3('TA_BIAYA_BEBAN', t),
              'pemeliharaan bangunan': lambda t: g3('PEML_BANGUNAN', t), 'rumah tangga pabrik': lambda t: g3('LINGKUNGAN_LIMBAH', t),
              'mutu dan sanitasi': lambda t: g3('MUTU_LAB', t), 'asuransi pabrik': lambda t: g3('ASURANSI_PABRIK', t)}
POOL_TARIF_ID = {'listrik pabrik': 'L2.E3.POOL_LISTRIK_TARIF', 'air dan utilitas': 'L2.E3.POOL_AIR_TARIF',
                 'pemeliharaan mesin': 'L2.E3.POOL_PEML_MESIN_TARIF'}
G_GERAK = list(POOL_TARIF_ID)
CO = {t: {} for t in T}
wip_b = {p: sa('L2.E3.SALDO_WIP', ix(('p', p))) for p in P}
fgv_b = {p: sa('L2.E3.SALDO_JADI', ix(('p', p))) for p in P}
for t in T:
    I = IINF[t]; cap = CAP[t]; pb = g('L2.E3.PORSI_BERSAMA', t)
    sken_en = 1 + SK['SKEN_ENERGI'][t]
    peny_pabrik = sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == 'PABRIK') + (LS[t]['peny'] if SEWA_TUJ == 'PABRIK' else 0)
    pool = {'SDM tidak langsung': SD[t]['TIDAK_LANGSUNG']['tot'] * pb, 'staf pabrik': SD[t]['STAF_PABRIK']['tot'] * pb,
            'penyusutan pabrik': peny_pabrik * pb}
    for g_, f_ in POOL_DASAR.items():
        pool[g_] = f_(t) * I * (sken_en if g_ == 'listrik pabrik' else 1)
    gerak = {g_: g(POOL_TARIF_ID[g_], t) * cap['jm_tot'] * I * (sken_en if g_ == 'listrik pabrik' else 1) for g_ in G_GERAK}
    gerak_tot = sum(gerak.values())
    ovh_gerak = {p: gerak_tot * cap['jm_p'][p] / cap['jm_tot'] for p in P}
    basis = {}
    for g_ in G:
        if g_ in ('SDM tidak langsung', 'staf pabrik', 'rumah tangga pabrik'): basis[g_] = cap['jo_p']
        elif g_ == 'pemeliharaan bangunan': basis[g_] = {p: g('L2.E3.LUAS_PRODUK', t, ix(('p', p))) for p in P}
        elif g_ == 'mutu dan sanitasi': basis[g_] = {p: PR[t][p]['prod'] for p in P}
        else: basis[g_] = cap['jm_p']
    var = {g_: pool[g_] * g('L2.E3.POOL_VAR_PCT', t, ix(('g', g_))) for g_ in G}
    tet = {g_: pool[g_] - var[g_] for g_ in G}
    serap = {g_: tet[g_] * cap['fs'] for g_ in G}
    idle = sum(tet[g_] - serap[g_] for g_ in G)
    for g_ in G: assert sum(basis[g_].values()) != 0
    alok = {p: {g_: (var[g_] + serap[g_]) * basis[g_][p] / sum(basis[g_].values()) for g_ in G} for p in P}
    Lg = SD[t]['LANGSUNG']
    upah = {p: Lg['tot'] * pb * cap['jo_p'][p] / cap['jo_tot'] for p in P}
    for p in P:
        bahan_m = {m: USE[t][(p, m)] * BH[t][m]['avg'] for m in M}
        bahan = sum(bahan_m.values())
        ovh_alok = sum(alok[p].values())
        ovh = ovh_alok + ovh_gerak[p]
        biaya = bahan + upah[p] + EN[t][p]['tot'] + ovh - KREDIT[t][p]
        wip1 = biaya * g3('HARI_WIP_P', t, ix(('p', p))) / DAYS[t]
        sel = biaya + wip_b[p] - wip1
        rr = PR[t][p]
        cpp = (fgv_b[p] + sel) / (rr['awal'] + rr['prod']) if rr['awal'] + rr['prod'] != 0 else F(0)
        hpp = rr['jual'] * cpp; afk = rr['hapus'] * cpp
        fg1 = fgv_b[p] + sel - hpp - afk
        CO[t][p] = dict(bahan=bahan, bahan_m=bahan_m, upah=upah[p], en=EN[t][p]['tot'], ovh=ovh, ovh_alok=ovh_alok,
                        ovh_gerak=ovh_gerak[p], alok=alok[p], kredit=KREDIT[t][p], biaya=biaya, wip0=wip_b[p], wip1=wip1,
                        sel=sel, fg0=fgv_b[p], cpp=cpp, hpp=hpp, afk=afk, fg1=fg1)
        wip_b[p] = wip1; fgv_b[p] = fg1
    CO[t]['_'] = dict(pool=pool, gerak=gerak, gerak_tot=gerak_tot, var=var, tet=tet, serap=serap, idle=idle, basis=basis,
                      peny_pabrik=peny_pabrik)

# ---- K-12..K-14 harga kanal pemerintah (subsidi dari biaya per unit bulan itu), pendapatan neto
def het_kosong(p, t): return kosong(L3 + 'HET', t, ix(('p', p)))
def subsidi_ton(p, t):
    if het_kosong(p, t): return F(0)
    return max(F(0), CO[t][p]['cpp'] * (1 + g3('MARGIN_SUBSIDI', t, ix(('p', p)))) - g3('HET', t, ix(('p', p))))
def harga_pem(p, t):
    return F(0) if het_kosong(p, t) else g3('HET', t, ix(('p', p))) + subsidi_ton(p, t)
def porsi_sub(p, t):
    if het_kosong(p, t): return F(0)
    h = harga_pem(p, t)
    return subsidi_ton(p, t) / h if h else F(0)
def harga(p, c, t):
    if c == C_KOM: return harga_kom(p, t)
    if c == C_PEM: return harga_pem(p, t)
    return g3('TARIF_OLAH', t) if p == P_JASA else g('L2.E3.HARGA', t, ix(('p', p), ('c', c)))
def diskon_pct(p, c, t): return g3('DISKON_VOLUME', t, ix(('p', p))) if c == C_KOM else g('L2.E3.DISKON_PCT', t, ix(('p', p), ('c', c)))
def klaim_pct(p, c, t):
    if c == C_KOM: return g3('KLAIM_MUTU', t, ix(('p', p)))
    if c == C_PEM: return g3('KOREKSI_VERIF', t, ix(('p', p))) * porsi_sub(p, t)
    return g('L2.E3.KLAIM_PCT', t, ix(('p', p), ('c', c)))
REV = {}
for t in T:
    rev = {}
    for p in P:
        for c in C:
            v = vol(p, c, t); h = harga(p, c, t) * (1 + SK['SKEN_HARGA'][t]); kot = v * h
            pot = kot * diskon_pct(p, c, t); kl = kot * klaim_pct(p, c, t)
            ret = g('L2.E3.RETUR_PCT', t, ix(('p', p), ('c', c))) * (kot - pot)
            rev[(p, c)] = dict(v=v, h=h, kot=kot, pot=pot, kl=kl, ret=ret, neto=kot - pot - kl - ret)
    REV[t] = rev
# ---- K-44a beban distribusi (beban penjualan khusus engine)
DIST = {t: {c: g3('ONGKOS_DIST', t, ix(('c', c))) * sum(REV[t][(p, c)]['v'] for p in P) for c in C} for t in T}
# ------------------------------------------------------------------ penjualan, beban, pajak, kas
GA_ID = ['L1.10.SEWA_KANTOR_DASAR', 'L1.10.UTIL_KANTOR_DASAR', 'L1.10.KOMUNIKASI_DASAR', 'L1.10.ATK_DASAR',
         'L1.10.PERJALANAN_DASAR', 'L1.10.PROFESIONAL_DASAR', 'L1.10.IZIN_DASAR', 'L1.10.ASURANSI_DASAR', 'L1.10.TI_DASAR',
         'L1.10.PEML_KANTOR_DASAR', 'L1.10.REPRESENTASI_DASAR', 'L1.10.SUMBANGAN_DASAR', 'L1.10.BANK_DASAR', 'L1.10.LAIN_UMUM_DASAR']
GA_AKUN = {id_: 'GA_' + id_.split('.')[2].replace('_DASAR', '') for id_ in GA_ID}
TPPN = g('L1.13.TARIF_PPN'); PMASUK = g('L1.13.PORSI_PPN_MASUKAN'); TPPH = g('L1.13.TARIF_PPH')
KI, RK = FAS
for f_ in FAS: assert gs('L1.12.JENIS', ix(('f', f_))) == ATTR[('f', f_)]['L1.12.JENIS']
assert gs('L1.12.JENIS', ix(('f', KI))) == 'BERJANGKA' and gs('L1.12.JENIS', ix(('f', RK))) == 'REVOLVER'

O = dict(kas=sa('L1.15.KAS'), piut={c: sa('L1.14.PIUTANG', ix(('c', c))) for c in C},
         ckpn={c: sa('L1.14.CKPN_SALDO', ix(('c', c))) for c in C},
         bahan=sum(sa('L2.E3.SALDO_BAHAN', ix(('m', m))) for m in M), wip=sum(sa('L2.E3.SALDO_WIP', ix(('p', p))) for p in P),
         fg=sum(sa('L2.E3.SALDO_JADI', ix(('p', p))) for p in P), ikv=sum(sa('L2.E3.SALDO_IKUTAN', ix(('b', b))) for b in B), aset_e=sa('L2.E3.SALDO_ASET_LAIN'), hak=sa('L2.E3.SALDO_HAK_BAHAN'), prov_e=sa('L2.E3.SALDO_PROVISI_LAIN'),
         prepaid=pre0, akrual=sa('L1.12.AKRUAL'), provisi=sa('L1.12.PROVISI'), ub=sa('L1.14.UTANG_BAHAN'), ul=sa('L1.14.UTANG_LAIN'),
         gaji={k: sa('L1.9.UTANG_GAJI', ix(('k', k))) for k in K}, bpjs={k: sa('L1.9.UTANG_BPJS', ix(('k', k))) for k in K},
         thr={k: sa('L1.9.UTANG_THR', ix(('k', k))) for k in K}, bonus={k: sa('L1.9.UTANG_BONUS', ix(('k', k))) for k in K},
         imbalan=sa('L1.9.LIAB_IMBALAN'), ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'), dt=sa('L1.13.PAJAK_TANGGUHAN_SALDO'),
         modal=sa('L1.13.MODAL'), sl=sa('L1.13.SALDO_LABA'), oci=sa('L1.13.AKUM_OCI'),
         ki=sa('L1.12.PINJAMAN', ix(('f', KI))), rk=sa('L1.12.PINJAMAN', ix(('f', RK))),
         fa=sum(AS[a]['h0'] - AS[a]['ak0'] for a in A), adp=sum(sa('L1.11.ADP', ix(('a', a))) for a in A),
         rou=sa('L1.12.ROU', ql), liab_sewa=sa('L1.12.LIAB_SEWA', ql))
O['mka'] = sum(O['piut'].values()) - sum(O['ckpn'].values()) + O['bahan'] + O['wip'] + O['fg'] + O['ikv'] + O['prepaid'] + O['hak']
O['mkl'] = (O['ub'] + O['ul'] + O['akrual'] + sum(O['thr'].values()) + sum(O['gaji'].values()) + sum(O['bpjs'].values())
            + sum(O['bonus'].values()) + O['imbalan'] + O['pph'] + O['ppn'] + O['provisi'] + O['prov_e'])
O['aset'] = O['kas'] + O['mka'] + O['fa'] + O['adp'] + O['rou'] + O['dt'] + O['aset_e']
O['liab'] = O['mkl'] + O['ki'] + O['rk'] + O['liab_sewa']
O['ek'] = O['modal'] + O['sl'] + O['oci']

R = {}
st = dict(kas=O['kas'], piut=dict(O['piut']), ckpn=dict(O['ckpn']), akr=O['akrual'], ub=O['ub'], ul=O['ul'], imb=O['imbalan'],
          ppn=O['ppn'], pph=O['pph'], ki=O['ki'], rk=O['rk'], modal=O['modal'], sl=O['sl'], dt=O['dt'], prov=O['provisi'],
          ug=dict(O['gaji']), ubp=dict(O['bpjs']), lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0))
prev = dict(mka=O['mka'], mkl=O['mkl'])
for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]
    rev = REV[t]; eg = EG[t]
    neto_c = {c: sum(rev[(p, c)]['neto'] for p in P) for c in C}
    pd_ik = sum(IK[t][b]['pdpt'] for b in B)
    pend = sum(neto_c.values()) + pd_ik
    hpp_p = sum(CO[t][p]['hpp'] for p in P); afk = sum(CO[t][p]['afk'] for p in P); idle = CO[t]['_']['idle']
    hpp_ik = sum(IK[t][b]['hpp'] for b in B)
    hpp = hpp_p + idle + afk + hpp_ik + eg['depl'] + eg['beban_hak'] + eg['tambah']
    vol_c = {c: sum(rev[(p, c)]['v'] for p in P) for c in C}
    kirim = sum(vol_c[c] * g('L1.8.KIRIM_UNIT', t, ix(('c', c))) for c in C)
    komisi = sum(neto_c[c] * g('L1.8.KOMISI_PCT', t, ix(('c', c))) for c in C)
    promosi = g('L1.8.PROMOSI_DASAR', t) * I
    listing = sum(g('L1.8.LISTING', t, ix(('c', c))) for c in C)
    olah_ik = sum(IK[t][b]['bjual'] for b in B) + sum(DIST[t].values())
    pk = {c: g('L1.13.PORSI_KENA_PPN', t, ix(('c', c))) for c in C}
    piut = {c: neto_c[c] * (1 + pk[c] * TPPN) * g('L1.14.DSO', t, ix(('c', c))) / D for c in C}
    ckpn = {c: piut[c] * g('L1.14.CKPN_PCT', t, ix(('c', c))) for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == 'JUAL') + (LS[t]['peny'] if SEWA_TUJ == 'JUAL' else 0)
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + olah_ik
    ga = {id_: g(id_, t, ix(('d', DEPT))) * I for id_ in GA_ID}
    ga_tot = sum(ga.values())
    peny_umum = sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == 'UMUM') + (LS[t]['peny'] if SEWA_TUJ == 'UMUM' else 0)
    imbal = g('L1.9.IMBALAN_KERJA', t); pesangon = g('L1.9.BAYAR_PESANGON', t) if t in ISI.get(('L1.9.BAYAR_PESANGON', ''), {}) else F(0)
    ukur = g('L1.9.UKUR_ULANG', t) if t in ISI.get(('L1.9.UKUR_ULANG', ''), {}) else F(0)
    jasa = g('L1.18.BIAYA_BERSAMA', t) * g('L1.18.PORSI_ENTITAS', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + imbal + PP[t]['amort'] + jasa
    laba_lepas = sum(FA[t][a]['laba'] for a in A)
    lain_in = g('L1.15.LAIN_LAIN', t) if t in ISI.get(('L1.15.LAIN_LAIN', ''), {}) else F(0)
    prov_beban = g('L1.12.PROVISI_BEBAN', t)
    lain = laba_lepas + lain_in - prov_beban
    ebit = pend - hpp - bj - bu + lain
    peny_tot = sum(FA[t][a]['peny'] for a in A) + LS[t]['peny'] + eg['depl']
    bunga_ki = st['ki'] * g('L1.12.BUNGA_PCT', t, ix(('f', KI))) / 12
    bunga_rk = st['rk'] * g('L1.12.BUNGA_PCT', t, ix(('f', RK))) / 12
    pdpt_bunga = g('L1.15.PDPT_BUNGA', t) if t in ISI.get(('L1.15.PDPT_BUNGA', ''), {}) else F(0)
    keu = bunga_ki + bunga_rk + LS[t]['bunga'] + eg['akresi'] - pdpt_bunga
    lsp = ebit - keu
    kor = g('L1.13.KOREKSI', t) if t in ISI.get(('L1.13.KOREKSI', ''), {}) else F(0)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += kor
    pkp = st['lsp_ytd'] + st['kor_ytd'] - g('L1.13.RUGI_FISKAL_AWAL', t)
    pph_ytd = max(F(0), pkp) * TPPH
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    dt_akhir = g('L1.13.PAJAK_TANGGUHAN_SALDO', t) if ('L1.13.PAJAK_TANGGUHAN_SALDO', '') in ISI else st['dt']
    pt = st['dt'] - dt_akhir
    lb = lsp - pph - pt
    oci = -ukur
    # PPN (K-80..K-82)
    ppn_k = sum(neto_c[c] * pk[c] for c in C) * TPPN + pd_ik * TPPN
    beli_b = sum(BH[t][m]['beli_rp'] for m in M)
    pool_tunai = sum(CO[t]['_']['pool'][g_] for g_ in POOL_DASAR) + CO[t]['_']['gerak_tot']
    energi = sum(EN[t][p]['tot'] for p in P)
    dasar_lain = ga_tot + pool_tunai + energi + kirim + promosi + listing + olah_ik
    capex = sum(FA[t][a]['capex'] for a in A)
    ppn_m = (beli_b + dasar_lain + capex + eg['capex'] + eg['bayar']) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph25 = g('L1.13.PPH25', t) if t in ISI.get(('L1.13.PPH25', ''), {}) else F(0)
    pph29 = g('L1.13.BAYAR_PPH29', t) if t in ISI.get(('L1.13.BAYAR_PPH29', ''), {}) else F(0)
    pph_akhir = st['pph'] + pph - pph25 - pph29
    # modal kerja (K-90..K-96)
    ub = beli_b * (1 + TPPN * PMASUK) * g('L1.14.DPO_BAHAN', t) / D
    ul = dasar_lain * (1 + TPPN * PMASUK) * g('L1.14.DPO_LAIN', t) / D
    akr = (ga_tot + pool_tunai + energi) * g('L1.12.HARI_AKRUAL', t) / D
    imb = st['imb'] + imbal - pesangon + ukur
    prov = st['prov'] + prov_beban - g('L1.12.PROVISI_PAKAI', t)
    pers_b = sum(BH[t][m]['ev'] for m in M); pers_w = sum(CO[t][p]['wip1'] for p in P); pers_j = sum(CO[t][p]['fg1'] for p in P)
    pers_i = sum(IK[t][b]['ev'] for b in B)
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    um_pel = sum(g('L1.14.UM_PELANGGAN', t, ix(('c', c))) for c in C); um_pem = g('L1.14.UM_PEMASOK', t)
    mka = sum(piut.values()) - sum(ckpn.values()) + pers_b + pers_w + pers_j + pers_i + um_pem + PP[t]['akhir'] + eg['top']
    mkl = ub + ul + um_pel + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + prov + eg['prov']
    # arus kas (K-103)
    op = lb + peny_tot + pt - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl']) - ukur
    hasil = sum(FA[t][a]['hasil'] for a in A)
    inv = hasil - capex - eg['capex']
    cair = sum(g('L1.12.CAIR', t, ix(('f', f_))) for f_ in FAS)
    angs = g('L1.12.ANGSURAN', t, ix(('f', KI))) if t in ISI.get(('L1.12.ANGSURAN', ix(('f', KI))), {}) else F(0)
    setor_modal = g('L1.13.SETOR_MODAL', t)
    dividen = g('L1.13.DIVIDEN', t) if t in ISI.get(('L1.13.DIVIDEN', ''), {}) else F(0)
    fin0 = cair - angs - LS[t]['pokok'] + setor_modal - dividen
    kas_pre = st['kas'] + op + inv + fin0
    KAS_MIN = g('L1.12.KAS_MIN', t); PLAFON = g('L1.12.PLAFON', t, ix(('f', RK)))
    if kas_pre < KAS_MIN: rv = min(KAS_MIN - kas_pre, PLAFON - st['rk'])
    else: rv = -min(kas_pre - KAS_MIN, st['rk'])
    fin = fin0 + rv
    kas = kas_pre + rv
    # kas metode langsung (pemeriksaan independen)
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['upah_hb'] - (SD[t][k]['ug'] - st['ug'][k]) +
                  SD[t][k]['bpjs'] - (SD[t][k]['ub'] - st['ubp'][k]) + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    masuk = (sum(neto_c[c] * (1 + pk[c] * TPPN) for c in C) - (sum(piut.values()) - sum(st['piut'].values()))
             + pd_ik * (1 + TPPN) + hasil + pdpt_bunga + lain_in + max(F(0), rv))
    keluar = (beli_b * (1 + TPPN * PMASUK) - (ub - st['ub']) + dasar_lain * (1 + TPPN * PMASUK) - (ul - st['ul']) - (akr - st['akr'])
              + komisi + sdm_kas + pesangon + PP[t]['bayar'] + (capex + eg['capex'] + eg['bayar']) * (1 + TPPN * PMASUK) + eg['real'] + LS[t]['bayar'] + jasa
              + bunga_ki + bunga_rk + angs + setor + pph25 + pph29 + dividen + max(F(0), -rv))
    kas_langsung = st['kas'] + masuk - keluar
    assert kas_langsung == kas, (t, float(kas_langsung - kas))
    fa_h = sum(FA[t][a]['h'] for a in A); fa_ak = sum(FA[t][a]['ak'] for a in A); adp = sum(FA[t][a]['adp'] for a in A)
    ki = st['ki'] + g('L1.12.CAIR', t, ix(('f', KI))) - angs; rk = st['rk'] + rv
    sl = st['sl'] + lb - dividen
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + dt_akhir + eg['aset']
    liab = mkl + ki + rk + LS[t]['liab']
    ek = st['modal'] + setor_modal + sl + O['oci']
    assert abs(aset - liab - ek) < F(1, 1000), (t, float(aset - liab - ek))
    R[t] = dict(rev=rev, neto_c=neto_c, pd_ik=pd_ik, pend=pend, hpp_p=hpp_p, idle=idle, afk=afk, hpp_ik=hpp_ik, hpp=hpp,
                vol_c=vol_c, kirim=kirim, komisi=komisi, promosi=promosi, listing=listing, olah_ik=olah_ik, piut=piut,
                ckpn=ckpn, ckpn0=sum(st['ckpn'].values()), piut0=sum(st['piut'].values()), bck=bck, peny_jual=peny_jual,
                bj=bj, ga=ga, ga_tot=ga_tot, peny_umum=peny_umum, imbal=imbal, pesangon=pesangon, jasa=jasa, bu=bu,
                laba_lepas=laba_lepas, lain_in=lain_in, prov_beban=prov_beban, lain=lain, ebit=ebit,
                peny_tot=peny_tot, ebitda=ebit + peny_tot, bunga_ki=bunga_ki, bunga_rk=bunga_rk, pdpt_bunga=pdpt_bunga,
                keu=keu, lsp=lsp, kor=kor, pkp=pkp, pph_ytd=pph_ytd, pph=pph, pt=pt, dt=dt_akhir, lb=lb, oci=oci,
                ppn_k=ppn_k, beli_b=beli_b, pool_tunai=pool_tunai, energi=energi,
                dasar_lain=dasar_lain, capex=capex, ppn_m=ppn_m, setor=setor, ppn_awal=st['ppn'], ppn_akhir=ppn_akhir,
                pph25=pph25, pph29=pph29, pph_awal=st['pph'], pph_akhir=pph_akhir, ub=ub, ul=ul, akr=akr, imb=imb, prov=prov,
                pers_b=pers_b, pers_w=pers_w, pers_j=pers_j, pers_i=pers_i, thr=thr, bon=bon, ug=ug, ubp=ubp, mka=mka, mkl=mkl,
                mka0=prev['mka'], mkl0=prev['mkl'], op=op, hasil=hasil, inv=inv, cair=cair, angs=angs, dividen=dividen,
                fin0=fin0, kas_pre=kas_pre, rv=rv, fin=fin, kas0=st['kas'], kas=kas, kas_langsung=kas_langsung,
                fa_h=fa_h, fa_ak=fa_ak, adp=adp, ki=ki, rk=rk, sl=sl, sl0=st['sl'], aset=aset, liab=liab, ek=ek,
                rou=LS[t]['rou'], liab_sewa=LS[t]['liab'], prepaid=PP[t]['akhir'], ki0=st['ki'], rk0=st['rk'],
                sdm_kas=sdm_kas, imb0=st['imb'], KAS_MIN=KAS_MIN, PLAFON=PLAFON, setor_modal=setor_modal)
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, ki=ki, rk=rk, sl=sl,
              dt=dt_akhir, prov=prov, modal=st['modal'] + setor_modal,
              ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K})
    prev = dict(mka=mka, mkl=mkl)

# ================================================================== banding lawan keluaran mesin
def kunci_laporan(t):
    x = R[t]
    return {'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': x['pt'], 'L1.13.UTANG_PPH': x['pph_akhir'],
        'L1.13.PPH_FINAL': 0, 'L1.13.SALDO_PPH_FINAL': 0, 'L1.13.PPN_KELUARAN': x['ppn_k'], 'L1.13.DASAR_BELI_LAIN': x['dasar_lain'],
        'L1.13.PPN_MASUKAN': x['ppn_m'], 'L1.13.SETOR_PPN': x['setor'], 'L1.13.SALDO_PPN': x['ppn_akhir'],
        'L1.13.OCI_UKUR_ULANG': x['oci'], 'L1.13.OCI_LINDUNG': 0, 'L1.13.OCI': x['oci'], 'L1.13.AKUM_OCI': O['oci'],
        'L1.13.MODAL': O['modal'], 'L1.13.SALDO_LABA': x['sl'],
        'L1.15.PENDAPATAN': x['pend'], 'L1.15.HPP': x['hpp'], 'L1.15.LABA_KOTOR': x['pend'] - x['hpp'],
        'L1.15.BEBAN_JUAL': x['bj'], 'L1.15.BEBAN_UMUM': x['bu'], 'L1.15.LAIN': x['lain'], 'L1.15.EBIT': x['ebit'],
        'L1.15.PENY_TOTAL': x['peny_tot'], 'L1.15.EBITDA': x['ebitda'], 'L1.15.KEUANGAN': x['keu'], 'L1.15.LSP': x['lsp'],
        'L1.15.LABA_BERSIH': x['lb'], 'L1.15.LABA_KOMPREHENSIF': x['lb'] + x['oci'], 'L1.15.KAS': x['kas'], 'L1.15.MK_ASET': x['mka'],
        'L1.15.MK_LIAB': x['mkl'], 'L1.15.TOTAL_ASET': x['aset'], 'L1.15.TOTAL_LIAB': x['liab'], 'L1.15.EKUITAS': x['ek'],
        'L1.15.AK_OPERASI': x['op'], 'L1.15.AK_INVESTASI': x['inv'], 'L1.15.AK_PENDANAAN_DASAR': x['fin0'],
        'L1.15.AK_PENDANAAN': x['fin'], 'L1.15.ARUS_KAS_BERSIH': x['op'] + x['inv'] + x['fin']}

def arus_lr(t):
    x = R[t]; c_ = CO[t]['_']; eg = EG[t]
    sd = lambda key: sum(SD[t][k][key] for k in K)
    d = {'PENJUALAN': -sum(v['kot'] for v in x['rev'].values()), 'POTONGAN': sum(v['pot'] for v in x['rev'].values()),
        'KLAIM': sum(v['kl'] for v in x['rev'].values()), 'RETUR': sum(v['ret'] for v in x['rev'].values()),
        'PDPT_SAMPINGAN': -x['pd_ik'], 'HPP': x['hpp_p'], 'AFKIR': x['afk'], 'IDLE': x['idle'], 'VARIANS': 0, 'HPP_IKUTAN': x['hpp_ik'],
        'ENERGI': x['energi'],
        'OVH_LISTRIK': c_['pool']['listrik pabrik'] + c_['gerak']['listrik pabrik'],
        'OVH_AIR': c_['pool']['air dan utilitas'] + c_['gerak']['air dan utilitas'],
        'OVH_PEML_MESIN': c_['pool']['pemeliharaan mesin'] + c_['gerak']['pemeliharaan mesin'],
        'OVH_PEML_BANG': c_['pool']['pemeliharaan bangunan'], 'OVH_RT_PABRIK': c_['pool']['rumah tangga pabrik'],
        'OVH_MUTU': c_['pool']['mutu dan sanitasi'], 'OVH_ASURANSI_PABRIK': c_['pool']['asuransi pabrik'],
        'GAJI_POKOK': sd('gaji'), 'UPAH_HARIAN': SD[t]['LANGSUNG']['upah_hb'], 'THR': sd('thr'), 'BONUS': sd('bon'),
        'BPJS_KES': sd('kes'), 'BPJS_JHT': sd('jht'), 'BPJS_JKK': sd('jkk'), 'BPJS_JKM': sd('jkm'), 'BPJS_JP': sd('jp'),
        'IMBALAN': x['imbal'], 'PENY': sum(FA[t][a]['peny'] for a in A), 'PENY_ROU': LS[t]['peny'],
        'KIRIM': x['kirim'], 'KOMISI': x['komisi'], 'PROMOSI': x['promosi'], 'LISTING': x['listing'], 'CKPN_BEBAN': x['bck'],
        'JUAL_KHUSUS': x['olah_ik'], 'AMORT_PREPAID': PP[t]['amort'], 'JASA_MANAJEMEN': x['jasa'], 'LABA_JUAL_ASET': -x['laba_lepas'],
        'LAIN_LAIN': -x['lain_in'], 'PROVISI_BEBAN': x['prov_beban'], 'PDPT_BUNGA': -x['pdpt_bunga'],
        'BUNGA_BANK': x['bunga_ki'] + x['bunga_rk'], 'BUNGA_SEWA': LS[t]['bunga'], 'PAJAK_KINI': x['pph'], 'PAJAK_TANGGUHAN': x['pt'],
        'K3_DEPLESI': eg['depl'], 'K3_BEBAN_HAK_BAHAN': eg['beban_hak'],
        'BIAYA_DISERAP': -sum(CO[t][p]['upah'] + CO[t][p]['en'] + CO[t][p]['ovh'] for p in P), 'K3_BEBAN_PROVISI': eg['tambah'], 'K3_AKRESI': eg['akresi'], 'SELISIH_KURS': 0, 'K3_ROYALTI': 0,
        'BEBAN_NRV': 0, 'PPH_FINAL': 0, 'DERIVATIF_LR': 0}
    for id_ in GA_ID: d[GA_AKUN[id_]] = x['ga'][id_]
    return d

def rinci_semua(t):
    """semua pos engine/lapis khusus yang dihitung tangan: {(id, indeks): nilai}"""
    cap = CAP[t]; c_ = CO[t]['_']; x = R[t]; eg = EG[t]
    H = {}
    def put(id_, idx, v): H[(id_, idx)] = v
    for s in S:
        qs = ix(('s', s))
        put('L2.E3.HENTI_PCT', qs, henti(s, t)); put('L2.E3.JAM_TERSEDIA', qs, cap['avail'][s]); put('L2.E3.KAP_BULAN', qs, cap['kap'][s])
        put('L2.E3.JAM_MESIN', qs, cap['jm_s'][s]); put('L2.E3.JAM_ORANG', qs, cap['jo_s'][s]); put('L2.E3.UTILISASI', qs, cap['util'][s])
        put('L2.E3.SHIFT_AKTIF', qs, 0); put('L2.E3.BIAYA_SHIFT', qs, 0); put('L2.E3.HC_STASIUN', qs, cap['hc'][s])
        for p in P:
            q = ix(('p', p), ('s', s))
            put('L2.E3.INPUT_STASIUN', q, PR[t][p]['uin'][s]); put('L2.E3.OUTPUT_STASIUN', q, PR[t][p]['uout'][s])
            put('L2.E3.REND_EF', q, REND[t][p][s]); put('L2.E3.JAM_MESIN_UNIT', q, cap['JMU'][(p, s)])
            put('L2.E3.JAM_ORANG_UNIT', q, cap['JOU'][(p, s)])
            for j in J: put('L2.E3.ENERGI_UNIT', ix(('p', p), ('s', s), ('j', j)), en_unit(p, s, j, t))
    put('L2.E3.UTIL_PENENTU', '', cap['umax']); put('L2.E3.FAKTOR_SERAP', '', cap['fs']); put('L2.E3.IDLE', '', c_['idle'])
    put('L2.E3.UPAH_VARIABEL', '', UPAHVAR[t]['tot']); put('L2.E3.IF_UPAH_VARIABEL', '', UPAHVAR[t]['tot'])
    for g_, nm in [('listrik pabrik', 'LISTRIK'), ('air dan utilitas', 'AIR'), ('pemeliharaan mesin', 'PEML_MESIN')]:
        put(f'L2.E3.POOL_{nm}_GERAK', '', c_['gerak'][g_]); put(f'L2.E3.POOL_{nm}', '', c_['pool'][g_] + c_['gerak'][g_])
        put(f'L2.E3.POOL_{nm}_POKOK', '', c_['pool'][g_])
    put('L2.E3.POOL_RT_PABRIK', '', c_['pool']['rumah tangga pabrik'])
    put('L2.E3.POOL_TUNAI', '', x['pool_tunai'])
    for g_ in G: put('L2.E3.POOL_NILAI', ix(('g', g_)), c_['pool'][g_])
    for p in P:
        qp = ix(('p', p))
        for k_, v in [('VOL_PROD', PR[t][p]['prod']), ('UNIT_HAPUS', PR[t][p]['hapus']), ('STOK_JADI_UNIT', PR[t][p]['akhir']),
                      ('INPUT_UNIT', PR[t][p]['input']), ('VOL_JUAL_P', JUAL[t][p]),
                      ('JAM_MESIN_P', cap['jm_p'][p]), ('JAM_ORANG_P', cap['jo_p'][p]), ('KREDIT_IKUTAN', KREDIT[t][p]),
                      ('ENERGI', EN[t][p]['tot']), ('UPAH_PRODUK', CO[t][p]['upah']), ('OVH_GERAK', CO[t][p]['ovh_gerak']),
                      ('OVH_PRODUK', CO[t][p]['ovh']), ('BIAYA_PROD', CO[t][p]['biaya']), ('BIAYA_KONVERSI', CO[t][p]['upah'] + CO[t][p]['en'] + CO[t][p]['ovh']), ('SALDO_WIP', CO[t][p]['wip1']),
                      ('BIAYA_SELESAI', CO[t][p]['sel']), ('HPP_UNIT', CO[t][p]['cpp']), ('HPP', CO[t][p]['hpp']),
                      ('AFKIR', CO[t][p]['afk']), ('SALDO_JADI', CO[t][p]['fg1']), ('REWORK_PCT', g3('REWORK_OFFSPEC', t, qp))]:
            put('L2.E3.' + k_, qp, v)
        for m in M:
            q = ix(('p', p), ('m', m))
            put('L2.E3.BIAYA_BAHAN', q, CO[t][p]['bahan_m'][m]); put('L2.E3.PAKAI', q, USE[t][(p, m)])
            put('L2.E3.RESEP_MASUK', q, resep_masuk(p, m, t)); put('L2.E3.RESEP_KELUAR', q, resep_keluar(p, m, t))
        for c in C:
            q = ix(('p', p), ('c', c)); r = x['rev'][(p, c)]
            put('L2.E3.PDPT_NETO', q, r['neto']); put('L2.E3.HARGA', q, harga(p, c, t)); put('L2.E3.KLAIM', q, r['kl'])
            put('L2.E3.PDPT_KOTOR', q, r['kot']); put('L2.E3.DISKON', q, r['pot']); put('L2.E3.VOL_JUAL', q, r['v'])
        for b in B:
            put('L2.E3.IKUTAN_UNIT', ix(('p', p), ('b', b)), IK[t][b]['per_p'][p])
        put(L3 + 'NRV_P', qp, nrv_p(p, t)); put(L3 + 'BOBOT_RSV', qp, bobot_rsv(p, t)); put(L3 + 'BOBOT_UTAMA', qp, bobot_utama(p, t))
        put(L3 + 'HARGA_KOM', qp, harga_kom(p, t)); put(L3 + 'SUBSIDI_TON', qp, subsidi_ton(p, t)); put(L3 + 'HARGA_PEM', qp, harga_pem(p, t))
        put(L3 + 'KLAIM_PEM', qp, g3('KOREKSI_VERIF', t, qp) * porsi_sub(p, t)); put(L3 + 'PORSI_SUBSIDI_HARGA', qp, porsi_sub(p, t))
        put(L3 + 'VOL_DASAR', qp, vol_dasar(p, t)); put(L3 + 'REND_UTAMA', qp, rend_isi(p, S_UTAMA, t))
        put(L3 + 'REND_PUPUK_P', qp, rend_isi(p, S_PUPUK, t)); put(L3 + 'RESEP_UMPAN', qp, resep_masuk(p, M_UMPAN, t))
    for b in B:
        qb = ix(('b', b)); k = IK[t][b]
        for k_, v in [('VOL_IKUTAN', k['bentuk']), ('VOL_JUAL_IKUTAN', k['ju']), ('PDPT_IKUTAN', k['pdpt']), ('HPP_IKUTAN', k['hpp']),
                      ('SALDO_IKUTAN', k['ev']), ('BEBAN_JUAL_IKUTAN', k['bjual']), ('NRV_IKUTAN', k['nrv']), ('STOK_IKUTAN_UNIT', k['eu'])]:
            put('L2.E3.' + k_, qb, v)
    for m in M:
        qm = ix(('m', m)); h = BH[t][m]
        for k_, v in [('PAKAI_M', h['use']), ('HARGA_BAHAN', h['h']), ('BELI_UNIT', h['beli']), ('BELI_RP', h['beli_rp']),
                      ('HARGA_RATA', h['avg']), ('SALDO_BAHAN', h['ev']), ('STOK_UNIT', h['eq']), ('PAKAI_RP', h['use_rp'])]:
            put('L2.E3.' + k_, qm, v)
    for c in C: put('L2.E3.BEBAN_JUAL_LAIN', ix(('c', c)), DIST[t][c]); put(L3 + 'BEBAN_DIST', ix(('c', c)), DIST[t][c])
    for j in J: put('L2.E3.HARGA_ENERGI', ix(('j', j)), harga_en(j, t) / IINF[t])   # baris engine = harga sebelum pengali indeks
    put('L2.E3.CAPEX_ASET_LAIN', '', eg['capex']); put('L2.E3.DEPLESI_ASET_LAIN', '', eg['depl']); put('L2.E3.SALDO_ASET_LAIN', '', eg['aset'])
    put('L2.E3.BEBAN_PROVISI', '', eg['tambah']); put('L2.E3.AKRESI_LAIN', '', eg['akresi']); put('L2.E3.SALDO_PROVISI_LAIN', '', eg['prov'])
    for k_, v in [('UMPAN_OLAH', umpan_olah(t)), ('Y_GABUNG', y_gab(t)), ('S_RSV', s_rsv(t)), ('GAS_DIAMBIL', eg['gas_ambil']),
                  ('KURANG_GAS', eg['kurang']), ('BAYAR_TOP', eg['bayar']), ('HANGUS_TOP', eg['hangus']), ('AMORT_TOP', eg['am_top']),
                  ('SALDO_TOP', eg['top']), ('AMORT_KAT', eg['am_kat']), ('SALDO_KAT', eg['kat']), ('AMORT_TA', eg['am_ta']),
                  ('SALDO_TA', eg['ta']), ('CAPEX_TOTAL', eg['capex']), ('DEPLESI_TOTAL', eg['depl']), ('PROVISI_BULAN', eg['tambah']),
                  ('AKRESI_BULAN', eg['akresi']), ('ESTIMASI_NK', eg['est_nk']), ('PEML_MESIN_TOTAL', POOL_DASAR['pemeliharaan mesin'](t)),
                  ('HARGA_GAS_BAKAR', harga_en(J_GAS, t) / IINF[t]), ('INPUT_GABUNG', input_gab(t)), ('TOTAL_KOMP', eg['kat'] + eg['ta']),
                  ('FSLI_6', eg['top']), ('CEK_HAK_BAHAN', 0), ('CEK_ASET_KOMPONEN', 0), ('HARGA_UMPAN_USD', g3('ACUAN_UMPAN_USD', t) + g3('PREMI_UMPAN_USD', t)),
                  ('FSLI_19', sum(subsidi_ton(p, t) * x['rev'][(p, C_PEM)]['v'] for p in P) - sum(x['rev'][(p, C_PEM)]['kl'] for p in P))]:
        put(L3 + k_, '', v)
    for k_, v in [('IF_HPP', x['hpp']), ('IF_PDPT_SAMPINGAN', x['pd_ik']), ('IF_BEBAN_JUAL_ENGINE', x['olah_ik']),
                  ('IF_OVH_TUNAI', x['pool_tunai'] + x['energi']), ('IF_CAPEX_LAIN', eg['capex']), ('IF_DASAR_PPN_MASUKAN', eg['capex'] + eg['bayar']), ('IF_ASET_OPS_LAIN', eg['top']),
                  ('BAYAR_HAK_BAHAN', eg['bayar']), ('PAKAI_HAK_BAHAN', eg['am_top']), ('HANGUS_HAK_BAHAN', eg['hangus']), ('SALDO_HAK_BAHAN', eg['top']), ('IF_PENY_LAIN', eg['depl']),
                  ('IF_BELI', x['beli_b']), ('IF_LIAB_OPS_LAIN', eg['prov']), ('IF_ASET_TETAP_LAIN', eg['aset']),
                  ('IF_BEBAN_KEUANGAN', eg['akresi']), ('IF_SALDO_PERSEDIAAN', x['pers_b'] + x['pers_w'] + x['pers_j'] + x['pers_i'])]:
        put('L2.E3.' + k_, '', v)
    return H

def akun_neraca(t, acc):
    x = R[t]
    return {'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'PREPAID': x['prepaid'],
        'PERS_BAHAN': x['pers_b'], 'PERS_WIP': x['pers_w'], 'PERS_JADI': x['pers_j'], 'PERS_IKUTAN': x['pers_i'],
        'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'], 'ROU': x['rou'], 'K3_ASET_ENGINE': EG[t]['aset'], 'K3_HAK_BAHAN': EG[t]['top'],
        'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'AKRUAL': -x['akr'], 'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'],
        'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'], 'LIAB_IMBALAN': -x['imb'], 'LIAB_SEWA': -x['liab_sewa'],
        'UTANG_BANK': -(x['ki'] + x['rk']), 'K3_PROVISI_ENGINE': -EG[t]['prov'],
        'UTANG_PPN': -(O['ppn'] + acc('ppn_k', x['ppn_k']) - acc('setor', x['setor'])), 'PPN_MASUK': acc('ppn_m', x['ppn_m']),
        'UTANG_PPH': -(O['pph'] + acc('pph', x['pph'])), 'PPH25': acc('pph25', x['pph25'] + x['pph29']), 'MODAL': -O['modal'],
        'SALDO_LABA': -x['sl'], 'PROVISI': -x['prov'], 'AKUM_OCI': 0}

def kunci_idx(s): return '|'.join(sorted(s.split('|'))) if s else ''
mesin = {}
for r in rd(MES + '/hasil.csv'):
    mesin[(r['id'], kunci_idx(r['indeks']), r['periode'])] = r['nilai']
tbm = {(r['akun'], r['periode']): F(r['nilai']) for r in rd(MES + '/tb_akhir.csv')}
def beda(a, b): return abs(F(a) - F(b)) > max(F(1, 1000), abs(F(b)) * F(1, 10**9))

def banding(cetak=True):
    hasil = {'laporan': [0, 0], 'akun': [0, 0], 'rinci': [0, 0], 'engine': [0, 0]}
    salah = []
    pr_ids = [r['id'] for r in rd(OUT + '/POS-RINCI.csv')] if __import__('os').path.exists(OUT + '/POS-RINCI.csv') else []
    kum = {}; cum = {}
    def acc(k, v): cum[k] = cum.get(k, F(0)) + F(v); return cum[k]
    for t in T:
        for k_, v in kunci_laporan(t).items():
            m_ = mesin[(k_, '', t)]; hasil['laporan'][0] += 1
            if beda(v, m_): hasil['laporan'][1] += 1; salah.append(('laporan', t, k_, '', float(v), float(m_)))
        for a, v in arus_lr(t).items():
            kum[a] = kum.get(a, F(0)) + F(v)
            if (a, t) not in tbm: salah.append(('akun-hilang', t, a, '', float(kum[a]), None)); continue
            hasil['akun'][0] += 1
            if beda(kum[a], tbm[(a, t)]): hasil['akun'][1] += 1; salah.append(('akun', t, a, '', float(kum[a]), float(tbm[(a, t)])))
        for a, v in akun_neraca(t, acc).items():
            hasil['akun'][0] += 1
            if beda(v, tbm.get((a, t), F(0))): hasil['akun'][1] += 1; salah.append(('akun-neraca', t, a, '', float(v), float(tbm.get((a, t), F(0)))))
        for (id_, idx), v in rinci_semua(t).items():
            key = (id_, kunci_idx(idx), t)
            if key not in mesin: salah.append(('tidak-ada', t, id_, idx, float(v), None)); continue
            m_ = mesin[key] or '0'
            jenis = 'rinci' if id_ in pr_ids else 'engine'
            hasil[jenis][0] += 1
            if beda(v, m_): hasil[jenis][1] += 1; salah.append((jenis, t, id_, idx, float(v), float(m_)))
    # kelengkapan: semua sel POS-LAPORAN dan POS-RINCI dan semua akun bersaldo di mesin harus ikut dibandingkan
    pl_ids = {r['id'] for r in rd(OUT + '/POS-LAPORAN.csv')}; ada = set().union(*(set(kunci_laporan(t)) for t in T))
    if pl_ids - ada: salah.append(('laporan-tak-dihitung', '', sorted(pl_ids - ada), '', 0, None))
    dihitung = {(id_, kunci_idx(idx), t) for t in T for (id_, idx) in rinci_semua(t)}
    for k in mesin:
        if k[0] in pr_ids and k not in dihitung: salah.append(('rinci-tak-dihitung', k[2], k[0], k[1], 0, float(mesin[k] or 0)))
    akun_ada = set(kum) | set(akun_neraca(T[0], lambda k, v: v))
    for (a, t), v in tbm.items():
        if a not in akun_ada and v != 0: salah.append(('akun-tak-dihitung', t, a, '', 0, float(v)))
    # kontrol TB menurut O.2 (atas angka tangan dan atas tb_akhir mesin)
    kum2, lbk, ck = {}, F(0), {}
    def acc2(k, v): ck[k] = ck.get(k, F(0)) + F(v); return ck[k]
    kontrol = []
    for t in T:
        for a, v in arus_lr(t).items(): kum2[a] = kum2.get(a, F(0)) + F(v)
        lbk += R[t]['lb']; ner = akun_neraca(t, acc2)
        s_ner, s_lr = sum(ner.values()), sum(kum2.values()) + lbk - kum2['IDLE']
        m_ner = sum(tbm.get((a, t), F(0)) for a in ner); m_lr = sum(tbm.get((a, t), F(0)) for a in kum2) + lbk - kum2['IDLE']
        kontrol += [abs(x) < 1 for x in (s_ner, s_lr, m_ner, m_lr)]
        if not all(kontrol[-4:]): salah.append(('kontrol-TB', t, '', '', float(s_ner), float(s_lr)))
    if cetak:
        print('kontrol TB (akun neraca = 0; akun laba rugi + laba kumulatif = IDLE), tangan dan mesin:', sum(kontrol), 'dari', len(kontrol))
        for s_ in salah: print('BEDA', *s_)
        print({k: f'{n - b} cocok dari {n}' for k, (n, b) in hasil.items()})
    return hasil, salah

if __name__ == '__main__':
    banding()
