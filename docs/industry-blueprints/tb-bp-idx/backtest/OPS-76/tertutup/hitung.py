"""Hitung tangan E5 dan E10 (serta potongan lapis umum yang dipengaruhi engine) menurut KEBIJAKAN OPS-76 bagian B-E,
dari masukan/ apa adanya. Pembanding: keluaran mesin lama di /tmp/o76/hasil.csv (paket yang sama). Mesin tidak dijalankan.
Tujuan: membuktikan kalimat kebijakan cukup dan tidak ambigu. Dipakai juga oleh bukti_mutasi.py (H).
Pola: OPS-69/tertutup/hitung.py (engine sama, masukan berbeda)."""
import csv, collections
D = '/home/claude/backtest/OPS-76/masukan/'
BLN = ['2027-01', '2027-02', '2027-03']; HK = [31, 28, 31]; R3 = range(3)
I = {}
for r in csv.DictReader(open(D + 'isian.csv', encoding='utf-8')):
    I.setdefault((r['id'], r['indeks']), {})[r['periode']] = r['nilai']
def ada(i, idx='', t=0):
    d = I.get((i, idx), {}); return BLN[t] in d or '*' in d
def v(i, idx='', t=0):
    d = I.get((i, idx), {}); x = d.get(BLN[t], d.get('*', ''))
    return float(x) if x not in ('',) else 0.0
S = {(r['id'], r['indeks']): float(r['nilai']) for r in csv.DictReader(open(D + 'saldo_awal.csv', encoding='utf-8'))}
def s(i, idx=''): return S.get((i, idx), 0.0)
H = collections.defaultdict(dict)
for r in csv.DictReader(open('/tmp/o76/hasil.csv', encoding='utf-8')):
    try: H[(r['id'], r['indeks'])][r['periode']] = float(r['nilai'])
    except ValueError: pass
def M(i, idx=''): return [H[(i, idx)].get(b, 0.0) for b in BLN]
ok = []; n_cek = [0]
def cek(nama, hit, ref=None, idx=''):
    if ref is None: ref = M(nama, idx)
    n_cek[0] += 1
    for t in R3:
        if abs(hit[t] - ref[t]) > max(0.01, 1e-9 * abs(ref[t])):
            ok.append(f'BEDA {nama} [{idx}] bulan {t+1}: tangan {hit[t]:.4f} mesin {ref[t]:.4f}')
    return hit
def Z(): return [0.0, 0.0, 0.0]
L3 = 'L3.OPS76.'
IDX = []; x = 1
for t in R3: x *= 1 + v('L1.1.INFLASI', '', t); IDX.append(x)
IDU = []; x = 1
for t in R3: x *= 1 + v('L1.1.NAIK_UPAH', '', t); IDU.append(x)
PPN = 0.11

# ================= E5 (bagian yang tidak bergantung pada biaya SDM) =================
TJ_, TS_ = 'jalur sewa dan hak guna', 'slot menara dan serat'
CPR, CPA, CFB, CIC, CGR, CMN = ('penjualan prabayar lewat distributor', 'langganan pascabayar', 'layanan fixed broadband',
                                'interkoneksi dan roaming', 'grosir dan korporasi kapasitas', 'penyewa menara dan serat')
C6 = [CPR, CPA, CFB, CIC, CGR, CMN]
TT = [TJ_, TS_]
fisik = {TJ_: [v(L3 + 'KAPASITAS_TERPASANG', '', t) for t in R3],
         TS_: [v(L3 + 'SITUS_MENARA', '', t) * v(L3 + 'SLOT_PER_SITUS', '', t) for t in R3]}
tersedia = {tt: [fisik[tt][t] - v(L3 + 'UNIT_TUTUP_E5', 't=' + tt, t) for t in R3] for tt in TT}
hjual = {tt: [HK[t] - v(L3 + 'HARI_TUTUP_E5', 't=' + tt, t) for t in R3] for tt in TT}
KAP = {tt: cek('L2.E5.KAP_BULAN', [tersedia[tt][t] * hjual[tt][t] * (1 / hjual[tt][t]) for t in R3], idx='t=' + tt) for tt in TT}
LUAS = {tt: [tersedia[tt][t] * v(L3 + 'LUAS_UNIT_E5', 't=' + tt, t) for t in R3] for tt in TT}
minta = {(TJ_, CGR): [v(L3 + 'KAPASITAS_DIPESAN', '', t) for t in R3],
         (TS_, CMN): [v(L3 + 'SITUS_MENARA', '', t) * v(L3 + 'PENYEWA_PER_SITUS', '', t) for t in R3]}
tarif = {(TJ_, CGR): [v(L3 + 'TARIF_KAPASITAS', '', t) for t in R3], (TS_, CMN): [v(L3 + 'TARIF_SEWA_MENARA', '', t) for t in R3]}
TJ = {}; TG = {}; KOT = {}; DIS = {}; KLM = {}; NET = {}
for (tt, c), dm in minta.items():
    k = f't={tt}|c={c}'
    TJ[(tt, c)] = cek('L2.E5.TERJUAL', [dm[t] * min(1, KAP[tt][t] / dm[t]) for t in R3], idx=k)
    TG[(tt, c)] = cek('L2.E5.TAGIH', [max(TJ[(tt, c)][t], v(L3 + 'MIN_TAGIH_E5', k, t)) for t in R3], idx=k)
    KOT[(tt, c)] = cek('L2.E5.PDPT_KOTOR', [TG[(tt, c)][t] * tarif[(tt, c)][t] for t in R3], idx=k)
    DIS[(tt, c)] = [KOT[(tt, c)][t] * v(L3 + 'DISKON_PCT_E5', k, t) for t in R3]
    KLM[(tt, c)] = [(KOT[(tt, c)][t] - DIS[(tt, c)][t]) * v(L3 + 'KLAIM_PCT_E5', k, t) for t in R3]
    NET[(tt, c)] = cek('L2.E5.PDPT_NETO', [KOT[(tt, c)][t] - DIS[(tt, c)][t] - KLM[(tt, c)][t] for t in R3], idx=k)
TJT = {tt: [sum(TJ[k][t] for k in TJ if k[0] == tt) for t in R3] for tt in TT}
OKU = cek('L2.E5.OKUPANSI_TOTAL', [(TJT[TJ_][t] + TJT[TS_][t]) / (KAP[TJ_][t] + KAP[TS_][t]) for t in R3])
# insentif (kohort, mulai bulan bayar), selisih sewa, pungutan pihak ketiga
def kohort(bayar, masa):
    return [sum(bayar[j] / masa[j] for j in range(t + 1) if bayar[j] and t - j < masa[j]) for t in R3]
INSA = {}; SINS = {}; SEL = {}; SGL = {}; PUNG = {}; SPUNG = {}
for c in C6:
    by = [v(L3 + 'INSENTIF_BAYAR_E5', 'c=' + c, t) for t in R3]; ms = [v(L3 + 'MASA_INSENTIF_E5', 'c=' + c, t) for t in R3]
    INSA[c] = cek('L2.E5.INSENTIF_AMORT', kohort(by, ms), idx='c=' + c)
    x = s('L2.E5.SALDO_INSENTIF', 'c=' + c); SINS[c] = Z()
    for t in R3: x += by[t] - INSA[c][t]; SINS[c][t] = x
    cek('L2.E5.SALDO_INSENTIF', SINS[c], idx='c=' + c)
    SEL[c] = cek('L2.E5.SELISIH_SEWA', [sum(TG[k][t] * v(L3 + 'TARIF_SELISIH_E5', f't={k[0]}|c={c}', t) for k in TG if k[1] == c) for t in R3], idx='c=' + c)
    x = s('L2.E5.SALDO_SEWA_GL', 'c=' + c); SGL[c] = Z()
    for t in R3: x += SEL[c][t]; SGL[c][t] = x
    cek('L2.E5.SALDO_SEWA_GL', SGL[c], idx='c=' + c)
    PUNG[c] = cek('L2.E5.PUNGUT', [sum(KOT[k][t] - DIS[k][t] for k in KOT if k[1] == c) * v(L3 + 'PUNGUT_PCT_E5', 'c=' + c, t) for t in R3], idx='c=' + c)
    x = s('L2.E5.SALDO_PUNGUT', 'c=' + c); SPUNG[c] = Z()
    for t in R3: x = x + PUNG[c][t] - x; SPUNG[c][t] = x
    cek('L2.E5.SALDO_PUNGUT', SPUNG[c], idx='c=' + c)
NETK = {c: cek('L2.E5.PDPT_NETO_KANAL', [sum(NET[k][t] for k in NET if k[1] == c) - INSA[c][t] for t in R3], idx='c=' + c) for c in C6}
DIAK = {}; SMUKA = {}; SDEP = {}; AKON = {}; TMK = {}
for c in C6:
    tm = [v(L3 + 'TERIMA_MUKA_E5', 'c=' + c, t) for t in R3]; ms = [v(L3 + 'MASA_MUKA_E5', 'c=' + c, t) for t in R3]; TMK[c] = tm
    DIAK[c] = cek('L2.E5.DIAKUI_MUKA', kohort(tm, ms), idx='c=' + c)
    x = s('L2.E5.SALDO_MUKA', 'c=' + c); SMUKA[c] = Z()
    for t in R3: x += tm[t] - DIAK[c][t]; SMUKA[c][t] = x
    cek('L2.E5.SALDO_MUKA', SMUKA[c], idx='c=' + c)
    x = s('L2.E5.SALDO_DEPOSIT', 'c=' + c); SDEP[c] = Z()
    for t in R3:
        x += v(L3 + 'DEPOSIT_TERIMA_E5', 'c=' + c, t) - v(L3 + 'DEPOSIT_KEMBALI_E5', 'c=' + c, t) - v(L3 + 'DEPOSIT_POTONG_E5', 'c=' + c, t); SDEP[c][t] = x
    cek('L2.E5.SALDO_DEPOSIT', SDEP[c], idx='c=' + c)
    AKON[c] = cek('L2.E5.ASET_KONTRAK', [sum(NET[k][t] for k in NET if k[1] == c) * v(L3 + 'HARI_BELUM_TAGIH_E5', 'c=' + c, t) / HK[t] for t in R3], idx='c=' + c)
    pin = v('L2.E5.PORSI_INTERNAL', 'c=' + c)
    cek('L2.E5.IF_DASAR_PIUTANG', [(NETK[c][t] - DIAK[c][t] - SEL[c][t]) * (1 - pin) for t in R3], idx='c=' + c)
    cek('L2.E5.IF_DASAR_PPN', [(NETK[c][t] - DIAK[c][t] - SEL[c][t] + tm[t]) * (1 - pin) for t in R3], idx='c=' + c)
INTERNAL = cek('L2.E5.IF_PDPT_INTERNAL', [sum(NETK[c][t] * v('L2.E5.PORSI_INTERNAL', 'c=' + c) for c in C6) for t in R3])
PROP = [s('L2.E5.SALDO_PROPERTI')]; CAPP = [v(L3 + 'CAPEX_PROPERTI_E5', '', t) for t in R3]
for t in R3: PROP.append(PROP[-1] + CAPP[t])
PROP = cek('L2.E5.SALDO_PROPERTI', PROP[1:])
# jam, bahan, energi, upah borongan
JO = {tt: cek('L2.E5.JAM_ORANG_T', [TJT[tt][t] * v(L3 + 'JAM_ORANG_UNIT_E5', 't=' + tt) for t in R3], idx='t=' + tt) for tt in TT}
JM = {tt: [TJT[tt][t] * v(L3 + 'JAM_ALAT_UNIT_E5', 't=' + tt) for t in R3] for tt in TT}
UPVAR = cek('L2.E5.UPAH_VARIABEL', [sum(TJT[tt][t] * v(L3 + 'TARIF_BORONG_E5', 't=' + tt) for tt in TT if I[(L3 + 'BASIS_UPAH_E5', 't=' + tt)]['*'] == 'BORONG') * IDU[t] for t in R3])
MB = 'suku cadang situs'
pakai_t = {tt: [TJT[tt][t] * v(L3 + 'RESEP_UNIT_E5', f't={tt}|m={MB}') for t in R3] for tt in TT}
pakai = [pakai_t[TJ_][t] + pakai_t[TS_][t] for t in R3]
hb = [(v(L3 + 'HARGA_LOKAL_E5', 'm=' + MB, t) + v(L3 + 'HARGA_USD_E5', 'm=' + MB, t) * v('L1.1.KURS', '', t)) for t in R3]
stok = s('L2.E5.STOK_UNIT', 'm=' + MB); srp = s('L2.E5.SALDO_BAHAN', 'm=' + MB); HR = Z(); BELI5 = Z(); SB5 = Z()
for t in R3:
    tgt = pakai[min(t + 1, 2)] * v(L3 + 'DIO_BAHAN_E5', 'm=' + MB) / HK[t]
    beli = max(0, pakai[t] + tgt - stok); brp = beli * hb[t]; hr = (srp + brp) / (stok + beli)
    HR[t] = hr; BELI5[t] = brp; stok = stok + beli - pakai[t]; srp = srp + brp - pakai[t] * hr; SB5[t] = srp
cek('L2.E5.HARGA_RATA', HR, idx='m=' + MB); cek('L2.E5.BELI_RP', BELI5, idx='m=' + MB); cek('L2.E5.SALDO_BAHAN', SB5, idx='m=' + MB)
BAHAN = {tt: [pakai_t[tt][t] * HR[t] for t in R3] for tt in TT}
EJ = ['listrik situs menara', 'bahan bakar genset']
EN = {tt: cek('L2.E5.ENERGI_T', [TJT[tt][t] * sum(v(L3 + 'ENERGI_UNIT_E5', f't={tt}|j={j}') * v(L3 + 'HARGA_ENERGI_E5', 'j=' + j) for j in EJ) * IDX[t] for t in R3], idx='t=' + tt) for tt in TT}

# ---------- SDM lapis umum (K-51 s.d. K-58), termasuk upah borongan E5 di LANGSUNG ----------
K = ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK', 'JUAL', 'UMUM']
def sdm(k, t):
    hc = v('L1.9.HC_DASAR', 'k=' + k, t)
    dasar = (v('L1.9.GAJI_POKOK', 'k=' + k, t) + v('L1.9.TUNJANGAN', 'k=' + k, t)) * IDU[t]
    gaji = hc * dasar * (1 + v('L1.9.LEMBUR_PCT', 'k=' + k, t))
    thr = hc * dasar * v('L1.9.FAKTOR_THR', 'k=' + k, t) / 12
    bonus = hc * dasar * v('L1.9.FAKTOR_BONUS', 'k=' + k, t) / 12
    bp = 0
    for tar, bat in [('TARIF_KES', 'BATAS_KES'), ('TARIF_JHT', 'BATAS_JHT'), ('TARIF_JKK', 'BATAS_JKK'), ('TARIF_JKM', 'BATAS_JKM'), ('TARIF_JP', 'BATAS_JP')]:
        b = v('L1.9.' + bat, '', t); bp += hc * (min(dasar, b) if b else dasar) * v('L1.9.' + tar, '', t)
    return gaji + (UPVAR[t] if k == 'LANGSUNG' else 0) + thr + bonus + bp
SDM = {k: cek('L1.9.BIAYA_SDM', [sdm(k, t) for t in R3], idx='k=' + k) for k in K}
PENY_PABRIK = M('L1.11.PENY_TUJUAN', 'u=PABRIK'); ROU_PABRIK = M('L1.12.PENY_ROU_TUJUAN', 'u=PABRIK')
P5 = v(L3 + 'PORSI_BERSAMA_E5'); P10 = v(L3 + 'PORSI_BERSAMA_E10')

# ---------- E5 pool, beban pokok, konsesi ----------
sJM = [JM[TJ_][t] + JM[TS_][t] for t in R3]; sVO = [TJT[TJ_][t] + TJT[TS_][t] for t in R3]
GL = [v('L2.E5.POOL_LISTRIK_TARIF') * sJM[t] * IDX[t] for t in R3]
GA = [v('L2.E5.POOL_AIR_TARIF') * sVO[t] * IDX[t] for t in R3]
GP = [v('L2.E5.POOL_PEML_ALAT_TARIF') * sJM[t] * IDX[t] for t in R3]
G5 = [('upah tidak langsung situs', [SDM['TIDAK_LANGSUNG'][t] * P5 for t in R3], 'JO'),
      ('gaji staf situs', [SDM['STAF_PABRIK'][t] * P5 for t in R3], 'JO'),
      ('penyusutan menara dan serat', [(PENY_PABRIK[t] + ROU_PABRIK[t]) * P5 for t in R3], 'JM'),
      ('listrik situs', [v(L3 + 'POOL_LISTRIK_DASAR_E5') * IDX[t] for t in R3], 'JM'),
      ('air situs', [v(L3 + 'POOL_AIR_DASAR_E5') * IDX[t] for t in R3], 'VO'),
      ('pemeliharaan alat situs', [v(L3 + 'POOL_PEML_ALAT_DASAR_E5') * IDX[t] for t in R3], 'JM'),
      ('pemeliharaan bangunan situs', [v(L3 + 'POOL_PEML_BANG_DASAR_E5') * IDX[t] for t in R3], 'LU'),
      ('kebersihan dan keamanan situs', [v(L3 + 'POOL_KEBERSIHAN_DASAR_E5') * IDX[t] for t in R3], 'LU'),
      ('mutu dan keselamatan situs', [v(L3 + 'POOL_MUTU_DASAR_E5') * IDX[t] for t in R3], 'VO'),
      ('asuransi situs', [v(L3 + 'POOL_ASURANSI_DASAR_E5') * IDX[t] for t in R3], 'JM')]
for nm, val, b in G5: cek('L2.E5.POOL_NILAI', val, idx='g=' + nm)
FS5 = cek('L2.E5.FAKTOR_SERAP', [min(1, OKU[t] / v(L3 + 'OKUPANSI_NORMAL_E5')) for t in R3])
BAS = {'JO': JO, 'JM': JM, 'VO': TJT, 'LU': LUAS}
OVH5 = {tt: Z() for tt in TT}; IDLE5 = Z()
for t in R3:
    for nm, val, b in G5:
        var = val[t] * v(L3 + 'POOL_VAR_PCT_E5', 'g=' + nm); tet = val[t] - var
        IDLE5[t] += tet - tet * FS5[t]; sb = sum(BAS[b][tt][t] for tt in TT)
        for tt in TT: OVH5[tt][t] += (var + tet * FS5[t]) * BAS[b][tt][t] / sb
    for tt in TT: OVH5[tt][t] += (GL[t] + GP[t]) * JM[tt][t] / sJM[t] + GA[t] * TJT[tt][t] / sVO[t]
cek('L2.E5.IDLE', IDLE5)
for tt in TT: cek('L2.E5.OVH_T', OVH5[tt], idx='t=' + tt)
sJO = [JO[TJ_][t] + JO[TS_][t] for t in R3]
UPAH5 = {tt: cek('L2.E5.UPAH_T', [SDM['LANGSUNG'][t] * P5 * JO[tt][t] / sJO[t] for t in R3], idx='t=' + tt) for tt in TT}
HPPT = {tt: cek('L2.E5.HPP_T', [BAHAN[tt][t] + UPAH5[tt][t] + EN[tt][t] + OVH5[tt][t] for t in R3], idx='t=' + tt) for tt in TT}
OF, OP = 'hak penggunaan frekuensi', 'pungutan regulator pendapatan grosir'
hak = s('L2.E5.SALDO_HAK', 'o=' + OF); AMH = Z(); SH = Z(); TAMBAH = Z()
for t in R3:
    tb = v(L3 + 'KEWAJIBAN_KONSESI_E5', 'o=' + OF, t); a = (hak + tb) / v(L3 + 'SISA_MASA_HAK', '', t)
    hak = hak + tb - a; AMH[t] = a; SH[t] = hak; TAMBAH[t] = tb
cek('L2.E5.AMORT_HAK', AMH, idx='o=' + OF); cek('L2.E5.SALDO_HAK', SH, idx='o=' + OF); cek('L2.E5.AMORT_HAK', Z(), idx='o=' + OP)
lk = s('L2.E5.SALDO_LIAB_KONS', 'o=' + OF); AK = Z(); LK = Z()
for t in R3:
    ak = lk * v(L3 + 'TARIF_AKRESI_LIAB_E5', 'o=' + OF) / 12; lk = lk + v(L3 + 'KEWAJIBAN_KONSESI_E5', 'o=' + OF, t) + ak - v(L3 + 'BAYAR_KONSESI_E5', 'o=' + OF, t)
    AK[t] = ak; LK[t] = lk
cek('L2.E5.AKRESI_LIAB', AK, idx='o=' + OF); cek('L2.E5.SALDO_LIAB_KONS', LK, idx='o=' + OF)
TOTNET5 = [sum(NETK[c][t] for c in C6) for t in R3]
BH = cek('L2.E5.BAGI_HASIL', [TOTNET5[t] * 1 * v(L3 + 'PCT_BAGI_E5', 'o=' + OP) for t in R3], idx='o=' + OP)
cek('L2.E5.SALDO_UTANG_BAGI', BH, idx='o=' + OP)
HPP5 = cek('L2.E5.IF_HPP', [sum(HPPT[tt][t] for tt in TT) + IDLE5[t] + AMH[t] + BH[t] for t in R3])
OVHT5 = cek('L2.E5.IF_OVH_TUNAI', [sum(val[t] for nm, val, b in G5[3:]) + GL[t] + GA[t] + GP[t] + EN[TJ_][t] + EN[TS_][t] for t in R3])

# ================= E10 =================
OPR, OPA, OFB, OMI = 'paket seluler prabayar', 'paket seluler pascabayar', 'paket fixed broadband', 'mitra interkoneksi dan roaming'
PL = [(OPR, CPR), (OPA, CPA), (OFB, CFB), (OMI, CIC)]; O = [p[0] for p in PL]
def oc(o, c): return f'o={o}|c={c}'
VG, VM = 'perangkat genggam bundel', 'modem dan router pelanggan'; VV = [VG, VM]
JJ = ['jenjang dasar', 'jenjang tambahan']
def bb(i, o, tj): return v(L3 + i, f'o={o}|t={tj}')
R = {}
for (o, c) in PL:
    k = oc(o, c)
    awal = s('L2.E10.PEL_AKHIR', k); muka = s('L2.E10.SALDO_MUKA', k); abt = s('L2.E10.ASET_BELUM_TAGIH', k)
    akom = s('L2.E10.ASET_KOMISI', k); bund = s('L2.E10.ASET_BUNDEL', k); akt = s('L2.E10.SALDO_AKTIVASI', k)
    rr = collections.defaultdict(Z)
    umur = v(L3 + 'UMUR_PELANGGAN_E10', 'o=' + o)
    alok = {vv: (v(L3 + 'BAYAR_PERANGKAT_E10', f'o={o}|v={vv}') + v(L3 + 'KOMITMEN_KONTRAK_E10', 'o=' + o)) * v(L3 + 'SSP_PERANGKAT_E10', 'v=' + vv) / (v(L3 + 'SSP_PERANGKAT_E10', 'v=' + vv) + v(L3 + 'SSP_BERULANG_E10', 'o=' + o)) for vv in VV}
    for t in R3:
        baru = v(L3 + 'PEL_BARU_E10', k, t); henti = awal * v(L3 + 'CHURN_PCT_E10', 'o=' + o, t)
        tagih = awal - henti + baru * v(L3 + 'PORSI_AKTIF_BARU_E10', 'o=' + o, t); akhir = awal + baru - henti
        tetap = tagih * v(L3 + 'ARPU_E10', k, t)
        vol = v(L3 + 'VOL_PEL_E10', k, t)
        perpel = 0
        for tj in JJ:
            ba = (min(vol, bb('BATAS_ATAS_E10', o, tj)) if ada(L3 + 'BATAS_ATAS_E10', f'o={o}|t={tj}') else vol)
            perpel += bb('TARIF_JENJANG_E10', o, tj) * max(0, ba - bb('BATAS_BAWAH_E10', o, tj))
        pakai = tagih * perpel
        diskon = (tetap + pakai) * v(L3 + 'DISKON_PCT_E10', k, t)
        sla = max(0, v('L2.E10.MENIT_HENTI', 'o=' + o, t) - v('L2.E10.MENIT_TARGET', 'o=' + o, t)) * v('L2.E10.TARIF_KREDIT', 'o=' + o, t) * tagih
        unit_b = {vv: baru * v(L3 + 'PERANGKAT_BARU_E10', f'o={o}|v={vv}') * v(L3 + 'PORSI_DIJUAL_E10', 'v=' + vv) for vv in VV}
        pperang = sum(unit_b[vv] * alok[vv] for vv in VV); tperang = sum(unit_b[vv] * v(L3 + 'BAYAR_PERANGKAT_E10', f'o={o}|v={vv}') for vv in VV)
        real = bund / umur; bund_b = bund + pperang - tperang - real
        tagakt = baru * v(L3 + 'BIAYA_AKTIVASI_E10', k); pakt = akt / umur; akt_b = akt + tagakt - pakt
        berulang = tetap + pakai - diskon - sla - real
        pp = v(L3 + 'PORSI_PRABAYAR_E10', 'o=' + o)
        diakui = berulang * pp; kedal = muka * v(L3 + 'PORSI_KEDALUWARSA_E10', 'o=' + o)
        target = diakui * v(L3 + 'HARI_MUKA_E10', 'o=' + o) / HK[t]
        terima = max(0, target - muka + diakui + kedal); muka_b = muka + terima - diakui - kedal
        pasca = berulang * (1 - pp); abt_b = pasca * v(L3 + 'HARI_BELUM_TAGIH_E10', 'o=' + o) / HK[t]
        kotor = tetap + pakai + pperang + pakt + kedal; neto = kotor - diskon - sla - real
        tagihan = neto - diakui - kedal - (abt_b - abt) + (akt_b - akt) - (bund_b - bund)
        kapkom = baru * v(L3 + 'KOMISI_UNIT_E10', k); amkom = akom / umur; akom_b = akom + kapkom - amkom
        perp = awal * v('L2.E10.PORSI_PERPANJANG', 'o=' + o) * v('L2.E10.KOMISI_PERP_UNIT', 'o=' + o)
        pung = kotor * v(L3 + 'PUNGUTAN_PCT_E10', 'c=' + c)
        for n, val in dict(baru=baru, henti=henti, akhir=akhir, tagih=tagih, tetap=tetap, pakai=pakai, diskon=diskon, sla=sla, pperang=pperang, real=real, bund=bund_b, pakt=pakt, akt=akt_b, diakui=diakui, kedal=kedal, terima=terima, muka=muka_b, abt=abt_b, kotor=kotor, neto=neto, tagihan=tagihan, kapkom=kapkom, amkom=amkom, asetkom=akom_b, perp=perp, pung=pung, volt=tagih * vol).items():
            rr[n][t] = val
        awal, muka, abt, akom, bund, akt = akhir, muka_b, abt_b, akom_b, bund_b, akt_b
    R[(o, c)] = rr
    for n, idn in [('tagih', 'PEL_TAGIH'), ('akhir', 'PEL_AKHIR'), ('tetap', 'PDPT_TETAP'), ('pakai', 'PDPT_PAKAI'), ('diskon', 'DISKON'), ('sla', 'KREDIT_SLA'), ('pperang', 'PDPT_PERANGKAT'), ('real', 'REALISASI_BUNDEL'), ('bund', 'ASET_BUNDEL'), ('pakt', 'PDPT_AKTIVASI'), ('akt', 'SALDO_AKTIVASI'), ('diakui', 'DIAKUI_MUKA'), ('terima', 'TERIMA_MUKA'), ('muka', 'SALDO_MUKA'), ('kedal', 'KEDALUWARSA'), ('abt', 'ASET_BELUM_TAGIH'), ('kotor', 'PDPT_KOTOR'), ('neto', 'PDPT_NETO'), ('tagihan', 'TAGIH'), ('amkom', 'AMORT_KOMISI'), ('asetkom', 'ASET_KOMISI'), ('perp', 'KOMISI_PERP'), ('pung', 'PUNGUTAN')]:
        cek('L2.E10.' + idn, rr[n], idx=k)
TAGO = {o: R[(o, c)]['tagih'] for o, c in PL}
SPUNG10 = cek('L2.E10.SALDO_PUNGUTAN', [sum(R[p]['pung'][t] for p in PL) * v(L3 + 'HARI_BAYAR_PUNGUTAN_E10') / HK[t] for t in R3])
# perangkat
HPPV = {}; BELIV = {}; SRPV = {}; CAPV = {}; PENYV = {}; APV = {}
for vv in VV:
    keb = [sum(R[p]['baru'][t] * v(L3 + 'PERANGKAT_BARU_E10', f'o={p[0]}|v={vv}') for p in PL) for t in R3]
    pj = v(L3 + 'PORSI_DIJUAL_E10', 'v=' + vv); jual = [keb[t] * pj for t in R3]; pasang = [keb[t] * (1 - pj) for t in R3]
    harga = [v(L3 + 'HARGA_LOKAL_E10', 'v=' + vv, t) + v(L3 + 'HARGA_USD_E10', 'v=' + vv, t) * v('L1.1.KURS', '', t) for t in R3]
    stok = s('L2.E10.STOK_UNIT', 'v=' + vv); srp = s('L2.E10.SALDO_PERANGKAT', 'v=' + vv); HP = Z(); BL = Z(); SR = Z()
    for t in R3:
        tgt = jual[min(t + 1, 2)] * v(L3 + 'DIO_PERANGKAT_E10', 'v=' + vv) / HK[t]
        beli = max(0, jual[t] + tgt - stok); brp = beli * harga[t]; hr = (srp + brp) / (stok + beli) if stok + beli else 0
        HP[t] = jual[t] * hr; BL[t] = brp; stok = stok + beli - jual[t]; srp = srp + brp - HP[t]; SR[t] = srp
    HPPV[vv] = cek('L2.E10.HPP_PERANGKAT', HP, idx='v=' + vv); BELIV[vv] = cek('L2.E10.BELI_RP', BL, idx='v=' + vv); SRPV[vv] = cek('L2.E10.SALDO_PERANGKAT', SR, idx='v=' + vv)
    CAPV[vv] = cek('L2.E10.CAPEX_PERANGKAT', [pasang[t] * v(L3 + 'HARGA_PASANG_E10', 'v=' + vv) for t in R3], idx='v=' + vv)
    ap = s('L2.E10.ASET_PERANGKAT', 'v=' + vv); PY = Z(); AP = Z()
    for t in R3: PY[t] = ap / v(L3 + 'UMUR_PERANGKAT_E10', 'v=' + vv); ap = ap + CAPV[vv][t] - PY[t]; AP[t] = ap
    PENYV[vv] = cek('L2.E10.PENY_PERANGKAT', PY, idx='v=' + vv); APV[vv] = cek('L2.E10.ASET_PERANGKAT', AP, idx='v=' + vv)
sHPPV = [sum(HPPV[vv][t] for vv in VV) for t in R3]; sBELIV = [sum(BELIV[vv][t] for vv in VV) for t in R3]
sCAPV = [sum(CAPV[vv][t] for vv in VV) for t in R3]; sPENYV = [sum(PENYV[vv][t] for vv in VV) for t in R3]
# tenaga teknologi, perangkat lunak
SDM_OPS = [SDM['LANGSUNG'][t] * P10 for t in R3]
siap = s('L2.E10.ASET_PL_SIAP'); AM = Z(); SIAP = Z()
for t in R3: AM[t] = siap / v('L2.E10.UMUR_MANFAAT'); siap -= AM[t]; SIAP[t] = siap
cek('L2.E10.AMORT_PL', AM)
# biaya per pemakaian (empat jenis) dan dukungan
YI, YF, YS, YL = 'interkoneksi menit keluar', 'hak penggunaan frekuensi', 'sewa situs pihak lain', 'listrik situs'
def pakai_biaya(o, y, t):
    if y == YI: return v(L3 + 'MENIT_KELUAR_MITRA', '', t) if o == OMI else v('L2.E10.PAKAI_BIAYA', f'o={o}|y={y}', t)
    tg = TAGO[o][t]
    if tg == 0: return 0
    if y == YF: return v(L3 + 'LEBAR_PITA', '', t) * v(L3 + 'PORSI_PITA', 'o=' + o, t) / tg
    if y == YS: return v(L3 + 'SITUS_DISEWA', '', t) * v(L3 + 'PORSI_SITUS', 'o=' + o, t) / tg
    if y == YL: return v(L3 + 'KWH_SITUS', '', t) * v(L3 + 'PORSI_SITUS', 'o=' + o, t) / tg
BPY = {(o, y): cek('L2.E10.BIAYA_PAKAI', [TAGO[o][t] * pakai_biaya(o, y, t) * v(L3 + 'HARGA_BIAYA_E10', 'y=' + y) for t in R3], idx=f'o={o}|y={y}') for o in O for y in (YI, YF, YS, YL)}
BP_O = {o: cek('L2.E10.BIAYA_PAKAI_O', [sum(BPY[(o, y)][t] for y in (YI, YF, YS, YL)) for t in R3], idx='o=' + o) for o in O}
DUK_O = {o: cek('L2.E10.BIAYA_DUKUNGAN', [TAGO[o][t] * v('L2.E10.TIKET_PER_PEL', 'o=' + o) * v('L2.E10.BIAYA_TIKET', 'o=' + o) * IDX[t] for t in R3], idx='o=' + o) for o in O}
PASOK = cek('L2.E10.BIAYA_PASOKAN', [v('L2.E10.VOL_DISTRIBUSI', '', t) * v('L2.E10.BIAYA_PASOKAN_UNIT', '', t) for t in R3])
JOo = {o: [v(L3 + 'JAM_ORANG_PLAN_E10', 'o=' + o, t) for t in R3] for o in O}
JMo = {o: [v(L3 + 'JAM_MESIN_PLAN_E10', 'o=' + o, t) for t in R3] for o in O}
GPD = cek('L2.E10.POOL_PUSAT_DATA_GERAK', [v('L2.E10.POOL_PUSAT_DATA_TARIF') * sum(JMo[o][t] for o in O) * IDX[t] for t in R3])
GPP = cek('L2.E10.POOL_PEML_PLATFORM_GERAK', [v('L2.E10.POOL_PEML_PLATFORM_TARIF') * sum(TAGO[o][t] for o in O) * IDX[t] for t in R3])
G10 = [('biaya SDM operasi jaringan', SDM_OPS, 'JO'),
       ('upah tidak langsung jaringan', [SDM['TIDAK_LANGSUNG'][t] * P10 for t in R3], 'JO'),
       ('gaji staf jaringan', [SDM['STAF_PABRIK'][t] * P10 for t in R3], 'JO'),
       ('penyusutan fasilitas jaringan', [(PENY_PABRIK[t] + ROU_PABRIK[t]) * P10 for t in R3], 'JM'),
       ('pusat data dan kolokasi', [v(L3 + 'POOL_PUSAT_DATA_DASAR_E10') * IDX[t] for t in R3], 'JM'),
       ('keamanan jaringan', [v(L3 + 'POOL_KEAMANAN_DASAR_E10') * IDX[t] for t in R3], 'JO'),
       ('pemeliharaan jaringan dan platform', [v(L3 + 'POOL_PEML_PLATFORM_DASAR_E10') * IDX[t] for t in R3], 'PT'),
       ('asuransi jaringan', [v(L3 + 'POOL_ASURANSI_DASAR_E10') * IDX[t] for t in R3], 'JM')]
for nm, val, b in G10: cek('L2.E10.POOL_NILAI', val, idx='g=' + nm)
WW = ['jaringan akses seluler', 'jaringan akses tetap']
UTW = {w: cek('L2.E10.UTIL_JARINGAN', [sum(TAGO[o][t] * v(L3 + 'MUATAN_PEL_E10', 'o=' + o) * v(L3 + 'PORSI_SEGMEN_E10', f'o={o}|w={w}') for o in O) / v(L3 + 'KAP_JARINGAN_E10', 'w=' + w, t) for t in R3], idx='w=' + w) for w in WW}
UT = cek('L2.E10.UTIL_PENENTU', [max(UTW[w][t] for w in WW) for t in R3])
FS10 = cek('L2.E10.FAKTOR_SERAP', [min(1, UT[t] / v(L3 + 'KAP_NORMAL_E10')) for t in R3])
OVH10 = {o: Z() for o in O}; IDLE10 = Z()
for t in R3:
    for nm, val, b in G10:
        var = val[t] * v(L3 + 'POOL_VAR_PCT_E10', 'g=' + nm); tet = val[t] - var
        IDLE10[t] += tet - tet * FS10[t]
        bas = {o: ((JOo if b == 'JO' else JMo)[o][t] if b != 'PT' else TAGO[o][t]) for o in O}; sb = sum(bas.values())
        for o in O: OVH10[o][t] += (var + tet * FS10[t]) * bas[o] / sb
    for o in O: OVH10[o][t] += GPD[t] * JMo[o][t] / sum(JMo[x][t] for x in O) + GPP[t] * TAGO[o][t] / sum(TAGO[x][t] for x in O)
cek('L2.E10.IDLE', IDLE10)
for o in O: cek('L2.E10.OVH_PLAN', OVH10[o], idx='o=' + o)
gar = {o: [R[(o, c)]['pperang'][t] * v('L2.E10.GARANSI_PCT', 'o=' + o) for t in R3] for o, c in PL}
sg = s('L2.E10.SALDO_GARANSI'); SG = Z()
for t in R3: sg = sg + sum(gar[o][t] for o in O) - sg * v('L2.E10.PORSI_SELESAI_GARANSI'); SG[t] = sg
cek('L2.E10.SALDO_GARANSI', SG)
pr = s('L2.E10.PROVISI_RUGI'); PRG = Z()
for t in R3: pr = pr + v('L2.E10.BEBAN_RUGI_KONTRAK', '', t) - v('L2.E10.PAKAI_RUGI_KONTRAK', '', t); PRG[t] = pr
cek('L2.E10.PROVISI_RUGI', PRG)
RUGI = [v('L2.E10.BEBAN_RUGI_KONTRAK', '', t) for t in R3]
HPPO = {o: cek('L2.E10.HPP_O', [BP_O[o][t] + DUK_O[o][t] + OVH10[o][t] + R[(o, c)]['pung'][t] + gar[o][t] for t in R3], idx='o=' + o) for o, c in PL}
HPP10 = cek('L2.E10.IF_HPP', [sum(HPPO[o][t] for o in O) + sHPPV[t] + PASOK[t] + AM[t] + sPENYV[t] + IDLE10[t] + RUGI[t] for t in R3])
NETO10 = [sum(R[p]['neto'][t] for p in PL) for t in R3]
OVHT10 = cek('L2.E10.IF_OVH_TUNAI', [GPD[t] + GPP[t] + sum(val[t] for nm, val, b in G10[4:]) + sum(BP_O[o][t] + DUK_O[o][t] for o in O) for t in R3])

# ================= lapis umum yang dipengaruhi engine =================
PEND = cek('L1.15.PENDAPATAN', [TOTNET5[t] + NETO10[t] - INTERNAL[t] for t in R3])
cek('L1.15.HPP', [HPP5[t] + HPP10[t] - INTERNAL[t] for t in R3])
cek('L2.IF.BELI', [BELI5[t] + sBELIV[t] + PASOK[t] for t in R3])
cek('L2.IF.DASAR_PPN_MASUKAN', [CAPP[t] + sCAPV[t] for t in R3])
cek('L2.IF.CAPEX_LAIN', [CAPP[t] + TAMBAH[t] + sCAPV[t] for t in R3])
cek('L2.IF.PENY_LAIN', [AMH[t] + AM[t] + sPENYV[t] for t in R3])
cek('L2.IF.BEBAN_KEUANGAN', AK)
cek('L2.IF.SDM_DISERAP', [(P5 + P10) * (SDM['LANGSUNG'][t] + SDM['TIDAK_LANGSUNG'][t] + SDM['STAF_PABRIK'][t] + PENY_PABRIK[t] + ROU_PABRIK[t]) for t in R3])
cek('L2.IF.OVH_TUNAI', [OVHT5[t] + OVHT10[t] for t in R3])
JUAL5 = [sum(v(L3 + 'BEBAN_JUAL_LAIN_E5', 'c=' + c, t) for c in C6) for t in R3]
cek('L2.IF.BEBAN_JUAL_ENGINE', [JUAL5[t] + sum(R[p]['amkom'][t] + R[p]['perp'][t] for p in PL) for t in R3])
UMUM_TUNAI = M('L1.10.TOTAL_TUNAI')
DBL = cek('L1.13.DASAR_BELI_LAIN', [UMUM_TUNAI[t] + OVHT5[t] + OVHT10[t] + v('L1.8.PROMOSI_DASAR', '', t) * IDX[t] + JUAL5[t] + sum(R[p]['perp'][t] for p in PL) for t in R3])
CAPREG = [v('L1.11.CAPEX', 'a=perangkat radio baru', t) for t in R3]
BELIB = [BELI5[t] + sBELIV[t] + PASOK[t] - INTERNAL[t] for t in R3]
cek('L1.13.PPN_MASUKAN', [(BELIB[t] + DBL[t] + CAPREG[t] + CAPP[t] + sCAPV[t]) * PPN * 0.9 for t in R3])
cek('L1.14.UTANG_BAHAN', [BELIB[t] * (1 + PPN * 0.9) * 30 / HK[t] for t in R3])
cek('L1.14.UTANG_LAIN', [DBL[t] * (1 + PPN * 0.9) * 30 / HK[t] for t in R3])
cek('L1.12.AKRUAL', [(UMUM_TUNAI[t] + OVHT5[t] + OVHT10[t]) * 6 / HK[t] for t in R3])
cek('L1.9.UPAH_HARIAN', UPVAR, idx='k=LANGSUNG')
cek('L2.IF.LIAB_OPS_LAIN', [sum(SMUKA[c][t] + SDEP[c][t] + SPUNG[c][t] for c in C6) + BH[t] + LK[t] + sum(R[p]['muka'][t] + R[p]['akt'][t] for p in PL) + SPUNG10[t] + SG[t] + PRG[t] for t in R3])
cek('L2.IF.ASET_OPS_LAIN', [sum(AKON[c][t] + SINS[c][t] + SGL[c][t] for c in C6) + sum(R[p]['abt'][t] + R[p]['bund'][t] + R[p]['asetkom'][t] for p in PL) for t in R3])
cek('L2.IF.SALDO_PERSEDIAAN', [SB5[t] + sum(SRPV[vv][t] for vv in VV) for t in R3])
cek('L2.IF.ASET_TETAP_LAIN', [PROP[t] + SH[t] + SIAP[t] + sum(APV[vv][t] for vv in VV) for t in R3])
cek('L2.IF.PL_LAIN', [sum(v(L3 + 'DEPOSIT_POTONG_E5', 'c=' + c, t) for c in C6) for t in R3])
cek('L1.15.AK_INVESTASI', [M('L1.11.KAS_LEPAS', 'a=kendaraan operasional')[t] - CAPREG[t] - CAPP[t] - TAMBAH[t] - sCAPV[t] for t in R3])
DPIU = {}; DPPN = {}
for c in C6:
    e10 = [sum(R[p]['tagihan'][t] for p in PL if p[1] == c) for t in R3]
    e10m = [sum(R[p]['terima'][t] for p in PL if p[1] == c) for t in R3]
    pin = v('L2.E5.PORSI_INTERNAL', 'c=' + c)
    DPIU[c] = [(NETK[c][t] - DIAK[c][t] - SEL[c][t]) * (1 - pin) + e10[t] for t in R3]
    DPPN[c] = [(NETK[c][t] - DIAK[c][t] - SEL[c][t] + TMK[c][t]) * (1 - pin) + e10[t] + e10m[t] for t in R3]
    cek('L1.14.PIUTANG', [DPIU[c][t] * (1 + PPN) * v('L1.14.DSO', 'c=' + c) / HK[t] for t in R3], idx='c=' + c)
cek('L1.13.PPN_KELUARAN', [sum(DPPN[c][t] for c in C6) * PPN for t in R3])
cek('L1.15.PENY_TOTAL', [sum(M('L1.11.PENY', 'a=' + a)[t] for a in ['serat optik dan transmisi', 'perangkat jaringan inti dan radio', 'perangkat radio baru', 'kendaraan operasional', 'peralatan kantor']) + M('L1.12.PENY_ROU', 'l=lahan situs sewa')[t] + AMH[t] + AM[t] + sPENYV[t] for t in R3])
cek('L1.15.KEUANGAN', [M('L1.12.BUNGA', 'f=kredit investasi')[t] + M('L1.12.BUNGA', 'f=rekening koran')[t] + M('L1.12.BUNGA_SEWA', 'l=lahan situs sewa')[t] + AK[t] - v('L1.15.PDPT_BUNGA', '', t) for t in R3])
cek('L1.15.LAIN', [M('L1.11.LABA_JUAL', 'a=kendaraan operasional')[t] + v('L1.15.LAIN_LAIN', '', t) - v('L1.12.PROVISI_BEBAN', '', t) + sum(v(L3 + 'DEPOSIT_POTONG_E5', 'c=' + c, t) for c in C6) for t in R3])
if __name__ == '__main__':
    print('E5 pendapatan neto', [round(x) for x in TOTNET5], 'HPP', [round(x) for x in HPP5])
    print('E10 pendapatan neto', [round(x) for x in NETO10], 'HPP', [round(x) for x in HPP10], 'internal', INTERNAL)
    print('pemeriksaan:', n_cek[0], 'baris')
    print('\n'.join(ok) if ok else 'SEMUA COCOK')
