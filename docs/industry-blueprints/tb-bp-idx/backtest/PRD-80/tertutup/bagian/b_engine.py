# ================================================================== ENGINE E3 + LAPIS KHUSUS (bagian B-E kebijakan)
# ---- K-20 kalender unit, henti, jam tersedia, kapasitas
def henti(s, t): return g3('HENTI_LAIN', t, ix(('s', s))) + g3('HARI_HENTI_TA', t) / DAYS[t]
def jam_tersedia(s, t):
    q = ix(('s', s))
    return HK[t] * g3('SHIFT_PROSES', t, q) * g3('JAM_SHIFT_PROSES', t, q) * g3('LINI_PROSES', t, q) * (1 - henti(s, t))
def kap_bulan(s, t): return jam_tersedia(s, t) * g3('KAP_JAM_PROSES', t, ix(('s', s)))

# ---- K-10 umpan gabungan dan volume jual
def gab(p, t): return g3('GABUNGAN', t, ix(('p', p)))
def umpan_olah(t): return kap_bulan(S_UTAMA, t) * g3('FAKTOR_OPERASI', t) - g3('TARGET_LAIN', t, ix(('p', P_JASA)))
def y_gab(t): return sum(gab(p, t) * g3('HASIL_PCT', t, ix(('p', p))) for p in P)
def vol_dasar(p, t):
    q = ix(('p', p))
    return gab(p, t) * umpan_olah(t) * g3('HASIL_PCT', t, q) + (1 - gab(p, t)) * g3('TARGET_LAIN', t, q)
def vol(p, c, t): return vol_dasar(p, t) * g3('SHARE_KANAL', t, ix(('p', p), ('c', c))) * (1 + SK['SKEN_VOL'][t])
JUAL = {t: {p: sum(vol(p, c, t) for c in C) for p in P} for t in T}

# ---- K-12 harga komersial dan bobot nilai jual relatif (K-24)
def harga_kom(p, t):
    q = ix(('p', p))
    return (g3('HARGA_ACUAN_USD', t, q) + g3('PREMI_USD', t, q)) * KURS[t] * (1 + g3('PENYESUAIAN_HARGA', t, q))
def nrv_p(p, t): return harga_kom(p, t) * (1 + SK['SKEN_HARGA'][t]) - g3('BIAYA_LANJUT', t, ix(('p', p)))
def s_rsv(t): return sum(gab(p, t) * g3('HASIL_PCT', t, ix(('p', p))) * nrv_p(p, t) for p in P)
def bobot_rsv(p, t):
    sr = s_rsv(t)
    return (gab(p, t) * nrv_p(p, t) * y_gab(t) / sr if sr else F(0)) + (1 - gab(p, t))
def porsi_utama(p, t): return g3('PORSI_UTAMA', t, ix(('p', p)))
def bobot_utama(p, t): return porsi_utama(p, t) * bobot_rsv(p, t)

# ---- K-21 rute dan rendemen
def lewat(p, s): return gs('L2.E3.TIDAK_LEWAT', ix(('p', p), ('s', s))) != 'YA'
def rend_isi(p, s, t):
    if s == S_UTAMA: return gab(p, t) * y_gab(t) + (1 - gab(p, t))
    if s == S_PUPUK: return porsi_utama(p, t) + (1 - porsi_utama(p, t)) * g3('REND_PUPUK', t)
    if kosong('L2.E3.REND_PCT', t, ix(('p', p), ('s', s))): return None
    return g('L2.E3.REND_PCT', t, ix(('p', p), ('s', s)))
def rend(p, s, t):
    if not lewat(p, s): return F(1)
    r = rend_isi(p, s, t)
    return F(1) if r is None else r
REND = {t: {p: {s: rend(p, s, t) for s in S} for p in P} for t in T}

# ---- K-23 rencana barang jadi + alur massa
PR = {t: {} for t in T}
for p in P:
    awal = sa('L2.E3.STOK_JADI_UNIT', ix(('p', p)))
    for i, t in enumerate(T):
        q = ix(('p', p))
        nxt = JUAL[nxt_t(i)][p]
        target = nxt * g3('DIO_PRODUK', t, q) / DAYS[t]
        hapus = awal * g3('SUSUT_TANGKI', t, q)
        prod = max(F(0), JUAL[t][p] + target + hapus - awal)
        akhir = awal + prod - JUAL[t][p] - hapus
        rantai, uin, uout = {}, {}, {}
        for k_, s in enumerate(S):
            hp = F(1)
            for s2 in S[k_:]: hp *= REND[t][p][s2]
            rantai[s] = prod / hp
            uin[s] = rantai[s] if lewat(p, s) else F(0)
            uout[s] = uin[s] * REND[t][p][s]
        PR[t][p] = dict(awal=awal, jual=JUAL[t][p], target=target, hapus=hapus, prod=prod, akhir=akhir, nxt=nxt,
                        uin=uin, uout=uout, input=rantai[S[0]])
        awal = akhir

# ---- K-22 jam mesin, jam orang, utilisasi (tanpa shift tambahan: cadangan kosong)
def jm_unit(p, s, t):
    if s == S_UTAMA: return g3('JAM_DASAR_UTAMA', t) * bobot_utama(p, t)
    if s == S_PUPUK: return g3('JAM_DASAR_PUPUK', t) * (1 - porsi_utama(p, t))
    return g('L2.E3.JAM_MESIN_UNIT', t, ix(('p', p), ('s', s)))
def jo_unit(p, s, t):
    if s == S_UTAMA: return g3('ORANG_DASAR_UTAMA', t) * bobot_utama(p, t)
    if s == S_PUPUK: return g3('ORANG_DASAR_PUPUK', t) * (1 - porsi_utama(p, t))
    return g('L2.E3.JAM_ORANG_UNIT', t, ix(('p', p), ('s', s)))
KAPN = {t: g3('KAP_NORMAL_PROSES', t) for t in T}
CAP = {}
for t in T:
    avail = {s: jam_tersedia(s, t) for s in S}
    jps = {s: HK[t] * g3('JAM_SHIFT_PROSES', t, ix(('s', s))) * g3('LINI_PROSES', t, ix(('s', s))) * (1 - henti(s, t)) for s in S}
    JMU = {(p, s): jm_unit(p, s, t) for p in P for s in S}
    JOU = {(p, s): jo_unit(p, s, t) for p in P for s in S}
    jm_s = {s: sum(PR[t][p]['uin'][s] * JMU[(p, s)] for p in P) for s in S}
    jo_s = {s: sum(PR[t][p]['uin'][s] * JOU[(p, s)] for p in P) for s in S}
    util = {s: (jm_s[s] / avail[s] if avail[s] != 0 else F(0)) for s in S}
    umax = max(util.values())
    fs = min(F(1), umax / KAPN[t])
    cad = {s: g('L2.E3.SHIFT_CADANGAN', t, ix(('s', s))) for s in S}
    assert not any(cad.values())
    shift = {s: 0 for s in S}; biaya_shift = {s: F(0) for s in S}
    jm_p = {p: sum(PR[t][p]['uin'][s] * JMU[(p, s)] for s in S) for p in P}
    jo_p = {p: sum(PR[t][p]['uin'][s] * JOU[(p, s)] for s in S) for p in P}
    hc = {s: g3('ORANG_LINI', t, ix(('s', s))) * g3('LINI_PROSES', t, ix(('s', s))) * g3('SHIFT_PROSES', t, ix(('s', s))) for s in S}
    CAP[t] = dict(avail=avail, jps=jps, JMU=JMU, JOU=JOU, jm_s=jm_s, jo_s=jo_s, util=util, umax=umax, fs=fs, shift=shift,
                  biaya_shift=biaya_shift, jm_p=jm_p, jo_p=jo_p, jm_tot=sum(jm_p.values()), jo_tot=sum(jo_p.values()),
                  penentu=max(S, key=lambda s: util[s]), hc=hc, kap={s: kap_bulan(s, t) for s in S})

# ---- K-23a/K-23b produk ikutan
def koef_ik(p, b, t): return g3('KOEF_IKUT', t, ix(('p', p), ('b', b)))
def bentuk_pb(t, p, b): return PR[t][p]['uin'][S_UTAMA] * koef_ik(p, b, t)
IK = {t: {} for t in T}
for b in B:
    qb = ix(('b', b))
    su, sv = sa('L2.E3.STOK_IKUTAN_UNIT', qb), sa('L2.E3.SALDO_IKUTAN', qb)
    for i, t in enumerate(T):
        harga = g3('HARGA_IKUT', t, qb) * (1 + SK['SKEN_HARGA'][t])
        bj_pct = g3('BIAYA_JUAL_IKUT', t, qb)
        nrv = harga * (1 - bj_pct)
        per_p = {p: bentuk_pb(t, p, b) for p in P}
        bentuk = sum(per_p.values())
        bentuk_n = sum(bentuk_pb(nxt_t(i), p, b) for p in P)
        masuk = bentuk * nrv
        target = bentuk_n * g3('DIO_IKUT', t, qb) / DAYS[t]
        ju = max(F(0), su + bentuk - target)
        avg = (sv + masuk) / (su + bentuk) if su + bentuk != 0 else F(0)
        hpp = ju * avg
        pdpt = ju * harga
        bjual = pdpt * bj_pct
        IK[t][b] = dict(su=su, sv=sv, harga=harga, nrv=nrv, per_p=per_p, bentuk=bentuk, masuk=masuk, target=target, ju=ju, avg=avg,
                        hpp=hpp, pdpt=pdpt, bjual=bjual, eu=su + bentuk - ju, ev=sv + masuk - hpp)
        su, sv = IK[t][b]['eu'], IK[t][b]['ev']
KREDIT = {t: {p: sum(IK[t][b]['per_p'][p] * IK[t][b]['nrv'] for b in B) for p in P} for t in T}

# ---- K-24..K-27 bahan
def resep_masuk(p, m, t):
    if m == M_UMPAN: return gab(p, t) * bobot_rsv(p, t)
    if m == M_GAS: return g3('RESEP_GAS', t, ix(('p', p)))
    return F(0)
def resep_keluar(p, m, t): return g3('RESEP_KIMIA', t, ix(('p', p))) if m == M_KIMIA else F(0)
def pakai_qty(t, p, m):
    r = PR[t][p]; rw = g3('REWORK_OFFSPEC', t, ix(('p', p)))
    return r['input'] * resep_masuk(p, m, t) * (1 - rw) + r['prod'] * resep_keluar(p, m, t)
def harga_bahan(m, t):
    if m == M_UMPAN: lok, usd = g3('BIAYA_DARAT_UMPAN', t), g3('ACUAN_UMPAN_USD', t) + g3('PREMI_UMPAN_USD', t)
    elif m == M_GAS: lok, usd = F(0), g3('HARGA_GAS_USD', t)
    else: lok, usd = g3('HARGA_KIMIA', t), F(0)
    return (lok + usd * KURS[t]) * (1 + SK['SKEN_BAHAN'][t])
DIO_B = {M_UMPAN: 'DIO_UMPAN', M_KIMIA: 'DIO_KIMIA'}
USE = {t: {(p, m): pakai_qty(t, p, m) for p in P for m in M} for t in T}
BH = {t: {} for t in T}
for m in M:
    sq, sv = sa('L2.E3.STOK_UNIT', ix(('m', m))), sa('L2.E3.SALDO_BAHAN', ix(('m', m)))
    for i, t in enumerate(T):
        use = sum(USE[t][(p, m)] for p in P)
        use_n = sum(USE[nxt_t(i)][(p, m)] for p in P)
        dio = g3(DIO_B[m], t) if m in DIO_B else F(0)
        target = use_n * dio / DAYS[t]
        beli = max(F(0), use + target - sq)
        h = harga_bahan(m, t)
        beli_rp = beli * h
        avg = (sv + beli_rp) / (sq + beli) if sq + beli != 0 else F(0)
        use_rp = use * avg
        BH[t][m] = dict(sq=sq, sv=sv, use=use, target=target, beli=beli, h=h, beli_rp=beli_rp, avg=avg, use_rp=use_rp,
                        eq=sq + beli - use, ev=sv + beli_rp - use_rp)
        sq, sv = BH[t][m]['eq'], BH[t][m]['ev']

# ---- K-28 energi proses
def en_unit(p, s, j, t):
    if s == S_UTAMA and j == J_GAS: return g3('ENERGI_GAS_UTAMA', t) * bobot_utama(p, t)
    if s == S_UTAMA and j == J_LIS: return g3('ENERGI_LISTRIK_UTAMA', t) * bobot_utama(p, t)
    if s == S_PUPUK and j == J_GAS: return g3('ENERGI_GAS_PUPUK', t) * (1 - porsi_utama(p, t))
    return g('L2.E3.ENERGI_UNIT', t, ix(('p', p), ('s', s), ('j', j)))
def harga_en(j, t): return g3('HARGA_GAS_USD', t) * KURS[t] if j == J_GAS else g3('HARGA_LISTRIK_BELI', t)
EN = {t: {} for t in T}
for t in T:
    for p in P:
        q_j = {j: sum(PR[t][p]['uin'][s] * en_unit(p, s, j, t) for s in S) for j in J}
        rp = sum(q_j[j] * harga_en(j, t) for j in J) * IINF[t] * (1 + SK['SKEN_ENERGI'][t])
        EN[t][p] = dict(q=q_j, tot=rp)

# ---- K-39 aset kelolaan engine (katalis, turnaround, hak ambil-atau-bayar), K-39a provisi pembongkaran
EG = {}
kat, ta, top = sa(L3 + 'SALDO_KAT'), sa(L3 + 'SALDO_TA'), sa(L3 + 'SALDO_TOP')
aset_e, prov = sa('L2.E3.SALDO_ASET_LAIN'), sa('L2.E3.SALDO_PROVISI_LAIN')
for t in T:
    gas_ambil = BH[t][M_GAS]['use']
    kurang = max(F(0), g3('MIN_GAS_HARIAN', t) * DAYS[t] * g3('MIN_GAS_PCT', t) - gas_ambil)
    bayar = kurang * BH[t][M_GAS]['h']
    hangus = bayar * (1 - g3('PORSI_BISA_DIAMBIL', t))
    am_top = (top + bayar - hangus) * g3('PAKAI_SUSULAN', t) / g3('SISA_SUSULAN', t)
    pasang = g3('KATALIS_PASANG', t)
    am_kat = (kat + pasang) * umpan_olah(t) / g3('KAP_KATALIS', t)
    ta_kap, ta_hapus = g3('TA_BIAYA_KAP', t), g3('TA_HAPUS_SISA', t)
    am_ta = (ta + ta_kap) / g3('SISA_BULAN_TA', t)
    capex = pasang + ta_kap + bayar
    depl = am_kat + am_ta + ta_hapus + am_top + hangus
    kat1, ta1, top1 = kat + pasang - am_kat, ta + ta_kap - am_ta - ta_hapus, top + bayar - hangus - am_top
    aset1 = aset_e + capex - depl
    est_nk = g3('ESTIMASI_BONGKAR', t) * g3('FAKTOR_NK', t)
    tambah = max(F(0), est_nk - prov) / g3('SISA_BULAN_ARO', t)
    akresi = prov * g3('TARIF_AKRESI', t)
    real = g3('REALISASI_BONGKAR', t)
    prov1 = prov + tambah + akresi - real
    EG[t] = dict(gas_ambil=gas_ambil, kurang=kurang, bayar=bayar, hangus=hangus, am_top=am_top, pasang=pasang, am_kat=am_kat,
                 ta_kap=ta_kap, ta_hapus=ta_hapus, am_ta=am_ta, capex=capex, depl=depl, kat=kat1, ta=ta1, top=top1,
                 aset0=aset_e, aset=aset1, est_nk=est_nk, prov0=prov, tambah=tambah, akresi=akresi, real=real, prov=prov1,
                 peml_ta=g3('TA_BIAYA_BEBAN', t))
    kat, ta, top, aset_e, prov = kat1, ta1, top1, aset1, prov1
