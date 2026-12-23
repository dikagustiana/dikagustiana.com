"""Hitung tangan E10 dan E8 OPS-74 dari masukan/ menurut kalimat KEBIJAKAN (bukan dari rumus), lalu dibandingkan dengan
keluaran mesin sesudah revisi 10, /tmp/s7/f/OPS-74 (h.py). Angka lapis umum yang menjadi masukan engine (biaya SDM, gaji LANGSUNG, penyusutan PABRIK,
indeks, hari kerja, jumlah orang LANGSUNG) diambil dari keluaran mesin supaya pemeriksaan terpusat pada engine. Mesin tidak dijalankan."""
import csv, sys
sys.path.insert(0, '/home/claude/backtest/OPS-74/tertutup')
from h import H
M = '/home/claude/backtest/OPS-74/masukan/'
P = ['2027-01', '2027-02', '2027-03']; HK = [31, 28, 31]; T = range(3)
I = {}
for r in csv.DictReader(open(M + 'isian.csv', encoding='utf-8')):
    I.setdefault((r['id'], r['indeks']), {})[r['periode']] = r['nilai']
S = {(r['id'], r['indeks']): float(r['nilai']) for r in csv.DictReader(open(M + 'saldo_awal.csv', encoding='utf-8'))}
def v(i, idx='', t=0):
    d = I.get((i, idx))
    if not d: return 0.0
    x = d.get(P[t], d.get('*', ''))
    return float(x) if x != '' else 0.0
def kos(i, idx='', t=0):
    d = I.get((i, idx)); return (not d) or d.get(P[t], d.get('*', '')) == ''
def s0(i, idx=''): return S.get((i, idx), 0.0)
L = 'L3.OPS74.'
IDX = H('L1.1.IDX_INFL'); IDU = H('L1.1.IDX_UPAH'); HKJ = H('L1.1.HARI_KERJA'); KURS = 16200
SDM = {k: H('L1.9.BIAYA_SDM', 'k=' + k) for k in ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK']}
GAJI_L = H('L1.9.GAJI_BULANAN', 'k=LANGSUNG'); HC_L = H('L1.9.HC', 'k=LANGSUNG')
PENYP = [a + b for a, b in zip(H('L1.11.PENY_TUJUAN', 'u=PABRIK'), H('L1.12.PENY_ROU_TUJUAN', 'u=PABRIK'))]
R = {}
def put(k, t, x): R.setdefault(k, [0, 0, 0])[t] = x

# ================= E8 =================
PE8 = v(L + 'PORSI_BERSAMA_E8')
RR = ['konsultan implementasi', 'analis bisnis', 'manajer proyek']
PJ = ['implementasi dan kustomisasi', 'dukungan berbayar berbasis jam']
KN = ['langganan perusahaan', 'langganan usaha kecil dan menengah', 'lisensi perpetual', 'pemeliharaan dan dukungan berulang', 'implementasi dan kustomisasi', 'dukungan berbayar berbasis jam']
KE8 = KN[4:]
stok_m = s0('L2.E8.STOK_UNIT', 'm=lisensi alat bantu proyek'); sal_m = s0('L2.E8.SALDO_BAHAN', 'm=lisensi alat bantu proyek')
abt = {c: s0('L2.E8.ASET_BELUM_TAGIH', 'c=' + c) for c in KE8}; muka = {c: s0('L2.E8.PDPT_MUKA', 'c=' + c) for c in KE8}
kap_hist = []; spg = s0('L2.E8.SALDO_PENGEMBANGAN')
def vol8(t):
    vj = {}; vb = {}
    for p in PJ:
        for c in KE8:
            ix = f'p={p}|c={c}'
            vj[p, c] = v(L + 'PERMINTAAN_E8', ix, t) - v(L + 'TOLAK_UNIT_E8', ix, t)
            vb[p, c] = v(L + 'VOL_TAK_TAGIH_E8', ix, t)
    return vj, vb
pakai_next = []
for t in T:  # pemakaian bahan untuk target BERIKUT
    vj, vb = vol8(t)
    pk = 0
    for p in PJ:
        vk = sum(vj[p, c] + vb[p, c] for c in KE8)
        pk += vk * v(L + 'RESEP_E8', f'p={p}|m=lisensi alat bantu proyek', t) * (1 + v(L + 'ULANG_PCT_E8', 'p=' + p, t)) * (1 + v(L + 'SELISIH_PAKAI_E8', 'm=lisensi alat bantu proyek', t))
    pakai_next.append(pk)
for t in T:
    vj, vb = vol8(t)
    hc = {r: HC_L[t] * v(L + 'PORSI_PERAN_E8', 'r=' + r, t) for r in RR}
    hadir = {r: HKJ[t] - v(L + 'HARI_ABSEN_E8', 'r=' + r, t) for r in RR}
    js = {r: (hc[r] + v(L + 'HC_HARIAN_R_E8', 'r=' + r, t)) * v(L + 'JAM_SHIFT_E8', 'r=' + r, t) * hadir[r] for r in RR}
    jk = {r: js[r] + v(L + 'JAM_LEMBUR_E8', 'r=' + r, t) for r in RR}
    jh = {r: v(L + 'HC_HARIAN_R_E8', 'r=' + r, t) * v(L + 'JAM_SHIFT_E8', 'r=' + r, t) * hadir[r] for r in RR}
    for r in RR: put(('L2.E8.JAM_TERSEDIA', 'r=' + r), t, js[r])
    ut = {p: sum(vj[p, c] for c in KE8) for p in PJ}; ub = {p: sum(vb[p, c] for c in KE8) for p in PJ}
    uk = {p: ut[p] + ub[p] for p in PJ}
    for p in PJ: put(('L2.E8.VOL_KERJA_P', 'p=' + p), t, uk[p])
    ul = {p: v(L + 'ULANG_PCT_E8', 'p=' + p, t) for p in PJ}; qc = {p: v(L + 'QC_PCT_E8', 'p=' + p, t) for p in PJ}; tg = {p: v(L + 'TUNGGU_PCT_E8', 'p=' + p, t) for p in PJ}
    ju = {(p, r): v(L + 'JAM_UNIT_E8', f'p={p}|r={r}', t) for p in PJ for r in RR}
    jd = {r: sum(ut[p] * ju[p, r] + ub[p] * ju[p, r] + uk[p] * ju[p, r] * (ul[p] + qc[p] + tg[p]) for p in PJ) for r in RR}
    for r in RR: put(('L2.E8.JAM_DIBUTUHKAN', 'r=' + r), t, jd[r])
    upen = max(jd[r] / js[r] for r in RR); put(('L2.E8.UTIL_PENENTU', ''), t, upen)
    ters = min(1, sum(jd.values()) / sum(jk.values())); put(('L2.E8.TERSERAP_PCT', ''), t, ters)
    jo = {p: uk[p] * sum(ju[p, r] for r in RR) * (1 + ul[p] + qc[p] + tg[p]) for p in PJ}
    ja = {p: uk[p] * v(L + 'JAM_ALAT_UNIT_E8', f'p={p}|s=lingkungan uji dan staging', t) * (1 + ul[p]) for p in PJ}
    # pendapatan
    neto_c = {c: 0.0 for c in KE8}
    for p in PJ:
        for c in KE8:
            ix = f'p={p}|c={c}'
            kot = vj[p, c] * v(L + 'HARGA_E8', ix, t); dis = kot * v(L + 'DISKON_PCT_E8', ix, t)
            sla = (kot - dis) * v(L + 'POTONGAN_SLA_PCT_E8', ix, t); n = kot - dis - sla
            put(('L2.E8.PDPT_NETO', ix), t, n); neto_c[c] += n
    # bahan
    hb = (v(L + 'HARGA_LOKAL_E8', 'm=lisensi alat bantu proyek', t) + v(L + 'HARGA_USD_E8', 'm=lisensi alat bantu proyek', t) * KURS)
    pk = pakai_next[t]; tgt = pakai_next[min(t + 1, 2)] * v(L + 'DIO_BAHAN_E8', 'm=lisensi alat bantu proyek', t) / HK[t]
    beli = max(0, pk + tgt - stok_m); brp = beli * hb
    hr = (sal_m + brp) / (stok_m + beli); put(('L2.E8.HARGA_RATA', 'm=lisensi alat bantu proyek'), t, hr)
    stok_m = stok_m + beli - pk; sal_m = sal_m + brp - pk * hr
    bb = {p: uk[p] * v(L + 'RESEP_E8', f'p={p}|m=lisensi alat bantu proyek', t) * (1 + ul[p]) * (1 + v(L + 'SELISIH_PAKAI_E8', 'm=lisensi alat bantu proyek', t)) * hr for p in PJ}
    for p in PJ: put(('L2.E8.BIAYA_BAHAN', f'p={p}|m=lisensi alat bantu proyek'), t, bb[p])  # K-25, isi akun K8_HPP
    dinas = {p: uk[p] * v(L + 'DINAS_UNIT_E8', 'p=' + p, t) * v(L + 'TARIF_DINAS_E8', 'p=' + p, t) * IDX[t] for p in PJ}
    for p in PJ: put(('L2.E8.PDPT_TAGIH_DINAS', 'p=' + p), t, dinas[p] * v(L + 'TAGIH_DINAS_PCT_E8', 'p=' + p, t) * (ut[p] / uk[p] if uk[p] else 0))  # K-15
    subk = {p: uk[p] * v(L + 'SUBKON_UNIT_E8', 'p=' + p, t) * IDX[t] for p in PJ}
    lain = {p: v(L + 'BIAYA_LAIN_E8', 'p=' + p, t) for p in PJ}
    # K-19
    for c in KE8:
        a1 = neto_c[c] * v(L + 'HARI_BELUM_TAGIH_E8', 'c=' + c, t) / HK[t]
        um = v(L + 'UM_KONTRAK_TERIMA_E8', 'c=' + c, t)
        dk = min(muka[c] + um, neto_c[c]); muka[c] = muka[c] + um - dk
        tag = neto_c[c] - (a1 - abt[c]) - dk; abt[c] = a1
        put(('L2.E8.ASET_BELUM_TAGIH', 'c=' + c), t, a1); put(('L2.E8.DIAKUI_DARI_MUKA', 'c=' + c), t, dk); put(('L2.E8.TAGIHAN', 'c=' + c), t, tag)
        ek = 1 - v(L + 'PORSI_INTERNAL_E8', 'c=' + c, t)  # K-19 butir 6 dan 7
        put(('L2.E8.IF_DASAR_PPN', 'c=' + c), t, (tag + um) * ek); put(('L2.E8.IF_DASAR_PIUTANG', 'c=' + c), t, tag * ek)
        put(('L2.E8.PDPT_MUKA', 'c=' + c), t, muka[c])
    put(('L2.E8.IF_PDPT_INTERNAL', ''), t, sum(neto_c[c] * v(L + 'PORSI_INTERNAL_E8', 'c=' + c, t) for c in KE8))
    # K-28
    pk8 = v(L + 'PORSI_KAPITAL_E8', '', t)
    kap = (SDM['TIDAK_LANGSUNG'][t] + SDM['STAF_PABRIK'][t]) * PE8 * pk8; kap_hist.append(kap)
    am = sum(k / v(L + 'MASA_AMORT_PENGEMBANGAN_E8', '', t) for k in kap_hist)
    assert kos('L2.E8.SISA_MASA_PENGEMBANGAN', '', t) and spg == 0  # amortisasi saldo pembuka nol
    put(('L2.E8.KAPITAL_PENGEMBANGAN', ''), t, kap); put(('L2.E8.AMORT_PENGEMBANGAN', ''), t, am)
    # pool
    def pg(nama, d): return v(L + nama + '_DASAR_E8', '', t) * IDX[t] * d
    pools = [SDM['TIDAK_LANGSUNG'][t] * PE8 * (1 - pk8), SDM['STAF_PABRIK'][t] * PE8 * (1 - pk8), PENYP[t] * PE8,
             pg('POOL_PEML_ALAT', 1), pg('POOL_KENDARAAN', 1), pg('POOL_LISENSI', 1), pg('POOL_UTIL_OPS', 1),
             pg('POOL_ASURANSI_OPS', 1), pg('POOL_PELATIHAN', 1), pg('POOL_PEML_FASILITAS', 1)]
    basis = ['JO', 'JO', 'JA', 'JA', 'JO', 'UK', 'JA', 'JO', 'JO', 'LU']
    GN = ['upah tidak langsung', 'gaji staf penyelia', 'penyusutan peralatan layanan', 'pemeliharaan dan kalibrasi peralatan', 'kendaraan operasional', 'akreditasi dan lisensi layanan', 'utilitas operasi', 'asuransi operasi dan tanggung gugat', 'pelatihan dan sertifikasi personel', 'pemeliharaan fasilitas operasi']
    B = {'JO': jo, 'JA': ja, 'UK': uk, 'LU': {p: v(L + 'LUAS_JASA_E8', 'p=' + p, t) for p in PJ}}
    fs = min(1, upen / v(L + 'KAP_NORMAL_E8', '', t))
    idle = 0; ovh = {p: 0.0 for p in PJ}
    for g, x, b in zip(GN, pools, basis):
        var = x * v(L + 'POOL_VAR_PCT_E8', 'g=' + g, t); tet = x - var
        idle += tet * (1 - fs); tot = sum(B[b].values())
        for p in PJ: ovh[p] += (var + tet * fs) * B[b][p] / tot
    sja = sum(ja.values()); sjo = sum(jo.values())
    g4 = v('L2.E8.POOL_PEML_ALAT_TARIF', '', t) * sja * IDX[t]; g5 = v('L2.E8.POOL_KENDARAAN_TARIF', '', t) * sjo * IDX[t]; g7 = v('L2.E8.POOL_UTIL_OPS_TARIF', '', t) * sja * IDX[t]
    for p in PJ:
        og = (g4 + g7) * ja[p] / sja + g5 * jo[p] / sjo
        put(('L2.E8.OVH_GERAK', 'p=' + p), t, og); ovh[p] += og
    put(('L2.E8.IDLE', ''), t, idle)
    uv = sum(jh.values()) * H('L1.9.TARIF_JAM_HARIAN')[t] * IDU[t]; put(('L2.E8.UPAH_VARIABEL', ''), t, uv)
    up = {p: SDM['LANGSUNG'][t] * PE8 * ters * jo[p] / sjo for p in PJ}
    for p in PJ:
        put(('L2.E8.UPAH_PRODUK', 'p=' + p), t, up[p])
        put(('L2.E8.HPP', 'p=' + p), t, bb[p] + up[p] + dinas[p] + subk[p] + lain[p] + ovh[p])
    put(('L2.E8.BENCH', ''), t, SDM['LANGSUNG'][t] * PE8 * (1 - ters))

# ================= E10 =================
PE10 = v(L + 'PORSI_BERSAMA_E10')
OO = ['paket langganan perusahaan', 'paket langganan usaha kecil dan menengah', 'paket lisensi perpetual dengan pemeliharaan']
KE10 = KN[:4]; JJ = ['jenjang dasar', 'jenjang tambahan']; VV = ['perangkat gerbang pelanggan', 'perangkat akses pelanggan']
WW = ['kluster server utama', 'kluster penyewa bersama']; YY = ['hosting cloud per penyewa', 'lisensi pihak ketiga per pengguna', 'bagi hasil mitra', 'konektivitas dan interkoneksi']
HH = ['riset', 'pengembangan', 'pemeliharaan']
def oc(o, c): return f'o={o}|c={c}'
st = {k: {(o, c): s0('L2.E10.' + k, oc(o, c)) for o in OO for c in KE10} for k in ['PEL_AKHIR', 'LIS_TERPASANG', 'ASET_BUNDEL', 'SALDO_AKTIVASI', 'SALDO_MUKA', 'ASET_BELUM_TAGIH', 'ASET_KOMISI']}
stok_v = {w: s0('L2.E10.STOK_UNIT', 'v=' + w) for w in VV}; sal_v = {w: s0('L2.E10.SALDO_PERANGKAT', 'v=' + w) for w in VV}; ap = {w: s0('L2.E10.ASET_PERANGKAT', 'v=' + w) for w in VV}
pl_dev = s0('L2.E10.ASET_PL_DEV'); pl_siap = s0('L2.E10.ASET_PL_SIAP'); gar = s0('L2.E10.SALDO_GARANSI'); rugi = s0('L2.E10.PROVISI_RUGI')
def keb(t):
    return {w: sum(sum(v(L + 'PEL_BARU_E10', oc(o, c), t) for c in KE10) * v(L + 'PERANGKAT_BARU_E10', f'o={o}|v={w}', t) for o in OO) for w in VV}
for t in T:
    E = {}
    pt_o = {o: 0.0 for o in OO}
    for o in OO:
        for c in KE10:
            k = (o, c); ix = oc(o, c)
            pb = v(L + 'PEL_BARU_E10', ix, t); aw = st['PEL_AKHIR'][k]; bh = aw * v(L + 'CHURN_PCT_E10', 'o=' + o, t)
            ptg = aw - bh + pb * v(L + 'PORSI_AKTIF_BARU_E10', 'o=' + o, t); st['PEL_AKHIR'][k] = aw + pb - bh
            put(('L2.E10.PEL_TAGIH', ix), t, ptg); pt_o[o] += ptg
            tetap = ptg * v(L + 'ARPU_E10', ix, t)
            vp = v(L + 'VOL_PEL_E10', ix, t); tarif = 0
            for j in JJ:
                ba = vp if kos(L + 'BATAS_ATAS_E10', f'o={o}|t={j}', t) else min(vp, v(L + 'BATAS_ATAS_E10', f'o={o}|t={j}', t))
                tarif += v(L + 'TARIF_JENJANG_E10', f'o={o}|t={j}', t) * max(0, ba - v(L + 'BATAS_BAWAH_E10', f'o={o}|t={j}', t))
            pakai = ptg * tarif; komp = ptg * vp * v(L + 'KOMPENSASI_UNIT_E10', ix, t)
            put(('L2.E10.PDPT_PAKAI', ix), t, pakai); put(('L2.E10.PDPT_KOMPENSASI', ix), t, komp)
            lb = v(L + 'LIS_BARU_E10', ix, t); hl = v(L + 'HARGA_LISENSI_E10', ix, t)
            lis = lb * hl; peml = st['LIS_TERPASANG'][k] * hl * v(L + 'PORSI_PEMELIHARAAN_E10', 'o=' + o, t) / 12; st['LIS_TERPASANG'][k] += lb
            put(('L2.E10.PDPT_PEMELIHARAAN', ix), t, peml)
            dis = (tetap + pakai) * v(L + 'DISKON_PCT_E10', ix, t)
            sla = max(0, v(L + 'MENIT_HENTI_E10', 'o=' + o, t) - v(L + 'MENIT_TARGET_E10', 'o=' + o, t)) * v(L + 'TARIF_KREDIT_E10', 'o=' + o, t) * ptg
            umur = v(L + 'UMUR_PELANGGAN_E10', 'o=' + o, t)
            pper = 0; tper = 0
            for w in VV:
                alok = (v(L + 'BAYAR_PERANGKAT_E10', f'o={o}|v={w}', t) + v(L + 'KOMITMEN_KONTRAK_E10', 'o=' + o, t)) * v(L + 'SSP_PERANGKAT_E10', 'v=' + w, t) / (v(L + 'SSP_PERANGKAT_E10', 'v=' + w, t) + v(L + 'SSP_BERULANG_E10', 'o=' + o, t))
                ub = pb * v(L + 'PERANGKAT_BARU_E10', f'o={o}|v={w}', t) * v(L + 'PORSI_DIJUAL_E10', 'v=' + w, t)
                pper += ub * alok; tper += ub * v(L + 'BAYAR_PERANGKAT_E10', f'o={o}|v={w}', t)
            real = st['ASET_BUNDEL'][k] / umur; bund0 = st['ASET_BUNDEL'][k]; st['ASET_BUNDEL'][k] += pper - tper - real
            put(('L2.E10.PDPT_PERANGKAT', ix), t, pper); put(('L2.E10.ASET_BUNDEL', ix), t, st['ASET_BUNDEL'][k])
            akt0 = st['SALDO_AKTIVASI'][k]; pakt = akt0 / umur; st['SALDO_AKTIVASI'][k] += pb * v(L + 'BIAYA_AKTIVASI_E10', ix, t) - pakt
            put(('L2.E10.PDPT_AKTIVASI', ix), t, pakt)
            ber = tetap + pakai - dis - sla - real; pp = v(L + 'PORSI_PRABAYAR_E10', 'o=' + o, t)
            dm = ber * pp; m0 = st['SALDO_MUKA'][k]; kd = m0 * v(L + 'PORSI_KEDALUWARSA_E10', 'o=' + o, t)
            trm = max(0, dm * v(L + 'HARI_MUKA_E10', 'o=' + o, t) / HK[t] - m0 + dm + kd); st['SALDO_MUKA'][k] = m0 + trm - dm - kd
            put(('L2.E10.SALDO_MUKA', ix), t, st['SALDO_MUKA'][k]); put(('L2.E10.TERIMA_MUKA', ix), t, trm)
            pasca = ber * (1 - pp) + komp; abt0 = st['ASET_BELUM_TAGIH'][k]; st['ASET_BELUM_TAGIH'][k] = pasca * v(L + 'HARI_BELUM_TAGIH_E10', 'o=' + o, t) / HK[t]
            kotor = tetap + pakai + komp + lis + peml + pper + pakt + kd; neto = kotor - dis - sla - real
            put(('L2.E10.PDPT_NETO', ix), t, neto)
            tag = neto - dm - kd - (st['ASET_BELUM_TAGIH'][k] - abt0) + (st['SALDO_AKTIVASI'][k] - akt0) - (st['ASET_BUNDEL'][k] - bund0)
            put(('L2.E10.TAGIH', ix), t, tag)
            ak0 = st['ASET_KOMISI'][k]; st['ASET_KOMISI'][k] = ak0 + pb * v(L + 'KOMISI_UNIT_E10', ix, t) - ak0 / umur
            put(('L2.E10.ASET_KOMISI', ix), t, st['ASET_KOMISI'][k])
            put(('L2.E10.PUNGUTAN', ix), t, kotor * v(L + 'PUNGUTAN_PCT_E10', 'c=' + c, t))
            E.setdefault('gar', {}).setdefault(o, 0); E['gar'][o] += (lis + pper) * v(L + 'GARANSI_PCT_E10', 'o=' + o, t)
    # perangkat
    kb = keb(t); kbn = keb(min(t + 1, 2))
    for w in VV:
        pj = v(L + 'PORSI_DIJUAL_E10', 'v=' + w, t); uj = kb[w] * pj; up = kb[w] * (1 - pj)
        hb = v(L + 'HARGA_LOKAL_E10', 'v=' + w, t) + v(L + 'HARGA_USD_E10', 'v=' + w, t) * KURS
        tgt = kbn[w] * v(L + 'PORSI_DIJUAL_E10', 'v=' + w, min(t + 1, 2)) * v(L + 'DIO_PERANGKAT_E10', 'v=' + w, t) / HK[t]
        bu = max(0, uj + tgt - stok_v[w]); den = stok_v[w] + bu
        hr = (sal_v[w] + bu * hb) / den if den else 0
        put(('L2.E10.HPP_PERANGKAT', 'v=' + w), t, uj * hr)
        stok_v[w] += bu - uj; sal_v[w] += bu * hb - uj * hr
        ap[w] = ap[w] + up * v(L + 'HARGA_PASANG_E10', 'v=' + w, t) - ap[w] / v(L + 'UMUR_PERANGKAT_E10', 'v=' + w, t)
        put(('L2.E10.ASET_PERANGKAT', 'v=' + w), t, ap[w])
    # tenaga teknologi
    dsdm = SDM['LANGSUNG'][t] * PE10
    bj = dsdm / (v(L + 'JAM_OPERASI_E10', '', t) + sum(v(L + 'JAM_FASE_E10', 'h=' + h, t) for h in HH))
    kap = sum(v(L + 'JAM_FASE_E10', 'h=' + h, t) * bj * v(L + 'PORSI_KAPITAL_E10', 'h=' + h, t) for h in HH)
    rd = sum(v(L + 'JAM_FASE_E10', 'h=' + h, t) * bj * (1 - v(L + 'PORSI_KAPITAL_E10', 'h=' + h, t)) for h in HH)
    put(('L2.E10.KAPITAL_TOTAL', ''), t, kap); put(('L2.E10.RD_TOTAL', ''), t, rd)
    ril = (pl_dev + kap) * v(L + 'PORSI_RILIS_E10', '', t); am = pl_siap / v(L + 'UMUR_MANFAAT_E10', '', t)
    pl_dev += kap - ril; pl_siap += ril - am; put(('L2.E10.ASET_PL_SIAP', ''), t, pl_siap)
    # kapasitas
    util = max(sum(pt_o[o] * v(L + 'MUATAN_PEL_E10', 'o=' + o, t) * v(L + 'PORSI_SEGMEN_E10', f'o={o}|w={w}', t) for o in OO) / v(L + 'KAP_JARINGAN_E10', 'w=' + w, t) for w in WW)
    fs = min(1, util / v(L + 'KAP_NORMAL_E10', '', t))
    jo = {o: v(L + 'JAM_ORANG_PLAN_E10', 'o=' + o, t) for o in OO}; jm = {o: v(L + 'JAM_MESIN_PLAN_E10', 'o=' + o, t) for o in OO}
    pools = [dsdm - kap - rd, SDM['TIDAK_LANGSUNG'][t] * PE10, SDM['STAF_PABRIK'][t] * PE10, PENYP[t] * PE10,
             v(L + 'POOL_PUSAT_DATA_DASAR_E10', '', t) * IDX[t], v(L + 'POOL_KEAMANAN_DASAR_E10', '', t) * IDX[t],
             v(L + 'POOL_PEML_PLATFORM_DASAR_E10', '', t) * IDX[t], v(L + 'POOL_ASURANSI_DASAR_E10', '', t) * IDX[t]]
    GN = ['biaya SDM operasi layanan', 'upah tidak langsung', 'gaji staf layanan', 'penyusutan fasilitas layanan', 'pusat data dan kolokasi', 'keamanan siber dan kepatuhan', 'pemeliharaan platform dan jaringan', 'asuransi layanan dan tanggung gugat']
    BS = [jo, jo, jo, jm, jm, jo, pt_o, jm]
    idle = 0; ovh = {o: 0.0 for o in OO}
    for g, x, b in zip(GN, pools, BS):
        var = x * v(L + 'POOL_VAR_PCT_E10', 'g=' + g, t); tet = x - var; idle += tet * (1 - fs)
        for o in OO: ovh[o] += (var + tet * fs) * b[o] / sum(b.values())
    g5 = v('L2.E10.POOL_PUSAT_DATA_TARIF', '', t) * sum(jm.values()) * IDX[t]; g7 = v('L2.E10.POOL_PEML_PLATFORM_TARIF', '', t) * sum(pt_o.values()) * IDX[t]
    for o in OO:
        ovh[o] += g5 * jm[o] / sum(jm.values()) + g7 * pt_o[o] / sum(pt_o.values())
        put(('L2.E10.OVH_PLAN', 'o=' + o), t, ovh[o])
    put(('L2.E10.IDLE', ''), t, idle)

bad = 0; n = 0
for (i, ix), val in sorted(R.items()):
    m = H(i, ix); n += 1
    d = max(abs(a - b) for a, b in zip(val, m))
    ok = d <= max(0.01, 1e-9 * max(abs(x) for x in m))
    bad += not ok
    if not ok: print('BEDA', i, ix, [round(x, 2) for x in val], [round(x, 2) for x in m])
print(f'{n - bad} dari {n} sel-baris cocok dengan keluaran mesin sesudah revisi 10')
