"""Pemeriksa penulis PRD-14: menghitung pos engine E3 dan lapis khusus dengan cara yang ditulis di KEBIJAKAN (bagian B-E),
dari masukan/, lalu membandingkannya dengan keluaran mesin lama (dibuat penyiap/mandor, bukan dijalankan penulis).
Nilai lapis umum yang dipakai engine (biaya SDM per kelompok, penyusutan PABRIK) diambil dari keluaran itu.
Pemakaian: python3 -I hitung_tangan.py <folder keluaran mesin>"""
import csv, math, sys
from collections import defaultdict
D = '/home/claude/backtest/PRD-14/masukan/'
OUT = sys.argv[1]
PER = ['2027-01', '2027-02', '2027-03']
HK = {'2027-01': 31, '2027-02': 28, '2027-03': 31}
L3 = 'L3.PRD14.'

ang = defaultdict(list)
for r in csv.DictReader(open(D + 'anggota.csv', encoding='utf-8')):
    ang[(r['dimensi'], r['lingkup'])].append(r['anggota'])
P = ang[('p', 'E3')]; C = ang[('c', 'E3')]; S = ang[('s', 'E3')]; M = ang[('m', 'E3')]; B = ang[('b', 'E3')]; J = ang[('j', 'E3')]
KANTONG, CURAH, AAC, MORTAR = P
S_RAW, S_KILN, S_FIN, S_PACK, S_CETAK, S_AUTO, S_MIX = S
M_KAPUR, M_KLINKER, M_GYP, M_ADT, M_PASIR, M_SEMEN, M_KANTONG = M
B_REJ = B[0]
J_BB, J_LIS, J_BOI = J

isi = defaultdict(dict)
for r in csv.DictReader(open(D + 'isian.csv', encoding='utf-8')):
    idx = tuple(sorted(x.split('=', 1)[1] for x in r['indeks'].split('|'))) if r['indeks'] else ()
    isi[r['id']][(idx, r['periode'])] = r['nilai']

def v(i, t, *idx, angka=True):
    k = tuple(sorted(idx)); d = isi.get(i, {})
    x = d.get((k, t), d.get((k, '*')))
    if x is None:
        return 0.0 if angka else ''
    return float(x) if angka else x

sa = {}
for r in csv.DictReader(open(D + 'saldo_awal.csv', encoding='utf-8')):
    sa[(r['id'], r['indeks'].split('=', 1)[1] if r['indeks'] else '')] = float(r['nilai'])

mesin = {}
for r in csv.DictReader(open(OUT + '/hasil.csv', encoding='utf-8')):
    mesin[(r['id'], '|'.join(sorted(r['indeks'].split('|'))) if r['indeks'] else '', r['periode'])] = r['nilai']
def mv(i, idx, t):
    return float(mesin[(i, idx, t)])

def lewat(p, s):
    return v('L2.E3.TIDAK_LEWAT', '*', p, s, angka=False) != 'YA'

def masukan_bulan(t):
    hk = HK[t]; hker = hk - v('L1.1.HARI_LIBUR', t)
    infl = math.prod(1 + v('L1.1.INFLASI', q) for q in PER[:PER.index(t) + 1])
    upah = math.prod(1 + v('L1.1.NAIK_UPAH', q) for q in PER[:PER.index(t) + 1])
    faktor = {p: 1 - v(L3 + 'PORSI_GYPSUM', t, p) - v(L3 + 'PORSI_ADITIF', t, p) for p in P}
    rend = {}
    for p in P:
        r = {}
        r[S_RAW] = 1 - v(L3 + 'LOSS_RAW', t, p)
        dn = faktor[p] * (1 - v(L3 + 'PORSI_KLINKER_BELI', t, p))
        r[S_KILN] = v(L3 + 'REND_KLINKER_FISIK', t, p) / dn if dn else 0
        r[S_FIN] = v(L3 + 'LOSS_FINISH', t, p)
        r[S_PACK] = v(L3 + 'REND_PACK', t, p)
        r[S_CETAK] = 1 - v(L3 + 'REJECT_AAC', t, p) - v(L3 + 'KOEF_REJECT', t, p)
        r[S_AUTO] = v('L2.E3.REND_PCT', t, p, S_AUTO)
        r[S_MIX] = v(L3 + 'LOSS_MORTAR', t, p)
        for s in S:
            rend[(p, s)] = r[s] if lewat(p, s) else 1.0
            rend[('mentah', p, s)] = r[s]
    koef = {(p, S_CETAK): v(L3 + 'KOEF_REJECT', t, p) for p in P}
    jm = {}; jo = {}; en = defaultdict(float)
    nk = v(L3 + 'NILAI_KALOR', t)
    for p in P:
        jm[(p, S_RAW)] = v(L3 + 'JAM_RAW', t, p); jm[(p, S_KILN)] = v(L3 + 'JAM_KILN', t, p)
        jm[(p, S_FIN)] = v(L3 + 'JAM_FINISH', t, p); jm[(p, S_PACK)] = v('L2.E3.JAM_MESIN_UNIT', t, p, S_PACK)
        jm[(p, S_CETAK)] = v(L3 + 'JAM_CETAK', t, p); jm[(p, S_AUTO)] = v(L3 + 'SIKLUS_UNIT', t, p) * v(L3 + 'JAM_SIKLUS', t)
        jm[(p, S_MIX)] = v('L2.E3.JAM_MESIN_UNIT', t, p, S_MIX)
        for s in S:
            jo[(p, s)] = v(L3 + 'JAM_ORANG_TAHAP', t, p, s)
            for j in J:
                en[(p, s, j)] = v('L2.E3.ENERGI_UNIT', t, p, s, j)
        en[(p, S_RAW, J_LIS)] = v(L3 + 'LISTRIK_RAW', t, p)
        en[(p, S_FIN, J_LIS)] = v(L3 + 'LISTRIK_FINISH', t, p)
        en[(p, S_KILN, J_BB)] = (v(L3 + 'PANAS_SPESIFIK', t, p) / nk if nk else 0) * v(L3 + 'REND_KLINKER_FISIK', t, p)
        en[(p, S_AUTO, J_BOI)] = v(L3 + 'BOILER_M3', t, p)
    henti = {s: v('L2.E3.HENTI_PCT', t, s) for s in S}
    henti[S_RAW] = v(L3 + 'HENTI_RAW', t); henti[S_KILN] = v(L3 + 'HENTI_KILN', t); henti[S_FIN] = v(L3 + 'HENTI_FINISH', t)
    hl = {M_KAPUR: v(L3 + 'BIAYA_QUARRY', t), M_KLINKER: v(L3 + 'HARGA_KLINKER_BELI', t), M_GYP: v(L3 + 'HARGA_GYPSUM', t),
          M_ADT: v(L3 + 'HARGA_ADITIF', t), M_PASIR: v(L3 + 'HARGA_PASIR', t), M_SEMEN: v(L3 + 'HARGA_SEMEN_BATA', t),
          M_KANTONG: v(L3 + 'HARGA_KANTONG', t)}
    harga_bahan = {m: hl[m] / (1 - v(L3 + 'REFAKSI_BAHAN', t, m)) for m in M}
    resep_masuk = {}; resep_keluar = {}
    for p in P:
        resep_masuk[(p, M_KAPUR)] = v(L3 + 'RESEP_RAW', t, p)
        resep_masuk[(p, M_SEMEN)] = v(L3 + 'SEMEN_M3', t, p)
        resep_masuk[(p, M_PASIR)] = v(L3 + 'PASIR_M3', t, p)
        resep_keluar[(p, M_GYP)] = v(L3 + 'PORSI_GYPSUM', t, p)
        resep_keluar[(p, M_ADT)] = v(L3 + 'PORSI_ADITIF', t, p)
        resep_keluar[(p, M_KLINKER)] = faktor[p] * v(L3 + 'PORSI_KLINKER_BELI', t, p)
        isi_sak = v(L3 + 'ISI_SAK', t, p)
        resep_keluar[(p, M_KANTONG)] = (1 / isi_sak if isi_sak else 0) * (1 + v(L3 + 'PECAH_PCT', t, p))
    return dict(hk=hk, hker=hker, infl=infl, upah=upah, rend=rend, koef=koef, jm=jm, jo=jo, en=en, henti=henti,
                harga_bahan=harga_bahan, resep_masuk=resep_masuk, resep_keluar=resep_keluar, faktor=faktor)

X = {t: masukan_bulan(t) for t in PER}
vol_jual = {t: {p: sum(v('L2.E3.VOL_JUAL', t, p, c) for c in C) for p in P} for t in PER}
def berikut(t):
    return PER[min(PER.index(t) + 1, len(PER) - 1)]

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
        target = vol_jual[berikut(t)][p] * v(L3 + 'HARI_STOK_JADI', t, p) / hk
        hapus[p] = sj_awal[p] * v(L3 + 'SUSUT_OPNAME', t, p)
        vp[p] = max(0.0, vol_jual[t][p] + target + hapus[p] - sj_awal[p])
    inp = {}; inp_unit = {}
    for p in P:
        for i, s in enumerate(S):
            rantai = vp[p] / math.prod(x['rend'][(p, q)] for q in S[i:])
            inp[(p, s)] = rantai if lewat(p, s) else 0.0
        inp_unit[p] = vp[p] / math.prod(x['rend'][(p, q)] for q in S)
    return vp, hapus, inp, inp_unit

def pakai(t, vp, inp_unit):
    x = X[t]
    return {(p, m): inp_unit[p] * x['resep_masuk'].get((p, m), 0) + vp[p] * x['resep_keluar'].get((p, m), 0) for p in P for m in M}

hasil = defaultdict(dict)
for t in PER:
    x = X[t]; hk = x['hk']
    vp, hapus, inp, inp_unit = produksi(t, stok_jadi)
    stok_akhir_jadi = {p: stok_jadi[p] + vp[p] - vol_jual[t][p] - hapus[p] for p in P}
    if t != PER[-1]:
        vp2, _, inp2, inpu2 = produksi(berikut(t), stok_akhir_jadi)
    else:
        vp2, inp2, inpu2 = vp, inp, inp_unit
    xb = X[berikut(t)]
    out = {k: inp[k] * x['rend'][k] for k in inp}  # kunci (p, s)
    jam_mesin_s = {s: sum(inp[(p, s)] * x['jm'][(p, s)] for p in P) for s in S}
    jm_p = {p: sum(inp[(p, s)] * x['jm'][(p, s)] for s in S) for p in P}
    jo_s = {s: sum(inp[(p, s)] * x['jo'][(p, s)] for p in P) for s in S}
    jo_p = {p: sum(inp[(p, s)] * x['jo'][(p, s)] for s in S) for p in P}
    jps = {s: x['hker'] * v('L2.E3.JAM_SHIFT', t, s) * v('L2.E3.LINI', t, s) * (1 - x['henti'][s]) for s in S}
    jt = {s: v('L2.E3.SHIFT', t, s) * jps[s] for s in S}
    util = {s: jam_mesin_s[s] / jt[s] if jt[s] else 0 for s in S}
    upen = max(util.values())
    shift = {}
    for s in S:
        cad = v('L2.E3.SHIFT_CADANGAN', t, s); kurang = max(0, jam_mesin_s[s] - jt[s])
        shift[s] = min(cad, math.ceil(kurang / jps[s] - 1e-12)) if cad and jps[s] else 0
    biaya_shift = {s: shift[s] * v('L2.E3.BIAYA_SHIFT_DASAR', t, s) * x['upah'] for s in S}
    hc = {s: v('L2.E3.ORANG_PER_LINI', t, s) * v('L2.E3.LINI', t, s) * (v('L2.E3.SHIFT', t, s) + shift[s]) for s in S}
    # ikutan
    vol_ik = {b: sum(inp[(p, S_CETAK)] * x['koef'][(p, S_CETAK)] for p in P) for b in B}
    vol_ik2 = {b: sum(inp2[(p, S_CETAK)] * xb['koef'][(p, S_CETAK)] for p in P) for b in B}
    nrv = {b: v(L3 + 'HARGA_IKUTAN_L3', t, b) * (1 - v(L3 + 'BIAYA_OLAH_IKUTAN', t, b)) for b in B}
    kredit = {p: sum(inp[(p, S_CETAK)] * x['koef'][(p, S_CETAK)] * nrv[b] for b in B) for p in P}
    jual_ik = {}; pdpt_ik = {}; hpp_ik = {}; beban_ik = {}
    for b in B:
        target = vol_ik2[b] * v('L2.E3.DIO_IKUTAN', t, b) / hk
        jual_ik[b] = max(0, stok_i[b] + vol_ik[b] - target)
        pdpt_ik[b] = jual_ik[b] * v(L3 + 'HARGA_IKUTAN_L3', t, b)
        beban_ik[b] = pdpt_ik[b] * v(L3 + 'BIAYA_OLAH_IKUTAN', t, b)
        rata = (saldo_i[b] + vol_ik[b] * nrv[b]) / (stok_i[b] + vol_ik[b])
        hpp_ik[b] = jual_ik[b] * rata
        stok_i[b] += vol_ik[b] - jual_ik[b]; saldo_i[b] += vol_ik[b] * nrv[b] - hpp_ik[b]
    # bahan
    pk = pakai(t, vp, inp_unit); pk2 = pakai(berikut(t), vp2, inpu2)
    pakai_m = {m: sum(pk[(p, m)] for p in P) for m in M}; pakai_m2 = {m: sum(pk2[(p, m)] for p in P) for m in M}
    hb = x['harga_bahan']; rata_b = {}; beli_rp = {}; beli_u = {}
    for m in M:
        target = pakai_m2[m] * v(L3 + 'HARI_STOK_BAHAN', t, m) / hk
        beli = max(0, pakai_m[m] + target - stok_b[m]); beli_u[m] = beli
        beli_rp[m] = beli * hb[m]
        rata_b[m] = (saldo_b[m] + beli_rp[m]) / (stok_b[m] + beli)
        stok_b[m] += beli - pakai_m[m]; saldo_b[m] += beli_rp[m] - pakai_m[m] * rata_b[m]
    biaya_bahan = {(p, m): pk[(p, m)] * rata_b[m] for p in P for m in M}
    bahan_p = {p: sum(biaya_bahan[(p, m)] for m in M) for p in P}
    hen = {J_BB: v(L3 + 'HARGA_BATUBARA', t), J_LIS: v(L3 + 'HARGA_LISTRIK', t), J_BOI: v(L3 + 'HARGA_BBM_BOILER', t)}
    energi = {p: sum(inp[(p, s)] * x['en'][(p, s, j)] * hen[j] for s in S for j in J) * x['infl'] for p in P}
    tj = v('L1.9.TARIF_JAM_HARIAN', t)
    bas = {s: v('L2.E3.BASIS_UPAH', t, s, angka=False) for s in S}
    borong = 0.0
    for s in S:
        if bas[s] != 'BORONG':
            continue
        for p in P:
            tp = v('L2.E3.TARIF_BORONG_PRODUK', t, p, s, angka=False)
            tarif = float(tp) if tp != '' else v('L2.E3.TARIF_BORONG', t, s)
            borong += out[(p, s)] * tarif
    upah_var = (sum(jo_s[s] for s in S if bas[s] == 'JAM') * tj + borong) * x['upah']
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
    serap = min(1, upen / v(L3 + 'KAP_NORMAL_L3', t))
    idle = 0; ovh = {p: 0.0 for p in P}
    for g, nil, bs in zip(POOL, pool, BASIS):
        var = nil * v('L2.E3.POOL_VAR_PCT', t, g); tetap = nil - var
        idle += tetap * (1 - serap)
        drv = {p: {'jo': jo_p[p], 'jm': jm_p[p], 'vol': vp[p], 'luas': v('L2.E3.LUAS_PRODUK', t, p)}[bs] for p in P}
        for p in P:
            ovh[p] += (var + tetap * serap) * drv[p] / sum(drv.values())
    ovh_gerak = {p: sum(gerak.values()) * jm_p[p] / tot_jm for p in P}
    for p in P:
        ovh[p] += ovh_gerak[p]
    biaya_prod = {p: bahan_p[p] + upah_p[p] + energi[p] + ovh[p] - kredit[p] for p in P}
    hpp = {}; afkir = {}; hpp_unit = {}; selesai_p = {}
    for p in P:
        wip_akhir = biaya_prod[p] * v('L2.E3.HARI_WIP', t, p) / hk
        selesai = biaya_prod[p] + wip[p] - wip_akhir; selesai_p[p] = selesai
        hpp_unit[p] = (saldo_jadi[p] + selesai) / (stok_jadi[p] + vp[p])
        hpp[p] = vol_jual[t][p] * hpp_unit[p]; afkir[p] = hapus[p] * hpp_unit[p]
        saldo_jadi[p] += selesai - hpp[p] - afkir[p]; wip[p] = wip_akhir
    stok_jadi = stok_akhir_jadi
    pn = {}; kotor_t = 0; disk_t = 0; kl_t = 0; ret_t = 0
    for p in P:
        for c in C:
            kotor = v('L2.E3.VOL_JUAL', t, p, c) * v('L2.E3.HARGA', t, p, c)
            disk = kotor * v('L2.E3.DISKON_PCT', t, p, c); kl = kotor * v('L2.E3.KLAIM_PCT', t, p, c)
            ret = (kotor - disk) * v('L2.E3.RETUR_PCT', t, p, c)
            pn[f'c={c}|p={p}'] = kotor - disk - kl - ret
            kotor_t += kotor; disk_t += disk; kl_t += kl; ret_t += ret
    H = hasil[t]
    for s in S:
        H[('L2.E3.JAM_MESIN', f's={s}')] = jam_mesin_s[s]; H[('L2.E3.JAM_TERSEDIA', f's={s}')] = jt[s]
        H[('L2.E3.UTILISASI', f's={s}')] = util[s]; H[('L2.E3.JAM_ORANG', f's={s}')] = jo_s[s]
        H[('L2.E3.SHIFT_AKTIF', f's={s}')] = shift[s]; H[('L2.E3.BIAYA_SHIFT', f's={s}')] = biaya_shift[s]
        H[('L2.E3.HC_STASIUN', f's={s}')] = hc[s]
        for p in P:
            H[('L2.E3.INPUT_STASIUN', f'p={p}|s={s}')] = inp[(p, s)]
            H[('L2.E3.OUTPUT_STASIUN', f'p={p}|s={s}')] = out[(p, s)]
            H[('L2.E3.REND_EF', f'p={p}|s={s}')] = x['rend'][(p, s)]
    H[('L2.E3.UTIL_PENENTU', '')] = upen; H[('L2.E3.FAKTOR_SERAP', '')] = serap; H[('L2.E3.IDLE', '')] = idle
    H[('L2.E3.UPAH_VARIABEL', '')] = upah_var
    H[('L2.E3.IF_UPAH_VARIABEL', '')] = upah_var + sum(biaya_shift.values())
    H[('L2.E3.POOL_LISTRIK_GERAK', '')] = gerak['LISTRIK']; H[('L2.E3.POOL_AIR_GERAK', '')] = gerak['AIR']
    H[('L2.E3.POOL_PEML_MESIN_GERAK', '')] = gerak['PEML_MESIN']
    H[('L2.E3.POOL_TUNAI', '')] = sum(pool[3:]) + sum(gerak.values())
    H[('L2.E3.IF_HPP', '')] = sum(hpp.values()) + idle + sum(afkir.values()) + sum(hpp_ik.values())
    H[('L2.E3.IF_HC_BUTUH', '')] = sum(hc.values())
    for p in P:
        for k, d in [('VOL_PROD', vp), ('JAM_MESIN_P', jm_p), ('JAM_ORANG_P', jo_p), ('KREDIT_IKUTAN', kredit),
                     ('ENERGI', energi), ('UPAH_PRODUK', upah_p), ('OVH_GERAK', ovh_gerak), ('OVH_PRODUK', ovh),
                     ('BIAYA_PROD', biaya_prod), ('SALDO_WIP', wip), ('HPP_UNIT', hpp_unit), ('HPP', hpp),
                     ('AFKIR', afkir), ('SALDO_JADI', saldo_jadi), ('BIAYA_SELESAI', selesai_p), ('INPUT_UNIT', inp_unit),
                     ('UNIT_HAPUS', hapus)]:
            H[('L2.E3.' + k, f'p={p}')] = d[p]
        for m in M:
            H[('L2.E3.BIAYA_BAHAN', f'm={m}|p={p}')] = biaya_bahan[(p, m)]
            H[('L2.E3.PAKAI', f'm={m}|p={p}')] = pk[(p, m)]
        H[(L3 + 'FAKTOR_KLINKER', f'p={p}')] = x['faktor'][p]
        H[(L3 + 'KLINKER_BELI_TON', f'p={p}')] = x['resep_keluar'][(p, M_KLINKER)]
        H[(L3 + 'KANTONG_RESEP', f'p={p}')] = x['resep_keluar'][(p, M_KANTONG)]
        H[(L3 + 'BATUBARA_UMPAN', f'p={p}')] = x['en'][(p, S_KILN, J_BB)]
        H[(L3 + 'JAM_AUTOKLAF', f'p={p}')] = x['jm'][(p, S_AUTO)]
        H[(L3 + 'REND_KILN', f'p={p}')] = x['rend'][('mentah', p, S_KILN)]
        H[(L3 + 'REND_CETAK', f'p={p}')] = x['rend'][('mentah', p, S_CETAK)]
    for b in B:
        for k, d in [('VOL_IKUTAN', vol_ik), ('VOL_JUAL_IKUTAN', jual_ik), ('PDPT_IKUTAN', pdpt_ik), ('HPP_IKUTAN', hpp_ik),
                     ('SALDO_IKUTAN', dict(saldo_i)), ('BEBAN_JUAL_IKUTAN', beban_ik)]:
            H[('L2.E3.' + k, f'b={b}')] = d[b]
    for m in M:
        H[('L2.E3.PAKAI_M', f'm={m}')] = pakai_m[m]; H[('L2.E3.HARGA_BAHAN', f'm={m}')] = hb[m]
        H[('L2.E3.BELI_UNIT', f'm={m}')] = beli_u[m]
        H[('L2.E3.BELI_RP', f'm={m}')] = beli_rp[m]; H[('L2.E3.HARGA_RATA', f'm={m}')] = rata_b[m]
        H[('L2.E3.SALDO_BAHAN', f'm={m}')] = saldo_b[m]
    for k, val in pn.items():
        H[('L2.E3.PDPT_NETO', k)] = val
    for nm, val in zip(['OVH_LISTRIK', 'OVH_AIR', 'OVH_PEML_MESIN', 'OVH_PEML_BANG', 'OVH_RT_PABRIK', 'OVH_MUTU', 'OVH_ASURANSI_PABRIK'],
                       [pool[3] + gerak['LISTRIK'], pool[4] + gerak['AIR'], pool[5] + gerak['PEML_MESIN']] + pool[6:]):
        H[('_' + nm, '')] = val
    H[('_KOTOR', '')] = kotor_t; H[('_DISKON', '')] = disk_t; H[('_KLAIM', '')] = kl_t; H[('_RETUR', '')] = ret_t

beda = 0; n = 0
for t in PER:
    for (i, idx), val in sorted(hasil[t].items()):
        if i.startswith('_'):
            continue
        key = (i, '|'.join(sorted(idx.split('|'))) if idx else '', t)
        if key not in mesin:
            print('TIDAK ADA DI KELUARAN', i, idx, t); continue
        m_ = float(mesin[key]); n += 1
        if abs(m_ - val) > max(0.5, abs(m_) * 1e-9):
            beda += 1; print('BEDA', t, i, idx, 'tangan', round(val, 4), 'mesin', round(m_, 4))
print('dibandingkan', n, 'sel; beda', beda)

# akun TB laba rugi engine (kumulatif)
tb = {}
for r in csv.DictReader(open(OUT + '/tb_akhir.csv', encoding='utf-8')):
    tb[(r['akun'], r['periode'])] = float(r['nilai'])
kum = defaultdict(float); bt = 0
for t in PER:
    H = hasil[t]
    arus = {'PENJUALAN': -H[('_KOTOR', '')], 'POTONGAN': H[('_DISKON', '')], 'KLAIM': H[('_KLAIM', '')], 'RETUR': H[('_RETUR', '')],
            'PDPT_SAMPINGAN': -sum(H[('L2.E3.PDPT_IKUTAN', f'b={b}')] for b in B),
            'HPP': sum(H[('L2.E3.HPP', f'p={p}')] for p in P), 'AFKIR': sum(H[('L2.E3.AFKIR', f'p={p}')] for p in P),
            'IDLE': H[('L2.E3.IDLE', '')], 'HPP_IKUTAN': sum(H[('L2.E3.HPP_IKUTAN', f'b={b}')] for b in B),
            'ENERGI': sum(H[('L2.E3.ENERGI', f'p={p}')] for p in P),
            'UPAH_HARIAN': H[('L2.E3.IF_UPAH_VARIABEL', '')],
            **{nm: H[('_' + nm, '')] for nm in ['OVH_LISTRIK', 'OVH_AIR', 'OVH_PEML_MESIN', 'OVH_PEML_BANG', 'OVH_RT_PABRIK', 'OVH_MUTU', 'OVH_ASURANSI_PABRIK']},
            'JUAL_KHUSUS': sum(H[('L2.E3.BEBAN_JUAL_IKUTAN', f'b={b}')] for b in B)}
    for a, val in arus.items():
        kum[a] += val
        if (a, t) in tb:
            bt += 1
            if abs(tb[(a, t)] - kum[a]) > 1:
                print('TB BEDA', a, t, kum[a], tb[(a, t)])
        else:
            print('TB tidak ada', a, t)
print('akun TB dibandingkan', bt)
