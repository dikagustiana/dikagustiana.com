# Hitung tangan KUNCI PRD-59 (penyusun kunci), langsung dari KEBIJAKAN.md PRD-59 + masukan/ apa adanya.
# Tidak membaca registry/mesin/paket. Presisi penuh (Fraction); pembulatan hanya saat menulis kunci.
# Lapis umum disesuaikan dari skenario_prd01/hitung.py (dibaca ulang tiap butir bertanda † di PRD-59);
# engine pabrik (E3) dan kebun (E4) ditulis baru dari bagian B-E.
import csv, math
from fractions import Fraction as F

OUT = '/home/claude/backtest/PRD-59'
MAS = OUT + '/masukan'

# ------------------------------------------------------------------ baca masukan
def rd(path): return list(csv.DictReader(open(path, encoding='utf-8')))
PER = rd(MAS + '/periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ISI = {}
for r in rd(MAS + '/isian.csv'):
    ISI.setdefault((r['id'], r['indeks']), {})[r['periode']] = r['nilai']
SAW = {(r['id'], r['indeks']): F(r['nilai']) for r in rd(MAS + '/saldo_awal.csv')}
TB_AWAL = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}
ANG = rd(MAS + '/anggota.csv')
USED = set()

def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())
def raw(id_, idx, t):
    d = ISI.get((id_, idx))
    if d is None: return None
    USED.add((id_, idx))
    if t in d: return d[t]
    if '*' in d: return d['*']
    return None
def v(id_, t, **kw):
    x = raw(id_, ix(**kw), t)
    return F(0) if x in (None, '') else F(x)
def s_(id_, t='*', **kw):
    x = raw(id_, ix(**kw), t)
    return x
def sa(id_, **kw):
    return SAW.get((id_, ix(**kw)), F(0))

def mem(dim, lingkup): return [r['anggota'] for r in ANG if r['dimensi'] == dim and r['lingkup'] == lingkup]
C_L1 = mem('c', 'L1')
C3 = mem('c', 'E3'); C4 = mem('c', 'E4')
P3 = mem('p', 'E3'); S3 = mem('s', 'E3'); M3 = mem('m', 'E3'); B3 = mem('b', 'E3'); G3 = mem('g', 'E3')
H = mem('h', 'E4'); S4 = mem('s', 'E4'); M4 = mem('m', 'E4'); P4 = mem('p', 'E4'); G4 = mem('g', 'E4')
K = mem('k', 'L1'); A = mem('a', 'L1'); FAS = mem('f', 'L1'); SEWA = mem('l', 'L1')[0]; DEPT = mem('d', 'L1')[0]
ATTR = {(r['dimensi'], r['lingkup'], r['anggota']): dict(kv.split('=', 1) for kv in r['atribut'].split(';') if kv) for r in ANG}
BASIS = {s: ATTR[('s', 'E3', s)].get('L2.E3.BASIS_UPAH', '') for s in S3}
BIBIT, CHIP = 'bibit siap tanam', 'chip kayu'
KBN_SENDIRI, PULP = 'kebun tanam sendiri', 'pabrik pulp dan pembeli chip'
PBK_SENDIRI, LOG = 'pabrik chip sendiri', 'pembeli log pihak ketiga'
TB_NURSERY, TB_CHIP = 'pembibitan', 'pengolahan log menjadi chip'
MUDA, MENENGAH, TEBANG = H
KAYU = P4[0]
MEDIA, KAYU_M, ANGKUT, PENOLONG = M3
IKUT = B3[0]

def ti(t): return T.index(t)
def nxt_t(i): return T[i + 1] if i < len(T) - 1 else T[i]   # K-03
def prv(i): return T[i - 1] if i > 0 else None
def fmt(x, d=2):
    x = F(x); s = f"{float(x):,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())

# ------------------------------------------------------------------ lapis umum: kalender, indeks, skenario (K-05, K-07, K-08)
HK = {t: DAYS[t] - v('L1.1.HARI_LIBUR', t) for t in T}
IINF, IUPAH = {}, {}
a_, b_ = F(1), F(1)
for t in T:
    a_ *= 1 + v('L1.1.INFLASI', t); b_ *= 1 + v('L1.1.NAIK_UPAH', t); IINF[t] = a_; IUPAH[t] = b_
SK = {k: {t: 1 + v('L1.17.' + k, t) for t in T} for k in ('SKEN_VOL', 'SKEN_HARGA', 'SKEN_BAHAN', 'SKEN_ENERGI', 'SKEN_UPAH')}
TARIF_JAM = {t: v('L1.9.TARIF_JAM_HARIAN', t) for t in T}
PB4 = {t: v('L3.PRD59.PORSI_BERSAMA_E4', t) for t in T}
PB3 = {t: v('L3.PRD59.PORSI_BERSAMA_E3', t) for t in T}

# ================================================================== 1. kuantitas kebun ketiga bulan (K-118..K-123a)
HAMP = {h: s_('L3.PRD59.HAMPARAN_BLOK', '*', h=h) for h in H}
KQ = {t: {} for t in T}
st_pop = {h: sa('L2.E4.POP', h=h) for h in H}
st_umur = {h: sa('L2.E4.UMUR', h=h) for h in H}
st_bobot = {h: sa('L2.E4.BOBOT', h=h) for h in H}
for t in T:
    D = DAYS[t]
    for h in H:
        luas_t = v('L3.PRD59.LUAS_TANAM', t, h=h); pha = v('L3.PRD59.POKOK_HA', t, h=h); sul = v('L3.PRD59.SULAM_PCT', t, h=h)
        masuk = luas_t * pha * (1 + sul)                                   # K-118a, bruto
        afk = v('L3.PRD59.AFKIR_BIBIT_PCT', t, h=h); mort = v('L3.PRD59.MORT_POHON', t, h=h)
        cull = v('L3.PRD59.PENJARANGAN', t, h=h); porsi_tb = v('L3.PRD59.PORSI_PANEN_BLOK', t, h=h)
        pop0 = st_pop[h]
        bmati = masuk * afk                                                # K-119
        tersedia = pop0 + masuk * (1 - afk)
        mati = bmati + tersedia * mort
        jarang = tersedia * cull
        sisa = tersedia * (1 - mort - cull)
        tebang = sisa * porsi_tb
        pop1 = pop0 + masuk - mati - jarang - tebang
        pbul = v('L3.PRD59.PORSI_BULAN_BLOK', t, h=h)
        eh = (pop0 + (masuk - mati - jarang - tebang) * pbul) * D          # K-120
        riap = v('L3.PRD59.RIAP_POHON', t, h=h)
        if masuk != 0:                                                     # K-121
            umur = v('L3.PRD59.UMUR_TANAM', t, h=h) + D * pbul
            bobot = v('L3.PRD59.BOBOT_AWAL', t, h=h) + riap * D * pbul
        else:
            umur = st_umur[h] + D
            bobot = st_bobot[h] + riap * D
        kg_hidup = pop1 * bobot
        m3_tebang = tebang * bobot
        hkha = v('L3.PRD59.HK_HA_TAHUN', t, h=h); jph = v('L3.PRD59.JAM_PER_HK', t)
        jo_eh = (hkha * jph / pha / 12 / D) if pha != 0 else F(0)       # K-123a butir 1
        KQ[t][h] = dict(pop0=pop0, masuk=masuk, afk=afk, bmati=bmati, tersedia=tersedia, mort=mort, mati=mati, cull=cull,
                        jarang=jarang, sisa=sisa, porsi_tb=porsi_tb, tebang=tebang, pop1=pop1, pbul=pbul, eh=eh,
                        umur0=st_umur[h], bobot0=st_bobot[h], umur=umur, bobot=bobot, riap=riap, kg_hidup=kg_hidup,
                        m3_tebang=m3_tebang, jo_eh=jo_eh, jo=eh * jo_eh, luas=v('L3.PRD59.LUAS_BLOK', t, h=h),
                        luas_t=luas_t, pha=pha, sul=sul, hkha=hkha, jph=jph)
        st_pop[h], st_umur[h], st_bobot[h] = pop1, umur, bobot
KH = {t: {} for t in T}   # per hamparan
for t in T:
    D = DAYS[t]
    for s in S4:
        jml = v('L3.PRD59.JML_HAMPARAN', t, s=s); kap = v('L3.PRD59.POHON_HAMPARAN', t, s=s); kos = v('L2.E4.HARI_KOSONG', t, s=s)
        cap = jml * kap * (D - kos)
        eh = sum(KQ[t][h]['eh'] for h in H if HAMP[h] == s)
        jo_butuh = sum(KQ[t][h]['jo'] for h in H if HAMP[h] == s)
        pek = jml * v('L3.PRD59.PEKERJA_HAMPARAN', t, s=s)
        jo_sedia = pek * v('L3.PRD59.JAM_ORANG_HAMPARAN', t, s=s) * HK[t]
        kurang = max(F(0), jo_butuh - jo_sedia)
        tarif = v('L3.PRD59.TARIF_BORONG', t, s=s)
        KH[t][s] = dict(jml=jml, kap=kap, kos=kos, cap=cap, eh=eh, jo_butuh=jo_butuh, pek=pek, jo_sedia=jo_sedia, kurang=kurang,
                        tarif=tarif)
UTIL4 = {t: sum(KH[t][s]['eh'] for s in S4) / sum(KH[t][s]['cap'] for s in S4) for t in T}
FS4 = {t: min(F(1), UTIL4[t] / v('L3.PRD59.KAP_NORMAL_E4', t)) for t in T}
# upah harian dan borongan kebun (K-133, K-52 butir 3)
UPAH4 = {t: (sum(KH[t][s]['kurang'] for s in S4) * TARIF_JAM[t] + sum(KH[t][s]['eh'] * KH[t][s]['tarif'] for s in S4))
            * IUPAH[t] * SK['SKEN_UPAH'][t] for t in T}

# bahan kebun dalam satuan (K-124, K-125)
def pakai4(t, h, m):
    q = KQ[t][h]
    per_eh = v('L3.PRD59.DOSIS_TAHUN', t, h=h, m=m) / 12 / DAYS[t]
    std = q['eh'] * per_eh + q['masuk'] * v('L3.PRD59.DOSIS_TANAM', t, h=h, m=m)
    return std * (1 + v('L2.E4.SELISIH_PAKAI', t, m=m))
USE4 = {t: {(h, m): pakai4(t, h, m) for h in H for m in M4} for t in T}

# ================================================================== 2. kuantitas pabrik ketiga bulan (K-10, K-20..K-23b, K-24 satuan)
MASUK_TOT = {t: sum(KQ[t][h]['masuk'] for h in H) for t in T}
VOLJ = {t: {(BIBIT, KBN_SENDIRI): MASUK_TOT[t] / SK['SKEN_VOL'][t] * SK['SKEN_VOL'][t],
            (BIBIT, PULP): F(0), (CHIP, KBN_SENDIRI): F(0),
            (CHIP, PULP): v('L3.PRD59.VOL_CHIP', t) * SK['SKEN_VOL'][t]} for t in T}
jual3 = {t: {p: sum(VOLJ[t][(p, c)] for c in C3) for p in P3} for t in T}
REND = {BIBIT: {TB_NURSERY: None, TB_CHIP: F(1)}, CHIP: {TB_NURSERY: F(1), TB_CHIP: None}}
def rend(p, s, t):
    if s_('L2.E3.TIDAK_LEWAT', '*', p=p, s=s) == 'YA': return F(1)
    return v('L3.PRD59.REND_BIBIT', t) if p == BIBIT else v('L3.PRD59.REND_CHIP', t)
def lewat(p, s): return s_('L2.E3.TIDAK_LEWAT', '*', p=p, s=s) != 'YA'
PR = {t: {} for t in T}
for p in P3:
    awal = sa('L2.E3.STOK_JADI_UNIT', p=p)
    for i, t in enumerate(T):
        nx = nxt_t(i)
        target = jual3[nx][p] * v('L3.PRD59.DIO_PRODUK_E3', t, p=p) / DAYS[t]
        afkir = awal * v('L3.PRD59.AFKIR_BIBIT_NURSERY', t, p=p)
        prod = max(F(0), jual3[t][p] + target + afkir - awal)
        akhir = awal + prod - jual3[t][p] - afkir
        uin = {s: (prod / rend(p, s, t) if lewat(p, s) else F(0)) for s in S3}
        uout = {s: (prod if lewat(p, s) else F(0)) for s in S3}
        PR[t][p] = dict(awal=awal, jual=jual3[t][p], nxt=jual3[nx][p], target=target, afkir=afkir, prod=prod, akhir=akhir,
                        uin=uin, uout=uout, rend={s: rend(p, s, t) for s in S3})
        awal = akhir
CAP = {t: {} for t in T}
for t in T:
    hk = HK[t]
    jps = {s: hk * v('L3.PRD59.JAM_SHIFT_TAHAP', t, s=s) * v('L3.PRD59.LINI_TAHAP', t, s=s) * (1 - v('L3.PRD59.HENTI_TAHAP', t, s=s)) for s in S3}
    avail = {s: v('L3.PRD59.SHIFT_TAHAP', t, s=s) * jps[s] for s in S3}
    jmu = {(p, s): v('L3.PRD59.JAM_MESIN_UNIT_L3', t, p=p, s=s) for p in P3 for s in S3}
    jou = {(p, s): v('L3.PRD59.JAM_ORANG_UNIT_L3', t, p=p, s=s) for p in P3 for s in S3}
    jm_s = {s: sum(PR[t][p]['uin'][s] * jmu[(p, s)] for p in P3) for s in S3}
    jo_s = {s: sum(PR[t][p]['uin'][s] * jou[(p, s)] for p in P3) for s in S3}
    util = {s: (jm_s[s] / avail[s] if avail[s] != 0 else F(0)) for s in S3}
    umax = max(util.values())
    fs = min(F(1), umax / v('L3.PRD59.KAP_NORMAL_E3', t))
    kurang = {s: max(F(0), jm_s[s] - avail[s]) for s in S3}
    shift = {}
    for s in S3:
        cad = v('L2.E3.SHIFT_CADANGAN', t, s=s)
        shift[s] = F(0) if (cad == 0 or jps[s] == 0) else min(cad, F(math.ceil(kurang[s] / jps[s])))
    biaya_shift = {s: shift[s] * v('L2.E3.BIAYA_SHIFT_DASAR', t, s=s) * IUPAH[t] * SK['SKEN_UPAH'][t] for s in S3}
    jm_p = {p: sum(PR[t][p]['uin'][s] * jmu[(p, s)] for s in S3) for p in P3}
    jo_p = {p: sum(PR[t][p]['uin'][s] * jou[(p, s)] for s in S3) for p in P3}
    upah_harian = sum(jo_s[s] for s in S3 if BASIS[s] == 'JAM') * TARIF_JAM[t] * IUPAH[t] * SK['SKEN_UPAH'][t]   # K-33
    CAP[t] = dict(hk=hk, jps=jps, avail=avail, jm_s=jm_s, jo_s=jo_s, util=util, umax=umax, fs=fs, kurang=kurang, shift=shift,
                  biaya_shift=biaya_shift, jm_p=jm_p, jo_p=jo_p, jm_tot=sum(jm_p.values()), jo_tot=sum(jo_p.values()),
                  upah_harian=upah_harian)
# produk ikutan dalam ton (K-23a, K-23b)
BENTUK = {t: PR[t][CHIP]['uin'][TB_CHIP] * v('L3.PRD59.KOEF_KULIT', t) for t in T}
# bahan pabrik dalam satuan (K-24)
def pakai3(t, p, m):
    r = PR[t][p]
    if m in (KAYU_M, ANGKUT):
        q = r['uin'][TB_CHIP] * v('L3.PRD59.RESEP_LOG', t) if p == CHIP else F(0)
    elif m == MEDIA:
        q = r['prod'] * v('L3.PRD59.RESEP_MEDIA', t) if p == BIBIT else F(0)
    else:
        q = r['prod'] * v('L3.PRD59.RESEP_PENOLONG', t) if p == CHIP else F(0)
    return q * (1 + v('L2.E3.SELISIH_PAKAI', t, m=m))
USE3 = {t: {(p, m): pakai3(t, p, m) for p in P3 for m in M3} for t in T}

# ================================================================== aset tetap, sewa, prepaid (K-60..K-65)
def mi(ym):
    y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
FA = {t: {} for t in T}
for a in A:
    tuj = ATTR[('a', 'L1', a)].get('L1.11.TUJUAN') or s_('L1.11.TUJUAN', '*', a=a)
    umur = v('L1.11.UMUR', '*', a=a); sisa = v('L1.11.NILAI_SISA', '*', a=a)
    tgl = s_('L1.11.TGL', '*', a=a); siap = s_('L1.11.BULAN_SIAP', '*', a=a); lepas = s_('L1.11.BULAN_LEPAS', '*', a=a)
    harga, akum, adp = sa('L1.11.HARGA', a=a), sa('L1.11.AKUM', a=a), sa('L1.11.ADP', a=a)
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=v('L1.11.CAPEX', t, a=a), peny=F(0), lepas_h=F(0),
                 lepas_ak=F(0), hasil=F(0), laba=F(0), pindah=F(0))
        adp += d['capex']
        if siap == t:
            d['pindah'] = adp; harga += adp; adp = F(0)
        if lepas == t:
            d['hasil'] = v('L1.11.HASIL_JUAL', t, a=a)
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
TUJ_SEWA = ATTR[('l', 'L1', SEWA)].get('L1.12.TUJUAN_SEWA')
SEWA_MULAI = s_('L1.12.MULAI_SEWA', '*', l=SEWA); SEWA_MASA = v('L1.12.MASA_SEWA', '*', l=SEWA)
SEWA_R = v('L1.12.DISKONTO', '*', l=SEWA) / 12
LS = {}
liab, rou = sa('L1.12.LIAB_SEWA', l=SEWA), sa('L1.12.ROU', l=SEWA)
for t in T:
    bayar_in = v('L1.12.BAYAR_SEWA', t, l=SEWA)
    d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0), pv=F(0))
    if mi(t) >= mi(SEWA_MULAI) and mi(t) < mi(SEWA_MULAI) + SEWA_MASA:
        pv = bayar_in * (1 - (1 + SEWA_R) ** (-int(SEWA_MASA))) / SEWA_R * (1 + SEWA_R)
        d['pv'] = pv
        if t == SEWA_MULAI:
            d['tambah'] = pv; liab += pv; rou += pv
        else:
            d['bunga'] = liab * SEWA_R; liab += d['bunga']
        d['bayar'] = bayar_in; liab -= d['bayar']
        d['peny'] = pv / SEWA_MASA; rou -= d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
    LS[t] = d
PP = {}
pre0 = sa('L1.12.PREPAID_SALDO'); pre = pre0; sisa_open = pre0
for i, t in enumerate(T):
    masa = v('L1.12.MASA_MANFAAT', t); sisa_masa = v('L1.12.SISA_MASA_AWAL', t)
    cic = pre0 / (sisa_masa if sisa_masa else masa)
    a_open = min(cic, sisa_open); sisa_open -= a_open
    amort = a_open
    for j, tb in enumerate(T[:i + 1]):
        bv = v('L1.12.PREPAID_BAYAR', tb)
        if bv and mi(t) < mi(tb) + v('L1.12.MASA_MANFAAT', tb): amort += bv / v('L1.12.MASA_MANFAAT', tb)
    bayar = v('L1.12.PREPAID_BAYAR', t)
    PP[t] = dict(awal=pre, bayar=bayar, amort=amort, akhir=pre + bayar - amort)
    pre = PP[t]['akhir']
PENY_PABRIK = {t: sum(FA[t][a]['peny'] for a in A if FA[t][a]['tuj'] == 'PABRIK') + (LS[t]['peny'] if TUJ_SEWA == 'PABRIK' else 0) for t in T}
PENY_JUAL = {t: sum(FA[t][a]['peny'] for a in A if FA[t][a]['tuj'] == 'JUAL') + (LS[t]['peny'] if TUJ_SEWA == 'JUAL' else 0) for t in T}
PENY_UMUM = {t: sum(FA[t][a]['peny'] for a in A if FA[t][a]['tuj'] == 'UMUM') + (LS[t]['peny'] if TUJ_SEWA == 'UMUM' else 0) for t in T}

# ================================================================== SDM (K-50..K-58)
SD = {t: {} for t in T}
thr_b = {k: sa('L1.9.UTANG_THR', k=k) for k in K}; bon_b = {k: sa('L1.9.UTANG_BONUS', k=k) for k in K}
for i, t in enumerate(T):
    nmon = int(t[-2:])
    bthr = int(v('L1.9.BULAN_THR', t)); bbon = int(v('L1.9.BULAN_BONUS', t))
    for k in K:
        hc = v('L1.9.HC_DASAR', t, k=k) + v('L1.9.HC_KHUSUS', t, k=k)
        dasar = (v('L1.9.GAJI_POKOK', t, k=k) + v('L1.9.TUNJANGAN', t, k=k)) * IUPAH[t] * SK['SKEN_UPAH'][t]
        gaji = hc * dasar * (1 + v('L1.9.LEMBUR_PCT', t, k=k))
        h3 = sh3 = h4 = F(0)
        if k == 'LANGSUNG':   # K-52
            h3 = CAP[t]['upah_harian']; sh3 = sum(CAP[t]['biaya_shift'].values()); h4 = UPAH4[t]
        upah_hb = h3 + sh3 + h4
        thr = hc * dasar * v('L1.9.FAKTOR_THR', t, k=k) / 12
        bon = hc * dasar * v('L1.9.FAKTOR_BONUS', t, k=k) / 12
        def iur(prog):
            bt = v('L1.9.BATAS_' + prog, t)
            return hc * (min(dasar, bt) if bt else dasar) * v('L1.9.TARIF_' + prog, t)
        kes, jht, jkk, jkm, jp = iur('KES'), iur('JHT'), iur('JKK'), iur('JKM'), iur('JP')
        bpjs = kes + jht + jkk + jkm + jp
        thr_aw = thr_b[k]; thr_bayar = thr_aw + thr if nmon == bthr else F(0); thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]; bon_bayar = bon_aw + bon if nmon == bbon else F(0); bon_b[k] = bon_aw + bon - bon_bayar
        tot = gaji + upah_hb + thr + bon + bpjs
        ug = (gaji + upah_hb) * v('L1.9.HARI_BAYAR_GAJI', t) / DAYS[t]
        ub = bpjs * v('L1.9.HARI_BAYAR_BPJS', t) / DAYS[t]
        SD[t][k] = dict(hc=hc, dasar=dasar, gaji=gaji, h3=h3, sh3=sh3, h4=h4, upah_hb=upah_hb, thr=thr, bon=bon, kes=kes, jht=jht,
                        jkk=jkk, jkm=jkm, jp=jp, bpjs=bpjs, tot=tot, ug=ug, ub=ub, thr_aw=thr_aw, thr_bayar=thr_bayar,
                        thr_ak=thr_b[k], bon_aw=bon_aw, bon_ak=bon_b[k], bon_bayar=bon_bayar)

# ================================================================== 3. per bulan: kebun lalu pabrik
KB = {t: {} for t in T}       # kebun biaya
PB = {t: {} for t in T}       # pabrik biaya
bio_b = {h: sa('L2.E4.BIO_BIAYA', h=h) for h in H}
adj_b = {h: sa('L2.E4.ADJ_NW', h=h) for h in H}
bh4_q = {m: sa('L2.E4.STOK_UNIT', m=m) for m in M4}
bh4_v = {m: sa('L2.E4.SALDO_BAHAN', m=m) for m in M4}
ky_q, ky_v = sa('L2.E4.STOK_KG', p=KAYU), sa('L2.E4.SALDO_HASIL', p=KAYU)
bh3_q = {m: sa('L2.E3.STOK_UNIT', m=m) for m in M3}
bh3_v = {m: sa('L2.E3.SALDO_BAHAN', m=m) for m in M3}
wip_b = {p: sa('L2.E3.SALDO_WIP', p=p) for p in P3}
fgv_b = {p: sa('L2.E3.SALDO_JADI', p=p) for p in P3}
ik_q, ik_v = sa('L2.E3.STOK_IKUTAN_UNIT', b=IKUT), sa('L2.E3.SALDO_IKUTAN', b=IKUT)
cpp_bibit_prev = sa('L2.E3.HPP_UNIT', p=BIBIT)
jalan_b = sa('L2.E3.SALDO_ASET_LAIN')
royal_b = sa('L2.E3.SALDO_UTANG_ROYALTI')

POOL4_DASAR = {'listrik dan air kebun': ('L2.E4.POOL_LISTRIK_DASAR', True), 'pemeliharaan jalan dan alat kebun': ('L2.E4.POOL_PEML_KDG_DASAR', False),
               'perlindungan hutan': ('L3.PRD59.LINDUNG_HUTAN', False), 'kamp dan logistik': ('L3.PRD59.KAMP_LOGISTIK', False),
               'inventarisasi dan plot ukur': ('L3.PRD59.UKUR_PLOT', False), 'asuransi tanaman': ('L3.PRD59.ASURANSI_TANAMAN', False)}
POOL3_DASAR = {'listrik pabrik': (['L3.PRD59.LISTRIK_PABRIK'], True), 'air dan utilitas': (['L2.E3.POOL_AIR_DASAR'], False),
               'pemeliharaan alat': (['L3.PRD59.PEML_ALAT_CHIP'], False), 'pemeliharaan bangunan': (['L2.E3.POOL_PEML_BANG_DASAR'], False),
               'rumah tangga, izin, dan keamanan': (['L3.PRD59.IURAN_IZIN', 'L3.PRD59.KEAMANAN_PABRIK'], False),
               'mutu dan uji kadar air': (['L3.PRD59.MUTU_UKUR'], False), 'asuransi pabrik': (['L3.PRD59.ASURANSI_PABRIK'], False)}

for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]; nx = nxt_t(i)
    # ---------------- kebun: bahan (K-126, K-127)
    BH4 = {}
    for m in M4:
        use = sum(USE4[t][(h, m)] for h in H); use_n = sum(USE4[nx][(h, m)] for h in H)
        target = use_n * v('L3.PRD59.DIO_BAHAN_KEBUN', t, m=m) / D
        beli = max(F(0), use + target - bh4_q[m])
        hb = v('L3.PRD59.HARGA_PUPUK' if m == 'pupuk' else 'L3.PRD59.HARGA_HERBISIDA', t) * SK['SKEN_BAHAN'][t]
        beli_rp = beli * hb
        den = bh4_q[m] + beli
        avg = (bh4_v[m] + beli_rp) / den if den != 0 else F(0)
        use_rp = use * avg
        BH4[m] = dict(sq=bh4_q[m], sv=bh4_v[m], use=use, use_n=use_n, target=target, beli=beli, h=hb, beli_rp=beli_rp, avg=avg,
                      use_rp=use_rp, eq=bh4_q[m] + beli - use, ev=bh4_v[m] + beli_rp - use_rp)
        bh4_q[m], bh4_v[m] = BH4[m]['eq'], BH4[m]['ev']
    # ---------------- kebun: pool (K-129..K-132)
    harga_bibit = cpp_bibit_prev
    pool = {'SDM tidak langsung': SD[t]['TIDAK_LANGSUNG']['tot'] * PB4[t], 'staf kebun': SD[t]['STAF_PABRIK']['tot'] * PB4[t],
            'penyusutan kebun dan pabrik': PENY_PABRIK[t] * PB4[t]}
    for g, (id_, en) in POOL4_DASAR.items():
        pool[g] = v(id_, t) * I * (SK['SKEN_ENERGI'][t] if en else 1)
    eh_tot = sum(KQ[t][h]['eh'] for h in H)
    gerak = {'listrik dan air kebun': v('L2.E4.POOL_LISTRIK_TARIF', t) * eh_tot * I * SK['SKEN_ENERGI'][t],
             'perlindungan hutan': v('L2.E4.POOL_SANITASI_TARIF', t) * eh_tot * I}
    gerak_tot = sum(gerak.values())
    ovh_gerak = {h: gerak_tot * KQ[t][h]['eh'] / eh_tot for h in H}
    bjo = {h: KQ[t][h]['jo'] for h in H}; bluas = {h: KQ[t][h]['luas'] for h in H}; beh = {h: KQ[t][h]['eh'] for h in H}
    bout = {h: KQ[t][h]['m3_tebang'] for h in H}
    basis = {'SDM tidak langsung': bjo, 'staf kebun': bjo, 'penyusutan kebun dan pabrik': bluas, 'listrik dan air kebun': beh,
             'pemeliharaan jalan dan alat kebun': bluas, 'perlindungan hutan': beh, 'kamp dan logistik': bjo,
             'inventarisasi dan plot ukur': bout, 'asuransi tanaman': beh}
    var = {g: pool[g] * v('L2.E4.POOL_VAR_PCT', t, g=g) for g in G4}
    tet = {g: pool[g] - var[g] for g in G4}
    serap = {g: tet[g] * FS4[t] for g in G4}
    idle4 = sum(tet[g] - serap[g] for g in G4)
    alok = {h: {} for h in H}
    for g in G4:
        sb = sum(basis[g].values())
        if sb == 0:
            idle4 += var[g] + serap[g]
            for h in H: alok[h][g] = F(0)
        else:
            for h in H: alok[h][g] = (var[g] + serap[g]) * basis[g][h] / sb
    jo_tot4 = sum(bjo.values())
    lang4 = SD[t]['LANGSUNG']['tot'] * PB4[t]
    upah_h = {h: lang4 * bjo[h] / jo_tot4 for h in H}
    # ---------------- kebun: kohort, aset biologis, nilai wajar (K-128, K-134..K-135a)
    KO = {}
    for h in H:
        q = KQ[t][h]
        bahan_m = {m: USE4[t][(h, m)] * BH4[m]['avg'] for m in M4}
        bahan = sum(bahan_m.values())
        ovh = sum(alok[h].values()) + ovh_gerak[h]
        biaya = bahan + upah_h[h] + ovh
        pk = v('L3.PRD59.PORSI_KAPITAL_BLOK', t, h=h)
        kapital = biaya * pk; langsung = biaya * (1 - pk)
        bibit = q['masuk'] * harga_bibit
        tersedia = bio_b[h] + bibit + kapital
        den = q['pop0'] + q['masuk']
        bpp = tersedia / den if den != 0 else F(0)
        kemat = (q['mati'] + q['jarang']) * bpp
        b_teb = q['tebang'] * bpp
        amort = F(0)   # K-135 butir 6: porsi menghasilkan kosong
        bio1 = tersedia - kemat - b_teb - amort
        hw = v('L3.PRD59.HARGA_WAJAR', t, h=h); bj = v('L3.PRD59.BIAYA_JUAL_NW', t, h=h); pnw = v('L3.PRD59.PORSI_NW', t, h=h)
        nw = q['kg_hidup'] * hw * (1 - bj)
        lepas = pnw * (q['m3_tebang'] * hw * (1 - bj) - b_teb)
        target_adj = pnw * (nw - bio1)
        untung = target_adj - (adj_b[h] - lepas)
        adj1 = adj_b[h] - lepas + untung
        jarang_jual = q['jarang'] * q['bobot'] * v('L3.PRD59.PORSI_JUAL_JARANG', t, h=h) * v('L3.PRD59.HARGA_JARANG', t, h=h) * SK['SKEN_HARGA'][t]
        m3_in = q['m3_tebang'] * 1 * (1 - v('L3.PRD59.SUSUT_TEBANG', t, p=KAYU))
        b_in = (b_teb + lepas + 0) * 1
        KO[h] = dict(bahan=bahan, bahan_m=bahan_m, upah=upah_h[h], ovh=ovh, ovh_alok=sum(alok[h].values()), ovh_gerak=ovh_gerak[h],
                     alok=alok[h], biaya=biaya, kapital=kapital, langsung=langsung, bibit=bibit, bio0=bio_b[h], tersedia=tersedia,
                     den=den, bpp=bpp, kemat=kemat, b_teb=b_teb, bio1=bio1, hw=hw, bjnw=bj, pnw=pnw, nw=nw, lepas=lepas,
                     target_adj=target_adj, adj0=adj_b[h], untung=untung, adj1=adj1, jarang_jual=jarang_jual, m3_in=m3_in, b_in=b_in)
        bio_b[h], adj_b[h] = bio1, adj1
    # ---------------- kebun: persediaan kayu dan penjualan (K-136a, K-136b, K-110..K-113)
    m3_in = sum(KO[h]['m3_in'] for h in H); b_in = sum(KO[h]['b_in'] for h in H)
    ky_target = m3_in * v('L3.PRD59.DIO_KAYU', t, p=KAYU) / D
    ky_susut = ky_q * v('L3.PRD59.SUSUT_KAYU', t, p=KAYU)
    ky_jual = max(F(0), ky_q + m3_in - ky_target - ky_susut)
    den = ky_q + m3_in
    hpp_m3 = (ky_v + b_in) / den if den != 0 else F(0)
    ky_hpp = ky_jual * hpp_m3; ky_susut_rp = ky_susut * hpp_m3
    KY = dict(q0=ky_q, v0=ky_v, m3_in=m3_in, b_in=b_in, target=ky_target, susut=ky_susut, jual=ky_jual, hpp_m3=hpp_m3,
              hpp=ky_hpp, susut_rp=ky_susut_rp, q1=ky_q + m3_in - ky_jual - ky_susut, v1=ky_v + b_in - ky_hpp - ky_susut_rp)
    ky_q, ky_v = KY['q1'], KY['v1']
    rev4 = {}
    for c in C4:
        porsi = v('L3.PRD59.PORSI_KANAL_KAYU', t, p=KAYU, c=c)
        vol = ky_jual * porsi
        if c == PBK_SENDIRI:
            h_ = hpp_m3 / SK['SKEN_HARGA'][t] * SK['SKEN_HARGA'][t]; pot_pct = ret_pct = F(0); pint = F(1)
        else:
            h_ = v('L3.PRD59.HARGA_LOG_LUAR', t, p=KAYU) * SK['SKEN_HARGA'][t]
            pot_pct = v('L3.PRD59.POTONGAN_MUTU_LOG', t, p=KAYU); ret_pct = v('L3.PRD59.RETUR_LOG', t, p=KAYU); pint = F(0)
        kot = vol * h_; pot = kot * pot_pct; ret = (kot - pot) * ret_pct
        neto = kot - pot - ret
        rev4[c] = dict(porsi=porsi, v=vol, h=h_, kot=kot, pot=pot, kl=F(0), ret=ret, neto=neto, pint=pint, dasar=neto * (1 - pint))
    jarang_tot = sum(KO[h]['jarang_jual'] for h in H)
    kemat_tot = sum(KO[h]['kemat'] for h in H)
    hpp4 = ky_hpp + idle4 + kemat_tot + ky_susut_rp + 0    # K-137
    ovh_tunai4 = sum(pool[g] for g in POOL4_DASAR) + gerak_tot
    beli4 = sum(BH4[m]['beli_rp'] for m in M4) + sum(KO[h]['bibit'] for h in H)
    KB[t] = dict(BH=BH4, pool=pool, gerak=gerak, gerak_tot=gerak_tot, var=var, tet=tet, serap=serap, idle=idle4, basis=basis,
                 lang=lang4, jo_tot=jo_tot4, KO=KO, KY=KY, rev=rev4, jarang=jarang_tot, kemat=kemat_tot, hpp=hpp4,
                 ovh_tunai=ovh_tunai4, beli=beli4, harga_bibit=harga_bibit, eh_tot=eh_tot,
                 untung=sum(KO[h]['untung'] for h in H), internal=rev4[PBK_SENDIRI]['neto'],
                 bio_biaya=sum(KO[h]['bio1'] for h in H), bio_nw=sum(KO[h]['adj1'] for h in H),
                 pers=sum(BH4[m]['ev'] for m in M4) + KY['v1'], pers_bahan=sum(BH4[m]['ev'] for m in M4))

    # ---------------- pabrik: pungutan, jalan (K-17a, K-17b)
    m3_teb_tot = sum(KQ[t][h]['m3_tebang'] for h in H)
    pungut = v('L3.PRD59.TARIF_PUNGUTAN', t) * m3_teb_tot
    royal1 = pungut * v('L3.PRD59.HARI_BAYAR_PUNGUTAN', t) / D
    royal_bayar = royal_b + pungut - royal1
    jcap = v('L3.PRD59.JALAN_CAPEX', t)
    depl = (jalan_b + jcap) / v('L3.PRD59.SISA_UMUR_JALAN', t)
    jalan1 = jalan_b + jcap - depl
    # ---------------- pabrik: ikutan (K-23a, K-23b)
    harga_ik = v('L3.PRD59.HARGA_KULIT', t) * SK['SKEN_HARGA'][t]
    olah_pct = v('L2.E3.BIAYA_IKUTAN_PCT', t, b=IKUT)
    nrv = harga_ik * (1 - olah_pct)
    bentuk = BENTUK[t]; bentuk_n = BENTUK[nx]
    ik_masuk = bentuk * nrv
    ik_target = bentuk_n * v('L2.E3.DIO_IKUTAN', t, b=IKUT) / D
    ik_ju = max(F(0), ik_q + bentuk - ik_target)
    den = ik_q + bentuk
    ik_avg = (ik_v + ik_masuk) / den if den != 0 else F(0)
    ik_hpp = ik_ju * ik_avg
    ik_pdpt = ik_ju * harga_ik
    ik_olah = ik_pdpt * olah_pct
    IK = dict(su=ik_q, sv=ik_v, harga=harga_ik, nrv=nrv, bentuk=bentuk, bentuk_n=bentuk_n, masuk=ik_masuk, target=ik_target,
              ju=ik_ju, avg=ik_avg, hpp=ik_hpp, pdpt=ik_pdpt, olah=ik_olah, eu=ik_q + bentuk - ik_ju, ev=ik_v + ik_masuk - ik_hpp)
    ik_q, ik_v = IK['eu'], IK['ev']
    KREDIT = {BIBIT: F(0), CHIP: bentuk * nrv}
    # ---------------- pabrik: bahan (K-25..K-27)
    BH3 = {}
    for m in M3:
        use = sum(USE3[t][(p, m)] for p in P3); use_n = sum(USE3[nx][(p, m)] for p in P3)
        target = use_n * v('L3.PRD59.DIO_KAYU_PABRIK', t, m=m) / D
        beli = max(F(0), use + target - bh3_q[m])
        refk = v('L2.E3.REFAKSI_PCT', t, m=m)
        if m == KAYU_M:
            hbeli = hpp_m3 * (1 - refk) / SK['SKEN_BAHAN'][t]          # dikirim lapis khusus
        elif m == MEDIA: hbeli = v('L3.PRD59.HARGA_MEDIA', t)
        elif m == ANGKUT: hbeli = v('L3.PRD59.HARGA_ANGKUT', t)
        else: hbeli = v('L3.PRD59.HARGA_PENOLONG', t)
        hb = hbeli / (1 - refk) * SK['SKEN_BAHAN'][t] if (1 - refk) != 0 else F(0)
        beli_rp = beli * hb
        den = bh3_q[m] + beli
        avg = (bh3_v[m] + beli_rp) / den if den != 0 else F(0)
        use_rp = use * avg
        BH3[m] = dict(sq=bh3_q[m], sv=bh3_v[m], use=use, use_n=use_n, target=target, beli=beli, h=hb, beli_rp=beli_rp, avg=avg,
                      use_rp=use_rp, eq=bh3_q[m] + beli - use, ev=bh3_v[m] + beli_rp - use_rp)
        bh3_q[m], bh3_v[m] = BH3[m]['eq'], BH3[m]['ev']
    # ---------------- pabrik: energi, pool, upah langsung, biaya produk (K-28..K-35)
    cap = CAP[t]
    en = {p: PR[t][p]['uin'][TB_CHIP] * v('L3.PRD59.LISTRIK_UNIT', t) * v('L3.PRD59.HARGA_ENERGI_CHIP', t) * I * SK['SKEN_ENERGI'][t]
          if p == CHIP else F(0) for p in P3}
    pool3 = {'SDM tidak langsung': SD[t]['TIDAK_LANGSUNG']['tot'] * PB3[t], 'staf pabrik': SD[t]['STAF_PABRIK']['tot'] * PB3[t],
             'penyusutan kebun dan pabrik': PENY_PABRIK[t] * PB3[t]}
    for g, (ids, eng) in POOL3_DASAR.items():
        pool3[g] = sum(v(id_, t) for id_ in ids) * I * (SK['SKEN_ENERGI'][t] if eng else 1)
    gerak3 = {'listrik pabrik': v('L2.E3.POOL_LISTRIK_TARIF', t) * cap['jm_tot'] * I * SK['SKEN_ENERGI'][t],
              'air dan utilitas': v('L2.E3.POOL_AIR_TARIF', t) * cap['jm_tot'] * I,
              'pemeliharaan alat': v('L2.E3.POOL_PEML_MESIN_TARIF', t) * cap['jm_tot'] * I}
    gerak3_tot = sum(gerak3.values())
    ovh_gerak3 = {p: gerak3_tot * cap['jm_p'][p] / cap['jm_tot'] for p in P3}
    bas3 = {}
    for g in G3:
        if g in ('SDM tidak langsung', 'staf pabrik', 'rumah tangga, izin, dan keamanan'): bas3[g] = cap['jo_p']
        elif g == 'pemeliharaan bangunan': bas3[g] = {p: v('L2.E3.LUAS_PRODUK', t, p=p) for p in P3}
        elif g == 'mutu dan uji kadar air': bas3[g] = {p: PR[t][p]['prod'] for p in P3}
        else: bas3[g] = cap['jm_p']
    var3 = {g: pool3[g] * v('L2.E3.POOL_VAR_PCT', t, g=g) for g in G3}
    tet3 = {g: pool3[g] - var3[g] for g in G3}
    serap3 = {g: tet3[g] * cap['fs'] for g in G3}
    idle3 = sum(tet3[g] - serap3[g] for g in G3)
    alok3 = {p: {} for p in P3}
    for g in G3:
        sb = sum(bas3[g].values())
        if sb == 0:
            idle3 += var3[g] + serap3[g]
            for p in P3: alok3[p][g] = F(0)
        else:
            for p in P3: alok3[p][g] = (var3[g] + serap3[g]) * bas3[g][p] / sb
    lang3 = SD[t]['LANGSUNG']['tot'] * PB3[t]
    upah3 = {p: lang3 * cap['jo_p'][p] / cap['jo_tot'] for p in P3}
    CO = {}
    for p in P3:
        bahan_m = {m: USE3[t][(p, m)] * BH3[m]['avg'] for m in M3}
        bahan = sum(bahan_m.values())
        ovh_alok = sum(alok3[p].values()); ovh = ovh_alok + ovh_gerak3[p]
        biaya = bahan + upah3[p] + en[p] + ovh - KREDIT[p]
        wip1 = biaya * v('L3.PRD59.HARI_WIP_E3', t, p=p) / D
        sel = biaya + wip_b[p] - wip1
        r_ = PR[t][p]
        den = r_['awal'] + r_['prod']
        cpp = (fgv_b[p] + sel) / den if den != 0 else F(0)
        hpp = r_['jual'] * cpp; afk = r_['afkir'] * cpp
        fg1 = fgv_b[p] + sel - hpp - afk
        CO[p] = dict(bahan=bahan, bahan_m=bahan_m, upah=upah3[p], en=en[p], ovh=ovh, ovh_alok=ovh_alok, ovh_gerak=ovh_gerak3[p],
                     alok=alok3[p], kredit=KREDIT[p], biaya=biaya, wip0=wip_b[p], wip1=wip1, sel=sel, fg0=fgv_b[p], cpp=cpp,
                     hpp=hpp, afk=afk, fg1=fg1)
        wip_b[p] = wip1; fgv_b[p] = fg1
    # ---------------- pabrik: pendapatan (K-10..K-14)
    rev3 = {}
    for p in P3:
        for c in C3:
            vol = VOLJ[t][(p, c)]
            if p == BIBIT and c == KBN_SENDIRI:
                h_ = cpp_bibit_prev / SK['SKEN_HARGA'][t] * SK['SKEN_HARGA'][t]
            elif p == CHIP and c == PULP:
                h_ = v('L3.PRD59.HARGA_CHIP', t) * SK['SKEN_HARGA'][t]
            else:
                h_ = F(0)
            kot = vol * h_
            pot_pct = v('L3.PRD59.POTONGAN_MUTU_CHIP', t) if (p == CHIP and c == PULP) else F(0)
            ret_pct = v('L3.PRD59.RETUR_CHIP', t) if (p == CHIP and c == PULP) else F(0)
            pot = kot * pot_pct; ret = (kot - pot) * ret_pct
            rev3[(p, c)] = dict(v=vol, h=h_, kot=kot, pot=pot, kl=F(0), ret=ret, neto=kot - pot - ret)
    neto3_c = {c: sum(rev3[(p, c)]['neto'] for p in P3) for c in C3}
    pint3 = {KBN_SENDIRI: F(1), PULP: F(0)}
    hpp3 = sum(CO[p]['hpp'] + CO[p]['afk'] for p in P3) + idle3 + ik_hpp + depl + pungut   # K-37
    ovh_tunai3 = sum(pool3[g] for g in POOL3_DASAR) + gerak3_tot + sum(en.values())
    beli3 = sum(BH3[m]['beli_rp'] for m in M3)
    PB[t] = dict(pungut=pungut, royal0=royal_b, royal1=royal1, royal_bayar=royal_bayar, jcap=jcap, depl=depl, jalan0=jalan_b,
                 jalan1=jalan1, m3_teb=m3_teb_tot, IK=IK, KREDIT=KREDIT, BH=BH3, en=en, pool=pool3, gerak=gerak3,
                 gerak_tot=gerak3_tot, var=var3, tet=tet3, serap=serap3, idle=idle3, basis=bas3, lang=lang3, CO=CO, rev=rev3,
                 neto_c=neto3_c, pint=pint3, hpp=hpp3, ovh_tunai=ovh_tunai3, beli=beli3, internal=neto3_c[KBN_SENDIRI],
                 pers=sum(BH3[m]['ev'] for m in M3) + sum(CO[p]['wip1'] + CO[p]['fg1'] for p in P3) + IK['ev'],
                 pers_bahan=sum(BH3[m]['ev'] for m in M3), pers_wip=sum(CO[p]['wip1'] for p in P3),
                 pers_jadi=sum(CO[p]['fg1'] for p in P3))
    royal_b, jalan_b = royal1, jalan1
    cpp_bibit_prev = CO[BIBIT]['cpp']

# ================================================================== lapis umum: laporan per bulan
R = {}
st = dict(kas=sa('L1.15.KAS'),
          piut={c: sa('L1.14.PIUTANG', c=c) for c in C_L1}, ckpn={c: sa('L1.14.CKPN_SALDO', c=c) for c in C_L1},
          akr=sa('L1.12.AKRUAL'), ub=sa('L1.14.UTANG_BAHAN'), ul=sa('L1.14.UTANG_LAIN'), imb=sa('L1.9.LIAB_IMBALAN'),
          ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'), prov=sa('L1.12.PROVISI'),
          loan={f: sa('L1.12.PINJAMAN', f=f) for f in FAS}, modal=sa('L1.13.MODAL'), sl=sa('L1.13.SALDO_LABA'),
          oci=sa('L1.13.AKUM_OCI'), dt=sa('L1.13.PAJAK_TANGGUHAN_SALDO'),
          ug={k: sa('L1.9.UTANG_GAJI', k=k) for k in K}, ubp={k: sa('L1.9.UTANG_BPJS', k=k) for k in K},
          lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0))
FJ = {f: ATTR[('f', 'L1', f)].get('L1.12.JENIS') for f in FAS}
KI = [f for f in FAS if FJ[f] == 'BERJANGKA']; RK = [f for f in FAS if FJ[f] == 'REVOLVER'][0]

def open_bs():
    piut = sum(st['piut'].values()); ck = sum(st['ckpn'].values())
    pers = (sum(sa('L2.E3.SALDO_BAHAN', m=m) for m in M3) + sum(sa('L2.E3.SALDO_WIP', p=p) + sa('L2.E3.SALDO_JADI', p=p) for p in P3)
            + sa('L2.E3.SALDO_IKUTAN', b=IKUT) + sum(sa('L2.E4.SALDO_BAHAN', m=m) for m in M4) + sa('L2.E4.SALDO_HASIL', p=KAYU))
    bio = sum(sa('L2.E4.BIO_BIAYA', h=h) + sa('L2.E4.ADJ_NW', h=h) for h in H)
    mka = piut - ck + pers + bio + sa('L1.12.PREPAID_SALDO')
    mkl = (st['ub'] + st['ul'] + st['akr'] + sum(sa('L1.9.UTANG_THR', k=k) for k in K) + sum(st['ug'].values())
           + sum(st['ubp'].values()) + sum(sa('L1.9.UTANG_BONUS', k=k) for k in K) + st['imb'] + st['pph'] + st['ppn']
           + st['prov'] + sa('L2.E3.SALDO_UTANG_ROYALTI') + sa('L2.E4.UTANG_PLASMA'))
    fa = sum(sa('L1.11.HARGA', a=a) - sa('L1.11.AKUM', a=a) + sa('L1.11.ADP', a=a) for a in A)
    aset = st['kas'] + mka + fa + sa('L1.12.ROU', l=SEWA) + st['dt'] + sa('L2.E3.SALDO_ASET_LAIN')
    liab = mkl + sum(st['loan'].values()) + sa('L1.12.LIAB_SEWA', l=SEWA)
    ek = st['modal'] + st['sl'] + st['oci']
    return dict(mka=mka, mkl=mkl, aset=aset, liab=liab, ek=ek, pers=pers, bio=bio)
OPEN = open_bs()
prev = dict(mka=OPEN['mka'], mkl=OPEN['mkl'])
TPPN = {t: v('L1.13.TARIF_PPN', t) for t in T}
PMASUK = {t: v('L1.13.PORSI_PPN_MASUKAN', t) for t in T}
GA_IDS = ['L1.10.SEWA_KANTOR_DASAR', 'L1.10.UTIL_KANTOR_DASAR', 'L1.10.KOMUNIKASI_DASAR', 'L1.10.ATK_DASAR', 'L1.10.PERJALANAN_DASAR',
          'L1.10.PROFESIONAL_DASAR', 'L1.10.IZIN_DASAR', 'L1.10.ASURANSI_DASAR', 'L1.10.TI_DASAR', 'L1.10.PEML_KANTOR_DASAR',
          'L1.10.REPRESENTASI_DASAR', 'L1.10.SUMBANGAN_DASAR', 'L1.10.BANK_DASAR', 'L1.10.LAIN_UMUM_DASAR']

for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]; tp = TPPN[t]; pm = PMASUK[t]
    kb, pb = KB[t], PB[t]
    # ---- per kanal lapis umum (K-140, K-143)
    neto_c = {c: (pb['neto_c'].get(c, F(0)) + (kb['rev'][c]['neto'] if c in kb['rev'] else F(0))) for c in C_L1}
    pint_c = {c: (pb['pint'].get(c, F(0)) if c in C3 else kb['rev'][c]['pint']) for c in C_L1}
    dasar_c = {c: neto_c[c] * (1 - pint_c[c]) for c in C_L1}
    vol_c = {c: (sum(pb['rev'][(p, c)]['v'] for p in P3) if c in C3 else F(0)) + (kb['rev'][c]['v'] if c in C4 else F(0)) for c in C_L1}
    internal = pb['internal'] + kb['internal']
    samping = pb['IK']['pdpt'] + kb['jarang']
    pend = sum(neto_c.values()) + samping - internal                     # K-142
    hpp = pb['hpp'] + kb['hpp'] - internal
    # ---- beban penjualan (K-40..K-44, K-90)
    kirim = sum(vol_c[c] * v('L1.8.KIRIM_UNIT', t, c=c) for c in C_L1)
    komisi = sum(neto_c[c] * v('L1.8.KOMISI_PCT', t, c=c) for c in C_L1)
    promosi = v('L1.8.PROMOSI_DASAR', t) * I
    listing = sum(v('L1.8.LISTING', t, c=c) for c in C_L1)
    jual_engine = pb['IK']['olah'] + v('L2.E3.BEBAN_JUAL_LAIN', t) + v('L2.E4.BEBAN_JUAL_LAIN', t)
    piut = {c: dasar_c[c] * (1 + v('L1.13.PORSI_KENA_PPN', t, c=c) * tp) * v('L1.14.DSO', t, c=c) / D for c in C_L1}
    ckpn = {c: piut[c] * v('L1.14.CKPN_PCT', t, c=c) for c in C_L1}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + PENY_JUAL[t] + bck + jual_engine
    # ---- beban umum (K-45)
    ga = {id_: v(id_, t, d=DEPT) * I for id_ in GA_IDS}
    ga_tot = sum(ga.values())
    imbal = v('L1.9.IMBALAN_KERJA', t)
    jasa = v('L1.18.BIAYA_BERSAMA', t) * v('L1.18.PORSI_ENTITAS', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + PENY_UMUM[t] + imbal + PP[t]['amort'] + jasa
    # ---- lain-lain, keuangan (K-100)
    laba_lepas = sum(FA[t][a]['laba'] for a in A)
    lain_in = v('L1.15.LAIN_LAIN', t); prov_beban = v('L1.12.PROVISI_BEBAN', t)
    lain = laba_lepas + lain_in - prov_beban + kb['untung']
    ebit = pend - hpp - bj - bu + lain
    peny_reg = sum(FA[t][a]['peny'] for a in A)
    peny_tot = peny_reg + LS[t]['peny'] + pb['depl']                        # K-101
    bunga = {f: st['loan'][f] * v('L1.12.BUNGA_PCT', t, f=f) / 12 for f in FAS}
    pdpt_bunga = v('L1.15.PDPT_BUNGA', t)
    keu = sum(bunga.values()) + LS[t]['bunga'] - pdpt_bunga
    lsp = ebit - keu
    # ---- PPh (K-83..K-87)
    kor = v('L1.13.KOREKSI', t)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += kor
    pkp = st['lsp_ytd'] + st['kor_ytd'] - v('L1.13.RUGI_FISKAL_AWAL', t)
    pph_ytd = max(F(0), pkp) * v('L1.13.TARIF_PPH', t)
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    dt1 = v('L1.13.PAJAK_TANGGUHAN_SALDO', t)
    pajak_tg = st['dt'] - dt1
    lb = lsp - pph - pajak_tg
    pph25 = v('L1.13.PPH25', t); pph29 = v('L1.13.BAYAR_PPH29', t)
    pph_akhir = st['pph'] + pph - pph25 - pph29
    # ---- PPN (K-80..K-82)
    ppn_k = (sum(dasar_c[c] * v('L1.13.PORSI_KENA_PPN', t, c=c) for c in C_L1) + samping) * tp
    beli_bersih = pb['beli'] + kb['beli'] - pb['internal'] - kb['internal']
    ovh_tunai = pb['ovh_tunai'] + kb['ovh_tunai']
    dasar_lain = ga_tot + ovh_tunai + kirim + promosi + listing + jual_engine
    capex = sum(FA[t][a]['capex'] for a in A)
    ppn_m = (beli_bersih + dasar_lain + capex + pb['jcap']) * tp * pm
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    # ---- modal kerja (K-90..K-96)
    ub = beli_bersih * (1 + tp * pm) * v('L1.14.DPO_BAHAN', t) / D
    ul = dasar_lain * (1 + tp * pm) * v('L1.14.DPO_LAIN', t) / D
    akr = (ga_tot + ovh_tunai) * v('L1.12.HARI_AKRUAL', t) / D
    imb = st['imb'] + imbal - v('L1.9.BAYAR_PESANGON', t) + v('L1.9.UKUR_ULANG', t)
    prov = st['prov'] + prov_beban - v('L1.12.PROVISI_PAKAI', t)
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    pers = pb['pers'] + kb['pers']
    bio = kb['bio_biaya'] + kb['bio_nw']
    um_pel = sum(v('L1.14.UM_PELANGGAN', t, c=c) for c in C_L1); um_pem = v('L1.14.UM_PEMASOK', t)
    mka = sum(piut.values()) - sum(ckpn.values()) + pers + bio + um_pem + PP[t]['akhir']
    mkl = ub + ul + um_pel + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + prov + pb['royal1'] + 0
    # ---- arus kas (K-103)
    ukur = v('L1.9.UKUR_ULANG', t)
    op = lb + peny_tot + pajak_tg - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl']) - ukur
    hasil = sum(FA[t][a]['hasil'] for a in A)
    inv = hasil - capex - pb['jcap']
    cair = sum(v('L1.12.CAIR', t, f=f) for f in KI); angs = sum(v('L1.12.ANGSURAN', t, f=f) for f in KI)
    setmod = v('L1.13.SETOR_MODAL', t); div = v('L1.13.DIVIDEN', t)
    fin0 = cair - angs - LS[t]['pokok'] + setmod - div
    kas_pre = st['kas'] + op + inv + fin0
    kmin = v('L1.12.KAS_MIN', t); plafon = v('L1.12.PLAFON', t, f=RK)
    if kas_pre < kmin: rv = min(kmin - kas_pre, plafon - st['loan'][RK])
    else: rv = -min(kas_pre - kmin, st['loan'][RK])
    fin = fin0 + rv
    kas = kas_pre + rv
    # ---- kas metode langsung (pemeriksaan independen)
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['upah_hb'] - (SD[t][k]['ug'] - st['ug'][k]) + SD[t][k]['bpjs']
                  - (SD[t][k]['ub'] - st['ubp'][k]) + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    masuk = (sum(dasar_c[c] * (1 + v('L1.13.PORSI_KENA_PPN', t, c=c) * tp) for c in C_L1) - (sum(piut.values()) - sum(st['piut'].values()))
             + samping * (1 + tp) + hasil + pdpt_bunga + lain_in + max(F(0), rv) + cair + setmod)
    keluar = (beli_bersih * (1 + tp * pm) - (ub - st['ub']) + dasar_lain * (1 + tp * pm) - (ul - st['ul']) - (akr - st['akr'])
              + komisi + sdm_kas + v('L1.9.BAYAR_PESANGON', t) + PP[t]['bayar'] + (capex + pb['jcap']) * (1 + tp * pm)
              + LS[t]['bayar'] + sum(bunga.values()) + angs + setor + pph25 + pph29 + div + max(F(0), -rv) + pb['royal_bayar']
              + jasa + v('L1.12.PROVISI_PAKAI', t))
    kas_langsung = st['kas'] + masuk - keluar
    # ---- neraca (K-102)
    fa_h = sum(FA[t][a]['h'] for a in A); fa_ak = sum(FA[t][a]['ak'] for a in A); adp = sum(FA[t][a]['adp'] for a in A)
    loan = {f: st['loan'][f] + (v('L1.12.CAIR', t, f=f) - v('L1.12.ANGSURAN', t, f=f) if f in KI else rv) for f in FAS}
    sl = st['sl'] + lb - div
    oci = st['oci'] - ukur
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + dt1 + pb['jalan1']
    liab = mkl + sum(loan.values()) + LS[t]['liab']
    ek = st['modal'] + setmod + sl + oci
    R[t] = dict(neto_c=neto_c, dasar_c=dasar_c, vol_c=vol_c, internal=internal, samping=samping, pend=pend, hpp=hpp,
                kirim=kirim, komisi=komisi, promosi=promosi, listing=listing, jual_engine=jual_engine, piut=piut, ckpn=ckpn,
                bck=bck, bj=bj, ga=ga, ga_tot=ga_tot, imbal=imbal, bu=bu, laba_lepas=laba_lepas, lain_in=lain_in, lain=lain,
                ebit=ebit, peny_reg=peny_reg, peny_tot=peny_tot, ebitda=ebit + peny_tot, bunga=bunga, pdpt_bunga=pdpt_bunga,
                keu=keu, lsp=lsp, pkp=pkp, pph_ytd=pph_ytd, pph=pph, pajak_tg=pajak_tg, lb=lb, pph25=pph25,
                pph_awal=st['pph'], pph_akhir=pph_akhir, ppn_k=ppn_k, beli_bersih=beli_bersih, ovh_tunai=ovh_tunai,
                dasar_lain=dasar_lain, capex=capex, ppn_m=ppn_m, setor=setor, ppn_awal=st['ppn'], ppn_akhir=ppn_akhir,
                ub=ub, ul=ul, akr=akr, imb=imb, thr=thr, bon=bon, ug=ug, ubp=ubp, pers=pers, bio=bio, mka=mka, mkl=mkl,
                mka0=prev['mka'], mkl0=prev['mkl'], op=op, hasil=hasil, inv=inv, fin0=fin0, kas_pre=kas_pre, rv=rv, fin=fin,
                kas0=st['kas'], kas=kas, kas_langsung=kas_langsung, fa_h=fa_h, fa_ak=fa_ak, adp=adp, loan=loan, loan0=dict(st['loan']),
                sl=sl, sl0=st['sl'], oci=oci, aset=aset, liab=liab, ek=ek, angs=angs, div=div, kmin=kmin,
                piut0=sum(st['piut'].values()), ckpn0=sum(st['ckpn'].values()))
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, loan=loan, sl=sl,
              oci=oci, dt=dt1, prov=prov, ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K})
    prev = dict(mka=mka, mkl=mkl)

# ------------------------------------------------------------------ pemeriksaan sendiri
def periksa():
    out = []
    out.append(('2026-12', 'neraca pembuka aset - liab - ekuitas', OPEN['aset'] - OPEN['liab'] - OPEN['ek']))
    out.append(('2026-12', 'tb_awal jumlah', sum(TB_AWAL.values())))
    for i, t in enumerate(T):
        x = R[t]; kb, pb = KB[t], PB[t]
        out.append((t, 'aset - liab - ekuitas', x['aset'] - x['liab'] - x['ek']))
        out.append((t, 'kas tidak langsung - kas langsung', x['kas'] - x['kas_langsung']))
        out.append((t, 'kas awal + arus kas bersih - kas akhir', x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']))
        # pool habis teralokasi + menganggur
        out.append((t, 'pool pabrik dasar - (alokasi + menganggur)', sum(pb['pool'].values()) - sum(pb['CO'][p]['ovh_alok'] for p in P3) - pb['idle']))
        out.append((t, 'gerak pabrik - alokasi gerak', pb['gerak_tot'] - sum(pb['CO'][p]['ovh_gerak'] for p in P3)))
        out.append((t, 'pool kebun dasar - (alokasi + menganggur)', sum(kb['pool'].values()) - sum(kb['KO'][h]['ovh_alok'] for h in H) - kb['idle']))
        out.append((t, 'gerak kebun - alokasi gerak', kb['gerak_tot'] - sum(kb['KO'][h]['ovh_gerak'] for h in H)))
        out.append((t, 'SDM LANGSUNG - upah produk - upah kohort', SD[t]['LANGSUNG']['tot'] - sum(pb['CO'][p]['upah'] for p in P3) - sum(kb['KO'][h]['upah'] for h in H)))
        # mutasi saldo menutup
        for h in H:
            q = KQ[t][h]; ko = kb['KO'][h]
            out.append((t, f'populasi {h}', q['pop0'] + q['masuk'] - q['mati'] - q['jarang'] - q['tebang'] - q['pop1']))
            out.append((t, f'bio biaya {h}', ko['bio0'] + ko['bibit'] + ko['kapital'] - ko['kemat'] - ko['b_teb'] - ko['bio1']))
            out.append((t, f'adj nw {h} = target', ko['adj1'] - ko['target_adj']))
        ky = kb['KY']
        out.append((t, 'kayu m3', ky['q0'] + ky['m3_in'] - ky['jual'] - ky['susut'] - ky['q1']))
        out.append((t, 'kayu Rp', ky['v0'] + ky['b_in'] - ky['hpp'] - ky['susut_rp'] - ky['v1']))
        out.append((t, 'kayu Rp = q1 x hpp/m3', ky['v1'] - ky['q1'] * ky['hpp_m3']))
        for m in M3:
            b = pb['BH'][m]
            out.append((t, f'bahan pabrik Rp {m} = eq x avg', b['ev'] - b['eq'] * b['avg']))
        for m in M4:
            b = kb['BH'][m]
            out.append((t, f'bahan kebun Rp {m} = eq x avg', b['ev'] - b['eq'] * b['avg']))
        for p in P3:
            c = pb['CO'][p]; r_ = PR[t][p]
            out.append((t, f'barang jadi {p} Rp = akhir x cpp', c['fg1'] - r_['akhir'] * c['cpp']))
            out.append((t, f'barang jadi {p} unit', r_['awal'] + r_['prod'] - r_['jual'] - r_['afkir'] - r_['akhir']))
        out.append((t, 'ikutan Rp = eu x avg', pb['IK']['ev'] - pb['IK']['eu'] * pb['IK']['avg']))
        out.append((t, 'kredit ikutan - nilai masuk ikutan', pb['KREDIT'][CHIP] - pb['IK']['masuk']))
        out.append((t, 'jalan', pb['jalan0'] + pb['jcap'] - pb['depl'] - pb['jalan1']))
        out.append((t, 'porsi bersama E3+E4 - 1', PB3[t] + PB4[t] - 1))
        out.append((t, 'cek transfer bibit nilai', pb['internal'] - sum(kb['KO'][h]['bibit'] for h in H)))
        out.append((t, 'cek transfer bibit kuantitas', pb['rev'][(BIBIT, KBN_SENDIRI)]['v'] - MASUK_TOT[t]))
    return out
def cek_kayu():
    return {t: (KB[t]['rev'][PBK_SENDIRI]['v'] - PB[t]['BH'][KAYU_M]['beli'],
                KB[t]['internal'] - PB[t]['BH'][KAYU_M]['beli_rp']) for t in T}

if __name__ == '__main__':
    for t in T:
        x = R[t]; cap = CAP[t]; kb = KB[t]; pb = PB[t]
        print('==', t)
        print(' kebun', {h: (round(float(KQ[t][h]['pop1'])), round(float(KQ[t][h]['m3_tebang']), 2)) for h in H},
              'util', round(float(UTIL4[t]), 4), 'fs4', float(FS4[t]), 'kurang', {s: float(KH[t][s]['kurang']) for s in S4})
        print(' kayu', {k: round(float(kb['KY'][k]), 2) for k in ('m3_in', 'jual', 'hpp_m3', 'q1', 'v1')},
              'untung', rnd(kb['untung']), 'kemat', rnd(kb['kemat']))
        print(' pabrik prod', {p: round(float(PR[t][p]['prod']), 2) for p in P3}, 'util', {s: round(float(cap['util'][s]), 4) for s in S3},
              'fs', round(float(cap['fs']), 4), 'shift', {s: int(cap['shift'][s]) for s in S3})
        print(' cpp', {p: round(float(pb['CO'][p]['cpp']), 2) for p in P3}, 'idle3', rnd(pb['idle']))
        print(' pend', rnd(x['pend']), 'hpp', rnd(x['hpp']), 'bj', rnd(x['bj']), 'bu', rnd(x['bu']), 'lain', rnd(x['lain']),
              'ebit', rnd(x['ebit']), 'lb', rnd(x['lb']))
        print(' kas', rnd(x['kas']), 'op', rnd(x['op']), 'rv', rnd(x['rv']), 'ppn', rnd(x['ppn_akhir']), 'pph', rnd(x['pph_akhir']),
              'aset', rnd(x['aset']), 'liab+ek', rnd(x['liab'] + x['ek']))
    print('cek kayu (kuantitas, nilai):', {t: (float(a), float(b)) for t, (a, b) in cek_kayu().items()})
    bad = [(t, n, float(v_)) for t, n, v_ in periksa() if v_ != 0]
    print('periksa: selisih tidak nol =', bad)
    unused = [k for k in ISI if k not in USED]
    print('isian tidak terpakai:', unused)
