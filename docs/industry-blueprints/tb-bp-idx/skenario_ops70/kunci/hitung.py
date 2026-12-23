# Hitung tangan OPS-70 (E1 ritel + E12 marketplace + lapis umum). Sumber: KEBIJAKAN.md dan masukan/*.csv saja.
import csv
from fractions import Fraction as F
OUT = '/home/claude/backtest/OPS-70'; MAS = OUT + '/masukan'
T = ['2027-01', '2027-02', '2027-03']
def rd(path):
    with open(path, encoding='utf-8') as f: return list(csv.DictReader(f))
def conv(s):
    try: return F(s)
    except ValueError: return s
IS, DIPAKAI, DICARI = {}, set(), set()
for r in rd(MAS + '/isian.csv'):
    k_ = (r['id'], r['indeks'], r['periode']); assert k_ not in IS, k_
    IS[k_] = r['nilai'] if r['id'] in ('L1.11.TGL', 'L1.11.BULAN_SIAP', 'L1.11.BULAN_LEPAS', 'L1.12.MULAI_SEWA') else conv(r['nilai'])
def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())
def g_(id_, t, kosong=F(0), **kw):
    DICARI.add(id_)
    for per in (t, '*'):
        k_ = (id_, ix(**kw), per)
        if k_ in IS: DIPAKAI.add(k_); return IS[k_]
    return kosong
def g3(nm, t, eng='E1', **kw): return g_(f'L3.OPS70.{nm}_{eng}', t, **kw)
SA = {(r['id'], r['indeks']): F(r['nilai']) for r in rd(MAS + '/saldo_awal.csv')}
SA_PAKAI = set()
def o(id_, **kw):
    k_ = (id_, ix(**kw)); SA_PAKAI.add(k_); return SA.get(k_, F(0))
TB0 = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}
DAYS = {r['periode']: int(r['hari_kalender']) for r in rd(MAS + '/periode.csv')}
ANG = rd(MAS + '/anggota.csv')
def anggota(d, l): return [r['anggota'] for r in ANG if r['dimensi'] == d and r['lingkup'] == l]
def atr(d, l): return {r['anggota']: dict(x.split('=') for x in r['atribut'].split(';') if x) for r in ANG if r['dimensi'] == d and r['lingkup'] == l}
C, C1, C2 = anggota('c', 'L1'), anggota('c', 'E1'), anggota('c', 'E12')
P, RR, S, V = anggota('p', 'E1'), anggota('r', 'E1'), anggota('s', 'E1'), anggota('v', 'E1')
G1, G2, M = anggota('g', 'E1'), anggota('g', 'E12'), anggota('m', 'E12')
K, A, FAS, LSW, DEP = anggota('k', 'L1'), anggota('a', 'L1'), anggota('f', 'L1'), anggota('l', 'L1'), anggota('d', 'L1')
assert C == C1 + C2 and len(G1) == 10 and len(G2) == 9
def fmt(x, d=2):
    s = f"{float(F(x)):,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())
def nxt(t): i = T.index(t); return T[min(i + 1, len(T) - 1)]          # K-03
def mi(ym): y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
def bagi(a, b): return a / b if b else F(0)                             # pembagi yang dijaga
def jml(d): return sum(d, F(0)) if not isinstance(d, dict) else sum(d.values(), F(0))

# ---------------------------------------------------------------- A. indeks, kalender, skenario
IINF, IUPAH = {}, {}; a_, b_ = F(1), F(1)
for t in T:
    a_ *= 1 + g_('L1.1.INFLASI', t); b_ *= 1 + g_('L1.1.NAIK_UPAH', t); IINF[t], IUPAH[t] = a_, b_
    assert g_('L1.1.STATUS', t) == 'BP'
HK = {t: DAYS[t] - g_('L1.1.HARI_LIBUR', t) for t in T}
SK = {n: {t: 1 + g_('L1.17.SKEN_' + n, t) for t in T} for n in ('VOL', 'HARGA', 'BAHAN', 'ENERGI', 'UPAH')}

# ---------------------------------------------------------------- B.1 E1 pendapatan (K-201..K-204)
REV, UJ, URET = {}, {}, {}
for t in T:
    REV[t] = {}
    for p in P:
        for c in C1:
            kw = dict(p=p, c=c); v = {}
            v['pesan'] = g3('VOL_PESAN', t, **kw); v['penuh'] = g3('PEMENUHAN', t, **kw)
            v['v'] = v['pesan'] * v['penuh'] * SK['VOL'][t]
            v['h'] = g3('HARGA', t, **kw) * SK['HARGA'][t]; v['kot'] = v['v'] * v['h']
            v['pot'] = v['kot'] * g3('DISKON_PCT', t, **kw)
            v['promo'] = (v['kot'] - v['pot']) * g3('PROMO_PCT', t, **kw)
            v['rp'] = g3('RETUR_PCT', t, **kw); v['ret'] = (v['kot'] - v['pot'] - v['promo']) * v['rp']
            v['uret'] = v['v'] * v['rp']; v['neto'] = v['kot'] - v['pot'] - v['promo'] - v['ret']
            REV[t][(p, c)] = v
    UJ[t] = {p: sum(REV[t][(p, c)]['v'] for c in C1) for p in P}
    URET[t] = {}
    for p in P:
        u = sum(REV[t][(p, c)]['uret'] for c in C1); lay = u * g3('LAYAK_PCT', t, p=p)
        URET[t][p] = dict(u=u, layak=lay, rusak=u - lay)

# ---------------------------------------------------------------- K-205..K-207
JS, SHIP = {}, {}
for t in T:
    vj = sum(g_('L2.E1.VOL_JASA', t, v=v) for v in V)
    JS[t] = dict(vol=vj, pend=sum(g_('L2.E1.VOL_JASA', t, v=v) * g_('L2.E1.TARIF_JASA', t, v=v) for v in V) * SK['HARGA'][t],
                 hpp=sum(g_('L2.E1.VOL_JASA', t, v=v) * g_('L2.E1.BIAYA_JASA_UNIT', t, v=v) for v in V) * IINF[t])
    SHIP[t] = {}
    for c in C1:
        s = {}; s['unit'] = sum(REV[t][(p, c)]['v'] for p in P); s['neto'] = sum(REV[t][(p, c)]['neto'] for p in P)
        s['saluran'] = s['neto'] * g3('KOMISI_SALURAN_PCT', t, c=c); s['khusus'] = g_('L2.E1.BEBAN_JUAL_LAIN', t, c=c)
        por = g3('PORSI_SENDIRI', t, c=c); s['por'] = por
        s['titik'] = bagi(s['unit'], g3('UKURAN_DROP', t, c=c))
        s['trip_a'] = bagi(s['titik'] * por, g3('DROP_TRIP', t, c=c)); s['trip_b'] = bagi(s['unit'] * por, g3('KAP_MUAT', t, c=c))
        s['trip'] = max(s['trip_a'], s['trip_b']); s['km'] = s['trip'] * g3('KM_TRIP', t, c=c)
        s['bbm'] = s['km'] * g3('LITER_KM', t, c=c) * g3('HARGA_BBM', t) * IINF[t] * SK['ENERGI'][t]
        s['rawat'] = s['km'] * g3('PERAWATAN_KM', t, c=c) * IINF[t]; s['tol'] = s['trip'] * g3('TOL_TRIP', t, c=c)
        s['jasa'] = s['unit'] * (1 - por) * g3('TARIF_ANGKUT', t, c=c)
        s['kirim'] = s['bbm'] + s['rawat'] + s['tol'] + s['jasa']; SHIP[t][c] = s
GAR = {t: {p: sum(REV[t][(p, c)]['neto'] for c in C1) * g_('L2.E1.GARANSI_PCT', t, p=p) for p in P} for t in T}

# ---------------------------------------------------------------- D.1 pembelian dan persediaan (K-214..K-222)
INV, PRN, FIN = {}, {}, {}
st = {p: (o('L2.E1.STOK_UNIT', p=p), o('L2.E1.SALDO_DAGANG', p=p), o('L2.E1.PENYISIHAN_SALDO', p=p)) for p in P}
fin0 = o('L2.E1.SALDO_PEMBIAYAAN')
for t in T:
    INV[t] = {}; D = DAYS[t]
    for p in P:
        v = {}; v['awal'], v['bv'], v['pen0'] = st[p]
        v['susut'] = v['awal'] * g3('SUSUT_PCT', t, p=p); v['hapus'] = v['awal'] * g3('HAPUS_PCT', t, p=p)
        v['hari'] = g3('LEAD_TIME', t, p=p) + g3('SIKLUS_PESAN', t, p=p) + g3('PENGAMAN', t, p=p)
        v['target'] = UJ[nxt(t)][p] * v['hari'] / D
        v['butuh'] = max(F(0), UJ[t][p] - URET[t][p]['layak'] + v['hapus'] + v['susut'] + v['target'] - v['awal'])
        sel = g3('SELISIH_TERIMA_PCT', t, p=p); v['beli'] = v['butuh'] / (1 - sel)
        v['layak'] = v['beli'] * (1 - sel); v['uklaim'] = v['beli'] * sel
        v['akhir'] = v['awal'] + v['layak'] - UJ[t][p] + URET[t][p]['layak'] - v['susut'] - v['hapus']
        v['hp'] = (g3('HARGA_LOKAL', t, p=p) + g3('HARGA_USD', t, p=p) * g_('L1.1.KURS', t) * (1 + g3('BEA_PCT', t, p=p))) * SK['BAHAN'][t] \
            + g3('ONGKOS_MASUK', t, p=p) + g3('BIAYA_MASUK_UNIT', t, p=p)
        v['beli_rp'] = v['beli'] * v['hp']
        v['prabat'] = sum(g3('PORSI_PRINSIPAL', t, p=p, r=r) * g3('RABAT_BELI_PCT', t, r=r) for r in RR)
        # K-217 (revisi 11): klaim saat terima memakai harga perolehan TANPA biaya proses sendiri; hp di sini memang tidak memuatnya (kosong, K-208)
        assert g_('L2.E1.BIAYA_PROSES_UNIT', t, p=p) == 0 and g_('L2.E1.SUSUT_PROSES_PCT', t, p=p) == 0
        v['rabat'] = v['beli_rp'] * v['prabat']; v['klaim'] = v['uklaim'] * v['hp']; v['pp'] = v['awal'] * g_('L2.E1.PP_UNIT', t, p=p)
        v['avg'] = bagi(v['bv'] + v['beli_rp'] - v['klaim'] - v['rabat'] - v['pp'], v['awal'] + v['layak'])
        v['hpp'] = (UJ[t][p] - URET[t][p]['u']) * v['avg']; v['rusak_rp'] = URET[t][p]['rusak'] * v['avg']
        v['susut_rp'] = v['susut'] * v['avg']; v['hapus_rp'] = v['hapus'] * v['avg']
        v['ev'] = v['bv'] + v['beli_rp'] - v['klaim'] - v['rabat'] - v['pp'] - v['hpp'] - v['rusak_rp'] - v['susut_rp'] - v['hapus_rp']
        v['pen'] = v['ev'] * g3('USANG_PCT', t, p=p) * g3('NRV_POTONG_PCT', t, p=p)
        v['insentif'] = UJ[t][p] * g_('L2.E1.INSENTIF_UNIT', t, p=p); v['klaim_rusak'] = v['rusak_rp'] * g3('KLAIM_RUSAK_PCT', t, p=p)
        INV[t][p] = v; st[p] = (v['akhir'], v['ev'], v['pen'])
    PRN[t] = {}
    for r in RR:
        por = {p: g3('PORSI_PRINSIPAL', t, p=p, r=r) for p in P}
        kl = sum((INV[t][p]['klaim'] + INV[t][p]['klaim_rusak'] + INV[t][p]['insentif'] + INV[t][p]['pp']) * por[p] for p in P)
        rb = sum(INV[t][p]['beli_rp'] * por[p] for p in P) * g3('RABAT_BELI_PCT', t, r=r)
        h = kl + rb; tol = h * g3('TOLAK_PCT', t, r=r)
        PRN[t][r] = dict(klaim=kl, rabat=rb, terhitung=h, tolak=tol, hari=g3('HARI_TAGIH_KLAIM', t, r=r), piut=(h - tol) * g3('HARI_TAGIH_KLAIM', t, r=r) / D, um=g3('UM_PRINSIPAL', t, r=r))
    s = sum(INV[t][p]['ev'] * g_('L2.E1.PORSI_DIBIAYAI', t, p=p) for p in P)
    FIN[t] = dict(awal=fin0, saldo=s, bunga=fin0 * g_('L2.E1.BUNGA_STOK_PCT', t) / 12); fin0 = s

# ---------------------------------------------------------------- C.2 kapasitas E1 (K-210..K-213)
CAP = {}
BASIS = {s: g3('BASIS_UPAH', T[0], s=s) for s in S}
assert all(atr('s', 'E1')[s]['L2.E1.BASIS_UPAH'] == BASIS[s] for s in S)
for t in T:
    q = dict(ua={}, jm={}, jo={}, avail={}, kap={}, joav={}, r1={}, r2={}, r3={}, util={}, jm_s={}, jo_s={}, ua_s={})
    for s in S:
        lini, sh, js = g3('LINI', t, s=s), g3('SHIFT', t, s=s), g3('JAM_SHIFT', t, s=s); BASIS[s] = g3('BASIS_UPAH', t, s=s)
        q['avail'][s] = HK[t] * sh * js * lini * (1 - g3('HENTI_PCT', t, s=s)); q['kap'][s] = q['avail'][s] * g3('KAP_JAM', t, s=s)
        q['joav'][s] = g3('ORANG_PER_LINI', t, s=s) * lini * sh * js * HK[t]
        for p in P:
            u = INV[t][p]['beli'] * g3('BOBOT_MASUK', t, s=s) + UJ[t][p] * g3('BOBOT_KELUAR', t, s=s) + URET[t][p]['u'] * g3('BOBOT_RETUR', t, s=s)
            q['ua'][(p, s)] = u; q['jm'][(p, s)] = u * g3('JAM_MESIN_UNIT', t, p=p, s=s); q['jo'][(p, s)] = u * g3('JAM_ORANG_UNIT', t, p=p, s=s)
        for a, b in (('ua', 'ua_s'), ('jm', 'jm_s'), ('jo', 'jo_s')): q[b][s] = sum(q[a][(p, s)] for p in P)
        q['r1'][s] = bagi(q['jm_s'][s], q['avail'][s]); q['r2'][s] = bagi(q['ua_s'][s], q['kap'][s]); q['r3'][s] = bagi(q['jo_s'][s], q['joav'][s])
        q['util'][s] = max(q['r1'][s], q['r2'][s], q['r3'][s])
    q['jm_p'] = {p: sum(q['jm'][(p, s)] for s in S) for p in P}; q['jo_p'] = {p: sum(q['jo'][(p, s)] for s in S) for p in P}
    q['jm_tot'], q['jo_tot'] = jml(q['jm_p']), jml(q['jo_p'])
    q['umax'] = max(q['util'].values()); q['ruang'] = sum(INV[t][p]['akhir'] * g3('RUANG_UNIT', t, p=p) for p in P)
    q['uruang'] = bagi(q['ruang'], g3('KAP_RUANG', t)); q['acuan'] = max(q['umax'], q['uruang']); q['fs'] = min(F(1), q['acuan'] / g3('KAP_NORMAL', t))
    CAP[t] = q

# ---------------------------------------------------------------- B.2, C.1, D.2 E12 (K-10..K-29c)
E2 = {}
lalu = {c: {n: o('L2.E12.' + n, c=c) for n in ('PIUT_REFUND', 'DANA_TITIPAN', 'UTANG_PEMASOK', 'KAS_DIBATASI_E', 'UM_PELANGGAN', 'LIAB_POIN', 'LIAB_DOMPET', 'UTANG_PUNGUTAN', 'UTANG_BIAYA')} for c in C2}
for c in C2:
    for n in ('STOK_UNIT', 'SALDO_BLOK', 'DEPOSIT', 'UM_PEMANDU', 'DANA_JAMAAH'): assert o('L2.E12.' + n, c=c) == 0
def e2(nm, t, c): return g3(nm, t, 'E12', c=c)
PPNF = {t: 1 + g_('L1.13.TARIF_PPN', t) * g_('L1.13.PORSI_PPN_MASUKAN', t) for t in T}
def ntb(t, c): return e2('VOL_JUAL', t, c) * SK['VOL'][t] * e2('HARGA', t, c) * SK['HARGA'][t]
for t in T:
    E2[t] = {}; D = DAYS[t]
    for c in C2:
        x = {}; L0 = lalu[c]; x['L0'] = dict(L0); x['agen'] = e2('PERAN', t, c) == 'AGEN'; merch = e2('PELANGGAN_KONTRAK', t, c) == 'MERCHANT'
        assert e2('PERAN', t, c) in ('AGEN', 'PRINSIPAL') and merch
        ag, pr = (F(1), F(0)) if x['agen'] else (F(0), F(1))
        x['u'] = e2('VOL_JUAL', t, c) * SK['VOL'][t]; x['h'] = e2('HARGA', t, c) * SK['HARGA'][t]; x['ntb'] = N = x['u'] * x['h']
        x['tr'] = e2('TAKE_RATE', t, c); x['komisi'] = N * ag * x['tr']; x['ins_vol'] = N * ag * g_('L2.E12.INSENTIF_PCT', t, c=c)
        x['layanan'] = x['u'] * ag * e2('LAYANAN_UNIT', t, c)
        x['refund'] = N * e2('REFUND_PCT', t, c); x['ref_a'] = x['refund'] * ag; x['ref_p'] = x['refund'] * pr
        x['kbatal'] = x['ref_a'] * x['tr'] * e2('PORSI_KOMISI_BALIK', t, c); x['kneto'] = x['komisi'] + x['ins_vol'] - x['kbatal']
        x['paket'] = N * pr
        x['poin_t'] = N * e2('POIN_PCT', t, c); x['poin_b'] = L0['LIAB_POIN'] * e2('TEBUS_POIN_PCT', t, c); x['poin_h'] = L0['LIAB_POIN'] * e2('HANGUS_POIN_PCT', t, c)
        x['LIAB_POIN'] = L0['LIAB_POIN'] + x['poin_t'] - x['poin_b'] - x['poin_h']
        x['voucher'] = N * e2('PROMO_PCT', t, c); x['ins'] = N * e2('INSENTIF_MITRA_PCT', t, c); x['imb_beli'] = x['voucher'] + x['poin_t']
        x['sblm'] = x['komisi'] + x['ins_vol'] + x['layanan'] + x['paket'] + x['poin_h'] - x['kbatal'] - x['ref_p']
        x['kurang'] = min(x['ins'], max(F(0), x['sblm'])); x['bpromo'] = x['imb_beli'] + x['ins'] - x['kurang']; x['neto'] = x['sblm'] - x['kurang']
        x['khusus'] = g_('L2.E12.BEBAN_JUAL_LAIN', t, c=c)
        # C.1
        x['kr'] = kr = e2('PORSI_KREDIT', t, c); x['tagih'] = N - x['refund'] + x['layanan']; x['tk'] = x['tagih'] * kr; x['tunai'] = (N + x['layanan']) * (1 - kr)
        x['ref_bayar'] = x['ref_a'] * (1 - kr); x['PIUT_REFUND'] = x['ref_bayar'] * e2('HARI_REFUND', t, c) / D
        x['ref_konf'] = L0['PIUT_REFUND'] + x['ref_bayar'] - x['PIUT_REFUND']
        x['dana'] = N * ag * (1 - kr); x['kpot'] = x['kneto'] * (1 - kr); x['titip_t'] = (x['dana'] - x['kpot']) * e2('HARI_TITIP', t, c) / D
        x['cair'] = max(F(0), L0['DANA_TITIPAN'] + x['dana'] - x['ref_konf'] - x['kpot'] - x['titip_t'])
        x['DANA_TITIPAN'] = L0['DANA_TITIPAN'] + x['dana'] - x['cair'] - x['ref_konf'] - x['kpot']
        x['wajib'] = (N * ag - x['ref_a'] - x['kneto']) * kr
        x['byr_penjual'] = max(F(0), L0['UTANG_PEMASOK'] + x['wajib'] - x['wajib'] * e2('HARI_UTANG_PEMASOK', t, c) / D)
        x['UTANG_PEMASOK'] = L0['UTANG_PEMASOK'] + x['wajib'] - x['byr_penjual']
        assert g_('L2.E12.SETORAN_JAMAAH', t, c=c) == 0 and g_('L2.E12.PORSI_JAMAAH', t, c=c) == 0
        x['KAS_DIBATASI_E'] = L0['KAS_DIBATASI_E'] + e2('PORSI_PENAMPUNG', t, c) * (x['dana'] - x['cair'] - x['kpot'] - x['ref_bayar'])
        # K-26 (revisi 11): hanya bagian NTB prinsipal bulan berikut yang tidak dijual kredit; porsi internal tidak dikurangkan
        x['um_ntb'] = ntb(nxt(t), c) * pr; x['um_dasar'] = x['um_ntb'] * (1 - e2('PORSI_KREDIT', nxt(t), c))
        x['UM_PELANGGAN'] = x['um_dasar'] * e2('HARI_MUKA', t, c) / D
        x['LIAB_DOMPET'] = N * e2('DOMPET_PCT', t, c) * e2('HARI_DOMPET', t, c) / D
        x['pungut'] = N * e2('PUNGUTAN_PCT', t, c); x['setor_p'] = max(F(0), L0['UTANG_PUNGUTAN'] + x['pungut'] - x['pungut'] * e2('HARI_SETOR_PUNGUTAN', t, c) / D)
        x['UTANG_PUNGUTAN'] = L0['UTANG_PUNGUTAN'] + x['pungut'] - x['setor_p']
        # D.2
        assert not any(g_('L2.E12.' + n, t, c=c) for n in ('HANGUS_PCT', 'HARI_STOK_BLOK', 'HARGA_BELI', 'PORSI_DEPOSIT', 'DEPOSIT_BAYAR', 'HARI_KASBON'))
        x['upakai'] = x['u'] * pr * (1 - e2('REFUND_PCT', t, c)); x['bu'] = sum(g_('L2.E12.BIAYA_UNIT', t, c=c, m=m) for m in M)
        x['tur'] = x['bu'] * x['upakai'] * IINF[t] * SK['BAHAN'][t] * pr; x['pihak3'] = x['u'] * g_('L2.E12.PIHAK3_UNIT', t, c=c) * IINF[t]
        x['bayar'] = x['tunai'] * e2('KARTU_PCT', t, c); x['komp'] = N * g_('L2.E12.KOMP_PCT', t, c=c); x['selisih'] = N * ag * g_('L2.E12.SELISIH_PCT', t, c=c); x['fraud'] = N * e2('FRAUD_PCT', t, c)
        x['UTANG_BIAYA'] = (x['tur'] + x['pihak3']) * PPNF[t] * g_('L2.E12.HARI_UTANG_BIAYA', t, c=c) / D
        x['pint'] = g_('L2.E12.PORSI_INTERNAL', t, c=c); x['internal'] = x['neto'] * x['pint']
        x['dppn'] = x['kneto'] + x['layanan'] if x['agen'] else x['tagih'] * (1 - x['pint'])
        x['jam'] = x['u'] * e2('JAM_LAYANAN_UNIT', t, c); x['jsis'] = x['u'] * g_('L2.E12.JAM_SISTEM_UNIT', t, c=c); x['luas'] = g_('L2.E12.LUAS_KANAL', t, c=c)
        g_('L2.E12.KUOTA_MAKS', t, c=c)   # memo saja (K-17)
        E2[t][c] = x; lalu[c] = {n: x[n] for n in L0}

# ---------------------------------------------------------------- H. SDM (K-50..K-58)
SD, UH = {}, {}
u0 = {k: {n: o('L1.9.UTANG_' + n, k=k) for n in ('GAJI', 'BPJS', 'THR', 'BONUS')} for k in K}
for t in T:
    tj = g_('L1.9.TARIF_JAM_HARIAN', t) * IUPAH[t] * SK['UPAH'][t]; q = CAP[t]
    jam_h = sum(q['jo_s'][s] for s in S if BASIS[s] == 'JAM')
    bor = {s: q['ua_s'][s] * g3('TARIF_BORONG', t, s=s) for s in S if BASIS[s] == 'BORONG'}
    jl = g_('L2.E12.HC_HARIAN', t) * g_('L2.E12.JAM_KERJA_ORANG', t) * HK[t]; g_('L2.E1.HC_HARIAN', t)
    UH[t] = dict(tarif=tj, jam_e1=jam_h, borong=jml(bor) * IUPAH[t] * SK['UPAH'][t], jam_e12=jl)
    UH[t]['e1'] = jam_h * tj + UH[t]['borong']; UH[t]['e12'] = jl * tj
    SD[t] = {}
    for k in K:
        x = {}; hc = g_('L1.9.HC_DASAR', t, k=k) + g_('L1.9.HC_KHUSUS', t, k=k); x['hc'] = hc
        x['dasar'] = b = (g_('L1.9.GAJI_POKOK', t, k=k) + g_('L1.9.TUNJANGAN', t, k=k)) * IUPAH[t] * SK['UPAH'][t]
        x['gaji'] = hc * b * (1 + g_('L1.9.LEMBUR_PCT', t, k=k)); x['harian'] = UH[t]['e1'] + UH[t]['e12'] if k == 'LANGSUNG' else F(0)
        for n, tag in (('THR', 'thr'), ('BONUS', 'bonus')):
            x[tag] = hc * b * g_('L1.9.FAKTOR_' + n, t, k=k) / 12
            tot = u0[k][n] + x[tag]; x['b_' + tag] = tot if int(t[5:]) == g_('L1.9.BULAN_' + n, t) else F(0); x['u_' + tag] = tot - x['b_' + tag]
        for pr_ in ('KES', 'JHT', 'JKK', 'JKM', 'JP'):
            bt = g_('L1.9.BATAS_' + pr_, t, kosong=None); x[pr_] = hc * (b if bt is None else min(b, bt)) * g_('L1.9.TARIF_' + pr_, t)
        x['bpjs'] = sum(x[p_] for p_ in ('KES', 'JHT', 'JKK', 'JKM', 'JP'))
        x['u_gaji'] = (x['gaji'] + x['harian']) * g_('L1.9.HARI_BAYAR_GAJI', t) / DAYS[t]; x['u_bpjs'] = x['bpjs'] * g_('L1.9.HARI_BAYAR_BPJS', t) / DAYS[t]
        x['tot'] = x['gaji'] + x['harian'] + x['thr'] + x['bonus'] + x['bpjs']
        SD[t][k] = x; u0[k] = dict(GAJI=x['u_gaji'], BPJS=x['u_bpjs'], THR=x['u_thr'], BONUS=x['u_bonus'])

# ---------------------------------------------------------------- I. aset tetap (K-60..K-63)
FA = {}; at = atr('a', 'L1'); fs0 = {a: (o('L1.11.HARGA', a=a), o('L1.11.AKUM', a=a), o('L1.11.ADP', a=a)) for a in A}
for a in A: assert g_('L1.11.HARGA_AWAL', T[0], a=a) == fs0[a][0] and g_('L1.11.AKUM_AWAL', T[0], a=a) == fs0[a][1]
for t in T:
    FA[t] = {}
    for a in A:
        h0, k0, w0 = fs0[a]; x = dict(h0=h0, k0=k0, w0=w0); x['tuj'] = g_('L1.11.TUJUAN', t, a=a); assert x['tuj'] == at[a]['L1.11.TUJUAN']
        x['capex'] = g_('L1.11.CAPEX', t, a=a); siap = g_('L1.11.BULAN_SIAP', t, a=a, kosong=None); lepas = g_('L1.11.BULAN_LEPAS', t, a=a, kosong=None)
        tgl = g_('L1.11.TGL', t, a=a, kosong=None); mulai = tgl or siap; x['pindah'] = w0 + x['capex'] if siap == t else F(0); x['adp'] = w0 + x['capex'] - x['pindah']
        x['h'] = h0 + x['pindah']; x['peny'] = F(0); x['laba'] = F(0); x['hasil'] = F(0); x['h_lepas'] = x['k_lepas'] = F(0); umur = g_('L1.11.UMUR', t, a=a); sisa = g_('L1.11.NILAI_SISA', t, a=a)
        if lepas == t:
            x['hasil'] = g_('L1.11.HASIL_JUAL', t, a=a); x['h_lepas'], x['k_lepas'] = h0, k0; x['laba'] = x['hasil'] - (h0 - k0); x['h'] = F(0); x['k'] = F(0)
        else:
            if x['h'] and mi(mulai) <= mi(t) < mi(mulai) + umur: x['peny'] = (x['h'] - sisa) / umur
            x['k'] = k0 + x['peny']
        x['umur'], x['sisa'] = umur, sisa; FA[t][a] = x; fs0[a] = (x['h'], x['k'], x['adp'])

# ---------------------------------------------------------------- J. sewa dan biaya dibayar di muka (K-64, K-65)
LS, PP = {}, {}; l = LSW[0]; assert len(LSW) == 1; rou, liab = o('L1.12.ROU', l=l), o('L1.12.LIAB_SEWA', l=l); rou_awal = F(0)
pre0 = o('L1.12.PREPAID_SALDO'); lay_ = []; pre_open = pre0
for t in T:
    m0 = g_('L1.12.MULAI_SEWA', t, l=l); n_ = int(g_('L1.12.MASA_SEWA', t, l=l)); i_ = g_('L1.12.DISKONTO', t, l=l) / 12; byr = g_('L1.12.BAYAR_SEWA', t, l=l); x = dict(awal=liab, rou0=rou, bayar=byr, i=i_, n=n_)
    x['tujuan'] = g_('L1.12.TUJUAN_SEWA', t, l=l)
    x['bunga'] = liab * i_; x['tambah'] = sum(byr / (1 + i_) ** j for j in range(n_)) if t == m0 else F(0)
    if t == m0: rou_awal = x['tambah']
    x['peny'] = rou_awal / n_ if mi(m0) <= mi(t) < mi(m0) + n_ else F(0)
    x['pokok'] = byr - x['bunga'] if byr else F(0); liab = x['liab'] = liab + x['tambah'] + x['bunga'] - byr; rou = x['rou'] = rou + x['tambah'] - x['peny']; LS[t] = x
    mm = int(g_('L1.12.MASA_MANFAAT', t)); by = g_('L1.12.PREPAID_BAYAR', t); lay_.append((t, by, mm)); ss = g_('L1.12.SISA_MASA_AWAL', t, kosong=None) or mm
    am = (pre_open / ss if T.index(t) < ss else 0) + sum(b / m for tt, b, m in lay_ if mi(t) < mi(tt) + m)
    PP[t] = dict(awal=pre0, bayar=by, amort=F(am), akhir=pre0 + by - am); pre0 = PP[t]['akhir']

# ---------------------------------------------------------------- E. pool dan alokasi (K-230..K-237, K-30..K-37)
def tuj(t, u): return sum(FA[t][a]['peny'] for a in A if FA[t][a]['tuj'] == u) + (LS[t]['peny'] if LS[t]['tujuan'] == u else 0)
def pool_hitung(pool, gerak, vpct, basis, gbasis, fs, anggota_):
    """pool: dasar per pool; gerak: bagian mengikuti kegiatan; basis: pool -> {anggota: basis}"""
    r = dict(pool=pool, gerak=gerak, var={}, tet={}, serap={}, alok={a: {} for a in anggota_}, idle=F(0)); nol = F(0)
    for g in pool:
        r['var'][g] = pool[g] * vpct[g]; r['tet'][g] = pool[g] - r['var'][g]; r['serap'][g] = r['tet'][g] * fs; r['idle'] += r['tet'][g] - r['serap'][g]
        b = basis[g]; tb = jml(b); x = r['var'][g] + r['serap'][g]
        if tb == 0: r['idle'] += x
        for a in anggota_: r['alok'][a][g] = x * b[a] / tb if tb else nol
    r['ovh_g'] = {a: sum(gerak[g] * gbasis[g][a] / jml(gbasis[g]) for g in gerak if jml(gbasis[g])) for a in anggota_}
    r['ovh'] = {a: jml(r['alok'][a]) + r['ovh_g'][a] for a in anggota_}
    r['kontrol'] = jml(r['ovh']) + r['idle'] - jml(pool) - jml(gerak)
    return r
O1, O2 = {}, {}
for t in T:
    I = IINF[t]; b1 = g3('PORSI_BERSAMA', t); b2 = g3('PORSI_BERSAMA', t, 'E12'); q = CAP[t]; assert b1 + b2 == 1
    ids = ['LISTRIK', 'AIR', 'PEML_ALAT', 'PEML_BANG', 'KEAMANAN', 'MUTU', 'ASURANSI_STOK']
    vals = [SD[t]['TIDAK_LANGSUNG']['tot'] * b1, SD[t]['STAF_PABRIK']['tot'] * b1, tuj(t, 'PABRIK') * b1] + [g3(f'POOL_{n}_DASAR', t) * I * (SK['ENERGI'][t] if n == 'LISTRIK' else 1) for n in ids]
    pool = dict(zip(G1, vals)); en = {n: G1[3 + j] for j, n in enumerate(ids)}
    gerak = {en[n]: g_(f'L2.E1.POOL_{n}_TARIF', t) * q['jm_tot'] * I * (SK['ENERGI'][t] if n == 'LISTRIK' else 1) for n in ids[:3]}
    luas = {p: g_('L2.E1.LUAS_PRODUK', t, p=p) for p in P}; jo, jm = q['jo_p'], q['jm_p']
    bs = dict(zip(G1, [jo, jo, jm, jm, jm, jm, luas, luas, UJ[t], luas]))
    r = pool_hitung(pool, gerak, {g: g3('POOL_VAR_PCT', t, g=g) for g in G1}, bs, {g: jm for g in gerak}, q['fs'], P)
    r['upah'] = {p: SD[t]['LANGSUNG']['tot'] * b1 * jo[p] / q['jo_tot'] for p in P}; r['layan'] = {p: r['upah'][p] + r['ovh'][p] for p in P}
    r['tunai'] = sum(vals[3:]) + jml(gerak); r['b'] = b1; O1[t] = r
    # E12
    X = E2[t]; jl = {c: X[c]['jam'] for c in C2}; un = {c: X[c]['u'] for c in C2}; js = {c: X[c]['jsis'] for c in C2}; lu = {c: X[c]['luas'] for c in C2}
    orang = SD[t]['LANGSUNG']['hc'] * b2 + g_('L2.E12.HC_HARIAN', t); av = orang * g_('L2.E12.JAM_KERJA_ORANG', t) * HK[t]; ut = bagi(jml(jl), av); fs = min(F(1), ut / g_('L2.E12.KAP_NORMAL', t))
    ids = ['SISTEM', 'PUSAT_LAYANAN', 'GATEWAY', 'PLATFORM', 'JAMINAN', 'RUANG']
    vals = [SD[t]['TIDAK_LANGSUNG']['tot'] * b2, SD[t]['STAF_PABRIK']['tot'] * b2, tuj(t, 'PABRIK') * b2] + [g_(f'L2.E12.POOL_{n}_DASAR', t) * I for n in ids]
    pool = dict(zip(G2, vals)); gerak = {G2[3]: g_('L2.E12.POOL_SISTEM_TARIF', t) * jml(un) * I, G2[4]: g_('L2.E12.POOL_PUSAT_LAYANAN_TARIF', t) * jml(jl) * I}
    r = pool_hitung(pool, gerak, {g: g_('L2.E12.POOL_VAR_PCT', t, g=g) for g in G2}, dict(zip(G2, [jl, jl, lu, un, jl, un, js, un, lu])), {G2[3]: un, G2[4]: jl}, fs, C2)
    r['upah'] = {c: SD[t]['LANGSUNG']['tot'] * b2 * jl[c] / jml(jl) for c in C2}; r['tunai'] = sum(vals[3:]) + jml(gerak); r.update(b=b2, orang=orang, av=av, ut=ut, fs=fs, jl=jl, un=un, js=js, lu=lu)
    r['bl'] = {c: X[c]['tur'] + X[c]['pihak3'] + X[c]['bayar'] + X[c]['komp'] + X[c]['selisih'] + X[c]['fraud'] + r['upah'][c] + r['ovh'][c] for c in C2}
    r['hpp'] = jml(r['bl']) + r['idle']; O2[t] = r

# ---------------------------------------------------------------- lapis umum: F, G, K, L, M, N
GA_ID = ['SEWA_KANTOR', 'UTIL_KANTOR', 'KOMUNIKASI', 'ATK', 'PERJALANAN', 'PROFESIONAL', 'IZIN', 'ASURANSI', 'TI', 'PEML_KANTOR', 'REPRESENTASI', 'SUMBANGAN', 'BANK', 'LAIN_UMUM']
KI, RK = FAS; jf = atr('f', 'L1'); assert jf[KI]['L1.12.JENIS'] == 'BERJANGKA' and jf[RK]['L1.12.JENIS'] == 'REVOLVER'
for a in (KI, RK): assert g_('L1.12.JENIS', T[0], f=a) == jf[a]['L1.12.JENIS']
def e12s(d, n): return sum(d[c][n] for c in C2)
LIAB12 = ('DANA_TITIPAN', 'UTANG_PEMASOK', 'UTANG_BIAYA', 'UM_PELANGGAN', 'UTANG_PUNGUTAN', 'LIAB_POIN', 'LIAB_DOMPET')
OP = dict(kas=o('L1.15.KAS'), piut={c: o('L1.14.PIUTANG', c=c) for c in C}, ckpn={c: o('L1.14.CKPN_SALDO', c=c) for c in C}, pen=sum(o('L2.E1.PENYISIHAN_SALDO', p=p) for p in P),
          pers=sum(o('L2.E1.SALDO_DAGANG', p=p) for p in P), piut_pr=sum(o('L2.E1.PIUTANG_PRINSIPAL', r=r) for r in RR), um_pr=sum(o('L2.E1.UM_PRINSIPAL', r=r) for r in RR),
          prr=sum(o('L2.E12.PIUT_REFUND', c=c) for c in C2), umpk=o('L1.14.UM_PEMASOK'), prepaid=o('L1.12.PREPAID_SALDO'), ub=o('L1.14.UTANG_BAHAN'), ul=o('L1.14.UTANG_LAIN'), akr=o('L1.12.AKRUAL'),
          sdm=sum(o('L1.9.UTANG_' + n, k=k) for n in ('THR', 'GAJI', 'BPJS', 'BONUS') for k in K), imb=o('L1.9.LIAB_IMBALAN'), pph_s=o('L1.13.UTANG_PPH'), ppn=o('L1.13.SALDO_PPN'), prov=o('L1.12.PROVISI'),
          pemb=o('L2.E1.SALDO_PEMBIAYAAN'), l12=sum(o('L2.E12.' + n, c=c) for n in LIAB12 for c in C2), kd=sum(o('L2.E12.KAS_DIBATASI_E', c=c) for c in C2),
          ki=o('L1.12.PINJAMAN', f=KI), rk=o('L1.12.PINJAMAN', f=RK), pt=o('L1.13.PAJAK_TANGGUHAN_SALDO'), modal=o('L1.13.MODAL'), oci=o('L1.13.AKUM_OCI'), sl=o('L1.13.SALDO_LABA'))
for c in C: assert o('L1.14.UM_PELANGGAN', c=c) == 0
OP['mka'] = jml(OP['piut']) - jml(OP['ckpn']) + OP['pers'] - OP['pen'] + OP['piut_pr'] + OP['um_pr'] + OP['prr'] + OP['umpk'] + OP['prepaid']
OP['mkl'] = OP['ub'] + OP['ul'] + OP['akr'] + OP['sdm'] + OP['imb'] + OP['pph_s'] + OP['ppn'] + OP['prov'] + OP['pemb'] + OP['l12']
OP['aset'] = OP['kas'] + OP['mka'] + OP['kd'] + OP['pt'] + sum(o('L1.11.HARGA', a=a) - o('L1.11.AKUM', a=a) + o('L1.11.ADP', a=a) for a in A) + o('L1.12.ROU', l=l)
OP['liab'] = OP['mkl'] + OP['ki'] + OP['rk'] + o('L1.12.LIAB_SEWA', l=l); OP['ek'] = OP['modal'] + OP['oci'] + OP['sl']
R = {}; z = OP; pkp = F(0); ytd0 = F(0)
for t in T:
    x = {}; D = DAYS[t]; I = IINF[t]; X = E2[t]; tp = g_('L1.13.TARIF_PPN', t); pm = g_('L1.13.PORSI_PPN_MASUKAN', t); o1, o2 = O1[t], O2[t]
    x['neto_c'] = {**{c: SHIP[t][c]['neto'] for c in C1}, **{c: X[c]['neto'] for c in C2}}
    x['int'] = e12s(X, 'internal'); assert g_('L2.E1.PORSI_INTERNAL', t) == 0
    x['pend'] = jml(x['neto_c']) + JS[t]['pend'] - x['int']
    s1 = lambda n: sum(INV[t][p][n] for p in P)
    x['pen'] = s1('pen'); x['b_nrv'] = x['pen'] - z['pen']; x['tolak'] = sum(PRN[t][r]['tolak'] for r in RR)
    for a, b in (('hpp_b', 'hpp'), ('rusak', 'rusak_rp'), ('susut', 'susut_rp'), ('hapus', 'hapus_rp'), ('insentif', 'insentif'), ('klaim_rusak', 'klaim_rusak'), ('pers', 'ev'), ('beli_b', 'beli_rp')): x[a] = s1(b)
    x['hpp1'] = x['hpp_b'] + jml(o1['layan']) + o1['idle'] + x['rusak'] + x['susut'] + x['hapus'] + x['b_nrv'] + x['tolak'] - x['insentif'] - x['klaim_rusak'] + JS[t]['hpp']
    x['hpp'] = x['hpp1'] + o2['hpp'] - x['int']
    # piutang (K-90)
    pk = {c: g_('L1.13.PORSI_KENA_PPN', t, c=c) for c in C}; x['dtag'] = {**{c: SHIP[t][c]['neto'] for c in C1}, **{c: X[c]['tk'] * (1 - X[c]['pint']) for c in C2}}
    x['dso'] = {c: g_('L1.14.DSO', t, c=c) for c in C}
    # revisi 10: PPN di piutang E12 = dasar PPN keluaran (K-80) x porsi kredit; ritel tetap dari pendapatan neto
    x['ptag'] = {**{c: SHIP[t][c]['neto'] * pk[c] * tp for c in C1}, **{c: X[c]['dppn'] * X[c]['kr'] * pk[c] * tp for c in C2}}
    x['piut'] = {c: (x['dtag'][c] + x['ptag'][c]) * x['dso'][c] / D for c in C}; x['ckpn'] = {c: x['piut'][c] * g_('L1.14.CKPN_PCT', t, c=c) for c in C}; x['bck'] = jml(x['ckpn']) - jml(z['ckpn'])
    # beban penjualan (K-40..K-44)
    x['kirim_l1'] = sum((sum(REV[t][(p, c)]['v'] for p in P) if c in C1 else X[c]['u']) * g_('L1.8.KIRIM_UNIT', t, c=c) for c in C)
    x['komisi'] = sum(x['neto_c'][c] * g_('L1.8.KOMISI_PCT', t, c=c) for c in C); x['promosi'] = g_('L1.8.PROMOSI_DASAR', t) * I; x['listing'] = sum(g_('L1.8.LISTING', t, c=c) for c in C)
    x['kirim'] = sum(SHIP[t][c]['kirim'] for c in C1); x['saluran'] = sum(SHIP[t][c]['saluran'] for c in C1); x['garansi'] = jml(GAR[t]); x['kh1'] = sum(SHIP[t][c]['khusus'] for c in C1); x['kh2'] = e12s(X, 'khusus'); x['bpromo'] = e12s(X, 'bpromo')
    x['jual1'] = x['kirim'] + x['saluran'] + x['garansi'] + x['kh1']; x['jual2'] = x['bpromo'] + x['kh2']; x['peny_jual'] = tuj(t, 'JUAL')
    x['bj'] = x['kirim_l1'] + x['komisi'] + x['promosi'] + x['listing'] + SD[t]['JUAL']['tot'] + x['peny_jual'] + x['bck'] + x['jual1'] + x['jual2']
    # beban umum (K-45)
    x['ga'] = {n: sum(g_(f'L1.10.{n}_DASAR', t, d=d) for d in DEP) * I for n in GA_ID}; x['ga_tot'] = jml(x['ga']); x['imbal'] = g_('L1.9.IMBALAN_KERJA', t); x['peny_umum'] = tuj(t, 'UMUM')
    assert g_('L1.18.BIAYA_BERSAMA', t) == 0
    x['bu'] = x['ga_tot'] + SD[t]['UMUM']['tot'] + x['peny_umum'] + x['imbal'] + PP[t]['amort']
    # lain, EBIT, keuangan
    x['laba_lepas'] = sum(FA[t][a]['laba'] for a in A); x['ll'] = g_('L1.15.LAIN_LAIN', t); x['prov_b'] = g_('L1.12.PROVISI_BEBAN', t); x['prov_p'] = g_('L1.12.PROVISI_PAKAI', t)
    x['lain'] = x['laba_lepas'] + x['ll'] - x['prov_b']; x['ebit'] = x['pend'] - x['hpp'] - x['bj'] - x['bu'] + x['lain']
    x['peny'] = sum(FA[t][a]['peny'] for a in A); x['peny_tot'] = x['peny'] + LS[t]['peny']; x['ebitda'] = x['ebit'] + x['peny_tot']
    x['b_ki'] = z['ki'] * g_('L1.12.BUNGA_PCT', t, f=KI) / 12; x['b_rk'] = z['rk'] * g_('L1.12.BUNGA_PCT', t, f=RK) / 12; x['pbunga'] = g_('L1.15.PDPT_BUNGA', t)
    x['keu'] = x['b_ki'] + x['b_rk'] + LS[t]['bunga'] + FIN[t]['bunga'] - x['pbunga']; x['lsp'] = x['ebit'] - x['keu']
    # pajak (K-83..K-87)
    x['kor'] = g_('L1.13.KOREKSI', t); pkp += x['lsp'] + x['kor']; assert g_('L1.13.RUGI_FISKAL_AWAL', t) == 0; x['pkp'] = pkp; x['ytd'] = max(F(0), pkp) * g_('L1.13.TARIF_PPH', t); x['pph'] = x['ytd'] - ytd0; ytd0 = x['ytd']
    x['pt'] = g_('L1.13.PAJAK_TANGGUHAN_SALDO', t); x['b_pt'] = z['pt'] - x['pt']; x['lb'] = x['lsp'] - x['pph'] - x['b_pt']; x['ukur'] = g_('L1.9.UKUR_ULANG', t); x['ocib'] = -x['ukur']
    x['pph25'] = g_('L1.13.PPH25', t); x['pph29'] = g_('L1.13.BAYAR_PPH29', t); x['pph_s'] = z['pph_s'] + x['pph'] - x['pph25'] - x['pph29']
    # PPN (K-80..K-82)
    x['dppn'] = {**{c: SHIP[t][c]['neto'] for c in C1}, **{c: X[c]['dppn'] for c in C2}}; x['ppn_k'] = (sum(x['dppn'][c] * pk[c] for c in C) + JS[t]['pend']) * tp
    x['beli_n'] = x['beli_b'] - x['int']; x['tunai'] = o1['tunai'] + o2['tunai']
    x['dlain'] = x['ga_tot'] + x['tunai'] + x['kirim_l1'] + x['promosi'] + x['listing'] + x['jual1'] + x['kh2']; x['capex'] = sum(FA[t][a]['capex'] for a in A); x['d12'] = e12s(X, 'tur') + e12s(X, 'pihak3')
    x['ppn_m'] = (x['beli_n'] + x['dlain'] + x['capex'] + x['d12']) * tp * pm; x['setor'] = max(F(0), z['ppn']); x['ppn'] = z['ppn'] + x['ppn_k'] - x['ppn_m'] - x['setor']
    # modal kerja (K-91..K-96)
    x['dpo_b'], x['dpo_l'], x['hakr'] = g_('L1.14.DPO_BAHAN', t), g_('L1.14.DPO_LAIN', t), g_('L1.12.HARI_AKRUAL', t)
    x['ub'] = x['beli_n'] * PPNF[t] * x['dpo_b'] / D; x['ul'] = x['dlain'] * PPNF[t] * x['dpo_l'] / D; x['akr'] = (x['ga_tot'] + x['tunai']) * x['hakr'] / D
    assert not any(g_('L1.14.UM_PELANGGAN', t, c=c) for c in C) and g_('L1.14.TALANGAN', t) == 0
    x['umpk'] = g_('L1.14.UM_PEMASOK', t); x['piut_pr'] = sum(PRN[t][r]['piut'] for r in RR); x['um_pr'] = sum(PRN[t][r]['um'] for r in RR); x['prr'] = e12s(X, 'PIUT_REFUND'); x['prepaid'] = PP[t]['akhir']
    for n in ('thr', 'gaji', 'bpjs', 'bonus'): x['u_' + n] = sum(SD[t][k]['u_' + n] for k in K)
    x['pesangon'] = g_('L1.9.BAYAR_PESANGON', t); x['imb'] = z['imb'] + x['imbal'] - x['pesangon'] + x['ukur']; x['prov'] = z['prov'] + x['prov_b'] - x['prov_p']; x['pemb'] = FIN[t]['saldo']
    x['L12'] = {n: e12s(X, n) for n in LIAB12}; x['l12'] = jml(x['L12']); x['kd'] = e12s(X, 'KAS_DIBATASI_E')
    x['mka'] = jml(x['piut']) - jml(x['ckpn']) + x['pers'] - x['pen'] + x['piut_pr'] + x['um_pr'] + x['prr'] + x['umpk'] + x['prepaid']
    x['mkl'] = x['ub'] + x['ul'] + x['akr'] + x['u_thr'] + x['u_gaji'] + x['u_bpjs'] + x['u_bonus'] + x['imb'] + x['pph_s'] + x['ppn'] + x['prov'] + x['pemb'] + x['l12']
    # arus kas (K-103), pinjaman, revolver (K-70, K-71)
    x['op'] = x['lb'] + x['peny_tot'] + x['b_pt'] - x['laba_lepas'] - (x['mka'] - z['mka']) + (x['mkl'] - z['mkl']) - x['ukur'] - (x['kd'] - z['kd'])
    x['hasil'] = sum(FA[t][a]['hasil'] for a in A); x['inv'] = x['hasil'] - x['capex']
    x['cair'] = g_('L1.12.CAIR', t, f=KI); x['angs'] = g_('L1.12.ANGSURAN', t, f=KI); x['div'] = g_('L1.13.DIVIDEN', t); x['setm'] = g_('L1.13.SETOR_MODAL', t)
    x['fin0'] = x['cair'] - x['angs'] - LS[t]['pokok'] + x['setm'] - x['div']; pre = x['kas_pre'] = z['kas'] + x['op'] + x['inv'] + x['fin0']; km = g_('L1.12.KAS_MIN', t); pl = g_('L1.12.PLAFON', t, f=RK)
    x['rv'] = min(km - pre, pl - z['rk']) if pre < km else -min(pre - km, z['rk']); x['fin'] = x['fin0'] + x['rv']; x['kas'] = pre + x['rv']; x['ki'] = z['ki'] + x['cair'] - x['angs']; x['rk'] = z['rk'] + x['rv']
    x['bersih'] = x['op'] + x['inv'] + x['fin']; x['modal'] = z['modal'] + x['setm']; x['sl'] = z['sl'] + x['lb'] - x['div']; x['oci'] = z['oci'] + x['ocib']
    x['fa_h'] = sum(FA[t][a]['h'] for a in A); x['fa_k'] = sum(FA[t][a]['k'] for a in A); x['adp'] = sum(FA[t][a]['adp'] for a in A); x['rou'] = LS[t]['rou']; x['ls'] = LS[t]['liab']
    x['aset'] = x['kas'] + x['mka'] + x['fa_h'] - x['fa_k'] + x['adp'] + x['rou'] + x['pt'] + x['kd']; x['liab'] = x['mkl'] + x['ki'] + x['rk'] + x['ls']; x['ek'] = x['modal'] + x['sl'] + x['oci']
    x['z'] = z; R[t] = x; z = x

def kas_langsung(t):
    # penerimaan dan pembayaran per jenis; pajak memakai jumlah yang benar-benar disetor, bukan perubahan saldonya
    x, z, X = R[t], R[t]['z'], E2[t]; e = lambda n: e12s(X, n); dl = lambda n: sum(X[c][n] - X[c]['L0'][n] for c in C2)
    pr = lambda n: sum(INV[t][p][n] for p in P); sdm = x['u_thr'] + x['u_gaji'] + x['u_bpjs'] + x['u_bonus']; sdm0 = z['sdm'] if 'sdm' in z else z['u_thr'] + z['u_gaji'] + z['u_bpjs'] + z['u_bonus']
    masuk = x['pend'] - e('poin_h') + x['ppn_k'] - (jml(x['piut']) - jml(z['piut'])) + x['pbunga'] + x['ll']
    masuk += pr('rabat') + pr('klaim') + pr('pp') + pr('insentif') + pr('klaim_rusak') - x['tolak'] - (x['piut_pr'] - z['piut_pr'])
    masuk += dl('DANA_TITIPAN') + dl('UTANG_PEMASOK') + dl('LIAB_DOMPET') + dl('UTANG_PUNGUTAN') + dl('UM_PELANGGAN') - dl('PIUT_REFUND') - dl('KAS_DIBATASI_E')
    keluar = x['beli_n'] + x['dlain'] + x['d12'] + x['ppn_m'] - (x['ub'] - z['ub']) - (x['ul'] - z['ul']) - (x['akr'] - z['akr']) - dl('UTANG_BIAYA')
    keluar += x['um_pr'] - z['um_pr'] + x['umpk'] - z['umpk'] + JS[t]['hpp'] + e('bayar') + e('komp') + e('fraud') + e('selisih') + x['komisi'] + e('voucher') + e('poin_b')
    keluar += sum(SD[t][k]['tot'] for k in K) - (sdm - sdm0) + x['pesangon'] + PP[t]['bayar'] + x['prov_p'] + x['setor'] + x['pph25'] + x['pph29']
    keluar += x['b_ki'] + x['b_rk'] + LS[t]['bunga'] + FIN[t]['bunga'] - (x['pemb'] - z['pemb'])
    return masuk - keluar
def periksa():
    out = [('awal', 'jumlah tb_awal', jml(TB0)), ('awal', 'aset - liabilitas - ekuitas', OP['aset'] - OP['liab'] - OP['ek'])]
    for t in T:
        x = R[t]; w = lambda n, v: out.append((t, n, F(v)))
        w('aset - liabilitas - ekuitas', x['aset'] - x['liab'] - x['ek']); w('kas awal + arus kas bersih - kas akhir', x['z']['kas'] + x['bersih'] - x['kas'])
        tt = T[:T.index(t) + 1]; ak = lambda n: sum(R[s][n] for s in tt)
        w('utang PPh - (pembuka + beban kini - PPh 25 - PPh 29, kumulatif)', x['pph_s'] - (o('L1.13.UTANG_PPH') + ak('pph') - ak('pph25') - ak('pph29')))
        w('saldo PPN - (pembuka + keluaran - masukan - setoran, kumulatif)', x['ppn'] - (o('L1.13.SALDO_PPN') + ak('ppn_k') - ak('ppn_m') - ak('setor')))
        w('imbalan kerja, mutasi kumulatif', x['imb'] - (o('L1.9.LIAB_IMBALAN') + ak('imbal') - ak('pesangon') + ak('ukur')))
        w('provisi, mutasi kumulatif', x['prov'] - (o('L1.12.PROVISI') + ak('prov_b') - ak('prov_p')))
        w('pinjaman, mutasi kumulatif', x['ki'] - (o('L1.12.PINJAMAN', f=KI) + ak('cair') - ak('angs')))
        w('saldo laba, mutasi kumulatif', x['sl'] - (o('L1.13.SALDO_LABA') + ak('lb') - ak('div')))
        w('arus kas operasi tidak langsung - metode langsung', x['op'] - kas_langsung(t))
        w('piutang iklan - tagihan kredit neto internal x (1 + PPN) x hari (K-90)', x['piut'][C2[2]] - x['dtag'][C2[2]] * (1 + g_('L1.13.TARIF_PPN', t)) * x['dso'][C2[2]] / DAYS[t])
        for p in P:
            v = INV[t][p]; w(f'stok akhir - target ({p})', v['akhir'] - v['target']); w(f'saldo Rp - stok akhir x biaya rata-rata ({p})', v['ev'] - v['avg'] * v['akhir'])
        w('pool E1 habis (alokasi + menganggur - pool - bagian kegiatan)', O1[t]['kontrol']); w('pool E12 habis (alokasi + menganggur - pool - bagian kegiatan)', O2[t]['kontrol'])
        w('upah langsung E1 + E12 - SDM LANGSUNG', jml(O1[t]['upah']) + jml(O2[t]['upah']) - SD[t]['LANGSUNG']['tot'])
        for c in C2:
            e = E2[t][c]
            if e['agen']:
                w(f'dana titipan - target ({c})', e['DANA_TITIPAN'] - e['titip_t'])
                w(f'kas dibatasi + piutang refund - dana titipan, tetap terhadap awal ({c})', e['KAS_DIBATASI_E'] + e['PIUT_REFUND'] - e['DANA_TITIPAN'] - (e['L0']['KAS_DIBATASI_E'] + e['L0']['PIUT_REFUND'] - e['L0']['DANA_TITIPAN']))
        w('rabat dan klaim per pemasok - per produk', sum(PRN[t][r]['terhitung'] for r in RR) - sum(INV[t][p][n] for p in P for n in ('rabat', 'klaim', 'pp', 'insentif', 'klaim_rusak')))
    return out
if __name__ == '__main__':
    for t, n, v in periksa():
        if v: print('TIDAK NOL', t, n, float(v))
    print('isian tak dipakai:', [k for k in IS if k not in DIPAKAI]); print('saldo awal tak dipakai:', [k for k in SA if k not in SA_PAKAI])
    for n in ('pend', 'hpp1', 'hpp', 'bj', 'bu', 'lain', 'ebit', 'keu', 'lsp', 'pph', 'lb', 'op', 'inv', 'fin', 'rv', 'kas', 'mka', 'mkl', 'aset', 'liab', 'ek', 'ppn', 'pph_s', 'bck', 'b_nrv', 'int', 'kd'): print(f'{n:8s}', *[fmt(R[t][n]).rjust(24) for t in T])
    for t in T:
        print(t, 'E1 util', {s: round(float(v), 4) for s, v in CAP[t]['util'].items()}, 'ruang', float(CAP[t]['uruang']), 'fs', float(CAP[t]['fs']), 'idle', float(O1[t]['idle']), '| E12', float(O2[t]['ut']), float(O2[t]['fs']), float(O2[t]['idle']))
        print('  minimal nol:', [min(E2[t][c][n] for c in C2 if E2[t][c]['agen']) > 0 for n in ('cair', 'byr_penjual', 'setor_p')], 'batas insentif', [E2[t][c]['kurang'] == E2[t][c]['ins'] for c in C2], 'stok butuh', [float(INV[t][p]['butuh']) for p in P])
