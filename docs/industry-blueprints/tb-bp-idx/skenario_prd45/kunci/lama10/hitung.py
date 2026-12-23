# Hitung tangan KUNCI PRD-45 (penyusun kunci), langsung dari KEBIJAKAN.md PRD-45 dan masukan/ yang sudah ditetapkan.
# Tidak membaca registry, mesin, paket, tertutup, atau keluaran mesin. Presisi penuh (Fraction); pembulatan hanya saat menulis.
# Lapis umum disesuaikan dari pola skenario_prd01/hitung.py (dibaca ulang butir demi butir terhadap KEBIJAKAN PRD-45, terutama yang bertanda †);
# bagian B-E (penjualan dan royalti, rendemen tambang, produk ikutan dua tahap, jasa kontraktor, energi, shift, pool, deplesi, reklamasi) ditulis baru.
import csv, math
from fractions import Fraction as F

OUT = '/home/claude/backtest/PRD-45'
MAS = OUT + '/masukan'

def rd(path): return list(csv.DictReader(open(path, encoding='utf-8')))

# ------------------------------------------------------------------ baca masukan (apa adanya, tidak diubah)
PER = rd(MAS + '/periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ANG = rd(MAS + '/anggota.csv')
def members(d): return [r['anggota'] for r in ANG if r['dimensi'] == d]
P, C, S, M, B, J, G = (members(x) for x in 'pcsmbjg')
K, A, FAS = members('k'), members('a'), members('f')
DEPT = members('d')[0]
SEWA = members('l')[0]
assert len(S) == 4 and len(B) == 1 and len(G) == 10
S_GALI, S_CRUSH, S_HAUL, S_LOAD = S
M_TAMBANG, M_ANGKUT = M
BIK = B[0]

ISI = {}
for r in rd(MAS + '/isian.csv'):
    ISI.setdefault(r['id'], {})[(r['indeks'], r['periode'])] = r['nilai']
def raw(id_, idx='', t='*'):
    d = ISI.get(id_, {})
    if (idx, t) in d: return d[(idx, t)]
    if (idx, '*') in d: return d[(idx, '*')]
    return None
def g(id_, idx='', t='*'):
    v = raw(id_, idx, t)
    return F(0) if v in (None, '') else F(v)
def gs(id_, idx='', t='*'):
    v = raw(id_, idx, t); return v if v is not None else ''
def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())

SA = {}
for r in rd(MAS + '/saldo_awal.csv'): SA[(r['id'], r['indeks'])] = F(r['nilai'])
def sa(id_, idx=''): return SA.get((id_, idx), F(0))
TB0 = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}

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

# skenario (K-08): semua kosong pada masukan ini, tetapi tetap dibawa sebagai faktor
SKV = {t: 1 + g('L1.17.SKEN_VOL', '', t) for t in T}
SKH = {t: 1 + g('L1.17.SKEN_HARGA', '', t) for t in T}
SKB = {t: 1 + g('L1.17.SKEN_BAHAN', '', t) for t in T}
SKE = {t: 1 + g('L1.17.SKEN_ENERGI', '', t) for t in T}
SKU = {t: 1 + g('L1.17.SKEN_UPAH', '', t) for t in T}

# ------------------------------------------------------------------ kalender dan indeks (K-05, K-07)
HK = {t: DAYS[t] - g('L1.1.HARI_LIBUR', '', t) for t in T}
IINF, IUPAH = {}, {}
a_, b_ = F(1), F(1)
for t in T:
    a_ *= 1 + g('L1.1.INFLASI', '', t); b_ *= 1 + g('L1.1.NAIK_UPAH', '', t)
    IINF[t] = a_; IUPAH[t] = b_

# ------------------------------------------------------------------ penjualan, harga daftar, royalti (K-10..K-18)
def vol(p, c, t): return g('L3.PRD45.TARGET_JUAL', ix(p=p, c=c), t) * SKV[t]
def hdaftar(p, c, t):   # K-10, sebelum skenario harga
    ka = g('L3.PRD45.KUALITAS_ACUAN', '', t)
    if ka == 0: return F(0)
    return g('L3.PRD45.HARGA_ACUAN', '', t) * g('L3.PRD45.KUALITAS_JUAL', ix(p=p), t) / ka * (1 + g('L3.PRD45.PREMI_KANAL', ix(p=p, c=c), t))
JUAL = {t: {p: sum(vol(p, c, t) for c in C) for p in P} for t in T}
ROY = {}
for t in T:
    vt = sum(JUAL[t].values())
    beban = g('L3.PRD45.TARIF_ROYALTI', '', t) * g('L3.PRD45.HARGA_ACUAN', '', t) * SKH[t] * vt
    ROY[t] = dict(vt=vt, beban=beban, utang=beban * g('L3.PRD45.HARI_BAYAR_ROYALTI', '', t) / DAYS[t])

# ------------------------------------------------------------------ rendemen dan rencana barang jadi (K-21, K-23)
REND_ID = {S_GALI: 'L3.PRD45.REND_GALI', S_CRUSH: 'L3.PRD45.REND_CRUSH', S_HAUL: 'L3.PRD45.REND_HAUL', S_LOAD: 'L3.PRD45.REND_LOAD'}
def rend(p, s, t):
    v = raw(REND_ID[s], ix(p=p), t)
    return F(1) if v in (None, '') else F(v)
KOEF = {S_GALI: 'L3.PRD45.KOEF_LOWGRADE', S_CRUSH: 'L3.PRD45.KOEF_FINES'}
PR = {t: {} for t in T}
for p in P:
    awal = sa('L2.E3.STOK_JADI_UNIT', ix(p=p))
    for i, t in enumerate(T):
        tn = nxt_t(i)
        target = JUAL[tn][p] * g('L3.PRD45.HARI_STOK_JADI', ix(p=p), t) / DAYS[t]
        hapus = awal * g('L3.PRD45.SUSUT_OPNAME', ix(p=p), t)
        prod = max(F(0), JUAL[t][p] + target + hapus - awal)
        akhir = awal + prod - JUAL[t][p] - hapus
        uin, uout = {}, {}
        x = prod
        for s in reversed(S):
            uout[s] = x; uin[s] = x / rend(p, s, t); x = uin[s]
        ik = {s: uin[s] * g(KOEF[s], ix(p=p), t) if s in KOEF else F(0) for s in S}
        susut = {s: uin[s] - uout[s] - ik[s] for s in S}
        PR[t][p] = dict(awal=awal, jual=JUAL[t][p], nxt=JUAL[tn][p], target=target, hapus=hapus, prod=prod, akhir=akhir,
                        uin=uin, uout=uout, ik=ik, ik_tot=sum(ik.values()), susut=susut)
        awal = akhir
ROM = {t: sum(PR[t][p]['uout'][S_GALI] for p in P) for t in T}

# ------------------------------------------------------------------ jam, utilisasi, shift tambahan (K-20, K-22, K-22a, K-31)
HENTI_ID = {S_GALI: 'L3.PRD45.HENTI_GALI', S_CRUSH: 'L3.PRD45.HENTI_CRUSH', S_HAUL: 'L3.PRD45.HENTI_HAUL', S_LOAD: 'L3.PRD45.HENTI_LOAD'}
JM_ID = {S_CRUSH: 'L3.PRD45.JAM_CRUSH', S_HAUL: 'L3.PRD45.JAM_HAUL', S_LOAD: 'L3.PRD45.JAM_LOAD'}   # penggalian tanpa jam mesin
def jm_unit(p, s, t): return g(JM_ID[s], ix(p=p), t) if s in JM_ID else F(0)
def jo_unit(p, s, t): return g('L3.PRD45.JAM_ORANG_TAHAP', ix(p=p, s=s), t)
KAPN = {t: g('L3.PRD45.KAP_NORMAL_L3', '', t) for t in T}
CAP = {}
for t in T:
    hk = HK[t]
    henti = {s: g(HENTI_ID[s], '', t) for s in S}
    jps = {s: hk * g('L2.E3.JAM_SHIFT', ix(s=s), t) * g('L2.E3.LINI', ix(s=s), t) * (1 - henti[s]) for s in S}
    avail = {s: g('L2.E3.SHIFT', ix(s=s), t) * jps[s] for s in S}
    jm_s = {s: sum(PR[t][p]['uin'][s] * jm_unit(p, s, t) for p in P) for s in S}
    jo_s = {s: sum(PR[t][p]['uin'][s] * jo_unit(p, s, t) for p in P) for s in S}
    util = {s: (jm_s[s] / avail[s] if avail[s] != 0 else F(0)) for s in S}
    umax = max(util.values())
    fs = min(F(1), umax / KAPN[t])
    kurang = {s: max(F(0), jm_s[s] - avail[s]) for s in S}
    cad = {s: g('L2.E3.SHIFT_CADANGAN', ix(s=s), t) for s in S}
    shift = {s: (min(int(cad[s]), math.ceil(kurang[s] / jps[s])) if cad[s] > 0 and jps[s] != 0 else 0) for s in S}
    biaya_shift = {s: shift[s] * g('L2.E3.BIAYA_SHIFT_DASAR', ix(s=s), t) * IUPAH[t] * SKU[t] for s in S}
    efektif = {s: avail[s] + shift[s] * jps[s] for s in S}
    jm_p = {p: sum(PR[t][p]['uin'][s] * jm_unit(p, s, t) for s in S) for p in P}
    jo_p = {p: sum(PR[t][p]['uin'][s] * jo_unit(p, s, t) for s in S) for p in P}
    CAP[t] = dict(hk=hk, henti=henti, jps=jps, avail=avail, jm_s=jm_s, jo_s=jo_s, util=util, umax=umax, fs=fs, kurang=kurang,
                  cad=cad, shift=shift, biaya_shift=biaya_shift, efektif=efektif, jm_p=jm_p, jo_p=jo_p,
                  jm_tot=sum(jm_p.values()), jo_tot=sum(jo_p.values()))

# ------------------------------------------------------------------ produk ikutan (K-23a, K-23b, K-15)
IK = {}
su, sv = sa('L2.E3.STOK_IKUTAN_UNIT', ix(b=BIK)), sa('L2.E3.SALDO_IKUTAN', ix(b=BIK))
for i, t in enumerate(T):
    harga = g('L2.E3.HARGA_IKUTAN', ix(b=BIK), t) * SKH[t]
    pct = g('L2.E3.BIAYA_IKUTAN_PCT', ix(b=BIK), t)
    nrv = harga * (1 - pct)
    per_p = {p: PR[t][p]['ik_tot'] for p in P}
    bentuk = sum(per_p.values())
    bentuk_n = sum(PR[nxt_t(i)][p]['ik_tot'] for p in P)
    masuk = bentuk * nrv
    target = bentuk_n * g('L2.E3.DIO_IKUTAN', ix(b=BIK), t) / DAYS[t]
    ju = max(F(0), su + bentuk - target)
    avg = (sv + masuk) / (su + bentuk) if su + bentuk != 0 else F(0)
    hpp = ju * avg
    pdpt = ju * harga
    olah = pdpt * pct
    IK[t] = dict(su=su, sv=sv, harga=harga, pct=pct, nrv=nrv, per_p=per_p, bentuk=bentuk, bentuk_n=bentuk_n, masuk=masuk,
                 target=target, ju=ju, avg=avg, hpp=hpp, pdpt=pdpt, olah=olah, eu=su + bentuk - ju, ev=sv + masuk - hpp)
    su, sv = IK[t]['eu'], IK[t]['ev']
KREDIT = {t: {p: PR[t][p]['ik_tot'] * IK[t]['nrv'] for p in P} for t in T}

# ------------------------------------------------------------------ jasa kontraktor (K-24..K-27)
def harga_jasa(m, t):
    if m == M_TAMBANG:
        kupas = g('L3.PRD45.STRIP_RATIO', '', t) * g('L3.PRD45.TARIF_OB', '', t) * (1 + g('L3.PRD45.ESKALASI_BBM', '', t))
        return (kupas + g('L3.PRD45.TARIF_GALI', '', t)) * SKB[t], kupas
    return g('L3.PRD45.TARIF_ANGKUT', '', t) * SKB[t], F(0)
def pakai(p, m, t):
    if m == M_TAMBANG: return PR[t][p]['uin'][S_GALI] * g('L3.PRD45.RESEP_JASA', ix(p=p), t)
    return PR[t][p]['prod'] * g('L3.PRD45.ANGKUT_TON', ix(p=p), t)
BH = {t: {} for t in T}
for m in M:
    sq, svb = sa('L2.E3.STOK_UNIT', ix(m=m)), sa('L2.E3.SALDO_BAHAN', ix(m=m))
    for t in T:
        use = sum(pakai(p, m, t) for p in P)
        target = F(0)   # hari stok bahan kosong (K-26)
        beli = max(F(0), use + target - sq)
        h, kupas = harga_jasa(m, t)
        beli_rp = beli * h
        avg = (svb + beli_rp) / (sq + beli) if sq + beli != 0 else F(0)
        BH[t][m] = dict(sq=sq, sv=svb, use=use, beli=beli, h=h, kupas=kupas, beli_rp=beli_rp, avg=avg, use_rp=use * avg,
                        eq=sq + beli - use, ev=svb + beli_rp - use * avg, per_p={p: pakai(p, m, t) for p in P})
        sq, svb = BH[t][m]['eq'], BH[t][m]['ev']

# ------------------------------------------------------------------ properti tambang dan provisi reklamasi (K-39, K-39a)
TB_ = {}
aset_l, prov = sa('L2.E3.SALDO_ASET_LAIN'), sa('L2.E3.SALDO_PROVISI_LAIN')
for t in T:
    cad = g('L3.PRD45.CADANGAN_TON', '', t)
    capex = g('L3.PRD45.CAPEX_TAMBANG', '', t)
    tarif = (aset_l + capex) / cad
    depl = tarif * ROM[t]
    est = g('L3.PRD45.ESTIMASI_TUTUP', '', t)
    tutup = max(F(0), est - prov) / cad
    tambah = tutup * ROM[t]
    akresi = prov * g('L3.PRD45.TARIF_AKRESI', '', t)
    cair = g('L3.PRD45.REALISASI_RECL', '', t)
    TB_[t] = dict(cad=cad, capex=capex, aset0=aset_l, tarif=tarif, depl=depl, aset1=aset_l + capex - depl,
                  est=est, prov0=prov, tutup=tutup, tambah=tambah, akresi=akresi, cair=cair, prov1=prov + tambah + akresi - cair)
    aset_l, prov = TB_[t]['aset1'], TB_[t]['prov1']

# ------------------------------------------------------------------ aset tetap, sewa, biaya dibayar di muka (K-60..K-65)
AS = {}
for a in A:
    AS[a] = dict(tuj=gs('L1.11.TUJUAN', ix(a=a)), umur=int(g('L1.11.UMUR', ix(a=a))), sisa=g('L1.11.NILAI_SISA', ix(a=a)),
                 tgl=gs('L1.11.TGL', ix(a=a)) or None, h0=sa('L1.11.HARGA', ix(a=a)), ak0=sa('L1.11.AKUM', ix(a=a)),
                 siap=gs('L1.11.BULAN_SIAP', ix(a=a)) or None, lepas=gs('L1.11.BULAN_LEPAS', ix(a=a)) or None)
    assert AS[a]['h0'] == g('L1.11.HARGA_AWAL', ix(a=a)) and AS[a]['ak0'] == g('L1.11.AKUM_AWAL', ix(a=a)), a
FA = {t: {} for t in T}
for a in A:
    d0 = AS[a]; harga, akum, adp = d0['h0'], d0['ak0'], sa('L1.11.ADP', ix(a=a))
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=g('L1.11.CAPEX', ix(a=a), t), peny=F(0),
                 lepas_h=F(0), lepas_ak=F(0), hasil=F(0), laba=F(0), pindah=F(0))
        adp += d['capex']
        if d0['siap'] == t:
            d['pindah'] = adp; harga += adp; adp = F(0)
        if d0['lepas'] == t:
            d['hasil'] = g('L1.11.HASIL_JUAL', ix(a=a), t)
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum)
            harga, akum = F(0), F(0)
        else:
            start = d0['tgl'] or d0['siap']
            if harga > 0 and start and mi(start) <= mi(t) < mi(start) + d0['umur']:
                d['peny'] = (harga - d0['sisa']) / d0['umur']
                akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=d0['tuj'])
        FA[t][a] = d
SW_MULAI = gs('L1.12.MULAI_SEWA', ix(l=SEWA)); SW_MASA = int(g('L1.12.MASA_SEWA', ix(l=SEWA)))
SW_DISK = g('L1.12.DISKONTO', ix(l=SEWA)); SW_TUJ = gs('L1.12.TUJUAN_SEWA', ix(l=SEWA))
rr = SW_DISK / 12
LS = {}
liab, rou = sa('L1.12.LIAB_SEWA', ix(l=SEWA)), sa('L1.12.ROU', ix(l=SEWA))
for t in T:
    bayar = g('L1.12.BAYAR_SEWA', ix(l=SEWA), t)
    pv = bayar * (1 - (1 + rr) ** (-SW_MASA)) / rr * (1 + rr)
    d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0), pv=pv)
    if mi(SW_MULAI) <= mi(t) < mi(SW_MULAI) + SW_MASA:
        if t == SW_MULAI:
            d['tambah'] = pv; liab += pv; rou += pv
        else:
            d['bunga'] = liab * rr; liab += d['bunga']
        d['bayar'] = bayar; liab -= bayar
        d['peny'] = pv / SW_MASA; rou -= d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
    LS[t] = d
PP = {}
pre0 = sa('L1.12.PREPAID_SALDO'); sisa_awal = pre0; pre = pre0
for t in T:
    mm = g('L1.12.MASA_MANFAAT', '', t); sm = g('L1.12.SISA_MASA_AWAL', '', t)
    cic = pre0 / (sm if sm else mm)
    am0 = min(cic, sisa_awal); sisa_awal -= am0
    amb = F(0)
    for tb in T:
        v = g('L1.12.PREPAID_BAYAR', '', tb)
        if v and mi(tb) <= mi(t) < mi(tb) + int(mm): amb += v / mm
    bayar = g('L1.12.PREPAID_BAYAR', '', t)
    amort = am0 + amb
    PP[t] = dict(awal=pre, bayar=bayar, am0=am0, amb=amb, amort=amort, akhir=pre + bayar - amort)
    pre = PP[t]['akhir']

# ------------------------------------------------------------------ SDM (K-50..K-58, K-22a, K-33, K-52)
BASIS = {s: gs('L2.E3.BASIS_UPAH', ix(s=s)) for s in S}
SD = {t: {} for t in T}
thr_b = {k: sa('L1.9.UTANG_THR', ix(k=k)) for k in K}; bon_b = {k: sa('L1.9.UTANG_BONUS', ix(k=k)) for k in K}
for t in T:
    nmon = int(t[-2:])
    U = IUPAH[t] * SKU[t]
    for k in K:
        hc = g('L1.9.HC_DASAR', ix(k=k), t) + g('L1.9.HC_KHUSUS', ix(k=k), t)
        dasar = (g('L1.9.GAJI_POKOK', ix(k=k), t) + g('L1.9.TUNJANGAN', ix(k=k), t)) * U
        gaji = hc * dasar * (1 + g('L1.9.LEMBUR_PCT', ix(k=k), t))
        harian = borong = shiftb = F(0)
        if k == 'LANGSUNG':
            harian = sum(CAP[t]['jo_s'][s] for s in S if BASIS[s] == 'JAM') * g('L1.9.TARIF_JAM_HARIAN', '', t) * U
            borong = sum(sum(PR[t][p]['uout'][s] for p in P) * g('L2.E3.TARIF_BORONG', ix(s=s), t) for s in S if BASIS[s] == 'BORONG') * U
            shiftb = sum(CAP[t]['biaya_shift'].values())
        upah_var = harian + borong            # pos rinci L2.E3.UPAH_VARIABEL (tanpa shift)
        upah_hb = upah_var + shiftb           # upah harian dan borongan lapis umum (K-52)
        thr = hc * dasar * g('L1.9.FAKTOR_THR', ix(k=k), t) / 12
        bon = hc * dasar * g('L1.9.FAKTOR_BONUS', ix(k=k), t) / 12
        def bp(tarif, batas):
            tr = g(tarif, '', t); bt = g(batas, '', t) if batas else F(0)
            return hc * (min(dasar, bt) if bt > 0 else dasar) * tr
        kes = bp('L1.9.TARIF_KES', 'L1.9.BATAS_KES'); jht = bp('L1.9.TARIF_JHT', 'L1.9.BATAS_JHT')
        jkk = bp('L1.9.TARIF_JKK', 'L1.9.BATAS_JKK'); jkm = bp('L1.9.TARIF_JKM', 'L1.9.BATAS_JKM'); jp = bp('L1.9.TARIF_JP', 'L1.9.BATAS_JP')
        bpjs = kes + jht + jkk + jkm + jp
        thr_aw = thr_b[k]
        thr_bayar = thr_aw + thr if nmon == int(g('L1.9.BULAN_THR', '', t)) else F(0)
        thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]
        bon_bayar = bon_aw + bon if nmon == int(g('L1.9.BULAN_BONUS', '', t)) else F(0)
        bon_b[k] = bon_aw + bon - bon_bayar
        tot = gaji + upah_hb + thr + bon + bpjs
        ug = (gaji + upah_hb) * g('L1.9.HARI_BAYAR_GAJI', '', t) / DAYS[t]
        ub = bpjs * g('L1.9.HARI_BAYAR_BPJS', '', t) / DAYS[t]
        SD[t][k] = dict(hc=hc, dasar=dasar, gaji=gaji, harian=harian, borong=borong, shiftb=shiftb, upah_var=upah_var, upah_hb=upah_hb,
                        thr=thr, bon=bon, kes=kes, jht=jht, jkk=jkk, jkm=jkm, jp=jp, bpjs=bpjs, tot=tot, ug=ug, ub=ub,
                        thr_aw=thr_aw, thr_bayar=thr_bayar, thr_ak=thr_b[k], bon_ak=bon_b[k], bon_bayar=bon_bayar)

# ------------------------------------------------------------------ biaya produksi (K-28..K-35)
POOL_DASAR_ID = {'listrik pabrik': 'L2.E3.POOL_LISTRIK_DASAR', 'air dan utilitas': 'L2.E3.POOL_AIR_DASAR',
                 'pemeliharaan mesin': 'L2.E3.POOL_PEML_MESIN_DASAR', 'pemeliharaan bangunan': 'L2.E3.POOL_PEML_BANG_DASAR',
                 'rumah tangga pabrik': 'L2.E3.POOL_RT_PABRIK_DASAR', 'mutu dan sanitasi': 'L2.E3.POOL_MUTU_DASAR',
                 'asuransi pabrik': 'L2.E3.POOL_ASURANSI_PABRIK_DASAR'}
POOL_TARIF_ID = {'listrik pabrik': 'L2.E3.POOL_LISTRIK_TARIF', 'air dan utilitas': 'L2.E3.POOL_AIR_TARIF',
                 'pemeliharaan mesin': 'L2.E3.POOL_PEML_MESIN_TARIF'}
assert set(POOL_DASAR_ID) | {'SDM tidak langsung', 'staf pabrik', 'penyusutan pabrik'} == set(G)
EN_ID = {'solar dan genset': 'L3.PRD45.SOLAR_CRUSH', 'listrik': 'L3.PRD45.LISTRIK_CRUSH'}
HEN_ID = {'solar dan genset': 'L3.PRD45.HARGA_SOLAR', 'listrik': 'L3.PRD45.HARGA_LISTRIK'}
assert set(EN_ID) == set(J)
CO = {t: {} for t in T}
wip_b = {p: sa('L2.E3.SALDO_WIP', ix(p=p)) for p in P}
fgv_b = {p: sa('L2.E3.SALDO_JADI', ix(p=p)) for p in P}
PORSI_B = {t: g('L2.E3.PORSI_BERSAMA', '', t) for t in T}
for t in T:
    I = IINF[t]; cap = CAP[t]
    en = {}
    for p in P:
        d = {j: PR[t][p]['uin'][S_CRUSH] * g(EN_ID[j], ix(p=p), t) * g(HEN_ID[j], '', t) * I * SKE[t] for j in J}
        en[p] = dict(rinci=d, tot=sum(d.values()))
    peny_pabrik = sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == 'PABRIK') + (LS[t]['peny'] if SW_TUJ == 'PABRIK' else 0)
    pool = {'SDM tidak langsung': SD[t]['TIDAK_LANGSUNG']['tot'] * PORSI_B[t], 'staf pabrik': SD[t]['STAF_PABRIK']['tot'] * PORSI_B[t],
            'penyusutan pabrik': peny_pabrik * PORSI_B[t]}
    for g_, id_ in POOL_DASAR_ID.items():
        pool[g_] = g(id_, '', t) * I * (SKE[t] if g_ == 'listrik pabrik' else 1)
    gerak = {g_: g(id_, '', t) * cap['jm_tot'] * I * (SKE[t] if g_ == 'listrik pabrik' else 1) for g_, id_ in POOL_TARIF_ID.items()}
    gerak_tot = sum(gerak.values())
    ovh_gerak = {p: gerak_tot * cap['jm_p'][p] / cap['jm_tot'] for p in P}
    basis = {}
    for g_ in G:
        if g_ in ('SDM tidak langsung', 'staf pabrik', 'rumah tangga pabrik'): basis[g_] = cap['jo_p']
        elif g_ == 'pemeliharaan bangunan': basis[g_] = {p: g('L2.E3.LUAS_PRODUK', ix(p=p), t) for p in P}
        elif g_ == 'mutu dan sanitasi': basis[g_] = {p: PR[t][p]['prod'] for p in P}
        else: basis[g_] = cap['jm_p']
    var = {g_: pool[g_] * g('L2.E3.POOL_VAR_PCT', ix(g=g_), t) for g_ in G}
    tet = {g_: pool[g_] - var[g_] for g_ in G}
    serap = {g_: tet[g_] * cap['fs'] for g_ in G}
    idle = sum(tet[g_] - serap[g_] for g_ in G)
    for g_ in G: assert sum(basis[g_].values()) != 0
    alok = {p: {g_: (var[g_] + serap[g_]) * basis[g_][p] / sum(basis[g_].values()) for g_ in G} for p in P}
    Lg = SD[t]['LANGSUNG']
    upah = {p: Lg['tot'] * PORSI_B[t] * cap['jo_p'][p] / cap['jo_tot'] for p in P}
    for p in P:
        jasa_m = {m: BH[t][m]['per_p'][p] * BH[t][m]['avg'] for m in M}
        jasa = sum(jasa_m.values())
        ovh_alok = sum(alok[p].values())
        ovh = ovh_alok + ovh_gerak[p]
        biaya = jasa + upah[p] + en[p]['tot'] + ovh - KREDIT[t][p]
        wip1 = biaya * g('L3.PRD45.HARI_ROM', ix(p=p), t) / DAYS[t]
        sel = biaya + wip_b[p] - wip1
        r_ = PR[t][p]
        den = r_['awal'] + r_['prod']
        cpp = (fgv_b[p] + sel) / den if den != 0 else F(0)
        hpp = r_['jual'] * cpp; afk = r_['hapus'] * cpp
        fg1 = fgv_b[p] + sel - hpp - afk
        CO[t][p] = dict(jasa=jasa, jasa_m=jasa_m, upah=upah[p], en=en[p], ovh=ovh, ovh_alok=ovh_alok, ovh_gerak=ovh_gerak[p],
                        alok=alok[p], kredit=KREDIT[t][p], biaya=biaya, wip0=wip_b[p], wip1=wip1,
                        sel=sel, fg0=fgv_b[p], cpp=cpp, hpp=hpp, afk=afk, fg1=fg1)
        wip_b[p] = wip1; fgv_b[p] = fg1
    CO[t]['_'] = dict(pool=pool, gerak=gerak, gerak_tot=gerak_tot, var=var, tet=tet, serap=serap, idle=idle, basis=basis,
                      peny_pabrik=peny_pabrik)

# ------------------------------------------------------------------ laporan, pajak, modal kerja, kas
TPPN = {t: g('L1.13.TARIF_PPN', '', t) for t in T}
PMASUK = {t: g('L1.13.PORSI_PPN_MASUKAN', '', t) for t in T}
GA_ID = ['L1.10.SEWA_KANTOR_DASAR', 'L1.10.UTIL_KANTOR_DASAR', 'L1.10.KOMUNIKASI_DASAR', 'L1.10.ATK_DASAR', 'L1.10.PERJALANAN_DASAR',
         'L1.10.PROFESIONAL_DASAR', 'L1.10.IZIN_DASAR', 'L1.10.ASURANSI_DASAR', 'L1.10.TI_DASAR', 'L1.10.PEML_KANTOR_DASAR',
         'L1.10.REPRESENTASI_DASAR', 'L1.10.SUMBANGAN_DASAR', 'L1.10.BANK_DASAR', 'L1.10.LAIN_UMUM_DASAR']
O = dict(kas=sa('L1.15.KAS'), piut={c: sa('L1.14.PIUTANG', ix(c=c)) for c in C}, ckpn={c: sa('L1.14.CKPN_SALDO', ix(c=c)) for c in C},
         akr=sa('L1.12.AKRUAL'), ub=sa('L1.14.UTANG_BAHAN'), ul=sa('L1.14.UTANG_LAIN'), imb=sa('L1.9.LIAB_IMBALAN'),
         ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'), pin={f: sa('L1.12.PINJAMAN', ix(f=f)) for f in FAS},
         modal=sa('L1.13.MODAL'), sl=sa('L1.13.SALDO_LABA'), dt=sa('L1.13.PAJAK_TANGGUHAN_SALDO'), oci=sa('L1.13.AKUM_OCI'),
         provu=sa('L1.12.PROVISI'), umj={c: sa('L1.14.UM_PELANGGAN', ix(c=c)) for c in C}, umb=sa('L1.14.UM_PEMASOK'))
JENIS = {f: gs('L1.12.JENIS', ix(f=f)) for f in FAS}
F_KI = [f for f in FAS if JENIS[f] == 'BERJANGKA'][0]; F_RK = [f for f in FAS if JENIS[f] == 'REVOLVER'][0]

def bs_open():
    pers = (sum(sa('L2.E3.SALDO_BAHAN', ix(m=m)) for m in M) + sum(sa('L2.E3.SALDO_WIP', ix(p=p)) for p in P)
            + sum(sa('L2.E3.SALDO_JADI', ix(p=p)) for p in P) + sa('L2.E3.SALDO_IKUTAN', ix(b=BIK)))
    mka = sum(O['piut'].values()) - sum(O['ckpn'].values()) + pers + O['umb'] + sa('L1.12.PREPAID_SALDO')
    mkl = (O['ub'] + O['ul'] + sum(O['umj'].values()) + O['akr'] + sum(sa('L1.9.UTANG_THR', ix(k=k)) for k in K)
           + sum(sa('L1.9.UTANG_GAJI', ix(k=k)) for k in K) + sum(sa('L1.9.UTANG_BPJS', ix(k=k)) for k in K)
           + sum(sa('L1.9.UTANG_BONUS', ix(k=k)) for k in K) + O['imb'] + O['pph'] + O['ppn'] + O['provu']
           + sa('L2.E3.SALDO_PROVISI_LAIN') + sa('L2.E3.SALDO_UTANG_ROYALTI'))
    fa = sum(AS[a]['h0'] - AS[a]['ak0'] for a in A) + sum(sa('L1.11.ADP', ix(a=a)) for a in A)
    aset = O['kas'] + mka + fa + sa('L1.12.ROU', ix(l=SEWA)) + O['dt'] + sa('L2.E3.SALDO_ASET_LAIN')
    liab = mkl + sum(O['pin'].values()) + sa('L1.12.LIAB_SEWA', ix(l=SEWA))
    return dict(mka=mka, mkl=mkl, aset=aset, liab=liab, ek=O['modal'] + O['sl'] + O['oci'], pers=pers, fa=fa)
OPEN = bs_open()

R = {}
st = dict(kas=O['kas'], piut=dict(O['piut']), ckpn=dict(O['ckpn']), akr=O['akr'], ub=O['ub'], ul=O['ul'], imb=O['imb'], ppn=O['ppn'],
          pph=O['pph'], ki=O['pin'][F_KI], rk=O['pin'][F_RK], sl=O['sl'], dt=O['dt'], oci=O['oci'],
          ug={k: sa('L1.9.UTANG_GAJI', ix(k=k)) for k in K}, ubp={k: sa('L1.9.UTANG_BPJS', ix(k=k)) for k in K},
          roy=sa('L2.E3.SALDO_UTANG_ROYALTI'), lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0))
prev = dict(mka=OPEN['mka'], mkl=OPEN['mkl'])

for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]; tp = TPPN[t]; pm = PMASUK[t]
    # pendapatan (K-10..K-16)
    rev = {}
    for p in P:
        for c in C:
            v = vol(p, c, t); hd = hdaftar(p, c, t); kot = v * hd * SKH[t]
            pot = kot * g('L2.E3.DISKON_PCT', ix(p=p, c=c), t); kl = kot * g('L2.E3.KLAIM_PCT', ix(p=p, c=c), t)
            ret = g('L2.E3.RETUR_PCT', ix(p=p, c=c), t) * (kot - pot)
            rev[(p, c)] = dict(v=v, h=hd, kot=kot, pot=pot, kl=kl, ret=ret, neto=kot - pot - kl - ret)
    neto_c = {c: sum(rev[(p, c)]['neto'] for p in P) for c in C}
    pd_ik = IK[t]['pdpt']
    pend = sum(neto_c.values()) + pd_ik
    # beban pokok (K-37)
    hpp_p = sum(CO[t][p]['hpp'] for p in P); afk = sum(CO[t][p]['afk'] for p in P); idle = CO[t]['_']['idle']
    hpp_ik = IK[t]['hpp']; roy = ROY[t]['beban']; depl = TB_[t]['depl']; prov_t = TB_[t]['tambah']
    hpp = hpp_p + idle + afk + hpp_ik + roy + depl + prov_t
    # beban penjualan (K-40..K-44, K-90, K-15)
    vol_c = {c: sum(vol(p, c, t) for p in P) for c in C}
    kirim = sum(vol_c[c] * g('L1.8.KIRIM_UNIT', ix(c=c), t) for c in C)
    komisi = sum(neto_c[c] * g('L1.8.KOMISI_PCT', ix(c=c), t) for c in C)
    promosi = g('L1.8.PROMOSI_DASAR', '', t) * I
    listing = sum(g('L1.8.LISTING', ix(c=c), t) for c in C)
    olah_ik = IK[t]['olah']
    pk = {c: g('L1.13.PORSI_KENA_PPN', ix(c=c), t) for c in C}
    piut = {c: neto_c[c] * (1 + pk[c] * tp) * g('L1.14.DSO', ix(c=c), t) / D for c in C}
    ckpn = {c: piut[c] * g('L1.14.CKPN_PCT', ix(c=c), t) for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == 'JUAL') + (LS[t]['peny'] if SW_TUJ == 'JUAL' else 0)
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + olah_ik
    # beban umum (K-45)
    ga = {id_: g(id_, ix(d=DEPT), t) * I for id_ in GA_ID}
    ga_tot = sum(ga.values())
    peny_umum = sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == 'UMUM') + (LS[t]['peny'] if SW_TUJ == 'UMUM' else 0)
    imbal = g('L1.9.IMBALAN_KERJA', '', t)
    bersama = g('L1.18.BIAYA_BERSAMA', '', t) * g('L1.18.PORSI_ENTITAS', '', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + imbal + PP[t]['amort'] + bersama
    # lain-lain, keuangan (K-63, K-67, K-100)
    laba_lepas = sum(FA[t][a]['laba'] for a in A)
    lain_in = g('L1.15.LAIN_LAIN', '', t)
    lain = laba_lepas + lain_in - g('L1.12.PROVISI_BEBAN', '', t)
    ebit = pend - hpp - bj - bu + lain
    peny_fa = sum(FA[t][a]['peny'] for a in A)
    peny_tot = peny_fa + LS[t]['peny'] + depl
    bunga_ki = st['ki'] * g('L1.12.BUNGA_PCT', ix(f=F_KI), t) / 12
    bunga_rk = st['rk'] * g('L1.12.BUNGA_PCT', ix(f=F_RK), t) / 12
    pdpt_bunga = g('L1.15.PDPT_BUNGA', '', t)
    akresi = TB_[t]['akresi']
    keu = bunga_ki + bunga_rk + LS[t]['bunga'] + akresi - pdpt_bunga
    lsp = ebit - keu
    # PPh (K-83..K-87)
    kor = g('L1.13.KOREKSI', '', t)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += kor
    pkp = st['lsp_ytd'] + st['kor_ytd'] - g('L1.13.RUGI_FISKAL_AWAL', '', t)
    pph_ytd = max(F(0), pkp) * g('L1.13.TARIF_PPH', '', t)
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    dt1 = g('L1.13.PAJAK_TANGGUHAN_SALDO', '', t) if raw('L1.13.PAJAK_TANGGUHAN_SALDO', '', t) not in (None, '') else st['dt']
    btg = st['dt'] - dt1
    lb = lsp - pph - btg
    oci_t = -g('L1.9.UKUR_ULANG', '', t)
    # PPN (K-80..K-82)
    ppn_k = (sum(neto_c[c] * pk[c] for c in C) + pd_ik) * tp
    beli_b = sum(BH[t][m]['beli_rp'] for m in M)
    pool_tunai = sum(CO[t]['_']['pool'][g_] for g_ in POOL_DASAR_ID) + CO[t]['_']['gerak_tot']
    energi = sum(CO[t][p]['en']['tot'] for p in P)
    dasar_lain = ga_tot + pool_tunai + energi + kirim + promosi + listing + olah_ik
    capex_fa = sum(FA[t][a]['capex'] for a in A)
    capex_tb = TB_[t]['capex']
    ppn_m = (beli_b + dasar_lain + capex_fa + capex_tb) * tp * pm
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph25 = g('L1.13.PPH25', '', t); pph29 = g('L1.13.BAYAR_PPH29', '', t)
    pph_akhir = st['pph'] + pph - pph25 - pph29
    # modal kerja (K-90..K-96)
    ub = beli_b * (1 + tp * pm) * g('L1.14.DPO_BAHAN', '', t) / D
    ul = dasar_lain * (1 + tp * pm) * g('L1.14.DPO_LAIN', '', t) / D
    akr = (ga_tot + pool_tunai + energi) * g('L1.12.HARI_AKRUAL', '', t) / D
    pesangon = g('L1.9.BAYAR_PESANGON', '', t)
    imb = st['imb'] + imbal - pesangon + g('L1.9.UKUR_ULANG', '', t)
    pers_b = sum(BH[t][m]['ev'] for m in M); pers_w = sum(CO[t][p]['wip1'] for p in P); pers_j = sum(CO[t][p]['fg1'] for p in P)
    pers_i = IK[t]['ev']
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    umj = sum(g('L1.14.UM_PELANGGAN', ix(c=c), t) for c in C); umb = g('L1.14.UM_PEMASOK', '', t)
    provu = st.get('provu', O['provu']) + g('L1.12.PROVISI_BEBAN', '', t) - g('L1.12.PROVISI_PAKAI', '', t)
    roy_ut = ROY[t]['utang']; prov_r = TB_[t]['prov1']
    mka = sum(piut.values()) - sum(ckpn.values()) + pers_b + pers_w + pers_j + pers_i + umb + PP[t]['akhir']
    mkl = ub + ul + umj + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + provu + prov_r + roy_ut
    # arus kas (K-103)
    op = lb + peny_tot + btg - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl']) - g('L1.9.UKUR_ULANG', '', t)
    hasil = sum(FA[t][a]['hasil'] for a in A)
    inv = hasil - capex_fa - capex_tb
    angs = g('L1.12.ANGSURAN', ix(f=F_KI), t); cair = g('L1.12.CAIR', ix(f=F_KI), t)
    div = g('L1.13.DIVIDEN', '', t); setmod = g('L1.13.SETOR_MODAL', '', t)
    fin0 = cair - angs - LS[t]['pokok'] + setmod - div
    kas_pre = st['kas'] + op + inv + fin0
    kmin = g('L1.12.KAS_MIN', '', t); plafon = g('L1.12.PLAFON', ix(f=F_RK), t)
    if kas_pre < kmin: rv = min(kmin - kas_pre, plafon - st['rk'])
    else: rv = -min(kas_pre - kmin, st['rk'])
    fin = fin0 + rv
    kas = kas_pre + rv
    # kas metode langsung (pemeriksaan independen)
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['upah_hb'] - (SD[t][k]['ug'] - st['ug'][k]) +
                  SD[t][k]['bpjs'] - (SD[t][k]['ub'] - st['ubp'][k]) + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    roy_setor = st['roy'] + roy - roy_ut
    masuk = (sum(neto_c[c] * (1 + pk[c] * tp) for c in C) - (sum(piut.values()) - sum(st['piut'].values()))
             + pd_ik * (1 + tp) + hasil + pdpt_bunga + lain_in + max(F(0), rv) + cair + setmod)
    keluar = (beli_b * (1 + tp * pm) - (ub - st['ub']) + dasar_lain * (1 + tp * pm) - (ul - st['ul']) - (akr - st['akr'])
              + komisi + sdm_kas + pesangon + PP[t]['bayar'] + (capex_fa + capex_tb) * (1 + tp * pm) + LS[t]['bayar']
              + bunga_ki + bunga_rk + angs + setor + pph25 + pph29 + div + max(F(0), -rv) + roy_setor + TB_[t]['cair'] + bersama)
    kas_langsung = st['kas'] + masuk - keluar
    # neraca (K-102)
    fa_h = sum(FA[t][a]['h'] for a in A); fa_ak = sum(FA[t][a]['ak'] for a in A); adp = sum(FA[t][a]['adp'] for a in A)
    ki = st['ki'] + cair - angs; rk = st['rk'] + rv
    sl = st['sl'] + lb - div
    oci_ak = st['oci'] + oci_t
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + dt1 + TB_[t]['aset1']
    liab = mkl + ki + rk + LS[t]['liab']
    ek = O['modal'] + setmod + sl + oci_ak
    R[t] = dict(rev=rev, neto_c=neto_c, pd_ik=pd_ik, pend=pend, hpp_p=hpp_p, idle=idle, afk=afk, hpp_ik=hpp_ik, roy=roy, depl=depl,
                prov_t=prov_t, hpp=hpp, vol_c=vol_c, kirim=kirim, komisi=komisi, promosi=promosi, listing=listing, olah_ik=olah_ik,
                piut=piut, ckpn=ckpn, ckpn0=sum(st['ckpn'].values()), piut0=sum(st['piut'].values()), bck=bck, peny_jual=peny_jual,
                bj=bj, ga=ga, ga_tot=ga_tot, peny_umum=peny_umum, imbal=imbal, bu=bu, laba_lepas=laba_lepas, lain_in=lain_in, lain=lain,
                ebit=ebit, peny_fa=peny_fa, peny_tot=peny_tot, ebitda=ebit + peny_tot, bunga_ki=bunga_ki, bunga_rk=bunga_rk,
                pdpt_bunga=pdpt_bunga, akresi=akresi, keu=keu, lsp=lsp, kor=kor, pkp=pkp, pph_ytd=pph_ytd, pph=pph, btg=btg, lb=lb,
                oci=oci_t, oci_ak=oci_ak, ppn_k=ppn_k, beli_b=beli_b, pool_tunai=pool_tunai, energi=energi, dasar_lain=dasar_lain,
                capex_fa=capex_fa, capex_tb=capex_tb, ppn_m=ppn_m, setor=setor, ppn_awal=st['ppn'], ppn_akhir=ppn_akhir,
                pph25=pph25, pph29=pph29, pph_awal=st['pph'], pph_akhir=pph_akhir, ub=ub, ul=ul, akr=akr, imb=imb, imb0=st['imb'],
                pesangon=pesangon, pers_b=pers_b, pers_w=pers_w, pers_j=pers_j, pers_i=pers_i, thr=thr, bon=bon, ug=ug, ubp=ubp,
                roy_ut=roy_ut, roy0=st['roy'], roy_setor=roy_setor, prov_r=prov_r, mka=mka, mkl=mkl, mka0=prev['mka'], mkl0=prev['mkl'],
                op=op, hasil=hasil, inv=inv, angs=angs, div=div, fin0=fin0, kas_pre=kas_pre, kmin=kmin, plafon=plafon, rv=rv, fin=fin,
                kas0=st['kas'], kas=kas, kas_langsung=kas_langsung, masuk=masuk, keluar=keluar, fa_h=fa_h, fa_ak=fa_ak, adp=adp,
                ki=ki, rk=rk, ki0=st['ki'], rk0=st['rk'], sl=sl, sl0=st['sl'], aset=aset, liab=liab, ek=ek, rou=LS[t]['rou'],
                liab_sewa=LS[t]['liab'], prepaid=PP[t]['akhir'], dt=dt1, sdm_kas=sdm_kas, aset_tb=TB_[t]['aset1'])
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, ki=ki, rk=rk, sl=sl,
              dt=dt1, oci=oci_ak, provu=provu, roy=roy_ut,
              ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K})
    prev = dict(mka=mka, mkl=mkl)

# ------------------------------------------------------------------ pemeriksaan sendiri
def periksa():
    out = [('pembuka', 'tb_awal berjumlah nol', sum(TB0.values())),
           ('pembuka', 'aset - liab - ekuitas pembuka', OPEN['aset'] - OPEN['liab'] - OPEN['ek'])]
    for t in T:
        x = R[t]
        out.append((t, 'aset - liab - ekuitas', x['aset'] - x['liab'] - x['ek']))
        out.append((t, 'kas tidak langsung - kas langsung', x['kas'] - x['kas_langsung']))
        out.append((t, 'kas awal + arus kas bersih - kas akhir', x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']))
        for p in P:
            r_ = PR[t][p]
            for s in S:
                out.append((t, f'neraca massa {p}/{s}', r_['uin'][s] - r_['uout'][s] - r_['ik'][s] - r_['susut'][s]))
                assert r_['susut'][s] >= 0, (t, p, s)
            out.append((t, f'mutasi barang jadi ton {p}', r_['awal'] + r_['prod'] - r_['jual'] - r_['hapus'] - r_['akhir']))
            c = CO[t][p]
            out.append((t, f'mutasi barang jadi Rp {p}', c['fg0'] + c['sel'] - c['hpp'] - c['afk'] - c['fg1']))
        k = IK[t]
        out.append((t, 'mutasi produk ikutan Rp', k['sv'] + k['masuk'] - k['hpp'] - k['ev']))
        out.append((t, 'kredit ikutan - nilai masuk persediaan ikutan', sum(KREDIT[t].values()) - k['masuk']))
        tb = TB_[t]
        out.append((t, 'mutasi properti tambang', tb['aset0'] + tb['capex'] - tb['depl'] - tb['aset1']))
        out.append((t, 'mutasi provisi reklamasi', tb['prov0'] + tb['tambah'] + tb['akresi'] - tb['cair'] - tb['prov1']))
        for m in M:
            h = BH[t][m]
            out.append((t, f'mutasi jasa {m} (Rp)', h['sv'] + h['beli_rp'] - h['use_rp'] - h['ev']))
            out.append((t, f'jasa {m} dibebankan ke produk - pembelian', sum(CO[t][p]['jasa_m'][m] for p in P) - h['beli_rp']))
        c_ = CO[t]['_']
        out.append((t, 'pool dasar - (alokasi + menganggur)', sum(c_['pool'].values()) - sum(CO[t][p]['ovh_alok'] for p in P) - c_['idle']))
        out.append((t, 'gerak - alokasi gerak', c_['gerak_tot'] - sum(CO[t][p]['ovh_gerak'] for p in P)))
        out.append((t, 'SDM langsung - upah produk', SD[t]['LANGSUNG']['tot'] - sum(CO[t][p]['upah'] for p in P)))
        out.append((t, 'utang royalti: awal + beban - setor - akhir', x['roy0'] + x['roy'] - x['roy_setor'] - x['roy_ut']))
    return out

if __name__ == '__main__':
    for t in T:
        x = R[t]; cap = CAP[t]
        print('==', t, 'hk', cap['hk'])
        print(' prod', {p: round(float(PR[t][p]['prod']), 3) for p in P}, 'ROM', round(float(ROM[t]), 2))
        print(' uin', {p: [round(float(PR[t][p]['uin'][s]), 2) for s in S] for p in P})
        print(' jm', {s: round(float(cap['jm_s'][s]), 3) for s in S}, 'avail', {s: float(cap['avail'][s]) for s in S})
        print(' util', {s: round(float(cap['util'][s]), 4) for s in S}, 'fs', round(float(cap['fs']), 6), 'shift', cap['shift'])
        print(' ikutan bentuk', round(float(IK[t]['bentuk']), 2), 'jual', round(float(IK[t]['ju']), 2), 'avg', round(float(IK[t]['avg']), 2))
        print(' cpp', {p: round(float(CO[t][p]['cpp'])) for p in P}, 'idle', rnd(x['idle']))
        print(' pend', rnd(x['pend']), 'hpp', rnd(x['hpp']), 'bj', rnd(x['bj']), 'bu', rnd(x['bu']), 'ebit', rnd(x['ebit']), 'lb', rnd(x['lb']))
        print(' kas', rnd(x['kas']), 'op', rnd(x['op']), 'rv', rnd(x['rv']), 'rk', rnd(x['rk']), 'ppn', rnd(x['ppn_akhir']), 'pph', rnd(x['pph_akhir']))
    bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
    print('periksa: selisih tidak nol =', bad)
