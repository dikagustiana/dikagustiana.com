"""Pemeriksaan kasar penulis PRD-24: alur volume, unit, jam, utilisasi, shift, harga bahan, resep, menurut KEBIJAKAN.
Dibandingkan dengan keluaran mesin lama di /tmp/p24 bila ada (boleh untuk penulis, tidak untuk penyusun kunci)."""
import csv, math, os
D = '/home/claude/backtest/PRD-24/masukan/'
I = {}
for r in csv.DictReader(open(D + 'isian.csv', encoding='utf-8')):
    I.setdefault((r['id'], r['indeks']), {})[r['periode']] = r['nilai']
def v(i, idx='', per='2027-01', teks=False):
    d = I.get((i, idx), {})
    x = d.get(per, d.get('*'))
    if x is None: return '' if teks else 0.0
    return x if teks else float(x)
P = ['sarung tangan', 'masker medis', 'kasa dan perban', 'produk steril']
C = ['distributor alat kesehatan', 'rumah sakit dan klinik', 'ritel dan apotek', 'ekspor']
S = ['compounding', 'lini celup', 'perakitan masker', 'potong dan lipat kasa', 'sterilisasi', 'inspeksi dan kemas']
M = ['lateks atau nitril', 'bahan kimia compound', 'non-woven dan komponen masker', 'kain kasa dan kapas', 'jasa sterilisasi EO', 'kemasan primer', 'box dan karton']
BLN = ['2027-01', '2027-02', '2027-03']; HK = {'2027-01': 31, '2027-02': 28, '2027-03': 31}
SA = {}
for r in csv.DictReader(open(D + 'saldo_awal.csv', encoding='utf-8')): SA[(r['id'], r['indeks'])] = float(r['nilai'])
H = {}
if os.path.exists('/tmp/p24/hasil.csv'):
    for r in csv.DictReader(open('/tmp/p24/hasil.csv', encoding='utf-8')): H[(r['id'], r['indeks'], r['periode'])] = r['nilai']
def h(i, idx, b):
    x = H.get((i, idx, b), '')
    try: return float(x)
    except ValueError: return 0.0
beda = []
def cocok(nama, i, idx, b, nilai):
    if not H: return
    m = h(i, idx, b)
    if abs(m - nilai) > 1e-6 * max(1, abs(m)): beda.append((nama, idx, b, nilai, m))
vj = {b: {(p, c): v('L3.PRD24.PERMINTAAN', f'p={p}|c={c}', b) * (1 - v('L3.PRD24.TAHAN_IZIN_PCT', f'p={p}', b)) for p in P for c in C} for b in BLN}
stok = {p: SA[('L2.E2.STOK_JADI_UNIT', f'p={p}')] for p in P}
lewat = lambda p, s, b: v('L2.E2.TIDAK_LEWAT', f'p={p}|s={s}', b, True) != 'YA'
def resep(p, m, b):
    if v('L3.PRD24.KELOMPOK_BAHAN', f'm={m}', b, True) == 'FORMULA': return v('L3.PRD24.KOEF_BAHAN', f'p={p}|m={m}', b)
    if m == 'jasa sterilisasi EO':
        q = v('L3.PRD24.BOX_PER_PALET', f'p={p}', b) * v('L3.PRD24.PALET_PER_SIKLUS', '', b)
        return 1 / q if q else 0
    if m == 'kemasan primer': return v('L3.PRD24.KEMASAN_PRIMER_BOX', f'p={p}', b)
    if m == 'box dan karton': return v('L3.PRD24.KARTON_BOX', f'p={p}', b)
    return 0
for i, b in enumerate(BLN):
    nb = BLN[min(i + 1, 2)]
    hk = HK[b] - v('L1.1.HARI_LIBUR', '', b)
    vp = {}; inp = {}; inu = {}
    for p in P:
        jual = sum(vj[b][p, c] for c in C); cocok('VOL_JUAL_P', 'L2.E2.VOL_JUAL_P', f'p={p}', b, jual)
        tgt = sum(vj[nb][p, c] for c in C) * v('L3.PRD24.HARI_FG', f'p={p}', b) / HK[b]
        hap = stok[p] * v('L3.PRD24.HAPUS_PCT', f'p={p}', b); cocok('UNIT_HAPUS', 'L2.E2.UNIT_HAPUS', f'p={p}', b, hap)
        vp[p] = max(0, jual + tgt + hap - stok[p]); stok[p] += vp[p] - jual - hap
        cocok('VOL_PROD', 'L2.E2.VOL_PROD', f'p={p}', b, vp[p])
        for k, s in enumerate(S):
            f = 1
            for s2 in S[k:]:
                if lewat(p, s2, b): f *= 1 - v('L3.PRD24.REJECT_STASIUN', f'p={p}|s={s2}', b)
            inp[p, s] = vp[p] / f if lewat(p, s, b) else 0
            if k == 0: inu[p] = vp[p] / f
            cocok('INPUT_STASIUN', 'L2.E2.INPUT_STASIUN', f'p={p}|s={s}', b, inp[p, s])
        cocok('INPUT_UNIT', 'L2.E2.INPUT_UNIT', f'p={p}', b, inu[p])
        for m in M: cocok('RESEP', 'L2.E2.RESEP', f'p={p}|m={m}', b, resep(p, m, b))
    print(b, 'hari kerja', hk, 'vol prod', {p: round(vp[p], 1) for p in P})
    for s in S:
        sh, js, li = v('L3.PRD24.SHIFT_L3', f's={s}', b), v('L3.PRD24.JAM_SHIFT_L3', f's={s}', b), v('L3.PRD24.LINI_L3', f's={s}', b)
        kotor = hk * sh * js * li
        henti = v('L3.PRD24.HENTI_LAIN_PCT', f's={s}', b) + (v('L3.PRD24.SETUP_JAM', f's={s}', b) * v('L3.PRD24.SETUP_KALI', f's={s}', b) / kotor if kotor else 0)
        jt = kotor * (1 - henti); jps = hk * js * li * (1 - henti)
        jm = sum(inp[p, s] * v('L3.PRD24.JAM_MESIN_STD', f'p={p}|s={s}', b) for p in P)
        kur = max(0, jm - jt); cad = v('L2.E2.SHIFT_CADANGAN', f's={s}', b)
        akt = min(cad, math.ceil(kur / jps)) if cad and jps else 0
        cocok('UTILISASI', 'L2.E2.UTILISASI', f's={s}', b, jm / jt if jt else 0)
        cocok('SHIFT_AKTIF', 'L2.E2.SHIFT_AKTIF', f's={s}', b, akt)
        print(f'   {s:22} jam tersedia {jt:8.1f} jam mesin {jm:8.1f} util {jm/jt:6.3f} kurang/jam_shift {kur/jps:6.3f} shift {akt} util+shift {jm/(jt+akt*jps):6.3f}')
    for m in M:
        po = v('L3.PRD24.HARGA_PO', f'm={m}', b); su = v('L3.PRD24.SUSUT_TERIMA', f'm={m}', b)
        hl = (po * (1 - v('L3.PRD24.POTONGAN_LOT', f'm={m}', b)) + v('L3.PRD24.ONGKOS_ANGKUT', f'm={m}', b)) / (1 - su) if su != 1 else 0
        cocok('HARGA_BAHAN', 'L2.E2.HARGA_BAHAN', f'm={m}', b, hl)
print('beda dengan mesin lama:', len(beda))
for x in beda[:20]: print('  ', x)
