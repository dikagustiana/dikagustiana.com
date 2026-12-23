"""Pemeriksaan kasar penulis: alur unit, jam, utilisasi, shift per bulan dari masukan PRD-22 menurut KEBIJAKAN (bukan mesin)."""
import csv, math
D = '/home/claude/backtest/PRD-22/masukan/'
I = {}
for r in csv.DictReader(open(D + 'isian.csv', encoding='utf-8')):
    I.setdefault(r['id'], []).append(r)
def v(i, idx='', per='2027-01'):
    for r in I.get(i, []):
        if r['indeks'] == idx and r['periode'] in ('*', per):
            try: return float(r['nilai'])
            except ValueError: return r['nilai']
    return 0.0
P = ['komponen logam', 'ban baru', 'ban vulkanisir']; C = ['OEM', 'aftermarket dan distributor', 'ekspor', 'daring']
S = ['mixing compound', 'komponen dan building', 'curing', 'stamping dan machining', 'pelapisan', 'inspeksi dan kemas']
BLN = ['2027-01', '2027-02', '2027-03']; HK = {'2027-01': 31, '2027-02': 28, '2027-03': 31}
stok = {'komponen logam': 17000, 'ban baru': 1400, 'ban vulkanisir': 270}
jual = {b: {p: sum(v('L2.E2.VOL_JUAL', f'p={p}|c={c}', b) for c in C) for p in P} for b in BLN}
for i, b in enumerate(BLN):
    hk = HK[b] - v('L1.1.HARI_LIBUR', '', b); nb = BLN[min(i + 1, 2)]
    vp = {}
    for p in P:
        tgt = jual[nb][p] * v('L3.PRD22.HARI_FG', f'p={p}', b) / HK[b]
        vp[p] = max(0, jual[b][p] + tgt - stok[p]); stok[p] += vp[p] - jual[b][p]
    inp = {}
    for p in P:
        for k, s in enumerate(S):
            lewat = v('L2.E2.TIDAK_LEWAT', f'p={p}|s={s}', b) != 'YA'
            f = 1
            for s2 in S[k:]:
                if v('L2.E2.TIDAK_LEWAT', f'p={p}|s={s2}', b) != 'YA': f *= 1 - v('L3.PRD22.REJECT_STASIUN', f'p={p}|s={s2}', b)
            inp[p, s] = vp[p] / f if lewat else 0
    print(b, 'hari kerja', hk, 'vol prod', {p: round(vp[p], 1) for p in P})
    for s in S:
        sh, js, li = v('L3.PRD22.SHIFT_L3', f's={s}'), v('L3.PRD22.JAM_SHIFT_L3', f's={s}'), v('L3.PRD22.LINI_L3', f's={s}')
        kotor = hk * sh * js * li
        henti = v('L3.PRD22.HENTI_LAIN_PCT', f's={s}') + v('L3.PRD22.SETUP_JAM', f's={s}') * v('L3.PRD22.SETUP_KALI', f's={s}') / kotor
        jt = kotor * (1 - henti); jps = hk * js * li * (1 - henti)
        jm = sum(inp[p, s] * v('L3.PRD22.JAM_MESIN_STD', f'p={p}|s={s}') for p in P)
        kur = max(0, jm - jt); cad = v('L2.E2.SHIFT_CADANGAN', f's={s}')
        akt = min(cad, math.ceil(kur / jps)) if cad else 0
        print(f'   {s:24} jam tersedia {jt:9.1f} jam mesin {jm:9.1f} util {jm/jt:6.3f} kurang/jam_shift {kur/jps:6.3f} shift {akt} util_efektif {jm/(jt+akt*jps):6.3f}')
