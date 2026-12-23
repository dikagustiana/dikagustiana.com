"""Hitung tangan E5 dan E10 (serta potongan lapis umum yang perlu) menurut KEBIJAKAN OPS-69 bagian B-E, dari masukan/ apa adanya.
Pembanding: keluaran mesin lama di /tmp/o69/hasil.csv (paket yang sama, sesudah pencabutan pengganjal). Mesin tidak dijalankan.
Tujuan: membuktikan kalimat kebijakan cukup dan tidak ambigu. Dipakai juga oleh bukti_mutasi.py (H)."""
import csv, collections
D = '/home/claude/backtest/OPS-69/masukan/'
BLN = ['2027-01', '2027-02', '2027-03']; HK = [31, 28, 31]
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
for r in csv.DictReader(open('/tmp/o69/hasil.csv', encoding='utf-8')):
    try: H[(r['id'], r['indeks'])][r['periode']] = float(r['nilai'])
    except ValueError: pass
def M(i, idx=''): return [H[(i, idx)].get(b, 0.0) for b in BLN]
ok = []; n_cek = [0]
def cek(nama, hit, ref=None, idx=''):
    if ref is None: ref = M(nama, idx)
    n_cek[0] += 1
    for t in range(3):
        if abs(hit[t] - ref[t]) > max(0.01, 1e-9 * abs(ref[t])):
            ok.append(f'BEDA {nama} [{idx}] bulan {t+1}: tangan {hit[t]:.4f} mesin {ref[t]:.4f}')
    return hit
def Z(): return [0.0, 0.0, 0.0]
L3 = 'L3.OPS69.'
IDX = []; x = 1
for t in range(3): x *= 1 + v('L1.1.INFLASI', '', t); IDX.append(x)
IDU = []; x = 1
for t in range(3): x *= 1 + v('L1.1.NAIK_UPAH', '', t); IDU.append(x)
HKJ = [HK[t] - v('L1.1.HARI_LIBUR', '', t) for t in range(3)]
PPN = 0.11

# ---------- SDM lapis umum (K-51 s.d. K-58) ----------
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
    return gaji + thr + bonus + bp
SDM = {k: cek('L1.9.BIAYA_SDM', [sdm(k, t) for t in range(3)], idx='k=' + k) for k in K}
PENY_PABRIK = M('L1.11.PENY_TUJUAN', 'u=PABRIK'); ROU_PABRIK = M('L1.12.PENY_ROU_TUJUAN', 'u=PABRIK')
P5 = v(L3 + 'PORSI_BERSAMA_E5'); P10 = v(L3 + 'PORSI_BERSAMA_E10')

# ================= E5 =================
TI, TL = 'detik slot iklan', 'paket lisensi dan hak siar'
CA, CM, CTV, CST = 'agensi iklan dan sponsor', 'mitra lisensi dan distributor hak', 'langganan TV berbayar', 'langganan layanan streaming'
C4 = [CA, CM, CTV, CST]
TT = [TI, TL]
fisik = {TI: [v(L3 + 'DETIK_IKLAN_TERSEDIA', '', t) for t in range(3)], TL: [v(L3 + 'PAKET_LISENSI_TERSEDIA', '', t) for t in range(3)]}
tutup = {tt: [v(L3 + 'UNIT_TUTUP_E5', 't=' + tt, t) for t in range(3)] for tt in TT}
htutup = {tt: [v(L3 + 'HARI_TUTUP_E5', 't=' + tt, t) for t in range(3)] for tt in TT}
tersedia = {tt: [fisik[tt][t] - tutup[tt][t] for t in range(3)] for tt in TT}
hjual = {tt: [HK[t] - htutup[tt][t] for t in range(3)] for tt in TT}
putaran = {TI: [v(L3 + 'PUTARAN_IKLAN', '', t) for t in range(3)], TL: [1 / hjual[TL][t] for t in range(3)]}
KAP = {tt: cek('L2.E5.KAP_BULAN', [tersedia[tt][t] * hjual[tt][t] * putaran[tt][t] for t in range(3)], idx='t=' + tt) for tt in TT}
LUAS = {tt: [tersedia[tt][t] * v(L3 + 'LUAS_UNIT_E5', 't=' + tt, t) for t in range(3)] for tt in TT}
minta = {(TI, CA): [v(L3 + 'DETIK_DIPESAN', '', t) for t in range(3)], (TL, CM): [v(L3 + 'PAKET_DIPESAN', '', t) for t in range(3)]}
tarif = {(TI, CA): [v(L3 + 'TARIF_DETIK', '', t) for t in range(3)], (TL, CM): [v(L3 + 'TARIF_PAKET', '', t) for t in range(3)]}
TJ = {}; TG = {}; KOT = {}; DIS = {}; KLM = {}; NET = {}
for (tt, c), dm in minta.items():
    TJ[(tt, c)] = [dm[t] * min(1, KAP[tt][t] / dm[t]) for t in range(3)]  # satu kanal per tipe
    mt = [v(L3 + 'MIN_TAGIH_E5', f't={tt}|c={c}', t) for t in range(3)]
    TG[(tt, c)] = cek('L2.E5.TAGIH', [max(TJ[(tt, c)][t], mt[t]) for t in range(3)], idx=f't={tt}|c={c}')
    KOT[(tt, c)] = [TG[(tt, c)][t] * tarif[(tt, c)][t] for t in range(3)]
    DIS[(tt, c)] = [KOT[(tt, c)][t] * v(L3 + 'DISKON_PCT_E5', f't={tt}|c={c}', t) for t in range(3)]
    KLM[(tt, c)] = [(KOT[(tt, c)][t] - DIS[(tt, c)][t]) * v(L3 + 'KLAIM_PCT_E5', f't={tt}|c={c}', t) for t in range(3)]
    NET[(tt, c)] = cek('L2.E5.PDPT_NETO', [KOT[(tt, c)][t] - DIS[(tt, c)][t] - KLM[(tt, c)][t] for t in range(3)], idx=f't={tt}|c={c}')
TJT = {tt: [sum(TJ[k][t] for k in TJ if k[0] == tt) for t in range(3)] for tt in TT}
OKU = cek('L2.E5.OKUPANSI_TOTAL', [(TJT[TI][t] + TJT[TL][t]) / (KAP[TI][t] + KAP[TL][t]) for t in range(3)])
NETK = {c: [sum(NET[k][t] for k in NET if k[1] == c) for t in range(3)] for c in C4}
for c in C4: cek('L2.E5.PDPT_NETO_KANAL', NETK[c], idx='c=' + c)
# uang muka (kohort), deposit, aset kontrak
DIAK = {}; SMUKA = {}
for c in C4:
    tm = [v(L3 + 'TERIMA_MUKA_E5', 'c=' + c, t) for t in range(3)]; ms = [v(L3 + 'MASA_MUKA_E5', 'c=' + c, t) for t in range(3)]
    DIAK[c] = [sum(tm[j] / ms[j] for j in range(t + 1) if tm[j] and t - j < ms[j]) for t in range(3)]
    sal = s('L2.E5.SALDO_MUKA', 'c=' + c); SM = []
    for t in range(3): sal += tm[t] - DIAK[c][t]; SM.append(sal)
    SMUKA[c] = cek('L2.E5.SALDO_MUKA', SM, idx='c=' + c)
    TMK = tm
    dep = s('L2.E5.SALDO_DEPOSIT', 'c=' + c); DP = []
    for t in range(3):
        dep += v(L3 + 'DEPOSIT_TERIMA_E5', 'c=' + c, t) - v(L3 + 'DEPOSIT_KEMBALI_E5', 'c=' + c, t) - v(L3 + 'DEPOSIT_POTONG_E5', 'c=' + c, t); DP.append(dep)
    cek('L2.E5.SALDO_DEPOSIT', DP, idx='c=' + c)
    cek('L2.E5.ASET_KONTRAK', [NETK[c][t] * v(L3 + 'HARI_BELUM_TAGIH_E5', 'c=' + c, t) / HK[t] for t in range(3)], idx='c=' + c)
    pin = v('L2.E5.PORSI_INTERNAL', 'c=' + c)
    cek('L2.E5.IF_DASAR_PIUTANG', [(NETK[c][t] - DIAK[c][t]) * (1 - pin) for t in range(3)], idx='c=' + c)
    cek('L2.E5.IF_DASAR_PPN', [(NETK[c][t] - DIAK[c][t] + tm[t]) * (1 - pin) for t in range(3)], idx='c=' + c)
INTERNAL = cek('L2.E5.IF_PDPT_INTERNAL', [sum(NETK[c][t] * v('L2.E5.PORSI_INTERNAL', 'c=' + c) for c in C4) for t in range(3)])
# jam, energi
JO = {tt: [TJT[tt][t] * v('L2.E5.JAM_ORANG_UNIT', 't=' + tt) for t in range(3)] for tt in TT}
JM = {tt: [TJT[tt][t] * v('L2.E5.JAM_ALAT_UNIT', 't=' + tt) for t in range(3)] for tt in TT}
EN = {tt: [TJT[tt][t] * v('L2.E5.ENERGI_UNIT', f't={tt}|j=listrik pemancar') * v('L2.E5.HARGA_ENERGI', 'j=listrik pemancar') * IDX[t] for t in range(3)] for tt in TT}
for tt in TT: cek('L2.E5.ENERGI_T', EN[tt], idx='t=' + tt)
# pool
sJM = [JM[TI][t] + JM[TL][t] for t in range(3)]; sVO = [TJT[TI][t] + TJT[TL][t] for t in range(3)]
GL = [v('L2.E5.POOL_LISTRIK_TARIF') * sJM[t] * IDX[t] for t in range(3)]
GA = [v('L2.E5.POOL_AIR_TARIF') * sVO[t] * IDX[t] for t in range(3)]
GP = [v('L2.E5.POOL_PEML_ALAT_TARIF') * sJM[t] * IDX[t] for t in range(3)]
G5 = [('upah tidak langsung siaran', [SDM['TIDAK_LANGSUNG'][t] * P5 for t in range(3)], 'JO'),
      ('gaji staf siaran', [SDM['STAF_PABRIK'][t] * P5 for t in range(3)], 'JO'),
      ('penyusutan peralatan siaran', [(PENY_PABRIK[t] + ROU_PABRIK[t]) * P5 for t in range(3)], 'JM'),
      ('listrik pemancar', [v(L3 + 'POOL_LISTRIK_DASAR_E5') * IDX[t] for t in range(3)], 'JM'),
      ('air fasilitas siaran', [v(L3 + 'POOL_AIR_DASAR_E5') * IDX[t] for t in range(3)], 'VO'),
      ('pemeliharaan peralatan siaran', [v(L3 + 'POOL_PEML_ALAT_DASAR_E5') * IDX[t] for t in range(3)], 'JM'),
      ('pemeliharaan bangunan studio', [v(L3 + 'POOL_PEML_BANG_DASAR_E5') * IDX[t] for t in range(3)], 'LU'),
      ('kebersihan dan keamanan studio', [v(L3 + 'POOL_KEBERSIHAN_DASAR_E5') * IDX[t] for t in range(3)], 'LU'),
      ('kepatuhan dan mutu siaran', [v(L3 + 'POOL_MUTU_DASAR_E5') * IDX[t] for t in range(3)], 'VO'),
      ('asuransi siaran', [v(L3 + 'POOL_ASURANSI_DASAR_E5') * IDX[t] for t in range(3)], 'JM')]
for nm, val, b in G5: cek('L2.E5.POOL_NILAI', val, idx='g=' + nm)
FS5 = cek('L2.E5.FAKTOR_SERAP', [min(1, OKU[t] / v(L3 + 'OKUPANSI_NORMAL_E5')) for t in range(3)])
BAS = {'JO': JO, 'JM': JM, 'VO': TJT, 'LU': LUAS}
OVH5 = {tt: Z() for tt in TT}; IDLE5 = Z()
for t in range(3):
    for nm, val, b in G5:
        var = val[t] * v(L3 + 'POOL_VAR_PCT_E5', 'g=' + nm); tet = val[t] - var
        IDLE5[t] += tet - tet * FS5[t]; sb = sum(BAS[b][tt][t] for tt in TT)
        for tt in TT: OVH5[tt][t] += (var + tet * FS5[t]) * BAS[b][tt][t] / sb
    for tt in TT: OVH5[tt][t] += (GL[t] + GP[t]) * JM[tt][t] / sJM[t] + GA[t] * TJT[tt][t] / sVO[t]
cek('L2.E5.IDLE', IDLE5)
for tt in TT: cek('L2.E5.OVH_T', OVH5[tt], idx='t=' + tt)
UPAH5 = {tt: [SDM['LANGSUNG'][t] * P5 * JO[tt][t] / (JO[TI][t] + JO[TL][t]) for t in range(3)] for tt in TT}
for tt in TT: cek('L2.E5.HPP_T', [UPAH5[tt][t] + EN[tt][t] + OVH5[tt][t] for t in range(3)], idx='t=' + tt)
# konsesi
OF, OR, OB = 'hak penggunaan frekuensi siaran', 'royalti hak cipta musik', 'bagi hasil pemilik hak lisensi'
hak = s('L2.E5.SALDO_HAK', 'o=' + OF); AMH = []; SH = []; TAMBAH = []
for t in range(3):
    tb = v(L3 + 'KEWAJIBAN_KONSESI_E5', 'o=' + OF, t); a = (hak + tb) / v(L3 + 'SISA_MASA_HAK', '', t)
    hak = hak + tb - a; AMH.append(a); SH.append(hak); TAMBAH.append(tb)
cek('L2.E5.AMORT_HAK', AMH, idx='o=' + OF); cek('L2.E5.SALDO_HAK', SH, idx='o=' + OF)
lk = s('L2.E5.SALDO_LIAB_KONS', 'o=' + OF); AK = []; LK = []
for t in range(3):
    ak = lk * v(L3 + 'TARIF_AKRESI_LIAB_E5', 'o=' + OF) / 12; lk = lk + v(L3 + 'KEWAJIBAN_KONSESI_E5', 'o=' + OF, t) + ak - v(L3 + 'BAYAR_KONSESI_E5', 'o=' + OF, t)
    AK.append(ak); LK.append(lk)
cek('L2.E5.AKRESI_LIAB', AK, idx='o=' + OF); cek('L2.E5.SALDO_LIAB_KONS', LK, idx='o=' + OF)
TOTNET5 = [sum(NETK[c][t] for c in C4) for t in range(3)]
BH = {}
for o in (OR, OB):
    BH[o] = cek('L2.E5.BAGI_HASIL', [TOTNET5[t] * v(L3 + 'PCT_BAGI_E5', 'o=' + o) for t in range(3)], idx='o=' + o)
    cek('L2.E5.SALDO_UTANG_BAGI', BH[o], idx='o=' + o)
# konten
AMK = {}; PEN = {}; SKON = {}
for w in ('judul produksi sendiri', 'judul lisensi pihak ketiga'):
    sal = s('L2.E5.SALDO_KONTEN', 'w=' + w); A = []; P = []; SS = []
    for t in range(3):
        kap = v(L3 + 'KAP_KONTEN_E5', 'w=' + w, t)
        a = 0 if not ada(L3 + 'SISA_TAYANG_E5', 'w=' + w, t) else (sal + kap) * min(1, v(L3 + 'TAYANG_E5', 'w=' + w, t) / v(L3 + 'SISA_TAYANG_E5', 'w=' + w, t))
        p = 0 if not ada(L3 + 'NILAI_PULIH_E5', 'w=' + w, t) else max(0, sal + kap - a - v(L3 + 'NILAI_PULIH_E5', 'w=' + w, t))
        sal = sal + kap - a - p; A.append(a); P.append(p); SS.append(sal)
    AMK[w] = cek('L2.E5.AMORT_KONTEN', A, idx='w=' + w); PEN[w] = cek('L2.E5.PENURUNAN_KONTEN', P, idx='w=' + w); SKON[w] = cek('L2.E5.SALDO_KONTEN', SS, idx='w=' + w)
HPP5 = cek('L2.E5.IF_HPP', [sum(UPAH5[tt][t] + EN[tt][t] + OVH5[tt][t] for tt in TT) + IDLE5[t] + AMH[t] + BH[OR][t] + BH[OB][t] + sum(AMK[w][t] + PEN[w][t] for w in AMK) for t in range(3)])
cek('L2.E5.IF_OVH_TUNAI', [sum(val[t] for nm, val, b in G5[3:]) + GL[t] + GA[t] + GP[t] + EN[TI][t] + EN[TL][t] for t in range(3)])

# ================= E10 =================
OTV, OST = 'paket TV berbayar', 'paket layanan streaming'
PL = [(OTV, CTV), (OST, CST)]
def oc(o, c): return f'o={o}|c={c}'
V = 'perangkat penerima dan dekoder'
R = {}
for (o, c) in PL:
    k = oc(o, c)
    awal = s('L2.E10.PEL_AKHIR', k); muka = s('L2.E10.SALDO_MUKA', k); abt = s('L2.E10.ASET_BELUM_TAGIH', k)
    akom = s('L2.E10.ASET_KOMISI', k); bund = s('L2.E10.ASET_BUNDEL', k); akt = s('L2.E10.SALDO_AKTIVASI', k)
    rr = collections.defaultdict(Z)
    umur = v(L3 + 'UMUR_PELANGGAN_E10', 'o=' + o)
    alok = (v(L3 + 'BAYAR_PERANGKAT_E10', f'o={o}|v={V}') + v(L3 + 'KOMITMEN_KONTRAK_E10', 'o=' + o)) * v(L3 + 'SSP_PERANGKAT_E10', 'v=' + V) / (v(L3 + 'SSP_PERANGKAT_E10', 'v=' + V) + v(L3 + 'SSP_BERULANG_E10', 'o=' + o))
    for t in range(3):
        baru = v(L3 + 'PEL_BARU_E10', k, t); henti = awal * v(L3 + 'CHURN_PCT_E10', 'o=' + o, t)
        tagih = awal - henti + baru * v(L3 + 'PORSI_AKTIF_BARU_E10', 'o=' + o, t); akhir = awal + baru - henti
        tetap = tagih * v(L3 + 'ARPU_E10', k, t)
        pakai = tagih * v('L2.E10.TARIF_JENJANG', f'o={o}|t=jenjang dasar', t) * max(0, v('L2.E10.VOL_PEL', k, t))
        diskon = (tetap + pakai) * v(L3 + 'DISKON_PCT_E10', k, t)
        sla = max(0, v('L2.E10.MENIT_HENTI', 'o=' + o, t) - v('L2.E10.MENIT_TARGET', 'o=' + o, t)) * v('L2.E10.TARIF_KREDIT', 'o=' + o, t) * tagih
        unit_b = baru * v(L3 + 'PERANGKAT_BARU_E10', f'o={o}|v={V}') * v(L3 + 'PORSI_DIJUAL_E10', 'v=' + V)
        pperang = unit_b * alok; tperang = unit_b * v(L3 + 'BAYAR_PERANGKAT_E10', f'o={o}|v={V}')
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
        pung = kotor * v('L2.E10.PUNGUTAN_PCT', 'c=' + c)
        for n, val in dict(baru=baru, henti=henti, akhir=akhir, tagih=tagih, tetap=tetap, pakai=pakai, diskon=diskon, sla=sla, pperang=pperang, real=real, bund=bund_b, pakt=pakt, akt=akt_b, diakui=diakui, kedal=kedal, terima=terima, muka=muka_b, abt=abt_b, kotor=kotor, neto=neto, tagihan=tagihan, kapkom=kapkom, amkom=amkom, asetkom=akom_b, perp=perp, pung=pung).items():
            rr[n][t] = val
        awal, muka, abt, akom, bund, akt = akhir, muka_b, abt_b, akom_b, bund_b, akt_b
    R[(o, c)] = rr
    for n, idn in [('tagih', 'PEL_TAGIH'), ('akhir', 'PEL_AKHIR'), ('tetap', 'PDPT_TETAP'), ('pakai', 'PDPT_PAKAI'), ('diskon', 'DISKON'), ('sla', 'KREDIT_SLA'), ('pperang', 'PDPT_PERANGKAT'), ('real', 'REALISASI_BUNDEL'), ('bund', 'ASET_BUNDEL'), ('pakt', 'PDPT_AKTIVASI'), ('akt', 'SALDO_AKTIVASI'), ('terima', 'TERIMA_MUKA'), ('muka', 'SALDO_MUKA'), ('kedal', 'KEDALUWARSA'), ('abt', 'ASET_BELUM_TAGIH'), ('neto', 'PDPT_NETO'), ('tagihan', 'TAGIH'), ('amkom', 'AMORT_KOMISI'), ('asetkom', 'ASET_KOMISI'), ('perp', 'KOMISI_PERP'), ('pung', 'PUNGUTAN')]:
        cek('L2.E10.' + idn, rr[n], idx=k)
TAGO = {o: R[(o, c)]['tagih'] for o, c in PL}
cek('L2.E10.SALDO_PUNGUTAN', [sum(R[p]['pung'][t] for p in PL) * v('L2.E10.HARI_BAYAR_PUNGUTAN') / HK[t] for t in range(3)])
# perangkat
keb = [sum(R[p]['baru'][t] * v(L3 + 'PERANGKAT_BARU_E10', f'o={p[0]}|v={V}') for p in PL) for t in range(3)]
pj = v(L3 + 'PORSI_DIJUAL_E10', 'v=' + V); jual = [keb[t] * pj for t in range(3)]; pasang = [keb[t] * (1 - pj) for t in range(3)]
harga = [v(L3 + 'HARGA_LOKAL_E10', 'v=' + V, t) + v(L3 + 'HARGA_USD_E10', 'v=' + V, t) * v('L1.1.KURS', '', t) for t in range(3)]
stok = s('L2.E10.STOK_UNIT', 'v=' + V); srp = s('L2.E10.SALDO_PERANGKAT', 'v=' + V); HPPV = Z(); BELIV = Z(); SRP = Z()
for t in range(3):
    tgt = jual[min(t + 1, 2)] * v(L3 + 'DIO_PERANGKAT_E10', 'v=' + V) / HK[t]
    beli = max(0, jual[t] + tgt - stok); brp = beli * harga[t]; hr = (srp + brp) / (stok + beli) if stok + beli else 0
    HPPV[t] = jual[t] * hr; BELIV[t] = brp; stok = stok + beli - jual[t]; srp = srp + brp - HPPV[t]; SRP[t] = srp
cek('L2.E10.HPP_PERANGKAT', HPPV, idx='v=' + V); cek('L2.E10.SALDO_PERANGKAT', SRP, idx='v=' + V)
CAPV = [pasang[t] * v(L3 + 'HARGA_PASANG_E10', 'v=' + V) for t in range(3)]
ap = s('L2.E10.ASET_PERANGKAT', 'v=' + V); PENYV = Z()
for t in range(3): PENYV[t] = ap / v(L3 + 'UMUR_PERANGKAT_E10', 'v=' + V); ap = ap + CAPV[t] - PENYV[t]
cek('L2.E10.PENY_PERANGKAT', PENYV, idx='v=' + V); cek('L2.E10.CAPEX_PERANGKAT', CAPV, idx='v=' + V)
# tenaga teknologi
DASAR_SDM = [SDM['LANGSUNG'][t] * P10 for t in range(3)]
SDM_OPS = DASAR_SDM  # tanpa jam fase
siap = s('L2.E10.ASET_PL_SIAP'); AM = Z()
for t in range(3): AM[t] = siap / v('L2.E10.UMUR_MANFAAT'); siap -= AM[t]
cek('L2.E10.AMORT_PL', AM)
# biaya per pemakaian: transponder
BP_O = {o: [10 * v(L3 + 'PORSI_TRANSPONDER', 'o=' + o) * v(L3 + 'HARGA_BIAYA_E10', 'y=sewa transponder dan menara') for t in range(3)] for o, _ in PL}
DUK_O = {o: [TAGO[o][t] * v('L2.E10.TIKET_PER_PEL', 'o=' + o) * v('L2.E10.BIAYA_TIKET', 'o=' + o) * IDX[t] for t in range(3)] for o, _ in PL}
for o, _ in PL: cek('L2.E10.BIAYA_PAKAI_O', BP_O[o], idx='o=' + o); cek('L2.E10.BIAYA_DUKUNGAN', DUK_O[o], idx='o=' + o)
PASOK = cek('L2.E10.BIAYA_PASOKAN', [v('L2.E10.VOL_DISTRIBUSI', '', t) * v('L2.E10.BIAYA_PASOKAN_UNIT', '', t) for t in range(3)])
O = [OTV, OST]
JOo = {o: [v(L3 + 'JAM_ORANG_PLAN_E10', 'o=' + o, t) for t in range(3)] for o in O}
JMo = {o: [v(L3 + 'JAM_MESIN_PLAN_E10', 'o=' + o, t) for t in range(3)] for o in O}
GPD = [v('L2.E10.POOL_PUSAT_DATA_TARIF') * sum(JMo[o][t] for o in O) * IDX[t] for t in range(3)]
GPP = [v('L2.E10.POOL_PEML_PLATFORM_TARIF') * sum(TAGO[o][t] for o in O) * IDX[t] for t in range(3)]
G10 = [('biaya SDM operasi platform', SDM_OPS, 'JO'),
       ('upah tidak langsung platform', [SDM['TIDAK_LANGSUNG'][t] * P10 for t in range(3)], 'JO'),
       ('gaji staf platform', [SDM['STAF_PABRIK'][t] * P10 for t in range(3)], 'JO'),
       ('penyusutan fasilitas platform', [(PENY_PABRIK[t] + ROU_PABRIK[t]) * P10 for t in range(3)], 'JM'),
       ('pusat data dan distribusi digital', [v(L3 + 'POOL_PUSAT_DATA_DASAR_E10') * IDX[t] for t in range(3)], 'JM'),
       ('keamanan siber', [v(L3 + 'POOL_KEAMANAN_DASAR_E10') * IDX[t] for t in range(3)], 'JO'),
       ('pemeliharaan platform', [v(L3 + 'POOL_PEML_PLATFORM_DASAR_E10') * IDX[t] for t in range(3)], 'PT'),
       ('asuransi platform', [v(L3 + 'POOL_ASURANSI_DASAR_E10') * IDX[t] for t in range(3)], 'JM')]
for nm, val, b in G10: cek('L2.E10.POOL_NILAI', val, idx='g=' + nm)
BEBAN = [sum(TAGO[o][t] * v('L2.E10.MUATAN_PEL', 'o=' + o) for o in O) for t in range(3)]
UT = cek('L2.E10.UTIL_PENENTU', [BEBAN[t] / v('L2.E10.KAP_JARINGAN', 'w=platform siaran dan streaming', t) for t in range(3)])
FS10 = cek('L2.E10.FAKTOR_SERAP', [min(1, UT[t] / v(L3 + 'KAP_NORMAL_E10')) for t in range(3)])
OVH10 = {o: Z() for o in O}; IDLE10 = Z()
for t in range(3):
    for nm, val, b in G10:
        var = val[t] * v(L3 + 'POOL_VAR_PCT_E10', 'g=' + nm); tet = val[t] - var
        IDLE10[t] += tet - tet * FS10[t]
        bas = {o: (JOo if b == 'JO' else JMo)[o][t] if b != 'PT' else TAGO[o][t] for o in O}; sb = sum(bas.values())
        for o in O: OVH10[o][t] += (var + tet * FS10[t]) * bas[o] / sb
    for o in O: OVH10[o][t] += GPD[t] * JMo[o][t] / sum(JMo[x][t] for x in O) + GPP[t] * TAGO[o][t] / sum(TAGO[x][t] for x in O)
cek('L2.E10.IDLE', IDLE10)
for o in O: cek('L2.E10.OVH_PLAN', OVH10[o], idx='o=' + o)
gar = {o: [R[(o, c)]['pperang'][t] * v('L2.E10.GARANSI_PCT', 'o=' + o) for t in range(3)] for o, c in PL}
sg = s('L2.E10.SALDO_GARANSI'); SG = Z()
for t in range(3): sg = sg + sum(gar[o][t] for o in O) - sg * v('L2.E10.PORSI_SELESAI_GARANSI'); SG[t] = sg
cek('L2.E10.SALDO_GARANSI', SG)
RUGI = [v('L2.E10.BEBAN_RUGI_KONTRAK', '', t) for t in range(3)]
HPPO = {o: [BP_O[o][t] + DUK_O[o][t] + OVH10[o][t] + R[(o, c)]['pung'][t] + gar[o][t] for t in range(3)] for o, c in PL}
for o in O: cek('L2.E10.HPP_O', HPPO[o], idx='o=' + o)
HPP10 = cek('L2.E10.IF_HPP', [sum(HPPO[o][t] for o in O) + HPPV[t] + PASOK[t] + AM[t] + PENYV[t] + IDLE10[t] + RUGI[t] for t in range(3)])
NETO10 = [sum(R[p]['neto'][t] for p in PL) for t in range(3)]
# lapis umum: pendapatan dan beban pokok
PEND = cek('L1.15.PENDAPATAN', [TOTNET5[t] + NETO10[t] - INTERNAL[t] for t in range(3)])
cek('L1.15.HPP', [HPP5[t] + HPP10[t] - INTERNAL[t] for t in range(3)])
cek('L2.IF.BELI', [BELIV[t] + PASOK[t] for t in range(3)])
cek('L2.IF.DASAR_PPN_MASUKAN', [sum(v(L3 + 'KAP_KONTEN_E5', 'w=' + w, t) for w in AMK) + CAPV[t] for t in range(3)])
cek('L2.IF.CAPEX_LAIN', [TAMBAH[t] + CAPV[t] for t in range(3)])
cek('L2.IF.PENY_LAIN', [AMH[t] + AM[t] + PENYV[t] for t in range(3)])
cek('L2.IF.BEBAN_KEUANGAN', AK)
cek('L2.IF.SDM_DISERAP', [(P5 + P10) * (SDM['LANGSUNG'][t] + SDM['TIDAK_LANGSUNG'][t] + SDM['STAF_PABRIK'][t] + PENY_PABRIK[t] + ROU_PABRIK[t]) for t in range(3)])

# lapis umum yang dipengaruhi engine
OVHT5 = [sum(val[t] for nm, val, b in G5[3:]) + GL[t] + GA[t] + GP[t] + EN[TI][t] + EN[TL][t] for t in range(3)]
OVHT10 = [GPD[t] + GPP[t] + sum(val[t] for nm, val, b in G10[4:]) + sum(BP_O[o][t] + DUK_O[o][t] for o in O) for t in range(3)]
cek('L2.IF.OVH_TUNAI', [OVHT5[t] + OVHT10[t] for t in range(3)])
JUALENG = [v('L2.E5.BEBAN_JUAL_LAIN', 'c=' + CA, t) + sum(R[p]['amkom'][t] + R[p]['perp'][t] for p in PL) for t in range(3)]
cek('L2.IF.BEBAN_JUAL_ENGINE', JUALENG)
UMUM_TUNAI = M('L1.10.TOTAL_TUNAI')
DBL = cek('L1.13.DASAR_BELI_LAIN', [UMUM_TUNAI[t] + OVHT5[t] + OVHT10[t] + v('L1.8.PROMOSI_DASAR', '', t) * IDX[t] + v('L2.E5.BEBAN_JUAL_LAIN', 'c=' + CA, t) + sum(R[p]['perp'][t] for p in PL) for t in range(3)])
KAPK = [sum(v(L3 + 'KAP_KONTEN_E5', 'w=' + w, t) for w in AMK) for t in range(3)]
CAPREG = [sum(v('L1.11.CAPEX', 'a=' + a, t) for a in ['peralatan siaran baru']) for t in range(3)]
cek('L1.13.PPN_MASUKAN', [(BELIV[t] + PASOK[t] - INTERNAL[t] + DBL[t] + CAPREG[t] + KAPK[t] + CAPV[t]) * PPN * 0.9 for t in range(3)])
cek('L1.14.UTANG_BAHAN', [(BELIV[t] + PASOK[t] - INTERNAL[t]) * (1 + PPN * 0.9) * 30 / HK[t] for t in range(3)])
cek('L1.14.UTANG_LAIN', [DBL[t] * (1 + PPN * 0.9) * 30 / HK[t] for t in range(3)])
cek('L1.12.AKRUAL', [(UMUM_TUNAI[t] + OVHT5[t] + OVHT10[t]) * 6 / HK[t] for t in range(3)])
SDEP = M('L2.E5.SALDO_DEPOSIT', 'c=' + CA)
cek('L2.IF.LIAB_OPS_LAIN', [SMUKA[CA][t] + SDEP[t] + BH[OR][t] + BH[OB][t] + LK[t] + sum(R[p]['muka'][t] + R[p]['akt'][t] for p in PL) + M('L2.E10.SALDO_PUNGUTAN')[t] + SG[t] + M('L2.E10.PROVISI_RUGI')[t] for t in range(3)])
cek('L2.IF.ASET_OPS_LAIN', [M('L2.E5.ASET_KONTRAK', 'c=' + CA)[t] + sum(SKON[w][t] for w in SKON) + sum(R[p]['abt'][t] + R[p]['bund'][t] + R[p]['asetkom'][t] for p in PL) for t in range(3)])
cek('L2.IF.ASET_TETAP_LAIN', [SH[t] + M('L2.E10.ASET_PL_SIAP')[t] + M('L2.E10.ASET_PERANGKAT', 'v=' + V)[t] for t in range(3)])
cek('L2.IF.PL_LAIN', [v(L3 + 'DEPOSIT_POTONG_E5', 'c=' + CA, t) for t in range(3)])
cek('L1.15.AK_INVESTASI', [M('L1.11.KAS_LEPAS', 'a=kendaraan operasional')[t] - CAPREG[t] - TAMBAH[t] - CAPV[t] for t in range(3)])

DPPN = {CA: [NETK[CA][t] - DIAK[CA][t] + v(L3 + 'TERIMA_MUKA_E5', 'c=' + CA, t) for t in range(3)],
        CM: [NETK[CM][t] * (1 - v('L2.E5.PORSI_INTERNAL', 'c=' + CM)) for t in range(3)],
        CTV: [R[(OTV, CTV)]['tagihan'][t] + R[(OTV, CTV)]['terima'][t] for t in range(3)],
        CST: [R[(OST, CST)]['tagihan'][t] + R[(OST, CST)]['terima'][t] for t in range(3)]}
cek('L1.13.PPN_KELUARAN', [sum(DPPN[c][t] for c in C4) * PPN for t in range(3)])
DPIU = {CA: [NETK[CA][t] - DIAK[CA][t] for t in range(3)], CM: DPPN[CM], CTV: R[(OTV, CTV)]['tagihan'], CST: R[(OST, CST)]['tagihan']}
for c in C4: cek('L1.14.PIUTANG', [DPIU[c][t] * (1 + PPN) * v('L1.14.DSO', 'c=' + c) / HK[t] for t in range(3)], idx='c=' + c)
cek('L1.15.PENY_TOTAL', [sum(M('L1.11.PENY', 'a=' + a)[t] for a in ['menara dan pemancar', 'peralatan studio dan master control', 'peralatan siaran baru', 'kendaraan operasional', 'peralatan kantor']) + M('L1.12.PENY_ROU', 'l=gedung studio sewa')[t] + AMH[t] + AM[t] + PENYV[t] for t in range(3)])
cek('L1.15.KEUANGAN', [M('L1.12.BUNGA', 'f=kredit investasi')[t] + M('L1.12.BUNGA', 'f=rekening koran')[t] + M('L1.12.BUNGA_SEWA', 'l=gedung studio sewa')[t] + AK[t] - v('L1.15.PDPT_BUNGA', '', t) for t in range(3)])
cek('L1.15.LAIN', [M('L1.11.LABA_JUAL', 'a=kendaraan operasional')[t] + v('L1.15.LAIN_LAIN', '', t) - v('L1.12.PROVISI_BEBAN', '', t) + v(L3 + 'DEPOSIT_POTONG_E5', 'c=' + CA, t) for t in range(3)])
if __name__ == '__main__':
    print('E5 pendapatan neto', [round(x) for x in TOTNET5], 'HPP', [round(x) for x in HPP5])
    print('E10 pendapatan neto', [round(x) for x in NETO10], 'HPP', [round(x) for x in HPP10], 'internal', INTERNAL)
    print('pemeriksaan:', n_cek[0], 'baris')
    print('\n'.join(ok) if ok else 'SEMUA COCOK')
