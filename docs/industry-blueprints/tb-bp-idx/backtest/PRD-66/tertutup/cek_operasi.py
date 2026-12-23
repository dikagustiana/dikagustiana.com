"""Pemeriksaan penulis PRD-66: hitung engine E2 + blok cukai/PPN HT/NRV menurut KEBIJAKAN (bagian B-E), lalu bandingkan
dengan keluaran mesin lama /tmp/p66/hasil.csv (boleh untuk penulis, tidak untuk penyusun kunci).
Angka lapis umum yang dipakai engine (biaya SDM per kelompok, penyusutan pabrik) diambil dari hasil.csv."""
import csv, math, os, sys
D = '/home/claude/backtest/PRD-66/masukan/'
I = {}
for r in csv.DictReader(open(D + 'isian.csv', encoding='utf-8')):
    I.setdefault((r['id'], r['indeks']), {})[r['periode']] = r['nilai']
def v(i, idx='', per='2027-01', teks=False):
    d = I.get((i, idx), {}); x = d.get(per, d.get('*'))
    if x is None: return '' if teks else 0.0
    return x if teks else float(x)
def kosong(i, idx, per): return v(i, idx, per, True) == ''
P = ['kretek mesin', 'kretek lintingan tangan', 'rokok putih mesin']
C = ['distributor wilayah', 'grosir dan pengecer besar']
S = ['racik dan saus', 'linting', 'kemas dan pita']
M = ['tembakau daun', 'cengkeh', 'saus dan perisa', 'kertas rokok dan filter', 'kemasan pak dan karton']
G = ['SDM tidak langsung', 'staf pabrik', 'penyusutan pabrik', 'listrik pabrik', 'air dan utilitas', 'pemeliharaan mesin',
     'pemeliharaan bangunan', 'rumah tangga pabrik', 'mutu dan sanitasi', 'asuransi pabrik']
BLN = ['2027-01', '2027-02', '2027-03']; HK = {'2027-01': 31, '2027-02': 28, '2027-03': 31}
SA = {}
for r in csv.DictReader(open(D + 'saldo_awal.csv', encoding='utf-8')): SA[(r['id'], r['indeks'])] = float(r['nilai'])
sa = lambda i, idx='': SA.get((i, idx), 0.0)
H = {}
for r in csv.DictReader(open('/tmp/p66/hasil.csv', encoding='utf-8')): H[(r['id'], r['indeks'], r['periode'])] = r['nilai']
def h(i, idx, b):
    try: return float(H.get((i, idx, b), ''))
    except ValueError: return 0.0
beda = []; n = [0]
DIPERIKSA = set()
def cocok(i, idx, b, nilai):
    DIPERIKSA.add(i); n[0] += 1; m = h(i, idx, b)
    if abs(m - nilai) > 1e-6 * max(1, abs(m)): beda.append((i, idx, b, nilai, m))
R = {}  # hasil per bulan untuk dipakai pos lain
RS = {'racik dan saus': 'L3.PRD66.SUSUT_RACIK', 'linting': 'L3.PRD66.REJECT_LINTING', 'kemas dan pita': 'L3.PRD66.REJECT_KEMAS'}
DIO = {'tembakau daun': None, 'cengkeh': 'L3.PRD66.HARI_CENGKEH', 'saus dan perisa': 'L3.PRD66.HARI_SAUS',
       'kertas rokok dan filter': 'L3.PRD66.HARI_KERTAS', 'kemasan pak dan karton': 'L3.PRD66.HARI_KEMASAN'}
HG = {'tembakau daun': 'L3.PRD66.HARGA_DAUN', 'cengkeh': 'L3.PRD66.HARGA_CENGKEH', 'saus dan perisa': 'L3.PRD66.HARGA_SAUS',
      'kertas rokok dan filter': 'L3.PRD66.HARGA_KERTAS', 'kemasan pak dan karton': 'L3.PRD66.HARGA_KEMASAN'}
def resep(p, m, b):
    g, isi, ck = v('L3.PRD66.GRAM_BATANG', f'p={p}', b), v('L3.PRD66.ISI_PAK', f'p={p}', b), v('L3.PRD66.PORSI_CENGKEH', f'p={p}', b)
    return {'tembakau daun': g * isi * (1 - ck) / 1000, 'cengkeh': g * isi * ck / 1000,
            'saus dan perisa': v('L3.PRD66.SAUS_PAK', f'p={p}', b), 'kertas rokok dan filter': v('L3.PRD66.KERTAS_PAK', f'p={p}', b),
            'kemasan pak dan karton': v('L3.PRD66.KEMASAN_PAK', f'p={p}', b)}[m]
def dio(m, b): return v('L3.PRD66.HARI_SIMPAN_DAUN', '', b) + v('L3.PRD66.HARI_MATANG', '', b) if m == 'tembakau daun' else v(DIO[m], '', b)
def sel(m, b):
    if m == 'tembakau daun': return v('L3.PRD66.SUSUT_SIMPAN_DAUN', '', b) + v('L3.PRD66.SELISIH_GRAM', '', b)
    if m == 'cengkeh': return v('L3.PRD66.SUSUT_SIMPAN_CENGKEH', '', b) + v('L3.PRD66.SELISIH_GRAM', '', b)
    return 0.0
def vj(p, c, b): return v('L3.PRD66.VOL_PAK', f'p={p}|c={c}', b)
def unit_alur(b, vp):
    inp, out = {}, {}
    for p in P:
        for k, s in enumerate(S):
            f = 1
            for s2 in S[k:]: f *= 1 - v(RS[s2], f'p={p}', b)
            inp[p, s] = vp[p] / f; out[p, s] = inp[p, s] * (1 - v(RS[s], f'p={p}', b))
    return inp, out
def pakai_m(b, vp):
    inp, out = unit_alur(b, vp); pk = {}
    for p in P:
        for m in M:
            bs = v('L2.E2.BASIS_PAKAI', f'm={m}', b, True)
            q = vp[p] if bs == 'BAGUS' else out[p, 'linting'] if bs == 'PROSES' else inp[p, S[0]]
            pk[p, m] = q * resep(p, m, b) * (1 + sel(m, b))
    return pk
# volume produksi tiga bulan dulu (target memakai bulan berikut)
stok = {p: sa('L2.E2.STOK_JADI_UNIT', f'p={p}') for p in P}; VP = {}; HAP = {}; STA = {}
for i, b in enumerate(BLN):
    nb = BLN[min(i + 1, 2)]; VP[b] = {}; HAP[b] = {}; STA[b] = dict(stok)
    for p in P:
        jual = sum(vj(p, c, b) for c in C); tgt = sum(vj(p, c, nb) for c in C) * v('L3.PRD66.HARI_JADI', f'p={p}', b) / HK[b]
        hap = stok[p] * v('L3.PRD66.AFKIR_PCT', f'p={p}', b); vp = max(0, jual + tgt + hap - stok[p])
        VP[b][p] = vp; HAP[b][p] = hap; stok[p] += vp - jual - hap
        cocok('L2.E2.VOL_PROD', f'p={p}', b, vp); cocok('L2.E2.STOK_JADI_UNIT', f'p={p}', b, stok[p]); cocok('L2.E2.UNIT_HAPUS', f'p={p}', b, hap)
PK = {b: pakai_m(b, VP[b]) for b in BLN}
# pita (pakai bulan berikut)
PP = {b: {p: VP[b][p] * (1 + v('L3.PRD66.PITA_RUSAK', f'p={p}', b)) * (1 - v('L3.PRD66.PORSI_LUNAS_KELUAR', f'p={p}', b)) for p in P} for b in BLN}
stokm = {m: sa('L2.E2.STOK_UNIT', f'm={m}') for m in M}; salm = {m: sa('L2.E2.SALDO_BAHAN', f'm={m}') for m in M}
wip = {p: sa('L2.E2.SALDO_WIP', f'p={p}') for p in P}; sj = {p: sa('L2.E2.SALDO_JADI', f'p={p}') for p in P}
pst = {p: sa('L2.E2.PITA_STOK_UNIT', f'p={p}') for p in P}; psl = {p: sa('L2.E2.PITA_SALDO', f'p={p}') for p in P}
cjs = {p: sa('L2.E2.CUKAI_JADI_SALDO', f'p={p}') for p in P}; cad = {p: sa('L2.E2.CAD_NRV', f'p={p}') for p in P}
idxi = 1.0
for i, b in enumerate(BLN):
    nb = BLN[min(i + 1, 2)]; hk = HK[b]; hkj = hk - v('L1.1.HARI_LIBUR', '', b); idxi *= 1 + v('L1.1.INFLASI', '', b); idxu = 1.06
    vp = VP[b]; inp, out = unit_alur(b, vp)
    for p in P:
        for s in S: cocok('L2.E2.INPUT_STASIUN', f'p={p}|s={s}', b, inp[p, s]); cocok('L2.E2.OUTPUT_STASIUN', f'p={p}|s={s}', b, out[p, s])
    # penjualan
    kot = {}; net = {}; dis = {}
    for p in P:
        for c in C:
            hr = v('L3.PRD66.HARGA_PAK', f'p={p}|c={c}', b); kot[p, c] = vj(p, c, b) * hr
            dis[p, c] = kot[p, c] * v('L3.PRD66.DISKON_KANAL', f'c={c}', b)
            ret = (kot[p, c] - dis[p, c]) * v('L3.PRD66.RETUR_PAK', f'p={p}|c={c}', b); net[p, c] = kot[p, c] - dis[p, c] - ret
            cocok('L2.E2.PDPT_NETO', f'p={p}|c={c}', b, net[p, c])
    # kapasitas
    jmp = {p: 0 for p in P}; jop = {p: 0 for p in P}; util = {}; bshift = {}; jms = {}
    for s in S:
        sh, js, li, he = v('L3.PRD66.SHIFT_ST', f's={s}', b), v('L3.PRD66.JAM_SHIFT_ST', f's={s}', b), v('L3.PRD66.LINI_ST', f's={s}', b), v('L3.PRD66.HENTI_ST', f's={s}', b)
        jt = hkj * sh * js * li * (1 - he); jps = hkj * js * li * (1 - he)
        jm = sum(inp[p, s] * v('L3.PRD66.JAM_MESIN_PAK', f'p={p}|s={s}', b) for p in P); jms[s] = jm
        for p in P: jmp[p] += inp[p, s] * v('L3.PRD66.JAM_MESIN_PAK', f'p={p}|s={s}', b); jop[p] += inp[p, s] * v('L3.PRD66.JAM_ORANG_PAK', f'p={p}|s={s}', b)
        util[s] = jm / jt; cad_s = v('L2.E2.SHIFT_CADANGAN', f's={s}', b)
        akt = min(cad_s, math.ceil(max(0, jm - jt) / jps)) if cad_s else 0
        bshift[s] = akt * v('L2.E2.BIAYA_SHIFT_DASAR', f's={s}', b) * idxu
        cocok('L2.E2.JAM_TERSEDIA', f's={s}', b, jt); cocok('L2.E2.JAM_MESIN', f's={s}', b, jm); cocok('L2.E2.SHIFT_AKTIF', f's={s}', b, akt); cocok('L2.E2.BIAYA_SHIFT', f's={s}', b, bshift[s])
    up = max(util.values()); fs = min(1, up / v('L3.PRD66.KAP_NORMAL_PABRIK', '', b))
    cocok('L2.E2.UTIL_PENENTU', '', b, up); cocok('L2.E2.FAKTOR_SERAP', '', b, fs)
    for p in P: cocok('L2.E2.JAM_MESIN_P', f'p={p}', b, jmp[p]); cocok('L2.E2.JAM_ORANG_P', f'p={p}', b, jop[p])
    # upah
    tp = {}
    for p in P:
        bps = v('L3.PRD66.BATANG_PER_SATUAN', f'p={p}', b)
        tp[p] = v('L3.PRD66.TARIF_SATUAN_BORONG', f'p={p}', b) * v('L3.PRD66.ISI_PAK', f'p={p}', b) / bps if bps else 0
    olt = sum(out[p, 'linting'] for p in P); tbl = sum(out[p, 'linting'] * tp[p] for p in P) / olt if olt else 0
    cocok('L3.PRD66.TARIF_BORONG_LINTING', '', b, tbl)
    uvp = {p: out[p, 'linting'] * tbl * idxu for p in P}; uv = sum(uvp.values())
    cocok('L2.E2.UPAH_VARIABEL', '', b, uv)
    shp = {p: sum(bshift[s] * inp[p, s] * v('L3.PRD66.JAM_MESIN_PAK', f'p={p}|s={s}', b) / jms[s] for s in S if jms[s]) for p in P}
    sdm = lambda k: h('L1.9.BIAYA_SDM', f'k={k}', b)
    sisa = sdm('LANGSUNG') - (uv + sum(bshift.values()))
    upr = {p: uvp[p] + shp[p] + sisa * jop[p] / sum(jop.values()) for p in P}
    for p in P: cocok('L2.E2.UPAH_VAR_PRODUK', f'p={p}', b, uvp[p]); cocok('L2.E2.SHIFT_PRODUK', f'p={p}', b, shp[p]); cocok('L2.E2.UPAH_PRODUK', f'p={p}', b, upr[p])
    # energi
    en = {p: sum(out[p, s] * v('L3.PRD66.ENERGI_PAK', f'p={p}|s={s}', b) for s in S) * v('L3.PRD66.HARGA_LISTRIK', '', b) * idxi for p in P}
    for p in P: cocok('L2.E2.ENERGI', f'p={p}', b, en[p])
    # bahan
    pk = PK[b]; hrt = {}
    for m in M:
        pm = sum(pk[p, m] for p in P); pmn = sum(PK[nb][p, m] for p in P)
        hb = v(HG[m], '', b); tg = pmn * dio(m, b) / hk; beli = max(0, pm + tg - stokm[m])
        hr = (salm[m] + beli * hb) / (stokm[m] + beli) if stokm[m] + beli else 0; hrt[m] = hr
        stokm[m] += beli - pm; salm[m] += beli * hb - pm * hr
        cocok('L2.E2.PAKAI_M', f'm={m}', b, pm); cocok('L2.E2.BELI_RP', f'm={m}', b, beli * hb); cocok('L2.E2.HARGA_RATA', f'm={m}', b, hr); cocok('L2.E2.SALDO_BAHAN', f'm={m}', b, salm[m])
    bb = {p: sum(pk[p, m] * hrt[m] for m in M) for p in P}
    # pool
    tot_jm = sum(jmp.values())
    pn = {'SDM tidak langsung': sdm('TIDAK_LANGSUNG'), 'staf pabrik': sdm('STAF_PABRIK'),
          'penyusutan pabrik': h('L1.11.PENY_TUJUAN', 'u=PABRIK', b) + h('L1.12.PENY_ROU_TUJUAN', 'u=PABRIK', b),
          'listrik pabrik': v('L3.PRD66.LISTRIK_PABRIK', '', b) * idxi, 'air dan utilitas': v('L2.E2.POOL_AIR_DASAR', '', b) * idxi,
          'pemeliharaan mesin': v('L3.PRD66.PEML_MESIN', '', b) * idxi, 'pemeliharaan bangunan': v('L2.E2.POOL_PEML_BANG_DASAR', '', b) * idxi,
          'rumah tangga pabrik': v('L2.E2.POOL_RT_PABRIK_DASAR', '', b) * idxi, 'mutu dan sanitasi': v('L3.PRD66.MUTU_PABRIK', '', b) * idxi,
          'asuransi pabrik': v('L2.E2.POOL_ASURANSI_PABRIK_DASAR', '', b) * idxi}
    gerak = (v('L2.E2.POOL_LISTRIK_TARIF', '', b) + v('L2.E2.POOL_AIR_TARIF', '', b) + v('L2.E2.POOL_PEML_MESIN_TARIF', '', b)) * tot_jm * idxi
    basis = {'SDM tidak langsung': jop, 'staf pabrik': jop, 'penyusutan pabrik': jmp, 'listrik pabrik': jmp, 'air dan utilitas': jmp,
             'pemeliharaan mesin': jmp, 'pemeliharaan bangunan': {p: v('L2.E2.LUAS_PRODUK', f'p={p}', b) for p in P},
             'rumah tangga pabrik': jop, 'mutu dan sanitasi': vp, 'asuransi pabrik': jmp}
    ovh = {p: gerak * jmp[p] / tot_jm for p in P}; idle = 0
    for g in G:
        cocok('L2.E2.POOL_NILAI', f'g={g}', b, pn[g])
        var = pn[g] * v('L2.E2.POOL_VAR_PCT', f'g={g}', b); tet = pn[g] - var; idle += tet * (1 - fs)
        sb = sum(basis[g].values())
        for p in P: ovh[p] += (var + tet * fs) * basis[g][p] / sb
    cocok('L2.E2.IDLE', '', b, idle); cocok('L2.E2.POOL_LISTRIK_GERAK', '', b, v('L2.E2.POOL_LISTRIK_TARIF', '', b) * tot_jm * idxi)
    # biaya produk
    hpp_u = {}
    for p in P:
        cocok('L2.E2.OVH_PRODUK', f'p={p}', b, ovh[p])
        bp = bb[p] + upr[p] + en[p] + ovh[p]; w1 = bp * v('L3.PRD66.HARI_BDP', f'p={p}', b) / hk; sel_ = bp + wip[p] - w1; wip[p] = w1
        hu = (sj[p] + sel_) / (STA[b][p] + vp[p]); hpp_u[p] = hu
        jual = sum(vj(p, c, b) for c in C); sj[p] += sel_ - jual * hu - HAP[b][p] * hu
        cocok('L2.E2.BIAYA_PROD', f'p={p}', b, bp); cocok('L2.E2.SALDO_WIP', f'p={p}', b, w1); cocok('L2.E2.HPP_UNIT', f'p={p}', b, hu)
        cocok('L2.E2.HPP', f'p={p}', b, jual * hu); cocok('L2.E2.AFKIR', f'p={p}', b, HAP[b][p] * hu); cocok('L2.E2.SALDO_JADI', f'p={p}', b, sj[p])
    # pita dan cukai
    jam_dasar = 0
    for p in P:
        tarif = v('L3.PRD66.TARIF_BATANG', f'p={p}', b) * v('L3.PRD66.ISI_PAK', f'p={p}', b)
        nil = tarif * (1 + v('L3.PRD66.PAJAK_ROKOK_PCT', f'p={p}', b))
        tgt = PP[nb][p] * v('L3.PRD66.HARI_PITA', f'p={p}', b) / hk; teb = max(0, PP[b][p] + tgt - pst[p])
        rata = (psl[p] + teb * nil) / (pst[p] + teb); pakai_rp = PP[b][p] * rata
        pst[p] += teb - PP[b][p]; psl[p] += teb * nil - pakai_rp
        rj = (cjs[p] + pakai_rp) / (STA[b][p] + vp[p]); jual = sum(vj(p, c, b) for c in C)
        kel = v('L3.PRD66.PORSI_LUNAS_KELUAR', f'p={p}', b)
        bj = jual * rj; bk = jual * kel * nil; bh = HAP[b][p] * rj * (1 - v('L3.PRD66.REFUND_PCT', f'p={p}', b))
        cjs[p] += pakai_rp - bj - HAP[b][p] * rj
        al = (teb + jual * kel) * tarif; tun = v('L3.PRD66.TUNDA_PCT', f'p={p}', b) * v('L3.PRD66.HARI_TUNDA', f'p={p}', b) / hk
        uc = al * tun; ur = al * v('L3.PRD66.PAJAK_ROKOK_PCT', f'p={p}', b) * tun; jam_dasar += uc + ur
        stj = STA[nb][p] if i < 2 else stok[p]
        tgt_c = stj * max(0, hpp_u[p] + rj - v('L3.PRD66.NRV_PAK', f'p={p}', b))
        cocok('L2.E2.PITA_TEBUS_UNIT', f'p={p}', b, teb); cocok('L2.E2.PITA_SALDO', f'p={p}', b, psl[p]); cocok('L2.E2.PITA_PAKAI_RP', f'p={p}', b, pakai_rp)
        cocok('L2.E2.RATA_JADI_PUNGUT', f'p={p}', b, rj); cocok('L2.E2.BEBAN_CUKAI_JUAL', f'p={p}', b, bj); cocok('L2.E2.BEBAN_CUKAI_KELUAR', f'p={p}', b, bk)
        cocok('L2.E2.BEBAN_CUKAI_HAPUS', f'p={p}', b, bh); cocok('L2.E2.CUKAI_JADI_SALDO', f'p={p}', b, cjs[p])
        cocok('L2.E2.UTANG_CUKAI', f'p={p}', b, uc); cocok('L2.E2.UTANG_PAJAK_ROKOK', f'p={p}', b, ur)
        cocok('L2.E2.CAD_TARGET', f'p={p}', b, tgt_c); cocok('L2.E2.BEBAN_NRV', f'p={p}', b, tgt_c - cad[p]); cad[p] = tgt_c
        for c in C:
            cocok('L2.E2.PPN_HT_SELISIH', f'p={p}|c={c}', b, vj(p, c, b) * v('L3.PRD66.HJE_BATANG', f'p={p}', b) * v('L3.PRD66.ISI_PAK', f'p={p}', b) * v('L3.PRD66.TARIF_PPN_HT', f'p={p}', b) / 0.11 - net[p, c])
    cocok('L2.E2.BEBAN_JAMINAN_CUKAI', '', b, jam_dasar * v('L3.PRD66.JAMINAN_PCT', '', b) / 12)
    ppnk = sum(vj(p, c, b) * v('L3.PRD66.HJE_BATANG', f'p={p}', b) * v('L3.PRD66.ISI_PAK', f'p={p}', b) * v('L3.PRD66.TARIF_PPN_HT', f'p={p}', b) for p in P for c in C)
    cocok('L1.13.PPN_KELUARAN', '', b, ppnk)
    print(b, 'hari kerja', hkj, 'util', {s: round(util[s], 4) for s in S}, 'tarif borong linting', round(tbl, 3))
ids = {x['id'] for x in __import__('csv').DictReader(open('/home/claude/backtest/PRD-66/POS-RINCI.csv'))}
print('pos rinci tidak diperiksa:', sorted(ids - DIPERIKSA))
print('dibandingkan:', n[0], '| beda dengan mesin lama:', len(beda))
for x in beda[:30]: print('  ', x)
