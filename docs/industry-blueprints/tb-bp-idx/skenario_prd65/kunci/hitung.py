# Hitung tangan KUNCI PRD-65 (penyusun kunci), langsung dari KEBIJAKAN.md PRD-65 dan masukan/ yang sudah ditetapkan.
# Tidak membaca registry, paket, mesin, atau berkas tertutup. Presisi penuh (Fraction); pembulatan hanya saat menulis.
# Lapis umum disesuaikan dari pola skenario_prd01/hitung.py (dibaca ulang per butir K-nn PRD-65, terutama yang bertanda †);
# bagian B-E (penjualan, cukai, pita, NRV, kemasan beredar, rendemen, ikutan, bahan, energi, pool) ditulis baru.
import csv
from fractions import Fraction as F

OUT = '/home/claude/backtest/PRD-65'
MAS = OUT + '/masukan'

# ------------------------------------------------------------------ baca masukan (apa adanya)
def _rd(f): return list(csv.DictReader(open(MAS + '/' + f, encoding='utf-8')))
PER = _rd('periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ANG = {}
ATTR = {}
for r in _rd('anggota.csv'):
    ANG.setdefault(r['dimensi'], []).append(r['anggota'])
    ATTR[(r['dimensi'], r['anggota'])] = dict(kv.split('=', 1) for kv in r['atribut'].split(';') if kv)
P, C, S, M, B, J, Q, G = (ANG[d] for d in 'pcsmbjqg')
K, A, FAS = ANG['k'], ANG['a'], ANG['f']
DEPT = ANG['d'][0]; SEWA = ANG['l'][0]
BIR, ANGGUR, SPIRIT = P
FERM, MATANG, BOTOL = S
MOL, MALT, BUAH, RAGI, TUTUP = M
KI = [f for f in FAS if ATTR[('f', f)]['L1.12.JENIS'] == 'BERJANGKA'][0]
RK = [f for f in FAS if ATTR[('f', f)]['L1.12.JENIS'] == 'REVOLVER'][0]

def _key(idx): return frozenset(tuple(kv.split('=', 1)) for kv in idx.split('|')) if idx else frozenset()
ISI = {}
for r in _rd('isian.csv'):
    ISI.setdefault((r['id'], _key(r['indeks'])), {})[r['periode']] = r['nilai']
USED = set()
def raw(id_, t='*', **ix):
    k = (id_, frozenset(ix.items()))
    d = ISI.get(k)
    if d is None: return None
    USED.add(k)
    if t in d: return d[t]
    if '*' in d: return d['*']
    return None
def v(id_, t='*', **ix):   # K-04: kosong berarti nol
    x = raw(id_, t, **ix)
    return F(x) if x not in (None, '') else F(0)
def txt(id_, **ix): return raw(id_, '*', **ix)
SA = {}
for r in _rd('saldo_awal.csv'):
    SA[(r['id'], _key(r['indeks']))] = F(r['nilai'])
def o(id_, **ix): return SA.get((id_, frozenset(ix.items())), F(0))
TB0 = {r['akun']: F(r['nilai']) for r in _rd('tb_awal.csv')}

def ti(t): return T.index(t)
def nxt_t(i): return T[i + 1] if i < len(T) - 1 else T[i]   # K-03
def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())
def mi(ym):
    y, m = ym.split('-'); return int(y) * 12 + int(m) - 1

# ------------------------------------------------------------------ indeks dan skenario (K-07, K-08)
IINF, IUPAH = {}, {}
a_, b_ = F(1), F(1)
for t in T:
    a_ *= 1 + v('L1.1.INFLASI', t); b_ *= 1 + v('L1.1.NAIK_UPAH', t); IINF[t] = a_; IUPAH[t] = b_
SK = {t: {k: 1 + v('L1.17.SKEN_' + k, t) for k in ('VOL', 'HARGA', 'BAHAN', 'ENERGI', 'UPAH')} for t in T}
TPPN = v('L1.13.TARIF_PPN'); PMASUK = v('L1.13.PORSI_PPN_MASUKAN'); TPPH = v('L1.13.TARIF_PPH')

# ------------------------------------------------------------------ B. penjualan (K-10..K-16)
REV = {t: {} for t in T}
for t in T:
    for p in P:
        for c in C:
            vol = v('L3.PRD65.VOL_BOTOL', t, p=p, c=c) * SK[t]['VOL']
            h = v('L3.PRD65.HARGA_BOTOL', t, p=p, c=c) * SK[t]['HARGA']
            kot = vol * h
            pot = kot * v('L3.PRD65.DISKON_KANAL', t, c=c)
            kl = kot * v('L2.E3.KLAIM_PCT', t, p=p, c=c)
            ret = v('L3.PRD65.RETUR_BOTOL', t, p=p, c=c) * (kot - pot)
            REV[t][(p, c)] = dict(v=vol, h=h, kot=kot, pot=pot, kl=kl, ret=ret, neto=kot - pot - kl - ret)
JUAL = {t: {p: sum(REV[t][(p, c)]['v'] for c in C) for p in P} for t in T}

# tarif cukai per botol (K-18)
TARIF = {p: v('L3.PRD65.TARIF_LITER', p=p) * v('L3.PRD65.ISI_LITER', p=p) for p in P}
PORSI_KELUAR = {p: v('L3.PRD65.PORSI_LUNAS_KELUAR', p=p) for p in P}

# ------------------------------------------------------------------ C. rencana barang jadi (K-23) + rendemen (K-21)
REND = {p: {FERM: v('L3.PRD65.REND_FERMENTASI', p=p), MATANG: 1 - v('L3.PRD65.SUSUT_PENGUAPAN', p=p),
            BOTOL: v('L3.PRD65.YIELD_BOTOL', p=p)} for p in P}
for p in P:
    for s in S:
        if raw({FERM: 'L3.PRD65.REND_FERMENTASI', MATANG: 'L3.PRD65.SUSUT_PENGUAPAN', BOTOL: 'L3.PRD65.YIELD_BOTOL'}[s], p=p) is None:
            REND[p][s] = F(1)   # rendemen tidak diisi = 1
PR = {t: {} for t in T}
for p in P:
    awal = o('L2.E3.STOK_JADI_UNIT', p=p)
    for i, t in enumerate(T):
        jual = JUAL[t][p]; jual_n = JUAL[nxt_t(i)][p]
        target = jual_n * v('L3.PRD65.HARI_JADI', t, p=p) / DAYS[t]
        hapus = awal * v('L3.PRD65.AFKIR_PCT', t, p=p)
        prod = max(F(0), jual + target + hapus - awal)
        akhir = awal + prod - jual - hapus
        uin, uout = {}, {}
        x = prod
        for s in reversed(S):
            uout[s] = x; uin[s] = x / REND[p][s]; x = uin[s]
        PR[t][p] = dict(awal=awal, jual=jual, jual_n=jual_n, target=target, hapus=hapus, prod=prod, akhir=akhir, uin=uin, uout=uout)
        awal = akhir

# ------------------------------------------------------------------ jam, utilisasi (K-20, K-22, K-22a, K-31)
JM = {(p, s): v('L3.PRD65.JAM_MESIN_BOTOL', p=p, s=s) for p in P for s in S}
JO = {(p, s): v('L3.PRD65.JAM_ORANG_BOTOL', p=p, s=s) for p in P for s in S}
KAPN = v('L3.PRD65.KAP_NORMAL_PABRIK')
CAP = {}
for t in T:
    hk = DAYS[t] - v('L1.1.HARI_LIBUR', t)
    avail = {s: hk * v('L3.PRD65.SHIFT_ST', t, s=s) * v('L3.PRD65.JAM_SHIFT_ST', t, s=s) * v('L3.PRD65.LINI_ST', t, s=s)
             * (1 - v('L3.PRD65.HENTI_ST', t, s=s)) for s in S}
    jm_s = {s: sum(PR[t][p]['uin'][s] * JM[(p, s)] for p in P) for s in S}
    jo_s = {s: sum(PR[t][p]['uin'][s] * JO[(p, s)] for p in P) for s in S}
    util = {s: (jm_s[s] / avail[s] if avail[s] else F(0)) for s in S}
    umax = max(util.values())
    fs = min(F(1), umax / KAPN)
    jm_p = {p: sum(PR[t][p]['uin'][s] * JM[(p, s)] for s in S) for p in P}
    jo_p = {p: sum(PR[t][p]['uin'][s] * JO[(p, s)] for s in S) for p in P}
    CAP[t] = dict(hk=hk, avail=avail, jm_s=jm_s, jo_s=jo_s, util=util, umax=umax, fs=fs, jm_p=jm_p, jo_p=jo_p,
                  jm_tot=sum(jm_p.values()), jo_tot=sum(jo_p.values()))

# ------------------------------------------------------------------ produk ikutan (K-23a, K-23b, K-15)
KOEF = {B[0]: 'L3.PRD65.KOEF_AMPAS', B[1]: 'L3.PRD65.KOEF_CO2'}
HIK = {B[0]: 'L3.PRD65.HARGA_AMPAS', B[1]: 'L3.PRD65.HARGA_CO2'}
def ik_p(t, p, b): return PR[t][p]['uin'][FERM] * v(KOEF[b], t, p=p)
IK = {t: {} for t in T}
for b in B:
    su, sv = o('L2.E3.STOK_IKUTAN_UNIT', b=b), o('L2.E3.SALDO_IKUTAN', b=b)
    for i, t in enumerate(T):
        harga = v(HIK[b], t) * SK[t]['HARGA']
        olah_pct = v('L2.E3.BIAYA_IKUTAN_PCT', t, b=b)
        nrv = harga * (1 - olah_pct)
        per_p = {p: ik_p(t, p, b) for p in P}
        bentuk = sum(per_p.values())
        bentuk_n = sum(ik_p(nxt_t(i), p, b) for p in P)
        masuk = bentuk * nrv
        target = bentuk_n * v('L2.E3.DIO_IKUTAN', t, b=b) / DAYS[t]
        ju = max(F(0), su + bentuk - target)
        avg = (sv + masuk) / (su + bentuk) if su + bentuk else F(0)
        hpp = ju * avg
        pdpt = ju * harga
        olah = pdpt * olah_pct
        IK[t][b] = dict(su=su, sv=sv, harga=harga, nrv=nrv, per_p=per_p, bentuk=bentuk, bentuk_n=bentuk_n, masuk=masuk,
                        target=target, ju=ju, avg=avg, hpp=hpp, pdpt=pdpt, olah=olah, eu=su + bentuk - ju, ev=sv + masuk - hpp)
        su, sv = su + bentuk - ju, sv + masuk - hpp
KREDIT = {t: {p: sum(IK[t][b]['per_p'][p] * IK[t][b]['nrv'] for b in B) for p in P} for t in T}

# ------------------------------------------------------------------ D. bahan (K-24..K-27)
def resep(t, p, m):
    isi = v('L3.PRD65.ISI_LITER', t, p=p); y = v('L3.PRD65.YIELD_ALKOHOL', t, p=p)
    pm = v('L3.PRD65.KOMPOSISI_MOLASE', t, p=p); pt = v('L3.PRD65.KOMPOSISI_MALT', t, p=p)
    porsi = {MOL: pm, MALT: pt, BUAH: 1 - pm - pt}
    if m in porsi: return isi * porsi[m] / y if y else F(0)
    if m == RAGI: return v('L3.PRD65.RAGI_BOTOL', t, p=p)
    return F(0)
def pakai_qty(t, p, m):
    r = PR[t][p]
    q = r['uin'][FERM] * resep(t, p, m)
    if m == TUTUP: q += r['prod'] * v('L3.PRD65.TUTUP_LABEL', t, p=p)
    return q * (1 + v('L3.PRD65.SELISIH_BAHAN', t, m=m))
def harga_bahan(t, m):
    den = 1 - v('L3.PRD65.BEA_ANGKUT', t, m=m)
    if den == 0: return F(0)
    return (v('L3.PRD65.HARGA_BAHAN_LOKAL', t, m=m) + v('L3.PRD65.HARGA_IMPOR', t, m=m) * v('L1.1.KURS', t)) / den * SK[t]['BAHAN']
USE = {t: {(p, m): pakai_qty(t, p, m) for p in P for m in M} for t in T}
BH = {t: {} for t in T}
for m in M:
    sq, sv = o('L2.E3.STOK_UNIT', m=m), o('L2.E3.SALDO_BAHAN', m=m)
    for i, t in enumerate(T):
        use = sum(USE[t][(p, m)] for p in P)
        use_n = sum(USE[nxt_t(i)][(p, m)] for p in P)
        target = use_n * v('L3.PRD65.HARI_STOK_BAHAN', t, m=m) / DAYS[t]
        beli = max(F(0), use + target - sq)
        h = harga_bahan(t, m)
        beli_rp = beli * h
        avg = (sv + beli_rp) / (sq + beli) if sq + beli else F(0)
        use_rp = use * avg
        BH[t][m] = dict(sq=sq, sv=sv, use=use, use_n=use_n, target=target, beli=beli, h=h, beli_rp=beli_rp,
                        avg=avg, use_rp=use_rp, eq=sq + beli - use, ev=sv + beli_rp - use_rp,
                        usd=v('L3.PRD65.HARGA_IMPOR', t, m=m))
        sq, sv = sq + beli - use, sv + beli_rp - use_rp

# ------------------------------------------------------------------ aset tetap, sewa, prepaid (K-60..K-65)
FA = {t: {} for t in T}
for a in A:
    tuj = ATTR[('a', a)]['L1.11.TUJUAN']
    umur = v('L1.11.UMUR', a=a); sisa = v('L1.11.NILAI_SISA', a=a); tgl = txt('L1.11.TGL', a=a)
    siap = txt('L1.11.BULAN_SIAP', a=a); lepas = txt('L1.11.BULAN_LEPAS', a=a)
    harga, akum, adp = o('L1.11.HARGA', a=a), o('L1.11.AKUM', a=a), o('L1.11.ADP', a=a)
    assert harga == v('L1.11.HARGA_AWAL', a=a) and akum == v('L1.11.AKUM_AWAL', a=a), a
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=v('L1.11.CAPEX', t, a=a), peny=F(0),
                 lepas_h=F(0), lepas_ak=F(0), hasil=v('L1.11.HASIL_JUAL', t, a=a), laba=F(0), pindah=F(0))
        adp += d['capex']
        if siap == t:
            d['pindah'] = adp; harga += adp; adp = F(0)
        if lepas == t:
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum)
            harga, akum = F(0), F(0)
        else:
            start = tgl if tgl else siap
            if harga > 0 and start and mi(t) >= mi(start) and mi(t) < mi(start) + umur:
                d['peny'] = (harga - sisa) / umur
                akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=tuj)
        FA[t][a] = d
SEWA_TUJ = ATTR[('l', SEWA)]['L1.12.TUJUAN_SEWA']
SEWA_MULAI = txt('L1.12.MULAI_SEWA', l=SEWA); SEWA_MASA = int(v('L1.12.MASA_SEWA', l=SEWA)); SEWA_DISK = v('L1.12.DISKONTO', l=SEWA)
r_ = SEWA_DISK / 12
LS = {}
liab, rou = o('L1.12.LIAB_SEWA', l=SEWA), o('L1.12.ROU', l=SEWA)
for t in T:
    bayar_in = v('L1.12.BAYAR_SEWA', t, l=SEWA)
    pv = bayar_in * (1 - (1 + r_) ** (-SEWA_MASA)) / r_ * (1 + r_)
    d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0), pv=pv)
    if mi(t) >= mi(SEWA_MULAI) and mi(t) < mi(SEWA_MULAI) + SEWA_MASA:
        if t == SEWA_MULAI:
            d['tambah'] = pv; liab += pv; rou += pv
        else:
            d['bunga'] = liab * r_; liab += d['bunga']
        d['bayar'] = bayar_in; liab -= d['bayar']
        d['peny'] = pv / SEWA_MASA; rou -= d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
    LS[t] = d
PP = {}
pre = o('L1.12.PREPAID_SALDO'); pre0 = pre; sisa0 = pre0
MASA = v('L1.12.MASA_MANFAAT'); SISA_MASA = v('L1.12.SISA_MASA_AWAL')
for t in T:
    cic0 = min(pre0 / (SISA_MASA if SISA_MASA else MASA), sisa0) if (SISA_MASA or MASA) else F(0)
    sisa0 -= cic0
    amort = cic0
    for tb in T:
        bv = v('L1.12.PREPAID_BAYAR', tb)
        if bv and mi(t) >= mi(tb) and mi(t) < mi(tb) + MASA:
            amort += bv / MASA
    bayar = v('L1.12.PREPAID_BAYAR', t)
    PP[t] = dict(awal=pre, bayar=bayar, amort=amort, amort0=cic0, akhir=pre + bayar - amort)
    pre = PP[t]['akhir']

# ------------------------------------------------------------------ SDM (K-50..K-58)
BASIS = {s: txt('L2.E3.BASIS_UPAH', s=s) for s in S}
for s in S: assert BASIS[s] == ATTR[('s', s)]['L2.E3.BASIS_UPAH']
SD = {t: {} for t in T}
thr_b = {k: o('L1.9.UTANG_THR', k=k) for k in K}; bon_b = {k: o('L1.9.UTANG_BONUS', k=k) for k in K}
def cap_(x, batas): return min(x, batas) if batas else x
UPAH_VAR = {}
for t in T:
    nmon = int(t[-2:])
    harian_eng = sum(CAP[t]['jo_s'][s] for s in S if BASIS[s] == 'JAM') * v('L1.9.TARIF_JAM_HARIAN', t) * IUPAH[t] * SK[t]['UPAH']
    UPAH_VAR[t] = harian_eng   # tanpa borongan (tidak ada tahap BORONG) dan tanpa shift tambahan (nol)
    for k in K:
        hc = v('L1.9.HC_DASAR', t, k=k) + v('L1.9.HC_KHUSUS', t, k=k)
        dasar = (v('L1.9.GAJI_POKOK', t, k=k) + v('L1.9.TUNJANGAN', t, k=k)) * IUPAH[t] * SK[t]['UPAH']
        gaji = hc * dasar * (1 + v('L1.9.LEMBUR_PCT', t, k=k))
        harian = harian_eng if k == 'LANGSUNG' else F(0)
        thr = hc * dasar * v('L1.9.FAKTOR_THR', t, k=k) / 12
        bon = hc * dasar * v('L1.9.FAKTOR_BONUS', t, k=k) / 12
        kes = hc * cap_(dasar, v('L1.9.BATAS_KES', t)) * v('L1.9.TARIF_KES', t)
        jht = hc * cap_(dasar, v('L1.9.BATAS_JHT', t)) * v('L1.9.TARIF_JHT', t)
        jkk = hc * cap_(dasar, v('L1.9.BATAS_JKK', t)) * v('L1.9.TARIF_JKK', t)
        jkm = hc * cap_(dasar, v('L1.9.BATAS_JKM', t)) * v('L1.9.TARIF_JKM', t)
        jp = hc * cap_(dasar, v('L1.9.BATAS_JP', t)) * v('L1.9.TARIF_JP', t)
        bpjs = kes + jht + jkk + jkm + jp
        thr_aw = thr_b[k]
        thr_bayar = thr_aw + thr if nmon == int(v('L1.9.BULAN_THR', t)) else F(0)
        thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]
        bon_bayar = bon_aw + bon if nmon == int(v('L1.9.BULAN_BONUS', t)) else F(0)
        bon_b[k] = bon_aw + bon - bon_bayar
        tot = gaji + harian + thr + bon + bpjs
        ug = (gaji + harian) * v('L1.9.HARI_BAYAR_GAJI', t) / DAYS[t]
        ub = bpjs * v('L1.9.HARI_BAYAR_BPJS', t) / DAYS[t]
        SD[t][k] = dict(hc=hc, dasar=dasar, gaji=gaji, harian=harian, thr=thr, bon=bon, kes=kes, jht=jht, jkk=jkk, jkm=jkm, jp=jp,
                        bpjs=bpjs, tot=tot, ug=ug, ub=ub, thr_aw=thr_aw, thr_bayar=thr_bayar, thr_ak=thr_b[k], bon_ak=bon_b[k],
                        bon_bayar=bon_bayar)

# ------------------------------------------------------------------ energi, pool, upah langsung, biaya produksi (K-28..K-35)
EN_ID = {J[0]: 'L3.PRD65.ENERGI_BOTOL_UAP', J[1]: 'L3.PRD65.ENERGI_BOTOL_LISTRIK'}
HEN_ID = {J[0]: 'L3.PRD65.HARGA_UAP', J[1]: 'L3.PRD65.HARGA_LISTRIK'}
POOL_DASAR_ID = {'listrik pabrik': 'L2.E3.POOL_LISTRIK_DASAR', 'air dan utilitas': 'L2.E3.POOL_AIR_DASAR',
                 'pemeliharaan mesin': 'L3.PRD65.PEML_TANGKI', 'pemeliharaan bangunan': 'L2.E3.POOL_PEML_BANG_DASAR',
                 'rumah tangga pabrik': 'L2.E3.POOL_RT_PABRIK_DASAR', 'mutu dan sanitasi': 'L3.PRD65.MUTU_PABRIK',
                 'asuransi pabrik': 'L2.E3.POOL_ASURANSI_PABRIK_DASAR'}
POOL_TARIF_ID = {'listrik pabrik': 'L2.E3.POOL_LISTRIK_TARIF', 'air dan utilitas': 'L2.E3.POOL_AIR_TARIF',
                 'pemeliharaan mesin': 'L2.E3.POOL_PEML_MESIN_TARIF'}
assert G[3:] == list(POOL_DASAR_ID)
CO = {t: {} for t in T}
wip_b = {p: o('L2.E3.SALDO_WIP', p=p) for p in P}
fgv_b = {p: o('L2.E3.SALDO_JADI', p=p) for p in P}
for t in T:
    I = IINF[t]; cap = CAP[t]; porsi_b = v('L3.PRD65.PORSI_BERSAMA_PABRIK', t)
    en = {}
    for p in P:
        d = {}
        for s in S:
            for j in J:
                q = v(EN_ID[j], t, p=p, s=s)
                if q: d[(s, j)] = PR[t][p]['uin'][s] * q * v(HEN_ID[j], t) * I * SK[t]['ENERGI']
        en[p] = dict(rinci=d, tot=sum(d.values(), F(0)))
    peny_pabrik = sum(FA[t][a]['peny'] for a in A if FA[t][a]['tuj'] == 'PABRIK') + (LS[t]['peny'] if SEWA_TUJ == 'PABRIK' else 0)
    pool = {G[0]: SD[t]['TIDAK_LANGSUNG']['tot'] * porsi_b, G[1]: SD[t]['STAF_PABRIK']['tot'] * porsi_b, G[2]: peny_pabrik * porsi_b}
    for g, id_ in POOL_DASAR_ID.items():
        pool[g] = v(id_, t) * I * (SK[t]['ENERGI'] if g == 'listrik pabrik' else 1)
    gerak = {g: v(id_, t) * cap['jm_tot'] * I * (SK[t]['ENERGI'] if g == 'listrik pabrik' else 1) for g, id_ in POOL_TARIF_ID.items()}
    gerak_tot = sum(gerak.values())
    ovh_gerak = {p: gerak_tot * cap['jm_p'][p] / cap['jm_tot'] for p in P}
    basis = {}
    for g in G:
        if g in (G[0], G[1], 'rumah tangga pabrik'): basis[g] = cap['jo_p']
        elif g == 'pemeliharaan bangunan': basis[g] = {p: v('L2.E3.LUAS_PRODUK', t, p=p) for p in P}
        elif g == 'mutu dan sanitasi': basis[g] = {p: PR[t][p]['prod'] for p in P}
        else: basis[g] = cap['jm_p']
    var = {g: pool[g] * v('L2.E3.POOL_VAR_PCT', t, g=g) for g in G}
    tet = {g: pool[g] - var[g] for g in G}
    serap = {g: tet[g] * cap['fs'] for g in G}
    idle = sum(tet[g] - serap[g] for g in G)
    alok = {p: {g: (var[g] + serap[g]) * basis[g][p] / sum(basis[g].values()) for g in G} for p in P}
    Lg = SD[t]['LANGSUNG']
    upah = {p: Lg['tot'] * porsi_b * cap['jo_p'][p] / cap['jo_tot'] for p in P}
    for p in P:
        bahan_m = {m: USE[t][(p, m)] * BH[t][m]['avg'] for m in M}
        bahan = sum(bahan_m.values())
        ovh_alok = sum(alok[p].values())
        ovh = ovh_alok + ovh_gerak[p]
        biaya = bahan + upah[p] + en[p]['tot'] + ovh - KREDIT[t][p]
        hari_wip = v('L3.PRD65.HARI_PROSES', t, p=p) + v('L3.PRD65.HARI_MATANG', t, p=p) + v('L3.PRD65.HARI_SIAP_BOTOL', t, p=p)
        wip1 = biaya * hari_wip / DAYS[t]
        sel = biaya + wip_b[p] - wip1
        r = PR[t][p]
        cpp = (fgv_b[p] + sel) / (r['awal'] + r['prod']) if r['awal'] + r['prod'] else F(0)
        hpp = r['jual'] * cpp; afk = r['hapus'] * cpp
        fg1 = fgv_b[p] + sel - hpp - afk
        CO[t][p] = dict(bahan=bahan, bahan_m=bahan_m, upah=upah[p], en=en[p], ovh=ovh, ovh_alok=ovh_alok, ovh_gerak=ovh_gerak[p],
                        alok=alok[p], kredit=KREDIT[t][p], biaya=biaya, hari_wip=hari_wip, wip0=wip_b[p], wip1=wip1,
                        sel=sel, fg0=fgv_b[p], cpp=cpp, hpp=hpp, afk=afk, fg1=fg1)
        wip_b[p] = wip1; fgv_b[p] = fg1
    CO[t]['_'] = dict(pool=pool, gerak=gerak, gerak_tot=gerak_tot, var=var, tet=tet, serap=serap, idle=idle, basis=basis,
                      peny_pabrik=peny_pabrik)

# ------------------------------------------------------------------ pita, cukai melekat, utang cukai, NRV (K-18..K-19)
def pita_pakai(t, p):
    return PR[t][p]['prod'] * (1 + v('L3.PRD65.PITA_RUSAK', t, p=p)) * (1 - PORSI_KELUAR[p])
CK = {t: {} for t in T}
for p in P:
    ps, pv_ = o('L2.E3.PITA_STOK_UNIT', p=p), o('L2.E3.PITA_SALDO', p=p)
    cj = o('L2.E3.CUKAI_JADI_SALDO', p=p); cad = o('L2.E3.CAD_NRV', p=p)
    for i, t in enumerate(T):
        r = PR[t][p]
        pakai = pita_pakai(t, p); pakai_n = pita_pakai(nxt_t(i), p)
        target = pakai_n * v('L3.PRD65.HARI_PITA', t, p=p) / DAYS[t]
        tebus = max(F(0), pakai + target - ps)
        tebus_rp = tebus * TARIF[p]
        pavg = (pv_ + tebus_rp) / (ps + tebus) if ps + tebus else F(0)
        pakai_rp = pakai * pavg
        ps1, pv1 = ps + tebus - pakai, pv_ + tebus_rp - pakai_rp
        # cukai melekat (K-18a)
        cavg = (cj + pakai_rp) / (r['awal'] + r['prod']) if r['awal'] + r['prod'] else F(0)
        b_jual = r['jual'] * cavg
        b_keluar = r['jual'] * PORSI_KELUAR[p] * TARIF[p]
        refund = v('L3.PRD65.REFUND_PCT', t, p=p)
        hapus_ck = r['hapus'] * cavg
        b_hapus = hapus_ck * (1 - refund)
        cj1 = cj + pakai_rp - b_jual - hapus_ck
        # utang cukai (K-18b)
        timbul = (tebus + r['jual'] * PORSI_KELUAR[p]) * TARIF[p]
        utang = timbul * v('L3.PRD65.TUNDA_PCT', t, p=p) * v('L3.PRD65.HARI_TUNDA', t, p=p) / DAYS[t]
        # NRV (K-19)
        nrv_u = v('L3.PRD65.NRV_BOTOL', t, p=p)
        cpp = CO[t][p]['cpp']
        cad1 = r['akhir'] * max(F(0), cpp + cavg - nrv_u) if nrv_u else F(0)
        CK[t][p] = dict(ps=ps, pv=pv_, pakai=pakai, pakai_n=pakai_n, target=target, tebus=tebus, tebus_rp=tebus_rp, pavg=pavg,
                        pakai_rp=pakai_rp, ps1=ps1, pv1=pv1, cj=cj, cavg=cavg, b_jual=b_jual, b_keluar=b_keluar, refund=refund,
                        hapus_ck=hapus_ck, b_hapus=b_hapus, refund_rp=hapus_ck - b_hapus, cj1=cj1, timbul=timbul, utang=utang,
                        utang0=o('L2.E3.UTANG_CUKAI', p=p) if i == 0 else None, nrv_u=nrv_u, cad0=cad, cad1=cad1, b_nrv=cad1 - cad)
        ps, pv_, cj, cad = ps1, pv1, cj1, cad1
for i, t in enumerate(T):
    for p in P:
        CK[t][p]['utang0'] = o('L2.E3.UTANG_CUKAI', p=p) if i == 0 else CK[T[i - 1]][p]['utang']
JAMINAN_PCT = v('L3.PRD65.JAMINAN_PCT')
JAM_CUKAI = {t: sum(CK[t][p]['utang'] for p in P) * JAMINAN_PCT / 12 for t in T}

# ------------------------------------------------------------------ kemasan beredar (K-19a)
KM = {t: {} for t in T}
for q in Q:
    pasar, milik, saldo, jam = o('L2.E3.KEM_PASAR', q=q), o('L2.E3.KEM_MILIK', q=q), o('L2.E3.SALDO_KEMASAN', q=q), o('L2.E3.SALDO_JAMINAN', q=q)
    for t in T:
        keluar = sum(JUAL[t].values()) * v('L3.PRD65.KEMASAN_PER_BOTOL', t, q=q)
        kembali = pasar * v('L3.PRD65.KEMBALI_PCT', t, q=q)
        hilang = pasar * v('L3.PRD65.HILANG_PCT', t, q=q)
        beli = v('L3.PRD65.BELI_KEMASAN', t, q=q)
        harga = v('L3.PRD65.HARGA_KEMASAN_BEREDAR', t, q=q)
        put = v('L3.PRD65.PUTARAN', t, q=q)
        unit_j = v('L3.PRD65.JAMINAN_UNIT', t, q=q)
        beli_rp = beli * harga
        peny = keluar * harga / put if put else F(0)
        nbu = (saldo + beli_rp - peny) / (milik + beli) if (harga and milik + beli) else F(0)
        hapus = hilang * nbu
        saldo1 = saldo + beli_rp - peny - hapus
        jam1 = jam + (keluar - kembali - hilang) * unit_j
        hangus = hilang * unit_j
        KM[t][q] = dict(pasar=pasar, milik=milik, saldo=saldo, jam=jam, keluar=keluar, kembali=kembali, hilang=hilang, beli=beli,
                        harga=harga, put=put, unit_j=unit_j, beli_rp=beli_rp, peny=peny, nbu=nbu, hapus=hapus, saldo1=saldo1,
                        jam1=jam1, hangus=hangus, pasar1=pasar + keluar - kembali - hilang, milik1=milik + beli - hilang)
        pasar, milik, saldo, jam = KM[t][q]['pasar1'], KM[t][q]['milik1'], saldo1, jam1

# ------------------------------------------------------------------ penjualan, beban, pajak, kas
R = {}
GA_ID = ['L1.10.SEWA_KANTOR_DASAR', 'L1.10.UTIL_KANTOR_DASAR', 'L1.10.KOMUNIKASI_DASAR', 'L1.10.ATK_DASAR', 'L1.10.PERJALANAN_DASAR',
         'L1.10.PROFESIONAL_DASAR', 'L1.10.IZIN_DASAR', 'L1.10.ASURANSI_DASAR', 'L1.10.TI_DASAR', 'L1.10.PEML_KANTOR_DASAR',
         'L1.10.REPRESENTASI_DASAR', 'L1.10.SUMBANGAN_DASAR', 'L1.10.BANK_DASAR', 'L1.10.LAIN_UMUM_DASAR']
st = dict(kas=o('L1.15.KAS'), piut={c: o('L1.14.PIUTANG', c=c) for c in C}, ckpn={c: o('L1.14.CKPN_SALDO', c=c) for c in C},
          akr=o('L1.12.AKRUAL'), ub=o('L1.14.UTANG_BAHAN'), ul=o('L1.14.UTANG_LAIN'), imb=o('L1.9.LIAB_IMBALAN'), ppn=o('L1.13.SALDO_PPN'),
          pph=o('L1.13.UTANG_PPH'), ki=o('L1.12.PINJAMAN', f=KI), rk=o('L1.12.PINJAMAN', f=RK), modal=o('L1.13.MODAL'),
          sl=o('L1.13.SALDO_LABA'), oci=o('L1.13.AKUM_OCI'), prov=o('L1.12.PROVISI'), ptg=o('L1.13.PAJAK_TANGGUHAN_SALDO'),
          ug={k: o('L1.9.UTANG_GAJI', k=k) for k in K}, ubp={k: o('L1.9.UTANG_BPJS', k=k) for k in K},
          lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0))

# neraca pembuka dari saldo_awal.csv
def bs_open():
    piut = sum(st['piut'].values()); ck = sum(st['ckpn'].values())
    pers = (sum(o('L2.E3.SALDO_BAHAN', m=m) for m in M) + sum(o('L2.E3.SALDO_WIP', p=p) + o('L2.E3.SALDO_JADI', p=p) +
            o('L2.E3.CUKAI_JADI_SALDO', p=p) + o('L2.E3.PITA_SALDO', p=p) - o('L2.E3.CAD_NRV', p=p) for p in P)
            + sum(o('L2.E3.SALDO_IKUTAN', b=b) for b in B))
    mka = piut - ck + pers + st_prepaid0 + o('L1.14.UM_PEMASOK')
    mkl = (st['ub'] + st['ul'] + st['akr'] + sum(o('L1.9.UTANG_THR', k=k) + o('L1.9.UTANG_GAJI', k=k) + o('L1.9.UTANG_BPJS', k=k) +
           o('L1.9.UTANG_BONUS', k=k) for k in K) + st['imb'] + st['pph'] + st['ppn'] + st['prov']
           + sum(o('L2.E3.UTANG_CUKAI', p=p) for p in P) + sum(o('L2.E3.SALDO_JAMINAN', q=q) for q in Q))
    fa = sum(o('L1.11.HARGA', a=a) - o('L1.11.AKUM', a=a) + o('L1.11.ADP', a=a) for a in A)
    kem = sum(o('L2.E3.SALDO_KEMASAN', q=q) for q in Q)
    aset = st['kas'] + mka + fa + kem + o('L1.12.ROU', l=SEWA) + st['ptg']
    liab = mkl + st['ki'] + st['rk'] + o('L1.12.LIAB_SEWA', l=SEWA)
    return dict(mka=mka, mkl=mkl, aset=aset, liab=liab, pers=pers, fa=fa, kem=kem, ek=st['modal'] + st['sl'] + st['oci'])
st_prepaid0 = o('L1.12.PREPAID_SALDO')
OPEN = bs_open()
prev = dict(mka=OPEN['mka'], mkl=OPEN['mkl'])

for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]
    rev = REV[t]
    neto_c = {c: sum(rev[(p, c)]['neto'] for p in P) for c in C}
    pd_ik = sum(IK[t][b]['pdpt'] for b in B)
    pend = sum(neto_c.values()) + pd_ik
    # beban pokok (K-37)
    hpp_p = sum(CO[t][p]['hpp'] for p in P); afk = sum(CO[t][p]['afk'] for p in P); idle = CO[t]['_']['idle']
    hpp_ik = sum(IK[t][b]['hpp'] for b in B)
    ck_jual = sum(CK[t][p]['b_jual'] for p in P); ck_keluar = sum(CK[t][p]['b_keluar'] for p in P)
    ck_hapus = sum(CK[t][p]['b_hapus'] for p in P); ck_tot = ck_jual + ck_keluar + ck_hapus
    b_nrv = sum(CK[t][p]['b_nrv'] for p in P)
    kem_peny = sum(KM[t][q]['peny'] for q in Q); kem_hapus = sum(KM[t][q]['hapus'] for q in Q)
    hpp = hpp_p + idle + afk + hpp_ik + ck_tot + b_nrv + kem_peny + kem_hapus
    # beban penjualan (K-40..K-44)
    vol_c = {c: sum(rev[(p, c)]['v'] for p in P) for c in C}
    kirim = sum(vol_c[c] * v('L1.8.KIRIM_UNIT', t, c=c) for c in C)
    komisi = sum(neto_c[c] * v('L1.8.KOMISI_PCT', t, c=c) for c in C)
    promosi = v('L1.8.PROMOSI_DASAR', t) * I
    listing = sum(v('L1.8.LISTING', t, c=c) for c in C)
    olah_ik = sum(IK[t][b]['olah'] for b in B)
    piut = {c: neto_c[c] * (1 + v('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN) * v('L1.14.DSO', t, c=c) / D for c in C}
    ckpn = {c: piut[c] * v('L1.14.CKPN_PCT', t, c=c) for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = sum(FA[t][a]['peny'] for a in A if FA[t][a]['tuj'] == 'JUAL') + (LS[t]['peny'] if SEWA_TUJ == 'JUAL' else 0)
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + olah_ik
    # beban umum (K-45)
    ga = {id_: v(id_, t, d=DEPT) * I for id_ in GA_ID}
    ga_tot = sum(ga.values())
    peny_umum = sum(FA[t][a]['peny'] for a in A if FA[t][a]['tuj'] == 'UMUM') + (LS[t]['peny'] if SEWA_TUJ == 'UMUM' else 0)
    imbal = v('L1.9.IMBALAN_KERJA', t)
    jasa = v('L1.18.BIAYA_BERSAMA', t) * v('L1.18.PORSI_ENTITAS', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + imbal + PP[t]['amort'] + jasa
    # lain-lain, keuangan (K-100)
    laba_lepas = sum(FA[t][a]['laba'] for a in A)
    hangus = sum(KM[t][q]['hangus'] for q in Q)
    prov_beban = v('L1.12.PROVISI_BEBAN', t)
    lain_in = v('L1.15.LAIN_LAIN', t)
    lain = laba_lepas + lain_in + hangus - prov_beban
    ebit = pend - hpp - bj - bu + lain
    peny_fa = sum(FA[t][a]['peny'] for a in A)
    peny_tot = peny_fa + LS[t]['peny'] + kem_peny + kem_hapus
    bunga_ki = st['ki'] * v('L1.12.BUNGA_PCT', t, f=KI) / 12
    bunga_rk = st['rk'] * v('L1.12.BUNGA_PCT', t, f=RK) / 12
    pdpt_bunga = v('L1.15.PDPT_BUNGA', t)
    keu = bunga_ki + bunga_rk + LS[t]['bunga'] + JAM_CUKAI[t] - pdpt_bunga
    lsp = ebit - keu
    # PPh (K-83)
    kor = v('L1.13.KOREKSI', t)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += kor
    pkp = st['lsp_ytd'] + st['kor_ytd'] - v('L1.13.RUGI_FISKAL_AWAL', t)
    pph_ytd = max(F(0), pkp) * TPPH
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    ptg1 = v('L1.13.PAJAK_TANGGUHAN_SALDO', t)
    b_ptg = st['ptg'] - ptg1
    lb = lsp - pph - b_ptg
    oci = -v('L1.9.UKUR_ULANG', t)
    # PPN (K-80..K-82)
    ppn_k = sum(neto_c[c] * v('L1.13.PORSI_KENA_PPN', t, c=c) for c in C) * TPPN + pd_ik * TPPN
    beli_b = sum(BH[t][m]['beli_rp'] for m in M)
    pool_tunai = sum(CO[t]['_']['pool'][g] for g in POOL_DASAR_ID) + CO[t]['_']['gerak_tot']
    energi = sum(CO[t][p]['en']['tot'] for p in P)
    dasar_lain = ga_tot + pool_tunai + energi + kirim + promosi + listing + olah_ik
    capex = sum(FA[t][a]['capex'] for a in A)
    kem_beli = sum(KM[t][q]['beli_rp'] for q in Q)
    ppn_m = (beli_b + dasar_lain + capex + kem_beli) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph25 = v('L1.13.PPH25', t); pph29 = v('L1.13.BAYAR_PPH29', t)
    pph_akhir = st['pph'] + pph - pph25 - pph29
    # modal kerja (K-90..K-96)
    ub = beli_b * (1 + TPPN * PMASUK) * v('L1.14.DPO_BAHAN', t) / D
    ul = dasar_lain * (1 + TPPN * PMASUK) * v('L1.14.DPO_LAIN', t) / D
    akr = (ga_tot + pool_tunai + energi) * v('L1.12.HARI_AKRUAL', t) / D
    pesangon = v('L1.9.BAYAR_PESANGON', t)
    imb = st['imb'] + imbal - pesangon + v('L1.9.UKUR_ULANG', t)
    prov = st['prov'] + prov_beban - v('L1.12.PROVISI_PAKAI', t)
    um_pel = sum(v('L1.14.UM_PELANGGAN', t, c=c) for c in C); um_pem = v('L1.14.UM_PEMASOK', t)
    pers_b = sum(BH[t][m]['ev'] for m in M); pers_w = sum(CO[t][p]['wip1'] for p in P); pers_fg = sum(CO[t][p]['fg1'] for p in P)
    pers_cj = sum(CK[t][p]['cj1'] for p in P); pers_pita = sum(CK[t][p]['pv1'] for p in P); cad = sum(CK[t][p]['cad1'] for p in P)
    pers_i = sum(IK[t][b]['ev'] for b in B)
    pers = pers_b + pers_w + pers_fg + pers_i + pers_pita + pers_cj - cad
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    u_cukai = sum(CK[t][p]['utang'] for p in P); jam_kem = sum(KM[t][q]['jam1'] for q in Q)
    mka = sum(piut.values()) - sum(ckpn.values()) + pers + um_pem + PP[t]['akhir']
    mkl = ub + ul + um_pel + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + prov + u_cukai + jam_kem
    # arus kas (K-103)
    op = lb + peny_tot + b_ptg - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl']) - v('L1.9.UKUR_ULANG', t)
    hasil = sum(FA[t][a]['hasil'] for a in A)
    inv = hasil - capex - kem_beli
    cair = v('L1.12.CAIR', t, f=KI); angs = v('L1.12.ANGSURAN', t, f=KI)
    setor_modal = v('L1.13.SETOR_MODAL', t); dividen = v('L1.13.DIVIDEN', t)
    fin0 = cair - angs - LS[t]['pokok'] + setor_modal - dividen
    kas_pre = st['kas'] + op + inv + fin0
    kas_min = v('L1.12.KAS_MIN', t); plafon = v('L1.12.PLAFON', t, f=RK)
    if kas_pre < kas_min:
        rv = min(kas_min - kas_pre, plafon - st['rk'])
    else:
        rv = -min(kas_pre - kas_min, st['rk'])
    fin = fin0 + rv
    kas = kas_pre + rv
    # kas metode langsung (pemeriksaan independen)
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['harian'] - (SD[t][k]['ug'] - st['ug'][k]) +
                  SD[t][k]['bpjs'] - (SD[t][k]['ub'] - st['ubp'][k]) + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    cukai_bayar = sum(CK[t][p]['timbul'] - (CK[t][p]['utang'] - CK[t][p]['utang0']) for p in P)
    refund_kas = sum(CK[t][p]['refund_rp'] for p in P)
    jam_neto = sum((KM[t][q]['keluar'] - KM[t][q]['kembali']) * KM[t][q]['unit_j'] for q in Q)
    masuk = (sum(neto_c[c] * (1 + v('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN) for c in C) - (sum(piut.values()) - sum(st['piut'].values()))
             + pd_ik * (1 + TPPN) + hasil + pdpt_bunga + lain_in + max(F(0), rv) + refund_kas + jam_neto + cair + setor_modal)
    keluar = (beli_b * (1 + TPPN * PMASUK) - (ub - st['ub']) + dasar_lain * (1 + TPPN * PMASUK) - (ul - st['ul']) - (akr - st['akr'])
              + komisi + sdm_kas + pesangon + PP[t]['bayar'] + (capex + kem_beli) * (1 + TPPN * PMASUK) + LS[t]['bayar']
              + bunga_ki + bunga_rk + JAM_CUKAI[t] + angs + setor + pph25 + pph29 + dividen + max(F(0), -rv) + cukai_bayar + jasa)
    kas_langsung = st['kas'] + masuk - keluar
    # neraca (K-102)
    fa_h = sum(FA[t][a]['h'] for a in A); fa_ak = sum(FA[t][a]['ak'] for a in A); adp = sum(FA[t][a]['adp'] for a in A)
    kem = sum(KM[t][q]['saldo1'] for q in Q)
    ki = st['ki'] + cair - angs; rk = st['rk'] + rv
    sl = st['sl'] + lb - dividen
    akum_oci = st['oci'] + oci
    modal = st['modal'] + setor_modal
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + kem + ptg1
    liab = mkl + ki + rk + LS[t]['liab']
    ek = modal + sl + akum_oci
    R[t] = dict(rev=rev, neto_c=neto_c, pd_ik=pd_ik, pend=pend, hpp_p=hpp_p, idle=idle, afk=afk, hpp_ik=hpp_ik, ck_jual=ck_jual,
                ck_keluar=ck_keluar, ck_hapus=ck_hapus, ck_tot=ck_tot, b_nrv=b_nrv, kem_peny=kem_peny, kem_hapus=kem_hapus, hpp=hpp,
                vol_c=vol_c, kirim=kirim, komisi=komisi, promosi=promosi, listing=listing, olah_ik=olah_ik, piut=piut,
                ckpn=ckpn, ckpn0=sum(st['ckpn'].values()), piut0=sum(st['piut'].values()), bck=bck, peny_jual=peny_jual,
                bj=bj, ga=ga, ga_tot=ga_tot, peny_umum=peny_umum, imbal=imbal, jasa=jasa, bu=bu, laba_lepas=laba_lepas, hangus=hangus,
                lain_in=lain_in, prov_beban=prov_beban, lain=lain, ebit=ebit, peny_fa=peny_fa, peny_tot=peny_tot,
                ebitda=ebit + peny_tot, bunga_ki=bunga_ki, bunga_rk=bunga_rk, jam_cukai=JAM_CUKAI[t], pdpt_bunga=pdpt_bunga,
                keu=keu, lsp=lsp, kor=kor, pkp=pkp, pph_ytd=pph_ytd, pph=pph, b_ptg=b_ptg, ptg=ptg1, lb=lb, oci=oci,
                ppn_k=ppn_k, beli_b=beli_b, pool_tunai=pool_tunai, energi=energi, dasar_lain=dasar_lain, capex=capex,
                kem_beli=kem_beli, ppn_m=ppn_m, setor=setor, ppn_awal=st['ppn'], ppn_akhir=ppn_akhir, pph25=pph25, pph29=pph29,
                pph_awal=st['pph'], pph_akhir=pph_akhir, ub=ub, ul=ul, akr=akr, imb=imb, prov=prov, um_pel=um_pel, um_pem=um_pem,
                pers_b=pers_b, pers_w=pers_w, pers_fg=pers_fg, pers_cj=pers_cj, pers_pita=pers_pita, cad=cad, pers_i=pers_i,
                pers=pers, thr=thr, bon=bon, ug=ug, ubp=ubp, u_cukai=u_cukai, jam_kem=jam_kem, mka=mka, mkl=mkl,
                mka0=prev['mka'], mkl0=prev['mkl'], op=op, hasil=hasil, inv=inv, cair=cair, angs=angs, dividen=dividen,
                setor_modal=setor_modal, fin0=fin0, kas_pre=kas_pre, rv=rv, fin=fin, kas0=st['kas'], kas=kas,
                kas_langsung=kas_langsung, masuk=masuk, keluar=keluar, fa_h=fa_h, fa_ak=fa_ak, adp=adp, kem=kem, ki=ki, rk=rk,
                sl=sl, sl0=st['sl'], modal=modal, akum_oci=akum_oci, aset=aset, liab=liab, ek=ek, rou=LS[t]['rou'],
                liab_sewa=LS[t]['liab'], prepaid=PP[t]['akhir'], ki0=st['ki'], rk0=st['rk'], sdm_kas=sdm_kas, imb0=st['imb'],
                cukai_bayar=cukai_bayar, refund_kas=refund_kas, jam_neto=jam_neto, pesangon=pesangon)
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, ki=ki, rk=rk, sl=sl,
              oci=akum_oci, prov=prov, ptg=ptg1, modal=modal,
              ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K})
    prev = dict(mka=mka, mkl=mkl)

# ------------------------------------------------------------------ pemeriksaan sendiri
def periksa():
    out = [('2026-12', 'neraca pembuka aset - liab - ekuitas', OPEN['aset'] - OPEN['liab'] - OPEN['ek']),
           ('2026-12', 'tb_awal jumlah', sum(TB0.values()))]
    for t in T:
        x = R[t]
        out.append((t, 'aset - liab - ekuitas', x['aset'] - x['liab'] - x['ek']))
        out.append((t, 'kas tidak langsung - kas langsung', x['kas'] - x['kas_langsung']))
        out.append((t, 'kas awal + arus kas bersih - kas akhir', x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']))
        for p in P:
            r = PR[t][p]
            out.append((t, f'mutasi barang jadi unit {p}', r['awal'] + r['prod'] - r['jual'] - r['hapus'] - r['akhir']))
            c = CO[t][p]
            out.append((t, f'mutasi barang jadi Rp {p}', c['fg0'] + c['sel'] - c['hpp'] - c['afk'] - c['fg1']))
            k = CK[t][p]
            out.append((t, f'mutasi pita Rp {p}', k['pv'] + k['tebus_rp'] - k['pakai_rp'] - k['pv1']))
            out.append((t, f'mutasi cukai melekat {p}', k['cj'] + k['pakai_rp'] - k['b_jual'] - k['hapus_ck'] - k['cj1']))
            for s in S:
                ikk = sum(IK[t][b]['per_p'][p] for b in B) if s == FERM else 0
                susut = r['uin'][s] - r['uout'][s] - ikk
                assert susut >= 0, (t, p, s)
        for m in M:
            h = BH[t][m]
            out.append((t, f'mutasi bahan {m}', h['sv'] + h['beli_rp'] - h['use_rp'] - h['ev']))
            out.append((t, f'pakai bahan per produk {m}', h['use'] - sum(USE[t][(p, m)] for p in P)))
        for q in Q:
            km = KM[t][q]
            out.append((t, f'mutasi kemasan {q}', km['saldo'] + km['beli_rp'] - km['peny'] - km['hapus'] - km['saldo1']))
        out.append((t, 'kredit ikutan - nilai masuk persediaan ikutan', sum(KREDIT[t].values()) - sum(IK[t][b]['masuk'] for b in B)))
        c_ = CO[t]['_']
        out.append((t, 'pool dasar - (alokasi + menganggur)', sum(c_['pool'].values()) - sum(CO[t][p]['ovh_alok'] for p in P) - c_['idle']))
        out.append((t, 'gerak - alokasi gerak', c_['gerak_tot'] - sum(CO[t][p]['ovh_gerak'] for p in P)))
        out.append((t, 'SDM langsung - upah produk', SD[t]['LANGSUNG']['tot'] - sum(CO[t][p]['upah'] for p in P)))
    return out

if __name__ == '__main__':
    print('aset awal', float(OPEN['aset']), 'liab', float(OPEN['liab']), 'ek', float(OPEN['ek']))
    for t in T:
        x = R[t]; cap = CAP[t]
        print('==', t)
        print(' prod', {p[:6]: round(float(PR[t][p]['prod']), 2) for p in P}, 'akhir', {p[:6]: round(float(PR[t][p]['akhir']), 2) for p in P})
        print(' util', {s[:6]: round(float(cap['util'][s]), 4) for s in S}, 'fs', round(float(cap['fs']), 6))
        print(' cpp', {p[:6]: round(float(CO[t][p]['cpp']), 2) for p in P}, 'cavg', {p[:6]: round(float(CK[t][p]['cavg']), 2) for p in P},
              'cad', {p[:6]: round(float(CK[t][p]['cad1'])) for p in P})
        print(' pend', rnd(x['pend']), 'hpp', rnd(x['hpp']), 'idle', rnd(x['idle']), 'bj', rnd(x['bj']), 'bu', rnd(x['bu']),
              'ebit', rnd(x['ebit']), 'lb', rnd(x['lb']))
        print(' kas', rnd(x['kas']), 'op', rnd(x['op']), 'rv', rnd(x['rv']), 'rk', rnd(x['rk']), 'ppn', rnd(x['ppn_akhir']),
              'pph', rnd(x['pph_akhir']), 'ucukai', rnd(x['u_cukai']))
    bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
    print('periksa: selisih tidak nol =', bad)
    unused = [k for k in ISI if k not in USED]
    print('isian tidak terpakai:', sorted((k[0], tuple(sorted(k[1]))) for k in unused))
