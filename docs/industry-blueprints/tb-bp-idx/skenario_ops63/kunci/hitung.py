# Hitung tangan KUNCI OPS-63 (penyusun kunci), langsung dari KEBIJAKAN.md OPS-63 dan masukan/*.csv apa adanya.
# Tidak membaca registry, mesin, atau paket. Presisi penuh (Fraction); pembulatan hanya saat menulis.
# Lapis umum mengikuti pola skenario_ops46/hitung.py, dibaca ulang butir per butir terhadap OPS-63.
import csv
from fractions import Fraction as F

OUT = '/home/claude/backtest/OPS-63'
MAS = OUT + '/masukan'
def rd(p):
    with open(p, encoding='utf-8', newline='') as f: return list(csv.DictReader(f))

PER = rd(MAS + '/periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ANG = {}
for r in rd(MAS + '/anggota.csv'): ANG.setdefault((r['lingkup'], r['dimensi']), []).append(r['anggota'])

# ------------------------------------------------------------------ pembaca isian
ISI, PAKAI_ISI = {}, set()
for r in rd(MAS + '/isian.csv'):
    k_ = (r['id'], r['indeks'], r['periode']); assert k_ not in ISI, k_
    ISI[k_] = r['nilai']
def raw(id_, t='*', **ix):
    idx = '|'.join(f'{a}={b}' for a, b in ix.items())
    for p in (t, '*'):
        if (id_, idx, p) in ISI:
            PAKAI_ISI.add((id_, idx, p)); return ISI[(id_, idx, p)]
    return None
def g(id_, t='*', **ix):                                   # K-04: kosong berarti nol
    v = raw(id_, t, **ix)
    return F(v) if v not in (None, '') else F(0)
SA = {(r['id'], r['indeks']): F(r['nilai']) for r in rd(MAS + '/saldo_awal.csv')}
def s0(id_, **ix): return SA.get((id_, '|'.join(f'{a}={b}' for a, b in ix.items())), F(0))
TB0 = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}
L3 = 'L3.OPS63.'

# ------------------------------------------------------------------ anggota
C = ANG[('L1', 'c')]; JO, HWL, PRC, LYC = C
P8 = ANG[('E8', 'p')]; JK, HW, LS_ = P8
R8 = ANG[('E8', 'r')]
S8 = ANG[('E8', 's')][0]
M8 = ANG[('E8', 'm')]; MHW, MLS = M8
G8 = ANG[('E8', 'g')]
R7 = ANG[('E7', 'r')]; PR, LY = R7
I7 = ANG[('E7', 'i')]
M7 = ANG[('E7', 'm')][0]
S7 = ANG[('E7', 's')][0]
G7 = ANG[('E7', 'g')]
K = ANG[('L1', 'k')]; A = ANG[('L1', 'a')]; DEPT = ANG[('L1', 'd')]; SW = ANG[('L1', 'l')][0]
KI, RK = ANG[('L1', 'f')]
PEMILIK = {PR: raw(L3 + 'PEMILIK_PROYEK'), LY: raw(L3 + 'PEMILIK_LAYANAN')}
assert PEMILIK == {PR: PRC, LY: LYC}

# ------------------------------------------------------------------ util
def fmt(x, d=2):
    s = f"{float(F(x)):,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())
def dec(x, d=6):
    x = F(x); n = rnd(x * 10 ** d); sg = '-' if n < 0 else ''; n = abs(n)
    return f"{sg}{n // 10**d}.{n % 10**d:0{d}d}"
def nxt(ti): return T[ti + 1] if ti < len(T) - 1 else T[ti]          # K-03
def mi(ym):
    y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
def bagi(a, b): return a / b if b else F(0)

# ------------------------------------------------------------------ indeks (K-07), hari kerja (K-05)
IINF, IUP = {}, {}
a, b = F(1), F(1)
for t in T:
    assert raw('L1.1.STATUS', t) == 'BP'
    a *= 1 + g('L1.1.INFLASI', t); b *= 1 + g('L1.1.NAIK_UPAH', t); IINF[t] = a; IUP[t] = b
HK = {t: DAYS[t] - g('L1.1.HARI_LIBUR', t) for t in T}
B8, B7 = g(L3 + 'PORSI_BERSAMA_E8'), g(L3 + 'PORSI_BERSAMA_E7')

# ================================================================== langkah 1: volume, jam, kapasitas
# ---- konsultasi (K-10..K-12, K-20..K-22)
V8 = {}
for t in T:
    v = {}
    v['orang'] = {r: g('L1.9.HC_DASAR', t, k='LANGSUNG') * g(L3 + 'PORSI_PERAN_E8', t, r=r) for r in R8}
    v['lepas'] = {r: g(L3 + 'HC_HARIAN_E8', t, r=r) for r in R8}
    v['jhari'] = {r: g(L3 + 'JAM_HARI_E8', t, r=r) for r in R8}
    v['hadir'] = {r: HK[t] - g(L3 + 'HARI_ABSEN_E8', t, r=r) for r in R8}
    v['lembur'] = {r: g(L3 + 'JAM_LEMBUR_E8', t, r=r) for r in R8}
    v['sedia'] = {r: (v['orang'][r] + v['lepas'][r]) * v['jhari'][r] * v['hadir'][r] for r in R8}
    v['kap'] = {r: v['sedia'][r] + v['lembur'][r] for r in R8}
    v['jam_lepas'] = sum(v['lepas'][r] * v['jhari'][r] * v['hadir'][r] for r in R8)
    v['alat_sedia'] = g(L3 + 'UNIT_ALAT_E8', t, s=S8) * g(L3 + 'JAM_OPERASI_ALAT_E8', t, s=S8) * HK[t] * (1 - g(L3 + 'HENTI_ALAT_E8', t, s=S8))  # memo
    v['jual'] = {(p, c): g(L3 + 'PERMINTAAN_E8', t, p=p, c=c) - g(L3 + 'TOLAK_UNIT_E8', t, p=p, c=c) for p in P8 for c in C}
    v['tak'] = {(p, c): g(L3 + 'VOL_TAK_TAGIH_E8', t, p=p, c=c) for p in P8 for c in C}
    v['tagih_p'] = {p: sum(v['jual'][(p, c)] for c in C) for p in P8}
    v['tak_p'] = {p: sum(v['tak'][(p, c)] for c in C) for p in P8}
    v['kerja'] = {p: v['tagih_p'][p] + v['tak_p'][p] for p in P8}
    v['vol_c'] = {c: sum(v['jual'][(p, c)] for p in P8) for c in C}
    v['ju'] = {(p, r): g(L3 + 'JAM_UNIT_E8', t, p=p, r=r) for p in P8 for r in R8}
    v['ulang'] = {p: g(L3 + 'ULANG_PCT_E8', t, p=p) for p in P8}
    v['tambah'] = {p: v['ulang'][p] + g(L3 + 'QC_PCT_E8', t, p=p) + g(L3 + 'TUNGGU_PCT_E8', t, p=p) for p in P8}
    v['butuh'] = {r: sum(v['kerja'][p] * v['ju'][(p, r)] * (1 + v['tambah'][p]) for p in P8) for r in R8}
    v['util'] = {r: bagi(v['butuh'][r], v['sedia'][r]) for r in R8}
    v['util_max'] = max(v['util'].values()); v['penentu'] = max(R8, key=lambda r: v['util'][r])
    v['terserap'] = min(F(1), bagi(sum(v['butuh'].values()), sum(v['kap'].values())))
    v['jo'] = {p: v['kerja'][p] * sum(v['ju'][(p, r)] for r in R8) * (1 + v['tambah'][p]) for p in P8}
    v['jl_u'] = {p: g(L3 + 'JAM_ALAT_UNIT_E8', t, p=p, s=S8) for p in P8}
    v['jl'] = {p: v['kerja'][p] * v['jl_u'][p] * (1 + v['ulang'][p]) for p in P8}
    V8[t] = v
# ---- proyek (K-110..K-113)
E7 = {}
vo_kum = {(r, i): s0('L2.E7.VOL_VO_KUM', r=r, i=i) for r in R7 for i in I7}
vs_kum = {r: s0('L2.E7.VO_SAH_KUM', r=r) for r in R7}
ev_kum = {r: s0('L2.E7.EV_KUM', r=r) for r in R7}
for t in T:
    e = {}
    e['koef'] = {i: g(L3 + 'KOEF_E7', t, i=i, m=M7) for i in I7}
    e['bahan_u'] = {i: e['koef'][i] * g(L3 + 'HARGA_ANGGARAN_E7', t, m=M7) for i in I7}
    RI = [(r, i) for r in R7 for i in I7]
    e['vrap'] = {(r, i): g(L3 + 'VOL_ITEM_E7', t, r=r, i=i) for r, i in RI}
    e['blu'] = {(r, i): e['bahan_u'][i] + g(L3 + 'UPAH_ANGGARAN_E7', t, r=r, i=i) + g(L3 + 'ALAT_ANGGARAN_E7', t, r=r, i=i) for r, i in RI}
    e['ang_ri'] = {x: e['vrap'][x] * e['blu'][x] for x in RI}
    e['ang'] = {r: sum(e['ang_ri'][(r, i)] for i in I7) for r in R7}
    e['ovh'] = {r: g(L3 + 'OVH_ANGGARAN_E7', t, r=r) for r in R7}
    e['rap'] = {r: e['ang'][r] + e['ovh'][r] for r in R7}
    e['nk'] = {r: g(L3 + 'HARGA_KONTRAK_E7', t, r=r) for r in R7}
    e['hvo'] = {(r, i): g('L2.E7.HARGA_VO', t, r=r, i=i) or e['nk'][r] * e['blu'][(r, i)] / e['ang'][r] for r, i in RI}
    e['vvo'] = {x: g('L2.E7.VOL_VO', t, r=x[0], i=x[1]) for x in RI}
    e['kurva'] = {x: g(L3 + 'KURVA_E7', t, r=x[0], i=x[1]) for x in RI}
    e['vol'] = {x: e['vrap'][x] * e['kurva'][x] + e['vvo'][x] for x in RI}
    e['nvo'] = {r: sum(e['vvo'][(r, i)] * e['hvo'][(r, i)] for i in I7) for r in R7}
    e['vo_sah'] = {r: e['nvo'][r] * g('L2.E7.VO_SAH_PCT', t, r=r) for r in R7}
    for x in RI: vo_kum[x] += e['vvo'][x]
    e['ev0'] = dict(ev_kum); e['vs0'] = dict(vs_kum)
    e['ev'] = {r: sum(e['vol'][(r, i)] * e['blu'][(r, i)] for i in I7) for r in R7}
    for r in R7: vs_kum[r] += e['vo_sah'][r]; ev_kum[r] += e['ev'][r]
    e['vs_kum'] = dict(vs_kum); e['ev_kum'] = dict(ev_kum)
    e['eff'] = {r: e['nk'][r] + vs_kum[r] for r in R7}
    e['ang_vo'] = {r: sum((e['vrap'][(r, i)] + vo_kum[(r, i)]) * e['blu'][(r, i)] for i in I7) for r in R7}
    e['prog'] = {r: ev_kum[r] / e['ang_vo'][r] for r in R7}
    # K-124, K-125, K-127
    e['ps'] = {x: g(L3 + 'PORSI_SUBKON_E7', t, r=x[0], i=x[1]) for x in RI}
    e['hs'] = {x: g(L3 + 'HARGA_SUBKON_E7', t, r=x[0], i=x[1]) for x in RI}
    e['subkon'] = {r: sum(e['vol'][(r, i)] * e['ps'][(r, i)] * e['hs'][(r, i)] for i in I7) for r in R7}
    e['jsd_u'] = {i: g(L3 + 'JAM_SD_E7', t, i=i, s=S7) for i in I7}
    e['jl'] = {r: sum(e['vol'][(r, i)] * e['jsd_u'][i] for i in I7) for r in R7}
    e['psewa'], e['tsewa'] = g('L2.E7.PORSI_SEWA', t, s=S7), g('L2.E7.TARIF_SEWA', t, s=S7)
    e['sedia'] = HK[t] * g(L3 + 'SHIFT_E7', t, s=S7) * g(L3 + 'JAM_SHIFT_E7', t, s=S7) * g(L3 + 'UNIT_SD_E7', t, s=S7) * (1 - g(L3 + 'HENTI_E7', t, s=S7))
    e['util'] = bagi(sum(e['jl'].values()) * (1 - e['psewa']), e['sedia'])
    e['sewa'] = {r: e['jl'][r] * e['psewa'] * e['tsewa'] for r in R7}
    e['ss'] = {r: e['subkon'][r] + e['sewa'][r] for r in R7}
    e['jou'] = {i: g(L3 + 'JAM_ORANG_E7', t, i=i) for i in I7}
    e['jo'] = {r: sum(e['vol'][(r, i)] * e['jou'][i] * (1 - e['ps'][(r, i)]) for i in I7) for r in R7}
    e['pakai'] = {r: sum(e['vol'][(r, i)] * e['koef'][i] for i in I7) * (1 + g(L3 + 'SELISIH_PAKAI_E7', t, m=M7)) for r in R7}
    for i in I7: assert raw('L2.E7.BASIS_UPAH', t, i=i) == 'BULANAN'          # K-128
    E7[t] = e
g(L3 + 'JAM_HARI_E7')                                                          # memo saja (K-127)

# ================================================================== langkah 2: aset, sewa, prepaid (I, J), SDM (H)
FA = {t: {} for t in T}
for a_ in A:
    umur, sisa, tgl = g('L1.11.UMUR', a=a_), g('L1.11.NILAI_SISA', a=a_), raw('L1.11.TGL', a=a_)
    siap, lepas, tuj = raw('L1.11.BULAN_SIAP', a=a_), raw('L1.11.BULAN_LEPAS', a=a_), raw('L1.11.TUJUAN', a=a_)
    harga, akum, adp = s0('L1.11.HARGA', a=a_), s0('L1.11.AKUM', a=a_), s0('L1.11.ADP', a=a_)
    assert harga == g('L1.11.HARGA_AWAL', a=a_) and akum == g('L1.11.AKUM_AWAL', a=a_)
    for t in T:
        d = dict(h0=harga, ak0=akum, adp0=adp, capex=g('L1.11.CAPEX', t, a=a_), peny=F(0), hasil=g('L1.11.HASIL_JUAL', t, a=a_), laba=F(0), pindah=F(0), tuj=tuj, umur=umur, sisa=sisa)
        adp += d['capex']
        if siap == t: d['pindah'] = adp; harga += adp; adp = F(0)
        if lepas == t:
            d['laba'] = d['hasil'] - (harga - akum); d['buku_lepas'] = harga - akum; harga = akum = F(0)
        else:
            mulai = tgl or siap
            if harga > 0 and mi(mulai) <= mi(t) < mi(mulai) + umur:
                d['peny'] = (harga - sisa) / umur; akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp); FA[t][a_] = d
masa, disk, mls = int(g('L1.12.MASA_SEWA', l=SW)), g('L1.12.DISKONTO', l=SW), raw('L1.12.MULAI_SEWA', l=SW)
rs = disk / 12
byr0 = g('L1.12.BAYAR_SEWA', mls, l=SW)
PV = sum(byr0 / (1 + rs) ** n for n in range(masa))
SEWA = {}; liab = rou = F(0)
for t in T:
    d = dict(liab0=liab, rou0=rou, tambah=F(0), bunga=liab * rs, bayar=g('L1.12.BAYAR_SEWA', t, l=SW), peny=F(0))
    if t == mls: d['tambah'] = PV; rou += PV
    if mi(mls) <= mi(t) < mi(mls) + masa: d['peny'] = PV / masa
    liab += d['tambah'] + d['bunga'] - d['bayar']; rou -= d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga']); SEWA[t] = d
sewa_tuj = raw('L1.12.TUJUAN_SEWA', l=SW)
def peny_tuj(t, u): return sum(x['peny'] for x in FA[t].values() if x['tuj'] == u) + (SEWA[t]['peny'] if sewa_tuj == u else 0)
PPD = {}; p0 = pre = sisa_p = s0('L1.12.PREPAID_SALDO'); mm = g('L1.12.MASA_MANFAAT'); sm = g('L1.12.SISA_MASA_AWAL')
for t in T:
    am0 = min(p0 / (sm or mm), sisa_p); sisa_p -= am0
    am1 = sum(g('L1.12.PREPAID_BAYAR', u) / mm for u in T if mi(u) <= mi(t) < mi(u) + mm)
    by = g('L1.12.PREPAID_BAYAR', t)
    PPD[t] = dict(awal=pre, bayar=by, am0=am0, am1=am1, amort=am0 + am1, akhir=pre + by - am0 - am1); pre = PPD[t]['akhir']

SD = {t: {} for t in T}
thr_b = {k: s0('L1.9.UTANG_THR', k=k) for k in K}; bon_b = {k: s0('L1.9.UTANG_BONUS', k=k) for k in K}
def batas(x, id_):
    v = g(id_); return min(x, v) if v else x
for t in T:
    bln = int(t[-2:]); D = DAYS[t]
    for k in K:
        hc = g('L1.9.HC_DASAR', t, k=k)
        dasar = (g('L1.9.GAJI_POKOK', t, k=k) + g('L1.9.TUNJANGAN', t, k=k)) * IUP[t]
        gaji = hc * dasar * (1 + g('L1.9.LEMBUR_PCT', t, k=k))
        harian = V8[t]['jam_lepas'] * g('L1.9.TARIF_JAM_HARIAN', t) * IUP[t] if k == 'LANGSUNG' else F(0)
        thr = hc * dasar * g('L1.9.FAKTOR_THR', t, k=k) / 12; bon = hc * dasar * g('L1.9.FAKTOR_BONUS', t, k=k) / 12
        kes = hc * batas(dasar, 'L1.9.BATAS_KES') * g('L1.9.TARIF_KES'); jp = hc * batas(dasar, 'L1.9.BATAS_JP') * g('L1.9.TARIF_JP')
        jht, jkk, jkm = (hc * dasar * g('L1.9.TARIF_' + z) for z in ('JHT', 'JKK', 'JKM'))
        bpjs = kes + jht + jkk + jkm + jp
        ta, ba = thr_b[k], bon_b[k]
        tby = ta + thr if bln == g('L1.9.BULAN_THR') else F(0); bby = ba + bon if bln == g('L1.9.BULAN_BONUS') else F(0)
        thr_b[k] = ta + thr - tby; bon_b[k] = ba + bon - bby
        SD[t][k] = dict(hc=hc, dasar=dasar, gaji=gaji, harian=harian, thr=thr, bon=bon, kes=kes, jht=jht, jkk=jkk, jkm=jkm, jp=jp,
                        bpjs=bpjs, tot=gaji + harian + thr + bon + bpjs, ug=(gaji + harian) * g('L1.9.HARI_BAYAR_GAJI') / D,
                        ub=bpjs * g('L1.9.HARI_BAYAR_BPJS') / D, thr0=ta, thr_by=tby, thr_ak=thr_b[k], bon0=ba, bon_by=bby, bon_ak=bon_b[k])

# ================================================================== langkah 3: konsultasi (E8)
def resep(p, m, t):                                                            # K-23
    if (p, m) == (HW, MHW): return g(L3 + 'PRINSIPAL_HW', t)
    if (p, m) == (LS_, MLS): return g(L3 + 'PRINSIPAL_LIS', t)
    return F(0)
PK = {t: {(p, m): V8[t]['kerja'][p] * resep(p, m, t) * (1 + V8[t]['ulang'][p]) * (1 + g(L3 + 'SELISIH_PAKAI_E8', t, m=m)) for p in P8 for m in M8} for t in T}
def stok(q0, v0, pakai, harga, hari):                                          # K-24, K-25, K-121, K-122
    out = {}; su, sv = q0, v0
    for ti, t in enumerate(T):
        target = pakai[nxt(ti)] * hari(t) / DAYS[t]
        beli = max(F(0), pakai[t] + target - su); rp = beli * harga(t)
        avg = bagi(sv + rp, su + beli); q = su + beli - pakai[t]; v = sv + rp - pakai[t] * avg
        out[t] = dict(q0=su, v0=sv, pakai=pakai[t], target=target, beli=beli, harga=harga(t), rp=rp, avg=avg, nilai=pakai[t] * avg, q=q, v=v)
        su, sv = q, v
    return out
HID = {MHW: 'HARGA_BELI_HW', MLS: 'HARGA_BELI_LIS'}
IV8 = {m: stok(s0('L2.E8.STOK_UNIT', m=m), s0('L2.E8.SALDO_BAHAN', m=m), {t: sum(PK[t][(p, m)] for p in P8) for t in T},
               lambda t, m=m: g(L3 + HID[m], t), lambda t, m=m: g(L3 + 'DIO_BAHAN_E8', t, m=m)) for m in M8}

VAR8 = lambda t, x: g('L2.E8.POOL_VAR_PCT', t, g=x)
VAR7 = lambda t, x: g('L2.E7.POOL_VAR_PCT', t, g=x)
def alokasi(pool, var_pct, fs, basis, bas, anggota):                           # K-30..K-32, K-130..K-132
    var = {x: pool[x] * var_pct[x] for x in pool}; tet = {x: pool[x] - var[x] for x in pool}
    idle = sum(tet[x] * (1 - fs) for x in pool); al = {z: {} for z in anggota}
    for x in pool:
        tot = sum(bas[basis[x]].values()); n = var[x] + tet[x] * fs
        if tot == 0: idle += n
        for z in anggota: al[z][x] = n * bas[basis[x]][z] / tot if tot else F(0)
    return var, tet, idle, al

X8 = {}
wip = {c: s0('L2.E8.ASET_BELUM_TAGIH', c=c) for c in C}; muka = {c: s0('L2.E8.PDPT_MUKA', c=c) for c in C}
umd, sd_dev = s0('L2.E8.UM_DINAS'), s0('L2.E8.SALDO_PENGEMBANGAN')
dev_awal = dev_sisa = sd_dev; smp = g('L2.E8.SISA_MASA_PENGEMBANGAN')
kap_list = []
for ti, t in enumerate(T):
    v, D, I = V8[t], DAYS[t], IINF[t]; x = {}
    # K-13..K-16
    x['h_hw'] = g(L3 + 'HARGA_JUAL_HW', t) - (1 - g(L3 + 'PRINSIPAL_HW', t)) * g(L3 + 'HARGA_BELI_HW', t)
    x['h_ls'] = g(L3 + 'HARGA_JUAL_LIS', t) - (1 - g(L3 + 'PRINSIPAL_LIS', t)) * g(L3 + 'HARGA_BELI_LIS', t)
    hrg = {(JK, JO): g(L3 + 'TARIF_JAM_E8', t), (HW, HWL): x['h_hw'], (LS_, HWL): x['h_ls']}
    PC = [(p, c) for p in P8 for c in C]
    x['kotor'] = {z: v['jual'][z] * hrg.get(z, F(0)) for z in PC}
    x['diskon'] = {z: x['kotor'][z] * g(L3 + 'DISKON_E8', t, p=z[0], c=z[1]) for z in PC}
    x['sla'] = {z: (x['kotor'][z] - x['diskon'][z]) * g(L3 + 'SLA_E8', t, p=z[0], c=z[1]) for z in PC}
    x['neto'] = {z: x['kotor'][z] - x['diskon'][z] - x['sla'][z] for z in PC}
    x['neto_c'] = {c: sum(x['neto'][(p, c)] for p in P8) for c in C}
    # K-26, K-27, K-15
    x['dinas'] = {p: v['kerja'][p] * g(L3 + 'DINAS_UNIT_E8', t, p=p) * g(L3 + 'TARIF_DINAS_E8', t, p=p) * I for p in P8}
    x['ulang_tagih'] = {p: x['dinas'][p] * g(L3 + 'TAGIH_DINAS_E8', t, p=p) * bagi(v['tagih_p'][p], v['kerja'][p]) for p in P8}   # K-15 revisi 10
    x['umd0'] = umd; umd = sum(x['dinas'].values()) * g(L3 + 'HARI_UM_DINAS_E8', t) / D; x['umd'] = umd
    x['subkon'] = {p: v['kerja'][p] * g(L3 + 'SUBKON_UNIT_E8', t, p=p) * I for p in P8}
    x['lain'] = {p: g('L2.E8.BIAYA_LAIN', t, p=p) for p in P8}
    # K-19
    x['wip0'], x['muka0'] = dict(wip), dict(muka)
    x['wip'] = {c: x['neto_c'][c] * g(L3 + 'HARI_WIP_E8', t, c=c) / D for c in C}
    x['um_in'] = {c: g(L3 + 'UM_KLIEN_E8', t, c=c) for c in C}
    x['diakui'] = {c: min(muka[c] + x['um_in'][c], x['neto_c'][c]) for c in C}
    x['muka'] = {c: muka[c] + x['um_in'][c] - x['diakui'][c] for c in C}
    x['tagihan'] = {c: x['neto_c'][c] - (x['wip'][c] - wip[c]) - x['diakui'][c] for c in C}
    x['pint'] = {c: g(L3 + 'PORSI_INTERNAL_E8', t, c=c) for c in C}
    x['dasar'] = {c: x['tagihan'][c] * (1 - x['pint'][c]) for c in C}
    x['dasar_ppn'] = {c: (x['tagihan'][c] + x['um_in'][c]) * (1 - x['pint'][c]) for c in C}                 # K-19 butir 7
    x['internal_c'] = {c: x['neto_c'][c] * x['pint'][c] for c in C}; x['internal'] = sum(x['internal_c'].values())
    wip, muka = x['wip'], x['muka']
    # K-28
    sTL, sSP, sL = SD[t]['TIDAK_LANGSUNG']['tot'], SD[t]['STAF_PABRIK']['tot'], SD[t]['LANGSUNG']['tot']
    pk = g(L3 + 'PORSI_KAPITAL_E8', t); mam = g(L3 + 'MASA_AMORT_E8', t)
    x['kapital'] = (sTL + sSP) * B8 * pk; kap_list.append((t, x['kapital']))
    x['amort'] = sum(n / mam for u, n in kap_list if mi(t) < mi(u) + mam)
    am0_ = min(bagi(dev_awal, smp), dev_sisa); dev_sisa -= am0_; x['amort'] += am0_                      # K-28: nol bila sisa masa kosong
    x['dev0'] = sd_dev; sd_dev += x['kapital'] - x['amort']; x['dev'] = sd_dev
    # K-29..K-32
    pool = dict(zip(G8, [sTL * B8 * (1 - pk), sSP * B8 * (1 - pk), peny_tuj(t, 'PABRIK') * B8]
                    + [g(L3 + n, t) * I for n in ('PEML_ALAT_E8', 'KENDARAAN_E8', 'LISENSI_E8', 'UTIL_E8', 'ASURANSI_E8', 'PELATIHAN_E8', 'FASILITAS_E8')]))
    x['basis'] = dict(zip(G8, ['jo', 'jo', 'jl', 'jl', 'jo', 'unit', 'jl', 'jo', 'jo', 'luas']))
    x['bas'] = dict(jo=v['jo'], jl=v['jl'], unit=v['kerja'], luas={p: g('L2.E8.LUAS_JASA', t, p=p) for p in P8})
    x['tarif'] = {G8[3]: g('L2.E8.POOL_PEML_ALAT_TARIF', t), G8[4]: g('L2.E8.POOL_KENDARAAN_TARIF', t), G8[6]: g('L2.E8.POOL_UTIL_OPS_TARIF', t)}
    x['gerak'] = {z: w * sum(x['bas'][x['basis'][z]].values()) * I for z, w in x['tarif'].items()}
    x['gerak_p'] = {p: sum(x['gerak'][z] * bagi(x['bas'][x['basis'][z]][p], sum(x['bas'][x['basis'][z]].values())) for z in x['gerak']) for p in P8}
    x['fs'] = min(F(1), v['util_max'] / g(L3 + 'KAP_NORMAL_E8', t))
    x['pool'] = pool; x['var'], x['tet'], x['idle'], x['alok'] = alokasi(pool, {z: VAR8(t, z) for z in G8}, x['fs'], x['basis'], x['bas'], P8)
    x['ovh'] = {p: sum(x['alok'][p].values()) + x['gerak_p'][p] for p in P8}
    # K-33
    x['sdm'] = sL * B8; x['bench'] = x['sdm'] * (1 - v['terserap'])
    jt = sum(v['jo'].values()); x['upah'] = {p: x['sdm'] * v['terserap'] * v['jo'][p] / jt for p in P8}
    # K-37, K-38
    x['barang'] = {p: sum(PK[t][(p, m)] * IV8[m][t]['avg'] for m in M8) for p in P8}
    x['hpp_p'] = {p: x['barang'][p] + x['upah'][p] + x['dinas'][p] + x['subkon'][p] + x['lain'][p] + x['ovh'][p] for p in P8}
    x['hpp'] = sum(x['hpp_p'].values()) + x['idle'] + x['bench'] + x['amort']
    x['tunai_pool'] = {z: pool[z] + x['gerak'].get(z, F(0)) for z in G8[3:]}
    x['tunai'] = sum(x['tunai_pool'].values()) + sum(x['dinas'].values()) + sum(x['subkon'].values()) + sum(x['lain'].values())
    x['beli'] = sum(IV8[m][t]['rp'] for m in M8); x['pers'] = sum(IV8[m][t]['v'] for m in M8)
    x['jual_khusus'] = sum(g('L2.E8.BEBAN_JUAL_LAIN', t, c=c) for c in C)
    X8[t] = x

# ================================================================== langkah 4: proyek (E7)
IV7 = stok(s0('L2.E7.STOK_UNIT', m=M7), s0('L2.E7.SALDO_MATERIAL', m=M7), {t: sum(E7[t]['pakai'].values()) for t in T},
           lambda t: g(L3 + 'HARGA_LOKAL_E7', t, m=M7), lambda t: g(L3 + 'DIO_E7', t, m=M7))
X7 = {}
st7 = {r: {k_: s0('L2.E7.' + n, r=r) for k_, n in dict(biaya='BIAYA_KUM', pdpt='PDPT_KUM', um='UM_SALDO', ret='RETENSI_SALDO', neto='NETO_KONTRAK',
                                                      peml='PROVISI_PEML', rugi='RUGI_KONTRAK_SALDO').items()} for r in R7}
cad = s0('L2.E7.CAD_USANG_BAHAN', m=M7)
for t in T:
    e, D, I, y = E7[t], DAYS[t], IINF[t], {}
    n = IV7[t]
    y['cad0'] = cad; cad = n['v'] * g(L3 + 'USANG_E7', t, m=M7); y['cad'] = cad; y['b_usang'] = cad - y['cad0']
    y['bahan'] = {r: e['pakai'][r] * n['avg'] for r in R7}
    y['beli'] = n['rp'] + sum(e['ss'].values())
    pool = dict(zip(G7, [SD[t]['TIDAK_LANGSUNG']['tot'] * B7, SD[t]['STAF_PABRIK']['tot'] * B7, peny_tuj(t, 'PABRIK') * B7]
                    + [g(L3 + z, t) * I for z in ('KANTOR_E7', 'UTIL_E7', 'PEML_E7', 'KESELAMATAN_E7', 'ASURANSI_E7', 'PENGAMANAN_E7', 'UJI_MUTU_E7')]))
    y['basis'] = dict(zip(G7, ['jo', 'jo', 'jl', 'luas', 'jl', 'jl', 'jo', 'ev', 'luas', 'ev']))
    y['bas'] = dict(jo=e['jo'], jl=e['jl'], ev=e['ev'], luas={r: g('L2.E7.LUAS_LOKASI', t, r=r) for r in R7})
    y['tarif'] = {G7[4]: g('L2.E7.POOL_UTIL_LAP_TARIF', t), G7[5]: g('L2.E7.POOL_PEML_ALAT_TARIF', t), G7[9]: g('L2.E7.POOL_UJI_MUTU_TARIF', t)}
    y['gerak'] = {z: w * sum(y['bas'][y['basis'][z]].values()) * I for z, w in y['tarif'].items()}
    y['gerak_r'] = {r: sum(y['gerak'][z] * bagi(y['bas'][y['basis'][z]][r], sum(y['bas'][y['basis'][z]].values())) for z in y['gerak']) for r in R7}
    y['fs'] = min(F(1), e['util'] / g(L3 + 'KAP_NORMAL_E7', t))
    y['pool'] = pool; y['var'], y['tet'], y['idle'], y['alok'] = alokasi(pool, {z: VAR7(t, z) for z in G7}, y['fs'], y['basis'], y['bas'], R7)
    y['ovh'] = {r: sum(y['alok'][r].values()) + y['gerak_r'][r] for r in R7}
    y['sdm'] = SD[t]['LANGSUNG']['tot'] * B7; jt = sum(e['jo'].values())
    y['upah'] = {r: bagi(y['sdm'] * e['jo'][r], jt) for r in R7}
    y['tunda'] = {r: g('L2.E7.OVH_TUNDA', t, r=r) for r in R7}; y['mobil'] = {r: g('L2.E7.MOBIL_DEMOB', t, r=r) for r in R7}
    y['tunai_pool'] = {z: pool[z] + y['gerak'].get(z, F(0)) for z in G7[3:]}; y['tunai'] = sum(y['tunai_pool'].values())
    y['k'] = {}
    for r in R7:
        s = dict(st7[r]); k = {'awal': s}
        k['biaya'] = y['bahan'][r] + y['upah'][r] + e['ss'][r] + y['ovh'][r] + y['tunda'][r] + y['mobil'][r]       # K-134
        k['biaya_kum'] = s['biaya'] + k['biaya']
        k['over'] = g(L3 + 'OVERRUN_E7', t, r=r)
        k['sisa_bl'] = (e['ang_vo'][r] - e['ev_kum'][r]) * (1 + k['over'])
        k['sisa_ovh'] = e['ovh'][r] * (1 - e['prog'][r])
        k['eac'] = k['biaya_kum'] + k['sisa_bl'] + k['sisa_ovh']
        k['poc'] = min(F(1), bagi(k['biaya_kum'], k['eac']))
        k['pdpt_kum'] = e['eff'][r] * k['poc']; k['pdpt'] = k['pdpt_kum'] - s['pdpt']
        k['tpct'] = g(L3 + 'TERMIN_E7', t, r=r); k['umpct'] = g(L3 + 'UM_E7', t, r=r); k['rpct'] = g(L3 + 'RETENSI_E7', t, r=r)
        k['bruto'] = e['eff'][r] * k['tpct']
        k['um_in'] = e['nk'][r] * k['umpct'] if raw(L3 + 'BULAN_TTD_E7', r=r) == t else F(0)
        k['um_out'] = min(s['um'] + k['um_in'], k['bruto'] * k['umpct']); k['um'] = s['um'] + k['um_in'] - k['um_out']
        k['ret_in'] = k['bruto'] * k['rpct']
        k['ret_out'] = s['ret'] + k['ret_in'] if raw(L3 + 'BULAN_SERAH_E7', r=r) == t else F(0)
        k['ret'] = s['ret'] + k['ret_in'] - k['ret_out']
        k['tagih'] = k['bruto'] - k['um_out'] - k['ret_in'] + k['ret_out']
        k['ppn'] = k['um_in'] + k['bruto'] - k['um_out']
        k['neto'] = s['neto'] + k['pdpt'] - k['bruto']; k['aset'] = max(F(0), k['neto']); k['liab'] = max(F(0), -k['neto'])
        k['garansi'] = k['pdpt'] * g(L3 + 'GARANSI_E7', t, r=r); k['perbaikan'] = g(L3 + 'BIAYA_PERBAIKAN_E7', t, r=r)
        k['peml'] = s['peml'] + k['garansi'] - k['perbaikan']
        k['rugi'] = max(F(0), k['eac'] - e['eff'][r]) * (1 - k['poc']); k['b_rugi'] = k['rugi'] - s['rugi']
        y['k'][r] = k
        st7[r] = dict(biaya=k['biaya_kum'], pdpt=k['pdpt_kum'], um=k['um'], ret=k['ret'], neto=k['neto'], peml=k['peml'], rugi=k['rugi'])
    kk = y['k'].values()
    y['hpp'] = sum(k['biaya'] + k['garansi'] + k['b_rugi'] for k in kk) + y['idle'] + y['b_usang']
    y['tender_c'] = {}
    for c in C:
        kirim_, lewat_ = g('L2.E7.NILAI_DITAWAR', t, c=c), g('L2.E7.NILAI_DILEWATI', t, c=c)
        y['tender_c'][c] = (kirim_ + lewat_) * g('L2.E7.TARIF_TELAAH', t, c=c) + kirim_ * g('L2.E7.WIN_RATE', t, c=c) * g('L2.E7.TARIF_AWAL', t, c=c)
    y['tender'] = sum(y['tender_c'].values())
    X7[t] = y
def per_c(t, f): return {c: sum(X7[t]['k'][r][f] for r in R7 if PEMILIK[r] == c) for c in C}

# ================================================================== langkah 5: eliminasi dan lapis umum (F..N)
GAID = ['SEWA_KANTOR', 'UTIL_KANTOR', 'KOMUNIKASI', 'ATK', 'PERJALANAN', 'PROFESIONAL', 'IZIN', 'ASURANSI', 'TI', 'PEML_KANTOR', 'REPRESENTASI', 'SUMBANGAN', 'BANK', 'LAIN_UMUM']
def sumK(id_): return sum(s0(id_, k=k) for k in K)
o7 = lambda n: sum(s0('L2.E7.' + n, r=r) for r in R7)
OP = {}
OP['mka'] = (sum(s0('L1.14.PIUTANG', c=c) - s0('L1.14.CKPN_SALDO', c=c) + s0('L2.E8.ASET_BELUM_TAGIH', c=c) for c in C) + sum(s0('L2.E8.SALDO_BAHAN', m=m) for m in M8)
             + s0('L2.E7.SALDO_MATERIAL', m=M7) - s0('L2.E7.CAD_USANG_BAHAN', m=M7) + s0('L2.E8.UM_DINAS') + o7('ASET_KONTRAK') + o7('RETENSI_SALDO')
             + s0('L1.14.UM_PEMASOK') + s0('L1.12.PREPAID_SALDO'))
OP['mkl'] = (s0('L1.14.UTANG_BAHAN') + s0('L1.14.UTANG_LAIN') + s0('L1.12.AKRUAL') + sumK('L1.9.UTANG_THR') + sumK('L1.9.UTANG_GAJI') + sumK('L1.9.UTANG_BPJS')
             + sumK('L1.9.UTANG_BONUS') + s0('L1.9.LIAB_IMBALAN') + s0('L1.13.UTANG_PPH') + s0('L1.13.SALDO_PPN') + s0('L1.12.PROVISI')
             + sum(s0('L2.E8.PDPT_MUKA', c=c) for c in C) + o7('LIAB_KONTRAK') + o7('UM_SALDO') + o7('PROVISI_PEML') + o7('RUGI_KONTRAK_SALDO'))
OP['aset'] = (s0('L1.15.KAS') + OP['mka'] + sum(s0('L1.11.HARGA', a=a_) - s0('L1.11.AKUM', a=a_) + s0('L1.11.ADP', a=a_) for a_ in A) + s0('L1.12.ROU', l=SW)
              + s0('L2.E8.SALDO_PENGEMBANGAN') + s0('L1.13.PAJAK_TANGGUHAN_SALDO'))
OP['liab'] = OP['mkl'] + s0('L1.12.PINJAMAN', f=KI) + s0('L1.12.PINJAMAN', f=RK) + s0('L1.12.LIAB_SEWA', l=SW)
OP['ek'] = s0('L1.13.MODAL') + s0('L1.13.SALDO_LABA') + s0('L1.13.AKUM_OCI')

S = dict(kas=s0('L1.15.KAS'), piut={c: s0('L1.14.PIUTANG', c=c) for c in C}, ckpn={c: s0('L1.14.CKPN_SALDO', c=c) for c in C}, mka=OP['mka'], mkl=OP['mkl'],
         ki=s0('L1.12.PINJAMAN', f=KI), rk=s0('L1.12.PINJAMAN', f=RK), imb=s0('L1.9.LIAB_IMBALAN'), prov=s0('L1.12.PROVISI'), ppn=s0('L1.13.SALDO_PPN'),
         pph=s0('L1.13.UTANG_PPH'), pt=s0('L1.13.PAJAK_TANGGUHAN_SALDO'), modal=s0('L1.13.MODAL'), sl=s0('L1.13.SALDO_LABA'), oci=s0('L1.13.AKUM_OCI'),
         lsp=F(0), kor=F(0), ytd=F(0), ub=s0('L1.14.UTANG_BAHAN'), ul=s0('L1.14.UTANG_LAIN'), akr=s0('L1.12.AKRUAL'), ump=s0('L1.14.UM_PEMASOK'),
         ug=sumK('L1.9.UTANG_GAJI'), ubp=sumK('L1.9.UTANG_BPJS'), pm_kum=F(0), p25_kum=F(0))
R = {}
TP, PM = g('L1.13.TARIF_PPN'), g('L1.13.PORSI_PPN_MASUKAN')
for t in T:
    D, I, x, y, q = DAYS[t], IINF[t], X8[t], X7[t], {}
    fk = 1 + TP * PM
    # laba rugi (K-142, K-44, K-45, K-100)
    p7 = per_c(t, 'pdpt')
    q['neto_c'] = {c: x['neto_c'][c] + p7[c] for c in C}
    q['samping'] = sum(x['ulang_tagih'].values()); q['internal'] = x['internal']
    q['pend'] = sum(q['neto_c'].values()) + q['samping'] - q['internal']
    q['hpp'] = x['hpp'] + y['hpp'] - q['internal']
    vol = V8[t]['vol_c']
    q['kirim'] = sum(vol[c] * g('L1.8.KIRIM_UNIT', t, c=c) for c in C)
    q['komisi'] = sum(q['neto_c'][c] * g('L1.8.KOMISI_PCT', t, c=c) for c in C)
    q['promosi'] = g('L1.8.PROMOSI_DASAR', t) * I
    q['listing'] = sum(g('L1.8.LISTING', t, c=c) for c in C)
    t7 = per_c(t, 'tagih'); n7 = per_c(t, 'ppn')
    kp = {c: g('L1.13.PORSI_KENA_PPN', t, c=c) for c in C}
    q['dasar_piut'] = {c: x['dasar'][c] + t7[c] for c in C}; q['dasar_ppn'] = {c: x['dasar_ppn'][c] + n7[c] for c in C}
    q['piut'] = {c: q['dasar_piut'][c] * (1 + kp[c] * TP) * g('L1.14.DSO', t, c=c) / D for c in C}
    q['ckpn'] = {c: q['piut'][c] * g('L1.14.CKPN_PCT', t, c=c) for c in C}
    q['bck'] = sum(q['ckpn'].values()) - sum(S['ckpn'].values())
    q['khusus'] = x['jual_khusus'] + y['tender']
    q['peny_jual'], q['peny_umum'] = peny_tuj(t, 'JUAL'), peny_tuj(t, 'UMUM')
    q['bj'] = q['kirim'] + q['komisi'] + q['promosi'] + q['listing'] + SD[t]['JUAL']['tot'] + q['peny_jual'] + q['bck'] + q['khusus']
    q['ga'] = {n: sum(g(f'L1.10.{n}_DASAR', t, d=d) for d in DEPT) * I for n in GAID}; q['ga_tot'] = sum(q['ga'].values())
    q['bersama'] = g('L1.18.BIAYA_BERSAMA', t) * g('L1.18.PORSI_ENTITAS', t); q['imbal'] = g('L1.9.IMBALAN_KERJA', t)
    q['bu'] = q['ga_tot'] + SD[t]['UMUM']['tot'] + q['peny_umum'] + q['imbal'] + PPD[t]['amort'] + q['bersama']
    q['laba_lepas'] = sum(z['laba'] for z in FA[t].values()); q['prov_b'], q['prov_p'] = g('L1.12.PROVISI_BEBAN', t), g('L1.12.PROVISI_PAKAI', t)
    q['lain_in'] = g('L1.15.LAIN_LAIN', t); q['lain'] = q['laba_lepas'] + q['lain_in'] - q['prov_b']
    q['lk'] = q['pend'] - q['hpp']; q['ebit'] = q['lk'] - q['bj'] - q['bu'] + q['lain']
    q['peny_reg'] = sum(z['peny'] for z in FA[t].values()); q['peny'] = q['peny_reg'] + SEWA[t]['peny'] + x['amort']; q['ebitda'] = q['ebit'] + q['peny']
    q['b_ki'], q['b_rk'] = S['ki'] * g('L1.12.BUNGA_PCT', t, f=KI) / 12, S['rk'] * g('L1.12.BUNGA_PCT', t, f=RK) / 12
    q['pb'] = g('L1.15.PDPT_BUNGA', t); q['keu'] = q['b_ki'] + q['b_rk'] + SEWA[t]['bunga'] - q['pb']
    q['lsp'] = q['ebit'] - q['keu']
    # pajak (K-83..K-87)
    q['lsp_kum'] = S['lsp'] + q['lsp']; q['kor_kum'] = S['kor'] + g('L1.13.KOREKSI', t)
    q['pkp'] = q['lsp_kum'] + q['kor_kum'] - g('L1.13.RUGI_FISKAL_AWAL')
    q['ytd'] = max(F(0), q['pkp']) * g('L1.13.TARIF_PPH', t); q['pph'] = q['ytd'] - S['ytd']
    q['pt'] = g('L1.13.PAJAK_TANGGUHAN_SALDO', t); q['b_pt'] = S['pt'] - q['pt']
    q['lb'] = q['lsp'] - q['pph'] - q['b_pt']
    q['ukur'] = g('L1.9.UKUR_ULANG', t); q['oci'] = -q['ukur']
    # PPN (K-80..K-82)
    q['ppn_k'] = (sum(q['dasar_ppn'][c] * kp[c] for c in C) + q['samping']) * TP
    q['beli'] = x['beli'] + y['beli'] - q['internal']
    q['tunai'] = x['tunai'] + y['tunai']
    q['dasar_lain'] = q['ga_tot'] + q['tunai'] + q['kirim'] + q['promosi'] + q['listing'] + q['khusus']
    q['capex'] = sum(z['capex'] for z in FA[t].values())
    q['ppn_m'] = (q['beli'] + q['dasar_lain'] + q['capex']) * TP * PM
    q['setor'] = max(F(0), S['ppn']); q['ppn'] = S['ppn'] + q['ppn_k'] - q['ppn_m'] - q['setor']
    q['p25'], q['p29'] = g('L1.13.PPH25', t), g('L1.13.BAYAR_PPH29', t); q['upph'] = S['pph'] + q['pph'] - q['p25'] - q['p29']
    # modal kerja (K-90..K-96)
    q['ub'] = q['beli'] * fk * g('L1.14.DPO_BAHAN', t) / D; q['ul'] = q['dasar_lain'] * fk * g('L1.14.DPO_LAIN', t) / D
    q['akr'] = (q['ga_tot'] + q['tunai']) * g('L1.12.HARI_AKRUAL', t) / D
    q['pesangon'] = g('L1.9.BAYAR_PESANGON', t); q['imb'] = S['imb'] + q['imbal'] - q['pesangon'] + q['ukur']
    q['prov'] = S['prov'] + q['prov_b'] - q['prov_p']; q['ump'] = g('L1.14.UM_PEMASOK', t)
    for n_, f_ in (('thr', 'thr_ak'), ('bon', 'bon_ak'), ('ug', 'ug'), ('ubp', 'ub')): q[n_] = sum(SD[t][k][f_] for k in K)
    k7 = {f_: sum(y['k'][r][f_] for r in R7) for f_ in ('aset', 'liab', 'um', 'ret', 'peml', 'rugi', 'um_in', 'perbaikan', 'garansi', 'b_rugi', 'biaya', 'pdpt')}
    q['k7'] = k7
    q['pers'] = x['pers'] + IV7[t]['v'] - y['cad']
    q['mka'] = sum(q['piut'].values()) - sum(q['ckpn'].values()) + q['pers'] + sum(x['wip'].values()) + x['umd'] + k7['aset'] + k7['ret'] + q['ump'] + PPD[t]['akhir']
    q['mkl'] = (q['ub'] + q['ul'] + q['akr'] + q['thr'] + q['ug'] + q['ubp'] + q['bon'] + q['imb'] + q['upph'] + q['ppn'] + q['prov']
                + sum(x['muka'].values()) + k7['liab'] + k7['um'] + k7['peml'] + k7['rugi'])
    # arus kas (K-103), revolver (K-71)
    q['op'] = q['lb'] + q['peny'] + q['b_pt'] - q['laba_lepas'] - (q['mka'] - S['mka']) + (q['mkl'] - S['mkl']) - q['ukur']
    q['hasil'] = sum(z['hasil'] for z in FA[t].values()); q['inv'] = q['hasil'] - q['capex'] - x['kapital']
    q['cair'], q['angs'], q['setor_m'], q['div'] = g('L1.12.CAIR', t, f=KI), g('L1.12.ANGSURAN', t, f=KI), g('L1.13.SETOR_MODAL', t), g('L1.13.DIVIDEN', t)
    q['fin0'] = q['cair'] - q['angs'] - SEWA[t]['pokok'] + q['setor_m'] - q['div']
    q['pra'] = S['kas'] + q['op'] + q['inv'] + q['fin0']; km = g('L1.12.KAS_MIN', t)
    q['rv'] = min(km - q['pra'], g('L1.12.PLAFON', t, f=RK) - S['rk']) if q['pra'] < km else -min(q['pra'] - km, S['rk'])
    q['fin'] = q['fin0'] + q['rv']; q['bersih'] = q['op'] + q['inv'] + q['fin']; q['kas'] = S['kas'] + q['bersih']
    # neraca (K-102)
    q['fa_h'], q['fa_ak'], q['adp'] = (sum(z[f_] for z in FA[t].values()) for f_ in ('h', 'ak', 'adp'))
    q['ki'] = S['ki'] + q['cair'] - q['angs']; q['rk'] = S['rk'] + q['rv']
    q['modal'] = S['modal'] + q['setor_m']; q['sl'] = S['sl'] + q['lb'] - q['div']; q['akum_oci'] = S['oci'] + q['oci']
    q['aset'] = q['kas'] + q['mka'] + q['fa_h'] - q['fa_ak'] + q['adp'] + SEWA[t]['rou'] + x['dev'] + q['pt']
    q['liab'] = q['mkl'] + q['ki'] + q['rk'] + SEWA[t]['liab']; q['ek'] = q['modal'] + q['sl'] + q['akum_oci']
    # pemeriksaan terpisah: kas metode langsung. Selisih tetap K-142: penjualan internal dieliminasi 10% dari pendapatan neto,
    # sedangkan piutang hanya dikurangi 10% dari dasar tagihan; beda 10% x (kenaikan WIP + diakui dari muka) mengurangi kas.
    q['celah'] = sum(x['pint'][c] * (x['wip'][c] - x['wip0'][c] + x['diakui'][c]) for c in C)
    masuk = (sum(q['dasar_piut'].values()) + k7['um_in'] + sum(x['um_in'].values()) + q['samping'] + q['ppn_k'] - sum(q['piut'].values()) + sum(S['piut'].values())
             + q['hasil'] + q['pb'] + q['lain_in'] + q['cair'] + q['setor_m'] + q['rv'])
    sdm = sum(z['gaji'] + z['harian'] + z['bpjs'] + z['thr_by'] + z['bon_by'] for z in SD[t].values()) - (q['ug'] - S['ug']) - (q['ubp'] - S['ubp'])
    keluar = (q['beli'] * fk - (q['ub'] - S['ub']) + q['dasar_lain'] * fk - (q['ul'] - S['ul']) - (q['akr'] - S['akr']) + q['ump'] - S['ump'] + x['umd'] - x['umd0']
              + sdm + q['komisi'] + q['bersama'] + q['pesangon'] + q['prov_p'] + PPD[t]['bayar'] + sum(y['tunda'].values()) + sum(y['mobil'].values()) + k7['perbaikan']
              + q['capex'] * fk + SEWA[t]['bayar'] + q['b_ki'] + q['b_rk'] + q['angs'] + q['setor'] + q['p25'] + q['p29'] + q['div'])
    q['kas_langsung'] = S['kas'] + masuk - keluar - q['celah']
    q['awal'] = dict(S); q['pm_kum'] = S['pm_kum'] + q['ppn_m']; q['p25_kum'] = S['p25_kum'] + q['p25']
    R[t] = q
    S = dict(kas=q['kas'], piut=q['piut'], ckpn=q['ckpn'], mka=q['mka'], mkl=q['mkl'], ki=q['ki'], rk=q['rk'], imb=q['imb'], prov=q['prov'], ppn=q['ppn'], pph=q['upph'],
             pt=q['pt'], modal=q['modal'], sl=q['sl'], oci=q['akum_oci'], lsp=q['lsp_kum'], kor=q['kor_kum'], ytd=q['ytd'], ub=q['ub'], ul=q['ul'], akr=q['akr'],
             ump=q['ump'], ug=q['ug'], ubp=q['ubp'], pm_kum=q['pm_kum'], p25_kum=q['p25_kum'])

# ------------------------------------------------------------------ pemeriksaan sendiri
def periksa():
    o = [('awal', 'neraca pembuka', OP['aset'] - OP['liab'] - OP['ek']), ('awal', 'tb_awal berjumlah nol', sum(TB0.values()))]
    for t in T:
        q, x, y, v, e = R[t], X8[t], X7[t], V8[t], E7[t]; ad = lambda n, z: o.append((t, n, z))
        ad('aset - liabilitas - ekuitas', q['aset'] - q['liab'] - q['ek'])
        ad('mutasi utang PPh', q['awal']['pph'] + q['pph'] - q['p25'] - q['p29'] - q['upph']); ad('mutasi saldo PPN', q['awal']['ppn'] + q['ppn_k'] - q['ppn_m'] - q['setor'] - q['ppn'])
        ad('kas langsung (dengan celah K-142) - kas', q['kas_langsung'] - q['kas'])
        ad('kas akhir = awal + arus bersih', q['awal']['kas'] + q['op'] + q['inv'] + q['fin'] - q['kas'])
        ad('pool E8 = alokasi + menganggur', sum(x['pool'].values()) - sum(sum(d.values()) for d in x['alok'].values()) - x['idle'])
        ad('pool E7 = alokasi + menganggur', sum(y['pool'].values()) - sum(sum(d.values()) for d in y['alok'].values()) - y['idle'])
        ad('bagian bertarif E8 habis', sum(x['gerak'].values()) - sum(x['gerak_p'].values())); ad('bagian bertarif E7 habis', sum(y['gerak'].values()) - sum(y['gerak_r'].values()))
        ad('SDM LANGSUNG = lini + menganggur + kontrak', SD[t]['LANGSUNG']['tot'] - sum(x['upah'].values()) - x['bench'] - sum(y['upah'].values()))
        ad('SDM TL dan SP = pool 1-2 + kapitalisasi', SD[t]['TIDAK_LANGSUNG']['tot'] + SD[t]['STAF_PABRIK']['tot'] - x['pool'][G8[0]] - x['pool'][G8[1]] - y['pool'][G7[0]] - y['pool'][G7[1]] - x['kapital'])
        ad('penyusutan PABRIK = pool 3 kedua engine', peny_tuj(t, 'PABRIK') - x['pool'][G8[2]] - y['pool'][G7[2]])
        ad('jam orang lini = jam dibutuhkan peran', sum(v['jo'].values()) - sum(v['butuh'].values()))
        for m in M8:
            n = IV8[m][t]; ad('mutasi stok ' + m, n['q0'] + n['beli'] - n['pakai'] - n['q']); ad('saldo Rp = stok x rata-rata ' + m, n['v'] - n['q'] * n['avg'])
            ad('nilai pakai ' + m, n['nilai'] - sum(PK[t][(p, m)] for p in P8) * n['avg'])
        n = IV7[t]; ad('mutasi stok cloud', n['q0'] + n['beli'] - n['pakai'] - n['q']); ad('biaya bahan proyek = nilai pakai', n['nilai'] - sum(y['bahan'].values()))
        ad('mutasi aset pengembangan', x['dev0'] + x['kapital'] - x['amort'] - x['dev'])
        for c in C:
            ad('mutasi muka ' + c, x['muka0'][c] + x['um_in'][c] - x['diakui'][c] - x['muka'][c])
            ad('pendapatan = tagihan + naik WIP + dari muka ' + c, x['neto_c'][c] - x['tagihan'][c] - x['wip'][c] + x['wip0'][c] - x['diakui'][c])
        for r in R7:
            k = y['k'][r]; ad('posisi neto ' + r, k['awal']['neto'] + k['pdpt'] - k['bruto'] - k['aset'] + k['liab'])
            ad('mutasi uang muka ' + r, k['awal']['um'] + k['um_in'] - k['um_out'] - k['um']); ad('mutasi provisi ' + r, k['awal']['peml'] + k['garansi'] - k['perbaikan'] - k['peml'])
        ad('subkon proyek internal = penjualan internal', sum(e['subkon'].values()) - q['internal'])
    return o

if __name__ == '__main__':
    sisa = [k_ for k_ in ISI if k_ not in PAKAI_ISI]; print('isian tidak terpakai:', sisa)
    print('OP', {k_: float(z) for k_, z in OP.items()}, 'PV', float(PV))
    for t in T:
        q, x, y, v, e = R[t], X8[t], X7[t], V8[t], E7[t]; f = lambda d: {str(k_)[:14]: round(float(z), 4) for k_, z in d.items()}
        print('==', t); print(' E8 util', f(v['util']), 'serap', float(v['terserap']), 'fs', float(x['fs']), 'idle', float(x['idle']), 'bench', float(x['bench']), 'kapital', float(x['kapital']), 'amort', float(x['amort']))
        print('  neto', f(x['neto_c']), 'internal', float(x['internal']), 'subkon7', float(sum(e['subkon'].values())), 'tagihan', f(x['tagihan']), 'dasar', f(x['dasar']), 'hpp', float(x['hpp']))
        print(' E7 util', float(e['util']), 'fs', float(y['fs']), 'idle', float(y['idle']), 'pakai', float(sum(e['pakai'].values())), 'tender', f(y['tender_c']), 'hpp', float(y['hpp']))
        for r in R7:
            k = y['k'][r]; print('  ', r[:10], 'eff', float(e['eff'][r]), 'prog', round(float(e['prog'][r]), 6), {z: round(float(k[z]), 4) for z in ('biaya', 'eac', 'poc', 'pdpt', 'bruto', 'neto', 'um', 'peml', 'rugi')})
        print(' LR', {z: rnd(q[z]) for z in ('pend', 'hpp', 'lk', 'bj', 'bu', 'lain', 'ebit', 'keu', 'lsp', 'pph', 'b_pt', 'lb', 'peny', 'laba_lepas', 'bck')})
        print(' KAS', {z: rnd(q[z]) for z in ('op', 'inv', 'fin0', 'pra', 'rv', 'kas', 'ppn', 'upph', 'mka', 'mkl', 'aset', 'liab', 'ek', 'celah')})
        # contoh K-19, K-15 cocok?
    P_ = periksa(); print('periksa', len(P_), 'butir; tidak nol:', [(a_, n, float(z)) for a_, n, z in P_ if z])
