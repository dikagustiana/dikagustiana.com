"""Pemeriksa penulis PRD-65: menghitung pos engine E3 dan lapis khusus dengan cara yang ditulis di KEBIJAKAN
(bagian B-E), dari masukan/, lalu membandingkannya dengan keluaran mesin lama (dibuat penyiap, bukan dijalankan penulis).
Nilai lapis umum yang dipakai engine (biaya SDM per kelompok, penyusutan PABRIK) diambil dari keluaran itu.
Pemakaian: python3 -I hitung_tangan.py <folder keluaran mesin>"""
import csv, math, sys
from collections import defaultdict
D = '/home/claude/backtest/PRD-65/masukan/'
OUT = sys.argv[1]
PER = ['2027-01', '2027-02', '2027-03']
HK = {'2027-01': 31, '2027-02': 28, '2027-03': 31}

ang = defaultdict(list)
for r in csv.DictReader(open(D + 'anggota.csv', encoding='utf-8')):
    ang[(r['dimensi'], r['lingkup'])].append(r['anggota'])
P = ang[('p', 'E3')]; C = ang[('c', 'E3')]; S = ang[('s', 'E3')]; M = ang[('m', 'E3')]
B = ang[('b', 'E3')]; J = ang[('j', 'E3')]; Q = ang[('q', 'E3')]
BIR, ANGGUR, SPIRIT = P
S_FER, S_MAT, S_BOT = S
MOL, MALT, BUAH, RAGI, TUTUP = M
AMPAS, CO2 = B
UAP, LIS = J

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
    mesin[(r['id'], r['indeks'], r['periode'])] = r['nilai']
def mv(i, idx, t):
    return float(mesin[(i, idx, t)])

def idx_kum(nama, t):
    f = 1.0
    for q in PER[:PER.index(t) + 1]:
        f *= 1 + v(nama, q)
    return f

def berikut(t):
    i = PER.index(t); return PER[min(i + 1, len(PER) - 1)]

L3 = 'L3.PRD65.'
def rend(t):
    r = {}
    for p in P:
        r[(p, S_FER)] = v(L3 + 'REND_FERMENTASI', t, p)
        r[(p, S_MAT)] = 1 - v(L3 + 'SUSUT_PENGUAPAN', t, p)
        r[(p, S_BOT)] = v(L3 + 'YIELD_BOTOL', t, p)
    return r

def resep(t):
    rm = {}; rk = {}
    for p in P:
        isi_l = v(L3 + 'ISI_LITER', t, p); y = v(L3 + 'YIELD_ALKOHOL', t, p)
        km = v(L3 + 'KOMPOSISI_MOLASE', t, p); kt = v(L3 + 'KOMPOSISI_MALT', t, p)
        rm[(p, MOL)] = isi_l * km / y if y else 0
        rm[(p, MALT)] = isi_l * kt / y if y else 0
        rm[(p, BUAH)] = isi_l * (1 - km - kt) / y if y else 0
        rm[(p, RAGI)] = v(L3 + 'RAGI_BOTOL', t, p)
        rm[(p, TUTUP)] = 0
        for m in M:
            rk[(p, m)] = 0
        rk[(p, TUTUP)] = v(L3 + 'TUTUP_LABEL', t, p)
    return rm, rk

vol_jual = {t: {p: sum(v(L3 + 'VOL_BOTOL', t, p, c) for c in C) for p in P} for t in PER}

def produksi(t, sj_awal):
    hk = HK[t]; r = rend(t)
    vp = {}; hapus = {}
    for p in P:
        target = vol_jual[berikut(t)][p] * v(L3 + 'HARI_JADI', t, p) / hk
        hapus[p] = sj_awal[p] * v(L3 + 'AFKIR_PCT', t, p)
        vp[p] = max(0.0, vol_jual[t][p] + target + hapus[p] - sj_awal[p])
    inp = {}
    for p in P:
        for i, s in enumerate(S):
            inp[(p, s)] = vp[p] / math.prod(r[(p, q)] for q in S[i:])
    return vp, hapus, inp

def pakai(t, vp, inp):
    rm, rk = resep(t)
    pk = {}
    for p in P:
        for m in M:
            pk[(p, m)] = (inp[(p, S[0])] * rm[(p, m)] + vp[p] * rk[(p, m)]) * (1 + v(L3 + 'SELISIH_BAHAN', t, m))
    return pk

def pita_pakai(t, vp):
    return {p: vp[p] * (1 + v(L3 + 'PITA_RUSAK', t, p)) * (1 - v(L3 + 'PORSI_LUNAS_KELUAR', t, p)) for p in P}

POOL = ['SDM tidak langsung', 'staf pabrik', 'penyusutan pabrik', 'listrik pabrik', 'air dan utilitas',
        'pemeliharaan mesin', 'pemeliharaan bangunan', 'rumah tangga pabrik', 'mutu dan sanitasi', 'asuransi pabrik']
BASIS = ['jo', 'jo', 'jm', 'jm', 'jm', 'jm', 'luas', 'jo', 'vol', 'jm']

stok_jadi = {p: sa[('L2.E3.STOK_JADI_UNIT', p)] for p in P}; saldo_jadi = {p: sa[('L2.E3.SALDO_JADI', p)] for p in P}
wip = {p: sa[('L2.E3.SALDO_WIP', p)] for p in P}
stok_b = {m: sa[('L2.E3.STOK_UNIT', m)] for m in M}; saldo_b = {m: sa[('L2.E3.SALDO_BAHAN', m)] for m in M}
stok_i = {b: sa[('L2.E3.STOK_IKUTAN_UNIT', b)] for b in B}; saldo_i = {b: sa[('L2.E3.SALDO_IKUTAN', b)] for b in B}
pita_stok = {p: sa[('L2.E3.PITA_STOK_UNIT', p)] for p in P}; pita_saldo = {p: sa[('L2.E3.PITA_SALDO', p)] for p in P}
cukai_jadi = {p: sa[('L2.E3.CUKAI_JADI_SALDO', p)] for p in P}; cad = {p: sa[('L2.E3.CAD_NRV', p)] for p in P}
kem_pasar = {q: sa[('L2.E3.KEM_PASAR', q)] for q in Q}; kem_milik = {q: sa[('L2.E3.KEM_MILIK', q)] for q in Q}
kem_saldo = {q: sa[('L2.E3.SALDO_KEMASAN', q)] for q in Q}; jaminan = {q: sa[('L2.E3.SALDO_JAMINAN', q)] for q in Q}

hasil = defaultdict(dict)
for t in PER:
    hk = HK[t]; hker = hk - v('L1.1.HARI_LIBUR', t)
    infl = idx_kum('L1.1.INFLASI', t); iupah = idx_kum('L1.1.NAIK_UPAH', t)
    r = rend(t)
    vp, hapus, inp = produksi(t, stok_jadi)
    stok_akhir_jadi = {p: stok_jadi[p] + vp[p] - vol_jual[t][p] - hapus[p] for p in P}
    if t != PER[-1]:
        vp2, _, inp2 = produksi(berikut(t), stok_akhir_jadi)
    else:
        vp2, inp2 = vp, inp
    tb = berikut(t)
    out = {k: inp[k] * r[k] for k in inp}
    jm = {(p, s): v(L3 + 'JAM_MESIN_BOTOL', t, p, s) for p in P for s in S}
    jo = {(p, s): v(L3 + 'JAM_ORANG_BOTOL', t, p, s) for p in P for s in S}
    jam_mesin_s = {s: sum(inp[(p, s)] * jm[(p, s)] for p in P) for s in S}
    jm_p = {p: sum(inp[(p, s)] * jm[(p, s)] for s in S) for p in P}
    jo_s = {s: sum(inp[(p, s)] * jo[(p, s)] for p in P) for s in S}
    jo_p = {p: sum(inp[(p, s)] * jo[(p, s)] for s in S) for p in P}
    jt = {s: hker * v(L3 + 'SHIFT_ST', t, s) * v(L3 + 'JAM_SHIFT_ST', t, s) * v(L3 + 'LINI_ST', t, s) * (1 - v(L3 + 'HENTI_ST', t, s)) for s in S}
    util = {s: jam_mesin_s[s] / jt[s] if jt[s] else 0 for s in S}
    upen = max(util.values())
    # produk ikutan
    koef = {(p, AMPAS): v(L3 + 'KOEF_AMPAS', t, p) for p in P}
    koef.update({(p, CO2): v(L3 + 'KOEF_CO2', t, p) for p in P})
    harga_ik = {AMPAS: v(L3 + 'HARGA_AMPAS', t), CO2: v(L3 + 'HARGA_CO2', t)}
    vol_ik = {b: sum(inp[(p, S_FER)] * koef[(p, b)] for p in P) for b in B}
    vol_ik2 = {b: sum(inp2[(p, S_FER)] * v(L3 + ('KOEF_AMPAS' if b == AMPAS else 'KOEF_CO2'), tb, p) for p in P) for b in B}
    nrv_ik = {b: harga_ik[b] * (1 - v('L2.E3.BIAYA_IKUTAN_PCT', t, b)) for b in B}
    kredit = {p: sum(inp[(p, S_FER)] * koef[(p, b)] * nrv_ik[b] for b in B) for p in P}
    jual_ik = {}; pdpt_ik = {}; hpp_ik = {}
    for b in B:
        target = vol_ik2[b] * v('L2.E3.DIO_IKUTAN', t, b) / hk
        jual_ik[b] = max(0, stok_i[b] + vol_ik[b] - target)
        pdpt_ik[b] = jual_ik[b] * harga_ik[b]
        rata = (saldo_i[b] + vol_ik[b] * nrv_ik[b]) / (stok_i[b] + vol_ik[b])
        hpp_ik[b] = jual_ik[b] * rata
        stok_i[b] += vol_ik[b] - jual_ik[b]; saldo_i[b] += vol_ik[b] * nrv_ik[b] - hpp_ik[b]
    # bahan
    pk = pakai(t, vp, inp); pk2 = pakai(tb, vp2, inp2)
    pakai_m = {m: sum(pk[(p, m)] for p in P) for m in M}
    pakai_m2 = {m: sum(pk2[(p, m)] for p in P) for m in M}
    kurs = v('L1.1.KURS', t)
    hb = {m: (v(L3 + 'HARGA_BAHAN_LOKAL', t, m) + v(L3 + 'HARGA_IMPOR', t, m) * kurs) / (1 - v(L3 + 'BEA_ANGKUT', t, m)) for m in M}
    rata_b = {}; beli_rp = {}; beli_u = {}
    for m in M:
        target = pakai_m2[m] * v(L3 + 'HARI_STOK_BAHAN', t, m) / hk
        beli = max(0, pakai_m[m] + target - stok_b[m]); beli_u[m] = beli
        beli_rp[m] = beli * hb[m]
        rata_b[m] = (saldo_b[m] + beli_rp[m]) / (stok_b[m] + beli)
        stok_b[m] += beli - pakai_m[m]; saldo_b[m] += beli_rp[m] - pakai_m[m] * rata_b[m]
    biaya_bahan = {(p, m): pk[(p, m)] * rata_b[m] for p in P for m in M}
    bahan_p = {p: sum(biaya_bahan[(p, m)] for m in M) for p in P}
    # energi
    hen = {UAP: v(L3 + 'HARGA_UAP', t), LIS: v(L3 + 'HARGA_LISTRIK', t)}
    eu = {}
    for p in P:
        for s in S:
            eu[(p, s, UAP)] = v(L3 + 'ENERGI_BOTOL_UAP', t, p, s); eu[(p, s, LIS)] = v(L3 + 'ENERGI_BOTOL_LISTRIK', t, p, s)
    energi = {p: sum(inp[(p, s)] * eu[(p, s, j)] * hen[j] for s in S for j in J) * infl for p in P}
    # upah
    tj = v('L1.9.TARIF_JAM_HARIAN', t)
    upah_var = sum(jo_s[s] for s in S if v('L2.E3.BASIS_UPAH', t, s, angka=False) == 'JAM') * tj * iupah
    sdm_l = mv('L1.9.BIAYA_SDM', 'k=LANGSUNG', t)
    upah_p = {p: sdm_l * jo_p[p] / sum(jo_p.values()) for p in P}
    # pool
    tot_jm = sum(jm_p.values())
    pool = [mv('L1.9.BIAYA_SDM', 'k=TIDAK_LANGSUNG', t), mv('L1.9.BIAYA_SDM', 'k=STAF_PABRIK', t),
            mv('L1.11.PENY_TUJUAN', 'u=PABRIK', t) + mv('L1.12.PENY_ROU_TUJUAN', 'u=PABRIK', t),
            v('L2.E3.POOL_LISTRIK_DASAR', t) * infl, v('L2.E3.POOL_AIR_DASAR', t) * infl,
            v(L3 + 'PEML_TANGKI', t) * infl, v('L2.E3.POOL_PEML_BANG_DASAR', t) * infl,
            v('L2.E3.POOL_RT_PABRIK_DASAR', t) * infl, v(L3 + 'MUTU_PABRIK', t) * infl,
            v('L2.E3.POOL_ASURANSI_PABRIK_DASAR', t) * infl]
    gerak = {k: v(f'L2.E3.POOL_{k}_TARIF', t) * tot_jm * infl for k in ['LISTRIK', 'AIR', 'PEML_MESIN']}
    serap = min(1, upen / v(L3 + 'KAP_NORMAL_PABRIK', t))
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
    hari_wip = {p: v(L3 + 'HARI_PROSES', t, p) + v(L3 + 'HARI_MATANG', t, p) + v(L3 + 'HARI_SIAP_BOTOL', t, p) for p in P}
    hpp = {}; afkir = {}; hpp_unit = {}
    for p in P:
        wip_akhir = biaya_prod[p] * hari_wip[p] / hk
        selesai = biaya_prod[p] + wip[p] - wip_akhir
        hpp_unit[p] = (saldo_jadi[p] + selesai) / (stok_jadi[p] + vp[p])
        hpp[p] = vol_jual[t][p] * hpp_unit[p]; afkir[p] = hapus[p] * hpp_unit[p]
        saldo_jadi[p] += selesai - hpp[p] - afkir[p]; wip[p] = wip_akhir
    # cukai dan pita
    tarif = {p: v(L3 + 'TARIF_LITER', t, p) * v(L3 + 'ISI_LITER', t, p) for p in P}
    porsi = {p: v(L3 + 'PORSI_LUNAS_KELUAR', t, p) for p in P}
    pp = pita_pakai(t, vp); pp2 = pita_pakai(tb, vp2)
    tebus = {}; pita_rata = {}; pita_pakai_rp = {}; rata_jadi = {}; b_jual = {}; b_keluar = {}; b_hapus = {}
    aliran = {}; utang = {}
    for p in P:
        target = pp2[p] * v(L3 + 'HARI_PITA', t, p) / hk
        tebus[p] = max(0, pp[p] + target - pita_stok[p])
        n = pita_stok[p] + tebus[p]
        pita_rata[p] = (pita_saldo[p] + tebus[p] * tarif[p]) / n if n else 0
        pita_pakai_rp[p] = pp[p] * pita_rata[p]
        pita_stok[p] += tebus[p] - pp[p]; pita_saldo[p] += tebus[p] * tarif[p] - pita_pakai_rp[p]
        n2 = stok_jadi[p] + vp[p]
        rata_jadi[p] = (cukai_jadi[p] + pita_pakai_rp[p]) / n2 if n2 else 0
        b_jual[p] = vol_jual[t][p] * rata_jadi[p]
        b_keluar[p] = vol_jual[t][p] * porsi[p] * tarif[p]
        b_hapus[p] = hapus[p] * rata_jadi[p] * (1 - v(L3 + 'REFUND_PCT', t, p))
        cukai_jadi[p] += pita_pakai_rp[p] - b_jual[p] - hapus[p] * rata_jadi[p]
        aliran[p] = (tebus[p] + vol_jual[t][p] * porsi[p]) * tarif[p]
        utang[p] = aliran[p] * v(L3 + 'TUNDA_PCT', t, p) * v(L3 + 'HARI_TUNDA', t, p) / hk
    b_jaminan = sum(utang.values()) * v(L3 + 'JAMINAN_PCT', t) / 12
    # NRV
    cad_target = {}; beban_nrv = {}
    for p in P:
        cad_target[p] = stok_akhir_jadi[p] * max(0, hpp_unit[p] + rata_jadi[p] - v(L3 + 'NRV_BOTOL', t, p))
        beban_nrv[p] = cad_target[p] - cad[p]; cad[p] = cad_target[p]
    # kemasan beredar
    tot_jual = sum(vol_jual[t].values())
    kel = {}; peny = {}; hapus_rp = {}; hangus = {}
    for q in Q:
        kel[q] = tot_jual * v(L3 + 'KEMASAN_PER_BOTOL', t, q)
        kemb = kem_pasar[q] * v(L3 + 'KEMBALI_PCT', t, q); hil = kem_pasar[q] * v(L3 + 'HILANG_PCT', t, q)
        harga_q = v(L3 + 'HARGA_KEMASAN_BEREDAR', t, q); beli = v(L3 + 'BELI_KEMASAN', t, q)
        peny[q] = kel[q] * harga_q / v(L3 + 'PUTARAN', t, q)
        n = kem_milik[q] + beli
        nbv = (kem_saldo[q] + beli * harga_q - peny[q]) / n if n else 0
        hapus_rp[q] = hil * nbv
        kem_saldo[q] += beli * harga_q - peny[q] - hapus_rp[q]
        hangus[q] = hil * v(L3 + 'JAMINAN_UNIT', t, q)
        jaminan[q] += (kel[q] - kemb - hil) * v(L3 + 'JAMINAN_UNIT', t, q)
        kem_pasar[q] += kel[q] - kemb - hil; kem_milik[q] += beli - hil
    # pendapatan neto
    pn = {}
    for p in P:
        for c in C:
            kotor = v(L3 + 'VOL_BOTOL', t, p, c) * v(L3 + 'HARGA_BOTOL', t, p, c)
            disk = kotor * v(L3 + 'DISKON_KANAL', t, c)
            ret = (kotor - disk) * v(L3 + 'RETUR_BOTOL', t, p, c)
            pn[(p, c)] = kotor - disk - ret
    harga_neto = {p: sum(pn[(p, c)] for c in C) / vol_jual[t][p] for p in P}
    H = hasil[t]
    for s in S:
        H[('L2.E3.JAM_MESIN', f's={s}')] = jam_mesin_s[s]; H[('L2.E3.JAM_TERSEDIA', f's={s}')] = jt[s]
        H[('L2.E3.UTILISASI', f's={s}')] = util[s]
        for p in P:
            H[('L2.E3.INPUT_STASIUN', f'p={p}|s={s}')] = inp[(p, s)]
    H[('L2.E3.UTIL_PENENTU', '')] = upen; H[('L2.E3.FAKTOR_SERAP', '')] = serap; H[('L2.E3.IDLE', '')] = idle
    H[('L2.E3.UPAH_VARIABEL', '')] = upah_var; H[('L2.E3.BEBAN_JAMINAN_CUKAI', '')] = b_jaminan
    H[('L2.E3.POOL_LISTRIK_GERAK', '')] = gerak['LISTRIK']; H[('L2.E3.POOL_AIR_GERAK', '')] = gerak['AIR']
    H[('L2.E3.POOL_PEML_MESIN_GERAK', '')] = gerak['PEML_MESIN']
    for p in P:
        for k, d in [('VOL_PROD', vp), ('JAM_MESIN_P', jm_p), ('JAM_ORANG_P', jo_p), ('KREDIT_IKUTAN', kredit),
                     ('ENERGI', energi), ('UPAH_PRODUK', upah_p), ('OVH_GERAK', ovh_gerak), ('OVH_PRODUK', ovh),
                     ('BIAYA_PROD', biaya_prod), ('SALDO_WIP', wip), ('HPP_UNIT', hpp_unit), ('HPP', hpp),
                     ('AFKIR', afkir), ('SALDO_JADI', saldo_jadi), ('STOK_JADI_UNIT', stok_akhir_jadi),
                     ('PITA_PAKAI_UNIT', pp), ('PITA_TEBUS_UNIT', tebus), ('PITA_RATA', pita_rata),
                     ('PITA_SALDO', dict(pita_saldo)), ('RATA_JADI_PUNGUT', rata_jadi), ('BEBAN_CUKAI_JUAL', b_jual),
                     ('BEBAN_CUKAI_KELUAR', b_keluar), ('BEBAN_CUKAI_HAPUS', b_hapus), ('CUKAI_JADI_SALDO', dict(cukai_jadi)),
                     ('PUNGUT_ALIRAN_CUKAI', aliran), ('UTANG_CUKAI', utang), ('CAD_TARGET', cad_target),
                     ('BEBAN_NRV', beban_nrv), ('CAD_NRV', dict(cad)), ('HARGA_NETO', harga_neto)]:
            H[('L2.E3.' + k, f'p={p}')] = d[p]
        H[(L3 + 'CUKAI_BOTOL', f'p={p}')] = tarif[p]
        H[(L3 + 'HARI_BDP_TOTAL', f'p={p}')] = hari_wip[p]
        H[(L3 + 'REND_PEMATANGAN', f'p={p}')] = r[(p, S_MAT)]
        H[(L3 + 'RESEP_MOLASE', f'p={p}')] = resep(t)[0][(p, MOL)]
        H[(L3 + 'BIAYA_BOTOL', f'p={p}')] = hpp_unit[p] + rata_jadi[p]
        H[(L3 + 'MARGIN_BOTOL', f'p={p}')] = harga_neto[p] - hpp_unit[p] - rata_jadi[p]
        H[(L3 + 'CAIRAN_BOTOL', f'p={p}')] = sum(biaya_bahan[(p, m)] for m in [MOL, MALT, BUAH, RAGI]) / vp[p]
        H[(L3 + 'KEMASAN_BOTOL', f'p={p}')] = biaya_bahan[(p, TUTUP)] / vp[p]
        H[(L3 + 'KONVERSI_BOTOL', f'p={p}')] = (ovh[p] + upah_p[p] + energi[p]) / vp[p]
        tot = hari_wip[p]
        H[(L3 + 'PORSI_PROSES', f'p={p}')] = v(L3 + 'HARI_PROSES', t, p) / tot
        H[(L3 + 'PORSI_MATANG', f'p={p}')] = v(L3 + 'HARI_MATANG', t, p) / tot
    for b in B:
        for k, d in [('VOL_IKUTAN', vol_ik), ('VOL_JUAL_IKUTAN', jual_ik), ('PDPT_IKUTAN', pdpt_ik), ('HPP_IKUTAN', hpp_ik), ('SALDO_IKUTAN', dict(saldo_i))]:
            H[('L2.E3.' + k, f'b={b}')] = d[b]
    for m in M:
        H[('L2.E3.PAKAI_M', f'm={m}')] = pakai_m[m]; H[('L2.E3.HARGA_BAHAN', f'm={m}')] = hb[m]
        H[('L2.E3.BELI_RP', f'm={m}')] = beli_rp[m]; H[('L2.E3.HARGA_RATA', f'm={m}')] = rata_b[m]
        H[('L2.E3.SALDO_BAHAN', f'm={m}')] = saldo_b[m]; H[('L2.E3.BELI_UNIT', f'm={m}')] = beli_u[m]
    for q in Q:
        H[('L2.E3.KEM_PASAR', f'q={q}')] = kem_pasar[q]; H[('L2.E3.KEM_PENY', f'q={q}')] = peny[q]
        H[('L2.E3.KEM_HAPUS_RP', f'q={q}')] = hapus_rp[q]; H[('L2.E3.SALDO_KEMASAN', f'q={q}')] = kem_saldo[q]
        H[('L2.E3.JAMINAN_HANGUS', f'q={q}')] = hangus[q]; H[('L2.E3.SALDO_JAMINAN', f'q={q}')] = jaminan[q]
        H[(L3 + 'KEMASAN_KELUAR', f'q={q}')] = kel[q]
    H[(L3 + 'PENY_KEMASAN_BOTOL', '')] = sum(peny.values()) / tot_jual
    H[(L3 + 'FSLI_16', '')] = sum(v(L3 + 'HARGA_IMPOR', t, m) * beli_u[m] * (kurs - v(L3 + 'KURS_CATAT', t)) for m in M)
    for (p, c), val in pn.items():
        H[('L2.E3.PDPT_NETO', f'p={p}|c={c}')] = val
    stok_jadi = stok_akhir_jadi

beda = 0; n = 0
for t in PER:
    for (i, idx), val in sorted(hasil[t].items()):
        key = (i, idx, t)
        if key not in mesin:
            print('TIDAK ADA DI KELUARAN', i, idx, t); continue
        m_ = float(mesin[key]); n += 1
        if abs(m_ - val) > max(1e-6, abs(m_) * 1e-9):
            beda += 1; print('BEDA', t, i, idx, 'tangan', round(val, 6), 'mesin', round(m_, 6))
print('dibandingkan', n, 'sel; beda', beda)
