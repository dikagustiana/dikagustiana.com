"""Masukan REKAAN PRD-21 (pabrik garmen dan kain rekaan: garmen FOB atasan dan bawahan, jasa jahit CMT, kain jadi rajut dan celup),
tiga bulan BP Jan-Mar 2027.

Pakai: python3 tulis_masukan.py [folder keluaran]   (baku: /home/claude/backtest/PRD-21/masukan)
Lapis umum berangkat dari masukan PRD-03/PRD-17 (struktur sama, besaran disesuaikan). Isian engine dan lapis khusus ditulis baru.
Isian ditaruh di lapis paling khusus: sel engine yang punya pengisi lapis 3 (masuk_ke) tidak diisi langsung.
Semua angka REKAAN. Tanpa nama perusahaan, orang, merek, atau kota.
"""
import csv, os, sys
from fractions import Fraction as F

OUT = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/backtest/PRD-21/masukan'
os.makedirs(OUT, exist_ok=True)
T = ['2027-01', '2027-02', '2027-03']
HARI = {'2027-01': 31, '2027-02': 28, '2027-03': 31}
K3, E = 'L3.PRD21.', 'L2.E2.'


def W(nama, kepala, baris):
    with open(os.path.join(OUT, nama), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(kepala); w.writerows(baris)


def num(v):
    if isinstance(v, str): return v
    v = F(str(v)) if isinstance(v, float) else F(v)
    if v.denominator == 1: return str(v.numerator)
    return f'{float(v):.12f}'.rstrip('0').rstrip('.')


ix = lambda **kw: '|'.join(f'{k}={v}' for k, v in kw.items())

# ---------------------------------------------------------------- anggota
P = ['garmen FOB atasan', 'garmen FOB bawahan', 'garmen CMT', 'kain jadi']
ATS, BWH, CMT, KJ = P
GAR = (ATS, BWH, CMT)
C = ['pembeli merek FOB', 'pembeli CMT', 'distributor kain', 'ritel dan daring']
FOB, PCM, DKN, RTL = C
S = ['potong', 'jahit', 'washing dan finishing', 'tenun atau rajut', 'celup kain', 'uji dan kemas']   # urutan hulu ke hilir
PTG, JHT, WSH, TNN, CLP, KMS = S
GRUP = {s: ('JAHIT' if s == JHT else 'LAIN') for s in S}
BASIS_UPAH = {PTG: 'JAM', JHT: 'BULANAN', WSH: 'BULANAN', TNN: 'BULANAN', CLP: 'BULANAN', KMS: 'BORONG'}
M = ['kain utama', 'benang', 'aksesori', 'zat warna dan kimia', 'karton dan kemasan']
KU, BNG, AKS, KIM, KRT = M
BASIS_PAKAI = {KU: 'MASUK', BNG: 'MASUK', AKS: 'BAGUS', KIM: 'PROSES', KRT: 'BAGUS'}
J = ['listrik', 'gas', 'uap']
G = ['SDM tidak langsung', 'staf pabrik', 'penyusutan pabrik', 'listrik pabrik', 'air dan utilitas', 'pemeliharaan mesin', 'pemeliharaan bangunan',
     'rumah tangga pabrik', 'mutu dan sanitasi', 'asuransi pabrik']
KLP = ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK', 'JUAL', 'UMUM']
DEPT = 'keuangan dan umum'
# aset: tujuan, umur bulan, tgl perolehan, harga awal, akum awal, nilai sisa
AS = {
 'mesin jahit dan potong': ('PABRIK', 96, '2023-01', 3000000000, 1500000000, 0),
 'mesin rajut dan celup': ('PABRIK', 120, '2021-01', 4800000000, 2880000000, 0),
 'mesin stenter baru': ('PABRIK', 96, None, 0, 0, 50000000),
 'kendaraan distribusi': ('JUAL', 96, '2023-01', 360000000, 144000000, 72000000),
 'peralatan kantor': ('UMUM', 36, '2025-07', 48000000, 24000000, 0),
}
SEWA = 'gudang barang jadi'

ang = [['p', 'E2', p, ''] for p in P] + [['c', 'E2', c, ''] for c in C]
ang += [['s', 'E2', s, f'{K3}GRUP_STASIUN={GRUP[s]};{K3}BASIS_UPAH_L3={BASIS_UPAH[s]}'] for s in S]
ang += [['m', 'E2', m, ''] for m in M]
ang += [['j', 'E2', j, ''] for j in J] + [['g', 'E2', g, ''] for g in G]
ang += [['k', 'L1', k, ''] for k in KLP] + [['u', 'L1', u, ''] for u in ('PABRIK', 'JUAL', 'UMUM')] + [['d', 'L1', DEPT, '']]
for a, v in AS.items(): ang.append(['a', 'L1', a, f'L1.11.TUJUAN={v[0]}'])
ang += [['l', 'L1', SEWA, 'L1.12.TUJUAN_SEWA=PABRIK'], ['f', 'L1', 'kredit investasi', 'L1.12.JENIS=BERJANGKA'], ['f', 'L1', 'rekening koran', 'L1.12.JENIS=REVOLVER']]
W('anggota.csv', ['dimensi', 'lingkup', 'anggota', 'atribut'], ang)
W('periode.csv', ['periode', 'hari_kalender', 'status'], [[t, HARI[t], 'BP'] for t in T])

IS = []
def add(i, idx, per, v): IS.append([i, idx, per, num(v)])
def bulanan(i, idx, vs):
    if len(set(vs)) == 1: add(i, idx, '*', vs[0])
    else:
        for t, v in zip(T, vs): add(i, idx, t, v)

# ---------------------------------------------------------------- lapis umum: kalender, indeks
add('L1.1.STATUS', '', '*', 'BP')
for t, v in zip(T, (6, 5, 8)): add('L1.1.HARI_LIBUR', '', t, v)      # Maret: libur hari raya dan cuti bersama
for t in T: add('L1.1.INFLASI', '', t, 0.003)
add('L1.1.NAIK_UPAH', '', '2027-01', 0.065)

# ---------------------------------------------------------------- penjualan
VOL = {  # p -> total per bulan; porsi kanal. Februari sepi pesanan, Maret pesanan menjelang hari raya
# Maret garmen tidak lagi dijaga di bawah jam orang shift dasar jahit (dulu 23.500 / 14.000 / 17.000, utilisasi jahit 110%):
# CEK_JAM_ORANG kini menghitung operator shift cadangan yang dibuka (JAM_ORANG_EFEKTIF, BP-SKEMA §15; dicabut Des 2026, gelombang kedua)
 ATS: ((20000, 14500, 25500), {FOB: .85, RTL: .15}),
 BWH: ((12000, 8800, 15500), {FOB: .85, RTL: .15}),
 CMT: ((15000, 11000, 18500), {PCM: 1}),
 KJ: ((60000, 52000, 66000), {DKN: .8, RTL: .2}),
}
for p, (tot, porsi) in VOL.items():                           # engine tanpa pengisi lapis 3
    for c, q in porsi.items(): bulanan(E + 'VOL_JUAL', ix(p=p, c=c), [round(v * q) for v in tot])
# harga FOB atau ongkos jahit CMT (lapis 3 -> L2.E2.HARGA). Hanya pasangan p,c yang berpenjualan; KLAIM_CMT kini dijaga
# JIKA(HARGA_BP, ..) (BP-SKEMA §13), jadi pasangan tanpa penjualan tidak perlu harga pengganjal lagi (dicabut Des 2026).
HRG = {ATS: {FOB: 74000, RTL: 98000}, BWH: {FOB: 108000, RTL: 139000}, CMT: {PCM: 25000}, KJ: {DKN: 22500, RTL: 27500}}
for p in P:
    for c, v in HRG[p].items(): add(K3 + 'HARGA_FOB_CMT', ix(p=p, c=c), '*', v)
assert {(p, c) for p in P for c in HRG[p]} == {(p, c) for p, (_, porsi) in VOL.items() for c in porsi}, 'harga hanya untuk pasangan berpenjualan'
for c, v in {FOB: .02, DKN: .03, RTL: .12}.items(): add(K3 + 'DISKON_KANAL', ix(c=c), '*', v)
for (p, c), v in {(ATS, FOB): .005, (ATS, RTL): .03, (BWH, FOB): .005, (BWH, RTL): .035, (CMT, PCM): .002, (KJ, DKN): .01, (KJ, RTL): .02}.items():
    add(K3 + 'RETUR_KANAL', ix(p=p, c=c), '*', v)
# klaim kelebihan konsumsi kain CMT (lapis 3 -> L2.E2.KLAIM_PCT)
add(K3 + 'JATAH_KAIN', ix(p=CMT), '*', 1.30)
add(K3 + 'KONSUMSI_CMT', ix(p=CMT), '*', 1.33)
add(K3 + 'HARGA_KAIN_PEMBELI', ix(p=CMT), '*', 30000)
for p, v in {ATS: .5, BWH: .5, KJ: .6}.items(): add(K3 + 'AFAL_JUAL_PCT', ix(p=p), '*', v)   # CMT: reject milik pembeli, tidak dijual
for p, v in {ATS: 15000, BWH: 22000, KJ: 6000}.items(): add(K3 + 'NRV_AFAL', ix(p=p), '*', v)

# ---------------------------------------------------------------- kapasitas dan jam (lapis 3)
LINI = {PTG: 2, JHT: 6, WSH: 2, TNN: 14, CLP: 2, KMS: 2}
SHIFT = {PTG: 1, JHT: 1, WSH: 2, TNN: 3, CLP: 3, KMS: 1}
JAMSH = {PTG: 7.5, JHT: 7.5, WSH: 7, TNN: 7, CLP: 7, KMS: 7.5}
KAPJ = {PTG: 250, JHT: 50, WSH: 60, TNN: 12, CLP: 100, KMS: 600}
SETUP_JAM = {PTG: .5, JHT: 2, WSH: 1, TNN: 3, CLP: 1.5}
SETUP_KALI = {PTG: 40, JHT: 30, WSH: 20, TNN: 10, CLP: 40}
HENTI_LAIN = {PTG: .05, JHT: .05, WSH: .06, TNN: .08, CLP: .06, KMS: .03}
ORANG = {PTG: 6, JHT: 20, WSH: 4, TNN: .5, CLP: 3, KMS: 8}
for s in S:
    add(K3 + 'GRUP_STASIUN', ix(s=s), '*', GRUP[s]); add(K3 + 'BASIS_UPAH_L3', ix(s=s), '*', BASIS_UPAH[s])
    add(K3 + 'LINI_L3', ix(s=s), '*', LINI[s]); add(K3 + 'SHIFT_L3', ix(s=s), '*', SHIFT[s]); add(K3 + 'JAM_SHIFT_L3', ix(s=s), '*', JAMSH[s])
    add(K3 + 'KAP_JAM_L3', ix(s=s), '*', KAPJ[s]); add(K3 + 'HENTI_LAIN_PCT', ix(s=s), '*', HENTI_LAIN[s]); add(K3 + 'ORANG_LINI', ix(s=s), '*', ORANG[s])
    if s in SETUP_JAM: add(K3 + 'SETUP_JAM', ix(s=s), '*', SETUP_JAM[s]); add(K3 + 'SETUP_KALI', ix(s=s), '*', SETUP_KALI[s])
add(E + 'SHIFT_CADANGAN', ix(s=JHT), '*', 1)                       # engine tanpa pengisi lapis 3
add(E + 'BIAYA_SHIFT_DASAR', ix(s=JHT), '*', 180000000)
add(E + 'HC_HARIAN', '', '*', 30)
add(K3 + 'UTIL_NORMAL', '', '*', 0.85)
# jahit: SAM dan efisiensi lini. Kain jadi tidak lewat jahit: SAM dan efisiensi kosong (JAM_ORANG_JAHIT dijaga, BP-SKEMA §13; dicabut Des 2026)
SAM = {ATS: .22, BWH: .30, CMT: .18}
EF = {ATS: .62, BWH: .58, CMT: .65}
EFT = {ATS: .68, BWH: .64, CMT: .70}
for p, v in SAM.items(): add(K3 + 'SAM_JAM', ix(p=p), '*', v)
for p, v in EF.items(): add(K3 + 'EFISIENSI_LINI', ix(p=p), '*', v)
for p, v in EFT.items(): add(K3 + 'EFISIENSI_TARGET', ix(p=p), '*', v)
JO = {(ATS, PTG): .03, (BWH, PTG): .035, (ATS, WSH): .03, (BWH, WSH): .05, (CMT, WSH): .025, (KJ, TNN): .04, (KJ, CLP): .02,
      (ATS, KMS): .02, (BWH, KMS): .02, (CMT, KMS): .018, (KJ, KMS): .005}          # CMT: kain sudah dipotong pembeli
for (p, s), v in JO.items(): add(K3 + 'JAM_ORANG_LAIN', ix(p=p, s=s), '*', v)
# jam mesin (lini-jam) per unit masuk. Jahit = SAM / (efisiensi x operator per lini)
JM = {(ATS, PTG): .004, (BWH, PTG): .0045, (ATS, WSH): .006, (BWH, WSH): .02, (CMT, WSH): .005, (KJ, TNN): 1 / 12, (KJ, CLP): .01,
      (ATS, KMS): .002, (BWH, KMS): .002, (CMT, KMS): .002, (KJ, KMS): .001}
for p in SAM: JM[(p, JHT)] = F(str(SAM[p])) / F(str(EF[p])) / ORANG[JHT]
for (p, s), v in JM.items(): add(K3 + 'JAM_MESIN_STD', ix(p=p, s=s), '*', v)
REJ = {(ATS, PTG): .005, (ATS, JHT): .02, (ATS, WSH): .005, (ATS, KMS): .005, (BWH, PTG): .005, (BWH, JHT): .025, (BWH, WSH): .015, (BWH, KMS): .005,
       (CMT, JHT): .02, (CMT, KMS): .005, (KJ, TNN): .02, (KJ, CLP): .03, (KJ, KMS): .005}
for (p, s), v in REJ.items(): add(K3 + 'REJECT_STASIUN', ix(p=p, s=s), '*', v)
for p, v in {ATS: .3, BWH: .3, CMT: .3, KJ: .1}.items(): add(K3 + 'REWORK_L3', ix(p=p), '*', v)
add(K3 + 'TARIF_BORONG_L3', ix(s=KMS), '*', 220)
# rute (BP-SKEMA §14): stasiun yang tidak dilewati produk, sesuai jam mesin di JM. Garmen tidak lewat rajut dan celup; CMT tidak lewat potong
# (kain sudah dipotong pembeli); kain jadi tidak lewat potong, jahit, dan washing (engine tanpa pengisi lapis 3)
RUTE = {ATS: (PTG, JHT, WSH, KMS), BWH: (PTG, JHT, WSH, KMS), CMT: (JHT, WSH, KMS), KJ: (TNN, CLP, KMS)}
for p in P:
    for s in S:
        if s not in RUTE[p]: add(E + 'TIDAK_LEWAT', ix(p=p, s=s), '*', 'YA')
assert {(p, s) for p in P for s in RUTE[p]} == set(JM), 'rute harus sama dengan stasiun berjam mesin'
add('L1.9.TARIF_JAM_HARIAN', '', '*', 23000)

# ---------------------------------------------------------------- resep (lapis 3)
# kain utama: hanya garmen FOB. CMT (kain titipan pembeli) dan kain jadi: pola dan efisiensi marker kosong (KONSUMSI_KAIN dijaga, BP-SKEMA §13; dicabut Des 2026)
for p, v in {ATS: 1.05, BWH: 1.20}.items(): add(K3 + 'METER_PCS_STD', ix(p=p), '*', v)
for p, v in {ATS: .84, BWH: .86}.items(): add(K3 + 'MARKER_EFF', ix(p=p), '*', v)
for p, v in {ATS: 6, BWH: 9}.items(): add(K3 + 'AKSESORI_PCS', ix(p=p), '*', v)          # CMT: aksesori dipasok pembeli
for p, v in {ATS: 60, BWH: 40, CMT: 50, KJ: 80}.items(): add(K3 + 'PCS_PER_KARTON', ix(p=p), '*', v)   # kain: meter per kemasan gulungan
for p, v in {ATS: .005, BWH: .06, CMT: .004, KJ: .035}.items(): add(K3 + 'KIMIA_UNIT', ix(p=p), '*', v)
for p, v in {BWH: .03, KJ: .06}.items(): add(K3 + 'ULANG_CELUP_PCT', ix(p=p), '*', v)
add(K3 + 'BENANG_METER', ix(p=KJ), '*', .16)
for m, v in {KU: .015, BNG: .01, AKS: .02, KIM: .03, KRT: .01}.items(): add(K3 + 'SELISIH_PAKAI_STD', ix(m=m), '*', v)
for m in M: add(E + 'BASIS_PAKAI', ix(m=m), '*', BASIS_PAKAI[m])   # engine tanpa pengisi lapis 3
for s in (WSH, CLP): add(E + 'STASIUN_PROSES', ix(s=s), '*', 'YA')   # titik pakai zat warna dan kimia: garmen di washing, kain jadi di celup (rute, Des 2026)

# ---------------------------------------------------------------- harga bahan (lapis 3 -> HARGA_LANDED -> L2.E2.HARGA_LOKAL), stok
PO = {KU: (26000, 26500, 26500), BNG: (48000, 46500, 47000), AKS: (450,) * 3, KIM: (38000,) * 3, KRT: (9500,) * 3}
ANGKUT = {KU: 300, BNG: 400, AKS: 10, KIM: 500, KRT: 300}
POT = {KU: .01, BNG: .005, AKS: .02, KIM: 0, KRT: 0}
SUSUT = {KU: .005, BNG: .003, AKS: .01, KIM: .01, KRT: 0}
HSTOK = {KU: 20, BNG: 25, AKS: 30, KIM: 30, KRT: 20}
for m in M:
    bulanan(K3 + 'HARGA_PO', ix(m=m), list(PO[m])); add(K3 + 'ONGKOS_ANGKUT', ix(m=m), '*', ANGKUT[m])
    if POT[m]: add(K3 + 'POTONGAN_LOT', ix(m=m), '*', POT[m])
    if SUSUT[m]: add(K3 + 'SUSUT_TERIMA', ix(m=m), '*', SUSUT[m])
    add(K3 + 'HARI_STOK', ix(m=m), '*', HSTOK[m])

# ---------------------------------------------------------------- energi (lapis 3)
EN = {(ATS, PTG, 'listrik'): .05, (BWH, PTG, 'listrik'): .05,
      (ATS, JHT, 'listrik'): .25, (BWH, JHT, 'listrik'): .35, (CMT, JHT, 'listrik'): .2,
      (ATS, WSH, 'listrik'): .15, (BWH, WSH, 'listrik'): .4, (CMT, WSH, 'listrik'): .12,
      (ATS, WSH, 'uap'): 1, (BWH, WSH, 'uap'): 3, (CMT, WSH, 'uap'): .8, (BWH, WSH, 'gas'): .03,
      (KJ, TNN, 'listrik'): .6, (KJ, CLP, 'listrik'): .25, (KJ, CLP, 'uap'): 4, (KJ, CLP, 'gas'): .05,
      (ATS, KMS, 'listrik'): .02, (BWH, KMS, 'listrik'): .02, (CMT, KMS, 'listrik'): .02, (KJ, KMS, 'listrik'): .01}
for (p, s, j), v in EN.items(): add(K3 + 'ENERGI_STD', ix(p=p, s=s, j=j), '*', v)
for j, v in {'listrik': 1450, 'gas': 7500, 'uap': 450}.items(): add(K3 + 'HARGA_ENERGI_L3', ix(j=j), '*', v)

# ---------------------------------------------------------------- stok jadi dan proses (lapis 3)
for p, v in {ATS: 10, BWH: 12, CMT: 3, KJ: 15}.items(): add(K3 + 'HARI_FG', ix(p=p), '*', v)
for p, v in {ATS: 4, BWH: 5, CMT: 3, KJ: 3}.items(): add(K3 + 'HARI_BDP', ix(p=p), '*', v)
for p, v in {ATS: 800, BWH: 900, CMT: 500, KJ: 2500}.items(): add(E + 'LUAS_PRODUK', ix(p=p), '*', v)   # engine tanpa pengisi lapis 3

# ---------------------------------------------------------------- overhead pabrik (engine; porsi variabel lewat lapis 3)
add(E + 'PORSI_BERSAMA', '', '*', 1)
for k, v in {'LISTRIK': 60e6, 'AIR': 15e6, 'PEML_MESIN': 35e6, 'PEML_BANG': 10e6, 'RT_PABRIK': 12e6, 'MUTU': 18e6, 'ASURANSI_PABRIK': 8e6}.items():
    add(E + f'POOL_{k}_DASAR', '', '*', int(v))
for k, v in {'LISTRIK': 8000, 'AIR': 1500, 'PEML_MESIN': 3000}.items(): add(E + f'POOL_{k}_TARIF', '', '*', v)
for g, v in {'listrik pabrik': .5, 'air dan utilitas': .4, 'pemeliharaan mesin': .3}.items(): add(K3 + 'POOL_VAR_L3', ix(g=g), '*', v)

# ---------------------------------------------------------------- lapis umum: SDM
SDM = {  # hc, gaji, tunjangan, lembur
 'LANGSUNG': (180, 4300000, 400000, .08), 'TIDAK_LANGSUNG': (25, 4000000, 300000, .05), 'STAF_PABRIK': (12, 7500000, 1000000, None),
 'JUAL': (8, 5500000, 1200000, None), 'UMUM': (10, 8500000, 2000000, None)}
for k, (hc, gp, tj, lb) in SDM.items():
    add('L1.9.HC_DASAR', ix(k=k), '*', hc); add('L1.9.GAJI_POKOK', ix(k=k), '*', gp); add('L1.9.TUNJANGAN', ix(k=k), '*', tj)
    if lb: add('L1.9.LEMBUR_PCT', ix(k=k), '*', lb)
    add('L1.9.FAKTOR_THR', ix(k=k), '*', 1); add('L1.9.FAKTOR_BONUS', ix(k=k), '*', 1)
for i, v in [('BULAN_THR', 3), ('BULAN_BONUS', 12), ('TARIF_KES', .04), ('BATAS_KES', 12000000), ('TARIF_JHT', .037), ('TARIF_JKK', .0024), ('TARIF_JKM', .003),
             ('TARIF_JP', .02), ('BATAS_JP', 10000000), ('HARI_BAYAR_GAJI', 5), ('HARI_BAYAR_BPJS', 10)]:
    add('L1.9.' + i, '', '*', v)
add('L1.12.HARI_AKRUAL', '', '*', 5)
add('L1.9.IMBALAN_KERJA', '', '*', 9000000)
add('L1.9.BAYAR_PESANGON', '', '2027-02', 12000000)

# ---------------------------------------------------------------- lapis umum: beban jual dan umum
add('L1.10.SEWA_KANTOR_DASAR', ix(d=DEPT), '*', 12000000)
add('L1.10.PROFESIONAL_DASAR', ix(d=DEPT), '*', 20000000)
add('L1.10.ATK_DASAR', ix(d=DEPT), '*', 3000000)
for c, v in {FOB: 600, PCM: 300, DKN: 250, RTL: 2500}.items(): add('L1.8.KIRIM_UNIT', ix(c=c), '*', v)
add('L1.8.KOMISI_PCT', ix(c=DKN), '*', .01)
add('L1.8.PROMOSI_DASAR', '', '*', 25000000)
add('L1.8.LISTING', ix(c=RTL), '*', 10000000)

# ---------------------------------------------------------------- lapis umum: modal kerja dan pajak
DSO = {FOB: (45, .01), PCM: (30, .01), DKN: (45, .015), RTL: (30, .02)}
for c, (dso, ck) in DSO.items():
    add('L1.14.DSO', ix(c=c), '*', dso); add('L1.14.CKPN_PCT', ix(c=c), '*', ck); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', 1)
add('L1.14.DPO_BAHAN', '', '*', 30); add('L1.14.DPO_LAIN', '', '*', 20)
add('L1.13.TARIF_PPN', '', '*', .11); add('L1.13.PORSI_PPN_MASUKAN', '', '*', .9); add('L1.13.TARIF_PPH', '', '*', .22)
for t in T:
    add('L1.13.KOREKSI', '', t, 4000000); add('L1.13.PPH25', '', t, 20000000); add('L1.15.PDPT_BUNGA', '', t, 500000)
add('L1.15.LAIN_LAIN', '', '2027-02', 2000000)
add('L1.13.DIVIDEN', '', '2027-03', 400000000)

# ---------------------------------------------------------------- lapis umum: aset tetap, sewa, pendanaan
for a, (tuj, umur, tgl, harga, akum, sisa) in AS.items():
    add('L1.11.TUJUAN', ix(a=a), '*', tuj); add('L1.11.UMUR', ix(a=a), '*', umur)
    if sisa: add('L1.11.NILAI_SISA', ix(a=a), '*', sisa)
    if tgl: add('L1.11.TGL', ix(a=a), '*', tgl); add('L1.11.HARGA_AWAL', ix(a=a), '*', harga); add('L1.11.AKUM_AWAL', ix(a=a), '*', akum)
add('L1.11.CAPEX', ix(a='mesin stenter baru'), '2027-01', 500000000)
add('L1.11.CAPEX', ix(a='mesin stenter baru'), '2027-02', 300000000)
add('L1.11.BULAN_SIAP', ix(a='mesin stenter baru'), '*', '2027-02')
add('L1.11.BULAN_LEPAS', ix(a='kendaraan distribusi'), '*', '2027-03')
add('L1.11.HASIL_JUAL', ix(a='kendaraan distribusi'), '2027-03', 230000000)
add('L1.12.TUJUAN_SEWA', ix(l=SEWA), '*', 'PABRIK'); add('L1.12.MULAI_SEWA', ix(l=SEWA), '*', '2027-02')
add('L1.12.MASA_SEWA', ix(l=SEWA), '*', 24); add('L1.12.DISKONTO', ix(l=SEWA), '*', .12)
for t in ('2027-02', '2027-03'): add('L1.12.BAYAR_SEWA', ix(l=SEWA), t, 18000000)
add('L1.12.PREPAID_BAYAR', '', '2027-01', 36000000); add('L1.12.MASA_MANFAAT', '', '*', 12)
add('L1.12.JENIS', ix(f='kredit investasi'), '*', 'BERJANGKA'); add('L1.12.JENIS', ix(f='rekening koran'), '*', 'REVOLVER')
add('L1.12.BUNGA_PCT', ix(f='kredit investasi'), '*', .11); add('L1.12.BUNGA_PCT', ix(f='rekening koran'), '*', .14)
add('L1.12.CAIR', ix(f='kredit investasi'), '2027-01', 400000000)
for t in T: add('L1.12.ANGSURAN', ix(f='kredit investasi'), t, 40000000)
add('L1.12.PLAFON', ix(f='rekening koran'), '*', 2000000000)
add('L1.12.KAS_MIN', '', '*', 500000000)
W('isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ---------------------------------------------------------------- saldo awal 31 Des 2026 dan neraca saldo pembuka
SA = []
def sa(i, idx, v): SA.append([i, idx, num(v)])
KAS = 1500000000
sa('L1.15.KAS', '', KAS)
PIUT = {FOB: 3700000000, PCM: 400000000, DKN: 1550000000, RTL: 520000000}
for c in C: sa('L1.14.PIUTANG', ix(c=c), PIUT[c]); sa('L1.14.CKPN_SALDO', ix(c=c), PIUT[c] * DSO[c][1])
STOK_M = {KU: (27000, 26050), BNG: (7700, 48300), AKS: (220000, 455), KIM: (3100, 38900), KRT: (1100, 9800)}
for m, (q, h) in STOK_M.items(): sa(E + 'STOK_UNIT', ix(m=m), q); sa(E + 'SALDO_BAHAN', ix(m=m), q * h)
JADI = {ATS: (6500, 61000, 150000000), BWH: (4600, 82000, 150000000), CMT: (1450, 19000, 28000000), KJ: (29000, 15500, 85000000)}  # unit, biaya per unit, saldo WIP
for p, (q, h, w) in JADI.items(): sa(E + 'SALDO_WIP', ix(p=p), w); sa(E + 'STOK_JADI_UNIT', ix(p=p), q); sa(E + 'SALDO_JADI', ix(p=p), q * h)
for a, (tuj, umur, tgl, harga, akum, sisa) in AS.items():
    sa('L1.11.HARGA', ix(a=a), harga); sa('L1.11.AKUM', ix(a=a), akum); sa('L1.11.ADP', ix(a=a), 0)
sa('L1.12.PINJAMAN', ix(f='kredit investasi'), 2000000000); sa('L1.12.PINJAMAN', ix(f='rekening koran'), 0)
sa('L1.12.ROU', ix(l=SEWA), 0); sa('L1.12.LIAB_SEWA', ix(l=SEWA), 0)
sa('L1.12.PREPAID_SALDO', '', 15000000); sa('L1.12.AKRUAL', '', 25000000); sa('L1.12.PROVISI', '', 0)
UB, UL = 2300000000, 380000000
sa('L1.14.UTANG_BAHAN', '', UB); sa('L1.14.UTANG_LAIN', '', UL)
UT = {}
for k, (hc, gp, tj, lb) in SDM.items():
    bln = hc * (gp + tj)
    g_, b_, t_ = round(bln * 5 / 31, -5), round(bln * .1, -5), round(bln * 9 / 12, -5)
    sa('L1.9.UTANG_GAJI', ix(k=k), g_); sa('L1.9.UTANG_BPJS', ix(k=k), b_); sa('L1.9.UTANG_THR', ix(k=k), t_); sa('L1.9.UTANG_BONUS', ix(k=k), 0)
    UT[k] = (g_, b_, t_)
LIMB, PPN = 420000000, 140000000
sa('L1.9.LIAB_IMBALAN', '', LIMB); sa('L1.13.SALDO_PPN', '', PPN); sa('L1.13.UTANG_PPH', '', 0); sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', 0)
MODAL = 5000000000
sa('L1.13.MODAL', '', MODAL); sa('L1.13.AKUM_OCI', '', 0)
d = dict(KAS=KAS, PIUTANG=sum(PIUT.values()), CKPN=-sum(PIUT[c] * DSO[c][1] for c in C), PREPAID=15000000,
         PERS_BAHAN=sum(q * h for q, h in STOK_M.values()), PERS_WIP=sum(w for _, _, w in JADI.values()), PERS_JADI=sum(q * h for q, h, _ in JADI.values()),
         ASET_TETAP=sum(v[3] for v in AS.values()), AKUM=-sum(v[4] for v in AS.values()), UTANG_USAHA=-UB, UTANG_LAIN=-UL, AKRUAL=-25000000,
         UTANG_THR=-sum(v[2] for v in UT.values()), UTANG_GAJI=-sum(v[0] for v in UT.values()), UTANG_BPJS=-sum(v[1] for v in UT.values()),
         LIAB_IMBALAN=-LIMB, UTANG_PPN=-PPN, UTANG_BANK=-2000000000, MODAL=-MODAL)
d['SALDO_LABA'] = -sum(d.values())                          # saldo laba sebagai penyeimbang neraca pembuka
sa('L1.13.SALDO_LABA', '', -d['SALDO_LABA'])
W('saldo_awal.csv', ['id', 'indeks', 'nilai'], SA)
W('tb_awal.csv', ['akun', 'nilai'], [[k, num(v)] for k, v in d.items()])
assert sum(d.values()) == 0
print('isian', len(IS), 'saldo awal', len(SA), 'saldo laba awal', -d['SALDO_LABA'])
