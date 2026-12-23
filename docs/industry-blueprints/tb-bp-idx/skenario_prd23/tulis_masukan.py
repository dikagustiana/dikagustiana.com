"""Masukan REKAAN PRD-23 (pabrik kabel listrik, panel listrik, dan lampu rekaan: kabel instalasi dan kabel daya berharga terikat
tembaga, panel listrik per pesanan, lampu dan perlengkapan), tiga bulan BP Jan-Mar 2027.

Pakai: python3 tulis_masukan.py [folder keluaran]   (baku: /home/claude/backtest/PRD-23/masukan)
Lapis umum berangkat dari masukan PRD-03/PRD-21 (struktur sama, besaran disesuaikan). Isian engine dan lapis khusus ditulis baru.
Isian ditaruh di lapis paling khusus: sel engine yang punya pengisi lapis 3 (masuk_ke) tidak diisi langsung.
Semua angka REKAAN. Tanpa nama perusahaan, orang, merek, atau kota.
"""
import csv, os, sys
from fractions import Fraction as F

OUT = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/backtest/PRD-23/masukan'
os.makedirs(OUT, exist_ok=True)
T = ['2027-01', '2027-02', '2027-03']
HARI = {'2027-01': 31, '2027-02': 28, '2027-03': 31}
K3, E = 'L3.PRD23.', 'L2.E2.'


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
P = ['kabel instalasi', 'kabel daya', 'panel listrik', 'lampu dan perlengkapan']   # kabel: meter; panel dan lampu: unit
KI, KD, PNL, LMP = P
KABEL = (KI, KD)
C = ['distributor listrik', 'kontraktor dan proyek', 'pabrik pengguna', 'daring']
DST, KTR, PBR, DRG = C
S = ['drawing dan annealing', 'stranding dan ekstrusi', 'uji dan rilis kabel', 'fabrikasi box panel', 'perakitan dan FAT panel', 'perakitan lampu']  # hulu ke hilir
DRW, EXT, UJI, FAB, FAT, LPS = S
GRUP = {s: ('PANEL' if s == FAT else 'LAIN') for s in S}
BASIS_UPAH = {DRW: 'BULANAN', EXT: 'BULANAN', UJI: 'BULANAN', FAB: 'JAM', FAT: 'BULANAN', LPS: 'BORONG'}
M = ['rod tembaga', 'compound insulasi dan selubung', 'komponen panel', 'pelat baja', 'cat', 'komponen lampu', 'kemasan dan drum']
CU, CMP, KMP, PLT, CAT, KLP_, DRM = M
BASIS_PAKAI = {CU: 'MASUK', CMP: 'MASUK', KMP: 'BAGUS', PLT: 'MASUK', CAT: 'PROSES', KLP_: 'MASUK', DRM: 'BAGUS'}
J = ['listrik', 'gas']
G = ['SDM tidak langsung', 'staf pabrik', 'penyusutan pabrik', 'listrik pabrik', 'air dan utilitas', 'pemeliharaan mesin', 'pemeliharaan bangunan',
     'rumah tangga pabrik', 'mutu dan sanitasi', 'asuransi pabrik']
KLP = ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK', 'JUAL', 'UMUM']
DEPT = 'keuangan dan umum'
# aset: tujuan, umur bulan, tgl perolehan, harga awal, akum awal, nilai sisa
AS = {
 'mesin drawing dan ekstrusi': ('PABRIK', 120, '2020-01', 16000000000, 9600000000, 0),
 'peralatan uji dan panel': ('PABRIK', 96, '2023-01', 2400000000, 1200000000, 0),
 'lini ekstrusi baru': ('PABRIK', 120, None, 0, 0, 100000000),
 'kendaraan distribusi': ('JUAL', 96, '2023-01', 720000000, 288000000, 120000000),
 'peralatan kantor': ('UMUM', 36, '2025-07', 60000000, 30000000, 0),
}
SEWA = 'gudang drum dan barang jadi'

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
VOL = {  # p -> total per bulan (meter atau unit); porsi kanal. Februari sepi proyek, Maret ramai menjelang hari raya dan proyek
 KI: ((760000, 450000, 820000), {DST: .7, KTR: .2, DRG: .1}),
 KD: ((31000, 16000, 33000), {DST: .3, KTR: .5, PBR: .2}),
 PNL: ((24, 18, 30), {KTR: .6, PBR: .4}),
 LMP: ((10000, 8000, 12000), {DST: .6, KTR: .2, DRG: .2}),
}
for p, (tot, porsi) in VOL.items():                           # engine tanpa pengisi lapis 3
    for c, q in porsi.items(): bulanan(E + 'VOL_JUAL', ix(p=p, c=c), [round(v * q) for v in tot])
# harga jual terikat tembaga (lapis 3 -> L2.E2.HARGA): premi konversi + tembaga per unit x harga acuan tembaga.
# Panel dan lampu tanpa tembaga di resep: harganya nilai kontrak atau daftar harga (premi konversi saja).
bulanan(K3 + 'HARGA_ACUAN_TEMBAGA', '', [150000, 152000, 156000])
for p, v in {KI: 1600, KD: 32000, PNL: 52000000, LMP: 105000}.items(): add(K3 + 'HARGA_KONVERSI', ix(p=p), '*', v)
for c, v in {DST: .04, KTR: .03, PBR: .02, DRG: .08}.items(): add(K3 + 'DISKON_KANAL', ix(c=c), '*', v)
for (p, c), v in {(KI, DST): .005, (KI, DRG): .02, (KD, DST): .003, (KD, KTR): .002, (LMP, DST): .02, (LMP, KTR): .01, (LMP, DRG): .04}.items():
    add(K3 + 'RETUR_KANAL', ix(p=p, c=c), '*', v)
for p, v in {KI: .9, KD: .9, LMP: .3}.items(): add(K3 + 'AFAL_JUAL_PCT', ix(p=p), '*', v)   # panel: reject diperbaiki, tidak dijual
for p, v in {KI: 2600, KD: 66000, LMP: 6000}.items(): add(K3 + 'NRV_AFAL', ix(p=p), '*', v)

# ---------------------------------------------------------------- kapasitas dan jam (lapis 3)
LINI = {DRW: 2, EXT: 3, UJI: 2, FAB: 1, FAT: 1, LPS: 2}
SHIFT = {DRW: 3, EXT: 3, UJI: 2, FAB: 1, FAT: 1, LPS: 1}
JAMSH = {DRW: 7, EXT: 7, UJI: 7, FAB: 8, FAT: 8, LPS: 8}
KAPJ = {DRW: 6000, EXT: 1200, UJI: 8000, FAB: .2, FAT: .5, LPS: 80}
SETUP_JAM = {DRW: .5, EXT: 1.5, FAB: .5, LPS: 1}
SETUP_KALI = {DRW: 30, EXT: 40, FAB: 20, LPS: 10}
HENTI_LAIN = {DRW: .05, EXT: .08, UJI: .05, FAB: .06, FAT: .05, LPS: .04}
ORANG = {DRW: 2, EXT: 3, UJI: 2, FAB: 6, FAT: 14, LPS: 6}
for s in S:
    add(K3 + 'GRUP_STASIUN', ix(s=s), '*', GRUP[s]); add(K3 + 'BASIS_UPAH_L3', ix(s=s), '*', BASIS_UPAH[s])
    add(K3 + 'LINI_L3', ix(s=s), '*', LINI[s]); add(K3 + 'SHIFT_L3', ix(s=s), '*', SHIFT[s]); add(K3 + 'JAM_SHIFT_L3', ix(s=s), '*', JAMSH[s])
    add(K3 + 'KAP_JAM_L3', ix(s=s), '*', KAPJ[s]); add(K3 + 'HENTI_LAIN_PCT', ix(s=s), '*', HENTI_LAIN[s]); add(K3 + 'ORANG_LINI', ix(s=s), '*', ORANG[s])
    if s in SETUP_JAM: add(K3 + 'SETUP_JAM', ix(s=s), '*', SETUP_JAM[s]); add(K3 + 'SETUP_KALI', ix(s=s), '*', SETUP_KALI[s])
add(E + 'SHIFT_CADANGAN', ix(s=EXT), '*', 1)                       # engine tanpa pengisi lapis 3
add(E + 'BIAYA_SHIFT_DASAR', ix(s=EXT), '*', 95000000)
add(E + 'HC_HARIAN', '', '*', 10)
add(K3 + 'UTIL_NORMAL', '', '*', 0.85)
# jam teknisi panel (golongan PANEL); estimasi pesanan sama dengan rencana, sehingga CEK_JAM_ESTIMASI nol
add(K3 + 'JAM_TEKNISI', ix(p=PNL), '*', 60); add(K3 + 'JAM_PERBAIKAN', ix(p=PNL), '*', 4); add(K3 + 'JAM_ESTIMASI', ix(p=PNL), '*', 60)
# ekstrusi: tiga operator per lini-jam mesin (ORANG_LINI x JAM_MESIN_STD). Maret melewati jam orang shift dasar; operator shift cadangan
# yang dibuka kini ikut dihitung (JAM_ORANG_EFEKTIF, BP-SKEMA §15). Dulu kabel daya 0,045 supaya Maret tetap di bawah shift dasar.
JO = {(KI, DRW): .0012, (KD, DRW): .015, (KI, EXT): .0025, (KD, EXT): F(3, 42), (KI, UJI): .0008, (KD, UJI): .01,
      (PNL, FAB): 20, (LMP, LPS): .15}
for (p, s), v in JO.items(): add(K3 + 'JAM_ORANG_LAIN', ix(p=p, s=s), '*', v)
# jam mesin (lini-jam) per unit masuk
JM = {(KI, DRW): F(1, 6000), (KD, DRW): F(1, 150), (KI, EXT): F(1, 1200), (KD, EXT): F(1, 42), (KI, UJI): F(1, 8000), (KD, UJI): F(1, 400),
      (PNL, FAB): 5, (PNL, FAT): 2, (LMP, LPS): F(1, 80)}
for (p, s), v in JM.items(): add(K3 + 'JAM_MESIN_STD', ix(p=p, s=s), '*', v)
REJ = {(KI, DRW): .01, (KI, EXT): .015, (KI, UJI): .005, (KD, DRW): .008, (KD, EXT): .012, (KD, UJI): .006,
       (PNL, FAB): .01, (PNL, FAT): .02, (LMP, LPS): .015}
for (p, s), v in REJ.items(): add(K3 + 'REJECT_STASIUN', ix(p=p, s=s), '*', v)
for p, v in {KI: .1, KD: .1, PNL: .8, LMP: .2}.items(): add(K3 + 'REWORK_L3', ix(p=p), '*', v)
add(K3 + 'TARIF_BORONG_L3', ix(s=LPS), '*', 950)  # borongan perakitan lampu per unit keluar; hanya lampu yang lewat (penanda rute di bawah)
# rute produk (BP-SKEMA §14): kabel hanya lewat drawing, ekstrusi, uji; panel hanya fabrikasi box dan FAT; lampu hanya perakitan lampu
RUTE = {KI: (DRW, EXT, UJI), KD: (DRW, EXT, UJI), PNL: (FAB, FAT), LMP: (LPS,)}
for p in P:
    for s in S:
        if s not in RUTE[p]: add(E + 'TIDAK_LEWAT', ix(p=p, s=s), '*', 'YA')
add('L1.9.TARIF_JAM_HARIAN', '', '*', 26000)

# ---------------------------------------------------------------- resep (lapis 3)
for p, v in {KI: .0225, KD: .573}.items(): add(K3 + 'KG_TEMBAGA_M', ix(p=p), '*', v)
for p, v in {KI: .018, KD: .45}.items(): add(K3 + 'KG_COMPOUND_M', ix(p=p), '*', v)
add(K3 + 'QTY_KOMPONEN', ix(p=PNL), '*', 120); add(K3 + 'KOMPONEN_TAMBAHAN', ix(p=PNL), '*', 6)
add(K3 + 'PELAT_UNIT', ix(p=PNL), '*', 180)
for p, v in {PNL: 6, LMP: .02}.items(): add(K3 + 'CAT_UNIT', ix(p=p), '*', v)
add(K3 + 'KOMPONEN_LAMPU', ix(p=LMP), '*', 4)
# panjang per drum: kabel meter per drum; panel dan lampu unit per peti atau karton (pembagi untuk semua produk, lihat CATATAN-PAKET)
for p, v in {KI: 2000, KD: 500, PNL: 1, LMP: 50}.items(): add(K3 + 'PANJANG_DRUM', ix(p=p), '*', v)
for m, v in {CU: .005, CMP: .02, KMP: .01, PLT: .03, CAT: .05, KLP_: .01, DRM: 0}.items():
    if v: add(K3 + 'SELISIH_PAKAI_STD', ix(m=m), '*', v)
for m in M: add(E + 'BASIS_PAKAI', ix(m=m), '*', BASIS_PAKAI[m])   # engine tanpa pengisi lapis 3
add(E + 'STASIUN_PROSES', ix(s=FAB), '*', 'YA')                   # titik pakai cat: keluaran fabrikasi box (panel)
add(E + 'STASIUN_PROSES', ix(s=LPS), '*', 'YA')                   # titik pakai cat lampu: keluaran perakitan lampu (lampu tidak lewat fabrikasi box)

# ---------------------------------------------------------------- harga bahan (lapis 3 -> HARGA_LANDED -> L2.E2.HARGA_LOKAL), stok
PO = {CU: (146000, 148500, 152500), CMP: (22000,) * 3, KMP: (215000, 215000, 220000), PLT: (14000,) * 3, CAT: (65000,) * 3, KLP_: (12000,) * 3, DRM: (350000,) * 3}
ANGKUT = {CU: 600, CMP: 400, KMP: 1500, PLT: 300, CAT: 1000, KLP_: 150, DRM: 5000}
POT = {CU: 0, CMP: .005, KMP: .01, PLT: 0, CAT: 0, KLP_: .02, DRM: 0}
SUSUT = {CU: .002, CMP: .003, KMP: 0, PLT: .005, CAT: .01, KLP_: .005, DRM: 0}
HSTOK = {CU: 10, CMP: 20, KMP: 30, PLT: 20, CAT: 30, KLP_: 30, DRM: 20}
for m in M:
    bulanan(K3 + 'HARGA_PO', ix(m=m), list(PO[m])); add(K3 + 'ONGKOS_ANGKUT', ix(m=m), '*', ANGKUT[m])
    if POT[m]: add(K3 + 'POTONGAN_LOT', ix(m=m), '*', POT[m])
    if SUSUT[m]: add(K3 + 'SUSUT_TERIMA', ix(m=m), '*', SUSUT[m])
    add(K3 + 'HARI_STOK', ix(m=m), '*', HSTOK[m])

# ---------------------------------------------------------------- energi (lapis 3)
EN = {(KI, DRW, 'listrik'): .02, (KD, DRW, 'listrik'): .5, (KI, DRW, 'gas'): .0008, (KD, DRW, 'gas'): .02,
      (KI, EXT, 'listrik'): .03, (KD, EXT, 'listrik'): .8, (KI, UJI, 'listrik'): .002, (KD, UJI, 'listrik'): .05,
      (PNL, FAB, 'listrik'): 120, (PNL, FAB, 'gas'): 5, (PNL, FAT, 'listrik'): 30, (LMP, LPS, 'listrik'): .5}
for (p, s, j), v in EN.items(): add(K3 + 'ENERGI_STD', ix(p=p, s=s, j=j), '*', v)
for j, v in {'listrik': 1450, 'gas': 7000}.items(): add(K3 + 'HARGA_ENERGI_L3', ix(j=j), '*', v)

# ---------------------------------------------------------------- stok jadi dan proses (lapis 3)
for p, v in {KI: 7, KD: 10, PNL: 5, LMP: 20}.items(): add(K3 + 'HARI_FG', ix(p=p), '*', v)
for p, v in {KI: 3, KD: 5, PNL: 15, LMP: 2}.items(): add(K3 + 'HARI_BDP', ix(p=p), '*', v)
for p, v in {KI: 900, KD: 1200, PNL: 600, LMP: 500}.items(): add(E + 'LUAS_PRODUK', ix(p=p), '*', v)   # engine tanpa pengisi lapis 3

# ---------------------------------------------------------------- overhead pabrik (engine; porsi variabel lewat lapis 3)
add(E + 'PORSI_BERSAMA', '', '*', 1)
for k, v in {'LISTRIK': 70e6, 'AIR': 12e6, 'PEML_MESIN': 45e6, 'PEML_BANG': 12e6, 'RT_PABRIK': 15e6, 'MUTU': 25e6, 'ASURANSI_PABRIK': 14e6}.items():
    add(E + f'POOL_{k}_DASAR', '', '*', int(v))
for k, v in {'LISTRIK': 9000, 'AIR': 1200, 'PEML_MESIN': 4000}.items(): add(E + f'POOL_{k}_TARIF', '', '*', v)
for g, v in {'listrik pabrik': .5, 'air dan utilitas': .3, 'pemeliharaan mesin': .4}.items(): add(K3 + 'POOL_VAR_L3', ix(g=g), '*', v)

# ---------------------------------------------------------------- lapis umum: SDM
SDM = {  # hc, gaji, tunjangan, lembur
 'LANGSUNG': (80, 4800000, 450000, .08), 'TIDAK_LANGSUNG': (22, 4500000, 400000, .05), 'STAF_PABRIK': (15, 8500000, 1200000, None),
 'JUAL': (14, 6500000, 1500000, None), 'UMUM': (12, 9500000, 2200000, None)}
for k, (hc, gp, tj, lb) in SDM.items():
    add('L1.9.HC_DASAR', ix(k=k), '*', hc); add('L1.9.GAJI_POKOK', ix(k=k), '*', gp); add('L1.9.TUNJANGAN', ix(k=k), '*', tj)
    if lb: add('L1.9.LEMBUR_PCT', ix(k=k), '*', lb)
    add('L1.9.FAKTOR_THR', ix(k=k), '*', 1); add('L1.9.FAKTOR_BONUS', ix(k=k), '*', 1)
for i, v in [('BULAN_THR', 3), ('BULAN_BONUS', 12), ('TARIF_KES', .04), ('BATAS_KES', 12000000), ('TARIF_JHT', .037), ('TARIF_JKK', .0054), ('TARIF_JKM', .003),
             ('TARIF_JP', .02), ('BATAS_JP', 10000000), ('HARI_BAYAR_GAJI', 5), ('HARI_BAYAR_BPJS', 10)]:
    add('L1.9.' + i, '', '*', v)
add('L1.12.HARI_AKRUAL', '', '*', 5)
add('L1.9.IMBALAN_KERJA', '', '*', 12000000)
add('L1.9.BAYAR_PESANGON', '', '2027-02', 15000000)

# ---------------------------------------------------------------- lapis umum: beban jual dan umum
add('L1.10.SEWA_KANTOR_DASAR', ix(d=DEPT), '*', 15000000)
add('L1.10.PROFESIONAL_DASAR', ix(d=DEPT), '*', 25000000)
add('L1.10.ATK_DASAR', ix(d=DEPT), '*', 4000000)
for c, v in {DST: 60, KTR: 120, PBR: 150, DRG: 80}.items(): add('L1.8.KIRIM_UNIT', ix(c=c), '*', v)
add('L1.8.KOMISI_PCT', ix(c=KTR), '*', .01)
add('L1.8.PROMOSI_DASAR', '', '*', 35000000)
add('L1.8.LISTING', ix(c=DRG), '*', 8000000)

# ---------------------------------------------------------------- lapis umum: modal kerja dan pajak
DSO = {DST: (45, .01), KTR: (60, .02), PBR: (45, .01), DRG: (7, .005)}
for c, (dso, ck) in DSO.items():
    add('L1.14.DSO', ix(c=c), '*', dso); add('L1.14.CKPN_PCT', ix(c=c), '*', ck); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', 1)
add('L1.14.DPO_BAHAN', '', '*', 30); add('L1.14.DPO_LAIN', '', '*', 20)
add('L1.13.TARIF_PPN', '', '*', .11); add('L1.13.PORSI_PPN_MASUKAN', '', '*', .95); add('L1.13.TARIF_PPH', '', '*', .22)
for t in T:
    add('L1.13.KOREKSI', '', t, 5000000); add('L1.13.PPH25', '', t, 60000000); add('L1.15.PDPT_BUNGA', '', t, 800000)
add('L1.15.LAIN_LAIN', '', '2027-02', 3000000)
add('L1.13.DIVIDEN', '', '2027-03', 600000000)

# ---------------------------------------------------------------- lapis umum: aset tetap, sewa, pendanaan
for a, (tuj, umur, tgl, harga, akum, sisa) in AS.items():
    add('L1.11.TUJUAN', ix(a=a), '*', tuj); add('L1.11.UMUR', ix(a=a), '*', umur)
    if sisa: add('L1.11.NILAI_SISA', ix(a=a), '*', sisa)
    if tgl: add('L1.11.TGL', ix(a=a), '*', tgl); add('L1.11.HARGA_AWAL', ix(a=a), '*', harga); add('L1.11.AKUM_AWAL', ix(a=a), '*', akum)
add('L1.11.CAPEX', ix(a='lini ekstrusi baru'), '2027-01', 900000000)
add('L1.11.CAPEX', ix(a='lini ekstrusi baru'), '2027-02', 600000000)
add('L1.11.BULAN_SIAP', ix(a='lini ekstrusi baru'), '*', '2027-03')
add('L1.11.BULAN_LEPAS', ix(a='kendaraan distribusi'), '*', '2027-03')
add('L1.11.HASIL_JUAL', ix(a='kendaraan distribusi'), '2027-03', 420000000)
add('L1.12.TUJUAN_SEWA', ix(l=SEWA), '*', 'PABRIK'); add('L1.12.MULAI_SEWA', ix(l=SEWA), '*', '2027-02')
add('L1.12.MASA_SEWA', ix(l=SEWA), '*', 36); add('L1.12.DISKONTO', ix(l=SEWA), '*', .11)
for t in ('2027-02', '2027-03'): add('L1.12.BAYAR_SEWA', ix(l=SEWA), t, 25000000)
add('L1.12.PREPAID_BAYAR', '', '2027-01', 48000000); add('L1.12.MASA_MANFAAT', '', '*', 12)
add('L1.12.JENIS', ix(f='kredit investasi'), '*', 'BERJANGKA'); add('L1.12.JENIS', ix(f='rekening koran'), '*', 'REVOLVER')
add('L1.12.BUNGA_PCT', ix(f='kredit investasi'), '*', .105); add('L1.12.BUNGA_PCT', ix(f='rekening koran'), '*', .13)
add('L1.12.CAIR', ix(f='kredit investasi'), '2027-01', 1000000000)
for t in T: add('L1.12.ANGSURAN', ix(f='kredit investasi'), t, 80000000)
add('L1.12.PLAFON', ix(f='rekening koran'), '*', 6000000000)
add('L1.12.KAS_MIN', '', '*', 1000000000)
W('isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ---------------------------------------------------------------- saldo awal 31 Des 2026 dan neraca saldo pembuka
SA = []
def sa(i, idx, v): SA.append([i, idx, num(v)])
KAS = 2500000000
sa('L1.15.KAS', '', KAS)
PIUT = {DST: 6200000000, KTR: 6800000000, PBR: 1800000000, DRG: 120000000}
for c in C: sa('L1.14.PIUTANG', ix(c=c), PIUT[c]); sa('L1.14.CKPN_SALDO', ix(c=c), PIUT[c] * DSO[c][1])
STOK_M = {CU: (10500, 146500), CMP: (16500, 22300), KMP: (3000, 218000), PLT: (2900, 14200), CAT: (240, 66000), KLP_: (40000, 11900), DRM: (420, 355000)}
for m, (q, h) in STOK_M.items(): sa(E + 'STOK_UNIT', ix(m=m), q); sa(E + 'SALDO_BAHAN', ix(m=m), q * h)
JADI = {KI: (170000, 4250, 290000000), KD: (10000, 104000, 480000000), PNL: (4, 40000000, 440000000), LMP: (6500, 80000, 40000000)}  # unit, biaya per unit, saldo WIP
for p, (q, h, w) in JADI.items(): sa(E + 'SALDO_WIP', ix(p=p), w); sa(E + 'STOK_JADI_UNIT', ix(p=p), q); sa(E + 'SALDO_JADI', ix(p=p), q * h)
for a, (tuj, umur, tgl, harga, akum, sisa) in AS.items():
    sa('L1.11.HARGA', ix(a=a), harga); sa('L1.11.AKUM', ix(a=a), akum); sa('L1.11.ADP', ix(a=a), 0)
sa('L1.12.PINJAMAN', ix(f='kredit investasi'), 4000000000); sa('L1.12.PINJAMAN', ix(f='rekening koran'), 1500000000)
sa('L1.12.ROU', ix(l=SEWA), 0); sa('L1.12.LIAB_SEWA', ix(l=SEWA), 0)
sa('L1.12.PREPAID_SALDO', '', 20000000); sa('L1.12.AKRUAL', '', 40000000); sa('L1.12.PROVISI', '', 0)
UB, UL = 6800000000, 450000000
sa('L1.14.UTANG_BAHAN', '', UB); sa('L1.14.UTANG_LAIN', '', UL)
UT = {}
for k, (hc, gp, tj, lb) in SDM.items():
    bln = hc * (gp + tj)
    g_, b_, t_ = round(bln * 5 / 31, -5), round(bln * .1, -5), round(bln * 9 / 12, -5)
    sa('L1.9.UTANG_GAJI', ix(k=k), g_); sa('L1.9.UTANG_BPJS', ix(k=k), b_); sa('L1.9.UTANG_THR', ix(k=k), t_); sa('L1.9.UTANG_BONUS', ix(k=k), 0)
    UT[k] = (g_, b_, t_)
LIMB, PPN = 520000000, 260000000
sa('L1.9.LIAB_IMBALAN', '', LIMB); sa('L1.13.SALDO_PPN', '', PPN); sa('L1.13.UTANG_PPH', '', 0); sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', 0)
MODAL = 8000000000
sa('L1.13.MODAL', '', MODAL); sa('L1.13.AKUM_OCI', '', 0)
d = dict(KAS=KAS, PIUTANG=sum(PIUT.values()), CKPN=-sum(PIUT[c] * DSO[c][1] for c in C), PREPAID=20000000,
         PERS_BAHAN=sum(q * h for q, h in STOK_M.values()), PERS_WIP=sum(w for _, _, w in JADI.values()), PERS_JADI=sum(q * h for q, h, _ in JADI.values()),
         ASET_TETAP=sum(v[3] for v in AS.values()), AKUM=-sum(v[4] for v in AS.values()), UTANG_USAHA=-UB, UTANG_LAIN=-UL, AKRUAL=-40000000,
         UTANG_THR=-sum(v[2] for v in UT.values()), UTANG_GAJI=-sum(v[0] for v in UT.values()), UTANG_BPJS=-sum(v[1] for v in UT.values()),
         LIAB_IMBALAN=-LIMB, UTANG_PPN=-PPN, UTANG_BANK=-5500000000, MODAL=-MODAL)
d['SALDO_LABA'] = -sum(d.values())                          # saldo laba sebagai penyeimbang neraca pembuka
sa('L1.13.SALDO_LABA', '', -d['SALDO_LABA'])
W('saldo_awal.csv', ['id', 'indeks', 'nilai'], SA)
W('tb_awal.csv', ['akun', 'nilai'], [[k, num(v)] for k, v in d.items()])
assert sum(d.values()) == 0
print('isian', len(IS), 'saldo awal', len(SA), 'saldo laba awal', -d['SALDO_LABA'])
