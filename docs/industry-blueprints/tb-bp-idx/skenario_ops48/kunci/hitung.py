# Hitung tangan KUNCI OPS-48 dari KEBIJAKAN.md OPS-48 + masukan/ apa adanya. Presisi penuh (Fraction).
# Tidak membaca registry, mesin, atau skrip penulis masukan. Lapis umum mengikuti pola skenario_ops40/hitung.py
# sesudah tiap butir K dibaca ulang; bagian B-E ditulis baru. Sisi input dibaca dari CSV, tanpa angka tertanam.
import csv
from fractions import Fraction as F

OUT = '/home/claude/backtest/OPS-48'
def rd(f): return list(csv.DictReader(open(OUT + '/' + f, encoding='utf-8', newline='')))

PER = rd('masukan/periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ANG = {}
for r in rd('masukan/anggota.csv'): ANG.setdefault(r['dimensi'], []).append(r['anggota'])
TP, C, Q, M, J, G, K, A, LS_, FAS, DEP = (ANG[x] for x in ['t', 'c', 'q', 'm', 'j', 'g', 'k', 'a', 'l', 'f', 'd'])
KM, RP = TP                     # kamar hotel, ruang pertemuan
RS, BQ, MB = Q                  # restoran, banquet, minibar dan laundry
AM, FB, SC = M                  # amenities, bahan makanan dan minuman, suku cadang
ISI = {(r['id'], r['indeks'], r['periode']): r['nilai'] for r in rd('masukan/isian.csv')}
DIPAKAI = set()
def raw(id_, idx='', t=None):
    for p in (t, '*'):          # isian berperiode menimpa '*' (K-04)
        if (id_, idx, p) in ISI:
            DIPAKAI.add((id_, idx, p)); return ISI[(id_, idx, p)]
    return None
def x_(id_, t, /, **kw):
    v = raw(id_, '|'.join(f'{a}={b}' for a, b in kw.items()), t)
    return F(0) if v is None else F(v)
def teks(id_, /, **kw):
    return raw(id_, '|'.join(f'{a}={b}' for a, b in kw.items()), None)
SAW = {(r['id'], r['indeks']): F(r['nilai']) for r in rd('masukan/saldo_awal.csv')}
def s0(id_, /, **kw): return SAW.get((id_, '|'.join(f'{a}={b}' for a, b in kw.items())), F(0))
def mi(ym): y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
def rnd(x):
    x = F(x); n = (abs(x) + F(1, 2)).__floor__()
    return int(n) if x >= 0 else -int(n)
S = sum

# ---- skenario dan indeks (K-07, K-08)
IINF, IUPAH, SK = {}, {}, {}
a = b = F(1)
for t in T:
    a *= 1 + x_('L1.1.INFLASI', t); b *= 1 + x_('L1.1.NAIK_UPAH', t); IINF[t], IUPAH[t] = a, b
    SK[t] = {n: 1 + x_('L1.17.SKEN_' + n, t) for n in ['VOL', 'HARGA', 'BAHAN', 'ENERGI', 'UPAH']}

# ---- C. kapasitas, terjual, layanan, jam (K-20..K-23a, K-31)
V = {}
for t in T:
    D = DAYS[t]; d = {}
    d['ooo'] = {p: x_('L3.OPS48.HARI_OOO', t, t=p) for p in TP}
    d['fisik'] = {p: x_('L3.OPS48.KAMAR_FISIK', t, t=p) for p in TP}
    d['tutup'] = {p: d['ooo'][p] / D for p in TP}
    d['sedia'] = {p: d['fisik'][p] - d['tutup'][p] for p in TP}
    d['hjual'] = {p: D - x_('L2.E5.HARI_TUTUP', t, t=p) for p in TP}
    d['put'] = {p: x_('L3.OPS48.PUTARAN_JUAL', t, t=p) for p in TP}
    d['kap'] = {p: d['sedia'][p] * d['hjual'][p] * d['put'][p] for p in TP}
    d['luas'] = {p: d['sedia'][p] * x_('L2.E5.LUAS_UNIT', t, t=p) for p in TP}
    d['minta'] = {(p, c): x_('L3.OPS48.MALAM_DIMINTA', t, t=p, c=c) * SK[t]['VOL'] for p in TP for c in C}
    d['minta_t'] = {p: S(d['minta'][p, c] for c in C) for p in TP}
    d['jual'] = {(p, c): d['minta'][p, c] if d['minta_t'][p] <= d['kap'][p]
                 else d['minta'][p, c] * d['kap'][p] / d['minta_t'][p] for p in TP for c in C}
    d['tolak'] = {k: d['minta'][k] - d['jual'][k] for k in d['jual']}
    d['jt'] = {p: S(d['jual'][p, c] for c in C) for p in TP}
    d['jtot'] = S(d['jt'].values())
    d['okt'] = {p: d['jt'][p] / d['kap'][p] for p in TP}
    d['okup'] = d['jtot'] / S(d['kap'].values())
    d['onorm'] = x_('L2.E5.OKUPANSI_NORMAL', t)
    d['fs'] = min(F(1), d['okup'] / d['onorm'])
    d['ints'] = {RS: x_('L3.OPS48.COVER_PER_KAMAR', t), BQ: x_('L3.OPS48.PAX_PER_SESI', t), MB: x_('L3.OPS48.MINIBAR_PER_KAMAR', t)}
    d['vol'] = {(q, c): d['jual'][RP if q == BQ else KM, c] * d['ints'][q] for q in Q for c in C}
    d['vq'] = {q: S(d['vol'][q, c] for c in C) for q in Q}
    att = {p: x_('L3.OPS48.KAMAR_PER_ATTENDANT', t, t=p) for p in TP}
    d['jo_u'] = {p: x_('L3.OPS48.JAM_SHIFT', t) / att[p] if att[p] else F(0) for p in TP}
    d['ja_u'] = {p: x_('L2.E5.JAM_ALAT_UNIT', t, t=p) for p in TP}
    d['jo'] = {p: d['jt'][p] * d['jo_u'][p] for p in TP}
    d['ja'] = {p: d['jt'][p] * d['ja_u'][p] for p in TP}
    d['jo_tot'], d['ja_tot'] = S(d['jo'].values()), S(d['ja'].values())
    V[t] = d

# ---- D. bahan (K-24, K-26, K-27)
def pakai_bagian(t):
    v = V[t]
    return {(AM, KM): v['jt'][KM] * x_('L3.OPS48.AMENITI_KAMAR', t), (SC, KM): v['jt'][KM] * x_('L3.OPS48.SUKU_CADANG_KAMAR', t),
            (FB, RS): v['vq'][RS] * x_('L3.OPS48.RESEP_COVER', t), (FB, BQ): v['vq'][BQ] * x_('L3.OPS48.RESEP_PAX', t)}
PB = {t: pakai_bagian(t) for t in T}
def pakai(t, m): return S(v for (mm, _), v in PB[t].items() if mm == m)
HID = {AM: 'L3.OPS48.HARGA_AMENITI', FB: 'L3.OPS48.HARGA_BAHAN_FNB', SC: 'L3.OPS48.HARGA_SUKU_CADANG'}
BH = {t: {} for t in T}
for m in M:
    sq, sv = s0('L2.E5.STOK_UNIT', m=m), s0('L2.E5.SALDO_BAHAN', m=m)
    for i, t in enumerate(T):
        use, use_n = pakai(t, m), pakai(T[min(i + 1, len(T) - 1)], m)      # K-03
        dio = x_('L2.E5.DIO_BAHAN', t, m=m); target = use_n * dio / DAYS[t]
        beli = max(F(0), use + target - sq)
        h = (x_(HID[m], t) + x_('L2.E5.HARGA_USD', t, m=m) * x_('L1.1.KURS', t)) * SK[t]['BAHAN']
        rp = beli * h; avg = (sv + rp) / (sq + beli)
        BH[t][m] = dict(sq=sq, sv=sv, use=use, use_n=use_n, dio=dio, target=target, beli=beli, h=h, rp=rp, avg=avg,
                        urp=use * avg, eq=sq + beli - use, ev=sv + rp - use * avg)
        sq, sv = BH[t][m]['eq'], BH[t][m]['ev']

# ---- I. aset tetap (K-60..K-63)
FA = {t: {} for t in T}; TUJ = {a_: teks('L1.11.TUJUAN', a=a_) for a_ in A}
for a_ in A:
    hg, ak, adp = s0('L1.11.HARGA', a=a_), s0('L1.11.AKUM', a=a_), s0('L1.11.ADP', a=a_)
    assert hg == x_('L1.11.HARGA_AWAL', None, a=a_) and ak == x_('L1.11.AKUM_AWAL', None, a=a_)
    tgl, siap, lepas = teks('L1.11.TGL', a=a_), teks('L1.11.BULAN_SIAP', a=a_), teks('L1.11.BULAN_LEPAS', a=a_)
    umur, sisa = x_('L1.11.UMUR', None, a=a_), x_('L1.11.NILAI_SISA', None, a=a_)
    mulai = tgl or siap
    for t in T:
        d = dict(h0=hg, ak0=ak, adp0=adp, capex=x_('L1.11.CAPEX', t, a=a_), hasil=x_('L1.11.HASIL_JUAL', t, a=a_),
                 peny=F(0), laba=F(0), umur=umur, sisa=sisa)
        adp += d['capex']
        if siap == t: hg, adp = hg + adp, F(0)
        if lepas == t:
            d['laba'] = d['hasil'] - (hg - ak); hg = ak = F(0)
        elif hg > 0 and mi(mulai) <= mi(t) < mi(mulai) + umur:
            d['peny'] = (hg - sisa) / umur; ak += d['peny']
        d.update(h=hg, ak=ak, adp=adp); FA[t][a_] = d
def peny(t, u): return S(FA[t][a_]['peny'] for a_ in A if TUJ[a_] == u)

# ---- J. sewa, dibayar di muka (K-64, K-65)
LS = {}; l = LS_[0]; ls_l, ls_r = s0('L1.12.LIAB_SEWA', l=l), s0('L1.12.ROU', l=l)
mulai, masa = teks('L1.12.MULAI_SEWA', l=l), int(x_('L1.12.MASA_SEWA', None, l=l))
r = x_('L1.12.DISKONTO', None, l=l) / 12; byr0 = x_('L1.12.BAYAR_SEWA', mulai, l=l)
assert teks('L1.12.TUJUAN_SEWA', l=l) == 'PABRIK'
PV = S(byr0 / (1 + r) ** n for n in range(masa))        # anuitas di muka, pembayaran pertama tidak didiskonto
for t in T:
    d = dict(l0=ls_l, r0=ls_r, tambah=PV if t == mulai else F(0), bunga=ls_l * r, bayar=x_('L1.12.BAYAR_SEWA', t, l=l),
             peny=PV / masa if mi(mulai) <= mi(t) < mi(mulai) + masa else F(0))
    ls_l += d['tambah'] + d['bunga'] - d['bayar']; ls_r += d['tambah'] - d['peny']
    d.update(liab=ls_l, rou=ls_r, pokok=d['bayar'] - d['bunga']); LS[t] = d
PP = {}; pre0 = pre = s0('L1.12.PREPAID_SALDO'); mm_ = x_('L1.12.MASA_MANFAAT', None); sisa_m = x_('L1.12.SISA_MASA_AWAL', None) or mm_
for i, t in enumerate(T):
    am0 = pre0 / sisa_m if i < sisa_m else F(0)
    am1 = S(x_('L1.12.PREPAID_BAYAR', tj) / mm_ for tj in T if mi(tj) <= mi(t) < mi(tj) + mm_)
    by = x_('L1.12.PREPAID_BAYAR', t)
    PP[t] = dict(awal=pre, bayar=by, am0=am0, am1=am1, amort=am0 + am1, akhir=pre + by - am0 - am1); pre = PP[t]['akhir']

# ---- H. SDM (K-50..K-58)
BASIS = {p: teks('L2.E5.BASIS_UPAH', t=p) for p in TP}
PRG = ['KES', 'JHT', 'JKK', 'JKM', 'JP']
SD = {t: {} for t in T}
thr_s = {k: s0('L1.9.UTANG_THR', k=k) for k in K}; bon_s = {k: s0('L1.9.UTANG_BONUS', k=k) for k in K}
for t in T:
    nb = int(t[-2:])
    for k in K:
        hc = x_('L1.9.HC_DASAR', t, k=k) + x_('L1.9.HC_KHUSUS', t, k=k)
        ds = (x_('L1.9.GAJI_POKOK', t, k=k) + x_('L1.9.TUNJANGAN', t, k=k)) * IUPAH[t] * SK[t]['UPAH']
        gj = hc * ds * (1 + x_('L1.9.LEMBUR_PCT', t, k=k))
        har = F(0)
        if k == 'LANGSUNG':
            har = S(V[t]['jo'][p] for p in TP if BASIS[p] == 'JAM') * x_('L1.9.TARIF_JAM_HARIAN', t) * IUPAH[t] * SK[t]['UPAH']
        thr = hc * ds * x_('L1.9.FAKTOR_THR', t, k=k) / 12; bon = hc * ds * x_('L1.9.FAKTOR_BONUS', t, k=k) / 12
        bp = {}
        for g in PRG:
            bt = raw('L1.9.BATAS_' + g, '', t)
            bp[g] = hc * (ds if bt is None else min(ds, F(bt))) * x_('L1.9.TARIF_' + g, t)
        th0, bo0 = thr_s[k], bon_s[k]
        th_b = th0 + thr if nb == x_('L1.9.BULAN_THR', t) else F(0); bo_b = bo0 + bon if nb == x_('L1.9.BULAN_BONUS', t) else F(0)
        thr_s[k], bon_s[k] = th0 + thr - th_b, bo0 + bon - bo_b
        ib = S(bp.values())
        SD[t][k] = dict(hc=hc, ds=ds, gj=gj, har=har, thr=thr, bon=bon, bp=bp, ib=ib, tot=gj + har + thr + bon + ib,
                        ug=(gj + har) * x_('L1.9.HARI_BAYAR_GAJI', t) / DAYS[t], ub=ib * x_('L1.9.HARI_BAYAR_BPJS', t) / DAYS[t],
                        th0=th0, th_b=th_b, th1=thr_s[k], bo0=bo0, bo_b=bo_b, bo1=bon_s[k])

# ---- D/E. energi, pool, beban pokok (K-28..K-38)
PID = dict(zip(G[3:], ['LISTRIK', 'AIR', 'PEML_ALAT', 'PEML_BANG', 'KEBERSIHAN', 'MUTU', 'ASURANSI']))
BAS = dict(zip(G, ['jo', 'jo', 'ja', 'ja', 'jt', 'ja', 'luas', 'luas', 'jt', 'ja']))
CO = {}
for t in T:
    v, I, sb = V[t], IINF[t], x_('L2.E5.PORSI_BERSAMA', t)
    hj = {'listrik': x_('L3.OPS48.HARGA_LISTRIK', t), 'air': x_('L3.OPS48.HARGA_AIR', t), 'gas': x_('L3.OPS48.HARGA_GAS', t)}
    pk = {'listrik': x_('L3.OPS48.LISTRIK_KAMAR', t), 'air': x_('L3.OPS48.AIR_KAMAR', t), 'gas': x_('L3.OPS48.GAS_KAMAR', t)}
    eu = S(pk[j] * hj[j] for j in J)
    en_t = {KM: v['jt'][KM] * eu * I * SK[t]['ENERGI'], RP: F(0)}
    gq = {q: x_('L2.E5.ENERGI_UNIT_Q', t, q=q, j='gas') for q in Q}
    en_q = {q: v['vq'][q] * S(x_('L2.E5.ENERGI_UNIT_Q', t, q=q, j=j) * hj[j] for j in J) * I * SK[t]['ENERGI'] for q in Q}
    bt = {p: S(PB[t].get((m, p), F(0)) * BH[t][m]['avg'] for m in M) for p in TP}
    bq = {q: S(PB[t].get((m, q), F(0)) * BH[t][m]['avg'] for m in M) for q in Q}
    pool = {G[0]: SD[t]['TIDAK_LANGSUNG']['tot'] * sb, G[1]: SD[t]['STAF_PABRIK']['tot'] * sb,
            G[2]: (peny(t, 'PABRIK') + LS[t]['peny']) * sb}
    for g in G[3:]: pool[g] = x_(f'L2.E5.POOL_{PID[g]}_DASAR', t) * I * (SK[t]['ENERGI'] if g == G[3] else 1)
    bs = {n: v[n] for n in ['jo', 'ja', 'jt', 'luas']}
    trf = {g: x_(f'L2.E5.POOL_{PID[g]}_TARIF', t) for g in G[3:6]}
    grk = {g: trf[g] * S(bs[BAS[g]].values()) * I * (SK[t]['ENERGI'] if g == G[3] else 1) for g in G[3:6]}
    grk_t = {p: S(grk[g] * bs[BAS[g]][p] / S(bs[BAS[g]].values()) for g in G[3:6]) for p in TP}
    var = {g: pool[g] * x_('L2.E5.POOL_VAR_PCT', t, g=g) for g in G}
    tet = {g: pool[g] - var[g] for g in G}
    idle = S(tet[g] * (1 - v['fs']) for g in G)
    alok = {(p, g): (var[g] + tet[g] * v['fs']) * bs[BAS[g]][p] / S(bs[BAS[g]].values()) for p in TP for g in G}
    al_t = {p: S(alok[p, g] for g in G) for p in TP}
    ovh = {p: al_t[p] + grk_t[p] for p in TP}
    upah = {p: SD[t]['LANGSUNG']['tot'] * sb * v['jo'][p] / v['jo_tot'] for p in TP}
    hpt = {p: bt[p] + upah[p] + en_t[p] + ovh[p] for p in TP}; hpq = {q: bq[q] + en_q[q] for q in Q}
    en = S(en_t.values()) + S(en_q.values())
    tunai = S(pool[g] for g in G[3:]) + S(grk.values()) + en
    CO[t] = dict(hj=hj, pk=pk, gq=gq, eu=eu, en_t=en_t, en_q=en_q, en=en, bt=bt, bq=bq, pool=pool, trf=trf, grk=grk, grk_t=grk_t, var=var, tet=tet,
                 idle=idle, alok=alok, al_t=al_t, ovh=ovh, upah=upah, hpt=hpt, hpq=hpq, hpp=S(hpt.values()) + S(hpq.values()) + idle, tunai=tunai)

# ---- B, F, G, K..N
GAID = ['SEWA_KANTOR', 'UTIL_KANTOR', 'KOMUNIKASI', 'ATK', 'PERJALANAN', 'PROFESIONAL', 'IZIN', 'ASURANSI', 'TI', 'PEML_KANTOR',
        'REPRESENTASI', 'SUMBANGAN', 'BANK', 'LAIN_UMUM']
BJK, RVK = [f for f in FAS if teks('L1.12.JENIS', f=f) == 'BERJANGKA'], [f for f in FAS if teks('L1.12.JENIS', f=f) == 'REVOLVER'][0]
st = dict(kas=s0('L1.15.KAS'), piut={c: s0('L1.14.PIUTANG', c=c) for c in C}, ckpn={c: s0('L1.14.CKPN_SALDO', c=c) for c in C},
          ak={c: s0('L2.E5.ASET_KONTRAK', c=c) for c in C}, muka={c: s0('L2.E5.SALDO_MUKA', c=c) for c in C},
          dep={c: s0('L2.E5.SALDO_DEPOSIT', c=c) for c in C}, pgt={c: s0('L2.E5.SALDO_PUNGUT', c=c) for c in C},
          ub=s0('L1.14.UTANG_BAHAN'), ul=s0('L1.14.UTANG_LAIN'), akr=s0('L1.12.AKRUAL'), prov=s0('L1.12.PROVISI'), imb=s0('L1.9.LIAB_IMBALAN'),
          ug=S(s0('L1.9.UTANG_GAJI', k=k) for k in K), ubp=S(s0('L1.9.UTANG_BPJS', k=k) for k in K),
          thr=S(s0('L1.9.UTANG_THR', k=k) for k in K), bon=S(s0('L1.9.UTANG_BONUS', k=k) for k in K),
          ppn=s0('L1.13.SALDO_PPN'), pph=s0('L1.13.UTANG_PPH'), dta=s0('L1.13.PAJAK_TANGGUHAN_SALDO'), modal=s0('L1.13.MODAL'),
          sl=s0('L1.13.SALDO_LABA'), oci=s0('L1.13.AKUM_OCI'), pin={f: s0('L1.12.PINJAMAN', f=f) for f in FAS},
          pers=S(s0('L2.E5.SALDO_BAHAN', m=m) for m in M), pre=pre0, lsp_k=F(0), kor_k=F(0), pph_k=F(0),
          fa=S(s0('L1.11.HARGA', a=a_) - s0('L1.11.AKUM', a=a_) + s0('L1.11.ADP', a=a_) for a_ in A), rou=s0('L1.12.ROU', l=l), ls=s0('L1.12.LIAB_SEWA', l=l))
def mk(z):    # K-95, K-96
    z['mka'] = S(z['piut'].values()) - S(z['ckpn'].values()) + z['pers'] + S(z['ak'].values()) + z['pre']
    z['mkl'] = (z['ub'] + z['ul'] + z['akr'] + z['thr'] + z['ug'] + z['ubp'] + z['bon'] + z['imb'] + z['pph'] + z['ppn'] + z['prov']
                + S(z['muka'].values()) + S(z['dep'].values()) + S(z['pgt'].values()))
    z['aset'] = z['kas'] + z['mka'] + z['fa'] + z['rou'] + z['dta']
    z['liab'] = z['mkl'] + S(z['pin'].values()) + z['ls']; z['ek'] = z['modal'] + z['sl'] + z['oci']
mk(st); OPEN = dict(st)
R, SAL = {}, {}
TERIMA = {}
for t in T:
    v, co, D, I = V[t], CO[t], DAYS[t], IINF[t]; z = {}; x = dict(z=z, p=st); p0 = st
    x['trf'] = {(p, c): x_('L3.OPS48.TARIF_BAR', t, t=p, c=c) * SK[t]['HARGA'] for p in TP for c in C}
    x['kot'] = {k: v['jual'][k] * x['trf'][k] for k in v['jual']}                       # K-10
    x['dpc'] = {(p, c): x_('L3.OPS48.DISKON_POSTING', t, t=p, c=c) for p in TP for c in C}
    x['pot'] = {k: x['kot'][k] * x['dpc'][k] for k in x['kot']}                         # K-11
    x['net'] = {k: x['kot'][k] - x['pot'][k] for k in x['kot']}                         # K-14
    LID = {RS: 'L3.OPS48.AVERAGE_CHECK', BQ: 'L3.OPS48.HARGA_PER_PAX', MB: 'L3.OPS48.TARIF_MINIBAR'}
    x['tl'] = {(q, c): x_(LID[q], t, c=c) * SK[t]['HARGA'] for q in Q for c in C}
    x['lay'] = {k: v['vol'][k] * x['tl'][k] for k in v['vol']}                          # K-15
    x['kap_c'] = {c: S(x['net'][p, c] for p in TP) for c in C}
    x['neto'] = {c: x['kap_c'][c] + S(x['lay'][q, c] for q in Q) for c in C}            # K-16
    x['pend'] = S(x['neto'].values())
    for c in C:                                                                          # K-18
        TERIMA[c, t] = (x_('L3.OPS48.PORSI_MUKA', t, c=c) * S(x['kot'][p, c] for p in TP), int(x_('L3.OPS48.MASA_UANG_MUKA', t, c=c)))
    x['trm'] = {c: TERIMA[c, t][0] for c in C}
    x['hit'] = {c: S(TERIMA[c, tj][0] / TERIMA[c, tj][1] for tj in T[:T.index(t) + 1]
                     if TERIMA[c, tj][0] and mi(t) < mi(tj) + TERIMA[c, tj][1]) for c in C}
    z['muka'] = {c: p0['muka'][c] + x['trm'][c] - x['hit'][c] for c in C}
    x['jam'] = {c: x_('L3.OPS48.PORSI_JAMINAN', t, c=c) * x['kot'][KM, c] for c in C}   # K-19
    x['nsp'] = {c: (x_('L3.OPS48.NOSHOW_PCT', t, c=c), x_('L3.OPS48.NOSHOW_TAGIH_PCT', t, c=c)) for c in C}
    x['ns'] = {c: x['nsp'][c][0] * x['nsp'][c][1] * x['kot'][KM, c] for c in C}
    x['jkb'] = {c: x['jam'][c] - x['ns'][c] for c in C}
    z['dep'] = {c: p0['dep'][c] + x['jam'][c] - x['jkb'][c] - x['ns'][c] for c in C}
    x['hbt'] = {c: x_('L2.E5.HARI_BELUM_TAGIH', t, c=c) for c in C}
    z['ak'] = {c: x['kap_c'][c] * x['hbt'][c] / D for c in C}                           # K-19a
    x['pp'] = x_('L3.OPS48.TARIF_PB1', t) + x_('L3.OPS48.TARIF_SC', t)                  # K-19b
    x['pgt'] = {c: x['pp'] * S(x['net'][p, c] for p in TP) for c in C}
    x['stp'] = dict(p0['pgt']); z['pgt'] = {c: p0['pgt'][c] + x['pgt'][c] - x['stp'][c] for c in C}
    # beban penjualan (F, K-90)
    x['kirim'] = S(S(v['jual'][p, c] for p in TP) * x_('L1.8.KIRIM_UNIT', t, c=c) for c in C)
    x['kom'] = {c: x['neto'][c] * x_('L1.8.KOMISI_PCT', t, c=c) for c in C}; x['komisi'] = S(x['kom'].values())
    x['promosi'] = x_('L1.8.PROMOSI_DASAR', t) * I; x['listing'] = S(x_('L1.8.LISTING', t, c=c) for c in C)
    x['khusus'] = S(x_('L2.E5.BEBAN_JUAL_LAIN', t, c=c) for c in C)
    tp, pm = x_('L1.13.TARIF_PPN', t), x_('L1.13.PORSI_PPN_MASUKAN', t)
    pk_ = {c: x_('L1.13.PORSI_KENA_PPN', t, c=c) for c in C}
    x['tag'] = {c: x['neto'][c] - x['hit'][c] for c in C}; x['dso'] = {c: x_('L1.14.DSO', t, c=c) for c in C}
    x['cpc'] = {c: x_('L1.14.CKPN_PCT', t, c=c) for c in C}
    z['piut'] = {c: x['tag'][c] * (1 + pk_[c] * tp) * x['dso'][c] / D for c in C}
    z['ckpn'] = {c: z['piut'][c] * x['cpc'][c] for c in C}
    x['bck'] = S(z['ckpn'].values()) - S(p0['ckpn'].values())
    x['pj'] = peny(t, 'JUAL')
    x['bj'] = x['kirim'] + x['komisi'] + x['promosi'] + x['listing'] + SD[t]['JUAL']['tot'] + x['pj'] + x['bck'] + x['khusus']
    # beban umum (G)
    x['ga'] = {g: S(x_(f'L1.10.{g}_DASAR', t, d=d) for d in DEP) * I for g in GAID}; x['gat'] = S(x['ga'].values())
    x['pu'] = peny(t, 'UMUM'); x['imbl'] = x_('L1.9.IMBALAN_KERJA', t)
    x['bersama'] = x_('L1.18.BIAYA_BERSAMA', t) * x_('L1.18.PORSI_ENTITAS', t)
    x['bu'] = x['gat'] + SD[t]['UMUM']['tot'] + x['pu'] + x['imbl'] + PP[t]['amort'] + x['bersama']
    # laba rugi (N)
    x['lepas'] = S(FA[t][a_]['laba'] for a_ in A); x['nst'] = S(x['ns'].values()); x['ll'] = x_('L1.15.LAIN_LAIN', t)
    x['pvb'], x['pvp'] = x_('L1.12.PROVISI_BEBAN', t), x_('L1.12.PROVISI_PAKAI', t)
    x['lain'] = x['lepas'] + x['nst'] + x['ll'] - x['pvb']
    x['hpp'] = co['hpp']; x['ebit'] = x['pend'] - x['hpp'] - x['bj'] - x['bu'] + x['lain']
    x['pat'] = S(FA[t][a_]['peny'] for a_ in A); x['pnt'] = x['pat'] + LS[t]['peny']
    x['bg'] = {f: p0['pin'][f] * x_('L1.12.BUNGA_PCT', t, f=f) / 12 for f in FAS}; x['pdb'] = x_('L1.15.PDPT_BUNGA', t)
    x['keu'] = S(x['bg'].values()) + LS[t]['bunga'] - x['pdb']; x['lsp'] = x['ebit'] - x['keu']
    z['lsp_k'] = p0['lsp_k'] + x['lsp']; z['kor_k'] = p0['kor_k'] + x_('L1.13.KOREKSI', t)
    z['pph_k'] = max(F(0), z['lsp_k'] + z['kor_k'] - x_('L1.13.RUGI_FISKAL_AWAL', t)) * x_('L1.13.TARIF_PPH', t)
    x['pph'] = z['pph_k'] - p0['pph_k']
    z['dta'] = x_('L1.13.PAJAK_TANGGUHAN_SALDO', t); x['tgh'] = p0['dta'] - z['dta']
    x['lb'] = x['lsp'] - x['pph'] - x['tgh']; x['uu'] = x_('L1.9.UKUR_ULANG', t); x['oci'] = -x['uu']
    # pajak (L), modal kerja (M)
    x['ppk'] = S((x['neto'][c] - x['hit'][c] + x['trm'][c]) * pk_[c] for c in C) * tp
    x['beli'] = S(BH[t][m]['rp'] for m in M); x['capex'] = S(FA[t][a_]['capex'] for a_ in A)
    x['dl'] = x['gat'] + co['tunai'] + x['kirim'] + x['promosi'] + x['listing'] + x['khusus']
    x['ppm'] = (x['beli'] + x['dl'] + x['capex']) * tp * pm; x['stn'] = max(F(0), p0['ppn'])
    z['ppn'] = p0['ppn'] + x['ppk'] - x['ppm'] - x['stn']
    x['p25'], x['p29'] = x_('L1.13.PPH25', t), x_('L1.13.BAYAR_PPH29', t); z['pph'] = p0['pph'] + x['pph'] - x['p25'] - x['p29']
    x['dpob'], x['dpol'], x['hak'] = x_('L1.14.DPO_BAHAN', t), x_('L1.14.DPO_LAIN', t), x_('L1.12.HARI_AKRUAL', t)
    z['ub'] = x['beli'] * (1 + tp * pm) * x['dpob'] / D; z['ul'] = x['dl'] * (1 + tp * pm) * x['dpol'] / D
    z['akr'] = (x['gat'] + co['tunai']) * x['hak'] / D
    x['pes'] = x_('L1.9.BAYAR_PESANGON', t); z['imb'] = p0['imb'] + x['imbl'] - x['pes'] + x['uu']
    z['prov'] = p0['prov'] + x['pvb'] - x['pvp']; z['pers'] = S(BH[t][m]['ev'] for m in M); z['pre'] = PP[t]['akhir']
    for n, s in [('thr', 'th1'), ('bon', 'bo1'), ('ug', 'ug'), ('ubp', 'ub')]: z[n] = S(SD[t][k][s] for k in K)
    x['h'] = S(FA[t][a_]['h'] for a_ in A); x['akum'] = S(FA[t][a_]['ak'] for a_ in A); x['adp'] = S(FA[t][a_]['adp'] for a_ in A)
    z['fa'] = x['h'] - x['akum'] + x['adp']; z['rou'], z['ls'] = LS[t]['rou'], LS[t]['liab']
    x['div'], x['setor'] = x_('L1.13.DIVIDEN', t), x_('L1.13.SETOR_MODAL', t)
    z['modal'] = p0['modal'] + x['setor']; z['sl'] = p0['sl'] + x['lb'] - x['div']; z['oci'] = p0['oci'] + x['oci']
    z['kas'] = F(0); z['pin'] = dict(p0['pin']); mk(z)      # sementara, untuk mka dan mkl
    # arus kas (K-103, K-71)
    x['op'] = x['lb'] + x['pnt'] + x['tgh'] - x['lepas'] - (z['mka'] - p0['mka']) + (z['mkl'] - p0['mkl']) - x['uu']
    x['hasil'] = S(FA[t][a_]['hasil'] for a_ in A); x['inv'] = x['hasil'] - x['capex']
    x['cair'] = {f: x_('L1.12.CAIR', t, f=f) for f in BJK}; x['angs'] = {f: x_('L1.12.ANGSURAN', t, f=f) for f in BJK}
    x['fin0'] = S(x['cair'].values()) - S(x['angs'].values()) - LS[t]['pokok'] + x['setor'] - x['div']
    x['pra'] = p0['kas'] + x['op'] + x['inv'] + x['fin0']; km = x['km'] = x_('L1.12.KAS_MIN', t); rk = p0['pin'][RVK]
    x['plafon'] = x_('L1.12.PLAFON', t, f=RVK)
    x['rv'] = min(km - x['pra'], x['plafon'] - rk) if x['pra'] < km else -min(x['pra'] - km, rk)
    x['fin'] = x['fin0'] + x['rv']; x['net_kas'] = x['op'] + x['inv'] + x['fin']; z['kas'] = p0['kas'] + x['net_kas']
    for f in BJK: z['pin'][f] += x['cair'][f] - x['angs'][f]
    z['pin'][RVK] += x['rv']; mk(z)
    # kas metode langsung, pemeriksaan silang
    dl_ = lambda n: (S(z[n].values()) - S(p0[n].values())) if isinstance(z[n], dict) else z[n] - p0[n]
    masuk = (S(x['tag'].values()) - dl_('piut') - dl_('ak') + S(x['trm'].values()) + S(x['jam'].values()) - S(x['jkb'].values())
             + S(x['pgt'].values()) - S(x['stp'].values()) + x['ll'] + x['pdb'] + x['hasil'] + x['rv'] + x['setor'] + S(x['cair'].values()))
    sdm = S(SD[t][k]['gj'] + SD[t][k]['har'] + SD[t][k]['ib'] + SD[t][k]['th_b'] + SD[t][k]['bo_b'] for k in K) - dl_('ug') - dl_('ubp')
    keluar = (x['beli'] - dl_('ub') + x['dl'] - dl_('ul') - dl_('akr') + x['komisi'] + x['bersama'] + sdm + x['pes'] + x['pvp'] + PP[t]['bayar']
              + x['capex'] + LS[t]['bayar'] + S(x['bg'].values()) + S(x['angs'].values()) + x['p25'] + x['p29'] + x['div'] + x['stn'])
    x['kas_l'] = p0['kas'] + masuk - keluar
    # memo rinci (O.1)
    x['adr'] = (S(x['net'][KM, c] for c in C) - x['komisi']) / v['jt'][KM]
    x['bok'] = (co['hpp'] + x['komisi']) / v['kap'][KM]
    R[t] = x; st = z

def periksa():
    o = [('awal', 'aset-liab-ekuitas', OPEN['aset'] - OPEN['liab'] - OPEN['ek'])]
    for t in T:
        x, z, p, v, co = R[t], R[t]['z'], R[t]['p'], V[t], CO[t]
        o += [(t, 'aset-liab-ekuitas', z['aset'] - z['liab'] - z['ek']), (t, 'kas tak langsung-langsung', z['kas'] - x['kas_l']),
              (t, 'kas awal+arus-kas akhir', p['kas'] + x['op'] + x['inv'] + x['fin'] - z['kas']),
              (t, 'pool-(alokasi+menganggur)', S(co['pool'].values()) - S(co['al_t'].values()) - co['idle']),
              (t, 'gerak', S(co['grk'].values()) - S(co['grk_t'].values())), (t, 'upah', SD[t]['LANGSUNG']['tot'] - S(co['upah'].values())),
              (t, 'bahan dibebankan', S(BH[t][m]['urp'] for m in M) - S(co['bt'].values()) - S(co['bq'].values())),
              (t, 'HPP per sifat', co['hpp'] - (S(BH[t][m]['urp'] for m in M) + S(SD[t][k]['tot'] for k in K[:3]) + peny(t, 'PABRIK') + LS[t]['peny'] + co['tunai'])),
              (t, 'permintaan', S(v['minta'].values()) - S(v['jual'].values()) - S(v['tolak'].values()))]
        for c in C:
            o += [(t, 'muka ' + c, p['muka'][c] + x['trm'][c] - x['hit'][c] - z['muka'][c]), (t, 'deposit tetap ' + c, z['dep'][c] - s0('L2.E5.SALDO_DEPOSIT', c=c)),
                  (t, 'pungutan ' + c, z['pgt'][c] - x['pgt'][c])]
        for m in M: assert BH[t][m]['eq'] >= 0
        assert all(v['jt'][p_] <= v['kap'][p_] for p_ in TP)
    return o
if __name__ == '__main__':
    for t in T:
        x, z = R[t], R[t]['z']
        print(t, {k: rnd(x[k]) for k in ['pend', 'hpp', 'bj', 'bu', 'lain', 'ebit', 'keu', 'lb', 'op', 'inv', 'fin', 'rv', 'nst', 'bck']})
        print('  ', {k: rnd(z[k]) for k in ['kas', 'aset', 'liab', 'ek', 'mka', 'mkl', 'pph']}, 'liab+ek', rnd(z['liab'] + z['ek']))
        print('   kap', {p: float(V[t]['kap'][p]) for p in TP}, 'okup', float(V[t]['okup']), 'fs', float(V[t]['fs']), 'harian', rnd(SD[t]['LANGSUNG']['har']), 'idle', rnd(CO[t]['idle']))
    print('PV sewa', rnd(PV)); pr = periksa(); print(len(pr), 'cek; gagal:', [(a, b, float(c)) for a, b, c in pr if c])
    print('isian tidak dipakai:', sorted(set(ISI) - DIPAKAI))
