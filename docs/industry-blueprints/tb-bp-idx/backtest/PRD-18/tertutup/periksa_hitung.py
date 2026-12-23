"""Pemeriksaan sendiri penulis: menghitung engine E2 PRD-18 dari masukan/ MENURUT TEKS KEBIJAKAN bagian B-E (bukan dari rumus),
lalu membandingkannya dengan keluaran mesin yang sudah ada (dibuat penyusun workbook, /tmp/p18). Mesin tidak dijalankan.
Nilai lapis umum yang dibutuhkan engine (gaji, THR, bonus, BPJS per kelompok, penyusutan PABRIK, indeks, hari kerja) dibaca dari keluaran itu."""
import csv, math, sys
from collections import defaultdict
D = '/home/claude/backtest/PRD-18/'
K = sys.argv[1] if len(sys.argv) > 1 else '/tmp/p18'
PER = ['2027-01', '2027-02', '2027-03']
ang = defaultdict(list); atr = {}
for r in csv.DictReader(open(D + 'masukan/anggota.csv', encoding='utf-8')):
    ang[r['dimensi']].append(r['anggota'])
P, C, S, M, J, G = ang['p'], ang['c'], ang['s'], ang['m'], ang['j'], ang['g']
isi = defaultdict(dict)  # id -> (indeks, periode) -> nilai
for r in csv.DictReader(open(D + 'masukan/isian.csv', encoding='utf-8')):
    isi[r['id']][(r['indeks'], r['periode'])] = r['nilai']
def ix(**k): return '|'.join(f'{a}={b}' for a, b in k.items())
def v(i, t, **k):
    d = isi.get(i, {}); key = ix(**k)
    x = d.get((key, t), d.get((key, '*')))
    if x is None: return 0.0
    try: return float(x)
    except ValueError: return x
saw = {(r['id'], r['indeks']): float(r['nilai']) for r in csv.DictReader(open(D + 'masukan/saldo_awal.csv', encoding='utf-8'))}
hari = {r['periode']: int(r['hari_kalender']) for r in csv.DictReader(open(D + 'masukan/periode.csv', encoding='utf-8'))}
H = {}
for r in csv.DictReader(open(K + '/hasil.csv', encoding='utf-8')):
    H[(r['id'], r['indeks'], r['periode'])] = r['nilai']
def h(i, t, ind=''): return float(H[(i, ind, t)] or 0)

R = defaultdict(dict)  # hasil hitung tangan: (id, indeks) -> {periode: nilai}
def put(i, ind, t, x): R[(i, ind)][t] = x
st_jadi = {p: saw.get(('L2.E2.STOK_JADI_UNIT', 'p=' + p), 0) for p in P}
sd_jadi = {p: saw.get(('L2.E2.SALDO_JADI', 'p=' + p), 0) for p in P}
wip = {p: saw.get(('L2.E2.SALDO_WIP', 'p=' + p), 0) for p in P}
st_b = {m: saw.get(('L2.E2.STOK_UNIT', 'm=' + m), 0) for m in M}
sd_b = {m: saw.get(('L2.E2.SALDO_BAHAN', 'm=' + m), 0) for m in M}
lewat = lambda p, s: v('L2.E2.TIDAK_LEWAT', '*', p=p, s=s) != 'YA'
grup = {s: v('L3.PRD18.GRUP_STASIUN', '*', s=s) for s in S}
basis_upah = {s: v('L3.PRD18.BASIS_UPAH_L3', '*', s=s) for s in S}
kel = {m: v('L3.PRD18.KELOMPOK_BAHAN', '*', m=m) for m in M}
bp = {m: v('L2.E2.BASIS_PAKAI', '*', m=m) for m in M}
titik = [s for s in S if v('L2.E2.STASIUN_PROSES', '*', s=s) == 'YA']

def jual_p(t):
    return {p: sum(v('L2.E2.VOL_JUAL', t, p=p, c=c) for c in C) for p in P}  # skenario kosong

def resep(p, m, t):
    lb = v('L3.PRD18.LITER_BATCH', t, p=p)
    if kel[m] == 'FORMULA': return v('L3.PRD18.TAKARAN_BATCH', t, p=p, m=m) / lb if lb else 0
    if kel[m] == 'AKTIF': return v('L3.PRD18.TAKARAN_BATCH', t, p=p, m=m) * (1 + v('L3.PRD18.KELEBIHAN_AKTIF', t, p=p)) / lb if lb else 0
    if kel[m] == 'TINTER': return v('L3.PRD18.TINTER_L', t, p=p)
    if kel[m] == 'KEMASAN': return v('L3.PRD18.KEMASAN_L', t, p=p)
    return 0

def rencana_prod(t, nxt, awal):
    jp = jual_p(t); jn = jual_p(nxt); hk = hari[t]; out = {}
    for p in P:
        tgt = jn[p] * v('L3.PRD18.HARI_FG', t, p=p) / hk
        hapus = awal[p] * v('L3.PRD18.HAPUS_PCT', t, p=p)
        out[p] = (max(0, jp[p] + tgt - awal[p] + hapus), hapus, tgt)
    return out

def alur(p, vp, t):
    rej = {s: (v('L3.PRD18.REJECT_STASIUN', t, p=p, s=s) if lewat(p, s) else 0) for s in S}
    masuk, keluar = {}, {}
    for k, s in enumerate(S):
        prod = 1.0
        for s2 in S[k:]: prod *= (1 - rej[s2])
        masuk[s] = vp / prod if lewat(p, s) else 0
        keluar[s] = masuk[s] * (1 - rej[s])
    prod = 1.0
    for s2 in S: prod *= (1 - rej[s2])
    return masuk, keluar, vp / prod

def pakai_bulan(t, nxt_dummy, vp):
    """pemakaian rencana per p,m untuk produksi vp"""
    out = {}
    for p in P:
        masuk, keluar, inp = alur(p, vp[p], t)
        for m in M:
            r = resep(p, m, t)
            if bp[m] == 'BAGUS': std = r * vp[p]
            elif bp[m] == 'PROSES': std = r * sum(keluar[s] for s in titik)
            else: std = r * inp * (1 - v('L3.PRD18.REWORK_L3', t, p=p))
            out[(p, m)] = std * (1 + v('L3.PRD18.SELISIH_PAKAI_STD', t, m=m))
    return out

# rencana produksi semua bulan dulu (pemakaian bulan berikut butuh produksi bulan berikut)
awal = dict(st_jadi); VP = {}; HAPUS = {}
for i, t in enumerate(PER):
    nxt = PER[min(i + 1, len(PER) - 1)]
    rp = rencana_prod(t, nxt, awal)
    VP[t] = {p: rp[p][0] for p in P}; HAPUS[t] = {p: rp[p][1] for p in P}
    for p in P: awal[p] = awal[p] + VP[t][p] - jual_p(t)[p] - HAPUS[t][p]
PAKAI = {t: pakai_bulan(t, None, VP[t]) for t in PER}

for i, t in enumerate(PER):
    nxt = PER[min(i + 1, len(PER) - 1)]; hk = hari[t]; HK = h('L1.1.HARI_KERJA', t)
    ii = h('L1.1.IDX_INFL', t); iu = h('L1.1.IDX_UPAH', t)
    jp = jual_p(t); vp = VP[t]
    # pendapatan
    pdpt_c = defaultdict(float)
    for p in P:
        for c in C:
            k = v('L2.E2.VOL_JUAL', t, p=p, c=c) * v('L2.E2.HARGA', t, p=p, c=c)
            dis = k * v('L3.PRD18.DISKON_KANAL', t, c=c); kl = k * v('L2.E2.KLAIM_PCT', t, p=p, c=c)
            ret = (k - dis) * v('L3.PRD18.RETUR_KANAL', t, p=p, c=c)
            put('L2.E2.PDPT_NETO', f'p={p}|c={c}', t, k - dis - kl - ret); pdpt_c[c] += k - dis - kl - ret
    # kapasitas
    jt, jps, jm, jo = {}, {}, defaultdict(float), defaultdict(float); jmp, jop = defaultdict(float), defaultdict(float)
    MASUK, KELUAR, INP = {}, {}, {}
    for p in P:
        MASUK[p], KELUAR[p], INP[p] = alur(p, vp[p], t)
    for s in S:
        L = v('L3.PRD18.LINI_L3', t, s=s); SH = v('L3.PRD18.SHIFT_L3', t, s=s); JS = v('L3.PRD18.JAM_SHIFT_L3', t, s=s)
        kotor = HK * SH * JS * L
        henti = v('L3.PRD18.HENTI_LAIN_PCT', t, s=s) + (v('L3.PRD18.SETUP_JAM', t, s=s) * v('L3.PRD18.SETUP_KALI', t, s=s) / kotor if kotor else 0)
        jt[s] = kotor * (1 - henti); jps[s] = HK * JS * L * (1 - henti); put('L3.PRD18.HENTI_TOTAL', 's=' + s, t, henti)
        for p in P:
            if s == 'dispersi dan penggilingan':
                lb = v('L3.PRD18.LITER_BATCH', t, p=p)
                jmu = v('L3.PRD18.JAM_GILING_BATCH', t, p=p) * (1 + v('L3.PRD18.ULANG_GILING_PCT', t, p=p)) / lb if lb else 0
            elif grup[s] == 'LAIN': jmu = v('L3.PRD18.JAM_MESIN_LAIN', t, p=p, s=s)
            else: jmu = 0
            x = MASUK[p][s] * jmu; jm[s] += x; jmp[p] += x; jm[(p, s)] = x
            y = MASUK[p][s] * v('L3.PRD18.JAM_ORANG_STD', t, p=p, s=s); jo[s] += y; jop[p] += y; jo[(p, s)] = y
        put('L2.E2.JAM_MESIN', 's=' + s, t, jm[s]); put('L2.E2.JAM_TERSEDIA', 's=' + s, t, jt[s])
    for p in P:
        for s in S: put('L2.E2.INPUT_STASIUN', f'p={p}|s={s}', t, MASUK[p][s])
        put('L2.E2.VOL_PROD', 'p=' + p, t, vp[p]); put('L2.E2.INPUT_UNIT', 'p=' + p, t, INP[p]); put('L2.E2.JAM_ORANG_P', 'p=' + p, t, jop[p])
        put('L2.E2.PDPT_GRADE2', 'p=' + p, t, (INP[p] - vp[p]) * v('L3.PRD18.AFAL_JUAL_PCT', t, p=p) * v('L3.PRD18.NRV_AFAL', t, p=p))
    util = {s: (jm[s] / jt[s] if jt[s] else 0) for s in S}; upen = max(util.values()); put('L2.E2.UTIL_PENENTU', '', t, upen)
    biaya_shift = {}
    for s in S:
        cad = v('L2.E2.SHIFT_CADANGAN', t, s=s); kurang = max(0, jm[s] - jt[s])
        sa = min(cad, math.ceil(kurang / jps[s])) if cad and jps[s] else 0
        biaya_shift[s] = sa * v('L2.E2.BIAYA_SHIFT_DASAR', t, s=s) * iu
        put('L2.E2.SHIFT_AKTIF', 's=' + s, t, sa); put('L2.E2.BIAYA_SHIFT', 's=' + s, t, biaya_shift[s])
    # afal
    afal = sum((INP[p] - vp[p]) * v('L3.PRD18.AFAL_JUAL_PCT', t, p=p) * v('L3.PRD18.NRV_AFAL', t, p=p) for p in P)
    put('L2.E2.IF_PDPT_SAMPINGAN', '', t, afal)
    # bahan
    pk = PAKAI[t]; pkn = PAKAI[nxt]; hr = {}; beli_tot = 0
    for m in M:
        pm = sum(pk[(p, m)] for p in P); pmn = sum(pkn[(p, m)] for p in P)
        landed = (v('L3.PRD18.HARGA_PO', t, m=m) * (1 - v('L3.PRD18.POTONGAN_LOT', t, m=m)) + v('L3.PRD18.ONGKOS_ANGKUT', t, m=m))
        su = 1 - v('L3.PRD18.SUSUT_TERIMA', t, m=m); harga = landed / su if su else 0; put('L3.PRD18.HARGA_LANDED', 'm=' + m, t, harga)
        tgt = pmn * v('L3.PRD18.HARI_STOK', t, m=m) / hk
        beli = max(0, pm + tgt - st_b[m]); brp = beli * harga; beli_tot += brp
        hr[m] = (sd_b[m] + brp) / (st_b[m] + beli) if st_b[m] + beli else 0
        put('L2.E2.HARGA_RATA', 'm=' + m, t, hr[m])
        st_b[m] = st_b[m] + beli - pm; sd_b[m] = sd_b[m] + brp - pm * hr[m]
        put('L2.E2.PAKAI_M', 'm=' + m, t, pm); put('L2.E2.BELI_RP', 'm=' + m, t, brp); put('L2.E2.SALDO_BAHAN', 'm=' + m, t, sd_b[m])
    # energi
    en = {p: sum(KELUAR[p][s] * v('L3.PRD18.ENERGI_STD', t, p=p, s=s, j=j) * v('L3.PRD18.HARGA_ENERGI_L3', t, j=j) for s in S for j in J) * ii for p in P}
    # upah
    tj = v('L1.9.TARIF_JAM_HARIAN', t)
    uvp = {p: sum((jo[(p, s)] * tj if basis_upah[s] == 'JAM' else 0) + (KELUAR[p][s] * v('L3.PRD18.TARIF_BORONG_L3', t, s=s) if basis_upah[s] == 'BORONG' else 0) for s in S) * iu for p in P}
    shp = {p: sum((biaya_shift[s] * jm[(p, s)] / jm[s]) if jm[s] else 0 for s in S) for p in P}
    def sdm_tetap(k):
        return sum(h(x, t, 'k=' + k) for x in ['L1.9.GAJI_BULANAN', 'L1.9.THR', 'L1.9.BONUS', 'L1.9.KES', 'L1.9.JHT', 'L1.9.JKK', 'L1.9.JKM', 'L1.9.JP'])
    sisa = sdm_tetap('LANGSUNG'); sjo = sum(jop.values())
    upah = {p: uvp[p] + shp[p] + sisa * jop[p] / sjo for p in P}
    for p in P: put('L2.E2.UPAH_VAR_PRODUK', 'p=' + p, t, uvp[p]); put('L2.E2.SHIFT_PRODUK', 'p=' + p, t, shp[p])
    put('L2.E2.UPAH_VARIABEL', '', t, sum(uvp.values()))
    put('L2.E2.IF_UPAH_VARIABEL', '', t, sum(uvp.values()) + sum(biaya_shift.values()))
    # pool
    sjm = sum(jmp.values())
    nil = [sdm_tetap('TIDAK_LANGSUNG'), sdm_tetap('STAF_PABRIK'), h('L1.11.PENY_TUJUAN', t, 'u=PABRIK') + h('L1.12.PENY_ROU_TUJUAN', t, 'u=PABRIK'),
           v('L2.E2.POOL_LISTRIK_DASAR', t) * ii, v('L2.E2.POOL_AIR_DASAR', t) * ii, v('L2.E2.POOL_PEML_MESIN_DASAR', t) * ii,
           v('L2.E2.POOL_PEML_BANG_DASAR', t) * ii, v('L2.E2.POOL_RT_PABRIK_DASAR', t) * ii, v('L2.E2.POOL_MUTU_DASAR', t) * ii, v('L2.E2.POOL_ASURANSI_PABRIK_DASAR', t) * ii]
    basis = ['jo', 'jo', 'jm', 'jm', 'jm', 'jm', 'luas', 'jo', 'vol', 'jm']
    gerak = {'L2.E2.POOL_LISTRIK_GERAK': v('L2.E2.POOL_LISTRIK_TARIF', t) * sjm * ii, 'L2.E2.POOL_AIR_GERAK': v('L2.E2.POOL_AIR_TARIF', t) * sjm * ii,
             'L2.E2.POOL_PEML_MESIN_GERAK': v('L2.E2.POOL_PEML_MESIN_TARIF', t) * sjm * ii}
    for k2, x in gerak.items(): put(k2, '', t, x)
    fs = min(1, upen / v('L3.PRD18.UTIL_NORMAL', t)); put('L2.E2.FAKTOR_SERAP', '', t, fs)
    ovh = {p: sum(gerak.values()) * jmp[p] / sjm for p in P}; idle = 0
    for p in P: put('L2.E2.OVH_GERAK', 'p=' + p, t, ovh[p])
    for g, n, b in zip(G, nil, basis):
        put('L2.E2.POOL_NILAI', 'g=' + g, t, n)
        var = n * v('L3.PRD18.POOL_VAR_L3', t, g=g); tetap = n - var; dis = tetap * fs; idle += tetap - dis
        drv = {p: {'jo': jop[p], 'jm': jmp[p], 'vol': vp[p], 'luas': v('L2.E2.LUAS_PRODUK', t, p=p)}[b] for p in P}
        sd = sum(drv.values())
        if sd:
            for p in P: ovh[p] += (var + dis) * drv[p] / sd
        else: idle += var + dis
    put('L2.E2.IDLE', '', t, idle)
    pool_tunai = sum(nil[3:]) + sum(gerak.values())
    put('L2.E2.IF_OVH_TUNAI', '', t, pool_tunai + sum(en.values()))
    hpp_tot = idle; persed = sum(sd_b.values())
    for p in P:
        for m in M: put('L2.E2.BIAYA_BAHAN', f'p={p}|m={m}', t, pk[(p, m)] * hr[m])
        bb = sum(pk[(p, m)] * hr[m] for m in M); bpr = bb + upah[p] + en[p] + ovh[p]
        w1 = bpr * v('L3.PRD18.HARI_BDP', t, p=p) / hk; sel = bpr + wip[p] - w1; wip[p] = w1
        den = st_jadi[p] + vp[p]; hu = (sd_jadi[p] + sel) / den if den else 0
        hpp = jp[p] * hu; af = HAPUS[t][p] * hu
        sd_jadi[p] = sd_jadi[p] + sel - hpp - af; st_jadi[p] = st_jadi[p] + vp[p] - jp[p] - HAPUS[t][p]
        hpp_tot += hpp + af; persed += w1 + sd_jadi[p]
        for k2, x in [('L2.E2.ENERGI', en[p]), ('L2.E2.UPAH_PRODUK', upah[p]), ('L2.E2.OVH_PRODUK', ovh[p]), ('L2.E2.BIAYA_PROD', bpr),
                      ('L2.E2.SALDO_WIP', w1), ('L2.E2.HPP_UNIT', hu), ('L2.E2.HPP', hpp), ('L2.E2.AFKIR', af), ('L2.E2.SALDO_JADI', sd_jadi[p]), ('L2.E2.STOK_JADI_UNIT', st_jadi[p])]:
            put(k2, 'p=' + p, t, x)
    put('L2.E2.IF_HPP', '', t, hpp_tot); put('L2.E2.IF_SALDO_PERSEDIAAN', '', t, persed); put('L2.E2.IF_BELI', '', t, beli_tot)
    put('L1.15.PENDAPATAN', '', t, sum(pdpt_c.values()) + afal)
    # lapis umum yang bergantung pada engine (K-40, K-41, K-66, K-80, K-81, K-90, K-92)
    tp = v('L1.13.TARIF_PPN', t); pm_ = v('L1.13.PORSI_PPN_MASUKAN', t)
    put('L1.13.PPN_KELUARAN', '', t, (sum(pdpt_c[c] * v('L1.13.PORSI_KENA_PPN', t, c=c) for c in C) + afal) * tp)
    kirim = sum(sum(v('L2.E2.VOL_JUAL', t, p=p, c=c) for p in P) * v('L1.8.KIRIM_UNIT', t, c=c) for c in C)
    for c in C:
        put('L1.8.KOMISI', 'c=' + c, t, pdpt_c[c] * v('L1.8.KOMISI_PCT', t, c=c))
        put('L1.14.PIUTANG', 'c=' + c, t, pdpt_c[c] * (1 + v('L1.13.PORSI_KENA_PPN', t, c=c) * tp) * v('L1.14.DSO', t, c=c) / hk)
    dbl = h('L1.10.TOTAL_TUNAI', t) + pool_tunai + sum(en.values()) + kirim + v('L1.8.PROMOSI_DASAR', t) * ii + sum(v('L1.8.LISTING', t, c=c) for c in C)
    put('L1.13.DASAR_BELI_LAIN', '', t, dbl)
    put('L1.13.PPN_MASUKAN', '', t, (beli_tot + dbl + sum(v('L1.11.CAPEX', t, a=a) for a in ang['a'])) * tp * pm_)
    put('L1.12.AKRUAL', '', t, (h('L1.10.TOTAL_TUNAI', t) + pool_tunai + sum(en.values())) * v('L1.12.HARI_AKRUAL', t) / hk)
    put('L1.14.UTANG_LAIN', '', t, dbl * (1 + tp * pm_) * v('L1.14.DPO_LAIN', t) / hk)
    put('L1.14.UTANG_BAHAN', '', t, beli_tot * (1 + tp * pm_) * v('L1.14.DPO_BAHAN', t) / hk)
    put('L1.9.UTANG_GAJI', 'k=LANGSUNG', t, (h('L1.9.GAJI_BULANAN', t, 'k=LANGSUNG') + sum(uvp.values()) + sum(biaya_shift.values())) * v('L1.9.HARI_BAYAR_GAJI', t) / hk)

n = beda = 0
for (i, ind), d in sorted(R.items()):
    for t, x in d.items():
        m = h(i, t, ind); n += 1
        if abs(m - x) > max(0.5, 1e-9 * abs(m)):
            beda += 1; print('BEDA', i, ind, t, 'tangan', round(x, 4), 'mesin', round(m, 4))
print(f'diperiksa {n} sel, beda {beda}')
