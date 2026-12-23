"""Pemeriksaan kasar penulis PRD-61 menurut KEBIJAKAN: volume, produksi, input produksi, jam, utilisasi, shift, harga bahan,
garansi, insentif dan retur terutang, PPnBM. Dibandingkan dengan keluaran mesin lama di /tmp/p61 (boleh untuk penulis)."""
import csv, math, os
D = '/home/claude/backtest/PRD-61/masukan/'
I = {}
for r in csv.DictReader(open(D + 'isian.csv', encoding='utf-8')): I.setdefault((r['id'], r['indeks']), {})[r['periode']] = r['nilai']
def v(i, idx='', b='2027-01', teks=False):
    d = I.get((i, idx), {}); x = d.get(b, d.get('*'))
    return ('' if teks else 0.0) if x is None else (x if teks else float(x))
SA = {(r['id'], r['indeks']): float(r['nilai']) for r in csv.DictReader(open(D + 'saldo_awal.csv', encoding='utf-8'))}
H = {(r['id'], r['indeks'], r['periode']): r['nilai'] for r in csv.DictReader(open('/tmp/p61/hasil.csv', encoding='utf-8'))} if os.path.exists('/tmp/p61/hasil.csv') else {}
beda = []; n = [0]
def cocok(i, idx, b, x):
    if not H: return
    n[0] += 1; m = float(H.get((i, idx, b)) or 0)
    if abs(m - x) > 1e-6 * max(1, abs(m)): beda.append((i, idx, b, x, m))
P = ['unit rakitan', 'suku cadang purna jual']; C = ['dealer resmi', 'penjualan armada']; S = ['press dan las', 'cat', 'rakit dan uji akhir']
B = ['2027-01', '2027-02', '2027-03']; HK = {'2027-01': 31, '2027-02': 28, '2027-03': 31}
vj = {b: {(p, c): v('L3.PRD61.VOL_JUAL_PC', f'p={p}|c={c}', b) for p in P for c in C} for b in B}
stok = {p: SA[('L2.E2.STOK_JADI_UNIT', f'p={p}')] for p in P}; gar = {p: SA[('L2.E2.SALDO_GARANSI', f'p={p}')] for p in P}
lewat = lambda p, s: v('L2.E2.TIDAK_LEWAT', f'p={p}|s={s}', teks=True) != 'YA'
for k, b in enumerate(B):
    nb = B[min(k + 1, 2)]; hk = HK[b] - v('L1.1.HARI_LIBUR', '', b); hc = HK[b]
    vp = {}; inp = {}
    for p in P:
        jual = sum(vj[b][p, c] for c in C)
        hap = stok[p] * v('L3.PRD61.AFKIR_PRODUK', f'p={p}', b); cocok('L2.E2.UNIT_HAPUS', f'p={p}', b, hap)
        tgt = sum(vj[nb][p, c] for c in C) * v('L3.PRD61.DIO_JADI_PRODUK', f'p={p}', b) / hc
        vp[p] = max(0, jual + tgt + hap - stok[p]); stok[p] += vp[p] - jual - hap; cocok('L2.E2.VOL_PROD', f'p={p}', b, vp[p])
        f = 1
        for s in reversed(S):
            if lewat(p, s): f *= 1 - v('L3.PRD61.REJECT_PS', f'p={p}|s={s}', b)
            inp[p, s] = vp[p] / f if lewat(p, s) else 0
            cocok('L2.E2.INPUT_STASIUN', f'p={p}|s={s}', b, inp[p, s])
        cocok('L2.E2.INPUT_UNIT', f'p={p}', b, vp[p] / f)
        # garansi
        per = v('L3.PRD61.GARANSI_PER_UNIT', f'p={p}', b) + v('L3.PRD61.PELUANG_RECALL', f'p={p}', b) * v('L3.PRD61.BIAYA_RECALL_UNIT', f'p={p}', b)
        beb = jual * per; pakai = gar[p] * v('L3.PRD61.GARANSI_PAKAI_PRODUK', f'p={p}', b); gar[p] += beb - pakai
        cocok('L2.E2.BEBAN_GARANSI', f'p={p}', b, beb); cocok('L2.E2.SALDO_GARANSI', f'p={p}', b, gar[p])
        dis = ret = pp = 0
        for c in C:
            kot = vj[b][p, c] * v('L3.PRD61.HARGA_DAFTAR', f'p={p}|c={c}', b); d = kot * v('L3.PRD61.INSENTIF_DEALER', f'p={p}|c={c}', b)
            r = (kot - d) * v('L3.PRD61.RETUR_DEALER', f'p={p}|c={c}', b); dis += d; ret += r
            pp += (kot - d - r) * v('L3.PRD61.PPNBM_TARIF_PRODUK', f'p={p}', b) * v('L1.14.DSO', f'c={c}', b)
            pung = (kot - d - r) * v('L3.PRD61.PPNBM_TARIF_PRODUK', f'p={p}', b)
        cocok('L2.E2.LIAB_DISKON', f'p={p}', b, dis * v('L3.PRD61.HARI_INSENTIF', f'p={p}', b) / hc)
        cocok('L2.E2.LIAB_RETUR', f'p={p}', b, ret * v('L2.E2.HARI_LIAB_RETUR', f'p={p}', b) / hc)
        cocok('L2.E2.PIUTANG_PPNBM', f'p={p}', b, pp / hc)
    for s in S:
        jt = hk * v('L3.PRD61.SHIFT_PUSAT', f's={s}', b) * v('L3.PRD61.JAM_SHIFT_PUSAT', f's={s}', b) * v('L3.PRD61.LINI_PUSAT', f's={s}', b) * (1 - v('L3.PRD61.HENTI_PUSAT', f's={s}', b))
        jps = jt / v('L3.PRD61.SHIFT_PUSAT', f's={s}', b)
        jm = sum(inp[p, s] * v('L3.PRD61.JAM_MESIN_UNIT_PS', f'p={p}|s={s}', b) for p in P)
        cad = v('L2.E2.SHIFT_CADANGAN', f's={s}', b); akt = min(cad, math.ceil(max(0, jm - jt) / jps)) if cad else 0
        cocok('L2.E2.UTILISASI', f's={s}', b, jm / jt); cocok('L2.E2.SHIFT_AKTIF', f's={s}', b, akt)
        cocok('L2.E2.BIAYA_SHIFT', f's={s}', b, akt * v('L2.E2.BIAYA_SHIFT_DASAR', f's={s}', b) * (1 + v('L1.1.NAIK_UPAH', '', '2027-01')))
    kit = v('L3.PRD61.HARGA_PABEAN_KIT', '', b) * (1 + v('L3.PRD61.TARIF_BEA_KIT', '', b)) * v('L1.1.KURS', '', b)
    cocok('L2.E2.HARGA_BAHAN', 'm=kit terurai impor', b, kit)
print('dibandingkan', n[0], 'sel; beda dengan mesin lama:', len(beda))
for x in beda[:20]: print('  ', x)
