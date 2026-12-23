# Hitung tangan KUNCI PRD-06 (penyusun kunci), langsung dari KEBIJAKAN.md PRD-06 dan masukan/ yang sudah ditetapkan. DATA REKAAN.
# Tidak membaca registry/mesin/paket. Presisi penuh (Fraction); pembulatan hanya saat menulis kunci.
# Lapis umum disesuaikan dari skenario_prd07/hitung.py sesudah membaca ulang K-01..K-09 dan K-40..K-104 PRD-06 (butir †);
# bagian B-E (flok ayam, bahan, pool, aset biologis, persediaan hasil, penjualan) ditulis baru dari KEBIJAKAN PRD-06.
import csv
from fractions import Fraction as F

OUT = '/home/claude/backtest/PRD-06'
MAS = OUT + '/masukan'
Z = F(0)

def rd(path):
    with open(path, encoding='utf-8') as f_:
        return list(csv.DictReader(f_))

# ------------------------------------------------------------------ baca masukan (apa adanya)
PER = rd(MAS + '/periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ANG = rd(MAS + '/anggota.csv')
def mem(d): return [r['anggota'] for r in ANG if r['dimensi'] == d]
ATR = {}
for r in ANG:
    if r['atribut']:
        for kv in r['atribut'].split(';'):
            k_, v_ = kv.split('=', 1); ATR[(r['dimensi'], r['anggota'], k_)] = v_
H, S, P, C, M, G = mem('h'), mem('s'), mem('p'), mem('c'), mem('m'), mem('g')
K, A, FAS, DEPTS = mem('k'), mem('a'), mem('f'), mem('d')
SEWA_L = mem('l')

ISI = {}
for r in rd(MAS + '/isian.csv'):
    key = (r['id'], r['indeks'], r['periode'])
    assert key not in ISI, key
    ISI[key] = r['nilai']
SAW = {}
for r in rd(MAS + '/saldo_awal.csv'):
    SAW[(r['id'], r['indeks'])] = F(r['nilai'])
TB0 = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}

def raw(id_, idx='', t=None):
    if t is not None and (id_, idx, t) in ISI: return ISI[(id_, idx, t)]
    return ISI.get((id_, idx, '*'))
def v(id_, idx='', t=None):
    """nilai angka; kosong = 0 (K-04)"""
    r = raw(id_, idx, t)
    return F(r) if r not in (None, '') else Z
def txt(id_, idx='', t=None): return raw(id_, idx, t)
def ix(**kw): return '|'.join(f'{k_}={v_}' for k_, v_ in kw.items())
def sa(id_, idx=''): return SAW.get((id_, idx), Z)

def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())
def nxt_i(i): return i + 1 if i < len(T) - 1 else i          # K-03
def mi(ym):
    y, m = ym.split('-'); return int(y) * 12 + int(m) - 1

# konstanta nama
LB, LP, BM, BK_ = 'flok layer berjalan', 'flok layer pengganti', 'flok broiler mandiri', 'flok broiler kemitraan'
assert H == [LB, LP, BM, BK_]
POOL_DASAR_ID = {'listrik dan air kandang': 'L2.E4.POOL_LISTRIK_DASAR', 'pemeliharaan kandang': 'L2.E4.POOL_PEML_KDG_DASAR',
                 'sanitasi dan biosekuriti': 'L2.E4.POOL_SANITASI_DASAR', 'rumah tangga farm': 'L2.E4.POOL_RT_FARM_DASAR',
                 'laboratorium kesehatan': 'L2.E4.POOL_LAB_KESEHATAN_DASAR', 'asuransi ternak': 'L2.E4.POOL_ASURANSI_TERNAK_DASAR'}
POOL_BASIS = {'SDM tidak langsung': 'jam orang', 'staf farm': 'jam orang', 'penyusutan kandang': 'luas',
              'listrik dan air kandang': 'ekor-hari', 'pemeliharaan kandang': 'luas', 'sanitasi dan biosekuriti': 'ekor-hari',
              'rumah tangga farm': 'jam orang', 'laboratorium kesehatan': 'keluaran kg', 'asuransi ternak': 'ekor-hari'}
assert G == list(POOL_BASIS)                      # P(a): sembilan pool berurutan
GA_ID = ['L1.10.SEWA_KANTOR_DASAR', 'L1.10.UTIL_KANTOR_DASAR', 'L1.10.KOMUNIKASI_DASAR', 'L1.10.ATK_DASAR', 'L1.10.PERJALANAN_DASAR',
         'L1.10.PROFESIONAL_DASAR', 'L1.10.IZIN_DASAR', 'L1.10.ASURANSI_DASAR', 'L1.10.TI_DASAR', 'L1.10.PEML_KANTOR_DASAR',
         'L1.10.REPRESENTASI_DASAR', 'L1.10.SUMBANGAN_DASAR', 'L1.10.BANK_DASAR', 'L1.10.LAIN_UMUM_DASAR']

# skenario (K-08) - semuanya kosong pada masukan ini, tetapi tetap dipakai
SK_VOL, SK_HARGA, SK_BAHAN, SK_ENERGI, SK_UPAH = (lambda t: v('L1.17.SKEN_VOL', '', t)), (lambda t: v('L1.17.SKEN_HARGA', '', t)), \
    (lambda t: v('L1.17.SKEN_BAHAN', '', t)), (lambda t: v('L1.17.SKEN_ENERGI', '', t)), (lambda t: v('L1.17.SKEN_UPAH', '', t))

# ------------------------------------------------------------------ kalender, indeks (K-05, K-07)
LIBUR = {t: v('L1.1.HARI_LIBUR', '', t) for t in T}
IINF, IUPAH = {}, {}
a_, b_ = F(1), F(1)
for t in T:
    a_ *= 1 + v('L1.1.INFLASI', '', t); b_ *= 1 + v('L1.1.NAIK_UPAH', '', t); IINF[t] = a_; IUPAH[t] = b_

# ------------------------------------------------------------------ populasi, umur, bobot, telur (K-18..K-22)
O_POP = {h: sa('L2.E4.POP', ix(h=h)) for h in H}
O_UMUR = {h: sa('L2.E4.UMUR', ix(h=h)) for h in H}
O_BOBOT = {h: sa('L2.E4.BOBOT', ix(h=h)) for h in H}
POPL = {t: {} for t in T}
for h in H:
    kh = ix(h=h)
    pop0, umur0, bobot0 = O_POP[h], O_UMUR[h], O_BOBOT[h]
    for i, t in enumerate(T):
        D = DAYS[t]
        masuk = v('L3.PRD06.EKOR_DITERIMA', kh, t); mt = v('L3.PRD06.MATI_TIBA', kh, t)
        mort = v('L3.PRD06.MORT_BULANAN', kh, t); cullp = v('L3.PRD06.CULL_BULANAN', kh, t)
        masuk_hidup = masuk * (1 - mt)
        tersedia = pop0 + masuk_hidup
        mati_tiba = masuk * mt; mati_mort = tersedia * mort
        mati = mati_tiba + mati_mort
        cull = tersedia * cullp
        hidup = tersedia * (1 - mort - cullp)
        pj = v('L3.PRD06.PORSI_PANEN_AFKIR', kh, t); panen = hidup * pj
        pop = pop0 + masuk - mati - cull - panen
        pb = v('L2.E4.PORSI_BULAN', kh, t)
        neto = masuk - mati - cull - panen
        eh = (pop0 + neto * pb) * D                                             # K-20
        pl = v('L3.PRD06.FASE_PRODUKSI', kh, t); eh_prod = eh * pl
        adg = v('L3.PRD06.ADG_G', kh, t) / 1000
        bobot_masuk = v('L3.PRD06.BOBOT_DOC_G', kh, t) / 1000
        umur_masuk = v('L3.PRD06.UMUR_MASUK_HARI', kh, t)
        if masuk == 0:                                                          # K-21
            umur = umur0 + D; bobot = bobot0 + adg * D
        else:
            umur = umur_masuk + D * pb; bobot = bobot_masuk + adg * D * pb
        kg_hidup = pop * bobot; panen_kg = panen * bobot
        hdp = v('L3.PRD06.HDP', kh, t); berat_g = v('L3.PRD06.BERAT_TELUR_G', kh, t)
        butir = eh_prod * hdp * (1 + SK_VOL(t))                                 # K-22
        telur_kg = butir * berat_g / 1000
        jo_rate = v('L3.PRD06.JAM_ORANG_EKOR_HARI_L3', kh, t)
        kdg = txt('L3.PRD06.KANDANG_FLOK', kh, t)
        assert kdg is None or kdg in S, (h, t, kdg)
        POPL[t][h] = dict(pop0=pop0, umur0=umur0, bobot0=bobot0, masuk=masuk, mt=mt, mort=mort, cullp=cullp, masuk_hidup=masuk_hidup,
                          tersedia=tersedia, mati_tiba=mati_tiba, mati_mort=mati_mort, mati=mati, cull=cull, hidup=hidup, pj=pj,
                          panen=panen, pop=pop, pb=pb, neto=neto, eh=eh, pl=pl, eh_prod=eh_prod, adg=adg, bobot_masuk=bobot_masuk,
                          umur_masuk=umur_masuk, umur=umur, bobot=bobot, kg_hidup=kg_hidup, panen_kg=panen_kg, hdp=hdp, berat_g=berat_g,
                          butir=butir, telur_kg=telur_kg, keluaran=telur_kg + panen_kg, jo_rate=jo_rate, jo=eh * jo_rate, kdg=kdg)
        pop0, umur0, bobot0 = pop, umur, bobot

# ------------------------------------------------------------------ kandang: kapasitas, utilisasi, jam orang (K-23, K-23a)
CAP = {}
for i, t in enumerate(T):
    D = DAYS[t]; hk = D - LIBUR[t]
    jml = {s: v('L3.PRD06.JML_KANDANG', ix(s=s), t) for s in S}
    kapx = {s: v('L3.PRD06.KAP_KANDANG', ix(s=s), t) for s in S}
    hks = {s: v('L3.PRD06.HARI_KOSONG_KDG', ix(s=s), t) for s in S}
    kap = {s: jml[s] * kapx[s] * (D - hks[s]) for s in S}
    eh_s = {s: sum((POPL[t][h]['eh'] for h in H if POPL[t][h]['kdg'] == s), Z) for s in S}
    jo_s = {s: sum((POPL[t][h]['jo'] for h in H if POPL[t][h]['kdg'] == s), Z) for s in S}
    orang = {s: jml[s] * v('L2.E4.ORANG_PER_KANDANG', ix(s=s), t) for s in S}
    jam_hari = {s: v('L2.E4.JAM_ORANG_HARI', ix(s=s), t) for s in S}
    jo_av = {s: orang[s] * jam_hari[s] * hk for s in S}
    kurang = {s: max(Z, jo_s[s] - jo_av[s]) for s in S}
    eh_tot = sum(POPL[t][h]['eh'] for h in H)
    util = sum(eh_s.values()) / sum(kap.values())
    kapn = v('L2.E4.KAP_NORMAL', '', t)
    fs = min(F(1), util / kapn)                                                 # K-31
    CAP[t] = dict(hk=hk, jml=jml, kapx=kapx, hks=hks, kap=kap, eh_s=eh_s, jo_s=jo_s, orang=orang, jam_hari=jam_hari, jo_av=jo_av,
                  kurang=kurang, eh_tot=eh_tot, util=util, kapn=kapn, fs=fs, jo_tot=sum(POPL[t][h]['jo'] for h in H))

# ------------------------------------------------------------------ bahan (K-24..K-27)
def kons(t, h, m):
    return v('L3.PRD06.PAKAN_G_EKOR_HARI', ix(h=h, m=m), t) / 1000 + v('L3.PRD06.OVK_EKOR_HARI', ix(h=h, m=m), t)
def dosis(t, h, m): return v('L3.PRD06.DOSIS_VAKSIN_MASUK', ix(h=h, m=m), t)
USE = {t: {} for t in T}
for t in T:
    for h in H:
        for m in M:
            k_ = kons(t, h, m); d_ = dosis(t, h, m)
            std = POPL[t][h]['eh'] * k_ + POPL[t][h]['masuk'] * d_
            USE[t][(h, m)] = dict(kons=k_, dosis=d_, std=std, ren=std * (1 + v('L2.E4.SELISIH_PAKAI', ix(m=m), t)))
PAKAI = {t: {m: sum(USE[t][(h, m)]['ren'] for h in H) for m in M} for t in T}
O_STOK_B = {m: sa('L2.E4.STOK_UNIT', ix(m=m)) for m in M}
O_SALDO_B = {m: sa('L2.E4.SALDO_BAHAN', ix(m=m)) for m in M}
BHN = {t: {} for t in T}
for m in M:
    su, sv = O_STOK_B[m], O_SALDO_B[m]
    for i, t in enumerate(T):
        D = DAYS[t]
        harga = v('L2.E4.HARGA_LOKAL', ix(m=m), t) * (1 + SK_BAHAN(t))
        dio = v('L2.E4.DIO_BAHAN', ix(m=m), t)
        pakai = PAKAI[t][m]; pakai_n = PAKAI[T[nxt_i(i)]][m]
        target = pakai_n * dio / D
        beli = max(Z, pakai + target - su)
        akhir = su + beli - pakai
        beli_rp = beli * harga
        avg = (sv + beli_rp) / (su + beli) if su + beli != 0 else Z
        dipakai = pakai * avg
        ev = sv + beli_rp - dipakai
        BHN[t][m] = dict(su=su, sv=sv, harga=harga, dio=dio, pakai=pakai, pakai_n=pakai_n, target=target, beli=beli, akhir=akhir,
                         beli_rp=beli_rp, avg=avg, dipakai=dipakai, ev=ev)
        su, sv = akhir, ev
PAKAN = {t: {h: sum(USE[t][(h, m)]['ren'] * BHN[t][m]['avg'] for m in M) for h in H} for t in T}

# pembelian DOC dan pullet (K-28)
HARGA_MASUK = {t: {h: v('L3.PRD06.HARGA_DOC', ix(h=h), t) for h in H} for t in T}
BELI_TERNAK = {t: {h: POPL[t][h]['masuk'] * HARGA_MASUK[t][h] for h in H} for t in T}

# ------------------------------------------------------------------ aset tetap, sewa, prepaid (K-60..K-65)
AS = {}
for a in A:
    ka = ix(a=a)
    tuj = txt('L1.11.TUJUAN', ka) or ATR.get(('a', a, 'L1.11.TUJUAN'))
    assert tuj == ATR.get(('a', a, 'L1.11.TUJUAN')), a
    h0 = sa('L1.11.HARGA', ka); ak0 = sa('L1.11.AKUM', ka)
    if raw('L1.11.HARGA_AWAL', ka) is not None:
        assert v('L1.11.HARGA_AWAL', ka) == h0 and v('L1.11.AKUM_AWAL', ka) == ak0, a
    AS[a] = dict(tuj=tuj, umur=v('L1.11.UMUR', ka), sisa=v('L1.11.NILAI_SISA', ka), tgl=txt('L1.11.TGL', ka), h0=h0, ak0=ak0,
                 adp0=sa('L1.11.ADP', ka), siap=txt('L1.11.BULAN_SIAP', ka), lepas=txt('L1.11.BULAN_LEPAS', ka))
FA = {t: {} for t in T}
for a in A:
    d0 = AS[a]; ka = ix(a=a)
    harga, akum, adp = d0['h0'], d0['ak0'], d0['adp0']
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=v('L1.11.CAPEX', ka, t), peny=Z, lepas_h=Z, lepas_ak=Z,
                 hasil=v('L1.11.HASIL_JUAL', ka, t) if d0['lepas'] == t else Z, laba=Z, pindah=Z)
        adp += d['capex']
        if d0['siap'] == t:
            d['pindah'] = adp; harga += adp; adp = Z
        if d0['lepas'] == t:
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum)
            harga, akum = Z, Z
        else:
            start = d0['tgl'] if d0['tgl'] else d0['siap']
            if harga > 0 and start and mi(t) >= mi(start) and mi(t) < mi(start) + int(d0['umur']):
                d['peny'] = (harga - d0['sisa']) / d0['umur']
                akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=d0['tuj'])
        FA[t][a] = d
LS = {t: {} for t in T}
SW = {}
for l in SEWA_L:
    kl = ix(l=l)
    tuj = txt('L1.12.TUJUAN_SEWA', kl) or ATR.get(('l', l, 'L1.12.TUJUAN_SEWA'))
    mulai = txt('L1.12.MULAI_SEWA', kl); masa = int(v('L1.12.MASA_SEWA', kl)); disk = v('L1.12.DISKONTO', kl)
    bayar_m = v('L1.12.BAYAR_SEWA', kl, mulai)
    rs = disk / 12
    PV = bayar_m * (1 - (1 + rs) ** (-masa)) / rs * (1 + rs)                   # anuitas di muka
    SW[l] = dict(tuj=tuj, mulai=mulai, masa=masa, disk=disk, bayar=bayar_m, rs=rs, PV=PV)
    liab, rou = sa('L1.12.LIAB_SEWA', kl), sa('L1.12.ROU', kl)
    for t in T:
        d = dict(liab_awal=liab, rou_awal=rou, tambah=Z, bunga=Z, bayar=Z, peny=Z)
        if mi(t) >= mi(mulai) and mi(t) < mi(mulai) + masa:
            if t == mulai:
                d['tambah'] = PV; liab += PV; rou += PV
            else:
                d['bunga'] = liab * rs; liab += d['bunga']
            d['bayar'] = v('L1.12.BAYAR_SEWA', kl, t); liab -= d['bayar']
            d['peny'] = PV / masa; rou -= d['peny']
        d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'], tuj=tuj)
        LS[t][l] = d
PP = {}
O_PREPAID = sa('L1.12.PREPAID_SALDO')
MASA_MANFAAT = int(v('L1.12.MASA_MANFAAT'))
pre = O_PREPAID
for i, t in enumerate(T):
    amort = O_PREPAID / MASA_MANFAAT if i < MASA_MANFAAT else Z
    for tb_ in T:
        pv_ = v('L1.12.PREPAID_BAYAR', '', tb_)
        if pv_ and mi(t) >= mi(tb_) and mi(t) < mi(tb_) + MASA_MANFAAT:
            amort += pv_ / MASA_MANFAAT
    bayar = v('L1.12.PREPAID_BAYAR', '', t)
    PP[t] = dict(awal=pre, bayar=bayar, amort=amort, akhir=pre + bayar - amort)
    pre = PP[t]['akhir']
def peny_tuj(t, tuj):
    return sum((FA[t][a]['peny'] for a in A if AS[a]['tuj'] == tuj), Z) + sum((LS[t][l]['peny'] for l in SEWA_L if SW[l]['tuj'] == tuj), Z)

# ------------------------------------------------------------------ SDM (K-50..K-58)
SD = {t: {} for t in T}
thr_b = {k: sa('L1.9.UTANG_THR', ix(k=k)) for k in K}; bon_b = {k: sa('L1.9.UTANG_BONUS', ix(k=k)) for k in K}
BULAN_THR = int(v('L1.9.BULAN_THR')); BULAN_BONUS = int(v('L1.9.BULAN_BONUS'))
def batas(id_, t):
    r = raw(id_, '', t); return F(r) if r not in (None, '') else None   # kosong = tanpa batas (K-04)
for i, t in enumerate(T):
    nmon = int(t[-2:]); D = DAYS[t]
    for k in K:
        kk = ix(k=k)
        hc = v('L1.9.HC_DASAR', kk, t) + v('L1.9.HC_KHUSUS', kk, t)
        dasar = (v('L1.9.GAJI_POKOK', kk, t) + v('L1.9.TUNJANGAN', kk, t)) * IUPAH[t] * (1 + SK_UPAH(t))
        gaji = hc * dasar * (1 + v('L1.9.LEMBUR_PCT', kk, t))
        harian = borong = Z
        if k == 'LANGSUNG':   # K-52
            harian = sum(CAP[t]['kurang'].values()) * v('L1.9.TARIF_JAM_HARIAN', '', t) * IUPAH[t] * (1 + SK_UPAH(t))
            borong = sum(CAP[t]['eh_s'][s] * v('L3.PRD06.UPAH_EKOR_HARI_TARIF', ix(s=s), t) for s in S) * IUPAH[t] * (1 + SK_UPAH(t))
        upah_hb = harian + borong
        thr = hc * dasar * v('L1.9.FAKTOR_THR', kk, t) / 12
        bon = hc * dasar * v('L1.9.FAKTOR_BONUS', kk, t) / 12
        def prog(tarif_id, batas_id):
            bt = batas(batas_id, t)
            return hc * (min(dasar, bt) if bt is not None else dasar) * v(tarif_id, '', t)
        kes = prog('L1.9.TARIF_KES', 'L1.9.BATAS_KES'); jht = prog('L1.9.TARIF_JHT', 'L1.9.BATAS_JHT')
        jkk = prog('L1.9.TARIF_JKK', 'L1.9.BATAS_JKK'); jkm = prog('L1.9.TARIF_JKM', 'L1.9.BATAS_JKM')
        jp = prog('L1.9.TARIF_JP', 'L1.9.BATAS_JP')
        bpjs = kes + jht + jkk + jkm + jp
        thr_aw = thr_b[k]
        thr_bayar = thr_aw + thr if nmon == BULAN_THR else Z
        thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]
        bon_bayar = bon_aw + bon if nmon == BULAN_BONUS else Z
        bon_b[k] = bon_aw + bon - bon_bayar
        tot = gaji + upah_hb + thr + bon + bpjs
        ug = (gaji + upah_hb) * v('L1.9.HARI_BAYAR_GAJI', '', t) / D
        ub = bpjs * v('L1.9.HARI_BAYAR_BPJS', '', t) / D
        SD[t][k] = dict(hc=hc, dasar=dasar, gaji=gaji, harian=harian, borong=borong, upah_hb=upah_hb, thr=thr, bon=bon,
                        kes=kes, jht=jht, jkk=jkk, jkm=jkm, jp=jp, bpjs=bpjs, tot=tot, ug=ug, ub=ub, thr_aw=thr_aw,
                        thr_bayar=thr_bayar, thr_ak=thr_b[k], bon_aw=bon_aw, bon_ak=bon_b[k], bon_bayar=bon_bayar)

# ------------------------------------------------------------------ pool, alokasi, upah langsung, biaya flok (K-29..K-34)
CO = {t: {} for t in T}
for i, t in enumerate(T):
    I = IINF[t]; cap = CAP[t]; pbs = v('L2.E4.PORSI_BERSAMA', '', t)
    pool = {'SDM tidak langsung': SD[t]['TIDAK_LANGSUNG']['tot'] * pbs, 'staf farm': SD[t]['STAF_PABRIK']['tot'] * pbs,
            'penyusutan kandang': peny_tuj(t, 'PABRIK') * pbs}
    for g_, id_ in POOL_DASAR_ID.items():
        pool[g_] = v(id_, '', t) * I * (1 + SK_ENERGI(t) if g_ == 'listrik dan air kandang' else 1) * pbs
    gerak = {'listrik dan air kandang': v('L2.E4.POOL_LISTRIK_TARIF', '', t) * cap['eh_tot'] * I * (1 + SK_ENERGI(t)) * pbs,
             'sanitasi dan biosekuriti': v('L2.E4.POOL_SANITASI_TARIF', '', t) * cap['eh_tot'] * I * pbs}
    gerak_tot = sum(gerak.values())
    luas = {h: v('L3.PRD06.LUAS_KANDANG_FLOK', ix(h=h), t) for h in H}
    bas = {'jam orang': {h: POPL[t][h]['jo'] for h in H}, 'ekor-hari': {h: POPL[t][h]['eh'] for h in H},
           'luas': luas, 'keluaran kg': {h: POPL[t][h]['keluaran'] for h in H}}
    var = {g_: pool[g_] * v('L2.E4.POOL_VAR_PCT', ix(g=g_), t) for g_ in G}
    tet = {g_: pool[g_] - var[g_] for g_ in G}
    serap = {g_: tet[g_] * cap['fs'] for g_ in G}
    idle_tetap = sum(tet[g_] - serap[g_] for g_ in G)
    tanpa_basis = sum((var[g_] + serap[g_] for g_ in G if sum(bas[POOL_BASIS[g_]].values()) == 0), Z)   # K-32 butir 4
    idle = idle_tetap + tanpa_basis
    Lg = SD[t]['LANGSUNG']
    for h in H:
        alok = {}
        for g_ in G:
            tb = sum(bas[POOL_BASIS[g_]].values())
            alok[g_] = (var[g_] + serap[g_]) * bas[POOL_BASIS[g_]][h] / tb if tb else Z
        ovh_gerak = gerak_tot * POPL[t][h]['eh'] / cap['eh_tot'] if cap['eh_tot'] else Z
        ovh_alok = sum(alok.values())
        upah = Lg['tot'] * pbs * POPL[t][h]['jo'] / cap['jo_tot']             # K-33
        ovh = ovh_alok + ovh_gerak
        biaya = PAKAN[t][h] + upah + ovh                                        # K-34
        pk = v('L3.PRD06.PORSI_KAPITAL_FASE', ix(h=h), t)
        CO[t][h] = dict(alok=alok, ovh_alok=ovh_alok, ovh_gerak=ovh_gerak, ovh=ovh, upah=upah, pakan=PAKAN[t][h], biaya=biaya,
                        pk=pk, kapital=biaya * pk, langsung=biaya * (1 - pk))
    CO[t]['_'] = dict(pool=pool, gerak=gerak, gerak_tot=gerak_tot, var=var, tet=tet, serap=serap, idle=idle, idle_tetap=idle_tetap,
                      tanpa_basis=tanpa_basis, bas=bas, luas=luas)

# ------------------------------------------------------------------ aset biologis (K-35, K-35a, K-35b)
O_BIO = {h: sa('L2.E4.BIO_BIAYA', ix(h=h)) for h in H}
O_ADJ = {h: sa('L2.E4.ADJ_NW', ix(h=h)) for h in H}
BIO = {t: {} for t in T}
for h in H:
    kh = ix(h=h)
    bio0, adj0 = O_BIO[h], O_ADJ[h]
    for i, t in enumerate(T):
        D = DAYS[t]; q = POPL[t][h]; c = CO[t][h]
        beli = BELI_TERNAK[t][h]
        tersedia = bio0 + beli + c['kapital']
        den = q['pop0'] + q['masuk']
        per_ekor = tersedia / den if den else Z
        kematian = (q['mati'] + q['cull']) * per_ekor
        panen_rp = q['panen'] * per_ekor
        umur_afkir = v('L3.PRD06.UMUR_AFKIR_HARI', kh, t)
        sisa_hari = max(F(D), umur_afkir - q['umur'] + D)
        p_amort = q['pl'] * D / sisa_hari
        amort = (tersedia - kematian - panen_rp) * p_amort
        bio = tersedia - kematian - panen_rp - amort
        hw = v('L2.E4.HARGA_WAJAR', kh, t); bj = v('L2.E4.BIAYA_JUAL_NW', kh, t); pnw = v('L2.E4.PORSI_NW', kh, t)
        nw = q['kg_hidup'] * hw * (1 - bj)
        adj = pnw * (nw - bio)
        nw_panen = q['panen_kg'] * hw * (1 - bj)
        lepas = pnw * (nw_panen - panen_rp)
        ubah = adj - adj0 + lepas
        tarif_plasma = v('L3.PRD06.TARIF_PLASMA_KG', kh, t)
        plasma = q['panen_kg'] * tarif_plasma
        telur_rp = c['langsung'] + amort                                        # K-36a
        pindah = panen_rp + lepas + plasma
        BIO[t][h] = dict(bio0=bio0, adj0=adj0, beli=beli, tersedia=tersedia, per_ekor=per_ekor, kematian=kematian, panen_rp=panen_rp,
                         umur_afkir=umur_afkir, sisa_hari=sisa_hari, p_amort=p_amort, amort=amort, bio=bio, hw=hw, bj=bj, pnw=pnw, nw=nw,
                         adj=adj, nw_panen=nw_panen, lepas=lepas, ubah=ubah, tarif_plasma=tarif_plasma, plasma=plasma,
                         telur_rp=telur_rp, pindah=pindah)
        bio0, adj0 = bio, adj
PLS = {}
up0 = sa('L2.E4.UTANG_PLASMA')
for t in T:
    tot = sum(BIO[t][h]['plasma'] for h in H)
    hbp = v('L3.PRD06.HARI_BAYAR_PLASMA', '', t)
    up = tot * hbp / DAYS[t]
    PLS[t] = dict(awal=up0, tot=tot, hbp=hbp, utang=up, bayar=tot - (up - up0))
    up0 = up

# ------------------------------------------------------------------ persediaan hasil (K-36a, K-36b)
PRD = {t: {} for t in T}
HSL = {t: {} for t in T}
for t in T:
    for h in H:
        for p in P:
            bm = v('L3.PRD06.BAURAN_GRADE', ix(h=h, p=p), t); bpn = v('L3.PRD06.BAURAN_PANEN_PRODUK', ix(h=h, p=p), t)
            kg = (POPL[t][h]['telur_kg'] * bm + POPL[t][h]['panen_kg'] * bpn) * (1 - v('L2.E4.SUSUT_PROSES', ix(p=p), t))
            rp = BIO[t][h]['telur_rp'] * bm + BIO[t][h]['pindah'] * bpn
            PRD[t][(h, p)] = dict(kg=kg, rp=rp, bm=bm, bpn=bpn)
O_STOK_P = {p: sa('L2.E4.STOK_KG', ix(p=p)) for p in P}
O_SALDO_P = {p: sa('L2.E4.SALDO_HASIL', ix(p=p)) for p in P}
for p in P:
    sk, sv = O_STOK_P[p], O_SALDO_P[p]
    for i, t in enumerate(T):
        D = DAYS[t]; kp = ix(p=p)
        prod = sum(PRD[t][(h, p)]['kg'] for h in H); masuk_rp = sum(PRD[t][(h, p)]['rp'] for h in H)
        dio = v('L3.PRD06.UMUR_STOK_HARI', kp, t); sp = v('L3.PRD06.SUSUT_STOK_PCT', kp, t)
        target = prod * dio / D
        susut = sk * sp
        jual = max(Z, sk + prod - target - susut)
        akhir = sk + prod - jual - susut
        avg = (sv + masuk_rp) / (sk + prod) if sk + prod != 0 else Z
        hpp = jual * avg; b_susut = susut * avg
        ev = sv + masuk_rp - hpp - b_susut
        HSL[t][p] = dict(sk=sk, sv=sv, prod=prod, masuk_rp=masuk_rp, dio=dio, sp=sp, target=target, susut=susut, jual=jual, akhir=akhir,
                         avg=avg, hpp=hpp, b_susut=b_susut, ev=ev)
        sk, sv = akhir, ev

# ------------------------------------------------------------------ penjualan (K-10..K-16)
REV = {t: {} for t in T}
AFK = {t: {} for t in T}
for t in T:
    for p in P:
        for c in C:
            kpc = ix(p=p, c=c)
            pk_ = v('L2.E4.PORSI_KANAL', kpc, t)
            vol = HSL[t][p]['jual'] * pk_
            h_ = v('L3.PRD06.HARGA_GRADE', kpc, t) * (1 + SK_HARGA(t))
            kot = vol * h_
            pot = kot * v('L2.E4.DISKON_PCT', kpc, t)
            kl = kot * v('L2.E4.KLAIM_PCT', kpc, t)
            ret = (kot - pot) * v('L2.E4.RETUR_PCT', kpc, t)
            REV[t][(p, c)] = dict(porsi=pk_, v=vol, h=h_, kot=kot, pot=pot, kl=kl, ret=ret, neto=kot - pot - kl - ret)
    for h in H:
        q = POPL[t][h]; kh = ix(h=h)
        AFK[t][h] = q['cull'] * q['bobot'] * v('L2.E4.PORSI_AFKIR_JUAL', kh, t) * v('L2.E4.HARGA_AFKIR', kh, t) * (1 + SK_HARGA(t))
VOL_C = {t: {c: sum(REV[t][(p, c)]['v'] for p in P) for c in C} for t in T}
NETO_C = {t: {c: sum(REV[t][(p, c)]['neto'] for p in P) for c in C} for t in T}

# ------------------------------------------------------------------ saldo pembuka
kc = lambda c: ix(c=c); kk_ = lambda k: ix(k=k)
O = dict(kas=sa('L1.15.KAS'), piutang={c: sa('L1.14.PIUTANG', kc(c)) for c in C}, ckpn={c: sa('L1.14.CKPN_SALDO', kc(c)) for c in C},
         um_pelanggan={c: sa('L1.14.UM_PELANGGAN', kc(c)) for c in C}, um_pemasok=sa('L1.14.UM_PEMASOK'),
         pinjaman={f_: sa('L1.12.PINJAMAN', ix(f=f_)) for f_ in FAS}, prepaid=O_PREPAID, akrual=sa('L1.12.AKRUAL'),
         provisi=sa('L1.12.PROVISI'), utang_bahan=sa('L1.14.UTANG_BAHAN'), utang_lain=sa('L1.14.UTANG_LAIN'),
         gaji={k: sa('L1.9.UTANG_GAJI', kk_(k)) for k in K}, bpjs={k: sa('L1.9.UTANG_BPJS', kk_(k)) for k in K},
         thr={k: sa('L1.9.UTANG_THR', kk_(k)) for k in K}, bonus={k: sa('L1.9.UTANG_BONUS', kk_(k)) for k in K},
         imbalan=sa('L1.9.LIAB_IMBALAN'), ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'), pt=sa('L1.13.PAJAK_TANGGUHAN_SALDO'),
         modal=sa('L1.13.MODAL'), saldo_laba=sa('L1.13.SALDO_LABA'), akum_oci=sa('L1.13.AKUM_OCI'), plasma=sa('L2.E4.UTANG_PLASMA'),
         rou=sum(sa('L1.12.ROU', ix(l=l)) for l in SEWA_L), liab_sewa=sum(sa('L1.12.LIAB_SEWA', ix(l=l)) for l in SEWA_L))
FASB = [f_ for f_ in FAS if (txt('L1.12.JENIS', ix(f=f_)) or ATR.get(('f', f_, 'L1.12.JENIS'))) == 'BERJANGKA']
FASR = [f_ for f_ in FAS if (txt('L1.12.JENIS', ix(f=f_)) or ATR.get(('f', f_, 'L1.12.JENIS'))) == 'REVOLVER']
assert len(FASR) == 1
RK = FASR[0]

def bs_open():
    piut = sum(O['piutang'].values()); ck = sum(O['ckpn'].values())
    pers = sum(O_SALDO_B.values()) + sum(O_SALDO_P.values())
    bio = sum(O_BIO.values()) + sum(O_ADJ.values())
    mka = piut - ck + pers + bio + O['um_pemasok'] + O['prepaid']                       # K-95†: PPN/PPh tidak di aset
    mkl = (O['utang_bahan'] + O['utang_lain'] + sum(O['um_pelanggan'].values()) + O['akrual'] + sum(O['thr'].values())
           + sum(O['gaji'].values()) + sum(O['bpjs'].values()) + sum(O['bonus'].values()) + O['imbalan']
           + O['pph'] + O['ppn'] + O['provisi'] + O['plasma'])                          # K-96†: bertanda
    fa = sum(AS[a]['h0'] - AS[a]['ak0'] + AS[a]['adp0'] for a in A)
    aset = O['kas'] + mka + fa + O['rou'] + O['pt']                                      # K-102†: pajak tangguhan bertanda
    liab = mkl + sum(O['pinjaman'].values()) + O['liab_sewa']
    return dict(mka=mka, mkl=mkl, aset=aset, liab=liab, pers=pers, fa=fa, bio=bio, ek=O['modal'] + O['saldo_laba'] + O['akum_oci'])
OPEN = bs_open()

# ------------------------------------------------------------------ laporan
R = {}
st = dict(kas=O['kas'], piut=dict(O['piutang']), ckpn=dict(O['ckpn']), akr=O['akrual'], ub=O['utang_bahan'], ul=O['utang_lain'],
          imb=O['imbalan'], ppn=O['ppn'], pph=O['pph'], pin={f_: O['pinjaman'][f_] for f_ in FAS}, modal=O['modal'],
          ug=dict(O['gaji']), ubp=dict(O['bpjs']), lsp_ytd=Z, kor_ytd=Z, pph_ytd=Z, prov=O['provisi'], pt=O['pt'], oci=O['akum_oci'],
          ump=dict(O['um_pelanggan']), umpk=O['um_pemasok'], sl=O['saldo_laba'])
prev = dict(mka=OPEN['mka'], mkl=OPEN['mkl'])
TPPN = None
for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]
    TPPN = v('L1.13.TARIF_PPN', '', t); PMASUK = v('L1.13.PORSI_PPN_MASUKAN', '', t)
    PKENA = {c: v('L1.13.PORSI_KENA_PPN', kc(c), t) for c in C}
    rev = REV[t]; neto_c = NETO_C[t]
    afkir = sum(AFK[t].values())
    internal = Z                                                                # K-17
    pend = sum(neto_c.values()) + afkir - internal                              # K-16
    # beban pokok (K-37)
    hpp_p = sum(HSL[t][p]['hpp'] for p in P); idle = CO[t]['_']['idle']
    kematian = sum(BIO[t][h]['kematian'] for h in H); susut = sum(HSL[t][p]['b_susut'] for p in P)
    varians = Z
    hpp = hpp_p + idle + kematian + susut + varians
    # beban penjualan (K-40..K-44)
    kirim = sum(VOL_C[t][c] * v('L1.8.KIRIM_UNIT', kc(c), t) for c in C)
    komisi = sum(neto_c[c] * v('L1.8.KOMISI_PCT', kc(c), t) for c in C)
    promosi = v('L1.8.PROMOSI_DASAR', '', t) * I
    listing = sum(v('L1.8.LISTING', kc(c), t) for c in C)
    khusus = sum(v('L2.E4.BEBAN_JUAL_LAIN', kc(c), t) for c in C)
    piut = {c: neto_c[c] * (1 + PKENA[c] * TPPN) * v('L1.14.DSO', kc(c), t) / D for c in C}
    ckpn = {c: piut[c] * v('L1.14.CKPN_PCT', kc(c), t) for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = peny_tuj(t, 'JUAL')
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + khusus
    # beban umum (K-45)
    ga = {id_: sum(v(id_, ix(d=d_), t) for d_ in DEPTS) * I for id_ in GA_ID}
    ga_tot = sum(ga.values())
    peny_umum = peny_tuj(t, 'UMUM')
    imbal = v('L1.9.IMBALAN_KERJA', '', t)
    bersama = v('L1.18.BIAYA_BERSAMA', '', t) * v('L1.18.PORSI_ENTITAS', '', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + imbal + PP[t]['amort'] + bersama
    # lain-lain, keuangan (K-100)
    laba_lepas = sum(FA[t][a]['laba'] for a in A)
    prov_b = v('L1.12.PROVISI_BEBAN', '', t); prov_p = v('L1.12.PROVISI_PAKAI', '', t)
    lain_in = v('L1.15.LAIN_LAIN', '', t)
    ubah_nw = sum(BIO[t][h]['ubah'] for h in H)
    lain = laba_lepas + lain_in - prov_b + ubah_nw
    ebit = pend - hpp - bj - bu + lain
    peny_tot = sum(FA[t][a]['peny'] for a in A) + sum(LS[t][l]['peny'] for l in SEWA_L)
    bunga_f = {f_: st['pin'][f_] * v('L1.12.BUNGA_PCT', ix(f=f_), t) / 12 for f_ in FAS}
    bunga_sewa = sum(LS[t][l]['bunga'] for l in SEWA_L)
    pdpt_bunga = v('L1.15.PDPT_BUNGA', '', t)
    keu = sum(bunga_f.values()) + bunga_sewa - pdpt_bunga
    lsp = ebit - keu
    # pajak (K-83..K-87)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += v('L1.13.KOREKSI', '', t)
    pkp = st['lsp_ytd'] + st['kor_ytd'] - v('L1.13.RUGI_FISKAL_AWAL', '', t)
    pph_ytd = max(Z, pkp) * v('L1.13.TARIF_PPH', '', t)
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    pt = v('L1.13.PAJAK_TANGGUHAN_SALDO', '', t); b_pt = st['pt'] - pt
    lb = lsp - pph - b_pt
    ukur = v('L1.9.UKUR_ULANG', '', t); oci = -ukur
    pesangon = v('L1.9.BAYAR_PESANGON', '', t)
    # PPN (K-80..K-82)
    ppn_k = (sum(neto_c[c] * PKENA[c] for c in C) + afkir) * TPPN
    beli_bahan = sum(BHN[t][m]['beli_rp'] for m in M); beli_ternak = sum(BELI_TERNAK[t].values())
    beli_b = beli_bahan + beli_ternak
    pool_tunai = sum(CO[t]['_']['pool'][g_] for g_ in POOL_DASAR_ID) + CO[t]['_']['gerak_tot']
    dasar_lain = ga_tot + pool_tunai + kirim + promosi + listing + khusus
    capex = sum(FA[t][a]['capex'] for a in A)
    ppn_m = (beli_b + dasar_lain + capex) * TPPN * PMASUK
    setor = max(Z, st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph25 = v('L1.13.PPH25', '', t); pph29 = v('L1.13.BAYAR_PPH29', '', t)
    pph_akhir = st['pph'] + pph - pph25 - pph29
    # modal kerja (K-90..K-96)
    fmasuk = 1 + TPPN * PMASUK
    ub = beli_b * fmasuk * v('L1.14.DPO_BAHAN', '', t) / D
    ul = dasar_lain * fmasuk * v('L1.14.DPO_LAIN', '', t) / D
    akr = (ga_tot + pool_tunai) * v('L1.12.HARI_AKRUAL', '', t) / D
    imb = st['imb'] + imbal - pesangon + ukur
    prov = st['prov'] + prov_b - prov_p
    pers_bahan = sum(BHN[t][m]['ev'] for m in M); pers_hasil = sum(HSL[t][p]['ev'] for p in P)
    bio_biaya = sum(BIO[t][h]['bio'] for h in H); bio_adj = sum(BIO[t][h]['adj'] for h in H)
    ump = {c: v('L1.14.UM_PELANGGAN', kc(c), t) for c in C}; umpk = v('L1.14.UM_PEMASOK', '', t)
    plasma = PLS[t]['utang']
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    mka = sum(piut.values()) - sum(ckpn.values()) + pers_bahan + pers_hasil + bio_biaya + bio_adj + umpk + PP[t]['akhir']
    mkl = (ub + ul + sum(ump.values()) + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + prov + plasma)
    # arus kas (K-103)
    op = lb + peny_tot + b_pt - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl']) - ukur
    hasil = sum(FA[t][a]['hasil'] for a in A)
    inv = hasil - capex
    setor_modal = v('L1.13.SETOR_MODAL', '', t); dividen = v('L1.13.DIVIDEN', '', t)
    cair = sum(v('L1.12.CAIR', ix(f=f_), t) for f_ in FASB); angs = sum(v('L1.12.ANGSURAN', ix(f=f_), t) for f_ in FASB)
    pokok_sewa = sum(LS[t][l]['pokok'] for l in SEWA_L)
    fin0 = cair - angs - pokok_sewa + setor_modal - dividen
    kas_pre = st['kas'] + op + inv + fin0
    kas_min = v('L1.12.KAS_MIN', '', t); plafon = v('L1.12.PLAFON', ix(f=RK), t)
    if kas_pre < kas_min:
        rv = min(kas_min - kas_pre, plafon - st['pin'][RK])
    else:
        rv = -min(kas_pre - kas_min, st['pin'][RK])
    fin = fin0 + rv
    kas = kas_pre + rv
    # kas metode langsung (pemeriksaan terpisah)
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['upah_hb'] - (SD[t][k]['ug'] - st['ug'][k]) +
                  SD[t][k]['bpjs'] - (SD[t][k]['ub'] - st['ubp'][k]) + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    masuk = (sum(neto_c[c] * (1 + PKENA[c] * TPPN) for c in C) - (sum(piut.values()) - sum(st['piut'].values()))
             + afkir * (1 + TPPN) + (sum(ump.values()) - sum(st['ump'].values()))
             + hasil + pdpt_bunga + lain_in + setor_modal + cair + max(Z, rv))
    keluar = (beli_b * fmasuk - (ub - st['ub']) + dasar_lain * fmasuk - (ul - st['ul']) - (akr - st['akr'])
              + (umpk - st['umpk']) + komisi + bersama + PLS[t]['bayar']
              + sdm_kas + pesangon + prov_p + PP[t]['bayar'] + capex * fmasuk + sum(LS[t][l]['bayar'] for l in SEWA_L)
              + sum(bunga_f.values()) + angs + setor + pph25 + pph29 + dividen + max(Z, -rv))
    kas_langsung = st['kas'] + masuk - keluar
    # neraca (K-102)
    fa_h = sum(FA[t][a]['h'] for a in A); fa_ak = sum(FA[t][a]['ak'] for a in A); adp = sum(FA[t][a]['adp'] for a in A)
    pin = dict(st['pin'])
    for f_ in FASB: pin[f_] = pin[f_] + v('L1.12.CAIR', ix(f=f_), t) - v('L1.12.ANGSURAN', ix(f=f_), t)
    pin[RK] = pin[RK] + rv
    modal = st['modal'] + setor_modal
    sl = st['sl'] + lb - dividen
    akum_oci = st['oci'] + oci
    rou = sum(LS[t][l]['rou'] for l in SEWA_L); liab_sewa = sum(LS[t][l]['liab'] for l in SEWA_L)
    aset = kas + mka + (fa_h - fa_ak) + adp + rou + pt
    liab = mkl + sum(pin.values()) + liab_sewa
    ek = modal + sl + akum_oci
    R[t] = dict(rev=rev, neto_c=neto_c, afkir=afkir, pend=pend, hpp_p=hpp_p, idle=idle, kematian=kematian, susut=susut, hpp=hpp,
                kirim=kirim, komisi=komisi, promosi=promosi, listing=listing, khusus=khusus, piut=piut, ckpn=ckpn,
                ckpn0=sum(st['ckpn'].values()), piut0=sum(st['piut'].values()), bck=bck, peny_jual=peny_jual, bj=bj, ga=ga,
                ga_tot=ga_tot, peny_umum=peny_umum, imbal=imbal, bersama=bersama, bu=bu, laba_lepas=laba_lepas, prov_b=prov_b,
                prov_p=prov_p, prov=prov, prov0=st['prov'], lain_in=lain_in, ubah_nw=ubah_nw, lain=lain, ebit=ebit, peny_tot=peny_tot,
                ebitda=ebit + peny_tot, bunga_f=bunga_f, bunga_sewa=bunga_sewa, pdpt_bunga=pdpt_bunga, keu=keu, lsp=lsp, pkp=pkp,
                pph_ytd=pph_ytd, pph=pph, pt=pt, pt0=st['pt'], b_pt=b_pt, lb=lb, ukur=ukur, oci=oci, akum_oci=akum_oci,
                pesangon=pesangon, ppn_k=ppn_k, beli_bahan=beli_bahan, beli_ternak=beli_ternak, beli_b=beli_b, pool_tunai=pool_tunai,
                dasar_lain=dasar_lain, capex=capex, ppn_m=ppn_m, setor=setor, ppn_awal=st['ppn'], ppn_akhir=ppn_akhir,
                pph_awal=st['pph'], pph25=pph25, pph29=pph29, pph_akhir=pph_akhir, ub=ub, ul=ul, akr=akr, imb=imb, imb0=st['imb'],
                pers_bahan=pers_bahan, pers_hasil=pers_hasil, bio_biaya=bio_biaya, bio_adj=bio_adj, ump=ump, umpk=umpk,
                plasma=plasma, thr=thr, bon=bon, ug=ug, ubp=ubp, mka=mka, mkl=mkl, mka0=prev['mka'], mkl0=prev['mkl'], op=op,
                hasil=hasil, inv=inv, setor_modal=setor_modal, dividen=dividen, cair=cair, angs=angs, pokok_sewa=pokok_sewa,
                fin0=fin0, kas_pre=kas_pre, kas_min=kas_min, rv=rv, fin=fin, kas0=st['kas'], kas=kas, kas_langsung=kas_langsung,
                masuk=masuk, keluar=keluar, fa_h=fa_h, fa_ak=fa_ak, adp=adp, pin=pin, pin0=dict(st['pin']), modal=modal, sl=sl,
                sl0=st['sl'], aset=aset, liab=liab, ek=ek, rou=rou, liab_sewa=liab_sewa, prepaid=PP[t]['akhir'], sdm_kas=sdm_kas,
                PKENA=PKENA, PMASUK=PMASUK, TPPN=TPPN)
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, pin=pin, sl=sl,
              modal=modal, ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K}, prov=prov, pt=pt,
              oci=akum_oci, ump=ump, umpk=umpk)
    prev = dict(mka=mka, mkl=mkl)

# ------------------------------------------------------------------ pemeriksaan sendiri
# ------------------------------------------------------------------ revisi 11: akun TB BIAYA_DISERAP (bagian O, K-34)
def biaya_diserap(t):
    """biaya konversi semua flok bulan itu, seluruhnya (tanpa porsi dikapitalisasi): (upah langsung K-33, overhead K-32)"""
    return sum((F(CO[t][h]['upah']) for h in H), F(0)), sum((F(CO[t][h]['ovh']) for h in H), F(0))
def biaya_diserap_uji(t):
    """jalan kedua (butir Pemeriksaan bagian O): SDM LANGSUNG + sembilan pool + bagian mengikuti kegiatan - menganggur"""
    c_ = CO[t]['_']
    return SD[t]['LANGSUNG']['tot'] + sum(c_['pool'].values()) + c_['gerak_tot'] - c_['idle']

def periksa():
    out = []
    out.append(('2026-12', 'neraca pembuka: aset - liab - ekuitas', OPEN['aset'] - OPEN['liab'] - OPEN['ek']))
    out.append(('2026-12', 'tb_awal berjumlah nol', sum(TB0.values())))
    bio_prev = OPEN['bio'] + sum(O_SALDO_P.values())
    for i, t in enumerate(T):
        x = R[t]; c_ = CO[t]['_']
        out.append((t, 'aset - liab - ekuitas', x['aset'] - x['liab'] - x['ek']))
        out.append((t, 'kas tidak langsung - kas langsung', x['kas'] - x['kas_langsung']))
        out.append((t, 'kas awal + arus kas bersih - kas akhir', x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']))
        for h in H:
            q = POPL[t][h]; b_ = BIO[t][h]
            out.append((t, f'mutasi ekor {h}', q['pop0'] + q['masuk'] - q['mati'] - q['cull'] - q['panen'] - q['pop']))
            out.append((t, f'ekor: tersedia = mati mort + cull + hidup {h}', q['tersedia'] - q['mati_mort'] - q['cull'] - q['hidup']))
            out.append((t, f'mutasi Rp aset biologis {h}',
                        b_['bio0'] + b_['beli'] + CO[t][h]['kapital'] - b_['kematian'] - b_['panen_rp'] - b_['amort'] - b_['bio']))
            out.append((t, f'biaya per ekor x ekor = biaya tersedia {h}',
                        b_['per_ekor'] * (q['pop'] + q['mati'] + q['cull'] + q['panen']) - b_['tersedia']))
            out.append((t, f'biaya flok = kapital + langsung {h}', CO[t][h]['biaya'] - CO[t][h]['kapital'] - CO[t][h]['langsung']))
            for nm in ('bm', 'bpn'):
                tot = sum(PRD[t][(h, p)][nm] for p in P)
                need = (BIO[t][h]['telur_rp'] != 0 or q['telur_kg'] != 0) if nm == 'bm' else (q['panen'] != 0)
                if need: out.append((t, f'bauran {nm} berjumlah 1 {h}', tot - 1))
        for m in M:
            v_ = BHN[t][m]
            out.append((t, f'mutasi unit bahan {m}', v_['su'] + v_['beli'] - v_['pakai'] - v_['akhir']))
            out.append((t, f'saldo Rp bahan = stok akhir x rata-rata {m}', v_['ev'] - v_['akhir'] * v_['avg']))
            out.append((t, f'bahan dipakai = jumlah biaya bahan flok {m}', v_['dipakai'] - sum(USE[t][(h, m)]['ren'] * v_['avg'] for h in H)))
        for p in P:
            v_ = HSL[t][p]
            out.append((t, f'mutasi kg produk {p}', v_['sk'] + v_['prod'] - v_['jual'] - v_['susut'] - v_['akhir']))
            out.append((t, f'saldo Rp produk = stok akhir x rata-rata {p}', v_['ev'] - v_['akhir'] * v_['avg']))
            out.append((t, f'volume jual produk = jumlah kanal {p}', v_['jual'] - sum(REV[t][(p, c)]['v'] for c in C)))
        out.append((t, 'pool dasar - (alokasi + menganggur)', sum(c_['pool'].values()) - sum(CO[t][h]['ovh_alok'] for h in H) - c_['idle']))
        out.append((t, 'gerak - alokasi gerak', c_['gerak_tot'] - sum(CO[t][h]['ovh_gerak'] for h in H)))
        out.append((t, 'SDM langsung - upah flok', SD[t]['LANGSUNG']['tot'] - sum(CO[t][h]['upah'] for h in H)))
        out.append((t, 'biaya masuk persediaan hasil = biaya telur + biaya panen pindah',
                    sum(HSL[t][p]['masuk_rp'] for p in P) - sum(BIO[t][h]['telur_rp'] + BIO[t][h]['pindah'] for h in H)))
        out.append((t, 'utang plasma: awal + biaya - bayar - akhir', PLS[t]['awal'] + PLS[t]['tot'] - PLS[t]['bayar'] - PLS[t]['utang']))
        now = x['bio_biaya'] + x['bio_adj'] + x['pers_hasil']
        out.append((t, 'aset biologis + persediaan hasil menutup',
                    bio_prev + sum(CO[t][h]['biaya'] for h in H) + x['beli_ternak'] + PLS[t]['tot'] + x['ubah_nw']
                    - x['kematian'] - x['hpp_p'] - x['susut'] - now))
        bio_prev = now
        sifat_farm = (sum(BHN[t][m]['dipakai'] for m in M) + sum(SD[t][k]['tot'] for k in ('LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK'))
                      + peny_tuj(t, 'PABRIK') + x['pool_tunai'])
        out.append((t, 'biaya farm menurut sifat = biaya flok + menganggur', sifat_farm - sum(CO[t][h]['biaya'] for h in H) - x['idle']))
        for g_ in G:
            out.append((t, f'basis pool tidak nol {g_}', Z if sum(c_['bas'][POOL_BASIS[g_]].values()) != 0 else F(1)))
        out.append((t, 'jam orang semua flok tidak nol', Z if CAP[t]['jo_tot'] else F(1)))
        for p in P:
            out.append((t, f'pembagi biaya per kg tidak nol {p}', Z if HSL[t][p]['sk'] + HSL[t][p]['prod'] else F(1)))
        for m in M:
            out.append((t, f'pembagi harga rata-rata tidak nol {m}', Z if BHN[t][m]['su'] + BHN[t][m]['beli'] else F(1)))
    return out

if __name__ == '__main__':
    fl = lambda x, n=1: round(float(x), n)
    for i, t in enumerate(T):
        x = R[t]; cap = CAP[t]
        print('==', t, 'util', fl(cap['util'], 4), 'fs', fl(cap['fs'], 4), 'eh', fl(cap['eh_tot']), 'idle', rnd(x['idle']))
        for h in H:
            q = POPL[t][h]; b_ = BIO[t][h]; c = CO[t][h]
            print('  ', h[:22], 'pop', fl(q['pop'], 2), 'panen', fl(q['panen'], 2), 'eh', fl(q['eh']), 'umur', fl(q['umur']), 'bobot', fl(q['bobot'], 3),
                  'telur', fl(q['telur_kg']), 'pakan', rnd(c['pakan']), 'upah', rnd(c['upah']), 'ovh', rnd(c['ovh']),
                  'per_ekor', rnd(b_['per_ekor']), 'bio', rnd(b_['bio']), 'adj', rnd(b_['adj']), 'ubah', rnd(b_['ubah']), 'amort', rnd(b_['amort']))
        print('  eh_s', {s: fl(v_) for s, v_ in cap['eh_s'].items()}, 'kurang', {s: fl(v_) for s, v_ in cap['kurang'].items()})
        for m in M:
            v_ = BHN[t][m]; print('    ', m[:12], 'pakai', fl(v_['pakai']), 'target', fl(v_['target']), 'beli', fl(v_['beli']), 'avg', fl(v_['avg'], 2), 'ev', rnd(v_['ev']))
        for p in P:
            v_ = HSL[t][p]; print('    ', p[:20], 'prod', fl(v_['prod']), 'jual', fl(v_['jual']), 'akhir', fl(v_['akhir']), 'avg', fl(v_['avg'], 2), 'hpp', rnd(v_['hpp']), 'ev', rnd(v_['ev']))
        print(' pend', rnd(x['pend']), 'hpp', rnd(x['hpp']), 'bj', rnd(x['bj']), 'bu', rnd(x['bu']), 'lain', rnd(x['lain']), 'ebit', rnd(x['ebit']),
              'keu', rnd(x['keu']), 'lsp', rnd(x['lsp']), 'pph', rnd(x['pph']), 'lb', rnd(x['lb']))
        print(' kas', rnd(x['kas']), 'op', rnd(x['op']), 'rv', rnd(x['rv']), 'ppn', rnd(x['ppn_akhir']), 'pph', rnd(x['pph_akhir']), 'aset', rnd(x['aset']))
    chk = periksa()
    bad = [(t, n, float(v_)) for t, n, v_ in chk if v_ != 0]
    print('periksa:', len(chk), 'butir; selisih tidak nol =', bad)
