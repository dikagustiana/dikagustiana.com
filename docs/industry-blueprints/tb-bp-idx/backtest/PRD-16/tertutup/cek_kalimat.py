"""Pemeriksaan kalimat bagian B-E KEBIJAKAN PRD-16: menghitung engine dengan tangan dari masukan/ menurut kalimat kebijakan,
lalu membandingkan dengan keluaran mesin lama di /tmp/p16 (dibangkitkan penyusun workbook; mesin TIDAK dijalankan penulis).
Hanya L1 yang diambil dari keluaran mesin sebagai angka jadi: hari kerja, indeks, biaya SDM per kelompok, penyusutan per tujuan.
Pemakaian: python3 -I cek_kalimat.py"""
import csv, math, collections
D = '/home/claude/backtest/PRD-16/masukan/'
H = '/tmp/p16/hasil.csv'
PER = ['2027-01', '2027-02', '2027-03']
HK = {'2027-01': 31, '2027-02': 28, '2027-03': 31}

def ix(s):
    return tuple(sorted(tuple(x.split('=', 1)) for x in s.split('|'))) if s else ()

isi = collections.defaultdict(dict)
for r in csv.DictReader(open(D + 'isian.csv', encoding='utf-8')):
    isi[(r['id'], ix(r['indeks']))][r['periode']] = r['nilai']
def v(i, t, **k):
    d = isi.get((i, tuple(sorted(k.items()))))
    if not d: return 0.0
    x = d.get(t, d.get('*'))
    if x is None: return 0.0
    try: return float(x)
    except ValueError: return x
saw = {}
for r in csv.DictReader(open(D + 'saldo_awal.csv', encoding='utf-8')):
    saw[(r['id'], ix(r['indeks']))] = float(r['nilai'])
def s0(i, **k): return saw.get((i, tuple(sorted(k.items()))), 0.0)
hs = {}
for r in csv.DictReader(open(H, encoding='utf-8')):
    hs[(r['id'], ix(r['indeks']), r['periode'])] = r['nilai']
def h(i, t, **k): return float(hs[(i, tuple(sorted(k.items())), t)])

P = ['baja batang dan profil', 'lembaran slitting', 'baja struktur fabrikasi']
C = ['distributor dan toko besi', 'proyek dan kontraktor']
S = ['pemanasan ulang billet', 'rolling mill', 'slitting dan shearing', 'fabrikasi struktur']
M = ['billet', 'hot rolled coil', 'plat dan profil baja', 'kawat las dan cat', 'kemasan dan pengikat']
B = 'scrap mill dan afal'
L = 'L3.PRD16.'; E = 'L2.E3.'
REND = {S[0]: lambda p, t: 1 - v(L + 'SCALE_LOSS', t, p=p), S[1]: lambda p, t: v(L + 'REND_MILL', t, p=p),
        S[2]: lambda p, t: v(L + 'REND_SLIT', t, p=p), S[3]: lambda p, t: v(L + 'REND_FAB', t, p=p)}
JM = {S[0]: 'JAM_FURNACE', S[1]: 'JAM_MILL', S[2]: 'JAM_SLIT', S[3]: 'JAM_LAS'}
HENTI = {S[0]: 'HENTI_FURNACE', S[1]: 'HENTI_MILL', S[2]: 'HENTI_SLIT', S[3]: 'HENTI_FAB'}
KOEF = {S[1]: 'KOEF_SCRAP_MILL', S[2]: 'KOEF_SCRAP_SLIT', S[3]: 'KOEF_SCRAP_FAB'}
LIS = {S[1]: 'LISTRIK_MILL', S[2]: 'LISTRIK_SLIT', S[3]: 'LISTRIK_FAB'}
RES = {'billet': 'RESEP_BILLET', 'hot rolled coil': 'RESEP_COIL', 'plat dan profil baja': 'RESEP_PLAT'}
RESK = {'kawat las dan cat': 'KAWAT_TON', 'kemasan dan pengikat': 'KEMASAN_TON'}
HB = {'billet': 'HARGA_BILLET', 'hot rolled coil': 'HARGA_COIL', 'plat dan profil baja': 'HARGA_PLAT', 'kawat las dan cat': 'HARGA_KAWAT', 'kemasan dan pengikat': 'HARGA_KEMASAN'}
lewat = lambda p, s: v(E + 'TIDAK_LEWAT', '*', p=p, s=s) != 'YA'

K = {}  # (id, indeks-tuple, periode) -> nilai
def put(i, t, x, **k): K[(i, tuple(sorted(k.items())), t)] = x
nxt = lambda t: PER[min(PER.index(t) + 1, 2)]

# penjualan
def harga(p, c, t):
    return (v(L + 'HARGA_ACUAN', t, p=p) + v(L + 'PREMI_HARGA', t, p=p, c=c)) * (1 - v(L + 'PORSI_PENDEK', t, p=p) * v(L + 'DISKON_PENDEK', t, p=p) - (1 - v(L + 'PORSI_GRADE_A', t, p=p)) * v(L + 'DISKON_GRADE_B', t, p=p))
def vj(p, t): return sum(v(E + 'VOL_JUAL', t, p=p, c=c) for c in C)
st = {p: s0(E + 'STOK_JADI_UNIT', p=p) for p in P}; sj = {p: s0(E + 'SALDO_JADI', p=p) for p in P}
sw = {p: s0(E + 'SALDO_WIP', p=p) for p in P}
sb = {m: s0(E + 'STOK_UNIT', m=m) for m in M}; sbr = {m: s0(E + 'SALDO_BAHAN', m=m) for m in M}
si = s0(E + 'STOK_IKUTAN_UNIT', b=B); sir = s0(E + 'SALDO_IKUTAN', b=B)
aset = {c: s0(E + 'SALDO_ASET_KONTRAK', c=c) for c in C}; liab = {c: s0(E + 'SALDO_LIAB_KONTRAK', c=c) for c in C}

def produksi(t, stok):
    vp = {}
    for p in P:
        tgt = vj(p, nxt(t)) * v(L + 'HARI_STOK_JADI', t, p=p) / HK[t]
        hap = stok[p] * v(L + 'SUSUT_OPNAME', t, p=p)
        vp[p] = (max(0, vj(p, t) + tgt + hap - stok[p]), hap)
    return vp
def alur(t, vp):
    inp = {}
    for p in P:
        for i, s in enumerate(S):
            prod = 1.0
            for s2 in S[i:]:
                prod *= REND[s2](p, t) if lewat(p, s2) else 1.0
            inp[p, s] = vp[p] / prod if lewat(p, s) else 0.0
    return inp
def pakai(t, vp, inp):
    u = collections.defaultdict(float); up = {}
    for p in P:
        iu = next(inp[p, s] for s in S if lewat(p, s))
        for m in M:
            x = iu * v(L + RES[m], t, p=p) * (1 - v(L + 'ULANG_FAB', t, p=p)) if m in RES else vp[p] * v(L + RESK[m], t, p=p)
            up[p, m] = x; u[m] += x
    return u, up

# jalan bulan demi bulan, dengan prakiraan bulan berikut untuk target stok bahan dan ikutan
stok_jalan = dict(st)
vp_bulan = {}; stoks = []
for t in PER:
    vp = produksi(t, stok_jalan); vp_bulan[t] = vp
    for p in P: stok_jalan[p] = stok_jalan[p] + vp[p][0] - vj(p, t) - vp[p][1]
selisih = []
def cmp(i, t, x, **k):
    try: m = h(i, t, **k)
    except KeyError: m = 0.0
    if abs(m - x) > 0.01 + 1e-9 * abs(m): selisih.append((i, k, t, m, x))
    put(i, t, x, **k)
for t in PER:
    vp = {p: vp_bulan[t][p][0] for p in P}; hap = {p: vp_bulan[t][p][1] for p in P}
    inp = alur(t, vp)
    vpn = {p: vp_bulan[nxt(t)][p][0] for p in P}; inpn = alur(nxt(t), vpn)
    for p in P:
        cmp(E + 'VOL_PROD', t, vp[p], p=p)
        cmp(E + 'INPUT_UNIT', t, next(inp[p, s] for s in S if lewat(p, s)), p=p)
        for s in S: cmp(E + 'INPUT_STASIUN', t, inp[p, s], p=p, s=s)
        for c in C: cmp(L + 'HARGA_DAFTAR', t, harga(p, c, t), p=p, c=c)
    # pendapatan dan kontrak
    neto = {}
    for p in P:
        for c in C:
            kot = v(E + 'VOL_JUAL', t, p=p, c=c) * harga(p, c, t)
            dis = kot * v(E + 'DISKON_PCT', t, p=p, c=c); kl = kot * v(E + 'KLAIM_PCT', t, p=p, c=c)
            ret = (kot - dis) * v(E + 'RETUR_PCT', t, p=p, c=c)
            neto[p, c] = kot - dis - kl - ret
            cmp(E + 'PDPT_NETO', t, neto[p, c], p=p, c=c)
    for c in C:
        nk = v(L + 'NILAI_KONTRAK', t) if c == 'proyek dan kontraktor' else 0.0
        term = sum(neto[p, c] for p in P) if nk else 0.0
        prog = v(L + 'PCT_SELESAI', t) * nk - term if nk else 0.0
        pos = aset[c] - liab[c] + prog
        aset[c], liab[c] = max(0, pos), -min(0, pos)
        cmp(E + 'TERMIN_BULAN', t, term, c=c); cmp(E + 'PDPT_PROGRES', t, prog, c=c)
        cmp(E + 'SALDO_ASET_KONTRAK', t, aset[c], c=c); cmp(E + 'SALDO_LIAB_KONTRAK', t, liab[c], c=c)
    # kapasitas
    hk = h('L1.1.HARI_KERJA', t); iu = h('L1.1.IDX_UPAH', t); ii = h('L1.1.IDX_INFL', t)
    util = {}; jmp = collections.defaultdict(float); jop = collections.defaultdict(float)
    for s in S:
        jt = hk * v(E + 'SHIFT', t, s=s) * v(E + 'JAM_SHIFT', t, s=s) * v(E + 'LINI', t, s=s) * (1 - v(L + HENTI[s], t))
        jm = sum(inp[p, s] * v(L + JM[s], t, p=p) for p in P)
        for p in P:
            jmp[p] += inp[p, s] * v(L + JM[s], t, p=p); jop[p] += inp[p, s] * v(L + 'JAM_ORANG_TAHAP', t, p=p, s=s)
        jps = hk * v(E + 'JAM_SHIFT', t, s=s) * v(E + 'LINI', t, s=s) * (1 - v(L + HENTI[s], t))
        cad = v(E + 'SHIFT_CADANGAN', t, s=s)
        sa = min(cad, math.ceil(max(0, jm - jt) / jps)) if cad and jps else 0
        util[s] = jm / jt if jt else 0
        cmp(E + 'JAM_TERSEDIA', t, jt, s=s); cmp(E + 'JAM_MESIN', t, jm, s=s); cmp(E + 'SHIFT_AKTIF', t, sa, s=s)
        cmp(E + 'BIAYA_SHIFT', t, sa * v(E + 'BIAYA_SHIFT_DASAR', t, s=s) * iu, s=s)
    up = max(util.values()); cmp(E + 'UTIL_PENENTU', t, up)
    for p in P: cmp(E + 'JAM_MESIN_P', t, jmp[p], p=p); cmp(E + 'JAM_ORANG_P', t, jop[p], p=p)
    # upah variabel: slitting JAM, fabrikasi BORONG
    uv = (sum(inp[p, S[2]] * v(L + 'JAM_ORANG_TAHAP', t, p=p, s=S[2]) for p in P) * v('L1.9.TARIF_JAM_HARIAN', t)
          + sum(inp[p, S[3]] * REND[S[3]](p, t) for p in P if lewat(p, S[3])) * v(E + 'TARIF_BORONG', t, s=S[3])) * iu
    cmp(E + 'UPAH_VARIABEL', t, uv)
    # produk ikutan
    def ikutan(inp_, t_):
        per = {p: sum(inp_[p, s] * v(L + KOEF[s], t_, p=p) for s in KOEF if lewat(p, s)) for p in P}
        return per, sum(per.values())
    ikp, vik = ikutan(inp, t); _, vikn = ikutan(inpn, nxt(t))
    nrv = v(L + 'HARGA_IKUTAN_L3', t, b=B) * (1 - v(L + 'BIAYA_OLAH_IKUTAN', t, b=B))
    tgt = vikn * v(E + 'DIO_IKUTAN', t, b=B) / HK[t]
    jual = max(0, si + vik - tgt); rata = (sir + vik * nrv) / (si + vik)
    hppi = jual * rata; si, sir = si + vik - jual, sir + vik * nrv - hppi
    cmp(E + 'VOL_IKUTAN', t, vik, b=B); cmp(E + 'VOL_JUAL_IKUTAN', t, jual, b=B)
    cmp(E + 'PDPT_IKUTAN', t, jual * v(L + 'HARGA_IKUTAN_L3', t, b=B), b=B); cmp(E + 'HPP_IKUTAN', t, hppi, b=B); cmp(E + 'SALDO_IKUTAN', t, sir, b=B)
    for p in P: cmp(E + 'KREDIT_IKUTAN', t, ikp[p] * nrv, p=p)
    # bahan
    u, upm = pakai(t, vp, inp); un, _ = pakai(nxt(t), vpn, inpn)
    rata_m = {}
    for m in M:
        hb = v(L + HB[m], t) / (1 - v(L + 'POTONGAN_LOT', t, m=m))
        tg = un[m] * v(L + 'HARI_STOK_BAHAN', t, m=m) / HK[t]
        beli = max(0, u[m] + tg - sb[m]); br = beli * hb
        rata_m[m] = (sbr[m] + br) / (sb[m] + beli)
        sb[m] += beli - u[m]; sbr[m] += br - u[m] * rata_m[m]
        cmp(E + 'PAKAI_M', t, u[m], m=m); cmp(E + 'HARGA_BAHAN', t, hb, m=m); cmp(E + 'BELI_RP', t, br, m=m); cmp(E + 'SALDO_BAHAN', t, sbr[m], m=m)
    # energi
    for p in P:
        gas = inp[p, S[0]] * v(L + 'GAS_TON', t, p=p) * (1 + v(L + 'TUNDA_PCT', t, p=p)) * v(L + 'HARGA_GAS', t)
        lis = sum(inp[p, s] * v(L + LIS[s], t, p=p) for s in LIS) * v(L + 'HARGA_LISTRIK', t)
        cmp(E + 'ENERGI', t, (gas + lis) * ii, p=p)
        cmp(L + 'GAS_EFEKTIF', t, v(L + 'GAS_TON', t, p=p) * (1 + v(L + 'TUNDA_PCT', t, p=p)), p=p)
    en = {p: K[(E + 'ENERGI', (('p', p),), t)] for p in P}
    # overhead
    jmt = sum(jmp.values())
    gerak = (v(E + 'POOL_LISTRIK_TARIF', t) + v(E + 'POOL_AIR_TARIF', t) + v(E + 'POOL_PEML_MESIN_TARIF', t)) * jmt * ii
    cmp(E + 'POOL_GERAK_TOTAL', t, gerak)
    pools = [('SDM tidak langsung', h('L1.9.BIAYA_SDM', t, k='TIDAK_LANGSUNG'), 'jo'), ('staf pabrik', h('L1.9.BIAYA_SDM', t, k='STAF_PABRIK'), 'jo'),
             ('penyusutan pabrik', h('L1.11.PENY_TUJUAN', t, u='PABRIK') + h('L1.12.PENY_ROU_TUJUAN', t, u='PABRIK'), 'jm'),
             ('listrik pabrik', v(E + 'POOL_LISTRIK_DASAR', t) * ii, 'jm'), ('air dan utilitas', v(E + 'POOL_AIR_DASAR', t) * ii, 'jm'),
             ('pemeliharaan mesin', v(E + 'POOL_PEML_MESIN_DASAR', t) * ii, 'jm'), ('pemeliharaan bangunan', v(E + 'POOL_PEML_BANG_DASAR', t) * ii, 'luas'),
             ('rumah tangga pabrik', v(E + 'POOL_RT_PABRIK_DASAR', t) * ii, 'jo'), ('mutu dan sanitasi', v(E + 'POOL_MUTU_DASAR', t) * ii, 'vol'),
             ('asuransi pabrik', v(E + 'POOL_ASURANSI_PABRIK_DASAR', t) * ii, 'jm')]
    fs = min(1, up / v(L + 'KAP_NORMAL_L3', t)); cmp(E + 'FAKTOR_SERAP', t, fs)
    basis = {'jo': jop, 'jm': jmp, 'luas': {p: v(E + 'LUAS_PRODUK', t, p=p) for p in P}, 'vol': vp}
    idle = 0; ovh = {p: gerak * jmp[p] / jmt for p in P}
    for g, nilai, bs in pools:
        var = nilai * v(E + 'POOL_VAR_PCT', t, g=g); tet = nilai - var; idle += tet * (1 - fs)
        tot = sum(basis[bs].values())
        for p in P: ovh[p] += (var + tet * fs) * basis[bs][p] / tot
    cmp(E + 'IDLE', t, idle)
    upah = {p: h('L1.9.BIAYA_SDM', t, k='LANGSUNG') * jop[p] / sum(jop.values()) for p in P}
    for p in P:
        cmp(E + 'OVH_PRODUK', t, ovh[p], p=p); cmp(E + 'UPAH_PRODUK', t, upah[p], p=p)
        bp = sum(upm[p, m] * rata_m[m] for m in M) + upah[p] + en[p] + ovh[p] - ikp[p] * nrv
        wip = bp * v(E + 'HARI_WIP', t, p=p) / HK[t]
        sel = bp + sw[p] - wip; sw[p] = wip
        hu = (sj[p] + sel) / (st[p] + vp[p]); hpp = vj(p, t) * hu; af = hap[p] * hu
        st[p] += vp[p] - vj(p, t) - hap[p]; sj[p] += sel - hpp - af
        cmp(E + 'BIAYA_PROD', t, bp, p=p); cmp(E + 'SALDO_WIP', t, wip, p=p); cmp(E + 'HPP_UNIT', t, hu, p=p)
        cmp(E + 'HPP', t, hpp, p=p); cmp(E + 'AFKIR', t, af, p=p); cmp(E + 'SALDO_JADI', t, sj[p], p=p)

ids = sorted({k[0] for k in K})
rinci = [r['id'] for r in csv.DictReader(open('/home/claude/backtest/PRD-16/POS-RINCI.csv', encoding='utf-8'))]
print('sel diperiksa:', len(K), '| id:', len(ids), '| pos rinci tak diperiksa:', [i for i in rinci if i not in ids])
print('selisih > Rp 0,01:', len(selisih))
for x in selisih[:30]: print('  ', x)
