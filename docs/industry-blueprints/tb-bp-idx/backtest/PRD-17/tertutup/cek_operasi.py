"""Pemeriksaan kasar penulis: alur unit, jam, utilisasi, shift, harga jual dari masukan PRD-17 menurut KEBIJAKAN (bukan mesin).
Bila /tmp/p17/hasil.csv (keluaran mesin lama) ada, beberapa angka dibandingkan dengannya."""
import csv, math, os
D = '/home/claude/backtest/PRD-17/masukan/'
I = {}
for r in csv.DictReader(open(D + 'isian.csv', encoding='utf-8')):
    I.setdefault(r['id'], []).append(r)
def v(i, idx='', per='2027-01'):
    for r in I.get(i, []):
        if r['indeks'] == idx and r['periode'] in ('*', per):
            try: return float(r['nilai'])
            except ValueError: return r['nilai']
    return 0.0
H = {}
if os.path.exists('/tmp/p17/hasil.csv'):
    for r in csv.DictReader(open('/tmp/p17/hasil.csv', encoding='utf-8')):
        H[r['id'], r['indeks'], r['periode']] = r['nilai']
def banding(nama, idx, b, x):
    h = H.get((nama, idx, b))
    if h is None: return ''
    try: d = x - float(h)
    except ValueError: return ''
    return '' if abs(d) < 1e-6 * max(1, abs(x)) else f'  <-- BEDA mesin {float(h):.6g}'
P = ['ember dan tutup', 'botol dan jeriken', 'kantong film cetak']; C = ['distributor dan grosir', 'pabrik pengguna kemasan', 'ritel modern']
S = ['pencampuran', 'molding', 'ekstrusi film', 'cetak dan laminasi', 'potong dan kantong', 'uji dan kemas']
GRUP = {s: v('L3.PRD17.GRUP_STASIUN', f's={s}') for s in S}
BLN = ['2027-01', '2027-02', '2027-03']; HK = {'2027-01': 31, '2027-02': 28, '2027-03': 31}
stok = {'ember dan tutup': 40000, 'botol dan jeriken': 62000, 'kantong film cetak': 440000}
jual = {b: {p: sum(v('L2.E2.VOL_JUAL', f'p={p}|c={c}', b) for c in C) for p in P} for b in BLN}
def jm_unit(p, s):
    if s == 'molding':
        cav = v('L3.PRD17.CAVITY_AKTIF', f'p={p}')
        return v('L3.PRD17.WAKTU_SIKLUS', f'p={p}') / cav if cav else 0
    return v('L3.PRD17.JAM_MESIN_LAIN', f'p={p}|s={s}') if GRUP[s] == 'LAIN' else 0
def landed(m, b):
    su = v('L3.PRD17.SUSUT_TERIMA', f'm={m}', b)
    return (v('L3.PRD17.HARGA_PO', f'm={m}', b) * (1 - v('L3.PRD17.POTONGAN_LOT', f'm={m}', b)) + v('L3.PRD17.ONGKOS_ANGKUT', f'm={m}', b)) / (1 - su) if su != 1 else 0
for i, b in enumerate(BLN):
    hk = HK[b] - v('L1.1.HARI_LIBUR', '', b); nb = BLN[min(i + 1, 2)]
    vp = {}
    for p in P:
        tgt = jual[nb][p] * v('L3.PRD17.HARI_FG', f'p={p}', b) / HK[b]
        vp[p] = max(0, jual[b][p] + tgt - stok[p]); stok[p] += vp[p] - jual[b][p]
    inp = {}
    for p in P:
        for k, s in enumerate(S):
            lewat = v('L2.E2.TIDAK_LEWAT', f'p={p}|s={s}', b) != 'YA'
            f = 1
            for s2 in S[k:]:
                if v('L2.E2.TIDAK_LEWAT', f'p={p}|s={s2}', b) != 'YA': f *= 1 - v('L3.PRD17.REJECT_STASIUN', f'p={p}|s={s2}', b)
            inp[p, s] = vp[p] / f if lewat else 0
    print(b, 'hari kerja', hk, 'vol prod', {p: round(vp[p], 1) for p in P})
    for p in P:
        x = inp[p, S[0]]; print(f'   input produksi {p:20} {x:12.3f}{banding("L2.E2.INPUT_UNIT", "p="+p, b, x)}')
    for s in S:
        sh, js, li = v('L3.PRD17.SHIFT_L3', f's={s}'), v('L3.PRD17.JAM_SHIFT_L3', f's={s}'), v('L3.PRD17.LINI_L3', f's={s}')
        kotor = hk * sh * js * li
        henti = v('L3.PRD17.HENTI_LAIN_PCT', f's={s}') + (v('L3.PRD17.SETUP_JAM', f's={s}') * v('L3.PRD17.SETUP_KALI', f's={s}') / kotor if kotor else 0)
        jt = kotor * (1 - henti); jps = hk * js * li * (1 - henti)
        jm = sum(inp[p, s] * jm_unit(p, s) for p in P)
        kur = max(0, jm - jt); cad = v('L2.E2.SHIFT_CADANGAN', f's={s}')
        akt = min(cad, math.ceil(kur / jps)) if cad and jps else 0
        u = jm / jt if jt else 0
        print(f'   {s:20} henti {henti:.5f} jam tersedia {jt:8.2f} jam mesin {jm:8.2f} util {u:6.4f}{banding("L2.E2.UTILISASI", "s="+s, b, u)} kurang/jam_shift {kur/jps:6.3f} shift {akt} util_dg_shift {jm/(jt+akt*jps):6.4f}')
    for p in P:
        resin = v('L3.PRD17.GRAM_PCS', f'p={p}') * v('L3.PRD17.PORSI_CAMPURAN', f'p={p}|m=resin') / 1000
        h = v('L3.PRD17.HARGA_KONVERSI', f'p={p}') + v('L3.PRD17.PASS_THROUGH', f'p={p}') * landed('resin', b) * resin
        print(f'   harga daftar {p:20} {h:10.4f}{banding("L2.E2.HARGA", "p="+p+"|c="+C[0], b, h)}')
    for m in ['resin', 'masterbatch', 'tinta cetak', 'film laminasi', 'perekat']:
        x = landed(m, b); print(f'   harga landed {m:14} {x:10.4f}{banding("L2.E2.HARGA_LOKAL", "m="+m, b, x)}')
