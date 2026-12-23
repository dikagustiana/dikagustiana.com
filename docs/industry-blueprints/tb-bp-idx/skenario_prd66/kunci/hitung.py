# Hitung tangan KUNCI PRD-66 (penyusun kunci), langsung dari KEBIJAKAN.md PRD-66 dan masukan/ apa adanya.
# Tidak membaca registry, mesin, paket, atau tertutup/. Presisi penuh (Fraction); pembulatan hanya saat menulis.
import csv, math
from fractions import Fraction as F

OUT = '/home/claude/backtest/PRD-66'
MAS = OUT + '/masukan'

def rd(path):
    with open(path, encoding='utf-8') as f: return list(csv.DictReader(f))

PERIODE = rd(MAS + '/periode.csv')
T = [r['periode'] for r in PERIODE]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PERIODE}
ANG = rd(MAS + '/anggota.csv')
def mem(d): return [r['anggota'] for r in ANG if r['dimensi'] == d]
P, C, S, M, G, K = mem('p'), mem('c'), mem('s'), mem('m'), mem('g'), mem('k')
A, FAS, LSE = mem('a'), mem('f'), mem('l')
ATTR = {(r['dimensi'], r['anggota']): dict(x.split('=', 1) for x in r['atribut'].split(';') if x) for r in ANG}

# ------------------------------------------------------------------ pembaca isian
def norm(idx): return '|'.join(sorted(x for x in idx.split('|') if x))
ISI = {}
for r in rd(MAS + '/isian.csv'):
    ISI.setdefault((r['id'], norm(r['indeks'])), {})[r['periode']] = r['nilai']
def ix(**kw): return '|'.join(f'{k}={v}' for k, v in sorted(kw.items()))
def raw(id_, t='*', **kw):
    d = ISI.get((id_, ix(**kw)))
    if not d: return None
    if t in d: return d[t]
    return d.get('*')
def v(id_, t='*', **kw):
    x = raw(id_, t, **kw)
    if x is None or x == '': return F(0)
    return F(x)
def txt(id_, t='*', **kw):
    x = raw(id_, t, **kw); return x if x is not None else ''

SA = {}
for r in rd(MAS + '/saldo_awal.csv'): SA[(r['id'], norm(r['indeks']))] = F(r['nilai'])
def sa(id_, **kw): return SA.get((id_, ix(**kw)), F(0))
TB0 = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}

def ti(t): return T.index(t)
def nxt(t): return T[ti(t) + 1] if ti(t) < len(T) - 1 else t   # K-03
def mi(ym): y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
def rnd(x):
    x = F(x)
    return int(math.floor(x + F(1, 2))) if x >= 0 else -int(math.floor(-x + F(1, 2)))

# ------------------------------------------------------------------ indeks dan skenario (K-07, K-08)
IINF, IUPAH = {}, {}
a_, b_ = F(1), F(1)
for t in T:
    a_ *= 1 + v('L1.1.INFLASI', t); b_ *= 1 + v('L1.1.NAIK_UPAH', t); IINF[t] = a_; IUPAH[t] = b_
SK = {k: {t: v('L1.17.SKEN_' + k, t) for t in T} for k in ('VOL', 'HARGA', 'BAHAN', 'ENERGI', 'UPAH')}
HK = {t: DAYS[t] - v('L1.1.HARI_LIBUR', t) for t in T}
TPPN = v('L1.13.TARIF_PPN')

# ------------------------------------------------------------------ penjualan (K-10..K-16a)
VOL = {(p, c, t): v('L3.PRD66.VOL_PAK', t, p=p, c=c) * (1 + SK['VOL'][t]) for p in P for c in C for t in T}
JUAL = {(p, t): sum(VOL[(p, c, t)] for c in C) for p in P for t in T}
ISIPAK = {p: v('L3.PRD66.ISI_PAK', p=p) for p in P}
HJE = {p: v('L3.PRD66.HJE_BATANG', p=p) * ISIPAK[p] for p in P}
TPHT = {p: v('L3.PRD66.TARIF_PPN_HT', p=p) for p in P}
REV = {}
for t in T:
    for p in P:
        for c in C:
            vol = VOL[(p, c, t)]
            h = v('L3.PRD66.HARGA_PAK', t, p=p, c=c) * (1 + SK['HARGA'][t])
            kot = vol * h
            pot = kot * v('L3.PRD66.DISKON_KANAL', t, c=c)
            kl = kot * v('L2.E2.KLAIM_PCT', t, p=p, c=c)
            ret = v('L3.PRD66.RETUR_PAK', t, p=p, c=c) * (kot - pot)
            neto = kot - pot - kl - ret
            if TPHT[p] != 0:
                setara = vol * HJE[p] * TPHT[p] / TPPN
                sel = setara - neto
            else:
                setara, sel = neto, F(0)
            REV[(p, c, t)] = dict(vol=vol, h=h, kot=kot, pot=pot, kl=kl, ret=ret, neto=neto, setara=setara, sel=sel)

# ------------------------------------------------------------------ rencana barang jadi (K-23) dan alur unit (K-21a)
HJADI = {p: v('L3.PRD66.HARI_JADI', p=p) for p in P}
AFK = {p: v('L3.PRD66.AFKIR_PCT', p=p) for p in P}
REJ = {}
for p in P:
    REJ[(p, S[0])] = v('L3.PRD66.SUSUT_RACIK', p=p)
    REJ[(p, S[1])] = v('L3.PRD66.REJECT_LINTING', p=p)
    REJ[(p, S[2])] = v('L3.PRD66.REJECT_KEMAS', p=p)
assert S == ['racik dan saus', 'linting', 'kemas dan pita']
PR = {}
for p in P:
    awal = sa('L2.E2.STOK_JADI_UNIT', p=p)
    for t in T:
        jual = JUAL[(p, t)]
        target = JUAL[(p, nxt(t))] * HJADI[p] / DAYS[t]
        hapus = awal * AFK[p]
        prod = max(F(0), jual + target + hapus - awal)
        akhir = awal + prod - jual - hapus
        uin, uout, fh = {}, {}, {}
        for i, s in enumerate(S):
            f_ = F(1)
            for s2 in S[i:]: f_ *= 1 - REJ[(p, s2)]
            fh[s] = f_
            uin[s] = prod / f_
            uout[s] = uin[s] * (1 - REJ[(p, s)])
        PR[(p, t)] = dict(awal=awal, jual=jual, target=target, hapus=hapus, prod=prod, akhir=akhir, uin=uin, uout=uout,
                          fh=fh, inprod=uin[S[0]])
        awal = akhir

# ------------------------------------------------------------------ kapasitas, jam, shift (K-20, K-22, K-22a, K-31)
JM = {(p, s): v('L3.PRD66.JAM_MESIN_PAK', p=p, s=s) for p in P for s in S}
JO = {(p, s): v('L3.PRD66.JAM_ORANG_PAK', p=p, s=s) for p in P for s in S}
KAPN = v('L3.PRD66.KAP_NORMAL_PABRIK')
CAP = {}
for t in T:
    hk = HK[t]
    avail, satu, jms, util, shift, bshift = {}, {}, {}, {}, {}, {}
    for s in S:
        lini, sh, js, hn = v('L3.PRD66.LINI_ST', s=s), v('L3.PRD66.SHIFT_ST', s=s), v('L3.PRD66.JAM_SHIFT_ST', s=s), v('L3.PRD66.HENTI_ST', s=s)
        avail[s] = hk * sh * js * lini * (1 - hn)
        satu[s] = hk * js * lini * (1 - hn)
        jms[s] = sum(PR[(p, t)]['uin'][s] * JM[(p, s)] for p in P)
        util[s] = jms[s] / avail[s] if avail[s] else F(0)
        cad = v('L2.E2.SHIFT_CADANGAN', s=s)
        kurang = max(F(0), jms[s] - avail[s])
        if cad == 0 or satu[s] == 0: n = 0
        else: n = min(int(cad), math.ceil(kurang / satu[s]))
        shift[s] = F(n)
        bshift[s] = shift[s] * v('L2.E2.BIAYA_SHIFT_DASAR', s=s) * IUPAH[t] * (1 + SK['UPAH'][t])
    umax = max(util.values())
    spen = max(S, key=lambda s: util[s])
    fs = min(F(1), umax / KAPN)
    jm_p = {p: sum(PR[(p, t)]['uin'][s] * JM[(p, s)] for s in S) for p in P}
    jo_p = {p: sum(PR[(p, t)]['uin'][s] * JO[(p, s)] for s in S) for p in P}
    CAP[t] = dict(hk=hk, avail=avail, satu=satu, jms=jms, util=util, umax=umax, spen=spen, fs=fs, jm_p=jm_p, jo_p=jo_p,
                  shift=shift, bshift=bshift)

# ------------------------------------------------------------------ bahan (K-24..K-27)
GRAM = {p: v('L3.PRD66.GRAM_BATANG', p=p) for p in P}
CENG = {p: v('L3.PRD66.PORSI_CENGKEH', p=p) for p in P}
RESEP = {}
for p in P:
    RESEP[(p, 'tembakau daun')] = GRAM[p] * ISIPAK[p] * (1 - CENG[p]) / 1000
    RESEP[(p, 'cengkeh')] = GRAM[p] * ISIPAK[p] * CENG[p] / 1000
    RESEP[(p, 'saus dan perisa')] = v('L3.PRD66.SAUS_PAK', p=p)
    RESEP[(p, 'kertas rokok dan filter')] = v('L3.PRD66.KERTAS_PAK', p=p)
    RESEP[(p, 'kemasan pak dan karton')] = v('L3.PRD66.KEMASAN_PAK', p=p)
BASIS = {m: (txt('L2.E2.BASIS_PAKAI', m=m) or 'MASUK') for m in M}
TITIK = [s for s in S if txt('L2.E2.STASIUN_PROSES', s=s) == 'YA']
SELP = {'tembakau daun': v('L3.PRD66.SUSUT_SIMPAN_DAUN') + v('L3.PRD66.SELISIH_GRAM'),
        'cengkeh': v('L3.PRD66.SUSUT_SIMPAN_CENGKEH') + v('L3.PRD66.SELISIH_GRAM'),
        'saus dan perisa': F(0), 'kertas rokok dan filter': F(0), 'kemasan pak dan karton': F(0)}
HID = {'tembakau daun': 'L3.PRD66.HARGA_DAUN', 'cengkeh': 'L3.PRD66.HARGA_CENGKEH', 'saus dan perisa': 'L3.PRD66.HARGA_SAUS',
       'kertas rokok dan filter': 'L3.PRD66.HARGA_KERTAS', 'kemasan pak dan karton': 'L3.PRD66.HARGA_KEMASAN'}
DIOB = {'tembakau daun': v('L3.PRD66.HARI_SIMPAN_DAUN') + v('L3.PRD66.HARI_MATANG'), 'cengkeh': v('L3.PRD66.HARI_CENGKEH'),
        'saus dan perisa': v('L3.PRD66.HARI_SAUS'), 'kertas rokok dan filter': v('L3.PRD66.HARI_KERTAS'),
        'kemasan pak dan karton': v('L3.PRD66.HARI_KEMASAN')}
def basis_qty(p, m, t):
    r = PR[(p, t)]
    if BASIS[m] == 'PROSES': return sum(r['uout'][s] for s in TITIK)
    if BASIS[m] == 'BAGUS': return r['prod']
    return r['inprod'] * (1 - v('L2.E2.REWORK_PCT', p=p))
USE = {(p, m, t): basis_qty(p, m, t) * RESEP[(p, m)] * (1 + SELP[m]) for p in P for m in M for t in T}
BH = {}
for m in M:
    sq, sv = sa('L2.E2.STOK_UNIT', m=m), sa('L2.E2.SALDO_BAHAN', m=m)
    for t in T:
        use = sum(USE[(p, m, t)] for p in P)
        use_n = sum(USE[(p, m, nxt(t))] for p in P)
        target = use_n * DIOB[m] / DAYS[t]
        beli = max(F(0), use + target - sq)
        h = (v(HID[m], t) + v('L2.E2.HARGA_USD', t, m=m) * v('L1.1.KURS', t)) * (1 + SK['BAHAN'][t])
        beli_rp = beli * h
        avg = (sv + beli_rp) / (sq + beli) if (sq + beli) != 0 else F(0)
        use_rp = use * avg
        BH[(m, t)] = dict(sq=sq, sv=sv, use=use, use_n=use_n, target=target, beli=beli, h=h, beli_rp=beli_rp, avg=avg,
                          use_rp=use_rp, eq=sq + beli - use, ev=sv + beli_rp - use_rp)
        sq, sv = sq + beli - use, sv + beli_rp - use_rp

# ------------------------------------------------------------------ aset tetap, sewa, biaya dibayar di muka (K-60..K-65)
FA = {}
for a in A:
    tuj = ATTR[('a', a)].get('L1.11.TUJUAN') or txt('L1.11.TUJUAN', a=a)
    umur, sisa, tgl = v('L1.11.UMUR', a=a), v('L1.11.NILAI_SISA', a=a), txt('L1.11.TGL', a=a)
    harga, akum, adp = sa('L1.11.HARGA', a=a), sa('L1.11.AKUM', a=a), sa('L1.11.ADP', a=a)
    siap, lepas = txt('L1.11.BULAN_SIAP', a=a), txt('L1.11.BULAN_LEPAS', a=a)
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=v('L1.11.CAPEX', t, a=a), peny=F(0), pindah=F(0),
                 lepas_h=F(0), lepas_ak=F(0), hasil=v('L1.11.HASIL_JUAL', t, a=a), laba=F(0), tuj=tuj, umur=umur, sisa=sisa)
        adp += d['capex']
        if siap == t:
            d['pindah'] = adp; harga += adp; adp = F(0)
        if lepas == t:
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum); harga, akum = F(0), F(0)
        else:
            start = tgl if tgl else siap
            if harga > 0 and start and mi(t) >= mi(start) and mi(t) < mi(start) + int(umur):
                d['peny'] = (harga - sisa) / umur; akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp)
        FA[(a, t)] = d
LS = {}
for l in LSE:
    tuj = ATTR[('l', l)].get('L1.12.TUJUAN_SEWA') or txt('L1.12.TUJUAN_SEWA', l=l)
    mulai, masa, disk = txt('L1.12.MULAI_SEWA', l=l), int(v('L1.12.MASA_SEWA', l=l)), v('L1.12.DISKONTO', l=l)
    r = disk / 12
    bayar0 = v('L1.12.BAYAR_SEWA', mulai, l=l)
    PV = bayar0 * (1 - (1 + r) ** (-masa)) / r * (1 + r)
    liab, rou = sa('L1.12.LIAB_SEWA', l=l), sa('L1.12.ROU', l=l)
    for t in T:
        d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0), PV=PV, r=r, tuj=tuj, masa=masa)
        if mi(t) >= mi(mulai) and mi(t) < mi(mulai) + masa:
            if t == mulai:
                d['tambah'] = PV; liab += PV; rou += PV
            else:
                d['bunga'] = liab * r; liab += d['bunga']
            d['bayar'] = v('L1.12.BAYAR_SEWA', t, l=l); liab -= d['bayar']
            d['peny'] = PV / masa; rou -= d['peny']
        d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
        LS[(l, t)] = d
PP = {}
pre0 = sa('L1.12.PREPAID_SALDO'); pre = pre0
masa_m = v('L1.12.MASA_MANFAAT'); sisa_aw = v('L1.12.SISA_MASA_AWAL')
cic0 = pre0 / (sisa_aw if sisa_aw else masa_m) if pre0 else F(0)
sisa0 = pre0
for t in T:
    a0 = min(cic0, sisa0); sisa0 -= a0
    amort = a0
    for tb in T:
        if mi(t) >= mi(tb) and mi(t) < mi(tb) + int(masa_m):
            amort += v('L1.12.PREPAID_BAYAR', tb) / masa_m
    bayar = v('L1.12.PREPAID_BAYAR', t)
    PP[t] = dict(awal=pre, bayar=bayar, amort=amort, amort0=a0, akhir=pre + bayar - amort)
    pre = PP[t]['akhir']

# ------------------------------------------------------------------ upah borongan engine (K-33 bagian 1) dan SDM (K-50..K-58)
LINT = S[1]
TPAK = {}
for p in P:
    bps = v('L3.PRD66.BATANG_PER_SATUAN', p=p)
    TPAK[p] = v('L3.PRD66.TARIF_SATUAN_BORONG', p=p) * ISIPAK[p] / bps if bps else F(0)
UV = {}
for t in T:
    outl = {p: PR[(p, t)]['uout'][LINT] for p in P}
    tot = sum(outl.values())
    tst = sum(outl[p] * TPAK[p] for p in P) / tot if tot else F(0)
    # revisi 11: tarif produk itu sendiri; tst hanya tampilan
    per = {p: outl[p] * TPAK[p] * IUPAH[t] * (1 + SK['UPAH'][t]) for p in P}
    UV[t] = dict(tst=tst, per=per, tot=sum(per.values()), outl=outl)

SD = {}
thr_b = {k: sa('L1.9.UTANG_THR', k=k) for k in K}; bon_b = {k: sa('L1.9.UTANG_BONUS', k=k) for k in K}
TK = {n: v('L1.9.TARIF_' + n) for n in ('KES', 'JHT', 'JKK', 'JKM', 'JP')}
BT = {n: v('L1.9.BATAS_' + n) for n in ('KES', 'JHT', 'JKK', 'JKM', 'JP')}
for t in T:
    nmon = int(t[-2:])
    for k in K:
        hc = v('L1.9.HC_DASAR', t, k=k) + v('L1.9.HC_KHUSUS', t, k=k)
        dasar = (v('L1.9.GAJI_POKOK', t, k=k) + v('L1.9.TUNJANGAN', t, k=k)) * IUPAH[t] * (1 + SK['UPAH'][t])
        gaji = hc * dasar * (1 + v('L1.9.LEMBUR_PCT', t, k=k))
        harian = F(0); shiftc = F(0)
        if k == 'LANGSUNG':
            harian = UV[t]['tot']                     # tidak ada stasiun JAM
            shiftc = sum(CAP[t]['bshift'].values())
        thr = hc * dasar * v('L1.9.FAKTOR_THR', t, k=k) / 12
        bon = hc * dasar * v('L1.9.FAKTOR_BONUS', t, k=k) / 12
        prog = {n: hc * (min(dasar, BT[n]) if BT[n] else dasar) * TK[n] for n in TK}
        bpjs = sum(prog.values())
        thr_aw = thr_b[k]; thr_bayar = thr_aw + thr if nmon == int(v('L1.9.BULAN_THR')) else F(0)
        thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]; bon_bayar = bon_aw + bon if nmon == int(v('L1.9.BULAN_BONUS')) else F(0)
        bon_b[k] = bon_aw + bon - bon_bayar
        upah_lu = harian + shiftc                    # dikirim ke lapis umum (K-38, K-52)
        tot = gaji + upah_lu + thr + bon + bpjs
        ug = (gaji + upah_lu) * v('L1.9.HARI_BAYAR_GAJI') / DAYS[t]
        ub = bpjs * v('L1.9.HARI_BAYAR_BPJS') / DAYS[t]
        SD[(k, t)] = dict(hc=hc, dasar=dasar, gaji=gaji, harian=harian, shiftc=shiftc, upah_lu=upah_lu, thr=thr, bon=bon,
                          prog=prog, bpjs=bpjs, tot=tot, ug=ug, ub=ub, thr_aw=thr_aw, thr_bayar=thr_bayar, thr_ak=thr_b[k],
                          bon_aw=bon_aw, bon_bayar=bon_bayar, bon_ak=bon_b[k])

# ------------------------------------------------------------------ pita, cukai, biaya produksi, barang jadi (K-28..K-35e)
TARIFP = {p: v('L3.PRD66.TARIF_BATANG', p=p) * ISIPAK[p] for p in P}
PRK = {p: v('L3.PRD66.PAJAK_ROKOK_PCT', p=p) for p in P}
NPITA = {p: TARIFP[p] * (1 + PRK[p]) for p in P}
PKEL = {p: v('L3.PRD66.PORSI_LUNAS_KELUAR', p=p) for p in P}
def terpakai(p, t): return PR[(p, t)]['prod'] * (1 + v('L3.PRD66.PITA_RUSAK', p=p)) * (1 - PKEL[p])

POOLS_DASAR = {'listrik pabrik': ('L3.PRD66.LISTRIK_PABRIK', 'L2.E2.POOL_LISTRIK_TARIF'),
               'air dan utilitas': ('L2.E2.POOL_AIR_DASAR', 'L2.E2.POOL_AIR_TARIF'),
               'pemeliharaan mesin': ('L3.PRD66.PEML_MESIN', 'L2.E2.POOL_PEML_MESIN_TARIF'),
               'pemeliharaan bangunan': ('L2.E2.POOL_PEML_BANG_DASAR', None),
               'rumah tangga pabrik': ('L2.E2.POOL_RT_PABRIK_DASAR', None),
               'mutu dan sanitasi': ('L3.PRD66.MUTU_PABRIK', None),
               'asuransi pabrik': ('L2.E2.POOL_ASURANSI_PABRIK_DASAR', None)}
PB = v('L3.PRD66.PORSI_BERSAMA_PABRIK')
CO = {}
wip_b = {p: sa('L2.E2.SALDO_WIP', p=p) for p in P}
fgv_b = {p: sa('L2.E2.SALDO_JADI', p=p) for p in P}
pq_b = {p: sa('L2.E2.PITA_STOK_UNIT', p=p) for p in P}
pv_b = {p: sa('L2.E2.PITA_SALDO', p=p) for p in P}
cj_b = {p: sa('L2.E2.CUKAI_JADI_SALDO', p=p) for p in P}
nrv_b = {p: sa('L2.E2.CAD_NRV', p=p) for p in P}
for t in T:
    I = IINF[t]; cap = CAP[t]; D = DAYS[t]
    # energi proses (K-28)
    hl = v('L3.PRD66.HARGA_LISTRIK', t) * I * (1 + SK['ENERGI'][t])
    en = {p: sum(PR[(p, t)]['uout'][s] * v('L3.PRD66.ENERGI_PAK', p=p, s=s) for s in S) * hl for p in P}
    # pool (K-29, K-29a)
    peny_pabrik = (sum(FA[(a, t)]['peny'] for a in A if FA[(a, t)]['tuj'] == 'PABRIK') +
                   sum(LS[(l, t)]['peny'] for l in LSE if LS[(l, t)]['tuj'] == 'PABRIK'))
    pool = {'SDM tidak langsung': SD[('TIDAK_LANGSUNG', t)]['tot'] * PB, 'staf pabrik': SD[('STAF_PABRIK', t)]['tot'] * PB,
            'penyusutan pabrik': peny_pabrik * PB}
    keg = {g: F(0) for g in G}
    jm_tot = sum(cap['jm_p'].values())
    for g, (idd, idt) in POOLS_DASAR.items():
        fe = (1 + SK['ENERGI'][t]) if g == 'listrik pabrik' else 1
        pool[g] = v(idd, t) * I * fe
        if idt: keg[g] = v(idt, t) * jm_tot * I * fe
    basis = {}
    for g in G:
        if g in ('SDM tidak langsung', 'staf pabrik', 'rumah tangga pabrik'): basis[g] = cap['jo_p']
        elif g == 'pemeliharaan bangunan': basis[g] = {p: v('L2.E2.LUAS_PRODUK', p=p) for p in P}
        elif g == 'mutu dan sanitasi': basis[g] = {p: PR[(p, t)]['prod'] for p in P}
        else: basis[g] = cap['jm_p']
    var = {g: pool[g] * v('L2.E2.POOL_VAR_PCT', t, g=g) for g in G}
    tet = {g: pool[g] - var[g] for g in G}
    serap = {g: tet[g] * cap['fs'] for g in G}
    idle = sum(tet[g] - serap[g] for g in G)
    alok = {}
    for p in P:
        alok[p] = {}
        for g in G:
            sb = sum(basis[g].values())
            alok[p][g] = (var[g] + serap[g]) * basis[g][p] / sb if sb else F(0)
    for g in G:
        if sum(basis[g].values()) == 0: idle += var[g] + serap[g]
    kegp = {p: (sum(keg.values()) * cap['jm_p'][p] / jm_tot if jm_tot else F(0)) for p in P}
    # upah langsung (K-33)
    L = SD[('LANGSUNG', t)]
    shp = {p: F(0) for p in P}
    for s in S:
        if cap['bshift'][s] and cap['jms'][s]:
            for p in P: shp[p] += cap['bshift'][s] * PR[(p, t)]['uin'][s] * JM[(p, s)] / cap['jms'][s]
    sisa = L['tot'] * PB - (UV[t]['tot'] + sum(cap['bshift'].values()))
    jo_tot = sum(cap['jo_p'].values())
    upah = {p: dict(b1=UV[t]['per'][p], b2=shp[p], b3=sisa * cap['jo_p'][p] / jo_tot) for p in P}
    for p in P: upah[p]['tot'] = upah[p]['b1'] + upah[p]['b2'] + upah[p]['b3']
    for p in P:
        r_ = PR[(p, t)]
        bahan_m = {m: USE[(p, m, t)] * BH[(m, t)]['avg'] for m in M}
        bahan = sum(bahan_m.values())
        ovh = sum(alok[p].values()) + kegp[p]
        biaya = bahan + upah[p]['tot'] + en[p] + ovh
        hw = v('L3.PRD66.HARI_BDP', p=p)
        wip1 = biaya * hw / D
        sel = biaya + wip_b[p] - wip1
        den = r_['awal'] + r_['prod']
        cpp = (fgv_b[p] + sel) / den if den else F(0)
        hpp = r_['jual'] * cpp; afk = r_['hapus'] * cpp
        fg1 = fgv_b[p] + sel - hpp - afk
        # pita (K-35a)
        tp = terpakai(p, t)
        tgt = terpakai(p, nxt(t)) * v('L3.PRD66.HARI_PITA', p=p) / D
        tebus = max(F(0), tp + tgt - pq_b[p])
        ntebus = tebus * NPITA[p]
        avgp = (pv_b[p] + ntebus) / (pq_b[p] + tebus) if (pq_b[p] + tebus) and TARIFP[p] else F(0)
        ntp = tp * avgp
        pv1 = pv_b[p] + ntebus - ntp; pq1 = pq_b[p] + tebus - tp
        # cukai melekat (K-35b)
        rata = (cj_b[p] + ntp) / den if den and TARIFP[p] else F(0)
        bc_jual = r_['jual'] * rata
        refund = v('L3.PRD66.REFUND_PCT', p=p)
        bc_hapus = r_['hapus'] * rata * (1 - refund)
        refund_rp = r_['hapus'] * rata * refund
        cj1 = cj_b[p] + ntp - r_['jual'] * rata - r_['hapus'] * rata
        # keluar pabrik (K-35c)
        bc_kel = r_['jual'] * PKEL[p] * NPITA[p]
        # utang cukai (K-35d)
        timbul = (tebus + r_['jual'] * PKEL[p]) * TARIFP[p]
        tunda, htunda = v('L3.PRD66.TUNDA_PCT', p=p), v('L3.PRD66.HARI_TUNDA', p=p)
        ucuk = timbul * tunda * htunda / D
        upr = timbul * PRK[p] * tunda * htunda / D
        # NRV (K-35e)
        nrvp = v('L3.PRD66.NRV_PAK', p=p)
        keb = r_['akhir'] * max(F(0), cpp + rata - nrvp) if nrvp else F(0)
        bnrv = keb - nrv_b[p]
        CO[(p, t)] = dict(bahan_m=bahan_m, bahan=bahan, upah=upah[p], en=en[p], alok=alok[p], kegp=kegp[p], ovh=ovh, biaya=biaya,
                          wip0=wip_b[p], wip1=wip1, sel=sel, fg0=fgv_b[p], cpp=cpp, hpp=hpp, afk=afk, fg1=fg1, den=den,
                          tp=tp, tgt=tgt, tebus=tebus, ntebus=ntebus, pq0=pq_b[p], pv0=pv_b[p], avgp=avgp, ntp=ntp, pv1=pv1, pq1=pq1,
                          cj0=cj_b[p], rata=rata, bc_jual=bc_jual, bc_hapus=bc_hapus, refund_rp=refund_rp, cj1=cj1, bc_kel=bc_kel,
                          timbul=timbul, ucuk=ucuk, upr=upr, nrv0=nrv_b[p], keb=keb, bnrv=bnrv, hw=hw)
        wip_b[p] = wip1; fgv_b[p] = fg1; pq_b[p] = pq1; pv_b[p] = pv1; cj_b[p] = cj1; nrv_b[p] = keb
    jam = sum(CO[(p, t)]['ucuk'] + CO[(p, t)]['upr'] for p in P) * v('L3.PRD66.JAMINAN_PCT', t) / 12
    CO[('_', t)] = dict(pool=pool, keg=keg, var=var, tet=tet, serap=serap, idle=idle, basis=basis, jm_tot=jm_tot, jo_tot=jo_tot,
                        sisa=sisa, peny_pabrik=peny_pabrik, hl=hl, jaminan=jam, shp=shp,
                        ovh_tunai=sum(pool[g] + keg[g] for g in POOLS_DASAR) + sum(en.values()), energi=sum(en.values()))

# ------------------------------------------------------------------ lapis umum: laporan, pajak, modal kerja, kas
GA_IDS = ['SEWA_KANTOR', 'UTIL_KANTOR', 'KOMUNIKASI', 'ATK', 'PERJALANAN', 'PROFESIONAL', 'IZIN', 'ASURANSI', 'TI',
          'PEML_KANTOR', 'REPRESENTASI', 'SUMBANGAN', 'BANK', 'LAIN_UMUM']
DEPT = mem('d')
O = dict(kas=sa('L1.15.KAS'), piut={c: sa('L1.14.PIUTANG', c=c) for c in C}, ckpn={c: sa('L1.14.CKPN_SALDO', c=c) for c in C},
         akr=sa('L1.12.AKRUAL'), ub=sa('L1.14.UTANG_BAHAN'), ul=sa('L1.14.UTANG_LAIN'), imb=sa('L1.9.LIAB_IMBALAN'),
         ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'), pin={f: sa('L1.12.PINJAMAN', f=f) for f in FAS},
         modal=sa('L1.13.MODAL'), sl=sa('L1.13.SALDO_LABA'), oci=sa('L1.13.AKUM_OCI'), ptg=sa('L1.13.PAJAK_TANGGUHAN_SALDO'),
         prov=sa('L1.12.PROVISI'), ump=sa('L1.14.UM_PEMASOK'), umj={c: sa('L1.14.UM_PELANGGAN', c=c) for c in C},
         ug={k: sa('L1.9.UTANG_GAJI', k=k) for k in K}, ubp={k: sa('L1.9.UTANG_BPJS', k=k) for k in K})
JENIS = {f: ATTR[('f', f)].get('L1.12.JENIS') or txt('L1.12.JENIS', f=f) for f in FAS}

def open_bs():
    pers = (sum(sa('L2.E2.SALDO_BAHAN', m=m) for m in M) + sum(sa('L2.E2.SALDO_WIP', p=p) + sa('L2.E2.SALDO_JADI', p=p) +
            sa('L2.E2.PITA_SALDO', p=p) + sa('L2.E2.CUKAI_JADI_SALDO', p=p) - sa('L2.E2.CAD_NRV', p=p) for p in P))
    mka = sum(O['piut'].values()) - sum(O['ckpn'].values()) + pers + O['ump'] + sa('L1.12.PREPAID_SALDO')
    mkl = (O['ub'] + O['ul'] + sum(O['umj'].values()) + O['akr'] + sum(sa('L1.9.UTANG_THR', k=k) for k in K) + sum(O['ug'].values()) +
           sum(O['ubp'].values()) + sum(sa('L1.9.UTANG_BONUS', k=k) for k in K) + O['imb'] + O['pph'] + O['ppn'] + O['prov'] +
           sum(sa('L2.E2.UTANG_CUKAI', p=p) + sa('L2.E2.UTANG_PAJAK_ROKOK', p=p) for p in P))
    fa = sum(sa('L1.11.HARGA', a=a) - sa('L1.11.AKUM', a=a) + sa('L1.11.ADP', a=a) for a in A)
    rou = sum(sa('L1.12.ROU', l=l) for l in LSE)
    aset = O['kas'] + mka + fa + rou + O['ptg']
    liab = mkl + sum(O['pin'].values()) + sum(sa('L1.12.LIAB_SEWA', l=l) for l in LSE)
    ek = O['modal'] + O['sl'] + O['oci']
    return dict(mka=mka, mkl=mkl, aset=aset, liab=liab, ek=ek, pers=pers)
OPEN = open_bs()

R = {}
st = dict(kas=O['kas'], piut=dict(O['piut']), ckpn=dict(O['ckpn']), akr=O['akr'], ub=O['ub'], ul=O['ul'], imb=O['imb'], ppn=O['ppn'],
          pph=O['pph'], pin=dict(O['pin']), sl=O['sl'], oci=O['oci'], ptg=O['ptg'], prov=O['prov'], ump=O['ump'], umj=dict(O['umj']), modal=O['modal'],
          ug=dict(O['ug']), ubp=dict(O['ubp']), lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0),
          ucuk=sum(sa('L2.E2.UTANG_CUKAI', p=p) + sa('L2.E2.UTANG_PAJAK_ROKOK', p=p) for p in P))
prev = dict(mka=OPEN['mka'], mkl=OPEN['mkl'])
for t in T:
    D = DAYS[t]; I = IINF[t]; X = CO[('_', t)]
    neto_c = {c: sum(REV[(p, c, t)]['neto'] for p in P) for c in C}
    sel_c = {c: sum(REV[(p, c, t)]['sel'] for p in P) for c in C}
    kot = sum(REV[(p, c, t)]['kot'] for p in P for c in C)
    pot = sum(REV[(p, c, t)]['pot'] for p in P for c in C)
    ret = sum(REV[(p, c, t)]['ret'] for p in P for c in C)
    kl = sum(REV[(p, c, t)]['kl'] for p in P for c in C)
    pend = sum(neto_c.values())
    # beban pokok (K-37)
    hpp_p = sum(CO[(p, t)]['hpp'] for p in P); afk = sum(CO[(p, t)]['afk'] for p in P); idle = X['idle']
    bcuk = sum(CO[(p, t)]['bc_jual'] + CO[(p, t)]['bc_kel'] + CO[(p, t)]['bc_hapus'] for p in P)
    bnrv = sum(CO[(p, t)]['bnrv'] for p in P)
    hpp = hpp_p + idle + afk + bcuk + bnrv
    # beban penjualan (K-40..K-44, K-90)
    vol_c = {c: sum(VOL[(p, c, t)] for p in P) for c in C}
    kirim = sum(vol_c[c] * v('L1.8.KIRIM_UNIT', t, c=c) for c in C)
    komisi = sum(neto_c[c] * v('L1.8.KOMISI_PCT', t, c=c) for c in C)
    promosi = v('L1.8.PROMOSI_DASAR', t) * I
    listing = sum(v('L1.8.LISTING', t, c=c) for c in C)
    jual_kh = F(0)
    piut = {c: neto_c[c] * (1 + v('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN) * v('L1.14.DSO', t, c=c) / D for c in C}
    ckpn = {c: piut[c] * v('L1.14.CKPN_PCT', t, c=c) for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = sum(FA[(a, t)]['peny'] for a in A if FA[(a, t)]['tuj'] == 'JUAL') + sum(LS[(l, t)]['peny'] for l in LSE if LS[(l, t)]['tuj'] == 'JUAL')
    bj = kirim + komisi + promosi + listing + SD[('JUAL', t)]['tot'] + peny_jual + bck + jual_kh
    # beban umum (K-45)
    ga = {g: sum(v('L1.10.' + g + '_DASAR', t, d=d) for d in DEPT) * I for g in GA_IDS}
    ga_tot = sum(ga.values())
    peny_umum = sum(FA[(a, t)]['peny'] for a in A if FA[(a, t)]['tuj'] == 'UMUM') + sum(LS[(l, t)]['peny'] for l in LSE if LS[(l, t)]['tuj'] == 'UMUM')
    imbal = v('L1.9.IMBALAN_KERJA', t)
    bersama = v('L1.18.BIAYA_BERSAMA', t) * v('L1.18.PORSI_ENTITAS', t)
    bu = ga_tot + SD[('UMUM', t)]['tot'] + peny_umum + imbal + PP[t]['amort'] + bersama
    # lain-lain
    laba_lepas = sum(FA[(a, t)]['laba'] for a in A)
    prov_beban = v('L1.12.PROVISI_BEBAN', t)
    lain_in = v('L1.15.LAIN_LAIN', t)
    lain = laba_lepas + lain_in - prov_beban
    ebit = pend - hpp - bj - bu + lain
    peny_fa = sum(FA[(a, t)]['peny'] for a in A); peny_rou = sum(LS[(l, t)]['peny'] for l in LSE)
    peny_tot = peny_fa + peny_rou
    bunga_f = {f: st['pin'][f] * v('L1.12.BUNGA_PCT', t, f=f) / 12 for f in FAS}
    bunga_sewa = sum(LS[(l, t)]['bunga'] for l in LSE)
    pdpt_bunga = v('L1.15.PDPT_BUNGA', t)
    jaminan = X['jaminan']
    keu = sum(bunga_f.values()) + bunga_sewa + jaminan - pdpt_bunga
    lsp = ebit - keu
    # PPh (K-83..K-85)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += v('L1.13.KOREKSI', t)
    pkp = st['lsp_ytd'] + st['kor_ytd'] - v('L1.13.RUGI_FISKAL_AWAL')
    pph_ytd = max(F(0), pkp) * v('L1.13.TARIF_PPH')
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    ptg = v('L1.13.PAJAK_TANGGUHAN_SALDO', t) if raw('L1.13.PAJAK_TANGGUHAN_SALDO', t) is not None else st['ptg']
    bptg = st['ptg'] - ptg
    lb = lsp - pph - bptg
    oci = -v('L1.9.UKUR_ULANG', t)
    # PPN (K-80..K-82)
    dasar_k = sum((neto_c[c] + sel_c[c]) * v('L1.13.PORSI_KENA_PPN', t, c=c) for c in C)
    ppn_k = dasar_k * TPPN
    beli_b = sum(BH[(m, t)]['beli_rp'] for m in M)
    ovh_tunai = X['ovh_tunai']; energi = X['energi']
    dasar_lain = ga_tot + ovh_tunai + kirim + promosi + listing + jual_kh
    capex = sum(FA[(a, t)]['capex'] for a in A)
    pm = v('L1.13.PORSI_PPN_MASUKAN', t)
    ppn_m = (beli_b + dasar_lain + capex) * TPPN * pm
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph25, pph29 = v('L1.13.PPH25', t), v('L1.13.BAYAR_PPH29', t)
    pph_akhir = st['pph'] + pph - pph25 - pph29
    # modal kerja (K-90..K-96)
    ub = beli_b * (1 + TPPN * pm) * v('L1.14.DPO_BAHAN', t) / D
    ul = dasar_lain * (1 + TPPN * pm) * v('L1.14.DPO_LAIN', t) / D
    akr = (ga_tot + ovh_tunai) * v('L1.12.HARI_AKRUAL', t) / D
    imb = st['imb'] + imbal - v('L1.9.BAYAR_PESANGON', t) + v('L1.9.UKUR_ULANG', t)
    prov = st['prov'] + prov_beban - v('L1.12.PROVISI_PAKAI', t)
    ump = v('L1.14.UM_PEMASOK', t) if raw('L1.14.UM_PEMASOK', t) is not None else st['ump']
    umj = {c: (v('L1.14.UM_PELANGGAN', t, c=c) if raw('L1.14.UM_PELANGGAN', t, c=c) is not None else st['umj'][c]) for c in C}
    pers_b = sum(BH[(m, t)]['ev'] for m in M)
    pers_w = sum(CO[(p, t)]['wip1'] for p in P)
    pers_j = sum(CO[(p, t)]['fg1'] for p in P)
    pers_pita = sum(CO[(p, t)]['pv1'] for p in P)
    pers_cj = sum(CO[(p, t)]['cj1'] for p in P)
    cad_nrv = sum(CO[(p, t)]['keb'] for p in P)
    pers = pers_b + pers_w + pers_j + pers_pita + pers_cj - cad_nrv
    thr = sum(SD[(k, t)]['thr_ak'] for k in K); bon = sum(SD[(k, t)]['bon_ak'] for k in K)
    ug = sum(SD[(k, t)]['ug'] for k in K); ubp = sum(SD[(k, t)]['ub'] for k in K)
    ucuk = sum(CO[(p, t)]['ucuk'] for p in P); upr = sum(CO[(p, t)]['upr'] for p in P)
    mka = sum(piut.values()) - sum(ckpn.values()) + pers + ump + PP[t]['akhir']
    mkl = ub + ul + sum(umj.values()) + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + prov + ucuk + upr
    # arus kas (K-103)
    # pengukuran kembali menaikkan liabilitas imbalan (ikut kenaikan MK liab) tanpa lewat laba; penyesuaiannya = − ukur ulang (kosong di masukan ini)
    op = lb + peny_tot + bptg - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl']) - v('L1.9.UKUR_ULANG', t)
    hasil = sum(FA[(a, t)]['hasil'] for a in A)
    inv = hasil - capex
    cair = sum(v('L1.12.CAIR', t, f=f) for f in FAS if JENIS[f] == 'BERJANGKA')
    angs = sum(v('L1.12.ANGSURAN', t, f=f) for f in FAS if JENIS[f] == 'BERJANGKA')
    pokok_sewa = sum(LS[(l, t)]['pokok'] for l in LSE)
    setmod, div = v('L1.13.SETOR_MODAL', t), v('L1.13.DIVIDEN', t)
    fin0 = cair - angs - pokok_sewa + setmod - div
    kas_pre = st['kas'] + op + inv + fin0
    rvf = [f for f in FAS if JENIS[f] == 'REVOLVER'][0]
    kasmin = v('L1.12.KAS_MIN', t); plafon = v('L1.12.PLAFON', t, f=rvf)
    if kas_pre < kasmin: rv = min(kasmin - kas_pre, plafon - st['pin'][rvf])
    else: rv = -min(kas_pre - kasmin, st['pin'][rvf])
    fin = fin0 + rv; kas = kas_pre + rv
    pin = {}
    for f in FAS:
        if JENIS[f] == 'BERJANGKA': pin[f] = st['pin'][f] + v('L1.12.CAIR', t, f=f) - v('L1.12.ANGSURAN', t, f=f)
        else: pin[f] = st['pin'][f] + rv
    # kas metode langsung (pemeriksaan independen)
    sdm_kas = sum(SD[(k, t)]['gaji'] + SD[(k, t)]['upah_lu'] - (SD[(k, t)]['ug'] - st['ug'][k]) + SD[(k, t)]['bpjs'] -
                  (SD[(k, t)]['ub'] - st['ubp'][k]) + SD[(k, t)]['thr_bayar'] + SD[(k, t)]['bon_bayar'] for k in K)
    pungut_timbul = sum((CO[(p, t)]['tebus'] + PR[(p, t)]['jual'] * PKEL[p]) * NPITA[p] for p in P)
    cukai_kas = pungut_timbul - ((ucuk + upr) - st['ucuk'])
    refund_kas = sum(CO[(p, t)]['refund_rp'] for p in P)
    masuk = (sum(neto_c[c] * (1 + v('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN) for c in C) - (sum(piut.values()) - sum(st['piut'].values()))
             + (sum(umj.values()) - sum(st['umj'].values())) + hasil + pdpt_bunga + lain_in + refund_kas + cair + setmod + max(F(0), rv))
    # PPN atas selisih dasar hasil tembakau (K-16a) menaikkan saldo PPN tetapi tidak ditagih lewat piutang (K-90). Arus kas metode
    # tidak langsung (K-103) memperlakukan kenaikan saldo PPN itu sebagai kas masuk; agar metode langsung sebanding, suku ini ditambahkan.
    ppn_ht_tak_tagih = sum(sel_c[c] * v('L1.13.PORSI_KENA_PPN', t, c=c) for c in C) * TPPN
    masuk += ppn_ht_tak_tagih
    keluar = (beli_b * (1 + TPPN * pm) - (ub - st['ub']) + dasar_lain * (1 + TPPN * pm) - (ul - st['ul']) - (akr - st['akr'])
              + (ump - st['ump']) + komisi + sdm_kas + v('L1.9.BAYAR_PESANGON', t) + PP[t]['bayar'] + capex * (1 + TPPN * pm)
              + sum(LS[(l, t)]['bayar'] for l in LSE) + sum(bunga_f.values()) + angs + setor + pph25 + pph29 + div + bersama
              + v('L1.12.PROVISI_PAKAI', t) + cukai_kas + jaminan + max(F(0), -rv))
    kas_langsung = st['kas'] + masuk - keluar
    # neraca (K-102)
    fa_h = sum(FA[(a, t)]['h'] for a in A); fa_ak = sum(FA[(a, t)]['ak'] for a in A); adp = sum(FA[(a, t)]['adp'] for a in A)
    rou = sum(LS[(l, t)]['rou'] for l in LSE); liab_sewa = sum(LS[(l, t)]['liab'] for l in LSE)
    sl = st['sl'] + lb - div
    akum_oci = st['oci'] + oci
    aset = kas + mka + (fa_h - fa_ak) + adp + rou + ptg
    liab = mkl + sum(pin.values()) + liab_sewa
    modal = st['modal'] + setmod
    ek = modal + sl + akum_oci
    R[t] = dict(neto_c=neto_c, sel_c=sel_c, kot=kot, pot=pot, ret=ret, kl=kl, pend=pend, hpp_p=hpp_p, afk=afk, idle=idle, bcuk=bcuk,
                bnrv=bnrv, hpp=hpp, vol_c=vol_c, kirim=kirim, komisi=komisi, promosi=promosi, listing=listing, piut=piut, ckpn=ckpn,
                bck=bck, peny_jual=peny_jual, bj=bj, ga=ga, ga_tot=ga_tot, peny_umum=peny_umum, imbal=imbal, bu=bu, laba_lepas=laba_lepas,
                lain_in=lain_in, lain=lain, ebit=ebit, peny_fa=peny_fa, peny_rou=peny_rou, peny_tot=peny_tot, ebitda=ebit + peny_tot,
                bunga_f=bunga_f, bunga_sewa=bunga_sewa, pdpt_bunga=pdpt_bunga, jaminan=jaminan, keu=keu, lsp=lsp, pkp=pkp,
                pph_ytd=pph_ytd, pph=pph, bptg=bptg, ptg=ptg, lb=lb, oci=oci, dasar_k=dasar_k, ppn_k=ppn_k, beli_b=beli_b,
                ovh_tunai=ovh_tunai, energi=energi, dasar_lain=dasar_lain, capex=capex, ppn_m=ppn_m, setor=setor, ppn_awal=st['ppn'],
                ppn_akhir=ppn_akhir, pph_awal=st['pph'], pph25=pph25, pph29=pph29, pph_akhir=pph_akhir, ub=ub, ul=ul, akr=akr, imb=imb,
                prov=prov, ump=ump, umj=umj, pers_b=pers_b, pers_w=pers_w, pers_j=pers_j, pers_pita=pers_pita, pers_cj=pers_cj,
                cad_nrv=cad_nrv, pers=pers, thr=thr, bon=bon, ug=ug, ubp=ubp, ucuk=ucuk, upr=upr, mka=mka, mkl=mkl,
                mka0=prev['mka'], mkl0=prev['mkl'], op=op, hasil=hasil, inv=inv, cair=cair, angs=angs, pokok_sewa=pokok_sewa,
                div=div, setmod=setmod, fin0=fin0, kas_pre=kas_pre, rv=rv, fin=fin, kas0=st['kas'], kas=kas, kas_langsung=kas_langsung,
                masuk=masuk, keluar=keluar, fa_h=fa_h, fa_ak=fa_ak, adp=adp, rou=rou, liab_sewa=liab_sewa, pin=pin, pin0=dict(st['pin']),
                sl=sl, sl0=st['sl'], akum_oci=akum_oci, aset=aset, liab=liab, ek=ek, prepaid=PP[t]['akhir'], sdm_kas=sdm_kas,
                cukai_kas=cukai_kas, refund_kas=refund_kas, kasmin=kasmin, modal=modal, ppn_ht_tak_tagih=ppn_ht_tak_tagih)
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, pin=pin, sl=sl, oci=akum_oci,
              ptg=ptg, prov=prov, ump=ump, umj=umj, ug={k: SD[(k, t)]['ug'] for k in K}, ubp={k: SD[(k, t)]['ub'] for k in K},
              ucuk=ucuk + upr, modal=modal)
    prev = dict(mka=mka, mkl=mkl)

# ------------------------------------------------------------------ pemeriksaan
CHECK = []
for t in T:
    x = R[t]
    CHECK.append((t, x['aset'] - x['liab'] - x['ek'], x['kas'] - x['kas_langsung'], x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']))

if __name__ == '__main__':
    print('neraca pembuka: aset - liab - ekuitas =', float(OPEN['aset'] - OPEN['liab'] - OPEN['ek']))
    print('tb_awal jumlah =', float(sum(TB0.values())))
    for c in CHECK: print(c[0], 'A-L-E', float(c[1]), 'kas tdk langsung - langsung', float(c[2]), 'kas identitas', float(c[3]))
    for t in T:
        print(t, 'hk', HK[t], 'util', {s: round(float(CAP[t]['util'][s]), 4) for s in S}, 'fs', float(CAP[t]['fs']),
              'shift', {s: int(CAP[t]['shift'][s]) for s in S}, 'LB', float(R[t]['lb']), 'kas', float(R[t]['kas']), 'rv', float(R[t]['rv']))
