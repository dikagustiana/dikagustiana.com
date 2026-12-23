"""Hitung tangan E10 (dan potongan E12 serta lapis umum yang perlu) menurut KEBIJAKAN OPS-73 bagian B-E, dari masukan/ apa adanya.
Dibandingkan dengan keluaran mesin sesudah revisi 10 (wb.py). Tujuan: membuktikan kebijakan cukup dan tidak ambigu. Mesin tidak dijalankan."""
import csv, sys
sys.path.insert(0, '/home/claude/backtest/OPS-73/tertutup')
from wb import W
D = '/home/claude/backtest/OPS-73/masukan/'
BLN = ['2027-01', '2027-02', '2027-03']; HK = [31, 28, 31]
I = {}
for r in csv.DictReader(open(D + 'isian.csv', encoding='utf-8')):
    I.setdefault((r['id'], r['indeks']), {})[r['periode']] = r['nilai']
def v(i, idx='', t=0, teks=False):
    d = I.get((i, idx), {}); x = d.get(BLN[t], d.get('*', ''))
    return x if teks else (float(x) if x != '' else 0.0)
S = {(r['id'], r['indeks']): float(r['nilai']) for r in csv.DictReader(open(D + 'saldo_awal.csv', encoding='utf-8'))}
def s(i, idx=''): return S.get((i, idx), 0.0)
L3 = 'L3.OPS73.'
OB, OT, OG = 'langganan konsumen bulanan', 'langganan konsumen tahunan prabayar', 'pengguna gratis dengan iklan'
CL, CI = 'langganan konsumen', 'iklan tayang'
PL = [(OB, CL), (OT, CL), (OG, CI)]
def oc(o, c): return f'o={o}|c={c}'
infl = [v('L1.1.INFLASI', '', t) for t in range(3)]
IDX = []; x = 1
for t in range(3): x *= 1 + infl[t]; IDX.append(x)
naik = [v('L1.1.NAIK_UPAH', '', t) for t in range(3)]
IDU = []; x = 1
for t in range(3): x *= 1 + naik[t]; IDU.append(x)
HKJ = [HK[t] - v('L1.1.HARI_LIBUR', '', t) for t in range(3)]

ok = []; 
def cek(nama, hit, ref, tol=0.5):
    for t in range(3):
        if abs(hit[t] - ref[t]) > max(tol, 1e-9 * abs(ref[t])):
            ok.append(f'BEDA {nama} bulan {t+1}: tangan {hit[t]:.4f} workbook {ref[t]:.4f}')
    return hit

# ---------- SDM lapis umum (K-51 s.d. K-58) untuk biaya bersama ----------
K = ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK', 'JUAL', 'UMUM']
def sdm(k, t, upah_harian):
    hc = v('L1.9.HC_DASAR', 'k=' + k, t)
    dasar = (v('L1.9.GAJI_POKOK', 'k=' + k, t) + v('L1.9.TUNJANGAN', 'k=' + k, t)) * IDU[t]
    gaji = hc * dasar * (1 + v('L1.9.LEMBUR_PCT', 'k=' + k, t))
    thr = hc * dasar * v('L1.9.FAKTOR_THR', 'k=' + k, t) / 12
    bonus = hc * dasar * v('L1.9.FAKTOR_BONUS', 'k=' + k, t) / 12
    bp = 0
    for tar, bat in [('TARIF_KES', 'BATAS_KES'), ('TARIF_JHT', 'BATAS_JHT'), ('TARIF_JKK', 'BATAS_JKK'), ('TARIF_JKM', 'BATAS_JKM'), ('TARIF_JP', 'BATAS_JP')]:
        b = v('L1.9.' + bat, '', t); bp += hc * (min(dasar, b) if b else dasar) * v('L1.9.' + tar, '', t)
    return gaji + (upah_harian if k == 'LANGSUNG' else 0) + thr + bonus + bp
# upah harian E12 (K-52)
UPAH12 = [v('L2.E12.HC_HARIAN', '', t) * v('L2.E12.JAM_KERJA_ORANG', '', t) * HKJ[t] * v('L1.9.TARIF_JAM_HARIAN', '', t) * IDU[t] for t in range(3)]
SDM = {k: [sdm(k, t, UPAH12[t]) for t in range(3)] for k in K}
for k in K: cek('BIAYA_SDM ' + k, SDM[k], W('L1.9.BIAYA_SDM', 'k=' + k))
PENY_PABRIK = W('L1.11.PENY_TUJUAN', 'u=PABRIK'); ROU_PABRIK = W('L1.12.PENY_ROU_TUJUAN', 'u=PABRIK')
P10 = v(L3 + 'PORSI_BERSAMA_E10'); P12 = v(L3 + 'PORSI_BERSAMA_E12')

# ---------- E10 pelanggan dan pendapatan ----------
R = {}
for (o, c) in PL:
    k = oc(o, c); awal = s('L2.E10.PEL_AKHIR', k); arpu_awal = s('L2.E10.ARPU_BP', k)
    muka = s('L2.E10.SALDO_MUKA', k); abt = s('L2.E10.ASET_BELUM_TAGIH', k); akom = s('L2.E10.ASET_KOMISI', k)
    rr = {n: [0.0] * 3 for n in ['baru', 'henti', 'akhir', 'tagih', 'tetap', 'pakai', 'diskon', 'sla', 'berulang', 'diakui', 'kedal', 'target', 'terima', 'muka', 'pasca', 'abt', 'kotor', 'neto', 'tagihan', 'kapkom', 'amkom', 'asetkom', 'perp', 'volt']}
    for t in range(3):
        baru = v(L3 + 'PEL_BARU_E10', k, t); henti = awal * v(L3 + 'CHURN_PCT_E10', 'o=' + o, t)
        tagih = awal - henti + baru * v(L3 + 'PORSI_AKTIF_BARU_E10', 'o=' + o, t); akhir = awal + baru - henti
        arpu = v(L3 + 'ARPU_E10', k, t)
        vol = v(L3 + 'VOL_PEL_E10', k, t); tarif = 0
        for j in ['jenjang tayang dasar', 'jenjang tayang volume']:
            kk = f'o={o}|t={j}'; ba = I.get((L3 + 'BATAS_ATAS_E10', kk)); ba = None if ba is None else float(v(L3 + 'BATAS_ATAS_E10', kk, t))
            m = vol if ba is None else min(vol, ba)
            tarif += v(L3 + 'TARIF_JENJANG_E10', kk, t) * max(0, m - v(L3 + 'BATAS_BAWAH_E10', kk, t))
        tetap = tagih * arpu; pakai = tagih * tarif
        diskon = (tetap + pakai) * v(L3 + 'DISKON_PCT_E10', k, t)
        sla = max(0, v(L3 + 'MENIT_HENTI_E10', 'o=' + o, t) - v(L3 + 'MENIT_TARGET_E10', 'o=' + o, t)) * v(L3 + 'TARIF_KREDIT_E10', 'o=' + o, t) * tagih
        berulang = tetap + pakai - diskon - sla
        pp = v(L3 + 'PORSI_PRABAYAR_E10', 'o=' + o, t)
        diakui = berulang * pp; kedal = muka * v(L3 + 'PORSI_KEDALUWARSA_E10', 'o=' + o, t)
        target = diakui * v(L3 + 'HARI_MUKA_E10', 'o=' + o, t) / HK[t]
        terima = max(0, target - muka + diakui + kedal); muka_b = muka + terima - diakui - kedal
        pasca = berulang * (1 - pp); abt_b = pasca * v(L3 + 'HARI_BELUM_TAGIH_E10', 'o=' + o, t) / HK[t]
        kotor = tetap + pakai + kedal; neto = kotor - diskon - sla
        tagihan = neto - diakui - kedal - (abt_b - abt)
        umur = v(L3 + 'UMUR_PELANGGAN_E10', 'o=' + o, t)
        kapkom = baru * v('L2.E10.KOMISI_UNIT', k, t); amkom = akom / umur; akom_b = akom + kapkom - amkom
        perp = awal * v('L2.E10.PORSI_PERPANJANG', 'o=' + o, t) * v('L2.E10.KOMISI_PERP_UNIT', 'o=' + o, t)
        for n, val in [('baru', baru), ('henti', henti), ('akhir', akhir), ('tagih', tagih), ('tetap', tetap), ('pakai', pakai), ('diskon', diskon), ('sla', sla), ('berulang', berulang), ('diakui', diakui), ('kedal', kedal), ('target', target), ('terima', terima), ('muka', muka_b), ('pasca', pasca), ('abt', abt_b), ('kotor', kotor), ('neto', neto), ('tagihan', tagihan), ('kapkom', kapkom), ('amkom', amkom), ('asetkom', akom_b), ('perp', perp), ('volt', tagih * vol)]:
            rr[n][t] = val
        awal, muka, abt, akom = akhir, muka_b, abt_b, akom_b
    R[(o, c)] = rr
    for n, idn in [('tagih', 'PEL_TAGIH'), ('akhir', 'PEL_AKHIR'), ('tetap', 'PDPT_TETAP'), ('pakai', 'PDPT_PAKAI'), ('diskon', 'DISKON'), ('sla', 'KREDIT_SLA'), ('terima', 'TERIMA_MUKA'), ('muka', 'SALDO_MUKA'), ('kedal', 'KEDALUWARSA'), ('abt', 'ASET_BELUM_TAGIH'), ('neto', 'PDPT_NETO'), ('tagihan', 'TAGIH'), ('amkom', 'AMORT_KOMISI'), ('asetkom', 'ASET_KOMISI'), ('perp', 'KOMISI_PERP')]:
        cek(f'{idn} {o}', rr[n], W('L2.E10.' + idn, k))
def tot(n, plan=None): return [sum(R[p][n][t] for p in PL if plan is None or p[0] == plan) for t in range(3)]
TAGIH_O = {o: tot('tagih', o) for o, _ in PL}
# ---------- E10 tenaga teknologi (K-?) ----------
DASAR_SDM = [SDM['LANGSUNG'][t] * P10 for t in range(3)]
cek('DASAR_SDM', DASAR_SDM, W('L2.E10.DASAR_SDM'))
FASE = ['riset', 'pengembangan', 'pemeliharaan']
JAMF = {h: [v(L3 + 'JAM_FASE_E10', 'h=' + h, t) for t in range(3)] for h in FASE}
JOP = [v(L3 + 'JAM_OPERASI_E10', '', t) for t in range(3)]
BJAM = [DASAR_SDM[t] / (JOP[t] + sum(JAMF[h][t] for h in FASE)) for t in range(3)]
KAP = [sum(JAMF[h][t] * BJAM[t] * v(L3 + 'PORSI_KAPITAL_E10', 'h=' + h, t) for h in FASE) for t in range(3)]
RD = [sum(JAMF[h][t] * BJAM[t] * (1 - v(L3 + 'PORSI_KAPITAL_E10', 'h=' + h, t)) for h in FASE) for t in range(3)]
SDM_OPS = [DASAR_SDM[t] - KAP[t] - RD[t] for t in range(3)]
cek('KAPITAL_TOTAL', KAP, W('L2.E10.KAPITAL_TOTAL')); cek('RD_TOTAL', RD, W('L2.E10.RD_TOTAL'))
dev, siap = s('L2.E10.ASET_PL_DEV'), s('L2.E10.ASET_PL_SIAP'); AM = []; DEV = []; SIAP = []; RIL = []
for t in range(3):
    ril = (dev + KAP[t]) * v(L3 + 'PORSI_RILIS_E10', '', t); am = siap / v(L3 + 'UMUR_MANFAAT_E10', '', t)
    dev = dev + KAP[t] - ril; siap = siap + ril - am; AM.append(am); DEV.append(dev); SIAP.append(siap); RIL.append(ril)
cek('AMORT_PL', AM, W('L2.E10.AMORT_PL')); cek('ASET_PL_DEV', DEV, W('L2.E10.ASET_PL_DEV')); cek('ASET_PL_SIAP', SIAP, W('L2.E10.ASET_PL_SIAP'))
# ---------- biaya per pemakaian, dukungan, pasokan ----------
Y = ['hosting dan cloud', 'verifikasi akun', 'moderasi dan keamanan konten']
BP_O = {o: [TAGIH_O[o][t] * sum(v(L3 + 'PAKAI_BIAYA_E10', f'o={o}|y={y}', t) * v(L3 + 'HARGA_BIAYA_E10', 'y=' + y, t) for y in Y) for t in range(3)] for o, _ in PL}
DUK_O = {o: [TAGIH_O[o][t] * v(L3 + 'TIKET_PER_PEL_E10', 'o=' + o, t) * v(L3 + 'BIAYA_TIKET_E10', 'o=' + o, t) * IDX[t] for t in range(3)] for o, _ in PL}
for o, _ in PL: cek('BIAYA_PAKAI_O ' + o, BP_O[o], W('L2.E10.BIAYA_PAKAI_O', 'o=' + o)); cek('BIAYA_DUKUNGAN ' + o, DUK_O[o], W('L2.E10.BIAYA_DUKUNGAN', 'o=' + o))
PASOK = [v('L2.E10.VOL_DISTRIBUSI', '', t) * v('L2.E10.BIAYA_PASOKAN_UNIT', '', t) for t in range(3)]
# ---------- pool (K-?) ----------
O = [OB, OT, OG]
JO = {o: [v(L3 + 'JAM_ORANG_PLAN_E10', 'o=' + o, t) for t in range(3)] for o in O}
JM = {o: [v(L3 + 'JAM_MESIN_PLAN_E10', 'o=' + o, t) for t in range(3)] for o in O}
GERAK_PD = [v('L2.E10.POOL_PUSAT_DATA_TARIF', '', t) * sum(JM[o][t] for o in O) * IDX[t] for t in range(3)]
GERAK_PP = [v('L2.E10.POOL_PEML_PLATFORM_TARIF', '', t) * sum(TAGIH_O[o][t] for o in O) * IDX[t] for t in range(3)]
G = [('biaya SDM operasi layanan', SDM_OPS, 'JO'),
     ('upah tidak langsung', [SDM['TIDAK_LANGSUNG'][t] * P10 for t in range(3)], 'JO'),
     ('gaji staf layanan', [SDM['STAF_PABRIK'][t] * P10 for t in range(3)], 'JO'),
     ('penyusutan fasilitas layanan', [(PENY_PABRIK[t] + ROU_PABRIK[t]) * P10 for t in range(3)], 'JM'),
     ('pusat data dan kolokasi', [v(L3 + 'POOL_PUSAT_DATA_DASAR_E10', '', t) * IDX[t] for t in range(3)], 'JM'),
     ('keamanan siber dan kepatuhan', [v(L3 + 'POOL_KEAMANAN_DASAR_E10', '', t) * IDX[t] for t in range(3)], 'JO'),
     ('pemeliharaan platform dan jaringan', [v(L3 + 'POOL_PEML_PLATFORM_DASAR_E10', '', t) * IDX[t] for t in range(3)], 'PT'),
     ('asuransi layanan dan tanggung gugat', [v(L3 + 'POOL_ASURANSI_DASAR_E10', '', t) * IDX[t] for t in range(3)], 'JM')]
for nm, val, b in G: cek('POOL_NILAI ' + nm, val, W('L2.E10.POOL_NILAI', 'g=' + nm))
BEBAN_W = [sum(TAGIH_O[o][t] * v(L3 + 'MUATAN_PEL_E10', 'o=' + o, t) * v(L3 + 'PORSI_SEGMEN_E10', f'o={o}|w=kapasitas komputasi dan penyimpanan', t) for o in O) for t in range(3)]
UTIL = [BEBAN_W[t] / v(L3 + 'KAP_JARINGAN_E10', 'w=kapasitas komputasi dan penyimpanan', t) for t in range(3)]
FS = [min(1, UTIL[t] / v(L3 + 'KAP_NORMAL_E10', '', t)) for t in range(3)]
cek('FAKTOR_SERAP', FS, W('L2.E10.FAKTOR_SERAP'), 1e-12)
OVH = {o: [0.0] * 3 for o in O}; IDLE = [0.0] * 3
for t in range(3):
    for nm, val, b in G:
        var = val[t] * v(L3 + 'POOL_VAR_PCT_E10', 'g=' + nm, t); tet = val[t] - var
        IDLE[t] += tet - tet * FS[t]
        bas = {o: (JO if b == 'JO' else JM)[o][t] if b != 'PT' else TAGIH_O[o][t] for o in O}; sb = sum(bas.values())
        for o in O: OVH[o][t] += (var + tet * FS[t]) * bas[o] / sb
    sjm = sum(JM[o][t] for o in O); spt = sum(TAGIH_O[o][t] for o in O)
    for o in O: OVH[o][t] += GERAK_PD[t] * JM[o][t] / sjm + GERAK_PP[t] * TAGIH_O[o][t] / spt
cek('IDLE', IDLE, W('L2.E10.IDLE'))
for o in O: cek('OVH_PLAN ' + o, OVH[o], W('L2.E10.OVH_PLAN', 'o=' + o))
RUGI = [v('L2.E10.BEBAN_RUGI_KONTRAK', '', t) for t in range(3)]
HPP10 = [sum(BP_O[o][t] + DUK_O[o][t] + OVH[o][t] for o in O) + PASOK[t] + AM[t] + IDLE[t] + RUGI[t] for t in range(3)]
for o in O: cek('HPP_O ' + o, [BP_O[o][t] + DUK_O[o][t] + OVH[o][t] for t in range(3)], W('L2.E10.HPP_O', 'o=' + o))
NETO10 = tot('neto')
print('E10 pendapatan', [round(x) for x in NETO10], 'HPP', [round(x) for x in HPP10], 'pasokan', PASOK)
print('\n'.join(ok) if ok else 'SEMUA COCOK')
