"""Pemeriksaan kasar penulis PRD-23: alur volume, harga, unit, jam, utilisasi, shift, resep, pemakaian, harga bahan,
upah variabel, energi, afal, pendapatan, menurut kalimat KEBIJAKAN (bukan rumus).
Dibandingkan dengan keluaran mesin lama di /tmp/p23 (sesudah bangun ulang 20 Des; boleh untuk penulis, tidak untuk penyusun kunci).
Pos yang bergantung pada lapis umum (biaya SDM, penyusutan) diambil dari keluaran mesin hanya untuk memeriksa cara alokasi."""
import csv, math, os
D = '/home/claude/backtest/PRD-23/masukan/'
I = {}
for r in csv.DictReader(open(D + 'isian.csv', encoding='utf-8')):
    I.setdefault((r['id'], r['indeks']), {})[r['periode']] = r['nilai']
def v(i, idx='', per='2027-01', teks=False):
    d = I.get((i, idx), {})
    x = d.get(per, d.get('*'))
    if x is None: return '' if teks else 0.0
    return x if teks else float(x)
P = ['kabel instalasi', 'kabel daya', 'panel listrik', 'lampu dan perlengkapan']
C = ['distributor listrik', 'kontraktor dan proyek', 'pabrik pengguna', 'daring']
S = ['drawing dan annealing', 'stranding dan ekstrusi', 'uji dan rilis kabel', 'fabrikasi box panel', 'perakitan dan FAT panel', 'perakitan lampu']
M = ['rod tembaga', 'compound insulasi dan selubung', 'komponen panel', 'pelat baja', 'cat', 'komponen lampu', 'kemasan dan drum']
J = ['listrik', 'gas']
BLN = ['2027-01', '2027-02', '2027-03']; HK = {'2027-01': 31, '2027-02': 28, '2027-03': 31}
L3 = 'L3.PRD23.'
SA = {}
for r in csv.DictReader(open(D + 'saldo_awal.csv', encoding='utf-8')): SA[(r['id'], r['indeks'])] = float(r['nilai'])
H = {}
if os.path.exists('/tmp/p23/hasil.csv'):
    for r in csv.DictReader(open('/tmp/p23/hasil.csv', encoding='utf-8')): H[(r['id'], r['indeks'], r['periode'])] = r['nilai']
def h(i, idx, b):
    x = H.get((i, idx, b), '')
    try: return float(x)
    except ValueError: return 0.0
beda = []; n_cek = [0]
def cocok(nama, i, idx, b, nilai):
    if not H: return
    n_cek[0] += 1
    m = h(i, idx, b)
    if abs(m - nilai) > 1e-7 * max(1, abs(m)): beda.append((nama, idx, b, nilai, m))
grup = {s: v(L3 + 'GRUP_STASIUN', f's={s}', teks=True) for s in S}
basis_upah = {s: v(L3 + 'BASIS_UPAH_L3', f's={s}', teks=True) for s in S}
lewat = lambda p, s, b: v('L2.E2.TIDAK_LEWAT', f'p={p}|s={s}', b, True) != 'YA'
def jam_orang_unit(p, s, b):
    if grup[s] == 'PANEL': return v(L3 + 'JAM_TEKNISI', f'p={p}', b) + v(L3 + 'JAM_PERBAIKAN', f'p={p}', b)
    if grup[s] == 'LAIN': return v(L3 + 'JAM_ORANG_LAIN', f'p={p}|s={s}', b)
    return 0
def resep(p, m, b):
    if m == 'rod tembaga': return v(L3 + 'KG_TEMBAGA_M', f'p={p}', b)
    if m == 'compound insulasi dan selubung': return v(L3 + 'KG_COMPOUND_M', f'p={p}', b)
    if m == 'komponen panel': return v(L3 + 'QTY_KOMPONEN', f'p={p}', b) + v(L3 + 'KOMPONEN_TAMBAHAN', f'p={p}', b)
    if m == 'pelat baja': return v(L3 + 'PELAT_UNIT', f'p={p}', b)
    if m == 'cat': return v(L3 + 'CAT_UNIT', f'p={p}', b)
    if m == 'komponen lampu': return v(L3 + 'KOMPONEN_LAMPU', f'p={p}', b)
    if m == 'kemasan dan drum':
        q = v(L3 + 'PANJANG_DRUM', f'p={p}', b); return 1 / q if q else 0
def vj(p, c, b): return v('L2.E2.VOL_JUAL', f'p={p}|c={c}', b)
stok = {p: SA[('L2.E2.STOK_JADI_UNIT', f'p={p}')] for p in P}
stokm = {m: SA.get(('L2.E2.STOK_UNIT', f'm={m}'), 0) for m in M}
saldom = {m: SA.get(('L2.E2.SALDO_BAHAN', f'm={m}'), 0) for m in M}
# pemakaian semua bulan dulu (target stok bahan memakai bulan berikut)
pakai_all = {}; data = {}
for i, b in enumerate(BLN):
    nb = BLN[min(i + 1, 2)]
    hk = HK[b] - v('L1.1.HARI_LIBUR', '', b)
    vp = {}; inp = {}; out = {}; inu = {}
    for p in P:
        jual = sum(vj(p, c, b) for c in C); cocok('VOL_JUAL_P', 'L2.E2.VOL_JUAL_P', f'p={p}', b, jual)
        tgt = sum(vj(p, c, nb) for c in C) * v(L3 + 'HARI_FG', f'p={p}', b) / HK[b]
        vp[p] = max(0, jual + tgt - stok[p]); stok[p] += vp[p] - jual
        cocok('VOL_PROD', 'L2.E2.VOL_PROD', f'p={p}', b, vp[p]); cocok('STOK_JADI_UNIT', 'L2.E2.STOK_JADI_UNIT', f'p={p}', b, stok[p])
        for k, s in enumerate(S):
            f = 1
            for s2 in S[k:]:
                if lewat(p, s2, b): f *= 1 - v(L3 + 'REJECT_STASIUN', f'p={p}|s={s2}', b)
            inp[p, s] = vp[p] / f if lewat(p, s, b) else 0
            out[p, s] = inp[p, s] * (1 - v(L3 + 'REJECT_STASIUN', f'p={p}|s={s}', b))
            if k == 0: inu[p] = vp[p] / f
            cocok('INPUT_STASIUN', 'L2.E2.INPUT_STASIUN', f'p={p}|s={s}', b, inp[p, s])
            cocok('OUTPUT_STASIUN', 'L2.E2.OUTPUT_STASIUN', f'p={p}|s={s}', b, out[p, s])
            cocok('JAM_ORANG_UNIT', 'L2.E2.JAM_ORANG_UNIT', f'p={p}|s={s}', b, jam_orang_unit(p, s, b))
        cocok('INPUT_UNIT', 'L2.E2.INPUT_UNIT', f'p={p}', b, inu[p])
        for m in M: cocok('RESEP', 'L2.E2.RESEP', f'p={p}|m={m}', b, resep(p, m, b))
        # harga
        hd = v(L3 + 'HARGA_KONVERSI', f'p={p}', b) + v(L3 + 'KG_TEMBAGA_M', f'p={p}', b) * v(L3 + 'HARGA_ACUAN_TEMBAGA', '', b)
        for c in C:
            kot = vj(p, c, b) * hd; dis = kot * v(L3 + 'DISKON_KANAL', f'c={c}', b)
            ret = (kot - dis) * v(L3 + 'RETUR_KANAL', f'p={p}|c={c}', b)
            cocok('HARGA', 'L2.E2.HARGA', f'p={p}|c={c}', b, hd)
            cocok('PDPT_KOTOR', 'L2.E2.PDPT_KOTOR', f'p={p}|c={c}', b, kot)
            cocok('PDPT_NETO', 'L2.E2.PDPT_NETO', f'p={p}|c={c}', b, kot - dis - ret)
        afal = (inu[p] - vp[p]) * v(L3 + 'AFAL_JUAL_PCT', f'p={p}', b) * v(L3 + 'NRV_AFAL', f'p={p}', b)
        cocok('PDPT_GRADE2', 'L2.E2.PDPT_GRADE2', f'p={p}', b, afal)
    # stasiun
    jm = {}; akt = {}; jt = {}; jps = {}
    for s in S:
        sh, js, li = v(L3 + 'SHIFT_L3', f's={s}', b), v(L3 + 'JAM_SHIFT_L3', f's={s}', b), v(L3 + 'LINI_L3', f's={s}', b)
        kotor = hk * sh * js * li
        henti = v(L3 + 'HENTI_LAIN_PCT', f's={s}', b) + (v(L3 + 'SETUP_JAM', f's={s}', b) * v(L3 + 'SETUP_KALI', f's={s}', b) / kotor if kotor else 0)
        jt[s] = kotor * (1 - henti); jps[s] = hk * js * li * (1 - henti)
        jm[s] = sum(inp[p, s] * v(L3 + 'JAM_MESIN_STD', f'p={p}|s={s}', b) for p in P)
        kur = max(0, jm[s] - jt[s]); cad = v('L2.E2.SHIFT_CADANGAN', f's={s}', b)
        akt[s] = min(cad, math.ceil(kur / jps[s])) if cad and jps[s] else 0
        ol = v(L3 + 'ORANG_LINI', f's={s}', b)
        cocok('JAM_TERSEDIA', 'L2.E2.JAM_TERSEDIA', f's={s}', b, jt[s])
        cocok('UTILISASI', 'L2.E2.UTILISASI', f's={s}', b, jm[s] / jt[s] if jt[s] else 0)
        cocok('SHIFT_AKTIF', 'L2.E2.SHIFT_AKTIF', f's={s}', b, akt[s])
        cocok('HC_STASIUN', 'L2.E2.HC_STASIUN', f's={s}', b, ol * li * (sh + akt[s]))
        jo = sum(inp[p, s] * jam_orang_unit(p, s, b) for p in P)
        print(f'   {b} {s:24} tersedia {jt[s]:8.1f} mesin {jm[s]:8.1f} util {jm[s]/jt[s]:6.4f} shift {akt[s]} HC {ol*li*(sh+akt[s]):3.0f} jam orang {jo:8.1f} / dasar {ol*li*sh*js*hk:8.1f}')
    up = max(jm[s] / jt[s] for s in S)
    cocok('UTIL_PENENTU', 'L2.E2.UTIL_PENENTU', '', b, up)
    cocok('FAKTOR_SERAP', 'L2.E2.FAKTOR_SERAP', '', b, min(1, up / v(L3 + 'UTIL_NORMAL', '', b)))
    iu = (1 + v('L1.1.NAIK_UPAH', '', '2027-01'))  # naik upah hanya Januari di masukan ini
    ii = 1
    for b2 in BLN[:i + 1]: ii *= 1 + v('L1.1.INFLASI', '', b2)
    bs = {s: akt[s] * v('L2.E2.BIAYA_SHIFT_DASAR', f's={s}', b) * iu for s in S}
    for s in S: cocok('BIAYA_SHIFT', 'L2.E2.BIAYA_SHIFT', f's={s}', b, bs[s])
    jmp = {p: sum(inp[p, s] * v(L3 + 'JAM_MESIN_STD', f'p={p}|s={s}', b) for s in S) for p in P}
    jop = {p: sum(inp[p, s] * jam_orang_unit(p, s, b) for s in S) for p in P}
    uvp = {}
    for p in P:
        cocok('JAM_MESIN_P', 'L2.E2.JAM_MESIN_P', f'p={p}', b, jmp[p]); cocok('JAM_ORANG_P', 'L2.E2.JAM_ORANG_P', f'p={p}', b, jop[p])
        u = 0
        for s in S:
            if basis_upah[s] == 'JAM': u += inp[p, s] * jam_orang_unit(p, s, b) * v('L1.9.TARIF_JAM_HARIAN', '', b)
            if basis_upah[s] == 'BORONG': u += out[p, s] * v(L3 + 'TARIF_BORONG_L3', f's={s}', b)
        uvp[p] = u * iu
        cocok('UPAH_VAR_PRODUK', 'L2.E2.UPAH_VAR_PRODUK', f'p={p}', b, uvp[p])
        shp = sum(bs[s] * inp[p, s] * v(L3 + 'JAM_MESIN_STD', f'p={p}|s={s}', b) / jm[s] for s in S if jm[s])
        cocok('SHIFT_PRODUK', 'L2.E2.SHIFT_PRODUK', f'p={p}', b, shp)
        en = sum(out[p, s] * v(L3 + 'ENERGI_STD', f'p={p}|s={s}|j={j}', b) * v(L3 + 'HARGA_ENERGI_L3', f'j={j}', b) for s in S for j in J) * ii
        cocok('ENERGI', 'L2.E2.ENERGI', f'p={p}', b, en)
    cocok('UPAH_VARIABEL', 'L2.E2.UPAH_VARIABEL', '', b, sum(uvp.values()))
    # sisa upah langsung menurut jam orang
    sdm = h('L1.9.BIAYA_SDM', 'k=LANGSUNG', b)
    sisa = sdm - sum(uvp.values()) - sum(bs.values())
    for p in P:
        shp = sum(bs[s] * inp[p, s] * v(L3 + 'JAM_MESIN_STD', f'p={p}|s={s}', b) / jm[s] for s in S if jm[s])
        cocok('UPAH_PRODUK', 'L2.E2.UPAH_PRODUK', f'p={p}', b, uvp[p] + shp + sisa * jop[p] / sum(jop.values()))
    # pemakaian
    pk = {}
    for p in P:
        for m in M:
            bp = v('L2.E2.BASIS_PAKAI', f'm={m}', b, True)
            if bp == 'BAGUS': dasar = vp[p]
            elif bp == 'PROSES': dasar = sum(out[p, s] for s in S if v('L2.E2.STASIUN_PROSES', f's={s}', b, True) == 'YA')
            else: dasar = inu[p] * (1 - v(L3 + 'REWORK_L3', f'p={p}', b))
            pk[p, m] = resep(p, m, b) * dasar * (1 + v(L3 + 'SELISIH_PAKAI_STD', f'm={m}', b))
            cocok('PAKAI', 'L2.E2.PAKAI', f'p={p}|m={m}', b, pk[p, m])
    pakai_all[b] = {m: sum(pk[p, m] for p in P) for m in M}
    data[b] = dict(pk=pk)
    for m in M: cocok('PAKAI_M', 'L2.E2.PAKAI_M', f'm={m}', b, pakai_all[b][m])
# harga dan pembelian bahan
for i, b in enumerate(BLN):
    nb = BLN[min(i + 1, 2)]
    for m in M:
        po = v(L3 + 'HARGA_PO', f'm={m}', b); su = v(L3 + 'SUSUT_TERIMA', f'm={m}', b)
        hl = (po * (1 - v(L3 + 'POTONGAN_LOT', f'm={m}', b)) + v(L3 + 'ONGKOS_ANGKUT', f'm={m}', b)) / (1 - su) if su != 1 else 0
        cocok('HARGA_BAHAN', 'L2.E2.HARGA_BAHAN', f'm={m}', b, hl)
        tgt = pakai_all[nb][m] * v(L3 + 'HARI_STOK', f'm={m}', b) / HK[b]
        beli = max(0, pakai_all[b][m] + tgt - stokm[m])
        hr = (saldom[m] + beli * hl) / (stokm[m] + beli) if stokm[m] + beli else 0
        cocok('BELI_RP', 'L2.E2.BELI_RP', f'm={m}', b, beli * hl); cocok('HARGA_RATA', 'L2.E2.HARGA_RATA', f'm={m}', b, hr)
        saldom[m] += beli * hl - pakai_all[b][m] * hr; stokm[m] += beli - pakai_all[b][m]
        cocok('SALDO_BAHAN', 'L2.E2.SALDO_BAHAN', f'm={m}', b, saldom[m])
print('pemeriksaan:', n_cek[0], '| beda dengan mesin lama:', len(beda))
for x in beda[:30]: print('  ', x)
