"""Pemeriksa penulis PRD-19: menghitung pos engine E3 dan pos rinci lapis khusus dengan cara yang ditulis di
KEBIJAKAN (bagian B-E), dari masukan/, lalu membandingkannya dengan keluaran mesin lama (dibuat penyiap,
bukan dijalankan penulis). Nilai lapis umum yang dipakai engine (biaya SDM per kelompok, penyusutan PABRIK)
diambil dari keluaran itu. TIDAK boleh dipakai penyusun kunci (memakai keluaran mesin).
Pemakaian: python3 -I hitung_tangan.py <folder keluaran mesin>"""
import csv, math, sys
from collections import defaultdict
D = '/home/claude/backtest/PRD-19/masukan/'
OUT = sys.argv[1]
PER = ['2027-01', '2027-02', '2027-03']
HK = {'2027-01': 31, '2027-02': 28, '2027-03': 31}

ang = defaultdict(list)
for r in csv.DictReader(open(D + 'anggota.csv', encoding='utf-8')):
    ang[(r['dimensi'], r['lingkup'])].append(r['anggota'])
P = ang[('p', 'E3')]; C = ang[('c', 'E3')]; S = ang[('s', 'E3')]; M = ang[('m', 'E3')]; B = ang[('b', 'E3')]; J = ang[('j', 'E3')]
KERTAS, KARTON = P
S_PULP, S_MESIN, S_REW, S_CONV = S
AFAL = B[0]

isi = defaultdict(dict)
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

def lewat(p, s):
    return v('L2.E3.TIDAK_LEWAT', '*', p, s, angka=False).upper() != 'YA'

def masukan_bulan(t):
    hk = HK[t]; hker = hk - v('L1.1.HARI_LIBUR', t)
    infl = math.prod(1 + v('L1.1.INFLASI', q) for q in PER[:PER.index(t) + 1])
    upah = math.prod(1 + v('L1.1.NAIK_UPAH', q) for q in PER[:PER.index(t) + 1])
    rend = {}; koef = defaultdict(float); jm = {}; jo = {}; en = defaultdict(float)
    ton_jam = {}
    for p in P:
        rend[(p, S_PULP)] = (1 - v('L3.PRD19.KADAR_AIR', t, p)) * (1 - v('L3.PRD19.SAMPAH_PCT', t, p))
        rend[(p, S_MESIN)] = v('L3.PRD19.REND_MESIN', t, p)
        rend[(p, S_REW)] = v('L3.PRD19.REND_REWIND', t, p)
        rend[(p, S_CONV)] = v('L3.PRD19.REND_CONV', t, p)
        for s in S:  # tahap tidak dilalui atau rendemen kosong: 1
            if not lewat(p, s) or rend[(p, s)] == 0 and s != S_PULP:
                rend[(p, s)] = 1.0
        koef[(p, AFAL, S_REW)] = v('L3.PRD19.TRIM_REWIND', t, p)
        koef[(p, AFAL, S_CONV)] = v('L3.PRD19.TRIM_CONV', t, p)
        ton_jam[p] = v('L3.PRD19.KECEPATAN', t, p) * v('L3.PRD19.LEBAR', t, p) * v('L3.PRD19.GSM', t, p) * v('L3.PRD19.FAKTOR_KAP', t, p)
        jm[(p, S_PULP)] = v('L3.PRD19.JAM_PULP', t, p)
        jm[(p, S_MESIN)] = 1 / ton_jam[p] if ton_jam[p] else 0
        jm[(p, S_REW)] = v('L3.PRD19.JAM_REWIND', t, p)
        jm[(p, S_CONV)] = v('L3.PRD19.JAM_CONV', t, p)
        for s in S:
            jo[(p, s)] = v('L3.PRD19.JAM_ORANG_TAHAP', t, p, s)
        en[(p, S_PULP, 'listrik')] = v('L3.PRD19.LISTRIK_PULP', t, p)
        en[(p, S_MESIN, 'listrik')] = v('L3.PRD19.LISTRIK_MESIN', t, p)
        en[(p, S_REW, 'listrik')] = v('L3.PRD19.LISTRIK_REWIND', t, p)
        en[(p, S_CONV, 'listrik')] = v('L3.PRD19.LISTRIK_CONV', t, p)
    potongan = v('L3.PRD19.POTONGAN_LOT', t, 'kertas bekas OCC')
    harga_bahan = {
        'kertas bekas OCC': v('L3.PRD19.HARGA_OCC', t) / (1 - potongan),
        'pulp beli': v('L3.PRD19.HARGA_PULP', t), 'pati dan bahan kimia': v('L3.PRD19.HARGA_KIMIA', t),
        'bahan bakar boiler': v('L3.PRD19.HARGA_BBM', t), 'kertas roll untuk converting': v('L3.PRD19.HARGA_ROLL', t),
        'lem tinta dan kemasan': v('L3.PRD19.HARGA_LEM', t)}
    pemb_uap = v('L3.PRD19.RASIO_UAP', t) * (1 - v('L3.PRD19.SUSUT_UAP', t))
    resep_masuk = {}; resep_keluar = {}; kgpcs = {}
    for p in P:
        kgpcs[p] = v('L3.PRD19.M2_PCS', t, p) * v('L3.PRD19.GSM_LAPIS', t, p) * v('L3.PRD19.TAKE_UP', t, p) / 1000
        kgu = v('L3.PRD19.KG_PER_UNIT', t)
        resep_masuk[(p, 'kertas bekas OCC')] = v('L3.PRD19.RESEP_OCC', t, p)
        resep_masuk[(p, 'kertas roll untuk converting')] = kgpcs[p] * v('L3.PRD19.PCS_PER_UNIT', t, p) / kgu if kgu else 0
        resep_keluar[(p, 'pulp beli')] = v('L3.PRD19.PULP_TON', t, p)
        resep_keluar[(p, 'pati dan bahan kimia')] = v('L3.PRD19.KIMIA_TON', t, p)
        resep_keluar[(p, 'bahan bakar boiler')] = v('L3.PRD19.UAP_TON', t, p) / pemb_uap if pemb_uap else 0
        resep_keluar[(p, 'lem tinta dan kemasan')] = v('L3.PRD19.LEM_TON', t, p)
    harga = {}
    for p in P:
        for c in C:
            harga[(p, c)] = v('L3.PRD19.HARGA_DASAR', t, p, c) * (1 - (1 - v('L3.PRD19.PORSI_GRADE_A', t, p)) * v('L3.PRD19.DISKON_GRADE_B', t, p))
    henti = {S_PULP: v('L3.PRD19.HENTI_PULP', t), S_MESIN: v('L3.PRD19.HENTI_MESIN', t),
             S_REW: v('L3.PRD19.HENTI_REWIND', t), S_CONV: v('L3.PRD19.HENTI_CONV', t)}
    return dict(hk=hk, hker=hker, infl=infl, upah=upah, rend=rend, koef=koef, jm=jm, jo=jo, en=en, ton_jam=ton_jam,
                harga_bahan=harga_bahan, resep_masuk=resep_masuk, resep_keluar=resep_keluar, harga=harga, henti=henti,
                rework={p: v('L3.PRD19.BROKE_PCT', t, p) for p in P}, pemb_uap=pemb_uap)

X = {t: masukan_bulan(t) for t in PER}
vol_jual = {t: {p: sum(v('L2.E3.VOL_JUAL', t, p, c) for c in C) for p in P} for t in PER}
def berikut(t):
    i = PER.index(t); return PER[min(i + 1, len(PER) - 1)]

POOL = ['SDM tidak langsung', 'staf pabrik', 'penyusutan pabrik', 'listrik pabrik', 'air dan utilitas',
        'pemeliharaan mesin', 'pemeliharaan bangunan', 'rumah tangga pabrik', 'mutu dan sanitasi', 'asuransi pabrik']
BASIS = ['jo', 'jo', 'jm', 'jm', 'jm', 'jm', 'luas', 'jo', 'vol', 'jm']

stok_jadi = {p: sa[('L2.E3.STOK_JADI_UNIT', p)] for p in P}; saldo_jadi = {p: sa[('L2.E3.SALDO_JADI', p)] for p in P}
wip = {p: sa[('L2.E3.SALDO_WIP', p)] for p in P}
stok_b = {m: sa[('L2.E3.STOK_UNIT', m)] for m in M}; saldo_b = {m: sa[('L2.E3.SALDO_BAHAN', m)] for m in M}
stok_i = {b: sa[('L2.E3.STOK_IKUTAN_UNIT', b)] for b in B}; saldo_i = {b: sa[('L2.E3.SALDO_IKUTAN', b)] for b in B}

def produksi(t, sj_awal):
    x = X[t]; hk = x['hk']; vp = {}; hapus = {}
    for p in P:
        target = vol_jual[berikut(t)][p] * v('L3.PRD19.HARI_STOK_JADI', t, p) / hk
        hapus[p] = sj_awal[p] * v('L3.PRD19.SUSUT_OPNAME', t, p)
        vp[p] = max(0.0, vol_jual[t][p] + target + hapus[p] - sj_awal[p])
    rantai = {}; inp = {}
    for p in P:
        for i, s in enumerate(S):
            rantai[(p, s)] = vp[p] / math.prod(x['rend'][(p, q)] for q in S[i:])
            inp[(p, s)] = rantai[(p, s)] if lewat(p, s) else 0.0
    input_unit = {p: rantai[(p, S[0])] for p in P}
    return vp, hapus, inp, input_unit

def pakai(t, vp, input_unit):
    x = X[t]
    return {(p, m): input_unit[p] * x['resep_masuk'].get((p, m), 0) * (1 - x['rework'][p]) + vp[p] * x['resep_keluar'].get((p, m), 0)
            for p in P for m in M}

hasil = defaultdict(dict)
for t in PER:
    x = X[t]; hk = x['hk']
    vp, hapus, inp, iu = produksi(t, stok_jadi)
    stok_akhir_jadi = {p: stok_jadi[p] + vp[p] - vol_jual[t][p] - hapus[p] for p in P}
    if t != PER[-1]:
        vp2, _, inp2, iu2 = produksi(berikut(t), stok_akhir_jadi)
    else:
        vp2, inp2, iu2 = vp, inp, iu
    xb = X[berikut(t)]
    jam_mesin_s = {s: sum(inp[(p, s)] * x['jm'][(p, s)] for p in P) for s in S}
    jm_p = {p: sum(inp[(p, s)] * x['jm'][(p, s)] for s in S) for p in P}
    jo_s = {s: sum(inp[(p, s)] * x['jo'][(p, s)] for p in P) for s in S}
    jo_p = {p: sum(inp[(p, s)] * x['jo'][(p, s)] for s in S) for p in P}
    jt = {s: x['hker'] * v('L2.E3.SHIFT', t, s) * v('L2.E3.JAM_SHIFT', t, s) * v('L2.E3.LINI', t, s) * (1 - x['henti'][s]) for s in S}
    util = {s: jam_mesin_s[s] / jt[s] if jt[s] else 0 for s in S}
    upen = max(util.values())
    jps = {s: x['hker'] * v('L2.E3.JAM_SHIFT', t, s) * v('L2.E3.LINI', t, s) * (1 - x['henti'][s]) for s in S}
    shift = {}
    for s in S:
        cad = v('L2.E3.SHIFT_CADANGAN', t, s); kurang = max(0, jam_mesin_s[s] - jt[s])
        shift[s] = min(cad, math.ceil(kurang / jps[s] - 1e-12)) if cad and jps[s] else 0
    biaya_shift = {s: shift[s] * v('L2.E3.BIAYA_SHIFT_DASAR', t, s) * x['upah'] for s in S}
    vol_ik = {b: sum(inp[(p, s)] * x['koef'][(p, b, s)] for p in P for s in S) for b in B}
    vol_ik2 = {b: sum(inp2[(p, s)] * xb['koef'][(p, b, s)] for p in P for s in S) for b in B}
    nrv = {b: v('L3.PRD19.HARGA_IKUTAN_L3', t, b) * (1 - v('L3.PRD19.BIAYA_OLAH_IKUTAN', t, b)) for b in B}
    kredit = {p: sum(inp[(p, s)] * x['koef'][(p, b, s)] * nrv[b] for b in B for s in S) for p in P}
    jual_ik = {}; pdpt_ik = {}; hpp_ik = {}
    for b in B:
        target = vol_ik2[b] * v('L2.E3.DIO_IKUTAN', t, b) / hk
        jual_ik[b] = max(0, stok_i[b] + vol_ik[b] - target)
        pdpt_ik[b] = jual_ik[b] * v('L3.PRD19.HARGA_IKUTAN_L3', t, b)
        rata = (saldo_i[b] + vol_ik[b] * nrv[b]) / (stok_i[b] + vol_ik[b])
        hpp_ik[b] = jual_ik[b] * rata
        stok_i[b] += vol_ik[b] - jual_ik[b]; saldo_i[b] += vol_ik[b] * nrv[b] - hpp_ik[b]
    pk = pakai(t, vp, iu); pk2 = pakai(berikut(t), vp2, iu2)
    pakai_m = {m: sum(pk[(p, m)] for p in P) for m in M}
    pakai_m2 = {m: sum(pk2[(p, m)] for p in P) for m in M}
    hb = x['harga_bahan']; rata_b = {}; beli_rp = {}
    for m in M:
        target = pakai_m2[m] * v('L3.PRD19.HARI_STOK_BAHAN', t, m) / hk
        beli = max(0, pakai_m[m] + target - stok_b[m])
        beli_rp[m] = beli * hb[m]
        rata_b[m] = (saldo_b[m] + beli_rp[m]) / (stok_b[m] + beli)
        stok_b[m] += beli - pakai_m[m]; saldo_b[m] += beli_rp[m] - pakai_m[m] * rata_b[m]
    bahan_p = {p: sum(pk[(p, m)] * rata_b[m] for m in M) for p in P}
    hen = {'listrik': v('L3.PRD19.HARGA_LISTRIK', t)}
    energi = {p: sum(inp[(p, s)] * x['en'][(p, s, j)] * hen[j] for s in S for j in J) * x['infl'] for p in P}
    tj = v('L1.9.TARIF_JAM_HARIAN', t)
    upah_var = sum(jo_s[s] for s in S if v('L2.E3.BASIS_UPAH', t, s, angka=False) == 'JAM') * tj * x['upah']
    sdm_l = mv('L1.9.BIAYA_SDM', 'k=LANGSUNG', t)
    upah_p = {p: sdm_l * jo_p[p] / sum(jo_p.values()) for p in P}
    tot_jm = sum(jm_p.values())
    pool = [mv('L1.9.BIAYA_SDM', 'k=TIDAK_LANGSUNG', t), mv('L1.9.BIAYA_SDM', 'k=STAF_PABRIK', t),
            mv('L1.11.PENY_TUJUAN', 'u=PABRIK', t) + mv('L1.12.PENY_ROU_TUJUAN', 'u=PABRIK', t),
            v('L2.E3.POOL_LISTRIK_DASAR', t) * x['infl'], v('L2.E3.POOL_AIR_DASAR', t) * x['infl'],
            v('L2.E3.POOL_PEML_MESIN_DASAR', t) * x['infl'], v('L2.E3.POOL_PEML_BANG_DASAR', t) * x['infl'],
            v('L2.E3.POOL_RT_PABRIK_DASAR', t) * x['infl'], v('L2.E3.POOL_MUTU_DASAR', t) * x['infl'],
            v('L2.E3.POOL_ASURANSI_PABRIK_DASAR', t) * x['infl']]
    gerak = {k: v(f'L2.E3.POOL_{k}_TARIF', t) * tot_jm * x['infl'] for k in ['LISTRIK', 'AIR', 'PEML_MESIN']}
    serap = min(1, upen / v('L3.PRD19.KAP_NORMAL_L3', t))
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
    pn = {}
    for p in P:
        for c in C:
            kotor = v('L2.E3.VOL_JUAL', t, p, c) * x['harga'][(p, c)]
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
                     ('AFKIR', afkir), ('SALDO_JADI', saldo_jadi), ('INPUT_UNIT', iu)]:
            H[('L2.E3.' + k, f'p={p}')] = d[p]
        H[('L3.PRD19.REND_STOCK', f'p={p}')] = (1 - v('L3.PRD19.KADAR_AIR', t, p)) * (1 - v('L3.PRD19.SAMPAH_PCT', t, p))
        H[('L3.PRD19.JAM_MESIN_KERTAS', f'p={p}')] = x['jm'][(p, S_MESIN)]
        H[('L3.PRD19.BBM_TON', f'p={p}')] = x['resep_keluar'][(p, 'bahan bakar boiler')]
        H[('L3.PRD19.RESEP_KERTAS', f'p={p}')] = x['resep_masuk'][(p, 'kertas roll untuk converting')]
        H[('L3.PRD19.REND_KUM', f'p={p}')] = vp[p] / iu[p] if iu[p] else 0
        for c in C:
            H[('L3.PRD19.HARGA_DAFTAR', f'p={p}|c={c}')] = x['harga'][(p, c)]
    for b in B:
        for k, d in [('VOL_IKUTAN', vol_ik), ('VOL_JUAL_IKUTAN', jual_ik), ('PDPT_IKUTAN', pdpt_ik), ('HPP_IKUTAN', hpp_ik), ('SALDO_IKUTAN', dict(saldo_i))]:
            H[('L2.E3.' + k, f'b={b}')] = d[b]
    for m in M:
        H[('L2.E3.PAKAI_M', f'm={m}')] = pakai_m[m]; H[('L2.E3.HARGA_BAHAN', f'm={m}')] = hb[m]
        H[('L2.E3.BELI_RP', f'm={m}')] = beli_rp[m]; H[('L2.E3.HARGA_RATA', f'm={m}')] = rata_b[m]
        H[('L2.E3.SALDO_BAHAN', f'm={m}')] = saldo_b[m]
    H[('L3.PRD19.HARGA_UAP', '')] = hb['bahan bakar boiler'] / x['pemb_uap']
    for k, val in pn.items():
        H[('L2.E3.PDPT_NETO', k)] = val

beda = 0; n = 0
for t in PER:
    for (i, idx), val in sorted(hasil[t].items()):
        key = (i, idx, t)
        if key not in mesin:
            key = (i, '|'.join(sorted(idx.split('|'))), t)
        if key not in mesin:
            print('TIDAK ADA DI KELUARAN', i, idx, t); continue
        m_ = float(mesin[key] or 0); n += 1
        if abs(m_ - val) > max(1e-6, abs(m_) * 1e-9):
            beda += 1; print('BEDA', t, i, idx, 'tangan', round(val, 4), 'mesin', round(m_, 4))
print('dibandingkan', n, 'sel; beda', beda)
