"""Hitung tangan penulis kebijakan PRD-26 (bukan mesin): engine E2 + lapis khusus menurut KEBIJAKAN,
dari masukan/ apa adanya. Dipakai untuk memeriksa kalimat sendiri terhadap keluaran mesin lama di /tmp/p26
(diizinkan TAMBAHAN-KUNCI-G, Pelajaran gelombang 1), dan untuk memastikan tiap mutasi mengubah angka.

Pakai: python3 -I cek_hitung.py            -> banding dengan /tmp/p26/hasil.csv
       python3 -I cek_hitung.py --mutasi   -> dampak tiap saklar mutasi pada pos ringkas
"""
import csv, math, sys
D = '/home/claude/backtest/PRD-26/masukan/'
I = {}
for r in csv.DictReader(open(D + 'isian.csv', encoding='utf-8')):
    I.setdefault(r['id'], []).append(r)
SA = {}
for r in csv.DictReader(open(D + 'saldo_awal.csv', encoding='utf-8')):
    SA[(r['id'], r['indeks'])] = float(r['nilai'])


def v(i, idx='', per='2027-01', teks=False):
    best = None
    for r in I.get(i, []):
        if r['indeks'] == idx and r['periode'] in ('*', per):
            best = r['nilai']
            if r['periode'] == per:
                break
    if best is None:
        return '' if teks else 0.0
    try:
        return float(best)
    except ValueError:
        return best


P = ['kemasan karton lipat', 'label dan stiker', 'cetak komersial dan buku']
C = ['pelanggan merek dan korporasi', 'penerbit dan agen', 'instansi dan lembaga', 'daring']
S = ['pra-cetak dan plate', 'potong plano', 'cetak', 'finishing', 'uji dan kemas']
M = ['kertas dan karton', 'plate', 'tinta', 'film dan varnish', 'lem dan bahan finishing', 'jasa subkon', 'karton kemas']
J = ['listrik', 'gas']
K = ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK', 'JUAL', 'UMUM']
B = ['2027-01', '2027-02', '2027-03']
HK = {'2027-01': 31, '2027-02': 28, '2027-03': 31}
GRUP = {s: v('L3.PRD26.GRUP_STASIUN', f's={s}', teks=True) for s in S}
BASIS_UPAH = {s: v('L3.PRD26.BASIS_UPAH_L3', f's={s}', teks=True) for s in S}
POOLS = ['SDM tidak langsung', 'staf pabrik', 'penyusutan pabrik', 'listrik pabrik', 'air dan utilitas',
         'pemeliharaan mesin', 'pemeliharaan bangunan', 'rumah tangga pabrik', 'mutu dan sanitasi', 'asuransi pabrik']
BASIS_POOL = ['JO', 'JO', 'JM', 'JM', 'JM', 'JM', 'LUAS', 'JO', 'VOL', 'JM']


def hitung(mut=frozenset()):
    """Kembalikan dict hasil[(id, indeks, periode)] = nilai."""
    H = {}
    stok_fg = {p: SA[('L2.E2.STOK_JADI_UNIT', f'p={p}')] for p in P}
    saldo_fg = {p: SA[('L2.E2.SALDO_JADI', f'p={p}')] for p in P}
    wip = {p: SA[('L2.E2.SALDO_WIP', f'p={p}')] for p in P}
    stok_m = {m: SA[('L2.E2.STOK_UNIT', f'm={m}')] for m in M}
    saldo_m = {m: SA[('L2.E2.SALDO_BAHAN', f'm={m}')] for m in M}
    idx_i = 1.0; idx_u = 1.0
    # data per bulan yang dibutuhkan ke depan (jual dan pemakaian bulan berikut)
    jualp = {b: {p: sum(v('L2.E2.VOL_JUAL', f'p={p}|c={c}', b) for c in C) for p in P} for b in B}
    hasil_b = {}
    # ---- lapis khusus: angka per produk / stasiun (tetap)
    def up(p): return v('L3.PRD26.UP', f'p={p}')
    def ppj(p): return v('L3.PRD26.PCS_PER_JOB', f'p={p}')
    harga = {}
    for p in P:
        rev = v('L3.PRD26.REVISI_DITAGIH', f'p={p}') * v('L3.PRD26.TARIF_REVISI', f'p={p}') / ppj(p) if ppj(p) else 0
        if 'harga_tanpa_revisi' in mut: rev = 0
        harga[p] = v('L3.PRD26.HARGA_PCS', f'p={p}') + rev
    resep = {}
    for p in P:
        kertas = 1 / up(p) if up(p) else 0
        plate = (v('L3.PRD26.PLATE_PER_JOB', f'p={p}') + v('L3.PRD26.PLATE_ULANG', f'p={p}')) / ppj(p) if ppj(p) else 0
        if 'plate_tanpa_ulang' in mut: plate = v('L3.PRD26.PLATE_PER_JOB', f'p={p}') / ppj(p)
        tinta = v('L3.PRD26.TINTA_LEMBAR', f'p={p}') / up(p) if up(p) else 0
        if 'tinta_tanpa_up' in mut: tinta = v('L3.PRD26.TINTA_LEMBAR', f'p={p}')
        resep[p] = {'kertas dan karton': kertas, 'plate': plate, 'tinta': tinta,
                    'film dan varnish': v('L3.PRD26.FILM_PCS', f'p={p}'),
                    'lem dan bahan finishing': v('L3.PRD26.LEM_PCS', f'p={p}'),
                    'jasa subkon': v('L3.PRD26.SUBKON_PCS', f'p={p}'),
                    'karton kemas': v('L3.PRD26.KARTON_PCS', f'p={p}')}
    rej = {}; jmu = {}; jou = {}
    for p in P:
        for s in S:
            if GRUP[s] == 'CETAK':
                r = v('L3.PRD26.WASTE_MAKE_READY', f'p={p}') + (0 if 'waste_jalan_hilang' in mut else v('L3.PRD26.WASTE_JALAN', f'p={p}'))
                kp = 1 / up(p) if up(p) else 0
                lpj = v('L3.PRD26.LEMBAR_PER_JAM', f'p={p}')
                jm = (kp / lpj if lpj else 0) + (v('L3.PRD26.JAM_MR_JOB', f'p={p}') / ppj(p) if ppj(p) else 0)
                if 'mr_hilang' in mut: jm = kp / lpj
            elif GRUP[s] == 'QC':
                r = v('L3.PRD26.CETAK_ULANG_PCT', f'p={p}'); jm = 0
            else:
                r = v('L3.PRD26.REJECT_LAIN', f'p={p}|s={s}'); jm = v('L3.PRD26.JAM_MESIN_LAIN', f'p={p}|s={s}')
            rej[p, s] = r; jmu[p, s] = jm
            jou[p, s] = v('L3.PRD26.JAM_ORANG_STD', f'p={p}|s={s}')
    for p in P:
        H[('L3.PRD26.HARGA_JOB', f'p={p}', '*')] = harga[p]
        H[('L3.PRD26.JAM_MESIN_CETAK', f'p={p}', '*')] = jmu[p, 'cetak']
        H[('L3.PRD26.PLATE_PCS', f'p={p}', '*')] = resep[p]['plate']
        H[('L3.PRD26.WASTE_CETAK', f'p={p}', '*')] = rej[p, 'cetak']
    utang_thr = {k: SA.get(('L1.9.UTANG_THR', f'k={k}'), 0) for k in K}
    harga_aset = {}
    pakai_m_bln = {}
    # dua lintasan: lintasan pertama menghitung pemakaian per bulan untuk target stok bahan (bulan berikut)
    for lintas in (0, 1):
        stok_fg = {p: SA[('L2.E2.STOK_JADI_UNIT', f'p={p}')] for p in P}
        saldo_fg = {p: SA[('L2.E2.SALDO_JADI', f'p={p}')] for p in P}
        wip = {p: SA[('L2.E2.SALDO_WIP', f'p={p}')] for p in P}
        stok_m = {m: SA[('L2.E2.STOK_UNIT', f'm={m}')] for m in M}
        saldo_m = {m: SA[('L2.E2.SALDO_BAHAN', f'm={m}')] for m in M}
        idx_i = 1.0; idx_u = 1.0
        for t, b in enumerate(B):
            nb = B[min(t + 1, 2)]
            idx_i *= 1 + v('L1.1.INFLASI', '', b); idx_u *= 1 + v('L1.1.NAIK_UPAH', '', b)
            if 'shift_tanpa_indeks' in mut: pass
            hk = HK[b] - v('L1.1.HARI_LIBUR', '', b); hkal = HK[b]
            # penjualan
            kot = {}; net = {}; dis = {}; kla = {}; ret = {}
            for p in P:
                for c in C:
                    vol = v('L2.E2.VOL_JUAL', f'p={p}|c={c}', b)
                    kot[p, c] = vol * harga[p]
                    dis[p, c] = kot[p, c] * v('L3.PRD26.DISKON_KANAL', f'c={c}', b)
                    kla[p, c] = kot[p, c] * v('L2.E2.KLAIM_PCT', f'p={p}|c={c}', b)
                    ret[p, c] = (kot[p, c] - (0 if 'retur_dari_kotor' in mut else dis[p, c])) * v('L3.PRD26.RETUR_KANAL', f'p={p}|c={c}', b)
                    net[p, c] = kot[p, c] - dis[p, c] - kla[p, c] - ret[p, c]
            # barang jadi
            vp = {}; sfg_awal = dict(stok_fg)
            for p in P:
                tgt = jualp[nb][p] * v('L3.PRD26.HARI_FG', f'p={p}') / hkal
                vp[p] = max(0, jualp[b][p] + tgt - stok_fg[p])
                stok_fg[p] = stok_fg[p] + vp[p] - jualp[b][p]
            # alur unit
            inp = {}; out = {}; input_unit = {}
            for p in P:
                for k, s in enumerate(S):
                    f = 1
                    for s2 in S[k:]:
                        f *= 1 - rej[p, s2]
                    inp[p, s] = vp[p] / f
                    out[p, s] = inp[p, s] * (1 - rej[p, s])
                input_unit[p] = inp[p, S[0]]
            afal = {p: (input_unit[p] - (jualp[b][p] if 'afal_dari_jual' in mut else vp[p])) * v('L3.PRD26.AFAL_JUAL_PCT', f'p={p}') * v('L3.PRD26.NRV_AFAL', f'p={p}') for p in P}
            # kapasitas
            henti = {}; jt = {}; jps = {}; jm_s = {}; util = {}; shift = {}; biaya_shift = {}
            for s in S:
                sh, js, li = v('L3.PRD26.SHIFT_L3', f's={s}'), v('L3.PRD26.JAM_SHIFT_L3', f's={s}'), v('L3.PRD26.LINI_L3', f's={s}')
                kotor = hk * sh * js * li
                setup = v('L3.PRD26.SETUP_JAM', f's={s}') * (1 if 'setup_kali_hilang' in mut else v('L3.PRD26.SETUP_KALI', f's={s}'))
                henti[s] = v('L3.PRD26.HENTI_LAIN_PCT', f's={s}') + (setup / kotor if kotor else 0)
                jt[s] = kotor * (1 - henti[s]); jps[s] = hk * js * li * (1 - henti[s])
                jm_s[s] = sum(inp[p, s] * jmu[p, s] for p in P)
                kur = max(0, jm_s[s] - jt[s]); cad = v('L2.E2.SHIFT_CADANGAN', f's={s}')
                if cad and jps[s]:
                    x = kur / jps[s]
                    shift[s] = min(cad, x if 'shift_tanpa_bulat' in mut else math.ceil(x))
                else:
                    shift[s] = 0
                biaya_shift[s] = shift[s] * v('L2.E2.BIAYA_SHIFT_DASAR', f's={s}') * (1 if 'shift_tanpa_indeks' in mut else idx_u)
                if 'util_dengan_shift' in mut:
                    util[s] = jm_s[s] / (jt[s] + shift[s] * jps[s]) if jt[s] else 0
                else:
                    util[s] = jm_s[s] / jt[s] if jt[s] else 0
            upen = max(util.values())
            fs = upen / v('L3.PRD26.UTIL_NORMAL') if 'serap_tanpa_batas' in mut else min(1, upen / v('L3.PRD26.UTIL_NORMAL'))
            jm_p = {p: sum(inp[p, s] * jmu[p, s] for s in S) for p in P}
            jo_p = {p: sum(inp[p, s] * jou[p, s] for s in S) for p in P}
            # bahan
            pakai = {}
            for p in P:
                for m in M:
                    basis = v('L2.E2.BASIS_PAKAI', f'm={m}', teks=True)
                    if basis == 'BAGUS':
                        q = input_unit[p] if 'bagus_dari_input' in mut else vp[p]
                    elif basis == 'PROSES':
                        st = [s for s in S if v('L2.E2.STASIUN_PROSES', f's={s}', teks=True) == 'YA']
                        q = sum((inp if 'proses_dari_masuk' in mut else out)[p, s] for s in st)
                    else:
                        q = input_unit[p] * (1 if 'rework_hilang' in mut else (1 - v('L3.PRD26.REWORK_L3', f'p={p}')))
                    pakai[p, m] = resep[p][m] * q * (1 + v('L3.PRD26.SELISIH_PAKAI_STD', f'm={m}'))
            pm = {m: sum(pakai[p, m] for p in P) for m in M}
            pakai_m_bln[b] = pm if lintas == 0 else pakai_m_bln[b]
            beli = {}; hr = {}; bbahan = {}
            for m in M:
                pm_next = pakai_m_bln.get(nb, pm) if 'target_bahan_bulan_ini' not in mut else pm
                tgt_m = (pm_next[m]) * v('L3.PRD26.HARI_STOK', f'm={m}') / hkal
                bu = max(0, pm[m] + tgt_m - stok_m[m])
                hb = v('L3.PRD26.HARGA_BAHAN_L3', f'm={m}', b)
                beli[m] = bu * hb
                den = stok_m[m] + bu
                hr[m] = (saldo_m[m] + beli[m]) / den if den else 0
                stok_m[m] = stok_m[m] + bu - pm[m]
                saldo_m[m] = saldo_m[m] + beli[m] - pm[m] * hr[m]
            for p in P:
                bbahan[p] = sum(pakai[p, m] * hr[m] for m in M)
            # energi
            en = {}
            for p in P:
                en[p] = sum((inp if 'energi_unit_masuk' in mut else out)[p, s] * v('L3.PRD26.ENERGI_STD', f'p={p}|s={s}|j={j}') * v('L3.PRD26.HARGA_ENERGI_L3', f'j={j}')
                            for s in S for j in J) * idx_i
            # SDM
            sdm = {}; gaji = {}
            upah_var = (sum(inp[p, s] * jou[p, s] for p in P for s in S if BASIS_UPAH[s] == 'JAM') * v('L1.9.TARIF_JAM_HARIAN')
                        + sum((inp if 'borong_unit_masuk' in mut else out)[p, s] * v('L3.PRD26.TARIF_BORONG_L3', f's={s}') for p in P for s in S if BASIS_UPAH[s] == 'BORONG')) * idx_u
            upah_var_p = {p: (sum(inp[p, s] * jou[p, s] for s in S if BASIS_UPAH[s] == 'JAM') * v('L1.9.TARIF_JAM_HARIAN')
                              + sum((inp if 'borong_unit_masuk' in mut else out)[p, s] * v('L3.PRD26.TARIF_BORONG_L3', f's={s}') for s in S if BASIS_UPAH[s] == 'BORONG')) * idx_u for p in P}
            if_upah = upah_var + (0 if 'shift_tidak_lewat_upah' in mut else sum(biaya_shift.values()))
            for k in K:
                du = (v('L1.9.GAJI_POKOK', f'k={k}') + v('L1.9.TUNJANGAN', f'k={k}')) * idx_u
                hc = v('L1.9.HC_DASAR', f'k={k}')
                g = hc * du * (1 + v('L1.9.LEMBUR_PCT', f'k={k}'))
                thr = hc * du * v('L1.9.FAKTOR_THR', f'k={k}') / 12
                bon = hc * du * v('L1.9.FAKTOR_BONUS', f'k={k}') / 12
                bp = 0
                for prog in ['KES', 'JHT', 'JKK', 'JKM', 'JP']:
                    bt = v(f'L1.9.BATAS_{prog}')
                    bp += hc * (min(du, bt) if bt else du) * v(f'L1.9.TARIF_{prog}')
                sdm[k] = g + (if_upah if k == 'LANGSUNG' else 0) + thr + bon + bp
            # penyusutan PABRIK
            peny_pabrik = 0
            for a in ['mesin cetak offset dan CTP', 'mesin potong dan finishing', 'mesin pons otomatis baru']:
                ha = v('L1.11.HARGA_AWAL', f'a={a}')
                if a == 'mesin pons otomatis baru':
                    ha = 500000000 if b >= '2027-02' else 0
                if ha:
                    peny_pabrik += (ha - v('L1.11.NILAI_SISA', f'a={a}')) / v('L1.11.UMUR', f'a={a}')
            r12 = 0.12 / 12; n = 24; a_ = 12000000
            rou = a_ * (1 - (1 + r12) ** -n) / r12 * (1 + r12)
            peny_rou = rou / n if b >= '2027-02' else 0
            # pool
            jm_tot = sum(jm_p.values())
            dasar = {'listrik pabrik': v('L2.E2.POOL_LISTRIK_DASAR'), 'air dan utilitas': v('L2.E2.POOL_AIR_DASAR'),
                     'pemeliharaan mesin': v('L2.E2.POOL_PEML_MESIN_DASAR'), 'pemeliharaan bangunan': v('L2.E2.POOL_PEML_BANG_DASAR'),
                     'rumah tangga pabrik': v('L2.E2.POOL_RT_PABRIK_DASAR'), 'mutu dan sanitasi': v('L2.E2.POOL_MUTU_DASAR'),
                     'asuransi pabrik': v('L2.E2.POOL_ASURANSI_PABRIK_DASAR')}
            tarif = {'listrik pabrik': v('L2.E2.POOL_LISTRIK_TARIF'), 'air dan utilitas': v('L2.E2.POOL_AIR_TARIF'),
                     'pemeliharaan mesin': v('L2.E2.POOL_PEML_MESIN_TARIF')}
            basis_gerak = jm_tot if 'tarif_listrik_jam_orang' not in mut else sum(jo_p.values())
            gerak = {g: tarif[g] * (basis_gerak if g == 'listrik pabrik' else jm_tot) * idx_i for g in tarif}
            nilai = {'SDM tidak langsung': sdm['TIDAK_LANGSUNG'], 'staf pabrik': sdm['STAF_PABRIK'],
                     'penyusutan pabrik': peny_pabrik + peny_rou}
            for g in dasar:
                nilai[g] = dasar[g] * idx_i
            if 'gerak_ikut_pool' in mut: nilai['pemeliharaan mesin'] += gerak['pemeliharaan mesin']
            pool_tunai = sum(dasar[g] * idx_i for g in dasar) + sum(gerak.values())
            idle = 0; ovh = {p: 0.0 for p in P}
            for g, bs in zip(POOLS, BASIS_POOL):
                var = nilai[g] * v('L3.PRD26.POOL_VAR_L3', f'g={g}')
                tet = nilai[g] - var
                ser = tet * fs
                idle += tet - ser
                drv = {p: {'JO': jo_p[p], 'JM': jm_p[p], 'LUAS': v('L2.E2.LUAS_PRODUK', f'p={p}'), 'VOL': vp[p]}[bs] for p in P}
                tot = sum(drv.values())
                if tot:
                    for p in P: ovh[p] += (var + ser) * drv[p] / tot
                else:
                    idle += var + ser
            if 'gerak_tidak_ke_produk' not in mut:
                for p in P: ovh[p] += sum(gerak.values()) * jm_p[p] / jm_tot
            # upah langsung per produk
            shift_p = {p: sum(biaya_shift[s] * inp[p, s] * (jou[p, s] / sum(inp[q, s] * jou[q, s] for q in P) if 'shift_jam_orang' in mut else jmu[p, s] / jm_s[s]) for s in S if jm_s[s]) for p in P}
            sisa = sdm['LANGSUNG'] - if_upah
            basis_sisa = jm_p if 'sisa_jam_mesin' in mut else jo_p
            upah_p = {p: upah_var_p[p] + shift_p[p] + sisa * basis_sisa[p] / sum(basis_sisa.values()) for p in P}
            # biaya produk
            bprod = {p: bbahan[p] + upah_p[p] + en[p] + ovh[p] for p in P}
            hpp = {}; hppu = {}
            for p in P:
                w = bprod[p] * v('L3.PRD26.HARI_BDP', f'p={p}') / hkal
                selesai = bprod[p] + wip[p] - w
                den = sfg_awal[p] + vp[p]
                hppu[p] = (saldo_fg[p] + selesai) / den if den else 0
                hpp[p] = jualp[b][p] * hppu[p]
                saldo_fg[p] = saldo_fg[p] + selesai - hpp[p]
                wip[p] = w
            if lintas == 1:
                R = H
                for p in P:
                    R[('L2.E2.VOL_PROD', f'p={p}', b)] = vp[p]
                    R[('L2.E2.INPUT_UNIT', f'p={p}', b)] = input_unit[p]
                    R[('L2.E2.STOK_JADI_UNIT', f'p={p}', b)] = stok_fg[p]
                    R[('L2.E2.JAM_MESIN_P', f'p={p}', b)] = jm_p[p]
                    R[('L2.E2.JAM_ORANG_P', f'p={p}', b)] = jo_p[p]
                    R[('L2.E2.SHIFT_PRODUK', f'p={p}', b)] = shift_p[p]
                    R[('L2.E2.PDPT_GRADE2', f'p={p}', b)] = afal[p]
                    R[('L2.E2.UPAH_VAR_PRODUK', f'p={p}', b)] = upah_var_p[p]
                    R[('L2.E2.UPAH_PRODUK', f'p={p}', b)] = upah_p[p]
                    R[('L2.E2.ENERGI', f'p={p}', b)] = en[p]
                    R[('L2.E2.OVH_PRODUK', f'p={p}', b)] = ovh[p]
                    R[('L2.E2.BIAYA_PROD', f'p={p}', b)] = bprod[p]
                    R[('L2.E2.SALDO_WIP', f'p={p}', b)] = wip[p]
                    R[('L2.E2.HPP_UNIT', f'p={p}', b)] = hppu[p]
                    R[('L2.E2.HPP', f'p={p}', b)] = hpp[p]
                    R[('L2.E2.SALDO_JADI', f'p={p}', b)] = saldo_fg[p]
                    for s in S:
                        R[('L2.E2.INPUT_STASIUN', f'p={p}|s={s}', b)] = inp[p, s]
                        R[('L2.E2.OUTPUT_STASIUN', f'p={p}|s={s}', b)] = out[p, s]
                    for c in C:
                        R[('L2.E2.PDPT_KOTOR', f'p={p}|c={c}', b)] = kot[p, c]
                        R[('L2.E2.PDPT_NETO', f'p={p}|c={c}', b)] = net[p, c]
                for s in S:
                    R[('L2.E2.JAM_TERSEDIA', f's={s}', b)] = jt[s]
                    R[('L2.E2.JAM_MESIN', f's={s}', b)] = jm_s[s]
                    R[('L2.E2.SHIFT_AKTIF', f's={s}', b)] = shift[s]
                    R[('L2.E2.BIAYA_SHIFT', f's={s}', b)] = biaya_shift[s]
                    R[('L3.PRD26.HENTI_TOTAL', f's={s}', b)] = henti[s]
                for m in M:
                    R[('L2.E2.PAKAI_M', f'm={m}', b)] = pm[m]
                    R[('L2.E2.BELI_RP', f'm={m}', b)] = beli[m]
                    R[('L2.E2.HARGA_RATA', f'm={m}', b)] = hr[m]
                    R[('L2.E2.SALDO_BAHAN', f'm={m}', b)] = saldo_m[m]
                for g in POOLS:
                    R[('L2.E2.POOL_NILAI', f'g={g}', b)] = nilai[g]
                R[('L2.E2.UTIL_PENENTU', '', b)] = upen
                R[('L2.E2.FAKTOR_SERAP', '', b)] = fs
                R[('L2.E2.IDLE', '', b)] = idle
                R[('L2.E2.UPAH_VARIABEL', '', b)] = upah_var
                R[('L2.E2.IF_UPAH_VARIABEL', '', b)] = if_upah
                R[('L2.E2.POOL_LISTRIK_GERAK', '', b)] = gerak['listrik pabrik']
                R[('L2.E2.POOL_AIR_GERAK', '', b)] = gerak['air dan utilitas']
                R[('L2.E2.POOL_PEML_MESIN_GERAK', '', b)] = gerak['pemeliharaan mesin']
                R[('L2.E2.IF_OVH_TUNAI', '', b)] = pool_tunai + sum(en.values())
                R[('ringkas.pendapatan', '', b)] = sum(net.values()) + sum(afal.values())
                R[('ringkas.hpp', '', b)] = sum(hpp.values()) + idle
                R[('ringkas.persediaan', '', b)] = sum(saldo_m.values()) + sum(wip.values()) + sum(saldo_fg.values())
                R[('ringkas.beli', '', b)] = sum(beli.values())
                R[('ringkas.upah_if', '', b)] = if_upah
    return H


def banding():
    ref = {}
    for r in csv.DictReader(open('/tmp/p26/hasil.csv', encoding='utf-8')):
        ref[(r['id'], r['indeks'], r['periode'])] = r['nilai']
    H = hitung()
    beda = 0; n = 0
    for (i, idx, per), x in sorted(H.items()):
        if i.startswith('ringkas'): continue
        pers = B if per == '*' else [per]
        for pp in pers:
            y = ref.get((i, idx.replace('|', '|'), pp))
            if y is None:
                print('tidak ada di mesin:', i, idx, pp); continue
            y = float(y) if y not in ('',) else 0.0
            n += 1
            if abs(x - y) > 1e-6 * max(1, abs(y)):
                beda += 1; print('BEDA', i, idx, pp, x, y)
    print(f'dibanding {n} sel, beda {beda}')


def mutasi():
    base = hitung()
    for sak in ['harga_tanpa_revisi', 'tinta_tanpa_up', 'plate_tanpa_ulang', 'waste_jalan_hilang', 'mr_hilang', 'bagus_dari_input', 'retur_dari_kotor', 'afal_dari_jual',
                'setup_kali_hilang', 'shift_tanpa_bulat', 'shift_tanpa_indeks', 'util_dengan_shift', 'serap_tanpa_batas',
                'proses_dari_masuk', 'rework_hilang', 'target_bahan_bulan_ini', 'energi_unit_masuk', 'borong_unit_masuk',
                'shift_tidak_lewat_upah', 'tarif_listrik_jam_orang', 'gerak_ikut_pool', 'gerak_tidak_ke_produk',
                'shift_jam_orang', 'sisa_jam_mesin']:
        H = hitung(frozenset([sak]))
        d = []
        for b in B:
            d.append(' '.join(f"{k[8:]}={H[(k, '', b)] - base[(k, '', b)]:+.0f}" for k in ['ringkas.pendapatan', 'ringkas.hpp', 'ringkas.persediaan', 'ringkas.upah_if']))
        print(f'{sak:24}', ' | '.join(d))


if __name__ == '__main__':
    mutasi() if '--mutasi' in sys.argv else banding()
