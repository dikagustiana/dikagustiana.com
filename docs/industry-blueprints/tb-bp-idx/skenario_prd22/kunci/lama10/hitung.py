# Hitung tangan KUNCI PRD-22 (penyusun kunci), langsung dari KEBIJAKAN.md PRD-22 dan masukan/ yang sudah ditetapkan.
# Tidak membaca registry, mesin, paket/, tertutup/, atau keluaran mesin. Presisi penuh (Fraction); pembulatan hanya saat menulis.
import csv, math
from fractions import Fraction as F

OUT = '/home/claude/backtest/PRD-22'
MAS = OUT + '/masukan'

# ------------------------------------------------------------------ baca masukan
def rcsv(n): return list(csv.DictReader(open(f'{MAS}/{n}', encoding='utf-8')))
PER = rcsv('periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ANG = rcsv('anggota.csv')
def mem(d): return [r['anggota'] for r in ANG if r['dimensi'] == d]
P, C, S, M, J, G, K = mem('p'), mem('c'), mem('s'), mem('m'), mem('j'), mem('g'), mem('k')
A, L_, FAS, DEPT = mem('a'), mem('l'), mem('f'), mem('d')
ATTR = {}
for r in ANG:
    for kv in filter(None, r['atribut'].split(';')):
        k_, v = kv.split('=', 1); ATTR[(r['dimensi'], r['anggota'], k_)] = v

ISI = {}
for r in rcsv('isian.csv'):
    ISI[(r['id'], r['indeks'], r['periode'])] = r['nilai']
def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())
def raw(id_, t='*', **kw):
    i = ix(**kw)
    if (id_, i, t) in ISI: return ISI[(id_, i, t)]
    if (id_, i, '*') in ISI: return ISI[(id_, i, '*')]
    return None
def v(id_, t='*', **kw):  # angka; kosong = 0 (K-04)
    x = raw(id_, t, **kw)
    return F(0) if x in (None, '') else F(x)
def txt(id_, t='*', **kw):
    x = raw(id_, t, **kw); return '' if x is None else x

SA = {}
for r in rcsv('saldo_awal.csv'): SA[(r['id'], r['indeks'])] = F(r['nilai'])
def sa(id_, **kw): return SA.get((id_, ix(**kw)), F(0))
TB0 = {r['akun']: F(r['nilai']) for r in rcsv('tb_awal.csv')}

def mi(ym): y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
def nxt(i): return T[i + 1] if i + 1 < len(T) else T[i]   # K-03

# ------------------------------------------------------------------ indeks (K-07), skenario (K-08)
IINF, IUPAH = {}, {}
a_, b_ = F(1), F(1)
for t in T:
    a_ *= 1 + v('L1.1.INFLASI', t); b_ *= 1 + v('L1.1.NAIK_UPAH', t); IINF[t] = a_; IUPAH[t] = b_
SK = {t: dict(vol=v('L1.17.SKEN_VOL', t), harga=v('L1.17.SKEN_HARGA', t), bahan=v('L1.17.SKEN_BAHAN', t),
              energi=v('L1.17.SKEN_ENERGI', t), upah=v('L1.17.SKEN_UPAH', t)) for t in T}
HK = {t: DAYS[t] - v('L1.1.HARI_LIBUR', t) for t in T}

# ------------------------------------------------------------------ rute dan reject (K-21, K-21a)
LEWAT = {(p, s): txt('L2.E2.TIDAK_LEWAT', p=p, s=s).upper() != 'YA' for p in P for s in S}
REJ = {(p, s): v('L3.PRD22.REJECT_STASIUN', p=p, s=s) for p in P for s in S}
def hilir(p, s):
    f_ = F(1)
    for s2 in S[S.index(s):]:
        if LEWAT[(p, s2)]: f_ *= 1 - REJ[(p, s2)]
    return f_

# ------------------------------------------------------------------ rencana barang jadi (K-23) dan alur unit
VOLJ = {t: {(p, c): v('L2.E2.VOL_JUAL', t, p=p, c=c) * (1 + SK[t]['vol']) for p in P for c in C} for t in T}
JUALP = {t: {p: sum(VOLJ[t][(p, c)] for c in C) for p in P} for t in T}
PR = {t: {} for t in T}
for p in P:
    awal = sa('L2.E2.STOK_JADI_UNIT', p=p)
    for i, t in enumerate(T):
        hari = v('L3.PRD22.HARI_FG', t, p=p)
        target = JUALP[nxt(i)][p] * hari / DAYS[t]
        hapus = awal * v('L2.E2.PENGHAPUSAN_PCT', t, p=p)
        prod = max(F(0), JUALP[t][p] + target + hapus - awal)
        akhir = awal + prod - JUALP[t][p] - hapus
        uin = {s: (prod / hilir(p, s) if LEWAT[(p, s)] else F(0)) for s in S}
        uout = {s: uin[s] * (1 - REJ[(p, s)]) if LEWAT[(p, s)] else F(0) for s in S}
        inp = prod / hilir(p, S[0])
        PR[t][p] = dict(awal=awal, jual=JUALP[t][p], target=target, hapus=hapus, prod=prod, akhir=akhir,
                        uin=uin, uout=uout, inp=inp, reject=inp - prod, hari=hari)
        awal = akhir

# ------------------------------------------------------------------ kapasitas, jam, utilisasi, shift (K-20, K-22, K-22a)
JM = {(p, s): v('L3.PRD22.JAM_MESIN_STD', p=p, s=s) for p in P for s in S}
JO = {(p, s): v('L3.PRD22.JAM_ORANG_STD', p=p, s=s) for p in P for s in S}
CAP = {}
for t in T:
    d = dict(kotor={}, henti={}, avail={}, satu={}, jm_s={}, jo_s={}, util={}, kurang={}, shift={}, bshift={})
    for s in S:
        lini, sh, js = v('L3.PRD22.LINI_L3', t, s=s), v('L3.PRD22.SHIFT_L3', t, s=s), v('L3.PRD22.JAM_SHIFT_L3', t, s=s)
        kotor = HK[t] * sh * js * lini
        setup = v('L3.PRD22.SETUP_JAM', t, s=s) * v('L3.PRD22.SETUP_KALI', t, s=s) / kotor if kotor else F(0)
        henti = v('L3.PRD22.HENTI_LAIN_PCT', t, s=s) + setup
        avail = kotor * (1 - henti)
        satu = HK[t] * js * lini * (1 - henti)
        jm = sum(PR[t][p]['uin'][s] * JM[(p, s)] for p in P)
        jo = sum(PR[t][p]['uin'][s] * JO[(p, s)] for p in P)
        util = jm / avail if avail else F(0)
        kurang = max(F(0), jm - avail)
        cad = v('L2.E2.SHIFT_CADANGAN', t, s=s)
        nshift = min(cad, F(math.ceil(kurang / satu))) if (cad and satu) else F(0)
        bshift = nshift * v('L2.E2.BIAYA_SHIFT_DASAR', t, s=s) * IUPAH[t] * (1 + SK[t]['upah'])
        for k_, x in (('kotor', kotor), ('henti', henti), ('avail', avail), ('satu', satu), ('jm_s', jm), ('jo_s', jo),
                      ('util', util), ('kurang', kurang), ('shift', nshift), ('bshift', bshift)):
            d[k_][s] = x
    d['umax'] = max(d['util'].values())
    d['penentu'] = max(S, key=lambda s: d['util'][s])
    d['kapn'] = v('L3.PRD22.UTIL_NORMAL', t)
    d['fs'] = min(F(1), d['umax'] / d['kapn'])
    d['jm_p'] = {p: sum(PR[t][p]['uin'][s] * JM[(p, s)] for s in S) for p in P}
    d['jo_p'] = {p: sum(PR[t][p]['uin'][s] * JO[(p, s)] for s in S) for p in P}
    d['jm_ps'] = {(p, s): PR[t][p]['uin'][s] * JM[(p, s)] for p in P for s in S}
    d['jo_ps'] = {(p, s): PR[t][p]['uin'][s] * JO[(p, s)] for p in P for s in S}
    CAP[t] = d

# ------------------------------------------------------------------ resep (K-24), harga bahan (K-26)
KELB = {m: txt('L3.PRD22.KELOMPOK_BAHAN', m=m) or ATTR.get(('m', m, 'L3.PRD22.KELOMPOK_BAHAN'), '') for m in M}
def resep(p, m):
    if KELB[m] == 'BOM': return v('L3.PRD22.KOEFISIEN_BOM', p=p, m=m)
    if m == 'cat dan pelapis': return v('L3.PRD22.PELAPIS_PCS', p=p)
    if m == 'jasa subkon': return v('L3.PRD22.SUBKON_PCS', p=p)
    if m == 'kemasan': return v('L3.PRD22.KEMASAN_PCS', p=p)
    return F(0)
RES = {(p, m): resep(p, m) for p in P for m in M}
LAND, HB = {t: {} for t in T}, {t: {} for t in T}
for t in T:
    for m in M:
        susut = v('L3.PRD22.SUSUT_TERIMA', t, m=m)
        po, lot, ang = v('L3.PRD22.HARGA_PO', t, m=m), v('L3.PRD22.POTONGAN_LOT', t, m=m), v('L3.PRD22.ONGKOS_ANGKUT', t, m=m)
        land = (po * (1 - lot) + ang) / (1 - susut) if susut != 1 else F(0)
        LAND[t][m] = dict(po=po, lot=lot, ang=ang, susut=susut, land=land)
        HB[t][m] = (land + v('L2.E2.HARGA_USD', t, m=m) * v('L1.1.KURS', t)) * (1 + SK[t]['bahan'])

# ------------------------------------------------------------------ harga jual (K-10a)
HARGA = {t: {} for t in T}
for t in T:
    for p in P:
        std = sum(RES[(p, m)] * HB[t][m] for m in M)
        prem, pas = v('L3.PRD22.HARGA_KONVERSI', t, p=p), v('L3.PRD22.PASS_THROUGH', t, p=p)
        daftar = prem + pas * std
        HARGA[t][p] = dict(std=std, prem=prem, pas=pas, daftar=daftar, bp=daftar * (1 + SK[t]['harga']))

# ------------------------------------------------------------------ pemakaian (K-25) dan persediaan bahan (K-26, K-27)
BASISM = {m: (txt('L2.E2.BASIS_PAKAI', m=m) or 'MASUK').upper() for m in M}
TITIK = [s for s in S if txt('L2.E2.STASIUN_PROSES', s=s).upper() == 'YA']
def pakai(t, p, m):
    r = PR[t][p]; sel = 1 + v('L3.PRD22.SELISIH_PAKAI_STD', t, m=m)
    b = BASISM[m]
    if b == 'PROSES': dasar = sum(r['uout'][s] for s in TITIK)
    elif b == 'BAGUS': dasar = r['prod']
    else: dasar = r['inp'] * (1 - v('L3.PRD22.REWORK_L3', t, p=p))
    return dasar * RES[(p, m)] * sel
USE = {t: {(p, m): pakai(t, p, m) for p in P for m in M} for t in T}
BH = {t: {} for t in T}
for m in M:
    sq, sv = sa('L2.E2.STOK_UNIT', m=m), sa('L2.E2.SALDO_BAHAN', m=m)
    for i, t in enumerate(T):
        use = sum(USE[t][(p, m)] for p in P)
        use_n = sum(USE[nxt(i)][(p, m)] for p in P)
        hari = v('L3.PRD22.HARI_STOK', t, m=m)
        target = use_n * hari / DAYS[t]
        beli = max(F(0), use + target - sq)
        beli_rp = beli * HB[t][m]
        avg = (sv + beli_rp) / (sq + beli) if (sq + beli) else F(0)
        use_rp = use * avg
        BH[t][m] = dict(sq=sq, sv=sv, use=use, use_n=use_n, hari=hari, target=target, beli=beli, h=HB[t][m], beli_rp=beli_rp,
                        avg=avg, use_rp=use_rp, eq=sq + beli - use, ev=sv + beli_rp - use_rp)
        sq, sv = sq + beli - use, sv + beli_rp - use_rp

# ------------------------------------------------------------------ aset tetap (K-60..K-63), sewa (K-64), prepaid (K-65)
FA = {t: {} for t in T}
for a in A:
    tuj = txt('L1.11.TUJUAN', a=a) or ATTR.get(('a', a, 'L1.11.TUJUAN'))
    umur, sisa, tgl = v('L1.11.UMUR', a=a), v('L1.11.NILAI_SISA', a=a), txt('L1.11.TGL', a=a)
    siap, lepas = txt('L1.11.BULAN_SIAP', a=a), txt('L1.11.BULAN_LEPAS', a=a)
    harga, akum, adp = sa('L1.11.HARGA', a=a), sa('L1.11.AKUM', a=a), sa('L1.11.ADP', a=a)
    for t in T:
        d = dict(tuj=tuj, umur=umur, sisa=sisa, h_awal=harga, ak_awal=akum, adp_awal=adp, capex=v('L1.11.CAPEX', t, a=a),
                 peny=F(0), lepas_h=F(0), lepas_ak=F(0), hasil=v('L1.11.HASIL_JUAL', t, a=a), laba=F(0), pindah=F(0))
        adp += d['capex']
        if siap == t:
            d['pindah'] = adp; harga += adp; adp = F(0)
        if lepas == t:
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum)
            harga, akum = F(0), F(0)
        else:
            start = tgl or siap
            if harga > 0 and start and mi(start) <= mi(t) < mi(start) + int(umur):
                d['peny'] = (harga - sisa) / umur
                akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp)
        FA[t][a] = d

LS = {t: {} for t in T}
for l in L_:
    tuj = txt('L1.12.TUJUAN_SEWA', l=l) or ATTR.get(('l', l, 'L1.12.TUJUAN_SEWA'))
    mulai, masa, disk = txt('L1.12.MULAI_SEWA', l=l), int(v('L1.12.MASA_SEWA', l=l)), v('L1.12.DISKONTO', l=l)
    bayar0 = v('L1.12.BAYAR_SEWA', mulai, l=l)
    r = disk / 12
    PV = bayar0 * (1 - (1 + r) ** (-masa)) / r * (1 + r) if r else bayar0 * masa
    liab, rou = sa('L1.12.LIAB_SEWA', l=l), sa('L1.12.ROU', l=l)
    for t in T:
        d = dict(tuj=tuj, PV=PV, r=r, masa=masa, liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0))
        if mulai and mi(mulai) <= mi(t) < mi(mulai) + masa:
            if t == mulai:
                d['tambah'] = PV; liab += PV; rou += PV
            else:
                d['bunga'] = liab * r; liab += d['bunga']
            d['bayar'] = v('L1.12.BAYAR_SEWA', t, l=l); liab -= d['bayar']
            d['peny'] = PV / masa; rou -= d['peny']
        d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
        LS[t][l] = d

PP = {}
pre0 = sa('L1.12.PREPAID_SALDO')
sisa_awal = pre0
pre = pre0
for i, t in enumerate(T):
    masa = v('L1.12.MASA_MANFAAT', t)
    sisa_masa = v('L1.12.SISA_MASA_AWAL', t)
    cic = pre0 / (sisa_masa if sisa_masa else masa) if (sisa_masa or masa) else F(0)
    amort_awal = min(cic, sisa_awal)
    sisa_awal -= amort_awal
    amort_baru = F(0)
    for tb in T[:i + 1]:
        b = v('L1.12.PREPAID_BAYAR', tb)
        mm = v('L1.12.MASA_MANFAAT', tb)
        if b and mm and mi(tb) <= mi(t) < mi(tb) + int(mm):
            amort_baru += b / mm
    bayar = v('L1.12.PREPAID_BAYAR', t)
    amort = amort_awal + amort_baru
    PP[t] = dict(awal=pre, bayar=bayar, amort_awal=amort_awal, amort_baru=amort_baru, amort=amort, akhir=pre + bayar - amort,
                 sisa_awal=sisa_awal)
    pre = PP[t]['akhir']

# ------------------------------------------------------------------ upah variabel (K-33 butir 1, K-52)
BASISU = {s: (txt('L3.PRD22.BASIS_UPAH_L3', s=s) or ATTR.get(('s', s, 'L3.PRD22.BASIS_UPAH_L3'), '')).upper() for s in S}
UV = {t: {} for t in T}
for t in T:
    fu = IUPAH[t] * (1 + SK[t]['upah'])
    tj = v('L1.9.TARIF_JAM_HARIAN', t)
    for p in P:
        jam = sum(CAP[t]['jo_ps'][(p, s)] for s in S if BASISU[s] == 'JAM')
        bor = sum(PR[t][p]['uout'][s] * (v('L2.E2.TARIF_BORONG_PRODUK', t, p=p, s=s) or v('L3.PRD22.TARIF_BORONG_L3', t, s=s))
                  for s in S if BASISU[s] == 'BORONG')
        UV[t][p] = dict(jam=jam, har=jam * tj * fu, bor_q=bor, bor=bor * fu, tot=(jam * tj + bor) * fu)

# ------------------------------------------------------------------ SDM (K-50..K-58)
SD = {t: {} for t in T}
thr_b = {k: sa('L1.9.UTANG_THR', k=k) for k in K}; bon_b = {k: sa('L1.9.UTANG_BONUS', k=k) for k in K}
for t in T:
    nmon = int(t[-2:])
    bthr, bbon = int(v('L1.9.BULAN_THR', t)), int(v('L1.9.BULAN_BONUS', t))
    for k in K:
        hc = v('L1.9.HC_DASAR', t, k=k) + v('L1.9.HC_KHUSUS', t, k=k)
        dasar = (v('L1.9.GAJI_POKOK', t, k=k) + v('L1.9.TUNJANGAN', t, k=k)) * IUPAH[t] * (1 + SK[t]['upah'])
        gaji = hc * dasar * (1 + v('L1.9.LEMBUR_PCT', t, k=k))
        harian = F(0); shift = F(0)
        if k == 'LANGSUNG':
            harian = sum(UV[t][p]['tot'] for p in P)
            shift = sum(CAP[t]['bshift'].values())
        thr = hc * dasar * v('L1.9.FAKTOR_THR', t, k=k) / 12
        bon = hc * dasar * v('L1.9.FAKTOR_BONUS', t, k=k) / 12
        def iur(tar, bat):
            tr, bt = v(tar, t), v(bat, t)
            return hc * (min(dasar, bt) if bt else dasar) * tr
        kes = iur('L1.9.TARIF_KES', 'L1.9.BATAS_KES'); jht = iur('L1.9.TARIF_JHT', 'L1.9.BATAS_JHT')
        jkk = iur('L1.9.TARIF_JKK', 'L1.9.BATAS_JKK'); jkm = iur('L1.9.TARIF_JKM', 'L1.9.BATAS_JKM')
        jp = iur('L1.9.TARIF_JP', 'L1.9.BATAS_JP')
        bpjs = kes + jht + jkk + jkm + jp
        thr_aw = thr_b[k]; thr_bayar = thr_aw + thr if nmon == bthr else F(0); thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]; bon_bayar = bon_aw + bon if nmon == bbon else F(0); bon_b[k] = bon_aw + bon - bon_bayar
        upahvar = harian + shift
        tot = gaji + upahvar + thr + bon + bpjs
        ug = (gaji + upahvar) * v('L1.9.HARI_BAYAR_GAJI', t) / DAYS[t]
        ub = bpjs * v('L1.9.HARI_BAYAR_BPJS', t) / DAYS[t]
        SD[t][k] = dict(hc=hc, dasar=dasar, gaji=gaji, harian=harian, shift=shift, upahvar=upahvar, thr=thr, bon=bon, kes=kes,
                        jht=jht, jkk=jkk, jkm=jkm, jp=jp, bpjs=bpjs, tot=tot, ug=ug, ub=ub, thr_aw=thr_aw, thr_bayar=thr_bayar,
                        thr_ak=thr_b[k], bon_aw=bon_aw, bon_bayar=bon_bayar, bon_ak=bon_b[k])

# ------------------------------------------------------------------ biaya produksi (K-28..K-35)
POOL_DASAR_ID = {'listrik pabrik': 'L2.E2.POOL_LISTRIK_DASAR', 'air dan utilitas': 'L2.E2.POOL_AIR_DASAR',
                 'pemeliharaan mesin': 'L2.E2.POOL_PEML_MESIN_DASAR', 'pemeliharaan bangunan': 'L2.E2.POOL_PEML_BANG_DASAR',
                 'rumah tangga pabrik': 'L2.E2.POOL_RT_PABRIK_DASAR', 'mutu dan sanitasi': 'L2.E2.POOL_MUTU_DASAR',
                 'asuransi pabrik': 'L2.E2.POOL_ASURANSI_PABRIK_DASAR'}
POOL_TARIF_ID = {'listrik pabrik': 'L2.E2.POOL_LISTRIK_TARIF', 'air dan utilitas': 'L2.E2.POOL_AIR_TARIF',
                 'pemeliharaan mesin': 'L2.E2.POOL_PEML_MESIN_TARIF'}
BASIS_POOL = {'SDM tidak langsung': 'JO', 'staf pabrik': 'JO', 'penyusutan pabrik': 'JM', 'listrik pabrik': 'JM',
              'air dan utilitas': 'JM', 'pemeliharaan mesin': 'JM', 'pemeliharaan bangunan': 'LUAS',
              'rumah tangga pabrik': 'JO', 'mutu dan sanitasi': 'VOL', 'asuransi pabrik': 'JM'}
CO = {t: {} for t in T}
wip_b = {p: sa('L2.E2.SALDO_WIP', p=p) for p in P}
fgv_b = {p: sa('L2.E2.SALDO_JADI', p=p) for p in P}
for t in T:
    I = IINF[t]; cap = CAP[t]; fe = 1 + SK[t]['energi']; pb = v('L2.E2.PORSI_BERSAMA', t)
    # energi proses (K-28)
    en = {}
    for p in P:
        rinc = {}
        for s in S:
            for j in J:
                q = v('L3.PRD22.ENERGI_STD', t, p=p, s=s, j=j)
                if q:
                    rinc[(s, j)] = PR[t][p]['uout'][s] * q * v('L3.PRD22.HARGA_ENERGI_L3', t, j=j) * I * fe
        en[p] = dict(rinc=rinc, tot=sum(rinc.values()))
    # pool (K-29), bagian gerak (K-29a)
    peny_pabrik_fa = sum(FA[t][a]['peny'] for a in A if FA[t][a]['tuj'] == 'PABRIK')
    peny_pabrik_rou = sum(LS[t][l]['peny'] for l in L_ if LS[t][l]['tuj'] == 'PABRIK')
    pool = {'SDM tidak langsung': SD[t]['TIDAK_LANGSUNG']['tot'] * pb, 'staf pabrik': SD[t]['STAF_PABRIK']['tot'] * pb,
            'penyusutan pabrik': (peny_pabrik_fa + peny_pabrik_rou) * pb}
    for g, id_ in POOL_DASAR_ID.items():
        pool[g] = v(id_, t) * I * (fe if g == 'listrik pabrik' else 1)
    jm_tot = sum(cap['jm_p'].values())
    gerak = {g: v(id_, t) * jm_tot * I * (fe if g == 'listrik pabrik' else 1) for g, id_ in POOL_TARIF_ID.items()}
    gerak_tot = sum(gerak.values())
    ovh_gerak = {p: (gerak_tot * cap['jm_p'][p] / jm_tot if jm_tot else F(0)) for p in P}
    basis = {}
    for g in G:
        b = BASIS_POOL[g]
        if b == 'JO': basis[g] = cap['jo_p']
        elif b == 'JM': basis[g] = cap['jm_p']
        elif b == 'LUAS': basis[g] = {p: v('L2.E2.LUAS_PRODUK', t, p=p) for p in P}
        else: basis[g] = {p: PR[t][p]['prod'] for p in P}
    var = {g: pool[g] * v('L3.PRD22.POOL_VAR_L3', t, g=g) for g in G}
    tet = {g: pool[g] - var[g] for g in G}
    serap = {g: tet[g] * cap['fs'] for g in G}
    idle = sum(tet[g] - serap[g] for g in G)
    for g in G:
        if sum(basis[g].values()) == 0: idle += var[g] + serap[g]
    alok = {p: {g: ((var[g] + serap[g]) * basis[g][p] / sum(basis[g].values()) if sum(basis[g].values()) else F(0))
                for g in G} for p in P}
    # upah langsung (K-33)
    Lk = SD[t]['LANGSUNG']
    total_L = Lk['tot'] * pb
    sisa = total_L - Lk['upahvar']
    jo_tot = sum(cap['jo_p'].values())
    shp = {p: sum((cap['bshift'][s] * cap['jm_ps'][(p, s)] / cap['jm_s'][s]) if cap['jm_s'][s] else F(0) for s in S) for p in P}
    upah = {}
    for p in P:
        b3 = sisa * cap['jo_p'][p] / jo_tot
        upah[p] = dict(b1=UV[t][p]['tot'], b2=shp[p], b3=b3, tot=UV[t][p]['tot'] + shp[p] + b3)
    for p in P:
        bahan = sum(USE[t][(p, m)] * BH[t][m]['avg'] for m in M)
        ovh_alok = sum(alok[p].values())
        ovh = ovh_alok + ovh_gerak[p]
        biaya = bahan + upah[p]['tot'] + en[p]['tot'] + ovh
        hwip = v('L3.PRD22.HARI_BDP', t, p=p)
        wip1 = biaya * hwip / DAYS[t]
        sel = biaya + wip_b[p] - wip1
        r_ = PR[t][p]
        den = r_['awal'] + r_['prod']
        cpp = (fgv_b[p] + sel) / den if den else F(0)
        hpp = r_['jual'] * cpp; afk = r_['hapus'] * cpp
        fg1 = fgv_b[p] + sel - hpp - afk
        CO[t][p] = dict(bahan=bahan, upah=upah[p], en=en[p], ovh_alok=ovh_alok, ovh_gerak=ovh_gerak[p], ovh=ovh, alok=alok[p],
                        biaya=biaya, hwip=hwip, wip0=wip_b[p], wip1=wip1, sel=sel, fg0=fgv_b[p], cpp=cpp, hpp=hpp, afk=afk, fg1=fg1)
        wip_b[p] = wip1; fgv_b[p] = fg1
    pool_tunai = sum(pool[g] for g in POOL_DASAR_ID) + gerak_tot
    CO[t]['_'] = dict(pool=pool, gerak=gerak, gerak_tot=gerak_tot, var=var, tet=tet, serap=serap, idle=idle, basis=basis,
                      total_L=total_L, sisa=sisa, jo_tot=jo_tot, jm_tot=jm_tot, shp=shp, peny_pabrik_fa=peny_pabrik_fa,
                      peny_pabrik_rou=peny_pabrik_rou, pool_tunai=pool_tunai, energi=sum(en[p]['tot'] for p in P))

# ------------------------------------------------------------------ laporan (K-10..K-16, F..N)
GA_ID = ['L1.10.SEWA_KANTOR_DASAR', 'L1.10.UTIL_KANTOR_DASAR', 'L1.10.KOMUNIKASI_DASAR', 'L1.10.ATK_DASAR',
         'L1.10.PERJALANAN_DASAR', 'L1.10.PROFESIONAL_DASAR', 'L1.10.IZIN_DASAR', 'L1.10.ASURANSI_DASAR', 'L1.10.TI_DASAR',
         'L1.10.PEML_KANTOR_DASAR', 'L1.10.REPRESENTASI_DASAR', 'L1.10.SUMBANGAN_DASAR', 'L1.10.BANK_DASAR', 'L1.10.LAIN_UMUM_DASAR']
TPPN, PMASUK = v('L1.13.TARIF_PPN'), v('L1.13.PORSI_PPN_MASUKAN')
KI, RK = [f for f in FAS if ATTR.get(('f', f, 'L1.12.JENIS')) == 'BERJANGKA'], [f for f in FAS if ATTR.get(('f', f, 'L1.12.JENIS')) == 'REVOLVER']

# neraca pembuka
O = dict(kas=sa('L1.15.KAS'), piut={c: sa('L1.14.PIUTANG', c=c) for c in C}, ckpn={c: sa('L1.14.CKPN_SALDO', c=c) for c in C},
         akr=sa('L1.12.AKRUAL'), ub=sa('L1.14.UTANG_BAHAN'), ul=sa('L1.14.UTANG_LAIN'), imb=sa('L1.9.LIAB_IMBALAN'),
         ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'), prov=sa('L1.12.PROVISI'), ptg=sa('L1.13.PAJAK_TANGGUHAN_SALDO'),
         pinj={f: sa('L1.12.PINJAMAN', f=f) for f in FAS}, modal=sa('L1.13.MODAL'), sl=sa('L1.13.SALDO_LABA'),
         oci=sa('L1.13.AKUM_OCI'), prepaid=sa('L1.12.PREPAID_SALDO'),
         gaji={k: sa('L1.9.UTANG_GAJI', k=k) for k in K}, bpjs={k: sa('L1.9.UTANG_BPJS', k=k) for k in K},
         thr={k: sa('L1.9.UTANG_THR', k=k) for k in K}, bonus={k: sa('L1.9.UTANG_BONUS', k=k) for k in K},
         umc={c: sa('L1.14.UM_PELANGGAN', c=c) for c in C}, ump=sa('L1.14.UM_PEMASOK'))
O['bahan'] = sum(sa('L2.E2.SALDO_BAHAN', m=m) for m in M)
O['wip'] = sum(sa('L2.E2.SALDO_WIP', p=p) for p in P)
O['fg'] = sum(sa('L2.E2.SALDO_JADI', p=p) for p in P)
O['fa_nb'] = sum(sa('L1.11.HARGA', a=a) - sa('L1.11.AKUM', a=a) + sa('L1.11.ADP', a=a) for a in A)
O['rou'] = sum(sa('L1.12.ROU', l=l) for l in L_); O['liab_sewa'] = sum(sa('L1.12.LIAB_SEWA', l=l) for l in L_)
O['mka'] = (sum(O['piut'].values()) - sum(O['ckpn'].values()) + O['bahan'] + O['wip'] + O['fg'] + O['ump'] + O['prepaid'])
O['mkl'] = (O['ub'] + O['ul'] + sum(O['umc'].values()) + O['akr'] + sum(O['thr'].values()) + sum(O['gaji'].values()) +
            sum(O['bpjs'].values()) + sum(O['bonus'].values()) + O['imb'] + O['pph'] + O['ppn'] + O['prov'])
O['aset'] = O['kas'] + O['mka'] + O['fa_nb'] + O['rou'] + O['ptg']
O['liab'] = O['mkl'] + sum(O['pinj'].values()) + O['liab_sewa']
O['ek'] = O['modal'] + O['sl'] + O['oci']

R = {}
st = dict(kas=O['kas'], piut=dict(O['piut']), ckpn=dict(O['ckpn']), akr=O['akr'], ub=O['ub'], ul=O['ul'], imb=O['imb'],
          ppn=O['ppn'], pph=O['pph'], prov=O['prov'], ptg=O['ptg'], pinj=dict(O['pinj']), modal=O['modal'], sl=O['sl'],
          oci=O['oci'], ug={k: O['gaji'][k] for k in K}, ubp={k: O['bpjs'][k] for k in K},
          lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0), mka=O['mka'], mkl=O['mkl'])
for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]
    # pendapatan
    rev = {}
    for p in P:
        for c in C:
            vol = VOLJ[t][(p, c)]; kot = vol * HARGA[t][p]['bp']
            pot = kot * v('L3.PRD22.DISKON_KANAL', t, c=c)
            kl = kot * v('L2.E2.KLAIM_PCT', t, p=p, c=c)
            ret = v('L3.PRD22.RETUR_KANAL', t, p=p, c=c) * (kot - pot)
            rev[(p, c)] = dict(vol=vol, kot=kot, pot=pot, kl=kl, ret=ret, neto=kot - pot - kl - ret)
    neto_c = {c: sum(rev[(p, c)]['neto'] for p in P) for c in C}
    afal = {p: PR[t][p]['reject'] * v('L3.PRD22.AFAL_JUAL_PCT', t, p=p) * v('L3.PRD22.NRV_AFAL', t, p=p) for p in P}
    pend = sum(neto_c.values()) + sum(afal.values())
    # HPP
    hpp_p = sum(CO[t][p]['hpp'] for p in P); afk = sum(CO[t][p]['afk'] for p in P); idle = CO[t]['_']['idle']
    hpp = hpp_p + idle + afk
    # beban penjualan
    vol_c = {c: sum(VOLJ[t][(p, c)] for p in P) for c in C}
    kirim = sum(vol_c[c] * v('L1.8.KIRIM_UNIT', t, c=c) for c in C)
    komisi = sum(neto_c[c] * v('L1.8.KOMISI_PCT', t, c=c) for c in C)
    promosi = v('L1.8.PROMOSI_DASAR', t) * I
    listing = sum(v('L1.8.LISTING', t, c=c) for c in C)
    jual_khusus = sum(v('L2.E2.BEBAN_JUAL_LAIN', t, c=c) for c in C)
    pk = {c: v('L1.13.PORSI_KENA_PPN', t, c=c) for c in C}
    piut = {c: neto_c[c] * (1 + pk[c] * TPPN) * v('L1.14.DSO', t, c=c) / D for c in C}
    ckpn = {c: piut[c] * v('L1.14.CKPN_PCT', t, c=c) for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = sum(FA[t][a]['peny'] for a in A if FA[t][a]['tuj'] == 'JUAL') + sum(LS[t][l]['peny'] for l in L_ if LS[t][l]['tuj'] == 'JUAL')
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + jual_khusus
    # beban umum
    ga = {g: sum(v(g, t, d=d) for d in DEPT) * I for g in GA_ID}
    ga_tot = sum(ga.values())
    peny_umum = sum(FA[t][a]['peny'] for a in A if FA[t][a]['tuj'] == 'UMUM') + sum(LS[t][l]['peny'] for l in L_ if LS[t][l]['tuj'] == 'UMUM')
    imbal = v('L1.9.IMBALAN_KERJA', t)
    alok_bersama = v('L1.18.BIAYA_BERSAMA', t) * v('L1.18.PORSI_ENTITAS', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + imbal + PP[t]['amort'] + alok_bersama
    # lain-lain
    laba_lepas = sum(FA[t][a]['laba'] for a in A)
    prov_beban = v('L1.12.PROVISI_BEBAN', t)
    lain_in = v('L1.15.LAIN_LAIN', t)
    lain = laba_lepas + lain_in - prov_beban
    ebit = pend - hpp - bj - bu + lain
    peny_tot = sum(FA[t][a]['peny'] for a in A) + sum(LS[t][l]['peny'] for l in L_)
    bunga = {f: st['pinj'][f] * v('L1.12.BUNGA_PCT', t, f=f) / 12 for f in FAS}
    bunga_sewa = sum(LS[t][l]['bunga'] for l in L_)
    pdpt_bunga = v('L1.15.PDPT_BUNGA', t)
    keu = sum(bunga.values()) + bunga_sewa - pdpt_bunga
    lsp = ebit - keu
    # PPh (K-83)
    kor = v('L1.13.KOREKSI', t)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += kor
    pkp = st['lsp_ytd'] + st['kor_ytd'] - v('L1.13.RUGI_FISKAL_AWAL', t)
    pph_ytd = max(F(0), pkp) * v('L1.13.TARIF_PPH', t)
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    ptg_akhir = v('L1.13.PAJAK_TANGGUHAN_SALDO', t)
    b_ptg = st['ptg'] - ptg_akhir
    lb = lsp - pph - b_ptg
    oci = -v('L1.9.UKUR_ULANG', t)
    # PPN
    ppn_k = (sum(neto_c[c] * pk[c] for c in C) + sum(afal.values())) * TPPN
    beli_b = sum(BH[t][m]['beli_rp'] for m in M)
    pool_tunai = CO[t]['_']['pool_tunai']; energi = CO[t]['_']['energi']
    dasar_lain = ga_tot + pool_tunai + energi + kirim + promosi + listing + jual_khusus
    capex = sum(FA[t][a]['capex'] for a in A)
    ppn_m = (beli_b + dasar_lain + capex) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph25, pph29 = v('L1.13.PPH25', t), v('L1.13.BAYAR_PPH29', t)
    pph_akhir = st['pph'] + pph - pph25 - pph29
    # modal kerja
    ub = beli_b * (1 + TPPN * PMASUK) * v('L1.14.DPO_BAHAN', t) / D
    ul = dasar_lain * (1 + TPPN * PMASUK) * v('L1.14.DPO_LAIN', t) / D
    akr = (ga_tot + pool_tunai + energi) * v('L1.12.HARI_AKRUAL', t) / D
    pesangon = v('L1.9.BAYAR_PESANGON', t)
    imb = st['imb'] + imbal - pesangon + v('L1.9.UKUR_ULANG', t)
    prov = st['prov'] + prov_beban - v('L1.12.PROVISI_PAKAI', t)
    umc = {c: v('L1.14.UM_PELANGGAN', t, c=c) for c in C}; ump = v('L1.14.UM_PEMASOK', t)
    pers_b = sum(BH[t][m]['ev'] for m in M); pers_w = sum(CO[t][p]['wip1'] for p in P); pers_j = sum(CO[t][p]['fg1'] for p in P)
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    mka = sum(piut.values()) - sum(ckpn.values()) + pers_b + pers_w + pers_j + ump + PP[t]['akhir']
    mkl = ub + ul + sum(umc.values()) + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + prov
    # arus kas (K-103)
    op = lb + peny_tot + b_ptg - laba_lepas - (mka - st['mka']) + (mkl - st['mkl'])
    # pengukuran kembali: kenaikan liabilitas imbalan lewat OCI (nonkas) ikut kenaikan MK liab; penyesuaian K-103 menetralkannya
    op += -v('L1.9.UKUR_ULANG', t)
    hasil = sum(FA[t][a]['hasil'] for a in A)
    inv = hasil - capex
    cair = sum(v('L1.12.CAIR', t, f=f) for f in KI); angs = sum(v('L1.12.ANGSURAN', t, f=f) for f in KI)
    pokok_sewa = sum(LS[t][l]['pokok'] for l in L_)
    setor_modal, dividen = v('L1.13.SETOR_MODAL', t), v('L1.13.DIVIDEN', t)
    fin0 = cair - angs - pokok_sewa + setor_modal - dividen
    kas_pre = st['kas'] + op + inv + fin0
    kas_min = v('L1.12.KAS_MIN', t)
    rk = RK[0]; plafon = v('L1.12.PLAFON', t, f=rk)
    if kas_pre < kas_min: rv = min(kas_min - kas_pre, plafon - st['pinj'][rk])
    else: rv = -min(kas_pre - kas_min, st['pinj'][rk])
    fin = fin0 + rv
    kas = kas_pre + rv
    pinj = dict(st['pinj'])
    for f in KI: pinj[f] = st['pinj'][f] + v('L1.12.CAIR', t, f=f) - v('L1.12.ANGSURAN', t, f=f)
    pinj[rk] = st['pinj'][rk] + rv
    # kas metode langsung (pemeriksaan independen)
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['upahvar'] - (SD[t][k]['ug'] - st['ug'][k]) + SD[t][k]['bpjs'] -
                  (SD[t][k]['ub'] - st['ubp'][k]) + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    masuk = (sum(neto_c[c] * (1 + pk[c] * TPPN) for c in C) - (sum(piut.values()) - sum(st['piut'].values()))
             + sum(afal.values()) * (1 + TPPN) + hasil + pdpt_bunga + lain_in + max(F(0), rv) + cair + setor_modal)
    keluar = (beli_b * (1 + TPPN * PMASUK) - (ub - st['ub']) + dasar_lain * (1 + TPPN * PMASUK) - (ul - st['ul']) - (akr - st['akr'])
              + komisi + sdm_kas + pesangon + PP[t]['bayar'] + capex * (1 + TPPN * PMASUK) + sum(LS[t][l]['bayar'] for l in L_)
              + sum(bunga.values()) + angs + setor + pph25 + pph29 + dividen + max(F(0), -rv) + alok_bersama)
    kas_langsung = st['kas'] + masuk - keluar
    # neraca
    fa_h = sum(FA[t][a]['h'] for a in A); fa_ak = sum(FA[t][a]['ak'] for a in A); adp = sum(FA[t][a]['adp'] for a in A)
    rou = sum(LS[t][l]['rou'] for l in L_); liab_sewa = sum(LS[t][l]['liab'] for l in L_)
    sl = st['sl'] + lb - dividen
    akum_oci = st['oci'] + oci
    modal = st['modal'] + setor_modal
    aset = kas + mka + (fa_h - fa_ak) + adp + rou + ptg_akhir
    liab = mkl + sum(pinj.values()) + liab_sewa
    ek = modal + sl + akum_oci
    R[t] = dict(rev=rev, neto_c=neto_c, afal=afal, pend=pend, hpp_p=hpp_p, idle=idle, afk=afk, hpp=hpp, vol_c=vol_c, kirim=kirim,
                komisi=komisi, promosi=promosi, listing=listing, jual_khusus=jual_khusus, pk=pk, piut=piut, ckpn=ckpn, bck=bck,
                peny_jual=peny_jual, bj=bj, ga=ga, ga_tot=ga_tot, peny_umum=peny_umum, imbal=imbal, bu=bu, laba_lepas=laba_lepas,
                lain_in=lain_in, prov_beban=prov_beban, lain=lain, ebit=ebit, peny_tot=peny_tot, ebitda=ebit + peny_tot, bunga=bunga,
                bunga_sewa=bunga_sewa, pdpt_bunga=pdpt_bunga, keu=keu, lsp=lsp, kor=kor, lsp_ytd=st['lsp_ytd'], kor_ytd=st['kor_ytd'],
                pkp=pkp, pph_ytd=pph_ytd, pph=pph, b_ptg=b_ptg, ptg=ptg_akhir, lb=lb, oci=oci, ppn_k=ppn_k, beli_b=beli_b,
                pool_tunai=pool_tunai, energi=energi, dasar_lain=dasar_lain, capex=capex, ppn_m=ppn_m, setor=setor,
                ppn_awal=st['ppn'], ppn_akhir=ppn_akhir, pph_awal=st['pph'], pph25=pph25, pph29=pph29, pph_akhir=pph_akhir,
                ub=ub, ul=ul, akr=akr, pesangon=pesangon, imb=imb, prov=prov, umc=umc, ump=ump, pers_b=pers_b, pers_w=pers_w,
                pers_j=pers_j, thr=thr, bon=bon, ug=ug, ubp=ubp, mka=mka, mkl=mkl, mka0=st['mka'], mkl0=st['mkl'], op=op,
                hasil=hasil, inv=inv, cair=cair, angs=angs, pokok_sewa=pokok_sewa, setor_modal=setor_modal, dividen=dividen,
                fin0=fin0, kas_pre=kas_pre, kas_min=kas_min, rv=rv, fin=fin, kas0=st['kas'], kas=kas, kas_langsung=kas_langsung,
                fa_h=fa_h, fa_ak=fa_ak, adp=adp, rou=rou, liab_sewa=liab_sewa, pinj=pinj, pinj0=dict(st['pinj']), sl=sl,
                sl0=st['sl'], akum_oci=akum_oci, modal=modal, aset=aset, liab=liab, ek=ek, prepaid=PP[t]['akhir'],
                alok_bersama=alok_bersama, imb0=st['imb'], akr0=st['akr'])
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, prov=prov, ptg=ptg_akhir,
              pinj=pinj, sl=sl, oci=akum_oci, modal=modal, ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K},
              mka=mka, mkl=mkl)

# ------------------------------------------------------------------ pemeriksaan sendiri
CHECK = []
for t in T:
    x = R[t]; c_ = CO[t]['_']
    alok_tot = sum(sum(CO[t][p]['alok'].values()) for p in P)
    pool_basis = sum(c_['pool'].values())
    upah_tot = sum(CO[t][p]['upah']['tot'] for p in P)
    bahan_ok = max(abs(BH[t][m]['ev'] - BH[t][m]['eq'] * BH[t][m]['avg']) for m in M)
    CHECK.append(dict(t=t, neraca=x['aset'] - x['liab'] - x['ek'], kas_langsung=x['kas'] - x['kas_langsung'],
                      kas_mutasi=x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas'],
                      pool=pool_basis - alok_tot - c_['idle'], upah=upah_tot - c_['total_L'], bahan=bahan_ok,
                      gerak=c_['gerak_tot'] - sum(CO[t][p]['ovh_gerak'] for p in P)))
OPEN_CHECK = dict(neraca=O['aset'] - O['liab'] - O['ek'], tb=sum(TB0.values()))

if __name__ == '__main__':
    for c in CHECK: print({k: (float(x) if not isinstance(x, str) else x) for k, x in c.items()})
    print('pembuka', {k: float(x) for k, x in OPEN_CHECK.items()})
    for t in T:
        x = R[t]
        print(t, 'pend', float(x['pend']), 'hpp', float(x['hpp']), 'lb', float(x['lb']), 'kas', float(x['kas']), 'rv', float(x['rv']),
              'util', float(CAP[t]['umax']), CAP[t]['penentu'], 'fs', float(CAP[t]['fs']), 'shift', {s: int(CAP[t]['shift'][s]) for s in S if CAP[t]['shift'][s]})
