"""Hitung tangan E3 dan E10 OPS-78 dari masukan/ menurut kalimat KEBIJAKAN (bukan dari rumus), lalu dibandingkan dengan
keluaran mesin lama /tmp/o78 (h.py). Angka lapis umum yang menjadi masukan engine (biaya SDM, penyusutan per tujuan, indeks)
diambil dari keluaran mesin supaya pemeriksaan terpusat pada engine. Mesin tidak dijalankan."""
import csv, sys, math
sys.path.insert(0, '/home/claude/backtest/OPS-78/tertutup')
from h import H
M = '/home/claude/backtest/OPS-78/masukan/'
P = ['2027-01', '2027-02', '2027-03']
HK = [31, 28, 31]
I = {}
for r in csv.DictReader(open(M + 'isian.csv', encoding='utf-8')):
    I.setdefault((r['id'], r['indeks']), {})[r['periode']] = r['nilai']
S = {(r['id'], r['indeks']): float(r['nilai']) for r in csv.DictReader(open(M + 'saldo_awal.csv', encoding='utf-8'))}
def v(i, idx='', t=0, teks=False):
    d = I.get((i, idx))
    if not d: return '' if teks else 0.0
    x = d.get(P[t], d.get('*', ''))
    if teks: return x
    return float(x) if x != '' else 0.0
def kosong(i, idx='', t=0): return v(i, idx, t, True) == ''
def s0(i, idx=''): return S.get((i, idx), 0.0)
IDX = H('L1.1.IDX_INFL'); IDU = H('L1.1.IDX_UPAH'); HKJ = H('L1.1.HARI_KERJA'); KURS = 16200
SDM = {k: H('L1.9.BIAYA_SDM', 'k=' + k) for k in ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK']}
PENY_PABRIK = [a + b for a, b in zip(H('L1.11.PENY_TUJUAN', 'u=PABRIK'), H('L1.12.PENY_ROU_TUJUAN', 'u=PABRIK'))]
L3 = 'L3.OPS78.'
PR = ['gas bumi olahan', 'air bersih olahan', 'jasa transmisi gas per volume', 'jasa transmisi gas kapasitas dipesan', 'jasa sewa tangki', 'jasa lewat terminal']
KN = ['ritel gas', 'ritel air', 'distribusi ritel sendiri', 'pengguna transmisi pihak ketiga', 'penyewa terminal pihak ketiga']
ST = ['penerimaan', 'pengolahan', 'transmisi', 'terminal']
BH = ['gas dari pemasok', 'air baku', 'bahan kimia olah', 'material pipa dan meter']
EN = ['listrik instalasi', 'bahan bakar kompresor']
PE3 = 0.55; PE10 = 0.45
def ps(p, s): return f'p={p}|s={s}'
R = {}  # hasil per bulan
def put(k, t, x): R.setdefault(k, [0, 0, 0])[t] = x

# ---------- E3 ----------
stok_b = {m: s0('L2.E3.STOK_UNIT', 'm=' + m) for m in BH}; sal_b = {m: s0('L2.E3.SALDO_BAHAN', 'm=' + m) for m in BH}
wip = {p: s0('L2.E3.SALDO_WIP', 'p=' + p) for p in PR}
prov = s0('L2.E3.SALDO_PROVISI_LAIN'); aset_lain = s0('L2.E3.SALDO_ASET_LAIN')
def volj(p, c, t):  # K-10
    if c == 'distribusi ritel sendiri':
        return v(L3 + ('PASOK_RITEL_GAS' if p == PR[0] else 'PASOK_RITEL_AIR'), '', t) if p in PR[:2] else 0
    if c == 'pengguna transmisi pihak ketiga': return v(L3 + 'VOL_TRANSMISI', 'p=' + p, t) if p in PR[2:4] else 0
    if c == 'penyewa terminal pihak ketiga': return v(L3 + 'VOL_TERMINAL', 'p=' + p, t) if p in PR[4:] else 0
    return 0
def pakai_bahan(t):
    out = {m: 0.0 for m in BH}; per = {}
    for p in PR:
        vp = sum(volj(p, c, t) for c in KN)  # DIO jadi 0, stok 0
        rend = [1.0 if v('L2.E3.TIDAK_LEWAT', ps(p, s), t, True) == 'YA' else (1.0 if kosong(L3 + 'REND_PCT_E3', ps(p, s), t) else v(L3 + 'REND_PCT_E3', ps(p, s), t)) for s in ST]
        inp = vp / math.prod(rend)
        for m in BH:
            x = (inp * v(L3 + 'RESEP_MASUK_E3', f'p={p}|m={m}', t) * (1 - v(L3 + 'REWORK_PCT_E3', 'p=' + p, t)) + vp * v(L3 + 'RESEP_KELUAR_E3', f'p={p}|m={m}', t)) * (1 + v(L3 + 'SELISIH_PAKAI_E3', 'm=' + m, t))
            per[(p, m)] = x; out[m] += x
    return out, per
for t in range(3):
    vp = {p: sum(volj(p, c, t) for c in KN) for p in PR}
    inp_s = {}; out_s = {}
    for p in PR:
        lewat = [v('L2.E3.TIDAK_LEWAT', ps(p, s), t, True) != 'YA' for s in ST]
        rend = [(1.0 if kosong(L3 + 'REND_PCT_E3', ps(p, s), t) else v(L3 + 'REND_PCT_E3', ps(p, s), t)) if lewat[i] else 1.0 for i, s in enumerate(ST)]
        for i, s in enumerate(ST):
            rantai = vp[p] / math.prod(rend[i:])
            inp_s[(p, s)] = rantai if lewat[i] else 0.0
            if i == 0: put(('INPUT_UNIT', p), t, rantai)
    jm = {s: sum(inp_s[(p, s)] * v(L3 + 'JAM_MESIN_UNIT_E3', ps(p, s), t) for p in PR) for s in ST}
    jo = {s: sum(inp_s[(p, s)] * v(L3 + 'JAM_ORANG_UNIT_E3', ps(p, s), t) for p in PR) for s in ST}
    jmp = {p: sum(inp_s[(p, s)] * v(L3 + 'JAM_MESIN_UNIT_E3', ps(p, s), t) for s in ST) for p in PR}
    jop = {p: sum(inp_s[(p, s)] * v(L3 + 'JAM_ORANG_UNIT_E3', ps(p, s), t) for s in ST) for p in PR}
    jt = {s: HKJ[t] * v(L3 + 'SHIFT_E3', 's=' + s) * v(L3 + 'JAM_SHIFT_E3', 's=' + s) * v(L3 + 'LINI_E3', 's=' + s) * (1 - v(L3 + 'HENTI_PCT_E3', 's=' + s)) for s in ST}
    util = {s: jm[s] / jt[s] for s in ST}; up = max(util.values()); put('UTIL_PENENTU', t, up)
    shift = {}
    for s in ST:
        cad = v('L2.E3.SHIFT_CADANGAN', 's=' + s); jps = HKJ[t] * v(L3 + 'JAM_SHIFT_E3', 's=' + s) * v(L3 + 'LINI_E3', 's=' + s) * (1 - v(L3 + 'HENTI_PCT_E3', 's=' + s))
        shift[s] = min(cad, math.ceil(max(0, jm[s] - jt[s]) / jps)) if cad and jps else 0
    biaya_shift = sum(shift[s] * v('L2.E3.BIAYA_SHIFT_DASAR', 's=' + s) * IDU[t] for s in ST)
    upah_var = sum(jo[s] for s in ST if v(L3 + 'BASIS_UPAH_E3', 's=' + s, t, True) == 'JAM') * 28000 * IDU[t]
    put('UPAH_VARIABEL', t, upah_var)
    # bahan
    pk, per = pakai_bahan(t); pk_next, _ = pakai_bahan(min(t + 1, 2))
    harga = {m: (v(L3 + 'HARGA_LOKAL_E3', 'm=' + m, t) + v(L3 + 'HARGA_USD_E3', 'm=' + m, t) * KURS) / (1 - v(L3 + 'REFAKSI_PCT_E3', 'm=' + m, t)) for m in BH}
    beli_rp = 0; hr = {}
    for m in BH:
        tgt = pk_next[m] * v(L3 + 'DIO_BAHAN_E3', 'm=' + m) / HK[t]
        bu = max(0, pk[m] + tgt - stok_b[m]); br = bu * harga[m]; beli_rp += br
        hr[m] = (sal_b[m] + br) / (stok_b[m] + bu) if stok_b[m] + bu else 0
        sal_b[m] = sal_b[m] + br - pk[m] * hr[m]; stok_b[m] = stok_b[m] + bu - pk[m]
        put(('BELI_RP', m), t, br); put(('SALDO_BAHAN', m), t, sal_b[m]); put(('PAKAI_M', m), t, pk[m])
    put('IF_BELI_E3', t, beli_rp)
    retrib = pk['air baku'] * v(L3 + 'TARIF_RETRIBUSI'); put('RETRIBUSI', t, retrib)
    # energi
    en = {p: sum(inp_s[(p, s)] * v(L3 + 'ENERGI_UNIT_E3', f'p={p}|s={s}|j={j}') * v(L3 + 'HARGA_ENERGI_E3', 'j=' + j) for s in ST for j in EN) * IDX[t] for p in PR}
    # pool
    J = sum(jmp.values())
    gerak = {'listrik': v('L2.E3.POOL_LISTRIK_TARIF') * J * IDX[t], 'air': v('L2.E3.POOL_AIR_TARIF') * J * IDX[t], 'mesin': v('L2.E3.POOL_PEML_MESIN_TARIF') * J * IDX[t]}
    put('POOL_GERAK_TOTAL', t, sum(gerak.values()))
    G = ['upah tidak langsung instalasi', 'gaji staf instalasi', 'penyusutan instalasi dan jaringan', 'listrik instalasi', 'air instalasi', 'pemeliharaan mesin instalasi', 'pemeliharaan bangunan instalasi', 'rumah tangga instalasi', 'mutu dan laboratorium', 'asuransi instalasi']
    nil = [SDM['TIDAK_LANGSUNG'][t] * PE3, SDM['STAF_PABRIK'][t] * PE3, PENY_PABRIK[t] * PE3] + [v(L3 + x) * IDX[t] for x in ['POOL_LISTRIK_DASAR_E3', 'POOL_AIR_DASAR_E3', 'POOL_PEML_MESIN_DASAR_E3', 'POOL_PEML_BANG_DASAR_E3', 'POOL_RT_PABRIK_DASAR_E3', 'POOL_MUTU_DASAR_E3', 'POOL_ASURANSI_PABRIK_DASAR_E3']]
    basis = [jop, jop, jmp, jmp, jmp, jmp, {p: v(L3 + 'LUAS_PRODUK_E3', 'p=' + p) for p in PR}, jop, vp, jmp]
    fs = min(1, up / v(L3 + 'KAP_NORMAL_E3')); put('FAKTOR_SERAP_E3', t, fs)
    idle = 0; ovh = {p: 0.0 for p in PR}
    for gi, g in enumerate(G):
        var = nil[gi] * v(L3 + 'POOL_VAR_PCT_E3', 'g=' + g); tet = nil[gi] - var
        idle += tet - tet * fs; tot = sum(basis[gi].values())
        for p in PR: ovh[p] += (var + tet * fs) * basis[gi][p] / tot
    for p in PR: ovh[p] += (gerak['listrik'] + gerak['air'] + gerak['mesin']) * jmp[p] / J
    put('IDLE_E3', t, idle)
    pool_tunai = sum(nil[3:]) + sum(gerak.values())
    upah = {p: SDM['LANGSUNG'][t] * PE3 * jop[p] / sum(jop.values()) for p in PR}
    hpp_tot = 0; intern = 0; pdpt = {c: 0.0 for c in KN}; dpiut = {c: 0.0 for c in KN}
    for p in PR:
        bb = sum(per[(p, m)] * hr[m] for m in BH)
        bp = bb + upah[p] + en[p] + ovh[p]
        w1 = bp * v(L3 + 'HARI_WIP_E3', 'p=' + p) / HK[t]; sel = bp + wip[p] - w1; wip[p] = w1
        hu = sel / vp[p]; hpp = vp[p] * hu; hpp_tot += hpp
        put(('OVH_PRODUK', p), t, ovh[p]); put(('UPAH_PRODUK', p), t, upah[p]); put(('ENERGI', p), t, en[p]); put(('BIAYA_PROD', p), t, bp); put(('SALDO_WIP', p), t, w1); put(('HPP_UNIT', p), t, hu); put(('HPP', p), t, hpp)
        for c in KN:
            vj = volj(p, c, t)
            if not vj: continue
            hg = hu if c == 'distribusi ritel sendiri' else v(L3 + ('TARIF_TRANSMISI' if c.startswith('pengguna') else 'TARIF_TERMINAL'), 'p=' + p)
            kot = vj * hg; dk = kot * v(L3 + 'DISKON_PCT_E3', f'p={p}|c={c}'); kl = kot * v(L3 + 'KLAIM_PCT_E3', f'p={p}|c={c}'); rt = (kot - dk) * v(L3 + 'RETUR_PCT_E3', f'p={p}|c={c}')
            neto = kot - dk - kl - rt; pdpt[c] += neto; put(('PDPT_NETO_E3', p, c), t, neto)
            if c == 'distribusi ritel sendiri': intern += neto
            else: dpiut[c] += neto
    put('IF_PDPT_INTERNAL_E3', t, intern)
    aset_lain += v(L3 + 'CAPEX_ASET_LAIN_E3', '', t) - v(L3 + 'DEPLESI_ASET_LAIN_E3', '', t)
    prov += v(L3 + 'BEBAN_PROVISI_E3', '', t) + v(L3 + 'AKRESI_LAIN_E3', '', t) - v(L3 + 'REALISASI_PROVISI_E3', '', t)
    put('SALDO_ASET_LAIN', t, aset_lain); put('SALDO_PROVISI_LAIN', t, prov)
    ifhpp = hpp_tot + idle + v(L3 + 'DEPLESI_ASET_LAIN_E3', '', t) + v(L3 + 'BEBAN_PROVISI_E3', '', t) + retrib
    put('IF_HPP_E3', t, ifhpp); put('IF_OVH_E3', t, pool_tunai + sum(en.values())); put('IF_UPAH_E3', t, upah_var + biaya_shift)
    put('PDPT_E3', t, sum(pdpt.values())); put('DPIUT_E3', t, dict(dpiut))

def cek(nama, hit, mesin):
    d = max(abs(a - b) for a, b in zip(hit, mesin))
    print(('OK ' if d < 1e-3 * max(1, max(abs(x) for x in mesin)) * 1e-6 + 0.01 else 'BEDA'), nama, [round(x, 2) for x in hit], '' if d < 0.01 else [round(x, 2) for x in mesin])
cek('E3 util penentu', R['UTIL_PENENTU'], H('L2.E3.UTIL_PENENTU'))
cek('E3 faktor serap', R['FAKTOR_SERAP_E3'], H('L2.E3.FAKTOR_SERAP'))
cek('E3 idle', R['IDLE_E3'], H('L2.E3.IDLE'))
cek('E3 upah variabel', R['UPAH_VARIABEL'], H('L2.E3.UPAH_VARIABEL'))
cek('E3 gerak', R['POOL_GERAK_TOTAL'], H('L2.E3.POOL_GERAK_TOTAL'))
for m in BH:
    cek('E3 beli ' + m, R[('BELI_RP', m)], H('L2.E3.BELI_RP', 'm=' + m)); cek('E3 saldo ' + m, R[('SALDO_BAHAN', m)], H('L2.E3.SALDO_BAHAN', 'm=' + m))
for p in PR:
    for k in ['OVH_PRODUK', 'UPAH_PRODUK', 'ENERGI', 'BIAYA_PROD', 'SALDO_WIP', 'HPP_UNIT', 'HPP']:
        cek(f'E3 {k} {p}', R[(k, p)], H('L2.E3.' + k, 'p=' + p))
    cek('E3 INPUT_UNIT ' + p, R[('INPUT_UNIT', p)], H('L2.E3.INPUT_UNIT', 'p=' + p))
cek('E3 retribusi', R['RETRIBUSI'], H('L3.OPS78.RETRIBUSI_AIR'))
cek('E3 internal', R['IF_PDPT_INTERNAL_E3'], H('L2.E3.IF_PDPT_INTERNAL'))
cek('E3 IF_HPP', R['IF_HPP_E3'], H('L2.E3.IF_HPP'))
cek('E3 IF_OVH', R['IF_OVH_E3'], H('L2.E3.IF_OVH_TUNAI'))
cek('E3 IF_UPAH', R['IF_UPAH_E3'], H('L2.E3.IF_UPAH_VARIABEL'))
cek('E3 aset lain', R['SALDO_ASET_LAIN'], H('L2.E3.SALDO_ASET_LAIN'))
cek('E3 provisi', R['SALDO_PROVISI_LAIN'], H('L2.E3.SALDO_PROVISI_LAIN'))
cek('E3 pendapatan neto', R['PDPT_E3'], [sum(H('L2.E3.IF_PDPT_NETO', 'c=' + c)[t] for c in KN) for t in range(3)])

# ---------- E10 ----------
GO = ['rumah tangga gas', 'komersial dan industri gas', 'rumah tangga air', 'niaga dan industri air']
KO = {GO[0]: 'ritel gas', GO[1]: 'ritel gas', GO[2]: 'ritel air', GO[3]: 'ritel air'}
VV = ['meter pelanggan', 'pipa sambung pelanggan']
def oc(o): return f'o={o}|c={KO[o]}'
pel = {o: s0('L2.E10.PEL_AKHIR', oc(o)) for o in GO}
bund = {o: s0('L2.E10.ASET_BUNDEL', oc(o)) for o in GO}; akt = {o: s0('L2.E10.SALDO_AKTIVASI', oc(o)) for o in GO}
muka = {o: s0('L2.E10.SALDO_MUKA', oc(o)) for o in GO}; blm = {o: s0('L2.E10.ASET_BELUM_TAGIH', oc(o)) for o in GO}
kom = {o: s0('L2.E10.ASET_KOMISI', oc(o)) for o in GO}
stok_v = {x: s0('L2.E10.STOK_UNIT', 'v=' + x) for x in VV}; sal_v = {x: s0('L2.E10.SALDO_PERANGKAT', 'v=' + x) for x in VV}
aset_v = {x: s0('L2.E10.ASET_PERANGKAT', 'v=' + x) for x in VV}
garansi = s0('L2.E10.SALDO_GARANSI'); pl_siap = s0('L2.E10.ASET_PL_SIAP')
def baru(o, t): return v(L3 + 'PEL_BARU_E10', oc(o), t)
def unit_jual(x, t): return sum(baru(o, t) * v(L3 + 'PERANGKAT_BARU_E10', f'o={o}|v={x}') for o in GO) * v(L3 + 'PORSI_DIJUAL_E10', 'v=' + x)
for t in range(3):
    tagih_pel = {}; pdn = {}; tag = {}; pung = {}; pdkot = {}; kgar = {}
    for o in GO:
        c = KO[o]; awal = pel[o]; b = baru(o, t)
        berh = awal * v(L3 + 'CHURN_PCT_E10', 'o=' + o); pel[o] = awal + b - berh
        pt = awal - berh + b * v(L3 + 'PORSI_AKTIF_BARU_E10', 'o=' + o); tagih_pel[o] = pt
        abon = pt * v(L3 + 'ARPU_E10', oc(o), t)
        vol = v(L3 + 'VOL_PEL_E10', oc(o), t); tarif = 0
        for tt in ['blok dasar', 'blok progresif']:
            ba = f'o={o}|t={tt}'
            atas = vol if kosong(L3 + 'BATAS_ATAS_E10', ba) else min(vol, v(L3 + 'BATAS_ATAS_E10', ba))
            tarif += v(L3 + 'TARIF_JENJANG_E10', ba) * max(0, atas - v(L3 + 'BATAS_BAWAH_E10', ba))
        pakai = pt * tarif; put(('PDPT_PAKAI', o), t, pakai)
        komp = pt * vol * v(L3 + 'KOMPENSASI_UNIT_E10', oc(o)); put(('KOMP', o), t, komp)
        disk = (abon + pakai) * v(L3 + 'DISKON_PCT_E10', oc(o))
        sla = max(0, v('L2.E10.MENIT_HENTI', 'o=' + o, t) - v('L2.E10.MENIT_TARGET', 'o=' + o)) * v('L2.E10.TARIF_KREDIT', 'o=' + o) * pt
        umur = v(L3 + 'UMUR_PELANGGAN_E10', 'o=' + o)
        pper = 0; tper = 0
        for x in VV:
            ub = b * v(L3 + 'PERANGKAT_BARU_E10', f'o={o}|v={x}') * v(L3 + 'PORSI_DIJUAL_E10', 'v=' + x)
            sp = v('L2.E10.SSP_PERANGKAT', 'v=' + x)
            alok = (v('L2.E10.BAYAR_PERANGKAT', f'o={o}|v={x}') + v('L2.E10.KOMITMEN_KONTRAK', 'o=' + o)) * sp / (sp + v('L2.E10.SSP_BERULANG', 'o=' + o))
            pper += ub * alok; tper += ub * v('L2.E10.BAYAR_PERANGKAT', f'o={o}|v={x}')
        real = bund[o] / umur; b0 = bund[o]; bund[o] = b0 + pper - tper - real
        pakt = akt[o] / umur; a0 = akt[o]; akt[o] = a0 + b * v(L3 + 'BIAYA_AKTIVASI_E10', oc(o)) - pakt
        berul = abon + pakai - disk - sla - real; pp = v(L3 + 'PORSI_PRABAYAR_E10', 'o=' + o)
        diak = berul * pp; ked = muka[o] * v(L3 + 'PORSI_KEDALUWARSA_E10', 'o=' + o)
        tgt = diak * v(L3 + 'HARI_MUKA_E10', 'o=' + o) / HK[t]; terima = max(0, tgt - muka[o] + diak + ked); muka[o] = muka[o] + terima - diak - ked
        kot = abon + pakai + komp + pper + pakt + ked; neto = kot - disk - sla - real
        pasca = berul * (1 - pp) + komp; bl0 = blm[o]; blm[o] = pasca * v(L3 + 'HARI_BELUM_TAGIH_E10', 'o=' + o) / HK[t]
        tg = neto - diak - ked - (blm[o] - bl0) + (akt[o] - a0) - (bund[o] - b0)
        k0 = kom[o]; amk = k0 / umur; kom[o] = k0 + b * v('L2.E10.KOMISI_UNIT', oc(o)) - amk
        pung[o] = kot * v('L2.E10.PUNGUTAN_PCT', 'c=' + c); kgar[o] = pper * v('L2.E10.GARANSI_PCT', 'o=' + o)
        pdn[o] = neto; tag[o] = tg
        for k, x in [('PDPT_NETO', neto), ('TAGIH', tg), ('ASET_BUNDEL', bund[o]), ('PDPT_PERANGKAT', pper), ('PDPT_AKTIVASI', pakt), ('SALDO_MUKA', muka[o]), ('ASET_BELUM_TAGIH', blm[o]), ('ASET_KOMISI', kom[o]), ('PUNGUTAN', pung[o]), ('PEL_TAGIH', pt)]:
            put((k, o), t, x)
    # perangkat
    hppv = 0; capex = 0; peny = 0; beliv = 0
    for x in VV:
        keb = sum(baru(o, t) * v(L3 + 'PERANGKAT_BARU_E10', f'o={o}|v={x}') for o in GO); pdj = v(L3 + 'PORSI_DIJUAL_E10', 'v=' + x)
        uj = keb * pdj; up_ = keb * (1 - pdj)
        hb = v(L3 + 'HARGA_LOKAL_E10', 'v=' + x, t) + v(L3 + 'HARGA_USD_E10', 'v=' + x, t) * KURS
        tgt = unit_jual(x, min(t + 1, 2)) * v(L3 + 'DIO_PERANGKAT_E10', 'v=' + x) / HK[t]
        bu = max(0, uj + tgt - stok_v[x]); br = bu * hb; beliv += br
        hr = (sal_v[x] + br) / (stok_v[x] + bu) if stok_v[x] + bu else 0
        hp = uj * hr; hppv += hp; sal_v[x] += br - hp; stok_v[x] += bu - uj
        cp = up_ * v(L3 + 'HARGA_PASANG_E10', 'v=' + x); py = aset_v[x] / v(L3 + 'UMUR_PERANGKAT_E10', 'v=' + x)
        aset_v[x] += cp - py; capex += cp; peny += py
        put(('HPP_PERANGKAT', x), t, hp); put(('ASET_PERANGKAT', x), t, aset_v[x])
    # biaya langsung dan pool
    PT = tagih_pel
    bpakai = {o: PT[o] * sum(v(L3 + 'PAKAI_BIAYA_E10', f'o={o}|y={y}') * v(L3 + 'HARGA_BIAYA_E10', 'y=' + y) for y in ['pemeliharaan jaringan distribusi', 'baca meter dan tagih']) for o in GO}
    dukung = {o: PT[o] * v('L2.E10.TIKET_PER_PEL', 'o=' + o) * v('L2.E10.BIAYA_TIKET', 'o=' + o) * IDX[t] for o in GO}
    beban = {}
    for w in ['jaringan gas', 'jaringan air']:
        beban[w] = sum(PT[o] * v(L3 + 'MUATAN_PEL_E10', 'o=' + o) * v(L3 + 'PORSI_SEGMEN_E10', f'o={o}|w={w}') for o in GO) / v(L3 + 'KAP_JARINGAN_E10', 'w=' + w, t)
    fs = min(1, max(beban.values()) / v(L3 + 'KAP_NORMAL_E10')); put('FAKTOR_SERAP_E10', t, fs)
    jo = {o: v(L3 + 'JAM_ORANG_PLAN_E10', 'o=' + o) for o in GO}; jm = {o: v(L3 + 'JAM_MESIN_PLAN_E10', 'o=' + o) for o in GO}
    dasar_sdm = SDM['LANGSUNG'][t] * PE10
    gerak5 = v('L2.E10.POOL_PUSAT_DATA_TARIF') * sum(jm.values()) * IDX[t]; gerak7 = v('L2.E10.POOL_PEML_PLATFORM_TARIF') * sum(PT.values()) * IDX[t]
    G10 = ['biaya SDM operasi layanan', 'upah tidak langsung layanan', 'gaji staf layanan', 'penyusutan fasilitas layanan', 'pusat data tagihan', 'keamanan jaringan', 'pemeliharaan jaringan distribusi umum', 'asuransi jaringan']
    nil = [dasar_sdm, SDM['TIDAK_LANGSUNG'][t] * PE10, SDM['STAF_PABRIK'][t] * PE10, PENY_PABRIK[t] * PE10] + [v(L3 + x) * IDX[t] for x in ['POOL_PUSAT_DATA_DASAR_E10', 'POOL_KEAMANAN_DASAR_E10', 'POOL_PEML_PLATFORM_DASAR_E10', 'POOL_ASURANSI_DASAR_E10']]
    bas = [jo, jo, jo, jm, jm, jo, PT, jm]
    idle = 0; ovh = {o: 0.0 for o in GO}
    for gi, gnm in enumerate(G10):
        var = nil[gi] * v(L3 + 'POOL_VAR_PCT_E10', 'g=' + gnm); tet = nil[gi] - var; idle += tet * (1 - fs)
        for o in GO: ovh[o] += (var + tet * fs) * bas[gi][o] / sum(bas[gi].values())
    for o in GO: ovh[o] += gerak5 * jm[o] / sum(jm.values()) + gerak7 * PT[o] / sum(PT.values())
    pasok = v(L3 + 'VOL_DISTRIBUSI_E10', '', t) * (R['IF_PDPT_INTERNAL_E3'][t] / v(L3 + 'VOL_DISTRIBUSI_E10', '', t))
    amort_pl = pl_siap / v('L2.E10.UMUR_MANFAAT'); pl_siap -= amort_pl
    hppo = {o: bpakai[o] + dukung[o] + ovh[o] + pung[o] + kgar[o] for o in GO}
    put('IF_HPP_E10', t, sum(hppo.values()) + hppv + pasok + amort_pl + peny + idle); put('IDLE_E10', t, idle)
    for o in GO: put(('OVH_PLAN', o), t, ovh[o])
    put('LIAB_E10', t, sum(muka.values()) + sum(akt.values()) + sum(pung.values()) * v('L2.E10.HARI_BAYAR_PUNGUTAN') / HK[t] + garansi * (1 - v('L2.E10.PORSI_SELESAI_GARANSI')) + sum(kgar.values()))
    garansi = garansi * (1 - v('L2.E10.PORSI_SELESAI_GARANSI')) + sum(kgar.values())
    put('ASET_OPS_E10', t, sum(blm.values()) + sum(bund.values()) + sum(kom.values()))
    put('BELI_E10', t, beliv + pasok); put('CAPEX_E10', t, capex)
    put('DPIUT', t, {'ritel gas': tag[GO[0]] + tag[GO[1]], 'ritel air': tag[GO[2]] + tag[GO[3]]})
for o in GO:
    for k in ['PEL_TAGIH', 'PDPT_PAKAI', 'PDPT_PERANGKAT', 'ASET_BUNDEL', 'PDPT_AKTIVASI', 'PDPT_NETO', 'SALDO_MUKA', 'ASET_BELUM_TAGIH', 'TAGIH', 'ASET_KOMISI', 'PUNGUTAN']:
        cek(f'E10 {k} {o}', R[(k, o)], H('L2.E10.' + k, oc(o)))
    cek('E10 komp ' + o, R[('KOMP', o)], H('L2.E10.PDPT_KOMPENSASI', oc(o)))
    cek('E10 OVH ' + o, R[('OVH_PLAN', o)], H('L2.E10.OVH_PLAN', 'o=' + o))
for x in VV:
    cek('E10 hpp perangkat ' + x, R[('HPP_PERANGKAT', x)], H('L2.E10.HPP_PERANGKAT', 'v=' + x)); cek('E10 aset perangkat ' + x, R[('ASET_PERANGKAT', x)], H('L2.E10.ASET_PERANGKAT', 'v=' + x))
cek('E10 faktor serap', R['FAKTOR_SERAP_E10'], H('L2.E10.FAKTOR_SERAP'))
cek('E10 idle', R['IDLE_E10'], H('L2.E10.IDLE'))
cek('E10 IF_HPP', R['IF_HPP_E10'], H('L2.E10.IF_HPP'))
cek('E10 liab ops lain', R['LIAB_E10'], H('L2.E10.IF_LIAB_OPS_LAIN'))
cek('E10 aset ops lain', R['ASET_OPS_E10'], H('L2.E10.IF_ASET_OPS_LAIN'))
cek('E10 beli', R['BELI_E10'], H('L2.E10.IF_BELI'))
cek('E10 capex', R['CAPEX_E10'], H('L2.E10.IF_CAPEX_LAIN'))
# ---------- lapis umum: eliminasi ----------
cek('L1 pendapatan', [R['PDPT_E3'][t] + sum(R[('PDPT_NETO', o)][t] for o in GO) - R['IF_PDPT_INTERNAL_E3'][t] for t in range(3)], H('L1.15.PENDAPATAN'))
cek('L1 HPP', [R['IF_HPP_E3'][t] + R['IF_HPP_E10'][t] - R['IF_PDPT_INTERNAL_E3'][t] for t in range(3)], H('L1.15.HPP'))
cek('L1 utang bahan', [(R['IF_BELI_E3'][t] + R['BELI_E10'][t] - R['IF_PDPT_INTERNAL_E3'][t]) * (1 + 0.11 * 0.2) * 30 / HK[t] for t in range(3)], H('L1.14.UTANG_BAHAN'))
for c, dso, kp in [('ritel gas', 25, 0), ('ritel air', 30, 0)]:
    cek('L1 piutang ' + c, [R['DPIUT'][t][c] * (1 + kp * 0.11) * dso / HK[t] for t in range(3)], H('L1.14.PIUTANG', 'c=' + c))
for c in ['pengguna transmisi pihak ketiga', 'penyewa terminal pihak ketiga']:
    cek('L1 piutang ' + c, [R['DPIUT_E3'][t][c] * 1.11 * 30 / HK[t] for t in range(3)], H('L1.14.PIUTANG', 'c=' + c))
# ---------- lapis umum: PPN masukan, akrual, investasi, penyusutan, keuangan ----------
TT = H('L1.10.TOTAL_TUNAI'); PROMO = H('L1.8.PROMOSI')
ovh10 = H('L2.E10.IF_OVH_TUNAI'); amk = [sum(H('L2.E10.AMORT_KOMISI', oc(o))[t] for o in GO) for t in range(3)]
dbl = [TT[t] + R['IF_OVH_E3'][t] + ovh10[t] + PROMO[t] + amk[t] - amk[t] for t in range(3)]
cek('L1 dasar beli lain', dbl, H('L1.13.DASAR_BELI_LAIN'))
capreg = [sum(v('L1.11.CAPEX', 'a=perluasan jaringan pipa', t) for _ in [0]) for t in range(3)]
cek('L1 PPN masukan', [(R['IF_BELI_E3'][t] + R['BELI_E10'][t] - R['IF_PDPT_INTERNAL_E3'][t] + dbl[t] + capreg[t] + v(L3 + 'CAPEX_ASET_LAIN_E3', '', t) + R['CAPEX_E10'][t]) * 0.11 * 0.2 for t in range(3)], H('L1.13.PPN_MASUKAN'))
cek('L1 akrual', [(TT[t] + R['IF_OVH_E3'][t] + ovh10[t]) * 6 / HK[t] for t in range(3)], H('L1.12.AKRUAL'))
cek('L1 investasi', [H('L1.11.KAS_LEPAS', 'a=kendaraan operasional')[t] - capreg[t] - v(L3 + 'CAPEX_ASET_LAIN_E3', '', t) - R['CAPEX_E10'][t] for t in range(3)], H('L1.15.AK_INVESTASI'))
peny10 = [H('L2.E10.IF_PENY_LAIN')[t] for t in range(3)]
cek('L1 penyusutan total', [sum(H('L1.11.PENY', 'a=' + a)[t] for a in ['instalasi pengolahan gas dan air', 'pipa transmisi dan jaringan distribusi', 'perluasan jaringan pipa', 'kendaraan operasional', 'peralatan kantor']) + H('L1.12.PENY_ROU', 'l=tangki terminal sewaan')[t] + v(L3 + 'DEPLESI_ASET_LAIN_E3', '', t) + peny10[t] for t in range(3)], H('L1.15.PENY_TOTAL'))
cek('L1 keuangan', [sum(H('L1.12.BUNGA', 'f=' + f)[t] for f in ['kredit investasi', 'rekening koran']) + H('L1.12.BUNGA_SEWA', 'l=tangki terminal sewaan')[t] + v(L3 + 'AKRESI_LAIN_E3', '', t) - 40000000 for t in range(3)], H('L1.15.KEUANGAN'))
cek('L1 upah harian', R['IF_UPAH_E3'], H('L1.9.UPAH_HARIAN', 'k=LANGSUNG'))
cek('L1 PPN keluaran', [(R['DPIUT_E3'][t]['pengguna transmisi pihak ketiga'] + R['DPIUT_E3'][t]['penyewa terminal pihak ketiga']) * 0.11 for t in range(3)], H('L1.13.PPN_KELUARAN'))
