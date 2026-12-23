# Hitung tangan KUNCI PRD-60 (penyusun kunci), langsung dari KEBIJAKAN.md PRD-60 dan masukan/ apa adanya.
# Tidak membaca registry/mesin/paket. Presisi penuh (Fraction); pembulatan hanya saat menulis kunci.
# Lapis umum disesuaikan dari skenario_ops46/hitung.py (dibaca ulang tiap K-nn bertanda dagger);
# bagian B-E ditulis baru dari KEBIJAKAN PRD-60 (denda, harga dolar, jam orang dalam jam, kapitalisasi pengembangan).
import csv
from fractions import Fraction as F

OUT = '/home/claude/backtest/PRD-60'
MAS = OUT + '/masukan'

# ------------------------------------------------------------------ baca masukan apa adanya
def rd(path): return list(csv.DictReader(open(path, encoding='utf-8')))
PER = rd(MAS + '/periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ANG = rd(MAS + '/anggota.csv')
def mem(d): return [r['anggota'] for r in ANG if r['dimensi'] == d]
ATR = {(r['dimensi'], r['anggota']): dict(kv.split('=', 1) for kv in r['atribut'].split(';') if kv) for r in ANG}
RR, II, C, M, S, G = mem('r'), mem('i'), mem('c'), mem('m'), mem('s'), mem('g')
K, A, DEPT, SEWA_L, FAS = mem('k'), mem('a'), mem('d'), mem('l'), mem('f')
assert len(SEWA_L) == 1
SEWA = SEWA_L[0]

ISI = {}
for r in rd(MAS + '/isian.csv'):
    idx = frozenset(tuple(kv.split('=', 1)) for kv in r['indeks'].split('|')) if r['indeks'] else frozenset()
    ISI[(r['id'], idx, r['periode'])] = r['nilai']
def raw(id_, t='*', **ix):
    key = frozenset(ix.items())
    if t != '*' and (id_, key, t) in ISI: return ISI[(id_, key, t)]
    return ISI.get((id_, key, '*'))
def g(id_, t='*', **ix):
    v = raw(id_, t, **ix)
    return F(v) if v not in (None, '') else F(0)
def s_(id_, t='*', **ix):
    v = raw(id_, t, **ix)
    return v if v not in (None, '') else None
def dipakai(id_):
    return [k for k in ISI if k[0] == id_]
def dipakai_ix(id_, **ix):
    return [k for k in ISI if k[0] == id_ and k[1] == frozenset(ix.items()) and ISI[k] not in (None, '')]

SAL = {}
for r in rd(MAS + '/saldo_awal.csv'):
    idx = frozenset(tuple(kv.split('=', 1)) for kv in r['indeks'].split('|')) if r['indeks'] else frozenset()
    SAL[(r['id'], idx)] = F(r['nilai'])
def sa(id_, **ix): return SAL.get((id_, frozenset(ix.items())), F(0))
TB0 = [(r['akun'], F(r['nilai'])) for r in rd(MAS + '/tb_awal.csv')]

# ------------------------------------------------------------------ util
def fmt(x, d=2):
    x = F(x)
    s = f"{float(x):,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())
def nxt(ti): return T[ti + 1] if ti < len(T) - 1 else T[ti]      # K-03
def mi(ym):
    y, m = ym.split('-'); return int(y) * 12 + int(m) - 1

# ------------------------------------------------------------------ indeks (K-07), kalender (K-05)
IINF, IUPAH, HK = {}, {}, {}
a_, b_ = F(1), F(1)
for t in T:
    a_ *= 1 + g('L1.1.INFLASI', t); b_ *= 1 + g('L1.1.NAIK_UPAH', t)
    IINF[t], IUPAH[t] = a_, b_
    HK[t] = DAYS[t] - g('L1.1.HARI_LIBUR', t)
SKEN = {k: {t: g('L1.17.' + k, t) for t in T} for k in ('SKEN_VOL', 'SKEN_HARGA', 'SKEN_BAHAN', 'SKEN_ENERGI', 'SKEN_UPAH')}
for k in SKEN: assert all(v == 0 for v in SKEN[k].values()), k   # K-08: kosong di masukan ini

# pemilik kontrak (K-16, P): PEMILIK_R1.._R3 menurut urutan kontrak
PEMILIK = {r: s_(f'L3.PRD60.PEMILIK_R{j + 1}') for j, r in enumerate(RR)}
for r in RR: assert PEMILIK[r] in C, (r, PEMILIK[r])
BASIS = {i: ATR[('i', i)]['L2.E7.BASIS_UPAH'] for i in II}
PB = {t: g('L3.PRD60.PORSI_BERSAMA_E7', t) for t in T}
KAP = {t: g('L3.PRD60.PORSI_KAPITAL_PENG', t) for t in T}
MASA_AM = {t: g('L3.PRD60.MASA_AMORT_PENG', t) for t in T}

# ------------------------------------------------------------------ B. kontrak (K-10..K-15)
BAHAN_U, BL_U, ANG_BL, ANG_R, RAP, DEN, NK, RAB = {}, {}, {}, {}, {}, {}, {}, {}
# K-11 (revisi 10): nilai kontrak langsung mengikuti isian tiap bulan; nilai dari anggaran terkunci sejak kontrak berlaku.
LANGSUNG_NK = {r: bool(dipakai_ix('L3.PRD60.HARGA_NOMINAL', r=r)) for r in RR}
BUKU0 = {r: sa('L2.E7.BUKU_PESANAN', r=r) for r in RR}
BERLAKU = {t: {} for t in T}
def nilai_kontrak(langsung, neto, rab, disk, lalu, berlaku_lalu):
    if langsung: return neto                     # tidak pernah terkunci
    return lalu if berlaku_lalu else rab * (1 - disk)
for ti, t in enumerate(T):
    BAHAN_U[t] = {i: sum(g('L3.PRD60.KOEF_BAHAN', t, i=i, m=m) * g('L3.PRD60.HARGA_ANGGARAN_BAHAN', t, m=m) for m in M) for i in II}
    BL_U[t] = {(r, i): BAHAN_U[t][i] + g('L3.PRD60.JAM_ANGGARAN_UNIT', t, r=r, i=i) + g('L3.PRD60.ALAT_ANGGARAN_UNIT', t, r=r, i=i)
               for r in RR for i in II}
    ANG_BL[t] = {(r, i): g('L3.PRD60.VOL_ITEM', t, r=r, i=i) * BL_U[t][(r, i)] for r in RR for i in II}
    ANG_R[t] = {r: sum(ANG_BL[t][(r, i)] for i in II) for r in RR}
    RAP[t] = {r: ANG_R[t][r] + g('L3.PRD60.OVERHEAD_ANGGARAN', t, r=r) for r in RR}
    DEN[t], NK[t], RAB[t] = {}, {}, {}
    for r in RR:
        nom = g('L3.PRD60.HARGA_NOMINAL', t, r=r)
        hari = g('L3.PRD60.HARI_TERLAMBAT', t, r=r)
        tarif = g('L3.PRD60.TARIF_DENDA_HARI', t, r=r); batas = g('L3.PRD60.BATAS_DENDA', t, r=r)
        pct = min(batas, hari * tarif)
        DEN[t][r] = dict(nom=nom, hari=hari, tarif=tarif, batas=batas, pct=pct, denda=pct * nom)
        mk = g('L2.E7.MARKUP', t, r=r)
        RAB[t][r] = RAP[t][r] / (1 - mk) * (1 + SKEN['SKEN_HARGA'][t])
        BERLAKU[t][r] = ((ti > 0 and BERLAKU[T[ti - 1]][r]) or BUKU0[r] > 0          # sejak awal horizon bila ada buku pesanan
                         or s_('L3.PRD60.BULAN_TTD', t, r=r) == t)
        NK[t][r] = nilai_kontrak(LANGSUNG_NK[r], nom - pct * nom, RAB[t][r], g('L2.E7.DISKON_NEGO', t, r=r),
                                 NK[T[ti - 1]][r] if ti else F(0), ti > 0 and BERLAKU[T[ti - 1]][r])      # K-11

assert all(LANGSUNG_NK.values()) and all(BERLAKU[t][r] for t in T for r in RR)       # K-11, O.3
for id_ in ('L2.E7.VOL_VO', 'L2.E7.HARGA_VO', 'L2.E7.VO_SAH_PCT'): assert not any(ISI[k] for k in dipakai(id_)), id_   # K-12
PR = {t: {} for t in T}
VOL = {t: {} for t in T}
ev_kum = {r: sa('L2.E7.EV_KUM', r=r) for r in RR}
for ti, t in enumerate(T):
    for r in RR:
        for i in II:
            VOL[t][(r, i)] = g('L3.PRD60.VOL_ITEM', t, r=r, i=i) * g('L3.PRD60.KURVA_PENYELESAIAN', t, r=r, i=i) * (1 + SKEN['SKEN_VOL'][t])
        efektif = NK[t][r]                                                          # K-12: VO kosong
        ev = sum(VOL[t][(r, i)] * BL_U[t][(r, i)] for i in II)
        ev0 = ev_kum[r]; ev_kum[r] += ev
        ang_vo = sum(g('L3.PRD60.VOL_ITEM', t, r=r, i=i) * BL_U[t][(r, i)] for i in II)    # VO kumulatif nol
        PR[t][r] = dict(efektif=efektif, ev=ev, ev0=ev0, ev_kum=ev_kum[r], ang_vo=ang_vo, progres=ev_kum[r] / ang_vo)

# ------------------------------------------------------------------ C. bahan (K-20..K-23)
PAKAI = {t: {} for t in T}
for t in T:
    for r in RR:
        for i in II:
            for m in M:
                k_ = g('L3.PRD60.KOEF_BAHAN', t, i=i, m=m)
                if k_:
                    std = VOL[t][(r, i)] * k_
                    PAKAI[t][(r, i, m)] = dict(std=std, ren=std * (1 + g('L3.PRD60.SELISIH_PAKAI_M', t, m=m)))
PAKAI_M = {t: {m: sum(v['ren'] for (r, i, mm), v in PAKAI[t].items() if mm == m) for m in M} for t in T}
INV = {t: {} for t in T}
for m in M:
    su, sv, cad = sa('L2.E7.STOK_UNIT', m=m), sa('L2.E7.SALDO_MATERIAL', m=m), sa('L2.E7.CAD_USANG_BAHAN', m=m)
    for ti, t in enumerate(T):
        lok, usd, kurs = g('L3.PRD60.HARGA_LOKAL_M', t, m=m), g('L3.PRD60.HARGA_USD_M', t, m=m), g('L1.1.KURS', t)
        harga = (lok + usd * kurs) * (1 + SKEN['SKEN_BAHAN'][t])                     # K-21
        pakai = PAKAI_M[t][m]; pakai_n = PAKAI_M[nxt(ti)][m]
        dio = g('L3.PRD60.DIO_BAHAN_M', t, m=m)
        target = pakai_n * dio / DAYS[t]
        beli = max(F(0), pakai + target - su)
        akhir = su + beli - pakai
        beli_rp = beli * harga
        avg = (sv + beli_rp) / (su + beli) if su + beli != 0 else F(0)              # K-22
        nilai_pakai = pakai * avg
        ev = sv + beli_rp - nilai_pakai
        cad_ak = ev * g('L3.PRD60.USANG_BAHAN_M', t, m=m)                           # K-23
        kurs_memo = usd * beli * (kurs - g('L3.PRD60.KURS_CATAT', t))               # K-21a
        INV[t][m] = dict(su=su, sv=sv, lok=lok, usd=usd, kurs=kurs, harga=harga, pakai=pakai, pakai_n=pakai_n, dio=dio,
                         target=target, beli=beli, akhir=akhir, beli_rp=beli_rp, avg=avg, nilai_pakai=nilai_pakai, ev=ev,
                         cad0=cad, cad=cad_ak, b_usang=cad_ak - cad, kurs_memo=kurs_memo)
        su, sv, cad = akhir, ev, cad_ak

# ------------------------------------------------------------------ subkon, sumber daya, sewa mesin, jam orang (K-24..K-27)
DC = {t: {} for t in T}
SDR = {t: {} for t in T}
for t in T:
    for r in RR:
        vol = {i: VOL[t][(r, i)] for i in II}
        psub = {i: g('L3.PRD60.PORSI_SUBKON_RI', t, r=r, i=i) for i in II}
        bahan_ri = {i: sum(PAKAI[t][(r, i, m)]['ren'] * INV[t][m]['avg'] for m in M if (r, i, m) in PAKAI[t]) for i in II}
        subkon_ri = {i: vol[i] * psub[i] * g('L3.PRD60.HARGA_SUBKON_RI', t, r=r, i=i) for i in II}
        sewa_ri = {i: sum(vol[i] * g('L3.PRD60.JAM_ALAT_ITEM', t, i=i, s=s) * g('L3.PRD60.PORSI_SEWA_ALAT', t, s=s)
                          * g('L3.PRD60.TARIF_SEWA_ALAT', t, s=s) for s in S) for i in II}
        jam_rs = {s: sum(vol[i] * g('L3.PRD60.JAM_ALAT_ITEM', t, i=i, s=s) for i in II) for s in S}
        jo_ri = {i: vol[i] * g('L3.PRD60.JAM_ORANG_ITEM', t, i=i) * (1 - psub[i]) for i in II}        # K-27 dagger
        sendiri_ri = {i: vol[i] * (1 - psub[i]) for i in II}
        DC[t][r] = dict(bahan_ri=bahan_ri, bahan=sum(bahan_ri.values()), subkon_ri=subkon_ri, subkon=sum(subkon_ri.values()),
                        sewa_ri=sewa_ri, sewa=sum(sewa_ri.values()), ss=sum(subkon_ri.values()) + sum(sewa_ri.values()),
                        jam_rs=jam_rs, jsd=sum(jam_rs.values()), jo_ri=jo_ri, jo=sum(jo_ri.values()), sendiri_ri=sendiri_ri,
                        tunda=g('L2.E7.OVH_TUNDA', t, r=r), mobil=g('L2.E7.MOBIL_DEMOB', t, r=r))
    for s in S:
        tersedia = (HK[t] * g('L3.PRD60.SHIFT_ALAT', t, s=s) * g('L3.PRD60.JAM_SHIFT_ALAT', t, s=s) * g('L3.PRD60.UNIT_ALAT', t, s=s)
                    * (1 - g('L3.PRD60.HENTI_ALAT', t, s=s)))
        butuh = sum(DC[t][r]['jam_rs'][s] for r in RR)
        sendiri = butuh * (1 - g('L3.PRD60.PORSI_SEWA_ALAT', t, s=s))
        SDR[t][s] = dict(tersedia=tersedia, butuh=butuh, sendiri=sendiri, util=sendiri / tersedia if tersedia else F(0))

# ------------------------------------------------------------------ aset tetap, sewa, prepaid (K-60..K-65)
AS = {}
for a in A:
    AS[a] = dict(tuj=s_('L1.11.TUJUAN', a=a), umur=g('L1.11.UMUR', a=a), sisa=g('L1.11.NILAI_SISA', a=a), tgl=s_('L1.11.TGL', a=a),
                 h0=sa('L1.11.HARGA', a=a), ak0=sa('L1.11.AKUM', a=a), adp0=sa('L1.11.ADP', a=a),
                 siap=s_('L1.11.BULAN_SIAP', a=a), lepas=s_('L1.11.BULAN_LEPAS', a=a))
    assert AS[a]['h0'] == g('L1.11.HARGA_AWAL', a=a) and AS[a]['ak0'] == g('L1.11.AKUM_AWAL', a=a), a
FA = {t: {} for t in T}
for a in A:
    x = AS[a]
    harga, akum, adp = x['h0'], x['ak0'], x['adp0']
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=g('L1.11.CAPEX', t, a=a), peny=F(0), lepas_h=F(0), lepas_ak=F(0),
                 hasil=g('L1.11.HASIL_JUAL', t, a=a), laba=F(0), pindah=F(0))
        adp += d['capex']
        if x['siap'] == t:
            d['pindah'] = adp; harga += adp; adp = F(0)
        if x['lepas'] == t:                                                           # K-63
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum)
            harga, akum = F(0), F(0)
        else:
            start = x['tgl'] if x['tgl'] else x['siap']                               # K-62
            if harga > 0 and start and mi(start) <= mi(t) < mi(start) + int(x['umur']):
                d['peny'] = (harga - x['sisa']) / x['umur']
                akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=x['tuj'])
        FA[t][a] = d
SW = dict(tuj=s_('L1.12.TUJUAN_SEWA', l=SEWA), mulai=s_('L1.12.MULAI_SEWA', l=SEWA), masa=g('L1.12.MASA_SEWA', l=SEWA),
          disk=g('L1.12.DISKONTO', l=SEWA))
rs = SW['disk'] / 12
BAYAR0 = g('L1.12.BAYAR_SEWA', SW['mulai'], l=SEWA)
PV = BAYAR0 * (1 - (1 + rs) ** (-int(SW['masa']))) / rs * (1 + rs)
LS = {}
liab, rou = sa('L1.12.LIAB_SEWA', l=SEWA), sa('L1.12.ROU', l=SEWA)
for t in T:
    d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0))
    if mi(SW['mulai']) <= mi(t) < mi(SW['mulai']) + int(SW['masa']):
        if t == SW['mulai']:
            d['tambah'] = PV; liab += PV; rou += PV
        else:
            d['bunga'] = liab * rs; liab += d['bunga']
        d['bayar'] = g('L1.12.BAYAR_SEWA', t, l=SEWA); liab -= d['bayar']
        d['peny'] = PV / SW['masa']; rou -= d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
    LS[t] = d
PPD = {}
PRE0 = sa('L1.12.PREPAID_SALDO')
pre, pre_sisa = PRE0, PRE0
MASA_MANFAAT, SISA_MASA_AWAL = g('L1.12.MASA_MANFAAT'), g('L1.12.SISA_MASA_AWAL')
for t in T:
    pembagi = SISA_MASA_AWAL if SISA_MASA_AWAL else MASA_MANFAAT                     # K-65
    am_awal = min(PRE0 / pembagi, pre_sisa) if pembagi else F(0)
    am_baru = F(0)
    for (id_, ix, tb_), v_ in ISI.items():
        if id_ == 'L1.12.PREPAID_BAYAR' and tb_ != '*' and mi(tb_) <= mi(t) < mi(tb_) + int(MASA_MANFAAT):
            am_baru += F(v_) / MASA_MANFAAT
    bayar = g('L1.12.PREPAID_BAYAR', t)
    PPD[t] = dict(awal=pre, bayar=bayar, am_awal=am_awal, sisa0=pre_sisa, am_baru=am_baru, amort=am_awal + am_baru,
                  akhir=pre + bayar - am_awal - am_baru)
    pre_sisa -= am_awal
    pre = PPD[t]['akhir']
def peny_tuj(t, tuj):
    return sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == tuj) + (LS[t]['peny'] if SW['tuj'] == tuj else 0)

# ------------------------------------------------------------------ SDM (K-50..K-58), upah harian (K-52)
SD = {t: {} for t in T}
thr_b = {k: sa('L1.9.UTANG_THR', k=k) for k in K}; bon_b = {k: sa('L1.9.UTANG_BONUS', k=k) for k in K}
for t in T:
    nmon = int(t[-2:])
    jo_jam = sum(DC[t][r]['jo_ri'][i] for r in RR for i in II if BASIS[i] == 'JAM')
    vol_borong = {i: sum(DC[t][r]['sendiri_ri'][i] for r in RR) for i in II if BASIS[i] == 'BORONG'}
    for k in K:
        hc = g('L1.9.HC_DASAR', t, k=k) + g('L1.9.HC_KHUSUS', t, k=k)
        dasar = (g('L1.9.GAJI_POKOK', t, k=k) + g('L1.9.TUNJANGAN', t, k=k)) * IUPAH[t] * (1 + SKEN['SKEN_UPAH'][t])
        gaji = hc * dasar * (1 + g('L1.9.LEMBUR_PCT', t, k=k))
        harian = borong = F(0)
        if k == 'LANGSUNG':
            harian = jo_jam * g('L1.9.TARIF_JAM_HARIAN', t) * IUPAH[t] * (1 + SKEN['SKEN_UPAH'][t])
            borong = sum(vol_borong[i] * g('L2.E7.TARIF_BORONG', t, i=i) for i in vol_borong) * IUPAH[t] * (1 + SKEN['SKEN_UPAH'][t])
        upah_hb = harian + borong
        thr = hc * dasar * g('L1.9.FAKTOR_THR', t, k=k) / 12
        bon = hc * dasar * g('L1.9.FAKTOR_BONUS', t, k=k) / 12
        def iur(prog):
            bt = g('L1.9.BATAS_' + prog, t)
            return hc * (min(dasar, bt) if bt else dasar) * g('L1.9.TARIF_' + prog, t)
        kes, jht, jkk, jkm, jp = iur('KES'), iur('JHT'), iur('JKK'), iur('JKM'), iur('JP')
        bpjs = kes + jht + jkk + jkm + jp
        thr_aw = thr_b[k]
        thr_bayar = thr_aw + thr if nmon == int(g('L1.9.BULAN_THR', t)) else F(0)
        thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]
        bon_bayar = bon_aw + bon if nmon == int(g('L1.9.BULAN_BONUS', t)) else F(0)
        bon_b[k] = bon_aw + bon - bon_bayar
        tot = gaji + upah_hb + thr + bon + bpjs
        ug = (gaji + upah_hb) * g('L1.9.HARI_BAYAR_GAJI', t) / DAYS[t]
        ub = bpjs * g('L1.9.HARI_BAYAR_BPJS', t) / DAYS[t]
        SD[t][k] = dict(hc=hc, dasar=dasar, gaji=gaji, jo_jam=jo_jam, harian=harian, borong=borong, upah_hb=upah_hb, thr=thr,
                        bon=bon, kes=kes, jht=jht, jkk=jkk, jkm=jkm, jp=jp, bpjs=bpjs, tot=tot, ug=ug, ub=ub, thr_aw=thr_aw,
                        thr_bayar=thr_bayar, thr_ak=thr_b[k], bon_aw=bon_aw, bon_ak=bon_b[k], bon_bayar=bon_bayar)

# ------------------------------------------------------------------ E. pool, kapitalisasi, serap, alokasi, upah langsung, biaya kontrak
POOL_DASAR_ID = {'kantor program': 'L3.PRD60.KANTOR_LAP', 'utilitas lini rakit': 'L3.PRD60.UTIL_LAP',
                 'pemeliharaan mesin': 'L3.PRD60.PEML_ALAT', 'keselamatan kerja': 'L3.PRD60.KESELAMATAN',
                 'asuransi program': 'L3.PRD60.ASURANSI_PROGRAM', 'pengamanan fasilitas': 'L3.PRD60.PENGAMANAN',
                 'inspeksi mutu': 'L3.PRD60.UJI_MUTU'}
POOL_TARIF_ID = {'utilitas lini rakit': 'L2.E7.POOL_UTIL_LAP_TARIF', 'pemeliharaan mesin': 'L2.E7.POOL_PEML_ALAT_TARIF',
                 'inspeksi mutu': 'L2.E7.POOL_UJI_MUTU_TARIF'}
POOL_BASIS = {'sdm tidak langsung': 'jo', 'staf program': 'jo', 'penyusutan fasilitas': 'jsd', 'kantor program': 'luas',
              'utilitas lini rakit': 'jsd', 'pemeliharaan mesin': 'jsd', 'keselamatan kerja': 'jo', 'asuransi program': 'ev',
              'pengamanan fasilitas': 'luas', 'inspeksi mutu': 'ev'}
assert G == list(POOL_BASIS)
GERAK_BASIS = {'utilitas lini rakit': 'jsd', 'pemeliharaan mesin': 'jsd', 'inspeksi mutu': 'ev'}
CO = {t: {} for t in T}
KAPDEV = {}
kap_hist = []
peng = sa('L2.E7.SALDO_PENGEMBANGAN')
for ti, t in enumerate(T):
    I = IINF[t]
    bas = {'jo': {r: DC[t][r]['jo'] for r in RR}, 'jsd': {r: DC[t][r]['jsd'] for r in RR},
           'ev': {r: PR[t][r]['ev'] for r in RR}, 'luas': {r: g('L2.E7.LUAS_LOKASI', t, r=r) for r in RR}}
    tot_b = {k_: sum(v.values()) for k_, v in bas.items()}
    sdm_tl, sdm_sp = SD[t]['TIDAK_LANGSUNG']['tot'], SD[t]['STAF_PABRIK']['tot']
    # K-29b kapitalisasi pengembangan
    kap_tl = sdm_tl * PB[t] * KAP[t]                 # bagian tenaga tidak langsung, pengurang pool 1
    kap_sp = sdm_sp * PB[t] * KAP[t]                 # bagian staf, pengurang pool 2
    kap = kap_tl + kap_sp
    kap_hist.append((t, kap))
    amort = sum(v / MASA_AM[t] for (tk, v) in kap_hist if MASA_AM[t] and mi(tk) <= mi(t) < mi(tk) + int(MASA_AM[t]))
    peng0 = peng; peng = peng + kap - amort
    KAPDEV[t] = dict(kap=kap, kap_tl=kap_tl, kap_sp=kap_sp, amort=amort, saldo0=peng0, saldo=peng, sdm_tl=sdm_tl, sdm_sp=sdm_sp)
    pool = {'sdm tidak langsung': sdm_tl * PB[t] - kap_tl,
            'staf program': sdm_sp * PB[t] - kap_sp,
            'penyusutan fasilitas': peny_tuj(t, 'PABRIK') * PB[t]}
    for g_, id_ in POOL_DASAR_ID.items():
        pool[g_] = g(id_, t) * I * ((1 + SKEN['SKEN_ENERGI'][t]) if g_ == 'utilitas lini rakit' else 1)
    gerak = {g_: g(POOL_TARIF_ID[g_], t) * tot_b[GERAK_BASIS[g_]] * I
             * ((1 + SKEN['SKEN_ENERGI'][t]) if g_ == 'utilitas lini rakit' else 1) for g_ in POOL_TARIF_ID}       # K-29a
    gerak_r = {r: sum((gerak[g_] * bas[GERAK_BASIS[g_]][r] / tot_b[GERAK_BASIS[g_]] if tot_b[GERAK_BASIS[g_]] else F(0))
                      for g_ in POOL_TARIF_ID) for r in RR}
    util_max = max(SDR[t][s]['util'] for s in S)
    s_max = [s for s in S if SDR[t][s]['util'] == util_max][0]
    fs = min(F(1), util_max / g('L3.PRD60.KAP_NORMAL_PABRIK', t))                   # K-31
    var = {g_: pool[g_] * g('L2.E7.POOL_VAR_PCT', t, g=g_) for g_ in G}
    tet = {g_: pool[g_] - var[g_] for g_ in G}
    serap = {g_: tet[g_] * fs for g_ in G}
    idle = sum(tet[g_] - serap[g_] for g_ in G)
    for g_ in G:
        if tot_b[POOL_BASIS[g_]] == 0: idle += var[g_] + serap[g_]
    alok = {r: {g_: ((var[g_] + serap[g_]) * bas[POOL_BASIS[g_]][r] / tot_b[POOL_BASIS[g_]] if tot_b[POOL_BASIS[g_]] else F(0))
                for g_ in G} for r in RR}
    Lg = SD[t]['LANGSUNG']
    jo_tot = tot_b['jo']
    for r in RR:
        upah = Lg['tot'] * PB[t] * DC[t][r]['jo'] / jo_tot if jo_tot else F(0)          # K-33
        ovh_alok = sum(alok[r].values())
        ovh = ovh_alok + gerak_r[r]
        d = DC[t][r]
        biaya = d['bahan'] + upah + d['ss'] + ovh + d['tunda'] + d['mobil']              # K-34
        CO[t][r] = dict(upah=upah, alok=alok[r], ovh_alok=ovh_alok, ovh_gerak=gerak_r[r], ovh=ovh, biaya=biaya)
    CO[t]['_'] = dict(bas=bas, tot_b=tot_b, pool=pool, gerak=gerak, gerak_tot=sum(gerak.values()), var=var, tet=tet,
                      serap=serap, idle=idle, util_max=util_max, s_max=s_max, fs=fs, jo_tot=jo_tot)

# ------------------------------------------------------------------ EAC, POC, pendapatan, termin, kontrak (K-14..K-19c)
KT = {t: {} for t in T}
st_k = {r: dict(biaya=sa('L2.E7.BIAYA_KUM', r=r), pdpt=sa('L2.E7.PDPT_KUM', r=r), um=sa('L2.E7.UM_SALDO', r=r),
                ret=sa('L2.E7.RETENSI_SALDO', r=r), neto=sa('L2.E7.NETO_KONTRAK', r=r), peml=sa('L2.E7.PROVISI_PEML', r=r),
                rugi=sa('L2.E7.RUGI_KONTRAK_SALDO', r=r)) for r in RR}
for r in RR:
    n0_ = st_k[r]['neto']
    assert sa('L2.E7.ASET_KONTRAK', r=r) == max(F(0), n0_) and sa('L2.E7.LIAB_KONTRAK', r=r) == max(F(0), -n0_), r
for ti, t in enumerate(T):
    for r in RR:
        p = PR[t][r]; s0 = dict(st_k[r])
        biaya = CO[t][r]['biaya']
        biaya_kum = s0['biaya'] + biaya + g('L2.E7.BIAYA_ENGINE_LAIN', t, r=r)
        ovr = g('L3.PRD60.OVERRUN_KONTRAK', t, r=r)
        sisa_bl = (p['ang_vo'] - p['ev_kum']) * (1 + ovr)
        sisa_ovh = g('L3.PRD60.OVERHEAD_ANGGARAN', t, r=r) * (1 - p['progres'])
        eac = biaya_kum + sisa_bl + sisa_ovh
        poc = F(0) if eac == 0 else min(F(1), biaya_kum / eac)
        pdpt_kum = p['efektif'] * poc
        pdpt = pdpt_kum - s0['pdpt']
        umpct = g('L3.PRD60.UM_KONTRAK', t, r=r); retpct = g('L3.PRD60.RETENSI_KONTRAK', t, r=r)
        bruto = p['efektif'] * g('L3.PRD60.TERMIN_KONTRAK', t, r=r)
        um_terima = NK[t][r] * umpct if s_('L3.PRD60.BULAN_TTD', t, r=r) == t else F(0)
        batas_um = bruto * umpct
        pot_um = min(s0['um'] + um_terima, batas_um)
        um = s0['um'] + um_terima - pot_um
        ret_tahan = bruto * retpct
        ret_tagih = s0['ret'] + ret_tahan if s_('L3.PRD60.BULAN_SERAH', t, r=r) == t else F(0)
        ret = s0['ret'] + ret_tahan - ret_tagih
        neto_termin = bruto - pot_um - ret_tahan
        tagih = neto_termin + ret_tagih
        dasar_ppn = um_terima + bruto - pot_um
        neto = s0['neto'] + pdpt - bruto
        aset_k = neto if neto > 0 else F(0)
        liab_k = -neto if neto < 0 else F(0)
        b_peml = pdpt * g('L3.PRD60.GARANSI_KONTRAK', t, r=r)
        perbaikan = g('L3.PRD60.BIAYA_PERBAIKAN_GARANSI', t, r=r)
        peml = s0['peml'] + b_peml - perbaikan
        rugi_belum = max(F(0), eac - p['efektif']) * (1 - poc)
        b_rugi = rugi_belum - s0['rugi']
        KT[t][r] = dict(biaya=biaya, biaya_kum0=s0['biaya'], biaya_kum=biaya_kum, ovr=ovr, sisa_bl=sisa_bl, sisa_ovh=sisa_ovh,
                        eac=eac, poc=poc, pdpt_kum0=s0['pdpt'], pdpt_kum=pdpt_kum, pdpt=pdpt, bruto=bruto, um0=s0['um'],
                        um_terima=um_terima, batas_um=batas_um, pot_um=pot_um, um=um, ret0=s0['ret'], ret_tahan=ret_tahan,
                        ret_tagih=ret_tagih, ret=ret, neto_termin=neto_termin, tagih=tagih, dasar_ppn=dasar_ppn,
                        neto0=s0['neto'], neto=neto, aset_k=aset_k, liab_k=liab_k, peml0=s0['peml'], b_peml=b_peml,
                        perbaikan=perbaikan, peml=peml, rugi0=s0['rugi'], rugi=rugi_belum, b_rugi=b_rugi,
                        fsli19=(pdpt / p['efektif'] * DEN[t][r]['denda'] if p['efektif'] else F(0)))
        st_k[r] = dict(biaya=biaya_kum, pdpt=pdpt_kum, um=um, ret=ret, neto=neto, peml=peml, rugi=rugi_belum)

# ------------------------------------------------------------------ lapis umum dan laporan
O = dict(kas=sa('L1.15.KAS'), piutang={c: sa('L1.14.PIUTANG', c=c) for c in C}, ckpn={c: sa('L1.14.CKPN_SALDO', c=c) for c in C},
         um_pelanggan=sum(sa('L1.14.UM_PELANGGAN', c=c) for c in C), um_pemasok=sa('L1.14.UM_PEMASOK'),
         pinjaman={f: sa('L1.12.PINJAMAN', f=f) for f in FAS}, prepaid=PRE0, akrual=sa('L1.12.AKRUAL'),
         utang_bahan=sa('L1.14.UTANG_BAHAN'), utang_lain=sa('L1.14.UTANG_LAIN'),
         gaji={k: sa('L1.9.UTANG_GAJI', k=k) for k in K}, bpjs={k: sa('L1.9.UTANG_BPJS', k=k) for k in K},
         thr={k: sa('L1.9.UTANG_THR', k=k) for k in K}, bonus={k: sa('L1.9.UTANG_BONUS', k=k) for k in K},
         imbalan=sa('L1.9.LIAB_IMBALAN'), provisi=sa('L1.12.PROVISI'), ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'),
         pt=sa('L1.13.PAJAK_TANGGUHAN_SALDO'), modal=sa('L1.13.MODAL'), akum_oci=sa('L1.13.AKUM_OCI'), sl=sa('L1.13.SALDO_LABA'),
         pers={m: sa('L2.E7.SALDO_MATERIAL', m=m) for m in M}, cad={m: sa('L2.E7.CAD_USANG_BAHAN', m=m) for m in M},
         peng=sa('L2.E7.SALDO_PENGEMBANGAN'))
assert O['um_pelanggan'] == 0
KI_, RK_ = [f for f in FAS if s_('L1.12.JENIS', f=f) == 'BERJANGKA'][0], [f for f in FAS if s_('L1.12.JENIS', f=f) == 'REVOLVER'][0]
E0 = {r: dict(aset_k=sa('L2.E7.ASET_KONTRAK', r=r), liab_k=sa('L2.E7.LIAB_KONTRAK', r=r), ret=sa('L2.E7.RETENSI_SALDO', r=r),
              um=sa('L2.E7.UM_SALDO', r=r), peml=sa('L2.E7.PROVISI_PEML', r=r), rugi=sa('L2.E7.RUGI_KONTRAK_SALDO', r=r)) for r in RR}
def bs_open():
    piut = sum(O['piutang'].values()); ck = sum(O['ckpn'].values())
    pers = sum(O['pers'].values()) - sum(O['cad'].values())
    mka = (piut - ck + pers + sum(E0[r]['aset_k'] + E0[r]['ret'] for r in RR) + O['um_pemasok'] + O['prepaid'])
    mkl = (O['utang_bahan'] + O['utang_lain'] + O['um_pelanggan'] + O['akrual'] + sum(O['thr'].values()) + sum(O['gaji'].values())
           + sum(O['bpjs'].values()) + sum(O['bonus'].values()) + O['imbalan'] + O['pph'] + O['ppn'] + O['provisi']
           + sum(E0[r]['liab_k'] + E0[r]['um'] + E0[r]['peml'] + E0[r]['rugi'] for r in RR))
    fa = sum(AS[a]['h0'] - AS[a]['ak0'] + AS[a]['adp0'] for a in A)
    aset = O['kas'] + mka + fa + LS[T[0]]['rou_awal'] + O['peng'] + O['pt']
    liab = mkl + sum(O['pinjaman'].values()) + LS[T[0]]['liab_awal']
    return dict(mka=mka, mkl=mkl, aset=aset, liab=liab, fa=fa, ek=O['modal'] + O['sl'] + O['akum_oci'])
OPEN = bs_open()
assert OPEN['aset'] == OPEN['liab'] + OPEN['ek'], float(OPEN['aset'] - OPEN['liab'] - OPEN['ek'])

GA_IDS = ['L1.10.SEWA_KANTOR_DASAR', 'L1.10.UTIL_KANTOR_DASAR', 'L1.10.KOMUNIKASI_DASAR', 'L1.10.ATK_DASAR',
          'L1.10.PERJALANAN_DASAR', 'L1.10.PROFESIONAL_DASAR', 'L1.10.IZIN_DASAR', 'L1.10.ASURANSI_DASAR', 'L1.10.TI_DASAR',
          'L1.10.PEML_KANTOR_DASAR', 'L1.10.REPRESENTASI_DASAR', 'L1.10.SUMBANGAN_DASAR', 'L1.10.BANK_DASAR', 'L1.10.LAIN_UMUM_DASAR']

R = {}
st = dict(kas=O['kas'], piut=dict(O['piutang']), ckpn=dict(O['ckpn']), akr=O['akrual'], ub=O['utang_bahan'], ul=O['utang_lain'],
          imb=O['imbalan'], ppn=O['ppn'], pph=O['pph'], ki=O['pinjaman'][KI_], rk=O['pinjaman'][RK_], modal=O['modal'],
          ug=dict(O['gaji']), ubp=dict(O['bpjs']), lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0), prov=O['provisi'], pt=O['pt'],
          oci=O['akum_oci'], umpk=O['um_pemasok'], sl=O['sl'], prepaid=O['prepaid'])
prev = dict(mka=OPEN['mka'], mkl=OPEN['mkl'])
for ti, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]; c_ = CO[t]['_']; kt = KT[t]
    TPPN, PMASUK = g('L1.13.TARIF_PPN', t), g('L1.13.PORSI_PPN_MASUKAN', t)
    PKENA = {c: g('L1.13.PORSI_KENA_PPN', t, c=c) for c in C}
    pdpt_c = {c: sum(kt[r]['pdpt'] for r in RR if PEMILIK[r] == c) for c in C}
    pend = sum(pdpt_c.values())
    biaya_kontrak = sum(kt[r]['biaya'] for r in RR)
    b_peml = sum(kt[r]['b_peml'] for r in RR); b_rugi = sum(kt[r]['b_rugi'] for r in RR)
    b_usang = sum(INV[t][m]['b_usang'] for m in M)
    idle = c_['idle']
    varians = F(0)                                                                      # K-36
    hpp = biaya_kontrak + b_peml + b_rugi + idle + varians + b_usang                    # K-37
    # beban penjualan
    tender_c = {}
    for c in C:
        dit, lew = g('L2.E7.NILAI_DITAWAR', t, c=c), g('L2.E7.NILAI_DILEWATI', t, c=c)
        tender_c[c] = (dit + lew) * g('L2.E7.TARIF_TELAAH', t, c=c) + dit * g('L2.E7.WIN_RATE', t, c=c) * g('L2.E7.TARIF_AWAL', t, c=c)
    tender = sum(tender_c.values())
    kirim = F(0)                                                                        # K-40
    komisi = sum(pdpt_c[c] * g('L1.8.KOMISI_PCT', t, c=c) for c in C)
    promosi = g('L1.8.PROMOSI_DASAR', t) * I
    listing = sum(g('L1.8.LISTING', t, c=c) for c in C)
    tagih_c = {c: sum(kt[r]['tagih'] for r in RR if PEMILIK[r] == c) for c in C}
    piut = {c: tagih_c[c] * (1 + PKENA[c] * TPPN) * g('L1.14.DSO', t, c=c) / D for c in C}
    ckpn = {c: piut[c] * g('L1.14.CKPN_PCT', t, c=c) for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = peny_tuj(t, 'JUAL')
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + tender
    # beban umum
    ga = {(id_, d): g(id_, t, d=d) * I for id_ in GA_IDS for d in DEPT}
    ga_tot = sum(ga.values())
    peny_umum = peny_tuj(t, 'UMUM')
    bersama = g('L1.18.BIAYA_BERSAMA', t) * g('L1.18.PORSI_ENTITAS', t)
    imbal = g('L1.9.IMBALAN_KERJA', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + imbal + PPD[t]['amort'] + bersama
    # lain-lain
    laba_lepas = sum(FA[t][a]['laba'] for a in A)
    prov_b, prov_p = g('L1.12.PROVISI_BEBAN', t), g('L1.12.PROVISI_PAKAI', t)
    lain_in = g('L1.15.LAIN_LAIN', t)
    amort_peng = KAPDEV[t]['amort']
    lain = laba_lepas + lain_in - prov_b - amort_peng                                   # K-100
    ebit = pend - hpp - bj - bu + lain
    peny_reg = sum(FA[t][a]['peny'] for a in A)
    peny_tot = peny_reg + LS[t]['peny'] + amort_peng                                     # K-101
    bunga_ki = st['ki'] * g('L1.12.BUNGA_PCT', t, f=KI_) / 12
    bunga_rk = st['rk'] * g('L1.12.BUNGA_PCT', t, f=RK_) / 12
    pdpt_bunga = g('L1.15.PDPT_BUNGA', t)
    keu = bunga_ki + bunga_rk + LS[t]['bunga'] - pdpt_bunga
    lsp = ebit - keu
    # pajak
    kor = g('L1.13.KOREKSI', t)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += kor
    pkp = st['lsp_ytd'] + st['kor_ytd'] - g('L1.13.RUGI_FISKAL_AWAL', t)
    pph_ytd = max(F(0), pkp) * g('L1.13.TARIF_PPH', t)
    pph = pph_ytd - st['pph_ytd']; pph_ytd0 = st['pph_ytd']; st['pph_ytd'] = pph_ytd
    pt = g('L1.13.PAJAK_TANGGUHAN_SALDO', t); b_pt = st['pt'] - pt
    lb = lsp - pph - b_pt
    ukur = g('L1.9.UKUR_ULANG', t); oci = -ukur
    # PPN
    dasar_ppn_c = {c: sum(kt[r]['dasar_ppn'] for r in RR if PEMILIK[r] == c) for c in C}
    ppn_k = sum(dasar_ppn_c[c] * PKENA[c] for c in C) * TPPN
    beli_mat = sum(INV[t][m]['beli_rp'] for m in M)
    ss_tot = sum(DC[t][r]['ss'] for r in RR)
    beli_engine = beli_mat + ss_tot
    pool_tunai = sum(c_['pool'][g_] for g_ in G[3:]) + c_['gerak_tot']                 # K-66
    dasar_lain = ga_tot + pool_tunai + kirim + promosi + listing + tender
    capex = sum(FA[t][a]['capex'] for a in A)
    ppn_m = (beli_engine + dasar_lain + capex) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph25, pph29 = g('L1.13.PPH25', t), g('L1.13.BAYAR_PPH29', t)
    pph_akhir = st['pph'] + pph - pph25 - pph29
    # modal kerja
    ub = beli_engine * (1 + TPPN * PMASUK) * g('L1.14.DPO_BAHAN', t) / D
    ul = dasar_lain * (1 + TPPN * PMASUK) * g('L1.14.DPO_LAIN', t) / D
    akr = (ga_tot + pool_tunai) * g('L1.12.HARI_AKRUAL', t) / D
    pesangon = g('L1.9.BAYAR_PESANGON', t)
    imb = st['imb'] + imbal - pesangon + ukur
    prov = st['prov'] + prov_b - prov_p
    pers_m = sum(INV[t][m]['ev'] for m in M); cad = sum(INV[t][m]['cad'] for m in M)
    pers = pers_m - cad
    aset_k = sum(kt[r]['aset_k'] for r in RR); liab_k = sum(kt[r]['liab_k'] for r in RR)
    ret = sum(kt[r]['ret'] for r in RR); umk = sum(kt[r]['um'] for r in RR)
    peml = sum(kt[r]['peml'] for r in RR); rugi = sum(kt[r]['rugi'] for r in RR)
    umpk = g('L1.14.UM_PEMASOK', t)
    umpl = sum(g('L1.14.UM_PELANGGAN', t, c=c) for c in C)
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    mka = sum(piut.values()) - sum(ckpn.values()) + pers + aset_k + ret + umpk + PPD[t]['akhir']           # K-95
    mkl = (ub + ul + umpl + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + prov
           + liab_k + umk + peml + rugi)                                                                  # K-96
    # arus kas (K-103)
    op = lb + peny_tot + b_pt - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl']) - ukur
    hasil = sum(FA[t][a]['hasil'] for a in A)
    kap = KAPDEV[t]['kap']
    inv = hasil - capex - kap
    cair, angs = g('L1.12.CAIR', t, f=KI_), g('L1.12.ANGSURAN', t, f=KI_)
    setor_modal, div = g('L1.13.SETOR_MODAL', t), g('L1.13.DIVIDEN', t)
    fin0 = cair - angs - LS[t]['pokok'] + setor_modal - div
    kas_pre = st['kas'] + op + inv + fin0
    plafon, kas_min = g('L1.12.PLAFON', t, f=RK_), g('L1.12.KAS_MIN', t)
    sisa_plafon = plafon - st['rk']
    if kas_pre < kas_min:
        rv = min(kas_min - kas_pre, sisa_plafon)
    else:
        rv = -min(kas_pre - kas_min, st['rk'])
    fin = fin0 + rv
    kas = kas_pre + rv
    # kas metode langsung (pemeriksaan terpisah)
    f_ = 1 + TPPN * PMASUK
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['upah_hb'] - (SD[t][k]['ug'] - st['ug'][k]) +
                  SD[t][k]['bpjs'] - (SD[t][k]['ub'] - st['ubp'][k]) + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    um_terima = sum(kt[r]['um_terima'] for r in RR)
    masuk = (sum(tagih_c.values()) + um_terima + ppn_k - (sum(piut.values()) - sum(st['piut'].values()))
             + hasil + pdpt_bunga + lain_in + cair + setor_modal + max(F(0), rv))
    tunda = sum(DC[t][r]['tunda'] for r in RR); mobil = sum(DC[t][r]['mobil'] for r in RR)
    perbaikan = sum(kt[r]['perbaikan'] for r in RR)
    keluar = (beli_engine * f_ - (ub - st['ub']) + dasar_lain * f_ - (ul - st['ul']) - (akr - st['akr'])
              + (umpk - st['umpk'])
              + sdm_kas + komisi + bersama + pesangon + prov_p + PPD[t]['bayar'] + tunda + mobil + perbaikan
              + capex * f_ + LS[t]['bayar']
              + bunga_ki + bunga_rk + angs + setor + pph25 + pph29 + div + max(F(0), -rv))
    kas_langsung = st['kas'] + masuk - keluar
    # neraca (K-102)
    fa_h = sum(FA[t][a]['h'] for a in A); fa_ak = sum(FA[t][a]['ak'] for a in A); adp = sum(FA[t][a]['adp'] for a in A)
    ki = st['ki'] + cair - angs; rk = st['rk'] + rv
    modal = st['modal'] + setor_modal
    sl = st['sl'] + lb - div
    akum_oci = st['oci'] + oci
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + KAPDEV[t]['saldo'] + pt
    liab = mkl + ki + rk + LS[t]['liab']
    ek = modal + sl + akum_oci
    R[t] = dict(pdpt_c=pdpt_c, pend=pend, biaya_kontrak=biaya_kontrak, b_peml=b_peml, b_rugi=b_rugi, b_usang=b_usang, idle=idle,
                hpp=hpp, tender_c=tender_c, tender=tender, kirim=kirim, komisi=komisi, promosi=promosi, listing=listing,
                tagih_c=tagih_c, piut=piut, ckpn=ckpn, ckpn0=sum(st['ckpn'].values()), piut0=sum(st['piut'].values()), bck=bck,
                peny_jual=peny_jual, bj=bj, ga=ga, ga_tot=ga_tot, bersama=bersama, imbal=imbal, peny_umum=peny_umum, bu=bu,
                laba_lepas=laba_lepas, prov_b=prov_b, prov_p=prov_p, prov=prov, prov0=st['prov'], lain_in=lain_in,
                amort_peng=amort_peng, lain=lain, ebit=ebit, peny_reg=peny_reg, peny_tot=peny_tot, ebitda=ebit + peny_tot,
                bunga_ki=bunga_ki, bunga_rk=bunga_rk, pdpt_bunga=pdpt_bunga, keu=keu, lsp=lsp, lsp_ytd=st['lsp_ytd'],
                kor=kor, kor_ytd=st['kor_ytd'], pkp=pkp, pph_ytd=pph_ytd, pph_ytd0=pph_ytd0, pph=pph, pt=pt, pt0=st['pt'],
                b_pt=b_pt, lb=lb, ukur=ukur, oci=oci, akum_oci=akum_oci, dasar_ppn_c=dasar_ppn_c, ppn_k=ppn_k,
                beli_mat=beli_mat, ss_tot=ss_tot, beli_engine=beli_engine, pool_tunai=pool_tunai, dasar_lain=dasar_lain,
                capex=capex, ppn_m=ppn_m, setor=setor, ppn_awal=st['ppn'], ppn_akhir=ppn_akhir, pph_awal=st['pph'],
                pph25=pph25, pph29=pph29, pph_akhir=pph_akhir, ub=ub, ul=ul, umpl=umpl, akr=akr, pesangon=pesangon, imb=imb,
                imb0=st['imb'], pers_m=pers_m, cad=cad, pers=pers, aset_k=aset_k, liab_k=liab_k, ret=ret, umk=umk, peml=peml,
                rugi=rugi, umpk=umpk, thr=thr, bon=bon, ug=ug, ubp=ubp, mka=mka, mkl=mkl, mka0=prev['mka'], mkl0=prev['mkl'],
                op=op, hasil=hasil, kap=kap, inv=inv, cair=cair, angs=angs, setor_modal=setor_modal, div=div, fin0=fin0,
                kas_pre=kas_pre, kas_min=kas_min, sisa_plafon=sisa_plafon, rv=rv, fin=fin, kas0=st['kas'], kas=kas,
                kas_langsung=kas_langsung, fa_h=fa_h, fa_ak=fa_ak, adp=adp, ki=ki, rk=rk, modal=modal, sl=sl, sl0=st['sl'],
                aset=aset, liab=liab, ek=ek, rou=LS[t]['rou'], liab_sewa=LS[t]['liab'], prepaid=PPD[t]['akhir'],
                peng=KAPDEV[t]['saldo'], ki0=st['ki'], rk0=st['rk'], tunda=tunda, mobil=mobil, perbaikan=perbaikan,
                um_terima=um_terima, TPPN=TPPN, PMASUK=PMASUK, PKENA=PKENA)
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, ki=ki, rk=rk, sl=sl,
              ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K}, prov=prov, pt=pt, oci=akum_oci,
              umpk=umpk, modal=modal, prepaid=PPD[t]['akhir'])
    prev = dict(mka=mka, mkl=mkl)

# ------------------------------------------------------------------ pemeriksaan sendiri
def periksa():
    out = []
    for ti, t in enumerate(T):
        x = R[t]; c_ = CO[t]['_']; kt = KT[t]
        out.append((t, 'aset - liabilitas - ekuitas', x['aset'] - x['liab'] - x['ek']))
        out.append((t, 'kas tidak langsung - kas langsung', x['kas'] - x['kas_langsung']))
        out.append((t, 'kas awal + arus kas bersih - kas akhir', x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']))
        kd = KAPDEV[t]
        out.append((t, 'mutasi aset pengembangan', kd['saldo0'] + kd['kap'] - kd['amort'] - kd['saldo']))
        for r in RR:
            k_ = kt[r]; p = PR[t][r]
            out.append((t, f'mutasi biaya kontrak kumulatif {r}', k_['biaya_kum0'] + k_['biaya'] - k_['biaya_kum']))
            out.append((t, f'mutasi pendapatan kumulatif {r}', k_['pdpt_kum0'] + k_['pdpt'] - k_['pdpt_kum']))
            out.append((t, f'mutasi uang muka kontrak {r}', k_['um0'] + k_['um_terima'] - k_['pot_um'] - k_['um']))
            out.append((t, f'mutasi piutang retensi {r}', k_['ret0'] + k_['ret_tahan'] - k_['ret_tagih'] - k_['ret']))
            out.append((t, f'posisi neto = aset - liabilitas kontrak {r}', k_['neto'] - k_['aset_k'] + k_['liab_k']))
            out.append((t, f'mutasi posisi neto {r}', k_['neto0'] + k_['pdpt'] - k_['bruto'] - k_['neto']))
            out.append((t, f'mutasi provisi garansi {r}', k_['peml0'] + k_['b_peml'] - k_['perbaikan'] - k_['peml']))
            out.append((t, f'mutasi provisi kerugian {r}', k_['rugi0'] + k_['b_rugi'] - k_['rugi']))
            out.append((t, f'mutasi nilai terpasang kumulatif {r}', p['ev0'] + p['ev'] - p['ev_kum']))
            out.append((t, f'EAC = biaya kum + sisa BL + sisa overhead {r}', k_['eac'] - k_['biaya_kum'] - k_['sisa_bl'] - k_['sisa_ovh']))
            assert p['ang_vo'] > 0 and ANG_R[t][r] > 0 and NK[t][r] > 0
        for m in M:
            n = INV[t][m]
            out.append((t, f'mutasi stok {m}', n['su'] + n['beli'] - n['pakai'] - n['akhir']))
            out.append((t, f'saldo Rp = stok akhir x harga rata-rata {m}', n['ev'] - n['akhir'] * n['avg']))
            out.append((t, f'nilai terpasang = biaya bahan per kontrak {m}',
                        n['nilai_pakai'] - sum(PAKAI[t][(r, i, m)]['ren'] * n['avg'] for r in RR for i in II if (r, i, m) in PAKAI[t])))
            out.append((t, f'mutasi cadangan usang {m}', n['cad0'] + n['b_usang'] - n['cad']))
            assert n['su'] + n['beli'] > 0, (t, m)
        for s in S: assert SDR[t][s]['tersedia'] > 0
        for k_ in ('jo', 'jsd', 'ev', 'luas'): assert c_['tot_b'][k_] > 0, (t, k_)
        out.append((t, 'pool dasar - (alokasi + menganggur)',
                    sum(c_['pool'].values()) - sum(CO[t][r]['ovh_alok'] for r in RR) - c_['idle']))
        out.append((t, 'bagian bertarif - overhead mengikuti kegiatan', c_['gerak_tot'] - sum(CO[t][r]['ovh_gerak'] for r in RR)))
        out.append((t, 'kontrol K-37: overhead kontrak + menganggur - (pool + bertarif)',
                    sum(CO[t][r]['ovh'] for r in RR) + c_['idle'] - sum(c_['pool'].values()) - c_['gerak_tot']))
        out.append((t, 'SDM langsung - upah langsung kontrak', SD[t]['LANGSUNG']['tot'] - sum(CO[t][r]['upah'] for r in RR)))
        out.append((t, 'SDM TL + staf - (pool 1 + pool 2 + kapitalisasi)',
                    kd['sdm_tl'] + kd['sdm_sp'] - c_['pool']['sdm tidak langsung'] - c_['pool']['staf program'] - kd['kap']))
        out.append((t, 'pendapatan per kelompok = pendapatan per kontrak', sum(x['pdpt_c'].values()) - sum(kt[r]['pdpt'] for r in RR)))
    return out

if __name__ == '__main__':
    print('aset awal', float(OPEN['aset']), 'liab+ek', float(OPEN['liab'] + OPEN['ek']))
    for t in T:
        x = R[t]; c_ = CO[t]['_']
        print('==', t, 'util', {s[:8]: round(float(SDR[t][s]['util']), 4) for s in S}, 'fs', round(float(c_['fs']), 4),
              'idle', rnd(c_['idle']), 'kap', rnd(KAPDEV[t]['kap']), 'amort', rnd(KAPDEV[t]['amort']))
        for r in RR:
            k_ = KT[t][r]; p = PR[t][r]; c = CO[t][r]
            print('  ', r[:14], 'NK', rnd(NK[t][r]), 'ev', rnd(p['ev']), 'prog', round(float(p['progres']), 4),
                  'biaya', rnd(k_['biaya']), '(bahan', rnd(DC[t][r]['bahan']), 'upah', rnd(c['upah']), 'ss', rnd(DC[t][r]['ss']),
                  'ovh', rnd(c['ovh']), ') EAC', rnd(k_['eac']), 'POC', round(float(k_['poc']), 4), 'pdpt', rnd(k_['pdpt']),
                  'bruto', rnd(k_['bruto']), 'potum', rnd(k_['pot_um']), 'neto', rnd(k_['neto']), 'rugi', rnd(k_['rugi']))
        for m in M:
            n = INV[t][m]
            print('    ', m[:14], 'pakai', round(float(n['pakai']), 3), 'beli', round(float(n['beli']), 3), 'harga', rnd(n['harga']),
                  'avg', round(float(n['avg']), 2), 'ev', rnd(n['ev']))
        print(' pend', rnd(x['pend']), 'hpp', rnd(x['hpp']), 'bj', rnd(x['bj']), 'bu', rnd(x['bu']), 'lain', rnd(x['lain']),
              'ebit', rnd(x['ebit']), 'lsp', rnd(x['lsp']), 'pph', rnd(x['pph']), 'lb', rnd(x['lb']))
        print(' kas', rnd(x['kas']), 'op', rnd(x['op']), 'inv', rnd(x['inv']), 'fin', rnd(x['fin']), 'rv', rnd(x['rv']),
              'ppn', rnd(x['ppn_akhir']), 'pph_akhir', rnd(x['pph_akhir']), 'aset', rnd(x['aset']), 'liab+ek', rnd(x['liab'] + x['ek']))
    bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
    print('periksa:', len(periksa()), 'butir; selisih tidak nol =', bad)
