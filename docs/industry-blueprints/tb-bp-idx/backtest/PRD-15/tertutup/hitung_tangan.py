"""Hitung tangan PRD-15 menurut KEBIJAKAN.md (penulis kebijakan), untuk memeriksa kalimat sendiri terhadap keluaran mesin
/tmp/p15 (20 Des 02:25, sesudah registry dibangun ulang 20 Des 01:31; identik dengan /tmp/s7/f/PRD-15). Mesin tidak dijalankan.
Hitungan: kedua engine (E3 ubin, E2 sanitasi), lapis umum yang dipakai engine (SDM, penyusutan pabrik termasuk aset hak guna),
ekspor ke lapis umum, pendapatan dan beban pokok laporan, piutang, utang usaha bahan, komisi, pengiriman.
hitung(M) menerima himpunan nama saklar mutasi (lihat bukti_mutasi.py) untuk menghitung ulang dengan satu kebijakan diubah."""
import csv, math
D = '/home/claude/backtest/PRD-15/'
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


KL = ['toko bangunan dan distributor', 'proyek dan pengembang', 'transfer ke lini sanitasi']
K3 = KL
K2 = KL[:2]
P3 = ['ubin keramik', 'ubin granit porselen']
S3 = ['giling dan spray dryer', 'press', 'glasir dan dekorasi', 'kiln', 'sortir']
M3 = ['tanah liat', 'feldspar', 'pasir silika dan frit', 'glasir', 'tinta digital', 'kemasan dan karton ubin']
J3 = ['gas', 'listrik']
B3 = ['ubin grade kedua', 'afal dan pecahan']
P2 = ['kloset', 'wastafel dan perlengkapan', 'paket kloset dan ubin proyek']
S2 = ['slip casting', 'pengeringan dan rapikan', 'glasir sanitasi', 'pembakaran sanitasi', 'sortir sanitasi']
M2 = ['slip tanah liat dan kaolin', 'feldspar dan silika sanitasi', 'glasir sanitasi', 'cetakan gips', 'kemasan sanitasi', 'ubin lantai paket proyek']
J2 = ['gas', 'listrik']
KEL = ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK', 'JUAL', 'UMUM']
POOLNAMA = ['SDM tidak langsung', 'staf pabrik', 'penyusutan pabrik', 'listrik pabrik', 'air dan utilitas', 'pemeliharaan mesin',
            'pemeliharaan bangunan', 'rumah tangga pabrik', 'mutu dan laboratorium', 'asuransi pabrik']
BASIS = ['JO', 'JO', 'JM', 'JM', 'JM', 'JM', 'LUAS', 'JO', 'VOL', 'JM']
KB3 = {m: I('L3.PRD15.KELOMPOK_BAHAN_E3', f'm={m}', 0, False) for m in M3}
KB2 = {m: I('L3.PRD15.KELOMPOK_BAHAN_E2', f'm={m}', 0, False) for m in M2}


def hitung(M=frozenset()):
    R = {}
    def put(i, idx, t, v): R.setdefault((i, idx), [0.0, 0.0, 0.0])[t] = v
    idx_infl = []; x = 1.0
    for t in range(3): x *= 1 + I('L1.1.INFLASI', '', t); idx_infl.append(x)
    idx_upah = []; x = 1.0
    for t in range(3): x *= 1 + I('L1.1.NAIK_UPAH', '', t); idx_upah.append(x)
    HKJ = [HK[t] - I('L1.1.HARI_LIBUR', '', t) for t in range(3)]
    ps3, ps2 = I('L3.PRD15.PORSI_BERSAMA_E3'), I('L3.PRD15.PORSI_BERSAMA_E2')

    # ---------- lapis umum: penyusutan pabrik (K-62, K-64) ----------
    peny_pabrik = []
    r_ = 0.12 / 12; n_ = 24
    rou0 = 45000000 * (1 - (1 + r_) ** -n_) / r_ * (1 + r_)
    for t in range(3):
        v = 16000000000 / 180                       # lini press dan kiln, tanpa nilai sisa
        if t >= 1: v += (700000000 + 450000000 - 100000000) / 120   # kiln sanitasi baru siap Februari
        if t >= 1: v += rou0 / 24                   # gudang barang jadi sewaan mulai Februari
        peny_pabrik.append(v)
    # ---------- volume dan rencana produksi ----------
    E = {}
    for eng, PR, KN in (('E3', P3, K3), ('E2', P2, K2)):
        vol = {(p, c): [I(f'L2.{eng}.VOL_JUAL', f'p={p}|c={c}', t) for t in range(3)] for p in PR for c in KN}
        volp = {p: [sum(vol[(p, c)][t] for c in KN) for t in range(3)] for p in PR}
        E[eng] = dict(vol=vol, volp=volp)

    def rend3(p, s):
        if s == S3[0]: return 1 - I('L3.PRD15.SUSUT_BODY', f'p={p}')
        if s == S3[1]: return 1 - I('L3.PRD15.REJECT_MENTAH', f'p={p}')
        if s == S3[2]: return I('L2.E3.REND_PCT', f'p={p}|s={s}') or 1.0
        if s == S3[3]: return 1 - I('L3.PRD15.SUSUT_BAKAR', f'p={p}')
        if 'sampel uji tidak mengurangi rendemen sortir' in M:
            return 1 - I('L3.PRD15.PORSI_GRADE_B', f'p={p}') - I('L3.PRD15.PORSI_AFAL', f'p={p}') - I('L3.PRD15.REGRIND_RATE', f'p={p}')
        return 1 - I('L3.PRD15.PORSI_GRADE_B', f'p={p}') - I('L3.PRD15.PORSI_AFAL', f'p={p}') - I('L3.PRD15.REGRIND_RATE', f'p={p}') - I('L3.PRD15.SAMPEL_UJI', f'p={p}')
    def rej2(p, s):
        n = {S2[0]: 'TUANG_REJECT', S2[1]: 'RETAK_KERING', S2[2]: 'REJECT_GLASIR_E2', S2[3]: 'REJECT_BAKAR_E2', S2[4]: 'REJECT_SORTIR_E2'}[s]
        return I('L3.PRD15.' + n, f'p={p}')
    for p in P3:
        for t in range(3): put('L3.PRD15.REND_SORTIR', f'p={p}', t, rend3(p, S3[4]))
    for p in P2:
        u = I('L3.PRD15.UMUR_TUANG', f'p={p}')
        for t in range(3): put('L3.PRD15.RESEP_CETAKAN', f'p={p}', t, 1 / u if u else 0.0)
    for eng, PR, ST in (('E3', P3, S3), ('E2', P2, S2)):
        e = E[eng]; dio = {p: I(f'L2.{eng}.DIO_JADI', f'p={p}') for p in PR}
        stok = {p: S(f'L2.{eng}.STOK_JADI_UNIT', f'p={p}') for p in PR}
        e['volprod'] = {p: [0] * 3 for p in PR}; e['stokawal'] = {p: [0] * 3 for p in PR}
        for t in range(3):
            for p in PR:
                nxt = e['volp'][p][min(t + 1, 2)]
                target = nxt * dio[p] / HK[t]
                if 'target stok jadi dari bulan itu' in M and eng == 'E3': target = e['volp'][p][t] * dio[p] / HK[t]
                vp = max(0.0, e['volp'][p][t] + target - stok[p])
                e['stokawal'][p][t] = stok[p]; e['volprod'][p][t] = vp
                stok[p] = stok[p] + vp - e['volp'][p][t]
                put(f'L2.{eng}.VOL_PROD', f'p={p}', t, vp); put(f'L2.{eng}.STOK_JADI_UNIT', f'p={p}', t, stok[p])
        e['inp'] = {}; e['outp'] = {}; e['input_unit'] = {p: [0] * 3 for p in PR}
        for t in range(3):
            for p in PR:
                for k, s in enumerate(ST):
                    f = 1.0
                    for s2 in ST[k:]:
                        f *= rend3(p, s2) if eng == 'E3' else (1 - rej2(p, s2))
                    inp = e['volprod'][p][t] / f
                    if k == 0: e['input_unit'][p][t] = inp
                    o = inp * (rend3(p, s) if eng == 'E3' else (1 - rej2(p, s)))
                    e['inp'].setdefault((p, s), [0] * 3)[t] = inp; e['outp'].setdefault((p, s), [0] * 3)[t] = o
                    put(f'L2.{eng}.INPUT_STASIUN', f'p={p}|s={s}', t, inp); put(f'L2.{eng}.OUTPUT_STASIUN', f'p={p}|s={s}', t, o)
                put(f'L2.{eng}.INPUT_UNIT', f'p={p}', t, e['input_unit'][p][t])
        def jm_unit(p, s):
            if eng == 'E3':
                l3 = {S3[0]: 'JAM_GILING', S3[1]: 'JAM_PRESS', S3[3]: 'JAM_KILN'}.get(s)
                return I('L3.PRD15.' + l3, f'p={p}') if l3 else I('L2.E3.JAM_MESIN_UNIT', f'p={p}|s={s}')
            if s == S2[3]: return I('L3.PRD15.JAM_KILN_E2', f'p={p}')
            return I('L2.E2.JAM_MESIN_UNIT', f'p={p}|s={s}')
        jo_unit = lambda p, s: I(f'L3.PRD15.JAM_ORANG_{eng}', f'p={p}|s={s}')
        def henti(s):
            if eng == 'E3' and s == S3[1]: return I('L3.PRD15.HENTI_PRESS')
            if eng == 'E3' and s == S3[3]: return I('L3.PRD15.HENTI_KILN')
            if eng == 'E2' and s == S2[3]: return I('L3.PRD15.HENTI_KILN_E2')
            return I(f'L2.{eng}.HENTI_PCT', f's={s}')
        e['jm_ps'] = {(p, s): [e['inp'][(p, s)][t] * jm_unit(p, s) for t in range(3)] for p in PR for s in ST}
        e['jo_ps'] = {(p, s): [e['inp'][(p, s)][t] * jo_unit(p, s) for t in range(3)] for p in PR for s in ST}
        e['jm_s'] = {s: [sum(e['jm_ps'][(p, s)][t] for p in PR) for t in range(3)] for s in ST}
        e['jo_s'] = {s: [sum(e['jo_ps'][(p, s)][t] for p in PR) for t in range(3)] for s in ST}
        e['jm_p'] = {p: [sum(e['jm_ps'][(p, s)][t] for s in ST) for t in range(3)] for p in PR}
        e['jo_p'] = {p: [sum(e['jo_ps'][(p, s)][t] for s in ST) for t in range(3)] for p in PR}
        e['util'] = {}; e['bshift'] = {}
        for s in ST:
            for t in range(3):
                sh, js, ln, hn = I(f'L2.{eng}.SHIFT', f's={s}'), I(f'L2.{eng}.JAM_SHIFT', f's={s}'), I(f'L2.{eng}.LINI', f's={s}'), henti(s)
                ter = HKJ[t] * sh * js * ln * (1 - hn)
                per = HKJ[t] * js * ln * (1 - hn)
                kur = max(0.0, e['jm_s'][s][t] - ter)
                cad = I(f'L2.{eng}.SHIFT_CADANGAN', f's={s}')
                aktif = min(cad, math.ceil(kur / per - 1e-12)) if (cad and per) else 0
                if 'shift tanpa pembulatan' in M and eng == 'E3': aktif = min(cad, kur / per) if (cad and per) else 0
                if 'utilisasi memakai jam shift tambahan' in M and eng == 'E3': ter = ter + aktif * per
                u = e['jm_s'][s][t] / ter if ter else 0.0
                b = aktif * I(f'L2.{eng}.BIAYA_SHIFT_DASAR', f's={s}') * idx_upah[t]
                if 'biaya shift tanpa indeks upah' in M and eng == 'E2': b = aktif * I(f'L2.{eng}.BIAYA_SHIFT_DASAR', f's={s}')
                e['util'].setdefault(s, [0] * 3)[t] = u; e['bshift'].setdefault(s, [0] * 3)[t] = b
                put(f'L2.{eng}.JAM_TERSEDIA', f's={s}', t, ter if 'utilisasi memakai jam shift tambahan' not in M else HKJ[t] * sh * js * ln * (1 - hn))
                put(f'L2.{eng}.JAM_MESIN', f's={s}', t, e['jm_s'][s][t]); put(f'L2.{eng}.UTILISASI', f's={s}', t, u)
                put(f'L2.{eng}.SHIFT_AKTIF', f's={s}', t, aktif); put(f'L2.{eng}.BIAYA_SHIFT', f's={s}', t, b)
                put(f'L2.{eng}.HC_STASIUN', f's={s}', t, I(f'L2.{eng}.ORANG_PER_LINI', f's={s}') * ln * (sh + aktif))
        e['upen'] = [max(e['util'][s][t] for s in ST) for t in range(3)]
        for t in range(3): put(f'L2.{eng}.UTIL_PENENTU', '', t, e['upen'][t])
        for p in PR:
            for t in range(3): put(f'L2.{eng}.JAM_MESIN_P', f'p={p}', t, e['jm_p'][p][t]); put(f'L2.{eng}.JAM_ORANG_P', f'p={p}', t, e['jo_p'][p][t])
        uv = []
        bu_ = lambda s: I(f'L2.{eng}.BASIS_UPAH', f's={s}', 0, False)
        for t in range(3):
            jam = sum(e['jo_s'][s][t] for s in ST if bu_(s) == 'JAM')
            src = e['inp'] if ('borongan dari unit masuk' in M and eng == 'E2') else e['outp']
            bor = sum(sum(src[(p, s)][t] for p in PR) * I(f'L2.{eng}.TARIF_BORONG', f's={s}') for s in ST if bu_(s) == 'BORONG')
            uv.append((jam * I('L1.9.TARIF_JAM_HARIAN') + bor) * idx_upah[t])
            put(f'L2.{eng}.UPAH_VARIABEL', '', t, uv[t])
        e['uv'] = uv
        e['if_uv'] = [uv[t] + sum(e['bshift'][s][t] for s in ST) for t in range(3)]
        for t in range(3): put(f'L2.{eng}.IF_UPAH_VARIABEL', '', t, e['if_uv'][t])
    # ---------- lapis umum SDM ----------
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
    for eng, PR, ST, ps, KN in (('E3', P3, S3, ps3, K3), ('E2', P2, S2, ps2, K2)):
        e = E[eng]
        for t in range(3):
            for p in PR:
                for c in KN:
                    v = e['vol'][(p, c)][t]
                    if eng == 'E3':
                        h = I('L3.PRD15.HARGA_DASAR_SERI', f'p={p}') * (1 + I('L3.PRD15.PREMIUM_SERI', f'p={p}'))
                        if 'premi seri tidak dipakai' in M: h = I('L3.PRD15.HARGA_DASAR_SERI', f'p={p}')
                        put('L3.PRD15.HARGA_SERI', f'p={p}', t, h)
                    else: h = I('L2.E2.HARGA', f'p={p}|c={c}', t)
                    kot = v * h; dis = kot * I(f'L3.PRD15.TRADE_{eng}', f'c={c}'); kl = kot * I(f'L2.{eng}.KLAIM_PCT', f'p={p}|c={c}')
                    ret = (kot - dis) * I(f'L3.PRD15.RETUR_{eng}', f'p={p}|c={c}')
                    if 'retur dari pendapatan kotor' in M: ret = kot * I(f'L3.PRD15.RETUR_{eng}', f'p={p}|c={c}')
                    put(f'L2.{eng}.PDPT_KOTOR', f'p={p}|c={c}', t, kot); put(f'L2.{eng}.PDPT_NETO', f'p={p}|c={c}', t, kot - dis - kl - ret)
        # resep
        def resep(p, m):  # (per unit masuk, per unit jadi)
            if eng == 'E3':
                masuk = I('L3.PRD15.PORSI_BODY', f'p={p}|m={m}') * I('L3.PRD15.KG_BODY_M2', f'p={p}') if KB3[m] == 'BODY' else 0.0
                rk = {'glasir': 'GLASIR_M2', 'tinta digital': 'TINTA_M2', 'kemasan dan karton ubin': 'KEMASAN_M2'}.get(m)
                keluar = I('L3.PRD15.' + rk, f'p={p}') if rk else 0.0
                if 'glasir ubin mengikuti unit masuk' in M and m == 'glasir': return keluar, 0.0
                return masuk, keluar
            if KB2[m] == 'SLIP': return I('L3.PRD15.PORSI_SLIP', f'p={p}|m={m}') * I('L3.PRD15.BERAT_SLIP', f'p={p}'), 0.0
            if m == 'cetakan gips':
                u = I('L3.PRD15.UMUR_TUANG', f'p={p}')
                return (1 / u if u else 0.0), 0.0
            if m == 'glasir sanitasi': return I('L3.PRD15.GLASIR_UNIT', f'p={p}'), 0.0
            if m == 'kemasan sanitasi': return I('L3.PRD15.KEMASAN_UNIT_E2', f'p={p}'), 0.0
            return I('L2.E2.RESEP', f'p={p}|m={m}'), 0.0
        def basis2(m):
            b = I('L2.E2.BASIS_PAKAI', f'm={m}', 0, False)
            if 'ubin paket mengikuti input' in M: b = ''
            return b
        def harga(m, t):
            ln = '_' + eng
            po, on, pt, pp, su = (I('L3.PRD15.' + n + ln, f'm={m}', t) for n in ('HARGA_PO', 'ONGKOS', 'POTONGAN', 'PORSI_POTONG', 'SUSUT_TERIMA'))
            if 'potongan lot tanpa porsi' in M and eng == 'E2': pp = 1.0
            land = po + on - pt * pp
            if eng == 'E3':
                put('L3.PRD15.HARGA_LANDED_E3', f'm={m}', t, land)
                if 'susut terima ubin mengalikan harga' in M: return land * (1 - su)
                return land / (1 - su) if (1 - su) else 0.0
            land = land / (1 - su) if (1 - su) else 0.0
            put('L3.PRD15.HARGA_LANDED_E2', f'm={m}', t, land)
            return land
        if eng == 'E3':
            rw = {p: I('L3.PRD15.REJECT_MENTAH', f'p={p}') * I('L3.PRD15.PORSI_DAUR_MENTAH', f'p={p}') + I('L3.PRD15.REGRIND_RATE', f'p={p}') for p in PR}
            if 'daur ulang ubin tanpa regrind' in M: rw = {p: I('L3.PRD15.REJECT_MENTAH', f'p={p}') * I('L3.PRD15.PORSI_DAUR_MENTAH', f'p={p}') for p in PR}
        else:
            rw = {p: I('L3.PRD15.DAUR_SLIP', f'p={p}') for p in PR}
        if eng == 'E3':
            for p in PR:
                for t in range(3): put('L3.PRD15.REWORK_E3', f'p={p}', t, rw[p])
        MM = M3 if eng == 'E3' else M2
        pakai = {}
        for t in range(3):
            for p in PR:
                for m in MM:
                    rm, rk = resep(p, m)
                    if eng == 'E2' and basis2(m) == 'BAGUS':
                        std = rm * (e['input_unit'][p][t] if 'ubin lantai dari unit dituang' in M else e['volprod'][p][t])
                    elif eng == 'E2' and 'kemasan sanitasi mengikuti unit bagus' in M and m == 'kemasan sanitasi': std = rm * e['volprod'][p][t]
                    else: std = e['input_unit'][p][t] * rm * (1 - rw[p]) + e['volprod'][p][t] * rk
                    pakai.setdefault((p, m), [0] * 3)[t] = std * (1 + I(f'L2.{eng}.SELISIH_PAKAI', f'm={m}'))
                    if eng == 'E3' and t == 0: put('L3.PRD15.RESEP_BODY_E3', f'p={p}|m={m}', 0, rm if KB3[m] == 'BODY' else 0.0)
        for (p, m) in list(R):
            pass
        pakai_m = {m: [sum(pakai[(p, m)][t] for p in PR) for t in range(3)] for m in MM}
        hr = {}
        for m in MM:
            stok = S(f'L2.{eng}.STOK_UNIT', f'm={m}'); sal = S(f'L2.{eng}.SALDO_BAHAN', f'm={m}')
            dio = I(f'L3.PRD15.HARI_STOK_{eng}', f'm={m}')
            for t in range(3):
                tgt = pakai_m[m][min(t + 1, 2)] * dio / HK[t]
                bu = max(0.0, pakai_m[m][t] + tgt - stok); hb = harga(m, t); brp = bu * hb
                rata = (sal + brp) / (stok + bu) if (stok + bu) else 0.0
                prp = pakai_m[m][t] * rata
                stok = stok + bu - pakai_m[m][t]; sal = sal + brp - prp
                hr.setdefault(m, [0] * 3)[t] = rata
                put(f'L2.{eng}.PAKAI_M', f'm={m}', t, pakai_m[m][t]); put(f'L2.{eng}.HARGA_BAHAN', f'm={m}', t, hb); put(f'L2.{eng}.BELI_UNIT', f'm={m}', t, bu)
                put(f'L2.{eng}.BELI_RP', f'm={m}', t, brp); put(f'L2.{eng}.HARGA_RATA', f'm={m}', t, rata); put(f'L2.{eng}.SALDO_BAHAN', f'm={m}', t, sal)
                put(f'L2.{eng}.STOK_UNIT', f'm={m}', t, stok)
        bahan_p = {p: [sum(pakai[(p, m)][t] * hr[m][t] for m in MM) for t in range(3)] for p in PR}
        for p in PR:
            for m in MM:
                for t in range(3): put(f'L2.{eng}.BIAYA_BAHAN', f'p={p}|m={m}', t, pakai[(p, m)][t] * hr[m][t]); put(f'L2.{eng}.PAKAI', f'p={p}|m={m}', t, pakai[(p, m)][t])
        # energi
        def eu(p, s, j):
            if eng == 'E3':
                if s == S3[0]: return I('L3.PRD15.GAS_SPRAY' if j == 'gas' else 'L3.PRD15.LISTRIK_GILING', f'p={p}')
                if s == S3[3] and j == 'gas': return I('L3.PRD15.GAS_KILN', f'p={p}')
                return I('L2.E3.ENERGI_UNIT', f'p={p}|s={s}|j={j}')
            if s == S2[3] and j == 'gas': return I('L3.PRD15.GAS_SAN', f'p={p}')
            if s == S2[0] and j == 'listrik': return I('L3.PRD15.LISTRIK_SLIP', f'p={p}')
            return I('L2.E2.ENERGI_UNIT', f'p={p}|s={s}|j={j}')
        JJ = J3 if eng == 'E3' else J2
        en = {}
        for p in PR:
            for t in range(3):
                if eng == 'E3': base = e['outp'] if 'energi ubin dari unit keluar' in M else e['inp']
                else: base = e['inp'] if 'energi sanitasi dari unit masuk' in M else e['outp']
                v = sum(base[(p, s)][t] * eu(p, s, j) * I(f'L3.PRD15.HARGA_ENERGI_{eng}', f'j={j}') for s in ST for j in JJ) * idx_infl[t]
                en.setdefault(p, [0] * 3)[t] = v; put(f'L2.{eng}.ENERGI', f'p={p}', t, v)
        # pool
        idle = [0] * 3; ovh = {p: [0] * 3 for p in PR}; pool_tunai = [0] * 3
        tetap_serap = [0] * 3
        for t in range(3):
            jm_tot = sum(e['jm_p'][p][t] for p in PR)
            ii = idx_infl[t]
            g_l = I(f'L2.{eng}.POOL_LISTRIK_TARIF') * jm_tot * ii
            g_a = I(f'L2.{eng}.POOL_AIR_TARIF') * jm_tot * ii
            g_m = I(f'L2.{eng}.POOL_PEML_MESIN_TARIF') * jm_tot * ii
            if 'tarif pool listrik tanpa indeks inflasi' in M and eng == 'E3': g_l = g_l / ii
            peny = peny_pabrik[t] * ps
            nil = [sdm['TIDAK_LANGSUNG'][t] * ps, sdm['STAF_PABRIK'][t] * ps, peny,
                   I(f'L2.{eng}.POOL_LISTRIK_DASAR') * ii, I(f'L2.{eng}.POOL_AIR_DASAR') * ii, I(f'L2.{eng}.POOL_PEML_MESIN_DASAR') * ii,
                   I(f'L2.{eng}.POOL_PEML_BANG_DASAR') * ii, I(f'L2.{eng}.POOL_RT_PABRIK_DASAR') * ii, I(f'L2.{eng}.POOL_MUTU_DASAR') * ii,
                   I(f'L2.{eng}.POOL_ASURANSI_PABRIK_DASAR') * ii]
            if 'penyusutan pabrik tanpa porsi bersama' in M and eng == 'E3': nil[2] = peny_pabrik[t]
            pool_tunai[t] = sum(nil[3:]) + g_l + g_a + g_m
            kn = I(f'L3.PRD15.KAP_NORMAL_{eng}')
            fs = min(1.0, e['upen'][t] / kn)
            if 'faktor serap tanpa batas 1' in M and eng == 'E3': fs = e['upen'][t] / kn
            for g, (nm, b) in enumerate(zip(POOLNAMA, BASIS)):
                vp = nil[g] * I(f'L2.{eng}.POOL_VAR_PCT', f'g={nm}'); tp = nil[g] - vp; ts = tp * fs
                if 'beban menganggur dari seluruh pool' in M and eng == 'E3': vp, tp = 0.0, nil[g]; ts = tp * fs
                idle[t] += tp - ts; tetap_serap[t] += ts
                if 'pool mutu dibagi jam mesin' in M and eng == 'E3' and g == 8: b = 'JM'
                drv = {p: {'JO': e['jo_p'][p][t], 'JM': e['jm_p'][p][t], 'VOL': e['volprod'][p][t], 'LUAS': I(f'L2.{eng}.LUAS_PRODUK', f'p={p}')}[b] for p in PR}
                tot = sum(drv.values())
                put(f'L2.{eng}.POOL_NILAI', f'g={nm}', t, nil[g])
                if not tot: idle[t] += vp + ts; continue
                for p in PR: ovh[p][t] += (vp + ts) * drv[p] / tot
            for p in PR:
                og = (g_l + g_a + g_m) * e['jm_p'][p][t] / jm_tot if jm_tot else 0.0
                if 'bagian mengikuti kegiatan dibagi jam orang' in M and eng == 'E2':
                    jo_tot = sum(e['jo_p'][q][t] for q in PR); og = (g_l + g_a + g_m) * e['jo_p'][p][t] / jo_tot
                ovh[p][t] += og
                put(f'L2.{eng}.OVH_GERAK', f'p={p}', t, og)
            put(f'L2.{eng}.IDLE', '', t, idle[t]); put(f'L2.{eng}.FAKTOR_SERAP', '', t, fs)
            put(f'L2.{eng}.POOL_LISTRIK_GERAK', '', t, g_l); put(f'L2.{eng}.POOL_AIR_GERAK', '', t, g_a); put(f'L2.{eng}.POOL_PEML_MESIN_GERAK', '', t, g_m)
            put(f'L2.{eng}.POOL_TUNAI', '', t, pool_tunai[t])
            for p in PR: put(f'L2.{eng}.OVH_PRODUK', f'p={p}', t, ovh[p][t])
            vt = sum(e['volprod'][p][t] for p in PR)
            put(f'L3.PRD15.OVH_TETAP_{eng}', '', t, tetap_serap[t] / vt if vt else 0.0)
        # upah langsung
        upah = {p: [0] * 3 for p in PR}
        for t in range(3):
            jot = sum(e['jo_p'][p][t] for p in PR)
            L = sdm['LANGSUNG'][t] * ps
            for p in PR:
                if eng == 'E3':
                    if 'upah langsung ubin menurut jam mesin' in M:
                        upah[p][t] = L * e['jm_p'][p][t] / sum(e['jm_p'][q][t] for q in PR)
                    else: upah[p][t] = L * e['jo_p'][p][t] / jot
                else:
                    jam = sum(e['jo_ps'][(p, s)][t] for s in ST if I('L2.E2.BASIS_UPAH', f's={s}', 0, False) == 'JAM')
                    src = e['inp'] if 'borongan dari unit masuk' in M else e['outp']
                    bor = sum(src[(p, s)][t] * I('L2.E2.TARIF_BORONG', f's={s}') for s in ST if I('L2.E2.BASIS_UPAH', f's={s}', 0, False) == 'BORONG')
                    uvp = (jam * I('L1.9.TARIF_JAM_HARIAN') + bor) * idx_upah[t]
                    shp = sum(e['bshift'][s][t] * e['jm_ps'][(p, s)][t] / e['jm_s'][s][t] for s in ST if e['jm_s'][s][t])
                    if 'shift sanitasi dibagi menurut jam orang' in M:
                        shp = sum(e['bshift'][s][t] * e['jo_ps'][(p, s)][t] / e['jo_s'][s][t] for s in ST if e['jo_s'][s][t])
                    sisa = L - e['if_uv'][t]
                    if 'sisa upah sanitasi tanpa mengurangi shift' in M: sisa = L - e['uv'][t]
                    upah[p][t] = uvp + shp + sisa * e['jo_p'][p][t] / jot
                    put('L2.E2.UPAH_VAR_PRODUK', f'p={p}', t, uvp); put('L2.E2.SHIFT_PRODUK', f'p={p}', t, shp)
                put(f'L2.{eng}.UPAH_PRODUK', f'p={p}', t, upah[p][t])
        # ikutan E3 / KW E2
        kredit = {p: [0] * 3 for p in PR}; pdpt_ik = [0] * 3; hpp_ik = [0] * 3; bj_ik = [0] * 3; sal_ik = [0] * 3
        if eng == 'E3':
            koef = {(p, b): I('L3.PRD15.PORSI_GRADE_B' if b == B3[0] else 'L3.PRD15.PORSI_AFAL', f'p={p}') for p in PR for b in B3}
            for b in B3:
                hk_ = I('L3.PRD15.HARGA_GRADE_B' if b == B3[0] else 'L3.PRD15.HARGA_AFAL'); bp_ = I('L3.PRD15.BIAYA_IKUT_E3', f'b={b}')
                nrv = hk_ * (1 - bp_)
                if 'ikutan dinilai pada harga jual penuh' in M: nrv = hk_
                basis_s = S3[4]
                if 'ikutan dari unit keluar sortir' in M: vik = [sum(e['outp'][(p, basis_s)][t] * koef[(p, b)] for p in PR) for t in range(3)]
                else: vik = [sum(e['inp'][(p, basis_s)][t] * koef[(p, b)] for p in PR) for t in range(3)]
                stk, sal = S('L2.E3.STOK_IKUTAN_UNIT', f'b={b}'), S('L2.E3.SALDO_IKUTAN', f'b={b}')
                for t in range(3):
                    src = e['outp'] if 'ikutan dari unit keluar sortir' in M else e['inp']
                    for p in PR: kredit[p][t] += src[(p, basis_s)][t] * koef[(p, b)] * nrv
                    nilai = vik[t] * nrv
                    tgt = vik[min(t + 1, 2)] * I('L2.E3.DIO_IKUTAN', f'b={b}') / HK[t]
                    jual = max(0.0, stk + vik[t] - tgt)
                    rata = (sal + nilai) / (stk + vik[t]) if (stk + vik[t]) else 0.0
                    pd = jual * hk_; pdpt_ik[t] += pd; bj_ik[t] += pd * bp_; hpp_ik[t] += jual * rata
                    stk = stk + vik[t] - jual; sal = sal + nilai - jual * rata; sal_ik[t] += sal
                    put('L2.E3.VOL_IKUTAN', f'b={b}', t, vik[t]); put('L2.E3.VOL_JUAL_IKUTAN', f'b={b}', t, jual)
                    put('L2.E3.PDPT_IKUTAN', f'b={b}', t, pd); put('L2.E3.HPP_IKUTAN', f'b={b}', t, jual * rata)
                    put('L2.E3.SALDO_IKUTAN', f'b={b}', t, sal); put('L2.E3.BEBAN_JUAL_IKUTAN', f'b={b}', t, pd * bp_)
                    put('L2.E3.STOK_IKUTAN_UNIT', f'b={b}', t, stk); put('L2.E3.NRV_IKUTAN', f'b={b}', t, nrv)
            for p in PR:
                for t in range(3): put('L2.E3.KREDIT_IKUTAN', f'p={p}', t, kredit[p][t])
        else:
            for t in range(3):
                for p in PR:
                    base = e['input_unit'][p][t] - e['volprod'][p][t]
                    if 'produk KW dari reject sortir saja' in M: base = e['inp'][(p, S2[4])][t] - e['outp'][(p, S2[4])][t]
                    v = base * I('L3.PRD15.GRADE_B_E2', f'p={p}') * I('L3.PRD15.NRV_B_E2', f'p={p}')
                    if 'KW dikurangi daur ulang slip' in M: v *= 1 - rw[p]
                    pdpt_ik[t] += v; put('L2.E2.PDPT_GRADE2', f'p={p}', t, v)
        # biaya produksi
        hpp_tot = [0] * 3; wip_tot = [0] * 3; jadi_tot = [0] * 3
        for p in PR:
            wip = S(f'L2.{eng}.SALDO_WIP', f'p={p}'); jd = S(f'L2.{eng}.SALDO_JADI', f'p={p}')
            hw = I(f'L2.{eng}.HARI_WIP', f'p={p}')
            for t in range(3):
                bp = bahan_p[p][t] + upah[p][t] + (0 if 'energi E3 tidak diserap' in M and eng == 'E3' else en[p][t]) + (0 if 'overhead E2 tidak diserap' in M and eng == 'E2' else ovh[p][t]) - (0 if 'kredit ikutan tidak mengurangi' in M else kredit[p][t])
                w1 = bp * hw / (HKJ[t] if ('barang dalam proses dibagi hari kerja' in M and eng == 'E2') else HK[t])
                sel = bp + wip - w1
                den = e['stokawal'][p][t] + e['volprod'][p][t]
                hu = (jd + sel) / den if den else 0.0
                hpp = e['volp'][p][t] * hu
                jd = jd + sel - hpp; wip = w1
                hpp_tot[t] += hpp; wip_tot[t] += w1; jadi_tot[t] += jd
                put(f'L2.{eng}.BIAYA_PROD', f'p={p}', t, bp); put(f'L2.{eng}.SALDO_WIP', f'p={p}', t, w1); put(f'L2.{eng}.BIAYA_SELESAI', f'p={p}', t, sel)
                put(f'L2.{eng}.HPP_UNIT', f'p={p}', t, hu); put(f'L2.{eng}.HPP', f'p={p}', t, hpp); put(f'L2.{eng}.SALDO_JADI', f'p={p}', t, jd)
        for t in range(3):
            ifh = hpp_tot[t] + idle[t] + (0 if 'beban pokok ikutan tidak masuk' in M else hpp_ik[t])
            put(f'L2.{eng}.IF_HPP', '', t, ifh)
            put(f'L2.{eng}.IF_BELI', '', t, sum(R[(f'L2.{eng}.BELI_RP', f'm={m}')][t] for m in MM))
            put(f'L2.{eng}.IF_OVH_TUNAI', '', t, pool_tunai[t] + sum(en[p][t] for p in PR))
            put(f'L2.{eng}.IF_SALDO_PERSEDIAAN', '', t, sum(R[(f'L2.{eng}.SALDO_BAHAN', f'm={m}')][t] for m in MM) + wip_tot[t] + jadi_tot[t] + sal_ik[t])
            put(f'L2.{eng}.IF_PDPT_SAMPINGAN', '', t, pdpt_ik[t]); put(f'L2.{eng}.IF_BEBAN_JUAL_ENGINE', '', t, bj_ik[t])
            for c in KN:
                pn = sum(R[(f'L2.{eng}.PDPT_NETO', f'p={p}|c={c}')][t] for p in PR)
                pi = I(f'L2.{eng}.PORSI_INTERNAL', f'c={c}')
                put(f'L2.{eng}.IF_PDPT_NETO', f'c={c}', t, pn)
                put(f'L2.{eng}.IF_DASAR_PIUTANG', f'c={c}', t, pn * (1 - (0 if 'dasar piutang tanpa internal' in M else pi)))
                put(f'L2.{eng}.IF_VOL_JUAL', f'c={c}', t, sum(e['vol'][(p, c)][t] for p in PR))
            put(f'L2.{eng}.IF_PDPT_INTERNAL', '', t, sum(R[(f'L2.{eng}.IF_PDPT_NETO', f'c={c}')][t] * I(f'L2.{eng}.PORSI_INTERNAL', f'c={c}') for c in KN))
            put(f'L2.{eng}.IF_SDM_DISERAP', '', t, ps * (sdm['LANGSUNG'][t] + sdm['TIDAK_LANGSUNG'][t] + sdm['STAF_PABRIK'][t] + peny_pabrik[t]))
    # ---------- lapis umum ----------
    for t in range(3):
        g = lambda i, idx='': R.get((i, idx), [0, 0, 0])[t]
        intern = g('L2.E2.IF_PDPT_INTERNAL') + g('L2.E3.IF_PDPT_INTERNAL')
        pdpt = sum(g('L2.E2.IF_PDPT_NETO', f'c={c}') + g('L2.E3.IF_PDPT_NETO', f'c={c}') for c in KL) + g('L2.E3.IF_PDPT_SAMPINGAN') + g('L2.E2.IF_PDPT_SAMPINGAN') - intern
        hpp = g('L2.E2.IF_HPP') + g('L2.E3.IF_HPP') - (0 if 'penjualan internal tidak dieliminasi dari beban pokok' in M else intern)
        put('L2.IF.PDPT_INTERNAL', '', t, intern); put('L1.15.PENDAPATAN', '', t, pdpt); put('L1.15.HPP', '', t, hpp); put('L1.15.LABA_KOTOR', '', t, pdpt - hpp)
        beli = g('L2.E2.IF_BELI') + g('L2.E3.IF_BELI') - (0 if 'pembelian bersih tanpa internal' in M else intern)
        put('L1.14.UTANG_BAHAN', '', t, beli * (1 + 0.11 * 0.9) * 20 / HK[t])
        for c in KL:
            dp = g('L2.E2.IF_DASAR_PIUTANG', f'c={c}') + g('L2.E3.IF_DASAR_PIUTANG', f'c={c}')
            put('L1.14.PIUTANG', f'c={c}', t, dp * 1.11 * I('L1.14.DSO', f'c={c}') / HK[t])
            put('L1.8.KOMISI', f'c={c}', t, (g('L2.E2.IF_PDPT_NETO', f'c={c}') + g('L2.E3.IF_PDPT_NETO', f'c={c}')) * I('L1.8.KOMISI_PCT', f'c={c}'))
            put('L1.8.KIRIM', f'c={c}', t, (g('L2.E2.IF_VOL_JUAL', f'c={c}') + g('L2.E3.IF_VOL_JUAL', f'c={c}')) * I('L1.8.KIRIM_UNIT', f'c={c}'))
        put('L1.9.CEK_SDM_BERSAMA', '', t, g('L2.E2.IF_SDM_DISERAP') + g('L2.E3.IF_SDM_DISERAP') - (sdm['LANGSUNG'][t] + sdm['TIDAK_LANGSUNG'][t] + sdm['STAF_PABRIK'][t] + peny_pabrik[t]))
        put('L1.15.PERSEDIAAN_ENGINE', '', t, g('L2.E2.IF_SALDO_PERSEDIAAN') + g('L2.E3.IF_SALDO_PERSEDIAAN'))
        put('L1.15.PDPT_SAMPINGAN_TB', '', t, g('L2.E2.IF_PDPT_SAMPINGAN') + g('L2.E3.IF_PDPT_SAMPINGAN'))
    return R


def mesin():
    MS = {}
    for r in csv.DictReader(open('/tmp/p15/hasil.csv', encoding='utf-8')):
        MS.setdefault((r['id'], r['indeks']), {})[r['periode']] = r['nilai']
    return MS


if __name__ == '__main__':
    R = hitung()
    MS = mesin()
    beda = 0; n = 0
    for k, v in sorted(R.items()):
        m = MS.get(k)
        if m is None:
            if k[0] not in ('L1.15.PERSEDIAAN_ENGINE', 'L1.15.PDPT_SAMPINGAN_TB'): print('tidak ada di keluaran mesin:', k)
            continue
        for t in range(3):
            if k[0] == 'L3.PRD15.RESEP_BODY_E3' and t > 0: continue
            try: mv = float(m.get(P[t], m.get('', 'nan')))
            except ValueError: continue
            n += 1
            if abs(mv - v[t]) > max(0.01, 1e-9 * abs(mv)):
                beda += 1
                if beda <= 60: print('BEDA', k, P[t], 'tangan', round(v[t], 4), 'mesin', round(mv, 4))
    print(f'{n} sel dibandingkan, {beda} beda')
