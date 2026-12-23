"""Pemeriksa penulis PRD-59: menghitung pos engine E4 (kebun HTI) dan E3 (pembibitan + pabrik chip) dengan cara yang ditulis
di KEBIJAKAN bagian B-E, dari masukan/, lalu membandingkannya dengan keluaran mesin lama di /tmp/p59 (20 Des 02:26, sesudah
registry dibangun ulang 20 Des 01:31). Angka lapis umum yang dipakai engine (biaya SDM per kelompok, penyusutan PABRIK,
indeks, hari kerja) diambil dari keluaran itu supaya pemeriksaan terpusat pada engine. Mesin hitung tidak dijalankan.
Pola: PRD-10/tertutup/hitung_tangan.py. Pemakaian: python3 -I hitung_tangan.py [folder_hasil].
Revisi 11: keluaran bawaan kini /tmp/s7/f/PRD-59; sisa umur jalan dibaca per bulan (K-17b); biaya konversi pabrik dan kebun (K-34, K-134) ikut
dibanding; pos lapis umum dan akun TB yang berubah diperiksa di periksa_rev11.py."""
import csv, math, sys
from collections import defaultdict
D = '/home/claude/backtest/PRD-59/masukan/'
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/s7/f/PRD-59'
PER = ['2027-01', '2027-02', '2027-03']
HK = [31, 28, 31]
L = 'L3.PRD59.'

ang = defaultdict(list)
BASIS = {}
for r in csv.DictReader(open(D + 'anggota.csv', encoding='utf-8')):
    ang[(r['dimensi'], r['lingkup'])].append(r['anggota'])
    if r['dimensi'] == 's' and r['lingkup'] == 'E3':
        BASIS[r['anggota']] = r['atribut'].split('=')[1]
H4 = ang[('h', 'E4')]; S4 = ang[('s', 'E4')]; M4 = ang[('m', 'E4')]; P4 = ang[('p', 'E4')]; C4 = ang[('c', 'E4')]; G4 = ang[('g', 'E4')]
P3 = ang[('p', 'E3')]; C3 = ang[('c', 'E3')]; S3 = ang[('s', 'E3')]; M3 = ang[('m', 'E3')]; B3 = ang[('b', 'E3')]; J3 = ang[('j', 'E3')]; G3 = ang[('g', 'E3')]
BIBIT, CHIP = 'bibit siap tanam', 'chip kayu'
PEMB, OLAH = 'pembibitan', 'pengolahan log menjadi chip'
KEBUN_C, PULP_C = 'kebun tanam sendiri', 'pabrik pulp dan pembeli chip'
SENDIRI_C, LUAR_C = 'pabrik chip sendiri', 'pembeli log pihak ketiga'
KAYU = 'kayu bulat hasil tebang'
LOG_M = 'kayu bulat kebun sendiri'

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
PB4 = v(L + 'PORSI_BERSAMA_E4', 0); PB3 = v(L + 'PORSI_BERSAMA_E3', 0)
SDM = {k: [mv('L1.9.BIAYA_SDM', 'k=' + k, t) for t in range(3)] for k in ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK']}
PENYP = [mv('L1.11.PENY_TUJUAN', 'u=PABRIK', t) + mv('L1.12.PENY_ROU_TUJUAN', 'u=PABRIK', t) for t in range(3)]
R = {}
def put(i, idx, t, x): R[(i, idx, t)] = x
def nz(a, b): return a / b if b else 0.0

# ===================== E4 kuantitas (semua bulan) =====================
POPQ = []
pp = {h: s0('L2.E4.POP', h) for h in H4}; uu = {h: s0('L2.E4.UMUR', h) for h in H4}; bb = {h: s0('L2.E4.BOBOT', h) for h in H4}
for t in range(3):
    q = {}
    for h in H4:
        masuk = v(L + 'LUAS_TANAM', t, h) * v(L + 'POKOK_HA', t, h) * (1 + v(L + 'SULAM_PCT', t, h))
        mt = v(L + 'AFKIR_BIBIT_PCT', t, h)
        tersedia = pp[h] + masuk * (1 - mt)
        mort = v(L + 'MORT_POHON', t, h); cullp = v(L + 'PENJARANGAN', t, h)
        mati = masuk * mt + tersedia * mort
        cull = tersedia * cullp
        sisa = tersedia * (1 - mort - cullp)
        panen = sisa * v(L + 'PORSI_PANEN_BLOK', t, h)
        popa = pp[h] + masuk - mati - cull - panen
        pb = v(L + 'PORSI_BULAN_BLOK', t, h)
        eh = (pp[h] + (masuk - mati - cull - panen) * pb) * HK[t]
        if masuk == 0:
            um = uu[h] + HK[t]; bo = bb[h] + v(L + 'RIAP_POHON', t, h) * HK[t]
        else:
            um = v(L + 'UMUR_TANAM', t, h) + HK[t] * pb; bo = v(L + 'BOBOT_AWAL', t, h) + v(L + 'RIAP_POHON', t, h) * HK[t] * pb
        kep = v(L + 'POKOK_HA', t, h)
        jo_unit = (v(L + 'HK_HA_TAHUN', t, h) * v(L + 'JAM_PER_HK', t) / kep if kep else 0) / 12 / HK[t]
        q[h] = dict(awal=pp[h], masuk=masuk, mati=mati, cull=cull, panen=panen, pop=popa, eh=eh, umur=um, bobot=bo,
                    panen_kg=panen * bo, kg_hidup=popa * bo, jo=eh * jo_unit)
        pp[h] = popa; uu[h] = um; bb[h] = bo
    for m in M4:
        q[('pakai', m)] = 0.0
        for h in H4:
            x = (q[h]['eh'] * v(L + 'DOSIS_TAHUN', t, h, m) / 12 / HK[t] + q[h]['masuk'] * v(L + 'DOSIS_TANAM', t, h, m)) * (1 + v('L2.E4.SELISIH_PAKAI', t, m))
            q[('pk', h, m)] = x; q[('pakai', m)] += x
    POPQ.append(q)
    for h in H4:
        for k, nm in [('pop', 'POP'), ('eh', 'EKOR_HARI'), ('umur', 'UMUR'), ('bobot', 'BOBOT'), ('panen_kg', 'PANEN_KG'), ('masuk', 'MASUK'),
                      ('mati', 'MATI'), ('cull', 'CULL'), ('panen', 'PANEN'), ('kg_hidup', 'KG_HIDUP')]:
            put('L2.E4.' + nm, 'h=' + h, t, q[h][k])

# ===================== E3 kuantitas (semua bulan) =====================
def rend(p, s, t):
    if raw('L2.E3.TIDAK_LEWAT', t, p, s) == 'YA': return 1.0
    x = {(BIBIT, PEMB): L + 'REND_BIBIT', (CHIP, OLAH): L + 'REND_CHIP'}.get((p, s))
    return v(x, t) if x and not kosong(x, t) else 1.0
def lewat(p, s, t): return raw('L2.E3.TIDAK_LEWAT', t, p, s) != 'YA'
def volj(t):
    return {(BIBIT, KEBUN_C): sum(POPQ[t][h]['masuk'] for h in H4), (CHIP, PULP_C): v(L + 'VOL_CHIP', t),
            (BIBIT, PULP_C): 0.0, (CHIP, KEBUN_C): 0.0}
volj3 = [volj(t) for t in range(3)]
vj3 = [{p: sum(volj3[t][(p, c)] for c in C3) for p in P3} for t in range(3)]
stokj = {p: s0('L2.E3.STOK_JADI_UNIT', p) for p in P3}
E3Q = []
for t in range(3):
    q = {}; nxt = min(t + 1, 2)
    for p in P3:
        tgt = vj3[nxt][p] * v(L + 'DIO_PRODUK_E3', t, p) / HK[t]
        hapus = stokj[p] * v(L + 'AFKIR_BIBIT_NURSERY', t, p)
        vp = max(0.0, vj3[t][p] + tgt + hapus - stokj[p])
        q[('vp', p)] = vp; q[('hapus', p)] = hapus; q[('stok0', p)] = stokj[p]
        stokj[p] = stokj[p] + vp - vj3[t][p] - hapus
        q[('input', p)] = vp / math.prod(rend(p, s, t) for s in S3)
        for i, s in enumerate(S3):
            inp = vp / math.prod(rend(p, s2, t) for s2 in S3[i:]) if lewat(p, s, t) else 0.0
            q[('in', p, s)] = inp
            for b in B3:
                q[('ik', p, b, s)] = inp * (v(L + 'KOEF_KULIT', t) if (p, s) == (CHIP, OLAH) else 0.0)
    JMU = {(BIBIT, PEMB): v(L + 'JAM_MESIN_UNIT_L3', t, BIBIT, PEMB), (CHIP, OLAH): v(L + 'JAM_MESIN_UNIT_L3', t, CHIP, OLAH)}
    JOU = {(BIBIT, PEMB): v(L + 'JAM_ORANG_UNIT_L3', t, BIBIT, PEMB), (CHIP, OLAH): v(L + 'JAM_ORANG_UNIT_L3', t, CHIP, OLAH)}
    for s in S3:
        jt = HKJ[t] * v(L + 'SHIFT_TAHAP', t, s) * v(L + 'JAM_SHIFT_TAHAP', t, s) * v(L + 'LINI_TAHAP', t, s) * (1 - v(L + 'HENTI_TAHAP', t, s))
        jps = HKJ[t] * v(L + 'JAM_SHIFT_TAHAP', t, s) * v(L + 'LINI_TAHAP', t, s) * (1 - v(L + 'HENTI_TAHAP', t, s))
        jm = sum(q[('in', p, s)] * JMU.get((p, s), 0) for p in P3)
        q[('jt', s)] = jt; q[('jm', s)] = jm; q[('util', s)] = nz(jm, jt)
        q[('jo', s)] = sum(q[('in', p, s)] * JOU.get((p, s), 0) for p in P3)
        cad = v('L2.E3.SHIFT_CADANGAN', t, s)
        sa_ = min(cad, math.ceil(max(0.0, jm - jt) / jps)) if (cad and jps) else 0
        q[('shift', s)] = sa_
        q[('biaya_shift', s)] = sa_ * v('L2.E3.BIAYA_SHIFT_DASAR', t, s) * IDU[t]
        q[('hc', s)] = v(L + 'ORANG_TAHAP', t, s) * v(L + 'LINI_TAHAP', t, s) * (v(L + 'SHIFT_TAHAP', t, s) + sa_)
    for p in P3:
        q[('jmp', p)] = sum(q[('in', p, s)] * JMU.get((p, s), 0) for s in S3)
        q[('jop', p)] = sum(q[('in', p, s)] * JOU.get((p, s), 0) for s in S3)
    q['upen'] = max(q[('util', s)] for s in S3)
    q['upah_var'] = sum(q[('jo', s)] for s in S3 if BASIS[s] == 'JAM') * v('L1.9.TARIF_JAM_HARIAN', t) * IDU[t]
    for m in M3: q[('pakai', m)] = 0.0
    for p in P3:
        for m in M3:
            x = 0.0
            if p == BIBIT and m == 'media tanam dan bahan bibit': x = q[('vp', p)] * v(L + 'RESEP_MEDIA', t)
            if p == CHIP and m in (LOG_M, 'jasa angkut dan penimbunan kayu'): x = q[('input', p)] * v(L + 'RESEP_LOG', t)
            if p == CHIP and m == 'bahan penolong pabrik chip': x = q[('vp', p)] * v(L + 'RESEP_PENOLONG', t)
            x *= 1 + v('L2.E3.SELISIH_PAKAI', t, m)
            q[('pk', p, m)] = x; q[('pakai', m)] += x
    E3Q.append(q)
stok3 = {m: s0('L2.E3.STOK_UNIT', m) for m in M3}
for t in range(3):
    q = E3Q[t]; nxt = min(t + 1, 2)
    for m in M3:
        tgt = E3Q[nxt][('pakai', m)] * v(L + 'DIO_KAYU_PABRIK', t, m) / HK[t]
        b = max(0.0, q[('pakai', m)] + tgt - stok3[m])
        q[('beli_u', m)] = b; q[('stok0', m)] = stok3[m]
        stok3[m] = stok3[m] + b - q[('pakai', m)]
        put('L2.E3.BELI_UNIT', 'm=' + m, t, b); put('L2.E3.PAKAI_M', 'm=' + m, t, q[('pakai', m)])
    put('L2.E3.UPAH_VARIABEL', '', t, q['upah_var']); put('L2.E3.UTIL_PENENTU', '', t, q['upen'])
    for s in S3:
        put('L2.E3.SHIFT_AKTIF', 's=' + s, t, q[('shift', s)]); put('L2.E3.BIAYA_SHIFT', 's=' + s, t, q[('biaya_shift', s)])
        put('L2.E3.HC_STASIUN', 's=' + s, t, q[('hc', s)]); put('L2.E3.JAM_MESIN', 's=' + s, t, q[('jm', s)])
        for p in P3: put('L2.E3.INPUT_STASIUN', f'p={p}|s={s}', t, q[('in', p, s)])
    put('L2.E3.IF_UPAH_VARIABEL', '', t, q['upah_var'] + sum(q[('biaya_shift', s)] for s in S3))
    for p in P3:
        put('L2.E3.VOL_PROD', 'p=' + p, t, q[('vp', p)]); put('L2.E3.INPUT_UNIT', 'p=' + p, t, q[('input', p)])
        for c in C3: put('L2.E3.VOL_JUAL_BP', f'p={p}|c={c}', t, volj3[t][(p, c)])

# ===================== per bulan: E4 uang lalu E3 uang =====================
bio = {h: s0('L2.E4.BIO_BIAYA', h) for h in H4}; adj = {h: s0('L2.E4.ADJ_NW', h) for h in H4}
stok4 = {m: s0('L2.E4.STOK_UNIT', m) for m in M4}; sal4 = {m: s0('L2.E4.SALDO_BAHAN', m) for m in M4}
stokp = {p: s0('L2.E4.STOK_KG', p) for p in P4}; salp = {p: s0('L2.E4.SALDO_HASIL', p) for p in P4}
BASIS4 = ['JO', 'JO', 'LUAS', 'EH', 'LUAS', 'EH', 'JO', 'KG', 'EH']
sal3 = {m: s0('L2.E3.SALDO_BAHAN', m) for m in M3}; wip = {p: s0('L2.E3.SALDO_WIP', p) for p in P3}
salj = {p: s0('L2.E3.SALDO_JADI', p) for p in P3}
stik = {b: s0('L2.E3.STOK_IKUTAN_UNIT', b) for b in B3}; salik = {b: s0('L2.E3.SALDO_IKUTAN', b) for b in B3}
aset_lain = s0('L2.E3.SALDO_ASET_LAIN')
hpp_bibit_lalu = s0('L2.E3.HPP_UNIT', BIBIT)
for t in range(3):
    q = POPQ[t]; nxt = min(t + 1, 2)
    # ---- E4 bahan
    hr = {}; beli_rp_tot = 0.0
    for m in M4:
        harga = v(L + ('HARGA_PUPUK' if m == 'pupuk' else 'HARGA_HERBISIDA'), t)
        tgt = POPQ[nxt][('pakai', m)] * v(L + 'DIO_BAHAN_KEBUN', t, m) / HK[t]
        bu = max(0.0, q[('pakai', m)] + tgt - stok4[m]); brp = bu * harga
        hr[m] = nz(sal4[m] + brp, stok4[m] + bu)
        sal4[m] = sal4[m] + brp - q[('pakai', m)] * hr[m]; stok4[m] = stok4[m] + bu - q[('pakai', m)]
        put('L2.E4.BELI_RP', 'm=' + m, t, brp); put('L2.E4.SALDO_BAHAN', 'm=' + m, t, sal4[m]); beli_rp_tot += brp
        put('L2.E4.PAKAI_M', 'm=' + m, t, q[('pakai', m)])
    pakai_h = {h: sum(q[('pk', h, m)] * hr[m] for m in M4) for h in H4}
    # ---- E4 hamparan
    ham = {h: raw(L + 'HAMPARAN_BLOK', t, h) for h in H4}
    ehs = {s: sum(q[h]['eh'] for h in H4 if ham[h] == s) for s in S4}
    jos = {s: sum(q[h]['jo'] for h in H4 if ham[h] == s) for s in S4}
    kurang = {s: max(0.0, jos[s] - v(L + 'JML_HAMPARAN', t, s) * v(L + 'PEKERJA_HAMPARAN', t, s) * v(L + 'JAM_ORANG_HAMPARAN', t, s) * HKJ[t]) for s in S4}
    upah_var4 = (sum(kurang.values()) * v('L1.9.TARIF_JAM_HARIAN', t) + sum(ehs[s] * v(L + 'TARIF_BORONG', t, s) for s in S4)) * IDU[t]
    put('L2.E4.UPAH_VARIABEL', '', t, upah_var4)
    for s in S4: put('L2.E4.JAM_KURANG', 's=' + s, t, kurang[s]); put('L2.E4.EKOR_HARI_S', 's=' + s, t, ehs[s])
    kap = {s: v(L + 'JML_HAMPARAN', t, s) * v(L + 'POHON_HAMPARAN', t, s) * (HK[t] - v('L2.E4.HARI_KOSONG', t, s)) for s in S4}
    util = sum(ehs.values()) / sum(kap.values())
    fs = min(1.0, util / v(L + 'KAP_NORMAL_E4', t))
    put('L2.E4.UTIL_RATA', '', t, util); put('L2.E4.FAKTOR_SERAP', '', t, fs)
    EH = sum(q[h]['eh'] for h in H4)
    pool = [SDM['TIDAK_LANGSUNG'][t] * PB4, SDM['STAF_PABRIK'][t] * PB4, PENYP[t] * PB4,
            v('L2.E4.POOL_LISTRIK_DASAR', t) * IDX[t], v('L2.E4.POOL_PEML_KDG_DASAR', t) * IDX[t], v(L + 'LINDUNG_HUTAN', t) * IDX[t],
            v(L + 'KAMP_LOGISTIK', t) * IDX[t], v(L + 'UKUR_PLOT', t) * IDX[t], v(L + 'ASURANSI_TANAMAN', t) * IDX[t]]
    gl = v('L2.E4.POOL_LISTRIK_TARIF', t) * EH * IDX[t]; gs = v('L2.E4.POOL_SANITASI_TARIF', t) * EH * IDX[t]
    put('L2.E4.POOL_TUNAI', '', t, sum(pool[3:]) + gl + gs)
    ovh = {h: (gl + gs) * q[h]['eh'] / EH for h in H4}
    idle = 0.0
    for gi, g in enumerate(G4):
        var = pool[gi] * v('L2.E4.POOL_VAR_PCT', t, g); tetap = pool[gi] - var
        idle += tetap * (1 - fs)
        drv = {h: {'JO': q[h]['jo'], 'EH': q[h]['eh'], 'KG': q[h]['panen_kg'], 'LUAS': v(L + 'LUAS_BLOK', t, h)}[BASIS4[gi]] for h in H4}
        sd = sum(drv.values())
        if sd == 0: idle += var + tetap * fs; continue
        for h in H4: ovh[h] += (var + tetap * fs) * drv[h] / sd
    put('L2.E4.IDLE', '', t, idle)
    JO = sum(q[h]['jo'] for h in H4)
    upah_h = {h: SDM['LANGSUNG'][t] * PB4 * q[h]['jo'] / JO for h in H4}
    bmasuk = {}; biaya_panen = {}; kem = {}; ubah = {}; afk = {}
    for h in H4:
        bp = pakai_h[h] + upah_h[h] + ovh[h]
        pk = v(L + 'PORSI_KAPITAL_BLOK', t, h)
        kap_rp = bp * pk
        bmasuk[h] = q[h]['masuk'] * hpp_bibit_lalu
        sumber = bio[h] + bmasuk[h] + kap_rp
        per = nz(sumber, q[h]['awal'] + q[h]['masuk'])
        kem[h] = (q[h]['mati'] + q[h]['cull']) * per; prp = q[h]['panen'] * per
        bio[h] = sumber - kem[h] - prp      # porsi menghasilkan kosong -> amortisasi nol
        pn = v(L + 'PORSI_NW', t, h); hw = v(L + 'HARGA_WAJAR', t, h); bj = v(L + 'BIAYA_JUAL_NW', t, h)
        nw_ukur = q[h]['kg_hidup'] * hw * (1 - bj)
        target = pn * (nw_ukur - bio[h])
        lepas = pn * (q[h]['panen_kg'] * hw * (1 - bj) - prp)
        ubah[h] = target - (adj[h] - lepas); adj[h] = target
        afk[h] = q[h]['cull'] * q[h]['bobot'] * v(L + 'PORSI_JUAL_JARANG', t, h) * v(L + 'HARGA_JARANG', t, h)
        biaya_panen[h] = prp + lepas
        put('L2.E4.BELI_MASUK', 'h=' + h, t, bmasuk[h]); put('L2.E4.BIAYA_PERIODE', 'h=' + h, t, bp); put('L2.E4.BIO_BIAYA', 'h=' + h, t, bio[h])
        put('L2.E4.BIAYA_KONVERSI', 'h=' + h, t, upah_h[h] + ovh[h])   # K-134
        put('L2.E4.OVH_H', 'h=' + h, t, ovh[h]); put('L2.E4.UPAH_H', 'h=' + h, t, upah_h[h]); put('L2.E4.KEMATIAN_RP', 'h=' + h, t, kem[h])
        put('L2.E4.PANEN_RP', 'h=' + h, t, prp); put('L2.E4.ADJ_LEPAS', 'h=' + h, t, lepas); put('L2.E4.UBAH_NW', 'h=' + h, t, ubah[h])
        put('L2.E4.ADJ_NW', 'h=' + h, t, adj[h]); put('L2.E4.NW_UKUR', 'h=' + h, t, nw_ukur); put('L2.E4.PDPT_AFKIR', 'h=' + h, t, afk[h])
        put('L2.E4.BIAYA_PANEN_T', 'h=' + h, t, biaya_panen[h])
    hpp_tot = 0.0; susut_tot = 0.0; pdpt = defaultdict(float); internal = 0.0; hppkg = {}
    for p in P4:
        prod = sum(q[h]['panen_kg'] for h in H4) * (1 - v(L + 'SUSUT_TEBANG', t, p))
        bm = sum(biaya_panen[h] for h in H4)
        tgt = prod * v(L + 'DIO_KAYU', t, p) / HK[t]
        sus = stokp[p] * v(L + 'SUSUT_KAYU', t, p)
        jual = max(0.0, stokp[p] + prod - tgt - sus)
        hk = nz(salp[p] + bm, stokp[p] + prod); hppkg[p] = hk
        hpp = jual * hk; srp = sus * hk
        salp[p] = salp[p] + bm - hpp - srp; stokp[p] = stokp[p] + prod - jual - sus
        hpp_tot += hpp; susut_tot += srp
        put('L2.E4.PROD_KG_P', 'p=' + p, t, prod); put('L2.E4.JUAL_P', 'p=' + p, t, jual); put('L2.E4.HPP_KG', 'p=' + p, t, hk)
        put('L2.E4.SALDO_HASIL', 'p=' + p, t, salp[p]); put('L2.E4.HPP', 'p=' + p, t, hpp); put('L2.E4.SUSUT_RP', 'p=' + p, t, srp)
        for c in C4:
            vol = jual * v(L + 'PORSI_KANAL_KAYU', t, p, c)
            harga = hk if c == SENDIRI_C else v(L + 'HARGA_LOG_LUAR', t, p)
            kotor = vol * harga
            dis = kotor * (v(L + 'POTONGAN_MUTU_LOG', t, p) if c == LUAR_C else 0)
            ret = (kotor - dis) * (v(L + 'RETUR_LOG', t, p) if c == LUAR_C else 0)
            net = kotor - dis - ret
            pdpt[c] += net
            if c == SENDIRI_C: internal += net
            put('L2.E4.PDPT_NETO', f'p={p}|c={c}', t, net); put('L2.E4.VOL_JUAL_BP', f'p={p}|c={c}', t, vol)
    for c in C4: put('L2.E4.IF_PDPT_NETO', 'c=' + c, t, pdpt[c])
    put('L2.E4.IF_PDPT_INTERNAL', '', t, internal)
    put('L2.E4.IF_HPP', '', t, hpp_tot + idle + sum(kem.values()) + susut_tot)
    put('L2.E4.IF_BELI', '', t, beli_rp_tot + sum(bmasuk.values()))
    put('L2.E4.IF_PL_LAIN', '', t, sum(ubah.values())); put('L2.E4.IF_PDPT_SAMPINGAN', '', t, sum(afk.values()))
    put('L2.E4.IF_ASET_OPS_LAIN', '', t, sum(bio.values()) + sum(adj.values()))
    put('L2.E4.IF_SALDO_PERSEDIAAN', '', t, sum(sal4.values()) + sum(salp.values()))
    # ---- E3 uang
    q3 = E3Q[t]
    hl = {'media tanam dan bahan bibit': v(L + 'HARGA_MEDIA', t), LOG_M: hppkg[KAYU] * (1 - v('L2.E3.REFAKSI_PCT', t, LOG_M)),
          'jasa angkut dan penimbunan kayu': v(L + 'HARGA_ANGKUT', t), 'bahan penolong pabrik chip': v(L + 'HARGA_PENOLONG', t)}
    hr3 = {}; beli = 0.0; beli_int = 0.0
    for m in M3:
        hb = nz(hl[m], 1 - v('L2.E3.REFAKSI_PCT', t, m))
        brp = q3[('beli_u', m)] * hb; beli += brp
        if m == LOG_M: beli_int += brp
        hr3[m] = nz(sal3[m] + brp, q3[('stok0', m)] + q3[('beli_u', m)])
        sal3[m] = sal3[m] + brp - q3[('pakai', m)] * hr3[m]
        put('L2.E3.HARGA_BAHAN', 'm=' + m, t, hb); put('L2.E3.BELI_RP', 'm=' + m, t, brp); put('L2.E3.SALDO_BAHAN', 'm=' + m, t, sal3[m])
    put('L3.PRD59.CEK_TRANSFER_RP_KAYU', '', t, internal - beli_int)
    en = {p: sum(q3[('in', p, s)] * (v(L + 'LISTRIK_UNIT', t) if (p, s) == (CHIP, OLAH) else 0) * v(L + 'HARGA_ENERGI_CHIP', t) for s in S3) * IDX[t] for p in P3}
    nrv = {b: v(L + 'HARGA_KULIT', t) * (1 - v('L2.E3.BIAYA_IKUTAN_PCT', t, b)) for b in B3}
    kredit = {p: sum(sum(q3[('ik', p, b, s)] for s in S3) * nrv[b] for b in B3) for p in P3}
    pdik = 0.0; hppik = 0.0; bjik = 0.0
    for p in P3: put('L2.E3.ENERGI', 'p=' + p, t, en[p]); put('L2.E3.KREDIT_IKUTAN', 'p=' + p, t, kredit[p])
    for b in B3:
        vol = sum(q3[('ik', p, b, s)] for p in P3 for s in S3)
        voln = sum(E3Q[nxt][('ik', p, b, s)] for p in P3 for s in S3)
        tgt = voln * v('L2.E3.DIO_IKUTAN', t, b) / HK[t]
        jual = max(0.0, stik[b] + vol - tgt)
        rata = nz(salik[b] + vol * nrv[b], stik[b] + vol)
        salik[b] = salik[b] + vol * nrv[b] - jual * rata; stik[b] = stik[b] + vol - jual
        pd = jual * v(L + 'HARGA_KULIT', t); pdik += pd; hppik += jual * rata; bjik += pd * v('L2.E3.BIAYA_IKUTAN_PCT', t, b)
        put('L2.E3.PDPT_IKUTAN', 'b=' + b, t, pd); put('L2.E3.SALDO_IKUTAN', 'b=' + b, t, salik[b])
    JMT = sum(q3[('jmp', p)] for p in P3)
    pool = [SDM['TIDAK_LANGSUNG'][t] * PB3, SDM['STAF_PABRIK'][t] * PB3, PENYP[t] * PB3,
            v(L + 'LISTRIK_PABRIK', t) * IDX[t], v('L2.E3.POOL_AIR_DASAR', t) * IDX[t], v(L + 'PEML_ALAT_CHIP', t) * IDX[t],
            v('L2.E3.POOL_PEML_BANG_DASAR', t) * IDX[t], (v(L + 'IURAN_IZIN', t) + v(L + 'KEAMANAN_PABRIK', t)) * IDX[t],
            v(L + 'MUTU_UKUR', t) * IDX[t], v(L + 'ASURANSI_PABRIK', t) * IDX[t]]
    gerak = (v('L2.E3.POOL_LISTRIK_TARIF', t) + v('L2.E3.POOL_AIR_TARIF', t) + v('L2.E3.POOL_PEML_MESIN_TARIF', t)) * JMT * IDX[t]
    put('L2.E3.IF_OVH_TUNAI', '', t, sum(pool[3:]) + gerak + sum(en.values()))
    BAS3 = ['JO', 'JO', 'JM', 'JM', 'JM', 'JM', 'LUAS', 'JO', 'VP', 'JM']
    fs3 = min(1.0, q3['upen'] / v(L + 'KAP_NORMAL_E3', t))
    ovh3 = {p: gerak * q3[('jmp', p)] / JMT for p in P3}; idle3 = 0.0
    for gi, g in enumerate(G3):
        var = pool[gi] * v('L2.E3.POOL_VAR_PCT', t, g); tetap = pool[gi] - var; idle3 += tetap * (1 - fs3)
        drv = {p: {'JO': q3[('jop', p)], 'JM': q3[('jmp', p)], 'VP': q3[('vp', p)], 'LUAS': v('L2.E3.LUAS_PRODUK', t, p)}[BAS3[gi]] for p in P3}
        sd = sum(drv.values())
        if sd == 0: idle3 += var + tetap * fs3; continue
        for p in P3: ovh3[p] += (var + tetap * fs3) * drv[p] / sd
    put('L2.E3.FAKTOR_SERAP', '', t, fs3); put('L2.E3.IDLE', '', t, idle3)
    JOT = sum(q3[('jop', p)] for p in P3)
    roy = v(L + 'TARIF_PUNGUTAN', t) * sum(q[h]['panen_kg'] for h in H4)
    capex = v(L + 'JALAN_CAPEX', t); depl = (aset_lain + capex) / v(L + 'SISA_UMUR_JALAN', t); aset_lain = aset_lain + capex - depl
    put('L3.PRD59.PUNGUTAN_BULAN', '', t, roy); put('L3.PRD59.PENY_JALAN', '', t, depl)
    for h in H4: put('L3.PRD59.TANAM_POHON', 'h=' + h, t, q[h]['masuk'])
    put('L2.E3.BEBAN_ROYALTI', '', t, roy); put('L2.E3.SALDO_UTANG_ROYALTI', '', t, roy * v(L + 'HARI_BAYAR_PUNGUTAN', t) / HK[t])
    put('L2.E3.DEPLESI_ASET_LAIN', '', t, depl); put('L2.E3.SALDO_ASET_LAIN', '', t, aset_lain)
    hpp3 = 0.0; afk3 = 0.0; pdpt3 = defaultdict(float); int3 = 0.0
    for p in P3:
        upah = SDM['LANGSUNG'][t] * PB3 * q3[('jop', p)] / JOT
        bahan = sum(q3[('pk', p, m)] * hr3[m] for m in M3)
        konversi = upah + en[p] + ovh3[p]                              # K-34
        bprod = bahan + konversi - kredit[p]
        put('L2.E3.BIAYA_KONVERSI', 'p=' + p, t, konversi)
        w = bprod * v(L + 'HARI_WIP_E3', t, p) / HK[t]
        selesai = bprod + wip[p] - w; wip[p] = w
        hu = nz(salj[p] + selesai, q3[('stok0', p)] + q3[('vp', p)])
        hpp = vj3[t][p] * hu; af = q3[('hapus', p)] * hu
        salj[p] = salj[p] + selesai - hpp - af; hpp3 += hpp; afk3 += af
        put('L2.E3.BIAYA_PROD', 'p=' + p, t, bprod); put('L2.E3.HPP_UNIT', 'p=' + p, t, hu); put('L2.E3.SALDO_JADI', 'p=' + p, t, salj[p])
        put('L2.E3.SALDO_WIP', 'p=' + p, t, w); put('L2.E3.OVH_PRODUK', 'p=' + p, t, ovh3[p]); put('L2.E3.UPAH_PRODUK', 'p=' + p, t, upah)
        put('L2.E3.AFKIR', 'p=' + p, t, af); put('L2.E3.HPP', 'p=' + p, t, hpp)
        for c in C3:
            if (p, c) == (BIBIT, KEBUN_C): harga = hpp_bibit_lalu; dp = rp = 0.0
            elif (p, c) == (CHIP, PULP_C): harga = v(L + 'HARGA_CHIP', t); dp = v(L + 'POTONGAN_MUTU_CHIP', t); rp = v(L + 'RETUR_CHIP', t)
            else: harga = dp = rp = 0.0
            kotor = volj3[t][(p, c)] * harga; dis = kotor * dp; ret = (kotor - dis) * rp
            net = kotor - dis - ret; pdpt3[c] += net
            if c == KEBUN_C: int3 += net
            put('L2.E3.PDPT_NETO', f'p={p}|c={c}', t, net)
        if p == BIBIT: hpp_bibit_baru = hu
    for c in C3: put('L2.E3.IF_PDPT_NETO', 'c=' + c, t, pdpt3[c])
    put('L2.E3.IF_PDPT_INTERNAL', '', t, int3)
    put('L3.PRD59.CEK_TRANSFER_RP_BIBIT', '', t, int3 - sum(bmasuk.values()))
    put('L2.E3.IF_HPP', '', t, hpp3 + idle3 + afk3 + hppik + depl + roy)
    put('L2.E3.IF_BEBAN_JUAL_ENGINE', '', t, bjik); put('L2.E3.IF_BELI', '', t, beli); put('L2.E3.IF_PDPT_SAMPINGAN', '', t, pdik)
    put('L2.E3.IF_SALDO_PERSEDIAAN', '', t, sum(sal3.values()) + sum(wip.values()) + sum(salj.values()) + sum(salik.values()))
    put('L2.E3.IF_LIAB_OPS_LAIN', '', t, roy * v(L + 'HARI_BAYAR_PUNGUTAN', t) / HK[t])
    put('L2.E3.IF_ASET_TETAP_LAIN', '', t, aset_lain); put('L2.E3.IF_CAPEX_LAIN', '', t, capex); put('L2.E3.IF_PENY_LAIN', '', t, depl)
    put('L2.IF.PDPT_INTERNAL', '', t, int3 + internal)
    hpp_bibit_lalu = hpp_bibit_baru

n = 0; beda = 0
for (i, idx, t), x in sorted(R.items()):
    m = mv(i, idx, t)
    if m == '' or m is None: print('TIDAK ADA', i, idx, PER[t]); continue
    n += 1
    if abs(x - m) > 1e-6 * max(1.0, abs(m)):
        beda += 1; print('BEDA', i, idx, PER[t], 'tangan', x, 'mesin', m)
print('dibanding', n, 'beda', beda)
