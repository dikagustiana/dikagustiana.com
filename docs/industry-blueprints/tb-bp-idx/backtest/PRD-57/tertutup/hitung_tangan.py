"""Pemeriksa penulis PRD-57: menghitung pos engine E3 dan lapis khusus dengan cara yang ditulis di KEBIJAKAN (bagian B-E),
langsung dari masukan/, lalu membandingkannya dengan keluaran mesin lama (dibuat sebelum penulis mulai, bukan dijalankan penulis).
Nilai lapis umum yang dipakai engine (biaya SDM per kelompok, penyusutan PABRIK) diambil dari keluaran itu.
TIDAK boleh dipakai penyusun kunci (memakai keluaran mesin).
Pemakaian: python3 -I hitung_tangan.py <folder keluaran mesin>"""
import csv, math, sys
from collections import defaultdict
D = '/home/claude/backtest/PRD-57/masukan/'
OUT = sys.argv[1]
PER = ['2027-01', '2027-02', '2027-03']
HK = {'2027-01': 31, '2027-02': 28, '2027-03': 31}

ang = defaultdict(list)
for r in csv.DictReader(open(D + 'anggota.csv', encoding='utf-8')):
    ang[(r['dimensi'], r['lingkup'])].append(r['anggota'])
P = ang[('p', 'E3')]; C = ang[('c', 'E3')]; S = ang[('s', 'E3')]; M = ang[('m', 'E3')]; J = ang[('j', 'E3')]
OIL, GAS = P
C_OIL, C_PIPA, C_LNG = C
S_ANGKAT, S_FAS = S
M_KIMIA, M_JASA = M
J_LIS, J_GAS = J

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

def berikut(t):
    i = PER.index(t); return PER[min(i + 1, len(PER) - 1)]

def kum(i, t, *idx):
    return math.prod(1 + v(i, q, *idx) for q in PER[:PER.index(t) + 1])

# ---------- lapis khusus: produksi, hak, lifting, harga (tidak bergantung pada stok) ----------
L = {}
for t in PER:
    hk = HK[t]; x = {}
    x['infl'] = kum('L1.1.INFLASI', t); x['upah'] = kum('L1.1.NAIK_UPAH', t)
    hp = v('L3.PRD57.HAK_PARTISIPASI', t); kurs = v('L1.1.KURS', t)
    x['lap'] = {p: (v('L3.PRD57.LAJU_AWAL', t, p) * kum('L3.PRD57.TURUN_BULANAN', t, p) + v('L3.PRD57.TAMBAH_LAJU', t, p)) * hk for p in P}
    x['ent'] = {p: x['lap'][p] * hp for p in P}
    x['boe'] = {p: x['ent'][p] / v('L3.PRD57.KONV_BOE', t, p) if v('L3.PRD57.KONV_BOE', t, p) else 0 for p in P}
    x['usd'] = {p: v('L3.PRD57.HARGA_REF_USD', t, p) * kum('L3.PRD57.ESK_HARGA', t, p) for p in P}
    x['ref_rp'] = {p: x['usd'][p] * kurs for p in P}
    x['harga'] = {(p, c): x['usd'][p] * kurs * (1 + v('L3.PRD57.PREMI_KANAL', t, p, c)) for p in P for c in C}
    x['klaim'] = {p: v('L3.PRD57.DMO_PCT', t, p) * max(0, 1 - (v('L3.PRD57.HARGA_DOMESTIK_USD', t, p) / x['usd'][p] if x['usd'][p] else 0)) for p in P}
    ftp = {p: v('L3.PRD57.FTP_PCT', t) * x['ent'][p] for p in P}
    pulih = {p: min(v('L3.PRD57.BIAYA_PULIH_RP', t) * v('L3.PRD57.ALOK_PULIH', t, p) / x['ref_rp'][p] if x['ref_rp'][p] else 0,
                    v('L3.PRD57.BATAS_PULIH_PCT', t) * (x['ent'][p] - ftp[p])) for p in P}
    ek = {p: max(0, x['ent'][p] - ftp[p] - pulih[p]) for p in P}
    hbh = {p: pulih[p] + v('L3.PRD57.BAGIAN_KONTR_FTP', t) * ftp[p] + v('L3.PRD57.BAGIAN_KONTR_EKUITAS', t) * ek[p] for p in P}
    hgs = {p: (v('L3.PRD57.BAGIAN_DASAR_GS', t, p) + v('L3.PRD57.KOMPONEN_GS', t, p)) * x['ent'][p] for p in P}
    bob = v('L3.PRD57.BOBOT_GS', t)
    x['hak'] = {p: (1 - bob) * hbh[p] + bob * hgs[p] for p in P}
    x['ftp'], x['pulih'], x['ek'], x['hbh'], x['hgs'] = ftp, pulih, ek, hbh, hgs
    x['lift'] = {(p, c): x['hak'][p] * v('L3.PRD57.SHARE_KANAL', t, p, c) * (1 + v('L3.PRD57.DEV_LIFT', t, c)) for p in P for c in C}
    x['vjp'] = {p: sum(x['lift'][(p, c)] for c in C) for p in P}
    L[t] = x

hasil = defaultdict(dict)
TBK = defaultdict(float)
POOL = ['SDM tidak langsung', 'staf pabrik', 'penyusutan pabrik', 'listrik pabrik', 'air dan utilitas',
        'pemeliharaan mesin', 'pemeliharaan bangunan', 'rumah tangga pabrik', 'mutu dan sanitasi', 'asuransi pabrik']
BASIS = ['jo', 'jo', 'jm', 'jm', 'jm', 'jm', 'luas', 'jo', 'vol', 'jm']

stok_jadi = {p: sa[('L2.E3.STOK_JADI_UNIT', p)] for p in P}; saldo_jadi = {p: sa[('L2.E3.SALDO_JADI', p)] for p in P}
wip = {p: sa[('L2.E3.SALDO_WIP', p)] for p in P}
stok_b = {m: sa[('L2.E3.STOK_UNIT', m)] for m in M}; saldo_b = {m: sa[('L2.E3.SALDO_BAHAN', m)] for m in M}
aset = sa[('L2.E3.SALDO_ASET_LAIN', '')]; prov = sa[('L2.E3.SALDO_PROVISI_LAIN', '')]
ee = sa[('L3.PRD57.SALDO_EE', '')]; aid = sa[('L3.PRD57.SALDO_AID', '')]; depl_s = sa[('L3.PRD57.SALDO_DEPL', '')]
est_nk_awal = sa[('L3.PRD57.ESTIMASI_NK', '')]; top = sa[('L3.PRD57.SALDO_TOP', '')]
kon_a = {c: sa[('L2.E3.SALDO_ASET_KONTRAK', c)] for c in C}; kon_l = {c: sa[('L2.E3.SALDO_LIAB_KONTRAK', c)] for c in C}

def produksi(t, sj_awal):
    x = L[t]; hk = HK[t]
    vp = {p: max(0.0, x['vjp'][p] + L[berikut(t)]['vjp'][p] * v('L3.PRD57.DIO_STOK', t, p) / hk - sj_awal[p]) for p in P}
    rend = {(p, s): (v('L2.E3.REND_PCT', t, p, s) if v('L2.E3.REND_PCT', t, p, s, angka=False) != '' else 1.0) for p in P for s in S}
    inp = {(p, s): vp[p] / math.prod(rend[(p, q)] for q in S[i:]) for p in P for i, s in enumerate(S)}
    return vp, inp, rend

for t in PER:
    x = L[t]; hk = HK[t]; H = hasil[t]
    vp, inp, rend = produksi(t, stok_jadi)
    stok_akhir_jadi = {p: stok_jadi[p] + vp[p] - x['vjp'][p] for p in P}
    vp2, inp2, _ = produksi(berikut(t), stok_akhir_jadi) if t != PER[-1] else (vp, inp, None)
    out = {k: inp[k] * rend[k] for k in inp}
    jmu = {(p, s): v('L3.PRD57.JAM_FAS_UNIT', t, p, s) for p in P for s in S}
    jou = {(p, s): v('L2.E3.JAM_ORANG_UNIT', t, p, s) for p in P for s in S}
    jm_s = {s: sum(inp[(p, s)] * jmu[(p, s)] for p in P) for s in S}
    jm_p = {p: sum(inp[(p, s)] * jmu[(p, s)] for s in S) for p in P}
    jo_s = {s: sum(inp[(p, s)] * jou[(p, s)] for p in P) for s in S}
    jo_p = {p: sum(inp[(p, s)] * jou[(p, s)] for s in S) for p in P}
    jt = {s: hk * v('L3.PRD57.SHIFT_FAS', t, s) * v('L3.PRD57.JAM_SHIFT_FAS', t, s) * v('L3.PRD57.LINI_FAS', t, s) * (1 - v('L3.PRD57.HENTI_FAS', t, s)) for s in S}
    util = {s: jm_s[s] / jt[s] if jt[s] else 0 for s in S}
    upen = max(util.values())
    # bahan
    resep = {(p, M_KIMIA): v('L3.PRD57.RESEP_KIMIA', t, p) for p in P}; resep.update({(p, M_JASA): v('L3.PRD57.RESEP_JASA', t, p) for p in P})
    resep2 = {(p, M_KIMIA): v('L3.PRD57.RESEP_KIMIA', berikut(t), p) for p in P}; resep2.update({(p, M_JASA): v('L3.PRD57.RESEP_JASA', berikut(t), p) for p in P})
    hb = {M_KIMIA: v('L3.PRD57.HARGA_KIMIA', t), M_JASA: v('L3.PRD57.TARIF_JASA', t)}
    pk = {(p, m): vp[p] * resep[(p, m)] for p in P for m in M}
    pakai_m = {m: sum(pk[(p, m)] for p in P) for m in M}
    pakai_m2 = {m: sum(vp2[p] * resep2[(p, m)] for p in P) for m in M}
    beli_u = {}; beli_rp = {}; rata_b = {}
    for m in M:
        target = pakai_m2[m] * v('L2.E3.DIO_BAHAN', t, m) / hk
        beli_u[m] = max(0, pakai_m[m] + target - stok_b[m])
        beli_rp[m] = beli_u[m] * hb[m]
        rata_b[m] = (saldo_b[m] + beli_rp[m]) / (stok_b[m] + beli_u[m]) if stok_b[m] + beli_u[m] else 0
        stok_b[m] += beli_u[m] - pakai_m[m]; saldo_b[m] += beli_rp[m] - pakai_m[m] * rata_b[m]
    bb = {(p, m): pk[(p, m)] * rata_b[m] for p in P for m in M}
    bahan_p = {p: sum(bb[(p, m)] for m in M) for p in P}
    hen = {J_LIS: v('L3.PRD57.HARGA_LISTRIK', t), J_GAS: v('L3.PRD57.HARGA_GAS_BAKAR', t)}
    energi = {p: (inp[(p, S_ANGKAT)] * v('L3.PRD57.LISTRIK_UNIT', t, p) * hen[J_LIS]
                  + inp[(p, S_FAS)] * v('L3.PRD57.GAS_BAKAR_UNIT', t, p) * hen[J_GAS]) * x['infl'] for p in P}
    sdm_l = mv('L1.9.BIAYA_SDM', 'k=LANGSUNG', t)
    upah_p = {p: sdm_l * jo_p[p] / sum(jo_p.values()) for p in P}
    tot_jm = sum(jm_p.values())
    peny_pabrik = mv('L1.11.PENY_TUJUAN', 'u=PABRIK', t) + mv('L1.12.PENY_ROU_TUJUAN', 'u=PABRIK', t)
    rawat = v('L3.PRD57.PERAWATAN_TOTAL', t); kpct = v('L3.PRD57.KAPITAL_PCT', t)
    rawat_beban = rawat * (1 - kpct); rawat_kap = rawat * kpct
    pool = [mv('L1.9.BIAYA_SDM', 'k=TIDAK_LANGSUNG', t), mv('L1.9.BIAYA_SDM', 'k=STAF_PABRIK', t), peny_pabrik,
            v('L3.PRD57.LISTRIK_FAS', t) * x['infl'], v('L2.E3.POOL_AIR_DASAR', t) * x['infl'],
            rawat_beban * x['infl'], v('L2.E3.POOL_PEML_BANG_DASAR', t) * x['infl'],
            v('L3.PRD57.KEAMANAN_LOKASI', t) * x['infl'], v('L3.PRD57.UJI_METER', t) * x['infl'],
            v('L3.PRD57.ASURANSI_ASET', t) * x['infl']]
    gerak = {k: v(f'L2.E3.POOL_{k}_TARIF', t) * tot_jm * x['infl'] for k in ['LISTRIK', 'AIR', 'PEML_MESIN']}
    serap = min(1, upen / v('L3.PRD57.KAP_NORMAL_FAS', t))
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
    biaya_prod = {p: bahan_p[p] + upah_p[p] + energi[p] + ovh[p] for p in P}
    hpp = {}; hpp_unit = {}; selesai = {}
    for p in P:
        wip_akhir = biaya_prod[p] * v('L2.E3.HARI_WIP', t, p) / hk
        selesai[p] = biaya_prod[p] + wip[p] - wip_akhir
        hpp_unit[p] = (saldo_jadi[p] + selesai[p]) / (stok_jadi[p] + vp[p]) if stok_jadi[p] + vp[p] else 0
        hpp[p] = x['vjp'][p] * hpp_unit[p]
        saldo_jadi[p] += selesai[p] - hpp[p]; wip[p] = wip_akhir
    stok_jadi = stok_akhir_jadi
    # pendapatan dan penyesuaian hak (kontrak)
    pk_ = {}; kl = {}; pn = {}
    for p in P:
        for c in C:
            pk_[(p, c)] = x['lift'][(p, c)] * x['harga'][(p, c)]
            kl[(p, c)] = pk_[(p, c)] * x['klaim'][p]
            pn[(p, c)] = pk_[(p, c)] - kl[(p, c)]
    nilai_hak = {c: sum(x['hak'][p] * v('L3.PRD57.SHARE_KANAL', t, p, c) * x['harga'][(p, c)] * (1 - x['klaim'][p]) for p in P) for c in C}
    progres = {c: nilai_hak[c] - sum(pn[(p, c)] for p in P) for c in C}
    for c in C:
        z = kon_a[c] - kon_l[c] + progres[c]
        kon_a[c] = max(0, z); kon_l[c] = -min(0, z)
    # TOP (memo)
    terserah = x['lift'][(GAS, C_PIPA)]
    kurang = max(0, v('L3.PRD57.DCQ_HARIAN', t) * hk * v('L3.PRD57.TOP_PCT', t) - terserah)
    hpipa = x['harga'][(GAS, C_PIPA)]
    tagihan = kurang * hpipa
    top = top + tagihan - (v('L3.PRD57.PULIH_TOP_VOL', t) + v('L3.PRD57.LAPSE_TOP_VOL', t)) * hpipa
    # aset migas
    eksplor = v('L3.PRD57.BIAYA_EKSPLORASI', t); hapus = v('L3.PRD57.HAPUS_SUMUR', t); pee = v('L3.PRD57.PINDAH_EE', t)
    bor = (v('L3.PRD57.HARI_BOR', t) + v('L3.PRD57.HARI_NPT', t)) * v('L3.PRD57.TARIF_RIG', t) + v('L3.PRD57.JASA_MATERIAL_SUMUR', t)
    paid = v('L3.PRD57.PINDAH_AID', t); cfas = v('L3.PRD57.CAPEX_FASILITAS', t)
    capex = eksplor + bor + cfas + rawat_kap
    cad = sum(v('L3.PRD57.CAD_DEV_AWAL', t, p) for p in P); boe = sum(x['boe'].values())
    tarif_depl = (depl_s + pee + paid + cfas + rawat_kap) / cad
    uop = tarif_depl * boe
    depl = uop + hapus
    ee = ee + eksplor - hapus - pee; aid = aid + bor - paid; depl_s = depl_s + pee + paid + cfas + rawat_kap - uop
    aset = aset + capex - depl
    est_nk = v('L3.PRD57.ESTIMASI_BONGKAR', t) * v('L3.PRD57.FAKTOR_NK', t)
    aro_boe = max(0, est_nk - prov) / cad
    tambah = aro_boe * boe
    akresi = prov * v('L3.PRD57.TARIF_AKRESI', t)
    prov = prov + tambah + akresi - v('L3.PRD57.REALISASI_BONGKAR', t)
    fsli8 = est_nk - (prov - tambah - akresi + v('L3.PRD57.REALISASI_BONGKAR', t))
    dana = v('L3.PRD57.PORSI_DANA', t) * prov
    # royalti
    royalti = sum((v('L3.PRD57.TARIF_ROYALTI', t, p) + v('L3.PRD57.TARIF_PUNGUTAN', t, p)) * v('L3.PRD57.REZIM_NON_BH', t, p) * x['hak'][p] * x['ref_rp'][p] for p in P)
    utang_roy = royalti * v('L3.PRD57.HARI_BAYAR_ROY', t) / hk
    # mitra
    sendiri = sum(biaya_prod.values()) + capex
    hp = v('L3.PRD57.HAK_PARTISIPASI', t)
    mitra = sendiri * (1 - hp) / hp
    talangan = mitra * (1 - v('L3.PRD57.CASH_CALL_PCT', t))
    piut_tal = talangan * v('L3.PRD57.HARI_TAGIH_MITRA', t) / hk
    # simpan
    for s in S:
        H[('L2.E3.JAM_MESIN', f's={s}')] = jm_s[s]; H[('L2.E3.JAM_TERSEDIA', f's={s}')] = jt[s]; H[('L2.E3.UTILISASI', f's={s}')] = util[s]
        H[('L2.E3.JAM_ORANG', f's={s}')] = jo_s[s]
        for p in P:
            H[('L2.E3.INPUT_STASIUN', f'p={p}|s={s}')] = inp[(p, s)]
    H[('L2.E3.UTIL_PENENTU', '')] = upen; H[('L2.E3.FAKTOR_SERAP', '')] = serap; H[('L2.E3.IDLE', '')] = idle
    for k in gerak:
        H[(f'L2.E3.POOL_{k}_GERAK', '')] = gerak[k]
    H[('L2.E3.POOL_PEML_MESIN', '')] = pool[5] + gerak['PEML_MESIN']
    for p in P:
        for k, d in [('VOL_PROD', vp), ('JAM_MESIN_P', jm_p), ('JAM_ORANG_P', jo_p), ('ENERGI', energi), ('UPAH_PRODUK', upah_p),
                     ('OVH_GERAK', ovh_gerak), ('OVH_PRODUK', ovh), ('BIAYA_PROD', biaya_prod), ('SALDO_WIP', wip),
                     ('HPP_UNIT', hpp_unit), ('HPP', hpp), ('SALDO_JADI', saldo_jadi), ('BIAYA_SELESAI', selesai), ('VOL_JUAL_P', x['vjp']),
                     ('STOK_JADI_UNIT', stok_jadi)]:
            H[('L2.E3.' + k, f'p={p}')] = d[p]
        for m in M:
            H[('L2.E3.BIAYA_BAHAN', f'm={m}|p={p}')] = bb[(p, m)]
        for k, d in [('PRODUKSI_LAP', x['lap']), ('PRODUKSI_ENT', x['ent']), ('PRODUKSI_BOE', x['boe']), ('HAK_VOL', x['hak']),
                     ('HARGA_REF_RP', x['ref_rp']), ('FTP_VOL', x['ftp']), ('PULIH_VOL', x['pulih']), ('EKUITAS_VOL', x['ek']),
                     ('HAK_BH_VOL', x['hbh']), ('HAK_GS_VOL', x['hgs'])]:
            H[('L3.PRD57.' + k, f'p={p}')] = d[p]
        for c in C:
            H[('L2.E3.PDPT_NETO', f'c={c}|p={p}')] = pn[(p, c)]; H[('L2.E3.KLAIM', f'c={c}|p={p}')] = kl[(p, c)]
            H[('L2.E3.VOL_JUAL_BP', f'c={c}|p={p}')] = x['lift'][(p, c)]; H[('L3.PRD57.HARGA_REAL', f'c={c}|p={p}')] = x['harga'][(p, c)]
            H[('L3.PRD57.KLAIM_DMO', f'c={c}|p={p}')] = x['klaim'][p]
    for c in C:
        H[('L2.E3.PDPT_PROGRES', f'c={c}')] = progres[c]; H[('L2.E3.SALDO_ASET_KONTRAK', f'c={c}')] = kon_a[c]
        H[('L2.E3.SALDO_LIAB_KONTRAK', f'c={c}')] = kon_l[c]; H[('L3.PRD57.NILAI_HAK', f'c={c}')] = nilai_hak[c]
        H[('L2.E3.IF_PDPT_NETO', f'c={c}')] = nilai_hak[c]
    for m in M:
        H[('L2.E3.PAKAI_M', f'm={m}')] = pakai_m[m]; H[('L2.E3.HARGA_BAHAN', f'm={m}')] = hb[m]; H[('L2.E3.BELI_UNIT', f'm={m}')] = beli_u[m]
        H[('L2.E3.BELI_RP', f'm={m}')] = beli_rp[m]; H[('L2.E3.HARGA_RATA', f'm={m}')] = rata_b[m]; H[('L2.E3.SALDO_BAHAN', f'm={m}')] = saldo_b[m]
    for k, val in [('ROYALTI_BULAN', royalti), ('TARIF_DEPLESI', tarif_depl), ('DEPLESI_UOP', uop), ('DEPLESI_BULAN', depl), ('ARO_BOE', aro_boe),
                   ('PROVISI_BULAN', tambah), ('AKRESI_BULAN', akresi), ('ESTIMASI_NK', est_nk), ('FSLI_8', fsli8), ('KEBUTUHAN_DANA', dana),
                   ('SALDO_EE', ee), ('SALDO_AID', aid), ('SALDO_DEPL', depl_s), ('CAPEX_TOTAL', capex), ('BIAYA_BOR', bor),
                   ('PERAWATAN_BEBAN', rawat_beban), ('PERAWATAN_KAPITAL', rawat_kap), ('GAS_TERSERAH', terserah), ('KURANG_TOP', kurang),
                   ('TAGIHAN_TOP', tagihan), ('SALDO_TOP', top), ('BIAYA_SENDIRI', sendiri), ('BAGIAN_MITRA', mitra), ('TALANGAN_MITRA', talangan),
                   ('FSLI_17', max(0, piut_tal)), ('FSLI_19', v('L3.PRD57.ECL_PCT', t) * max(0, piut_tal))]:
        H[('L3.PRD57.' + k, '')] = val
    H[('L1.14.PIUTANG_TALANGAN', '')] = piut_tal
    for k, val in [('SALDO_ASET_LAIN', aset), ('SALDO_PROVISI_LAIN', prov), ('SALDO_UTANG_ROYALTI', utang_roy),
                   ('BEBAN_ROYALTI', royalti), ('DEPLESI_ASET_LAIN', depl), ('BEBAN_PROVISI', tambah), ('AKRESI_LAIN', akresi),
                   ('CAPEX_ASET_LAIN', capex)]:
        H[('L2.E3.' + k, '')] = val
    tbk = defaultdict(float)
    tbk['PENJUALAN'] = -sum(pk_.values()); tbk['KLAIM'] = sum(kl.values()); tbk['K3_PDPT_PROGRES'] = -sum(progres.values())
    tbk['HPP'] = sum(hpp.values()); tbk['IDLE'] = idle; tbk['ENERGI'] = sum(energi.values())
    tbk['OVH_LISTRIK'] = pool[3] + gerak['LISTRIK']; tbk['OVH_AIR'] = pool[4] + gerak['AIR']; tbk['OVH_PEML_MESIN'] = pool[5] + gerak['PEML_MESIN']
    tbk['OVH_PEML_BANG'] = pool[6]; tbk['OVH_RT_PABRIK'] = pool[7]; tbk['OVH_MUTU'] = pool[8]; tbk['OVH_ASURANSI_PABRIK'] = pool[9]
    tbk['K3_ROYALTI'] = royalti; tbk['K3_DEPLESI'] = depl; tbk['K3_BEBAN_PROVISI'] = tambah; tbk['K3_AKRESI'] = akresi
    for k, val in tbk.items():
        TBK[k] += val; H[('TB', k)] = TBK[k]
    H[('TBSALDO', 'K3_ASET_ENGINE')] = aset; H[('TBSALDO', 'K3_PROVISI_ENGINE')] = -prov; H[('TBSALDO', 'K3_UTANG_ROYALTI')] = -utang_roy
    H[('TBSALDO', 'PERS_WIP')] = sum(wip.values()); H[('TBSALDO', 'PERS_JADI')] = sum(saldo_jadi.values()); H[('TBSALDO', 'PERS_BAHAN')] = sum(saldo_b.values())
    H[('TBSALDO', 'K3_ASET_KONTRAK')] = sum(kon_a.values()); H[('TBSALDO', 'K3_LIAB_KONTRAK')] = -sum(kon_l.values())
    H[('TBSALDO', 'PIUTANG_TALANGAN')] = piut_tal
    H[('L2.E3.IF_HPP', '')] = sum(hpp.values()) + idle + depl + tambah + royalti
    H[('L3.PRD57.LIFTING_BOE', '')] = sum(biaya_prod.values()) / boe

tb = {}
for r in csv.DictReader(open(OUT + '/tb_akhir.csv', encoding='utf-8')):
    tb[(r['akun'], r['periode'])] = float(r['nilai'])
beda = 0; n = 0
for t in PER:
    for (i, idx), val in sorted(hasil[t].items()):
        if i in ('TB', 'TBSALDO'):
            if (idx, t) not in tb:
                print('AKUN TIDAK ADA', idx, t); continue
            m_ = tb[(idx, t)]; n += 1
            if abs(m_ - val) > 0.5:
                beda += 1; print('BEDA TB', t, idx, 'tangan', round(val, 2), 'mesin', round(m_, 2))
            continue
        key = (i, '|'.join(sorted(idx.split('|'))) if idx else '', t)
        if key not in mesin:
            print('TIDAK ADA DI KELUARAN', i, idx, t); continue
        m_ = float(mesin[key]); n += 1
        if abs(m_ - val) > max(0.5 if abs(m_) > 1000 else 1e-6, abs(m_) * 1e-9):
            beda += 1; print('BEDA', t, i, idx, 'tangan', round(val, 6), 'mesin', round(m_, 6))
print('dibandingkan', n, 'sel; beda', beda)
