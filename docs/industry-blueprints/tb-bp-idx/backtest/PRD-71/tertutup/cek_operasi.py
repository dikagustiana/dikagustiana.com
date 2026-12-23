"""Pemeriksaan penulis PRD-71: menghitung ulang engine E2 dan lapis khusus dari masukan MENURUT KALIMAT KEBIJAKAN
(bukan dari rumus), lalu membandingkannya dengan keluaran mesin lama di /tmp/p71 (boleh untuk penulis, tidak untuk penyusun kunci).
Biaya SDM, penyusutan pabrik, dan aset hak guna dihitung sendiri menurut K-51..K-58, K-62, K-64."""
import csv, math, os, sys
D = '/home/claude/backtest/PRD-71/masukan/'
I = {}
for r in csv.DictReader(open(D + 'isian.csv', encoding='utf-8')):
    I.setdefault((r['id'], r['indeks']), {})[r['periode']] = r['nilai']
def v(i, idx='', per='2027-01', teks=False):
    d = I.get((i, idx), {})
    x = d.get(per, d.get('*'))
    if x is None: return '' if teks else 0.0
    return x if teks else float(x)
SA = {}
for r in csv.DictReader(open(D + 'saldo_awal.csv', encoding='utf-8')): SA[(r['id'], r['indeks'])] = float(r['nilai'])
sa = lambda i, idx='': SA.get((i, idx), 0.0)
P = ['obat produksi sendiri', 'obat lisensi prinsipal', 'jasa produksi maklon']
C = ['distributor', 'rumah sakit dan program jaminan', 'apotek dan klinik', 'pemberi maklon']
S = ['granulasi dan pencampuran', 'kompresi dan pengisian', 'kemas']
M = ['bahan aktif impor', 'eksipien dan bahan pembantu', 'kemasan primer dan sekunder']
J = 'listrik dan gas ruang bersih'
G = ['SDM tidak langsung', 'staf pabrik', 'penyusutan pabrik', 'listrik pabrik', 'air dan utilitas', 'pemeliharaan mesin',
     'pemeliharaan bangunan', 'rumah tangga pabrik', 'mutu dan laboratorium', 'asuransi pabrik']
BASIS = ['JO', 'JO', 'JM', 'JM', 'JM', 'JM', 'LUAS', 'JO', 'VOL', 'JM']
K = ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK', 'JUAL', 'UMUM']
BLN = ['2027-01', '2027-02', '2027-03']; HK = {'2027-01': 31, '2027-02': 28, '2027-03': 31}
RESEP = {('obat produksi sendiri', M[0]): 'L3.PRD71.RESEP_SENDIRI_API', ('obat produksi sendiri', M[1]): 'L3.PRD71.RESEP_SENDIRI_EKS',
         ('obat produksi sendiri', M[2]): 'L3.PRD71.RESEP_SENDIRI_KMS', ('obat lisensi prinsipal', M[0]): 'L3.PRD71.RESEP_LISENSI_API',
         ('obat lisensi prinsipal', M[1]): 'L3.PRD71.RESEP_LISENSI_EKS', ('obat lisensi prinsipal', M[2]): 'L3.PRD71.RESEP_LISENSI_KMS',
         ('jasa produksi maklon', M[2]): 'L3.PRD71.RESEP_MAKLON_KMS'}
H = {}
if os.path.exists('/tmp/p71/hasil.csv'):
    for r in csv.DictReader(open('/tmp/p71/hasil.csv', encoding='utf-8')): H[(r['id'], r['indeks'], r['periode'])] = r['nilai']
beda = []; n_cek = [0]
def cocok(i, idx, b, nilai):
    if not H: return
    x = H.get((i, idx, b), '')
    try: m = float(x)
    except ValueError: m = 0.0
    n_cek[0] += 1
    if abs(m - nilai) > 1e-6 * max(1, abs(m)): beda.append((i, idx, b, nilai, m))

# --- lapis umum yang dibutuhkan engine
idx_u = idx_i = 1.0
def sdm(b):
    out = {}
    for k in K:
        hc = v('L1.9.HC_DASAR', f'k={k}', b) + v('L1.9.HC_KHUSUS', f'k={k}', b)
        du = (v('L1.9.GAJI_POKOK', f'k={k}', b) + v('L1.9.TUNJANGAN', f'k={k}', b)) * idx_u
        gaji = hc * du * (1 + v('L1.9.LEMBUR_PCT', f'k={k}', b))
        thr = hc * du * v('L1.9.FAKTOR_THR', f'k={k}', b) / 12
        bon = hc * du * v('L1.9.FAKTOR_BONUS', f'k={k}', b) / 12
        bp = 0
        for pr in ['KES', 'JHT', 'JKK', 'JKM', 'JP']:
            bt = v(f'L1.9.BATAS_{pr}', '', b)
            bp += hc * (min(du, bt) if bt else du) * v(f'L1.9.TARIF_{pr}', '', b)
        out[k] = gaji + thr + bon + bp
    return out
# ROU
r = v('L1.12.DISKONTO', 'l=gudang karantina bahan') / 12; a_ = 85e6; n = 36
ROU0 = a_ * (1 - (1 + r) ** -n) / r * (1 + r)

stokj = {p: sa('L2.E2.STOK_JADI_UNIT', f'p={p}') for p in P}
saldoj = {p: sa('L2.E2.SALDO_JADI', f'p={p}') for p in P}
wip = {p: sa('L2.E2.SALDO_WIP', f'p={p}') for p in P}
stokm = {m: sa('L2.E2.STOK_UNIT', f'm={m}') for m in M}
saldom = {m: sa('L2.E2.SALDO_BAHAN', f'm={m}') for m in M}
cadm = {m: sa('L2.E2.CAD_USANG_BAHAN', f'm={m}') for m in M}
cadj = {p: sa('L2.E2.CAD_USANG_JADI', f'p={p}') for p in P}
asethak = {p: sa('L2.E2.ASET_HAK', f'p={p}') for p in P}
peng = sa('L2.E2.SALDO_PENGEMBANGAN'); sisa_awal = peng; cicil_awal = None; kapital_hist = []

def voljual(b):
    return {(p, c): v('L3.PRD71.VOL_JUAL_PC', f'p={p}|c={c}', b) * (1 + v('L1.17.SKEN_VOL', '', b)) for p in P for c in C}
def pakai_m(b, vp_b):
    """pemakaian bahan per bahan untuk volume produksi vp_b"""
    out = {m: 0.0 for m in M}; per = {}
    for p in P:
        f = 1
        for s in S: f *= 1 - v('L3.PRD71.REJECT_PS', f'p={p}|s={s}', b)
        inu = vp_b[p] / f
        for m in M:
            x = inu * (1 - v('L3.PRD71.REWORK_PRODUK', f'p={p}', b)) * (v(RESEP[(p, m)], '', b) if (p, m) in RESEP else 0) * (1 + v('L3.PRD71.SELISIH_PAKAI_M', f'm={m}', b))
            per[p, m] = x; out[m] += x
    return out, per

# volume produksi semua bulan dulu (target stok bahan butuh pemakaian bulan berikut)
VP = {}; st = dict(stokj); HAP = {}
for i, b in enumerate(BLN):
    nb = BLN[min(i + 1, 2)]; vj, vjn = voljual(b), voljual(nb)
    VP[b] = {}; HAP[b] = {}
    for p in P:
        jual = sum(vj[p, c] for c in C)
        tgt = sum(vjn[p, c] for c in C) * v('L3.PRD71.DIO_JADI_PRODUK', f'p={p}', b) / HK[b]
        hap = st[p] * v('L3.PRD71.KEDALUWARSA_PRODUK', f'p={p}', b)
        VP[b][p] = max(0, jual + tgt + hap - st[p]); HAP[b][p] = hap
        st[p] += VP[b][p] - jual - hap
PM = {b: pakai_m(b, VP[b]) for b in BLN}

for i, b in enumerate(BLN):
    nb = BLN[min(i + 1, 2)]
    idx_u *= 1 + v('L1.1.NAIK_UPAH', '', b); idx_i *= 1 + v('L1.1.INFLASI', '', b)
    hk = HK[b] - v('L1.1.HARI_LIBUR', '', b)
    vj = voljual(b)
    # --- B. penjualan
    neto_p = {p: 0.0 for p in P}; rabat_p = {p: 0.0 for p in P}; retur_p = {p: 0.0 for p in P}; uret = {p: 0.0 for p in P}
    for p in P:
        for c in C:
            kotor = vj[p, c] * v('L3.PRD71.HARGA_SALURAN', f'p={p}|c={c}', b) * (1 + v('L1.17.SKEN_HARGA', '', b))
            rb = kotor * v('L3.PRD71.RABAT_SALURAN', f'p={p}|c={c}', b)
            rt = (kotor - rb) * v('L3.PRD71.RETUR_SALURAN', f'p={p}|c={c}', b)
            cocok('L2.E2.PDPT_KOTOR', f'p={p}|c={c}', b, kotor); cocok('L2.E2.RETUR', f'p={p}|c={c}', b, rt)
            neto_p[p] += kotor - rb - rt; rabat_p[p] += rb; retur_p[p] += rt
            uret[p] += vj[p, c] * v('L3.PRD71.RETUR_SALURAN', f'p={p}|c={c}', b)
            cocok('L2.E2.PDPT_NETO', f'p={p}|c={c}', b, kotor - rb - rt)
        cocok('L2.E2.LIAB_DISKON', f'p={p}', b, rabat_p[p] * v('L3.PRD71.HARI_RABAT', f'p={p}', b) / HK[b])
        cocok('L2.E2.LIAB_RETUR', f'p={p}', b, retur_p[p] * v('L3.PRD71.HARI_RETUR', f'p={p}', b) / HK[b])
    roy = max(v('L3.PRD71.ROYALTI_MINIMUM', '', b), neto_p['obat lisensi prinsipal'] * v('L3.PRD71.ROYALTI_LISENSI', '', b))
    cocok('L2.E2.BEBAN_ROYALTI', 'p=obat lisensi prinsipal', b, roy)
    cocok('L2.E2.SALDO_UTANG_ROYALTI', 'p=obat lisensi prinsipal', b, roy * v('L3.PRD71.HARI_BAYAR_ROYALTI_LS', '', b) / HK[b])
    # --- C. kapasitas dan alur unit
    inp = {}; outp = {}; inu = {}
    for p in P:
        cocok('L2.E2.VOL_PROD', f'p={p}', b, VP[b][p]); cocok('L2.E2.UNIT_HAPUS', f'p={p}', b, HAP[b][p])
        for k_, s in enumerate(S):
            f = 1
            for s2 in S[k_:]: f *= 1 - v('L3.PRD71.REJECT_PS', f'p={p}|s={s2}', b)
            inp[p, s] = VP[b][p] / f; outp[p, s] = inp[p, s] * (1 - v('L3.PRD71.REJECT_PS', f'p={p}|s={s}', b))
            if k_ == 0: inu[p] = inp[p, s]
            cocok('L2.E2.INPUT_STASIUN', f'p={p}|s={s}', b, inp[p, s]); cocok('L2.E2.OUTPUT_STASIUN', f'p={p}|s={s}', b, outp[p, s])
        cocok('L2.E2.INPUT_UNIT', f'p={p}', b, inu[p])
    util = {}
    for s in S:
        jt = hk * v('L3.PRD71.SHIFT_TAHAP', f's={s}', b) * v('L3.PRD71.JAM_SHIFT_TAHAP', f's={s}', b) * v('L3.PRD71.LINI_TAHAP', f's={s}', b) * (1 - v('L3.PRD71.HENTI_TAHAP', f's={s}', b))
        jm = sum(inp[p, s] * v('L3.PRD71.JAM_MESIN_UNIT_PS', f'p={p}|s={s}', b) for p in P)
        util[s] = jm / jt if jt else 0
        cocok('L2.E2.JAM_TERSEDIA', f's={s}', b, jt); cocok('L2.E2.UTILISASI', f's={s}', b, util[s])
    upen = max(util.values()); fs = min(1, upen / v('L3.PRD71.KAP_NORMAL_PABRIK', '', b))
    cocok('L2.E2.FAKTOR_SERAP', '', b, fs)
    JM = {p: sum(inp[p, s] * v('L3.PRD71.JAM_MESIN_UNIT_PS', f'p={p}|s={s}', b) for s in S) for p in P}
    JO = {p: sum(inp[p, s] * v('L3.PRD71.JAM_ORANG_UNIT_PS', f'p={p}|s={s}', b) for s in S) for p in P}
    # --- D. bahan
    pm, per = PM[b]; pmn, _ = PM[nb]
    hb = {}; hr = {}; beli_rp = {}
    for m in M:
        if m == M[0]: hb[m] = v('L3.PRD71.HARGA_PABEAN_API', '', b) * (1 + v('L3.PRD71.TARIF_BEA_API', '', b)) * v('L1.1.KURS', '', b)
        elif m == M[1]: hb[m] = v('L3.PRD71.HARGA_EKSIPIEN', '', b)
        else: hb[m] = v('L3.PRD71.HARGA_KEMASAN', '', b)
        hb[m] *= 1 + v('L1.17.SKEN_BAHAN', '', b)
        tgt = pmn[m] * v('L3.PRD71.DIO_BAHAN_M', f'm={m}', b) / HK[b]
        bu = max(0, pm[m] + tgt - stokm[m]); beli_rp[m] = bu * hb[m]
        hr[m] = (saldom[m] + beli_rp[m]) / (stokm[m] + bu) if stokm[m] + bu else 0
        stokm[m] += bu - pm[m]; saldom[m] += beli_rp[m] - pm[m] * hr[m]
        cocok('L2.E2.HARGA_BAHAN', f'm={m}', b, hb[m]); cocok('L2.E2.PAKAI_M', f'm={m}', b, pm[m]); cocok('L2.E2.BELI_RP', f'm={m}', b, beli_rp[m])
        cocok('L2.E2.HARGA_RATA', f'm={m}', b, hr[m]); cocok('L2.E2.SALDO_BAHAN', f'm={m}', b, saldom[m])
    kurs_memo = v('L3.PRD71.HARGA_PABEAN_API', '', b) * (1 + v('L3.PRD71.TARIF_BEA_API', '', b)) * (beli_rp[M[0]] / hb[M[0]]) * (v('L1.1.KURS', '', b) - v('L3.PRD71.KURS_CATAT', '', b))
    cocok('L3.PRD71.KURS_BEDA_MEMO', '', b, kurs_memo)
    bahan_p = {p: sum(per[p, m] * hr[m] for m in M) for p in P}
    ener = {p: sum(outp[p, s] * v('L3.PRD71.ENERGI_PS', f'p={p}|s={s}|j={J}', b) for s in S) * v('L3.PRD71.HARGA_ENERGI_J', f'j={J}', b) * idx_i for p in P}
    for p in P: cocok('L2.E2.ENERGI', f'p={p}', b, ener[p])
    # --- E. pool
    bs = sdm(b); pk = v('L3.PRD71.PORSI_KAPITAL_PENG', '', b)
    for k in K: cocok('L1.9.BIAYA_SDM', f'k={k}', b, bs[k])
    kap = (bs['TIDAK_LANGSUNG'] + bs['STAF_PABRIK']) * pk; kapital_hist.append(kap)
    peny = 60e9 / 240 + 36e9 / 120 + 8e9 / 96 + (4e9 / 120 if b == '2027-03' else 0) + (ROU0 / 36 if b >= '2027-02' else 0)
    jmt = sum(JM.values())
    pool = [bs['TIDAK_LANGSUNG'] * (1 - pk), bs['STAF_PABRIK'] * (1 - pk), peny,
            v('L3.PRD71.ENERGI_POOL', '', b) * idx_i, v('L2.E2.POOL_AIR_DASAR', '', b) * idx_i, v('L3.PRD71.PEML_MESIN_POOL', '', b) * idx_i,
            v('L2.E2.POOL_PEML_BANG_DASAR', '', b) * idx_i, v('L2.E2.POOL_RT_PABRIK_DASAR', '', b) * idx_i, v('L3.PRD71.MUTU_POOL', '', b) * idx_i,
            v('L3.PRD71.ASURANSI_POOL', '', b) * idx_i]
    gerak = sum(v(f'L2.E2.POOL_{x}_TARIF', '', b) for x in ['LISTRIK', 'AIR', 'PEML_MESIN']) * jmt * idx_i
    for gi, g in enumerate(G): cocok('L2.E2.POOL_NILAI', f'g={g}', b, pool[gi])
    basis = {'JO': JO, 'JM': JM, 'VOL': VP[b], 'LUAS': {p: v('L2.E2.LUAS_PRODUK', f'p={p}', b) for p in P}}
    ovh = {p: gerak * JM[p] / jmt for p in P}; idle = 0
    for gi, g in enumerate(G):
        var = pool[gi] * v('L2.E2.POOL_VAR_PCT', f'g={g}', b); tet = pool[gi] - var
        idle += tet * (1 - fs); bb = basis[BASIS[gi]]; tot = sum(bb.values())
        for p in P: ovh[p] += (var + tet * fs) * bb[p] / tot
    cocok('L2.E2.IDLE', '', b, idle)
    for p in P: cocok('L2.E2.OVH_PRODUK', f'p={p}', b, ovh[p])
    upah = {p: bs['LANGSUNG'] * JO[p] / sum(JO.values()) for p in P}
    # --- biaya produk, barang jadi
    hpp_tot = afk = hak_tot = 0
    for p in P:
        bp = bahan_p[p] + upah[p] + ener[p] + ovh[p]
        w = bp * v('L3.PRD71.HARI_WIP_PRODUK', f'p={p}', b) / HK[b]
        sel = bp + wip[p] - w; wip[p] = w
        jual = sum(vj[p, c] for c in C)
        hu = (saldoj[p] + sel) / (stokj[p] + VP[b][p]) if stokj[p] + VP[b][p] else 0
        hpp = jual * hu; af = HAP[b][p] * hu
        saldoj[p] += sel - hpp - af; stokj[p] += VP[b][p] - jual - HAP[b][p]
        hpp_tot += hpp; afk += af
        cocok('L2.E2.UPAH_PRODUK', f'p={p}', b, upah[p]); cocok('L2.E2.BIAYA_PROD', f'p={p}', b, bp); cocok('L2.E2.HPP_UNIT', f'p={p}', b, hu)
        cocok('L2.E2.HPP', f'p={p}', b, hpp); cocok('L2.E2.AFKIR', f'p={p}', b, af); cocok('L2.E2.SALDO_JADI', f'p={p}', b, saldoj[p])
        ah = uret[p] * hu * v('L3.PRD71.HAK_KEMBALI', f'p={p}', b) * v('L3.PRD71.HARI_RETUR', f'p={p}', b) / HK[b]
        cocok('L2.E2.BEBAN_HAK_KEMBALI', f'p={p}', b, asethak[p] - ah); hak_tot += asethak[p] - ah; asethak[p] = ah
    usang = 0
    for m in M:
        c_ = saldom[m] * v('L3.PRD71.USANG_BAHAN', f'm={m}', b); usang += c_ - cadm[m]; cadm[m] = c_
    for p in P:
        c_ = saldoj[p] * v('L3.PRD71.USANG_JADI', f'p={p}', b); usang += c_ - cadj[p]; cadj[p] = c_
    cocok('L2.E2.BEBAN_USANG', '', b, usang)
    # pengembangan
    masa = v('L3.PRD71.MASA_AMORT_PENG', '', b); sisa_masa = v('L2.E2.SISA_MASA_PENGEMBANGAN_AWAL', '', b) or masa
    if i == 0: cicil_awal = min(sisa_awal, sisa_awal / sisa_masa)
    else: cicil_awal = min(sisa_awal, cicil_awal)
    sisa_awal -= cicil_awal
    amort = cicil_awal + sum(x / masa for x in kapital_hist)
    peng += kap - amort
    cocok('L2.E2.KAPITAL_PENGEMBANGAN', '', b, kap); cocok('L2.E2.AMORT_PENGEMBANGAN', '', b, amort); cocok('L2.E2.SALDO_PENGEMBANGAN', '', b, peng)
    hpp_lap = hpp_tot + idle + afk + amort + roy + hak_tot + usang
    cocok('L1.15.HPP', '', b, hpp_lap)
    cocok('L1.15.PENDAPATAN', '', b, sum(neto_p.values()))
    print(b, 'util', {s[:5]: round(util[s], 4) for s in S}, 'serap', round(fs, 4), 'idle', round(idle), 'royalti', round(roy), 'amort', round(amort))
print('sel dibandingkan:', n_cek[0], '| beda dengan mesin lama:', len(beda))
for x in beda[:30]: print('  ', x)
