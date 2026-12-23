# Hitung tangan KUNCI PRD-10 (penyusun kunci), langsung dari KEBIJAKAN.md PRD-10 dan masukan/ yang sudah ada.
# Tidak membaca registry, mesin, atau berkas tertutup. Presisi penuh (Fraction); pembulatan hanya saat menulis.
# Lapis umum disesuaikan dari pola skenario_prd01/hitung.py (dibaca ulang per butir, termasuk butir bertanda †);
# engine pabrik (E3), engine kebun (E4), dan aliran antar-engine ditulis baru dari KEBIJAKAN PRD-10.
import csv, math
from fractions import Fraction as F

OUT = '/home/claude/backtest/PRD-10'
MAS = OUT + '/masukan'

# ------------------------------------------------------------------ pembaca masukan
def _rd(f): return list(csv.DictReader(open(MAS + '/' + f, encoding='utf-8')))
PER = _rd('periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
_IS = {}
for r in _rd('isian.csv'):
    _IS.setdefault((r['id'], r['indeks']), {})[r['periode']] = r['nilai']
USED = set()
def num(s):
    try: return F(s)
    except (ValueError, ZeroDivisionError): return s
def V(id_, idx='', t=None, default=0):
    """Nilai isian; periode spesifik mengalahkan '*'. Kosong = default (K-04)."""
    d = _IS.get((id_, idx))
    if d is None: return default
    USED.add((id_, idx))
    if t is not None and t in d: return num(d[t])
    if '*' in d: return num(d['*'])
    return default
def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())
SA = {}
for r in _rd('saldo_awal.csv'): SA[(r['id'], r['indeks'])] = F(r['nilai'])
def S0(id_, idx=''): return SA.get((id_, idx), F(0))
TB0 = {r['akun']: F(r['nilai']) for r in _rd('tb_awal.csv')}
ANG = _rd('anggota.csv')
def members(d, ling): return [r['anggota'] for r in ANG if r['dimensi'] == d and r['lingkup'] == ling]
def attr(d, ling, a):
    out = {}
    for r in ANG:
        if r['dimensi'] == d and r['lingkup'] == ling:
            kv = dict(x.split('=', 1) for x in r['atribut'].split(';') if x)
            out[r['anggota']] = kv
    return out

# ------------------------------------------------------------------ dimensi (bagian P)
C_L1 = members('c', 'L1')
P3, C3, S3, M3, B3, J3, G3 = (members(d, 'E3') for d in 'pcsmbjg')
H4, S4, M4, P4, C4, G4 = (members(d, 'E4') for d in 'hsmpcg')
K = members('k', 'L1')
A = members('a', 'L1')
FAS = members('f', 'L1')
SEWA = members('l', 'L1')[0]
DEPT = members('d', 'L1')[0]
BASIS = {s: kv.get('L2.E3.BASIS_UPAH', '') for s, kv in attr('s', 'E3', '').items()}
TUJ_A = {a: kv['L1.11.TUJUAN'] for a, kv in attr('a', 'L1', '').items()}
TUJ_L = attr('l', 'L1', '')[SEWA]['L1.12.TUJUAN_SEWA']
INTERNAL_C = 'pabrik pengolahan sendiri'   # K-113: porsi internal 1 (rumus lapis khusus)
OWN = {'karet kebun sendiri': 'karet kering kebun', 'tebu kebun sendiri': 'tebu tebang kebun',
       'biji kakao basah kebun sendiri': 'biji kakao basah kebun'}   # K-25, K-142

def ti(t): return T.index(t)
def nxt_t(i): return T[i + 1] if i < len(T) - 1 else T[i]   # K-03
def prv(i): return T[i - 1] if i > 0 else None
def mi(ym):
    y, m = str(ym).split('-'); return int(y) * 12 + int(m) - 1
def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())

# ------------------------------------------------------------------ kalender dan indeks (K-05, K-07, K-08)
HK = {t: DAYS[t] - V('L1.1.HARI_LIBUR', '', t) for t in T}
IINF, IUPAH = {}, {}
a_, b_ = F(1), F(1)
for t in T:
    a_ *= 1 + V('L1.1.INFLASI', '', t); b_ *= 1 + V('L1.1.NAIK_UPAH', '', t)
    IINF[t], IUPAH[t] = a_, b_
SK = {k: {t: V('L1.17.' + k, '', t) for t in T} for k in ('SKEN_VOL', 'SKEN_HARGA', 'SKEN_BAHAN', 'SKEN_ENERGI', 'SKEN_UPAH')}
assert all(v == 0 for d in SK.values() for v in d.values())   # skenario dasar; faktor tetap ditulis di rumus
TARIF_JAM = V('L1.9.TARIF_JAM_HARIAN')
PB4, PB3 = V('L3.PRD10.PORSI_BERSAMA_E4'), V('L3.PRD10.PORSI_BERSAMA_E3')   # K-141

# =================================================================== E4 KEBUN: kuantitas (K-118 .. K-123a)
HAMP = {h: V('L3.PRD10.HAMPARAN_BLOK', ix(h=h)) for h in H4}
KEP = {h: V('L3.PRD10.KEPADATAN', ix(h=h)) for h in H4}
Q4 = {t: {} for t in T}
for h in H4:
    pop0 = S0('L2.E4.POP', ix(h=h)); umur0 = S0('L2.E4.UMUR', ix(h=h)); bobot0 = S0('L2.E4.BOBOT', ix(h=h))
    for i, t in enumerate(T):
        D = DAYS[t]
        masuk = V('L3.PRD10.LUAS_TANAM', ix(h=h), t) * KEP[h]                      # K-118a
        mort = V('L3.PRD10.MORT_POPULASI', ix(h=h), t)
        avail = pop0 + masuk                                                         # K-119
        mati = avail * mort
        hidup = avail * (1 - mort)
        tebang = hidup * V('L3.PRD10.PORSI_TEBANG', ix(h=h), t)
        akhir = pop0 + masuk - mati - tebang
        pb = V('L2.E4.PORSI_BULAN', ix(h=h), t)
        eh = (pop0 + (masuk - mati - tebang) * pb) * D                               # K-120
        prod_pct = V('L3.PRD10.PORSI_PRODUKTIF_BLOK', ix(h=h), t)
        ehp = eh * prod_pct
        adg = V('L3.PRD10.PERTUMBUHAN_TEBU', ix(h=h), t)
        if masuk != 0:                                                               # K-121
            umur = V('L3.PRD10.UMUR_TANAM', ix(h=h), t) + D * pb
            bobot = 0 + adg * D * pb
        else:
            umur = umur0 + D
            bobot = bobot0 + adg * D
        panen_kg = tebang * bobot
        hasil = ehp * V('L3.PRD10.TARGET_HASIL', ix(h=h), t) * V('L3.PRD10.BERAT_PER_HASIL', ix(h=h), t)   # K-122
        jo_unit = (V('L3.PRD10.HK_HA_TAHUN', ix(h=h), t) * V('L3.PRD10.JAM_PER_HK', '', t) / KEP[h] / 12 / D) if KEP[h] else F(0)
        Q4[t][h] = dict(pop0=pop0, masuk=masuk, mort=mort, avail=avail, mati=mati, hidup=hidup, tebang=tebang, akhir=akhir,
                        pb=pb, eh=eh, prod_pct=prod_pct, ehp=ehp, adg=adg, umur0=umur0, umur=umur, bobot0=bobot0, bobot=bobot,
                        panen_kg=panen_kg, hasil=hasil, keluaran=hasil + panen_kg, jo_unit=jo_unit, jo=eh * jo_unit,
                        luas=V('L3.PRD10.LUAS_BLOK', ix(h=h), t))
        pop0, umur0, bobot0 = akhir, umur, bobot

HQ = {t: {} for t in T}
for t in T:
    D = DAYS[t]
    for s in S4:
        hs = [h for h in H4 if HAMP[h] == s]
        kap = V('L3.PRD10.JML_PLOT', ix(s=s)) * V('L3.PRD10.POPULASI_PLOT', ix(s=s)) * (D - V('L2.E4.HARI_KOSONG', ix(s=s), t))   # K-123
        eh = sum(Q4[t][h]['eh'] for h in hs)
        jo_need = sum(Q4[t][h]['jo'] for h in hs)
        pekerja = V('L3.PRD10.JML_PLOT', ix(s=s)) * V('L3.PRD10.PEKERJA_PLOT', ix(s=s))
        jo_avail = pekerja * V('L2.E4.JAM_ORANG_HARI', ix(s=s)) * HK[t]
        kurang = max(F(0), jo_need - jo_avail)
        kel = sum(Q4[t][h]['keluaran'] for h in hs)
        hasil_rata = kel / eh if eh else F(0)
        tarif = V('L3.PRD10.BORONG_RAWAT', ix(s=s), t) + V('L3.PRD10.PREMI_KG', ix(s=s), t) * hasil_rata
        HQ[t][s] = dict(hs=hs, kap=kap, eh=eh, jo_need=jo_need, pekerja=pekerja, jo_avail=jo_avail, kurang=kurang,
                        kel=kel, hasil_rata=hasil_rata, tarif=tarif)
    eh_all = sum(HQ[t][s]['eh'] for s in S4); kap_all = sum(HQ[t][s]['kap'] for s in S4)
    util = eh_all / kap_all
    kapn = V('L2.E4.KAP_NORMAL', '', t)
    fs4 = min(F(1), util / kapn)
    kurang_tot = sum(HQ[t][s]['kurang'] for s in S4)
    borong = sum(HQ[t][s]['eh'] * HQ[t][s]['tarif'] for s in S4)
    upah4 = (kurang_tot * TARIF_JAM + borong) * IUPAH[t] * (1 + SK['SKEN_UPAH'][t])    # K-133, K-52 bagian 3
    HQ[t]['_'] = dict(eh_all=eh_all, kap_all=kap_all, util=util, kapn=kapn, fs=fs4, kurang_tot=kurang_tot, borong=borong,
                      upah=upah4, jo_tot=sum(Q4[t][h]['jo'] for h in H4), kel_tot=sum(Q4[t][h]['keluaran'] for h in H4),
                      luas_tot=sum(Q4[t][h]['luas'] for h in H4))

# =================================================================== E3 PABRIK: kuantitas (K-10, K-20 .. K-23b)
VOL3 = {(p, c): {t: V('L3.PRD10.VOL_JUAL_OLAHAN', ix(p=p, c=c), t) * (1 + SK['SKEN_VOL'][t]) for t in T} for p in P3 for c in C3}
ROUTE = {p: [s for s in S3 if V('L2.E3.TIDAK_LEWAT', ix(p=p, s=s)) != 'YA'] for p in P3}
def rend(p, s):
    v = V('L3.PRD10.REND_TAHAP', ix(p=p, s=s))
    return v if v != 0 else F(1)
JUAL3 = {p: {t: sum(VOL3[(p, c)][t] for c in C3) for t in T} for p in P3}
PR = {t: {} for t in T}
for p in P3:
    awal = S0('L2.E3.STOK_JADI_UNIT', ix(p=p))
    for i, t in enumerate(T):
        jual = JUAL3[p][t]; nx = JUAL3[p][nxt_t(i)]
        target = nx * V('L3.PRD10.DIO_JADI_L3', ix(p=p), t) / DAYS[t]
        hapus = awal * V('L3.PRD10.SUSUT_GUDANG', ix(p=p), t)
        prod = max(F(0), jual + target + hapus - awal)
        akhir = awal + prod - jual - hapus
        uin, uout = {s: F(0) for s in S3}, {s: F(0) for s in S3}
        x = prod
        for s in reversed(ROUTE[p]):
            uout[s] = x; uin[s] = x / rend(p, s); x = uin[s]
        ik = {}
        for b in B3:
            ik[b] = {s: uin[s] * V('L3.PRD10.KOEF_IKUTAN_TAHAP', ix(p=p, b=b, s=s), t) for s in S3}
        PR[t][p] = dict(awal=awal, jual=jual, nx=nx, target=target, hapus=hapus, prod=prod, akhir=akhir, uin=uin, uout=uout,
                        input=uin[ROUTE[p][0]], ik=ik, ik_b={b: sum(ik[b].values()) for b in B3})
        awal = akhir

CAP = {t: {} for t in T}
for t in T:
    hk = HK[t]
    avail = {s: hk * V('L3.PRD10.SHIFT_TAHAP', ix(s=s)) * V('L3.PRD10.JAM_SHIFT_TAHAP', ix(s=s)) * V('L3.PRD10.LINI_TAHAP', ix(s=s))
             * (1 - V('L3.PRD10.HENTI_TAHAP', ix(s=s))) for s in S3}
    JMu = {(p, s): V('L3.PRD10.JAM_MESIN_KG', ix(p=p, s=s)) for p in P3 for s in S3}
    JOu = {(p, s): V('L2.E3.JAM_ORANG_UNIT', ix(p=p, s=s)) for p in P3 for s in S3}
    jm_ps = {(p, s): PR[t][p]['uin'][s] * JMu[(p, s)] for p in P3 for s in S3}
    jo_ps = {(p, s): PR[t][p]['uin'][s] * JOu[(p, s)] for p in P3 for s in S3}
    jm_s = {s: sum(jm_ps[(p, s)] for p in P3) for s in S3}
    jo_s = {s: sum(jo_ps[(p, s)] for p in P3) for s in S3}
    util = {s: (jm_s[s] / avail[s]) if avail[s] else F(0) for s in S3}
    umax = max(util.values())
    penentu = max(S3, key=lambda s: util[s])
    kapn = V('L2.E3.KAP_NORMAL', '', t)
    fs = min(F(1), umax / kapn)
    jm_p = {p: sum(jm_ps[(p, s)] for s in S3) for p in P3}
    jo_p = {p: sum(jo_ps[(p, s)] for s in S3) for p in P3}
    harian3 = sum(jo_s[s] for s in S3 if BASIS[s] == 'JAM') * TARIF_JAM * IUPAH[t] * (1 + SK['SKEN_UPAH'][t])   # K-33
    CAP[t] = dict(hk=hk, avail=avail, jm_s=jm_s, jo_s=jo_s, util=util, umax=umax, penentu=penentu, kapn=kapn, fs=fs,
                  jm_p=jm_p, jo_p=jo_p, jm_tot=sum(jm_p.values()), jo_tot=sum(jo_p.values()), harian=harian3)

# produk ikutan (K-23a, K-23b, K-15)
IK = {t: {} for t in T}
for b in B3:
    su, sv = S0('L2.E3.STOK_IKUTAN_UNIT', ix(b=b)), S0('L2.E3.SALDO_IKUTAN', ix(b=b))
    for i, t in enumerate(T):
        harga = V('L3.PRD10.HARGA_IKUTAN_L3', ix(b=b), t) * (1 + SK['SKEN_HARGA'][t])
        pct = V('L3.PRD10.BIAYA_JUAL_IKUTAN', ix(b=b), t)
        nrv = harga * (1 - pct)
        per_p = {p: PR[t][p]['ik_b'][b] for p in P3}
        bentuk = sum(per_p.values())
        bentuk_n = sum(PR[nxt_t(i)][p]['ik_b'][b] for p in P3)
        masuk = bentuk * nrv
        target = bentuk_n * V('L3.PRD10.DIO_IKUTAN_L3', ix(b=b), t) / DAYS[t]
        ju = max(F(0), su + bentuk - target)
        avg = (sv + masuk) / (su + bentuk) if (su + bentuk) else F(0)
        hpp = ju * avg
        pdpt = ju * harga
        olah = pdpt * pct
        IK[t][b] = dict(su=su, sv=sv, harga=harga, pct=pct, nrv=nrv, per_p=per_p, bentuk=bentuk, bentuk_n=bentuk_n, masuk=masuk,
                        target=target, ju=ju, avg=avg, hpp=hpp, pdpt=pdpt, olah=olah, eu=su + bentuk - ju, ev=sv + masuk - hpp)
        su, sv = IK[t][b]['eu'], IK[t][b]['ev']
KREDIT = {t: {p: sum(PR[t][p]['ik_b'][b] * IK[t][b]['nrv'] for b in B3) for p in P3} for t in T}

# pemakaian bahan pabrik, kuantitas (K-24)
PENOLONG, KEMASAN = 'bahan penolong olah', 'kemasan dan karung'
def pakai3(t, p, m):
    r = PR[t][p]
    if m == PENOLONG: q = r['prod'] * V('L3.PRD10.PENOLONG_KG', ix(p=p), t)
    elif m == KEMASAN: q = r['prod'] * V('L3.PRD10.KEMASAN_KG', ix(p=p), t)
    else: q = r['input'] * V('L3.PRD10.PORSI_BAHAN_MASUK', ix(p=p, m=m), t)
    return q * (1 + V('L2.E3.SELISIH_PAKAI', ix(m=m), t))
USE3 = {t: {(p, m): pakai3(t, p, m) for p in P3 for m in M3} for t in T}

# =================================================================== LAPIS UMUM: SDM (K-50 .. K-58)
HC = {k: V('L1.9.HC_DASAR', ix(k=k)) + V('L1.9.HC_KHUSUS', ix(k=k)) for k in K}
SD = {t: {} for t in T}
thr_b = {k: S0('L1.9.UTANG_THR', ix(k=k)) for k in K}; bon_b = {k: S0('L1.9.UTANG_BONUS', ix(k=k)) for k in K}
for i, t in enumerate(T):
    nmon = int(t[-2:]); D = DAYS[t]
    for k in K:
        dasar = (V('L1.9.GAJI_POKOK', ix(k=k), t) + V('L1.9.TUNJANGAN', ix(k=k), t)) * IUPAH[t] * (1 + SK['SKEN_UPAH'][t])
        gaji = HC[k] * dasar * (1 + V('L1.9.LEMBUR_PCT', ix(k=k), t))
        h3 = CAP[t]['harian'] if k == 'LANGSUNG' else F(0)
        h4 = HQ[t]['_']['upah'] if k == 'LANGSUNG' else F(0)
        upah_hb = h3 + h4                                    # K-52 (biaya shift pabrik nol)
        thr = HC[k] * dasar * V('L1.9.FAKTOR_THR', ix(k=k), t) / 12
        bon = HC[k] * dasar * V('L1.9.FAKTOR_BONUS', ix(k=k), t) / 12
        def prog(tar, bat):
            bt = V(bat, '', t)
            base = min(dasar, bt) if bt else dasar
            return HC[k] * base * V(tar, '', t)
        kes = prog('L1.9.TARIF_KES', 'L1.9.BATAS_KES'); jht = prog('L1.9.TARIF_JHT', 'L1.9.BATAS_JHT')
        jkk = prog('L1.9.TARIF_JKK', 'L1.9.BATAS_JKK'); jkm = prog('L1.9.TARIF_JKM', 'L1.9.BATAS_JKM')
        jp = prog('L1.9.TARIF_JP', 'L1.9.BATAS_JP')
        bpjs = kes + jht + jkk + jkm + jp
        thr_aw = thr_b[k]; thr_bayar = thr_aw + thr if nmon == V('L1.9.BULAN_THR', '', t) else F(0)
        thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]; bon_bayar = bon_aw + bon if nmon == V('L1.9.BULAN_BONUS', '', t) else F(0)
        bon_b[k] = bon_aw + bon - bon_bayar
        tot = gaji + upah_hb + thr + bon + bpjs
        ug = (gaji + upah_hb) * V('L1.9.HARI_BAYAR_GAJI', '', t) / D
        ub = bpjs * V('L1.9.HARI_BAYAR_BPJS', '', t) / D
        SD[t][k] = dict(dasar=dasar, gaji=gaji, h3=h3, h4=h4, upah_hb=upah_hb, thr=thr, bon=bon, kes=kes, jht=jht, jkk=jkk,
                        jkm=jkm, jp=jp, bpjs=bpjs, tot=tot, ug=ug, ub=ub, thr_aw=thr_aw, thr_bayar=thr_bayar, thr_ak=thr_b[k],
                        bon_ak=bon_b[k], bon_bayar=bon_bayar)

# =================================================================== LAPIS UMUM: aset tetap, sewa, prepaid (K-60 .. K-65)
FA = {t: {} for t in T}
for a in A:
    umur = V('L1.11.UMUR', ix(a=a)); sisa = V('L1.11.NILAI_SISA', ix(a=a)); tgl = V('L1.11.TGL', ix(a=a), default=None)
    siap = V('L1.11.BULAN_SIAP', ix(a=a), default=None); lepas = V('L1.11.BULAN_LEPAS', ix(a=a), default=None)
    harga, akum, adp = S0('L1.11.HARGA', ix(a=a)), S0('L1.11.AKUM', ix(a=a)), S0('L1.11.ADP', ix(a=a))
    assert harga == V('L1.11.HARGA_AWAL', ix(a=a)) and akum == V('L1.11.AKUM_AWAL', ix(a=a)), a
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=V('L1.11.CAPEX', ix(a=a), t) if (('L1.11.CAPEX', ix(a=a)) in _IS and t in _IS[('L1.11.CAPEX', ix(a=a))]) else F(0),
                 peny=F(0), lepas_h=F(0), lepas_ak=F(0), hasil=F(0), laba=F(0), pindah=F(0))
        if ('L1.11.HASIL_JUAL', ix(a=a)) in _IS and t in _IS[('L1.11.HASIL_JUAL', ix(a=a))]:
            d['hasil'] = V('L1.11.HASIL_JUAL', ix(a=a), t)
        adp += d['capex']
        if siap is not None and str(siap) == t:
            d['pindah'] = adp; harga += adp; adp = F(0)
        if lepas is not None and str(lepas) == t:                       # K-63
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum)
            harga, akum = F(0), F(0)
        else:                                                            # K-62
            start = tgl if tgl is not None else siap
            if harga > 0 and start is not None and mi(t) >= mi(start) and mi(t) < mi(start) + umur:
                d['peny'] = (harga - sisa) / umur
                akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=TUJ_A[a])
        FA[t][a] = d
LS = {}
liab, rou = S0('L1.12.LIAB_SEWA', ix(l=SEWA)), S0('L1.12.ROU', ix(l=SEWA))
mulai = str(V('L1.12.MULAI_SEWA', ix(l=SEWA))); masa = V('L1.12.MASA_SEWA', ix(l=SEWA)); r_ = V('L1.12.DISKONTO', ix(l=SEWA)) / 12
for t in T:
    d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0), pv=F(0))
    if mi(t) >= mi(mulai) and mi(t) < mi(mulai) + masa:
        bayar = V('L1.12.BAYAR_SEWA', ix(l=SEWA), t)
        pv = bayar * (1 - (1 + r_) ** (-int(masa))) / r_ * (1 + r_)
        d['pv'] = pv
        if t == mulai:
            d['tambah'] = pv; liab += pv; rou += pv
        else:
            d['bunga'] = liab * r_; liab += d['bunga']
        d['bayar'] = bayar; liab -= bayar
        d['peny'] = pv / masa; rou -= d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
    LS[t] = d
PP = {}
pre = S0('L1.12.PREPAID_SALDO'); pre0 = pre; masa_m = V('L1.12.MASA_MANFAAT'); sisa_pre0 = pre0
for i, t in enumerate(T):
    sisa_masa = V('L1.12.SISA_MASA_AWAL', '', t)
    cic0 = min(pre0 / (sisa_masa if sisa_masa else masa_m), sisa_pre0)
    sisa_pre0 -= cic0
    amort = cic0
    for tb, v in _IS.get(('L1.12.PREPAID_BAYAR', ''), {}).items():
        if mi(t) >= mi(tb) and mi(t) < mi(tb) + masa_m:
            amort += F(v) / masa_m
    bayar = V('L1.12.PREPAID_BAYAR', '', t) if t in _IS.get(('L1.12.PREPAID_BAYAR', ''), {}) else F(0)
    PP[t] = dict(awal=pre, bayar=bayar, amort=amort, akhir=pre + bayar - amort)
    pre = PP[t]['akhir']
PENY_PABRIK = {t: sum(FA[t][a]['peny'] for a in A if TUJ_A[a] == 'PABRIK') + (LS[t]['peny'] if TUJ_L == 'PABRIK' else 0) for t in T}

# =================================================================== E4 KEBUN: biaya (K-124 .. K-137)
# bahan kebun (K-124 .. K-127)
USE4 = {t: {(h, m): Q4[t][h]['eh'] * V('L3.PRD10.DOSIS_TAHUN', ix(h=h, m=m), t) / 12 / DAYS[t] * (1 + V('L2.E4.SELISIH_PAKAI', ix(m=m), t))
            for h in H4 for m in M4} for t in T}
HARGA4_ID = {'pupuk': 'L3.PRD10.HARGA_PUPUK', 'pestisida dan herbisida': 'L3.PRD10.HARGA_PESTISIDA'}
BH4 = {t: {} for t in T}
for m in M4:
    sq, sv = S0('L2.E4.STOK_UNIT', ix(m=m)), S0('L2.E4.SALDO_BAHAN', ix(m=m))
    for i, t in enumerate(T):
        use = sum(USE4[t][(h, m)] for h in H4); use_n = sum(USE4[nxt_t(i)][(h, m)] for h in H4)
        target = use_n * V('L3.PRD10.DIO_BAHAN_KEBUN', ix(m=m), t) / DAYS[t]
        beli = max(F(0), use + target - sq)
        hg = V(HARGA4_ID[m], '', t) * (1 + SK['SKEN_BAHAN'][t])
        beli_rp = beli * hg
        avg = (sv + beli_rp) / (sq + beli) if (sq + beli) else F(0)
        BH4[t][m] = dict(sq=sq, sv=sv, use=use, use_n=use_n, target=target, beli=beli, h=hg, beli_rp=beli_rp, avg=avg,
                         use_rp=use * avg, eq=sq + beli - use, ev=sv + beli_rp - use * avg)
        sq, sv = BH4[t][m]['eq'], BH4[t][m]['ev']

POOL4 = ['SDM tidak langsung kebun', 'staf kebun', 'penyusutan kebun', 'listrik dan air kebun', 'pemeliharaan jalan dan saluran',
         'pengendalian hama dan limbah', 'rumah tangga dan keamanan kebun', 'laboratorium tanah dan daun', 'asuransi tanaman']
assert POOL4 == G4
POOL4_ID = {'listrik dan air kebun': 'L2.E4.POOL_LISTRIK_DASAR', 'pemeliharaan jalan dan saluran': 'L2.E4.POOL_PEML_KDG_DASAR',
            'pengendalian hama dan limbah': 'L2.E4.POOL_SANITASI_DASAR', 'rumah tangga dan keamanan kebun': 'L2.E4.POOL_RT_FARM_DASAR',
            'laboratorium tanah dan daun': 'L2.E4.POOL_LAB_KESEHATAN_DASAR', 'asuransi tanaman': 'L2.E4.POOL_ASURANSI_TERNAK_DASAR'}
POOL4_TARIF = {'listrik dan air kebun': 'L2.E4.POOL_LISTRIK_TARIF', 'pengendalian hama dan limbah': 'L2.E4.POOL_SANITASI_TARIF'}
BASIS4 = {'SDM tidak langsung kebun': 'jo', 'staf kebun': 'jo', 'penyusutan kebun': 'luas', 'listrik dan air kebun': 'eh',
          'pemeliharaan jalan dan saluran': 'luas', 'pengendalian hama dan limbah': 'eh', 'rumah tangga dan keamanan kebun': 'jo',
          'laboratorium tanah dan daun': 'keluaran', 'asuransi tanaman': 'eh'}

CO4 = {t: {} for t in T}
bio_b = {h: S0('L2.E4.BIO_BIAYA', ix(h=h)) for h in H4}
for t in T:
    I = IINF[t]; q = Q4[t]; hq = HQ[t]['_']
    pool = {'SDM tidak langsung kebun': SD[t]['TIDAK_LANGSUNG']['tot'] * PB4, 'staf kebun': SD[t]['STAF_PABRIK']['tot'] * PB4,
            'penyusutan kebun': PENY_PABRIK[t] * PB4}
    for g, id_ in POOL4_ID.items():
        pool[g] = V(id_, '', t) * I * ((1 + SK['SKEN_ENERGI'][t]) if g == 'listrik dan air kebun' else 1)
    gerak = {g: V(id_, '', t) * hq['eh_all'] * I * ((1 + SK['SKEN_ENERGI'][t]) if g == 'listrik dan air kebun' else 1)
             for g, id_ in POOL4_TARIF.items()}                                            # K-129a
    gerak_tot = sum(gerak.values())
    var = {g: pool[g] * V('L2.E4.POOL_VAR_PCT', ix(g=g), t) for g in G4}                  # K-130
    tet = {g: pool[g] - var[g] for g in G4}
    serap = {g: tet[g] * hq['fs'] for g in G4}                                            # K-131
    basis = {g: {h: q[h][BASIS4[g]] for h in H4} for g in G4}
    idle = sum(tet[g] - serap[g] for g in G4)
    alok = {h: {} for h in H4}
    for g in G4:
        bt = sum(basis[g].values())
        if bt == 0:
            idle += var[g] + serap[g]
            for h in H4: alok[h][g] = F(0)
        else:
            for h in H4: alok[h][g] = (var[g] + serap[g]) * basis[g][h] / bt
    ovh_gerak = {h: gerak_tot * q[h]['eh'] / hq['eh_all'] if hq['eh_all'] else F(0) for h in H4}
    upahL = SD[t]['LANGSUNG']['tot'] * PB4                                                # K-133
    for h in H4:
        bahan = sum(USE4[t][(h, m)] * BH4[t][m]['avg'] for m in M4)
        upah = upahL * q[h]['jo'] / hq['jo_tot']
        ovh_alok = sum(alok[h].values()); ovh = ovh_alok + ovh_gerak[h]
        biaya = bahan + upah + ovh                                                         # K-134
        kap = V('L3.PRD10.PORSI_KAPITAL_BLOK', ix(h=h), t)
        kapital = biaya * kap; langsung = biaya * (1 - kap)
        bibit = q[h]['masuk'] * V('L3.PRD10.BIBIT_HARGA', ix(h=h), t)                       # K-128
        avail = bio_b[h] + bibit + kapital                                                 # K-135
        den = q[h]['pop0'] + q[h]['masuk']
        cpp = avail / den if den else F(0)
        mati_rp = q[h]['mati'] * cpp
        tebang_rp = q[h]['tebang'] * cpp
        ue = V('L3.PRD10.UMUR_EKONOMIS', ix(h=h), t)
        sisa_hari = max(F(DAYS[t]), ue - q[h]['umur'] + DAYS[t])
        porsi_am = q[h]['prod_pct'] * DAYS[t] / sisa_hari
        amort = (avail - mati_rp - tebang_rp) * porsi_am
        akhir = avail - mati_rp - tebang_rp - amort
        biaya_hasil = langsung + amort                                                     # K-136a
        CO4[t][h] = dict(bahan=bahan, upah=upah, ovh_alok=ovh_alok, ovh_gerak=ovh_gerak[h], ovh=ovh, alok=alok[h], biaya=biaya,
                         kap=kap, kapital=kapital, langsung=langsung, bibit=bibit, bio0=bio_b[h], avail=avail, den=den, cpp=cpp,
                         mati_rp=mati_rp, tebang_rp=tebang_rp, ue=ue, sisa_hari=sisa_hari, porsi_am=porsi_am, amort=amort,
                         bio1=akhir, biaya_hasil=biaya_hasil)
        bio_b[h] = akhir
    CO4[t]['_'] = dict(pool=pool, gerak=gerak, gerak_tot=gerak_tot, var=var, tet=tet, serap=serap, basis=basis, idle=idle, upahL=upahL)

# persediaan hasil kebun (K-136a, K-136b)
HS = {t: {} for t in T}
for p in P4:
    sq, sv = S0('L2.E4.STOK_KG', ix(p=p)), S0('L2.E4.SALDO_HASIL', ix(p=p))
    for i, t in enumerate(T):
        susut_proses = V('L2.E4.SUSUT_PROSES', ix(p=p), t)
        masuk_kg = sum((Q4[t][h]['hasil'] * V('L3.PRD10.BAURAN_HASIL_KEBUN', ix(h=h, p=p), t)
                        + Q4[t][h]['panen_kg'] * V('L3.PRD10.BAURAN_TEBANG', ix(h=h, p=p), t)) for h in H4) * (1 - susut_proses)
        masuk_rp = sum(CO4[t][h]['biaya_hasil'] * V('L3.PRD10.BAURAN_HASIL_KEBUN', ix(h=h, p=p), t)
                       + CO4[t][h]['tebang_rp'] * V('L3.PRD10.BAURAN_TEBANG', ix(h=h, p=p), t) for h in H4)
        target = masuk_kg * V('L3.PRD10.DIO_HASIL_KEBUN', ix(p=p), t) / DAYS[t]
        susut = sq * V('L2.E4.SUSUT_PCT', ix(p=p), t)
        jual = max(F(0), sq + masuk_kg - target - susut)
        akhir = sq + masuk_kg - jual - susut
        hpp_kg = (sv + masuk_rp) / (sq + masuk_kg) if (sq + masuk_kg) else F(0)
        hpp = jual * hpp_kg; susut_rp = susut * hpp_kg
        HS[t][p] = dict(sq=sq, sv=sv, masuk_kg=masuk_kg, masuk_rp=masuk_rp, target=target, susut=susut, jual=jual, eq=akhir,
                        hpp_kg=hpp_kg, hpp=hpp, susut_rp=susut_rp, ev=sv + masuk_rp - hpp - susut_rp)
        sq, sv = akhir, HS[t][p]['ev']

# pendapatan kebun (K-110 .. K-116)
REV4 = {t: {} for t in T}
for t in T:
    for p in P4:
        for c in C4:
            v = HS[t][p]['jual'] * V('L3.PRD10.PORSI_KANAL_KEBUN', ix(p=p, c=c), t)
            if c == INTERNAL_C:
                h = HS[t][p]['hpp_kg'] / (1 + SK['SKEN_HARGA'][t]) * (1 + SK['SKEN_HARGA'][t])
            else:
                h = V('L3.PRD10.HARGA_JUAL_LUAR', ix(p=p), t) * (1 + SK['SKEN_HARGA'][t])
            kot = v * h
            pot = kot * V('L2.E4.DISKON_PCT', ix(p=p, c=c), t); kl = kot * V('L2.E4.KLAIM_PCT', ix(p=p, c=c), t)
            ret = (kot - pot) * V('L2.E4.RETUR_PCT', ix(p=p, c=c), t)
            REV4[t][(p, c)] = dict(v=v, h=h, kot=kot, pot=pot, kl=kl, ret=ret, neto=kot - pot - kl - ret)

# =================================================================== E3 PABRIK: bahan, biaya, barang jadi (K-25 .. K-37)
def harga3(t, m):
    if m in OWN: return HS[t][OWN[m]]['hpp_kg']                                           # K-25, K-142 butir 2
    ref = V('L2.E3.REFAKSI_PCT', ix(m=m), t)
    if m == 'karet petani':
        kkk = V('L3.PRD10.KKK_PCT', '', t)
        beli = V('L3.PRD10.HARGA_BASAH_KARET', '', t) / kkk if kkk else F(0)
    elif m == 'biji kakao basah petani': beli = V('L3.PRD10.HARGA_BASAH_KAKAO', '', t)
    elif m == 'tebu rakyat':
        gp = 'gula kristal'
        rg = PR[t][gp]['prod'] / PR[t][gp]['input']
        beli = V('L3.PRD10.PORSI_PETANI', '', t) * rg * V('L3.PRD10.HARGA_GULA_REF', '', t)
    elif m == 'jasa tebang dan angkut tebu': beli = V('L3.PRD10.HARGA_JASA_TEBANG', '', t)
    elif m == PENOLONG: beli = V('L3.PRD10.HARGA_PENOLONG', '', t)
    elif m == KEMASAN: beli = V('L3.PRD10.HARGA_KEMASAN', '', t)
    else: raise KeyError(m)
    return beli / (1 - ref) * (1 + SK['SKEN_BAHAN'][t]) if (1 - ref) else F(0)
BH3 = {t: {} for t in T}
for m in M3:
    sq, sv = S0('L2.E3.STOK_UNIT', ix(m=m)), S0('L2.E3.SALDO_BAHAN', ix(m=m))
    for i, t in enumerate(T):
        use = sum(USE3[t][(p, m)] for p in P3); use_n = sum(USE3[nxt_t(i)][(p, m)] for p in P3)
        target = use_n * V('L3.PRD10.DIO_BAHAN_PABRIK', ix(m=m), t) / DAYS[t]
        beli = max(F(0), use + target - sq)
        hg = harga3(t, m)
        beli_rp = beli * hg
        avg = (sv + beli_rp) / (sq + beli) if (sq + beli) else F(0)
        BH3[t][m] = dict(sq=sq, sv=sv, use=use, use_n=use_n, target=target, beli=beli, h=hg, beli_rp=beli_rp, avg=avg,
                         use_rp=use * avg, eq=sq + beli - use, ev=sv + beli_rp - use * avg)
        sq, sv = BH3[t][m]['eq'], BH3[t][m]['ev']

POOL3 = ['SDM tidak langsung', 'staf pabrik', 'penyusutan pabrik', 'listrik pabrik', 'air dan utilitas', 'pemeliharaan mesin',
         'pemeliharaan bangunan', 'rumah tangga pabrik', 'mutu dan laboratorium', 'asuransi pabrik']
assert POOL3 == G3
POOL3_ID = {'listrik pabrik': 'L2.E3.POOL_LISTRIK_DASAR', 'air dan utilitas': 'L2.E3.POOL_AIR_DASAR',
            'pemeliharaan mesin': 'L2.E3.POOL_PEML_MESIN_DASAR', 'pemeliharaan bangunan': 'L2.E3.POOL_PEML_BANG_DASAR',
            'rumah tangga pabrik': 'L2.E3.POOL_RT_PABRIK_DASAR', 'mutu dan laboratorium': 'L2.E3.POOL_MUTU_DASAR',
            'asuransi pabrik': 'L2.E3.POOL_ASURANSI_PABRIK_DASAR'}
POOL3_TARIF = {'listrik pabrik': 'L2.E3.POOL_LISTRIK_TARIF', 'air dan utilitas': 'L2.E3.POOL_AIR_TARIF',
               'pemeliharaan mesin': 'L2.E3.POOL_PEML_MESIN_TARIF'}
CO3 = {t: {} for t in T}
wip_b = {p: S0('L2.E3.SALDO_WIP', ix(p=p)) for p in P3}
fgv_b = {p: S0('L2.E3.SALDO_JADI', ix(p=p)) for p in P3}
for t in T:
    I = IINF[t]; cap = CAP[t]; D = DAYS[t]
    en = {}
    for p in P3:
        d = {}
        for s in S3:
            for j in J3:
                u = V('L3.PRD10.ENERGI_KG', ix(p=p, s=s, j=j), t)
                if u and PR[t][p]['uin'][s]:
                    d[(s, j)] = PR[t][p]['uin'][s] * u * V('L3.PRD10.HARGA_ENERGI_L3', ix(j=j), t) * I * (1 + SK['SKEN_ENERGI'][t])
        en[p] = dict(rinci=d, tot=sum(d.values()))
    pool = {'SDM tidak langsung': SD[t]['TIDAK_LANGSUNG']['tot'] * PB3, 'staf pabrik': SD[t]['STAF_PABRIK']['tot'] * PB3,
            'penyusutan pabrik': PENY_PABRIK[t] * PB3}
    for g, id_ in POOL3_ID.items():
        pool[g] = V(id_, '', t) * I * ((1 + SK['SKEN_ENERGI'][t]) if g == 'listrik pabrik' else 1)
    gerak = {g: V(id_, '', t) * cap['jm_tot'] * I * ((1 + SK['SKEN_ENERGI'][t]) if g == 'listrik pabrik' else 1)
             for g, id_ in POOL3_TARIF.items()}                                            # K-29a
    gerak_tot = sum(gerak.values())
    ovh_gerak = {p: gerak_tot * cap['jm_p'][p] / cap['jm_tot'] for p in P3}
    basis = {}
    for g in G3:
        if g in ('SDM tidak langsung', 'staf pabrik', 'rumah tangga pabrik'): basis[g] = cap['jo_p']
        elif g == 'pemeliharaan bangunan': basis[g] = {p: V('L2.E3.LUAS_PRODUK', ix(p=p), t) for p in P3}
        elif g == 'mutu dan laboratorium': basis[g] = {p: PR[t][p]['prod'] for p in P3}
        else: basis[g] = cap['jm_p']
    var = {g: pool[g] * V('L2.E3.POOL_VAR_PCT', ix(g=g), t) for g in G3}
    tet = {g: pool[g] - var[g] for g in G3}
    serap = {g: tet[g] * cap['fs'] for g in G3}
    idle = sum(tet[g] - serap[g] for g in G3)
    alok = {p: {} for p in P3}
    for g in G3:
        bt = sum(basis[g].values())
        for p in P3:
            alok[p][g] = (var[g] + serap[g]) * basis[g][p] / bt if bt else F(0)
        if bt == 0: idle += var[g] + serap[g]
    upahL = SD[t]['LANGSUNG']['tot'] * PB3                                               # K-33
    upah = {p: upahL * cap['jo_p'][p] / cap['jo_tot'] for p in P3}
    for p in P3:
        bahan_m = {m: USE3[t][(p, m)] * BH3[t][m]['avg'] for m in M3}
        bahan = sum(bahan_m.values())
        ovh_alok = sum(alok[p].values()); ovh = ovh_alok + ovh_gerak[p]
        biaya = bahan + upah[p] + en[p]['tot'] + ovh - KREDIT[t][p]                       # K-34
        wip1 = biaya * V('L2.E3.HARI_WIP', ix(p=p), t) / D
        sel = biaya + wip_b[p] - wip1
        r = PR[t][p]
        cpp = (fgv_b[p] + sel) / (r['awal'] + r['prod']) if (r['awal'] + r['prod']) else F(0)   # K-35
        hpp = r['jual'] * cpp; afk = r['hapus'] * cpp
        fg1 = fgv_b[p] + sel - hpp - afk
        CO3[t][p] = dict(bahan=bahan, bahan_m=bahan_m, upah=upah[p], en=en[p], ovh=ovh, ovh_alok=ovh_alok, ovh_gerak=ovh_gerak[p],
                         alok=alok[p], kredit=KREDIT[t][p], biaya=biaya, wip0=wip_b[p], wip1=wip1, sel=sel, fg0=fgv_b[p], cpp=cpp,
                         hpp=hpp, afk=afk, fg1=fg1)
        wip_b[p] = wip1; fgv_b[p] = fg1
    CO3[t]['_'] = dict(pool=pool, gerak=gerak, gerak_tot=gerak_tot, var=var, tet=tet, serap=serap, idle=idle, basis=basis, upahL=upahL)

# pendapatan pabrik (K-10 .. K-14)
REV3 = {t: {} for t in T}
for t in T:
    for p in P3:
        for c in C3:
            v = VOL3[(p, c)][t]; h = V('L3.PRD10.HARGA_OLAHAN', ix(p=p, c=c), t) * (1 + SK['SKEN_HARGA'][t])
            kot = v * h
            pot = kot * V('L3.PRD10.POTONGAN_MUTU', ix(p=p, c=c), t); kl = kot * V('L2.E3.KLAIM_PCT', ix(p=p, c=c), t)
            ret = (kot - pot) * V('L2.E3.RETUR_PCT', ix(p=p, c=c), t)
            REV3[t][(p, c)] = dict(v=v, h=h, kot=kot, pot=pot, kl=kl, ret=ret, neto=kot - pot - kl - ret)

# =================================================================== LAPIS UMUM: laporan bulanan (bagian F .. N)
GA_IDS = ['L1.10.SEWA_KANTOR_DASAR', 'L1.10.UTIL_KANTOR_DASAR', 'L1.10.KOMUNIKASI_DASAR', 'L1.10.ATK_DASAR', 'L1.10.PERJALANAN_DASAR',
          'L1.10.PROFESIONAL_DASAR', 'L1.10.IZIN_DASAR', 'L1.10.ASURANSI_DASAR', 'L1.10.TI_DASAR', 'L1.10.PEML_KANTOR_DASAR',
          'L1.10.REPRESENTASI_DASAR', 'L1.10.SUMBANGAN_DASAR', 'L1.10.BANK_DASAR', 'L1.10.LAIN_UMUM_DASAR']
TPPN = V('L1.13.TARIF_PPN'); PMASUK = V('L1.13.PORSI_PPN_MASUKAN'); TPPH = V('L1.13.TARIF_PPH')
R = {}
st = dict(kas=S0('L1.15.KAS'), piut={c: S0('L1.14.PIUTANG', ix(c=c)) for c in C_L1}, ckpn={c: S0('L1.14.CKPN_SALDO', ix(c=c)) for c in C_L1},
          akr=S0('L1.12.AKRUAL'), ub=S0('L1.14.UTANG_BAHAN'), ul=S0('L1.14.UTANG_LAIN'), imb=S0('L1.9.LIAB_IMBALAN'),
          ppn=S0('L1.13.SALDO_PPN'), pph=S0('L1.13.UTANG_PPH'), prov=S0('L1.12.PROVISI'),
          pin={f: S0('L1.12.PINJAMAN', ix(f=f)) for f in FAS}, modal=S0('L1.13.MODAL'), sl=S0('L1.13.SALDO_LABA'),
          oci=S0('L1.13.AKUM_OCI'), ptg=S0('L1.13.PAJAK_TANGGUHAN_SALDO'),
          ug={k: S0('L1.9.UTANG_GAJI', ix(k=k)) for k in K}, ubp={k: S0('L1.9.UTANG_BPJS', ix(k=k)) for k in K},
          lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0))
JENIS = {f: V('L1.12.JENIS', ix(f=f)) for f in FAS}
KI = [f for f in FAS if JENIS[f] == 'BERJANGKA']; RK = [f for f in FAS if JENIS[f] == 'REVOLVER'][0]

def bs_open():
    piut = sum(st['piut'].values()); ck = sum(st['ckpn'].values())
    pers = (sum(S0('L2.E3.SALDO_BAHAN', ix(m=m)) for m in M3) + sum(S0('L2.E3.SALDO_WIP', ix(p=p)) for p in P3)
            + sum(S0('L2.E3.SALDO_JADI', ix(p=p)) for p in P3) + sum(S0('L2.E3.SALDO_IKUTAN', ix(b=b)) for b in B3)
            + sum(S0('L2.E4.SALDO_BAHAN', ix(m=m)) for m in M4) + sum(S0('L2.E4.SALDO_HASIL', ix(p=p)) for p in P4))
    bio = sum(S0('L2.E4.BIO_BIAYA', ix(h=h)) + S0('L2.E4.ADJ_NW', ix(h=h)) for h in H4)
    mka = piut - ck + pers + bio + S0('L1.12.PREPAID_SALDO')
    mkl = (st['ub'] + st['ul'] + st['akr'] + sum(S0('L1.9.UTANG_THR', ix(k=k)) for k in K) + sum(st['ug'].values())
           + sum(st['ubp'].values()) + sum(S0('L1.9.UTANG_BONUS', ix(k=k)) for k in K) + st['imb'] + st['pph'] + st['ppn'] + st['prov'])
    fa = sum(S0('L1.11.HARGA', ix(a=a)) - S0('L1.11.AKUM', ix(a=a)) + S0('L1.11.ADP', ix(a=a)) for a in A)
    aset = st['kas'] + mka + fa + S0('L1.12.ROU', ix(l=SEWA)) + st['ptg']
    liab = mkl + sum(st['pin'].values()) + S0('L1.12.LIAB_SEWA', ix(l=SEWA))
    return dict(mka=mka, mkl=mkl, aset=aset, liab=liab, pers=pers, bio=bio, fa=fa)
OPEN = bs_open()
prev = dict(mka=OPEN['mka'], mkl=OPEN['mkl'])

for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]
    # pendapatan dan eliminasi (K-14, K-113, K-140, K-142)
    neto_c = {c: sum(REV3[t][(p, c)]['neto'] for p in P3 if c in C3) + sum(REV4[t][(p, c)]['neto'] for p in P4 if c in C4) for c in C_L1}
    pint = {c: (1 if c == INTERNAL_C else 0) for c in C_L1}
    dasar_c = {c: neto_c[c] * (1 - pint[c]) for c in C_L1}
    internal = sum(neto_c[c] * pint[c] for c in C_L1)
    pd_ik = sum(IK[t][b]['pdpt'] for b in B3)
    pend = sum(neto_c.values()) + pd_ik - internal
    # beban pokok (K-37, K-137, K-142)
    hpp3_p = sum(CO3[t][p]['hpp'] for p in P3); afk = sum(CO3[t][p]['afk'] for p in P3); idle3 = CO3[t]['_']['idle']
    hpp_ik = sum(IK[t][b]['hpp'] for b in B3)
    hpp3 = hpp3_p + afk + idle3 + hpp_ik
    hpp4_p = sum(HS[t][p]['hpp'] for p in P4); idle4 = CO4[t]['_']['idle']
    mati4 = sum(CO4[t][h]['mati_rp'] for h in H4); susut4 = sum(HS[t][p]['susut_rp'] for p in P4)
    hpp4 = hpp4_p + idle4 + mati4 + susut4
    hpp = hpp3 + hpp4 - internal
    # beban penjualan (K-40 .. K-44, K-90)
    vol_c = {c: sum(REV3[t][(p, c)]['v'] for p in P3 if c in C3) + sum(REV4[t][(p, c)]['v'] for p in P4 if c in C4) for c in C_L1}
    kirim = sum(vol_c[c] * V('L1.8.KIRIM_UNIT', ix(c=c), t) for c in C_L1)
    komisi = sum(neto_c[c] * V('L1.8.KOMISI_PCT', ix(c=c), t) for c in C_L1)
    promosi = V('L1.8.PROMOSI_DASAR', '', t) * I
    listing = sum(V('L1.8.LISTING', ix(c=c), t) for c in C_L1)
    olah_ik = sum(IK[t][b]['olah'] for b in B3)
    pkena = {c: V('L1.13.PORSI_KENA_PPN', ix(c=c), t) for c in C_L1}
    piut = {c: dasar_c[c] * (1 + pkena[c] * TPPN) * V('L1.14.DSO', ix(c=c), t) / D for c in C_L1}
    ckpn = {c: piut[c] * V('L1.14.CKPN_PCT', ix(c=c), t) for c in C_L1}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = sum(FA[t][a]['peny'] for a in A if TUJ_A[a] == 'JUAL') + (LS[t]['peny'] if TUJ_L == 'JUAL' else 0)
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + olah_ik
    # beban umum (K-45)
    ga = {id_: V(id_, ix(d=DEPT), t) * I for id_ in GA_IDS}
    ga_tot = sum(ga.values())
    peny_umum = sum(FA[t][a]['peny'] for a in A if TUJ_A[a] == 'UMUM') + (LS[t]['peny'] if TUJ_L == 'UMUM' else 0)
    imbal = V('L1.9.IMBALAN_KERJA', '', t) if t in _IS.get(('L1.9.IMBALAN_KERJA', ''), {}) else F(0)
    jasa = V('L1.18.BIAYA_BERSAMA', '', t) * V('L1.18.PORSI_ENTITAS', '', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + imbal + PP[t]['amort'] + jasa
    # lain-lain dan keuangan (K-63, K-67, K-70, K-100)
    laba_lepas = sum(FA[t][a]['laba'] for a in A)
    lain_in = V('L1.15.LAIN_LAIN', '', t) if t in _IS.get(('L1.15.LAIN_LAIN', ''), {}) else F(0)
    prov_beban = V('L1.12.PROVISI_BEBAN', '', t)
    lain = laba_lepas + lain_in - prov_beban
    ebit = pend - hpp - bj - bu + lain
    peny_reg = sum(FA[t][a]['peny'] for a in A)
    peny_tot = peny_reg + LS[t]['peny']
    bunga_f = {f: st['pin'][f] * V('L1.12.BUNGA_PCT', ix(f=f), t) / 12 for f in FAS}
    pdpt_bunga = V('L1.15.PDPT_BUNGA', '', t) if t in _IS.get(('L1.15.PDPT_BUNGA', ''), {}) else F(0)
    keu = sum(bunga_f.values()) + LS[t]['bunga'] - pdpt_bunga
    lsp = ebit - keu
    # PPh (K-83 .. K-87)
    kor = V('L1.13.KOREKSI', '', t) if t in _IS.get(('L1.13.KOREKSI', ''), {}) else F(0)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += kor
    pkp = st['lsp_ytd'] + st['kor_ytd'] - V('L1.13.RUGI_FISKAL_AWAL', '', t)
    pph_ytd = max(F(0), pkp) * TPPH
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    ptg_akhir = V('L1.13.PAJAK_TANGGUHAN_SALDO', '', t)
    ptg_beban = st['ptg'] - ptg_akhir
    lb = lsp - pph - ptg_beban
    # PPN (K-80 .. K-82)
    ppn_k = (sum(dasar_c[c] * pkena[c] for c in C_L1) + pd_ik) * TPPN
    beli3 = sum(BH3[t][m]['beli_rp'] for m in M3)
    beli3_own = sum(BH3[t][m]['beli_rp'] for m in OWN)
    beli4 = sum(BH4[t][m]['beli_rp'] for m in M4)
    bibit = sum(CO4[t][h]['bibit'] for h in H4)
    beli_net = beli3 + beli4 + bibit - internal
    ovh3 = sum(CO3[t]['_']['pool'][g] for g in POOL3_ID) + CO3[t]['_']['gerak_tot']
    energi = sum(CO3[t][p]['en']['tot'] for p in P3)
    ovh4 = sum(CO4[t]['_']['pool'][g] for g in POOL4_ID) + CO4[t]['_']['gerak_tot']
    ovh_tunai = ovh3 + energi + ovh4
    dasar_lain = ga_tot + ovh_tunai + kirim + promosi + listing + olah_ik
    capex = sum(FA[t][a]['capex'] for a in A)
    ppn_m = (beli_net + dasar_lain + capex) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph25 = V('L1.13.PPH25', '', t) if t in _IS.get(('L1.13.PPH25', ''), {}) else F(0)
    pph29 = V('L1.13.BAYAR_PPH29', '', t)
    pph_akhir = st['pph'] + pph - pph25 - pph29
    # modal kerja (K-90 .. K-96)
    fk = 1 + TPPN * PMASUK
    ub = beli_net * fk * V('L1.14.DPO_BAHAN', '', t) / D
    ul = dasar_lain * fk * V('L1.14.DPO_LAIN', '', t) / D
    akr = (ga_tot + ovh_tunai) * V('L1.12.HARI_AKRUAL', '', t) / D
    pesangon = V('L1.9.BAYAR_PESANGON', '', t) if t in _IS.get(('L1.9.BAYAR_PESANGON', ''), {}) else F(0)
    ukur = V('L1.9.UKUR_ULANG', '', t)
    imb = st['imb'] + imbal - pesangon + ukur
    prov = st['prov'] + prov_beban - V('L1.12.PROVISI_PAKAI', '', t)
    pers_b3 = sum(BH3[t][m]['ev'] for m in M3); pers_w = sum(CO3[t][p]['wip1'] for p in P3)
    pers_j = sum(CO3[t][p]['fg1'] for p in P3); pers_i = sum(IK[t][b]['ev'] for b in B3)
    pers_b4 = sum(BH4[t][m]['ev'] for m in M4); pers_h = sum(HS[t][p]['ev'] for p in P4)
    pers = pers_b3 + pers_w + pers_j + pers_i + pers_b4 + pers_h
    bio = sum(CO4[t][h]['bio1'] for h in H4)
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    mka = sum(piut.values()) - sum(ckpn.values()) + pers + bio + PP[t]['akhir']
    mkl = ub + ul + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + prov
    # arus kas (K-103)
    op = lb + peny_tot + ptg_beban - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl']) - ukur
    hasil = sum(FA[t][a]['hasil'] for a in A)
    inv = hasil - capex
    cair = {f: V('L1.12.CAIR', ix(f=f), t) for f in FAS}
    angs = {f: (V('L1.12.ANGSURAN', ix(f=f), t) if t in _IS.get(('L1.12.ANGSURAN', ix(f=f)), {}) else F(0)) for f in FAS}
    setmod = V('L1.13.SETOR_MODAL', '', t)
    div = V('L1.13.DIVIDEN', '', t) if t in _IS.get(('L1.13.DIVIDEN', ''), {}) else F(0)
    fin0 = sum(cair[f] - angs[f] for f in KI) - LS[t]['pokok'] + setmod - div
    kas_pre = st['kas'] + op + inv + fin0
    kmin = V('L1.12.KAS_MIN', '', t); plafon = V('L1.12.PLAFON', ix(f=RK), t)
    if kas_pre < kmin: rv = min(kmin - kas_pre, plafon - st['pin'][RK])
    else: rv = -min(kas_pre - kmin, st['pin'][RK])
    fin = fin0 + rv
    kas = kas_pre + rv
    # kas metode langsung (pemeriksaan terpisah)
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['upah_hb'] - (SD[t][k]['ug'] - st['ug'][k]) + SD[t][k]['bpjs']
                  - (SD[t][k]['ub'] - st['ubp'][k]) + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    masuk = (sum(dasar_c[c] * (1 + pkena[c] * TPPN) for c in C_L1) - (sum(piut.values()) - sum(st['piut'].values()))
             + pd_ik * (1 + TPPN) + hasil + pdpt_bunga + lain_in + max(F(0), rv) + sum(cair.values()) + setmod)
    keluar = (beli_net * fk - (ub - st['ub']) + dasar_lain * fk - (ul - st['ul']) - (akr - st['akr'])
              + komisi + sdm_kas + pesangon + PP[t]['bayar'] + capex * fk + LS[t]['bayar'] + jasa + V('L1.12.PROVISI_PAKAI', '', t)
              + sum(bunga_f.values()) + sum(angs.values()) + setor + pph25 + pph29 + div + max(F(0), -rv))
    kas_langsung = st['kas'] + masuk - keluar
    # neraca (K-102)
    fa_h = sum(FA[t][a]['h'] for a in A); fa_ak = sum(FA[t][a]['ak'] for a in A); adp = sum(FA[t][a]['adp'] for a in A)
    pin = {f: st['pin'][f] + cair[f] - angs[f] for f in KI}; pin[RK] = st['pin'][RK] + rv
    sl = st['sl'] + lb - div
    oci = st['oci'] - ukur
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + ptg_akhir
    liab = mkl + sum(pin.values()) + LS[t]['liab']
    ek = st['modal'] + setmod + sl + oci
    R[t] = dict(neto_c=neto_c, dasar_c=dasar_c, internal=internal, pd_ik=pd_ik, pend=pend, hpp3_p=hpp3_p, afk=afk, idle3=idle3,
                hpp_ik=hpp_ik, hpp3=hpp3, hpp4_p=hpp4_p, idle4=idle4, mati4=mati4, susut4=susut4, hpp4=hpp4, hpp=hpp, vol_c=vol_c,
                kirim=kirim, komisi=komisi, promosi=promosi, listing=listing, olah_ik=olah_ik, pkena=pkena, piut=piut, ckpn=ckpn,
                ckpn0=sum(st['ckpn'].values()), bck=bck, peny_jual=peny_jual, bj=bj, ga=ga, ga_tot=ga_tot, peny_umum=peny_umum,
                imbal=imbal, bu=bu, laba_lepas=laba_lepas, lain_in=lain_in, lain=lain, ebit=ebit, peny_reg=peny_reg, peny_tot=peny_tot,
                ebitda=ebit + peny_tot, bunga_f=bunga_f, pdpt_bunga=pdpt_bunga, keu=keu, lsp=lsp, kor=kor, pkp=pkp, pph_ytd=pph_ytd,
                pph=pph, ptg_beban=ptg_beban, lb=lb, ppn_k=ppn_k, beli3=beli3, beli3_own=beli3_own, beli4=beli4, bibit=bibit,
                beli_net=beli_net, ovh3=ovh3, energi=energi, ovh4=ovh4, ovh_tunai=ovh_tunai, dasar_lain=dasar_lain, capex=capex,
                ppn_m=ppn_m, setor=setor, ppn_awal=st['ppn'], ppn_akhir=ppn_akhir, pph_awal=st['pph'], pph25=pph25, pph_akhir=pph_akhir,
                ub=ub, ul=ul, akr=akr, imb=imb, imb0=st['imb'], pesangon=pesangon, pers_b3=pers_b3, pers_w=pers_w, pers_j=pers_j,
                pers_i=pers_i, pers_b4=pers_b4, pers_h=pers_h, pers=pers, bio=bio, thr=thr, bon=bon, ug=ug, ubp=ubp, mka=mka, mkl=mkl,
                mka0=prev['mka'], mkl0=prev['mkl'], op=op, hasil=hasil, inv=inv, angs=angs, fin0=fin0, kas_pre=kas_pre, rv=rv, fin=fin,
                kas0=st['kas'], kas=kas, kas_langsung=kas_langsung, fa_h=fa_h, fa_ak=fa_ak, adp=adp, pin=pin, pin0=dict(st['pin']),
                sl=sl, sl0=st['sl'], oci=oci, aset=aset, liab=liab, ek=ek, rou=LS[t]['rou'], liab_sewa=LS[t]['liab'],
                prepaid=PP[t]['akhir'], sdm_kas=sdm_kas, div=div, prov=prov, prov_beban=prov_beban)
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, pin=pin, sl=sl, oci=oci,
              ptg=ptg_akhir, prov=prov, modal=st['modal'] + setmod,
              ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K})
    prev = dict(mka=mka, mkl=mkl)

# =================================================================== pemeriksaan sendiri
def periksa():
    out = []
    # neraca pembuka dan tb_awal
    out.append(('awal', 'jumlah tb_awal', sum(TB0.values())))
    out.append(('awal', 'aset - liab - modal - saldo laba (pembuka)', OPEN['aset'] - OPEN['liab'] - S0('L1.13.MODAL') - S0('L1.13.SALDO_LABA') - S0('L1.13.AKUM_OCI')))
    for t in T:
        x = R[t]
        out.append((t, 'aset - liab - ekuitas', x['aset'] - x['liab'] - x['ek']))
        out.append((t, 'kas tidak langsung - kas langsung', x['kas'] - x['kas_langsung']))
        out.append((t, 'kas awal + arus kas bersih - kas akhir', x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']))
        # E3: neraca massa dan alokasi
        for p in P3:
            for s in ROUTE[p]:
                ik = sum(PR[t][p]['ik'][b][s] for b in B3)
                assert PR[t][p]['uin'][s] - PR[t][p]['uout'][s] - ik >= 0, (t, p, s)
            out.append((t, f'kg keluar tahap terakhir - produksi {p}', PR[t][p]['uout'][ROUTE[p][-1]] - PR[t][p]['prod']))
        out.append((t, 'kredit ikutan - nilai masuk persediaan ikutan', sum(KREDIT[t].values()) - sum(IK[t][b]['masuk'] for b in B3)))
        c3 = CO3[t]['_']
        out.append((t, 'E3 pool dasar - (alokasi + menganggur)', sum(c3['pool'].values()) - sum(CO3[t][p]['ovh_alok'] for p in P3) - c3['idle']))
        out.append((t, 'E3 gerak - alokasi gerak', c3['gerak_tot'] - sum(CO3[t][p]['ovh_gerak'] for p in P3)))
        out.append((t, 'E3 upah langsung - SDM LANGSUNG x 0,38', c3['upahL'] - sum(CO3[t][p]['upah'] for p in P3)))
        c4 = CO4[t]['_']
        out.append((t, 'E4 pool dasar - (alokasi + menganggur)', sum(c4['pool'].values()) - sum(CO4[t][h]['ovh_alok'] for h in H4) - c4['idle']))
        out.append((t, 'E4 gerak - alokasi gerak', c4['gerak_tot'] - sum(CO4[t][h]['ovh_gerak'] for h in H4)))
        out.append((t, 'E4 upah langsung - SDM LANGSUNG x 0,62', c4['upahL'] - sum(CO4[t][h]['upah'] for h in H4)))
        out.append((t, 'SDM LANGSUNG - (bagian pabrik + bagian kebun)', SD[t]['LANGSUNG']['tot'] - c3['upahL'] - c4['upahL']))
        # E4 mutasi
        for h in H4:
            q = Q4[t][h]; c = CO4[t][h]
            out.append((t, f'mutasi populasi {h}', q['pop0'] + q['masuk'] - q['mati'] - q['tebang'] - q['akhir']))
            out.append((t, f'mutasi aset biologis {h}', c['bio0'] + c['bibit'] + c['kapital'] - c['mati_rp'] - c['tebang_rp'] - c['amort'] - c['bio1']))
        for p in P4:
            hs = HS[t][p]
            out.append((t, f'mutasi kg hasil {p}', hs['sq'] + hs['masuk_kg'] - hs['jual'] - hs['susut'] - hs['eq']))
        # transfer (K-142)
        for m, p in OWN.items():
            out.append((t, f'transfer kuantitas {p}', REV4[t][(p, INTERNAL_C)]['v'] - BH3[t][m]['beli']))
            out.append((t, f'transfer harga {p}', REV4[t][(p, INTERNAL_C)]['h'] - BH3[t][m]['h']))
        out.append((t, 'penjualan internal - pembelian bahan kebun sendiri', x['internal'] - x['beli3_own']))
        out.append((t, 'porsi bersama kebun + pabrik - 1', PB4 + PB3 - 1))
    return out

if __name__ == '__main__':
    for t in T:
        x = R[t]; cap = CAP[t]; hq = HQ[t]['_']
        print('==', t, 'hk', HK[t])
        print(' E3 prod', {p: round(float(PR[t][p]['prod'])) for p in P3}, 'penentu', cap['penentu'], round(float(cap['umax']), 4), 'fs', float(cap['fs']))
        print(' E4 util', round(float(hq['util']), 4), 'fs', float(hq['fs']), 'kurang', {s: round(float(HQ[t][s]['kurang']), 1) for s in S4})
        print(' E4 hpp/kg', {p: round(float(HS[t][p]['hpp_kg']), 2) for p in P4}, 'jual', {p: round(float(HS[t][p]['jual'])) for p in P4})
        print(' pend', rnd(x['pend']), 'hpp', rnd(x['hpp']), 'idle3', rnd(x['idle3']), 'idle4', rnd(x['idle4']), 'bj', rnd(x['bj']),
              'bu', rnd(x['bu']), 'ebit', rnd(x['ebit']), 'lb', rnd(x['lb']))
        print(' kas', rnd(x['kas']), 'op', rnd(x['op']), 'rv', rnd(x['rv']), 'rk', rnd(x['pin'][RK]), 'ppn', rnd(x['ppn_akhir']),
              'pph', rnd(x['pph_akhir']), 'internal', rnd(x['internal']))
    bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
    print('periksa:', len(periksa()), 'butir; selisih tidak nol =', bad)
