"""Hitung tangan PRD-04 menurut KEBIJAKAN.md (penulis kebijakan), untuk memeriksa kalimat sendiri terhadap keluaran mesin lama
/tmp/p04 (dibuat 19 Des sebelum registry dibangun ulang 20 Des). Mesin hitung tidak dijalankan.
Hitungan: kedua engine (E3 susu, E2 minuman), lapis umum yang dipakai engine (SDM, penyusutan pabrik), ekspor ke lapis umum,
pendapatan dan beban pokok laporan, serta beberapa pos lapis umum yang bergantung pada aliran antar-engine.
hitung(M) menerima himpunan nama mutasi (lihat bukti_mutasi.py) untuk menghitung ulang dengan satu kebijakan diubah."""
import csv, math
D = '/home/claude/backtest/PRD-04/'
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


K3 = ['ritel modern', 'distributor dan pasar tradisional', 'horeka dan institusi', 'daring']
P3 = ['susu pasteurisasi dan yoghurt', 'susu UHT dan kental']
S3 = ['penerimaan dan standardisasi', 'perlakuan panas', 'pengisian', 'pengemasan']
M3 = ['susu segar', 'kultur dan bahan penstabil', 'gula dan perisa susu', 'kemasan primer susu', 'karton dan palet susu']
J3 = ['uap', 'listrik', 'pendingin']
P2 = ['teh dan minuman siap minum', 'sari buah', 'air minum dalam kemasan']
S2 = ['pencampuran sirup', 'pengisian minuman', 'pengemasan minuman']
M2 = ['gula dan pemanis', 'konsentrat dan perisa', 'air proses dan bahan curah', 'kemasan primer minuman', 'karton minuman']
J2 = ['listrik', 'uap']
KEL = ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK', 'JUAL', 'UMUM']
POOLNAMA = ['SDM tidak langsung', 'staf pabrik', 'penyusutan pabrik', 'listrik pabrik', 'air dan utilitas', 'pemeliharaan mesin',
            'pemeliharaan bangunan', 'rumah tangga pabrik', 'mutu dan sanitasi', 'asuransi pabrik']
BASIS = ['JO', 'JO', 'JM', 'JM', 'JM', 'JM', 'LUAS', 'JO', 'VOL', 'JM']


def hitung(M=frozenset()):
    R = {}
    def put(i, idx, t, v): R.setdefault((i, idx), [0.0, 0.0, 0.0])[t] = v
    idx_infl = []; x = 1.0
    for t in range(3): x *= 1 + I('L1.1.INFLASI', '', t); idx_infl.append(x)
    idx_upah = []; x = 1.0
    for t in range(3): x *= 1 + I('L1.1.NAIK_UPAH', '', t); idx_upah.append(x)
    HKJ = [HK[t] - I('L1.1.HARI_LIBUR', '', t) for t in range(3)]
    ps3, ps2 = I('L3.PRD04.PORSI_BERSAMA_E3'), I('L3.PRD04.PORSI_BERSAMA_E2')

    # ---------- lapis umum: penyusutan pabrik (K-62, K-64) ----------
    peny_pabrik = []
    for t in range(3):
        v = 4200000000 / 120  # lini proses dan pengisian, tanpa nilai sisa
        if t >= 1: v += (400000000 + 250000000 - 80000000) / 120  # mesin pengisi aseptik baru siap Februari
        r = 0.12 / 12; n = 24
        rou = 30000000 * (1 - (1 + r) ** -n) / r * (1 + r) if t >= 1 else 0.0
        v += rou / 24
        peny_pabrik.append(v)
    # ---------- volume dan rencana produksi kedua engine (tidak bergantung SDM) ----------
    E = {}
    for eng, PR, ST, KN in (('E3', P3, S3, K3), ('E2', P2, S2, K3)):
        vol = {(p, c): [I(f'L2.{eng}.VOL_JUAL', f'p={p}|c={c}', t) for t in range(3)] for p in PR for c in KN}
        volp = {p: [sum(vol[(p, c)][t] for c in KN) for t in range(3)] for p in PR}
        E[eng] = dict(vol=vol, volp=volp)
    # rendemen/ reject
    def rend3(p, s, t):
        if s == S3[0]: return 1 - (0 if 'krim tidak mengurangi rendemen' in M else I('L3.PRD04.KRIM_PCT', f'p={p}')) - I('L3.PRD04.SUSUT_STD', f'p={p}')
        if s == S3[1]: return 1 - I('L3.PRD04.LOSS_PANAS', f'p={p}')
        if s == S3[2]: return 1 - I('L3.PRD04.LOSS_ISI_E3', f'p={p}') - I('L3.PRD04.FLUSH_CIP_E3', f'p={p}')
        return 1 - I('L3.PRD04.BATCH_GAGAL_E3', f'p={p}')
    def rej2(p, s):
        if s == S2[0]: return I('L3.PRD04.REJECT_CAMPUR_E2', f'p={p}')
        if s == S2[1]: return I('L3.PRD04.LOSS_ISI_E2', f'p={p}') + I('L3.PRD04.FLUSH_CIP_E2', f'p={p}')
        return I('L3.PRD04.BATCH_GAGAL_E2', f'p={p}')
    lewat2 = {(p, s): 0 if I('L2.E2.TIDAK_LEWAT', f'p={p}|s={s}', 0, False) == 'YA' else 1 for p in P2 for s in S2}
    out = {}
    for p in P3:
        for t in range(3): put('L3.PRD04.REND_STD', f'p={p}', t, rend3(p, S3[0], t))
    for eng, PR, ST in (('E3', P3, S3), ('E2', P2, S2)):
        e = E[eng]; dio = {p: I(f'L2.{eng}.DIO_JADI', f'p={p}') for p in PR}
        hapus_pct = {p: I(f'L3.PRD04.KEDALUWARSA_{eng}', f'p={p}') for p in PR}
        stok = {p: S(f'L2.{eng}.STOK_JADI_UNIT', f'p={p}') for p in PR}
        e['volprod'] = {p: [0] * 3 for p in PR}; e['hapus'] = {p: [0] * 3 for p in PR}; e['stokawal'] = {p: [0] * 3 for p in PR}; e['stok'] = {p: [0] * 3 for p in PR}
        for t in range(3):
            for p in PR:
                nxt = e['volp'][p][min(t + 1, 2)]
                target = nxt * dio[p] / HK[t]
                h = stok[p] * hapus_pct[p]
                vp = max(0.0, e['volp'][p][t] + target + h - stok[p])
                e['stokawal'][p][t] = stok[p]
                e['volprod'][p][t] = vp; e['hapus'][p][t] = h
                stok[p] = stok[p] + vp - e['volp'][p][t] - h
                e['stok'][p][t] = stok[p]
                put(f'L2.{eng}.VOL_PROD', f'p={p}', t, vp); put(f'L2.{eng}.UNIT_HAPUS', f'p={p}', t, h); put(f'L2.{eng}.STOK_JADI_UNIT', f'p={p}', t, stok[p])
        # unit masuk tahap
        e['inp'] = {}; e['outp'] = {}; e['input_unit'] = {p: [0] * 3 for p in PR}
        for t in range(3):
            for p in PR:
                for k, s in enumerate(ST):
                    f = 1.0
                    for s2 in ST[k:]:
                        if eng == 'E3': f *= rend3(p, s2, t)
                        else: f *= (1 - (rej2(p, s2) if lewat2[(p, s2)] else 0))
                    rantai = e['volprod'][p][t] / f
                    if k == 0: e['input_unit'][p][t] = rantai
                    lw = 1 if eng == 'E3' else lewat2[(p, s)]
                    if eng == 'E2' and 'AMDK masuk pencampuran' in M: lw = 1
                    inp = rantai if lw else 0.0
                    o = inp * (rend3(p, s, t) if eng == 'E3' else (1 - rej2(p, s)))
                    e['inp'].setdefault((p, s), [0] * 3)[t] = inp; e['outp'].setdefault((p, s), [0] * 3)[t] = o
                    put(f'L2.{eng}.INPUT_STASIUN', f'p={p}|s={s}', t, inp); put(f'L2.{eng}.OUTPUT_STASIUN', f'p={p}|s={s}', t, o)
                put(f'L2.{eng}.INPUT_UNIT', f'p={p}', t, e['input_unit'][p][t])
        # jam
        def jm_unit(p, s):
            if eng == 'E3':
                if s == S3[1]: return I('L3.PRD04.JAM_PANAS', f'p={p}')
                if s == S3[2]: return I('L3.PRD04.JAM_ISI_E3', f'p={p}')
                return I('L2.E3.JAM_MESIN_UNIT', f'p={p}|s={s}')
            if s == S2[1]: return I('L3.PRD04.JAM_ISI_E2', f'p={p}')
            return I('L2.E2.JAM_MESIN_UNIT', f'p={p}|s={s}')
        jo_unit = lambda p, s: I(f'L3.PRD04.JAM_ORANG_{eng}', f'p={p}|s={s}')
        def henti(s):
            if eng == 'E3' and s == S3[2]: return I('L3.PRD04.HENTI_ISI_E3')
            if eng == 'E2' and s == S2[1]: return I('L3.PRD04.HENTI_ISI_E2')
            return I(f'L2.{eng}.HENTI_PCT', f's={s}')
        e['jm_ps'] = {(p, s): [e['inp'][(p, s)][t] * jm_unit(p, s) for t in range(3)] for p in PR for s in ST}
        e['jo_ps'] = {(p, s): [e['inp'][(p, s)][t] * jo_unit(p, s) for t in range(3)] for p in PR for s in ST}
        e['jm_s'] = {s: [sum(e['jm_ps'][(p, s)][t] for p in PR) for t in range(3)] for s in ST}
        e['jo_s'] = {s: [sum(e['jo_ps'][(p, s)][t] for p in PR) for t in range(3)] for s in ST}
        e['jm_p'] = {p: [sum(e['jm_ps'][(p, s)][t] for s in ST) for t in range(3)] for p in PR}
        e['jo_p'] = {p: [sum(e['jo_ps'][(p, s)][t] for s in ST) for t in range(3)] for p in PR}
        e['tersedia'] = {}; e['util'] = {}; e['shift'] = {}; e['bshift'] = {}
        for s in ST:
            for t in range(3):
                sh, js, ln, hn = I(f'L2.{eng}.SHIFT', f's={s}'), I(f'L2.{eng}.JAM_SHIFT', f's={s}'), I(f'L2.{eng}.LINI', f's={s}'), henti(s)
                ter = HKJ[t] * sh * js * ln * (1 - hn)
                u = e['jm_s'][s][t] / ter if ter else 0.0
                per = HKJ[t] * js * ln * (1 - hn)
                kur = max(0.0, e['jm_s'][s][t] - ter)
                cad = I(f'L2.{eng}.SHIFT_CADANGAN', f's={s}')
                if 'shift tanpa pembulatan' in M and eng == 'E2': aktif = min(cad, kur / per) if (cad and per) else 0
                else: aktif = min(cad, math.ceil(kur / per - 1e-12)) if (cad and per) else 0
                b = aktif * I(f'L2.{eng}.BIAYA_SHIFT_DASAR', f's={s}') * idx_upah[t]
                if 'biaya shift tanpa indeks upah' in M and eng == 'E2': b = aktif * I(f'L2.{eng}.BIAYA_SHIFT_DASAR', f's={s}')
                e['tersedia'].setdefault(s, [0] * 3)[t] = ter; e['util'].setdefault(s, [0] * 3)[t] = u
                e['shift'].setdefault(s, [0] * 3)[t] = aktif; e['bshift'].setdefault(s, [0] * 3)[t] = b
                put(f'L2.{eng}.JAM_TERSEDIA', f's={s}', t, ter); put(f'L2.{eng}.JAM_MESIN', f's={s}', t, e['jm_s'][s][t]); put(f'L2.{eng}.UTILISASI', f's={s}', t, u)
                put(f'L2.{eng}.SHIFT_AKTIF', f's={s}', t, aktif); put(f'L2.{eng}.BIAYA_SHIFT', f's={s}', t, b)
        e['upen'] = [max(e['util'][s][t] for s in ST) for t in range(3)]
        for t in range(3): put(f'L2.{eng}.UTIL_PENENTU', '', t, e['upen'][t])
        for p in PR:
            for t in range(3): put(f'L2.{eng}.JAM_MESIN_P', f'p={p}', t, e['jm_p'][p][t]); put(f'L2.{eng}.JAM_ORANG_P', f'p={p}', t, e['jo_p'][p][t])
        # upah variabel engine (K-52 butir 1)
        uv = []
        for t in range(3):
            jam = sum(e['jo_s'][s][t] for s in ST if I(f'L2.{eng}.BASIS_UPAH', f's={s}', 0, False) == 'JAM')
            bor = sum(sum(e['outp'][(p, s)][t] for p in PR) * I(f'L2.{eng}.TARIF_BORONG', f's={s}') for s in ST if I(f'L2.{eng}.BASIS_UPAH', f's={s}', 0, False) == 'BORONG')
            if 'borongan dari unit masuk' in M and eng == 'E2':
                bor = sum(sum(e['inp'][(p, s)][t] for p in PR) * I(f'L2.{eng}.TARIF_BORONG', f's={s}') for s in ST if I(f'L2.{eng}.BASIS_UPAH', f's={s}', 0, False) == 'BORONG')
            uv.append((jam * I('L1.9.TARIF_JAM_HARIAN') + bor) * idx_upah[t])
            put(f'L2.{eng}.UPAH_VARIABEL', '', t, uv[t])
        e['uv'] = uv
        e['if_uv'] = [uv[t] + sum(e['bshift'][s][t] for s in ST) for t in range(3)]
        if 'shift E3 tidak dikirim ke lapis umum' in M and eng == 'E3': e['if_uv'] = uv[:]
        for t in range(3): put(f'L2.{eng}.IF_UPAH_VARIABEL', '', t, e['if_uv'][t])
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
    # ---------- engine: biaya ----------
    for eng, PR, ST, ps in (('E3', P3, S3, ps3), ('E2', P2, S2, ps2)):
        e = E[eng]
        if 'porsi bersama E2 dipakai di E3' in M and eng == 'E3': ps = ps2
        # pendapatan
        for t in range(3):
            for p in PR:
                for c in K3:
                    v = e['vol'][(p, c)][t]; h = I(f'L2.{eng}.HARGA', f'p={p}|c={c}', t)
                    kot = v * h; dis = kot * I(f'L3.PRD04.TRADE_{eng}', f'c={c}'); kl = kot * I(f'L2.{eng}.KLAIM_PCT', f'p={p}|c={c}')
                    if 'retur dari pendapatan kotor' in M: ret = kot * I(f'L3.PRD04.RETUR_{eng}', f'p={p}|c={c}')
                    else: ret = (kot - dis) * I(f'L3.PRD04.RETUR_{eng}', f'p={p}|c={c}')
                    if 'klaim dari pendapatan setelah potongan' in M: kl = (kot - dis) * I(f'L2.{eng}.KLAIM_PCT', f'p={p}|c={c}')
                    put(f'L2.{eng}.PDPT_KOTOR', f'p={p}|c={c}', t, kot); put(f'L2.{eng}.PDPT_NETO', f'p={p}|c={c}', t, kot - dis - kl - ret)
        # bahan
        def resep(p, m):
            if eng == 'E3':
                rm = {'kultur dan bahan penstabil': 'L3.PRD04.KULTUR_E3', 'gula dan perisa susu': 'L3.PRD04.PERISA_E3'}.get(m)
                rk = {'kemasan primer susu': 'L3.PRD04.KEMASAN_E3', 'karton dan palet susu': 'L3.PRD04.KARTON_E3'}.get(m)
                masuk = I(rm, f'p={p}') if rm else I('L2.E3.RESEP_MASUK', f'p={p}|m={m}')
                keluar = I(rk, f'p={p}') if rk else 0.0
                return masuk, keluar
            rid = {'gula dan pemanis': 'GULA_E2', 'konsentrat dan perisa': 'KONSENTRAT_E2', 'air proses dan bahan curah': 'AIR_E2',
                   'kemasan primer minuman': 'KEMASAN_E2', 'karton minuman': 'KARTON_E2'}[m]
            return I('L3.PRD04.' + rid, f'p={p}'), 0.0
        def selisih(m):
            if eng == 'E3': return I('L3.PRD04.SELISIH_PAKAI_E3', f'm={m}')
            if m == 'gula dan pemanis': return I('L3.PRD04.BRIX_LEBIH_E2')
            return I('L2.E2.SELISIH_PAKAI', f'm={m}')
        def harga(m, t):
            if eng == 'E3':
                if m == 'susu segar':
                    pl = (I('L3.PRD04.LEMAK') + I('L3.PRD04.SNF')) * I('L3.PRD04.BJ_SUSU')
                    hl = I('L3.PRD04.HARGA_PADATAN', '', t) * pl - (0 if 'potongan mutu diabaikan' in M else I('L3.PRD04.POTONGAN_MUTU'))
                    put('L3.PRD04.HARGA_SUSU_LITER', '', t, hl)
                    rf = I('L3.PRD04.SUSUT_TERIMA_E3')
                    if 'susut terima susu mengalikan harga' in M: return hl * (1 - rf)
                    return hl / (1 - rf)
                return I('L2.E3.HARGA_LOKAL', f'm={m}', t)
            po, on, pt, pp, su = (I('L3.PRD04.' + n, f'm={m}', t) for n in ('HARGA_PO_E2', 'ONGKOS_E2', 'POTONGAN_E2', 'PORSI_POTONG_E2', 'SUSUT_TERIMA_E2'))
            if 'potongan lot tanpa porsi' in M: return (po + on - pt) / (1 - su)
            return (po + on - pt * pp) / (1 - su)
        rw = {p: (0.0 if eng == 'E3' else I('L3.PRD04.SETEL_ULANG_E2', f'p={p}')) for p in PR}
        if 'setel ulang tidak mengurangi bahan' in M: rw = {p: 0.0 for p in PR}
        pakai = {}
        for t in range(3):
            for p in PR:
                for m in (M3 if eng == 'E3' else M2):
                    rm, rk = resep(p, m)
                    if eng == 'E2' and 'kemasan minuman mengikuti unit bagus' in M and m in ('kemasan primer minuman', 'karton minuman'):
                        std = e['volprod'][p][t] * rm
                    else:
                        std = e['input_unit'][p][t] * rm * (1 - rw[p]) + e['volprod'][p][t] * rk
                    sl = selisih(m)
                    pakai.setdefault((p, m), [0] * 3)[t] = std * (1 + sl)
        MM = M3 if eng == 'E3' else M2
        pakai_m = {m: [sum(pakai[(p, m)][t] for p in PR) for t in range(3)] for m in MM}
        hr = {}
        for m in MM:
            stok = S(f'L2.{eng}.STOK_UNIT', f'm={m}'); sal = S(f'L2.{eng}.SALDO_BAHAN', f'm={m}')
            dio = I(f'L3.PRD04.HARI_STOK_{eng}', f'm={m}')
            for t in range(3):
                tgt = pakai_m[m][min(t + 1, 2)] * dio / HK[t]
                bu = max(0.0, pakai_m[m][t] + tgt - stok); hb = harga(m, t); brp = bu * hb
                rata = (sal + brp) / (stok + bu) if (stok + bu) else 0.0
                prp = pakai_m[m][t] * rata
                stok = stok + bu - pakai_m[m][t]; sal = sal + brp - prp
                hr.setdefault(m, [0] * 3)[t] = rata
                put(f'L2.{eng}.PAKAI_M', f'm={m}', t, pakai_m[m][t]); put(f'L2.{eng}.HARGA_BAHAN', f'm={m}', t, hb); put(f'L2.{eng}.BELI_UNIT', f'm={m}', t, bu)
                if eng == 'E2': put('L3.PRD04.HARGA_LANDED_E2', f'm={m}', t, hb)
                put(f'L2.{eng}.BELI_RP', f'm={m}', t, brp); put(f'L2.{eng}.HARGA_RATA', f'm={m}', t, rata); put(f'L2.{eng}.SALDO_BAHAN', f'm={m}', t, sal)
                put(f'L2.{eng}.STOK_UNIT', f'm={m}', t, stok)
        bahan_p = {p: [sum(pakai[(p, m)][t] * hr[m][t] for m in MM) for t in range(3)] for p in PR}
        for p in PR:
            for m in MM:
                for t in range(3): put(f'L2.{eng}.BIAYA_BAHAN', f'p={p}|m={m}', t, pakai[(p, m)][t] * hr[m][t]); put(f'L2.{eng}.PAKAI', f'p={p}|m={m}', t, pakai[(p, m)][t])
        # energi
        def eu(p, s, j):
            if eng == 'E3':
                if s == S3[1]: return I({'uap': 'L3.PRD04.UAP_E3', 'listrik': 'L3.PRD04.LISTRIK_E3', 'pendingin': 'L3.PRD04.PENDINGIN_E3'}[j], f'p={p}')
                return I('L2.E3.ENERGI_UNIT', f'p={p}|s={s}|j={j}')
            if s == S2[1] and j == 'listrik': return I('L3.PRD04.LISTRIK_E2', f'p={p}')
            if s == S2[0] and j == 'uap': return I('L3.PRD04.UAP_E2', f'p={p}')
            return 0.0
        JJ = J3 if eng == 'E3' else J2
        en = {}
        for p in PR:
            for t in range(3):
                base = e['inp'] if (eng == 'E3') != ('energi E2 dari unit masuk' in M and eng == 'E2') or eng == 'E3' else e['outp']
                if eng == 'E2': base = e['inp'] if 'energi E2 dari unit masuk' in M else e['outp']
                if eng == 'E3': base = e['outp'] if 'energi E3 dari unit keluar' in M else e['inp']
                v = sum(base[(p, s)][t] * eu(p, s, j) * I(f'L3.PRD04.HARGA_ENERGI_{eng}', f'j={j}') for s in ST for j in JJ) * idx_infl[t]
                en.setdefault(p, [0] * 3)[t] = v; put(f'L2.{eng}.ENERGI', f'p={p}', t, v)
        # pool
        idle = [0] * 3; ovh = {p: [0] * 3 for p in PR}; ovh_var = {p: [0] * 3 for p in PR}; gerak_tot = [0] * 3; pool_tunai = [0] * 3
        fs_l = [0] * 3
        for t in range(3):
            jm_tot = sum(e['jm_p'][p][t] for p in PR)
            ii = idx_infl[t]
            if 'tarif pool listrik memakai jam orang' in M and eng == 'E3': jm_gerak = sum(e['jo_p'][p][t] for p in PR)
            else: jm_gerak = jm_tot
            g_l = I(f'L2.{eng}.POOL_LISTRIK_TARIF') * jm_gerak * ii
            g_a = I(f'L2.{eng}.POOL_AIR_TARIF') * jm_tot * ii
            g_m = I(f'L2.{eng}.POOL_PEML_MESIN_TARIF') * jm_tot * ii
            if 'tarif listrik tanpa indeks inflasi' in M and eng == 'E2': g_l = g_l / ii
            peny = peny_pabrik[t] * ps
            nil = [sdm['TIDAK_LANGSUNG'][t] * ps, sdm['STAF_PABRIK'][t] * ps, peny,
                   I(f'L2.{eng}.POOL_LISTRIK_DASAR') * ii, I(f'L2.{eng}.POOL_AIR_DASAR') * ii, I(f'L2.{eng}.POOL_PEML_MESIN_DASAR') * ii,
                   I(f'L2.{eng}.POOL_PEML_BANG_DASAR') * ii, I(f'L2.{eng}.POOL_RT_PABRIK_DASAR') * ii, I(f'L2.{eng}.POOL_MUTU_DASAR') * ii,
                   I(f'L2.{eng}.POOL_ASURANSI_PABRIK_DASAR') * ii]
            gerak_tot[t] = g_l + g_a + g_m
            pool_tunai[t] = sum(nil[3:]) + gerak_tot[t]
            kn = I(f'L3.PRD04.KAP_NORMAL_{eng}')
            fs = min(1.0, e['upen'][t] / kn)
            if 'faktor serap tanpa batas 1' in M and eng == 'E3': fs = e['upen'][t] / kn
            fs_l[t] = fs
            for g, (nm, b) in enumerate(zip(POOLNAMA, BASIS)):
                vp = nil[g] * I(f'L2.{eng}.POOL_VAR_PCT', f'g={nm}'); tp = nil[g] - vp; ts = tp * fs
                idle[t] += tp - ts
                drv = {p: {'JO': e['jo_p'][p][t], 'JM': e['jm_p'][p][t], 'VOL': e['volprod'][p][t], 'LUAS': I(f'L2.{eng}.LUAS_PRODUK', f'p={p}')}[b] for p in PR}
                tot = sum(drv.values())
                if not tot: idle[t] += vp + ts; continue
                for p in PR:
                    ovh[p][t] += (vp + ts) * drv[p] / tot; ovh_var[p][t] += vp * drv[p] / tot
                put(f'L2.{eng}.POOL_NILAI', f'g={nm}', t, nil[g])
            for p in PR:
                og = (g_l + g_a + g_m) * e['jm_p'][p][t] / jm_tot if jm_tot else 0.0
                if 'bagian mengikuti kegiatan tidak dibebankan ke produk' in M and eng == 'E2': og = 0.0
                ovh[p][t] += og; ovh_var[p][t] += og
                put(f'L2.{eng}.OVH_GERAK', f'p={p}', t, og)
            if 'bagian mengikuti kegiatan tidak dibebankan ke produk' in M and eng == 'E2': idle[t] += 0  # hilang dari biaya produk
            put(f'L2.{eng}.IDLE', '', t, idle[t]); put(f'L2.{eng}.FAKTOR_SERAP', '', t, fs); put(f'L2.{eng}.POOL_GERAK_TOTAL', '', t, gerak_tot[t])
            put(f'L2.{eng}.POOL_LISTRIK_GERAK', '', t, g_l); put(f'L2.{eng}.POOL_AIR_GERAK', '', t, g_a); put(f'L2.{eng}.POOL_PEML_MESIN_GERAK', '', t, g_m)
            put(f'L2.{eng}.POOL_TUNAI', '', t, pool_tunai[t])
            for p in PR: put(f'L2.{eng}.OVH_PRODUK', f'p={p}', t, ovh[p][t])
        # upah langsung (K-33)
        upah = {p: [0] * 3 for p in PR}
        for t in range(3):
            jot = sum(e['jo_p'][p][t] for p in PR)
            L = sdm['LANGSUNG'][t] * ps
            if 'upah langsung tanpa porsi bersama' in M and eng == 'E3': L = sdm['LANGSUNG'][t]
            for p in PR:
                if eng == 'E3':
                    if 'upah langsung E3 menurut jam mesin' in M:
                        upah[p][t] = L * e['jm_p'][p][t] / sum(e['jm_p'][q][t] for q in PR)
                    else:
                        upah[p][t] = L * e['jo_p'][p][t] / jot
                else:
                    jam = sum(e['jo_ps'][(p, s)][t] for s in ST if I('L2.E2.BASIS_UPAH', f's={s}', 0, False) == 'JAM')
                    bor = sum(e['outp'][(p, s)][t] * I('L2.E2.TARIF_BORONG', f's={s}') for s in ST if I('L2.E2.BASIS_UPAH', f's={s}', 0, False) == 'BORONG')
                    if 'borongan dari unit masuk' in M:
                        bor = sum(e['inp'][(p, s)][t] * I('L2.E2.TARIF_BORONG', f's={s}') for s in ST if I('L2.E2.BASIS_UPAH', f's={s}', 0, False) == 'BORONG')
                    uvp = (jam * I('L1.9.TARIF_JAM_HARIAN') + bor) * idx_upah[t]
                    shp = sum(e['bshift'][s][t] * e['jm_ps'][(p, s)][t] / e['jm_s'][s][t] for s in ST if e['jm_s'][s][t])
                    if 'shift E2 dibagi menurut jam orang' in M:
                        shp = sum(e['bshift'][s][t] * e['jo_ps'][(p, s)][t] / e['jo_s'][s][t] for s in ST if e['jo_s'][s][t])
                    sisa_dasar = L - e['if_uv'][t]
                    if 'sisa upah E2 tanpa mengurangi shift' in M: sisa_dasar = L - e['uv'][t]
                    upah[p][t] = uvp + shp + sisa_dasar * e['jo_p'][p][t] / jot
                    put('L2.E2.UPAH_VAR_PRODUK', f'p={p}', t, uvp); put('L2.E2.SHIFT_PRODUK', f'p={p}', t, shp)
                put(f'L2.{eng}.UPAH_PRODUK', f'p={p}', t, upah[p][t])
        # ikutan (E3)
        kredit = {p: [0] * 3 for p in PR}; pdpt_ik = [0] * 3; hpp_ik = [0] * 3; bj_ik = [0] * 3; sal_ik_l = [0] * 3
        if eng == 'E3':
            kp = {p: I('L3.PRD04.KRIM_PCT', f'p={p}') for p in PR}
            vik = [sum(e['inp'][(p, S3[0])][t] * kp[p] for p in PR) for t in range(3)]
            stk, sal = S('L2.E3.STOK_IKUTAN_UNIT', 'b=krim terpisah'), S('L2.E3.SALDO_IKUTAN', 'b=krim terpisah')
            for t in range(3):
                hk = I('L3.PRD04.HARGA_KRIM', '', t); bp_ = I('L3.PRD04.BIAYA_KRIM_PCT')
                nrv = hk * (1 - bp_)
                if 'krim dinilai pada harga jual penuh' in M: nrv = hk
                for p in PR: kredit[p][t] = e['inp'][(p, S3[0])][t] * kp[p] * nrv
                nilai = vik[t] * nrv
                tgt = vik[min(t + 1, 2)] * I('L2.E3.DIO_IKUTAN', 'b=krim terpisah') / HK[t]
                jual = max(0.0, stk + vik[t] - tgt)
                rata = (sal + nilai) / (stk + vik[t]) if (stk + vik[t]) else 0.0
                pdpt_ik[t] = jual * hk; bj_ik[t] = pdpt_ik[t] * bp_; hpp_ik[t] = jual * rata
                stk = stk + vik[t] - jual; sal = sal + nilai - hpp_ik[t]; sal_ik_l[t] = sal
                put('L2.E3.VOL_IKUTAN', 'b=krim terpisah', t, vik[t]); put('L2.E3.VOL_JUAL_IKUTAN', 'b=krim terpisah', t, jual)
                put('L2.E3.PDPT_IKUTAN', 'b=krim terpisah', t, pdpt_ik[t]); put('L2.E3.HPP_IKUTAN', 'b=krim terpisah', t, hpp_ik[t])
                put('L2.E3.SALDO_IKUTAN', 'b=krim terpisah', t, sal); put('L2.E3.BEBAN_JUAL_IKUTAN', 'b=krim terpisah', t, bj_ik[t])
                put('L2.E3.STOK_IKUTAN_UNIT', 'b=krim terpisah', t, stk)
                for p in PR: put('L2.E3.KREDIT_IKUTAN', f'p={p}', t, kredit[p][t])
        # biaya produksi, WIP, barang jadi
        hpp_tot = [0] * 3; afk_tot = [0] * 3; wip_tot = [0] * 3; jadi_tot = [0] * 3
        for p in PR:
            wip = S(f'L2.{eng}.SALDO_WIP', f'p={p}'); jd = S(f'L2.{eng}.SALDO_JADI', f'p={p}')
            hw = I('L3.PRD04.HARI_INKUBASI_E3', f'p={p}') if eng == 'E3' else I('L2.E2.HARI_WIP', f'p={p}')
            for t in range(3):
                bp = bahan_p[p][t] + upah[p][t] + (0 if 'energi E3 tidak diserap' in M and eng == 'E3' else en[p][t]) + (0 if 'overhead E2 tidak diserap' in M and eng == 'E2' else ovh[p][t]) - (0 if 'kredit krim tidak mengurangi' in M else kredit[p][t])
                hk_ = HKJ[t] if ('barang dalam proses dibagi hari kerja' in M and eng == 'E3') else HK[t]
                w1 = bp * hw / hk_
                sel = bp + wip - w1
                den = e['stokawal'][p][t] + e['volprod'][p][t]
                hu = (jd + sel) / den if den else 0.0
                if 'biaya per unit tanpa saldo awal barang jadi' in M and eng == 'E3': hu = sel / e['volprod'][p][t]
                hpp = e['volp'][p][t] * hu; af = e['hapus'][p][t] * hu
                if 'afkir tidak dibebankan' in M: af = 0.0
                jd = jd + sel - hpp - af; wip = w1
                hpp_tot[t] += hpp; afk_tot[t] += af; wip_tot[t] += w1; jadi_tot[t] += jd
                put(f'L2.{eng}.BIAYA_PROD', f'p={p}', t, bp); put(f'L2.{eng}.SALDO_WIP', f'p={p}', t, w1); put(f'L2.{eng}.BIAYA_SELESAI', f'p={p}', t, sel)
                put(f'L2.{eng}.HPP_UNIT', f'p={p}', t, hu); put(f'L2.{eng}.HPP', f'p={p}', t, hpp); put(f'L2.{eng}.AFKIR', f'p={p}', t, af); put(f'L2.{eng}.SALDO_JADI', f'p={p}', t, jd)
        for t in range(3):
            ifh = hpp_tot[t] + idle[t] + afk_tot[t] + (0 if 'beban pokok krim tidak masuk' in M else hpp_ik[t])
            put(f'L2.{eng}.IF_HPP', '', t, ifh)
            put(f'L2.{eng}.IF_BELI', '', t, sum(R[(f'L2.{eng}.BELI_RP', f'm={m}')][t] for m in MM))
            put(f'L2.{eng}.IF_OVH_TUNAI', '', t, pool_tunai[t] + sum(en[p][t] for p in PR))
            put(f'L2.{eng}.IF_SALDO_PERSEDIAAN', '', t, sum(R[(f'L2.{eng}.SALDO_BAHAN', f'm={m}')][t] for m in MM) + wip_tot[t] + jadi_tot[t] + sal_ik_l[t])
            put(f'L2.{eng}.IF_PDPT_SAMPINGAN', '', t, pdpt_ik[t]); put(f'L2.{eng}.IF_BEBAN_JUAL_ENGINE', '', t, bj_ik[t])
            for c in K3:
                pn = sum(R[(f'L2.{eng}.PDPT_NETO', f'p={p}|c={c}')][t] for p in PR)
                pi = I(f'L2.{eng}.PORSI_INTERNAL', f'c={c}')
                put(f'L2.{eng}.IF_PDPT_NETO', f'c={c}', t, pn); put(f'L2.{eng}.IF_DASAR_PIUTANG', f'c={c}', t, pn * (1 - (0 if 'dasar piutang tanpa internal' in M else pi)))
                put(f'L2.{eng}.IF_VOL_JUAL', f'c={c}', t, sum(e['vol'][(p, c)][t] for p in PR))
            put(f'L2.{eng}.IF_PDPT_INTERNAL', '', t, sum(R[(f'L2.{eng}.IF_PDPT_NETO', f'c={c}')][t] * I(f'L2.{eng}.PORSI_INTERNAL', f'c={c}') for c in K3))
            put(f'L2.{eng}.IF_SDM_DISERAP', '', t, ps * (sdm['LANGSUNG'][t] + sdm['TIDAK_LANGSUNG'][t] + sdm['STAF_PABRIK'][t] + peny_pabrik[t]))
    # ---------- lapis umum yang bergantung pada aliran antar-engine ----------
    for t in range(3):
        g = lambda i, idx='': R[(i, idx)][t]
        intern = g('L2.E2.IF_PDPT_INTERNAL') + g('L2.E3.IF_PDPT_INTERNAL')
        pdpt = sum(g('L2.E2.IF_PDPT_NETO', f'c={c}') + g('L2.E3.IF_PDPT_NETO', f'c={c}') for c in K3) + g('L2.E3.IF_PDPT_SAMPINGAN') - intern
        hpp = g('L2.E2.IF_HPP') + g('L2.E3.IF_HPP') - (0 if 'penjualan internal tidak dieliminasi dari beban pokok' in M else intern)
        put('L2.IF.PDPT_INTERNAL', '', t, intern); put('L1.15.PENDAPATAN', '', t, pdpt); put('L1.15.HPP', '', t, hpp); put('L1.15.LABA_KOTOR', '', t, pdpt - hpp)
        beli = g('L2.E2.IF_BELI') + g('L2.E3.IF_BELI') - (0 if 'pembelian bersih tanpa internal' in M else intern)
        put('L1.14.UTANG_BAHAN', '', t, beli * (1 + 0.11 * 0.9) * 20 / HK[t])
        for c in K3:
            dp = g('L2.E2.IF_DASAR_PIUTANG', f'c={c}') + g('L2.E3.IF_DASAR_PIUTANG', f'c={c}')
            put('L1.14.PIUTANG', f'c={c}', t, dp * 1.11 * I('L1.14.DSO', f'c={c}') / HK[t])
            put('L1.8.KOMISI', f'c={c}', t, (g('L2.E2.IF_PDPT_NETO', f'c={c}') + g('L2.E3.IF_PDPT_NETO', f'c={c}')) * I('L1.8.KOMISI_PCT', f'c={c}'))
            put('L1.8.KIRIM', f'c={c}', t, (g('L2.E2.IF_VOL_JUAL', f'c={c}') + g('L2.E3.IF_VOL_JUAL', f'c={c}')) * I('L1.8.KIRIM_UNIT', f'c={c}'))
        put('L1.9.CEK_SDM_BERSAMA', '', t, g('L2.E2.IF_SDM_DISERAP') + g('L2.E3.IF_SDM_DISERAP') - (sdm['LANGSUNG'][t] + sdm['TIDAK_LANGSUNG'][t] + sdm['STAF_PABRIK'][t] + peny_pabrik[t]))
        put('L1.15.PERSEDIAAN_ENGINE', '', t, g('L2.E2.IF_SALDO_PERSEDIAAN') + g('L2.E3.IF_SALDO_PERSEDIAAN'))
    return R


if __name__ == '__main__':
    R = hitung()
    MS = {}
    for r in csv.DictReader(open('/tmp/p04/hasil.csv', encoding='utf-8')):
        MS.setdefault((r['id'], r['indeks']), {})[r['periode']] = r['nilai']
    beda = 0; n = 0
    for k, v in sorted(R.items()):
        m = MS.get(k)
        if m is None:
            if k[0] != 'L1.15.PERSEDIAAN_ENGINE': print('tidak ada di keluaran mesin:', k)
            continue
        for t in range(3):
            try: mv = float(m.get(P[t], m.get('', 'nan')))
            except ValueError: continue
            n += 1
            if abs(mv - v[t]) > max(0.01, 1e-9 * abs(mv)):
                beda += 1
                if beda <= 60: print('BEDA', k, P[t], 'tangan', round(v[t], 4), 'mesin', round(mv, 4))
    print(f'{n} sel dibandingkan, {beda} beda')
