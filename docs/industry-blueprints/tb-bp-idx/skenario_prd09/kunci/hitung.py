# Hitung tangan KUNCI PRD-09 (penyusun kunci), langsung dari KEBIJAKAN.md PRD-09 dan masukan/ yang sudah ada.
# Tidak membaca registry, mesin, atau berkas tertutup. Presisi penuh (Fraction); pembulatan hanya saat menulis.
# Lapis umum disesuaikan dari skenario_prd01/hitung.py (butir † dibaca ulang); E4 (kebun), E3 (PKS), dan aliran
# antar-engine ditulis baru dari bagian B-E KEBIJAKAN PRD-09.
import csv, math
from fractions import Fraction as F

OUT = '/home/claude/backtest/PRD-09'
MAS = OUT + '/masukan'

# ------------------------------------------------------------------ baca masukan (apa adanya)
def rd(path): return list(csv.DictReader(open(path, encoding='utf-8')))
PER = rd(MAS + '/periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ANG = rd(MAS + '/anggota.csv')
def members(d, lk): return [r['anggota'] for r in ANG if r['dimensi'] == d and r['lingkup'] == lk]
def attr(d, lk, a):
    out = {}
    for r in ANG:
        if r['dimensi'] == d and r['lingkup'] == lk and r['atribut']:
            for kv in r['atribut'].split(';'):
                k, v = kv.split('=', 1)
                if k == a: out[r['anggota']] = v
    return out

ISI = {}
for r in rd(MAS + '/isian.csv'):
    key = (r['id'], r['indeks'])
    ISI.setdefault(key, {})[r['periode']] = r['nilai']
def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())
def raw(id_, idx='', t=None):
    d = ISI.get((id_, idx))
    if d is None: return None
    if t is not None and t in d: return d[t]
    if '*' in d: return d['*']
    return None
def V(id_, idx='', t=None):
    v = raw(id_, idx, t)
    return F(0) if v in (None, '') else F(v)
def TX(id_, idx='', t=None): return raw(id_, idx, t)
SAL = {(r['id'], r['indeks']): F(r['nilai']) for r in rd(MAS + '/saldo_awal.csv')}
def SA(id_, idx=''): return SAL.get((id_, idx), F(0))
TB0 = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}

# ------------------------------------------------------------------ dimensi
C = members('c', 'L1'); C3 = members('c', 'E3'); C4 = members('c', 'E4')
H = members('h', 'E4'); SH = members('s', 'E4'); M4 = members('m', 'E4'); P4 = members('p', 'E4')[0]
G4 = members('g', 'E4')
P3 = members('p', 'E3')[0]; S3 = members('s', 'E3'); M3 = members('m', 'E3'); B = members('b', 'E3')
J = members('j', 'E3'); G3 = members('g', 'E3')
K = members('k', 'L1'); A = members('a', 'L1'); LS_ = members('l', 'L1')[0]; FAS = members('f', 'L1')
DEPT = members('d', 'L1')[0]
BASIS = attr('s', 'E3', 'L2.E3.BASIS_UPAH')
TUJ = attr('a', 'L1', 'L1.11.TUJUAN')
JENIS = attr('f', 'L1', 'L1.12.JENIS')
KI = [f for f in FAS if JENIS[f] == 'BERJANGKA'][0]; RK = [f for f in FAS if JENIS[f] == 'REVOLVER'][0]
TBS_SENDIRI, CPO, PKS_SENDIRI, PIHAK3 = 'TBS kebun sendiri', P3, 'PKS sendiri', 'pabrik kelapa sawit pihak ketiga'
assert set(C) == set(C3) | set(C4)

# ------------------------------------------------------------------ util
def ti(t): return T.index(t)
def nxt_t(i): return T[i + 1] if i < len(T) - 1 else T[i]       # K-03
def mi(ym):
    y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())
def fmt(x, d=2):
    s = f"{float(F(x)):,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')

# ------------------------------------------------------------------ kalender dan indeks (K-05, K-07, K-08)
HK = {t: DAYS[t] - V('L1.1.HARI_LIBUR', '', t) for t in T}
IINF, IUPAH = {}, {}
a_, b_ = F(1), F(1)
for t in T:
    a_ *= 1 + V('L1.1.INFLASI', '', t); b_ *= 1 + V('L1.1.NAIK_UPAH', '', t); IINF[t] = a_; IUPAH[t] = b_
SK = {t: {k: V('L1.17.SKEN_' + k, '', t) for k in ('VOL', 'HARGA', 'BAHAN', 'ENERGI', 'UPAH')} for t in T}
TJAM = {t: V('L1.9.TARIF_JAM_HARIAN', '', t) for t in T}
PB4 = {t: V('L3.PRD09.PORSI_BERSAMA_E4', '', t) for t in T}
PB3 = {t: V('L3.PRD09.PORSI_BERSAMA_E3', '', t) for t in T}

# ================================================================== E3 (PKS): volume, alur massa, jam (K-10, K-20..K-23b)
VJ = {t: {c: V('L3.PRD09.VOL_JUAL_CPO', ix(p=CPO, c=c), t) * (1 + SK[t]['VOL']) for c in C3} for t in T}
JUAL3 = {t: sum(VJ[t].values()) for t in T}
KOEF = {(b, s): V('L3.PRD09.KOEF_IKUTAN_TAHAP', ix(b=b, s=s)) for b in B for s in S3}
TAHAP_IK = {b: [s for s in S3 if KOEF[(b, s)] != 0][0] for b in B}
LOSS = {s: V('L3.PRD09.LOSS_TAHAP', ix(s=s)) for s in S3}
REND = {s: 1 - sum(KOEF[(b, s)] for b in B) - LOSS[s] for s in S3}   # K-21
PR = {}
awal = SA('L2.E3.STOK_JADI_UNIT', ix(p=CPO))
for i, t in enumerate(T):
    target = JUAL3[nxt_t(i)] * V('L3.PRD09.DIO_JADI_L3', ix(p=CPO), t) / DAYS[t]
    hapus = awal * V('L3.PRD09.SUSUT_TANGKI', ix(p=CPO), t)
    prod = max(F(0), JUAL3[t] + target + hapus - awal)
    akhir = awal + prod - JUAL3[t] - hapus
    uin, uout = {}, {}
    x = prod
    for s in reversed(S3):
        uout[s] = x; uin[s] = x / REND[s]; x = uin[s]
    PR[t] = dict(awal=awal, jual=JUAL3[t], target=target, hapus=hapus, prod=prod, akhir=akhir, uin=uin, uout=uout,
                 input=uin[S3[0]])
    awal = akhir

CAP = {}
for t in T:
    avail = {s: HK[t] * V('L3.PRD09.SHIFT_TAHAP', ix(s=s), t) * V('L3.PRD09.JAM_SHIFT_TAHAP', ix(s=s), t)
             * V('L3.PRD09.LINI_TAHAP', ix(s=s), t) * (1 - V('L3.PRD09.HENTI_TAHAP', ix(s=s), t)) for s in S3}
    jm = {s: PR[t]['uin'][s] * V('L3.PRD09.JAM_MESIN_KG', ix(p=CPO, s=s), t) for s in S3}
    jo = {s: PR[t]['uin'][s] * V('L2.E3.JAM_ORANG_UNIT', ix(p=CPO, s=s), t) for s in S3}
    util = {s: (jm[s] / avail[s] if avail[s] else F(0)) for s in S3}
    umax = max(util.values())
    knorm = V('L2.E3.KAP_NORMAL', '', t)
    fs = min(F(1), umax / knorm)
    CAP[t] = dict(avail=avail, jm=jm, jo=jo, util=util, umax=umax, fs=fs, jm_tot=sum(jm.values()), jo_tot=sum(jo.values()),
                  knorm=knorm, penentu=max(S3, key=lambda s: util[s]))

# produk ikutan (K-23a, K-23b, K-15)
IK = {t: {} for t in T}
for b in B:
    su, sv = SA('L2.E3.STOK_IKUTAN_UNIT', ix(b=b)), SA('L2.E3.SALDO_IKUTAN', ix(b=b))
    for i, t in enumerate(T):
        harga = V('L3.PRD09.HARGA_IKUTAN_L3', ix(b=b), t) * (1 + SK[t]['HARGA'])
        pct = V('L3.PRD09.BIAYA_JUAL_IKUTAN', ix(b=b), t)
        nrv = harga * (1 - pct)
        bentuk = PR[t]['uin'][TAHAP_IK[b]] * KOEF[(b, TAHAP_IK[b])]
        tn = nxt_t(i)
        bentuk_n = PR[tn]['uin'][TAHAP_IK[b]] * KOEF[(b, TAHAP_IK[b])]
        masuk = bentuk * nrv
        target = bentuk_n * V('L3.PRD09.DIO_IKUTAN_L3', ix(b=b), t) / DAYS[t]
        ju = max(F(0), su + bentuk - target)
        avg = (sv + masuk) / (su + bentuk) if su + bentuk else F(0)
        hpp = ju * avg; pdpt = ju * harga; olah = pdpt * pct
        IK[t][b] = dict(su=su, sv=sv, harga=harga, pct=pct, nrv=nrv, bentuk=bentuk, bentuk_n=bentuk_n, masuk=masuk,
                        target=target, ju=ju, avg=avg, hpp=hpp, pdpt=pdpt, olah=olah, eu=su + bentuk - ju, ev=sv + masuk - hpp)
        su, sv = su + bentuk - ju, sv + masuk - hpp
KREDIT = {t: sum(IK[t][b]['masuk'] for b in B) for t in T}

# upah harian dan borongan PKS (K-52 butir 1)
UPAH3 = {}
for t in T:
    jam = sum(CAP[t]['jo'][s] for s in S3 if BASIS[s] == 'JAM') * TJAM[t]
    bor = sum(PR[t]['uout'][s] * V('L2.E3.TARIF_BORONG', ix(s=s), t) for s in S3 if BASIS[s] == 'BORONG')
    UPAH3[t] = dict(jam=jam, bor=bor, tot=(jam + bor) * IUPAH[t] * (1 + SK[t]['UPAH']))

# ================================================================== E4 (kebun): populasi, produksi, jam (K-118..K-123b)
HAMP = {h: TX('L3.PRD09.HAMPARAN_BLOK', ix(h=h)) for h in H}
assert all(HAMP[h] in SH for h in H)
PO = {t: {} for t in T}
pop = {h: SA('L2.E4.POP', ix(h=h)) for h in H}
umr = {h: SA('L2.E4.UMUR', ix(h=h)) for h in H}
for t in T:
    D = DAYS[t]
    for h in H:
        ph_ha = V('L3.PRD09.POKOK_HA', ix(h=h), t)
        masuk = V('L3.PRD09.LUAS_TANAM', ix(h=h), t) * ph_ha
        afk = V('L3.PRD09.AFKIR_BIBIT_PCT', ix(h=h), t); mort = V('L3.PRD09.MORT_POKOK', ix(h=h), t)
        hidup = masuk * (1 - afk)
        tersedia = pop[h] + hidup
        mati = masuk * afk + tersedia * mort
        akhir = pop[h] + masuk - mati
        pbulan = V('L2.E4.PORSI_BULAN', ix(h=h), t)
        ph = (pop[h] + (masuk - mati) * pbulan) * D
        ptm = V('L3.PRD09.PORSI_TM', ix(h=h), t)
        php = ph * ptm
        umur = (V('L3.PRD09.UMUR_TANAM', ix(h=h), t) + D * pbulan) if masuk != 0 else umr[h] + D
        jjg = php * V('L3.PRD09.JANJANG_POKOK_HARI', ix(h=h), t) * (1 + SK[t]['VOL'])
        kg = jjg * V('L3.PRD09.BJR', ix(h=h), t)
        jo_ph = (V('L3.PRD09.HK_HA_TAHUN', ix(h=h), t) * V('L3.PRD09.JAM_PER_HK', '', t) / ph_ha / 12 / D) if ph_ha else F(0)
        PO[t][h] = dict(awal=pop[h], masuk=masuk, hidup=hidup, tersedia=tersedia, mati=mati, akhir=akhir, ph=ph, ptm=ptm,
                        php=php, umur0=umr[h], umur=umur, jjg=jjg, kg=kg, jo_ph=jo_ph, jo=ph * jo_ph, pbulan=pbulan, afk=afk,
                        mort=mort, ph_ha=ph_ha)
        pop[h] = akhir; umr[h] = umur

HM = {t: {} for t in T}
UPAH4 = {}
for t in T:
    D = DAYS[t]
    for s in SH:
        hs = [h for h in H if HAMP[h] == s]
        ancak = V('L3.PRD09.JML_ANCAK', ix(s=s), t)
        kap = ancak * V('L3.PRD09.POKOK_ANCAK', ix(s=s), t) * (D - V('L2.E4.HARI_KOSONG', ix(s=s), t))
        ph = sum(PO[t][h]['ph'] for h in hs)
        jjg = sum(PO[t][h]['jjg'] for h in hs)
        butuh = sum(PO[t][h]['jo'] for h in hs)
        orang = ancak * V('L3.PRD09.PEMANEN_ANCAK', ix(s=s), t)
        sedia = orang * V('L2.E4.JAM_ORANG_HARI', ix(s=s), t) * HK[t]
        kurang = max(F(0), butuh - sedia)
        jrata = jjg / ph if ph else F(0)
        tarif = V('L3.PRD09.BORONG_RAWAT', ix(s=s), t) + V('L3.PRD09.PREMI_JANJANG', ix(s=s), t) * jrata
        HM[t][s] = dict(blok=hs, kap=kap, ph=ph, jjg=jjg, butuh=butuh, orang=orang, sedia=sedia, kurang=kurang, jrata=jrata,
                        tarif=tarif)
    ph_tot = sum(HM[t][s]['ph'] for s in SH); kap_tot = sum(HM[t][s]['kap'] for s in SH)
    util = ph_tot / kap_tot if kap_tot else F(0)
    knorm = V('L2.E4.KAP_NORMAL', '', t)
    fs = min(F(1), util / knorm)
    jam = sum(HM[t][s]['kurang'] for s in SH) * TJAM[t]
    bor = sum(HM[t][s]['ph'] * HM[t][s]['tarif'] for s in SH)
    UPAH4[t] = dict(jam=jam, bor=bor, tot=(jam + bor) * IUPAH[t] * (1 + SK[t]['UPAH']), util=util, fs=fs, ph_tot=ph_tot,
                    kap_tot=kap_tot, knorm=knorm, jo_tot=sum(PO[t][h]['jo'] for h in H))

# ================================================================== lapis umum: aset tetap, sewa, prepaid (K-60..K-65)
AS = {}
for a in A:
    AS[a] = dict(tuj=TUJ[a], umur=int(V('L1.11.UMUR', ix(a=a))), sisa=V('L1.11.NILAI_SISA', ix(a=a)),
                 tgl=TX('L1.11.TGL', ix(a=a)), h0=SA('L1.11.HARGA', ix(a=a)), ak0=SA('L1.11.AKUM', ix(a=a)),
                 adp0=SA('L1.11.ADP', ix(a=a)), siap=TX('L1.11.BULAN_SIAP', ix(a=a)), lepas=TX('L1.11.BULAN_LEPAS', ix(a=a)))
    assert AS[a]['h0'] == V('L1.11.HARGA_AWAL', ix(a=a)) and AS[a]['ak0'] == V('L1.11.AKUM_AWAL', ix(a=a))
FA = {t: {} for t in T}
for a in A:
    s_ = AS[a]; harga, akum, adp = s_['h0'], s_['ak0'], s_['adp0']
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=V('L1.11.CAPEX', ix(a=a), t),
                 peny=F(0), lepas_h=F(0), lepas_ak=F(0), laba=F(0), pindah=F(0), hasil=F(0))
        adp += d['capex']
        if s_['siap'] == t:
            d['pindah'] = adp; harga += adp; adp = F(0)
        if s_['lepas'] == t:
            d['hasil'] = V('L1.11.HASIL_JUAL', ix(a=a), t)
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum)
            harga, akum = F(0), F(0)
        else:
            start = s_['tgl'] or s_['siap']
            if harga > 0 and start and mi(t) >= mi(start) and mi(t) < mi(start) + s_['umur']:
                d['peny'] = (harga - s_['sisa']) / s_['umur']; akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=s_['tuj'])
        FA[t][a] = d
# sewa (K-64)
SW_MULAI = TX('L1.12.MULAI_SEWA', ix(l=LS_)); SW_MASA = int(V('L1.12.MASA_SEWA', ix(l=LS_)))
SW_R = V('L1.12.DISKONTO', ix(l=LS_)) / 12
SW_BAYAR = V('L1.12.BAYAR_SEWA', ix(l=LS_), SW_MULAI)
SW_TUJ = attr('l', 'L1', 'L1.12.TUJUAN_SEWA')[LS_]
PV = SW_BAYAR * (1 - (1 + SW_R) ** (-SW_MASA)) / SW_R * (1 + SW_R)
LSW = {}
liab, rou = SA('L1.12.LIAB_SEWA', ix(l=LS_)), SA('L1.12.ROU', ix(l=LS_))
for t in T:
    d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0))
    if mi(SW_MULAI) <= mi(t) < mi(SW_MULAI) + SW_MASA:
        if t == SW_MULAI:
            d['tambah'] = PV; liab += PV; rou += PV
        else:
            d['bunga'] = liab * SW_R; liab += d['bunga']
        d['bayar'] = V('L1.12.BAYAR_SEWA', ix(l=LS_), t); liab -= d['bayar']
        d['peny'] = PV / SW_MASA; rou -= d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
    LSW[t] = d
# biaya dibayar di muka (K-65)
PP = {}
pre = SA('L1.12.PREPAID_SALDO'); pre0 = pre; MM = int(V('L1.12.MASA_MANFAAT'))
sisa_open = pre0
for i, t in enumerate(T):
    am_open = min(sisa_open, pre0 / MM)
    sisa_open -= am_open
    am = am_open
    for t2 in T:
        v = V('L1.12.PREPAID_BAYAR', '', t2)
        if v and mi(t2) <= mi(t) < mi(t2) + MM: am += v / MM
    bayar = V('L1.12.PREPAID_BAYAR', '', t)
    PP[t] = dict(awal=pre, bayar=bayar, amort=am, akhir=pre + bayar - am)
    pre = PP[t]['akhir']
PENY_PABRIK = {t: sum(FA[t][a]['peny'] for a in A if TUJ[a] == 'PABRIK') + (LSW[t]['peny'] if SW_TUJ == 'PABRIK' else 0) for t in T}

# ================================================================== SDM (K-50..K-58)
def per_val(id_, idx=''):   # nilai per bulan dari baris yang diisi untuk bulan tertentu saja
    d = ISI.get((id_, idx), {})
    return {t: (F(d[t]) if t in d else (F(d['*']) if '*' in d else F(0))) for t in T}
SD = {t: {} for t in T}
thr_b = {k: SA('L1.9.UTANG_THR', ix(k=k)) for k in K}; bon_b = {k: SA('L1.9.UTANG_BONUS', ix(k=k)) for k in K}
B_THR = int(V('L1.9.BULAN_THR')); B_BON = int(V('L1.9.BULAN_BONUS'))
for t in T:
    nmon = int(t[-2:])
    for k in K:
        hc = V('L1.9.HC_DASAR', ix(k=k), t) + V('L1.9.HC_KHUSUS', ix(k=k), t)
        dasar = (V('L1.9.GAJI_POKOK', ix(k=k), t) + V('L1.9.TUNJANGAN', ix(k=k), t)) * IUPAH[t] * (1 + SK[t]['UPAH'])
        gaji = hc * dasar * (1 + V('L1.9.LEMBUR_PCT', ix(k=k), t))
        upah = (UPAH3[t]['tot'] + UPAH4[t]['tot']) if k == 'LANGSUNG' else F(0)
        thr = hc * dasar * V('L1.9.FAKTOR_THR', ix(k=k), t) / 12
        bon = hc * dasar * V('L1.9.FAKTOR_BONUS', ix(k=k), t) / 12
        def cap(bid):
            bt = V(bid, '', t); return min(dasar, bt) if bt else dasar
        kes = hc * cap('L1.9.BATAS_KES') * V('L1.9.TARIF_KES', '', t)
        jht = hc * cap('L1.9.BATAS_JHT') * V('L1.9.TARIF_JHT', '', t)
        jkk = hc * cap('L1.9.BATAS_JKK') * V('L1.9.TARIF_JKK', '', t)
        jkm = hc * cap('L1.9.BATAS_JKM') * V('L1.9.TARIF_JKM', '', t)
        jp = hc * cap('L1.9.BATAS_JP') * V('L1.9.TARIF_JP', '', t)
        bpjs = kes + jht + jkk + jkm + jp
        thr_aw = thr_b[k]; thr_bayar = thr_aw + thr if nmon == B_THR else F(0); thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]; bon_bayar = bon_aw + bon if nmon == B_BON else F(0); bon_b[k] = bon_aw + bon - bon_bayar
        tot = gaji + upah + thr + bon + bpjs
        ug = (gaji + upah) * V('L1.9.HARI_BAYAR_GAJI', '', t) / DAYS[t]
        ub = bpjs * V('L1.9.HARI_BAYAR_BPJS', '', t) / DAYS[t]
        SD[t][k] = dict(hc=hc, dasar=dasar, gaji=gaji, upah=upah, thr=thr, bon=bon, kes=kes, jht=jht, jkk=jkk, jkm=jkm, jp=jp,
                        bpjs=bpjs, tot=tot, ug=ug, ub=ub, thr_aw=thr_aw, thr_bayar=thr_bayar, thr_ak=thr_b[k], bon_ak=bon_b[k],
                        bon_bayar=bon_bayar)

# ================================================================== E4: bahan, pool, biaya blok, aset biologis, TBS (K-124..K-137)
def pakai4(t, h, m):
    ph = PO[t][h]['ph']
    per = V('L3.PRD09.DOSIS_TAHUN', ix(h=h, m=m), t) / 12 / DAYS[t]
    return ph * per * (1 + V('L2.E4.SELISIH_PAKAI', ix(m=m), t))
USE4 = {t: {(h, m): pakai4(t, h, m) for h in H for m in M4} for t in T}
HARGA4_ID = {'pupuk': 'L3.PRD09.HARGA_PUPUK', 'herbisida dan pestisida': 'L3.PRD09.HARGA_HERBISIDA'}
BH4 = {t: {} for t in T}
for m in M4:
    sq, sv = SA('L2.E4.STOK_UNIT', ix(m=m)), SA('L2.E4.SALDO_BAHAN', ix(m=m))
    for i, t in enumerate(T):
        use = sum(USE4[t][(h, m)] for h in H); use_n = sum(USE4[nxt_t(i)][(h, m)] for h in H)
        harga = V(HARGA4_ID[m], '', t) * (1 + SK[t]['BAHAN'])
        target = use_n * V('L3.PRD09.DIO_BAHAN_KEBUN', ix(m=m), t) / DAYS[t]
        beli = max(F(0), use + target - sq); beli_rp = beli * harga
        avg = (sv + beli_rp) / (sq + beli) if sq + beli else F(0)
        BH4[t][m] = dict(sq=sq, sv=sv, use=use, use_n=use_n, harga=harga, target=target, beli=beli, beli_rp=beli_rp, avg=avg,
                         use_rp=use * avg, eq=sq + beli - use, ev=sv + beli_rp - use * avg)
        sq, sv = BH4[t][m]['eq'], BH4[t][m]['ev']
BIBIT = {t: {h: PO[t][h]['masuk'] * V('L3.PRD09.HARGA_BIBIT', ix(h=h), t) for h in H} for t in T}

POOL4_ID = {'listrik dan air emplasemen': 'L2.E4.POOL_LISTRIK_DASAR', 'pemeliharaan jalan dan jembatan': 'L2.E4.POOL_PEML_KDG_DASAR',
            'pengendalian hama dan sanitasi': 'L2.E4.POOL_SANITASI_DASAR', 'rumah tangga dan keamanan kebun': 'L2.E4.POOL_RT_FARM_DASAR',
            'riset agronomi dan analisa daun': 'L2.E4.POOL_LAB_KESEHATAN_DASAR', 'asuransi tanaman': 'L2.E4.POOL_ASURANSI_TERNAK_DASAR'}
assert G4[3:] == list(POOL4_ID)
E4 = {}
bio = {h: SA('L2.E4.BIO_BIAYA', ix(h=h)) for h in H}
tq, tv = SA('L2.E4.STOK_KG', ix(p=P4)), SA('L2.E4.SALDO_HASIL', ix(p=P4))
for t in T:
    D = DAYS[t]; I = IINF[t]; u4 = UPAH4[t]
    pool = {G4[0]: SD[t]['TIDAK_LANGSUNG']['tot'] * PB4[t], G4[1]: SD[t]['STAF_PABRIK']['tot'] * PB4[t],
            G4[2]: PENY_PABRIK[t] * PB4[t]}
    for g, id_ in POOL4_ID.items():
        pool[g] = V(id_, '', t) * I * ((1 + SK[t]['ENERGI']) if g == 'listrik dan air emplasemen' else 1)
    gerak = {'listrik dan air emplasemen': V('L2.E4.POOL_LISTRIK_TARIF', '', t) * u4['ph_tot'] * I * (1 + SK[t]['ENERGI']),
             'pengendalian hama dan sanitasi': V('L2.E4.POOL_SANITASI_TARIF', '', t) * u4['ph_tot'] * I}
    gerak_tot = sum(gerak.values())
    luas = {h: V('L3.PRD09.LUAS_BLOK', ix(h=h), t) for h in H}
    joh = {h: PO[t][h]['jo'] for h in H}; phh = {h: PO[t][h]['ph'] for h in H}; kgh = {h: PO[t][h]['kg'] for h in H}
    basis = {G4[0]: joh, G4[1]: joh, G4[2]: luas, G4[3]: phh, G4[4]: luas, G4[5]: phh, G4[6]: joh, G4[7]: kgh, G4[8]: phh}
    var = {g: pool[g] * V('L2.E4.POOL_VAR_PCT', ix(g=g), t) for g in G4}
    tet = {g: pool[g] - var[g] for g in G4}
    serap = {g: tet[g] * u4['fs'] for g in G4}
    idle = sum(tet[g] - serap[g] for g in G4)
    alok = {h: {} for h in H}
    for g in G4:
        sb = sum(basis[g].values())
        if sb == 0:
            idle += var[g] + serap[g]
            for h in H: alok[h][g] = F(0)
        else:
            for h in H: alok[h][g] = (var[g] + serap[g]) * basis[g][h] / sb
    ovh_gerak = {h: (gerak_tot * phh[h] / u4['ph_tot'] if u4['ph_tot'] else F(0)) for h in H}
    Ltot = SD[t]['LANGSUNG']['tot'] * PB4[t]
    upah = {h: Ltot * joh[h] / u4['jo_tot'] for h in H}
    blk = {}
    for h in H:
        bahan_m = {m: USE4[t][(h, m)] * BH4[t][m]['avg'] for m in M4}
        bahan = sum(bahan_m.values())
        ovh = sum(alok[h].values()) + ovh_gerak[h]
        biaya = bahan + upah[h] + ovh
        pk = V('L3.PRD09.PORSI_KAPITAL_BLOK', ix(h=h), t)
        kapital = biaya * pk; langsung = biaya * (1 - pk)
        po = PO[t][h]
        tersedia = bio[h] + BIBIT[t][h] + kapital
        dn = po['awal'] + po['masuk']
        bpp = tersedia / dn if dn else F(0)
        mati_rp = po['mati'] * bpp
        uek = V('L3.PRD09.UMUR_EKONOMIS', ix(h=h), t)
        sisa = max(F(D), uek - po['umur'] + D)
        pam = po['ptm'] * D / sisa if sisa else F(0)
        amort = (tersedia - mati_rp) * pam
        bio1 = tersedia - mati_rp - amort
        baur = V('L3.PRD09.BAURAN_TBS', ix(h=h, p=P4), t)
        jadi = po['kg'] * baur * (1 - V('L2.E4.SUSUT_PROSES', ix(p=P4), t))
        masuk_rp = (langsung + amort) * baur
        blk[h] = dict(bahan_m=bahan_m, bahan=bahan, upah=upah[h], ovh=ovh, ovh_alok=sum(alok[h].values()), ovh_gerak=ovh_gerak[h],
                      alok=alok[h], biaya=biaya, pk=pk, kapital=kapital, langsung=langsung, bio0=bio[h], bibit=BIBIT[t][h],
                      tersedia=tersedia, bpp=bpp, mati_rp=mati_rp, uek=uek, sisa=sisa, pam=pam, amort=amort, bio1=bio1,
                      jadi=jadi, masuk_rp=masuk_rp, luas=luas[h])
        bio[h] = bio1
    jadi = sum(blk[h]['jadi'] for h in H); masuk_rp = sum(blk[h]['masuk_rp'] for h in H)
    target = jadi * V('L3.PRD09.DIO_TBS_KEBUN', ix(p=P4), t) / D
    susut = tq * V('L2.E4.SUSUT_PCT', ix(p=P4), t)
    jual = max(F(0), tq + jadi - target - susut)
    tq1 = tq + jadi - jual - susut
    hppkg = (tv + masuk_rp) / (tq + jadi) if tq + jadi else F(0)
    hpp_tbs = jual * hppkg; susut_rp = susut * hppkg
    tv1 = tv + masuk_rp - hpp_tbs - susut_rp
    # kanal (K-110..K-113)
    kan = {}
    for c in C4:
        porsi = V('L3.PRD09.PORSI_KANAL_TBS', ix(p=P4, c=c), t)
        vol = jual * porsi
        if c == PKS_SENDIRI:
            hd = hppkg / (1 + SK[t]['HARGA']) if (1 + SK[t]['HARGA']) else F(0)
            pint = F(1)
        else:
            hd = V('L3.PRD09.HARGA_TBS_LUAR', ix(p=P4), t); pint = F(0)
        hj = hd * (1 + SK[t]['HARGA'])
        kot = vol * hj
        pot = kot * V('L2.E4.DISKON_PCT', ix(p=P4, c=c), t); kl = kot * V('L2.E4.KLAIM_PCT', ix(p=P4, c=c), t)
        ret = (kot - pot) * V('L2.E4.RETUR_PCT', ix(p=P4, c=c), t)
        neto = kot - pot - kl - ret
        kan[c] = dict(porsi=porsi, vol=vol, hd=hd, hj=hj, kot=kot, pot=pot, kl=kl, ret=ret, neto=neto, pint=pint,
                      dasar=neto * (1 - pint))
    mati_tot = sum(blk[h]['mati_rp'] for h in H)
    if_hpp = hpp_tbs + idle + mati_tot + susut_rp
    E4[t] = dict(pool=pool, gerak=gerak, gerak_tot=gerak_tot, basis=basis, var=var, tet=tet, serap=serap, idle=idle, blk=blk,
                 Ltot=Ltot, jadi=jadi, masuk_rp=masuk_rp, tq0=tq, tv0=tv, target=target, susut=susut, jual=jual, tq1=tq1,
                 hppkg=hppkg, hpp_tbs=hpp_tbs, susut_rp=susut_rp, tv1=tv1, kan=kan, mati_tot=mati_tot, if_hpp=if_hpp,
                 beli_rp=sum(BH4[t][m]['beli_rp'] for m in M4), bibit=sum(BIBIT[t].values()),
                 pers=sum(BH4[t][m]['ev'] for m in M4) + tv1, bio=sum(bio.values()),
                 tunai=sum(pool[g] for g in POOL4_ID) + gerak_tot,
                 internal=sum(kan[c]['neto'] * kan[c]['pint'] for c in C4))
    tq, tv = tq1, tv1

# ================================================================== E3: bahan, energi, pool, biaya produksi (K-24..K-37)
def harga3(t, m):
    ref = V('L2.E3.REFAKSI_PCT', ix(m=m), t)
    sb = SK[t]['BAHAN']
    if m == TBS_SENDIRI:
        sh = SK[t]['HARGA']
        tp = E4[t]['hppkg'] / (1 + sh) if (1 + sh) else F(0)       # harga transfer K-111
        lok = tp * (1 + sh) * (1 - ref) / (1 + sb) if (1 + sb) else F(0)
    elif m == 'TBS plasma':
        lok = V('L3.PRD09.HARGA_TBS_PLASMA', '', t) * (1 - V('L3.PRD09.POTONGAN_PLASMA', '', t))
    elif m == 'TBS pihak ketiga':
        lok = V('L3.PRD09.HARGA_TBS_PIHAK3', '', t) * (1 - V('L3.PRD09.POTONGAN_PIHAK3', '', t))
    elif m == 'jasa angkut TBS':
        lok = V('L3.PRD09.HARGA_ANGKUT', '', t)
    else:
        lok = V('L3.PRD09.HARGA_KIMIA_PKS', '', t)
    usd = V('L2.E3.HARGA_USD', ix(m=m), t) * V('L1.1.KURS', '', t)
    return ((lok + usd) / (1 - ref) * (1 + sb) if (1 - ref) else F(0)), lok
def pakai3(t, m):
    return PR[t]['input'] * V('L3.PRD09.PORSI_BAHAN_MASUK', ix(p=CPO, m=m), t) * (1 + V('L2.E3.SELISIH_PAKAI', ix(m=m), t))
USE3 = {t: {m: pakai3(t, m) for m in M3} for t in T}
BH3 = {t: {} for t in T}
for m in M3:
    sq, sv = SA('L2.E3.STOK_UNIT', ix(m=m)), SA('L2.E3.SALDO_BAHAN', ix(m=m))
    for i, t in enumerate(T):
        use = USE3[t][m]; use_n = USE3[nxt_t(i)][m]
        target = use_n * V('L3.PRD09.DIO_BAHAN_PKS', ix(m=m), t) / DAYS[t]
        beli = max(F(0), use + target - sq)
        h, lok = harga3(t, m)
        beli_rp = beli * h
        avg = (sv + beli_rp) / (sq + beli) if sq + beli else F(0)
        BH3[t][m] = dict(sq=sq, sv=sv, use=use, use_n=use_n, target=target, beli=beli, h=h, lok=lok, beli_rp=beli_rp, avg=avg,
                         use_rp=use * avg, eq=sq + beli - use, ev=sv + beli_rp - use * avg)
        sq, sv = BH3[t][m]['eq'], BH3[t][m]['ev']

POOL3_ID = {'listrik PKS': 'L2.E3.POOL_LISTRIK_DASAR', 'air dan utilitas': 'L2.E3.POOL_AIR_DASAR',
            'pemeliharaan mesin': 'L2.E3.POOL_PEML_MESIN_DASAR', 'pemeliharaan bangunan': 'L2.E3.POOL_PEML_BANG_DASAR',
            'rumah tangga PKS': 'L2.E3.POOL_RT_PABRIK_DASAR', 'mutu dan laboratorium': 'L2.E3.POOL_MUTU_DASAR',
            'asuransi PKS': 'L2.E3.POOL_ASURANSI_PABRIK_DASAR'}
TARIF3_ID = {'listrik PKS': 'L2.E3.POOL_LISTRIK_TARIF', 'air dan utilitas': 'L2.E3.POOL_AIR_TARIF',
             'pemeliharaan mesin': 'L2.E3.POOL_PEML_MESIN_TARIF'}
assert G3[3:] == list(POOL3_ID)
E3 = {}
wip, fgv = SA('L2.E3.SALDO_WIP', ix(p=CPO)), SA('L2.E3.SALDO_JADI', ix(p=CPO))
for t in T:
    D = DAYS[t]; I = IINF[t]; cap = CAP[t]; se = SK[t]['ENERGI']
    en = {}
    for s in S3:
        for j in J:
            q = V('L3.PRD09.ENERGI_KG', ix(p=CPO, s=s, j=j), t)
            if q: en[(s, j)] = PR[t]['uin'][s] * q * V('L3.PRD09.HARGA_ENERGI_L3', ix(j=j), t) * I * (1 + se)
    energi = sum(en.values())
    pool = {G3[0]: SD[t]['TIDAK_LANGSUNG']['tot'] * PB3[t], G3[1]: SD[t]['STAF_PABRIK']['tot'] * PB3[t],
            G3[2]: PENY_PABRIK[t] * PB3[t]}
    for g, id_ in POOL3_ID.items():
        pool[g] = V(id_, '', t) * I * ((1 + se) if g == 'listrik PKS' else 1)
    gerak = {g: V(id_, '', t) * cap['jm_tot'] * I * ((1 + se) if g == 'listrik PKS' else 1) for g, id_ in TARIF3_ID.items()}
    gerak_tot = sum(gerak.values())
    ovh_gerak = gerak_tot if cap['jm_tot'] else F(0)
    basis_tot = {G3[0]: cap['jo_tot'], G3[1]: cap['jo_tot'], G3[2]: cap['jm_tot'], G3[3]: cap['jm_tot'], G3[4]: cap['jm_tot'],
                 G3[5]: cap['jm_tot'], G3[6]: V('L2.E3.LUAS_PRODUK', ix(p=CPO), t), G3[7]: cap['jo_tot'],
                 G3[8]: PR[t]['prod'], G3[9]: cap['jm_tot']}
    var = {g: pool[g] * V('L2.E3.POOL_VAR_PCT', ix(g=g), t) for g in G3}
    tet = {g: pool[g] - var[g] for g in G3}
    serap = {g: tet[g] * cap['fs'] for g in G3}
    idle = sum(tet[g] - serap[g] for g in G3)
    alok = {}
    for g in G3:
        if basis_tot[g] == 0: idle += var[g] + serap[g]; alok[g] = F(0)
        else: alok[g] = var[g] + serap[g]          # satu produk: seluruhnya ke CPO
    ovh_alok = sum(alok.values())
    ovh = ovh_alok + ovh_gerak
    upah = SD[t]['LANGSUNG']['tot'] * PB3[t]          # K-33, satu produk
    bahan = sum(BH3[t][m]['use_rp'] for m in M3)
    biaya = bahan + upah + energi + ovh - KREDIT[t]
    wip1 = biaya * V('L2.E3.HARI_WIP', ix(p=CPO), t) / D
    sel = biaya + wip - wip1
    r_ = PR[t]
    cpp = (fgv + sel) / (r_['awal'] + r_['prod']) if r_['awal'] + r_['prod'] else F(0)
    hpp = r_['jual'] * cpp; afk = r_['hapus'] * cpp
    fg1 = fgv + sel - hpp - afk
    hpp_ik = sum(IK[t][b]['hpp'] for b in B)
    if_hpp = hpp + idle + afk + hpp_ik
    # kanal CPO (K-10..K-14)
    kan = {}
    for c in C3:
        hj = V('L3.PRD09.HARGA_CPO', ix(p=CPO, c=c), t) * (1 + SK[t]['HARGA'])
        kot = VJ[t][c] * hj
        pot = kot * V('L3.PRD09.POTONGAN_FFA', ix(p=CPO, c=c), t)
        kl = kot * V('L2.E3.KLAIM_PCT', ix(p=CPO, c=c), t)
        ret = (kot - pot) * V('L2.E3.RETUR_PCT', ix(p=CPO, c=c), t)
        neto = kot - pot - kl - ret
        pint = V('L2.E3.PORSI_INTERNAL', ix(p=CPO, c=c), t)
        kan[c] = dict(vol=VJ[t][c], hj=hj, kot=kot, pot=pot, kl=kl, ret=ret, neto=neto, pint=pint, dasar=neto * (1 - pint))
    E3[t] = dict(en=en, energi=energi, pool=pool, gerak=gerak, gerak_tot=gerak_tot, ovh_gerak=ovh_gerak, basis_tot=basis_tot,
                 var=var, tet=tet, serap=serap, idle=idle, alok=alok, ovh_alok=ovh_alok, ovh=ovh, upah=upah, bahan=bahan,
                 kredit=KREDIT[t], biaya=biaya, wip0=wip, wip1=wip1, sel=sel, fg0=fgv, cpp=cpp, hpp=hpp, afk=afk, fg1=fg1,
                 hpp_ik=hpp_ik, if_hpp=if_hpp, kan=kan, beli_rp=sum(BH3[t][m]['beli_rp'] for m in M3),
                 pd_ik=sum(IK[t][b]['pdpt'] for b in B), olah_ik=sum(IK[t][b]['olah'] for b in B),
                 tunai=sum(pool[g] for g in POOL3_ID) + gerak_tot + energi,
                 pers=sum(BH3[t][m]['ev'] for m in M3) + wip1 + fg1 + sum(IK[t][b]['ev'] for b in B),
                 internal=sum(kan[c]['neto'] * kan[c]['pint'] for c in C3))
    wip, fgv = wip1, fg1

# ================================================================== lapis umum: penjualan, beban, pajak, modal kerja, kas
GA_ID = ['L1.10.SEWA_KANTOR_DASAR', 'L1.10.UTIL_KANTOR_DASAR', 'L1.10.KOMUNIKASI_DASAR', 'L1.10.ATK_DASAR', 'L1.10.PERJALANAN_DASAR',
         'L1.10.PROFESIONAL_DASAR', 'L1.10.IZIN_DASAR', 'L1.10.ASURANSI_DASAR', 'L1.10.TI_DASAR', 'L1.10.PEML_KANTOR_DASAR',
         'L1.10.REPRESENTASI_DASAR', 'L1.10.SUMBANGAN_DASAR', 'L1.10.BANK_DASAR', 'L1.10.LAIN_UMUM_DASAR']
TPPN = V('L1.13.TARIF_PPN'); PMASUK = V('L1.13.PORSI_PPN_MASUKAN'); TPPH = V('L1.13.TARIF_PPH')
def mv(id_, idx, t):   # nilai bulanan: baris per bulan atau '*'
    d = ISI.get((id_, idx), {})
    return F(d[t]) if t in d else (F(d['*']) if '*' in d and d['*'] != '' else F(0))
def thr_open(): return sum(SA('L1.9.UTANG_THR', ix(k=k)) for k in K)
O = dict(kas=SA('L1.15.KAS'), piut={c: SA('L1.14.PIUTANG', ix(c=c)) for c in C}, ckpn={c: SA('L1.14.CKPN_SALDO', ix(c=c)) for c in C},
         prepaid=SA('L1.12.PREPAID_SALDO'), akrual=SA('L1.12.AKRUAL'), ub=SA('L1.14.UTANG_BAHAN'), ul=SA('L1.14.UTANG_LAIN'),
         gaji={k: SA('L1.9.UTANG_GAJI', ix(k=k)) for k in K}, bpjs={k: SA('L1.9.UTANG_BPJS', ix(k=k)) for k in K},
         thr={k: SA('L1.9.UTANG_THR', ix(k=k)) for k in K}, bonus={k: SA('L1.9.UTANG_BONUS', ix(k=k)) for k in K},
         imb=SA('L1.9.LIAB_IMBALAN'), ppn=SA('L1.13.SALDO_PPN'), pph=SA('L1.13.UTANG_PPH'), modal=SA('L1.13.MODAL'),
         sl=SA('L1.13.SALDO_LABA'), oci=SA('L1.13.AKUM_OCI'), ki=SA('L1.12.PINJAMAN', ix(f=KI)), rk=SA('L1.12.PINJAMAN', ix(f=RK)),
         provisi=SA('L1.12.PROVISI'))
O['pers3'] = (sum(SA('L2.E3.SALDO_BAHAN', ix(m=m)) for m in M3) + SA('L2.E3.SALDO_WIP', ix(p=CPO)) + SA('L2.E3.SALDO_JADI', ix(p=CPO))
              + sum(SA('L2.E3.SALDO_IKUTAN', ix(b=b)) for b in B))
O['pers4'] = sum(SA('L2.E4.SALDO_BAHAN', ix(m=m)) for m in M4) + SA('L2.E4.SALDO_HASIL', ix(p=P4))
O['bio'] = sum(SA('L2.E4.BIO_BIAYA', ix(h=h)) for h in H)
O['mka'] = sum(O['piut'].values()) - sum(O['ckpn'].values()) + O['pers3'] + O['pers4'] + O['bio'] + O['prepaid']
O['mkl'] = (O['ub'] + O['ul'] + O['akrual'] + sum(O['thr'].values()) + sum(O['gaji'].values()) + sum(O['bpjs'].values())
            + sum(O['bonus'].values()) + O['imb'] + O['pph'] + O['ppn'] + O['provisi'])
O['fa'] = sum(AS[a]['h0'] - AS[a]['ak0'] + AS[a]['adp0'] for a in A)
O['aset'] = O['kas'] + O['mka'] + O['fa'] + SA('L1.12.ROU', ix(l=LS_))
O['liab'] = O['mkl'] + O['ki'] + O['rk'] + SA('L1.12.LIAB_SEWA', ix(l=LS_))
O['ek'] = O['modal'] + O['sl'] + O['oci']

R = {}
st = dict(kas=O['kas'], piut=dict(O['piut']), ckpn=dict(O['ckpn']), akr=O['akrual'], ub=O['ub'], ul=O['ul'], imb=O['imb'],
          ppn=O['ppn'], pph=O['pph'], ki=O['ki'], rk=O['rk'], sl=O['sl'], ug=dict(O['gaji']), ubp=dict(O['bpjs']),
          lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0), mka=O['mka'], mkl=O['mkl'])
KAS_MIN = V('L1.12.KAS_MIN'); PLAFON = V('L1.12.PLAFON', ix(f=RK))
for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]; e3 = E3[t]; e4 = E4[t]
    # pendapatan per kanal lapis umum (K-140, K-142)
    neto_c = {c: (e3['kan'][c]['neto'] if c in C3 else 0) + (e4['kan'][c]['neto'] if c in C4 else 0) for c in C}
    dasar_c = {c: (e3['kan'][c]['dasar'] if c in C3 else 0) + (e4['kan'][c]['dasar'] if c in C4 else 0) for c in C}
    vol_c = {c: (e3['kan'][c]['vol'] if c in C3 else 0) + (e4['kan'][c]['vol'] if c in C4 else 0) for c in C}
    internal = e3['internal'] + e4['internal']
    pd_ik = e3['pd_ik']
    pend = sum(neto_c.values()) + pd_ik - internal
    hpp = e3['if_hpp'] + e4['if_hpp'] - internal
    # beban penjualan (K-40..K-44, K-90)
    kirim = sum(vol_c[c] * mv('L1.8.KIRIM_UNIT', ix(c=c), t) for c in C)
    komisi = sum(neto_c[c] * mv('L1.8.KOMISI_PCT', ix(c=c), t) for c in C)
    promosi = mv('L1.8.PROMOSI_DASAR', '', t) * I
    listing = sum(mv('L1.8.LISTING', ix(c=c), t) for c in C)
    olah_ik = e3['olah_ik']
    piut = {c: dasar_c[c] * (1 + mv('L1.13.PORSI_KENA_PPN', ix(c=c), t) * TPPN) * mv('L1.14.DSO', ix(c=c), t) / D for c in C}
    ckpn = {c: piut[c] * mv('L1.14.CKPN_PCT', ix(c=c), t) for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = sum(FA[t][a]['peny'] for a in A if TUJ[a] == 'JUAL') + (LSW[t]['peny'] if SW_TUJ == 'JUAL' else 0)
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + olah_ik
    # beban umum (K-45)
    ga = {g: mv(g, ix(d=DEPT), t) * I for g in GA_ID}
    ga_tot = sum(ga.values())
    peny_umum = sum(FA[t][a]['peny'] for a in A if TUJ[a] == 'UMUM') + (LSW[t]['peny'] if SW_TUJ == 'UMUM' else 0)
    imbal = mv('L1.9.IMBALAN_KERJA', '', t)
    alok_bersama = mv('L1.18.BIAYA_BERSAMA', '', t) * mv('L1.18.PORSI_ENTITAS', '', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + imbal + PP[t]['amort'] + alok_bersama
    # lain-lain dan keuangan
    laba_lepas = sum(FA[t][a]['laba'] for a in A)
    lain_in = mv('L1.15.LAIN_LAIN', '', t)
    prov = mv('L1.12.PROVISI_BEBAN', '', t)
    lain = laba_lepas + lain_in - prov
    ebit = pend - hpp - bj - bu + lain
    peny_tot = sum(FA[t][a]['peny'] for a in A) + LSW[t]['peny']
    bunga_ki = st['ki'] * mv('L1.12.BUNGA_PCT', ix(f=KI), t) / 12
    bunga_rk = st['rk'] * mv('L1.12.BUNGA_PCT', ix(f=RK), t) / 12
    pdpt_bunga = mv('L1.15.PDPT_BUNGA', '', t)
    keu = bunga_ki + bunga_rk + LSW[t]['bunga'] - pdpt_bunga
    lsp = ebit - keu
    # PPh (K-83..K-87)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += mv('L1.13.KOREKSI', '', t)
    pkp = st['lsp_ytd'] + st['kor_ytd'] - V('L1.13.RUGI_FISKAL_AWAL')
    pph_ytd = max(F(0), pkp) * TPPH
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    lb = lsp - pph
    pph25 = mv('L1.13.PPH25', '', t); pph29 = mv('L1.13.BAYAR_PPH29', '', t)
    # PPN (K-80..K-82)
    ppn_k = (sum(dasar_c[c] * mv('L1.13.PORSI_KENA_PPN', ix(c=c), t) for c in C) + pd_ik) * TPPN
    beli_bersih = e3['beli_rp'] + e4['beli_rp'] + e4['bibit'] - internal
    tunai_eng = e3['tunai'] + e4['tunai']
    dasar_lain = ga_tot + tunai_eng + kirim + promosi + listing + olah_ik
    capex = sum(FA[t][a]['capex'] for a in A)
    ppn_m = (beli_bersih + dasar_lain + capex) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph_akhir = st['pph'] + pph - pph25 - pph29
    # modal kerja (K-90..K-96)
    ub = beli_bersih * (1 + TPPN * PMASUK) * mv('L1.14.DPO_BAHAN', '', t) / D
    ul = dasar_lain * (1 + TPPN * PMASUK) * mv('L1.14.DPO_LAIN', '', t) / D
    akr = (ga_tot + tunai_eng) * mv('L1.12.HARI_AKRUAL', '', t) / D
    pesangon = mv('L1.9.BAYAR_PESANGON', '', t)
    imb = st['imb'] + imbal - pesangon + mv('L1.9.UKUR_ULANG', '', t)
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    pers = e3['pers'] + e4['pers']
    mka = sum(piut.values()) - sum(ckpn.values()) + pers + e4['bio'] + PP[t]['akhir']
    mkl = ub + ul + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + O['provisi']
    # arus kas (K-103)
    op = lb + peny_tot - laba_lepas - (mka - st['mka']) + (mkl - st['mkl'])
    hasil = sum(FA[t][a]['hasil'] for a in A)
    inv = hasil - capex
    angs = mv('L1.12.ANGSURAN', ix(f=KI), t); cair = mv('L1.12.CAIR', ix(f=KI), t)
    div = mv('L1.13.DIVIDEN', '', t); setmod = mv('L1.13.SETOR_MODAL', '', t)
    fin0 = cair - angs - LSW[t]['pokok'] + setmod - div
    kas_pre = st['kas'] + op + inv + fin0
    if kas_pre < KAS_MIN: rv = min(KAS_MIN - kas_pre, PLAFON - st['rk'])
    else: rv = -min(kas_pre - KAS_MIN, st['rk'])
    fin = fin0 + rv; kas = kas_pre + rv
    # kas metode langsung (pemeriksaan terpisah)
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['upah'] - (SD[t][k]['ug'] - st['ug'][k]) + SD[t][k]['bpjs'] - (SD[t][k]['ub'] - st['ubp'][k])
                  + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    masuk = (sum(dasar_c[c] * (1 + mv('L1.13.PORSI_KENA_PPN', ix(c=c), t) * TPPN) for c in C) - (sum(piut.values()) - sum(st['piut'].values()))
             + pd_ik * (1 + TPPN) + hasil + pdpt_bunga + lain_in + max(F(0), rv) + cair + setmod)
    keluar = (beli_bersih * (1 + TPPN * PMASUK) - (ub - st['ub']) + dasar_lain * (1 + TPPN * PMASUK) - (ul - st['ul']) - (akr - st['akr'])
              + komisi + sdm_kas + pesangon + PP[t]['bayar'] + capex * (1 + TPPN * PMASUK) + LSW[t]['bayar'] + bunga_ki + bunga_rk
              + angs + setor + pph25 + pph29 + div + max(F(0), -rv) + alok_bersama)
    kas_langsung = st['kas'] + masuk - keluar
    # neraca (K-102)
    fa_h = sum(FA[t][a]['h'] for a in A); fa_ak = sum(FA[t][a]['ak'] for a in A); adp = sum(FA[t][a]['adp'] for a in A)
    ki = st['ki'] + cair - angs; rk = st['rk'] + rv
    sl = st['sl'] + lb - div
    aset = kas + mka + (fa_h - fa_ak) + adp + LSW[t]['rou']
    liab = mkl + ki + rk + LSW[t]['liab']
    ek = O['modal'] + sl + O['oci']
    R[t] = dict(neto_c=neto_c, dasar_c=dasar_c, vol_c=vol_c, internal=internal, pd_ik=pd_ik, pend=pend, hpp=hpp, kirim=kirim,
                komisi=komisi, promosi=promosi, listing=listing, olah_ik=olah_ik, piut=piut, ckpn=ckpn, ckpn0=sum(st['ckpn'].values()),
                bck=bck, peny_jual=peny_jual, bj=bj, ga=ga, ga_tot=ga_tot, peny_umum=peny_umum, imbal=imbal, bu=bu,
                laba_lepas=laba_lepas, lain_in=lain_in, lain=lain, ebit=ebit, peny_tot=peny_tot, ebitda=ebit + peny_tot,
                bunga_ki=bunga_ki, bunga_rk=bunga_rk, pdpt_bunga=pdpt_bunga, keu=keu, lsp=lsp, pkp=pkp, pph_ytd=pph_ytd, pph=pph,
                lb=lb, pph25=pph25, ppn_k=ppn_k, beli_bersih=beli_bersih, tunai_eng=tunai_eng, dasar_lain=dasar_lain, capex=capex,
                ppn_m=ppn_m, setor=setor, ppn_awal=st['ppn'], ppn_akhir=ppn_akhir, pph_awal=st['pph'], pph_akhir=pph_akhir,
                ub=ub, ul=ul, akr=akr, imb=imb, imb0=st['imb'], pesangon=pesangon, thr=thr, bon=bon, ug=ug, ubp=ubp, pers=pers,
                mka=mka, mkl=mkl, mka0=st['mka'], mkl0=st['mkl'], op=op, hasil=hasil, inv=inv, angs=angs, div=div, fin0=fin0,
                kas_pre=kas_pre, rv=rv, fin=fin, kas0=st['kas'], kas=kas, kas_langsung=kas_langsung, fa_h=fa_h, fa_ak=fa_ak,
                adp=adp, ki0=st['ki'], rk0=st['rk'], ki=ki, rk=rk, sl0=st['sl'], sl=sl, aset=aset, liab=liab, ek=ek,
                rou=LSW[t]['rou'], liab_sewa=LSW[t]['liab'], prepaid=PP[t]['akhir'], sdm_kas=sdm_kas)
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, ki=ki, rk=rk, sl=sl,
              ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K}, mka=mka, mkl=mkl)

# ------------------------------------------------------------------ pemeriksaan sendiri
def periksa():
    out = []
    out.append(('awal', 'tb_awal berjumlah', sum(TB0.values())))
    out.append(('awal', 'aset awal - liab awal - ekuitas awal', O['aset'] - O['liab'] - O['ek']))
    for t in T:
        x = R[t]; e3 = E3[t]; e4 = E4[t]
        out.append((t, 'aset - liab - ekuitas', x['aset'] - x['liab'] - x['ek']))
        out.append((t, 'kas tidak langsung - kas langsung', x['kas'] - x['kas_langsung']))
        out.append((t, 'kas awal + arus kas bersih - kas akhir', x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']))
        for s in S3:
            ik = sum(PR[t]['uin'][s] * KOEF[(b, s)] for b in B)
            out.append((t, f'massa {s}', PR[t]['uin'][s] - PR[t]['uout'][s] - ik - PR[t]['uin'][s] * LOSS[s]))
        out.append((t, 'kredit ikutan - nilai masuk ikutan', e3['kredit'] - sum(IK[t][b]['masuk'] for b in B)))
        out.append((t, 'pool PKS dasar - (alokasi + menganggur)', sum(e3['pool'].values()) - e3['ovh_alok'] - e3['idle']))
        out.append((t, 'pool kebun dasar - (alokasi + menganggur)',
                    sum(e4['pool'].values()) - sum(e4['blk'][h]['ovh_alok'] for h in H) - e4['idle']))
        out.append((t, 'gerak kebun - alokasi gerak', e4['gerak_tot'] - sum(e4['blk'][h]['ovh_gerak'] for h in H)))
        out.append((t, 'SDM LANGSUNG - (upah CPO + upah blok)', SD[t]['LANGSUNG']['tot'] - e3['upah'] - sum(e4['blk'][h]['upah'] for h in H)))
        out.append((t, 'porsi bersama - 1', PB3[t] + PB4[t] - 1))
        out.append((t, 'mutasi TBS kg', e4['tq0'] + e4['jadi'] - e4['jual'] - e4['susut'] - e4['tq1']))
        out.append((t, 'mutasi TBS Rp', e4['tv0'] + e4['masuk_rp'] - e4['hpp_tbs'] - e4['susut_rp'] - e4['tv1']))
        for h in H:
            b_ = e4['blk'][h]
            out.append((t, f'mutasi aset biologis {h}', b_['bio0'] + b_['bibit'] + b_['kapital'] - b_['mati_rp'] - b_['amort'] - b_['bio1']))
            po = PO[t][h]
            out.append((t, f'mutasi pokok {h}', po['awal'] + po['masuk'] - po['mati'] - po['akhir']))
        out.append((t, 'barang jadi CPO kg', PR[t]['awal'] + PR[t]['prod'] - PR[t]['jual'] - PR[t]['hapus'] - PR[t]['akhir']))
    return out

# memo transfer (tidak harus nol persis: porsi kanal 34 digit)
def cek_transfer(t):
    e4 = E4[t]
    kg = e4['kan'][PKS_SENDIRI]['vol'] - BH3[t][TBS_SENDIRI]['beli']
    rp = e4['internal'] - BH3[t][TBS_SENDIRI]['beli_rp']
    return kg, rp

if __name__ == '__main__':
    for t in T:
        x = R[t]; e3 = E3[t]; e4 = E4[t]
        print('==', t, 'prod', float(PR[t]['prod']), 'input', float(PR[t]['input']), 'umax', float(CAP[t]['umax']), CAP[t]['penentu'], 'fs', float(CAP[t]['fs']))
        print('  kebun util', float(UPAH4[t]['util']), 'hppkg', float(e4['hppkg']), 'jual TBS', float(e4['jual']),
              'transfer cek kg/rp', [float(v) for v in cek_transfer(t)])
        print('  upah3', rnd(UPAH3[t]['tot']), 'upah4', rnd(UPAH4[t]['tot']), 'kurang', {s: round(float(HM[t][s]['kurang']), 2) for s in SH},
              'tarif', {s: round(float(HM[t][s]['tarif']), 4) for s in SH})
        print('  cpp', round(float(e3['cpp']), 4), 'biaya', rnd(e3['biaya']), 'idle3', rnd(e3['idle']), 'idle4', rnd(e4['idle']))
        print('  pend', rnd(x['pend']), 'hpp', rnd(x['hpp']), 'bj', rnd(x['bj']), 'bu', rnd(x['bu']), 'ebit', rnd(x['ebit']), 'lb', rnd(x['lb']))
        print('  kas', rnd(x['kas']), 'op', rnd(x['op']), 'rv', rnd(x['rv']), 'rk', rnd(x['rk']), 'ppn', rnd(x['ppn_akhir']), 'pph', rnd(x['pph_akhir']))
    bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
    print('periksa: selisih tidak nol =', bad)
