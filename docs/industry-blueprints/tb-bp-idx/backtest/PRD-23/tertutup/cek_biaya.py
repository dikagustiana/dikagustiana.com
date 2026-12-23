"""Pemeriksaan kasar penulis PRD-23 untuk K-29 sampai K-35 (pool, serap, alokasi, WIP, barang jadi) menurut kalimat KEBIJAKAN.
Masukan hulu yang sudah diperiksa cek_operasi.py (jam, volume, bahan, upah, energi) dan angka lapis umum (biaya SDM, penyusutan)
diambil dari keluaran mesin lama /tmp/p23 (boleh untuk penulis, tidak untuk penyusun kunci)."""
import csv
D = '/home/claude/backtest/PRD-23/masukan/'
I = {}
for r in csv.DictReader(open(D + 'isian.csv', encoding='utf-8')):
    I.setdefault((r['id'], r['indeks']), {})[r['periode']] = r['nilai']
def v(i, idx='', per='2027-01'):
    d = I.get((i, idx), {}); x = d.get(per, d.get('*')); return float(x) if x not in (None, '') else 0.0
H = {}
for r in csv.DictReader(open('/tmp/p23/hasil.csv', encoding='utf-8')): H[(r['id'], r['indeks'], r['periode'])] = r['nilai']
def h(i, idx, b):
    try: return float(H.get((i, idx, b), ''))
    except ValueError: return 0.0
SA = {(r['id'], r['indeks']): float(r['nilai']) for r in csv.DictReader(open(D + 'saldo_awal.csv', encoding='utf-8'))}
P = ['kabel instalasi', 'kabel daya', 'panel listrik', 'lampu dan perlengkapan']
M = ['rod tembaga', 'compound insulasi dan selubung', 'komponen panel', 'pelat baja', 'cat', 'komponen lampu', 'kemasan dan drum']
G = ['SDM tidak langsung', 'staf pabrik', 'penyusutan pabrik', 'listrik pabrik', 'air dan utilitas', 'pemeliharaan mesin', 'pemeliharaan bangunan', 'rumah tangga pabrik', 'mutu dan sanitasi', 'asuransi pabrik']
BAS = ['JO', 'JO', 'JM', 'JM', 'JM', 'JM', 'LUAS', 'JO', 'VOL', 'JM']
BLN = ['2027-01', '2027-02', '2027-03']; HK = {'2027-01': 31, '2027-02': 28, '2027-03': 31}
beda = []; n = [0]
def cocok(nama, i, idx, b, x):
    n[0] += 1; m = h(i, idx, b)
    if abs(m - x) > 1e-7 * max(1, abs(m)): beda.append((nama, idx, b, x, m))
wip = {p: SA[('L2.E2.SALDO_WIP', f'p={p}')] for p in P}; sj = {p: SA[('L2.E2.SALDO_JADI', f'p={p}')] for p in P}
stok = {p: SA[('L2.E2.STOK_JADI_UNIT', f'p={p}')] for p in P}
ii = 1
for b in BLN:
    ii *= 1 + v('L1.1.INFLASI', '', b)
    jm = {p: h('L2.E2.JAM_MESIN_P', f'p={p}', b) for p in P}; jo = {p: h('L2.E2.JAM_ORANG_P', f'p={p}', b) for p in P}
    vp = {p: h('L2.E2.VOL_PROD', f'p={p}', b) for p in P}; luas = {p: v('L2.E2.LUAS_PRODUK', f'p={p}', b) for p in P}
    tjm = sum(jm.values())
    nilai = [h('L1.9.BIAYA_SDM', 'k=TIDAK_LANGSUNG', b), h('L1.9.BIAYA_SDM', 'k=STAF_PABRIK', b),
             h('L1.11.PENY_TUJUAN', 'u=PABRIK', b) + h('L1.12.PENY_ROU_TUJUAN', 'u=PABRIK', b),
             v('L2.E2.POOL_LISTRIK_DASAR') * ii, v('L2.E2.POOL_AIR_DASAR') * ii, v('L2.E2.POOL_PEML_MESIN_DASAR') * ii,
             v('L2.E2.POOL_PEML_BANG_DASAR') * ii, v('L2.E2.POOL_RT_PABRIK_DASAR') * ii, v('L2.E2.POOL_MUTU_DASAR') * ii, v('L2.E2.POOL_ASURANSI_PABRIK_DASAR') * ii]
    gerak = (v('L2.E2.POOL_LISTRIK_TARIF') + v('L2.E2.POOL_AIR_TARIF') + v('L2.E2.POOL_PEML_MESIN_TARIF')) * tjm * ii
    cocok('POOL_LISTRIK_GERAK', 'L2.E2.POOL_LISTRIK_GERAK', '', b, v('L2.E2.POOL_LISTRIK_TARIF') * tjm * ii)
    fs = min(1, h('L2.E2.UTIL_PENENTU', '', b) / v('L3.PRD23.UTIL_NORMAL'))
    idle = 0; ovh = {p: gerak * jm[p] / tjm for p in P}
    for k, g in enumerate(G):
        cocok('POOL_NILAI', 'L2.E2.POOL_NILAI', f'g={g}', b, nilai[k])
        var = nilai[k] * v('L3.PRD23.POOL_VAR_L3', f'g={g}'); tetap = nilai[k] - var
        idle += tetap * (1 - fs)
        dr = {'JO': jo, 'JM': jm, 'LUAS': luas, 'VOL': vp}[BAS[k]]
        for p in P: ovh[p] += (var + tetap * fs) * dr[p] / sum(dr.values())
    cocok('IDLE', 'L2.E2.IDLE', '', b, idle)
    for p in P:
        cocok('OVH_GERAK', 'L2.E2.OVH_GERAK', f'p={p}', b, gerak * jm[p] / tjm)
        cocok('OVH_PRODUK', 'L2.E2.OVH_PRODUK', f'p={p}', b, ovh[p])
        bahan = sum(h('L2.E2.PAKAI', f'p={p}|m={m}', b) * h('L2.E2.HARGA_RATA', f'm={m}', b) for m in M)
        bp = bahan + h('L2.E2.UPAH_PRODUK', f'p={p}', b) + h('L2.E2.ENERGI', f'p={p}', b) + ovh[p]
        cocok('BIAYA_PROD', 'L2.E2.BIAYA_PROD', f'p={p}', b, bp)
        w = bp * v('L3.PRD23.HARI_BDP', f'p={p}') / HK[b]; sel = bp + wip[p] - w; wip[p] = w
        cocok('SALDO_WIP', 'L2.E2.SALDO_WIP', f'p={p}', b, w)
        jual = h('L2.E2.VOL_JUAL_P', f'p={p}', b)
        hu = (sj[p] + sel) / (stok[p] + vp[p]); stok[p] += vp[p] - jual; sj[p] += sel - jual * hu
        cocok('HPP_UNIT', 'L2.E2.HPP_UNIT', f'p={p}', b, hu); cocok('HPP', 'L2.E2.HPP', f'p={p}', b, jual * hu)
        cocok('SALDO_JADI', 'L2.E2.SALDO_JADI', f'p={p}', b, sj[p])
    print(b, 'faktor serap', round(fs, 6), 'idle', round(idle), 'porsi pool mutu kabel', round((vp[P[0]] + vp[P[1]]) / sum(vp.values()), 6))
print('pemeriksaan:', n[0], '| beda:', len(beda))
for x in beda[:20]: print('  ', x)
