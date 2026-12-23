"""Pemeriksa penulis PRD-11: menghitung pos engine E3 dengan cara yang ditulis di KEBIJAKAN (bagian B-E),
dari masukan/, lalu membandingkannya dengan keluaran mesin lama (dibuat penyiap, bukan dijalankan penulis).
Nilai lapis umum yang dipakai engine (biaya SDM per kelompok, penyusutan PABRIK) diambil dari keluaran itu.
Pemakaian: python3 -I hitung_tangan.py <folder keluaran mesin>"""
import csv, math, sys
from collections import defaultdict
D = '/home/claude/backtest/PRD-11/masukan/'
OUT = sys.argv[1]
PER = ['2027-01', '2027-02', '2027-03']
HK = {'2027-01': 31, '2027-02': 28, '2027-03': 31}

ang = defaultdict(list)
for r in csv.DictReader(open(D + 'anggota.csv', encoding='utf-8')):
    ang[(r['dimensi'], r['lingkup'])].append(r['anggota'])
P = ang[('p', 'E3')]; C = ang[('c', 'E3')]; S = ang[('s', 'E3')]; M = ang[('m', 'E3')]; B = ang[('b', 'E3')]; J = ang[('j', 'E3')]
BERAS, TEPUNG = P
S_KER, S_PEC, S_GIL, S_SOR, S_KEM = S

isi = defaultdict(dict)  # id -> {(indeks tuple, periode): nilai}
for r in csv.DictReader(open(D + 'isian.csv', encoding='utf-8')):
    idx = tuple(sorted(x.split('=', 1)[1] for x in r['indeks'].split('|'))) if r['indeks'] else ()
    isi[r['id']][(idx, r['periode'])] = r['nilai']

def v(i, t, *idx, angka=True):
    k = tuple(sorted(idx))
    d = isi.get(i, {})
    x = d.get((k, t), d.get((k, '*')))
    if x is None:
        return 0.0 if angka else ''
    return float(x) if angka else x

sa = {}
for r in csv.DictReader(open(D + 'saldo_awal.csv', encoding='utf-8')):
    sa[(r['id'], r['indeks'].split('=', 1)[1] if r['indeks'] else '')] = float(r['nilai'])

mesin = {}
for r in csv.DictReader(open(OUT + '/hasil.csv', encoding='utf-8')):
    mesin[(r['id'], r['indeks'], r['periode'])] = r['nilai']
def mv(i, idx, t):
    return float(mesin[(i, idx, t)])

# ---------------- input per bulan menurut kebijakan ----------------
def masukan_bulan(t):
    hk = HK[t]; libur = v('L1.1.HARI_LIBUR', t); hker = hk - libur
    infl = 1.0
    for q in PER[:PER.index(t) + 1]:
        infl *= 1 + v('L1.1.INFLASI', q)
    upah = 1.0
    for q in PER[:PER.index(t) + 1]:
        upah *= 1 + v('L1.1.NAIK_UPAH', q)
    rend = {}; koef = defaultdict(float); jm = {}; jo = {}; en = defaultdict(float)
    for p in P:
        rend[(p, S_KER)] = 1 - v('L3.PRD11.SUSUT_KERING', t, p)
        rend[(p, S_PEC)] = v('L3.PRD11.REND_PECAH', t, p)
        rend[(p, S_GIL)] = v('L3.PRD11.REND_GILING', t, p)
        rend[(p, S_SOR)] = v('L3.PRD11.PORSI_KEPALA', t, p)
        rend[(p, S_KEM)] = (1 - v('L3.PRD11.REJECT_KEMAS', t, p)) / (1 + v('L3.PRD11.SELISIH_ISI', t, p))
        koef[(p, 'sekam', S_PEC)] = v('L3.PRD11.KOEF_SEKAM', t, p)
        koef[(p, 'menir', S_GIL)] = v('L3.PRD11.KOEF_MENIR', t, p)
        koef[(p, 'dedak', S_GIL)] = v('L3.PRD11.KOEF_DEDAK', t, p)
        koef[(p, 'bran dan pollard', S_GIL)] = v('L3.PRD11.KOEF_BRAN', t, p)
        koef[(p, 'beras patah', S_SOR)] = v('L3.PRD11.KOEF_PATAH', t, p)
        jm[(p, S_KER)] = v('L3.PRD11.JAM_KERING', t, p)
        jm[(p, S_PEC)] = v('L3.PRD11.JAM_PECAH', t, p)
        jm[(p, S_GIL)] = v('L3.PRD11.JAM_GILING', t, p)
        jm[(p, S_SOR)] = v('L3.PRD11.JAM_SORTASI', t, p)
        jm[(p, S_KEM)] = v('L2.E3.JAM_MESIN_UNIT', t, p, S_KEM)
        for s in S:
            jo[(p, s)] = v('L3.PRD11.JAM_ORANG_TAHAP', t, p, s)
            for j in J:
                en[(p, s, j)] = v('L2.E3.ENERGI_UNIT', t, p, s, j)
        en[(p, S_KER, 'bahan bakar pengering')] = v('L3.PRD11.BBM_KERING', t, p)
        en[(p, S_GIL, 'listrik')] = v('L3.PRD11.LISTRIK_GILING', t, p)
    harga_bahan = {
        'gabah': v('L3.PRD11.HARGA_GABAH', t) / (1 - v('L3.PRD11.REFRAKSI_GABAH', t)),
        'gandum': v('L3.PRD11.HARGA_GANDUM', t) / (1 - v('L3.PRD11.REFRAKSI_GANDUM', t)),
        'kemasan': v('L3.PRD11.HARGA_KARUNG', t)}
    resep_masuk = {(BERAS, 'gabah'): v('L3.PRD11.RESEP_GABAH', t), (TEPUNG, 'gandum'): v('L3.PRD11.RESEP_GANDUM', t)}
    resep_keluar = {(p, 'kemasan'): (1 + v('L3.PRD11.SAK_RUSAK', t, p)) / v('L3.PRD11.ISI_SAK', t, p) for p in P}
    return dict(hk=hk, hker=hker, infl=infl, upah=upah, rend=rend, koef=koef, jm=jm, jo=jo, en=en,
                harga_bahan=harga_bahan, resep_masuk=resep_masuk, resep_keluar=resep_keluar)

X = {t: masukan_bulan(t) for t in PER}
vol_jual = {t: {p: sum(v('L2.E3.VOL_JUAL', t, p, c) for c in C) for p in P} for t in PER}
def berikut(t):
    i = PER.index(t); return PER[min(i + 1, len(PER) - 1)]

POOL = ['SDM tidak langsung', 'staf pabrik', 'penyusutan pabrik', 'listrik pabrik', 'air dan utilitas',
        'pemeliharaan mesin', 'pemeliharaan bangunan', 'rumah tangga pabrik', 'mutu dan sanitasi', 'asuransi pabrik']
BASIS = ['jo', 'jo', 'jm', 'jm', 'jm', 'jm', 'luas', 'jo', 'vol', 'jm']

# saldo berjalan
stok_jadi = {p: sa[('L2.E3.STOK_JADI_UNIT', p)] for p in P}; saldo_jadi = {p: sa[('L2.E3.SALDO_JADI', p)] for p in P}
wip = {p: sa[('L2.E3.SALDO_WIP', p)] for p in P}
stok_b = {m: sa[('L2.E3.STOK_UNIT', m)] for m in M}; saldo_b = {m: sa[('L2.E3.SALDO_BAHAN', m)] for m in M}
stok_i = {b: sa[('L2.E3.STOK_IKUTAN_UNIT', b)] for b in B}; saldo_i = {b: sa[('L2.E3.SALDO_IKUTAN', b)] for b in B}

def produksi(t, sj_awal):
    x = X[t]; hk = x['hk']
    vp = {}; hapus = {}
    for p in P:
        target = vol_jual[berikut(t)][p] * v('L3.PRD11.HARI_STOK_JADI', t, p) / hk
        hapus[p] = sj_awal[p] * v('L3.PRD11.SUSUT_OPNAME', t, p)
        vp[p] = max(0.0, vol_jual[t][p] + target + hapus[p] - sj_awal[p])
    inp = {}
    for p in P:
        for i, s in enumerate(S):
            inp[(p, s)] = vp[p] / math.prod(x['rend'][(p, q)] for q in S[i:])
    return vp, hapus, inp

def pakai(t, vp, inp):
    x = X[t]
    pk = {}
    for p in P:
        for m in M:
            pk[(p, m)] = inp[(p, S[0])] * x['resep_masuk'].get((p, m), 0) + vp[p] * x['resep_keluar'].get((p, m), 0)
    return pk

hasil = defaultdict(dict)
for t in PER:
    x = X[t]; hk = x['hk']
    vp, hapus, inp = produksi(t, stok_jadi)
    # bulan berikut untuk target bahan/ikutan: hitung produksi bulan berikut dengan stok akhir bulan ini
    stok_akhir_jadi = {p: stok_jadi[p] + vp[p] - vol_jual[t][p] - hapus[p] for p in P}
    if t != PER[-1]:
        vp2, _, inp2 = produksi(berikut(t), stok_akhir_jadi)
    else:
        vp2, inp2 = vp, inp
    xb = X[berikut(t)]
    out = {k: inp[k] * x['rend'][k] for k in inp}
    jam_mesin_s = {s: sum(inp[(p, s)] * x['jm'][(p, s)] for p in P) for s in S}
    jm_p = {p: sum(inp[(p, s)] * x['jm'][(p, s)] for s in S) for p in P}
    jo_s = {s: sum(inp[(p, s)] * x['jo'][(p, s)] for p in P) for s in S}
    jo_p = {p: sum(inp[(p, s)] * x['jo'][(p, s)] for s in S) for p in P}
    jt = {s: x['hker'] * v('L2.E3.SHIFT', t, s) * v('L2.E3.JAM_SHIFT', t, s) * v('L2.E3.LINI', t, s) * (1 - v('L3.PRD11.HENTI_TAHAP', t, s)) for s in S}
    util = {s: jam_mesin_s[s] / jt[s] if jt[s] else 0 for s in S}
    upen = max(util.values())
    jps = {s: x['hker'] * v('L2.E3.JAM_SHIFT', t, s) * v('L2.E3.LINI', t, s) * (1 - v('L3.PRD11.HENTI_TAHAP', t, s)) for s in S}
    shift = {}
    for s in S:
        cad = v('L2.E3.SHIFT_CADANGAN', t, s)
        kurang = max(0, jam_mesin_s[s] - jt[s])
        shift[s] = min(cad, math.ceil(kurang / jps[s] - 1e-12)) if cad and jps[s] else 0
    biaya_shift = {s: shift[s] * v('L2.E3.BIAYA_SHIFT_DASAR', t, s) * x['upah'] for s in S}
    # ikutan
    vol_ik = {b: sum(inp[(p, s)] * x['koef'][(p, b, s)] for p in P for s in S) for b in B}
    vol_ik2 = {b: sum(inp2[(p, s)] * xb['koef'][(p, b, s)] for p in P for s in S) for b in B}
    nrv = {b: v('L3.PRD11.HARGA_IKUTAN_L3', t, b) * (1 - v('L3.PRD11.BIAYA_OLAH_IKUTAN', t, b)) for b in B}
    kredit = {p: sum(inp[(p, s)] * x['koef'][(p, b, s)] * nrv[b] for b in B for s in S) for p in P}
    jual_ik = {}; pdpt_ik = {}; hpp_ik = {}
    for b in B:
        target = vol_ik2[b] * v('L2.E3.DIO_IKUTAN', t, b) / hk
        jual_ik[b] = max(0, stok_i[b] + vol_ik[b] - target)
        pdpt_ik[b] = jual_ik[b] * v('L3.PRD11.HARGA_IKUTAN_L3', t, b)
        rata = (saldo_i[b] + vol_ik[b] * nrv[b]) / (stok_i[b] + vol_ik[b])
        hpp_ik[b] = jual_ik[b] * rata
        stok_i[b] += vol_ik[b] - jual_ik[b]; saldo_i[b] += vol_ik[b] * nrv[b] - hpp_ik[b]
    # bahan
    pk = pakai(t, vp, inp); pk2 = pakai(berikut(t), vp2, inp2)
    pakai_m = {m: sum(pk[(p, m)] for p in P) for m in M}
    pakai_m2 = {m: sum(pk2[(p, m)] for p in P) for m in M}
    hb = x['harga_bahan']; rata_b = {}; beli_rp = {}
    for m in M:
        target = pakai_m2[m] * v('L2.E3.DIO_BAHAN', t, m) / hk
        beli = max(0, pakai_m[m] + target - stok_b[m])
        beli_rp[m] = beli * hb[m]
        rata_b[m] = (saldo_b[m] + beli_rp[m]) / (stok_b[m] + beli)
        stok_b[m] += beli - pakai_m[m]; saldo_b[m] += beli_rp[m] - pakai_m[m] * rata_b[m]
    bahan_p = {p: sum(pk[(p, m)] * rata_b[m] for m in M) for p in P}
    # energi
    hen = {j: v('L3.PRD11.HARGA_ENERGI_L3', t, j) for j in J}
    energi = {p: sum(inp[(p, s)] * x['en'][(p, s, j)] * hen[j] for s in S for j in J) * x['infl'] for p in P}
    # upah variabel
    tj = v('L1.9.TARIF_JAM_HARIAN', t)
    upah_var = (sum(jo_s[s] for s in S if v('L2.E3.BASIS_UPAH', t, s, angka=False) == 'JAM') * tj
                + sum(out[(p, s)] * v('L2.E3.TARIF_BORONG', t, s) for p in P for s in S if v('L2.E3.BASIS_UPAH', t, s, angka=False) == 'BORONG')) * x['upah']
    sdm_l = mv('L1.9.BIAYA_SDM', 'k=LANGSUNG', t)
    upah_p = {p: sdm_l * jo_p[p] / sum(jo_p.values()) for p in P}
    # pool
    tot_jm = sum(jm_p.values())
    pool = [mv('L1.9.BIAYA_SDM', 'k=TIDAK_LANGSUNG', t), mv('L1.9.BIAYA_SDM', 'k=STAF_PABRIK', t),
            mv('L1.11.PENY_TUJUAN', 'u=PABRIK', t) + mv('L1.12.PENY_ROU_TUJUAN', 'u=PABRIK', t),
            v('L2.E3.POOL_LISTRIK_DASAR', t) * x['infl'], v('L2.E3.POOL_AIR_DASAR', t) * x['infl'],
            v('L2.E3.POOL_PEML_MESIN_DASAR', t) * x['infl'], v('L2.E3.POOL_PEML_BANG_DASAR', t) * x['infl'],
            v('L2.E3.POOL_RT_PABRIK_DASAR', t) * x['infl'], v('L2.E3.POOL_MUTU_DASAR', t) * x['infl'],
            v('L2.E3.POOL_ASURANSI_PABRIK_DASAR', t) * x['infl']]
    gerak = {k: v(f'L2.E3.POOL_{k}_TARIF', t) * tot_jm * x['infl'] for k in ['LISTRIK', 'AIR', 'PEML_MESIN']}
    serap = min(1, upen / v('L3.PRD11.KAP_NORMAL_L3', t))
    idle = 0; ovh = {p: 0.0 for p in P}
    for g, nil, bas in zip(POOL, pool, BASIS):
        var = nil * v('L2.E3.POOL_VAR_PCT', t, g); tetap = nil - var
        idle += tetap * (1 - serap)
        drv = {p: {'jo': jo_p[p], 'jm': jm_p[p], 'vol': vp[p], 'luas': v('L2.E3.LUAS_PRODUK', t, p)}[bas] for p in P}
        for p in P:
            ovh[p] += (var + tetap * serap) * drv[p] / sum(drv.values())
    ovh_gerak = {p: sum(gerak.values()) * jm_p[p] / tot_jm for p in P}
    for p in P:
        ovh[p] += ovh_gerak[p]
    biaya_prod = {p: bahan_p[p] + upah_p[p] + energi[p] + ovh[p] - kredit[p] for p in P}
    hpp = {}; afkir = {}; hpp_unit = {}
    for p in P:
        wip_akhir = biaya_prod[p] * v('L2.E3.HARI_WIP', t, p) / hk
        selesai = biaya_prod[p] + wip[p] - wip_akhir
        hpp_unit[p] = (saldo_jadi[p] + selesai) / (stok_jadi[p] + vp[p])
        hpp[p] = vol_jual[t][p] * hpp_unit[p]; afkir[p] = hapus[p] * hpp_unit[p]
        saldo_jadi[p] += selesai - hpp[p] - afkir[p]; wip[p] = wip_akhir
    stok_jadi = stok_akhir_jadi
    # pendapatan neto per p,c
    pn = {}
    for p in P:
        for c in C:
            kotor = v('L2.E3.VOL_JUAL', t, p, c) * v('L2.E3.HARGA', t, p, c)
            disk = kotor * v('L2.E3.DISKON_PCT', t, p, c); kl = kotor * v('L2.E3.KLAIM_PCT', t, p, c)
            ret = (kotor - disk) * v('L2.E3.RETUR_PCT', t, p, c)
            pn[f'p={p}|c={c}'] = kotor - disk - kl - ret
    H = hasil[t]
    for s in S:
        H[('L2.E3.JAM_MESIN', f's={s}')] = jam_mesin_s[s]; H[('L2.E3.JAM_TERSEDIA', f's={s}')] = jt[s]
        H[('L2.E3.SHIFT_AKTIF', f's={s}')] = shift[s]; H[('L2.E3.BIAYA_SHIFT', f's={s}')] = biaya_shift[s]
        for p in P:
            H[('L2.E3.INPUT_STASIUN', f'p={p}|s={s}')] = inp[(p, s)]
    H[('L2.E3.UTIL_PENENTU', '')] = upen; H[('L2.E3.FAKTOR_SERAP', '')] = serap; H[('L2.E3.IDLE', '')] = idle
    H[('L2.E3.UPAH_VARIABEL', '')] = upah_var
    H[('L2.E3.POOL_LISTRIK_GERAK', '')] = gerak['LISTRIK']; H[('L2.E3.POOL_AIR_GERAK', '')] = gerak['AIR']
    H[('L2.E3.POOL_PEML_MESIN_GERAK', '')] = gerak['PEML_MESIN']
    for p in P:
        for k, d in [('VOL_PROD', vp), ('JAM_MESIN_P', jm_p), ('JAM_ORANG_P', jo_p), ('KREDIT_IKUTAN', kredit),
                     ('ENERGI', energi), ('UPAH_PRODUK', upah_p), ('OVH_GERAK', ovh_gerak), ('OVH_PRODUK', ovh),
                     ('BIAYA_PROD', biaya_prod), ('SALDO_WIP', wip), ('HPP_UNIT', hpp_unit), ('HPP', hpp),
                     ('AFKIR', afkir), ('SALDO_JADI', saldo_jadi)]:
            H[('L2.E3.' + k, f'p={p}')] = d[p]
        H[('L3.PRD11.REND_KERING', f'p={p}')] = x['rend'][(p, S_KER)]
        H[('L3.PRD11.REND_KEMAS', f'p={p}')] = x['rend'][(p, S_KEM)]
        H[('L3.PRD11.KEMASAN_KG', f'p={p}')] = x['resep_keluar'][(p, 'kemasan')]
    for b in B:
        for k, d in [('VOL_IKUTAN', vol_ik), ('VOL_JUAL_IKUTAN', jual_ik), ('PDPT_IKUTAN', pdpt_ik), ('HPP_IKUTAN', hpp_ik), ('SALDO_IKUTAN', dict(saldo_i))]:
            H[('L2.E3.' + k, f'b={b}')] = d[b]
    for m in M:
        H[('L2.E3.PAKAI_M', f'm={m}')] = pakai_m[m]; H[('L2.E3.HARGA_BAHAN', f'm={m}')] = hb[m]
        H[('L2.E3.BELI_RP', f'm={m}')] = beli_rp[m]; H[('L2.E3.HARGA_RATA', f'm={m}')] = rata_b[m]
        H[('L2.E3.SALDO_BAHAN', f'm={m}')] = saldo_b[m]
    H[('L3.PRD11.HARGA_BERSIH_GABAH', '')] = hb['gabah']
    for k, val in pn.items():
        H[('L2.E3.PDPT_NETO', k)] = val

beda = 0; n = 0
for t in PER:
    for (i, idx), val in sorted(hasil[t].items()):
        key = (i, idx, t)
        if key not in mesin:
            alt = '|'.join(sorted(idx.split('|')))
            key = (i, alt, t)
        if key not in mesin:
            print('TIDAK ADA DI KELUARAN', i, idx, t); continue
        m_ = float(mesin[key]); n += 1
        if abs(m_ - val) > max(0.5, abs(m_) * 1e-9):
            beda += 1; print('BEDA', t, i, idx, 'tangan', round(val, 4), 'mesin', round(m_, 4))
print('dibandingkan', n, 'sel; beda', beda)
