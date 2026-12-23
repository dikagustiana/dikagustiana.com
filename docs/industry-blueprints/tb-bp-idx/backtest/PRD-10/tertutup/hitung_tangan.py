"""Pemeriksa penulis PRD-10: menghitung pos engine E4 (kebun) dan E3 (pabrik) dengan cara yang ditulis di KEBIJAKAN
(bagian B-E), dari masukan/, lalu membandingkannya dengan keluaran mesin lama (dibuat sebelum registry dibangun ulang
20 Des; blok baru netral). Angka lapis umum yang dipakai engine (biaya SDM per kelompok, penyusutan PABRIK, indeks,
hari kerja) diambil dari keluaran itu supaya pemeriksaan terpusat pada engine. Mesin hitung tidak dijalankan.
Pemakaian: python3 -I hitung_tangan.py /tmp/p10"""
import csv, math, sys
from collections import defaultdict
D = '/home/claude/backtest/PRD-10/masukan/'
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/p10'
PER = ['2027-01', '2027-02', '2027-03']
HK = [31, 28, 31]

ang = defaultdict(list)
for r in csv.DictReader(open(D + 'anggota.csv', encoding='utf-8')):
    ang[(r['dimensi'], r['lingkup'])].append(r['anggota'])
H4 = ang[('h', 'E4')]; S4 = ang[('s', 'E4')]; M4 = ang[('m', 'E4')]; P4 = ang[('p', 'E4')]; C4 = ang[('c', 'E4')]; G4 = ang[('g', 'E4')]
P3 = ang[('p', 'E3')]; C3 = ang[('c', 'E3')]; S3 = ang[('s', 'E3')]; M3 = ang[('m', 'E3')]; B3 = ang[('b', 'E3')]; J3 = ang[('j', 'E3')]; G3 = ang[('g', 'E3')]
BASIS = {}
for r in csv.DictReader(open(D + 'anggota.csv', encoding='utf-8')):
    if r['dimensi'] == 's' and r['lingkup'] == 'E3':
        BASIS[r['anggota']] = r['atribut'].split('=')[1]

isi = defaultdict(dict)
for r in csv.DictReader(open(D + 'isian.csv', encoding='utf-8')):
    idx = tuple(sorted(x.split('=', 1)[1] for x in r['indeks'].split('|'))) if r['indeks'] else ()
    isi[r['id']][(idx, r['periode'])] = r['nilai']
def raw(i, t, *idx):
    d = isi.get(i, {}); k = tuple(sorted(idx))
    return d.get((k, PER[t]), d.get((k, '*')))
def v(i, t, *idx):
    x = raw(i, t, *idx)
    return float(x) if x not in (None, '') else 0.0
def kosong(i, t, *idx): return raw(i, t, *idx) in (None, '')
sa = {}
for r in csv.DictReader(open(D + 'saldo_awal.csv', encoding='utf-8')):
    sa[(r['id'], r['indeks'].split('=', 1)[1] if r['indeks'] else '')] = float(r['nilai'])
def s0(i, x=''): return sa.get((i, x), 0.0)

mesin = {}
for r in csv.DictReader(open(OUT + '/hasil.csv', encoding='utf-8')):
    mesin[(r['id'], r['indeks'], r['periode'])] = r['nilai']
def mv(i, idx, t):
    x = mesin.get((i, idx, PER[t]), '')
    try: return float(x)
    except ValueError: return x
IDX = [mv('L1.1.IDX_INFL', '', t) for t in range(3)]
IDU = [mv('L1.1.IDX_UPAH', '', t) for t in range(3)]
HKJ = [HK[t] - v('L1.1.HARI_LIBUR', t) for t in range(3)]
L = 'L3.PRD10.'
PB4 = v(L + 'PORSI_BERSAMA_E4', 0); PB3 = v(L + 'PORSI_BERSAMA_E3', 0)
R = {}
def put(i, idx, t, x): R[(i, idx, t)] = x
def nz(a, b): return a / b if b else 0.0

# ===================== E3 bagian kuantitas (tidak bergantung harga kebun) =====================
def rend(p, s, t):
    if raw('L2.E3.TIDAK_LEWAT', t, p, s) == 'YA': return 1.0
    return 1.0 if kosong(L + 'REND_TAHAP', t, p, s) else v(L + 'REND_TAHAP', t, p, s)
def lewat(p, s, t): return raw('L2.E3.TIDAK_LEWAT', t, p, s) != 'YA'
volj3 = [{(p, c): v(L + 'VOL_JUAL_OLAHAN', t, p, c) for p in P3 for c in C3} for t in range(3)]
vj3 = [{p: sum(volj3[t][(p, c)] for c in C3) for p in P3} for t in range(3)]
stokj = {p: s0('L2.E3.STOK_JADI_UNIT', p) for p in P3}
E3Q = []
for t in range(3):
    q = {}
    nxt = min(t + 1, 2)
    for p in P3:
        tgt = vj3[nxt][p] * v(L + 'DIO_JADI_L3', t, p) / HK[t]
        hapus = stokj[p] * v(L + 'SUSUT_GUDANG', t, p)
        vp = max(0.0, vj3[t][p] + tgt + hapus - stokj[p])
        q[('vp', p)] = vp; q[('hapus', p)] = hapus; q[('stok0', p)] = stokj[p]
        stokj[p] = stokj[p] + vp - vj3[t][p] - hapus
        prod_all = math.prod(rend(p, s, t) for s in S3)
        q[('input', p)] = vp / prod_all
        for i, s in enumerate(S3):
            hil = math.prod(rend(p, s2, t) for s2 in S3[i:])
            inp = vp / hil if lewat(p, s, t) else 0.0
            q[('in', p, s)] = inp; q[('out', p, s)] = inp * rend(p, s, t)
            for b in B3:
                q[('ik', p, b, s)] = inp * v(L + 'KOEF_IKUTAN_TAHAP', t, p, b, s)
    for s in S3:
        jt = HKJ[t] * v(L + 'SHIFT_TAHAP', t, s) * v(L + 'JAM_SHIFT_TAHAP', t, s) * v(L + 'LINI_TAHAP', t, s) * (1 - v(L + 'HENTI_TAHAP', t, s))
        jm = sum(q[('in', p, s)] * v(L + 'JAM_MESIN_KG', t, p, s) for p in P3)
        q[('jt', s)] = jt; q[('jm', s)] = jm; q[('util', s)] = nz(jm, jt)
        q[('jo', s)] = sum(q[('in', p, s)] * v('L2.E3.JAM_ORANG_UNIT', t, p, s) for p in P3)
    for p in P3:
        q[('jmp', p)] = sum(q[('in', p, s)] * v(L + 'JAM_MESIN_KG', t, p, s) for s in S3)
        q[('jop', p)] = sum(q[('in', p, s)] * v('L2.E3.JAM_ORANG_UNIT', t, p, s) for s in S3)
    q['upen'] = max(q[('util', s)] for s in S3)
    # upah harian E3: hanya tahap JAM
    q['upah_var'] = sum(q[('jo', s)] for s in S3 if BASIS[s] == 'JAM') * v('L1.9.TARIF_JAM_HARIAN', t) * IDU[t]
    # pemakaian bahan
    for m in M3:
        q[('pakai', m)] = 0.0
    for p in P3:
        for m in M3:
            x = q[('input', p)] * v(L + 'PORSI_BAHAN_MASUK', t, p, m)
            if m == 'kemasan dan karung': x += q[('vp', p)] * v(L + 'KEMASAN_KG', t, p)
            if m == 'bahan penolong olah': x += q[('vp', p)] * v(L + 'PENOLONG_KG', t, p)
            x *= 1 + v('L2.E3.SELISIH_PAKAI', t, m)
            q[('pk', p, m)] = x; q[('pakai', m)] += x
    E3Q.append(q)
# pembelian unit E3
stok3 = {m: s0('L2.E3.STOK_UNIT', m) for m in M3}
for t in range(3):
    q = E3Q[t]; nxt = min(t + 1, 2)
    for m in M3:
        tgt = E3Q[nxt][('pakai', m)] * v(L + 'DIO_BAHAN_PABRIK', t, m) / HK[t]
        b = max(0.0, q[('pakai', m)] + tgt - stok3[m])
        q[('beli_u', m)] = b; q[('stok0', m)] = stok3[m]
        stok3[m] = stok3[m] + b - q[('pakai', m)]
    put('L2.E3.UPAH_VARIABEL', '', t, q['upah_var'])
    put('L2.E3.UTIL_PENENTU', '', t, q['upen'])
    for p in P3:
        put('L2.E3.VOL_PROD', 'p=' + p, t, q[('vp', p)]); put('L2.E3.INPUT_UNIT', 'p=' + p, t, q[('input', p)])
    for m in M3:
        put('L2.E3.BELI_UNIT', 'm=' + m, t, q[('beli_u', m)]); put('L2.E3.PAKAI_M', 'm=' + m, t, q[('pakai', m)])

# Lapis umum dari keluaran mesin
SDM = {k: [mv('L1.9.BIAYA_SDM', 'k=' + k, t) for t in range(3)] for k in ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK']}
PENYP = [mv('L1.11.PENY_TUJUAN', 'u=PABRIK', t) + mv('L1.12.PENY_ROU_TUJUAN', 'u=PABRIK', t) for t in range(3)]

# ===================== E4 kebun =====================
pop = {h: s0('L2.E4.POP', h) for h in H4}; umur = {h: s0('L2.E4.UMUR', h) for h in H4}; bobot = {h: s0('L2.E4.BOBOT', h) for h in H4}
bio = {h: s0('L2.E4.BIO_BIAYA', h) for h in H4}
stok4 = {m: s0('L2.E4.STOK_UNIT', m) for m in M4}; sal4 = {m: s0('L2.E4.SALDO_BAHAN', m) for m in M4}
stokp = {p: s0('L2.E4.STOK_KG', p) for p in P4}; salp = {p: s0('L2.E4.SALDO_HASIL', p) for p in P4}
SPOOL = ['SDM_TL', 'STAF', 'PENY', 'LISTRIK', 'PEML', 'SANITASI', 'RT', 'LAB', 'ASURANSI']
BASIS4 = ['JO', 'JO', 'LUAS', 'EH', 'LUAS', 'EH', 'JO', 'KG', 'EH']
# pemakaian bahan butuh ekor-hari semua bulan -> hitung populasi dulu
POPQ = []
pp = dict(pop); uu = dict(umur); bb = dict(bobot)
for t in range(3):
    q = {}
    for h in H4:
        masuk = v(L + 'LUAS_TANAM', t, h) * v(L + 'KEPADATAN', t, h)
        tersedia = pp[h] + masuk
        mort = v(L + 'MORT_POPULASI', t, h)
        mati = tersedia * mort
        sisa = tersedia * (1 - mort)
        panen = sisa * v(L + 'PORSI_TEBANG', t, h)
        popa = pp[h] + masuk - mati - panen
        pb = v('L2.E4.PORSI_BULAN', t, h)
        eh = (pp[h] + (masuk - mati - panen) * pb) * HK[t]
        if masuk == 0:
            um = uu[h] + HK[t]; bo = bb[h] + v(L + 'PERTUMBUHAN_TEBU', t, h) * HK[t]
        else:
            um = v(L + 'UMUR_TANAM', t, h) + HK[t] * pb; bo = 0 + v(L + 'PERTUMBUHAN_TEBU', t, h) * HK[t] * pb
        panen_kg = panen * bo
        prodf = v(L + 'PORSI_PRODUKTIF_BLOK', t, h)
        hasil_kg = eh * prodf * v(L + 'TARGET_HASIL', t, h) * v(L + 'BERAT_PER_HASIL', t, h)
        kep = v(L + 'KEPADATAN', t, h)
        jo_unit = (v(L + 'HK_HA_TAHUN', t, h) * v(L + 'JAM_PER_HK', t) / kep if kep else 0) / 12 / HK[t]
        q[h] = dict(awal=pp[h], masuk=masuk, mati=mati, panen=panen, pop=popa, eh=eh, umur=um, bobot=bo, panen_kg=panen_kg,
                    hasil_kg=hasil_kg, kg_out=hasil_kg + panen_kg, jo=eh * jo_unit, prodf=prodf)
        pp[h] = popa; uu[h] = um; bb[h] = bo
    for m in M4:
        q[('pakai', m)] = 0.0
        for h in H4:
            x = q[h]['eh'] * v(L + 'DOSIS_TAHUN', t, h, m) / 12 / HK[t] * (1 + v('L2.E4.SELISIH_PAKAI', t, m))
            q[('pk', h, m)] = x; q[('pakai', m)] += x
    POPQ.append(q)
HPPKG = []
for t in range(3):
    q = POPQ[t]; nxt = min(t + 1, 2)
    for h in H4:
        for k in ['pop', 'eh', 'umur', 'bobot', 'panen_kg', 'hasil_kg', 'masuk']:
            put('L2.E4.' + {'pop': 'POP', 'eh': 'EKOR_HARI', 'umur': 'UMUR', 'bobot': 'BOBOT', 'panen_kg': 'PANEN_KG', 'hasil_kg': 'HASIL_KG', 'masuk': 'MASUK'}[k], 'h=' + h, t, q[h][k])
    # bahan
    hr = {}
    beli_rp_tot = 0.0
    for m in M4:
        harga = v(L + ('HARGA_PUPUK' if m == 'pupuk' else 'HARGA_PESTISIDA'), t)
        tgt = POPQ[nxt][('pakai', m)] * v(L + 'DIO_BAHAN_KEBUN', t, m) / HK[t]
        bu = max(0.0, q[('pakai', m)] + tgt - stok4[m]); brp = bu * harga
        hr[m] = nz(sal4[m] + brp, stok4[m] + bu)
        sal4[m] = sal4[m] + brp - q[('pakai', m)] * hr[m]; stok4[m] = stok4[m] + bu - q[('pakai', m)]
        put('L2.E4.BELI_RP', 'm=' + m, t, brp); put('L2.E4.SALDO_BAHAN', 'm=' + m, t, sal4[m]); beli_rp_tot += brp
    pakai_h = {h: sum(q[('pk', h, m)] * hr[m] for m in M4) for h in H4}
    # hamparan
    ehs = {s: sum(q[h]['eh'] for h in H4 if raw(L + 'HAMPARAN_BLOK', t, h) == s) for s in S4}
    kgs = {s: sum(q[h]['kg_out'] for h in H4 if raw(L + 'HAMPARAN_BLOK', t, h) == s) for s in S4}
    jos = {s: sum(q[h]['jo'] for h in H4 if raw(L + 'HAMPARAN_BLOK', t, h) == s) for s in S4}
    tarif = {s: v(L + 'BORONG_RAWAT', t, s) + v(L + 'PREMI_KG', t, s) * nz(kgs[s], ehs[s]) for s in S4}
    kurang = {s: max(0.0, jos[s] - v(L + 'JML_PLOT', t, s) * v(L + 'PEKERJA_PLOT', t, s) * v('L2.E4.JAM_ORANG_HARI', t, s) * HKJ[t]) for s in S4}
    upah_var4 = (sum(kurang.values()) * v('L1.9.TARIF_JAM_HARIAN', t) + sum(ehs[s] * tarif[s] for s in S4)) * IDU[t]
    put('L2.E4.UPAH_VARIABEL', '', t, upah_var4)
    for s in S4: put('L2.E4.TARIF_UPAH_EKOR', 's=' + s, t, tarif[s]); put('L2.E4.JAM_KURANG', 's=' + s, t, kurang[s])
    kap = {s: v(L + 'JML_PLOT', t, s) * v(L + 'POPULASI_PLOT', t, s) * HK[t] for s in S4}
    util = sum(ehs.values()) / sum(kap.values())
    fs = min(1.0, util / v('L2.E4.KAP_NORMAL', t))
    put('L2.E4.UTIL_RATA', '', t, util); put('L2.E4.FAKTOR_SERAP', '', t, fs)
    EH = sum(q[h]['eh'] for h in H4)
    pool = [SDM['TIDAK_LANGSUNG'][t] * PB4, SDM['STAF_PABRIK'][t] * PB4, PENYP[t] * PB4,
            v('L2.E4.POOL_LISTRIK_DASAR', t) * IDX[t], v('L2.E4.POOL_PEML_KDG_DASAR', t) * IDX[t], v('L2.E4.POOL_SANITASI_DASAR', t) * IDX[t],
            v('L2.E4.POOL_RT_FARM_DASAR', t) * IDX[t], v('L2.E4.POOL_LAB_KESEHATAN_DASAR', t) * IDX[t], v('L2.E4.POOL_ASURANSI_TERNAK_DASAR', t) * IDX[t]]
    gl = v('L2.E4.POOL_LISTRIK_TARIF', t) * EH * IDX[t]; gs = v('L2.E4.POOL_SANITASI_TARIF', t) * EH * IDX[t]
    put('L2.E4.POOL_TUNAI', '', t, sum(pool[3:]) + gl + gs)
    ovh = {h: (gl + gs) * q[h]['eh'] / EH for h in H4}
    idle = 0.0
    for gi, g in enumerate(G4):
        var = pool[gi] * v('L2.E4.POOL_VAR_PCT', t, g); tetap = pool[gi] - var
        idle += tetap * (1 - fs)
        drv = {h: {'JO': q[h]['jo'], 'EH': q[h]['eh'], 'KG': q[h]['kg_out'], 'LUAS': v(L + 'LUAS_BLOK', t, h)}[BASIS4[gi]] for h in H4}
        sd = sum(drv.values())
        if sd == 0: idle += var + tetap * fs; continue
        for h in H4: ovh[h] += (var + tetap * fs) * drv[h] / sd
    put('L2.E4.IDLE', '', t, idle)
    JO = sum(q[h]['jo'] for h in H4)
    upah_h = {h: SDM['LANGSUNG'][t] * PB4 * q[h]['jo'] / JO for h in H4}
    bmasuk = {}; biaya_hasil = {}; biaya_panen = {}; kem = {}; amort = {}
    for h in H4:
        bp = pakai_h[h] + upah_h[h] + ovh[h]
        pk = v(L + 'PORSI_KAPITAL_BLOK', t, h)
        kap_rp = bp * pk; langsung = bp * (1 - pk)
        bmasuk[h] = q[h]['masuk'] * v(L + 'BIBIT_HARGA', t, h)
        sumber = bio[h] + bmasuk[h] + kap_rp
        per = nz(sumber, q[h]['awal'] + q[h]['masuk'])
        kem[h] = q[h]['mati'] * per; prp = q[h]['panen'] * per
        sisa_hari = max(HK[t], v(L + 'UMUR_EKONOMIS', t, h) - q[h]['umur'] + HK[t])
        amort[h] = (sumber - kem[h] - prp) * nz(q[h]['prodf'] * HK[t], sisa_hari)
        bio[h] = sumber - kem[h] - prp - amort[h]
        put('L2.E4.BELI_MASUK', 'h=' + h, t, bmasuk[h])
        biaya_hasil[h] = langsung + amort[h]; biaya_panen[h] = prp
        put('L2.E4.BIAYA_PERIODE', 'h=' + h, t, bp); put('L2.E4.AMORT', 'h=' + h, t, amort[h]); put('L2.E4.BIO_BIAYA', 'h=' + h, t, bio[h])
        put('L2.E4.OVH_H', 'h=' + h, t, ovh[h]); put('L2.E4.UPAH_H', 'h=' + h, t, upah_h[h]); put('L2.E4.KEMATIAN_RP', 'h=' + h, t, kem[h])
    hppkg = {}; hpp_tot = 0.0; susut_tot = 0.0; pdpt = defaultdict(float); internal = 0.0
    for p in P4:
        prod = sum(q[h]['hasil_kg'] * v(L + 'BAURAN_HASIL_KEBUN', t, h, p) + q[h]['panen_kg'] * v(L + 'BAURAN_TEBANG', t, h, p) for h in H4)
        bm = sum(biaya_hasil[h] * v(L + 'BAURAN_HASIL_KEBUN', t, h, p) + biaya_panen[h] * v(L + 'BAURAN_TEBANG', t, h, p) for h in H4)
        tgt = prod * v(L + 'DIO_HASIL_KEBUN', t, p) / HK[t]
        sus = stokp[p] * v('L2.E4.SUSUT_PCT', t, p)
        jual = max(0.0, stokp[p] + prod - tgt - sus)
        hk = nz(salp[p] + bm, stokp[p] + prod); hppkg[p] = hk
        hpp = jual * hk; srp = sus * hk
        salp[p] = salp[p] + bm - hpp - srp; stokp[p] = stokp[p] + prod - jual - sus
        hpp_tot += hpp; susut_tot += srp
        put('L2.E4.JUAL_P', 'p=' + p, t, jual); put('L2.E4.HPP_KG', 'p=' + p, t, hk); put('L2.E4.SALDO_HASIL', 'p=' + p, t, salp[p])
        for c in C4:
            vol = jual * v(L + 'PORSI_KANAL_KEBUN', t, p, c)
            harga = hk if c == 'pabrik pengolahan sendiri' else v(L + 'HARGA_JUAL_LUAR', t, p)
            kotor = vol * harga; net = kotor * (1 - v('L2.E4.DISKON_PCT', t, p, c))
            pdpt[c] += net
            put('L2.E4.PDPT_NETO', f'p={p}|c={c}', t, net)
            if c == 'pabrik pengolahan sendiri': internal += net
            put('L2.E4.VOL_JUAL_BP', f'p={p}|c={c}', t, vol)
    for c in C4: put('L2.E4.IF_PDPT_NETO', 'c=' + c, t, pdpt[c])
    put('L2.E4.IF_PDPT_INTERNAL', '', t, internal)
    put('L2.E4.IF_HPP', '', t, hpp_tot + idle + sum(kem.values()) + susut_tot)
    put('L2.E4.IF_BELI', '', t, beli_rp_tot + sum(bmasuk.values()))
    HPPKG.append(hppkg)

# ===================== E3 bagian biaya =====================
sal3 = {m: s0('L2.E3.SALDO_BAHAN', m) for m in M3}; wip = {p: s0('L2.E3.SALDO_WIP', p) for p in P3}
salj = {p: s0('L2.E3.SALDO_JADI', p) for p in P3}
stik = {b: s0('L2.E3.STOK_IKUTAN_UNIT', b) for b in B3}; salik = {b: s0('L2.E3.SALDO_IKUTAN', b) for b in B3}
for t in range(3):
    q = E3Q[t]; nxt = min(t + 1, 2)
    rg = nz(q[('vp', 'gula kristal')], q[('input', 'gula kristal')])
    hl = {'karet kebun sendiri': HPPKG[t]['karet kering kebun'], 'tebu kebun sendiri': HPPKG[t]['tebu tebang kebun'],
          'biji kakao basah kebun sendiri': HPPKG[t]['biji kakao basah kebun'],
          'karet petani': nz(v(L + 'HARGA_BASAH_KARET', t), v(L + 'KKK_PCT', t)), 'biji kakao basah petani': v(L + 'HARGA_BASAH_KAKAO', t),
          'tebu rakyat': v(L + 'PORSI_PETANI', t) * rg * v(L + 'HARGA_GULA_REF', t), 'jasa tebang dan angkut tebu': v(L + 'HARGA_JASA_TEBANG', t),
          'bahan penolong olah': v(L + 'HARGA_PENOLONG', t), 'kemasan dan karung': v(L + 'HARGA_KEMASAN', t)}
    hr = {}; beli = 0.0; beli_internal = 0.0
    for m in M3:
        hb = nz(hl[m], 1 - v('L2.E3.REFAKSI_PCT', t, m))
        brp = q[('beli_u', m)] * hb; beli += brp
        if 'kebun sendiri' in m: beli_internal += brp
        hr[m] = nz(sal3[m] + brp, q[('stok0', m)] + q[('beli_u', m)])
        sal3[m] = sal3[m] + brp - q[('pakai', m)] * hr[m]
        put('L2.E3.HARGA_BAHAN', 'm=' + m, t, hb); put('L2.E3.BELI_RP', 'm=' + m, t, brp); put('L2.E3.SALDO_BAHAN', 'm=' + m, t, sal3[m])
    put('L3.PRD10.CEK_TRANSFER_RP', '', t, R[('L2.E4.IF_PDPT_INTERNAL', '', t)] - beli_internal)
    # energi
    en = {p: sum(q[('in', p, s)] * v(L + 'ENERGI_KG', t, p, s, j) * v(L + 'HARGA_ENERGI_L3', t, j) for s in S3 for j in J3) * IDX[t] for p in P3}
    # ikutan
    nrv = {b: v(L + 'HARGA_IKUTAN_L3', t, b) * (1 - v(L + 'BIAYA_JUAL_IKUTAN', t, b)) for b in B3}
    kredit = {p: sum(q[('ik', p, b, s)] for b in B3 for s in S3 if False) for p in P3}
    kredit = {p: sum(sum(q[('ik', p, b, s)] for s in S3) * nrv[b] for b in B3) for p in P3}
    pdik = 0.0; hppik = 0.0; bjik = 0.0
    for p in P3:
        put('L2.E3.ENERGI', 'p=' + p, t, en[p]); put('L2.E3.KREDIT_IKUTAN', 'p=' + p, t, kredit[p])
        for s_ in S3: put('L2.E3.INPUT_STASIUN', f'p={p}|s={s_}', t, q[('in', p, s_)])
    for b in B3:
        vol = sum(q[('ik', p, b, s)] for p in P3 for s in S3)
        voln = sum(E3Q[nxt][('ik', p, b, s)] for p in P3 for s in S3)
        tgt = voln * v(L + 'DIO_IKUTAN_L3', t, b) / HK[t]
        jual = max(0.0, stik[b] + vol - tgt)
        rata = nz(salik[b] + vol * nrv[b], stik[b] + vol)
        salik[b] = salik[b] + vol * nrv[b] - jual * rata; stik[b] = stik[b] + vol - jual
        pd = jual * v(L + 'HARGA_IKUTAN_L3', t, b); pdik += pd; hppik += jual * rata; bjik += pd * v(L + 'BIAYA_JUAL_IKUTAN', t, b)
        put('L2.E3.PDPT_IKUTAN', 'b=' + b, t, pd); put('L2.E3.SALDO_IKUTAN', 'b=' + b, t, salik[b])
    # pool
    JMT = sum(q[('jmp', p)] for p in P3)
    pool = [SDM['TIDAK_LANGSUNG'][t] * PB3, SDM['STAF_PABRIK'][t] * PB3, PENYP[t] * PB3,
            v('L2.E3.POOL_LISTRIK_DASAR', t) * IDX[t], v('L2.E3.POOL_AIR_DASAR', t) * IDX[t], v('L2.E3.POOL_PEML_MESIN_DASAR', t) * IDX[t],
            v('L2.E3.POOL_PEML_BANG_DASAR', t) * IDX[t], v('L2.E3.POOL_RT_PABRIK_DASAR', t) * IDX[t], v('L2.E3.POOL_MUTU_DASAR', t) * IDX[t],
            v('L2.E3.POOL_ASURANSI_PABRIK_DASAR', t) * IDX[t]]
    gerak = (v('L2.E3.POOL_LISTRIK_TARIF', t) + v('L2.E3.POOL_AIR_TARIF', t) + v('L2.E3.POOL_PEML_MESIN_TARIF', t)) * JMT * IDX[t]
    put('L2.E3.IF_OVH_TUNAI', '', t, sum(pool[3:]) + gerak + sum(en.values()))
    BAS3 = ['JO', 'JO', 'JM', 'JM', 'JM', 'JM', 'LUAS', 'JO', 'VP', 'JM']
    fs = min(1.0, q['upen'] / v('L2.E3.KAP_NORMAL', t))
    ovh = {p: gerak * q[('jmp', p)] / JMT for p in P3}; idle = 0.0
    for gi, g in enumerate(G3):
        var = pool[gi] * v('L2.E3.POOL_VAR_PCT', t, g); tetap = pool[gi] - var; idle += tetap * (1 - fs)
        drv = {p: {'JO': q[('jop', p)], 'JM': q[('jmp', p)], 'VP': q[('vp', p)], 'LUAS': v('L2.E3.LUAS_PRODUK', t, p)}[BAS3[gi]] for p in P3}
        sd = sum(drv.values())
        if sd == 0: idle += var + tetap * fs; continue
        for p in P3: ovh[p] += (var + tetap * fs) * drv[p] / sd
    put('L2.E3.FAKTOR_SERAP', '', t, fs); put('L2.E3.IDLE', '', t, idle)
    JOT = sum(q[('jop', p)] for p in P3)
    hpp3 = 0.0; afk = 0.0; pdpt3 = defaultdict(float)
    for p in P3:
        upah = SDM['LANGSUNG'][t] * PB3 * q[('jop', p)] / JOT
        bahan = sum(q[('pk', p, m)] * hr[m] for m in M3)
        bprod = bahan + upah + en[p] + ovh[p] - kredit[p]
        w = bprod * v('L2.E3.HARI_WIP', t, p) / HK[t]
        selesai = bprod + wip[p] - w; wip[p] = w
        hu = nz(salj[p] + selesai, q[('stok0', p)] + q[('vp', p)])
        hpp = vj3[t][p] * hu; af = q[('hapus', p)] * hu
        salj[p] = salj[p] + selesai - hpp - af; hpp3 += hpp; afk += af
        put('L2.E3.BIAYA_PROD', 'p=' + p, t, bprod); put('L2.E3.HPP_UNIT', 'p=' + p, t, hu); put('L2.E3.SALDO_JADI', 'p=' + p, t, salj[p])
        put('L2.E3.SALDO_WIP', 'p=' + p, t, w); put('L2.E3.OVH_PRODUK', 'p=' + p, t, ovh[p]); put('L2.E3.UPAH_PRODUK', 'p=' + p, t, upah)
        for c in C3:
            kotor = volj3[t][(p, c)] * v(L + 'HARGA_OLAHAN', t, p, c)
            dis = kotor * v(L + 'POTONGAN_MUTU', t, p, c); kl = kotor * v('L2.E3.KLAIM_PCT', t, p, c)
            ret = (kotor - dis) * v('L2.E3.RETUR_PCT', t, p, c)
            pdpt3[c] += kotor - dis - kl - ret
            put('L2.E3.PDPT_NETO', f'p={p}|c={c}', t, kotor - dis - kl - ret)
    for c in C3: put('L2.E3.IF_PDPT_NETO', 'c=' + c, t, pdpt3[c])
    put('L2.E3.IF_HPP', '', t, hpp3 + idle + afk + hppik)
    put('L2.E3.IF_BEBAN_JUAL_ENGINE', '', t, bjik)
    put('L2.E3.IF_BELI', '', t, beli)
    put('L2.E3.IF_PDPT_SAMPINGAN', '', t, pdik)

# ===================== Banding =====================
n = 0; beda = 0
for (i, idx, t), x in sorted(R.items()):
    m = mv(i, idx, t)
    if m == '' or m is None: print('TIDAK ADA', i, idx, PER[t]); continue
    n += 1
    if abs(x - m) > 1e-6 * max(1.0, abs(m)):
        beda += 1; print('BEDA', i, idx, PER[t], 'tangan', x, 'mesin', m)
print('dibanding', n, 'beda', beda)
