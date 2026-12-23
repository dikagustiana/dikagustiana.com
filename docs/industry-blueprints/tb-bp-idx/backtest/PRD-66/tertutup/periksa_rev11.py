"""Pemeriksaan revisi 11 PRD-66: hitung engine E2 menurut KEBIJAKAN sesudah revisi (borongan per produk, BIAYA_DISERAP), lalu rantai laba,
pajak, neraca, dan akun TB, dan cocokkan dengan keluaran mesin sesudah revisi /tmp/s7/f/PRD-66. Mesin hitung tidak dijalankan di sini.
Angka lapis umum yang tidak berubah (biaya SDM, penyusutan, beban penjualan dan umum, akun neraca lain) diambil dari keluaran, dan dibuktikan
sama dengan keluaran sebelum revisi /tmp/dasar11/PRD-66. Diturunkan dari cek_operasi.py (kerja 9, aturan borongan lama; berkas itu dibiarkan).
Pakai: python3 periksa_rev11.py [nama varian]; varian = salah-hitung sengaja untuk membuktikan mutasi baru mengubah angka."""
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
for r in csv.DictReader(open('/tmp/s7/f/PRD-66/hasil.csv', encoding='utf-8')): H[(r['id'], r['indeks'], r['periode'])] = r['nilai']
def h(i, idx, b):
    try: return float(H.get((i, idx, b), ''))
    except ValueError: return 0.0
VAR = sys.argv[1] if len(sys.argv) > 1 else ''
beda = []; n = [0]; COCOK = set(); LAP = {b: {} for b in BLN}
DIPERIKSA = set()
def cocok(i, idx, b, nilai):
    DIPERIKSA.add(i); COCOK.add((i, idx, b)); n[0] += 1; m = h(i, idx, b)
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
    olt = sum(out[p, 'linting'] for p in P); tbl = sum((inp if VAR == 'bobot_masuk' else out)[p, 'linting'] * tp[p] for p in P) / olt if olt else 0
    cocok('L3.PRD66.TARIF_BORONG_LINTING', '', b, tbl)
    uvp = {p: out[p, 'linting'] * (tbl if VAR == 'tarif_rata' else tp[p]) * idxu for p in P}
    uv = sum((inp if VAR == 'borong_masuk' else out)[p, 'linting'] * tp[p] for p in P) * idxu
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
    hpp_u = {}; kon = {p: upr[p] + (0 if VAR == 'tanpa_energi' else en[p]) + ovh[p] for p in P}; L = LAP[b]
    L.update(KON=sum(kon.values()), IDLE=idle, HPP=0, AFKIR=0, CUKAI=0, NRV=0, WIP=0, JADI=0, PITA=0, MELEKAT=0, CAD=0, BAHAN=sum(salm.values()), UTC=0, PNETO=sum(net.values()))
    for p in P:
        cocok('L2.E2.OVH_PRODUK', f'p={p}', b, ovh[p])
        cocok('L2.E2.BIAYA_KONVERSI', f'p={p}', b, kon[p]); bp = bb[p] + kon[p]; w1 = bp * v('L3.PRD66.HARI_BDP', f'p={p}', b) / hk; sel_ = bp + wip[p] - w1; wip[p] = w1
        hu = (sj[p] + sel_) / (STA[b][p] + vp[p]); hpp_u[p] = hu
        jual = sum(vj(p, c, b) for c in C); sj[p] += sel_ - jual * hu - HAP[b][p] * hu
        cocok('L2.E2.BIAYA_PROD', f'p={p}', b, bp); cocok('L2.E2.SALDO_WIP', f'p={p}', b, w1); cocok('L2.E2.HPP_UNIT', f'p={p}', b, hu)
        cocok('L2.E2.HPP', f'p={p}', b, jual * hu); cocok('L2.E2.AFKIR', f'p={p}', b, HAP[b][p] * hu); cocok('L2.E2.SALDO_JADI', f'p={p}', b, sj[p])
        L['HPP'] += jual * hu; L['AFKIR'] += HAP[b][p] * hu; L['WIP'] += w1; L['JADI'] += sj[p]; L['HU', p] = hu
        cocok('L2.E2.BIAYA_SELESAI', f'p={p}', b, sel_); cocok('L3.PRD66.KONVERSI_PAK', f'p={p}', b, (ovh[p] + upr[p]) / vp[p])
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
        cocok('L2.E2.CAD_TARGET', f'p={p}', b, tgt_c); cocok('L2.E2.BEBAN_NRV', f'p={p}', b, tgt_c - cad[p]); L['NRV'] += tgt_c - cad[p]; cad[p] = tgt_c
        L['CUKAI'] += bj + bk + bh; L['PITA'] += psl[p]; L['MELEKAT'] += cjs[p]; L['CAD'] += cad[p]; L['UTC'] += uc + ur
        cocok('L2.E2.CAD_NRV', f'p={p}', b, cad[p]); cocok('L3.PRD66.BIAYA_PAK', f'p={p}', b, hpp_u[p] + rj)
        hn = sum(net[p, c] for c in C) / jual; cocok('L3.PRD66.MARGIN_PAK', f'p={p}', b, hn - hpp_u[p] - rj)
        for c in C:
            cocok('L2.E2.PPN_HT_SELISIH', f'p={p}|c={c}', b, vj(p, c, b) * v('L3.PRD66.HJE_BATANG', f'p={p}', b) * v('L3.PRD66.ISI_PAK', f'p={p}', b) * v('L3.PRD66.TARIF_PPN_HT', f'p={p}', b) / 0.11 - net[p, c])
    cocok('L2.E2.BEBAN_JAMINAN_CUKAI', '', b, jam_dasar * v('L3.PRD66.JAMINAN_PCT', '', b) / 12)
    ppnk = sum(vj(p, c, b) * v('L3.PRD66.HJE_BATANG', f'p={p}', b) * v('L3.PRD66.ISI_PAK', f'p={p}', b) * v('L3.PRD66.TARIF_PPN_HT', f'p={p}', b) for p in P for c in C)
    cocok('L1.13.PPN_KELUARAN', '', b, ppnk)
    print(b, 'hari kerja', hkj, 'util', {s: round(util[s], 4) for s in S}, 'tarif borong linting', round(tbl, 3))

# ---- lapis umum: laba, pajak, neraca, akun TB ----
def baca_tb(f): return {(r['akun'], r['periode']): float(r['nilai']) for r in csv.DictReader(open(f, encoding='utf-8'))}
TB = baca_tb('/tmp/s7/f/PRD-66/tb_akhir.csv'); TL = baca_tb('/tmp/dasar11/PRD-66/tb_akhir.csv'); TCOCOK = set()
def cek_tb(a, b, x):
    TCOCOK.add((a, b)); n[0] += 1; m = TB[a, b]
    if abs(m - x) > 1e-6 * max(1, abs(m)): beda.append(('AKUN:' + a, '', b, x, m))
def lap(i, b, x): cocok(i, '', b, x)
def u1(i, b): return h(i, '', b)  # pos lapis umum yang tidak berubah; kesamaannya dibuktikan di bawah
kum = {k: 0.0 for k in ['HPP', 'AFKIR', 'IDLE', 'KON', 'NRV', 'CUKAI', 'LSP', 'KOREKSI', 'LABA', 'PPH25']}
awal = {r['id']: float(r['nilai']) for r in csv.DictReader(open(D + 'saldo_awal.csv', encoding='utf-8')) if r['indeks'] == ''}
up_pph = awal.get('L1.13.UTANG_PPH', 0.0); slaba = awal['L1.13.SALDO_LABA']; pph_lalu = 0.0
NERACA_LAIN = ['PIUTANG', 'CKPN', 'UM_BELI', 'PREPAID']
KEWAJIBAN = ['UTANG_USAHA', 'UTANG_LAIN', 'UM_JUAL', 'AKRUAL', 'UTANG_THR', 'UTANG_GAJI', 'UTANG_BPJS', 'UTANG_BONUS', 'LIAB_IMBALAN', 'PROVISI', 'UTANG_PPH_FINAL', 'K18_UTANG_CUKAI', 'K18_UTANG_PAJAK_ROKOK']
for b in BLN:
    L = LAP[b]
    hpp = L['HPP'] + L['IDLE'] + L['AFKIR'] + L['CUKAI'] + L['NRV']                       # K-37
    lk = L['PNETO'] - hpp; ebit = lk - u1('L1.15.BEBAN_JUAL', b) - u1('L1.15.BEBAN_UMUM', b) + u1('L1.15.LAIN', b)
    lsp = ebit - u1('L1.15.KEUANGAN', b); kum['LSP'] += lsp; kum['KOREKSI'] += v('L1.13.KOREKSI', '', b)
    ytd = max(0, kum['LSP'] + kum['KOREKSI'] - v('L1.13.RUGI_FISKAL_AWAL', '', b)) * v('L1.13.TARIF_PPH', '', b)   # K-83
    pph = ytd - pph_lalu; pph_lalu = ytd; laba = lsp - pph; kum['LABA'] += laba; slaba += laba - v('L1.13.DIVIDEN', '', b); kum['PPH25'] += v('L1.13.PPH25', '', b)  # K-72
    up_pph += pph - v('L1.13.PPH25', '', b) - v('L1.13.BAYAR_PPH29', '', b)                                     # K-84
    pers = L['BAHAN'] + L['WIP'] + L['JADI'] + L['PITA'] + L['MELEKAT'] - L['CAD']                              # K-94
    mka = pers + sum(TB.get((a, b), 0) for a in NERACA_LAIN)
    mkl = up_pph + u1('L1.13.SALDO_PPN', b) - sum(TB.get((a, b), 0) for a in KEWAJIBAN)
    aset = u1('L1.15.KAS', b) + mka + sum(TB.get((a, b), 0) for a in ['ASET_TETAP', 'AKUM', 'ADP', 'ROU', 'ASET_PAJAK_TANGGUHAN'])
    liab = mkl - TB.get(('UTANG_BANK', b), 0) - TB.get(('LIAB_SEWA', b), 0)
    eku = u1('L1.13.MODAL', b) + slaba + u1('L1.13.AKUM_OCI', b)
    lap('L1.15.PENDAPATAN', b, L['PNETO']); lap('L1.15.HPP', b, hpp); lap('L1.15.LABA_KOTOR', b, lk); lap('L1.15.EBIT', b, ebit); lap('L1.15.EBITDA', b, ebit + u1('L1.15.PENY_TOTAL', b))
    lap('L1.15.LSP', b, lsp); lap('L1.13.PPH_YTD', b, ytd); lap('L1.13.PPH', b, pph); lap('L1.13.UTANG_PPH', b, up_pph); lap('L1.13.SALDO_LABA', b, slaba)
    lap('L1.15.LABA_BERSIH', b, laba); lap('L1.15.LABA_KOMPREHENSIF', b, laba + u1('L1.13.OCI', b)); lap('L1.15.MK_ASET', b, mka); lap('L1.15.MK_LIAB', b, mkl)
    lap('L1.15.TOTAL_ASET', b, aset); lap('L1.15.TOTAL_LIAB', b, liab); lap('L1.15.EKUITAS', b, eku)
    if abs(aset - liab - eku) > 1: beda.append(('neraca tidak seimbang', '', b, aset, liab + eku))
    for i in ['L2.E2.IF_HPP', 'L2.IF.HPP']: lap(i, b, hpp)
    for i in ['L2.E2.IF_SALDO_PERSEDIAAN', 'L2.IF.SALDO_PERSEDIAAN']: lap(i, b, pers)
    lap('L3.PRD66.FSLI_2', b, L['HPP']); lap('L3.PRD66.FSLI_9', b, L['JADI'] + L['MELEKAT']); lap('L3.PRD66.FSLI_15', b, L['CAD']); lap('L3.PRD66.FSLI_16', b, L['AFKIR'] + L['IDLE'])
    for k in ['HPP', 'AFKIR', 'IDLE', 'KON', 'NRV', 'CUKAI']: kum[k] += L[k]
    for a, x in [('HPP', kum['HPP']), ('AFKIR', kum['AFKIR']), ('IDLE', kum['IDLE']), ('BIAYA_DISERAP', -kum['KON']), ('KAPITALISASI_BIAYA', 0.0), ('BEBAN_NRV', kum['NRV']),
                 ('K18_BEBAN_CUKAI', kum['CUKAI']), ('PAJAK_KINI', ytd), ('UTANG_PPH', -(up_pph + kum['PPH25'])), ('PPH25', kum['PPH25']), ('SALDO_LABA', -slaba), ('PERS_BAHAN', L['BAHAN']), ('PERS_WIP', L['WIP']),
                 ('PERS_JADI', L['JADI'] + L['MELEKAT']), ('K18_PERS_PITA', L['PITA']), ('PENYISIHAN_PERS', -L['CAD'])]: cek_tb(a, b, x)
    # hubungan kontrol O.2
    jenis = {r['kunci']: r['jenis'] for r in csv.DictReader(open('/home/claude/backtest/PRD-66/AKUN-TB.csv', encoding='utf-8'))}
    nrc = sum(x for (a, bb_), x in TB.items() if bb_ == b and jenis[a] in ('aset', 'liabilitas', 'ekuitas')); lr = sum(x for (a, bb_), x in TB.items() if bb_ == b and jenis[a] in ('beban', 'pendapatan'))
    print(f'{b} jumlah akun neraca {nrc:.4f} | jumlah akun laba rugi + laba bersih kumulatif - IDLE = {lr + kum["LABA"] - kum["IDLE"]:.4f} (IDLE {kum["IDLE"]:.0f}) | BIAYA_DISERAP {-kum["KON"]:.0f}')
    if abs(nrc) > 1 or abs(lr + kum['LABA'] - kum['IDLE']) > 1: beda.append(('hubungan kontrol TB', '', b, nrc, lr))
# ---- cakupan: sel lama vs sesudah revisi ----
HL = {(r['id'], r['indeks'], r['periode']): r['nilai'] for r in csv.DictReader(open('/tmp/dasar11/PRD-66/hasil.csv', encoding='utf-8'))}
def lain(x, y):
    if x == y: return False
    try: return abs(float(x) - float(y)) > 1e-6 * max(1, abs(float(x)))
    except (TypeError, ValueError): return True
ubah = {k for k in set(H) | set(HL) if lain(HL.get(k), H.get(k))}; tak = sorted({k[0] for k in ubah if k not in COCOK})
tb_ubah = {k for k in set(TB) | set(TL) if k not in TL or abs(TB[k] - TL[k]) > 1e-6 * max(1, abs(TL[k]))}
PL = {r['id'] for r in csv.DictReader(open('/home/claude/backtest/PRD-66/POS-LAPORAN.csv', encoding='utf-8'))}; PRI = {r['id'] for r in csv.DictReader(open('/home/claude/backtest/PRD-66/POS-RINCI.csv', encoding='utf-8'))}
print('sel hasil.csv berubah atau baru:', len(ubah), 'dari', len(H), '| dihitung di sini:', len(ubah & COCOK))
print('id berubah yang tidak dihitung (memo, analisis, isian antarbaris):', tak)
print('  di antaranya pos laporan atau pos rinci:', [i for i in tak if i in PL or i in PRI])
print('sel tb_akhir.csv berubah atau baru:', len(tb_ubah), 'dari', len(TB), '| dihitung di sini:', len(tb_ubah & TCOCOK), '| belum:', sorted(tb_ubah - TCOCOK))
rin = {k for k in H if k[0] in PRI}; print('pos rinci: dihitung', len(rin & COCOK), 'dari', len(rin), 'sel')
pl = {k for k in H if k[0] in PL and k[1] == ''}; print('pos laporan: dihitung', len(pl & COCOK), '+ terbukti tidak berubah', len(pl - COCOK - ubah), 'dari', len(pl), 'sel')
print('dibandingkan:', n[0], '| beda dengan mesin sesudah revisi:', len(beda), '| varian:', VAR or '-')
nilai_ = [x for x in beda if x[0] in PL or x[0] in PRI or x[0].startswith('AKUN:')]
if VAR: print('  varian mengubah pos yang dinilai:', len(nilai_), 'sel;', sorted({x[0] for x in nilai_})[:12])
else:
    for x in beda[:30]: print('  ', x)
sys.exit(0 if bool(VAR) == bool(beda) else 1)
