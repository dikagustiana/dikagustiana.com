"""Pemeriksaan kasar penulis PRD-25: alur unit, jam, shift, resep, pemakaian, harga landed, harga rata-rata, afal,
dihitung dari masukan menurut KEBIJAKAN (bukan mesin). Bila ada keluaran mesin lama (argumen 1, hasil.csv),
angka dibandingkan. Mesin hitung tidak dijalankan."""
import csv, math, sys
D = '/home/claude/backtest/PRD-25/masukan/'
I = {}
for r in csv.DictReader(open(D + 'isian.csv', encoding='utf-8')):
    I.setdefault(r['id'], []).append(r)
def v(i, idx='', per='2027-01'):
    hit = None
    for r in I.get(i, []):
        if r['indeks'] == idx and r['periode'] == per: hit = r['nilai']
    if hit is None:
        for r in I.get(i, []):
            if r['indeks'] == idx and r['periode'] == '*': hit = r['nilai']
    if hit is None: return 0.0
    try: return float(hit)
    except ValueError: return hit
SA = {}
for r in csv.DictReader(open(D + 'saldo_awal.csv', encoding='utf-8')):
    SA[(r['id'], r['indeks'])] = float(r['nilai'])
P = ['produk cair (sampo dan sabun cair)', 'deterjen bubuk', 'sabun batangan', 'maklon private label']
C = ['ritel modern', 'distributor dan grosir', 'pemilik merek maklon', 'daring']
S = ['penimbangan dan mixing bulk', 'filling dan capping', 'plodding dan stamping', 'labeling dan packing', 'uji dan rilis']
M = ['bahan baku bulk', 'noodle sabun', 'pewangi dan aktif', 'kemasan primer', 'label', 'karton']
BLN = ['2027-01', '2027-02', '2027-03']; HK = {'2027-01': 31, '2027-02': 28, '2027-03': 31}

H = {}
if len(sys.argv) > 1:
    for r in csv.DictReader(open(sys.argv[1], encoding='utf-8')):
        H[(r['id'], r['indeks'], r['periode'])] = r['nilai']
nbanding = [0, 0]
def banding(i, idx, b, x):
    if not H: return
    y = H.get((i, idx, b))
    if y is None: print('   (tak ada di keluaran)', i, idx, b); return
    try: y = float(y)
    except ValueError: return
    nbanding[0] += 1
    if abs(x - y) > 1e-6 * max(1, abs(y)):
        nbanding[1] += 1; print('   BEDA', i, idx, b, 'hitung', x, 'mesin', y)

def resep(p, m):
    if m == 'bahan baku bulk':
        r = v('L3.PRD25.RENDEMEN_BULK', f'p={p}')
        return v('L3.PRD25.TAKARAN_ISI', f'p={p}') * (1 + v('L3.PRD25.OVERFILL', f'p={p}')) / r if r else 0
    if m == 'noodle sabun': return v('L3.PRD25.NOODLE_PCS', f'p={p}')
    if m == 'pewangi dan aktif': return v('L3.PRD25.PEWANGI_PCS', f'p={p}')
    if m == 'kemasan primer': return v('L3.PRD25.KEMASAN_PCS', f'p={p}')
    if m == 'label': return v('L3.PRD25.LABEL_PCS', f'p={p}')
    if m == 'karton':
        k = v('L3.PRD25.PCS_PER_KARTON', f'p={p}')
        return 1 / k if k else 0

stok = {p: SA[('L2.E2.STOK_JADI_UNIT', f'p={p}')] for p in P}
stokm = {m: SA[('L2.E2.STOK_UNIT', f'm={m}')] for m in M}
saldom = {m: SA[('L2.E2.SALDO_BAHAN', f'm={m}')] for m in M}
jual = {b: {p: sum(v('L2.E2.VOL_JUAL', f'p={p}|c={c}', b) for c in C) for p in P} for b in BLN}
lewat = lambda p, s: v('L2.E2.TIDAK_LEWAT', f'p={p}|s={s}') != 'YA'
idx_upah = 1.0; idx_inf = 1.0
# rencana produksi tiap bulan dulu (perlu pemakaian bulan berikut untuk target stok bahan)
VP = {}; INP = {}; PAKAI = {}
for i, b in enumerate(BLN):
    nb = BLN[min(i + 1, 2)]
    VP[b] = {}; INP[b] = {}
    for p in P:
        tgt = jual[nb][p] * v('L3.PRD25.HARI_FG', f'p={p}', b) / HK[b]
        hapus = stok[p] * v('L3.PRD25.HAPUS_PCT', f'p={p}', b)
        vp = max(0, jual[b][p] + tgt + hapus - stok[p])
        stok[p] += vp - jual[b][p] - hapus
        VP[b][p] = vp
        banding('L2.E2.UNIT_HAPUS', f'p={p}', b, hapus); banding('L2.E2.VOL_PROD', f'p={p}', b, vp)
        banding('L2.E2.STOK_JADI_UNIT', f'p={p}', b, stok[p])
        for k, s in enumerate(S):
            f = 1
            for s2 in S[k:]:
                if lewat(p, s2): f *= 1 - v('L3.PRD25.REJECT_STASIUN', f'p={p}|s={s2}', b)
            INP[b][p, s] = vp / f if lewat(p, s) else 0
            banding('L2.E2.INPUT_STASIUN', f'p={p}|s={s}', b, INP[b][p, s])
        f = 1
        for s2 in S:
            if lewat(p, s2): f *= 1 - v('L3.PRD25.REJECT_STASIUN', f'p={p}|s={s2}', b)
        INP[b][p, 'INPUT'] = vp / f
        banding('L2.E2.INPUT_UNIT', f'p={p}', b, vp / f)
        afal = (vp / f - vp) * v('L3.PRD25.AFAL_JUAL_PCT', f'p={p}') * v('L3.PRD25.NRV_AFAL', f'p={p}')
        banding('L2.E2.PDPT_GRADE2', f'p={p}', b, afal)
    PAKAI[b] = {}
    for m in M:
        tot = 0
        for p in P:
            basis = v('L2.E2.BASIS_PAKAI', f'm={m}')
            q = VP[b][p] if basis == 'BAGUS' else INP[b][p, 'INPUT'] * (1 - v('L3.PRD25.REWORK_L3', f'p={p}'))
            x = resep(p, m) * q * (1 + v('L3.PRD25.SELISIH_PAKAI_STD', f'm={m}'))
            banding('L2.E2.PAKAI', f'p={p}|m={m}', b, x)
            tot += x
        PAKAI[b][m] = tot
        banding('L2.E2.PAKAI_M', f'm={m}', b, tot)

for i, b in enumerate(BLN):
    nb = BLN[min(i + 1, 2)]
    idx_upah *= 1 + v('L1.1.NAIK_UPAH', '', b); idx_inf *= 1 + v('L1.1.INFLASI', '', b)
    hk = HK[b] - v('L1.1.HARI_LIBUR', '', b)
    for m in M:
        sus = v('L3.PRD25.SUSUT_TERIMA', f'm={m}', b)
        landed = (v('L3.PRD25.HARGA_PO', f'm={m}', b) * (1 - v('L3.PRD25.POTONGAN_LOT', f'm={m}', b)) + v('L3.PRD25.ONGKOS_ANGKUT', f'm={m}', b)) / (1 - sus) if sus != 1 else 0
        banding('L2.E2.HARGA_BAHAN', f'm={m}', b, landed)
        tgt = PAKAI[nb][m] * v('L3.PRD25.HARI_STOK', f'm={m}', b) / HK[b]
        beli = max(0, PAKAI[b][m] + tgt - stokm[m])
        rata = (saldom[m] + beli * landed) / (stokm[m] + beli) if stokm[m] + beli else 0
        banding('L2.E2.BELI_RP', f'm={m}', b, beli * landed); banding('L2.E2.HARGA_RATA', f'm={m}', b, rata)
        stokm[m] += beli - PAKAI[b][m]; saldom[m] += beli * landed - PAKAI[b][m] * rata
        banding('L2.E2.SALDO_BAHAN', f'm={m}', b, saldom[m])
    print(b, 'hari kerja', hk, 'vol prod', {p[:12]: round(VP[b][p], 1) for p in P})
    jm_p = {p: 0 for p in P}
    for s in S:
        sh, js, li = v('L3.PRD25.SHIFT_L3', f's={s}'), v('L3.PRD25.JAM_SHIFT_L3', f's={s}'), v('L3.PRD25.LINI_L3', f's={s}')
        kotor = hk * sh * js * li
        henti = v('L3.PRD25.HENTI_LAIN_PCT', f's={s}') + (v('L3.PRD25.SETUP_JAM', f's={s}') * v('L3.PRD25.SETUP_KALI', f's={s}') / kotor if kotor else 0)
        jt = kotor * (1 - henti); jps = hk * js * li * (1 - henti)
        jm = sum(INP[b][p, s] * v('L3.PRD25.JAM_MESIN_STD', f'p={p}|s={s}') for p in P)
        for p in P: jm_p[p] += INP[b][p, s] * v('L3.PRD25.JAM_MESIN_STD', f'p={p}|s={s}')
        kur = max(0, jm - jt); cad = v('L2.E2.SHIFT_CADANGAN', f's={s}')
        akt = min(cad, math.ceil(kur / jps)) if cad and jps else 0
        banding('L2.E2.JAM_TERSEDIA', f's={s}', b, jt); banding('L2.E2.JAM_MESIN', f's={s}', b, jm); banding('L2.E2.SHIFT_AKTIF', f's={s}', b, akt)
        banding('L2.E2.BIAYA_SHIFT', f's={s}', b, akt * v('L2.E2.BIAYA_SHIFT_DASAR', f's={s}') * idx_upah)
        print(f'   {s:28} jam tersedia {jt:8.2f} jam mesin {jm:8.2f} util {jm/jt:6.4f} kurang/jam_shift {kur/jps:6.3f} shift {akt} util_efektif {jm/(jt+akt*jps):6.4f}')
    for p in P: banding('L2.E2.JAM_MESIN_P', f'p={p}', b, jm_p[p])
if H: print('dibandingkan', nbanding[0], 'angka; beda', nbanding[1])
