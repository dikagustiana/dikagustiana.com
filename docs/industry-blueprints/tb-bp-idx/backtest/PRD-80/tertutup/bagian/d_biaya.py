# ---- K-29..K-35 biaya produksi
POOL_DASAR = {'listrik pabrik': lambda t: g3('LISTRIK_TETAP', t), 'air dan utilitas': lambda t: g3('AIR_UTILITAS', t),
              'pemeliharaan mesin': lambda t: g3('PEML_RUTIN', t) + g3('TA_BIAYA_BEBAN', t),
              'pemeliharaan bangunan': lambda t: g3('PEML_BANGUNAN', t), 'rumah tangga pabrik': lambda t: g3('LINGKUNGAN_LIMBAH', t),
              'mutu dan sanitasi': lambda t: g3('MUTU_LAB', t), 'asuransi pabrik': lambda t: g3('ASURANSI_PABRIK', t)}
POOL_TARIF_ID = {'listrik pabrik': 'L2.E3.POOL_LISTRIK_TARIF', 'air dan utilitas': 'L2.E3.POOL_AIR_TARIF',
                 'pemeliharaan mesin': 'L2.E3.POOL_PEML_MESIN_TARIF'}
G_GERAK = list(POOL_TARIF_ID)
CO = {t: {} for t in T}
wip_b = {p: sa('L2.E3.SALDO_WIP', ix(('p', p))) for p in P}
fgv_b = {p: sa('L2.E3.SALDO_JADI', ix(('p', p))) for p in P}
for t in T:
    I = IINF[t]; cap = CAP[t]; pb = g('L2.E3.PORSI_BERSAMA', t)
    sken_en = 1 + SK['SKEN_ENERGI'][t]
    peny_pabrik = sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == 'PABRIK') + (LS[t]['peny'] if SEWA_TUJ == 'PABRIK' else 0)
    pool = {'SDM tidak langsung': SD[t]['TIDAK_LANGSUNG']['tot'] * pb, 'staf pabrik': SD[t]['STAF_PABRIK']['tot'] * pb,
            'penyusutan pabrik': peny_pabrik * pb}
    for g_, f_ in POOL_DASAR.items():
        pool[g_] = f_(t) * I * (sken_en if g_ == 'listrik pabrik' else 1)
    gerak = {g_: g(POOL_TARIF_ID[g_], t) * cap['jm_tot'] * I * (sken_en if g_ == 'listrik pabrik' else 1) for g_ in G_GERAK}
    gerak_tot = sum(gerak.values())
    ovh_gerak = {p: gerak_tot * cap['jm_p'][p] / cap['jm_tot'] for p in P}
    basis = {}
    for g_ in G:
        if g_ in ('SDM tidak langsung', 'staf pabrik', 'rumah tangga pabrik'): basis[g_] = cap['jo_p']
        elif g_ == 'pemeliharaan bangunan': basis[g_] = {p: g('L2.E3.LUAS_PRODUK', t, ix(('p', p))) for p in P}
        elif g_ == 'mutu dan sanitasi': basis[g_] = {p: PR[t][p]['prod'] for p in P}
        else: basis[g_] = cap['jm_p']
    var = {g_: pool[g_] * g('L2.E3.POOL_VAR_PCT', t, ix(('g', g_))) for g_ in G}
    tet = {g_: pool[g_] - var[g_] for g_ in G}
    serap = {g_: tet[g_] * cap['fs'] for g_ in G}
    idle = sum(tet[g_] - serap[g_] for g_ in G)
    for g_ in G: assert sum(basis[g_].values()) != 0
    alok = {p: {g_: (var[g_] + serap[g_]) * basis[g_][p] / sum(basis[g_].values()) for g_ in G} for p in P}
    Lg = SD[t]['LANGSUNG']
    upah = {p: Lg['tot'] * pb * cap['jo_p'][p] / cap['jo_tot'] for p in P}
    for p in P:
        bahan_m = {m: USE[t][(p, m)] * BH[t][m]['avg'] for m in M}
        bahan = sum(bahan_m.values())
        ovh_alok = sum(alok[p].values())
        ovh = ovh_alok + ovh_gerak[p]
        biaya = bahan + upah[p] + EN[t][p]['tot'] + ovh - KREDIT[t][p]
        wip1 = biaya * g3('HARI_WIP_P', t, ix(('p', p))) / DAYS[t]
        sel = biaya + wip_b[p] - wip1
        rr = PR[t][p]
        cpp = (fgv_b[p] + sel) / (rr['awal'] + rr['prod']) if rr['awal'] + rr['prod'] != 0 else F(0)
        hpp = rr['jual'] * cpp; afk = rr['hapus'] * cpp
        fg1 = fgv_b[p] + sel - hpp - afk
        CO[t][p] = dict(bahan=bahan, bahan_m=bahan_m, upah=upah[p], en=EN[t][p]['tot'], ovh=ovh, ovh_alok=ovh_alok,
                        ovh_gerak=ovh_gerak[p], alok=alok[p], kredit=KREDIT[t][p], biaya=biaya, wip0=wip_b[p], wip1=wip1,
                        sel=sel, fg0=fgv_b[p], cpp=cpp, hpp=hpp, afk=afk, fg1=fg1)
        wip_b[p] = wip1; fgv_b[p] = fg1
    CO[t]['_'] = dict(pool=pool, gerak=gerak, gerak_tot=gerak_tot, var=var, tet=tet, serap=serap, idle=idle, basis=basis,
                      peny_pabrik=peny_pabrik)

# ---- K-12..K-14 harga kanal pemerintah (subsidi dari biaya per unit bulan itu), pendapatan neto
def het_kosong(p, t): return kosong(L3 + 'HET', t, ix(('p', p)))
def subsidi_ton(p, t):
    if het_kosong(p, t): return F(0)
    return max(F(0), CO[t][p]['cpp'] * (1 + g3('MARGIN_SUBSIDI', t, ix(('p', p)))) - g3('HET', t, ix(('p', p))))
def harga_pem(p, t):
    return F(0) if het_kosong(p, t) else g3('HET', t, ix(('p', p))) + subsidi_ton(p, t)
def porsi_sub(p, t):
    if het_kosong(p, t): return F(0)
    h = harga_pem(p, t)
    return subsidi_ton(p, t) / h if h else F(0)
def harga(p, c, t):
    if c == C_KOM: return harga_kom(p, t)
    if c == C_PEM: return harga_pem(p, t)
    return g3('TARIF_OLAH', t) if p == P_JASA else g('L2.E3.HARGA', t, ix(('p', p), ('c', c)))
def diskon_pct(p, c, t): return g3('DISKON_VOLUME', t, ix(('p', p))) if c == C_KOM else g('L2.E3.DISKON_PCT', t, ix(('p', p), ('c', c)))
def klaim_pct(p, c, t):
    if c == C_KOM: return g3('KLAIM_MUTU', t, ix(('p', p)))
    if c == C_PEM: return g3('KOREKSI_VERIF', t, ix(('p', p))) * porsi_sub(p, t)
    return g('L2.E3.KLAIM_PCT', t, ix(('p', p), ('c', c)))
REV = {}
for t in T:
    rev = {}
    for p in P:
        for c in C:
            v = vol(p, c, t); h = harga(p, c, t) * (1 + SK['SKEN_HARGA'][t]); kot = v * h
            pot = kot * diskon_pct(p, c, t); kl = kot * klaim_pct(p, c, t)
            ret = g('L2.E3.RETUR_PCT', t, ix(('p', p), ('c', c))) * (kot - pot)
            rev[(p, c)] = dict(v=v, h=h, kot=kot, pot=pot, kl=kl, ret=ret, neto=kot - pot - kl - ret)
    REV[t] = rev
# ---- K-44a beban distribusi (beban penjualan khusus engine)
DIST = {t: {c: g3('ONGKOS_DIST', t, ix(('c', c))) * sum(REV[t][(p, c)]['v'] for p in P) for c in C} for t in T}
