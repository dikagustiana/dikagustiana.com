# Hitung tangan KUNCI OPS-49 (E5 rawat inap + E8 layanan), langsung dari KEBIJAKAN.md dan masukan/.
# Tidak membaca registry, mesin, atau hasil mesin. Presisi penuh (Fraction); pembulatan hanya di tulis.py.
import csv
from fractions import Fraction as F

OUT = '/home/claude/backtest/OPS-49'
MAS = OUT + '/masukan'
def rd(p): return list(csv.DictReader(open(p, encoding='utf-8')))

# ------------------------------------------------------------------ masukan
PER = rd(MAS + '/periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
assert all(r['status'] == 'BP' for r in PER)
ANG = rd(MAS + '/anggota.csv')
def ang(d, l): return [r['anggota'] for r in ANG if r['dimensi'] == d and r['lingkup'] == l]
def atr(d, l, a_, kunci):
    for r in ANG:
        if r['dimensi'] == d and r['lingkup'] == l and r['anggota'] == a_:
            for kv in r['atribut'].split(';'):
                if kv.startswith(kunci + '='): return kv.split('=', 1)[1]
TP, C, Q, M5, J, G5 = [ang(d, 'E5') for d in 'tcqmjg']
LN, RL, AL, M8, G8 = [ang(d, 'E8') for d in 'prsmg']
assert ang('c', 'E8') == C == ang('c', 'L1')
K, A, FAS = ang('k', 'L1'), ang('a', 'L1'), ang('f', 'L1')
DEPT, SEWA = ang('d', 'L1')[0], ang('l', 'L1')[0]
assert len(G5) == len(G8) == 10
ISI = {}
for r in rd(MAS + '/isian.csv'):
    kk = (r['id'], frozenset(x for x in r['indeks'].split('|') if x), r['periode'])
    assert kk not in ISI, kk
    ISI[kk] = r['nilai']
DIPAKAI = set()
def raw(id_, t='*', /, **ix):
    fs = frozenset(f'{a}={b}' for a, b in ix.items())
    for p in (t, '*'):
        if (id_, fs, p) in ISI:
            DIPAKAI.add((id_, fs, p)); return ISI[(id_, fs, p)]
    return None
def g(id_, t='*', /, **ix):
    v = raw(id_, t, **ix)
    return F(v) if v not in (None, '') else F(0)
SAL = {}
for r in rd(MAS + '/saldo_awal.csv'): SAL[(r['id'], r['indeks'])] = F(r['nilai'])
def s0(id_, idx=''): return SAL.get((id_, idx), F(0))
TB0 = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}

# input skenario dan blok yang harus kosong (K-08, K-09, K-17, K-115, K-68, K-93, K-154)
for (id_, _, _), v in ISI.items():
    assert not id_.startswith('L1.17.'), id_
KOSONG = ('L2.E5.MIN_TAGIH L2.E5.HARI_TUTUP L2.E5.DEPOSIT_POTONG L2.E8.BEBAN_JUAL_LAIN L1.8.KIRIM_UNIT L1.9.HC_KHUSUS L2.E5.TARIF_BORONG '
          'L1.12.CAIR L1.12.SISA_MASA_AWAL L1.13.SETOR_MODAL L1.13.RUGI_FISKAL_AWAL L1.14.UM_PELANGGAN L1.14.UM_PEMASOK L1.14.TALANGAN '
          'L2.E8.DINAS_UNIT L2.E8.PORSI_KAPITAL L2.E5.PORSI_INTERNAL L2.E8.PORSI_INTERNAL L2.E5.PUNGUT_PCT L2.E5.TARIF_SELISIH '
          'L2.E5.HARGA_USD L2.E8.HARGA_USD L1.1.KURS').split()
assert not {k[0] for k in ISI} & set(KOSONG)

def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())
def mi(ym):
    y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
def nxt(i): return T[i + 1] if i < len(T) - 1 else T[i]          # K-03
def bagi(a, b): return a / b if b else F(0)                       # pembagi yang dijaga (P.b)

# ------------------------------------------------------------------ kalender dan indeks (K-05, K-07)
IINF, IUPAH, HK = {}, {}, {}
a, b = F(1), F(1)
for t in T:
    a *= 1 + g('L1.1.INFLASI', t); b *= 1 + g('L1.1.NAIK_UPAH', t)
    IINF[t], IUPAH[t] = a, b
    HK[t] = DAYS[t] - g('L1.1.HARI_LIBUR', t)

S3 = 'L3.OPS49.'
VIS, TIN = Q
BMHP = M5[0]; LIS = J[0]
# ------------------------------------------------------------------ E5 kegiatan dan pendapatan (K-10..K-23a)
V = {}
for t in T:
    D = DAYS[t]
    sedia = {k: g(S3 + 'TEMPAT_TIDUR', t, t=k) - g(S3 + 'TT_TUTUP', t, t=k) for k in TP}
    kap = {k: sedia[k] * D for k in TP}
    luas = {k: sedia[k] * g('L2.E5.LUAS_UNIT', t, t=k) for k in TP}
    alos = {k: g(S3 + 'ALOS', t, t=k) for k in TP}
    minta = {(k, c): g(S3 + 'ADMISI', t, t=k, c=c) * alos[k] for k in TP for c in C}
    minta_t = {k: sum(minta[k, c] for c in C) for k in TP}
    jual = {(k, c): minta[k, c] if minta_t[k] <= kap[k] else minta[k, c] * kap[k] / minta_t[k] for k in TP for c in C}
    jual_t = {k: sum(jual[k, c] for c in C) for k in TP}
    hari = sum(jual_t.values())
    okup = hari / sum(kap.values())
    rev = {}
    for k in TP:
        for c in C:
            tar = g(S3 + 'TARIF_KAMAR', t, t=k, c=c)
            pk = raw(S3 + 'TARIF_PAKET_KASUS', t, t=k, c=c)
            gap = max(F(0), (tar - F(pk) / alos[k]) / tar) if pk is not None and tar else F(0)
            pct = gap + g(S3 + 'KLAIM_DITOLAK', t, t=k, c=c)
            kot = jual[k, c] * tar
            pot = kot * g(S3 + 'DISKON_KAMAR', t, t=k, c=c)
            kl = (kot - pot) * pct
            rev[k, c] = dict(tar=tar, gap=gap, pct=pct, kot=kot, pot=pot, kl=kl, neto=kot - pot - kl)
    inten = {(q, k): g(S3 + 'VISITE_PER_HARI', t, q=q, t=k) for q in Q for k in TP}
    vol = {(q, c): sum(jual[k, c] * inten[q, k] for k in TP) for q in Q for c in C}
    vol_q = {q: sum(vol[q, c] for c in C) for q in Q}
    lay = {(q, c): vol[q, c] * g(S3 + 'TARIF_VISITE', t, q=q, c=c) for q in Q for c in C}
    rata_q = {q: bagi(sum(lay[q, c] for c in C), vol_q[q]) for q in Q}
    jasa_v = {q: rata_q[q] * g(S3 + 'RASIO_JASA_VISITE', t, q=q) for q in Q}
    kamar_c = {c: sum(rev[k, c]['neto'] for k in TP) for c in C}
    lay_c = {c: sum(lay[q, c] for q in Q) for c in C}
    neto5 = {c: kamar_c[c] + lay_c[c] for c in C}
    jo = {k: jual_t[k] * g(S3 + 'JAM_PERAWAT_HARI', t, t=k) for k in TP}
    ja = {k: jual_t[k] * g('L2.E5.JAM_ALAT_UNIT', t, t=k) for k in TP}
    # upah variabel E5 (K-52)
    jam_h = sum(jo[k] for k in TP if atr('t', 'E5', k, 'L2.E5.BASIS_UPAH') == 'JAM')
    tjam = g('L1.9.TARIF_JAM_HARIAN', t)
    uv5_h = jam_h * tjam * IUPAH[t]
    uv5_v = sum(vol_q[q] * jasa_v[q] for q in Q) * IUPAH[t]
    V[t] = dict(sedia=sedia, kap=kap, luas=luas, alos=alos, minta=minta, minta_t=minta_t, jual=jual, jual_t=jual_t, hari=hari, okup=okup,
                rev=rev, vol=vol, vol_q=vol_q, lay=lay, rata_q=rata_q, jasa_v=jasa_v, kamar_c=kamar_c, lay_c=lay_c, neto5=neto5,
                jo=jo, ja=ja, jo_tot=sum(jo.values()), ja_tot=sum(ja.values()), jam_h=jam_h, uv5_h=uv5_h, uv5_v=uv5_v, uv5=uv5_h + uv5_v)

# ------------------------------------------------------------------ E8 kegiatan dan pendapatan (K-110..K-122, K-127)
W = {}
HCL = g('L1.9.HC_DASAR', k='LANGSUNG')
for t in T:
    org, hrn, hadir, reg, kapj, jam_hr = {}, {}, {}, {}, {}, {}
    for r in RL:
        org[r] = HCL * g(S3 + 'PORSI_PERAN', t, r=r)
        hrn[r] = g('L2.E8.HC_HARIAN_R', t, r=r)
        hadir[r] = HK[t] - g(S3 + 'HARI_ABSEN_RS', t, r=r)
        js = g(S3 + 'JAM_KERJA_ORANG', t, r=r)
        reg[r] = (org[r] + hrn[r]) * js * hadir[r]
        kapj[r] = reg[r] + g('L2.E8.JAM_LEMBUR', t, r=r)
        jam_hr[r] = hrn[r] * js * hadir[r]
    tagih = {(p, c): g(S3 + 'PERMINTAAN_LAYANAN', t, p=p, c=c) - g(S3 + 'DITOLAK_LAYANAN', t, p=p, c=c) for p in LN for c in C}
    tagih_p = {p: sum(tagih[p, c] for c in C) for p in LN}
    tt_p = {p: sum(g('L2.E8.VOL_TAK_TAGIH', t, p=p, c=c) for c in C) for p in LN}
    kerja = {p: tagih_p[p] + tt_p[p] for p in LN}
    ul_ = {p: g('L2.E8.ULANG_PCT', t, p=p) for p in LN}; qc = {p: g('L2.E8.QC_PCT', t, p=p) for p in LN}
    tg = {p: g('L2.E8.TUNGGU_PCT', t, p=p) for p in LN}
    ju = {(p, r): g(S3 + 'JAM_PER_LAYANAN', t, p=p, r=r) for p in LN for r in RL}
    jd = {r: sum(tagih_p[p] * ju[p, r] + tt_p[p] * ju[p, r] + kerja[p] * ju[p, r] * (ul_[p] + qc[p] + tg[p]) for p in LN) for r in RL}
    util = {r: bagi(jd[r], reg[r]) for r in RL}
    penentu = max(util.values())
    terserap = min(F(1), bagi(sum(jd.values()), sum(kapj.values())))
    jo8 = {p: kerja[p] * sum(ju[p, r] for r in RL) * (1 + ul_[p] + qc[p] + tg[p]) for p in LN}
    jau = {(p, s): g(S3 + 'JAM_ALAT_LAYANAN', t, p=p, s=s) for p in LN for s in AL}
    ja8 = {p: kerja[p] * sum(jau[p, s] for s in AL) * (1 + ul_[p]) for p in LN}
    alat_sedia = {s: g(S3 + 'UNIT_ALAT_RS', t, s=s) * g(S3 + 'JAM_ALAT_HARI', t, s=s) * HK[t] * (1 - g(S3 + 'HENTI_ALAT_RS', t, s=s)) for s in AL}
    alat_util = {s: bagi(sum(kerja[p] * jau[p, s] * (1 + ul_[p]) for p in LN), alat_sedia[s]) for s in AL}
    rev = {}
    for p in LN:
        for c in C:
            tar = g(S3 + 'TARIF_LAYANAN_RS', t, p=p, c=c)
            pk = raw(S3 + 'TARIF_PAKET_LAYANAN', t, p=p, c=c)
            gap = max(F(0), (tar - F(pk)) / tar) if pk is not None and tar else F(0)
            pct = gap + g(S3 + 'KLAIM_DITOLAK_LAYANAN', t, p=p, c=c)
            kot = tagih[p, c] * tar
            pot = kot * g(S3 + 'DISKON_LAYANAN', t, p=p, c=c)
            kl = (kot - pot) * pct
            rev[p, c] = dict(tar=tar, gap=gap, pct=pct, kot=kot, pot=pot, kl=kl, neto=kot - pot - kl)
    neto8 = {c: sum(rev[p, c]['neto'] for p in LN) for c in C}
    rata_p = {p: bagi(sum(rev[p, c]['kot'] for c in C), tagih_p[p]) for p in LN}
    jm_unit = {p: rata_p[p] * g(S3 + 'RASIO_JASA_MEDIS', t, p=p) for p in LN}
    jm = {p: kerja[p] * jm_unit[p] * IINF[t] for p in LN}
    lain8 = {p: g('L2.E8.BIAYA_LAIN', t, p=p) for p in LN}
    uv8 = sum(jam_hr.values()) * g('L1.9.TARIF_JAM_HARIAN', t) * IUPAH[t]
    W[t] = dict(org=org, hrn=hrn, hadir=hadir, reg=reg, kapj=kapj, jam_hr=jam_hr, tagih=tagih, tagih_p=tagih_p, tt_p=tt_p, kerja=kerja,
                ul=ul_, qc=qc, tg=tg, ju=ju, jd=jd, util=util, penentu=penentu, terserap=terserap, jo=jo8, ja=ja8, jo_tot=sum(jo8.values()),
                ja_tot=sum(ja8.values()), alat_util=alat_util, rev=rev, neto8=neto8, rata_p=rata_p, jm_unit=jm_unit, jm=jm, lain=lain8, uv8=uv8)

# ------------------------------------------------------------------ bahan (K-24..K-27, K-123..K-125)
US5T = {t: {(k, m): V[t]['jual_t'][k] * g(S3 + 'BMHP_HARI', t, t=k, m=m) for k in TP for m in M5} for t in T}
US5Q = {t: {(q, m): V[t]['vol_q'][q] * g('L2.E5.RESEP_LAYANAN', t, q=q, m=m) for q in Q for m in M5} for t in T}
US8 = {t: {(p, m): W[t]['kerja'][p] * g(S3 + 'PAKAI_LAYANAN_STD', t, p=p, m=m) * (1 + W[t]['ul'][p]) * (1 + g(S3 + 'SUSUT_ED', t, m=m))
           for p in LN for m in M8} for t in T}
def pakai5(t, m): return sum(US5T[t][k, m] for k in TP) + sum(US5Q[t][q, m] for q in Q)
def pakai8(t, m): return sum(US8[t][p, m] for p in LN)
def stok(eng, daftar, pakai, idh, idd):
    H = {t: {} for t in T}
    for m in daftar:
        sq, sv = s0(f'L2.{eng}.STOK_UNIT', 'm=' + m), s0(f'L2.{eng}.SALDO_BAHAN', 'm=' + m)
        for i, t in enumerate(T):
            use, use_n = pakai(t, m), pakai(nxt(i), m)
            dio = g(idd, t, m=m)
            target = use_n * dio / DAYS[t]
            beli = max(F(0), use + target - sq)
            h = g(idh, t, m=m); rp = beli * h
            avg = bagi(sv + rp, sq + beli)
            H[t][m] = dict(sq=sq, sv=sv, use=use, use_n=use_n, dio=dio, target=target, beli=beli, h=h, beli_rp=rp, avg=avg, use_rp=use * avg,
                           eq=sq + beli - use, ev=sv + rp - use * avg)
            sq, sv = H[t][m]['eq'], H[t][m]['ev']
    return H
B5 = stok('E5', M5, pakai5, S3 + 'HARGA_BMHP_BANGSAL', S3 + 'HARI_STOK_BANGSAL')
B8 = stok('E8', M8, pakai8, S3 + 'HARGA_OBAT_BMHP', S3 + 'HARI_STOK_OBAT')

# ------------------------------------------------------------------ aset tetap, sewa, biaya dibayar di muka (K-60..K-65)
FA = {t: {} for t in T}
TUJ = {a_: atr('a', 'L1', a_, 'L1.11.TUJUAN') for a_ in A}
for a_ in A:
    umur, sisa = g('L1.11.UMUR', a=a_), g('L1.11.NILAI_SISA', a=a_)
    tgl, siap, lepas = raw('L1.11.TGL', a=a_), raw('L1.11.BULAN_SIAP', a=a_), raw('L1.11.BULAN_LEPAS', a=a_)
    harga, akum, adp = s0('L1.11.HARGA', 'a=' + a_), s0('L1.11.AKUM', 'a=' + a_), s0('L1.11.ADP', 'a=' + a_)
    assert harga == g('L1.11.HARGA_AWAL', a=a_) and akum == g('L1.11.AKUM_AWAL', a=a_)
    assert TUJ[a_] == raw('L1.11.TUJUAN', a=a_)
    for t in T:
        d = dict(h0=harga, ak0=akum, adp0=adp, capex=g('L1.11.CAPEX', t, a=a_), hasil=g('L1.11.HASIL_JUAL', t, a=a_), peny=F(0), laba=F(0),
                 pindah=F(0), umur=umur, sisa=sisa)
        adp += d['capex']
        if siap == t: d['pindah'] = adp; harga += adp; adp = F(0)
        if lepas == t:
            d['laba'] = d['hasil'] - (harga - akum); harga = akum = F(0)
        else:
            st_ = tgl or siap
            if harga > 0 and mi(st_) <= mi(t) < mi(st_) + umur:
                d['peny'] = (harga - sisa) / umur; akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp); FA[t][a_] = d
def peny(t, tuj): return sum(FA[t][a_]['peny'] for a_ in A if TUJ[a_] == tuj)

SMULAI, SMASA = raw('L1.12.MULAI_SEWA', l=SEWA), int(g('L1.12.MASA_SEWA', l=SEWA))
r_ = g('L1.12.DISKONTO', l=SEWA) / 12
PV = sum(g('L1.12.BAYAR_SEWA', SMULAI, l=SEWA) / (1 + r_) ** n for n in range(SMASA))       # anuitas di muka
assert atr('l', 'L1', SEWA, 'L1.12.TUJUAN_SEWA') == 'PABRIK'
LS = {}; liab = rou = F(0)
for t in T:
    d = dict(liab0=liab, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0))
    if mi(SMULAI) <= mi(t) < mi(SMULAI) + SMASA:
        if t == SMULAI: d['tambah'] = PV; liab += PV; rou += PV
        else: d['bunga'] = liab * r_; liab += d['bunga']
        d['bayar'] = g('L1.12.BAYAR_SEWA', t, l=SEWA); liab -= d['bayar']
        d['peny'] = PV / SMASA; rou -= d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga']); LS[t] = d
PP = {}; pre0 = pre = s0('L1.12.PREPAID_SALDO'); MM = int(g('L1.12.MASA_MANFAAT'))
for i, t in enumerate(T):
    am = pre0 / MM if i < MM else F(0)
    for tb in T:
        if mi(tb) <= mi(t) < mi(tb) + MM: am += g('L1.12.PREPAID_BAYAR', tb) / MM
    by = g('L1.12.PREPAID_BAYAR', t)
    PP[t] = dict(awal=pre, bayar=by, amort=am, akhir=pre + by - am); pre = PP[t]['akhir']

# ------------------------------------------------------------------ SDM (K-50..K-58)
SD = {t: {} for t in T}
thr_b = {k: s0('L1.9.UTANG_THR', 'k=' + k) for k in K}; bon_b = {k: s0('L1.9.UTANG_BONUS', 'k=' + k) for k in K}
def batas(id_, d):
    v = raw(id_); return min(d, F(v)) if v not in (None, '') else d
for t in T:
    nm = int(t[-2:])
    for k in K:
        hc = g('L1.9.HC_DASAR', t, k=k)
        dasar = (g('L1.9.GAJI_POKOK', t, k=k) + g('L1.9.TUNJANGAN', t, k=k)) * IUPAH[t]
        gaji = hc * dasar * (1 + g('L1.9.LEMBUR_PCT', t, k=k))
        uh = V[t]['uv5'] + W[t]['uv8'] if k == 'LANGSUNG' else F(0)
        thr = hc * dasar * g('L1.9.FAKTOR_THR', t, k=k) / 12; bon = hc * dasar * g('L1.9.FAKTOR_BONUS', t, k=k) / 12
        ir = {n: hc * batas('L1.9.BATAS_' + n, dasar) * g('L1.9.TARIF_' + n, t) for n in ('KES', 'JHT', 'JKK', 'JKM', 'JP')}
        bpjs = sum(ir.values())
        thr0, bon0 = thr_b[k], bon_b[k]
        thr_by = thr0 + thr if nm == g('L1.9.BULAN_THR', t) else F(0)
        bon_by = bon0 + bon if nm == g('L1.9.BULAN_BONUS', t) else F(0)
        thr_b[k] = thr0 + thr - thr_by; bon_b[k] = bon0 + bon - bon_by
        SD[t][k] = dict(hc=hc, dasar=dasar, gaji=gaji, uh=uh, thr=thr, bon=bon, ir=ir, bpjs=bpjs, tot=gaji + uh + thr + bon + bpjs,
                        thr0=thr0, thr_by=thr_by, thr_ak=thr_b[k], bon_by=bon_by, bon_ak=bon_b[k],
                        ug=(gaji + uh) * g('L1.9.HARI_BAYAR_GAJI', t) / DAYS[t], ub=bpjs * g('L1.9.HARI_BAYAR_BPJS', t) / DAYS[t])

# ------------------------------------------------------------------ pool dan beban pokok (K-28..K-38, K-129..K-138)
def alokasi(G, pool, varp, gerak, basis, fs, X, idx):
    """gerak = {pool: Rp}; basis = {pool: {anggota: jumlah}}"""
    var = {x: pool[x] * varp[x] for x in G}; tet = {x: pool[x] - var[x] for x in G}
    ser = {x: tet[x] * fs for x in G}
    idle = sum(tet[x] - ser[x] for x in G)
    alok = {z: {x: (var[x] + ser[x]) * basis[x][z] / sum(basis[x].values()) for x in G} for z in X}
    gr = {z: sum(gerak[x] * basis[x][z] / sum(basis[x].values()) for x in gerak) for z in X}
    ovh = {z: sum(alok[z].values()) + gr[z] for z in X}
    return dict(pool=pool, var=var, tet=tet, ser=ser, idle=idle, alok=alok, gerak=gerak, gerak_z=gr, ovh=ovh, fs=fs)
CO = {}
for t in T:
    I = IINF[t]; v = V[t]; w = W[t]; por5, por8 = g(S3 + 'PORSI_BERSAMA_E5', t), g(S3 + 'PORSI_BERSAMA_E8', t)
    peny_p = peny(t, 'PABRIK') + LS[t]['peny']
    bersama = {'SDM_TL': SD[t]['TIDAK_LANGSUNG']['tot'], 'STAF': SD[t]['STAF_PABRIK']['tot'], 'PENY': peny_p, 'LANGSUNG': SD[t]['LANGSUNG']['tot']}
    # E5
    en_t = {k: v['jual_t'][k] * sum(g(S3 + 'ENERGI_HARI', t, t=k, j=j) * g(S3 + 'HARGA_ENERGI_RS', t, j=j) for j in J) * I for k in TP}
    en_q = {q: v['vol_q'][q] * sum(g('L2.E5.ENERGI_UNIT_Q', t, q=q, j=j) * g(S3 + 'HARGA_ENERGI_RS', t, j=j) for j in J) * I for q in Q}
    dsr5 = [g('L2.E5.POOL_LISTRIK_DASAR', t), g(S3 + 'POOL_AIR_RS', t), g('L2.E5.POOL_PEML_ALAT_DASAR', t), g(S3 + 'POOL_BANGUNAN_RS', t),
            g(S3 + 'POOL_BERSIH_RS', t), g('L2.E5.POOL_MUTU_DASAR', t), g(S3 + 'POOL_ASURANSI_RS', t)]
    pool5 = dict(zip(G5, [bersama['SDM_TL'] * por5, bersama['STAF'] * por5, peny_p * por5] + [x * I for x in dsr5]))
    gerak5 = {G5[3]: g('L2.E5.POOL_LISTRIK_TARIF', t) * v['ja_tot'] * I, G5[4]: g('L2.E5.POOL_AIR_TARIF', t) * v['hari'] * I,
              G5[5]: g('L2.E5.POOL_PEML_ALAT_TARIF', t) * v['ja_tot'] * I}
    bs5 = dict(zip(G5, [v['jo'], v['jo'], v['ja'], v['ja'], v['jual_t'], v['ja'], v['luas'], v['luas'], v['jual_t'], v['ja']]))
    e5 = alokasi(G5, pool5, {x: g('L2.E5.POOL_VAR_PCT', t, g=x) for x in G5}, gerak5, bs5, min(F(1), v['okup'] / g(S3 + 'BOR_NORMAL', t)), TP, t)
    upah_t = {k: bersama['LANGSUNG'] * por5 * v['jo'][k] / v['jo_tot'] for k in TP}
    bh_t = {k: sum(US5T[t][k, m] * B5[t][m]['avg'] for m in M5) for k in TP}
    bh_q = {q: sum(US5Q[t][q, m] * B5[t][m]['avg'] for m in M5) for q in Q}
    hpp_t = {k: bh_t[k] + upah_t[k] + en_t[k] + e5['ovh'][k] for k in TP}
    hpp_q = {q: bh_q[q] + en_q[q] for q in Q}
    hpp5 = sum(hpp_t.values()) + sum(hpp_q.values()) + e5['idle']
    energi = sum(en_t.values()) + sum(en_q.values())
    tunai5 = sum(pool5[x] for x in G5[3:]) + sum(gerak5.values()) + energi
    # E8
    dsr8 = [g(S3 + 'POOL_ALAT_MEDIS', t), g('L2.E8.POOL_KENDARAAN_DASAR', t), g(S3 + 'POOL_LISENSI_RS', t), g('L2.E8.POOL_UTIL_OPS_DASAR', t),
            g('L2.E8.POOL_ASURANSI_OPS_DASAR', t), g('L2.E8.POOL_PELATIHAN_DASAR', t), g('L2.E8.POOL_PEML_FASILITAS_DASAR', t)]
    pool8 = dict(zip(G8, [bersama['SDM_TL'] * por8, bersama['STAF'] * por8, peny_p * por8] + [x * I for x in dsr8]))
    gerak8 = {G8[3]: g('L2.E8.POOL_PEML_ALAT_TARIF', t) * w['ja_tot'] * I, G8[4]: g('L2.E8.POOL_KENDARAAN_TARIF', t) * w['jo_tot'] * I,
              G8[6]: g('L2.E8.POOL_UTIL_OPS_TARIF', t) * w['ja_tot'] * I}
    ls8 = {p: g('L2.E8.LUAS_JASA', t, p=p) for p in LN}
    bs8 = dict(zip(G8, [w['jo'], w['jo'], w['ja'], w['ja'], w['jo'], w['kerja'], w['ja'], w['jo'], w['jo'], ls8]))
    e8 = alokasi(G8, pool8, {x: g('L2.E8.POOL_VAR_PCT', t, g=x) for x in G8}, gerak8, bs8, min(F(1), w['penentu'] / g(S3 + 'UTIL_NORMAL_RS', t)), LN, t)
    up8 = bersama['LANGSUNG'] * por8
    upah_p = {p: up8 * w['terserap'] * w['jo'][p] / w['jo_tot'] for p in LN}
    bench = up8 * (1 - w['terserap'])
    bh_p = {p: sum(US8[t][p, m] * B8[t][m]['avg'] for m in M8) for p in LN}
    hpp_p = {p: bh_p[p] + upah_p[p] + w['jm'][p] + w['lain'][p] + e8['ovh'][p] for p in LN}
    hpp8 = sum(hpp_p.values()) + e8['idle'] + bench
    tunai8 = sum(pool8[x] for x in G8[3:]) + sum(gerak8.values()) + sum(w['jm'].values()) + sum(w['lain'].values())
    CO[t] = dict(por5=por5, por8=por8, peny_p=peny_p, bersama=bersama, en_t=en_t, en_q=en_q, energi=energi, e5=e5, e8=e8, upah_t=upah_t,
                 bh_t=bh_t, bh_q=bh_q, hpp_t=hpp_t, hpp_q=hpp_q, hpp5=hpp5, tunai5=tunai5, up8=up8, upah_p=upah_p, bench=bench, bh_p=bh_p,
                 hpp_p=hpp_p, hpp8=hpp8, tunai8=tunai8)

# ------------------------------------------------------------------ pendapatan, beban, pajak, kas, neraca
GA = {n: 'L1.10.' + n + '_DASAR' for n in 'SEWA_KANTOR UTIL_KANTOR KOMUNIKASI ATK PERJALANAN PROFESIONAL IZIN ASURANSI TI PEML_KANTOR REPRESENTASI SUMBANGAN BANK LAIN_UMUM'.split()}
KI, RK = FAS
assert atr('f', 'L1', KI, 'L1.12.JENIS') == 'BERJANGKA' and atr('f', 'L1', RK, 'L1.12.JENIS') == 'REVOLVER'
def per_c(id_): return {c: s0(id_, 'c=' + c) for c in C}
def per_k(id_): return {k: s0(id_, 'k=' + k) for k in K}
st = dict(kas=s0('L1.15.KAS'), piut=per_c('L1.14.PIUTANG'), ckpn=per_c('L1.14.CKPN_SALDO'), akr=s0('L1.12.AKRUAL'), ub=s0('L1.14.UTANG_BAHAN'),
          ul=s0('L1.14.UTANG_LAIN'), imb=s0('L1.9.LIAB_IMBALAN'), ppn=s0('L1.13.SALDO_PPN'), pph=s0('L1.13.UTANG_PPH'),
          ki=s0('L1.12.PINJAMAN', 'f=' + KI), rk=s0('L1.12.PINJAMAN', 'f=' + RK), modal=s0('L1.13.MODAL'), oci=s0('L1.13.AKUM_OCI'),
          sl=s0('L1.13.SALDO_LABA'), ug=per_k('L1.9.UTANG_GAJI'), ubp=per_k('L1.9.UTANG_BPJS'), muka=per_c('L2.E5.SALDO_MUKA'),
          dep=per_c('L2.E5.SALDO_DEPOSIT'), ak5=per_c('L2.E5.ASET_KONTRAK'), ak8=per_c('L2.E8.ASET_BELUM_TAGIH'), lk8=per_c('L2.E8.PDPT_MUKA'),
          prov=s0('L1.12.PROVISI'), dta=s0('L1.13.PAJAK_TANGGUHAN_SALDO'), lsp_y=F(0), kor_y=F(0), pph_y=F(0))
pers0 = sum(s0('L2.E5.SALDO_BAHAN', 'm=' + m) for m in M5) + sum(s0('L2.E8.SALDO_BAHAN', 'm=' + m) for m in M8)
thr0 = sum(per_k('L1.9.UTANG_THR').values()); bon0 = sum(per_k('L1.9.UTANG_BONUS').values())
SV = lambda d: sum(d.values())
mka0 = SV(st['piut']) - SV(st['ckpn']) + pers0 + SV(st['ak5']) + SV(st['ak8']) + pre0
mkl0 = (st['ub'] + st['ul'] + st['akr'] + thr0 + SV(st['ug']) + SV(st['ubp']) + bon0 + st['imb'] + st['pph'] + st['ppn'] + st['prov']
        + SV(st['muka']) + SV(st['dep']) + SV(st['lk8']))
fa0 = sum(s0('L1.11.HARGA', 'a=' + a_) - s0('L1.11.AKUM', 'a=' + a_) + s0('L1.11.ADP', 'a=' + a_) for a_ in A)
OPEN = dict(mka=mka0, mkl=mkl0, aset=st['kas'] + mka0 + fa0 + st['dta'], liab=mkl0 + st['ki'] + st['rk'], ek=st['modal'] + st['sl'] + st['oci'])
TPPN, PMSK = g('L1.13.TARIF_PPN'), g('L1.13.PORSI_PPN_MASUKAN')
PKENA = {c: g('L1.13.PORSI_KENA_PPN', c=c) for c in C}
R = {}
prev = dict(mka=mka0, mkl=mkl0)
for t in T:
    D = DAYS[t]; I = IINF[t]; v = V[t]; w = W[t]; co = CO[t]
    x = {}
    x['neto_c'] = {c: v['neto5'][c] + w['neto8'][c] for c in C}; pend = SV(x['neto_c'])
    # E5: uang muka, deposit, aset kontrak (K-18, K-19, K-19a)
    terima = {c: g('L2.E5.TERIMA_MUKA', t, c=c) for c in C}
    hitung = {c: sum(g('L2.E5.TERIMA_MUKA', tb, c=c) / g('L2.E5.MASA_MUKA', tb, c=c) for tb in T
                     if g('L2.E5.TERIMA_MUKA', tb, c=c) and mi(tb) <= mi(t) < mi(tb) + g('L2.E5.MASA_MUKA', tb, c=c)) for c in C}
    muka = {c: st['muka'][c] + terima[c] - hitung[c] for c in C}
    dpt = {c: g('L2.E5.DEPOSIT_TERIMA', t, c=c) for c in C}; dpk = {c: g('L2.E5.DEPOSIT_KEMBALI', t, c=c) for c in C}
    dep = {c: st['dep'][c] + dpt[c] - dpk[c] for c in C}
    ak5 = {c: v['kamar_c'][c] * g('L2.E5.HARI_BELUM_TAGIH', t, c=c) / D for c in C}
    # E8: aset kontrak, liabilitas kontrak, dasar tagihan (K-116)
    ak8 = {c: w['neto8'][c] * g(S3 + 'HARI_BELUM_KLAIM', t, c=c) / D for c in C}
    um8 = {c: g('L2.E8.UM_KONTRAK_TERIMA', t, c=c) for c in C}
    akui8 = {c: min(st['lk8'][c] + um8[c], w['neto8'][c]) for c in C}
    lk8 = {c: st['lk8'][c] + um8[c] - akui8[c] for c in C}
    tag8 = {c: w['neto8'][c] - (ak8[c] - st['ak8'][c]) - akui8[c] for c in C}
    # piutang dan cadangan (K-90)
    dpi = {c: v['neto5'][c] - hitung[c] + tag8[c] for c in C}
    piut = {c: dpi[c] * (1 + PKENA[c] * TPPN) * g('L1.14.DSO', t, c=c) / D for c in C}
    ckpn = {c: piut[c] * g('L1.14.CKPN_PCT', t, c=c) for c in C}
    bck = SV(ckpn) - SV(st['ckpn'])
    # beban penjualan (K-40..K-44)
    komisi = sum(x['neto_c'][c] * g('L1.8.KOMISI_PCT', t, c=c) for c in C)
    promosi = g('L1.8.PROMOSI_DASAR', t) * I
    listing = sum(g('L1.8.LISTING', t, c=c) for c in C)
    khusus = sum(g('L2.E5.BEBAN_JUAL_LAIN', t, c=c) for c in C)
    bj = komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny(t, 'JUAL') + bck + khusus
    # beban umum (K-45)
    ga = {n: g(id_, t, d=DEPT) * I for n, id_ in GA.items()}; ga_tot = SV(ga)
    imbal = g('L1.9.IMBALAN_KERJA', t)
    alok_e = g('L1.18.BIAYA_BERSAMA', t) * g('L1.18.PORSI_ENTITAS', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny(t, 'UMUM') + imbal + PP[t]['amort'] + alok_e
    # beban pokok, lain-lain, keuangan (K-100)
    hpp = co['hpp5'] + co['hpp8']
    laba_lepas = sum(FA[t][a_]['laba'] for a_ in A); hasil = sum(FA[t][a_]['hasil'] for a_ in A); capex = sum(FA[t][a_]['capex'] for a_ in A)
    pvb, pvp, ll = g('L1.12.PROVISI_BEBAN', t), g('L1.12.PROVISI_PAKAI', t), g('L1.15.LAIN_LAIN', t)
    lain = laba_lepas + ll - pvb
    ebit = pend - hpp - bj - bu + lain
    peny_at = sum(FA[t][a_]['peny'] for a_ in A); peny_tot = peny_at + LS[t]['peny']
    bki = st['ki'] * g('L1.12.BUNGA_PCT', t, f=KI) / 12; brk = st['rk'] * g('L1.12.BUNGA_PCT', t, f=RK) / 12
    pbunga = g('L1.15.PDPT_BUNGA', t)
    keu = bki + brk + LS[t]['bunga'] - pbunga
    lsp = ebit - keu
    # pajak (K-80..K-87)
    lsp_y = st['lsp_y'] + lsp; kor_y = st['kor_y'] + g('L1.13.KOREKSI', t)
    pph_y = max(F(0), lsp_y + kor_y) * g('L1.13.TARIF_PPH', t); pph = pph_y - st['pph_y']
    dta = g('L1.13.PAJAK_TANGGUHAN_SALDO', t); tangguh = st['dta'] - dta
    lb = lsp - pph - tangguh
    ukur = g('L1.9.UKUR_ULANG', t); oci = -ukur
    beli_b = sum(B5[t][m]['beli_rp'] for m in M5) + sum(B8[t][m]['beli_rp'] for m in M8)
    dppn8 = {c: tag8[c] + um8[c] for c in C}                       # K-116 revisi 10: dasar PPN E8 = tagihan + uang muka diterima
    ppn_k = sum((v['neto5'][c] - hitung[c] + terima[c] + dppn8[c]) * PKENA[c] for c in C) * TPPN
    dasar = ga_tot + co['tunai5'] + co['tunai8'] + promosi + listing + khusus
    ppn_m = (beli_b + dasar + capex) * TPPN * PMSK
    setor = max(F(0), st['ppn']); ppn = st['ppn'] + ppn_k - ppn_m - setor
    p25, p29 = g('L1.13.PPH25', t), g('L1.13.BAYAR_PPH29', t)
    upph = st['pph'] + pph - p25 - p29
    # modal kerja (K-91..K-96)
    fm = 1 + TPPN * PMSK
    ub = beli_b * fm * g('L1.14.DPO_BAHAN', t) / D; ul = dasar * fm * g('L1.14.DPO_LAIN', t) / D
    akr = (ga_tot + co['tunai5'] + co['tunai8']) * g('L1.12.HARI_AKRUAL', t) / D
    pes = g('L1.9.BAYAR_PESANGON', t)
    imb = st['imb'] + imbal - pes + ukur; prov = st['prov'] + pvb - pvp
    ps5 = sum(B5[t][m]['ev'] for m in M5); ps8 = sum(B8[t][m]['ev'] for m in M8)
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = {k: SD[t][k]['ug'] for k in K}; ubp = {k: SD[t][k]['ub'] for k in K}
    mka = SV(piut) - SV(ckpn) + ps5 + ps8 + SV(ak5) + SV(ak8) + PP[t]['akhir']
    mkl = ub + ul + akr + thr + SV(ug) + SV(ubp) + bon + imb + upph + ppn + prov + SV(muka) + SV(dep) + SV(lk8)
    # arus kas (K-103, K-71)
    op = lb + peny_tot + tangguh - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl']) - ukur
    inv = hasil - capex
    angs, divd = g('L1.12.ANGSURAN', t, f=KI), g('L1.13.DIVIDEN', t)
    fin0 = -angs - LS[t]['pokok'] - divd
    kp = st['kas'] + op + inv + fin0; kmin = g('L1.12.KAS_MIN', t)
    rv = min(kmin - kp, g('L1.12.PLAFON', t, f=RK) - st['rk']) if kp < kmin else -min(kp - kmin, st['rk'])
    fin = fin0 + rv; kas = kp + rv
    # kas metode langsung: jalan kedua yang terpisah
    msk = (sum(v['neto5'][c] - hitung[c] + terima[c] - (ak5[c] - st['ak5'][c]) + tag8[c] + um8[c] - (piut[c] - st['piut'][c]) + dpt[c] - dpk[c] for c in C)
           + hasil + pbunga + ll + rv)
    sdm = sum(SD[t][k]['gaji'] + SD[t][k]['uh'] + SD[t][k]['bpjs'] + SD[t][k]['thr_by'] + SD[t][k]['bon_by'] - (ug[k] - st['ug'][k]) - (ubp[k] - st['ubp'][k]) for k in K)
    klr = (beli_b - (ub - st['ub']) + dasar - (ul - st['ul']) - (akr - st['akr']) + komisi + alok_e + sdm + pes + pvp
           + PP[t]['bayar'] + capex + LS[t]['bayar'] + bki + brk + angs + p25 + p29 + divd)
    fh = sum(FA[t][a_]['h'] for a_ in A); fk = sum(FA[t][a_]['ak'] for a_ in A); adp = sum(FA[t][a_]['adp'] for a_ in A)
    ki = st['ki'] - angs; rk = st['rk'] + rv; sl = st['sl'] + lb - divd; aoci = st['oci'] + oci
    aset = kas + mka + fh - fk + adp + LS[t]['rou'] + dta
    lia = mkl + ki + rk + LS[t]['liab']; ek = st['modal'] + sl + aoci
    x.update(pend=pend, terima=terima, hitung=hitung, muka=muka, dpt=dpt, dpk=dpk, dep=dep, ak5=ak5, ak8=ak8, um8=um8, akui8=akui8, lk8=lk8,
             tag8=tag8, dppn8=dppn8, dpi=dpi, piut=piut, ckpn=ckpn, bck=bck, komisi=komisi, promosi=promosi, listing=listing, khusus=khusus, bj=bj, ga=ga,
             ga_tot=ga_tot, imbal=imbal, alok_e=alok_e, bu=bu, hpp=hpp, laba_lepas=laba_lepas, hasil=hasil, capex=capex, pvb=pvb, pvp=pvp, ll=ll,
             lain=lain, ebit=ebit, peny_at=peny_at, peny_tot=peny_tot, ebitda=ebit + peny_tot, bki=bki, brk=brk, pbunga=pbunga, keu=keu, lsp=lsp,
             lsp_y=lsp_y, kor_y=kor_y, pph_y=pph_y, pph=pph, dta=dta, tangguh=tangguh, lb=lb, ukur=ukur, oci=oci, beli_b=beli_b, ppn_k=ppn_k,
             dasar=dasar, ppn_m=ppn_m, setor=setor, ppn=ppn, p25=p25, p29=p29, upph=upph, ub=ub, ul=ul, akr=akr, pes=pes, imb=imb, prov=prov,
             ps5=ps5, ps8=ps8, thr=thr, bon=bon, ug=ug, ubp=ubp, mka=mka, mkl=mkl, dmka=mka - prev['mka'], dmkl=mkl - prev['mkl'], op=op, inv=inv,
             angs=angs, divd=divd, fin0=fin0, kp=kp, rv=rv, fin=fin, kas0=st['kas'], kas=kas, kas_lgs=st['kas'] + msk - klr, fh=fh, fk=fk, adp=adp,
             ki=ki, rk=rk, sl=sl, sl0=st['sl'], aoci=aoci, aset=aset, liab=lia, ek=ek, st0=dict(st), rou=LS[t]['rou'], lsewa=LS[t]['liab'])
    R[t] = x
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn, pph=upph, ki=ki, rk=rk, oci=aoci, sl=sl, ug=ug, ubp=ubp,
              muka=muka, dep=dep, ak5=ak5, ak8=ak8, lk8=lk8, prov=prov, dta=dta, lsp_y=lsp_y, kor_y=kor_y, pph_y=pph_y)
    prev = dict(mka=mka, mkl=mkl)

# ------------------------------------------------------------------ pemeriksaan identitas (harus persis nol)
def periksa():
    o = [('buka', 'jumlah tb_awal', SV(TB0)), ('buka', 'aset - liab - ekuitas', OPEN['aset'] - OPEN['liab'] - OPEN['ek'])]
    # tb_awal selaras dengan saldo_awal
    ju = lambda id_: sum(z for (i, _), z in SAL.items() if i == id_)
    PT = {'KAS': 'L1.15.KAS', 'PIUTANG': 'L1.14.PIUTANG', 'CKPN': 'L1.14.CKPN_SALDO', 'PERS_BAHAN': 'L2.E5.SALDO_BAHAN', 'K5_ASET_KONTRAK': 'L2.E5.ASET_KONTRAK',
          'UM_JUAL': 'L2.E5.SALDO_MUKA', 'K5_JAMINAN': 'L2.E5.SALDO_DEPOSIT', 'K8_PERS_HABIS': 'L2.E8.SALDO_BAHAN', 'K8_ASET_KONTRAK': 'L2.E8.ASET_BELUM_TAGIH',
          'K8_LIAB_MUKA': 'L2.E8.PDPT_MUKA', 'ASET_TETAP': 'L1.11.HARGA', 'AKUM': 'L1.11.AKUM', 'UTANG_BANK': 'L1.12.PINJAMAN', 'PREPAID': 'L1.12.PREPAID_SALDO',
          'AKRUAL': 'L1.12.AKRUAL', 'PROVISI': 'L1.12.PROVISI', 'UTANG_USAHA': 'L1.14.UTANG_BAHAN', 'UTANG_LAIN': 'L1.14.UTANG_LAIN', 'UTANG_GAJI': 'L1.9.UTANG_GAJI',
          'UTANG_BPJS': 'L1.9.UTANG_BPJS', 'UTANG_THR': 'L1.9.UTANG_THR', 'LIAB_IMBALAN': 'L1.9.LIAB_IMBALAN', 'UTANG_PPH': 'L1.13.UTANG_PPH',
          'ASET_PAJAK_TANGGUHAN': 'L1.13.PAJAK_TANGGUHAN_SALDO', 'MODAL': 'L1.13.MODAL', 'SALDO_LABA': 'L1.13.SALDO_LABA'}
    assert set(PT) == set(TB0) and not [i for (i, _), z in SAL.items() if z and i not in PT.values() and not i.endswith('STOK_UNIT')]
    ASET_ = 'KAS PIUTANG PERS_BAHAN K5_ASET_KONTRAK K8_PERS_HABIS K8_ASET_KONTRAK ASET_TETAP PREPAID ASET_PAJAK_TANGGUHAN'.split()
    o += [('buka', 'tb_awal = saldo_awal ' + a_, TB0[a_] - (1 if a_ in ASET_ else -1) * ju(i)) for a_, i in PT.items()]
    for t in T:
        x, v, w, co = R[t], V[t], W[t], CO[t]; z = x['st0']
        o.append((t, 'mutasi utang PPh', z['pph'] + x['pph'] - x['p25'] - x['p29'] - x['upph']))
        o.append((t, 'mutasi saldo PPN', z['ppn'] + x['ppn_k'] - x['ppn_m'] - x['setor'] - x['ppn']))
        o += [(t, 'aset - liab - ekuitas', x['aset'] - x['liab'] - x['ek']), (t, 'kas tidak langsung - langsung', x['kas'] - x['kas_lgs']),
              (t, 'kas awal + arus - akhir', x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas'])]
        for B, MM_ in ((B5, M5), (B8, M8)):
            for m in MM_:
                h = B[t][m]; o.append((t, 'mutasi Rp ' + m, h['sv'] + h['beli_rp'] - h['use_rp'] - h['ev'])); o.append((t, 'stok akhir = target ' + m, h['eq'] - h['target']))
        o.append((t, 'bahan E5 terbagi habis', SV(co['bh_t']) + SV(co['bh_q']) - sum(B5[t][m]['use_rp'] for m in M5)))
        o.append((t, 'bahan E8 terbagi habis', SV(co['bh_p']) - sum(B8[t][m]['use_rp'] for m in M8)))
        for e in ('e5', 'e8'):
            y = co[e]; o.append((t, 'pool + gerak - overhead - menganggur ' + e, SV(y['pool']) + SV(y['gerak']) - SV(y['ovh']) - y['idle']))
        o.append((t, 'SDM langsung terbagi', co['bersama']['LANGSUNG'] - SV(co['upah_t']) - SV(co['upah_p']) - co['bench']))
        o.append((t, 'jam lini = jam peran', w['jo_tot'] - SV(w['jd'])))
        o.append((t, 'liabilitas kontrak + aset kontrak = pendapatan E8', sum(x['tag8'][c] + x['akui8'][c] + x['ak8'][c] - z['ak8'][c] - w['neto8'][c] for c in C)))
        # beban pokok lewat sifat: bahan + SDM tiga kelompok + penyusutan pabrik + tunai
        o.append((t, 'beban pokok = jumlah menurut sifat', x['hpp'] - (sum(B5[t][m]['use_rp'] for m in M5) + sum(B8[t][m]['use_rp'] for m in M8)
                  + SV(co['bersama']) + co['tunai5'] + co['tunai8'])))
    return o

# angka penanda yang tertulis di KEBIJAKAN (dicek sesudah hitungan jadi; bukan sumber angka)
def penanda():
    def tr(n, f, *a): return [(n, t, f(t), F(str(b))) for t, b in zip(T, a)]
    c0, c1, c2, c3 = C
    P = []
    P += tr('K-16 BPJS E5', lambda t: V[t]['neto5'][c0], '1228623760', '857310000', '1421339520')
    P += tr('K-16 BPJS E8', lambda t: W[t]['neto8'][c0], '2788430000', '2221460000', '3074955000')
    P += tr('K-16 asuransi E5', lambda t: V[t]['neto5'][c1], '942492660', '642679850', '1114210646')
    P += tr('K-16 asuransi E8', lambda t: W[t]['neto8'][c1], '2153137000', '1705050500', '2449432500')
    P += tr('K-16 perusahaan E5', lambda t: V[t]['neto5'][c2], '580073920', '385088120', '679579146.67')
    P += tr('K-16 perusahaan E8', lambda t: W[t]['neto8'][c2], '1257456000', '1000316000', '1437500000')
    P += tr('K-16 umum E5', lambda t: V[t]['neto5'][c3], '500156000', '332244000', '576732000')
    P += tr('K-16 umum E8', lambda t: W[t]['neto8'][c3], '1175900000', '943750000', '1326750000')
    P += tr('K-16 pendapatan', lambda t: R[t]['pend'], '10626269340', '8087898470', '12080498812.67')
    P += tr('K-15a jasa visite', lambda t: V[t]['jasa_v'][VIS], '82218.94', '81675.50', '82374.53')
    P += tr('K-18 saldo muka', lambda t: SV(R[t]['muka']), 140000000, 120000000, 100000000)
    P += tr('K-19 deposit', lambda t: SV(R[t]['dep']), 170000000, 160000000, 180000000)
    P += tr('K-21 okupansi', lambda t: V[t]['okup'], '0.786667', '0.631791', '0.912688')
    P += tr('K-23 visite', lambda t: V[t]['vol_q'][VIS], 3928, 2702, 4554) + tr('K-23 tindakan', lambda t: V[t]['vol_q'][TIN], 12324, 8486, 14282)
    P += tr('K-110 jam harian', lambda t: SV(W[t]['jam_hr']), 994, 910, 1036)
    P += tr('K-111 kamar operasi', lambda t: W[t]['alat_util'][AL[2]], '0.7793', '0.6602', '0.8547')
    for r, z in zip(RL, (('1654.856', '1321.336', '1838.384'), ('4351.05', '3474.75', '4818.9'), ('2064.12', '1652.58', '2333.56'))):
        P += tr('K-120 jam ' + r, lambda t, r=r: W[t]['jd'][r], *z)
    P += tr('K-120 penentu', lambda t: W[t]['penentu'], '0.7661370', '0.6673414', '0.8170596')
    P += tr('K-120 terserap', lambda t: W[t]['terserap'], '0.6427867', '0.5590642', '0.6881757')
    P += tr('K-122 jam alat', lambda t: W[t]['ja_tot'], '1564.24', '1241.204', '1775.128')
    P += tr('K-31 serap E5', lambda t: CO[t]['e5']['fs'], 1, '0.8774871', 1) + tr('K-31 menganggur E5', lambda t: CO[t]['e5']['idle'], 0, '97265797.22', 0)
    P += tr('K-34 tindakan', lambda t: CO[t]['hpp_q'][TIN], '91650383.76', '63119294.17', '106261514.41')
    P += tr('K-37 beban pokok E5', lambda t: CO[t]['hpp5'], '2540765011.36', '2288050191.17', '2815417147.94')
    P += tr('K-38 tunai E5', lambda t: CO[t]['tunai5'], '466385951.36', '402607335.02', '503936415.71')
    P += tr('K-131 serap E8', lambda t: CO[t]['e8']['fs'], '0.9576713', '0.8341768', 1)
    P += tr('K-131 menganggur E8', lambda t: CO[t]['e8']['idle'], '36179618.71', '146154572.10', 0)
    P += tr('K-133 tenaga menganggur', lambda t: CO[t]['bench'], '373762393.89', '446889688.53', '351150704.65')
    P += tr('K-137 beban pokok E8', lambda t: CO[t]['hpp8'], '5600186661.59', '4869467418.05', '6238175929.84')
    P += tr('K-138 tunai E8', lambda t: CO[t]['tunai8'], '1818045059.37', '1501770434.30', '2041580073.87')
    P += tr('K-152 bagian E5', lambda t: SV(CO[t]['bersama']) * CO[t]['por5'], '1484095060.00', '1480344856.15', '1609983947.35')
    P += tr('K-152 bagian E8', lambda t: SV(CO[t]['bersama']) * CO[t]['por8'], '1813893962.22', '1809310379.74', '1967758157.88')
    P += tr('K-41 komisi', lambda t: R[t]['komisi'], '61912593.20', '46954607.00', '71272862.92')
    P += tr('K-52 upah E5', lambda t: V[t]['uv5'], 409356000, 292746688, 493306944) + tr('K-52 upah E8', lambda t: W[t]['uv8'], 31808000, 30284800, 34478080)
    P += tr('K-58 LANGSUNG', lambda t: SD[t]['LANGSUNG']['tot'], 1902415000, 1842732528, 2047486064)
    P += tr('K-81 dasar', lambda t: R[t]['dasar'], '2427979010.73', '2047338413.32', '2703166936.80')
    P += tr('K-83 PPh ytd', lambda t: R[t]['pph_y'], '300314278.08', '268152333.89', '681046573.07')
    P += tr('K-84 utang PPh', lambda t: R[t]['upph'], '270314278.08', '-211847666.11', '-548953426.93')
    P += tr('K-90 kerugian piutang', lambda t: R[t]['bck'], '8452240.17', '-3976132.14', '29569075.86')
    P += tr('K-91 beli bahan', lambda t: R[t]['beli_b'], '2320299207.10', '2971450092.62', '2685267535.86')
    P += tr('K-94 persediaan', lambda t: R[t]['ps5'] + R[t]['ps8'], '1672967567.10', '2680933055.71', '2435866108.61')
    P += tr('K-100 beban pokok', lambda t: R[t]['hpp'], '8140951672.95', '7157517609.22', '9053593077.78')
    P += tr('K-100 lain-lain', lambda t: R[t]['lain'], -25000000, 4000000, -1250000)
    P += tr('K-101 penyusutan', lambda t: R[t]['peny_tot'], '676597222.22', '698947035.90', '777905369.23')
    P += tr('K-71 kas sebelum revolver', lambda t: R[t]['kp'], '8188078487.94', '3859863219.49', '-1631159090.46')
    P += tr('K-103 investasi', lambda t: R[t]['inv'], -3000000000, -5000000000, 260000000)
    P += tr('K-103 pendanaan sebelum revolver', lambda t: R[t]['fin0'], -600000000, -625000000, '-3119886044.72')
    P += tr('O.3 beban bahan E8', lambda t: SV(CO[t]['bh_p']), 1968247640, 1558386604, '2228837698.09')
    P += [('K-64 nilai kini', SMULAI, PV, F('536395528.26')), ('K-64 bunga', T[2], LS[T[2]]['bunga'], F('5113955.28')),
          ('K-27 rata-rata makanan', T[2], B5[T[2]][M5[1]]['avg'], F('33353.47')), ('K-127 rawat jalan', T[0], W[T[0]]['jm'][LN[0]], F('608098194.93')),
          ('K-116 tagihan perusahaan', T[0], R[T[0]]['tag8'][c2], F('904640516.13')), ('K-116 dasar PPN perusahaan', T[0], R[T[0]]['dppn8'][c2], F('1204640516.13')), ('K-90 piutang BPJS', T[0], R[T[0]]['piut'][c0], F('4310720426.22'))]
    return P
def beda_penanda():
    out = []
    for n, t, val, tulis in penanda():
        s = str(tulis) if tulis.denominator == 1 else None
        tol = F(1, 200) if abs(tulis) > 5000 else (F(1, 20000) if 'K-111' in n else F(6, 10 ** 7))
        if abs(val - tulis) > tol: out.append((n, t, float(val), float(tulis)))
    return out

if __name__ == '__main__':
    bad = [(t, n, float(z)) for t, n, z in periksa() if z != 0]
    print('identitas:', len(periksa()), 'butir; tidak nol:', bad)
    print('penanda kebijakan:', len(penanda()), 'angka; beda:')
    for z in beda_penanda(): print('  ', z)
    print('isian tidak terpakai:', sorted({k[0] for k in set(ISI) - DIPAKAI}))
    for t in T:
        x = R[t]
        print(t, 'LB', rnd(x['lb']), 'aset', rnd(x['aset']), 'liab+ek', rnd(x['liab'] + x['ek']), 'kas', rnd(x['kas']), 'op', rnd(x['op']), 'rv', rnd(x['rv']))
