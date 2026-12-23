# ------------------------------------------------------------------ aset tetap, sewa, prepaid (K-60..K-65)
AS = {}
for a in A:
    q = ix(('a', a))
    AS[a] = dict(tuj=gs('L1.11.TUJUAN', q), umur=int(g('L1.11.UMUR', None, q)), sisa=g('L1.11.NILAI_SISA', None, q),
                 tgl=gs('L1.11.TGL', q), h0=g('L1.11.HARGA_AWAL', None, q), ak0=g('L1.11.AKUM_AWAL', None, q),
                 siap=gs('L1.11.BULAN_SIAP', q), lepas=gs('L1.11.BULAN_LEPAS', q))
    assert AS[a]['tuj'] == ATTR[('a', a)]['L1.11.TUJUAN']
    assert AS[a]['h0'] == sa('L1.11.HARGA', q) and AS[a]['ak0'] == sa('L1.11.AKUM', q)
FA = {t: {} for t in T}
for a in A:
    x = AS[a]; q = ix(('a', a))
    harga, akum, adp = x['h0'], x['ak0'], sa('L1.11.ADP', q)
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=g('L1.11.CAPEX', t, q) if t in ISI.get(('L1.11.CAPEX', q), {}) else F(0),
                 peny=F(0), lepas_h=F(0), lepas_ak=F(0), hasil=F(0), laba=F(0), pindah=F(0))
        if t in ISI.get(('L1.11.HASIL_JUAL', q), {}): d['hasil'] = g('L1.11.HASIL_JUAL', t, q)
        adp += d['capex']
        if x['siap'] == t:
            d['pindah'] = adp; harga += adp; adp = F(0)
        if x['lepas'] == t:
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum)
            harga, akum = F(0), F(0)
        else:
            start = x['tgl'] if x['tgl'] else x['siap']
            if harga > 0 and start and mi(t) >= mi(start) and mi(t) < mi(start) + x['umur']:
                d['peny'] = (harga - x['sisa']) / x['umur']
                akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=x['tuj'])
        FA[t][a] = d
ql = ix(('l', SEWA))
SEWA_TUJ = gs('L1.12.TUJUAN_SEWA', ql); SEWA_MULAI = gs('L1.12.MULAI_SEWA', ql)
SEWA_MASA = int(g('L1.12.MASA_SEWA', None, ql)); SEWA_DISK = g('L1.12.DISKONTO', None, ql)
r_ = SEWA_DISK / 12
LS = {}
liab, rou = sa('L1.12.LIAB_SEWA', ql), sa('L1.12.ROU', ql)
for t in T:
    bayar_isi = g('L1.12.BAYAR_SEWA', t, ql) if t in ISI.get(('L1.12.BAYAR_SEWA', ql), {}) else F(0)
    PV = bayar_isi * (1 - (1 + r_) ** (-SEWA_MASA)) / r_ * (1 + r_)
    d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0), pv=PV)
    if mi(t) >= mi(SEWA_MULAI) and mi(t) < mi(SEWA_MULAI) + SEWA_MASA:
        if t == SEWA_MULAI:
            d['tambah'] = PV; liab += PV; rou += PV
        else:
            d['bunga'] = liab * r_; liab += d['bunga']
        d['bayar'] = bayar_isi; liab -= d['bayar']
        d['peny'] = PV / SEWA_MASA; rou -= d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
    LS[t] = d
PP = {}
pre0 = sa('L1.12.PREPAID_SALDO'); pre = pre0; sisa_awal = pre0
MASA = int(g('L1.12.MASA_MANFAAT')); SISA_MASA = g('L1.12.SISA_MASA_AWAL')
for t in T:
    cic = pre0 / (SISA_MASA if SISA_MASA else MASA)
    am_awal = min(cic, sisa_awal); sisa_awal -= am_awal
    amort = am_awal
    for tb, v in ISI.get(('L1.12.PREPAID_BAYAR', ''), {}).items():
        if mi(t) >= mi(tb) and mi(t) < mi(tb) + MASA: amort += F(v) / MASA
    bayar = g('L1.12.PREPAID_BAYAR', t) if t in ISI.get(('L1.12.PREPAID_BAYAR', ''), {}) else F(0)
    PP[t] = dict(awal=pre, bayar=bayar, amort=amort, am_awal=am_awal, akhir=pre + bayar - amort)
    pre = PP[t]['akhir']

# ------------------------------------------------------------------ SDM (K-50..K-58)
SD = {t: {} for t in T}
thr_b = {k: sa('L1.9.UTANG_THR', ix(('k', k))) for k in K}; bon_b = {k: sa('L1.9.UTANG_BONUS', ix(('k', k))) for k in K}
UPAHVAR = {}
for t in T:
    cap = CAP[t]; up = IUPAH[t] * (1 + SK['SKEN_UPAH'][t])
    harian = sum(cap['jo_s'][s] for s in S if BASIS[s] == 'JAM') * g('L1.9.TARIF_JAM_HARIAN', t) * up
    bor_rinci = {}
    for s in S:
        if BASIS[s] != 'BORONG': continue
        for p in P:
            tp = g('L2.E3.TARIF_BORONG_PRODUK', t, ix(('p', p), ('s', s)))
            tarif = tp if tp else g('L2.E3.TARIF_BORONG', t, ix(('s', s)))
            bor_rinci[(p, s)] = dict(u=PR[t][p]['uout'][s], tarif=tarif, rp=PR[t][p]['uout'][s] * tarif * up)
    borong = sum(v['rp'] for v in bor_rinci.values())
    UPAHVAR[t] = dict(harian=harian, borong=borong, bor_rinci=bor_rinci, tot=harian + borong)
    nmon = int(t[-2:])
    for k in K:
        qk = ix(('k', k))
        hc = g('L1.9.HC_DASAR', t, qk) + g('L1.9.HC_KHUSUS', t, qk)
        dasar = (g('L1.9.GAJI_POKOK', t, qk) + g('L1.9.TUNJANGAN', t, qk)) * up
        gaji = hc * dasar * (1 + g('L1.9.LEMBUR_PCT', t, qk))
        hv = bv = shb = F(0)
        if k == 'LANGSUNG':
            hv, bv = UPAHVAR[t]['harian'], UPAHVAR[t]['borong']; shb = sum(cap['biaya_shift'].values())
        upah_hb = hv + bv + shb
        thr = hc * dasar * g('L1.9.FAKTOR_THR', t, qk) / 12
        bon = hc * dasar * g('L1.9.FAKTOR_BONUS', t, qk) / 12
        def bp(tar, bat):
            bt = g(bat, t); return hc * (min(dasar, bt) if bt else dasar) * g(tar, t)
        kes = bp('L1.9.TARIF_KES', 'L1.9.BATAS_KES'); jht = bp('L1.9.TARIF_JHT', 'L1.9.BATAS_JHT')
        jkk = bp('L1.9.TARIF_JKK', 'L1.9.BATAS_JKK'); jkm = bp('L1.9.TARIF_JKM', 'L1.9.BATAS_JKM'); jp = bp('L1.9.TARIF_JP', 'L1.9.BATAS_JP')
        bpjs = kes + jht + jkk + jkm + jp
        thr_aw = thr_b[k]; thr_bayar = thr_aw + thr if nmon == int(g('L1.9.BULAN_THR', t)) else F(0)
        thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]; bon_bayar = bon_aw + bon if nmon == int(g('L1.9.BULAN_BONUS', t)) else F(0)
        bon_b[k] = bon_aw + bon - bon_bayar
        tot = gaji + upah_hb + thr + bon + bpjs
        ug = (gaji + upah_hb) * g('L1.9.HARI_BAYAR_GAJI', t) / DAYS[t]
        ub = bpjs * g('L1.9.HARI_BAYAR_BPJS', t) / DAYS[t]
        SD[t][k] = dict(hc=hc, dasar=dasar, gaji=gaji, harian=hv, borong=bv, shiftb=shb, upah_hb=upah_hb, thr=thr, bon=bon,
                        kes=kes, jht=jht, jkk=jkk, jkm=jkm, jp=jp, bpjs=bpjs, tot=tot, ug=ug, ub=ub, thr_aw=thr_aw,
                        thr_bayar=thr_bayar, thr_ak=thr_b[k], bon_ak=bon_b[k], bon_bayar=bon_bayar)

