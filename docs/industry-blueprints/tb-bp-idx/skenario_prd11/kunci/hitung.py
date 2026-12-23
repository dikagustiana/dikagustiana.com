# Hitung tangan KUNCI PRD-11 (penyusun kunci), langsung dari KEBIJAKAN.md PRD-11 dan masukan/ yang sudah ditetapkan.
# Tidak membaca registry, mesin, paket/, tertutup/, atau keluaran mesin. Presisi penuh (Fraction);
# pembulatan hanya saat menulis kunci. Lapis umum disesuaikan dari skenario_prd01/hitung.py (dibaca ulang per butir,
# terutama yang bertanda †); bagian B-E (engine E3 + lapis khusus PRD-11) ditulis baru.
import csv, math
from fractions import Fraction as F

OUT = '/home/claude/backtest/PRD-11'
MAS = OUT + '/masukan'

# ------------------------------------------------------------------ baca masukan (tidak diubah)
def rd(fn): return list(csv.DictReader(open(MAS + '/' + fn, encoding='utf-8')))
PER = rd('periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ANG = rd('anggota.csv')
def mem(d): return [r['anggota'] for r in ANG if r['dimensi'] == d]
P, C, S, M, B, J, G, K = (mem(x) for x in 'pcsmbjgk')
A, LSW, FAS = mem('a'), mem('l'), mem('f')
DEPT = mem('d')
ISI = {}
for r in rd('isian.csv'):
    ISI[(r['id'], r['indeks'], r['periode'])] = r['nilai']
def raw(id_, idx='', t=None):
    if t is not None and (id_, idx, t) in ISI: return ISI[(id_, idx, t)]
    return ISI.get((id_, idx, '*'))
def v(id_, idx='', t=None):
    x = raw(id_, idx, t)
    if x is None or x == '': return F(0)
    return F(x)
def ix(**kw): return '|'.join(f'{k}={val}' for k, val in kw.items())
SA = {(r['id'], r['indeks']): F(r['nilai']) for r in rd('saldo_awal.csv')}
def sa(id_, idx=''): return SA.get((id_, idx), F(0))
TB0 = {r['akun']: F(r['nilai']) for r in rd('tb_awal.csv')}

S_KER, S_PEC, S_GIL, S_SOR, S_KEM = S
P_B, P_T = P
BASIS = {s: raw('L2.E3.BASIS_UPAH', ix(s=s)) for s in S}
TAHAP_IKUTAN = {'sekam': S_PEC, 'menir': S_GIL, 'dedak': S_GIL, 'bran dan pollard': S_GIL, 'beras patah': S_SOR}
KOEF_ID = {'sekam': 'L3.PRD11.KOEF_SEKAM', 'menir': 'L3.PRD11.KOEF_MENIR', 'dedak': 'L3.PRD11.KOEF_DEDAK',
           'bran dan pollard': 'L3.PRD11.KOEF_BRAN', 'beras patah': 'L3.PRD11.KOEF_PATAH'}
JAM_ID = {S_KER: 'L3.PRD11.JAM_KERING', S_PEC: 'L3.PRD11.JAM_PECAH', S_GIL: 'L3.PRD11.JAM_GILING', S_SOR: 'L3.PRD11.JAM_SORTASI'}
POOL_ID = {'listrik pabrik': 'L2.E3.POOL_LISTRIK_DASAR', 'air dan utilitas': 'L2.E3.POOL_AIR_DASAR',
           'pemeliharaan mesin': 'L2.E3.POOL_PEML_MESIN_DASAR', 'pemeliharaan bangunan': 'L2.E3.POOL_PEML_BANG_DASAR',
           'rumah tangga pabrik': 'L2.E3.POOL_RT_PABRIK_DASAR', 'mutu dan sanitasi': 'L2.E3.POOL_MUTU_DASAR',
           'asuransi pabrik': 'L2.E3.POOL_ASURANSI_PABRIK_DASAR'}
TARIF_ID = {'listrik pabrik': 'L2.E3.POOL_LISTRIK_TARIF', 'air dan utilitas': 'L2.E3.POOL_AIR_TARIF',
            'pemeliharaan mesin': 'L2.E3.POOL_PEML_MESIN_TARIF'}
GA_ID = ['L1.10.SEWA_KANTOR_DASAR', 'L1.10.UTIL_KANTOR_DASAR', 'L1.10.KOMUNIKASI_DASAR', 'L1.10.ATK_DASAR', 'L1.10.PERJALANAN_DASAR',
         'L1.10.PROFESIONAL_DASAR', 'L1.10.IZIN_DASAR', 'L1.10.ASURANSI_DASAR', 'L1.10.TI_DASAR', 'L1.10.PEML_KANTOR_DASAR',
         'L1.10.REPRESENTASI_DASAR', 'L1.10.SUMBANGAN_DASAR', 'L1.10.BANK_DASAR', 'L1.10.LAIN_UMUM_DASAR']
GA_AKUN = {g: 'GA_' + g.split('.')[2].replace('_DASAR', '') for g in GA_ID}

# ------------------------------------------------------------------ util
def ti(t): return T.index(t)
def nxt_t(i): return T[i + 1] if i < len(T) - 1 else T[i]   # K-03
def fmt(x, d=2):
    s = f"{float(F(x)):,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())
def mi(ym):
    y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
def sdiv(a, b): return F(a) / b if b != 0 else F(0)

# ------------------------------------------------------------------ indeks dan skenario (K-07, K-08)
IINF, IUPAH = {}, {}
a_, b_ = F(1), F(1)
for t in T:
    a_ *= 1 + v('L1.1.INFLASI', '', t); b_ *= 1 + v('L1.1.NAIK_UPAH', '', t); IINF[t] = a_; IUPAH[t] = b_
SK = {t: {k: 1 + v('L1.17.SKEN_' + k, '', t) for k in ('VOL', 'HARGA', 'BAHAN', 'ENERGI', 'UPAH')} for t in T}

# ------------------------------------------------------------------ rendemen (K-21)
def rend(t, p, s):
    if s == S_KER: return 1 - v('L3.PRD11.SUSUT_KERING', ix(p=p), t)
    if s == S_PEC: x = raw('L3.PRD11.REND_PECAH', ix(p=p), t)
    elif s == S_GIL: x = raw('L3.PRD11.REND_GILING', ix(p=p), t)
    elif s == S_SOR: x = raw('L3.PRD11.PORSI_KEPALA', ix(p=p), t)
    else:
        den = 1 + v('L3.PRD11.SELISIH_ISI', ix(p=p), t)
        return sdiv(1 - v('L3.PRD11.REJECT_KEMAS', ix(p=p), t), den)
    return F(1) if x in (None, '') else F(x)
REND = {t: {p: {s: rend(t, p, s) for s in S} for p in P} for t in T}
def koef(p, b): return v(KOEF_ID[b], ix(p=p))
def jm_unit(t, p, s):
    if s == S_KEM: return v('L2.E3.JAM_MESIN_UNIT', ix(p=p, s=s), t)
    return v(JAM_ID[s], ix(p=p), t)
def jo_unit(t, p, s): return v('L3.PRD11.JAM_ORANG_TAHAP', ix(p=p, s=s), t)
def en_unit(t, p, s, j):
    if s == S_GIL and j == 'listrik': return v('L3.PRD11.LISTRIK_GILING', ix(p=p), t)
    if s == S_KER and j == 'bahan bakar pengering': return v('L3.PRD11.BBM_KERING', ix(p=p), t)
    return v('L2.E3.ENERGI_UNIT', ix(p=p, s=s, j=j), t)

# ------------------------------------------------------------------ penjualan volume
VOLR = {t: {(p, c): v('L2.E3.VOL_JUAL', ix(p=p, c=c), t) * SK[t]['VOL'] for p in P for c in C} for t in T}
jual = {t: {p: sum(VOLR[t][(p, c)] for c in C) for p in P} for t in T}

# ------------------------------------------------------------------ rencana barang jadi (K-23) + alur massa (K-21)
PR = {t: {} for t in T}
for p in P:
    awal = sa('L2.E3.STOK_JADI_UNIT', ix(p=p))
    for i, t in enumerate(T):
        D = DAYS[t]; tn = nxt_t(i)
        hs = v('L3.PRD11.HARI_STOK_JADI', ix(p=p), t)
        target = jual[tn][p] * hs / D
        hapus = awal * v('L3.PRD11.SUSUT_OPNAME', ix(p=p), t)
        prod = max(F(0), jual[t][p] + target + hapus - awal)
        akhir = awal + prod - jual[t][p] - hapus
        uin, uout = {}, {}
        x = prod
        for s in reversed(S):
            uout[s] = x
            uin[s] = x / REND[t][p][s]
            x = uin[s]
        ik = {b: uin[TAHAP_IKUTAN[b]] * koef(p, b) for b in B}
        susut = {s: uin[s] - uout[s] - sum(ik[b] for b in B if TAHAP_IKUTAN[b] == s) for s in S}
        PR[t][p] = dict(awal=awal, jual=jual[t][p], nxt=jual[tn][p], hs=hs, target=target, hapus=hapus, prod=prod, akhir=akhir,
                        uin=uin, uout=uout, ik=ik, susut=susut)
        awal = akhir

# ------------------------------------------------------------------ jam, utilisasi, shift tambahan (K-20, K-22, K-22a, K-31)
KAPN = v('L3.PRD11.KAP_NORMAL_L3')
CAP = {}
for t in T:
    hk = DAYS[t] - v('L1.1.HARI_LIBUR', '', t)
    jps = {s: hk * v('L2.E3.JAM_SHIFT', ix(s=s), t) * v('L2.E3.LINI', ix(s=s), t) * (1 - v('L3.PRD11.HENTI_TAHAP', ix(s=s), t)) for s in S}
    avail = {s: v('L2.E3.SHIFT', ix(s=s), t) * jps[s] for s in S}
    jm_ps = {(p, s): PR[t][p]['uin'][s] * jm_unit(t, p, s) for p in P for s in S}
    jo_ps = {(p, s): PR[t][p]['uin'][s] * jo_unit(t, p, s) for p in P for s in S}
    jm_s = {s: sum(jm_ps[(p, s)] for p in P) for s in S}
    jo_s = {s: sum(jo_ps[(p, s)] for p in P) for s in S}
    util = {s: sdiv(jm_s[s], avail[s]) for s in S}
    umax = max(util.values())
    fs = min(F(1), umax / KAPN)
    kurang = {s: max(F(0), jm_s[s] - avail[s]) for s in S}
    cad = {s: v('L2.E3.SHIFT_CADANGAN', ix(s=s), t) for s in S}
    shift_buka = {s: (min(int(cad[s]), math.ceil(kurang[s] / jps[s])) if cad[s] and jps[s] else 0) for s in S}
    biaya_shift = {s: shift_buka[s] * v('L2.E3.BIAYA_SHIFT_DASAR', ix(s=s), t) * IUPAH[t] * SK[t]['UPAH'] for s in S}
    efektif = {s: avail[s] + shift_buka[s] * jps[s] for s in S}
    jm_p = {p: sum(jm_ps[(p, s)] for s in S) for p in P}
    jo_p = {p: sum(jo_ps[(p, s)] for s in S) for p in P}
    CAP[t] = dict(hk=hk, jps=jps, avail=avail, jm_ps=jm_ps, jo_ps=jo_ps, jm_s=jm_s, jo_s=jo_s, util=util, umax=umax, fs=fs,
                  kurang=kurang, cad=cad, shift=shift_buka, biaya_shift=biaya_shift, efektif=efektif, jm_p=jm_p, jo_p=jo_p,
                  jm_tot=sum(jm_p.values()), jo_tot=sum(jo_p.values()))

# ------------------------------------------------------------------ produk ikutan (K-23a, K-23b, K-15)
IK = {t: {} for t in T}
for b in B:
    su, sv = sa('L2.E3.STOK_IKUTAN_UNIT', ix(b=b)), sa('L2.E3.SALDO_IKUTAN', ix(b=b))
    for i, t in enumerate(T):
        D = DAYS[t]; tn = nxt_t(i)
        harga = v('L3.PRD11.HARGA_IKUTAN_L3', ix(b=b), t) * SK[t]['HARGA']
        olah_pct = v('L3.PRD11.BIAYA_OLAH_IKUTAN', ix(b=b), t)
        nrv = harga * (1 - olah_pct)
        per_p = {p: PR[t][p]['ik'][b] for p in P}
        bentuk = sum(per_p.values())
        bentuk_n = sum(PR[tn][p]['ik'][b] for p in P)
        dio = v('L2.E3.DIO_IKUTAN', ix(b=b), t)
        masuk = bentuk * nrv
        target = bentuk_n * dio / D
        ju = max(F(0), su + bentuk - target)
        avg = sdiv(sv + masuk, su + bentuk)
        hpp = ju * avg
        pdpt = ju * harga
        olah = pdpt * olah_pct
        IK[t][b] = dict(su=su, sv=sv, harga=harga, olah_pct=olah_pct, nrv=nrv, per_p=per_p, bentuk=bentuk, bentuk_n=bentuk_n,
                        dio=dio, masuk=masuk, target=target, ju=ju, avg=avg, hpp=hpp, pdpt=pdpt, olah=olah,
                        eu=su + bentuk - ju, ev=sv + masuk - hpp)
        su, sv = su + bentuk - ju, sv + masuk - hpp
KREDIT = {t: {p: sum(PR[t][p]['ik'][b] * IK[t][b]['nrv'] for b in B) for p in P} for t in T}

# ------------------------------------------------------------------ bahan (K-24..K-27)
ISI_SAK = {p: v('L3.PRD11.ISI_SAK', ix(p=p)) for p in P}
def kemasan_kg(t, p): return sdiv(1 + v('L3.PRD11.SAK_RUSAK', ix(p=p), t), ISI_SAK[p])
RESEP = {(P_B, 'gabah'): 'L3.PRD11.RESEP_GABAH', (P_T, 'gandum'): 'L3.PRD11.RESEP_GANDUM'}
def pakai_qty(t, p, m):
    r = PR[t][p]
    if m == 'kemasan': return r['prod'] * kemasan_kg(t, p)
    if (p, m) in RESEP: return r['uin'][S_KER] * v(RESEP[(p, m)], '', t)
    return F(0)
def harga_bahan(t, m):
    if m == 'gabah':
        return sdiv(v('L3.PRD11.HARGA_GABAH', '', t), 1 - v('L3.PRD11.REFRAKSI_GABAH', '', t)) * SK[t]['BAHAN']
    if m == 'gandum':
        return sdiv(v('L3.PRD11.HARGA_GANDUM', '', t), 1 - v('L3.PRD11.REFRAKSI_GANDUM', '', t)) * SK[t]['BAHAN']
    return v('L3.PRD11.HARGA_KARUNG', '', t) * SK[t]['BAHAN']
USE = {t: {(p, m): pakai_qty(t, p, m) for p in P for m in M} for t in T}
BH = {t: {} for t in T}
for m in M:
    sq, sv = sa('L2.E3.STOK_UNIT', ix(m=m)), sa('L2.E3.SALDO_BAHAN', ix(m=m))
    for i, t in enumerate(T):
        D = DAYS[t]; tn = nxt_t(i)
        use = sum(USE[t][(p, m)] for p in P)
        use_n = sum(USE[tn][(p, m)] for p in P)
        dio = v('L2.E3.DIO_BAHAN', ix(m=m), t)
        target = use_n * dio / D
        beli = max(F(0), use + target - sq)
        h = harga_bahan(t, m)
        beli_rp = beli * h
        avg = sdiv(sv + beli_rp, sq + beli)
        use_rp = use * avg
        BH[t][m] = dict(sq=sq, sv=sv, use=use, use_n=use_n, dio=dio, target=target, beli=beli, h=h, beli_rp=beli_rp,
                        avg=avg, use_rp=use_rp, eq=sq + beli - use, ev=sv + beli_rp - use_rp)
        sq, sv = sq + beli - use, sv + beli_rp - use_rp

# ------------------------------------------------------------------ aset tetap, sewa, prepaid (K-60..K-65)
FA = {t: {} for t in T}
AS = {}
for a in A:
    AS[a] = dict(tuj=raw('L1.11.TUJUAN', ix(a=a)), umur=int(v('L1.11.UMUR', ix(a=a))), sisa=v('L1.11.NILAI_SISA', ix(a=a)),
                 tgl=raw('L1.11.TGL', ix(a=a)), siap=raw('L1.11.BULAN_SIAP', ix(a=a)), lepas=raw('L1.11.BULAN_LEPAS', ix(a=a)))
    harga, akum, adp = sa('L1.11.HARGA', ix(a=a)), sa('L1.11.AKUM', ix(a=a)), sa('L1.11.ADP', ix(a=a))
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=v('L1.11.CAPEX', ix(a=a), t), peny=F(0),
                 lepas_h=F(0), lepas_ak=F(0), hasil=F(0), laba=F(0), pindah=F(0))
        adp += d['capex']
        if AS[a]['siap'] == t:
            d['pindah'] = adp; harga += adp; adp = F(0)
        if AS[a]['lepas'] == t:
            d['hasil'] = v('L1.11.HASIL_JUAL', ix(a=a), t)
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum)
            harga, akum = F(0), F(0)
        else:
            start = AS[a]['tgl'] or AS[a]['siap']
            if harga > 0 and start and mi(t) >= mi(start) and mi(t) < mi(start) + AS[a]['umur']:
                d['peny'] = (harga - AS[a]['sisa']) / AS[a]['umur']
                akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=AS[a]['tuj'])
        FA[t][a] = d
LS = {t: {} for t in T}
for l in LSW:
    tuj = raw('L1.12.TUJUAN_SEWA', ix(l=l)); mulai = raw('L1.12.MULAI_SEWA', ix(l=l)); masa = int(v('L1.12.MASA_SEWA', ix(l=l)))
    r = v('L1.12.DISKONTO', ix(l=l)) / 12
    liab, rou = sa('L1.12.LIAB_SEWA', ix(l=l)), sa('L1.12.ROU', ix(l=l))
    for t in T:
        bayar_in = v('L1.12.BAYAR_SEWA', ix(l=l), t)
        pv = bayar_in * (1 - (1 + r) ** (-masa)) / r * (1 + r) if r else bayar_in * masa
        d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0), pv=pv, tuj=tuj, r=r, masa=masa)
        if mulai and mi(t) >= mi(mulai) and mi(t) < mi(mulai) + masa:
            if t == mulai:
                d['tambah'] = pv; liab += pv; rou += pv
            else:
                d['bunga'] = liab * r; liab += d['bunga']
            d['bayar'] = bayar_in; liab -= d['bayar']
            d['peny'] = pv / masa; rou -= d['peny']
        d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
        LS[t][l] = d
def ls_sum(t, k_, tuj=None): return sum(LS[t][l][k_] for l in LSW if tuj is None or LS[t][l]['tuj'] == tuj)
PP = {}
pre0 = sa('L1.12.PREPAID_SALDO'); pre = pre0; sisa_awal = pre0
for i, t in enumerate(T):
    masa = v('L1.12.MASA_MANFAAT', '', t); sisa_masa = v('L1.12.SISA_MASA_AWAL', '', t)
    cic = sdiv(pre0, sisa_masa if sisa_masa else masa)
    a0 = min(cic, sisa_awal); sisa_awal -= a0
    amort = a0
    for tb_ in T[:i + 1]:
        bay = v('L1.12.PREPAID_BAYAR', '', tb_)
        mm = v('L1.12.MASA_MANFAAT', '', tb_)
        if bay and mi(t) < mi(tb_) + int(mm):
            amort += bay / mm
    bayar = v('L1.12.PREPAID_BAYAR', '', t)
    PP[t] = dict(awal=pre, bayar=bayar, amort=amort, amort_awal=a0, akhir=pre + bayar - amort)
    pre = PP[t]['akhir']

# ------------------------------------------------------------------ SDM (K-50..K-58)
SD = {t: {} for t in T}
thr_b = {k: sa('L1.9.UTANG_THR', ix(k=k)) for k in K}; bon_b = {k: sa('L1.9.UTANG_BONUS', ix(k=k)) for k in K}
def cap_(x, lim): return min(x, lim) if lim else x
for i, t in enumerate(T):
    nmon = int(t[-2:]); U = IUPAH[t] * SK[t]['UPAH']
    bt, bb = int(v('L1.9.BULAN_THR', '', t)), int(v('L1.9.BULAN_BONUS', '', t))
    tar = {pg: v('L1.9.TARIF_' + pg, '', t) for pg in ('KES', 'JHT', 'JKK', 'JKM', 'JP')}
    bts = {pg: v('L1.9.BATAS_' + pg, '', t) for pg in ('KES', 'JHT', 'JKK', 'JKM', 'JP')}
    tjam = v('L1.9.TARIF_JAM_HARIAN', '', t)
    for k in K:
        hc = v('L1.9.HC_DASAR', ix(k=k), t) + v('L1.9.HC_KHUSUS', ix(k=k), t)
        dasar = (v('L1.9.GAJI_POKOK', ix(k=k), t) + v('L1.9.TUNJANGAN', ix(k=k), t)) * U
        gaji = hc * dasar * (1 + v('L1.9.LEMBUR_PCT', ix(k=k), t))
        harian = borong = shiftb = F(0)
        if k == 'LANGSUNG':   # K-52†
            harian = sum(CAP[t]['jo_s'][s] for s in S if BASIS[s] == 'JAM') * tjam * U
            borong = sum(sum(PR[t][p]['uout'][s] for p in P) * v('L2.E3.TARIF_BORONG', ix(s=s), t) for s in S if BASIS[s] == 'BORONG') * U
            shiftb = sum(CAP[t]['biaya_shift'].values())
        upah_hb = harian + borong + shiftb
        thr = hc * dasar * v('L1.9.FAKTOR_THR', ix(k=k), t) / 12
        bon = hc * dasar * v('L1.9.FAKTOR_BONUS', ix(k=k), t) / 12
        bp = {pg: hc * cap_(dasar, bts[pg]) * tar[pg] for pg in tar}
        bpjs = sum(bp.values())
        thr_aw = thr_b[k]; thr_bayar = thr_aw + thr if nmon == bt else F(0); thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]; bon_bayar = bon_aw + bon if nmon == bb else F(0); bon_b[k] = bon_aw + bon - bon_bayar
        tot = gaji + upah_hb + thr + bon + bpjs
        ug = (gaji + upah_hb) * v('L1.9.HARI_BAYAR_GAJI', '', t) / DAYS[t]
        ub = bpjs * v('L1.9.HARI_BAYAR_BPJS', '', t) / DAYS[t]
        SD[t][k] = dict(hc=hc, dasar=dasar, gaji=gaji, harian=harian, borong=borong, shiftb=shiftb, upah_hb=upah_hb, thr=thr,
                        bon=bon, bp=bp, bpjs=bpjs, tot=tot, ug=ug, ub=ub, thr_aw=thr_aw, thr_bayar=thr_bayar, thr_ak=thr_b[k],
                        bon_ak=bon_b[k], bon_bayar=bon_bayar)
UPAH_VAR = {t: SD[t]['LANGSUNG']['harian'] + SD[t]['LANGSUNG']['borong'] for t in T}

# ------------------------------------------------------------------ biaya produksi (K-28..K-35)
BAS_JO = ('SDM tidak langsung', 'staf pabrik', 'rumah tangga pabrik')
CO = {t: {} for t in T}
wip_b = {p: sa('L2.E3.SALDO_WIP', ix(p=p)) for p in P}
fgv_b = {p: sa('L2.E3.SALDO_JADI', ix(p=p)) for p in P}
PORSI_B = v('L2.E3.PORSI_BERSAMA')
for t in T:
    I = IINF[t]; cap = CAP[t]; E = SK[t]['ENERGI']
    hen = {j: v('L3.PRD11.HARGA_ENERGI_L3', ix(j=j), t) for j in J}
    en = {}
    for p in P:
        d = {}
        for s in S:
            for j in J:
                q = en_unit(t, p, s, j)
                if q: d[(s, j)] = PR[t][p]['uin'][s] * q * hen[j] * I * E
        en[p] = dict(rinci=d, tot=sum(d.values()))
    peny_pabrik = sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == 'PABRIK') + ls_sum(t, 'peny', 'PABRIK')
    pool = {'SDM tidak langsung': SD[t]['TIDAK_LANGSUNG']['tot'] * PORSI_B, 'staf pabrik': SD[t]['STAF_PABRIK']['tot'] * PORSI_B,
            'penyusutan pabrik': peny_pabrik * PORSI_B}
    for g_, id_ in POOL_ID.items():
        pool[g_] = v(id_, '', t) * I * (E if g_ == 'listrik pabrik' else 1)
    gerak = {g_: v(TARIF_ID[g_], '', t) * cap['jm_tot'] * I * (E if g_ == 'listrik pabrik' else 1) for g_ in TARIF_ID}
    gerak_tot = sum(gerak.values())
    ovh_gerak = {p: gerak_tot * cap['jm_p'][p] / cap['jm_tot'] for p in P}
    basis = {}
    for g_ in G:
        if g_ in BAS_JO: basis[g_] = cap['jo_p']
        elif g_ == 'pemeliharaan bangunan': basis[g_] = {p: v('L2.E3.LUAS_PRODUK', ix(p=p), t) for p in P}
        elif g_ == 'mutu dan sanitasi': basis[g_] = {p: PR[t][p]['prod'] for p in P}
        else: basis[g_] = cap['jm_p']
    var = {g_: pool[g_] * v('L2.E3.POOL_VAR_PCT', ix(g=g_), t) for g_ in G}
    tet = {g_: pool[g_] - var[g_] for g_ in G}
    serap = {g_: tet[g_] * cap['fs'] for g_ in G}
    idle = sum(tet[g_] - serap[g_] for g_ in G)
    alok = {p: {g_: (var[g_] + serap[g_]) * basis[g_][p] / sum(basis[g_].values()) for g_ in G} for p in P}
    Lg = SD[t]['LANGSUNG']
    upah = {p: Lg['tot'] * PORSI_B * cap['jo_p'][p] / cap['jo_tot'] for p in P}
    for p in P:
        bahan_m = {m: USE[t][(p, m)] * BH[t][m]['avg'] for m in M}
        bahan = sum(bahan_m.values())
        ovh_alok = sum(alok[p].values())
        ovh = ovh_alok + ovh_gerak[p]
        biaya = bahan + upah[p] + en[p]['tot'] + ovh - KREDIT[t][p]
        hw = v('L2.E3.HARI_WIP', ix(p=p), t)
        wip1 = biaya * hw / DAYS[t]
        sel = biaya + wip_b[p] - wip1
        r_ = PR[t][p]
        cpp = sdiv(fgv_b[p] + sel, r_['awal'] + r_['prod'])
        hpp = r_['jual'] * cpp; afk = r_['hapus'] * cpp
        fg1 = fgv_b[p] + sel - hpp - afk
        CO[t][p] = dict(bahan=bahan, bahan_m=bahan_m, upah=upah[p], en=en[p], ovh=ovh, ovh_alok=ovh_alok, ovh_gerak=ovh_gerak[p],
                        alok=alok[p], kredit=KREDIT[t][p], biaya=biaya, hw=hw, wip0=wip_b[p], wip1=wip1, sel=sel, fg0=fgv_b[p],
                        cpp=cpp, hpp=hpp, afk=afk, fg1=fg1)
        wip_b[p] = wip1; fgv_b[p] = fg1
    CO[t]['_'] = dict(pool=pool, gerak=gerak, gerak_tot=gerak_tot, var=var, tet=tet, serap=serap, idle=idle, basis=basis,
                      peny_pabrik=peny_pabrik, hen=hen)

# ------------------------------------------------------------------ penjualan, beban, pajak, kas
TPPN = lambda t: v('L1.13.TARIF_PPN', '', t)
PMASUK = lambda t: v('L1.13.PORSI_PPN_MASUKAN', '', t)
st = dict(kas=sa('L1.15.KAS'), piut={c: sa('L1.14.PIUTANG', ix(c=c)) for c in C}, ckpn={c: sa('L1.14.CKPN_SALDO', ix(c=c)) for c in C},
          akr=sa('L1.12.AKRUAL'), ub=sa('L1.14.UTANG_BAHAN'), ul=sa('L1.14.UTANG_LAIN'), imb=sa('L1.9.LIAB_IMBALAN'),
          ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'), pjk_tgh=sa('L1.13.PAJAK_TANGGUHAN_SALDO'),
          pin={f_: sa('L1.12.PINJAMAN', ix(f=f_)) for f_ in FAS}, modal=sa('L1.13.MODAL'), sl=sa('L1.13.SALDO_LABA'),
          oci=sa('L1.13.AKUM_OCI'), provisi=sa('L1.12.PROVISI'),
          ug={k: sa('L1.9.UTANG_GAJI', ix(k=k)) for k in K}, ubp={k: sa('L1.9.UTANG_BPJS', ix(k=k)) for k in K},
          lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0))
JENIS = {f_: raw('L1.12.JENIS', ix(f=f_)) for f_ in FAS}
F_BJ = [f_ for f_ in FAS if JENIS[f_] == 'BERJANGKA']; F_RV = [f_ for f_ in FAS if JENIS[f_] == 'REVOLVER']

def bs_open():
    piut = sum(st['piut'].values()); ck = sum(st['ckpn'].values())
    pers_b = sum(sa('L2.E3.SALDO_BAHAN', ix(m=m)) for m in M); pers_w = sum(sa('L2.E3.SALDO_WIP', ix(p=p)) for p in P)
    pers_j = sum(sa('L2.E3.SALDO_JADI', ix(p=p)) for p in P); pers_i = sum(sa('L2.E3.SALDO_IKUTAN', ix(b=b)) for b in B)
    pers = pers_b + pers_w + pers_j + pers_i
    mka = piut - ck + pers + st['pre'] if 'pre' in st else piut - ck + pers + sa('L1.12.PREPAID_SALDO')
    mkl = (st['ub'] + st['ul'] + st['akr'] + sum(sa('L1.9.UTANG_THR', ix(k=k)) for k in K) + sum(st['ug'].values())
           + sum(st['ubp'].values()) + sum(sa('L1.9.UTANG_BONUS', ix(k=k)) for k in K) + st['imb'] + st['pph'] + st['ppn'] + st['provisi'])
    fa_h = sum(sa('L1.11.HARGA', ix(a=a)) for a in A); fa_ak = sum(sa('L1.11.AKUM', ix(a=a)) for a in A)
    adp = sum(sa('L1.11.ADP', ix(a=a)) for a in A)
    rou = sum(sa('L1.12.ROU', ix(l=l)) for l in LSW); lsw = sum(sa('L1.12.LIAB_SEWA', ix(l=l)) for l in LSW)
    aset = st['kas'] + mka + fa_h - fa_ak + adp + rou + st['pjk_tgh']
    liab = mkl + sum(st['pin'].values()) + lsw
    ek = st['modal'] + st['sl'] + st['oci']
    return dict(mka=mka, mkl=mkl, aset=aset, liab=liab, ek=ek, pers=pers, pers_b=pers_b, pers_w=pers_w, pers_j=pers_j,
                pers_i=pers_i, fa_h=fa_h, fa_ak=fa_ak, piut=piut, ck=ck)
OPEN = bs_open()
prev = dict(mka=OPEN['mka'], mkl=OPEN['mkl'])

R = {}
for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]; tp = TPPN(t); pm = PMASUK(t)
    # pendapatan (K-10..K-16)
    rev = {}
    for p in P:
        for c in C:
            vol = VOLR[t][(p, c)]; h = v('L2.E3.HARGA', ix(p=p, c=c), t) * SK[t]['HARGA']
            kot = vol * h
            pot = kot * v('L2.E3.DISKON_PCT', ix(p=p, c=c), t)
            kl = kot * v('L2.E3.KLAIM_PCT', ix(p=p, c=c), t)
            ret = v('L2.E3.RETUR_PCT', ix(p=p, c=c), t) * (kot - pot)
            rev[(p, c)] = dict(v=vol, h=h, kot=kot, pot=pot, kl=kl, ret=ret, neto=kot - pot - kl - ret)
    neto_c = {c: sum(rev[(p, c)]['neto'] for p in P) for c in C}
    pd_ik = sum(IK[t][b]['pdpt'] for b in B)
    pend = sum(neto_c.values()) + pd_ik
    # beban pokok (K-37)
    hpp_p = sum(CO[t][p]['hpp'] for p in P); afk = sum(CO[t][p]['afk'] for p in P); idle = CO[t]['_']['idle']
    hpp_ik = sum(IK[t][b]['hpp'] for b in B)
    hpp = hpp_p + idle + afk + hpp_ik
    # beban penjualan (K-40..K-44†, K-90†, K-15)
    vol_c = {c: sum(VOLR[t][(p, c)] for p in P) for c in C}
    kirim_c = {c: vol_c[c] * v('L1.8.KIRIM_UNIT', ix(c=c), t) for c in C}
    kirim = sum(kirim_c.values())
    komisi_c = {c: neto_c[c] * v('L1.8.KOMISI_PCT', ix(c=c), t) for c in C}
    komisi = sum(komisi_c.values())
    promosi = v('L1.8.PROMOSI_DASAR', '', t) * I
    listing = sum(v('L1.8.LISTING', ix(c=c), t) for c in C)
    olah_ik = sum(IK[t][b]['olah'] for b in B)
    pk = {c: v('L1.13.PORSI_KENA_PPN', ix(c=c), t) for c in C}
    piut = {c: neto_c[c] * (1 + pk[c] * tp) * v('L1.14.DSO', ix(c=c), t) / D for c in C}
    ckpn = {c: piut[c] * v('L1.14.CKPN_PCT', ix(c=c), t) for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == 'JUAL') + ls_sum(t, 'peny', 'JUAL')
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + olah_ik
    # beban umum (K-45†)
    ga = {g: sum(v(g, ix(d=d_), t) for d_ in DEPT) * I for g in GA_ID}
    ga_tot = sum(ga.values())
    peny_umum = sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == 'UMUM') + ls_sum(t, 'peny', 'UMUM')
    imbal = v('L1.9.IMBALAN_KERJA', '', t)
    jasa = v('L1.18.BIAYA_BERSAMA', '', t) * v('L1.18.PORSI_ENTITAS', '', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + imbal + PP[t]['amort'] + jasa
    # lain-lain, keuangan
    laba_lepas = sum(FA[t][a]['laba'] for a in A)
    lain_in = v('L1.15.LAIN_LAIN', '', t); prov_beban = v('L1.12.PROVISI_BEBAN', '', t)
    lain = laba_lepas + lain_in - prov_beban
    ebit = pend - hpp - bj - bu + lain
    peny_fa = sum(FA[t][a]['peny'] for a in A); peny_rou = ls_sum(t, 'peny')
    peny_tot = peny_fa + peny_rou
    bunga = {f_: st['pin'][f_] * v('L1.12.BUNGA_PCT', ix(f=f_), t) / 12 for f_ in FAS}
    bunga_bank = sum(bunga.values()); bunga_sewa = ls_sum(t, 'bunga')
    pdpt_bunga = v('L1.15.PDPT_BUNGA', '', t)
    keu = bunga_bank + bunga_sewa - pdpt_bunga
    lsp = ebit - keu
    # PPh (K-83, K-85, K-87)
    kor = v('L1.13.KOREKSI', '', t)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += kor
    pkp = st['lsp_ytd'] + st['kor_ytd'] - v('L1.13.RUGI_FISKAL_AWAL', '', t)
    pph_ytd = max(F(0), pkp) * v('L1.13.TARIF_PPH', '', t)
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    tgh_ak = st['pjk_tgh']  # saldo pajak tangguhan tidak diisi per bulan: tetap saldo awal (nol)
    if raw('L1.13.PAJAK_TANGGUHAN_SALDO', '', t) not in (None, ''): tgh_ak = v('L1.13.PAJAK_TANGGUHAN_SALDO', '', t)
    pjk_tgh = st['pjk_tgh'] - tgh_ak
    lb = lsp - pph - pjk_tgh
    # PPN (K-80†..K-82†)
    ppn_k = (sum(neto_c[c] * pk[c] for c in C) + pd_ik) * tp
    beli_b = sum(BH[t][m]['beli_rp'] for m in M)
    pool_tunai = sum(CO[t]['_']['pool'][g_] for g_ in POOL_ID) + CO[t]['_']['gerak_tot']
    energi = sum(CO[t][p]['en']['tot'] for p in P)
    dasar_lain = ga_tot + pool_tunai + energi + kirim + promosi + listing + olah_ik
    capex = sum(FA[t][a]['capex'] for a in A)
    ppn_m = (beli_b + dasar_lain + capex) * tp * pm
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph25 = v('L1.13.PPH25', '', t); pph29 = v('L1.13.BAYAR_PPH29', '', t)
    pph_akhir = st['pph'] + pph - pph25 - pph29
    # modal kerja (K-90†..K-96†)
    ub = beli_b * (1 + tp * pm) * v('L1.14.DPO_BAHAN', '', t) / D
    ul = dasar_lain * (1 + tp * pm) * v('L1.14.DPO_LAIN', '', t) / D
    akr = (ga_tot + pool_tunai + energi) * v('L1.12.HARI_AKRUAL', '', t) / D
    pesangon = v('L1.9.BAYAR_PESANGON', '', t); ukur = v('L1.9.UKUR_ULANG', '', t)
    imb = st['imb'] + imbal - pesangon + ukur
    provisi = st['provisi'] + prov_beban - v('L1.12.PROVISI_PAKAI', '', t)
    pers_b = sum(BH[t][m]['ev'] for m in M); pers_w = sum(CO[t][p]['wip1'] for p in P); pers_j = sum(CO[t][p]['fg1'] for p in P)
    pers_i = sum(IK[t][b]['ev'] for b in B)
    pers = pers_b + pers_w + pers_j + pers_i
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    mka = sum(piut.values()) - sum(ckpn.values()) + pers + PP[t]['akhir']
    mkl = ub + ul + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + provisi
    # arus kas (K-103†)
    op = lb + peny_tot + pjk_tgh - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl']) - ukur
    hasil = sum(FA[t][a]['hasil'] for a in A)
    inv = hasil - capex
    cair = sum(v('L1.12.CAIR', ix(f=f_), t) for f_ in F_BJ)
    angs = sum(v('L1.12.ANGSURAN', ix(f=f_), t) for f_ in F_BJ)
    pokok_sewa = ls_sum(t, 'pokok')
    dividen = v('L1.13.DIVIDEN', '', t); setor_modal = v('L1.13.SETOR_MODAL', '', t)
    fin0 = cair - angs - pokok_sewa + setor_modal - dividen
    kas_pre = st['kas'] + op + inv + fin0
    frv = F_RV[0]; rk0 = st['pin'][frv]
    kasmin = v('L1.12.KAS_MIN', '', t); plafon = v('L1.12.PLAFON', ix(f=frv), t)
    if kas_pre < kasmin: rv = min(kasmin - kas_pre, plafon - rk0)
    else: rv = -min(kas_pre - kasmin, rk0)
    fin = fin0 + rv
    kas = kas_pre + rv
    # kas metode langsung (pemeriksaan independen)
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['upah_hb'] - (SD[t][k]['ug'] - st['ug'][k]) +
                  SD[t][k]['bpjs'] - (SD[t][k]['ub'] - st['ubp'][k]) + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    masuk = (sum(neto_c[c] * (1 + pk[c] * tp) for c in C) - (sum(piut.values()) - sum(st['piut'].values()))
             + pd_ik * (1 + tp) + hasil + pdpt_bunga + lain_in + cair + setor_modal + max(F(0), rv))
    keluar = (beli_b * (1 + tp * pm) - (ub - st['ub']) + dasar_lain * (1 + tp * pm) - (ul - st['ul']) - (akr - st['akr'])
              + komisi + jasa + sdm_kas + pesangon + PP[t]['bayar'] + capex * (1 + tp * pm) + ls_sum(t, 'bayar')
              + bunga_bank + angs + setor + pph25 + pph29 + dividen + max(F(0), -rv) + v('L1.12.PROVISI_PAKAI', '', t))
    kas_langsung = st['kas'] + masuk - keluar
    # neraca (K-102†)
    fa_h = sum(FA[t][a]['h'] for a in A); fa_ak = sum(FA[t][a]['ak'] for a in A); adp = sum(FA[t][a]['adp'] for a in A)
    pin = dict(st['pin'])
    for f_ in F_BJ: pin[f_] = st['pin'][f_] + v('L1.12.CAIR', ix(f=f_), t) - v('L1.12.ANGSURAN', ix(f=f_), t)
    pin[frv] = rk0 + rv
    sl = st['sl'] + lb - dividen
    oci_t = -ukur
    oci = st['oci'] + oci_t
    modal = st['modal'] + setor_modal
    rou = ls_sum(t, 'rou'); liab_sewa = ls_sum(t, 'liab')
    aset = kas + mka + (fa_h - fa_ak) + adp + rou + tgh_ak
    liab = mkl + sum(pin.values()) + liab_sewa
    ek = modal + sl + oci
    R[t] = dict(rev=rev, neto_c=neto_c, pd_ik=pd_ik, pend=pend, hpp_p=hpp_p, idle=idle, afk=afk, hpp_ik=hpp_ik, hpp=hpp,
                vol_c=vol_c, kirim_c=kirim_c, kirim=kirim, komisi_c=komisi_c, komisi=komisi, promosi=promosi, listing=listing,
                olah_ik=olah_ik, pk=pk, piut=piut, ckpn=ckpn, ckpn0=sum(st['ckpn'].values()), piut0=sum(st['piut'].values()),
                bck=bck, peny_jual=peny_jual, bj=bj, ga=ga, ga_tot=ga_tot, peny_umum=peny_umum, imbal=imbal, jasa=jasa, bu=bu,
                laba_lepas=laba_lepas, lain_in=lain_in, lain=lain, ebit=ebit, peny_fa=peny_fa, peny_rou=peny_rou,
                peny_tot=peny_tot, ebitda=ebit + peny_tot, bunga=bunga, bunga_bank=bunga_bank, bunga_sewa=bunga_sewa,
                pdpt_bunga=pdpt_bunga, keu=keu, lsp=lsp, kor=kor, pkp=pkp, pph_ytd=pph_ytd, pph=pph, pjk_tgh=pjk_tgh, lb=lb,
                ppn_k=ppn_k, beli_b=beli_b, pool_tunai=pool_tunai, energi=energi, dasar_lain=dasar_lain, capex=capex,
                ppn_m=ppn_m, setor=setor, ppn_awal=st['ppn'], ppn_akhir=ppn_akhir, pph_awal=st['pph'], pph_akhir=pph_akhir,
                pph25=pph25, ub=ub, ul=ul, akr=akr, imb=imb, imb0=st['imb'], pesangon=pesangon, pers_b=pers_b, pers_w=pers_w,
                pers_j=pers_j, pers_i=pers_i, pers=pers, thr=thr, bon=bon, ug=ug, ubp=ubp, mka=mka, mkl=mkl, mka0=prev['mka'],
                mkl0=prev['mkl'], op=op, hasil=hasil, inv=inv, angs=angs, pokok_sewa=pokok_sewa, dividen=dividen, fin0=fin0,
                kas_pre=kas_pre, kasmin=kasmin, plafon=plafon, rv=rv, fin=fin, kas0=st['kas'], kas=kas,
                kas_langsung=kas_langsung, masuk=masuk, keluar=keluar, fa_h=fa_h, fa_ak=fa_ak, adp=adp, pin=pin,
                pin0=dict(st['pin']), sl=sl, sl0=st['sl'], modal=modal, oci=oci, oci_t=oci_t, aset=aset, liab=liab, ek=ek,
                rou=rou, liab_sewa=liab_sewa, prepaid=PP[t]['akhir'], sdm_kas=sdm_kas, provisi=provisi, tgh=tgh_ak)
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, pin=pin, sl=sl,
              oci=oci, modal=modal, provisi=provisi, pjk_tgh=tgh_ak,
              ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K})
    prev = dict(mka=mka, mkl=mkl)

# ------------------------------------------------------------------ pemeriksaan sendiri
def periksa():
    out = []
    out.append(('awal', 'tb_awal jumlah nol', sum(TB0.values())))
    out.append(('awal', 'neraca pembuka aset - liab - ekuitas', OPEN['aset'] - OPEN['liab'] - OPEN['ek']))
    tbmap = {'KAS': st0_kas, 'PIUTANG': OPEN['piut'], 'CKPN': -OPEN['ck'], 'PERS_BAHAN': OPEN['pers_b'], 'PERS_WIP': OPEN['pers_w'],
             'PERS_JADI': OPEN['pers_j'], 'PERS_IKUTAN': OPEN['pers_i'], 'ASET_TETAP': OPEN['fa_h'], 'AKUM': -OPEN['fa_ak'],
             'PREPAID': sa('L1.12.PREPAID_SALDO'), 'UTANG_USAHA': -sa('L1.14.UTANG_BAHAN'), 'UTANG_LAIN': -sa('L1.14.UTANG_LAIN'),
             'AKRUAL': -sa('L1.12.AKRUAL'), 'UTANG_THR': -sum(sa('L1.9.UTANG_THR', ix(k=k)) for k in K),
             'UTANG_GAJI': -sum(sa('L1.9.UTANG_GAJI', ix(k=k)) for k in K), 'UTANG_BPJS': -sum(sa('L1.9.UTANG_BPJS', ix(k=k)) for k in K),
             'LIAB_IMBALAN': -sa('L1.9.LIAB_IMBALAN'), 'UTANG_PPN': -sa('L1.13.SALDO_PPN'),
             'UTANG_BANK': -sum(sa('L1.12.PINJAMAN', ix(f=f_)) for f_ in FAS), 'MODAL': -sa('L1.13.MODAL'), 'SALDO_LABA': -sa('L1.13.SALDO_LABA')}
    for k_, val in tbmap.items(): out.append(('awal', f'tb_awal {k_} lawan saldo_awal', TB0.get(k_, 0) - val))
    for k_ in TB0: out.append(('awal', f'akun tb_awal {k_} terpetakan', 0 if k_ in tbmap else 1))
    for t in T:
        x = R[t]
        out.append((t, 'aset - liab - ekuitas', x['aset'] - x['liab'] - x['ek']))
        out.append((t, 'kas tidak langsung - kas langsung', x['kas'] - x['kas_langsung']))
        out.append((t, 'kas awal + arus kas bersih - kas akhir', x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']))
        for p in P:
            r_ = PR[t][p]
            out.append((t, f'mutasi barang jadi kg {p}', r_['awal'] + r_['prod'] - r_['jual'] - r_['hapus'] - r_['akhir']))
            c = CO[t][p]
            out.append((t, f'mutasi barang jadi Rp {p}', c['fg0'] + c['sel'] - c['hpp'] - c['afk'] - c['fg1']))
            for s in S:
                ik = sum(r_['ik'][b] for b in B if TAHAP_IKUTAN[b] == s)
                out.append((t, f'neraca massa {p}/{s}', r_['uin'][s] - r_['uout'][s] - ik - r_['susut'][s]))
                assert r_['susut'][s] >= 0, (t, p, s, r_['susut'][s])
            for a_s, b_s in zip(S, S[1:]):
                out.append((t, f'keluar {a_s} = masuk {b_s} ({p})', r_['uout'][a_s] - r_['uin'][b_s]))
        for m in M:
            h = BH[t][m]
            out.append((t, f'mutasi bahan Rp {m}', h['sv'] + h['beli_rp'] - h['use_rp'] - h['ev']))
            out.append((t, f'pemakaian Rp per produk = pemakaian Rp {m}', sum(CO[t][p]['bahan_m'][m] for p in P) - h['use_rp']))
        for b in B:
            k = IK[t][b]
            out.append((t, f'mutasi ikutan Rp {b}', k['sv'] + k['masuk'] - k['hpp'] - k['ev']))
        out.append((t, 'kredit ikutan - nilai masuk persediaan ikutan', sum(KREDIT[t].values()) - sum(IK[t][b]['masuk'] for b in B)))
        c_ = CO[t]['_']
        out.append((t, 'pool dasar - (alokasi + menganggur)', sum(c_['pool'].values()) - sum(CO[t][p]['ovh_alok'] for p in P) - c_['idle']))
        out.append((t, 'gerak - alokasi gerak', c_['gerak_tot'] - sum(CO[t][p]['ovh_gerak'] for p in P)))
        out.append((t, 'SDM langsung - upah produk', SD[t]['LANGSUNG']['tot'] - sum(CO[t][p]['upah'] for p in P)))
        for l in LSW:
            d = LS[t][l]
            out.append((t, f'mutasi liabilitas sewa {l}', d['liab_awal'] + d['tambah'] + d['bunga'] - d['bayar'] - d['liab']))
    return out
st0_kas = sa('L1.15.KAS')

# ------------------------------------------------------------------ Revisi 11: biaya konversi diserap (KEBIJAKAN bagian O, K-34)
KONV, DISERAP, LRK = {}, {}, {}      # per bulan: biaya konversi per produk; saldo kumulatif BIAYA_DISERAP; akun laba rugi lengkap kumulatif
_ser, _lr, _lbk = F(0), {}, F(0)
for t in T:
    x = R[t]; c_ = CO[t]['_']
    # K-33 upah langsung + K-28 energi proses + K-32/K-29a overhead (alokasi pool + bagian mengikuti kegiatan)
    KONV[t] = {p: dict(upah=CO[t][p]['upah'], energi=CO[t][p]['en']['tot'], alok=CO[t][p]['ovh_alok'], gerak=CO[t][p]['ovh_gerak']) for p in P}
    konv = sum(sum(d.values()) for d in KONV[t].values())
    # pemeriksaan silang dari sisi sifat biaya
    silang = SD[t]['LANGSUNG']['tot'] + sum(c_['pool'].values()) + c_['gerak_tot'] + x['energi'] - c_['idle']
    assert konv == silang, (t, konv, silang)
    _ser -= konv; DISERAP[t] = _ser
    # akun laba rugi lengkap menurut sifat, untuk hubungan kontrol TB (2); yang tidak ditulis di kunci.csv tetap dihitung di sini
    bulan = {'PENJUALAN': -sum(r_['kot'] for r_ in x['rev'].values()), 'POTONGAN': sum(r_['pot'] for r_ in x['rev'].values()),
             'KLAIM': sum(r_['kl'] for r_ in x['rev'].values()), 'RETUR': sum(r_['ret'] for r_ in x['rev'].values()),
             'PDPT_SAMPINGAN': -x['pd_ik'], 'HPP': x['hpp_p'], 'IDLE': x['idle'], 'AFKIR': x['afk'], 'HPP_IKUTAN': x['hpp_ik'],
             'ENERGI': x['energi'], 'OVH_* (tujuh pool tunai)': x['pool_tunai'],
             'GAJI_POKOK': sum(SD[t][k]['gaji'] for k in K), 'UPAH_HARIAN': sum(SD[t][k]['upah_hb'] for k in K),
             'THR': sum(SD[t][k]['thr'] for k in K), 'BONUS': sum(SD[t][k]['bon'] for k in K), 'BPJS_*': sum(SD[t][k]['bpjs'] for k in K),
             'IMBALAN': x['imbal'], 'PENY': x['peny_fa'], 'PENY_ROU': x['peny_rou'],
             'KIRIM': x['kirim'], 'KOMISI': x['komisi'], 'PROMOSI': x['promosi'], 'LISTING': x['listing'], 'CKPN_BEBAN': x['bck'],
             'JUAL_KHUSUS': x['olah_ik'], 'GA_*': x['ga_tot'], 'AMORT_PREPAID': PP[t]['amort'], 'JASA_MANAJEMEN': x['jasa'],
             'LABA_JUAL_ASET': -x['laba_lepas'], 'LAIN_LAIN': -(x['lain_in']), 'PROVISI_BEBAN': F(0), 'PDPT_BUNGA': -(x['pdpt_bunga']),
             'BUNGA_BANK': x['bunga_bank'], 'BUNGA_SEWA': x['bunga_sewa'], 'PAJAK_KINI': x['pph'], 'PAJAK_TANGGUHAN': x['pjk_tgh'],
             'BIAYA_DISERAP': -konv}
    for k_, v_ in bulan.items(): _lr[k_] = _lr.get(k_, F(0)) + v_
    LRK[t] = dict(_lr); _lbk += x['lb']
    assert sum(LRK[t].values()) == -_lbk + LRK[t]['IDLE'], (t, float(sum(LRK[t].values()) + _lbk - LRK[t]['IDLE']))
    LRK[t]['_lb_kum'] = _lbk

if __name__ == '__main__':
    for t in T:
        x = R[t]; cap = CAP[t]
        print('==', t, 'I', float(IINF[t]), 'U', float(IUPAH[t]))
        print(' prod', {p: round(float(PR[t][p]['prod']), 2) for p in P})
        print(' uin', {p: [round(float(PR[t][p]['uin'][s])) for s in S] for p in P})
        print(' jm_s', {s: round(float(cap['jm_s'][s]), 2) for s in S}, 'avail', {s: round(float(cap['avail'][s]), 2) for s in S})
        print(' util', {s: round(float(cap['util'][s]), 4) for s in S}, 'fs', round(float(cap['fs']), 6), 'shift', cap['shift'])
        for p in P:
            c = CO[t][p]
            print('  ', p, 'bahan', rnd(c['bahan']), 'upah', rnd(c['upah']), 'en', rnd(c['en']['tot']), 'ovh', rnd(c['ovh']),
                  'kredit', rnd(c['kredit']), 'biaya', rnd(c['biaya']), 'cpp', round(float(c['cpp']), 2))
        for b in B:
            k = IK[t][b]
            print('  ', b, 'bentuk', round(float(k['bentuk'])), 'jual', round(float(k['ju'])), 'avg', round(float(k['avg']), 2), 'akhir', round(float(k['eu'])))
        for m in M:
            h = BH[t][m]
            print('  ', m, 'pakai', round(float(h['use'])), 'beli', round(float(h['beli'])), 'avg', round(float(h['avg']), 2), 'akhir', round(float(h['eq'])))
        print(' pend', rnd(x['pend']), 'hpp', rnd(x['hpp']), 'idle', rnd(x['idle']), 'bj', rnd(x['bj']), 'bu', rnd(x['bu']),
              'ebit', rnd(x['ebit']), 'lsp', rnd(x['lsp']), 'lb', rnd(x['lb']))
        print(' kas', rnd(x['kas']), 'op', rnd(x['op']), 'rv', rnd(x['rv']), 'rk', rnd(x['pin']['rekening koran']), 'ppn', rnd(x['ppn_akhir']),
              'pph', rnd(x['pph_akhir']))
    bad = [(t, n, float(val)) for t, n, val in periksa() if val != 0]
    print('periksa:', len(periksa()), 'butir; tidak nol =', bad)
