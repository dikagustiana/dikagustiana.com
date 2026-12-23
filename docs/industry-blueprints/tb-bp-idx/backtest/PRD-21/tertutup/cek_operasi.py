"""Pemeriksaan kasar penulis PRD-21 menurut KEBIJAKAN (bukan rumus): volume, alur unit, rework, jam, henti, utilisasi,
shift, resep, pemakaian (MASUK/PROSES/BAGUS), harga landed, klaim, energi, upah variabel, bagian kegiatan pool.
Dibandingkan dengan keluaran mesin lama di /tmp/p21 bila ada (boleh untuk penulis, tidak untuk penyusun kunci)."""
import csv, math, os
D = '/home/claude/backtest/PRD-21/masukan/'
I = {}
for r in csv.DictReader(open(D + 'isian.csv', encoding='utf-8')):
    I.setdefault((r['id'], r['indeks']), {})[r['periode']] = r['nilai']
def v(i, idx='', per='2027-01', teks=False):
    d = I.get((i, idx), {}); x = d.get(per, d.get('*'))
    if x is None: return '' if teks else 0.0
    return x if teks else float(x)
P = ['garmen FOB atasan', 'garmen FOB bawahan', 'garmen CMT', 'kain jadi']
C = ['pembeli merek FOB', 'pembeli CMT', 'distributor kain', 'ritel dan daring']
S = ['potong', 'jahit', 'washing dan finishing', 'tenun atau rajut', 'celup kain', 'uji dan kemas']
M = ['kain utama', 'benang', 'aksesori', 'zat warna dan kimia', 'karton dan kemasan']
J = ['listrik', 'gas', 'uap']
BLN = ['2027-01', '2027-02', '2027-03']; HK = {'2027-01': 31, '2027-02': 28, '2027-03': 31}
SA = {}
for r in csv.DictReader(open(D + 'saldo_awal.csv', encoding='utf-8')): SA[(r['id'], r['indeks'])] = float(r['nilai'])
H = {}
if os.path.exists('/tmp/p21/hasil.csv'):
    for r in csv.DictReader(open('/tmp/p21/hasil.csv', encoding='utf-8')): H[(r['id'], r['indeks'], r['periode'])] = r['nilai']
def h(i, idx, b):
    try: return float(H.get((i, idx, b), ''))
    except ValueError: return 0.0
beda = []; n = [0]
def cocok(i, idx, b, nilai):
    if not H: return
    n[0] += 1; m = h(i, idx, b)
    if abs(m - nilai) > 1e-7 * max(1, abs(m)): beda.append((i, idx, b, nilai, m))
lewat = lambda p, s: v('L2.E2.TIDAK_LEWAT', f'p={p}|s={s}', '*', True) != 'YA'
idx_infl = 1; idx_upah = 1
stok = {p: SA[('L2.E2.STOK_JADI_UNIT', f'p={p}')] for p in P}
vj = {b: {p: sum(v('L2.E2.VOL_JUAL', f'p={p}|c={c}', b) for c in C) for p in P} for b in BLN}
def resep(p, m, b):
    if m == 'kain utama':
        me = v('L3.PRD21.MARKER_EFF', f'p={p}', b); return v('L3.PRD21.METER_PCS_STD', f'p={p}', b) / me if me else 0
    if m == 'benang': return v('L3.PRD21.BENANG_METER', f'p={p}', b)
    if m == 'aksesori': return v('L3.PRD21.AKSESORI_PCS', f'p={p}', b)
    if m == 'zat warna dan kimia': return v('L3.PRD21.KIMIA_UNIT', f'p={p}', b) * (1 + v('L3.PRD21.ULANG_CELUP_PCT', f'p={p}', b))
    if m == 'karton dan kemasan':
        q = v('L3.PRD21.PCS_PER_KARTON', f'p={p}', b); return 1 / q if q else 0
pakai_bln = {}; jm_tot = {}
for i, b in enumerate(BLN):
    nb = BLN[min(i + 1, 2)]
    idx_infl *= 1 + v('L1.1.INFLASI', '', b); idx_upah *= 1 + v('L1.1.NAIK_UPAH', '', b)
    hk = HK[b] - v('L1.1.HARI_LIBUR', '', b)
    vp = {}; inp = {}; out = {}; inu = {}
    for p in P:
        tgt = vj[nb][p] * v('L3.PRD21.HARI_FG', f'p={p}', b) / HK[b]
        vp[p] = max(0, vj[b][p] + tgt - stok[p]); stok[p] += vp[p] - vj[b][p]
        cocok('L2.E2.VOL_PROD', f'p={p}', b, vp[p]); cocok('L2.E2.STOK_JADI_UNIT', f'p={p}', b, stok[p])
        for k, s in enumerate(S):
            f = 1
            for s2 in S[k:]:
                if lewat(p, s2): f *= 1 - v('L3.PRD21.REJECT_STASIUN', f'p={p}|s={s2}', b)
            inp[p, s] = vp[p] / f if lewat(p, s) else 0
            out[p, s] = inp[p, s] * (1 - v('L3.PRD21.REJECT_STASIUN', f'p={p}|s={s}', b))
            if k == 0: inu[p] = vp[p] / f
            cocok('L2.E2.INPUT_STASIUN', f'p={p}|s={s}', b, inp[p, s]); cocok('L2.E2.OUTPUT_STASIUN', f'p={p}|s={s}', b, out[p, s])
        cocok('L2.E2.INPUT_UNIT', f'p={p}', b, inu[p])
        g2 = (inu[p] - vp[p]) * v('L3.PRD21.AFAL_JUAL_PCT', f'p={p}', b) * v('L3.PRD21.NRV_AFAL', f'p={p}', b)
        cocok('L2.E2.PDPT_GRADE2', f'p={p}', b, g2)
        for c in C:
            hb = v('L3.PRD21.HARGA_FOB_CMT', f'p={p}|c={c}', b)
            kl = max(0, v('L3.PRD21.KONSUMSI_CMT', f'p={p}', b) - v('L3.PRD21.JATAH_KAIN', f'p={p}', b)) * v('L3.PRD21.HARGA_KAIN_PEMBELI', f'p={p}', b) / hb if hb else 0
            cocok('L2.E2.KLAIM_PCT', f'p={p}|c={c}', b, kl)
            vol = v('L2.E2.VOL_JUAL', f'p={p}|c={c}', b); kot = vol * hb; dis = kot * v('L3.PRD21.DISKON_KANAL', f'c={c}', b)
            ret = (kot - dis) * v('L3.PRD21.RETUR_KANAL', f'p={p}|c={c}', b)
            cocok('L2.E2.PDPT_NETO', f'p={p}|c={c}', b, kot - dis - kot * kl - ret)
    # jam orang per unit
    jou = {}
    for p in P:
        for s in S:
            if s == 'jahit':
                e = v('L3.PRD21.EFISIENSI_LINI', f'p={p}', b); jou[p, s] = v('L3.PRD21.SAM_JAM', f'p={p}', b) / e if e else 0
            else: jou[p, s] = v('L3.PRD21.JAM_ORANG_LAIN', f'p={p}|s={s}', b)
    jmp = {p: 0 for p in P}; jop = {p: 0 for p in P}; jms = {}; shift_cost = {}; info = []
    for s in S:
        sh, js, li = v('L3.PRD21.SHIFT_L3', f's={s}', b), v('L3.PRD21.JAM_SHIFT_L3', f's={s}', b), v('L3.PRD21.LINI_L3', f's={s}', b)
        kotor = hk * sh * js * li
        henti = v('L3.PRD21.HENTI_LAIN_PCT', f's={s}', b) + (v('L3.PRD21.SETUP_JAM', f's={s}', b) * v('L3.PRD21.SETUP_KALI', f's={s}', b) / kotor if kotor else 0)
        cocok('L2.E2.HENTI_PCT', f's={s}', b, henti)
        jt = kotor * (1 - henti); jps = hk * js * li * (1 - henti)
        jm = sum(inp[p, s] * v('L3.PRD21.JAM_MESIN_STD', f'p={p}|s={s}', b) for p in P); jms[s] = jm
        for p in P:
            jmp[p] += inp[p, s] * v('L3.PRD21.JAM_MESIN_STD', f'p={p}|s={s}', b); jop[p] += inp[p, s] * jou[p, s]
        kur = max(0, jm - jt); cad = v('L2.E2.SHIFT_CADANGAN', f's={s}', b)
        akt = min(cad, math.ceil(kur / jps)) if cad and jps else 0
        shift_cost[s] = akt * v('L2.E2.BIAYA_SHIFT_DASAR', f's={s}', b) * idx_upah
        cocok('L2.E2.UTILISASI', f's={s}', b, jm / jt if jt else 0); cocok('L2.E2.SHIFT_AKTIF', f's={s}', b, akt)
        cocok('L2.E2.BIAYA_SHIFT', f's={s}', b, shift_cost[s]); cocok('L2.E2.JAM_TERSEDIA', f's={s}', b, jt)
        hc = v('L3.PRD21.ORANG_LINI', f's={s}', b) * li * (sh + akt); cocok('L2.E2.HC_STASIUN', f's={s}', b, hc)
        jo = sum(inp[p, s] * jou[p, s] for p in P); joe = v('L3.PRD21.ORANG_LINI', f's={s}', b) * li * js * hk * (sh + akt)
        info.append(f'{s[:12]:12} util {jm/jt:6.3f} shift {akt} jamorang {jo:8.0f}/{joe:8.0f}')
    print(b, 'hari kerja', hk, '|', '; '.join(info))
    for p in P:
        cocok('L2.E2.JAM_MESIN_P', f'p={p}', b, jmp[p]); cocok('L2.E2.JAM_ORANG_P', f'p={p}', b, jop[p])
        sp = sum(shift_cost[s] * inp[p, s] * v('L3.PRD21.JAM_MESIN_STD', f'p={p}|s={s}', b) / jms[s] for s in S if jms[s])
        cocok('L2.E2.SHIFT_PRODUK', f'p={p}', b, sp)
        en = sum(out[p, s] * v('L3.PRD21.ENERGI_STD', f'p={p}|s={s}|j={j}', b) * v('L3.PRD21.HARGA_ENERGI_L3', f'j={j}', b) for s in S for j in J) * idx_infl
        cocok('L2.E2.ENERGI', f'p={p}', b, en)
        uv = (sum(inp[p, s] * jou[p, s] for s in S if v('L3.PRD21.BASIS_UPAH_L3', f's={s}', b, True) == 'JAM') * v('L1.9.TARIF_JAM_HARIAN', '', b)
              + sum(out[p, s] * v('L3.PRD21.TARIF_BORONG_L3', f's={s}', b) for s in S if v('L3.PRD21.BASIS_UPAH_L3', f's={s}', b, True) == 'BORONG')) * idx_upah
        cocok('L2.E2.UPAH_VAR_PRODUK', f'p={p}', b, uv)
    tj = sum(jmp.values())
    cocok('L2.E2.POOL_LISTRIK_GERAK', '', b, v('L2.E2.POOL_LISTRIK_TARIF', '', b) * tj * idx_infl)
    cocok('L2.E2.POOL_AIR_GERAK', '', b, v('L2.E2.POOL_AIR_TARIF', '', b) * tj * idx_infl)
    # pemakaian
    pm = {}
    for m in M:
        basis = v('L2.E2.BASIS_PAKAI', f'm={m}', b, True) or 'MASUK'
        tot = 0
        for p in P:
            r = resep(p, m, b)
            if basis == 'BAGUS': q = vp[p] * r
            elif basis == 'PROSES': q = sum(out[p, s] for s in S if v('L2.E2.STASIUN_PROSES', f's={s}', b, True) == 'YA') * r
            else: q = inu[p] * (1 - v('L3.PRD21.REWORK_L3', f'p={p}', b)) * r
            q *= 1 + v('L3.PRD21.SELISIH_PAKAI_STD', f'm={m}', b)
            cocok('L2.E2.PAKAI', f'p={p}|m={m}', b, q); tot += q
        pm[m] = tot; cocok('L2.E2.PAKAI_M', f'm={m}', b, tot)
        po = v('L3.PRD21.HARGA_PO', f'm={m}', b); su = v('L3.PRD21.SUSUT_TERIMA', f'm={m}', b)
        hl = (po * (1 - v('L3.PRD21.POTONGAN_LOT', f'm={m}', b)) + v('L3.PRD21.ONGKOS_ANGKUT', f'm={m}', b)) / (1 - su) if su != 1 else 0
        cocok('L2.E2.HARGA_BAHAN', f'm={m}', b, hl)
    pakai_bln[b] = pm
print('sel dibandingkan:', n[0], '| beda dengan mesin lama:', len(beda))
for x in beda[:30]: print('  ', x)
