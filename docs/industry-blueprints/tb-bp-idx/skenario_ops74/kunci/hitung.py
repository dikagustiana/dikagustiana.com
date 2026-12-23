# Hitung tangan KUNCI OPS-74 (penyusun kunci), langsung dari KEBIJAKAN.md OPS-74 dan masukan/ yang sudah ditetapkan.
# Tidak membaca registry/mesin/paket/tertutup. Presisi penuh (Fraction); pembulatan hanya saat menulis kunci.
# Lapis umum disesuaikan dari skenario_ops54/hitung.py (butir bertanda dagger dibaca ulang);
# bagian B-E (E8 implementasi, E10 langganan, aliran antar-engine K-240..K-243) ditulis baru.
import csv
from fractions import Fraction as F
from collections import defaultdict

OUT = '/home/claude/backtest/OPS-74'
MAS = OUT + '/masukan'

# ------------------------------------------------------------------ pembaca masukan
def rd(p): return list(csv.DictReader(open(p, encoding='utf-8')))
PER = rd(MAS + '/periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}

def num(s):
    try: return F(s)
    except (ValueError, ZeroDivisionError): return s
def pidx(s):
    if not s: return ()
    return tuple(tuple(kv.split('=', 1)) for kv in s.split('|'))

ISI = defaultdict(dict)          # id -> {(idx, periode): nilai}
for r in rd(MAS + '/isian.csv'):
    ISI[r['id']][(pidx(r['indeks']), r['periode'])] = num(r['nilai'])
SA = defaultdict(dict)
for r in rd(MAS + '/saldo_awal.csv'):
    SA[r['id']][pidx(r['indeks'])] = num(r['nilai'])
TB0 = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}
ANG = defaultdict(list)
for r in rd(MAS + '/anggota.csv'):
    ANG[(r['dimensi'], r['lingkup'])].append(r['anggota'])

USED = set()
def V(id_, per, default=0, **kw):
    """nilai isian id_ pada periode t (atau '*'); kosong = default (K-04)."""
    idx = tuple(kw.items())
    d = ISI.get(id_, {})
    for key in ((idx, per), (idx, '*')):
        if key in d:
            USED.add((id_, key)); return d[key]
    return F(default) if not isinstance(default, str) and default is not None else default
def S0(id_, default=0, **kw):
    return SA.get(id_, {}).get(tuple(kw.items()), F(default))

# ------------------------------------------------------------------ dimensi
C = ANG[('c', 'L1')]
C1, C2, C3, C4, C5, C6 = C
K = ANG[('k', 'L1')]
A = ANG[('a', 'L1')]
FAS = ANG[('f', 'L1')]
DEPT = ANG[('d', 'L1')]
SEWA = ANG[('l', 'L1')][0]
O = ANG[('o', 'E10')]; O1, O2, O3 = O
TJ_ = ANG[('t', 'E10')]
VV = ANG[('v', 'E10')]; VG, VA = VV
W = ANG[('w', 'E10')]
Y = ANG[('y', 'E10')]
H = ANG[('h', 'E10')]
G10_ = ANG[('g', 'E10')]
RR = ANG[('r', 'E8')]
P = ANG[('p', 'E8')]; P1, P2 = P
M = ANG[('m', 'E8')]
S = ANG[('s', 'E8')]
G8_ = ANG[('g', 'E8')]
CE10 = [C1, C2, C3, C4]; CE8 = [C5, C6]
OC = [(o, c) for o in O for c in C]          # semua pasangan (pasangan tak sesuai bernilai nol)

def nxt(i): return T[i + 1] if i < len(T) - 1 else T[i]          # K-03
def mi(ym): y, m = str(ym).split('-'); return int(y) * 12 + int(m) - 1
def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())
def fmt(x, d=2):
    s = f"{float(F(x)):,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def sdiv(a, b): return F(a) / b if b else F(0)

# ------------------------------------------------------------------ indeks, skenario (K-07, K-08)
IINF, IUPAH = {}, {}
a_, b_ = F(1), F(1)
for t in T:
    a_ *= 1 + V('L1.1.INFLASI', t); b_ *= 1 + V('L1.1.NAIK_UPAH', t); IINF[t] = a_; IUPAH[t] = b_
SK = {t: {k: V('L1.17.SKEN_' + k, t) for k in ['VOL', 'HARGA', 'BAHAN', 'ENERGI', 'UPAH']} for t in T}
KURS = {t: V('L1.1.KURS', t) for t in T}
HK = {t: DAYS[t] - V('L1.1.HARI_LIBUR', t) for t in T}
PB10 = {t: V('L3.OPS74.PORSI_BERSAMA_E10', t) for t in T}
PB8 = {t: V('L3.OPS74.PORSI_BERSAMA_E8', t) for t in T}
PINT8 = {t: {c: V('L3.OPS74.PORSI_INTERNAL_E8', t, c=c) for c in C} for t in T}
PINT10 = {t: {c: V('L3.OPS74.PORSI_INTERNAL_E10', t, c=c) for c in C} for t in T}

# ------------------------------------------------------------------ SDM (K-50..K-58) — perlu jam pekerja harian E8 (K-10)
TN = {t: {} for t in T}
for t in T:
    hcl = V('L1.9.HC_DASAR', t, k='LANGSUNG') + V('L1.9.HC_KHUSUS', t, k='LANGSUNG')
    for r in RR:
        orang = hcl * V('L3.OPS74.PORSI_PERAN_E8', t, r=r)
        harian = V('L3.OPS74.HC_HARIAN_R_E8', t, r=r)
        js = V('L3.OPS74.JAM_SHIFT_E8', t, r=r)
        hadir = HK[t] - V('L3.OPS74.HARI_ABSEN_E8', t, r=r)
        reg = (orang + harian) * js * hadir
        kap = reg + V('L3.OPS74.JAM_LEMBUR_E8', t, r=r)
        jh = harian * js * hadir
        TN[t][r] = dict(orang=orang, harian=harian, js=js, hadir=hadir, reg=reg, kap=kap, jh=jh)

SD = {t: {} for t in T}
thr_b = {k: S0('L1.9.UTANG_THR', k=k) for k in K}; bon_b = {k: S0('L1.9.UTANG_BONUS', k=k) for k in K}
for t in T:
    nmon = int(t[-2:])
    for k in K:
        hc = V('L1.9.HC_DASAR', t, k=k) + V('L1.9.HC_KHUSUS', t, k=k)
        dasar = (V('L1.9.GAJI_POKOK', t, k=k) + V('L1.9.TUNJANGAN', t, k=k)) * IUPAH[t] * (1 + SK[t]['UPAH'])
        gaji = hc * dasar * (1 + V('L1.9.LEMBUR_PCT', t, k=k))
        jam = harian = F(0)
        if k == 'LANGSUNG':                                          # K-52
            jam = sum(TN[t][r]['jh'] for r in RR)
            harian = jam * V('L1.9.TARIF_JAM_HARIAN', t) * IUPAH[t] * (1 + SK[t]['UPAH'])
        thr = hc * dasar * V('L1.9.FAKTOR_THR', t, k=k) / 12
        bon = hc * dasar * V('L1.9.FAKTOR_BONUS', t, k=k) / 12
        def bp(tar, bat):
            tr = V(tar, t); bt = V(bat, t)
            return hc * (min(dasar, bt) if bt else dasar) * tr
        kes = bp('L1.9.TARIF_KES', 'L1.9.BATAS_KES'); jht = bp('L1.9.TARIF_JHT', 'L1.9.BATAS_JHT')
        jkk = bp('L1.9.TARIF_JKK', 'L1.9.BATAS_JKK'); jkm = bp('L1.9.TARIF_JKM', 'L1.9.BATAS_JKM')
        jp = bp('L1.9.TARIF_JP', 'L1.9.BATAS_JP')
        bpjs = kes + jht + jkk + jkm + jp
        thr_aw = thr_b[k]; thr_bayar = thr_aw + thr if nmon == V('L1.9.BULAN_THR', t) else F(0)
        thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]; bon_bayar = bon_aw + bon if nmon == V('L1.9.BULAN_BONUS', t) else F(0)
        bon_b[k] = bon_aw + bon - bon_bayar
        tot = gaji + harian + thr + bon + bpjs
        ug = (gaji + harian) * V('L1.9.HARI_BAYAR_GAJI', t) / DAYS[t]
        ub = bpjs * V('L1.9.HARI_BAYAR_BPJS', t) / DAYS[t]
        SD[t][k] = dict(hc=hc, dasar=dasar, gaji=gaji, jam=jam, harian=harian, thr=thr, bon=bon, kes=kes, jht=jht, jkk=jkk,
                        jkm=jkm, jp=jp, bpjs=bpjs, tot=tot, ug=ug, ub=ub, thr_aw=thr_aw, thr_bayar=thr_bayar,
                        thr_ak=thr_b[k], bon_aw=bon_aw, bon_bayar=bon_bayar, bon_ak=bon_b[k])

# ------------------------------------------------------------------ aset tetap register, sewa, prepaid (K-60..K-65)
AS = {}
for x in A:
    AS[x] = dict(tuj=V('L1.11.TUJUAN', '*', None, a=x), umur=V('L1.11.UMUR', '*', a=x), sisa=V('L1.11.NILAI_SISA', '*', a=x),
                 tgl=V('L1.11.TGL', '*', None, a=x), h0=S0('L1.11.HARGA', a=x), ak0=S0('L1.11.AKUM', a=x),
                 adp0=S0('L1.11.ADP', a=x), siap=V('L1.11.BULAN_SIAP', '*', None, a=x), lepas=V('L1.11.BULAN_LEPAS', '*', None, a=x))
FA = {t: {} for t in T}
for x in A:
    d0 = AS[x]; harga, akum, adp = d0['h0'], d0['ak0'], d0['adp0']
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=V('L1.11.CAPEX', t, a=x), peny=F(0), lepas_h=F(0),
                 lepas_ak=F(0), hasil=V('L1.11.HASIL_JUAL', t, a=x), laba=F(0), pindah=F(0))
        adp += d['capex']
        if d0['siap'] == t:
            d['pindah'] = adp; harga += adp; adp = F(0)
        if d0['lepas'] == t:
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum)
            harga, akum = F(0), F(0)
        else:
            start = d0['tgl'] or d0['siap']
            if harga > 0 and start and mi(start) <= mi(t) < mi(start) + d0['umur']:
                d['peny'] = (harga - d0['sisa']) / d0['umur']; akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=d0['tuj'])
        FA[t][x] = d
SW = dict(tuj=V('L1.12.TUJUAN_SEWA', '*', None, l=SEWA), mulai=V('L1.12.MULAI_SEWA', '*', None, l=SEWA),
          masa=V('L1.12.MASA_SEWA', '*', l=SEWA), disk=V('L1.12.DISKONTO', '*', l=SEWA))
SW['bayar'] = V('L1.12.BAYAR_SEWA', SW['mulai'], l=SEWA)
rs = SW['disk'] / 12
n_ = int(SW['masa'])
PV = SW['bayar'] * (1 - (1 + rs) ** (-n_)) / rs * (1 + rs)
LS = {}
liab, rou = S0('L1.12.LIAB_SEWA', l=SEWA), S0('L1.12.ROU', l=SEWA)
for t in T:
    d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0))
    if mi(SW['mulai']) <= mi(t) < mi(SW['mulai']) + n_:
        if t == SW['mulai']:
            d['tambah'] = PV; liab += PV; rou += PV
        else:
            d['bunga'] = liab * rs; liab += d['bunga']
        d['bayar'] = V('L1.12.BAYAR_SEWA', t, l=SEWA); liab -= d['bayar']
        d['peny'] = PV / n_; rou -= d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
    LS[t] = d
PP = {}
pre = S0('L1.12.PREPAID_SALDO'); pre_sisa = pre
MASA_MANFAAT = V('L1.12.MASA_MANFAAT', '*'); SISA_MASA = V('L1.12.SISA_MASA_AWAL', '*')
pre_bayar = {t: V('L1.12.PREPAID_BAYAR', t) for t in T}
for t in T:
    pembagi = SISA_MASA if SISA_MASA else MASA_MANFAAT
    am_awal = min(S0('L1.12.PREPAID_SALDO') / pembagi, pre_sisa)
    am_baru = sum((pre_bayar[tb] / MASA_MANFAAT for tb in T if pre_bayar[tb] and mi(tb) <= mi(t) < mi(tb) + MASA_MANFAAT), F(0))
    PP[t] = dict(awal=pre, bayar=pre_bayar[t], am_awal=am_awal, am_baru=am_baru, amort=am_awal + am_baru,
                 akhir=pre + pre_bayar[t] - am_awal - am_baru)
    pre_sisa -= am_awal; pre = PP[t]['akhir']
def peny_tuj(t, tuj):
    return sum(FA[t][x]['peny'] for x in A if AS[x]['tuj'] == tuj) + (LS[t]['peny'] if SW['tuj'] == tuj else 0)

# ================================================================== ENGINE E8 (implementasi)
# K-11 alat
AL = {t: {s: V('L3.OPS74.UNIT_ALAT_E8', t, s=s) * V('L3.OPS74.JAM_OPERASI_ALAT_E8', t, s=s) * HK[t]
          * (1 - V('L3.OPS74.HENTI_ALAT_PCT_E8', t, s=s)) for s in S} for t in T}
# K-12..K-16
REV8 = {t: {} for t in T}; VP = {t: {} for t in T}
for t in T:
    for p in P:
        for c in C:
            minta = V('L3.OPS74.PERMINTAAN_E8', t, p=p, c=c)
            tolak = V('L3.OPS74.TOLAK_UNIT_E8', t, p=p, c=c)
            vol = minta - tolak
            vols = vol * (1 + SK[t]['VOL'])
            vtt = V('L3.OPS74.VOL_TAK_TAGIH_E8', t, p=p, c=c)
            if c not in CE8: vols = vtt = F(0)                        # K-240: kanal engine lain nol
            harga = V('L3.OPS74.HARGA_E8', t, p=p, c=c); hs = harga * (1 + SK[t]['HARGA'])
            kot = vols * hs
            disk = kot * V('L3.OPS74.DISKON_PCT_E8', t, p=p, c=c)
            sla = (kot - disk) * V('L3.OPS74.POTONGAN_SLA_PCT_E8', t, p=p, c=c)
            REV8[t][(p, c)] = dict(minta=minta, tolak=tolak, vol=vol, vols=vols, vtt=vtt, harga=harga, hs=hs, kot=kot,
                                   disk=disk, sla=sla, neto=kot - disk - sla)
        tag = sum(REV8[t][(p, c)]['vols'] for c in C); tt = sum(REV8[t][(p, c)]['vtt'] for c in C)
        VP[t][p] = dict(tag=tag, tt=tt, kerja=tag + tt)
NETO8_C = {t: {c: sum(REV8[t][(p, c)]['neto'] for p in P) for c in C} for t in T}
VOL8_C = {t: {c: sum(REV8[t][(p, c)]['vols'] for p in P) for c in C} for t in T}

# K-20..K-22
JU = {t: {(p, r): V('L3.OPS74.JAM_UNIT_E8', t, p=p, r=r) for p in P for r in RR} for t in T}
ULANG = {t: {p: V('L3.OPS74.ULANG_PCT_E8', t, p=p) for p in P} for t in T}
QC = {t: {p: V('L3.OPS74.QC_PCT_E8', t, p=p) for p in P} for t in T}
TUNGGU = {t: {p: V('L3.OPS74.TUNGGU_PCT_E8', t, p=p) for p in P} for t in T}
JM = {}
for t in T:
    per_r = {}
    for r in RR:
        tag = sum(VP[t][p]['tag'] * JU[t][(p, r)] for p in P)
        tt = sum(VP[t][p]['tt'] * JU[t][(p, r)] for p in P)
        rv = sum(VP[t][p]['kerja'] * JU[t][(p, r)] * ULANG[t][p] for p in P)
        mt = sum(VP[t][p]['kerja'] * JU[t][(p, r)] * QC[t][p] for p in P)
        tg = sum(VP[t][p]['kerja'] * JU[t][(p, r)] * TUNGGU[t][p] for p in P)
        butuh = tag + tt + rv + mt + tg
        per_r[r] = dict(tag=tag, tt=tt, rv=rv, mt=mt, tg=tg, butuh=butuh, util=sdiv(butuh, TN[t][r]['reg']))
    penentu = max(RR, key=lambda r: per_r[r]['util'])
    upen = per_r[penentu]['util']
    butuh_tot = sum(per_r[r]['butuh'] for r in RR); kap_tot = sum(TN[t][r]['kap'] for r in RR)
    serap = min(F(1), sdiv(butuh_tot, kap_tot))
    jo = {p: VP[t][p]['kerja'] * sum(JU[t][(p, r)] for r in RR) * (1 + ULANG[t][p] + QC[t][p] + TUNGGU[t][p]) for p in P}
    ja = {p: VP[t][p]['kerja'] * sum(V('L3.OPS74.JAM_ALAT_UNIT_E8', t, p=p, s=s) for s in S) * (1 + ULANG[t][p]) for p in P}
    JM[t] = dict(r=per_r, penentu=penentu, upen=upen, butuh_tot=butuh_tot, kap_tot=kap_tot, serap=serap, jo=jo, ja=ja,
                 jo_tot=sum(jo.values()), ja_tot=sum(ja.values()))

# K-23..K-25 bahan
PK = {t: {(p, m): VP[t][p]['kerja'] * V('L3.OPS74.RESEP_E8', t, p=p, m=m) * (1 + ULANG[t][p])
          * (1 + V('L3.OPS74.SELISIH_PAKAI_E8', t, m=m)) for p in P for m in M} for t in T}
PAKAI_M = {t: {m: sum(PK[t][(p, m)] for p in P) for m in M} for t in T}
INV8 = {t: {} for t in T}
for m in M:
    su, sv = S0('L2.E8.STOK_UNIT', m=m), S0('L2.E8.SALDO_BAHAN', m=m)
    for i, t in enumerate(T):
        harga = (V('L3.OPS74.HARGA_LOKAL_E8', t, m=m) + V('L3.OPS74.HARGA_USD_E8', t, m=m) * KURS[t]) * (1 + SK[t]['BAHAN'])
        pakai = PAKAI_M[t][m]; pakai_n = PAKAI_M[nxt(i)][m]
        target = pakai_n * V('L3.OPS74.DIO_BAHAN_E8', t, m=m) / DAYS[t]
        beli = max(F(0), pakai + target - su)
        akhir = su + beli - pakai
        beli_rp = beli * harga
        avg = sdiv(sv + beli_rp, su + beli)
        nilai_pakai = pakai * avg
        ev = sv + beli_rp - nilai_pakai
        INV8[t][m] = dict(su=su, sv=sv, harga=harga, pakai=pakai, pakai_n=pakai_n, target=target, beli=beli, akhir=akhir,
                          beli_rp=beli_rp, avg=avg, nilai_pakai=nilai_pakai, ev=ev)
        su, sv = akhir, ev
BB = {t: {(p, m): PK[t][(p, m)] * INV8[t][m]['avg'] for p in P for m in M} for t in T}

# K-26, K-27, K-15
DL = {t: {} for t in T}
for t in T:
    I = IINF[t]
    for p in P:
        dinas = VP[t][p]['kerja'] * V('L3.OPS74.DINAS_UNIT_E8', t, p=p) * V('L3.OPS74.TARIF_DINAS_E8', t, p=p) * I
        # K-15 rev 10: hanya perjalanan untuk unit yang ditagih
        ptag = V('L3.OPS74.TAGIH_DINAS_PCT_E8', t, p=p); ftag = sdiv(VP[t][p]['tag'], VP[t][p]['kerja'])
        DL[t][p] = dict(dinas=dinas, ptag=ptag, ftag=ftag, tagih=dinas * ptag * ftag,
                        sub=VP[t][p]['kerja'] * V('L3.OPS74.SUBKON_UNIT_E8', t, p=p) * I,
                        lain=V('L3.OPS74.BIAYA_LAIN_E8', t, p=p), bahan=sum(BB[t][(p, m)] for m in M))

# K-19
KT = {t: {} for t in T}
ak_prev = {c: S0('L2.E8.ASET_BELUM_TAGIH', c=c) for c in C}; lk_prev = {c: S0('L2.E8.PDPT_MUKA', c=c) for c in C}
for t in T:
    for c in C:
        neto = NETO8_C[t][c]
        ak = neto * V('L3.OPS74.HARI_BELUM_TAGIH_E8', t, c=c) / DAYS[t]
        um = V('L3.OPS74.UM_KONTRAK_TERIMA_E8', t, c=c)
        diakui = min(lk_prev[c] + um, neto)
        lk = lk_prev[c] + um - diakui
        tagihan = neto - (ak - ak_prev[c]) - diakui
        KT[t][c] = dict(neto=neto, ak0=ak_prev[c], ak=ak, um=um, lk0=lk_prev[c], diakui=diakui, lk=lk, tagihan=tagihan,
                        dasar=tagihan * (1 - PINT8[t][c]),                      # butir 7: dasar piutang
                        dasar_ppn=(tagihan + um) * (1 - PINT8[t][c]))           # butir 6: dasar PPN (rev 10)
        ak_prev[c] = ak; lk_prev[c] = lk

# K-28
DV = {}
saldo = S0('L2.E8.SALDO_PENGEMBANGAN')
DV_AWAL = saldo; dv_sisa = saldo
SISA_DV = V('L2.E8.SISA_MASA_PENGEMBANGAN', '*')     # kosong = saldo pembuka tidak diamortisasi (rev 10)
MASA_DV = V('L3.OPS74.MASA_AMORT_PENGEMBANGAN_E8', '*')
for t in T:
    pk = V('L3.OPS74.PORSI_KAPITAL_E8', t)
    dasar_k = (SD[t]['TIDAK_LANGSUNG']['tot'] + SD[t]['STAF_PABRIK']['tot']) * PB8[t]
    DV[t] = dict(pk=pk, dasar=dasar_k, kap=dasar_k * pk)
for t in T:
    cic = [(tb, DV[tb]['kap'] / MASA_DV) for tb in T if MASA_DV and mi(tb) <= mi(t) < mi(tb) + MASA_DV]
    am_awal = min(DV_AWAL / SISA_DV, dv_sisa) if SISA_DV else F(0); dv_sisa -= am_awal
    amort = sum((x for _, x in cic), F(0)) + am_awal; s0 = saldo; saldo = saldo + DV[t]['kap'] - amort
    DV[t].update(cic=cic, am_awal=am_awal, amort=amort, s0=s0, saldo=saldo)

# K-29..K-37
G1, G2, G3, G4, G5, G6, G7, G8, G9, G10 = G8_
POOL8_ID = {G4: 'POOL_PEML_ALAT', G5: 'POOL_KENDARAAN', G6: 'POOL_LISENSI', G7: 'POOL_UTIL_OPS', G8: 'POOL_ASURANSI_OPS',
            G9: 'POOL_PELATIHAN', G10: 'POOL_PEML_FASILITAS'}
POOL8_BASIS = {G1: 'orang', G2: 'orang', G3: 'alat', G4: 'alat', G5: 'orang', G6: 'unit', G7: 'alat', G8: 'orang', G9: 'orang',
               G10: 'luas'}
TARIF8 = {G4: ('L2.E8.POOL_PEML_ALAT_TARIF', 'alat'), G5: ('L2.E8.POOL_KENDARAAN_TARIF', 'orang'),
          G7: ('L2.E8.POOL_UTIL_OPS_TARIF', 'alat')}
CO8 = {t: {} for t in T}
for t in T:
    I = IINF[t]; j = JM[t]; pk = DV[t]['pk']; en = 1 + SK[t]['ENERGI']
    pool = {G1: SD[t]['TIDAK_LANGSUNG']['tot'] * PB8[t] * (1 - pk), G2: SD[t]['STAF_PABRIK']['tot'] * PB8[t] * (1 - pk),
            G3: peny_tuj(t, 'PABRIK') * PB8[t]}
    for g, nm in POOL8_ID.items():
        pool[g] = V('L3.OPS74.' + nm + '_DASAR_E8', t) * I * (en if g == G7 else 1)
    bas = {'orang': j['jo'], 'alat': j['ja'], 'unit': {p: VP[t][p]['kerja'] for p in P},
           'luas': {p: V('L3.OPS74.LUAS_JASA_E8', t, p=p) for p in P}}
    sb = {k_: sum(v_.values()) for k_, v_ in bas.items()}
    gerak = {g: V(TARIF8[g][0], t) * sb[TARIF8[g][1]] * I * (en if g == G7 else 1) for g in TARIF8}
    gerak_p = {(g, p): (gerak[g] * bas[TARIF8[g][1]][p] / sb[TARIF8[g][1]] if sb[TARIF8[g][1]] else F(0)) for g in TARIF8 for p in P}
    gerak_tot = sum(gerak.values())
    fs = min(F(1), JM[t]['upen'] / V('L3.OPS74.KAP_NORMAL_E8', t))
    var = {g: pool[g] * V('L3.OPS74.POOL_VAR_PCT_E8', t, g=g) for g in G8_}
    tet = {g: pool[g] - var[g] for g in G8_}
    serap_ = {g: tet[g] * fs for g in G8_}
    idle = sum(tet[g] - serap_[g] for g in G8_)
    alok = {p: {} for p in P}
    for g in G8_:
        bsum = sb[POOL8_BASIS[g]]
        if bsum:
            for p in P: alok[p][g] = (var[g] + serap_[g]) * bas[POOL8_BASIS[g]][p] / bsum
        else:
            for p in P: alok[p][g] = F(0)
            idle += var[g] + serap_[g]
    sdm_l = SD[t]['LANGSUNG']['tot'] * PB8[t]
    upah_serap = sdm_l * j['serap']; bench = sdm_l * (1 - j['serap'])
    for p in P:
        upah = upah_serap * j['jo'][p] / j['jo_tot']
        ovh_alok = sum(alok[p].values()); og = sum(gerak_p[(g, p)] for g in TARIF8)
        d = DL[t][p]
        hpp = d['bahan'] + upah + d['dinas'] + d['sub'] + d['lain'] + ovh_alok + og
        CO8[t][p] = dict(upah=upah, alok=alok[p], ovh_alok=ovh_alok, ovh_gerak=og, ovh=ovh_alok + og, hpp=hpp)
    hpp8 = sum(CO8[t][p]['hpp'] for p in P) + idle + bench + DV[t]['amort']      # varians nol (K-36)
    internal8 = sum(NETO8_C[t][c] * PINT8[t][c] for c in C)
    dinas = sum(DL[t][p]['dinas'] for p in P); sub = sum(DL[t][p]['sub'] for p in P); blain = sum(DL[t][p]['lain'] for p in P)
    pool_tunai = sum(pool[g] for g in G8_[3:]) + gerak_tot
    CO8[t]['_'] = dict(pool=pool, gerak=gerak, gerak_p=gerak_p, gerak_tot=gerak_tot, var=var, tet=tet, serap=serap_, idle=idle,
                       fs=fs, sdm_l=sdm_l, upah_serap=upah_serap, bench=bench, sb=sb, hpp=hpp8,
                       internal=internal8, dinas=dinas, sub=sub, blain=blain, pool_tunai=pool_tunai,
                       ovh_tunai=pool_tunai + dinas + sub + blain,
                       jual=sum(V('L3.OPS74.BEBAN_JUAL_LAIN_E8', t, c=c) for c in C),
                       umd=dinas * V('L3.OPS74.HARI_UM_DINAS_E8', t) / DAYS[t],
                       beli=sum(INV8[t][m]['beli_rp'] for m in M), pers=sum(INV8[t][m]['ev'] for m in M),
                       tagih_dinas=sum(DL[t][p]['tagih'] for p in P))

# ================================================================== ENGINE E10 (langganan)
def v10(nm, per, **kw): return V('L3.OPS74.' + nm + '_E10', per, **kw)
UMUR = {o: v10('UMUR_PELANGGAN', '*', o=o) for o in O}
# K-215a harga hasil alokasi per paket dan perangkat (pembagi dihitung untuk setiap pasangan)
def harga_alok(t, o, v):
    ssp_v = v10('SSP_PERANGKAT', t, v=v); ssp_o = v10('SSP_BERULANG', t, o=o)
    return (v10('BAYAR_PERANGKAT', t, o=o, v=v) + v10('KOMITMEN_KONTRAK', t, o=o)) * ssp_v / (ssp_v + ssp_o)

E = {t: {} for t in T}
st10 = dict(pel={oc: S0('L2.E10.PEL_AKHIR', o=oc[0], c=oc[1]) for oc in OC},
            lis={oc: S0('L2.E10.LIS_TERPASANG', o=oc[0], c=oc[1]) for oc in OC},
            bundel={oc: S0('L2.E10.ASET_BUNDEL', o=oc[0], c=oc[1]) for oc in OC},
            akt={oc: S0('L2.E10.SALDO_AKTIVASI', o=oc[0], c=oc[1]) for oc in OC},
            muka={oc: S0('L2.E10.SALDO_MUKA', o=oc[0], c=oc[1]) for oc in OC},
            blm={oc: S0('L2.E10.ASET_BELUM_TAGIH', o=oc[0], c=oc[1]) for oc in OC},
            kom={oc: S0('L2.E10.ASET_KOMISI', o=oc[0], c=oc[1]) for oc in OC})
for t in T:
    sk = SK[t]; D = DAYS[t]
    for (o, c) in OC:
        own = c in CE10
        pel0 = st10['pel'][(o, c)]
        baru = v10('PEL_BARU', t, o=o, c=c) * (1 + sk['VOL']) if own else F(0)
        churn = pel0 * v10('CHURN_PCT', t, o=o)
        pel = pel0 + baru - churn
        tagih = pel0 - churn + baru * v10('PORSI_AKTIF_BARU', t, o=o)
        arpu = v10('ARPU', t, o=o, c=c) * (1 + sk['HARGA'])
        tetap = tagih * arpu if own else F(0)
        # K-213 jenjang
        vpel = v10('VOL_PEL', t, o=o, c=c) if own else F(0)
        tag_pel = F(0); jen = {}
        for tj in TJ_:
            bb = v10('BATAS_BAWAH', t, o=o, t=tj); ba = v10('BATAS_ATAS', t, o=o, t=tj)
            sat = max(F(0), (min(vpel, ba) if ba else vpel) - bb)
            jen[tj] = sat; tag_pel += sat * v10('TARIF_JENJANG', t, o=o, t=tj)
        tag_pel *= (1 + sk['HARGA'])
        pakai = tagih * tag_pel
        vol_tag = tagih * vpel
        # K-214
        diskon = (tetap + pakai) * v10('DISKON_PCT', t, o=o, c=c)
        menit = max(F(0), v10('MENIT_HENTI', t, o=o) - v10('MENIT_TARGET', t, o=o))
        sla = menit * v10('TARIF_KREDIT', t, o=o) * tagih if own else F(0)
        komp = vol_tag * v10('KOMPENSASI_UNIT', t, o=o, c=c)
        # K-215
        lis_baru = v10('LIS_BARU', t, o=o, c=c) * (1 + sk['VOL']) if own else F(0)
        hl = v10('HARGA_LISENSI', t, o=o, c=c) * (1 + sk['HARGA'])
        pdpt_lis = lis_baru * hl
        lis0 = st10['lis'][(o, c)]; lis = lis0 + lis_baru
        pemel = lis0 * hl * v10('PORSI_PEMELIHARAAN', t, o=o) / 12 if own else F(0)
        # K-215a
        bund = {v: baru * v10('PERANGKAT_BARU', t, o=o, v=v) * v10('PORSI_DIJUAL', t, v=v) for v in VV}
        halok = {v: harga_alok(t, o, v) for v in VV}
        pdpt_pr = sum(bund[v] * halok[v] for v in VV)
        pr_tagih = sum(bund[v] * v10('BAYAR_PERANGKAT', t, o=o, v=v) for v in VV)
        b0 = st10['bundel'][(o, c)]; realis = b0 / UMUR[o]
        bundel = b0 + pdpt_pr - pr_tagih - realis
        # K-215b
        akt_tagih = baru * v10('BIAYA_AKTIVASI', t, o=o, c=c)
        a0 = st10['akt'][(o, c)]; akt_pdpt = a0 / UMUR[o]; akt = a0 + akt_tagih - akt_pdpt
        # K-216, K-220
        berulang = tetap + pakai - diskon - sla - realis
        pp = v10('PORSI_PRABAYAR', t, o=o)
        m0 = st10['muka'][(o, c)]
        diakui_mk = berulang * pp
        kedal = m0 * v10('PORSI_KEDALUWARSA', t, o=o)
        target = diakui_mk * v10('HARI_MUKA', t, o=o) / D
        kas_mk = max(F(0), target - m0 + diakui_mk + kedal)
        muka = m0 + kas_mk - diakui_mk - kedal
        kotor = tetap + pakai + komp + pdpt_lis + pemel + pdpt_pr + akt_pdpt + kedal
        neto = kotor - diskon - sla - realis
        # K-221
        pasca = berulang * (1 - pp) + komp
        bl0 = st10['blm'][(o, c)]; blm = pasca * v10('HARI_BELUM_TAGIH', t, o=o) / D
        # K-222
        tagihan = neto - diakui_mk - kedal - (blm - bl0) + (akt - a0) - (bundel - b0)
        # K-223
        kom_kap = baru * v10('KOMISI_UNIT', t, o=o, c=c)
        k0 = st10['kom'][(o, c)]; kom_am = k0 / UMUR[o]; kom = k0 + kom_kap - kom_am
        kom_perp = pel0 * v10('PORSI_PERPANJANG', t, o=o) * v10('KOMISI_PERP_UNIT', t, o=o) if own else F(0)
        # K-224
        pung = kotor * v10('PUNGUTAN_PCT', t, c=c)
        E[t][(o, c)] = dict(pel0=pel0, baru=baru, churn=churn, pel=pel, tagih=tagih, arpu=arpu, tetap=tetap, vpel=vpel, jen=jen,
                            tag_pel=tag_pel, pakai=pakai, vol_tag=vol_tag, diskon=diskon, menit=menit, sla=sla, komp=komp,
                            lis_baru=lis_baru, hl=hl, pdpt_lis=pdpt_lis, lis0=lis0, lis=lis, pemel=pemel, bund=bund,
                            halok=halok, pdpt_pr=pdpt_pr, pr_tagih=pr_tagih, b0=b0, realis=realis, bundel=bundel,
                            akt_tagih=akt_tagih, a0=a0, akt_pdpt=akt_pdpt, akt=akt, berulang=berulang, pp=pp, m0=m0,
                            diakui_mk=diakui_mk, kedal=kedal, target=target, kas_mk=kas_mk, muka=muka, kotor=kotor, neto=neto,
                            pasca=pasca, bl0=bl0, blm=blm, tagihan=tagihan, kom_kap=kom_kap, k0=k0, kom_am=kom_am, kom=kom,
                            kom_perp=kom_perp, pung=pung)
    for key, fld in [('pel', 'pel'), ('lis', 'lis'), ('bundel', 'bundel'), ('akt', 'akt'), ('muka', 'muka'), ('blm', 'blm'),
                     ('kom', 'kom')]:
        st10[key] = {oc: E[t][oc][fld] for oc in OC}

TAGIH_O = {t: {o: sum(E[t][(o, c)]['tagih'] for c in C) for o in O} for t in T}
BARU_O = {t: {o: sum(E[t][(o, c)]['baru'] for c in C) for o in O} for t in T}
NETO10_C = {t: {c: sum(E[t][(o, c)]['neto'] for o in O) for c in C} for t in T}

# K-224 utang pungutan
PUNG = {}
for t in T:
    tot = sum(E[t][oc]['pung'] for oc in OC)
    PUNG[t] = dict(tot=tot, saldo=tot * v10('HARI_BAYAR_PUNGUTAN', t) / DAYS[t])

# K-228 perangkat
DEV = {t: {} for t in T}
dijual_t = {t: {} for t in T}
for t in T:
    for v in VV:
        keb = sum(BARU_O[t][o] * v10('PERANGKAT_BARU', t, o=o, v=v) for o in O)
        pj = v10('PORSI_DIJUAL', t, v=v)
        dijual_t[t][v] = (keb, keb * pj, keb * (1 - pj))
for v in VV:
    su, sv = S0('L2.E10.STOK_UNIT', v=v), S0('L2.E10.SALDO_PERANGKAT', v=v)
    nb = S0('L2.E10.ASET_PERANGKAT', v=v)
    for i, t in enumerate(T):
        keb, jual, pasang = dijual_t[t][v]
        harga = (v10('HARGA_LOKAL', t, v=v) + v10('HARGA_USD', t, v=v) * KURS[t]) * (1 + SK[t]['BAHAN'])
        jual_n = dijual_t[nxt(i)][v][1]
        target = jual_n * v10('DIO_PERANGKAT', t, v=v) / DAYS[t]
        beli = max(F(0), jual + target - su); beli_rp = beli * harga
        avg = sdiv(sv + beli_rp, su + beli)
        hpp = jual * avg
        akhir = su + beli - jual; ev = sv + beli_rp - hpp
        peng = pasang * v10('HARGA_PASANG', t, v=v) * (1 + SK[t]['BAHAN'])
        peny = nb / v10('UMUR_PERANGKAT', t, v=v)
        nb_ak = nb + peng - peny
        DEV[t][v] = dict(keb=keb, jual=jual, pasang=pasang, harga=harga, jual_n=jual_n, target=target, su=su, sv=sv, beli=beli,
                         beli_rp=beli_rp, avg=avg, hpp=hpp, akhir=akhir, ev=ev, peng=peng, nb0=nb, peny=peny, nb=nb_ak)
        su, sv, nb = akhir, ev, nb_ak

# K-229 biaya per pemakaian dan dukungan, K-229a pasokan
BP = {t: {} for t in T}
for t in T:
    for o in O:
        pk_ = sum(v10('PAKAI_BIAYA', t, o=o, y=y) * v10('HARGA_BIAYA', t, y=y) for y in Y) * (1 + SK[t]['BAHAN'])
        BP[t][o] = dict(per_pel=pk_, pakai=TAGIH_O[t][o] * pk_,
                        dukung=TAGIH_O[t][o] * v10('TIKET_PER_PEL', t, o=o) * v10('BIAYA_TIKET', t, o=o) * IINF[t],
                        jenis={y: TAGIH_O[t][o] * v10('PAKAI_BIAYA', t, o=o, y=y) * v10('HARGA_BIAYA', t, y=y)
                               * (1 + SK[t]['BAHAN']) for y in Y})
PAS = {t: dict(vol=v10('VOL_DISTRIBUSI', t), unit=v10('BIAYA_PASOKAN_UNIT', t)) for t in T}
for t in T: PAS[t]['biaya'] = PAS[t]['vol'] * PAS[t]['unit']

# K-229b tenaga teknologi, K-229c perangkat lunak
TK = {}
dev, siap = S0('L2.E10.ASET_PL_DEV'), S0('L2.E10.ASET_PL_SIAP')
for t in T:
    biaya = SD[t]['LANGSUNG']['tot'] * PB10[t]
    jop = v10('JAM_OPERASI', t); jf = {h: v10('JAM_FASE', t, h=h) for h in H}
    rate = biaya / (jop + sum(jf.values()))
    kap = {h: jf[h] * rate * v10('PORSI_KAPITAL', t, h=h) for h in H}
    rd_ = {h: jf[h] * rate * (1 - v10('PORSI_KAPITAL', t, h=h)) for h in H}
    kap_t = sum(kap.values()); rd_t = sum(rd_.values())
    ops = biaya - kap_t - rd_t
    rilis = (dev + kap_t) * v10('PORSI_RILIS', t)
    amort = siap / v10('UMUR_MANFAAT', t)
    TK[t] = dict(biaya=biaya, jop=jop, jf=jf, rate=rate, kap=kap, rd=rd_, kap_t=kap_t, rd_t=rd_t, ops=ops, dev0=dev, siap0=siap,
                 rilis=rilis, amort=amort, dev=dev + kap_t - rilis, siap=siap + rilis - amort)
    dev, siap = TK[t]['dev'], TK[t]['siap']

# K-229d garansi, provisi kontrak merugi
GR = {}
gar, rug = S0('L2.E10.SALDO_GARANSI'), S0('L2.E10.PROVISI_RUGI')
for t in T:
    beban_o = {o: sum(E[t][(o, c)]['pdpt_lis'] + E[t][(o, c)]['pdpt_pr'] for c in C) * v10('GARANSI_PCT', t, o=o) for o in O}
    klaim = gar * v10('PORSI_SELESAI_GARANSI', t)
    tambah = v10('BEBAN_RUGI_KONTRAK', t); pakai_ = v10('PAKAI_RUGI_KONTRAK', t)
    GR[t] = dict(beban_o=beban_o, beban=sum(beban_o.values()), gar0=gar, klaim=klaim, gar=gar + sum(beban_o.values()) - klaim,
                 rug0=rug, tambah=tambah, pakai=pakai_, rug=rug + tambah - pakai_)
    gar, rug = GR[t]['gar'], GR[t]['rug']

# K-230..K-237 kapasitas, pool, beban pokok E10
Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8 = G10_
POOL10_BASIS = {Q1: 'orang', Q2: 'orang', Q3: 'orang', Q4: 'server', Q5: 'server', Q6: 'orang', Q7: 'pel', Q8: 'server'}
CO10 = {}
for t in T:
    I = IINF[t]; en = 1 + SK[t]['ENERGI']
    beban_w = {w: sum(TAGIH_O[t][o] * v10('MUATAN_PEL', t, o=o) * v10('PORSI_SEGMEN', t, o=o, w=w) for o in O) for w in W}
    kap_w = {w: v10('KAP_JARINGAN', t, w=w) for w in W}
    util_w = {w: sdiv(beban_w[w], kap_w[w]) for w in W}
    wpen = max(W, key=lambda w: util_w[w]); upen = util_w[wpen]
    fs = min(F(1), upen / v10('KAP_NORMAL', t))
    pool = {Q1: TK[t]['ops'], Q2: SD[t]['TIDAK_LANGSUNG']['tot'] * PB10[t], Q3: SD[t]['STAF_PABRIK']['tot'] * PB10[t],
            Q4: peny_tuj(t, 'PABRIK') * PB10[t], Q5: v10('POOL_PUSAT_DATA_DASAR', t) * I * en,
            Q6: v10('POOL_KEAMANAN_DASAR', t) * I, Q7: v10('POOL_PEML_PLATFORM_DASAR', t) * I,
            Q8: v10('POOL_ASURANSI_DASAR', t) * I}
    bas = {'orang': {o: v10('JAM_ORANG_PLAN', t, o=o) for o in O}, 'server': {o: v10('JAM_MESIN_PLAN', t, o=o) for o in O},
           'pel': {o: TAGIH_O[t][o] for o in O}}
    sb = {k_: sum(x.values()) for k_, x in bas.items()}
    gerak = {Q5: V('L2.E10.POOL_PUSAT_DATA_TARIF', t) * sb['server'] * I * en, Q7: V('L2.E10.POOL_PEML_PLATFORM_TARIF', t) * sb['pel'] * I}
    gbas = {Q5: 'server', Q7: 'pel'}
    gerak_p = {(g, o): (gerak[g] * bas[gbas[g]][o] / sb[gbas[g]] if sb[gbas[g]] else F(0)) for g in gerak for o in O}
    var = {g: pool[g] * V('L3.OPS74.POOL_VAR_PCT_E10', t, g=g) for g in G10_}
    tet = {g: pool[g] - var[g] for g in G10_}
    srp = {g: tet[g] * fs for g in G10_}
    idle = sum(tet[g] - srp[g] for g in G10_)
    alok = {o: {} for o in O}
    for g in G10_:
        bsum = sb[POOL10_BASIS[g]]
        for o in O: alok[o][g] = (var[g] + srp[g]) * bas[POOL10_BASIS[g]][o] / bsum if bsum else F(0)
        if not bsum: idle += var[g] + srp[g]
    ovh = {o: sum(alok[o].values()) + sum(gerak_p[(g, o)] for g in gerak) for o in O}
    pung_o = {o: sum(E[t][(o, c)]['pung'] for c in C) for o in O}
    hppl = {o: BP[t][o]['pakai'] + BP[t][o]['dukung'] + ovh[o] + pung_o[o] + GR[t]['beban_o'][o] for o in O}
    hpp_pr = sum(DEV[t][v]['hpp'] for v in VV); peny_pr = sum(DEV[t][v]['peny'] for v in VV)
    hpp10 = (sum(hppl.values()) + hpp_pr + PAS[t]['biaya'] + TK[t]['amort'] + peny_pr + idle + GR[t]['tambah'])
    pool_tunai = sum(pool[g] for g in G10_[4:]) + sum(gerak.values())
    bpd = sum(BP[t][o]['pakai'] + BP[t][o]['dukung'] for o in O)
    CO10[t] = dict(beban_w=beban_w, kap_w=kap_w, util_w=util_w, wpen=wpen, upen=upen, fs=fs, pool=pool, bas=bas, sb=sb,
                   gerak=gerak, gerak_p=gerak_p, var=var, tet=tet, srp=srp, idle=idle, alok=alok, ovh=ovh, pung_o=pung_o,
                   hppl=hppl, hpp_pr=hpp_pr, peny_pr=peny_pr, hpp=hpp10, pool_tunai=pool_tunai, bpd=bpd,
                   ovh_tunai=pool_tunai + bpd,
                   beli=sum(DEV[t][v]['beli_rp'] for v in VV), peng=sum(DEV[t][v]['peng'] for v in VV),
                   pers=sum(DEV[t][v]['ev'] for v in VV), nb_pr=sum(DEV[t][v]['nb'] for v in VV),
                   kom_am=sum(E[t][oc]['kom_am'] for oc in OC), kom_perp=sum(E[t][oc]['kom_perp'] for oc in OC),
                   kom_kap=sum(E[t][oc]['kom_kap'] for oc in OC),
                   kas_mk=sum(E[t][oc]['kas_mk'] for oc in OC),
                   internal=sum(NETO10_C[t][c] * PINT10[t][c] for c in C))

# ================================================================== LAPORAN (lapis umum)
GA_ITEMS = ['SEWA_KANTOR', 'UTIL_KANTOR', 'KOMUNIKASI', 'ATK', 'PERJALANAN', 'PROFESIONAL', 'IZIN', 'ASURANSI', 'TI',
            'PEML_KANTOR', 'REPRESENTASI', 'SUMBANGAN', 'BANK', 'LAIN_UMUM']
R = {}
st = dict(kas=S0('L1.15.KAS'), piut={c: S0('L1.14.PIUTANG', c=c) for c in C}, ckpn={c: S0('L1.14.CKPN_SALDO', c=c) for c in C},
          akr=S0('L1.12.AKRUAL'), ub=S0('L1.14.UTANG_BAHAN'), ul=S0('L1.14.UTANG_LAIN'), imb=S0('L1.9.LIAB_IMBALAN'),
          ppn=S0('L1.13.SALDO_PPN'), pph=S0('L1.13.UTANG_PPH'), ki=S0('L1.12.PINJAMAN', f=FAS[0]), rk=S0('L1.12.PINJAMAN', f=FAS[1]),
          modal=S0('L1.13.MODAL'), sl=S0('L1.13.SALDO_LABA'), prov=S0('L1.12.PROVISI'), pt=S0('L1.13.PAJAK_TANGGUHAN_SALDO'),
          oci=S0('L1.13.AKUM_OCI'), umpk=S0('L1.14.UM_PEMASOK'), umpl=sum(S0('L1.14.UM_PELANGGAN', c=c) for c in C),
          lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0))

def bs_open():
    piut = sum(st['piut'].values()); ck = sum(st['ckpn'].values())
    pers = sum(S0('L2.E8.SALDO_BAHAN', m=m) for m in M) + sum(S0('L2.E10.SALDO_PERANGKAT', v=v) for v in VV)
    lain_e = (sum(S0('L2.E8.ASET_BELUM_TAGIH', c=c) for c in C) + S0('L2.E8.UM_DINAS')
              + sum(st10_0['blm'].values()) + sum(st10_0['bundel'].values()) + sum(st10_0['kom'].values()))
    mka = piut - ck + pers + lain_e + st['umpk'] + S0('L1.12.PREPAID_SALDO')
    liab_e = (sum(S0('L2.E8.PDPT_MUKA', c=c) for c in C) + sum(st10_0['muka'].values())
              + sum(st10_0['akt'].values()) + S0('L2.E10.SALDO_PUNGUTAN') + S0('L2.E10.SALDO_GARANSI') + S0('L2.E10.PROVISI_RUGI'))
    mkl = (st['ub'] + st['ul'] + st['umpl'] + st['akr'] + sum(S0('L1.9.UTANG_THR', k=k) for k in K)
           + sum(S0('L1.9.UTANG_GAJI', k=k) for k in K) + sum(S0('L1.9.UTANG_BPJS', k=k) for k in K)
           + sum(S0('L1.9.UTANG_BONUS', k=k) for k in K) + st['imb'] + st['pph'] + st['ppn'] + st['prov'] + liab_e)
    fa = sum(AS[x]['h0'] - AS[x]['ak0'] + AS[x]['adp0'] for x in A) + S0('L1.12.ROU', l=SEWA)
    fe = (S0('L2.E10.ASET_PL_DEV') + S0('L2.E10.ASET_PL_SIAP') + sum(S0('L2.E10.ASET_PERANGKAT', v=v) for v in VV)
          + S0('L2.E8.SALDO_PENGEMBANGAN'))
    aset = st['kas'] + mka + fa + fe + st['pt']
    liab = mkl + st['ki'] + st['rk'] + S0('L1.12.LIAB_SEWA', l=SEWA)
    return dict(mka=mka, mkl=mkl, aset=aset, liab=liab, ek=st['modal'] + st['sl'] + st['oci'])
st10_0 = dict(blm={oc: S0('L2.E10.ASET_BELUM_TAGIH', o=oc[0], c=oc[1]) for oc in OC},
              bundel={oc: S0('L2.E10.ASET_BUNDEL', o=oc[0], c=oc[1]) for oc in OC},
              kom={oc: S0('L2.E10.ASET_KOMISI', o=oc[0], c=oc[1]) for oc in OC},
              muka={oc: S0('L2.E10.SALDO_MUKA', o=oc[0], c=oc[1]) for oc in OC},
              akt={oc: S0('L2.E10.SALDO_AKTIVASI', o=oc[0], c=oc[1]) for oc in OC})
OPEN = bs_open()
prev = dict(mka=OPEN['mka'], mkl=OPEN['mkl'])
TPPN = V('L1.13.TARIF_PPN', '*'); PMASUK = V('L1.13.PORSI_PPN_MASUKAN', '*'); TPPH = V('L1.13.TARIF_PPH', '*')

for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]; c8 = CO8[t]['_']; c10 = CO10[t]
    neto8 = sum(NETO8_C[t].values()); neto10 = sum(NETO10_C[t].values())
    internal = c8['internal'] + c10['internal']                               # K-242
    tagih_dinas = c8['tagih_dinas']
    pend = neto10 + neto8 + tagih_dinas - internal
    hpp = c10['hpp'] + c8['hpp'] - internal
    # beban penjualan (K-40..K-44)
    unit_c = {c: sum(E[t][(o, c)]['tagih'] for o in O) + VOL8_C[t][c] for c in C}
    kirim = sum(unit_c[c] * V('L1.8.KIRIM_UNIT', t, c=c) for c in C)
    neto_c = {c: NETO10_C[t][c] + NETO8_C[t][c] for c in C}
    komisi = sum(neto_c[c] * V('L1.8.KOMISI_PCT', t, c=c) for c in C)
    promosi = V('L1.8.PROMOSI_DASAR', t) * I
    listing = sum(V('L1.8.LISTING', t, c=c) for c in C)
    jual_e = c8['jual'] + c10['kom_am'] + c10['kom_perp']
    dasar_piut = {c: sum(E[t][(o, c)]['tagihan'] for o in O) * (1 - PINT10[t][c]) + KT[t][c]['dasar'] for c in C}
    dasar_ppn = {c: sum(E[t][(o, c)]['tagihan'] + E[t][(o, c)]['kas_mk'] for o in O) * (1 - PINT10[t][c])
                 + KT[t][c]['dasar_ppn'] for c in C}
    piut = {c: dasar_piut[c] * (1 + V('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN) * V('L1.14.DSO', t, c=c) / D for c in C}
    ckpn = {c: piut[c] * V('L1.14.CKPN_PCT', t, c=c) for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = peny_tuj(t, 'JUAL')
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + jual_e
    # beban umum (K-45)
    ga = {g: sum(V('L1.10.' + g + '_DASAR', t, d=d) for d in DEPT) * I for g in GA_ITEMS}
    ga_tot = sum(ga.values())
    peny_umum = peny_tuj(t, 'UMUM')
    imbal = V('L1.9.IMBALAN_KERJA', t)
    bersama = V('L1.18.BIAYA_BERSAMA', t) * V('L1.18.PORSI_ENTITAS', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + imbal + PP[t]['amort'] + bersama
    # lain-lain, keuangan (K-100)
    laba_lepas = sum(FA[t][x]['laba'] for x in A)
    prov_b = V('L1.12.PROVISI_BEBAN', t); prov_p = V('L1.12.PROVISI_PAKAI', t)
    lainin = V('L1.15.LAIN_LAIN', t)
    lain = laba_lepas + lainin - prov_b - TK[t]['rd_t']
    ebit = pend - hpp - bj - bu + lain
    peny_reg = sum(FA[t][x]['peny'] for x in A)
    peny_tot = peny_reg + LS[t]['peny'] + TK[t]['amort'] + c10['peny_pr'] + DV[t]['amort']     # K-101
    bunga_ki = st['ki'] * V('L1.12.BUNGA_PCT', t, f=FAS[0]) / 12
    bunga_rk = st['rk'] * V('L1.12.BUNGA_PCT', t, f=FAS[1]) / 12
    pbunga = V('L1.15.PDPT_BUNGA', t)
    keu = bunga_ki + bunga_rk + LS[t]['bunga'] - pbunga
    lsp = ebit - keu
    # pajak (K-83..K-87)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += V('L1.13.KOREKSI', t)
    pkp = st['lsp_ytd'] + st['kor_ytd'] - V('L1.13.RUGI_FISKAL_AWAL', t)
    pph_ytd = max(F(0), pkp) * TPPH
    pph_ytd0 = st['pph_ytd']; pph = pph_ytd - pph_ytd0; st['pph_ytd'] = pph_ytd
    pt = V('L1.13.PAJAK_TANGGUHAN_SALDO', t); b_pt = st['pt'] - pt
    lb = lsp - pph - b_pt
    ukur = V('L1.9.UKUR_ULANG', t); oci = -ukur
    # PPN (K-80..K-82)
    ppn_k = (sum(dasar_ppn[c] * V('L1.13.PORSI_KENA_PPN', t, c=c) for c in C) + tagih_dinas) * TPPN
    beli_net = c8['beli'] + c10['beli'] + PAS[t]['biaya'] - internal
    ovh_tunai = c10['ovh_tunai'] + c8['ovh_tunai']
    dasar_lain = ga_tot + ovh_tunai + kirim + promosi + listing + c8['jual'] + c10['kom_perp']
    capex = sum(FA[t][x]['capex'] for x in A)
    ppn_m = (beli_net + dasar_lain + capex + c10['peng']) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph25 = V('L1.13.PPH25', t); pph29 = V('L1.13.BAYAR_PPH29', t)
    pph_akhir = st['pph'] + pph - pph25 - pph29
    # modal kerja (K-90..K-96)
    f_ = 1 + TPPN * PMASUK
    ub = beli_net * f_ * V('L1.14.DPO_BAHAN', t) / D
    ul = dasar_lain * f_ * V('L1.14.DPO_LAIN', t) / D
    akr = (ga_tot + ovh_tunai) * V('L1.12.HARI_AKRUAL', t) / D
    pesangon = V('L1.9.BAYAR_PESANGON', t)
    imb = st['imb'] + imbal - pesangon + ukur
    prov = st['prov'] + prov_b - prov_p
    pers = c8['pers'] + c10['pers']
    ak8 = sum(KT[t][c]['ak'] for c in C); lk8 = sum(KT[t][c]['lk'] for c in C)
    blm10 = sum(E[t][oc]['blm'] for oc in OC); bund10 = sum(E[t][oc]['bundel'] for oc in OC)
    kom10 = sum(E[t][oc]['kom'] for oc in OC)
    muka10 = sum(E[t][oc]['muka'] for oc in OC); akt10 = sum(E[t][oc]['akt'] for oc in OC)
    lain_aset = blm10 + bund10 + kom10 + ak8 + c8['umd']
    lain_liab = muka10 + akt10 + PUNG[t]['saldo'] + GR[t]['gar'] + GR[t]['rug'] + lk8                 # K-96 rev 10: tanpa utang gaji E8
    umpk = V('L1.14.UM_PEMASOK', t); umpl = sum(V('L1.14.UM_PELANGGAN', t, c=c) for c in C)
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    mka = sum(piut.values()) - sum(ckpn.values()) + pers + lain_aset + umpk + PP[t]['akhir']
    mkl = ub + ul + umpl + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + prov + lain_liab
    # arus kas (K-103)
    op = lb + peny_tot + b_pt - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl']) - ukur
    hasil = sum(FA[t][x]['hasil'] for x in A)
    inv = hasil - capex - TK[t]['kap_t'] - c10['peng'] - DV[t]['kap']
    cair = V('L1.12.CAIR', t, f=FAS[0]); angs = V('L1.12.ANGSURAN', t, f=FAS[0])
    setor_modal = V('L1.13.SETOR_MODAL', t); div = V('L1.13.DIVIDEN', t)
    fin0 = cair - angs - LS[t]['pokok'] + setor_modal - div
    kas_pre = st['kas'] + op + inv + fin0
    kas_min = V('L1.12.KAS_MIN', t); plafon = V('L1.12.PLAFON', t, f=FAS[1])
    if kas_pre < kas_min: rv = min(kas_min - kas_pre, plafon - st['rk'])
    else: rv = -min(kas_pre - kas_min, st['rk'])
    fin = fin0 + rv; kas = kas_pre + rv
    # neraca (K-102)
    fa_h = sum(FA[t][x]['h'] for x in A); fa_ak = sum(FA[t][x]['ak'] for x in A); adp = sum(FA[t][x]['adp'] for x in A)
    fe = TK[t]['dev'] + TK[t]['siap'] + c10['nb_pr'] + DV[t]['saldo']
    ki = st['ki'] + cair - angs; rk = st['rk'] + rv
    modal = st['modal'] + setor_modal; sl = st['sl'] + lb - div; akum_oci = st['oci'] + oci
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + fe + pt
    liab = mkl + ki + rk + LS[t]['liab']
    ek = modal + sl + akum_oci
    R[t] = dict(neto8=neto8, neto10=neto10, internal=internal, tagih_dinas=tagih_dinas, pend=pend, hpp=hpp, hpp8=c8['hpp'],
                hpp10=c10['hpp'], unit_c=unit_c, kirim=kirim, komisi=komisi, promosi=promosi, listing=listing, jual_e=jual_e,
                dasar_piut=dasar_piut, dasar_ppn=dasar_ppn, piut=piut, ckpn=ckpn, ckpn0=sum(st['ckpn'].values()), bck=bck,
                peny_jual=peny_jual, bj=bj, ga=ga, ga_tot=ga_tot, peny_umum=peny_umum, imbal=imbal, bersama=bersama, bu=bu,
                laba_lepas=laba_lepas, prov_b=prov_b, prov_p=prov_p, lainin=lainin, lain=lain, ebit=ebit, peny_reg=peny_reg,
                peny_tot=peny_tot, ebitda=ebit + peny_tot, bunga_ki=bunga_ki, bunga_rk=bunga_rk, pbunga=pbunga, keu=keu, lsp=lsp,
                lsp_ytd=st['lsp_ytd'], kor_ytd=st['kor_ytd'], pkp=pkp, pph_ytd=pph_ytd, pph_ytd0=pph_ytd0, pph=pph, pt=pt,
                pt0=st['pt'], b_pt=b_pt, lb=lb, ukur=ukur, oci=oci, ppn_k=ppn_k, beli_net=beli_net, ovh_tunai=ovh_tunai,
                dasar_lain=dasar_lain, capex=capex, ppn_m=ppn_m, setor=setor, ppn_awal=st['ppn'], ppn_akhir=ppn_akhir,
                pph_awal=st['pph'], pph25=pph25, pph29=pph29, pph_akhir=pph_akhir, ub=ub, ul=ul, akr=akr, pesangon=pesangon,
                imb=imb, imb0=st['imb'], prov=prov, prov0=st['prov'], pers=pers, ak8=ak8, lk8=lk8, blm10=blm10, bund10=bund10,
                kom10=kom10, muka10=muka10, akt10=akt10, lain_aset=lain_aset, lain_liab=lain_liab, umpk=umpk, umpl=umpl,
                thr=thr, bon=bon, ug=ug, ubp=ubp, mka=mka, mkl=mkl, mka0=prev['mka'], mkl0=prev['mkl'], op=op, hasil=hasil,
                inv=inv, cair=cair, angs=angs, setor_modal=setor_modal, div=div, fin0=fin0, kas_pre=kas_pre, kas_min=kas_min,
                rv=rv, fin=fin, kas0=st['kas'], kas=kas, fa_h=fa_h, fa_ak=fa_ak, adp=adp, fe=fe, ki=ki, rk=rk, ki0=st['ki'],
                rk0=st['rk'], modal=modal, sl=sl, sl0=st['sl'], akum_oci=akum_oci, aset=aset, liab=liab, ek=ek,
                rou=LS[t]['rou'], liab_sewa=LS[t]['liab'], prepaid=PP[t]['akhir'])
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, ki=ki, rk=rk, sl=sl,
              prov=prov, pt=pt, oci=akum_oci, umpk=umpk, umpl=umpl, modal=modal)
    prev = dict(mka=mka, mkl=mkl)

# ------------------------------------------------------------------ pemeriksaan sendiri
def periksa():
    out = []
    out.append(('awal', 'neraca pembuka: aset - liabilitas - ekuitas', OPEN['aset'] - OPEN['liab'] - OPEN['ek']))
    out.append(('awal', 'tb_awal berjumlah nol', sum(TB0.values())))
    for t in T:
        x = R[t]; c8 = CO8[t]['_']; c10 = CO10[t]; j = JM[t]
        out.append((t, 'aset - liabilitas - ekuitas', x['aset'] - x['liab'] - x['ek']))
        out.append((t, 'kas awal + arus kas bersih - kas akhir', x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']))
        for m in M:
            n = INV8[t][m]
            out.append((t, f'mutasi stok {m}', n['su'] + n['beli'] - n['pakai'] - n['akhir']))
            out.append((t, f'mutasi saldo Rp {m}', n['sv'] + n['beli_rp'] - n['nilai_pakai'] - n['ev']))
            out.append((t, f'nilai dipakai = biaya bahan semua lini {m}', n['nilai_pakai'] - sum(BB[t][(p, m)] for p in P)))
        for v in VV:
            n = DEV[t][v]
            out.append((t, f'mutasi stok {v}', n['su'] + n['beli'] - n['jual'] - n['akhir']))
            out.append((t, f'mutasi saldo Rp {v}', n['sv'] + n['beli_rp'] - n['hpp'] - n['ev']))
            out.append((t, f'mutasi nilai buku dipasang {v}', n['nb0'] + n['peng'] - n['peny'] - n['nb']))
            out.append((t, f'kebutuhan = dijual + dipasang {v}', n['keb'] - n['jual'] - n['pasang']))
            out.append((t, f'dijual = jumlah bundel per paket {v}', n['jual'] - sum(E[t][oc]['bund'][v] for oc in OC)))
        for c in C:
            k_ = KT[t][c]
            out.append((t, f'mutasi liabilitas kontrak E8 {c}', k_['lk0'] + k_['um'] - k_['diakui'] - k_['lk']))
        for oc in OC:
            e = E[t][oc]
            out.append((t, f'mutasi pelanggan {oc}', e['pel0'] + e['baru'] - e['churn'] - e['pel']))
            out.append((t, f'mutasi saldo prabayar {oc}', e['m0'] + e['kas_mk'] - e['diakui_mk'] - e['kedal'] - e['muka']))
            # identitas tagihan K-222 dalam bentuk isi (lisensi + pemeliharaan + aktivasi ditagih + perangkat ditagih + pascabayar)
            out.append((t, f'isi tagihan K-222 {oc}', e['tagihan'] - (e['pasca'] - (e['blm'] - e['bl0']) + e['pdpt_lis'] + e['pemel']
                                                                 + e['akt_tagih'] + e['pr_tagih'] + e['realis'])))
            if oc[1] not in CE10:
                out.append((t, f'kanal engine lain nol E10 {oc}', abs(e['neto']) + abs(e['tagih']) + abs(e['tagihan'])))
        d = DV[t]
        out.append((t, 'mutasi aset pengembangan E8', d['s0'] + d['kap'] - d['amort'] - d['saldo']))
        out.append((t, 'kontrol E8: overhead lini + menganggur - (pool + bertarif)',
                    sum(CO8[t][p]['ovh'] for p in P) + c8['idle'] - sum(c8['pool'].values()) - c8['gerak_tot']))
        out.append((t, 'kontrol E8: upah lini + tenaga menganggur - SDM LANGSUNG x porsi E8',
                    sum(CO8[t][p]['upah'] for p in P) + c8['bench'] - SD[t]['LANGSUNG']['tot'] * PB8[t]))
        out.append((t, 'kontrol E8: jam orang semua lini - jam dibutuhkan semua peran', j['jo_tot'] - j['butuh_tot']))
        out.append((t, 'kontrol E10: overhead paket + menganggur - (pool + bertarif)',
                    sum(c10['ovh'].values()) + c10['idle'] - sum(c10['pool'].values()) - sum(c10['gerak'].values())))
        out.append((t, 'kontrol K-229b: biaya teknologi - (kapital + riset + pool 1)', TK[t]['biaya'] - TK[t]['kap_t'] - TK[t]['rd_t'] - c10['pool'][Q1]))
        out.append((t, 'mutasi PL dalam pengembangan', TK[t]['dev0'] + TK[t]['kap_t'] - TK[t]['rilis'] - TK[t]['dev']))
        out.append((t, 'mutasi PL siap pakai', TK[t]['siap0'] + TK[t]['rilis'] - TK[t]['amort'] - TK[t]['siap']))
        out.append((t, 'mutasi provisi garansi', GR[t]['gar0'] + GR[t]['beban'] - GR[t]['klaim'] - GR[t]['gar']))
        out.append((t, 'mutasi provisi kontrak merugi', GR[t]['rug0'] + GR[t]['tambah'] - GR[t]['pakai'] - GR[t]['rug']))
        out.append((t, 'porsi bersama E10 + E8 - 1', PB10[t] + PB8[t] - 1))
        out.append((t, 'biaya pasokan - penjualan internal (dibuat sama lewat isian)', PAS[t]['biaya'] - x['internal']))
        # rev 10: dasar PPN E8 = (neto - kenaikan aset kontrak + kenaikan liabilitas kontrak) x (1 - porsi internal)
        for c in C:
            k_ = KT[t][c]
            out.append((t, f'dasar PPN E8 dari sisi saldo {c}', k_['dasar_ppn']
                        - (k_['neto'] - (k_['ak'] - k_['ak0']) + (k_['lk'] - k_['lk0'])) * (1 - PINT8[t][c])))
            out.append((t, f'dasar PPN - dasar piutang = uang muka bagian luar {c}',
                        k_['dasar_ppn'] - k_['dasar'] - k_['um'] * (1 - PINT8[t][c])))
        out.append((t, 'perjalanan ditagih ulang per unit ditagih', c8['tagih_dinas'] - sum(
            VP[t][p]['tag'] * V('L3.OPS74.DINAS_UNIT_E8', t, p=p) * V('L3.OPS74.TARIF_DINAS_E8', t, p=p) * IINF[t]
            * V('L3.OPS74.TAGIH_DINAS_PCT_E8', t, p=p) for p in P)))
        # mutasi saldo lapis umum, dari saldo pembuka dan arus kumulatif
        tt = T[:T.index(t) + 1]
        def kum(f): return sum((R[q][f] for q in tt), F(0))
        out.append((t, 'mutasi utang PPh', S0('L1.13.UTANG_PPH') + kum('pph') - kum('pph25') - kum('pph29') - x['pph_akhir']))
        out.append((t, 'mutasi saldo PPN', S0('L1.13.SALDO_PPN') + kum('ppn_k') - kum('ppn_m') - kum('setor') - x['ppn_akhir']))
        out.append((t, 'mutasi saldo laba', S0('L1.13.SALDO_LABA') + kum('lb') - kum('div') - x['sl']))
        out.append((t, 'mutasi liabilitas imbalan', S0('L1.9.LIAB_IMBALAN') + kum('imbal') - kum('pesangon') + kum('ukur') - x['imb']))
        out.append((t, 'mutasi provisi umum', S0('L1.12.PROVISI') + kum('prov_b') - kum('prov_p') - x['prov']))
        out.append((t, 'mutasi pinjaman berjangka', S0('L1.12.PINJAMAN', f=FAS[0]) + kum('cair') - kum('angs') - x['ki']))
        # pembagi wajib tidak nol
        for o in O: assert UMUR[o] > 0
        for o in O:
            for v in VV: assert v10('SSP_PERANGKAT', t, v=v) + v10('SSP_BERULANG', t, o=o) > 0
        assert TK[t]['jop'] + sum(TK[t]['jf'].values()) > 0 and j['jo_tot'] > 0 and MASA_DV > 0
    return out

if __name__ == '__main__':
    for t in T:
        x = R[t]; c8 = CO8[t]['_']; c10 = CO10[t]; j = JM[t]
        print('==', t, 'IINF', float(IINF[t]), 'IUPAH', float(IUPAH[t]), 'HK', HK[t])
        for r in RR:
            print('  ', r, 'reg', float(TN[t][r]['reg']), 'kap', float(TN[t][r]['kap']), 'butuh', round(float(j['r'][r]['butuh']), 1),
                  'util', round(float(j['r'][r]['util']), 4))
        print('  E8 penentu', j['penentu'], 'serap', round(float(j['serap']), 4), 'fs', round(float(c8['fs']), 4),
              'idle', rnd(c8['idle']), 'bench', rnd(c8['bench']), 'hpp8', rnd(c8['hpp']), 'internal', rnd(c8['internal']))
        for p in P: print('   ', p, {k: float(v) for k, v in VP[t][p].items()}, 'hpp', rnd(CO8[t][p]['hpp']))
        print('  KT', {c: {k: rnd(v) for k, v in KT[t][c].items()} for c in CE8})
        print('  E10 util', {w: round(float(c10['util_w'][w]), 4) for w in W}, 'fs', float(c10['fs']), 'idle', rnd(c10['idle']),
              'hpp10', rnd(c10['hpp']), 'rate', round(float(TK[t]['rate']), 2))
        for oc in OC:
            e = E[t][oc]
            if e['neto'] or e['pel0'] or e['tagihan']:
                print('   ', oc[0][:22], '|', oc[1][:22], 'tagih', round(float(e['tagih']), 2), 'neto', rnd(e['neto']),
                      'tagihan', rnd(e['tagihan']), 'kas_mk', rnd(e['kas_mk']), 'muka', rnd(e['muka']))
        for v in VV:
            n = DEV[t][v]; print('   ', v, 'jual', float(n['jual']), 'beli', round(float(n['beli']), 3), 'avg', round(float(n['avg']), 2), 'hpp', rnd(n['hpp']))
        print(' pend', rnd(x['pend']), 'hpp', rnd(x['hpp']), 'bj', rnd(x['bj']), 'bu', rnd(x['bu']), 'lain', rnd(x['lain']),
              'ebit', rnd(x['ebit']), 'lsp', rnd(x['lsp']), 'pph', rnd(x['pph']), 'lb', rnd(x['lb']))
        print(' kas', rnd(x['kas']), 'op', rnd(x['op']), 'inv', rnd(x['inv']), 'fin0', rnd(x['fin0']), 'rv', rnd(x['rv']),
              'ppn', rnd(x['ppn_akhir']), 'pph_akhir', rnd(x['pph_akhir']), 'aset', rnd(x['aset']))
    bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
    print('periksa:', len(periksa()), 'butir; selisih tidak nol =', bad)
    tak = sorted({(i_, k_[1]) for i_, d in ISI.items() for k_ in d if (i_, k_) not in USED})
    print('isian tidak terpakai:', tak)
