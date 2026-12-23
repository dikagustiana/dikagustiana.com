"""Hitungan pemeriksa penulis kebijakan PRD-12 (bukan kunci): menelusuri cabang rumus engine E3 yang hidup pada masukan
yang ada, supaya bagian P dan MUTASI hanya memuat cabang yang benar-benar teruji. Membaca masukan/ saja; mesin tidak dijalankan.
Pakai: python3 -I hitung_cabang.py /home/claude/backtest/PRD-12/masukan"""
import csv, math, sys
M = sys.argv[1]
T = ['2027-01', '2027-02', '2027-03']
HK = {r['periode']: int(r['hari_kalender']) for r in csv.DictReader(open(M + '/periode.csv'))}
I = {}
for r in csv.DictReader(open(M + '/isian.csv')):
    I.setdefault((r['id'], r['indeks']), {})[r['periode']] = r['nilai']
SA = {(r['id'], r['indeks']): float(r['nilai']) for r in csv.DictReader(open(M + '/saldo_awal.csv'))}


def v(i, idx='', t='2027-01', num=True):
    d = I.get((i, idx))
    if not d: return 0.0 if num else ''
    x = d.get(t, d.get('*', ''))
    if not num: return x
    try: return float(x) if x != '' else 0.0
    except ValueError: return x


P = ['produk pati', 'produk minyak kasar', 'produk jagung olahan', 'produk kacang olahan']
S = ['persiapan bahan', 'ekstraksi atau pengepresan', 'pengeringan', 'sortasi dan kemas']
C = ['pabrik pengguna', 'distributor', 'ekspor']
B = ['ampas dan onggok', 'bungkil', 'kulit dan kotoran', 'grade bawah']
J = ['bahan bakar pengering', 'listrik', 'air proses']
pi = lambda p: 'p=' + p
ps = lambda p, s: 'p=%s|s=%s' % (p, s)
L3 = 'L3.PRD12.'


def rend(p, s, t):
    if v('L2.E3.TIDAK_LEWAT', ps(p, s), t, False) == 'YA': return 1.0
    if s == S[0]: return v(L3 + 'REND_PERSIAPAN', pi(p), t) or 1.0
    if s == S[1]:
        k = v(L3 + 'KADAR_UTAMA', pi(p), t)
        loss = v(L3 + 'SISA_AMPAS', pi(p), t) * v(L3 + 'KOEF_AMPAS', pi(p), t) / k if k else 0
        return k * (1 - loss)
    if s == S[2]: return 1 - v(L3 + 'SUSUT_AIR', pi(p), t)
    return v(L3 + 'PORSI_GRADE_UTAMA', pi(p), t) or 1.0


def lewat(p, s, t): return 0 if v('L2.E3.TIDAK_LEWAT', ps(p, s), t, False) == 'YA' else 1


def koef(p, b, s, t):
    m = {(B[2], S[0]): 'KOEF_KULIT', (B[0], S[1]): 'KOEF_AMPAS', (B[1], S[1]): 'KOEF_BUNGKIL', (B[3], S[3]): 'KOEF_GRADE_BAWAH'}
    return v(L3 + m[(b, s)], pi(p), t) if (b, s) in m else 0.0


def jm_unit(p, s, t): return v(L3 + ['JAM_PERSIAPAN', 'JAM_EKSTRAKSI', 'JAM_KERING', 'JAM_KEMAS'][S.index(s)], pi(p), t)


def jo_unit(p, s, t): return v(L3 + 'JAM_ORANG_TAHAP', ps(p, s), t)


def en_unit(p, s, j, t):
    if (s, j) == (S[0], J[2]): return v(L3 + 'AIR_PROSES_KG', pi(p), t)
    if (s, j) == (S[1], J[1]): return v(L3 + 'LISTRIK_PROSES', pi(p), t)
    if (s, j) == (S[2], J[0]): return v(L3 + 'BBM_KERING', pi(p), t)
    return v('L2.E3.ENERGI_UNIT', 'p=%s|s=%s|j=%s' % (p, s, j), t)


def jual(p, t): return sum(v('L2.E3.VOL_JUAL', 'p=%s|c=%s' % (p, c), t) for c in C)


ik = {i: T[min(i, 2)] for i in range(4)}
stok_j = {p: SA[('L2.E3.STOK_JADI_UNIT', pi(p))] for p in P}
saldo_j = {p: SA[('L2.E3.SALDO_JADI', pi(p))] for p in P}
wip = {p: SA[('L2.E3.SALDO_WIP', pi(p))] for p in P}
stok_b = {b: SA[('L2.E3.STOK_IKUTAN_UNIT', 'b=' + b)] for b in B}
saldo_b = {b: SA[('L2.E3.SALDO_IKUTAN', 'b=' + b)] for b in B}
stok_m = {m: SA[('L2.E3.STOK_UNIT', 'm=' + m)] for m in ['bahan segar', 'kemasan']}
saldo_m = {m: SA[('L2.E3.SALDO_BAHAN', 'm=' + m)] for m in ['bahan segar', 'kemasan']}


def produksi(t, stok):
    """volume produksi bulan t dengan stok awal tertentu"""
    i = T.index(t); tb = T[min(i + 1, 2)]
    vp = {}
    for p in P:
        target = jual(p, tb) * v(L3 + 'HARI_STOK_JADI', pi(p), t) / HK[t]
        hapus = stok[p] * v(L3 + 'SUSUT_OPNAME', pi(p), t)
        vp[p] = max(0.0, jual(p, t) + target + hapus - stok[p]), hapus, target
    return vp


def massa(t, vp):
    inp = {}; rant = {}
    for p in P:
        for k, s in enumerate(S):
            pr = 1.0
            for s2 in S[k:]: pr *= rend(p, s2, t)
            rant[p, s] = vp[p] / pr
            inp[p, s] = rant[p, s] * lewat(p, s, t)
    return inp, rant


idx_inf = 1.0; idx_up = 1.0
for t in T:
    idx_inf *= 1 + v('L1.1.INFLASI', '', t); idx_up *= 1 + v('L1.1.NAIK_UPAH', '', t)
    hk = HK[t]; hkerja = hk - v('L1.1.HARI_LIBUR', '', t)
    i = T.index(t); tb = T[min(i + 1, 2)]
    print('=====', t, 'hari kerja', hkerja, 'idx infl %.6f idx upah %.4f' % (idx_inf, idx_up))
    pr = produksi(t, stok_j); vp = {p: pr[p][0] for p in P}
    for p in P: print('  %-22s jual %8.0f target %9.1f hapus %7.1f stok awal %8.0f -> PRODUKSI %10.2f (cabang MAKS: %s)' % (p, jual(p, t), pr[p][2], pr[p][1], stok_j[p], vp[p], 'nol' if vp[p] == 0 else 'positif'))
    inp, rant = massa(t, vp)
    jm = {s: sum(inp[p, s] * jm_unit(p, s, t) for p in P) for s in S}
    jo = {s: sum(inp[p, s] * jo_unit(p, s, t) for p in P) for s in S}
    util = {}; shift = {}; biaya_shift = 0
    for s in S:
        si = 's=' + s
        henti = v(L3 + 'HENTI_TAHAP', si, t)
        jps = hkerja * v('L2.E3.JAM_SHIFT', si, t) * v('L2.E3.LINI', si, t) * (1 - henti)
        jt = jps * v('L2.E3.SHIFT', si, t)
        util[s] = jm[s] / jt if jt else 0
        kur = max(0, jm[s] - jt); cad = v('L2.E3.SHIFT_CADANGAN', si, t)
        shift[s] = min(cad, math.ceil(kur / jps)) if cad and jps else 0
        biaya_shift += shift[s] * v('L2.E3.BIAYA_SHIFT_DASAR', si, t) * idx_up
        kap = (jt + shift[s] * jps) * v('L2.E3.KAP_JAM', si, t)
        print('  %-28s jam mesin %8.1f tersedia %8.1f util %.4f kurang %7.1f shift %d  kap.ef %10.0f masuk %10.0f  jam orang %8.1f' % (s, jm[s], jt, util[s], kur, shift[s], kap, sum(inp[p, s] for p in P), jo[s]))
    upen = max(util.values()); kapn = v(L3 + 'KAP_NORMAL_L3', '', t); fs = min(1, upen / kapn)
    print('  util penentu %.4f faktor serap %.4f (cabang %s); biaya shift %.0f' % (upen, fs, 'serap<1' if fs < 1 else 'serap=1', biaya_shift))
    # ikutan
    nrv = {b: v(L3 + 'HARGA_IKUTAN_L3', 'b=' + b, t) * (1 - v(L3 + 'BIAYA_OLAH_IKUTAN', 'b=' + b, t)) for b in B}
    vik = {b: sum(inp[p, s] * koef(p, b, s, t) for p in P for s in S) for b in B}
    # bulan berikut ikutan (produksi bulan berikut dihitung dari stok akhir bulan ini)
    stok_j_akhir = {p: stok_j[p] + vp[p] - jual(p, t) - pr[p][1] for p in P}
    if i < 2:
        pr2 = produksi(tb, stok_j_akhir); inp2, _ = massa(tb, {p: pr2[p][0] for p in P})
        vik2 = {b: sum(inp2[p, s] * koef(p, b, s, tb) for p in P for s in S) for b in B}
    else: vik2 = vik
    for b in B:
        tgt = vik2[b] * v('L2.E3.DIO_IKUTAN', 'b=' + b, t) / hk
        jl = max(0, stok_b[b] + vik[b] - tgt)
        print('  ikutan %-18s terbentuk %9.1f target %8.1f terjual %9.1f (cabang %s)' % (b, vik[b], tgt, jl, 'nol' if jl == 0 else 'positif'))
        stok_b[b] += vik[b] - jl
    # bahan
    pakai = {'bahan segar': sum(rant[p, S[0]] * v(L3 + 'RESEP_BAHAN', pi(p), t) for p in P) * (1 + v('L2.E3.SELISIH_PAKAI', 'm=bahan segar', t)),
             'kemasan': sum(vp[p] * (1 + v(L3 + 'SAK_RUSAK', pi(p), t)) / v(L3 + 'ISI_SAK', pi(p), t) for p in P) * (1 + v('L2.E3.SELISIH_PAKAI', 'm=kemasan', t))}
    if i < 2:
        pr2 = produksi(tb, stok_j_akhir); vp2 = {p: pr2[p][0] for p in P}; inp2, rant2 = massa(tb, vp2)
        pakai2 = {'bahan segar': sum(rant2[p, S[0]] * v(L3 + 'RESEP_BAHAN', pi(p), tb) for p in P) * 1.01,
                  'kemasan': sum(vp2[p] * (1 + v(L3 + 'SAK_RUSAK', pi(p), tb)) / v(L3 + 'ISI_SAK', pi(p), tb) for p in P) * 1.01}
    else: pakai2 = pakai
    for m in pakai:
        tgt = pakai2[m] * v('L2.E3.DIO_BAHAN', 'm=' + m, t) / hk
        beli = max(0, pakai[m] + tgt - stok_m[m])
        print('  bahan %-12s pakai %10.1f target %9.1f beli %10.1f (cabang %s)' % (m, pakai[m], tgt, beli, 'nol' if beli == 0 else 'positif'))
        stok_m[m] += beli - pakai[m]
    jmp = {p: sum(inp[p, s] * jm_unit(p, s, t) for s in S) for p in P}
    jop = {p: sum(inp[p, s] * jo_unit(p, s, t) for s in S) for p in P}
    print('  jam mesin per produk', {p[7:]: round(jmp[p], 1) for p in P}); print('  jam orang per produk', {p[7:]: round(jop[p], 1) for p in P})
    print('  rendemen kumulatif', {p[7:]: round(vp[p] / rant[p, S[0]], 4) for p in P})
    stok_j = stok_j_akhir
