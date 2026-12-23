# Hitung tangan pemeriksa PENULIS KEBIJAKAN PRD-09 (E4 kebun + E3 PKS + lapis umum), ditulis dari kalimat KEBIJAKAN.md
# (bukan dari rumus) untuk menguji bahwa kalimat itu cukup dan benar. Dibandingkan dengan keluaran mesin lama /tmp/p09
# (identik dengan registry 20 Des untuk paket ini). Lapis umum disesuaikan dari skenario_prd06/kunci/hitung.py. DATA REKAAN.
import csv, os
MUT = os.environ.get('MUT', '')   # emulasi mutasi rumus (uji_mutasi_tangan.py); kosong = model asli
from fractions import Fraction as F

BT = '/home/claude/backtest/PRD-09'
MAS = BT + '/masukan'
Z = F(0)


def rd(p):
    with open(p, encoding='utf-8') as f_:
        return list(csv.DictReader(f_))


PER = rd(MAS + '/periode.csv'); T = [r['periode'] for r in PER]; DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ANG = rd(MAS + '/anggota.csv')
def mem(d, lk): return [r['anggota'] for r in ANG if r['dimensi'] == d and r['lingkup'] == lk]
ATR = {}
for r in ANG:
    if r['atribut']:
        for kv in r['atribut'].split(';'):
            k_, v_ = kv.split('=', 1); ATR[(r['dimensi'], r['anggota'], k_)] = v_
C1 = mem('c', 'L1'); K = mem('k', 'L1'); A = mem('a', 'L1'); FAS = mem('f', 'L1'); DEPT = mem('d', 'L1'); SEWA = mem('l', 'L1')
H = mem('h', 'E4'); S4 = mem('s', 'E4'); M4 = mem('m', 'E4'); P4 = mem('p', 'E4'); C4 = mem('c', 'E4'); G4 = mem('g', 'E4')
P3 = mem('p', 'E3'); C3 = mem('c', 'E3'); S3 = mem('s', 'E3'); M3 = mem('m', 'E3'); B3 = mem('b', 'E3'); J3 = mem('j', 'E3'); G3 = mem('g', 'E3')
ISI = {}
for r in rd(MAS + '/isian.csv'):
    ISI[(r['id'], r['indeks'], r['periode'])] = r['nilai']
SAW = {(r['id'], r['indeks']): F(r['nilai']) for r in rd(MAS + '/saldo_awal.csv')}
def raw(i, idx='', t=None):
    if t is not None and (i, idx, t) in ISI: return ISI[(i, idx, t)]
    return ISI.get((i, idx, '*'))
def v(i, idx='', t=None):
    x = raw(i, idx, t); return F(x) if x not in (None, '') else Z
def ix(**kw): return '|'.join(f'{a}={b}' for a, b in kw.items())
def sa(i, idx=''): return SAW.get((i, idx), Z)
def mi(ym): y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
def nx(i): return T[i + 1] if i < len(T) - 1 else T[i]

GA_ID = ['L1.10.SEWA_KANTOR_DASAR', 'L1.10.UTIL_KANTOR_DASAR', 'L1.10.KOMUNIKASI_DASAR', 'L1.10.ATK_DASAR', 'L1.10.PERJALANAN_DASAR',
         'L1.10.PROFESIONAL_DASAR', 'L1.10.IZIN_DASAR', 'L1.10.ASURANSI_DASAR', 'L1.10.TI_DASAR', 'L1.10.PEML_KANTOR_DASAR',
         'L1.10.REPRESENTASI_DASAR', 'L1.10.SUMBANGAN_DASAR', 'L1.10.BANK_DASAR', 'L1.10.LAIN_UMUM_DASAR']
SKV = lambda t: v('L1.17.SKEN_VOL', '', t); SKH = lambda t: v('L1.17.SKEN_HARGA', '', t); SKB = lambda t: v('L1.17.SKEN_BAHAN', '', t)
SKE = lambda t: v('L1.17.SKEN_ENERGI', '', t); SKU = lambda t: v('L1.17.SKEN_UPAH', '', t)
IINF, IUP = {}, {}
a_, b_ = F(1), F(1)
for t in T:
    a_ *= 1 + v('L1.1.INFLASI', '', t); b_ *= 1 + v('L1.1.NAIK_UPAH', '', t); IINF[t] = a_; IUP[t] = b_
HK = {t: DAYS[t] - v('L1.1.HARI_LIBUR', '', t) for t in T}
OWN, PL, P3K, ANGK, KIM = M3
CPO = P3[0]; TBS = P4[0]; C_PKS, C_LUAR = C4
TBM = H[0]

# ================================================================== E3 volume dan alur massa (K-10, K-20..K-23, K-23a..b)
VOLC = {t: {c: v('L3.PRD09.VOL_JUAL_CPO', ix(p=CPO, c=c), t) * (1 + SKV(t)) for c in C3} for t in T}
VOLP = {t: sum(VOLC[t].values()) for t in T}
REND = {}
KOEF = {}
for t in T:
    for s in S3:
        ks = sum(v('L3.PRD09.KOEF_IKUTAN_TAHAP', ix(b=b, s=s), t) for b in B3)
        REND[(t, s)] = 1 - ks - (Z if MUT == 'rend_tanpa_loss' else v('L3.PRD09.LOSS_TAHAP', ix(s=s), t))
        for b in B3: KOEF[(t, b, s)] = v('L3.PRD09.KOEF_IKUTAN_TAHAP', ix(b=b, s=s), t)
E3 = {t: {} for t in T}
sj = sa('L2.E3.STOK_JADI_UNIT', ix(p=CPO))
for i, t in enumerate(T):
    D = DAYS[t]
    target = VOLP[t if MUT == 'target_cpo_berjalan' else nx(i)] * v('L3.PRD09.DIO_JADI_L3', ix(p=CPO), t) / D
    hapus = sj * v('L3.PRD09.SUSUT_TANGKI', ix(p=CPO), t)
    prod = max(Z, VOLP[t] + target + hapus - sj)
    inp = {}
    for k_, s in enumerate(S3):
        pr = F(1)
        for s2 in S3[k_:]: pr *= REND[(t, s2)]
        inp[s] = prod / pr
    out = {s: inp[s] * REND[(t, s)] for s in S3}
    ik = {b: sum(inp[s] * KOEF[(t, b, s)] for s in S3) for b in B3}
    jm = {s: inp[s] * v('L3.PRD09.JAM_MESIN_KG', ix(p=CPO, s=s), t) for s in S3}
    jo = {s: inp[s] * v('L2.E3.JAM_ORANG_UNIT', ix(p=CPO, s=s), t) for s in S3}
    jt = {s: HK[t] * v('L3.PRD09.SHIFT_TAHAP', ix(s=s), t) * v('L3.PRD09.JAM_SHIFT_TAHAP', ix(s=s), t) * v('L3.PRD09.LINI_TAHAP', ix(s=s), t)
          * (1 - v('L3.PRD09.HENTI_TAHAP', ix(s=s), t)) for s in S3}
    util = {s: (jm[s] / jt[s] if jt[s] else Z) for s in S3}
    up = max(util.values())
    E3[t] = dict(target=target, hapus=hapus, prod=prod, sj0=sj, inp=inp, out=out, ik=ik, jm=jm, jo=jo, jt=jt, util=util, up=up,
                 input=inp[S3[0]], jm_tot=sum(jm.values()), jo_tot=sum(jo.values()))
    sj = sj + prod - VOLP[t] - hapus
    E3[t]['sj'] = sj
# upah harian dan borongan E3 (K-52)
BASIS = {s: ATR[('s', s, 'L2.E3.BASIS_UPAH')] for s in S3}
for t in T:
    e = E3[t]
    jam = sum(e['jo'][s] for s in S3 if BASIS[s] == 'JAM')
    bor = sum(e['inp' if MUT == 'borong_dari_input' else 'out'][s] * v('L2.E3.TARIF_BORONG', ix(s=s), t) for s in S3 if BASIS[s] == 'BORONG')
    e['upah_var'] = (jam * v('L1.9.TARIF_JAM_HARIAN', '', t) + bor) * IUP[t] * (1 + SKU(t))
    e['shift_biaya'] = Z  # tidak ada shift cadangan
# ikutan stok (K-23b)
IK = {t: {} for t in T}
for b in B3:
    su, sv = sa('L2.E3.STOK_IKUTAN_UNIT', ix(b=b)), sa('L2.E3.SALDO_IKUTAN', ix(b=b))
    for i, t in enumerate(T):
        D = DAYS[t]
        nrv = v('L3.PRD09.HARGA_IKUTAN_L3', ix(b=b), t) * (1 + SKH(t)) * (1 - (Z if MUT == 'nrv_tanpa_biaya' else v('L3.PRD09.BIAYA_JUAL_IKUTAN', ix(b=b), t)))
        vol = E3[t]['ik'][b]
        tg = E3[t if MUT == 'target_ikutan_berjalan' else nx(i)]['ik'][b] * v('L3.PRD09.DIO_IKUTAN_L3', ix(b=b), t) / D
        jual = max(Z, su + vol - tg)
        nil = vol * nrv
        avg = (sv + nil) / (su + vol) if su + vol else Z
        hpp = jual * avg
        pd = jual * v('L3.PRD09.HARGA_IKUTAN_L3', ix(b=b), t) * (1 + SKH(t))
        bj = pd * v('L3.PRD09.BIAYA_JUAL_IKUTAN', ix(b=b), t)
        IK[t][b] = dict(nrv=nrv, vol=vol, tg=tg, jual=jual, nil=nil, avg=avg, hpp=hpp, pd=pd, bj=bj, su=su + vol - jual, sv=sv + nil - hpp)
        su, sv = su + vol - jual, sv + nil - hpp

# ================================================================== E4 populasi (K-18..K-23a)
POP = {t: {} for t in T}
for h in H:
    kh = ix(h=h)
    pop0, umur0 = sa('L2.E4.POP', kh), sa('L2.E4.UMUR', kh)
    for t in T:
        D = DAYS[t]
        masuk = v('L3.PRD09.LUAS_TANAM', kh, t) * v('L3.PRD09.POKOK_HA', kh, t)
        mt = v('L3.PRD09.AFKIR_BIBIT_PCT', kh, t); mort = v('L3.PRD09.MORT_POKOK', kh, t)
        tersedia = pop0 + masuk * (1 - mt)
        mati = masuk * mt + tersedia * mort
        cull = Z; panen = Z
        pop = pop0 + masuk - mati - cull - panen
        pb = v('L2.E4.PORSI_BULAN', kh, t)
        eh = (pop0 + (masuk - mati - cull - panen) * pb) * D
        ptm = v('L3.PRD09.PORSI_TM', kh, t)
        ehp = eh * ptm
        umur = umur0 + D if (masuk == 0 or MUT == 'umur_tanam_lama') else v('L3.PRD09.UMUR_TANAM', kh, t) + D * pb
        jj = ehp * v('L3.PRD09.JANJANG_POKOK_HARI', kh, t) * (1 + SKV(t))
        kg = jj * v('L3.PRD09.BJR', kh, t)
        pha = v('L3.PRD09.POKOK_HA', kh, t)
        jo_rate = (v('L3.PRD09.HK_HA_TAHUN', kh, t) * v('L3.PRD09.JAM_PER_HK', '', t) / pha if pha else Z) / 12 / (HK[t] if MUT == 'jam_orang_hari_kerja' else D)
        POP[t][h] = dict(pop0=pop0, masuk=masuk, mt=mt, mort=mort, tersedia=tersedia, mati=mati, pop=pop, eh=eh, ptm=ptm, ehp=ehp, umur=umur,
                         jj=jj, kg=kg, jo=eh * jo_rate, kdg=raw('L3.PRD09.HAMPARAN_BLOK', kh, t), luas=v('L3.PRD09.LUAS_BLOK', kh, t))
        pop0, umur0 = pop, umur
CAP = {}
for t in T:
    D = DAYS[t]
    kap = {s: v('L3.PRD09.JML_ANCAK', ix(s=s), t) * v('L3.PRD09.POKOK_ANCAK', ix(s=s), t) * (D - v('L2.E4.HARI_KOSONG', ix(s=s), t)) for s in S4}
    ehs = {s: sum((POP[t][h]['eh'] for h in H if POP[t][h]['kdg'] == s), Z) for s in S4}
    jjs = {s: sum((POP[t][h]['jj'] for h in H if POP[t][h]['kdg'] == s), Z) for s in S4}
    jos = {s: sum((POP[t][h]['jo'] for h in H if POP[t][h]['kdg'] == s), Z) for s in S4}
    hc = {s: v('L3.PRD09.JML_ANCAK', ix(s=s), t) * v('L3.PRD09.PEMANEN_ANCAK', ix(s=s), t) for s in S4}
    jav = {s: hc[s] * v('L2.E4.JAM_ORANG_HARI', ix(s=s), t) * (D if MUT == 'jam_tersedia_hari_kal' else HK[t]) for s in S4}
    kur = {s: max(Z, jos[s] - jav[s]) for s in S4}
    jrata = {s: (jjs[s] / ehs[s] if ehs[s] else Z) for s in S4}
    tarif = {s: v('L3.PRD09.BORONG_RAWAT', ix(s=s), t) + (Z if MUT == 'tarif_tanpa_premi' else v('L3.PRD09.PREMI_JANJANG', ix(s=s), t) * jrata[s]) for s in S4}
    util = sum(ehs.values()) / sum(kap.values())
    fs = min(F(1), util / v('L2.E4.KAP_NORMAL', '', t))
    upah_var = (sum(kur.values()) * v('L1.9.TARIF_JAM_HARIAN', '', t) + sum(ehs[s] * tarif[s] for s in S4)) * (1 if MUT == 'e4_upah_tanpa_idx' else IUP[t]) * (1 + SKU(t))
    CAP[t] = dict(kap=kap, ehs=ehs, jos=jos, hc=hc, jav=jav, kur=kur, jrata=jrata, tarif=tarif, util=util, fs=fs, upah_var=upah_var,
                  eh_tot=sum(POP[t][h]['eh'] for h in H), jo_tot=sum(POP[t][h]['jo'] for h in H))
# bahan kebun (K-24..K-27)
B4 = {t: {} for t in T}
USE4 = {t: {(h, m): POP[t][h]['eh'] * v('L3.PRD09.DOSIS_TAHUN', ix(h=h, m=m), t) / 12 / DAYS[t] * (1 + v('L2.E4.SELISIH_PAKAI', ix(m=m), t))
            for h in H for m in M4} for t in T}
HL4 = {M4[0]: 'L3.PRD09.HARGA_PUPUK', M4[1]: 'L3.PRD09.HARGA_HERBISIDA'}
for m in M4:
    su, sv = sa('L2.E4.STOK_UNIT', ix(m=m)), sa('L2.E4.SALDO_BAHAN', ix(m=m))
    for i, t in enumerate(T):
        pk = sum(USE4[t][(h, m)] for h in H); pkn = sum(USE4[nx(i)][(h, m)] for h in H)
        hg = v(HL4[m], '', t) * (1 + SKB(t))
        tg = pkn * v('L3.PRD09.DIO_BAHAN_KEBUN', ix(m=m), t) / DAYS[t]
        beli = max(Z, pk + tg - su); brp = beli * hg
        avg = (sv + brp) / (su + beli) if su + beli else Z
        B4[t][m] = dict(pk=pk, hg=hg, tg=tg, beli=beli, brp=brp, avg=avg, dipakai=pk * avg, su=su + beli - pk, sv=sv + brp - pk * avg)
        su, sv = su + beli - pk, sv + brp - pk * avg
PAKAN = {t: {h: sum(USE4[t][(h, m)] * B4[t][m]['avg'] for m in M4) for h in H} for t in T}

# ================================================================== aset tetap, sewa, prepaid (K-60..K-65)
AS = {}
for a in A:
    ka = ix(a=a)
    AS[a] = dict(tuj=ATR[('a', a, 'L1.11.TUJUAN')], umur=v('L1.11.UMUR', ka), sisa=v('L1.11.NILAI_SISA', ka), tgl=raw('L1.11.TGL', ka),
                 h0=sa('L1.11.HARGA', ka), ak0=sa('L1.11.AKUM', ka), adp0=sa('L1.11.ADP', ka), siap=raw('L1.11.BULAN_SIAP', ka),
                 lepas=raw('L1.11.BULAN_LEPAS', ka))
FA = {t: {} for t in T}
for a in A:
    d0 = AS[a]; ka = ix(a=a); hh, ak, adp = d0['h0'], d0['ak0'], d0['adp0']
    for t in T:
        d = dict(capex=v('L1.11.CAPEX', ka, t), peny=Z, laba=Z, hasil=Z)
        adp += d['capex']
        if d0['siap'] == t: hh += adp; adp = Z
        if d0['lepas'] == t:
            d['hasil'] = v('L1.11.HASIL_JUAL', ka, t); d['laba'] = d['hasil'] - (hh - ak); hh, ak = Z, Z
        else:
            st0 = d0['tgl'] or d0['siap']
            if hh and st0 and mi(st0) <= mi(t) < mi(st0) + int(d0['umur']):
                d['peny'] = (hh - d0['sisa']) / d0['umur']; ak += d['peny']
        d.update(h=hh, ak=ak, adp=adp); FA[t][a] = d
LS = {t: {} for t in T}; SW = {}
for l in SEWA:
    kl = ix(l=l); mulai = raw('L1.12.MULAI_SEWA', kl); masa = int(v('L1.12.MASA_SEWA', kl)); rs = v('L1.12.DISKONTO', kl) / 12
    bayar = v('L1.12.BAYAR_SEWA', kl, mulai)
    PV = bayar * (1 - (1 + rs) ** (-masa)) / rs * (1 + rs)
    SW[l] = dict(tuj=ATR[('l', l, 'L1.12.TUJUAN_SEWA')], PV=PV)
    liab, rou = sa('L1.12.LIAB_SEWA', kl), sa('L1.12.ROU', kl)
    for t in T:
        d = dict(bunga=Z, bayar=Z, peny=Z)
        if mi(mulai) <= mi(t) < mi(mulai) + masa:
            if t == mulai: liab += PV; rou += PV
            else: d['bunga'] = liab * rs; liab += d['bunga']
            d['bayar'] = v('L1.12.BAYAR_SEWA', kl, t); liab -= d['bayar']; d['peny'] = PV / masa; rou -= d['peny']
        d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga']); LS[t][l] = d
PP = {}
pre0 = sa('L1.12.PREPAID_SALDO'); MM = int(v('L1.12.MASA_MANFAAT')); pre = pre0; sisa0 = pre0
for t in T:
    am0 = min(sisa0, pre0 / MM); sisa0 -= am0
    am = am0 + sum(v('L1.12.PREPAID_BAYAR', '', tb) / MM for tb in T if v('L1.12.PREPAID_BAYAR', '', tb) and mi(tb) <= mi(t) < mi(tb) + MM)
    by = v('L1.12.PREPAID_BAYAR', '', t)
    PP[t] = dict(bayar=by, amort=am, akhir=pre + by - am); pre = PP[t]['akhir']
def peny_tuj(t, u):
    return sum((FA[t][a]['peny'] for a in A if AS[a]['tuj'] == u), Z) + sum((LS[t][l]['peny'] for l in SEWA if SW[l]['tuj'] == u), Z)

# ================================================================== SDM (K-50..K-58)
SD = {t: {} for t in T}
thr_b = {k: sa('L1.9.UTANG_THR', ix(k=k)) for k in K}; bon_b = {k: sa('L1.9.UTANG_BONUS', ix(k=k)) for k in K}
def batas(i, t):
    r = raw(i, '', t); return F(r) if r not in (None, '') else None
for t in T:
    D = DAYS[t]; nm = int(t[-2:])
    for k in K:
        kk = ix(k=k)
        hc = v('L1.9.HC_DASAR', kk, t) + v('L1.9.HC_KHUSUS', kk, t)
        dasar = (v('L1.9.GAJI_POKOK', kk, t) + v('L1.9.TUNJANGAN', kk, t)) * IUP[t] * (1 + SKU(t))
        gaji = hc * dasar * (1 + v('L1.9.LEMBUR_PCT', kk, t))
        uh = E3[t]['upah_var'] + E3[t]['shift_biaya'] + CAP[t]['upah_var'] if k == 'LANGSUNG' else Z
        thr = hc * dasar * v('L1.9.FAKTOR_THR', kk, t) / 12; bon = hc * dasar * v('L1.9.FAKTOR_BONUS', kk, t) / 12
        def pg(ti, bi):
            bt = batas(bi, t); return hc * (min(dasar, bt) if bt is not None else dasar) * v(ti, '', t)
        prog = dict(kes=pg('L1.9.TARIF_KES', 'L1.9.BATAS_KES'), jht=pg('L1.9.TARIF_JHT', 'L1.9.BATAS_JHT'), jkk=pg('L1.9.TARIF_JKK', 'L1.9.BATAS_JKK'),
                    jkm=pg('L1.9.TARIF_JKM', 'L1.9.BATAS_JKM'), jp=pg('L1.9.TARIF_JP', 'L1.9.BATAS_JP'))
        bpjs = sum(prog.values())
        tb_ = thr_b[k] + thr if nm == int(v('L1.9.BULAN_THR')) else Z; thr_b[k] += thr - tb_
        bb_ = bon_b[k] + bon if nm == int(v('L1.9.BULAN_BONUS')) else Z; bon_b[k] += bon - bb_
        SD[t][k] = dict(hc=hc, gaji=gaji, uh=uh, thr=thr, bon=bon, bpjs=bpjs, tot=gaji + uh + thr + bon + bpjs, thr_bayar=tb_, bon_bayar=bb_,
                        thr_ak=thr_b[k], bon_ak=bon_b[k], ug=(gaji + uh) * v('L1.9.HARI_BAYAR_GAJI', '', t) / D,
                        ub=bpjs * v('L1.9.HARI_BAYAR_BPJS', '', t) / D, **prog)

# ================================================================== E4 pool, biaya blok, aset biologis, TBS (K-29..K-37 kebun)
POOL4_DASAR = {'listrik dan air emplasemen': 'L2.E4.POOL_LISTRIK_DASAR', 'pemeliharaan jalan dan jembatan': 'L2.E4.POOL_PEML_KDG_DASAR',
               'pengendalian hama dan sanitasi': 'L2.E4.POOL_SANITASI_DASAR', 'rumah tangga dan keamanan kebun': 'L2.E4.POOL_RT_FARM_DASAR',
               'riset agronomi dan analisa daun': 'L2.E4.POOL_LAB_KESEHATAN_DASAR', 'asuransi tanaman': 'L2.E4.POOL_ASURANSI_TERNAK_DASAR'}
BAS4 = ['jo', 'jo', 'luas', 'eh', 'luas', 'eh', 'jo', 'kg', 'eh']
P4R = v('L3.PRD09.PORSI_BERSAMA_E4'); P3R = v('L3.PRD09.PORSI_BERSAMA_E3')
CO4 = {t: {} for t in T}
for t in T:
    I = IINF[t]; cap = CAP[t]
    pool = {G4[0]: SD[t]['TIDAK_LANGSUNG']['tot'] * P4R, G4[1]: SD[t]['STAF_PABRIK']['tot'] * P4R, G4[2]: peny_tuj(t, 'PABRIK') * P4R}
    for g, i_ in POOL4_DASAR.items():
        pool[g] = v(i_, '', t) * I * ((1 + SKE(t)) if g == G4[3] else 1)
    gs = v('L2.E4.POOL_SANITASI_TARIF', '', t) * cap['eh_tot'] * (1 if MUT == 'sanitasi_gerak_tanpa_idx' else I)
    gerak = v('L2.E4.POOL_LISTRIK_TARIF', '', t) * cap['eh_tot'] * I * (1 + SKE(t)) + gs
    nilai_tambah = gs if MUT == 'gerak_sanitasi_ikut_nilai' else Z
    bas = {'jo': {h: POP[t][h]['jo'] for h in H}, 'eh': {h: POP[t][h]['eh'] for h in H}, 'luas': {h: POP[t][h]['luas'] for h in H},
           'kg': {h: POP[t][h]['kg'] for h in H}}
    pn = dict(pool); pn[G4[5]] += nilai_tambah
    var = {g: pn[g] * v('L2.E4.POOL_VAR_PCT', ix(g=g), t) for g in G4}
    tet = {g: pn[g] - var[g] for g in G4}
    ser = {g: tet[g] * cap['fs'] for g in G4}
    idle = sum(tet[g] - ser[g] for g in G4) + sum((var[g] + ser[g] for gi, g in enumerate(G4) if sum(bas[BAS4[gi]].values()) == 0), Z)
    for h in H:
        al = sum(((var[g] + ser[g]) * bas[BAS4[gi]][h] / sum(bas[BAS4[gi]].values()) if sum(bas[BAS4[gi]].values()) else Z) for gi, g in enumerate(G4))
        og = gerak * POP[t][h]['eh'] / cap['eh_tot']
        upah = SD[t]['LANGSUNG']['tot'] * (1 if MUT == 'upah_blok_tanpa_porsi' else P4R) * POP[t][h]['jo'] / cap['jo_tot']
        biaya = PAKAN[t][h] + upah + al + og
        pk = v('L3.PRD09.PORSI_KAPITAL_BLOK', ix(h=h), t)
        CO4[t][h] = dict(upah=upah, ovh=al + og, biaya=biaya, kap=biaya * pk, lgs=biaya * (1 - pk))
    CO4[t]['_'] = dict(pool=pool, gerak=gerak, idle=idle, tunai=sum(pool[g] for g in POOL4_DASAR) + gerak)
BIO = {t: {} for t in T}
for h in H:
    kh = ix(h=h); bio0 = sa('L2.E4.BIO_BIAYA', kh)
    for t in T:
        D = DAYS[t]; q = POP[t][h]; c = CO4[t][h]
        beli = q['masuk'] * v('L3.PRD09.HARGA_BIBIT', kh, t)
        sumber = bio0 + beli + c['kap']
        den = q['pop0'] + q['masuk']; pe = (sumber / (q['pop'] if MUT == 'biaya_per_pokok_akhir' else den)) if den else Z
        kem = q['mati'] * pe
        sisa = max(F(D), v('L3.PRD09.UMUR_EKONOMIS', kh, t) - q['umur'] + (Z if MUT == 'sisa_tanpa_hari' else D))
        am = (sumber - kem) * q['ptm'] * D / sisa
        bio = sumber - kem - am
        BIO[t][h] = dict(beli=beli, sumber=sumber, pe=pe, kem=kem, sisa=sisa, am=am, bio=bio, hasil_rp=c['lgs'] + am)
        bio0 = bio
def _prodk(t): return sum(POP[t][h]['kg'] * v('L3.PRD09.BAURAN_TBS', ix(h=h, p=TBS), t) for h in H) * (1 - (Z if MUT == 'tanpa_susut_proses' else v('L2.E4.SUSUT_PROSES', ix(p=TBS), t)))
PRODK = {t: _prodk(t) for t in T}
HS = {}
sk, sv = sa('L2.E4.STOK_KG', ix(p=TBS)), sa('L2.E4.SALDO_HASIL', ix(p=TBS))
for t in T:
    D = DAYS[t]
    prod = PRODK[t]
    mrp = sum(BIO[t][h]['hasil_rp'] * v('L3.PRD09.BAURAN_TBS', ix(h=h, p=TBS), t) for h in H)
    tg = (PRODK[nx(T.index(t))] if MUT == 'target_tbs_berikut' else prod) * v('L3.PRD09.DIO_TBS_KEBUN', ix(p=TBS), t) / D
    sus = sk * v('L2.E4.SUSUT_PCT', ix(p=TBS), t)
    jual = max(Z, sk + prod - tg - sus)
    avg = (sv + mrp) / (sk + prod) if sk + prod else Z
    HS[t] = dict(prod=prod, mrp=mrp, tg=tg, sus=sus, jual=jual, avg=avg, hpp=jual * avg, sus_rp=sus * avg, sk=sk + prod - jual - sus,
                 sv=sv + mrp - jual * avg - sus * avg)
    sk, sv = HS[t]['sk'], HS[t]['sv']
REV4 = {t: {} for t in T}
for t in T:
    for c in C4:
        vol = HS[t]['jual'] * v('L3.PRD09.PORSI_KANAL_TBS', ix(p=TBS, c=c), t)
        hg = (HS[t]['avg'] / (1 + SKH(t)) if 1 + SKH(t) else Z) if c == C_PKS else v('L3.PRD09.HARGA_TBS_LUAR', ix(p=TBS), t)
        kot = vol * hg * (1 + SKH(t))
        REV4[t][c] = dict(vol=vol, kot=kot, neto=kot, internal=(1 if c == C_PKS else 0))

# ================================================================== E3 bahan, biaya produksi (K-24..K-37 PKS)
HL3 = {PL: None, P3K: None, ANGK: 'L3.PRD09.HARGA_ANGKUT', KIM: 'L3.PRD09.HARGA_KIMIA_PKS'}
def harga_lokal3(m, t):
    if m == OWN:
        ht = HS[t]['avg'] / (1 + SKH(t)) if 1 + SKH(t) else Z
        return ht * (1 + SKH(t)) * (1 if MUT == 'harga_sendiri_tanpa_refaksi' else (1 - v('L2.E3.REFAKSI_PCT', ix(m=OWN), t))) / (1 + SKB(t)) if 1 + SKB(t) else Z
    if m == PL: return v('L3.PRD09.HARGA_TBS_PLASMA', '', t) * (1 if MUT == 'plasma_tanpa_potongan' else (1 - v('L3.PRD09.POTONGAN_PLASMA', '', t)))
    if m == P3K: return v('L3.PRD09.HARGA_TBS_PIHAK3', '', t) * (1 - v('L3.PRD09.POTONGAN_PIHAK3', '', t))
    return v(HL3[m], '', t)
USE3 = {t: {m: E3[t]['input'] * v('L3.PRD09.PORSI_BAHAN_MASUK', ix(p=CPO, m=m), t) * (1 + v('L2.E3.SELISIH_PAKAI', ix(m=m), t)) for m in M3} for t in T}
B3D = {t: {} for t in T}
for m in M3:
    su, sv = sa('L2.E3.STOK_UNIT', ix(m=m)), sa('L2.E3.SALDO_BAHAN', ix(m=m))
    for i, t in enumerate(T):
        rf = v('L2.E3.REFAKSI_PCT', ix(m=m), t)
        hg = (harga_lokal3(m, t) / (1 - rf) if 1 - rf else Z) * (1 + SKB(t))
        tg = USE3[nx(i)][m] * v('L3.PRD09.DIO_BAHAN_PKS', ix(m=m), t) / DAYS[t]
        pk = USE3[t][m]
        beli = max(Z, pk + tg - su); brp = beli * hg
        avg = (sv + brp) / (su + beli) if su + beli else Z
        B3D[t][m] = dict(hg=hg, tg=tg, pk=pk, beli=beli, brp=brp, avg=avg, dipakai=pk * avg, su=su + beli - pk, sv=sv + brp - pk * avg)
        su, sv = su + beli - pk, sv + brp - pk * avg
POOL3_DASAR = {G3[3]: 'L2.E3.POOL_LISTRIK_DASAR', G3[4]: 'L2.E3.POOL_AIR_DASAR', G3[5]: 'L2.E3.POOL_PEML_MESIN_DASAR', G3[6]: 'L2.E3.POOL_PEML_BANG_DASAR',
               G3[7]: 'L2.E3.POOL_RT_PABRIK_DASAR', G3[8]: 'L2.E3.POOL_MUTU_DASAR', G3[9]: 'L2.E3.POOL_ASURANSI_PABRIK_DASAR'}
TARIF3 = ['L2.E3.POOL_LISTRIK_TARIF', 'L2.E3.POOL_AIR_TARIF', 'L2.E3.POOL_PEML_MESIN_TARIF']
CO3 = {}
wip0 = sa('L2.E3.SALDO_WIP', ix(p=CPO)); sjr = sa('L2.E3.SALDO_JADI', ix(p=CPO))
for t in T:
    I = IINF[t]; e = E3[t]; D = DAYS[t]
    pool = {G3[0]: SD[t]['TIDAK_LANGSUNG']['tot'] * P3R, G3[1]: SD[t]['STAF_PABRIK']['tot'] * P3R, G3[2]: peny_tuj(t, 'PABRIK') * P3R}
    for g, i_ in POOL3_DASAR.items(): pool[g] = v(i_, '', t) * I * ((1 + SKE(t)) if g == G3[3] else 1)
    gerak = [v(TARIF3[0], '', t) * e['jm_tot'] * I * (1 + SKE(t)), v(TARIF3[1], '', t) * e['jm_tot'] * I, v(TARIF3[2], '', t) * e['jm_tot'] * I]
    var = {g: pool[g] * v('L2.E3.POOL_VAR_PCT', ix(g=g), t) for g in G3}
    fs = (e['up'] / v('L2.E3.KAP_NORMAL', '', t)) if MUT == 'serap_tanpa_batas' else min(F(1), e['up'] / v('L2.E3.KAP_NORMAL', '', t))
    tet = {g: pool[g] - var[g] for g in G3}
    ser = {g: tet[g] * fs for g in G3}
    idle = sum(tet[g] - ser[g] for g in G3)   # satu produk, semua basis tidak nol
    ovh = sum(var[g] + ser[g] for g in G3) + sum(gerak)
    energi = sum(e['inp'][s] * v('L3.PRD09.ENERGI_KG', ix(p=CPO, s=s, j=j), t) * v('L3.PRD09.HARGA_ENERGI_L3', ix(j=j), t) for s in S3 for j in J3) * I * (1 + SKE(t))
    upah = SD[t]['LANGSUNG']['tot'] * P3R
    bahan = sum(B3D[t][m]['dipakai'] for m in M3)
    kredit = sum(IK[t][b]['nil'] for b in B3)
    biaya = bahan + upah + energi + ovh - kredit
    wip = biaya * v('L2.E3.HARI_WIP', ix(p=CPO), t) / D
    sel = biaya + wip0 - wip
    hu = (sjr + sel) / (e['sj0'] + e['prod'])
    hpp = VOLP[t] * hu; afk = e['hapus'] * hu
    sjr = sjr + sel - hpp - afk
    CO3[t] = dict(pool=pool, gerak=gerak, var=var, fs=fs, idle=idle, ovh=ovh, energi=energi, upah=upah, bahan=bahan, kredit=kredit, biaya=biaya,
                  wip=wip, sel=sel, hu=hu, hpp=hpp, afk=afk, sjr=sjr, tunai=sum(pool[g] for g in POOL3_DASAR) + sum(gerak))
    wip0 = wip
REV3 = {t: {} for t in T}
for t in T:
    for c in C3:
        kpc = ix(p=CPO, c=c)
        kot = VOLC[t][c] * v('L3.PRD09.HARGA_CPO', kpc, t) * (1 + SKH(t))
        dis = kot * v('L3.PRD09.POTONGAN_FFA', kpc, t); kl = kot * v('L2.E3.KLAIM_PCT', kpc, t)
        ret = (kot - dis) * v('L2.E3.RETUR_PCT', kpc, t)
        REV3[t][c] = dict(vol=VOLC[t][c], kot=kot, dis=dis, kl=kl, ret=ret, neto=kot - dis - kl - ret)

# ================================================================== lapis umum (K-40..K-104)
FASR = [f for f in FAS if ATR[('f', f, 'L1.12.JENIS')] == 'REVOLVER'][0]
def kc(c): return ix(c=c)
st = dict(kas=sa('L1.15.KAS'), ckpn={c: sa('L1.14.CKPN_SALDO', kc(c)) for c in C1}, ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'),
          pin={f: sa('L1.12.PINJAMAN', ix(f=f)) for f in FAS}, imb=sa('L1.9.LIAB_IMBALAN'), prov=sa('L1.12.PROVISI'), pt=sa('L1.13.PAJAK_TANGGUHAN_SALDO'),
          sl=sa('L1.13.SALDO_LABA'), modal=sa('L1.13.MODAL'), oci=sa('L1.13.AKUM_OCI'), lsp=Z, kor=Z, pphy=Z)
def mk_open():
    piut = sum(sa('L1.14.PIUTANG', kc(c)) for c in C1) - sum(st['ckpn'].values())
    pers = (sum(sa('L2.E3.SALDO_BAHAN', ix(m=m)) for m in M3) + sa('L2.E3.SALDO_WIP', ix(p=CPO)) + sa('L2.E3.SALDO_JADI', ix(p=CPO))
            + sum(sa('L2.E3.SALDO_IKUTAN', ix(b=b)) for b in B3) + sum(sa('L2.E4.SALDO_BAHAN', ix(m=m)) for m in M4) + sa('L2.E4.SALDO_HASIL', ix(p=TBS)))
    bio = sum(sa('L2.E4.BIO_BIAYA', ix(h=h)) for h in H)
    mka = piut + pers + bio + sa('L1.12.PREPAID_SALDO')
    mkl = (sa('L1.14.UTANG_BAHAN') + sa('L1.14.UTANG_LAIN') + sa('L1.12.AKRUAL') + sum(sa(x, ix(k=k)) for k in K for x in
           ('L1.9.UTANG_THR', 'L1.9.UTANG_GAJI', 'L1.9.UTANG_BPJS', 'L1.9.UTANG_BONUS')) + st['imb'] + st['pph'] + st['ppn'] + st['prov'])
    return mka, mkl
prev = mk_open()
R = {}
for t in T:
    D = DAYS[t]; I = IINF[t]
    TP = v('L1.13.TARIF_PPN', '', t); PM = v('L1.13.PORSI_PPN_MASUKAN', '', t)
    neto = {c: (REV3[t][c]['neto'] if c in C3 else Z) + (REV4[t][c]['neto'] if c in C4 else Z) for c in C1}
    volc = {c: (REV3[t][c]['vol'] if c in C3 else Z) + (REV4[t][c]['vol'] if c in C4 else Z) for c in C1}
    internal = sum(REV4[t][c]['neto'] * REV4[t][c]['internal'] for c in C4)
    dasar = {c: (REV3[t][c]['neto'] if c in C3 else Z) + ((REV4[t][c]['neto'] * (1 - REV4[t][c]['internal'])) if c in C4 else Z) for c in C1}
    samp = sum(IK[t][b]['pd'] for b in B3)
    pend = sum(neto.values()) + samp - internal
    hpp3 = CO3[t]['hpp'] + CO3[t]['idle'] + CO3[t]['afk'] + sum(IK[t][b]['hpp'] for b in B3)
    hpp4 = HS[t]['hpp'] + CO4[t]['_']['idle'] + sum(BIO[t][h]['kem'] for h in H) + HS[t]['sus_rp']
    hpp = hpp3 + hpp4 - (Z if MUT == 'hpp_tanpa_eliminasi' else internal)
    kirim = sum(volc[c] * v('L1.8.KIRIM_UNIT', kc(c), t) for c in C1)
    komisi = sum(neto[c] * v('L1.8.KOMISI_PCT', kc(c), t) for c in C1)
    promosi = v('L1.8.PROMOSI_DASAR', '', t) * I
    bje = sum(IK[t][b]['bj'] for b in B3)
    PK = {c: v('L1.13.PORSI_KENA_PPN', kc(c), t) for c in C1}
    piut = {c: dasar[c] * (1 + PK[c] * TP) * v('L1.14.DSO', kc(c), t) / D for c in C1}
    ckpn = {c: piut[c] * v('L1.14.CKPN_PCT', kc(c), t) for c in C1}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    bj = kirim + komisi + promosi + SD[t]['JUAL']['tot'] + peny_tuj(t, 'JUAL') + bck + bje
    ga = sum(sum(v(i_, ix(d=d), t) for d in DEPT) * I for i_ in GA_ID)
    bu = ga + SD[t]['UMUM']['tot'] + peny_tuj(t, 'UMUM') + v('L1.9.IMBALAN_KERJA', '', t) + PP[t]['amort']
    laba_lepas = sum(FA[t][a]['laba'] for a in A)
    lain = laba_lepas + v('L1.15.LAIN_LAIN', '', t)
    ebit = pend - hpp - bj - bu + lain
    peny_tot = sum(FA[t][a]['peny'] for a in A) + sum(LS[t][l]['peny'] for l in SEWA)
    bunga = {f: st['pin'][f] * v('L1.12.BUNGA_PCT', ix(f=f), t) / 12 for f in FAS}
    keu = sum(bunga.values()) + sum(LS[t][l]['bunga'] for l in SEWA) - v('L1.15.PDPT_BUNGA', '', t)
    lsp = ebit - keu
    st['lsp'] += lsp; st['kor'] += v('L1.13.KOREKSI', '', t)
    pphy = max(Z, st['lsp'] + st['kor'] - v('L1.13.RUGI_FISKAL_AWAL', '', t)) * v('L1.13.TARIF_PPH', '', t)
    pph = pphy - st['pphy']; st['pphy'] = pphy
    pt = v('L1.13.PAJAK_TANGGUHAN_SALDO', '', t); bpt = st['pt'] - pt
    lb = lsp - pph - bpt
    ppn_k = (sum(dasar[c] * PK[c] for c in C1) + samp) * TP
    beli = sum(B3D[t][m]['brp'] for m in M3) + sum(B4[t][m]['brp'] for m in M4) + sum(BIO[t][h]['beli'] for h in H)
    ovh_tunai = CO3[t]['tunai'] + CO3[t]['energi'] + CO4[t]['_']['tunai']
    dbl = ga + ovh_tunai + kirim + promosi + bje
    capex = sum(FA[t][a]['capex'] for a in A)
    ppn_m = (beli - internal + dbl + capex) * TP * PM
    setor = max(Z, st['ppn']); ppn = st['ppn'] + ppn_k - ppn_m - setor
    pph_s = st['pph'] + pph - v('L1.13.PPH25', '', t) - v('L1.13.BAYAR_PPH29', '', t)
    fm = 1 + TP * PM
    ub = (beli - (Z if MUT == 'utang_bahan_tanpa_eliminasi' else internal)) * fm * v('L1.14.DPO_BAHAN', '', t) / D
    ul = dbl * fm * v('L1.14.DPO_LAIN', '', t) / D
    akr = (ga + ovh_tunai) * v('L1.12.HARI_AKRUAL', '', t) / D
    imb = st['imb'] + v('L1.9.IMBALAN_KERJA', '', t) - v('L1.9.BAYAR_PESANGON', '', t) + v('L1.9.UKUR_ULANG', '', t)
    pers3 = sum(B3D[t][m]['sv'] for m in M3) + CO3[t]['wip'] + CO3[t]['sjr'] + sum(IK[t][b]['sv'] for b in B3)
    pers4 = sum(B4[t][m]['sv'] for m in M4) + HS[t]['sv']
    bio = sum(BIO[t][h]['bio'] for h in H)
    mka = sum(piut.values()) - sum(ckpn.values()) + pers3 + pers4 + bio + PP[t]['akhir']
    mkl = ub + ul + akr + sum(SD[t][k][x] for k in K for x in ('thr_ak', 'ug', 'ub', 'bon_ak')) + imb + pph_s + ppn + st['prov']
    op = lb + peny_tot + bpt - laba_lepas - (mka - prev[0]) + (mkl - prev[1]) - v('L1.9.UKUR_ULANG', '', t)
    inv = sum(FA[t][a]['hasil'] for a in A) - capex
    fin0 = -sum(v('L1.12.ANGSURAN', ix(f=f), t) for f in FAS) + sum(v('L1.12.CAIR', ix(f=f), t) for f in FAS) - sum(LS[t][l]['pokok'] for l in SEWA) \
        + v('L1.13.SETOR_MODAL', '', t) - v('L1.13.DIVIDEN', '', t)
    kpre = st['kas'] + op + inv + fin0
    kmin = v('L1.12.KAS_MIN', '', t); pl_ = v('L1.12.PLAFON', ix(f=FASR), t)
    rv = min(max(kmin - kpre, -st['pin'][FASR]), pl_ - st['pin'][FASR])
    kas = kpre + rv
    pin = {f: st['pin'][f] + v('L1.12.CAIR', ix(f=f), t) - v('L1.12.ANGSURAN', ix(f=f), t) + (rv if f == FASR else Z) for f in FAS}
    sl = st['sl'] + lb - v('L1.13.DIVIDEN', '', t); modal = st['modal'] + v('L1.13.SETOR_MODAL', '', t); oci_ = -v('L1.9.UKUR_ULANG', '', t)
    aset = kas + mka + sum(FA[t][a]['h'] - FA[t][a]['ak'] + FA[t][a]['adp'] for a in A) + sum(LS[t][l]['rou'] for l in SEWA) + pt
    liab = mkl + sum(pin.values()) + sum(LS[t][l]['liab'] for l in SEWA)
    ek = modal + sl + st['oci'] + oci_
    R[t] = {'L1.15.PENDAPATAN': pend, 'L1.15.HPP': hpp, 'L1.15.LABA_KOTOR': pend - hpp, 'L1.15.BEBAN_JUAL': bj, 'L1.15.BEBAN_UMUM': bu,
            'L1.15.LAIN': lain, 'L1.15.EBIT': ebit, 'L1.15.PENY_TOTAL': peny_tot, 'L1.15.EBITDA': ebit + peny_tot, 'L1.15.KEUANGAN': keu,
            'L1.15.LSP': lsp, 'L1.13.PPH_YTD': pphy, 'L1.13.PPH': pph, 'L1.13.PAJAK_TANGGUHAN': bpt, 'L1.15.LABA_BERSIH': lb,
            'L1.13.OCI': oci_, 'L1.15.LABA_KOMPREHENSIF': lb + oci_, 'L1.13.PPN_KELUARAN': ppn_k, 'L1.13.DASAR_BELI_LAIN': dbl,
            'L1.13.PPN_MASUKAN': ppn_m, 'L1.13.SETOR_PPN': setor, 'L1.13.SALDO_PPN': ppn, 'L1.13.UTANG_PPH': pph_s, 'L1.15.MK_ASET': mka,
            'L1.15.MK_LIAB': mkl, 'L1.15.AK_OPERASI': op, 'L1.15.AK_INVESTASI': inv, 'L1.15.AK_PENDANAAN_DASAR': fin0,
            'L1.15.AK_PENDANAAN': fin0 + rv, 'L1.15.ARUS_KAS_BERSIH': op + inv + fin0 + rv, 'L1.15.KAS': kas, 'L1.15.TOTAL_ASET': aset,
            'L1.15.TOTAL_LIAB': liab, 'L1.15.EKUITAS': ek, 'L1.13.SALDO_LABA': sl, 'L1.13.MODAL': modal, 'L1.13.AKUM_OCI': st['oci'] + oci_,
            'L1.13.OCI_UKUR_ULANG': oci_, 'L1.13.OCI_LINDUNG': Z, 'L1.13.PPH_FINAL': Z, 'L1.13.SALDO_PPH_FINAL': Z,
            '_internal': internal, '_samp': samp, '_hpp3': hpp3, '_hpp4': hpp4, '_rv': rv}
    st.update(kas=kas, ckpn=ckpn, ppn=ppn, pph=pph_s, pin=pin, imb=imb, pt=pt, sl=sl, modal=modal, oci=st['oci'] + oci_)
    prev = (mka, mkl)

def kumpul():
    V = {}
    def chk(i, idx, t, x): V[(i, idx, t)] = x
    for t in T:
        for k_, x in R[t].items():
            if not k_.startswith('_'): V[(k_, '', t)] = x
    for t in T:
        chk('L2.E3.VOL_PROD', 'p=CPO', t, E3[t]['prod']); chk('L2.E3.INPUT_UNIT', 'p=CPO', t, E3[t]['input'])
        chk('L2.E3.UPAH_VARIABEL', '', t, E3[t]['upah_var']); chk('L2.E3.UTIL_PENENTU', '', t, E3[t]['up'])
        chk('L2.E3.IDLE', '', t, CO3[t]['idle']); chk('L2.E3.HPP_UNIT', 'p=CPO', t, CO3[t]['hu']); chk('L2.E3.BIAYA_PROD', 'p=CPO', t, CO3[t]['biaya'])
        chk('L2.E3.ENERGI', 'p=CPO', t, CO3[t]['energi']); chk('L2.E3.OVH_PRODUK', 'p=CPO', t, CO3[t]['ovh']); chk('L2.E3.UPAH_PRODUK', 'p=CPO', t, CO3[t]['upah'])
        chk('L2.E3.KREDIT_IKUTAN', 'p=CPO', t, CO3[t]['kredit']); chk('L2.E3.SALDO_WIP', 'p=CPO', t, CO3[t]['wip'])
        for m in M3:
            chk('L2.E3.HARGA_BAHAN', 'm=' + m, t, B3D[t][m]['hg']); chk('L2.E3.BELI_RP', 'm=' + m, t, B3D[t][m]['brp']); chk('L2.E3.SALDO_BAHAN', 'm=' + m, t, B3D[t][m]['sv'])
        for b in B3:
            chk('L2.E3.PDPT_IKUTAN', 'b=' + b, t, IK[t][b]['pd']); chk('L2.E3.SALDO_IKUTAN', 'b=' + b, t, IK[t][b]['sv']); chk('L2.E3.HPP_IKUTAN', 'b=' + b, t, IK[t][b]['hpp'])
        chk('L2.E3.FAKTOR_SERAP', '', t, CO3[t]['fs']); chk('L2.E3.IF_HPP', '', t, R[t]['_hpp3']); chk('L2.E4.IF_HPP', '', t, R[t]['_hpp4'])
        chk('L2.IF.UPAH_VARIABEL', '', t, E3[t]['upah_var'] + CAP[t]['upah_var']); chk('L2.IF.PDPT_INTERNAL', '', t, R[t]['_internal'])
        for m in M3: chk('L2.E3.PAKAI_M', 'm=' + m, t, USE3[t][m])
        for m in M4: chk('L2.E4.PAKAI_M', 'm=' + m, t, B4[t][m]['pk'])
        for b in B3: chk('L2.E3.VOL_IKUTAN', 'b=' + b, t, IK[t][b]['vol'])
        for h in H: chk('L2.E4.POP', 'h=' + h, t, POP[t][h]['pop']); chk('L2.E4.JAM_ORANG_H', 'h=' + h, t, POP[t][h]['jo'])
        chk('L2.E4.UPAH_VARIABEL', '', t, CAP[t]['upah_var']); chk('L2.E4.UTIL_RATA', '', t, CAP[t]['util']); chk('L2.E4.IDLE', '', t, CO4[t]['_']['idle'])
        chk('L2.E4.HPP_KG', 'p=' + TBS, t, HS[t]['avg']); chk('L2.E4.JUAL_P', 'p=' + TBS, t, HS[t]['jual']); chk('L2.E4.SALDO_HASIL', 'p=' + TBS, t, HS[t]['sv'])
        chk('L2.E4.IF_PDPT_INTERNAL', '', t, R[t]['_internal'])
        for s in S4: chk('L2.E4.TARIF_UPAH_EKOR', 's=' + s, t, CAP[t]['tarif'][s]); chk('L2.E4.JAM_KURANG', 's=' + s, t, CAP[t]['kur'][s])
        for h in H:
            kh = 'h=' + h
            chk('L2.E4.EKOR_HARI', kh, t, POP[t][h]['eh']); chk('L2.E4.UMUR', kh, t, POP[t][h]['umur']); chk('L2.E4.HASIL_KG', kh, t, POP[t][h]['kg'])
            chk('L2.E4.AMORT', kh, t, BIO[t][h]['am']); chk('L2.E4.BIO_BIAYA', kh, t, BIO[t][h]['bio']); chk('L2.E4.KEMATIAN_RP', kh, t, BIO[t][h]['kem'])
            chk('L2.E4.UPAH_H', kh, t, CO4[t][h]['upah']); chk('L2.E4.OVH_H', kh, t, CO4[t][h]['ovh']); chk('L2.E4.KAPITAL', kh, t, CO4[t][h]['kap'])
            chk('L2.E4.BIAYA_HASIL', kh, t, BIO[t][h]['hasil_rp'])
        for m in M4: chk('L2.E4.BELI_RP', 'm=' + m, t, B4[t][m]['brp']); chk('L2.E4.SALDO_BAHAN', 'm=' + m, t, B4[t][m]['sv'])
    return V


if __name__ == '__main__':
    M = {}
    for r in rd('/tmp/p09/hasil.csv'):
        M[(r['id'], r['indeks'], r['periode'])] = r['nilai']
    bad = 0; n = 0
    for (i, idx, t), x in kumpul().items():
        n += 1; m_ = M.get((i, idx, t))
        tol = 1 if idx == '' and i.startswith('L1.') else max(0.5, 1e-9 * abs(float(x)))
        if m_ is None or abs(float(m_) - float(x)) > tol:
            bad += 1; print('SELISIH', t, i, idx, float(x), m_)
    print(f'diperiksa {n}, selisih {bad}')

# ================================================================== akun TB laba rugi (bagian O.2), kumulatif sejak Januari
def tb_bulan(t):
    c3, c4 = CO3[t], CO4[t]['_']
    g3 = c3['gerak']; p3 = c3['pool']; p4 = c4['pool']
    I = IINF[t]; eh = CAP[t]['eh_tot']
    g4l = v('L2.E4.POOL_LISTRIK_TARIF', '', t) * eh * I * (1 + SKE(t)); g4s = v('L2.E4.POOL_SANITASI_TARIF', '', t) * eh * I
    return {'PENJUALAN': -(sum(REV3[t][c]['kot'] for c in C3) + sum(REV4[t][c]['kot'] for c in C4)),
            'POTONGAN': sum(REV3[t][c]['dis'] for c in C3), 'KLAIM': sum(REV3[t][c]['kl'] for c in C3),
            'PDPT_SAMPINGAN': -R[t]['_samp'], 'JUAL_KHUSUS': sum(IK[t][b]['bj'] for b in B3),
            'HPP': c3['hpp'] + HS[t]['hpp'], 'HPP_IKUTAN': sum(IK[t][b]['hpp'] for b in B3), 'AFKIR': c3['afk'], 'IDLE': c3['idle'] + c4['idle'],
            'ENERGI': c3['energi'], 'OVH_LISTRIK': p3[G3[3]] + g3[0], 'OVH_AIR': p3[G3[4]] + g3[1], 'OVH_PEML_MESIN': p3[G3[5]] + g3[2],
            'OVH_PEML_BANG': p3[G3[6]], 'OVH_RT_PABRIK': p3[G3[7]], 'OVH_MUTU': p3[G3[8]], 'OVH_ASURANSI_PABRIK': p3[G3[9]],
            'OVH_T_LISTRIK': p4[G4[3]] + g4l, 'OVH_T_PEML_KDG': p4[G4[4]], 'OVH_T_SANITASI': p4[G4[5]] + g4s, 'OVH_T_RT_FARM': p4[G4[6]],
            'OVH_T_LAB_KESEHATAN': p4[G4[7]], 'OVH_T_ASURANSI_TERNAK': p4[G4[8]], 'BEBAN_DEPLESI': sum(BIO[t][h]['kem'] for h in H),
            'SUSUT_PERS': HS[t]['sus_rp'], 'UPAH_HARIAN': SD[t]['LANGSUNG']['uh'], 'GAJI_POKOK': sum(SD[t][k]['gaji'] for k in K)}
if __name__ == '__main__':
    TBM_ = {(r['akun'], r['periode']): float(r['nilai']) for r in rd('/tmp/p09/tb_akhir.csv')}
    kum = {}; salah = 0
    for t in T:
        for a, x in tb_bulan(t).items():
            kum[a] = kum.get(a, Z) + x
            if abs(float(kum[a]) - TBM_[(a, t)]) > 1: salah += 1; print('TB SELISIH', a, t, float(kum[a]), TBM_[(a, t)])
    print('akun TB diperiksa', len(kum), 'x 3 bulan; selisih', salah)
