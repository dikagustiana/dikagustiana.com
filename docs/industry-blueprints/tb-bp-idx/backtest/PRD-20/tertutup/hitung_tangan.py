"""Hitung tangan PRD-20 menurut KEBIJAKAN.md (penulis kebijakan), untuk memeriksa kalimat sendiri terhadap keluaran mesin lama
/tmp/p20 (dibuat 20 Des 02:26, sesudah registry dibangun ulang 20 Des 01:31); sejak revisi 11 terhadap /tmp/s7/f/PRD-20. Mesin hitung tidak dijalankan.
Hitungan: kedua engine (E3 kayu olahan, E2 mebel), tautan transfer lapis khusus, lapis umum yang dipakai engine (SDM, penyusutan
pabrik), ekspor ke lapis umum, dan pos lapis umum yang bergantung pada aliran antar-engine.
hitung(M) menerima himpunan nama mutasi (lihat bukti_mutasi.py) untuk menghitung ulang dengan satu kebijakan diubah."""
import csv, math
D = '/home/claude/backtest/PRD-20/'
P = ['2027-01', '2027-02', '2027-03']
HK = [31, 28, 31]
_I = {}
for r in csv.DictReader(open(D + 'masukan/isian.csv', encoding='utf-8')):
    _I.setdefault((r['id'], r['indeks']), {})[r['periode']] = r['nilai']


def I(i, idx='', t=0, angka=True):
    d = _I.get((i, idx))
    if d is None: return 0.0 if angka else ''
    v = d.get(P[t], d.get('*'))
    if v is None: return 0.0 if angka else ''
    return float(v) if angka else v


SA = {(r['id'], r['indeks']): float(r['nilai']) for r in csv.DictReader(open(D + 'masukan/saldo_awal.csv', encoding='utf-8'))}
def S(i, idx=''): return SA.get((i, idx), 0.0)


PAPAN = 'papan kayu kering'
LUAR, TRF = 'penjualan kayu olahan ke pihak luar', 'transfer ke produksi mebel'
K3 = [LUAR, TRF]
P3 = [PAPAN]
S3 = ['penggergajian', 'pengeringan kiln']
M3 = ['kayu bulat', 'bahan penolong penggergajian']
J3 = ['listrik', 'panas boiler']
SEB = 'sebetan dan serbuk'
K2 = ['ekspor per kontainer', 'pembeli lokal dan toko mebel', 'proyek dan institusi']
P2 = ['mebel ruang makan', 'mebel ruang tidur', 'lemari dan rak']
S2 = ['komponen', 'perakitan', 'ampelas dan finishing', 'kemas']
M2 = [PAPAN, 'hardware dan fitting', 'lem', 'cat dan bahan finishing', 'amplas dan thinner', 'kemasan dan karton mebel']
J2 = ['listrik', 'udara tekan']
KL1 = [LUAR, TRF] + K2
KEL = ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK', 'JUAL', 'UMUM']
POOLNAMA = ['SDM tidak langsung', 'staf pabrik', 'penyusutan pabrik', 'listrik pabrik', 'air dan utilitas', 'pemeliharaan mesin',
            'pemeliharaan bangunan', 'rumah tangga pabrik', 'mutu dan laboratorium', 'asuransi pabrik']
BASIS = ['JO', 'JO', 'JM', 'JM', 'JM', 'JM', 'LUAS', 'JO', 'VOL', 'JM']


def hitung(M=frozenset()):
    R = {}
    def put(i, idx, t, v): R.setdefault((i, idx), [0.0, 0.0, 0.0])[t] = v
    g = lambda i, idx, t: R[(i, idx)][t]
    idx_infl = []; x = 1.0
    for t in range(3): x *= 1 + I('L1.1.INFLASI', '', t); idx_infl.append(x)
    idx_upah = []; x = 1.0
    for t in range(3): x *= 1 + I('L1.1.NAIK_UPAH', '', t); idx_upah.append(x)
    HKJ = [HK[t] - I('L1.1.HARI_LIBUR', '', t) for t in range(3)]
    ps = {'E3': I('L3.PRD20.PORSI_BERSAMA_E3'), 'E2': I('L3.PRD20.PORSI_BERSAMA_E2')}
    if 'porsi bersama E2 dipakai di E3' in M: ps['E3'] = ps['E2']
    tjh = I('L1.9.TARIF_JAM_HARIAN')

    # ---------- lapis umum: penyusutan pabrik (K-62, K-64) ----------
    peny_pabrik = []
    r_ = 0.12 / 12; n_ = 24
    rou = 40000000 * (1 - (1 + r_) ** -n_) / r_ * (1 + r_)
    for t in range(3):
        v = 14000000000 / 180
        if t >= 1: v += (650000000 + 400000000 - 100000000) / 120
        if t >= 1: v += rou / 24
        peny_pabrik.append(v)

    # ---------- E2: volume, rencana produksi, rute, jam (tidak bergantung harga) ----------
    E = {'E3': {}, 'E2': {}}
    e = E['E2']
    e['vol'] = {}
    for t in range(3):
        for p in P2:
            for c in K2:
                e['vol'].setdefault((p, c), [0] * 3)[t] = I('L2.E2.VOL_JUAL', f'p={p}|c={c}', t)
    e['volp'] = {p: [sum(e['vol'][(p, c)][t] for c in K2) for t in range(3)] for p in P2}

    def rencana(eng, PR):
        e = E[eng]; dio = {p: I(f'L2.{eng}.DIO_JADI', f'p={p}') for p in PR}
        stok = {p: S(f'L2.{eng}.STOK_JADI_UNIT', f'p={p}') for p in PR}
        e['volprod'] = {p: [0] * 3 for p in PR}; e['stokawal'] = {p: [0] * 3 for p in PR}
        for t in range(3):
            for p in PR:
                nxt = e['volp'][p][min(t + 1, 2)]
                target = nxt * dio[p] / HK[t]
                vp = max(0.0, e['volp'][p][t] + target - stok[p])
                e['stokawal'][p][t] = stok[p]; e['volprod'][p][t] = vp
                stok[p] = stok[p] + vp - e['volp'][p][t]
                put(f'L2.{eng}.VOL_PROD', f'p={p}', t, vp); put(f'L2.{eng}.STOK_JADI_UNIT', f'p={p}', t, stok[p])
                put(f'L2.{eng}.STOK_JADI_TARGET', f'p={p}', t, target)
    rencana('E2', P2)

    def rej2(p, s):
        if s == 'komponen': return I('L3.PRD20.REJECT_KOMPONEN', f'p={p}')
        if s == 'perakitan': return I('L3.PRD20.REJECT_RAKIT', f'p={p}')
        if s == 'ampelas dan finishing': return I('L3.PRD20.REJECT_FINISH', f'p={p}')
        return 0.0
    def rend3(p, s):
        if s == 'penggergajian': return I('L3.PRD20.REND_GERGAJI', f'p={p}')
        return 1 - I('L3.PRD20.SUSUT_KILN', f'p={p}')

    def alur(eng, PR, ST):
        e = E[eng]; e['inp'] = {}; e['outp'] = {}; e['input_unit'] = {p: [0] * 3 for p in PR}
        for t in range(3):
            for p in PR:
                for k, s in enumerate(ST):
                    f = 1.0
                    for s2 in ST[k:]: f *= rend3(p, s2) if eng == 'E3' else (1 - rej2(p, s2))
                    inp = e['volprod'][p][t] / f
                    if k == 0: e['input_unit'][p][t] = inp
                    o = inp * (rend3(p, s) if eng == 'E3' else (1 - rej2(p, s)))
                    e['inp'].setdefault((p, s), [0] * 3)[t] = inp; e['outp'].setdefault((p, s), [0] * 3)[t] = o
                    put(f'L2.{eng}.INPUT_STASIUN', f'p={p}|s={s}', t, inp); put(f'L2.{eng}.OUTPUT_STASIUN', f'p={p}|s={s}', t, o)
                put(f'L2.{eng}.INPUT_UNIT', f'p={p}', t, e['input_unit'][p][t])
    alur('E2', P2, S2)

    def jm_unit(eng, p, s):
        if eng == 'E3': return I('L3.PRD20.JAM_GERGAJI' if s == 'penggergajian' else 'L3.PRD20.JAM_KILN_M3', f'p={p}')
        if s == 'komponen': return I('L3.PRD20.JAM_MESIN_KOMP', f'p={p}')
        return I('L2.E2.JAM_MESIN_UNIT', f'p={p}|s={s}')
    def jo_unit(eng, p, s):
        if eng == 'E3': return I('L3.PRD20.JAM_ORANG_E3', f'p={p}|s={s}')
        if s == 'komponen': return I('L3.PRD20.JAM_KOMPONEN', f'p={p}')
        if s == 'perakitan': return I('L3.PRD20.JAM_RAKIT', f'p={p}')
        if s == 'ampelas dan finishing':
            ul = 0.0 if 'ulang finishing tidak menambah jam' in M else I('L3.PRD20.FINISH_ULANG', f'p={p}')
            return I('L3.PRD20.JAM_FINISH_DASAR', f'p={p}') * (1 + ul)
        return I('L3.PRD20.JAM_KEMAS_E2', f'p={p}')
    def basis(eng, s):
        if eng == 'E2' and s == 'perakitan': return I('L3.PRD20.BASIS_UPAH_RAKIT', '', 0, False)
        return I(f'L2.{eng}.BASIS_UPAH', f's={s}', 0, False)
    def tarif_bor(eng, s):
        if eng == 'E2' and s == 'perakitan': return I('L3.PRD20.TARIF_BORONG_RAKIT')
        return I(f'L2.{eng}.TARIF_BORONG', f's={s}')

    def jam(eng, PR, ST):
        e = E[eng]
        e['jm_ps'] = {(p, s): [e['inp'][(p, s)][t] * jm_unit(eng, p, s) for t in range(3)] for p in PR for s in ST}
        e['jo_ps'] = {(p, s): [e['inp'][(p, s)][t] * jo_unit(eng, p, s) for t in range(3)] for p in PR for s in ST}
        e['jm_s'] = {s: [sum(e['jm_ps'][(p, s)][t] for p in PR) for t in range(3)] for s in ST}
        e['jo_s'] = {s: [sum(e['jo_ps'][(p, s)][t] for p in PR) for t in range(3)] for s in ST}
        e['jm_p'] = {p: [sum(e['jm_ps'][(p, s)][t] for s in ST) for t in range(3)] for p in PR}
        e['jo_p'] = {p: [sum(e['jo_ps'][(p, s)][t] for s in ST) for t in range(3)] for p in PR}
        e['util'] = {}; e['bshift'] = {}
        for s in ST:
            for t in range(3):
                sh, js, ln, hn = (I(f'L2.{eng}.{n}', f's={s}') for n in ('SHIFT', 'JAM_SHIFT', 'LINI', 'HENTI_PCT'))
                ter = HKJ[t] * sh * js * ln * (1 - hn)
                u = e['jm_s'][s][t] / ter if ter else 0.0
                per = HKJ[t] * js * ln * (1 - hn)
                kur = max(0.0, e['jm_s'][s][t] - ter)
                cad = I(f'L2.{eng}.SHIFT_CADANGAN', f's={s}')
                if 'shift tanpa pembulatan' in M and eng == 'E2': aktif = min(cad, kur / per) if (cad and per) else 0
                else: aktif = min(cad, math.ceil(kur / per - 1e-12)) if (cad and per) else 0
                b = aktif * I(f'L2.{eng}.BIAYA_SHIFT_DASAR', f's={s}') * idx_upah[t]
                if 'biaya shift tanpa indeks upah' in M and eng == 'E2': b = aktif * I(f'L2.{eng}.BIAYA_SHIFT_DASAR', f's={s}')
                e['util'].setdefault(s, [0] * 3)[t] = u; e['bshift'].setdefault(s, [0] * 3)[t] = b
                put(f'L2.{eng}.JAM_TERSEDIA', f's={s}', t, ter); put(f'L2.{eng}.JAM_MESIN', f's={s}', t, e['jm_s'][s][t]); put(f'L2.{eng}.UTILISASI', f's={s}', t, u)
                put(f'L2.{eng}.SHIFT_AKTIF', f's={s}', t, aktif); put(f'L2.{eng}.BIAYA_SHIFT', f's={s}', t, b)
                put(f'L2.{eng}.JAM_ORANG', f's={s}', t, e['jo_s'][s][t])
        e['upen'] = [max(e['util'][s][t] for s in ST) for t in range(3)]
        for t in range(3): put(f'L2.{eng}.UTIL_PENENTU', '', t, e['upen'][t])
        for p in PR:
            for t in range(3): put(f'L2.{eng}.JAM_MESIN_P', f'p={p}', t, e['jm_p'][p][t]); put(f'L2.{eng}.JAM_ORANG_P', f'p={p}', t, e['jo_p'][p][t])
        uv = []
        for t in range(3):
            jj = sum(e['jo_s'][s][t] for s in ST if basis(eng, s) == 'JAM')
            src = e['inp'] if ('borongan dari unit masuk' in M and eng == 'E2') or ('borongan gergaji dari unit masuk' in M and eng == 'E3') else e['outp']
            bor = sum(sum(src[(p, s)][t] for p in PR) * tarif_bor(eng, s) for s in ST if basis(eng, s) == 'BORONG')
            uv.append((jj * tjh + bor) * idx_upah[t]); put(f'L2.{eng}.UPAH_VARIABEL', '', t, uv[t])
        e['uv'] = uv
        e['if_uv'] = [uv[t] + sum(e['bshift'][s][t] for s in ST) for t in range(3)]
        if 'shift E2 tidak dikirim ke lapis umum' in M and eng == 'E2': e['if_uv'] = uv[:]
        for t in range(3): put(f'L2.{eng}.IF_UPAH_VARIABEL', '', t, e['if_uv'][t])
    jam('E2', P2, S2)

    # ---------- E2: pemakaian bahan dan pembelian satuan (menentukan volume transfer) ----------
    def resep2(p, m):
        if m == PAPAN: return I('L3.PRD20.M3_BERSIH', f'p={p}') * (1 if 'faktor sisa diabaikan' in M else I('L3.PRD20.FAKTOR_SISA', f'p={p}'))
        if m == 'cat dan bahan finishing':
            return I('L3.PRD20.CAT_UNIT', f'p={p}') * (1 + (0 if 'ulang finishing tidak menambah cat' in M else I('L3.PRD20.FINISH_ULANG', f'p={p}')))
        rid = {'hardware dan fitting': 'HARDWARE_UNIT', 'lem': 'LEM_UNIT', 'amplas dan thinner': 'AMPLAS_UNIT', 'kemasan dan karton mebel': 'KEMASAN_MEBEL'}[m]
        return I('L3.PRD20.' + rid, f'p={p}')
    sel2 = lambda m: I('L3.PRD20.SELISIH_KAYU') if m == PAPAN else 0.0
    rw2 = {p: (0.0 if 'daur reject tidak mengurangi bahan' in M else I('L3.PRD20.DAUR_REJECT_E2', f'p={p}')) for p in P2}
    pakai2 = {}
    for t in range(3):
        for p in P2:
            for m in M2:
                std = e['input_unit'][p][t] * resep2(p, m) * (1 - rw2[p])
                pakai2.setdefault((p, m), [0] * 3)[t] = std * (1 + sel2(m))
    pakai2_m = {m: [sum(pakai2[(p, m)][t] for p in P2) for t in range(3)] for m in M2}
    beli2_u = {}; stok2_awal = {}
    for m in M2:
        stok = S('L2.E2.STOK_UNIT', f'm={m}'); dio = I('L3.PRD20.HARI_STOK_E2', f'm={m}')
        for t in range(3):
            tgt = pakai2_m[m][min(t + 1, 2)] * dio / HK[t]
            bu = max(0.0, pakai2_m[m][t] + tgt - stok)
            stok2_awal.setdefault(m, [0] * 3)[t] = stok
            stok = stok + bu - pakai2_m[m][t]
            beli2_u.setdefault(m, [0] * 3)[t] = bu
            put('L2.E2.PAKAI_M', f'm={m}', t, pakai2_m[m][t]); put('L2.E2.BELI_UNIT', f'm={m}', t, bu); put('L2.E2.STOK_UNIT', f'm={m}', t, stok)
    for p in P2:
        for t in range(3): put('L3.PRD20.BOM_KOTOR', f'p={p}', t, resep2(p, PAPAN)); put('L3.PRD20.CAT_TOTAL', f'p={p}', t, resep2(p, 'cat dan bahan finishing'))

    # ---------- E3: volume (transfer = pembelian papan E2), rencana, alur, jam ----------
    e3 = E['E3']
    e3['vol'] = {(PAPAN, LUAR): [I('L2.E3.VOL_JUAL', f'p={PAPAN}|c={LUAR}', t) for t in range(3)],
                 (PAPAN, TRF): [beli2_u[PAPAN][t] for t in range(3)]}
    if 'transfer memakai pemakaian papan' in M: e3['vol'][(PAPAN, TRF)] = [pakai2_m[PAPAN][t] for t in range(3)]
    for t in range(3): put('L3.PRD20.TRANSFER_VOL', '', t, e3['vol'][(PAPAN, TRF)][t])
    e3['volp'] = {PAPAN: [e3['vol'][(PAPAN, LUAR)][t] + e3['vol'][(PAPAN, TRF)][t] for t in range(3)]}
    rencana('E3', P3)
    alur('E3', P3, S3)
    jam('E3', P3, S3)

    # ---------- lapis umum SDM (K-50 sampai K-58) ----------
    sdm = {k: [0] * 3 for k in KEL}
    for t in range(3):
        for k in KEL:
            hc = I('L1.9.HC_DASAR', f'k={k}'); dasar = (I('L1.9.GAJI_POKOK', f'k={k}') + I('L1.9.TUNJANGAN', f'k={k}')) * idx_upah[t]
            gaji = hc * dasar * (1 + I('L1.9.LEMBUR_PCT', f'k={k}'))
            harian = E['E3']['if_uv'][t] + E['E2']['if_uv'][t] if k == 'LANGSUNG' else 0.0
            thr = hc * dasar * I('L1.9.FAKTOR_THR', f'k={k}') / 12; bonus = hc * dasar * I('L1.9.FAKTOR_BONUS', f'k={k}') / 12
            bp = hc * (min(dasar, 12000000) * 0.04 + dasar * 0.037 + dasar * 0.0024 + dasar * 0.003 + min(dasar, 10000000) * 0.02)
            sdm[k][t] = gaji + harian + thr + bonus + bp
            put('L1.9.BIAYA_SDM', f'k={k}', t, sdm[k][t]); put('L1.9.UPAH_HARIAN', f'k={k}', t, harian)

    # ---------- biaya kedua engine: E3 dulu (harga transfer = biaya per m3 papan), lalu E2 ----------
    for eng, PR, ST, KN, MM, JJ in (('E3', P3, S3, K3, M3, J3), ('E2', P2, S2, K2, M2, J2)):
        e = E[eng]; pse = ps[eng]
        # bahan
        if eng == 'E3':
            pakai = {}
            for t in range(3):
                for p in PR:
                    for m in MM:
                        std = e['input_unit'][p][t] * I('L2.E3.RESEP_MASUK', f'p={p}|m={m}')
                        pakai.setdefault((p, m), [0] * 3)[t] = std * (1 + I('L2.E3.SELISIH_PAKAI', f'm={m}'))
            pakai_m = {m: [sum(pakai[(p, m)][t] for p in PR) for t in range(3)] for m in MM}
        else:
            pakai, pakai_m = pakai2, pakai2_m
        def harga(m, t):
            if eng == 'E3':
                po, on, pt, pp = (I('L3.PRD20.' + n, f'm={m}', t) for n in ('HARGA_PO_E3', 'ONGKOS_E3', 'POTONGAN_E3', 'PORSI_POTONG_E3'))
                land = po + on - pt * (1 if 'potongan lot kayu tanpa porsi' in M else pp)
                put('L3.PRD20.HARGA_LANDED_E3', f'm={m}', t, land)
                su = I('L3.PRD20.SUSUT_TERIMA_E3', f'm={m}')
                if 'susut terima kayu mengalikan harga' in M: return land * (1 - su)
                return land / (1 - su) if (1 - su) else 0.0
            if m == PAPAN:
                put('L3.PRD20.HARGA_LANDED_E2', f'm={m}', t, 0.0)
                return R[('L2.E3.HPP_UNIT', f'p={PAPAN}')][t]
            po, on, pt, pp, su = (I('L3.PRD20.' + n, f'm={m}', t) for n in ('HARGA_PO_E2', 'ONGKOS_E2', 'POTONGAN_E2', 'PORSI_POTONG_E2', 'SUSUT_TERIMA_E2'))
            h = (po + on - pt * pp) / (1 - su) if (1 - su) else 0.0
            if 'susut terima mebel tidak dibagi' in M: h = po + on - pt * pp
            put('L3.PRD20.HARGA_LANDED_E2', f'm={m}', t, h)
            return h
        hr = {}; e['beli_rp'] = [0] * 3; e['sal_bahan'] = [0] * 3
        for m in MM:
            stok = S(f'L2.{eng}.STOK_UNIT', f'm={m}'); sal = S(f'L2.{eng}.SALDO_BAHAN', f'm={m}')
            dio = I(f'L3.PRD20.HARI_STOK_{eng}', f'm={m}')
            for t in range(3):
                tgt = pakai_m[m][min(t + 1, 2)] * dio / HK[t]
                bu = max(0.0, pakai_m[m][t] + tgt - stok); hb = harga(m, t); brp = bu * hb
                rata = (sal + brp) / (stok + bu) if (stok + bu) else 0.0
                prp = pakai_m[m][t] * rata
                stok = stok + bu - pakai_m[m][t]; sal = sal + brp - prp
                hr.setdefault(m, [0] * 3)[t] = rata; e['beli_rp'][t] += brp; e['sal_bahan'][t] += sal
                put(f'L2.{eng}.PAKAI_M', f'm={m}', t, pakai_m[m][t]); put(f'L2.{eng}.HARGA_BAHAN', f'm={m}', t, hb); put(f'L2.{eng}.BELI_UNIT', f'm={m}', t, bu)
                put(f'L2.{eng}.BELI_RP', f'm={m}', t, brp); put(f'L2.{eng}.HARGA_RATA', f'm={m}', t, rata); put(f'L2.{eng}.SALDO_BAHAN', f'm={m}', t, sal)
                put(f'L2.{eng}.STOK_UNIT', f'm={m}', t, stok)
                if eng == 'E2' and m == PAPAN: put('L3.PRD20.TRANSFER_HARGA_E2', '', t, hb)
        bahan_p = {p: [sum(pakai[(p, m)][t] * hr[m][t] for m in MM) for t in range(3)] for p in PR}
        for p in PR:
            for m in MM:
                for t in range(3): put(f'L2.{eng}.BIAYA_BAHAN', f'p={p}|m={m}', t, pakai[(p, m)][t] * hr[m][t]); put(f'L2.{eng}.PAKAI', f'p={p}|m={m}', t, pakai[(p, m)][t])
        # energi
        def eu(p, s, j):
            if eng == 'E3':
                if s == 'pengeringan kiln' and j == 'panas boiler': return I('L3.PRD20.BAKAR_BOILER', f'p={p}')
                return I('L2.E3.ENERGI_UNIT', f'p={p}|s={s}|j={j}')
            if s == 'komponen' and j == 'listrik': return I('L3.PRD20.LISTRIK_E2', f'p={p}')
            return I('L2.E2.ENERGI_UNIT', f'p={p}|s={s}|j={j}')
        en = {}
        for p in PR:
            for t in range(3):
                if eng == 'E3': base = e['outp'] if 'energi kayu dari unit keluar' in M else e['inp']
                else: base = e['inp'] if 'energi mebel dari unit masuk' in M else e['outp']
                v = sum(base[(p, s)][t] * eu(p, s, j) * I(f'L3.PRD20.HARGA_ENERGI_{eng}', f'j={j}') for s in ST for j in JJ) * idx_infl[t]
                en.setdefault(p, [0] * 3)[t] = v; put(f'L2.{eng}.ENERGI', f'p={p}', t, v)
        # pool
        idle = [0] * 3; ovh = {p: [0] * 3 for p in PR}; pool_tunai = [0] * 3; tetap_ser = [0] * 3
        for t in range(3):
            jm_tot = sum(e['jm_p'][p][t] for p in PR); ii = idx_infl[t]
            g_l = I(f'L2.{eng}.POOL_LISTRIK_TARIF') * jm_tot * ii
            g_a = I(f'L2.{eng}.POOL_AIR_TARIF') * jm_tot * ii
            g_m = I(f'L2.{eng}.POOL_PEML_MESIN_TARIF') * jm_tot * ii
            if 'tarif listrik kayu tanpa indeks inflasi' in M and eng == 'E3': g_l = g_l / ii
            nil = [sdm['TIDAK_LANGSUNG'][t] * pse, sdm['STAF_PABRIK'][t] * pse, peny_pabrik[t] * pse,
                   I(f'L2.{eng}.POOL_LISTRIK_DASAR') * ii, I(f'L2.{eng}.POOL_AIR_DASAR') * ii, I(f'L2.{eng}.POOL_PEML_MESIN_DASAR') * ii,
                   I(f'L2.{eng}.POOL_PEML_BANG_DASAR') * ii, I(f'L2.{eng}.POOL_RT_PABRIK_DASAR') * ii, I(f'L2.{eng}.POOL_MUTU_DASAR') * ii,
                   I(f'L2.{eng}.POOL_ASURANSI_PABRIK_DASAR') * ii]
            pool_tunai[t] = sum(nil[3:]) + g_l + g_a + g_m
            fs = min(1.0, e['upen'][t] / I(f'L3.PRD20.KAP_NORMAL_{eng}'))
            if 'faktor serap kayu tanpa batas 1' in M and eng == 'E3': fs = e['upen'][t] / I('L3.PRD20.KAP_NORMAL_E3')
            for gi, (nm, b) in enumerate(zip(POOLNAMA, BASIS)):
                vp = nil[gi] * I(f'L2.{eng}.POOL_VAR_PCT', f'g={nm}'); tp = nil[gi] - vp; ts = tp * fs
                idle[t] += tp - ts
                tetap_ser[t] += ts
                drv = {p: {'JO': e['jo_p'][p][t], 'JM': e['jm_p'][p][t], 'VOL': e['volprod'][p][t], 'LUAS': I(f'L2.{eng}.LUAS_PRODUK', f'p={p}')}[b] for p in PR}
                tot = sum(drv.values())
                if not tot: idle[t] += vp + ts; continue
                for p in PR: ovh[p][t] += (vp + ts) * drv[p] / tot
                put(f'L2.{eng}.POOL_NILAI', f'g={nm}', t, nil[gi])
            for p in PR:
                og = (g_l + g_a + g_m) * e['jm_p'][p][t] / jm_tot if jm_tot else 0.0
                if 'bagian mengikuti kegiatan mebel menurut jam orang' in M and eng == 'E2':
                    og = (g_l + g_a + g_m) * e['jo_p'][p][t] / sum(e['jo_p'][q][t] for q in PR)
                ovh[p][t] += og; put(f'L2.{eng}.OVH_GERAK', f'p={p}', t, og)
            put(f'L2.{eng}.IDLE', '', t, idle[t]); put(f'L2.{eng}.FAKTOR_SERAP', '', t, fs)
            put(f'L2.{eng}.POOL_LISTRIK_GERAK', '', t, g_l); put(f'L2.{eng}.POOL_AIR_GERAK', '', t, g_a); put(f'L2.{eng}.POOL_PEML_MESIN_GERAK', '', t, g_m)
            put(f'L2.{eng}.POOL_GERAK_TOTAL', '', t, g_l + g_a + g_m); put(f'L2.{eng}.POOL_TUNAI', '', t, pool_tunai[t])
            for p in PR: put(f'L2.{eng}.OVH_PRODUK', f'p={p}', t, ovh[p][t])
        e['tetap_ser'] = tetap_ser
        # upah langsung (K-33, K-133)
        upah = {p: [0] * 3 for p in PR}
        for t in range(3):
            jot = sum(e['jo_p'][p][t] for p in PR)
            L = sdm['LANGSUNG'][t] * pse
            for p in PR:
                if eng == 'E3':
                    upah[p][t] = L * e['jo_p'][p][t] / jot
                else:
                    jj = sum(e['jo_ps'][(p, s)][t] for s in ST if basis('E2', s) == 'JAM')
                    src = e['inp'] if 'borongan dari unit masuk' in M else e['outp']
                    bor = sum(src[(p, s)][t] * tarif_bor('E2', s) for s in ST if basis('E2', s) == 'BORONG')
                    uvp = (jj * tjh + bor) * idx_upah[t]
                    if 'shift mebel dibagi menurut jam orang' in M:
                        shp = sum(e['bshift'][s][t] * e['jo_ps'][(p, s)][t] / e['jo_s'][s][t] for s in ST if e['jo_s'][s][t])
                    else:
                        shp = sum(e['bshift'][s][t] * e['jm_ps'][(p, s)][t] / e['jm_s'][s][t] for s in ST if e['jm_s'][s][t])
                    sisa = L - (e['uv'][t] if 'sisa upah mebel tanpa mengurangi shift' in M else e['if_uv'][t])
                    upah[p][t] = uvp + shp + sisa * e['jo_p'][p][t] / jot
                    put('L2.E2.UPAH_VAR_PRODUK', f'p={p}', t, uvp); put('L2.E2.SHIFT_PRODUK', f'p={p}', t, shp)
                put(f'L2.{eng}.UPAH_PRODUK', f'p={p}', t, upah[p][t])
        # ikutan E3
        kredit = {p: [0] * 3 for p in PR}; pdpt_ik = [0] * 3; hpp_ik = [0] * 3; bj_ik = [0] * 3; sal_ik = [0] * 3
        if eng == 'E3':
            kp = I('L3.PRD20.SEBETAN_PCT', f'p={PAPAN}')
            vik = [e['inp'][(PAPAN, 'penggergajian')][t] * kp for t in range(3)]
            stk, sal = S('L2.E3.STOK_IKUTAN_UNIT', f'b={SEB}'), S('L2.E3.SALDO_IKUTAN', f'b={SEB}')
            hk, bp_ = I('L3.PRD20.HARGA_SEBETAN'), I('L3.PRD20.BIAYA_SEBETAN')
            nrv = hk if 'sebetan dinilai pada harga jual penuh' in M else hk * (1 - bp_)
            for t in range(3):
                kredit[PAPAN][t] = vik[t] * nrv
                nilai = vik[t] * nrv
                tgt = vik[min(t + 1, 2)] * I('L2.E3.DIO_IKUTAN', f'b={SEB}') / HK[t]
                jual = max(0.0, stk + vik[t] - tgt)
                rata = (sal + nilai) / (stk + vik[t]) if (stk + vik[t]) else 0.0
                pdpt_ik[t] = jual * hk; bj_ik[t] = pdpt_ik[t] * bp_; hpp_ik[t] = jual * rata
                stk = stk + vik[t] - jual; sal = sal + nilai - hpp_ik[t]; sal_ik[t] = sal
                put('L2.E3.VOL_IKUTAN', f'b={SEB}', t, vik[t]); put('L2.E3.VOL_JUAL_IKUTAN', f'b={SEB}', t, jual)
                put('L2.E3.PDPT_IKUTAN', f'b={SEB}', t, pdpt_ik[t]); put('L2.E3.HPP_IKUTAN', f'b={SEB}', t, hpp_ik[t])
                put('L2.E3.SALDO_IKUTAN', f'b={SEB}', t, sal); put('L2.E3.BEBAN_JUAL_IKUTAN', f'b={SEB}', t, bj_ik[t])
                put('L2.E3.STOK_IKUTAN_UNIT', f'b={SEB}', t, stk); put('L2.E3.KREDIT_IKUTAN', f'p={PAPAN}', t, kredit[PAPAN][t])
                put('L2.E3.HARGA_RATA_IKUTAN', f'b={SEB}', t, rata)
        # KW E2
        kw = {p: [0] * 3 for p in PR}
        if eng == 'E2':
            for p in PR:
                for t in range(3):
                    kw[p][t] = (e['input_unit'][p][t] - e['volprod'][p][t]) * I('L3.PRD20.GRADE_KW_E2', f'p={p}') * I('L3.PRD20.NRV_KW_E2', f'p={p}')
                    if 'produk KW dari reject komponen saja' in M:
                        kw[p][t] = (e['inp'][(p, 'komponen')][t] - e['outp'][(p, 'komponen')][t]) * I('L3.PRD20.GRADE_KW_E2', f'p={p}') * I('L3.PRD20.NRV_KW_E2', f'p={p}')
                    put('L2.E2.PDPT_GRADE2', f'p={p}', t, kw[p][t])
        # biaya produksi, WIP, barang jadi
        hpp_tot = [0] * 3; wip_tot = [0] * 3; jadi_tot = [0] * 3
        for p in PR:
            wip = S(f'L2.{eng}.SALDO_WIP', f'p={p}'); jd = S(f'L2.{eng}.SALDO_JADI', f'p={p}')
            hw = I(f'L2.{eng}.HARI_WIP', f'p={p}')
            for t in range(3):
                konv = upah[p][t] + en[p][t] + ovh[p][t]  # revisi 11: biaya konversi diserap (K-34, K-134, O.2)
                if 'energi mebel tidak ikut biaya konversi' in M and eng == 'E2': konv -= en[p][t]
                if 'kredit sebetan mengurangi biaya konversi' in M and eng == 'E3': konv -= kredit[p][t]
                put(f'L2.{eng}.BIAYA_KONVERSI', f'p={p}', t, konv)
                bp = bahan_p[p][t] + konv - (0 if 'kredit sebetan tidak mengurangi' in M else kredit[p][t])
                if 'produk KW mengurangi biaya produksi' in M and eng == 'E2': bp -= kw[p][t]
                hk_ = HKJ[t] if ('barang dalam proses kayu dibagi hari kerja' in M and eng == 'E3') else HK[t]
                w1 = bp * hw / hk_
                sel = bp + wip - w1
                den = e['stokawal'][p][t] + e['volprod'][p][t]
                hu = (jd + sel) / den if den else 0.0
                hpp = e['volp'][p][t] * hu
                jd = jd + sel - hpp; wip = w1
                hpp_tot[t] += hpp; wip_tot[t] += w1; jadi_tot[t] += jd
                put(f'L2.{eng}.BIAYA_PROD', f'p={p}', t, bp); put(f'L2.{eng}.SALDO_WIP', f'p={p}', t, w1); put(f'L2.{eng}.BIAYA_SELESAI', f'p={p}', t, sel)
                put(f'L2.{eng}.HPP_UNIT', f'p={p}', t, hu); put(f'L2.{eng}.HPP', f'p={p}', t, hpp); put(f'L2.{eng}.SALDO_JADI', f'p={p}', t, jd)
                put(f'L2.{eng}.AFKIR', f'p={p}', t, 0.0)
        if eng == 'E3':
            for t in range(3): put('L3.PRD20.TRANSFER_HARGA', '', t, R[('L2.E3.HPP_UNIT', f'p={PAPAN}')][t])
        # pendapatan
        for t in range(3):
            for p in PR:
                for c in KN:
                    v = e['vol'][(p, c)][t]
                    if eng == 'E3' and c == TRF:
                        h = R[('L2.E3.HPP_UNIT', f'p={PAPAN}')][t]
                        if 'harga transfer memakai harga jual luar' in M: h = I('L2.E3.HARGA', f'p={p}|c={LUAR}')
                    elif eng == 'E2' and c == 'ekspor per kontainer':
                        h = I('L3.PRD20.HARGA_KONTRAK_USD', f'p={p}') * (I('L1.1.KURS', '', 0) if 'harga ekspor memakai kurs Januari' in M else I('L1.1.KURS', '', t))
                        put('L3.PRD20.HARGA_FOB', f'p={p}', t, h)
                    else:
                        h = I(f'L2.{eng}.HARGA', f'p={p}|c={c}', t)
                    kot = v * h; dis = kot * I(f'L3.PRD20.TRADE_{eng}', f'c={c}'); kl = kot * I(f'L2.{eng}.KLAIM_PCT', f'p={p}|c={c}')
                    if 'retur dari pendapatan kotor' in M: ret = kot * I(f'L3.PRD20.RETUR_{eng}', f'p={p}|c={c}')
                    else: ret = (kot - dis) * I(f'L3.PRD20.RETUR_{eng}', f'p={p}|c={c}')
                    if 'klaim dari pendapatan setelah potongan' in M: kl = (kot - dis) * I(f'L2.{eng}.KLAIM_PCT', f'p={p}|c={c}')
                    put(f'L2.{eng}.PDPT_KOTOR', f'p={p}|c={c}', t, kot); put(f'L2.{eng}.PDPT_NETO', f'p={p}|c={c}', t, kot - dis - kl - ret)
                    put(f'L2.{eng}.VOL_JUAL_BP', f'p={p}|c={c}', t, v)
        for t in range(3):
            put(f'L2.{eng}.IF_HPP', '', t, hpp_tot[t] + idle[t] + (0 if 'beban pokok sebetan tidak masuk' in M else hpp_ik[t]))
            put(f'L2.{eng}.IF_BELI', '', t, e['beli_rp'][t])
            put(f'L2.{eng}.IF_OVH_TUNAI', '', t, pool_tunai[t] + sum(en[p][t] for p in PR))
            put(f'L2.{eng}.IF_SALDO_PERSEDIAAN', '', t, e['sal_bahan'][t] + wip_tot[t] + jadi_tot[t] + sal_ik[t])
            put(f'L2.{eng}.IF_PDPT_SAMPINGAN', '', t, pdpt_ik[t] + sum(kw[p][t] for p in PR)); put(f'L2.{eng}.IF_BEBAN_JUAL_ENGINE', '', t, bj_ik[t])
            pin = 0.0
            for c in KN:
                pn = sum(R[(f'L2.{eng}.PDPT_NETO', f'p={p}|c={c}')][t] for p in PR)
                pi = I('L3.PRD20.PORSI_INTERNAL_E3') if (eng == 'E3' and c == TRF) else 0.0
                put(f'L2.{eng}.IF_PDPT_NETO', f'c={c}', t, pn)
                put(f'L2.{eng}.IF_DASAR_PIUTANG', f'c={c}', t, pn * (1 - (0 if 'bagian internal tetap menjadi dasar piutang' in M else pi)))
                put(f'L2.{eng}.IF_VOL_JUAL', f'c={c}', t, sum(e['vol'][(p, c)][t] for p in PR))
                pin += pn * pi
            put(f'L2.{eng}.IF_PDPT_INTERNAL', '', t, pin)
            put(f'L2.{eng}.IF_SDM_DISERAP', '', t, pse * (sdm['LANGSUNG'][t] + sdm['TIDAK_LANGSUNG'][t] + sdm['STAF_PABRIK'][t] + peny_pabrik[t]))
    # ---------- memo lapis khusus ----------
    for t in range(3):
        put('L3.PRD20.CEK_TRANSFER_KUANTITAS', '', t, g('L2.E3.VOL_JUAL_BP', f'p={PAPAN}|c={TRF}', t) - g('L2.E2.BELI_UNIT', f'm={PAPAN}', t))
        put('L3.PRD20.CEK_TRANSFER_NILAI', '', t, g('L2.E3.IF_PDPT_INTERNAL', '', t) - g('L2.E2.BELI_RP', f'm={PAPAN}', t))
        vp3 = g('L2.E3.VOL_PROD', f'p={PAPAN}', t)
        put('L3.PRD20.BIAYA_KAYU_PAPAN', f'p={PAPAN}', t, g('L2.E3.BIAYA_BAHAN', f'p={PAPAN}|m=kayu bulat', t) / vp3)
        put('L3.PRD20.OVH_TETAP_E3', '', t, E['E3']['tetap_ser'][t] / vp3)
        put('L3.PRD20.OVH_UNIT_TETAP_E2', '', t, E['E2']['tetap_ser'][t] / sum(g('L2.E2.VOL_PROD', f'p={p}', t) for p in P2))
        for p in P2:
            vp = g('L2.E2.VOL_PROD', f'p={p}', t)
            put('L3.PRD20.KAYU_UNIT_E2', f'p={p}', t, g('L2.E2.BIAYA_BAHAN', f'p={p}|m={PAPAN}', t) / vp)
            put('L3.PRD20.JAM_FINISH', f'p={p}', t, jo_unit('E2', p, 'ampelas dan finishing'))
        put('L3.PRD20.REND_KILN', f'p={PAPAN}', t, rend3(PAPAN, 'pengeringan kiln'))
    # ---------- lapis umum yang bergantung pada aliran antar-engine ----------
    for t in range(3):
        G = lambda i, idx='': R[(i, idx)][t]
        intern = G('L2.E2.IF_PDPT_INTERNAL') + G('L2.E3.IF_PDPT_INTERNAL')
        samp = G('L2.E2.IF_PDPT_SAMPINGAN') + G('L2.E3.IF_PDPT_SAMPINGAN')
        def ifc(nama, c): return (G(f'L2.E2.{nama}', f'c={c}') if c in K2 else 0.0) + (G(f'L2.E3.{nama}', f'c={c}') if c in K3 else 0.0)
        pdpt = sum(ifc('IF_PDPT_NETO', c) for c in KL1) + samp - intern
        hpp = G('L2.E2.IF_HPP') + G('L2.E3.IF_HPP') - (0 if 'penjualan internal tidak dieliminasi dari beban pokok' in M else intern)
        put('L2.IF.PDPT_INTERNAL', '', t, intern); put('L2.IF.PDPT_SAMPINGAN', '', t, samp)
        put('L1.15.PENDAPATAN', '', t, pdpt); put('L1.15.HPP', '', t, hpp); put('L1.15.LABA_KOTOR', '', t, pdpt - hpp)
        beli = G('L2.E2.IF_BELI') + G('L2.E3.IF_BELI') - (0 if 'pembelian bersih tanpa internal' in M else intern)
        put('L1.14.UTANG_BAHAN', '', t, beli * (1 + 0.11 * 0.9) * 20 / HK[t])
        kel = 0.0
        for c in KL1:
            dp = ifc('IF_DASAR_PIUTANG', c); pk = I('L1.13.PORSI_KENA_PPN', f'c={c}')
            put('L1.14.PIUTANG', f'c={c}', t, dp * (1 + pk * 0.11) * I('L1.14.DSO', f'c={c}') / HK[t])
            put('L1.8.KOMISI', f'c={c}', t, ifc('IF_PDPT_NETO', c) * I('L1.8.KOMISI_PCT', f'c={c}'))
            put('L1.8.KIRIM', f'c={c}', t, ifc('IF_VOL_JUAL', c) * I('L1.8.KIRIM_UNIT', f'c={c}'))
            kel += dp * pk
        put('L1.13.PPN_KELUARAN', '', t, (kel + samp) * 0.11)
        put('L1.9.CEK_SDM_BERSAMA', '', t, G('L2.E2.IF_SDM_DISERAP') + G('L2.E3.IF_SDM_DISERAP') - (sdm['LANGSUNG'][t] + sdm['TIDAK_LANGSUNG'][t] + sdm['STAF_PABRIK'][t] + peny_pabrik[t]))
        put('L2.IF.SALDO_PERSEDIAAN', '', t, G('L2.E2.IF_SALDO_PERSEDIAAN') + G('L2.E3.IF_SALDO_PERSEDIAAN'))
        put('L2.IF.OVH_TUNAI', '', t, G('L2.E2.IF_OVH_TUNAI') + G('L2.E3.IF_OVH_TUNAI'))
        put('L2.IF.UPAH_VARIABEL', '', t, G('L2.E2.IF_UPAH_VARIABEL') + G('L2.E3.IF_UPAH_VARIABEL'))
    return R


def banding(R, sumber='/tmp/s7/f/PRD-20/hasil.csv', diam=False):
    MS = {}
    for r in csv.DictReader(open(sumber, encoding='utf-8')):
        MS.setdefault((r['id'], r['indeks']), {})[r['periode']] = r['nilai']
    beda = 0; n = 0; hilang = []
    for k, v in sorted(R.items()):
        m = MS.get(k)
        if m is None: hilang.append(k); continue
        for t in range(3):
            try: mv = float(m.get(P[t], m.get('', 'nan')))
            except ValueError: continue
            n += 1
            if abs(mv - v[t]) > max(0.01, 1e-9 * abs(mv)):
                beda += 1
                if beda <= 60 and not diam: print('BEDA', k, P[t], 'tangan', round(v[t], 4), 'mesin', round(mv, 4))
    return n, beda, hilang


if __name__ == '__main__':
    n, beda, hilang = banding(hitung())
    for k in hilang: print('tidak ada di keluaran mesin:', k)
    print(f'{n} sel dibandingkan, {beda} beda')
