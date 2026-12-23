# Hitung tangan KUNCI OPS-78 (penyusun kunci), langsung dari KEBIJAKAN.md OPS-78 dan masukan/ apa adanya.
# Tidak membaca registry, mesin, atau berkas tertutup. Presisi penuh (Fraction); pembulatan hanya saat menulis.
# Lapis umum disesuaikan dari pola skenario_prd01/hitung.py (dibaca ulang per butir, termasuk butir bertanda †);
# bagian E3 (instalasi) dan E10 (ritel) serta aliran antar-engine ditulis baru dari KEBIJAKAN OPS-78.
import csv, math
from fractions import Fraction as F

OUT = '/home/claude/backtest/OPS-78'
MAS = OUT + '/masukan'

def rd(path): return list(csv.DictReader(open(path, encoding='utf-8')))

# ------------------------------------------------------------------ baca masukan
PER = rd(MAS + '/periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ANG = rd(MAS + '/anggota.csv')
def mem(dim, lingkup): return [r['anggota'] for r in ANG if r['dimensi'] == dim and r['lingkup'] == lingkup]
C = mem('c', 'L1')
P = mem('p', 'E3'); S = mem('s', 'E3'); M = mem('m', 'E3'); J = mem('j', 'E3'); G3 = mem('g', 'E3')
O_ = mem('o', 'E10'); TB_ = mem('t', 'E10'); V = mem('v', 'E10'); W_ = mem('w', 'E10'); Y = mem('y', 'E10')
G10 = mem('g', 'E10')
K = mem('k', 'L1'); A = mem('a', 'L1'); FAS = mem('f', 'L1'); SEWA = mem('l', 'L1')[0]; DEPT = mem('d', 'L1')[0]
ATTR = {}
for r in ANG:
    for kv in r['atribut'].split(';'):
        if kv:
            k_, v_ = kv.split('=', 1); ATTR[(r['dimensi'], r['anggota'], k_)] = v_

ISI = {}
for r in rd(MAS + '/isian.csv'):
    ISI[(r['id'], r['indeks'], r['periode'])] = r['nilai']
def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())
def raw(id_, idx='', t=None):
    if t is not None and (id_, idx, t) in ISI: return ISI[(id_, idx, t)]
    return ISI.get((id_, idx, '*'))
def val(id_, idx='', t=None):
    v = raw(id_, idx, t)
    return F(v) if v not in (None, '') else F(0)
def ada(id_, idx='', t=None):
    v = raw(id_, idx, t); return v not in (None, '')

SAW = {}
for r in rd(MAS + '/saldo_awal.csv'): SAW[(r['id'], r['indeks'])] = F(r['nilai'])
def sa(id_, idx=''): return SAW.get((id_, idx), F(0))
TBA = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}

# ------------------------------------------------------------------ util
def ti(t): return T.index(t)
def nxt(i): return T[i + 1] if i < len(T) - 1 else T[i]          # K-03
def mi(ym):
    y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())
def fmt(x, d=2):
    s = f"{float(F(x)):,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')

# ------------------------------------------------------------------ kalender, indeks, skenario (K-05, K-07, K-08)
HK = {t: DAYS[t] - val('L1.1.HARI_LIBUR', '', t) for t in T}
IINF, IUPAH = {}, {}
a_, b_ = F(1), F(1)
for t in T:
    a_ *= 1 + val('L1.1.INFLASI', '', t); b_ *= 1 + val('L1.1.NAIK_UPAH', '', t); IINF[t] = a_; IUPAH[t] = b_
SVOL = {t: val('L1.17.SKEN_VOL', '', t) for t in T}
SHRG = {t: val('L1.17.SKEN_HARGA', '', t) for t in T}
SBHN = {t: val('L1.17.SKEN_BAHAN', '', t) for t in T}
SENR = {t: val('L1.17.SKEN_ENERGI', '', t) for t in T}
SUPH = {t: val('L1.17.SKEN_UPAH', '', t) for t in T}
KURS = {t: val('L1.1.KURS', '', t) for t in T}
TPPN = val('L1.13.TARIF_PPN'); PMASUK = val('L1.13.PORSI_PPN_MASUKAN'); TPPH = val('L1.13.TARIF_PPH')
PB3 = val('L3.OPS78.PORSI_BERSAMA_E3'); PB10 = val('L3.OPS78.PORSI_BERSAMA_E10')

# ==================================================================== E3 INSTALASI
GAS, AIR, TRV, TRK, SWT, LWT = P
C_INT, C_TRANS, C_TERM = 'distribusi ritel sendiri', 'pengguna transmisi pihak ketiga', 'penyewa terminal pihak ketiga'
KANAL_P = {GAS: C_INT, AIR: C_INT, TRV: C_TRANS, TRK: C_TRANS, SWT: C_TERM, LWT: C_TERM}

def vol_isian(p, t):           # K-10: isian volume dari lapis khusus
    if p == GAS: return val('L3.OPS78.PASOK_RITEL_GAS', '', t)
    if p == AIR: return val('L3.OPS78.PASOK_RITEL_AIR', '', t)
    if p in (TRV, TRK): return val('L3.OPS78.VOL_TRANSMISI', ix(p=p), t)
    return val('L3.OPS78.VOL_TERMINAL', ix(p=p), t)
VJ = {t: {p: vol_isian(p, t) * (1 + SVOL[t]) for p in P} for t in T}   # volume jual per produk (satu kanal per produk)

def lewat(p, s): return raw('L2.E3.TIDAK_LEWAT', ix(p=p, s=s)) != 'YA'
def rend(p, s):                # K-21 butir 2
    if not lewat(p, s): return F(1)
    return val('L3.OPS78.REND_PCT_E3', ix(p=p, s=s)) if ada('L3.OPS78.REND_PCT_E3', ix(p=p, s=s)) else F(1)
BASIS = {s: raw('L3.OPS78.BASIS_UPAH_E3', ix(s=s)) for s in S}

# K-23 rencana barang jadi, K-21 unit masuk
PR = {t: {} for t in T}
for p in P:
    awal = sa('L2.E3.STOK_JADI_UNIT', ix(p=p))
    for i, t in enumerate(T):
        jual = VJ[t][p]; jual_n = VJ[nxt(i)][p]
        target = jual_n * val('L3.OPS78.DIO_JADI_E3', ix(p=p)) / DAYS[t]
        hapus = awal * val('L3.OPS78.PENGHAPUSAN_PCT_E3', ix(p=p))
        prod = max(F(0), jual + target + hapus - awal)
        akhir = awal + prod - jual - hapus
        chain, uin, uout = {}, {}, {}
        for k_, s in enumerate(S):
            prodr = F(1)
            for s2 in S[k_:]: prodr *= rend(p, s2)
            chain[s] = prod / prodr
            uin[s] = chain[s] if lewat(p, s) else F(0)
            uout[s] = uin[s] * rend(p, s)
        PR[t][p] = dict(awal=awal, jual=jual, target=target, hapus=hapus, prod=prod, akhir=akhir,
                        chain=chain, uin=uin, uout=uout, input=chain[S[0]])
        awal = akhir

# K-20, K-22, K-22a, K-31 kapasitas
CAP = {}
for t in T:
    hk = HK[t]
    jps, avail = {}, {}
    for s in S:
        jps[s] = hk * val('L3.OPS78.JAM_SHIFT_E3', ix(s=s)) * val('L3.OPS78.LINI_E3', ix(s=s)) * (1 - val('L3.OPS78.HENTI_PCT_E3', ix(s=s)))
        avail[s] = jps[s] * val('L3.OPS78.SHIFT_E3', ix(s=s))
    JMU = lambda p, s: val('L3.OPS78.JAM_MESIN_UNIT_E3', ix(p=p, s=s))
    JOU = lambda p, s: val('L3.OPS78.JAM_ORANG_UNIT_E3', ix(p=p, s=s))
    jm_s = {s: sum(PR[t][p]['uin'][s] * JMU(p, s) for p in P) for s in S}
    jo_s = {s: sum(PR[t][p]['uin'][s] * JOU(p, s) for p in P) for s in S}
    jm_p = {p: sum(PR[t][p]['uin'][s] * JMU(p, s) for s in S) for p in P}
    jo_p = {p: sum(PR[t][p]['uin'][s] * JOU(p, s) for s in S) for p in P}
    util = {s: (jm_s[s] / avail[s] if avail[s] else F(0)) for s in S}
    umax = max(util.values()); penentu = max(S, key=lambda s: util[s])
    fs = min(F(1), umax / val('L3.OPS78.KAP_NORMAL_E3'))
    kurang = {s: max(F(0), jm_s[s] - avail[s]) for s in S}
    shift, bshift = {}, {}
    for s in S:
        cad = val('L2.E3.SHIFT_CADANGAN', ix(s=s))
        shift[s] = min(int(cad), math.ceil(kurang[s] / jps[s])) if (cad and jps[s]) else 0
        bshift[s] = shift[s] * val('L2.E3.BIAYA_SHIFT_DASAR', ix(s=s)) * IUPAH[t] * (1 + SUPH[t])
    CAP[t] = dict(hk=hk, jps=jps, avail=avail, jm_s=jm_s, jo_s=jo_s, jm_p=jm_p, jo_p=jo_p, util=util, umax=umax,
                  penentu=penentu, fs=fs, kurang=kurang, shift=shift, bshift=bshift,
                  jm_tot=sum(jm_p.values()), jo_tot=sum(jo_p.values()))

# K-24..K-27 bahan
def pakai(t, p, m):
    r = PR[t][p]
    q = (r['input'] * val('L3.OPS78.RESEP_MASUK_E3', ix(p=p, m=m)) * (1 - val('L3.OPS78.REWORK_PCT_E3', ix(p=p)))
         + r['prod'] * val('L3.OPS78.RESEP_KELUAR_E3', ix(p=p, m=m)))
    return q * (1 + val('L3.OPS78.SELISIH_PAKAI_E3', ix(m=m)))
USE = {t: {(p, m): pakai(t, p, m) for p in P for m in M} for t in T}
def harga_bahan(m, t):
    den = 1 - val('L3.OPS78.REFAKSI_PCT_E3', ix(m=m))
    if den == 0: return F(0)
    return (val('L3.OPS78.HARGA_LOKAL_E3', ix(m=m), t) + val('L3.OPS78.HARGA_USD_E3', ix(m=m), t) * KURS[t]) / den * (1 + SBHN[t])
BH = {t: {} for t in T}
for m in M:
    sq, sv = sa('L2.E3.STOK_UNIT', ix(m=m)), sa('L2.E3.SALDO_BAHAN', ix(m=m))
    for i, t in enumerate(T):
        use = sum(USE[t][(p, m)] for p in P); use_n = sum(USE[nxt(i)][(p, m)] for p in P)
        target = use_n * val('L3.OPS78.DIO_BAHAN_E3', ix(m=m)) / DAYS[t]
        beli = max(F(0), use + target - sq)
        h = harga_bahan(m, t); beli_rp = beli * h
        den = sq + beli
        avg = (sv + beli_rp) / den if den else F(0)
        use_rp = use * avg
        BH[t][m] = dict(sq=sq, sv=sv, use=use, use_n=use_n, target=target, beli=beli, h=h, beli_rp=beli_rp, avg=avg,
                        use_rp=use_rp, eq=sq + beli - use, ev=sv + beli_rp - use_rp)
        sq, sv = sq + beli - use, sv + beli_rp - use_rp

# K-17a, K-17b aset kelolaan, provisi, retribusi
K17 = {}
aset_l, prov_l, utroy = sa('L2.E3.SALDO_ASET_LAIN'), sa('L2.E3.SALDO_PROVISI_LAIN'), sa('L2.E3.SALDO_UTANG_ROYALTI')
for t in T:
    capx = val('L3.OPS78.CAPEX_ASET_LAIN_E3', '', t); depl = val('L3.OPS78.DEPLESI_ASET_LAIN_E3', '', t)
    bprov = val('L3.OPS78.BEBAN_PROVISI_E3', '', t); akr = val('L3.OPS78.AKRESI_LAIN_E3', '', t)
    real = val('L3.OPS78.REALISASI_PROVISI_E3', '', t)
    air_baku = BH[t]['air baku']['use']
    retr = air_baku * val('L3.OPS78.TARIF_RETRIBUSI', '', t)
    ut1 = retr * val('L3.OPS78.HARI_BAYAR_ROYALTI_E3', '', t) / DAYS[t]
    K17[t] = dict(aset0=aset_l, capx=capx, depl=depl, aset1=aset_l + capx - depl, prov0=prov_l, bprov=bprov, akr=akr,
                  real=real, prov1=prov_l + bprov + akr - real, air_baku=air_baku, retr=retr, ut0=utroy, ut1=ut1)
    aset_l, prov_l, utroy = K17[t]['aset1'], K17[t]['prov1'], ut1

# ==================================================================== LAPIS UMUM: aset tetap, sewa, prepaid (K-60..K-65)
AS = {}
for a in A:
    AS[a] = dict(tuj=raw('L1.11.TUJUAN', ix(a=a)), umur=int(val('L1.11.UMUR', ix(a=a))), sisa=val('L1.11.NILAI_SISA', ix(a=a)),
                 tgl=raw('L1.11.TGL', ix(a=a)), h0=sa('L1.11.HARGA', ix(a=a)), ak0=sa('L1.11.AKUM', ix(a=a)),
                 adp0=sa('L1.11.ADP', ix(a=a)), siap=raw('L1.11.BULAN_SIAP', ix(a=a)), lepas=raw('L1.11.BULAN_LEPAS', ix(a=a)))
FA = {t: {} for t in T}
for a in A:
    d0 = AS[a]; harga, akum, adp = d0['h0'], d0['ak0'], d0['adp0']
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=val('L1.11.CAPEX', ix(a=a), t), peny=F(0),
                 lepas_h=F(0), lepas_ak=F(0), hasil=val('L1.11.HASIL_JUAL', ix(a=a), t), laba=F(0), pindah=F(0))
        adp += d['capex']
        if d0['siap'] == t:
            d['pindah'] = adp; harga += adp; adp = F(0)
        if d0['lepas'] == t:
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum)
            harga, akum = F(0), F(0)
        else:
            start = d0['tgl'] or d0['siap']
            if harga > 0 and start and mi(start) <= mi(t) < mi(start) + d0['umur']:
                d['peny'] = (harga - d0['sisa']) / d0['umur']; akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=d0['tuj'])
        FA[t][a] = d
SW_MULAI = raw('L1.12.MULAI_SEWA', ix(l=SEWA)); SW_MASA = int(val('L1.12.MASA_SEWA', ix(l=SEWA)))
SW_DISK = val('L1.12.DISKONTO', ix(l=SEWA)); SW_TUJ = raw('L1.12.TUJUAN_SEWA', ix(l=SEWA))
SW_BAYAR = val('L1.12.BAYAR_SEWA', ix(l=SEWA), SW_MULAI)
rr = SW_DISK / 12
PV = SW_BAYAR * (1 - (1 + rr) ** (-SW_MASA)) / rr * (1 + rr)
LS = {}
liab, rou = sa('L1.12.LIAB_SEWA', ix(l=SEWA)), sa('L1.12.ROU', ix(l=SEWA))
for t in T:
    d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0))
    if mi(SW_MULAI) <= mi(t) < mi(SW_MULAI) + SW_MASA:
        if t == SW_MULAI:
            d['tambah'] = PV; liab += PV; rou += PV
        else:
            d['bunga'] = liab * rr; liab += d['bunga']
        d['bayar'] = val('L1.12.BAYAR_SEWA', ix(l=SEWA), t); liab -= d['bayar']
        d['peny'] = PV / SW_MASA; rou -= d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
    LS[t] = d
PP = {}
pre = sa('L1.12.PREPAID_SALDO'); MASA = val('L1.12.MASA_MANFAAT')
SISA0 = val('L1.12.SISA_MASA_AWAL') if ada('L1.12.SISA_MASA_AWAL') else MASA
open_left = sa('L1.12.PREPAID_SALDO')
for i, t in enumerate(T):
    a0 = min(open_left, sa('L1.12.PREPAID_SALDO') / SISA0) if SISA0 else F(0)
    open_left -= a0
    amort = a0
    for tb in T:
        v = val('L1.12.PREPAID_BAYAR', '', tb)
        if v and mi(tb) <= mi(t) < mi(tb) + int(MASA): amort += v / MASA
    bayar = val('L1.12.PREPAID_BAYAR', '', t)
    PP[t] = dict(awal=pre, bayar=bayar, amort=amort, amort_awal=a0, akhir=pre + bayar - amort)
    pre = PP[t]['akhir']
PENY_PABRIK = {t: sum(FA[t][a]['peny'] for a in A if FA[t][a]['tuj'] == 'PABRIK') + (LS[t]['peny'] if SW_TUJ == 'PABRIK' else 0) for t in T}

# ==================================================================== SDM (K-50..K-58)
SD = {t: {} for t in T}
thr_b = {k: sa('L1.9.UTANG_THR', ix(k=k)) for k in K}; bon_b = {k: sa('L1.9.UTANG_BONUS', ix(k=k)) for k in K}
BULAN_THR = int(val('L1.9.BULAN_THR')); BULAN_BONUS = int(val('L1.9.BULAN_BONUS'))
def batas(id_): return val(id_) if ada(id_) else None
for t in T:
    nmon = int(t[-2:])
    for k in K:
        hc = val('L1.9.HC_DASAR', ix(k=k), t) + val('L1.9.HC_KHUSUS', ix(k=k), t)
        dasar = (val('L1.9.GAJI_POKOK', ix(k=k), t) + val('L1.9.TUNJANGAN', ix(k=k), t)) * IUPAH[t] * (1 + SUPH[t])
        gaji = hc * dasar * (1 + val('L1.9.LEMBUR_PCT', ix(k=k), t))
        harian = shiftb = F(0)
        if k == 'LANGSUNG':        # K-52: hanya terminal berbasis JAM; tidak ada BORONG
            harian = sum(CAP[t]['jo_s'][s] for s in S if BASIS[s] == 'JAM') * val('L1.9.TARIF_JAM_HARIAN', '', t) * IUPAH[t] * (1 + SUPH[t])
            harian += sum(sum(PR[t][p]['uout'][s] for p in P) * val('L3.OPS78.TARIF_BORONG_E3', ix(s=s), t)
                          for s in S if BASIS[s] == 'BORONG') * IUPAH[t] * (1 + SUPH[t])
            shiftb = sum(CAP[t]['bshift'].values())
        upah = harian + shiftb
        thr = hc * dasar * val('L1.9.FAKTOR_THR', ix(k=k), t) / 12
        bon = hc * dasar * val('L1.9.FAKTOR_BONUS', ix(k=k), t) / 12
        prog = {}
        for nm, tid, bid in (('kes', 'L1.9.TARIF_KES', 'L1.9.BATAS_KES'), ('jht', 'L1.9.TARIF_JHT', 'L1.9.BATAS_JHT'),
                             ('jkk', 'L1.9.TARIF_JKK', 'L1.9.BATAS_JKK'), ('jkm', 'L1.9.TARIF_JKM', 'L1.9.BATAS_JKM'),
                             ('jp', 'L1.9.TARIF_JP', 'L1.9.BATAS_JP')):
            bt = batas(bid)
            prog[nm] = hc * (min(dasar, bt) if bt is not None else dasar) * val(tid)
        bpjs = sum(prog.values())
        thr_aw = thr_b[k]; thr_bayar = thr_aw + thr if nmon == BULAN_THR else F(0); thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]; bon_bayar = bon_aw + bon if nmon == BULAN_BONUS else F(0); bon_b[k] = bon_aw + bon - bon_bayar
        tot = gaji + upah + thr + bon + bpjs
        ug = (gaji + upah) * val('L1.9.HARI_BAYAR_GAJI') / DAYS[t]
        ub = bpjs * val('L1.9.HARI_BAYAR_BPJS') / DAYS[t]
        SD[t][k] = dict(hc=hc, dasar=dasar, gaji=gaji, harian=harian, shiftb=shiftb, upah=upah, thr=thr, bon=bon, prog=prog,
                        bpjs=bpjs, tot=tot, ug=ug, ub=ub, thr_aw=thr_aw, thr_bayar=thr_bayar, thr_ak=thr_b[k],
                        bon_aw=bon_aw, bon_bayar=bon_bayar, bon_ak=bon_b[k])

# ==================================================================== E3 biaya produksi (K-28..K-37)
POOL3_ID = {'listrik instalasi': 'POOL_LISTRIK', 'air instalasi': 'POOL_AIR', 'pemeliharaan mesin instalasi': 'POOL_PEML_MESIN',
            'pemeliharaan bangunan instalasi': 'POOL_PEML_BANG', 'rumah tangga instalasi': 'POOL_RT_PABRIK',
            'mutu dan laboratorium': 'POOL_MUTU', 'asuransi instalasi': 'POOL_ASURANSI_PABRIK'}
POOL3_TUNAI = list(POOL3_ID)
POOL3_GERAK = ['listrik instalasi', 'air instalasi', 'pemeliharaan mesin instalasi']
CO = {t: {} for t in T}
wip_b = {p: sa('L2.E3.SALDO_WIP', ix(p=p)) for p in P}
fgv_b = {p: sa('L2.E3.SALDO_JADI', ix(p=p)) for p in P}
for t in T:
    I = IINF[t]; cap = CAP[t]
    en = {}
    for p in P:
        d = {}
        for s in S:
            for j in J:
                q = val('L3.OPS78.ENERGI_UNIT_E3', ix(p=p, s=s, j=j))
                if q: d[(s, j)] = PR[t][p]['uin'][s] * q * val('L3.OPS78.HARGA_ENERGI_E3', ix(j=j), t) * I * (1 + SENR[t])
        en[p] = dict(rinci=d, tot=sum(d.values(), F(0)))
    pool = {G3[0]: SD[t]['TIDAK_LANGSUNG']['tot'] * PB3, G3[1]: SD[t]['STAF_PABRIK']['tot'] * PB3, G3[2]: PENY_PABRIK[t] * PB3}
    for g, pid in POOL3_ID.items():
        pool[g] = val(f'L3.OPS78.{pid}_DASAR_E3', '', t) * I * ((1 + SENR[t]) if g == 'listrik instalasi' else 1)
    TARIF3 = {'listrik instalasi': 'L2.E3.POOL_LISTRIK_TARIF', 'air instalasi': 'L2.E3.POOL_AIR_TARIF',
              'pemeliharaan mesin instalasi': 'L2.E3.POOL_PEML_MESIN_TARIF'}
    gerak = {g: val(TARIF3[g], '', t) * cap['jm_tot'] * I * ((1 + SENR[t]) if g == 'listrik instalasi' else 1) for g in POOL3_GERAK}
    gerak_tot = sum(gerak.values())
    ovh_gerak = {p: (gerak_tot * cap['jm_p'][p] / cap['jm_tot'] if cap['jm_tot'] else F(0)) for p in P}
    basis = {}
    for g in G3:
        if g in (G3[0], G3[1], 'rumah tangga instalasi'): basis[g] = cap['jo_p']
        elif g == 'pemeliharaan bangunan instalasi': basis[g] = {p: val('L3.OPS78.LUAS_PRODUK_E3', ix(p=p)) for p in P}
        elif g == 'mutu dan laboratorium': basis[g] = {p: PR[t][p]['prod'] for p in P}
        else: basis[g] = cap['jm_p']
    var = {g: pool[g] * val('L3.OPS78.POOL_VAR_PCT_E3', ix(g=g)) for g in G3}
    tet = {g: pool[g] - var[g] for g in G3}
    serap = {g: tet[g] * cap['fs'] for g in G3}
    idle = sum(tet[g] - serap[g] for g in G3)
    alok = {p: {} for p in P}
    for g in G3:
        sb = sum(basis[g].values())
        for p in P: alok[p][g] = (var[g] + serap[g]) * basis[g][p] / sb if sb else F(0)
        if not sb: idle += var[g] + serap[g]
    Lg3 = SD[t]['LANGSUNG']['tot'] * PB3
    upah = {p: Lg3 * cap['jo_p'][p] / cap['jo_tot'] for p in P}
    for p in P:
        bahan_m = {m: USE[t][(p, m)] * BH[t][m]['avg'] for m in M}
        bahan = sum(bahan_m.values())
        ovh_alok = sum(alok[p].values()); ovh = ovh_alok + ovh_gerak[p]
        biaya = bahan + upah[p] + en[p]['tot'] + ovh
        wip1 = biaya * val('L3.OPS78.HARI_WIP_E3', ix(p=p)) / DAYS[t]
        sel = biaya + wip_b[p] - wip1
        r_ = PR[t][p]
        den = r_['awal'] + r_['prod']
        cpp = (fgv_b[p] + sel) / den if den else F(0)
        hpp = r_['jual'] * cpp; afk = r_['hapus'] * cpp
        fg1 = fgv_b[p] + sel - hpp - afk
        CO[t][p] = dict(bahan=bahan, bahan_m=bahan_m, upah=upah[p], en=en[p], ovh=ovh, ovh_alok=ovh_alok, ovh_gerak=ovh_gerak[p],
                        alok=alok[p], biaya=biaya, wip0=wip_b[p], wip1=wip1, sel=sel, fg0=fgv_b[p], cpp=cpp, hpp=hpp, afk=afk, fg1=fg1)
        wip_b[p] = wip1; fgv_b[p] = fg1
    pool_tunai = sum(pool[g] for g in POOL3_TUNAI) + gerak_tot
    energi = sum(en[p]['tot'] for p in P)
    CO[t]['_'] = dict(pool=pool, gerak=gerak, gerak_tot=gerak_tot, var=var, tet=tet, serap=serap, idle=idle, basis=basis,
                      Lg3=Lg3, pool_tunai=pool_tunai, energi=energi, ovh_tunai=pool_tunai + energi)

# E3 pendapatan (K-10..K-16) dan beban pokok (K-37)
E3 = {}
for t in T:
    rev = {}
    for p in P:
        c = KANAL_P[p]
        h = CO[t][p]['cpp'] / (1 + SHRG[t]) if p in (GAS, AIR) else val('L3.OPS78.TARIF_TRANSMISI' if p in (TRV, TRK) else 'L3.OPS78.TARIF_TERMINAL', ix(p=p), t)
        if p in (GAS, AIR) and (1 + SHRG[t]) == 0: h = F(0)
        h_s = h * (1 + SHRG[t])
        v = VJ[t][p]; kot = v * h_s
        pot = kot * val('L3.OPS78.DISKON_PCT_E3', ix(p=p, c=c)); kl = kot * val('L3.OPS78.KLAIM_PCT_E3', ix(p=p, c=c))
        ret = (kot - pot) * val('L3.OPS78.RETUR_PCT_E3', ix(p=p, c=c))
        rev[(p, c)] = dict(v=v, h=h_s, kot=kot, pot=pot, kl=kl, ret=ret, neto=kot - pot - kl - ret)
    neto_c = {c: sum(r['neto'] for (p, cc), r in rev.items() if cc == c) for c in C}
    vol_c = {c: sum(r['v'] for (p, cc), r in rev.items() if cc == c) for c in C}
    porsi_int = {c: (F(1) if c == C_INT else F(0)) for c in C}
    internal = sum(neto_c[c] * porsi_int[c] for c in C)
    dasar_c = {c: neto_c[c] * (1 - porsi_int[c]) for c in C}
    hpp_p = sum(CO[t][p]['hpp'] for p in P)
    k = K17[t]
    hpp = hpp_p + CO[t]['_']['idle'] + sum(CO[t][p]['afk'] for p in P) + k['depl'] + k['bprov'] + k['retr']
    E3[t] = dict(rev=rev, neto_c=neto_c, vol_c=vol_c, internal=internal, dasar_c=dasar_c, hpp_p=hpp_p, hpp=hpp,
                 beli=sum(BH[t][m]['beli_rp'] for m in M))

# ==================================================================== E10 RITEL
OC = [(o, c) for o in O_ for c in ['ritel gas', 'ritel air']
      if ada('L3.OPS78.PEL_BARU_E10', ix(o=o, c=c), T[0]) or sa('L2.E10.PEL_AKHIR', ix(o=o, c=c))]
PORSI_PRA = {o: val('L3.OPS78.PORSI_PRABAYAR_E10', ix(o=o)) for o in O_}
def oc_val(id_, o, c, t=None): return val(id_, ix(o=o, c=c), t)
# K-211 pelanggan
PEL = {t: {} for t in T}
for (o, c) in OC:
    awal = sa('L2.E10.PEL_AKHIR', ix(o=o, c=c))
    for t in T:
        baru = oc_val('L3.OPS78.PEL_BARU_E10', o, c, t) * (1 + SVOL[t])
        stop = awal * val('L3.OPS78.CHURN_PCT_E10', ix(o=o), t)
        akhir = awal + baru - stop
        tagih = awal - stop + baru * val('L3.OPS78.PORSI_AKTIF_BARU_E10', ix(o=o), t)
        PEL[t][(o, c)] = dict(awal=awal, baru=baru, stop=stop, akhir=akhir, tagih=tagih)
        awal = akhir
TAGIH_O = {t: {o: sum(PEL[t][(oo, c)]['tagih'] for (oo, c) in OC if oo == o) for o in O_} for t in T}
BARU_O = {t: {o: sum(PEL[t][(oo, c)]['baru'] for (oo, c) in OC if oo == o) for o in O_} for t in T}

# K-228 kebutuhan perangkat dan persediaan perangkat untuk dijual
DEV = {t: {} for t in T}
for i, t in enumerate(T):
    for v in V:
        keb = sum(BARU_O[t][o] * val('L3.OPS78.PERANGKAT_BARU_E10', ix(o=o, v=v), t) for o in O_)
        pj = val('L3.OPS78.PORSI_DIJUAL_E10', ix(v=v), t)
        DEV[t][v] = dict(keb=keb, jual=keb * pj, pasang=keb * (1 - pj))
INV10 = {t: {} for t in T}
for v in V:
    sq, sv = sa('L2.E10.STOK_UNIT', ix(v=v)), sa('L2.E10.SALDO_PERANGKAT', ix(v=v))
    nb = sa('L2.E10.ASET_PERANGKAT', ix(v=v))
    for i, t in enumerate(T):
        h = (val('L3.OPS78.HARGA_LOKAL_E10', ix(v=v), t) + val('L3.OPS78.HARGA_USD_E10', ix(v=v), t) * KURS[t]) * (1 + SBHN[t])
        jual = DEV[t][v]['jual']; jual_n = DEV[nxt(i)][v]['jual']
        target = jual_n * val('L3.OPS78.DIO_PERANGKAT_E10', ix(v=v), t) / DAYS[t]
        beli = max(F(0), jual + target - sq); beli_rp = beli * h
        den = sq + beli
        avg = (sv + beli_rp) / den if den else F(0)
        hpp = jual * avg
        pengadaan = DEV[t][v]['pasang'] * val('L3.OPS78.HARGA_PASANG_E10', ix(v=v), t) * (1 + SBHN[t])
        peny = nb / val('L3.OPS78.UMUR_PERANGKAT_E10', ix(v=v), t)
        INV10[t][v] = dict(sq=sq, sv=sv, h=h, jual=jual, jual_n=jual_n, target=target, beli=beli, beli_rp=beli_rp, avg=avg,
                           hpp=hpp, eq=sq + beli - jual, ev=sv + beli_rp - hpp, nb0=nb, pengadaan=pengadaan, peny=peny,
                           nb1=nb + pengadaan - peny)
        sq, sv, nb = sq + beli - jual, sv + beli_rp - hpp, nb + pengadaan - peny

# K-212..K-224 pendapatan dan saldo pelanggan
RV = {t: {} for t in T}
st10 = {(o, c): dict(bundel=sa('L2.E10.ASET_BUNDEL', ix(o=o, c=c)), aktiv=sa('L2.E10.SALDO_AKTIVASI', ix(o=o, c=c)),
                     muka=sa('L2.E10.SALDO_MUKA', ix(o=o, c=c)), belum=sa('L2.E10.ASET_BELUM_TAGIH', ix(o=o, c=c)),
                     komisi=sa('L2.E10.ASET_KOMISI', ix(o=o, c=c))) for (o, c) in OC}
for t in T:
    for (o, c) in OC:
        pl = PEL[t][(o, c)]; s0 = st10[(o, c)]
        tg = pl['tagih']; baru = pl['baru']
        umur = val('L3.OPS78.UMUR_PELANGGAN_E10', ix(o=o), t)
        abon = tg * oc_val('L3.OPS78.ARPU_E10', o, c, t) * (1 + SHRG[t])
        volp = oc_val('L3.OPS78.VOL_PEL_E10', o, c, t)
        bill = F(0); blok = {}
        for tb in TB_:
            bb = val('L3.OPS78.BATAS_BAWAH_E10', ix(o=o, t=tb), t)
            ba = val('L3.OPS78.BATAS_ATAS_E10', ix(o=o, t=tb), t) if ada('L3.OPS78.BATAS_ATAS_E10', ix(o=o, t=tb), t) else None
            q = max(F(0), (min(volp, ba) if ba is not None else volp) - bb)
            blok[tb] = q; bill += q * val('L3.OPS78.TARIF_JENJANG_E10', ix(o=o, t=tb), t)
        bill *= (1 + SHRG[t])
        pakai_ = tg * bill
        voltag = tg * volp
        disk = (abon + pakai_) * oc_val('L3.OPS78.DISKON_PCT_E10', o, c, t)
        menit = max(F(0), val('L2.E10.MENIT_HENTI', ix(o=o), t) - val('L2.E10.MENIT_TARGET', ix(o=o), t))
        sla = menit * val('L2.E10.TARIF_KREDIT', ix(o=o), t) * tg
        komp = voltag * oc_val('L3.OPS78.KOMPENSASI_UNIT_E10', o, c, t)
        # K-215a perangkat bundel
        pdpt_dev = ditagih_dev = F(0); dev = {}
        for v in V:
            unit = baru * val('L3.OPS78.PERANGKAT_BARU_E10', ix(o=o, v=v), t) * val('L3.OPS78.PORSI_DIJUAL_E10', ix(v=v), t)
            byr = val('L2.E10.BAYAR_PERANGKAT', ix(o=o, v=v), t)
            sspv = val('L2.E10.SSP_PERANGKAT', ix(v=v), t); sspb = val('L2.E10.SSP_BERULANG', ix(o=o), t)
            halok = (byr + val('L2.E10.KOMITMEN_KONTRAK', ix(o=o), t)) * sspv / (sspv + sspb)
            dev[v] = dict(unit=unit, byr=byr, halok=halok)
            pdpt_dev += unit * halok; ditagih_dev += unit * byr
        real = s0['bundel'] / umur
        bundel1 = s0['bundel'] + pdpt_dev - ditagih_dev - real
        # K-215b biaya sambung
        aktiv_tagih = baru * oc_val('L3.OPS78.BIAYA_AKTIVASI_E10', o, c, t)
        aktiv_pdpt = s0['aktiv'] / umur
        aktiv1 = s0['aktiv'] + aktiv_tagih - aktiv_pdpt
        # K-220 prabayar
        pr = PORSI_PRA[o]
        berulang = abon + pakai_ - disk - sla - real
        diakui = berulang * pr
        kedal = s0['muka'] * val('L3.OPS78.PORSI_KEDALUWARSA_E10', ix(o=o), t)
        target = diakui * val('L3.OPS78.HARI_MUKA_E10', ix(o=o), t) / DAYS[t]
        kas_muka = max(F(0), target - s0['muka'] + diakui + kedal)
        muka1 = s0['muka'] + kas_muka - diakui - kedal
        kotor = abon + pakai_ + komp + pdpt_dev + aktiv_pdpt + kedal          # lisensi, pemeliharaan nol (K-215)
        neto = kotor - disk - sla - real
        # K-221 pascabayar
        pasca = berulang * (1 - pr) + komp
        belum1 = pasca * val('L3.OPS78.HARI_BELUM_TAGIH_E10', ix(o=o), t) / DAYS[t]
        # K-222 tagihan terbit
        tagih_rp = neto - diakui - kedal - (belum1 - s0['belum']) + (aktiv1 - s0['aktiv']) - (bundel1 - s0['bundel'])
        # K-223 komisi
        kom_kap = baru * oc_val('L2.E10.KOMISI_UNIT', o, c, t)
        kom_amort = s0['komisi'] / umur
        komisi1 = s0['komisi'] + kom_kap - kom_amort
        kom_perp = pl['awal'] * val('L2.E10.PORSI_PERPANJANG', ix(o=o), t) * val('L2.E10.KOMISI_PERP_UNIT', ix(o=o, c=c), t)
        # K-224 iuran
        iuran = kotor * val('L2.E10.PUNGUTAN_PCT', ix(c=c), t)
        RV[t][(o, c)] = dict(tagih=tg, baru=baru, abon=abon, volp=volp, blok=blok, bill=bill, pakai=pakai_, voltag=voltag, disk=disk,
                             menit=menit, sla=sla, komp=komp, dev=dev, pdpt_dev=pdpt_dev, ditagih_dev=ditagih_dev,
                             bundel0=s0['bundel'], real=real, bundel1=bundel1, aktiv0=s0['aktiv'], aktiv_tagih=aktiv_tagih,
                             aktiv_pdpt=aktiv_pdpt, aktiv1=aktiv1, berulang=berulang, diakui=diakui, muka0=s0['muka'], kedal=kedal,
                             target=target, kas_muka=kas_muka, muka1=muka1, kotor=kotor, neto=neto, pasca=pasca,
                             belum0=s0['belum'], belum1=belum1, tagih_rp=tagih_rp, komisi0=s0['komisi'], kom_kap=kom_kap,
                             kom_amort=kom_amort, komisi1=komisi1, kom_perp=kom_perp, iuran=iuran, umur=umur)
        st10[(o, c)] = dict(bundel=bundel1, aktiv=aktiv1, muka=muka1, belum=belum1, komisi=komisi1)

# K-224 utang iuran, K-229c perangkat lunak, K-229d garansi
E10 = {}
ut_iur = sa('L2.E10.SALDO_PUNGUTAN'); pl_siap = sa('L2.E10.ASET_PL_SIAP'); pl_dev = sa('L2.E10.ASET_PL_DEV')
gar = sa('L2.E10.SALDO_GARANSI'); prov_rugi = sa('L2.E10.PROVISI_RUGI')
for t in T:
    iur_tot = sum(RV[t][oc]['iuran'] for oc in OC)
    ut1 = iur_tot * val('L2.E10.HARI_BAYAR_PUNGUTAN', '', t) / DAYS[t]
    rilis = (pl_dev + 0) * val('L2.E10.PORSI_RILIS', '', t)
    amort_pl = pl_siap / val('L2.E10.UMUR_MANFAAT', '', t)
    siap1 = pl_siap + rilis - amort_pl; dev1 = pl_dev - rilis
    gar_o = {o: sum(RV[t][(oo, c)]['pdpt_dev'] for (oo, c) in OC if oo == o) * val('L2.E10.GARANSI_PCT', ix(o=o), t) for o in O_}
    klaim = gar * val('L2.E10.PORSI_SELESAI_GARANSI', '', t)
    gar1 = gar + sum(gar_o.values()) - klaim
    E10[t] = dict(iur_tot=iur_tot, ut_iur0=ut_iur, ut_iur1=ut1, amort_pl=amort_pl, siap0=pl_siap, siap1=siap1, pldev1=dev1,
                  gar_o=gar_o, gar0=gar, klaim=klaim, gar1=gar1, prov_rugi=prov_rugi)
    ut_iur, pl_siap, pl_dev, gar = ut1, siap1, dev1, gar1

# K-229, K-229a, K-229b, K-230..K-237 biaya dan pool E10
POOL10_GERAK = {'pusat data tagihan': 'L2.E10.POOL_PUSAT_DATA_TARIF', 'pemeliharaan jaringan distribusi umum': 'L2.E10.POOL_PEML_PLATFORM_TARIF'}
POOL10_DASAR = {'pusat data tagihan': 'L3.OPS78.POOL_PUSAT_DATA_DASAR_E10', 'keamanan jaringan': 'L3.OPS78.POOL_KEAMANAN_DASAR_E10',
                'pemeliharaan jaringan distribusi umum': 'L3.OPS78.POOL_PEML_PLATFORM_DASAR_E10', 'asuransi jaringan': 'L3.OPS78.POOL_ASURANSI_DASAR_E10'}
for t in T:
    I = IINF[t]; e = E10[t]; tg = TAGIH_O[t]
    perpakai = {o: tg[o] * sum(val('L3.OPS78.PAKAI_BIAYA_E10', ix(o=o, y=y), t) * val('L3.OPS78.HARGA_BIAYA_E10', ix(y=y), t) for y in Y) * (1 + SBHN[t]) for o in O_}
    dukung = {o: tg[o] * val('L2.E10.TIKET_PER_PEL', ix(o=o), t) * val('L2.E10.BIAYA_TIKET', ix(o=o), t) * I for o in O_}
    volnet = val('L3.OPS78.VOL_DISTRIBUSI_E10', '', t)
    bpu = E3[t]['internal'] / volnet if volnet else F(0)
    pasokan = volnet * bpu
    voltag_tot = sum(RV[t][oc]['voltag'] for oc in OC)
    susut = volnet - voltag_tot
    sdm10 = SD[t]['LANGSUNG']['tot'] * PB10
    jam_fase = val('L2.E10.JAM_FASE', ix(h=mem('h', 'E10')[0]), t)
    biaya_jam = sdm10 / (val('L2.E10.JAM_OPERASI', '', t) + jam_fase)
    pkap = val('L2.E10.PORSI_KAPITAL', ix(h=mem('h', 'E10')[0]), t)
    kapital = jam_fase * biaya_jam * pkap; rd_ = jam_fase * biaya_jam * (1 - pkap)
    pool1 = sdm10 - kapital - rd_
    # K-230
    beban_w = {w: sum(tg[o] * val('L3.OPS78.MUATAN_PEL_E10', ix(o=o), t) * val('L3.OPS78.PORSI_SEGMEN_E10', ix(o=o, w=w), t) for o in O_) for w in W_}
    kapw = {w: val('L3.OPS78.KAP_JARINGAN_E10', ix(w=w), t) for w in W_}
    utilw = {w: (beban_w[w] / kapw[w] if kapw[w] else F(0)) for w in W_}
    umax = max(utilw.values()); penentu = max(W_, key=lambda w: utilw[w])
    fs = min(F(1), umax / val('L3.OPS78.KAP_NORMAL_E10', '', t))
    # K-231 pool
    pool = {G10[0]: pool1, G10[1]: SD[t]['TIDAK_LANGSUNG']['tot'] * PB10, G10[2]: SD[t]['STAF_PABRIK']['tot'] * PB10,
            G10[3]: PENY_PABRIK[t] * PB10}
    for g, pid in POOL10_DASAR.items():
        pool[g] = val(pid, '', t) * I * ((1 + SENR[t]) if g == 'pusat data tagihan' else 1)
    jl = {o: val('L3.OPS78.JAM_ORANG_PLAN_E10', ix(o=o), t) for o in O_}
    js = {o: val('L3.OPS78.JAM_MESIN_PLAN_E10', ix(o=o), t) for o in O_}
    gerak = {'pusat data tagihan': val(POOL10_GERAK['pusat data tagihan'], '', t) * sum(js.values()) * I * (1 + SENR[t]),
             'pemeliharaan jaringan distribusi umum': val(POOL10_GERAK['pemeliharaan jaringan distribusi umum'], '', t) * sum(tg.values()) * I}
    gerak_o = {o: (gerak['pusat data tagihan'] * js[o] / sum(js.values()) if sum(js.values()) else F(0))
               + (gerak['pemeliharaan jaringan distribusi umum'] * tg[o] / sum(tg.values()) if sum(tg.values()) else F(0)) for o in O_}
    basis = {}
    for g in G10:
        if g in (G10[0], G10[1], G10[2], 'keamanan jaringan'): basis[g] = jl
        elif g == 'pemeliharaan jaringan distribusi umum': basis[g] = tg
        else: basis[g] = js
    var = {g: pool[g] * val('L3.OPS78.POOL_VAR_PCT_E10', ix(g=g), t) for g in G10}
    tet = {g: pool[g] - var[g] for g in G10}
    serap = {g: tet[g] * fs for g in G10}
    idle = sum(tet[g] - serap[g] for g in G10)
    alok = {o: {} for o in O_}
    for g in G10:
        sb = sum(basis[g].values())
        for o in O_: alok[o][g] = (var[g] + serap[g]) * basis[g][o] / sb if sb else F(0)
        if not sb: idle += var[g] + serap[g]
    ovh_o = {o: sum(alok[o].values()) + gerak_o[o] for o in O_}
    iur_o = {o: sum(RV[t][(oo, c)]['iuran'] for (oo, c) in OC if oo == o) for o in O_}
    hpp_lgs = {o: perpakai[o] + dukung[o] + ovh_o[o] + iur_o[o] + e['gar_o'][o] for o in O_}
    hpp_dev = sum(INV10[t][v]['hpp'] for v in V); peny_dev = sum(INV10[t][v]['peny'] for v in V)
    hpp10 = sum(hpp_lgs.values()) + hpp_dev + pasokan + e['amort_pl'] + peny_dev + idle
    pool_tunai = sum(pool[g] for g in POOL10_DASAR) + sum(gerak.values())
    ovh_tunai = pool_tunai + sum(perpakai.values()) + sum(dukung.values())
    neto_c = {c: sum(RV[t][(o, cc)]['neto'] for (o, cc) in OC if cc == c) for c in C}
    tagih_c = {c: sum(RV[t][(o, cc)]['tagih_rp'] for (o, cc) in OC if cc == c) for c in C}
    dppn_c = {c: sum(RV[t][(o, cc)]['tagih_rp'] + RV[t][(o, cc)]['kas_muka'] for (o, cc) in OC if cc == c) for c in C}
    tagih_pel_c = {c: sum(RV[t][(o, cc)]['tagih'] for (o, cc) in OC if cc == c) for c in C}
    e.update(perpakai=perpakai, dukung=dukung, volnet=volnet, bpu=bpu, pasokan=pasokan, voltag_tot=voltag_tot, susut=susut,
             sdm10=sdm10, biaya_jam=biaya_jam, pool1=pool1, kapital=kapital, rd=rd_, beban_w=beban_w, kapw=kapw, utilw=utilw,
             umax=umax, penentu=penentu, fs=fs, pool=pool, gerak=gerak, gerak_o=gerak_o, basis=basis, var=var, tet=tet,
             serap=serap, idle=idle, alok=alok, ovh_o=ovh_o, iur_o=iur_o, hpp_lgs=hpp_lgs, hpp_dev=hpp_dev, peny_dev=peny_dev,
             hpp=hpp10, pool_tunai=pool_tunai, ovh_tunai=ovh_tunai, neto_c=neto_c, tagih_c=tagih_c, dppn_c=dppn_c,
             tagih_pel_c=tagih_pel_c, beli=sum(INV10[t][v]['beli_rp'] for v in V),
             pengadaan=sum(INV10[t][v]['pengadaan'] for v in V),
             kom_amort=sum(RV[t][oc]['kom_amort'] for oc in OC), kom_perp=sum(RV[t][oc]['kom_perp'] for oc in OC),
             kom_kap=sum(RV[t][oc]['kom_kap'] for oc in OC),
             belum=sum(RV[t][oc]['belum1'] for oc in OC), bundel=sum(RV[t][oc]['bundel1'] for oc in OC),
             komisi=sum(RV[t][oc]['komisi1'] for oc in OC), muka=sum(RV[t][oc]['muka1'] for oc in OC),
             aktiv=sum(RV[t][oc]['aktiv1'] for oc in OC), pers=sum(INV10[t][v]['ev'] for v in V),
             nb_dev=sum(INV10[t][v]['nb1'] for v in V))

# ==================================================================== LAPIS UMUM: laporan
GA_IDS = ['L1.10.SEWA_KANTOR_DASAR', 'L1.10.UTIL_KANTOR_DASAR', 'L1.10.KOMUNIKASI_DASAR', 'L1.10.ATK_DASAR', 'L1.10.PERJALANAN_DASAR',
          'L1.10.PROFESIONAL_DASAR', 'L1.10.IZIN_DASAR', 'L1.10.ASURANSI_DASAR', 'L1.10.TI_DASAR', 'L1.10.PEML_KANTOR_DASAR',
          'L1.10.REPRESENTASI_DASAR', 'L1.10.SUMBANGAN_DASAR', 'L1.10.BANK_DASAR', 'L1.10.LAIN_UMUM_DASAR']
GA_AKUN = ['GA_SEWA_KANTOR', 'GA_UTIL_KANTOR', 'GA_KOMUNIKASI', 'GA_ATK', 'GA_PERJALANAN', 'GA_PROFESIONAL', 'GA_IZIN',
           'GA_ASURANSI', 'GA_TI', 'GA_PEML_KANTOR', 'GA_REPRESENTASI', 'GA_SUMBANGAN', 'GA_BANK', 'GA_LAIN_UMUM']
R = {}
st = dict(kas=sa('L1.15.KAS'), piut={c: sa('L1.14.PIUTANG', ix(c=c)) for c in C}, ckpn={c: sa('L1.14.CKPN_SALDO', ix(c=c)) for c in C},
          akr=sa('L1.12.AKRUAL'), ub=sa('L1.14.UTANG_BAHAN'), ul=sa('L1.14.UTANG_LAIN'), imb=sa('L1.9.LIAB_IMBALAN'),
          ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'), ki=sa('L1.12.PINJAMAN', ix(f=FAS[0])),
          rk=sa('L1.12.PINJAMAN', ix(f=FAS[1])), modal=sa('L1.13.MODAL'), sl=sa('L1.13.SALDO_LABA'), oci=sa('L1.13.AKUM_OCI'),
          prov=sa('L1.12.PROVISI'), ptg=sa('L1.13.PAJAK_TANGGUHAN_SALDO'),
          ug={k: sa('L1.9.UTANG_GAJI', ix(k=k)) for k in K}, ubp={k: sa('L1.9.UTANG_BPJS', ix(k=k)) for k in K},
          lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0))

def neraca_awal():
    piut = sum(st['piut'].values()); ck = sum(st['ckpn'].values())
    pers = (sum(sa('L2.E3.SALDO_BAHAN', ix(m=m)) for m in M) + sum(sa('L2.E3.SALDO_WIP', ix(p=p)) for p in P)
            + sum(sa('L2.E3.SALDO_JADI', ix(p=p)) for p in P) + sum(sa('L2.E10.SALDO_PERANGKAT', ix(v=v)) for v in V))
    aset_lain10 = sum(sa('L2.E10.ASET_BELUM_TAGIH', ix(o=o, c=c)) + sa('L2.E10.ASET_BUNDEL', ix(o=o, c=c)) + sa('L2.E10.ASET_KOMISI', ix(o=o, c=c)) for (o, c) in OC)
    mka = piut - ck + pers + aset_lain10 + sa('L1.12.PREPAID_SALDO')
    liab_lain = (sa('L2.E3.SALDO_PROVISI_LAIN') + sa('L2.E3.SALDO_UTANG_ROYALTI')
                 + sum(sa('L2.E10.SALDO_MUKA', ix(o=o, c=c)) + sa('L2.E10.SALDO_AKTIVASI', ix(o=o, c=c)) for (o, c) in OC)
                 + sa('L2.E10.SALDO_PUNGUTAN') + sa('L2.E10.SALDO_GARANSI') + sa('L2.E10.PROVISI_RUGI'))
    mkl = (st['ub'] + st['ul'] + st['akr'] + sum(sa('L1.9.UTANG_THR', ix(k=k)) for k in K) + sum(st['ug'].values())
           + sum(st['ubp'].values()) + sum(sa('L1.9.UTANG_BONUS', ix(k=k)) for k in K) + st['imb'] + st['pph'] + st['ppn']
           + st['prov'] + liab_lain)
    fa = sum(AS[a]['h0'] - AS[a]['ak0'] + AS[a]['adp0'] for a in A)
    aset_eng = sa('L2.E3.SALDO_ASET_LAIN') + sa('L2.E10.ASET_PL_DEV') + sa('L2.E10.ASET_PL_SIAP') + sum(sa('L2.E10.ASET_PERANGKAT', ix(v=v)) for v in V)
    aset = st['kas'] + mka + fa + sa('L1.12.ROU', ix(l=SEWA)) + aset_eng + st['ptg']
    liab = mkl + st['ki'] + st['rk'] + sa('L1.12.LIAB_SEWA', ix(l=SEWA))
    return dict(mka=mka, mkl=mkl, aset=aset, liab=liab, ek=st['modal'] + st['sl'] + st['oci'])
OPEN = neraca_awal()
prev = dict(mka=OPEN['mka'], mkl=OPEN['mkl'])

for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]; e3 = E3[t]; e10 = E10[t]; k17 = K17[t]
    # pendapatan dan beban pokok (K-242, K-243)
    neto_c = {c: e3['neto_c'][c] + e10['neto_c'][c] for c in C}
    internal = e3['internal']           # porsi internal E10 kosong
    pend = sum(neto_c.values()) - internal
    hpp = e3['hpp'] + e10['hpp'] - internal
    # beban penjualan (K-40..K-44, K-90)
    unit_c = {c: e3['vol_c'][c] + e10['tagih_pel_c'][c] for c in C}
    kirim = sum(unit_c[c] * val('L1.8.KIRIM_UNIT', ix(c=c), t) for c in C)
    komisi = sum(neto_c[c] * val('L1.8.KOMISI_PCT', ix(c=c), t) for c in C)
    promosi = val('L1.8.PROMOSI_DASAR', '', t) * I
    listing = sum(val('L1.8.LISTING', ix(c=c), t) for c in C)
    dasar_piut = {c: e3['dasar_c'][c] + e10['tagih_c'][c] for c in C}
    pkena = {c: val('L1.13.PORSI_KENA_PPN', ix(c=c), t) for c in C}
    piut = {c: dasar_piut[c] * (1 + pkena[c] * TPPN) * val('L1.14.DSO', ix(c=c), t) / D for c in C}
    ckpn = {c: piut[c] * val('L1.14.CKPN_PCT', ix(c=c), t) for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = sum(FA[t][a]['peny'] for a in A if FA[t][a]['tuj'] == 'JUAL') + (LS[t]['peny'] if SW_TUJ == 'JUAL' else 0)
    jual_eng = e10['kom_amort'] + e10['kom_perp']
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + jual_eng
    # beban umum (K-45)
    ga = {gid: val(gid, ix(d=DEPT), t) * I for gid in GA_IDS}
    ga_tot = sum(ga.values())
    peny_umum = sum(FA[t][a]['peny'] for a in A if FA[t][a]['tuj'] == 'UMUM') + (LS[t]['peny'] if SW_TUJ == 'UMUM' else 0)
    imbal = val('L1.9.IMBALAN_KERJA', '', t)
    alokasi = val('L1.18.BIAYA_BERSAMA', '', t) * val('L1.18.PORSI_ENTITAS', '', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + imbal + PP[t]['amort'] + alokasi
    # lain-lain, keuangan (K-100)
    laba_lepas = sum(FA[t][a]['laba'] for a in A)
    prov_beban = val('L1.12.PROVISI_BEBAN', '', t); prov_pakai = val('L1.12.PROVISI_PAKAI', '', t)
    lain_in = val('L1.15.LAIN_LAIN', '', t)
    lain = laba_lepas + lain_in - prov_beban - e10['rd']
    ebit = pend - hpp - bj - bu + lain
    peny_reg = sum(FA[t][a]['peny'] for a in A)
    peny_tot = peny_reg + LS[t]['peny'] + k17['depl'] + e10['amort_pl'] + e10['peny_dev']
    bunga_ki = st['ki'] * val('L1.12.BUNGA_PCT', ix(f=FAS[0])) / 12
    bunga_rk = st['rk'] * val('L1.12.BUNGA_PCT', ix(f=FAS[1])) / 12
    pdpt_bunga = val('L1.15.PDPT_BUNGA', '', t)
    keu = bunga_ki + bunga_rk + LS[t]['bunga'] + k17['akr'] - pdpt_bunga
    lsp = ebit - keu
    # pajak (K-83..K-87)
    kor = val('L1.13.KOREKSI', '', t)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += kor
    pkp = st['lsp_ytd'] + st['kor_ytd'] - val('L1.13.RUGI_FISKAL_AWAL')
    pph_ytd = max(F(0), pkp) * TPPH
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    ptg1 = val('L1.13.PAJAK_TANGGUHAN_SALDO', '', t)
    btg = st['ptg'] - ptg1
    lb = lsp - pph - btg
    ukur = val('L1.9.UKUR_ULANG', '', t)
    oci = -ukur
    # PPN (K-80..K-82)
    dppn_c = {c: e3['dasar_c'][c] + e10['dppn_c'][c] for c in C}
    ppn_k = sum(dppn_c[c] * pkena[c] for c in C) * TPPN
    beli_bersih = e3['beli'] + e10['beli'] + e10['pasokan'] - internal
    ovh_tunai = CO[t]['_']['ovh_tunai'] + e10['ovh_tunai']
    dasar_lain = ga_tot + ovh_tunai + kirim + promosi + listing + e10['kom_perp']
    capex = sum(FA[t][a]['capex'] for a in A)
    tanpa_utang = k17['capx'] + e10['pengadaan']
    ppn_m = (beli_bersih + dasar_lain + capex + tanpa_utang) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph25 = val('L1.13.PPH25', '', t); pph29 = val('L1.13.BAYAR_PPH29', '', t)
    pph_akhir = st['pph'] + pph - pph25 - pph29
    # modal kerja (K-90..K-96)
    ub = beli_bersih * (1 + TPPN * PMASUK) * val('L1.14.DPO_BAHAN', '', t) / D
    ul = dasar_lain * (1 + TPPN * PMASUK) * val('L1.14.DPO_LAIN', '', t) / D
    akr = (ga_tot + ovh_tunai) * val('L1.12.HARI_AKRUAL', '', t) / D
    imb = st['imb'] + imbal - val('L1.9.BAYAR_PESANGON', '', t) + ukur
    prov = st['prov'] + prov_beban - prov_pakai
    pers_b = sum(BH[t][m]['ev'] for m in M); pers_w = sum(CO[t][p]['wip1'] for p in P); pers_j = sum(CO[t][p]['fg1'] for p in P)
    pers = pers_b + pers_w + pers_j + e10['pers']
    aset_lain = e10['belum'] + e10['bundel'] + e10['komisi']
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    liab_lain = k17['prov1'] + k17['ut1'] + e10['muka'] + e10['aktiv'] + e10['ut_iur1'] + e10['gar1'] + e10['prov_rugi']
    mka = sum(piut.values()) - sum(ckpn.values()) + pers + aset_lain + PP[t]['akhir']
    mkl = ub + ul + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + prov + liab_lain
    # arus kas (K-103)
    op = lb + peny_tot + btg - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl']) - ukur
    hasil = sum(FA[t][a]['hasil'] for a in A)
    inv = hasil - capex - k17['capx'] - e10['kapital'] - e10['pengadaan']
    angs = val('L1.12.ANGSURAN', ix(f=FAS[0]), t); cair = val('L1.12.CAIR', ix(f=FAS[0]), t)
    div = val('L1.13.DIVIDEN', '', t); setmod = val('L1.13.SETOR_MODAL', '', t)
    fin0 = cair - angs - LS[t]['pokok'] + setmod - div
    kas_pre = st['kas'] + op + inv + fin0
    KAS_MIN = val('L1.12.KAS_MIN'); PLAFON = val('L1.12.PLAFON', ix(f=FAS[1]))
    rv = min(KAS_MIN - kas_pre, PLAFON - st['rk']) if kas_pre < KAS_MIN else -min(kas_pre - KAS_MIN, st['rk'])
    fin = fin0 + rv
    kas = kas_pre + rv
    # neraca (K-102)
    fa_h = sum(FA[t][a]['h'] for a in A); fa_ak = sum(FA[t][a]['ak'] for a in A); adp = sum(FA[t][a]['adp'] for a in A)
    aset_eng = k17['aset1'] + e10['siap1'] + e10['pldev1'] + e10['nb_dev']
    ki = st['ki'] + cair - angs; rk = st['rk'] + rv
    sl = st['sl'] + lb - div; akum_oci = st['oci'] + oci; modal = st['modal'] + setmod
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + aset_eng + ptg1
    liab = mkl + ki + rk + LS[t]['liab']
    ek = modal + sl + akum_oci
    # kas metode langsung (pemeriksaan independen)
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['upah'] - (SD[t][k]['ug'] - st['ug'][k]) + SD[t][k]['bpjs'] - (SD[t][k]['ub'] - st['ubp'][k])
                  + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    masuk = (sum(dasar_piut[c] * (1 + pkena[c] * TPPN) for c in C) - (sum(piut.values()) - sum(st['piut'].values()))
             + sum(RV[t][oc]['kas_muka'] for oc in OC) * 1 + hasil + pdpt_bunga + lain_in + cair + setmod + max(F(0), rv))
    # PPN keluaran atas kas prabayar: porsi kena PPN ritel nol, jadi kas prabayar diterima tanpa PPN
    masuk += sum(RV[t][oc]['kas_muka'] for oc in OC if pkena[oc[1]]) * 0
    keluar = (beli_bersih * (1 + TPPN * PMASUK) - (ub - st['ub']) + dasar_lain * (1 + TPPN * PMASUK) - (ul - st['ul']) - (akr - st['akr'])
              + komisi + alokasi + sdm_kas + val('L1.9.BAYAR_PESANGON', '', t) + PP[t]['bayar'] + capex * (1 + TPPN * PMASUK)
              + tanpa_utang * (1 + TPPN * PMASUK) + LS[t]['bayar'] + bunga_ki + bunga_rk + angs + setor + pph25 + pph29 + div
              + max(F(0), -rv) + prov_pakai
              + k17['real'] + (k17['retr'] - (k17['ut1'] - k17['ut0'])) + (e10['iur_tot'] - (e10['ut_iur1'] - e10['ut_iur0']))
              + e10['klaim'] + e10['kom_kap'])
    kas_langsung = st['kas'] + masuk - keluar
    R[t] = dict(neto_c=neto_c, internal=internal, pend=pend, hpp=hpp, unit_c=unit_c, kirim=kirim, komisi=komisi, promosi=promosi,
                listing=listing, dasar_piut=dasar_piut, piut=piut, ckpn=ckpn, ckpn0=sum(st['ckpn'].values()), bck=bck,
                peny_jual=peny_jual, jual_eng=jual_eng, bj=bj, ga=ga, ga_tot=ga_tot, peny_umum=peny_umum, imbal=imbal,
                alokasi=alokasi, bu=bu, laba_lepas=laba_lepas, prov_beban=prov_beban, lain_in=lain_in, lain=lain, ebit=ebit,
                peny_reg=peny_reg, peny_tot=peny_tot, ebitda=ebit + peny_tot, bunga_ki=bunga_ki, bunga_rk=bunga_rk,
                pdpt_bunga=pdpt_bunga, keu=keu, lsp=lsp, kor=kor, pkp=pkp, pph_ytd=pph_ytd, pph=pph, ptg0=st['ptg'], ptg1=ptg1,
                btg=btg, lb=lb, ukur=ukur, oci=oci, dppn_c=dppn_c, ppn_k=ppn_k, beli_bersih=beli_bersih, ovh_tunai=ovh_tunai,
                dasar_lain=dasar_lain, capex=capex, tanpa_utang=tanpa_utang, ppn_m=ppn_m, setor=setor, ppn_awal=st['ppn'],
                ppn_akhir=ppn_akhir, pph25=pph25, pph29=pph29, pph_awal=st['pph'], pph_akhir=pph_akhir, ub=ub, ul=ul, akr=akr,
                imb=imb, prov=prov, prov_pakai=prov_pakai, pers_b=pers_b, pers_w=pers_w, pers_j=pers_j, pers=pers,
                aset_lain=aset_lain, thr=thr, bon=bon, ug=ug, ubp=ubp, liab_lain=liab_lain, mka=mka, mkl=mkl,
                mka0=prev['mka'], mkl0=prev['mkl'], op=op, hasil=hasil, inv=inv, angs=angs, cair=cair, div=div, fin0=fin0,
                kas_pre=kas_pre, rv=rv, fin=fin, kas0=st['kas'], kas=kas, kas_langsung=kas_langsung, fa_h=fa_h, fa_ak=fa_ak,
                adp=adp, aset_eng=aset_eng, ki=ki, rk=rk, ki0=st['ki'], rk0=st['rk'], sl=sl, sl0=st['sl'], akum_oci=akum_oci,
                modal=modal, aset=aset, liab=liab, ek=ek, rou=LS[t]['rou'], liab_sewa=LS[t]['liab'], prepaid=PP[t]['akhir'])
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, ki=ki, rk=rk, sl=sl,
              oci=akum_oci, prov=prov, ptg=ptg1, modal=modal,
              ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K})
    prev = dict(mka=mka, mkl=mkl)

# ------------------------------------------------------------------ pemeriksaan sendiri
def periksa():
    out = [('2026-12', 'neraca pembuka: aset - liab - ekuitas', OPEN['aset'] - OPEN['liab'] - OPEN['ek'])]
    for t in T:
        x = R[t]; c3 = CO[t]['_']; e = E10[t]
        out.append((t, 'aset - liab - ekuitas', x['aset'] - x['liab'] - x['ek']))
        out.append((t, 'kas tidak langsung - kas langsung', x['kas'] - x['kas_langsung']))
        out.append((t, 'kas awal + arus kas bersih - kas akhir', x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']))
        out.append((t, 'E3 pool dasar - (alokasi + menganggur)', sum(c3['pool'].values()) - sum(CO[t][p]['ovh_alok'] for p in P) - c3['idle']))
        out.append((t, 'E3 gerak - alokasi gerak', c3['gerak_tot'] - sum(CO[t][p]['ovh_gerak'] for p in P)))
        out.append((t, 'E3 SDM langsung bagian E3 - upah produk', c3['Lg3'] - sum(CO[t][p]['upah'] for p in P)))
        out.append((t, 'E10 pool dasar + gerak - (overhead golongan + menganggur)',
                    sum(e['pool'].values()) + sum(e['gerak'].values()) - sum(e['ovh_o'].values()) - e['idle']))
        out.append((t, 'porsi bersama E3 + E10 - 1', PB3 + PB10 - 1))
        out.append((t, 'pendapatan internal - beban pokok gas dan air', E3[t]['internal'] - CO[t][GAS]['hpp'] - CO[t][AIR]['hpp']))
        out.append((t, 'biaya pasokan - penjualan internal', e['pasokan'] - E3[t]['internal']))
        for p in P:
            for s in S:
                r_ = PR[t][p]; out.append((t, f'massa {p}/{s}', r_['uin'][s] * (1 - rend(p, s)) - (r_['uin'][s] - r_['uout'][s])))
        for m in M:
            h = BH[t][m]; out.append((t, f'mutasi bahan {m}', h['sv'] + h['beli_rp'] - h['use_rp'] - h['ev']))
        for v in V:
            d = INV10[t][v]; out.append((t, f'mutasi perangkat {v}', d['sv'] + d['beli_rp'] - d['hpp'] - d['ev']))
        k = K17[t]; out.append((t, 'mutasi provisi pembongkaran', k['prov0'] + k['bprov'] + k['akr'] - k['real'] - k['prov1']))
        out.append((t, 'mutasi aset kelolaan', k['aset0'] + k['capx'] - k['depl'] - k['aset1']))
        for oc in OC:
            r = RV[t][oc]
            out.append((t, f'mutasi muka {oc}', r['muka0'] + r['kas_muka'] - r['diakui'] - r['kedal'] - r['muka1']))
            out.append((t, f'mutasi bundel {oc}', r['bundel0'] + r['pdpt_dev'] - r['ditagih_dev'] - r['real'] - r['bundel1']))
    return out

if __name__ == '__main__':
    print('neraca pembuka', float(OPEN['aset']), float(OPEN['liab'] + OPEN['ek']))
    for t in T:
        x = R[t]; cap = CAP[t]; e = E10[t]
        print('==', t, 'hk', cap['hk'])
        print(' util E3', {s: round(float(cap['util'][s]), 4) for s in S}, 'fs', round(float(cap['fs']), 6), 'shift', cap['shift'])
        print(' util E10', {w: round(float(e['utilw'][w]), 4) for w in W_}, 'fs', round(float(e['fs']), 6))
        print(' cpp', {p: round(float(CO[t][p]['cpp']), 4) for p in P})
        print(' internal', rnd(E3[t]['internal']), 'hpp E3', rnd(E3[t]['hpp']), 'hpp E10', rnd(e['hpp']), 'idle3', rnd(CO[t]['_']['idle']), 'idle10', rnd(e['idle']))
        print(' pend', rnd(x['pend']), 'hpp', rnd(x['hpp']), 'bj', rnd(x['bj']), 'bu', rnd(x['bu']), 'lain', rnd(x['lain']),
              'ebit', rnd(x['ebit']), 'keu', rnd(x['keu']), 'pph', rnd(x['pph']), 'lb', rnd(x['lb']))
        print(' kas', rnd(x['kas']), 'op', rnd(x['op']), 'inv', rnd(x['inv']), 'fin', rnd(x['fin']), 'rv', rnd(x['rv']),
              'ppn', rnd(x['ppn_akhir']), 'pph', rnd(x['pph_akhir']), 'aset', rnd(x['aset']))
    bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
    print('periksa: selisih tidak nol =', bad)
