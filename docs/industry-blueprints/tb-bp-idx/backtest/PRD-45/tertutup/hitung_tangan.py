"""Pemeriksa penulis PRD-45: menghitung pos engine E3 dan lapis khusus dengan cara yang ditulis di KEBIJAKAN (bagian B-E),
langsung dari masukan/, lalu membandingkannya dengan keluaran mesin lama (dibuat penyiap, bukan dijalankan penulis).
Nilai lapis umum yang dipakai engine (biaya SDM per kelompok, penyusutan PABRIK) diambil dari keluaran itu.
TIDAK boleh dipakai penyusun kunci (memakai keluaran mesin).
Pemakaian: python3 -I hitung_tangan.py <folder keluaran mesin>"""
import csv, math, sys
from collections import defaultdict
D = '/home/claude/backtest/PRD-45/masukan/'
OUT = sys.argv[1]
PER = ['2027-01', '2027-02', '2027-03']
HK = {'2027-01': 31, '2027-02': 28, '2027-03': 31}

ang = defaultdict(list)
for r in csv.DictReader(open(D + 'anggota.csv', encoding='utf-8')):
    ang[(r['dimensi'], r['lingkup'])].append(r['anggota'])
P = ang[('p', 'E3')]; C = ang[('c', 'E3')]; S = ang[('s', 'E3')]; M = ang[('m', 'E3')]; B = ang[('b', 'E3')]; J = ang[('j', 'E3')]
S_GAL, S_CRU, S_HAU, S_LOA = S
M_TAM, M_ANG = M
LG = B[0]
J_SOL, J_LIS = J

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

def masukan_bulan(t):
    hk = HK[t]; hker = hk - v('L1.1.HARI_LIBUR', t)
    infl = math.prod(1 + v('L1.1.INFLASI', q) for q in PER[:PER.index(t) + 1])
    upah = math.prod(1 + v('L1.1.NAIK_UPAH', q) for q in PER[:PER.index(t) + 1])
    rend = {}; koef = defaultdict(float); jm = defaultdict(float); jo = {}; en = defaultdict(float)
    for p in P:
        rend[(p, S_GAL)] = v('L3.PRD45.REND_GALI', t, p); rend[(p, S_CRU)] = v('L3.PRD45.REND_CRUSH', t, p)
        rend[(p, S_HAU)] = v('L3.PRD45.REND_HAUL', t, p); rend[(p, S_LOA)] = v('L3.PRD45.REND_LOAD', t, p)
        koef[(p, S_GAL)] = v('L3.PRD45.KOEF_LOWGRADE', t, p); koef[(p, S_CRU)] = v('L3.PRD45.KOEF_FINES', t, p)
        jm[(p, S_CRU)] = v('L3.PRD45.JAM_CRUSH', t, p); jm[(p, S_HAU)] = v('L3.PRD45.JAM_HAUL', t, p); jm[(p, S_LOA)] = v('L3.PRD45.JAM_LOAD', t, p)
        for s in S:
            jo[(p, s)] = v('L3.PRD45.JAM_ORANG_TAHAP', t, p, s)
        en[(p, S_CRU, J_SOL)] = v('L3.PRD45.SOLAR_CRUSH', t, p); en[(p, S_CRU, J_LIS)] = v('L3.PRD45.LISTRIK_CRUSH', t, p)
    henti = {S_GAL: v('L3.PRD45.HENTI_GALI', t), S_CRU: v('L3.PRD45.HENTI_CRUSH', t), S_HAU: v('L3.PRD45.HENTI_HAUL', t), S_LOA: v('L3.PRD45.HENTI_LOAD', t)}
    ob_ton = v('L3.PRD45.STRIP_RATIO', t) * v('L3.PRD45.TARIF_OB', t) * (1 + v('L3.PRD45.ESKALASI_BBM', t))
    hb = {M_TAM: ob_ton + v('L3.PRD45.TARIF_GALI', t), M_ANG: v('L3.PRD45.TARIF_ANGKUT', t)}
    rm = {(p, M_TAM): v('L3.PRD45.RESEP_JASA', t, p) for p in P}
    rk = {(p, M_ANG): v('L3.PRD45.ANGKUT_TON', t, p) for p in P}
    harga = {(p, c): v('L3.PRD45.HARGA_ACUAN', t) * v('L3.PRD45.KUALITAS_JUAL', t, p) / v('L3.PRD45.KUALITAS_ACUAN', t) * (1 + v('L3.PRD45.PREMI_KANAL', t, p, c)) for p in P for c in C}
    hen = {J_SOL: v('L3.PRD45.HARGA_SOLAR', t), J_LIS: v('L3.PRD45.HARGA_LISTRIK', t)}
    return dict(hk=hk, hker=hker, infl=infl, upah=upah, rend=rend, koef=koef, jm=jm, jo=jo, en=en, henti=henti, ob_ton=ob_ton,
                hb=hb, rm=rm, rk=rk, harga=harga, hen=hen)

X = {t: masukan_bulan(t) for t in PER}
vol_jual = {t: {p: sum(v('L3.PRD45.TARGET_JUAL', t, p, c) for c in C) for p in P} for t in PER}

POOL = ['SDM tidak langsung', 'staf pabrik', 'penyusutan pabrik', 'listrik pabrik', 'air dan utilitas',
        'pemeliharaan mesin', 'pemeliharaan bangunan', 'rumah tangga pabrik', 'mutu dan sanitasi', 'asuransi pabrik']
BASIS = ['jo', 'jo', 'jm', 'jm', 'jm', 'jm', 'luas', 'jo', 'vol', 'jm']

stok_jadi = {p: sa[('L2.E3.STOK_JADI_UNIT', p)] for p in P}; saldo_jadi = {p: sa[('L2.E3.SALDO_JADI', p)] for p in P}
wip = {p: sa[('L2.E3.SALDO_WIP', p)] for p in P}
stok_b = {m: sa[('L2.E3.STOK_UNIT', m)] for m in M}; saldo_b = {m: sa[('L2.E3.SALDO_BAHAN', m)] for m in M}
stok_i = sa[('L2.E3.STOK_IKUTAN_UNIT', LG)]; saldo_i = sa[('L2.E3.SALDO_IKUTAN', LG)]
aset = sa[('L2.E3.SALDO_ASET_LAIN', '')]; prov = sa[('L2.E3.SALDO_PROVISI_LAIN', '')]

def produksi(t, sj_awal):
    x = X[t]; hk = x['hk']; vp = {}; hapus = {}
    for p in P:
        target = vol_jual[berikut(t)][p] * v('L3.PRD45.HARI_STOK_JADI', t, p) / hk
        hapus[p] = sj_awal[p] * v('L3.PRD45.SUSUT_OPNAME', t, p)
        vp[p] = max(0.0, vol_jual[t][p] + target + hapus[p] - sj_awal[p])
    inp = {(p, s): vp[p] / math.prod(x['rend'][(p, q)] for q in S[i:]) for p in P for i, s in enumerate(S)}
    return vp, hapus, inp

hasil = defaultdict(dict)
TBK = defaultdict(float)
for t in PER:
    x = X[t]; hk = x['hk']; H = hasil[t]
    vp, hapus, inp = produksi(t, stok_jadi)
    stok_akhir_jadi = {p: stok_jadi[p] + vp[p] - vol_jual[t][p] - hapus[p] for p in P}
    vp2, _, inp2 = produksi(berikut(t), stok_akhir_jadi) if t != PER[-1] else (vp, None, inp)
    xb = X[berikut(t)]
    out = {k: inp[k] * x['rend'][k] for k in inp}
    rom = sum(out[(p, S_GAL)] for p in P)
    jm_s = {s: sum(inp[(p, s)] * x['jm'][(p, s)] for p in P) for s in S}
    jm_p = {p: sum(inp[(p, s)] * x['jm'][(p, s)] for s in S) for p in P}
    jo_s = {s: sum(inp[(p, s)] * x['jo'][(p, s)] for p in P) for s in S}
    jo_p = {p: sum(inp[(p, s)] * x['jo'][(p, s)] for s in S) for p in P}
    jps = {s: x['hker'] * v('L2.E3.JAM_SHIFT', t, s) * v('L2.E3.LINI', t, s) * (1 - x['henti'][s]) for s in S}
    jt = {s: jps[s] * v('L2.E3.SHIFT', t, s) for s in S}
    util = {s: jm_s[s] / jt[s] if jt[s] else 0 for s in S}
    upen = max(util.values())
    shift = {}
    for s in S:
        cad = v('L2.E3.SHIFT_CADANGAN', t, s)
        shift[s] = min(cad, math.ceil(max(0, jm_s[s] - jt[s]) / jps[s] - 1e-12)) if cad and jps[s] else 0
    biaya_shift = {s: shift[s] * v('L2.E3.BIAYA_SHIFT_DASAR', t, s) * x['upah'] for s in S}
    # produk ikutan (satu jenis, dua tahap asal)
    vol_ik = sum(inp[(p, s)] * x['koef'][(p, s)] for p in P for s in S)
    vol_ik2 = sum(inp2[(p, s)] * xb['koef'][(p, s)] for p in P for s in S)
    hik = v('L2.E3.HARGA_IKUTAN', t, LG); pct = v('L2.E3.BIAYA_IKUTAN_PCT', t, LG)
    nrv = hik * (1 - pct)
    kredit = {p: sum(inp[(p, s)] * x['koef'][(p, s)] for s in S) * nrv for p in P}
    target_i = vol_ik2 * v('L2.E3.DIO_IKUTAN', t, LG) / hk
    jual_ik = max(0, stok_i + vol_ik - target_i)
    pdpt_ik = jual_ik * hik
    rata_i = (saldo_i + vol_ik * nrv) / (stok_i + vol_ik)
    hpp_ik = jual_ik * rata_i
    stok_i += vol_ik - jual_ik; saldo_i += vol_ik * nrv - hpp_ik
    # jasa (bahan tanpa stok)
    pk = {(p, m): inp[(p, S_GAL)] * x['rm'].get((p, m), 0) + vp[p] * x['rk'].get((p, m), 0) for p in P for m in M}
    pakai_m = {m: sum(pk[(p, m)] for p in P) for m in M}
    beli_rp = {}; rata_b = {}
    for m in M:
        beli = max(0, pakai_m[m] + 0 - stok_b[m])  # hari stok bahan kosong: target 0
        beli_rp[m] = beli * x['hb'][m]
        rata_b[m] = (saldo_b[m] + beli_rp[m]) / (stok_b[m] + beli) if stok_b[m] + beli else 0
        stok_b[m] += beli - pakai_m[m]; saldo_b[m] += beli_rp[m] - pakai_m[m] * rata_b[m]
    bb = {(p, m): pk[(p, m)] * rata_b[m] for p in P for m in M}
    bahan_p = {p: sum(bb[(p, m)] for m in M) for p in P}
    energi = {p: sum(inp[(p, s)] * x['en'][(p, s, j)] * x['hen'][j] for s in S for j in J) * x['infl'] for p in P}
    tj = v('L1.9.TARIF_JAM_HARIAN', t)
    upah_var = (sum(jo_s[s] for s in S if v('L2.E3.BASIS_UPAH', t, s, angka=False) == 'JAM') * tj
                + sum(out[(p, s)] * v('L2.E3.TARIF_BORONG', t, s) for p in P for s in S if v('L2.E3.BASIS_UPAH', t, s, angka=False) == 'BORONG')) * x['upah']
    sdm_l = mv('L1.9.BIAYA_SDM', 'k=LANGSUNG', t)
    upah_p = {p: sdm_l * jo_p[p] / sum(jo_p.values()) for p in P}
    tot_jm = sum(jm_p.values())
    peny_pabrik = mv('L1.11.PENY_TUJUAN', 'u=PABRIK', t) + mv('L1.12.PENY_ROU_TUJUAN', 'u=PABRIK', t)
    pool = [mv('L1.9.BIAYA_SDM', 'k=TIDAK_LANGSUNG', t), mv('L1.9.BIAYA_SDM', 'k=STAF_PABRIK', t), peny_pabrik,
            v('L2.E3.POOL_LISTRIK_DASAR', t) * x['infl'], v('L2.E3.POOL_AIR_DASAR', t) * x['infl'],
            v('L2.E3.POOL_PEML_MESIN_DASAR', t) * x['infl'], v('L2.E3.POOL_PEML_BANG_DASAR', t) * x['infl'],
            v('L2.E3.POOL_RT_PABRIK_DASAR', t) * x['infl'], v('L2.E3.POOL_MUTU_DASAR', t) * x['infl'],
            v('L2.E3.POOL_ASURANSI_PABRIK_DASAR', t) * x['infl']]
    gerak = {k: v(f'L2.E3.POOL_{k}_TARIF', t) * tot_jm * x['infl'] for k in ['LISTRIK', 'AIR', 'PEML_MESIN']}
    serap = min(1, upen / v('L3.PRD45.KAP_NORMAL_L3', t))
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
    hpp = {}; afkir = {}; hpp_unit = {}; selesai = {}
    for p in P:
        wip_akhir = biaya_prod[p] * v('L3.PRD45.HARI_ROM', t, p) / hk
        selesai[p] = biaya_prod[p] + wip[p] - wip_akhir
        hpp_unit[p] = (saldo_jadi[p] + selesai[p]) / (stok_jadi[p] + vp[p])
        hpp[p] = vol_jual[t][p] * hpp_unit[p]; afkir[p] = hapus[p] * hpp_unit[p]
        saldo_jadi[p] += selesai[p] - hpp[p] - afkir[p]; wip[p] = wip_akhir
    stok_jadi = stok_akhir_jadi
    # pendapatan
    pn = {}; tbk = defaultdict(float)
    for p in P:
        for c in C:
            kotor = v('L3.PRD45.TARGET_JUAL', t, p, c) * x['harga'][(p, c)]
            disk = kotor * v('L2.E3.DISKON_PCT', t, p, c); kl = kotor * v('L2.E3.KLAIM_PCT', t, p, c)
            ret = (kotor - disk) * v('L2.E3.RETUR_PCT', t, p, c)
            pn[(p, c)] = kotor - disk - kl - ret
            tbk['PENJUALAN'] -= kotor; tbk['POTONGAN'] += disk; tbk['KLAIM'] += kl; tbk['RETUR'] += ret
    # royalti, aset tambang, provisi
    vjt = sum(vol_jual[t].values())
    royalti = v('L3.PRD45.TARIF_ROYALTI', t) * v('L3.PRD45.HARGA_ACUAN', t) * vjt
    utang_roy = royalti * v('L3.PRD45.HARI_BAYAR_ROYALTI', t) / hk
    capex = v('L3.PRD45.CAPEX_TAMBANG', t); cad = v('L3.PRD45.CADANGAN_TON', t)
    tarif_depl = (aset + capex) / cad; depl = tarif_depl * rom
    tutup_ton = max(0, v('L3.PRD45.ESTIMASI_TUTUP', t) - prov) / cad; recl = tutup_ton * rom
    akresi = prov * v('L3.PRD45.TARIF_AKRESI', t)
    aset = aset + capex - depl
    prov = prov + recl + akresi - v('L3.PRD45.REALISASI_RECL', t)
    # simpan
    for s in S:
        H[('L2.E3.JAM_MESIN', f's={s}')] = jm_s[s]; H[('L2.E3.JAM_TERSEDIA', f's={s}')] = jt[s]
        H[('L2.E3.SHIFT_AKTIF', f's={s}')] = shift[s]; H[('L2.E3.BIAYA_SHIFT', f's={s}')] = biaya_shift[s]
        H[('L2.E3.UTILISASI', f's={s}')] = util[s]
        for p in P:
            H[('L2.E3.INPUT_STASIUN', f'p={p}|s={s}')] = inp[(p, s)]
    H[('L2.E3.UTIL_PENENTU', '')] = upen; H[('L2.E3.FAKTOR_SERAP', '')] = serap; H[('L2.E3.IDLE', '')] = idle
    H[('L2.E3.UPAH_VARIABEL', '')] = upah_var
    for k in gerak:
        H[(f'L2.E3.POOL_{k}_GERAK', '')] = gerak[k]
    for p in P:
        for k, d in [('VOL_PROD', vp), ('JAM_MESIN_P', jm_p), ('JAM_ORANG_P', jo_p), ('KREDIT_IKUTAN', kredit),
                     ('ENERGI', energi), ('UPAH_PRODUK', upah_p), ('OVH_GERAK', ovh_gerak), ('OVH_PRODUK', ovh),
                     ('BIAYA_PROD', biaya_prod), ('SALDO_WIP', wip), ('HPP_UNIT', hpp_unit), ('HPP', hpp),
                     ('AFKIR', afkir), ('SALDO_JADI', saldo_jadi), ('BIAYA_SELESAI', selesai)]:
            H[('L2.E3.' + k, f'p={p}')] = d[p]
        for m in M:
            H[('L2.E3.BIAYA_BAHAN', f'm={m}|p={p}')] = bb[(p, m)]
        H[('L3.PRD45.ANGKUT_RP_TON', f'p={p}')] = bb[(p, M_ANG)] / vp[p]
        H[('L3.PRD45.PENGOLAHAN_TON', f'p={p}')] = (energi[p] + ovh[p]) / vp[p]
        for c in C:
            H[('L2.E3.PDPT_NETO', f'c={c}|p={p}')] = pn[(p, c)]
            H[('L3.PRD45.HARGA_DAFTAR', f'c={c}|p={p}')] = x['harga'][(p, c)]
    for k, val in [('VOL_IKUTAN', vol_ik), ('VOL_JUAL_IKUTAN', jual_ik), ('PDPT_IKUTAN', pdpt_ik), ('HPP_IKUTAN', hpp_ik), ('SALDO_IKUTAN', saldo_i)]:
        H[('L2.E3.' + k, f'b={LG}')] = val
    for m in M:
        H[('L2.E3.PAKAI_M', f'm={m}')] = pakai_m[m]; H[('L2.E3.HARGA_BAHAN', f'm={m}')] = x['hb'][m]
        H[('L2.E3.BELI_RP', f'm={m}')] = beli_rp[m]; H[('L2.E3.HARGA_RATA', f'm={m}')] = rata_b[m]
        H[('L2.E3.SALDO_BAHAN', f'm={m}')] = saldo_b[m]
    for k, val in [('ROYALTI_BULAN', royalti), ('TARIF_DEPLESI', tarif_depl), ('DEPLESI_BULAN', depl), ('TUTUP_TON', tutup_ton),
                   ('RECL_BULAN', recl), ('AKRESI_BULAN', akresi), ('OB_TON', x['ob_ton']), ('HARGA_JASA', x['hb'][M_TAM]),
                   ('VOL_JUAL_TOT', vjt), ('UTANG_ROYALTI', utang_roy)]:
        H[('L3.PRD45.' + k, '')] = val
    for k, val in [('SALDO_ASET_LAIN', aset), ('SALDO_PROVISI_LAIN', prov), ('SALDO_UTANG_ROYALTI', utang_roy),
                   ('BEBAN_ROYALTI', royalti), ('DEPLESI_ASET_LAIN', depl), ('BEBAN_PROVISI', recl), ('AKRESI_LAIN', akresi)]:
        H[('L2.E3.' + k, '')] = val
    tbk['PDPT_SAMPINGAN'] = -pdpt_ik; tbk['HPP'] = sum(hpp.values()); tbk['AFKIR'] = sum(afkir.values()); tbk['IDLE'] = idle
    tbk['HPP_IKUTAN'] = hpp_ik; tbk['ENERGI'] = sum(energi.values()); tbk['JUAL_KHUSUS'] = pdpt_ik * pct
    tbk['OVH_LISTRIK'] = pool[3] + gerak['LISTRIK']; tbk['OVH_AIR'] = pool[4] + gerak['AIR']; tbk['OVH_PEML_MESIN'] = pool[5] + gerak['PEML_MESIN']
    tbk['OVH_PEML_BANG'] = pool[6]; tbk['OVH_RT_PABRIK'] = pool[7]; tbk['OVH_MUTU'] = pool[8]; tbk['OVH_ASURANSI_PABRIK'] = pool[9]
    tbk['K3_ROYALTI'] = royalti; tbk['K3_DEPLESI'] = depl; tbk['K3_BEBAN_PROVISI'] = recl; tbk['K3_AKRESI'] = akresi
    tbk['UPAH_HARIAN'] = upah_var + sum(biaya_shift.values())
    for k, val in tbk.items():
        TBK[k] += val; H[('TB', k)] = TBK[k]
    H[('TBSALDO', 'K3_ASET_ENGINE')] = aset; H[('TBSALDO', 'K3_PROVISI_ENGINE')] = -prov; H[('TBSALDO', 'K3_UTANG_ROYALTI')] = -utang_roy
    H[('TBSALDO', 'PERS_IKUTAN')] = saldo_i; H[('TBSALDO', 'PERS_WIP')] = sum(wip.values()); H[('TBSALDO', 'PERS_JADI')] = sum(saldo_jadi.values())
    # pos laporan yang langsung dari engine
    H[('L2.E3.IF_HPP', '')] = sum(hpp.values()) + idle + sum(afkir.values()) + hpp_ik + depl + recl + royalti

tb = {}
for r in csv.DictReader(open(OUT + '/tb_akhir.csv', encoding='utf-8')):
    tb[(r['akun'], r['periode'])] = float(r['nilai'])
beda = 0; n = 0
for t in PER:
    for (i, idx), val in sorted(hasil[t].items()):
        if i in ('TB', 'TBSALDO'):
            m_ = tb[(idx, t)]; n += 1
            if abs(m_ - val) > 0.5:
                beda += 1; print('BEDA TB', t, idx, 'tangan', round(val, 2), 'mesin', round(m_, 2))
            continue
    for (i, idx), val in sorted(hasil[t].items()):
        if i in ('TB', 'TBSALDO'):
            continue
        key = (i, '|'.join(sorted(idx.split('|'))) if idx else '', t)
        if key not in mesin:
            print('TIDAK ADA DI KELUARAN', i, idx, t); continue
        m_ = float(mesin[key]); n += 1
        if abs(m_ - val) > max(0.5 if abs(m_) > 1000 else 1e-6, abs(m_) * 1e-9):
            beda += 1; print('BEDA', t, i, idx, 'tangan', round(val, 6), 'mesin', round(m_, 6))
print('dibandingkan', n, 'sel; beda', beda)
