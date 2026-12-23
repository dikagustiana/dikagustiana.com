"""Hitung tangan E4 dan E3 PRD-08 dari masukan/ menurut kalimat KEBIJAKAN (bukan rumus registry), lalu dibandingkan
dengan keluaran mesin lama /tmp/p08 (dibuat 20 Des 01:33, sesudah registry dibangun ulang). Angka lapis umum yang menjadi
masukan engine (biaya SDM per kelompok, penyusutan PABRIK, indeks) diambil dari keluaran mesin supaya pemeriksaan
terpusat pada engine dan aliran antar-engine. Mesin tidak dijalankan."""
import csv, math, sys
from collections import defaultdict
D = '/home/claude/backtest/PRD-08/masukan/'
P = ['2027-01', '2027-02', '2027-03']
HK = {'2027-01': 31, '2027-02': 28, '2027-03': 31}

isi = defaultdict(dict)
for r in csv.DictReader(open(D + 'isian.csv', encoding='utf-8')):
    isi[(r['id'], r['indeks'])][r['periode']] = r['nilai']
def v(i, ix='', t=None, teks=False):
    d = isi.get((i, ix))
    if not d: return '' if teks else 0.0
    x = d.get(t, d.get('*', ''))
    if teks: return x
    return float(x) if x != '' else 0.0
sa = {}
for r in csv.DictReader(open(D + 'saldo_awal.csv', encoding='utf-8')):
    sa[(r['id'], r['indeks'])] = float(r['nilai'])
def s0(i, ix=''): return sa.get((i, ix), 0.0)
mes = {}
for r in csv.DictReader(open('/tmp/p08/hasil.csv', encoding='utf-8')):
    try: mes[(r['id'], r['indeks'], r['periode'])] = float(r['nilai'])
    except ValueError: pass
def m(i, ix, t): return mes.get((i, ix, t), 0.0)

H = ['kohort kolam udang intensif', 'kohort kolam udang tradisional', 'kohort kolam ikan']
S4 = ['kolam udang intensif', 'kolam udang tradisional', 'kolam ikan']
M4 = ['pakan pelet', 'kapur dan probiotik persiapan', 'obat dan kimia tambak']
P4 = ['udang panen segar', 'ikan panen segar']
C4 = ['pabrik pengolahan sendiri', 'pasar segar dan pengepul']
PE = ['udang beku headless ukuran besar', 'udang beku headless ukuran kecil', 'udang beku kupas', 'fillet ikan beku']
CE = ['pembeli ekspor', 'distributor dalam negeri']
SE = ['cuci dan potong kepala atau kupas', 'sortir ukuran', 'pembekuan', 'glazing dan kemas']
ME = ['udang segar tambak sendiri', 'udang segar pemasok', 'ikan segar tambak sendiri', 'ikan segar pemasok', 'karton dan kemasan', 'air dan es glazing']
BE = ['kepala dan kulit udang', 'tulang dan kepala ikan']
JE = ['listrik jaringan', 'bahan bakar genset']

hasil = {}  # (id, indeks, t) -> nilai hitung tangan
def simpan(i, ix, t, x): hasil[(i, ix, t)] = x

# ---------- E4 ----------
pop = {h: s0('L2.E4.POP', 'h=' + h) for h in H}
umur = {h: s0('L2.E4.UMUR', 'h=' + h) for h in H}
bobot = {h: s0('L2.E4.BOBOT', 'h=' + h) for h in H}
bio = {h: s0('L2.E4.BIO_BIAYA', 'h=' + h) for h in H}
stok4 = {x: s0('L2.E4.STOK_UNIT', 'm=' + x) for x in M4}
sal4 = {x: s0('L2.E4.SALDO_BAHAN', 'm=' + x) for x in M4}
stokp = {p: s0('L2.E4.STOK_KG', 'p=' + p) for p in P4}
salp = {p: s0('L2.E4.SALDO_HASIL', 'p=' + p) for p in P4}

def e4_kuantitas(t, pop0):
    hk = HK[t]; R = {}
    for h in H:
        hh = 'h=' + h
        luas = v('L3.PRD08.LUAS_KOLAM', hh, t); kep = v('L3.PRD08.KEPADATAN', hh, t)
        masuk = luas * kep
        mt = v('L3.PRD08.BENUR_DITOLAK_PCT', hh, t); mo = v('L3.PRD08.MORT_BULANAN', hh, t); cu = v('L3.PRD08.CULL_PANEN_DINI', hh, t)
        tersedia = pop0[h] + masuk * (1 - mt)
        mati = masuk * mt + tersedia * mo; cull = tersedia * cu
        panen = tersedia * (1 - mo - cu) * v('L3.PRD08.PORSI_PANEN_KOLAM', hh, t)
        popa = pop0[h] + masuk - mati - cull - panen
        pb = v('L2.E4.PORSI_BULAN', hh, t)
        eh = (pop0[h] + (masuk - mati - cull - panen) * pb) * hk
        R[h] = dict(luas=luas, kep=kep, masuk=masuk, mati=mati, cull=cull, panen=panen, pop=popa, eh=eh, pb=pb)
    return R

def pakai4(t, R):
    pk = defaultdict(float); pkh = {}
    for h in H:
        hh = 'h=' + h; q = R[h]
        adg = v('L3.PRD08.ADG_G', hh, t) / 1000
        kons = {'pakan pelet': v('L3.PRD08.FCR_RENCANA', hh, t) * adg, 'obat dan kimia tambak': v('L3.PRD08.OBAT_EKOR_HARI', hh, t), 'kapur dan probiotik persiapan': 0}
        dos = {'kapur dan probiotik persiapan': (v('L3.PRD08.PERSIAPAN_M2', hh + '|m=kapur dan probiotik persiapan', t) / q['kep']) if q['kep'] else 0}
        for x in M4:
            std = q['eh'] * kons.get(x, 0) + q['masuk'] * dos.get(x, 0)
            pkh[(h, x)] = std * (1 + v('L2.E4.SELISIH_PAKAI', 'm=' + x, t))
            pk[x] += pkh[(h, x)]
    return pk, pkh

# kuantitas semua bulan dulu (stok target memakai bulan berikut)
Q = {}; p0 = dict(pop)
for t in P:
    Q[t] = e4_kuantitas(t, p0); p0 = {h: Q[t][h]['pop'] for h in H}
PK = {t: pakai4(t, Q[t]) for t in P}
harga4 = lambda t: {'pakan pelet': v('L3.PRD08.HARGA_PAKAN', '', t), 'kapur dan probiotik persiapan': v('L3.PRD08.HARGA_KAPUR', '', t), 'obat dan kimia tambak': v('L3.PRD08.HARGA_OBAT', '', t)}

hpp_kg4 = {}
for i, t in enumerate(P):
    hk = HK[t]; R = Q[t]; pk, pkh = PK[t]; nxt = P[min(i + 1, 2)]
    idx = m('L1.1.IDX_INFL', '', t); idu = m('L1.1.IDX_UPAH', '', t); hker = m('L1.1.HARI_KERJA', '', t)
    hr = {}; beli = {}
    for x in M4:
        tgt = PK[nxt][0][x] * v('L3.PRD08.DIO_BAHAN_TAMBAK', 'm=' + x, t) / hk
        bu = max(0, pk[x] + tgt - stok4[x]); br = bu * harga4(t)[x]
        hr[x] = (sal4[x] + br) / (stok4[x] + bu) if (stok4[x] + bu) else 0
        beli[x] = br
        stok4[x] += bu - pk[x]; sal4[x] += br - pk[x] * hr[x]
        simpan('L2.E4.BELI_RP', 'm=' + x, t, br); simpan('L2.E4.SALDO_BAHAN', 'm=' + x, t, sal4[x])
    # bobot, umur
    for h in H:
        hh = 'h=' + h; q = R[h]; adg = v('L3.PRD08.ADG_G', hh, t) / 1000
        if q['masuk'] == 0:
            umur[h] += hk; bobot[h] += adg * hk
        else:
            umur[h] = v('L3.PRD08.UMUR_PL', hh, t) + hk * q['pb']; bobot[h] = v('L3.PRD08.ABW_BENUR_G', hh, t) / 1000 + adg * hk * q['pb']
        q['bobot'] = bobot[h]; q['panen_kg'] = q['panen'] * bobot[h]
        q['jo'] = q['eh'] * v('L3.PRD08.JAM_ORANG_KOLAM', hh, t)
        simpan('L2.E4.EKOR_HARI', hh, t, q['eh']); simpan('L2.E4.PANEN_KG', hh, t, q['panen_kg']); simpan('L2.E4.POP', hh, t, q['pop'])
    # kapasitas
    kap = {}; ehs = defaultdict(float); jos = defaultdict(float)
    for s in S4:
        ss = 's=' + s
        kap[s] = v('L3.PRD08.JML_KOLAM', ss, t) * v('L3.PRD08.KAP_EKOR_KOLAM', ss, t) * (hk - v('L3.PRD08.KOSONG_KOLAM', ss, t))
    for h in H:
        s = v('L3.PRD08.KOLAM_KOHORT', 'h=' + h, t, teks=True); ehs[s] += R[h]['eh']; jos[s] += R[h]['jo']
    util = sum(ehs.values()) / sum(kap.values())
    jk = {s: max(0, jos[s] - v('L3.PRD08.JML_KOLAM', 's=' + s, t) * v('L3.PRD08.ORANG_PER_KOLAM', 's=' + s, t) * v('L2.E4.JAM_ORANG_HARI', 's=' + s, t) * hker) for s in S4}
    for s_ in S4: simpan('L2.E4.JAM_KURANG', 's=' + s_, t, jk[s_])
    for h in H: simpan('L3.PRD08.TEBAR', 'h=' + h, t, R[h]['masuk'])
    upahv4 = sum(jk.values()) * v('L1.9.TARIF_JAM_HARIAN', '', t) * idu
    simpan('L2.E4.UTIL_RATA', '', t, util); simpan('L2.E4.UPAH_VARIABEL', '', t, upahv4)
    # pool
    pb4 = v('L3.PRD08.PORSI_BERSAMA_E4', '', t)
    lis_dasar = v('L3.PRD08.UNIT_AERATOR', '', t) * v('L3.PRD08.DAYA_AERATOR', '', t) * v('L3.PRD08.JAM_AERATOR', '', t) * v('L3.PRD08.TARIF_LISTRIK_TAMBAK', '', t)
    seh = sum(R[h]['eh'] for h in H)
    pools = [  # nama, nilai, basis
        ('SDM tidak langsung', m('L1.9.BIAYA_SDM', 'k=TIDAK_LANGSUNG', t) * pb4, 'jo'),
        ('staf tambak', m('L1.9.BIAYA_SDM', 'k=STAF_PABRIK', t) * pb4, 'jo'),
        ('penyusutan tambak', (m('L1.11.PENY_TUJUAN', 'u=PABRIK', t) + m('L1.12.PENY_ROU_TUJUAN', 'u=PABRIK', t)) * pb4, 'luas'),
        ('listrik dan aerasi', lis_dasar * idx, 'eh'),
        ('pemeliharaan kolam', v('L2.E4.POOL_PEML_KDG_DASAR', '', t) * idx, 'luas'),
        ('sanitasi dan biosekuriti', v('L2.E4.POOL_SANITASI_DASAR', '', t) * idx, 'eh'),
        ('rumah tangga tambak', v('L2.E4.POOL_RT_FARM_DASAR', '', t) * idx, 'jo'),
        ('laboratorium kualitas air', v('L2.E4.POOL_LAB_KESEHATAN_DASAR', '', t) * idx, 'kg'),
        ('asuransi tambak', v('L2.E4.POOL_ASURANSI_TERNAK_DASAR', '', t) * idx, 'eh')]
    gerak = (v('L2.E4.POOL_LISTRIK_TARIF', '', t) + v('L2.E4.POOL_SANITASI_TARIF', '', t)) * seh * idx
    fs = min(1, util / v('L2.E4.KAP_NORMAL', '', t))
    idle = 0; ovh = defaultdict(float)
    for g, nil, bs in pools:
        var = nil * v('L2.E4.POOL_VAR_PCT', 'g=' + g, t); tet = nil - var; idle += tet * (1 - fs)
        bas = {h: {'jo': R[h]['jo'], 'eh': R[h]['eh'], 'luas': R[h]['luas'], 'kg': R[h]['panen_kg']}[bs] for h in H}
        tot = sum(bas.values())
        if tot == 0: idle += var + tet * fs
        else:
            for h in H: ovh[h] += (var + tet * fs) * bas[h] / tot
    for h in H: ovh[h] += gerak * R[h]['eh'] / seh
    simpan('L2.E4.IDLE', '', t, idle); simpan('L2.E4.FAKTOR_SERAP', '', t, fs)
    for h in H: simpan('L2.E4.OVH_H', 'h=' + h, t, ovh[h])
    sjo = sum(R[h]['jo'] for h in H); kemat = 0
    bmp = defaultdict(float); prodkg = defaultdict(float)
    for h in H:
        hh = 'h=' + h; q = R[h]
        upah = m('L1.9.BIAYA_SDM', 'k=LANGSUNG', t) * pb4 * q['jo'] / sjo
        bb = sum(pkh[(h, x)] * hr[x] for x in M4)
        biaya = bb + upah + ovh[h]
        belim = q['masuk'] * v('L3.PRD08.HARGA_BENUR', hh, t)
        kapital = biaya * v('L3.PRD08.PORSI_KAPITAL_KOLAM', hh, t)
        sumber = bio[h] + belim + kapital
        dnm = pop[h] + q['masuk']; be = sumber / dnm if dnm else 0
        km = (q['mati'] + q['cull']) * be; pr = q['panen'] * be
        bio[h] = sumber - km - pr; kemat += km
        simpan('L2.E4.UPAH_H', hh, t, upah); simpan('L2.E4.BIO_BIAYA', hh, t, bio[h]); simpan('L2.E4.KEMATIAN_RP', hh, t, km); simpan('L2.E4.PANEN_RP', hh, t, pr)
        simpan('L2.E4.BELI_MASUK', hh, t, belim)
        for p in P4:
            bp = v('L3.PRD08.BAURAN_PANEN_PRODUK', hh + '|p=' + p, t)
            prodkg[p] += q['panen_kg'] * bp * (1 - v('L2.E4.SUSUT_PROSES', 'p=' + p, t)); bmp[p] += pr * bp
        q['pdpt_afkir'] = q['cull'] * q['bobot'] * v('L2.E4.PORSI_AFKIR_JUAL', hh, t) * v('L2.E4.HARGA_AFKIR', hh, t)
    pop = {h: R[h]['pop'] for h in H}
    pdpt4 = defaultdict(float); internal = 0; vol4 = defaultdict(float); hpp4 = 0; susut4 = 0
    for p in P4:
        pp = 'p=' + p
        tgt = prodkg[p] * v('L3.PRD08.DIO_HASIL_SEGAR', pp, t) / hk
        sk = stokp[p] * v('L3.PRD08.SUSUT_HASIL_SEGAR', pp, t)
        jual = max(0, stokp[p] + prodkg[p] - tgt - sk)
        hk_ = (salp[p] + bmp[p]) / (stokp[p] + prodkg[p]) if (stokp[p] + prodkg[p]) else 0
        hpp4 += jual * hk_; susut4 += sk * hk_
        stokp[p] += prodkg[p] - jual - sk; salp[p] += bmp[p] - jual * hk_ - sk * hk_
        hpp_kg4[(p, t)] = hk_
        simpan('L3.PRD08.HARGA_TRANSFER_' + ('UDANG' if p.startswith('udang') else 'IKAN'), '', t, hk_)
        simpan('L2.E4.PROD_KG_P', pp, t, prodkg[p]); simpan('L2.E4.JUAL_P', pp, t, jual); simpan('L2.E4.HPP_KG', pp, t, hk_); simpan('L2.E4.SALDO_HASIL', pp, t, salp[p]); simpan('L2.E4.HPP', pp, t, jual * hk_)
        for c in C4:
            vj = jual * v('L3.PRD08.PORSI_KANAL_PANEN', pp + '|c=' + c, t)
            hrg = hk_ if c == 'pabrik pengolahan sendiri' else v('L3.PRD08.HARGA_PASAR_SEGAR', pp, t)
            kot = vj * hrg; neto = kot * (1 - v('L2.E4.DISKON_PCT', pp + '|c=' + c, t))
            pdpt4[c] += neto; vol4[c] += vj
            if c == 'pabrik pengolahan sendiri': internal += neto
            simpan('L2.E4.PDPT_NETO', pp + '|c=' + c, t, neto)
            simpan('L2.E4.VOL_JUAL_BP', pp + '|c=' + c, t, vj)
    simpan('L2.E4.IF_PDPT_INTERNAL', '', t, internal)
    simpan('L2.E4.IF_HPP', '', t, hpp4 + idle + kemat + susut4)
    simpan('L2.E4.IF_PDPT_SAMPINGAN', '', t, sum(R[h]['pdpt_afkir'] for h in H))
    simpan('L2.E4.IF_BELI', '', t, sum(beli.values()) + sum(hasil[('L2.E4.BELI_MASUK', 'h=' + h, t)] for h in H))
    simpan('L2.E4.IF_OVH_TUNAI', '', t, sum(x[1] for x in pools[3:]) + gerak)

# ---------- E3 ----------
def e3_rantai(t, vp):
    """kg masuk per tahap dan input produksi"""
    inp = {}; inp1 = {}
    for p in PE:
        r = [v('L3.PRD08.REND_TAHAP', 'p=' + p + '|s=' + s, t) or 1.0 for s in SE]
        for k, s in enumerate(SE):
            inp[(p, s)] = vp[p] / math.prod(r[k:])
        inp1[p] = inp[(p, SE[0])]
    return inp, inp1
volj = {t: {p: sum(v('L3.PRD08.VOL_JUAL_BEKU', 'p=' + p + '|c=' + c, t) for c in CE) for p in PE} for t in P}
stj = {p: s0('L2.E3.STOK_JADI_UNIT', 'p=' + p) for p in PE}; slj = {p: s0('L2.E3.SALDO_JADI', 'p=' + p) for p in PE}
wip = {p: s0('L2.E3.SALDO_WIP', 'p=' + p) for p in PE}
st3 = {x: s0('L2.E3.STOK_UNIT', 'm=' + x) for x in ME}; sl3 = {x: s0('L2.E3.SALDO_BAHAN', 'm=' + x) for x in ME}
sti = {b: s0('L2.E3.STOK_IKUTAN_UNIT', 'b=' + b) for b in BE}; sli = {b: s0('L2.E3.SALDO_IKUTAN', 'b=' + b) for b in BE}
# produksi semua bulan dulu
VP = {}; s_ = dict(stj)
for i, t in enumerate(P):
    nxt = P[min(i + 1, 2)]; VP[t] = {}
    for p in PE:
        tgt = volj[nxt][p] * v('L3.PRD08.DIO_JADI_L3', 'p=' + p, t) / HK[t]
        hap = s_[p] * v('L3.PRD08.SUSUT_COLD', 'p=' + p, t)
        VP[t][p] = max(0, volj[t][p] + tgt + hap - s_[p]); s_[p] += VP[t][p] - volj[t][p] - hap
RT = {t: e3_rantai(t, VP[t]) for t in P}
def pakai3(t):
    inp, inp1 = RT[t]; pk = defaultdict(float); pkp = {}
    for p in PE:
        g = v('L3.PRD08.GLAZING_PCT', 'p=' + p, t)
        kel = {'karton dan kemasan': v('L3.PRD08.KARTON_PER_KG', 'p=' + p, t), 'air dan es glazing': g / (1 - g) if (1 - g) else 0}
        for x in ME:
            std = inp1[p] * v('L3.PRD08.PORSI_BAHAN_MASUK', 'p=' + p + '|m=' + x, t) + VP[t][p] * kel.get(x, 0)
            pkp[(p, x)] = std * (1 + v('L2.E3.SELISIH_PAKAI', 'm=' + x, t)); pk[x] += pkp[(p, x)]
    return pk, pkp
PK3 = {t: pakai3(t) for t in P}
VIK = {}
for t in P:
    inp, _ = RT[t]
    VIK[t] = {b: sum(inp[(p, SE[0])] * v('L3.PRD08.KOEF_IKUTAN_TAHAP', 'p=' + p + '|b=' + b + '|s=' + SE[0], t) for p in PE) for b in BE}

for i, t in enumerate(P):
    hk = HK[t]; nxt = P[min(i + 1, 2)]; inp, inp1 = RT[t]; pk, pkp = PK3[t]
    idx = m('L1.1.IDX_INFL', '', t); idu = m('L1.1.IDX_UPAH', '', t); hker = m('L1.1.HARI_KERJA', '', t)
    pb3 = v('L3.PRD08.PORSI_BERSAMA_E3', '', t)
    # harga bahan
    hb = {'udang segar pemasok': v('L3.PRD08.HARGA_PEMASOK_UDANG', '', t) / (1 - v('L3.PRD08.REJECT_PEMASOK_PCT', 'm=udang segar pemasok', t)),
          'ikan segar pemasok': v('L3.PRD08.HARGA_PEMASOK_IKAN', '', t) / (1 - v('L3.PRD08.REJECT_PEMASOK_PCT', 'm=ikan segar pemasok', t)),
          'karton dan kemasan': v('L3.PRD08.HARGA_KARTON', '', t), 'air dan es glazing': v('L3.PRD08.HARGA_ES', '', t),
          'udang segar tambak sendiri': hpp_kg4[('udang panen segar', t)], 'ikan segar tambak sendiri': hpp_kg4[('ikan panen segar', t)]}
    hr = {}; beli3 = {}
    for x in ME:
        tgt = PK3[nxt][0][x] * v('L3.PRD08.DIO_BAHAN_PABRIK', 'm=' + x, t) / hk
        bu = max(0, pk[x] + tgt - st3[x]); br = bu * hb[x]
        hr[x] = (sl3[x] + br) / (st3[x] + bu) if (st3[x] + bu) else 0
        st3[x] += bu - pk[x]; sl3[x] += br - pk[x] * hr[x]; beli3[x] = br
        simpan('L2.E3.BELI_RP', 'm=' + x, t, br); simpan('L2.E3.SALDO_BAHAN', 'm=' + x, t, sl3[x]); simpan('L2.E3.BELI_UNIT', 'm=' + x, t, bu)
    # jam
    jm = defaultdict(float); jo = defaultdict(float); jmp = defaultdict(float); jop = defaultdict(float)
    for p in PE:
        for s in SE:
            a = inp[(p, s)] * v('L3.PRD08.JAM_MESIN_KG', 'p=' + p + '|s=' + s, t); b = inp[(p, s)] * v('L3.PRD08.JAM_ORANG_KG', 'p=' + p + '|s=' + s, t)
            jm[s] += a; jmp[p] += a; jo[s] += b; jop[p] += b
    util = {}; biaya_shift = 0
    for s in SE:
        ss = 's=' + s
        jps = hker * v('L3.PRD08.JAM_SHIFT_TAHAP', ss, t) * v('L3.PRD08.LINI_TAHAP', ss, t) * (1 - v('L3.PRD08.HENTI_TAHAP', ss, t))
        jt = jps * v('L3.PRD08.SHIFT_TAHAP', ss, t)
        util[s] = jm[s] / jt if jt else 0
        cad = v('L2.E3.SHIFT_CADANGAN', ss, t)
        sa_ = min(cad, math.ceil(max(0, jm[s] - jt) / jps)) if (cad and jps) else 0
        biaya_shift += sa_ * v('L2.E3.BIAYA_SHIFT_DASAR', ss, t) * idu
        simpan('L2.E3.BIAYA_SHIFT', ss, t, sa_ * v('L2.E3.BIAYA_SHIFT_DASAR', ss, t) * idu)
    up = max(util.values()); fs = min(1, up / v('L2.E3.KAP_NORMAL', '', t))
    upv = 0
    for s in SE:
        bs = v('L3.PRD08.BASIS_UPAH_TAHAP', 's=' + s, t, teks=True)
        if bs == 'JAM': upv += jo[s] * v('L1.9.TARIF_JAM_HARIAN', '', t)
        if bs == 'BORONG': upv += sum(inp[(p, s)] * (v('L3.PRD08.REND_TAHAP', 'p=' + p + '|s=' + s, t) or 1) for p in PE) * v('L3.PRD08.TARIF_BORONG_TAHAP', 's=' + s, t)
    upv *= idu
    simpan('L2.E3.UTIL_PENENTU', '', t, up); simpan('L2.E3.FAKTOR_SERAP', '', t, fs); simpan('L2.E3.UPAH_VARIABEL', '', t, upv)
    simpan('L2.E3.IF_UPAH_VARIABEL', '', t, upv + biaya_shift)
    # pool
    sjm = sum(jmp.values())
    pools = [('SDM tidak langsung', m('L1.9.BIAYA_SDM', 'k=TIDAK_LANGSUNG', t) * pb3, 'jo'),
             ('staf pabrik', m('L1.9.BIAYA_SDM', 'k=STAF_PABRIK', t) * pb3, 'jo'),
             ('penyusutan pabrik', (m('L1.11.PENY_TUJUAN', 'u=PABRIK', t) + m('L1.12.PENY_ROU_TUJUAN', 'u=PABRIK', t)) * pb3, 'jm'),
             ('listrik pabrik', v('L2.E3.POOL_LISTRIK_DASAR', '', t) * idx, 'jm'),
             ('air dan utilitas', v('L2.E3.POOL_AIR_DASAR', '', t) * idx, 'jm'),
             ('pemeliharaan mesin', v('L2.E3.POOL_PEML_MESIN_DASAR', '', t) * idx, 'jm'),
             ('pemeliharaan bangunan', v('L2.E3.POOL_PEML_BANG_DASAR', '', t) * idx, 'luas'),
             ('rumah tangga pabrik', v('L2.E3.POOL_RT_PABRIK_DASAR', '', t) * idx, 'jo'),
             ('mutu dan sanitasi', v('L2.E3.POOL_MUTU_DASAR', '', t) * idx, 'vol'),
             ('asuransi pabrik', v('L2.E3.POOL_ASURANSI_PABRIK_DASAR', '', t) * idx, 'jm')]
    gerak = (v('L2.E3.POOL_LISTRIK_TARIF', '', t) + v('L2.E3.POOL_AIR_TARIF', '', t) + v('L2.E3.POOL_PEML_MESIN_TARIF', '', t)) * sjm * idx
    idle = 0; ovh = defaultdict(float)
    for g, nil, bs in pools:
        var = nil * v('L2.E3.POOL_VAR_PCT', 'g=' + g, t); tet = nil - var; idle += tet * (1 - fs)
        bas = {p: {'jo': jop[p], 'jm': jmp[p], 'luas': v('L2.E3.LUAS_PRODUK', 'p=' + p, t), 'vol': VP[t][p]}[bs] for p in PE}
        tot = sum(bas.values())
        for p in PE: ovh[p] += (var + tet * fs) * bas[p] / tot
    for p in PE: ovh[p] += gerak * jmp[p] / sjm
    simpan('L2.E3.IDLE', '', t, idle)
    # ikutan
    nrv = {b: v('L3.PRD08.HARGA_IKUTAN_L3', 'b=' + b, t) * (1 - v('L3.PRD08.BIAYA_JUAL_IKUTAN', 'b=' + b, t)) for b in BE}
    pdik = 0; hppik = 0; bjik = 0
    for b in BE:
        tgt = VIK[nxt][b] * v('L3.PRD08.DIO_IKUTAN_L3', 'b=' + b, t) / hk
        jl = max(0, sti[b] + VIK[t][b] - tgt)
        rata = (sli[b] + VIK[t][b] * nrv[b]) / (sti[b] + VIK[t][b])
        pd = jl * v('L3.PRD08.HARGA_IKUTAN_L3', 'b=' + b, t); pdik += pd; bjik += pd * v('L3.PRD08.BIAYA_JUAL_IKUTAN', 'b=' + b, t)
        hppik += jl * rata; sli[b] += VIK[t][b] * nrv[b] - jl * rata; sti[b] += VIK[t][b] - jl
    sjo = sum(jop.values()); hpp3 = 0; afk = 0
    for p in PE:
        energi = sum(inp[(p, s)] * v('L3.PRD08.ENERGI_KG', 'p=' + p + '|s=' + s + '|j=' + j, t) * v('L3.PRD08.HARGA_ENERGI_L3', 'j=' + j, t) for s in SE for j in JE) * idx
        upah = m('L1.9.BIAYA_SDM', 'k=LANGSUNG', t) * pb3 * jop[p] / sjo
        kred = sum(inp[(p, SE[0])] * v('L3.PRD08.KOEF_IKUTAN_TAHAP', 'p=' + p + '|b=' + b + '|s=' + SE[0], t) * nrv[b] for b in BE)
        bp = sum(pkp[(p, x)] * hr[x] for x in ME) + upah + energi + ovh[p] - kred
        w1 = bp * v('L3.PRD08.HARI_BDP', 'p=' + p, t) / hk; sel = bp + wip[p] - w1; wip[p] = w1
        hap = stj[p] * v('L3.PRD08.SUSUT_COLD', 'p=' + p, t)
        hu = (slj[p] + sel) / (stj[p] + VP[t][p])
        hpp3 += volj[t][p] * hu; afk += hap * hu
        slj[p] += sel - volj[t][p] * hu - hap * hu; stj[p] += VP[t][p] - volj[t][p] - hap
        simpan('L2.E3.BIAYA_PROD', 'p=' + p, t, bp); simpan('L2.E3.HPP_UNIT', 'p=' + p, t, hu); simpan('L2.E3.OVH_PRODUK', 'p=' + p, t, ovh[p])
        simpan('L2.E3.UPAH_PRODUK', 'p=' + p, t, upah); simpan('L2.E3.ENERGI', 'p=' + p, t, energi); simpan('L2.E3.KREDIT_IKUTAN', 'p=' + p, t, kred)
        simpan('L2.E3.INPUT_UNIT', 'p=' + p, t, inp1[p]); simpan('L2.E3.VOL_PROD', 'p=' + p, t, VP[t][p])
    simpan('L2.E3.IF_HPP', '', t, hpp3 + idle + afk + hppik)
    simpan('L2.E3.IF_PDPT_SAMPINGAN', '', t, pdik); simpan('L2.E3.IF_BEBAN_JUAL_ENGINE', '', t, bjik)
    simpan('L2.E3.IF_BELI', '', t, sum(beli3.values()))
    tot_e3 = 0
    for p in PE:
        for c in CE:
            pc = 'p=' + p + '|c=' + c
            kot = v('L3.PRD08.VOL_JUAL_BEKU', pc, t) * v('L3.PRD08.HARGA_JUAL_BEKU', pc, t)
            dis = kot * v('L3.PRD08.POTONGAN_MUTU', pc, t); kl = kot * v('L2.E3.KLAIM_PCT', pc, t); rt = (kot - dis) * v('L2.E3.RETUR_PCT', pc, t)
            tot_e3 += kot - dis - kl - rt
            simpan('L2.E3.PDPT_NETO', pc, t, kot - dis - kl - rt)
    # lapis umum: pendapatan dan beban pokok
    pend = tot_e3 + sum(hasil[('L2.E4.PDPT_NETO', 'p=' + p + '|c=' + c, t)] for p in P4 for c in C4) + pdik + hasil[('L2.E4.IF_PDPT_SAMPINGAN', '', t)] - hasil[('L2.E4.IF_PDPT_INTERNAL', '', t)]
    simpan('L1.15.PENDAPATAN', '', t, pend)
    simpan('L1.15.HPP', '', t, hasil[('L2.E3.IF_HPP', '', t)] + hasil[('L2.E4.IF_HPP', '', t)] - hasil[('L2.E4.IF_PDPT_INTERNAL', '', t)])
    simpan('L1.9.UPAH_HARIAN', 'k=LANGSUNG', t, upv + biaya_shift + hasil[('L2.E4.UPAH_VARIABEL', '', t)])

# ---------- banding ----------
buruk = 0
for (i, ix, t), x in sorted(hasil.items()):
    y = mes.get((i, ix, t))
    if y is None: print('TIDAK ADA DI MESIN', i, ix, t); buruk += 1; continue
    if abs(x - y) > 1e-6 * max(1, abs(y)):
        buruk += 1; print('BEDA', i, ix, t, round(x, 4), round(y, 4))
print('dibandingkan', len(hasil), 'sel; beda', buruk)
