# Hitung tangan KUNCI PRD-57 (penyusun kunci), langsung dari KEBIJAKAN.md PRD-57 dan masukan/ yang sudah ditetapkan.
# Tidak membaca registry, rumus, mesin, atau keluaran mesin. Presisi penuh (Fraction); pembulatan hanya saat menulis.
# Lapis umum disesuaikan dari pola skenario_prd01/hitung.py; bagian B-E (hulu migas) ditulis baru dari KEBIJAKAN PRD-57.
import csv
from fractions import Fraction as F

OUT = '/home/claude/backtest/PRD-57'
MAS = OUT + '/masukan'

def rd(path): return list(csv.DictReader(open(path, encoding='utf-8')))

PER = rd(MAS + '/periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}

# ------------------------------------------------------------------ baca isian
ISI = {}
for r in rd(MAS + '/isian.csv'):
    ISI.setdefault((r['id'], r['indeks']), {})[r['periode']] = r['nilai']
def raw(id_, idx='', t='*'):
    d = ISI.get((id_, idx))
    if not d: return None
    if t in d: return d[t]
    return d.get('*')
def g(id_, idx='', t='*'):
    v = raw(id_, idx, t)
    return F(0) if v in (None, '') else F(v)
def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())
SA = {}
for r in rd(MAS + '/saldo_awal.csv'): SA[(r['id'], r['indeks'])] = F(r['nilai'])
def s0(id_, idx=''): return SA.get((id_, idx), F(0))
TB0 = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}

ANG = rd(MAS + '/anggota.csv')
def mem(d): return [r['anggota'] for r in ANG if r['dimensi'] == d]
P, C, S, M, J, G, K = mem('p'), mem('c'), mem('s'), mem('m'), mem('j'), mem('g'), mem('k')
A, L_, FAS = mem('a'), mem('l'), mem('f')
DEPT = mem('d')[0]
MINYAK, GAS = 'minyak mentah', 'gas bumi'
S_ANGKAT, S_FAS = S[0], S[1]
KIMIA, JASA = 'bahan kimia produksi', 'jasa angkat dan perawatan sumur'
SEWA = L_[0]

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

# ------------------------------------------------------------------ indeks dan skenario (K-05, K-07, K-08)
IINF, IUPAH = {}, {}
a_, b_ = F(1), F(1)
for t in T:
    a_ *= 1 + g('L1.1.INFLASI', '', t); b_ *= 1 + g('L1.1.NAIK_UPAH', '', t); IINF[t] = a_; IUPAH[t] = b_
HK = {t: DAYS[t] - g('L1.1.HARI_LIBUR', '', t) for t in T}
SKV = {t: g('L1.17.SKEN_VOL', '', t) for t in T}
SKH = {t: g('L1.17.SKEN_HARGA', '', t) for t in T}
SKB = {t: g('L1.17.SKEN_BAHAN', '', t) for t in T}
SKE = {t: g('L1.17.SKEN_ENERGI', '', t) for t in T}
SKU = {t: g('L1.17.SKEN_UPAH', '', t) for t in T}
KURS = {t: g('L1.1.KURS', '', t) for t in T}

# ------------------------------------------------------------------ B. produksi, hak, lifting, harga, pendapatan, royalti
HP = {t: g('L3.PRD57.HAK_PARTISIPASI', '', t) for t in T}
PB = {t: {} for t in T}
idx_turun = {p: F(1) for p in P}; idx_esk = {p: F(1) for p in P}
for t in T:
    for p in P:
        idx_turun[p] *= 1 + g('L3.PRD57.TURUN_BULANAN', ix(p=p), t)
        idx_esk[p] *= 1 + g('L3.PRD57.ESK_HARGA', ix(p=p), t)
        laju = g('L3.PRD57.LAJU_AWAL', ix(p=p), t); tamb = g('L3.PRD57.TAMBAH_LAJU', ix(p=p), t)
        lap = (laju * idx_turun[p] + tamb) * DAYS[t] * (1 + SKV[t])
        ent = lap * HP[t]
        konv = g('L3.PRD57.KONV_BOE', ix(p=p), t)
        boe = ent / konv if konv else F(0)
        usd = g('L3.PRD57.HARGA_REF_USD', ix(p=p), t)
        href_rp = usd * idx_esk[p] * KURS[t] * (1 + SKH[t])
        # K-11
        ftp = g('L3.PRD57.FTP_PCT', '', t) * ent
        a_pulih = g('L3.PRD57.BIAYA_PULIH_RP', '', t) * g('L3.PRD57.ALOK_PULIH', ix(p=p), t) / href_rp if href_rp else F(0)
        b_pulih = g('L3.PRD57.BATAS_PULIH_PCT', '', t) * (ent - ftp)
        pulih = min(a_pulih, b_pulih)
        ekui = max(F(0), ent - ftp - pulih)
        hak_bh = pulih + g('L3.PRD57.BAGIAN_KONTR_FTP', '', t) * ftp + g('L3.PRD57.BAGIAN_KONTR_EKUITAS', '', t) * ekui
        hak_gs = (g('L3.PRD57.BAGIAN_DASAR_GS', ix(p=p), t) + g('L3.PRD57.KOMPONEN_GS', ix(p=p), t)) * ent
        w_gs = g('L3.PRD57.BOBOT_GS', '', t)
        hak = (1 - w_gs) * hak_bh + w_gs * hak_gs
        # K-14
        dom = g('L3.PRD57.HARGA_DOMESTIK_USD', ix(p=p), t)
        dmo = g('L3.PRD57.DMO_PCT', ix(p=p), t) * max(F(0), 1 - dom / (usd * idx_esk[p])) if usd * idx_esk[p] else F(0)
        PB[t][p] = dict(itn=idx_turun[p], ies=idx_esk[p], laju=laju, tamb=tamb, lap=lap, ent=ent, konv=konv, boe=boe, usd=usd,
                        href_rp=href_rp, ftp=ftp, a_pulih=a_pulih, b_pulih=b_pulih, pulih=pulih, ekui=ekui, hak_bh=hak_bh,
                        hak_gs=hak_gs, hak=hak, dom=dom, dmo=dmo)
    # K-12, K-13, K-15
    rev = {}
    for p in P:
        x = PB[t][p]
        for c in C:
            share = g('L3.PRD57.SHARE_KANAL', ix(p=p, c=c), t); dev = g('L3.PRD57.DEV_LIFT', ix(c=c), t)
            premi = g('L3.PRD57.PREMI_KANAL', ix(p=p, c=c), t)
            hreal = x['usd'] * x['ies'] * KURS[t] * (1 + premi)
            hjual = hreal * (1 + SKH[t])
            lift = x['hak'] * share * (1 + dev)
            kot = lift * hjual
            kl = kot * x['dmo']
            vhak = x['hak'] * share * hjual * (1 - x['dmo'])
            rev[(p, c)] = dict(share=share, dev=dev, premi=premi, hreal=hreal, hjual=hjual, lift=lift, kot=kot, kl=kl,
                               neto=kot - kl, vhak=vhak)
    PB[t]['_rev'] = rev
# K-16 posisi kontrak per jalur
KT = {t: {} for t in T}
ak_b = {c: s0('L2.E3.SALDO_ASET_KONTRAK', ix(c=c)) for c in C}
lk_b = {c: s0('L2.E3.SALDO_LIAB_KONTRAK', ix(c=c)) for c in C}
for t in T:
    rev = PB[t]['_rev']
    for c in C:
        neto = sum(rev[(p, c)]['neto'] for p in P)
        vhak = sum(rev[(p, c)]['vhak'] for p in P)
        adj = vhak - neto
        pos = ak_b[c] - lk_b[c] + adj
        ak1, lk1 = (pos, F(0)) if pos > 0 else (F(0), -pos)
        KT[t][c] = dict(neto=neto, vhak=vhak, adj=adj, ak0=ak_b[c], lk0=lk_b[c], pos=pos, ak=ak1, lk=lk1)
        ak_b[c], lk_b[c] = ak1, lk1
# K-18 royalti
ROY = {}
roy_b = s0('L2.E3.SALDO_UTANG_ROYALTI')
for t in T:
    per_p = {p: (g('L3.PRD57.TARIF_ROYALTI', ix(p=p), t) + g('L3.PRD57.TARIF_PUNGUTAN', ix(p=p), t)) *
                g('L3.PRD57.REZIM_NON_BH', ix(p=p), t) * PB[t][p]['hak'] * PB[t][p]['href_rp'] for p in P}
    beban = sum(per_p.values())
    akhir = beban * g('L3.PRD57.HARI_BAYAR_ROY', '', t) / DAYS[t]
    ROY[t] = dict(per_p=per_p, beban=beban, awal=roy_b, akhir=akhir, bayar=roy_b + beban - akhir)
    roy_b = akhir

# ------------------------------------------------------------------ C. fasilitas, rendemen, rencana produksi engine
LIFT = {t: {p: sum(PB[t]['_rev'][(p, c)]['lift'] for c in C) for p in P} for t in T}
REND = {(p, s): (g('L2.E3.REND_PCT', ix(p=p, s=s)) or F(1)) for p in P for s in S}
JM = {(p, s): g('L3.PRD57.JAM_FAS_UNIT', ix(p=p, s=s)) for p in P for s in S}
JO = {(p, s): g('L2.E3.JAM_ORANG_UNIT', ix(p=p, s=s)) for p in P for s in S}
PR = {t: {} for t in T}
for p in P:
    awal = s0('L2.E3.STOK_JADI_UNIT', ix(p=p))
    for i, t in enumerate(T):
        dio = g('L3.PRD57.DIO_STOK', ix(p=p), t)
        nxt = LIFT[nxt_t(i)][p]
        target = nxt * dio / DAYS[t]
        prod = max(F(0), LIFT[t][p] + target - awal)
        akhir = awal + prod - LIFT[t][p]
        uin, uout = {}, {}
        x = prod
        for s in reversed(S):
            uout[s] = x; uin[s] = x / REND[(p, s)]; x = uin[s]
        PR[t][p] = dict(awal=awal, jual=LIFT[t][p], nxt=nxt, dio=dio, target=target, prod=prod, akhir=akhir, uin=uin, uout=uout)
        awal = akhir
CAP = {}
for t in T:
    avail = {}
    for s in S:
        avail[s] = (HK[t] * g('L3.PRD57.SHIFT_FAS', ix(s=s), t) * g('L3.PRD57.JAM_SHIFT_FAS', ix(s=s), t) *
                    g('L3.PRD57.LINI_FAS', ix(s=s), t) * (1 - g('L3.PRD57.HENTI_FAS', ix(s=s), t)))
    jm_s = {s: sum(PR[t][p]['uin'][s] * JM[(p, s)] for p in P) for s in S}
    jo_s = {s: sum(PR[t][p]['uin'][s] * JO[(p, s)] for p in P) for s in S}
    util = {s: (jm_s[s] / avail[s] if avail[s] else F(0)) for s in S}
    umax = max(util.values())
    kapn = g('L3.PRD57.KAP_NORMAL_FAS', '', t)
    fs = min(F(1), umax / kapn)
    jm_p = {p: sum(PR[t][p]['uin'][s] * JM[(p, s)] for s in S) for p in P}
    jo_p = {p: sum(PR[t][p]['uin'][s] * JO[(p, s)] for s in S) for p in P}
    CAP[t] = dict(avail=avail, jm_s=jm_s, jo_s=jo_s, util=util, umax=umax, kapn=kapn, fs=fs, jm_p=jm_p, jo_p=jo_p,
                  jm_tot=sum(jm_p.values()), jo_tot=sum(jo_p.values()))

# ------------------------------------------------------------------ D. bahan dan energi
RESEP = {(p, KIMIA): g('L3.PRD57.RESEP_KIMIA', ix(p=p)) for p in P}
RESEP.update({(p, JASA): g('L3.PRD57.RESEP_JASA', ix(p=p)) for p in P})
USE = {t: {(p, m): PR[t][p]['prod'] * RESEP[(p, m)] for p in P for m in M} for t in T}
def harga_bahan(m, t):
    base = g('L3.PRD57.HARGA_KIMIA', '', t) if m == KIMIA else g('L3.PRD57.TARIF_JASA', '', t)
    return base * (1 + SKB[t])
BH = {t: {} for t in T}
for m in M:
    sq, sv = s0('L2.E3.STOK_UNIT', ix(m=m)), s0('L2.E3.SALDO_BAHAN', ix(m=m))
    for i, t in enumerate(T):
        use = sum(USE[t][(p, m)] for p in P)
        use_n = sum(USE[nxt_t(i)][(p, m)] for p in P)
        dio = g('L2.E3.DIO_BAHAN', ix(m=m), t)
        target = use_n * dio / DAYS[t]
        beli = max(F(0), use + target - sq)
        h = harga_bahan(m, t)
        beli_rp = beli * h
        avg = (sv + beli_rp) / (sq + beli) if (sq + beli) else F(0)
        use_rp = use * avg
        BH[t][m] = dict(sq=sq, sv=sv, use=use, use_n=use_n, dio=dio, target=target, beli=beli, h=h, beli_rp=beli_rp, avg=avg,
                        use_rp=use_rp, eq=sq + beli - use, ev=sv + beli_rp - use_rp)
        sq, sv = sq + beli - use, sv + beli_rp - use_rp
EN_CELL = {}   # (p, s, j) -> pemakaian per satuan masuk
for p in P:
    EN_CELL[(p, S_ANGKAT, 'listrik fasilitas')] = g('L3.PRD57.LISTRIK_UNIT', ix(p=p))
    EN_CELL[(p, S_FAS, 'gas bakar fasilitas')] = g('L3.PRD57.GAS_BAKAR_UNIT', ix(p=p))
def harga_energi(j, t):
    return g('L3.PRD57.HARGA_LISTRIK', '', t) if j == 'listrik fasilitas' else g('L3.PRD57.HARGA_GAS_BAKAR', '', t)

# ------------------------------------------------------------------ aset tetap, sewa, prepaid (K-60..K-65)
AS = {}
for a in A:
    AS[a] = dict(tuj=raw('L1.11.TUJUAN', ix(a=a)), umur=int(g('L1.11.UMUR', ix(a=a))), sisa=g('L1.11.NILAI_SISA', ix(a=a)),
                 tgl=raw('L1.11.TGL', ix(a=a)), h0=s0('L1.11.HARGA', ix(a=a)), ak0=s0('L1.11.AKUM', ix(a=a)),
                 adp0=s0('L1.11.ADP', ix(a=a)), siap=raw('L1.11.BULAN_SIAP', ix(a=a)), lepas=raw('L1.11.BULAN_LEPAS', ix(a=a)))
FA = {t: {} for t in T}
for a in A:
    z = AS[a]
    harga, akum, adp = z['h0'], z['ak0'], z['adp0']
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=g('L1.11.CAPEX', ix(a=a), t) if raw('L1.11.CAPEX', ix(a=a), t) else F(0),
                 peny=F(0), lepas_h=F(0), lepas_ak=F(0), hasil=F(0), laba=F(0), pindah=F(0))
        if ('L1.11.HASIL_JUAL', ix(a=a)) in ISI and t in ISI[('L1.11.HASIL_JUAL', ix(a=a))]:
            d['hasil'] = F(ISI[('L1.11.HASIL_JUAL', ix(a=a))][t])
        adp += d['capex']
        if z['siap'] == t:
            d['pindah'] = adp; harga += adp; adp = F(0)
        if z['lepas'] == t:
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum)
            harga, akum = F(0), F(0)
        else:
            start = z['tgl'] if z['tgl'] else z['siap']
            if harga > 0 and start and mi(t) >= mi(start) and mi(t) < mi(start) + z['umur']:
                d['peny'] = (harga - z['sisa']) / z['umur']
                akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=z['tuj'])
        FA[t][a] = d
# CAPEX diisi per bulan (bukan '*'): pastikan tidak ada nilai '*' yang terbaca sebagai semua bulan
for a in A:
    assert '*' not in ISI.get(('L1.11.CAPEX', ix(a=a)), {}), a
SEWA_MULAI = raw('L1.12.MULAI_SEWA', ix(l=SEWA)); SEWA_MASA = int(g('L1.12.MASA_SEWA', ix(l=SEWA)))
SEWA_DISK = g('L1.12.DISKONTO', ix(l=SEWA)); SEWA_TUJ = raw('L1.12.TUJUAN_SEWA', ix(l=SEWA))
r_ = SEWA_DISK / 12
LS = {}
liab, rou = s0('L1.12.LIAB_SEWA', ix(l=SEWA)), s0('L1.12.ROU', ix(l=SEWA))
for t in T:
    bayar_t = g('L1.12.BAYAR_SEWA', ix(l=SEWA), t) if t in ISI.get(('L1.12.BAYAR_SEWA', ix(l=SEWA)), {}) else F(0)
    d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0), pv=F(0))
    if mi(t) >= mi(SEWA_MULAI) and mi(t) < mi(SEWA_MULAI) + SEWA_MASA:
        pv = bayar_t * (1 - (1 + r_) ** (-SEWA_MASA)) / r_ * (1 + r_)
        d['pv'] = pv
        if t == SEWA_MULAI:
            d['tambah'] = pv; liab += pv; rou += pv
        else:
            d['bunga'] = liab * r_; liab += d['bunga']
        d['bayar'] = bayar_t; liab -= bayar_t
        d['peny'] = pv / SEWA_MASA; rou -= d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
    LS[t] = d
PP = {}
pre0 = s0('L1.12.PREPAID_SALDO'); pre = pre0
MASA_MANFAAT = int(g('L1.12.MASA_MANFAAT')); SISA_AWAL = g('L1.12.SISA_MASA_AWAL')
cic_awal = pre0 / (SISA_AWAL if SISA_AWAL else MASA_MANFAAT)
sisa_awal = pre0
PREPAID_BAYAR = {t: F(v) for t, v in ISI.get(('L1.12.PREPAID_BAYAR', ''), {}).items()}
for t in T:
    am_awal = min(cic_awal, sisa_awal); sisa_awal -= am_awal
    amort = am_awal
    for tb, v in PREPAID_BAYAR.items():
        if mi(t) >= mi(tb) and mi(t) < mi(tb) + MASA_MANFAAT: amort += v / MASA_MANFAAT
    bayar = PREPAID_BAYAR.get(t, F(0))
    PP[t] = dict(awal=pre, bayar=bayar, amort=amort, am_awal=am_awal, akhir=pre + bayar - amort)
    pre = PP[t]['akhir']

# ------------------------------------------------------------------ SDM (K-50..K-58)
SD = {t: {} for t in T}
thr_b = {k: s0('L1.9.UTANG_THR', ix(k=k)) for k in K}; bon_b = {k: s0('L1.9.UTANG_BONUS', ix(k=k)) for k in K}
BULAN_THR, BULAN_BONUS = int(g('L1.9.BULAN_THR')), int(g('L1.9.BULAN_BONUS'))
for t in T:
    nmon = int(t[-2:])
    for k in K:
        hc = g('L1.9.HC_DASAR', ix(k=k), t) + g('L1.9.HC_KHUSUS', ix(k=k), t)
        dasar = (g('L1.9.GAJI_POKOK', ix(k=k), t) + g('L1.9.TUNJANGAN', ix(k=k), t)) * IUPAH[t] * (1 + SKU[t])
        gaji = hc * dasar * (1 + g('L1.9.LEMBUR_PCT', ix(k=k), t))
        upah_hb = F(0)   # K-52: kedua tahap BULANAN, tanpa shift tambahan
        thr = hc * dasar * g('L1.9.FAKTOR_THR', ix(k=k), t) / 12
        bon = hc * dasar * g('L1.9.FAKTOR_BONUS', ix(k=k), t) / 12
        def bp(tarif, batas):
            b = g(batas, '', t)
            return hc * (min(dasar, b) if b else dasar) * g(tarif, '', t)
        kes = bp('L1.9.TARIF_KES', 'L1.9.BATAS_KES'); jht = bp('L1.9.TARIF_JHT', 'L1.9.BATAS_JHT')
        jkk = bp('L1.9.TARIF_JKK', 'L1.9.BATAS_JKK'); jkm = bp('L1.9.TARIF_JKM', 'L1.9.BATAS_JKM')
        jp = bp('L1.9.TARIF_JP', 'L1.9.BATAS_JP')
        bpjs = kes + jht + jkk + jkm + jp
        thr_aw = thr_b[k]; thr_bayar = thr_aw + thr if nmon == BULAN_THR else F(0); thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]; bon_bayar = bon_aw + bon if nmon == BULAN_BONUS else F(0); bon_b[k] = bon_aw + bon - bon_bayar
        tot = gaji + upah_hb + thr + bon + bpjs
        ug = (gaji + upah_hb) * g('L1.9.HARI_BAYAR_GAJI', '', t) / DAYS[t]
        ub = bpjs * g('L1.9.HARI_BAYAR_BPJS', '', t) / DAYS[t]
        SD[t][k] = dict(hc=hc, dasar=dasar, gaji=gaji, upah_hb=upah_hb, thr=thr, bon=bon, kes=kes, jht=jht, jkk=jkk, jkm=jkm,
                        jp=jp, bpjs=bpjs, tot=tot, ug=ug, ub=ub, thr_aw=thr_aw, thr_bayar=thr_bayar, thr_ak=thr_b[k],
                        bon_aw=bon_aw, bon_bayar=bon_bayar, bon_ak=bon_b[k])

# ------------------------------------------------------------------ E. pool, biaya produksi, barang jadi (K-28..K-35)
POOL_VAR = {gg: g('L2.E3.POOL_VAR_PCT', ix(g=gg)) for gg in G}
LUAS = {p: g('L2.E3.LUAS_PRODUK', ix(p=p)) for p in P}
HARI_WIP = {p: g('L2.E3.HARI_WIP', ix(p=p)) for p in P}
TARIF_GERAK = {'listrik pabrik': g('L2.E3.POOL_LISTRIK_TARIF'), 'air dan utilitas': g('L2.E3.POOL_AIR_TARIF'),
               'pemeliharaan mesin': g('L2.E3.POOL_PEML_MESIN_TARIF')}
CO = {t: {} for t in T}
wip_b = {p: s0('L2.E3.SALDO_WIP', ix(p=p)) for p in P}
fgv_b = {p: s0('L2.E3.SALDO_JADI', ix(p=p)) for p in P}
for t in T:
    I = IINF[t]; cap = CAP[t]; pb = g('L2.E3.PORSI_BERSAMA', '', t)
    en = {}
    for p in P:
        d = {}
        for (pp, s, j), q in EN_CELL.items():
            if pp == p: d[(s, j)] = PR[t][p]['uin'][s] * q * harga_energi(j, t) * I * (1 + SKE[t])
        en[p] = dict(rinci=d, tot=sum(d.values()))
    peny_pabrik = sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == 'PABRIK') + (LS[t]['peny'] if SEWA_TUJ == 'PABRIK' else 0)
    perawatan = g('L3.PRD57.PERAWATAN_TOTAL', '', t); kpct = g('L3.PRD57.KAPITAL_PCT', '', t)
    peml_beban = perawatan * (1 - kpct)
    pool = {'SDM tidak langsung': SD[t]['TIDAK_LANGSUNG']['tot'] * pb, 'staf pabrik': SD[t]['STAF_PABRIK']['tot'] * pb,
            'penyusutan pabrik': peny_pabrik * pb,
            'listrik pabrik': g('L3.PRD57.LISTRIK_FAS', '', t) * I * (1 + SKE[t]),
            'air dan utilitas': g('L2.E3.POOL_AIR_DASAR', '', t) * I,
            'pemeliharaan mesin': peml_beban * I,
            'pemeliharaan bangunan': g('L2.E3.POOL_PEML_BANG_DASAR', '', t) * I,
            'rumah tangga pabrik': g('L3.PRD57.KEAMANAN_LOKASI', '', t) * I,
            'mutu dan sanitasi': g('L3.PRD57.UJI_METER', '', t) * I,
            'asuransi pabrik': g('L3.PRD57.ASURANSI_ASET', '', t) * I}
    gerak = {gg: TARIF_GERAK[gg] * cap['jm_tot'] * I * ((1 + SKE[t]) if gg == 'listrik pabrik' else 1) for gg in TARIF_GERAK}
    gerak_tot = sum(gerak.values())
    ovh_gerak = {p: gerak_tot * cap['jm_p'][p] / cap['jm_tot'] for p in P}
    basis = {}
    for gg in G:
        if gg in ('SDM tidak langsung', 'staf pabrik', 'rumah tangga pabrik'): basis[gg] = cap['jo_p']
        elif gg == 'pemeliharaan bangunan': basis[gg] = dict(LUAS)
        elif gg == 'mutu dan sanitasi': basis[gg] = {p: PR[t][p]['prod'] for p in P}
        else: basis[gg] = cap['jm_p']
    var = {gg: pool[gg] * POOL_VAR[gg] for gg in G}
    tet = {gg: pool[gg] - var[gg] for gg in G}
    serap = {gg: tet[gg] * cap['fs'] for gg in G}
    idle = sum(tet[gg] - serap[gg] for gg in G)
    for gg in G:
        assert sum(basis[gg].values()) != 0
    alok = {p: {gg: (var[gg] + serap[gg]) * basis[gg][p] / sum(basis[gg].values()) for gg in G} for p in P}
    Lg = SD[t]['LANGSUNG']
    upah = {p: Lg['tot'] * pb * cap['jo_p'][p] / cap['jo_tot'] for p in P}
    for p in P:
        bahan_m = {m: USE[t][(p, m)] * BH[t][m]['avg'] for m in M}
        bahan = sum(bahan_m.values())
        ovh_alok = sum(alok[p].values())
        ovh = ovh_alok + ovh_gerak[p]
        biaya = bahan + upah[p] + en[p]['tot'] + ovh
        wip1 = biaya * HARI_WIP[p] / DAYS[t]
        sel = biaya + wip_b[p] - wip1
        r = PR[t][p]
        den = r['awal'] + r['prod']
        cpp = (fgv_b[p] + sel) / den if den else F(0)
        hpp = r['jual'] * cpp
        fg1 = fgv_b[p] + sel - hpp
        CO[t][p] = dict(bahan=bahan, bahan_m=bahan_m, upah=upah[p], en=en[p], ovh=ovh, ovh_alok=ovh_alok, ovh_gerak=ovh_gerak[p],
                        alok=alok[p], biaya=biaya, wip0=wip_b[p], wip1=wip1, sel=sel, fg0=fgv_b[p], cpp=cpp, hpp=hpp, fg1=fg1)
        wip_b[p] = wip1; fgv_b[p] = fg1
    CO[t]['_'] = dict(pool=pool, gerak=gerak, gerak_tot=gerak_tot, var=var, tet=tet, serap=serap, idle=idle, basis=basis,
                      peny_pabrik=peny_pabrik, perawatan=perawatan, peml_beban=peml_beban, kapital=perawatan * kpct)

# ------------------------------------------------------------------ K-39 aset minyak dan gas, K-39a provisi, K-39b mitra
EG = {}
ee, aid, dep = s0('L3.PRD57.SALDO_EE'), s0('L3.PRD57.SALDO_AID'), s0('L3.PRD57.SALDO_DEPL')
aset_e = s0('L2.E3.SALDO_ASET_LAIN')
prov = s0('L2.E3.SALDO_PROVISI_LAIN')
for t in T:
    c_ = CO[t]['_']
    eksp = g('L3.PRD57.BIAYA_EKSPLORASI', '', t)
    sumur = (g('L3.PRD57.HARI_BOR', '', t) + g('L3.PRD57.HARI_NPT', '', t)) * g('L3.PRD57.TARIF_RIG', '', t) + g('L3.PRD57.JASA_MATERIAL_SUMUR', '', t)
    fasil = g('L3.PRD57.CAPEX_FASILITAS', '', t)
    kapital = c_['kapital']
    capex = eksp + sumur + fasil + kapital
    hapus = g('L3.PRD57.HAPUS_SUMUR', '', t); p_ee = g('L3.PRD57.PINDAH_EE', '', t); p_aid = g('L3.PRD57.PINDAH_AID', '', t)
    ee1 = ee + eksp - hapus - p_ee
    aid1 = aid + sumur - p_aid
    cad = sum(g('L3.PRD57.CAD_DEV_AWAL', ix(p=p), t) for p in P)
    boe = sum(PB[t][p]['boe'] for p in P)
    tambah_depl = p_ee + p_aid + fasil + kapital
    tarif = (dep + tambah_depl) / cad
    depl = tarif * boe
    npulih = raw('L3.PRD57.NILAI_PULIH', '', t)
    imp = F(0) if npulih in (None, '') else max(F(0), aset_e + capex - depl - hapus - F(npulih))
    beban = depl + hapus + imp
    dep1 = dep + tambah_depl - depl - imp
    aset1 = aset_e + capex - beban
    # provisi
    est_nk = g('L3.PRD57.ESTIMASI_BONGKAR', '', t) * g('L3.PRD57.FAKTOR_NK', '', t)
    tambah_boe = max(F(0), est_nk - prov) / cad
    tambah = tambah_boe * boe
    akresi = prov * g('L3.PRD57.TARIF_AKRESI', '', t)
    real = g('L3.PRD57.REALISASI_BONGKAR', '', t)
    prov1 = prov + tambah + akresi - real
    # mitra
    biaya_sendiri = sum(CO[t][p]['biaya'] for p in P) + capex
    mitra = biaya_sendiri * (1 - HP[t]) / HP[t]
    tagih = mitra * (1 - g('L3.PRD57.CASH_CALL_PCT', '', t))
    piut_tal = tagih * g('L3.PRD57.HARI_TAGIH_MITRA', '', t) / DAYS[t]
    EG[t] = dict(eksp=eksp, sumur=sumur, fasil=fasil, kapital=kapital, capex=capex, hapus=hapus, p_ee=p_ee, p_aid=p_aid,
                 ee0=ee, ee=ee1, aid0=aid, aid=aid1, dep0=dep, dep=dep1, cad=cad, boe=boe, tambah_depl=tambah_depl, tarif=tarif,
                 depl=depl, imp=imp, beban=beban, aset0=aset_e, aset=aset1, est_nk=est_nk, prov0=prov, tambah_boe=tambah_boe,
                 tambah=tambah, akresi=akresi, real=real, prov=prov1, biaya_sendiri=biaya_sendiri, mitra=mitra, tagih=tagih,
                 piut_tal=piut_tal)
    ee, aid, dep, aset_e, prov = ee1, aid1, dep1, aset1, prov1

# ------------------------------------------------------------------ lapis umum: laporan, modal kerja, kas
C_DSO = {c: g('L1.14.DSO', ix(c=c)) for c in C}
C_CKPN = {c: g('L1.14.CKPN_PCT', ix(c=c)) for c in C}
PKENA = {c: g('L1.13.PORSI_KENA_PPN', ix(c=c)) for c in C}
TPPN, PMASUK, TPPH = g('L1.13.TARIF_PPN'), g('L1.13.PORSI_PPN_MASUKAN'), g('L1.13.TARIF_PPH')
GA_ID = ['L1.10.SEWA_KANTOR_DASAR', 'L1.10.UTIL_KANTOR_DASAR', 'L1.10.KOMUNIKASI_DASAR', 'L1.10.ATK_DASAR', 'L1.10.PERJALANAN_DASAR',
         'L1.10.PROFESIONAL_DASAR', 'L1.10.IZIN_DASAR', 'L1.10.ASURANSI_DASAR', 'L1.10.TI_DASAR', 'L1.10.PEML_KANTOR_DASAR',
         'L1.10.REPRESENTASI_DASAR', 'L1.10.SUMBANGAN_DASAR', 'L1.10.BANK_DASAR', 'L1.10.LAIN_UMUM_DASAR']
GA_AKUN = {'L1.10.SEWA_KANTOR_DASAR': 'GA_SEWA_KANTOR', 'L1.10.UTIL_KANTOR_DASAR': 'GA_UTIL_KANTOR', 'L1.10.KOMUNIKASI_DASAR': 'GA_KOMUNIKASI',
           'L1.10.ATK_DASAR': 'GA_ATK', 'L1.10.PERJALANAN_DASAR': 'GA_PERJALANAN', 'L1.10.PROFESIONAL_DASAR': 'GA_PROFESIONAL',
           'L1.10.IZIN_DASAR': 'GA_IZIN', 'L1.10.ASURANSI_DASAR': 'GA_ASURANSI', 'L1.10.TI_DASAR': 'GA_TI',
           'L1.10.PEML_KANTOR_DASAR': 'GA_PEML_KANTOR', 'L1.10.REPRESENTASI_DASAR': 'GA_REPRESENTASI',
           'L1.10.SUMBANGAN_DASAR': 'GA_SUMBANGAN', 'L1.10.BANK_DASAR': 'GA_BANK', 'L1.10.LAIN_UMUM_DASAR': 'GA_LAIN_UMUM'}
FAS_KI = [f for f in FAS if raw('L1.12.JENIS', ix(f=f)) == 'BERJANGKA'][0]
FAS_RK = [f for f in FAS if raw('L1.12.JENIS', ix(f=f)) == 'REVOLVER'][0]

O = dict(kas=s0('L1.15.KAS'), piut={c: s0('L1.14.PIUTANG', ix(c=c)) for c in C}, ckpn={c: s0('L1.14.CKPN_SALDO', ix(c=c)) for c in C},
         akr=s0('L1.12.AKRUAL'), ub=s0('L1.14.UTANG_BAHAN'), ul=s0('L1.14.UTANG_LAIN'), imb=s0('L1.9.LIAB_IMBALAN'),
         ppn=s0('L1.13.SALDO_PPN'), pph=s0('L1.13.UTANG_PPH'), ki=s0('L1.12.PINJAMAN', ix(f=FAS_KI)), rk=s0('L1.12.PINJAMAN', ix(f=FAS_RK)),
         modal=s0('L1.13.MODAL'), sl=s0('L1.13.SALDO_LABA'), oci=s0('L1.13.AKUM_OCI'), um=s0('L1.14.UM_PELANGGAN', ix(c='pembeli gas pipa')),
         kd=s0('L1.12.KAS_DIBATASI_LAIN'), tal=s0('L1.14.PIUTANG_TALANGAN'), prov=s0('L2.E3.SALDO_PROVISI_LAIN'),
         roy=s0('L2.E3.SALDO_UTANG_ROYALTI'), aset_e=s0('L2.E3.SALDO_ASET_LAIN'), pt=s0('L1.13.PAJAK_TANGGUHAN_SALDO'),
         ug={k: s0('L1.9.UTANG_GAJI', ix(k=k)) for k in K}, ubp={k: s0('L1.9.UTANG_BPJS', ix(k=k)) for k in K},
         thr={k: s0('L1.9.UTANG_THR', ix(k=k)) for k in K}, bon={k: s0('L1.9.UTANG_BONUS', ix(k=k)) for k in K},
         bahan=sum(s0('L2.E3.SALDO_BAHAN', ix(m=m)) for m in M), wip=sum(s0('L2.E3.SALDO_WIP', ix(p=p)) for p in P),
         fg=sum(s0('L2.E3.SALDO_JADI', ix(p=p)) for p in P), prepaid=s0('L1.12.PREPAID_SALDO'),
         ak={c: s0('L2.E3.SALDO_ASET_KONTRAK', ix(c=c)) for c in C}, lk={c: s0('L2.E3.SALDO_LIAB_KONTRAK', ix(c=c)) for c in C})
def bs_open():
    mka = (sum(O['piut'].values()) - sum(O['ckpn'].values()) + O['bahan'] + O['wip'] + O['fg'] + sum(O['ak'].values()) + O['tal']
           + O['prepaid'])
    mkl = (O['ub'] + O['ul'] + O['um'] + O['akr'] + sum(O['thr'].values()) + sum(O['ug'].values()) + sum(O['ubp'].values())
           + sum(O['bon'].values()) + O['imb'] + O['pph'] + O['ppn'] + s0('L1.12.PROVISI') + O['prov'] + sum(O['lk'].values()) + O['roy'])
    fa = sum(AS[a]['h0'] - AS[a]['ak0'] + AS[a]['adp0'] for a in A)
    aset = O['kas'] + mka + fa + s0('L1.12.ROU', ix(l=SEWA)) + O['pt'] + O['aset_e'] + O['kd']
    liab = mkl + O['ki'] + O['rk'] + s0('L1.12.LIAB_SEWA', ix(l=SEWA))
    return dict(mka=mka, mkl=mkl, aset=aset, liab=liab, ek=O['modal'] + O['sl'] + O['oci'], fa=fa)
OPEN = bs_open()

R = {}
st = dict(kas=O['kas'], piut=dict(O['piut']), ckpn=dict(O['ckpn']), akr=O['akr'], ub=O['ub'], ul=O['ul'], imb=O['imb'], ppn=O['ppn'],
          pph=O['pph'], ki=O['ki'], rk=O['rk'], sl=O['sl'], um=O['um'], kd=O['kd'], tal=O['tal'], ug=dict(O['ug']), ubp=dict(O['ubp']),
          lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0))
prev = dict(mka=OPEN['mka'], mkl=OPEN['mkl'])
for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]; rev = PB[t]['_rev']; eg = EG[t]; c_ = CO[t]['_']
    neto_c = {c: KT[t][c]['neto'] for c in C}
    adj_c = {c: KT[t][c]['adj'] for c in C}
    pend = sum(neto_c.values()) + sum(adj_c.values())
    kot = sum(v['kot'] for v in rev.values()); kl = sum(v['kl'] for v in rev.values())
    # beban pokok (K-37)
    hpp_p = sum(CO[t][p]['hpp'] for p in P); idle = c_['idle']
    hpp = hpp_p + idle + eg['beban'] + eg['tambah'] + ROY[t]['beban']
    # beban penjualan
    vol_c = {c: sum(rev[(p, c)]['lift'] for p in P) for c in C}
    kirim = sum(vol_c[c] * g('L1.8.KIRIM_UNIT', ix(c=c), t) for c in C)
    komisi = sum(neto_c[c] * g('L1.8.KOMISI_PCT', ix(c=c), t) for c in C)
    promosi = g('L1.8.PROMOSI_DASAR', '', t) * I
    listing = sum(g('L1.8.LISTING', ix(c=c), t) for c in C)
    piut = {c: neto_c[c] * (1 + PKENA[c] * TPPN) * C_DSO[c] / D for c in C}
    ckpn = {c: piut[c] * C_CKPN[c] for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == 'JUAL') + (LS[t]['peny'] if SEWA_TUJ == 'JUAL' else 0)
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck
    # beban umum
    ga = {k_: g(k_, ix(d=DEPT), t) * I for k_ in GA_ID}
    ga_tot = sum(ga.values())
    peny_umum = sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == 'UMUM') + (LS[t]['peny'] if SEWA_TUJ == 'UMUM' else 0)
    imbal = g('L1.9.IMBALAN_KERJA', '', t) if t in ISI.get(('L1.9.IMBALAN_KERJA', ''), {}) else F(0)
    alok_bersama = g('L1.18.BIAYA_BERSAMA', '', t) * g('L1.18.PORSI_ENTITAS', '', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + imbal + PP[t]['amort'] + alok_bersama
    # lain-lain, keuangan
    laba_lepas = sum(FA[t][a]['laba'] for a in A)
    lain_in = g('L1.15.LAIN_LAIN', '', t) if t in ISI.get(('L1.15.LAIN_LAIN', ''), {}) else F(0)
    lain = laba_lepas + lain_in
    ebit = pend - hpp - bj - bu + lain
    peny_fa = sum(FA[t][a]['peny'] for a in A)
    peny_tot = peny_fa + LS[t]['peny'] + eg['beban']
    bunga_ki = st['ki'] * g('L1.12.BUNGA_PCT', ix(f=FAS_KI), t) / 12
    bunga_rk = st['rk'] * g('L1.12.BUNGA_PCT', ix(f=FAS_RK), t) / 12
    pdpt_bunga = g('L1.15.PDPT_BUNGA', '', t) if t in ISI.get(('L1.15.PDPT_BUNGA', ''), {}) else F(0)
    keu = bunga_ki + bunga_rk + LS[t]['bunga'] + eg['akresi'] - pdpt_bunga
    lsp = ebit - keu
    # PPh (K-83)
    kor = g('L1.13.KOREKSI', '', t) if t in ISI.get(('L1.13.KOREKSI', ''), {}) else F(0)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += kor
    pkp = st['lsp_ytd'] + st['kor_ytd'] - g('L1.13.RUGI_FISKAL_AWAL', '', t)
    pph_ytd = max(F(0), pkp) * TPPH
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    lb = lsp - pph
    # PPN
    ppn_k = sum(neto_c[c] * PKENA[c] for c in C) * TPPN
    beli_b = sum(BH[t][m]['beli_rp'] for m in M)
    pool_tunai = sum(c_['pool'][gg] for gg in G[3:]) + c_['gerak_tot']
    energi = sum(CO[t][p]['en']['tot'] for p in P)
    dasar_lain = ga_tot + pool_tunai + energi + kirim + promosi + listing
    capex_fa = sum(FA[t][a]['capex'] for a in A)
    ppn_m = (beli_b + dasar_lain + capex_fa + eg['capex']) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph25 = g('L1.13.PPH25', '', t) if t in ISI.get(('L1.13.PPH25', ''), {}) else F(0)
    pph29 = g('L1.13.BAYAR_PPH29', '', t) if t in ISI.get(('L1.13.BAYAR_PPH29', ''), {}) else F(0)
    pph_akhir = st['pph'] + pph - pph25 - pph29
    # modal kerja
    ub = beli_b * (1 + TPPN * PMASUK) * g('L1.14.DPO_BAHAN', '', t) / D
    ul = dasar_lain * (1 + TPPN * PMASUK) * g('L1.14.DPO_LAIN', '', t) / D
    akr = (ga_tot + pool_tunai + energi) * g('L1.12.HARI_AKRUAL', '', t) / D
    pesangon = g('L1.9.BAYAR_PESANGON', '', t) if t in ISI.get(('L1.9.BAYAR_PESANGON', ''), {}) else F(0)
    imb = st['imb'] + imbal - pesangon
    um = g('L1.14.UM_PELANGGAN', ix(c='pembeli gas pipa'), t)
    kd = g('L1.12.KAS_DIBATASI_LAIN', '', t)
    pers_b = sum(BH[t][m]['ev'] for m in M); pers_w = sum(CO[t][p]['wip1'] for p in P); pers_j = sum(CO[t][p]['fg1'] for p in P)
    ak = sum(KT[t][c]['ak'] for c in C); lk = sum(KT[t][c]['lk'] for c in C)
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    tal = eg['piut_tal']
    mka = sum(piut.values()) - sum(ckpn.values()) + pers_b + pers_w + pers_j + ak + tal + PP[t]['akhir']
    mkl = ub + ul + um + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + eg['prov'] + lk + ROY[t]['akhir']
    # arus kas (K-103)
    op = lb + peny_tot - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl'])
    hasil = sum(FA[t][a]['hasil'] for a in A)
    inv = hasil - capex_fa - eg['capex'] - (kd - st['kd'])
    angs = g('L1.12.ANGSURAN', ix(f=FAS_KI), t) if t in ISI.get(('L1.12.ANGSURAN', ix(f=FAS_KI)), {}) else F(0)
    cair = g('L1.12.CAIR', ix(f=FAS_KI), t) if t in ISI.get(('L1.12.CAIR', ix(f=FAS_KI)), {}) else F(0)
    div = g('L1.13.DIVIDEN', '', t) if t in ISI.get(('L1.13.DIVIDEN', ''), {}) else F(0)
    setor_modal = g('L1.13.SETOR_MODAL', '', t) if t in ISI.get(('L1.13.SETOR_MODAL', ''), {}) else F(0)
    fin0 = cair - angs - LS[t]['pokok'] + setor_modal - div
    kas_pre = st['kas'] + op + inv + fin0
    KAS_MIN = g('L1.12.KAS_MIN', '', t); PLAFON = g('L1.12.PLAFON', ix(f=FAS_RK), t)
    if kas_pre < KAS_MIN: rv = min(KAS_MIN - kas_pre, PLAFON - st['rk'])
    else: rv = -min(kas_pre - KAS_MIN, st['rk'])
    fin = fin0 + rv
    kas = kas_pre + rv
    # kas metode langsung (pemeriksaan independen)
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['upah_hb'] - (SD[t][k]['ug'] - st['ug'][k]) + SD[t][k]['bpjs']
                  - (SD[t][k]['ub'] - st['ubp'][k]) + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    masuk = (sum(neto_c[c] * (1 + PKENA[c] * TPPN) for c in C) - (sum(piut.values()) - sum(st['piut'].values()))
             + hasil + pdpt_bunga + lain_in + (um - st['um']) + max(F(0), rv) + cair + setor_modal)
    keluar = (beli_b * (1 + TPPN * PMASUK) - (ub - st['ub']) + dasar_lain * (1 + TPPN * PMASUK) - (ul - st['ul']) - (akr - st['akr'])
              + komisi + alok_bersama + sdm_kas + pesangon + PP[t]['bayar'] + (capex_fa + eg['capex']) * (1 + TPPN * PMASUK)
              + LS[t]['bayar'] + bunga_ki + bunga_rk + angs + setor + pph25 + pph29 + div + max(F(0), -rv)
              + ROY[t]['bayar'] + eg['real'] + (tal - st['tal']) + (kd - st['kd']))
    kas_langsung = st['kas'] + masuk - keluar
    # neraca
    fa_h = sum(FA[t][a]['h'] for a in A); fa_ak = sum(FA[t][a]['ak'] for a in A); adp = sum(FA[t][a]['adp'] for a in A)
    ki = st['ki'] + cair - angs; rk = st['rk'] + rv
    sl = st['sl'] + lb - div
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + O['pt'] + eg['aset'] + kd
    liab = mkl + ki + rk + LS[t]['liab']
    ek = O['modal'] + st['sl'] + lb - div + O['oci']
    R[t] = dict(neto_c=neto_c, adj_c=adj_c, pend=pend, kot=kot, kl=kl, hpp_p=hpp_p, idle=idle, hpp=hpp, vol_c=vol_c, kirim=kirim,
                komisi=komisi, promosi=promosi, listing=listing, piut=piut, ckpn=ckpn, ckpn0=sum(st['ckpn'].values()),
                piut0=sum(st['piut'].values()), bck=bck, peny_jual=peny_jual, bj=bj, ga=ga, ga_tot=ga_tot, peny_umum=peny_umum,
                imbal=imbal, bu=bu, laba_lepas=laba_lepas, lain_in=lain_in, lain=lain, ebit=ebit, peny_fa=peny_fa, peny_tot=peny_tot,
                ebitda=ebit + peny_tot, bunga_ki=bunga_ki, bunga_rk=bunga_rk, pdpt_bunga=pdpt_bunga, keu=keu, lsp=lsp, kor=kor,
                pkp=pkp, pph_ytd=pph_ytd, pph=pph, lb=lb, ppn_k=ppn_k, beli_b=beli_b, pool_tunai=pool_tunai, energi=energi,
                dasar_lain=dasar_lain, capex_fa=capex_fa, ppn_m=ppn_m, setor=setor, ppn_awal=st['ppn'], ppn_akhir=ppn_akhir,
                pph_awal=st['pph'], pph25=pph25, pph_akhir=pph_akhir, ub=ub, ul=ul, akr=akr, pesangon=pesangon, imb=imb,
                imb0=st['imb'], um=um, um0=st['um'], kd=kd, kd0=st['kd'], pers_b=pers_b, pers_w=pers_w, pers_j=pers_j, ak=ak,
                lk=lk, thr=thr, bon=bon, ug=ug, ubp=ubp, tal=tal, tal0=st['tal'], mka=mka, mkl=mkl, mka0=prev['mka'],
                mkl0=prev['mkl'], op=op, hasil=hasil, inv=inv, angs=angs, div=div, fin0=fin0, kas_pre=kas_pre, rv=rv, fin=fin,
                kas0=st['kas'], kas=kas, kas_langsung=kas_langsung, fa_h=fa_h, fa_ak=fa_ak, adp=adp, ki=ki, ki0=st['ki'],
                rk=rk, rk0=st['rk'], sl=sl, sl0=st['sl'], aset=aset, liab=liab, ek=ek, rou=LS[t]['rou'],
                liab_sewa=LS[t]['liab'], prepaid=PP[t]['akhir'], kas_min=KAS_MIN, plafon=PLAFON)
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, ki=ki, rk=rk, sl=sl,
              um=um, kd=kd, tal=tal, ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K})
    prev = dict(mka=mka, mkl=mkl)

# ------------------------------------------------------------------ pemeriksaan sendiri
def periksa():
    out = [('pembuka', 'aset - liab - ekuitas', OPEN['aset'] - OPEN['liab'] - OPEN['ek']),
           ('pembuka', 'jumlah tb_awal', sum(TB0.values())),
           ('pembuka', 'komponen aset engine - saldo', s0('L3.PRD57.SALDO_EE') + s0('L3.PRD57.SALDO_AID') + s0('L3.PRD57.SALDO_DEPL')
            - s0('L2.E3.SALDO_ASET_LAIN'))]
    for t in T:
        x = R[t]; eg = EG[t]; c_ = CO[t]['_']
        out.append((t, 'aset - liab - ekuitas', x['aset'] - x['liab'] - x['ek']))
        out.append((t, 'kas tidak langsung - kas langsung', x['kas'] - x['kas_langsung']))
        out.append((t, 'kas awal + arus kas bersih - kas akhir', x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']))
        out.append((t, 'pendapatan - jumlah nilai hak', x['pend'] - sum(KT[t][c]['vhak'] for c in C)))
        out.append((t, 'aset engine: komponen - saldo', eg['ee'] + eg['aid'] + eg['dep'] - eg['aset']))
        out.append((t, 'provisi: mutasi', eg['prov0'] + eg['tambah'] + eg['akresi'] - eg['real'] - eg['prov']))
        out.append((t, 'royalti: mutasi', ROY[t]['awal'] + ROY[t]['beban'] - ROY[t]['bayar'] - ROY[t]['akhir']))
        for c in C:
            k_ = KT[t][c]
            out.append((t, f'kontrak {c}: mutasi', k_['ak0'] - k_['lk0'] + k_['adj'] - (k_['ak'] - k_['lk'])))
            assert k_['ak'] == 0 or k_['lk'] == 0
        for p in P:
            r = PR[t][p]
            out.append((t, f'stok tangki {p}: mutasi', r['awal'] + r['prod'] - r['jual'] - r['akhir']))
            out.append((t, f'barang jadi {p}: mutasi', CO[t][p]['fg0'] + CO[t][p]['sel'] - CO[t][p]['hpp'] - CO[t][p]['fg1']))
            assert PB[t][p]['a_pulih'] <= PB[t][p]['b_pulih']   # batas pemulihan tidak mengikat (K-11)
        for m in M:
            h = BH[t][m]
            out.append((t, f'bahan {m}: mutasi Rp', h['sv'] + h['beli_rp'] - h['use_rp'] - h['ev']))
        out.append((t, 'pool dasar - (alokasi + menganggur)', sum(c_['pool'].values()) - sum(CO[t][p]['ovh_alok'] for p in P) - c_['idle']))
        out.append((t, 'gerak - alokasi gerak', c_['gerak_tot'] - sum(CO[t][p]['ovh_gerak'] for p in P)))
        out.append((t, 'SDM langsung - upah produk', SD[t]['LANGSUNG']['tot'] - sum(CO[t][p]['upah'] for p in P)))
    return out

if __name__ == '__main__':
    print('pembuka aset', fmt(OPEN['aset']), 'liab', fmt(OPEN['liab']), 'ek', fmt(OPEN['ek']))
    for t in T:
        x = R[t]; cap = CAP[t]; eg = EG[t]
        print('==', t)
        for p in P:
            b = PB[t][p]
            print(' ', p, 'ent', round(float(b['ent']), 2), 'boe', round(float(b['boe']), 2), 'pulih', round(float(b['pulih']), 2),
                  'hak', round(float(b['hak']), 2), 'hak/ent', round(float(b['hak'] / b['ent']), 4), 'dmo', round(float(b['dmo']), 5),
                  'lift', round(float(LIFT[t][p]), 2), 'prod', round(float(PR[t][p]['prod']), 2), 'stok', round(float(PR[t][p]['akhir']), 2))
        print('  util', {s: round(float(v), 4) for s, v in cap['util'].items()}, 'fs', round(float(cap['fs']), 6))
        print('  kontrak', {c: (rnd(KT[t][c]['adj']), rnd(KT[t][c]['ak']), rnd(KT[t][c]['lk'])) for c in C})
        print('  pend', fmt(x['pend'], 0), 'hpp', fmt(x['hpp'], 0), 'idle', fmt(x['idle'], 0), 'depl', fmt(eg['beban'], 0),
              'prov+', fmt(eg['tambah'], 0), 'roy', fmt(ROY[t]['beban'], 0))
        print('  bj', fmt(x['bj'], 0), 'bu', fmt(x['bu'], 0), 'ebit', fmt(x['ebit'], 0), 'lsp', fmt(x['lsp'], 0), 'pph', fmt(x['pph'], 0),
              'lb', fmt(x['lb'], 0))
        print('  kas', fmt(x['kas'], 0), 'op', fmt(x['op'], 0), 'inv', fmt(x['inv'], 0), 'fin', fmt(x['fin'], 0), 'rv', fmt(x['rv'], 0),
              'utang pph', fmt(x['pph_akhir'], 0))
    bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
    print('periksa: selisih tidak nol =', bad)
